import tkinter as tk
from tkinter import font
import threading
import subprocess
import os
from datetime import datetime
class MedicalRecord:
    def __init__(self, patient_name):
        self.patient_name = patient_name
        self.confirmed_symptoms = set()
        self.denied_symptoms = set()
        self.vital_signs = {}
        self.extra_details = {}
        self.created_at = datetime.now()
    def add_symptom(self, symptom):
        self.confirmed_symptoms.add(symptom.lower())
    def deny_symptom(self, symptom):
        self.denied_symptoms.add(symptom.lower())
    def has_symptom(self, symptom):
        return symptom.lower() in self.confirmed_symptoms
    def already_asked(self, symptom):
        s = symptom.lower()
        return s in self.confirmed_symptoms or s in self.denied_symptoms
    def set_vital(self, key, value):
        self.vital_signs[key] = value
    def set_detail(self, key, value):
        self.extra_details[key] = value
    def write_prolog_facts(self, filepath):
        with open(filepath, "w") as f:
            for s in self.confirmed_symptoms:
                f.write(f"symptom({s}).\n")
    def summary(self):
        return {
            "patient":   self.patient_name,
            "confirmed": list(self.confirmed_symptoms),
            "denied":    list(self.denied_symptoms),
            "vitals":    self.vital_signs,
            "details":   self.extra_details,
        }
class ConsultationLog:
    def __init__(self):
        self._entries = []
    def log(self, question, answer):
        self._entries.append({
            "time":     datetime.now().strftime("%H:%M:%S"),
            "question": question,
            "answer":   answer,
        })
    def entries(self):
        return self._entries
class BackendSession:
    FACTS_FILE  = "patient_facts.pl"
    LISP_FILE   = "input_processor.lisp"
    PROLOG_FILE = "diagnosis.pl"
    def __init__(self, patient_name):
        self.patient_name = patient_name
        self.record = MedicalRecord(patient_name)
        self.log = ConsultationLog()
        self.session_id = f"SES-{datetime.now().strftime('%Y%m%d%H%M%S')}"
    def call_lisp_processor(self, raw_text):
        try:
            result = subprocess.run(
                ["clisp", self.LISP_FILE, raw_text],
                capture_output=True, text=True, timeout=15
            )
            symptoms = []
            if os.path.exists(self.FACTS_FILE):
                with open(self.FACTS_FILE) as f:
                    for line in f:
                        line = line.strip()
                        if line.startswith("symptom(") and line.endswith(")."):
                            symptoms.append(line[8:-2])
            return symptoms
        except Exception:
            return []
    def call_prolog_next_question(self):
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
            out = result.stdout.strip()
            return out.split()[-1] if out else "none"
        except Exception:
            return "none"
    def call_prolog_diagnosis(self):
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
            raw = result.stdout
            for line in raw.splitlines():
                if "Primary Diagnosis" in line:
                    return line.split(":")[-1].strip(), raw
            return "unknown", raw
        except Exception:
            return self._python_fallback_diagnosis(), ""
    def _python_fallback_diagnosis(self):
        s = self.record.confirmed_symptoms
        def has(*args): return all(x in s for x in args)
        def has_any(*args): return any(x in s for x in args)
        if has("fever","cough","loss_of_smell"):                                    return "covid19"
        if has("fever","cough","shortness_of_breath","fatigue"):                    return "covid19"
        if has("fever","cough","fatigue","body_aches"):                             return "influenza"
        if has("fever","chills","fatigue","headache"):                              return "influenza"
        if has("severe_headache","fever","neck_stiffness","light_sensitivity"):     return "meningitis"
        if has("headache","fever","stiff_neck","vomiting"):                         return "meningitis"
        if has("chest_pain","shortness_of_breath","left_arm_pain"):                 return "heart_attack"
        if has("severe_chest_pain","sweating","nausea"):                            return "heart_attack"
        if has("fever","cough","shortness_of_breath","chest_pain"):                 return "pneumonia"
        if has("high_fever","cough","mucus_production","fatigue"):                  return "pneumonia"
        if has("abdominal_pain","nausea","fever","loss_of_appetite"):               return "appendicitis"
        if has("sore_throat","fever","swollen_lymph_nodes"):                        return "strep_throat"
        if has("sore_throat","fever","difficulty_swallowing"):                      return "strep_throat"
        if has("cough","night_sweats","weight_loss","fatigue"):                     return "tuberculosis"
        if has("cough","blood_in_sputum","fever"):                                  return "tuberculosis"
        if has("high_fever","severe_headache","body_aches","rash"):                 return "dengue_fever"
        if has("high_fever","chills","sweating","headache"):                        return "malaria"
        if has("fatigue","sore_throat","swollen_lymph_nodes","fever"):              return "mononucleosis"
        if has("rash","fever","itching","fatigue"):                                 return "chickenpox"
        if has("rash","fever","cough","runny_nose"):                                return "measles"
        if has("rash","burning_pain","itching"):                                    return "shingles"
        if has("back_pain","fever","painful_urination","nausea"):                   return "kidney_infection"
        if has("severe_back_pain","painful_urination","nausea"):                    return "kidney_stones"
        if has("excessive_thirst","frequent_urination","fatigue","blurred_vision"): return "diabetes_type2"
        if has("excessive_thirst","unexplained_weight_loss","frequent_urination"):  return "diabetes_type2"
        if has("fatigue","weight_gain","cold_intolerance","dry_skin"):              return "hypothyroidism"
        if has("weight_loss","rapid_heartbeat","sweating","anxiety"):               return "hyperthyroidism"
        if has("fatigue","pale_skin","shortness_of_breath","dizziness"):            return "anemia"
        if has("wheezing","shortness_of_breath","chest_tightness"):                 return "asthma"
        if has("wheezing","cough") and "fever" not in s:                           return "asthma"
        if has("facial_pain","nasal_congestion","headache"):                        return "sinusitis"
        if has("runny_nose","facial_pain","fever"):                                 return "sinusitis"
        if has("sore_throat","swollen_tonsils","fever"):                            return "tonsillitis"
        if has("sore_throat","difficulty_swallowing","swollen_lymph_nodes"):        return "tonsillitis"
        if has("nausea","vomiting","diarrhea"):                                     return "gastroenteritis"
        if has("stomach_cramps","diarrhea","fatigue"):                              return "gastroenteritis"
        if has("nausea","vomiting","diarrhea","stomach_cramps"):                    return "food_poisoning"
        if has("heartburn","chest_pain") and "fever" not in s:                     return "acid_reflux"
        if has("heartburn","regurgitation"):                                        return "acid_reflux"
        if has("stomach_cramps","bloating","diarrhea"):                             return "irritable_bowel_syndrome"
        if has("abdominal_pain","bloating","constipation"):                         return "irritable_bowel_syndrome"
        if has("headache","nausea","light_sensitivity"):                             return "migraine"
        if has("severe_headache","vision_changes") and "fever" not in s:           return "migraine"
        if has("headache","nausea") and "fever" not in s:                          return "migraine"
        if has("dizziness","balance_problems") and "fever" not in s:               return "vertigo"
        if has("dizziness","nausea","ear_ringing"):                                 return "vertigo"
        if has("red_eyes","itchy_eyes","eye_discharge"):                            return "conjunctivitis"
        if has("ear_pain","fever"):                                                 return "ear_infection"
        if has("joint_pain","joint_swelling","stiffness"):                          return "arthritis"
        if has("joint_pain","joint_swelling","redness"):                            return "gout"
        if has("body_aches","fatigue","sleep_problems","headache"):                 return "fibromyalgia"
        if has("painful_urination","frequent_urination","pelvic_pain"):             return "urinary_tract_infection"
        if has("painful_urination","cloudy_urine","fever"):                         return "urinary_tract_infection"
        if has("cough","mucus_production","chest_discomfort"):                      return "bronchitis"
        if has("cough","fatigue","shortness_of_breath") and "fever" not in s:      return "bronchitis"
        if has("lower_back_pain","leg_pain","numbness"):                            return "sciatica"
        if has("anxiety","rapid_heartbeat","sweating") and "fever" not in s:       return "anxiety_disorder"
        if has("rapid_heartbeat","chest_pain","sweating","dizziness"):              return "panic_disorder"
        if has("persistent_sadness","fatigue","sleep_problems"):                    return "depression"
        if has("rash","itching") and "fever" not in s:                             return "allergic_reaction"
        if has("hives","sneezing","itchy_eyes"):                                    return "allergic_reaction"
        if has("sneezing","runny_nose") and "fever" not in s:                      return "common_cold"
        if has("headache","dizziness","blurred_vision"):                            return "hypertension"
        if has("chest_pain","shortness_of_breath") and "fever" not in s:           return "angina"
        if has("fever","headache"):                                                 return "viral_infection"
        if has("fever","chills"):                                                   return "viral_infection"
        if has("fever","fatigue"):                                                  return "viral_infection"
        if has("fever","cough"):                                                    return "respiratory_infection"
        if has("fever","sore_throat"):                                              return "viral_infection"
        if has("fever","body_aches"):                                               return "viral_infection"
        if has("fever","nausea"):                                                   return "viral_infection"
        if has("fever","rash"):                                                     return "viral_infection"
        if has("headache","dizziness") and "fever" not in s:                       return "tension_headache"
        if has("headache","fatigue") and "fever" not in s:                         return "tension_headache"
        if has("cough","fatigue") and "fever" not in s:                            return "bronchitis"
        if has("cough","shortness_of_breath") and "fever" not in s:               return "asthma"
        if has("nausea","vomiting"):                                                return "gastroenteritis"
        if has("nausea","abdominal_pain"):                                          return "gastrointestinal_upset"
        if has("nausea","diarrhea"):                                                return "gastroenteritis"
        if has("joint_pain","fatigue") and "fever" not in s:                       return "arthritis"
        if has("lower_back_pain","stiffness"):                                      return "back_pain"
        if has("painful_urination","frequent_urination"):                           return "urinary_tract_infection"
        if has("sweating","rapid_heartbeat") and "fever" not in s:                 return "anxiety_disorder"
        if has("rash","itching"):                                                   return "allergic_reaction"
        if has("sore_throat","runny_nose"):                                         return "common_cold"
        if "fever" in s:                                                            return "viral_infection"
        if "cough" in s:                                                            return "respiratory_infection"
        if "headache" in s and "fever" not in s:                                   return "tension_headache"
        if "nausea" in s:                                                           return "gastrointestinal_upset"
        if "rash" in s:                                                             return "skin_condition"
        if "dizziness" in s:                                                        return "vertigo"
        if "fatigue" in s:                                                          return "viral_infection"
        if "joint_pain" in s:                                                       return "arthritis"
        if "chest_pain" in s:                                                       return "angina"
        if "lower_back_pain" in s or "back_pain" in s:                             return "back_pain"
        if "painful_urination" in s or "frequent_urination" in s:                  return "urinary_tract_infection"
        if "anxiety" in s:                                                          return "anxiety_disorder"
        if "persistent_sadness" in s:                                               return "depression"
        if "itching" in s or "hives" in s:                                         return "allergic_reaction"
        if "sneezing" in s or "runny_nose" in s:                                   return "common_cold"
        if "sore_throat" in s:                                                      return "viral_infection"
        if "ear_pain" in s:                                                         return "ear_infection"
        if "red_eyes" in s:                                                         return "conjunctivitis"
        if "wheezing" in s:                                                         return "asthma"
        if "rapid_heartbeat" in s:                                                  return "anxiety_disorder"
        if has_any(*list(s)) and s:                                                 return "see_a_doctor"
        return "unknown"
    def cleanup(self):
        if os.path.exists(self.FACTS_FILE):
            os.remove(self.FACTS_FILE)
