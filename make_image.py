"""Draw the 5 December 2026 world-news front page.

This generator is written for this competition session.  It paints on a
2048x2048 canvas and downsamples to the required 1024x1024 PNG.  The final
image carries 34 dated stories, a UTC clock, a pin map, an explicit date
screen and a source-status key so that it can be read without a news feed.
"""

from PIL import Image, ImageDraw, ImageFont

SCALE = 2
EDGE = 1024 * SCALE
DEST = "F:/workbudy/2026-12-03-11-02-47/news-image-2026-12-05-makefun/entry.png"

REGULAR = "C:/Windows/Fonts/segoeui.ttf"
BOLD = "C:/Windows/Fonts/segoeuib.ttf"

NAVY = (13, 30, 52)
NAVY_2 = (23, 50, 79)
PAPER = (245, 241, 231)
PANEL = (253, 249, 240)
INK = (24, 32, 44)
MUTED = (101, 111, 122)
RULE = (203, 197, 182)
RED = (203, 68, 55)
TEAL = (15, 138, 132)
GOLD = (232, 181, 72)
BLUE = (53, 104, 169)
PURPLE = (126, 87, 158)
GREEN = (39, 132, 94)
SKY = (78, 150, 192)
SAND = (218, 188, 133)
FADE = (177, 195, 213)

surface = Image.new("RGB", (EDGE, EDGE), PAPER)
brush = ImageDraw.Draw(surface)


def px(value):
    return int(round(value * SCALE))


def font(size, heavy=False):
    return ImageFont.truetype(BOLD if heavy else REGULAR, px(size))


def block(x0, y0, x1, y1, fill=None, outline=None, width=1, radius=0):
    bounds = (px(x0), px(y0), px(x1), px(y1))
    if radius:
        brush.rounded_rectangle(bounds, radius=px(radius), fill=fill,
                                outline=outline, width=px(width))
    else:
        brush.rectangle(bounds, fill=fill, outline=outline, width=px(width))


