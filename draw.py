#!/usr/bin/env python3
"""Draw Thursday 3 December 2026 as a one-page broadsheet.

46 dated stories: 13 illustrated cards with flat code-drawn
scenes, a hero panel for the Kyiv strikes, a pin map, a UTC
reporting timeline, a 33-story also-list and a date check that
names the stories left out because they belong to other days.
Every figure here is attributed in the image itself; claims
from one side carry a CLAIM badge and say who said them.

Output: entry.png beside this file, 1024x1024 palette PNG.
Deterministic: fixed layout, fixed seed, no network, no clock.
"""

import os
import random

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))

CREAM = (250, 246, 236)
NAVY = (20, 36, 62)
INK = (25, 25, 25)
RED = (193, 39, 45)
GREEN = (30, 122, 70)
GOLD = (217, 164, 0)
AMBER = (176, 132, 0)
SKY = (127, 178, 217)
GRAY = (107, 114, 128)
ORANGE = (230, 126, 34)
TEAL = (27, 127, 122)
LGRAY = (220, 216, 205)
WHITE = (255, 255, 255)
BROWN = (139, 94, 60)

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_BI = "/usr/share/fonts/truetype/liberation/LiberationSerif-BoldItalic.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
COND_B = "/usr/share/fonts/truetype/noto/NotoSans-ExtraCondensedBold.ttf"
BLACK = "/usr/share/fonts/truetype/noto/NotoSansDisplay-Black.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, font, max_w):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=font) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def badge(draw, x, y, status):
    color = {"CONFIRMED": GREEN, "OFFICIAL": NAVY,
             "REPORTED": AMBER, "CLAIM": RED}[status]
    font = F(SANS_B, 11)
    w = draw.textlength(status, font=font) + 12
    draw.rounded_rectangle([x, y, x + w, y + 16], radius=3, fill=color)
    draw.text((x + 6, y + 2), status, font=font, fill=WHITE)
    return w


def numcircle(draw, x, y, n, r=11):
    draw.ellipse([x, y, x + 2 * r, y + 2 * r], fill=NAVY, outline=WHITE, width=1)
    font = F(SANS_B, 13 if n < 10 else 11)
    w = draw.textlength(str(n), font=font)
    draw.text((x + r - w / 2, y + r - 7), str(n), font=font, fill=WHITE)


def flames(draw, cx, base, scale=1.0):
    """Polygon fire: three tongues, orange shell, yellow core."""
    s = scale
    tongues = [(-16, 0, -6, -34, 2, 0), (-6, 0, 2, -46, 10, 0),
               (4, 0, 12, -30, 18, 0)]
    for x0, y0, xm, ym, x1, y1 in tongues:
        draw.polygon([(cx + x0 * s, base + y0 * s),
                      (cx + xm * s, base + ym * s),
                      (cx + x1 * s, base + y1 * s)], fill=ORANGE)
    core = [(-8, 0, 0, -26, 8, 0)]
    for x0, y0, xm, ym, x1, y1 in core:
        draw.polygon([(cx + x0 * s, base + y0 * s),
                      (cx + xm * s, base + ym * s),
                      (cx + x1 * s, base + y1 * s)], fill=(255, 205, 80))
    draw.ellipse([cx - 13 * s, base - 58 * s, cx + 15 * s, base - 40 * s],
                 fill=(125, 130, 140))

