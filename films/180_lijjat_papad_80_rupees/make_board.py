"""The textures and props of this film: THE DRYING COTS (an old Mumbai red-oxide floor seen from straight above in
late warm sun, charpais strung with jute holding white muslin sheets of sun-dried papads; every word poured in white
rice flour, the accent in turmeric). scene.py draws the type, the cots, the papad rows and the light; this file makes
the surfaces (tiled with drawImageRect, never an image shader), the props drawn once as images, and soft shadows.

Writes (once; --force redoes it) into assets/prep/:
  floor.png    polished red-oxide cement: a cloudy mottle, darker wax patches, faint trowel swirls, pores, pale
               chips and a few hairline cracks (RGB, seamless both ways, 1024 px = FLOOR_TILE world px).
  flour.png    the rice-flour mask: alpha grain like powder poured from the fingers, dense but speckled (RGBA,
               seamless, 512 px = FLOUR_TILE), used with kDstIn over the type.
  dust.png     loose flour specks (RGBA, seamless, 512 px) for the soft halo round poured letters.
  weave.png    a charpai's jute-rope weave seen from above: two diagonal sets of twisted ropes, over and under, the
               gaps transparent (RGBA, seamless, 512 px = WEAVE_TILE).
  muslin.png   white cotton cloth: fine weave, slubs, soft creases (RGB, seamless, 512 px = MUSLIN_TILE).
  wood.png     a sheesham rail: warm brown grain along x (RGB, seamless along x, 1024 x 128).
  papad0-3.png four sun-dried papads seen from above: cream discs, hand-rolled edges, crushed black pepper and a
               few cumin seeds (RGBA, 512 px; the disc's radius is 0.44 of the side).
  packet.png   a papad packet from above: thin white paper folded round a stack of papads, tied crosswise with
               cotton string (RGBA, 640 px).
  chakla.png   a round wooden rolling board with flour on it (RGBA, 1024 px).
  belan.png    a wooden rolling pin seen from above (RGBA, 1400 x 200).
  shadow.png   a soft round contact shadow (RGBA, 128 px).
  rshadow.png  a soft rounded-rect shadow (RGBA, 256 x 128).

    python3 films/180_lijjat_papad_80_rupees/make_board.py [--force] [name ...]
"""
import math
import pathlib
import sys

import numpy as np
import skia
from PIL import Image, ImageDraw, ImageFilter

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

FLOOR_TILE = 2600.0                # world px covered by one floor.png (1024 px)
FLOUR_TILE = 520.0                 # world px covered by one flour.png (512 px)
WEAVE_TILE = 620.0                 # world px covered by one weave.png (512 px)
MUSLIN_TILE = 820.0                # world px covered by one muslin.png (512 px)
PAPAD_R = 0.44                     # papad radius / image side

OXIDE = np.array((116, 40, 31), np.float32)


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
    rng = np.random.default_rng(180)
    cloud = 0.55 * pnoise(n, n, 2.2, 2.2, 1) + 0.35 * pnoise(n, n, 6.0, 6.0, 2) + 0.18 * pnoise(n, n, 22, 22, 3)
    k = 1 + 0.075 * cloud + 0.018 * pnoise(n, n, 120, 120, 4)
    img = OXIDE[None, None, :] * k[..., None]
    wax = np.clip(pnoise(n, n, 3.5, 3.5, 5) - 0.9, 0, None)[..., None] * np.array((-8, -4, -3), np.float32)
    warm = np.clip(pnoise(n, n, 2.5, 2.5, 6), 0, None)[..., None] * np.array((6, 1.5, 0.0), np.float32)
    img = img + wax + warm
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), "RGB")
    d = ImageDraw.Draw(im, "RGBA")
    for _ in range(46):                                        # trowel swirls: faint lighter arcs
        cx, cy = rng.uniform(0, n, 2)
        r = rng.uniform(120, 360)
        a0 = rng.uniform(0, 2 * math.pi)
        span = rng.uniform(0.6, 1.6)
        pts = [(cx + r * math.cos(a0 + span * u / 40), cy + r * math.sin(a0 + span * u / 40)) for u in range(41)]
        al = int(rng.uniform(6, 15))
        w = int(rng.integers(6, 16))
        _wrap_draw(d, n, lambda dd, ox, oy: dd.line([(x + ox, y + oy) for x, y in pts], fill=(170, 84, 66, al), width=w))
    for _ in range(9):                                         # hairline cracks
        x, y = rng.uniform(0, n, 2)
        a = rng.uniform(0, 2 * math.pi)
        pts = [(x, y)]
        for _ in range(int(rng.integers(10, 26))):
            a += rng.normal(0, 0.45)
            x, y = x + 9 * math.cos(a), y + 9 * math.sin(a)
            pts.append((x, y))
        al = int(rng.uniform(40, 80))
        _wrap_draw(d, n, lambda dd, ox, oy: dd.line([(p + ox, q + oy) for p, q in pts], fill=(52, 16, 12, al), width=1))
    for _ in range(2600):                                      # pores
        x, y = rng.uniform(0, n, 2)
        s = rng.uniform(0.5, 1.6)
        d.ellipse([x - s, y - s, x + s, y + s], fill=(48, 14, 10, int(rng.uniform(40, 120))))
    for _ in range(320):                                       # pale chips of aggregate
        x, y = rng.uniform(0, n, 2)
        s = rng.uniform(0.6, 1.8)
        d.ellipse([x - s, y - s, x + s * 1.3, y + s], fill=(206, 150, 130, int(rng.uniform(30, 90))))
    return _save(np.asarray(im), "floor.png", "RGB")


