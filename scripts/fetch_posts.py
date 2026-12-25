#!/usr/bin/env python3
"""Fetch latest DEV.to + Medium posts via public RSS (stdlib only) and update the
WRITING:START / WRITING:END block inside README.md.
"""

from __future__ import annotations

import json
import re
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
OUT_JSON = ROOT / "data" / "posts.json"

FEEDS = [
    ("DEV.to", "https://dev.to/feed/buamod", 3),
    ("Medium", "https://medium.com/feed/@buamod", 2),
]


def fetch_xml(url: str) -> bytes:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0 (compatible; buamod-profile-bot/1.0; +https://github.com/buamod/buamod)",
            "Accept": "application/rss+xml, application/xml, text/xml",
        },
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.read()


def parse_posts() -> list[dict]:
    posts: list[dict] = []
    for platform, url, limit in FEEDS:
        try:
            raw = fetch_xml(url)
            root = ET.fromstring(raw)
            items = root.findall(".//item")[:limit]
            for item in items:
                title_el = item.find("title")
                link_el = item.find("link")
                date_el = item.find("pubDate")
                if title_el is None or link_el is None:
                    continue
                title = (title_el.text or "").strip()
                link = (link_el.text or "").strip()
                date = (date_el.text or "").strip() if date_el is not None else ""
                if title and link:
                    posts.append({"platform": platform, "title": title, "link": link, "date": date})
        except Exception as exc:
            print(f"Warning: failed fetching {platform} ({url}): {exc}")
    return posts


def render_markdown(posts: list[dict]) -> str:
    lines = []
    for p in posts:
        lines.append(f"- **{p['platform']}:** [{p['title']}]({p['link']})")
    lines.append("")
    lines.append("More writing: **DEV.to** [dev.to/buamod](https://dev.to/buamod) · **Medium** [buamod.medium.com](https://buamod.medium.com/)")
    return "\n".join(lines)


def main() -> None:
    posts = parse_posts()
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(posts, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    if README.exists() and posts:
        text = README.read_text(encoding="utf-8")
        new_block = render_markdown(posts)
        updated, count = re.subn(
            r"<!-- WRITING:START -->.*?<!-- WRITING:END -->",
            f"<!-- WRITING:START -->\n{new_block}\n<!-- WRITING:END -->",
            text,
            flags=re.DOTALL,
        )
        if count:
            README.write_text(updated, encoding="utf-8")
            print(f"Updated README.md writing section with {len(posts)} posts")
        else:
            print("Warning: WRITING markers not found in README.md")
    else:
        print(f"Fetched {len(posts)} posts (README not updated)")


if __name__ == "__main__":
    main()
