#!/usr/bin/env python3
"""Generate one small, runnable mini project per day.

The project for a given date is chosen from ``templates/`` by rotation and is
written to ``projects/YYYY-MM-DD-<slug>/``. A deterministic demo run is embedded
into the project README, and the root README index is refreshed.

Only the Python standard library is used.
"""
from __future__ import annotations

import argparse
import os
import re
import shutil
import subprocess
import sys
from dataclasses import dataclass
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TEMPLATES_DIR = ROOT / "templates"
EPOCH = date(2026, 1, 1)
UTC8 = timezone(timedelta(hours=8))

INDEX_START = "<!-- PROJECTS:START -->"
INDEX_END = "<!-- PROJECTS:END -->"


@dataclass(frozen=True)
class Template:
    slug: str
    title: str
    summary: str
    entry: str


TEMPLATES = [
    Template(
        "password-forge",
        "Password Forge",
        "强密码生成器：四类字符、长度可调、信息熵估算",
        "password-forge.py",
    ),
    Template(
        "morse-codec",
        "Morse Codec",
        "摩斯电码编解码：字母、数字和常用标点",
        "morse-codec.py",
    ),
    Template(
        "caesar-cipher",
        "Caesar Cipher",
        "凯撒密码加解密，支持暴力枚举 26 种位移",
        "caesar-cipher.py",
    ),
    Template(
        "unit-converter",
        "Unit Converter",
        "长度、质量与温度的单位换算表",
        "unit-converter.py",
    ),
    Template(
        "prime-lab",
        "Prime Lab",
        "素数筛、素数判定与质因数分解",
        "prime-lab.py",
    ),
    Template(
        "sudoku-solver",
        "Sudoku Solver",
        "回溯法数独求解器，内置三道题目",
        "sudoku-solver.py",
    ),
    Template(
        "ascii-art-studio",
        "ASCII Art Studio",
        "字符画生成器：菱形、棋盘、等离子、曼德博集合",
        "ascii-art-studio.py",
    ),
    Template(
        "binary-clock",
        "Binary Clock",
        "把 HH:MM:SS 渲染成 BCD 二进制时钟",
        "binary-clock.py",
    ),
    Template(
        "dice-roller",
        "Dice Roller",
        "解析 NdM±K 骰子表达式，支持种子与统计",
        "dice-roller.py",
    ),
    Template(
        "hash-hound",
        "Hash Hound",
        "计算文本或文件的 MD5 / SHA-1 / SHA-256 / SHA-512",
        "hash-hound.py",
    ),
    Template(
        "word-tally",
        "Word Tally",
        "统计文本词频并输出 Top-N 词表",
        "word-tally.py",
    ),
]
TEMPLATE_BY_SLUG = {template.slug: template for template in TEMPLATES}


def today_in_shanghai() -> date:
    """Return the current date in UTC+8 (China has no DST)."""
    return datetime.now(UTC8).date()


def template_for(day: date) -> Template:
    return TEMPLATES[(day - EPOCH).days % len(TEMPLATES)]


def existing_projects(projects_dir: Path, day: date) -> list[Path]:
    return sorted(projects_dir.glob(f"{day.isoformat()}-*"))


def _run_demo(entry: Path, seed: int, cwd: Path) -> str:
    env = os.environ.copy()
    env["PYTHONIOENCODING"] = "utf-8"
    env["PYTHONUTF8"] = "1"
    proc = subprocess.run(
        [sys.executable, entry.name, "--demo", "--seed", str(seed)],
        cwd=cwd,
        env=env,
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=120,
    )
    if proc.returncode != 0:
        raise RuntimeError(
            f"demo for {entry.name} exited with {proc.returncode}:\n{proc.stderr.strip()}"
        )
    if not proc.stdout.strip():
        raise RuntimeError(f"demo for {entry.name} produced no output")
    return proc.stdout