QUESTIONS = [
    {
        "symptom":     "fever",
        "q_type":      "scale",
        "question":    "How high is your body temperature?",
        "description": "Move the slider to your best estimate. Normal body temperature is around 37°C.",
        "scale_min":   36, "scale_max": 41,
        "scale_labels": ("Normal  36°C", "Very high  41°C"),
        "unit":        "°C",
        "threshold":   38,
        "high_threshold": 39.5,
        "high_symptom":   "high_fever",
    },
    {
        "symptom":     "cough",
        "q_type":      "choice",
        "question":    "Do you have a cough?",
        "description": "Select the option that best describes it.",
        "multi":       False,
        "options": [
            ("No cough at all",                  None),
            ("Mild dry cough",                   "cough"),
            ("Persistent / frequent cough",      "cough"),
            ("Severe coughing fits",             "severe_cough"),
            ("Coughing up mucus or phlegm",      "mucus_production"),
        ],
    },
    {
        "symptom":     "shortness_of_breath",
        "q_type":      "choice",
        "question":    "Are you having any trouble breathing?",
        "description": "Choose the closest description.",
        "multi":       False,
        "options": [
            ("No breathing difficulty",                  None),
            ("Slightly out of breath after effort",      "shortness_of_breath"),
            ("Breathless at rest or while talking",      "shortness_of_breath"),
            ("Wheezing / whistling sound when breathing","wheezing"),
            ("Chest feels tight when breathing",         "chest_tightness"),
        ],
    },
    {
        "symptom":     "fatigue",
        "q_type":      "scale",
        "question":    "How would you rate your energy level today?",
        "description": "1 = completely exhausted, 10 = feeling completely normal and energetic.",
        "scale_min":   1, "scale_max": 10,
        "scale_labels": ("Completely exhausted", "Feeling normal"),
        "unit":        "/10",
        "threshold":   5,
        "inverted":    True,
    },
    {
        "symptom":     "headache",
        "q_type":      "scale",
        "question":    "How bad is your headache right now?",
        "description": "0 = no headache at all, 10 = the worst pain you can imagine.",
        "scale_min":   0, "scale_max": 10,
        "scale_labels": ("No headache", "Worst imaginable"),
        "unit":        "/10",
        "threshold":   3,
        "high_threshold": 7,
        "high_symptom":   "severe_headache",
    },
    {
        "symptom":     "nausea",
        "q_type":      "choice",
        "question":    "Are you experiencing nausea or vomiting?",
        "description": "Select all that apply.",
        "multi":       True,
        "options": [
            ("No nausea",                    None),
            ("Mild nausea / queasy feeling", "nausea"),
            ("Strong nausea",                "nausea"),
            ("Have been vomiting",           "vomiting"),
            ("Sudden severe nausea",         "sudden_nausea"),
        ],
    },
    {
        "symptom":     "rash",
        "q_type":      "choice",
        "question":    "Do you have any skin changes or rash?",
        "description": "Select all that apply.",
        "multi":       True,
        "options": [
            ("No skin changes",                   None),
            ("Red rash or blotches",              "rash"),
            ("Hives / raised welts",              "hives"),
            ("Itching without visible rash",      "itching"),
            ("Burning or painful skin area",      "burning_pain"),
            ("Dry or flaky patches",              "dry_skin"),
        ],
    },
    {
        "symptom":     "sore_throat",
        "q_type":      "choice",
        "question":    "How does your throat feel?",
        "description": "Select the closest description.",
        "multi":       False,
        "options": [
            ("Throat feels completely fine",          None),
            ("Mild soreness or scratchiness",         "sore_throat"),
            ("Painful — hard to swallow",             "difficulty_swallowing"),
            ("Throat looks visibly swollen or red",   "swollen_tonsils"),
        ],
    },
    {
        "symptom":     "body_aches",
        "q_type":      "scale",
        "question":    "Are your muscles or body aching?",
        "description": "0 = no aches at all, 10 = severe widespread pain all over.",
        "scale_min":   0, "scale_max": 10,
        "scale_labels": ("No aches", "Severe widespread aches"),
        "unit":        "/10",
        "threshold":   3,
    },
    {
        "symptom":     "chills",
        "q_type":      "yesno",
        "question":    "Do you have chills?",
        "description": "Feeling cold and shivery even though you may have a high temperature.",
    },
    {
        "symptom":     "dizziness",
        "q_type":      "choice",
        "question":    "Are you experiencing dizziness or balance problems?",
        "description": "Select all that apply.",
        "multi":       True,
        "options": [
            ("No dizziness",                       None),
            ("Lightheaded / faint feeling",        "dizziness"),
            ("Room feels like it's spinning",      "dizziness"),
            ("Balance problems / unsteady walking","balance_problems"),
            ("Ringing in the ears",                "ear_ringing"),
        ],
    },
    {
        "symptom":     "chest_pain",
        "q_type":      "choice",
        "question":    "Are you having any chest discomfort?",
        "description": "⚠  If you have severe chest pain with left arm pain, call emergency services immediately.",
        "multi":       True,
        "options": [
            ("No chest discomfort",                  None),
            ("Mild chest discomfort",                "chest_discomfort"),
            ("Chest pain",                           "chest_pain"),
            ("Severe / crushing chest pain",         "severe_chest_pain"),
            ("Pain spreading to the left arm",       "left_arm_pain"),
            ("Heartburn / burning from the stomach", "heartburn"),
        ],
    },
    {
        "symptom":     "joint_pain",
        "q_type":      "choice",
        "question":    "Do you have joint pain or swelling?",
        "description": "Select all that apply.",
        "multi":       True,
        "options": [
            ("No joint issues",                None),
            ("Mild joint aching",              "joint_pain"),
            ("Visible joint swelling",         "joint_swelling"),
            ("Joints feel stiff / hard to move","stiffness"),
            ("Joints look red or feel warm",   "redness"),
        ],
    },
    {
        "symptom":     "abdominal_pain",
        "q_type":      "choice",
        "question":    "Do you have any stomach or abdominal pain?",
        "description": "Select all that apply.",
        "multi":       True,
        "options": [
            ("No stomach pain",              None),
            ("Mild stomach discomfort",      "abdominal_pain"),
            ("Bloating or gas",              "bloating"),
            ("Stomach cramps",               "stomach_cramps"),
            ("Lost my appetite",             "loss_of_appetite"),
        ],
    },
    {
        "symptom":     "diarrhea",
        "q_type":      "yesno",
        "question":    "Have you had diarrhea today?",
        "description": "Loose or watery stools more than 3 times.",
    },
    {
        "symptom":     "sneezing",
        "q_type":      "choice",
        "question":    "Do you have cold-like or nasal symptoms?",
        "description": "Select all that apply.",
        "multi":       True,
        "options": [
            ("None of these",                None),
            ("Frequent sneezing",            "sneezing"),
            ("Runny nose",                   "runny_nose"),
            ("Stuffy / blocked nose",        "nasal_congestion"),
            ("Pressure or pain in the face", "facial_pain"),
            ("Lost sense of smell",          "loss_of_smell"),
        ],
    },
    {
        "symptom":     "night_sweats",
        "q_type":      "yesno",
        "question":    "Are you sweating excessively during the night?",
        "description": "Waking up with drenched sheets or clothing despite a comfortable room temperature.",
    },
    {
        "symptom":     "weight_loss",
        "q_type":      "choice",
        "question":    "Have you noticed any unexplained weight changes recently?",
        "description": "Without deliberately dieting or changing your exercise habits.",
        "multi":       False,
        "options": [
            ("No change in weight",                       None),
            ("Lost weight without trying",                "unexplained_weight_loss"),
            ("Gained weight without trying",              "weight_gain"),
            ("Lost weight and feel cold a lot",           "cold_intolerance"),
        ],
    },
    {
        "symptom":     "excessive_thirst",
        "q_type":      "scale",
        "question":    "How thirsty do you feel compared to normal?",
        "description": "1 = not thirsty at all, 10 = constantly thirsty and cannot quench it.",
        "scale_min":   1, "scale_max": 10,
        "scale_labels": ("Not thirsty", "Constantly / unquenchably thirsty"),
        "unit":        "/10",
        "threshold":   6,
    },
    {
        "symptom":     "frequent_urination",
        "q_type":      "choice",
        "question":    "Have you noticed any changes in urination?",
        "description": "Compared to what is normal for you.",
        "multi":       True,
        "options": [
            ("No changes",                              None),
            ("Going much more often than usual",        "frequent_urination"),
            ("Pain or burning sensation when urinating","painful_urination"),
            ("Urine looks cloudy or unusually dark",    "cloudy_urine"),
            ("Pelvic discomfort with urination",        "pelvic_pain"),
        ],
    },
    {
        "symptom":     "sweating",
        "q_type":      "yesno",
        "question":    "Are you sweating more than usual outside of exercise?",
        "description": "Unexplained excessive sweating during everyday activity.",
    },
    {
        "symptom":     "rapid_heartbeat",
        "q_type":      "choice",
        "question":    "How does your heart feel?",
        "description": "Select all that you have noticed recently.",
        "multi":       True,
        "options": [
            ("Heart feels normal",                  None),
            ("Racing / unusually fast heartbeat",   "rapid_heartbeat"),
            ("Irregular or skipping beats",         "rapid_heartbeat"),
            ("Pounding sensation in chest",         "rapid_heartbeat"),
            ("Feeling anxious or on edge",          "anxiety"),
        ],
    },
    {
        "symptom":     "lower_back_pain",
        "q_type":      "choice",
        "question":    "Do you have any back pain?",
        "description": "Select all that apply.",
        "multi":       True,
        "options": [
            ("No back pain",                       None),
            ("Lower back ache or stiffness",       "lower_back_pain"),
            ("Severe back pain",                   "severe_back_pain"),
            ("Pain radiating down the leg",        "leg_pain"),
            ("Numbness or tingling in leg or foot","numbness"),
        ],
    },
    {
        "symptom":     "blurred_vision",
        "q_type":      "choice",
        "question":    "Are you having any vision or eye problems?",
        "description": "Select all that apply.",
        "multi":       True,
        "options": [
            ("Vision and eyes are normal",          None),
            ("Blurred or hazy vision",              "blurred_vision"),
            ("Vision changes or disturbances",      "vision_changes"),
            ("Red or pink eyes",                    "red_eyes"),
            ("Itchy or watery eyes",                "itchy_eyes"),
            ("Discharge from eyes",                 "eye_discharge"),
        ],
    },
    {
        "symptom":     "neck_stiffness",
        "q_type":      "yesno",
        "question":    "Is your neck stiff or painful to move?",
        "description": "⚠  Neck stiffness combined with fever and severe headache can be a sign of meningitis — seek urgent care.",
    },
    {
        "symptom":     "light_sensitivity",
        "q_type":      "yesno",
        "question":    "Are your eyes unusually sensitive to light?",
        "description": "Feeling pain or strong discomfort when exposed to normal indoor lighting.",
    },
    {
        "symptom":     "heartburn",
        "q_type":      "choice",
        "question":    "Do you have any digestive discomfort?",
        "description": "Select all that apply.",
        "multi":       True,
        "options": [
            ("No digestive issues",                       None),
            ("Heartburn / burning feeling in chest",      "heartburn"),
            ("Acid or food coming back up (regurgitation)","regurgitation"),
            ("Bloating",                                  "bloating"),
            ("Constipation",                              "constipation"),
        ],
    },
    {
        "symptom":     "swollen_lymph_nodes",
        "q_type":      "yesno",
        "question":    "Do you have swollen or tender glands?",
        "description": "Tender lumps in the neck, armpits, or groin that are new or unusual.",
    },
    {
        "symptom":     "sleep_problems",
        "q_type":      "choice",
        "question":    "How has your sleep and mood been recently?",
        "description": "Select the option that best describes your experience.",
        "multi":       False,
        "options": [
            ("Sleeping and feeling normal",              None),
            ("Difficulty falling or staying asleep",     "sleep_problems"),
            ("Sleeping much more than usual",            "sleep_problems"),
            ("Persistent low mood or hopelessness",      "persistent_sadness"),
            ("Both: sleep problems and low mood",        "sleep_problems"),
        ],
    },
    {
        "symptom":     "ear_pain",
        "q_type":      "choice",
        "question":    "Do you have any ear problems?",
        "description": "Select all that apply.",
        "multi":       True,
        "options": [
            ("No ear problems",                None),
            ("Ear pain or aching",             "ear_pain"),
            ("Discharge from the ear",         "ear_discharge"),
            ("Hearing feels muffled",          "hearing_loss"),
            ("Ringing in the ears (tinnitus)", "ear_ringing"),
        ],
    },
    {
        "symptom":     "pale_skin",
        "q_type":      "yesno",
        "question":    "Have you or others noticed that you look unusually pale?",
        "description": "A pale or washed-out complexion that is not normal for you.",
    },
    {
        "symptom":     "itching",
        "q_type":      "yesno",
        "question":    "Do you have persistent itching of the skin?",
        "description": "General itching not explained by a visible rash or insect bite.",
    },
]
QUESTION_MAP   = {q["symptom"]: q for q in QUESTIONS}
QUESTION_ORDER = [q["symptom"] for q in QUESTIONS]
ALL_SYMPTOMS = [
    "fever","high_fever","chills","cough","severe_cough","mucus_production",
    "shortness_of_breath","wheezing","chest_pain","chest_tightness",
    "chest_discomfort","sore_throat","difficulty_swallowing","runny_nose",
    "nasal_congestion","sneezing","loss_of_smell","fatigue","body_aches",
    "headache","severe_headache","neck_stiffness","stiff_neck",
    "light_sensitivity","vision_changes","blurred_vision","dizziness",
    "balance_problems","ear_ringing","ear_pain","ear_discharge","hearing_loss",
    "nausea","sudden_nausea","vomiting","diarrhea","constipation",
    "stomach_cramps","abdominal_pain","bloating","heartburn","regurgitation",
    "loss_of_appetite","excessive_thirst","frequent_urination",
    "painful_urination","cloudy_urine","pelvic_pain","rash","hives",
    "itching","itchy_eyes","dry_skin","scaly_skin","skin_redness",
    "burning_pain","red_eyes","eye_discharge","joint_pain","joint_swelling",
    "stiffness","redness","lower_back_pain","back_pain","severe_back_pain",
    "leg_pain","numbness","left_arm_pain","severe_chest_pain","sweating",
    "night_sweats","rapid_heartbeat","weight_loss","unexplained_weight_loss",
    "weight_gain","cold_intolerance","pale_skin","blood_in_sputum",
    "facial_pain","swollen_lymph_nodes","swollen_tonsils","anxiety",
    "sleep_problems","persistent_sadness","blood_in_urine",
]
DIAGNOSIS_INFO = {
    "covid19":                  ("COVID-19",                    "critical", "Isolate immediately. Seek urgent medical care. Monitor oxygen levels."),
    "pneumonia":                ("Pneumonia",                   "critical", "Seek immediate medical attention. May require hospitalization."),
    "meningitis":               ("Meningitis",                  "critical", "EMERGENCY — go to hospital immediately."),
    "heart_attack":             ("Heart Attack",                "critical", "EMERGENCY — call emergency services immediately."),
    "appendicitis":             ("Appendicitis",                "critical", "EMERGENCY — requires urgent surgical evaluation."),
    "tuberculosis":             ("Tuberculosis (TB)",           "high",     "See a doctor immediately. Requires long-term antibiotic treatment."),
    "dengue_fever":             ("Dengue Fever",                "high",     "Rest, fluids, and medical monitoring. Avoid aspirin."),
    "malaria":                  ("Malaria",                     "high",     "Urgent antimalarial treatment needed. See a doctor."),
    "influenza":                ("Influenza (Flu)",             "high",     "Rest, fluids, antivirals if caught early. See a doctor."),
    "strep_throat":             ("Strep Throat",                "high",     "Antibiotics required. See a doctor promptly."),
    "kidney_infection":         ("Kidney Infection",            "high",     "Requires antibiotic treatment. See a doctor urgently."),
    "kidney_stones":            ("Kidney Stones",               "high",     "Seek medical care. Pain management and hydration important."),
    "whooping_cough":           ("Whooping Cough",              "high",     "Requires antibiotics. Highly contagious — isolate."),
    "mononucleosis":            ("Mononucleosis (Mono)",        "medium",   "Rest, fluids, avoid contact sports. Monitor spleen."),
    "bronchitis":               ("Bronchitis",                  "medium",   "Rest, fluids. See a doctor if symptoms worsen or persist."),
    "sinusitis":                ("Sinusitis",                   "medium",   "Nasal rinse, decongestants. See a doctor if over 10 days."),
    "tonsillitis":              ("Tonsillitis",                 "medium",   "Rest and fluids. Doctor may prescribe antibiotics."),
    "urinary_tract_infection":  ("Urinary Tract Infection",     "medium",   "Antibiotics needed. Drink plenty of water."),
    "gastroenteritis":          ("Gastroenteritis",             "medium",   "Stay hydrated. See a doctor if symptoms persist over 2 days."),
    "food_poisoning":           ("Food Poisoning",              "medium",   "Stay hydrated. See a doctor if vomiting is severe."),
    "diabetes_type2":           ("Type 2 Diabetes",             "medium",   "Consult a doctor for blood sugar management plan."),
    "hypothyroidism":           ("Hypothyroidism",              "medium",   "Hormone replacement therapy needed. See an endocrinologist."),
    "hyperthyroidism":          ("Hyperthyroidism",             "medium",   "Medical treatment required. See an endocrinologist."),
    "anemia":                   ("Anemia",                      "medium",   "Iron supplements or dietary changes. Consult a doctor."),
    "hypertension":             ("Hypertension",                "medium",   "Lifestyle changes and medication may be needed. See a doctor."),
    "angina":                   ("Angina",                      "medium",   "See a cardiologist. Medication and lifestyle changes needed."),
    "fibromyalgia":             ("Fibromyalgia",                "medium",   "Pain management, therapy, and lifestyle changes. See a doctor."),
    "shingles":                 ("Shingles",                    "medium",   "Antiviral medication helps if caught early. See a doctor."),
    "peptic_ulcer":             ("Peptic Ulcer",                "medium",   "Avoid NSAIDs and spicy food. Doctor may prescribe medication."),
    "anxiety_disorder":         ("Anxiety Disorder",            "medium",   "Therapy and/or medication can help. See a mental health professional."),
    "depression":               ("Depression",                  "medium",   "Therapy, medication, and support. See a mental health professional."),
    "panic_disorder":           ("Panic Disorder",              "medium",   "Therapy and medication available. See a mental health professional."),
    "chickenpox":               ("Chickenpox",                  "medium",   "Rest, antihistamines for itching. Avoid scratching."),
    "measles":                  ("Measles",                     "medium",   "Rest and fluids. See a doctor. Highly contagious."),
    "ear_infection":            ("Ear Infection",               "medium",   "Doctor may prescribe antibiotics or ear drops."),
    "migraine":                 ("Migraine",                    "low",      "Rest in a dark, quiet room. OTC pain relief. See a doctor if frequent."),
    "tension_headache":         ("Tension Headache",            "low",      "OTC pain relief, rest, stress management."),
    "common_cold":              ("Common Cold",                 "low",      "Rest and fluids. Should resolve in 7–10 days."),
    "acid_reflux":              ("Acid Reflux (GERD)",          "low",      "Avoid trigger foods. Antacids may help. Elevate head when sleeping."),
    "irritable_bowel_syndrome": ("Irritable Bowel Syndrome",    "low",      "Dietary changes, stress management, and probiotics."),
    "allergic_reaction":        ("Allergic Reaction",           "low",      "Antihistamines may help. Identify and avoid allergens."),
    "eczema":                   ("Eczema",                      "low",      "Moisturise regularly. Avoid irritants. Doctor may prescribe cream."),
    "psoriasis":                ("Psoriasis",                   "low",      "Topical treatments and lifestyle changes. See a dermatologist."),
    "urticaria":                ("Urticaria (Hives)",           "low",      "Antihistamines help. Identify triggers."),
    "contact_dermatitis":       ("Contact Dermatitis",          "low",      "Identify and avoid the irritant. Topical corticosteroids may help."),
    "arthritis":                ("Arthritis",                   "low",      "Pain relief, physiotherapy, and anti-inflammatory medication."),
    "gout":                     ("Gout",                        "low",      "Anti-inflammatory medication and dietary changes."),
    "back_pain":                ("Back Pain",                   "low",      "Rest, gentle stretching, OTC pain relief. See a doctor if persistent."),
    "sciatica":                 ("Sciatica",                    "low",      "Physiotherapy, pain relief. See a doctor."),
    "vertigo":                  ("Vertigo",                     "low",      "Vestibular exercises may help. See a doctor."),
    "conjunctivitis":           ("Conjunctivitis (Pink Eye)",   "low",      "Eye drops, avoid touching eyes. See a doctor if bacterial."),
    "asthma":                   ("Asthma",                      "low",      "Use prescribed inhaler. Avoid triggers. See a doctor."),
    "viral_infection":          ("Viral Infection",             "low",      "Rest and fluids. See a doctor if symptoms worsen."),
    "respiratory_infection":    ("Respiratory Infection",       "low",      "Rest and fluids. See a doctor if breathing worsens."),
    "gastrointestinal_upset":   ("Gastrointestinal Upset",      "low",      "Rest, light diet, stay hydrated."),
    "skin_condition":           ("Skin Condition",              "low",      "Keep area clean and dry. See a dermatologist if it persists."),
    "see_a_doctor":             ("Further Evaluation Needed",   "low",      "Your symptoms need further evaluation. Please consult a doctor."),
    "unknown":                  ("Inconclusive",                "unknown",  "No symptoms were recorded. Please describe your symptoms and try again."),
}
C = {
    "bg":          "#F5F4F0",
    "surface":     "#FFFFFF",
    "surface2":    "#EDECEA",
    "navy":        "#1B2B4B",
    "navy_light":  "#2C4070",
    "accent":      "#2F7B6E",
    "accent_lt":   "#E6F2F0",
    "danger":      "#C0392B",
    "danger_lt":   "#FDECEA",
    "critical":    "#7B0000",
    "critical_lt": "#FFE8E8",
    "warn":        "#D4860A",
    "warn_lt":     "#FEF6E4",
    "text":        "#1A1A1A",
    "text_muted":  "#6B6B6B",
    "border":      "#DDDBD7",
    "tag_yes":     "#2F7B6E",
    "tag_no":      "#8A8A8A",
    "tag_bg_yes":  "#E6F2F0",
    "tag_bg_no":   "#F0F0F0",
    "select_bg":   "#D4E8E4",
    "select_bdr":  "#2F7B6E",
}
SEVERITY_COLORS = {
    "critical": (C["critical"],   C["critical_lt"]),
    "high":     (C["danger"],     C["danger_lt"]),
    "medium":   (C["warn"],       C["warn_lt"]),
    "low":      (C["accent"],     C["accent_lt"]),
    "unknown":  (C["text_muted"], C["surface2"]),
}
class MedicalApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Medical Diagnostic Assistant")
        self.geometry("840x760")
        self.minsize(700, 580)
        self.configure(bg=C["bg"])
        self.resizable(True, True)
        self._setup_fonts()
        self._session       = None
        self._question_idx  = 0
        self._questions_asked = 0
        self._max_questions = 14
        self._build_shell()
        self._show_welcome()
    def _setup_fonts(self):
        fam = "Helvetica Neue" if os.name != "nt" else "Segoe UI"
        self.f_title   = font.Font(family="Georgia",     size=18, weight="bold")
        self.f_heading = font.Font(family="Georgia",     size=13, weight="bold")
        self.f_body    = font.Font(family=fam,           size=11)
        self.f_mono    = font.Font(family="Courier New", size=10)
        self.f_small   = font.Font(family=fam,           size=9)
        self.f_btn     = font.Font(family=fam,           size=11, weight="bold")
        self.f_tag     = font.Font(family=fam,           size=8)
        self.f_option  = font.Font(family=fam,           size=10)
        self.f_scale   = font.Font(family=fam,           size=9)
    def _build_shell(self):
        self._header = tk.Frame(self, bg=C["navy"], height=56)
        self._header.pack(fill="x")
        self._header.pack_propagate(False)
        tk.Label(self._header, text="✦  Medical Diagnostic Assistant",
                 bg=C["navy"], fg="white", font=self.f_heading,
                 anchor="w", padx=24).pack(side="left", fill="y")
        self._sess_lbl = tk.Label(self._header, text="",
                                  bg=C["navy"], fg="#8BA3CC",
                                  font=self.f_small, anchor="e", padx=24)
        self._sess_lbl.pack(side="right", fill="y")
        self._stepbar = tk.Frame(self, bg=C["surface2"], height=34)
        self._stepbar.pack(fill="x")
        self._stepbar.pack_propagate(False)
        self._step_lbls = []
        for i, s in enumerate(["Patient Info", "Symptoms", "Vitals", "Diagnosis"]):
            lbl = tk.Label(self._stepbar, text=f"○  {s}",
                           bg=C["surface2"], fg=C["text_muted"],
                           font=self.f_small, padx=14)
            lbl.pack(side="left")
            self._step_lbls.append(lbl)
        outer = tk.Frame(self, bg=C["bg"])
        outer.pack(fill="both", expand=True)
        self._canvas   = tk.Canvas(outer, bg=C["bg"], highlightthickness=0)
        self._scrollbar = tk.Scrollbar(outer, orient="vertical",
                                       command=self._canvas.yview)
        self._canvas.configure(yscrollcommand=self._scrollbar.set)
        self._scrollbar.pack(side="right", fill="y")
        self._canvas.pack(side="left", fill="both", expand=True)
        self._content = tk.Frame(self._canvas, bg=C["bg"])
        self._content_window = self._canvas.create_window(
            (0, 0), window=self._content, anchor="nw")
        self._content.bind("<Configure>",  self._on_frame_configure)
        self._canvas.bind("<Configure>",   self._on_canvas_configure)
        self._canvas.bind_all("<MouseWheel>", self._on_mousewheel)
        self._bottom = tk.Frame(self, bg=C["surface2"], height=44)
        self._bottom.pack(fill="x", side="bottom")
        self._bottom.pack_propagate(False)
        self._status_var = tk.StringVar(value="")
        tk.Label(self._bottom, textvariable=self._status_var,
                 bg=C["surface2"], fg=C["text_muted"],
                 font=self.f_small, anchor="w", padx=24).pack(side="left", fill="y")
    def _on_frame_configure(self, e):
        self._canvas.configure(scrollregion=self._canvas.bbox("all"))
    def _on_canvas_configure(self, e):
        self._canvas.itemconfig(self._content_window, width=e.width)
    def _on_mousewheel(self, e):
        self._canvas.yview_scroll(int(-1 * (e.delta / 120)), "units")
    def _set_step(self, active):
        for i, lbl in enumerate(self._step_lbls):
            txt = lbl.cget("text")[1:]
            if i == active:
                lbl.config(text="●" + txt, fg=C["navy"],
                           font=font.Font(
                               family="Segoe UI" if os.name == "nt" else "Helvetica Neue",
                               size=9, weight="bold"))
            else:
                lbl.config(text="○" + txt, fg=C["text_muted"], font=self.f_small)
    def _clear(self):
        for w in self._content.winfo_children():
            w.destroy()
        self._canvas.yview_moveto(0)
    def _status(self, msg):
        self._status_var.set(msg)
    def _pad(self, h=8):
        tk.Frame(self._content, bg=C["bg"], height=h).pack(fill="x")
    def _card(self, **kw):
        return tk.Frame(self._content, bg=C["surface"],
                        highlightbackground=C["border"],
                        highlightthickness=1, **kw)
    def _lbl(self, parent, text, style="body", **kw):
        styles = {
            "title":   dict(font=self.f_title,   fg=C["text"],       bg=parent["bg"]),
            "heading": dict(font=self.f_heading,  fg=C["navy"],       bg=parent["bg"]),
            "body":    dict(font=self.f_body,     fg=C["text"],       bg=parent["bg"]),
            "muted":   dict(font=self.f_small,    fg=C["text_muted"], bg=parent["bg"]),
            "mono":    dict(font=self.f_mono,     fg=C["navy"],       bg=parent["bg"]),
        }
        cfg = {**styles.get(style, styles["body"]), **kw}
        return tk.Label(parent, text=text, **cfg)
    def _btn(self, parent, text, cmd, primary=True, width=12):
        bg  = C["accent"]     if primary else C["surface"]
        fg  = "white"          if primary else C["navy"]
        hbg = C["navy_light"] if primary else C["surface2"]
        b = tk.Button(parent, text=text, command=cmd,
                      font=self.f_btn, fg=fg, bg=bg,
                      activeforeground=fg, activebackground=hbg,
                      relief="flat", bd=0, cursor="hand2",
                      padx=18, pady=9, width=width)
        b.bind("<Enter>", lambda e: b.config(bg=hbg))
        b.bind("<Leave>", lambda e: b.config(bg=bg))
        return b
    def _entry_widget(self, parent, textvariable=None, width=30):
        return tk.Entry(parent, textvariable=textvariable,
                        font=self.f_body, fg=C["text"],
                        bg=C["surface"], insertbackground=C["navy"],
                        relief="flat", bd=0,
                        highlightthickness=1,
                        highlightbackground=C["border"],
                        highlightcolor=C["navy"],
                        width=width)
    def _tag(self, parent, text, state=None):
        display = text.replace("_", " ")
        if state is True:
            fg, bg, sym = C["tag_yes"], C["tag_bg_yes"], "✓"
        elif state is False:
            fg, bg, sym = C["tag_no"],  C["tag_bg_no"],  "✗"
        else:
            fg, bg, sym = C["text_muted"], C["surface2"], "·"
        return tk.Label(parent, text=f" {sym} {display} ",
                        font=self.f_tag, fg=fg, bg=bg,
                        padx=4, pady=3,
                        highlightbackground=fg, highlightthickness=1)
    def _show_welcome(self):
        self._clear()
        self._set_step(0)
        self._status("Enter your name to begin the consultation.")
        self._pad(40)
        self._lbl(self._content, "Diagnostic Consultation",
                  style="title").pack()
        self._pad(6)
        self._lbl(self._content,
                  "A structured symptom checker powered by\n"
                  "Prolog logic · Lisp NLP · Python session management",
                  style="muted", justify="center").pack()
        self._pad(28)
        card = self._card()
        card.pack(padx=80, ipadx=24, ipady=4)
        self._lbl(card, "Patient Name", style="muted",
                  bg=C["surface"]).pack(anchor="w", padx=20, pady=(20, 4))
        self._name_var = tk.StringVar()
        ent = self._entry_widget(card, textvariable=self._name_var)
        ent.pack(padx=20, pady=(0, 16))
        ent.focus()
        self._btn(card, "Begin  →", self._on_name_submit, width=14).pack(pady=(0, 20))
        ent.bind("<Return>", lambda e: self._on_name_submit())
        self._pad(24)
        self._lbl(self._content,
                  "⚠  Not a substitute for professional medical advice.",
                  style="muted", fg=C["warn"], justify="center").pack()
    def _on_name_submit(self):
        name = self._name_var.get().strip() or "Patient"
        self._session = BackendSession(name)
        self._sess_lbl.config(text=f"Session  {self._session.session_id}")
        self._show_freetext()
    def _show_freetext(self):
        self._clear()
        self._set_step(0)
        self._status("Describe symptoms freely — Lisp NLP will extract them.")
        self._pad(12)
        self._lbl(self._content,
                  f"Hello, {self._session.patient_name}.",
                  style="heading").pack(anchor="w", padx=32)
        self._pad(4)
        self._lbl(self._content,
                  "Start by describing how you feel in your own words.",
                  style="muted").pack(anchor="w", padx=32)
        self._pad(16)
        card = self._card()
        card.pack(fill="x", padx=32)
        self._lbl(card, "How are you feeling?",
                  style="body", bg=C["surface"]).pack(anchor="w", padx=20, pady=(16, 6))
        txt_frame = tk.Frame(card, bg=C["surface"],
                             highlightbackground=C["border"],
                             highlightthickness=1)
        txt_frame.pack(padx=20, pady=(0, 8), fill="x")
        self._free_text = tk.Text(txt_frame, font=self.f_body,
                                  fg=C["text"], bg=C["surface"],
                                  relief="flat", bd=0,
                                  insertbackground=C["navy"],
                                  height=4, wrap="word",
                                  padx=10, pady=8)
        self._free_text.pack(fill="x")
        self._free_text.focus()
        self._lbl(card,
                  'e.g.  "I have a fever, my throat hurts and I feel really tired"',
                  style="muted", bg=C["surface"],
                  fg=C["text_muted"]).pack(anchor="w", padx=20, pady=(0, 16))
        self._pad(12)
        row = tk.Frame(self._content, bg=C["bg"])
        row.pack(anchor="e", padx=32)
        self._btn(row, "Skip", self._on_freetext_skip,
                  primary=False, width=8).pack(side="left", padx=6)
        self._btn(row, "Analyse  →", self._on_freetext_submit,
                  width=12).pack(side="left")
    def _on_freetext_skip(self):
        self._session.log.log("Free-text description", "(skipped)")
        self._show_questions()
    def _on_freetext_submit(self):
        raw = self._free_text.get("1.0", "end").strip()
        if not raw:
            self._on_freetext_skip()
            return
        self._session.log.log("Free-text description", raw)
        self._status("Processing with Lisp NLP engine…")
        def _work():
            symptoms = self._session.call_lisp_processor(raw)
            for s in symptoms:
                if not self._session.record.already_asked(s):
                    self._session.record.add_symptom(s)
            self.after(0, lambda: self._after_freetext(symptoms))
        threading.Thread(target=_work, daemon=True).start()
    def _after_freetext(self, detected):
        self._status("")
        if detected:
            self._show_detected(detected)
        else:
            self._show_questions()
    def _show_detected(self, detected):
        self._clear()
        self._pad(12)
        self._lbl(self._content, "Symptoms Detected",
                  style="heading").pack(anchor="w", padx=32)
        self._pad(4)
        self._lbl(self._content,
                  "The Lisp processor identified these from your description:",
                  style="muted").pack(anchor="w", padx=32)
        self._pad(14)
        row = tk.Frame(self._content, bg=C["bg"])
        row.pack(anchor="w", padx=32)
        for s in detected:
            self._tag(row, s, state=True).pack(side="left", padx=3, pady=3)
        self._pad(20)
        self._btn(self._content, "Continue  →",
                  self._show_questions, width=12).pack(anchor="e", padx=32)
    def _show_questions(self):
        self._clear()
        self._set_step(1)
        while self._question_idx < len(QUESTION_ORDER):
            s = QUESTION_ORDER[self._question_idx]
            if not self._session.record.already_asked(s):
                break
            self._question_idx += 1
        if (self._question_idx >= len(QUESTION_ORDER)
                or self._questions_asked >= self._max_questions):
            self._show_vitals()
            return
        qdef    = QUESTIONS[self._question_idx]
        self._status(f"Question {self._questions_asked + 1} of up to {self._max_questions}")
        prog = tk.Frame(self._content, bg=C["surface2"], height=4)
        prog.pack(fill="x")
        frac = self._questions_asked / self._max_questions
        tk.Frame(prog, bg=C["accent"], height=4).place(relwidth=frac, relheight=1.0)
        self._pad(16)
        self._lbl(self._content, "Symptom Assessment",
                  style="heading").pack(anchor="w", padx=32)
        self._pad(10)
        tag_row = tk.Frame(self._content, bg=C["bg"])
        tag_row.pack(anchor="w", padx=32, fill="x")
        shown = 0
        for s in QUESTION_ORDER[:20]:
            if shown >= 20:
                break
            if self._session.record.has_symptom(s):
                self._tag(tag_row, s, True).pack(side="left", padx=2, pady=2)
                shown += 1
            elif self._session.record.already_asked(s):
                self._tag(tag_row, s, False).pack(side="left", padx=2, pady=2)
                shown += 1
        self._pad(16)
        q_type = qdef.get("q_type", "yesno")
        if q_type == "yesno":
            self._render_yesno(qdef)
        elif q_type == "scale":
            self._render_scale(qdef)
        elif q_type == "choice":
            self._render_choice(qdef)
    def _q_header(self, qdef):
        card = self._card()
        card.pack(fill="x", padx=32)
        tk.Frame(card, bg=C["navy"], height=4).pack(fill="x")
        inner = tk.Frame(card, bg=C["surface"])
        inner.pack(fill="both", padx=24, pady=20)
        self._lbl(inner, qdef["question"],
                  style="heading", bg=C["surface"]).pack(anchor="w", pady=(4, 6))
        desc = qdef.get("description", "")
        if desc:
            fg = C["danger"] if "⚠" in desc else C["text_muted"]
            self._lbl(inner, desc, style="muted", bg=C["surface"], fg=fg,
                      wraplength=680, justify="left").pack(anchor="w", pady=(0, 14))
        return inner
    def _render_yesno(self, qdef):
        inner   = self._q_header(qdef)
        symptom = qdef["symptom"]
        row     = tk.Frame(inner, bg=C["surface"])
        row.pack(anchor="w", pady=(4, 8))
        self._btn(row, "Yes", lambda: self._submit_yesno(symptom, True),
                  primary=True,  width=8).pack(side="left", padx=(0, 10))
        self._btn(row, "No",  lambda: self._submit_yesno(symptom, False),
                  primary=False, width=8).pack(side="left")
    def _submit_yesno(self, symptom, yes):
        if yes:
            self._session.record.add_symptom(symptom)
        else:
            self._session.record.deny_symptom(symptom)
        self._session.log.log(QUESTION_MAP[symptom]["question"],
                              "yes" if yes else "no")
        self._advance_question()
    def _render_scale(self, qdef):
        inner   = self._q_header(qdef)
        symptom = qdef["symptom"]
        lo, hi  = qdef["scale_min"], qdef["scale_max"]
        unit    = qdef.get("unit", "")
        mid     = (lo + hi) // 2
        val_var = tk.IntVar(value=mid)
        disp = tk.Label(inner,
                        text=f"{mid}{unit}",
                        font=font.Font(family="Georgia", size=26, weight="bold"),
                        fg=C["navy"], bg=C["surface"])
        disp.pack(anchor="w", pady=(0, 6))
        def _on_slide(v):
            disp.config(text=f"{int(float(v))}{unit}")
        slider = tk.Scale(inner, from_=lo, to=hi, orient="horizontal",
                          variable=val_var, command=_on_slide,
                          font=self.f_scale, fg=C["navy"], bg=C["surface"],
                          troughcolor=C["surface2"], highlightthickness=0,
                          sliderlength=24, length=520,
                          showvalue=False, relief="flat")
        slider.pack(fill="x", pady=(2, 4))
        lbl_row = tk.Frame(inner, bg=C["surface"])
        lbl_row.pack(fill="x")
        left_l, right_l = qdef.get("scale_labels", ("", ""))
        tk.Label(lbl_row, text=left_l,  font=self.f_scale,
                 fg=C["text_muted"], bg=C["surface"]).pack(side="left")
        tk.Label(lbl_row, text=right_l, font=self.f_scale,
                 fg=C["text_muted"], bg=C["surface"]).pack(side="right")
        self._pad(4)
        btn_row = tk.Frame(inner, bg=C["surface"])
        btn_row.pack(anchor="w", pady=(10, 4))
        def _submit_scale():
            v        = val_var.get()
            inverted = qdef.get("inverted", False)
            threshold = qdef["threshold"]
            confirmed = (v <= threshold) if inverted else (v >= threshold)
            high_thr = qdef.get("high_threshold")
            high_sym = qdef.get("high_symptom")
            if confirmed:
                self._session.record.add_symptom(symptom)
                if high_thr and high_sym:
                    if (v <= high_thr) if inverted else (v >= high_thr):
                        self._session.record.add_symptom(high_sym)
            else:
                self._session.record.deny_symptom(symptom)
            if symptom == "fever":
                self._session.record.set_vital("temperature_celsius", v)
            self._session.log.log(qdef["question"], f"{v}{unit}")
            self._advance_question()
        self._btn(btn_row, "Next  →", _submit_scale,
                  primary=True, width=10).pack(side="left")
    def _render_choice(self, qdef):
        inner   = self._q_header(qdef)
        symptom = qdef["symptom"]
        multi   = qdef.get("multi", False)
        options = qdef["options"]  
        opt_frame = tk.Frame(inner, bg=C["surface"])
        opt_frame.pack(fill="x", pady=(0, 8))
        if multi:
            selected = {}   
            tile_refs = {}  
            def _toggle(lbl, fr, ind):
                selected[lbl] = not selected.get(lbl, False)
                is_sel = selected[lbl]
                none_lbl = next((o[0] for o in options if o[1] is None), None)
                if is_sel:
                    fr.config(highlightbackground=C["select_bdr"], bg=C["select_bg"])
                    ind.config(text="✓", fg=C["accent"], bg=C["select_bg"])
                    if lbl != none_lbl and none_lbl and selected.get(none_lbl):
                        selected[none_lbl] = False
                        nf, ni = tile_refs[none_lbl]
                        nf.config(highlightbackground=C["border"], bg=C["surface"])
                        ni.config(text="○", fg=C["text_muted"], bg=C["surface"])
                    if lbl == none_lbl:
                        for other_lbl, (of, oi) in tile_refs.items():
                            if other_lbl != lbl and selected.get(other_lbl):
                                selected[other_lbl] = False
                                of.config(highlightbackground=C["border"], bg=C["surface"])
                                oi.config(text="○", fg=C["text_muted"], bg=C["surface"])
                else:
                    fr.config(highlightbackground=C["border"], bg=C["surface"])
                    ind.config(text="○", fg=C["text_muted"], bg=C["surface"])
            for label, _ in options:
                row = tk.Frame(opt_frame, bg=C["surface"],
                               highlightbackground=C["border"],
                               highlightthickness=1, cursor="hand2")
                row.pack(fill="x", pady=3, padx=4)
                ind = tk.Label(row, text="○", font=self.f_option,
                               fg=C["text_muted"], bg=C["surface"], width=3)
                ind.pack(side="left", padx=(8, 4), pady=7)
                tk.Label(row, text=label, font=self.f_option,
                         fg=C["text"], bg=C["surface"],
                         anchor="w").pack(side="left", fill="x", pady=7)
                tile_refs[label] = (row, ind)
                row.bind("<Button-1>",
                         lambda e, lb=label, fr=row, i=ind: _toggle(lb, fr, i))
                ind.bind("<Button-1>",
                         lambda e, lb=label, fr=row, i=ind: _toggle(lb, fr, i))
            def _submit_multi():
                chosen = [lb for lb, sel in selected.items() if sel]
                label_map = {lb: sym for lb, sym in options}
                confirmed_syms = {label_map[lb] for lb in chosen
                                  if label_map.get(lb) is not None}
                if not confirmed_syms:
                    self._session.record.deny_symptom(symptom)
                else:
                    for sym in confirmed_syms:
                        self._session.record.add_symptom(sym)
                    self._session.record.add_symptom(symptom)
                self._session.log.log(qdef["question"],
                                      ", ".join(chosen) if chosen else "nothing selected")
                self._advance_question()
            self._pad(4)
            self._btn(inner, "Next  →", _submit_multi,
                      primary=True, width=10).pack(anchor="w", pady=(6, 0))
        else:
            selected_lbl = tk.StringVar(value="")
            tile_refs    = {}
            def _select(lbl, fr, ind):
                for other, (of, oi) in tile_refs.items():
                    of.config(highlightbackground=C["border"], bg=C["surface"])
                    oi.config(text="○", fg=C["text_muted"], bg=C["surface"])
                fr.config(highlightbackground=C["select_bdr"], bg=C["select_bg"])
                ind.config(text="●", fg=C["accent"], bg=C["select_bg"])
                selected_lbl.set(lbl)
            for label, _ in options:
                row = tk.Frame(opt_frame, bg=C["surface"],
                               highlightbackground=C["border"],
                               highlightthickness=1, cursor="hand2")
                row.pack(fill="x", pady=3, padx=4)
                ind = tk.Label(row, text="○", font=self.f_option,
                               fg=C["text_muted"], bg=C["surface"], width=3)
                ind.pack(side="left", padx=(8, 4), pady=7)
                tk.Label(row, text=label, font=self.f_option,
                         fg=C["text"], bg=C["surface"],
                         anchor="w").pack(side="left", fill="x", pady=7)
                tile_refs[label] = (row, ind)
                row.bind("<Button-1>",
                         lambda e, lb=label, fr=row, i=ind: _select(lb, fr, i))
                ind.bind("<Button-1>",
                         lambda e, lb=label, fr=row, i=ind: _select(lb, fr, i))
            def _submit_single():
                chosen = selected_lbl.get()
                if not chosen:
                    return   
                label_map = {lb: sym for lb, sym in options}
                sym = label_map.get(chosen)
                if sym is None:
                    self._session.record.deny_symptom(symptom)
                else:
                    self._session.record.add_symptom(sym)
                    self._session.record.add_symptom(symptom)
                self._session.log.log(qdef["question"], chosen)
                self._advance_question()
            self._pad(4)
            self._btn(inner, "Next  →", _submit_single,
                      primary=True, width=10).pack(anchor="w", pady=(6, 0))
    def _advance_question(self):
        self._questions_asked += 1
        self._question_idx    += 1
        self._status("Consulting logic engine…")
        def _prolog():
            nq = self._session.call_prolog_next_question()
            self.after(0, lambda: self._after_prolog(nq))
        threading.Thread(target=_prolog, daemon=True).start()
    def _after_prolog(self, next_q):
        self._status("")
        if next_q != "none" and next_q in QUESTION_ORDER:
            try:
                idx = QUESTION_ORDER.index(next_q)
                if not self._session.record.already_asked(next_q):
                    self._question_idx = idx
            except ValueError:
                pass
        self._show_questions()
    def _show_vitals(self):
        self._clear()
        self._set_step(2)
        self._status("Optional — helps improve accuracy.")
        self._pad(16)
        self._lbl(self._content, "A Few More Details",
                  style="heading").pack(anchor="w", padx=32)
        self._pad(4)
        self._lbl(self._content,
                  "These are optional but help narrow the diagnosis.",
                  style="muted").pack(anchor="w", padx=32)
        self._pad(16)
        card = self._card()
        card.pack(fill="x", padx=32)
        inner = tk.Frame(card, bg=C["surface"])
        inner.pack(fill="both", padx=24, pady=20)
        has_temp = "temperature_celsius" in self._session.record.vital_signs
        if not has_temp:
            self._lbl(inner, "Body Temperature (°C)",
                      style="body", bg=C["surface"]).pack(anchor="w", pady=(4, 6))
            self._temp_var = tk.StringVar()
            ent = self._entry_widget(inner, textvariable=self._temp_var, width=14)
            ent.pack(anchor="w", pady=(0, 8))
            ent.focus()
            ent.bind("<Return>", lambda e: self._on_vitals_submit())
            self._lbl(inner, "e.g.  37.5",
                      style="muted", bg=C["surface"]).pack(anchor="w", pady=(0, 8))
        else:
            temp = self._session.record.vital_signs["temperature_celsius"]
            self._lbl(inner,
                      f"✓  Temperature already recorded: {temp}°C",
                      style="muted", bg=C["surface"],
                      fg=C["accent"]).pack(anchor="w", pady=(4, 12))
            self._temp_var = tk.StringVar()
        tk.Frame(inner, bg=C["border"], height=1).pack(fill="x", pady=(4, 12))
        self._lbl(inner, "How long have you had these symptoms?",
                  style="body", bg=C["surface"]).pack(anchor="w", pady=(0, 6))
        self._duration_var = tk.StringVar()
        dur_ent = self._entry_widget(inner,
                                     textvariable=self._duration_var, width=30)
        dur_ent.pack(anchor="w", pady=(0, 6))
        self._lbl(inner, "e.g.  2 days,  1 week,  since yesterday",
                  style="muted", bg=C["surface"]).pack(anchor="w")
        self._pad(16)
        row = tk.Frame(self._content, bg=C["bg"])
        row.pack(anchor="e", padx=32)
        self._btn(row, "Skip", self._on_vitals_skip,
                  primary=False, width=8).pack(side="left", padx=6)
        self._btn(row, "Run Diagnosis  →", self._on_vitals_submit,
                  width=16).pack(side="left")
    def _on_vitals_skip(self):
        self._session.log.log("Vitals", "(skipped)")
        self._run_diagnosis()
    def _on_vitals_submit(self):
        val = self._temp_var.get().strip()
        if val:
            try:
                self._session.record.set_vital("temperature_celsius", float(val))
                self._session.log.log("Body temperature (°C)", val)
            except ValueError:
                pass
        dur = self._duration_var.get().strip()
        if dur:
            self._session.record.set_detail("symptom_duration", dur)
            self._session.log.log("Symptom duration", dur)
        self._run_diagnosis()
    def _run_diagnosis(self):
        self._clear()
        self._set_step(3)
        self._status("Running Prolog diagnostic engine…")
        self._pad(40)
        card = self._card()
        card.pack(padx=80, ipadx=24, ipady=24)
        self._loading_var = tk.StringVar(value="Consulting knowledge base…")
        self._lbl(card, "Analysing Symptoms",
                  style="heading", bg=C["surface"]).pack(pady=(16, 8))
        tk.Label(card, textvariable=self._loading_var,
                 font=self.f_small, fg=C["text_muted"],
                 bg=C["surface"]).pack(pady=(0, 16))
        msgs = ["Writing Prolog facts…", "Consulting knowledge base…",
                "Running inference rules…", "Evaluating severity…",
                "Building report…"]
        self._li = 0
        def _cycle():
            if not hasattr(self, "_done"):
                self._loading_var.set(msgs[self._li % len(msgs)])
                self._li += 1
                self.after(600, _cycle)
        _cycle()
        def _work():
            d, raw = self._session.call_prolog_diagnosis()
            self.after(0, lambda: self._show_result(d, raw))
        threading.Thread(target=_work, daemon=True).start()
    def _show_result(self, diag, raw_output):
        self._done = True
        self._clear()
        self._set_step(3)
        self._status("Consultation complete.")
        label, severity, advice = DIAGNOSIS_INFO.get(
            diag, (diag.replace("_", " ").title(), "unknown", "Consult a doctor."))
        sev_fg, sev_bg = SEVERITY_COLORS.get(severity, (C["text_muted"], C["surface2"]))
        self._pad(16)
        card = self._card()
        card.pack(fill="x", padx=32)
        tk.Frame(card, bg=sev_fg, height=6).pack(fill="x")
        inner = tk.Frame(card, bg=C["surface"])
        inner.pack(fill="both", padx=24, pady=20)
        self._lbl(inner, "Primary Diagnosis", style="muted",
                  bg=C["surface"]).pack(anchor="w", pady=(0, 4))
        self._lbl(inner, label, style="title",
                  bg=C["surface"], fg=C["navy"]).pack(anchor="w", pady=(0, 10))
        tk.Label(inner, text=f"  {severity.upper()}  ",
                 font=self.f_small, fg=sev_fg, bg=sev_bg,
                 padx=8, pady=4,
                 highlightbackground=sev_fg,
                 highlightthickness=1).pack(anchor="w", pady=(0, 14))
        tk.Frame(inner, bg=C["border"], height=1).pack(fill="x", pady=(0, 12))
        self._lbl(inner, "Recommendation", style="muted",
                  bg=C["surface"]).pack(anchor="w", pady=(0, 4))
        self._lbl(inner, advice, style="body",
                  bg=C["surface"], wraplength=580,
                  justify="left").pack(anchor="w", pady=(0, 8))
        dur = self._session.record.extra_details.get("symptom_duration")
        if dur:
            tk.Frame(inner, bg=C["border"], height=1).pack(fill="x", pady=(8, 8))
            self._lbl(inner, f"Symptom duration reported: {dur}",
                      style="muted", bg=C["surface"]).pack(anchor="w")
        self._pad(12)
        rec = self._session.record
        sum_card = self._card()
        sum_card.pack(fill="x", padx=32)
        s_inner = tk.Frame(sum_card, bg=C["surface"])
        s_inner.pack(fill="both", padx=20, pady=14)
        self._lbl(s_inner, "Confirmed Symptoms", style="muted",
                  bg=C["surface"]).pack(anchor="w", pady=(0, 8))
        row = tk.Frame(s_inner, bg=C["surface"])
        row.pack(anchor="w", fill="x")
        confirmed = [s for s in ALL_SYMPTOMS if rec.has_symptom(s)]
        denied    = [s for s in QUESTION_ORDER
                     if rec.already_asked(s) and not rec.has_symptom(s)]
        if confirmed:
            for sym in confirmed:
                self._tag(row, sym, True).pack(side="left", padx=2, pady=2)
        else:
            self._lbl(row, "None confirmed", style="muted",
                      bg=C["surface"]).pack(side="left")
        if denied:
            self._pad(4)
            row2 = tk.Frame(s_inner, bg=C["surface"])
            row2.pack(anchor="w", fill="x")
            self._lbl(row2, "Denied: ", style="muted",
                      bg=C["surface"]).pack(side="left")
            for sym in denied[:10]:
                self._tag(row2, sym, False).pack(side="left", padx=2, pady=2)
        self._pad(12)
        log_entries = self._session.log.entries()
        if log_entries:
            log_card = self._card()
            log_card.pack(fill="x", padx=32)
            log_inner = tk.Frame(log_card, bg=C["surface"])
            log_inner.pack(fill="both", padx=20, pady=14)
            self._lbl(log_inner, "Consultation Log", style="muted",
                      bg=C["surface"]).pack(anchor="w", pady=(0, 8))
            for i, e in enumerate(log_entries):
                row = tk.Frame(log_inner, bg=C["surface"])
                row.pack(fill="x", pady=1)
                tk.Label(row,
                         text=f"[{e['time']}]  {e['question']}:  {e['answer']}",
                         font=self.f_mono, fg=C["navy"],
                         bg=C["surface2"] if i % 2 == 0 else C["surface"],
                         anchor="w", padx=8, pady=3).pack(fill="x")
        self._pad(12)
        if raw_output.strip():
            self._raw_vis = False
            toggle = tk.Label(self._content,
                              text="▶  Show Prolog engine output",
                              font=self.f_small, fg=C["accent"],
                              bg=C["bg"], cursor="hand2", padx=32)
            toggle.pack(anchor="w")
            raw_card = self._card()
            raw_txt  = tk.Text(raw_card, font=self.f_mono,
                               fg=C["navy"], bg=C["surface2"],
                               relief="flat", bd=0, height=8, wrap="word",
                               padx=12, pady=10, state="disabled")
            raw_txt.config(state="normal")
            raw_txt.insert("end", raw_output.strip())
            raw_txt.config(state="disabled")
            def _toggle(e=None):
                self._raw_vis = not self._raw_vis
                if self._raw_vis:
                    raw_card.pack(fill="x", padx=32, pady=(0, 4))
                    raw_txt.pack(fill="x")
                    toggle.config(text="▼  Hide Prolog engine output")
                else:
                    raw_card.pack_forget()
                    toggle.config(text="▶  Show Prolog engine output")
            toggle.bind("<Button-1>", _toggle)
        self._pad(12)
        disc = tk.Frame(self._content, bg=C["warn_lt"],
                        highlightbackground=C["warn"], highlightthickness=1)
        disc.pack(fill="x", padx=32)
        self._lbl(disc,
                  "⚠  This is not a substitute for professional medical advice.\n"
                  "    Please consult a qualified doctor for proper diagnosis and treatment.",
                  style="muted", bg=C["warn_lt"], fg=C["warn"],
                  justify="left").pack(padx=16, pady=10)
        self._pad(16)
        self._btn(self._content, "New Consultation",
                  self._restart, width=18).pack(anchor="e", padx=32)
        self._pad(20)
        self._session.cleanup()
    def _restart(self):
        if hasattr(self, "_done"):
            del self._done
        self._session         = None
        self._question_idx    = 0
        self._questions_asked = 0
        self._sess_lbl.config(text="")
        self._show_welcome()
if __name__ == "__main__":
    app = MedicalApp()
    app.mainloop()