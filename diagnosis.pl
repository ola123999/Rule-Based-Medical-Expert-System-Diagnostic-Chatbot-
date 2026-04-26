:- ( exists_file('patient_facts.pl')
   -> consult('patient_facts.pl')
   ;  true ).
diagnosis(covid19) :-
    symptom(fever),
    symptom(cough),
    symptom(loss_of_smell).
diagnosis(covid19) :-
    symptom(fever),
    symptom(cough),
    symptom(shortness_of_breath),
    symptom(fatigue).
diagnosis(influenza) :-
    symptom(fever),
    symptom(cough),
    symptom(fatigue),
    symptom(body_aches).
diagnosis(influenza) :-
    symptom(fever),
    symptom(chills),
    symptom(fatigue),
    symptom(headache).
diagnosis(common_cold) :-
    symptom(sneezing),
    symptom(runny_nose),
    \+ symptom(fever).
diagnosis(common_cold) :-
    symptom(sore_throat),
    symptom(runny_nose),
    symptom(sneezing).
diagnosis(strep_throat) :-
    symptom(sore_throat),
    symptom(fever),
    symptom(swollen_lymph_nodes),
    \+ symptom(cough).
diagnosis(strep_throat) :-
    symptom(sore_throat),
    symptom(fever),
    symptom(difficulty_swallowing).
diagnosis(bronchitis) :-
    symptom(cough),
    symptom(mucus_production),
    symptom(chest_discomfort).
diagnosis(bronchitis) :-
    symptom(cough),
    symptom(fatigue),
    symptom(shortness_of_breath),
    \+ symptom(fever).
diagnosis(pneumonia) :-
    symptom(fever),
    symptom(cough),
    symptom(shortness_of_breath),
    symptom(chest_pain).
diagnosis(pneumonia) :-
    symptom(high_fever),
    symptom(cough),
    symptom(mucus_production),
    symptom(fatigue).
diagnosis(tuberculosis) :-
    symptom(cough),
    symptom(night_sweats),
    symptom(weight_loss),
    symptom(fatigue).
diagnosis(tuberculosis) :-
    symptom(cough),
    symptom(blood_in_sputum),
    symptom(fever).
diagnosis(asthma) :-
    symptom(wheezing),
    symptom(shortness_of_breath),
    symptom(chest_tightness).
diagnosis(asthma) :-
    symptom(wheezing),
    symptom(cough),
    \+ symptom(fever).
diagnosis(sinusitis) :-
    symptom(facial_pain),
    symptom(nasal_congestion),
    symptom(headache).
diagnosis(sinusitis) :-
    symptom(runny_nose),
    symptom(facial_pain),
    symptom(fever).
diagnosis(tonsillitis) :-
    symptom(sore_throat),
    symptom(swollen_tonsils),
    symptom(fever).
diagnosis(tonsillitis) :-
    symptom(sore_throat),
    symptom(difficulty_swallowing),
    symptom(swollen_lymph_nodes).
diagnosis(whooping_cough) :-
    symptom(severe_cough),
    symptom(runny_nose),
    symptom(fever).
diagnosis(gastroenteritis) :-
    symptom(nausea),
    symptom(vomiting),
    symptom(diarrhea).
diagnosis(gastroenteritis) :-
    symptom(stomach_cramps),
    symptom(diarrhea),
    symptom(fatigue).
diagnosis(food_poisoning) :-
    symptom(nausea),
    symptom(vomiting),
    symptom(diarrhea),
    symptom(stomach_cramps).
diagnosis(food_poisoning) :-
    symptom(sudden_nausea),
    symptom(vomiting),
    symptom(fever).
diagnosis(appendicitis) :-
    symptom(abdominal_pain),
    symptom(nausea),
    symptom(fever),
    symptom(loss_of_appetite).
diagnosis(acid_reflux) :-
    symptom(heartburn),
    symptom(chest_pain),
    \+ symptom(fever).
diagnosis(acid_reflux) :-
    symptom(heartburn),
    symptom(regurgitation).
