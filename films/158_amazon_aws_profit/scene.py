"""158: HOW AMAZON REALLY MAKES MONEY: AWS IS 57% OF PROFIT.  Vertical Short (1080x1920) on this film's own world,
THE COLD AISLE: a data hall at night seen from above. Dark anti-static raised-floor tiles on a bright stringer grid
(make_board.py floor.png), perforated tiles glowing cold blue from the plenum below, black server-rack roofs with
blinking status LEDs, a bright yellow fibre raceway, and one lifted floor tile showing the cables under the floor.
The big words are white floor STENCIL (Oxanium), the cloud's figures in cold blue, the store side's in kraft; labels
are white thermal ASSET LABELS (Red Hat Mono); small notes are Red Hat Text.

  TRUE SCALE  one floor square = $1 billion. 2025 sales: a field of 716.9 squares (27 to a row): 588.2 get a parcel
              (stores, ads & Prime), the last 128.7 light up as cold-blue perforated squares (AWS). The fibre leads to
              operating profit at the SAME scale: 80.0 squares (10 to a row), 34.4 parcels and 45.6 blue. Then two
              10 x 10 grids of $1 squares: what $100 of sales leaves as operating profit (35.4 blue vs 5.8 parcels).
  FIGURES     every figure comes from facts.py; a figure appears whole on its spoken word (a dim placeholder before
              it), never rolling, never typed on.
  Layout (x right, y down, world px):
      HOOK     question, 18% / 57% with share bars (x 0, y -3000..1000)                     1, 14 (loop)
      UNDER    the lifted tile (x 900) and the parcel (x -850) (x 0, y 2300..4700)          2, 3
      SALES    the 716.9-square field (x 0, y 5750..11450)                                  4-7
      PROFIT   the 80-square field at the same scale (x 5000, y 6950..11050)                8-10
      WHY      two 10 x 10 grids of $1 squares (x 5000, y 1650..5450)                       11-12
      LESSON   PROFIT / SALES (x 5000, y -1900..500)                                        13-14
Camera: HOOK (frame 0) -> UNDER -> SALES (whole, then the blue band) -> wide (both fields, the fibre runs across) ->
PROFIT -> up the fibre to WHY -> up to LESSON -> the frame-0 key; the last 0.6 s hold it frame by frame (handheld
wobble cancelled, as in films 128-157). Everything in the frame-0 view is static, so the last frame is the first.
Resting frames keep lettering between 8.5 % and 64 % of the height and 6 % and 86.5 % of the width; Band redraws the
plain floor below 65.5 % and a dark fade above 6.1 % (captions, fixed lines, the player's icons).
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
from engine import (SAMPLING, Film, Item, ease_in_out, ease_out_back, ease_out_cubic, paint, partial_path,  # noqa: E402
                    ramp)

# ------------------------------------------------------------------ the look
BG = (5, 7, 10)                   # beyond the hall
DIM = (2, 3, 6)
WHITE = (238, 243, 247)           # floor stencil
ICE = (104, 212, 255)             # the cloud: cold-aisle blue
ICE_DEEP = (30, 120, 200)
PLENUM = (150, 225, 255)          # the light under the floor, seen through the holes
KRAFT = (214, 160, 98)            # the store side: cardboard
KRAFT_T = (240, 192, 128)         # kraft as type
FIBRE = (255, 206, 0)             # the fibre raceway (and the lesson)
RED = (245, 88, 78)
MUTE = (162, 176, 190)            # small notes
GHOSTC = (112, 126, 140)          # placeholders
LABEL = (238, 238, 232)           # asset-label stock
INK = (18, 20, 24)
COOL = (178, 214, 255)            # overhead light
LED = [(80, 255, 140), (80, 255, 140), (90, 200, 255), (255, 176, 40)]

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.085, 0.64
LEFT_F, RIGHT_F = 0.06, 0.865
TILE = BOARD.TILE

LOOP = None

# ------------------------------------------------------------------ font metrics without a renderer
_TF = {}


def tf(font):
    if font not in _TF:
        _TF[font] = skia.Typeface.MakeFromFile(str(HERE / "fonts" / f"{font}.ttf"))
    return _TF[font]


def mw(text, size, font, track=0.0):
    f = skia.Font(tf(font), size)
    return sum(f.getWidths(f.textToGlyphs(text))) + track * size * max(0, len(text) - 1)


_CAP = {}


def mcap(font, size):
    if font not in _CAP:
        f = skia.Font(tf(font), 1000)
        _CAP[font] = -f.getPath(f.textToGlyphs("H")[0]).computeTightBounds().top() / 1000
    return _CAP[font] * size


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
    side = int(min(full, max(64, full * res.scale / 0.28)))
    return load_img(res, f"{name}_{side}", res.prep / f"{name}.png", side)


def tile_rect(c, img, rect, tw_, ox=0.0, oy=0.0, p=None, th_=None):
    """Cover rect with copies of img, each tw_ world px wide (drawImageRect tiles, never an image shader)."""
    th_ = th_ or tw_ * img.height() / img.width()
    if p is None:
        p = skia.Paint()
    p.setAntiAlias(False)
    x0 = math.floor((rect.left() - ox) / tw_) * tw_ + ox
    y0 = math.floor((rect.top() - oy) / th_) * th_ + oy
    y = y0
    while y < rect.bottom():
        x = x0
        while x < rect.right():
            c.drawImageRect(img, skia.Rect.MakeXYWH(x, y, tw_ + 0.5, th_ + 0.5), SAMPLING, p)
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


def mix(a, b, k):
    return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))


def add_glow(c, x, y, r, rgb, a, sy=1.0, sx=1.0):
    if a <= 0.005:
        return
    p = rad(0, 0, r, [(rgb[0], rgb[1], rgb[2], int(255 * min(1.0, a))), (rgb[0], rgb[1], rgb[2], int(90 * min(1.0, a))),
                      (rgb[0], rgb[1], rgb[2], 0)], [0.0, 0.4, 1.0])
    p.setBlendMode(skia.BlendMode.kScreen)
    c.save(); c.translate(x, y); c.scale(sx, sy)
    c.drawCircle(0, 0, r, p)
    c.restore()


def hsh(i, salt=0):
    v = math.sin(i * 12.9898 + salt * 78.233) * 43758.5453
    return v - math.floor(v)


def pop_scale(t, t0, dur=0.24, k=0.12):
    if t < t0:
        return 1.0 + k
    u = min(1.0, (t - t0) / dur)
    return 1.0 + k * (1 - ease_out_back(u, 2.2))


def bump(t, t0, rise=0.06, decay=0.5):
    if t < t0:
        return 0.0
    if t < t0 + rise:
        return (t - t0) / rise
    return max(0.0, 1 - (t - t0 - rise) / decay)


def keyed(keys, t):
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, v0), (t1, v1) in zip(keys, keys[1:]):
        if t < t1:
            if t1 - t0 <= 1e-6:
                return v1
            return v0 + (v1 - v0) * ease_in_out((t - t0) / (t1 - t0))
    return keys[-1][1]


def tint(k):
    """A paint that multiplies an image's colour by k (r, g, b)."""
    p = skia.Paint(AntiAlias=True)
    p.setColorFilter(skia.ColorFilters.Matrix([k[0], 0, 0, 0, 0, 0, k[1], 0, 0, 0, 0, 0, k[2], 0, 0, 0, 0, 0, 1, 0]))
    return p


def _mul(rgb):
    p = paint(rgb, 1.0)
    p.setBlendMode(skia.BlendMode.kMultiply)
    return p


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


# ------------------------------------------------------------------ the raised floor
def floor_base(c, res, v):
    c.drawRect(v, paint(BG, 1.0))
    tile_rect(c, tex(res, "floor", 1024), v, BOARD.FLOOR_W)
    c.drawRect(v, _mul((150, 156, 166)))                         # the hall at night (the lights add back)


class Floor(Item):
    """The board: the raised floor edge to edge: vinyl tiles (a touch of tone per tile) on a bright stringer grid."""
    z = -100

    def __init__(self):
        super().__init__(-5.0, None, None, False)

    def draw(self, c, res, t):
        v = res.view
        floor_base(c, res, v)
        i0, i1 = math.floor(v.left() / TILE), math.ceil(v.right() / TILE)
        j0, j1 = math.floor(v.top() / TILE), math.ceil(v.bottom() / TILE)
        if (i1 - i0) * (j1 - j0) < 1400:
            lt, dk = paint((255, 255, 255), 0.022), paint((0, 0, 0), 0.10)
            for i in range(i0, i1):
                for j in range(j0, j1):
                    h = hsh(i * 131 + j * 17, 5)
                    if h > 0.72:
                        c.drawRect(skia.Rect.MakeXYWH(i * TILE, j * TILE, TILE, TILE), lt)
                    elif h < 0.22:
                        c.drawRect(skia.Rect.MakeXYWH(i * TILE, j * TILE, TILE, TILE), dk)
        seam = paint((6, 8, 11), 0.9, stroke=12)
        hi = paint((150, 170, 190), 0.20, stroke=4)
        x = i0 * TILE
        while x < v.right():
            c.drawLine(x, v.top(), x, v.bottom(), seam)
            c.drawLine(x + 9, v.top(), x + 9, v.bottom(), hi)
            x += TILE
        y = j0 * TILE
        while y < v.bottom():
            c.drawLine(v.left(), y, v.right(), y, seam)
            c.drawLine(v.left(), y + 9, v.right(), y + 9, hi)
            y += TILE


