"""123 START INVESTING AT 25 VS 35: $792K VS $368K.  Vertical Short (1080x1920) on this film's own world,
THE ORGAN LOFT (make_board.py textures): a pipe-organ facade in a dark hall.

  THE FACADE   one rank of pipe PAIRS on a toe board, a pair for every fifth birthday (30, 35 ... 65; ivory age plates
               on the toe board, 25 at the start). In each pair Jake's pipe is polished tin (left), Maya's gold leaf
               (right). A pipe's height is that friend's balance at that age (facts.fv(), one scale for every pipe:
               $792,037 = 3,600 world px). Its dull spotted-metal FOOT, from the toe up to the mouth, is the money
               put in by then; the polished body above the mouth is growth. Jake's slots at 30 and 35 are empty holes.
  THE CASE     carved walnut towers, gilded pierced fretwork, a cornice, and a crest whose gilded inscription reads
               SAME $300 / EVERY MONTH; an oxblood wall with a faded gilt stencil behind; candles; dust in a shaft.
  HOOK         two hymn boards (number boards) hang in front of the case: MAYA $792K (gilt), JAKE $368K (pewter),
               each with a cord to its 65 pipe.
  CONSOLE      below the toe board: drawstop knobs $300 (EVERY MONTH) and 7% (A YEAR, ASSUMED); a card on a cord
               (NOT GUARANTEED / UP SOME YEARS, DOWN IN OTHERS).
  THE CLOCK    one age clock A(t) drives the pipes: the newest pipe of each friend shows the balance at A (it slides
               up out of the toe board when its five years begin and grows with the clock).

Frame 0 is the END (the cold open: the whole facade built, the hook boards). After line 2 the clock REWINDS 65 -> 25
(the pipes sink in reverse order) while the hymn boards are hoisted away and the camera drops to the console; from
line 5 the clock runs again 25 -> 35 -> 65, landing on the spoken ages. Line 14 pulls back over the whole loft, the
boards come down again and the camera returns to the frame-0 key; the last 0.6 s hold it frame by frame, so the Short
loops on the same picture.

Every figure comes from facts.py (the old spec 018's fv() and asserts, plus checks of every string shown).
World units are 4K px at zoom 1; a vertical frame at zoom z shows 3840/z x 6827/z. Resting frames keep lettering
between 8 % and 64 % of the height and 6 % and 86.5 % of the width; Band redraws a dark panel below 65.5 % and above
6.6 % (captions, the fixed line and the player's icons sit on it).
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
from kit import Timing, fit                                                      # noqa: E402
from engine import (SAMPLING, Board, Film, Item, ease_in_out, ease_out_back, ease_out_cubic, paint, ramp,  # noqa: E402
                    text_width)

# ------------------------------------------------------------------ the look
GOLD = (240, 196, 98)            # Maya, gold leaf lettering
GOLD_HI = (255, 230, 158)
GOLD_D = (122, 84, 26)
SILVER = (206, 216, 230)         # Jake, tin
SILVER_HI = (240, 246, 255)
SILVER_D = (92, 100, 116)
IVORY = (236, 226, 200)
INK = (46, 30, 18)               # dark brown ink on ivory and card
CREAM = (244, 234, 212)
MUTE = (206, 186, 156)           # small warm notes
RED = (232, 72, 58)              # cut off
RED_D = (150, 30, 22)
LACQ = (17, 12, 10)              # black lacquer of the hymn boards
BG = (8, 5, 5)
DIM = (7, 4, 3)

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.08, 0.64        # a framed box sits between 8 % and 64 % of the height
LEFT_F, RIGHT_F = 0.06, 0.865    # ... and between 6 % and 86.5 % of the width

# ------------------------------------------------------------------ geometry (world px, y down; toe board top = 0)
HMAX = 3600.0                    # Maya at 65 ($792,037)
HK = HMAX / F.M65                # px per dollar, every pipe
PP = 600.0                       # pair pitch (five years)
OFS = 145.0                      # pipe centre from the pair centre: Jake -, Maya +
AGES = F.PIPE_AGES               # 30 ... 65
Y_LEVEL = -F.J65 * HK            # Jake at 65 = Maya at 55 (the gold thread)
TOWER_L = (-900.0, -250.0)
TOWER_R = (5250.0, 5900.0)
BACK_TOP = -3720.0               # top of the back panel (under the fretwork)
FRET = (-4020.0, -3720.0)
CORNICE = (-4240.0, -4020.0)
CREST = (1200.0, 4960.0, -5250.0)   # x0, x1, top of the inscription board
TOE_B = 330.0                    # toe board bottom
LOWER_B = 9000.0                 # lower case bottom
KNOBS = ((700.0, 2860.0), (2300.0, 2860.0))
KR = 520.0


def X(a):
    return (a - 25) / 5.0 * PP


def xpipe(who, a):
    return X(a) + (OFS if who == "maya" else -OFS)


def final_val(who, a):
    return F.MAYA_PIPE[a] if who == "maya" else F.JAKE_PIPE[a]


def pw(who, a):
    """Pipe width from its final height (wider pipes are taller), fixed while it grows."""
    return 115.0 + 145.0 * math.sqrt(max(0.0, final_val(who, a)) * HK / HMAX)


def put_in(who, age):
    start = 25 if who == "maya" else 35
    return F.MONTHLY * 12 * max(0.0, age - start)


# ------------------------------------------------------------------ helpers
_CAP = {}


def cap_h(res, font, size):
    if font not in _CAP:
        f = res.font(font, 1000)
        _CAP[font] = -f.getPath(f.textToGlyphs("H")[0]).computeTightBounds().top() / 1000
    return _CAP[font] * size


def tw(res, text, size, font, track=0.0):
    return text_width(res, text, size, font, track)


def dtext(c, res, text, x, y, size, font, p, track=0.0, align="left"):
    f = res.font(font, size)
    widths = f.getWidths(f.textToGlyphs(text))
    gap = track * size
    total = sum(widths) + gap * (len(text) - 1)
    x0 = x - total / 2 if align == "center" else x - total if align == "right" else x
    if track == 0.0:
        c.drawString(text, x0, y, f, p)
        return total
    cx_ = x0
    for i, ch in enumerate(text):
        c.drawString(ch, cx_, y, f, p)
        cx_ += widths[i] + gap
    return total


def fitsize(res, text, width, font, track=0.0, cap=None):
    s = width / max(1e-6, tw(res, text, 1000, font, track)) * 1000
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
    """A prep image at the size this render can show (full size at 1080 x 1920)."""
    side = int(min(full, max(256, full * res.scale / 0.28)))
    return load_img(res, f"{name}_{side}", res.prep / f"{name}.png", side)


def tile_rect(c, img, rect, tw_, ox=0.0, oy=0.0, p=None, th_=None):
    """Cover rect with copies of img, each tw_ world px wide (drawImageRect tiles, never an image shader: an image
    shader is ~100x slower in this skia build)."""
    th_ = th_ or tw_ * img.height() / img.width()
    x0 = math.floor((rect.left() - ox) / tw_) * tw_ + ox
    y0 = math.floor((rect.top() - oy) / th_) * th_ + oy
    y = y0
    while y < rect.bottom():
        x = x0
        while x < rect.right():
            c.drawImageRect(img, skia.Rect.MakeXYWH(x, y, tw_ + 0.5, th_ + 0.5), SAMPLING, p)
            x += tw_
        y += th_


def lin(x0, y0, x1, y1, cols, pos=None):
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(x0, y0), skia.Point(x1, y1)],
                                               [skia.Color(*c) if len(c) == 4 else skia.Color(*c, 255) for c in cols], pos))
    return p


def rad(x, y, r, cols, pos=None):
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeRadial(skia.Point(x, y), max(1.0, r),
                                               [skia.Color(*c) if len(c) == 4 else skia.Color(*c, 255) for c in cols], pos))
    return p


def ca(rgb, a):
    return (int(rgb[0]), int(rgb[1]), int(rgb[2]), int(255 * max(0.0, min(1.0, a))))


def mix(a, b, k):
    return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))


def tinted(rgb_mul, add=(0, 0, 0), a=1.0):
    p = skia.Paint()
    r, g, b = (v / 255.0 for v in rgb_mul)
    p.setColorFilter(skia.ColorFilters.Matrix([r, 0, 0, 0, add[0] / 255, 0, g, 0, 0, add[1] / 255,
                                               0, 0, b, 0, add[2] / 255, 0, 0, 0, a, 0]))
    return p


def mult(a=1.0):
    p = skia.Paint()
    p.setBlendMode(skia.BlendMode.kMultiply)
    p.setAlphaf(max(0.0, min(1.0, a)))
    return p


def scale_at(c, sx, sy, px, py):
    c.translate(px, py); c.scale(sx, sy); c.translate(-px, -py)


def rrect(x0, y0, x1, y1, r):
    return skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y1), r, r)


def pchip(xs, ys):
    """Monotone cubic through (xs, ys), at rest at both ends: the age clock never runs backwards inside a run."""
    xs, ys = np.asarray(xs, float), np.asarray(ys, float)
    h = np.diff(xs); d = np.diff(ys) / h
    m = np.zeros(len(xs))
    for i in range(1, len(xs) - 1):
        if d[i - 1] * d[i] > 0:
            w1, w2 = 2 * h[i] + h[i - 1], h[i] + 2 * h[i - 1]
            m[i] = (w1 + w2) / (w1 / d[i - 1] + w2 / d[i])

    def f(x):
        if x <= xs[0]:
            return float(ys[0])
        if x >= xs[-1]:
            return float(ys[-1])
        i = int(np.searchsorted(xs, x) - 1)
        t = (x - xs[i]) / h[i]
        h00, h10, h01, h11 = 2 * t ** 3 - 3 * t ** 2 + 1, t ** 3 - 2 * t ** 2 + t, -2 * t ** 3 + 3 * t ** 2, t ** 3 - t ** 2
        return float(h00 * ys[i] + h10 * h[i] * m[i] + h01 * ys[i + 1] + h11 * h[i] * m[i + 1])
    return f


METAL = {
    "gold": ([(66, 40, 10), (166, 120, 42), (246, 214, 140), (255, 242, 196), (210, 162, 72), (126, 86, 26), (56, 34, 8)],
             [0.0, 0.15, 0.30, 0.37, 0.56, 0.84, 1.0]),
    "tin": ([(46, 52, 62), (146, 154, 166), (232, 238, 246), (255, 255, 255), (178, 186, 198), (98, 106, 120), (40, 46, 56)],
            [0.0, 0.15, 0.30, 0.37, 0.56, 0.84, 1.0]),
    "foot": ([(34, 33, 32), (92, 90, 86), (146, 144, 136), (158, 156, 148), (110, 108, 102), (62, 60, 58), (30, 30, 30)],
             [0.0, 0.15, 0.30, 0.37, 0.56, 0.84, 1.0]),
    "brass": ([(92, 62, 20), (196, 150, 70), (236, 200, 120), (176, 130, 54), (110, 76, 24)], [0.0, 0.25, 0.45, 0.7, 1.0]),
    "pewter": ([(70, 76, 88), (170, 178, 192), (226, 232, 242), (150, 158, 172), (84, 90, 104)], [0.0, 0.25, 0.45, 0.7, 1.0]),
    "gilt": ([(110, 74, 22), (214, 168, 80), (255, 230, 160), (196, 148, 60), (104, 70, 18)], [0.0, 0.25, 0.45, 0.7, 1.0]),
}


def metal(x0, y0, x1, y1, kind, a=1.0):
    cols, pos = METAL[kind]
    return lin(x0, y0, x1, y1, [ca(c, a) for c in cols], pos)


class It(Item):
    """Item with an AWAY window: away = (t_leave, t_back) dims it out from t_leave and brings it back from t_back."""
    away = None

    def fade(self, t):
        k = 1.0 if self.t_out is None else 1 - ramp(t, self.t_out, 0.4)
        if self.away:
            t0, t1 = self.away
            if t >= t0:
                k *= ramp(t, t1, 0.4) if (t1 is not None and t >= t1) else 1 - ramp(t, t0, 0.4)
        return k


# ------------------------------------------------------------------ the age clock
class Clock:
    """A(t), the age the facade shows. 65 (all built) before t_rw0; rewinds 65 -> 25 until t_rw1; 25 until the run's
    first key; then a monotone run through the keys (25 -> 35 -> 65), and 65 after."""

    def __init__(self, t_rw0, t_rw1, keys):
        self.t_rw0, self.t_rw1, self.keys = t_rw0, t_rw1, keys
        self._f = pchip([k[0] for k in keys], [k[1] for k in keys])
        self.t_go, self.t_end = keys[0][0], keys[-1][0]

    def A(self, t):
        if t < self.t_rw0:
            return 65.0
        if t < self.t_rw1:
            return 65.0 - 40.0 * ease_in_out((t - self.t_rw0) / (self.t_rw1 - self.t_rw0))
        if t < self.t_go:
            return 25.0
        return self._f(t)

    def t_at(self, age):
        """First time on the run that the clock reaches `age`."""
        lo, hi = self.t_go, self.t_end
        for _ in range(40):
            mid = (lo + hi) / 2
            if self._f(mid) < age:
                lo = mid
            else:
                hi = mid
        return hi


def pipe_state(who, a, A):
    """(height px, foot px, emergence 0..1) of one pipe at clock age A, or None while it is not there."""
    start = 25 if who == "maya" else 35
    begin = max(a - 5, start)
    if A <= begin or final_val(who, a) <= 0:
        return None
    age = min(A, a)
    H = F.balance(who, age) * HK
    Hf = put_in(who, age) * HK
    e = ease_out_cubic(min(1.0, (A - begin) / 0.5))
    return H, Hf, e


# ------------------------------------------------------------------ the world (board)
class World(Board):
    """Wall, the case (towers, back panel, fretwork, cornice, crest board, lower case, console recess): everything
    that never moves."""

    def __init__(self):
        super().__init__("wall.png", tile=BOARD.WALL_W)

    def _wood(self, c, res, v, x0, y0, x1, y1, k=1.0, ox=0.0):
        L, R, T, B = max(v.left(), x0), min(v.right(), x1), max(v.top(), y0), min(v.bottom(), y1)
        if R <= L or B <= T:
            return
        c.save(); c.clipRect(skia.Rect.MakeLTRB(L, T, R, B))
        tile_rect(c, tex(res, "wood", 2048), skia.Rect.MakeLTRB(L, T, R, B), BOARD.WOOD_W, ox, 0,
                  tinted((255 * k, 255 * k, 255 * k)), th_=BOARD.WOOD_H)
        c.restore()

    def _bevel(self, c, x0, y0, x1, y1, d=40, a=1.0):
        """A raised panel edge: light top/left, dark bottom/right."""
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y0 + d), paint((255, 214, 160), 0.10 * a))
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x0 + d, y1), paint((255, 214, 160), 0.07 * a))
        c.drawRect(skia.Rect.MakeLTRB(x0, y1 - d, x1, y1), paint((0, 0, 0), 0.38 * a))
        c.drawRect(skia.Rect.MakeLTRB(x1 - d, y0, x1, y1), paint((0, 0, 0), 0.30 * a))

    def _bead(self, c, x0, x1, y, h=34):
        c.drawRect(skia.Rect.MakeLTRB(x0, y - h / 2, x1, y + h / 2), metal(0, y - h / 2, 0, y + h / 2, "gilt"))

    def _tower(self, c, res, v, x0, x1, top, pin):
        self._wood(c, res, v, x0, top, x1, LOWER_B, 0.78, ox=x0 * 0.37)
        w = x1 - x0
        for k in range(3):                                  # fluted pilaster face
            xx = x0 + w * (0.25 + 0.25 * k)
            c.drawRect(skia.Rect.MakeLTRB(xx - 28, top + 600, xx + 28, -400), paint((0, 0, 0), 0.32))
            c.drawRect(skia.Rect.MakeLTRB(xx - 28, top + 600, xx - 12, -400), paint((255, 210, 150), 0.08))
        self._bevel(c, x0, top, x1, LOWER_B, 50)
        self._bead(c, x0 - 30, x1 + 30, top + 40, 60)
        self._bead(c, x0 - 30, x1 + 30, -200, 44)
        # pinnacle: a stepped spire with a gilded finial
        cx = (x0 + x1) / 2
        p = skia.Path()
        p.moveTo(x0 + 40, top); p.lineTo(cx, top - pin); p.lineTo(x1 - 40, top); p.close()
        c.save(); c.clipPath(p, doAntiAlias=True)
        self._wood(c, res, v, x0, top - pin, x1, top, 0.85)
        c.drawRect(skia.Rect.MakeLTRB(cx, top - pin, x1, top), paint((0, 0, 0), 0.35))
        c.restore()
        for k in range(1, 6):                               # crockets
            yy = top - pin * k / 6
            hw = (w / 2 - 40) * (1 - k / 6)
            for s in (-1, 1):
                c.drawCircle(cx + s * (hw + 18), yy, 30, metal(0, yy - 30, 0, yy + 30, "gilt"))
        c.drawCircle(cx, top - pin - 60, 70, metal(0, top - pin - 130, 0, top - pin + 10, "gilt"))

    def draw(self, c, res, t):
        v = res.view
        c.drawRect(v, paint(BG, 1.0))
        # the hall: oxblood stencil wall, darkened, and a soft warm pool behind the organ
        tile_rect(c, tex(res, "wall", 1024), v, BOARD.WALL_W, 0, 0, tinted((150, 150, 150)))
        c.drawRect(v, rad(2300, -2400, 9000, [(255, 170, 110, 26), (255, 150, 100, 0)]))
        x0, x1 = TOWER_L[1], TOWER_R[0]
        # back panel of the case behind the pipes: dark walnut with stiles between the pairs
        self._wood(c, res, v, x0, BACK_TOP, x1, 0, 0.42)
        if v.left() < x1 and v.right() > x0 and v.top() < 0:
            for a in [25] + AGES:
                xs = X(a) + PP / 2
                if xs < x1 - 100:
                    c.drawRect(skia.Rect.MakeLTRB(xs - 26, BACK_TOP, xs + 26, 0), paint((0, 0, 0), 0.28))
                    c.drawRect(skia.Rect.MakeLTRB(xs - 26, BACK_TOP, xs - 14, 0), paint((255, 200, 140), 0.05))
            c.drawRect(skia.Rect.MakeLTRB(x0, BACK_TOP, x1, BACK_TOP + 260), lin(0, BACK_TOP, 0, BACK_TOP + 260,
                                                                                 [(0, 0, 0, 150), (0, 0, 0, 0)]))
            c.drawRect(skia.Rect.MakeLTRB(x0, -600, x1, 0), lin(0, -600, 0, 0, [(0, 0, 0, 0), (0, 0, 0, 110)]))
        # fretwork band (pipe shades) and the cornice
        if v.top() < FRET[1] + 50 and v.bottom() > CORNICE[0]:
            self._wood(c, res, v, x0, FRET[0], x1, FRET[1], 0.25)
            fh = FRET[1] - FRET[0]
            fimg = tex(res, "fret", 2048)
            c.save(); c.clipRect(skia.Rect.MakeLTRB(x0, FRET[0], x1, FRET[1]))
            tile_rect(c, fimg, skia.Rect.MakeLTRB(x0, FRET[0], x1, FRET[1]), fh * BOARD.FRET_W / BOARD.FRET_H, x0, FRET[0],
                      th_=fh)
            c.restore()
            c.drawRect(skia.Rect.MakeLTRB(x0, FRET[1], x1, FRET[1] + 90), lin(0, FRET[1], 0, FRET[1] + 90,
                                                                              [(0, 0, 0, 170), (0, 0, 0, 0)]))
            cl, cr = TOWER_L[0] - 60, TOWER_R[1] + 60
            self._wood(c, res, v, cl, CORNICE[0], cr, CORNICE[1], 0.7)
            c.drawRect(skia.Rect.MakeLTRB(cl, CORNICE[0], cr, CORNICE[0] + 60), paint((255, 210, 150), 0.12))
            c.drawRect(skia.Rect.MakeLTRB(cl, CORNICE[1] - 70, cr, CORNICE[1]), paint((0, 0, 0), 0.4))
            self._bead(c, cl, cr, CORNICE[0] + 110, 40)
            self._bead(c, cl, cr, CORNICE[1] - 10, 28)
        # the crest board that carries the inscription (scroll ends), and its shadow on the wall
        cx0, cx1, ctop = CREST
        if v.top() < CORNICE[0] and v.bottom() > ctop - 300:
            c.drawRRect(rrect(cx0 + 40, ctop + 60, cx1 + 40, CORNICE[0] + 40, 120), paint((0, 0, 0), 0.55, blur=60))
            p = skia.Path()
            p.addRRect(rrect(cx0, ctop, cx1, CORNICE[0] + 10, 110))
            c.save(); c.clipPath(p, doAntiAlias=True)
            self._wood(c, res, v, cx0, ctop, cx1, CORNICE[0] + 10, 0.55)
            c.drawRect(skia.Rect.MakeLTRB(cx0, ctop, cx1, CORNICE[0]), lin(0, ctop, 0, CORNICE[0],
                                                                         [(255, 210, 150, 30), (0, 0, 0, 0), (0, 0, 0, 90)],
                                                                         [0.0, 0.4, 1.0]))
            c.restore()
            c.drawRRect(rrect(cx0 + 50, ctop + 50, cx1 - 50, CORNICE[0] - 40, 80), metal(0, ctop, 0, CORNICE[0], "gilt", 0.9)
                        if False else paint((214, 168, 80), 0.85, stroke=26))
            c.drawRRect(rrect(cx0 + 90, ctop + 90, cx1 - 90, CORNICE[0] - 80, 60), paint((120, 84, 30), 0.6, stroke=8))
            for sx, sgn in ((cx0, -1), (cx1, 1)):                    # carved scroll ends
                cxs, cys = sx + sgn * 40, (ctop + CORNICE[0]) / 2 + 120
                c.drawCircle(cxs, cys, 230, paint((0, 0, 0), 0.5, blur=30))
                c.drawCircle(cxs, cys, 210, metal(0, cys - 210, 0, cys + 210, "gilt"))
                c.drawCircle(cxs, cys, 150, paint((60, 36, 20), 1.0))
                c.drawCircle(cxs, cys, 90, metal(0, cys - 90, 0, cys + 90, "gilt"))
        # towers
        self._tower(c, res, v, TOWER_L[0], TOWER_L[1], -4600.0, 900.0)
        self._tower(c, res, v, TOWER_R[0], TOWER_R[1], -5500.0, 1100.0)
        # lower case below the toe board: raised panels; the console recess
        if v.bottom() > TOE_B:
            self._wood(c, res, v, x0, TOE_B, x1, LOWER_B, 0.62, ox=300)
            c.drawRect(skia.Rect.MakeLTRB(x0, TOE_B, x1, TOE_B + 160), lin(0, TOE_B, 0, TOE_B + 160,
                                                                         [(0, 0, 0, 170), (0, 0, 0, 0)]))
            for px0, px1 in ((3650.0, 5100.0),):
                self._bevel(c, px0, 2100, px1, 4700, 46)
            # console recess (darker), with a moulded frame
            rx0, rx1, ry0, ry1 = -150.0, 3250.0, 2120.0, 4530.0
            self._wood(c, res, v, rx0, ry0, rx1, ry1, 0.36, ox=900)
            c.drawRect(skia.Rect.MakeLTRB(rx0, ry0, rx1, ry0 + 120), lin(0, ry0, 0, ry0 + 120, [(0, 0, 0, 200), (0, 0, 0, 0)]))
            self._bead(c, rx0 - 40, rx1 + 40, ry0 - 20, 40)
            self._bead(c, rx0 - 40, rx1 + 40, ry1 + 20, 40)
            c.drawRect(skia.Rect.MakeLTRB(rx0 - 40, ry0 - 20, rx0, ry1 + 20), metal(rx0 - 40, 0, rx0, 0, "gilt"))
            c.drawRect(skia.Rect.MakeLTRB(rx1, ry0 - 20, rx1 + 40, ry1 + 20), metal(rx1, 0, rx1 + 40, 0, "gilt"))
            # the keyboard's cheek: a row of ivory keys peeking at the bottom of the recess
            ky = ry1 - 260
            c.drawRect(skia.Rect.MakeLTRB(rx0 + 60, ky, rx1 - 60, ky + 200), paint((26, 18, 14), 1.0))
            kx = rx0 + 80
            while kx < rx1 - 120:
                c.drawRect(skia.Rect.MakeLTRB(kx, ky + 20, kx + 92, ky + 190), paint((222, 212, 186), 0.9))
                kx += 100
            kx = rx0 + 80
            n = 0
            while kx < rx1 - 160:
                if n % 7 not in (2, 6):
                    c.drawRect(skia.Rect.MakeLTRB(kx + 66, ky + 20, kx + 126, ky + 120), paint((20, 14, 12), 1.0))
                kx += 100
                n += 1


# ------------------------------------------------------------------ the pipes
class Rank(It):
    """Every pipe of the facade, driven by the age clock. glow = (t_on, t_off): Maya's 60 and 65 pipes glow above the
    level line (her last ten years)."""
    z = 40

    def __init__(self, clock, glow=None):
        super().__init__(-5.0, None, None, True)
        self.clock, self.glow = clock, glow
        self.ghost_t = None

    def bounds(self, res):
        return skia.Rect.MakeLTRB(-200, -HMAX - 200, X(65) + 500, 200)

    def draw_pipe(self, c, res, x, H, Hf, w, kind, e, glow=0.0):
        if H < 4:
            return
        c.save()
        c.clipRect(skia.Rect.MakeLTRB(x - w, -HMAX - 300, x + w, 0))
        c.translate(0, H * (1 - e))
        Hf = min(Hf, H)
        wt = w * 0.36
        # shadow on the back panel
        c.drawRect(skia.Rect.MakeLTRB(x - w / 2 + 40, -H + 30, x + w / 2 + 70, 0), paint((0, 0, 0), 0.5, blur=34))
        if glow > 0 and H > -Y_LEVEL:
            c.drawRect(skia.Rect.MakeLTRB(x - w / 2 - 40, -H - 40, x + w / 2 + 40, Y_LEVEL), paint((255, 196, 90), 0.55 * glow, blur=110))
        # foot: a cone from the toe to the mouth, dull spotted metal
        if Hf > 1:
            p = skia.Path()
            p.moveTo(x - wt / 2, 0); p.lineTo(x - w / 2, -Hf); p.lineTo(x + w / 2, -Hf); p.lineTo(x + wt / 2, 0); p.close()
            c.drawPath(p, metal(x - w / 2, 0, x + w / 2, 0, "foot"))
            c.save(); c.clipPath(p, doAntiAlias=True)
            tile_rect(c, tex(res, "spot", 512), p.computeTightBounds(), BOARD.SPOT_W, x * 0.37, 0, mult(0.9))
            c.restore()
        # body: a polished cylinder from the mouth to the top
        if H - Hf > 1:
            r = skia.Rect.MakeLTRB(x - w / 2, -H, x + w / 2, -Hf)
            c.drawRect(r, metal(x - w / 2, 0, x + w / 2, 0, kind))
            if kind == "gold":
                tile_rect(c, tex(res, "gild", 512), r, BOARD.GILD_W, x * 0.53, 0, mult(0.85))
            else:
                tile_rect(c, tex(res, "tin", 512), r, BOARD.TIN_W, x * 0.29, 0, mult(0.8))
            if glow > 0 and H > -Y_LEVEL:
                gp = paint((255, 226, 150), 0.32 * glow)
                gp.setBlendMode(skia.BlendMode.kScreen)
                c.drawRect(skia.Rect.MakeLTRB(x - w / 2, -H, x + w / 2, Y_LEVEL), gp)
            # top rim
            c.drawRect(skia.Rect.MakeLTRB(x - w / 2 - 5, -H, x + w / 2 + 5, -H + 22), metal(x - w / 2, 0, x + w / 2, 0, kind))
            c.drawRect(skia.Rect.MakeLTRB(x - w / 2, -H + 22, x + w / 2, -H + 30), paint((0, 0, 0), 0.35))
        # mouth: a dark slot under a mitred upper lip, at the top of the foot
        mh = min(w * 0.34, max(0.0, H - Hf) * 0.9)
        if mh > 12 and Hf > 2:
            mw = w * 0.58
            ys = -Hf - mh * 0.42
            c.drawRect(skia.Rect.MakeLTRB(x - mw / 2, ys, x + mw / 2, -Hf + 2), paint((16, 10, 8), 0.95))
            lip = skia.Path()
            lip.moveTo(x - mw / 2, ys); lip.lineTo(x, -Hf - mh); lip.lineTo(x + mw / 2, ys); lip.close()
            c.drawPath(lip, metal(x - mw / 2, 0, x + mw / 2, 0, kind))
            c.drawPath(lip, paint((0, 0, 0), 0.45, stroke=5))
            c.drawLine(x - mw / 2, -Hf, x + mw / 2, -Hf, paint((235, 232, 222), 0.55, stroke=6))
        c.restore()

    def draw(self, c, res, t):
        A = self.clock.A(t)
        g = 0.0
        if self.glow:
            g = ramp(t, self.glow[0], 0.5) * (1 - ramp(t, self.glow[1], 0.5))
        for a in AGES:
            for who in ("jake", "maya"):
                st = pipe_state(who, a, A)
                if st is None:
                    continue
                H, Hf, e = st
                gl = g if (who == "maya" and a >= 60) else 0.0
                self.draw_pipe(c, res, xpipe(who, a), H, Hf, pw(who, a), "gold" if who == "maya" else "tin", e, gl)


class ToeBoard(It):
    """The toe board in front of the pipe toes: a moulded cap, empty holes for Jake's 30 and 35, ivory age plates
    (25 at the start, then 30 ... 65) that light up: lights = {age: [(t_on, t_off, rgb), ...]}; flashes = {age: t}."""
    z = 50
    PW, PH, PY = 260.0, 230.0, 70.0

    def __init__(self, lights, flashes, clock):
        super().__init__(-5.0, None, None, False)
        self.lights, self.flashes, self.clock = lights, flashes, clock

    def num_alpha(self, a, t):
        """An age is engraved on its plate once its pair has begun (the clock is past a - 5); 25 always."""
        if a == 25:
            return 1.0
        return max(0.0, min(1.0, (self.clock.A(t) - (a - 5)) / 0.4))

    def bounds(self, res):
        return skia.Rect.MakeLTRB(TOWER_L[1] - 100, -120, TOWER_R[0] + 100, TOE_B + 120)

    def plate_rect(self, a):
        x = X(a)
        return x - self.PW / 2, self.PY, x + self.PW / 2, self.PY + self.PH

    def draw(self, c, res, t):
        x0, x1 = TOWER_L[1], TOWER_R[0]
        v = res.view
        L, R = max(v.left(), x0), min(v.right(), x1)
        if R <= L:
            return
        c.save(); c.clipRect(skia.Rect.MakeLTRB(x0, -60, x1, TOE_B + 10))
        tile_rect(c, tex(res, "wood", 2048), skia.Rect.MakeLTRB(L, -40, R, TOE_B), BOARD.WOOD_W, 210, 0, tinted((170, 170, 170)),
                  th_=BOARD.WOOD_H)
        c.restore()
        c.drawRect(skia.Rect.MakeLTRB(L, -40, R, 0), lin(0, -40, 0, 0, [(255, 214, 160, 60), (255, 214, 160, 10)]))
        c.drawRect(skia.Rect.MakeLTRB(L, 0, R, 40), paint((0, 0, 0), 0.4))
        c.drawRect(skia.Rect.MakeLTRB(L, TOE_B - 50, R, TOE_B), paint((0, 0, 0), 0.45))
        c.drawRect(skia.Rect.MakeLTRB(L, TOE_B - 70, R, TOE_B - 46), metal(0, TOE_B - 70, 0, TOE_B - 46, "gilt"))
        # empty toe holes: Jake's 30 and 35
        for a in (30, 35):
            x = xpipe("jake", a)
            c.drawOval(skia.Rect.MakeLTRB(x - 62, -30, x + 62, 2), metal(x - 62, 0, x + 62, 0, "brass"))
            c.drawOval(skia.Rect.MakeLTRB(x - 46, -24, x + 46, -4), paint((8, 5, 4), 1.0))
        for a in [25] + AGES:
            px0, py0, px1, py1 = self.plate_rect(a)
            if px1 < v.left() or px0 > v.right():
                continue
            lit, rgb = 0.0, GOLD
            for (t0, t1, col) in self.lights.get(a, []):
                k = ramp(t, t0, 0.15) * (1 - ramp(t, t1, 0.4))
                if k > lit:
                    lit, rgb = k, col
            fl = self.flashes.get(a)
            if fl is not None and fl - 0.05 <= t <= fl + 0.7:
                k = (1 - ramp(t, fl + 0.05, 0.6)) * ramp(t, fl - 0.05, 0.05)
                if k > lit:
                    lit, rgb = k, GOLD_HI
            if lit > 0:
                c.drawRRect(rrect(px0 - 40, py0 - 40, px1 + 40, py1 + 40, 50), paint(rgb, 0.55 * lit, blur=50))
            c.drawRRect(rrect(px0 + 10, py0 + 16, px1 + 10, py1 + 16, 26), paint((0, 0, 0), 0.5, blur=12))
            c.drawRRect(rrect(px0, py0, px1, py1, 26), metal(0, py0, 0, py1, "brass"))
            c.save(); c.clipRRect(rrect(px0 + 16, py0 + 16, px1 - 16, py1 - 16, 16), doAntiAlias=True)
            tile_rect(c, tex(res, "ivory", 512), skia.Rect.MakeLTRB(px0, py0, px1, py1), BOARD.IVORY_W, 0, 0)
            if lit > 0:
                c.drawRect(skia.Rect.MakeLTRB(px0, py0, px1, py1), paint(mix(rgb, (255, 255, 255), 0.3), 0.35 * lit))
            c.restore()
            s = 168.0
            na = self.num_alpha(a, t)
            if na > 0:
                dtext(c, res, str(a), X(a), (py0 + py1) / 2 + cap_h(res, "fig", s) / 2, s, "fig", paint(INK, na), 0.02, "center")


class Inscription(It):
    """Gilded carved letters on the crest board: rows [(text, size, font)], centred at x, first baseline at y."""
    z = 55

    def __init__(self, x, y, rows, gap=90.0):
        super().__init__(-5.0, None, None, False)
        self.x, self.y, self.rows, self.gap = x, y, rows, gap

    def boxes(self, res):
        out, y = [], self.y
        for text, size, font in self.rows:
            w = tw(res, text, size, font, 0.03)
            h = cap_h(res, font, size)
            out.append((self.x - w / 2, y - h, self.x + w / 2, y))
            y += self.gap + h
        return out

    def bounds(self, res):
        b = self.boxes(res)
        return skia.Rect.MakeLTRB(min(q[0] for q in b) - 200, b[0][1] - 200, max(q[2] for q in b) + 200, b[-1][3] + 200)

    def draw(self, c, res, t):
        y = self.y
        for (text, size, font), (bx0, by0, bx1, by1) in zip(self.rows, self.boxes(res)):
            yb = by1
            dtext(c, res, text, self.x + size * 0.03, yb + size * 0.05, size, font, paint((0, 0, 0), 0.75, blur=size * 0.04), 0.03, "center")
            dtext(c, res, text, self.x, yb, size, font, metal(0, by0, 0, yb, "gilt"), 0.03, "center")
            dtext(c, res, text, self.x - size * 0.008, yb - size * 0.012, size, font, paint((255, 244, 210), 0.18), 0.03, "center")


class Plaque(It):
    """A plaque with rows of lettering: rows [(text, size, font, rgb, t_land)]; a row with t_land > 0 shows an empty
    slot line until then and then lands whole (never a passing value). style: gilt / pewter (black lacquer in a metal
    frame), ivory, card (cream card on a string), brass (engraved plate). hang > 0: chains up to y - hang. lift =
    (t_up, t_down, dist): hoisted up out of the frame from t_up, lowered back from t_down. The plaque drops in (with a
    swing) at t_in if t_in > 0."""
    z = 60

    def __init__(self, x, y, w, rows, style="gilt", t_in=-5.0, t_out=None, hang=0.0, pad=90.0, gap=60.0,
                 sound="click", gain=0.14, lift=None, swing=1.0, z=None, h=None, align="center", land_sound=True):
        super().__init__(t_in, t_out, z, True)
        self.x, self.y, self.w, self.rows, self.style = x, y, w, rows, style
        self.hang, self.pad, self.gap, self.sound, self.gain, self.lift = hang, pad, gap, sound, gain, lift
        self.swing, self.h_fixed, self.align, self.land_sound = swing, h, align, land_sound
        self._lay = None

    def frame_w(self):
        return {"gilt": 46.0, "pewter": 46.0, "ivory": 26.0, "card": 0.0, "brass": 20.0}[self.style]

    def layout(self, res):
        if self._lay is None:
            ys, y = [], self.y + self.pad + self.frame_w()
            inner = self.w - 2 * (self.pad + self.frame_w())
            for text, size, font, rgb, tl in self.rows:
                s = min(size, fitsize(res, text, inner, font, 0.02))
                y += cap_h(res, font, s)
                ys.append((y, s))
                y += self.gap
            h = self.h_fixed or (y - self.gap + self.pad + self.frame_w() - self.y)
            self._lay = (ys, h)
        return self._lay

    def height(self, res):
        return self.layout(res)[1]

    def lifted(self, t):
        """0 = hanging in place, 1 = hoisted away (risen by dist and faded out)."""
        if not self.lift:
            return 0.0
        t_up, t_down, dist = self.lift
        u = ease_in_out(ramp(t, t_up, 0.5)) if t_up is not None else 0.0
        d = ease_out_cubic(ramp(t, t_down, 0.8)) if t_down is not None else 0.0
        return max(0.0, u - d)

    def offset(self, t):
        return -self.lift[2] * self.lifted(t) if self.lift else 0.0

    def bounds(self, res):
        h = self.height(res)
        return skia.Rect.MakeLTRB(self.x - self.w / 2 - 200, self.y - max(self.hang, 300) - 9000 * (1 if self.lift else 0),
                                  self.x + self.w / 2 + 200, self.y + h + 300)

    def cues(self):
        out = []
        if self.sound and self.t_in > 0:
            out.append((self.sound, self.t_in + 0.12, self.gain, {}))
        if self.land_sound:
            for text, size, font, rgb, tl in self.rows:
                if tl > 0:
                    out.append(("stamp", tl, 0.16, {}))
        return out

    def text_box(self, res, t=None):
        ys, h = self.layout(res)
        dy = self.offset(t) if t is not None else 0.0
        return self.x - self.w / 2, self.y + dy, self.x + self.w / 2, self.y + h + dy

    def draw(self, c, res, t):
        a = self.fade(t) * (1.0 - self.lifted(t))
        if a <= 0.003:
            return
        ys, h = self.layout(res)
        u = 1.0 if self.t_in <= 0 else ramp(t, self.t_in, 0.45)
        if u <= 0:
            return
        drop = (1 - ease_out_back(u, 1.2)) * -420 if self.t_in > 0 else 0.0
        dy = self.offset(t)
        sw = 0.0
        if self.t_in > 0 and self.swing:
            age = t - self.t_in
            sw = self.swing * 2.2 * math.exp(-age * 2.2) * math.sin(age * 7.0) if age > 0 else 0.0
        a *= min(1.0, u * 2.5)
        x0, x1, y0 = self.x - self.w / 2, self.x + self.w / 2, self.y + drop + dy
        y1 = y0 + h
        c.save()
        top = y0 - (self.hang if self.hang > 0 else 0)
        c.rotate(sw, self.x, top)
        if self.hang > 0:
            ch = paint((54, 46, 38), a, stroke=14)
            for xx in (x0 + self.w * 0.16, x1 - self.w * 0.16):
                c.drawLine(xx, top, xx, y0 + 40, ch)
                k = 0
                yy = y0 - 10
                while yy > top and k < 400:
                    c.drawOval(skia.Rect.MakeLTRB(xx - 14, yy - 34, xx + 14, yy), paint((150, 120, 70), a, stroke=7))
                    yy -= 46
                    k += 1
        st = self.style
        fw = self.frame_w()
        if st == "card":
            c.drawLine(self.x, y0 - 150, self.x, y0 + 60, paint((200, 190, 170), a, stroke=8))
            c.drawRect(skia.Rect.MakeLTRB(x0 + 22, y0 + 34, x1 + 22, y1 + 34), paint((0, 0, 0), 0.5 * a, blur=26))
            c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), paint((236, 226, 200), a))
            c.save(); c.clipRect(skia.Rect.MakeLTRB(x0, y0, x1, y1))
            tile_rect(c, tex(res, "ivory", 512), skia.Rect.MakeLTRB(x0, y0, x1, y1), BOARD.IVORY_W, 0, 0, tinted((255, 250, 240), a=a))
            c.restore()
            c.drawRect(skia.Rect.MakeLTRB(x0 + 30, y0 + 30, x1 - 30, y1 - 30), paint(RED_D, 0.6 * a, stroke=8))
            c.drawCircle(self.x, y0 + 60, 22, paint((60, 50, 40), a))
        else:
            c.drawRRect(rrect(x0 + 20, y0 + 34, x1 + 20, y1 + 34, 40), paint((0, 0, 0), 0.55 * a, blur=30))
            if st in ("gilt", "pewter"):
                c.drawRRect(rrect(x0, y0, x1, y1, 40), metal(0, y0, 0, y1, "gilt" if st == "gilt" else "pewter", a))
                c.drawRRect(rrect(x0 + fw, y0 + fw, x1 - fw, y1 - fw, 18), paint(LACQ, a))
                c.drawRRect(rrect(x0 + fw, y0 + fw, x1 - fw, y1 - fw, 18), lin(0, y0, 0, y1, [(255, 255, 255, int(16 * a)), (0, 0, 0, 0)]))
                c.drawRRect(rrect(x0 + fw - 8, y0 + fw - 8, x1 - fw + 8, y1 - fw + 8, 22), paint((0, 0, 0), 0.6 * a, stroke=8))
            elif st == "ivory":
                c.drawRRect(rrect(x0, y0, x1, y1, 30), metal(0, y0, 0, y1, "brass", a))
                c.save(); c.clipRRect(rrect(x0 + fw, y0 + fw, x1 - fw, y1 - fw, 16), doAntiAlias=True)
                tile_rect(c, tex(res, "ivory", 512), skia.Rect.MakeLTRB(x0, y0, x1, y1), BOARD.IVORY_W, 0, 0, tinted((255, 255, 255), a=a))
                c.restore()
            elif st == "brass":
                c.drawRRect(rrect(x0, y0, x1, y1, 24), metal(0, y0, 0, y1, "brass", a))
                c.drawRRect(rrect(x0 + 16, y0 + 16, x1 - 16, y1 - 16, 14), paint((70, 46, 14), 0.6 * a, stroke=6))
                for sx in (x0 + 50, x1 - 50):
                    for sy in (y0 + 50, y1 - 50):
                        c.drawCircle(sx, sy, 16, paint((90, 60, 20), a))
        for (text, size, font, rgb, tl), (yb, s) in zip(self.rows, ys):
            yb = yb + drop + dy
            xt = self.x if self.align == "center" else (x0 + fw + self.pad if self.align == "left" else x1 - fw - self.pad)
            if tl > 0 and t < tl:
                wdt = min(tw(res, text, s, font, 0.02), self.w - 2 * (fw + self.pad))
                xa = xt - wdt / 2 if self.align == "center" else (xt if self.align == "left" else xt - wdt)
                c.drawRect(skia.Rect.MakeLTRB(xa, yb - 22, xa + wdt, yb - 6), paint(rgb, 0.26 * a))
                continue
            k = 1.0 if tl <= 0 else ramp(t, tl, 0.08)
            sc = 1.0 + (0.14 * (1 - ease_out_cubic(ramp(t, tl, 0.2))) if tl > 0 else 0.0)
            c.save(); scale_at(c, sc, sc, xt, yb - s * 0.35)
            if st in ("gilt", "pewter"):
                dtext(c, res, text, xt, yb + s * 0.03, s, font, paint((0, 0, 0), 0.8 * a * k, blur=s * 0.03), 0.02, self.align)
            dtext(c, res, text, xt, yb, s, font, paint(rgb, a * k), 0.02, self.align)
            if tl > 0 and t < tl + 0.6:                          # a glint as it lands
                gk = 1 - ramp(t, tl, 0.6)
                dtext(c, res, text, xt, yb, s, font, paint((255, 250, 230), 0.5 * a * gk, blur=s * 0.08), 0.02, self.align)
            c.restore()
        c.restore()


class Glint(It):
    """A diagonal sheen that sweeps over a box at t (the voice says the figure)."""
    z = 66

    def __init__(self, box, t_in, dur=0.55, rgb=(255, 246, 220), plaque=None):
        super().__init__(t_in, t_in + dur + 0.1, None, False)
        self.box, self.dur, self.rgb, self.plaque = box, dur, rgb, plaque

    def bounds(self, res):
        x0, y0, x1, y1 = self.box
        return skia.Rect.MakeLTRB(x0 - 100, y0 - 100, x1 + 100, y1 + 100)

    def draw(self, c, res, t):
        u = ramp(t, self.t_in, self.dur)
        if u <= 0 or u >= 1:
            return
        x0, y0, x1, y1 = self.box
        if self.plaque is not None:
            dy = self.plaque.offset(t)
            y0, y1 = y0 + dy, y1 + dy
        w = x1 - x0
        xc = x0 - 0.3 * w + 1.6 * w * ease_in_out(u)
        c.save(); c.clipRRect(rrect(x0, y0, x1, y1, 40), doAntiAlias=True)
        p = lin(xc - 260, y0, xc + 260, y1, [(255, 255, 255, 0), ca(self.rgb, 0.55), (255, 255, 255, 0)])
        p.setBlendMode(skia.BlendMode.kScreen)
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), p)
        c.restore()


class Cord(It):
    """A thin cord with a little tassel from a hymn board to the top of its pipe (drawn behind the pipes)."""
    z = 38

    def __init__(self, a, b, rgb, t_in=-5.0, t_out=None):
        super().__init__(t_in, t_out, None, False)
        self.a, self.b, self.rgb = a, b, rgb

    def bounds(self, res):
        return skia.Rect.MakeLTRB(min(self.a[0], self.b[0]) - 100, min(self.a[1], self.b[1]) - 300,
                                  max(self.a[0], self.b[0]) + 100, max(self.a[1], self.b[1]) + 300)

    def draw(self, c, res, t):
        a = self.fade(t) * (1.0 if self.t_in <= 0 else ramp(t, self.t_in, 0.4))
        if a <= 0:
            return
        (x0, y0), (x1, y1) = self.a, self.b
        p = skia.Path(); p.moveTo(x0, y0)
        p.quadTo((x0 + x1) / 2, max(y0, y1) + 160, x1, y1)
        c.drawPath(p, paint((0, 0, 0), 0.5 * a, stroke=16, blur=6))
        c.drawPath(p, paint(self.rgb, 0.9 * a, stroke=11))
        c.drawCircle(x1, y1, 26, paint(self.rgb, a))
        c.drawCircle(x0, y0, 22, paint(self.rgb, a))


class Knob(It):
    """A drawstop knob: an ebony ring around an ivory face. The face is blank until t_pull, when the stop is drawn
    out (bigger, a longer shadow) and its engraving appears."""
    z = 58

    def __init__(self, x, y, r, text, t_pull, size=330.0, rgb=INK):
        super().__init__(-5.0, None, None, True)
        self.x, self.y, self.r, self.text, self.t_pull, self.size, self.rgb = x, y, r, text, t_pull, size, rgb

    def bounds(self, res):
        R = self.r * 1.4
        return skia.Rect.MakeLTRB(self.x - R, self.y - R, self.x + R + 200, self.y + R + 200)

    def cues(self):
        return [("click", self.t_pull, 0.3, {}), ("drop", self.t_pull + 0.02, 0.12, {})]

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        u = ease_out_back(ramp(t, self.t_pull, 0.32), 1.6)
        k = 1.0 + 0.09 * u
        x, y, r = self.x, self.y, self.r * k
        sh = 30 + 70 * u
        c.drawCircle(x + sh * 0.6, y + sh, r * 1.12, paint((0, 0, 0), 0.6 * a, blur=30 + 20 * u))
        if u > 0.01:                                        # the drawn-out shank
            c.drawCircle(x + 12, y + 18, r * 1.04, paint((40, 28, 20), a))
        c.drawCircle(x, y, r * 1.14, lin(x - r, y - r, x + r, y + r, [(70, 50, 38), (20, 14, 10), (8, 6, 5)], [0.0, 0.5, 1.0]))
        c.drawCircle(x, y, r * 1.14, paint((214, 168, 80), 0.8 * a, stroke=14))
        c.save(); c.clipRRect(skia.RRect.MakeOval(skia.Rect.MakeLTRB(x - r, y - r, x + r, y + r)), doAntiAlias=True)
        tile_rect(c, tex(res, "ivory", 512), skia.Rect.MakeLTRB(x - r, y - r, x + r, y + r), BOARD.IVORY_W, 0, 0)
        c.drawCircle(x, y, r, rad(x - r * 0.3, y - r * 0.35, r * 1.6, [(255, 255, 255, 60), (0, 0, 0, 0), (0, 0, 0, 90)],
                                  [0.0, 0.55, 1.0]))
        c.restore()
        c.drawCircle(x, y, r, paint((0, 0, 0), 0.35 * a, stroke=6))
        if t >= self.t_pull:
            e = ramp(t, self.t_pull, 0.12)
            s = min(self.size * k, fitsize(res, self.text, r * 1.55, "fig", 0.02))
            yb = y + cap_h(res, "fig", s) / 2
            dtext(c, res, self.text, x, yb + 4, s, "fig", paint((255, 250, 235), 0.6 * a * e), 0.02, "center")
            dtext(c, res, self.text, x, yb, s, "fig", paint(self.rgb, a * e), 0.02, "center")
            gk = 1 - ramp(t, self.t_pull, 0.7)
            if gk > 0:
                c.drawCircle(x, y, r * 1.2, paint(GOLD_HI, 0.5 * a * gk, stroke=24, blur=20))


class Bracket(It):
    """A vertical bracket at x from y0 (top) to y1 (bottom), dashed leaders from its ends to xe0 / xe1, label rows
    right-aligned to its left: rows [(text, size, font, rgb, t_land, dy)] (dy = baseline from the bracket's middle)."""
    z = 68

    def __init__(self, x, y0, y1, xe0, xe1, rows, t_in, rgb=GOLD, t_out=None):
        super().__init__(t_in, t_out, None, True)
        self.x, self.y0, self.y1, self.xe0, self.xe1, self.rows, self.rgb = x, y0, y1, xe0, xe1, rows, rgb

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 3500, self.y0 - 300, max(self.xe0, self.xe1) + 100, self.y1 + 600)

    def cues(self):
        return [("pencil", self.t_in, 0.12, {"dur": 0.6})] + [("stamp", r[4], 0.2, {}) for r in self.rows if r[4] > 0]

    def label_boxes(self, res):
        ym = (self.y0 + self.y1) / 2
        out = []
        for text, size, font, rgb, tl, dy in self.rows:
            w = tw(res, text, size, font, 0.02)
            out.append((self.x - 150 - w, ym + dy - cap_h(res, font, size), self.x - 150, ym + dy, tl))
        return out

    def draw(self, c, res, t):
        a = self.fade(t)
        u = ramp(t, self.t_in, 0.6)
        if a <= 0 or u <= 0:
            return
        e = ease_in_out(u)
        dash = paint(self.rgb, 0.85 * a, stroke=14)
        dash.setPathEffect(skia.DashPathEffect.Make([60.0, 40.0], 0.0))
        for xe, y in ((self.xe0, self.y0), (self.xe1, self.y1)):
            xa = xe + (self.x - xe) * e
            c.drawLine(xe, y, xa, y, dash)
        ym = (self.y0 + self.y1) / 2
        p = skia.Path()
        k = ease_in_out(ramp(t, self.t_in + 0.3, 0.4))
        yt = ym + (self.y0 - ym) * k
        yb = ym + (self.y1 - ym) * k
        if k > 0:
            p.moveTo(self.x + 60, yt); p.lineTo(self.x, yt); p.lineTo(self.x, ym - 40); p.lineTo(self.x - 70, ym)
            p.lineTo(self.x, ym + 40); p.lineTo(self.x, yb); p.lineTo(self.x + 60, yb)
            c.drawPath(p, paint((0, 0, 0), 0.6 * a, stroke=30, blur=8))
            c.drawPath(p, paint(self.rgb, a, stroke=20))
        for (text, size, font, rgb, tl, dy), (bx0, by0, bx1, by1, _) in zip(self.rows, self.label_boxes(res)):
            if tl > 0 and t < tl:
                continue
            kk = 1.0 if tl <= 0 else ramp(t, tl, 0.08)
            sc = 1.0 + (0.14 * (1 - ease_out_cubic(ramp(t, tl, 0.2))) if tl > 0 else 0.0)
            c.save(); scale_at(c, sc, sc, bx1, by1 - size * 0.35)
            dtext(c, res, text, bx1 + 10, by1 + 14, size, font, paint((0, 0, 0), 0.8 * a * kk, blur=size * 0.06), 0.02, "right")
            dtext(c, res, text, bx1, by1, size, font, paint(rgb, a * kk), 0.02, "right")
            c.restore()