diagnosis(irritable_bowel_syndrome) :-
    symptom(stomach_cramps),
    symptom(bloating),
    symptom(diarrhea).
diagnosis(irritable_bowel_syndrome) :-
    symptom(abdominal_pain),
    symptom(bloating),
    symptom(constipation).
diagnosis(peptic_ulcer) :-
    symptom(abdominal_pain),
    symptom(heartburn),
    symptom(nausea),
    symptom(loss_of_appetite).
diagnosis(migraine) :-
    symptom(headache),
    symptom(nausea),
    symptom(light_sensitivity).
diagnosis(migraine) :-
    symptom(severe_headache),
    symptom(vision_changes),
    \+ symptom(fever).
diagnosis(tension_headache) :-
    symptom(headache),
    symptom(neck_stiffness),
    \+ symptom(fever),
    \+ symptom(nausea).
diagnosis(meningitis) :-
    symptom(severe_headache),
    symptom(fever),
    symptom(neck_stiffness),
    symptom(light_sensitivity).
diagnosis(meningitis) :-
    symptom(headache),
    symptom(fever),
    symptom(stiff_neck),
    symptom(vomiting).
diagnosis(vertigo) :-
    symptom(dizziness),
    symptom(balance_problems),
    \+ symptom(fever).
diagnosis(vertigo) :-
    symptom(dizziness),
    symptom(nausea),
    symptom(ear_ringing).
diagnosis(hypertension) :-
    symptom(headache),
    symptom(dizziness),
    symptom(blurred_vision).
diagnosis(heart_attack) :-
    symptom(chest_pain),
    symptom(shortness_of_breath),
    symptom(left_arm_pain).
diagnosis(heart_attack) :-
    symptom(severe_chest_pain),
    symptom(sweating),
    symptom(nausea).
diagnosis(angina) :-
    symptom(chest_pain),
    symptom(shortness_of_breath),
    \+ symptom(fever),
    \+ symptom(cough).
diagnosis(allergic_reaction) :-
    symptom(rash),
    symptom(itching),
    \+ symptom(fever).
diagnosis(allergic_reaction) :-
    symptom(hives),
    symptom(sneezing),
    symptom(itchy_eyes).
diagnosis(eczema) :-
    symptom(rash),
    symptom(itching),
    symptom(dry_skin).
diagnosis(psoriasis) :-
    symptom(scaly_skin),
    symptom(rash),
    symptom(itching).
diagnosis(chickenpox) :-
    symptom(rash),
    symptom(fever),
    symptom(itching),
    symptom(fatigue).
diagnosis(measles) :-
    symptom(rash),
    symptom(fever),
    symptom(cough),
    symptom(runny_nose).
diagnosis(shingles) :-
    symptom(rash),
    symptom(burning_pain),
    symptom(itching).
diagnosis(urticaria) :-
    symptom(hives),
    symptom(itching),
    \+ symptom(fever).
diagnosis(contact_dermatitis) :-
    symptom(rash),
    symptom(itching),
    symptom(skin_redness).
diagnosis(arthritis) :-
    symptom(joint_pain),
    symptom(joint_swelling),
    symptom(stiffness).
diagnosis(arthritis) :-
    symptom(joint_pain),
    symptom(fatigue),
    \+ symptom(fever).
diagnosis(gout) :-
    symptom(joint_pain),
    symptom(joint_swelling),
    symptom(redness).
diagnosis(fibromyalgia) :-
    symptom(body_aches),
    symptom(fatigue),
    symptom(sleep_problems),
    symptom(headache).
diagnosis(back_pain) :-
    symptom(lower_back_pain),
    symptom(stiffness),
    \+ symptom(fever).
diagnosis(sciatica) :-
    symptom(lower_back_pain),
    symptom(leg_pain),
    symptom(numbness).
diagnosis(urinary_tract_infection) :-
    symptom(painful_urination),
    symptom(frequent_urination),
    symptom(pelvic_pain).
