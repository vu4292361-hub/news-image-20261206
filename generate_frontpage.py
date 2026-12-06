#!/usr/bin/env python3
"""Generate the 6 December 2026 world-news front page (1024x1024 PNG).

Fresh generator written 2026-12-06 for the make.fun bounty
"Sum up 6 December's world news in one image".
Design: a newspaper front page - masthead, dateline, one headline story
with a code-drawn dawn scene, and a 2x3 grid of the other six stories,
each with a small code-drawn icon. No network, no randomness, no
timestamps: running it twice produces byte-identical output.

Requires Pillow (only for this generator; the submitted main.py is
stdlib-only and just copies the PNG this script produces).
"""

import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

PAPER = (247, 243, 232)
INK = (24, 24, 22)
RED = (158, 27, 27)
RULE = (120, 110, 92)
MUTED = (96, 90, 78)
SKY_TOP = (38, 52, 84)
SKY_MID = (196, 110, 62)
SKY_LOW = (238, 178, 110)
SUN = (250, 214, 130)


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, lines, x, y, fnt, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def dawn_scene(draw, x0, y0, x1, y1):
    """Code-drawn dawn over a military base: gradient sky, sun, flag,
    water tower and building silhouettes. Symbolic, no graphic detail."""
    # vertical gradient sky
    steps = y1 - y0
    for i in range(steps):
        t = i / max(steps - 1, 1)
        if t < 0.55:
            u = t / 0.55
            c = tuple(int(SKY_TOP[k] + (SKY_MID[k] - SKY_TOP[k]) * u) for k in range(3))
        else:
            u = (t - 0.55) / 0.45
            c = tuple(int(SKY_MID[k] + (SKY_LOW[k] - SKY_MID[k]) * u) for k in range(3))
        draw.line([(x0, y0 + i), (x1, y0 + i)], fill=c)
    # sun low on the horizon
    cx, cy, r = x0 + (x1 - x0) * 0.68, y0 + (y1 - y0) * 0.62, 34
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=SUN)
    draw.ellipse([cx - r - 8, cy - r - 8, cx + r + 8, cy + r + 8], outline=(250, 214, 130, 90))
    # horizon ground
    gy = y0 + (y1 - y0) * 0.74
    draw.rectangle([x0, gy, x1, y1], fill=(30, 30, 34))
    # building silhouettes
    sil = (18, 18, 22)
    draw.rectangle([x0 + 18, gy - 52, x0 + 96, gy], fill=sil)
    draw.rectangle([x0 + 108, gy - 34, x0 + 168, gy], fill=sil)
    draw.rectangle([x0 + 176, gy - 66, x0 + 226, gy], fill=sil)
    # water tower
    tx = x0 + (x1 - x0) * 0.86
    draw.line([(tx, gy - 96), (tx - 16, gy)], fill=sil, width=4)
    draw.line([(tx, gy - 96), (tx + 16, gy)], fill=sil, width=4)
    draw.ellipse([tx - 26, gy - 118, tx + 26, gy - 88], fill=sil)
    draw.rectangle([tx - 26, gy - 104, tx + 26, gy - 88], fill=sil)
    # flag pole + US flag (stylised: stripes + canton)
    fx = x0 + 34
    draw.line([(fx, gy - 128), (fx, gy)], fill=(220, 220, 210), width=4)
    fw, fh = 74, 44
    fy = gy - 128
    for s in range(7):
        col = (178, 34, 34) if s % 2 == 0 else (240, 240, 235)
        draw.rectangle([fx + 4, fy + s * 6, fx + 4 + fw, fy + s * 6 + 6], fill=col)
    draw.rectangle([fx + 4, fy, fx + 4 + 30, fy + 24], fill=(32, 48, 92))
    for r_i in range(3):
        for c_i in range(4):
            draw.ellipse([fx + 8 + c_i * 7, fy + 4 + r_i * 7,
                          fx + 11 + c_i * 7, fy + 7 + r_i * 7], fill=(240, 240, 235))
    # thin frame
    draw.rectangle([x0, y0, x1, y1], outline=INK, width=3)


def icon_flame(d, x, y, s, col):
    d.polygon([(x + s * 0.5, y), (x + s * 0.85, y + s * 0.45), (x + s * 0.95, y + s * 0.75),
               (x + s * 0.6, y + s), (x + s * 0.25, y + s * 0.8), (x + s * 0.1, y + s * 0.5)],
              fill=col)
    d.ellipse([x + s * 0.35, y + s * 0.55, x + s * 0.65, y + s * 0.85], fill=(250, 214, 130))


