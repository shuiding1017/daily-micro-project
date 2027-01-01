# {{TITLE}}

> 日期：{{DATE}} · 种子：{{SEED}} · 由 [Daily Micro Project](../../README.md) 自动生成

探索素数的小工具：埃拉托斯特尼筛法、试除法素性判定、质因数分解。

## 快速开始

```bash
python prime-lab.py 100
python prime-lab.py --is-prime 97
python prime-lab.py --factor 123456
```

## 示例

```text
$ python prime-lab.py --demo --seed {{SEED}}
{{EXAMPLE_OUTPUT}}
```

## 说明

- `prime-lab.py N` 列出不超过 `N` 的全部素数（`N` 最大 5,000,000）。
- `--is-prime N` 用试除法判断；`--factor N` 返回 `p^e` 形式的质因数分解。
- 所有输出只依赖命令行参数，不访问网络。
