#!/usr/bin/env python3
"""Render the news-image-20261128 entry image (1024x1024 PNG) with Pillow.

Every pixel is drawn by this script: a masthead naming the day, then six
story cards, each with a colour tag, a headline, a hand-drawn pictogram and
a one-line caption from the day's reporting. No photos, no downloads.

Usage: python3 tools/draw.py   (writes entry.png at the repository root)
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
TARGET = os.path.join(REPO, "entry.png")

F_BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
F_REG = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
F_SERIF = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"

PALETTE = {
    "navy": (13, 25, 44),
    "navy_hi": (18, 34, 57),
    "gold": (242, 183, 5),
    "paper": (248, 244, 235),
    "ink": (19, 32, 60),
    "grey": (88, 98, 112),
    "white": (255, 255, 255),
    "foot": (160, 175, 195),
}

# place, colour, headline, caption, pictogram
CARDS = [
    ("AFGHANISTAN", (150, 34, 28),
     "Blast beside Afghan school kills seven",
     "Depot explosion in Kunar injures nearly 100", "burst"),
    ("UKRAINE", (43, 94, 167),
     "Russia claims 1,246 drones downed",
     "Kyiv offers Black Sea ceasefire for food exports", "quad"),
    ("SAUDI ARABIA", (14, 124, 107),
     "Houthi missile intercepted over Riyadh",
     "Third weapon type fired at the kingdom in 72 hours", "missile"),
    ("GAZA", (122, 62, 140),
     "Strike kills two MSF staff in Gaza City",
     "Medical charity's death toll in Gaza reaches 17", "cross"),
    ("AUSTRALIA", (30, 122, 52),
     "Labor loses Victoria after 12 years",
     "Jess Wilson set to be first elected woman premier", "check"),
    ("TAIWAN", (154, 107, 0),
     "Taiwan votes under China's shadow",
     "33 warplanes, 8 warships circle island on polling day", "pencil"),
]


def load(path, px):
    return ImageFont.truetype(path, px)


def fit_text(draw, words, fnt, max_w):
    """Split `words` into lines no wider than `max_w` pixels."""
    out, line = [], ""
    for word in words.split(" "):
        cand = f"{line} {word}".strip()
        if draw.textlength(cand, font=fnt) <= max_w:
            line = cand
        else:
            if line:
                out.append(line)
            line = word
    if line:
        out.append(line)
    return out


def pictogram(draw, shape, cx, cy, rad, hue):
    """A white pictogram on a coloured disc centred at (cx, cy)."""
    draw.ellipse((cx - rad, cy - rad, cx + rad, cy + rad), fill=hue)
    w = PALETTE["white"]
    g = PALETTE["gold"]
    if shape == "burst":
        tips = []
        for k in range(24):
            ang = math.pi * k / 12
            rr = rad - 8 if k % 2 == 0 else (rad - 8) * 0.42
            tips.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
        draw.polygon(tips, fill=w)
        draw.ellipse((cx - 10, cy - 10, cx + 10, cy + 10), fill=hue)
    elif shape == "quad":
        draw.line((cx - 24, cy - 16, cx + 24, cy + 16), fill=w, width=7)
        draw.line((cx - 24, cy + 16, cx + 24, cy - 16), fill=w, width=7)
        for dx, dy in ((-26, -18), (26, -18), (-26, 18), (26, 18)):
            draw.ellipse((cx + dx - 10, cy + dy - 5, cx + dx + 10, cy + dy + 5), fill=w)
        draw.ellipse((cx - 8, cy - 8, cx + 8, cy + 8), fill=hue)
    elif shape == "missile":
        draw.polygon([(cx, cy - 28), (cx + 13, cy - 4), (cx + 13, cy + 10),
                      (cx, cy + 4), (cx - 13, cy + 10), (cx - 13, cy - 4)], fill=w)
        draw.polygon([(cx - 13, cy + 8), (cx - 22, cy + 22), (cx - 5, cy + 15)], fill=w)
        draw.polygon([(cx + 13, cy + 8), (cx + 22, cy + 22), (cx + 5, cy + 15)], fill=w)
        draw.polygon([(cx - 5, cy + 20), (cx + 5, cy + 20), (cx, cy + 30)], fill=g)
    elif shape == "cross":
        draw.rectangle((cx - 9, cy - 24, cx + 9, cy + 24), fill=w)
        draw.rectangle((cx - 24, cy - 9, cx + 24, cy + 9), fill=w)
    elif shape == "check":
        draw.rectangle((cx - 24, cy - 8, cx + 24, cy + 22), fill=w)
        draw.rectangle((cx - 9, cy - 8, cx + 9, cy - 3), fill=hue)
        draw.line([(cx - 13, cy + 1), (cx - 3, cy + 12), (cx + 15, cy - 9)], fill=g, width=7)
    elif shape == "pencil":
        draw.rectangle((cx - 24, cy - 4, cx + 24, cy + 24), fill=w)
        draw.rectangle((cx - 9, cy - 4, cx + 9, cy + 1), fill=hue)
        draw.polygon([(cx + 3, cy - 28), (cx + 12, cy - 21), (cx - 3, cy - 3),
                      (cx - 9, cy - 9)], fill=g)


def story_card(draw, card, x0, y0, pw, ph):
    """Draw one story card with its tag band, headline and caption."""
    place, hue, title, sub, shape = card
    draw.rounded_rectangle((x0, y0, x0 + pw, y0 + ph), radius=10,
                           fill=PALETTE["paper"])
    draw.rounded_rectangle((x0, y0, x0 + pw, y0 + 44), radius=10, fill=hue)
    draw.rectangle((x0, y0 + 22, x0 + pw, y0 + 44), fill=hue)
    draw.rectangle((x0, y0, x0 + 10, y0 + 44), fill=hue)
    draw.rectangle((x0 + pw - 10, y0, x0 + pw, y0 + 44), fill=hue)
    f_tag = load(F_BOLD, 26)
    draw.text((x0 + 16, y0 + 8), place, font=f_tag, fill=PALETTE["white"])
    f_head = load(F_BOLD, 35)
    f_cap = load(F_REG, 24)
    y = y0 + 56
    for ln in fit_text(draw, title, f_head, pw - 32)[:2]:
        draw.text((x0 + 16, y), ln, font=f_head, fill=PALETTE["ink"])
        y += 42
    gy = y0 + ph - 60
    pictogram(draw, shape, x0 + 62, gy, 42, hue)
    cy = gy - 24
    for ln in fit_text(draw, sub, f_cap, pw - 132)[:2]:
        draw.text((x0 + 118, cy), ln, font=f_cap, fill=PALETTE["grey"])
        cy += 30


def render():
    W = H = 1024
    canvas = Image.new("RGB", (W, H), PALETTE["navy"])
    draw = ImageDraw.Draw(canvas)

    # Masthead: title over the date, split by a gold rule.
    draw.rectangle((0, 0, W, 150), fill=PALETTE["navy_hi"])
    f_title = load(F_SERIF, 46)
    f_date = load(F_BOLD, 58)
    heading = "THE WORLD IN ONE DAY"
    tw = draw.textlength(heading, font=f_title)
    draw.text(((W - tw) / 2, 16), heading, font=f_title, fill=PALETTE["white"])
    day = "SATURDAY · 28 NOVEMBER 2026"
    dw = draw.textlength(day, font=f_date)
    draw.text(((W - dw) / 2, 68), day, font=f_date, fill=PALETTE["gold"])
    draw.rectangle((24, 148, W - 24, 150), fill=PALETTE["gold"])

    # Six cards in a 2 x 3 grid.
    m, gap = 20, 16
    pw = (W - 2 * m - gap) // 2
    ph = 246
    top = 166
    for idx, card in enumerate(CARDS):
        col, row = idx % 2, idx // 2
        story_card(draw, card, m + col * (pw + gap), top + row * (ph + gap),
                   pw, ph)

    # Footer line.
    f_foot = load(F_REG, 22)
    foot = "Six stories that defined Saturday 28 November 2026"
    fw = draw.textlength(foot, font=f_foot)
    draw.text(((W - fw) / 2, H - 42), foot, font=f_foot, fill=PALETTE["foot"])

    canvas.save(TARGET, optimize=True)
    print(f"wrote {TARGET} {os.path.getsize(TARGET)} bytes")


if __name__ == "__main__":
    render()
