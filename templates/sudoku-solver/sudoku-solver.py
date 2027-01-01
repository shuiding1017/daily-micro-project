#!/usr/bin/env python3
"""Sudoku Solver: backtracking solver with a few built-in puzzles."""
from __future__ import annotations

import argparse
import random

PUZZLES = [
    "530070000600195000098000060800060003400803001700020006060000280000419005000080079",
    "003020600900305001001806400008102900700000008006708200002609500800203009005010300",
    "4.....8.5.3..........7......2.....6.....8.4......1.......6.3.7.5..2.....1.4......",
]


def parse_puzzle(text: str) -> list[list[int]]:
    cells = [char for char in text if char in "1234567890."]
    if len(cells) != 81:
        raise ValueError(f"expected 81 cells, got {len(cells)}")
    grid = []
    for row in range(9):
        line = []
        for col in range(9):
            char = cells[row * 9 + col]
            line.append(0 if char in "0." else int(char))
        grid.append(line)
    return grid


def render(grid: list[list[int]]) -> str:
    separator = "+-------+-------+-------+"
    lines = [separator]
    for row in range(9):
        if row in (3, 6):
            lines.append(separator)
        cells = ["." if grid[row][col] == 0 else str(grid[row][col]) for col in range(9)]
        lines.append(
            "| "
            + " ".join(cells[0:3])
            + " | "
            + " ".join(cells[3:6])
            + " | "
            + " ".join(cells[6:9])
            + " |"
        )
    lines.append(separator)
    return "\n".join(lines)


def candidates(grid: list[list[int]], row: int, col: int) -> list[int]:
    used = set(grid[row])
    used.update(grid[r][col] for r in range(9))
    box_row, box_col = (row // 3) * 3, (col // 3) * 3
    for r in range(box_row, box_row + 3):
        for c in range(box_col, box_col + 3):
            used.add(grid[r][c])
    return [value for value in range(1, 10) if value not in used]


def solve(grid: list[list[int]]) -> bool:
    best = None
    best_options = None
    for row in range(9):
        for col in range(9):
            if grid[row][col] != 0:
                continue
            options = candidates(grid, row, col)
            if not options:
                return False
            if best_options is None or len(options) < len(best_options):
                best = (row, col)
                best_options = options
    if best is None:
        return True
    row, col = best
    for value in best_options:
        grid[row][col] = value
        if solve(grid):
            return True
        grid[row][col] = 0
    return False


def demo(seed: int) -> None:
    rng = random.Random(seed)
    puzzle = rng.choice(PUZZLES)
    grid = parse_puzzle(puzzle)
    print(f"Sudoku Solver - demo (seed {seed})")
    print("puzzle:")
    print(render(grid))
    if not solve(grid):
        print("no solution found")
        return
    print("solution:")
    print(render(grid))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Solve 9x9 Sudoku puzzles with backtracking.")
    parser.add_argument(
        "puzzle",
        nargs="?",
        help="81 characters: digits 1-9, 0 or . for blanks (whitespace is ignored)",
    )
    parser.add_argument("--demo", action="store_true", help="print the built-in demonstration")
    parser.add_argument("--seed", type=int, help="seed for --demo")
    args = parser.parse_args(argv)

    if args.demo:
        demo(args.seed if args.seed is not None else 20260101)
        return 0
    if not args.puzzle:
        parser.print_help()
        return 2
    try:
        grid = parse_puzzle(args.puzzle)
    except ValueError as exc:
        parser.error(str(exc))
    if not solve(grid):
        print("no solution found")
        return 1
    print(render(grid))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
