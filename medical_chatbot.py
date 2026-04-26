import subprocess
import threading
import time
import os
from datetime import datetime
class MedicalRecord:
    def __init__(self, patient_name: str):
        self.patient_name = patient_name
        self.confirmed_symptoms: set = set()
        self.denied_symptoms: set = set()
        self.vital_signs: dict = {}
        self.created_at = datetime.now()
    def add_symptom(self, symptom: str):
        self.confirmed_symptoms.add(symptom.lower())
    def deny_symptom(self, symptom: str):
        self.denied_symptoms.add(symptom.lower())
    def has_symptom(self, symptom: str) -> bool:
        return symptom.lower() in self.confirmed_symptoms
    def already_asked(self, symptom: str) -> bool:
        s = symptom.lower()
        return s in self.confirmed_symptoms or s in self.denied_symptoms
    def set_vital(self, key: str, value: float):
        self.vital_signs[key] = value
    def write_prolog_facts(self, filepath: str):
        with open(filepath, "w") as f:
            for s in self.confirmed_symptoms:
                f.write(f"symptom({s}).\n")
        print(f"[OOP] Wrote {len(self.confirmed_symptoms)} fact(s) to {filepath}")
    def summary(self) -> str:
        return (
            f"\nPatient        : {self.patient_name}\n"
            f"Confirmed      : {', '.join(self.confirmed_symptoms) or 'None'}\n"
            f"Denied         : {', '.join(self.denied_symptoms) or 'None'}\n"
            f"Vital signs    : {self.vital_signs or 'None'}"
        )
class ConsultationLog:
    def __init__(self):
        self._entries: list = []
    def log(self, question: str, answer: str):
        self._entries.append({
            "time": datetime.now().strftime("%H:%M:%S"),
            "question": question,
            "answer": answer,
        })
    def display(self):
        print("\n── Consultation Log ──────────────────────")
        for i, e in enumerate(self._entries, 1):
            print(f" [{i}] [{e['time']}]  Q: {e['question']}")
            print(f"              A: {e['answer']}")
        print("──────────────────────────────────────────")
class SessionMonitor(threading.Thread):
    def __init__(self, session, timeout_seconds: int = 120):
        super().__init__(daemon=True)
        self.session = session
        self.timeout = timeout_seconds
        self._stop_event = threading.Event()
    def run(self):
        while not self._stop_event.is_set():
            time.sleep(10)
            idle = time.time() - self.session.last_activity
            if idle >= self.timeout:
                print("\n[Monitor] Session timed out due to inactivity.")
                self.session.active = False
                self._stop_event.set()
    def stop(self):
        self._stop_event.set()
