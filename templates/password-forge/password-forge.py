#!/usr/bin/env python3
"""Password Forge: a small, dependency-free password generator.

Normal runs use :mod:`secrets`. ``--seed`` switches to a seeded
:class:`random.Random` for reproducible demos, which is NOT secure.
"""
from __future__ import annotations

import argparse
import math
import random
import secrets
import string

LOWER = string.ascii_lowercase
UPPER = string.ascii_uppercase
DIGITS = string.digits
SYMBOLS = "!#$%&*+-=?@^_"
CATEGORIES = [LOWER, UPPER, DIGITS, SYMBOLS]
MIN_LENGTH = len(CATEGORIES)


def build_password(length: int, symbols: bool, rng) -> str:
    categories = CATEGORIES if symbols else CATEGORIES[:3]
    if length < len(categories):
        raise ValueError(f"length must be at least {len(categories)}")
    chars = [rng.choice(category) for category in categories]
    alphabet = "".join(categories)
    chars.extend(rng.choice(alphabet) for _ in range(length - len(categories)))
    rng.shuffle(chars)
    return "".join(chars)


def entropy_bits(length: int, symbols: bool) -> float:
    alphabet_size = len("".join(CATEGORIES if symbols else CATEGORIES[:3]))
    return length * math.log2(alphabet_size)


def demo(seed: int) -> None:
    rng = random.Random(seed)
    print(f"Password Forge - demo (seed {seed})")
    print("=" * 46)
    for index, length in enumerate((14, 16, 18), start=1):
        password = build_password(length, True, rng)
        print(
            f"{index:>2}. {password:<20} ({length} chars, ~{entropy_bits(length, True):.0f} bits)"
        )
    print()
    print("Seeded output is reproducible and NOT cryptographically secure.")
    print("Run without --seed to generate real passwords with secrets.")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Generate strong random passwords.")
    parser.add_argument("-l", "--length", type=int, default=16, help="password length (default: 16)")
    parser.add_argument("-n", "--count", type=int, default=1, help="how many passwords (default: 1)")
    parser.add_argument("--no-symbols", action="store_true", help="letters and digits only")
    parser.add_argument("--seed", type=int, help="deterministic demo mode (not secure)")
    parser.add_argument("--demo", action="store_true", help="print the built-in demonstration")
    args = parser.parse_args(argv)

    if args.demo:
        demo(args.seed if args.seed is not None else 20260101)
        return 0
    if not 1 <= args.count <= 100:
        parser.error("--count must be between 1 and 100")
    if not 1 <= args.length <= 256:
        parser.error("--length must be between 1 and 256")
    minimum = MIN_LENGTH if not args.no_symbols else 3
    if args.length < minimum:
        parser.error(f"--length must be at least {minimum} for this character set")
    rng = random.Random(args.seed) if args.seed is not None else secrets.SystemRandom()
    for _ in range(args.count):
        print(build_password(args.length, not args.no_symbols, rng))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
