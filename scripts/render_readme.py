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
    "foundations": {"en": "| Date | Work | Org | Stage | Why it matters |",
                    "zh": "| 时间 | 工作 | 机构 | 环节 | 意义 |"},
    "articles": {"en": "| Date | Article | Source | Lang |",
                 "zh": "| 时间 | 文章 | 来源 | 语言 |"},
    "datasets": {"en": "| Dataset | Domain | Good for |",
                 "zh": "| 数据集 | 领域 | 适合研究 |"},
    "code": {"en": "| Repo | Implements | Official | Stars |",
             "zh": "| 仓库 | 内容 | 官方 | Stars |"},
}
EMPTY = {"en": "_No entries yet. [Add one](CONTRIBUTING.md)._", "zh": "_暂无条目，[欢迎补充](CONTRIBUTING.md)。_"}


def load(name):
    return yaml.safe_load((ROOT / "data" / f"{name}.yaml").read_text(encoding="utf-8")) or []


def shield(label, message, color):
    """A static shields.io badge URL. Dashes and underscores are escaped as shields.io expects."""
    esc = lambda s: quote(str(s).replace("-", "--").replace("_", "__"), safe="")
    return f"https://img.shields.io/badge/{esc(label)}-{esc(message)}-{color}?style=flat"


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
        rows = [[e["date"], link(e["title"], e["url"]), e.get("source", ""), e.get("lang", "")] for e in newest(load("articles"))]
        return table("articles", rows, lang)
    if name == "datasets":
        return table("datasets", [[link(e["name"], e["url"]), e["domain"], e["good_for"]] for e in load("datasets")], lang)
    if name == "code":
        rows = [[link(e["repo"], f"https://github.com/{e['repo']}"), e["implements"],
                 "✅" if e.get("official") else "", e.get("stars", "")]
                for e in sorted(load("code"), key=lambda e: -int(e.get("stars") or 0))]
        return table("code", rows, lang)
    if name == "badges":
        n_rep = len(reports)
        orgs = len({e["org"] for e in reports if e["org"] != "unknown"})
        latest = max(str(e["date"]) for e in reports)
        zh = lang == "zh"
        dep = "#已上线系统" if zh else "#deployed-systems"
        repo = "orangejustin/Awesome-GenRec-in-Industry"
        items = [
            ("https://awesome.re", "https://awesome.re/badge.svg", "Awesome"),
            (dep, shield("已上线系统" if zh else "deployed systems", n_rep, "0f7b4f"),
             f"{n_rep} 个已上线系统" if zh else f"{n_rep} deployed systems"),
            (dep, shield("公司" if zh else "companies", orgs, "7c3aed"),
             f"{orgs} 家公司" if zh else f"{orgs} companies"),
            (dep, shield("最新收录" if zh else "newest entry", latest, "4f46e5"),
             f"最新收录 {latest}" if zh else f"newest entry {latest}"),
            (f"https://github.com/{repo}/stargazers",
             f"https://img.shields.io/github/stars/{repo}?style=flat&amp;logo=github&amp;label=stars&amp;color=db2777", "GitHub stars"),
            ("LICENSE", "https://img.shields.io/badge/license-MIT-f59e0b?style=flat", "MIT license"),
        ]
        links = "\n".join(f'    <a href="{h}"><img src="{s}" alt="{a}"></a>' for h, s, a in items)
        return f"  <p>\n{links}\n  </p>"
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
