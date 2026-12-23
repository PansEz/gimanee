"""Train the chatbot model on one GPU (or, slowly, on a CPU).

    python -m training.prepare_data
    python -m training.train

A shortened version of nanoGPT's train.py (MIT, see training/LICENSE-nanoGPT).
The defaults are the settings stored in the released checkpoint.
"""

import argparse
import math
from contextlib import nullcontext
from dataclasses import asdict
from pathlib import Path

import numpy as np
import torch

from backend.model import GPT, GPTConfig

ROOT = Path(__file__).resolve().parent.parent


def parse_args():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--data-dir", type=Path, default=ROOT / "data")
    parser.add_argument("--output", type=Path, default=ROOT / "models/ckpt.pt")
    parser.add_argument("--device", default="cuda" if torch.cuda.is_available() else "cpu")
    parser.add_argument("--max-iters", type=int, default=2000)
    parser.add_argument("--eval-interval", type=int, default=250)
    parser.add_argument("--eval-iters", type=int, default=200)
    parser.add_argument("--batch-size", type=int, default=8)
    parser.add_argument("--block-size", type=int, default=1024)
    parser.add_argument("--n-layer", type=int, default=6)
    parser.add_argument("--n-head", type=int, default=6)
    parser.add_argument("--n-embd", type=int, default=384)
    parser.add_argument("--dropout", type=float, default=0.2)
    parser.add_argument("--learning-rate", type=float, default=1e-3)
    parser.add_argument("--min-lr", type=float, default=1e-4)
    parser.add_argument("--warmup-iters", type=int, default=100)
    parser.add_argument("--lr-decay-iters", type=int, default=5000)
    parser.add_argument("--weight-decay", type=float, default=0.1)
    return parser.parse_args()


def load_split(data_dir, name):
    return torch.from_numpy(np.fromfile(data_dir / f"{name}.bin", dtype=np.uint16).astype(np.int64))


def get_batch(tokens, args):
    starts = torch.randint(len(tokens) - args.block_size, (args.batch_size,))
    x = torch.stack([tokens[i : i + args.block_size] for i in starts])
    y = torch.stack([tokens[i + 1 : i + 1 + args.block_size] for i in starts])
    return x.to(args.device), y.to(args.device)


def learning_rate_at(step, args):
    """Linear warmup, then cosine decay to min_lr."""
    if step < args.warmup_iters:
        return args.learning_rate * (step + 1) / (args.warmup_iters + 1)
    progress = min(1.0, (step - args.warmup_iters) / (args.lr_decay_iters - args.warmup_iters))
    return args.min_lr + 0.5 * (1 + math.cos(math.pi * progress)) * (args.learning_rate - args.min_lr)


def build_optimizer(model, args):
    params = list(model.parameters())
    groups = [
        {"params": [p for p in params if p.dim() >= 2], "weight_decay": args.weight_decay},
        {"params": [p for p in params if p.dim() < 2], "weight_decay": 0.0},
    ]
    return torch.optim.AdamW(groups, lr=args.learning_rate, betas=(0.9, 0.99))


def main():
    args = parse_args()
    torch.manual_seed(1337)
    splits = {name: load_split(args.data_dir, name) for name in ("train", "val")}

    config = GPTConfig(
        block_size=args.block_size,
        n_layer=args.n_layer,
        n_head=args.n_head,
        n_embd=args.n_embd,
        dropout=args.dropout,
    )
    model = GPT(config).to(args.device)
    optimizer = build_optimizer(model, args)

    on_gpu = args.device.startswith("cuda")
    use_bf16 = on_gpu and torch.cuda.is_bf16_supported()
    autocast = torch.autocast("cuda", dtype=torch.bfloat16) if use_bf16 else nullcontext()

    @torch.no_grad()
    def estimate_loss(split):
        model.eval()
        losses = []
        for _ in range(args.eval_iters):
            with autocast:
                losses.append(model(*get_batch(split, args))[1].item())
        model.train()
        return sum(losses) / len(losses)

    best_val_loss = math.inf
    for step in range(args.max_iters + 1):
        if step > 0 and step % args.eval_interval == 0:
            train_loss, val_loss = estimate_loss(splits["train"]), estimate_loss(splits["val"])
            print(f"step {step}: train loss {train_loss:.4f}, val loss {val_loss:.4f}")
            if val_loss < best_val_loss:
                best_val_loss = val_loss
                torch.save(
                    {
                        "model": model.state_dict(),
                        "model_args": asdict(config),
                        "iter_num": step,
                        "best_val_loss": best_val_loss,
                    },
                    args.output,
                )
        if step == args.max_iters:
            break

        for group in optimizer.param_groups:
            group["lr"] = learning_rate_at(step, args)
        with autocast:
            _, loss = model(*get_batch(splits["train"], args))
        optimizer.zero_grad(set_to_none=True)
        loss.backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
        optimizer.step()


if __name__ == "__main__":
    main()