def icon_pick(d, x, y, s, col):
    d.arc([x + s * 0.05, y + s * 0.02, x + s * 0.95, y + s * 0.7], start=180, end=360, fill=col, width=7)
    d.line([(x + s * 0.5, y + s * 0.36), (x + s * 0.22, y + s * 0.92)], fill=col, width=7)
    d.polygon([(x + s * 0.08, y + s * 0.72), (x + s * 0.42, y + s * 0.72),
               (x + s * 0.42, y + s), (x + s * 0.08, y + s)], fill=col)


def icon_podium(d, x, y, s, col):
    d.rectangle([x + s * 0.35, y + s * 0.45, x + s * 0.65, y + s * 0.95], fill=col)
    d.rectangle([x + s * 0.2, y + s * 0.35, x + s * 0.8, y + s * 0.5], fill=col)
    d.ellipse([x + s * 0.38, y + s * 0.05, x + s * 0.62, y + s * 0.3], fill=col)


def icon_jet(d, x, y, s, col):
    d.polygon([(x + s * 0.05, y + s * 0.55), (x + s * 0.55, y + s * 0.4),
               (x + s * 0.95, y + s * 0.45), (x + s * 0.55, y + s * 0.6)],
              fill=col)
    d.polygon([(x + s * 0.35, y + s * 0.42), (x + s * 0.5, y + s * 0.2),
               (x + s * 0.58, y + s * 0.42)], fill=col)
    d.polygon([(x + s * 0.35, y + s * 0.58), (x + s * 0.45, y + s * 0.8),
               (x + s * 0.55, y + s * 0.58)], fill=col)


def icon_pin(d, x, y, s, col):
    d.ellipse([x + s * 0.2, y + s * 0.05, x + s * 0.8, y + s * 0.65], fill=col)
    d.ellipse([x + s * 0.38, y + s * 0.2, x + s * 0.62, y + s * 0.45], fill=PAPER)
    d.polygon([(x + s * 0.32, y + s * 0.55), (x + s * 0.68, y + s * 0.55),
               (x + s * 0.5, y + s * 0.95)], fill=col)


def icon_ball(d, x, y, s, col):
    d.ellipse([x, y, x + s, y + s], outline=col, width=5)
    d.polygon([(x + s * 0.4, y + s * 0.35), (x + s * 0.6, y + s * 0.35),
               (x + s * 0.68, y + s * 0.55), (x + s * 0.5, y + s * 0.68),
               (x + s * 0.32, y + s * 0.55)], fill=col)
    for a, b in [((0.5, 0.0), (0.5, 0.35)), ((0.15, 0.25), (0.4, 0.35)),
                 ((0.85, 0.25), (0.6, 0.35)), ((0.32, 0.55), (0.1, 0.75)),
                 ((0.68, 0.55), (0.9, 0.75))]:
        d.line([(x + s * a[0], y + s * a[1]), (x + s * b[0], y + s * b[1])],
               fill=col, width=3)


ICONS = {
    "flame": icon_flame, "pick": icon_pick, "podium": icon_podium,
    "jet": icon_jet, "pin": icon_pin, "ball": icon_ball,
}

