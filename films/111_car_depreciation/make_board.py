"""The board of this film: THE USED-CAR LOT AT NIGHT, seen from straight above. Old asphalt: a packed aggregate of
small grey stones in black binder (the tops of the stones worn pale, the binder between them darker), a few larger
pale stones, a cloudy mottle where sealcoat went on thicker or wore thin, and wandering black "tar snakes" where the
cracks were sealed, each with a faint gloss. It is dark enough that the burned captions read on it anywhere.
Everything else on the lot (the paint, the wheel stops, the pennants, the stains, the cars, the prints) is drawn by
scene.py; the cars come from here as images, drawn once.

Writes (once; --force redoes them) into assets/prep/:
  asphalt.png             a seamless 2048 px tile (5120 world px: scene.py's LotBoard draws it at full size)
  car_<kind>.png          a top-down car, nose LEFT, on a transparent ground with a soft shadow (no badge, no brand)
  car_<kind>_ghost.png    the same car as a dashed outline only (what is left of a car's value once it is gone)
  cars.json               per image: px per car length, the car's nose x / centre y in the image, length and width

    python3 films/111_car_depreciation/make_board.py [--force]
"""
import json
import math
import pathlib
import sys

import numpy as np
import skia
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"
SKILL = HERE.parents[1] / ".claude" / "skills" / "cinematic-film" / "scripts"
BINDER = np.array([17, 17, 19], np.float32)           # black bitumen between the stones
STONE = np.array([96, 94, 92], np.float32)            # a worn stone top
SEAL = np.array([8, 8, 9], np.float32)                # crack sealant (tar snake)

# kinds of car: L_px (image px per car length), aspect (length / width), paint (dark, mid, light), cabin layout
CARS = {
    # the film's car: a mid-size sedan in pearl white (the "average new car")
    "sedan": dict(L=1700, aspect=2.42, paint=((150, 154, 162), (222, 224, 228), (255, 255, 255)),
                  ws=(0.31, 0.435), roof=(0.435, 0.715), rw=(0.715, 0.815), hw=0.40, rhw=0.335, kind="sedan"),
    "pickup": dict(L=1700, aspect=2.62, paint=((20, 34, 70), (38, 70, 132), (150, 182, 230)),
                   ws=(0.255, 0.35), roof=(0.35, 0.53), rw=(0.53, 0.555), hw=0.41, rhw=0.355, kind="pickup"),
    "suv": dict(L=1700, aspect=2.30, paint=((52, 58, 66), (104, 114, 126), (196, 206, 218)),
                ws=(0.27, 0.38), roof=(0.38, 0.86), rw=(0.86, 0.91), hw=0.41, rhw=0.36, kind="suv"),
    "hatch": dict(L=1700, aspect=2.05, paint=((10, 74, 44), (30, 150, 90), (150, 236, 186)),
                  ws=(0.29, 0.43), roof=(0.43, 0.80), rw=(0.80, 0.90), hw=0.40, rhw=0.335, kind="hatch"),
}
PAD = 0.10                                            # transparent margin round the car, share of its length


def _noise(size, scale, seed):
    sys.path.insert(0, str(SKILL))
    from prep_assets import tile_noise
    return tile_noise(size, scale, seed)


def _save(img, name):
    PREP.mkdir(parents=True, exist_ok=True)
    out = PREP / name
    tmp = out.with_suffix(".tmp.png")
    Image.fromarray(img).save(tmp)
    tmp.replace(out)                                  # atomic: render workers may call make() at once
    return out


