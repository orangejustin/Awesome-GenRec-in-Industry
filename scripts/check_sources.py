#!/usr/bin/env python3
"""Validate data/*.yaml and, with --online, check that links still resolve.

Exit code 1 means a required field is missing, a value is malformed or
(with --online) a link is dead. Set GITHUB_TOKEN to refresh stars in data/code.yaml
with --refresh-stars.
"""
import json
import os
import re
import sys
import urllib.request
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
SCENARIOS = {"rec", "search", "ads"}
STAGES = {"tokenization", "retrieval", "pre-ranking", "ranking", "re-ranking",
          "one-model", "training-serving", "search", "ads"}
REQUIRED = {
    "tech_reports": ["system", "title", "url", "org", "date", "stage", "online"],
    "papers": ["title", "url", "date", "stage"],
    "articles": ["title", "url", "date", "source", "lang"],
    "datasets": ["name", "url", "domain", "good_for"],
    "code": ["repo", "implements"],
}
DATE = re.compile(r"^\d{4}-\d{2}(-\d{2})?$")


def load(name):
    return yaml.safe_load((ROOT / "data" / f"{name}.yaml").read_text(encoding="utf-8")) or []


def validate():
    errors = []
    for name, fields in REQUIRED.items():
        seen = set()
        for i, e in enumerate(load(name)):
            where = f"data/{name}.yaml #{i + 1}"
            for f in fields:
                if not e.get(f):
                    errors.append(f"{where}: missing {f}")
            if "date" in e and not DATE.match(str(e["date"])):
                errors.append(f"{where}: date must be YYYY-MM")
            if "stage" in e and e["stage"] not in STAGES:
                errors.append(f"{where}: unknown stage {e['stage']!r}")
            if name == "tech_reports" and e.get("scenario") not in SCENARIOS:
                errors.append(f"{where}: scenario must be one of {sorted(SCENARIOS)}")
            key = e.get("url") or e.get("repo")
            if key in seen:
                errors.append(f"{where}: duplicate {key}")
            seen.add(key)
    return errors


def urls():
    for name in REQUIRED:
        for e in load(name):
            if e.get("url"):
                yield e["url"]
            if e.get("repo"):
                yield f"https://github.com/{e['repo']}"
            if e.get("code"):
                yield e["code"]


def alive(url):
    req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "awesome-list-link-check"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.status < 400
    except Exception:
        try:
            with urllib.request.urlopen(url.replace(" ", "%20"), timeout=20) as r:
                return r.status < 400
        except Exception:
            return False


def refresh_stars():
    token = os.environ.get("GITHUB_TOKEN")
    path = ROOT / "data" / "code.yaml"
    text = path.read_text(encoding="utf-8")
    for e in load("code"):
        req = urllib.request.Request(f"https://api.github.com/repos/{e['repo']}")
        if token:
            req.add_header("Authorization", f"Bearer {token}")
        try:
            with urllib.request.urlopen(req, timeout=20) as r:
                info = json.load(r)
        except Exception as exc:
            print(f"skip {e['repo']}: {exc}")
            continue
        block = re.compile(rf"(- repo: {re.escape(e['repo'])}\n(?:  .*\n)*?  stars: )\d+(\n  pushed: )[\d-]+")
        text = block.sub(rf"\g<1>{info['stargazers_count']}\g<2>{info['pushed_at'][:10]}", text)
    path.write_text(text, encoding="utf-8")


def main():
    errors = validate()
    if "--online" in sys.argv:
        errors += [f"dead link: {u}" for u in sorted(set(urls())) if not alive(u)]
    if "--refresh-stars" in sys.argv:
        refresh_stars()
    for e in errors:
        print(e)
    print(f"{len(errors)} problem(s)")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
