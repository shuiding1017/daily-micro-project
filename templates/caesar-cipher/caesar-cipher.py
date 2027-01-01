#!/usr/bin/env python3
"""Caesar Cipher: shift letters while preserving case and other characters."""
from __future__ import annotations

import argparse
import random
import string

PHRASES = [
    "ATTACK AT DAWN",
    "THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG",
    "MEET ME AT THE OLD BRIDGE",
    "AUTOMATE THE BORING STUFF",
]


def shift_text(text: str, shift: int) -> str:
    shift %= 26
    lower = string.ascii_lowercase
    upper = string.ascii_uppercase
    table = str.maketrans(
        lower + upper,
        lower[shift:] + lower[:shift] + upper[shift:] + upper[:shift],
    )
    return text.translate(table)


def encode(text: str, shift: int) -> str:
    return shift_text(text, shift)


def decode(text: str, shift: int) -> str:
    return shift_text(text, -shift)


def demo(seed: int) -> None:
    rng = random.Random(seed)
    shift = rng.randint(1, 25)
    phrase = rng.choice(PHRASES)
    ciphertext = encode(phrase, shift)
    plaintext = decode(ciphertext, shift)
    print(f"Caesar Cipher - demo (seed {seed})")
    print(f"shift     : {shift}")
    print(f"plaintext : {phrase}")
    print(f"ciphertext: {ciphertext}")
    print(f"decrypted : {plaintext}")
    print("round-trip:", "OK" if plaintext == phrase else "FAILED")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Encode, decode and brute-force Caesar ciphers."
    )
    parser.add_argument("--demo", action="store_true", help="print the built-in demonstration")
    parser.add_argument("--seed", type=int, help="seed for --demo")
    subparsers = parser.add_subparsers(dest="command")
    for name, help_text in (
        ("encode", "plaintext -> ciphertext"),
        ("decode", "ciphertext -> plaintext"),
    ):
        sub = subparsers.add_parser(name, help=help_text)
        sub.add_argument("text")
        sub.add_argument("--shift", type=int, default=3, help="shift amount (default: 3)")
    brute = subparsers.add_parser("brute", help="try all 26 shifts")
    brute.add_argument("text")
    args = parser.parse_args(argv)

    if args.demo:
        demo(args.seed if args.seed is not None else 20260101)
        return 0
    if args.command == "encode":
        print(encode(args.text, args.shift))
        return 0
    if args.command == "decode":
        print(decode(args.text, args.shift))
        return 0
    if args.command == "brute":
        for shift in range(26):
            print(f"{shift:2d}  {shift_text(args.text, -shift)}")
        return 0
    parser.print_help()
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
