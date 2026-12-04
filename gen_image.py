#!/usr/bin/env python3
"""Generate a 1024x1024 newspaper front page for Friday, 4 December 2026.

All illustration is drawn with Pillow shapes (no external photos / network).
Output: entry.png next to this script. Deterministic.
"""

import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

# --- palette ---
PAPER = (248, 245, 238)
INK = (18, 18, 18)
GREY = (92, 92, 92)
LIGHT_GREY = (205, 200, 188)
RED = (190, 18, 28)
DARK_RED = (140, 10, 20)
BLUE = (18, 52, 110)
GREEN = (18, 122, 62)
ORANGE = (247, 147, 26)
CREAM = (255, 252, 245)
BOX_BG = (255, 255, 255)

SERIF_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_BOLD_FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS_FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, fallback, size):
    try:
        return ImageFont.truetype(path, size)
    except Exception:
        return ImageFont.truetype(fallback, size)


def f_serif_bold(size):
    return font(SERIF_BOLD, SANS_BOLD_FB, size)


def f_serif(size):
    return font(SERIF, SANS_FB, size)


def f_sans_bold(size):
    return font(SANS_BOLD, SANS_BOLD_FB, size)


def f_sans(size):
    return font(SANS, SANS_FB, size)


def text_w(draw, s, fnt):
    return draw.textlength(s, font=fnt)


def draw_centered(draw, cx, y, s, fnt, fill=INK):
    w = text_w(draw, s, fnt)
    draw.text((cx - w / 2, y), s, font=fnt, fill=fill)
    return y + fnt.size


def wrap(draw, s, fnt, max_w):
    words = s.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if text_w(draw, trial, fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, s, fnt, max_w, fill=INK, leading=6):
    for line in wrap(draw, s, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + leading
    return y


# ---------- icons (simple Pillow shapes) ----------

def icon_candle(d, x, y, s=46):
    # flame
    d.ellipse([x + s * 0.36, y, x + s * 0.64, y + s * 0.34], fill=(255, 166, 0))
    d.polygon([(x + s * 0.5, y - 2), (x + s * 0.38, y + s * 0.28),
               (x + s * 0.62, y + s * 0.28)], fill=(255, 166, 0))
    d.ellipse([x + s * 0.44, y + s * 0.12, x + s * 0.56, y + s * 0.30], fill=(255, 220, 90))
    # wick
    d.line([(x + s * 0.5, y + s * 0.28), (x + s * 0.5, y + s * 0.40)], fill=INK, width=2)
    # candle body
    d.rectangle([x + s * 0.30, y + s * 0.40, x + s * 0.70, y + s * 0.92],
                fill=(245, 238, 210), outline=INK, width=2)
    d.rectangle([x + s * 0.18, y + s * 0.92, x + s * 0.82, y + s * 1.0], fill=INK)


def icon_chip(d, x, y, s=46):
    # pins
    for i in range(3):
        px = x + s * (0.22 + i * 0.28)
        d.line([(px, y), (px, y + s * 0.18)], fill=INK, width=3)
        d.line([(px, y + s * 0.82), (px, y + s)], fill=INK, width=3)
        py = y + s * (0.22 + i * 0.28)
        d.line([(x, py), (x + s * 0.18, py)], fill=INK, width=3)
        d.line([(x + s * 0.82, py), (x + s, py)], fill=INK, width=3)
    d.rectangle([x + s * 0.18, y + s * 0.18, x + s * 0.82, y + s * 0.82],
                fill=(30, 60, 110), outline=INK, width=2)
    d.rectangle([x + s * 0.36, y + s * 0.36, x + s * 0.64, y + s * 0.64],
                fill=(120, 180, 230), outline=INK, width=2)


def icon_folder(d, x, y, s=46):
    # document
    d.rectangle([x + s * 0.18, y, x + s * 0.82, y + s * 0.55],
                fill=(255, 255, 255), outline=INK, width=2)
    for i in range(3):
        ly = y + s * (0.14 + i * 0.13)
        d.line([(x + s * 0.28, ly), (x + s * 0.72, ly)], fill=GREY, width=2)
    # folder
    d.polygon([(x, y + s * 0.34), (x + s * 0.42, y + s * 0.34),
               (x + s * 0.52, y + s * 0.48), (x + s, y + s * 0.48),
               (x + s * 0.92, y + s), (x + s * 0.08, y + s)],
              fill=(235, 190, 90), outline=INK, width=2)


def icon_megaphone(d, x, y, s=46):
    d.polygon([(x + s * 0.10, y + s * 0.38), (x + s * 0.78, y + s * 0.10),
               (x + s * 0.78, y + s * 0.72), (x + s * 0.10, y + s * 0.62)],
              fill=RED, outline=INK, width=2)
    d.rectangle([x + s * 0.02, y + s * 0.34, x + s * 0.12, y + s * 0.66],
                fill=INK)
    d.polygon([(x + s * 0.24, y + s * 0.62), (x + s * 0.40, y + s * 0.62),
               (x + s * 0.36, y + s), (x + s * 0.22, y + s)], fill=INK)


def icon_dollar_up(d, x, y, s=46):
    d.ellipse([x, y + s * 0.18, x + s * 0.72, y + s * 0.90],
              fill=(230, 245, 230), outline=GREEN, width=3)
    fnt = f_sans_bold(30)
    d.text((x + s * 0.20, y + s * 0.30), "$", font=fnt, fill=GREEN)
    # up arrow
    d.line([(x + s * 0.55, y + s * 0.78), (x + s * 0.96, y + s * 0.14)],
           fill=GREEN, width=5)
    d.polygon([(x + s * 0.96, y + s * 0.02), (x + s * 0.78, y + s * 0.10),
               (x + s * 0.90, y + s * 0.30)], fill=GREEN)


def icon_btc_coin(d, cx, cy, r=52):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=ORANGE, outline=INK, width=3)
    d.ellipse([cx - r + 7, cy - r + 7, cx + r - 7, cy + r - 7],
              outline=(255, 255, 255), width=2)
    fnt = f_sans_bold(int(r * 1.25))
    w = d.textlength("B", font=fnt)
    d.text((cx - w / 2, cy - r * 0.62), "B", font=fnt, fill=(255, 255, 255))
    # two vertical strokes of the bitcoin symbol
    for dx in (-10, 6):
        d.line([(cx + dx, cy - r * 0.72), (cx + dx, cy + r * 0.72)],
               fill=(255, 255, 255), width=5)


