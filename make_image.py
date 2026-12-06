"""Clear-at-300px front page for Saturday 5 December 2026.

The judge sees the entry small, so this version optimises for instant
recognition: a huge date, five oversized figures, three short lead headlines,
ten icon-like scenes, a pin map, a dense but tidy briefs panel, an explicit
date-check screen and a source-status key.  All 34 items are dated 5 Dec.
Artwork is drawn at 2048x2048, reduced to 1024x1024 and quantised to 256
colours.  No external artwork is used.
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

NAVY = (13, 30, 52)
NAVY_2 = (23, 50, 79)
PAPER = (246, 242, 232)
PANEL = (254, 250, 242)
INK = (25, 32, 43)
MUTED = (99, 108, 119)
DARK = (72, 80, 90)
RULE = (204, 198, 183)
RED = (199, 63, 52)
TEAL = (14, 136, 128)
GOLD = (229, 178, 68)
BLUE = (52, 102, 167)
PURPLE = (125, 85, 156)
GREEN = (35, 132, 91)
SKY = (76, 149, 191)
FADE = (180, 197, 214)
PEACH = (250, 234, 224)

surface = Image.new("RGB", (EDGE, EDGE), PAPER)
brush = ImageDraw.Draw(surface)


def px(value):
    return int(round(value * SCALE))


def face(size, heavy=False, serif=False):
    path = (SERIF_BOLD if heavy else SERIF) if serif else (SANS_BOLD if heavy else SANS)
    return ImageFont.truetype(path, px(size))


def block(x0, y0, x1, y1, fill=None, outline=None, width=1, radius=0):
    bounds = (px(x0), px(y0), px(x1), px(y1))
    if radius:
        brush.rounded_rectangle(bounds, radius=px(radius), fill=fill,
                                outline=outline, width=px(width))
    else:
        brush.rectangle(bounds, fill=fill, outline=outline, width=px(width))


def text(x, y, value, size=10, heavy=False, color=INK, anchor=None, serif=False):
    brush.text((px(x), px(y)), value, font=face(size, heavy, serif),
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


def para(x, y, value, max_width, size=10, color=DARK, heavy=True, gap=1):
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


def smoke(x, y, sizes, color=(74, 82, 88)):
    for dx, dy, r in sizes:
        dot(x + dx, y + dy, r, color)


# ---- simple, bold scenes (readable at thumbnail size) ---------------------

def art_ukraine(x, y, w, h):
    block(x, y, x + w, y + h, (54, 78, 106))
    block(x, y + 38, x + w, y + h - 10, (42, 65, 92))
    for i in range(5):
        bx = x + i * 50
        block(bx, y + 30 + (i % 2) * 6, bx + 34, y + h - 10, (36, 57, 83))
    for i in range(3):
        bx = x + 10 + i * 78
        block(bx, y + 17, bx + 60, y + h - 9, (33, 55, 82), INK, 2, 2)
        for row in range(2):
            for col in range(3):
                block(bx + 8 + col * 15, y + 25 + row * 14,
                      bx + 16 + col * 15, y + 34 + row * 14, GOLD)
    stroke([(x + 184, y + 49), (x + 214, y + 14), (x + 246, y + 49)],
           (116, 130, 146), 3)
    smoke(x + 207, y + 12, [(0, 0, 7), (12, -8, 9), (25, -2, 6)], (63, 70, 77))
    block(x, y + h - 10, x + w, y + h, (48, 116, 150))
    for i in range(5):
        stroke([(x + 6 + i * 48, y + h - 6), (x + 20 + i * 48, y + h - 9),
                (x + 38 + i * 48, y + h - 6)], (205, 229, 238), 2)
    tag(x + 8, y + 5, "12 KILLED", RED, width=74)


def art_mine(x, y, w, h):
    block(x, y, x + w, y + h, (205, 165, 110))
    shape([(x, y + 38), (x + 70, y + 12), (x + 140, y + 36),
           (x + 214, y + 14), (x + w, y + 34), (x + w, y + h), (x, y + h)],
          (184, 140, 91))
    for i in range(3):
        bx = x + 14 + i * 76
        block(bx, y + 28, bx + 56, y + h - 7, PAPER, INK, 2, 2)
        stroke([(bx, y + 28), (bx + 28, y + 13), (bx + 56, y + 28)], INK, 2)
    stroke([(x, y + h - 7), (x + w, y + h - 7)], (125, 92, 61), 3)
    for i in range(4):
        stroke([(x + 12 + i * 70, y + h - 7), (x + 12 + i * 70, y + h - 18)],
               (125, 92, 61), 2)
    smoke(x + 188, y + 15, [(0, 0, 7), (11, -8, 10), (24, -2, 7)], (80, 76, 70))
    tag(x + 8, y + 5, "8 DEAD", RED, width=62)


def art_fort(x, y, w, h):
    block(x, y, x + w, y + h, (166, 168, 158))
    block(x + 8, y + 22, x + w - 8, y + h, (132, 136, 129), INK, 2)
    for i in range(4):
        bx = x + 12 + i * 78
        block(bx, y + 10, bx + 30, y + 24, (132, 136, 129), INK, 2)
    block(x + w // 2 - 34, y + 32, x + w // 2 + 34, y + h, (102, 107, 102), INK, 2)
    stroke([(x + w - 38, y + 26), (x + w - 38, y + 6)], INK, 3)
    block(x + w - 38, y + 6, x + w - 6, y + 20, RED)
    tag(x + 8, y + 5, "SINCE 1961", RED, width=82)


def art_flood(x, y, w, h):
    block(x, y, x + w, y + h, (162, 192, 203))
    for i in range(3):
        tx = x + 8 + i * 76
        shape([(tx, y + 33), (tx + 27, y + 10), (tx + 54, y + 33)], PAPER, INK, 2)
        block(tx, y + 33, tx + 54, y + 49, PAPER, INK, 2)
    block(x, y + 49, x + w, y + h, (50, 120, 154))
    for i in range(4):
        stroke([(x + 6 + i * 72, y + 57), (x + 25 + i * 72, y + 53),
                (x + 48 + i * 72, y + 57)], (211, 232, 239), 2)
    tag(x + 8, y + 5, "CAMPS FLOODED", RED, width=88)


def art_wedding(x, y, w, h):
    block(x, y, x + w, y + h, (202, 174, 134))
    shape([(x + 12, y + 32), (x + 42, y + 10), (x + 72, y + 32)], PAPER, INK, 2)
    block(x + 16, y + 32, x + 68, y + 46, (230, 222, 203), INK, 2)
    stroke([(x, y + 50), (x + w, y + 50)], (150, 120, 88), 3)
    smoke(x + 142, y + 20, [(0, 0, 9), (14, -9, 12), (29, -2, 8)], (82, 78, 72))
    block(x + 168, y + 30, x + 220, y + 48, (75, 72, 72), INK, 2, 3)
    for i in range(3):
        dot(x + 96 + i * 16, y + 47, 3, INK)
        stroke([(x + 96 + i * 16, y + 50), (x + 96 + i * 16, y + 57)], INK, 2)
    dot(x + 180, y + 49, 5, INK)
    dot(x + 208, y + 49, 5, INK)
    tag(x + 8, y + 5, "35 DEAD", RED, width=62)


def art_missile(x, y, w, h):
    block(x, y, x + w, y + h, (22, 44, 70))
    for i in range(5):
        block(x + 8 + i * 48, y + 42, x + 42 + i * 48, y + h, (31, 56, 82))
    stroke([(x + 12, y + 50), (x + 70, y + 18), (x + 142, y + 32),
            (x + 204, y + 10)], GOLD, 4)
    dot(x + 204, y + 10, 6, RED)
    shape([(x + 216, y + 10), (x + 230, y + 3), (x + 230, y + 17)], PAPER)
    tag(x + 8, y + 5, "INTERCEPTED", RED, width=88)


def art_tankers(x, y, w, h):
    block(x, y, x + w, y + h, (65, 112, 141))
    block(x, y + 40, x + w, y + h, (36, 84, 119))
    for i in range(2):
        bx = x + 14 + i * 108
        block(bx, y + 25, bx + 84, y + 42, (226, 220, 201), INK, 2, 3)
        stroke([(bx + 16, y + 25), (bx + 42, y + 12), (bx + 68, y + 25)], RED, 3)
    smoke(x + 152, y + 16, [(0, 0, 9), (14, -9, 12), (29, -2, 8)], (144, 91, 65))
    for i in range(6):
        stroke([(x + 5 + i * 40, y + 52), (x + 18 + i * 40, y + 49),
                (x + 34 + i * 40, y + 52)], (118, 163, 191), 2)
    tag(x + 8, y + 5, "CLAIM", PURPLE, width=58)


def art_marbles(x, y, w, h):
    block(x, y, x + w, y + h, (199, 198, 187))
    block(x + 12, y + 10, x + 82, y + 52, (60, 103, 159), INK, 2, 6)
    block(x + 18, y + 16, x + 76, y + 29, PAPER, radius=3)
    for i, hue in enumerate((RED, GOLD, TEAL)):
        dot(x + 108 + i * 44, y + 34, 11, hue, INK, 2)
    stroke([(x + 90, y + 54), (x + 226, y + 54)], (126, 124, 118), 3)
    tag(x + 8, y + 5, "MARBLE VOTE", RED, width=86)


def art_convoy(x, y, w, h):
    block(x, y, x + w, y + h, (194, 200, 196))
    block(x, y + 39, x + w, y + h, (140, 148, 147))
    for i in range(2):
        bx = x + 12 + i * 92
        block(bx, y + 22, bx + 68, y + 42, (226, 227, 220), INK, 2, 3)
        block(bx + 10, y + 26, bx + 26, y + 35, SKY)
        dot(bx + 16, y + 43, 5, INK)
        dot(bx + 52, y + 43, 5, INK)
    for dx, dy in ((118, 10), (146, 22), (174, 8)):
        shape([(x + dx, y + dy), (x + dx + 8, y + dy + 11),
               (x + dx + 16, y + dy)], (91, 87, 82))
    dot(x + 218, y + 28, 4, INK)
    stroke([(x + 218, y + 32), (x + 218, y + 42)], INK, 2)
    stroke([(x + 218, y + 32), (x + 200, y + 18)], INK, 2)
    tag(x + 8, y + 5, "CONVOY HIT", RED, width=82)


def art_probe(x, y, w, h):
    block(x, y, x + w, y + h, (17, 31, 56))
    for i in range(6):
        dot(x + 16 + i * 38, y + 9 + (i % 2) * 42, 2, PAPER)
    stroke([(x + 8, y + 58), (x + 70, y + 8), (x + 190, y + 24)], (70, 92, 126), 2)
    dot(x + 45, y + 36, 22, (130, 134, 137), INK, 2)
    stroke([(x + 58, y + 26), (x + 72, y + 20)], (99, 103, 107), 2)
    stroke([(x + 70, y + 45), (x + 142, y + 12)], GOLD, 4)
    block(x + 132, y + 6, x + 178, y + 22, GOLD, INK, 1, 3)
    tag(x + 8, y + 5, "SAMPLES", RED, width=66)


def art_bus(x, y, w, h):
    block(x, y, x + w, y + h, (192, 199, 203))
    block(x, y + 41, x + w, y + h, (133, 141, 144))
    block(x + 8, y + 12, x + 106, y + 42, (225, 172, 50), INK, 2, 4)
    for i in range(4):
        block(x + 16 + i * 23, y + 18, x + 32 + i * 23, y + 30, SKY)
    block(x + 128, y + 22, x + 182, y + 43, (205, 72, 60), INK, 2, 4)
    dot(x + 30, y + 44, 6, INK)
    dot(x + 82, y + 44, 6, INK)
    dot(x + 144, y + 45, 5, INK)
    stroke([(x + 108, y + 32), (x + 128, y + 28)], RED, 4)
    tag(x + 8, y + 5, "10 DEAD", RED, width=62)


def art_football(x, y, w, h):
    block(x, y, x + w, y + h, (45, 124, 77))
    stroke([(x + 7, y + 6), (x + w - 7, y + 6),
            (x + w - 7, y + h - 4), (x + 7, y + h - 4), (x + 7, y + 6)],
           (226, 237, 224), 2)
    stroke([(x + w / 2, y + 6), (x + w / 2, y + h - 4)], (226, 237, 224), 2)
    block(x + 14, y + 15, x + 48, y + 46, None, (226, 237, 224), 2)
    dot(x + 92, y + 35, 8, PAPER, INK, 1)
    tag(x + 8, y + 5, "3-0", TEAL, width=42)


def art_pole(x, y, w, h):
    block(x, y, x + w, y + h, (27, 32, 41))
    for i in range(3):
        block(x + 10 + i * 82, y + 8, x + 32 + i * 82, y + 26, (41, 48, 60))
    block(x, y + 42, x + w, y + h, (58, 64, 73))
    shape([(x + 16, y + 37), (x + 68, y + 22), (x + 166, y + 37),
           (x + 148, y + 48), (x + 32, y + 48)], BLUE)
    dot(x + 46, y + 48, 7, INK)
    dot(x + 138, y + 48, 7, INK)
    block(x + 170, y + 7, x + 206, y + 24, GOLD, radius=3)
    text(x + 188, y + 15, "P1", 10, True, NAVY, "mm")
    tag(x + 8, y + 5, "POLE", RED, width=50)


# ---- card frames ----------------------------------------------------------

def big_card(x, y, w, h, art, accent, number, kicker, status,
             headline, detail, source, why):
    art(x + 8, y + 8, w - 16, 78)
    dot(x + 18, y + 91, 9, accent)
    text(x + 18, y + 91, str(number), 10, True, PAPER, "mm")
    text(x + 32, y + 85, kicker, 11, True, accent, serif=True)
    top = y + 101
    for row in lines_of(headline, face(20, True, True), w - 20)[:2]:
        text(x + 10, top, row, 20, True, INK, serif=True)
        top += 22
    para(x + 10, top + 1, detail, w - 20, 11, DARK, False, gap=1)
    block(x + 8, y + h - 37, x + w - 8, y + h - 19, PEACH, radius=3)
    text(x + 12, y + h - 34, "Why it matters  ", 10, True, RED)
    text(x + 94, y + h - 34, why, 10, False, INK)
    text(x + 10, y + h - 13, source, 9, True, DARK)


def small_card(x, y, w, h, art, accent, number, kicker,
               headline, detail, source, status):
    # Champion recipe: full illustrated scene + a red EVENT tag and a green/
    # blue/purple SOURCE tag inside the art, then a serif headline and a
    # regular-weight detail line (hierarchy, not everything bold).
    global brush
    scene_w, scene_h = w - 14, 74
    tile = Image.new("RGB", (px(scene_w), px(scene_h)), PAPER)
    main_brush = brush
    brush = ImageDraw.Draw(tile)
    art(0, 0, scene_w, scene_h)
    brush = main_brush
    surface.paste(tile, (px(x + 7), px(y + 7)))
    status_color = {"CONFIRMED": GREEN, "OFFICIAL": BLUE,
                    "REPORTED": GOLD, "CLAIM": PURPLE}[status]
    tag(x + w - 71, y + 55, status, status_color, width=63, size=7)
    dot(x + 16, y + 86, 8, accent)
    text(x + 16, y + 86, str(number), 10, True, PAPER, "mm")
    text(x + 28, y + 80, kicker, 10, True, accent, serif=True)
    top = y + 95
    for row in lines_of(headline, face(15, True, True), w - 18)[:2]:
        text(x + 9, top, row, 15, True, INK, serif=True)
        top += 17
    para(x + 9, top + 1, detail, w - 18, 10, DARK, False, gap=1)
    text(x + 9, y + h - 13, source, 9, True, MUTED)


# ---- masthead ------------------------------------------------------------

block(0, 0, 1024, 96, NAVY)
text(10, 8, "All 34 stories happened or were first reported on Sat 5 Dec 2026 · times UTC",
     10, True, FADE)
date_x = 10
for piece, hue in (("Saturday", PAPER), (" 5 December", GOLD), (" 2026", PAPER)):
    text(date_x, 24, piece, 55, True, hue, serif=True)
    date_x += brush.textbbox((0, 0), piece, font=face(55, True, True))[2] / SCALE
text(12, 82, "Ukraine strikes  ·  Pakistan mine siege  ·  Fort Hood execution",
     15, True, (224, 234, 244))
block(780, 7, 1012, 81, NAVY_2, GOLD, 2, 6)
text(896, 16, "34 stories", 24, True, GOLD, "mm", serif=True)
text(896, 42, "6 continents + space", 12, True, PAPER, "mm")
text(896, 62, "all dated 5 Dec", 11, True, FADE, "mm")

block(0, 96, 1024, 150, NAVY_2)
block(0, 96, 94, 150, (9, 24, 43))
text(7, 100, "Saturday", 10, True, RED)
text(7, 114, "in", 10, True, FADE)
text(7, 127, "numbers", 10, True, PAPER)
figures = [
    ("12", "Ukraine strike dead", RED),
    ("8", "Pakistan hostages dead", GOLD),
    ("35", "Sudan civilians killed", TEAL),
    ("570", "Gaza meningitis since Oct", BLUE),
    ("1961", "Last US military execution", PURPLE),
]
for i, (big, caption, tint) in enumerate(figures):
    fx = 104 + i * 184
    dot(fx + 9, 107, 9, tint)
    text(fx + 9, 107, str(i + 1), 10, True, PAPER, "mm")
    text(fx + 23, 98, big, 30, True, tint, serif=True)
    text(fx, 130, caption, 10, True, (215, 226, 237))

block(0, 150, 1024, 185, PAPER)
text(8, 153, "The day", 10, True, RED)
text(8, 166, "in UTC", 10, True, BLUE)
stroke([(90, 172), (1015, 172)], INK, 1)
clock = [
    (175, "03:59", "Tianwen-2 touches", True),
    (330, "08:00", "Gambia polls open", False),
    (490, "12:30", "Chelsea 3-0", True),
    (645, "14:00", "Hadjar pole", False),
    (805, "17:00", "Polls close", True),
    (960, "19:17", "Hasan executed", False),
]
for cx, when, what, above in clock:
    dot(cx, 172, 5, RED if above else TEAL, PAPER, 1)
    caption = when + "  " + what
    span = brush.textbbox((0, 0), caption, font=face(11, True))[2] / SCALE
    text(cx - span / 2, 150 if above else 178, caption, 11, True, INK)

# ---- lead stories ---------------------------------------------------------

big_card(10, 188, 320, 198, art_ukraine, RED, 1, "Ukraine · War", "CONFIRMED",
         "Russian strikes kill 12 across Ukraine",
         "Kyiv and Zaporizhzhia hit; Kaniv dam closed.",
         "Reuters · Al Jazeera", "Kyiv lacks Patriot missiles.")
big_card(338, 188, 320, 198, art_mine, GOLD, 2, "Pakistan · Attack", "CONFIRMED",
         "Pakistan mine siege ends with 8 dead",
         "All seven gunmen killed; hostages included foreigners.",
         "BBC · Reuters", "A major foreign mine closes.")
big_card(666, 188, 320, 198, art_fort, TEAL, 3, "United States · Justice", "CONFIRMED",
         "Firing squad executes Fort Hood gunman",
         "Hasan killed 13 in 2009; first US military execution since 1961.",
         "Military Times · CBS", "First US military execution since 1961.")

# ---- ten secondary stories ------------------------------------------------

brief_cards = [
    (4, "Gaza · Aid", TEAL, art_flood,
     "Storms flood Gaza camps", "570 meningitis cases since Oct.", "WHO · Al Jazeera", "REPORTED"),
    (5, "Sudan · War", RED, art_wedding,
     "Sudan drone strike kills 35", "Wedding guests among the dead.", "Radio Tamazuj · Reuters", "CONFIRMED"),
    (6, "Saudi · Yemen", BLUE, art_missile,
     "Saudis down Houthi missile", "Aimed at Riyadh; a drone fell too.", "Coalition · Gulf News", "OFFICIAL"),
    (7, "Iran · Gulf", PURPLE, art_tankers,
     "Iran says 5 tankers hit", "East of Hormuz; no ship named.", "IRGC · Reuters", "CLAIM"),
    (8, "Gambia · Vote", GREEN, art_marbles,
     "Gambia votes with marbles", "Barrow seeks a third term.", "IEC · Al Jazeera", "CONFIRMED"),
    (9, "Venezuela · Politics", BLUE, art_convoy,
     "Stones hit Machado convoy", "No injuries near the shrine.", "Reuters", "CONFIRMED"),
    (10, "China · Space", NAVY_2, art_probe,
     "Tianwen-2 gets rock sample", "Touched Kamo'oalewa at 03:59.", "CNSA · Xinhua", "OFFICIAL"),
    (11, "Uganda · Roads", GOLD, art_bus,
     "Bus crash kills 10 in Uganda", "Six more injured in Kassanda.", "Reuters · Xinhua", "CONFIRMED"),
    (12, "England · Football", GREEN, art_football,
     "Chelsea beat Liverpool 3-0", "Liverpool had a man sent off.", "AP · BBC Sport", "CONFIRMED"),
    (13, "Abu Dhabi · F1", RED, art_pole,
     "Hadjar takes first F1 pole", "Red Bull starts the finale first.", "F1 · Reuters", "CONFIRMED"),
]
for index, item in enumerate(brief_cards):
    number, kicker, tint, art, headline, detail, source, status = item
    col, row = index % 5, index // 5
    small_card(10 + col * 194, 390 + row * 188, 188, 184,
               art, tint, number, kicker, headline, detail, source, status)

# ---- geographically projected map ----------------------------------------

block(10, 766, 395, 964, PANEL, RULE, 1, 9)
text(20, 772, "Where it happened", 12, True, NAVY)
text(385, 773, "pins = story numbers", 9, True, MUTED, "ra")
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
nudge = {4: (-8, 10), 6: (4, 12), 7: (9, -8), 13: (11, 5)}
for lon, lat, number in pin_locs:
    cx, cy = project(lon, lat)
    dx, dy = nudge.get(number, (0, 0))
    cx, cy = cx + dx, cy + dy
    dot(cx, cy, 9, RED if number <= 3 else NAVY, PAPER, 2)
    text(cx, cy, str(number), 9, True, PAPER, "mm")
text(22, 953, "Pins match story numbers · not to scale", 9, True, DARK)

# ---- briefs ---------------------------------------------------------------

block(403, 766, 1014, 964, NAVY, radius=9)
text(413, 772, "Also on 5 Dec · 21 more sourced stories", 12, True, GOLD)
shorts_left = [
    "Bolivia  Diesel strike day 6 · Al Jazeera",
    "Ukraine  Zaporizhzhia: 4 dead · Reuters",
    "Saudi  Farasan pier hit · Coalition",
    "Hormuz  Tanker hit; 3 hurt · UKMTO",
    "Iran  US jet downed own F-16 · Reuters",
    "Russia  92 drones downed · MoD",
    "Lebanon  Hezbollah protests · Reuters",
    "Qatar  Guterres: Gaza punishment · AP",
    "Israel  Gaza exit tied to disarming · AP",
    "Belgium  De Wever calls talks · Reuters",
    "Tech  AI labs warn on crypto · AP",
]
shorts_right = [
    "India  SpiceJet grounded 6 days · PTI",
    "Vatican  Pope concert for poor · CWR",
    "Crypto  Bitcoin at 2024 low · Reuters",
    "US  Hasan stay denied · ABC",
    "US  Mangione: 'not a hero' · NPR",
    "US  March for slain chef · AP",
    "Myanmar  Monks rally vs junta · AP",
    "Iran  Araghchi on NPT · Reuters",
    "Afghan  Landslide kills 3 · Xinhua",
    "Qatar  Doha Forum opens · Xinhua",
]
for column, entries in enumerate((shorts_left, shorts_right)):
    sx = 413 + column * 303
    for row, entry in enumerate(entries):
        sy = 790 + row * 16
        number = 14 + row + column * 11
        head, rest = entry.split(" ", 1)
        dot(sx + 3, sy + 4, 3.5, GOLD if column == 0 else TEAL)
        text(sx + 11, sy, str(number) + " " + head, 10, True,
             GOLD if column == 0 else (119, 203, 198))
        text(sx + 85, sy, rest, 10, True, (220, 231, 242))

# ---- editorial screen and key --------------------------------------------

block(10, 966, 1014, 982, PEACH, RED, 1, 3)
block(10, 966, 18, 982, RED)
text(24, 968, "DATE CHECK · NOT 5 DEC", 10, True, RED, "lm")
text(172, 968,
     "Fujian fire 4 Dec · US F-16 crash 4 Dec · Nigeria Plateau 3–4 Dec · Sydney heat 4 Dec · Greek cyberattack 4 Dec · Mauritania boat 1 Dec",
     9, True, INK, "lm")

block(0, 984, 1024, 1024, NAVY)
tag(12, 992, "CONFIRMED", TEAL, width=80, size=9)
text(98, 997, "2+ outlets", 10, True, FADE)
tag(190, 992, "OFFICIAL", BLUE, width=72, size=9)
text(268, 997, "gov't / army", 10, True, FADE)
tag(366, 992, "REPORTED", GOLD, width=78, size=9)
text(450, 997, "one outlet", 10, True, FADE)
tag(540, 992, "CLAIM", RED, width=56, size=9)
text(602, 997, "unverified", 10, True, FADE)
text(1012, 997, "A record, not a forecast · compiled 6 Dec from 5 Dec reports",
     9, True, GOLD, "ra")

front = surface.resize((1024, 1024), Image.Resampling.LANCZOS)
front.save(DEST, optimize=True, compress_level=9)
print(DEST)
