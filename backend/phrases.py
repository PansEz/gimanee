"""Sentences the chatbot may say, with their English translations.

They come from the training answers. Each topic lists the Thai words that must
appear in the question before its phrases may be used; GENERAL has none, so its
phrases fit any question. Phrases that promise a cure are left out on purpose.

Translations that end in a comma or colon lead into the next phrase.
"""

GENERAL = {
    # Lead-ins
    "โดยทั่วไป": "In general,",
    "โดยปกติแล้ว": "Normally,",
    "ส่วนใหญ่แล้ว": "In most cases,",
    "เบื้องต้น": "To start with,",
    "ในเบื้องต้น": "To start with,",
    "แนะนำเบื้องต้นว่า": "As a first step,",
    "ในกรณีนี้": "In this case,",
    "สำหรับกรณีนี้": "In this case,",
    "ในสถานการณ์แบบนี้": "In a situation like this,",
    "ในเรื่องนี้": "On this question,",
    "จากอาการดังกล่าว": "Based on those symptoms,",
    "แนะนำว่า": "My advice:",
    "หากกังวลใจ": "If you are worried,",
    "หากไม่แน่ใจ": "If you are not sure,",
    "ถ้าไม่ดีขึ้น": "If it does not get better,",
    "ถ้าไม่มีอาการรุนแรง": "If the symptoms are not severe,",
    "หากมีอาการไม่รุนแรง": "If the symptoms are mild,",
    "ในการดูแลตัวเอง": "To look after yourself,",
    # Rest and self-care
    "พักผ่อนให้เพียงพอ": "Get enough rest.",
    "และพักผ่อนให้เพียงพอ": "Get enough rest too.",
    "ควรพักผ่อนให้เพียงพอ": "Get enough rest.",
    "ดื่มน้ำมากๆ": "Drink plenty of water.",
    "พักผ่อนและดื่มน้ำมากๆ": "Rest and drink plenty of water.",
    "พักผ่อนและดื่มน้ำมากๆ ช่วยให้หายเร็วขึ้น": "Rest and plenty of water will help you recover faster.",
    "อย่าลืมพักผ่อนและดื่มน้ำมากๆ ด้วย": "Remember to rest and drink plenty of water.",
    "ควรสังเกตอาการและพักผ่อน": "Keep an eye on your symptoms and rest.",
    "เบื้องต้นควรพักผ่อนให้มากๆ หลีกเลี่ยงสิ่งกระตุ้นที่ทำให้อาการแย่ลงและพบแพทย์":
        "To start with, rest a lot, avoid anything that makes the symptoms worse, and see a doctor.",
    "แนะนำให้ควบคุมอาหาร พักผ่อนให้เพียงพอ และลดความเครียด": "Watch what you eat, get enough rest and reduce stress.",
    "แนะนำให้พักผ่อน ดื่มน้ำมากๆ หากไม่มีไข้สูงหรืออาการรุนแรงสามารถดูแลที่บ้านได้":
        "Rest and drink plenty of water. If there is no high fever or severe symptom, you can manage this at home.",
    # Watching symptoms
    "ควรสังเกตอาการ": "Keep an eye on the symptoms.",
    "ควรเฝ้าระวังอาการ": "Watch the symptoms carefully.",
    "ควรสังเกตอาการอย่างใกล้ชิด และพบแพทย์เพื่อตรวจวินิจฉัยเพิ่มเติม":
        "Watch the symptoms closely and see a doctor for a diagnosis.",
    "และควรสังเกตอาการของตนเองอย่างใกล้ชิด": "Also watch your own symptoms closely.",
    "หากซึมลงหรืออ่อนแรงมากขึ้นให้รีบไปพบแพทย์": "If you become drowsier or weaker, see a doctor quickly.",
    "สามารถดูแลด้วยตัวเองได้ แต่ควรพบแพทย์ถ้าอาการหนักขึ้น": "You can look after this yourself, but see a doctor if it gets worse.",
    "ดูแลสุขภาพเบื้องต้นได้ แต่หากอาการแย่ลงให้ไปพบหมอ": "You can manage this yourself at first, but see a doctor if it gets worse.",
    "ดูแลตัวเองที่บ้านได้ แต่ถ้าแย่ลงให้รีบไปหาหมอ": "You can look after yourself at home, but see a doctor quickly if it gets worse.",
    "ทั้งนี้ขึ้นอยู่กับแต่ละรายบุคคลด้วย": "This varies from person to person.",
    "กรณีมีโรคประจำตัวควรระวังเป็นพิเศษ": "Take extra care if you have a long-term illness.",
    "และควรปฏิบัติตามคำแนะนำของแพทย์เสมอ": "Always follow your doctor’s advice.",
    "ควรหลีกเลี่ยงการซื้อยามารับประทานเองโดยไม่ปรึกษาแพทย์": "Avoid buying medicine for yourself without asking a doctor.",
    # Seeing a doctor
    "หากต้องหยุดงานหรือหยุดเรียนแนะนำขอใบรับรองแพทย์ได้": "If you need time off work or school, you can ask for a medical certificate.",
    "หากไม่ดีขึ้นควรพบแพทย์เพื่อรับการวินิจฉัยที่ถูกต้อง": "If it does not get better, see a doctor for a proper diagnosis.",
    "ควรพบแพทย์เพื่อหาสาเหตุและวางแผนการรักษา": "See a doctor to find the cause and plan treatment.",
    "การตรวจเลือดหรือตรวจภาพรังสีอาจช่วยวินิจฉัยได้ชัดเจนขึ้น": "A blood test or scan may give a clearer diagnosis.",
    "หากเป็นซ้ำบ่อยๆ อาจต้องได้รับการตรวจเพิ่มเติมโดยแพทย์เฉพาะทาง": "If it keeps coming back, you may need tests from a specialist.",
    "และควรปรึกษาแพทย์เพิ่มเติม": "You should also talk to a doctor.",
    "หากอาการไม่ดีขึ้นภายในสองสามวันควรไปโรงพยาบาล": "If it does not improve in two or three days, go to hospital.",
    "แนะนำให้ไปพบแพทย์เพื่อตรวจวินิจฉัยอย่างละเอียด": "See a doctor for a thorough check.",
    "ควรไปโรงพยาบาลเพื่อรับการตรวจอย่างละเอียด": "Go to hospital for a thorough check.",
    "แนะนำให้รีบไปพบแพทย์เพื่อรับการตรวจวินิจฉัยและรับการรักษาอย่างถูกต้อง":
        "See a doctor soon for a diagnosis and the right treatment.",
    "ถ้ามีอาการที่หนักขึ้นควรรีบพบแพทย์ทันที": "If it gets worse, see a doctor right away.",
    "หากอาการไม่ดีขึ้นให้ติดต่อโรงพยาบาล": "If it does not improve, contact a hospital.",
    "เพื่อความปลอดภัยควรพบแพทย์หากอาการยังคงอยู่": "To be safe, see a doctor if the symptoms continue.",
    "ควรพบแพทย์หากอาการไม่ดีขึ้น": "See a doctor if it does not improve.",
    "หากอาการไม่ดีขึ้นควรไปพบแพทย์": "If it does not improve, see a doctor.",
    "หากไม่ดีขึ้นให้ไปพบแพทย์": "If it does not improve, see a doctor.",
    "หากอาการยังไม่ดีขึ้นควรพบแพทย์": "If it still does not improve, see a doctor.",
    "ถ้าอาการยังไม่ดีขึ้นควรปรึกษาแพทย์": "If it still does not improve, talk to a doctor.",
    "ถ้ากังวลใจสามารถปรึกษาแพทย์เพิ่มเติมได้": "If you are worried, you can talk to a doctor.",
    "หากยังคงกังวลใจแนะนำปรึกษาแพทย์เพิ่มเติม": "If you are still worried, talk to a doctor.",
    "ควรพบแพทย์ทันทีหากอาการที่เป็นอยู่แย่ลงหรือไม่ดีขึ้น": "See a doctor right away if the symptoms get worse or do not improve.",
    "แต่ถ้าอาการรุนแรงหรือเรื้อรังควรรีบพบแพทย์": "If the symptoms are severe or long-lasting, see a doctor soon.",
    "หากมีอาการต่อเนื่อง ควรปรึกษาแพทย์เพื่อวางแผนการรักษาที่เหมาะสม": "If the symptoms continue, talk to a doctor about the right treatment.",
    "หากมีอาการเรื้อรังหรือรุนแรงควรรีบไปโรงพยาบาลเพื่อรักษาอย่างถูกต้อง":
        "If the symptoms are long-lasting or severe, go to hospital soon for proper treatment.",
    "หากอาการไม่ดีขึ้นภายในไม่กี่วัน": "If it does not improve within a few days,",
    "ควรพบแพทย์เฉพาะทาง": "See a specialist.",
    "หากไม่ดีขึ้นควรพบแพทย์เฉพาะทาง": "If it does not improve, see a specialist.",
    "ควรพบแพทย์เพื่อตรวจเพิ่มเติม": "See a doctor for further tests.",
    "ควรรีบพบแพทย์เพื่อประเมินอาการและรับการรักษาอย่างเหมาะสม": "See a doctor soon so the symptoms can be assessed and treated.",
    "ควรรีบไปพบแพทย์ทันทีเพื่อวินิจฉัยและรักษาอย่างถูกต้อง": "See a doctor right away for a diagnosis and the right treatment.",
    # Urgent
    "ถ้าอาการเกิดขึ้นฉับพลันควรรีบนำส่งโรงพยาบาลโดยเร็วที่สุด": "If this came on suddenly, get to a hospital as fast as possible.",
    "หากมีไข้หรืออาเจียนร่วมควรรีบพบแพทย์ทันที": "If there is also fever or vomiting, see a doctor right away.",
    "หากเริ่มหายใจลำบากให้รีบไปพบแพทย์ทันที": "If breathing becomes difficult, see a doctor right away.",
    "หากอาการรุนแรงควรรีบไปโรงพยาบาล": "If the symptoms are severe, go to hospital quickly.",
    "หากมีไข้สูงหรือหายใจลำบากควรไปโรงพยาบาลโดยเร็ว": "If you have a high fever or trouble breathing, go to hospital quickly.",
    "หากมีไข้สูงหรืออาการรุนแรงควรไปพบแพทย์": "If you have a high fever or severe symptoms, see a doctor.",
    "แต่หากมีไข้สูงหรือเหนื่อยควรไปโรงพยาบาล": "But if you have a high fever or feel breathless, go to hospital.",
    "หากมีไข้สูง หอบเหนื่อย หรืออาการไม่ดีขึ้นควรไปพบแพทย์ทันที":
        "If you have a high fever, feel breathless or are not improving, see a doctor right away.",
    "ผู้สูงอายุหรือผู้ที่มีโรคประจำตัว หากอาการไม่ดีขึ้นควรรีบพบแพทย์":
        "Older people and anyone with a long-term illness should see a doctor soon if they are not improving.",
    "สำหรับผู้สูงอายุหรือเด็กเล็ก หากอาการไม่ดีขึ้นควรไปโรงพยาบาล":
        "Older people and young children should go to hospital if they are not improving.",
}

