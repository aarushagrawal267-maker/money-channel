"""The textures and props of this film: THE FLAT-TOP AFTER CLOSE (a burger joint's long black-steel griddle seen
from above after closing, scraped clean, under amber heat lamps). scene.py draws every ticket, rail, word and
patty row; this file makes the surfaces (tiled with drawImageRect, never an image shader), the props drawn once as
images, and soft shadows.

Writes (once; --force redoes it) into assets/prep/:
  steel.png    seasoned black griddle steel: brushed horizontal grain, a slow seasoning mottle (bronze / blue heat
               tint), scraper arcs and scratches, carbon specks (RGB, seamless both ways, 1024 px = STEEL_TILE).
  check.png    guest-check paper for the order tickets: pale green-white with fibres (RGB, seamless, 512 px).
  wax.png      the grease-pencil mask: alpha streaks and pin-holes, like wax crayon on brushed steel (RGBA,
               seamless, 512 px = WAX_TILE world px), used with kDstIn over type.
  bun_top.png, lettuce.png, cheese.png, patty_s.png, bun_mid.png, bun_bot.png
               the layers of a STYLISED double burger seen from the side (no logo, no box, no wrapper art), all
               1400 px wide (RGBA); scene.py stacks them (and lifts them apart on line 9).
  patty.png    a beef patty seen from above, seared on the flat-top (RGBA, 512 px).
  chicken.png  a breaded chicken patty seen from above (India's Maharaja Mac), golden crumb (RGBA, 512 px).
  spatula.png  a steel turner with a walnut handle, seen from above (RGBA).
  shadow.png   a soft round contact shadow (RGBA, 128 px).
  rshadow.png  a soft rounded-rect shadow (RGBA, 256 x 128).

    python3 films/179_big_mac_index_9_04/make_board.py [--force] [name ...]
"""
import math
import pathlib
import sys

import numpy as np
import skia
from PIL import Image, ImageDraw, ImageFilter

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

STEEL_TILE = 1700.0                # world px covered by one steel.png (1024 px)
PAPER_TILE = 900.0                 # world px covered by one check.png (512 px)
WAX_TILE = 700.0                   # world px covered by one wax.png (512 px)
BURGER_W = 1400                    # px width of every burger layer image

STEEL = np.array((40, 38, 36), np.float32)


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
def steel(n=1024):
    rng = np.random.default_rng(179)
    grain = 0.55 * pnoise(n, n, 260.0, 3.0, 1) + 0.35 * pnoise(n, n, 520.0, 6.0, 2)     # brushed, along x
    mott = 0.6 * pnoise(n, n, 2.5, 2.5, 3) + 0.4 * pnoise(n, n, 7.0, 7.0, 4)
    k = 1 + 0.11 * grain + 0.08 * mott + 0.03 * pnoise(n, n, 30, 30, 5)
    img = STEEL[None, None, :] * k[..., None]
    bronze = np.clip(pnoise(n, n, 3.0, 3.0, 6), 0, None)[..., None] * np.array((7.0, 3.5, -1.0), np.float32)
    blue = np.clip(pnoise(n, n, 2.0, 2.0, 7) - 0.6, 0, None)[..., None] * np.array((-1.5, 0.0, 5.0), np.float32)
    img = img + bronze + blue
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), "RGB")
    d = ImageDraw.Draw(im, "RGBA")

    def wline(pts, fill, width):
        for ox in (-n, 0, n):
            for oy in (-n, 0, n):
                d.line([(x + ox, y + oy) for x, y in pts], fill=fill, width=width)
    for _ in range(260):                                       # fine scratches, mostly along the grain
        x, y = rng.uniform(0, n, 2)
        a = rng.normal(0, 0.12)
        L = rng.uniform(20, 140)
        al = int(rng.uniform(14, 44))
        wline([(x, y), (x + math.cos(a) * L, y + math.sin(a) * L)], (170, 166, 158, al), int(rng.integers(1, 3)))
    for _ in range(26):                                        # scraper arcs
        cx, cy = rng.uniform(0, n, 2)
        r = rng.uniform(160, 420)
        a0 = rng.uniform(0, 2 * math.pi)
        span = rng.uniform(0.35, 0.8)
        pts = [(cx + r * math.cos(a0 + span * u / 30), cy + 0.45 * r * math.sin(a0 + span * u / 30)) for u in range(31)]
        wline(pts, (150, 144, 134, int(rng.uniform(12, 30))), int(rng.integers(2, 6)))
    for _ in range(1400):                                      # carbon specks
        x, y = rng.uniform(0, n, 2)
        s = rng.uniform(0.6, 2.0)
        d.ellipse([x - s, y - s, x + s, y + s], fill=(8, 7, 6, int(rng.uniform(60, 160))))
    for _ in range(90):                                        # a few bright grains of salt
        x, y = rng.uniform(0, n, 2)
        s = rng.uniform(0.5, 1.3)
        d.ellipse([x - s, y - s, x + s, y + s], fill=(200, 196, 188, int(rng.uniform(40, 110))))
    return _save(np.asarray(im), "steel.png", "RGB")


