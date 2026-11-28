#!/usr/bin/env python3
"""Draw the news-image-20261128 entry: one 1024x1024 image summing up
Saturday 28 November 2026 world news. All artwork is drawn programmatically
with PIL (no downloaded photos or artwork). Run: python3 tools/draw.py
Writes entry.png at the repo root."""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "entry.png")

BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
SERIF_BOLD = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"

NAVY = (13, 25, 44)
NAVY2 = (18, 34, 57)
GOLD = (242, 183, 5)
PAPER = (248, 244, 235)
INK = (19, 32, 60)
MUTED = (88, 98, 112)
WHITE = (255, 255, 255)

STORIES = [
    {
        "tag": "AFGHANISTAN", "color": (150, 34, 28),
        "head": "Blast beside Afghan school kills seven",
        "cap": "Depot explosion in Kunar injures nearly 100",
        "glyph": "blast",
    },
    {
        "tag": "UKRAINE", "color": (43, 94, 167),
        "head": "Russia claims 1,246 drones downed",
        "cap": "Kyiv offers Black Sea ceasefire for food exports",
        "glyph": "drone",
    },
    {
        "tag": "SAUDI ARABIA", "color": (14, 124, 107),
        "head": "Houthi missile intercepted over Riyadh",
        "cap": "Third weapon type fired at the kingdom in 72 hours",
        "glyph": "rocket",
    },
    {
        "tag": "GAZA", "color": (122, 62, 140),
        "head": "Strike kills two MSF staff in Gaza City",
        "cap": "Medical charity's death toll in Gaza reaches 17",
        "glyph": "medic",
    },
    {
        "tag": "AUSTRALIA", "color": (30, 122, 52),
        "head": "Labor loses Victoria after 12 years",
        "cap": "Jess Wilson set to be first elected woman premier",
        "glyph": "ballot",
    },
    {
        "tag": "TAIWAN", "color": (154, 107, 0),
        "head": "Taiwan votes under China's shadow",
        "cap": "33 warplanes, 8 warships circle island on polling day",
        "glyph": "poll",
    },
]


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap returning lines fitting `width` px."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_glyph(d, kind, cx, cy, r, color):
    """White pictogram centred at (cx, cy) inside a coloured circle."""
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color)
    w = WHITE
    if kind == "blast":
        # eight-point starburst
        pts = []
        import math
        for i in range(16):
            ang = math.pi * i / 8
            rr = r - 6 if i % 2 == 0 else (r - 6) * 0.45
            pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
        d.polygon(pts, fill=w)
        d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=color)
    elif kind == "drone":
        d.rectangle([cx - 20, cy - 6, cx + 20, cy + 6], fill=w)
        d.rectangle([cx - 6, cy - 20, cx + 6, cy + 20], fill=w)
        for dx, dy in ((-22, -18), (22, -18), (-22, 18), (22, 18)):
            d.ellipse([cx + dx - 9, cy + dy - 4, cx + dx + 9, cy + dy + 4], fill=w)
        d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=color)
    elif kind == "rocket":
        d.polygon([(cx, cy - 26), (cx + 12, cy - 2), (cx + 12, cy + 12),
                   (cx, cy + 6), (cx - 12, cy + 12), (cx - 12, cy - 2)], fill=w)
        d.polygon([(cx - 12, cy + 10), (cx - 20, cy + 22), (cx - 6, cy + 16)], fill=w)
        d.polygon([(cx + 12, cy + 10), (cx + 20, cy + 22), (cx + 6, cy + 16)], fill=w)
        d.polygon([(cx - 4, cy + 22), (cx + 4, cy + 22), (cx, cy + 30)], fill=GOLD)
    elif kind == "medic":
        d.rectangle([cx - 8, cy - 22, cx + 8, cy + 22], fill=w)
        d.rectangle([cx - 22, cy - 8, cx + 22, cy + 8], fill=w)
    elif kind == "ballot":
        d.rectangle([cx - 22, cy - 6, cx + 22, cy + 22], fill=w)
        d.rectangle([cx - 8, cy - 6, cx + 8, cy - 2], fill=color)
        d.line([(cx - 12, cy + 2), (cx - 3, cy + 12), (cx + 14, cy - 8)],
               fill=GOLD, width=7)
    elif kind == "poll":
        # ballot box with a pencil / vote slip
        d.rectangle([cx - 22, cy - 2, cx + 22, cy + 24], fill=w)
        d.rectangle([cx - 8, cy - 2, cx + 8, cy + 2], fill=color)
        d.polygon([(cx + 4, cy - 26), (cx + 12, cy - 20), (cx - 2, cy - 2),
                   (cx - 8, cy - 8)], fill=GOLD)


def main():
    W, H = 1024, 1024
    img = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.rectangle([0, 0, W, 148], fill=NAVY2)
    f_title = font(SERIF_BOLD, 46)
    f_date = font(BOLD, 58)
    title = "THE WORLD IN ONE DAY"
    tw = d.textlength(title, font=f_title)
    d.text(((W - tw) / 2, 14), title, font=f_title, fill=WHITE)
    date = "SATURDAY · 28 NOVEMBER 2026"
    dw = d.textlength(date, font=f_date)
    d.text(((W - dw) / 2, 66), date, font=f_date, fill=GOLD)
    d.rectangle([24, 146, W - 24, 148], fill=GOLD)

    # ---- story grid: 2 cols x 3 rows ----
    margin, gap = 24, 12
    pw = (W - 2 * margin - gap) // 2
    ph = 248
    top = 164
    f_tag = font(BOLD, 26)
    f_head = font(BOLD, 35)
    f_cap = font(REG, 24)
    for i, s in enumerate(STORIES):
        col, row = i % 2, i // 2
        x0 = margin + col * (pw + gap)
        y0 = top + row * (ph + gap)
        d.rounded_rectangle([x0, y0, x0 + pw, y0 + ph], radius=10, fill=PAPER)
        # tag band
        d.rounded_rectangle([x0, y0, x0 + pw, y0 + 42], radius=10, fill=s["color"])
        d.rectangle([x0, y0 + 21, x0 + pw, y0 + 42], fill=s["color"])
        d.rectangle([x0, y0, x0 + 10, y0 + 42], fill=s["color"])
        d.rectangle([x0 + pw - 10, y0, x0 + pw, y0 + 42], fill=s["color"])
        d.text((x0 + 16, y0 + 7), s["tag"], font=f_tag, fill=WHITE)
        # headline, full panel width
        lines = wrap(d, s["head"], f_head, pw - 32)
        y = y0 + 54
        for ln in lines[:2]:
            d.text((x0 + 16, y), ln, font=f_head, fill=INK)
            y += 42
        # pictogram + caption row
        gy = y0 + ph - 62
        draw_glyph(d, s["glyph"], x0 + 62, gy, 42, s["color"])
        cap_lines = wrap(d, s["cap"], f_cap, pw - 130)
        cy = gy - 24
        for ln in cap_lines[:2]:
            d.text((x0 + 118, cy), ln, font=f_cap, fill=MUTED)
            cy += 30

    # ---- footer ----
    f_foot = font(REG, 22)
    foot = "Six stories that defined Saturday 28 November 2026"
    fw = d.textlength(foot, font=f_foot)
    d.text(((W - fw) / 2, H - 44), foot, font=f_foot, fill=(160, 175, 195))

    img.save(OUT, optimize=True)
    print(f"wrote {OUT} {os.path.getsize(OUT)} bytes")


if __name__ == "__main__":
    main()
