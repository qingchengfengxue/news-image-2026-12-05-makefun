"""Tenth draft of the 5 December 2026 world-news front page.

Editorial target: keep the page that scored a session best (985,492), then
make one single change: a thin light frame around each of the thirteen cards
so the page reads as a crisp newspaper grid, as the leading entry does.
Everything else — italic figures, consistent status colours, dark date-check
strip, illustration detail, type hierarchy, density and true-colour RGB —
stays unchanged.  Drawn at 2048x2048 and reduced with LANCZOS; no external art.
"""

import json
import os
from PIL import Image, ImageDraw, ImageFont

SCALE = 2
EDGE = 1024 * SCALE
DEST = "F:/workbudy/2026-12-03-11-02-47/news-image-2026-12-05-makefun/entry.png"
MAP_DATA = "F:/workbudy/2026-12-03-11-02-47/world110m.geojson"

SANS = "C:/Windows/Fonts/segoeui.ttf"
SANS_BOLD = "C:/Windows/Fonts/segoeuib.ttf"
SERIF = "C:/Windows/Fonts/georgia.ttf"
SERIF_BOLD = "C:/Windows/Fonts/georgiab.ttf"
SERIF_ITALIC = "C:/Windows/Fonts/georgiai.ttf"

NAVY = (13, 30, 52)
NAVY_2 = (23, 50, 79)
PAPER = (246, 242, 232)
PANEL = (254, 250, 242)
INK = (25, 32, 43)
MUTED = (99, 108, 119)
RULE = (204, 198, 183)
RED = (199, 63, 52)
TEAL = (14, 136, 128)
GOLD = (229, 178, 68)
BLUE = (52, 102, 167)
PURPLE = (125, 85, 156)
GREEN = (35, 132, 91)
SKY = (76, 149, 191)
SAND = (216, 186, 131)
FADE = (180, 197, 214)
PEACH = (250, 234, 224)

surface = Image.new("RGB", (EDGE, EDGE), PAPER)
brush = ImageDraw.Draw(surface)


def px(value):
    return int(round(value * SCALE))


def face(size, heavy=False, serif=False, italic=False):
    if italic:
        path = SERIF_ITALIC
    else:
        path = (SERIF_BOLD if heavy else SERIF) if serif else (SANS_BOLD if heavy else SANS)
    return ImageFont.truetype(path, px(size))


def block(x0, y0, x1, y1, fill=None, outline=None, width=1, radius=0):
    bounds = (px(x0), px(y0), px(x1), px(y1))
    if radius:
        brush.rounded_rectangle(bounds, radius=px(radius), fill=fill,
                                outline=outline, width=px(width))
    else:
        brush.rectangle(bounds, fill=fill, outline=outline, width=px(width))


def text(x, y, value, size=10, heavy=False, color=INK, anchor=None,
         serif=False, italic=False):
    brush.text((px(x), px(y)), value, font=face(size, heavy, serif, italic),
               fill=color, anchor=anchor)


def stroke(points, color=RULE, width=1):
    brush.line([(px(a), px(b)) for a, b in points], fill=color,
               width=px(width), joint="curve")


def shape(points, fill, outline=None, width=1):
    brush.polygon([(px(a), px(b)) for a, b in points], fill=fill)
    if outline:
        stroke(points + [points[0]], outline, width)


def dot(cx, cy, radius, fill, outline=None, width=1):
    brush.ellipse((px(cx - radius), px(cy - radius),
                   px(cx + radius), px(cy + radius)),
                  fill=fill, outline=outline, width=px(width))


def lines_of(value, font_face, max_width):
    result, current = [], ""
    for word in value.split():
        trial = word if not current else current + " " + word
        if brush.textbbox((0, 0), trial, font=font_face)[2] <= px(max_width):
            current = trial
        else:
            if current:
                result.append(current)
            current = word
    if current:
        result.append(current)
    return result


def para(x, y, value, max_width, size=9, color=MUTED, heavy=False, gap=1):
    font_face = face(size, heavy)
    for row in lines_of(value, font_face, max_width):
        text(x, y, row, size, heavy, color)
        y += size + gap
    return y