def scene(draw, box, kind):
    """One flat scene per card, drawn to read at strip size."""
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    sky = {"tanker": (250, 190, 110), "flags": (180, 205, 235),
           "candles": (32, 40, 62), "dome": (250, 214, 140),
           "boat": (150, 200, 230), "tents": (140, 175, 210),
           "thermo": (235, 220, 200), "capitol": (185, 210, 240),
           "burned": (215, 190, 165), "tally": (200, 215, 200),
           "seats": (225, 228, 235), "vial": (200, 230, 240)}[kind]
    draw.rectangle(box, fill=sky)
    if kind == "tanker":
        draw.rectangle([x0, y0 + h * 0.62, x1, y1], fill=(25, 80, 130))
        draw.rectangle([x0 + w * 0.3, y0 + h * 0.42, x0 + w * 0.84, y0 + h * 0.62],
                       fill=(45, 45, 55))
        draw.rectangle([x0 + w * 0.74, y0 + h * 0.22, x0 + w * 0.82, y0 + h * 0.42],
                       fill=(200, 60, 50))
        mx, my = x0 + w * 0.26, y0 + h * 0.6
        draw.ellipse([mx - 7, my - 7, mx + 7, my + 7], fill=(30, 30, 35))
        for dx, dy in [(0, -11), (0, 11), (-11, 0), (11, 0), (-8, -8), (8, -8)]:
            draw.line([mx, my, mx + dx, my + dy], fill=(30, 30, 35), width=2)
        draw.polygon([(mx + 10, my - 4), (mx + 30, my - 18), (mx + 26, my + 2)],
                     fill=WHITE)
    elif kind == "flags":
        draw.rectangle([x0, y0 + h * 0.72, x1, y1], fill=RED)
        for i, c in enumerate([RED, (35, 80, 170)]):
            fx = x0 + w * (0.22 + i * 0.42)
            draw.rectangle([fx, y0 + 4, fx + 3, y0 + h * 0.74], fill=WHITE)
            draw.rectangle([fx + 3, y0 + 4, fx + w * 0.2, y0 + h * 0.44], fill=c)
            draw.ellipse([fx + w * 0.07, y0 + h * 0.14, fx + w * 0.13, y0 + h * 0.3],
                         fill=GOLD)
        draw.rectangle([x0 + w * 0.38, y0 + h * 0.52, x0 + w * 0.62, y0 + h * 0.66],
                       fill=(40, 90, 60))
    elif kind == "candles":
        for i in range(5):
            bx = x0 + 14 + i * (w - 28) // 5
            bh = h * (0.34 + 0.1 * ((i * 7) % 3))
            draw.rectangle([bx, y1 - bh - 4, bx + 24, y1 - 4], fill=(70, 82, 108))
        draw.rectangle([x0 + w * 0.47, y0 + 4, x0 + w * 0.47 + 3, y0 + h * 0.4],
                       fill=WHITE)
        draw.rectangle([x0 + w * 0.47 + 3, y0 + h * 0.14, x0 + w * 0.47 + 20,
                        y0 + h * 0.3], fill=(70, 100, 170))
        for cx in (0.2, 0.5, 0.8):
            fx = x0 + w * cx
            draw.rectangle([fx - 3, y1 - 14, fx + 3, y1 - 4], fill=(245, 240, 225))
            draw.polygon([(fx - 3, y1 - 14), (fx, y1 - 22), (fx + 3, y1 - 14)],
                         fill=(255, 195, 70))
    elif kind == "dome":
        cx = x0 + w * 0.5
        base = y0 + h * 0.78
        draw.rectangle([x0 + w * 0.2, base - h * 0.26, x0 + w * 0.8, base],
                       fill=(225, 205, 170))
        draw.pieslice([cx - w * 0.16, base - h * 0.62, cx + w * 0.16, base - h * 0.22],
                      180, 360, fill=(180, 150, 105))
        draw.rectangle([cx - 2, base - h * 0.72, cx + 2, base - h * 0.58], fill=BROWN)
        for i in range(6):
            draw.rectangle([x0 + w * 0.26 + i * w * 0.09, base - h * 0.2,
                            x0 + w * 0.26 + i * w * 0.09 + 6, base - 3], fill=BROWN)
        draw.rectangle([x0, base, x1, y1], fill=(90, 140, 90))
    elif kind == "boat":
        draw.rectangle([x0, y0 + h * 0.55, x1, y1], fill=(20, 95, 150))
        for i in range(6):
            xx = x0 + 10 + i * w // 6
            draw.arc([xx, y0 + h * 0.64, xx + 30, y0 + h * 0.64 + 12], 180, 360,
                     fill=WHITE, width=2)
        bx, by = x0 + w * 0.3, y0 + h * 0.46
        draw.polygon([(bx, by), (bx + w * 0.4, by), (bx + w * 0.32, by + h * 0.18),
                      (bx + w * 0.07, by + h * 0.18)], fill=(245, 205, 95))
        draw.rectangle([bx + w * 0.14, by - h * 0.22, bx + w * 0.24, by], fill=RED)
        for jx in (0.6, 0.7):
            draw.rectangle([x0 + w * jx, by - 8, x0 + w * jx + 8, by + 2],
                           outline=WHITE, width=2)
    elif kind == "tents":
        draw.rectangle([x0, y0 + h * 0.58, x1, y1], fill=(90, 110, 130))
        for i, tx in enumerate((0.12, 0.38, 0.64)):
            px = x0 + w * tx
            draw.polygon([(px, y0 + h * 0.62), (px + w * 0.11, y0 + h * 0.26),
                          (px + w * 0.22, y0 + h * 0.62)],
                         fill=(240, 235, 220) if i != 1 else (200, 215, 235))
        for i in range(5):
            xx = x0 + 8 + i * w // 5
            draw.arc([xx, y0 + h * 0.72, xx + 34, y0 + h * 0.72 + 12], 180, 360,
                     fill=WHITE, width=2)
    elif kind == "thermo":
        cx = x0 + w * 0.3
        draw.rounded_rectangle([cx - 6, y0 + 4, cx + 6, y0 + h * 0.78], radius=6,
                               fill=WHITE, outline=NAVY, width=2)
        draw.ellipse([cx - 9, y0 + h * 0.6, cx + 9, y0 + h * 0.6 + 14], fill=RED)
        draw.rectangle([cx - 3, y0 + h * 0.18, cx + 3, y0 + h * 0.78], fill=RED)
        draw.line([cx + 10, y0 + h * 0.3, x0 + w * 0.92, y0 + h * 0.3], fill=RED, width=2)
        pts = [(x0 + w * 0.5, y0 + h * 0.7), (x0 + w * 0.65, y0 + h * 0.55),
               (x0 + w * 0.78, y0 + h * 0.42), (x0 + w * 0.92, y0 + h * 0.24)]
        draw.line(pts, fill=NAVY, width=3)
    elif kind == "capitol":
        cx = x0 + w * 0.5
        base = y0 + h * 0.82
        draw.rectangle([x0 + w * 0.16, base - h * 0.3, x0 + w * 0.84, base],
                       fill=(245, 245, 248))
        draw.pieslice([cx - w * 0.13, base - h * 0.66, cx + w * 0.13, base - h * 0.28],
                      180, 360, fill=(210, 215, 225))
        draw.rectangle([cx - 2, base - h * 0.78, cx + 2, base - h * 0.62], fill=GRAY)
        for i in range(7):
            draw.rectangle([x0 + w * 0.22 + i * w * 0.085, base - h * 0.24,
                            x0 + w * 0.22 + i * w * 0.085 + 5, base - 3],
                           fill=(170, 178, 190))
        draw.rectangle([x0 + w * 0.78, y0 + h * 0.5, x0 + w * 0.94, y0 + h * 0.82],
                       fill=(160, 120, 70))
    elif kind == "burned":
        draw.rectangle([x0, y0 + h * 0.66, x1, y1], fill=(90, 80, 70))
        for i, hx in enumerate((0.14, 0.42, 0.7)):
            px = x0 + w * hx
            draw.rectangle([px, y0 + h * 0.36, px + w * 0.2, y0 + h * 0.66],
                           fill=(60, 52, 48))
            draw.polygon([(px - 3, y0 + h * 0.36), (px + w * 0.1, y0 + h * 0.2),
                          (px + w * 0.2 + 3, y0 + h * 0.36)], fill=(45, 38, 34))
            draw.ellipse([px + w * 0.04, y0 + h * 0.06, px + w * 0.16, y0 + h * 0.2],
                         fill=(130, 125, 120))
        flames(draw, x0 + w * 0.52, y0 + h * 0.66, scale=0.55)
    elif kind == "tally":
        draw.polygon([(x0 + w * 0.3, y0 + h * 0.2), (x0 + w * 0.5, y0 + h * 0.06),
                      (x0 + w * 0.7, y0 + h * 0.2)], fill=BROWN)
        draw.rectangle([x0 + w * 0.34, y0 + h * 0.2, x0 + w * 0.66, y0 + h * 0.5],
                       fill=(225, 205, 170))
        bw = int(w * 0.76)
        draw.rectangle([x0 + w * 0.12, y0 + h * 0.62, x0 + w * 0.12 + bw * 81 // 106,
                        y0 + h * 0.8], fill=RED)
        draw.rectangle([x0 + w * 0.12 + bw * 81 // 106, y0 + h * 0.62,
                        x0 + w * 0.88, y0 + h * 0.8], fill=TEAL)
    elif kind == "seats":
        segs = [(48, NAVY), (46, RED), (19, TEAL), (7, GOLD)]
        bx = x0 + w * 0.08
        total = w * 0.84
        for val, col in segs:
            seg_w = total * val / 120
            draw.rectangle([bx, y0 + h * 0.3, bx + seg_w - 2, y0 + h * 0.62], fill=col)
            bx += seg_w
        draw.rectangle([x0 + w * 0.08 + total * 61 / 120, y0 + h * 0.18,
                        x0 + w * 0.08 + total * 61 / 120 + 3, y0 + h * 0.74], fill=INK)
        draw.rectangle([x0, y0 + h * 0.8, x1, y1], fill=(200, 205, 215))
    elif kind == "vial":
        vx = x0 + w * 0.44
        draw.rounded_rectangle([vx, y0 + h * 0.2, vx + w * 0.13, y0 + h * 0.85],
                               radius=5, fill=(210, 238, 248), outline=NAVY, width=2)
        draw.rectangle([vx + w * 0.02, y0 + h * 0.08, vx + w * 0.11, y0 + h * 0.2],
                       fill=RED)
        draw.rectangle([vx + 3, y0 + h * 0.45, vx + w * 0.13 - 3, y0 + h * 0.62],
                       fill=WHITE)
        for cx, cy, r in [(0.2, 0.3, 9), (0.74, 0.3, 12), (0.82, 0.66, 8), (0.16, 0.68, 7)]:
            draw.ellipse([x0 + w * cx - r, y0 + h * cy - r, x0 + w * cx + r,
                          y0 + h * cy + r], outline=TEAL, width=2)

