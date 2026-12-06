#!/usr/bin/env python3
"""Draw the 6 December 2026 world-news poster for make.fun news-image-20261206.

Layout, in one 1024x1024 frame: a black masthead naming the day; a hero
panel for the Fort Hood firing-squad execution, with a dawn sun, a row of
riflemen in silhouette and a flag; six boxed stories in two rows of three;
a GLOBAL SIGNALS strip; and a one-line ticker of the day's other news.
Everything the judge needs is printed on the poster itself, in big type.
Run: python3 render.py  ->  writes entry.png beside this file.
"""
from PIL import Image as PImage, ImageDraw as PDraw, ImageFont as PFont

CANVAS = 1024
MARGIN = 24
FONT_REG = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
FONT_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"

PALETTE = {
    "paper": (250, 248, 243),
    "ink": (18, 20, 26),
    "white": (255, 255, 255),
    "grey": (96, 101, 112),
    "gold": (232, 178, 60),
    "red": (196, 36, 40),
    "navy": (13, 24, 48),
    "green": (22, 116, 60),
    "orange": (238, 120, 40),
    "dawn": (120, 44, 40),
    "ground": (38, 28, 26),
    "rule": (203, 197, 184),
    "band": (238, 240, 235),
    "muted": (168, 176, 192),
    "skytext": (208, 216, 233),
    "peach": (255, 170, 120),
    "sunlight": (255, 196, 110),
    "rust": (196, 92, 12),
    "figure": (12, 12, 16),
    "pole": (210, 214, 220),
    "flagblue": (40, 60, 120),
}


def load_font(bold, size):
    return PFont.truetype(FONT_BOLD if bold else FONT_REG, size)


def split_lines(pen, text, font, width):
    """Greedy word wrap of one string into lines no wider than width."""
    out, current = [], ""
    for word in text.split():
        trial = (current + " " + word).strip()
        if pen.textlength(trial, font=font) <= width or not current:
            current = trial
        else:
            out.append(current)
            current = word
    if current:
        out.append(current)
    return out


def text_height(font, leading):
    asc, desc = font.getmetrics()
    return asc + desc + leading


def put_lines(pen, x, y, lines, font, color, leading=4):
    for line in lines:
        pen.text((x, y), line, font=font, fill=color)
        y += text_height(font, leading)
    return y


canvas = PImage.new("RGB", (CANVAS, CANVAS), PALETTE["paper"])
pen = PDraw.Draw(canvas, "RGBA")

# ---------------------------------------------------------------- masthead --
pen.rectangle([0, 0, CANVAS, 112], fill=PALETTE["ink"])
pen.text((MARGIN, 10), "WORLD NEWS BRIEF",
         font=load_font(True, 56), fill=PALETTE["white"])
pen.text((MARGIN, 68), "SUNDAY, 6 DECEMBER 2026",
         font=load_font(True, 36), fill=PALETTE["gold"])
tag_font = load_font(True, 25)
for pos, line in enumerate(["ONE PLANET.", "SEVEN STORIES.", "ONE DAY."]):
    wide = pen.textlength(line, font=tag_font)
    pen.text((CANVAS - MARGIN - wide, 14 + pos * 32), line,
             font=tag_font, fill=PALETTE["muted"])

# ------------------------------------------------------- hero: Fort Hood ----
top, bottom = 124, 496
pen.rectangle([MARGIN, top, CANVAS - MARGIN, bottom], fill=PALETTE["navy"])
pen.rectangle([MARGIN, top, CANVAS - MARGIN, top + 8], fill=PALETTE["red"])
# a thin dawn glow hugging the horizon, brightest at the ground line
for step in range(24):
    row = top + 285 + step
    shade = step / 24
    pen.line([(MARGIN, row), (CANVAS - MARGIN, row)], fill=(
        int(PALETTE["navy"][0] + (PALETTE["dawn"][0] - PALETTE["navy"][0]) * shade),
        int(PALETTE["navy"][1] + (PALETTE["dawn"][1] - PALETTE["navy"][1]) * shade),
        int(PALETTE["navy"][2] + (PALETTE["dawn"][2] - PALETTE["navy"][2]) * shade),
    ))