class Thread(It):
    """The gold thread, level at y, from x0 to x1: draws on left to right from t_in to t_end; pins (gold beads) at
    pins = [(x, t)]."""
    z = 67

    def __init__(self, x0, x1, y, t_in, t_end, pins, t_out=None, rgb=GOLD_HI):
        super().__init__(t_in, t_out, None, True)
        self.x0, self.x1, self.y, self.t_end, self.pins, self.rgb = x0, x1, y, t_end, pins, rgb

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 100, self.y - 200, self.x1 + 100, self.y + 200)

    def cues(self):
        return [("slide", self.t_in, 0.14, {})] + [("pop", tp, 0.3, {}) for _, tp in self.pins]

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0 or t < self.t_in:
            return
        u = ease_in_out(min(1.0, (t - self.t_in) / max(0.05, self.t_end - self.t_in)))
        xe = self.x0 + (self.x1 - self.x0) * u
        c.drawLine(self.x0, self.y + 10, xe, self.y + 10, paint((0, 0, 0), 0.6 * a, stroke=22, blur=6))
        c.drawLine(self.x0, self.y, xe, self.y, paint(self.rgb, 0.4 * a, stroke=40, blur=16))
        c.drawLine(self.x0, self.y, xe, self.y, paint(self.rgb, a, stroke=13))
        for x, tp in self.pins:
            if t >= tp:
                e = ease_out_back(ramp(t, tp, 0.25), 2.0)
                c.drawCircle(x, self.y, 44 * e, paint((0, 0, 0), 0.5 * a, blur=10))
                c.drawCircle(x, self.y, 38 * e, metal(0, self.y - 38, 0, self.y + 38, "gilt", a))
                gk = 1 - ramp(t, tp, 0.8)
                if gk > 0:
                    c.drawCircle(x, self.y, 120, paint(GOLD_HI, 0.45 * a * gk, blur=40))


