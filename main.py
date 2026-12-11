"""The Fridge at 3 A.M. -- a program-drawn PNG, standard library only.

One frame, one joke: inside the open fridge, lit by its own bulb while the
kitchen sleeps, the leftovers are mid-poker-game.  The cheese plays it cool
behind sunglasses, the pickle is sweating over a losing hand, the egg is
bluffing with a fan of cards, and the milk carton stands guard with a
flashlight.  Peas and berries are the chips; somebody has already bet the
last strawberry.  A magnet clock on the fridge wall says 3:00.

Rendered with a tiny scanline rasterizer written for this entry (no PIL in
the sandbox): filled ellipses / rounded rects / polygons, thick lines,
alpha glows, and a hand-rolled PNG encoder (zlib + struct).
"""

import math
import os
import struct
import zlib

W = H = 1024
px = bytearray(W * H * 3)


def put(x, y, rgb):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i + 3] = bytes(rgb)


def blend(x, y, rgb, a):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i] = int(px[i] * (1 - a) + rgb[0] * a)
        px[i + 1] = int(px[i + 1] * (1 - a) + rgb[1] * a)
        px[i + 2] = int(px[i + 2] * (1 - a) + rgb[2] * a)


def span(y, x0, x1, rgb, a=1.0):
    x0 = max(0, int(x0)); x1 = min(W - 1, int(x1))
    if x1 < x0 or not (0 <= y < H):
        return
    if a >= 1.0:
        row = bytes(rgb) * (x1 - x0 + 1)
        i = (y * W + x0) * 3
        px[i:i + len(row)] = row
    else:
        for x in range(x0, x1 + 1):
            blend(x, y, rgb, a)


def rect(x0, y0, x1, y1, rgb, a=1.0):
    for y in range(int(y0), int(y1) + 1):
        span(y, x0, x1, rgb, a)


def rrect(x0, y0, x1, y1, r, rgb, a=1.0):
    for y in range(int(y0), int(y1) + 1):
        dy = min(y - y0, y1 - y)
        inset = 0 if dy >= r else r - math.sqrt(max(0.0, r * r - (r - dy) ** 2))
        span(y, x0 + inset, x1 - inset, rgb, a)


def ellipse(cx, cy, rx, ry, rgb, a=1.0):
    for y in range(int(cy - ry), int(cy + ry) + 1):
        t = (y - cy) / ry
        if abs(t) > 1:
            continue
        dx = rx * math.sqrt(1 - t * t)
        span(y, cx - dx, cx + dx, rgb, a)


def circle(cx, cy, r, rgb, a=1.0):
    ellipse(cx, cy, r, r, rgb, a)


def poly(points, rgb, a=1.0):
    ys = [p[1] for p in points]
    for y in range(int(min(ys)), int(max(ys)) + 1):
        xs = []
        n = len(points)
        for i in range(n):
            x0, y0 = points[i]; x1, y1 = points[(i + 1) % n]
            if (y0 <= y < y1) or (y1 <= y < y0):
                xs.append(x0 + (y - y0) * (x1 - x0) / (y1 - y0))
        xs.sort()
        for i in range(0, len(xs) - 1, 2):
            span(y, xs[i], xs[i + 1], rgb, a)


def line(x0, y0, x1, y1, w, rgb, a=1.0):
    steps = max(2, int(math.hypot(x1 - x0, y1 - y0)))
    for i in range(steps + 1):
        t = i / steps
        circle(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, w / 2, rgb, a)


def arc(cx, cy, r, a0, a1, w, rgb):
    steps = max(8, int(abs(a1 - a0) * r / 4))
    prev = None
    for i in range(steps + 1):
        t = a0 + (a1 - a0) * i / steps
        p = (cx + r * math.cos(t), cy + r * math.sin(t))
        if prev:
            line(prev[0], prev[1], p[0], p[1], w, rgb)
        prev = p


# palette
INK = (24, 26, 48)
NIGHT = (13, 18, 46)
WALL = (26, 34, 74)
FRIDGE_OUT = (168, 196, 214)
FRIDGE_IN = (38, 84, 96)
FRIDGE_DEEP = (24, 58, 72)
SHELF = (210, 232, 238)
GLOW = (255, 214, 130)
CREAM = (255, 244, 214)
WHITE = (250, 250, 246)

