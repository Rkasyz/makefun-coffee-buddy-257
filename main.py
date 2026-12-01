#!/usr/bin/env python3
"""Tiny Robot Coffee Buddy Art Jam — make.fun entry.

Draws one 1024x1024 PNG of the cutest tiny robot buddy holding a cup of
coffee, as a cozy indie-game icon. Pure Pillow, no network, no timestamps,
no randomness: running it twice produces a byte-identical file.

Usage:
    MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.png
"""

import math
import os

from PIL import Image, ImageDraw, ImageFont

SIZE = 1024
SCALE = 2  # draw at 2048 then downscale for smooth edges
W = SIZE * SCALE

# --- palette (warm cafe, flat indie-game colours) ---------------------------
CREAM_TOP = (255, 232, 200)
CREAM_BOT = (255, 214, 163)
GLOW = (255, 244, 214)
FRAME = (122, 74, 38)
FRAME_SOFT = (188, 122, 62)
TEAL = (46, 158, 151)
TEAL_DARK = (28, 104, 100)
TEAL_LIGHT = (110, 205, 198)
BELLY = (255, 246, 226)
INK = (43, 32, 26)
EYE = (32, 26, 24)
BLUSH = (255, 138, 138)
CUP = (255, 251, 242)
CUP_BAND = (214, 106, 62)
COFFEE = (111, 66, 38)
LATTE = (232, 197, 150)
SAUCER = (240, 214, 178)
BEAN = (122, 74, 38)
HEART = (232, 84, 96)
GOLD = (245, 178, 66)
SHADOW = (214, 158, 102)


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def rr(d, box, radius, **kw):
    d.rounded_rectangle(box, radius=radius, **kw)


def heart(d, cx, cy, s, fill):
    """A heart centred at (cx, cy), roughly s wide, s tall."""
    top = cy - s * 0.28
    pts = []
    for i in range(65):
        t = i / 64.0 * 2 * math.pi
        x = 16 * math.sin(t) ** 3
        y = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
        pts.append((cx + x / 16.0 * s * 0.62, top + s * 0.52 + y / 16.0 * s * 0.62))
    d.polygon(pts, fill=fill)


def steam(d, x, y0, y1, colour, width):
    """A wavy steam ribbon rising from y0 up to y1."""
    pts = []
    steps = 48
    for i in range(steps + 1):
        t = i / steps
        y = y0 + (y1 - y0) * t
        xoff = math.sin(t * math.pi * 2.2) * 14 * SCALE
        pts.append((x + xoff, y))
    d.line(pts, fill=colour, width=width, joint="curve")


def bean(d, cx, cy, s, angle_deg):
    """A coffee bean: brown ellipse with a pale centre crease."""
    tmp = Image.new("RGBA", (int(s * 2.4), int(s * 2.4)), (0, 0, 0, 0))
    td = ImageDraw.Draw(tmp)
    td.ellipse([s * 0.2, s * 0.2, s * 2.2, s * 2.2], fill=BEAN + (255,))
    td.arc([s * 0.55, s * 0.2, s * 1.85, s * 2.2], 80, 280, fill=LATTE + (255,), width=max(2, int(s * 0.14)))
    tmp = tmp.rotate(angle_deg, resample=Image.BICUBIC, center=(s * 1.2, s * 1.2))
    img.paste(tmp, (int(cx - s * 1.2), int(cy - s * 1.2)), tmp)