class Arrow(It):
    """A horizontal arrow from xa to xb at y that draws on from t_in (head at xb), with a label under it."""
    z = 67

    def __init__(self, xa, xb, y, t_in, label, size, rgb=GOLD_HI, t_label=None, t_out=None, font="note"):
        super().__init__(t_in, t_out, None, True)
        self.xa, self.xb, self.y, self.label, self.size, self.rgb, self.font = xa, xb, y, label, size, rgb, font
        self.t_label = t_label if t_label is not None else t_in + 0.3

    def bounds(self, res):
        return skia.Rect.MakeLTRB(min(self.xa, self.xb) - 1500, self.y - 200, max(self.xa, self.xb) + 1500, self.y + 600)

    def cues(self):
        return [("pencil", self.t_in, 0.14, {"dur": 0.5})]

    def label_box(self, res):
        w = tw(res, self.label, self.size, self.font, 0.03)
        xm = (self.xa + self.xb) / 2
        yb = self.y + 110 + cap_h(res, self.font, self.size)
        return xm - w / 2, yb - cap_h(res, self.font, self.size), xm + w / 2, yb

    def draw(self, c, res, t):
        a = self.fade(t)
        u = ease_in_out(ramp(t, self.t_in, 0.5))
        if a <= 0 or u <= 0:
            return
        xe = self.xa + (self.xb - self.xa) * u
        c.drawLine(self.xa, self.y + 8, xe, self.y + 8, paint((0, 0, 0), 0.6 * a, stroke=26, blur=6))
        c.drawLine(self.xa, self.y, xe, self.y, paint(self.rgb, a, stroke=18))
        s = 1 if self.xb > self.xa else -1
        p = skia.Path()
        p.moveTo(xe + s * 40, self.y); p.lineTo(xe - s * 70, self.y - 60); p.lineTo(xe - s * 70, self.y + 60); p.close()
        c.drawPath(p, paint(self.rgb, a))
        c.drawLine(self.xa, self.y - 50, self.xa, self.y + 50, paint(self.rgb, a, stroke=16))
        if t >= self.t_label:
            k = ramp(t, self.t_label, 0.25)
            bx0, by0, bx1, by1 = self.label_box(res)
            xm = (bx0 + bx1) / 2
            dtext(c, res, self.label, xm + 8, by1 + 12, self.size, self.font, paint((0, 0, 0), 0.8 * a * k, blur=self.size * 0.06), 0.03, "center")
            dtext(c, res, self.label, xm, by1, self.size, self.font, paint(self.rgb, a * k), 0.03, "center")


