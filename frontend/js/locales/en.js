export default {
  meta: { title: "GIMANEE: Thai health chatbot and guides" },
  skip: "Skip to content",
  nav: {
    label: "Main",
    chat: "Ask",
    guides: "Guides",
    bmi: "BMI",
    emergency: "Emergency numbers",
    call: "Emergency 1669",
    language: "Language",
  },
  hero: {
    title: "Take care of your body.",
    intro:
      "Ask a health question or read a short guide, in English or Thai. GIMANEE is a student project, not a medical service.",
    examples: "Try one of these",
  },
  examples: [
    "I have a bad headache. What should I do?",
    "What should I do if I have the flu?",
    "I have had a dry cough for three days.",
  ],
  chat: {
    title: "Ask GIMANEE",
    limits: "Replies can be wrong. Check with a doctor or pharmacist.",
    welcome: "Hello, I’m GIMANEE. What would you like to ask about your health?",
    label: "Your question",
    placeholder: "Type a health question",
    send: "Send",
    waiting: "Writing a reply…",
    you: "You",
    bot: "GIMANEE",
    notices: {
      emergency: "This may be an emergency. Call 1669 now. Don’t wait for advice here.",
      crisis: "You don’t have to handle this alone. Call 1323 to talk to someone, free, 24 hours a day. If you are in danger right now, call 1669.",
    },
    errors: {
      unsupported_language: "I can only read English and Thai. Try asking in one of those.",
      message_too_long: "That question is too long. Keep it under 300 characters.",
      model_unavailable: "The chatbot isn’t running because its model files are missing. The guides below still work.",
      no_answer: "I don’t have a good answer to that. Try asking another way, or look at the guides below.",
      server_error: "The chatbot couldn’t answer that. Try again.",
      offline: "Can’t reach the GIMANEE server. Check that it is still running, then try again.",
    },
  },
  guides: {
    title: "Health guides",
    choose: "Choose a guide",
    doctor: "When to get help",
    source: "Source:",
  },
  topics: {
    flu: {
      name: "Influenza",
      summary: "A viral infection that comes on suddenly. Most people recover within a week without treatment.",
      sections: [
        {
          title: "Symptoms",
          items: [
            "Sudden fever",
            "Dry cough, which can last two weeks or more",
            "Headache, muscle and joint pain",
            "Sore throat, runny nose and feeling very unwell",
          ],
        },
        {
          title: "How it spreads",
          items: [
            "Droplets from coughs and sneezes",
            "Hands that have touched the virus",
            "Symptoms start about 2 days after infection (1 to 4 days)",
          ],
        },
        {
          title: "Looking after yourself",
          items: ["Stay home and rest", "Drink plenty of fluids", "Treat the fever"],
        },
        {
          title: "Prevention",
          items: ["Get vaccinated every year", "Wash your hands often", "Cover coughs and sneezes"],
        },
      ],
      doctor: [
        "Your symptoms are severe or getting worse",
        "You are pregnant, 65 or older, or have a long-term illness or weak immune system",
        "The sick person is a child under 5",
      ],
      source: { name: "WHO, Influenza (seasonal)", url: "https://www.who.int/news-room/fact-sheets/detail/influenza-(seasonal)" },
    },
    covid: {
      name: "COVID-19",
      summary: "Caused by the SARS-CoV-2 virus. Often mild, but it can become serious, especially for people at higher risk.",
      sections: [
        {
          title: "Symptoms",
          items: [
            "Fever and chills",
            "Sore throat or cough",
            "Less often: muscle aches, tiredness, headache",
            "Less often: loss of taste or smell",
          ],
        },
        {
          title: "If you feel ill",
          items: [
            "Stay home and away from other people",
            "Wear a well-fitting mask if you must be near others",
            "Rest and drink plenty of fluids",
          ],
        },
        {
          title: "Prevention",
          items: [
            "Keep up with vaccination if you are at higher risk",
            "Clean your hands often",
            "Cover coughs and sneezes",
            "Let fresh air into indoor spaces",
          ],
        },
      ],
      doctor: [
        "Trouble breathing, especially at rest",
        "Chest pain or pressure that doesn’t go away",
        "Confusion, drowsiness or fainting",
        "Cold, clammy, pale or bluish skin",
      ],
      source: { name: "WHO, Coronavirus disease (COVID-19)", url: "https://www.who.int/news-room/fact-sheets/detail/coronavirus-disease-(covid-19)" },
    },
    headache: {
      name: "Headache",
      summary: "Most headaches pass on their own. A few warning signs mean you should not wait.",
      sections: [
        {
          title: "Common causes",
          items: [
            "A cold or the flu",
            "Stress, or poor posture",
            "Skipping meals or not drinking enough",
            "Eyesight problems",
            "Periods or menopause",
          ],
        },
        {
          title: "What helps",
          items: [
            "Drink water, rest and try to relax",
            "Take paracetamol or ibuprofen as the label directs",
            "Don’t skip meals or look at a screen for long periods",
          ],
        },
      ],
      doctor: [
        "It started suddenly and is extremely painful",
        "You have weakness, numbness, a seizure, or trouble speaking or seeing",
        "You have a very high temperature with a stiff neck",
        "You hit your head in the last three months",
      ],
      source: { name: "NHS, Headaches", url: "https://www.nhs.uk/conditions/headaches/" },
    },
    stomach: {
      name: "Stomach ache",
      summary: "Usually caused by something minor, such as indigestion or a stomach bug.",
      sections: [
        {
          title: "Common causes",
          items: [
            "Trapped wind or indigestion",
            "Constipation",
            "Food poisoning or a stomach bug",
            "Period pain",
          ],
        },
        {
          title: "What helps",
          items: ["Rest", "Sip water often, especially with diarrhoea or vomiting", "Eat plain food when you feel able to"],
        },
        {
          title: "Prevention",
          items: ["Eat food that is fresh and properly cooked", "Wash your hands before eating"],
        },
      ],
      doctor: [
        "The pain is sudden and severe, or quickly gets worse",
        "You vomit blood, or your stools are bloody or black and sticky",
        "The pain is in the lower right of your belly, which can be appendicitis",
        "You are pregnant",
        "You can’t pass urine, stools or wind",
      ],
      source: { name: "NHS, Stomach ache", url: "https://www.nhs.uk/conditions/stomach-ache/" },
    },
    sleep: {
      name: "Sleep",
      summary: "Teenagers need 8 to 10 hours a night. Adults aged 18 to 60 need at least 7.",
      sections: [
        {
          title: "During the day",
          items: [
            "Get up at the same time, weekends included",
            "Exercise regularly",
            "Avoid caffeine in the afternoon and evening",
          ],
        },
        {
          title: "Before bed",
          items: [
            "Go to bed at the same time every night",
            "Turn off screens at least 30 minutes before",
            "Avoid large meals and alcohol",
          ],
        },
        { title: "Your bedroom", items: ["Keep it quiet, dark and cool"] },
      ],
      doctor: ["You regularly sleep badly", "You are often very tired in the daytime, even after enough sleep"],
      source: { name: "CDC, About Sleep", url: "https://www.cdc.gov/sleep/about/index.html" },
    },
    exercise: {
      name: "Exercise",
      summary: "Adults should aim for at least 150 minutes of moderate activity a week. That is 30 minutes, five days a week.",
      sections: [
        {
          title: "What counts",
          items: [
            "Brisk walking, cycling, dancing or sport",
            "Active housework and walking to school or work",
            "Strength work, such as push-ups or weights",
          ],
        },
        {
          title: "Children and teenagers",
          items: ["Average 60 minutes a day between ages 5 and 17", "Break up long periods of sitting"],
        },
        {
          title: "Staying safe",
          items: ["Start small and build up", "Drink water before, during and after", "Avoid the hottest part of the day"],
        },
      ],
      doctor: [
        "Stop and call 1669 if you have chest pain, faint or can’t catch your breath",
        "Ask a doctor first if you have a heart condition or another long-term illness",
      ],
      source: { name: "WHO, Be healthy: physical activity", url: "https://www.who.int/initiatives/behealthy/physical-activity" },
    },
  },
  bmi: {
    title: "BMI calculator",
    source: "Source for the cut-offs",
    intro: "For adults only. It uses the lower Asia-Pacific cut-offs, because health risks tend to start at a lower BMI in Asian populations.",
    weight: "Weight (kg)",
    height: "Height (cm)",
    submit: "Calculate BMI",
    invalid: "Enter a weight from 20 to 300 kg and a height from 100 to 250 cm.",
    result: "Your BMI",
    levels: {
      under: "Underweight",
      normal: "Healthy range",
      over: "Overweight",
      obese1: "Obese, class I",
      obese2: "Obese, class II",
    },
    caveat: "BMI doesn’t separate muscle from fat, so treat it as a first check, not a diagnosis.",
  },
  emergency: {
    title: "Emergency numbers in Thailand",
    lines: {
      ems: { name: "Medical emergency", detail: "Ambulance, accidents and sudden severe illness. National Institute for Emergency Medicine." },
      mental: { name: "Mental health", detail: "Free counselling, 24 hours a day. Department of Mental Health." },
      ddc: { name: "Disease control", detail: "Questions about infectious diseases. Department of Disease Control." },
    },
  },
  about: {
    title: "How the chatbot works",
    body: [
      "GIMANEE runs a small language model, trained from scratch on 32,387 Thai question-and-answer pairs. It runs on your own computer, and your questions are not sent anywhere else.",
      "The model works in Thai. English questions are translated to Thai first. Replies are limited to sentences with a prepared English translation. It doesn’t know medicine and doesn’t remember earlier messages, so a reply can sound right and still be wrong.",
    ],
  },
  footer: {
    note: "A student project. Not a substitute for medical advice.",
    code: "Source code and contact",
  },
};