diagnosis(urinary_tract_infection) :-
    symptom(painful_urination),
    symptom(cloudy_urine),
    symptom(fever).
diagnosis(kidney_infection) :-
    symptom(back_pain),
    symptom(fever),
    symptom(painful_urination),
    symptom(nausea).
diagnosis(kidney_stones) :-
    symptom(severe_back_pain),
    symptom(painful_urination),
    symptom(nausea).
diagnosis(diabetes_type2) :-
    symptom(excessive_thirst),
    symptom(frequent_urination),
    symptom(fatigue),
    symptom(blurred_vision).
diagnosis(diabetes_type2) :-
    symptom(excessive_thirst),
    symptom(unexplained_weight_loss),
    symptom(frequent_urination).
diagnosis(hypothyroidism) :-
    symptom(fatigue),
    symptom(weight_gain),
    symptom(cold_intolerance),
    symptom(dry_skin).
diagnosis(hyperthyroidism) :-
    symptom(weight_loss),
    symptom(rapid_heartbeat),
    symptom(sweating),
    symptom(anxiety).
diagnosis(anemia) :-
    symptom(fatigue),
    symptom(pale_skin),
    symptom(shortness_of_breath),
    symptom(dizziness).
diagnosis(anxiety_disorder) :-
    symptom(anxiety),
    symptom(rapid_heartbeat),
    symptom(sweating),
    \+ symptom(fever).
diagnosis(depression) :-
    symptom(persistent_sadness),
    symptom(fatigue),
    symptom(sleep_problems),
    symptom(loss_of_appetite).
diagnosis(panic_disorder) :-
    symptom(rapid_heartbeat),
    symptom(chest_pain),
    symptom(sweating),
    symptom(dizziness).
diagnosis(conjunctivitis) :-
    symptom(red_eyes),
    symptom(itchy_eyes),
    symptom(eye_discharge).
diagnosis(ear_infection) :-
    symptom(ear_pain),
    symptom(fever),
    symptom(hearing_loss).
diagnosis(ear_infection) :-
    symptom(ear_pain),
    symptom(ear_discharge),
    \+ symptom(fever).
diagnosis(dengue_fever) :-
    symptom(high_fever),
    symptom(severe_headache),
    symptom(body_aches),
    symptom(rash).
diagnosis(malaria) :-
    symptom(high_fever),
    symptom(chills),
    symptom(sweating),
    symptom(headache).
diagnosis(mononucleosis) :-
    symptom(fatigue),
    symptom(sore_throat),
    symptom(swollen_lymph_nodes),
    symptom(fever).
diagnosis(viral_infection) :-
    symptom(fever),
    symptom(fatigue),
    \+ diagnosis(influenza),
    \+ diagnosis(covid19),
    \+ diagnosis(dengue_fever),
    \+ diagnosis(malaria),
    \+ diagnosis(mononucleosis).
diagnosis(viral_infection) :-
    symptom(fever),
    symptom(headache),
    \+ diagnosis(influenza),
    \+ diagnosis(meningitis),
    \+ diagnosis(malaria),
    \+ diagnosis(dengue_fever).
diagnosis(viral_infection) :-
    symptom(fever),
    \+ diagnosis(influenza),
    \+ diagnosis(covid19),
    \+ diagnosis(strep_throat),
    \+ diagnosis(pneumonia),
    \+ diagnosis(dengue_fever),
    \+ diagnosis(malaria).
diagnosis(tension_headache) :-
    symptom(headache),
    \+ symptom(fever),
    \+ symptom(nausea),
    \+ symptom(neck_stiffness).
diagnosis(hypertension) :-
    symptom(headache),
    symptom(dizziness),
    \+ symptom(fever).
diagnosis(viral_infection) :-
    symptom(fatigue),
    \+ symptom(fever),
    \+ diagnosis(fibromyalgia),
    \+ diagnosis(anemia),
    \+ diagnosis(hypothyroidism),
    \+ diagnosis(depression).
