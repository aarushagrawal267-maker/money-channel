"""The surfaces and props of this film: THE FIELD UNDER THE LIGHTS (an empty American-football field at night seen
from straight above: striped grass under floodlights, white field paint, an oxblood end zone, a rubber running track
round the field, and a few props laid on the grass: paper bet slips, clay chips, a coin). scene.py draws the story's
type, the broadcast-yellow graphics, the props' motion and the light; this file makes the textures (tiled with
drawImageRect, never an image shader), the field's painted markings as one big image, the props as images and soft
shadows. Generic field markings only: no league, team or sportsbook marks.

World geometry (world px; x right, y down): 1 yard = YD px. The field's long axis runs down the screen: the top goal
line is y = 0, the bottom goal line y = 100 * YD; the end zones are 10 yards deep; the sidelines are x = +-FIELD_W/2.

Writes (once; --force redoes it) into assets/prep/:
  turf.png     grass seen from above at night: mottled greens, fine blades, a few dark specks (RGB, seamless both
               ways, 1024 px = TURF_TILE world px).
  paint.png    the field-paint mask: dense white paint with small gaps where blades poke through and faint spray
               streaks (RGBA alpha, seamless, 512 px = PAINT_TILE world px), used with kDstIn over painted type.
  marks.png    every painted marking of the field and its surround in one image (RGBA; MARKS_RECT world px at
               MARKS_PX world px per texel): sidelines, end lines and the 6-ft border, yard lines every 5 yards,
               hash marks every yard, yard numbers every 10 yards (read from the sidelines) with direction arrows,
               the two-point marks, two oxblood end zones (left blank for the story's type), and the rubber track
               round it all with its lane lines (opaque).
  chip.png     a clay chip from above, deep blue with six white edge inserts and a cream inlay ring (RGBA, 512 px; the
               scene writes $10 on it).
  coin.png     a plain silver coin from above: milled rim, an embossed star (RGBA, 512 px).
  slip.png     a thermal-paper bet slip from above, blank (the scene types on it): torn top and bottom edges, a soft
               curl shading (RGBA, 640 x 900).
  shadow.png   a soft round contact shadow (RGBA, 128 px).
  rshadow.png  a soft rounded-rect shadow (RGBA, 256 x 128).

    python3 films/182_sports_betting_10_percent/make_board.py [--force] [name ...]
"""
import math
import pathlib
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

YD = 110.0                         # world px per yard
FIELD_W = 160 / 3 * YD             # 53 1/3 yards = 5866.7 px
HALF_W = FIELD_W / 2
EZ = 10 * YD                       # end zone depth
BORDER = 2 * YD                    # the 6-ft white border round the field
TRACK0 = HALF_W + 9 * YD           # the running track's inner edge (sides); ends: EZ + 9 yd past the end lines
TRACK_W = 11 * YD                  # eight lanes
TURF_TILE = 1650.0                 # world px covered by one turf.png (15 yards)
PAINT_TILE = 1100.0                # world px covered by one paint.png
MARKS_PX = 2.5                     # world px per texel of marks.png
MARKS_RECT = (-(TRACK0 + TRACK_W + 4 * YD), -(EZ + 9 * YD + TRACK_W + 4 * YD),
              TRACK0 + TRACK_W + 4 * YD, 100 * YD + EZ + 9 * YD + TRACK_W + 4 * YD)

GRASS = np.array((64, 126, 60), np.float32)
PAINT = (240, 242, 234)
OXBLOOD = (118, 28, 36)
TRACK = (128, 52, 40)
CHIP = (30, 62, 150)


def pnoise(h, w, sy, sx, seed):
    """Periodic (tileable) noise, unit std: sy / sx = cut-off in cycles across the tile."""
    rng = np.random.default_rng(seed)
    n = rng.standard_normal((h, w))
    fy = np.fft.fftfreq(h)[:, None] * h / sy
    fx = np.fft.fftfreq(w)[None, :] * w / sx
    out = np.real(np.fft.ifft2(np.fft.fft2(n) * np.exp(-(fx ** 2 + fy ** 2))))
    return ((out - out.mean()) / (out.std() + 1e-9)).astype(np.float32)


