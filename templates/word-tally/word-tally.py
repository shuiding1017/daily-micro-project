#!/usr/bin/env python3
"""Word Tally: count word frequencies and show the top N words."""
from __future__ import annotations

import argparse
import random
import re
from collections import Counter
from pathlib import Path

WORD_RE = re.compile(r"[A-Za-z0-9]+(?:['’-][A-Za-z0-9]+)*")
PASSAGES = [
    "The quick brown fox jumps over the lazy dog while the dog sleeps in the afternoon sun.",
    "Small tools written in Python can automate boring tasks and keep your workflow simple.",
    "A journey of a thousand miles begins with a single step and a clear plan.",
    "Practice makes progress when every commit tells a small story about your work.",
]


def tally(text: str, top: int) -> tuple[int, list[tuple[str, int]], int]:
    words = [word.lower() for word in WORD_RE.findall(text)]
    counts = Counter(words)
    return len(words), counts.most_common(top), len(counts)


def show(text: str, top: int) -> None:
    total, top_words, unique = tally(text, top)
    print(f"total words: {total}, unique words: {unique}")
    if not top_words:
        print("no words found")
        return
    print(f"top {len(top_words)} words:")
    width = max(len(word) for word, _ in top_words)
    for word, count in top_words:
        print(f"  {word:<{width}}  {count}")


def demo(seed: int) -> None:
    rng = random.Random(seed)
    text = rng.choice(PASSAGES)
    print(f"Word Tally - demo (seed {seed})")
    print(f"text: {text}")
    show(text, 6)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Count word frequencies in text or a file.")
    parser.add_argument("text", nargs="?", help="text to analyze")
    parser.add_argument("--file", type=Path, help="text file to analyze (UTF-8)")
    parser.add_argument("--top", type=int, default=10, help="how many words to show (default: 10)")
    parser.add_argument("--demo", action="store_true", help="print the built-in demonstration")
    parser.add_argument("--seed", type=int, help="seed for --demo")
    args = parser.parse_args(argv)

    if args.demo:
        demo(args.seed if args.seed is not None else 20260101)
        return 0
    if args.text is not None and args.file is not None:
        parser.error("pass either text or --file, not both")
    if not 1 <= args.top <= 100:
        parser.error("--top must be between 1 and 100")
    if args.file is not None:
        try:
            text = args.file.read_text(encoding="utf-8", errors="replace")
        except OSError as exc:
            parser.error(f"cannot read {args.file}: {exc}")
    elif args.text is not None:
        text = args.text
    else:
        parser.print_help()
        return 2
    show(text, args.top)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