def _voronoi(size, n, seed, jitter=0.9):
    """Periodic jittered-grid Voronoi over an n x n grid: (F1, F2, cell id, dx, dy to the site) in cell units."""
    rng = np.random.default_rng(seed)
    cw = size / n
    jx = 0.5 + jitter * (rng.random((n, n)) - 0.5)
    jy = 0.5 + jitter * (rng.random((n, n)) - 0.5)
    yy, xx = np.mgrid[0:size, 0:size].astype(np.float32)
    ci, cj = np.floor(xx / cw).astype(int), np.floor(yy / cw).astype(int)
    f1 = np.full((size, size), 1e9, np.float32)
    f2 = np.full((size, size), 1e9, np.float32)
    idx = np.zeros((size, size), np.int64)
    ddx = np.zeros((size, size), np.float32)
    ddy = np.zeros((size, size), np.float32)
    for dj in (-1, 0, 1):
        for di in (-1, 0, 1):
            i, j = ci + di, cj + dj
            im, jm = i % n, j % n
            px = (i + jx[jm, im]) * cw
            py = (j + jy[jm, im]) * cw
            dx, dy = (xx - px) / cw, (yy - py) / cw
            d = np.sqrt(dx * dx + dy * dy)
            closer = d < f1
            f2 = np.where(closer, f1, np.minimum(f2, d))
            f1 = np.where(closer, d, f1)
            idx = np.where(closer, jm * n + im, idx)
            ddx = np.where(closer, dx, ddx)
            ddy = np.where(closer, dy, ddy)
    return f1, f2, idx, ddx, ddy


def _stones(size, n, seed, fill, gap):
    """A layer of stones: (coverage 0..1, tone per pixel, lit 0..1). fill = share of cells that hold a stone."""
    rng = np.random.default_rng(seed)
    f1, f2, idx, dx, dy = _voronoi(size, n, seed)
    keep = rng.random(n * n) < fill
    tone = rng.random(n * n).astype(np.float32)
    edge = np.clip((f2 - f1 - gap) / 0.12, 0, 1)                     # binder shows in the gaps between cells
    cov = edge * keep[idx]
    lit = np.clip(0.55 - 0.9 * (dx * 0.7 + dy * 0.7) * 0.5, 0, 1)     # lit from the upper left
    return cov, tone[idx], lit


def make_asphalt(size=2048):
    rng = np.random.default_rng(111)
    # fine aggregate (most of the surface) and a sparser layer of bigger stones on top
    c1, t1, l1 = _stones(size, 512, 11, 0.86, 0.10)
    c2, t2, l2 = _stones(size, 200, 12, 0.22, 0.16)
    img = np.broadcast_to(BINDER, (size, size, 3)).astype(np.float32).copy()
    s1 = (0.32 + 0.55 * t1 ** 1.6) * (0.75 + 0.45 * l1)
    img += ((STONE - BINDER)[None, None, :] * (c1 * s1)[..., None])
    s2 = (0.55 + 0.6 * t2 ** 1.2) * (0.7 + 0.5 * l2)
    img = img * (1 - c2[..., None]) + (STONE[None, None, :] * s2[..., None] * 1.05) * c2[..., None]
    # a few warm and cool stones, pale quartz glints
    warm = (rng.random(size * size).reshape(size, size) > 0.997).astype(np.float32)
    img += np.array([18, 10, 2], np.float32)[None, None, :] * warm[..., None]
    sp = rng.random((size, size))
    img[sp > 0.99965] = np.minimum(255, img[sp > 0.99965] * 2.2 + 30)
    # sealcoat mottle: thicker (darker, smoother) and worn (paler) clouds
    m = _noise(size, 3, 21) * 0.7 + _noise(size, 9, 22) * 0.3
    img *= (0.80 + 0.22 * np.clip(m * 0.5 + 0.5, 0, 1))[..., None]
    img *= (1 + 0.06 * _noise(size, 40, 23))[..., None]
    # tar snakes: crack sealant meandering across the tile (periodic), black with a faint gloss
    yy, xx = np.mgrid[0:size, 0:size].astype(np.float32)
    seal = np.zeros((size, size), np.float32)
    gloss = np.zeros((size, size), np.float32)
    for k, (axis, pos, amp, w) in enumerate([(0, 0.23, 150, 11.0), (0, 0.68, 110, 8.0), (1, 0.41, 190, 10.0)]):
        a, b = (xx, yy) if axis == 0 else (yy, xx)      # snake runs along `a`, wanders in `b`
        ph = rng.uniform(0, 2 * math.pi, 4)
        wob = (amp * np.sin(2 * math.pi * 1 * a / size + ph[0]) + 0.5 * amp * np.sin(2 * math.pi * 3 * a / size + ph[1])
               + 0.25 * amp * np.sin(2 * math.pi * 7 * a / size + ph[2]) + 6 * np.sin(2 * math.pi * 23 * a / size + ph[3]))
        d = np.abs(((b - pos * size - wob) + size / 2) % size - size / 2)
        ww = w * (0.8 + 0.35 * np.sin(2 * math.pi * 5 * a / size + k))
        s = np.clip(1 - (d - ww * 0.5) / 2.0, 0, 1)
        seal = np.maximum(seal, s)
        gloss = np.maximum(gloss, np.clip(1 - np.abs(d - ww * 0.18) / 1.6, 0, 1) * s)
    img = img * (1 - seal[..., None]) + SEAL[None, None, :] * seal[..., None]
    img += np.array([40, 40, 44], np.float32)[None, None, :] * (0.55 * gloss)[..., None]
    img += rng.normal(0, 2.2, (size, size, 1)).astype(np.float32)
    return _save(img.clip(0, 255).astype(np.uint8), "asphalt.png")


