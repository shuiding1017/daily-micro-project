# {{TITLE}}

> 日期：{{DATE}} · 种子：{{SEED}} · 由 [Daily Micro Project](../../README.md) 自动生成

解析 `NdM±K` 骰子表达式的命令行工具，支持多枚骰子、加减常数、批量统计。

## 快速开始

```bash
python dice-roller.py 3d6
python dice-roller.py "2d20+1d4-3"
python dice-roller.py 3d6 --times 10000
python dice-roller.py 1d100 --seed 42
```

## 示例

```text
$ python dice-roller.py --demo --seed {{SEED}}
{{EXAMPLE_OUTPUT}}
```

## 说明

- 表达式示例：`d20`、`3d6`、`2d20+1d4-3`；不写骰子个数时默认 1 枚。
- 骰子个数 1–100，面数 2–1000，`--times` 范围 1–100000。
- 不传 `--seed` 时使用 `SystemRandom`；传 `--seed` 可复现实验。
