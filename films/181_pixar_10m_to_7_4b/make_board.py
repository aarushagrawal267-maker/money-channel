"""The textures and props of this film: THE BLOCK CORNER AT BEDTIME (a child's playroom floor seen from straight above
at night: wide old pine floorboards in moonlight with warm night-light pools, a braided rag rug, natural maple
building blocks with carved painted shapes, loose wax crayons; every word written in wax crayon). scene.py draws the
type, the blocks, the marks and the light; this file makes the surfaces (tiled with drawImageRect, never an image
shader), the props drawn once as images, and soft shadows.

Writes (once; --force redoes it) into assets/prep/:
  floor.png    old pine floorboards running top to bottom: honey tones per board, flat-sawn grain with cathedral
               arcs, a few knots, dark seams, butt joints with nail holes (RGB, seamless both ways, 1024 px =
               FLOOR_TILE world px; 8 boards across).
  crayon.png   the wax-crayon mask: dense wax with streaks at a slant and small skips where the crayon jumped the
               grain (RGBA alpha, seamless, 512 px), used with kDstIn over the type.
  wax.png      loose wax flecks (RGBA, seamless, 512 px) for the soft edge of crayon strokes.
  block0-5.png six maple building blocks seen from above: rounded square, bevelled edges, face grain, a carved
               shape painted red / blue / yellow / green (star, circle, triangle, square, heart, diamond)
               (RGBA, 512 px; the block's face is 0.92 of the side).
  crayon_<c>.png  a wax crayon from above (red, white, yellow, blue): a paper wrapper with two thin rings, a worn
               cone tip (RGBA, 1024 x 160).
  rug.png      an oval braided rag rug from above: coils of three-strand braid in rust, mustard, denim, oatmeal,
               sage and plum (RGBA, 2048 x 1400).
  marble.png   a glass marble with a coloured swirl (RGBA, 256 px).
  shadow.png   a soft round contact shadow (RGBA, 128 px).
  rshadow.png  a soft rounded-rect shadow (RGBA, 256 x 128).

    python3 films/181_pixar_10m_to_7_4b/make_board.py [--force] [name ...]
"""
import math
import pathlib
import sys

import numpy as np
import skia
from PIL import Image, ImageDraw, ImageFilter

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

FLOOR_TILE = 2560.0                # world px covered by one floor.png (1024 px): 8 boards of 320
CRAYON_TILE = 420.0                # world px covered by one crayon.png (512 px) at type size 400 (scaled with size)
BLOCK_FACE = 0.92                  # the block's face / image side

PINE = np.array((178, 138, 98), np.float32)
SHAPES = ("star", "circle", "triangle", "square", "heart", "diamond")
PAINT = ((206, 52, 44), (38, 88, 172), (236, 178, 38), (48, 142, 80), (206, 52, 44), (38, 88, 172))
CRAYONS = dict(red=(222, 58, 44), white=(246, 242, 232), yellow=(246, 196, 44), blue=(44, 96, 196))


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


def _wrap_draw(d, n, fn):
    for ox in (-n, 0, n):
        for oy in (-n, 0, n):
            fn(d, ox, oy)