class Ghost(It):
    """The pipe Jake never grows: a red dashed outline from y1 (bottom) up to y0 (top) around x, w wide, drawing up from
    t_in; a faint red fill."""
    z = 66

    def __init__(self, x, w, y0, y1, t_in, t_out=None):
        super().__init__(t_in, t_out, None, True)
        self.x, self.w, self.y0, self.y1 = x, w, y0, y1

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w, self.y0 - 200, self.x + self.w, self.y1 + 100)

    def cues(self):
        return [("riser", self.t_in, 0.12, {"dur": 0.6})]

    def draw(self, c, res, t):
        a = self.fade(t)
        u = ease_in_out(ramp(t, self.t_in, 0.7))
        if a <= 0 or u <= 0:
            return
        yt = self.y1 + (self.y0 - self.y1) * u
        r = skia.Rect.MakeLTRB(self.x - self.w / 2, yt, self.x + self.w / 2, self.y1)
        c.drawRect(r, paint(RED, 0.16 * a))
        d = paint(RED, a, stroke=14)
        d.setPathEffect(skia.DashPathEffect.Make([50.0, 34.0], 0.0))
        c.drawRect(r, d)


class Stamp(It):
    """CUT OFF: red letters slammed on at t_in (scale from big, a shake), right-aligned at x, baseline y."""
    z = 69

    def __init__(self, text, x, y, size, t_in, t_out=None, rot=-4.0):
        super().__init__(t_in, t_out, None, True)
        self.text, self.x, self.y, self.size, self.rot = text, x, y, size, rot

    def bounds(self, res):
        w = tw(res, self.text, self.size, "fig", 0.04)
        return skia.Rect.MakeLTRB(self.x - w - 300, self.y - self.size - 300, self.x + 300, self.y + 300)

    def box(self, res):
        w = tw(res, self.text, self.size, "fig", 0.04)
        return self.x - w - 60, self.y - cap_h(res, "fig", self.size) - 60, self.x + 60, self.y + 60

    def cues(self):
        return [("stamp", self.t_in, 0.34, {})]

    def shakes(self):
        return [(self.t_in + 0.05, 16.0, 0.3)]

    def draw(self, c, res, t):
        a = self.fade(t)
        u = ramp(t, self.t_in, 0.14)
        if a <= 0 or u <= 0:
            return
        k = 1 + 0.6 * (1 - ease_out_cubic(u))
        x0, y0, x1, y1 = self.box(res)
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        c.save(); c.rotate(self.rot, cx, cy); scale_at(c, k, k, cx, cy)
        c.drawRRect(rrect(x0, y0, x1, y1, 30), paint(RED, a * u, stroke=22))
        dtext(c, res, self.text, self.x + 10, self.y + 14, self.size, "fig", paint((0, 0, 0), 0.7 * a * u, blur=10), 0.04, "right")
        dtext(c, res, self.text, self.x, self.y, self.size, "fig", paint(RED, a * u), 0.04, "right")
        c.restore()