diagnosis(respiratory_infection) :-
    symptom(cough),
    symptom(fever),
    \+ diagnosis(pneumonia),
    \+ diagnosis(bronchitis),
    \+ diagnosis(tuberculosis).
diagnosis(respiratory_infection) :-
    symptom(cough),
    \+ symptom(fever),
    \+ diagnosis(bronchitis),
    \+ diagnosis(asthma),
    \+ diagnosis(common_cold).
diagnosis(gastrointestinal_upset) :-
    symptom(nausea),
    \+ diagnosis(gastroenteritis),
    \+ diagnosis(food_poisoning),
    \+ diagnosis(appendicitis).
diagnosis(gastrointestinal_upset) :-
    symptom(abdominal_pain),
    \+ diagnosis(appendicitis),
    \+ diagnosis(irritable_bowel_syndrome),
    \+ diagnosis(peptic_ulcer),
    \+ diagnosis(kidney_infection).
diagnosis(gastrointestinal_upset) :-
    symptom(diarrhea),
    \+ diagnosis(gastroenteritis),
    \+ diagnosis(food_poisoning),
    \+ diagnosis(irritable_bowel_syndrome).
diagnosis(skin_condition) :-
    symptom(rash),
    \+ diagnosis(chickenpox),
    \+ diagnosis(measles),
    \+ diagnosis(allergic_reaction),
    \+ diagnosis(eczema).
diagnosis(allergic_reaction) :-
    symptom(itching),
    \+ symptom(fever),
    \+ diagnosis(eczema),
    \+ diagnosis(psoriasis),
    \+ diagnosis(urticaria).
diagnosis(arthritis) :-
    symptom(joint_pain),
    \+ diagnosis(gout),
    \+ symptom(fever).
diagnosis(angina) :-
    symptom(chest_pain),
    \+ symptom(fever),
    \+ diagnosis(heart_attack),
    \+ diagnosis(acid_reflux).
diagnosis(vertigo) :-
    symptom(dizziness),
    \+ symptom(fever),
    \+ diagnosis(hypertension),
    \+ diagnosis(anemia).
diagnosis(back_pain) :-
    symptom(lower_back_pain),
    \+ diagnosis(sciatica),
    \+ diagnosis(kidney_infection).
diagnosis(back_pain) :-
    symptom(back_pain),
    \+ diagnosis(kidney_infection),
    \+ symptom(fever).
diagnosis(urinary_tract_infection) :-
    symptom(painful_urination),
    \+ diagnosis(kidney_infection),
    \+ diagnosis(kidney_stones).
diagnosis(urinary_tract_infection) :-
    symptom(frequent_urination),
    \+ diagnosis(diabetes_type2),
    \+ symptom(excessive_thirst).
diagnosis(anxiety_disorder) :-
    symptom(sweating),
    symptom(rapid_heartbeat),
    \+ symptom(fever),
    \+ diagnosis(hyperthyroidism),
    \+ diagnosis(panic_disorder).
diagnosis(viral_infection) :-
    symptom(sore_throat),
    \+ symptom(fever),
    \+ diagnosis(strep_throat),
    \+ diagnosis(tonsillitis),
    \+ diagnosis(mononucleosis).
diagnosis(common_cold) :-
    symptom(runny_nose),
    \+ symptom(fever),
    \+ diagnosis(sinusitis).
diagnosis(allergic_reaction) :-
    symptom(sneezing),
    \+ symptom(fever),
    \+ diagnosis(common_cold).
diagnosis(conjunctivitis) :-
    symptom(red_eyes),
    \+ diagnosis(conjunctivitis).
diagnosis(ear_infection) :-
    symptom(ear_pain),
    \+ diagnosis(ear_infection).
diagnosis(viral_infection) :-
    symptom(weight_loss),
    \+ diagnosis(tuberculosis),
    \+ diagnosis(diabetes_type2),
    \+ diagnosis(hyperthyroidism).
