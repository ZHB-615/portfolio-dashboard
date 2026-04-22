\# 个人技术能力看板 (Portfolio Dashboard)



基于 OpenClaw 多智能体框架的 AI 自动化技能项目，通过自然语言指令自动抓取 GitHub 动态并生成技术周报。



\## 🎯 功能特性



\- 🔍 \*\*GitHub 动态抓取\*\*：自动获取指定用户的公开活动（commit、PR、Issue、Star 等）

\- 📊 \*\*技术周报生成\*\*：将动态汇总为结构化的 Markdown 周报

\- 💬 \*\*自然语言交互\*\*：支持“生成本周技术周报”、“查询我的技术栈”等指令

\- 🤖 \*\*AI Agent 闭环\*\*：完整走通感知-规划-执行链路



\## 🛠️ 技术栈



| 层级 | 技术 |

|:---|:---|

| AI 框架 | OpenClaw Gateway |

| 大模型 | 阿里云百炼 Qwen3.5-Plus |

| 开发语言 | Python 3.12+ |

| 技能定义 | OpenClaw Skill (SKILL.md) |

| 数据来源 | GitHub API |



\## 📁 项目结构



\\`\\`\\`

portfolio-dashboard/

├── SKILL.md                    # 技能定义文件（触发词、工具列表）

├── scripts/

│   └── github\_fetcher.py       # GitHub 动态抓取脚本

├── .env.example                # 环境变量配置模板

├── openclaw.json.example       # OpenClaw 配置文件模板

├── .gitignore                  # Git 忽略规则

└── README.md                   # 项目说明

\\`\\`\\`



\## 🚀 快速开始



\### 1. 环境要求

\- Python 3.12+

\- OpenClaw 2026.4.15+

\- 阿里云百炼 API Key（免费额度）



\### 2. 配置



\\`\\`\\`bash

\# 复制配置文件模板

cp .env.example .env

cp openclaw.json.example openclaw.json

\\`\\`\\`



编辑 `.env` 和 `openclaw.json`，填入你的百炼 API Key 和网关密码。



\### 3. 部署技能



将整个 `portfolio-dashboard` 文件夹放置于 OpenClaw 工作区的 `skills` 目录下：



\\`\\`\\`

C:\\Users\\你的用户名\\.openclaw\\workspace\\skills\\portfolio-dashboard\\

\\`\\`\\`



重启 OpenClaw 网关：



\\`\\`\\`bash

openclaw gateway restart

openclaw skills list  # 确认技能已加载

\\`\\`\\`



\### 4. 使用



在 OpenClaw Web UI 或飞书等渠道中发送以下指令：



| 指令 | 功能 |

|:---|:---|

| “生成本周技术周报” | 抓取 GitHub 动态，生成 Markdown 周报 |

| “周笔最近在学什么技术？” | 返回预定义的技术栈摘要 |

| “帮我抓取 GitHub 最新动态” | 返回原始 JSON 数据 |



\## 📊 示例输出



生成的技术周报包含以下内容：

\- 本周活跃仓库数与总提交数

\- 各仓库活动详情（提交记录、PR、Issue）

\- 涉及的技术语言

\- 近期关注方向



\## 👤 作者



\*\*周笔\*\*  

武汉轻工大学 计算机科学与技术



\- GitHub: \[ZHB-615](https://github.com/ZHB-615)



\## 📄 许可证



MIT License

