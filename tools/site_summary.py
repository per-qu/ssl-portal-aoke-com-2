#!/usr/bin/env python3
"""
tools/site_summary.py – 生成结构化站点摘要
"""

import json
import datetime

# 内置站点资料（静态配置）
SITE_DATA = {
    "title": "AOKE 入口门户",
    "url": "https://ssl-portal-aoke.com",
    "keywords": ["aoke", "portal", "ssl", "authentication"],
    "tags": ["web", "gateway", "secure"],
    "description": "AOKE 统一认证入口，提供 SSL 加密通道与身份校验服务。"
}

def build_summary(record: dict) -> dict:
    """从原始记录生成结构化摘要"""
    return {
        "title": record.get("title", "未命名站点"),
        "url": record.get("url", ""),
        "keywords": record.get("keywords", []),
        "tags": record.get("tags", []),
        "description": record.get("description", ""),
        "generated_at": datetime.datetime.utcnow().isoformat() + "Z"
    }

def format_keywords(kw_list: list) -> str:
    """格式化关键词列表为可读字符串"""
    return ", ".join(kw_list) if kw_list else "无关键词"

def format_tags(tag_list: list) -> str:
    """格式化标签列表"""
    return " | ".join(tag_list) if tag_list else "无标签"

def print_summary(summary: dict) -> None:
    """以结构化方式打印摘要"""
    sep = "=" * 48
    print(sep)
    print(f"  站点名称   : {summary['title']}")
    print(f"  URL         : {summary['url']}")
    print(f"  关键词      : {format_keywords(summary['keywords'])}")
    print(f"  标签        : {format_tags(summary['tags'])}")
    print(f"  简短说明    : {summary['description']}")
    print(f"  生成时间    : {summary['generated_at']}")
    print(sep)

def export_json(summary: dict, filepath: str = None) -> str:
    """将摘要导出为 JSON 字符串（可写入文件）"""
    output = json.dumps(summary, ensure_ascii=False, indent=2)
    if filepath:
        with open(filepath, "w", encoding="utf-8") as fh:
            fh.write(output)
    return output

def main():
    # 生成摘要
    summary = build_summary(SITE_DATA)

    # 控制台输出
    print_summary(summary)

    # 导出为 JSON 文件
    json_path = "site_summary_output.json"
    export_json(summary, json_path)
    print(f"\n摘要已导出至文件: {json_path}")

if __name__ == "__main__":
    main()