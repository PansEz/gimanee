"""Serves the website and the chat API."""

import logging
import mimetypes
import re
from pathlib import Path

from flask import Flask, jsonify, request

from backend.chatbot import MODEL_PATH, Chatbot
from backend.safety import find_notice
from backend.translator import TRANSLATOR_DIR, Translator

FRONTEND_DIR = Path(__file__).resolve().parent.parent / "frontend"
MAX_MESSAGE_LENGTH = 300
THAI_LETTER = re.compile(r"[\u0e01-\u0e2e]")
LATIN_LETTER = re.compile(r"[a-zA-Z]")

# Windows may map .js to text/plain, and browsers refuse modules with that type.
mimetypes.add_type("text/javascript", ".js")

log = logging.getLogger(__name__)


def load_models():
    """Return (chatbot, translator), or (None, None) if their files are missing."""
    for path in (MODEL_PATH, TRANSLATOR_DIR / "model.bin"):
        if not path.exists():
            log.warning("%s not found: the site will run without the chatbot.", path)
            return None, None
    return Chatbot(), Translator()


def create_app(chatbot, translator):
    app = Flask(__name__, static_folder=str(FRONTEND_DIR), static_url_path="")

    def error(code, status):
        return jsonify(error=code), status

    @app.get("/")
    def index():
        return app.send_static_file("index.html")

    @app.get("/api/status")
    def status():
        return jsonify(chatbot=chatbot is not None)

    @app.post("/api/chat")
    def chat():
        body = request.get_json(silent=True)
        message = body.get("message") if isinstance(body, dict) else None
        if not isinstance(message, str) or not message.strip():
            return error("empty_message", 400)
        message = message.strip()
        if len(message) > MAX_MESSAGE_LENGTH:
            return error("message_too_long", 400)

        # An emergency gets a phone number and no generated reply.
        notice = find_notice(message)
        if notice:
            return jsonify(notice=notice)

        is_thai = THAI_LETTER.search(message)
        if not is_thai and not LATIN_LETTER.search(message):
            return error("unsupported_language", 400)
        if chatbot is None:
            return error("model_unavailable", 503)
        try:
            question = message if is_thai else translator.to_thai(message)
            # Translation can bring out a danger sign that the English list missed.
            notice = find_notice(question)
            if notice:
                return jsonify(notice=notice)
            reply = chatbot.reply(question)
        except Exception:
            log.exception("Could not generate a reply")
            return error("server_error", 500)
        if reply is None:
            return error("no_answer", 200)
        return jsonify(reply={"th": reply["th"], "en": reply["en"]})

    return app
