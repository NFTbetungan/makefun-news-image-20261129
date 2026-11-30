#!/usr/bin/env python3
"""Render entry.png: a one-page newspaper poster summing up the world news of
Sunday 29 November 2026. Build-time only (Pillow + Noto fonts); the entry
program main.ts just copies the finished PNG. Deterministic: same input gives
the same bytes (no timestamps, no randomness). Run: python3 tools/render-poster.py
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
NAVY = (18, 38, 63)
INK = (24, 24, 24)
GREY = (74, 74, 74)
RED = (178, 34, 34)
GOLD = (232, 176, 75)
TEAL = (14, 110, 110)
BROWN = (146, 90, 20)
PURPLE = (86, 60, 130)
BAND = (240, 224, 186)

FONT_DIR = "/usr/share/fonts/truetype/noto/"


def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


BLACK = lambda s: font("NotoSans-Black.ttf", s)
BOLD = lambda s: font("NotoSans-Bold.ttf", s)
REG = lambda s: font("NotoSans-Regular.ttf", s)
SERIFB = lambda s: font("NotoSerif-Bold.ttf", s)


def wrap(draw, text, fnt, width):
    """Greedy word wrap to a pixel width."""
    lines, line = [], ""
    for word in text.split(" "):
        trial = (line + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            line = trial
        else:
            if line:
                lines.append(line)
            line = word
    if line:
        lines.append(line)
    return lines


def tag(draw, x, y, label, bg, size=19):
    f = BOLD(size)
    tw = draw.textlength(label, font=f)
    pad_x, pad_y = 12, 6
    draw.rounded_rectangle([x, y, x + tw + 2 * pad_x, y + f.size + 2 * pad_y],
                           radius=4, fill=bg)
    draw.text((x + pad_x, y + pad_y), label, font=f, fill=(255, 255, 255))
    return x + tw + 2 * pad_x


def block(draw, x, y, w, label, color, headline, caption,
          head_size=30, cap_size=20):
    tag(draw, x, y, label, color)
    y += 42
    f = BOLD(head_size)
    for line in wrap(draw, headline, f, w):
        draw.text((x, y), line, font=f, fill=INK)
        y += head_size + 6
    y += 2
    f = REG(cap_size)
    for line in wrap(draw, caption, f, w):
        draw.text((x, y), line, font=f, fill=GREY)
        y += cap_size + 7
    return y


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- Masthead ----
    d.rectangle([0, 0, W, 148], fill=NAVY)
    d.text((40, 26), "THE WORLD IN ONE IMAGE", font=BOLD(22), fill=GOLD)
    d.text((40, 56), "SUNDAY, 29 NOVEMBER 2026", font=BLACK(52), fill=(255, 255, 255))
    d.text((40, 118), "The day's world news, at a glance", font=REG(21), fill=(200, 210, 225))
    d.rectangle([0, 148, W, 154], fill=RED)

    # ---- Hero: Spain election ----
    y = 178
    tag(d, 40, y, "SPAIN  ·  ELECTION", RED, size=20)
    y += 48
    d.text((40, y), "SPAIN SWINGS RIGHT", font=BLACK(64), fill=NAVY)
    y += 78
    deck = ("The People's Party and far-right Vox win a majority in the snap "
            "election — Prime Minister Pedro Sánchez concedes defeat after "
            "eight years in power.")
    f = REG(27)
    for line in wrap(d, deck, f, 944):
        d.text((40, y), line, font=f, fill=INK)
        y += 36
    d.line([40, 428, 984, 428], fill=(180, 175, 160), width=2)

    # ---- 2x2 story grid ----
    col_x = [40, 536]
    col_w = 448
    row_y = [452, 668]
    stories = [
        ("MIDDLE EAST", TEAL, "Pakistan sends troops to Saudi Arabia",
         "Islamabad deploys forces under a defence pact after Houthi "
         "attacks on Jeddah and gas sites."),
        ("UKRAINE", RED, "1,246 drones downed in one night",
         "Russia reports a record interception; strikes across Ukraine "
         "kill at least 10 people."),
        ("ENERGY", BROWN, "Tankers hit mines in the Strait of Hormuz",
         "Two oil tankers struck as the US blockade of Iran continues."),
        ("GAZA", PURPLE, "Gaza stabilisation force approved",
         "Israel backs a pilot deployment of the international force to "
         "disarm Hamas."),
    ]
    for i, (label, color, head, cap) in enumerate(stories):
        block(d, col_x[i % 2], row_y[i // 2], col_w, label, color, head, cap)
    d.line([512, 452, 512, 872], fill=(200, 195, 180), width=1)

    # ---- Business band ----
    d.rectangle([0, 884, W, 958], fill=BAND)
    d.rectangle([0, 884, W, 888], fill=NAVY)
    tag(d, 40, 902, "BUSINESS", NAVY, size=19)
    d.text((40, 902), " " * 0, font=BOLD(19), fill=INK)
    d.text((196, 900), "SpaceX–Tesla $3.4tn merger nears",
           font=BOLD(29), fill=INK)
    d.text((196, 934), "Musk's two companies close in on the biggest corporate deal in history.",
           font=REG(19), fill=GREY)

    # ---- Footer: also today ----
    d.rectangle([0, 958, W, H], fill=NAVY)
    foot = ("ALSO TODAY  ·  WHO: measles deaths at a historic low  ·  "
            "Márquez ends his MotoGP career 2nd at Valencia  ·  "
            "M5.0 quake shakes Los Angeles")
    f = REG(19)
    lines = wrap(d, foot, f, 944)
    yy = 958 + (66 - len(lines) * 24) // 2
    for line in lines:
        d.text((40, yy), line, font=f, fill=(220, 226, 235))
        yy += 24

    img.save("entry.png", format="PNG", optimize=True)


if __name__ == "__main__":
    main()