CHILD = {
    "ถ้าเด็กไม่มีอาการรุนแรง สามารถดูแลที่บ้านและสังเกตอาการอย่างใกล้ชิด":
        "If the child has no severe symptoms, you can care for them at home and watch them closely.",
    "ในเด็กถ้าไม่มีไข้สูงหรือรับประทานอาหารได้ สามารถดูแลที่บ้านได้":
        "A child who has no high fever, or is still eating, can be cared for at home.",
}

COLD = {
    "ถ้าเป็นเพียงอาการหวัดเบื้องต้น พักผ่อนและดื่มน้ำมากๆ ก็เพียงพอ": "If it is only an early cold, rest and plenty of water are enough.",
    "ดื่มน้ำอุ่นบ่อยๆ หลีกเลี่ยงอากาศเย็น": "Drink warm water often and avoid cold air.",
    "สามารถใช้ยาลดน้ำมูกหรือยาแก้ไอเบื้องต้น และสังเกตอาการเพิ่มเติม":
        "You can start with a decongestant or cough medicine and keep watching the symptoms.",
    "หากคัดจมูกมากอาจใช้น้ำเกลือล้างจมูกช่วยบรรเทาอาการได้": "If your nose is very blocked, rinsing it with saline may help.",
    "อาการไอและน้ำมูกเกิดจากไวรัสหวัด สามารถหายเองได้": "A cough and runny nose are caused by a cold virus and can clear up on their own.",
    "อาการเหล่านี้มักหายได้เองใน 1-2 สัปดาห์": "These symptoms usually clear up on their own in 1 to 2 weeks.",
    "ถ้ามีเสมหะข้นหรือไอมากกว่า 1 สัปดาห์ควรไปพบแพทย์เพื่อตรวจเพิ่มเติม":
        "If you have thick phlegm or have been coughing for more than a week, see a doctor for tests.",
    "อาจพักผ่อนและเลี่ยงการออกไปในที่ชุมชนจนกว่าอาการจะดีขึ้น": "Rest and stay away from crowded places until you feel better.",
}

