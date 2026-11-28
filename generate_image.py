#!/usr/bin/env python3
"""Draw the 27 November 2026 world-news front page (1024x1024 PNG).

Programmatic drawing only (Pillow): every letter comes from a real font,
so garbled text is impossible. Fully deterministic: same code, same bytes.

Stories (all first reported on Friday 27 November 2026):
  1. Brussels  - EU summit ends with no deal on the EUR45bn Ukraine loan
  2. Mid-East  - US Navy stops a merchant ship at the Iran blockade
  3. Kenya     - starvation-cult leader guilty over 123 deaths
  4. Spain     - snap general election on Sunday 29 November
  5. France    - S&P cuts the outlook to negative
  6. US        - Thanksgiving storms knock out power
  7. Also     - Taiwan local elections; UN lists 16 hunger hotspots
Sources are listed in SOURCES.md and in the image footer.
"""

import math

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONTB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SERIFB = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"

NAVY = (13, 38, 68)
NAVY_DARK = (8, 25, 46)
PAPER = (247, 243, 231)
INK = (22, 22, 22)
GREY = (72, 72, 72)
RED = (176, 32, 32)
GOLD = (214, 162, 24)
EU_BLUE = (0, 51, 153)
TEAL = (13, 110, 102)
STEEL = (70, 90, 115)


def fnt(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, font, max_w):
    """Greedy word wrap; returns lines that fit max_w."""
    out, cur = [], ""
    for word in text.split(" "):
        trial = word if not cur else cur + " " + word
        if d.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                out.append(cur)
            cur = word
    if cur:
        out.append(cur)
    return out


def block(d, x, y, lines, font, fill, leading):
    for line in lines:
        d.text((x, y), line, font=font, fill=fill)
        y += leading
    return y


def star(d, cx, cy, r_out, r_in, fill):
    pts = []
    for i in range(10):
        r = r_out if i % 2 == 0 else r_in
        a = math.pi * i / 5 - math.pi / 2
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d.polygon(pts, fill=fill)


def eu_ring(d, cx, cy, r, star_r):
    """Circle of 12 gold stars on EU blue."""
    for k in range(12):
        a = 2 * math.pi * k / 12 - math.pi / 2
        star(d, cx + r * math.cos(a), cy + r * math.sin(a),
             star_r, star_r * 0.45, GOLD)


def icon_ship(d, x, y, s, bg):
    d.ellipse((x, y, x + s, y + s), fill=bg)
    cx, cy = x + s / 2, y + s / 2
    # hull
    d.polygon([(cx - s * 0.30, cy + s * 0.05), (cx + s * 0.30, cy + s * 0.05),
               (cx + s * 0.22, cy + s * 0.28), (cx - s * 0.22, cy + s * 0.28)],
              fill=(255, 255, 255))
    # containers
    d.rectangle((cx - s * 0.24, cy - s * 0.14, cx - s * 0.06, cy + s * 0.02),
                fill=(255, 170, 40))
    d.rectangle((cx + s * 0.02, cy - s * 0.14, cx + s * 0.20, cy + s * 0.02),
                fill=(90, 180, 220))
    # mast + waves
    d.line((cx + s * 0.26, cy - s * 0.10, cx + s * 0.26, cy + s * 0.05),
           fill=(255, 255, 255), width=4)
    for wy in (0.34, 0.42):
        d.arc((cx - s * 0.30, cy + s * wy, cx + s * 0.30, cy + s * (wy + 0.14)),
              start=0, end=180, fill=(255, 255, 255), width=4)


def icon_gavel(d, x, y, s, bg):
    d.ellipse((x, y, x + s, y + s), fill=bg)
    cx, cy = x + s / 2, y + s / 2
    # gavel head, tilted
    d.rounded_rectangle((cx - s * 0.30, cy - s * 0.24, cx + s * 0.08,
                         cy - s * 0.02), radius=6, fill=(255, 255, 255))
    d.line((cx - s * 0.02, cy - s * 0.06, cx + s * 0.22, cy + s * 0.28),
           fill=(255, 255, 255), width=7)
    # sounding block
    d.rectangle((cx - s * 0.28, cy + s * 0.28, cx + s * 0.30, cy + s * 0.36),
                fill=(255, 255, 255))


