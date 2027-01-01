# {{TITLE}}

> 日期：{{DATE}} · 种子：{{SEED}} · 由 [Daily Micro Project](../../README.md) 自动生成

统计文本词频并输出 Top-N 词表的小工具。

## 快速开始

```bash
python word-tally.py "the cat and the hat" --top 3
python word-tally.py --file README.md --top 10
```

## 示例

```text
$ python word-tally.py --demo --seed {{SEED}}
{{EXAMPLE_OUTPUT}}
```

## 说明

- 按英文单词/数字切分，忽略大小写；带连字符或撇号的词（如 `don't`、`well-known`）算一个词。
- 只统计拉丁字母与数字组成的词，中文等没有空格分隔的文本不会逐字切分。
- `--top` 范围 1–100；文件按 UTF-8 读取，非法字节以替换字符处理。
