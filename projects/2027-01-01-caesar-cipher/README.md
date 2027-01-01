# Caesar Cipher

> 日期：2027-01-01 · 种子：20270101 · 由 [Daily Micro Project](../../README.md) 自动生成

凯撒密码加解密工具：只移动英文字母，保留大小写、空格和标点；附带 26 种位移的暴力枚举。

## 快速开始

```bash
python caesar-cipher.py encode "Hello, World!" --shift 3
python caesar-cipher.py decode "Khoor, Zruog!" --shift 3
python caesar-cipher.py brute "Khoor, Zruog!"
```

## 示例

```text
$ python caesar-cipher.py --demo --seed 20270101
Caesar Cipher - demo (seed 20270101)
shift     : 18
plaintext : THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG
ciphertext: LZW IMAUC TJGOF XGP BMEHK GNWJ LZW DSRQ VGY
decrypted : THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG
round-trip: OK
```

## 说明

- `--shift` 可以是任意整数，内部会对 26 取模。
- 非英文字母（数字、空格、标点、中文）原样保留。
- `brute` 会列出 0–25 的全部解码结果，方便手工识别原文。