# ---------- main drawing ----------

def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # outer border (double rule, newspaper style)
    d.rectangle([14, 14, W - 14, H - 14], outline=INK, width=3)
    d.rectangle([21, 21, W - 21, H - 21], outline=INK, width=1)

    CX = W // 2
    MX = 36          # left margin
    RX = W - 36      # right margin

    # --- masthead ---
    f_tiny = f_sans_bold(13)
    d.text((MX, 32), "GLOBAL EDITION", font=f_tiny, fill=GREY)
    right = "EST. 2026"
    d.text((RX - text_w(d, right, f_tiny), 32), right, font=f_tiny, fill=GREY)

    draw_centered(d, CX, 46, "THE WORLD TODAY", f_serif_bold(74), INK)

    d.line([(MX, 132), (RX, 132)], fill=INK, width=1)
    draw_centered(d, CX, 140, "FRIDAY, 4 DECEMBER 2026", f_sans_bold(27), INK)
    # thick rule under date
    d.rectangle([MX, 176, RX, 182], fill=INK)

    # --- LEAD STORY ---
    y = 196
    d.text((MX, y), "LEAD STORY  •  MARKETS / TECHNOLOGY", font=f_sans_bold(15), fill=RED)
    src = "REUTERS"
    d.text((RX - text_w(d, src, f_sans_bold(15)), y), src, font=f_sans_bold(15), fill=GREY)
    y += 24

    f_lead = f_serif_bold(54)
    y = draw_wrapped(d, MX, y, "Bitcoin plunges to 2-year low near $52,358",
                     f_lead, RX - MX, INK, leading=2)
    y += 10
    f_lead_body = f_serif(21)
    # Wider measure + airier line spacing: the lead paragraph reads
    # comfortably instead of crowding the headline, and still clears
    # the chart box on its right (36 + 442 = 478 < 486).
    y = draw_wrapped(
        d, MX, y,
        "Bitcoin fell on Friday to its lowest level in two years, extending "
        "Thursday's slide of about 14%. The global crypto market's value "
        "dropped below $2 trillion after Big Tech and NSA encryption "
        "warnings linked to AI.",
        f_lead_body, 442, INK, leading=7)

    # illustration box (right of lead text, below the headline)
    bx0, by0, bx1, by1 = 486, 342, RX, 512
    d.rectangle([bx0, by0, bx1, by1], fill=BOX_BG, outline=INK, width=2)
    # grid
    for i in range(1, 5):
        gy = by0 + i * (by1 - by0) // 5
        d.line([(bx0 + 14, gy), (bx1 - 14, gy)], fill=LIGHT_GREY, width=1)
    # axes labels
    d.text((bx0 + 16, by0 + 8), "BTC / USD", font=f_sans_bold(14), fill=GREY)
    # falling line
    pts = [
        (bx0 + 40, by0 + 36),
        (bx0 + 120, by0 + 46),
        (bx0 + 185, by0 + 62),
        (bx0 + 250, by0 + 72),
        (bx0 + 315, by0 + 98),
        (bx0 + 385, by0 + 122),
        (bx0 + 445, by0 + 140),
    ]
    d.line(pts, fill=RED, width=7, joint="curve")
    for (px, py) in pts:
        d.ellipse([px - 6, py - 6, px + 6, py + 6], fill=RED, outline=(255, 255, 255), width=2)
    # arrow head at end
    ex, ey = pts[-1]
    d.polygon([(ex + 16, ey + 16), (ex - 14, ey + 2), (ex + 2, ey - 14)], fill=RED)
    # labels inside box
    d.text((bx0 + 250, by1 - 40), "-14% Thu", font=f_sans_bold(20), fill=RED)
    price = "$52,358"
    d.text((bx1 - text_w(d, price, f_sans_bold(30)) - 16, by0 + 82),
           price, font=f_sans_bold(30), fill=DARK_RED)
    icon_btc_coin(d, bx0 + 52, by0 + 82, r=38)
    d.text((bx0 + 16, by1 - 24), "Fri: lowest in 2 years", font=f_sans(14), fill=GREY)

    # divider
    dy = 530
    d.rectangle([MX, dy, RX, dy + 3], fill=INK)

    # --- secondary stories grid (2 x 2) ---
    stories = [
        {
            "tag": "EUROPE / WAR",
            "src": "BBC",
            "head": "Kyiv declares day of mourning",
            "body": "After three days of Russian strikes \u2014 the German "
                    "embassy and Kyiv opera house were damaged Wednesday "
                    "(25 killed in Ukraine) and a mall attack Thursday "
                    "killed at least 4. Germany summoned Russia's "
                    "ambassador and is sending more IRIS-T missiles.",
            "icon": icon_candle,
        },
        {
            "tag": "U.S. / TECHNOLOGY",
            "src": "REUTERS",
            "head": "Senators grill Nvidia's Huang",
            "body": "CEO Jensen Huang was pressed by U.S. senators over "
                    "China ties and alleged Chinese spying. Nvidia's "
                    "lawyer was reported to contradict Huang's testimony.",
            "icon": icon_chip,
        },
        {
            "tag": "U.S. / POLITICS",
            "src": "REUTERS",
            "head": "Senate unanimous on Epstein files",
            "body": "The U.S. Senate voted unanimously to release the "
                    "Epstein files.",
            "icon": icon_folder,
        },
        {
            "tag": "MIDDLE EAST",
            "src": "AL JAZEERA / XINHUA",
            "head": "Beirut clashes enter third day",
            "body": "Protests by Hezbollah supporters entered a third day "
                    "on Friday. Hezbollah called a \u201cFriday of Anger\u201d "
                    "after Friday prayers; President Aoun urged unity.",
            "icon": icon_megaphone,
        },
    ]

    col_w = (RX - MX - 28) // 2
    rows_y = [548, 726]
    row_h = 162
    f_tag = f_sans_bold(13)
    f_head = f_serif_bold(27)
    f_body = f_serif(17)

    for idx, st in enumerate(stories):
        col = idx % 2
        row = idx // 2
        x = MX + col * (col_w + 28)
        yy = rows_y[row]
        # tag + source
        d.text((x, yy), st["tag"], font=f_tag, fill=BLUE)
        sw = text_w(d, st["src"], f_tag)
        d.text((x + col_w - sw, yy), st["src"], font=f_tag, fill=GREY)
        yy += 20
        # icon + headline
        st["icon"](d, x, yy + 2, s=46)
        hy = draw_wrapped(d, x + 58, yy, st["head"], f_head, col_w - 58, INK, leading=1)
        # body below headline block
        by = max(hy, yy + 52) + 4
        draw_wrapped(d, x, by, st["body"], f_body, col_w, INK, leading=4)

    # vertical rule between columns
    mid_x = MX + col_w + 14
    d.line([(mid_x, 548), (mid_x, 874)], fill=LIGHT_GREY, width=2)
    # horizontal rule between rows
    d.line([(MX, 716), (RX, 716)], fill=LIGHT_GREY, width=2)

    # --- economy strip ---
    ey = 880
    d.rectangle([MX, ey, RX, ey + 3], fill=INK)
    ey += 10
    icon_dollar_up(d, MX, ey + 4, s=44)
    d.text((MX + 60, ey), "ECONOMY  \u2022  REUTERS", font=f_tag, fill=BLUE)
    d.text((MX + 60, ey + 17), "Dollar hits 21-month high; yen past 160",
           font=f_serif_bold(27), fill=INK)
    d.text((MX + 60, ey + 50),
           "The U.S. dollar reached a 21-month high as the yen broke through 160 per dollar.",
           font=f_serif(17), fill=INK)

    # --- also-today ticker + footer ---
    ticker = "ALSO TODAY:  Australia \u2014 Monash IVF data breach exposes patient records (Reuters)"
    d.rectangle([MX, 958, RX, 959], fill=LIGHT_GREY)
    draw_centered(d, CX, 964, ticker, f_sans_bold(13), INK)
    draw_centered(
        d, CX, 982,
        "Sources: Reuters \u2022 BBC \u2022 Al Jazeera / Xinhua \u2014 Friday, 4 December 2026",
        f_sans(11), GREY)

    img.save(OUT, "PNG", optimize=True)
    print(f"saved {OUT} {img.size[0]}x{img.size[1]} {os.path.getsize(OUT)} bytes")


if __name__ == "__main__":
    main()
