"""Translates questions from English to Thai, offline.

Uses the OPUS-MT English-Thai model packaged by Argos Translate. Replies are
not translated here: their English versions are written in backend/phrases.py.
"""

import re
from pathlib import Path

import ctranslate2
import sentencepiece as spm

TRANSLATOR_DIR = Path(__file__).resolve().parent.parent / "models" / "translator"
SENTENCE_END = re.compile(r"(?<=[.!?])\s+")


class Translator:
    def __init__(self, model_dir=TRANSLATOR_DIR):
        self.tokenizer = spm.SentencePieceProcessor(model_file=str(model_dir / "sentencepiece.model"))
        self.model = ctranslate2.Translator(str(model_dir), device="cpu")

    def to_thai(self, text):
        # The model was trained on single sentences.
        sentences = SENTENCE_END.split(text.strip())
        results = self.model.translate_batch(
            [self.tokenizer.encode(sentence, out_type=str) for sentence in sentences],
            beam_size=4,
            max_decoding_length=128,
        )
        thai = "".join("".join(result.hypotheses[0]) for result in results)
        return " ".join(thai.replace("▁", " ").split())