class PerfTiles(Item):
    """Perforated floor tiles (tile indices), lit cold blue from the plenum; a soft spill on the floor round them."""
    z = -95

    def __init__(self, cells, amp=1.0):
        super().__init__(-5.0, None, None, False)
        self.cells, self.amp = cells, amp
        xs = [i for i, j in cells]; ys = [j for i, j in cells]
        self.box = skia.Rect.MakeLTRB(min(xs) * TILE - TILE, min(ys) * TILE - TILE, (max(xs) + 2) * TILE, (max(ys) + 2) * TILE)

    def bounds(self, res):
        return self.box

    def draw(self, c, res, t):
        v = res.view
        img = tex(res, "perf", 512)
        tp = tint((0.62, 0.68, 0.76))
        for (i, j) in self.cells:
            r = skia.Rect.MakeXYWH(i * TILE + 6, j * TILE + 6, TILE - 12, TILE - 12)
            if not skia.Rect.Intersects(r.makeOutset(TILE, TILE), v):
                continue
            fl = 0.92 + 0.08 * math.sin(2 * math.pi * 9 * t / (LOOP or 1.0) + i * 0.7 + j * 1.1)   # loops
            add_glow(c, r.centerX(), r.centerY(), TILE * 1.25, ICE, 0.10 * self.amp * fl)
            c.drawRect(r, paint((18, 60, 96), 1.0))
            c.drawRect(r, rad(r.centerX(), r.centerY(), TILE * 0.7, [PLENUM + (int(230 * self.amp * fl),), ICE_DEEP + (int(160 * self.amp),)]))
            c.drawImageRect(img, r, SAMPLING, tp)


class Racks(Item):
    """Server racks seen from above: the roof sprite, a shadow, and the status LEDs along the front (cold-aisle)
    edge, blinking."""
    z = -80

    def __init__(self, racks):
        super().__init__(-5.0, None, None, False)
        self.racks = racks                     # [(cx, cy, w, h, front)]  front: "l" or "r" (the LED edge)
        xs0 = [x - w for x, y, w, h, f in racks]; xs1 = [x + w for x, y, w, h, f in racks]
        ys0 = [y - h for x, y, w, h, f in racks]; ys1 = [y + h for x, y, w, h, f in racks]
        self.box = skia.Rect.MakeLTRB(min(xs0), min(ys0), max(xs1), max(ys1))

    def bounds(self, res):
        return self.box

    def draw(self, c, res, t):
        v = res.view
        img = tex(res, "rack", 427)
        t = t % LOOP if LOOP else t                                           # the blinking loops with the film
        for k, (x, y, w, h, front) in enumerate(self.racks):
            r = skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h)
            if not skia.Rect.Intersects(r.makeOutset(200, 200), v):
                continue
            c.drawRect(r.makeOffset(26, 40), paint((0, 0, 0), 0.6, blur=30))
            c.save(); c.translate(x, y); c.rotate(90.0); c.translate(-x, -y)
            c.drawImageRect(img, skia.Rect.MakeXYWH(x - h / 2, y - w / 2, h, w), SAMPLING, skia.Paint(AntiAlias=True))
            c.restore()
            lx = r.left() + 26 if front == "l" else r.right() - 26
            for m in range(8):
                ly = r.top() + 70 + m * (h - 140) / 7
                ph = math.floor(t * (2.0 + 3.0 * hsh(k * 13 + m, 2)) + hsh(k * 7 + m, 3) * 10)
                on = hsh(k * 31 + m * 7 + ph, 4) > 0.28
                rgb = LED[int(hsh(k * 5 + m, 6) * len(LED))]
                a = 1.0 if on else 0.18
                c.drawCircle(lx, ly, 10, paint(rgb, a))
                if on:
                    add_glow(c, lx, ly, 46, rgb, 0.22)


class Lights(Item):
    """Cool overhead light pools on the floor (additive); keys per pool."""
    z = -90

    def __init__(self, pools):
        super().__init__(-5.0, None, None, False)
        self.pools = pools                    # [(x, y, r, rgb, amp, sy, keys)]

    def draw(self, c, res, t):
        for (x, y, r, rgb, amp, sy, keys) in self.pools:
            k = keyed(keys, t)
            if k > 0.01:
                add_glow(c, x, y, r, rgb, amp * k, sy)


# ------------------------------------------------------------------ the fibre raceway
class Fibre(It):
    """The yellow fibre raceway (an open trough with cables in it), drawing on along pts from t_in over dur; an
    arrow head at its end once drawn (arrow=True)."""
    z = -60

    def __init__(self, pts, t_in=-5.0, dur=0.8, width=140.0, arrow=False, t_out=None, sound=True):
        super().__init__(t_in, t_out, None, sound)
        self.pts, self.dur, self.w, self.arrow = pts, dur, width, arrow
        p = skia.Path()
        p.moveTo(*pts[0])
        for q in pts[1:]:
            p.lineTo(*q)
        self.path = p
        xs = [q[0] for q in pts]; ys = [q[1] for q in pts]
        self.box = skia.Rect.MakeLTRB(min(xs) - 400, min(ys) - 400, max(xs) + 400, max(ys) + 400)

    def bounds(self, res):
        return self.box

    def cues(self):
        return [("slide", self.t_in, 0.07, {})] if self.t_in > 0 else []

    def u(self, t):
        return 1.0 if self.t_in <= 0 else ease_in_out(ramp(t, self.t_in, self.dur))

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or (self.t_in > 0 and t < self.t_in):
            return
        u = self.u(t)
        if u <= 0.002:
            return
        q = partial_path(self.path, u)
        w = self.w
        sh = skia.Path(q); sh.offset(20, 34)
        c.drawPath(sh, paint((0, 0, 0), 0.55 * a, stroke=w * 1.05, blur=24))
        sq = lambda k, rgb, al: _stroke(rgb, al * a, w * k)
        c.drawPath(q, sq(1.0, (196, 150, 0), 1.0))
        c.drawPath(q, sq(0.86, FIBRE, 1.0))
        c.drawPath(q, sq(0.56, (150, 112, 0), 1.0))
        c.drawPath(q, sq(0.14, (255, 236, 150), 0.9))
        for off, rgb in ((-0.16, (255, 140, 40)), (0.17, (70, 210, 235))):
            c.save(); c.translate(off * w * 0.6, off * w * 0.6)
            c.drawPath(q, sq(0.08, rgb, 0.9))
            c.restore()
        if self.arrow and u > 0.98:
            pm = skia.PathMeasure(self.path, False)
            L_ = pm.getLength()
            pos, tan = pm.getPosTan(L_)
            ang = math.degrees(math.atan2(tan.y(), tan.x()))
            k = ramp(u, 0.98, 0.02)
            c.save(); c.translate(pos.x(), pos.y()); c.rotate(ang)
            hp = skia.Path()
            hp.moveTo(w * 1.5 * k, 0); hp.lineTo(-w * 0.2, -w * 1.05 * k); hp.lineTo(-w * 0.2, w * 1.05 * k); hp.close()
            c.drawPath(hp, paint((0, 0, 0), 0.5 * a, blur=18))
            c.drawPath(hp, paint(FIBRE, a))
            c.restore()


def _stroke(rgb, a, w):
    p = paint(rgb, a, stroke=w)
    p.setStrokeCap(skia.Paint.kButt_Cap)
    p.setStrokeJoin(skia.Paint.kRound_Join)
    return p


# ------------------------------------------------------------------ the lifted tile, the parcel
class Hole(It):
    """A floor tile lifted out: the dark plenum under the floor, pedestals, cables, cold light (brighter from t_on)."""
    z = -50

    def __init__(self, cx, cy, t_on, n=2):
        super().__init__(-5.0, None, None, True)
        self.cx, self.cy, self.t_on, self.n = cx, cy, t_on, n

    def bounds(self, res):
        m = self.n * TILE + 900
        return skia.Rect.MakeLTRB(self.cx - m, self.cy - m, self.cx + m, self.cy + m)

    def cues(self):
        return [("shimmer", self.t_on, 0.06, {})]

    def draw(self, c, res, t):
        n = self.n
        s = n * TILE / 2 - 4
        x0, y0, x1, y1 = self.cx - s, self.cy - s, self.cx + s, self.cy + s
        r = skia.Rect.MakeLTRB(x0, y0, x1, y1)
        k = 0.55 + 0.45 * ease_out_cubic(ramp(t, self.t_on, 0.5))
        add_glow(c, self.cx, self.cy, n * TILE * 1.4, ICE, 0.18 * k)
        c.drawRect(r, paint((3, 9, 16), 1.0))
        c.save(); c.clipRect(r)
        c.drawRect(r, rad(self.cx + 60, self.cy + 40, n * TILE * 0.75, [(80, 185, 245, int(215 * k)), (12, 46, 80, int(170 * k)), (3, 9, 16, 0)], [0.0, 0.55, 1.0]))
        S = n * TILE / 600.0
        cab = [((x0 - 50, y0 + 160 * S), (x0 + 300 * S, y0 + 60 * S), (x1 + 50, y0 + 230 * S), (255, 130, 40), 34 * S),
               ((x0 - 50, y0 + 330 * S), (x0 + 220 * S, y0 + 470 * S), (x1 + 50, y0 + 360 * S), (60, 200, 230), 30 * S),
               ((x0 + 120 * S, y0 - 50), (x0 + 60 * S, y0 + 300 * S), (x0 + 200 * S, y1 + 50), (40, 110, 230), 40 * S),
               ((x1 - 160 * S, y0 - 50), (x1 - 40 * S, y0 + 280 * S), (x1 - 220 * S, y1 + 50), (240, 205, 50), 26 * S),
               ((x0 - 50, y1 - 120 * S), (x0 + 300 * S, y1 - 220 * S), (x1 + 50, y1 - 90 * S), (40, 110, 230), 34 * S),
               ((x0 + 380 * S, y0 - 50), (x0 + 420 * S, y0 + 260 * S), (x1 + 50, y0 + 520 * S), (255, 130, 40), 24 * S)]
        for (a_, b_, d_, rgb, w) in cab:
            p = skia.Path(); p.moveTo(*a_); p.quadTo(b_[0], b_[1], d_[0], d_[1])
            c.drawPath(p, paint((0, 0, 0), 0.6, stroke=w * 1.5, blur=10))
            c.drawPath(p, paint(mix(rgb, (0, 0, 0), 0.25), 1.0, stroke=w))
            c.drawPath(p, paint(mix(rgb, (255, 255, 255), 0.35), 0.5, stroke=w * 0.25))
        for (px, py) in [(x0 + 40 + i * TILE, y0 + 40 + j * TILE) for i in range(n + 1) for j in range(n + 1)]:
            c.drawCircle(px, py, 46, paint((90, 100, 112), 1.0))
            c.drawCircle(px, py, 30, paint((40, 46, 54), 1.0))
        c.drawRect(r, lin(x0, y0, x0, y0 + 160, [(0, 0, 0, 200), (0, 0, 0, 0)]))
        c.drawRect(r, lin(x0, y0, x0 + 140, y0, [(0, 0, 0, 170), (0, 0, 0, 0)]))
        c.restore()
        c.drawRect(r, paint((170, 186, 200), 0.75, stroke=10))