STORIES = [
    ("DISASTER — CHINA", "TUNNEL FIRE KILLS 26 IN CHINA",
     "A truck fire in Fujian's Jikeng Tunnel trapped a bus behind it. "
     "22 died at the scene, 4 more in hospital.", "flame"),
    ("ATTACK — PAKISTAN", "EIGHT KILLED IN PAKISTAN MINE ATTACK",
     "Militants stormed Barrick's Reko Diq copper-gold camp. An Australian "
     "and two South Africans are among the dead.", "pick"),
    ("POLITICS — USA", "TRUMP NAMES WALTZ PRESS SECRETARY",
     "UN ambassador Mike Waltz takes the White House podium from "
     "1 January 2027.", "podium"),
    ("MILITARY — GULF", "F-16 DOWN NEAR HORMUZ; PILOT RESCUED",
     "The jet went down off Oman and a drone boat pulled the pilot from "
     "the sea. The cause is under investigation.", "jet"),
    ("WAR — UKRAINE", "MI6: 600,000 RUSSIANS KILLED IN UKRAINE",
     "Spy chief Blaise Metreweli puts total Russian casualties above "
     "1.6 million, speaking at the Doha Forum.", "pin"),
    ("SPORT — FOOTBALL", "GHANA, S. AFRICA NEAR WOMEN'S WORLD CUP",
     "Both won their playoff groups in Morocco to move a step closer "
     "to the 2027 finals.", "ball"),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 36  # margin

    # ---- masthead ----
    title_f = font(SERIF, 62)
    title = "THE WORLD IN ONE PAGE"
    tw = d.textlength(title, font=title_f)
    d.text(((W - tw) / 2, 26), title, font=title_f, fill=INK)
    d.line([(mx, 104), (W - mx, 104)], fill=INK, width=3)
    d.line([(mx, 110), (W - mx, 110)], fill=INK, width=1)

    # ---- dateline bar ----
    dl_f = font(SANS_B, 19)
    d.text((mx, 122), "SUNDAY, 6 DECEMBER 2026", font=dl_f, fill=RED)
    right = "SEVEN STORIES  •  ONE IMAGE"
    d.text((W - mx - d.textlength(right, font=dl_f), 122), right, font=dl_f, fill=INK)
    d.line([(mx, 152), (W - mx, 152)], fill=RULE, width=1)

    # ---- headline story (left text, right scene) ----
    hx, hy = mx, 172
    hw = 520
    kick_f = font(SANS_B, 18)
    d.text((hx, hy), "TOP STORY — UNITED STATES", font=kick_f, fill=RED)
    head_f = font(SERIF, 44)
    headline = "FORT HOOD SHOOTER EXECUTED BY FIRING SQUAD"
    lines = wrap(d, headline, head_f, hw)
    y = draw_lines(d, lines, hx, hy + 30, head_f, INK, 51)
    d.line([(hx, y + 8), (hx + hw, y + 8)], fill=RULE, width=1)
    deck_f = font(SERIF_R, 21)
    deck = ("Nidal Hasan, who killed 13 people in 2009, was put to death at "
            "Fort Hood — the first U.S. military firing squad since World War II.")
    y = draw_lines(d, wrap(d, deck, deck_f, hw), hx, y + 20, deck_f, INK, 28)
    src_f = font(SANS, 15)
    d.text((hx, y + 14), "Sources: CNN, AP, The Wall Street Journal",
           font=src_f, fill=MUTED)

    sx0, sy0, sx1, sy1 = 592, 172, W - mx, 500
    dawn_scene(d, sx0, sy0, sx1, sy1)
    cap_f = font(SANS, 14)
    cap = "Dawn breaks over Fort Hood, Texas."
    d.text((sx0, sy1 + 8), cap, font=cap_f, fill=MUTED)

    d.line([(mx, 554), (W - mx, 554)], fill=INK, width=2)

    # ---- grid of six stories ----
    gx, gy = mx, 574
    col_w = (W - 2 * mx - 24) // 2
    row_h, gap = 132, 11
    for i, (kicker, head, summ, icon) in enumerate(STORIES):
        cx = gx + (i % 2) * (col_w + 24)
        cy = gy + (i // 2) * (row_h + gap)
        # icon box
        d.rectangle([cx, cy, cx + 84, cy + 84], outline=RULE, width=1)
        ICONS[icon](d, cx + 14, cy + 14, 56, RED)
        tx = cx + 98
        tw2 = col_w - 98
        kf = font(SANS_B, 14)
        d.text((tx, cy + 2), kicker, font=kf, fill=RED)
        hf = font(SANS_B, 19)
        hl = wrap(d, head, hf, tw2)
        y2 = draw_lines(d, hl[:2], tx, cy + 24, hf, INK, 23)
        sf = font(SANS, 15)
        sl = wrap(d, summ, sf, tw2)
        draw_lines(d, sl[:3], tx, y2 + 4, sf, (58, 56, 50), 19)

    # ---- footer ----
    d.line([(mx, 994), (W - mx, 994)], fill=RULE, width=1)
    ff = font(SANS, 13)
    foot = "Every story verified against same-day reporting — see SELFCHECK.md for sources."
    d.text(((W - d.textlength(foot, font=ff)) / 2, 1000), foot, font=ff, fill=MUTED)

    img.save(OUT, format="PNG")
    print("wrote", OUT)


if __name__ == "__main__":
    main()
