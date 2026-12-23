"""Loads the trained model and answers one question at a time."""

from pathlib import Path

import sentencepiece as spm
import torch

from backend.model import GPT, GPTConfig
from backend.phrasebook import ON_TOPIC, check_reply

MODELS_DIR = Path(__file__).resolve().parent.parent / "models"
MODEL_PATH = MODELS_DIR / "gimanee.pt"
TOKENIZER_PATH = MODELS_DIR / "tokenizer.model"

# Most training questions address a doctor. Without this opening the model
# often mistakes the message for an answer and replies with a new question.
OPENING = "หมอคะ "
OPENING_WORDS = ("หมอ", "คุณหมอ", "สวัสดี", "หวัดดี")

SAMPLES_PER_ROUND = 16
ROUNDS = 2
MAX_NEW_TOKENS = 100
TEMPERATURE = 0.7
TOP_K = 40


class Chatbot:
    def __init__(self, model_path=MODEL_PATH, tokenizer_path=TOKENIZER_PATH):
        self.tokenizer = spm.SentencePieceProcessor(model_file=str(tokenizer_path))
        checkpoint = torch.load(model_path, map_location="cpu", weights_only=True)
        self.model = GPT(GPTConfig(**checkpoint["model_args"]))
        self.model.load_state_dict(checkpoint["model"])
        self.model.eval()

    def reply(self, question):
        """Answer a Thai question in Thai and English, or return None if no sample is usable.

        Replies that mention the topic of the question win over general advice.
        """
        # Training lines look like: question </s> answer </s>
        # so the prompt has to end with </s>, and the next </s> ends the answer.
        if not question.startswith(OPENING_WORDS):
            question = OPENING + question
        eos = self.tokenizer.eos_id()
        prompt = self.tokenizer.encode(question) + [eos]
        best = None
        for _ in range(ROUNDS):
            samples = self.model.generate(
                prompt, SAMPLES_PER_ROUND, MAX_NEW_TOKENS, stop_id=eos, temperature=TEMPERATURE, top_k=TOP_K
            )
            for sample in samples:
                # The tokenizer splits sara am into two characters; join them again.
                text = self.tokenizer.decode(sample).replace("\u0e4d\u0e32", "\u0e33")
                reply = check_reply(question, text)
                if reply and (best is None or reply["fit"] > best["fit"]):
                    best = reply
            if best and best["fit"] == ON_TOPIC:
                break
        return best
