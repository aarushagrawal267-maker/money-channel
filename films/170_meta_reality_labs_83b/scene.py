"""170: HOW MUCH HAS META LOST ON THE METAVERSE? $83.6 BILLION.  Vertical Short (1080x1920) on this film's own world,
THE VIEWPORT AFTER HOURS: a 3D-modelling viewport left open at night, seen from its isometric camera. A graphite
ground plane with an isometric grid (a minor line every block, a major line every five), the red X and green Y axis
lines, soft cool pools of viewport light; voxel blocks in matte lacquer (loss red, profit green, revenue cyan) and
clay grey; orange selection outlines, a move gizmo, dashed wireframes for geometry not built yet, and a reference-image
plane holding the one photo. Words in Space Grotesk and JetBrains Mono, screen-aligned like viewport overlays; every
figure comes from facts.py and lands whole on its spoken word (never a rolling number).

  TRUE SCALE  1 block = $1 billion. The six towers of Reality Labs' yearly operating losses 2020-2025 hold 83.575
              blocks at their exact heights (6.623, 10.193, 13.717, 16.120, 17.729, 19.193); a cyan column of 2.207
              blocks is its 2025 revenue; Meta's 2025 net income is a green wall of 60.458 blocks (five wide) beside a
              red wall of the 19.193-block 2025 loss, and a dashed wall the same size for 2026 ('similar to 2025').
  Layout (x right, y down, world px; the grid is global, every block sits on a grid cell):
      A   HOOK     question, $83.6 BILLION, a clay headset model; then $19.2B IN 2025 ALONE      (x 0,    y -3400..900)    1-2, 14
      C   TOWERS   six yearly towers, the reference photo (rename), the total, the revenue column (x 0,    y 3100..8700)    3-7
      D1  BILL     WHO COVERS THE BILL?, three app slabs, ADS                                    (x 6200, y -3300..700)    8-9
      D2  WALLS    green 60.458 vs red 19.193, the dashed 2026 wall                              (x 6200, y 1500..5100)    10-11
      E   LESSON   ONLY A CASH MACHINE PAYS FOR BETS THIS BIG; a small test block                 (x 6200, y 5700..9300)    12-13
Camera: A (frame 0) -> down to C, along the towers left to right -> pull back -> push in on 2025 -> whip up-right to
D1 -> down to D2 -> E -> a pull-back over the whole viewport and back into A; the last 0.5 s hold it frame by frame
(handheld wobble cancelled), so the last frame is the first.
"""
import math
import pathlib
import sys

import numpy as np
import skia
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "_kit"))                                    # films/_kit
sys.path.insert(0, str(HERE))                                                    # facts.py, make_board.py
import kit                                                                       # noqa: E402
import facts as F                                                                # noqa: E402
import make_board as BOARD                                                       # noqa: E402
from kit import Timing                                                           # noqa: E402
from engine import (SAMPLING, Film, Item, ease_in_out, ease_out_cubic, paint, ramp)  # noqa: E402

# ------------------------------------------------------------------ the look
BG = (24, 25, 28)
DIM = (6, 7, 9)
WHITE = (236, 238, 242)
MUTE = (150, 157, 168)
ORANGE = (255, 152, 46)            # the selection colour: the film's one accent
RED = (244, 96, 80)                # loss (type)
GREEN = (104, 218, 138)            # profit (type)
CYAN = (104, 204, 240)             # revenue (type)
SHADOW = (4, 5, 7)
GRID_MIN = (58, 61, 67)
GRID_MAJ = (78, 82, 90)
AXIS_X = (186, 72, 70)
AXIS_Y = (112, 170, 70)

# block palettes: top, left face, right face, seam
P_LOSS = ((244, 116, 98), (212, 76, 62), (152, 46, 38), (96, 26, 22))
P_PROFIT = ((146, 228, 166), (82, 186, 114), (46, 130, 78), (26, 80, 46))
P_REV = ((146, 216, 242), (74, 166, 208), (42, 114, 156), (24, 70, 100))
P_CLAY = ((206, 208, 212), (168, 171, 177), (120, 123, 130), (82, 84, 90))

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.085, 0.632
LEFT_F, RIGHT_F = 0.068, 0.865
A_ = 170.0                         # block edge, world px
W2 = A_ * math.cos(math.radians(30))
H2 = A_ * 0.5
X1, X2 = 0.0, 6800.0
DUR = 45.0


def cell_xy(i, j):
    """Board point of the floor centre of grid cell (i, j)."""
    return (i - j) * W2, (i + j + 1) * H2


def cell_of(x, y):
    """The grid cell whose floor centre is nearest (x, y) (on the same diagonal parity)."""
    u, v = (x / W2 + y / H2 - 1) / 2, (y / H2 - x / W2 - 1) / 2
    return int(round(u)), int(round(v))


# ------------------------------------------------------------------ font metrics and drawing helpers
_TF = {}


def tf(font):
    if font not in _TF:
        _TF[font] = skia.Typeface.MakeFromFile(str(HERE / "fonts" / f"{font}.ttf"))
    return _TF[font]


def mw(text, size, font, track=0.0):
    f = skia.Font(tf(font), size)
    return sum(f.getWidths(f.textToGlyphs(text))) + track * size * max(0, len(text) - 1)


def dtext(c, res, text, x, y, size, font, p, track=0.0, align="left"):
    total = mw(text, size, font, track)
    x0 = x - total / 2 if align == "center" else x - total if align == "right" else x
    f = res.font(font, size)
    if track == 0.0:
        c.drawString(text, x0, y, f, p)
    else:
        widths = f.getWidths(f.textToGlyphs(text))
        cx_ = x0
        for i, ch in enumerate(text):
            c.drawString(ch, cx_, y, f, p)
            cx_ += widths[i] + track * size
    return total


def fit(text, width, font, track=0.0, cap=None):
    s = width / max(1e-6, mw(text, 1000, font, track)) * 1000
    return min(s, cap) if cap else s


def load_img(res, key, path, side):
    if key not in res.imgs:
        im = Image.open(path).convert("RGBA")
        if max(im.size) > side:
            im.thumbnail((side, side), Image.LANCZOS)
        arr = np.ascontiguousarray(np.asarray(im))
        res.imgs[key] = skia.Image.fromarray(arr, colorType=skia.ColorType.kRGBA_8888_ColorType,
                                             alphaType=skia.AlphaType.kUnpremul_AlphaType).withDefaultMipmaps()
    return res.imgs[key]


def tex(res, name, full):
    side = int(min(full, max(48, full * res.scale / 0.28)))
    return load_img(res, f"{name}_{side}", res.prep / f"{name}.png", side)


def tile_rect(c, img, rect, tw_, p=None, ox=0.0, oy=0.0, pad=0.5):
    """Cover rect with copies of img, each tw_ world px wide (drawImageRect tiles, never an image shader)."""
    th_ = tw_ * img.height() / img.width()
    if p is None:
        p = skia.Paint()
    p.setAntiAlias(False)
    x0 = math.floor((rect.left() - ox) / tw_) * tw_ + ox
    y0 = math.floor((rect.top() - oy) / th_) * th_ + oy
    y = y0
    while y < rect.bottom():
        x = x0
        while x < rect.right():
            c.drawImageRect(img, skia.Rect.MakeXYWH(x, y, tw_ + pad, th_ + pad), SAMPLING, p)
            x += tw_
        y += th_


def col(c, a=255):
    return skia.Color(int(c[0]), int(c[1]), int(c[2]), int(max(0, min(255, a))))


def lin(x0, y0, x1, y1, cols, pos=None):
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(x0, y0), skia.Point(x1, y1)],
                                               [col(c[:3], c[3] if len(c) == 4 else 255) for c in cols], pos))
    return p


def rad(x, y, r, cols, pos=None):
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeRadial(skia.Point(x, y), max(1.0, r),
                                               [col(c[:3], c[3] if len(c) == 4 else 255) for c in cols], pos))
    return p


def bump(t, t0, rise=0.06, decay=0.5):
    if t < t0:
        return 0.0
    if t < t0 + rise:
        return (t - t0) / rise
    return max(0.0, 1 - (t - t0 - rise) / decay)


def alpha_layer(a):
    p = skia.Paint()
    p.setAlphaf(max(0.0, min(1.0, a)))
    return p


def poly(pts):
    p = skia.Path()
    p.moveTo(*pts[0])
    for q in pts[1:]:
        p.lineTo(*q)
    p.close()
    return p


def soft_shadow(c, res, r, a, rgb=SHADOW, grow=0.12):
    p = skia.Paint(AntiAlias=True)
    p.setAlphaf(max(0.0, min(1.0, a)))
    p.setColorFilter(skia.ColorFilters.Blend(col(rgb), skia.BlendMode.kSrcIn))
    g = max(r.width(), r.height()) * grow
    c.drawImageRect(tex(res, "rshadow", 256), r.makeOutset(g * 0.6, g), SAMPLING, p)


class It(Item):
    """Item with an AWAY window: away = (t_leave, t_back) fades it out from t_leave and back in from t_back."""
    away = None

    def fade(self, t):
        k = 1.0 if self.t_out is None else 1 - ramp(t, self.t_out, 0.3)
        if self.away:
            t0, t1 = self.away
            if t >= t0:
                k *= ramp(t, t1, 0.3) if (t1 is not None and t >= t1) else 1 - ramp(t, t0, 0.3)
        return k

    def visible(self, t):
        return t >= self.t_in - 0.01 and (self.t_out is None or t < self.t_out + 0.35)

    def appear(self, t, dur=0.22):
        return 1.0 if self.t_in <= -1.0 else ramp(t, self.t_in, dur)


# ------------------------------------------------------------------ the ground plane, the light, the grade
def floor_base(c, res, v):
    c.drawRect(v, paint(BG, 1.0))
    tile_rect(c, tex(res, "floor", 1024), v, BOARD.FLOOR_W, None, pad=2.5 / max(1e-6, res.screen_scale))