COVID = {
    "การป้องกันที่ดีที่สุดคือสวมหน้ากากและล้างมือบ่อยๆ": "The best protection is to wear a mask and wash your hands often.",
    "การตรวจเอทีเคแล้วขึ้นขีดเดียวหมายถึงไม่พบเชื้อ แต่ควรสังเกตอาการต่อไป":
        "One line on a rapid antigen test (ATK) means no virus was found, but keep watching your symptoms.",
    "การออกกำลังกายควรรอจนไม่มีอาการและพักฟื้นร่างกายประมาณสองสัปดาห์":
        "Wait until your symptoms are gone, and rest for about two weeks, before you exercise.",
    "หากสัมผัสผู้ติดเชื้อควรแยกกักตัวและสังเกตอาการตนเองอย่างน้อยเจ็ดวัน":
        "If you were in contact with an infected person, isolate and watch your symptoms for at least seven days.",
    "อาการเหล่านี้พบได้ในผู้ป่วยโควิดสิบเก้า": "These symptoms are seen in people with COVID-19.",
    "ถ้ามีอาการหรือประวัติเสี่ยงควรตรวจหาเชื้อด้วยเอทีเคหรือพีซีอาร์และแยกกักตัว":
        "If you have symptoms or were exposed, take an ATK or PCR test and isolate.",
    "หากผลตรวจเอทีเคเป็นบวกควรแยกกักตัวอย่างน้อยเจ็ดวันและแจ้งคนใกล้ชิด":
        "If an ATK is positive, isolate for at least seven days and tell people close to you.",
    "หลังหายจากโควิดสิบเก้าอาจมีอาการอ่อนเพลียต่อเนื่อง": "You may keep feeling tired after recovering from COVID-19.",
    "การติดเชื้อซ้ำอาจมีอาการรุนแรงขึ้นหรือเบาลง ขึ้นกับสุขภาพพื้นฐาน":
        "A second infection may be milder or more severe, depending on your general health.",
    "หลังฉีดวัคซีนอาจมีไข้หรือปวดกล้ามเนื้อ อาการจะดีขึ้นในหนึ่งถึงสองวัน":
        "You may have a fever or muscle pain after a vaccine. It gets better in one or two days.",
    "ผู้ที่ได้รับวัคซีนครบยังมีโอกาสติดเชื้อแต่ส่วนใหญ่อาการจะไม่รุนแรง":
        "Fully vaccinated people can still be infected, but the symptoms are usually not severe.",
    "เพื่อความปลอดภัยของทุกคนในบ้าน": "This helps keep everyone at home safe.",
}