def flour(n=512):
    """Alpha: rice flour poured from the fingers: dense, grainy, with pin-holes and a slow drift in density."""
    rng = np.random.default_rng(81)
    s = 0.6 * pnoise(n, n, 40.0, 40.0, 11) + 0.4 * pnoise(n, n, 120.0, 120.0, 12)
    grain = rng.random((n, n))
    a = np.clip(0.93 + 0.07 * s - 0.30 * (grain < 0.10) - 0.18 * (grain > 0.985), 0.25, 1.0)
    holes = rng.random((n, n)) < 0.02
    a = np.where(holes, a * 0.4, a)
    img = np.zeros((n, n, 4), np.uint8)
    img[..., :3] = 255
    img[..., 3] = (a * 255).astype(np.uint8)
    return _save(img, "flour.png", "RGBA")


def dust(n=512):
    rng = np.random.default_rng(82)
    im = Image.new("RGBA", (n, n), (255, 255, 255, 0))
    d = ImageDraw.Draw(im)
    for _ in range(5200):
        x, y = rng.uniform(0, n, 2)
        s = rng.uniform(0.4, 1.4)
        al = int(rng.uniform(60, 230))
        _wrap_draw(d, n, lambda dd, ox, oy: dd.ellipse([x - s + ox, y - s + oy, x + s + ox, y + s + oy],
                                                       fill=(255, 255, 255, al)))
    return _save(np.asarray(im), "dust.png", "RGBA")


def weave(n=512):
    """Two diagonal sets of twisted jute ropes, over-under; gaps transparent. Period: 8 ropes each way."""
    k = 8
    pitch = n / k
    rw = pitch * 0.74
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    u = (xx + yy) / math.sqrt(2)                       # across the '/' ropes
    v = (xx - yy) / math.sqrt(2)                       # across the '\' ropes
    P = n / math.sqrt(2) / k * 1.0                     # rope pitch along u, v (period n along x and y)
    P = n * math.sqrt(2) / (2 * k)
    def prof(w):
        f = (w / P) % 1.0
        d = np.abs(f - 0.5) * P                        # distance from the rope's centre line
        inside = d < rw * 0.5 / math.sqrt(2) * 1.35
        shade = np.clip(1 - (d / (rw * 0.5 / math.sqrt(2) * 1.35)) ** 2, 0, 1)
        return inside, shade, np.floor(w / P)
    iu, su, cu = prof(u)
    iv, sv, cv = prof(v)
    over_u = ((cu + cv) % 2) == 0                      # which set is on top at a crossing
    top_u = iu & (~iv | over_u)
    top_v = iv & ~top_u
    twist_u = 0.5 + 0.5 * np.sin(2 * math.pi * (v / (P * 0.42)) + 1.0)
    twist_v = 0.5 + 0.5 * np.sin(2 * math.pi * (u / (P * 0.42)) + 2.0)
    base = np.array((192, 156, 94), np.float32)
    hi = np.array((232, 202, 140), np.float32)
    lo = np.array((112, 82, 44), np.float32)
    img = np.zeros((n, n, 4), np.float32)
    for top, sh, tw in ((top_u, su, twist_u), (top_v, sv, twist_v)):
        m = top[..., None]
        c = lo + (base - lo) * np.clip(sh[..., None] * 1.3, 0, 1) + (hi - base) * (sh[..., None] ** 3) * 0.8
        c = c * (0.86 + 0.14 * tw[..., None])
        img[..., :3] = np.where(m, c, img[..., :3])
        img[..., 3] = np.where(top, 255, img[..., 3])
    # under-rope shadow next to a crossing
    rng = np.random.default_rng(83)
    fib = (rng.random((n, n)) < 0.04)[..., None] * np.array((24, 20, 12), np.float32)
    img[..., :3] = np.clip(img[..., :3] + fib * (img[..., 3:4] > 0) * (rng.random((n, n, 1)) - 0.5) * 2, 0, 255)
    return _save(img.astype(np.uint8), "weave.png", "RGBA")