class Floor(Item):
    """The ground plane: graphite, the isometric grid (minor every block, major every five), the two axis lines."""
    z = -100

    def __init__(self):
        super().__init__(-5.0, None, None, False)

    def draw(self, c, res, t):
        v = res.view
        floor_base(c, res, v)
        corners = [(v.left(), v.top()), (v.right(), v.top()), (v.left(), v.bottom()), (v.right(), v.bottom())]
        us = [(x / W2 + y / H2) / 2 for x, y in corners]
        vs = [(y / H2 - x / W2) / 2 for x, y in corners]
        u0, u1, v0, v1 = math.floor(min(us)), math.ceil(max(us)), math.floor(min(vs)), math.ceil(max(vs))
        px = W2 * res.screen_scale * 3840 / 1080 / 3.555        # minor spacing in output px (about)
        minor_a = max(0.0, min(1.0, (px - 5.0) / 10.0))
        sw = max(1.2, 1.1 / max(1e-6, res.screen_scale))
        pm = paint(GRID_MIN, 0.55 * minor_a, stroke=sw)
        pM = paint(GRID_MAJ, 0.75, stroke=sw * 1.8)

        def P(u, vv):
            return (u - vv) * W2, (u + vv) * H2
        for U in range(u0, u1 + 1):
            if U % 5 and minor_a <= 0.01:
                continue
            a_, b_ = P(U, v0), P(U, v1)
            c.drawLine(a_[0], a_[1], b_[0], b_[1], pm if U % 5 else pM)
        for V in range(v0, v1 + 1):
            if V % 5 and minor_a <= 0.01:
                continue
            a_, b_ = P(u0, V), P(u1, V)
            c.drawLine(a_[0], a_[1], b_[0], b_[1], pm if V % 5 else pM)
        # the axis lines through the world origin (u = 0: the green Y axis, v = 0: the red X axis)
        for (U, V, rgb) in ((None, 0, AXIS_X), (0, None, AXIS_Y)):
            if V is not None:
                a_, b_ = P(u0, V), P(u1, V)
            else:
                a_, b_ = P(U, v0), P(U, v1)
            c.drawLine(a_[0], a_[1], b_[0], b_[1], paint(rgb, 0.55, stroke=sw * 2.6))


class Pools(Item):
    """Soft cool pools of viewport light on the floor (added light), one per cluster."""
    z = -90

    def __init__(self, pools):
        super().__init__(-5.0, None, None, False)
        self.pools = pools

    def draw(self, c, res, t):
        v = res.view
        for (x, y, r) in self.pools:
            if x + r < v.left() or x - r > v.right() or y + r < v.top() or y - r > v.bottom():
                continue
            p = rad(x, y, r, [(190, 210, 255, 30), (170, 190, 240, 12), (160, 180, 230, 0)], [0.0, 0.55, 1.0])
            p.setBlendMode(skia.BlendMode.kPlus)
            c.drawCircle(x, y, r, p)


class Grade(Item):
    """A grade over everything: the pools of light, the viewport between them darker (multiply)."""
    z = 88

    def __init__(self, pools):
        super().__init__(-5.0, None, None, False)
        self.pools = pools

    def draw(self, c, res, t):
        v = res.view
        lp_ = skia.Paint()
        lp_.setBlendMode(skia.BlendMode.kMultiply)
        c.saveLayer(v, lp_)
        base = (150, 152, 160)
        c.drawRect(v, paint(base, 1.0))
        for (x, y, r) in self.pools:
            if x + r < v.left() or x - r > v.right() or y + r < v.top() or y - r > v.bottom():
                continue
            p = rad(x, y, r, [(255, 255, 255), (255, 255, 255), base], [0.0, 0.58, 1.0])
            p.setBlendMode(skia.BlendMode.kLighten)
            c.drawCircle(x, y, r, p)
        c.restore()


# ------------------------------------------------------------------ type
KIND = {
    "white": dict(fill=WHITE, halo=0.75),
    "mute": dict(fill=MUTE, halo=0.75),
    "orange": dict(fill=ORANGE, halo=0.75),
    "red": dict(fill=RED, halo=0.75),
    "green": dict(fill=GREEN, halo=0.75),
    "cyan": dict(fill=CYAN, halo=0.75),
}


def draw_row(c, res, row, x, y, a, t):
    """One line of type: fill and a soft dark halo under it. t (lands): before it, ph=True draws a dashed blank where
    the figure goes; never a rolling number. Rows land whole; t_off fades a row out."""
    text, size, font = row["text"], row["size"], row.get("font", "lab")
    track = row.get("track", 0.02)
    align = row.get("align", "left")
    if row.get("max_w"):
        size = min(size, fit(text, row["max_w"], font, track))
    st = KIND[row.get("kind", "white")]
    rgb = row.get("rgb") or st["fill"]
    tl = row.get("t")
    w = mw(text, size, font, track)
    x0 = x - w / 2 if align == "center" else x - w if align == "right" else x
    if row.get("t_off") is not None and t >= row["t_off"] + 0.3:
        return
    if tl is not None and t < tl:
        if row.get("ph"):
            gp = paint(MUTE, 0.5 * a, stroke=max(5.0, size * 0.035))
            gp.setPathEffect(skia.DashPathEffect.Make([size * 0.16, size * 0.10], 0.0))
            c.drawLine(x0, y + size * 0.04, x0 + w, y + size * 0.04, gp)
        return
    u = 1.0 if tl is None else ease_out_cubic(ramp(t, tl, 0.13))
    if row.get("t_off") is not None:
        u *= 1 - ramp(t, row["t_off"], 0.25)
    aa = a * u
    if aa <= 0.01:
        return
    s = size * (1 + 0.06 * (1 - u))
    yy = y + (s - size) * 0.2
    if st["halo"]:
        dtext(c, res, text, x, yy + s * 0.03, s, font, paint((2, 3, 5), st["halo"] * aa, blur=max(3.0, s * 0.08)),
              track, align)
    if row.get("glow"):
        gp = paint(rgb, 0.45 * aa * row["glow"], blur=max(4.0, s * 0.07))
        dtext(c, res, text, x, yy, s, font, gp, track, align)
    dtext(c, res, text, x, yy, s, font, paint(rgb, 0.98 * aa), track, align)
    if row.get("strike") is not None and t >= row["strike"]:      # a struck-through word (the old name)
        k = ease_in_out(ramp(t, row["strike"], 0.3))
        ym = yy - s * 0.34
        c.drawLine(x0 - s * 0.05, ym, x0 - s * 0.05 + (w + s * 0.1) * k, ym, paint(ORANGE, 0.95 * aa, stroke=s * 0.08))


class Words(It):
    """Rows of type. (x, y) = the anchor; rows: dict(text, dy, size, font, kind, t, ph, max_w, dx, align, t_off, glow)."""
    z = 70

    def __init__(self, x, y, rows, t_in=-5.0, away=None, t_out=None, w=3400.0, z=None):
        super().__init__(t_in, t_out, z, False)
        self.x, self.y, self.rows, self.away, self.w = x, y, list(rows), away, w

    def bounds(self, res):
        dys = [r["dy"] for r in self.rows] or [0.0]
        dxs = [r.get("dx", 0.0) for r in self.rows] or [0.0]
        return skia.Rect.MakeLTRB(self.x + min(dxs) - self.w - 600, self.y + min(dys) - 1400,
                                  self.x + max(dxs) + self.w + 600, self.y + max(dys) + 500)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.2)
        if a <= 0.01:
            return
        for row in self.rows:
            draw_row(c, res, dict(row, align=row.get("align", "left")), self.x + row.get("dx", 0.0), self.y + row["dy"],
                     a, t)


class Flash(It):
    """A brief bright flare over a figure already on screen."""
    z = 72

    def __init__(self, x, y, text, size, times, rgb=(255, 214, 190), font="fig", track=0.0, z=None, align="left"):
        super().__init__(-5.0, None, z, False)
        self.x, self.y, self.text, self.size, self.times, self.rgb, self.font, self.track = x, y, text, size, times, \
            rgb, font, track
        self.align = align

    def bounds(self, res):
        w = mw(self.text, self.size, self.font, self.track)
        return skia.Rect.MakeLTRB(self.x - w - 300, self.y - self.size, self.x + w + 300, self.y + 300)

    def draw(self, c, res, t):
        k = max([bump(t, tt, 0.06, 0.7) for tt in self.times] + [0.0])
        if k <= 0.01:
            return
        p = paint(self.rgb, 0.5 * k, blur=self.size * 0.07)
        p.setBlendMode(skia.BlendMode.kPlus)
        dtext(c, res, self.text, self.x, self.y, self.size, self.font, p, self.track, self.align)


# ------------------------------------------------------------------ voxels
def column_pts(x, y, z0, z1):
    """The iso points of a column standing on the floor centre (x, y), from height z0 to z1 (blocks)."""
    y0, y1 = y - z0 * A_, y - z1 * A_
    L0, F0, R0 = (x - W2, y0), (x, y0 + H2), (x + W2, y0)
    L1, F1, R1, B1 = (x - W2, y1), (x, y1 + H2), (x + W2, y1), (x, y1 - H2)
    return L0, F0, R0, L1, F1, R1, B1


def draw_column(c, x, y, z0, z1, pal, a=1.0, seams=True, grad=True):
    """A stack of blocks from z0 to z1: left face, right face (each one path), seams at whole blocks, the top."""
    if z1 - z0 <= 1e-4 or a <= 0.01:
        return
    L0, F0, R0, L1, F1, R1, B1 = column_pts(x, y, z0, z1)
    top, lf, rf, sm = pal
    pl = paint(lf, a)
    pr = paint(rf, a)
    c.drawPath(poly([L0, F0, F1, L1]), pl)
    c.drawPath(poly([F0, R0, R1, F1]), pr)
    if grad:                                       # a little ambient occlusion near the floor
        g = lin(0, F0[1], 0, F0[1] - min(2.0, z1 - z0) * A_, [(0, 0, 0, int(70 * a)), (0, 0, 0, 0)])
        c.drawPath(poly([L0, F0, R0, R1, F1, L1]), g)
    if seams:
        sp = paint(sm, 0.75 * a, stroke=max(3.0, A_ * 0.022))
        k = math.floor(z0) + 1
        while k < z1 - 1e-3:
            yk = y - k * A_
            c.drawLine(x - W2, yk, x, yk + H2, sp)
            c.drawLine(x, yk + H2, x + W2, yk, sp)
            k += 1
    c.drawPath(poly([L1, B1, R1, F1]), paint(top, a))
    ep = paint((255, 255, 255), 0.22 * a, stroke=max(2.5, A_ * 0.018))     # the lit top edges
    c.drawLine(L1[0], L1[1], B1[0], B1[1], ep)
    c.drawLine(B1[0], B1[1], R1[0], R1[1], ep)
    c.drawLine(F1[0], F1[1], F0[0], F0[1], paint(sm, 0.55 * a, stroke=max(2.5, A_ * 0.018)))


