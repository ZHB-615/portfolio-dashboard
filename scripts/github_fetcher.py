#!/usr/bin/env python3
"""
GitHub 动态抓取脚本 - 增强版
用于 OpenClaw portfolio-dashboard Skill
功能：抓取详细动态、生成结构化周报、提取技术标签
"""
import json
import urllib.request
import os
import sys
from datetime import datetime, timedelta

# --- 配置区域 ---
GITHUB_USERNAME = 'ZHB-615'
# -----------------

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SKILL_DIR = os.path.dirname(SCRIPT_DIR)
OUTPUT_DIR = os.path.join(SKILL_DIR, 'data')
os.makedirs(OUTPUT_DIR, exist_ok=True)

def fetch_github_events():
    """从 GitHub API 抓取用户的公开动态"""
    url = f"https://api.github.com/users/{GITHUB_USERNAME}/events/public"
    req = urllib.request.Request(url)
    req.add_header("Accept", "application/vnd.github.v3+json")
    try:
        with urllib.request.urlopen(req) as response:
            return json.loads(response.read().decode())
    except Exception as e:
        print(f"错误：GitHub API 请求失败 - {e}", file=sys.stderr)
        return []

def fetch_repo_info(repo_name):
    """获取仓库的详细信息（描述、语言、Star数）"""
    url = f"https://api.github.com/repos/{repo_name}"
    req = urllib.request.Request(url)
    req.add_header("Accept", "application/vnd.github.v3+json")
    try:
        with urllib.request.urlopen(req) as response:
            data = json.loads(response.read().decode())
            return {
                "description": data.get("description", "暂无描述"),
                "language": data.get("language", "未知"),
                "stars": data.get("stargazers_count", 0)
            }
    except:
        return {"description": "获取失败", "language": "未知", "stars": 0}

def format_events_detailed(events):
    """将事件格式化为详细的周报内容，按仓库分组"""
    one_week_ago = datetime.now() - timedelta(days=7)
    repo_activities = {}
    total_commits = 0
    
    for event in events:
        created_at = datetime.strptime(event["created_at"], "%Y-%m-%dT%H:%M:%SZ")
        if created_at < one_week_ago:
            continue
        
        repo_name = event["repo"]["name"]
        if repo_name not in repo_activities:
            repo_activities[repo_name] = {
                "commits": 0,
                "commit_messages": [],
                "pr_actions": [],
                "issue_actions": [],
                "created_branches": [],
                "starred": False
            }
        
        e_type = event["type"]
        payload = event.get("payload", {})
        
        if e_type == "PushEvent":
            commits = payload.get("commits", [])
            repo_activities[repo_name]["commits"] += len(commits)
            total_commits += len(commits)
            for commit in commits[:3]:  # 最多取前3条commit信息
                msg = commit.get("message", "").split("\n")[0][:50]
                repo_activities[repo_name]["commit_messages"].append(msg)
                
        elif e_type == "PullRequestEvent":
            action = payload.get("action", "")
            pr_title = payload.get("pull_request", {}).get("title", "")[:50]
            repo_activities[repo_name]["pr_actions"].append(f"{action}: {pr_title}")
            
        elif e_type == "IssuesEvent":
            action = payload.get("action", "")
            issue_title = payload.get("issue", {}).get("title", "")[:50]
            repo_activities[repo_name]["issue_actions"].append(f"{action}: {issue_title}")
            
        elif e_type == "CreateEvent" and payload.get("ref_type") == "branch":
            branch = payload.get("ref", "未知分支")
            repo_activities[repo_name]["created_branches"].append(branch)
            
        elif e_type == "WatchEvent":
            repo_activities[repo_name]["starred"] = True

    return repo_activities, total_commits