class Label(It):
    """Plain lettering with a soft shadow, rising in at t_in (rows [(text, size, font, rgb)], aligned at x)."""
    z = 70

    def __init__(self, rows, x, y, t_in=-5.0, t_out=None, align="right", gap=70.0):
        super().__init__(t_in, t_out, None, False)
        self.rows, self.x, self.y, self.align, self.gap = rows, x, y, align, gap

    def boxes(self, res):
        out, y = [], self.y
        for text, size, font, rgb in self.rows:
            w = tw(res, text, size, font, 0.03)
            h = cap_h(res, font, size)
            x0 = self.x - w if self.align == "right" else (self.x - w / 2 if self.align == "center" else self.x)
            out.append((x0, y - h, x0 + w, y))
            y += self.gap + h
        return out

    def bounds(self, res):
        b = self.boxes(res)
        return skia.Rect.MakeLTRB(min(q[0] for q in b) - 200, b[0][1] - 300, max(q[2] for q in b) + 200, b[-1][3] + 300)

    def draw(self, c, res, t):
        u = 1.0 if self.t_in <= 0 else ramp(t, self.t_in, 0.3)
        a = self.fade(t) * u
        if a <= 0:
            return
        rise = (1 - ease_out_cubic(u)) * 60
        for (text, size, font, rgb), (x0, y0, x1, y1) in zip(self.rows, self.boxes(res)):
            dtext(c, res, text, x0 + 8, y1 + 12 + rise, size, font, paint((0, 0, 0), 0.8 * a, blur=size * 0.06), 0.03, "left")
            dtext(c, res, text, x0, y1 + rise, size, font, paint(rgb, a), 0.03, "left")


