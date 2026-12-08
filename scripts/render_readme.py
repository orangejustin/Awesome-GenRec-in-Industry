#!/usr/bin/env python3
"""Render the tables in README.md and README.zh-CN.md from data/*.yaml.

Each table sits between <!-- BEGIN:name --> and <!-- END:name --> markers.
Run `python scripts/render_readme.py` after editing data/, or with --check in CI
to fail when the README is out of date.
"""
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
READMES = {"en": ROOT / "README.md", "zh": ROOT / "README.zh-CN.md"}

HEAD = {
    "tech_reports": {
        "en": "| Date | System | Org | Stage | Online evidence | Reported gain | Code |",
        "zh": "| 时间 | 系统 | 公司 | 环节 | 线上情况 | 报告收益 | 代码 |",
    },
    "papers": {
        "en": "| Date | Paper | Org | Venue | Stage | Note |",
        "zh": "| 时间 | 论文 | 机构 | 发表 | 环节 | 说明 |",
    },
    "code": {
        "en": "| Repo | Implements | Official | Stars |",
        "zh": "| 仓库 | 实现内容 | 官方 | Stars |",
    },
    "datasets": {
        "en": "| Dataset | Domain | Good for |",
        "zh": "| 数据集 | 领域 | 适合做什么 |",
    },
    "articles": {
        "en": "| Date | Article | Source | Lang |",
        "zh": "| 时间 | 文章 | 来源 | 语言 |",
    },
}


def load(name):
    data = yaml.safe_load((ROOT / "data" / f"{name}.yaml").read_text(encoding="utf-8"))
    return data or []


def link(text, url):
    return f"[{text}]({url})" if url else text


def cell(value):
    return str(value if value is not None else "").replace("|", "\\|").strip()


def rows(name, lang):
    items = load(name)
    out = []
    if name == "tech_reports":
        for e in sorted(items, key=lambda e: str(e["date"]), reverse=True):
            code = link("code", e.get("code")) if e.get("code") else "–"
            out.append([e["date"], link(e["system"], e["url"]), e["org"], e["stage"],
                        e.get("online", ""), e.get("gain", ""), code])
    elif name == "papers":
        for e in sorted(items, key=lambda e: str(e["date"]), reverse=True):
            out.append([e["date"], link(e["title"], e["url"]), e.get("org", ""),
                        e.get("venue", ""), e["stage"], e.get("note", "")])
    elif name == "code":
        for e in sorted(items, key=lambda e: -int(e.get("stars") or 0)):
            repo = e["repo"]
            out.append([link(repo, f"https://github.com/{repo}"), e["implements"],
                        "✅" if e.get("official") else "", e.get("stars", "")])
    elif name == "datasets":
        for e in items:
            out.append([link(e["name"], e["url"]), e["domain"], e["good_for"]])
    elif name == "articles":
        for e in sorted(items, key=lambda e: str(e["date"]), reverse=True):
            out.append([e["date"], link(e["title"], e["url"]), e.get("source", ""), e.get("lang", "")])
    if not out:
        return "_No entries yet. [Add one](CONTRIBUTING.md)._" if lang == "en" else "_暂无条目，[欢迎补充](CONTRIBUTING.md)。_"
    head = HEAD[name][lang]
    sep = "|" + "|".join("---" for _ in range(head.count("|") - 1)) + "|"
    body = ["| " + " | ".join(cell(c) for c in r) + " |" for r in out]
    return "\n".join([head, sep, *body])


def render(text, lang):
    def sub(m):
        name = m.group(1)
        return f"<!-- BEGIN:{name} -->\n{rows(name, lang)}\n<!-- END:{name} -->"
    return re.sub(r"<!-- BEGIN:(\w+) -->.*?<!-- END:\1 -->", sub, text, flags=re.S)


def main():
    check = "--check" in sys.argv
    stale = []
    for lang, path in READMES.items():
        old = path.read_text(encoding="utf-8")
        new = render(old, lang)
        if new != old:
            stale.append(path.name)
            if not check:
                path.write_text(new, encoding="utf-8")
    if check and stale:
        print("Out of date, run scripts/render_readme.py:", ", ".join(stale))
        sys.exit(1)
    print("ok" if not stale else "updated: " + ", ".join(stale))


if __name__ == "__main__":
    main()