def hero_scene(draw, box):
    """Kyiv skyline at night, strike inset, casualty segments."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(28, 36, 60))
    base = y0 + 118
    rng = random.Random(7)
    x = x0 + 6
    while x < x1 - 8:
        bw = rng.randint(22, 40)
        bh = rng.randint(34, 86)
        draw.rectangle([x, base - bh, x + bw, base], fill=(16, 20, 32))
        for _ in range(6):
            wx = rng.randint(x + 3, x + bw - 5)
            wy = rng.randint(base - bh + 4, base - 7)
            draw.rectangle([wx, wy, wx + 3, wy + 4], fill=(255, 205, 110))
        x += bw + 4
    draw.rectangle([x0, base, x1, base + 6], fill=(10, 12, 20))
    flames(draw, x0 + 205, base, scale=1.0)
    flames(draw, x0 + 120, base, scale=0.6)
    # strike inset: simplified Ukraine outline with two pins
    ix0, iy0, ix1, iy1 = x0 + 38, y0 + 8, x0 + 150, y0 + 80
    draw.rectangle([ix0, iy0, ix1, iy1], fill=(238, 232, 214), outline=NAVY, width=2)
    poly = [(ix0 + 14, iy0 + 22), (ix0 + 34, iy0 + 10), (ix0 + 62, iy0 + 14),
            (ix0 + 88, iy0 + 10), (ix0 + 100, iy0 + 28), (ix0 + 92, iy0 + 50),
            (ix0 + 66, iy0 + 62), (ix0 + 40, iy0 + 58), (ix0 + 16, iy0 + 44)]
    draw.polygon(poly, fill=(170, 200, 150), outline=NAVY)
    for px, py, lab in [(ix0 + 52, iy0 + 22, "KYIV"), (ix0 + 84, iy0 + 20, "KHARKIV")]:
        draw.ellipse([px - 4, py - 4, px + 4, py + 4], fill=RED)
        draw.text((px - 14, py + 6), lab, font=F(SANS_B, 8), fill=INK)
    draw.arc([ix0 + 30, iy0 + 2, ix0 + 92, iy0 + 44], 200, 340, fill=RED, width=2)
    draw.text((ix0 + 6, iy0 + 62), "STRIKE MAP", font=F(SANS_B, 9), fill=NAVY)
    by = base + 14
    draw.text((x0 + 10, by), "AT LEAST 24 KILLED", font=F(BLACK, 21), fill=WHITE)
    bars = [("KYIV 10", 10, RED), ("KHARKIV 6", 6, ORANGE), ("ELSEWHERE 8", 8, GOLD)]
    bx = x0 + 10
    bw_total = (x1 - x0) - 20
    for lab, val, col in bars:
        bw = int(bw_total * val / 24)
        draw.rectangle([bx, by + 28, bx + bw - 2, by + 44], fill=col)
        bx += bw
    lx = x0 + 10
    for lab, val, col in bars:
        bw = int(bw_total * val / 24)
        draw.text((lx, by + 47), lab, font=F(SANS_B, 10), fill=WHITE)
        lx += bw
    draw.text((x0 + 10, by + 64), "interior minister toll • 90+ wounded",
              font=F(SANS, 12), fill=(205, 214, 228))


def world_map(draw, box):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    draw.rectangle(box, fill=(238, 232, 214))
    land = (175, 195, 160)
    conts = [
        [(0.04, 0.22), (0.16, 0.12), (0.27, 0.16), (0.3, 0.3), (0.24, 0.42),
         (0.16, 0.4), (0.08, 0.34)],
        [(0.2, 0.5), (0.27, 0.48), (0.3, 0.62), (0.25, 0.82), (0.2, 0.7)],
        [(0.44, 0.2), (0.52, 0.14), (0.56, 0.24), (0.5, 0.32), (0.45, 0.3)],
        [(0.46, 0.36), (0.56, 0.34), (0.6, 0.5), (0.54, 0.72), (0.48, 0.6)],
        [(0.57, 0.16), (0.78, 0.12), (0.88, 0.22), (0.82, 0.38), (0.66, 0.4),
         (0.58, 0.3)],
        [(0.8, 0.58), (0.9, 0.56), (0.92, 0.68), (0.82, 0.7)],
    ]
    for c in conts:
        draw.polygon([(x0 + px * w, y0 + py * h) for px, py in c],
                     fill=land, outline=(140, 160, 125))
    # pins: 1 Kyiv 2 Hormuz 3 Beijing 4 Omaha 5 Delhi 6 Mauritania
    # 7 Gaza 8 Pacific climate 9 Washington 10 Papua 11 PNG
    # 12 Jerusalem 13 Bunia. Europe pins get leader lines.
    pins = {1: (0.53, 0.24), 2: (0.615, 0.375), 3: (0.79, 0.29),
            4: (0.17, 0.3), 5: (0.68, 0.42), 6: (0.43, 0.47),
            7: (0.575, 0.34), 8: (0.96, 0.42), 9: (0.22, 0.33),
            10: (0.86, 0.52), 11: (0.9, 0.6), 12: (0.585, 0.38),
            13: (0.54, 0.54)}
    leaders = {1: (0.6, 0.12), 7: (0.5, 0.2), 12: (0.64, 0.3)}
    for n, (px, py) in pins.items():
        cx, cy = x0 + px * w, y0 + py * h
        if n in leaders:
            lx, ly = x0 + leaders[n][0] * w, y0 + leaders[n][1] * h
            draw.line([cx, cy, lx, ly], fill=RED, width=1)
            cx, cy = lx, ly
        r = 8
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED, outline=WHITE, width=1)
        font = F(SANS_B, 9 if n < 10 else 8)
        tw = draw.textlength(str(n), font=font)
        draw.text((cx - tw / 2, cy - 5), str(n), font=font, fill=WHITE)


CARDS = [
    (2, "CLAIM", "tanker", "GULF • ENERGY",
     "Iran says tankers hit Hormuz mines; Brent $95",
     "Brent settles $95.43 Dec 2; tanker claims unverified",
     "3 Dec • Reuters • OilPrice"),
    (3, "CONFIRMED", "flags", "EAST ASIA • DIPLOMACY",
     "Kim ends first China state visit since 1982",
     "Beijing talks end; no deal announced",
     "3 Dec • AP • Bloomberg"),
    (4, "OFFICIAL", "candles", "NORTH AMERICA • BUSINESS",
     "World mourns Warren Buffett, dead at 96",
     "Died Dec 1 in Omaha; tributes pour in",
     "3 Dec • Berkshire • BBC"),
    (5, "CONFIRMED", "dome", "SOUTH ASIA • POLITICS",
     "India lower house backs women's quota",
     "Lok Sabha 363-166; upper house votes Dec 3",
     "3 Dec • PTI • WSJ"),
    (6, "REPORTED", "boat", "WEST AFRICA • MIGRATION",
     "Over 100 feared dead off Mauritania",
     "176 reached shore after boat ran out of food, water",
     "3 Dec • IOM • Reuters"),
    (7, "REPORTED", "tents", "LEVANT • HUMANITARIAN",
     "Gaza tents flood in second storm",
     "20,000 tents flooded, Gaza officials say",
     "3 Dec • Reuters • AFP"),
    (8, "CONFIRMED", "thermo", "GLOBAL • CLIMATE",
     "November first month above 2C",
     "Preliminary Copernicus data: 2.05C; IPCC decides Dec 3",
     "3 Dec • AP • CNN"),
    (9, "CONFIRMED", "capitol", "NORTH AMERICA • LAW",
     "Senate passes Epstein files bill",
     "House 419-4; Trump signature pending",
     "3 Dec • NPR • USA TODAY"),
    (10, "REPORTED", "burned", "SOUTHEAST ASIA • CONFLICT",
     "Papua unrest kills at least 17",
     "6 in Jayapura, 11 in Paniai; shops torched",
     "3 Dec • AP • Al Jazeera"),
    (11, "CONFIRMED", "tally", "OCEANIA • POLITICS",
     "PNG parliament rejects Bougainville independence bid",
     "81-25 vote; 2019 referendum 97.7% for secession",
     "3 Dec • Reuters • AFP"),
    (12, "REPORTED", "seats", "LEVANT • POLITICS",
     "Bennett condition narrows Eisenkot's path to power",
     "48-seat bloc needs UTJ and Ra'am; deadline Dec 6",
     "3 Dec • Reuters"),
    (13, "REPORTED", "vial", "CENTRAL AFRICA • HEALTH",
     "Bundibugyo Ebola vaccine trial under way",
     "First doses Nov 30 in Bunia; 6,000+ dead",
     "3 Dec • UN • AFP"),
]

ALSO = [
    (14, "Lebanon: UN finds likely war crimes", "Reuters"),
    (15, "Brussels: NATO warns Ukraine war may spread", "AP"),
    (16, "Kharkiv: bus station strike kills six", "Reuters"),
    (17, "California: floods leave one presumed dead", "AP"),
    (18, "Tijuana: floods after Pacific storm", "Reuters"),
    (19, "Vatican: Pope condemns West Bank church attacks", "CNN"),
    (20, "Beirut: protests over Hezbollah explosives case", "Reuters"),
    (21, "Washington: Supreme Court split on AR-15 bans", "AP"),
    (22, "Washington: Nvidia chief in 12-hour grilling", "CNBC"),
    (23, "Ottawa: suspected AI-assisted cyberattack", "BBC"),
    (24, "Detroit: Ford recalls 800,000 SUVs", "Reuters"),
    (25, "Pennsylvania: measles cases reach 1,771", "Reuters"),
    (26, "London: two arrested over alleged Iran help", "Reuters"),
    (27, "Madrid: Feijóo seeks Vox pact", "Reuters"),
    (28, "Washington: FAA grilled over ground stop", "CNN"),
    (29, "Rome: US threatens FAO funding", "Reuters"),
    (30, "Santiago: Chile fines runners over geoglyph", "Reuters"),
    (31, "São Paulo: Brazil economy shrinks 0.4%", "Reuters"),
    (32, "Asunción: Paraguay charges ex-first lady", "Reuters"),
    (33, "New York: MLB lockout begins", "Reuters"),
    (34, "Xiamen: UNESCO lists Chud Thai heritage", "CNN"),
    (35, "Geneva: Sindarov leads Gukesh 4.5-2.5", "Chess.com"),
    (36, "Tashkent: four Indian women reach finals", "PTI"),
    (37, "Tokyo: yen slides past 160", "Reuters"),
    (38, "Bangui: fire injures US-deported migrants", "CNN"),
    (39, "Kalahari: 41 elephants die, thirst suspected", "AFP"),
    (40, "Cape Town: probe finds 122 bodies", "Cape Times"),
    (41, "Moscow: Sharif asks Putin for steel revival", "Tribune"),
    (42, "Kuala Lumpur: king orders Loke back", "Reuters"),
    (43, "Tel Aviv: Israel announces Arrow-4 test", "Reuters"),
    (44, "Abu Dhabi: UAE quits Sudan peace Quad", "Reuters"),
    (45, "Paris: Gaia maps 2.8 billion objects", "ESA"),
    (46, "New York: US adds 76,000 private jobs", "WSJ"),
]

def build():
    img = Image.new("RGB", (1024, 1024), CREAM)
    d = ImageDraw.Draw(img)
    # masthead strip
    d.rectangle([0, 0, 1024, 26], fill=NAVY)
    d.text((10, 5), "THE WORLD ON ONE PAGE", font=F(SANS_B, 13), fill=WHITE)
    claim = "46 DATED STORIES - 16 REGIONS - 22 FIELDS - REPORTED 3 DEC 2026"
    d.text((1014 - d.textlength(claim, font=F(SANS_B, 12)), 6), claim,
           font=F(SANS_B, 12), fill=WHITE)
    # title + subhead
    title = "Thursday 3 December 2026"
    font = F(SERIF_B, 54)
    d.text(((1024 - d.textlength(title, font=font)) / 2, 30), title, font=font, fill=NAVY)
    sub = "Russian drones kill at least 24 in Ukraine, Iran says tankers hit Hormuz mines, Kim ends China state visit"
    font = F(SERIF_BI, 17)
    d.text(((1024 - d.textlength(sub, font=font)) / 2, 85), sub, font=font, fill=RED)
    # reporting timeline, verified hours, Dec 2 UTC evening = Dec 3 in Asia
    d.rectangle([8, 106, 1016, 128], fill=NAVY)
    d.text((14, 110), "REPORTED IN UTC", font=F(SANS_B, 12), fill=GOLD)
    events = ["2 Dec 08:00 Kharkiv", "14:00 German embassy", "17:19 toll 17+",
              "19:11 Senate Epstein", "19:35 measles 1,771", "20:10 November >2C"]
    x = 150
    for ev in events:
        d.text((x, 111), ev, font=F(SANS_B, 11), fill=WHITE)
        x += d.textlength(ev, font=F(SANS_B, 11)) + 14
    # hero
    hx0, hy0, hx1, hy1 = 8, 132, 716, 340
    d.rectangle([hx0, hy0, hx1, hy1], fill=WHITE, outline=NAVY, width=2)
    hero_scene(d, (hx0, hy0, hx0 + 292, hy1))
    numcircle(d, hx0 + 8, hy0 + 8, 1, r=13)
    tx = hx0 + 304
    d.text((tx, hy0 + 8), "KYIV • EAST EUROPE • WAR", font=F(SANS_B, 13), fill=RED)
    badge(d, hx1 - 96, hy0 + 6, "REPORTED")
    y = hy0 + 26
    for ln in wrap(d, "Russian drones kill at least 24 in Ukraine", F(SANS_B, 29),
                   hx1 - tx - 10):
        d.text((tx, y), ln, font=F(SANS_B, 29), fill=INK)
        y += 31
    y += 1
    segs = [("KYIV 10", 10, RED), ("KHARKIV 6", 6, ORANGE), ("ELSEWHERE 8", 8, GOLD)]
    bx = tx
    total = hx1 - tx - 10
    for lab, val, col in segs:
        seg_w = int(total * val / 24)
        d.rectangle([bx, y, bx + seg_w - 2, y + 17], fill=col)
        d.text((bx + 5, y + 2), lab, font=F(SANS_B, 11), fill=WHITE)
        bx += seg_w
    y += 21
    d.text((tx, y), "Interior minister toll; German embassy damaged,",
           font=F(SANS_B, 13), fill=RED)
    y += 15
    d.text((tx, y), "Kharkiv mourns Dec 3 • 90+ wounded",
           font=F(SANS_B, 13), fill=RED)
    y += 18
    d.text((tx, y), "WHY IT MATTERS", font=F(SANS_B, 13), fill=NAVY)
    y += 14
    for ln in wrap(d, "Embassy-row strikes as NATO warns the war may spread.",
                   F(SANS, 13), hx1 - tx - 10)[:2]:
        d.text((tx, y), ln, font=F(SANS, 13), fill=INK)
        y += 14
    d.text((tx, hy1 - 20), "3 Dec • Reuters • BBC • ZMINA", font=F(SANS_B, 12), fill=GRAY)
    # map
    mx0, my0, mx1, my1 = 724, 132, 1016, 340
    d.rectangle([mx0, my0, mx1, my1], fill=WHITE, outline=NAVY, width=2)
    d.text((mx0 + 8, my0 + 6), "WHERE IT HAPPENED", font=F(SANS_B, 13), fill=NAVY)
    d.text((mx1 - 108, my0 + 7), "pins = story numbers", font=F(SANS, 10), fill=GRAY)
    world_map(d, (mx0 + 8, my0 + 26, mx1 - 8, my0 + 148))
    legend = ["1 Kyiv  2 Hormuz  3 Beijing  4 Omaha  5 Delhi",
              "6 Mauritania  7 Gaza  8 Pacific  9 Washington",
              "10 Papua  11 PNG  12 Jerusalem  13 Bunia"]
    ly = my0 + 152
    for ln in legend:
        d.text((mx0 + 8, ly), ln, font=F(SANS_B, 11), fill=INK)
        ly += 13.5
    d.text((mx0 + 8, ly + 1), "13 mapped stories • 16 regions in all",
           font=F(SANS, 10), fill=GRAY)
    # cards 2-13
    cols_x = [8, 262, 516, 770]
    rows_y = [346, 500, 654]
    cw, chh = 246, 148
    for i, (n, status, kind, region, head, detail, src) in enumerate(CARDS):
        cx = cols_x[i % 4]
        cy = rows_y[i // 4]
        d.rectangle([cx, cy, cx + cw, cy + chh], fill=WHITE, outline=NAVY, width=1)
        scene(d, (cx + 1, cy + 1, cx + cw - 1, cy + 41), kind)
        numcircle(d, cx + 5, cy + 5, n, r=11)
        badge(d, cx + cw - 92, cy + 5, status)
        y = cy + 44
        d.text((cx + 7, y), region, font=F(SANS_B, 10), fill=RED)
        y += 12
        size = 23 if n == 5 else 25
        lines = wrap(d, head, F(COND_B, size), cw - 14)
        while len(lines) > 2 and size > 19:
            size -= 2
            lines = wrap(d, head, F(COND_B, size), cw - 14)
        for ln in lines[:2]:
            d.text((cx + 7, y), ln, font=F(COND_B, size), fill=INK)
            y += size + 2 if n == 5 else size
        if n == 5:
            # seat-cap bar: 550 to 850, one third of seats for women
            y += 1
            bar_w = cw - 14
            d.rectangle([cx + 7, y, cx + 7 + bar_w * 550 // 850, y + 7], fill=LGRAY)
            d.rectangle([cx + 7, y, cx + 7 + bar_w // 3, y + 7], fill=TEAL)
            d.rectangle([cx + 7, y, cx + cw - 7, y + 7], outline=NAVY, width=1)
            y += 9
            d.text((cx + 7, y), "cap 550 to 850 seats • 33% women (teal)",
                   font=F(SANS_B, 11), fill=RED)
            y += 11
            d.text((cx + 7, y), "363-166; upper house votes Dec 3",
                   font=F(SANS_B, 11), fill=RED)
        else:
            y += 2
            for ln in wrap(d, detail, F(SANS_B, 12), cw - 14)[:2]:
                d.text((cx + 7, y), ln, font=F(SANS_B, 12), fill=RED)
                y += 13
        d.text((cx + 7, cy + chh - 12), src, font=F(SANS, 11), fill=GRAY)
    # also-list 14-46
    ay = 806
    d.text((8, ay), "ALSO REPORTED 3 DECEMBER", font=F(SANS_B, 14), fill=NAVY)
    d.text((330, ay + 1), "33 more dated stories, each with its outlet",
           font=F(SANS, 12), fill=GRAY)
    ay += 18
    col_x = [8, 348, 688]
    col_w = 328
    for ci in range(3):
        y = ay
        for n, txt, outlet in ALSO[ci * 11:(ci + 1) * 11]:
            d.text((col_x[ci], y), str(n), font=F(SANS_B, 12), fill=RED)
            ow = d.textlength(f"({outlet})", font=F(SANS, 11))
            avail = col_w - 24 - ow - 8
            while d.textlength(txt, font=F(SANS, 12)) > avail and " " in txt:
                txt = txt.rsplit(" ", 1)[0]
            d.text((col_x[ci] + 24, y), txt, font=F(SANS, 12), fill=INK)
            d.text((col_x[ci] + col_w - ow, y + 1), f"({outlet})",
                   font=F(SANS, 11), fill=GRAY)
            y += 13.2
    # date check
    dy = 973
    d.rectangle([8, dy, 1016, dy + 26], fill=(252, 240, 238), outline=RED, width=1)
    d.rectangle([8, dy, 110, dy + 26], fill=RED)
    d.text((16, dy + 6), "DATE CHECK", font=F(SANS_B, 12), fill=WHITE)
    d.text((118, dy + 2),
           "Left out, not 3 Dec: Caine dies 1 Dec • slopaganda 1 Dec • Schumer 1 Dec • "
           "Mexico quake 30 Nov • Spain vote 29 Nov • China space-weapon Oct",
           font=F(SANS, 11), fill=INK)
    d.text((118, dy + 14),
           "Voyager 18 Nov • Messi 27 Nov. Not yet: Rajya Sabha result, Trump signature, "
           "IPCC outcome. Dec 2 evening UTC is Dec 3 in Asia.",
           font=F(SANS, 11), fill=INK)
    # footer legend
    d.rectangle([0, 1002, 1024, 1024], fill=NAVY)
    foot = ("OFFICIAL authority's word  •  CONFIRMED 2+ outlets  •  REPORTED one outlet  •  "
            "CLAIM one side, unverified      scenes are drawings, not photos")
    d.text((10, 1007), foot, font=F(SANS_B, 11), fill=WHITE)
    return img


def main():
    img = build()
    quant = img.quantize(colors=256, method=Image.MEDIANCUT, dither=Image.NONE)
    out = os.path.join(HERE, "entry.png")
    quant.save(out, "PNG", optimize=True, compress_level=9)
    print(out, os.path.getsize(out))


if __name__ == "__main__":
    main()
