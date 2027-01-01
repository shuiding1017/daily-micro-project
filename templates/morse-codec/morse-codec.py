#!/usr/bin/env python3
"""Morse Codec: encode and decode Morse code for letters, digits and punctuation."""
from __future__ import annotations

import argparse
import random

MORSE: dict[str, str] = {
    "A": ".-", "B": "-...", "C": "-.-.", "D": "-..", "E": ".", "F": "..-.",
    "G": "--.", "H": "....", "I": "..", "J": ".---", "K": "-.-", "L": ".-..",
    "M": "--", "N": "-.", "O": "---", "P": ".--.", "Q": "--.-", "R": ".-.",
    "S": "...", "T": "-", "U": "..-", "V": "...-", "W": ".--", "X": "-..-",
    "Y": "-.--", "Z": "--..",
    "0": "-----", "1": ".----", "2": "..---", "3": "...--", "4": "....-",
    "5": ".....", "6": "-....", "7": "--...", "8": "---..", "9": "----.",
    ".": ".-.-.-", ",": "--..--", "?": "..--..", "!": "-.-.--", "/": "-..-.",
    "-": "-....-", "(": "-.--.", ")": "-.--.-", "&": ".-...", ":": "---...",
    ";": "-.-.-.", "=": "-...-", "+": ".-.-.", "_": "..--.-", '"': ".-..-.",
    "$": "...-..-", "@": ".--.-.",
}
REVERSE = {code: char for char, code in MORSE.items()}

PHRASES = [
    "HELLO WORLD",
    "GITHUB ACTIONS",
    "MORSE CODE 2026",
    "AUTOMATE THE BORING STUFF",
    "SOS FROM THE DAILY BOT",
]


def encode(text: str) -> str:
    words = []
    for word in text.strip().upper().split():
        letters = []
        for char in word:
            if char not in MORSE:
                raise ValueError(f"unsupported character: {char!r}")
            letters.append(MORSE[char])
        words.append(" ".join(letters))
    return " / ".join(words)


def decode(text: str) -> str:
    words = []
    for chunk in text.strip().split("/"):
        letters = []
        for token in chunk.split():
            if token not in REVERSE:
                raise ValueError(f"unknown Morse sequence: {token!r}")
            letters.append(REVERSE[token])
        if letters:
            words.append("".join(letters))
    return " ".join(words)


def demo(seed: int) -> None:
    rng = random.Random(seed)
    phrase = rng.choice(PHRASES)
    encoded = encode(phrase)
    decoded = decode(encoded)
    print(f"Morse Codec - demo (seed {seed})")
    print(f"phrase : {phrase}")
    print(f"encoded: {encoded}")
    print(f"decoded: {decoded}")
    print("round-trip:", "OK" if decoded == phrase else "FAILED")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Encode and decode Morse code.")
    parser.add_argument("--demo", action="store_true", help="print the built-in demonstration")
    parser.add_argument("--seed", type=int, help="seed for --demo")
    subparsers = parser.add_subparsers(dest="command")
    encode_parser = subparsers.add_parser("encode", help="text -> Morse")
    encode_parser.add_argument("text")
    decode_parser = subparsers.add_parser("decode", help="Morse -> text")
    decode_parser.add_argument("text")
    args = parser.parse_args(argv)

    if args.demo:
        demo(args.seed if args.seed is not None else 20260101)
        return 0
    if args.command == "encode":
        try:
            print(encode(args.text))
        except ValueError as exc:
            parser.error(str(exc))
        return 0
    if args.command == "decode":
        try:
            print(decode(args.text))
        except ValueError as exc:
            parser.error(str(exc))
        return 0
    parser.print_help()
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