def icon_ballot(d, x, y, s, bg):
    d.ellipse((x, y, x + s, y + s), fill=bg)
    cx, cy = x + s / 2, y + s / 2
    # box
    d.rectangle((cx - s * 0.26, cy - s * 0.06, cx + s * 0.26, cy + s * 0.30),
                fill=(255, 255, 255))
    d.rectangle((cx - s * 0.30, cy - s * 0.14, cx + s * 0.30, cy - s * 0.06),
                fill=(230, 230, 230))
    # ballot paper going in
    d.polygon([(cx - s * 0.10, cy - s * 0.34), (cx + s * 0.14, cy - s * 0.34),
               (cx + s * 0.08, cy - s * 0.10), (cx - s * 0.16, cy - s * 0.10)],
              fill=(255, 255, 255))
    # tick on the paper
    d.line((cx - s * 0.08, cy - s * 0.24, cx - s * 0.02, cy - s * 0.18),
           fill=RED, width=4)
    d.line((cx - s * 0.02, cy - s * 0.18, cx + s * 0.10, cy - s * 0.30),
           fill=RED, width=4)


def icon_chart_down(d, x, y, s, bg):
    d.ellipse((x, y, x + s, y + s), fill=bg)
    cx, cy = x + s / 2, y + s / 2
    pts = [(cx - s * 0.28, cy - s * 0.22), (cx - s * 0.08, cy - s * 0.02),
           (cx + s * 0.06, cy - s * 0.12), (cx + s * 0.28, cy + s * 0.22)]
    d.line(pts, fill=(255, 255, 255), width=7, joint="curve")
    # arrow head
    d.polygon([(cx + s * 0.28, cy + s * 0.22), (cx + s * 0.10, cy + s * 0.18),
               (cx + s * 0.26, cy + s * 0.34)], fill=(255, 255, 255))
    # baseline
    d.line((cx - s * 0.30, cy + s * 0.34, cx + s * 0.30, cy + s * 0.34),
           fill=(255, 255, 255), width=4)


def icon_storm(d, x, y, s, bg):
    d.ellipse((x, y, x + s, y + s), fill=bg)
    cx, cy = x + s / 2, y + s / 2
    # cloud
    d.ellipse((cx - s * 0.28, cy - s * 0.22, cx - s * 0.02, cy + s * 0.06),
              fill=(255, 255, 255))
    d.ellipse((cx - s * 0.10, cy - s * 0.30, cx + s * 0.16, cy + s * 0.02),
              fill=(255, 255, 255))
    d.ellipse((cx + s * 0.04, cy - s * 0.18, cx + s * 0.30, cy + s * 0.06),
              fill=(255, 255, 255))
    d.rectangle((cx - s * 0.28, cy - s * 0.02, cx + s * 0.30, cy + s * 0.06),
                fill=(255, 255, 255))
    # lightning
    d.polygon([(cx + s * 0.02, cy + s * 0.06), (cx - s * 0.10, cy + s * 0.30),
               (cx - s * 0.01, cy + s * 0.30), (cx - s * 0.08, cy + s * 0.44),
               (cx + s * 0.10, cy + s * 0.18), (cx + s * 0.01, cy + s * 0.18)],
              fill=(255, 210, 40))


