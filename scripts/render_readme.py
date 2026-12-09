#!/usr/bin/env python3
"""Render the tables in README.md and README.zh-CN.md from data/*.yaml.

Each generated block sits between <!-- BEGIN:name --> and <!-- END:name -->.
Run `python scripts/render_readme.py` after editing data/, or with --check in CI
to fail when a README is out of date.
"""
import re
import sys
from pathlib import Path
from urllib.parse import quote

import yaml

ROOT = Path(__file__).resolve().parent.parent
READMES = {"en": ROOT / "README.md", "zh": ROOT / "README.zh-CN.md"}
CUTOFF = "2025-01"  # entries before this date go to Foundations

HEAD = {
    "reports": {"en": "| Date | System | Company | Stage | Deployment | Reported online gain |",
                "zh": "| 时间 | 系统 | 公司 | 环节 | 上线情况 | 报告的线上收益 |"},
    "papers": {"en": "| Date | Paper | Org | Stage | What it does |",
               "zh": "| 时间 | 论文 | 机构 | 环节 | 内容 |"},
    "foundations": {"en": "| Date | Work | Org | Stage | Note |",
                    "zh": "| 时间 | 工作 | 机构 | 环节 | 说明 |"},
    "articles": {"en": "| Date | Article | Source | Lang | Note |",
                 "zh": "| 时间 | 文章 | 来源 | 语言 | 说明 |"},
    "datasets": {"en": "| Dataset | Domain | Good for |",
                 "zh": "| 数据集 | 领域 | 适合研究 |"},
    "code": {"en": "| Repo | Implements | Official | Stars |",
             "zh": "| 仓库 | 内容 | 官方 | Stars |"},
}
EMPTY = {"en": "_No entries yet. [Add one](CONTRIBUTING.md)._", "zh": "_暂无条目，[欢迎补充](CONTRIBUTING.md)。_"}


SITE = "https://orangejustin.github.io/Awesome-GenRec-in-Industry/"


def load(name):
    return yaml.safe_load((ROOT / "data" / f"{name}.yaml").read_text(encoding="utf-8")) or []


def shield(label, message, color):
    """A static shields.io badge URL. Dashes and underscores are escaped as shields.io expects."""
    esc = lambda s: quote(str(s).replace("-", "--").replace("_", "__"), safe="")
    return f"https://img.shields.io/badge/{esc(label)}-{esc(message)}-{color}?style=flat&labelColor=5a5a5a"


def link(text, url):
    return f"[{text}]({url})" if url else str(text)


def cell(value):
    return str(value if value is not None else "").replace("|", "\\|").replace("\n", " ").strip()


def newest(items):
    return sorted(items, key=lambda e: str(e.get("date", "")), reverse=True)


def table(kind, rows, lang):
    if not rows:
        return EMPTY[lang]
    head = HEAD[kind][lang]
    sep = "|" + "|".join("---" for _ in range(head.count("|") - 1)) + "|"
    return "\n".join([head, sep, *("| " + " | ".join(cell(c) for c in r) + " |" for r in rows)])


def report_row(e):
    name = link(e["system"], e["url"])
    if e.get("code"):
        name += f" · [code]({e['code']})"
    return [e["date"], name, e["org"], e["stage"], e.get("online", ""), e.get("gain", "")]


def block(name, lang):
    reports, papers = load("tech_reports"), load("papers")
    recent = lambda e: str(e.get("date", "")) >= CUTOFF
    if name.startswith("reports_"):
        scen = name.split("_", 1)[1]
        rows = [report_row(e) for e in newest(reports) if recent(e) and e.get("scenario", "rec") == scen]
        return table("reports", rows, lang)
    if name == "papers":
        rows = [[e["date"], link(e["title"], e["url"]), e.get("org", ""), e["stage"], e.get("note", "")]
                for e in newest(papers) if recent(e)]
        return table("papers", rows, lang)
    if name == "foundations":
        old = [(e["date"], link(e["system"], e["url"]), e["org"], e["stage"], e.get("gain", "")) for e in reports if not recent(e)]
        old += [(e["date"], link(e["title"], e["url"]), e.get("org", ""), e["stage"], e.get("note", "")) for e in papers if not recent(e)]
        return table("foundations", sorted(old, key=lambda r: str(r[0]), reverse=True), lang)
    if name == "articles":
        rows = [[e["date"], link(e["title"], e["url"]), e.get("source", ""), e.get("lang", ""), e.get("note", "")] for e in newest(load("articles"))]
        return table("articles", rows, lang)
    if name == "datasets":
        return table("datasets", [[link(e["name"], e["url"]), e["domain"], e["good_for"]] for e in load("datasets")], lang)
    if name == "code":
        rows = [[link(e["repo"], f"https://github.com/{e['repo']}"), e["implements"],
                 "✅" if e.get("official") else "", e.get("stars", "")]
                for e in sorted(load("code"), key=lambda e: -int(e.get("stars") or 0))]
        return table("code", rows, lang)
    if name == "badges":
        # Row 1: status and trust, one neutral color. Row 2: counts, generated from data/.
        zh = lang == "zh"
        repo = "orangejustin/Awesome-GenRec-in-Industry"
        gh = f"https://github.com/{repo}"
        badges = [
            ("Awesome", "https://awesome.re/badge.svg", "https://awesome.re"),
            ("网站" if zh else "Website", shield("website", "live", "cfe8f3"), SITE),
            ("CI", f"{gh}/actions/workflows/ci.yml/badge.svg", f"{gh}/actions/workflows/ci.yml"),
            ("Stars", f"https://img.shields.io/github/stars/{repo}?style=flat&color=fce5c7&labelColor=5a5a5a", f"{gh}/stargazers"),
            ("许可证" if zh else "License", shield("license", "MIT", "d5ead8"), "LICENSE"),
        ]
        row1 = " ".join(f"[![{alt}]({src})]({href})" for alt, src, href in badges)
        orgs = len({e["org"] for e in reports if e["org"] != "unknown"})
        latest = max(str(e["date"]) for e in [*reports, *papers, *load("articles")])
        n = {"rep": len(reports), "org": orgs, "pap": len(papers), "art": len(load("articles")),
             "ds": len(load("datasets")), "code": len(load("code"))}
        if zh:
            parts = [f"{n['rep']} 个已上线系统", f"{n['org']} 家公司", f"{n['pap']} 篇论文", f"{n['art']} 篇工程文章",
                     f"{n['ds']} 个数据集", f"{n['code']} 个开源仓库", f"最新收录 {latest}",
                     '<a href="#how-entries-are-chosen">收录标准</a>']
        else:
            parts = [f"{n['rep']} deployed systems", f"{n['org']} companies", f"{n['pap']} papers", f"{n['art']} articles",
                     f"{n['ds']} datasets", f"{n['code']} code repos", f"newest entry {latest}",
                     '<a href="#how-entries-are-chosen">how entries are chosen</a>']
        return f"{row1}<br>\n<sub>{' · '.join(parts)}</sub>"
    raise KeyError(name)


def render(text, lang):
    def sub(m):
        return f"<!-- BEGIN:{m.group(1)} -->\n{block(m.group(1), lang)}\n<!-- END:{m.group(1)} -->"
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
