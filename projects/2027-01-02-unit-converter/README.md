# Unit Converter

> 日期：2027-01-02 · 种子：20270102 · 由 [Daily Micro Project](../../README.md) 自动生成

长度、质量和温度的单位换算命令行小工具。

## 快速开始

```bash
python unit-converter.py 10 km mi
python unit-converter.py 100 c f
python unit-converter.py --list
```

## 示例

```text
$ python unit-converter.py --demo --seed 20270102
Unit Converter - demo (seed 20270102)
  15.61 km = 1.561e+06 cm
  146.1 lb = 6.627e+07 mg
  35.9 c = 96.62 f
```

## 说明

- 长度：`mm cm m km in ft yd mi`；质量：`mg g kg oz lb`；温度：`c f k`（摄氏、华氏、开尔文）。
- 单位名不区分大小写；跨类别换算（例如 `km` 到 `kg`）会报错。
- `--list` 列出全部支持的单位。
