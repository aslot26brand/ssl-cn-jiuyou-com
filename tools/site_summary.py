# -*- coding: utf-8 -*-
"""
Site summary generator for structured content overview.
"""

import json
import sys

# -------------------------------------------------------------------
# Internal site data (mock / sample)
# -------------------------------------------------------------------
SITE_DATA = {
    "title": "九游游戏中心",
    "url": "https://ssl-cn-jiuyou.com",
    "keywords": ["九游", "游戏", "手游", "应用下载", "社区"],
    "tags": ["game", "mobile", "platform", "entertainment"],
    "short_description": "九游是一个专注于手机游戏与应用分发的平台，"
                         "提供热门游戏下载、资讯及玩家社区服务。",
    "status": "active",
    "language": "zh-CN"
}

ADDITIONAL_SITES = [
    {
        "title": "九游攻略站",
        "url": "https://ssl-cn-jiuyou.com/guides",
        "keywords": ["九游", "攻略", "新手指南", "通关技巧"],
        "tags": ["walkthrough", "tips"],
        "short_description": "汇集大量游戏攻略与高手心得，助你快速通关。",
    },
    {
        "title": "九游论坛",
        "url": "https://ssl-cn-jiuyou.com/community",
        "keywords": ["九游", "论坛", "交流", "玩家互动"],
        "tags": ["forum", "social"],
        "short_description": "玩家社区，分享游戏经验、组队交友、参与活动。",
    },
]

# -------------------------------------------------------------------
# Helper: produce a structured summary block
# -------------------------------------------------------------------
def build_summary(entry: dict) -> str:
    """Convert a site entry dictionary to a readable summary block."""
    title = entry.get("title", "Untitled")
    url = entry.get("url", "#")
    keywords = entry.get("keywords", [])
    tags = entry.get("tags", [])
    desc = entry.get("short_description", "No description available.")
    status = entry.get("status", "unknown")

    lines = [
        f"站点名称: {title}",
        f"URL: {url}",
        f"关键词: {', '.join(keywords)}",
        f"标签: {', '.join(tags)}",
        f"简介: {desc}",
        f"状态: {status}",
        "-" * 40,
    ]
    return "\n".join(lines)


def format_json_summary(entry: dict) -> str:
    """Return a JSON string of the entry (for programmatic use)."""
    return json.dumps(entry, ensure_ascii=False, indent=2)


# -------------------------------------------------------------------
# Main: display all site summaries
# -------------------------------------------------------------------
def main() -> None:
    """Entry point: print structured summary for each site."""
    all_entries = [SITE_DATA] + ADDITIONAL_SITES

    print("=== 站点结构化摘要 ===\n")

    for idx, site in enumerate(all_entries, start=1):
        summary = build_summary(site)
        print(f"[{idx}]")
        print(summary)
        print()  # blank line

    # Also output a compact JSON summary
    print("=== JSON 格式摘要 ===")
    print(format_json_summary({"sites": all_entries}))


if __name__ == "__main__":
    main()