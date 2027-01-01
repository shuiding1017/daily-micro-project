# {{TITLE}}

> 日期：{{DATE}} · 种子：{{SEED}} · 由 [Daily Micro Project](../../README.md) 自动生成

计算文本或文件的 MD5、SHA-1、SHA-256、SHA-512 摘要。

## 快速开始

```bash
python hash-hound.py "hello world"
python hash-hound.py --file hash-hound.py --only sha256
python hash-hound.py "hello" --only md5 --only sha512
```

## 示例

```text
$ python hash-hound.py --demo --seed {{SEED}}
{{EXAMPLE_OUTPUT}}
```

## 说明

- 文本按 UTF-8 编码后计算摘要；大文件按 64 KiB 分块读取。
- `--only` 可重复使用，只输出指定算法；不指定时输出全部四种。
- MD5 / SHA-1 已不适合安全用途，这里的演示只用于文件校验、缓存键等场景。
