#!/usr/bin/env python3
"""Fetch buamod's public GitHub contribution calendar HTML (no token, stdlib only)
and save normalized daily counts to data/contributions.json.
"""

from __future__ import annotations

import json
import re
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_JSON = ROOT / "data" / "contributions.json"
USERNAME = "buamod"
URL = f"https://github.com/users/{USERNAME}/contributions"


def fetch_html(url: str) -> str:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0 (compatible; buamod-profile-bot/1.0; +https://github.com/buamod/buamod)",
            "Accept": "text/html",
        },
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.read().decode("utf-8", errors="replace")


def parse_contributions(html: str) -> dict:
    # Map tooltip target id -> exact contribution count
    tooltip_counts: dict[str, int] = {}
    for match in re.finditer(
        r'<tool-tip[^>]*for="([^"]+)"[^>]*>(.*?)</tool-tip>',
        html,
        flags=re.DOTALL,
    ):
        target_id = match.group(1)
        text = match.group(2).strip()
        if text.startswith("No contributions"):
            tooltip_counts[target_id] = 0
        else:
            num_m = re.match(r"(\d+)\s+contribution", text)
            if num_m:
                tooltip_counts[target_id] = int(num_m.group(1))

    days: list[dict] = []
    for match in re.finditer(r"<td\b([^>]*)>", html):
        attrs = match.group(1)
        date_m = re.search(r'data-date="([^"]+)"', attrs)
        id_m = re.search(r'id="([^"]+)"', attrs)
        if not date_m:
            continue
        level_m = re.search(r'data-level="([^"]+)"', attrs)
        date_str = date_m.group(1)
        level = int(level_m.group(1)) if level_m else 0
        comp_id = id_m.group(1) if id_m else ""
        count = tooltip_counts.get(comp_id, 0)
        if count == 0 and level > 0:
            # Fallback if tooltip omitted: approximate from level
            count = level
        days.append({"date": date_str, "count": count, "level": level})

    days.sort(key=lambda d: d["date"])
    total = sum(d["count"] for d in days)

    # Longest streak and best day
    longest_streak = 0
    run = 0
    for d in days:
        if d["count"] > 0:
            run += 1
            longest_streak = max(longest_streak, run)
        else:
            run = 0

    best_day = max(days, key=lambda d: d["count"], default={"date": "", "count": 0})

    # Last 18 weeks for compact card highlight
    weeks_18_start = days[-126]["date"] if len(days) >= 126 else days[0]["date"]
    recent_total = sum(d["count"] for d in days if d["date"] >= weeks_18_start)

    return {
        "username": USERNAME,
        "total": total,
        "days": days,
        "longest_streak": longest_streak,
        "best_day": best_day,
        "recent_18w_total": recent_total,
    }


def main() -> None:
    html = fetch_html(URL)
    data = parse_contributions(html)
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    print(
        f"Fetched {len(data['days'])} days — total={data['total']} "
        f"streak={data['longest_streak']} best={data['best_day']}"
    )


if __name__ == "__main__":
    main()
