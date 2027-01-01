#!/usr/bin/env python3
"""Dice Roller: parse and roll NdM+/-K expressions."""
from __future__ import annotations

import argparse
import random
import re
from statistics import mean

TERM_RE = re.compile(r"[+-]?\d*d\d+|[+-]?\d+")
DEMO_EXPRESSIONS = ["3d6", "2d20+1d4", "4d6-2", "1d100", "2d8+1d6-3"]


def parse_expression(expression: str) -> list[tuple]:
    expr = expression.replace(" ", "").lower()
    if not expr:
        raise ValueError("empty dice expression")
    terms: list[tuple] = []
    position = 0
    for match in TERM_RE.finditer(expr):
        if match.start() != position:
            raise ValueError(f"unexpected text near {expr[position:]!r}")
        position = match.end()
        token = match.group()
        sign = 1
        if token[0] in "+-":
            sign = -1 if token[0] == "-" else 1
            token = token[1:]
        if "d" in token:
            count_text, sides_text = token.split("d")
            count = int(count_text) if count_text else 1
            sides = int(sides_text)
            if not 1 <= count <= 100:
                raise ValueError("dice count must be between 1 and 100")
            if not 2 <= sides <= 1000:
                raise ValueError("dice sides must be between 2 and 1000")
            terms.append(("dice", sign, count, sides))
        else:
            terms.append(("const", sign, int(token)))
    if position != len(expr):
        raise ValueError(f"unexpected text near {expr[position:]!r}")
    return terms


def roll_expression(expression: str, rng) -> tuple[int, list[str]]:
    total = 0
    details = []
    for term in parse_expression(expression):
        if term[0] == "dice":
            _, sign, count, sides = term
            rolls = [rng.randint(1, sides) for _ in range(count)]
            subtotal = sign * sum(rolls)
            total += subtotal
            rolled = ", ".join(map(str, rolls))
            details.append(f"{'+' if sign > 0 else '-'} {count}d{sides} [{rolled}] = {subtotal:+d}")
        else:
            _, sign, value = term
            subtotal = sign * value
            total += subtotal
            details.append(f"{'+' if sign > 0 else '-'} {value} = {subtotal:+d}")
    return total, details


def demo(seed: int) -> None:
    rng = random.Random(seed)
    print(f"Dice Roller - demo (seed {seed})")
    for expression in rng.sample(DEMO_EXPRESSIONS, 3):
        total, details = roll_expression(expression, rng)
        print(f"  {expression:<11} -> {total:>4}   ({'; '.join(details)})")
    trials = 1000
    totals = [roll_expression("3d6", rng)[0] for _ in range(trials)]
    print(
        f"over {trials} rolls of 3d6: min={min(totals)}, max={max(totals)}, "
        f"mean={mean(totals):.2f}"
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Roll dice from NdM+/-K expressions.")
    parser.add_argument("expression", nargs="?", help='e.g. "3d6+2" or "2d20+1d4-3"')
    parser.add_argument("--times", type=int, default=1, help="roll the expression N times (1-100000)")
    parser.add_argument("--demo", action="store_true", help="print the built-in demonstration")
    parser.add_argument("--seed", type=int, help="use a reproducible random seed")
    args = parser.parse_args(argv)

    if args.demo:
        demo(args.seed if args.seed is not None else 20260101)
        return 0
    if not args.expression:
        parser.print_help()
        return 2
    if not 1 <= args.times <= 100000:
        parser.error("--times must be between 1 and 100000")
    rng = random.Random(args.seed) if args.seed is not None else random.SystemRandom()
    try:
        if args.times == 1:
            total, details = roll_expression(args.expression, rng)
            print(f"{args.expression} -> {total}")
            for detail in details:
                print(f"  {detail}")
            return 0
        totals = [roll_expression(args.expression, rng)[0] for _ in range(args.times)]
    except ValueError as exc:
        parser.error(str(exc))
    print(
        f"{args.times} rolls of {args.expression}: "
        f"min={min(totals)}, max={max(totals)}, mean={mean(totals):.2f}"
    )
    if args.times <= 20:
        print("totals:", " ".join(map(str, totals)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