def draw():
    global img
    img = Image.new("RGB", (W, W), CREAM_TOP)
    d = ImageDraw.Draw(img, "RGBA")

    # Warm vertical gradient background.
    for y in range(W):
        d.line([(0, y), (W, y)], fill=lerp(CREAM_TOP, CREAM_BOT, y / W))

    # Soft sun glow behind the robot.
    for r in range(560, 0, -8):
        alpha = int(26 * (1 - r / 560.0) ** 2) + 4
        d.ellipse([W // 2 - r, W // 2 - 40 * SCALE - r, W // 2 + r, W // 2 - 40 * SCALE + r],
                  fill=GLOW + (alpha,))

    # Faint polka dots and sparkles in the sky.
    dots = [(150, 210, 16), (880, 180, 13), (930, 420, 10), (90, 470, 11),
            (820, 120, 9), (210, 110, 10), (960, 700, 12), (60, 760, 10)]
    for x, y, r in dots:
        d.ellipse([(x - r) * SCALE, (y - r) * SCALE, (x + r) * SCALE, (y + r) * SCALE],
                  fill=(255, 255, 255, 70))
    for x, y, s in [(330, 150, 14), (700, 240, 11), (950, 560, 12), (80, 300, 10)]:
        d.polygon([(x * SCALE, (y - s) * SCALE), ((x + s * 0.28) * SCALE, (y - s * 0.28) * SCALE),
                   ((x + s) * SCALE, y * SCALE), ((x + s * 0.28) * SCALE, (y + s * 0.28) * SCALE),
                   (x * SCALE, (y + s) * SCALE), ((x - s * 0.28) * SCALE, (y + s * 0.28) * SCALE),
                   ((x - s) * SCALE, y * SCALE), ((x - s * 0.28) * SCALE, (y - s * 0.28) * SCALE)],
                  fill=(255, 255, 255, 110))

    # Rounded game-icon frame.
    d.rounded_rectangle([14 * SCALE, 14 * SCALE, W - 14 * SCALE, W - 14 * SCALE],
                        radius=64 * SCALE, outline=FRAME, width=10 * SCALE)
    d.rounded_rectangle([30 * SCALE, 30 * SCALE, W - 30 * SCALE, W - 30 * SCALE],
                        radius=52 * SCALE, outline=FRAME_SOFT, width=3 * SCALE)

    # Title.
    try:
        title_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 74 * SCALE)
        sub_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 30 * SCALE)
    except OSError:
        title_font = ImageFont.load_default()
        sub_font = ImageFont.load_default()
    title = "COFFEE BUDDY"
    tb = d.textbbox((0, 0), title, font=title_font)
    tw = tb[2] - tb[0]
    d.text(((W - tw) / 2 + 3 * SCALE, 62 * SCALE + 3 * SCALE), title, font=title_font,
           fill=(255, 255, 255, 160))
    d.text(((W - tw) / 2, 62 * SCALE), title, font=title_font, fill=FRAME)
    bean(d, (W - tw) / 2 - 58 * SCALE, 100 * SCALE, 26 * SCALE, -25)
    bean(d, (W + tw) / 2 + 58 * SCALE, 100 * SCALE, 26 * SCALE, 25)
    sub = "tiny robot  •  big feelings"
    sb = d.textbbox((0, 0), sub, font=sub_font)
    d.text(((W - (sb[2] - sb[0])) / 2, 150 * SCALE), sub, font=sub_font, fill=(146, 94, 52))

    # Ground shadow.
    d.ellipse([300 * SCALE, 872 * SCALE, 724 * SCALE, 922 * SCALE], fill=SHADOW + (150,))

    cx = W // 2

    # --- antenna with a heart tip (kept clear of the subtitle above) -------
    d.line([(cx, 268 * SCALE), (cx, 240 * SCALE)], fill=TEAL_DARK, width=12 * SCALE)
    d.ellipse([cx - 13 * SCALE, 252 * SCALE, cx + 13 * SCALE, 278 * SCALE], fill=GOLD)
    d.ellipse([cx - 13 * SCALE, 252 * SCALE, cx + 13 * SCALE, 278 * SCALE], outline=TEAL_DARK, width=4 * SCALE)
    heart(d, cx, 215 * SCALE, 62 * SCALE, HEART)
    d.ellipse([cx - 34 * SCALE, 201 * SCALE, cx - 8 * SCALE, 223 * SCALE], fill=(255, 255, 255, 90))

    # --- ears ---------------------------------------------------------------
    for ex in (cx - 218 * SCALE, cx + 218 * SCALE):
        d.ellipse([ex - 30 * SCALE, 420 * SCALE, ex + 30 * SCALE, 480 * SCALE], fill=GOLD)
        d.ellipse([ex - 30 * SCALE, 420 * SCALE, ex + 30 * SCALE, 480 * SCALE],
                  outline=TEAL_DARK, width=6 * SCALE)
        d.ellipse([ex - 12 * SCALE, 438 * SCALE, ex + 12 * SCALE, 462 * SCALE], fill=TEAL_DARK)

    # --- head ---------------------------------------------------------------
    hx0, hy0, hx1, hy1 = cx - 205 * SCALE, 268 * SCALE, cx + 205 * SCALE, 560 * SCALE
    rr(d, [hx0, hy0, hx1, hy1], 92 * SCALE, fill=TEAL, outline=TEAL_DARK, width=8 * SCALE)
    rr(d, [hx0 + 14 * SCALE, hy0 + 14 * SCALE, hx1 - 14 * SCALE, hy0 + 74 * SCALE],
       60 * SCALE, fill=TEAL_LIGHT)

    # Face screen.
    fx0, fy0, fx1, fy1 = cx - 168 * SCALE, 330 * SCALE, cx + 168 * SCALE, 540 * SCALE
    rr(d, [fx0, fy0, fx1, fy1], 58 * SCALE, fill=BELLY, outline=TEAL_DARK, width=6 * SCALE)

    # Happy eyebrows.
    d.arc([cx - 132 * SCALE, 348 * SCALE, cx - 28 * SCALE, 416 * SCALE], 200, 340,
          fill=INK, width=9 * SCALE)
    d.arc([cx + 28 * SCALE, 348 * SCALE, cx + 132 * SCALE, 416 * SCALE], 200, 340,
          fill=INK, width=9 * SCALE)

    # Big sparkling eyes.
    for ex in (cx - 82 * SCALE, cx + 82 * SCALE):
        d.ellipse([ex - 42 * SCALE, 392 * SCALE, ex + 42 * SCALE, 476 * SCALE], fill=EYE)
        d.ellipse([ex - 42 * SCALE, 392 * SCALE, ex + 42 * SCALE, 476 * SCALE],
                  outline=(255, 255, 255), width=3 * SCALE)
        d.ellipse([ex - 26 * SCALE, 402 * SCALE, ex + 6 * SCALE, 434 * SCALE],
                  fill=(255, 255, 255))
        d.ellipse([ex + 16 * SCALE, 442 * SCALE, ex + 32 * SCALE, 458 * SCALE],
                  fill=(255, 255, 255, 220))

    # Blush cheeks.
    for bx in (cx - 138 * SCALE, cx + 138 * SCALE):
        d.ellipse([bx - 26 * SCALE, 478 * SCALE, bx + 26 * SCALE, 500 * SCALE],
                  fill=BLUSH + (200,))

    # Open happy smile.
    d.pieslice([cx - 52 * SCALE, 470 * SCALE, cx + 52 * SCALE, 556 * SCALE], 0, 180,
               fill=(122, 52, 44))
    d.ellipse([cx - 26 * SCALE, 500 * SCALE, cx + 26 * SCALE, 530 * SCALE], fill=(232, 110, 110))
    d.arc([cx - 52 * SCALE, 470 * SCALE, cx + 52 * SCALE, 556 * SCALE], 0, 180,
          fill=INK, width=7 * SCALE)

    # --- body ---------------------------------------------------------------
    bx0, by0, bx1, by1 = cx - 168 * SCALE, 556 * SCALE, cx + 168 * SCALE, 800 * SCALE
    rr(d, [bx0, by0, bx1, by1], 72 * SCALE, fill=TEAL, outline=TEAL_DARK, width=8 * SCALE)
    rr(d, [bx0 + 26 * SCALE, by0 + 30 * SCALE, bx1 - 26 * SCALE, by1 - 26 * SCALE],
       48 * SCALE, fill=BELLY, outline=TEAL_DARK, width=5 * SCALE)

    # Belly buttons: a tiny bean and two lights.
    bean(d, cx, 640 * SCALE, 34 * SCALE, 15)
    d.ellipse([cx - 62 * SCALE, 700 * SCALE, cx - 34 * SCALE, 728 * SCALE], fill=GOLD)
    d.ellipse([cx + 34 * SCALE, 700 * SCALE, cx + 62 * SCALE, 728 * SCALE], fill=HEART)

    # --- feet ---------------------------------------------------------------
    for fx in (cx - 108 * SCALE, cx + 108 * SCALE):
        rr(d, [fx - 56 * SCALE, 792 * SCALE, fx + 56 * SCALE, 852 * SCALE], 26 * SCALE,
           fill=TEAL_DARK)
        rr(d, [fx - 56 * SCALE, 792 * SCALE, fx + 56 * SCALE, 830 * SCALE], 26 * SCALE,
           fill=TEAL)

    # --- arms reaching to the cup -------------------------------------------
    # Left arm (viewer left): from shoulder down to the cup.
    d.line([(cx - 168 * SCALE, 620 * SCALE), (cx - 128 * SCALE, 700 * SCALE)],
           fill=TEAL_DARK, width=34 * SCALE)
    d.line([(cx - 168 * SCALE, 620 * SCALE), (cx - 128 * SCALE, 700 * SCALE)],
           fill=TEAL, width=24 * SCALE)
    # Right arm.
    d.line([(cx + 168 * SCALE, 620 * SCALE), (cx + 128 * SCALE, 700 * SCALE)],
           fill=TEAL_DARK, width=34 * SCALE)
    d.line([(cx + 168 * SCALE, 620 * SCALE), (cx + 128 * SCALE, 700 * SCALE)],
           fill=TEAL, width=24 * SCALE)

    # --- coffee cup, held front and centre ----------------------------------
    cup_cx = cx
    cup_top = 636 * SCALE
    cup_bot = 812 * SCALE
    # Steam ribbons + floating hearts (kept below the chin so the face stays clean).
    steam(d, cup_cx - 62 * SCALE, cup_top - 6 * SCALE, cup_top - 80 * SCALE,
          (255, 255, 255, 190), 10 * SCALE)
    steam(d, cup_cx + 8 * SCALE, cup_top - 6 * SCALE, cup_top - 72 * SCALE,
          (255, 255, 255, 190), 10 * SCALE)
    steam(d, cup_cx + 72 * SCALE, cup_top - 6 * SCALE, cup_top - 88 * SCALE,
          (255, 255, 255, 170), 9 * SCALE)
    heart(d, cup_cx - 160 * SCALE, cup_top - 42 * SCALE, 26 * SCALE, HEART)
    heart(d, cup_cx + 162 * SCALE, cup_top - 54 * SCALE, 22 * SCALE, HEART)

    # Saucer.
    d.ellipse([cup_cx - 158 * SCALE, 800 * SCALE, cup_cx + 158 * SCALE, 852 * SCALE],
              fill=SAUCER, outline=FRAME, width=5 * SCALE)
    d.ellipse([cup_cx - 128 * SCALE, 806 * SCALE, cup_cx + 128 * SCALE, 840 * SCALE],
              outline=(188, 122, 62), width=3 * SCALE)

    # Cup body (slightly tapered).
    cup_pts = [(cup_cx - 118 * SCALE, cup_top), (cup_cx + 118 * SCALE, cup_top),
               (cup_cx + 96 * SCALE, cup_bot), (cup_cx - 96 * SCALE, cup_bot)]
    d.polygon(cup_pts, fill=CUP)
    d.line([(cup_cx - 118 * SCALE, cup_top), (cup_cx - 96 * SCALE, cup_bot)],
           fill=TEAL_DARK, width=7 * SCALE)
    d.line([(cup_cx + 118 * SCALE, cup_top), (cup_cx + 96 * SCALE, cup_bot)],
           fill=TEAL_DARK, width=7 * SCALE)
    d.line([(cup_cx - 118 * SCALE, cup_top), (cup_cx + 118 * SCALE, cup_top)],
           fill=TEAL_DARK, width=7 * SCALE)
    d.arc([cup_cx - 118 * SCALE, cup_bot - 26 * SCALE, cup_cx + 118 * SCALE, cup_bot + 26 * SCALE],
          0, 180, fill=TEAL_DARK, width=7 * SCALE)

    # Terracotta band with a heart.
    d.polygon([(cup_cx - 112 * SCALE, 716 * SCALE), (cup_cx + 112 * SCALE, 716 * SCALE),
               (cup_cx + 104 * SCALE, 772 * SCALE), (cup_cx - 104 * SCALE, 772 * SCALE)],
              fill=CUP_BAND)
    heart(d, cup_cx, 744 * SCALE, 40 * SCALE, (255, 251, 242))

    # Cup handle (right side).
    d.arc([cup_cx + 96 * SCALE, 668 * SCALE, cup_cx + 178 * SCALE, 776 * SCALE],
          -90, 90, fill=CUP, width=22 * SCALE)
    d.arc([cup_cx + 96 * SCALE, 668 * SCALE, cup_cx + 178 * SCALE, 776 * SCALE],
          -90, 90, fill=TEAL_DARK, width=4 * SCALE)

    # Coffee surface with a latte heart.
    d.ellipse([cup_cx - 118 * SCALE, cup_top - 16 * SCALE, cup_cx + 118 * SCALE, cup_top + 16 * SCALE],
              fill=COFFEE, outline=TEAL_DARK, width=5 * SCALE)
    d.ellipse([cup_cx - 92 * SCALE, cup_top - 10 * SCALE, cup_cx + 92 * SCALE, cup_top + 10 * SCALE],
              fill=(146, 94, 52))
    heart(d, cup_cx, cup_top + 1 * SCALE, 44 * SCALE, LATTE)

    # Hands gripping the cup.
    for hx in (cup_cx - 116 * SCALE, cup_cx + 116 * SCALE):
        d.ellipse([hx - 26 * SCALE, 700 * SCALE, hx + 26 * SCALE, 752 * SCALE], fill=TEAL)
        d.ellipse([hx - 26 * SCALE, 700 * SCALE, hx + 26 * SCALE, 752 * SCALE],
                  outline=TEAL_DARK, width=5 * SCALE)
        d.ellipse([hx - 12 * SCALE, 712 * SCALE, hx + 12 * SCALE, 736 * SCALE], fill=GOLD)

    # Scattered beans and hearts at the bottom.
    bean(d, 150 * SCALE, 930 * SCALE, 30 * SCALE, -30)
    bean(d, 880 * SCALE, 936 * SCALE, 28 * SCALE, 20)
    bean(d, 250 * SCALE, 962 * SCALE, 22 * SCALE, 40)
    bean(d, 780 * SCALE, 966 * SCALE, 22 * SCALE, -45)
    heart(d, 120 * SCALE, 890 * SCALE, 26 * SCALE, HEART)
    heart(d, 910 * SCALE, 880 * SCALE, 24 * SCALE, HEART)

    # Bottom caption.
    cap = "BREWED WITH LOVE"
    try:
        cap_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 26 * SCALE)
    except OSError:
        cap_font = sub_font
    cb = d.textbbox((0, 0), cap, font=cap_font)
    d.text(((W - (cb[2] - cb[0])) / 2, 946 * SCALE), cap, font=cap_font, fill=(146, 94, 52))

    img = img.resize((SIZE, SIZE), Image.LANCZOS)
    return img


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    image = draw()
    path = os.path.join(out_dir, "entry.png")
    image.save(path, format="PNG")
    print("wrote", path)


if __name__ == "__main__":
    main()
