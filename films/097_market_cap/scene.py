"""097 MARKET CAP VS REVENUE: WALMART SELLS MORE, WORTH LESS.  Vertical Short (1080x1920) on this film's own board, a
dark LED MARKET WALL (make_board.py: the black louvred face of an exchange display wall, every LED off). Everything
on it is LEDs of the same kind, lit: a ticker crawling with the Nov 18 closes, the market-cap blocks built of LED
cells, a 10 x 10 grid of LEDs per dollar of sales, stacks of $1 bricks. Two colours, kept the whole film: AMBER is
Walmart, ICE CYAN is Microsoft (Walmart always on the left, Microsoft on the right); LED RED only for "not".

Remake of 028_market_cap: every number comes from facts.py (the old spec's constants and asserts, re-run, plus a
check of every string shown); script.json fact_notes maps them line by line. Nothing was researched again. Every
figure that depends on a share price carries its date (the Nov 18, 2026 close) on screen.

    TICKER  MSFT 508.29 · WMT 127.36 · CLOSING PRICES, NOV 18, 2026 ·  (crawls across the top of row 0)

    row 0   A  HOOK (frame 0): SELLS MORE, WORTH LESS?   --whip-->   B  VALUE ≠ SALES; MARKET CAP = PRICE × SHARES;
               photos + scoreboard (sales, worth)                       the chart: width = shares, height = price,
                                                                        area = market cap, both blocks to one scale
                       ^                                                         |
                       | crane (the loop)                                        v
    row 1   D  PRICE PAID PER $1 OF SALES:          <--whip--      C  INVESTORS BUY: SALES (struck) / FUTURE PROFITS;
               stacks of $1 bricks, 1.4 vs 11.4                       100 LEDs per $1 of sales: 3 lit vs 40 lit

The last line cranes up from D back to A and lands on the frame-0 key (the Short loops on the same picture).

World units are 4K px at zoom 1; a vertical frame at zoom z shows 3840/z x 6827/z. kit.Cam keeps every hero in the top
70 % / left 88 %; kit.CaptionBand keeps the caption band clean. Every time comes from the voice (kit.Timing: heard
word times). Figures are fixed strings from facts.py: they appear whole, never rolling through other values.

Items written here: LedTape (a crawling LED ticker), Screen (a photo as a lit panel on the wall), NotEqual (a slammed
≠), Arrow (an axis that draws on), CapBlock (a block of LED cells that rises to a price and sweeps across to a share
count), CentGrid (100 LEDs, n lit), BrickStack ($1 bricks dropping to an exact value), Dashed, Glow, Flash, Veil.
"""
import math
import pathlib
import sys

import numpy as np
import skia
from PIL import Image, ImageDraw, ImageFont

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "_kit"))                                    # films/_kit
sys.path.insert(0, str(HERE))                                                    # facts.py, make_board.py
import kit                                                                       # noqa: E402
import facts as F                                                                # noqa: E402
import make_board as BOARD                                                       # noqa: E402
from kit import Cam, CaptionBand, Tag, Timing, Txt, fit  # noqa: E402
from engine import (LOOKS, SAMPLING, Film, Item, PenMark, clamp, draw_text, ease_in_out,  # noqa: E402
                    ease_out_back, ease_out_cubic, paint, partial_path, ramp, text_width, tile_image)

# ------------------------------------------------------------------ the look
INK = (236, 242, 244)            # phosphor white type
MUTE = (142, 156, 162)           # small print on the black wall
AMBER = (255, 172, 46)           # Walmart
CYAN = (82, 214, 255)            # Microsoft
LRED = (255, 72, 72)             # "not"
DARK = (10, 12, 14)              # type on an amber or cyan block
BG = (6, 8, 9)
DIM = (2, 3, 4)
UNLIT = (30, 35, 39)             # an LED that is off (tickers, grids)
HOUSING = (5, 6, 7)

# ------------------------------------------------------------------ the board
XL, XR = -2600, 2600             # column centres
CW = 3500                        # cluster width
FH = kit.FORMATS["short"]["fh"]
UNIFONT = "/usr/share/fonts/opentype/unifont/unifont.otf"


def rrect(x0, y0, x1, y1, r):
    return skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y1), r, r)


def mix(a, b, k):
    return tuple(int(x + (y - x) * k) for x, y in zip(a, b))


# ------------------------------------------------------------------ items
class Glow(Item):
    """A soft pool of light on the wall (screen blend), so the black face is never flat."""
    z = -90

    def __init__(self, x, y, r, a=0.16, rgb=(60, 90, 110), t_in=-2.0, t_out=None):
        super().__init__(t_in, t_out, None, False)
        self.x, self.y, self.r, self.a, self.rgb = x, y, r, a, rgb

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.r, self.y - self.r, self.x + self.r, self.y + self.r)

    def draw(self, c, res, t):
        k = (ramp(t, self.t_in, 0.5) if self.t_in > 0 else 1.0) * self.fade(t)
        if k <= 0:
            return
        A = self.a * k
        g = skia.GradientShader.MakeRadial(skia.Point(self.x, self.y), self.r,
                                           [skia.Color(*self.rgb, int(255 * A)), skia.Color(*self.rgb, int(255 * A * 0.35)),
                                            skia.Color(*self.rgb, 0)], [0.0, 0.45, 1.0])
        p = skia.Paint(AntiAlias=True); p.setShader(g); p.setBlendMode(skia.BlendMode.kScreen)
        c.drawCircle(self.x, self.y, self.r, p)


class Flash(Glow):
    """A glow that swells and fades once (a pulse on a word)."""
    z = 75

    def __init__(self, x, y, r, t, a=0.35, rgb=AMBER, dur=0.7):
        super().__init__(x, y, r, a, rgb, t)
        self.dur = dur

    def visible(self, t):
        return self.t_in - 0.01 <= t <= self.t_in + self.dur + 0.05

    def draw(self, c, res, t):
        u = ramp(t, self.t_in, self.dur)
        if u <= 0 or u >= 1:
            return
        k = math.sin(math.pi * u) ** 1.5
        A = self.a * k
        g = skia.GradientShader.MakeRadial(skia.Point(self.x, self.y), self.r,
                                           [skia.Color(*self.rgb, int(255 * A)), skia.Color(*self.rgb, 0)], [0.0, 1.0])
        p = skia.Paint(AntiAlias=True); p.setShader(g); p.setBlendMode(skia.BlendMode.kScreen)
        c.drawCircle(self.x, self.y, self.r, p)


class Veil(Item):
    """(from 080) Lets an old cluster sink back into the wall: the board's own texture drawn over a world rectangle
    (same world-anchored tiles, so no patch shows). t_out lifts it."""
    z = 90

    def __init__(self, film, x0, y0, x1, y1, t_in, t_out=None, strength=0.94, dur=0.5):
        super().__init__(t_in, t_out, None, False)
        self.board, self.strength, self.dur = film.board, strength, dur
        self.rect = skia.Rect.MakeLTRB(min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1))

    def bounds(self, res):
        return self.rect

    def draw(self, c, res, t):
        a = ease_in_out(ramp(t, self.t_in, self.dur)) * self.fade(t) * self.strength
        r = skia.Rect.MakeLTRB(max(self.rect.left(), res.view.left()), max(self.rect.top(), res.view.top()),
                               min(self.rect.right(), res.view.right()), min(self.rect.bottom(), res.view.bottom()))
        if a <= 0 or r.width() <= 0 or r.height() <= 0:
            return
        c.saveLayerAlpha(r, int(255 * clamp(a)))
        tile_image(c, res.image(self.board.texture, 1024), r, self.board.tile)
        c.restore()