# ------------------------------------------------------------------ the cars
def _col(rgb, a=1.0):
    return skia.Color(int(rgb[0]), int(rgb[1]), int(rgb[2]), int(255 * max(0.0, min(1.0, a))))


def _spline(pts, closed=True, k=0.5):
    """A smooth closed path through pts (Catmull-Rom as cubics)."""
    p = skia.Path()
    n = len(pts)
    p.moveTo(*pts[0])
    for i in range(n if closed else n - 1):
        p0, p1, p2, p3 = pts[(i - 1) % n], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) * k / 3, p1[1] + (p2[1] - p0[1]) * k / 3)
        c2 = (p2[0] - (p3[0] - p1[0]) * k / 3, p2[1] - (p3[1] - p1[1]) * k / 3)
        p.cubicTo(c1[0], c1[1], c2[0], c2[1], p2[0], p2[1])
    if closed:
        p.close()
    return p


def body_profile(kind):
    """Half-width of the body (share of the width) along the length (share of the length), nose at 0."""
    if kind == "pickup":
        return [(0.004, 0.25), (0.02, 0.40), (0.06, 0.465), (0.17, 0.49), (0.26, 0.47), (0.45, 0.47), (0.62, 0.48),
                (0.80, 0.49), (0.95, 0.48), (0.99, 0.44), (0.998, 0.30)]
    if kind == "suv":
        return [(0.004, 0.27), (0.02, 0.41), (0.06, 0.47), (0.17, 0.49), (0.27, 0.475), (0.55, 0.475), (0.76, 0.49),
                (0.90, 0.48), (0.97, 0.45), (0.993, 0.36), (0.999, 0.22)]
    if kind == "hatch":
        return [(0.005, 0.27), (0.025, 0.40), (0.07, 0.465), (0.18, 0.485), (0.30, 0.47), (0.60, 0.47), (0.76, 0.485),
                (0.90, 0.47), (0.97, 0.43), (0.993, 0.34), (0.999, 0.2)]
    return [(0.004, 0.26), (0.02, 0.39), (0.06, 0.455), (0.17, 0.485), (0.28, 0.468), (0.50, 0.468), (0.73, 0.485),
            (0.85, 0.47), (0.95, 0.44), (0.99, 0.37), (0.999, 0.22)]