class Leader(It):
    """A thin line from a plaque to a pipe's foot, with a dot at the pipe, drawing on from t_in. elbow=True runs it
    across first and then straight up (so it clears the age plates on the toe board)."""
    z = 62

    def __init__(self, a, b, rgb, t_in, t_out=None, elbow=False):
        super().__init__(t_in, t_out, None, False)
        self.a, self.b, self.rgb = a, b, rgb
        self.pts = [a, (b[0], a[1]), b] if elbow else [a, b]

    def bounds(self, res):
        xs, ys = [p[0] for p in self.pts], [p[1] for p in self.pts]
        return skia.Rect.MakeLTRB(min(xs) - 100, min(ys) - 100, max(xs) + 100, max(ys) + 100)

    def draw(self, c, res, t):
        a = self.fade(t)
        u = ease_in_out(ramp(t, self.t_in, 0.35))
        if a <= 0 or u <= 0:
            return
        p = skia.Path()
        p.moveTo(*self.pts[0])
        for q in self.pts[1:]:
            p.lineTo(*q)
        from engine import partial_path
        seg = partial_path(p, u)
        c.save(); c.translate(6, 8); c.drawPath(seg, paint((0, 0, 0), 0.6 * a, stroke=18, blur=5)); c.restore()
        c.drawPath(seg, paint(self.rgb, a, stroke=11))
        if u >= 1:
            x1, y1 = self.b
            c.drawCircle(x1, y1, 30, paint(self.rgb, a))
            c.drawCircle(x1, y1, 30, paint((0, 0, 0), 0.5 * a, stroke=5))


class Candle(It):
    """A candle with a flickering flame and a warm glow."""
    z = 45

    def __init__(self, x, y, seed=1, h=420.0):
        super().__init__(-5.0, None, None, False)
        self.x, self.y, self.seed, self.h = x, y, seed, h

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 900, self.y - self.h - 1100, self.x + 900, self.y + 300)

    def draw(self, c, res, t):
        x, y, s = self.x, self.y, self.seed
        f = 1 + 0.08 * math.sin(t * 13.1 + s) + 0.05 * math.sin(t * 23.7 + 2 * s) + 0.04 * math.sin(t * 5.3 + s)
        top = y - self.h
        c.drawRect(skia.Rect.MakeLTRB(x - 110, y - 20, x + 110, y + 40), metal(x - 110, 0, x + 110, 0, "brass"))
        c.drawRect(skia.Rect.MakeLTRB(x - 55, top, x + 55, y - 20), lin(x - 55, 0, x + 55, 0, [(190, 176, 150), (246, 238, 220), (160, 146, 120)]))
        c.drawCircle(x, top - 90, 700 * f, rad(x, top - 90, 700 * f, [(255, 170, 80, 60), (255, 140, 60, 0)]))
        fl = skia.Path()
        fh = 150 * f
        sway = 10 * math.sin(t * 3.1 + s)
        fl.moveTo(x, top - 10); fl.quadTo(x - 42, top - fh * 0.45, x + sway, top - fh); fl.quadTo(x + 42, top - fh * 0.45, x, top - 10)
        c.drawPath(fl, paint((255, 190, 90), 0.95, blur=6))
        c.drawCircle(x, top - fh * 0.32, 18, paint((255, 250, 220), 0.95, blur=6))


class Motes(It):
    """Dust drifting in a soft shaft of light from the upper left (world-anchored)."""
    z = 76

    def __init__(self, x0, y0, x1, y1, n=150, seed=5):
        super().__init__(-5.0, None, None, False)
        rng = np.random.default_rng(seed)
        self.x0, self.y0, self.x1, self.y1 = x0, y0, x1, y1
        self.p = rng.uniform(0, 1, (n, 2))
        self.r = rng.uniform(5, 16, n)
        self.ph = rng.uniform(0, 6.28, n)
        self.sp = rng.uniform(0.004, 0.012, n)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0, self.y0, self.x1, self.y1)

    def draw(self, c, res, t):
        # the shaft
        p = skia.Path()
        p.moveTo(self.x0, self.y0); p.lineTo(self.x0 + 2600, self.y0); p.lineTo(self.x1, self.y1); p.lineTo(self.x1 - 2600, self.y1); p.close()
        sp = lin(self.x0, self.y0, self.x1, self.y1, [(255, 226, 170, 0), (255, 226, 170, 20), (255, 226, 170, 6)], [0.0, 0.4, 1.0])
        sp.setBlendMode(skia.BlendMode.kScreen)
        c.drawPath(p, sp)
        W, H = self.x1 - self.x0, self.y1 - self.y0
        for (u, v), r, ph, s in zip(self.p, self.r, self.ph, self.sp):
            uu = (u + s * t) % 1.0
            vv = (v + 0.6 * s * t + 0.01 * math.sin(t * 0.7 + ph)) % 1.0
            x = self.x0 + (W - 2600) * vv + uu * 2600
            y = self.y0 + vv * H
            al = 0.25 + 0.25 * math.sin(t * 1.3 + ph)
            c.drawCircle(x, y, r, paint((255, 236, 200), max(0.0, al), blur=r * 0.6))


# ------------------------------------------------------------------ frame furniture
class Band(Item):
    """Frame furniture. Bottom (top=False): from y down, the organ's plain lower case in shadow, world-anchored walnut
    with a soft upper edge, so the frame below the scene reads as the same organ (the captions and the fixed line sit
    on it; nothing of the scene shows through). Top (top=True): a dark fade from the top edge to y (the player's icons)."""
    z = 95

    def __init__(self, y, top, rgb=(14, 9, 7), soft=0.022, tint=118):
        super().__init__(-5.0, None, None, False)
        self.y, self.top, self.rgb, self.soft, self.tint = y, top, rgb, soft, tint

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, H = size.width(), size.height()
        m = c.getTotalMatrix()
        c.save(); c.resetMatrix()
        if self.top:
            y0, y1 = H * (self.y + self.soft / 2), H * (self.y - self.soft / 2)     # opaque above y1, clear below y0
            r = skia.Rect.MakeLTRB(0, 0, W, y0)
        else:
            y0, y1 = H * (self.y - self.soft / 2), H * (self.y + self.soft / 2)
            r = skia.Rect.MakeLTRB(0, y0, W, H)
        c.saveLayer(r, None)
        c.drawRect(r, paint(self.rgb, 1.0))
        c.save(); c.clipRect(r); c.setMatrix(m)
        tile_rect(c, tex(res, "wood", 2048), res.view, BOARD.WOOD_W, 300, 0, tinted((self.tint, self.tint * 0.94, self.tint * 0.9)),
                  th_=BOARD.WOOD_H)
        c.restore()
        if not self.top:
            c.drawRect(r, lin(0, y0, 0, H, [(0, 0, 0, 40), (0, 0, 0, 0), (0, 0, 0, 120)], [0.0, 0.25, 1.0]))
        mk = lin(0, y0, 0, y1, [(0, 0, 0, 0), (0, 0, 0, 255)])
        mk.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(skia.Rect.MakeLTRB(0, min(y0, y1), W, max(y0, y1)), mk)
        c.restore()
        c.restore()


class Disclaimer(Item):
    """The fixed line just under the scene, all film long."""
    z = 97

    def __init__(self, text, frac_y=0.692, size_frac=0.0158):
        super().__init__(-5.0, None, None, False)
        self.text, self.fy, self.fs = text, frac_y, size_frac

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, H = size.width(), size.height()
        c.save(); c.resetMatrix()
        fs = min(H * self.fs, fit(res, self.text, 0.76 * W, "notes", 0.04))
        x, y = 0.465 * W, H * self.fy
        dtext(c, res, self.text, x, y, fs, "notes", paint((0, 0, 0), 0.85, blur=fs * 0.25), 0.04, "center")
        dtext(c, res, self.text, x, y, fs, "notes", paint((226, 210, 182), 0.92), 0.04, "center")
        c.restore()