def _bitmap(text):
    """Text -> bool array of lit pixels (Unifont's 16 px bitmap glyphs), thickened one pixel sideways so each stroke
    is two LEDs wide, like a real LED sign."""
    f = ImageFont.truetype(UNIFONT, 16)
    w = int(f.getlength(text)) + 4
    im = Image.new("L", (w, 16), 0)
    ImageDraw.Draw(im).text((0, 0), text, font=f, fill=255)
    a = np.asarray(im) > 110
    b = a.copy(); b[:, 1:] |= a[:, :-1]
    return b


class LedTape(Item):
    """A crawling LED ticker on the wall: a dark housing strip, a grid of unlit LEDs, and text in lit LEDs crawling
    right to left one column at a time (as real tickers do). segments = [(text, rgb), ...], repeated forever.
    (x0, x1) = the strip's span, y = top of the LED field, p = LED pitch (world px)."""
    z = 6

    def __init__(self, x0, x1, y, p, segments, speed=12.0, t_in=-3.0, alpha=1.0, phase=0, loop=None):
        super().__init__(t_in, None, None, False)
        self.x0, self.x1, self.y, self.p, self.speed, self.alpha, self.phase = x0, x1, y, p, speed, alpha, phase
        maps, cols, self.starts = [], [], []
        for text, rgb in segments:
            b = _bitmap(text)
            self.starts.append(len(cols))
            maps.append(b); cols += [rgb] * b.shape[1]
        full = np.concatenate(maps, axis=1)
        used = np.flatnonzero(full.any(axis=1))
        self.bits = full[used[0]: used[-1] + 1]                      # rows actually used (caps + comma tail)
        self.cols = cols
        self.n = self.bits.shape[1]
        self.rows = self.bits.shape[0] + 2                           # one unlit row above and below
        self.h = self.rows * p
        if loop:                                                     # a whole number of laps in the film: seamless loop
            self.speed = max(1, round(speed * loop / self.n)) * self.n / loop

    def shift(self, t):
        return int(self.speed * max(0.0, t + 3.0)) + self.phase

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, self.y - 200, self.x1 + 200, self.y + self.h + 200)

    def draw(self, c, res, t):
        a = self.alpha * (ramp(t, self.t_in, 0.3) if self.t_in > 0 else 1.0)
        if a <= 0:
            return
        p = self.p
        pad = 0.55 * p
        box = skia.Rect.MakeLTRB(self.x0 - pad, self.y - pad, self.x1 + pad, self.y + self.h + pad)
        c.drawRRect(skia.RRect.MakeRectXY(box.makeOutset(18, 18), 30, 30), paint((0, 0, 0), 0.55 * a, blur=40))
        c.drawRRect(skia.RRect.MakeRectXY(box, 24, 24), paint(HOUSING, a))
        c.drawRRect(skia.RRect.MakeRectXY(box, 24, 24), paint((48, 54, 60), 0.9 * a, stroke=8))
        v = res.view
        j0 = max(0, int((v.left() - self.x0) / p) - 1)
        j1 = min(int((self.x1 - self.x0) / p), int((v.right() - self.x0) / p) + 1)
        if j1 <= j0:
            return
        shift = self.shift(t)
        unlit = []
        lit = {}
        for j in range(j0, j1 + 1):
            x = self.x0 + j * p + p / 2
            k = (j + shift) % self.n
            col = self.bits[:, k]
            for r in range(self.rows):
                y = self.y + r * p + p / 2
                if 1 <= r <= self.rows - 2 and col[r - 1]:
                    lit.setdefault(self.cols[k], []).append(skia.Point(x, y))
                else:
                    unlit.append(skia.Point(x, y))
        up = paint(UNLIT, a, stroke=0.5 * p)
        c.drawPoints(skia.Canvas.kPoints_PointMode, unlit, up)
        for rgb, pts in lit.items():
            c.drawPoints(skia.Canvas.kPoints_PointMode, pts, paint(rgb, 0.35 * a, stroke=1.25 * p, blur=0.35 * p))
            c.drawPoints(skia.Canvas.kPoints_PointMode, pts, paint(rgb, a, stroke=0.62 * p))
            c.drawPoints(skia.Canvas.kPoints_PointMode, pts, paint(mix(rgb, (255, 255, 255), 0.55), 0.8 * a, stroke=0.26 * p))


class Screen(Item):
    """A photo as a lit panel set into the wall: a dark bezel, the picture, a thin rim and a faint glass sheen.
    (x, y) = centre, w = picture width (height from the photo's aspect)."""
    z = 12

    def __init__(self, key, x, y, w, aspect, t_in=-2.0, t_out=None):
        super().__init__(t_in, t_out, None, t_in > 0)
        self.key, self.x, self.y, self.w, self.h = key, x, y, w, w / aspect

    def rect(self):
        return skia.Rect.MakeLTRB(self.x - self.w / 2, self.y - self.h / 2, self.x + self.w / 2, self.y + self.h / 2)

    def bounds(self, res):
        return self.rect().makeOutset(300, 300)

    def cues(self):
        return [("pop", self.t_in, 0.5, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        a = (ramp(t, self.t_in, 0.2) if self.t_in > 0 else 1.0) * self.fade(t)
        if a <= 0:
            return
        r = self.rect()
        bez = r.makeOutset(46, 46)
        c.drawRRect(skia.RRect.MakeRectXY(bez.makeOffset(30, 50), 40, 40), paint((0, 0, 0), 0.7 * a, blur=60))
        c.drawRRect(skia.RRect.MakeRectXY(bez, 40, 40), paint((14, 16, 18), a))
        c.drawRRect(skia.RRect.MakeRectXY(bez, 40, 40), paint((60, 66, 72), a, stroke=6))
        ip = skia.Paint(AntiAlias=True); ip.setAlphaf(a)
        c.save(); c.clipRRect(skia.RRect.MakeRectXY(r, 14, 14), skia.ClipOp.kIntersect, True)
        c.drawImageRect(res.image(self.key), r, SAMPLING, ip)
        g = skia.GradientShader.MakeLinear([skia.Point(r.left(), r.top()), skia.Point(r.right(), r.bottom())],
                                           [skia.Color(255, 255, 255, int(30 * a)), skia.Color(255, 255, 255, 0),
                                            skia.Color(255, 255, 255, int(10 * a))], [0.0, 0.45, 1.0])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g)
        c.drawRect(r, gp)
        c.restore()


class NotEqual(Item):
    """A ≠ drawn in LED red that slams in (scale 1.6 -> 1) with a shake. (x, y) = centre, s = width."""
    z = 74

    def __init__(self, x, y, s, t_in, rgb=LRED, t_out=None):
        super().__init__(t_in, t_out, None, True)
        self.x, self.y, self.s, self.rgb = x, y, s, rgb

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.s, self.y - self.s, self.x + self.s, self.y + self.s)

    def cues(self):
        return [("stamp", self.t_in, 0.8, {})]

    def shakes(self):
        return [(self.t_in + 0.05, 18.0, 0.3)]

    def draw(self, c, res, t):
        a = ramp(t, self.t_in, 0.08) * self.fade(t)
        if a <= 0:
            return
        k = 1 + 0.6 * (1 - ease_out_cubic(ramp(t, self.t_in, 0.22)))
        s = self.s
        c.save(); c.translate(self.x, self.y); c.scale(k, k)
        wd = 0.13 * s
        for pass_, (al, wmul, blur) in enumerate(((0.45, 2.2, 0.12 * s), (1.0, 1.0, None))):
            pp = paint(self.rgb, al * a, stroke=wd * wmul, blur=blur)
            pp.setStrokeCap(skia.Paint.kRound_Cap)
            c.drawLine(-s / 2, -0.17 * s, s / 2, -0.17 * s, pp)
            c.drawLine(-s / 2, 0.17 * s, s / 2, 0.17 * s, pp)
            c.drawLine(-0.2 * s, 0.48 * s, 0.2 * s, -0.48 * s, pp)
        c.restore()