def _save(img, name, mode):
    PREP.mkdir(parents=True, exist_ok=True)
    out = PREP / name
    tmp = out.with_suffix(".tmp.png")
    Image.fromarray(img, mode).save(tmp)
    tmp.replace(out)                                   # atomic: render workers may call make() at once
    return out


# ------------------------------------------------------------------ surfaces
def turf(n=1024):
    """Grass from straight above: two scales of mottling, fine blade grain (a little longer along y, the mowing
    direction), lighter blade tips and a few dark specks of soil."""
    rng = np.random.default_rng(182)
    mott = pnoise(n, n, 6.0, 6.0, 1)
    mid = pnoise(n, n, 22.0, 22.0, 2)
    blade = pnoise(n, n, 420.0, 160.0, 3)               # fine, slightly stretched along y
    tips = pnoise(n, n, 300.0, 300.0, 4)
    img = GRASS[None, None, :] * (1 + 0.055 * mott[..., None] + 0.05 * mid[..., None] + 0.09 * blade[..., None])
    img += np.clip(tips - 1.3, 0, 3)[..., None] * np.array((18, 22, 10), np.float32)       # sunlit blade tips
    img -= np.clip(-tips - 1.6, 0, 3)[..., None] * np.array((20, 26, 16), np.float32)      # gaps between blades
    hue = pnoise(n, n, 4.0, 4.0, 5)                      # a little yellow-green / blue-green drift
    img += hue[..., None] * np.array((4, 2, -3), np.float32)
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), "RGB")
    d = ImageDraw.Draw(im, "RGBA")
    for _ in range(900):                                  # specks of soil
        x, y = rng.uniform(0, n), rng.uniform(0, n)
        r = rng.uniform(0.6, 1.6)
        for ox in (-n, 0, n):
            for oy in (-n, 0, n):
                d.ellipse([x - r + ox, y - r + oy, x + r + ox, y + r + oy], fill=(34, 40, 22, int(rng.uniform(60, 140))))
    return _save(np.asarray(im), "turf.png", "RGB")


def paint(n=512):
    """Paint coverage: 1 = paint. Holes where blades poke through, a few bare streaks along the spray direction."""
    rng = np.random.default_rng(7)
    a = np.ones((n, n), np.float32)
    holes = pnoise(n, n, 140.0, 140.0, 11)
    a -= np.clip(holes - 1.0, 0, 2) * 0.55
    streak = pnoise(n, n, 3.0, 90.0, 12)                  # spray streaks across x
    a *= 0.93 + 0.07 * np.tanh(streak)
    blades = rng.random((n, n)) < 0.012                   # single blades on top of the paint
    a[blades] *= 0.35
    a = np.asarray(Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.5)))
    img = np.zeros((n, n, 4), np.uint8)
    img[..., :3] = 255
    img[..., 3] = a
    return _save(img, "paint.png", "RGBA")


def _font(size):
    return ImageFont.truetype(str(HERE / "fonts" / "yard.ttf"), int(size))