def muslin(n=512):
    rng = np.random.default_rng(84)
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    weave_ = 0.5 * np.sin(2 * math.pi * xx / 4.0) * np.sin(2 * math.pi * yy / 4.0)
    slub = 0.6 * pnoise(n, n, 400.0, 3.0, 21) + 0.6 * pnoise(n, n, 3.0, 400.0, 22)
    crease = pnoise(n, n, 2.0, 2.0, 23)
    k = 1 + 0.012 * weave_ + 0.018 * slub + 0.035 * crease
    img = np.array((244, 242, 236), np.float32)[None, None, :] * k[..., None]
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), "RGB")
    d = ImageDraw.Draw(im, "RGBA")
    for _ in range(140):                                       # stray threads
        x, y = rng.uniform(0, n, 2)
        a = rng.uniform(0, np.pi)
        L = rng.uniform(8, 30)
        al = int(rng.uniform(14, 36))
        _wrap_draw(d, n, lambda dd, ox, oy: dd.line([x + ox, y + oy, x + math.cos(a) * L + ox, y + math.sin(a) * L + oy],
                                                    fill=(170, 160, 140, al), width=1))
    return _save(np.asarray(im), "muslin.png", "RGB")


def wood(w=1024, h=128):
    rng = np.random.default_rng(85)
    g = 0.7 * pnoise(h, w, 30.0, 1.5, 31) + 0.3 * pnoise(h, w, 60.0, 4.0, 32)
    k = 1 + 0.16 * g
    img = np.array((116, 66, 38), np.float32)[None, None, :] * k[..., None]
    streak = np.clip(pnoise(h, w, 18.0, 2.0, 33) - 0.8, 0, None)[..., None] * np.array((-30, -20, -12), np.float32)
    img = img + streak
    yy = np.arange(h)[:, None, None] / h
    img = img * (0.78 + 0.32 * np.sin(np.pi * yy) ** 0.7)       # a rounded rail: lit along its middle
    del rng
    return _save(np.clip(img, 0, 255).astype(np.uint8), "wood.png", "RGB")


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


def _speckle(c, path, rng, n, rgb, amin, amax, rmin, rmax, bbox, oval=False):
    c.save()
    c.clipPath(path, skia.ClipOp.kIntersect, True)
    x0, y0, x1, y1 = bbox
    for _ in range(n):
        x, y = rng.uniform(x0, x1), rng.uniform(y0, y1)
        r = rng.uniform(rmin, rmax)
        if oval:
            c.save()
            c.translate(x, y)
            c.rotate(rng.uniform(0, 180))
            c.drawOval(skia.Rect.MakeLTRB(-r * 1.8, -r * 0.7, r * 1.8, r * 0.7), _paint(rgb, rng.uniform(amin, amax)))
            c.restore()
        else:
            c.drawCircle(x, y, r, _paint(rgb, rng.uniform(amin, amax)))
    c.restore()


def _wobbly_circle(cx, cy, R, rng, amp=(0.02, 0.012, 0.006), sq=1.0):
    p = skia.Path()
    N = 120
    ph = rng.uniform(0, 6.28, 4)
    for i in range(N + 1):
        a = 2 * math.pi * i / N
        rr = R * (1 + amp[0] * math.sin(2 * a + ph[0]) + amp[1] * math.sin(5 * a + ph[1])
                  + amp[2] * math.sin(11 * a + ph[2]))
        x, y = cx + rr * math.cos(a) * sq, cy + rr * math.sin(a)
        if i == 0:
            p.moveTo(x, y)
        else:
            p.lineTo(x, y)
    p.close()
    return p