class LiftedTile(It):
    """The tile that came out, lying beside the hole, with a suction-cup tile lifter on it."""
    z = -48

    def __init__(self, cx, cy, rot):
        super().__init__(-5.0, None, None, False)
        self.cx, self.cy, self.rot = cx, cy, rot

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.cx - 800, self.cy - 800, self.cx + 800, self.cy + 800)

    def draw(self, c, res, t):
        s = TILE / 2 - 6
        c.save(); c.translate(self.cx, self.cy); c.rotate(self.rot)
        r = skia.Rect.MakeLTRB(-s, -s, s, s)
        c.drawRect(r.makeOffset(30, 46), paint((0, 0, 0), 0.65, blur=30))
        c.save(); c.clipRect(r)
        tile_rect(c, tex(res, "floor", 1024), r, BOARD.FLOOR_W, ox=-137.0, oy=-91.0)
        c.drawRect(r, _mul((168, 174, 184)))
        c.restore()
        c.drawRect(r, paint((190, 204, 218), 0.5, stroke=8))
        c.drawRect(r.makeInset(10, 10), paint((0, 0, 0), 0.35, stroke=8))
        for dx in (-150, 150):
            c.drawCircle(dx + 12, 20, 112, paint((0, 0, 0), 0.5, blur=14))
            c.drawCircle(dx, 0, 108, paint((32, 34, 38), 1.0))
            c.drawCircle(dx, 0, 78, paint((58, 62, 70), 1.0))
            c.drawCircle(dx - 20, -22, 26, paint((150, 160, 170), 0.5))
        bar = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-190, -32, 190, 32), 30, 30)
        c.drawRRect(bar, paint((210, 70, 40), 1.0))
        c.drawRRect(bar, paint((255, 160, 120), 0.35, stroke=6))
        c.restore()


class Parcel(It):
    """A cardboard parcel dropping onto the floor at t_in (scale 1.3 -> 1, a shadow that tightens)."""
    z = -40

    def __init__(self, cx, cy, w, h, rot, t_in):
        super().__init__(t_in, None, None, True)
        self.cx, self.cy, self.w, self.h, self.rot = cx, cy, w, h, rot

    def bounds(self, res):
        m = max(self.w, self.h)
        return skia.Rect.MakeLTRB(self.cx - m, self.cy - m, self.cx + m, self.cy + m)

    def cues(self):
        return [("drop", self.t_in, 0.12, {})]

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        u = ease_out_cubic(ramp(t, self.t_in, 0.24))
        sc = 1.3 - 0.3 * u
        a = ramp(t, self.t_in, 0.07)
        c.save(); c.translate(self.cx, self.cy); c.rotate(self.rot); c.scale(sc, sc)
        r = skia.Rect.MakeLTRB(-self.w / 2, -self.h / 2, self.w / 2, self.h / 2)
        off = 30 + 90 * (1 - u)
        c.drawRect(r.makeOffset(off, off * 1.4), paint((0, 0, 0), 0.6 * a, blur=26 + 40 * (1 - u)))
        sp = skia.Paint(AntiAlias=True); sp.setAlphaf(a)
        c.drawImageRect(tex(res, "parcel", 256), r, SAMPLING, sp)
        c.restore()


# ------------------------------------------------------------------ the true-scale fields
class Field(It):
    """TRUE SCALE: one square per $1 (billion). The first `kraft` squares get a parcel, the next `blue` squares light
    up as perforated tiles with the cold light under them (partial squares are cut to their share, left to right).
      t_border  the hazard-tape border round the field;  t_slots  the empty squares sweep in, row by row;
      t_par     the parcels drop (cascade, top row first);  t_blue  the blue squares light (first blue row first)."""
    z = 50

    def __init__(self, x0, y0, pitch, cols, kraft, blue, t_border, t_slots, t_par, t_blue, slot_dur=0.7, par_dur=0.6,
                 blue_dur=0.45, gap=12.0, sound=True, dim=None):
        super().__init__(min(t_border, t_slots), None, None, sound)
        self.x0, self.y0, self.p, self.cols, self.kraft, self.blue = x0, y0, pitch, cols, kraft, blue
        self.total = kraft + blue
        self.n = int(math.ceil(self.total - 1e-9))
        self.rows = int(math.ceil(self.n / cols))
        self.t_border, self.t_slots, self.t_par, self.t_blue = t_border, t_slots, t_par, t_blue
        self.slot_dur, self.par_dur, self.blue_dur, self.gap, self.dim = slot_dur, par_dur, blue_dur, gap, dim
        self.kr_rows = (kraft / cols)
        self.b0 = int(math.floor(kraft / cols))                      # first row with blue
        self.b1 = int(math.ceil(self.total / cols))

    def w(self):
        return self.cols * self.p

    def h(self):
        return self.rows * self.p

    def rect(self):
        return skia.Rect.MakeXYWH(self.x0, self.y0, self.w(), self.h())

    def row_y(self, r):
        return self.y0 + r * self.p

    def blue_box(self):
        return (self.x0, self.row_y(self.b0), self.x0 + self.w(), self.row_y(self.b1))

    def bounds(self, res):
        return self.rect().makeOutset(400, 400)

    def cues(self):
        out = []
        if self.t_slots > 0:
            out.append(("ticks", self.t_slots, 0.05, {}))
        if self.t_par > 0:
            out.append(("drop", self.t_par + self.par_dur * 0.5, 0.08, {}))
        if self.t_blue > 0:
            out.append(("shimmer", self.t_blue, 0.08, {}))
        return out

    def cell(self, i):
        r, cc = divmod(i, self.cols)
        g = self.gap / 2
        return skia.Rect.MakeXYWH(self.x0 + cc * self.p + g, self.y0 + r * self.p + g, self.p - self.gap, self.p - self.gap)

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or t < self.t_in:
            return
        if self.dim:
            a *= 1 - (1 - self.dim[2]) * ramp(t, self.dim[0], 0.4) * (1 - ramp(t, self.dim[1], 0.4))
        v = res.view
        R = self.rect()
        # the border: hazard tape (yellow / black diagonal), drawn on
        if t >= self.t_border:
            ub = ease_out_cubic(ramp(t, self.t_border, 0.5)) if self.t_border > 0 else 1.0
            bw = 44.0
            rr = R.makeOutset(bw * 1.6, bw * 1.6)
            per = skia.Path(); per.addRect(rr)
            q = partial_path(per, ub)
            c.drawPath(q, _stroke((0, 0, 0), 0.5 * a, bw * 1.2))
            c.drawPath(q, _stroke((236, 186, 0), 0.95 * a, bw))
            dash = _stroke((20, 20, 20), 0.95 * a, bw)
            dash.setPathEffect(skia.DashPathEffect.Make([bw * 1.1, bw * 1.1], 0))
            c.drawPath(q, dash)
        if t < self.t_slots:
            return
        sq_img = tex(res, "square", 128)
        par_img = tex(res, "parcel", 256)
        sq_p = tint((0.5, 0.56, 0.64))
        vis0 = max(0, int((v.top() - self.y0) / self.p) - 1)
        vis1 = min(self.rows, int((v.bottom() - self.y0) / self.p) + 2)
        if vis1 <= vis0:
            return
        # a glow over the blue band (bloom), once lit
        if t >= self.t_blue:
            kb = ease_out_cubic(ramp(t, self.t_blue, self.blue_dur + 0.3))
            bx0, by0, bx1, by1 = self.blue_box()
            gp = paint(ICE, 0.34 * kb * a, blur=120)
            gp.setBlendMode(skia.BlendMode.kScreen)
            c.drawRect(skia.Rect.MakeLTRB(bx0 - 60, by0 - 60, bx1 + 60, by1 + 60), gp)
        slot = paint((140, 162, 186), 0.8 * a, stroke=7)
        slotf = paint((120, 145, 170), 0.2 * a)
        for i in range(vis0 * self.cols, min(self.n, vis1 * self.cols)):
            r_ = i // self.cols
            cr = self.cell(i)
            ts = self.t_slots + (r_ / max(1, self.rows - 1)) * self.slot_dur
            if t < ts:
                continue
            sa = ramp(t, ts, 0.12)
            kf = max(0.0, min(1.0, min(self.total, i + 1) - i))             # this square's share of the field
            sl = skia.Rect.MakeLTRB(cr.left(), cr.top(), cr.left() + cr.width() * kf, cr.bottom())
            slot.setAlphaf(0.8 * a * sa); slotf.setAlphaf(0.2 * a * sa)
            c.drawRect(sl, slotf)
            c.drawRect(sl, slot)
            k0 = max(0.0, min(1.0, self.kraft - i))                         # parcel share (from the left)
            b_ = max(0.0, min(1.0, self.total - i)) - k0                     # blue share (after it)
            if k0 > 0 and t >= self.t_par:
                kr_r = max(1, int(math.ceil(self.kraft / self.cols)) - 1)
                tp = self.t_par + min(1.0, r_ / kr_r) * self.par_dur
                if t >= tp:
                    u = ease_out_cubic(ramp(t, tp, 0.16))
                    pa = ramp(t, tp, 0.06) * a
                    c.save()
                    c.clipRect(skia.Rect.MakeLTRB(cr.left() - 30, cr.top() - 30, cr.left() + cr.width() * k0, cr.bottom() + 30))
                    sc = 1.25 - 0.25 * u
                    cx_, cy_ = cr.centerX(), cr.centerY()
                    c.translate(cx_, cy_); c.scale(sc, sc); c.translate(-cx_, -cy_)
                    c.drawRect(cr.makeOffset(8, 12), paint((0, 0, 0), 0.5 * pa, blur=8))
                    pp = skia.Paint(AntiAlias=True); pp.setAlphaf(pa)
                    c.drawImageRect(par_img, cr, SAMPLING, pp)
                    c.restore()
            if b_ > 0.001 and t >= self.t_blue:
                nb = max(1, self.b1 - self.b0 - 1)
                tb = self.t_blue + min(1.0, max(0, r_ - self.b0) / nb) * self.blue_dur
                if t >= tb:
                    u = ramp(t, tb, 0.18)
                    fl = 0.9 + 0.1 * math.sin(t * 2.1 + i * 0.37)
                    c.save()
                    c.clipRect(skia.Rect.MakeLTRB(cr.left() + cr.width() * k0, cr.top(), cr.left() + cr.width() * (k0 + b_), cr.bottom()))
                    c.drawRect(cr, paint(mix((18, 60, 96), PLENUM, u * fl), a))
                    sq_p.setAlphaf(a)
                    c.drawImageRect(sq_img, cr, SAMPLING, sq_p)
                    if u < 1.0:
                        c.drawRect(cr, paint((255, 255, 255), 0.6 * (1 - u) * a))
                    c.restore()


