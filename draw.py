#!/usr/bin/env python3
"""Draw Thursday 3 December 2026 as a one-page broadsheet, v2 refresh.

Refresh of the 3 Dec morning entry with the day's final results:
Rajya Sabha tally, chess Game 8, Tashkent finals, yen close,
Trump's silence on the Epstein bill, and 3 Dec daytime stories
the morning build could not carry. Every figure is attributed
in the image; one-sided claims carry a CLAIM badge.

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
DARKRED = (140, 30, 32)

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
             "REPORTED": AMBER, "CLAIM": RED,
             "FORECAST": (90, 90, 110)}[status]
    font = F(SANS_B, 11)
    w = draw.textlength(status, font=font) + 12
    draw.rounded_rectangle([x, y, x + w, y + 16], radius=3, fill=color)
    draw.text((x + 6, y + 2), status, font=font, fill=WHITE)
    return w


def numcircle(draw, x, y, n, r=12):
    draw.ellipse([x, y, x + 2 * r, y + 2 * r], fill=RED, outline=WHITE, width=2)
    font = F(SANS_B, 14 if n < 10 else 12)
    w = draw.textlength(str(n), font=font)
    draw.text((x + r - w / 2, y + r - 8), str(n), font=font, fill=WHITE)


def stat_chip(draw, x1, y, text):
    font = F(SANS_B, 13)
    w = draw.textlength(text, font=font) + 14
    draw.rectangle([x1 - w, y, x1, y + 20], fill=RED)
    draw.text((x1 - w + 7, y + 3), text, font=font, fill=WHITE)


def flames(draw, cx, base, scale=1.0):
    s = scale
    tongues = [(-16, 0, -6, -34, 2, 0), (-6, 0, 2, -46, 10, 0),
               (4, 0, 12, -30, 18, 0)]
    for x0, y0, xm, ym, x1, y1 in tongues:
        draw.polygon([(cx + x0 * s, base + y0 * s),
                      (cx + xm * s, base + ym * s),
                      (cx + x1 * s, base + y1 * s)], fill=ORANGE)
    draw.polygon([(cx - 8 * s, base), (cx, base - 26 * s), (cx + 8 * s, base)],
                 fill=(255, 205, 80))
    draw.ellipse([cx - 13 * s, base - 58 * s, cx + 15 * s, base - 40 * s],
                 fill=(125, 130, 140))


def scene(draw, box, kind):
    """Flat scene per card, drawn large enough to read at a glance."""
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    skies = {"kyiv": (28, 36, 60), "train": (180, 205, 235),
             "thermo": (235, 220, 200), "dome": (250, 214, 140),
             "tanker": (250, 190, 110), "boat": (150, 200, 230),
             "tents": (140, 175, 210), "capitol": (185, 210, 240),
             "clipper": (12, 16, 40), "court": (200, 215, 200),
             "tower": (215, 190, 165), "seats": (225, 228, 235),
             "vial": (200, 230, 240), "quake": (215, 200, 180),
             "flood": (150, 190, 220), "candles": (32, 40, 62),
             "chip": (30, 40, 70), "tally": (200, 215, 200),
             "burned": (215, 190, 165)}
    draw.rectangle(box, fill=skies[kind])
    if kind == "kyiv":
        base = y0 + h * 0.82
        rng = random.Random(7)
        x = x0 + 6
        while x < x1 - 8:
            bw = rng.randint(20, 36)
            bh = rng.randint(int(h * 0.3), int(h * 0.68))
            draw.rectangle([x, base - bh, x + bw, base], fill=(16, 20, 32))
            for _ in range(5):
                wx = rng.randint(x + 3, x + bw - 5)
                wy = rng.randint(int(base - bh + 4), int(base - 7))
                draw.rectangle([wx, wy, wx + 3, wy + 4], fill=(255, 205, 110))
            x += bw + 4
        draw.rectangle([x0, base, x1, y1], fill=(10, 12, 20))
        flames(draw, x0 + w * 0.62, base, scale=1.0)
        flames(draw, x0 + w * 0.34, base, scale=0.6)
        # mall block hit on Thursday
        draw.rectangle([x0 + w * 0.78, base - h * 0.34, x0 + w * 0.96, base],
                       fill=(52, 58, 74))
        flames(draw, x0 + w * 0.87, base - h * 0.3, scale=0.55)
    elif kind == "train":
        draw.polygon([(x0, y0 + h * 0.55), (x0 + w * 0.3, y0 + h * 0.18),
                      (x0 + w * 0.55, y0 + h * 0.55)], fill=(110, 160, 110))
        draw.polygon([(x0 + w * 0.45, y0 + h * 0.55), (x0 + w * 0.72, y0 + h * 0.25),
                      (x0 + w, y0 + h * 0.55)], fill=(90, 145, 95))
        draw.ellipse([x0 + w * 0.84, y0 + h * 0.08, x0 + w * 0.94, y0 + h * 0.08 + 16],
                     fill=(255, 205, 80))
        ty = y0 + h * 0.58
        draw.rectangle([x0 + w * 0.06, ty, x0 + w * 0.3, ty + h * 0.2], fill=(35, 80, 55))
        for i in range(3):
            cx = x0 + w * (0.33 + i * 0.21)
            draw.rectangle([cx, ty + 2, cx + w * 0.18, ty + h * 0.2 - 2],
                           fill=(45, 110, 70))
            for j in range(3):
                draw.rectangle([cx + 4 + j * w * 0.05, ty + 6,
                                cx + 10 + j * w * 0.05, ty + 14], fill=(255, 240, 180))
        draw.rectangle([x0, ty + h * 0.22, x1, ty + h * 0.26], fill=(80, 80, 80))
        draw.rectangle([x0, y0 + h * 0.86, x1, y1], fill=(90, 140, 90))
        # flags: China + North Korea, abstract
        draw.rectangle([x0 + w * 0.08, y0 + 5, x0 + w * 0.2, y0 + h * 0.3], fill=RED)
        draw.ellipse([x0 + w * 0.11, y0 + 9, x0 + w * 0.15, y0 + 17], fill=GOLD)
        draw.rectangle([x0 + w * 0.24, y0 + 5, x0 + w * 0.36, y0 + h * 0.3], fill=WHITE)
        draw.rectangle([x0 + w * 0.24, y0 + h * 0.14, x0 + w * 0.36, y0 + h * 0.22],
                       fill=(35, 80, 170))
    elif kind == "thermo":
        # monthly bars rising past the 2C line
        base = y0 + h * 0.86
        vals = [0.42, 0.5, 0.47, 0.58, 0.63, 0.7, 0.78, 0.95]
        bw = w * 0.09
        for i, v in enumerate(vals):
            bx = x0 + w * 0.08 + i * (bw + 6)
            col = RED if i == len(vals) - 1 else ORANGE if i > 4 else (240, 190, 90)
            draw.rectangle([bx, base - h * v * 0.72, bx + bw, base], fill=col)
        ly = base - h * 0.66
        draw.line([x0 + 6, ly, x1 - 6, ly], fill=RED, width=2)
        draw.text((x1 - 46, ly - 14), "2C", font=F(SANS_B, 13), fill=RED)
        cx = x0 + w * 0.9
        draw.rounded_rectangle([cx - 6, y0 + 6, cx + 6, y0 + h * 0.8], radius=6,
                               fill=WHITE, outline=NAVY, width=2)
        draw.ellipse([cx - 10, y0 + h * 0.62, cx + 10, y0 + h * 0.62 + 16], fill=RED)
        draw.rectangle([cx - 3, y0 + h * 0.2, cx + 3, y0 + h * 0.8], fill=RED)
    elif kind == "dome":
        cx = x0 + w * 0.5
        base = y0 + h * 0.8
        draw.rectangle([x0 + w * 0.18, base - h * 0.3, x0 + w * 0.82, base],
                       fill=(225, 205, 170))
        draw.pieslice([cx - w * 0.17, base - h * 0.68, cx + w * 0.17, base - h * 0.26],
                      180, 360, fill=(180, 150, 105))
        draw.rectangle([cx - 2, base - h * 0.8, cx + 2, base - h * 0.64], fill=BROWN)
        for i in range(6):
            draw.rectangle([x0 + w * 0.25 + i * w * 0.09, base - h * 0.24,
                            x0 + w * 0.25 + i * w * 0.09 + 6, base - 3], fill=BROWN)
        draw.rectangle([x0, base, x1, y1], fill=(90, 140, 90))
        # hemicycle dots: every third teal
        for r in range(2):
            for i in range(9):
                px = x0 + w * 0.14 + i * w * 0.08
                py = y0 + h * 0.1 + r * 11
                col = TEAL if (i + r) % 3 == 0 else NAVY
                draw.ellipse([px, py, px + 7, py + 7], fill=col)
    elif kind == "tanker":
        draw.rectangle([x0, y0 + h * 0.62, x1, y1], fill=(25, 80, 130))
        draw.rectangle([x0 + w * 0.3, y0 + h * 0.42, x0 + w * 0.84, y0 + h * 0.62],
                       fill=(45, 45, 55))
        draw.rectangle([x0 + w * 0.74, y0 + h * 0.22, x0 + w * 0.82, y0 + h * 0.42],
                       fill=(200, 60, 50))
        mx, my = x0 + w * 0.24, y0 + h * 0.6
        draw.ellipse([mx - 8, my - 8, mx + 8, my + 8], fill=(30, 30, 35))
        for dx, dy in [(0, -13), (0, 13), (-13, 0), (13, 0), (-9, -9), (9, -9)]:
            draw.line([mx, my, mx + dx, my + dy], fill=(30, 30, 35), width=2)
        draw.polygon([(mx + 12, my - 5), (mx + 36, my - 22), (mx + 30, my + 3)],
                     fill=WHITE)
        draw.ellipse([x0 + w * 0.1, y0 + h * 0.2, x0 + w * 0.2, y0 + h * 0.34],
                     fill=(125, 130, 140))
    elif kind == "boat":
        draw.rectangle([x0, y0 + h * 0.55, x1, y1], fill=(20, 95, 150))
        for i in range(6):
            xx = x0 + 10 + i * w // 6
            draw.arc([xx, y0 + h * 0.68, xx + 32, y0 + h * 0.68 + 13], 180, 360,
                     fill=WHITE, width=2)
        bx, by = x0 + w * 0.28, y0 + h * 0.44
        draw.polygon([(bx, by), (bx + w * 0.42, by), (bx + w * 0.34, by + h * 0.2),
                      (bx + w * 0.07, by + h * 0.2)], fill=(245, 205, 95))
        draw.rectangle([bx + w * 0.15, by - h * 0.24, bx + w * 0.25, by], fill=RED)
        draw.ellipse([x0 + w * 0.8, y0 + h * 0.1, x0 + w * 0.9, y0 + h * 0.1 + 15],
                     fill=(255, 205, 80))
    elif kind == "tents":
        draw.rectangle([x0, y0 + h * 0.58, x1, y1], fill=(90, 110, 130))
        for i, tx in enumerate((0.1, 0.36, 0.62)):
            px = x0 + w * tx
            draw.polygon([(px, y0 + h * 0.64), (px + w * 0.12, y0 + h * 0.24),
                          (px + w * 0.24, y0 + h * 0.64)],
                         fill=(240, 235, 220) if i != 1 else (200, 215, 235))
        for i in range(5):
            xx = x0 + 8 + i * w // 5
            draw.arc([xx, y0 + h * 0.74, xx + 36, y0 + h * 0.74 + 13], 180, 360,
                     fill=WHITE, width=2)
        for i in range(7):
            xx = x0 + 12 + i * w // 7
            draw.line([xx, y0 + 4, xx - 4, y0 + h * 0.3], fill=(200, 220, 240), width=1)
    elif kind == "capitol":
        cx = x0 + w * 0.42
        base = y0 + h * 0.84
        draw.rectangle([x0 + w * 0.08, base - h * 0.32, x0 + w * 0.76, base],
                       fill=(245, 245, 248))
        draw.pieslice([cx - w * 0.13, base - h * 0.7, cx + w * 0.13, base - h * 0.3],
                      180, 360, fill=(210, 215, 225))
        draw.rectangle([cx - 2, base - h * 0.82, cx + 2, base - h * 0.66], fill=GRAY)
        for i in range(7):
            draw.rectangle([x0 + w * 0.14 + i * w * 0.085, base - h * 0.26,
                            x0 + w * 0.14 + i * w * 0.085 + 5, base - 3],
                           fill=(170, 178, 190))
        # archive box, seal cracked
        bx = x0 + w * 0.8
        draw.rectangle([bx, y0 + h * 0.5, bx + w * 0.16, y0 + h * 0.84],
                       fill=(160, 120, 70))
        draw.line([bx + 3, y0 + h * 0.56, bx + w * 0.08, y0 + h * 0.68,
                   bx + w * 0.13, y0 + h * 0.6], fill=(60, 40, 20), width=2)
    elif kind == "clipper":
        rng = random.Random(11)
        for _ in range(26):
            sx = rng.randint(x0 + 4, x1 - 4)
            sy = rng.randint(y0 + 4, y1 - 4)
            draw.rectangle([sx, sy, sx + 2, sy + 2], fill=(230, 235, 245))
        # Earth limb
        draw.pieslice([x0 - w * 0.2, y0 + h * 0.55, x0 + w * 0.75, y0 + h * 2.2],
                      270, 360, fill=(60, 110, 180))
        draw.arc([x0 - w * 0.2, y0 + h * 0.55, x0 + w * 0.75, y0 + h * 2.2],
                 270, 360, fill=(140, 190, 240), width=3)
        # spacecraft with big solar panels
        cx, cy = x0 + w * 0.62, y0 + h * 0.4
        draw.rectangle([cx - w * 0.3, cy - 7, cx - 8, cy + 7], fill=(70, 130, 200))
        draw.rectangle([cx + 8, cy - 7, cx + w * 0.3, cy + 7], fill=(70, 130, 200))
        draw.rectangle([cx - 8, cy - 10, cx + 8, cy + 10], fill=(230, 230, 235))
        draw.line([cx - w * 0.34, cy + h * 0.3, cx - 8, cy + 4], fill=(200, 210, 230),
                  width=2)
    elif kind == "court":
        draw.polygon([(x0 + w * 0.22, y0 + h * 0.3), (x0 + w * 0.5, y0 + h * 0.12),
                      (x0 + w * 0.78, y0 + h * 0.3)], fill=(90, 90, 100))
        draw.rectangle([x0 + w * 0.26, y0 + h * 0.3, x0 + w * 0.74, y0 + h * 0.78],
                       fill=(235, 232, 222))
        for i in range(5):
            draw.rectangle([x0 + w * 0.31 + i * w * 0.095, y0 + h * 0.38,
                            x0 + w * 0.31 + i * w * 0.095 + 7, y0 + h * 0.74],
                           fill=(180, 178, 168))
        # gavel block
        draw.rectangle([x0 + w * 0.8, y0 + h * 0.66, x0 + w * 0.94, y0 + h * 0.78],
                       fill=BROWN)
        draw.line([x0 + w * 0.87, y0 + h * 0.66, x0 + w * 0.94, y0 + h * 0.44],
                  fill=BROWN, width=4)
        draw.rectangle([x0, y0 + h * 0.82, x1, y1], fill=(120, 140, 120))
    elif kind == "tower":
        draw.rectangle([x0, y0 + h * 0.84, x1, y1], fill=(110, 95, 80))
        tx = x0 + w * 0.42
        draw.rectangle([tx, y0 + h * 0.14, tx + w * 0.2, y0 + h * 0.84],
                       fill=(200, 185, 165))
        for r in range(5):
            for c in range(2):
                draw.rectangle([tx + 6 + c * w * 0.09, y0 + h * 0.2 + r * h * 0.12,
                                tx + 14 + c * w * 0.09, y0 + h * 0.2 + r * h * 0.12 + 8],
                               fill=(120, 140, 160))
        draw.rectangle([x0 + w * 0.1, y0 + h * 0.4, x0 + w * 0.3, y0 + h * 0.84],
                       fill=(180, 165, 145))
        draw.rectangle([x0 + w * 0.7, y0 + h * 0.5, x0 + w * 0.9, y0 + h * 0.84],
                       fill=(180, 165, 145))
        # debris burst on tower face
        bx, by = tx + w * 0.1, y0 + h * 0.34
        for dx, dy in [(-16, -8), (14, -12), (18, 4), (-14, 8), (0, -18)]:
            draw.line([bx, by, bx + dx, by + dy], fill=ORANGE, width=3)
        draw.ellipse([bx - 6, by - 6, bx + 6, by + 6], fill=(255, 205, 80))
        draw.ellipse([bx - 20, by - 30, bx + 6, by - 12], fill=(125, 130, 140))
    elif kind == "seats":
        segs = [(48, NAVY), (46, RED), (19, TEAL), (7, GOLD)]
        bx = x0 + w * 0.08
        total = w * 0.84
        for val, col in segs:
            seg_w = total * val / 120
            draw.rectangle([bx, y0 + h * 0.32, bx + seg_w - 2, y0 + h * 0.66], fill=col)
            bx += seg_w
        mx = x0 + w * 0.08 + total * 61 / 120
        draw.rectangle([mx, y0 + h * 0.18, mx + 3, y0 + h * 0.78], fill=INK)
        draw.text((mx + 6, y0 + h * 0.06), "61 to govern", font=F(SANS_B, 11), fill=INK)
        draw.rectangle([x0, y0 + h * 0.84, x1, y1], fill=(200, 205, 215))
    elif kind == "vial":
        vx = x0 + w * 0.44
        draw.rounded_rectangle([vx, y0 + h * 0.2, vx + w * 0.13, y0 + h * 0.86],
                               radius=5, fill=(210, 238, 248), outline=NAVY, width=2)
        draw.rectangle([vx + w * 0.02, y0 + h * 0.08, vx + w * 0.11, y0 + h * 0.2],
                       fill=RED)
        draw.rectangle([vx + 3, y0 + h * 0.46, vx + w * 0.13 - 3, y0 + h * 0.64],
                       fill=WHITE)
        for cx, cy, r in [(0.2, 0.32, 10), (0.74, 0.3, 13), (0.82, 0.66, 9), (0.16, 0.68, 8)]:
            draw.ellipse([x0 + w * cx - r, y0 + h * cy - r, x0 + w * cx + r,
                          y0 + h * cy + r], outline=TEAL, width=2)
        draw.arc([x0 + w * 0.12, y0 + h * 0.14, x0 + w * 0.88, y0 + h * 0.9],
                 30, 330, fill=TEAL, width=2)
    elif kind == "quake":
        draw.rectangle([x0, y0 + h * 0.66, x1, y1], fill=(120, 105, 85))
        for i, hx in enumerate((0.12, 0.4, 0.68)):
            px = x0 + w * hx
            draw.rectangle([px, y0 + h * 0.4, px + w * 0.2, y0 + h * 0.66],
                           fill=(225, 210, 185))
            draw.polygon([(px - 3, y0 + h * 0.4), (px + w * 0.1, y0 + h * 0.24),
                          (px + w * 0.2 + 3, y0 + h * 0.4)], fill=(170, 90, 70))
        # crack + seismograph line
        pts = [(x0 + 6, y0 + h * 0.8), (x0 + w * 0.3, y0 + h * 0.86),
               (x0 + w * 0.45, y0 + h * 0.74), (x0 + w * 0.6, y0 + h * 0.9),
               (x0 + w * 0.75, y0 + h * 0.78), (x1 - 6, y0 + h * 0.84)]
        draw.line(pts, fill=RED, width=3)
    elif kind == "flood":
        draw.rectangle([x0, y0 + h * 0.5, x1, y1], fill=(40, 110, 160))
        for i, hx in enumerate((0.1, 0.38, 0.66)):
            px = x0 + w * hx
            draw.rectangle([px, y0 + h * 0.3, px + w * 0.2, y0 + h * 0.56],
                           fill=(225, 210, 185))
            draw.polygon([(px - 3, y0 + h * 0.3), (px + w * 0.1, y0 + h * 0.14),
                          (px + w * 0.2 + 3, y0 + h * 0.3)], fill=(170, 90, 70))
        for i in range(5):
            xx = x0 + 8 + i * w // 5
            draw.arc([xx, y0 + h * 0.66, xx + 36, y0 + h * 0.66 + 13], 180, 360,
                     fill=WHITE, width=2)
    elif kind == "candles":
        for i in range(5):
            bx = x0 + 14 + i * (w - 28) // 5
            bh = h * (0.36 + 0.1 * ((i * 7) % 3))
            draw.rectangle([bx, y1 - bh - 4, bx + 26, y1 - 4], fill=(70, 82, 108))
        draw.rectangle([x0 + w * 0.47, y0 + 4, x0 + w * 0.47 + 3, y0 + h * 0.42],
                       fill=WHITE)
        draw.rectangle([x0 + w * 0.47 + 3, y0 + h * 0.15, x0 + w * 0.47 + 22,
                        y0 + h * 0.32], fill=(70, 100, 170))
        for cx in (0.2, 0.5, 0.8):
            fx = x0 + w * cx
            draw.rectangle([fx - 3, y1 - 16, fx + 3, y1 - 4], fill=(245, 240, 225))
            draw.polygon([(fx - 3, y1 - 16), (fx, y1 - 26), (fx + 3, y1 - 16)],
                         fill=(255, 195, 70))
    elif kind == "chip":
        cx, cy = x0 + w * 0.5, y0 + h * 0.5
        s = h * 0.3
        draw.rectangle([cx - s, cy - s, cx + s, cy + s], fill=(20, 60, 40),
                       outline=(90, 220, 160), width=2)
        draw.rectangle([cx - s * 0.5, cy - s * 0.5, cx + s * 0.5, cy + s * 0.5],
                       fill=(16, 40, 30), outline=(90, 220, 160), width=1)
        for i in range(5):
            px = cx - s + 6 + i * (2 * s - 12) / 4
            draw.line([px, cy - s, px, cy - s - 9], fill=(200, 210, 220), width=2)
            draw.line([px, cy + s, px, cy + s + 9], fill=(200, 210, 220), width=2)
        # question marks of a grilling
        draw.text((x0 + w * 0.12, y0 + h * 0.14), "?", font=F(SANS_B, 26),
                  fill=(255, 205, 80))
        draw.text((x0 + w * 0.82, y0 + h * 0.6), "?", font=F(SANS_B, 26),
                  fill=(255, 205, 80))
    elif kind == "tally":
        draw.polygon([(x0 + w * 0.3, y0 + h * 0.22), (x0 + w * 0.5, y0 + h * 0.06),
                      (x0 + w * 0.7, y0 + h * 0.22)], fill=BROWN)
        draw.rectangle([x0 + w * 0.34, y0 + h * 0.22, x0 + w * 0.66, y0 + h * 0.52],
                       fill=(225, 205, 170))
        bw = int(w * 0.76)
        draw.rectangle([x0 + w * 0.12, y0 + h * 0.64, x0 + w * 0.12 + bw * 81 // 106,
                        y0 + h * 0.82], fill=RED)
        draw.rectangle([x0 + w * 0.12 + bw * 81 // 106, y0 + h * 0.64,
                        x0 + w * 0.88, y0 + h * 0.82], fill=TEAL)
    elif kind == "burned":
        draw.rectangle([x0, y0 + h * 0.68, x1, y1], fill=(90, 80, 70))
        for i, hx in enumerate((0.14, 0.42, 0.7)):
            px = x0 + w * hx
            draw.rectangle([px, y0 + h * 0.38, px + w * 0.2, y0 + h * 0.68],
                           fill=(60, 52, 48))
            draw.polygon([(px - 3, y0 + h * 0.38), (px + w * 0.1, y0 + h * 0.2),
                          (px + w * 0.2 + 3, y0 + h * 0.38)], fill=(45, 38, 34))
            draw.ellipse([px + w * 0.04, y0 + h * 0.06, px + w * 0.16, y0 + h * 0.2],
                         fill=(130, 125, 120))
        flames(draw, x0 + w * 0.52, y0 + h * 0.68, scale=0.6)


def world_map(draw, box, pins):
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
    for n, (px, py) in pins.items():
        cx, cy = x0 + px * w, y0 + py * h
        r = 8
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED, outline=WHITE, width=1)
        font = F(SANS_B, 9 if n < 10 else 8)
        tw = draw.textlength(str(n), font=font)
        draw.text((cx - tw / 2, cy - 5), str(n), font=font, fill=WHITE)


# (n, status, scene, region-field, headline, detail, why-or-None, source, chip)
HEROES = [
    (1, "REPORTED", "kyiv", "UKRAINE • WAR",
     "Russia hits Kyiv mall on third day of strikes",
     "Oasis mall hit 06:50 UTC Thu, at least 4 killed. Wed toll at least 24, interior minister says.",
     "Kyiv counts 13 dead in 2 days, mayor says; NATO warns the war may spread.",
     "Reuters • BBC • AP", "4+ KILLED THU"),
    (2, "CONFIRMED", "train", "CHINA • NORTH KOREA",
     "Kim ends first China state visit since 1982",
     "Left Tianjin Thu after talks with Xi; ties pledged to a 'new higher stage'.",
     "Closer Beijing-Pyongyang ties; no denuclearisation in either readout.",
     "KCNA • Reuters • AP", "FIRST SINCE 1982"),
    (3, "CONFIRMED", "thermo", "GLOBAL • CLIMATE",
     "November first month above 2C",
     "Preliminary Copernicus data: 2.05C over 1850-1900; 28 Nov peaked at 2.30C.",
     "One month past 2C is not the long-term Paris limit, scientists stress.",
     "AP • Copernicus", "+2.05C"),
]

CARDS = [
    (4, "CONFIRMED", "dome", "INDIA • PARLIAMENT",
     "Parliament backs women's quota expansion",
     "Rajya Sabha 177-65 Thu; 850-seat cap, 33% women. States must ratify next.",
     None, "PTI • Reuters", "177-65"),
    (5, "CLAIM", "tanker", "GULF • ENERGY",
     "Brent settles $92.94; mine claims unproven",
     "Iran claims more tanker mines, no ship named. Glasgow hit by projectile Dec 2, UKMTO says.",
     None, "Reuters • Dow Jones", "$92.94"),
    (6, "REPORTED", "boat", "AFRICA • MIGRATION",
     "Over 100 feared dead off Mauritania",
     "176 reached Nouadhibou; only 4 deaths recorded, toll unverified, IOM says.",
     None, "IOM • BBC", "100+ FEARED"),
    (7, "REPORTED", "tents", "MIDDLE EAST • HUMANITARIAN",
     "Gaza flood drowns boy, swamps 67 camps",
     "5-year-old died Wed; 4,902 families hit, officials say. Nasser emergency halted.",
     None, "BBC • Reuters", "67 CAMPS"),
    (8, "CONFIRMED", "capitol", "UNITED STATES • LAW",
     "Epstein files bill awaits Trump",
     "Senate passed it unanimously Wed; no signature or veto Thu. House 419-4.",
     None, "NPR • USA TODAY", "419-4"),
    (9, "CONFIRMED", "clipper", "SPACE • SCIENCE",
     "Europa Clipper skims past Earth",
     "Closest approach 20:14 UTC Thu, ~3,200 km west of Africa; Jupiter in 2030.",
     None, "NASA • JPL", "20:14 UTC"),
    (10, "OFFICIAL", "court", "SOUTH KOREA • JUSTICE",
     "Court upholds Kim Keon Hee 5-year term",
     "Supreme Court finalises 5-year term for gifts for favours, atop earlier 4.",
     None, "Yonhap • Reuters", "5 YEARS"),
    (11, "REPORTED", "tower", "SAUDI ARABIA • SECURITY",
     "Houthi missile debris hits Riyadh tower",
     "Intercepted over the capital Thu; an office block is hit, 4 injured.",
     None, "SPA • Reuters", "4 INJURED"),
    (12, "REPORTED", "seats", "ISRAEL • POLITICS",
     "Eisenkot's path narrows, then reopens",
     "48-seat bloc courts UTJ and Ra'am; mandate deadline Dec 6.",
     None, "Reuters", "48 SEATS"),
    (13, "REPORTED", "vial", "CONGO • HEALTH",
     "Bundibugyo Ebola vaccine trial under way",
     "ChAdOx1 doses began Nov 30 in Bunia; DRC 12,484 cases, 6,162 dead Dec 1.",
     None, "CEPI • INSP", "6,162 DEAD"),
]

ALSO = [
    (14, "Geneva chess: Sindarov 5-3 Gukesh", "Chess.com"),
    (15, "Tashkent: 4 Indian boxing silvers", "PTI"),
    (16, "Tokyo: yen closes 161.03", "Reuters"),
    (17, "Huang grilled 12h on China chips", "CNBC"),
    (18, "Sri Lanka floods: 355 dead", "AFP"),
    (19, "Nepal: 3,915 declared dead", "Newsday"),
    (20, "Mackay: M5.3 quake, homes cracked", "ABC"),
    (21, "Sudan: UN warns 19m hungry", "UN"),
    (22, "Papua unrest kills at least 17", "AP"),
    (23, "Bougainville: Toroama fights on", "Reuters"),
    (24, "World mourns Buffett, 96", "BBC"),
    (25, "Beirut: Hezbollah case protests", "Reuters"),
    (26, "California floods: 1 dead, 1 missing", "AP"),
    (27, "Tijuana: 2 bodies found Thu", "Reuters"),
    (28, "Pope condemns church attacks", "CNN"),
    (29, "UN: likely war crimes in Lebanon", "Reuters"),
    (30, "NATO warns war may spread", "AP"),
    (31, "Measles cases reach 1,771", "Reuters"),
    (32, "London: 2 held over Iran help", "Reuters"),
    (33, "Feijo seeks Vox pact", "Reuters"),
    (34, "Court split on AR-15 bans", "AP"),
    (35, "Canada: suspected AI cyberattack", "BBC"),
    (36, "Ford recalls ~800,000 SUVs", "Reuters"),
    (37, "FAA grilled over ground stop", "CNN"),
    (38, "US threatens FAO funding", "Reuters"),
    (39, "Chile fines runners, geoglyph", "Reuters"),
    (40, "Brazil economy shrinks 0.4%", "Reuters"),
    (41, "US jobless claims fall to 181k", "Reuters"),
    (42, "UNESCO lists Chud Thai", "CNN"),
    (43, "Bangui fire injures migrants", "CNN"),
    (44, "41 elephants die in Kalahari", "AFP"),
    (45, "Cape Town: 122 bodies probe", "Cape Times"),
    (46, "Gaia maps 2.8bn objects", "ESA"),
]

NUMBERS = [
    ("24+", "killed Wed; 4+ more Thu"),
    ("177-65", "Rajya Sabha backs quota bills"),
    ("2.05C", "November above pre-industrial"),
    ("20:14", "UTC Clipper passes Earth"),
    ("$92.94", "Brent settle Thu, down 2.5%"),
    ("5-3", "Sindarov leads Gukesh"),
]

PINS = {1: (0.53, 0.24), 2: (0.79, 0.29), 3: (0.96, 0.42), 4: (0.68, 0.42),
        5: (0.615, 0.375), 6: (0.43, 0.47), 7: (0.575, 0.34), 8: (0.22, 0.33),
        9: (0.5, 0.62), 10: (0.83, 0.31), 11: (0.6, 0.44), 12: (0.585, 0.38),
        13: (0.54, 0.54)}


def hero_card(d, box, item):
    n, status, kind, region, head, detail, why, src, chip = item
    x0, y0, x1, y1 = box
    w = x1 - x0
    d.rectangle(box, fill=WHITE, outline=NAVY, width=2)
    scene(d, (x0 + 1, y0 + 1, x1 - 1, y0 + 88), kind)
    numcircle(d, x0 + 7, y0 + 7, n)
    stat_chip(d, x1 - 1, y0 + 68, chip)
    y = y0 + 93
    d.text((x0 + 8, y), region, font=F(SANS_B, 12), fill=RED)
    y += 15
    for ln in wrap(d, head, F(SERIF_B, 21), w - 16)[:2]:
        d.text((x0 + 8, y), ln, font=F(SERIF_B, 21), fill=INK)
        y += 22
    for ln in wrap(d, detail, F(SANS, 12), w - 16)[:3]:
        d.text((x0 + 8, y), ln, font=F(SANS, 12), fill=INK)
        y += 13
    d.text((x0 + 8, y + 1), "WHY IT MATTERS", font=F(SANS_B, 11), fill=RED)
    y += 14
    for ln in wrap(d, why, F(SANS, 11.5), w - 16)[:2]:
        d.text((x0 + 8, y), ln, font=F(SANS, 11.5), fill=INK)
        y += 12.5
    d.text((x0 + 8, y1 - 19), src, font=F(SANS_B, 11), fill=GRAY)
    badge(d, x1 - 96, y1 - 20, status)


def small_card(d, box, item):
    n, status, kind, region, head, detail, why, src, chip = item
    x0, y0, x1, y1 = box
    w = x1 - x0
    d.rectangle(box, fill=WHITE, outline=NAVY, width=1)
    scene(d, (x0 + 1, y0 + 1, x1 - 1, y0 + 62), kind)
    numcircle(d, x0 + 5, y0 + 5, n, r=11)
    stat_chip(d, x1 - 1, y0 + 43, chip)
    y = y0 + 66
    d.text((x0 + 7, y), region, font=F(SANS_B, 10), fill=RED)
    y += 12
    size = 19
    lines = wrap(d, head, F(SERIF_B, size), w - 14)
    while len(lines) > 2 and size > 15:
        size -= 1
        lines = wrap(d, head, F(SERIF_B, size), w - 14)
    for ln in lines[:2]:
        d.text((x0 + 7, y), ln, font=F(SERIF_B, size), fill=INK)
        y += size + 1
    y += 1
    for ln in wrap(d, detail, F(SANS, 11.5), w - 14)[:3]:
        d.text((x0 + 7, y), ln, font=F(SANS, 11.5), fill=INK)
        y += 12.5
    d.text((x0 + 7, y1 - 16), src, font=F(SANS_B, 10), fill=GRAY)
    badge(d, x1 - 92, y1 - 17, status)


def build():
    img = Image.new("RGB", (1024, 1024), CREAM)
    d = ImageDraw.Draw(img)
    # masthead
    d.rectangle([0, 0, 1024, 26], fill=NAVY)
    d.text((10, 5), "THE WORLD IN ONE DAY", font=F(SANS_B, 13), fill=(255, 205, 80))
    claim = "46 STORIES • 18 REGIONS • SOURCES ON EVERY STORY • TIMES UTC"
    d.text((1014 - d.textlength(claim, font=F(SANS_B, 12)), 6), claim,
           font=F(SANS_B, 12), fill=WHITE)
    title = "Thursday 3 December 2026"
    font = F(SERIF_B, 56)
    d.text(((1024 - d.textlength(title, font=font)) / 2, 28), title, font=font, fill=NAVY)
    sub = "Kyiv mall hit on third day of strikes • India backs women's quota 177-65 • November past 2C"
    font = F(SERIF_BI, 17)
    d.text(((1024 - d.textlength(sub, font=font)) / 2, 86), sub, font=font, fill=RED)
    # numbers strip
    d.rectangle([8, 108, 1016, 154], fill=NAVY)
    d.text((14, 116), "THURSDAY", font=F(SANS_B, 12), fill=(255, 205, 80))
    d.text((14, 131), "IN NUMBERS", font=F(SANS_B, 12), fill=(255, 205, 80))
    x = 108
    for val, lab in NUMBERS:
        d.text((x, 111), val, font=F(BLACK, 21), fill=WHITE)
        for i, ln in enumerate(wrap(d, lab, F(SANS, 9.5), 140)[:2]):
            d.text((x, 134 + i * 10), ln, font=F(SANS, 9.5), fill=(205, 214, 228))
        x += 152
    # heroes
    hero_w = 332
    for i, item in enumerate(HEROES):
        hx = 8 + i * (hero_w + 6)
        hero_card(d, (hx, 160, hx + hero_w, 406), item)
    # cards row 1: 4-8, row 2: 9-13
    cw = 198
    for i, item in enumerate(CARDS[:5]):
        cx = 8 + i * (cw + 5)
        small_card(d, (cx, 412, cx + cw, 584), item)
    for i, item in enumerate(CARDS[5:]):
        cx = 8 + i * (cw + 5)
        small_card(d, (cx, 590, cx + cw, 762), item)
    # map + also-list
    d.rectangle([8, 768, 268, 942], fill=WHITE, outline=NAVY, width=1)
    d.text((16, 774), "WHERE IT HAPPENED", font=F(SANS_B, 13), fill=NAVY)
    d.text((204, 776), "PINS 1-13", font=F(SANS, 10), fill=GRAY)
    world_map(d, (16, 794, 260, 900), PINS)
    d.text((16, 904), "3 is global climate; 9 flew past Earth Thu.",
           font=F(SANS, 10.5), fill=INK)
    d.text((16, 918), "Pins mark each pictured story.", font=F(SANS, 10.5), fill=INK)
    d.text((16, 932), "13 mapped • 18 regions in all", font=F(SANS, 10), fill=GRAY)
    d.text((276, 774), "ALSO ON THURSDAY 3 DECEMBER", font=F(SANS_B, 14), fill=NAVY)
    d.text((966, 776), "33 MORE", font=F(SANS, 11), fill=GRAY)
    col_x = [276, 524, 772]
    col_w = 240
    per = 11
    for ci in range(3):
        y = 794
        for n, txt, outlet in ALSO[ci * per:(ci + 1) * per]:
            d.text((col_x[ci], y), str(n), font=F(SANS_B, 11.5), fill=RED)
            ow = d.textlength(outlet, font=F(SANS, 10))
            avail = col_w - 22 - ow - 6
            t = txt
            while d.textlength(t, font=F(SANS, 11.5)) > avail and " " in t:
                t = t.rsplit(" ", 1)[0]
            d.text((col_x[ci] + 22, y), t, font=F(SANS, 11.5), fill=INK)
            d.text((col_x[ci] + col_w - ow, y + 1), outlet, font=F(SANS, 10), fill=GRAY)
            y += 13.4
    # date check
    dy = 948
    d.rectangle([8, dy, 1016, dy + 40], fill=(252, 240, 238), outline=RED, width=1)
    d.text((16, dy + 4), "DATE CHECK — NOT 3 DECEMBER:", font=F(SANS_B, 12), fill=RED)
    d.text((16, dy + 19),
           "Buffett died 1 Dec (tributes 3 Dec) • Spain voted 29 Nov • Caine died 1 Dec • Mexico quake 30 Nov • "
           "Voyager 18 Nov • Messi 27 Nov • IPCC outcome unannounced at press time.",
           font=F(SANS, 11), fill=INK)
    d.rectangle([0, 992, 1024, 1024], fill=NAVY)
    d.text((10, 995),
           "Every story above happened or was first reported on Thursday 3 December 2026 (any time zone). Scenes are drawn, not photographs.",
           font=F(SANS_B, 10), fill=WHITE)
    d.text((10, 1009),
           "CONFIRMED 2+ outlets • REPORTED toll still moving • CLAIM one side, unverified",
           font=F(SANS_B, 10), fill=WHITE)
    return img


def main():
    img = build()
    quant = img.quantize(colors=256, method=Image.MEDIANCUT, dither=Image.NONE)
    out = os.path.join(HERE, "entry.png")
    quant.save(out, "PNG", optimize=True, compress_level=9)
    print(out, os.path.getsize(out))


if __name__ == "__main__":
    main()