def car_paths(spec, L, W):
    """Body, glasshouse, roof and (pickup) bed paths in car coordinates: nose at x = 0, centre line y = 0."""
    prof = body_profile(spec["kind"])
    top = [(x * L, -h * W) for x, h in prof]
    bot = [(x * L, h * W) for x, h in reversed(prof)]
    body = _spline(top + bot, k=0.55)
    a, b = spec["ws"]
    r0, r1 = spec["roof"]
    c0, c1 = spec["rw"]
    hw, rhw = spec["hw"], spec["rhw"]
    gh = _spline([(a * L, -hw * W), (b * L, -(rhw + 0.02) * W), (r1 * L, -(rhw + 0.012) * W), (c1 * L, -(hw - 0.01) * W),
                  (c1 * L + 0.006 * L, 0), (c1 * L, (hw - 0.01) * W), (r1 * L, (rhw + 0.012) * W), (b * L, (rhw + 0.02) * W),
                  (a * L, hw * W), (a * L - 0.012 * L, 0)], k=0.35)
    roof = skia.Path()
    roof.addRoundRect(skia.Rect.MakeLTRB(b * L, -rhw * W, r1 * L, rhw * W), 0.06 * W, 0.06 * W)
    bed = None
    if spec["kind"] == "pickup":
        bed = skia.Path()
        bed.addRoundRect(skia.Rect.MakeLTRB(0.585 * L, -0.40 * W, 0.955 * L, 0.40 * W), 0.03 * W, 0.03 * W)
    return body, gh, roof, bed


