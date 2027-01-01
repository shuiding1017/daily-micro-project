# {{TITLE}}

> 日期：{{DATE}} · 种子：{{SEED}} · 由 [Daily Micro Project](../../README.md) 自动生成

用纯字符画图的生成器，内置菱形、棋盘、等离子噪声和曼德博集合四种图案。

## 快速开始

```bash
python ascii-art-studio.py --pattern diamond --width 41 --height 15
python ascii-art-studio.py --pattern plasma --seed 42
python ascii-art-studio.py --pattern mandelbrot --width 61 --height 21
python ascii-art-studio.py --list
```

## 示例

```text
$ python ascii-art-studio.py --demo --seed {{SEED}}
{{EXAMPLE_OUTPUT}}
```

## 说明

- 图案只由字符组成，可直接贴进终端、Issue 或 README。
- `--seed` 让 `checker`、`plasma` 和 `--demo` 的输出可复现。
- `--width` 范围 5–200，`--height` 范围 5–100。