class Grid100(It):
    """Ten by ten $1 squares: outlines from t_in; `fill` of them (a partial last one) fill in from t_fill over dur,
    top-left first, as blue tiles (kind 'blue') or parcels (kind 'parcel')."""
    z = 50

    def __init__(self, x0, y0, pitch, t_in, fill, t_fill, kind, dur=0.6, gap=14.0):
        super().__init__(t_in, None, None, True)
        self.x0, self.y0, self.p, self.fill, self.t_fill, self.kind, self.dur, self.gap = x0, y0, pitch, fill, t_fill, kind, dur, gap

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x0 - 300, self.y0 - 300, self.p * 10 + 600, self.p * 10 + 600)

    def cues(self):
        return [("ticks", self.t_in, 0.04, {}), ("shimmer" if self.kind == "blue" else "drop", self.t_fill + self.dur * 0.6, 0.07, {})]

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or t < self.t_in:
            return
        g = self.gap / 2
        slot = paint((140, 162, 186), 0.8 * a, stroke=6)
        slotf = paint((120, 145, 170), 0.2 * a)
        img = tex(res, "square", 128) if self.kind == "blue" else tex(res, "parcel", 256)
        sp = tint((0.5, 0.56, 0.64)) if self.kind == "blue" else skia.Paint(AntiAlias=True)
        nf = int(math.ceil(self.fill - 1e-9))
        for i in range(100):
            r_, cc = divmod(i, 10)
            ts = self.t_in + (r_ / 9) * 0.3
            if t < ts:
                continue
            cr = skia.Rect.MakeXYWH(self.x0 + cc * self.p + g, self.y0 + r_ * self.p + g, self.p - self.gap, self.p - self.gap)
            sa = ramp(t, ts, 0.12)
            slot.setAlphaf(0.8 * a * sa); slotf.setAlphaf(0.2 * a * sa)
            c.drawRect(cr, slotf)
            c.drawRect(cr, slot)
            if i < nf and t >= self.t_fill:
                tf_ = self.t_fill + (i / max(1, nf - 1)) * self.dur
                if t < tf_:
                    continue
                kf = min(1.0, self.fill - i)
                u = ramp(t, tf_, 0.14)
                c.save()
                c.clipRect(skia.Rect.MakeLTRB(cr.left(), cr.top() - 20, cr.left() + cr.width() * kf, cr.bottom() + 20))
                if self.kind == "blue":
                    c.drawRect(cr, paint(mix((18, 60, 96), PLENUM, u), a))
                    sp.setAlphaf(a)
                    c.drawImageRect(img, cr, SAMPLING, sp)
                    if u < 1:
                        c.drawRect(cr, paint((255, 255, 255), 0.6 * (1 - u) * a))
                else:
                    sc = 1.25 - 0.25 * ease_out_cubic(u)
                    cx_, cy_ = cr.centerX(), cr.centerY()
                    c.translate(cx_, cy_); c.scale(sc, sc); c.translate(-cx_, -cy_)
                    c.drawRect(cr.makeOffset(8, 12), paint((0, 0, 0), 0.5 * a * u, blur=8))
                    sp.setAlphaf(a * min(1.0, u * 3))
                    c.drawImageRect(img, cr, SAMPLING, sp)
                c.restore()


class ShareBar(It):
    """A thin bar (the whole) with its share lit in `rgb` (static, for the hook)."""
    z = 66

    def __init__(self, x0, y, w, h, frac, rgb, pulse=None):
        super().__init__(-5.0, None, None, False)
        self.x0, self.y, self.w, self.h, self.frac, self.rgb, self.pulse = x0, y, w, h, frac, rgb, pulse

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, self.y - 200, self.x0 + self.w + 200, self.y + self.h + 200)

    def draw(self, c, res, t):
        r = skia.Rect.MakeXYWH(self.x0, self.y, self.w, self.h)
        c.drawRect(r.makeOffset(10, 16), paint((0, 0, 0), 0.5, blur=12))
        c.drawRect(r, paint((30, 38, 48), 0.95))
        f = skia.Rect.MakeXYWH(self.x0, self.y, self.w * self.frac, self.h)
        c.drawRect(f, paint(self.rgb, 1.0))
        c.drawRect(f, lin(0, self.y, 0, self.y + self.h, [(255, 255, 255, 70), (255, 255, 255, 0), (0, 0, 0, 40)]))
        if self.pulse is not None:
            k = bump(t, self.pulse, 0.05, 0.7)
            if k > 0.01:
                add_glow(c, f.right(), f.centerY(), 420.0, self.rgb, 0.5 * k, 0.4)
                c.drawRect(f, paint((255, 255, 255), 0.45 * k))
        c.drawRect(r, paint((150, 170, 190), 0.6, stroke=6))


# ------------------------------------------------------------------ type
class Sten(It):
    """Floor-stencil words (Oxanium). (x, y) = anchor (align) and BASELINE. land = t: from t_in a dim placeholder ph
    (if given) until t, then the text with a flash and a press-in; appear: 'wipe' (left to right, digit-free text
    only), 'rise', or 'type' (digit-free text only). pulses: flash times (no size change)."""
    z = 70

    def __init__(self, text, x, y, size, t_in=-5.0, rgb=WHITE, font="hall", align="center", track=0.02, land=None,
                 ph=None, appear="wipe", dur=0.35, max_w=None, t_out=None, away=None, sound=True, gain=0.08, z=None,
                 alpha=1.0, pulses=(), glow=None, dim=None):
        super().__init__(t_in, t_out, z, sound)
        self.text, self.x, self.y, self.size, self.rgb, self.font = text, x, y, size, rgb, font
        self.align, self.track, self.land, self.ph, self.appear, self.dur = align, track, land, ph, appear, dur
        self.max_w, self.away, self.gain, self.alpha, self.pulses, self.glow, self.dim = \
            max_w, away, gain, alpha, pulses, glow, dim
        if appear in ("wipe", "type") and t_in > 0 and land is None:
            assert not any(ch.isdigit() for ch in text), "figures land whole, never wiped or typed on"

    def sz(self):
        s = self.size
        if self.max_w:
            s = min(s, min(fit(x, self.max_w, self.font, self.track) for x in [self.text] + ([self.ph] if self.ph else [])))
        return s

    def width(self):
        return mw(self.text, self.sz(), self.font, self.track)

    def wbox(self):
        s = self.sz()
        w = max(mw(x, s, self.font, self.track) for x in [self.text] + ([self.ph] if self.ph else []))
        x0 = self.x - (w / 2 if self.align == "center" else w if self.align == "right" else 0)
        return x0, self.y - mcap(self.font, s) * 1.05, x0 + w, self.y + s * 0.22

    def bounds(self, res):
        x0, y0, x1, y1 = self.wbox()
        m = self.size * 0.5 + 150
        return skia.Rect.MakeLTRB(x0 - m, y0 - m, x1 + m, y1 + m)

    def cues(self):
        if self.land is not None and self.land > 0:
            return [("pop", self.land, self.gain + 0.04, {})]
        if self.t_in > 0:
            return [("slide" if self.appear == "wipe" else "click" if self.appear == "type" else "pop", self.t_in,
                     self.gain, {})]
        return []

    def draw(self, c, res, t):
        a = self.fade(t) * self.alpha
        if self.dim:
            a *= 1 - (1 - self.dim[2]) * ramp(t, self.dim[0], 0.35) * (1 - ramp(t, self.dim[1], 0.35))
        if a <= 0.01 or (self.t_in > 0 and t < self.t_in):
            return
        text, is_ph, t_land = self.text, False, None
        if self.land is not None:
            if t < self.land:
                if not self.ph:
                    return
                text, is_ph = self.ph, True
            else:
                t_land = self.land
        s = self.sz()
        cap = mcap(self.font, s)
        w_full = mw(text, s, self.font, self.track)
        x0 = self.x - (w_full / 2 if self.align == "center" else w_full if self.align == "right" else 0)
        y = self.y
        clip = None
        if self.t_in > 0 and t_land is None and not is_ph:
            if self.appear == "type":
                n = int(len(text) * ramp(t, self.t_in, self.dur) + 0.999)
                text = text[:n]
                if not text:
                    return
            elif self.appear == "wipe":
                u = ease_out_cubic(ramp(t, self.t_in, self.dur))
                if u < 1.0:
                    clip = skia.Rect.MakeLTRB(x0 - 60, y - cap * 1.4, x0 - 60 + (w_full + 120) * u, y + s * 0.4)
            else:
                a *= ramp(t, self.t_in, 0.2)
                y += (1 - ease_out_cubic(ramp(t, self.t_in, 0.3))) * s * 0.2
        elif is_ph and self.t_in > 0:
            a *= ramp(t, self.t_in, 0.2)
        sc, flash = 1.0, 0.0
        if t_land is not None and t < t_land + 0.5:
            sc = pop_scale(t, t_land, 0.24, 0.09)
            flash = bump(t, t_land, 0.03, 0.35)
            a *= ramp(t, t_land, 0.04)
        for tp in self.pulses:
            flash = max(flash, 0.8 * bump(t, tp, 0.05, 0.6))
        c.save()
        if clip is not None:
            c.clipRect(clip)
        if sc != 1.0:
            cx_, cy_ = x0 + w_full / 2, y - cap / 2
            c.translate(cx_, cy_); c.scale(sc, sc); c.translate(-cx_, -cy_)
        if is_ph:
            dtext(c, res, text, x0, y, s, self.font, paint(GHOSTC, 0.5 * a), self.track)
        else:
            if self.glow:
                gp = paint(self.glow, 0.45 * a, blur=s * 0.10)
                gp.setBlendMode(skia.BlendMode.kScreen)
                dtext(c, res, text, x0, y, s, self.font, gp, self.track)
            dtext(c, res, text, x0 + s * 0.02, y + s * 0.035, s, self.font, paint((0, 0, 0), 0.55 * a, blur=s * 0.03), self.track)
            dtext(c, res, text, x0, y, s, self.font, paint(self.rgb, 0.97 * a), self.track)
            if flash > 0.01:
                fp = paint((255, 255, 255), 0.6 * flash * a)
                fp.setBlendMode(skia.BlendMode.kScreen)
                dtext(c, res, text, x0, y, s, self.font, fp, self.track)
        c.restore()


