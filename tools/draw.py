#!/usr/bin/env python3
"""Draw entry.png: a newspaper front page summing up world news of Friday 27 November 2026.

Reads nothing but its own story list below; writes entry.png (1024x1024, under 1 MiB).
Run:  python3 tools/draw.py
"""

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (246, 241, 231)
INK = (22, 22, 22)
MUTED = (74, 74, 74)
NAVY = (20, 33, 61)
GOLD = (252, 163, 17)
WHITE = (255, 255, 255)
CARD = (255, 255, 255)
CARD_EDGE = (218, 211, 196)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


# --- the day's news, each verified against Reuters / BBC / France 24 /
# --- Anadolu Agency / The Guardian / 10 Things News, 27 November 2026.
STORIES = [
    {
        "kicker": "DIPLOMACY",
        "color": (30, 80, 160),
        "icon": "flags",
        "headline": "Trump presses Putin on Europe",
        "summary": "Trump says he asked Putin in China to pull back \u201call military aggression\u201d against Europe.",
    },
    {
        "kicker": "CYBERATTACK",
        "color": (0, 128, 128),
        "icon": "cloud",
        "headline": "US Air Force cloud hacked",
        "summary": "Hackers breach the Air Force\u2019s flagship Cloud One platform, Reuters reports.",
    },
    {
        "kicker": "MIDDLE EAST",
        "color": (178, 34, 34),
        "icon": "drone",
        "headline": "Two Italians killed in Kuwait",
        "summary": "A drone attack in Kuwait kills two Italian technicians as tensions with Iran rise.",
    },
    {
        "kicker": "ECONOMY",
        "color": (184, 134, 11),
        "icon": "chart",
        "headline": "France slips into recession",
        "summary": "France\u2019s economy shrank 0.2% in the third quarter, INSEE data shows.",
    },
    {
        "kicker": "RETAIL",
        "color": (46, 125, 50),
        "icon": "bag",
        "headline": "Black Friday hits the malls",
        "summary": "Shoppers ditch their screens and hit the malls as Black Friday deals begin.",
    },
    {
        "kicker": "MIGRATION",
        "color": (106, 76, 147),
        "icon": "boat",
        "headline": "Eight dead off Canary Islands",
        "summary": "At least eight migrants die as a boat carrying about 100 is rescued off Spain.",
    },
]

ALSO = "ALSO ON 27 NOVEMBER:  De Cos picked to lead the ECB  \u00b7  Ebola cases in Congo pass 12,000  \u00b7  North Korea said to halt missile aid to Russia"
FOOTER = "Sources: Reuters \u00b7 BBC \u00b7 France 24 \u00b7 Anadolu Agency \u00b7 The Guardian \u00b7 10 Things News"
FOOTER2 = "Every event above happened, or was first reported, on 27 November 2026."


def draw_icon(d, kind, cx, cy, color):
    """A small white pictogram centred at (cx, cy)."""
    if kind == "flags":
        d.line([(cx - 14, cy - 16), (cx - 14, cy + 16)], fill=WHITE, width=3)
        d.line([(cx + 12, cy - 16), (cx + 12, cy + 16)], fill=WHITE, width=3)
        d.polygon([(cx - 14, cy - 16), (cx + 2, cy - 11), (cx - 14, cy - 6)], fill=WHITE)
        d.polygon([(cx + 12, cy - 16), (cx + 26, cy - 11), (cx + 12, cy - 6)], fill=WHITE)
    elif kind == "cloud":
        d.ellipse([cx - 20, cy - 6, cx - 2, cy + 10], fill=WHITE)
        d.ellipse([cx - 8, cy - 14, cx + 12, cy + 10], fill=WHITE)
        d.ellipse([cx + 6, cy - 4, cx + 22, cy + 10], fill=WHITE)
        d.polygon([(cx + 2, cy + 4), (cx - 4, cy + 18), (cx + 2, cy + 18),
                   (cx - 2, cy + 28), (cx + 10, cy + 10), (cx + 4, cy + 10)], fill=GOLD)
    elif kind == "drone":
        d.ellipse([cx - 8, cy - 5, cx + 8, cy + 5], fill=WHITE)
        for dx, dy in ((-16, -12), (16, -12), (-16, 12), (16, 12)):
            d.line([(cx, cy), (cx + dx, cy + dy)], fill=WHITE, width=2)
            d.ellipse([cx + dx - 6, cy + dy - 2, cx + dx + 6, cy + dy + 2], fill=WHITE)
    elif kind == "chart":
        d.line([(cx - 20, cy + 14), (cx + 20, cy + 14)], fill=WHITE, width=2)
        d.line([(cx - 20, cy + 14), (cx - 20, cy - 18)], fill=WHITE, width=2)
        d.line([(cx - 16, cy - 10), (cx - 4, cy + 0), (cx + 6, cy - 6), (cx + 18, cy + 10)],
               fill=WHITE, width=3)
        d.polygon([(cx + 18, cy + 10), (cx + 8, cy + 8), (cx + 14, cy + 18)], fill=WHITE)
    elif kind == "bag":
        d.rounded_rectangle([cx - 14, cy - 6, cx + 14, cy + 18], radius=4, fill=WHITE)
        d.arc([cx - 8, cy - 16, cx + 8, cy + 2], start=180, end=360, fill=WHITE, width=3)
    elif kind == "boat":
        d.polygon([(cx - 20, cy + 2), (cx + 20, cy + 2), (cx + 12, cy + 14), (cx - 12, cy + 14)],
                  fill=WHITE)
        d.line([(cx, cy + 2), (cx, cy - 16)], fill=WHITE, width=3)
        d.polygon([(cx, cy - 16), (cx + 14, cy - 4), (cx, cy - 4)], fill=WHITE)
        d.arc([cx - 22, cy + 16, cx - 6, cy + 26], start=0, end=180, fill=WHITE, width=2)
        d.arc([cx + 4, cy + 16, cx + 20, cy + 26], start=0, end=180, fill=WHITE, width=2)


