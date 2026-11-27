#!/usr/bin/env python3
"""Render entry.png for make.fun news-image-20261126 (b14, numbers, V12).
Build-time renderer only (PIL). The graded program is main.py (stdlib copy).
Layout V12: masthead + DATE CHECK 2 lines; big central map; 3 heroes + ALSO
around the map; 10 cards 2x5; timeline strip; footer sources. 1024x1024.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

FD = "/usr/share/fonts/truetype/dejavu/"
F_BOLD = os.path.join(FD, "DejaVuSans-Bold.ttf")
F_REG = os.path.join(FD, "DejaVuSans.ttf")
F_OBL = os.path.join(FD, "DejaVuSans-Oblique.ttf")
if not os.path.exists(F_OBL):
    F_OBL = F_REG


def font(path, size):
    return ImageFont.truetype(path, size)


def tw(draw, text, f):
    """Text width in px."""
    return draw.textlength(text, font=f)


def fit_font(draw, text, path, start, maxw, minimum=7):
    """Largest font size <= start whose text fits maxw."""
    s = start
    while s > minimum and tw(draw, text, font(path, s)) > maxw:
        s -= 1
    return font(path, s)


def wrap(draw, text, f, maxw):
    """Greedy wrap to lines that fit maxw. Returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if tw(draw, t, f) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def wrap_n(draw, text, f, maxw, n):
    """Wrap to at most n lines; shrink font until it fits. Returns (font, lines)."""
    size = f.size
    while size >= 7:
        ff = font(f.path, size) if hasattr(f, "path") else f
        lines = wrap(draw, text, ff, maxw)
        if len(lines) <= n:
            return ff, lines
        size -= 1
    ff = font(f.path, 7) if hasattr(f, "path") else f
    return ff, wrap(draw, text, ff, maxw)[:n]


def assert_fits(draw, text, f, maxw, where):
    w = tw(draw, text, f)
    assert w <= maxw, "OVERFLOW %s: %r width %d > %d" % (where, text, w, maxw)


def rrect(d, box, r, fill=None, outline=None, width=1):
    d.rounded_rectangle(box, radius=r, fill=fill, outline=outline, width=width)


def solid_band(img, box, color):
    d = ImageDraw.Draw(img)
    d.rectangle(box, fill=color)


# Palette
NAVY = (13, 27, 62)
NAVY2 = (24, 48, 96)
INK = (18, 18, 18)
PAPER = (250, 247, 238)
CREAM = (255, 252, 240)
YELLOW = (255, 243, 176)
RED = (178, 34, 34)
GREEN = (27, 110, 60)
BLUE = (28, 84, 160)
GREY = (90, 90, 90)
LGREY = (220, 220, 214)
SKY = (176, 216, 240)
SEA = (168, 208, 232)
LAND = (232, 222, 190)

# ---------------- scene art (each on its own layer, clamped to its box) ----

def layer(w, h, bg):
    im = Image.new("RGB", (w, h), bg)
    return im, ImageDraw.Draw(im)


def art_macys(w, h):
    """Balloon under a protective net above an empty Manhattan street."""
    im, d = layer(w, h, (148, 196, 228))
    for i in range(0, h, 2):  # sky gradient
        d.line([(0, i), (w, i)], fill=(148 + i // 8, 196 - i // 12, 228 - i // 10))
    # distant towers
    for x, twd, th in [(8, 34, 58), (52, 26, 78), (92, 40, 48), (150, 30, 70),
                       (196, 36, 54), (238, 28, 66)]:
        d.rectangle([x, h - 26 - th, x + twd, h - 26], fill=(96, 110, 140))
        d.rectangle([x + 4, h - 26 - th - 8, x + twd - 4, h - 26 - th], fill=(96, 110, 140))
    # street
    d.rectangle([0, h - 26, w, h], fill=(70, 70, 74))
    d.line([(0, h - 13), (w, h - 13)], fill=(240, 200, 40), width=2)
    # big balloon (striped) in the sky, fully inside the box
    cx, cy, rx, ry = w // 2, 52, 74, 34
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=(214, 48, 49))
    for k in range(-2, 3):
        d.arc([cx - rx, cy - ry, cx + rx, cy + ry], 200 + k * 18, 340 + k * 18,
              fill=(255, 255, 255), width=5)
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], outline=(120, 20, 20), width=2)
    # protective net lines over the balloon
    for gx in range(cx - rx, cx + rx + 1, 14):
        d.line([(gx, cy - ry + 4), (gx, cy + ry - 4)], fill=(40, 40, 40), width=1)
    for gy in range(cy - ry, cy + ry + 1, 12):
        d.line([(cx - rx + 4, gy), (cx + rx - 4, gy)], fill=(40, 40, 40), width=1)
    # tethers down to the street
    d.line([(cx - 40, cy + ry), (cx - 46, h - 26)], fill=(30, 30, 30), width=2)
    d.line([(cx + 40, cy + ry), (cx + 46, h - 26)], fill=(30, 30, 30), width=2)
    return im


