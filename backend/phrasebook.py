"""Checks a generated reply against backend/phrases.py and translates it.

Only replies made entirely of known phrases that fit the question are used.
This keeps out garbled text and replies that answer with another question, and
it means health advice is never translated by a machine.
"""

import re

from backend.phrases import TOPICS

POLITE_ENDING = re.compile(r"(?:นะ)?(?:ครับผม|ครับ|ค่ะ|คะ)")
# The tokenizer has no ฏ or ฐ, so the model can only write these words with a gap.
MISSING_LETTERS = {"ป⁇ิบัติ": "ปฏิบัติ", "พื้น⁇าน": "พื้นฐาน"}

# General phrases that mention these suit a question less if it does not.
OTHER_SYMPTOMS = ("ไข้", "หายใจ", "เหนื่อย", "อาเจียน", "ผู้สูงอายุ")

ON_TOPIC, GENERAL_ADVICE, OTHER_SYMPTOM = 2, 1, 0


def _squash(text):
    return "".join(text.split())


def _phrases_for(question):
    question = question.lower()
    return {
        _squash(thai): (thai, english, bool(words))
        for words, phrases in TOPICS
        if not words or any(word in question for word in words)
        for thai, english in phrases.items()
    }


def _split(text, phrases):
    """Split `text` into known (thai, english, on_topic) phrases, or return None if some of it is unknown."""
    ending = POLITE_ENDING.match(text)
    if ending:
        text = text[ending.end():]
    if not text:
        return []
    # Longest first, so a full sentence wins over the lead-in it starts with.
    for key in sorted(filter(text.startswith, phrases), key=len, reverse=True):
        rest = _split(text[len(key):], phrases)
        if rest is not None:
            return [phrases[key], *rest]
    return None


def _join_english(sentences):
    text = ""
    for sentence in sentences:
        if text.endswith(",") and not sentence.startswith(("COVID", "ATK")):
            sentence = sentence[0].lower() + sentence[1:]
        text += f" {sentence}"
    return text.strip()


def check_reply(question, reply):
    """Return the reply as {"th", "en", "fit"}, or None if it should not be shown.

    A higher `fit` means the reply suits the question better.
    """
    text = _squash(reply)
    for broken, fixed in MISSING_LETTERS.items():
        text = text.replace(broken, fixed)
    parts = _split(text, _phrases_for(question))
    if not parts or parts[-1][1][-1] in ",:":  # empty, or stops at a lead-in
        return None
    parts = list(dict.fromkeys(parts))
    if any(on_topic for _, _, on_topic in parts):
        fit = ON_TOPIC
    elif any(word in text and word not in question for word in OTHER_SYMPTOMS):
        fit = OTHER_SYMPTOM
    else:
        fit = GENERAL_ADVICE
    return {
        "th": " ".join(thai for thai, _, _ in parts) + "ค่ะ",
        "en": _join_english(english for _, english, _ in parts),
        "fit": fit,
    }