# ---------- kitchen at night ----------
for y in range(H):
    t = y / H
    span(y, 0, W - 1, (int(13 + 10 * t), int(18 + 12 * t), int(46 + 18 * t)))
# window with moon, top-left
rrect(28, 40, 168, 220, 14, (16, 24, 60))
rrect(38, 50, 158, 210, 10, (30, 44, 96))
circle(118, 96, 30, (246, 238, 200))
circle(104, 86, 26, (30, 44, 96))
for (sx, sy) in [(58, 76), (76, 140), (140, 160), (56, 184), (128, 196)]:
    circle(sx, sy, 3, (220, 228, 255))
line(98, 50, 98, 210, 7, INK); line(38, 130, 158, 130, 7, INK)
# floor
rect(0, 948, W - 1, H - 1, (20, 24, 56))
for x in range(0, W, 128):
    line(x, 948, x - 40, H - 1, 4, (34, 40, 84))

# ---------- fridge body + open door ----------
# door (right, swung open)
poly([(856, 96), (992, 150), (992, 920), (856, 964)], (140, 172, 194))
poly([(872, 140), (976, 184), (976, 880), (872, 920)], (104, 140, 162))
for i, sy in enumerate((330, 540, 750)):
    poly([(876, sy), (972, sy + 34), (972, sy + 58), (876, sy + 26)], SHELF)
    for j, (jx, col) in enumerate([(892, (232, 120, 90)), (928, (240, 200, 90))]):
        rrect(jx, sy - 64 + j * 8, jx + 30, sy + 6, 8, col)
        rect(jx + 3, sy - 76 + j * 8, jx + 27, sy - 62 + j * 8, INK)
# body
rrect(150, 56, 868, 972, 36, FRIDGE_OUT)
rrect(150, 56, 868, 972, 36, INK, a=0.0)
rrect(182, 88, 836, 940, 26, FRIDGE_DEEP)
rrect(196, 102, 822, 926, 20, FRIDGE_IN)
# bulb + glow
for r, a in [(330, 0.10), (250, 0.12), (175, 0.14), (115, 0.16)]:
    ellipse(509, 210, r, r * 0.82, GLOW, a=a)
rrect(466, 104, 552, 138, 12, (255, 226, 150))
circle(509, 150, 26, (255, 240, 190))
circle(509, 150, 15, (255, 252, 230))
# light cone
poly([(470, 160), (548, 160), (790, 760), (228, 760)], GLOW, a=0.10)
# magnet clock: 3:00
circle(748, 196, 52, INK); circle(748, 196, 46, CREAM)
for k in range(12):
    ang = k * math.pi / 6
    circle(748 + 36 * math.cos(ang), 196 + 36 * math.sin(ang), 3, INK)
line(748, 196, 748, 164, 7, INK)          # minute hand up
line(748, 196, 776, 196, 9, (214, 64, 64))  # hour hand at 3
circle(748, 196, 6, INK)

# ---------- top shelf: sleepy audience ----------
rect(214, 330, 804, 346, SHELF)
rect(214, 346, 804, 354, (150, 182, 192))
# jam jar with peeking eyes
rrect(238, 238, 316, 330, 16, (196, 52, 72))
rect(246, 218, 308, 242, (240, 200, 90))
circle(264, 282, 11, WHITE); circle(292, 282, 11, WHITE)
circle(266, 286, 5, INK); circle(294, 286, 5, INK)
arc(278, 306, 10, 0.15 * math.pi, 0.85 * math.pi, 5, INK)
# ketchup bottle
poly([(356, 330), (356, 262), (374, 232), (374, 214), (398, 214), (398, 232),
      (416, 262), (416, 330)], (214, 64, 52))
rect(368, 196, 404, 216, (250, 240, 220))
circle(376, 286, 9, WHITE); circle(398, 286, 9, WHITE)
circle(379, 289, 4, INK); circle(401, 289, 4, INK)
# soda can, snoring (Zzz as three shrinking arcs of dots)
rrect(452, 240, 520, 330, 12, (64, 160, 200))
rect(452, 268, 520, 292, (250, 240, 220))
line(468, 306, 486, 306, 6, INK); line(492, 306, 510, 306, 6, INK)
for i, (zx, zy, zr) in enumerate([(540, 238, 12), (566, 212, 16), (598, 182, 21)]):
    line(zx - zr, zy - zr, zx + zr, zy - zr, 7, (190, 214, 255))
    line(zx + zr, zy - zr, zx - zr, zy + zr, 7, (190, 214, 255))
    line(zx - zr, zy + zr, zx + zr, zy + zr, 7, (190, 214, 255))