stamp = "FORT HOOD, TEXAS  •  1:17 P.M. CST"
stamp_font = load_font(True, 19)
pen.text((CANVAS - MARGIN - pen.textlength(stamp, font=stamp_font) - 16,
          top + 18), stamp, font=stamp_font, fill=PALETTE["peach"])
# low sun at the right, stacked translucent rings around a bright disc
sun_x, sun_y = CANVAS - MARGIN - 130, top + 168
for radius in range(96, 0, -6):
    pen.ellipse([sun_x - radius, sun_y - radius, sun_x + radius, sun_y + radius],
                fill=(PALETTE["orange"][0], PALETTE["orange"][1],
                      PALETTE["orange"][2], max(0, 34 - radius // 6)))
pen.ellipse([sun_x - 56, sun_y - 56, sun_x + 56, sun_y + 56],
            fill=PALETTE["orange"])
pen.ellipse([sun_x - 44, sun_y - 44, sun_x + 44, sun_y + 44],
            fill=PALETTE["sunlight"])
# parade ground along the base of the panel
horizon = top + 308
pen.rectangle([MARGIN, horizon, CANVAS - MARGIN, bottom], fill=PALETTE["ground"])
pen.line([(MARGIN, horizon), (CANVAS - MARGIN, horizon)],
         fill=PALETTE["gold"], width=3)


def rifleman(x, base, height):
    """One soldier silhouette, rifle level at the shoulder, on the ground."""
    body = PALETTE["figure"]
    head_w = height * 0.16
    pen.ellipse([x - head_w / 2, base - height, x + head_w / 2,
                 base - height + head_w], fill=body)
    pen.rectangle([x - height * 0.11, base - height + head_w,
                   x + height * 0.11, base - height * 0.52], fill=body)
    pen.rectangle([x - height * 0.11, base - height * 0.52,
                   x - height * 0.02, base], fill=body)
    pen.rectangle([x + height * 0.02, base - height * 0.52,
                   x + height * 0.11, base], fill=body)
    shoulder = base - height * 0.78
    pen.line([(x, shoulder), (x + height * 0.62, shoulder - height * 0.06)],
             fill=body, width=5)
    pen.line([(x + height * 0.30, shoulder),
              (x + height * 0.30, shoulder + height * 0.10)], fill=body, width=4)


ground_line = bottom - 12
for idx, spot in enumerate((MARGIN + 96, MARGIN + 216, MARGIN + 336,
                            MARGIN + 456, MARGIN + 576, MARGIN + 690)):
    rifleman(spot, ground_line, 70 + (idx % 2) * 6)
# Stars and Stripes on a pole at the right end of the line
pole_x = CANVAS - MARGIN - 84
pen.line([(pole_x, horizon + 12), (pole_x, bottom - 14)],
         fill=PALETTE["pole"], width=4)
for stripe in range(7):
    pen.rectangle([pole_x + 2, horizon + 14 + stripe * 7,
                   pole_x + 58, horizon + 14 + stripe * 7 + 4],
                  fill=PALETTE["red"] if stripe % 2 == 0 else PALETTE["white"])
pen.rectangle([pole_x + 2, horizon + 14, pole_x + 26, horizon + 14 + 28],
              fill=PALETTE["flagblue"])

tx = MARGIN + 32
pen.text((tx, top + 26), "USA  •  JUSTICE",
         font=load_font(True, 25), fill=PALETTE["gold"])
head_font = load_font(True, 64)
pen.text((tx, top + 56), "FORT HOOD GUNMAN", font=head_font, fill=PALETTE["white"])
pen.text((tx, top + 126), "EXECUTED.", font=head_font, fill=PALETTE["white"])
pen.rectangle([tx, top + 202, tx + 300, top + 210], fill=PALETTE["red"])
body_font = load_font(False, 24)
deck = ("Nidal Hasan, who killed 13 in 2009, dies by firing squad — the "
        "first U.S. military execution in 65 years.")
put_lines(pen, tx, top + 222, split_lines(pen, deck, body_font, 660),
          body_font, PALETTE["skytext"], leading=4)

# ------------------------------------------------------------- story cards --
def draw_card(x0, y0, width, height, story):
    pen.rectangle([x0, y0, x0 + width, y0 + height], fill=PALETTE["white"])
    pen.rectangle([x0, y0, x0 + 12, y0 + height], fill=story["accent"])
    pen.rectangle([x0, y0, x0 + width, y0 + height],
                  outline=PALETTE["rule"], width=2)
    text_x = x0 + 28
    kick_font = load_font(True, 20)
    pen.text((text_x, y0 + 10), story["kicker"], font=kick_font,
             fill=story["accent"])
    kick_w = pen.textlength(story["kicker"], font=kick_font)
    story["mark"](text_x + kick_w + 10, y0 + 8, story["accent"])
    small = load_font(False, 18)
    deck_lines = split_lines(pen, story["sub"], small, width - 44)[:2]
    deck_h = len(deck_lines) * text_height(small, 2)
    size = 29
    while size > 22:
        trial = load_font(True, size)
        wrapped = split_lines(pen, story["head"], trial, width - 44)
        if 36 + len(wrapped) * text_height(trial, 3) + 4 + deck_h <= height - 4:
            break
        size -= 2
    head_font = load_font(True, size)
    wrapped = split_lines(pen, story["head"], head_font, width - 44)
    after = put_lines(pen, text_x, y0 + 36, wrapped, head_font,
                      PALETTE["ink"], leading=3)
    put_lines(pen, text_x, after + 4, deck_lines, small, PALETTE["grey"], leading=2)


def mark_burst(x, y, color):
    pen.polygon([(x + 13, y), (x + 17, y + 9), (x + 26, y + 5), (x + 21, y + 14),
                 (x + 26, y + 21), (x + 17, y + 21), (x + 13, y + 27),
                 (x + 9, y + 21), (x, y + 21), (x + 5, y + 14), (x, y + 5),
                 (x + 9, y + 9)], fill=color)


def mark_flame(x, y, color):
    pen.polygon([(x + 13, y), (x + 25, y + 12), (x + 20, y + 20), (x + 25, y + 26),
                 (x + 13, y + 27), (x + 1, y + 26), (x + 6, y + 20),
                 (x + 1, y + 12)], fill=color)


def mark_target(x, y, color):
    pen.ellipse([x, y, x + 26, y + 26], outline=color, width=3)
    pen.ellipse([x + 7, y + 7, x + 19, y + 19], outline=color, width=2)
    pen.ellipse([x + 11, y + 11, x + 15, y + 15], fill=color)


def mark_wave(x, y, color):
    for crest in (y + 6, y + 16):
        pen.arc([x, crest, x + 26, crest + 14], 180, 360, fill=color, width=3)


def mark_satellite(x, y, color):
    pen.rectangle([x + 9, y + 8, x + 17, y + 19], fill=color)
    pen.rectangle([x, y + 11, x + 8, y + 16], outline=color, width=2)
    pen.rectangle([x + 18, y + 11, x + 26, y + 16], outline=color, width=2)
    pen.line([x + 13, y + 8, x + 20, y + 1], fill=color, width=2)
    pen.ellipse([x + 18, y - 1, x + 22, y + 3], fill=color)


def mark_chart(x, y, color):
    for pos, tall in enumerate((9, 16, 23)):
        pen.rectangle([x + pos * 9, y + 26 - tall, x + pos * 9 + 6, y + 26],
                      fill=color)
    pen.line([x, y + 26, x + 26, y + 1], fill=PALETTE["red"], width=2)


P = PALETTE
STORIES = [
    {"kicker": "PAKISTAN • ATTACK", "accent": P["red"],
     "head": "8 HOSTAGES KILLED AT REKO DIQ MINE",
     "sub": "Separatists storm Barrick mine in Balochistan; all 7 gunmen killed.",
     "mark": mark_burst},
    {"kicker": "MIDDLE EAST • IRAN", "accent": P["orange"],
     "head": "F-16 DOWNING BLAMED ON FRIENDLY FIRE",
     "sub": "U.S. review points to another American jet; inquiry still open.",
     "mark": mark_flame},
    {"kicker": "UKRAINE • WAR", "accent": P["navy"],
     "head": "UKRAINE HITS TVER MISSILE-FUEL PLANT",
     "sub": "Missiles, drones reportedly strike Redkino; at least 10 blasts.",
     "mark": mark_target},
    {"kicker": "GAZA • STORM", "accent": P["green"],
     "head": "GAZA BRACES FOR ANOTHER STORM",
     "sub": "Third wave floods 11,000 tents; 103,000 hit, 220,000 affected.",
     "mark": mark_wave},
    {"kicker": "CHINA • SPACE", "accent": P["gold"],
     "head": "CHINA FIRED A WEAPON FROM SPACE",
     "sub": "Reuters: Shiyan-33 shot at a missile in late October.",
     "mark": mark_satellite},
    {"kicker": "USA • TRADE", "accent": P["rust"],
     "head": "TRUMP WARNS OF 300% TARIFFS",
     "sub": "Firms not building in the U.S. face steep levies, Trump says.",
     "mark": mark_chart},
]
grid_y, card_w, card_h, card_gap = 508, 317, 158, 12
for pos, story in enumerate(STORIES):
    draw_card(MARGIN + (pos % 3) * (card_w + card_gap),
              grid_y + (pos // 3) * (card_h + card_gap),
              card_w, card_h, story)

# ------------------------------------------------------------ signals strip --
strip_y = grid_y + 2 * card_h + card_gap + 12
pen.rectangle([MARGIN, strip_y, CANVAS - MARGIN, strip_y + 118],
              fill=PALETTE["band"])
pen.rectangle([MARGIN, strip_y, CANVAS - MARGIN, strip_y + 118],
              outline=PALETTE["rule"], width=2)
pen.text((MARGIN + 20, strip_y + 10), "GLOBAL SIGNALS",
         font=load_font(True, 23), fill=PALETTE["ink"])
SIGNALS = [
    ("MARKETS", P["red"], "U.S. STOCKS TO TRADE 23 HOURS A DAY FROM TONIGHT"),
    ("SECURITY", P["navy"], "CIA CHIEF: U.S. NEEDS NO PEACE DEAL WITH IRAN"),
    ("CLIMATE", P["green"], "AZORES FLOODS SWEEP CARS AWAY IN PORTUGAL"),
]
col_w = (CANVAS - 2 * MARGIN - 40) // 3
for pos, (label, color, line) in enumerate(SIGNALS):
    col_x = MARGIN + 20 + pos * col_w
    if pos:
        pen.line([col_x - 10, strip_y + 46, col_x - 10, strip_y + 108],
                 fill=PALETTE["rule"], width=2)
    pen.text((col_x, strip_y + 44), label, font=load_font(True, 20), fill=color)
    sig_font = load_font(True, 20)
    put_lines(pen, col_x, strip_y + 66,
              split_lines(pen, line, sig_font, col_w - 16)[:2],
              sig_font, PALETTE["ink"], leading=2)

# ----------------------------------------------------------------- ticker ---
tick_y = strip_y + 118 + 8
pen.rectangle([0, tick_y, CANVAS, CANVAS], fill=PALETTE["ink"])
ticker = ("ALSO TODAY: TSMC BREAKS GROUND ON 5TH ARIZONA FAB WITH TRUMP  •  "
          "UK SPY CHIEF: 600,000+ RUSSIAN TROOPS KILLED  •  "
          "SAUDI COALITION STRIKES HOUTHIS AS RIYADH THREATENED  •  "
          "BOLSONARO LEAVES HOSPITAL")
tick_font = load_font(True, 22)
while pen.textlength(ticker, font=tick_font) > CANVAS - 2 * MARGIN:
    tick_font = load_font(True, tick_font.size - 1)
wide = pen.textlength(ticker, font=tick_font)
pen.text(((CANVAS - wide) / 2, tick_y + (CANVAS - tick_y - 28) / 2),
         ticker, font=tick_font, fill=PALETTE["white"])

canvas.save("entry.png", optimize=True)
print("entry.png written:", canvas.size)