# ------------------------------------------------------------------ papads
def papad(i, n=512):
    s = _surface(n, n)
    c = s.getCanvas()
    rng = np.random.default_rng(300 + i)
    cx = cy = n / 2
    R = n * PAPAD_R
    p = _wobbly_circle(cx, cy, R, rng, sq=1.0 + rng.uniform(-0.03, 0.03))
    base = [(236, 214, 166), (232, 208, 158), (238, 218, 172), (228, 204, 152)][i % 4]
    edge = tuple(min(255, v + 10) for v in base)
    c.drawPath(p, _rad(cx, cy, R, [tuple(v - 6 for v in base), base, edge], [0.0, 0.82, 1.0]))
    c.save()
    c.clipPath(p, skia.ClipOp.kIntersect, True)
    # rolling marks: faint parallel bands across, a little mottling
    ang = rng.uniform(0, 180)
    c.save()
    c.translate(cx, cy)
    c.rotate(ang)
    for k in range(-12, 13):
        y = k * R / 6 + rng.uniform(-6, 6)
        c.drawRect(skia.Rect.MakeLTRB(-R, y - 7, R, y + 7), _paint((255, 250, 230) if k % 2 else (190, 160, 110),
                                                                   rng.uniform(6, 16), blur=6))
    c.restore()
    c.restore()
    _speckle(c, p, rng, 900, (200, 170, 120), 20, 60, 1.0, 3.0, (0, 0, n, n))           # pores
    _speckle(c, p, rng, 160, (30, 24, 20), 120, 230, 1.6, 4.5, (0, 0, n, n))            # crushed pepper
    _speckle(c, p, rng, 40, (60, 46, 36), 90, 180, 4.0, 7.0, (0, 0, n, n))              # bigger pepper bits
    _speckle(c, p, rng, 18, (150, 112, 62), 120, 200, 3.0, 4.0, (0, 0, n, n), oval=True)  # cumin
    c.save()
    c.clipPath(p, skia.ClipOp.kIntersect, True)
    c.drawPath(p, _paint((255, 246, 222), 70, stroke=R * 0.05, blur=R * 0.02))         # the thin bright rim
    c.restore()
    return _snap(s, f"papad{i}.png")


def packet(n=640):
    """A papad packet from above: thin paper folded over a round stack, tied crosswise with cotton string."""
    s = _surface(n, n)
    c = s.getCanvas()
    rng = np.random.default_rng(91)
    m = n * 0.1
    r = skia.Rect.MakeLTRB(m, m, n - m, n - m)
    pth = skia.Path()
    pth.addRoundRect(r, n * 0.05, n * 0.05)
    c.drawPath(pth, _lin(m, m, n - m, n - m, [(244, 240, 226), (232, 226, 208), (238, 233, 216)]))
    c.save()
    c.clipPath(pth, skia.ClipOp.kIntersect, True)
    # the papads showing through the thin paper
    c.drawCircle(n / 2, n / 2, n * 0.36, _paint((214, 186, 132), 60, blur=10))
    c.drawCircle(n / 2, n / 2, n * 0.36, _paint((190, 160, 110), 50, stroke=5, blur=4))
    for _ in range(60):
        x, y = rng.uniform(n * 0.2, n * 0.8, 2)
        if math.hypot(x - n / 2, y - n / 2) < n * 0.34:
            c.drawCircle(x, y, rng.uniform(2, 4), _paint((60, 50, 40), 40, blur=1.5))
    # folds: creases from the corners to the middle, a flap
    for (x0, y0) in ((m, m), (n - m, m), (n - m, n - m), (m, n - m)):
        c.drawLine(x0, y0, n / 2 + (x0 - n / 2) * 0.25, n / 2 + (y0 - n / 2) * 0.25, _paint((150, 140, 120), 70, stroke=3))
        c.drawLine(x0 + 4, y0 + 4, n / 2 + (x0 - n / 2) * 0.25 + 4, n / 2 + (y0 - n / 2) * 0.25 + 4,
                   _paint((255, 255, 250), 90, stroke=2))
    flap = skia.Path()
    flap.moveTo(m, n / 2 - n * 0.06)
    flap.lineTo(n - m, n / 2 - n * 0.03)
    flap.lineTo(n - m, n - m)
    flap.lineTo(m, n - m)
    flap.close()
    c.drawPath(flap, _paint((0, 0, 0), 14))
    c.drawLine(m, n / 2 - n * 0.06, n - m, n / 2 - n * 0.03, _paint((140, 130, 110), 120, stroke=3))
    c.restore()
    c.drawPath(pth, _paint((150, 140, 120), 120, stroke=3))
    # the string, crosswise, with a knot
    for (x0, y0, x1, y1) in ((n / 2 + 10, m - 6, n / 2 - 6, n - m + 6), (m - 6, n / 2 - 8, n - m + 6, n / 2 + 6)):
        c.drawLine(x0 + 3, y0 + 5, x1 + 3, y1 + 5, _paint((60, 50, 40), 70, stroke=9, blur=3))
        c.drawLine(x0, y0, x1, y1, _paint((246, 242, 232), 255, stroke=8))
        c.drawLine(x0, y0, x1, y1, _paint((200, 192, 176), 160, stroke=2))
    c.drawCircle(n / 2 + 2, n / 2 - 1, 16, _paint((240, 236, 226), 255))
    c.drawCircle(n / 2 + 2, n / 2 - 1, 16, _paint((180, 170, 150), 200, stroke=3))
    for a, L in ((2.3, 70), (2.9, 60)):
        c.drawLine(n / 2, n / 2, n / 2 + L * math.cos(a), n / 2 + L * math.sin(a), _paint((244, 240, 230), 255, stroke=7))
    return _snap(s, "packet.png")