def column_outline(x, y, z0, z1):
    L0, F0, R0, L1, F1, R1, B1 = column_pts(x, y, z0, z1)
    return poly([L0, F0, R0, R1, B1, L1])


def ghost_column(c, x, y, z0, z1, a=1.0, rgb=(176, 184, 196), dash=True, fill=0.06, width=None):
    """Geometry not built yet: a faint fill and a dashed wireframe (its hidden back edges too)."""
    if a <= 0.01 or z1 <= z0:
        return
    L0, F0, R0, L1, F1, R1, B1 = column_pts(x, y, z0, z1)
    B0 = (x, y - z0 * A_ - H2)
    c.drawPath(poly([L0, F0, R0, R1, B1, L1]), paint(rgb, fill * a))
    w = width or max(4.0, A_ * 0.035)
    p = paint(rgb, 0.8 * a, stroke=w)
    if dash:
        p.setPathEffect(skia.DashPathEffect.Make([A_ * 0.16, A_ * 0.10], 0.0))
    path = skia.Path()
    for (p0, p1) in ((L0, F0), (F0, R0), (L1, F1), (F1, R1), (R1, B1), (B1, L1), (L0, L1), (F0, F1), (R0, R1)):
        path.moveTo(*p0)
        path.lineTo(*p1)
    c.drawPath(path, p)
    hp = paint(rgb, 0.35 * a, stroke=w * 0.8)
    hp.setPathEffect(skia.DashPathEffect.Make([A_ * 0.08, A_ * 0.12], 0.0))
    hid = skia.Path()
    for (p0, p1) in ((L0, B0), (B0, R0), (B0, B1)):
        hid.moveTo(*p0)
        hid.lineTo(*p1)
    c.drawPath(hid, hp)


def footprint(c, x, y, n=1, a=1.0, rgb=(176, 184, 196)):
    """A dashed rhombus on the floor: where a column will stand."""
    p = paint(rgb, 0.75 * a, stroke=max(4.0, A_ * 0.09))
    p.setPathEffect(skia.DashPathEffect.Make([A_ * 0.14, A_ * 0.10], 0.0))
    c.drawPath(poly([(x - W2 * n, y), (x, y - H2 * n), (x + W2 * n, y), (x, y + H2 * n)]), p)


def blob_shadow(c, res, x, y, n=1.0, a=1.0):
    """The soft contact shadow of a column on the floor (light from the upper left: it falls right and down)."""
    p = skia.Paint(AntiAlias=True)
    p.setAlphaf(max(0.0, min(1.0, 0.55 * a)))
    c.drawImageRect(tex(res, "blob", 256), skia.Rect.MakeXYWH(x - W2 * 1.5 * n + W2 * 0.45, y - H2 * 1.5 * n + H2 * 0.45,
                                                            W2 * 3.0 * n, H2 * 3.0 * n), SAMPLING, p)


class Voxels(It):
    """Columns of blocks that build on cue. cols: dict(i, j, h (blocks, may end in a fraction), pal, times=[landing
    time of each block, bottom up], ghost_t (dashed wireframe of the full height from then until built), fp (dashed
    footprint), sel (orange selection from t), flash=[t]). Drawn back to front; a block falls in over FALL s."""
    z = 40
    FALL = 0.14

    def __init__(self, cols, t_in=-5.0, t_out=None, away=None, sound=False, z=None):
        super().__init__(t_in, t_out, z, sound)
        self.cols = sorted(cols, key=lambda d: (d["i"] + d["j"], d["i"]))
        self.away = away
        pts = []
        for d in self.cols:
            x, y = cell_xy(d["i"], d["j"])
            d["x"], d["y"] = x, y
            pts += [(x - W2, y + H2), (x + W2, y - d["h"] * A_ - H2)]
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        self.box = skia.Rect.MakeLTRB(min(xs) - 500, min(ys) - 700, max(xs) + 500, max(ys) + 500)

    def bounds(self, res):
        return self.box

    def built(self, d, t):
        """(settled height, falling block (z0, z1, k) or None)."""
        h, times = d["h"], d.get("times") or []
        if not times:
            return h, None
        n_done = sum(1 for tb in times if t >= tb + self.FALL)
        settled = min(h, float(n_done))
        fall = None
        if n_done < len(times) and t >= times[n_done]:
            k = ramp(t, times[n_done], self.FALL)
            z0 = float(n_done)
            z1 = min(h, z0 + 1.0)
            fall = (z0, z1, k)
        return settled, fall

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.2)
        if a <= 0.01:
            return
        # shadows first, then the selection rims (behind everything), then the columns back to front
        for d in self.cols:
            h_s, fall = self.built(d, t)
            if h_s > 0 or fall:
                blob_shadow(c, res, d["x"], d["y"], 1.0, a * min(1.0, 0.4 + h_s / 3.0))
        for d in self.cols:
            if d.get("sel") is not None and t >= d["sel"]:
                h_s, _ = self.built(d, t)
                if h_s > 0:
                    k = ease_out_cubic(ramp(t, d["sel"], 0.2))
                    sp = paint(ORANGE, 0.95 * a * k, stroke=A_ * 0.16)
                    sp.setStrokeJoin(skia.Paint.kRound_Join)
                    c.drawPath(column_outline(d["x"], d["y"], 0, h_s), sp)
                    gp = paint(ORANGE, 0.35 * a * k, stroke=A_ * 0.5, blur=A_ * 0.25)
                    c.drawPath(column_outline(d["x"], d["y"], 0, h_s), gp)
        for d in self.cols:
            x, y = d["x"], d["y"]
            h_s, fall = self.built(d, t)
            gt = d.get("ghost_t")
            if gt is not None and t >= gt and h_s < d["h"] - 1e-6:
                ga = a * ease_out_cubic(ramp(t, gt, 0.25)) * (1.0 if not d.get("ghost_off") else
                                                              1 - ramp(t, d["ghost_off"], 0.3))
                ghost_column(c, x, y, h_s, d["h"], ga)
            elif d.get("fp") and h_s <= 0 and not fall:
                footprint(c, x, y, 1, a * d.get("fp_a", 1.0))
            if h_s > 0:
                draw_column(c, x, y, 0, h_s, d["pal"], a)
            if fall:
                z0, z1, k = fall
                drop = (1 - k * k) * 1.6 * A_                           # gravity: slow, then fast
                al = a * min(1.0, 0.3 + 2.5 * k)
                c.save()
                c.translate(0, -drop)
                draw_column(c, x, y, z0, z1, d["pal"], al, grad=False)
                c.restore()
            for ft in d.get("flash", []):
                kf = bump(t, ft, 0.05, 0.6)
                if kf > 0.01 and h_s > 0:
                    fp_ = paint((255, 240, 220), 0.35 * kf * a)
                    fp_.setBlendMode(skia.BlendMode.kPlus)
                    c.drawPath(column_outline(x, y, 0, h_s), fp_)


def build_times(t0, t1, h):
    """Landing times of the ceil(h) blocks of a column, evenly from t0 to t1."""
    n = int(math.ceil(h - 1e-9))
    if n <= 1:
        return [t0]
    return [t0 + (t1 - t0) * k / (n - 1) for k in range(n)]


def top_y(i, j, h):
    """y of the back corner of a column's top face."""
    return cell_xy(i, j)[1] - h * A_ - H2


# ------------------------------------------------------------------ props
class Slab(It):
    """A flat clay tile, n x n cells, `h` blocks thick (the app slabs): pops up on t_in; selection rim from sel."""
    z = 38

    def __init__(self, i, j, n, h, t_in, sel=None, pal=P_CLAY, t_out=None, fp_t=None):
        super().__init__(t_in if fp_t is None else min(t_in, fp_t), t_out, None, True)
        self.i, self.j, self.n, self.h, self.sel, self.pal = i, j, n, h, sel, pal
        self.t_pop, self.fp_t = t_in, fp_t
        cx = sum(cell_xy(i + a, j + b)[0] for a in range(n) for b in range(n)) / n / n
        cy = sum(cell_xy(i + a, j + b)[1] for a in range(n) for b in range(n)) / n / n
        self.cx, self.cy = cx, cy

    def bounds(self, res):
        r = self.n * W2
        return skia.Rect.MakeLTRB(self.cx - r - 400, self.cy - self.n * H2 - self.h * A_ - 400, self.cx + r + 400,
                                  self.cy + self.n * H2 + 400)

    def cues(self):
        return [("pop", self.t_pop, 0.12, {})] if self.t_pop > 0 else []

    def draw(self, c, res, t):
        n, x, y = self.n, self.cx, self.cy
        if self.fp_t is not None and t < self.t_pop:
            footprint(c, x, y, n, self.fade(t) * ease_out_cubic(ramp(t, self.fp_t, 0.3)))
            return
        a = self.fade(t) * (1.0 if self.t_pop <= -1 else ramp(t, self.t_pop, 0.15))
        if a <= 0.01:
            return
        e = 1.0 if self.t_pop <= -1 else ease_out_cubic(ramp(t, self.t_pop, 0.25))
        hh = self.h * e
        sx, sy = W2 * n, H2 * n
        y1 = y - hh * A_
        L0, F0, R0 = (x - sx, y), (x, y + sy), (x + sx, y)
        L1, F1, R1, B1 = (x - sx, y1), (x, y1 + sy), (x + sx, y1), (x, y1 - sy)
        p = skia.Paint(AntiAlias=True)
        p.setAlphaf(0.5 * a)
        c.drawImageRect(tex(res, "blob", 256), skia.Rect.MakeXYWH(x - sx * 1.3 + 40, y - sy * 1.3 + 30, sx * 2.6,
                                                                  sy * 2.6), SAMPLING, p)
        if self.sel is not None and t >= self.sel:
            k = ease_out_cubic(ramp(t, self.sel, 0.2))
            sp = paint(ORANGE, 0.95 * a * k, stroke=A_ * 0.14)
            sp.setStrokeJoin(skia.Paint.kRound_Join)
            c.drawPath(poly([L0, F0, R0, R1, B1, L1]), sp)
        top, lf, rf, sm = self.pal
        c.drawPath(poly([L0, F0, F1, L1]), paint(lf, a))
        c.drawPath(poly([F0, R0, R1, F1]), paint(rf, a))
        c.drawPath(poly([L1, B1, R1, F1]), paint(top, a))
        # a screen inset on the top: a darker rhombus with a soft sheen (a phone-like tile; no logo)
        k_ = 0.78
        ins = poly([(x - sx * k_, y1), (x, y1 - sy * k_), (x + sx * k_, y1), (x, y1 + sy * k_)])
        c.drawPath(ins, paint((44, 47, 54), a))
        c.save()
        c.clipPath(ins, skia.ClipOp.kIntersect, True)
        c.drawRect(skia.Rect.MakeLTRB(x - sx, y1 - sy, x + sx, y1 + sy),
                   lin(x - sx, y1 - sy, x + sx * 0.2, y1 + sy * 0.4, [(255, 255, 255, int(46 * a)), (255, 255, 255, 0)]))
        c.restore()
        c.drawLine(L1[0], L1[1], B1[0], B1[1], paint((255, 255, 255), 0.25 * a, stroke=4.0))
        c.drawLine(B1[0], B1[1], R1[0], R1[1], paint((255, 255, 255), 0.25 * a, stroke=4.0))


