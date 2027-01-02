"""189: WHY ARE TICKET FEES SO HIGH? A GAO STUDY FOUND 27%.  Vertical Short (1080x1920) on this film's own world,
THE FLY-POSTED WALL IN LATE SUN: the sooty brick wall of an alley beside a music venue, seen straight on in low
late-afternoon sun, thick with old wheat-pasted gig posters faded to pastel and torn back to the brick (no letters,
no bands, no logos: make_board.py). The story is pasted on as fresh posters: cream newsprint screen-printed in black
wood type (the ink has tiny voids, the paste leaves wrinkles), the fees in fluorescent pink; narrow snipes carry labels
and sources; a fluorescent-pink paint marker circles, brackets and points. A black cast-iron downpipe runs up the wall
between the two columns. Each sheet is brushed on from the top (or from the left for a snipe), lands wet and darker,
and dries. No ticket company, venue or band is named or drawn.

  TRUE SCALE  every ticket on the wall is 100% of its price, and the pink fee stub pasted on its end is the fee's share
              of it, all on one scale: 27%, 31%, 40% (and past it: "in excess of 40 percent"). The EXAMPLE ticket is
              $100 long and its stub $27 (27% of its length); the bracket over both is $127.
  Layout (x right, y down, world px): two columns of fresh posters, right x 700..3800 (XR = 2250), left x -3800..-700
  (XL = -2250), the downpipe at x = 0.
      right column:  A the hook (lines 1, 2; top), B the chart (lines 3, 4), C the late fees (line 5; bottom)
      left column:   D who gets the fees (line 6; bottom), E the example (line 7), F the rule and the lesson (8-10; top)
Camera: A (frame 0) -> down to B -> down to C -> across to D -> up to E -> up to F -> across home to A (line 11); the
last 0.5 s holds A's frame-0 key (handheld wobble cancelled), so the last frame is the first.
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
from engine import SAMPLING, Film, Item, ease_in_out, ease_out_cubic, paint, ramp  # noqa: E402

# ------------------------------------------------------------------ the look
BG = (20, 16, 14)
CREAM = (241, 233, 211)            # fresh newsprint
WHITE = (246, 244, 236)            # snipe stock
INK = (24, 22, 24)                 # screen-print black
PINK = (255, 52, 140)              # fluorescent pink: the fees
PINK_PAPER = (255, 86, 158)        # fluorescent pink stock (a touch lighter than the ink)
PINK_DEEP = (214, 20, 104)         # pink as type on cream where it must read small
DIM = (10, 8, 12)
XL, XR = BOARD.XL, BOARD.XR
CW = 3100.0                        # a column's width
x0R, x1R = XR - CW / 2, XR + CW / 2
x0L, x1L = XL - CW / 2, XL + CW / 2

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.085, 0.632
LEFT_F, RIGHT_F = 0.068, 0.865

# ------------------------------------------------------------------ font metrics and drawing helpers
_TF = {}


def tf(font):
    if font not in _TF:
        _TF[font] = skia.Typeface.MakeFromFile(str(HERE / "fonts" / f"{font}.ttf"))
    return _TF[font]


def mw(text, size, font, track=0.0):
    f = skia.Font(tf(font), size)
    return sum(f.getWidths(f.textToGlyphs(text))) + track * size * max(0, len(text) - 1)


CAP = {}


def cap(font):
    if font not in CAP:
        f = skia.Font(tf(font), 1000)
        CAP[font] = abs(f.getMetrics().fCapHeight) / 1000 or 0.7
    return CAP[font]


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


def fit(text, width, font, track=0.0, cap_=None):
    s = width / max(1e-6, mw(text, 1000, font, track)) * 1000
    return min(s, cap_) if cap_ else s


def load_img(res, key, path, side):
    if key not in res.imgs:
        im = Image.open(path).convert("RGBA")
        if max(im.size) > side:
            im.thumbnail((side, side), Image.LANCZOS)
        arr = np.ascontiguousarray(np.asarray(im))
        res.imgs[key] = skia.Image.fromarray(arr, colorType=skia.ColorType.kRGBA_8888_ColorType,
                                             alphaType=skia.AlphaType.kUnpremul_AlphaType).withDefaultMipmaps()
    return res.imgs[key]


def tex(res, name, full, path=None):
    side = int(min(full, max(64, full * res.scale / 0.28)))
    return load_img(res, f"{name}_{side}", path or (res.prep / f"{name}.png"), side)


def tile_rect(c, img, rect, tw_, p=None, ox=0.0, oy=0.0, pad=0.5, th_=None):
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


def mix(a, b, k):
    return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))


def jit(seed, k):
    v = math.sin(seed * 12.9898 + k * 78.233) * 43758.5453
    return 2 * (v - math.floor(v)) - 1


def pad_px(res):
    return 2.5 / max(1e-6, res.screen_scale)


def soft_shadow(c, res, r, a, dx=18.0, dy=34.0, grow=0.05):
    p = skia.Paint(AntiAlias=True)
    p.setAlphaf(max(0.0, min(1.0, a)))
    p.setColorFilter(skia.ColorFilters.Blend(col((0, 0, 0)), skia.BlendMode.kSrcIn))
    g = max(r.width(), r.height()) * grow + 30
    c.drawImageRect(tex(res, "rshadow", 256), r.makeOffset(dx, dy).makeOutset(g * 0.6, g), SAMPLING, p)


def modulate(c, res, name, full, rect, tw_, ox=0.0, oy=0.0):
    """Multiply what is already in the current layer by a texture (alpha kept). The tiles go into a layer of their
    own first (overlaps would multiply twice and show the seams)."""
    m = skia.Paint()
    m.setBlendMode(skia.BlendMode.kModulate)
    c.save()
    c.clipRect(rect)
    c.saveLayer(rect, m)
    tile_rect(c, tex(res, name, full), rect, tw_, None, ox=ox, oy=oy, pad=pad_px(res))
    c.restore()
    c.restore()


def has_digit(s):
    return any(ch.isdigit() for ch in s)


# ------------------------------------------------------------------ items
class It(Item):
    """Item with AWAY windows: away = [(t_leave, t_back), ...]: hidden from t_leave (a 0.3 s fade) until t_back (a
    0.35 s fade back in; None = for good)."""
    away = None

    def _wins(self):
        if not self.away:
            return []
        return [self.away] if isinstance(self.away, tuple) else list(self.away)

    def fade(self, t):
        k = 1.0 if self.t_out is None else 1 - ramp(t, self.t_out, 0.3)
        for t0, t1 in self._wins():
            if t >= t0 and (t1 is None or t < t1):
                k *= 1 - ramp(t, t0, 0.3)
            elif t1 is not None and t1 <= t < t1 + 0.35:
                k *= ramp(t, t1, 0.35)
        return k

    def visible(self, t):
        for t0, t1 in self._wins():
            if t0 + 0.32 <= t < (t1 if t1 is not None else 1e9):
                return False
        return t >= self.t_in - 0.01 and (self.t_out is None or t < self.t_out + 0.35)


class Wall(Item):
    z = -100

    def __init__(self):
        super().__init__(-5.0, None, None, False)

    def draw(self, c, res, t):
        draw_wall(c, res, res.view)


def draw_wall(c, res, v, name="wall"):
    c.drawRect(v, paint(BG, 1.0))
    c.save()
    c.clipRect(v)
    img = tex(res, name, BOARD.WALL_TEX_W * 1.0)
    tile_rect(c, img, v, BOARD.WALL_TILE_W, None, ox=-BOARD.WALL_TILE_W / 2, oy=0.0, pad=pad_px(res),
              th_=BOARD.WALL_TILE_H)
    c.restore()


class Pipe(Item):
    """A black cast-iron downpipe between the columns, lit from the left by the low sun, with a clip every 1800 px."""
    z = -50

    def __init__(self, x=0.0, w=190.0):
        super().__init__(-5.0, None, None, False)
        self.x, self.w = x, w

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 600, -1e6, self.x + 600, 1e6)

    def draw(self, c, res, t):
        v = res.view
        x, w = self.x, self.w
        y0, y1 = v.top() - 100, v.bottom() + 100
        c.drawRect(skia.Rect.MakeLTRB(x - w / 2 + 50, y0, x + w / 2 + 110, y1), paint((0, 0, 0), 0.45, blur=40))
        c.drawRect(skia.Rect.MakeLTRB(x - w / 2, y0, x + w / 2, y1),
                   lin(x - w / 2, 0, x + w / 2, 0, [(70, 66, 62), (150, 140, 126), (46, 44, 44), (18, 18, 20)],
                       [0.0, 0.22, 0.55, 1.0]))
        k0, k1 = int(math.floor(y0 / 1800)) - 1, int(math.ceil(y1 / 1800)) + 1
        for k in range(k0, k1 + 1):
            yb = k * 1800.0 + 300
            r = skia.Rect.MakeLTRB(x - w / 2 - 38, yb - 60, x + w / 2 + 38, yb + 60)
            c.drawRect(r.makeOffset(30, 26), paint((0, 0, 0), 0.4, blur=14))
            c.drawRect(r, lin(r.left(), 0, r.right(), 0, [(90, 84, 78), (40, 38, 38), (16, 16, 18)]))
            for bx in (x - w / 2 - 20, x + w / 2 + 20):
                c.drawCircle(bx, yb, 16, paint((120, 112, 100), 1.0))
            # the socket joint of the pipe, every other clip
            if k % 2 == 0:
                j = skia.Rect.MakeLTRB(x - w / 2 - 14, yb + 280, x + w / 2 + 14, yb + 400)
                c.drawRect(j, lin(j.left(), 0, j.right(), 0, [(84, 80, 74), (150, 140, 126), (40, 38, 38),
                                                             (16, 16, 18)], [0.0, 0.22, 0.55, 1.0]))


class Paper(It):
    """A fresh sheet pasted on the wall: a poster, a snipe or a ticket. rows = [dict(text, x, y, size, font, rgb,
    align, track, t, q, t_off)] with x, y (y = baseline) relative to the sheet's centre. It is brushed on at t_in
    ('down' from the top edge, 'right' from the left edge, or 'none'), lands wet and darker and dries; the ink is
    printed with tiny voids, the paste leaves wrinkles. figure rows (with digits) are printed only once the sheet is
    fully on (the land rule: no part of a number is ever shown)."""
    z = 40

    def __init__(self, x, y, w, h, rows=(), t_in=-5.0, rot=0.0, fill=CREAM, wipe="down", dur=0.3, t_out=None,
                 away=None, z=None, shape="rect", notch=None, perf=None, shadow=0.22, sound="paste", edge=None):
        super().__init__(t_in, t_out, z, True)
        self.x, self.y, self.w, self.h, self.rows, self.rot = x, y, w, h, list(rows), rot
        self.fill, self.wipe, self.dur, self.away = fill, wipe, dur, away
        self.shape, self.notch, self.perf, self.shadow, self.sound, self.edge = shape, notch, perf, shadow, sound, edge

    def bounds(self, res):
        m = max(self.w, self.h) * 0.06 + 200
        return skia.Rect.MakeXYWH(self.x - self.w / 2 - m, self.y - self.h / 2 - m, self.w + 2 * m, self.h + 2 * m)

    def cues(self):
        if self.t_in <= 0.2 or not self.sound:
            return []
        return [("pop", self.t_in + 0.02, 0.12, {})]

    def rect(self):
        return skia.Rect.MakeLTRB(-self.w / 2, -self.h / 2, self.w / 2, self.h / 2)

    def outline(self):
        r = self.rect()
        pth = skia.Path()
        if self.shape == "ticket":
            # a ticket: notches cut top and bottom at the perforation
            nr = self.h * 0.09
            nx = self.notch if self.notch is not None else r.right() - self.h * 0.55
            pth.moveTo(r.left(), r.top())
            pth.lineTo(nx - nr, r.top())
            pth.arcTo(skia.Rect.MakeLTRB(nx - nr, r.top() - nr, nx + nr, r.top() + nr), 180, -180, False)
            pth.lineTo(r.right(), r.top())
            pth.lineTo(r.right(), r.bottom())
            pth.lineTo(nx + nr, r.bottom())
            pth.arcTo(skia.Rect.MakeLTRB(nx - nr, r.bottom() - nr, nx + nr, r.bottom() + nr), 0, -180, False)
            pth.lineTo(r.left(), r.bottom())
            pth.close()
        else:
            pth.addRect(r)
        return pth

    def reveal(self, t):
        if self.t_in <= -1.0 or self.wipe == "none":
            return 1.0 if t >= self.t_in else 0.0
        return ease_in_out(ramp(t, self.t_in, self.dur))

    def draw(self, c, res, t):
        a = self.fade(t)
        u = self.reveal(t)
        if a <= 0.01 or u <= 0.0:
            return
        wet = 0.0 if self.t_in <= -1.0 else 1 - ramp(t, self.t_in + self.dur * 0.6, 1.3)
        r = self.rect()
        c.save()
        c.translate(self.x, self.y)
        c.rotate(self.rot)
        if u < 1.0:
            if self.wipe == "right":
                clip = skia.Rect.MakeLTRB(r.left() - 50, r.top() - 50, r.left() + r.width() * u, r.bottom() + 50)
            else:
                clip = skia.Rect.MakeLTRB(r.left() - 50, r.top() - 50, r.right() + 50, r.top() + r.height() * u)
            c.clipRect(clip)
        if self.shadow:
            soft_shadow(c, res, r, self.shadow * a, dx=16.0, dy=22.0, grow=0.012)
        pth = self.outline()
        lay = skia.Paint()
        lay.setAlphaf(a)
        c.saveLayer(r.makeOutset(6, 6), lay)
        c.drawPath(pth, paint(self.fill, 1.0))
        modulate(c, res, "paper", 512, r, 900.0, ox=self.x * 0.37, oy=self.y * 0.29)
        modulate(c, res, "wrinkle", 1024, r, 2600.0, ox=self.x * 0.53 + 400, oy=self.y * 0.41)
        self.draw_print(c, res, t, u)
        # the ink: its own layer, with the voids punched out
        c.saveLayer(r, None)
        self.draw_rows(c, res, t, u)
        dp = skia.Paint()
        dp.setBlendMode(skia.BlendMode.kDstOut)
        c.save()
        c.clipRect(r)
        tile_rect(c, tex(res, "voids", 512), r, 700.0, dp, ox=self.x * 0.7, oy=self.y * 0.6, pad=pad_px(res))
        c.restore()
        c.restore()
        # keep the ink inside the sheet's outline (tickets' notches)
        if self.shape != "rect":
            mk = skia.Paint()
            mk.setBlendMode(skia.BlendMode.kDstIn)
            c.drawPath(pth, mk)
        if wet > 0.01:
            c.drawPath(pth, paint((40, 30, 20), 0.2 * wet))
            gl = lin(r.left(), r.top(), r.right(), r.bottom(), [(255, 250, 240, 0), (255, 250, 240, int(60 * wet)),
                                                                 (255, 250, 240, 0)], [0.25, 0.5, 0.75])
            c.drawPath(pth, gl)
        if self.edge:
            c.drawPath(pth, paint(self.edge, 0.5, stroke=6))
        c.restore()
        if u < 1.0:                            # the paste brush's wet edge
            if self.wipe == "right":
                ex = r.left() + r.width() * u
                c.drawRect(skia.Rect.MakeLTRB(ex - 26, r.top(), ex, r.bottom()), paint((255, 250, 235), 0.35 * a))
            else:
                ey = r.top() + r.height() * u
                c.drawRect(skia.Rect.MakeLTRB(r.left(), ey - 26, r.right(), ey), paint((255, 250, 235), 0.35 * a))
        c.restore()

    def draw_print(self, c, res, t, u):
        """Printed shapes under the type (subclasses)."""
        if self.perf is not None:               # a ticket's perforation: a dotted line at the notch
            r = self.rect()
            nx = self.notch if self.notch is not None else r.right() - self.h * 0.55
            n = int(self.h / 60)
            for i in range(1, n):
                yy = r.top() + self.h * i / n
                c.drawCircle(nx, yy, 11, paint(self.perf, 0.55))

    def draw_rows(self, c, res, t, u):
        for row in self.rows:
            tl = row.get("t")
            toff = row.get("t_off")
            if toff is not None and t >= toff + 0.25:
                continue
            k = 1.0 if toff is None else 1 - ramp(t, toff, 0.25)
            text = row["text"]
            if tl is not None and t < tl:
                if row.get("q") is None:
                    continue
                text = row["q"]
            elif has_digit(text) and u < 1.0:
                continue
            ka = k * row.get("alpha", 1.0)
            if tl is not None and t >= tl and row.get("q") is None and row.get("pop", True):
                ka *= ease_out_cubic(ramp(t, tl, 0.08))
            if ka <= 0.01:
                continue
            dtext(c, res, text, row["x"], row["y"], row["size"], row.get("font", "poster"),
                  paint(row.get("rgb", INK), ka), row.get("track", 0.0), row.get("align", "center"))

    def texts(self):
        """(text, x, y, size, font) in world px, for the rule-5 check and the layout asserts."""
        out = []
        for row in self.rows:
            out.append((row["text"], self.x + row["x"], self.y + row["y"], row["size"], row.get("font", "poster"),
                        row.get("t"), row.get("t_off")))
        return out


class Venue(Paper):
    """The VENUE poster: a plain black arena outline printed over the word (no real building)."""

    def draw_print(self, c, res, t, u):
        r = self.rect()
        cx, base = 0.0, r.bottom() - self.h * 0.27
        ww = self.w * 0.62
        pth = skia.Path()
        pth.moveTo(cx - ww / 2, base)
        pth.lineTo(cx - ww / 2, base - self.h * 0.12)
        pth.quadTo(cx, base - self.h * 0.30, cx + ww / 2, base - self.h * 0.12)
        pth.lineTo(cx + ww / 2, base)
        pth.close()
        c.drawPath(pth, paint(INK, 0.92))
        for i in range(5):
            xx = cx - ww / 2 + ww * (i + 0.5) / 5
            c.drawRect(skia.Rect.MakeXYWH(xx - 34, base - self.h * 0.085, 68, self.h * 0.085 - 18),
                       paint(self.fill, 1.0))


class Seller(Paper):
    """The TICKET SELLER poster: a plain printed ticket outline (no brand)."""

    def draw_print(self, c, res, t, u):
        r = self.rect()
        tw, th = self.w * 0.56, self.h * 0.17
        cx, cy = 0.0, r.bottom() - self.h * 0.22 - th / 2
        rr = skia.Rect.MakeLTRB(cx - tw / 2, cy - th / 2, cx + tw / 2, cy + th / 2)
        c.drawRect(rr, paint(INK, 0.92))
        nr = th * 0.16
        for yy in (rr.top(), rr.bottom()):
            c.drawCircle(cx + tw * 0.22, yy, nr, paint(self.fill, 1.0))
        for i in range(1, 6):
            c.drawCircle(cx + tw * 0.22, rr.top() + th * i / 6, 10, paint(self.fill, 1.0))


class Mark(It):
    """A fluorescent-pink paint-marker stroke drawn on over dur: kind ellipse (cx, cy, rx, ry), bracket (x0, x1, y,
    tick), arrow (x0, y0, x1, y1), underline (x0, x1, y)."""
    z = 60

    def __init__(self, kind, args, t_in, dur=0.45, width=34.0, rgb=PINK, t_out=None, away=None, rot=0.0):
        super().__init__(t_in, t_out, None, True)
        self.kind, self.args, self.dur, self.width, self.rgb, self.away, self.rot = kind, args, dur, width, rgb, away, rot
        self.pts = self._points()
        xs, ys = [p[0] for p in self.pts], [p[1] for p in self.pts]
        self.box = skia.Rect.MakeLTRB(min(xs) - 300, min(ys) - 300, max(xs) + 300, max(ys) + 300)

    def _points(self):
        k, a = self.kind, self.args
        pts = []
        if k == "ellipse":
            cx, cy, rx, ry = a
            n = 90
            for i in range(n + 1):
                th = -2.2 + 2 * math.pi * 1.08 * i / n
                wob = 1 + 0.025 * math.sin(i * 0.37) + 0.02 * jit(7, i // 6)
                x, y = rx * wob * math.cos(th), ry * wob * math.sin(th)
                cr, sr = math.cos(math.radians(self.rot)), math.sin(math.radians(self.rot))
                pts.append((cx + x * cr - y * sr, cy + x * sr + y * cr - 0.06 * ry * i / n))
        elif k == "bracket":
            x0, x1, y, tick = a
            pts = [(x0, y + tick), (x0, y)] + [(x0 + (x1 - x0) * i / 40, y - 6 * math.sin(i * 0.5)) for i in range(41)] \
                + [(x1, y + tick)]
        elif k == "arrow":
            x0, y0, x1, y1 = a
            n = 40
            bend = 0.12 * math.hypot(x1 - x0, y1 - y0)
            nx, ny = -(y1 - y0), (x1 - x0)
            ln = math.hypot(nx, ny) or 1
            for i in range(n + 1):
                s = i / n
                b = 4 * s * (1 - s) * bend
                pts.append((x0 + (x1 - x0) * s + nx / ln * b, y0 + (y1 - y0) * s + ny / ln * b))
        elif k == "underline":
            x0, x1, y = a
            pts = [(x0 + (x1 - x0) * i / 30, y + 8 * math.sin(i * 0.4)) for i in range(31)]
        return pts

    def bounds(self, res):
        return self.box

    def cues(self):
        return [("marker", self.t_in, 0.1, {"dur": self.dur})] if self.t_in > 0.2 else []

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or t < self.t_in:
            return
        u = ease_in_out(ramp(t, self.t_in, self.dur))
        n = max(2, int(len(self.pts) * u))
        pth = skia.Path()
        pth.moveTo(*self.pts[0])
        for p in self.pts[1:n]:
            pth.lineTo(*p)
        if u >= 1.0 and self.kind == "arrow":
            x1, y1 = self.pts[-1]
            x0, y0 = self.pts[-6]
            ang = math.atan2(y1 - y0, x1 - x0)
            L = self.width * 5.0
            for s in (-1, 1):
                pth.moveTo(x1, y1)
                pth.lineTo(x1 - L * math.cos(ang + s * 0.5), y1 - L * math.sin(ang + s * 0.5))
        c.drawPath(pth, paint(self.rgb, 0.25 * a, stroke=self.width * 1.6, blur=self.width * 0.3))
        c.drawPath(pth, paint(self.rgb, 0.92 * a, stroke=self.width))


class Light(Item):
    """The low late-afternoon sun: warm pools over the clusters, the wall between them in cool shade (multiplied over
    everything), and the sun's warm wash from the left inside each pool."""
    z = 80

    def __init__(self, pools):
        super().__init__(-5.0, None, None, False)
        self.pools = pools                  # (x, y, rx, ry, k)

    def draw(self, c, res, t):
        v = res.view
        mp = skia.Paint()
        mp.setBlendMode(skia.BlendMode.kMultiply)
        c.saveLayer(v, mp)
        c.drawRect(v, paint((92, 96, 118), 1.0))
        for (x, y, rx, ry, k) in self.pools:
            if not skia.Rect.Intersects(v, skia.Rect.MakeLTRB(x - rx, y - ry, x + rx, y + ry)):
                continue
            m = skia.Matrix()
            m.setScaleTranslate(rx, ry, x, y)
            g = skia.GradientShader.MakeRadial(skia.Point(0, 0), 1.0,
                                               [col((255, 246, 228), int(255 * k)), col((255, 238, 212), int(236 * k)),
                                                col((236, 214, 190), int(120 * k)), col((200, 190, 190), 0)],
                                               [0.0, 0.5, 0.8, 1.0], skia.TileMode.kClamp, 0, m)
            p = skia.Paint(AntiAlias=True)
            p.setShader(g)
            c.drawRect(skia.Rect.MakeLTRB(x - rx, y - ry, x + rx, y + ry), p)
        c.restore()
        # the sun's warm wash (added), strongest at the left of each pool
        for (x, y, rx, ry, k) in self.pools:
            r = skia.Rect.MakeLTRB(x - rx, y - ry, x + rx, y + ry)
            if not skia.Rect.Intersects(v, r):
                continue
            p = lin(x - rx, y - ry, x + rx * 0.6, y + ry * 0.6, [(255, 170, 90, int(26 * k)), (255, 170, 90, 0)])
            p.setBlendMode(skia.BlendMode.kPlus)
            c.save()
            c.clipRRect(skia.RRect.MakeOval(r))
            c.drawRect(r, p)
            c.restore()


