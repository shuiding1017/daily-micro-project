#!/usr/bin/env python3
"""Hash Hound: MD5, SHA-1, SHA-256 and SHA-512 digests for text or files."""
from __future__ import annotations

import argparse
import hashlib
import random
from pathlib import Path

ALGORITHMS = ("md5", "sha1", "sha256", "sha512")
LABELS = {"md5": "MD5", "sha1": "SHA-1", "sha256": "SHA-256", "sha512": "SHA-512"}
PHRASES = [
    "Automate the boring stuff.",
    "Small steps every single day.",
    "Commit early, commit often.",
    "The best tool is the one you actually use.",
]


def digest_text(text: str, algorithms: tuple[str, ...]) -> dict[str, str]:
    data = text.encode("utf-8")
    return {name: hashlib.new(name, data).hexdigest() for name in algorithms}


def digest_file(path: Path, algorithms: tuple[str, ...]) -> dict[str, str]:
    hashers = {name: hashlib.new(name) for name in algorithms}
    with path.open("rb") as handle:
        while chunk := handle.read(1 << 16):
            for hasher in hashers.values():
                hasher.update(chunk)
    return {name: hasher.hexdigest() for name, hasher in hashers.items()}


def demo(seed: int) -> None:
    rng = random.Random(seed)
    phrase = rng.choice(PHRASES)
    print(f"Hash Hound - demo (seed {seed})")
    print(f'input: "{phrase}"')
    for name, digest in digest_text(phrase, ALGORITHMS).items():
        print(f"{LABELS[name]:<7}: {digest}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Print common hashes for text or a file.")
    parser.add_argument("text", nargs="?", help="text to hash (use --file for a file)")
    parser.add_argument("--file", type=Path, help="file to hash")
    parser.add_argument(
        "--only",
        choices=ALGORITHMS,
        action="append",
        help="only print this algorithm; repeat to select several",
    )
    parser.add_argument("--demo", action="store_true", help="print the built-in demonstration")
    parser.add_argument("--seed", type=int, help="seed for --demo")
    args = parser.parse_args(argv)

    if args.demo:
        demo(args.seed if args.seed is not None else 20260101)
        return 0
    if args.text is not None and args.file is not None:
        parser.error("pass either text or --file, not both")
    algorithms = tuple(dict.fromkeys(args.only)) if args.only else ALGORITHMS
    if args.file is not None:
        try:
            digests = digest_file(args.file, algorithms)
        except OSError as exc:
            parser.error(f"cannot read {args.file}: {exc}")
        source = str(args.file)
    elif args.text is not None:
        digests = digest_text(args.text, algorithms)
        source = args.text
    else:
        parser.print_help()
        return 2
    print(f"input: {source}")
    for name in algorithms:
        print(f"{LABELS[name]:<7}: {digests[name]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
