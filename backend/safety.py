"""Spots messages that need a person, not a chatbot.

This is a plain keyword match. It misses many phrasings, so the emergency
numbers are also always visible on the page.
"""

NOTICES = {
    "crisis": (
        "ฆ่าตัวตาย",
        "อยากตาย",
        "ไม่อยากมีชีวิต",
        "ทำร้ายตัวเอง",
        "kill myself",
        "killing myself",
        "suicid",
        "want to die",
        "end my life",
        "hurt myself",
        "hurting myself",
        "self-harm",
    ),
    "emergency": (
        "หายใจไม่ออก",
        "หายใจลำบาก",
        "เจ็บหน้าอก",
        "แน่นหน้าอก",
        "หมดสติ",
        "ไม่รู้สึกตัว",
        "ชักเกร็ง",
        "ปากเบี้ยว",
        "แขนขาอ่อนแรง",
        "อาเจียนเป็นเลือด",
        "เลือดไหลไม่หยุด",
        "can't breathe",
        "cannot breathe",
        "trouble breathing",
        "difficulty breathing",
        "short of breath",
        "chest pain",
        "chest hurts",
        "unconscious",
        "passed out",
        "seizure",
        "stroke",
        "heart attack",
        "vomiting blood",
        "won't stop bleeding",
        "overdose",
    ),
}


def _normalize(text):
    # Sara am can be typed as one character or as two; compare the one-character form.
    text = text.lower().replace("\u0e4d\u0e32", "\u0e33").replace("’", "'")
    return "".join(text.split())  # Thai spacing varies


def find_notice(message):
    text = _normalize(message)
    for notice, phrases in NOTICES.items():
        if any(_normalize(phrase) in text for phrase in phrases):
            return notice
    return None