LUNG = {
    "แนะนำให้ออกกำลังกายเบาๆ เพื่อเสริมความแข็งแรงของปอด และหลีกเลี่ยงมลพิษ": "Do light exercise to strengthen your lungs, and avoid polluted air.",
    "หากมีอาการที่กล่าวมาควรพบแพทย์เพื่อตรวจปอดและเอกซเรย์เพิ่มเติม": "If you have these symptoms, see a doctor for a lung check and an X-ray.",
    "ควรหลีกเลี่ยงการสัมผัสสารก่อภูมิแพ้และฝุ่นควันเป็นหลัก": "Above all, avoid allergens, dust and smoke.",
    "หากอาการรุนแรงหรือมีไอเป็นเลือดควรรีบไปโรงพยาบาลทันที": "If the symptoms are severe or you cough up blood, go to hospital right away.",
    "การรักษาอาจต้องใช้ยาร่วมกับการปรับพฤติกรรมเช่นหลีกเลี่ยงฝุ่นควันและการสูบบุหรี่":
        "Treatment may combine medicine with changes such as avoiding dust, smoke and cigarettes.",
    "แนะนำให้หลีกเลี่ยงการสัมผัสฝุ่นละอองและลมแรงเพื่อป้องกันอาการรุนแรงขึ้น":
        "Avoid dust and strong wind so that the symptoms do not get worse.",
}