# ------------------------------------------------------------------ surfaces
def floor(n=1024):
    """Eight boards across, running along y; every board its own tone, grain and butt joint."""
    rng = np.random.default_rng(181)
    k = 8
    bw = n // k
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    img = np.zeros((n, n, 3), np.float32)
    warp = pnoise(n, n, 3.0, 2.0, 1) * 9.0                 # slow wobble of the grain lines
    fine = pnoise(n, n, 6.0, 260.0, 2)                     # fine straight grain along y
    mott = pnoise(n, n, 8.0, 8.0, 3)
    for b in range(k):
        x0 = b * bw
        sl = slice(x0, x0 + bw)
        tone = 1.0 + rng.uniform(-0.10, 0.08)
        warmth = np.array((rng.uniform(-6, 8), rng.uniform(-4, 4), rng.uniform(-8, 2)), np.float32)
        lx = xx[:, sl] - x0 - bw / 2
        # flat-sawn cathedral arcs: rings around a pith off to one side, periodic along y
        cx = rng.uniform(-bw * 1.2, bw * 1.2)
        ph = rng.uniform(0, 2 * math.pi)
        per = n / int(rng.integers(1, 3))
        dist = np.abs(lx - cx) * (1.0 + 0.35 * np.cos(2 * math.pi * yy[:, sl] / per + ph)) + warp[:, sl]
        ring = 0.5 + 0.5 * np.sin(dist / rng.uniform(2.2, 3.0))
        late = np.clip((ring - 0.80) / 0.20, 0, 1) ** 1.5
        base = PINE * tone + warmth
        col = base[None, None, :] * (1 + 0.035 * fine[:, sl, None] + 0.04 * mott[:, sl, None])
        col = col - late[..., None] * np.array((22, 20, 15), np.float32)
        img[:, sl] = col
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), "RGB")
    d = ImageDraw.Draw(im, "RGBA")
    for b in range(k):                                     # knots
        if rng.random() < 0.55:
            x = b * bw + rng.uniform(bw * 0.25, bw * 0.75)
            y = rng.uniform(0, n)
            rx, ry = rng.uniform(5, 10), rng.uniform(9, 18)
            for r_, a_ in ((2.6, 22), (1.9, 34), (1.3, 70), (1.0, 150)):
                _wrap_draw(d, n, lambda dd, ox, oy: dd.ellipse([x - rx * r_ + ox, y - ry * r_ + oy, x + rx * r_ + ox,
                                                                y + ry * r_ + oy], fill=(96, 56, 28, a_)))
    for b in range(k):                                     # seams between boards (each board's left edge)
        x = b * bw
        d.line([(x, 0), (x, n)], fill=(52, 30, 16, 235), width=3)
        d.line([(x + 2, 0), (x + 2, n)], fill=(232, 196, 150, 60), width=1)
        d.line([(x - 2, 0), (x - 2, n)], fill=(40, 22, 10, 90), width=1)
    for b in range(k):                                     # one butt joint per board, nails on both sides
        y = (b * 0.37 + rng.uniform(0, 0.3)) % 1.0 * n
        x0, x1 = b * bw + 2, (b + 1) * bw - 1
        _wrap_draw(d, n, lambda dd, ox, oy: dd.line([(x0 + ox, y + oy), (x1 + ox, y + oy)], fill=(52, 30, 16, 230),
                                                    width=3))
        for dy_ in (-9, 9):
            for xx_ in (x0 + bw * 0.22, x1 - bw * 0.22):
                _wrap_draw(d, n, lambda dd, ox, oy: dd.ellipse([xx_ - 2.2 + ox, y + dy_ - 2.2 + oy, xx_ + 2.2 + ox,
                                                                y + dy_ + 2.2 + oy], fill=(44, 34, 30, 200)))
    for _ in range(900):                                   # dents and scuffs
        x, y = rng.uniform(0, n, 2)
        s = rng.uniform(0.4, 1.3)
        d.ellipse([x - s, y - s, x + s, y + s], fill=(70, 42, 20, int(rng.uniform(30, 90))))
    for _ in range(60):                                    # long faint scratches along the boards
        x, y = rng.uniform(0, n, 2)
        L = rng.uniform(20, 90)
        a = rng.uniform(-0.25, 0.25) + math.pi / 2
        _wrap_draw(d, n, lambda dd, ox, oy: dd.line([x + ox, y + oy, x + math.cos(a) * L + ox, y + math.sin(a) * L + oy],
                                                    fill=(236, 206, 160, int(rng.uniform(18, 40))), width=1))
    return _save(np.asarray(im), "floor.png", "RGB")


def crayon(n=512):
    """Alpha: wax crayon: dense, with slanted streaks and skips (where it jumped the grain); periodic."""
    rng = np.random.default_rng(91)
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    streak = np.zeros((n, n), np.float32)
    for k1, k2, w in ((9, 23, 1.0), (14, 37, 0.7), (5, 13, 0.5), (21, 53, 0.4)):
        streak += w * np.sin(2 * math.pi * (k1 * xx + k2 * yy) / n + rng.uniform(0, 6.28))
    streak /= 2.6
    s = 0.6 * pnoise(n, n, 50.0, 50.0, 11) + 0.4 * pnoise(n, n, 140.0, 140.0, 12)
    grain = rng.random((n, n))
    a = 0.90 + 0.10 * streak + 0.08 * s
    skip = (streak + 0.6 * s) < -0.95
    a = np.where(skip, a * 0.28, a)
    a = a - 0.25 * (grain < 0.06)
    a = np.clip(a, 0.18, 1.0)
    img = np.zeros((n, n, 4), np.uint8)
    img[..., :3] = 255
    img[..., 3] = (a * 255).astype(np.uint8)
    return _save(img, "crayon.png", "RGBA")