def paper(n, base, fib_rgb, seed, name, fib=1400, mott=0.03):
    rng = np.random.default_rng(seed)
    k = 1 + mott * pnoise(n, n, 4.0, 4.0, seed) + 0.012 * pnoise(n, n, 1.0, 1.0, seed + 1)
    img = np.array(base, np.float32)[None, None, :] * k[..., None]
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), "RGB")
    d = ImageDraw.Draw(im, "RGBA")
    for _ in range(fib):                                       # fibres, wrapped across the edges
        x, y = rng.uniform(0, n, 2)
        a = rng.uniform(0, np.pi)
        L = rng.uniform(4, 16)
        dx, dy = np.cos(a) * L, np.sin(a) * L
        al = int(rng.uniform(10, 30))
        for ox in (-n, 0, n):
            for oy in (-n, 0, n):
                d.line([x + ox, y + oy, x + dx + ox, y + dy + oy], fill=fib_rgb + (al,), width=1)
    return _save(np.asarray(im), name, "RGB")


def check(n=512):
    return paper(n, (236, 242, 228), (140, 150, 132), 31, "check.png", fib=900, mott=0.014)


def wax(n=512):
    """Alpha: wax crayon on brushed steel. Mostly solid, streaks along x where the wax skipped, pin-holes."""
    rng = np.random.default_rng(77)
    s = 0.6 * pnoise(n, n, 90.0, 4.0, 11) + 0.4 * pnoise(n, n, 200.0, 10.0, 12)
    a = np.clip(1.08 - 0.32 * np.clip(s - 0.35, 0, None) - 0.06 * pnoise(n, n, 20, 20, 13), 0.35, 1.0)
    holes = rng.random((n, n)) < 0.012
    a = np.where(holes, a * 0.35, a)
    img = np.zeros((n, n, 4), np.uint8)
    img[..., :3] = 255
    img[..., 3] = (a * 255).astype(np.uint8)
    return _save(img, "wax.png", "RGBA")


# ------------------------------------------------------------------ skia helpers (props drawn once)
def _surface(w, h):
    return skia.Surface(int(w), int(h))


def _col(rgb, a=255):
    return skia.Color(int(rgb[0]), int(rgb[1]), int(rgb[2]), int(a))


def _paint(rgb, a=255, stroke=None, blur=None):
    p = skia.Paint(AntiAlias=True, Color=_col(rgb, a))
    if stroke:
        p.setStyle(skia.Paint.kStroke_Style)
        p.setStrokeWidth(stroke)
    if blur:
        p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    return p


def _lin(x0, y0, x1, y1, cols, pos=None):
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(x0, y0), skia.Point(x1, y1)],
                                               [_col(c[:3], c[3] if len(c) == 4 else 255) for c in cols], pos))
    return p


def _rad(x, y, r, cols, pos=None):
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeRadial(skia.Point(x, y), r,
                                               [_col(c[:3], c[3] if len(c) == 4 else 255) for c in cols], pos))
    return p


def _snap(surf, name):
    img = surf.makeImageSnapshot()
    arr = np.asarray(img.convert(colorType=skia.ColorType.kRGBA_8888_ColorType,
                                 alphaType=skia.AlphaType.kUnpremul_AlphaType))
    return _save(np.ascontiguousarray(arr), name, "RGBA")


def _speckle(c, path, rng, n, rgb, amin, amax, rmin, rmax, bbox):
    c.save()
    c.clipPath(path, skia.ClipOp.kIntersect, True)
    x0, y0, x1, y1 = bbox
    for _ in range(n):
        x, y = rng.uniform(x0, x1), rng.uniform(y0, y1)
        r = rng.uniform(rmin, rmax)
        c.drawCircle(x, y, r, _paint(rgb, rng.uniform(amin, amax)))
    c.restore()