class UserSession:
    FACTS_FILE   = "patient_facts.pl"
    LISP_FILE    = "input_processor.lisp"
    PROLOG_FILE  = "diagnosis.pl"
    def __init__(self, patient_name: str):
        self.patient_name   = patient_name
        self.session_id     = f"SES-{datetime.now().strftime('%Y%m%d%H%M%S')}"
        self.record         = MedicalRecord(patient_name)
        self.log            = ConsultationLog()
        self.active         = True
        self.last_activity  = time.time()
        self.diagnosis      = None
        self._monitor = SessionMonitor(self, timeout_seconds=120)
        self._monitor.start()
        print(f"\n[Session {self.session_id}] Started for: {patient_name}")
    def _touch(self):
        self.last_activity = time.time()
    def call_lisp_processor(self, raw_text: str) -> list:
        """
        Pass free-text to Lisp input processor.
        Lisp normalizes it and writes patient_facts.pl.
        Returns the list of extracted symptom strings.
        """
        print(f"[Lisp] Processing: \"{raw_text}\"")
        try:
            result = subprocess.run(
                ["clisp", self.LISP_FILE, raw_text],
                capture_output=True, text=True, timeout=15
            )
            output = result.stdout
            print(f"[Lisp] Output:\n{output}")
            symptoms = []
            if os.path.exists(self.FACTS_FILE):
                with open(self.FACTS_FILE) as f:
                    for line in f:
                        line = line.strip()
                        if line.startswith("symptom(") and line.endswith(")."):
                            sym = line[8:-2]
                            symptoms.append(sym)
            return symptoms
        except FileNotFoundError:
            print("[Warning] clisp not found. Skipping Lisp processing.")
            return []
        except subprocess.TimeoutExpired:
            print("[Warning] Lisp timed out.")
            return []
    def call_prolog_next_question(self) -> str:
        """
        Ask Prolog: given current symptoms, what should we ask next?
        Returns a symptom string or 'none'.
        """
        self.record.write_prolog_facts(self.FACTS_FILE)
        goal = (
            f"consult('{self.FACTS_FILE}'), "
            f"consult('{self.PROLOG_FILE}'), "
            f"next_question(Q), write(Q), halt"
        )
        try:
            result = subprocess.run(
                ["swipl", "-g", goal, "-t", "halt"],
                capture_output=True, text=True, timeout=15
            )
            answer = result.stdout.strip().split()[-1] if result.stdout.strip() else "none"
            return answer
        except FileNotFoundError:
            print("[Warning] swipl not found. Using default question order.")
            return "none"
        except subprocess.TimeoutExpired:
            print("[Warning] Prolog timed out.")
            return "none"
    def call_prolog_diagnosis(self) -> str:
        """
        Ask Prolog for the final diagnosis and print the full report.
        Returns diagnosis string.
        """
        self.record.write_prolog_facts(self.FACTS_FILE)
        goal = (
            f"consult('{self.FACTS_FILE}'), "
            f"consult('{self.PROLOG_FILE}'), "
            f"run, halt"
        )
        try:
            result = subprocess.run(
                ["swipl", "-g", goal, "-t", "halt"],
                capture_output=True, text=True, timeout=15
            )
            print("\n[Prolog Diagnostic Engine Output]")
            print(result.stdout)
            for line in result.stdout.splitlines():
                if "Primary Diagnosis" in line or "Diagnosis" in line:
                    return line.split(":")[-1].strip()
            return "unknown"
        except FileNotFoundError:
            print("[Warning] swipl not found. Running simple Python fallback diagnosis.")
            return self._python_fallback_diagnosis()
        except subprocess.TimeoutExpired:
            return "unknown"
    def _python_fallback_diagnosis(self) -> str:
        """Simple fallback if SWI-Prolog is not installed."""
        s = self.record.confirmed_symptoms
        if "fever" in s and "cough" in s and "fatigue" in s:
            return "influenza"
        if "fever" in s and "cough" in s and "shortness_of_breath" in s:
            return "covid19"
        if "sore_throat" in s and "fever" in s:
            return "strep_throat"
        if "sneezing" in s and "sore_throat" in s:
            return "common_cold"
        if "rash" in s:
            return "allergic_reaction"
        if "headache" in s and "nausea" in s:
            return "migraine"
        return "unknown"
    def ask_symptom(self, symptom: str) -> bool:
        """
        Ask yes/no about a specific symptom.
        Returns True (yes) or False (no).
        Skips if already asked.
        """
        if not self.active:
            return False
        if self.record.already_asked(symptom):
            return self.record.has_symptom(symptom)
        display = symptom.replace("_", " ")
        answer = input(f"  Do you have {display}? (yes/no): ").strip().lower()
        self._touch()
        self.log.log(f"Do you have {display}?", answer)
        if answer in ("yes", "y"):
            self.record.add_symptom(symptom)
            return True
        else:
            self.record.deny_symptom(symptom)
            return False
    def ask_free_text(self, prompt: str):
        """
        Ask for free-text input, pass it through the Lisp processor,
        and add all extracted symptoms to the medical record.
        """
        if not self.active:
            return
        raw = input(f"  {prompt}: ").strip()
        self._touch()
        self.log.log(prompt, raw)
        symptoms = self.call_lisp_processor(raw)
        for s in symptoms:
            if not self.record.already_asked(s):
                self.record.add_symptom(s)
                print(f"  [Lisp detected] → {s}")
    def end_session(self):
        self.active = False
        self._monitor.stop()
        print(f"\n[Session {self.session_id}] Ended.")
        print(self.record.summary())
        self.log.display()
        if os.path.exists(self.FACTS_FILE):
            os.remove(self.FACTS_FILE)
def run_chatbot():
    print("=" * 50)
    print("   Medical Expert System - Diagnostic Chatbot")
    print("   OOP(Python) + Functional(Lisp) + Logic(Prolog)")
    print("=" * 50)
    name = input("\nWelcome! Please enter your name: ").strip()
    if not name:
        name = "Patient"
    session = UserSession(patient_name=name)
    print(f"\nHello {name}. I will ask you about your symptoms.")
    print("Please answer yes or no to each question.\n")
    print("[Step 1] You can describe how you feel in your own words.")
    session.ask_free_text("Describe your symptoms (or press Enter to skip)")
    print("\n[Step 2] I will now ask specific questions.\n")
    all_symptoms = [
        "fever", "cough", "rash", "headache",
        "sore_throat", "fatigue", "nausea",
        "chills", "sneezing", "shortness_of_breath"
    ]
    questions_asked = 0
    max_questions = 7  
    for symptom in all_symptoms:
        if not session.active or questions_asked >= max_questions:
            break
        if session.record.already_asked(symptom):
            continue  
        session.ask_symptom(symptom)
        questions_asked += 1
        next_q = session.call_prolog_next_question()
        if next_q == "none":
            print("\n  [Prolog] Enough information gathered.")
            break
        if next_q in all_symptoms and not session.record.already_asked(next_q):
            session.ask_symptom(next_q)
            questions_asked += 1
    print("\n[Step 3] A few vital sign questions.\n")
    try:
        temp_str = input("  What is your body temperature in °C? (press Enter to skip): ").strip()
        if temp_str:
            session.record.set_vital("temperature_celsius", float(temp_str))
            session.log.log("Body temperature (°C)?", temp_str)
    except ValueError:
        pass
    print("\n[Step 4] Running diagnostic engine...\n")
    diagnosis = session.call_prolog_diagnosis()
    session.diagnosis = diagnosis
    print(f"\n{'='*50}")
    print(f"  RESULT: {diagnosis.upper().replace('_', ' ')}")
    print(f"{'='*50}")
    print("  ⚠  This is not a substitute for professional medical advice.")
    print("     Please consult a qualified doctor for proper diagnosis.\n")
    session.end_session()
if __name__ == "__main__":
    run_chatbot()