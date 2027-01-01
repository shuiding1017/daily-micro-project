# {{TITLE}}

> 日期：{{DATE}} · 种子：{{SEED}} · 由 [Daily Micro Project](../../README.md) 自动生成

摩斯电码编解码小工具，支持 A–Z、0–9 以及常用标点；单词之间用 `/` 分隔。

## 快速开始

```bash
python morse-codec.py encode "SOS"
python morse-codec.py decode "... --- ..."
python morse-codec.py encode "HELLO WORLD"
```

## 示例

```text
$ python morse-codec.py --demo --seed {{SEED}}
{{EXAMPLE_OUTPUT}}
```

## 说明

- 编码时忽略大小写，不支持的字符会报错并指出是哪一个。
- 解码时使用 `/` 作为单词分隔符，空格作为字母分隔符。
- 支持 `--seed` 复现 `--demo` 的输出。