# ------------------------------------------------------------------ the burger layers (side view)
def bun_top():
    W, H = BURGER_W, 600
    s = _surface(W, H)
    c = s.getCanvas()
    rng = np.random.default_rng(5)
    p = skia.Path()
    p.moveTo(40, H - 40)
    p.cubicTo(30, 150, 330, 30, W / 2, 30)
    p.cubicTo(W - 330, 30, W - 30, 150, W - 40, H - 40)
    p.cubicTo(W - 60, H - 8, 60, H - 8, 40, H - 40)
    p.close()
    c.drawPath(p, _paint((60, 30, 10), 140, blur=14))
    c.drawPath(p, _lin(0, 30, 0, H, [(232, 160, 74), (214, 134, 52), (186, 104, 36), (226, 176, 108)],
                       [0.0, 0.45, 0.82, 1.0]))
    c.save()
    c.clipPath(p, skia.ClipOp.kIntersect, True)
    c.drawRect(skia.Rect.MakeWH(W, H), _rad(W * 0.38, 130, W * 0.55, [(255, 214, 150, 120), (255, 200, 140, 0)]))
    c.drawRect(skia.Rect.MakeLTRB(0, H - 70, W, H), _lin(0, H - 70, 0, H, [(238, 206, 150, 0), (240, 214, 166, 230)]))
    c.restore()
    _speckle(c, p, rng, 500, (150, 84, 28), 20, 60, 2, 6, (0, 0, W, H))
    k = 0
    while k < 70:                                              # sesame seeds on the dome
        x = rng.uniform(110, W - 110)
        u = (x - W / 2) / (W / 2 - 60)
        ytop = 30 + 330 * (abs(u) ** 2.6)
        y = rng.uniform(ytop + 40, H - 140)
        if y > H - 140:
            continue
        k += 1
        c.save()
        c.translate(x, y)
        c.rotate(rng.uniform(-50, 50))
        c.scale(1.0, 0.55 + 0.3 * (1 - abs(u)))
        c.drawOval(skia.Rect.MakeLTRB(-16, -8, 18, 12), _paint((120, 60, 18), 110, blur=3))
        c.drawOval(skia.Rect.MakeLTRB(-17, -10, 17, 10), _lin(0, -10, 0, 10, [(255, 248, 222), (232, 210, 160)]))
        c.restore()
    return _snap(s, "bun_top.png")


def lettuce():
    W, H = BURGER_W + 80, 190
    s = _surface(W, H)
    c = s.getCanvas()
    rng = np.random.default_rng(6)
    p = skia.Path()
    p.moveTo(0, 40)
    N = 26
    for i in range(N + 1):
        x = W * i / N
        p.lineTo(x, 30 + rng.uniform(-14, 14))
    pts = []
    for i in range(N, -1, -1):
        x = W * i / N
        pts.append((x, 110 + rng.uniform(10, 70)))
    for i, (x, y) in enumerate(pts):
        if i == 0:
            p.lineTo(x, y)
        else:
            px, py = pts[i - 1]
            p.quadTo((px + x) / 2, max(py, y) + 34, x, y)
    p.close()
    c.drawPath(p, _paint((20, 40, 10), 120, blur=8))
    c.drawPath(p, _lin(0, 20, 0, H, [(150, 210, 90), (96, 172, 60), (60, 130, 40)]))
    c.save()
    c.clipPath(p, skia.ClipOp.kIntersect, True)
    for i in range(40):                                        # veins
        x = rng.uniform(0, W)
        pv = skia.Path()
        pv.moveTo(x, 40)
        pv.quadTo(x + rng.uniform(-30, 30), 90, x + rng.uniform(-50, 50), 170)
        c.drawPath(pv, _paint((200, 236, 160), 70, stroke=3))
    c.restore()
    return _snap(s, "lettuce.png")


def cheese():
    W, H = BURGER_W + 40, 170
    s = _surface(W, H)
    c = s.getCanvas()
    p = skia.Path()
    p.moveTo(20, 30)
    p.lineTo(W - 20, 30)
    p.lineTo(W - 20, 70)
    for (x, d) in [(W - 120, 0), (W - 210, 80), (W - 300, 0), (W * 0.62, 0), (W * 0.56, 120), (W * 0.50, 0),
                   (W * 0.30, 0), (W * 0.24, 70), (W * 0.18, 0), (140, 0), (60, 95), (20, 70)]:
        p.lineTo(x, 70 + d)
    p.close()
    c.drawPath(p, _paint((80, 50, 0), 110, blur=6))
    c.drawPath(p, _lin(0, 30, 0, 160, [(255, 214, 80), (248, 180, 30), (232, 150, 20)]))
    c.drawLine(24, 34, W - 24, 34, _paint((255, 236, 150), 200, stroke=4))
    return _snap(s, "cheese.png")