class Arrow(Item):
    """A straight line that draws on from p0 to p1, with an arrowhead at p1."""
    z = 22

    def __init__(self, p0, p1, t_in, rgb=MUTE, width=16, head=90, dur=0.45, t_out=None):
        super().__init__(t_in, t_out, None, True)
        self.p0, self.p1, self.rgb, self.wd, self.head, self.dur = p0, p1, rgb, width, head, dur

    def bounds(self, res):
        (x0, y0), (x1, y1) = self.p0, self.p1
        return skia.Rect.MakeLTRB(min(x0, x1) - 200, min(y0, y1) - 200, max(x0, x1) + 200, max(y0, y1) + 200)

    def cues(self):
        return [("slide", self.t_in, 0.35, {})]

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur))
        a = self.fade(t) * ramp(t, self.t_in, 0.1)
        if u <= 0 or a <= 0:
            return
        (x0, y0), (x1, y1) = self.p0, self.p1
        xe, ye = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
        c.drawLine(x0, y0, xe, ye, paint(self.rgb, a, stroke=self.wd))
        th = math.atan2(y1 - y0, x1 - x0)
        hp = skia.Path()
        hp.moveTo(xe + math.cos(th) * self.head * 0.3, ye + math.sin(th) * self.head * 0.3)
        hp.lineTo(xe - math.cos(th - 0.45) * self.head, ye - math.sin(th - 0.45) * self.head)
        hp.lineTo(xe - math.cos(th + 0.45) * self.head, ye - math.sin(th + 0.45) * self.head)
        hp.close()
        c.drawPath(hp, paint(self.rgb, a))


class Dashed(Item):
    """A dashed rule that draws on from (x0, y) to (x1, y)."""
    z = 16

    def __init__(self, x0, x1, y, t_in, rgb=MUTE, width=12, dash=60, gap=50, dur=0.45, alpha=0.8, t_out=None):
        super().__init__(t_in, t_out, None, False)
        self.x0, self.x1, self.y, self.rgb, self.wd, self.dash, self.gap, self.dur, self.alpha = x0, x1, y, rgb, width, dash, gap, dur, alpha

    def bounds(self, res):
        return skia.Rect.MakeLTRB(min(self.x0, self.x1) - 100, self.y - 100, max(self.x0, self.x1) + 100, self.y + 100)

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur))
        a = self.fade(t) * self.alpha
        if u <= 0 or a <= 0:
            return
        p = paint(self.rgb, a, stroke=self.wd)
        p.setPathEffect(skia.DashPathEffect.Make([self.dash, self.gap], 0))
        c.drawLine(self.x0, self.y, self.x0 + (self.x1 - self.x0) * u, self.y, p)


def _cells(c, x0, y0, x1, y1, pitch, rgb, a, seed, top_hot=0.0):
    """Square LED cells on a world-anchored grid inside the rectangle (clipped to it), each a little different."""
    if x1 - x0 <= 1 or y1 - y0 <= 1 or a <= 0:
        return
    rng = np.random.default_rng(seed)
    var = 0.78 + 0.22 * rng.random((96, 96))
    i0, i1 = int(math.floor(x0 / pitch)), int(math.ceil(x1 / pitch))
    j0, j1 = int(math.floor(y0 / pitch)), int(math.ceil(y1 / pitch))
    buckets = {}
    for j in range(j0, j1):
        for i in range(i0, i1):
            k = var[j % 96, i % 96]
            b = min(4, int((k - 0.78) / 0.22 * 5))
            buckets.setdefault(b, []).append(skia.Point(i * pitch + pitch / 2, j * pitch + pitch / 2))
    c.save(); c.clipRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), skia.ClipOp.kIntersect, True)
    for b, pts in buckets.items():
        kk = 0.8 + 0.05 * b
        pp = paint(tuple(int(v * kk) for v in rgb), a, stroke=0.74 * pitch)
        pp.setStrokeCap(skia.Paint.kSquare_Cap)
        c.drawPoints(skia.Canvas.kPoints_PointMode, pts, pp)
    c.restore()


class CapBlock(Item):
    """A market-cap block drawn to scale: width = shares, height = price, so its AREA is the market cap. Built of lit
    LED cells on the wall's grid, with a bright rim. It grows in two moves, like the formula: a column rises to the
    price (t_rise), then sweeps across to the number of shares (t_sweep). t_full (optional) brightens the whole area.
    (x0, base) = bottom-left corner."""
    z = 20

    def __init__(self, x0, base, w, h, rgb, t_rise, t_sweep, dur_rise=0.5, dur_sweep=0.6, t_full=None, pitch=64.0, seed=1,
                 t_out=None):
        super().__init__(t_rise, t_out, None, True)
        self.x0, self.base, self.w, self.h, self.rgb = x0, base, w, h, rgb
        self.t_rise, self.t_sweep, self.dr, self.ds, self.t_full, self.pitch, self.seed = t_rise, t_sweep, dur_rise, dur_sweep, t_full, pitch, seed

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.base - self.h - 300, self.x0 + self.w + 300, self.base + 300)

    def cues(self):
        return [("slide", self.t_rise, 0.45, {}), ("slide", self.t_sweep, 0.5, {})]

    def dims(self, t):
        hr = ease_out_cubic(ramp(t, self.t_rise, self.dr))
        ws = ease_in_out(ramp(t, self.t_sweep, self.ds))
        w0 = min(self.w, 2.0 * self.pitch)
        return w0 + (self.w - w0) * ws, self.h * hr, hr, ws

    def draw(self, c, res, t):
        a = ramp(t, self.t_rise, 0.08) * self.fade(t)
        if a <= 0:
            return
        w, h, hr, ws = self.dims(t)
        if h <= 2:
            return
        x0, y1 = self.x0, self.base
        x1, y0 = x0 + w, y1 - h
        full = ramp(t, self.t_full, 0.35) if self.t_full is not None else 0.0
        r = skia.Rect.MakeLTRB(x0, y0, x1, y1)
        c.drawRect(r.makeOutset(60, 60), paint(self.rgb, (0.10 + 0.10 * full) * a, blur=120))
        c.drawRect(r, paint(self.rgb, 0.10 * a))
        _cells(c, x0, y0, x1, y1, self.pitch, self.rgb, (0.62 + 0.3 * full) * a, self.seed)
        c.drawRect(r, paint(self.rgb, a, stroke=12))
        # the leading edge glows while it moves
        if hr < 1:
            c.drawLine(x0, y0, x1, y0, paint((255, 255, 255), 0.8 * a, stroke=14, blur=10))
        elif 0 < ws < 1:
            c.drawLine(x1, y0, x1, y1, paint((255, 255, 255), 0.8 * a, stroke=14, blur=10))


