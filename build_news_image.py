#!/usr/bin/env python3
"""build_news_image.py — news-image-20261206 v1 (fresh, this session).

Builds the 1024x1024 front page "THE WORLD IN ONE DAY — Sunday 6 December
2026": 30 stories, 13 flat-drawn scenes (3 heroes + 10 small), world map with
numbered pins, ALSO ON list, DATE CHECK strip, HOW SURE legend.

Session: 6 Dec 2026, started 07:15 WIB (00:15 UTC) — inside the competition
window (opened 07:00 WIB / 00:00 UTC, deadline 8 Dec 07:00 WIB).
All dates verified live against sources during this session; see VERIFIKASI.md.

Deterministic: no clock, no randomness, no network at render time.
Run: python3 build_news_image.py  -> news-image-20261206.png (+ _300px.png)
"""
import hashlib
import sys
from dataclasses import dataclass, field

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, ".")
from worldmap import draw_map  # noqa: E402

OUT = "news-image-20261206.png"
OUT300 = "news-image-20261206_300px.png"

# ---------------------------------------------------------------- palette
NAVY = (16, 29, 56)
NAVY2 = (24, 44, 84)
GOLD = (232, 182, 76)
SKY = (95, 179, 232)
RED = (192, 57, 43)
INK = (26, 26, 26)
GRAY = (107, 114, 128)
FAINT = (216, 221, 227)
PAPER = (255, 255, 255)
CREAM = (250, 248, 243)
PINK = (253, 236, 234)
DARKRED = (140, 30, 22)
GREEN = (30, 142, 79)
OFFBLUE = (31, 58, 95)
REPBLUE = (91, 122, 153)
PURPLE = (123, 75, 196)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


F = {
    "kick": font("DejaVuSans-Bold.ttf", 15),
    "date": font("DejaVuSerif-Bold.ttf", 46),
    "big30": font("DejaVuSans-Bold.ttf", 56),
    "big30cap": font("DejaVuSans-Bold.ttf", 15),
    "subline": font("DejaVuSans.ttf", 13),
    "subhead": font("DejaVuSans-Bold.ttf", 16),
    "num": font("DejaVuSans-Bold.ttf", 26),
    "numcap": font("DejaVuSans.ttf", 11),
    "badge": font("DejaVuSans-Bold.ttf", 12),
    "badge_s": font("DejaVuSans-Bold.ttf", 10),
    "cat": font("DejaVuSans-Bold.ttf", 13),
    "cat_s": font("DejaVuSans-Bold.ttf", 10),
    "head": font("DejaVuSans-Bold.ttf", 20),
    "head_s": font("DejaVuSans-Bold.ttf", 13),
    "dek": font("DejaVuSans.ttf", 13),
    "dek_s": font("DejaVuSans.ttf", 11),
    "src": font("DejaVuSans.ttf", 11),
    "src_s": font("DejaVuSans.ttf", 10),
    "chip": font("DejaVuSans-Bold.ttf", 10),
    "also_h": font("DejaVuSans-Bold.ttf", 14),
    "also_d": font("DejaVuSans.ttf", 11),
    "also_r": font("DejaVuSans-Bold.ttf", 11),
    "also_t": font("DejaVuSans.ttf", 12),
    "dc": font("DejaVuSans-Bold.ttf", 14),
    "foot": font("DejaVuSans.ttf", 13),
    "foot2": font("DejaVuSans.ttf", 12),
    "foot3": font("DejaVuSans.ttf", 10),
    "pin": font("DejaVuSans-Bold.ttf", 11),
    "pin_s": font("DejaVuSans-Bold.ttf", 9),
    "map_h": font("DejaVuSans-Bold.ttf", 13),
}

# ---------------------------------------------------------------- data
CHIP_FILL = {
    "CONFIRMED": GREEN,
    "OFFICIAL": OFFBLUE,
    "REPORTED": REPBLUE,
    "CLAIM": RED,
    "TODAY": PURPLE,
}

CAT_COLOR = {
    "DIPLOMACY": (31, 95, 168),
    "ELECTION": (123, 75, 196),
    "SPORT": (15, 122, 77),
    "CHESS": (107, 79, 161),
    "ASIA": (179, 84, 30),
    "USA": (138, 47, 47),
    "IRAN": (176, 48, 48),
    "YEMEN": (138, 109, 29),
    "UKRAINE": (47, 111, 176),
    "LEBANON": (31, 122, 92),
    "VENEZUELA": (163, 61, 122),
    "EUROPE": (74, 111, 165),
}


@dataclass
class Scene:
    num: int
    key: str
    badge: str
    cat: str
    headline: str
    dek: str
    source: str
    day: str          # printed date label, e.g. "6 Dec"
    chip: str