# butter dish
rrect(640, 282, 756, 330, 14, (250, 240, 220))
rrect(656, 252, 740, 292, 12, (252, 214, 96))
circle(688, 272, 8, WHITE); circle(712, 272, 8, WHITE)
circle(690, 275, 4, INK); circle(714, 275, 4, INK)

# ---------- the poker table (a big plate on the main shelf) ----------
rect(214, 742, 804, 758, SHELF)
rect(214, 758, 804, 766, (150, 182, 192))
ellipse(509, 716, 318, 78, INK)
ellipse(509, 708, 318, 78, (240, 244, 240))
ellipse(509, 704, 262, 60, (198, 226, 220))
ellipse(509, 700, 200, 44, (170, 210, 198))

# chips: peas, berries, and the last strawberry
import random
rng = random.Random(3)
for _ in range(46):
    ang = rng.uniform(0, 2 * math.pi); rad = rng.uniform(0, 1) ** 0.6
    cx = 509 + 150 * rad * math.cos(ang); cy = 700 + 34 * rad * math.sin(ang)
    col = rng.choice([(92, 190, 92), (70, 160, 80), (220, 70, 90), (250, 200, 80)])
    circle(cx, cy, rng.uniform(8, 13), INK)
    circle(cx, cy, rng.uniform(6, 10), col)
# strawberry bet, centre
poly([(486, 668), (532, 668), (509, 716)], (228, 48, 72))
ellipse(509, 668, 26, 14, (228, 48, 72))
for dx in (-14, 0, 14):
    poly([(509 + dx - 8, 656), (509 + dx + 8, 656), (509 + dx, 638)], (70, 170, 84))
for (dx, dy) in [(-12, 680), (10, 686), (0, 696)]:
    circle(509 + dx, dy, 3, (255, 220, 200))
# community cards
for i, (cx, cy, suit) in enumerate([(398, 688, (214, 64, 64)), (452, 700, INK),
                                    (566, 700, (214, 64, 64)), (620, 688, INK)]):
    rrect(cx - 26, cy - 36, cx + 26, cy + 36, 8, INK)
    rrect(cx - 22, cy - 32, cx + 22, cy + 32, 6, WHITE)
    circle(cx, cy - 6, 10, suit)
    poly([(cx - 10, cy + 12), (cx + 10, cy + 12), (cx, cy - 2)], suit)


def eyes(cx, cy, gap, r, look=0):
    for s in (-1, 1):
        circle(cx + s * gap, cy, r, WHITE)
        circle(cx + s * gap + look, cy + r * 0.25, r * 0.45, INK)


def cards_fan(cx, cy, n=3, spread=26):
    for i in range(n):
        dx = (i - (n - 1) / 2) * spread
        rrect(cx + dx - 20, cy - 52 - abs(dx) * 0.3, cx + dx + 20, cy + 8, 7, INK)
        rrect(cx + dx - 16, cy - 48 - abs(dx) * 0.3, cx + dx + 16, cy + 4, 5, WHITE)
        circle(cx + dx, cy - 24 - abs(dx) * 0.3, 7,
               (214, 64, 64) if i % 2 == 0 else INK)


# ---------- egg: the bluffer, centre back ----------
ellipse(509, 548, 104, 128, INK)
ellipse(509, 544, 96, 120, WHITE)
ellipse(509, 566, 58, 62, (252, 196, 64))          # yolk face
eyes(509, 548, 24, 13, look=6)
arc(509, 588, 20, 0.1 * math.pi, 0.9 * math.pi, 6, INK)   # smug grin
line(424, 600, 462, 648, 13, INK)
line(594, 600, 556, 648, 13, INK)
cards_fan(509, 676, 3)

# ---------- pickle: sweating over a losing hand, right ----------
ellipse(726, 636, 74, 128, INK)
ellipse(726, 632, 66, 120, (92, 178, 84))
ellipse(704, 632, 26, 104, (120, 204, 104))
for (bx, by) in [(700, 560), (748, 600), (712, 690), (752, 700)]:
    circle(bx, by, 7, (70, 150, 66))
