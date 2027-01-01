#!/usr/bin/env python3
"""Prime Lab: sieve, primality test and factorization."""
from __future__ import annotations

import argparse
import math
import random


def sieve(limit: int) -> list[int]:
    if limit < 2:
        return []
    flags = bytearray(b"\x01") * (limit + 1)
    flags[0:2] = b"\x00\x00"
    for number in range(2, math.isqrt(limit) + 1):
        if flags[number]:
            start = number * number
            count = ((limit - start) // number) + 1
            flags[start : limit + 1 : number] = b"\x00" * count
    return [index for index, flag in enumerate(flags) if flag]


def is_prime(number: int) -> bool:
    if number < 2:
        return False
    if number % 2 == 0:
        return number == 2
    limit = math.isqrt(number)
    divisor = 3
    while divisor <= limit:
        if number % divisor == 0:
            return False
        divisor += 2
    return True


def factorize(number: int) -> list[tuple[int, int]]:
    if number < 2:
        raise ValueError("factorization needs an integer >= 2")
    factors = []
    count = 0
    while number % 2 == 0:
        number //= 2
        count += 1
    if count:
        factors.append((2, count))
    divisor = 3
    while divisor * divisor <= number:
        count = 0
        while number % divisor == 0:
            number //= divisor
            count += 1
        if count:
            factors.append((divisor, count))
        divisor += 2
    if number > 1:
        factors.append((number, 1))
    return factors


def format_factors(factors: list[tuple[int, int]]) -> str:
    return " * ".join(
        f"{prime}^{exponent}" if exponent > 1 else str(prime)
        for prime, exponent in factors
    )


def demo(seed: int) -> None:
    rng = random.Random(seed)
    limit = rng.randint(80, 200)
    primes = sieve(limit)
    number = rng.randint(1000, 99999)
    factors = factorize(number)
    check = rng.randint(20, 200)
    print(f"Prime Lab - demo (seed {seed})")
    print(f"primes <= {limit}: {len(primes)} found")
    print("first ten :", " ".join(map(str, primes[:10])))
    print("last five :", " ".join(map(str, primes[-5:])))
    print(f"factorization: {number} = {format_factors(factors)}")
    product = 1
    for prime, exponent in factors:
        product *= prime ** exponent
    print("product check:", "OK" if product == number else "FAILED")
    print(f"is_prime({check}) = {is_prime(check)}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Explore primes with a sieve and trial division."
    )
    parser.add_argument("limit", nargs="?", type=int, help="list all primes up to this number")
    parser.add_argument("--factor", type=int, metavar="N", help="factorize N")
    parser.add_argument("--is-prime", type=int, metavar="N", help="test whether N is prime")
    parser.add_argument("--demo", action="store_true", help="print the built-in demonstration")
    parser.add_argument("--seed", type=int, help="seed for --demo")
    args = parser.parse_args(argv)

    if args.demo:
        demo(args.seed if args.seed is not None else 20260101)
        return 0
    if args.factor is not None:
        try:
            factors = factorize(args.factor)
        except ValueError as exc:
            parser.error(str(exc))
        print(f"{args.factor} = {format_factors(factors)}")
        return 0
    if args.is_prime is not None:
        print(f"is_prime({args.is_prime}) = {is_prime(args.is_prime)}")
        return 0
    if args.limit is not None:
        if args.limit > 5_000_000:
            parser.error("limit is too large (max 5,000,000)")
        primes = sieve(args.limit)
        print(f"{len(primes)} primes <= {args.limit}")
        if primes:
            print(" ".join(map(str, primes)))
        return 0
    parser.print_help()
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