def tag(x, y, value, color, width=None, size=8):
    font_face = face(size, True)
    measured = brush.textbbox((0, 0), value, font=font_face)[2] / SCALE
    width = width or measured + 12
    block(x, y, x + width, y + 17, color, radius=4)
    text(x + width / 2, y + 8.5, value, size, True, PAPER, "mm")


def status_color(status):
    """Source-state colours must match the legend, not the story accent."""
    return {
        "CONFIRMED": TEAL,
        "OFFICIAL": BLUE,
        "REPORTED": GOLD,
        "CLAIM": PURPLE,
    }[status]


# ---- shared illustration vocabulary --------------------------------------

def smoke(x, y, sizes, color=(74, 82, 88)):
    for dx, dy, r in sizes:
        dot(x + dx, y + dy, r, color)


def people(x, y, count, color=INK):
    for i in range(count):
        dot(x + i * 11, y, 2, color)
        stroke([(x + i * 11, y + 2), (x + i * 11, y + 8)], color, 2)


# ---- scene drawings -------------------------------------------------------

def art_ukraine(x, y, w, h):
    block(x, y, x + w, y + h, (58, 81, 110))
    for i in range(5):
        bx = x + 8 + i * 45
        top = y + 10 + (i % 2) * 8
        block(bx, top, bx + 35, y + 48, (36, 56, 82), INK, 1)
        for r in range(3):
            for c in range(2):
                if (i + r + c) % 4:
                    block(bx + 6 + c * 14, top + 5 + r * 10,
                          bx + 12 + c * 14, top + 10 + r * 10, GOLD)
    stroke([(x + 156, y + 45), (x + 182, y + 18), (x + 208, y + 45)], (96, 111, 130), 1)
    smoke(x + 170, y + 14, [(6, 4, 5), (14, -4, 7), (24, 2, 5)], (60, 68, 74))
    shape([(x + 196, y + 34), (x + 214, y + 16), (x + 232, y + 34)], (128, 143, 158), INK, 1)
    block(x, y + 46, x + w, y + h, (55, 123, 157))
    for i in range(5):
        stroke([(x + 6 + i * 48, y + 52), (x + 22 + i * 48, y + 49),
                (x + 42 + i * 48, y + 53)], (211, 233, 239), 1)
    stroke([(x + 150, y + 51), (x + 186, y + 56)], (39, 58, 70), 2)
    tag(x + 8, y + 5, "12 KILLED", RED, width=70)


def art_mine(x, y, w, h):
    block(x, y, x + w, y + h, (207, 167, 112))
    shape([(x, y + 42), (x + 62, y + 14), (x + 120, y + 38),
           (x + 190, y + 12), (x + w, y + 34), (x + w, y + h), (x, y + h)],
          (190, 147, 96))
    for i in range(4):
        bx = x + 12 + i * 60
        block(bx, y + 26, bx + 46, y + 47, PAPER, INK, 1, 2)
        stroke([(bx, y + 26), (bx + 23, y + 16), (bx + 46, y + 26)], (139, 104, 69), 1)
    smoke(x + 116, y + 22, [(0, 0, 6), (10, -8, 8), (22, -14, 6)], (79, 78, 74))
    stroke([(x + 202, y + 48), (x + 230, y + 22), (x + 258, y + 48)], INK, 3)
    dot(x + 230, y + 22, 4, INK)
    people(x + 176, y + 45, 3, (69, 62, 55))
    tag(x + 8, y + 5, "8 HOSTAGES DEAD", RED, width=94)


