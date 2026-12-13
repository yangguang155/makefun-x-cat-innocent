#!/usr/bin/env python3
"""One Image: The Cat Is Innocent.

Draws a single-frame picture with only the Python standard library and
writes it as a PNG to $MAKEFUN_OUTPUT_DIR/entry.png (default /output).

The gag, readable at thumbnail size: a cat sits perfectly prim and calm,
gazing off to the side as if nothing happened. Beside it lies a tipped-over
can of blue paint, and a trail of blue pawprints leads from the spill
straight to the cat -- whose one visible front paw is dipped blue.
"""
import math
import os
import struct
import zlib

W, H = 1000, 750
buf = bytearray(W * H * 3)


def put(x, y, color):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        buf[i:i + 3] = bytes(color)


def rect(x0, y0, x1, y1, color):
    for y in range(max(0, y0), min(H, y1)):
        for x in range(max(0, x0), min(W, x1)):
            put(x, y, color)


def ellipse(cx, cy, rx, ry, color):
    for y in range(int(cy - ry), int(cy + ry) + 1):
        for x in range(int(cx - rx), int(cx + rx) + 1):
            if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1.0:
                put(x, y, color)


def circle(cx, cy, r, color):
    ellipse(cx, cy, r, r, color)


def triangle(p1, p2, p3, color):
    minx = int(min(p1[0], p2[0], p3[0]))
    maxx = int(max(p1[0], p2[0], p3[0]))
    miny = int(min(p1[1], p2[1], p3[1]))
    maxy = int(max(p1[1], p2[1], p3[1]))
    d = (p2[1] - p3[1]) * (p1[0] - p3[0]) + (p3[0] - p2[0]) * (p1[1] - p3[1])
    if d == 0:
        return
    for y in range(miny, maxy + 1):
        for x in range(minx, maxx + 1):
            a = ((p2[1] - p3[1]) * (x - p3[0]) + (p3[0] - p2[0]) * (y - p3[1])) / d
            b = ((p3[1] - p1[1]) * (x - p3[0]) + (p1[0] - p3[0]) * (y - p3[1])) / d
            c = 1 - a - b
            if a >= 0 and b >= 0 and c >= 0:
                put(x, y, color)


