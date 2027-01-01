#!/usr/bin/env python3
"""Unit Converter: length, mass and temperature conversions."""
from __future__ import annotations

import argparse
import random

LENGTH = {
    "mm": 0.001,
    "cm": 0.01,
    "m": 1.0,
    "km": 1000.0,
    "in": 0.0254,
    "ft": 0.3048,
    "yd": 0.9144,
    "mi": 1609.344,
}
MASS = {
    "mg": 0.000001,
    "g": 0.001,
    "kg": 1.0,
    "oz": 0.028349523125,
    "lb": 0.45359237,
}
TEMPERATURE = {"c", "f", "k"}
GROUPS = {"length": LENGTH, "mass": MASS, "temperature": TEMPERATURE}


def convert(value: float, source: str, target: str) -> float:
    source = source.lower()
    target = target.lower()
    if source in LENGTH and target in LENGTH:
        return value * LENGTH[source] / LENGTH[target]
    if source in MASS and target in MASS:
        return value * MASS[source] / MASS[target]
    if source in TEMPERATURE and target in TEMPERATURE:
        if source == "c":
            celsius = value
        elif source == "f":
            celsius = (value - 32) * 5 / 9
        else:
            celsius = value - 273.15
        if target == "c":
            return celsius
        if target == "f":
            return celsius * 9 / 5 + 32
        return celsius + 273.15
    raise ValueError(f"cannot convert {source!r} to {target!r} (unknown or incompatible units)")


def demo(seed: int) -> None:
    rng = random.Random(seed)
    print(f"Unit Converter - demo (seed {seed})")
    length_units = rng.sample(sorted(LENGTH), 2)
    value = round(rng.uniform(1, 100), 2)
    print(
        f"  {value:g} {length_units[0]} = "
        f"{convert(value, length_units[0], length_units[1]):.4g} {length_units[1]}"
    )
    mass_units = rng.sample(sorted(MASS), 2)
    value = round(rng.uniform(1, 500), 2)
    print(
        f"  {value:g} {mass_units[0]} = "
        f"{convert(value, mass_units[0], mass_units[1]):.4g} {mass_units[1]}"
    )
    temp_units = rng.sample(sorted(TEMPERATURE), 2)
    value = round(rng.uniform(-40, 120), 1)
    print(
        f"  {value:g} {temp_units[0]} = "
        f"{convert(value, temp_units[0], temp_units[1]):.4g} {temp_units[1]}"
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Convert length, mass and temperature units.")
    parser.add_argument("value", nargs="?", type=float, help="value to convert")
    parser.add_argument("source", nargs="?", help="source unit, e.g. km or c")
    parser.add_argument("target", nargs="?", help="target unit, e.g. mi or f")
    parser.add_argument("--list", action="store_true", help="show supported units")
    parser.add_argument("--demo", action="store_true", help="print the built-in demonstration")
    parser.add_argument("--seed", type=int, help="seed for --demo")
    args = parser.parse_args(argv)

    if args.demo:
        demo(args.seed if args.seed is not None else 20260101)
        return 0
    if args.list:
        for group, units in GROUPS.items():
            print(f"{group}: {' '.join(sorted(units))}")
        return 0
    if args.value is None or args.source is None or args.target is None:
        parser.print_help()
        return 2
    try:
        result = convert(args.value, args.source, args.target)
    except ValueError as exc:
        parser.error(str(exc))
    print(f"{args.value:g} {args.source.lower()} = {result:.6g} {args.target.lower()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