class Note(It):
    """Small clean type (sources, notes): Red Hat Text, fades in."""
    z = 70

    def __init__(self, text, x, y, size, t_in=-5.0, rgb=MUTE, font="ui", align="center", track=0.03, max_w=None,
                 t_out=None, away=None, z=None):
        super().__init__(t_in, t_out, z, False)
        self.text, self.x, self.y, self.size, self.rgb, self.font = text, x, y, size, rgb, font
        self.align, self.track, self.max_w, self.away = align, track, max_w, away

    def sz(self):
        return min(self.size, fit(self.text, self.max_w, self.font, self.track)) if self.max_w else self.size

    def width(self):
        return mw(self.text, self.sz(), self.font, self.track)

    def bounds(self, res):
        w = self.width()
        x0 = self.x - (w / 2 if self.align == "center" else w if self.align == "right" else 0)
        return skia.Rect.MakeLTRB(x0 - 300, self.y - self.size * 1.5, x0 + w + 300, self.y + self.size)

    def draw(self, c, res, t):
        a = self.fade(t) * (ramp(t, self.t_in, 0.25) if self.t_in > 0 else 1.0)
        if a <= 0.01 or (self.t_in > 0 and t < self.t_in):
            return
        s = self.sz()
        dtext(c, res, self.text, self.x, self.y, s, self.font, paint((0, 0, 0), 0.6 * a, blur=s * 0.12), self.track,
              self.align)
        dtext(c, res, self.text, self.x, self.y, s, self.font, paint(self.rgb, a), self.track, self.align)


class Label(It):
    """A white thermal asset label (Red Hat Mono, black), with a little barcode at its right end. (x, y) = anchor
    (align) and TOP. It feeds out of the printer from the left at t_in; text with figures appears once it is out."""
    z = 72

    def __init__(self, text, x, y, size, t_in=-5.0, align="left", rot=0.0, rgb=LABEL, ink=INK, font="labb",
                 bar=True, t_out=None, away=None, sound=True, z=None, max_w=None, dim=None):
        super().__init__(t_in, t_out, z, sound)
        self.text, self.x, self.y, self.size, self.align, self.rot = text, x, y, size, align, rot
        self.rgb, self.ink, self.font, self.bar, self.away, self.max_w, self.dim = rgb, ink, font, bar, away, max_w, dim

    def sz(self):
        if self.max_w:
            return min(self.size, fit(self.text, self.max_w - (2 * 0.55 + (1.5 if self.bar else 0)) * self.size, self.font, 0.02))
        return self.size

    def rect(self):
        s = self.sz()
        w = mw(self.text, s, self.font, 0.02) + 2 * 0.55 * s + (1.5 * s if self.bar else 0)
        h = s * 1.7
        x0 = self.x - (w / 2 if self.align == "center" else w if self.align == "right" else 0)
        return x0, self.y, x0 + w, self.y + h

    def bounds(self, res):
        x0, y0, x1, y1 = self.rect()
        return skia.Rect.MakeLTRB(x0 - 300, y0 - 300, x1 + 300, y1 + 300)

    def cues(self):
        return [("click", self.t_in, 0.07, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        a = self.fade(t)
        if self.dim:
            a *= 1 - (1 - self.dim[2]) * ramp(t, self.dim[0], 0.35) * (1 - ramp(t, self.dim[1], 0.35))
        if a <= 0.01 or (self.t_in > 0 and t < self.t_in):
            return
        x0, y0, x1, y1 = self.rect()
        u = ease_out_cubic(ramp(t, self.t_in, 0.22)) if self.t_in > 0 else 1.0
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        s = self.sz()
        c.save()
        c.translate(cx, cy); c.rotate(self.rot); c.translate(-cx, -cy)
        xe = x0 + (x1 - x0) * u
        rr = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, xe, y1), s * 0.18, s * 0.18)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0 + 10, y0 + 16, xe + 10, y1 + 16), s * 0.18, s * 0.18),
                    paint((0, 0, 0), 0.5 * a, blur=14))
        c.drawRRect(rr, paint(self.rgb, a))
        c.drawRRect(rr, lin(0, y0, 0, y1, [(255, 255, 255, int(50 * a)), (255, 255, 255, 0), (0, 0, 0, int(28 * a))]))
        has_digit = any(ch.isdigit() for ch in self.text)
        ta = a * (ramp(t, self.t_in + 0.19, 0.06) if (has_digit and self.t_in > 0) else 1.0)
        c.save(); c.clipRect(skia.Rect.MakeLTRB(x0, y0 - 50, xe, y1 + 50))
        if ta > 0.01:
            dtext(c, res, self.text, x0 + 0.55 * s, cy + mcap(self.font, s) / 2, s, self.font, paint(self.ink, 0.94 * ta), 0.02)
        if self.bar:
            bx = x1 - 1.35 * s
            k = 0
            while bx < x1 - 0.3 * s:
                bw = (1 + int(hsh(k, 9) * 3)) * s * 0.028
                c.drawRect(skia.Rect.MakeLTRB(bx, y0 + 0.3 * s, bx + bw, y1 - 0.3 * s), paint(self.ink, 0.85 * a))
                bx += bw + s * 0.035 * (1 + int(hsh(k, 8) * 2))
                k += 1
        c.restore()
        c.restore()


class Plate(It):
    """A dark see-through plate behind type that sits over a busy field."""
    z = 65

    def __init__(self, x0, y0, x1, y1, t_in, a=0.78, t_out=None):
        super().__init__(t_in, t_out, None, False)
        self.r, self.al = skia.Rect.MakeLTRB(x0, y0, x1, y1), a

    def bounds(self, res):
        return self.r.makeOutset(300, 300)

    def draw(self, c, res, t):
        a = self.fade(t) * (ramp(t, self.t_in, 0.25) if self.t_in > 0 else 1.0)
        if a <= 0.01 or t < self.t_in:
            return
        rr = skia.RRect.MakeRectXY(self.r, 60, 60)
        c.drawRRect(rr, paint((4, 8, 14), self.al * a, blur=30))
        c.drawRRect(rr, paint((4, 8, 14), self.al * 0.6 * a))


class Strike(It):
    """A red line drawn through a word at t_in."""
    z = 73

    def __init__(self, x0, y, x1, t_in, w=60.0, rgb=RED):
        super().__init__(t_in, None, None, True)
        self.x0, self.y, self.x1, self.w, self.rgb = x0, y, x1, w, rgb

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, self.y - 300, self.x1 + 200, self.y + 300)

    def cues(self):
        return [("snip", self.t_in, 0.08, {})]

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        u = ease_out_cubic(ramp(t, self.t_in, 0.22))
        xe = self.x0 + (self.x1 - self.x0) * u
        c.drawLine(self.x0 + 10, self.y + 16, xe + 10, self.y - 24 + 16, paint((0, 0, 0), 0.5, stroke=self.w, blur=10))
        c.drawLine(self.x0, self.y, xe, self.y - 24 * u, paint(self.rgb, 0.95, stroke=self.w))