class Band(Item):
    """Bottom: from y down, the wall in deep shade (opaque: nothing behind the captions). Top: a faint shade."""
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
            y0, y1 = math.ceil(Hh * (self.y + self.soft / 2)), math.floor(Hh * (self.y - self.soft / 2))
            r = skia.Rect.MakeLTRB(0, 0, W, y0)
        else:
            y0, y1 = math.floor(Hh * (self.y - self.soft / 2)), math.ceil(Hh * (self.y + self.soft / 2))
            r = skia.Rect.MakeLTRB(0, y0, W, Hh)
        c.saveLayer(r, None)
        if not self.top:
            c.drawRect(r, paint(BG, 1.0))
            c.save()
            c.clipRect(r)
            c.setMatrix(m)
            draw_wall(c, res, res.view)
            c.restore()
            mp = paint((40, 40, 50), 1.0)
            mp.setBlendMode(skia.BlendMode.kMultiply)
            c.drawRect(r, mp)
            c.drawRect(r, lin(0, y0, 0, Hh, [(0, 0, 0, 30), (0, 0, 0, 80), (0, 0, 0, 130)], [0.0, 0.4, 1.0]))
        else:
            c.drawRect(r, lin(0, 0, 0, y0, [(8, 4, 0, 90), (8, 4, 0, 0)]))
        mk = lin(0, y0, 0, y1, [(0, 0, 0, 0), (0, 0, 0, 255)])
        mk.setBlendMode(skia.BlendMode.kDstIn)
        mk.setAntiAlias(False)
        c.drawRect(skia.Rect.MakeLTRB(0, min(y0, y1) - 2, W, max(y0, y1)), mk)
        c.restore()
        c.restore()