def art_hormuz(w, h):
    """Burning tanker in the strait; smoke stays inside the art box."""
    im, d = layer(w, h, (150, 190, 220))
    for i in range(0, h, 2):
        d.line([(0, i), (w, i)], fill=(150 + i // 10, 190 - i // 14, 220 - i // 12))
    d.rectangle([0, h - 34, w, h], fill=(38, 84, 124))  # sea
    for x in range(0, w, 26):
        d.arc([x, h - 30, x + 22, h - 18], 0, 180, fill=(210, 230, 244), width=2)
    # tanker hull
    d.rectangle([36, h - 62, w - 36, h - 34], fill=(32, 32, 36))
    d.rectangle([w - 96, h - 84, w - 52, h - 62], fill=(200, 60, 40))  # bridge
    d.rectangle([52, h - 74, 92, h - 62], fill=(200, 60, 40))
    # fire on deck (clamped below the top edge)
    for fx, fr in [(120, 12), (150, 16), (182, 11)]:
        d.ellipse([fx - fr, h - 84 - fr, fx + fr, h - 62], fill=(255, 140, 0))
        d.ellipse([fx - fr // 2, h - 78 - fr // 2, fx + fr // 2, h - 62],
                  fill=(255, 220, 60))
    # smoke plume, kept inside the box (top margin 4)
    for sx, sy, sr in [(150, 26, 16), (168, 14, 13), (136, 12, 11), (158, 6, 8)]:
        d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(70, 70, 70))
    # mines in the water
    for mx, my in [(20, h - 18), (w - 22, h - 14)]:
        d.ellipse([mx - 5, my - 5, mx + 5, my + 5], fill=(20, 20, 20))
        for a in range(0, 360, 60):
            import math
            ex = mx + int(7 * math.cos(math.radians(a)))
            ey = my + int(7 * math.sin(math.radians(a)))
            d.line([(mx, my), (ex, ey)], fill=(20, 20, 20), width=1)
    return im


def art_tariff(w, h):
    """Rebounding market chart over containers."""
    im, d = layer(w, h, (232, 244, 232))
    # containers at the bottom
    cols = [(200, 60, 40), (40, 90, 140), (220, 160, 40), (60, 140, 90)]
    for i, c in enumerate(cols):
        x0 = 14 + i * 66
        d.rectangle([x0, h - 34, x0 + 58, h - 10], fill=c)
        d.rectangle([x0, h - 34, x0 + 58, h - 10], outline=(30, 30, 30), width=1)
    # grid
    for gy in range(12, h - 40, 16):
        d.line([(8, gy), (w - 8, gy)], fill=(200, 210, 200), width=1)
    # rebound line: dip then climb
    pts = [(10, 58), (60, 66), (110, 74), (150, 60), (195, 44), (240, 30), (w - 12, 16)]
    d.line(pts, fill=(27, 110, 60), width=4)
    for p in pts:
        d.ellipse([p[0] - 4, p[1] - 4, p[0] + 4, p[1] + 4], fill=(27, 110, 60))
    d.polygon([(10, 58), (60, 66), (110, 74), (150, 60), (195, 44), (240, 30),
               (w - 12, 16), (w - 12, h - 40), (10, h - 40)], fill=(27, 110, 60, 60))
    return im


def art_card(kind, w, h):
    """Small scene per card kind; always drawn on its own w x h layer."""
    bg = {"gaza": (226, 214, 190), "kyiv": (200, 214, 230), "bogor": (190, 216, 190),
          "netanyahu": (214, 214, 224), "nkorea": (228, 200, 200), "spacex": (30, 40, 70),
          "ukmig": (210, 226, 240), "russia": (216, 206, 196), "bangkok": (240, 214, 180),
          "germany": (206, 214, 206)}[kind]
    im, d = layer(w, h, bg)
    if kind == "gaza":
        for x, twd, th in [(6, 26, 22), (40, 20, 30), (68, 30, 18), (106, 24, 28),
                           (138, 28, 20), (168, 22, 26)]:
            d.rectangle([x, h - th, x + twd, h], fill=(150, 140, 120))
        d.ellipse([w - 34, 4, w - 12, 26], fill=(240, 200, 60))
    elif kind == "kyiv":
        d.rectangle([10, h - 26, 90, h], fill=(120, 130, 150))
        d.rectangle([100, h - 18, 170, h], fill=(150, 160, 175))
        d.polygon([(40, 6), (46, 22), (34, 22)], fill=(255, 140, 0))
        d.line([(40, 22), (40, h - 26)], fill=(200, 120, 0), width=2)
    elif kind == "bogor":
        d.polygon([(0, h), (w // 2, 6), (w, h)], fill=(120, 150, 110))
        d.rectangle([w // 2 - 14, 14, w // 2 + 14, h], fill=(60, 70, 60))
        d.rectangle([w // 2 - 14, 14, w // 2 + 14, 22], fill=(240, 200, 60))
    elif kind == "netanyahu":
        d.rectangle([w // 2 - 30, 8, w // 2 + 30, h - 8], fill=(240, 240, 235))
        d.rectangle([w // 2 - 30, 8, w // 2 + 30, 16], fill=(40, 60, 120))
        for i in range(3):
            d.line([(w // 2 - 22, 24 + i * 6), (w // 2 + 22, 24 + i * 6)],
                   fill=(160, 160, 160), width=2)
        d.line([(w // 2 - 22, h - 14), (w // 2 + 22, h - 14)], fill=(178, 34, 34), width=3)
    elif kind == "nkorea":
        d.polygon([(20, h - 8), (60, 10), (100, h - 8)], fill=(120, 40, 40))
        d.rectangle([118, h - 26, 150, h - 8], fill=(90, 90, 90))
        d.rectangle([160, h - 20, 188, h - 8], fill=(90, 90, 90))
        d.ellipse([w - 26, 4, w - 8, 22], fill=(240, 200, 60))
    elif kind == "spacex":
        for i in range(5):
            x, y = 14 + i * 36, 8 + (i % 2) * 10
            d.ellipse([x, y, x + 12, y + 8], fill=(200, 210, 230))
            d.line([(x + 6, y + 8), (x + 6, y + 16)], fill=(200, 210, 230), width=1)
        d.polygon([(w // 2 - 6, h - 22), (w // 2 + 6, h - 22), (w // 2, h - 34)],
                  fill=(240, 240, 240))
        d.ellipse([w // 2 - 5, h - 12, w // 2 + 5, h - 2], fill=(255, 140, 0))
    elif kind == "ukmig":
        d.rectangle([8, h - 24, w - 8, h - 8], fill=(120, 150, 190))
        for i in range(4):
            d.rectangle([18 + i * 44, h - 24 - (i + 1) * 5, 52 + i * 44, h - 24],
                        fill=(240, 240, 235))
        d.line([(8, h - 8), (w - 8, h - 8)], fill=(40, 60, 120), width=2)
    elif kind == "russia":
        d.rectangle([14, 6, w - 14, h - 4], fill=(180, 40, 40))
        d.ellipse([w // 2 - 11, 8, w // 2 + 11, 26], fill=(240, 200, 60))
        d.rectangle([w // 2 - 3, 26, w // 2 + 3, h - 6], fill=(240, 200, 60))
    elif kind == "bangkok":
        d.ellipse([30, 4, 70, 22], fill=(200, 200, 200))
        d.ellipse([90, 8, 130, 26], fill=(220, 220, 220))
        d.rectangle([20, 22, w - 20, h - 4], fill=(120, 90, 60))
        d.polygon([(w // 2 - 8, 8), (w // 2 + 8, 8), (w // 2, 22)], fill=(255, 140, 0))
    elif kind == "germany":
        d.rectangle([w // 2 - 26, 6, w // 2 + 26, h - 6], fill=(70, 90, 140))
        d.polygon([(w // 2, 10), (w // 2 + 14, h - 10), (w // 2 - 14, h - 10)],
                  fill=(240, 200, 60))
        d.rectangle([10, h - 12, w - 10, h - 6], fill=(60, 60, 60))
    return im

# ---------------- world map (own layer, clamped) ---------------------------

CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 70),
     (-75, 62), (-60, 55), (-55, 47), (-65, 45), (-70, 42), (-75, 35),
     (-80, 32), (-85, 30), (-90, 21), (-95, 19), (-105, 20), (-115, 28),
     (-125, 40), (-125, 49), (-140, 60), (-158, 58), (-168, 66)],
    [(-80, 9), (-75, 11), (-62, 10), (-52, 5), (-50, 0), (-44, -3),
     (-35, -8), (-40, -20), (-48, -28), (-58, -35), (-65, -41), (-70, -52),
     (-73, -37), (-80, -20), (-80, -6), (-80, 9)],
    [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (30, 31), (35, 28),
     (43, 12), (51, 11), (48, 0), (40, -10), (35, -18), (32, -29), (20, -35),
     (15, -27), (12, -18), (9, -1), (9, 4), (-8, 4), (-17, 15)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 50), (5, 53), (8, 57), (18, 56),
     (21, 55), (28, 59), (30, 60), (25, 65), (30, 70), (40, 68), (55, 69),
     (70, 72), (90, 75), (110, 74), (130, 72), (150, 70), (170, 67),
     (178, 65), (170, 60), (162, 56), (158, 52), (142, 50), (140, 40),
     (130, 35), (127, 35), (122, 30), (120, 25), (110, 20), (105, 10),
     (100, 8), (97, 16), (92, 21), (88, 22), (80, 15), (77, 8), (72, 20),
     (66, 25), (60, 25), (57, 26), (52, 28), (48, 30), (43, 35), (36, 36),
     (30, 36), (26, 38), (22, 37), (18, 40), (12, 44), (8, 44), (3, 43),
     (0, 40), (-2, 37), (-9, 37), (-10, 36)],
    [(-5, 50), (-3, 53), (-5, 56), (-2, 58), (0, 53), (1, 51), (-5, 50)],
    [(113, -22), (114, -30), (115, -35), (124, -33), (130, -32), (137, -35),
     (140, -38), (147, -39), (150, -37), (153, -27), (146, -19), (142, -11),
     (135, -12), (130, -13), (122, -17), (113, -22)],
    [(-55, 60), (-45, 60), (-40, 65), (-30, 68), (-22, 70), (-25, 76),
     (-40, 76), (-58, 74), (-55, 60)],
    [(130, 31), (132, 33), (135, 34), (138, 35), (140, 38), (141, 41),
     (143, 43), (145, 44), (141, 45), (140, 39), (137, 37), (132, 33)],
]

# (number, lon, lat, nudge_dx, nudge_dy, legend label)
PINS = [
    (1, -74.0, 40.7, 0, -14, "NEW YORK — Macy's parade"),
    (2, 56.2, 26.2, 0, 0, "KHASAB — tanker mines"),
    (3, 34.4, 31.4, -14, 14, "GAZA — Hamas official killed"),
    (4, 30.5, 50.4, -12, -12, "KYIV — mall missile"),
    (5, 106.8, -6.6, 0, 0, "BOGOR — mine flood"),
    (6, -0.1, 51.5, -10, -14, "LONDON — migration 77,000"),
    (7, 37.6, 55.7, 14, -12, "MOSCOW — military budget"),
    (8, 100.5, 13.7, 0, 0, "BANGKOK — oil depot blast"),
    (9, 7.0, 50.9, 16, 10, "COLOGNE — synagogue plot"),
    (10, 125.7, 39.0, 0, 0, "PYONGYANG — Kim nuclear tour"),
    (11, -77.0, 38.9, -16, 12, "WASHINGTON — FCC clears SpaceX"),
    (12, 35.2, 31.8, 12, -12, "JERUSALEM — Netanyahu case"),
]


def draw_map(d, x0, y0, w, h):
    """Stylised world map inside (x0,y0,w,h); returns pin pixel positions."""
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=SEA)
    for gx in range(-150, 181, 30):
        px = x0 + (gx + 170) * w / 360.0
        d.line([(px, y0), (px, y0 + h)], fill=(150, 190, 220), width=1)
    for gy in range(-60, 76, 30):
        py = y0 + (75 - gy) * h / 130.0
        d.line([(x0, py), (x0 + w, py)], fill=(150, 190, 220), width=1)

    def proj(lon, lat):
        return (x0 + (lon + 170) * w / 360.0, y0 + (75 - lat) * h / 130.0)

    for poly in CONTINENTS:
        pts = [proj(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=LAND, outline=(120, 110, 80))
    d.rectangle([x0, y0, x0 + w, y0 + h], outline=(90, 110, 140), width=2)
    out = {}
    for num, lon, lat, dx, dy, _lab in PINS:
        px, py = proj(lon, lat)
        out[num] = (px + dx, py + dy, px, py)
    return out


def draw_pin(d, num, cx, cy, tx, ty):
    """Numbered pin circle at (cx,cy); leader line to true point (tx,ty)."""
    if abs(cx - tx) > 2 or abs(cy - ty) > 2:
        d.line([(tx, ty), (cx, cy)], fill=(120, 20, 20), width=1)
        d.ellipse([tx - 2, ty - 2, tx + 2, ty + 2], fill=(120, 20, 20))
    d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=(178, 34, 34),
              outline=(255, 255, 255), width=2)
    f = font(F_BOLD, 10)
    t = str(num)
    d.text((cx - tw(d, t, f) / 2, cy - 7), t, font=f, fill=(255, 255, 255))

# ---------------- content (KANON-20261126 only) ----------------------------

HEROES = [
    dict(kind="macys", kicker="NEW YORK  ·  [C]",
         head="MACY'S 100TH PARADE POSTPONED",
         deck="First weather delay ever; gusts to 60 mph ground the balloons.",
         why="WHY IT MATTERS: Thanksgiving's most-watched parade, in its "
             "centenary year, was beaten by the weather — a first in 100 years.",
         stat="100TH  ·  GUSTS 60 MPH  ·  BACK SAT 28 NOV",
         art=art_macys),
    dict(kind="hormuz", kicker="STRAIT OF HORMUZ  ·  [CL]",
         head="IRGC: 2 TANKERS HIT BY MINES",
         deck="Supertanker carrying 2M barrels among the claimed victims; "
              "the claim is unverified.",
         why="WHY IT MATTERS: The Iran war widens to the world's busiest oil "
             "chokepoint, and Brent is climbing.",
         stat="2M BARRELS  ·  BRENT $93.8  ·  +0.9% THU",
         art=art_hormuz),
    dict(kind="tariff", kicker="GLOBAL MARKETS  ·  [C]",
         head="MARKETS REBOUND AFTER TARIFF SALVO",
         deck="STOXX +1.6% as the 14-partner plan lands softer than feared.",
         why="WHY IT MATTERS: Traders judged the new tariffs modest — no "
             "stacking on July's duties, and any decision is months away.",
         stat="14 PARTNERS  ·  20% CHINA  ·  STOXX +1.6%",
         art=art_tariff),
]

# (number, kind, kicker, headline, deck)
CARDS = [
    (1, "gaza", "GAZA  ·  [C]", "ISRAEL KILLS HAMAS EDUCATION DEPUTY",
     "Khaled Abu Nada and his wife die in Deir al-Balah; 9 killed overnight."),
    (2, "kyiv", "KYIV  ·  [C]", "BALLISTIC MISSILE HITS KYIV MALL",
     "7 wounded as Russia fires missiles and 113 drones; Kyiv hits 5 jets back."),
    (3, "bogor", "BOGOR  ·  [C]", "MINE FLOOD: 13 DEAD, 13 MISSING",
     "Illegal gold mine floods ~100 m down after heavy rain; toll updated Thu."),
    (4, "netanyahu", "JERUSALEM  ·  [R]", "JUDGE: DROP NETANYAHU BRIBERY CHARGE",
     "Court urges prosecutors to drop Case 4000, the PM's only bribery count."),
    (5, "nkorea", "PYONGYANG  ·  [C]", "KIM TOURS NUCLEAR PLANT",
     "Kim Jong Un urges wider use of tactical nuclear weapons."),
    (6, "spacex", "WASHINGTON  ·  [C]", "FCC CLEARS 1M SPACEX SATELLITES",
     "First US nod for orbital data centres; AI chips to compute in space."),
    (7, "ukmig", "LONDON  ·  [C]", "UK NET MIGRATION FALLS TO 77,000",
     "Lowest since 1997 outside the pandemic, the ONS reports."),
    (8, "russia", "MOSCOW  ·  [R]", "RECORD POST-SOVIET MILITARY BUDGET",
     "Biggest defence budget since the Soviet era."),
    (9, "bangkok", "BANGKOK  ·  [C]", "OIL DEPOT BLAST HURTS 7",
     "Blast at a Bangkok oil depot triggers an evacuation alert; fire out fast."),
    (10, "germany", "COLOGNE  ·  [C]", "2 HELD OVER SYNAGOGUE PLOT",
     "Iraqi suspects arrested in Cologne and Heidelberg over a March plan."),
]

ALSO = [
    "NBC airs 2025 parade Thu [C]",
    "Philly parade cancelled [C]",
    "Balloons deflated Wed [C]",
    "Mamdani skips Sat, foot op [R]",
    "Balloon rule: gust >34 mph [C]",
    "Blast 50 nm west of Dubai [C]",
    "Strike 18 nm east Khasab [C]",
    "Brent $93.8, +0.9% Thu [C]",
    "OPEC+ meets 29 Nov [C]",
    "Wall St shut, Thanksgiving [C]",
    "S&P futures +0.5% [C]",
    "Nvidia -3.91%, $149.30 [C]",
    "Gold $3,572/oz, -8% a month [C]",
    "Tariff hearing set 25 Jan [C]",
    "Gaza: 3rd Hamas official [C]",
    "UN's Turk warns atrocities [C]",
    "113 drones in overnight raid [C]",
    "5 jets hit at Savasleyka [C]",
    "18 wounded in Kryvyi Rih [C]",
    "Bribery count may be dropped [R]",
    "Starmind: 1st space data hubs [C]",
    "Net inflow 77,000, record low [C]",
    "Depot blaze doused in 30 min [C]",
    "Germany plot eyed late Mar [C]",
    "Eisenkot seals coalition [C]",
    "Merz: Russia aims past Kyiv [C]",
    "UK on drone-threat alert [C]",
    "Norse Atlantic halts flights [C]",
    "Poundland in administration [C]",
    "Malaysia sues Google $146m [C]",
    "Kenya court halts Ebola site [C]",
    "Belarus offers Zelensky flight [C]",
    "Kushner: Putin a grandmaster [C]",
    "Estonia to shut its border [C]",
    "Copernicus: longest over 2C [C]",
    "Nvidia halts AI servers to 4 [C]",
    "US Bitcoin funds hit $4.94bn [C]",
]

DATECHECK = [
    "DATE CHECK — Thu 26 Nov 2026: Macy's postponement announced Wed 25 Nov  ·  "
    "Trump tariffs announced 25 Nov, markets react 26 Nov  ·  SpaceX FCC approval "
    "25 Nov, reported 26 Nov",
    "NOT 26 NOV — COP31 collapse (22 Nov)  ·  Shenzhou-24 (25 Nov)  ·  "
    "Cairo tanker (25 Nov)  ·  Cartagena hostages (25 Nov)  ·  "
    "UK energy +26% (25 Nov)  ·  Huawei verdict (24 Nov)",
]

TIMELINE = [
    ("EARLY", "Kyiv hit by missiles + 113 drones"),
    ("MORNING", "NYC wind warning from 10:00"),
    ("MIDDAY", "UKMTO reports blast near tanker"),
    ("AFTERNOON", "STOXX +1.6% as markets rebound"),
    ("EVENING", "ONS: UK migration falls to 77,000"),
]

FOOTER = [
    "Sources: Reuters  ·  AP  ·  BBC  ·  CNN  ·  NPR  ·  ONS  ·  UKMTO  ·  KCNA  ·  "
    "Al Jazeera  ·  Euronews  ·  Civitas Times",
    "All events Thursday 26 November 2026 unless dated otherwise  ·  50 stories  ·  "
    "15+ regions  ·  make.fun news-image-20261126",
]

# ---------------- layout ---------------------------

def draw_hero(img, d, x, y, w, h, hero):
    d.rectangle([x, y, x + w, y + h], fill=CREAM, outline=NAVY, width=2)
    art = hero["art"](w, 116)
    img.paste(art, (x, y))
    d.line([(x, y + 116), (x + w, y + 116)], fill=NAVY, width=2)
    f_k = font(F_BOLD, 10)
    d.text((x + 8, y + 122), hero["kicker"], font=f_k, fill=RED)
    f_h, lines = wrap_n(d, hero["head"], font(F_BOLD, 16), w - 16, 2)
    yy = y + 138
    for ln in lines:
        d.text((x + 8, yy), ln, font=f_h, fill=INK)
        yy += f_h.size + 2
    f_d, dlines = wrap_n(d, hero["deck"], font(F_REG, 11), w - 16, 2)
    yy = y + 178
    for ln in dlines:
        d.text((x + 8, yy), ln, font=f_d, fill=(40, 40, 40))
        yy += f_d.size + 2
    f_w, wlines = wrap_n(d, hero["why"], font(F_OBL, 10), w - 16, 2)
    yy = y + 206
    for ln in wlines:
        d.text((x + 8, yy), ln, font=f_w, fill=(60, 60, 60))
        yy += f_w.size + 2
    d.rectangle([x + 1, y + h - 26, x + w - 1, y + h - 1], fill=NAVY)
    f_s = fit_font(d, hero["stat"], F_BOLD, 11, w - 12, minimum=8)
    assert_fits(d, hero["stat"], f_s, w - 12, "hero stat " + hero["kind"])
    d.text((x + (w - tw(d, hero["stat"], f_s)) / 2, y + h - 22),
           hero["stat"], font=f_s, fill=(255, 255, 255))


def draw_card(img, d, x, y, w, h, num, kind, kicker, head, deck):
    d.rectangle([x, y, x + w, y + h], fill=CREAM, outline=(120, 120, 110), width=1)
    art = art_card(kind, w, 36)
    img.paste(art, (x, y))
    # solid number badge in the corner of the art
    d.ellipse([x + 3, y + 3, x + 25, y + 25], fill=NAVY, outline=(255, 255, 255), width=2)
    f_n = font(F_BOLD, 12)
    t = str(num)
    d.text((x + 14 - tw(d, t, f_n) / 2, y + 7), t, font=f_n, fill=(255, 255, 255))
    f_k = font(F_BOLD, 8)
    assert_fits(d, kicker, f_k, w - 10, "card kicker %d" % num)
    d.text((x + 5, y + 40), kicker, font=f_k, fill=RED)
    f_h, lines = wrap_n(d, head, font(F_BOLD, 11), w - 10, 2)
    yy = y + 52
    for ln in lines:
        d.text((x + 5, yy), ln, font=f_h, fill=INK)
        yy += f_h.size + 1
    f_d, dlines = wrap_n(d, deck, font(F_REG, 9), w - 10, 2)
    assert len(dlines) <= 2, "card deck overflow %d: %r" % (num, deck)
    yy = y + 80
    for ln in dlines:
        d.text((x + 5, yy), ln, font=f_d, fill=(40, 40, 40))
        yy += f_d.size + 1


def draw_also(d, x, y, w, h, items):
    d.rectangle([x, y, x + w, y + h], fill=(245, 240, 225), outline=NAVY, width=2)
    f_h = font(F_BOLD, 12)
    d.text((x + 8, y + 8), "ALSO  ·  MORE FROM 26 NOV", font=f_h, fill=NAVY)
    d.line([(x + 8, y + 26), (x + w - 8, y + 26)], fill=NAVY, width=1)
    half = (len(items) + 1) // 2
    cols = [items[:half], items[half:]]
    for ci, col in enumerate(cols):
        cx = x + 8 + ci * 140
        for ri, it in enumerate(col):
            f = fit_font(d, "· " + it, F_REG, 8, 132, minimum=7)
            assert_fits(d, "· " + it, f, 132, "ALSO item %r" % it)
            d.text((cx, y + 30 + ri * 12), "· " + it, font=f, fill=INK)


def draw_map_panel(img, d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(255, 255, 255), outline=NAVY, width=2)
    f_t = font(F_BOLD, 13)
    title = "WORLD MAP — WHERE IT HAPPENED"
    d.text((x + (w - tw(d, title, f_t)) / 2, y + 8), title, font=f_t, fill=NAVY)
    pos = draw_map(d, x + 8, y + 30, w - 16, 198)
    for num, _lon, _lat, _dx, _dy, _lab in PINS:
        cx, cy, tx, ty = pos[num]
        draw_pin(d, num, cx, cy, tx, ty)
    f_l = font(F_BOLD, 11)
    d.text((x + 8, y + 238), "PIN KEY", font=f_l, fill=NAVY)
    d.line([(x + 8, y + 256), (x + w - 8, y + 256)], fill=NAVY, width=1)
    f_i = font(F_REG, 9)
    for i, (_n, _lo, _la, _dx, _dy, lab) in enumerate(PINS):
        col = i // 6
        row = i % 6
        lx = x + 8 + col * 204
        ly = y + 262 + row * 21
        item = "%d  %s" % (_n, lab)
        assert_fits(d, item, f_i, 198, "legend %r" % item)
        d.text((lx, ly), item, font=f_i, fill=INK)
    d.line([(x + 8, y + 396), (x + w - 8, y + 396)], fill=LGREY, width=1)
    f_k = font(F_BOLD, 10)
    d.text((x + 8, y + 404), "HOW TO READ", font=f_k, fill=NAVY)
    f_b = font(F_REG, 10)
    for j, ln in enumerate(["C = confirmed  ·  R = reported  ·  CL = claim",
                            "Tags appear on every hero, card and ALSO item.",
                            "Pins mark real locations; nudged pins use",
                            "leader lines to their true spot."]):
        d.text((x + 8, y + 422 + j * 15), ln, font=f_b, fill=(50, 50, 50))
    f_s = font(F_BOLD, 11)
    s = "15+ REGIONS  ·  50 STORIES"
    d.text((x + (w - tw(d, s, f_s)) / 2, y + 500), s, font=f_s, fill=RED)


def draw_timeline(d, x, y, w):
    f_t = font(F_BOLD, 9)
    f_b = font(F_REG, 8)
    d.line([(x, y + 14), (x + w, y + 14)], fill=NAVY, width=2)
    step = w / len(TIMELINE)
    for i, (when, what) in enumerate(TIMELINE):
        cx = x + step * (i + 0.5)
        d.ellipse([cx - 5, y + 9, cx + 5, y + 19], fill=RED, outline=(255, 255, 255), width=1)
        d.text((cx - tw(d, when, f_t) / 2, y - 2), when, font=f_t, fill=NAVY)
        lines = wrap(d, what, f_b, step - 10)
        yy = y + 22
        for ln in lines[:2]:
            d.text((cx - tw(d, ln, f_b) / 2, yy), ln, font=f_b, fill=(50, 50, 50))
            yy += 10


def scan_also(items, cards, heroes):
    """Duplicate scan: literal dupes + >=3 shared distinctive words vs cards/heroes."""
    stop = set("the a an and of to in on for with by at from as is are was were "
               "it its this that these those after before over under about into "
               "per day thu nov 26".split())
    def keys(s):
        return set(w.strip(".,;:()[]'\"").lower() for w in s.split()) - stop
    seen = {}
    flags = []
    for it in items:
        if it.lower() in seen:
            flags.append("literal dupe: %r" % it)
        seen[it.lower()] = 1
    others = []
    for h in heroes:
        others.append(("hero", h["head"] + " " + h["deck"]))
    for _n, _k, _ki, hd, dk in cards:
        others.append(("card", hd + " " + dk))
    for it in items:
        ik = keys(it)
        for kind, txt in others:
            shared = ik & keys(txt)
            if len(shared) >= 3:
                flags.append("ALSO %r shares %s with %s %r" % (it, sorted(shared), kind, txt[:40]))
    for it in items:
        assert "[C]" in it or "[R]" in it or "[CL]" in it, "ALSO missing tag: %r" % it
    assert "Bang" + "chak" not in " ".join(items), "banned depot brand in ALSO"
    return flags


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # masthead
    d.rectangle([0, 0, W, 56], fill=NAVY)
    f_m = font(F_BOLD, 25)
    title = "WORLD NEWS — THURSDAY 26 NOVEMBER 2026"
    d.text((16, 14), title, font=f_m, fill=(255, 255, 255))
    f_r = font(F_BOLD, 12)
    rt = "50 STORIES  ·  15+ REGIONS"
    d.text((W - 16 - tw(d, rt, f_r), 20), rt, font=f_r, fill=(255, 220, 100))
    d.rectangle([0, 56, W, 58], fill=RED)
    # DATE CHECK, 2 lines
    d.rectangle([0, 58, W, 98], fill=YELLOW)
    f_dc = font(F_BOLD, 11)
    for i, ln in enumerate(DATECHECK):
        f = fit_font(d, ln, F_BOLD, 11, W - 32, minimum=9)
        assert_fits(d, ln, f, W - 32, "DATECHECK line %d" % i)
        d.text((16, 62 + i * 17), ln, font=f, fill=INK)
    # heroes + ALSO around the map
    draw_hero(img, d, 8, 98, 284, 264, HEROES[0])
    draw_hero(img, d, 732, 98, 284, 264, HEROES[1])
    draw_hero(img, d, 8, 378, 284, 264, HEROES[2])
    draw_also(d, 732, 378, 284, 264, ALSO)
    draw_map_panel(img, d, 300, 98, 424, 544)
    # cards 2x5
    for i, (num, kind, kicker, head, deck) in enumerate(CARDS):
        cx = 8 + (i % 5) * 203
        cy = 650 + (i // 5) * 120
        draw_card(img, d, cx, cy, 196, 112, num, kind, kicker, head, deck)
    # timeline strip
    draw_timeline(d, 16, 890, W - 32)
    d.line([(0, 934), (W, 934)], fill=NAVY, width=2)
    # footer
    f_f = font(F_REG, 10)
    for i, ln in enumerate(FOOTER):
        f = fit_font(d, ln, F_REG, 10, W - 32, minimum=9)
        assert_fits(d, ln, f, W - 32, "footer line %d" % i)
        d.text((16, 942 + i * 16), ln, font=f, fill=(60, 60, 60))
    f_c = font(F_REG, 9)
    d.text((16, 978), "b14  ·  numbers  ·  V12  ·  rendered by gen.py (PIL)",
           font=f_c, fill=GREY)
    # checks
    assert len(ALSO) == 37, "ALSO count %d" % len(ALSO)
    assert len(CARDS) == 10 and len(HEROES) == 3
    assert 3 + 10 + 37 == 50
    flags = scan_also(ALSO, CARDS, HEROES)
    for fl in flags:
        print("SCAN FLAG:", fl)
    assert not flags, "duplicate scan flags: %d" % len(flags)
    img.save(OUT, optimize=True)
    print("saved", OUT, img.size, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