diagnosis(anxiety_disorder) :-
    symptom(anxiety),
    \+ diagnosis(panic_disorder),
    \+ diagnosis(hyperthyroidism).
diagnosis(depression) :-
    symptom(persistent_sadness),
    \+ diagnosis(depression).
diagnosis(depression) :-
    symptom(sleep_problems),
    symptom(fatigue),
    \+ diagnosis(fibromyalgia),
    \+ diagnosis(anxiety_disorder).
diagnosis(asthma) :-
    symptom(wheezing),
    \+ diagnosis(bronchitis).
diagnosis(migraine) :-
    symptom(headache),
    symptom(nausea),
    \+ symptom(fever).
diagnosis(viral_infection) :-
    symptom(fever),
    symptom(chills),
    \+ diagnosis(influenza),
    \+ diagnosis(malaria),
    \+ diagnosis(dengue_fever).
diagnosis(see_a_doctor) :-
    relevant_symptom(S),
    symptom(S),
    \+ diagnosis(viral_infection),
    \+ diagnosis(tension_headache),
    \+ diagnosis(common_cold),
    \+ diagnosis(allergic_reaction),
    \+ diagnosis(gastrointestinal_upset),
    \+ diagnosis(respiratory_infection),
    \+ diagnosis(skin_condition),
    \+ diagnosis(arthritis),
    \+ diagnosis(angina),
    \+ diagnosis(vertigo),
    \+ diagnosis(back_pain),
    \+ diagnosis(urinary_tract_infection),
    \+ diagnosis(anxiety_disorder),
    \+ diagnosis(depression),
    \+ diagnosis(conjunctivitis),
    \+ diagnosis(ear_infection),
    \+ diagnosis(asthma),
    \+ diagnosis(migraine),
    \+ diagnosis(hypertension).
diagnosis(unknown) :-
    \+ diagnosis(covid19),
    \+ diagnosis(influenza),
    \+ diagnosis(common_cold),
    \+ diagnosis(strep_throat),
    \+ diagnosis(bronchitis),
    \+ diagnosis(pneumonia),
    \+ diagnosis(tuberculosis),
    \+ diagnosis(asthma),
    \+ diagnosis(sinusitis),
    \+ diagnosis(tonsillitis),
    \+ diagnosis(whooping_cough),
    \+ diagnosis(gastroenteritis),
    \+ diagnosis(food_poisoning),
    \+ diagnosis(appendicitis),
    \+ diagnosis(acid_reflux),
    \+ diagnosis(irritable_bowel_syndrome),
    \+ diagnosis(peptic_ulcer),
    \+ diagnosis(migraine),
    \+ diagnosis(tension_headache),
    \+ diagnosis(meningitis),
    \+ diagnosis(vertigo),
    \+ diagnosis(hypertension),
    \+ diagnosis(heart_attack),
    \+ diagnosis(angina),
    \+ diagnosis(allergic_reaction),
    \+ diagnosis(eczema),
    \+ diagnosis(psoriasis),
    \+ diagnosis(chickenpox),
    \+ diagnosis(measles),
    \+ diagnosis(shingles),
    \+ diagnosis(urticaria),
    \+ diagnosis(contact_dermatitis),
    \+ diagnosis(arthritis),
    \+ diagnosis(gout),
    \+ diagnosis(fibromyalgia),
    \+ diagnosis(back_pain),
    \+ diagnosis(sciatica),
    \+ diagnosis(urinary_tract_infection),
    \+ diagnosis(kidney_infection),
    \+ diagnosis(kidney_stones),
    \+ diagnosis(diabetes_type2),
    \+ diagnosis(hypothyroidism),
    \+ diagnosis(hyperthyroidism),
    \+ diagnosis(anemia),
    \+ diagnosis(anxiety_disorder),
    \+ diagnosis(depression),
    \+ diagnosis(panic_disorder),
    \+ diagnosis(conjunctivitis),
    \+ diagnosis(ear_infection),
    \+ diagnosis(dengue_fever),
    \+ diagnosis(malaria),
    \+ diagnosis(mononucleosis),
    \+ diagnosis(viral_infection),
    \+ diagnosis(respiratory_infection),
    \+ diagnosis(gastrointestinal_upset),
    \+ diagnosis(skin_condition),
    \+ diagnosis(see_a_doctor).