def draw_car(c, spec, L, W, ghost=False):
    dark, mid, light = spec["paint"]
    body, gh, roof, bed = car_paths(spec, L, W)
    if ghost:
        eff = skia.DashPathEffect.Make([0.035 * W, 0.025 * W], 0)
        p = skia.Paint(AntiAlias=True, Color=_col((255, 255, 255)), Style=skia.Paint.kStroke_Style, StrokeWidth=0.022 * W)
        p.setPathEffect(eff)
        p.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawPath(body, p)
        p2 = skia.Paint(AntiAlias=True, Color=_col((255, 255, 255), 0.75), Style=skia.Paint.kStroke_Style,
                        StrokeWidth=0.015 * W)
        p2.setPathEffect(eff)
        c.drawPath(gh, p2)
        c.drawPath(roof, p2)
        if bed is not None:
            c.drawPath(bed, p2)
        return
    # shadow on the asphalt
    sh = skia.Paint(AntiAlias=True, Color=_col((0, 0, 0), 0.85))
    sh.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 0.05 * W))
    c.save(); c.translate(0.012 * L, 0.03 * W); c.scale(1.015, 1.06)
    c.drawPath(body, sh)
    c.restore()
    # wheels peeking out at the arches
    for xw in ((0.17, 0.76) if spec["kind"] != "pickup" else (0.17, 0.80)):
        for s in (-1, 1):
            c.drawRoundRect(skia.Rect.MakeXYWH(xw * L - 0.065 * L, s * 0.465 * W - 0.035 * W, 0.13 * L, 0.07 * W),
                            0.02 * W, 0.02 * W, skia.Paint(AntiAlias=True, Color=_col((8, 8, 9))))
    # paint: darker at the flanks, a bright band along the top of the body
    g = skia.GradientShader.MakeLinear([skia.Point(0, -0.5 * W), skia.Point(0, 0.5 * W)],
                                       [_col(dark), _col(mid), _col(light), _col(mid), _col(dark)],
                                       [0.0, 0.22, 0.42, 0.75, 1.0])
    bp = skia.Paint(AntiAlias=True); bp.setShader(g)
    c.drawPath(body, bp)
    # long soft reflections of the lot's lamps along the hood and the boot
    c.save(); c.clipPath(body, skia.ClipOp.kIntersect, True)
    hl = skia.Paint(AntiAlias=True, Color=_col((255, 255, 255), 0.35))
    hl.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 0.03 * W))
    c.drawOval(skia.Rect.MakeLTRB(0.04 * L, -0.30 * W, 0.30 * L, -0.12 * W), hl)
    c.drawOval(skia.Rect.MakeLTRB(0.82 * L, -0.30 * W, 0.97 * L, -0.14 * W), hl)
    rim = skia.Paint(AntiAlias=True, Color=_col(light, 0.55), Style=skia.Paint.kStroke_Style, StrokeWidth=0.012 * W)
    rim.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 0.006 * W))
    c.save(); c.translate(0.004 * L, 0.012 * W); c.drawPath(body, rim); c.restore()
    c.restore()
    # panel lines: hood edges, boot lid
    pl = skia.Paint(AntiAlias=True, Color=_col(dark, 0.55), Style=skia.Paint.kStroke_Style, StrokeWidth=0.006 * W)
    a = spec["ws"][0]
    for s in (-1, 1):
        q = skia.Path(); q.moveTo(0.035 * L, s * 0.33 * W); q.quadTo(0.17 * L, s * 0.37 * W, (a - 0.01) * L, s * 0.385 * W)
        c.drawPath(q, pl)
        q = skia.Path(); q.moveTo(0.06 * L, s * 0.16 * W); q.quadTo(0.18 * L, s * 0.20 * W, (a - 0.02) * L, s * 0.21 * W)
        c.drawPath(q, skia.Paint(AntiAlias=True, Color=_col(dark, 0.25), Style=skia.Paint.kStroke_Style, StrokeWidth=0.005 * W))
    if spec["kind"] in ("sedan",):
        q = skia.Path(); q.moveTo(0.835 * L, -0.40 * W); q.quadTo(0.825 * L, 0, 0.835 * L, 0.40 * W)
        c.drawPath(q, pl)
    # pickup bed: dark liner with ribs, tailgate
    if bed is not None:
        c.drawPath(bed, skia.Paint(AntiAlias=True, Color=_col((22, 23, 26))))
        for k in range(9):
            y = -0.36 * W + k * 0.09 * W
            c.drawLine(0.60 * L, y, 0.94 * L, y, skia.Paint(AntiAlias=True, Color=_col((44, 46, 52)), StrokeWidth=0.012 * W))
        c.drawPath(bed, skia.Paint(AntiAlias=True, Color=_col(light, 0.5), Style=skia.Paint.kStroke_Style, StrokeWidth=0.012 * W))
    # glass: windshield, side windows and rear window in one dark glasshouse, the roof painted over it
    gg = skia.GradientShader.MakeLinear([skia.Point(a * L, -0.4 * W), skia.Point(spec["rw"][1] * L, 0.4 * W)],
                                        [_col((58, 68, 82)), _col((18, 21, 27)), _col((34, 40, 50)), _col((12, 14, 18))],
                                        [0.0, 0.35, 0.6, 1.0])
    gp = skia.Paint(AntiAlias=True); gp.setShader(gg)
    c.drawPath(gh, gp)
    c.save(); c.clipPath(gh, skia.ClipOp.kIntersect, True)
    st = skia.Paint(AntiAlias=True, Color=_col((200, 214, 230), 0.22))
    st.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 0.012 * W))
    p = skia.Path(); b = spec["ws"][1]
    p.moveTo(a * L + 0.02 * L, -0.40 * W); p.lineTo(a * L + 0.07 * L, -0.40 * W); p.lineTo(b * L - 0.01 * L, 0.40 * W)
    p.lineTo(b * L - 0.05 * L, 0.40 * W); p.close()
    c.drawPath(p, st)
    c.restore()
    rg = skia.GradientShader.MakeLinear([skia.Point(0, -spec["rhw"] * W), skia.Point(0, spec["rhw"] * W)],
                                        [_col(mid), _col(light), _col(mid), _col(dark)], [0.0, 0.35, 0.7, 1.0])
    rp = skia.Paint(AntiAlias=True); rp.setShader(rg)
    c.drawPath(roof, rp)
    c.drawPath(roof, skia.Paint(AntiAlias=True, Color=_col(dark, 0.45), Style=skia.Paint.kStroke_Style, StrokeWidth=0.007 * W))
    if spec["kind"] == "suv":                                     # roof rails
        for s in (-1, 1):
            c.drawLine(spec["roof"][0] * L + 0.03 * L, s * 0.28 * W, spec["roof"][1] * L - 0.03 * L, s * 0.28 * W,
                       skia.Paint(AntiAlias=True, Color=_col((30, 30, 34)), StrokeWidth=0.03 * W, StrokeCap=skia.Paint.kRound_Cap))
    # mirrors
    for s in (-1, 1):
        mr = skia.Rect.MakeLTRB((a - 0.005) * L, s * 0.47 * W - 0.05 * W, (a + 0.035) * L, s * 0.47 * W + 0.05 * W)
        mr = skia.Rect.MakeLTRB(mr.left(), min(s * 0.45 * W, s * 0.57 * W), mr.right(), max(s * 0.45 * W, s * 0.57 * W))
        c.drawRoundRect(mr, 0.03 * W, 0.03 * W, skia.Paint(AntiAlias=True, Color=_col(mid)))
        c.drawRoundRect(mr, 0.03 * W, 0.03 * W, skia.Paint(AntiAlias=True, Color=_col(dark, 0.6), Style=skia.Paint.kStroke_Style,
                                                           StrokeWidth=0.006 * W))
    # lamps: cool white at the nose, red at the tail
    for s in (-1, 1):
        hp = skia.Path(); hp.moveTo(0.010 * L, s * 0.27 * W); hp.quadTo(0.02 * L, s * 0.43 * W, 0.07 * L, s * 0.445 * W)
        hp.lineTo(0.06 * L, s * 0.40 * W); hp.quadTo(0.025 * L, s * 0.36 * W, 0.022 * L, s * 0.26 * W); hp.close()
        c.drawPath(hp, skia.Paint(AntiAlias=True, Color=_col((236, 244, 255))))
        tp = skia.Path(); tp.moveTo(0.992 * L, s * 0.26 * W); tp.quadTo(0.985 * L, s * 0.42 * W, 0.95 * L, s * 0.44 * W)
        tp.lineTo(0.955 * L, s * 0.39 * W); tp.quadTo(0.975 * L, s * 0.35 * W, 0.978 * L, s * 0.25 * W); tp.close()
        c.drawPath(tp, skia.Paint(AntiAlias=True, Color=_col((200, 24, 28))))