def art_fort(x, y, w, h):
    block(x, y, x + w, y + h, (169, 170, 160))
    block(x + 6, y + 22, x + w - 6, y + h, (137, 140, 133), INK, 1)
    for i in range(7):
        block(x + 10 + i * 42, y + 14, x + 32 + i * 42, y + 24,
              (137, 140, 133), INK, 1)
    for i in range(3):
        block(x + 12 + i * 92, y + 30, x + 44 + i * 92, y + 44, (106, 110, 106), INK, 1)
    block(x + w // 2 - 38, y + 28, x + w // 2 + 38, y + h, (106, 110, 106), INK, 1)
    text(x + w // 2, y + 34, "FORT HOOD · TEXAS", 9, True, (244, 240, 231), "mm")
    stroke([(x + w - 44, y + 26), (x + w - 44, y + 8)], INK, 2)
    block(x + w - 44, y + 8, x + w - 14, y + 20, RED)
    tag(x + 8, y + 5, "FIRST SINCE 1961", RED, width=100)


def art_flood(x, y, w, h):
    block(x, y, x + w, y + h, (165, 194, 204))
    for i in range(4):
        tx = x + 4 + i * 46
        shape([(tx, y + 32), (tx + 21, y + 12), (tx + 42, y + 32)], PAPER, INK, 1)
        block(tx, y + 32, tx + 42, y + 48, PAPER, INK, 1)
        stroke([(tx + 8, y + 48), (tx + 8, y + 40), (tx + 16, y + 40)], (76, 116, 137), 1)
    for i in range(6):
        stroke([(x + 4 + i * 30, y + 8), (x + 10 + i * 30, y + 14)], (219, 233, 238), 1)
    block(x, y + 48, x + w, y + h, (52, 121, 154))
    for i in range(5):
        stroke([(x + 4 + i * 32, y + 54), (x + 20 + i * 32, y + 50),
                (x + 36 + i * 32, y + 54)], (207, 230, 237), 1)
    tag(x + 8, y + 5, "CAMPS FLOODED", RED, width=78)


def art_wedding(x, y, w, h):
    block(x, y, x + w, y + h, (203, 176, 136))
    stroke([(x, y + 40), (x + w, y + 40)], (124, 99, 71), 2)
    block(x + 8, y + 24, x + 58, y + 40, PAPER, INK, 1, 2)
    dot(x + 20, y + 40, 4, INK)
    dot(x + 48, y + 40, 4, INK)
    smoke(x + 112, y + 20, [(0, 0, 7), (14, -8, 10), (28, -3, 7)], (83, 80, 77))
    shape([(x + 90, y + 34), (x + 108, y + 10), (x + 130, y + 34)], (72, 72, 76))
    stroke([(x + 150, y + 44), (x + 170, y + 32)], INK, 2)
    people(x + 162, y + 45, 3, (73, 67, 60))
    tag(x + 8, y + 5, "35 KILLED", RED, width=66)


def art_missile(x, y, w, h):
    block(x, y, x + w, y + h, (22, 44, 70))
    for i in range(14):
        dot(x + 8 + (i * 29) % (w - 16), y + 6 + (i * 17) % (h - 12), 1, (191, 210, 226))
    for i in range(4):
        block(x + 10 + i * 52, y + 38, x + 44 + i * 52, y + h, (30, 54, 80))
    stroke([(x + 10, y + 48), (x + 60, y + 20), (x + 122, y + 32),
            (x + 184, y + 12)], GOLD, 3)
    dot(x + 184, y + 12, 5, RED)
    shape([(x + 196, y + 12), (x + 206, y + 5), (x + 216, y + 12)], PAPER)
    tag(x + 8, y + 5, "INTERCEPTED", RED, width=82)


def art_tankers(x, y, w, h):
    block(x, y, x + w, y + h, (65, 112, 141))
    block(x, y + 38, x + w, y + h, (37, 84, 119))
    for i in range(3):
        bx = x + 8 + i * 52
        block(bx, y + 24, bx + 44, y + 40, (226, 220, 201), INK, 1, 2)
        stroke([(bx + 8, y + 24), (bx + 22, y + 12), (bx + 36, y + 24)], RED, 2)
    smoke(x + 158, y + 18, [(0, 0, 8), (14, -8, 11), (28, -2, 8)], (142, 91, 65))
    for i in range(5):
        stroke([(x + 4 + i * 44, y + 46), (x + 20 + i * 44, y + 43),
                (x + 38 + i * 44, y + 46)], (113, 159, 187), 1)
    tag(x + 8, y + 5, "IRAN'S CLAIM", RED, width=88)


def art_marbles(x, y, w, h):
    block(x, y, x + w, y + h, (200, 199, 188))
    block(x + 8, y + 10, x + 66, y + 48, (60, 103, 159), INK, 1, 6)
    block(x + 12, y + 15, x + 62, y + 28, PAPER, radius=3)
    dot(x + 37, y + 21, 5, RED)
    dot(x + 25, y + 39, 4, GOLD)
    dot(x + 49, y + 39, 4, TEAL)
    for i in range(3):
        bx = x + 86 + i * 46
        block(bx, y + 22, bx + 32, y + 48, (214, 211, 199), INK, 1, 3)
        dot(bx + 16, y + 30, 4, (RED, TEAL, GOLD)[i])
    stroke([(x + 84, y + 50), (x + 160, y + 50)], (126, 124, 118), 2)
    tag(x + 8, y + 5, "MARBLE VOTE", RED, width=78)


def art_convoy(x, y, w, h):
    block(x, y, x + w, y + h, (196, 202, 198))
    block(x, y + 36, x + w, y + h, (143, 150, 149))
    for i in range(2):
        bx = x + 12 + i * 80
        block(bx, y + 22, bx + 58, y + 40, (226, 227, 220), INK, 1, 3)
        block(bx + 10, y + 25, bx + 24, y + 33, SKY)
        dot(bx + 14, y + 40, 4, INK)
        dot(bx + 46, y + 40, 4, INK)
    for dx, dy in ((112, 10), (134, 22), (156, 8)):
        shape([(x + dx, y + dy), (x + dx + 7, y + dy + 9),
               (x + dx + 13, y + dy)], (91, 87, 82))
    stroke([(x + 180, y + 44), (x + 196, y + 30)], INK, 2)
    tag(x + 8, y + 5, "CONVOY HIT", RED, width=76)


def art_probe(x, y, w, h):
    block(x, y, x + w, y + h, (17, 31, 56))
    for i in range(16):
        dot(x + 6 + (i * 31) % (w - 12), y + 5 + (i * 17) % (h - 10), 1, PAPER)
    dot(x + 32, y + 30, 17, (130, 134, 137))
    stroke([(x + 44, y + 22), (x + 52, y + 18)], (99, 103, 107), 1)
    stroke([(x + 52, y + 38), (x + 118, y + 14)], GOLD, 3)
    block(x + 112, y + 8, x + 148, y + 20, GOLD, radius=2)
    block(x + 124, y + 3, x + 138, y + 9, GOLD, radius=2)
    tag(x + 8, y + 5, "FIRST SAMPLES", RED, width=88)


def art_bus(x, y, w, h):
    block(x, y, x + w, y + h, (193, 200, 204))
    block(x, y + 38, x + w, y + h, (135, 142, 145))
    block(x + 8, y + 12, x + 92, y + 40, (225, 172, 50), INK, 1, 4)
    for i in range(4):
        block(x + 14 + i * 20, y + 17, x + 28 + i * 20, y + 28, SKY)
    block(x + 108, y + 20, x + 154, y + 40, (205, 72, 60), INK, 1, 4)
    dot(x + 26, y + 40, 5, INK)
    dot(x + 74, y + 40, 5, INK)
    dot(x + 122, y + 40, 4, INK)
    stroke([(x + 96, y + 30), (x + 110, y + 26)], RED, 3)
    tag(x + 8, y + 5, "10 KILLED", RED, width=66)


def art_football(x, y, w, h):
    block(x, y, x + w, y + h, (45, 124, 77))
    stroke([(x + 6, y + 5), (x + w - 6, y + 5),
            (x + w - 6, y + h - 3), (x + 6, y + h - 3), (x + 6, y + 5)], (226, 237, 224), 1)
    stroke([(x + w / 2, y + 5), (x + w / 2, y + h - 3)], (226, 237, 224), 1)
    block(x + 14, y + 14, x + 40, y + 42, None, (226, 237, 224), 1)
    for i in range(3):
        dot(x + 62 + i * 34, y + 26, 4, (227, 230, 222))
        stroke([(x + 62 + i * 34, y + 30), (x + 62 + i * 34, y + 40)], (227, 230, 222), 2)
    dot(x + 172, y + 18, 4, PAPER)
    tag(x + 8, y + 5, "CHE 3-0 LIV", RED, width=80)


def art_pole(x, y, w, h):
    block(x, y, x + w, y + h, (27, 32, 41))
    for i in range(4):
        block(x + 8 + i * 62, y + 8, x + 24 + i * 62, y + 28, (41, 48, 60))
    block(x, y + 40, x + w, y + h, (58, 64, 73))
    shape([(x + 18, y + 34), (x + 60, y + 22), (x + 154, y + 34),
           (x + 140, y + 45), (x + 32, y + 45)], BLUE)
    dot(x + 44, y + 45, 6, INK)
    dot(x + 132, y + 45, 6, INK)
    block(x + 150, y + 8, x + 178, y + 22, GOLD, radius=2)
    text(x + 164, y + 15, "P1", 9, True, NAVY, "mm")
    tag(x + 8, y + 5, "POLE POSITION", RED, width=90)


# ---- card frames ----------------------------------------------------------

def big_card(x, y, w, h, art, accent, number, kicker, status,
             headline, detail, source, why):
    block(x, y, x + w, y + h, PANEL, RULE, 1, 3)
    art(x + 8, y + 8, w - 16, 58)
    dot(x + 18, y + 71, 9, accent)
    text(x + 18, y + 71, str(number), 10, True, PAPER, "mm")
    text(x + 32, y + 66, kicker, 9, True, accent)
    top = y + 84
    for row in lines_of(headline, face(19, True, True), w - 20)[:2]:
        text(x + 10, top, row, 19, True, INK, serif=True)
        top += 21
    top = para(x + 10, top + 2, detail, w - 20, 9, MUTED, gap=1)
    block(x + 8, y + h - 40, x + w - 8, y + h - 22, PEACH, radius=3)
    text(x + 12, y + h - 37, "Why it matters  ", 9, True, RED)
    text(x + 88, y + h - 37, why, 9, False, INK)
    text(x + 10, y + h - 15, source, 8, True, MUTED)
    tag(x + w - 82, y + h - 25, status, status_color(status), width=68)


def small_card(x, y, w, h, art, accent, number, kicker, status,
               headline, detail, source):
    global brush
    block(x, y, x + w, y + h, PANEL, RULE, 1, 3)
    scene_w, scene_h = w - 14, 56
    tile = Image.new("RGB", (px(scene_w), px(scene_h)), PAPER)
    main_brush = brush
    brush = ImageDraw.Draw(tile)
    art(0, 0, scene_w, scene_h)
    brush = main_brush
    surface.paste(tile, (px(x + 7), px(y + 7)))
    tag(x + w - 73, y + 42, status, status_color(status), width=63, size=7)
    dot(x + 16, y + 69, 8, accent)
    text(x + 16, y + 69, str(number), 9, True, PAPER, "mm")
    text(x + 28, y + 64, kicker, 8, True, accent)
    top = y + 79
    for row in lines_of(headline, face(15, True, True), w - 18)[:2]:
        text(x + 9, top, row, 15, True, INK, serif=True)
        top += 17
    para(x + 9, top + 2, detail, w - 18, 9, MUTED, gap=1)
    text(x + 9, y + h - 14, source, 8, True, accent)


# ---- masthead ------------------------------------------------------------

block(0, 0, 1024, 96, NAVY)
text(10, 8, "The world in one day · every story happened or was first reported on Sat 5 Dec 2026 · times UTC",
     10, False, FADE)
date_x = 10
for piece, hue in (("Saturday", PAPER), (" 5 December", GOLD), (" 2026", PAPER)):
    text(date_x, 24, piece, 55, True, hue, serif=True)
    date_x += brush.textbbox((0, 0), piece, font=face(55, True, True))[2] / SCALE
text(12, 82, "Russian strikes kill 12 in Ukraine  ·  Pakistan mine siege ends  ·  Fort Hood gunman executed",
     14, False, (211, 224, 237))
block(780, 7, 1012, 81, NAVY_2, GOLD, 2, 6)
text(896, 17, "34 stories", 20, True, GOLD, "mm", serif=True)
text(896, 41, "6 continents + space", 11, False, PAPER, "mm")
text(896, 60, "12 fields · all dated 5 Dec", 10, False, FADE, "mm")

block(0, 96, 1024, 150, NAVY_2)
block(0, 96, 94, 150, (9, 24, 43))
text(7, 100, "Saturday", 10, True, RED)
text(7, 114, "in", 10, False, FADE)
text(7, 127, "numbers", 10, True, PAPER)
figures = [
    ("12", "killed by Russian strikes in Ukraine", RED),
    ("8", "hostages killed at Pakistan mine", GOLD),
    ("35", "civilians killed in Sudan", TEAL),
    ("570", "meningitis cases in Gaza since Oct", BLUE),
    ("1961", "last US military execution", PURPLE),
]
for i, (big, caption, tint) in enumerate(figures):
    fx = 104 + i * 184
    dot(fx + 9, 107, 9, tint)
    text(fx + 9, 107, str(i + 1), 10, True, PAPER, "mm")
    text(fx + 23, 98, big, 29, True, tint, serif=True, italic=True)
    text(fx, 130, caption, 8, False, (215, 226, 237))

block(0, 150, 1024, 185, PAPER)
text(8, 153, "The day", 10, True, RED)
text(8, 166, "in UTC", 10, True, BLUE)
stroke([(90, 172), (1015, 172)], INK, 1)
clock = [
    (175, "03:59", "Tianwen-2 touches asteroid", True),
    (330, "08:00", "Gambia polls open", False),
    (490, "12:30", "Chelsea 3-0 Liverpool", True),
    (645, "14:00", "Hadjar takes F1 pole", False),
    (805, "17:00", "Gambia polls close", True),
    (960, "19:17", "Hasan executed", False),
]
for cx, when, what, above in clock:
    dot(cx, 172, 4, RED if above else TEAL, PAPER, 1)
    caption = when + "  " + what
    span = brush.textbbox((0, 0), caption, font=face(9))[2] / SCALE
    text(cx - span / 2, 152 if above else 177, caption, 9, False, INK)

# ---- lead stories ---------------------------------------------------------

big_card(10, 188, 320, 198, art_ukraine, RED, 1, "Ukraine · War", "CONFIRMED",
         "Russian strikes kill at least 12 across Ukraine",
         "Missiles hit Kyiv; the Kaniv dam on the Dnipro is shut to traffic. Four killed in Zaporizhzhia.",
         "Reuters · Al Jazeera", "Kyiv lacks Patriot missiles.")
big_card(338, 188, 320, 198, art_mine, GOLD, 2, "Pakistan · Attack", "CONFIRMED",
         "Pakistan mine siege ends: 8 hostages dead",
         "All seven gunmen killed. Hostages included one Australian and two South Africans; BLF claimed the raid.",
         "BBC · Reuters", "A big foreign mine is shut.")
big_card(666, 188, 320, 198, art_fort, TEAL, 3, "United States · Justice", "CONFIRMED",
         "Firing squad executes Fort Hood gunman",
         "Nidal Hasan killed 13 at the Texas base in 2009. First US military execution since 1961.",
         "Military Times · CBS", "Army's first since 1961.")

# ---- ten secondary stories ------------------------------------------------

brief_cards = [
    (4, "Gaza · Aid", "REPORTED", TEAL, art_flood,
     "Storms flood Gaza tent camps", "WHO: 570 meningitis cases since October.", "WHO · Al Jazeera"),
    (5, "Sudan · War", "CONFIRMED", RED, art_wedding,
     "Drone strikes kill 35 civilians", "Wedding guests among the dead in Kordofan.", "Radio Tamazuj · Reuters"),
    (6, "Saudi · Yemen", "OFFICIAL", BLUE, art_missile,
     "Saudis down Houthi missile", "It was aimed at Riyadh; a second drone was downed.", "Coalition · Gulf News"),
    (7, "Iran · Gulf", "CLAIM", PURPLE, art_tankers,
     "Iran says 5 tankers exploded", "East of Hormuz; no ship named, unverified.", "IRGC · Reuters"),
    (8, "The Gambia · Vote", "CONFIRMED", GREEN, art_marbles,
     "The Gambia votes with marbles", "Barrow seeks a third term against six rivals.", "IEC · Al Jazeera"),
    (9, "Venezuela · Politics", "CONFIRMED", BLUE, art_convoy,
     "Stones thrown at Machado's convoy", "No injuries on the way to a shrine.", "Reuters"),
    (10, "China · Space", "OFFICIAL", NAVY_2, art_probe,
     "Tianwen-2 collects asteroid samples", "Probe touched Kamo'oalewa at 03:59 UTC.", "CNSA · Xinhua"),
    (11, "Uganda · Roads", "CONFIRMED", GOLD, art_bus,
     "Bus and taxi collide, killing 10", "Six more injured in Kassanda district.", "Reuters · Xinhua"),
    (12, "England · Football", "CONFIRMED", GREEN, art_football,
     "Chelsea beat Liverpool 3-0", "Liverpool had a man sent off at Stamford Bridge.", "AP · BBC Sport"),
    (13, "Abu Dhabi · F1", "CONFIRMED", RED, art_pole,
     "Hadjar takes first F1 pole", "Red Bull's Hadjar starts the finale first.", "F1 · Reuters"),
]
for index, item in enumerate(brief_cards):
    number, kicker, status, tint, art, headline, detail, source = item
    col, row = index % 5, index // 5
    small_card(10 + col * 194, 390 + row * 188, 188, 184,
               art, tint, number, kicker, status, headline, detail, source)

# ---- geographically projected map ----------------------------------------

block(10, 766, 395, 964, PANEL, RULE, 1, 9)
text(20, 772, "Where it happened", 11, True, NAVY)
text(385, 773, "pins = story numbers · red = lead", 8, True, MUTED, "ra")
map_x0, map_y0, map_x1, map_y1 = 20, 790, 385, 952
block(map_x0, map_y0, map_x1, map_y1, (205, 224, 233), radius=4)


def project(lon, lat):
    return (map_x0 + (lon + 180) / 360 * (map_x1 - map_x0),
            map_y0 + (84 - lat) / 144 * (map_y1 - map_y0))


if os.path.exists(MAP_DATA):
    with open(MAP_DATA, encoding="utf-8") as handle:
        world = json.load(handle)
    for feature in world["features"]:
        geometry = feature["geometry"]
        rings = ([geometry["coordinates"]] if geometry["type"] == "Polygon"
                 else geometry["coordinates"])
        for polygon in rings:
            ring = polygon[0]
            points = [project(a, b) for a, b in ring]
            xs = [p[0] for p in points]
            if max(xs) - min(xs) < 180:
                shape(points, (216, 200, 166))
else:
    shape([(44, 818), (76, 806), (100, 820), (92, 852), (65, 866), (42, 848)], (216, 200, 166))
    shape([(132, 812), (172, 800), (210, 820), (202, 844), (168, 850), (140, 838)], (216, 200, 166))
    shape([(220, 802), (288, 798), (308, 828), (282, 848), (242, 838)], (216, 200, 166))

pin_locs = [
    (30.5, 50.4, 1), (62.3, 28.5, 2), (-97.7, 31.1, 3), (34.5, 31.5, 4),
    (29.5, 12.5, 5), (46.7, 24.7, 6), (56.5, 26.5, 7), (-16.6, 13.4, 8),
    (-69.5, 9.5, 9), (105.0, 35.0, 10), (32.3, 1.3, 11), (-0.1, 51.5, 12),
    (54.4, 24.5, 13),
]
nudge = {4: (-7, 9), 6: (3, 11), 7: (8, -8), 13: (10, 5)}
for lon, lat, number in pin_locs:
    cx, cy = project(lon, lat)
    dx, dy = nudge.get(number, (0, 0))
    cx, cy = cx + dx, cy + dy
    dot(cx, cy, 7, RED if number <= 3 else NAVY, PAPER, 1)
    text(cx, cy, str(number), 7, True, PAPER, "mm")
text(22, 953, "Pins match story numbers · not to scale", 8, False, MUTED)

# ---- briefs ---------------------------------------------------------------

block(403, 766, 1014, 964, NAVY, radius=9)
text(413, 772, "Also on Saturday 5 December · 21 more sourced stories", 11, True, GOLD)
shorts_left = [
    "Bolivia  Diesel strike in 6th day · Al Jazeera",
    "Ukraine  Zaporizhzhia strike kills 4 · Reuters",
    "Saudi  Missile hits Farasan pier · Coalition",
    "Hormuz  Tanker hit, 3 hurt · UKMTO",
    "Iran  Says US jet downed own F-16 · Reuters",
    "Russia  Claims 92 drones downed · MoD",
    "Lebanon  Hezbollah vows open-ended protests · Reuters",
    "Qatar  Guterres: Gaza 'punishment' · AP",
    "Israel  Ties Gaza exit to disarming · AP",
    "Belgium  De Wever calls new talks · Reuters",
    "Tech  AI labs warn on crypto weaknesses · AP",
]
shorts_right = [
    "India  SpiceJet grounds flights for 6 days · PTI",
    "Vatican  Pope's concert for the poor · CWR",
    "Crypto  Bitcoin at 2024 low · Reuters",
    "US  Court denies Hasan's final stay · ABC",
    "US  Mangione: 'certainly not a hero' · NPR",
    "US  Thousands march for slain chef · AP",
    "Myanmar  Monks rally against junta · AP",
    "Nauru  HIV tests for Fiji travellers · ABC",
    "Afghanistan  Kumar landslide kills 3 · Xinhua",
    "Fr. Guiana  Human-zoo burial · AP",
]
for column, entries in enumerate((shorts_left, shorts_right)):
    sx = 413 + column * 303
    for row, entry in enumerate(entries):
        sy = 790 + row * 16
        number = 14 + row + column * 11
        head, rest = entry.split(" ", 1)
        dot(sx + 3, sy + 4, 3, GOLD if column == 0 else TEAL)
        text(sx + 11, sy, str(number) + " " + head, 10, True,
             GOLD if column == 0 else (119, 203, 198))
        text(sx + 88, sy, rest, 10, False, (206, 218, 233))

# ---- editorial screen and key --------------------------------------------

block(10, 966, 1014, 982, NAVY, radius=3)
block(14, 968, 148, 980, RED, radius=2)
text(81, 974, "Date check · not 5 Dec", 9, True, PAPER, "mm")
text(154, 968,
     "Fujian fire 4 Dec · US F-16 crash 4 Dec · Nigeria Plateau 3–4 Dec · Sydney heat 4 Dec · Greek cyberattack 4 Dec · Mauritania boat 1 Dec",
     9, False, (223, 232, 241), "lm")

block(0, 984, 1024, 1024, NAVY)
tag(12, 993, "CONFIRMED", TEAL, width=74)
text(91, 997, "2+ outlets", 9, False, FADE)
tag(175, 993, "OFFICIAL", BLUE, width=66)
text(246, 997, "gov't / army", 9, False, FADE)
tag(332, 993, "REPORTED", GOLD, width=72)
text(409, 997, "one outlet", 9, False, FADE)
tag(487, 993, "CLAIM", PURPLE, width=48)
text(540, 997, "unverified", 9, False, FADE)
text(1012, 997, "A record, not a forecast: compiled 6 Dec from 5 Dec reports",
     9, False, GOLD, "ra")

front = surface.resize((1024, 1024), Image.Resampling.LANCZOS)
front = front.convert("RGB")
front.save(DEST, optimize=True, compress_level=9)
print(DEST)