SCENES = [
    Scene(1, "doha", "126 NATIONS", "DIPLOMACY",
          "Doha Forum's day two: rebuilding trust",
          "Day two in Doha: 126 nations talk trust; panels on Yemen, Libya, AI.",
          "QNA", "6 Dec", "OFFICIAL"),
    Scene(2, "cyprus", "50 SEATS", "ELECTION",
          "Northern Cyprus votes today",
          "227,642 voters pick a 50-seat parliament; CTP tipped as polls run 08:00\u201318:00.",
          "Anadolu", "6 Dec", "REPORTED"),
    Scene(3, "f1", "1:23.956", "SPORT",
          "Hadjar on pole for season finale",
          "Maiden pole for the rookie; champion Antonelli beside him, race 17:00.",
          "Formula 1", "6 Dec", "OFFICIAL"),
    Scene(4, "chess", "GAME 10", "CHESS",
          "Gukesh must win today",
          "Game 10, 15:00 CET: champion trails 3.5\u20135.5, five left.",
          "Chess.com", "6 Dec", "OFFICIAL"),
    Scene(5, "quake", "M4.6", "ASIA",
          "Quake rattles Amami islands",
          "M4.6 off Tatsugo at 05:28 local; no tsunami warning.",
          "USGS", "6 Dec", "OFFICIAL"),
    Scene(6, "forthood", "1:17 PM CT", "USA",
          "Hasan executed by firing squad",
          "First US military execution since 1961; 55 watched.",
          "Army / CNN", "5 Dec", "CONFIRMED"),
    Scene(7, "tankers", "UNVERIFIED", "IRAN",
          "IRGC: five tankers ablaze",
          "IRGC claims five tankers ablaze; no ships named.",
          "Press TV", "5 Dec", "CLAIM"),
    Scene(8, "farasan", "NO DEAD", "YEMEN",
          "Missile hits Red Sea port",
          "Houthi missile hits Farasan pier; response vowed.",
          "Reuters", "5 Dec", "CONFIRMED"),
    Scene(9, "kyiv", "2 DEAD", "UKRAINE",
          "Russia pummels Kyiv overnight",
          "Missiles kill 2, hurt 17; Kaniv dam, TV HQ hit.",
          "Reuters", "5 Dec", "CONFIRMED"),
    Scene(10, "beirut", "80+ HURT", "LEBANON",
          "Qassem vows endless protests",
          "Hezbollah protests enter day six; PM warns on roads.",
          "Reuters", "5 Dec", "CONFIRMED"),
    Scene(11, "znpp", "POWER BACK", "UKRAINE",
          "Ceasefire restores nuclear plant power",
          "Ninth IAEA truce restores Zaporizhzhia power at 17:46.",
          "IAEA", "5 Dec", "OFFICIAL"),
    Scene(12, "machado", "NO INJURIES", "VENEZUELA",
          "Stones thrown at Machado convoy",
          "First threat since her October return; no injuries.",
          "Reuters", "5 Dec", "CONFIRMED"),
    Scene(13, "greece", "3 HRS DOWN", "EUROPE",
          "Greece tax site offline after hack",
          "myAADE down ~3 hours; N. Korea link doubted.",
          "BBC", "5 Dec", "REPORTED"),
]

# (printed day, region, region colour, headline)
ALSO_ON = [
    ("6 Dec", "GAMBIA", (31, 122, 92), "Gambia count: results due tonight"),
    ("5 Dec", "UK", (74, 111, 165), "King, Queen unveil Christmas card"),
    ("5 Dec", "INDONESIA", (179, 84, 30), "New Asia Forum: $194B pipeline"),
    ("5 Dec", "USA", (138, 47, 47), "Nvidia delays 10-Q; cites control flaws"),
    ("5 Dec", "USA", (138, 47, 47), "Trump names Waltz press secretary"),
    ("5 Dec", "CHINA", (176, 48, 48), "Tianwen-2 samples Kamo'oalewa"),
    ("5 Dec", "HEALTH", (15, 122, 77), "$40 HIV drug reaches Zambia first"),
    ("5 Dec", "TECH", (107, 79, 161), "Cognition raises $3B at $78B value"),
    ("5 Dec", "TECH", (107, 79, 161), "Alibaba opens Qwen4 with 1M context"),
    ("5 Dec", "SWITZERLAND", (74, 111, 165), "WEF offers Lagarde the chair"),
    ("6 Dec", "INDIA", (179, 84, 30), "Modi opens police chiefs' meet"),
    ("6 Dec", "VIETNAM", (176, 48, 48), "Czech PM Babis visits Vietnam"),
    ("6 Dec", "AUSTRALIA", (15, 122, 77), "Bondi 'We Are One' concert"),
    ("5 Dec", "PAKISTAN", (31, 122, 92), "Reko Diq attack: 8 killed"),
    ("5 Dec", "AUSTRALIA", (15, 122, 77), "Sydney cools after 41\u00b0C peak"),
    ("5 Dec", "S. AFRICA", (138, 109, 29), "Blitzboks into Cape Town semis"),
    ("5 Dec", "JAPAN", (176, 48, 48), "JMA warns of heavy rain, lightning"),
]

NUMBERS = [
    ("126", "nations at Doha Forum"),
    ("5", "tankers ablaze off Hormuz"),
    ("2", "killed in Kyiv strikes"),
    ("80+", "hurt in Beirut protests"),
    ("227,642", "voters in N. Cyprus"),
    ("1:23.956", "Hadjar pole, Abu Dhabi"),
]

SUBHEAD = "Doha talks, day two \u00b7 N. Cyprus votes \u00b7 Hadjar on pole \u00b7 Hasan executed"

DATE_CHECK_LINES = [
    "DATE CHECK \u2014 NOT 6 DEC, LEFT OUT: F-16 down at Hormuz (4 Dec) \u00b7 Fujian tunnel fire, 26 dead (4 Dec)",
    "KL Rahul named ODI vice-captain (4 Dec) \u00b7 Henna joins UNESCO list (3 Dec) \u00b7 Spain vote: PP + Vox majority (30 Nov)",
]