class Headset(It):
    """A clay VR headset model (generic: no brand, no logo), selected in orange with a move gizmo: the visor is an
    extruded rounded block, a soft face pad, two small sensor dots, the head strap behind."""
    z = 45

    def __init__(self, x, y, s, t_in=-5.0, t_out=None):
        super().__init__(t_in, t_out, None, False)
        self.x, self.y, self.s = x, y, s

    def bounds(self, res):
        s = self.s
        return skia.Rect.MakeLTRB(self.x - s, self.y - s, self.x + s * 1.2, self.y + s)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.2)
        if a <= 0.01:
            return
        s, x, y = self.s, self.x, self.y
        w, h, r = s, 0.54 * s, 0.17 * s
        dx, dy = 0.20 * s, -0.115 * s                      # the depth direction (back, up-right)
        n = 16
        # the strap: an ellipse behind the visor, going back
        so = skia.Rect.MakeXYWH(x - 0.40 * w + dx * 2.3, y - 0.52 * h + dy * 2.3, 0.86 * w, 0.98 * h)
        c.drawOval(so.makeOffset(0.03 * s, 0.04 * s), paint(SHADOW, 0.5 * a, stroke=0.10 * s, blur=0.03 * s))
        c.drawOval(so, paint((62, 64, 71), a, stroke=0.10 * s))
        c.drawOval(so.makeInset(-0.035 * s, -0.035 * s), paint((120, 123, 130), 0.5 * a, stroke=0.012 * s))
        # the selection rim: the extrusion's outline, thick and orange, behind the fills
        rim = paint(ORANGE, 0.95 * a, stroke=0.05 * s)
        for k in (0, n):
            u = k / n
            rr = skia.Rect.MakeXYWH(x - w / 2 + dx * (1 - u), y - h / 2 + dy * (1 - u), w, h)
            c.drawRoundRect(rr, r, r, rim)
        c.drawPath(poly([(x - w / 2 + dx, y - h / 2 + dy + r), (x - w / 2, y - h / 2 + r),
                         (x + w / 2, y + h / 2 - r), (x + w / 2 + dx, y + h / 2 + dy - r)]), rim)
        # the visor body, back to front
        top, lf, rf, sm = P_CLAY
        for k in range(n + 1):
            u = k / n
            rr = skia.Rect.MakeXYWH(x - w / 2 + dx * (1 - u), y - h / 2 + dy * (1 - u), w, h)
            tone = tuple(int(rf[q] + (lf[q] - rf[q]) * 0.6 * u) for q in range(3))
            c.drawRoundRect(rr, r, r, paint(tone, a))
        front = skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h)
        c.drawRoundRect(front, r, r, paint(top, a))
        c.drawRoundRect(front, r, r, lin(x, y - h / 2, x, y + h / 2, [(255, 255, 255, int(40 * a)), (0, 0, 0, 0),
                                                                       (0, 0, 0, int(40 * a))]))
        inner = front.makeInset(0.06 * s, 0.06 * s)
        c.drawRoundRect(inner, r * 0.7, r * 0.7, paint((58, 61, 68), a))
        c.drawRoundRect(inner, r * 0.7, r * 0.7, lin(inner.left(), inner.top(), inner.right(), inner.bottom(),
                                                     [(255, 255, 255, int(60 * a)), (255, 255, 255, 0)], [0.0, 0.5]))
        for sx_ in (-0.3, 0.3):
            c.drawCircle(x + sx_ * w, y - 0.05 * h, 0.035 * s, paint((24, 26, 30), a))
            c.drawCircle(x + sx_ * w - 0.008 * s, y - 0.06 * h, 0.012 * s, paint((200, 210, 230), 0.6 * a))
        # the face pad under the visor's bottom edge
        c.drawRoundRect(skia.Rect.MakeXYWH(x - 0.42 * w, y + h / 2 - 0.02 * s, 0.84 * w, 0.07 * s), 0.03 * s, 0.03 * s,
                        paint((52, 54, 60), a))


def gizmo(c, x, y, L, a=1.0):
    """A move gizmo: red X, green Y and blue Z arrows from a white centre."""
    dirs = (((W2, H2), (232, 76, 70)), ((-W2, H2), (126, 206, 80)), ((0.0, -A_), (80, 140, 250)))
    for (vx, vy), rgb in dirs:
        n_ = math.hypot(vx, vy)
        ux, uy = vx / n_, vy / n_
        x1, y1 = x + ux * L, y + uy * L
        c.drawLine(x, y, x1, y1, paint(rgb, 0.95 * a, stroke=L * 0.05))
        hx, hy = -uy, ux
        hw, hl = L * 0.09, L * 0.22
        c.drawPath(poly([(x1 + ux * hl, y1 + uy * hl), (x1 + hx * hw, y1 + hy * hw), (x1 - hx * hw, y1 - hy * hw)]),
                   paint(rgb, 0.95 * a))
    c.drawCircle(x, y, L * 0.07, paint((245, 245, 245), 0.95 * a))


class Gizmo(It):
    z = 74

    def __init__(self, x, y, L, t_in, t_out=None):
        super().__init__(t_in, t_out, None, False)
        self.x, self.y, self.L = x, y, L

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 2 * self.L, self.y - 2 * self.L, self.x + 2 * self.L, self.y + 2 * self.L)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.2)
        if a > 0.01:
            gizmo(c, self.x, self.y, self.L, a)