# ------------------------------------------------------------------ build
def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    BOARD.make()
    look = dict(board="wall.png", bg=BG, grade=(1.03, 1.0, 0.95), grain=0.02, glow=0.3, vignette=0.6, curve=0.18, dim=DIM)
    film = Film(dur, fps=30, look=look)
    kit.use_look("night")
    film.fade_in, film.fade_out = 0.0, 0.0                       # the last frame IS the first frame
    film.room_tone = [[0, dur]]
    add = film.add
    res = doc.res()
    film._frames = []

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.3, zmax=1.6, radius=None, anchor="center", left=None):
        """Camera key that frames the world box x0..x1, y0..y1 between LEFT_F..RIGHT_F and TOP_F..BOT_F."""
        zw, zh = (RIGHT_F - LEFT_F) * FW / (x1 - x0), (BOT_F - TOP_F) * FH / (y1 - y0)
        z = min(zmax, zw, zh) * k
        film._frames.append((round(t, 2), round(zw, 3), round(zh, 3)))
        cx = (x0 + x1) / 2 + (0.5 - (LEFT_F + RIGHT_F) / 2) * FW / z
        cy = (y0 + y1) / 2 + (0.5 - (TOP_F + BOT_F) / 2) * FH / z
        if left is not None:
            cx = left + 0.5 * FW / z
        if anchor == "bottom":
            cy = y1 + (0.5 - BOT_F) * FH / z
        elif anchor == "top":
            cy = y0 + (0.5 - TOP_F) * FH / z
        film.cam(t, cx, cy, z, rot)
        lx, ly = light or ((x0 + x1) / 2, (y0 + y1) / 2)
        film.focus(t, lx, ly, radius or 0.62 * FH / z, strength)
        return z

    # ============================================================ the clock
    t_rw0 = E(2) + 0.1
    t_rw1 = L(3) + 0.55
    t_go = W(5, "twenty-five") - 0.04
    t35 = W(6, "thirty-five") + 0.04
    t65 = W(7, "sixty-five") + 0.1
    clock = Clock(t_rw0, t_rw1, [(t_go, 25.0), (t35, 35.0), (t65, 65.0)])
    assert t_rw1 < t_go and t65 < L(8)

    world = World()
    film.items[film.items.index(film.board)] = world
    film.board = world

    # ============================================================ the facade
    t_glow = (W(12, "biggest") - 0.15, L(14) + 0.3)
    rank = add(Rank(clock, glow=t_glow))
    lights = {25: [(W(5, "twenty-five") - 0.05, L(7) + 0.2, GOLD)],
              35: [(W(6, "thirty-five") - 0.03, L(7) + 0.4, SILVER)],
              55: [(W(10, "fifty-five") - 0.05, E(11) + 0.3, GOLD)],
              65: [(W(10, "sixty-five") - 0.05, E(11) + 0.3, SILVER)]}
    flashes = {a: clock.t_at(a) for a in AGES if a > 35}
    toe = add(ToeBoard(lights, flashes, clock))
    cx_mid = (CREST[0] + CREST[1]) / 2
    insc = add(Inscription(cx_mid, CREST[2] + 120 + 340, [("SAME " + F.MONTHLY_TXT, 430, "fig"), ("EVERY MONTH", 300, "eng")],
                           gap=95))
    add(Candle(TOWER_L[0] + 325, -2300, seed=1))
    add(Candle(TOWER_R[0] + 325, -3000, seed=2))
    add(Motes(-2600, -6500, 5200, 600))

    # ============================================================ hook: hymn boards (frame 0, and back for the loop)
    t_down = W(14, "start") + 0.1
    lift = (t_rw0 - 0.08, t_down, 700.0)
    hb_x, hb_w = 2260.0, 2300.0
    hbM = add(Plaque(hb_x, -3330, hb_w, [(F.HB_MAYA_TXT, 170, "eng", GOLD, -1.0), (F.M65_TXT, 520, "fig", GOLD_HI, -1.0)],
                     style="gilt", hang=-3330 - CORNICE[1], pad=80, gap=70, sound=None, lift=lift, land_sound=False))
    hbJ = add(Plaque(hb_x, -2280, hb_w, [(F.HB_JAKE_TXT, 170, "eng", SILVER, -1.0), (F.J65_TXT, 520, "fig", SILVER_HI, -1.0)],
                     style="pewter", hang=0.0, pad=80, gap=70, sound=None, lift=lift, land_sound=False))
    hMy0, hMy1 = hbM.y, hbM.y + hbM.height(res)
    hbJ.hang = hbJ.y - hMy1 + 30                     # short chains from Maya's board down to Jake's
    hJy0, hJy1 = hbJ.y, hbJ.y + hbJ.height(res)
    cM = add(Cord((hb_x + hb_w / 2 - 30, (hMy0 + hMy1) / 2), (xpipe("maya", 65), -HMAX - 10), GOLD))
    cJ = add(Cord((hb_x + hb_w / 2 - 30, (hJy0 + hJy1) / 2), (xpipe("jake", 65), Y_LEVEL - 10), SILVER))
    for cd in (cM, cJ):
        cd.away = (t_rw0 - 0.3, t_down + 0.9)
    g1 = add(Glint((hb_x - hb_w / 2, hMy0, hb_x + hb_w / 2, hMy1), W(2, "seven") - 0.05, plaque=hbM))
    g2 = add(Glint((hb_x - hb_w / 2, hJy0, hb_x + hb_w / 2, hJy1), W(2, "three") - 0.05, plaque=hbJ))
    film.cue("shimmer", W(2, "seven"), 0.14)
    film.cue("shimmer", W(2, "three"), 0.12)
    assert hJy1 < Y_LEVEL + 200 and hb_x + hb_w / 2 < xpipe("maya", 55) - pw("maya", 55) / 2 - 40

    # ============================================================ console: knobs, label plates, the card
    tk1, tk2 = W(3, "monthly") - 0.05, W(3, "seven") - 0.05
    k1 = add(Knob(KNOBS[0][0], KNOBS[0][1], KR, F.MONTHLY_TXT, tk1, size=300))
    k2 = add(Knob(KNOBS[1][0], KNOBS[1][1], KR, F.RATE_TXT, tk2, size=380))
    pl1 = add(Plaque(KNOBS[0][0], 3500, 1540, [("EVERY MONTH", 210, "note", INK, -1.0),
                                              ("START OF EACH MONTH", 150, "note", (90, 62, 26), -1.0),
                                              (F.UNTIL_TXT, 150, "note", (90, 62, 26), -1.0)],
                     style="brass", t_in=tk1 + 0.05, pad=60, gap=50, sound="click", swing=0.0))
    pl2 = add(Plaque(KNOBS[1][0], 3500, 1540, [("A YEAR, ASSUMED", 210, "note", INK, -1.0),
                                              ("COMPOUNDED MONTHLY", 150, "note", (90, 62, 26), -1.0),
                                              ("NO FEES OR TAXES", 150, "note", (90, 62, 26), -1.0)],
                     style="brass", t_in=tk2 + 0.05, pad=60, gap=50, sound="click", swing=0.0))
    card = add(Plaque(KNOBS[1][0], 4260, 1520, [("NOT GUARANTEED", 250, "note", RED_D, -1.0), ("UP SOME YEARS,", 205, "note", INK, -1.0),
                                        ("DOWN IN OTHERS", 205, "note", INK, -1.0)],
                      style="card", t_in=L(4) + 0.05, pad=100, gap=70, sound="slide", gain=0.16, swing=1.4))
    for it in (k1, k2, pl1, pl2, card):
        it.t_out = L(6)
    for it in (k1, pl1):
        it.t_out = E(3) - 0.15

    # ============================================================ the start: name tags, Jake's empty slots
    tagM = add(Plaque(420, -1720, 1000, [("MAYA", 250, "eng", GOLD, -1.0), (F.TAG_MAYA_TXT, 170, "note", GOLD_HI, W(5, "twenty-five") - 0.03)],
                      style="gilt", t_in=L(5) + 0.02, hang=500, pad=60, gap=55, sound="click", swing=0.8))
    tagJ = add(Plaque(1520, -1720, 1000, [("JAKE", 250, "eng", SILVER, -1.0), (F.TAG_JAKE_TXT, 170, "note", SILVER_HI, W(6, "thirty-five") - 0.03)],
                      style="pewter", t_in=L(6) + 0.02, hang=500, pad=60, gap=55, sound="click", swing=0.8))
    for tg in (tagM, tagJ):
        tg.t_out = L(8) - 0.4
    xj30, xj35 = xpipe("jake", 30), xpipe("jake", 35)
    wait = add(Arrow(xj30 - 140, xj35 + 140, -470, W(6, "waits") - 0.05, F.WAIT_TXT, 190, rgb=SILVER, t_out=L(7) + 0.6))

    # ============================================================ money put in (line 8), the +$36,000 (line 9)
    xp, wpl = 3790.0, 1560.0
    LE = 1380.0                                     # left edge for lines 8-12: between plates 35 and 40
    tM8, tJ8 = W(8, "one") - 0.03, W(8, "one", 1) - 0.03
    pM = add(Plaque(xp, 430, wpl, [("MAYA PUT IN", 150, "note", GOLD, -1.0), (F.M_INV_TXT, 270, "fig", GOLD_HI, tM8)],
                    style="gilt", t_in=L(8) + 0.05, pad=60, gap=50, sound="click", swing=0.0))
    pJ = add(Plaque(xp, 430 + pM.height(res) + 70, wpl, [("JAKE PUT IN", 150, "note", SILVER, -1.0), (F.J_INV_TXT, 270, "fig", SILVER_HI, tJ8)],
                    style="pewter", t_in=L(8) + 0.25, pad=60, gap=50, sound="click", swing=0.0))
    t_out_plates = L(10) - 0.2
    hfM, hfJ = F.M_inv * HK, F.J_inv * HK
    lM = add(Leader((xp + wpl / 2 - 20, 430 + pM.height(res) / 2), (xpipe("maya", 65), -hfM / 2), GOLD, tM8, t_out_plates, elbow=True))
    lJ = add(Leader((xp + wpl / 2 - 20, pJ.y + pJ.height(res) / 2), (xpipe("jake", 65), -hfJ / 2), SILVER, tJ8, t_out_plates, elbow=True))
    t36 = W(9, "thirty-six") - 0.03
    y_gap = 430 + pM.height(res) + 35
    bd = add(Plaque(2320, y_gap - 230, 1240, [(F.INV_GAP_TXT, 250, "fig", CREAM, t36)], style="gilt", t_in=L(9) - 0.1,
                    pad=60, gap=40, sound="click", swing=0.0, h=460))
    bdl = add(Leader((2320 + 620, y_gap), (xp - wpl / 2 + 20, y_gap), GOLD, t36 + 0.1, t_out_plates))
    for it in (pM, pJ, lM, lJ, bd):
        it.t_out = t_out_plates

    # ============================================================ the gap (+$424K), the level, ten years, cut off
    xb = 3560.0
    t424 = W(9, "four") - 0.03
    tL12 = W(12, "biggest") - 0.1
    br = add(Bracket(xb, -HMAX, Y_LEVEL, xpipe("maya", 65) - pw("maya", 65) / 2, xpipe("jake", 65) - pw("jake", 65) / 2,
                     [(F.GAP_TXT, 420, "fig", GOLD_HI, t424, 150), (F.LAST10_LABEL_TXT, 230, "note", GOLD, tL12, 520)],
                     W(9, "yet") - 0.1, t_out=E(12) + 0.05))
    br.away = (E(9) - 0.05, L(12) - 0.2)
    t55, t65w = W(10, "fifty-five") - 0.05, W(10, "sixty-five") - 0.05
    xm55, xj65 = xpipe("maya", 55), xpipe("jake", 65)
    th = add(Thread(xb - 40, xj65 + pw("jake", 65) / 2 + 30, Y_LEVEL, t55 - 0.15, t65w,
                    [(xm55, t55 + 0.1), (xj65, t65w)], t_out=E(13) + 0.15))
    lab55 = add(Label([(F.LEVEL_M_TXT, 215, "eng", GOLD)], xb - 150, Y_LEVEL - 50, t55, t_out=L(12) - 0.05))
    lab65 = add(Label([(F.LEVEL_J_TXT, 215, "eng", SILVER)], xb - 150, Y_LEVEL + 60 + cap_h(res, "eng", 215), t65w,
                      t_out=L(12) - 0.05))
    arr = add(Arrow(X(65), X(55), TOE_B + 120, W(11, "Ten") - 0.08, F.SOONER_TXT, 220, rgb=GOLD_HI,
                    t_label=W(11, "Ten") + 0.12, t_out=L(13) + 0.05))
    gh = add(Ghost(xj65, pw("jake", 65), -HMAX, Y_LEVEL, W(13, "delay") - 0.15, t_out=E(13) + 0.1))
    cut = add(Stamp("CUT OFF", xj65 - pw("jake", 65) / 2 - 110, -2900, 290, W(13, "cuts") - 0.04, t_out=E(13) + 0.1))

    # ============================================================ camera
    # frame 0 (and the loop): the right end of the facade, the crest inscription, the two hymn boards
    box0 = (450.0, CREST[2] - 40, 5050.0, TOE_B + 20)
    L0 = 158.0                                      # frame-0 left edge: between plates 25 and 30
    z0 = frame(0.0, *box0, rot=-0.2, strength=0.18, light=(3300, -2200), radius=0.75 * FH / 0.7, left=L0)
    frame(W(1, "double") - 0.1, *box0, rot=-0.12, k=1.012, strength=0.2, light=(3500, -2000), radius=0.72 * FH / 0.7, left=L0)
    frame(E(1) + 0.05, *box0, rot=-0.08, k=1.02, strength=0.2, light=(3300, -2100), radius=0.72 * FH / 0.7, left=L0)
    # line 2: push in on the boards (the 65 pair at the right edge)
    box2 = (1050.0, CORNICE[1] + 120, 4150.0, hJy1 + 280)
    frame(L(2) + 0.35, *box2, rot=-0.1, strength=0.3, light=(hb_x, (hMy0 + hMy1) / 2), anchor="top")
    frame(W(2, "three") + 0.1, *box2, rot=-0.05, k=1.01, strength=0.3, light=(hb_x, (hJy0 + hJy1) / 2), anchor="top")
    frame(E(2) + 0.02, *box2, rot=-0.02, k=1.015, strength=0.3, light=(hb_x, (hJy0 + hJy1) / 2), anchor="top")
    # the rewind: pull back over the whole facade while the pipes sink, then down to the console
    boxR = (-400.0, -4300.0, 5300.0, 3300.0)
    frame((t_rw0 + t_rw1) / 2 - 0.05, *boxR, rot=0.0, strength=0.15)
    box3 = (-170.0, 2240.0, 3150.0, 4410.0)
    frame(L(3) + 0.85, *box3, rot=0.1, strength=0.3, light=(KNOBS[0][0], KNOBS[0][1]))
    frame(tk1 + 0.15, *box3, rot=0.06, k=1.01, strength=0.3, light=(KNOBS[0][0], KNOBS[0][1] + 200))
    frame(tk2 + 0.15, *box3, rot=0.03, k=1.02, strength=0.3, light=(KNOBS[1][0], KNOBS[1][1] + 200))
    frame(E(3) + 0.05, *box3, rot=0.0, k=1.025, strength=0.3, light=(1500, 3100))
    # line 4: the card
    box4 = (1450.0, 2240.0, 3150.0, 4260.0 + card.height(res) + 80)
    frame(L(4) + 0.3, *box4, rot=-0.1, strength=0.3, light=(2300, 4000))
    frame(E(4) + 0.05, *box4, rot=-0.06, k=1.02, strength=0.3, light=(2300, 4200))
    # lines 5-6: the start of the facade (age plates 25-40, the name tags, Jake's empty holes)
    box5 = (-330.0, -1800.0, 2080.0, TOE_B + 60)
    box5a = (-330.0, -1500.0, 1480.0, TOE_B + 60)
    frame(L(5) + 0.25, *box5a, rot=0.12, strength=0.3, light=(400, -700), anchor="bottom")
    frame(W(5, "twenty-five") + 0.15, *box5a, rot=0.08, k=1.01, strength=0.3, light=(400, -400), anchor="bottom")
    frame(L(6) + 0.15, *box5, rot=0.04, k=1.015, strength=0.3, light=(1200, -700), anchor="bottom")
    frame(t35 + 0.05, *box5, rot=0.0, k=1.02, strength=0.3, light=(1200, -500), anchor="bottom")
    # line 7: pull back and climb with the rank as the clock runs to 65
    boxF = (-330.0, CREST[2] - 40, 5150.0, TOE_B + 60)
    tt = t35 + 0.3
    while tt < t65 - 0.15:
        A = clock.A(tt)
        Hn = F.balance("maya", A) * HK
        bx1 = max(box5[2], X(min(65, A + 5)) + 600)
        by0 = min(box5[1], -Hn - 900)
        frame(tt, -330.0, by0, bx1, TOE_B + 60, rot=0.0, strength=0.25, light=(X(A) + 200, -Hn * 0.6), anchor="bottom")
        tt += 0.2
    frame(t65 + 0.25, *boxF, rot=0.0, strength=0.2, light=(3000, -2200), anchor="bottom")
    frame(E(7) + 0.1, *boxF, rot=0.04, k=1.01, strength=0.2, light=(3500, -2000), anchor="bottom")
    # line 8: the feet and the put-in plates
    box8 = (1350.0, -1000.0, 5150.0, pJ.y + pJ.height(res) + 60)
    frame(L(8) + 0.3, *box8, rot=-0.08, strength=0.3, light=(xp, 800), anchor="bottom", left=LE)
    frame(tM8 + 0.1, *box8, rot=-0.05, k=1.01, strength=0.3, light=(xp + 300, 600), anchor="bottom", left=LE)
    frame(tJ8 + 0.1, *box8, rot=-0.02, k=1.015, strength=0.3, light=(xp + 300, 1100), anchor="bottom", left=LE)
    # line 9: the +$36,000 badge, then tilt up the gold pipe to the +$424K bracket
    frame(t36 + 0.1, *box8, rot=0.0, k=1.02, strength=0.3, light=(2600, 900), anchor="bottom", left=LE)
    frame(W(9, "yet") - 0.05, *box8, rot=0.02, k=1.025, strength=0.3, light=(2900, 800), anchor="bottom", left=LE)
    box9 = (1250.0, CREST[2] - 40, 5150.0, Y_LEVEL + 330)
    frame(t424 + 0.05, *box9, rot=0.08, strength=0.3, light=(3300, -2650), anchor="top", left=LE)
    frame(E(9) + 0.05, *box9, rot=0.05, k=1.012, strength=0.3, light=(3300, -2650), anchor="top", left=LE)
    # lines 10-11: the gold thread, the age plates 55 and 65, the arrow
    lb = arr.label_box(res)
    box10 = (1300.0, Y_LEVEL - 500, 5150.0, lb[3] + 90)
    frame(L(10) + 0.3, *box10, rot=-0.08, strength=0.3, light=(3300, -1300), anchor="bottom", left=LE)
    frame(t65w + 0.1, *box10, rot=-0.05, k=1.012, strength=0.3, light=(3700, -1000), anchor="bottom", left=LE)
    frame(L(11) + 0.15, *box10, rot=0.0, k=1.02, strength=0.3, light=(4200, 0), anchor="bottom", left=LE)
    frame(E(11) + 0.15, *box10, rot=0.03, k=1.03, strength=0.3, light=(4200, 100), anchor="bottom", left=LE)
    # line 12: up to the top of her last two pipes; line 13: the ghost and CUT OFF
    frame(L(12) + 0.3, *box9, rot=0.08, strength=0.3, light=(3700, -2600), anchor="top", left=LE)
    frame(W(12, "end") + 0.05, *box9, rot=0.05, k=1.012, strength=0.3, light=(4000, -2800), anchor="top", left=LE)
    frame(max(W(12, "end") + 0.15, E(12) + 0.02), *box9, rot=0.045, k=1.014, strength=0.3, light=(4000, -2800), anchor="top", left=LE)
    box13 = (2400.0, -3860.0, 5150.0, Y_LEVEL + 330)
    frame(L(13) + 0.25, *box13, rot=-0.06, strength=0.3, light=(xj65, -2700), anchor="top")
    frame(W(13, "cuts") + 0.1, *box13, rot=-0.03, k=1.012, strength=0.3, light=(xj65 - 300, -2800), anchor="top")
    frame(E(13) + 0.12, *box13, rot=-0.02, k=1.016, strength=0.3, light=(xj65 - 300, -2800), anchor="top")
    # line 14: the whole loft, then back onto the frame-0 key
    frame(L(14) + 0.4, *boxF, rot=0.0, strength=0.18, light=(2400, -2000), anchor="bottom")
    frame(W(14, "start") + 0.1, *boxF, rot=-0.05, k=1.008, strength=0.18, light=(2600, -2000), anchor="bottom")

    # ============================================================ the loop: back onto the frame-0 key
    hold0 = math.ceil((dur - 0.6) * 30) / 30
    t_A = hold0 - 0.06
    frame(t_A, *box0, rot=-0.2, strength=0.18, light=(3300, -2200), radius=0.75 * FH / 0.7, left=L0)

    def wob(t):
        hx = 7 * math.sin(t * 0.83 + 1.3) + 4 * math.sin(t * 1.71 + 0.2) + 2.5 * math.sin(t * 3.3)
        hy = 6 * math.sin(t * 0.67 + 2.1) + 3.5 * math.sin(t * 1.93 + 1.1) + 2 * math.sin(t * 2.9 + 0.5)
        hr = 0.12 * math.sin(t * 0.51 + 0.4) + 0.05 * math.sin(t * 1.37)
        return hx, hy, hr
    k0 = [k for k in film.cam_keys if k[0] == 0.0][0]
    w0 = wob(0.0)
    n0 = int(math.ceil((dur - 0.6) * 30))
    hold = [n / 30 for n in range(n0, int(math.floor(dur * 30)) + 1)] + [dur]
    assert t_A < hold[0] - 0.05 and W(14, "start") + 0.6 < t_A, ("no room for the loop", t_A, hold[0])
    assert t_down + 0.9 < hold[0] and L(14) + 0.3 + 0.4 < hold[0]
    for th_ in hold:
        w1 = wob(th_)
        film.cam_keys.append((th_, k0[1] + (w0[0] - w1[0]) / k0[3], k0[2] + (w0[1] - w1[1]) / k0[3], k0[3], k0[4] + w0[2] - w1[2]))
    f0 = [f for f in film.focus_keys if f[0] == 0.0][0]
    film.focus(dur - 0.6, *f0[1:])
    film.focus(dur, *f0[1:])
    film._cam = None
    for th_ in hold:
        c0_, c1_ = film.camera(0.0), film.camera(th_)
        assert max(abs(a - b) for a, b in zip(c0_, c1_)) < 1e-3, (th_, c0_, c1_)

    add(Band(0.655, False))
    add(Band(0.061, True, soft=0.014))
    add(Disclaimer(F.DISCLAIMER_TXT))

    # sound: the rewind, each pipe sliding up on the run, the swell to 65
    film.cue("slide", t_rw0, 0.2)
    film.cue("riser", t_go, 0.16, dur=max(0.5, t65 - t_go))
    for a in AGES:
        for who in ("maya", "jake"):
            start = 25 if who == "maya" else 35
            begin = max(a - 5, start)
            if final_val(who, a) > 0 and begin < 65:
                tb = clock.t_at(begin + 0.01) if begin > 25 else t_go
                film.cue("pop", tb, 0.04 if who == "jake" else 0.05)
    film.cue("impact", t65 + 0.02, 0.24)
    film.cue("shimmer", t65 + 0.05, 0.16)
    film.cue("shimmer", t_glow[0] + 0.1, 0.12)
    auto = [c for c in film.all_cues() if c["type"] == "whoosh"]
    film.auto_whoosh = False
    for c in auto:
        film.cue("whoosh", max(0.0, c["t"] - 0.08), round(min(0.4, 0.55 * c["gain"]), 2))
    film._z0 = z0
    film._clock = clock
    film._timing_report = T.report()
    film._items = dict(insc=insc, hbM=hbM, hbJ=hbJ, card=card, tagM=tagM, tagJ=tagJ, wait=wait, pM=pM, pJ=pJ, bd=bd, br=br,
                       lab55=lab55, lab65=lab65, arr=arr, cut=cut, pl1=pl1, pl2=pl2, toe=toe, th=th, gh=gh,
                       g1=g1, g2=g2, bdl=bdl, rank=rank)
    return film
