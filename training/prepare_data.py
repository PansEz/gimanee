"""Build the binary files that training/train.py reads.

    python -m training.prepare_data                     # from data/train.txt and data/val.txt
    python -m training.prepare_data --raw pairs.jsonl   # re-encode raw pairs first

Raw pairs are JSON lines with "prompt" and "response". The encoded text files
hold one pair per line as token ids: question 3 answer 3 (3 is </s>).
"""

import argparse
import json
import random
from pathlib import Path

import numpy as np
import sentencepiece as spm

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
EOS = 3
TRAIN_SHARE = 0.9


def encode_raw(raw_path, data_dir):
    """Encode raw pairs and split them into train.txt and val.txt."""
    tokenizer = spm.SentencePieceProcessor(model_file=str(ROOT / "models/tokenizer.model"))
    lines = set()  # a set, so an identical pair cannot land in both splits
    with open(raw_path, encoding="utf-8") as raw:
        for row in filter(str.strip, raw):
            pair = json.loads(row)
            ids = tokenizer.encode(pair["prompt"]) + [EOS] + tokenizer.encode(pair["response"]) + [EOS]
            lines.add(" ".join(map(str, ids)))

    lines = sorted(lines)
    random.Random(0).shuffle(lines)
    split = int(len(lines) * TRAIN_SHARE)
    for name, part in (("train", lines[:split]), ("val", lines[split:])):
        (data_dir / f"{name}.txt").write_text("\n".join(part) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--raw", type=Path, help="JSON lines file of prompt/response pairs")
    parser.add_argument("--data-dir", type=Path, default=DATA_DIR)
    args = parser.parse_args()

    if args.raw:
        encode_raw(args.raw, args.data_dir)
    for name in ("train", "val"):
        lines = (args.data_dir / f"{name}.txt").read_text(encoding="utf-8").splitlines()
        tokens = np.array([int(t) for line in lines for t in line.split()], dtype=np.uint16)
        tokens.tofile(args.data_dir / f"{name}.bin")
        print(f"{name}: {len(lines):,} pairs, {len(tokens):,} tokens")


if __name__ == "__main__":
    main()
