"""Turn a training checkpoint into the small file the website loads.

The checkpoint carries optimizer state and an embedding table with 50,304 rows,
while the tokenizer only ever produces 1,200 ids. Both are dropped here; the
remaining weights are copied unchanged.

    python -m training.export_model
"""

import argparse
from pathlib import Path

import sentencepiece as spm
import torch

ROOT = Path(__file__).resolve().parent.parent
TIED_WEIGHTS = ("transformer.wte.weight", "lm_head.weight")


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--checkpoint", type=Path, default=ROOT / "models/ckpt.pt")
    parser.add_argument("--output", type=Path, default=ROOT / "models/gimanee.pt")
    args = parser.parse_args()

    tokenizer = spm.SentencePieceProcessor(model_file=str(ROOT / "models/tokenizer.model"))
    vocab_size = tokenizer.vocab_size()

    checkpoint = torch.load(args.checkpoint, map_location="cpu", weights_only=True)
    weights = checkpoint["model"]
    embedding = weights[TIED_WEIGHTS[0]][:vocab_size].clone()
    for name in TIED_WEIGHTS:
        weights[name] = embedding

    model_args = {**checkpoint["model_args"], "vocab_size": vocab_size}
    torch.save({"model_args": model_args, "model": weights}, args.output)
    print(f"{args.output}: {args.output.stat().st_size / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