# ---------------------------------------------------------------- text utils
OVERFLOWS = []


def wrap(draw, text, fnt, max_w):
    """Greedy wrap; returns list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit(draw, text, fnt, max_w, max_lines, where):
    """Wrap and record overflow if it needs more than max_lines."""
    lines = wrap(draw, text, fnt, max_w)
    if len(lines) > max_lines:
        OVERFLOWS.append("%s: %d lines needed (max %d): %r" % (where, len(lines), max_lines, text))
        lines = lines[:max_lines]
    return lines


def chip(draw, x_right, y, label):
    fnt = F["chip"]
    w = draw.textlength(label, font=fnt) + 12
    h = 15
    draw.rounded_rectangle([x_right - w, y, x_right, y + h], radius=3,
                           fill=CHIP_FILL[label])
    draw.text((x_right - w + 6, y + 2.5), label, font=fnt, fill=PAPER)
    return w


def badge(draw, x, y, label, fnt_key="badge"):
    fnt = F[fnt_key]
    w = draw.textlength(label, font=fnt) + 12
    h = 19 if fnt_key == "badge" else 16
    draw.rounded_rectangle([x, y, x + w, y + h], radius=3, fill=RED)
    draw.text((x + 6, y + 3.5 if fnt_key == "badge" else y + 2.5), label,
              font=fnt, fill=PAPER)


# ---------------------------------------------------------------- flat scenes
def _sky(d, box, top, mid, bot):
    x0, y0, x1, y1 = box
    h3 = (y1 - y0) // 3
    d.rectangle([x0, y0, x1, y0 + h3], fill=top)
    d.rectangle([x0, y0 + h3, x1, y0 + 2 * h3], fill=mid)
    d.rectangle([x0, y0 + 2 * h3, x1, y1], fill=bot)


def _sun(d, box, fx, fy, fr, color=GOLD):
    x0, y0, x1, y1 = box
    w = x1 - x0
    cx, cy, r = x0 + fx * w, y0 + fy * (y1 - y0), fr * w
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color)


def _tower(d, box, fx, fw, fh, color):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    x, ww, hh = x0 + fx * w, fw * w, fh * h
    d.polygon([(x, y1), (x + ww, y1), (x + ww - 0.01 * w, y1 - hh),
               (x + 0.01 * w, y1 - hh)], fill=color)


def _flame(d, box, fx, fy, fs):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    cx, cy, s = x0 + fx * w, y0 + fy * h, fs * w
    d.polygon([(cx, cy - s), (cx + s * 0.7, cy), (cx + s * 0.4, cy + s * 0.6),
               (cx - s * 0.4, cy + s * 0.6), (cx - s * 0.7, cy)],
              fill=(230, 126, 34))
    d.polygon([(cx, cy - s * 0.55), (cx + s * 0.4, cy + s * 0.1),
               (cx, cy + s * 0.5), (cx - s * 0.4, cy + s * 0.1)],
              fill=(241, 196, 15))


def _ship(d, box, fx, fy, fw, color=(52, 73, 94)):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    x, y, ww = x0 + fx * w, y0 + fy * h, fw * w
    d.polygon([(x, y), (x + ww, y), (x + ww - 0.04 * w, y + 0.12 * h),
               (x + 0.04 * w, y + 0.12 * h)], fill=color)
    for i, c in enumerate([(192, 57, 43), (41, 128, 185), (39, 174, 96)]):
        d.rectangle([x + ww * 0.12 + i * ww * 0.2, y - 0.1 * h,
                     x + ww * 0.12 + (i + 1) * ww * 0.2 - 2, y - 0.01 * h], fill=c)


def _person(d, box, fx, fy, fs, color):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    cx, y, s = x0 + fx * w, y0 + fy * h, fs * w
    d.ellipse([cx - s * 0.32, y, cx + s * 0.32, y + s * 0.62], fill=color)
    d.polygon([(cx - s * 0.55, y + s * 1.9), (cx + s * 0.55, y + s * 1.9),
               (cx + s * 0.4, y + s * 0.6), (cx - s * 0.4, y + s * 0.6)], fill=color)


def _car(d, box, fx, fy, fs, color=(192, 57, 43)):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    x, y, s = x0 + fx * w, y0 + fy * h, fs * w
    d.polygon([(x, y), (x + s * 2.2, y), (x + s * 2.6, y + s * 0.5),
               (x + s * 2.2, y + s * 0.7), (x, y + s * 0.7)], fill=color)
    d.polygon([(x + s * 0.8, y - s * 0.45), (x + s * 1.5, y - s * 0.45),
               (x + s * 1.7, y), (x + s * 0.6, y)], fill=(40, 40, 40))
    for wx in (x + s * 0.45, x + s * 1.95):
        d.ellipse([wx, y + s * 0.5, wx + s * 0.5, y + s], fill=(20, 20, 20))


PAINTERS = {}


def painter(key):
    def deco(fn):
        PAINTERS[key] = fn
        return fn
    return deco


@painter("doha")
def p_doha(d, box):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    _sky(d, box, (31, 58, 95), (58, 84, 130), (232, 182, 76))
    _sun(d, box, 0.86, 0.22, 0.05)
    for i, (fx, fw, fh) in enumerate([(0.0, 0.11, 0.4), (0.12, 0.08, 0.6),
                                      (0.21, 0.09, 0.46), (0.31, 0.07, 0.7),
                                      (0.39, 0.09, 0.5), (0.49, 0.08, 0.64),
                                      (0.58, 0.09, 0.44), (0.68, 0.08, 0.58),
                                      (0.77, 0.09, 0.48), (0.87, 0.08, 0.55)]):
        _tower(d, box, fx, fw, fh, (24, 36, 58) if i % 2 else (16, 29, 56))
    d.rectangle([x0, y1 - 0.06 * h, x1, y1], fill=(24, 36, 58))
    # small flags flying from the tallest tower (fx 0.31, height 0.7h)
    d.rectangle([x0 + 0.31 * w, y0 + 0.22 * h, x0 + 0.34 * w, y0 + 0.28 * h],
                fill=(232, 182, 76))
    d.rectangle([x0 + 0.34 * w, y0 + 0.22 * h, x0 + 0.37 * w, y0 + 0.28 * h],
                fill=(255, 255, 255))


@painter("cyprus")
def p_cyprus(d, box):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    _sky(d, box, (135, 206, 235), (168, 218, 240), (240, 244, 246))
    d.rectangle([x0, y1 - 0.2 * h, x1, y1], fill=(122, 178, 94))
    bx, by = x0 + 0.38 * w, y0 + 0.42 * h
    bw, bh = 0.3 * w, 0.4 * h
    d.rectangle([bx, by, bx + bw, by + bh], fill=(255, 255, 255),
                outline=(31, 58, 95), width=3)
    d.rectangle([bx + 0.2 * bw, by - 0.03 * h, bx + 0.8 * bw, by + 0.03 * h],
                fill=(192, 57, 43))
    d.polygon([(bx + 0.35 * bw, by - 0.2 * h), (bx + 0.6 * bw, by - 0.2 * h),
               (bx + 0.6 * bw, by - 0.03 * h), (bx + 0.35 * bw, by - 0.03 * h)],
              fill=(250, 248, 243), outline=(31, 58, 95))
    for fx, col in [(0.09, (31, 95, 168)), (0.18, (192, 57, 43))]:
        d.rectangle([x0 + fx * w, y0 + 0.26 * h, x0 + fx * w + 3, y1 - 0.2 * h],
                    fill=(90, 90, 90))
        d.polygon([(x0 + fx * w + 3, y0 + 0.26 * h),
                   (x0 + fx * w + 0.08 * w, y0 + 0.31 * h),
                   (x0 + fx * w + 3, y0 + 0.36 * h)], fill=col)
    _sun(d, box, 0.88, 0.2, 0.045)


@painter("f1")
def p_f1(d, box):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    _sky(d, box, (28, 32, 48), (52, 58, 84), (120, 90, 110))
    d.rectangle([x0, y1 - 0.34 * h, x1, y1], fill=(46, 46, 52))
    d.rectangle([x0, y1 - 0.34 * h, x1, y1 - 0.3 * h], fill=(240, 240, 240))
    _car(d, box, 0.22, 0.56, 0.09)
    _car(d, box, 0.58, 0.6, 0.075, color=(41, 128, 185))
    for fx in (0.06, 0.86):
        d.rectangle([x0 + fx * w, y0 + 0.08 * h, x0 + fx * w + 3, y0 + 0.34 * h],
                    fill=(200, 200, 200))
        d.ellipse([x0 + fx * w - 6, y0 + 0.03 * h, x0 + fx * w + 9, y0 + 0.11 * h],
                  fill=(241, 196, 15))
    fx, fy = 0.84, 0.09
    cs = 0.028 * w
    for r in range(2):
        for c in range(4):
            col = (20, 20, 20) if (r + c) % 2 == 0 else (255, 255, 255)
            d.rectangle([x0 + fx * w + c * cs, y0 + fy * h + r * cs,
                         x0 + fx * w + (c + 1) * cs, y0 + fy * h + (r + 1) * cs],
                        fill=col)


@painter("chess")
def p_chess(d, box):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle(box, fill=(238, 226, 200))
    side = min(w * 0.52, h * 0.9)
    ox, oy = x0 + (w - side) / 2, y0 + (h - side) / 2
    cs = side / 4
    for r in range(4):
        for c in range(4):
            col = (255, 255, 255) if (r + c) % 2 == 0 else (60, 60, 60)
            d.rectangle([ox + c * cs, oy + r * cs, ox + (c + 1) * cs, oy + (r + 1) * cs],
                        fill=col)
    for cr, cc, col in [(0, 0, (20, 20, 20)), (0, 2, (255, 255, 255)),
                        (3, 1, (20, 20, 20)), (3, 3, (255, 255, 255))]:
        cx, cy = ox + (cc + 0.5) * cs, oy + (cr + 0.5) * cs
        rr = cs * 0.36
        d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=col,
                  outline=(120, 120, 120))
        d.rectangle([cx - rr, cy - rr * 1.5, cx + rr, cy - rr], fill=col)


@painter("quake")
def p_quake(d, box):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle(box, fill=(18, 110, 130))
    d.rectangle([x0, y1 - 0.22 * h, x1, y1], fill=(14, 84, 98))
    pts = [(x0 + fx * w, y0 + fy * h) for fx, fy in
           [(0.04, 0.55), (0.14, 0.3), (0.24, 0.7), (0.34, 0.32), (0.44, 0.68),
            (0.54, 0.35), (0.64, 0.65), (0.74, 0.38), (0.84, 0.6), (0.95, 0.45)]]
    d.line(pts, fill=(241, 196, 15), width=4)
    tx, ty = x0 + 0.82 * w, y0 + 0.12 * h
    ts = 0.09 * w
    d.polygon([(tx, ty), (tx + ts, ty), (tx + ts / 2, ty + ts * 0.9)],
              fill=(241, 196, 15), outline=(192, 57, 43))
    d.text((tx + ts * 0.38, ty + ts * 0.14), "!", font=F["badge_s"],
           fill=(192, 57, 43))
    d.ellipse([x0 + 0.08 * w, y0 + 0.62 * h, x0 + 0.28 * w, y0 + 0.74 * h],
              fill=(14, 84, 98))


@painter("forthood")
def p_forthood(d, box):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    _sky(d, box, (16, 29, 56), (48, 52, 86), (200, 120, 60))
    _sun(d, box, 0.46, 0.5, 0.06, color=(232, 140, 60))
    fx, fy = 0.76, 0.1
    d.rectangle([x0 + fx * w, y0 + fy * h, x0 + fx * w + 3, y0 + (fy + 0.4) * h],
                fill=(120, 120, 120))
    for i in range(7):
        d.rectangle([x0 + fx * w + 3, y0 + (fy + i * 0.055) * h,
                     x0 + (fx + 0.15) * w, y0 + (fy + (i + 1) * 0.055) * h],
                    fill=(192, 57, 43) if i % 2 == 0 else (255, 255, 255))
    d.rectangle([x0 + fx * w + 3, y0 + fy * h, x0 + (fx + 0.06) * w,
                 y0 + (fy + 0.15) * h], fill=(31, 58, 95))
    d.rectangle([x0, y1 - 0.2 * h, x1, y1], fill=(12, 20, 40))
    for bx, bw, bh in [(0.0, 0.2, 0.2), (0.23, 0.14, 0.3), (0.4, 0.18, 0.24),
                       (0.61, 0.16, 0.28), (0.8, 0.15, 0.2)]:
        d.rectangle([x0 + bx * w, y1 - 0.2 * h - bh * h, x0 + (bx + bw) * w,
                     y1 - 0.2 * h], fill=(24, 36, 58))
        for k in range(3):
            d.rectangle([x0 + (bx + 0.02 + k * 0.05) * w, y1 - 0.2 * h - bh * h + 0.06 * h,
                         x0 + (bx + 0.05 + k * 0.05) * w, y1 - 0.2 * h - bh * h + 0.12 * h],
                        fill=(232, 182, 76))


@painter("tankers")
def p_tankers(d, box):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    _sky(d, box, (30, 34, 48), (70, 52, 60), (140, 70, 50))
    d.rectangle([x0, y1 - 0.26 * h, x1, y1], fill=(18, 42, 62))
    _ship(d, box, 0.1, 0.62, 0.4)
    _ship(d, box, 0.6, 0.66, 0.3, color=(90, 60, 60))
    _flame(d, box, 0.28, 0.52, 0.07)
    _flame(d, box, 0.72, 0.56, 0.055)
    for fx, fy, fr in [(0.2, 0.2, 0.04), (0.38, 0.12, 0.05), (0.62, 0.16, 0.035)]:
        d.ellipse([x0 + (fx - fr) * w, y0 + (fy - fr) * h,
                   x0 + (fx + fr) * w, y0 + (fy + fr) * h], fill=(120, 120, 120))


@painter("farasan")
def p_farasan(d, box):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    _sky(d, box, (135, 206, 235), (168, 218, 240), (220, 235, 240))
    d.rectangle([x0, y1 - 0.26 * h, x1, y1], fill=(28, 110, 140))
    d.rectangle([x0 + 0.08 * w, y1 - 0.48 * h, x0 + 0.72 * w, y1 - 0.36 * h],
                fill=(150, 110, 70))
    for px in (0.14, 0.32, 0.5, 0.66):
        d.rectangle([x0 + px * w, y1 - 0.36 * h, x0 + px * w + 0.02 * w,
                     y1 - 0.24 * h], fill=(120, 85, 50))
    d.rectangle([x0 + 0.18 * w, y1 - 0.66 * h, x0 + 0.38 * w, y1 - 0.48 * h],
                fill=(90, 90, 100))
    d.line([(x0 + 0.96 * w, y0 + 0.08 * h), (x0 + 0.8 * w, y0 + 0.26 * h),
            (x0 + 0.68 * w, y0 + 0.4 * h)], fill=(255, 255, 255), width=4)
    d.polygon([(x0 + 0.96 * w, y0 + 0.08 * h), (x0 + 0.9 * w, y0 + 0.04 * h),
               (x0 + 0.91 * w, y0 + 0.15 * h)], fill=(192, 57, 43))
    _flame(d, box, 0.56, 0.42, 0.05)
    _sun(d, box, 0.1, 0.18, 0.04)


@painter("kyiv")
def p_kyiv(d, box):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    _sky(d, box, (12, 18, 38), (26, 34, 64), (90, 60, 70))
    for bx, bw, bh in [(0.0, 0.13, 0.45), (0.14, 0.11, 0.62), (0.26, 0.1, 0.5),
                       (0.37, 0.12, 0.68), (0.5, 0.1, 0.52), (0.61, 0.11, 0.6),
                       (0.73, 0.1, 0.46), (0.84, 0.09, 0.55)]:
        d.rectangle([x0 + bx * w, y1 - 0.08 * h - bh * h, x0 + (bx + bw) * w,
                     y1 - 0.08 * h], fill=(20, 28, 52))
    dx, dy = x0 + 0.42 * w, y1 - 0.08 * h - 0.68 * h
    d.ellipse([dx - 0.04 * w, dy - 0.06 * h, dx + 0.04 * w, dy + 0.06 * h],
              fill=(232, 182, 76))
    d.rectangle([dx - 0.02 * w, dy + 0.04 * h, dx + 0.02 * w, dy + 0.1 * h],
                fill=(232, 182, 76))
    _flame(d, box, 0.2, 0.42, 0.05)
    _flame(d, box, 0.68, 0.48, 0.04)
    for fx, fy, fr in [(0.15, 0.3, 0.05), (0.62, 0.34, 0.05)]:
        d.ellipse([x0 + (fx - fr) * w, y0 + (fy - fr) * h,
                   x0 + (fx + fr) * w, y0 + (fy + fr) * h], fill=(90, 90, 90))


@painter("beirut")
def p_beirut(d, box):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    _sky(d, box, (60, 40, 60), (150, 90, 70), (232, 150, 80))
    d.rectangle([x0, y1 - 0.22 * h, x1, y1], fill=(40, 30, 40))
    for i in range(7):
        _person(d, box, 0.06 + i * 0.14, 0.62, 0.045,
                (30, 22, 34) if i % 2 else (48, 32, 44))
    for px, py in [(0.16, 0.22), (0.46, 0.16), (0.72, 0.24)]:
        d.rectangle([x0 + px * w, y0 + py * h, x0 + (px + 0.11) * w,
                     y0 + (py + 0.16) * h], fill=(250, 248, 243),
                    outline=(192, 57, 43), width=2)
        d.rectangle([x0 + (px + 0.05) * w, y0 + (py + 0.16) * h,
                     x0 + (px + 0.06) * w, y0 + (py + 0.26) * h], fill=(120, 90, 60))
    for fx, fy, fr in [(0.3, 0.44, 0.035), (0.62, 0.4, 0.04)]:
        d.ellipse([x0 + (fx - fr) * w, y0 + (fy - fr) * h,
                   x0 + (fx + fr) * w, y0 + (fy + fr) * h], fill=(200, 200, 200))


@painter("znpp")
def p_znpp(d, box):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    _sky(d, box, (168, 218, 240), (200, 230, 240), (240, 244, 246))
    _sun(d, box, 0.88, 0.2, 0.045)
    for tx in (0.08, 0.36, 0.62):
        d.polygon([(x0 + tx * w, y1 - 0.06 * h), (x0 + (tx + 0.16) * w, y1 - 0.06 * h),
                   (x0 + (tx + 0.13) * w, y1 - 0.06 * h - 0.66 * h),
                   (x0 + (tx + 0.03) * w, y1 - 0.06 * h - 0.66 * h)],
                  fill=(180, 188, 196), outline=(140, 148, 156))
        d.ellipse([x0 + (tx + 0.025) * w, y1 - 0.06 * h - 0.7 * h,
                   x0 + (tx + 0.135) * w, y1 - 0.06 * h - 0.62 * h],
                  fill=(200, 208, 216), outline=(140, 148, 156))
    px = x0 + 0.9 * w
    d.line([(px, y1 - 0.06 * h), (px, y0 + 0.24 * h)], fill=(90, 90, 90), width=3)
    d.line([(px - 0.05 * w, y0 + 0.28 * h), (px + 0.05 * w, y0 + 0.28 * h)],
           fill=(90, 90, 90), width=3)
    d.line([(px - 0.04 * w, y0 + 0.38 * h), (px + 0.04 * w, y0 + 0.38 * h)],
           fill=(90, 90, 90), width=3)


@painter("machado")
def p_machado(d, box):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    _sky(d, box, (135, 206, 235), (190, 225, 240), (220, 235, 240))
    d.polygon([(x0, y1 - 0.34 * h), (x0 + 0.38 * w, y0 + 0.3 * h),
               (x0 + 0.8 * w, y0 + 0.3 * h), (x1, y1 - 0.34 * h)],
              fill=(122, 178, 94))
    d.rectangle([x0, y1 - 0.34 * h, x1, y1], fill=(90, 90, 96))
    for i in range(7):
        d.rectangle([x0 + (i * 0.14 + 0.02) * w, y1 - 0.18 * h,
                     x0 + (i * 0.14 + 0.09) * w, y1 - 0.14 * h],
                    fill=(250, 248, 243))
    _car(d, box, 0.12, 0.5, 0.06, color=(31, 95, 168))
    _car(d, box, 0.42, 0.52, 0.06, color=(192, 57, 43))
    _car(d, box, 0.7, 0.5, 0.06, color=(250, 248, 243))
    for sx, sy in [(0.3, 0.26), (0.4, 0.18), (0.56, 0.24)]:
        d.ellipse([x0 + (sx - 0.013) * w, y0 + (sy - 0.03) * h,
                   x0 + (sx + 0.013) * w, y0 + (sy + 0.03) * h], fill=(90, 90, 90))
    _sun(d, box, 0.1, 0.18, 0.04)


@painter("greece")
def p_greece(d, box):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle(box, fill=(228, 236, 242))
    mx, my = x0 + 0.3 * w, y0 + 0.12 * h
    mw, mh = 0.46 * w, 0.64 * h
    d.rectangle([mx, my, mx + mw, my + mh], fill=(31, 58, 95),
                outline=(20, 20, 20), width=2)
    d.rectangle([mx + 0.07 * mw, my + 0.08 * mh, mx + 0.93 * mw, my + 0.78 * mh],
                fill=(190, 220, 240))
    if h >= 70:
        d.text((mx + 0.14 * mw, my + 0.2 * mh), "myAADE", font=F["badge"],
               fill=(31, 58, 95))
        d.text((mx + 0.14 * mw, my + 0.5 * mh), "OFFLINE", font=F["badge_s"],
               fill=(192, 57, 43))
    else:
        d.rectangle([mx + 0.14 * mw, my + 0.3 * mh, mx + 0.86 * mw, my + 0.42 * mh],
                    fill=(192, 57, 43))
        d.rectangle([mx + 0.14 * mw, my + 0.52 * mh, mx + 0.6 * mw, my + 0.62 * mh],
                    fill=(31, 58, 95))
    tx, ty = x0 + 0.08 * w, y0 + 0.6 * h
    ts = 0.12 * w
    d.polygon([(tx, ty), (tx + ts, ty), (tx + ts / 2, ty - ts * 0.85)],
              fill=(241, 196, 15), outline=(192, 57, 43))
    d.text((tx + ts * 0.42, ty - ts * 0.62), "!", font=F["badge_s"],
           fill=(192, 57, 43))
    for i in range(4):
        d.rectangle([x0 + (0.8 + i * 0.045) * w, y1 - 0.2 * h,
                     x0 + (0.83 + i * 0.045) * w, y1 - 0.1 * h],
                    fill=(91, 122, 153))


# ---------------------------------------------------------------- sheet
@dataclass
class Sheet:
    img: Image.Image = field(init=False)
    draw: ImageDraw.ImageDraw = field(init=False)

    def __post_init__(self):
        self.img = Image.new("RGB", (1024, 1024), PAPER)
        self.draw = ImageDraw.Draw(self.img)

    # ---- sections
    def header(self):
        d = self.draw
        d.rectangle([0, 0, 1024, 108], fill=NAVY)
        d.text((12, 10), "THE WORLD IN ONE DAY", font=F["kick"], fill=GOLD)
        d.text((12, 30), "Sunday 6 December 2026", font=F["date"], fill=PAPER)
        d.text((12, 88), "30 STORIES \u00b7 6 CONTINENTS \u00b7 SOURCES ON EVERY SCENE \u00b7 ALL DATED 5\u20136 DEC",
               font=F["subline"], fill=(190, 200, 215))
        d.text((918, 6), "30", font=F["big30"], fill=SKY)
        d.text((918, 66), "STORIES", font=F["big30cap"], fill=PAPER)

    def subhead(self):
        d = self.draw
        d.text((12, 112), SUBHEAD, font=F["subhead"], fill=INK)
        d.line([(12, 134), (1012, 134)], fill=FAINT, width=1)

    def number_strip(self):
        d = self.draw
        x = 12
        cell = 1000 // 6
        for i, (num, cap) in enumerate(NUMBERS):
            cx = x + i * cell
            d.text((cx + 8, 142), num, font=F["num"], fill=RED)
            d.text((cx + 8, 172), cap, font=F["numcap"], fill=GRAY)
            if i:
                d.line([(cx, 142), (cx, 182)], fill=FAINT, width=1)
        d.line([(12, 186), (1012, 186)], fill=FAINT, width=1)

    def hero(self, scene, x):
        d = self.draw
        y0, y1 = 190, 440
        d.rectangle([x, y0, x + 326, y1], fill=PAPER, outline=FAINT, width=1)
        layer = Image.new("RGB", (324, 131), PAPER)
        ld = ImageDraw.Draw(layer)
        PAINTERS[scene.key](ld, (0, 0, 324, 131))
        self.img.paste(layer, (x + 1, y0 + 1))
        badge(d, x + 8, y0 + 8, scene.badge)
        d.text((x + 10, 328), scene.cat, font=F["cat"], fill=CAT_COLOR[scene.cat])
        lines = fit(d, scene.headline, F["head"], 306, 2, "hero#%d headline" % scene.num)
        yy = 345
        for ln in lines:
            d.text((x + 10, yy), ln, font=F["head"], fill=INK)
            yy += 23
        lines = fit(d, scene.dek, F["dek"], 306, 2, "hero#%d dek" % scene.num)
        yy = 393
        for ln in lines:
            d.text((x + 10, yy), ln, font=F["dek"], fill=(60, 60, 60))
            yy += 15
        d.text((x + 10, 426), "Source: %s \u00b7 %s" % (scene.source, scene.day),
               font=F["src"], fill=GRAY)
        chip(d, x + 316, 424, scene.chip)

    def small(self, scene, x, y):
        d = self.draw
        w, h = 192, 122
        d.rectangle([x, y, x + w, y + h], fill=PAPER, outline=FAINT, width=1)
        layer = Image.new("RGB", (w - 2, 39), PAPER)
        ld = ImageDraw.Draw(layer)
        PAINTERS[scene.key](ld, (0, 0, w - 2, 39))
        self.img.paste(layer, (x + 1, y + 1))
        badge(d, x + 6, y + 6, scene.badge, "badge_s")
        d.text((x + 8, y + 43), scene.cat, font=F["cat_s"], fill=CAT_COLOR[scene.cat])
        lines = fit(d, scene.headline, F["head_s"], 176, 2, "small#%d headline" % scene.num)
        yy = y + 55
        for ln in lines:
            d.text((x + 8, yy), ln, font=F["head_s"], fill=INK)
            yy += 14
        lines = fit(d, scene.dek, F["dek_s"], 176, 2, "small#%d dek" % scene.num)
        yy = y + 86
        for ln in lines:
            d.text((x + 8, yy), ln, font=F["dek_s"], fill=(60, 60, 60))
            yy += 12
        d.text((x + 8, y + 112), "%s \u00b7 %s" % (scene.source, scene.day),
               font=F["src_s"], fill=GRAY)
        chip(d, x + w - 8, y + 110, scene.chip)

    def bottom(self):
        d = self.draw
        d.text((12, 710), "WHERE IT HAPPENED", font=F["map_h"], fill=INK)
        d.text((12, 728), "Pins = scene numbers", font=F["src_s"], fill=GRAY)
        d.rectangle([12, 744, 372, 876], fill=(238, 242, 245), outline=FAINT, width=1)
        draw_map(d, (16, 748, 368, 872), F["pin"], F["pin_s"])
        d.text((384, 710), "ALSO ON 5\u20136 DECEMBER", font=F["also_h"], fill=INK)
        left = ALSO_ON[:9]
        right = ALSO_ON[9:]
        for col_x, col_end, items in ((384, 692, left), (700, 1012, right)):
            yy = 730
            for day, region, color, head in items:
                d.text((col_x, yy), day, font=F["also_d"], fill=GRAY)
                rx = col_x + 36
                d.text((rx, yy), region, font=F["also_r"], fill=color)
                rw = d.textlength(region, font=F["also_r"])
                hx = rx + rw + 6
                lines = fit(d, head, F["also_t"], col_end - hx, 1, "also: %s" % head)
                d.text((hx, yy), lines[0] if lines else head, font=F["also_t"], fill=INK)
                yy += 16
        d.line([(376, 710), (376, 876)], fill=FAINT, width=1)

    def date_check(self):
        d = self.draw
        d.rectangle([12, 884, 1012, 924], fill=PINK)
        yy = 888
        for ln in DATE_CHECK_LINES:
            d.text((20, yy), ln, font=F["dc"], fill=DARKRED)
            yy += 18

    def footer(self):
        d = self.draw
        d.rectangle([0, 934, 1024, 1024], fill=NAVY)
        d.text((12, 944),
               "Every story above happened or was first reported on 5\u20136 December 2026 (any time zone). Scenes are drawn, not photographs.",
               font=F["foot"], fill=PAPER)
        d.text((12, 966),
               "HOW SURE: CONFIRMED 2+ outlets \u00b7 REPORTED 1 outlet \u00b7 OFFICIAL data \u00b7 CLAIM unverified \u00b7 Sources named on every scene.",
               font=F["foot2"], fill=(190, 200, 215))
        d.text((12, 990),
               "Session: 6 Dec 2026, 07:15 WIB \u2014 inside the competition window (opened 07:00 WIB). v1.",
               font=F["foot3"], fill=(150, 162, 180))

    def render(self):
        self.header()
        self.subhead()
        self.number_strip()
        for i, scene in enumerate(SCENES[:3]):
            self.hero(scene, 12 + i * 337)
        for row, group in enumerate((SCENES[3:8], SCENES[8:13])):
            y = 448 + row * 128
            for j, scene in enumerate(group):
                self.small(scene, 12 + j * 202, y)
        self.bottom()
        self.date_check()
        self.footer()
        return self.img


def main():
    sheet = Sheet()
    img = sheet.render()
    img.save(OUT, format="PNG")
    small = img.resize((300, 300), Image.LANCZOS)
    small.save(OUT300, format="PNG")
    for path in (OUT, OUT300):
        with open(path, "rb") as fh:
            data = fh.read()
        print("%s: %d bytes md5=%s" % (path, len(data), hashlib.md5(data).hexdigest()))
    print("stories: %d (scenes %d + also-on %d)" % (len(SCENES) + len(ALSO_ON), len(SCENES), len(ALSO_ON)))
    print("dated 6 Dec: %d | dated 5 Dec: %d" % (
        sum(1 for s in SCENES + [None] * 0 if s.day == "6 Dec") +
        sum(1 for day, *_ in ALSO_ON if day == "6 Dec"),
        sum(1 for s in SCENES if s.day == "5 Dec") +
        sum(1 for day, *_ in ALSO_ON if day == "5 Dec")))
    if OVERFLOWS:
        print("OVERFLOWS: %d" % len(OVERFLOWS))
        for o in OVERFLOWS:
            print("  OVERFLOW: " + o)
        return 1
    print("OVERFLOWS: 0")
    return 0


if __name__ == "__main__":
    sys.exit(main())