def thick_line(x0, y0, x1, y1, width, color):
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    for i in range(steps + 1):
        t = i / steps
        circle(int(x0 + (x1 - x0) * t), int(y0 + (y1 - y0) * t), width // 2, color)


def pawprint(cx, cy, scale, angle_deg, color):
    """A paw: one big pad plus four toe beans, rotated by angle."""
    a = math.radians(angle_deg)
    ca, sa = math.cos(a), math.sin(a)

    def place(dx, dy, rx, ry):
        px = cx + (dx * ca - dy * sa) * scale
        py = cy + (dx * sa + dy * ca) * scale
        ellipse(px, py, rx * scale, ry * scale, color)

    place(0, 6, 17, 13)
    for dx, dy in ((-20, -10), (-7, -17), (7, -17), (20, -10)):
        place(dx, dy, 7, 9)


# Palette
WALL = (250, 243, 225)
FLOOR = (222, 190, 150)
FLOOR_LINE = (205, 172, 130)
RUG = (238, 214, 180)
CAT = (245, 166, 80)        # ginger
CAT_DARK = (214, 128, 52)
CREAM = (255, 244, 224)
PINK = (244, 150, 155)
INK = (52, 44, 40)
PAINT = (38, 96, 205)       # the incriminating blue
PAINT_LIGHT = (90, 140, 230)
CAN = (170, 178, 188)
CAN_DARK = (120, 128, 140)
WHITE = (255, 255, 255)

# Room: wall, floorboards, rug
rect(0, 0, W, 520, WALL)
rect(0, 520, W, H, FLOOR)
for x in range(0, W, 125):
    rect(x, 520, x + 4, H, FLOOR_LINE)
ellipse(500, 655, 430, 85, RUG)

# A picture frame on the wall, hanging crooked (nobody saw anything)
for i in range(6):
    thick_line(120 + i, 90 + i // 2, 300 + i, 70 + i // 2, 3, CAN_DARK)
    thick_line(120 + i, 90 + i // 2, 135 + i, 250 + i // 2, 3, CAN_DARK)
    thick_line(300 + i, 70 + i // 2, 315 + i, 230 + i // 2, 3, CAN_DARK)
    thick_line(135 + i, 250 + i // 2, 315 + i, 230 + i // 2, 3, CAN_DARK)
circle(185, 140, 26, (250, 205, 90))          # little sun in the picture
ellipse(255, 205, 48, 18, (160, 200, 150))    # little hill

# --- The evidence: tipped paint can and spill, left of the cat ---
ellipse(215, 640, 130, 34, PAINT)             # main spill puddle
ellipse(300, 618, 70, 22, PAINT)
ellipse(150, 612, 55, 18, PAINT_LIGHT)
circle(335, 655, 12, PAINT)
circle(105, 662, 9, PAINT)
# can lying on its side, mouth toward the spill
rect(120, 545, 235, 625, CAN)
rect(120, 545, 150, 625, CAN_DARK)
ellipse(235, 585, 16, 40, CAN_DARK)
ellipse(238, 585, 11, 32, PAINT)              # blue mouth of the can
rect(160, 560, 215, 610, WHITE)               # label
ellipse(187, 585, 16, 14, PAINT)              # blue blob on the label

# --- Pawprint trail: from the spill, straight to the cat ---
pawprint(360, 668, 1.0, 78, PAINT)
pawprint(432, 630, 1.0, 95, PAINT)
pawprint(500, 672, 1.0, 82, PAINT)
pawprint(568, 632, 1.0, 92, PAINT)
pawprint(632, 672, 1.0, 85, PAINT)

# --- The cat: sitting primly, far too calm ---
cx = 720
# tail curled neatly around its side
for t in range(0, 101):
    ang = math.radians(200 - t * 1.5)
    tx = cx + 150 + int(95 * math.cos(ang))
    ty = 615 + int(48 * math.sin(ang))
    circle(tx, ty, 20, CAT)
    if t % 24 == 0:
        circle(tx, ty, 20, CAT_DARK)
# haunches and body
ellipse(cx, 575, 128, 105, CAT)
ellipse(cx, 600, 82, 82, CREAM)               # cream chest/belly
# front legs, straight and proper
rect(cx - 62, 560, cx - 22, 672, CAT)
rect(cx + 22, 560, cx + 62, 672, CAT)
ellipse(cx - 42, 678, 30, 15, PAINT)          # THE paw, dipped blue
ellipse(cx - 42, 670, 30, 12, PAINT_LIGHT)
ellipse(cx + 42, 678, 30, 15, CREAM)          # clean paw
# head
circle(cx, 395, 105, CAT)
# ears
triangle((cx - 88, 340), (cx - 62, 235), (cx - 18, 318), CAT)
triangle((cx + 88, 340), (cx + 62, 235), (cx + 18, 318), CAT)
triangle((cx - 72, 328), (cx - 58, 268), (cx - 30, 314), PINK)
triangle((cx + 72, 328), (cx + 58, 268), (cx + 30, 314), PINK)
# forehead stripes
for dx in (-34, 0, 34):
    thick_line(cx + dx, 300, cx + dx, 338, 9, CAT_DARK)
# muzzle
ellipse(cx, 448, 52, 34, CREAM)
# eyes: half-closed, looking away to the right, utterly unbothered
ellipse(cx - 42, 392, 17, 19, WHITE)
ellipse(cx + 42, 392, 17, 19, WHITE)
circle(cx - 34, 394, 8, INK)                  # pupils slid sideways
circle(cx + 50, 394, 8, INK)
rect(cx - 62, 368, cx - 22, 388, CAT)         # heavy lids
rect(cx + 22, 368, cx + 62, 388, CAT)
thick_line(cx - 60, 388, cx - 24, 388, 5, INK)
thick_line(cx + 24, 388, cx + 60, 388, 5, INK)
# nose and tiny innocent mouth
triangle((cx - 11, 430), (cx + 11, 430), (cx, 444), PINK)
thick_line(cx, 444, cx, 454, 4, INK)
thick_line(cx, 454, cx - 14, 462, 4, INK)
thick_line(cx, 454, cx + 14, 462, 4, INK)
# whiskers
for dy, tilt in ((-8, -14), (2, 0), (12, 14)):
    thick_line(cx - 48, 440 + dy, cx - 128, 440 + dy + tilt, 4, INK)
    thick_line(cx + 48, 440 + dy, cx + 128, 440 + dy + tilt, 4, INK)
# a faint halo of innocence (a little too perfect)
for t in range(0, 361, 2):
    ang = math.radians(t)
    hx = cx + int(72 * math.cos(ang))
    hy = 212 + int(17 * math.sin(ang))
    circle(hx, hy, 6, (250, 205, 90))


def write_png(path):
    raw = bytearray()
    for y in range(H):
        raw.append(0)
        raw.extend(buf[y * W * 3:(y + 1) * W * 3])

    def chunk(kind, data):
        out = struct.pack(">I", len(data)) + kind + data
        out += struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)
        return out

    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(bytes(raw), 9))
    png += chunk(b"IEND", b"")
    with open(path, "wb") as fh:
        fh.write(png)
    os.chmod(path, 0o644)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    write_png(os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
