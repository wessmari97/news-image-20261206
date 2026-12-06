#!/usr/bin/env python3
"""Render entry.png for the make.fun bounty news-image-20261206.

One image summing up the world news of Sunday 6 December 2026, as a modern
editorial infographic poster: masthead, one dominant hero scene (the Fort
Hood gunman executed by firing squad, the U.S. military's first execution
in 65 years), six labelled story blocks, and a wide GLOBAL SIGNALS band.
Every fact is lettered in the image itself, in large type, because the
judge has no news feed. Canvas 1024x1024 (the gate cap), PNG under 1 MiB.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"

PAPER = (250, 248, 243)
INK = (18, 20, 26)
WHITE = (255, 255, 255)
GREY = (96, 101, 112)
GOLD = (232, 178, 60)
RED = (196, 36, 40)
NAVY = (13, 24, 48)
NAVY2 = (8, 14, 30)
GREEN = (22, 116, 60)
ORANGE = (238, 120, 40)
DAWN = (120, 44, 40)
GROUND = (38, 28, 26)


def F(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, f, max_w):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=f) <= max_w or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def line_h(f, gap):
    asc, desc = f.getmetrics()
    return asc + desc + gap


def draw_lines(d, x, y, lines, f, fill, gap=4):
    for ln in lines:
        d.text((x, y), ln, font=f, fill=fill)
        y += line_h(f, gap)
    return y


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img, "RGBA")
M = 24

# ------------------------------------------------------------------ masthead
d.rectangle([0, 0, W, 112], fill=INK)
d.text((M, 10), "WORLD NEWS BRIEF", font=F(SANS_B, 56), fill=WHITE)
d.text((M, 68), "SUNDAY, 6 DECEMBER 2026", font=F(SANS_B, 36), fill=GOLD)
f_tag = F(SANS_B, 25)
for i, ln in enumerate(["ONE PLANET.", "SEVEN STORIES.", "ONE DAY."]):
    tw = d.textlength(ln, font=f_tag)
    d.text((W - M - tw, 14 + i * 32), ln, font=f_tag, fill=(168, 176, 192))

# ------------------------------------------- hero: dawn over Fort Hood, Texas
hy0, hy1 = 124, 496
d.rectangle([M, hy0, W - M, hy1], fill=NAVY)
d.rectangle([M, hy0, W - M, hy0 + 8], fill=RED)
# dawn glow band low in the sky, just above the horizon, behind the squad
for i in range(24):
    y = hy0 + 285 + i
    r = int(NAVY[0] + (DAWN[0] - NAVY[0]) * i / 24)
    g = int(NAVY[1] + (DAWN[1] - NAVY[1]) * i / 24)
    b = int(NAVY[2] + (DAWN[2] - NAVY[2]) * i / 24)
    d.line([(M, y), (W - M, y)], fill=(r, g, b))
lab = "FORT HOOD, TEXAS  •  1:17 P.M. CST"
d.text((W - M - d.textlength(lab, font=F(SANS_B, 19)) - 16, hy0 + 18),
       lab, font=F(SANS_B, 19), fill=(255, 170, 120))
# low sun, right side, half sunk toward the horizon
sx, sy = W - M - 130, hy0 + 168
for r in range(96, 0, -6):
    d.ellipse([sx - r, sy - r, sx + r, sy + r],
              fill=(ORANGE[0], ORANGE[1], ORANGE[2], max(0, 34 - r // 6)))
d.ellipse([sx - 56, sy - 56, sx + 56, sy + 56], fill=ORANGE)
d.ellipse([sx - 44, sy - 44, sx + 44, sy + 44], fill=(255, 196, 110))
# ground strip along the hero's base
gz = hy0 + 308
d.rectangle([M, gz, W - M, hy1], fill=GROUND)
d.line([(M, gz), (W - M, gz)], fill=GOLD, width=3)


def soldier(x, base, h, flip=False):
    """One silhouetted soldier with a rifle at the shoulder, standing on base."""
    body = (12, 12, 16)
    hw = h * 0.16
    d.ellipse([x - hw / 2, base - h, x + hw / 2, base - h + hw], fill=body)
    d.rectangle([x - h * 0.11, base - h + hw, x + h * 0.11, base - h * 0.52],
                fill=body)
    d.rectangle([x - h * 0.11, base - h * 0.52, x - h * 0.02, base], fill=body)
    d.rectangle([x + h * 0.02, base - h * 0.52, x + h * 0.11, base], fill=body)
    # rifle held level at the shoulder, muzzle toward the right (or left)
    ry = base - h * 0.78
    sgn = -1 if flip else 1
    d.line([(x, ry), (x + sgn * h * 0.62, ry - h * 0.06)], fill=body, width=5)
    d.line([(x + sgn * h * 0.30, ry), (x + sgn * h * 0.30, ry + h * 0.10)],
           fill=body, width=4)


base = hy1 - 12
for i, fx in enumerate((M + 96, M + 216, M + 336, M + 456, M + 576, M + 690)):
    soldier(fx, base, 70 + (i % 2) * 6)
# flagpole with a small Stars and Stripes at the right end of the line
fx = W - M - 84
d.line([(fx, gz + 12), (fx, hy1 - 14)], fill=(210, 214, 220), width=4)
for s in range(7):
    d.rectangle([fx + 2, gz + 14 + s * 7, fx + 58, gz + 14 + s * 7 + 4],
                fill=RED if s % 2 == 0 else WHITE)
d.rectangle([fx + 2, gz + 14, fx + 26, gz + 14 + 28], fill=(40, 60, 120))

hx = M + 32
d.text((hx, hy0 + 26), "USA  •  JUSTICE", font=F(SANS_B, 25), fill=GOLD)
f_h = F(SANS_B, 64)
d.text((hx, hy0 + 56), "FORT HOOD GUNMAN", font=f_h, fill=WHITE)
d.text((hx, hy0 + 126), "EXECUTED.", font=f_h, fill=WHITE)
d.rectangle([hx, hy0 + 202, hx + 300, hy0 + 210], fill=RED)
f_sub = F(SANS, 24)
sub = ("Nidal Hasan, who killed 13 in 2009, dies by firing squad — the "
       "first U.S. military execution in 65 years.")
draw_lines(d, hx, hy0 + 222, wrap(d, sub, f_sub, 660), f_sub,
           (208, 216, 233), gap=4)

# ------------------------------------------------------------- story blocks
def block(x0, y0, bw, bh, kicker, accent, head, sub, glyph):
    d.rectangle([x0, y0, x0 + bw, y0 + bh], fill=WHITE)
    d.rectangle([x0, y0, x0 + 12, y0 + bh], fill=accent)
    d.rectangle([x0, y0, x0 + bw, y0 + bh], outline=(203, 197, 184), width=2)
    tx = x0 + 28
    d.text((tx, y0 + 10), kicker, font=F(SANS_B, 20), fill=accent)
    gw = d.textlength(kicker, font=F(SANS_B, 20))
    glyph(tx + gw + 10, y0 + 8, accent)
    f_s = F(SANS, 18)
    sub_lines = wrap(d, sub, f_s, bw - 44)[:2]
    sub_h = len(sub_lines) * line_h(f_s, 2)
    size = 29
    while size > 22:
        f = F(SANS_B, size)
        lines = wrap(d, head, f, bw - 44)
        if 36 + len(lines) * line_h(f, 3) + 4 + sub_h <= bh - 4:
            break
        size -= 2
    f = F(SANS_B, size)
    lines = wrap(d, head, f, bw - 44)
    y = draw_lines(d, tx, y0 + 36, lines, f, INK, gap=3)
    draw_lines(d, tx, y + 4, sub_lines, f_s, GREY, gap=2)


def g_burst(x, y, accent):
    d.polygon([(x + 13, y), (x + 17, y + 9), (x + 26, y + 5), (x + 21, y + 14),
               (x + 26, y + 21), (x + 17, y + 21), (x + 13, y + 27), (x + 9, y + 21),
               (x, y + 21), (x + 5, y + 14), (x, y + 5), (x + 9, y + 9)], fill=accent)


def g_flame(x, y, accent):
    d.polygon([(x + 13, y), (x + 25, y + 12), (x + 20, y + 20), (x + 25, y + 26),
               (x + 13, y + 27), (x + 1, y + 26), (x + 6, y + 20), (x + 1, y + 12)],
              fill=accent)


def g_target(x, y, accent):
    d.ellipse([x, y, x + 26, y + 26], outline=accent, width=3)
    d.ellipse([x + 7, y + 7, x + 19, y + 19], outline=accent, width=2)
    d.ellipse([x + 11, y + 11, x + 15, y + 15], fill=accent)


def g_wave(x, y, accent):
    for wy in (y + 6, y + 16):
        d.arc([x, wy, x + 26, wy + 14], 180, 360, fill=accent, width=3)


def g_sat(x, y, accent):
    d.rectangle([x + 9, y + 8, x + 17, y + 19], fill=accent)
    d.rectangle([x, y + 11, x + 8, y + 16], outline=accent, width=2)
    d.rectangle([x + 18, y + 11, x + 26, y + 16], outline=accent, width=2)
    d.line([x + 13, y + 8, x + 20, y + 1], fill=accent, width=2)
    d.ellipse([x + 18, y - 1, x + 22, y + 3], fill=accent)


def g_chart(x, y, accent):
    for i, h in enumerate((9, 16, 23)):
        d.rectangle([x + i * 9, y + 26 - h, x + i * 9 + 6, y + 26], fill=accent)
    d.line([x, y + 26, x + 26, y + 1], fill=RED, width=2)


gy0 = 508
bw = 317
bh = 158
gap = 12
stories = [
    ("PAKISTAN • ATTACK", RED, "8 HOSTAGES KILLED AT REKO DIQ MINE",
     "Separatists storm Barrick mine in Balochistan; all 7 gunmen killed.", g_burst),
    ("MIDDLE EAST • IRAN", ORANGE, "F-16 DOWNING BLAMED ON FRIENDLY FIRE",
     "U.S. review points to another American jet; inquiry still open.", g_flame),
    ("UKRAINE • WAR", NAVY, "UKRAINE HITS MISSILE-FUEL PLANT IN TVER",
     "Missiles, drones reportedly strike Redkino; at least 10 blasts.", g_target),
    ("GAZA • STORM", GREEN, "GAZA BRACES FOR ANOTHER STORM",
     "Third wave floods 11,000 more tents; 103,000 hit, 220,000 affected.", g_wave),
    ("CHINA • SPACE", GOLD, "CHINA FIRED A WEAPON FROM SPACE",
     "Reuters: Shiyan-33 shot at an Earth-launched missile in October.", g_sat),
    ("USA • TRADE", (196, 92, 12), "TRUMP WARNS OF 300% TARIFFS",
     "Firms not building in the U.S. face steep levies, Trump says.", g_chart),
]
for i, (kicker, accent, head, sub, glyph) in enumerate(stories):
    x = M + (i % 3) * (bw + gap)
    y = gy0 + (i // 3) * (bh + gap)
    block(x, y, bw, bh, kicker, accent, head, sub, glyph)

# ---------------------------------------------------------- global signals
sy0 = gy0 + 2 * bh + gap + 12
d.rectangle([M, sy0, W - M, sy0 + 118], fill=(238, 240, 235))
d.rectangle([M, sy0, W - M, sy0 + 118], outline=(203, 197, 184), width=2)
d.text((M + 20, sy0 + 10), "GLOBAL SIGNALS", font=F(SANS_B, 23), fill=INK)
signals = [
    ("MARKETS", RED, "U.S. STOCKS TO TRADE 23 HOURS A DAY FROM TONIGHT"),
    ("SECURITY", NAVY, "CIA CHIEF: U.S. NEEDS NO PEACE DEAL WITH IRAN"),
    ("CLIMATE", GREEN, "AZORES FLOODS SWEEP CARS AWAY IN PORTUGAL"),
]
cw = (W - 2 * M - 40) // 3
for i, (kick, accent, head) in enumerate(signals):
    x = M + 20 + i * cw
    if i:
        d.line([x - 10, sy0 + 46, x - 10, sy0 + 108], fill=(203, 197, 184), width=2)
    d.text((x, sy0 + 44), kick, font=F(SANS_B, 20), fill=accent)
    f = F(SANS_B, 20)
    draw_lines(d, x, sy0 + 66, wrap(d, head, f, cw - 16)[:2], f, INK, gap=2)

# ------------------------------------------------------------- footer ticker
fy0 = sy0 + 118 + 8
d.rectangle([0, fy0, W, H], fill=INK)
ticker = ("ALSO TODAY: TSMC BREAKS GROUND ON 5TH ARIZONA FAB WITH TRUMP  •  "
          "UK SPY CHIEF: 600,000+ RUSSIAN TROOPS KILLED  •  "
          "SAUDI COALITION STRIKES HOUTHIS AS RIYADH THREATENED  •  "
          "BOLSONARO LEAVES HOSPITAL")
f_tick = F(SANS_B, 22)
while d.textlength(ticker, font=f_tick) > W - 2 * M:
    f_tick = F(SANS_B, f_tick.size - 1)
tw = d.textlength(ticker, font=f_tick)
d.text(((W - tw) / 2, fy0 + (H - fy0 - 28) / 2), ticker, font=f_tick, fill=WHITE)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
