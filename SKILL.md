---
name: portfolio-dashboard
description: 抓取 GitHub 用户 ZHB-615 的公开动态，生成个人技术周报，并支持查询技术栈。当用户询问如"生成本周技术报告"、"周笔最近在学什么技术？"或"抓取我的GitHub动态"等问题时，应激活此技能。
os: ["win32", "linux", "darwin"]
config:
  github_user: ZHB-615
---

# 个人技术能力看板 Skill

此技能用于自动化管理个人技术品牌，它通过调用 Python 脚本来完成任务。

## 配置信息
- **目标 GitHub 用户**: `ZHB-615`（在 `scripts/github_fetcher.py` 中已硬编码）

## 功能说明
1. **抓取 GitHub 动态**：获取用户 `ZHB-615` 最近一周的公开活动（如 commit、star 仓库、提交 issue 等）。
2. **生成技术周报**：将抓取到的动态汇总成一份 Markdown 格式的周报，保存至 `data/weekly_report.md`。
3. **查询技术栈**：返回一份预定义的、硬编码的技术能力摘要，用于回答"最近在学什么技术"这类问题。

## 使用场景
- 用户说："帮我抓取 GitHub 最新动态"
- 用户说："生成本周技术周报"
- 用户问："周笔最近在学什么技术？"

## 工具列表
此技能会通过 `execute_command` 工具调用 `scripts` 目录下的 `github_fetcher.py` Python 脚本。在调用脚本时，请传递特定的命令行参数。

| 工具/命令 | 描述 |
|---|---|
| `python scripts/github_fetcher.py fetch` | 获取并打印原始的 GitHub 事件 JSON 数据。 |
| `python scripts/github_fetcher.py report` | 生成 Markdown 格式的技术周报，并保存到 `data/weekly_report.md` 文件中。 |
| `python scripts/github_fetcher.py query` | 打印预定义的、硬编码的技术栈 JSON 数据。 |