def icon_globe(d, x, y, s, bg):
    d.ellipse((x, y, x + s, y + s), fill=bg)
    cx, cy = x + s / 2, y + s / 2
    r = s * 0.30
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(255, 255, 255),
              width=4)
    d.ellipse((cx - r * 0.45, cy - r, cx + r * 0.45, cy + r),
              outline=(255, 255, 255), width=3)
    d.line((cx - r, cy, cx + r, cy), fill=(255, 255, 255), width=3)
    d.line((cx - r * 0.88, cy - r * 0.5, cx + r * 0.88, cy - r * 0.5),
           fill=(255, 255, 255), width=3)
    d.line((cx - r * 0.88, cy + r * 0.5, cx + r * 0.88, cy + r * 0.5),
           fill=(255, 255, 255), width=3)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W - 1, H - 1), outline=INK, width=4)

    # ---- masthead --------------------------------------------------
    d.rectangle((0, 0, W, 168), fill=NAVY)
    d.rectangle((0, 164, W, 168), fill=GOLD)
    fk = fnt(FONTB, 26)
    kick = "T H E   W O R L D   I N   O N E   D A Y"
    d.text(((W - d.textlength(kick, font=fk)) / 2, 16), kick,
           font=fk, fill=(198, 208, 224))
    fd = fnt(SERIFB, 84)
    date = "27 NOVEMBER 2026"
    d.text(((W - d.textlength(date, font=fd)) / 2, 52), date,
           font=fd, fill=(255, 255, 255))
    fday = fnt(FONTB, 26)
    day = "FRIDAY  \u2022  WORLD NEWS"
    d.text(((W - d.textlength(day, font=fday)) / 2, 132), day,
           font=fday, fill=GOLD)

    # ---- hero: Brussels, EU summit --------------------------------
    hx, hy, hw, hh = 16, 184, 470, 264
    d.rectangle((hx, hy, hx + hw, hy + hh), fill=EU_BLUE)
    eu_ring(d, hx + 235, hy + 132, 96, 13)
    # big euro sign in the middle, split by a crack
    fe = fnt(FONTB, 150)
    euro = "\u20ac"
    ew = d.textlength(euro, font=fe)
    d.text((hx + (hw - ew) / 2, hy + 52), euro, font=fe, fill=(255, 255, 255))
    crack = [(hx + 250, hy + 66), (hx + 236, hy + 100), (hx + 254, hy + 128),
             (hx + 238, hy + 162), (hx + 252, hy + 196)]
    d.line(crack, fill=EU_BLUE, width=7, joint="curve")
    d.rectangle((hx, hy, hx + hw - 1, hy + hh - 1), outline=INK, width=3)
    # BRUSSELS chip
    fchip = fnt(FONTB, 24)
    chip = "BRUSSELS"
    cw = d.textlength(chip, font=fchip) + 28
    d.rectangle((hx + 12, hy + 12, hx + 12 + cw, hy + 48), fill=RED)
    d.text((hx + 26, hy + 17), chip, font=fchip, fill=(255, 255, 255))

    # hero text (right of illustration)
    tx = 506
    fk2 = fnt(FONTB, 24)
    d.text((tx, 190), "EUROPE", font=fk2, fill=RED)
    fh = fnt(FONTB, 40)
    head = wrap(d, "EU summit ends with no deal on Ukraine loan",
                fh, 1024 - tx - 20)
    y = block(d, tx, 218, head, fh, INK, 45)
    fb = fnt(FONT, 24)
    body = wrap(d, "24 of 27 states back a \u20ac45bn loan, but no deal "
                   "on the 2028\u201334 budget. Talks resume in December.",
                fb, 1024 - tx - 20)
    block(d, tx, y + 6, body, fb, GREY, 29)

    # ---- story grid ------------------------------------------------
    stories = [
        ("MIDDLE EAST", "US Navy stops ship at Iran blockade",
         "Ship breaching the blockade disabled; Gulf tensions rise.", icon_ship, STEEL),
        ("KENYA", "Cult leader guilty over 123 deaths",
         "Court convicts him in the Shakahola starvation cult.", icon_gavel, (120, 40, 40)),
        ("SPAIN", "Spain votes Sunday in snap election",
         "Housing, immigration dominate; Vox eyes power.", icon_ballot, RED),
        ("FRANCE", "S&P cuts France outlook to negative",
         "Ratings agency blames the budget and political deadlock.",
         icon_chart_down, (90, 60, 130)),
        ("UNITED STATES", "Thanksgiving storms cut power",
         "Severe storms disrupt power supplies across "
         "the US.", icon_storm, TEAL),
        ("ALSO TODAY", "Taiwan votes; UN lists hunger hotspots",
         "Taiwan holds local elections; the UN names "
         "16 hunger hotspots.", icon_globe, (105, 105, 105)),
    ]
    gx, gy0, cw_cell, ch_cell, gap = 16, 464, 488, 156, 12
    ftag = fnt(FONTB, 20)
    fh2 = fnt(FONTB, 26)
    fsub = fnt(FONT, 20)
    for i, (tag, head, sub, icon, bg) in enumerate(stories):
        cx = gx + (i % 2) * (cw_cell + gap)
        cy = gy0 + (i // 2) * (ch_cell + gap)
        d.rectangle((cx, cy, cx + cw_cell, cy + ch_cell),
                    fill=(255, 255, 255), outline=(190, 185, 170), width=2)
        d.rectangle((cx, cy, cx + 6, cy + ch_cell), fill=RED)
        icon(d, cx + 18, cy + 24, 100, bg)
        tx2 = cx + 134
        d.text((tx2, cy + 12), tag, font=ftag, fill=RED)
        lines = wrap(d, head, fh2, cw_cell - 152)
        y = block(d, tx2, cy + 38, lines[:2], fh2, INK, 29)
        sub_lines = wrap(d, sub, fsub, cw_cell - 152)
        block(d, tx2, y + 4, sub_lines[:2], fsub, GREY, 24)

    # ---- footer ----------------------------------------------------
    d.rectangle((0, 960, W, H), fill=NAVY_DARK)
    ffoot = fnt(FONT, 22)
    foot = ("Sources: Reuters  \u2022  AP  \u2022  BBC  \u2022  FT  \u2022  Al Jazeera  \u2022  UN"
            "   \u2014   Drawn summary")
    d.text((20, 982), foot, font=ffoot, fill=(210, 215, 225))

    img.save(OUT, format="PNG")
    print("wrote", OUT)


if __name__ == "__main__":
    main()