DIGESTIVE = {
    "เบื้องต้นควรงดอาหารรสจัด มัน ทอด และเผ็ดจัด แล้วดูอาการต่อ":
        "To start with, avoid strongly flavoured, fatty, fried and very spicy food, and see how you feel.",
    **{
        f"{prefix}อาจสัมพันธ์กับ{thai} ต้องตรวจเพื่อยืนยัน": f"This may be related to {english}. You need tests to confirm it."
        for prefix in ("แบบนี้", "อาการแบบนี้")
        for thai, english in {
            "ลำไส้อักเสบ": "inflammation of the bowel",
            "ไวรัสตับอักเสบ": "viral hepatitis",
            "กรดไหลย้อน": "acid reflux",
            "ตับแข็ง": "cirrhosis of the liver",
            "โรคกระเพาะ": "gastritis or a stomach ulcer",
            "ไขมันพอกตับ": "fatty liver",
            "ท้องผูก": "constipation",
            "ตับอ่อนอักเสบ": "pancreatitis",
            "ลำไส้แปรปรวน": "irritable bowel syndrome",
            "นิ่วในถุงน้ำดี": "gallstones",
        }.items()
    },
}

JOINT = {
    "การทำกายภาพบำบัดอาจช่วยฟื้นฟูอาการได้ดี": "Physiotherapy may help you recover.",
    "การรับประทานแคลเซียมและออกกำลังกายสม่ำเสมอช่วยป้องกันได้": "Getting enough calcium and regular exercise help prevent this.",
    "ควรรักษาน้ำหนักตัวให้อยู่ในเกณฑ์เพื่อลดภาระของข้อ": "Keep a healthy weight to take the load off your joints.",
    "หากเจ็บรุนแรงหรือขยับไม่ได้ ควรไปตรวจเอกซเรย์ทันที": "If the pain is severe or you cannot move it, get an X-ray right away.",
    "การปรับท่าทางในการนั่งหรือเดินมีส่วนสำคัญในการลดอาการ": "Improving how you sit and walk makes a real difference.",
    "แนะนำให้งดใช้งานในส่วนที่ปวด": "Rest the part that hurts.",
    "ควรหลีกเลี่ยงท่าทางหรือกิจกรรมที่ทำให้อาการแย่ลง": "Avoid positions and activities that make it worse.",
    "อาการนี้อาจเกี่ยวข้องกับภาวะข้อหรือกล้ามเนื้อ": "This may be a joint or muscle problem.",
    "และหลีกเลี่ยงการใช้งานเกินความจำเป็น": "Do not use it more than you need to.",
    "เพื่อป้องกันไม่ให้อาการแย่ลง": "This helps stop it getting worse.",
}