def draw_panel(d, x, y, w, h, story):
    d.rounded_rectangle([x, y, x + w, y + h], radius=10, fill=CARD, outline=CARD_EDGE, width=1)
    d.rounded_rectangle([x, y, x + w, y + 7], radius=3, fill=story["color"])
    d.rectangle([x, y + 4, x + w, y + 7], fill=story["color"])
    cx, cy = x + 48, y + 52
    d.ellipse([cx - 30, cy - 30, cx + 30, cy + 30], fill=story["color"])
    draw_icon(d, story["icon"], cx, cy, story["color"])
    d.text((x + 92, y + 30), story["kicker"], font=SANS_B(19), fill=story["color"])
    head_lines = wrap(d, story["headline"], SANS_B(27), w - 48)[:2]
    hy = y + 92
    for line in head_lines:
        d.text((x + 24, hy), line, font=SANS_B(27), fill=INK)
        hy += 33
    sum_lines = wrap(d, story["summary"], SANS(19), w - 48)[:3]
    sy = y + 158
    for line in sum_lines:
        d.text((x + 24, sy), line, font=SANS(19), fill=MUTED)
        sy += 25


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Masthead
    d.rectangle([0, 0, W, 150], fill=NAVY)
    title = "THE WORLD IN ONE DAY"
    tf = SERIF_B(58)
    d.text(((W - d.textlength(title, font=tf)) / 2, 24), title, font=tf, fill=WHITE)
    date = "FRIDAY \u00b7 27 NOVEMBER 2026"
    df = SANS_B(30)
    d.text(((W - d.textlength(date, font=df)) / 2, 96), date, font=df, fill=GOLD)
    d.rectangle([0, 150, W, 156], fill=GOLD)

    # Story grid: 2 columns x 3 rows
    margin, gap_x, gap_y = 24, 20, 16
    pw = (W - 2 * margin - gap_x) // 2
    ph = 228
    top = 172
    for i, story in enumerate(STORIES):
        col, row = i % 2, i // 2
        x = margin + col * (pw + gap_x)
        y = top + row * (ph + gap_y)
        draw_panel(d, x, y, pw, ph, story)

    # Also strip
    ay = top + 3 * ph + 2 * gap_y + 14
    d.rounded_rectangle([margin, ay, W - margin, ay + 58], radius=8, fill=NAVY)
    af = SANS_B(19)
    lines = wrap(d, ALSO, af, W - 2 * margin - 32)
    ly = ay + 8
    for line in lines:
        d.text((margin + 16, ly), line, font=af, fill=WHITE)
        ly += 24

    # Footer: sources
    ff = SANS(16)
    fy = ay + 58 + 14
    d.text(((W - d.textlength(FOOTER, font=ff)) / 2, fy), FOOTER, font=ff, fill=MUTED)
    d.text(((W - d.textlength(FOOTER2, font=ff)) / 2, fy + 22), FOOTER2, font=ff, fill=MUTED)

    img.save("entry.png", format="PNG", optimize=True)
    print("saved entry.png")


if __name__ == "__main__":
    main()