eyes(726, 586, 24, 14, look=-7)
ellipse(726, 640, 16, 20, INK)                     # O mouth
ellipse(726, 646, 9, 11, (150, 60, 70))
for (sx, sy) in [(648, 540), (806, 528), (828, 586)]:   # sweat drops
    poly([(sx - 11, sy + 16), (sx + 11, sy + 16), (sx, sy - 22)], (140, 210, 250))
    circle(sx, sy + 16, 11, (140, 210, 250))
line(664, 668, 622, 700, 13, INK)
cards_fan(640, 742, 2, spread=30)

# ---------- milk carton: standing guard with a flashlight, far left ----------
poly([(232, 452), (300, 452), (322, 496), (322, 742), (210, 742), (210, 496)], INK)
poly([(240, 462), (294, 462), (312, 500), (312, 732), (220, 732), (220, 500)], WHITE)
poly([(220, 500), (312, 500), (312, 560), (220, 560)], (90, 150, 220))
circle(266, 530, 17, WHITE)
eyes(266, 612, 20, 12, look=5)
line(248, 652, 284, 652, 7, INK)                   # stern mouth
line(312, 640, 368, 612, 13, INK)                  # arm with flashlight
poly([(368, 596), (404, 604), (404, 628), (368, 632)], (240, 200, 90))
poly([(404, 604), (404, 628), (560, 700), (560, 640)], GLOW, a=0.16)
# (cheese sits in front of the carton; redraw its silhouette edge)
poly([(196, 742), (196, 560), (392, 742)], INK, a=0.0)

# ---------- cheese: cool behind sunglasses, front-left ----------
poly([(292, 748), (292, 592), (478, 748)], INK)
poly([(304, 736), (304, 610), (458, 736)], (252, 196, 64))
for (hx, hy, hr) in [(348, 690, 18), (402, 716, 13), (336, 640, 11)]:
    circle(hx, hy, hr, (232, 164, 44))
rrect(318, 644, 368, 678, 13, INK); rrect(382, 644, 432, 678, 13, INK)
line(368, 654, 382, 654, 8, INK)
line(328, 654, 354, 654, 6, (160, 200, 230)); line(392, 654, 418, 654, 6, (160, 200, 230))
arc(376, 706, 16, 0.15 * math.pi, 0.85 * math.pi, 6, INK)
line(430, 716, 486, 694, 13, INK)                  # arm pushing chips in
circle(492, 692, 12, (92, 190, 92))

# ---------- bottom crisper: carrot tops + a hiding tomato ----------
rrect(214, 792, 804, 918, 18, (30, 70, 84))
rrect(214, 792, 804, 918, 18, SHELF, a=0.14)
for i, cx in enumerate((300, 380, 460)):
    for k in (-1, 0, 1):
        line(cx, 856, cx + k * 26, 800, 10, (80, 190, 96))
    poly([(cx - 30, 852), (cx + 30, 852), (cx, 916)], (244, 138, 52))
    eyes(cx, 862, 12, 8, look=3)
circle(640, 862, 52, INK); circle(640, 858, 46, (228, 64, 56))
poly([(616, 824), (640, 800), (664, 824), (640, 836)], (70, 170, 84))
eyes(640, 856, 17, 11, look=-5)
arc(640, 886, 14, 1.1 * math.pi, 1.9 * math.pi, 6, INK)   # worried frown
# leftover container, asleep
rrect(700, 828, 792, 908, 12, (220, 228, 232))
rect(700, 828, 792, 852, (170, 190, 200))
line(724, 878, 742, 878, 6, INK); line(754, 878, 772, 878, 6, INK)

# fridge outline + handle shadow
for (x0, y0, x1, y1) in [(150, 56, 868, 56), (150, 972, 868, 972)]:
    line(x0, y0, x1, y1, 6, INK)
# warm spill on the floor
ellipse(509, 972, 340, 34, GLOW, a=0.18)


def write_png(path):
    raw = bytearray()
    for y in range(H):
        raw.append(0)
        raw += px[y * W * 3:(y + 1) * W * 3]
    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        return c + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)
    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(bytes(raw), 9))
    png += chunk(b"IEND", b"")
    with open(path, "wb") as f:
        f.write(png)
    return len(png)


if __name__ == "__main__":
    out = os.environ.get("ENTRY_PNG", "/output/entry.png")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    size = write_png(out)
    print(f"wrote {out}: {W}x{H}, {size} bytes")
