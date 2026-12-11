#!/usr/bin/env python3
"""Write README.md's index section from index.json.

The section lies between the markers <!-- index:start --> and <!-- index:end -->.
With --check, change nothing and exit 1 if README.md is out of date or
index.json breaks a rule. Standard library only.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INDEX = ROOT / "index.json"
README = ROOT / "README.md"
START, END = "<!-- index:start -->", "<!-- index:end -->"


def validate(doc: dict) -> list[str]:
    errors = []
    cats = {c["id"] for c in doc["categories"]}
    tasks = set(doc["tasks"])
    seen = set()
    for e in doc["entries"]:
        repo = e["repo"]
        if repo.lower() in seen:
            errors.append(f"{repo}: listed twice")
        seen.add(repo.lower())
        if e["category"] not in cats:
            errors.append(f"{repo}: unknown category {e['category']}")
        for t in e["tasks"]:
            if t not in tasks:
                errors.append(f"{repo}: unknown task {t}")
        if "|" in e["summary"] or "\n" in e["summary"]:
            errors.append(f"{repo}: summary must be one line without |")
        if e["category"] != "index" and e["skill_files"] == 0:
            errors.append(f"{repo}: no SKILL.md, so not a skill repository")
    return errors


def render(doc: dict) -> str:
    task_titles = {
        "assistant": "综合", "search": "检索", "writing": "写作", "figures": "图表",
        "analysis": "分析", "peer-review": "审稿", "slides": "幻灯片", "patent": "专利",
    }
    by_cat: dict[str, list[dict]] = {}
    for e in doc["entries"]:
        by_cat.setdefault(e["category"], []).append(e)
    cats = [c for c in doc["categories"] if by_cat.get(c["id"])]
    out = [START, "", f"共 {len(doc['entries'])} 个项目。条目按收录时间排列，新的在后。数据源是 [`index.json`](index.json)。", ""]
    for c in cats:
        out.append(f"- [{c['title']}](#{anchor(c['title'])})")
    for c in cats:
        out += ["", f"### {c['title']}", ""]
        if c.get("note"):
            out += [c["note"], ""]
        out += ["项目|简述|Workbench 任务|许可证", "---|---|---|---"]
        for e in by_cat[c["id"]]:
            t = "、".join(task_titles[x] for x in e["tasks"]) or "—"
            out.append(f"[{e['name']}](https://github.com/{e['repo']})|{e['summary']}|{t}|{e['license']}")
    out += ["", END]
    return "\n".join(out)


def anchor(title: str) -> str:
    return re.sub(r"[^\w\- ]", "", title.lower()).replace(" ", "-")


def main() -> int:
    check = "--check" in sys.argv[1:]
    doc = json.loads(INDEX.read_text(encoding="utf-8"))
    errors = validate(doc)
    if errors:
        print("\n".join(errors))
        return 1
    text = README.read_text(encoding="utf-8")
    i, j = text.index(START), text.index(END) + len(END)
    new = text[:i] + render(doc) + text[j:]
    if new == text:
        print("README.md is up to date.")
        return 0
    if check:
        print("README.md is out of date: run python3 scripts/build_readme.py")
        return 1
    README.write_text(new, encoding="utf-8")
    print("README.md written.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
