"""Run with: python -m unittest"""

import unittest

import torch

from backend.app import MAX_MESSAGE_LENGTH, create_app
from backend.chatbot import MODEL_PATH, Chatbot
from backend.phrasebook import GENERAL_ADVICE, ON_TOPIC, OTHER_SYMPTOM, check_reply
from backend.phrases import TOPICS
from backend.safety import find_notice
from backend.translator import TRANSLATOR_DIR, Translator


class FakeChatbot:
    def reply(self, question):
        self.question = question
        return {"th": "พักผ่อนค่ะ", "en": "Rest.", "fit": 1}


class SilentChatbot:
    def reply(self, question):
        return None


class BrokenChatbot:
    def reply(self, question):
        raise RuntimeError("boom")


class FakeTranslator:
    def __init__(self, thai="ปวดหัว"):
        self.thai = thai

    def to_thai(self, text):
        return self.thai


class ApiTest(unittest.TestCase):
    def post(self, body, chatbot=None, translator=None):
        client = create_app(chatbot or FakeChatbot(), translator or FakeTranslator()).test_client()
        response = client.post("/api/chat", json=body)
        return response.status_code, response.get_json()

    def test_serves_the_page_and_its_scripts(self):
        client = create_app(None, None).test_client()
        with client.get("/") as response:
            self.assertIn(b"GIMANEE", response.data)
        # Browsers refuse to run modules served as text/plain, a common Windows default.
        with client.get("/js/main.js") as response:
            self.assertIn("javascript", response.content_type)

    def test_replies_in_both_languages(self):
        expected = (200, {"reply": {"th": "พักผ่อนค่ะ", "en": "Rest."}})
        chatbot = FakeChatbot()
        self.assertEqual(self.post({"message": " ไอ "}, chatbot), expected)
        self.assertEqual(chatbot.question, "ไอ")
        self.assertEqual(self.post({"message": "My head hurts"}, chatbot), expected)
        self.assertEqual(chatbot.question, "ปวดหัว")

    def test_rejects_bad_input(self):
        for body in ({}, [], "x", {"message": ""}, {"message": "  "}, {"message": 5}, {"message": None}):
            self.assertEqual(self.post(body), (400, {"error": "empty_message"}))
        self.assertEqual(self.post({"message": "ก" * (MAX_MESSAGE_LENGTH + 1)})[1], {"error": "message_too_long"})
        self.assertEqual(self.post({"message": "頭が痛い"}), (400, {"error": "unsupported_language"}))

    def test_failures(self):
        self.assertEqual(self.post({"message": "ไอ"}, SilentChatbot()), (200, {"error": "no_answer"}))
        with self.assertLogs("backend.app", "ERROR"):
            self.assertEqual(self.post({"message": "ไอ"}, BrokenChatbot()), (500, {"error": "server_error"}))
        client = create_app(None, None).test_client()
        self.assertEqual(client.post("/api/chat", json={"message": "ไอ"}).status_code, 503)

    def test_an_emergency_skips_the_model(self):
        expected = (200, {"notice": "emergency"})
        self.assertEqual(self.post({"message": "เจ็บหน้าอกมาก"}, BrokenChatbot()), expected)
        self.assertEqual(self.post({"message": "I can’t breathe"}, BrokenChatbot()), expected)
        self.assertEqual(self.post({"message": "tight chest"}, BrokenChatbot(), FakeTranslator("แน่นหน้าอก")), expected)


class SafetyTest(unittest.TestCase):
    def test_notices(self):
        self.assertEqual(find_notice("รู้สึกอยากตาย"), "crisis")
        self.assertEqual(find_notice("I want to KILL myself"), "crisis")
        self.assertEqual(find_notice("หายใจ ลําบาก"), "emergency")  # decomposed sara am
        self.assertIsNone(find_notice("เป็นหวัดนิดหน่อย"))
        self.assertIsNone(find_notice("I have a cold"))


class PhrasebookTest(unittest.TestCase):
    def test_translates_known_phrases(self):
        reply = check_reply("ปวดหัว", "โดยทั่วไป พักผ่อนให้เพียงพอครับ ดื่มน้ำมาก ๆ ค่ะ")
        self.assertEqual(reply["th"], "โดยทั่วไป พักผ่อนให้เพียงพอ ดื่มน้ำมากๆค่ะ")
        self.assertEqual(reply["en"], "In general, get enough rest. Drink plenty of water.")

    def test_restores_letters_the_tokenizer_lacks(self):
        reply = check_reply("ปวดหัว", "และควรป ⁇ ิบัติตามคำแนะนำของแพทย์เสมอค่ะ")
        self.assertIn("ปฏิบัติ", reply["th"])

    def test_rejects_unusable_replies(self):
        for text in ("", "คุณหมอคะ แม่ปวดท้อง อันตรายไหมคะ", "โดยทั่วไป", "พักผ่อนให้เพียงพอ ริงแวิ"):
            self.assertIsNone(check_reply("ปวดหัว", text), text)

    def test_phrases_must_fit_the_question(self):
        text = "การป้องกันที่ดีที่สุดคือสวมหน้ากากและล้างมือบ่อย ๆ"
        self.assertIsNone(check_reply("เข่าบวม", text))
        self.assertEqual(check_reply("ป้องกันโควิดยังไง", text)["fit"], ON_TOPIC)
        self.assertEqual(check_reply("เข่าบวม", "ควรสังเกตอาการ")["fit"], GENERAL_ADVICE)
        self.assertEqual(check_reply("เข่าบวม", "หากมีไข้สูงหรืออาการรุนแรงควรไปพบแพทย์")["fit"], OTHER_SYMPTOM)

    def test_every_translation_is_finished(self):
        for _, phrases in TOPICS:
            for thai, english in phrases.items():
                self.assertRegex(english, r"^[A-Z].*[.,:?]$", thai)


@unittest.skipUnless(MODEL_PATH.exists() and (TRANSLATOR_DIR / "model.bin").exists(), "model files are missing")
class ModelTest(unittest.TestCase):
    def test_answers_an_english_question(self):
        torch.manual_seed(0)
        question = Translator().to_thai("I have a dry cough. What should I do?")
        self.assertIn("ไอ", question)
        self.assertTrue(Chatbot().reply(question)["en"])