class CentGrid(Item):
    """100 LEDs in a 10 x 10 square: one per cent of a $1 sale. n of them light (bottom row first, left to right)
    from t_lit, all within dur. (x, y) = centre, q = LED pitch."""
    z = 22

    def __init__(self, x, y, q, n, t_lit, rgb, dur=0.6, t_in=None):
        super().__init__(t_lit - 0.6 if t_in is None else t_in, None, None, True)
        self.x, self.y, self.q, self.n, self.t_lit, self.rgb, self.dur = x, y, q, n, t_lit, rgb, dur

    def bounds(self, res):
        s = 5.5 * self.q + 300
        return skia.Rect.MakeLTRB(self.x - s, self.y - s, self.x + s, self.y + s)

    def pos(self, k):
        """World centre of LED number k (0 = bottom left, row by row upward)."""
        i, j = k % 10, k // 10
        return self.x + (i - 4.5) * self.q, self.y + (4.5 - j) * self.q

    def cues(self):
        if self.n <= 5:
            return [("tick", self.t_lit + self.dur * k / max(1, self.n), 0.7, {}) for k in range(self.n)]
        return [("ticks", self.t_lit, 0.6, {})]

    def draw(self, c, res, t):
        a = ramp(t, self.t_in, 0.3) * self.fade(t)
        if a <= 0:
            return
        q = self.q
        s = 5 * q + 0.55 * q
        c.drawRRect(rrect(self.x - s, self.y - s, self.x + s, self.y + s, 0.3 * q), paint(HOUSING, 0.85 * a))
        c.drawRRect(rrect(self.x - s, self.y - s, self.x + s, self.y + s, 0.3 * q), paint((52, 58, 64), a, stroke=8))
        off, on = [], []
        for k in range(100):
            lt = self.t_lit + self.dur * k / max(1, self.n)
            (on if (k < self.n and t >= lt) else off).append(skia.Point(*self.pos(k)))
        c.drawPoints(skia.Canvas.kPoints_PointMode, off, paint(UNLIT, a, stroke=0.62 * q))
        if on:
            c.drawPoints(skia.Canvas.kPoints_PointMode, on, paint(self.rgb, 0.35 * a, stroke=1.2 * q, blur=0.3 * q))
            c.drawPoints(skia.Canvas.kPoints_PointMode, on, paint(self.rgb, a, stroke=0.66 * q))
            c.drawPoints(skia.Canvas.kPoints_PointMode, on, paint(mix(self.rgb, (255, 255, 255), 0.6), 0.85 * a, stroke=0.24 * q))


class BrickStack(Item):
    """A stack of $1 bricks to an exact value: floor(value) full bricks and one part-brick for the rest, each dropping
    onto the stack in turn (t_in + k * step). (x, base) = bottom centre; w x bh = one brick; gap between bricks."""
    z = 22

    def __init__(self, x, base, w, bh, gap, value, t_in, rgb, step=0.07, label="$1"):
        super().__init__(t_in, None, None, True)
        self.x, self.base, self.w, self.bh, self.gap, self.value, self.rgb, self.step, self.label = x, base, w, bh, gap, value, rgb, step, label
        self.n_full = int(math.floor(value))
        self.frac = value - self.n_full
        self.n = self.n_full + (1 if self.frac > 1e-6 else 0)

    def top(self):
        return self.base - self.n_full * (self.bh + self.gap) - self.frac * self.bh

    def t_done(self):
        return self.t_in + self.step * (self.n - 1) + 0.18

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w, self.top() - 600, self.x + self.w, self.base + 200)

    def cues(self):
        out = []
        for k in range(self.n):
            if k % 2 == 0 or k == self.n - 1:
                out.append(("tick", self.t_in + self.step * k + 0.15, 0.55, {}))
        return out

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        for k in range(self.n):
            tk = self.t_in + self.step * k
            u = ease_out_cubic(ramp(t, tk, 0.18))
            if u <= 0:
                continue
            bh = self.bh if k < self.n_full else self.frac * self.bh
            yb = self.base - k * (self.bh + self.gap) - (1 - u) * 320
            r = skia.Rect.MakeLTRB(self.x - self.w / 2, yb - bh, self.x + self.w / 2, yb)
            aa = a * ramp(t, tk, 0.06)
            c.drawRRect(skia.RRect.MakeRectXY(r.makeOutset(30, 30), 30, 30), paint(self.rgb, 0.16 * aa, blur=50))
            kit._grad_bar(c, r, self.rgb, aa, True, 18)
            c.drawRRect(skia.RRect.MakeRectXY(r, 18, 18), paint(mix(self.rgb, (255, 255, 255), 0.5), 0.7 * aa, stroke=6))
            if k < self.n_full and self.label:
                draw_text(c, res, self.label, self.x, yb - bh * 0.26, bh * 0.62, "mono", DARK, 0.85 * aa, 0.0, "center")