# ------------------------------------------------------------------ frame furniture
class Band(Item):
    """Bottom: from y down, the plain floor, darkened (captions and fixed lines). Top: a dark fade (player icons)."""
    z = 95

    def __init__(self, y, top, soft=0.022):
        super().__init__(-5.0, None, None, False)
        self.y, self.top, self.soft = y, top, soft

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, Hh = size.width(), size.height()
        m = c.getTotalMatrix()
        c.save(); c.resetMatrix()
        if self.top:
            y0, y1 = Hh * (self.y + self.soft / 2), Hh * (self.y - self.soft / 2)
            r = skia.Rect.MakeLTRB(0, 0, W, y0)
        else:
            y0, y1 = Hh * (self.y - self.soft / 2), Hh * (self.y + self.soft / 2)
            r = skia.Rect.MakeLTRB(0, y0, W, Hh)
        c.saveLayer(r, None)
        c.drawRect(r, paint(BG, 1.0))
        if not self.top:
            c.save(); c.clipRect(r); c.setMatrix(m)
            floor_base(c, res, res.view)
            c.restore()
            c.drawRect(r, lin(0, y0, 0, Hh, [(0, 0, 0, 130), (0, 0, 0, 170), (0, 0, 0, 200)], [0.0, 0.3, 1.0]))
        else:
            c.drawRect(r, paint((0, 0, 0), 0.6))
        mk = lin(0, y0, 0, y1, [(0, 0, 0, 0), (0, 0, 0, 255)])
        mk.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(skia.Rect.MakeLTRB(0, min(y0, y1), W, max(y0, y1)), mk)
        c.restore()
        c.restore()


class Disclaimer(Item):
    """The fixed lines just under the scene, all film long."""
    z = 97

    def __init__(self, lines, frac_y=0.684, size_frac=0.0158, gap=0.024):
        super().__init__(-5.0, None, None, False)
        self.lines, self.fy, self.fs, self.gap = lines, frac_y, size_frac, gap

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, Hh = size.width(), size.height()
        c.save(); c.resetMatrix()
        fs = min([Hh * self.fs] + [fit(s, 0.78 * W, "ui", 0.0) for s in self.lines])
        for i, s in enumerate(self.lines):
            x, y = 0.465 * W, Hh * (self.fy + i * self.gap)
            dtext(c, res, s, x, y, fs, "ui", paint((0, 0, 0), 0.85, blur=fs * 0.25), 0.0, "center")
            dtext(c, res, s, x, y, fs, "ui", paint((232, 236, 240), 0.92), 0.0, "center")
        c.restore()


