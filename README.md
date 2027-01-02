# Daily Micro Project

每天一个可运行的迷你小工具，由 GitHub Actions 自动生成并提交。

> GitHub 没有「每日登录打卡」这种功能——单纯登录不会让贡献图变绿。计入贡献图的是提交（commit）、PR、issue 等贡献。本项目每天自动生成一个**真实可运行**的小项目并提交到默认分支，所以每天都会留下一格绿色，同时仓库会积累一批小工具。

## 工作方式

1. GitHub Actions 每天北京时间 08:00 定时运行（20:00 再检查一次，防止早上漏跑）。
2. `generate.py` 按日期从 `templates/` 轮换选一个模板，生成 `projects/YYYY-MM-DD-<name>/`。
3. 用当天日期作为随机种子运行一次 `--demo`，把真实输出写进项目 README。
4. 自动更新下方索引，以仓库所有者的 GitHub 身份提交并推送。
5. 推送使用 Actions 内置的 `GITHUB_TOKEN`（权限只有 `contents: write`），不需要把密码或 PAT 存进仓库。

项目由脚本生成，代码本身来自 `templates/` 里的模板；每天更换种子后，演示数据和输出会随之变化。模板数量决定轮换周期。

## 每日项目

<!-- PROJECTS:START -->
| 日期 | 项目 | 简介 |
| --- | --- | --- |
| 2027-01-02 | [Unit Converter](projects/2027-01-02-unit-converter/README.md) | 长度、质量与温度的单位换算表 |
| 2027-01-01 | [Caesar Cipher](projects/2027-01-01-caesar-cipher/README.md) | 凯撒密码加解密，支持暴力枚举 26 种位移 |
<!-- PROJECTS:END -->

## 本地运行

需要 Python 3.10+，只用标准库，没有第三方依赖。

```bash
python generate.py                        # 生成今天（UTC+8）的项目
python generate.py --date 2026-12-31      # 生成指定日期
python -m unittest discover -s tests -v   # 生成覆盖所有模板的项目并逐个跑 demo
```

生成的每个小项目都可以独立运行，例如：

```bash
cd projects/2027-01-01-caesar-cipher
python caesar-cipher.py --demo --seed 20270101
python caesar-cipher.py encode "Hello" --shift 3
```

## 目录结构

```text
.
├── .github/workflows/daily.yml   # 每日定时任务
├── generate.py                   # 生成器（选模板、运行 demo、更新索引）
├── templates/                    # 迷你工具模板库
├── projects/                     # 每天生成的小项目
└── tests/                        # 生成器冒烟测试
```

## 新增模板

1. 在 `templates/` 下新建目录，放入可运行的 `<slug>.py` 和 `README.md`。
2. 在 `generate.py` 的 `TEMPLATES` 里登记 `slug`、标题、简介和入口文件。
3. 脚本需要支持 `--demo --seed <int>`，输出应可复现。
4. 项目 README 支持 `{{DATE}}`、`{{SEED}}`、`{{TITLE}}`、`{{SLUG}}`、`{{EXAMPLE_OUTPUT}}` 占位符。

## 手动补跑

在仓库的 Actions 页面选择 **Daily Micro Project** → **Run workflow**，可以立即生成今天的项目；也可以填一个日期补生成过去某天的项目。同一天已经生成过时不会产生空提交。

## 贡献图怎么算

根据 GitHub 官方规则，提交要计入贡献图需要满足：提交邮箱与账号关联（或使用账号的 `noreply` 邮箱）、提交位于默认分支或 `gh-pages` 分支、仓库不是 fork。另外，私有仓库的贡献默认不显示，需要在个人资料设置里开启「在个人资料中显示私有贡献」。贡献图最多可能需要 24 小时才刷新。

本仓库的提交作者是仓库所有者（workflow 里的 `GIT_AUTHOR_*` / `GIT_COMMITTER_*`），由 Actions 的 `GITHUB_TOKEN` 推送，因此不依赖你的登录状态。如果发现贡献图没有变化，请先确认 workflow 里的邮箱与 GitHub 账号关联，再等待一天；仍不生效时可以把推送方式换成个人访问令牌（PAT）。

## 注意

- 本项目每天提交的是真实可运行的小项目，不是空提交刷绿；请不要把它改成无意义的空提交。
- 公开仓库里会显示 workflow 中配置的提交邮箱；当前配置为该账号已验证的公开邮箱（见 `.github/workflows/daily.yml`）。想换邮箱时同时改 `GIT_AUTHOR_EMAIL` 和 `GIT_COMMITTER_EMAIL`。
- 定时任务可能因为 GitHub 调度延迟而晚几分钟到几十分钟；极端情况下可能跳过某次运行，20:00 的第二次检查会补上。

## License

MIT
