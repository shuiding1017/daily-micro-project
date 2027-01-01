# {{TITLE}}

> 日期：{{DATE}} · 种子：{{SEED}} · 由 [Daily Micro Project](../../README.md) 自动生成

一个不依赖第三方库的强密码生成器：使用 `secrets` 生成随机密码、保证需要的字符类别都出现，并估算信息熵。

## 快速开始

```bash
python password-forge.py --length 20 --count 3
python password-forge.py --no-symbols --length 12
python password-forge.py --seed 42 --length 16   # 可复现输出（仅用于演示）
```

## 示例

```text
$ python password-forge.py --demo --seed {{SEED}}
{{EXAMPLE_OUTPUT}}
```

## 说明

- 不传 `--seed` 时使用 `secrets.SystemRandom()`，适合生成真实密码。
- `--seed` 使用普通伪随机数，只用于复现演示输出，不能用于真实密码。
- `--length` 范围 1–256（需要满足所选字符类别的最小长度），`--count` 范围 1–100。