EYE = {
    "ในการดูแลสายตา": "To look after your eyes,",
    "เพื่อสุขภาพตาที่ดี": "For healthy eyes,",
    "ควรไปพบจักษุแพทย์เพื่อตรวจวินิจฉัยและรับการรักษาอย่างเหมาะสม": "See an eye doctor for a diagnosis and the right treatment.",
    "การใส่แว่นกันแดดเมื่อออกกลางแจ้งสามารถช่วยลดความเสี่ยงได้": "Wearing sunglasses outdoors can lower the risk.",
    "หากมีอาการหนักขึ้นแนะนำพบจักษุแพทย์ทันที": "If it gets worse, see an eye doctor right away.",
    "ควรดูแลสุขภาพดวงตาโดยการกินอาหารที่มีวิตามินเอและพักสายตาอย่างเหมาะสม":
        "Look after your eyes by eating food with vitamin A and resting them properly.",
    "แนะนำให้ใช้น้ำตาเทียมช่วยบรรเทาอาการตาแห้งและพักสายตาเป็นประจำ": "Use artificial tears for dry eyes, and rest your eyes regularly.",
    "เบื้องต้นควรพักสายตาทุกๆ 30 นาทีและหลีกเลี่ยงแสงจ้าหรือการจ้องจอนานๆ":
        "To start with, rest your eyes every 30 minutes and avoid bright light and long periods at a screen.",
    "โรคนี้หากพบและรักษาตั้งแต่เนิ่นๆ จะช่วยป้องกันการสูญเสียการมองเห็นได้": "Finding and treating this early helps prevent loss of sight.",
}

GREETING = {
    "สวัสดี": "Hello.",
    "สวัสดียามเช้า": "Good morning.",
    "สวัสดียามเย็น": "Good evening.",
    "ขอบคุณ": "Thank you.",
    "ขอบคุณมาก": "Thank you very much.",
    "ยินดีต้อนรับ": "Welcome.",
    "ขอบคุณที่แวะมา": "Thank you for stopping by.",
    "มีอะไรให้ช่วยไหม": "How can I help?",
    "ยินดีช่วยเหลือเต็มที่": "I am happy to help.",
    "หากมีอะไรให้ช่วยก็บอกได้เลย": "Tell me if there is anything I can help with.",
    "หากมีข้อสงสัยเพิ่มเติมสามารถสอบถามได้": "Feel free to ask if you have more questions.",
    "ขอให้คุณสุขภาพแข็งแรงตลอดไป": "I hope you stay healthy.",
    "ขอให้สุขภาพดีเสมอ": "I wish you good health.",
    "ขอให้คุณมีวันที่สดใส": "Have a bright day.",
    "หวังว่าคุณจะรู้สึกดีขึ้น": "I hope you feel better.",
    "ยินดีที่ได้พูดคุยด้วยเช่นกัน": "It is nice to talk to you too.",
}


def about_condition(thai, english):
    """The training answers reuse the same sentences for each mental health condition."""
    see_psychiatrist = "See a psychiatrist for a diagnosis."
    return {
        f"หากสงสัยว่าเป็น{thai} ควรรีบพบแพทย์เพื่อรับการวินิจฉัย": f"If you think you have {english}, see a doctor soon for a diagnosis.",
        f"อาการที่คุณกล่าวมาอาจเกี่ยวข้องกับ{thai} ควรพบจิตแพทย์เพื่อตรวจวินิจฉัยเพิ่มเติม":
            f"What you describe may be related to {english}. {see_psychiatrist}",
        f"การรักษา{thai} ต้องอาศัยทั้งกำลังใจจากตัวเองและการสนับสนุนจากคนรอบข้าง":
            f"Treating {english} takes your own determination and support from the people around you.",
        f"บางรายที่เป็น{thai} อาจต้องรับประทานยาต่อเนื่อง ขึ้นอยู่กับการประเมินของแพทย์":
            f"Some people with {english} need long-term medicine, depending on the doctor’s assessment.",
        f"การใช้ยาและจิตบำบัดควบคู่กันจะช่วยควบคุม{thai} ได้ดีขึ้น": f"Medicine together with psychotherapy helps control {english} better.",
        f"การป้องกัน{thai} ทำได้โดยดูแลสุขภาพจิตให้ดี พักผ่อนให้เพียงพอ และหากมีความเครียดควรพูดคุยหรือขอความช่วยเหลือ":
            f"To help prevent {english}, look after your mental health, get enough rest, and talk to someone or ask for help when you are stressed.",
        f"หากไม่รักษา{thai} อาจนำไปสู่ภาวะแทรกซ้อนที่รุนแรงได้": f"Without treatment, {english} can lead to serious complications.",
        f"ไม่ควรละเลยอาการที่เกี่ยวข้องกับ{thai} เพราะอาจกระทบชีวิตประจำวัน":
            f"Do not ignore symptoms of {english}, because they can affect your daily life.",
        f"หากเริ่มมีอาการของ{thai} ควรหาความช่วยเหลือจากผู้เชี่ยวชาญโดยเร็ว": f"If symptoms of {english} appear, get professional help soon.",
        f"การเข้าใจและยอมรับ{thai} เป็นก้าวแรกของการรักษา": f"Understanding and accepting {english} is the first step of treatment.",
        f"แม้จะเป็น{thai} แต่ก็สามารถใช้ชีวิตได้ตามปกติหากได้รับการรักษาอย่างต่อเนื่อง":
            f"With ongoing treatment, people with {english} can still live a normal life.",
        f"{thai} มีหลายปัจจัยร่วม ทั้งทางจิตใจและสภาพแวดล้อม": f"{english[0].upper()}{english[1:]} has several causes, both psychological and environmental.",
        f"{thai} มีผลกระทบต่ออารมณ์และความสัมพันธ์กับผู้อื่น ควรได้รับการดูแล":
            f"{english[0].upper()}{english[1:]} affects mood and relationships, and should be treated.",
        f"{thai} สามารถรักษาได้ด้วยยาและการทำจิตบำบัดร่วมกัน": f"{english[0].upper()}{english[1:]} can be treated with medicine and psychotherapy together.",
    }


