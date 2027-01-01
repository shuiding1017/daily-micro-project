# {{TITLE}}

> 日期：{{DATE}} · 种子：{{SEED}} · 由 [Daily Micro Project](../../README.md) 自动生成

把 `HH:MM:SS` 渲染成 BCD（二进码十进数）二进制时钟的终端小工具。

## 快速开始

```bash
python binary-clock.py
python binary-clock.py --time 14:05:09
python binary-clock.py --time 23:59
```

## 示例

```text
$ python binary-clock.py --demo --seed {{SEED}}
{{EXAMPLE_OUTPUT}}
```

## 说明

- 六列依次是小时十位、小时个位、分钟十位、分钟个位、秒十位、秒个位。
- 每列从上到下是 8、4、2、1 四个二进制位，`#` 表示 1，`.` 表示 0。
- 不传 `--time` 时使用本机当前时间；`--time` 支持 `HH:MM` 或 `HH:MM:SS`。