# ------------------------------------------------------------------ the film
def build_film(doc):
    global LOOP
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    LOOP = math.floor(dur * 30) / 30
    BOARD.make()
    look = dict(board="charcoal.png", bg=BG, grade=(0.99, 1.0, 1.02), grain=0.02, glow=0.26, vignette=0.6, curve=0.14,
                dim=DIM)
    film = Film(dur, fps=30, look=look)
    kit.use_look("night")
    film.fade_in, film.fade_out = 0.0, 0.0                       # the last frame IS the first frame
    film.room_tone = []
    add = film.add
    film._frames = []

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.16, zmax=1.6, radius=None, va="center"):
        zw, zh = (RIGHT_F - LEFT_F) * FW / (x1 - x0), (BOT_F - TOP_F) * FH / (y1 - y0)
        z = min(zmax, zw, zh) * k
        film._frames.append((round(t, 2), round(zw, 3), round(zh, 3)))
        cx = (x0 + x1) / 2 + (0.5 - (LEFT_F + RIGHT_F) / 2) * FW / z
        cy = (y0 + y1) / 2 + (0.5 - (TOP_F + BOT_F) / 2) * FH / z
        if va == "bottom":
            cy = y1 + (0.5 - BOT_F) * FH / z
        elif va == "top":
            cy = y0 + (0.5 - TOP_F) * FH / z
        film.cam(t, cx, cy, z, rot)
        lx, ly = light or ((x0 + x1) / 2, (y0 + y1) / 2)
        film.focus(t, lx, ly, radius or 0.7 * FH / z, strength)
        return z

    hold0 = math.ceil((dur - 0.6) * 30) / 30

    # ------------------------------------------------------------ word times
    t1_18, t1_57, t1_op = W(1, "Eighteen"), W(1, "Fifty-seven"), W(1, "operating")
    t2_never, t2_see = W(2, "never"), W(2, "see")
    t3_picture, t3_boxes, t3_door = W(3, "picture"), W(3, "boxes"), W(3, "doorstep")
    t4_twenty, t4_sales, t4_seven, t4_dollars = W(4, "twenty"), W(4, "sales"), W(4, "seven"), W(4, "dollars")
    t5_stores, t5_ads, t5_prime, t5_five = W(5, "Stores"), W(5, "ads"), W(5, "Prime"), W(5, "five")
    t6_web, t6_serv, t6_comp, t6_cos = W(6, "Web"), W(6, "Services"), W(6, "computing"), W(6, "companies")
    t7_one, t7_just, t7_18 = W(7, "one"), W(7, "Just"), W(7, "eighteen")
    t8_follow, t8_profit = W(8, "follow"), W(8, "profit")
    t9_80, t9_op = W(9, "eighty"), W(9, "operating")
    t10_aws, t10_45, t10_57 = W(10, "AWS"), W(10, "forty-five"), W(10, "Fifty-seven")
    t11_every, t11_cloud, t11_35, t11_profit = W(11, "Every"), W(11, "cloud"), W(11, "thirty-five"), W(11, "profit")
    t12_store, t12_six = W(12, "store"), W(12, "six")
    t13_und, t13_profit, t13_sales = W(13, "understand"), W(13, "profit"), W(13, "sales")
    t14_part, t14_never = W(14, "part"), W(14, "never")

    # ============================================================ the world
    floor = Floor()
    film.items[film.items.index(film.board)] = floor
    film.board = floor

    # ============================================================ HOOK (frame 0; line 1; the loop)
    q_size = min(560.0, fit(F.Q_TXT[1], 3120, "hall", 0.02))
    add(Sten(F.Q_TXT[0], 0.0, -2330.0, q_size, max_w=3120))
    add(Sten(F.Q_TXT[1], 0.0, -2330.0 + q_size * 1.18, q_size, max_w=3120))
    add(Label(F.HOOK_KICK, 0.0, -1400.0, 155.0, align="center", rot=-0.8))
    HX = 830.0
    n_size = min(fit(F.HOOK_SALES, 1400, "hall", 0.02), fit(F.HOOK_OI, 1400, "hall", 0.02), 900.0)
    NY = -110.0
    add(Sten(F.HOOK_SALES, -HX, NY, n_size, pulses=(t1_18 - 0.02,)))
    add(Sten(F.HOOK_OI, HX, NY, n_size, rgb=ICE, glow=ICE, pulses=(t1_57 - 0.02,)))
    lab_s = 205.0
    add(Sten(F.HOOK_SALES_LAB, -HX, NY + 360.0, lab_s, font="hallm", max_w=1450))
    add(Sten("OF OPERATING", HX, NY + 360.0, lab_s, font="hallm", max_w=1450))
    add(Sten("PROFIT", HX, NY + 360.0 + lab_s * 1.2, lab_s, font="hallm", max_w=1450))
    assert F.HOOK_OI_LAB == "OF OPERATING PROFIT"
    bar_y = NY + 360.0 + lab_s * 1.2 + 200.0
    add(ShareBar(-HX - 700.0, bar_y, 1400.0, 110.0, F.AWS_SALES_SHARE, (224, 230, 236), pulse=t1_18 + 0.05))
    add(ShareBar(HX - 700.0, bar_y, 1400.0, 110.0, F.AWS_OI_SHARE, ICE, pulse=t1_57 + 0.05))
    add(Note(F.HOOK_SRC, 0.0, bar_y + 450.0, 132.0, max_w=3100))
    bA = (-1750.0, -2330.0 - mcap("hall", q_size) - 80.0, 1750.0, bar_y + 510.0)

    # ============================================================ UNDER THE FLOOR (lines 2-3)
    HOLE_X, HOLE_Y = 1 * TILE, 6 * TILE                                    # tiles (0..1, 5..6): centre (600, 3600)
    hole = add(Hole(HOLE_X, HOLE_Y, t2_never - 0.1, n=2))
    add(LiftedTile(HOLE_X + 250.0, HOLE_Y + 1050.0, 11.0))
    add(LiftedTile(HOLE_X - 420.0, HOLE_Y + 1180.0, -7.0))
    u_away = (L(4) - 0.2, None)
    add(Sten(F.UNDER_TXT, HOLE_X, HOLE_Y - 780.0, 210.0, font="hallm", t_in=t2_never - 0.15, max_w=1550, rgb=ICE,
             away=u_away))
    PX, PY = -1000.0, 3600.0
    add(Parcel(PX, PY, 1250.0, 980.0, -4.0, t3_boxes - 0.05))
    add(Sten(F.SEE_TXT, PX, HOLE_Y - 780.0, 210.0, font="hallm", t_in=t3_picture - 0.1, max_w=1400, rgb=KRAFT_T,
             away=u_away))
    bU2 = (HOLE_X - 950.0, HOLE_Y - 780.0 - 240.0, HOLE_X + 950.0, HOLE_Y + 1550.0)
    bU3 = (-1720.0, HOLE_Y - 780.0 - 240.0, 1720.0, HOLE_Y + 1550.0)

    # ============================================================ SALES: the 716.9-square field (lines 4-7)
    P_ = 122.0
    fx0 = -F.SQ_COLS * P_ / 2
    fy0 = 7000.0
    t_sl = t4_twenty + 0.25
    sales = add(Field(fx0, fy0, P_, F.SQ_COLS, F.STORE_SQ, F.AWS_SQ, t_border=L(4) - 0.2, t_slots=t_sl,
                      t_par=t5_stores - 0.05, t_blue=t6_web - 0.05, slot_dur=max(0.8, t4_dollars - t_sl), par_dur=max(0.4, t5_five - t5_stores - 0.15),
                      blue_dur=0.5))
    s_head = add(Sten(F.SALES_HEAD, 0.0, 6250.0, 520.0, land=t4_seven - 0.03, ph=F.SALES_PH, t_in=L(4) - 0.1, max_w=3300,
                      gain=0.1))
    add(Note(F.SALES_SUB, 0.0, 6470.0, 150.0, t_in=t4_sales, max_w=3300))
    add(Label(F.SQ_KEY, 0.0, 6560.0, 125.0, t_in=t_sl + 0.3, align="center"))
    # the store side (line 5): a plate in the middle of the parcels
    kr_bot = sales.row_y(int(F.STORE_SQ // F.SQ_COLS))
    add(Plate(-1230.0, 7730.0, 1230.0, 9270.0, t5_ads, a=0.72))
    add(Label(F.STORE_LAB, 0.0, 7820.0, 135.0, t_in=t5_ads - 0.05, align="center", bar=False, rgb=KRAFT_T))
    add(Sten(F.STORE_TXT, 0.0, 8820.0, 760.0, rgb=KRAFT_T, land=t5_five - 0.03, ph=F.STORE_PH, t_in=t5_ads, max_w=2500,
             gain=0.1))
    add(Note(F.STORE_SRC, 0.0, 9150.0, 118.0, t_in=t5_five + 0.1, max_w=2500))
    # AWS (lines 6-7): below the field
    fy1 = sales.row_y(sales.rows)
    add(Label(F.AWS_LAB, fx0, fy1 + 170.0, 140.0, t_in=t6_web - 0.05, rgb=(200, 236, 255)))
    add(Note(F.AWS_SUB, fx0, fy1 + 560.0, 130.0, t_in=t6_comp, align="left", rgb=(170, 210, 236)))
    add(Sten(F.AWS_TXT, fx0, fy1 + 1080.0, 400.0, rgb=ICE, land=t7_one - 0.03, ph=F.AWS_PH, t_in=t6_cos, align="left",
             gain=0.1))
    pct_x = fx0 + F.SQ_COLS * P_
    add(Sten(F.AWS_PCT_TXT, pct_x, fy1 + 1080.0, 640.0, rgb=ICE, glow=ICE, land=t7_18 - 0.03, ph="??%", t_in=t7_one,
             align="right", gain=0.12))
    add(Sten(F.AWS_PCT_LAB, pct_x, fy1 + 1300.0, 180.0, font="hallm", t_in=t7_18 + 0.05, align="right", appear="rise"))
    bS4 = (-1750.0, 6250.0 - mcap("hall", s_head.sz()) - 80.0, 1750.0, fy1 + 120.0)
    bS6 = (-1750.0, 7640.0, 1750.0, fy1 + 1360.0)

    # ============================================================ PROFIT: 80 squares at the same scale (lines 8-10)
    BX = 5000.0
    ox0 = BX - F.OI_COLS * P_ / 2
    oy0 = 8150.0
    oi = add(Field(ox0, oy0, P_, F.OI_COLS, F.STORE_OI_B, F.AWS_OI_SQ, t_border=t8_profit - 0.1, t_slots=t9_80 - 0.35,
                   t_par=t10_aws - 0.05, t_blue=t10_aws + 0.25, slot_dur=0.3, par_dur=0.35, blue_dur=0.35))
    o_head = add(Sten(F.OI_HEAD, BX, 7480.0, 640.0, land=t9_80 - 0.03, ph=F.OI_PH, t_in=t8_profit + 0.1, max_w=3300,
                      gain=0.1))
    add(Note(F.OI_SUB, BX, 7700.0, 150.0, t_in=t9_op, max_w=3300))
    add(Label(F.OI_KEY, BX, 7780.0, 112.0, t_in=t9_80 + 0.1, align="center"))
    oy1 = oi.row_y(oi.rows)
    add(Sten(F.AWS_OI_TXT, BX, oy1 + 500.0, 380.0, rgb=ICE, land=t10_45 - 0.03, ph=F.AWS_OI_PH, t_in=t10_aws, max_w=3300,
             gain=0.1))
    add(Sten(F.OI_PCT_TXT, BX, oy1 + 1420.0, 900.0, rgb=ICE, glow=ICE, land=t10_57 - 0.03, ph="??%", t_in=t10_45,
             max_w=3300, gain=0.14))
    add(Sten(F.OI_PCT_LAB, BX, oy1 + 1680.0, 210.0, font="hallm", t_in=t10_57 + 0.05, appear="rise", max_w=3300))
    add(Note(F.STORE_OI_TXT, BX, oy1 + 1920.0, 140.0, t_in=t10_57 + 0.25, rgb=KRAFT_T, max_w=3300))
    bP = (BX - 1700.0, 7480.0 - mcap("hall", o_head.sz()) - 80.0, BX + 1700.0, oy1 + 2000.0)

    # ============================================================ WHY: per $100 of sales (lines 11-12)
    GP = 150.0
    gl_x0, gr_x0 = BX - 150.0 - 10 * GP, BX + 150.0
    gy0 = 3050.0
    add(Sten(F.PER_HEAD, BX, 2100.0, 380.0, t_in=L(11) - 0.1, max_w=3300))
    add(Note(F.PER_SUB, BX, 2340.0, 150.0, t_in=L(11) + 0.1, max_w=3300))
    add(Label(F.PER_KEY, BX, 2440.0, 112.0, t_in=t11_every + 0.1, align="center"))
    add(Sten(F.PER_AWS_LAB, gl_x0 + 5 * GP, gy0 - 110.0, 210.0, font="hallm", rgb=ICE, t_in=t11_cloud - 0.1, max_w=1480))
    add(Grid100(gl_x0, gy0, GP, t11_every - 0.05, F.PER100_SQ_AWS, t11_35 - 0.55, "blue", dur=0.5))
    add(Sten(F.PER_AWS_TXT, gl_x0 + 5 * GP, gy0 + 10 * GP + 640.0, 560.0, rgb=ICE, glow=ICE, land=t11_35 - 0.03,
             ph=F.PER_AWS_PH, t_in=t11_cloud, max_w=1480, gain=0.12))
    add(Sten(F.PER_STORE_LAB, gr_x0 + 5 * GP, gy0 - 110.0, 210.0, font="hallm", rgb=KRAFT_T, t_in=L(12) - 0.1,
             max_w=1480))
    add(Grid100(gr_x0, gy0, GP, L(12) - 0.05, F.PER100_SQ_STORE, t12_six - 0.3, "parcel", dur=0.25))
    add(Sten(F.PER_STORE_TXT, gr_x0 + 5 * GP, gy0 + 10 * GP + 640.0, 560.0, rgb=KRAFT_T, land=t12_six - 0.03,
             ph=F.PER_STORE_PH, t_in=t12_store, max_w=1480, gain=0.12))
    add(Note(F.PER_SRC, BX, gy0 + 10 * GP + 900.0, 118.0, t_in=t12_six + 0.2, max_w=3300))
    bW = (BX - 1700.0, 2100.0 - mcap("hall", 380.0) - 80.0, BX + 1700.0, gy0 + 10 * GP + 980.0)

    # ============================================================ LESSON (lines 13-14)
    LY_P, LY_S = -1500.0, -200.0
    pr = add(Sten(F.LESSON[0].rstrip(",").split()[-1], BX, LY_P, 1000.0, rgb=FIBRE, glow=FIBRE, t_in=t13_profit - 0.08,
                  appear="rise", max_w=3200, gain=0.1))
    assert pr.text == "PROFIT" and F.LESSON[1].split()[-1] == "SALES"
    add(Label(F.LESSON_LAB, BX, LY_P - 1250.0, 140.0, t_in=L(13) - 0.1, align="center", rot=0.8))
    sl = add(Sten("SALES", BX, LY_S, 700.0, t_in=t13_und, appear="rise", max_w=3200, dim=(t13_sales + 0.1, 1e9, 0.45)))
    sw = sl.width()
    add(Strike(BX - sw / 2 - 120.0, LY_S - mcap("hall", sl.sz()) * 0.45, BX + sw / 2 + 120.0, t13_sales - 0.02, w=70.0))
    bL = (BX - 1700.0, LY_P - 1300.0, BX + 1700.0, LY_S + 300.0)

    # ============================================================ the fibre (lines 8, 11, 13)
    FY = oy0 + 4 * P_ + 20.0
    FXC = 3080.0
    TIP = 1.5 * 140.0
    add(Fibre([(fx0 + F.SQ_COLS * P_ + 120.0, FY), (ox0 - 90.0 - TIP, FY)], t_in=t8_follow - 0.1,
              dur=max(0.5, t8_profit - t8_follow + 0.3), arrow=True))
    add(Fibre([(FXC, FY), (FXC, gy0 + 5 * GP), (gl_x0 - 30.0 - TIP, gy0 + 5 * GP)], t_in=L(11) - 0.55, dur=0.6, arrow=True))
    pw = pr.width()
    add(Fibre([(FXC, gy0 + 5 * GP), (FXC, LY_P - mcap("hall", pr.sz()) * 0.5), (BX - pw / 2 - 70.0 - TIP, LY_P - mcap("hall", pr.sz()) * 0.5)],
              t_in=L(13) - 0.45, dur=max(0.5, t13_profit - L(13) + 0.3), arrow=True))

    # ============================================================ set dressing: racks, cold-aisle tiles
    racks = []
    for k in range(-4, 13):
        y = k * 1020.0 + 300.0
        racks.append((4 * TILE + TILE / 2 + 30.0, y, 600.0, 1000.0, "l"))          # x 2400..3000, LEDs face the aisle
        racks.append((-4 * TILE - TILE / 2, y, 600.0, 1000.0, "r"))                # x -3000..-2400
        racks.append((13 * TILE + TILE / 2, y, 600.0, 1000.0, "l"))                # x 7800..8400
    add(Racks(racks))
    perf = []
    for j in range(-8, 22):
        if j % 2 == 0:
            perf.append((3, j))                                                    # x 1800..2400
            perf.append((-4, j))                                                   # x -2400..-1800
        if j % 2 == 1:
            perf.append((12, j))                                                   # x 7200..7800
    add(PerfTiles(perf, 0.8))

    # ============================================================ lights
    def win(a, b, lo=0.55):
        return [(-5.0, lo), (a - 0.4, lo), (a, 1.0), (b, 1.0), (b + 0.5, lo)]
    add(Lights([
        (0.0, -900.0, 4200.0, COOL, 0.16, 1.1, [(-5.0, 1.0)]),
        (300.0, 3400.0, 3000.0, COOL, 0.14, 1.0, win(L(2), E(3) + 0.3)),
        (0.0, 8600.0, 4400.0, COOL, 0.15, 1.2, win(L(4), E(8))),
        (BX, 8900.0, 3600.0, COOL, 0.15, 1.15, win(L(8), E(10) + 0.3)),
        (BX, 3700.0, 3600.0, COOL, 0.15, 1.1, win(L(11), E(12) + 0.3)),
        (BX, -900.0, 3600.0, COOL, 0.15, 1.1, win(L(13), hold0 - 1.0)),
        (-830.0, -250.0, 1600.0, (255, 255, 255), 0.05, 1.0, [(-5.0, 1.0)]),
        (830.0, -250.0, 1800.0, ICE, 0.10, 1.0, [(-5.0, 1.0)]),
    ]))

    # ============================================================ camera
    z0 = frame(0.0, *bA, rot=-0.1)
    sh = lambda b, dx: (b[0] + dx, b[1], b[2] + dx, b[3])
    frame(t1_18 + 0.25, *sh(bA, -90.0), rot=-0.25, k=1.03, light=(-HX, NY - 200))
    frame(t1_57 + 0.25, *sh(bA, 90.0), rot=0.1, k=1.035, light=(HX, NY - 200))
    frame(E(1) + 0.05, *sh(bA, 70.0), rot=0.12, k=1.045, light=(HX, NY - 100))
    # UNDER: the hole, then the parcel
    frame(L(2) + 0.35, *bU2, rot=0.06, light=(HOLE_X, HOLE_Y), zmax=1.55)
    frame(E(2) + 0.1, *bU2, rot=0.05, k=1.02, light=(HOLE_X, HOLE_Y), zmax=1.55)
    frame(t3_boxes + 0.15, *bU3, rot=0.03, light=(PX, PY))
    frame(E(3) + 0.1, *bU3, rot=0.02, k=1.015, light=(PX, PY))
    # SALES: the heading and the field, then the blue band
    bS4t = (-1750.0, bS4[1], 1750.0, bS4[1] + 2600.0)
    frame(L(4) + 0.3, *bS4t, rot=-0.06, k=1.04, light=(0, 6400), va="top")
    frame(t4_seven + 0.1, *bS4t, rot=-0.05, k=1.02, light=(0, 6800), va="top")
    frame(t4_dollars + 0.2, *bS4, rot=-0.04, k=1.0, light=(0, 8000))
    frame(E(4) + 0.15, *bS4, rot=-0.038, k=1.005, light=(0, 8400))
    frame(t5_five + 0.2, *bS4, rot=-0.035, k=1.016, light=(0, 8600))
    frame(E(5) + 0.05, *bS4, rot=-0.03, k=1.02, light=(0, 8800))
    frame(t6_serv + 0.3, *bS6, rot=0.04, light=(0, fy1 - 200))
    frame(E(6) + 0.1, *bS6, rot=0.035, k=1.01, light=(0, fy1 + 200))
    frame(t7_18 + 0.2, *bS6, rot=0.03, k=1.018, light=(0, fy1 + 600))
    frame(E(7) + 0.05, *bS6, rot=0.028, k=1.022, light=(0, fy1 + 600))
    # wide: both fields at the same scale, the fibre runs across
    bWide = (fx0 - 150.0, fy0 - 300.0, ox0 + F.OI_COLS * P_ + 250.0, fy1 + 300.0)
    frame(t8_profit + 0.25, *bWide, rot=-0.02, light=(1800, 8700), strength=0.42, radius=4300)
    frame(t9_80 - 0.05, *bWide, rot=-0.02, k=1.03, light=(2300, 8700), strength=0.42, radius=4300)
    # PROFIT
    frame(t9_op + 0.2, *bP, rot=0.04, light=(BX, 8600))
    frame(t10_aws + 0.3, *bP, rot=0.035, k=1.008, light=(BX, 8900))
    frame(t10_57 + 0.2, *bP, rot=0.03, k=1.016, light=(BX, 9600))
    frame(E(10) + 0.25, *bP, rot=0.028, k=1.02, light=(BX, 9600))
    # WHY
    frame(L(11) + 0.3, *bW, rot=-0.04, light=(gl_x0 + 750, 3800))
    frame(t11_35 + 0.2, *bW, rot=-0.035, k=1.01, light=(gl_x0 + 750, 4200))
    frame(L(12) + 0.25, *bW, rot=-0.03, k=1.014, light=(gr_x0 + 750, 4000))
    frame(t12_six + 0.2, *bW, rot=-0.028, k=1.018, light=(gr_x0 + 750, 4200))
    frame(E(12) + 0.15, *bW, rot=-0.026, k=1.02, light=(BX, 4200))
    # LESSON
    frame(t13_und + 0.1, *bL, rot=0.05, light=(BX, -900))
    frame(t13_profit + 0.2, *bL, rot=0.045, k=1.01, light=(BX, LY_P))
    frame(t13_sales + 0.25, *bL, rot=0.04, k=1.018, light=(BX, LY_S - 300))
    frame(E(13) + 0.1, *bL, rot=0.038, k=1.022, light=(BX, -600))
    t_A = hold0 - 0.06
    frame(t_A, *bA, rot=-0.1)

    def wob(t):
        hx = 7 * math.sin(t * 0.83 + 1.3) + 4 * math.sin(t * 1.71 + 0.2) + 2.5 * math.sin(t * 3.3)
        hy = 6 * math.sin(t * 0.67 + 2.1) + 3.5 * math.sin(t * 1.93 + 1.1) + 2 * math.sin(t * 2.9 + 0.5)
        hr = 0.12 * math.sin(t * 0.51 + 0.4) + 0.05 * math.sin(t * 1.37)
        return hx, hy, hr
    k0 = [k for k in film.cam_keys if k[0] == 0.0][0]
    w0 = wob(0.0)
    n0 = int(math.ceil((dur - 0.6) * 30))
    hold = [n / 30 for n in range(n0, int(math.floor(dur * 30)) + 1)] + [dur]
    assert E(13) + 0.4 < t_A < hold[0] - 0.05, ("no room for the loop", E(13), t_A, hold[0])
    for th_ in hold:
        w1 = wob(th_)
        film.cam_keys.append((th_, k0[1] + (w0[0] - w1[0]) / k0[3], k0[2] + (w0[1] - w1[1]) / k0[3], k0[3],
                              k0[4] + w0[2] - w1[2]))
    f0 = [x for x in film.focus_keys if x[0] == 0.0][0]
    film.focus(dur - 0.6, *f0[1:])
    film.focus(dur, *f0[1:])
    film._cam = None
    for th_ in hold:
        c0_, c1_ = film.camera(0.0), film.camera(th_)
        assert max(abs(a - b) for a, b in zip(c0_, c1_)) < 1e-3, (th_, c0_, c1_)

    add(Band(0.655, False))
    add(Band(0.061, True, soft=0.014))
    add(Disclaimer([F.SOURCES_TXT, F.DISCLAIMER_TXT]))

    # ============================================================ sound
    film.cue("impact", t4_seven - 0.02, 0.06)
    film.cue("impact", t5_five - 0.02, 0.06)
    film.cue("impact", t7_18 - 0.02, 0.08)
    film.cue("impact", t9_80 - 0.02, 0.07)
    film.cue("boom", t10_57 - 0.02, 0.2)
    film.cue("impact", t11_35 - 0.02, 0.07)
    film.cue("impact", t12_six - 0.02, 0.06)
    film.cue("riser", max(0.1, L(8) - 1.0), 0.04, dur=0.9)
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
        if x["type"] in ("slide", "tick", "pencil", "ticks", "marker", "click"):
            g = min(g, 0.1)
        if x["type"] not in ("whoosh", "boom") and any(-0.15 <= x["t"] - s0 <= 0.3 for s0 in starts if s0 > 0.5):
            g = min(g, 0.05)
        if x["type"] in ("slide", "tick", "pencil", "click", "shimmer", "ticks", "marker", "pop", "drop", "snip") and \
                any(a_ - 0.05 <= x["t"] <= b_ for a_, b_ in spans):
            g = min(g, 0.04)
        film.sfx.append(dict(x, gain=round(g, 3)))
    film._z0 = z0
    film._hits = dict(t0=0.0, l1=E(1) - 0.1, l2=E(2), l3=E(3) + 0.05, l4=E(4) + 0.05, l5=E(5) + 0.05, l6=E(6) + 0.05,
                      l7=E(7) + 0.1, l8=E(8) + 0.1, l9=E(9) + 0.05, l10=E(10) + 0.1, l11=E(11) + 0.05,
                      l12=E(12) + 0.1, l13=E(13), l14=t14_never, end=dur - 0.2)
    film._timing_report = T.report()
    return film