def make_car(name, spec, ghost=False):
    L = float(spec["L"])
    W = L / spec["aspect"]
    pad = PAD * L
    w, h = int(L + 2 * pad), int(W + 2 * pad)
    surf = skia.Surface.MakeRaster(skia.ImageInfo.Make(w, h, skia.ColorType.kRGBA_8888_ColorType, skia.AlphaType.kUnpremul_AlphaType))
    with surf as c:
        c.clear(skia.Color(0, 0, 0, 0))
        c.translate(pad, h / 2)
        draw_car(c, spec, L, W, ghost)
    arr = surf.makeImageSnapshot().toarray()
    fn = f"car_{name}{'_ghost' if ghost else ''}.png"
    Image.fromarray(arr, "RGBA").save(PREP / fn)
    return fn, dict(px_per_L=L, nose_x=pad, cy=h / 2, L=L, W=W, w=w, h=h)


def make_cars():
    PREP.mkdir(parents=True, exist_ok=True)
    info = {}
    for name, spec in CARS.items():
        for ghost in (False, True):
            fn, m = make_car(name, spec, ghost)
            info[fn] = m
    (PREP / "cars.json").write_text(json.dumps(info, indent=1))
    return PREP / "cars.json"


def make(force=False):
    out = []
    p = PREP / "asphalt.png"
    out.append(p if (p.exists() and not force) else make_asphalt())
    q = PREP / "cars.json"
    out.append(q if (q.exists() and not force) else make_cars())
    return out


if __name__ == "__main__":
    for p in make(force="--force" in sys.argv):
        print(p)