class RefImage(It):
    """A reference-image plane in the viewport holding the one real photo: a thin frame, four orange corner handles
    (selected), a soft shadow."""
    z = 50

    def __init__(self, path, x, y, w, t_in, t_out=None):
        super().__init__(t_in, t_out, None, True)
        im = Image.open(path)
        self.path, self.x, self.y, self.w = path, x, y, w
        self.h = w * im.size[1] / im.size[0]

    def rect(self):
        return skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)

    def bounds(self, res):
        return self.rect().makeOutset(400, 400)

    def cues(self):
        return [("pop", self.t_in, 0.14, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.18)
        if a <= 0.01:
            return
        e = 1.0 if self.t_in <= -1 else ease_out_cubic(ramp(t, self.t_in, 0.3))
        r = self.rect()
        c.save()
        c.translate(r.centerX(), r.centerY())
        sc = 0.94 + 0.06 * e
        c.scale(sc, sc)
        c.translate(-r.centerX(), -r.centerY())
        soft_shadow(c, res, r.makeOffset(40, 50), 0.8 * a, grow=0.05)
        side = int(min(1024, max(256, self.w * res.scale * 1.4)))
        img = load_img(res, f"ref_{side}", self.path, side)
        p = skia.Paint(AntiAlias=True)
        p.setAlphaf(a)
        c.drawImageRect(img, r, SAMPLING, p)
        c.drawRect(r, paint((235, 238, 244), 0.9 * a, stroke=8.0))
        hs = 60.0
        for (cx_, cy_) in ((r.left(), r.top()), (r.right(), r.top()), (r.left(), r.bottom()), (r.right(), r.bottom())):
            c.drawRect(skia.Rect.MakeXYWH(cx_ - hs / 2, cy_ - hs / 2, hs, hs), paint(ORANGE, a))
        c.restore()


class Stream(It):
    """A dashed flow line that draws on from a to b and then keeps moving (money flowing): pts in world px."""
    z = 36

    def __init__(self, pts, t_in, dur=0.6, rgb=GREEN, width=26.0, t_out=None, speed=900.0):
        super().__init__(t_in, t_out, None, False)
        self.pts, self.dur, self.rgb, self.width, self.speed = pts, dur, rgb, width, speed
        self.path = skia.Path()
        self.path.moveTo(*pts[0])
        if len(pts) == 3:
            self.path.quadTo(*pts[1], *pts[2])
        else:
            for q in pts[1:]:
                self.path.lineTo(*q)
        self.L = skia.PathMeasure(self.path, False).getLength()

    def bounds(self, res):
        return self.path.computeTightBounds().makeOutset(300, 300)

    def draw(self, c, res, t):
        a = self.fade(t) * (1.0 if t >= self.t_in else 0.0)
        if a <= 0.01:
            return
        k = ease_in_out(ramp(t, self.t_in, self.dur))
        seg = skia.Path()
        skia.PathMeasure(self.path, False).getSegment(0, self.L * k, seg, True)
        c.drawPath(seg, paint((2, 3, 5), 0.5 * a, stroke=self.width * 1.8, blur=self.width * 0.6))
        p = paint(self.rgb, 0.85 * a, stroke=self.width)
        p.setPathEffect(skia.DashPathEffect.Make([self.width * 2.2, self.width * 1.6],
                                                 -((t - self.t_in) * self.speed) % (self.width * 3.8)))
        c.drawPath(seg, p)


class Bracket(It):
    """A thin dimension line with end ticks (a viewport measurement) that draws on: from (x0, y) to (x1, y)."""
    z = 66

    def __init__(self, x0, x1, y, t_in, rgb=ORANGE, width=14.0, tick=90.0, t_out=None, dur=0.4):
        super().__init__(t_in, t_out, None, True)
        self.x0, self.x1, self.y, self.rgb, self.width, self.tick, self.dur = x0, x1, y, rgb, width, tick, dur

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.y - 300, self.x1 + 300, self.y + 300)

    def cues(self):
        return [("marker", self.t_in, 0.1, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        a = self.fade(t) * (1.0 if t >= self.t_in else 0.0)
        if a <= 0.01:
            return
        k = ease_in_out(ramp(t, self.t_in, self.dur))
        xm = (self.x0 + self.x1) / 2
        half = (self.x1 - self.x0) / 2 * k
        p = paint(self.rgb, 0.95 * a, stroke=self.width)
        c.drawLine(xm - half, self.y, xm + half, self.y, p)
        for xx in (xm - half, xm + half):
            c.drawLine(xx, self.y - self.tick / 2, xx, self.y + self.tick / 2, p)


# ------------------------------------------------------------------ the frame's own bands
class Band(Item):
    """Bottom: from y down, the floor in deep shade (opaque: nothing behind the captions). Top: a soft shade (the
    player's icons)."""
    z = 95

    def __init__(self, y, top, soft=0.022):
        super().__init__(-5.0, None, None, False)
        self.y, self.top, self.soft = y, top, soft

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, Hh = size.width(), size.height()
        m = c.getTotalMatrix()
        c.save()
        c.resetMatrix()
        if self.top:
            y0, y1 = Hh * (self.y + self.soft / 2), Hh * (self.y - self.soft / 2)
            r = skia.Rect.MakeLTRB(0, 0, W, y0)
        else:
            y0, y1 = Hh * (self.y - self.soft / 2), Hh * (self.y + self.soft / 2)
            r = skia.Rect.MakeLTRB(0, y0, W, Hh)
        c.saveLayer(r, None)
        if not self.top:
            c.drawRect(r, paint(BG, 1.0))
            c.save()
            c.clipRect(r)
            c.setMatrix(m)
            floor_base(c, res, res.view)
            c.restore()
            c.drawRect(r, lin(0, y0, 0, Hh, [(4, 5, 7, 214), (4, 5, 7, 232), (2, 3, 4, 244)], [0.0, 0.3, 1.0]))
        else:
            c.drawRect(r, lin(0, 0, 0, y0, [(3, 4, 6, 190), (4, 5, 7, 100)]))
        mk = lin(0, y0, 0, y1, [(0, 0, 0, 0), (0, 0, 0, 255)])
        mk.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(skia.Rect.MakeLTRB(0, min(y0, y1), W, max(y0, y1)), mk)
        c.restore()
        c.restore()


class Disclaimer(Item):
    """The fixed lines just under the scene, all film long."""
    z = 97

    def __init__(self, lines, frac_y=0.684, size_frac=0.0145, gap=0.022):
        super().__init__(-5.0, None, None, False)
        self.lines, self.fy, self.fs, self.gap = lines, frac_y, size_frac, gap

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, Hh = size.width(), size.height()
        c.save()
        c.resetMatrix()
        fs = min([Hh * self.fs] + [fit(s, 0.76 * W, "mono", 0.0) for s in self.lines])
        for i, s in enumerate(self.lines):
            x, y = 0.465 * W, Hh * (self.fy + i * self.gap)
            dtext(c, res, s, x, y, fs, "mono", paint((0, 0, 0), 0.6, blur=fs * 0.25), 0.0, "center")
            dtext(c, res, s, x, y, fs, "mono", paint((222, 226, 234), 0.95), 0.0, "center")
        c.restore()


# ------------------------------------------------------------------ the film
def build_film(doc):
    global DUR
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    DUR = dur
    BOARD.make()
    look = dict(board="charcoal.png", bg=BG, grade=(0.99, 1.0, 1.02), grain=0.018, glow=0.16, vignette=0.42,
                curve=0.12, dim=DIM)
    film = Film(dur, fps=30, look=look)
    kit.use_look("charcoal")
    film.fade_in, film.fade_out = 0.0, 0.0                       # the last frame IS the first frame
    film.room_tone = []
    add = film.add
    film._frames = []

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.40, zmax=1.4, radius=None, anchor="center"):
        zw, zh = (RIGHT_F - LEFT_F) * FW / (x1 - x0), (BOT_F - TOP_F) * FH / (y1 - y0)
        z = min(zmax, zw, zh) * k
        if anchor == "top":                                  # the box's top on the top margin (nothing above peeks in)
            y1 = y0 + (BOT_F - TOP_F) * FH / z
        film._frames.append((round(t, 2), round(zw, 3), round(zh, 3)))
        cx = (x0 + x1) / 2 + (0.5 - (LEFT_F + RIGHT_F) / 2) * FW / z
        cy = (y0 + y1) / 2 + (0.5 - (TOP_F + BOT_F) / 2) * FH / z
        film.cam(t, cx, cy, z, rot)
        lx, ly = light or ((x0 + x1) / 2, (y0 + y1) / 2)
        film.focus(t, lx, ly, radius or 0.80 * FH / z, strength)
        return z

    def sh(b, dx=0.0, dy=0.0):
        return (b[0] + dx, b[1] + dy, b[2] + dx, b[3] + dy)

    # ------------------------------------------------------------ word times
    t1_83, t1_meta, t1_since = W(1, "Eighty-three"), W(1, "Meta's"), W(1, "since")
    t2_19, t2_alone = W(2, "Nineteen"), W(2, "alone")
    t3_reality, t3_lost, t3_six = W(3, "Reality"), W(3, "lost"), W(3, "six")
    t4_fb, t4_ren, t4_meta, t4_bet = W(4, "Facebook"), W(4, "renamed"), W(4, "Meta"), W(4, "betting")
    t5_losses, t5_grew, t5_every, t5_year = W(5, "losses"), W(5, "grew"), W(5, "every"), W(5, "year")
    t6_block, t6_billion, t6_stack, t6_83 = W(6, "block"), W(6, "billion"), W(6, "stack"), W(6, "eighty-three")
    t7_rev, t7_just, t7_two = W(7, "revenue"), W(7, "Just"), W(7, "two")
    t8_who, t8_pays = W(8, "who"), W(8, "pays")
    t9_ads, t9_fb, t9_ig, t9_wa = W(9, "Ads"), W(9, "Facebook"), W(9, "Instagram"), W(9, "WhatsApp")
    t10_60, t10_profit = W(10, "sixty"), W(10, "profit")
    t11_exp, t11_sim, t11_26 = W(11, "expects"), W(11, "similar"), W(11, "twenty")
    t12_cash, t12_afford = W(12, "cash"), W(12, "afford")
    t13_test, t13_small = W(13, "test"), W(13, "small")
    t14_meta, t14_cost = W(14, "metaverse"), W(14, "cost")

    # ============================================================ the world
    board = Floor()
    film.items[film.items.index(film.board)] = board
    film.board = board
    clusters = {}

    # ============================================================ A HOOK (frame 0; lines 1-2; the loop)
    QX = X1 - 1660.0
    q_size = min(560.0, min(fit(s, 3300.0, "fig", 0.0) for s in F.Q_TXT))
    QY = -3050.0
    QL = q_size * 1.02
    q_rows = [dict(text=s, dy=QY + k * QL, size=q_size, font="fig", kind="orange" if k == len(F.Q_TXT) - 1 else "white",
                   track=0.0) for k, s in enumerate(F.Q_TXT)]
    NUM_Y = QY + (len(F.Q_TXT) - 1) * QL + 1110.0
    big = min(1000.0, fit(F.HOOK_BIG, 2900.0, "fig", 0.0))
    UNIT_Y = NUM_Y + 560.0
    u_size = 440.0
    KICK_Y = UNIT_Y + 360.0
    add(Words(QX, 0.0, q_rows + [
        dict(text=F.HOOK_BIG, dy=NUM_Y, size=big, font="fig", kind="red", track=0.0, glow=0.5),
        dict(text=F.HOOK_UNIT, dy=UNIT_Y, size=u_size, font="fig", kind="white", track=0.02),
        dict(text=F.HOOK_KICK, dy=KICK_Y, size=200.0, font="lab", kind="mute", track=0.04, max_w=3320.0),
    ], w=3400.0))
    add(Flash(QX, NUM_Y, F.HOOK_BIG, big, (t1_83 - 0.03,)))
    # line 2: $19.2B IN 2025 ALONE lands under the kicker; it leaves before the loop
    h25 = F.HOOK_25.split(" IN ")
    Y25 = KICK_Y + 420.0
    w19 = mw(h25[0], 330.0, "fig")
    rows25 = [dict(text=h25[0], dy=Y25, size=330.0, font="fig", kind="red", track=0.0, t=t2_19 - 0.03, ph=True,
                   glow=0.3),
              dict(text="IN " + h25[1], dy=Y25, size=210.0, font="lab", kind="white", track=0.04, dx=w19 + 110.0,
                   t=t2_19 + 0.1)]
    w25 = Words(QX, 0.0, rows25, w=3400.0)
    add(w25)
    # the clay headset model, right of BILLION
    hs_s = 860.0
    unit_w = mw(F.HOOK_UNIT, u_size, "fig", 0.02)
    hs_x, hs_y = (QX + unit_w + 150.0 + X1 + 1720.0) / 2 - 0.15 * hs_s, UNIT_Y - 0.30 * u_size + 40.0
    assert hs_x + 0.97 * hs_s < X1 + 1760.0, ("headset too far right", hs_x)
    add(Headset(hs_x, hs_y, hs_s))
    bA = (X1 - 1750.0, QY - q_size * 0.76 - 90.0, X1 + 1750.0, KICK_Y + 110.0)
    clusters["A"] = bA

    # ============================================================ C THE TOWERS (lines 3-7)
    I0, J0 = 41, 51                                            # the 2020 tower's cell; then every 2nd cell along (1, -1)
    TW = [(I0 + 2 * k, J0 - 2 * k) for k in range(6)]
    YF = cell_xy(*TW[0])[1]
    TX = [cell_xy(*ij)[0] for ij in TW]
    assert all(abs(cell_xy(*ij)[1] - YF) < 1e-6 for ij in TW)
    hts = [float(F.TOWERS[y]) for y in F.YEARS]
    b5 = [t5_losses - 0.05, t5_grew - 0.05, t5_every - 0.05, t5_year - 0.05]
    b5_len = max(0.28, min(0.5, (t5_year - t5_losses) / 3))
    win = [(t3_reality, t3_six + 0.2), (t4_fb, t4_meta + 0.25)] + [(b, b + b5_len) for b in b5]
    t_old = L(7) - 0.05                                        # 2020-2022 labels step aside for the push-in on 2025 ...
    t_back = None                                              # ... and come back for the wide shot (set below)
    tower_cols = []
    for k, (ij, h, (w0, w1)) in enumerate(zip(TW, hts, win)):
        tower_cols.append(dict(i=ij[0], j=ij[1], h=h, pal=P_LOSS, times=build_times(w0, w1, h), fp=True,
                               flash=[t6_83 + 0.03 * k]))
    tower_cols[5]["flash"] = [t5_year + b5_len + 0.05, t6_83 + 0.15]
    tower_cols[5]["sel"] = t7_rev - 0.1
    RV = (TW[5][0] + 1, TW[5][1] - 1)                          # the 2025 revenue column, right beside the 2025 tower
    rev_h = float(F.RL_REV_M[2025]) / 1000
    tower_cols.append(dict(i=RV[0], j=RV[1], h=rev_h, pal=P_REV, times=build_times(t7_two - 0.05, t7_two + 0.12, rev_h),
                           fp=False))
    add(Voxels(tower_cols))
    film.cue("ticks", t3_reality + 0.05, 0.08)
    film.cue("ticks", t4_fb + 0.05, 0.08)
    for b in b5:
        film.cue("tick", b + 0.05, 0.06)
    v_size, y_size = 300.0, 205.0
    YR_Y = YF + H2 + 330.0
    old_rows, new_rows = [], []
    for k, y in enumerate(F.YEARS):
        ty = top_y(*TW[k], hts[k])
        rows = [dict(text=F.B2[y], dy=ty - 95.0, size=v_size, font="fig", kind="white", track=0.0, dx=TX[k],
                     align="center", t=win[k][1] + 0.02, ph=True),
                dict(text=F.C_YEAR[y], dy=YR_Y, size=y_size, font="monob", kind="orange" if y == 2025 else "mute",
                     track=0.0, dx=TX[k], align="center", t=win[k][0])]
        (old_rows if k < 3 else new_rows).extend(rows)
    w_old = Words(0.0, 0.0, old_rows, w=2600.0)
    add(w_old)
    add(Words(0.0, 0.0, new_rows, w=2600.0))
    # under the field: what it is and the scale
    KEY_Y = YR_Y + 330.0
    w_key = Words(X1 - 1700.0, 0.0, [
        dict(text=F.C_HEAD + F.MID + F.C_SUB, dy=KEY_Y, size=210.0, font="lab", kind="white", track=0.03,
             max_w=3400.0, t=L(3) - 0.1),
        dict(text=F.C_KEY, dy=KEY_Y + 270.0, size=210.0, font="monob", kind="orange", track=0.0, t=L(3) + 0.15),
        dict(text=F.C_SRC, dy=KEY_Y + 490.0, size=140.0, font="mono", kind="mute", track=0.0, t=L(3) + 0.15),
    ], w=3600.0)
    add(w_key)
    # line 6: the total, top left (above the short towers)
    TOT_Y = YF - 3330.0
    tot_size = 700.0
    w_tot = Words(X1 - 1700.0, 0.0, [
        dict(text=F.C_TOTAL_SUB, dy=TOT_Y - tot_size * 0.74 - 120.0, size=170.0, font="monob", kind="white",
             track=0.0, t=t6_83 + 0.1),
        dict(text=F.C_TOTAL, dy=TOT_Y, size=tot_size, font="fig", kind="red", track=0.0, t=t6_83 - 0.03, glow=0.45),
        dict(text=F.C_TOTAL_UNIT, dy=TOT_Y + 380.0, size=300.0, font="fig", kind="white", track=0.02,
             t=t6_83 - 0.03),
    ], w=3600.0)
    add(w_tot)
    # line 4: the reference photo (the old name) and the rename, above the 2022-2024 footprints (built after it goes)
    ph_w = 1500.0
    ph_x, ph_y = TX[3] + 60.0, YF - 2350.0
    photo = add(RefImage(HERE / "assets" / "photos" / "P01_facebook_hq_sign_menlo_park.jpg", ph_x, ph_y, ph_w,
                         t4_fb - 0.15, t_out=L(5) - 0.1))
    pr = photo.rect()
    ren_x = pr.left()
    add(Words(ren_x, 0.0, [
        dict(text=F.C_REN_OLD, dy=pr.bottom() + 330.0, size=300.0, font="fig", kind="white", track=0.0,
             t=t4_fb - 0.1, strike=t4_ren - 0.02),
        dict(text=F.C_REN_NEW, dy=pr.bottom() + 650.0, size=300.0, font="fig", kind="orange", track=0.0,
             t=t4_meta - 0.03),
        dict(text=F.C_REN_DATE, dy=pr.bottom() + 890.0, size=180.0, font="monob", kind="white", track=0.0,
             t=t4_ren),
        dict(text=F.C_PHOTO_CR.split(F.MID)[0], dy=pr.bottom() + 1080.0, size=100.0, font="mono", kind="mute",
             track=0.0, max_w=2050.0),
        dict(text=F.C_PHOTO_CR.split(F.MID)[1], dy=pr.bottom() + 1210.0, size=100.0, font="mono", kind="mute",
             track=0.0, max_w=2050.0),
    ], t_in=t4_fb - 0.15, t_out=L(5) - 0.1, w=2200.0))
    # line 7: revenue vs loss labels
    rx, _ = cell_xy(*RV)
    rv_top = top_y(*RV, rev_h)
    REV_X = rx + W2 + 90.0
    add(Words(REV_X, 0.0, [
        dict(text=F.C_REV, dy=rv_top + 20.0, size=360.0, font="fig", kind="cyan", track=0.0, t=t7_two - 0.03, ph=True),
        dict(text=F.C_REV_TXT, dy=rv_top + 230.0, size=165.0, font="monob", kind="cyan", track=0.0, t=t7_rev),
    ], w=1500.0))
    t25_top = top_y(*TW[5], hts[5])
    add(Words(TX[5], 0.0, [
        dict(text=F.C_LOSS_TXT, dy=t25_top - 95.0 - v_size * 0.74 - 70.0, size=165.0, font="monob", kind="red",
             track=0.0, align="center", t=t7_rev),
    ], w=1500.0))
    bC = (X1 - 1860.0, TOT_Y - tot_size * 0.74 - 120.0 - 170.0, X1 + 1750.0, KEY_Y + 550.0)
    clusters["C"] = bC

    # ============================================================ D1 WHO COVERS THE BILL (lines 8-9)
    DX = X2 - 1700.0
    d_size = min(620.0, min(fit(s, 3350.0, "fig") for s in F.D_Q))
    DQ = -3050.0
    add(Words(DX, 0.0, [
        dict(text=F.D_Q[0], dy=DQ, size=d_size, font="fig", kind="white", track=0.0, t=t8_who - 0.25),
        dict(text=F.D_Q[1], dy=DQ + d_size * 1.02, size=d_size, font="fig", kind="orange", track=0.0, t=t8_who - 0.25),
    ], w=3400.0))
    SI, SJ = cell_of(X2 - 1250.0, DQ + d_size * 1.02 + 900.0)
    slabs = []
    app_t = [t9_fb - 0.05, t9_ig - 0.05, t9_wa - 0.05]
    for k in range(3):
        slabs.append(add(Slab(SI + 4 * k, SJ + 4 * k, 3, 0.5, app_t[k], sel=app_t[k] + 0.05, fp_t=L(8) - 0.2 + 0.1 * k)))
    lab_rows = []
    for k, s in enumerate(slabs):
        lab_rows.append(dict(text=F.D_APPS[k], dy=s.cy - 0.5 * A_ + 105.0, size=290.0, font="lab", kind="white",
                             track=0.03, dx=s.cx + 3 * W2 + 170.0, t=app_t[k]))
    ADS_Y = slabs[-1].cy + 3 * H2 + 720.0
    ads_w = mw(F.D_ADS, 560.0, "fig")
    add(Words(DX, 0.0, [dict(r, dx=r["dx"] - DX) for r in lab_rows] + [
        dict(text=F.D_ADS, dy=ADS_Y, size=560.0, font="fig", kind="green", track=0.0, t=t9_ads - 0.03),
        dict(text=F.D_ADS_AMT, dy=ADS_Y - 215.0, size=290.0, font="fig", kind="white", track=0.0,
             dx=ads_w + 130.0, t=t9_ads + 0.3),
        dict(text=F.D_ADS_SUB, dy=ADS_Y, size=150.0, font="mono", kind="mute", track=0.0, dx=ads_w + 130.0,
             max_w=3400.0 - ads_w - 130.0, t=t9_ads + 0.3),
    ], w=3600.0))
    bD1 = (X2 - 1750.0, DQ - d_size * 0.76 - 90.0, X2 + 1750.0, ADS_Y + 120.0)
    clusters["D1"] = bD1

    # ============================================================ D2 THE WALLS (lines 10-11)
    YD = 6500.0
    GI, GJ = cell_of(X2 - 1350.0, YD)
    # three walls, four columns long along (1, 0), side by side: green | red | dashed 2026
    def wall(i0, j0, heights):
        return [(i0 + q, j0, h) for q, h in enumerate(heights)]
    g_h = [15.0, 15.0, 15.0, 15.0 + float(F.NET_BLOCKS - 60)]
    r_h = [5.0, 5.0, 5.0, 4.0 + float(F.LOSS25_BLOCKS - 19)]
    assert abs(sum(g_h) - float(F.NET_BLOCKS)) < 1e-9 and abs(sum(r_h) - float(F.LOSS25_BLOCKS)) < 1e-9
    gw = wall(GI, GJ, g_h)
    rw = wall(GI + 4, GJ - 4, r_h)
    hw = wall(GI + 8, GJ - 8, r_h)
    t_g0, t_g1 = t10_60 - 0.08, t10_60 + 0.6
    t_r0, t_r1 = L(10) + 0.05, L(10) + 0.4
    wall_cols = []

    def layer_times(ws, t0, t1):
        n_layers = int(math.ceil(max(h for _, _, h in ws) - 1e-9))
        return [[t0 + (t1 - t0) * m_ / max(1, n_layers - 1) + 0.012 * q for m_ in range(int(math.ceil(h - 1e-9)))]
                for q, (_, _, h) in enumerate(ws)]
    for (i, j, h), tms in zip(gw, layer_times(gw, t_g0, t_g1)):
        wall_cols.append(dict(i=i, j=j, h=h, pal=P_PROFIT, times=tms, fp=True))
    for (i, j, h), tms in zip(rw, layer_times(rw, t_r0, t_r1)):
        wall_cols.append(dict(i=i, j=j, h=h, pal=P_LOSS, times=tms, fp=True))
    for (i, j, h) in hw:
        wall_cols.append(dict(i=i, j=j, h=h, pal=P_LOSS, times=[1e9], ghost_t=t11_sim - 0.1, fp=False))
    add(Voxels(wall_cols))
    film.cue("ticks", t_g0 + 0.05, 0.08)
    film.cue("ticks", t_r0 + 0.02, 0.06)

    def wall_box(ws):
        xs = [cell_xy(i, j)[0] for i, j, _ in ws]
        ys = [cell_xy(i, j)[1] for i, j, _ in ws]
        return min(xs) - W2, max(xs) + W2, min(ys) - H2, max(ys) + H2
    gx0, gx1, gy0, gy1 = wall_box(gw)
    rx0, rx1, ry0, ry1 = wall_box(rw)
    hx0, hx1, hy0, hy1 = wall_box(hw)
    g_top = gy0 - max(g_h) * A_
    r_top = ry0 - max(r_h) * A_
    n_size = min(560.0, fit(F.D_NET, 3350.0, "fig"))
    w_net = add(Words(X2 - 1700.0, 0.0, [
        dict(text=F.D_NET, dy=g_top - 560.0, size=n_size, font="fig", kind="green", track=0.0, t=t10_60 - 0.03,
             ph=True, glow=0.35),
        dict(text=F.D_NET_TXT, dy=g_top - 320.0, size=190.0, font="lab", kind="white", track=0.04, t=t10_60 + 0.1),
        dict(text=F.D_NET_SUB, dy=g_top - 120.0, size=140.0, font="mono", kind="mute", track=0.0, t=t10_profit),
    ], w=3400.0))
    rcx, hcx = (rx0 + rx1) / 2, (hx0 + hx1) / 2
    add(Words(rcx, 0.0, [
        dict(text=F.D_LOSS, dy=r_top - 520.0, size=300.0, font="fig", kind="red", track=0.0, align="center",
             t=L(10) + 0.1),
        dict(text=F.D_LOSS_TXT[0], dy=r_top - 330.0, size=135.0, font="monob", kind="red", track=0.0, align="center",
             t=L(10) + 0.1),
        dict(text=F.D_LOSS_TXT[1], dy=r_top - 160.0, size=135.0, font="monob", kind="red", track=0.0, align="center",
             t=L(10) + 0.1),
    ], w=1600.0))
    add(Words(hcx, 0.0, [
        dict(text=F.D_26, dy=r_top - 520.0, size=300.0, font="fig", kind="mute", track=0.0, align="center",
             t=t11_sim - 0.05),
        dict(text=F.D_26_TXT[0], dy=r_top - 330.0, size=135.0, font="monob", kind="white", track=0.0, align="center",
             t=t11_sim + 0.05),
        dict(text=F.D_26_TXT[1], dy=r_top - 160.0, size=135.0, font="monob", kind="white", track=0.0, align="center",
             t=t11_sim + 0.05),
        dict(text=F.D_26_SRC, dy=gy1 + 300.0, size=130.0, font="mono", kind="mute", track=0.0, align="right",
             dx=hx1 + 40.0 - hcx, t=t11_sim + 0.05),
    ], w=1600.0))
    add(Words(X2 - 1700.0, 0.0, [dict(text=F.D_KEY, dy=gy1 + 300.0, size=150.0, font="monob", kind="orange",
                                       track=0.0, t=L(10) + 0.1)], w=2400.0))
    # the money streams: from each app slab down into the green wall
    gcx = (gx0 + gx1) / 2
    for k, s in enumerate(slabs):
        add(Stream([(s.cx + (k - 1) * 150.0, s.cy), (s.cx + (k - 1) * 150.0 - 80.0, (s.cy + g_top) / 2),
                    (gcx + (k - 1) * 160.0, g_top - 30.0)], t9_wa + 0.1 + 0.08 * k, dur=0.7, width=26.0,
                   t_out=t_g1 + 0.35))
    bD2 = (X2 - 1750.0, g_top - 560.0 - 0.74 * n_size - 80.0, X2 + 1750.0, gy1 + 340.0)
    clusters["D2"] = bD2

    # ============================================================ E THE LESSON (lines 12-13)
    EY = bD2[3] + 1000.0
    e_size = min(560.0, min(fit(s, 3300.0, "fig") for s in F.E_L1))
    EX = X2 - 1700.0
    add(Words(EX, 0.0, [
        dict(text=F.E_HEAD, dy=EY, size=200.0, font="monob", kind="orange", track=0.0, t=L(12) - 0.2),
        dict(text=F.E_L1[0], dy=EY + 110.0 + e_size, size=e_size, font="fig", kind="white", track=0.0,
             t=L(12) - 0.05),
        dict(text=F.E_L1[1], dy=EY + 110.0 + e_size * 2.04, size=e_size, font="fig", kind="white", track=0.0,
             t=t12_cash - 0.1),
        dict(text=F.E_L1[2], dy=EY + 110.0 + e_size * 3.08, size=e_size, font="fig", kind="green", track=0.0,
             t=t12_cash - 0.05),
    ], w=3400.0))
    E1_BOT = EY + 110.0 + e_size * 3.08
    E2Y = E1_BOT + 620.0
    e3 = min(560.0, min(fit(s, 3300.0, "fig") for s in F.E_L3))
    add(Words(EX, 0.0, [
        dict(text=F.E_L2, dy=E2Y, size=240.0, font="lab", kind="mute", track=0.05, t=L(13) - 0.1),
        dict(text=F.E_L3[0], dy=E2Y + 110.0 + e3, size=e3, font="fig", kind="orange", track=0.0, t=t13_test - 0.08),
        dict(text=F.E_L3[1], dy=E2Y + 110.0 + e3 * 2.04, size=e3, font="fig", kind="orange", track=0.0,
             t=t13_test - 0.08),
    ], w=3400.0))
    E2_BOT = E2Y + 110.0 + e3 * 2.04
    TI, TJ = cell_of(X2 + 1150.0, E2Y - 60.0)
    tcx, tcy = cell_xy(TI, TJ)
    add(Voxels([dict(i=TI, j=TJ, h=1.0, pal=P_CLAY, times=[t13_small - 0.1], fp=True, sel=t13_small + 0.05)]))
    add(Gizmo(tcx + 1.6 * W2, tcy - 0.6 * A_, 300.0, t13_small + 0.08))
    bE1 = (X2 - 1750.0, EY - 160.0, X2 + 1750.0, E1_BOT + 120.0)
    bE2 = (X2 - 1750.0, min(E2Y - 190.0, tcy - A_ - H2 - 360.0), X2 + 1750.0, E2_BOT + 120.0)
    clusters["E"] = (X2 - 1750.0, EY - 160.0, X2 + 1750.0, E2_BOT + 120.0)

    # the pools of viewport light: one per cluster, sized to it
    pools = [((b[0] + b[2]) / 2, (b[1] + b[3]) / 2, 0.62 * math.hypot(b[2] - b[0], b[3] - b[1]))
             for b in clusters.values()]
    add(Pools(pools))

    # ============================================================ camera
    z0 = frame(0.0, *bA, rot=-0.15, light=(X1, -1500.0))
    frame(t1_since, *sh(bA, 0.0, 20.0), rot=-0.1, k=1.01, light=(X1, -1400.0))
    bA2 = (bA[0], bA[1], bA[2], Y25 + 120.0)
    frame(t2_19 + 0.1, *bA2, rot=-0.06, light=(X1, -1200.0))
    frame(E(2) + 0.1, *sh(bA2, 0.0, 30.0), rot=-0.04, k=1.02, light=(X1, -1100.0))
    # C: the field fills up, the camera rises with the towers
    vtop = lambda k: top_y(*TW[k], hts[k]) - 95.0 - v_size * 0.74 - 80.0      # noqa: E731
    bC3 = (X1 - 1860.0, vtop(0) - 150.0, X1 + 1750.0, KEY_Y + 550.0)
    frame(L(3) + 0.35, *bC3, rot=0.06, light=(TX[0] + 300.0, YF - 900.0))
    frame(E(3) + 0.05, *sh(bC3, 0.0, 20.0), rot=0.04, k=1.02, light=(TX[0] + 300.0, YF - 900.0))
    bC4 = (X1 - 1860.0, pr.top() - 105.0 - 150.0, X1 + 1750.0, KEY_Y + 550.0)
    frame(t4_fb + 0.05, *bC4, rot=-0.05, light=(TX[2], YF - 1500.0))
    frame(E(4) + 0.05, *sh(bC4, 0.0, 20.0), rot=-0.03, k=1.02, light=(TX[2], YF - 1500.0))
    bC5 = (X1 - 1860.0, vtop(5) - 150.0, X1 + 1750.0, KEY_Y + 550.0)
    frame(t5_every + 0.1, *bC5, rot=0.05, light=(TX[4], YF - 1800.0))
    frame(L(6) + 0.3, *bC, rot=0.0, light=(0.0, YF - 1900.0), strength=0.3)
    frame(E(6) + 0.05, *sh(bC, 0.0, 30.0), rot=0.02, k=1.02, light=(0.0, YF - 1900.0), strength=0.3)
    rev_w = max(mw(F.C_REV, 360.0, "fig"), mw(F.C_REV_TXT, 165.0, "monob"))
    bC7 = (TX[3] - 420.0, vtop(5) - 165.0 - 120.0, REV_X + rev_w + 120.0, YR_Y + 120.0)
    frame(L(7) + 0.3, *bC7, rot=-0.05, light=(TX[5], YF - 1700.0))
    frame(E(7) + 0.05, *sh(bC7, 0.0, 30.0), rot=-0.03, k=1.02, light=(TX[5], YF - 1700.0))
    # D1, D2, E
    frame(L(8) + 0.3, *bD1, rot=0.05, light=(X2, -1700.0))
    frame(E(9) + 0.2, *sh(bD1, 0.0, 40.0), rot=0.03, k=1.02, light=(X2, -1200.0))
    frame(L(10) + 0.4, *bD2, rot=-0.05, light=(X2, YD - 1300.0))
    frame(E(10) + 0.05, *sh(bD2, 0.0, 30.0), rot=-0.03, k=1.02, light=(X2, YD - 1300.0))
    frame(L(11) + 0.25, *sh(bD2, 0.0, 40.0), rot=0.04, k=1.03, light=(X2 + 600.0, YD - 900.0))
    frame(E(11) + 0.1, *sh(bD2, 0.0, 50.0), rot=0.02, k=1.04, light=(X2 + 600.0, YD - 900.0))
    bE12 = (X2 - 1750.0, g_top - 140.0, X2 + 1750.0, E1_BOT + 120.0)
    frame(L(12) + 0.3, *bE12, rot=-0.04, light=(X2, (bD2[1] + E1_BOT) / 2))
    frame(E(12) + 0.05, *sh(bE12, 0.0, 30.0), rot=-0.02, k=1.02, light=(X2, (bD2[1] + E1_BOT) / 2))
    bE13 = (X2 - 1750.0, EY - 160.0, X2 + 1750.0, bE2[3])
    frame(L(13) + 0.25, *bE13, rot=0.04, light=(X2, (bE2[1] + bE2[3]) / 2), anchor="top")
    frame(E(13) + 0.05, *sh(bE13, 0.0, 30.0), rot=0.02, k=1.03, light=(X2, (bE2[1] + bE2[3]) / 2), anchor="top")
    # the pull-back over the whole viewport, then back into A as '... cost Meta?' ends
    wide = (bA[0] - 300.0, bA[1] - 300.0, X2 + 1750.0 + 300.0, max(bE2[3], bC[3]) + 300.0)
    t_wide = L(14) + 0.6
    frame(t_wide, *wide, rot=0.0, light=((wide[0] + wide[2]) / 2, (wide[1] + wide[3]) / 2), strength=0.12,
          radius=16000.0)
    t_A = max(E(14) + 0.12, t_wide + 0.9)
    frame(t_A, *bA, rot=-0.15, light=(X1, -1500.0))
    w25.t_out = t_wide - 0.35                                   # the line-2 row leaves before the loop
    w_old.away = (t_old, t_wide - 0.7)                          # 2020-2022 labels step aside for the 2025 push-in
    w_key.away = (t_old, t_wide - 0.7)
    w_tot.away = (t_old, t_wide - 0.7)
    w_net.away = (L(12) - 0.25, t_wide - 0.7)

    def wob(t):
        hx = 7 * math.sin(t * 0.83 + 1.3) + 4 * math.sin(t * 1.71 + 0.2) + 2.5 * math.sin(t * 3.3)
        hy = 6 * math.sin(t * 0.67 + 2.1) + 3.5 * math.sin(t * 1.93 + 1.1) + 2 * math.sin(t * 2.9 + 0.5)
        hr = 0.12 * math.sin(t * 0.51 + 0.4) + 0.05 * math.sin(t * 1.37)
        return hx, hy, hr
    k0 = [k for k in film.cam_keys if k[0] == 0.0][0]
    w0 = wob(0.0)
    n0 = int(math.ceil((dur - 0.5) * 30))
    hold = [m / 30 for m in range(n0, int(math.floor(dur * 30)) + 1)] + [dur]
    assert L(14) + 0.3 < t_A < hold[0] - 0.15, ("no room for the loop", L(14), t_A, hold[0])
    for th_ in hold:
        w1 = wob(th_)
        film.cam_keys.append((th_, k0[1] + (w0[0] - w1[0]) / k0[3], k0[2] + (w0[1] - w1[1]) / k0[3], k0[3],
                              k0[4] + w0[2] - w1[2]))
    f0 = [x for x in film.focus_keys if x[0] == 0.0][0]
    film.focus(dur - 0.5, *f0[1:])
    film.focus(dur, *f0[1:])
    film._cam = None
    for th_ in hold:
        c0_, c1_ = film.camera(0.0), film.camera(th_)
        assert max(abs(a - b) for a, b in zip(c0_, c1_)) < 1e-3, (th_, c0_, c1_)

    add(Grade(pools))
    add(Band(0.652, False))
    add(Band(0.058, True, soft=0.016))
    add(Disclaimer([F.SOURCES_TXT, F.DISCLAIMER_TXT]))

    # ============================================================ sound
    film.cue("impact", t1_83 - 0.02, 0.08)
    film.cue("impact", t2_19 - 0.02, 0.05)
    film.cue("stamp", t4_ren, 0.05)
    film.cue("impact", t6_83 - 0.02, 0.07)
    film.cue("shimmer", t7_two - 0.05, 0.08)
    film.cue("impact", t9_ads - 0.02, 0.05)
    film.cue("impact", t10_60 - 0.02, 0.06)
    film.cue("shimmer", t11_sim - 0.05, 0.06)
    film.cue("click", t13_small - 0.05, 0.08)
    auto = [x for x in film.all_cues() if x["type"] == "whoosh" and x["gain"] >= 0.3]
    film.auto_whoosh = False
    starts = [L(i) for i in sorted(doc.seg)]
    ends = [E(i) for i in sorted(doc.seg)]
    for x in auto:
        t_w, g_w = max(0.0, x["t"] - 0.08), round(min(0.4, 0.55 * x["gain"]), 2)
        for s in starts:
            if t_w + 0.15 <= s <= t_w + 0.65:
                t_w, g_w = max(0.0, s - 0.68), min(g_w, 0.2)
            elif t_w - 0.4 <= s < t_w + 0.15:
                g_w = min(g_w, 0.14)
        for e in ends:
            if e - 0.4 <= t_w < e:
                t_w, g_w = e + 0.02, min(g_w, 0.25)
        if any(-0.2 <= s - t_w <= 0.9 for s in starts):
            g_w = min(g_w, 0.12)
        if any(s - 0.1 <= t_w <= e for s, e in zip(starts, ends)):
            g_w = min(g_w, 0.16)
        film.cue("whoosh", t_w, g_w)
    import json as _json
    spans = []
    wj = doc.dir / "audio" / "words.json"
    if wj.exists():
        for ln in _json.loads(wj.read_text()).get("lines", {}).values():
            spans += [tuple(w_) for w_ in ln if w_[0] is not None]
    cues = film.all_cues()
    film.auto_cues = False
    film.sfx = []
    for x in cues:
        g = x["gain"]
        if x["type"] in ("slide", "tick", "pencil", "ticks", "marker", "click", "stamp", "drop", "pop"):
            g = min(g, 0.12)
        if x["type"] not in ("whoosh", "boom", "riser") and any(-0.15 <= x["t"] - s0 <= 0.3 for s0 in starts if s0 > 0.5):
            g = min(g, 0.06)
        if x["type"] in ("slide", "tick", "pencil", "click", "shimmer", "ticks", "marker", "pop", "drop", "snip") and \
                any(a_ - 0.05 <= x["t"] <= b_ for a_, b_ in spans):
            g = min(g, 0.05)
        film.sfx.append(dict(x, gain=round(g, 3)))
    film._hits_sound = dict(towers=[(w0, w1) for (w0, w1) in win],
                            tower_blocks=[(tb + Voxels.FALL, k) for k, d in enumerate(tower_cols[:6]) for tb in d["times"]],
                            rev_blocks=[tb + Voxels.FALL for tb in tower_cols[6]["times"]], rev=t7_two,
                            green_blocks=sorted(tb + Voxels.FALL for d in wall_cols if d["pal"] is P_PROFIT
                                                for tb in d["times"]),
                            red_blocks=sorted(tb + Voxels.FALL for d in wall_cols if d["pal"] is P_LOSS and
                                              d["times"][0] < 1e8 for tb in d["times"]),
                            green=(t_g0, t_g1), red=(t_r0, t_r1), ghost=t11_sim, apps=app_t, test=t13_small,
                            photo=t4_fb - 0.15, rename=t4_ren, total=t6_83, net=t10_60, hook=t1_83, h19=t2_19,
                            wide=t_wide, t_A=t_A)
    film._z0 = z0
    film._clusters = clusters
    film._hits = dict(t0=0.0, l1=E(1) - 0.1, l2=E(2) - 0.05, l3=E(3) - 0.05, l4=E(4) - 0.05, l5=E(5) + 0.1,
                      l6=E(6) - 0.05, l7=E(7) - 0.05, l8=E(8) - 0.05, l9=E(9) + 0.1, l10=E(10) - 0.05,
                      l11=E(11) - 0.05, l12=E(12) - 0.05, l13=E(13) - 0.05, wide=t_wide, loop=t_A, end=dur - 0.03)
    film._timing_report = T.report()
    return film