# ------------------------------------------------------------------ the film
def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    BOARD.make()                                                   # assets/prep/ledwall.png (once)
    look = dict(LOOKS["night"], board="ledwall.png", bg=BG, grade=(0.99, 1.0, 1.02), dim=DIM, glow=0.30, vignette=0.62,
                grain=0.02, curve=0.24)
    film = Film(dur, fps=30, look=look)
    S = kit.use_look("night")
    kit._cur.update(ink=INK, mute=MUTE, accent=AMBER, good=CYAN, bad=LRED, on_accent=DARK, dim=DIM, panel=(16, 19, 22),
                    rail=(52, 58, 64))
    S.ink, S.mute, S.accent, S.good, S.bad = INK, MUTE, AMBER, CYAN, LRED
    film.fade_in, film.fade_out = 0.0, 0.0                         # the last frame IS the first frame: no dip to black
    film.room_tone = [[0, dur]]
    add, cue = film.add, film.cue
    cam = Cam(film, "short")
    res = doc.res()
    add(CaptionBand(film))
    SAFE_W, SAFE_H = cam.F["safe_w"], cam.F["safe_h"]

    def tw(text, size, track=0.04, font="cond"):
        return text_width(res, text, size, font, track)

    def blk(t, x, y0, y1, k=1.0, rot=0.0, strength=0.3, light=None, w=CW + 300, zmax=0.92, radius=None, ax=None):
        """Frame the block y0..y1 (width w, centred on x) in the safe box (zoom capped at zmax, times k)."""
        z = min(zmax, cam.fit(w, y1 - y0, 0.95)) * k
        cy = (y0 + y1) / 2
        cam(t, x, cy, z, rot, radius=radius or 0.42 * FH / z, strength=strength, light=light or (x, cy),
            at=SAFE_H / 2, ax=SAFE_W / 2 if ax is None else ax)
        return z

    # ============================================================ the ticker across the top of row 0
    TP = 32.0                                                      # LED pitch of the ticker
    TY = -900
    seg = [(f"MSFT {F.CLOSE_MSFT_TXT}", CYAN), ("   ·   ", MUTE), (f"WMT {F.CLOSE_WMT_TXT}", AMBER), ("   ·   ", MUTE),
           (f"CLOSING PRICES, {F.DATE_TXT}", INK), ("   ·   ", MUTE)]
    tape = add(LedTape(-6600, 6600, TY, TP, seg, speed=13.0, t_in=-3.0, loop=dur))
    TB = TY + tape.h                                               # tape bottom

    # ============================================================ A  HOOK (frame 0): lines 1-2
    AX0, AX1 = XL - CW / 2, XL + CW / 2
    QS = min(800, fit(res, "WORTH LESS?", CW, "cond", 0.03))
    qy1 = TB + 300 + QS * 0.72
    qy2 = qy1 + QS * 0.93
    add(Txt("SELLS MORE,", XL, qy1, QS, -2.0, rgb=INK, track=0.03))
    add(Txt("WORTH LESS?", XL, qy2, QS, -2.0, rgb=AMBER, track=0.03))
    # the photos, as lit panels: Walmart left, Microsoft right, same height
    ph_h = 900
    col_l, col_r = XL - 885, XL + 885
    asp1 = doc.meta["P01"]["w"] / doc.meta["P01"]["h"]
    asp2 = doc.meta["P02"]["w"] / doc.meta["P02"]["h"]
    ph_y = qy2 + 280 + ph_h / 2
    add(Screen("P01", col_l, ph_y, ph_h * asp1, asp1))
    add(Screen("P02", col_r, ph_y, ph_h * asp2, asp2))
    assert ph_h * asp1 < 1700 and ph_h * asp2 < 1700, (ph_h * asp1, ph_h * asp2)
    ny = ph_y + ph_h / 2 + 46 + 250
    add(Txt("WALMART", col_l, ny, 230, -2.0, rgb=AMBER, track=0.12))
    add(Txt("MICROSOFT", col_r, ny, 230, -2.0, rgb=CYAN, track=0.12))
    # the scoreboard: two rows
    NS = 640
    r1y = ny + 360                                                 # row label baseline
    LS = 245                                                       # row labels and their tags
    add(Txt("SALES  ·  FISCAL 2026", AX0, r1y, LS, -2.0, rgb=MUTE, align="left", track=0.05))
    n1y = r1y + 120 + NS * 0.74
    add(Txt(F.SALES_WMT_TXT, col_l, n1y, NS, -2.0, rgb=AMBER, track=0.02))
    add(Txt(F.SALES_MSFT_TXT, col_r, n1y, NS, -2.0, rgb=MUTE, track=0.02))
    r2y = n1y + 360
    add(Txt("WORTH  ·  " + F.DATE_TXT, AX0, r2y, LS, -2.0, rgb=MUTE, align="left", track=0.05))
    n2y = r2y + 120 + NS * 0.74
    add(Txt(F.CAP_WMT_TXT, col_l, n2y, NS, -2.0, rgb=MUTE, track=0.02))
    add(Txt(F.CAP_MSFT_TXT, col_r, n2y, NS, -2.0, rgb=CYAN, track=0.02))
    AB = n2y + 160                                                 # hook bottom
    hook_glows = [((col_l, (TB + AB) / 2, 2600), dict(a=0.13, rgb=(120, 80, 20))),
                  ((col_r, (TB + AB) / 2, 2600), dict(a=0.13, rgb=(20, 80, 120)))]
    for (gx, gy, gr), kw in hook_glows:                            # leave with the hook's veil, back for the loop
        add(Glow(gx, gy, gr, t_out=L(11) - 0.3, **kw))
        add(Glow(gx, gy, gr, t_in=L(13) + 0.2, **kw))
    # line 1: MORE THAN 2x on 'twice'; line 2: ALMOST 4x on 'four' (gone again before the loop: last frame = frame 0)
    t_2x = W(1, "twice") - 0.05
    wN1 = tw(F.SALES_WMT_TXT, NS, 0.02)
    add(PenMark("ellipse", col_l, n1y - NS * 0.36, wN1 * 1.25, NS * 1.08, t_in=t_2x, dur=0.45, width=26, seed=3, rgb=AMBER,
                t_out=L(3) + 0.3))
    add(Tag(F.SALES_X_TXT, AX1, r1y - LS * 0.98, LS, t_2x + 0.1, rgb=AMBER, text_rgb=DARK, align="right",
            t_out=L(3) + 0.3))
    assert tw("SALES  ·  FISCAL 2026", LS, 0.05) + 150 + tw(F.SALES_X_TXT, LS, 0.06) + LS * 0.9 < CW
    t_4x = W(2, "four") - 0.05
    wN2 = tw(F.CAP_MSFT_TXT, NS, 0.02)
    add(PenMark("ellipse", col_r, n2y - NS * 0.36, wN2 * 1.25, NS * 1.08, t_in=t_4x, dur=0.45, width=26, seed=6, rgb=CYAN,
                t_out=L(3) + 0.3))
    add(Tag(F.VALUE_X_TXT, AX1, r2y - LS * 0.98, LS, t_4x + 0.1, rgb=CYAN, text_rgb=DARK, align="right",
            t_out=L(3) + 0.3))
    assert tw("WORTH  ·  " + F.DATE_TXT, LS, 0.05) + 150 + tw(F.VALUE_X_TXT, LS, 0.06) + LS * 0.9 < CW
    cue("impact", t_2x + 0.05, 0.3)
    cue("impact", t_4x + 0.05, 0.4)
    t_how = W(2, "How")
    add(Flash(XL + tw("WORTH LESS?", QS, 0.03) / 2 - QS * 0.2, qy2 - QS * 0.35, 900, t_how - 0.05, a=0.4, rgb=AMBER))
    # frame 0 and the end: the same key
    z0 = min(0.9, cam.fit(CW + 260, AB - TY + 260, 0.95))
    hook_cy = (TY - 130 + AB + 130) / 2
    hook_key = dict(x=XL, y=hook_cy, zoom=z0, rot=-0.25, radius=0.8 * FH / z0, strength=0.1, light=(XL, hook_cy),
                    at=SAFE_H / 2, ax=0.47)
    fw0 = kit.FW / z0
    assert AX0 > XL - 0.47 * fw0 + 0.05 * fw0 and AX1 < XL + (SAFE_W - 0.47) * fw0, (AX0, AX1, fw0)
    cam(0.0, **hook_key)
    cx0 = cam.pos(XL, hook_cy, z0, at=SAFE_H / 2, ax=0.47)[0]
    j_left = int((cx0 - fw0 / 2 + 0.03 * fw0 - tape.x0) / TP)
    tape.phase = (tape.starts[2] - 2 - j_left - tape.shift(0.0)) % tape.n
    cam(W(1, "Walmart") + 0.2, **{**hook_key, "zoom": z0 * 1.01, "rot": -0.2})
    rows_cy = (r1y - 300 + AB) / 2
    cam(t_2x + 0.3, **{**hook_key, "y": hook_cy + 250, "zoom": z0 * 1.04, "rot": -0.1, "light": (XL, n1y)})
    cam(E(1) + 0.1, **{**hook_key, "y": hook_cy + 380, "zoom": z0 * 1.06, "rot": 0.0, "light": (XL, rows_cy)})
    cam(t_4x + 0.3, **{**hook_key, "y": hook_cy + 520, "zoom": z0 * 1.08, "rot": 0.1, "light": (col_r, n2y)})
    cam(E(2) + 0.05, **{**hook_key, "y": hook_cy + 560, "zoom": z0 * 1.09, "rot": 0.15, "light": (XL, rows_cy)})

    # ============================================================ B  MARKET CAP (right, row 0): lines 3-7
    BX0, BX1 = XR - CW / 2, XR + CW / 2
    t3 = L(3)
    t_vout = L(5) - 0.05                                           # VALUE ≠ SALES leaves as the camera rides the chart
    VS = min(760, (CW - 820) * 1000 / (tw("VALUE", 1000, 0.03) + tw("SALES", 1000, 0.03)))
    wv, ws_ = tw("VALUE", VS, 0.03), tw("SALES", VS, 0.03)
    gap_ne = CW - wv - ws_
    assert gap_ne > 650, gap_ne
    vy = TB + 300 + VS * 0.72
    add(Txt("VALUE", BX0, vy, VS, t3 - 0.1, rgb=INK, align="left", track=0.03, t_out=t_vout))
    add(Txt("SALES", BX1, vy, VS, W(3, "sales") - 0.15, rgb=INK, align="right", track=0.03, t_out=t_vout))
    t_not = W(3, "not") - 0.05
    add(NotEqual(BX0 + wv + gap_ne / 2, vy - VS * 0.36, min(520, gap_ne * 0.7), t_not, t_out=t_vout))
    # the formula, typed on
    t4 = L(4)
    FS = min(420, fit(res, "MARKET CAP = PRICE × SHARES", CW, "cond", 0.03))
    fy = vy + 330 + FS * 0.74
    add(Txt("MARKET CAP = PRICE × SHARES", XR, fy, FS, W(4, "called") - 0.05, rgb=INK, track=0.03, type_on=0.9))
    # the chart: one scale for both blocks. width = shares, height = price -> area = market cap
    KP = 5.0                                                       # world px per $ of share price
    KS = 1100 / F.MSFT_SHARES                                      # world px per share (Microsoft's block 1100 wide)
    hM, wM = F.MSFT_PRICE * KP, F.MSFT_SHARES * KS
    hWm, wWm = F.WMT_PRICE * KP, F.WMT_SHARES * KS
    AXX = BX0 + 600                                                # the price axis
    gapB = 230
    xW0 = AXX + 110
    xM0 = xW0 + wWm + gapB
    assert xM0 + wM < BX1 - 150, (xM0 + wM, BX1)
    capl = fy + 420                                                # top of the chart area
    YB = capl + 330 + 640 * 0.74 + 170 + hM                        # baseline
    # check the encoding: the two areas are in the ratio of the market caps, and the widths in the ratio of the shares
    assert abs((wM * hM) / (wWm * hWm) - F.value_ratio) < 1e-6 and abs(wWm / wM - F.WMT_SHARES / F.MSFT_SHARES) < 1e-9
    t_ax = W(4, "price") - 0.1
    add(Arrow((AXX, YB + 40), (AXX, YB - hM - 420), t_ax, rgb=MUTE, width=16, head=95))
    add(Txt("PRICE", AXX - 70, YB - hM - 300, 215, t_ax + 0.15, rgb=MUTE, align="right", track=0.08))
    t_sh = W(4, "shares") - 0.1
    add(Arrow((AXX - 40, YB), (BX1 - 40, YB), t_sh, rgb=MUTE, width=16, head=95))
    add(Txt("SHARES", BX1 - 60, YB - 120, 215, t_sh + 0.15, rgb=MUTE, align="right", track=0.08, t_out=L(5) + 0.2))
    # line 5: Microsoft's block: rises to $508 on 'five hundred', sweeps to 7.4B shares on 'seven'
    t_508 = W(5, "five") - 0.05
    t_74 = W(5, "seven") - 0.05
    t_38 = W(6, "three") - 0.05
    RISE = 0.6
    add(CapBlock(xM0, YB, wM, hM, CYAN, t_508 - 0.1, t_74 - 0.05, dur_rise=RISE, dur_sweep=0.7, t_full=t_38, seed=4))
    add(Dashed(AXX, xM0, YB - hM, t_508 + 0.35, rgb=CYAN, width=12, alpha=0.7))
    add(Txt(F.PRICE_MSFT_TXT, AXX - 70, YB - hM + 300 * 0.36, 300, t_508 + 0.25, rgb=CYAN, align="right", track=0.02))
    add(Txt(F.SHARES_MSFT_TXT + " SHARES", xM0 + wM / 2, YB + 250, 205, t_74 + 0.35, rgb=CYAN, track=0.06,
            max_w=wM + 180))
    add(Txt("MICROSOFT", xM0 + wM / 2, YB + 500, 230, t_508, rgb=CYAN, track=0.1, max_w=wM + 180))
    cue("impact", t_508 + 0.4, 0.25)
    # line 6: $3.8T, the area
    cap_y = YB - hM - 170
    add(Txt(F.CAP_MSFT_TXT, xM0 + wM / 2, cap_y, 640, t_38, rgb=INK, track=0.02))
    add(Txt("MARKET CAP", xM0 + wM / 2, cap_y - 640 * 0.74 - 90, 220, t_38 + 0.15, rgb=CYAN, track=0.1))
    cue("impact", t_38 + 0.02, 0.45)
    # line 7: Walmart's block grows beside it (both moves at once, quicker); $1.0T on 'one'
    t_wm = W(7, "Walmart") - 0.05
    t_1t = W(7, "one") - 0.05
    add(CapBlock(xW0, YB, wWm, hWm, AMBER, t_wm, t_wm + 0.25, dur_rise=0.35, dur_sweep=0.5, t_full=t_1t, seed=9))
    add(Dashed(AXX, xW0, YB - hWm, t_wm + 0.3, rgb=AMBER, width=12, alpha=0.7))
    add(Txt(F.PRICE_WMT_TXT, AXX - 70, YB - hWm + 300 * 0.36, 300, t_wm + 0.3, rgb=AMBER, align="right", track=0.02))
    add(Txt(F.SHARES_WMT_TXT + " SHARES", xW0 + wWm / 2, YB + 250, 205, t_wm + 0.5, rgb=AMBER, track=0.06,
            max_w=wWm + 180))
    add(Txt("WALMART", xW0 + wWm / 2, YB + 500, 230, t_wm, rgb=AMBER, track=0.1, max_w=wWm + 180))
    add(Txt(F.CAP_WMT_TXT, xW0 + wWm / 2, YB - hWm - 170, 640, t_1t, rgb=INK, track=0.02))
    add(Txt("MARKET CAP", xW0 + wWm / 2, YB - hWm - 170 - 640 * 0.74 - 90, 220, t_1t + 0.15, rgb=AMBER, track=0.1))
    assert xW0 + wWm / 2 + tw(F.CAP_WMT_TXT, 640, 0.02) / 2 < xM0 - 60
    cue("impact", t_1t + 0.02, 0.45)
    foot_b = YB + 760
    add(Txt("SAME SCALE  ·  AREA = MARKET CAP  ·  CLOSE, " + F.DATE_TXT, XR, foot_b, 165, t_wm + 0.4, rgb=MUTE, track=0.06,
            max_w=CW))
    BB = foot_b + 80
    add(Glow(xM0 + wM / 2, YB - hM / 2, 2600, a=0.12, rgb=(20, 90, 130), t_in=t_508))
    add(Glow(xW0 + wWm / 2, YB - 600, 1800, a=0.10, rgb=(130, 80, 20), t_in=t_wm))
    # camera: whip right to VALUE ≠ SALES (centred in the safe box); hold while the formula types on; tilt down to the
    # whole panel as the axes draw; settle on the chart (formula to footnote) as Microsoft's block rises
    zV = min(0.9, cam.fit(CW + 300, 1000, 0.95))
    cam(t3 + 0.35, XR, vy - VS * 0.36, zV, 0.3, strength=0.3)
    cam(t_not + 0.25, XR, vy - VS * 0.36 + 40, zV * 1.03, 0.15, strength=0.3)
    # line 4: stay on the title while the formula types on; tilt down to the whole panel as the axes draw
    cam(t4 + 0.4, XR, (vy + fy) / 2 - 300, zV * 1.01, 0.05, strength=0.3, light=(XR, fy))
    cam(t_ax - 0.35, XR, (vy + fy) / 2 - 220, zV * 1.02, -0.05, strength=0.3, light=(XR, fy))
    zB4 = blk(t_ax + 0.35, XR, vy - VS * 0.74 - 220, YB + 200, k=1.0, rot=-0.1, light=(AXX + 600, YB - 900), zmax=0.9)
    blk(t_sh + 0.25, XR, vy - VS * 0.74 - 220, YB + 200, k=1.01, rot=-0.2, light=(AXX + 800, YB - 600))
    blk(L(5) + 0.12, XR, vy - VS * 0.74 - 220, YB + 200, k=1.015, rot=-0.15, light=(xM0, YB - 600))
    assert zB4 > 0.7, zB4
    ch_t, ch_b = fy - FS * 0.8 - 100, BB + 60
    zC = blk(t_508 + 0.25, XR, ch_t, ch_b, k=1.0, rot=0.1, light=(xM0 + 200, YB - hM * 0.6), zmax=0.95)
    blk(t_74 + 0.45, XR, ch_t, ch_b, k=1.01, rot=0.2, light=(xM0 + wM / 2, YB - hM * 0.5), zmax=0.95)
    blk(t_38 + 0.25, XR, ch_t, ch_b, k=1.02, rot=0.15, light=(xM0 + wM / 2, cap_y - 300))
    blk(t_wm + 0.2, XR, ch_t, ch_b, k=1.01, rot=0.0, light=(XR - 300, YB - 900))
    blk(E(7) + 0.05, XR, ch_t, ch_b, k=1.03, rot=-0.15, light=(XR - 200, YB - 1000))

    # ============================================================ C  PROFIT (right, row 1): lines 8-10
    t8 = L(8)
    CT = BB + 1700
    t_cout = E(8) + 0.05                                           # the top stack leaves as the camera goes to the grids
    CS = 760
    add(Txt("INVESTORS BUY:", XR, CT + 230 * 0.74, 230, t8 - 0.1, rgb=MUTE, track=0.12, font="mono", t_out=t_cout))
    sy1 = CT + 230 + 200 + CS * 0.74
    add(Txt("SALES", XR, sy1, CS, t8 - 0.05, rgb=INK, track=0.03, t_out=t_cout))
    t_arent = W(8, "aren't") - 0.05
    add(PenMark("strike", XR, sy1 - CS * 0.36, tw("SALES", CS, 0.03) * 1.18, 60, t_in=t_arent, dur=0.25, width=46, seed=4,
                rgb=LRED, t_out=t_cout))
    sy2 = sy1 + CS * 1.0
    sy3 = sy2 + CS * 0.95
    t_fut = W(8, "future") - 0.05
    t_prof = W(8, "profits") - 0.05
    add(Txt("FUTURE", XR, sy2, CS, t_fut, rgb=INK, track=0.03, t_out=t_cout))
    add(Txt("PROFITS", XR, sy3, CS, t_prof, rgb=(255, 255, 255), track=0.03, t_out=t_cout))
    add(Flash(XR, sy3 - CS * 0.36, 1700, t_prof, a=0.32, rgb=(150, 200, 220), dur=0.8))
    CTB = sy3 + 120
    # the cent grids
    t9 = L(9)
    gcap = CTB + 700
    add(Txt("EACH $1 OF SALES = 100 LEDS, 1¢ EACH", XR, gcap, 190, t9 - 0.3, rgb=MUTE, track=0.06, font="mono", max_w=CW))
    Q = 150
    gy = gcap + 330 + 230 + 5.55 * Q
    gl, gr_ = XR - 900, XR + 900
    add(Txt("WALMART", gl, gy - 5.55 * Q - 110, 230, t9 - 0.3, rgb=AMBER, track=0.12))
    add(Txt("MICROSOFT", gr_, gy - 5.55 * Q - 110, 230, t9 - 0.3, rgb=CYAN, track=0.12))
    t_40 = W(9, "forty") - 0.05
    t_3 = W(10, "three") - 0.05
    add(CentGrid(gr_, gy, Q, F.CENTS_MSFT, t_40 - 0.1, CYAN, dur=0.55, t_in=t9 - 0.3))
    add(CentGrid(gl, gy, Q, F.CENTS_WMT, t_3 - 0.1, AMBER, dur=0.3, t_in=t9 - 0.3))
    my = gy + 5.55 * Q + 200 + 640 * 0.74
    add(Txt(F.MARGIN_MSFT_TXT, gr_, my, 640, t_40 + 0.05, rgb=CYAN, track=0.02))
    add(Txt(F.MARGIN_WMT_TXT, gl, my, 640, t_3 + 0.05, rgb=AMBER, track=0.02))
    add(Txt("KEPT AS PROFIT", gr_, my + 280, 225, t_40 + 0.25, rgb=INK, track=0.08))
    add(Txt("KEPT AS PROFIT", gl, my + 280, 225, t_3 + 0.25, rgb=INK, track=0.08))
    cue("impact", t_40 + 0.05, 0.4)
    cue("impact", t_3 + 0.05, 0.35)
    cfoot = my + 560
    add(Txt("NET INCOME ÷ SALES  ·  LAST FISCAL YEAR", XR, cfoot, 165, t_3 + 0.4, rgb=MUTE, track=0.06, font="mono",
            max_w=CW))
    CB = cfoot + 80
    add(Glow(gr_, gy, 1500, a=0.12, rgb=(20, 90, 130), t_in=t_40))
    add(Glow(gl, gy, 1300, a=0.08, rgb=(130, 80, 20), t_in=t_3))
    add(Glow(XR, (CT + CTB) / 2, 2200, a=0.10, rgb=(60, 90, 110), t_in=t8, t_out=t_cout))
    # camera: down to the INVESTORS BUY stack (centred, closer); then down again to the grids
    zS = min(1.12, cam.fit(tw("PROFITS", CS, 0.03) + 900, CTB - CT + 300, 0.95))
    cam(t8 + 0.4, XR, (CT + CTB) / 2, zS, -0.3, strength=0.35, at=SAFE_H / 2, ax=SAFE_W / 2)
    cam(t_arent + 0.3, XR, (CT + CTB) / 2 + 20, zS * 1.012, -0.15, strength=0.35, at=SAFE_H / 2, ax=SAFE_W / 2,
        light=(XR, sy1))
    cam(t_prof + 0.2, XR, (CT + CTB) / 2 + 30, zS * 1.02, 0.0, strength=0.35, at=SAFE_H / 2, ax=SAFE_W / 2,
        light=(XR, sy3 - 300))
    cam(E(8) + 0.05, XR, (CT + CTB) / 2 + 35, zS * 1.025, 0.05, strength=0.35, at=SAFE_H / 2, ax=SAFE_W / 2,
        light=(XR, sy3 - 300))                                      # hold until the stack starts to fade
    assert cam.safe(XR, (CT + CTB) / 2 + 35, zS * 1.025, at=SAFE_H / 2, ax=SAFE_W / 2)[1] < CT - 80
    blk(t9 + 0.3, XR, gcap - 300, CB + 60, k=1.0, rot=0.2, light=(gr_, gy), zmax=0.95)
    blk(t_40 + 0.35, XR, gcap - 300, CB + 60, k=1.02, rot=0.3, light=(gr_, gy + 300))
    blk(t_3 + 0.2, XR, gcap - 300, CB + 60, k=1.04, rot=0.15, light=(gl, gy + 300))
    blk(E(10) + 0.05, XR, gcap - 300, CB + 60, k=1.05, rot=0.05, light=(XR, gy + 400))

    # ============================================================ D  PRICE PER $1 OF SALES (left, row 1): lines 11-12
    t11 = L(11)
    DT = CT
    DX0 = XL - CW / 2
    TS = min(400, fit(res, "PRICE PAID PER $1 OF SALES", CW, "cond", 0.03))
    dty = DT + TS * 0.74
    add(Txt("PRICE PAID PER $1 OF SALES", XL, dty, TS, t11 - 0.15, rgb=INK, track=0.03))
    add(Txt("MARKET CAP ÷ YEARLY SALES", XL, dty + 260, 180, t11, rgb=MUTE, track=0.08, font="mono", max_w=CW))
    BW, BH_, BG_ = 1250, 230, 36
    sl, sr = XL - 885, XL + 885
    stM = F.STACKS["Microsoft"]
    stW = F.STACKS["Walmart"]
    YD = dty + 260 + 300 + 640 + 200 + stM * (BH_ + BG_)           # stacks' base
    t_11 = W(11, "eleven") - 0.05
    step = 0.06
    stackM = add(BrickStack(sr, YD, BW, BH_, BG_, stM, t_11 - step * (math.ceil(stM) - 1) - 0.1, CYAN, step=step))
    t_140 = W(12, "one") - 0.05
    stackW = add(BrickStack(sl, YD, BW, BH_, BG_, stW, t_140 - 0.2, AMBER, step=0.1))
    add(kit._Rule(DX0, YD + 20, DX0 + CW, YD + 20, t11, MUTE, width=12))
    add(Txt("≈ " + F.PS_MSFT_TXT, sr, stackM.top() - 170, 640, stackM.t_done() - 0.05, rgb=CYAN, track=0.02))
    add(Txt("≈ " + F.PS_WMT_TXT, sl, stackW.top() - 170, 640, stackW.t_done() - 0.05, rgb=AMBER, track=0.02))
    assert abs(stackM.t_done() - 0.05 - t_11) < 0.2, (stackM.t_done(), t_11)
    cue("impact", stackM.t_done(), 0.45)
    cue("impact", stackW.t_done(), 0.35)
    add(Txt("MICROSOFT", sr, YD + 300, 230, t11, rgb=CYAN, track=0.1))
    add(Txt("WALMART", sl, YD + 300, 230, t11, rgb=AMBER, track=0.1))
    add(Txt("1 BRICK = $1", sl, YD - (BH_ + BG_) * 7, 200, t_11 + 0.3, rgb=MUTE, track=0.06, font="mono"))
    assert YD - (BH_ + BG_) * 7 < stackW.top() - 170 - 640 * 0.8 - 300
    dfoot1 = YD + 560
    add(Txt("CLOSING PRICES, " + F.DATE_TXT, XL, dfoot1, 170, t_140 + 0.3, rgb=MUTE, track=0.06, font="mono", max_w=CW))
    add(Txt("CHANGES WITH THE SHARE PRICE", XL, dfoot1 + 230, 170, t_140 + 0.4, rgb=MUTE, track=0.06, font="mono",
            max_w=CW))
    DB = dfoot1 + 300
    add(Glow(sr, YD - 1600, 2200, a=0.12, rgb=(20, 90, 130), t_in=t11))
    add(Glow(sl, YD - 400, 1300, a=0.09, rgb=(130, 80, 20), t_in=t_140))
    # camera: whip left; the whole block, light climbing with the stack; then Walmart's
    zD = blk(t11 + 0.35, XL, DT - 150, DB + 60, k=1.0, rot=-0.25, light=(XL, DT + 400), zmax=0.95)
    blk(t_11 - 0.3, XL, DT - 150, DB + 60, k=1.01, rot=-0.1, light=(sr, YD - 1500))
    blk(t_11 + 0.4, XL, DT - 150, DB + 60, k=1.03, rot=0.05, light=(sr, stackM.top()))
    blk(t_140 + 0.3, XL, DT - 150, DB + 60, k=1.045, rot=0.2, light=(sl, YD - 600))
    blk(E(12) + 0.05, XL, DT - 150, DB + 60, k=1.05, rot=0.25, light=(XL, YD - 900))

    # ============================================================ the close: crane up to the opening frame (line 13)
    t13 = L(13)
    t_home = min(dur - 0.35, W(13, "worth") + 0.15)
    mid_y = (hook_cy + (DT + DB) / 2) / 2
    zmid = min(z0, zD) * 0.62
    cam(t13 + 0.75, XL, mid_y, zmid, 0.3, radius=0.9 * FH / zmid, strength=0.12, light=(XL, mid_y), at=SAFE_H / 2, ax=0.47)
    cam(t_home, **hook_key)
    cam(dur, **hook_key)
    assert t_home - (t13 + 0.75) > 0.7, (t13, t_home)
    cue("riser", t_home - 0.9, 0.25, dur=0.85)

    # ============================================================ veils: old clusters sink back while the camera is away
    add(Veil(film, AX0 - 300, TB + 40, AX1 + 300, AB + 300, L(11) - 0.3, t13 - 0.2, strength=1.0))      # A, above D
    add(Veil(film, BX0 - 300, TB + 40, BX1 + 300, BB + 300, L(8) - 0.25, None, strength=1.0))           # B, above C
    add(Veil(film, BX0 - 300, CT - 300, BX1 + 300, CB + 300, L(11) + 0.4, None, strength=1.0))          # C, off right
    add(Veil(film, DX0 - 300, DT - 300, DX0 + CW + 300, DB + 300, t13 + 0.35, None, strength=1.0, dur=0.6))  # D sinks
    return film
