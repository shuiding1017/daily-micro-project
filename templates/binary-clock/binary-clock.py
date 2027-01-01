#!/usr/bin/env python3
"""Binary Clock: render HH:MM:SS as a BCD binary clock."""
from __future__ import annotations

import argparse
import random
from datetime import datetime

BITS = (8, 4, 2, 1)


def parse_time(value: str) -> str:
    parts = value.strip().split(":")
    if len(parts) == 2:
        parts.append("0")
    if len(parts) != 3:
        raise ValueError("time must look like HH:MM or HH:MM:SS")
    try:
        hour, minute, second = (int(part) for part in parts)
    except ValueError as exc:
        raise ValueError("time must contain only numbers and colons") from exc
    if not (0 <= hour < 24 and 0 <= minute < 60 and 0 <= second < 60):
        raise ValueError("time is out of range (HH 0-23, MM/SS 0-59)")
    return f"{hour:02d}:{minute:02d}:{second:02d}"


def _line(cells: list[str]) -> str:
    return f"{cells[0]} {cells[1]}  :  {cells[2]} {cells[3]}  :  {cells[4]} {cells[5]}"


def render(time_text: str) -> list[str]:
    digits = [int(char) for char in time_text if char.isdigit()]
    lines = [_line([str(digit) for digit in digits])]
    for bit in BITS:
        lines.append(_line(["#" if digit & bit else "." for digit in digits]))
    return lines


def show(time_text: str) -> None:
    print(f"time: {time_text}")
    print()
    for line in render(time_text):
        print(line)
    print()
    print("Columns: H tens, H ones : M tens, M ones : S tens, S ones")
    print("Each column is BCD; bits 8 4 2 1 are shown from top to bottom (# = 1).")


def demo(seed: int) -> None:
    rng = random.Random(seed)
    time_text = f"{rng.randrange(24):02d}:{rng.randrange(60):02d}:{rng.randrange(60):02d}"
    print(f"Binary Clock - demo (seed {seed})")
    show(time_text)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Show a time as a BCD binary clock.")
    parser.add_argument("--time", help="HH:MM or HH:MM:SS (default: current local time)")
    parser.add_argument("--demo", action="store_true", help="print the built-in demonstration")
    parser.add_argument("--seed", type=int, help="seed for --demo")
    args = parser.parse_args(argv)

    if args.demo:
        demo(args.seed if args.seed is not None else 20260101)
        return 0
    try:
        time_text = parse_time(args.time) if args.time else datetime.now().strftime("%H:%M:%S")
    except ValueError as exc:
        parser.error(str(exc))
    show(time_text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
