"""168: A PENNY DOUBLED FOR 30 DAYS: ONLY $5,243 ON DAY 20.  Vertical Short (1080x1920) on this film's own world,
THE COURT AFTER HOURS: a school sports hall's honey-maple floor at night, seen from above under warm high-bay lamps
(glossy varnish, the lamps' reflections, painted court lines: a white sideline, a red centre circle, a royal-blue key).
On it: words in varsity court paint (white or gold with a navy keyline), copper pennies, a field of 1,024 ivory dominoes
in the blue key, navy enamel plates, a blue Rule-of-72 panel and painted bars. Every figure comes from facts.py and
lands whole on its spoken word (never a rolling number).

  TRUE SCALE  one domino = day 20's whole pile ($5,242.88); day 30 = 1,024 dominoes (32 x 32). They fall as the days
              double: one row by day 25 (3.1%), half the floor by day 29, the whole other half on day 30. Day 10's
              $5.12 = 512 pennies, 32 x 16, next to the single day-1 penny. $10,000 at 7% a year as bars to scale.
  Layout (x right, y down, world px):
      A   HOOK      question, DAY 30 $5,368,709.12, DAY 20 $5,242.88          (x 0,    y -3300..1350)   1-2, 15
      B   PENNY     1, 2, 4, 8, 16 pennies; day 10's 512 pennies              (x 0,    y 2700..6950)    3-4
      C   FLOOR     the key, 1,024 dominoes, the plates                       (x 5400, y 2950..7700)    5-10
      D   RULE 72   REAL MONEY x2 EVERY DAY (struck); the blue Rule-of-72 panel (x 5400, y -2250..1950)  11-12
      E   BARS      $10,000 at 7% a year, five bars; the last 10 years         (x 5400, y -7350..-3450)  13-14
Camera: A (frame 0) -> down column 1 -> whip right to C -> up column 2 (D, E) -> whip left to A; the last 0.5 s hold it
frame by frame (handheld wobble cancelled), so the last frame is the first.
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
BG = (36, 22, 12)
DIM = (12, 7, 3)                  # the spotlight dims towards the dark hall
WHITE = (247, 243, 232)           # court paint
GOLD = (255, 198, 52)
RED = (214, 50, 44)
BLUE = (34, 74, 168)
BLUE_LT = (120, 160, 240)
NAVY = (14, 22, 46)               # the keyline round painted letters; the enamel plates
CREAM = (252, 240, 214)           # small notes
MUTE = (226, 206, 170)
COPPER = (200, 120, 70)
SHADOW = (14, 7, 2)

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.085, 0.632
LEFT_F, RIGHT_F = 0.068, 0.865
SX, SY = 14.0, 26.0               # the lamps are overhead, a little behind: shadows fall down, slightly right

DUR = 40.0
X1, X2 = 0.0, 5400.0              # the two columns
FY0 = 4400.0                      # top row of the domino field
FX0 = X2 - 1600.0                 # left edge of the field
PITCH = 100.0                     # domino pitch (both ways)
PP = 100.0                        # penny pitch
PR = 46.0                         # penny radius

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


def soft_shadow(c, res, r, a, rgb=SHADOW, grow=0.12):
    p = skia.Paint(AntiAlias=True)
    p.setAlphaf(max(0.0, min(1.0, a)))
    p.setColorFilter(skia.ColorFilters.Blend(col(rgb), skia.BlendMode.kSrcIn))
    g = max(r.width(), r.height()) * grow
    c.drawImageRect(tex(res, "rshadow", 256), r.makeOutset(g * 0.6, g), SAMPLING, p)


def alpha_layer(a):
    p = skia.Paint()
    p.setAlphaf(max(0.0, min(1.0, a)))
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

    def visible(self, t):
        return t >= self.t_in - 0.01 and (self.t_out is None or t < self.t_out + 0.35)

    def appear(self, t, dur=0.22):
        return 1.0 if self.t_in <= -1.0 else ramp(t, self.t_in, dur)


# ------------------------------------------------------------------ the floor, its paint and its light
def floor_base(c, res, v):
    c.drawRect(v, paint(BG, 1.0))
    tile_rect(c, tex(res, "maple", 1024), v, BOARD.MAPLE_W, None, pad=2.5 / max(1e-6, res.screen_scale))


class Floor(Item):
    """The board: maple strip flooring edge to edge."""
    z = -100

    def __init__(self):
        super().__init__(-5.0, None, None, False)

    def draw(self, c, res, t):
        floor_base(c, res, res.view)


class CourtPaint(Item):
    """Painted court markings under everything (in the varnish): a white sideline between the columns, a red centre
    circle in the gap, a royal-blue key under the domino field with a white border, a short white line at the left."""
    z = -95

    def __init__(self, key):
        super().__init__(-5.0, None, None, False)
        self.key = key                                         # (l, t, r, b) of the blue key

    def _paint(self, c, res, draw_fn, rgb, a=0.92):
        p = paint(rgb, a)
        draw_fn(p)

    def draw(self, c, res, t):
        v = res.view
        # the blue key, its white border and a faint grain through the paint (multiply)
        l, tp, r, b = self.key
        kr = skia.Rect.MakeLTRB(l, tp, r, b)
        if skia.Rect.Intersects(kr.makeOutset(200, 200), v):
            c.drawRect(kr, paint(BLUE, 0.94))
            lp_ = skia.Paint()
            lp_.setBlendMode(skia.BlendMode.kMultiply)
            lp_.setAlphaf(0.28)
            c.save()
            c.clipRect(kr)
            tile_rect(c, tex(res, "maple", 1024), kr, BOARD.MAPLE_W, lp_, pad=2.0)
            c.restore()
            c.drawRect(kr.makeOutset(60, 60), paint(WHITE, 0.9, stroke=100.0))
        # the sideline between the columns and the centre circle in the gap
        xs = (X1 + X2) / 2
        c.drawRect(skia.Rect.MakeLTRB(xs - 55, v.top(), xs + 55, v.bottom()), paint(WHITE, 0.88))
        c.drawCircle(xs, 1900.0, 1150.0, paint(RED, 0.9, stroke=110.0))
        c.drawCircle(xs, 1900.0, 160.0, paint(RED, 0.9))
        # a yellow lane line far left and far right (seen in the wide moves)
        for xl in (X1 - 2350.0, X2 + 2350.0):
            c.drawRect(skia.Rect.MakeLTRB(xl - 50, v.top(), xl + 50, v.bottom()), paint(GOLD, 0.85))


class Gloss(Item):
    """The varnish: the high-bay lamps' reflections as soft warm ovals (added light), one every LAMP_PITCH world px
    down each column and between them."""
    z = -80
    LAMP_PITCH = 4600.0

    def __init__(self):
        super().__init__(-5.0, None, None, False)

    def draw(self, c, res, t):
        v = res.view
        k0 = math.floor(v.top() / self.LAMP_PITCH) - 1
        k1 = math.ceil(v.bottom() / self.LAMP_PITCH) + 1
        for k in range(k0, k1 + 1):
            for (xc, dy) in ((X1 - 900.0, 0.0), (X2 + 900.0, 2300.0), ((X1 + X2) / 2, 1100.0)):
                y = k * self.LAMP_PITCH + dy
                if y < v.top() - 1500 or y > v.bottom() + 1500:
                    continue
                c.save()
                c.translate(xc, y)
                c.scale(1.0, 2.2)
                p = rad(0, 0, 620, [(255, 236, 190, 60), (255, 220, 160, 22), (255, 210, 150, 0)], [0.0, 0.45, 1.0])
                p.setBlendMode(skia.BlendMode.kPlus)
                c.drawCircle(0, 0, 620, p)
                p2 = rad(0, 0, 150, [(255, 250, 235, 70), (255, 240, 210, 0)])
                p2.setBlendMode(skia.BlendMode.kPlus)
                c.drawCircle(0, 0, 150, p2)
                c.restore()


class Warm(Item):
    """A warm grade over everything: pools of lamp light down each column, the hall between them darker."""
    z = 88

    def __init__(self):
        super().__init__(-5.0, None, None, False)

    def draw(self, c, res, t):
        v = res.view
        lp_ = skia.Paint()
        lp_.setBlendMode(skia.BlendMode.kMultiply)
        c.saveLayer(v, lp_)
        c.drawRect(v, paint((196, 178, 160), 1.0))
        for xc in (X1, X2):
            p = lin(xc - 3300, 0, xc + 3300, 0, [(196, 178, 160), (255, 250, 242), (255, 250, 242), (196, 178, 160)],
                    [0.0, 0.3, 0.7, 1.0])
            c.drawRect(skia.Rect.MakeLTRB(xc - 3300, v.top(), xc + 3300, v.bottom()), p)
        c.restore()


# ------------------------------------------------------------------ type
KIND = {
    "white": dict(fill=WHITE, line=NAVY, lw=0.055, halo=0.45),
    "gold": dict(fill=GOLD, line=NAVY, lw=0.055, halo=0.45),
    "red": dict(fill=RED, line=WHITE, lw=0.05, halo=0.45),
    "cream": dict(fill=CREAM, line=None, lw=0.0, halo=0.75),
    "mute": dict(fill=MUTE, line=None, lw=0.0, halo=0.75),
    "pwhite": dict(fill=WHITE, line=None, lw=0.0, halo=0.0),     # on a plate or the blue panel
    "pgold": dict(fill=GOLD, line=None, lw=0.0, halo=0.0),
    "pmute": dict(fill=(176, 196, 232), line=None, lw=0.0, halo=0.0),
}


def draw_row(c, res, row, x, y, a, t):
    """One line of court-paint type: fill, a keyline round it, a soft dark halo under it. t (lands): before it, ph=True
    draws a dashed blank where the figure goes; never a rolling number. Rows land whole."""
    text, size, font = row["text"], row["size"], row.get("font", "labb")
    track = row.get("track", 0.02)
    align = row.get("align", "left")
    if row.get("max_w"):
        size = min(size, fit(text, row["max_w"], font, track))
    st = KIND[row.get("kind", "white")]
    rgb = row.get("rgb") or st["fill"]
    tl = row.get("t")
    w = mw(text, size, font, track)
    x0 = x - w / 2 if align == "center" else x - w if align == "right" else x
    if tl is not None and t < tl:
        if row.get("ph"):
            gp = paint(MUTE if st["halo"] else (150, 170, 210), 0.55 * a, stroke=max(5.0, size * 0.035))
            gp.setPathEffect(skia.DashPathEffect.Make([size * 0.16, size * 0.10], 0.0))
            c.drawLine(x0, y + size * 0.04, x0 + w, y + size * 0.04, gp)
        return
    u = 1.0 if tl is None else ease_out_cubic(ramp(t, tl, 0.13))
    if row.get("t_off") is not None:
        u *= 1 - ramp(t, row["t_off"], 0.3)
    aa = a * u
    if aa <= 0.01:
        return
    s = size * (1 + 0.06 * (1 - u))
    yy = y + (s - size) * 0.2
    if st["halo"]:
        dtext(c, res, text, x, yy + s * 0.03, s, font, paint((10, 5, 2), st["halo"] * aa, blur=max(3.0, s * 0.06)),
              track, align)
    if st["line"] is not None:
        lw = st["lw"] * (0.6 if font == "var" else 1.0)
        lp = paint(st["line"], 0.95 * aa, stroke=max(2.0, s * lw * 2))
        lp.setStrokeJoin(skia.Paint.kRound_Join)
        dtext(c, res, text, x, yy, s, font, lp, track, align)
    if row.get("glow"):
        gp = paint(rgb, 0.45 * aa * row["glow"], blur=max(4.0, s * 0.07))
        dtext(c, res, text, x, yy, s, font, gp, track, align)
    dtext(c, res, text, x, yy, s, font, paint(rgb, 0.98 * aa), track, align)


def row_span(row, x):
    """x range of a row drawn at x."""
    text, size, font = row["text"], row["size"], row.get("font", "labb")
    track = row.get("track", 0.02)
    if row.get("max_w"):
        size = min(size, fit(text, row["max_w"], font, track))
    w = mw(text, size, font, track)
    align = row.get("align", "center")
    x0 = x - w / 2 if align == "center" else x - w if align == "right" else x
    return x0, x0 + w, size


class Words(It):
    """Rows of type. (x, y) = the anchor; rows: dict(text, dy, size, font, kind, t, ph, max_w, dx, align, t_off, glow)."""
    z = 70

    def __init__(self, x, y, rows, t_in=-5.0, away=None, t_out=None, w=3400.0, h=1200.0, z=None):
        super().__init__(t_in, t_out, z, False)
        self.x, self.y, self.rows, self.away, self.w, self.h = x, y, list(rows), away, w, h

    def bounds(self, res):
        dys = [r["dy"] for r in self.rows] or [0.0]
        return skia.Rect.MakeLTRB(self.x - self.w / 2 - 300, self.y + min(dys) - 900, self.x + self.w / 2 + 300,
                                  self.y + max(dys) + 500)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.2)
        if a <= 0.01:
            return
        for row in self.rows:
            draw_row(c, res, dict(row, align=row.get("align", "center")), self.x + row.get("dx", 0.0), self.y + row["dy"],
                     a, t)


class Pen(It):
    """A court-paint stroke drawn on along a path: ring, strike, bracket, line. segs: path builders (('m', x, y),
    ('l', x, y), ('o', cx, cy, rx, ry) ring)."""
    z = 66

    def __init__(self, segs, t_in, dur=0.35, rgb=GOLD, width=40.0, t_out=None, away=None, sound=True, alpha=0.95,
                 line=NAVY, z=None):
        super().__init__(t_in, t_out, z, sound)
        self.dur, self.rgb, self.width, self.away, self.alpha, self.line = dur, rgb, width, away, alpha, line
        self.path = skia.Path()
        for s in segs:
            if s[0] == "m":
                self.path.moveTo(s[1], s[2])
            elif s[0] == "l":
                self.path.lineTo(s[1], s[2])
            elif s[0] == "o":                             # a hand-painted ring: a little over one turn, slightly tilted
                cx, cy, rx, ry = s[1:]
                n = 56
                for i in range(n + 8):
                    a_ = -2.6 + 2 * math.pi * i / n
                    wob = 1 + 0.025 * math.sin(3 * a_ + 0.7) + 0.02 * i / n
                    px, py = cx + rx * wob * math.cos(a_), cy + ry * wob * math.sin(a_) - 0.03 * ry * math.cos(a_)
                    (self.path.moveTo if i == 0 else self.path.lineTo)(px, py)
        self.L = skia.PathMeasure(self.path, False).getLength()

    def bounds(self, res):
        return self.path.computeTightBounds().makeOutset(300, 300)

    def cues(self):
        return [("marker", self.t_in, 0.12, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        a = self.fade(t) * (1.0 if self.t_in <= -1 else (1.0 if t >= self.t_in else 0.0))
        k = 1.0 if self.t_in <= -1 else ease_in_out(ramp(t, self.t_in, self.dur))
        if a <= 0.01 or k <= 0:
            return
        seg = skia.Path()
        pm = skia.PathMeasure(self.path, False)
        pm.getSegment(0, self.L * k, seg, True)
        for (rgb, w, al) in (((10, 5, 2), self.width * 1.5, 0.35), (self.line, self.width * 1.45, 0.9),
                             (self.rgb, self.width, self.alpha)):
            if rgb is None:
                continue
            p = paint(rgb, al * a, stroke=w, blur=(self.width * 0.4 if al == 0.35 else None))
            p.setStrokeCap(skia.Paint.kRound_Cap)
            p.setStrokeJoin(skia.Paint.kRound_Join)
            c.drawPath(seg, p)


class Flash(It):
    """A brief bright flare over a figure already on screen."""
    z = 72

    def __init__(self, x, y, text, size, times, rgb=(255, 220, 140), font="fig", track=0.0, z=None, align="center"):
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
        p = paint(self.rgb, 0.55 * k, blur=self.size * 0.07)
        p.setBlendMode(skia.BlendMode.kPlus)
        dtext(c, res, self.text, self.x, self.y, self.size, self.font, p, self.track, self.align)


class Plate(It):
    """A navy enamel plate set on the floor (a scorer's sign): (x, y) = centre, rows drawn on it (dy from its top)."""
    z = 68

    def __init__(self, x, y, w, h, rows, t_in, t_out=None, border=GOLD, z=None, sound=True):
        super().__init__(t_in, t_out, z, sound)
        self.x, self.y, self.w, self.h, self.rows, self.border = x, y, w, h, list(rows), border

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w / 2 - 300, self.y - self.h / 2 - 300, self.w + 600, self.h + 600)

    def cues(self):
        return [("pop", self.t_in, 0.12, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.12)
        if a <= 0.01:
            return
        e = 1.0 if self.t_in <= -1.0 else ease_out_cubic(ramp(t, self.t_in, 0.2))
        sc = 1.0 + 0.06 * (1 - e)
        c.save()
        c.translate(self.x, self.y)
        c.scale(sc, sc)
        r = skia.Rect.MakeLTRB(-self.w / 2, -self.h / 2, self.w / 2, self.h / 2)
        soft_shadow(c, res, r.makeOffset(SX * 2, SY * 2), 0.9 * a, grow=0.06)
        c.saveLayer(r.makeOutset(30, 30), alpha_layer(a))
        c.drawRoundRect(r, 46, 46, paint(NAVY, 0.96))
        c.drawRoundRect(r, 46, 46, lin(0, -self.h / 2, 0, self.h / 2, [(255, 255, 255, 30), (255, 255, 255, 0),
                                                                       (0, 0, 0, 40)], [0.0, 0.5, 1.0]))
        c.drawRoundRect(r.makeInset(26, 26), 30, 30, paint(self.border, 0.9, stroke=14.0))
        for row in self.rows:
            draw_row(c, res, dict(row, align=row.get("align", "center")), row.get("dx", 0.0), -self.h / 2 + row["dy"],
                     1.0, t)
        c.restore()
        c.restore()


# ------------------------------------------------------------------ pennies
class Pennies(It):
    """Copper cents lying on the maple. coins: [(x, y, t_land, tone)]; each drops in (a little large, then flat) on its
    time, with a contact shadow."""
    z = 40

    def __init__(self, coins, r=PR, t_out=None, sound=True):
        super().__init__(min(cn[2] for cn in coins), t_out, None, sound)
        self.coins = list(coins)
        self.r = r
        xs = [cn[0] for cn in coins]
        ys = [cn[1] for cn in coins]
        self.box = skia.Rect.MakeLTRB(min(xs) - 300, min(ys) - 300, max(xs) + 300, max(ys) + 300)

    def bounds(self, res):
        return self.box

    def cues(self):
        ts = sorted({round(cn[2], 2) for cn in self.coins})
        return [("pop", tt, 0.1, {}) for tt in ts[:6]]

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        v = res.view
        imgs = [tex(res, f"penny_{k}", 192) for k in range(3)]
        shp = skia.Paint()
        shp.setColorFilter(skia.ColorFilters.Blend(col(SHADOW), skia.BlendMode.kSrcIn))
        sh_img = tex(res, "shadow", 128)
        r = self.r
        for (x, y, tl, tone) in self.coins:
            if t < tl or x < v.left() - 200 or x > v.right() + 200 or y < v.top() - 200 or y > v.bottom() + 200:
                continue
            e = ease_out_cubic(ramp(t, tl, 0.16))
            s = r * (1 + 0.35 * (1 - e))
            shp.setAlphaf(0.75 * a * e)
            off = 1 + 2.5 * (1 - e)
            c.drawImageRect(sh_img, skia.Rect.MakeXYWH(x - s * 1.15 + SX * 0.6 * off, y - s * 1.15 + SY * 0.6 * off,
                                                       s * 2.3, s * 2.3), SAMPLING, shp)
            pp = alpha_layer(a * min(1.0, e * 2.5))
            c.drawImageRect(imgs[tone], skia.Rect.MakeXYWH(x - s, y - s, 2 * s, 2 * s), SAMPLING, pp)


# ------------------------------------------------------------------ the dominoes
class Dominoes(It):
    """THE TRUE-SCALE HERO: a field of cols x rows ivory dominoes in the blue key, seen from above. Each stands up on
    its t_up (a thin ivory top, a sliver of its face, a shadow) and falls forward (+y) on its t_fall: its face swings
    into view (gravity), lands flat with a flash, shingled on the next row. gold[r][c]: tinted gold when down (the day-
    30 half)."""
    z = 45
    FALL = 0.17

    def __init__(self, x0, y0, cols, rows, t_up, t_fall, gold, seed=168):
        super().__init__(min(min(r_) for r_ in t_up), None, None, True)
        self.x0, self.y0, self.cols, self.rows = x0, y0, cols, rows
        self.t_up, self.t_fall, self.gold = t_up, t_fall, gold
        rng = np.random.default_rng(seed)
        self.pair = [[BOARD.PAIRS[int(rng.integers(0, len(BOARD.PAIRS)))] for _ in range(cols)] for _ in range(rows)]
        self.flip = [[bool(rng.random() < 0.5) for _ in range(cols)] for _ in range(rows)]

    def cx(self, c_):
        return self.x0 + PITCH / 2 + PITCH * c_

    def by(self, r_):
        return self.y0 + PITCH * r_

    def rect(self):
        return skia.Rect.MakeLTRB(self.x0, self.y0 - 40, self.x0 + self.cols * PITCH,
                                  self.y0 + (self.rows - 1) * PITCH + BOARD.DOM_L + 40)

    def bounds(self, res):
        return self.rect().makeOutset(300, 300)

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        v = res.view
        c0 = max(0, int((v.left() - self.x0) // PITCH) - 1)
        c1 = min(self.cols - 1, int((v.right() - self.x0) // PITCH) + 1)
        r0 = max(0, int((v.top() - self.y0 - 200) // PITCH) - 1)
        r1 = min(self.rows - 1, int((v.bottom() - self.y0) // PITCH) + 1)
        if c0 > c1 or r0 > r1:
            return
        dw, dl = BOARD.DOM_W, BOARD.DOM_L
        th = 22.0                                             # the top edge's depth seen from above
        sh_img = tex(res, "rshadow", 256)
        shp = skia.Paint()
        shp.setColorFilter(skia.ColorFilters.Blend(col(SHADOW), skia.BlendMode.kSrcIn))
        top_p = paint((250, 244, 226), a)
        face_p = paint((196, 186, 160), a)
        edge_p = paint((120, 104, 80), 0.6 * a, stroke=2.5)
        # pass 1: standing dominoes (shadow, a sliver of face, the top)
        for r_ in range(r0, r1 + 1):
            y = self.by(r_)
            for c_ in range(c0, c1 + 1):
                tu, tf_ = self.t_up[r_][c_], self.t_fall[r_][c_]
                if t < tu or t >= tf_:
                    continue
                e = ease_out_cubic(ramp(t, tu, 0.14))
                x = self.cx(c_)
                shp.setAlphaf(0.55 * a * e)
                c.drawImageRect(sh_img, skia.Rect.MakeLTRB(x - dw / 2 - 6 + SX, y - 4, x + dw / 2 + 10 + SX,
                                                           y + 64 * e + SY), SAMPLING, shp)
                hh = 16.0 * e
                c.drawRect(skia.Rect.MakeLTRB(x - dw / 2, y + th / 2, x + dw / 2, y + th / 2 + hh), face_p)
                rr = skia.Rect.MakeLTRB(x - dw / 2, y - th / 2 - 6 * (1 - e), x + dw / 2, y + th / 2)
                c.drawRoundRect(rr, 6, 6, top_p)
                c.drawRoundRect(rr, 6, 6, edge_p)
        # pass 2: falling and fallen dominoes, from the bottom row up (each rests on the one in front)
        gold_cf = skia.ColorFilters.Blend(col((255, 206, 120)), skia.BlendMode.kModulate)
        for r_ in range(r1, r0 - 1, -1):
            y = self.by(r_)
            for c_ in range(c0, c1 + 1):
                tf_ = self.t_fall[r_][c_]
                if t < tf_:
                    continue
                u = ramp(t, tf_, self.FALL)
                f = math.sin(0.5 * math.pi * u * u)          # gravity: slow at first, then down
                land = bump(t, tf_ + self.FALL, 0.02, 0.35)
                x = self.cx(c_)
                ln = dl * f
                y_top = y - th / 2
                rr = skia.Rect.MakeLTRB(x - dw / 2, y_top, x + dw / 2, y_top + max(th, ln))
                shp.setAlphaf(0.6 * a)
                c.drawImageRect(sh_img, rr.makeOffset(SX * 0.5 * (0.4 + f), SY * 0.4 * (0.3 + f)).makeOutset(8, 10),
                                SAMPLING, shp)
                a_, b_ = self.pair[r_][c_]
                img = tex(res, f"dom_{a_}{b_}", 128)
                p = skia.Paint()
                p.setAlphaf(a)
                if self.gold[r_][c_]:
                    p.setColorFilter(gold_cf)
                if self.flip[r_][c_]:
                    c.save()
                    c.translate(x, rr.centerY())
                    c.scale(1, -1)
                    c.translate(-x, -rr.centerY())
                c.drawImageRect(img, rr, SAMPLING, p)
                if self.flip[r_][c_]:
                    c.restore()
                if f < 0.999:                                  # the face still tilted away from the lamps: darker
                    c.drawRoundRect(rr, 8, 8, paint((40, 28, 16), 0.55 * (1 - f) * a))
                    er = skia.Rect.MakeLTRB(x - dw / 2, rr.bottom(), x + dw / 2, rr.bottom() + th * (1 - f))
                    c.drawRect(er, paint((236, 228, 206), a))
                if land > 0.01:
                    fp = paint((255, 240, 200) if self.gold[r_][c_] else (255, 255, 245), 0.55 * land * a)
                    fp.setBlendMode(skia.BlendMode.kPlus)
                    c.drawRoundRect(rr, 8, 8, fp)


# ------------------------------------------------------------------ bars
class Bars(It):
    """Painted bars on the floor (ILLUSTRATION): bars [(value, t_grow)] grow up from the base line to scale (unit px per
    $1); hi = (t, from_value, i) lights the top part of bar i (above from_value) in bright gold."""
    z = 46

    def __init__(self, x0, base, bw, pitch, vals, unit, hi=None, colors=None):
        super().__init__(-5.0, None, None, True)
        self.x0, self.base, self.bw, self.pitch, self.vals, self.unit, self.hi = x0, base, bw, pitch, list(vals), unit, hi
        self.colors = colors or [BLUE] * len(vals)

    def bx(self, i):
        return self.x0 + i * self.pitch

    def top(self, i):
        return self.base - self.vals[i][0] * self.unit

    def bounds(self, res):
        hmax = max(v for v, _ in self.vals) * self.unit
        return skia.Rect.MakeLTRB(self.x0 - 400, self.base - hmax - 600, self.bx(len(self.vals) - 1) + self.bw + 400,
                                  self.base + 600)

    def cues(self):
        return [("slide", tk, 0.1, {}) for _, tk in self.vals]

    def draw(self, c, res, t):
        c.drawLine(self.x0 - 120, self.base, self.bx(len(self.vals) - 1) + self.bw + 120, self.base,
                   paint(WHITE, 0.9, stroke=40.0))
        for i, (v, tk) in enumerate(self.vals):
            if t < tk:
                gp = paint(MUTE, 0.5, stroke=10.0)
                gp.setPathEffect(skia.DashPathEffect.Make([40.0, 28.0], 0.0))
                c.drawRect(skia.Rect.MakeLTRB(self.bx(i), self.base - 140, self.bx(i) + self.bw, self.base - 30), gp)
                continue
            e = ease_out_cubic(ramp(t, tk, 0.32))
            hh = v * self.unit * e
            r = skia.Rect.MakeLTRB(self.bx(i), self.base - hh, self.bx(i) + self.bw, self.base - 20)
            c.drawRect(r.makeOffset(SX, SY), paint(SHADOW, 0.35, blur=20))
            c.drawRect(r, paint(self.colors[i], 0.95))
            c.drawRect(r.makeInset(-14, -14), paint(WHITE, 0.92, stroke=28.0))
            if self.hi and self.hi[2] == i and t >= self.hi[0]:
                k = ease_out_cubic(ramp(t, self.hi[0], 0.3))
                y_from = self.base - self.hi[1] * self.unit
                hr = skia.Rect.MakeLTRB(self.bx(i), self.base - hh, self.bx(i) + self.bw, y_from)
                c.drawRect(hr, paint(GOLD, 0.97 * k))
                gp = paint(GOLD, 0.5 * k * (0.6 + 0.4 * bump(t, self.hi[0], 0.05, 0.8)), blur=60)
                gp.setBlendMode(skia.BlendMode.kPlus)
                c.drawRect(hr, gp)
                c.drawRect(hr.makeInset(-14, -14), paint(WHITE, 0.92 * k, stroke=28.0))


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
        c.save(); c.resetMatrix()
        if self.top:
            y0, y1 = Hh * (self.y + self.soft / 2), Hh * (self.y - self.soft / 2)
            r = skia.Rect.MakeLTRB(0, 0, W, y0)
        else:
            y0, y1 = Hh * (self.y - self.soft / 2), Hh * (self.y + self.soft / 2)
            r = skia.Rect.MakeLTRB(0, y0, W, Hh)
        c.saveLayer(r, None)
        if not self.top:
            c.drawRect(r, paint(BG, 1.0))
            c.save(); c.clipRect(r); c.setMatrix(m)
            floor_base(c, res, res.view)
            c.restore()
            c.drawRect(r, lin(0, y0, 0, Hh, [(12, 7, 3, 214), (10, 6, 3, 232), (6, 4, 2, 244)], [0.0, 0.3, 1.0]))
        else:
            c.drawRect(r, lin(0, 0, 0, y0, [(8, 5, 2, 190), (12, 7, 3, 100)]))
        mk = lin(0, y0, 0, y1, [(0, 0, 0, 0), (0, 0, 0, 255)])
        mk.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(skia.Rect.MakeLTRB(0, min(y0, y1), W, max(y0, y1)), mk)
        c.restore()
        c.restore()


class Disclaimer(Item):
    """The fixed lines just under the scene, all film long."""
    z = 97

    def __init__(self, lines, frac_y=0.684, size_frac=0.0152, gap=0.023):
        super().__init__(-5.0, None, None, False)
        self.lines, self.fy, self.fs, self.gap = lines, frac_y, size_frac, gap

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, Hh = size.width(), size.height()
        c.save(); c.resetMatrix()
        fs = min([Hh * self.fs] + [fit(s, 0.78 * W, "note", 0.0) for s in self.lines])
        for i, s in enumerate(self.lines):
            x, y = 0.465 * W, Hh * (self.fy + i * self.gap)
            dtext(c, res, s, x, y, fs, "note", paint((0, 0, 0), 0.6, blur=fs * 0.25), 0.0, "center")
            dtext(c, res, s, x, y, fs, "note", paint((240, 232, 218), 0.95), 0.0, "center")
        c.restore()


# ------------------------------------------------------------------ the film
def build_film(doc):
    global DUR
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    DUR = dur
    BOARD.make()
    look = dict(board="charcoal.png", bg=BG, grade=(1.03, 1.0, 0.96), grain=0.02, glow=0.16, vignette=0.42,
                curve=0.10, dim=DIM)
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
    t1_five, t1_dollars, t1_thirty = W(1, "Five"), W(1, "dollars"), W(1, "thirty")
    t2_only, t2_five, t2_twenty = W(2, "only"), W(2, "five"), W(2, "twenty")
    t3_one, t3_penny, t3_doubled, t3_every = W(3, "one"), W(3, "penny"), W(3, "doubled"), W(3, "every")
    t4_one, t4_cent, t4_ten, t4_five = W(4, "one"), W(4, "cent"), W(4, "ten"), W(4, "five")
    t5_twenty, t5_pile, t5_domino = W(5, "twenty's"), W(5, "pile"), W(5, "domino")
    t6_thirty, t6_one, t6_twenty, t6_them = W(6, "thirty"), W(6, "one"), W(6, "twenty-four"), W(6, "them")
    t7_25, t7_just, t7_row = W(7, "twenty-five"), W(7, "just"), W(7, "row")
    t8_29, t8_half, t8_floor = W(8, "twenty-nine"), W(8, "half"), W(8, "floor")
    t9_last, t9_doubles, t9_again = W(9, "last"), W(9, "doubles"), W(9, "again")
    t10_half, t10_97, t10_five = W(10, "Half"), W(10, "ninety-seven"), W(10, "five")
    t11_real, t11_doesnt, t11_daily = W(11, "Real"), W(11, "doesn't"), W(11, "daily")
    t12_seven, t12_doubles, t12_ten, t12_years = W(12, "seven"), W(12, "doubles"), W(12, "ten"), W(12, "years")
    t13_biggest, t13_decades = W(13, "biggest"), W(13, "decades")
    t14_end, t14_stopping, t14_most = W(14, "end"), W(14, "stopping"), W(14, "most", 1)
    t15_quit, t15_miss = W(15, "Quit"), W(15, "miss")

    # ============================================================ the world
    board = Floor()
    film.items[film.items.index(film.board)] = board
    film.board = board
    KEY = (FX0 - 260.0, FY0 - 1650.0, FX0 + 3200.0 + 260.0, FY0 + 3500.0)
    add(CourtPaint(KEY))
    add(Gloss())
    clusters = {}

    # ============================================================ A HOOK (frame 0; lines 1-2; the loop)
    q_size = min(640.0, fit(F.Q_TXT[0], 3300.0, "fig", 0.02))
    big30 = min(780.0, fit(F.D30_BIG, 3250.0, "fig", 0.01))
    big20 = 560.0
    D20_Y = 1010.0
    QY = -2620.0
    hook_rows = [
        dict(text=F.Q_TXT[0], dy=QY, size=q_size, font="fig", kind="white", track=0.02),
        dict(text=F.Q_TXT[1], dy=QY + q_size * 0.98, size=q_size, font="fig", kind="gold", track=0.02),
        dict(text=F.KICK, dy=-1180.0, size=210.0, font="labb", kind="cream", track=0.08),
        dict(text=F.D30_LBL, dy=-800.0, size=230.0, font="var", kind="gold", track=0.06),
        dict(text=F.D30_BIG, dy=-800.0 + big30 * 1.0, size=big30, font="fig", kind="gold", track=0.01),
        dict(text=F.D20_LBL, dy=380.0, size=200.0, font="var", kind="white", track=0.06),
        dict(text=F.D20_BIG, dy=D20_Y, size=big20, font="fig", kind="white", track=0.01),
        dict(text=F.HOOK_SRC, dy=1330.0, size=150.0, font="note", kind="cream", track=0.04, max_w=3200.0),
    ]
    add(Words(X1, 0.0, hook_rows, w=3500.0, h=4600.0))
    kick_w = mw(F.KICK, 210.0, "labb", 0.08)
    add(Pennies([(X1 - kick_w / 2 - 150.0, -1180.0 - 72.0, -5.0, 0)], r=62.0))       # the penny beside the kicker
    add(Flash(X1, -800.0 + big30 * 1.0, F.D30_BIG, big30, (t1_five - 0.03,), rgb=(255, 210, 120)))
    # line 2: a yellow court-paint ring round DAY 20's figure
    w20 = mw(F.D20_BIG, big20, "fig", 0.01)
    y20 = D20_Y - big20 * 0.36
    t_leaveA = L(3) + 0.4
    add(Pen([("o", X1, y20, w20 / 2 + 230.0, big20 * 0.57)], t2_five - 0.1, dur=0.45, width=34.0, t_out=t_leaveA))
    bA = (X1 - 1750.0, QY - q_size * 0.85 - 80.0, X1 + 1750.0, 1420.0)
    clusters["A"] = bA

    # ============================================================ B THE PENNY (lines 3-4)
    BH_Y = 2950.0                                           # heading baseline
    CL_Y = 3350.0                                           # top of the day clusters
    shapes = [(1, 1), (2, 1), (2, 2), (4, 2), (4, 4)]
    cw = [s[0] * PP for s in shapes]
    gapc = 330.0
    totw = sum(cw) + gapc * (len(cw) - 1)
    cx0 = X1 - totw / 2
    land = [t3_one - 0.15, t3_doubled - 0.05, t3_doubled + 0.13, t3_every - 0.02, t3_every + 0.16]
    coins, cl_cx = [], []
    xx = cx0
    rng = np.random.default_rng(31)
    for k, (nc, nr) in enumerate(shapes):
        cl_cx.append(xx + cw[k] / 2)
        for j in range(nr):
            for i in range(nc):
                coins.append((xx + PP / 2 + i * PP + rng.uniform(-5, 5), CL_Y + PP / 2 + j * PP + rng.uniform(-5, 5),
                              land[k] + 0.025 * (j * nc + i), int(rng.integers(0, 3))))
        xx += cw[k] + gapc
    add(Pennies(coins))
    p1x, p1y = coins[0][0], coins[0][1]
    lab_t = [t3_doubled + 0.1] + [t3_every + 0.2 + 0.06 * k for k in range(4)]    # labels land once the camera is wide
    add(Words(X1, 0.0, [
        dict(text=F.PEN_HEAD, dy=BH_Y, size=250.0, font="labb", kind="white", track=0.05, max_w=3200.0,
             t=E(3) - 0.15),
    ] + [dict(text=v, dy=CL_Y + 4 * PP + 330.0, size=240.0, font="fig", kind="gold", dx=cl_cx[k] - X1, t=lab_t[k])
         for k, (_, v) in enumerate(F.PEN_DAYS)]
      + [dict(text=d, dy=CL_Y + 4 * PP + 520.0, size=150.0, font="labb", kind="cream", track=0.06, dx=cl_cx[k] - X1,
              t=lab_t[k]) for k, (d, _) in enumerate(F.PEN_DAYS)], w=3400.0, h=1600.0))
    # line 4: a ring round the day-1 penny ("one cent"), then day 10's 512 pennies to scale
    add(Pen([("o", p1x, p1y, 120.0, 120.0)], t4_one - 0.05, dur=0.3, width=22.0, t_out=E(4) + 0.6))
    D10_Y = 4720.0                                          # DAY 10 heading baseline
    BL_TOP = 4900.0
    bl_x0 = X1 - F.PEN_COLS * PP / 2
    t_bl0 = t4_ten - 0.12
    block = []
    for j in range(F.PEN_ROWS):
        for i in range(F.PEN_COLS):
            block.append((bl_x0 + PP / 2 + i * PP + rng.uniform(-4, 4), BL_TOP + PP / 2 + j * PP + rng.uniform(-4, 4),
                          t_bl0 + 0.045 * j + 0.004 * i, int(rng.integers(0, 3))))
    add(Pennies(block, sound=False))
    film.cue("pop", t_bl0, 0.1)
    add(Words(X1, 0.0, [
        dict(text=F.D10_LBL + "  ·  " + F.D10_BIG, dy=D10_Y, size=360.0, font="fig", kind="gold", track=0.02,
             t=t4_ten - 0.03, ph=True),
        dict(text=F.D10_SUB, dy=BL_TOP + F.PEN_ROWS * PP + 260.0, size=220.0, font="labb", kind="white", track=0.05,
             t=t4_five + 0.05),
    ], w=3400.0, h=2600.0))
    bB3 = (X1 - 1750.0, CL_Y - 950.0, X1 + 1750.0, CL_Y + 4 * PP + 620.0)          # line 3: the clusters
    bB4 = (X1 - 1750.0, CL_Y - 950.0, X1 + 1750.0, BL_TOP + F.PEN_ROWS * PP + 360.0)  # line 4: with the block
    clusters["B"] = bB4

    # ============================================================ C THE FLOOR OF DOMINOES (lines 5-10)
    R, Cn = F.ROWS, F.COLS
    t_up = [[0.0] * Cn for _ in range(R)]
    t_fall = [[1e9] * Cn for _ in range(R)]
    gold = [[r_ >= R // 2 for _ in range(Cn)] for r_ in range(R)]
    t_up0 = L(6) + 0.2
    for r_ in range(R):
        for c_ in range(Cn):
            t_up[r_][c_] = t_up0 + 0.8 * r_ / (R - 1) + 0.003 * c_
    t_up[0][0] = L(5) - 0.45                                # day 20's domino stands alone first
    t_fall[0][0] = t5_domino - 0.05
    # days 21-25: the rest of row 0 in doubling bursts (1, 2, 4, 8, 16 more), done as 'twenty-five' is said
    d_start = t6_them - 0.05
    d_step = max(0.1, (t7_25 - 0.4 - d_start) / 4.0)
    falls = {20: [t_fall[0][0]]}
    for k, d in enumerate(range(21, 26)):
        lo, hi = F.FALLEN[d - 1], F.FALLEN[d]
        td = d_start + k * d_step
        falls[d] = []
        for i, c_ in enumerate(range(lo, hi)):
            t_fall[0][c_] = td + 0.012 * i
            falls[d].append(t_fall[0][c_])
    # days 26-29: rows 1, 2-3, 4-7, 8-15, in waves, done as 'twenty-nine' is said
    w_start = E(7) - 0.12
    w_step = 0.1
    for k, d in enumerate(range(26, 30)):
        lo, hi = F.FALLEN[d - 1] // Cn, F.FALLEN[d] // Cn
        td = w_start + k * w_step
        falls[d] = []
        for r_ in range(lo, hi):
            for c_ in range(Cn):
                t_fall[r_][c_] = td + 0.02 * (r_ - lo) + 0.002 * c_
                falls[d].append(t_fall[r_][c_])
    # day 30: the whole lower half in one wave on 'doubles'
    t30 = t9_doubles - 0.1
    falls[30] = []
    for r_ in range(R // 2, R):
        for c_ in range(Cn):
            t_fall[r_][c_] = t30 + 0.034 * (r_ - R // 2) + 0.0035 * abs(c_ - Cn / 2)
            falls[30].append(t_fall[r_][c_])
    t30_end = max(falls[30]) + Dominoes.FALL
    dom = add(Dominoes(FX0, FY0, Cn, R, t_up, t_fall, gold))
    fr = dom.rect()
    # headings: the scale key (line 5) and the field (line 6), left-aligned over the field
    HR1 = FY0 - 1080.0
    HR2 = FY0 - 360.0
    r1_size = min(300.0, fit(F.DOM_LBL + " " + F.DOM_EQ, 3150.0, "fig", 0.02))
    n1024 = 560.0
    add(Words(FX0, 0.0, [
        dict(text=F.DOM_LBL + " " + F.DOM_EQ, dy=HR1, size=r1_size, font="fig", kind="white", track=0.02,
             align="left", t=t6_one + 0.25),
        dict(text=F.FIELD_BIG, dy=HR2, size=n1024, font="fig", kind="gold", track=0.02, align="left",
             t=t6_one - 0.03),
        dict(text=F.FIELD_TXT, dy=HR2, size=300.0, font="fig", kind="white", track=0.03, align="left",
             dx=mw(F.FIELD_BIG, n1024, "fig", 0.02) + 90.0, t=t6_one + 0.12),
        dict(text=F.FIELD_SUB, dy=FY0 - 140.0, size=140.0, font="note", kind="cream", track=0.05, align="left",
             max_w=3150.0, t=t6_twenty + 0.25),
    ], w=3400.0, h=1600.0))
    # line 5: close on the one domino: its own label beside it (gone before the field stands up), a ring as it falls
    d0x, d0y = dom.cx(0), dom.by(0) + 50.0
    lx5 = FX0 + 240.0
    l5_rows = [
        dict(text=F.DOM_LBL, dy=FY0 - 70.0, size=250.0, font="fig", kind="white", track=0.03, align="left",
             t=L(5) - 0.2),
        dict(text=F.DOM5_EQ, dy=FY0 + 300.0, size=300.0, font="fig", kind="gold", track=0.02, align="left",
             t=t5_twenty - 0.03, ph=True),
        dict(text=F.DOM5_SUB, dy=FY0 + 500.0, size=140.0, font="labb", kind="cream", track=0.06, align="left",
             t=t5_pile),
    ]
    add(Words(lx5, 0.0, l5_rows, t_out=L(6) - 0.05, w=3400.0, h=1200.0))
    l5w = max(mw(r_["text"], r_["size"], r_["font"], r_["track"]) for r_ in l5_rows)
    add(Pen([("o", d0x, d0y, 130.0, 150.0)], t5_domino + 0.05, dur=0.3, width=20.0, t_out=t6_them))
    # lines 7-9: readout plates on the field, each where the floor still stands
    PW = 3000.0
    fx_c = FX0 + Cn * PITCH / 2

    def readout(d, y, t_in, t_out, big):
        lbl, val, pct, _ = F.READ[d]
        return add(Plate(fx_c, y, PW, 640.0, [
            dict(text=f"{lbl}  ·  {val}", dy=300.0, size=big, font="fig", kind="pgold", track=0.02, max_w=PW - 260.0),
            dict(text=pct, dy=520.0, size=170.0, font="labb", kind="pwhite", track=0.08),
        ], t_in, t_out))

    end25 = max(falls[25]) + Dominoes.FALL                 # a readout never lands before its row is down
    end29 = max(falls[29]) + Dominoes.FALL
    t_p25 = max(t7_25 - 0.03, end25 + 0.03)
    t_p29 = max(t8_29 - 0.03, end29 + 0.03)
    film._readouts = dict(t7_25=t7_25, end25=end25, t_p25=t_p25, t8_29=t8_29, end29=end29, t_p29=t_p29,
                          t30_end=t30_end, t9_again=t9_again)
    readout(25, FY0 + 620.0, t_p25, w_start - 0.1, 300.0)
    readout(29, FY0 + 2300.0, t_p29, t9_doubles - 0.25, 300.0)
    add(Pen([("m", FX0 - 40.0, FY0 + 16 * PITCH - 30.0), ("l", FX0 + Cn * PITCH + 40.0, FY0 + 16 * PITCH - 30.0)],
            t8_half - 0.05, dur=0.3, width=30.0, t_out=t9_doubles - 0.2))
    readout(30, FY0 + 1560.0, t30_end + 0.02, L(10) + 0.05, 340.0)
    # line 10: the day-30 half alone, then everything after day 25
    add(Plate(fx_c, FY0 + 16 * PITCH + 820.0, 2700.0, 560.0, [
        dict(text=F.S_LAST, dy=380.0, size=330.0, font="fig", kind="pgold", track=0.03, max_w=2400.0)],
        t10_half - 0.03, t15_quit))
    box5 = (FX0 - 30.0, FY0 + PITCH - 40.0, FX0 + Cn * PITCH + 30.0, fr.bottom() + 10.0)
    add(Pen([("m", box5[0], box5[1]), ("l", box5[2], box5[1]), ("l", box5[2], box5[3]), ("l", box5[0], box5[3]),
             ("l", box5[0], box5[1])], t10_97 - 0.25, dur=0.4, width=26.0, t_out=t15_quit))
    add(Plate(fx_c, FY0 + 6 * PITCH + 380.0, 2700.0, 780.0, [
        dict(text=F.S_LAST5, dy=380.0, size=330.0, font="fig", kind="pwhite", track=0.03, max_w=2400.0),
        dict(text=F.S_REST, dy=640.0, size=170.0, font="labb", kind="pmute", track=0.05, max_w=2400.0, t=t10_five)],
        t10_97 - 0.03, t15_quit, border=WHITE))
    add(Words(FX0, 0.0, [dict(text=F.CALC_SRC, dy=fr.bottom() + 230.0, size=140.0, font="note", kind="cream",
                              track=0.05, align="left", t=t10_half)], w=3400.0, h=500.0))
    bC5 = (FX0 - 200.0, FY0 - 560.0, lx5 + l5w + 120.0, FY0 + 760.0)
    bC = (X2 - 1750.0, HR1 - 420.0, X2 + 1750.0, fr.bottom() + 330.0)
    clusters["C"] = bC

    # ============================================================ D REAL MONEY + RULE OF 72 (lines 11-12)
    D_TOP = -2250.0
    strike_size = 640.0
    add(Words(X2, 0.0, [
        dict(text=F.REAL_HEAD, dy=D_TOP + 420.0, size=270.0, font="var", kind="white", track=0.06, t=t11_real - 0.1),
        dict(text=F.REAL_STRIKE, dy=D_TOP + 420.0 + 780.0, size=strike_size, font="fig", kind="gold", track=0.02,
             t=t11_real - 0.1),
    ], w=3400.0, h=1600.0))
    sw_ = mw(F.REAL_STRIKE, strike_size, "fig", 0.02)
    sy_ = D_TOP + 420.0 + 780.0 - strike_size * 0.36
    add(Pen([("m", X2 - sw_ / 2 - 120.0, sy_ + 60.0), ("l", X2 + sw_ / 2 + 120.0, sy_ - 60.0)], t11_doesnt - 0.05,
            dur=0.25, rgb=RED, width=60.0, line=WHITE))
    PN_TOP, PN_H, PN_W = D_TOP + 1650.0, 2500.0, 3300.0
    panel = skia.Rect.MakeXYWH(X2 - PN_W / 2, PN_TOP, PN_W, PN_H)

    class Panel(It):
        z = -94

        def bounds(self, res):
            return panel.makeOutset(200, 200)

        def draw(self, c, res, t):
            c.drawRect(panel, paint(BLUE, 0.94))
            c.drawRect(panel.makeOutset(50, 50), paint(WHITE, 0.9, stroke=90.0))
    add(Panel(-5.0, None, None, False))
    add(Words(X2, 0.0, [
        dict(text=F.R72_HEAD, dy=PN_TOP + 420.0, size=250.0, font="var", kind="pwhite", track=0.06),
        dict(text=F.R72_RATE, dy=PN_TOP + 1080.0, size=560.0, font="fig", kind="gold", track=0.02, t=t12_seven - 0.03,
             ph=True),
        dict(text=F.R72_EQ, dy=PN_TOP + 1650.0, size=420.0, font="fig", kind="white", track=0.02, max_w=3000.0,
             t=t12_ten - 0.03, ph=True),
        dict(text=F.R72_EXACT, dy=PN_TOP + 1980.0, size=150.0, font="note", kind="pwhite", track=0.04, max_w=3000.0,
             t=t12_years),
        dict(text=F.R72_SRC, dy=PN_TOP + 2260.0, size=140.0, font="note", kind="pmute", track=0.06, max_w=3000.0),
    ], w=3400.0, h=2600.0))
    bD11 = (X2 - 1750.0, D_TOP, X2 + 1750.0, D_TOP + 1500.0)
    bD12 = (X2 - 1750.0, D_TOP, X2 + 1750.0, PN_TOP + PN_H + 120.0)
    clusters["D"] = bD12

    # ============================================================ E THE BARS (lines 13-14)
    BY = -3850.0                                           # base line
    HMAX = 2450.0
    unit = HMAX / F.BAL[-1]
    bw, bp = 430.0, 640.0
    bx0 = X2 - (4 * bp + bw) / 2
    g_t = [t13_biggest - 0.4 + k * max(0.2, (t13_decades - 0.25 - (t13_biggest - 0.4)) / 4) for k in range(5)]
    bars = add(Bars(bx0, BY, bw, bp, list(zip(F.BAL, g_t)), unit, hi=(t14_end - 0.05, F.BAL[3], 4),
                    colors=[BLUE] * 4 + [(46, 98, 196)]))
    BHD = BY - HMAX - 760.0
    rows_e = [
        dict(text=F.BARS_HEAD, dy=BHD, size=330.0, font="fig", kind="white", track=0.03, t=L(13) - 0.15),
        dict(text=F.BARS_NOTE, dy=BHD + 240.0, size=140.0, font="note", kind="cream", track=0.06, t=L(13) - 0.15),
    ]
    for i in range(5):
        vs = min(230.0, fit(F.BAR_VAL[i], bp - 40.0, "fig", 0.01))
        rows_e.append(dict(text=F.BAR_VAL[i], dy=bars.top(i) - 70.0, size=vs, font="fig",
                           kind="gold" if i == 4 else "white", track=0.01, dx=bars.bx(i) + bw / 2 - X2,
                           t=g_t[i] + 0.3))
        rows_e.append(dict(text=F.BAR_LBL[i], dy=BY + 230.0, size=160.0, font="labb", kind="cream", track=0.05,
                           dx=bars.bx(i) + bw / 2 - X2, t=g_t[i]))
    l10x = bars.bx(4) - 110.0
    rows_e += [
        dict(text=F.LAST10_TXT, dy=BY - HMAX + 380.0, size=250.0, font="labb", kind="gold", track=0.03, align="right",
             dx=l10x - X2, t=t14_end - 0.03),
        dict(text=F.LAST10_SUB, dy=BY - HMAX + 640.0, size=200.0, font="labb", kind="white", track=0.04, align="right",
             dx=l10x - X2, t=t14_end + 0.15),
    ]
    add(Words(X2, 0.0, rows_e, w=3400.0, h=3600.0))
    yb30 = BY - F.BAL[3] * unit
    yb40 = BY - F.BAL[4] * unit
    bkx = bars.bx(4) - 60.0
    add(Pen([("m", bkx + 40.0, yb40 + 10.0), ("l", bkx, yb40 + 10.0), ("l", bkx, yb30 - 10.0), ("l", bkx + 40.0,
             yb30 - 10.0)], t14_end + 0.05, dur=0.3, width=20.0, sound=False))
    bE = (X2 - 1750.0, BHD - 380.0, X2 + 1750.0, BY + 330.0)
    clusters["E"] = bE

    # ============================================================ camera
    z0 = frame(0.0, *bA, rot=-0.15, light=(X1, -900.0), k=0.98)
    frame(t1_thirty + 0.1, *sh(bA, 0.0, 30.0), rot=-0.1, k=0.995, light=(X1, -700.0))
    frame(t2_five + 0.15, *sh(bA, 0.0, 120.0), rot=-0.05, k=1.02, light=(X1, 300.0))
    frame(E(2) + 0.1, *sh(bA, 0.0, 150.0), rot=0.0, k=1.03, light=(X1, 400.0))
    # B: in on the single penny, then pull back as it doubles, then the block
    pb = (p1x - 300.0, p1y - 330.0, p1x + 300.0, p1y + 420.0)                 # close on the one penny
    frame(L(3) + 0.3, *pb, rot=0.15, light=(p1x, p1y), zmax=4.0, strength=0.5, radius=700.0)
    frame(t3_doubled + 0.02, *sh(pb, 30.0, 20.0), rot=0.1, k=0.94, light=(p1x + 80.0, p1y), zmax=4.0,
          strength=0.5, radius=800.0)
    frame(t3_every + 0.35, *bB3, rot=0.06, light=(X1, CL_Y + 400.0), anchor="top")
    frame(E(3) + 0.05, *sh(bB3, 0.0, 15.0), rot=0.05, k=1.005, light=(X1, CL_Y + 400.0), anchor="top")
    frame(t4_cent + 0.1, *sh(bB3, 0.0, 20.0), rot=0.02, k=1.01, light=(X1 - 400.0, CL_Y + 400.0), anchor="top")
    frame(t4_five + 0.2, *bB4, rot=-0.05, light=(X1, BL_TOP + 500.0))
    frame(E(4) + 0.3, *sh(bB4, 0.0, 30.0), rot=-0.03, k=1.015, light=(X1, BL_TOP + 500.0))
    # C: the one domino, the field standing up, the falls
    frame(L(5) + 0.35, *bC5, rot=-0.08, light=(FX0 + 600.0, FY0 + 100.0), zmax=2.4, radius=1300.0)
    frame(t5_domino + 0.2, *sh(bC5, 0.0, 20.0), rot=-0.05, k=1.03, light=(FX0 + 500.0, FY0 + 100.0), zmax=2.4,
          radius=1300.0)
    frame(t6_one + 0.1, *bC, rot=0.06, light=(X2, FY0 + 900.0), strength=0.34)
    frame(E(6) + 0.05, *sh(bC, 0.0, 20.0), rot=0.05, k=1.01, light=(X2, FY0 + 900.0), strength=0.34)
    bC7 = (X2 - 1750.0, HR1 - 420.0, X2 + 1750.0, FY0 + 1700.0)
    frame(t7_25 + 0.1, *bC7, rot=0.04, light=(X2, FY0 + 200.0), strength=0.36, anchor="top")
    frame(E(7) + 0.05, *sh(bC7, 0.0, 30.0), rot=0.02, k=1.015, light=(X2, FY0 + 300.0), strength=0.36, anchor="top")
    frame(t8_29 + 0.15, *bC, rot=-0.04, light=(X2, FY0 + 1200.0), strength=0.32)
    frame(t9_doubles - 0.15, *sh(bC, 0.0, 20.0), rot=-0.02, k=1.01, light=(X2, FY0 + 1700.0), strength=0.3)
    frame(t30_end + 0.1, *sh(bC, 0.0, 30.0), rot=0.03, k=1.0, light=(X2, FY0 + 1700.0), strength=0.3)
    frame(E(10) + 0.05, *sh(bC, 0.0, 50.0), rot=0.05, k=1.02, light=(X2, FY0 + 1600.0), strength=0.3)
    # D: up the court to REAL MONEY and the Rule of 72
    frame(L(11) + 0.4, *bD11, rot=-0.08, light=(X2, D_TOP + 900.0), zmax=1.15, anchor="top")
    frame(E(11) + 0.05, *sh(bD11, 0.0, 30.0), rot=-0.05, k=1.02, light=(X2, D_TOP + 900.0), zmax=1.15, anchor="top")
    frame(t12_seven + 0.2, *bD12, rot=0.05, light=(X2, PN_TOP + 1000.0))
    frame(E(12) + 0.05, *sh(bD12, 0.0, 30.0), rot=0.03, k=1.02, light=(X2, PN_TOP + 1300.0))
    # E: the bars; the last 10 years
    frame(L(13) + 0.35, *bE, rot=-0.06, light=(X2, BY - 1200.0))
    frame(E(13) + 0.05, *sh(bE, 0.0, 30.0), rot=-0.03, k=1.015, light=(X2, BY - 1300.0))
    frame(t14_end + 0.25, *sh(bE, 80.0, 20.0), rot=0.02, k=1.03, light=(X2 + 500.0, BY - 1700.0))
    frame(E(14) + 0.02, *sh(bE, 80.0, 40.0), rot=0.04, k=1.045, light=(X2 + 500.0, BY - 1700.0))
    frame(W(15, "and") - 0.12, *sh(bE, 80.0, 50.0), rot=0.05, k=1.05, light=(X2 + 500.0, BY - 1700.0))
    t_A = t15_miss + 0.05                                  # back on the hook as '... and you miss' is said
    frame(t_A, *bA, rot=-0.15, light=(X1, -900.0), k=0.98)

    def wob(t):
        hx = 7 * math.sin(t * 0.83 + 1.3) + 4 * math.sin(t * 1.71 + 0.2) + 2.5 * math.sin(t * 3.3)
        hy = 6 * math.sin(t * 0.67 + 2.1) + 3.5 * math.sin(t * 1.93 + 1.1) + 2 * math.sin(t * 2.9 + 0.5)
        hr = 0.12 * math.sin(t * 0.51 + 0.4) + 0.05 * math.sin(t * 1.37)
        return hx, hy, hr
    k0 = [k for k in film.cam_keys if k[0] == 0.0][0]
    w0 = wob(0.0)
    n0 = int(math.ceil((dur - 0.5) * 30))
    hold = [n / 30 for n in range(n0, int(math.floor(dur * 30)) + 1)] + [dur]
    assert L(15) + 0.4 < t_A < hold[0] - 0.3, ("no room for the loop", L(15), t_A, hold[0])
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

    add(Warm())
    add(Band(0.652, False))
    add(Band(0.058, True, soft=0.016))
    add(Disclaimer([F.SOURCES_TXT, F.DISCLAIMER_TXT]))

    # ============================================================ sound
    film.cue("impact", t1_five - 0.02, 0.08)
    film.cue("impact", t4_ten - 0.02, 0.05)
    film.cue("impact", t6_one - 0.02, 0.06)
    film.cue("boom", t30 + 0.05, 0.12)
    film.cue("impact", t10_97 - 0.02, 0.05)
    film.cue("impact", t12_ten - 0.02, 0.05)
    film.cue("impact", t14_end - 0.02, 0.05)
    film._swell = t30 - 0.8
    film._hits_sound = dict(falls=falls, coins=sorted({round(cn[2], 3) for cn in coins}),
                            block=[t_bl0 + 0.045 * j for j in range(F.PEN_ROWS)], stand=(t_up0, t_up0 + 0.95),
                            bars=g_t, t30=t30, t30_end=t30_end)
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
        if x["type"] in ("slide", "tick", "pencil", "ticks", "marker", "click", "stamp", "drop"):
            g = min(g, 0.12)
        if x["type"] not in ("whoosh", "boom", "riser") and any(-0.15 <= x["t"] - s0 <= 0.3 for s0 in starts if s0 > 0.5):
            g = min(g, 0.06)
        if x["type"] in ("slide", "tick", "pencil", "click", "shimmer", "ticks", "marker", "pop", "drop", "snip") and \
                any(a_ - 0.05 <= x["t"] <= b_ for a_, b_ in spans):
            g = min(g, 0.05)
        film.sfx.append(dict(x, gain=round(g, 3)))
    film._z0 = z0
    film._clusters = clusters
    film._hits = dict(t0=0.0, l1=t1_thirty + 0.3, l2=E(2) - 0.1, l3=E(3) - 0.1, l4=E(4) - 0.1, l5=E(5) - 0.05,
                      l6=E(6) - 0.05, l7=E(7) - 0.05, l8=E(8) - 0.1, l9=E(9) - 0.05, l10=E(10) - 0.1,
                      l11=E(11) - 0.1, l12=E(12) - 0.1, l13=E(13) - 0.05, l14=E(14) - 0.1, l15=E(15) - 0.3,
                      loop=t_A, end=dur - 0.03)
    film._timing_report = T.report()
    return film
