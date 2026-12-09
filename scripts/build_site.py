#!/usr/bin/env python3
"""Build the static site in _site/ from data/*.yaml and site/template.html.

The site is one HTML file with the data inlined as JSON, so it needs no server,
no framework and no network calls. Run `python scripts/build_site.py` and open
_site/index.html.
"""
import datetime as dt
import json
import shutil
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "_site"


def load(name):
    return yaml.safe_load((ROOT / "data" / f"{name}.yaml").read_text(encoding="utf-8")) or []


def entries():
    out = []
    for e in load("tech_reports"):
        out.append({"type": "report", "title": e["system"], "full": e["title"], "url": e["url"],
                    "org": e["org"], "date": str(e["date"]), "stage": e["stage"],
                    "scenario": e.get("scenario", "rec"), "online": e.get("online", ""),
                    "gain": e.get("gain", ""), "code": e.get("code")})
    for e in load("papers"):
        out.append({"type": "paper", "title": e["title"], "url": e["url"], "org": e.get("org", ""),
                    "date": str(e["date"]), "stage": e["stage"], "venue": e.get("venue", ""),
                    "note": e.get("note", ""), "limit": e.get("limit", "")})
    for e in load("articles"):
        out.append({"type": "article", "title": e["title"], "url": e["url"], "org": e.get("source", ""),
                    "date": str(e["date"]), "stage": e.get("stage", ""), "lang": e.get("lang", ""),
                    "note": e.get("note", "")})
    for e in load("datasets"):
        out.append({"type": "dataset", "title": e["name"], "url": e["url"], "org": e["domain"],
                    "note": e["good_for"]})
    for e in load("code"):
        out.append({"type": "code", "title": e["repo"], "url": f"https://github.com/{e['repo']}",
                    "note": e["implements"], "official": bool(e.get("official")),
                    "stars": e.get("stars"), "pushed": str(e.get("pushed", ""))})
    return out


def main():
    data = {"entries": entries(), "built": dt.date.today().isoformat()}
    html = (ROOT / "site" / "template.html").read_text(encoding="utf-8")
    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    html = html.replace("/*__DATA__*/null", payload)
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    (OUT / "index.html").write_text(html, encoding="utf-8")
    (OUT / "data.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    (OUT / ".nojekyll").write_text("")
    for asset in ("logo.svg", "logo-dark.svg", "social-preview.png"):
        shutil.copy(ROOT / "assets" / asset, OUT / asset)
    print(f"built _site/ with {len(data['entries'])} entries")


if __name__ == "__main__":
    main()