def patty_s():
    W, H = BURGER_W - 20, 250
    s = _surface(W, H)
    c = s.getCanvas()
    rng = np.random.default_rng(7)
    p = skia.Path()
    top = [(x, 40 + rng.uniform(-10, 10)) for x in np.linspace(40, W - 40, 30)]
    bot = [(x, 210 + rng.uniform(-10, 10)) for x in np.linspace(W - 40, 40, 30)]
    p.moveTo(*top[0])
    for x, y in top[1:]:
        p.lineTo(x, y)
    p.quadTo(W + 10, 125, *bot[0])
    for x, y in bot[1:]:
        p.lineTo(x, y)
    p.quadTo(-10, 125, *top[0])
    p.close()
    c.drawPath(p, _paint((20, 8, 2), 150, blur=10))
    c.drawPath(p, _lin(0, 30, 0, 220, [(128, 74, 44), (96, 52, 30), (70, 36, 20), (52, 26, 14)]))
    _speckle(c, p, rng, 1600, (40, 18, 8), 60, 160, 2, 7, (0, 0, W, H))
    _speckle(c, p, rng, 700, (160, 100, 64), 40, 110, 2, 5, (0, 0, W, H))
    c.save()
    c.clipPath(p, skia.ClipOp.kIntersect, True)
    c.drawRect(skia.Rect.MakeLTRB(0, 20, W, 70), _lin(0, 20, 0, 70, [(190, 130, 90, 150), (190, 130, 90, 0)]))
    c.restore()
    return _snap(s, "patty_s.png")


def bun_mid():
    W, H = BURGER_W - 40, 170
    s = _surface(W, H)
    c = s.getCanvas()
    rng = np.random.default_rng(8)
    r = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(20, 20, W - 20, H - 20), 70, 60)
    p = skia.Path()
    p.addRRect(r)
    c.drawPath(p, _paint((60, 30, 10), 120, blur=8))
    c.drawPath(p, _lin(0, 0, W, 0, [(190, 110, 40), (236, 204, 146), (240, 212, 158), (236, 204, 146),
                                     (190, 110, 40)], [0.0, 0.07, 0.5, 0.93, 1.0]))
    _speckle(c, p, rng, 500, (200, 160, 100), 40, 90, 2, 5, (0, 0, W, H))
    return _snap(s, "bun_mid.png")


def bun_bot():
    W, H = BURGER_W - 10, 300
    s = _surface(W, H)
    c = s.getCanvas()
    rng = np.random.default_rng(9)
    p = skia.Path()
    p.moveTo(30, 40)
    p.lineTo(W - 30, 40)
    p.cubicTo(W - 10, 120, W - 40, 240, W - 160, 262)
    p.lineTo(160, 262)
    p.cubicTo(40, 240, 10, 120, 30, 40)
    p.close()
    c.drawPath(p, _paint((60, 30, 10), 140, blur=12))
    c.drawPath(p, _lin(0, 40, 0, 262, [(240, 212, 158), (226, 172, 98), (200, 124, 50), (170, 96, 34)],
                       [0.0, 0.22, 0.6, 1.0]))
    _speckle(c, p, rng, 400, (150, 84, 28), 20, 60, 2, 6, (0, 0, W, H))
    return _snap(s, "bun_bot.png")