severity(covid19,               critical, 'Isolate immediately. Seek urgent medical care. Monitor oxygen levels.').
severity(pneumonia,             critical, 'Seek immediate medical attention. May require hospitalization.').
severity(meningitis,            critical, 'EMERGENCY — go to hospital immediately.').
severity(heart_attack,          critical, 'EMERGENCY — call emergency services immediately.').
severity(appendicitis,          critical, 'EMERGENCY — requires urgent surgical evaluation.').
severity(tuberculosis,          high,     'See a doctor immediately. Requires long-term antibiotic treatment.').
severity(dengue_fever,          high,     'Rest, fluids, and medical monitoring. Avoid aspirin.').
severity(malaria,               high,     'Urgent antimalarial treatment needed. See a doctor.').
severity(influenza,             high,     'Rest, fluids, antivirals if caught early. See a doctor.').
severity(strep_throat,          high,     'Antibiotics required. See a doctor promptly.').
severity(kidney_infection,      high,     'Requires antibiotic treatment. See a doctor.').
severity(kidney_stones,         high,     'Seek medical care. Pain management and hydration important.').
severity(whooping_cough,        high,     'Requires antibiotics. Highly contagious — isolate.').
severity(mononucleosis,         medium,   'Rest, fluids, avoid contact sports. Monitor spleen.').
severity(bronchitis,            medium,   'Rest, fluids. See a doctor if symptoms worsen or persist.').
severity(sinusitis,             medium,   'Nasal rinse, decongestants. See a doctor if over 10 days.').
severity(tonsillitis,           medium,   'Rest and fluids. Doctor may prescribe antibiotics.').
severity(urinary_tract_infection, medium, 'Antibiotics needed. Drink plenty of water.').
severity(gastroenteritis,       medium,   'Stay hydrated. See a doctor if symptoms persist over 2 days.').
severity(food_poisoning,        medium,   'Stay hydrated. See a doctor if vomiting is severe.').
severity(diabetes_type2,        medium,   'Consult a doctor for blood sugar management plan.').
severity(hypothyroidism,        medium,   'Hormone replacement therapy needed. See an endocrinologist.').
severity(hyperthyroidism,       medium,   'Medical treatment required. See an endocrinologist.').
severity(anemia,                medium,   'Iron supplements or dietary changes. Consult a doctor.').
severity(hypertension,          medium,   'Lifestyle changes and medication may be needed. See a doctor.').
severity(angina,                medium,   'See a cardiologist. Medication and lifestyle changes needed.').
severity(fibromyalgia,          medium,   'Pain management, therapy, and lifestyle changes. See a doctor.').
severity(shingles,              medium,   'Antiviral medication helps if caught early. See a doctor.').
severity(peptic_ulcer,          medium,   'Avoid NSAIDs and spicy food. Doctor may prescribe medication.').
severity(anxiety_disorder,      medium,   'Therapy and/or medication can help. See a mental health professional.').
severity(depression,            medium,   'Therapy, medication, and support. See a mental health professional.').
severity(panic_disorder,        medium,   'Therapy and medication available. See a mental health professional.').
severity(chickenpox,            medium,   'Rest, antihistamines for itching. Avoid scratching.').
severity(measles,               medium,   'Rest and fluids. See a doctor. Highly contagious.').
severity(ear_infection,         medium,   'Doctor may prescribe antibiotics or ear drops.').
severity(migraine,              low,      'Rest in a dark, quiet room. OTC pain relief. See a doctor if frequent.').
severity(tension_headache,      low,      'OTC pain relief, rest, stress management.').
severity(common_cold,           low,      'Rest and fluids. Should resolve in 7–10 days.').
severity(acid_reflux,           low,      'Avoid trigger foods. Antacids may help. Elevate head when sleeping.').
severity(irritable_bowel_syndrome, low,   'Dietary changes, stress management, and probiotics.').
severity(allergic_reaction,     low,      'Antihistamines may help. Identify and avoid allergens.').
severity(eczema,                low,      'Moisturise regularly. Avoid irritants. Doctor may prescribe cream.').
severity(psoriasis,             low,      'Topical treatments and lifestyle changes. See a dermatologist.').
severity(urticaria,             low,      'Antihistamines help. Identify triggers.').
severity(contact_dermatitis,    low,      'Identify and avoid the irritant. Topical corticosteroids may help.').
severity(arthritis,             low,      'Pain relief, physiotherapy, and anti-inflammatory medication.').
severity(gout,                  low,      'Anti-inflammatory medication and dietary changes.').
severity(back_pain,             low,      'Rest, gentle stretching, OTC pain relief. See a doctor if persistent.').
severity(sciatica,              low,      'Physiotherapy, pain relief. See a doctor.').
severity(vertigo,               low,      'Vestibular exercises may help. See a doctor.').
severity(conjunctivitis,        low,      'Eye drops, avoid touching eyes. See a doctor if bacterial.').
severity(asthma,                low,      'Use prescribed inhaler. Avoid triggers. See a doctor.').
severity(viral_infection,       low,      'Rest and fluids. See a doctor if symptoms worsen.').
severity(respiratory_infection, low,      'Rest and fluids. See a doctor if breathing worsens.').
severity(gastrointestinal_upset,low,      'Rest, light diet, stay hydrated.').
severity(skin_condition,        low,      'Keep area clean and dry. See a dermatologist if it persists.').
severity(see_a_doctor,          low,      'Your symptoms need further evaluation. Please consult a doctor.').
severity(unknown,               low,      'No symptoms were recorded. Please describe your symptoms and try again.').
relevant_symptom(fever).
relevant_symptom(high_fever).
relevant_symptom(chills).
relevant_symptom(cough).
relevant_symptom(severe_cough).
relevant_symptom(mucus_production).
relevant_symptom(shortness_of_breath).
relevant_symptom(wheezing).
relevant_symptom(chest_pain).
relevant_symptom(chest_tightness).
relevant_symptom(chest_discomfort).
relevant_symptom(sore_throat).
relevant_symptom(difficulty_swallowing).
relevant_symptom(runny_nose).
relevant_symptom(nasal_congestion).
relevant_symptom(sneezing).
relevant_symptom(loss_of_smell).
relevant_symptom(fatigue).
relevant_symptom(body_aches).
relevant_symptom(headache).
relevant_symptom(severe_headache).
relevant_symptom(neck_stiffness).
relevant_symptom(stiff_neck).
relevant_symptom(light_sensitivity).
relevant_symptom(vision_changes).
relevant_symptom(blurred_vision).
relevant_symptom(dizziness).
relevant_symptom(balance_problems).
relevant_symptom(ear_ringing).
relevant_symptom(ear_pain).
relevant_symptom(ear_discharge).
relevant_symptom(hearing_loss).
relevant_symptom(nausea).
relevant_symptom(sudden_nausea).
relevant_symptom(vomiting).
relevant_symptom(diarrhea).
relevant_symptom(constipation).
relevant_symptom(stomach_cramps).
relevant_symptom(abdominal_pain).
relevant_symptom(bloating).
relevant_symptom(heartburn).
relevant_symptom(regurgitation).
relevant_symptom(loss_of_appetite).
relevant_symptom(excessive_thirst).
relevant_symptom(frequent_urination).
relevant_symptom(painful_urination).
relevant_symptom(cloudy_urine).
relevant_symptom(pelvic_pain).
relevant_symptom(rash).
relevant_symptom(hives).
relevant_symptom(itching).
relevant_symptom(itchy_eyes).
relevant_symptom(dry_skin).
relevant_symptom(scaly_skin).
relevant_symptom(skin_redness).
relevant_symptom(burning_pain).
relevant_symptom(red_eyes).
relevant_symptom(eye_discharge).
relevant_symptom(joint_pain).
relevant_symptom(joint_swelling).
relevant_symptom(stiffness).
relevant_symptom(redness).
relevant_symptom(lower_back_pain).
relevant_symptom(back_pain).
relevant_symptom(severe_back_pain).
relevant_symptom(leg_pain).
relevant_symptom(numbness).
relevant_symptom(left_arm_pain).
relevant_symptom(severe_chest_pain).
relevant_symptom(sweating).
relevant_symptom(night_sweats).
relevant_symptom(rapid_heartbeat).
relevant_symptom(weight_loss).
relevant_symptom(unexplained_weight_loss).
relevant_symptom(weight_gain).
relevant_symptom(cold_intolerance).
relevant_symptom(pale_skin).
relevant_symptom(blood_in_sputum).
relevant_symptom(facial_pain).
relevant_symptom(swollen_lymph_nodes).
relevant_symptom(swollen_tonsils).
relevant_symptom(anxiety).
relevant_symptom(sleep_problems).
relevant_symptom(persistent_sadness).
relevant_symptom(blood_in_urine).
priority_symptom(fever, 1).
priority_symptom(cough, 2).
priority_symptom(fatigue, 3).
priority_symptom(headache, 4).
priority_symptom(shortness_of_breath, 5).
priority_symptom(nausea, 6).
priority_symptom(rash, 7).
priority_symptom(sore_throat, 8).
priority_symptom(body_aches, 9).
priority_symptom(chills, 10).
priority_symptom(dizziness, 11).
priority_symptom(chest_pain, 12).
priority_symptom(joint_pain, 13).
priority_symptom(abdominal_pain, 14).
priority_symptom(diarrhea, 15).
priority_symptom(sneezing, 16).
priority_symptom(loss_of_smell, 17).
priority_symptom(night_sweats, 18).
priority_symptom(weight_loss, 19).
priority_symptom(painful_urination, 20).
priority_symptom(excessive_thirst, 21).
priority_symptom(sweating, 22).
priority_symptom(rapid_heartbeat, 23).
priority_symptom(itching, 24).
priority_symptom(runny_nose, 25).
priority_symptom(lower_back_pain, 26).
priority_symptom(blurred_vision, 27).
priority_symptom(swollen_lymph_nodes, 28).
priority_symptom(neck_stiffness, 29).
priority_symptom(heartburn, 30).