def chakla(n=1024):
    s = _surface(n, n)
    c = s.getCanvas()
    rng = np.random.default_rng(92)
    cx = cy = n / 2
    R = n * 0.46
    p = _wobbly_circle(cx, cy, R, rng, amp=(0.004, 0.002, 0.001))
    c.drawPath(p, _rad(cx - R * 0.2, cy - R * 0.25, R * 1.2, [(214, 168, 112), (190, 142, 88), (150, 104, 60)],
                       [0.0, 0.7, 1.0]))
    c.save()
    c.clipPath(p, skia.ClipOp.kIntersect, True)
    for k in range(70):                                        # grain
        y = rng.uniform(0, n)
        pg = skia.Path()
        pg.moveTo(0, y)
        pg.cubicTo(n * 0.3, y + rng.uniform(-30, 30), n * 0.7, y + rng.uniform(-30, 30), n, y + rng.uniform(-20, 20))
        c.drawPath(pg, _paint((110, 70, 36), rng.uniform(20, 50), stroke=rng.uniform(1.5, 4)))
    c.drawCircle(cx, cy, R * 0.93, _paint((120, 80, 40), 90, stroke=5))     # the turned groove
    c.drawCircle(cx, cy, R * 0.935, _paint((240, 210, 160), 60, stroke=2))
    c.drawCircle(cx + R * 0.1, cy + R * 0.05, R * 0.6, _paint((255, 255, 255), 70, blur=R * 0.18))   # flour dust
    _speckle(c, p, rng, 1500, (250, 248, 240), 40, 150, 0.8, 2.6, (cx - R * 0.8, cy - R * 0.8, cx + R * 0.9, cy + R * 0.9))
    c.restore()
    c.drawPath(p, _paint((90, 56, 28), 200, stroke=6))
    return _snap(s, "chakla.png")


def belan(w=1400, h=200):
    s = _surface(w, h)
    c = s.getCanvas()
    rng = np.random.default_rng(93)
    p = skia.Path()
    p.moveTo(20, h / 2 - 34)
    p.cubicTo(w * 0.3, h / 2 - 78, w * 0.7, h / 2 - 78, w - 20, h / 2 - 34)
    p.quadTo(w, h / 2, w - 20, h / 2 + 34)
    p.cubicTo(w * 0.7, h / 2 + 78, w * 0.3, h / 2 + 78, 20, h / 2 + 34)
    p.quadTo(0, h / 2, 20, h / 2 - 34)
    p.close()
    c.drawPath(p, _lin(0, h / 2 - 80, 0, h / 2 + 80, [(120, 78, 40), (222, 176, 118), (196, 150, 94), (104, 66, 34)],
                       [0.0, 0.35, 0.6, 1.0]))
    c.save()
    c.clipPath(p, skia.ClipOp.kIntersect, True)
    for _ in range(26):
        y = rng.uniform(h / 2 - 70, h / 2 + 70)
        c.drawLine(0, y, w, y + rng.uniform(-6, 6), _paint((96, 60, 30), rng.uniform(20, 50), stroke=rng.uniform(1, 3)))
    _speckle(c, p, rng, 300, (250, 248, 240), 40, 130, 0.8, 2.2, (w * 0.25, 0, w * 0.75, h))
    c.restore()
    return _snap(s, "belan.png")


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


MAKERS = dict(floor=floor, flour=flour, dust=dust, weave=weave, muslin=muslin, wood=wood,
              papad0=lambda: papad(0), papad1=lambda: papad(1), papad2=lambda: papad(2), papad3=lambda: papad(3),
              packet=packet, chakla=chakla, belan=belan, shadow=shadow, rshadow=rshadow)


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