def generate_weekly_report():
    """生成详细的技术周报并保存为 Markdown 文件"""
    events = fetch_github_events()
    if not events:
        print("警告：未获取到 GitHub 动态，可能网络问题或 Token 限制", file=sys.stderr)
        events = []  # 确保后续处理不报错

    repo_activities, total_commits = format_events_detailed(events)
    
    # 报告头部
    report_lines = [
        f"# 周笔 · 技术周报",
        f"**生成时间**: {datetime.now().strftime('%Y-%m-%d %H:%M')}",
        "",
        "## 📊 本周概览",
    ]
    
    if repo_activities:
        report_lines.append(f"- **活跃仓库数**: {len(repo_activities)} 个")
        report_lines.append(f"- **总提交数**: {total_commits} 次")
        report_lines.append(f"- **涉及技术栈**: 见各仓库详情")
    else:
        report_lines.append("本周暂无公开动态，可能正在潜心学习或进行本地项目开发 🚀")
    
    report_lines.append("")
    report_lines.append("## 📁 仓库活动详情")
    
    # 逐个仓库生成详情
    for repo_name, activity in repo_activities.items():
        repo_info = fetch_repo_info(repo_name)
        
        report_lines.append(f"### 🔹 [{repo_name}](https://github.com/{repo_name})")
        report_lines.append(f"- **描述**: {repo_info['description']}")
        report_lines.append(f"- **主要语言**: {repo_info['language']} | ⭐ {repo_info['stars']} stars")
        
        if activity["commits"] > 0:
            report_lines.append(f"- **提交记录** ({activity['commits']} 次):")
            for msg in activity["commit_messages"]:
                report_lines.append(f"  - `{msg}`")
                
        if activity["pr_actions"]:
            report_lines.append(f"- **PR 动态**:")
            for pr in activity["pr_actions"]:
                report_lines.append(f"  - {pr}")
                
        if activity["issue_actions"]:
            report_lines.append(f"- **Issue 动态**:")
            for issue in activity["issue_actions"]:
                report_lines.append(f"  - {issue}")
                
        if activity["created_branches"]:
            report_lines.append(f"- **新建分支**: {', '.join(activity['created_branches'])}")
            
        if activity["starred"]:
            report_lines.append(f"- ⭐ 本周收藏了此仓库")
        
        report_lines.append("")
    
    # 技术栈总结（硬编码 + 动态提取）
    languages_used = set()
    for repo_name in repo_activities.keys():
        info = fetch_repo_info(repo_name)
        if info['language'] != "未知":
            languages_used.add(info['language'])
    
    report_lines.extend([
        "## 📚 技术栈与方向",
        "- **主力语言**: C/C++（嵌入式/系统编程）",
        f"- **本周涉及语言**: {', '.join(languages_used) if languages_used else '无'}",
        "- **AI 工具链**: LangChain, OpenClaw, Ollama, Function Call",
        "- **嵌入式**: FreeRTOS, UART/SPI/I2C, Altium Designer, 立创EDA",
        "",
        "## 🔭 近期关注方向",
        "- 大模型端侧部署（QNN/TensorRT）",
        "- 多智能体协作框架（OpenClaw Skill 开发）",
        "- 嵌入式 AI 推理优化",
        "",
        "---",
        "*本报告由 OpenClaw `portfolio-dashboard` 技能自动生成*"
    ])
    
    report_path = os.path.join(OUTPUT_DIR, "weekly_report.md")
    with open(report_path, "w", encoding="utf-8") as f:
        f.write("\n".join(report_lines))
    return report_path

def query_tech_stack():
    """返回硬编码的技术栈摘要"""
    tech_stack = {
        "languages": ["C/C++", "Python (学习中)", "Matlab"],
        "embedded": ["FreeRTOS", "UART/SPI/I2C", "Altium Designer", "立创EDA"],
        "ai": ["LangChain", "OpenClaw", "Ollama", "Function Call"],
        "recent_focus": ["大模型端侧部署", "多智能体协作", "嵌入式AI推理"]
    }
    return json.dumps(tech_stack, indent=2, ensure_ascii=False)

if __name__ == "__main__":
    if len(sys.argv) > 1:
        cmd = sys.argv[1]
        if cmd == "fetch":
            print(json.dumps(fetch_github_events(), indent=2, ensure_ascii=False))
        elif cmd == "report":
            print(f"✅ 周报已生成: {generate_weekly_report()}")
        elif cmd == "query":
            print(query_tech_stack())
        else:
            print(f"❌ 未知命令: {cmd}")
    else:
        print(f"用法: python {sys.argv[0]} <fetch|report|query>")