# (words the question must contain, phrases)
TOPICS = [
    ((), GENERAL),
    (("เด็ก", "ลูก", "หลาน", "ทารก"), CHILD),
    (("ไข้", "หวัด", "ไอ", "เจ็บคอ", "น้ำมูก", "จมูก", "เสมหะ", "โควิด", "covid"), COLD),
    (("โควิด", "covid", "โคโรนา", "วัคซีน", "เอทีเค", "atk", "กลิ่น"), COVID),
    (("ปอด", "ไอ", "หอบ", "หายใจ", "หืด", "ภูมิแพ้", "บุหรี่", "ฝุ่น"), LUNG),
    (("ท้อง", "กระเพาะ", "ลำไส้", "กรดไหลย้อน", "ถ่าย", "ตับ", "อาเจียน", "คลื่นไส้"), DIGESTIVE),
    (("ปวดข้อ", "ข้อเท้า", "ข้อมือ", "ข้อเข่า", "เข่า", "ปวดหลัง", "เจ็บหลัง", "หลังฉัน", "หลังผม", "กล้ามเนื้อ", "ไหล่", "เอว", "สะโพก", "กระดูก", "ปวดขา", "ปวดแขน"), JOINT),
    (("สายตา", "ดวงตา", "ตามัว", "ตาแห้ง", "ตาแดง", "ตาล้า", "ปวดตา", "เจ็บตา", "แสบตา", "คันตา", "ตาฉัน", "ตาผม", "ต้อกระจก", "ต้อหิน", "มองไม่ชัด"), EYE),
    (("สวัสดี", "หวัดดี", "ขอบคุณ", "ฮัลโหล"), GREETING),
    (("ซึมเศร้า", "เศร้า"), about_condition("โรคซึมเศร้า", "depression")),
    (("วิตกกังวล", "กังวล"), about_condition("โรควิตกกังวล", "an anxiety disorder")),
    (("นอนไม่หลับ", "หลับ"), about_condition("โรคนอนไม่หลับ", "insomnia")),
    (("ไบโพลาร์",), about_condition("โรคไบโพลาร์", "bipolar disorder")),
    (("กลัวสังคม",), about_condition("โรคกลัวสังคม", "social anxiety")),
    (("ย้ำคิดย้ำทำ",), about_condition("โรคย้ำคิดย้ำทำ", "obsessive-compulsive disorder")),
    (("หวาดกลัว",), about_condition("โรคหวาดกลัว", "a phobia")),
    (("กินผิดปกติ",), about_condition("โรคกินผิดปกติ", "an eating disorder")),
    (("สะเทือนใจ",), about_condition("โรคเครียดหลังเหตุการณ์สะเทือนใจ", "post-traumatic stress disorder")),
    (("โรคจิต",), about_condition("โรคจิต", "psychosis")),
]