def wax(n=512):
    rng = np.random.default_rng(92)
    im = Image.new("RGBA", (n, n), (255, 255, 255, 0))
    d = ImageDraw.Draw(im)
    for _ in range(2600):
        x, y = rng.uniform(0, n, 2)
        s = rng.uniform(0.5, 1.6)
        al = int(rng.uniform(70, 230))
        _wrap_draw(d, n, lambda dd, ox, oy: dd.ellipse([x - s * 1.6 + ox, y - s + oy, x + s * 1.6 + ox, y + s + oy],
                                                       fill=(255, 255, 255, al)))
    return _save(np.asarray(im), "wax.png", "RGBA")


# ------------------------------------------------------------------ skia helpers (props drawn once)
def _surface(w, h):
    return skia.Surface(int(w), int(h))


def _col(rgb, a=255):
    return skia.Color(int(rgb[0]), int(rgb[1]), int(rgb[2]), int(max(0, min(255, a))))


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


def shape_path(kind, cx, cy, r):
    p = skia.Path()
    if kind == "star":
        for i in range(10):
            a = -math.pi / 2 + i * math.pi / 5
            rr = r if i % 2 == 0 else r * 0.45
            (p.moveTo if i == 0 else p.lineTo)(cx + rr * math.cos(a), cy + rr * math.sin(a))
        p.close()
    elif kind == "circle":
        p.addCircle(cx, cy, r * 0.86)
    elif kind == "triangle":
        for i in range(3):
            a = -math.pi / 2 + i * 2 * math.pi / 3
            (p.moveTo if i == 0 else p.lineTo)(cx + r * math.cos(a), cy + r * 0.15 + r * math.sin(a))
        p.close()
    elif kind == "square":
        p.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(cx - r * 0.72, cy - r * 0.72, cx + r * 0.72, cy + r * 0.72),
                                         r * 0.08, r * 0.08))
    elif kind == "heart":
        p.moveTo(cx, cy + r * 0.85)
        p.cubicTo(cx - r * 1.25, cy + r * 0.05, cx - r * 0.75, cy - r * 0.95, cx, cy - r * 0.38)
        p.cubicTo(cx + r * 0.75, cy - r * 0.95, cx + r * 1.25, cy + r * 0.05, cx, cy + r * 0.85)
        p.close()
    else:                                              # diamond
        p.moveTo(cx, cy - r)
        p.lineTo(cx + r * 0.72, cy)
        p.lineTo(cx, cy + r)
        p.lineTo(cx - r * 0.72, cy)
        p.close()
    return p


# ------------------------------------------------------------------ props
def block(i, n=512):
    s = _surface(n, n)
    c = s.getCanvas()
    rng = np.random.default_rng(400 + i)
    m = n * (1 - BLOCK_FACE) / 2
    r = skia.Rect.MakeLTRB(m, m, n - m, n - m)
    rad = n * 0.07
    rr = skia.RRect.MakeRectXY(r, rad, rad)
    tone = 1.0 + rng.uniform(-0.05, 0.05)
    base = tuple(int(v * tone) for v in (228, 198, 150))
    c.drawRRect(rr, _paint(base))
    c.save()
    c.clipRRect(rr, True)
    ang = rng.choice([0, 90])                          # face grain: soft parallel bands with a slow wave
    c.save()
    c.translate(n / 2, n / 2)
    c.rotate(float(ang) + rng.uniform(-4, 4))
    for k in range(-40, 41):
        y = k * n / 46 + rng.uniform(-3, 3)
        pth = skia.Path()
        pth.moveTo(-n, y)
        pth.cubicTo(-n * 0.3, y + rng.uniform(-9, 9), n * 0.3, y + rng.uniform(-9, 9), n, y + rng.uniform(-6, 6))
        c.drawPath(pth, _paint((176, 132, 84), rng.uniform(16, 46), stroke=rng.uniform(1.2, 3.6)))
    c.restore()
    for _ in range(500):                               # pores
        x, y = rng.uniform(m, n - m, 2)
        c.drawCircle(x, y, rng.uniform(0.5, 1.4), _paint((150, 108, 66), rng.uniform(20, 60)))
    # bevels: light from the top left
    bw = n * 0.045
    c.drawRRect(rr, _paint((255, 240, 212), 150, stroke=bw * 1.2, blur=bw * 0.25))
    edge = skia.Path()
    edge.addRRect(rr)
    c.save()
    c.translate(bw * 0.55, bw * 0.55)
    c.clipPath(edge, skia.ClipOp.kDifference, True)
    c.restore()
    c.drawPath(edge, _lin(m, m, n - m, n - m, [(255, 248, 228, 0), (255, 248, 228, 0), (90, 56, 26, 120)],
                          [0.0, 0.62, 1.0]))
    c.restore()
    c.drawRRect(rr, _paint((120, 82, 44), 150, stroke=2.5))
    # the carved shape, painted
    kind, paint = SHAPES[i % 6], PAINT[i % 6]
    cx = cy = n / 2
    R = n * 0.25
    sp = shape_path(kind, cx, cy, R)
    c.drawPath(sp, _paint((84, 52, 24), 200))                          # the cut, dark
    c.save()
    c.clipPath(sp, skia.ClipOp.kIntersect, True)
    c.translate(n * 0.012, n * 0.012)
    c.drawPath(sp, _paint(paint))                                       # paint at the bottom of the cut
    c.drawPath(sp, _lin(cx - R, cy - R, cx + R, cy + R, [(0, 0, 0, 90), (0, 0, 0, 0), (255, 255, 255, 40)],
                        [0.0, 0.45, 1.0]))
    c.restore()
    c.save()                                                            # chips in the paint
    c.clipPath(sp, skia.ClipOp.kIntersect, True)
    for _ in range(40):
        x, y = rng.uniform(cx - R, cx + R, 2)
        c.drawCircle(x, y, rng.uniform(0.8, 2.6), _paint((236, 214, 170), rng.uniform(40, 120)))
    c.restore()
    c.drawPath(sp, _paint((255, 236, 200), 70, stroke=2.0))
    return _snap(s, f"block{i}.png")