unasked_symptom(S) :-
    relevant_symptom(S),
    \+ symptom(S).

next_question(Q) :-
    priority_symptom(Q, _),
    unasked_symptom(Q), !.

next_question(Q) :-
    unasked_symptom(Q), !.

next_question(none) :-
    \+ unasked_symptom(_).
all_diagnoses(Diseases) :-
    findall(D, (diagnosis(D), D \= unknown), Diseases).
print_report :-
    nl,
    write('=== DIAGNOSTIC REPORT ==='), nl,
    ( diagnosis(D), D \= unknown ->
        (   write('Primary Diagnosis : '), write(D), nl,
            severity(D, Sev, Advice),
            write('Severity          : '), write(Sev), nl,
            write('Advice            : '), write(Advice), nl
        )
    ;   write('Diagnosis         : unknown'), nl,
        write('Advice            : Please consult a qualified doctor.'), nl
    ),
    nl,
    write('All Diagnoses     : '),
    all_diagnoses(All),
    write(All), nl,
    nl,
    write('Confirmed symptoms: '),
    findall(S, symptom(S), Symptoms),
    write(Symptoms), nl,
    nl,
    write('========================='), nl.

run :-
    print_report,
    next_question(Q),
    ( Q \= none ->
        (nl, write('Next question to ask: '), write(Q), nl)
    ;   (nl, write('All relevant symptoms have been assessed.'), nl)
    ).