# ------------------------------------------------------------------ patties from above
def _round_patty(name, base, dark, light, seed, crumb=False):
    n = 512
    s = _surface(n, n)
    c = s.getCanvas()
    rng = np.random.default_rng(seed)
    cx = cy = n / 2
    R = n * 0.43
    p = skia.Path()
    N = 90
    ph = rng.uniform(0, 6.28, 4)
    for i in range(N + 1):
        a = 2 * math.pi * i / N
        rr = R * (1 + 0.018 * math.sin(3 * a + ph[0]) + 0.012 * math.sin(7 * a + ph[1]) + 0.008 * math.sin(13 * a + ph[2])
                  + (0.010 * rng.uniform(-1, 1) if crumb else 0.004 * rng.uniform(-1, 1)))
        x, y = cx + rr * math.cos(a), cy + rr * math.sin(a)
        if i == 0:
            p.moveTo(x, y)
        else:
            p.lineTo(x, y)
    p.close()
    c.drawPath(p, _rad(cx, cy, R, [base, base, dark], [0.0, 0.72, 1.0]))
    _speckle(c, p, rng, 2600 if crumb else 2200, dark, 50, 150, 1.5, 6 if crumb else 5, (0, 0, n, n))
    _speckle(c, p, rng, 1500 if crumb else 900, light, 40, 140 if crumb else 90, 1.5, 5 if crumb else 4, (0, 0, n, n))
    c.save()
    c.clipPath(p, skia.ClipOp.kIntersect, True)
    c.drawRect(skia.Rect.MakeWH(n, n), _rad(cx - R * 0.3, cy - R * 0.35, R * 0.9,
                                            [(255, 240, 210, 70 if crumb else 50), (255, 240, 210, 0)]))
    c.drawPath(p, _paint(dark, 200, stroke=R * 0.08, blur=R * 0.03))
    c.restore()
    return _snap(s, name)


def patty():
    return _round_patty("patty.png", (104, 60, 36), (46, 22, 10), (170, 112, 72), 21)


def chicken():
    return _round_patty("chicken.png", (214, 150, 66), (150, 86, 26), (250, 214, 140), 22, crumb=True)


def spatula():
    W, H = 560, 1700
    s = _surface(W, H)
    c = s.getCanvas()
    bl = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(30, 30, W - 30, 700), 40, 40)
    pb = skia.Path()
    pb.addRRect(bl)
    c.drawPath(pb, _paint((0, 0, 0), 160, blur=16))
    c.drawPath(pb, _lin(30, 0, W - 30, 0, [(150, 150, 152), (214, 216, 218), (176, 178, 182), (226, 228, 230),
                                           (140, 142, 146)], [0.0, 0.3, 0.55, 0.75, 1.0]))
    rng = np.random.default_rng(31)
    c.save()
    c.clipPath(pb, skia.ClipOp.kIntersect, True)
    for _ in range(260):
        y = rng.uniform(30, 700)
        c.drawLine(30, y, W - 30, y + rng.uniform(-2, 2), _paint((255, 255, 255) if rng.random() < 0.5 else (90, 90, 96),
                                                               int(rng.uniform(10, 34)), stroke=1.2))
    c.restore()
    for i in range(3):                                         # slots
        x = W * (0.3 + 0.2 * i)
        r = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x - 18, 160, x + 18, 560), 18, 18)
        c.drawRRect(r, _paint((22, 20, 20), 255))
        c.drawRRect(r, _paint((240, 240, 240), 120, stroke=3))
    neck = skia.Path()
    neck.moveTo(W / 2 - 40, 690)
    neck.lineTo(W / 2 + 40, 690)
    neck.lineTo(W / 2 + 26, 960)
    neck.lineTo(W / 2 - 26, 960)
    neck.close()
    c.drawPath(neck, _lin(W / 2 - 40, 0, W / 2 + 40, 0, [(130, 130, 134), (220, 222, 224), (120, 120, 124)]))
    hr = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(W / 2 - 78, 940, W / 2 + 78, H - 40), 70, 70)
    hp = skia.Path()
    hp.addRRect(hr)
    c.drawPath(hp, _paint((0, 0, 0), 150, blur=12))
    c.drawPath(hp, _lin(W / 2 - 78, 0, W / 2 + 78, 0, [(56, 32, 18), (110, 70, 42), (84, 50, 28), (46, 26, 14)],
                        [0.0, 0.35, 0.7, 1.0]))
    c.save()
    c.clipPath(hp, skia.ClipOp.kIntersect, True)
    for _ in range(40):
        x = rng.uniform(W / 2 - 78, W / 2 + 78)
        c.drawLine(x, 940, x + rng.uniform(-6, 6), H - 40, _paint((30, 16, 6), int(rng.uniform(20, 60)), stroke=2))
    c.restore()
    for y in (1080, 1420):                                     # brass rivets
        c.drawCircle(W / 2, y, 22, _rad(W / 2 - 6, y - 6, 24, [(255, 230, 160), (190, 140, 60), (120, 80, 30)]))
    return _snap(s, "spatula.png")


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


MAKERS = dict(steel=steel, check=check, wax=wax, bun_top=bun_top, lettuce=lettuce, cheese=cheese, patty_s=patty_s,
              bun_mid=bun_mid, bun_bot=bun_bot, patty=patty, chicken=chicken, spatula=spatula, shadow=shadow,
              rshadow=rshadow)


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
