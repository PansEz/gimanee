"""Train the SentencePiece tokenizer on a plain-text corpus.

    python -m training.train_tokenizer path/to/corpus.txt

A new tokenizer assigns new ids, so data/*.txt must be rebuilt and the model
retrained afterwards.
"""

import argparse
from pathlib import Path

import sentencepiece as spm

ROOT = Path(__file__).resolve().parent.parent


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("corpus", type=Path)
    parser.add_argument("--output", default=str(ROOT / "models/tokenizer"), help="path without extension")
    parser.add_argument("--vocab-size", type=int, default=1200)
    args = parser.parse_args()

    spm.SentencePieceTrainer.train(
        input=str(args.corpus),
        model_prefix=args.output,
        vocab_size=args.vocab_size,
        character_coverage=0.9995,
        model_type="unigram",
        pad_id=0,
        unk_id=1,
        bos_id=2,
        eos_id=3,
    )


if __name__ == "__main__":
    main()