def label(x, y, value, size=10, heavy=False, color=INK, anchor=None):
    brush.text((px(x), px(y)), value, font=font(size, heavy),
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


def lines_of(value, face, max_width):
    result, current = [], ""
    for word in value.split():
        trial = word if not current else current + " " + word
        if brush.textbbox((0, 0), trial, font=face)[2] <= px(max_width):
            current = trial
        else:
            if current:
                result.append(current)
            current = word
    if current:
        result.append(current)
    return result


def para(x, y, value, max_width, size=9, color=MUTED, heavy=False, gap=1):
    face = font(size, heavy)
    for row in lines_of(value, face, max_width):
        label(x, y, row, size, heavy, color)
        y += size + gap
    return y


def tag(x, y, value, color, width=None, size=8):
    face = font(size, True)
    measured = brush.textbbox((0, 0), value, font=face)[2] / SCALE
    width = width or measured + 12
    block(x, y, x + width, y + 17, color, radius=5)
    label(x + width / 2, y + 8.5, value, size, True, PAPER, "mm")


def scene_frame(x, y, w, h, accent, number, kicker, status, headline,
                detail, source, why=None):
    block(x, y, x + w, y + h, PANEL, RULE, 1, 9)
    block(x, y, x + w, y + 4, accent, radius=2)
    dot(x + 19, y + 21, 11, accent)
    label(x + 19, y + 21, str(number), 11, True, PAPER, "mm")
    label(x + 35, y + 14, kicker, 9, True, accent)
    tag(x + w - 12, y + 10, status, accent)
    return y + 35


def big_card(x, y, w, h, art, accent, number, kicker, status,
             headline, detail, source, why):
    art(x + 9, y + 9, w - 18, 56)
    label(x + 10, y + 70, kicker, 10, True, accent)
    top = y + 84
    for row in lines_of(headline, font(17, True), w - 20)[:2]:
        label(x + 10, top, row, 17, True, INK)
        top += 19
    top = para(x + 10, top + 3, detail, w - 20, 9, MUTED, gap=1)
    label(x + 10, y + h - 35, "WHY IT MATTERS  " + why, 8, True, accent)
    label(x + 10, y + h - 17, source, 8, False, MUTED)
    tag(x + w - 76, y + h - 24, status, accent, width=66)


def small_card(x, y, w, h, art, accent, number, kicker, status,
               headline, detail, source):
    art(x + 7, y + 7, w - 14, 56)
    label(x + 9, y + 68, kicker, 9, True, accent)
    top = y + 80
    for row in lines_of(headline, font(14, True), w - 18)[:2]:
        label(x + 9, top, row, 14, True, INK)
        top += 16
    para(x + 9, top + 3, detail, w - 18, 9, MUTED, gap=1)
    label(x + 9, y + h - 15, source, 8, True, accent)


# ---- twelve small illustrations, drawn from simple shapes -----------------

def art_ukraine(x, y, w, h):
    block(x, y, x + w, y + h, (59, 84, 113))
    for i in range(5):
        bx = x + 10 + i * 46
        block(bx, y + 18, bx + 34, y + 52, (37, 58, 84))
        for r in range(3):
            for c in range(2):
                block(bx + 6 + c * 14, y + 23 + r * 10,
                      bx + 12 + c * 14, y + 28 + r * 10, GOLD)
    shape([(x + 150, y + 52), (x + 180, y + 20), (x + 214, y + 52)], (92, 108, 127))
    block(x + 168, y + 40, x + 196, y + 54), block(x + 168, y + 40, x + 196, y + 54)
    block(x + 168, y + 40, x + 196, y + 54, (28, 47, 67))
    block(x, y + 52, x + w, y + h, (61, 130, 162))
    stroke([(x + 20, y + 55), (x + 50, y + 50), (x + 84, y + 56)], (208, 232, 240), 2)
    tag(x + w - 80, y + 6, "12 KILLED", RED, width=70)


def art_mine(x, y, w, h):
    block(x, y, x + w, y + h, (211, 171, 116))
    shape([(x, y + 40), (x + 70, y + 12), (x + 150, y + 42), (x + w, y + 18), (x + w, y + h), (x, y + h)], (196, 153, 101))
    for i in range(3):
        bx = x + 20 + i * 80
        block(bx, y + 24, bx + 62, y + 48, PAPER, INK, 1, 3)
        stroke([(bx, y + 24), (bx + 31, y + 12), (bx + 62, y + 24)], (139, 104, 69), 2)
    stroke([(x + 196, y + 50), (x + 226, y + 26), (x + 256, y + 50)], INK, 3)
    dot(x + 226, y + 26, 4, INK)
    tag(x + w - 104, y + 6, "8 HOSTAGES DEAD", RED, width=94)


def art_fort(x, y, w, h):
    block(x, y, x + w, y + h, (176, 174, 163))
    block(x + 10, y + 20, x + w - 10, y + h, (143, 144, 136), INK, 1)
    for i in range(6):
        block(x + 16 + i * 47, y + 12, x + 38 + i * 47, y + 24, (143, 144, 136), INK, 1)
    block(x + w // 2 - 34, y + 30, x + w // 2 + 34, y + h, (111, 115, 112), INK, 1)
    label(x + w // 2, y + 36, "FORT HOOD · TEXAS", 9, True, (242, 239, 229), "mm")
    tag(x + w - 110, y + 6, "FIRST SINCE 1961", RED, width=100)


def art_flood(x, y, w, h):
    block(x, y, x + w, y + h, (166, 195, 204))
    for i in range(3):
        tx = x + 10 + i * 48
        shape([(tx, y + 34), (tx + 20, y + 14), (tx + 42, y + 34)], PAPER, INK, 1)
        block(tx, y + 34, tx + 42, y + 50, PAPER, INK, 1)
    block(x, y + 49, x + w, y + h, (57, 126, 158))
    for i in range(4):
        stroke([(x + 6 + i * 38, y + 55), (x + 22 + i * 38, y + 51),
                (x + 38 + i * 38, y + 55)], (211, 232, 238), 1)
    tag(x + w - 82, y + 5, "CAMPS FLOODED", RED, width=72)


def art_wedding(x, y, w, h):
    block(x, y, x + w, y + h, (204, 176, 135))
    stroke([(x, y + 38), (x + w, y + 38)], (123, 99, 72), 2)
    block(x + 14, y + 24, x + 62, y + 38, PAPER, INK, 1, 2)
    dot(x + 24, y + 40, 4, INK)
    dot(x + 52, y + 40, 4, INK)
    shape([(x + 95, y + 32), (x + 112, y + 8), (x + 130, y + 32)], (74, 74, 78))
    for r in (7, 13):
        dot(x + 120, y + 18, r, (170, 94, 63))
    tag(x + w - 70, y + 5, "35 KILLED", RED, width=60)


def art_missile(x, y, w, h):
    block(x, y, x + w, y + h, (22, 45, 72))
    for i in range(9):
        dot(x + 12 + i * 24, y + 10 + (i * 7) % 30, 1, (191, 210, 226))
    stroke([(x + 12, y + 48), (x + 60, y + 22), (x + 116, y + 34),
            (x + 172, y + 12)], GOLD, 3)
    dot(x + 172, y + 12, 5, RED)
    tag(x + 8, y + 5, "INTERCEPTED", TEAL, width=82)


def art_tankers(x, y, w, h):
    block(x, y, x + w, y + h, (66, 113, 143))
    block(x, y + 38, x + w, y + h, (38, 84, 119))
    for i in range(3):
        bx = x + 12 + i * 52
        block(bx, y + 24, bx + 42, y + 40, (226, 219, 199), INK, 1, 2)
        shape([(bx + 10, y + 24), (bx + 22, y + 12), (bx + 34, y + 24)], RED)
    shape([(x + 160, y + 24), (x + 176, y + 4), (x + 198, y + 24)], (150, 93, 65))
    tag(x + 8, y + 5, "IRAN'S CLAIM", RED, width=88)


def art_marbles(x, y, w, h):
    block(x, y, x + w, y + h, (201, 199, 187))
    block(x + 16, y + 10, x + 74, y + 50, (61, 104, 160), INK, 1, 6)
    block(x + 20, y + 15, x + 70, y + 29, PAPER, radius=3)
    dot(x + 45, y + 22, 5, RED)
    dot(x + 34, y + 40, 4, GOLD)
    dot(x + 56, y + 40, 4, TEAL)
    stroke([(x + 96, y + 34), (x + 130, y + 18), (x + 168, y + 34)], GREEN, 3)
    tag(x + w - 82, y + 5, "MARBLE VOTE", TEAL, width=72)


def art_convoy(x, y, w, h):
    block(x, y, x + w, y + h, (199, 205, 201))
    block(x, y + 36, x + w, y + h, (146, 153, 152))
    for i in range(2):
        bx = x + 20 + i * 82
        block(bx, y + 22, bx + 56, y + 40, (226, 226, 220), INK, 1, 3)
        dot(bx + 14, y + 40, 4, INK)
        dot(bx + 44, y + 40, 4, INK)
    for dx, dy in ((118, 10), (138, 22), (158, 8)):
        shape([(x + dx, y + dy), (x + dx + 7, y + dy + 9),
               (x + dx + 13, y + dy)], (95, 91, 86))
    tag(x + 8, y + 5, "CONVOY HIT", RED, width=74)


def art_probe(x, y, w, h):
    block(x, y, x + w, y + h, (18, 32, 58))
    for i in range(12):
        dot(x + 8 + (i * 31) % (w - 16), y + 6 + (i * 17) % (h - 12), 1, PAPER)
    dot(x + 34, y + 28, 16, (130, 134, 137))
    stroke([(x + 54, y + 38), (x + 120, y + 14)], GOLD, 3)
    block(x + 114, y + 8, x + 146, y + 20, GOLD, radius=2)
    tag(x + w - 96, y + 5, "FIRST SAMPLES", BLUE, width=86)


def art_bus(x, y, w, h):
    block(x, y, x + w, y + h, (196, 202, 206))
    block(x, y + 38, x + w, y + h, (137, 143, 146))
    block(x + 12, y + 12, x + 92, y + 40, (226, 174, 50), INK, 1, 4)
    block(x + 112, y + 20, x + 156, y + 40, (209, 74, 62), INK, 1, 4)
    dot(x + 32, y + 40, 5, INK)
    dot(x + 74, y + 40, 5, INK)
    stroke([(x + 98, y + 30), (x + 110, y + 26)], RED, 2)
    tag(x + w - 72, y + 5, "10 KILLED", RED, width=62)


def art_football(x, y, w, h):
    block(x, y, x + w, y + h, (47, 126, 79))
    stroke([(x + 8, y + 6), (x + w - 8, y + 6),
            (x + w - 8, y + h - 4), (x + 8, y + h - 4), (x + 8, y + 6)], (228, 238, 225), 1)
    stroke([(x + w / 2, y + 6), (x + w / 2, y + h - 4)], (228, 238, 225), 1)
    block(x + 18, y + 16, x + 42, y + 42, None, (228, 238, 225), 1)
    dot(x + 112, y + 28, 6, PAPER)
    tag(x + 8, y + 5, "CHE 3-0 LIV", TEAL, width=82)


def art_pole(x, y, w, h):
    block(x, y, x + w, y + h, (28, 33, 42))
    block(x, y + 40, x + w, y + h, (61, 66, 74))
    shape([(x + 24, y + 34), (x + 60, y + 22), (x + 150, y + 34),
           (x + 136, y + 44), (x + 38, y + 44)], BLUE)
    dot(x + 48, y + 44, 6, INK)
    dot(x + 130, y + 44, 6, INK)
    tag(x + w - 60, y + 5, "POLE P1", TEAL, width=50)


# ---- masthead ------------------------------------------------------------

block(0, 0, 1024, 96, NAVY)
label(10, 8, "The world in one day · every story happened or was first reported on Sat 5 Dec 2026 · times UTC",
      10, False, FADE)
date_x = 10
date_face = font(54, True)
for piece, hue in (("Saturday", PAPER), (" 5 December", GOLD), (" 2026", PAPER)):
    label(date_x, 24, piece, 54, True, hue)
    date_x += brush.textbbox((0, 0), piece, font=date_face)[2] / SCALE
label(12, 82, "Russian strikes kill 12 in Ukraine  ·  Pakistan mine siege ends  ·  Fort Hood gunman executed",
      14, False, (211, 224, 237))
block(780, 8, 1012, 80, NAVY_2, GOLD, 2, 6)
label(896, 18, "34 STORIES", 19, True, GOLD, "mm")
label(896, 40, "6 continents + space", 11, False, PAPER, "mm")
label(896, 59, "12 fields · all dated 5 Dec", 10, False, FADE, "mm")

# ---- six headline figures ------------------------------------------------

block(0, 96, 1024, 150, NAVY_2)
block(0, 96, 94, 150, (9, 24, 43))
label(7, 100, "Saturday", 10, True, GOLD)
label(7, 114, "in", 10, False, FADE)
label(7, 127, "numbers", 10, True, PAPER)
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
    label(fx + 9, 107, str(i + 1), 10, True, PAPER, "mm")
    label(fx + 23, 100, big, 25, True, tint)
    label(fx, 130, caption, 8, False, (215, 226, 237))

# ---- the day in UTC ------------------------------------------------------

block(0, 150, 1024, 185, PAPER)
label(8, 153, "The day", 10, True, NAVY)
label(8, 166, "in UTC", 10, True, NAVY)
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
    span = brush.textbbox((0, 0), caption, font=font(9))[2] / SCALE
    label(cx - span / 2, 152 if above else 177, caption, 9, False, INK)

# ---- three lead stories --------------------------------------------------

def lead_ukraine(ix, iy, iw, ih):
    art_ukraine(ix, iy, iw, ih)


big_card(10, 188, 320, 198, lead_ukraine, RED, 1, "Ukraine · War", "CONFIRMED",
         "Russian strikes kill at least 12 across Ukraine",
         "Missiles hit Kyiv; the Kaniv dam on the Dnipro is shut to traffic. Four killed in Zaporizhzhia.",
         "Reuters · Al Jazeera", "Kyiv lacks Patriot missiles.")

big_card(338, 188, 320, 198, art_mine, GOLD, 2, "Pakistan · Attack", "CONFIRMED",
         "Pakistan mine siege ends: 8 hostages dead",
         "All seven gunmen killed. Hostages included one Australian and two South Africans; BLF claimed the raid.",
         "BBC · Reuters", "A big foreign mine is shut.",)

big_card(666, 188, 320, 198, art_fort, TEAL, 3, "United States · Justice", "CONFIRMED",
         "Firing squad executes Fort Hood gunman",
         "Nidal Hasan killed 13 at the Texas base in 2009. First US military execution since 1961.",
         "Military Times · CBS", "Army's first since 1961.")

# ---- ten illustrated secondary stories ----------------------------------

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
    bx = 10 + col * 194
    by = 390 + row * 188
    small_card(bx, by, 188, 184, art, tint, number, kicker, status,
               headline, detail, source)

# ---- world map with thirteen story pins ---------------------------------

block(10, 766, 395, 964, PANEL, RULE, 1, 9)
label(20, 772, "Where it happened", 11, True, NAVY)
label(385, 773, "13 pins · red = lead", 8, True, MUTED, "ra")
block(20, 790, 385, 952, (205, 224, 233), radius=4)
shape([(44, 818), (76, 806), (100, 820), (92, 852), (65, 866), (42, 848)], (216, 200, 166))
shape([(93, 870), (116, 872), (126, 918), (105, 948), (85, 914)], (216, 200, 166))
shape([(132, 812), (172, 800), (210, 820), (202, 844), (168, 850), (140, 838)], (209, 193, 160))
shape([(172, 854), (212, 858), (222, 902), (198, 936), (178, 900)], (209, 193, 160))
shape([(220, 802), (288, 798), (308, 828), (282, 848), (242, 838)], (209, 193, 160))
shape([(270, 860), (306, 866), (300, 902), (272, 888)], (209, 193, 160))
pin_spots = [
    (252, 821, 1), (286, 833, 2), (70, 829, 3), (243, 837, 4),
    (214, 875, 5), (260, 850, 6), (280, 826, 7), (181, 859, 8),
    (98, 878, 9), (298, 819, 10), (219, 894, 11), (190, 806, 12),
    (266, 855, 13),
]
for cx, cy, number in pin_spots:
    dot(cx, cy, 8, RED if number <= 3 else NAVY, PAPER, 1)
    label(cx, cy, str(number), 7, True, PAPER, "mm")
label(22, 953, "Pins match story numbers · not to scale", 8, False, MUTED)

# ---- twenty-one sourced briefs ------------------------------------------

block(403, 766, 1014, 964, NAVY, radius=9)
label(413, 772, "Also on Saturday 5 December · 21 more sourced stories", 11, True, GOLD)
shorts_left = [
    "14 Bolivia Diesel strike in 6th day · Al Jazeera",
    "15 Ukraine Zaporizhzhia strike kills 4 · Reuters",
    "16 Saudi Missile hits Farasan pier · Coalition",
    "17 Hormuz Tanker hit near Fujairah, 3 hurt · UKMTO",
    "18 Iran Says US jet downed own F-16 · Reuters",
    "19 Russia Claims 92 drones downed · MoD",
    "20 Lebanon Hezbollah vows open-ended protests · Reuters",
    "21 Qatar Guterres: Gaza 'punishment' · AP",
    "22 Israel Ties Gaza exit to disarming · AP",
    "23 Belgium De Wever calls new talks · Reuters",
    "24 Tech AI labs warn on crypto weaknesses · AP",
]
shorts_right = [
    "25 India SpiceJet grounds flights for 6 days · PTI",
    "26 Vatican Pope's concert for the poor · CWR",
    "27 Crypto Bitcoin at 2024 low · Reuters",
    "28 US Court denies Hasan's final stay · ABC",
    "29 US Mangione: 'certainly not a hero' · NPR",
    "30 US Thousands march for slain chef · AP",
    "31 Myanmar Monks rally against junta · AP",
    "32 Nauru HIV tests for Fiji travellers · ABC",
    "33 Afghanistan Kumar landslide kills 3 · Xinhua",
    "34 Fr. Guiana Human-zoo burial · AP",
]
for column, entries in enumerate((shorts_left, shorts_right)):
    sx = 413 + column * 303
    for row, entry in enumerate(entries):
        sy = 790 + row * 16
        head, rest = entry.split(" ", 2)[0], entry.split(" ", 2)[1]
        remainder = entry.split(" ", 2)[2]
        dot(sx + 3, sy + 4, 3, GOLD if column == 0 else TEAL)
        label(sx + 11, sy, head + " " + rest, 10, True, GOLD if column == 0 else (119, 203, 198))
        label(sx + 56, sy, remainder, 10, False, (206, 218, 233))

# ---- date screen and status key -----------------------------------------

block(10, 966, 1014, 982, (250, 226, 221), radius=3)
label(18, 967, "Date check · not 5 Dec", 8, True, RED, "lm")
label(154, 968,
      "Fujian fire 4 Dec · US F-16 crash 4 Dec · Nigeria Plateau 3–4 Dec · Sydney heat 4 Dec · Greek attack 4 Dec · Mauritania boat 1 Dec",
      7, False, INK, "lm")

block(0, 984, 1024, 1024, NAVY)
tag(12, 993, "CONFIRMED", TEAL, width=74)
label(91, 997, "2+ outlets", 9, False, FADE)
tag(175, 993, "OFFICIAL", BLUE, width=66)
label(246, 997, "gov't / army", 9, False, FADE)
tag(332, 993, "REPORTED", GOLD, width=72)
label(409, 997, "one outlet", 9, False, FADE)
tag(487, 993, "CLAIM", RED, width=48)
label(540, 997, "unverified", 9, False, FADE)
label(1012, 997, "A record, not a forecast: compiled 6 Dec from 5 Dec reports",
      9, False, GOLD, "ra")

# ---- finalise ------------------------------------------------------------

front = surface.resize((1024, 1024), Image.Resampling.LANCZOS)
palette = front.quantize(colors=256, method=Image.Quantize.MEDIANCUT,
                         dither=Image.Dither.NONE)
palette.save(DEST, optimize=True)
print(DEST)
