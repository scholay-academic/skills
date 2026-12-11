#!/usr/bin/env python3
"""Check every GitHub repository listed in index.json.

Reports repositories that are missing, renamed (moved), archived, or not pushed
to for a long time, and licences that differ from the one the index states.
Prints a Markdown report; exits 1 when anything needs a maintainer's look.

Uses only the standard library. Set GITHUB_TOKEN to avoid the 60-request/hour
anonymous limit.
"""

from __future__ import annotations

import datetime as dt
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INDEX = ROOT / "index.json"
STALE_DAYS = 365
# How the index writes the cases GitHub reports as NOASSERTION and no licence.
INDEX_TO_SPDX = {"见原项目": "NOASSERTION", "未声明": "none"}


def entries() -> list[tuple[str, str]]:
    doc = json.loads(INDEX.read_text(encoding="utf-8"))
    return [(e["repo"], e["license"]) for e in doc["entries"]]


def fetch(repo: str) -> tuple[int, dict]:
    req = urllib.request.Request(
        f"https://api.github.com/repos/{repo}",
        headers={"Accept": "application/vnd.github+json", "User-Agent": "skills-index-check"},
    )
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return resp.status, json.load(resp)
    except urllib.error.HTTPError as err:
        return err.code, {}


def main() -> int:
    rows = entries()
    now = dt.datetime.now(dt.timezone.utc)
    problems: list[str] = []
    for repo, licence in rows:
        status, data = fetch(repo)
        if status != 200:
            problems.append(f"- `{repo}`: HTTP {status}, repository missing or private")
            continue
        actual = data.get("full_name", repo)
        if actual.lower() != repo.lower():
            problems.append(f"- `{repo}`: moved to `{actual}`")
        if data.get("archived"):
            problems.append(f"- `{repo}`: archived")
        pushed = data.get("pushed_at")
        if pushed:
            age = (now - dt.datetime.fromisoformat(pushed.replace("Z", "+00:00"))).days
            if age > STALE_DAYS:
                problems.append(f"- `{repo}`: no push for {age} days")
        spdx = (data.get("license") or {}).get("spdx_id") or "none"
        if spdx != INDEX_TO_SPDX.get(licence, licence):
            problems.append(f"- `{repo}`: licence is now `{spdx}`, index says `{licence}`")

    print(f"Checked {len(rows)} repositories on {now:%Y-%m-%d}.\n")
    if problems:
        print("\n".join(problems))
        return 1
    print("All entries OK.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
