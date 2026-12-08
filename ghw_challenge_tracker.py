"""MLH Global Hack Week: Open Source Week 挑战进度检查工具."""

from __future__ import annotations

import argparse
import json
import re
import urllib.request
from dataclasses import dataclass
from typing import Iterable, List

CHALLENGES_MD_URL = (
    "https://www.mlh.com/events/global-hack-week-open-source-week-1e/challenges.md"
)
DEFAULT_UA = "ghw-challenge-tracker/1.0"


@dataclass(frozen=True)
class ChallengeItem:
    title: str
    url: str
    summary: str = ""


def parse_challenges_markdown(markdown_text: str) -> List[ChallengeItem]:
    """从 MLH 官方 challenges.md 文本中解析挑战条目。"""
    items: List[ChallengeItem] = []
    pattern = re.compile(r"^-\s+\[([^\]]+)\]\((https?://[^)]+)\)(?::\s*(.*))?$")
    for line in markdown_text.splitlines():
        match = pattern.match(line.strip())
        if match:
            title, url, summary = match.groups()
            items.append(
                ChallengeItem(
                    title=title.strip(),
                    url=url.strip(),
                    summary=(summary or "").strip(),
                )
            )
    return items


def fetch_challenges(url: str = CHALLENGES_MD_URL, timeout: int = 10) -> List[ChallengeItem]:
    """拉取远程挑战列表并解析。"""
    req = urllib.request.Request(url, headers={"User-Agent": DEFAULT_UA})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        text = resp.read().decode("utf-8")
    return parse_challenges_markdown(text)


def filter_challenges(
    items: Iterable[ChallengeItem], keyword: str = ""
) -> List[ChallengeItem]:
    """按关键词筛选挑战。"""
    kw = keyword.strip().lower()
    if not kw:
        return list(items)
    return [
        item
        for item in items
        if kw in item.title.lower() or kw in item.summary.lower()
    ]


def render_markdown_table(items: Iterable[ChallengeItem]) -> str:
    """导出为便于记录到 GitHub / 笔记中的 Markdown 表格。"""
    lines = ["| 挑战名称 | 链接 | 状态 |", "|---|---|---|"]
    for item in items:
        lines.append(f"| {item.title} | {item.url} | 待核对 |")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Fetch and filter MLH GHW challenges.")
    parser.add_argument("--keyword", "-k", default="", help="Filter by keyword")
    parser.add_argument("--json", action="store_true", help="Output JSON instead of Markdown")
    args = parser.parse_args()

    items = filter_challenges(fetch_challenges(), args.keyword)
    if args.json:
        print(json.dumps([item.__dict__ for item in items], ensure_ascii=False, indent=2))
    else:
        print(render_markdown_table(items))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