def crayon_stick(name, rgb, w=1024, h=160):
    s = _surface(w, h)
    c = s.getCanvas()
    rng = np.random.default_rng(sum(map(ord, name)))
    cy = h / 2
    R = h * 0.36
    body = skia.Path()
    tip0 = w * 0.84
    body.moveTo(w * 0.03, cy - R)
    body.lineTo(tip0, cy - R)
    body.lineTo(w * 0.965, cy - R * 0.28)
    body.quadTo(w * 0.985, cy, w * 0.965, cy + R * 0.28)
    body.lineTo(tip0, cy + R)
    body.lineTo(w * 0.03, cy + R)
    body.quadTo(w * 0.02, cy, w * 0.03, cy - R)
    body.close()
    lo = tuple(int(v * 0.62) for v in rgb)
    hi = tuple(min(255, int(v * 1.12 + 22)) for v in rgb)
    c.drawPath(body, _lin(0, cy - R, 0, cy + R, [lo, hi, rgb, lo], [0.0, 0.32, 0.6, 1.0]))
    # the paper wrapper: paler, two thin rings, no words
    wr = skia.Rect.MakeLTRB(w * 0.08, cy - R - 1.5, w * 0.76, cy + R + 1.5)
    paper = tuple(int(v * 0.55 + 255 * 0.45) for v in rgb)
    c.save()
    c.clipRect(wr)
    c.drawPath(body, _lin(0, cy - R, 0, cy + R, [tuple(int(v * 0.7) for v in paper), paper,
                                                  tuple(min(255, v + 12) for v in paper), tuple(int(v * 0.72) for v in paper)],
                          [0.0, 0.3, 0.55, 1.0]))
    for x in (w * 0.13, w * 0.71):
        c.drawRect(skia.Rect.MakeLTRB(x, cy - R - 2, x + w * 0.012, cy + R + 2), _paint(lo, 200))
    for _ in range(6):                                 # creases in the paper
        x = rng.uniform(w * 0.15, w * 0.7)
        c.drawLine(x, cy - R, x + rng.uniform(-6, 6), cy + R, _paint((0, 0, 0), 22, stroke=1.4))
    c.restore()
    # the worn tip: a flat spot
    c.drawOval(skia.Rect.MakeLTRB(w * 0.95, cy - R * 0.22, w * 0.985, cy + R * 0.22), _paint(hi, 180))
    return _snap(s, f"crayon_{name}.png")