class Disclaimer(Item):
    """The fixed lines just under the scene, all film long, in light type on the shaded wall."""
    z = 97

    def __init__(self, lines, frac_y=0.684, size_frac=0.0152, gap=0.022):
        super().__init__(-5.0, None, None, False)
        self.lines, self.fy, self.fs, self.gap = lines, frac_y, size_frac, gap

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, Hh = size.width(), size.height()
        c.save()
        c.resetMatrix()
        fs = min([Hh * self.fs] + [fit(s, 0.76 * W, "snipe", 0.03) for s in self.lines])
        for i, s in enumerate(self.lines):
            x, y = 0.465 * W, Hh * (self.fy + i * self.gap)
            dtext(c, res, s, x, y, fs, "snipe", paint((0, 0, 0), 0.6, blur=fs * 0.2), 0.03, "center")
            dtext(c, res, s, x, y, fs, "snipe", paint((240, 236, 226), 0.96), 0.03, "center")
        c.restore()


# ------------------------------------------------------------------ the film
def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    BOARD.make()
    look = dict(board="charcoal.png", bg=BG, grade=(1.02, 1.0, 0.97), grain=0.016, glow=0.10, vignette=0.30,
                curve=0.10, dim=DIM)
    film = Film(dur, fps=30, look=look)
    kit.use_look("night")
    film.fade_in, film.fade_out = 0.0, 0.0                       # the last frame IS the first frame
    film.room_tone = []
    add = film.add
    film._frames = []

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.16, zmax=1.6, radius=None):
        zw, zh = (RIGHT_F - LEFT_F) * FW / (x1 - x0), (BOT_F - TOP_F) * FH / (y1 - y0)
        z = min(zmax, zw, zh) * k
        film._frames.append((round(t, 2), round(zw, 3), round(zh, 3)))
        cx = (x0 + x1) / 2 + (0.5 - (LEFT_F + RIGHT_F) / 2) * FW / z
        cy = (y0 + y1) / 2 + (0.5 - (TOP_F + BOT_F) / 2) * FH / z
        film.cam(t, cx, cy, z, rot)
        lx, ly = light or ((x0 + x1) / 2, (y0 + y1) / 2)
        film.focus(t, lx, ly, radius or 0.9 * FH / z, strength)
        return z

    def frame_top(t, x0, x1, y_top, rot=0.0, strength=0.16, k=1.0):
        """Width-limited zoom on x0..x1, the safe box's TOP edge at y_top."""
        z = (RIGHT_F - LEFT_F) * FW / (x1 - x0) * k
        cx = (x0 + x1) / 2 + (0.5 - (LEFT_F + RIGHT_F) / 2) * FW / z
        cy = y_top - TOP_F * FH / z + 0.5 * FH / z
        film.cam(t, cx, cy, z, rot)
        film.focus(t, (x0 + x1) / 2, y_top + (BOT_F - TOP_F) / 2 * FH / z, 0.9 * FH / z, strength)
        film._frames.append((round(t, 2), round(z, 3), "top"))
        return z

    def R(text, x, y, size, font="poster", rgb=INK, align="center", **kw):
        return dict(text=text, x=x, y=y, size=size, font=font, rgb=rgb, align=align, **kw)

    def capy(size, font="poster"):
        return cap(font) * size

    add(Wall())
    add(Pipe())

    # ------------------------------------------------------------ word times
    w1 = dict(fees=W(1, "fees"), tw=W(1, "twenty-seven"), price=W(1, "price,"), avg=W(1, "average."))
    w2 = dict(orig=W(2, "original"), tw=W(2, "twenty"), us=W(2, "US"), study=W(2, "study."))
    w3 = dict(resale=W(3, "resale"), fees=W(3, "fees"), th=W(3, "thirty-one"))
    w4 = dict(some=W(4, "Some"), resale=W(4, "resale"), topped=W(4, "topped"), forty=W(4, "forty"))
    w5 = dict(sites=W(5, "sites"), showed=W(5, "showed"), fees=W(5, "fees"), only=W(5, "only"), after=W(5, "after"),
              pay=W(5, "payment"), went=W(5, "went"))
    w6 = dict(who=W(6, "Who"), fees=W(6, "fees?"), venues=W(6, "Venues"), pick=W(6, "pick"), ticket=W(6, "ticket"),
              seller=W(6, "seller,"), two=W(6, "two"), share=W(6, "share"), them=W(6, "them."))
    w7 = dict(ex=W(7, "Example:"), tw=W(7, "twenty-seven"), hund=W(7, "hundred-dollar"), costs=W(7, "costs"),
              tw2=W(7, "twenty-seven", 1), dollars=W(7, "dollars."))
    w8 = dict(may=W(8, "May"), fed=W(8, "federal"), rule=W(8, "rule"), show=W(8, "show"), total=W(8, "total"),
              front=W(8, "front."))
    w9 = dict(total=W(9, "total"), stand=W(9, "stand"), most=W(9, "most."), rule=W(9, "rule"), ban=W(9, "ban"),
              fees=W(9, "fees."))
    w10 = dict(comp=W(10, "compare"), allin=W(10, "all-in"), check=W(10, "checkout."))
    w11 = dict(first=W(11, "first"), pay=W(11, "pay."))

    t_glide = w11["first"] - 0.05                                 # the glide home starts
    t_A = dur - 0.62                                             # ... and lands on frame 0
    t_reset = L(10) - 0.3                                        # A's line-1/2 sheets leave (the camera is away)

    # ------------------------------------------------------------ sheet helpers
    def snipe(text, cx, cy, size, t, fill=WHITE, rot=0.0, font="poster", track=0.03, wipe="right", dur=0.26, z=44,
              padx=300.0, pady=190.0, rgb=INK, t_out=None, away=None, shadow=0.28):
        w_, h_ = mw(text, size, font, track) + padx, capy(size, font) + pady
        return add(Paper(cx, cy, w_, h_, [R(text, 0, capy(size, font) / 2, size, font=font, track=track, rgb=rgb)],
                         t_in=t, wipe=wipe, dur=dur, fill=fill, rot=rot, z=z, t_out=t_out, away=away, shadow=shadow))

    def note(rows, x, y_top, size, t, align="right", rot=0.0, t_out=None, away=None, z=43, gap=95.0):
        """A small white label of source rows (first row bold); x = its right edge / centre / left edge."""
        w_ = max(mw(s, size, "snipe", 0.03) for s in rows) + 220
        h_ = len(rows) * capy(size, "snipe") + (len(rows) - 1) * gap + 190
        cx = x - w_ / 2 if align == "right" else x + w_ / 2 if align == "left" else x
        p = add(Paper(cx, y_top + h_ / 2, w_, h_,
                      [R(s, -w_ / 2 + 110, -h_ / 2 + 95 + capy(size, "snipe") * (i + 1) + gap * i, size,
                         font="snipeb" if i == 0 else "snipe", align="left", track=0.03) for i, s in enumerate(rows)],
                      t_in=t, wipe="down", dur=0.2, fill=WHITE, rot=rot, z=z, t_out=t_out, away=away, shadow=0.18))
        return p, y_top + h_

    # ============================================================ A  THE HOOK (frame 0; lines 1, 2) - right column
    yA0 = -15200.0
    q_s = min(570.0, *(fit(s, CW - 360, "poster", 0.01) for s in F.A_Q))
    gap_q = 95.0
    a1_h = 170 + 3 * capy(q_s) + 2 * gap_q + 170
    add(Paper(XR, yA0 + a1_h / 2, CW, a1_h, [
        R(F.A_Q[0], 0, -a1_h / 2 + 170 + capy(q_s), q_s, track=0.01),
        R(F.A_Q[1], 0, -a1_h / 2 + 170 + 2 * capy(q_s) + gap_q, q_s, rgb=PINK_DEEP, track=0.01),
        R(F.A_Q[2], 0, -a1_h / 2 + 170 + 3 * capy(q_s) + 2 * gap_q, q_s, track=0.01)], rot=-0.6))
    big_s = min(1020.0, fit(F.A_BIG, CW - 900, "wood"))
    un_s = min(290.0, fit(F.A_UNDER, CW - 600, "poster", 0.04))
    a2_w = CW - 160
    a2_top = yA0 + a1_h + 70
    y_big = 150 + capy(big_s, "wood")
    y_un = y_big + 125 + capy(un_s)
    sn_s = 250.0
    sn1_h = capy(sn_s) + 170
    g_s = 125.0
    sn2_h = capy(sn_s) + 75 + capy(g_s, "snipeb") + 180
    foot = 120 + sn1_h + 45 + sn2_h + 70
    a2_h = y_un + foot
    a2 = add(Paper(XR + 40, a2_top + a2_h / 2, a2_w, a2_h, [
        R(F.A_BIG_Q, 0, -a2_h / 2 + y_big, big_s, font="wood", rgb=PINK),
        R(F.A_UNDER, 0, -a2_h / 2 + y_un, un_s, track=0.04)], rot=0.5))
    # the 27% is a fresh sheet slapped over the ??% when it is spoken (a fast brush; the figure prints only once on)
    n27_w, n27_h = mw(F.A_BIG, big_s, "wood") + 260, capy(big_s, "wood") + 200
    t27 = w1["tw"] - 0.03
    add(Paper(a2.x - 10, a2.y - a2_h / 2 + y_big - capy(big_s, "wood") / 2, n27_w, n27_h,
              [R(F.A_BIG, 0, capy(big_s, "wood") / 2, big_s, font="wood", rgb=PINK)], t_in=t27, dur=0.12, rot=-0.8,
              t_out=t_reset, z=45, shadow=0.3))
    u_y = a2.y - a2_h / 2 + y_big + 95
    add(Mark("underline", (a2.x - n27_w / 2 + 140, a2.x + n27_w / 2 - 140, u_y), w1["price"] - 0.1, dur=0.35,
             width=34.0, t_out=t_reset))
    # line 2: two snipes across the poster's foot (the second with the GAO's full name)
    y_sn1 = a2.y - a2_h / 2 + y_un + 120 + sn1_h / 2
    snipe(F.A_WHO, a2.x - 330, y_sn1, sn_s, w2["orig"] - 0.05, rot=-1.4, padx=280, pady=170, t_out=t_reset, z=46)
    gao_row = F.A_SNIPE[0]
    sn2_w = max(mw(F.A_SRC[0], sn_s, "poster", 0.03), mw(gao_row, g_s, "snipeb", 0.04)) + 280
    assert sn2_w < a2_w - 100, sn2_w
    y_sn2 = y_sn1 + sn1_h / 2 + 45 + sn2_h / 2
    add(Paper(a2.x + 200, y_sn2, sn2_w, sn2_h, [
        R(F.A_SRC[0], 0, -sn2_h / 2 + 90 + capy(sn_s), sn_s, track=0.03),
        R(gao_row, 0, -sn2_h / 2 + 90 + capy(sn_s) + 75 + capy(g_s, "snipeb"), g_s, font="snipeb", track=0.04)],
        t_in=w2["tw"] - 0.05, wipe="right", dur=0.28, fill=PINK_PAPER, rot=1.0, z=47, t_out=t_reset, shadow=0.28))
    bA0 = (x0R - 60, yA0 - 90, x1R + 60, a2_top + y_un + 170)
    bA2 = (x0R - 60, yA0 - 90, x1R + 60, a2_top + a2_h + 70)

    # ============================================================ B  THE CHART, TO SCALE (lines 3, 4)
    yB0 = a2_top + a2_h + 1500
    bt_s = min(470.0, fit(F.B_HEAD[0], CW - 300, "poster", 0.01))
    bs_txt = F.B_HEAD[1] + F.DOT + "DATA 2017\u201318"
    bs_s = min(250.0, fit(bs_txt, CW - 500, "poster", 0.03))
    b1_h = 150 + capy(bt_s) + 100 + capy(bs_s) + 150
    t_B = L(3) - 0.35
    add(Paper(XR, yB0 + b1_h / 2, CW, b1_h, [
        R(F.B_HEAD[0], 0, -b1_h / 2 + 150 + capy(bt_s), bt_s, track=0.01),
        R(bs_txt, 0, -b1_h / 2 + 150 + capy(bt_s) + 100 + capy(bs_s), bs_s, rgb=PINK_DEEP, track=0.03)],
        t_in=t_B, rot=0.4))
    LB = 1950.0                                                  # a ticket = 100% of its price
    TH = 380.0
    bl_s = 240.0
    rows_y = []
    yy = yB0 + b1_h + 190
    for i in range(3):
        yl = yy + capy(bl_s)
        yt = yl + 85
        rows_y.append((yl, yt))
        yy = yt + TH + 140
    bx0 = x0R + 40
    t_rows = [L(3) - 0.15, L(3) + 0.05, L(4) - 0.05]
    t_stub = [L(3) - 0.15, w3["th"] - 0.05, w4["forty"] - 0.05]
    tick_s = 150.0
    labels = [r[0] for r in F.B_ROWS[:2]] + ["WHITE-LABEL RESALE SITES"]
    for i, (_, pct_v, val) in enumerate(F.B_ROWS):
        yl, yt = rows_y[i]
        lw = mw(labels[i], bl_s, "poster", 0.03)
        add(Paper(bx0 + lw / 2 + 90, yl - capy(bl_s) / 2, lw + 180, capy(bl_s) + 110,
                  [R(labels[i], 0, capy(bl_s) / 2, bl_s, track=0.03)], t_in=t_rows[i] - 0.05, wipe="right", dur=0.22,
                  fill=WHITE, rot=0.3 * (-1) ** i, shadow=0.15, z=41))
        add(Paper(bx0 + LB / 2, yt + TH / 2, LB, TH, [
            R("TICKET PRICE" + F.DOT + "100%", -LB / 2 + 110, capy(tick_s, "snipeb") / 2, tick_s,
              font="snipeb", align="left", track=0.06, rgb=(96, 86, 76))],
            t_in=t_rows[i], dur=0.2, wipe="right", shape="ticket", notch=LB / 2 - TH * 0.55, perf=(96, 86, 76),
            fill=CREAM, shadow=0.25, z=40))
        sl = F.stub(pct_v, LB)
        stub_txt = val if i < 2 else "40%+"
        vs = min(240.0, fit(stub_txt, sl - 90, "wood"))
        add(Paper(bx0 + LB + sl / 2 + 4, yt + TH / 2, sl, TH, [
            R(stub_txt, 0, capy(vs, "wood") / 2, vs, font="wood", rgb=INK)],
            t_in=t_stub[i], dur=0.3, wipe="right", fill=PINK_PAPER, shadow=0.25, z=42))
    assert mw(labels[2], bl_s, "poster", 0.03) + 180 < CW
    # past 40%: "in excess of 40 percent": a marker arrow beyond the last stub, GAO's words under it
    sl3 = F.stub(F.WHITE_LABEL_OVER_PCT, LB)
    yt3 = rows_y[2][1]
    t_arr = w4["forty"] + 0.2
    add(Mark("arrow", (bx0 + LB + sl3 + 50, yt3 + TH / 2, bx0 + LB + sl3 + 280, yt3 + TH / 2), t_arr, dur=0.25,
             width=30.0))
    assert bx0 + LB + sl3 + 280 + 40 < x1R + 60
    qt = "GAO: \u201cSOMETIMES IN EXCESS OF 40 PERCENT\u201d"
    qt_s = min(175.0, fit(qt, CW - 400, "snipeb", 0.04))
    qt_p = snipe(qt, XR + 60, yt3 + TH + 90 + (capy(qt_s, "snipeb") + 130) / 2, qt_s, w4["forty"] + 0.15,
                 font="snipeb", track=0.04, padx=240, pady=130, rot=-0.5, z=43, shadow=0.15)
    yB_end = qt_p.y + qt_p.h / 2
    bB = (x0R - 60, yB0 - 90, x1R + 60, yB_end + 70)
    t_B_done = max(w4["forty"] - 0.05 + 0.3, t_arr + 0.25, w4["forty"] + 0.15 + 0.26)    # the chart is fully on

    # ============================================================ C  FEES SHOWN LATE (line 5) - right column, bottom
    yC0 = yB_end + 1500
    c_rows = ["WHEN THE FEES", "SHOWED UP"]
    assert " ".join(c_rows) == F.C_HEAD
    ch_s = min(450.0, fit(c_rows[0], CW - 500, "poster", 0.01))
    c1_h = 150 + 2 * capy(ch_s) + 90 + 150
    t_C = max(t_B_done + 0.85 + 0.55, L(5) + 0.05)                # the chart holds >= 0.8 s, then the move
    add(Paper(XR, yC0 + c1_h / 2, CW, c1_h, [
        R(c_rows[0], 0, -c1_h / 2 + 150 + capy(ch_s), ch_s, track=0.01),
        R(c_rows[1], 0, -c1_h / 2 + 150 + 2 * capy(ch_s) + 90, ch_s, track=0.01)], t_in=t_C - 0.55, rot=-0.5))
    st_s = 280.0
    st_w, st_h = 2200.0, capy(st_s) + 200
    st_gap = 150.0
    y_st = yC0 + c1_h + 180 + st_h / 2
    t_steps = [max(t_C - 0.2, w5["showed"]), max(t_C + 0.15, w5["fees"]), w5["pay"] - 0.05]
    sx = XR - 250
    for i, s in enumerate(F.C_STEPS):
        add(Paper(sx + 80 * (i % 2), y_st + i * (st_h + st_gap), st_w, st_h,
                  [R(s, 0, capy(st_s) / 2, st_s, track=0.03)], t_in=t_steps[i], dur=0.22, fill=WHITE,
                  rot=0.5 * (-1) ** i, z=41))
        if i:
            add(Mark("arrow", (sx + 40, y_st + (i - 1) * (st_h + st_gap) + st_h / 2 + 12,
                               sx + 40, y_st + i * (st_h + st_gap) - st_h / 2 - 12), t_steps[i] - 0.12, dur=0.18,
                     width=24.0, rgb=INK))
    fee_s = 360.0
    fee_h = capy(fee_s) + 210
    y_fee = y_st + 2 * (st_h + st_gap) + st_h / 2 + 200 + fee_h / 2
    add(Mark("arrow", (sx + 40, y_st + 2 * (st_h + st_gap) + st_h / 2 + 12, sx + 40, y_fee - fee_h / 2 - 12),
             w5["went"] - 0.28, dur=0.18, width=28.0))
    snipe(F.C_FEES, sx + 40, y_fee, fee_s, w5["went"] - 0.08, fill=PINK_PAPER, rot=-2.0, padx=360, pady=210,
          dur=0.16, z=44, shadow=0.3)
    _, yC_end = note(F.C_NOTE, x1R - 20, y_fee + fee_h / 2 + 120, 165.0, w5["pay"] + 0.25, rot=-0.5)
    bC = (x0R - 60, yC0 - 90, x1R + 60, yC_end + 70)

    # ============================================================ D  WHO GETS THE FEES (line 6) - left column, bottom
    yD0 = yC0
    pw = 1440.0
    ph = 1900.0
    dv_s = min(420.0, fit(F.D_VENUE, pw - 260, "poster", 0.02))
    ds_s = min(400.0, fit("SELLER", pw - 260, "poster", 0.02), fit("TICKET", pw - 260, "poster", 0.02))
    t_venue, t_seller = w6["venues"] - 0.05, w6["ticket"] - 0.05
    venue = add(Venue(x0L + pw / 2, yD0 + ph / 2, pw, ph, [
        R(F.D_VENUE, 0, -ph / 2 + 220 + capy(dv_s), dv_s, track=0.02)], t_in=t_venue, rot=-0.8))
    seller = add(Seller(x1L - pw / 2, yD0 + ph / 2, pw, ph, [
        R("TICKET", 0, -ph / 2 + 220 + capy(ds_s), ds_s, track=0.02),
        R("SELLER", 0, -ph / 2 + 220 + 2 * capy(ds_s) + 100, ds_s, track=0.02)], t_in=t_seller, rot=0.7))
    assert "TICKET SELLER" == F.D_SELLER
    dw_s = min(290.0, fit(F.D_DEAL, CW - 600, "poster", 0.04))
    snipe(F.D_DEAL, XL, yD0 + ph - 150, dw_s, w6["seller"] + 0.02, rot=-1.4, padx=320, pady=200, dur=0.3)
    fee_w, fee_h = 1500.0, 720.0
    dfs = min(500.0, fit(F.D_FEES, fee_w - 360, "poster", 0.03))
    fee_y0 = yD0 + ph + 760
    t_fees6 = w6["fees"] - 0.05
    add(Paper(XL, fee_y0 + fee_h / 2, fee_w, fee_h, [R(F.D_FEES, 0, capy(dfs) / 2, dfs, track=0.03)], t_in=t_fees6,
              fill=PINK_PAPER, rot=0.6, z=42))
    t_sh = w6["share"] - 0.1
    add(Mark("arrow", (XL - fee_w / 2 + 140, fee_y0 + 40, venue.x + 60, venue.y + ph / 2 + 50), t_sh, dur=0.3,
             width=32.0))
    add(Mark("arrow", (XL + fee_w / 2 - 140, fee_y0 + 40, seller.x - 60, seller.y + ph / 2 + 50), t_sh + 0.12,
             dur=0.3, width=32.0))
    snipe(F.D_SHARE, XL, fee_y0 - 300, 250.0, w6["share"] + 0.2, rot=1.5, track=0.05, padx=240, pady=150, dur=0.2,
          z=45)
    _, yD_end = note(F.D_NOTE, XL, fee_y0 + fee_h + 130, 165.0, w6["them"] - 0.1, align="center", rot=0.4)
    bD = (x0L - 60, yD0 - 90, x1L + 60, yD_end + 70)

    # ============================================================ E  THE EXAMPLE, TO SCALE (line 7) - left column
    yE0 = yB0
    ex_s = 380.0
    t_E = L(7) - 0.3
    ex = snipe(F.E_TAG, x0L + mw(F.E_TAG, ex_s, "poster", 0.06) / 2 + 240, yE0 + (capy(ex_s) + 210) / 2, ex_s,
               w7["ex"] - 0.05, fill=PINK_PAPER, rot=-2.2, track=0.06, padx=320, pady=210, dur=0.25, z=46)
    LE = 2400.0                                                  # $100 = this long
    EH = 1050.0
    sE = F.stub(F.PRIMARY_FEE_PCT, LE)                           # $27 = 27% of it: 648
    assert abs(sE - 648.0) < 1e-9 and abs(sE / LE - F.EX_FEE / F.EX_TICKET) < 1e-12
    ex0 = x0L + (CW - LE - sE) / 2
    tot_s = min(900.0, fit(F.E_TOTAL, CW - 900, "wood"))
    yv_s = min(560.0, fit(F.E_TICKET, LE - 900, "wood"))
    tot_w, tot_h = mw(F.E_TOTAL, tot_s, "wood") + 300, capy(tot_s, "wood") + 240
    y_tot = ex.y + ex.h / 2 + 120 + tot_h / 2
    yb = y_tot + tot_h / 2 + 80
    yT = yb + 170
    add(Paper(ex0 + LE / 2, yT + EH / 2, LE, EH, [
        R("ADMIT ONE", -LE / 2 + 160, -EH / 2 + 110 + capy(150, "snipeb"), 150.0, font="snipeb", align="left",
          track=0.12, rgb=(96, 86, 76)),
        R(F.E_TICKET, -LE * 0.06, capy(yv_s, "wood") / 2 + 40, yv_s, font="wood", t=w7["hund"] - 0.04, q=F.E_TOTAL_Q,
          rgb=INK),
        R("TICKET", -LE / 2 + 160, EH / 2 - 110, 150.0, font="snipeb", align="left", track=0.12, rgb=(96, 86, 76))],
        t_in=t_E, dur=0.3, wipe="right", shape="ticket", notch=LE / 2 - EH * 0.55, perf=(96, 86, 76), shadow=0.3))
    fe_s = min(230.0, fit(F.E_FEE, sE - 110, "wood"))
    t_fee7 = w7["tw"] - 0.05
    add(Paper(ex0 + LE + sE / 2 + 4, yT + EH / 2, sE, EH, [R(F.E_FEE, 0, capy(fe_s, "wood") / 2, fe_s, font="wood")],
              t_in=t_fee7, dur=0.3, wipe="right", fill=PINK_PAPER, shadow=0.3, z=42))
    t_br = w7["costs"] - 0.1
    add(Mark("bracket", (ex0 + 10, ex0 + LE + sE, yb, 130.0), t_br, dur=0.45, width=30.0))
    t_tot = w7["tw2"] - 0.04
    add(Paper(ex0 + (LE + sE) / 2, y_tot, tot_w, tot_h,
              [R(F.E_TOTAL, 0, capy(tot_s, "wood") / 2, tot_s, font="wood", rgb=PINK)], t_in=t_tot, dur=0.12,
              rot=-0.6, z=45, shadow=0.3))
    key_txt = F.E_KEY + F.DOT + "$100 = THIS LONG"
    kp = snipe(key_txt, XL + 300, yT + EH + 110 + (capy(170.0, "snipeb") + 120) / 2, 170.0, w7["hund"] + 0.25,
               font="snipeb", track=0.05, padx=220, pady=120, rot=0.5, z=43, shadow=0.12, dur=0.2)
    yE_end = kp.y + kp.h / 2
    bE = (x0L - 60, ex.y - ex.h / 2 - 90, x1L + 60, yE_end + 80)
    t_E_done = t_tot + 0.12

    # ============================================================ F  THE RULE + G THE LESSON (lines 8-10) - left, top
    yF0 = yA0
    fd_s = min(560.0, fit(F.F_HEAD[1], CW - 1250, "wood"))
    fs_s = min(300.0, fit(F.F_HEAD[0], 800, "poster", 0.05))
    f1_h = 190 + capy(fd_s, "wood") + 190
    t_F1off = L(9) + 0.05                                        # the date leaves as the camera moves down
    add(Paper(XL, yF0 + f1_h / 2, CW, f1_h, [
        R(F.F_HEAD[0], -CW / 2 + 170, -f1_h / 2 + 190 + capy(fd_s, "wood") / 2 + capy(fs_s) / 2, fs_s, align="left",
          track=0.05),
        R(F.F_HEAD[1], -CW / 2 + 170 + mw(F.F_HEAD[0], fs_s, "poster", 0.05) + 110,
          -f1_h / 2 + 190 + capy(fd_s, "wood"), fd_s, font="wood", align="left", rgb=INK)],
        t_in=w8["may"] - 0.15, rot=-0.5, t_out=t_F1off))
    assert 170 + mw(F.F_HEAD[0], fs_s, "poster", 0.05) + 110 + mw(F.F_HEAD[1], fd_s, "wood") < CW - 120
    fr_s = min(300.0, fit(F.F_WHO, CW - 1000, "poster", 0.05))
    seam = 330.0
    l_top = yF0 + f1_h + seam
    snipe(F.F_WHO, XL + 450, yF0 + f1_h + seam / 2, fr_s, w8["fed"] - 0.05, fill=PINK_PAPER, rot=1.3, track=0.05,
          padx=320, pady=180, dur=0.25, t_out=t_F1off)
    # the listing, printed the way the rule asks: the total first and biggest, the breakdown small
    l_w, l_h = 2700.0, 1950.0
    lt_s = 320.0
    lv_s = min(980.0, fit(F.F_LIST[1], l_w - 700, "wood"))
    lsm_s = 125.0
    ly_t = 210 + capy(lt_s)
    ly_v = ly_t + 140 + capy(lv_s, "wood")
    ly_s = ly_v + 180 + capy(lsm_s, "snipe")
    # before the rule: the headline price big, the fees "at checkout" in small type; the rule's listing covers it
    old_rows = ["FROM", F.E_TICKET, "+ FEES AT CHECKOUT"]
    add(Paper(XL - 40, l_top + l_h / 2 + 10, l_w - 80, l_h - 60, [
        R(old_rows[0], 0, -l_h / 2 + ly_t, lt_s, track=0.08),
        R(old_rows[1], 0, -l_h / 2 + ly_v, lv_s, font="wood", rgb=INK),
        R(old_rows[2], 0, -l_h / 2 + ly_s, lsm_s, font="snipe", track=0.04, rgb=(70, 64, 60)),
        R("EXAMPLE", l_w / 2 - 170, l_h / 2 - 140, 130.0, font="snipeb", align="right", track=0.1, rgb=PINK_DEEP)],
        t_in=L(8) - 0.3, fill=(236, 232, 222), rot=-0.6, t_out=w8["total"] + 0.5))
    listing = add(Paper(XL - 60, l_top + l_h / 2, l_w, l_h, [
        R(F.F_LIST[0], 0, -l_h / 2 + ly_t, lt_s, track=0.08),
        R(F.F_LIST[1], 0, -l_h / 2 + ly_v, lv_s, font="wood", rgb=INK),
        R(F.F_SMALL, 0, -l_h / 2 + ly_s, lsm_s, font="snipe", track=0.04, rgb=(70, 64, 60)),
        R("EXAMPLE", l_w / 2 - 130, l_h / 2 - 110, 130.0, font="snipeb", align="right", track=0.1, rgb=PINK_DEEP)],
        t_in=w8["total"] - 0.12, fill=WHITE, rot=0.4, z=41))
    assert ly_s + 60 < l_h - 110 - capy(130.0, "snipeb")
    y_l_end = l_top + l_h
    # line 9: the rule's words, then: not a ban, and what the total may leave out
    t_F9off = L(10) - 0.15
    fq_s = 180.0
    fq_w = max(mw(s, fq_s, "snipeb", 0.03) for s in F.F_PROM) + 240
    fq_h = 2 * capy(fq_s, "snipeb") + 100 + 200
    y_fq = y_l_end + 140 + fq_h / 2
    add(Paper(XL + 80, y_fq, fq_w, fq_h,
              [R(s, 0, -fq_h / 2 + 100 + capy(fq_s, "snipeb") * (i + 1) + 100 * i, fq_s, font="snipeb", track=0.03)
               for i, s in enumerate(F.F_PROM)], t_in=w9["stand"] - 0.1, wipe="right", dur=0.3, fill=WHITE, rot=-0.5,
              z=43, t_out=t_F9off))
    nb_s = min(360.0, fit(F.F_NOBAN, CW - 700, "poster", 0.04))
    nb_h = capy(nb_s) + 210
    y_nb = y_fq + fq_h / 2 + 120 + nb_h / 2
    snipe(F.F_NOBAN, XL - 120, y_nb, nb_s, w9["ban"] - 0.08, fill=PINK_PAPER, rot=1.4, track=0.04, padx=340,
          pady=210, dur=0.25, t_out=t_F9off)
    _, yF_end = note(F.F_NOTE, XL, y_nb + nb_h / 2 + 110, 160.0, w9["fees"] - 0.05, align="center", rot=-0.3,
                     t_out=t_F9off, gap=90.0)
    # line 10: COMPARE where the date was, the total circled, TOTAL VS. TOTAL under the listing
    cp_s = min(560.0, fit(F.G_HEAD, CW - 900, "poster", 0.06))
    cp_h = capy(cp_s) + 240
    cp = snipe(F.G_HEAD, XL, yF0 + f1_h / 2 + 40, cp_s, w10["comp"] - 0.1, fill=PINK_PAPER, rot=-2.0, track=0.06,
               padx=420, pady=240, dur=0.25, z=47, shadow=0.35)
    vy = listing.y - l_h / 2 + ly_v - capy(lv_s, "wood") / 2
    add(Mark("ellipse", (listing.x, vy + 25, mw(F.F_LIST[1], lv_s, "wood") / 2 + 330, capy(lv_s, "wood") / 2 + 95),
             w10["allin"] - 0.1, dur=0.5, width=36.0, rot=-3.0))
    ai_s = 330.0
    ai = snipe(F.G_CMP, XL + 250, y_l_end + 90 + (capy(ai_s) + 220) / 2, ai_s, w10["allin"] + 0.2, rot=2.0,
               track=0.04, padx=340, pady=220, dur=0.25, z=47, shadow=0.3)
    ai_h = ai.h
    bF8 = (x0L - 60, yF0 - 90, x1L + 60, y_l_end + 80)
    bF9 = (x0L - 60, l_top - 80, x1L + 60, yF_end + 70)
    bF10 = (x0L - 60, cp.y - cp_h / 2 - 90, x1L + 60, ai.y + ai_h / 2 + 80)

    # ============================================================ the light
    pools = []
    for (x0, y0, x1, y1) in [bA2, bB, bC, bD, bE, (x0L, yF0, x1L, yF_end)]:
        pools.append(((x0 + x1) / 2 - 150, (y0 + y1) / 2 - 0.06 * (y1 - y0), (x1 - x0) * 0.66 + 900,
                      (y1 - y0) * 0.64 + 1100, 1.0))
    add(Light(pools))

    # ============================================================ camera
    fr = frame
    fr(0.0, *bA0)
    fr(L(2) - 0.1, *bA0, k=1.02, rot=0.05)
    fr(w2["tw"] + 0.1, *bA2, rot=0.1)
    fr(E(2) + 0.05, *bA2, k=1.01, rot=0.1)
    fr(L(3) + 0.45, *bB, rot=-0.15)
    fr(w3["th"] + 0.3, *bB, k=1.01, rot=-0.1)
    fr(t_B_done, *bB, k=1.015)
    fr(t_C - 0.55, *bB, k=1.015)                                  # the chart holds still >= 0.8 s
    fr(t_C, *bC, rot=0.15)
    fr(L(6) - 0.05, *bC, k=1.015, rot=0.1)
    fr(L(6) + 0.6, *bD, rot=-0.15)
    fr(w6["share"], *bD, k=1.01, rot=-0.1)
    fr(E(6) + 0.1, *bD, k=1.015)
    fr(L(7) + 0.5, *bE, rot=0.15)
    fr(t_tot - 0.2, *bE, k=1.015, rot=0.1)
    t_E_move = max(t_E_done + 0.85, L(8) + 0.1)
    fr(t_E_move - 0.25, *bE, k=1.015, rot=0.1)                    # the example holds still >= 0.8 s
    fr(t_E_move + 0.5, *bF8, rot=-0.1)
    fr(E(8) + 0.05, *bF8, k=1.01, rot=-0.05)
    fr(w9["stand"] + 0.35, *bF9, rot=0.1)
    fr(E(9) + 0.05, *bF9, k=1.01, rot=0.1)
    fr(L(10) + 0.35, *bF10, rot=-0.1)
    fr(t_glide, *bF10, k=1.015, rot=-0.05)
    fr(t_A, *bA0)

    def wob(t):
        hx = 7 * math.sin(t * 0.83 + 1.3) + 4 * math.sin(t * 1.71 + 0.2) + 2.5 * math.sin(t * 3.3)
        hy = 6 * math.sin(t * 0.67 + 2.1) + 3.5 * math.sin(t * 1.93 + 1.1) + 2 * math.sin(t * 2.9 + 0.5)
        hr = 0.12 * math.sin(t * 0.51 + 0.4) + 0.05 * math.sin(t * 1.37)
        return hx, hy, hr
    k0 = [k for k in film.cam_keys if k[0] == 0.0][0]
    w0 = wob(0.0)
    n0 = int(math.ceil((dur - 0.5) * 30))
    hold = [m / 30 for m in range(n0, int(math.floor(dur * 30)) + 1)] + [dur]
    assert E(11) - 2.5 < t_glide < t_A < hold[0] - 0.05, ("no room for the loop", E(11), t_glide, t_A, hold[0])
    for th_ in hold:
        w1_ = wob(th_)
        film.cam_keys.append((th_, k0[1] + (w0[0] - w1_[0]) / k0[3], k0[2] + (w0[1] - w1_[1]) / k0[3], k0[3],
                              k0[4] + w0[2] - w1_[2]))
    f0 = [x for x in film.focus_keys if x[0] == 0.0][0]
    film.focus(dur - 0.5, *f0[1:])
    film.focus(dur, *f0[1:])
    film._cam = None
    for th_ in hold:
        c0_, c1_ = film.camera(0.0), film.camera(th_)
        assert max(abs(a - b) for a, b in zip(c0_, c1_)) < 1e-3, (th_, c0_, c1_)

    add(Band(0.652, False))
    add(Band(0.058, True, soft=0.016))
    add(Disclaimer([F.SOURCES_TXT, F.DISCLAIMER_TXT]))

    # ============================================================ sound (make_score.py reads film._sound)
    auto = [x for x in film.all_cues() if x["type"] == "whoosh" and x["gain"] >= 0.3]
    film.auto_whoosh = False
    starts = [L(i) for i in sorted(doc.seg)]
    ends = [E(i) for i in sorted(doc.seg)]
    for x in auto:
        t_w, g_w = max(0.0, x["t"] - 0.08), round(min(0.3, 0.5 * x["gain"]), 2)
        if any(s - 0.1 <= t_w <= e for s, e in zip(starts, ends)):
            g_w = min(g_w, 0.14)
        film.cue("whoosh", t_w, g_w)
    cues = film.all_cues()
    film.auto_cues = False
    film.sfx = []
    for x in cues:
        g = x["gain"]
        if x["type"] not in ("whoosh", "boom", "riser", "impact"):
            continue                                           # our own sounds come from make_score.py
        film.sfx.append(dict(x, gain=round(g, 3)))
    pastes, marks = [], []
    for it in film.items:
        if isinstance(it, Paper) and it.t_in > 0.2:
            pastes.append((it.t_in, it.dur, it.w * it.h / 1e6, it.wipe))
        if isinstance(it, Mark) and it.t_in > 0.2:
            marks.append((it.t_in, it.dur))
    film._sound = dict(sections=(L(3), L(5), L(6), L(7), L(8), L(10)), t_A=t_A, t_g=t_glide, pastes=pastes,
                       marks=marks, subs=(t27, w3["th"], w4["forty"], t_tot, w8["may"]), lesson=L(10),
                       tense=(L(5), E(5)))
    film._hits = dict(t0=0.0, **{f"l{i}": E(i) - 0.05 for i in range(1, 12)}, B_done=t_B_done + 0.85, E_done=t_E_move,
                      glide=t_glide, loop=t_A, end=dur - 0.03)
    film._boxes = dict(A0=bA0, A2=bA2, B=bB, C=bC, D=bD, E=bE, F8=bF8, F9=bF9, F10=bF10)
    film._timing_report = T.report()
    _ = (t_fees6,)
    return film