def marks():
    """All the field's paint, once, as one image. Coordinates: world -> texel = (x - X0) / MARKS_PX."""
    X0, Y0, X1, Y1 = MARKS_RECT
    W, H = int((X1 - X0) / MARKS_PX), int((Y1 - Y0) / MARKS_PX)
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)

    def P(x, y):
        return ((x - X0) / MARKS_PX, (y - Y0) / MARKS_PX)

    def rect(x0, y0, x1, y1, fill):
        a, b = P(x0, y0)
        c, e = P(x1, y1)
        d.rectangle([a, b, c, e], fill=fill)

    w4 = 4 / 36 * YD                                      # a 4-inch line
    # the running track (opaque) with lane lines, round the field
    tr0x, tr0y = TRACK0, EZ + 9 * YD
    for (ox, oy) in ((0, 0),):
        rect(-(tr0x + TRACK_W), -(tr0y + TRACK_W), tr0x + TRACK_W, 100 * YD + tr0y + TRACK_W, TRACK + (255,))
        rect(-tr0x, -tr0y, tr0x, 100 * YD + tr0y, (0, 0, 0, 0))
    for k in range(9):
        o = k * TRACK_W / 8
        for (x0, y0, x1, y1) in ((-(tr0x + o) - w4 / 2, -(tr0y + o), -(tr0x + o) + w4 / 2, 100 * YD + tr0y + o),
                                 ((tr0x + o) - w4 / 2, -(tr0y + o), (tr0x + o) + w4 / 2, 100 * YD + tr0y + o),
                                 (-(tr0x + o), -(tr0y + o) - w4 / 2, tr0x + o, -(tr0y + o) + w4 / 2),
                                 (-(tr0x + o), 100 * YD + tr0y + o - w4 / 2, tr0x + o, 100 * YD + tr0y + o + w4 / 2)):
            rect(x0, y0, x1, y1, PAINT + (200,))
    # end zones (oxblood fill, left blank for the story)
    rect(-HALF_W, -EZ, HALF_W, 0, OXBLOOD + (235,))
    rect(-HALF_W, 100 * YD, HALF_W, 100 * YD + EZ, OXBLOOD + (235,))
    # the 6-ft border round the field (solid white), sidelines and end lines
    rect(-HALF_W - BORDER, -EZ - BORDER, HALF_W + BORDER, -EZ, PAINT + (255,))
    rect(-HALF_W - BORDER, 100 * YD + EZ, HALF_W + BORDER, 100 * YD + EZ + BORDER, PAINT + (255,))
    rect(-HALF_W - BORDER, -EZ, -HALF_W, 100 * YD + EZ, PAINT + (255,))
    rect(HALF_W, -EZ, HALF_W + BORDER, 100 * YD + EZ, PAINT + (255,))
    # yard lines every 5 yards; the goal lines are 8 inches wide
    for yd in range(0, 101, 5):
        w = 2 * w4 if yd in (0, 100) else w4
        rect(-HALF_W, yd * YD - w / 2, HALF_W, yd * YD + w / 2, PAINT + (255,))
    # hash marks every yard: along both sidelines and the two inbound rows (70 ft 9 in from each sideline)
    inb = HALF_W - (70.75 / 3) * YD
    for yd in range(1, 100):
        if yd % 5 == 0:
            continue
        y = yd * YD
        for xc, ln in ((-HALF_W + 0.66 * YD / 2 + 4 / 36 * YD, 0.66 * YD), (HALF_W - 0.66 * YD / 2 - 4 / 36 * YD, 0.66 * YD),
                       (-inb, 0.66 * YD), (inb, 0.66 * YD)):
            rect(xc - ln / 2, y - w4 / 2, xc + ln / 2, y + w4 / 2, PAINT + (255,))
    # two-point marks (2 yards out, a 1-yard line)
    for y in (2 * YD, 98 * YD):
        rect(-YD / 2, y - w4 / 2, YD / 2, y + w4 / 2, PAINT + (255,))
    # yard numbers every 10 yards, read from the sidelines (rotated), 6 ft tall, with arrows to the nearer goal
    nh = 2 * YD
    font = _font(nh / MARKS_PX * 1.32)
    for yd in range(10, 100, 10):
        num = str(min(yd, 100 - yd))
        for side in (-1, 1):
            xc = side * (HALF_W - 11 * YD)
            y = yd * YD
            tw, th = d.textbbox((0, 0), num, font=font)[2:]
            tile = Image.new("RGBA", (int(tw * 1.6) + 40, int(th * 1.6) + 40), (0, 0, 0, 0))
            dt = ImageDraw.Draw(tile)
            bb = dt.textbbox((0, 0), num, font=font)
            gap = 0.33 * YD / MARKS_PX                                     # the yard line runs between the digits
            if len(num) == 2:
                d0 = dt.textbbox((0, 0), num[0], font=font)
                d1 = dt.textbbox((0, 0), num[1], font=font)
                w0, w1 = d0[2] - d0[0], d1[2] - d1[0]
                total = w0 + w1 + 2 * gap
                cx_, cy_ = tile.width / 2, tile.height / 2
                dt.text((cx_ - total / 2 - d0[0], cy_ - (bb[3] + bb[1]) / 2), num[0], font=font, fill=PAINT + (255,))
                dt.text((cx_ + total / 2 - w1 - d1[0], cy_ - (bb[3] + bb[1]) / 2), num[1], font=font,
                        fill=PAINT + (255,))
            else:
                dt.text((tile.width / 2 - (bb[2] + bb[0]) / 2, tile.height / 2 - (bb[3] + bb[1]) / 2), num, font=font,
                        fill=PAINT + (255,))
            tile = tile.rotate(90 * side, expand=True, resample=Image.BICUBIC)
            px, py = P(xc, y)
            im.alpha_composite(tile, (int(px - tile.width / 2), int(py - tile.height / 2)))
            if yd != 50:                                                  # direction arrow toward the nearer goal
                toward = -1 if yd < 50 else 1
                ax, ay = xc - side * 0.62 * YD, y + toward * 2.05 * YD
                s = 0.36 * YD
                d.polygon([P(ax, ay + toward * s * 1.3), P(ax - s * 0.8, ay - toward * s * 0.2),
                           P(ax + s * 0.8, ay - toward * s * 0.2)], fill=PAINT + (255,))
    # the paint texture: gaps where the grass pokes through (opaque track excluded: its mask is solid)
    arr = np.asarray(im).copy()
    rng = np.random.default_rng(33)
    hh, ww = arr.shape[:2]
    holes = pnoise(512, 512, 120.0, 120.0, 34)
    reps = (hh // 512 + 1, ww // 512 + 1)
    hm = np.tile(holes, reps)[:hh, :ww]
    k = np.clip(1 - np.clip(hm - 1.05, 0, 2) * 0.6, 0.25, 1)
    blades = rng.random((hh, ww)) < 0.01
    k[blades] *= 0.45
    is_track = (np.abs(arr[..., 0].astype(int) - TRACK[0]) < 3) & (arr[..., 3] == 255)
    k[is_track] = 1.0
    arr[..., 3] = (arr[..., 3].astype(np.float32) * k).astype(np.uint8)
    return _save(arr, "marks.png", "RGBA")


# ------------------------------------------------------------------ props
def chip(n=512):
    """A clay chip seen from above: blue body, six white edge inserts, a cream inlay ring, a little clay grain."""
    rng = np.random.default_rng(5)
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    cx = cy = n / 2 - 0.5
    r = np.hypot(xx - cx, yy - cy) / (n / 2)
    ang = np.arctan2(yy - cy, xx - cx)
    body = np.array(CHIP, np.float32)
    img = np.zeros((n, n, 4), np.float32)
    img[..., :3] = body
    grain = pnoise(n, n, 120.0, 120.0, 6)
    img[..., :3] *= (1 + 0.04 * grain[..., None])
    ins = (np.cos(6 * ang) > 0.55) & (r > 0.74) & (r < 0.985)             # six edge inserts
    img[ins, :3] = (236, 232, 222)
    ring = (r > 0.60) & (r < 0.66)
    img[ring, :3] = (226, 214, 180)
    inlay = r < 0.58
    img[inlay, :3] = (238, 232, 214)
    img[..., :3] *= (1 - 0.18 * np.clip((r - 0.9) / 0.1, 0, 1))[..., None]  # the rounded edge
    img[..., :3] *= (1 + 0.06 * np.clip(1 - np.hypot(xx - cx + n * 0.15, yy - cy + n * 0.15) / (n * 0.6), 0, 1))[..., None]
    img[..., 3] = np.clip((1 - r) * n * 0.5, 0, 1) * 255
    del rng
    return _save(np.clip(img, 0, 255).astype(np.uint8), "chip.png", "RGBA")


def coin(n=512):
    """A plain silver coin from above: milled rim, a raised flat, an embossed five-point star."""
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    cx = cy = n / 2 - 0.5
    r = np.hypot(xx - cx, yy - cy) / (n / 2)
    ang = np.arctan2(yy - cy, xx - cx)
    base = np.array((196, 198, 204), np.float32)
    shade = 1 + 0.22 * np.clip(((xx - cx) * -0.6 + (yy - cy) * -0.8) / (n / 2), -1, 1)
    img = np.zeros((n, n, 4), np.float32)
    img[..., :3] = base * shade[..., None]
    mill = (r > 0.92) & (np.sin(ang * 120) > 0)
    img[mill, :3] *= 0.82
    rim = (r > 0.84) & (r < 0.9)
    img[rim, :3] *= 1.12
    im = Image.fromarray(np.clip(img[..., :3], 0, 255).astype(np.uint8), "RGB")
    d = ImageDraw.Draw(im, "RGBA")
    pts = []
    for k in range(10):
        a = -math.pi / 2 + k * math.pi / 5
        rr = n * (0.30 if k % 2 == 0 else 0.13)
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d.polygon([(x + 5, y + 6) for x, y in pts], fill=(90, 92, 100, 120))
    d.polygon(pts, fill=(226, 228, 234, 255))
    out = np.zeros((n, n, 4), np.uint8)
    out[..., :3] = np.asarray(im)
    out[..., 3] = (np.clip((1 - r) * n * 0.5, 0, 1) * 255).astype(np.uint8)
    return _save(out, "coin.png", "RGBA")


def slip(w=640, h=900):
    """A blank thermal-paper bet slip: warm white, torn edges top and bottom, a soft curl shade down the middle."""
    rng = np.random.default_rng(9)
    m = Image.new("L", (w, h), 0)
    dm = ImageDraw.Draw(m)
    top = [(0, 24)] + [(x, 14 + 10 * rng.random()) for x in range(0, w + 1, 16)] + [(w, 24)]
    bot = [(w, h - 24)] + [(x, h - 14 - 10 * rng.random()) for x in range(w, -1, -16)] + [(0, h - 24)]
    dm.polygon(top + bot, fill=255)
    m = m.filter(ImageFilter.GaussianBlur(0.8))
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    curl = 1 - 0.07 * np.cos((xx / w) * 2 * math.pi) * 0.5 - 0.04 * (yy / h)
    fib = pnoise(h, w, 80.0, 80.0, 10)
    rgb = np.array((246, 243, 234), np.float32)[None, None, :] * (curl[..., None] + 0.012 * fib[..., None])
    img = np.zeros((h, w, 4), np.uint8)
    img[..., :3] = np.clip(rgb, 0, 255).astype(np.uint8)
    img[..., 3] = np.asarray(m)
    return _save(img, "slip.png", "RGBA")


def shadow(n=128):
    y, x = np.mgrid[0:n, 0:n]
    r = np.hypot(x - n / 2 + 0.5, y - n / 2 + 0.5) / (n / 2)
    a = np.clip(1 - r, 0, 1) ** 2.2
    img = np.zeros((n, n, 4), np.uint8)
    img[..., 3] = (a * 255).astype(np.uint8)
    return _save(img, "shadow.png", "RGBA")


def rshadow(w=256, h=128):
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).rounded_rectangle([w * 0.18, h * 0.22, w * 0.82, h * 0.78], radius=h * 0.12, fill=255)
    m = m.filter(ImageFilter.GaussianBlur(h * 0.12))
    img = np.zeros((h, w, 4), np.uint8)
    img[..., 3] = np.asarray(m)
    return _save(img, "rshadow.png", "RGBA")


MAKERS = dict(turf=turf, paint=paint, marks=marks, chip=chip, coin=coin, slip=slip, shadow=shadow, rshadow=rshadow)


def make(force=False, names=None):
    for name, fn in MAKERS.items():
        if names and name not in names:
            continue
        if force or not (PREP / f"{name}.png").exists():
            fn()


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    make("--force" in sys.argv, args or None)
    print("textures in", PREP)