def _update_index(root: Path, projects_dir: Path) -> None:
    readme_path = root / "README.md"
    if not readme_path.exists():
        raise FileNotFoundError(f"README not found: {readme_path}")
    text = readme_path.read_text(encoding="utf-8")
    if INDEX_START not in text or INDEX_END not in text:
        raise ValueError(
            f"{readme_path} is missing the {INDEX_START} / {INDEX_END} markers"
        )
    start = text.index(INDEX_START)
    end = text.index(INDEX_END)
    if end < start:
        raise ValueError(f"index markers are out of order in {readme_path}")

    rows: list[tuple[str, str]] = []
    if projects_dir.exists():
        for folder in sorted(projects_dir.iterdir()):
            if not folder.is_dir():
                continue
            match = re.fullmatch(r"(\d{4}-\d{2}-\d{2})-(.+)", folder.name)
            if not match:
                continue
            day_text, slug = match.groups()
            meta = TEMPLATE_BY_SLUG.get(slug)
            title = meta.title if meta else slug.replace("-", " ").title()
            summary = meta.summary if meta else ""
            rows.append(
                (
                    day_text,
                    f"| {day_text} | [{title}](projects/{folder.name}/README.md) | {summary} |",
                )
            )
    rows.sort(key=lambda item: item[0], reverse=True)
    if rows:
        table = (
            "| 日期 | 项目 | 简介 |\n| --- | --- | --- |\n"
            + "\n".join(row for _, row in rows)
        )
    else:
        table = "_还没有项目，第一次运行后这里会出现列表。_"

    new_text = (
        text[: start + len(INDEX_START)] + "\n" + table + "\n" + text[end:]
    )
    readme_path.write_text(new_text, encoding="utf-8", newline="\n")


def generate(day: date, root: Path | None = None, quiet: bool = False) -> Path | None:
    """Generate the mini project for *day*.

    Returns the new project directory, or ``None`` when that date was already
    generated. Files are written below ``root / "projects"`` and the index in
    ``root / "README.md"`` is refreshed.
    """
    root = Path(root) if root is not None else ROOT
    projects_dir = root / "projects"
    if existing_projects(projects_dir, day):
        # The index is derived data; refresh it even when there is no new
        # project, so a stale or accidentally cleared table repairs itself.
        _update_index(root, projects_dir)
        if not quiet:
            print(f"{day.isoformat()}: project already exists, index refreshed")
        return None

    template = template_for(day)
    seed = int(day.strftime("%Y%m%d"))
    source_dir = TEMPLATES_DIR / template.slug
    source_readme = source_dir / "README.md"
    if not source_readme.is_file():
        raise FileNotFoundError(f"template is missing README.md: {source_dir}")

    project_dir = projects_dir / f"{day.isoformat()}-{template.slug}"
    try:
        project_dir.mkdir(parents=True, exist_ok=False)
        for source_file in sorted(source_dir.rglob("*")):
            if not source_file.is_file():
                continue
            relative = source_file.relative_to(source_dir)
            if relative == Path("README.md"):
                continue
            destination = project_dir / relative
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source_file, destination)

        entry = project_dir / template.entry
        if not entry.is_file():
            raise FileNotFoundError(f"template entry not found: {template.entry}")

        demo_output = _run_demo(entry, seed, project_dir)
        readme = source_readme.read_text(encoding="utf-8")
        replacements = {
            "{{DATE}}": day.isoformat(),
            "{{SEED}}": str(seed),
            "{{TITLE}}": template.title,
            "{{SLUG}}": template.slug,
            "{{EXAMPLE_OUTPUT}}": demo_output.strip(),
        }
        for placeholder, value in replacements.items():
            readme = readme.replace(placeholder, value)
        (project_dir / "README.md").write_text(readme, encoding="utf-8", newline="\n")
        _update_index(root, projects_dir)
    except Exception:
        shutil.rmtree(project_dir, ignore_errors=True)
        raise

    if not quiet:
        print(f"{day.isoformat()}: {template.title} -> {project_dir.relative_to(root)}")
    return project_dir


def _parse_date(value: str) -> date:
    try:
        return date.fromisoformat(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("expected a date in YYYY-MM-DD format") from exc


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Generate one mini project for a given day."
    )
    parser.add_argument(
        "--date", type=_parse_date, help="date to generate (default: today, UTC+8)"
    )
    parser.add_argument(
        "--root",
        type=Path,
        help="repository root to write into (default: this repository)",
    )
    args = parser.parse_args(argv)
    day = args.date or today_in_shanghai()
    try:
        generate(day, root=args.root)
    except Exception as exc:  # noqa: BLE001 - surface a clean error in CI logs
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