def rug(w=2048, h=1400):
    """An oval braided rag rug: concentric coils of three-strand braid around a core of straight braids."""
    s = _surface(w, h)
    c = s.getCanvas()
    rng = np.random.default_rng(93)
    pal = [(150, 66, 44), (196, 146, 60), (64, 86, 120), (204, 188, 158), (112, 128, 96), (104, 60, 82),
           (176, 96, 64), (88, 110, 140)]
    cx, cy = w / 2, h / 2
    A, B = w * 0.48, h * 0.47
    N = 12
    core = 0.24                                        # share of the short radius taken by the core
    cw = (B * (1 - core)) / N                          # coil width

    def lobe(x, y, ang, col):
        c.save()
        c.translate(x, y)
        c.rotate(ang)
        rr = skia.Rect.MakeLTRB(-cw * 0.5, -cw * 0.26, cw * 0.5, cw * 0.26)
        c.drawOval(rr, _paint(col))
        c.drawOval(rr, _lin(0, -cw * 0.26, 0, cw * 0.26, [(255, 255, 255, 40), (0, 0, 0, 0), (0, 0, 0, 80)]))
        c.restore()

    c.drawOval(skia.Rect.MakeLTRB(cx - A, cy - B, cx + A, cy + B), _paint((60, 40, 32)))
    for i in range(N + 1):
        b = B * core + (B * (1 - core)) * i / N - cw / 2
        a = b + (A - B)
        if b <= 0:
            continue
        cols = [pal[(i * 3 + j + int(rng.integers(0, 2))) % len(pal)] for j in range(3)]
        perim = math.pi * (3 * (a + b) - math.sqrt((3 * a + b) * (a + 3 * b)))
        n = int(perim / (cw * 0.40))
        for k in range(n):
            th = 2 * math.pi * k / n
            x, y = cx + a * math.cos(th), cy + b * math.sin(th)
            ang = math.degrees(math.atan2(b * math.cos(th), -a * math.sin(th)))
            shade = 0.85 + 0.15 * rng.random()
            lobe(x, y, ang + (38 if k % 2 == 0 else -38), tuple(int(v * shade) for v in cols[k % 3]))
    bc = B * core                                      # the core: straight braids along the long axis
    for row in range(-2, 3):
        yrow = cy + row * cw * 0.95
        half = math.sqrt(max(0.0, 1 - ((yrow - cy) / max(1.0, bc)) ** 2)) * (A - B + bc * 0.9)
        cols = [pal[(row * 2 + j + 9) % len(pal)] for j in range(3)]
        for k in range(int(2 * half / (cw * 0.40))):
            lobe(cx - half + k * cw * 0.40, yrow, 38 if k % 2 == 0 else -38, cols[k % 3])
    c.drawOval(skia.Rect.MakeLTRB(cx - A, cy - B, cx + A, cy + B), _paint((40, 26, 20), 140, stroke=4))
    for _ in range(4000):                              # lint and fibre
        th = rng.uniform(0, 2 * math.pi)
        rr_ = math.sqrt(rng.uniform(0, 1))
        x, y = cx + A * rr_ * math.cos(th), cy + B * rr_ * math.sin(th)
        c.drawCircle(x, y, rng.uniform(0.5, 1.5), _paint((240, 230, 210), rng.uniform(10, 40)))
    return _snap(s, "rug.png")


def marble(n=256):
    s = _surface(n, n)
    c = s.getCanvas()
    cx = cy = n / 2
    R = n * 0.44
    c.drawCircle(cx, cy, R, _rad(cx - R * 0.25, cy - R * 0.3, R * 1.3, [(170, 210, 230, 235), (60, 110, 150, 235),
                                                                       (20, 40, 70, 245)], [0.0, 0.7, 1.0]))
    c.save()
    pth = skia.Path()
    pth.addCircle(cx, cy, R)
    c.clipPath(pth, skia.ClipOp.kIntersect, True)
    sw = skia.Path()
    sw.moveTo(cx - R, cy + R * 0.2)
    sw.cubicTo(cx - R * 0.3, cy - R * 0.6, cx + R * 0.2, cy + R * 0.6, cx + R, cy - R * 0.3)
    c.drawPath(sw, _paint((236, 120, 60), 220, stroke=R * 0.22, blur=R * 0.03))
    c.drawPath(sw, _paint((255, 210, 120), 160, stroke=R * 0.07))
    c.restore()
    c.drawCircle(cx - R * 0.35, cy - R * 0.38, R * 0.2, _paint((255, 255, 255), 200, blur=R * 0.05))
    c.drawCircle(cx + R * 0.3, cy + R * 0.42, R * 0.12, _paint((200, 240, 255), 90, blur=R * 0.05))
    return _snap(s, "marble.png")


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


MAKERS = dict(floor=floor, crayon=crayon, wax=wax, rug=rug, marble=marble, shadow=shadow, rshadow=rshadow)
for _i in range(6):
    MAKERS[f"block{_i}"] = (lambda i: (lambda: block(i)))(_i)
for _k, _v in CRAYONS.items():
    MAKERS[f"crayon_{_k}"] = (lambda k, v: (lambda: crayon_stick(k, v)))(_k, _v)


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
