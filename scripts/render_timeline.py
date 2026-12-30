#!/usr/bin/env python3
"""Draw assets/timeline-light.png and assets/timeline-dark.png from data/tech_reports.yaml.

Every deployed system gets its own dot and name, placed by company and month.
Systems that would collide move down a line, so a busy company gets a taller row.

Needs Pillow and the Inter font (https://rsms.me/inter/) installed on the system:
    pip install pyyaml pillow
    python scripts/render_timeline.py
"""
from pathlib import Path

import yaml
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
WIDTH = 880          # CSS pixels, same as the <img width> in the README
SCALE, SUPER = 2, 2  # saved at 2x for sharp screens, drawn at 4x and scaled down
LEFT, RIGHT, TOP, BOTTOM = 146, 78, 28, 28
LANE, PAD, DOT, GAP = 14, 3.5, 4, 8  # line height, row padding, dot radius, space between labels

# Same colors as the website (site/template.html)
THEMES = {
    "light": dict(card="#ffffff", fg="#1f1f1f", muted="#5a5a5a", line="#e2e2e2", dot="#cfe8f3", edge="#5a5a5a"),
    "dark": dict(card="#222326", fg="#e8e8e6", muted="#a5a5a1", line="#333437", dot="#8ec5de", edge="#6e6f73"),
}


def month(date):
    year, mon = str(date).split("-")[:2]
    return int(year) * 12 + int(mon) - 1


def font(name, px):
    try:
        return ImageFont.truetype(name, px * SCALE * SUPER)
    except OSError:
        raise SystemExit(f"{name} not found: install the Inter font from https://rsms.me/inter/")


def layout(systems, label_font):
    """Return the axis range, the x scale and the lanes of each company.

    A lane is a list of (start, end, dot x, label side, name) that do not overlap.
    """
    lo = min(month(e["date"]) for e in systems) // 3 * 3
    hi = -(-(max(month(e["date"]) for e in systems) + 1) // 3) * 3
    x = lambda m: LEFT + (m - lo) / (hi - lo) * (WIDTH - LEFT - RIGHT)
    rows = {}
    for e in sorted(systems, key=lambda e: month(e["date"])):
        lanes = rows.setdefault(e["org"], [])
        cx, width = x(month(e["date"])), label_font.getlength(e["system"]) / (SCALE * SUPER)
        side = "right" if cx + DOT + 4 + width <= WIDTH - 6 else "left"
        start = cx - DOT if side == "right" else cx - DOT - 4 - width
        end = cx + DOT + 4 + width if side == "right" else cx + DOT
        for lane in lanes:
            if all(end + GAP <= a or start >= b + GAP for a, b, *_ in lane):
                break
        else:
            lanes.append(lane := [])
        lane.append((start, end, cx, side, e["system"]))
    return lo, hi, x, rows


def draw(systems, colors):
    label, bold = font("Inter-Regular.otf", 11), font("Inter-SemiBold.otf", 12)
    lo, hi, x, rows = layout(systems, label)
    height = round(TOP + sum(len(lanes) * LANE + 2 * PAD for lanes in rows.values()) + BOTTOM)
    k = SCALE * SUPER
    img = Image.new("RGB", (WIDTH * k, height * k), colors["card"])
    d = ImageDraw.Draw(img)
    line = lambda *p: d.line([v * k for v in p], fill=colors["line"], width=k)
    text = lambda px, py, s, f, c, anchor: d.text((px * k, py * k), s, font=f, fill=c, anchor=anchor,
                                                  stroke_width=2 * k, stroke_fill=colors["card"])
    for m in range(lo, hi + 1, 3):
        line(x(m), TOP - 4, x(m), height - BOTTOM + 4)
        for py in (14, height - 14):
            text(x(m), py, f"{m // 12}-{m % 12 + 1:02d}", label, colors["muted"], "mm")
    y = TOP
    for i, (org, lanes) in enumerate(rows.items()):
        if i:
            line(10, y, WIDTH - 10, y)
        text(12, y + PAD + LANE / 2, org, bold, colors["fg"], "lm")
        for n, lane in enumerate(lanes):
            cy = y + PAD + LANE * (n + 0.5)
            for _, _, cx, side, name in lane:
                off = DOT + 4
                text(cx + off if side == "right" else cx - off, cy, name, label, colors["muted"],
                     "lm" if side == "right" else "rm")
            for _, _, cx, *_ in lane:
                d.ellipse([(cx - DOT) * k, (cy - DOT) * k, (cx + DOT) * k, (cy + DOT) * k],
                          fill=colors["dot"], outline=colors["edge"], width=k)
        y += len(lanes) * LANE + 2 * PAD
    return img.resize((WIDTH * SCALE, height * SCALE), Image.LANCZOS)


def main():
    systems = yaml.safe_load((ROOT / "data" / "tech_reports.yaml").read_text(encoding="utf-8"))
    for theme, colors in THEMES.items():
        path = ROOT / "assets" / f"timeline-{theme}.png"
        img = draw(systems, colors)
        img.quantize(128, method=Image.MEDIANCUT, dither=Image.NONE).save(path, optimize=True)
        print(f"wrote {path.relative_to(ROOT)}: {len(systems)} systems, "
              f"{len({e['org'] for e in systems})} companies, {img.width}x{img.height}")


if __name__ == "__main__":
    main()
