#!/usr/bin/env python3
"""ASCII Art Studio: seeded character-art generators."""
from __future__ import annotations

import argparse
import math
import random

RAMP = " .:-=+*#%@"
PATTERNS = ("diamond", "checker", "plasma", "mandelbrot")


def _ramp_index(value: float, size: int) -> int:
    index = int(value * (size - 1))
    return max(0, min(size - 1, index))


def pattern_diamond(rows: int, cols: int, rng: random.Random) -> list[str]:
    center_x = (cols - 1) / 2
    center_y = (rows - 1) / 2
    half_width = max(cols / 2, 1)
    half_height = max(rows / 2, 1)
    lines = []
    for row in range(rows):
        line = []
        for col in range(cols):
            norm = abs((col - center_x) / half_width) + abs((row - center_y) / half_height)
            if norm <= 1:
                depth = 1 - norm
                line.append(RAMP[1 + _ramp_index(depth, len(RAMP) - 1)])
            else:
                line.append(" ")
        lines.append("".join(line).rstrip())
    return lines


def pattern_checker(rows: int, cols: int, rng: random.Random) -> list[str]:
    left, right = rng.sample(RAMP[2:], 2)
    return [
        "".join(left if (row + col) % 2 == 0 else right for col in range(cols))
        for row in range(rows)
    ]


def pattern_plasma(rows: int, cols: int, rng: random.Random) -> list[str]:
    phase = rng.random() * math.tau
    lines = []
    for row in range(rows):
        line = []
        for col in range(cols):
            value = (
                math.sin(row * 0.35 + phase)
                + math.sin(col * 0.25 - phase)
                + math.sin((row + col) * 0.2 + phase * 2)
            ) / 3
            line.append(RAMP[_ramp_index((value + 1) / 2, len(RAMP))])
        lines.append("".join(line))
    return lines


def pattern_mandelbrot(rows: int, cols: int, rng: random.Random) -> list[str]:
    lines = []
    max_iterations = 50
    for row in range(rows):
        y = -1.2 + 2.4 * row / max(rows - 1, 1)
        line = []
        for col in range(cols):
            x = -2.2 + 3.0 * col / max(cols - 1, 1)
            real, imag = 0.0, 0.0
            iteration = 0
            while real * real + imag * imag <= 4.0 and iteration < max_iterations:
                real, imag = real * real - imag * imag + x, 2 * real * imag + y
                iteration += 1
            if iteration == max_iterations:
                line.append("@")
            else:
                line.append(RAMP[_ramp_index(iteration / max_iterations, len(RAMP))])
        lines.append("".join(line).rstrip())
    return lines


PATTERN_FUNCTIONS = {
    "diamond": pattern_diamond,
    "checker": pattern_checker,
    "plasma": pattern_plasma,
    "mandelbrot": pattern_mandelbrot,
}


def demo(seed: int) -> None:
    rng = random.Random(seed)
    pattern = rng.choice(PATTERNS)
    rows = rng.randint(11, 15)
    cols = 2 * rows - 1
    print(f"ASCII Art Studio - demo (seed {seed})")
    print(f"pattern: {pattern}, size: {rows} rows x {cols} cols")
    print()
    for line in PATTERN_FUNCTIONS[pattern](rows, cols, rng):
        print(line)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Draw seeded character art.")
    parser.add_argument("--pattern", choices=PATTERNS, help="which pattern to draw")
    parser.add_argument("--width", type=int, default=41, help="columns (default: 41)")
    parser.add_argument("--height", type=int, default=15, help="rows (default: 15)")
    parser.add_argument("--list", action="store_true", help="list available patterns")
    parser.add_argument("--demo", action="store_true", help="print the built-in demonstration")
    parser.add_argument("--seed", type=int, help="seed for --demo and for deterministic output")
    args = parser.parse_args(argv)

    if args.demo:
        demo(args.seed if args.seed is not None else 20260101)
        return 0
    if args.list:
        print(" ".join(PATTERNS))
        return 0
    if not args.pattern:
        parser.print_help()
        return 2
    if not (5 <= args.width <= 200) or not (5 <= args.height <= 100):
        parser.error("--width must be 5-200 and --height must be 5-100")
    rng = random.Random(args.seed) if args.seed is not None else random.Random()
    for line in PATTERN_FUNCTIONS[args.pattern](args.height, args.width, rng):
        print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
