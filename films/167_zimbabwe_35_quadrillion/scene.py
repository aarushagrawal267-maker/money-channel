"""167: ZIMBABWE'S $100 TRILLION NOTE: HYPERINFLATION EXPLAINED.  Vertical Short (1080x1920) on this film's own world,
THE INSPECTION TABLE: the long steel sheet-inspection table of a banknote works at night, seen from above under cold
tube lights (brushed gunmetal, oily sheen, dried ink smudges). On it: cream proof sheets in red numbering ink, uncut
sheets of freshly printed notes, white inspection cards, numbered price tickets, a RECREATION of the Z$100 trillion note
(drawn in code, quoting only its real text), a reading loupe, a perforating punch's holes, a red rubber stamp, a bank
conversion slip and one uncut press sheet of 350 notes. Every figure comes from facts.py and lands whole on its spoken
word (never a rolling number).

  TRUE SCALE  Z$35 QUADRILLION, the hook number, as 350 Z$100 trillion notes (face value) on one press sheet, 14 x 25,
              every tile one note; the doubling price as tickets whose height is the price (100 .. 1,600); savings as
              bars that halve each time prices double.
  Layout (x right, y down, world px):
      A   HOOK      question on the steel + the proof sheet Z$35 QUADRILLION = US$1    (x 0, y -3100..1500)   1-2, 13
      B   2008      uncut sheets dropping on a stack (3); the 24.7 HOURS card + dial (4);
                    the price tickets (5)                                             (x 0, y 1500..11000)   3-5
      C   NOTE      the Z$100 trillion note, the loupe, 14 ZEROS, 2009 tag, holes, stamp (x 5800, y 7500..11300) 6-8
      D   RATE      the bank slip (9); the 350-note press sheet (10)                   (x 5800, y -100..7300) 9-10
      E   LESSON    savings bars (11); the 2% card (12)                               (x 5800, y -7200..-1200) 11-12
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
BG = (24, 28, 30)
DIM = (8, 10, 11)                 # the spotlight dims towards the dark hall
PAPER = (240, 235, 220)           # cream security paper
CARD = (246, 246, 241)            # white inspection card
SLIPC = (236, 240, 232)           # the bank slip (pale green-grey)
TICKET = (250, 236, 170)          # price tickets (manila yellow)
RED = (192, 30, 36)               # numbering ink
RED_LT = (255, 92, 80)            # red on steel
GREEN = (20, 116, 70)             # dollar green on paper
GREEN_LT = (96, 214, 146)         # green on steel
TEAL = BOARD.N_TEAL
PRINT = (30, 36, 40)              # printed type on paper
GREY = (98, 104, 108)
WHITE = (236, 241, 240)           # type on steel
MUTE = (150, 162, 166)
GREASE = (214, 40, 36)            # the inspector's red grease pencil
SHADOW = (4, 6, 7)

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.085, 0.632
LEFT_F, RIGHT_F = 0.068, 0.865
SX, SY = 22.0, 46.0               # the tubes are overhead, a little behind: shadows fall down, slightly right

DUR = 41.0
X1, X2 = 0.0, 5800.0              # the two columns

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


def char_x(text, size, font, i, track=0.0, x0=0.0):
    """x of the left edge and the centre of character i of text drawn left-aligned at x0."""
    a = x0 + mw(text[:i], size, font, track) + (track * size if i else 0.0)
    return a, a + mw(text[i], size, font) / 2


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


def shade(rgb, k):
    return tuple(max(0, min(255, int(v * k))) for v in rgb)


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


def paper_fill(c, res, r, rgb, seed, fibres=True):
    c.drawRect(r, paint(rgb, 1.0))
    lp_ = skia.Paint()
    lp_.setBlendMode(skia.BlendMode.kMultiply)
    c.save()
    c.clipRect(r)
    c.saveLayer(r, lp_)                                   # tiles overlap in the layer, then multiply once (no seams)
    tile_rect(c, tex(res, "paper", 512), r, BOARD.PAPER_W, None, ox=seed * 211.0, oy=seed * 137.0, pad=2.0)
    c.restore()
    if fibres:
        fp = skia.Paint()
        fp.setAlphaf(0.55)
        tile_rect(c, tex(res, "fibres", 512), r, BOARD.FIBRE_W, fp, ox=seed * 97.0, oy=seed * 61.0, pad=0.0)
    c.restore()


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


# ------------------------------------------------------------------ the table and its light
def table_base(c, res, v):
    c.drawRect(v, paint(BG, 1.0))
    tile_rect(c, tex(res, "steel", 1024), v, BOARD.STEEL_W, None, pad=2.5 / max(1e-6, res.screen_scale))


class Table(Item):
    """The board: brushed steel edge to edge."""
    z = -100

    def __init__(self):
        super().__init__(-5.0, None, None, False)

    def draw(self, c, res, t):
        table_base(c, res, res.view)


class Tubes(Item):
    """The tube lights' reflection on the brushed steel: long soft horizontal streaks (anisotropic sheen), cool white,
    one under each tube (every TUBE_PITCH world px down the hall), added over the steel only (under the paper)."""
    z = -90
    TUBE_PITCH = 4300.0

    def __init__(self):
        super().__init__(-5.0, None, None, False)

    def draw(self, c, res, t):
        v = res.view
        k0 = math.floor(v.top() / self.TUBE_PITCH) - 1
        k1 = math.ceil(v.bottom() / self.TUBE_PITCH) + 1
        for k in range(k0, k1 + 1):
            y = k * self.TUBE_PITCH + 900.0
            for (xc, w, a) in ((X1, 5200.0, 34), (X2, 5200.0, 34)):
                p = lin(0, y - 520, 0, y + 520, [(200, 225, 235, 0), (200, 225, 235, a), (200, 225, 235, 0)])
                p.setBlendMode(skia.BlendMode.kPlus)
                c.save()
                c.clipRect(skia.Rect.MakeLTRB(xc - w, y - 520, xc + w, y + 520))
                c.drawRect(skia.Rect.MakeLTRB(xc - w, y - 520, xc + w, y + 520), p)
                c.restore()
                p2 = lin(0, y - 90, 0, y + 90, [(230, 245, 250, 0), (230, 245, 250, 26), (230, 245, 250, 0)])
                p2.setBlendMode(skia.BlendMode.kPlus)
                c.drawRect(skia.Rect.MakeLTRB(xc - w, y - 90, xc + w, y + 90), p2)


class Cool(Item):
    """A cool grade over everything in the hall: pools of tube light down each column, the gaps between darker."""
    z = 88

    def __init__(self):
        super().__init__(-5.0, None, None, False)

    def draw(self, c, res, t):
        v = res.view
        lp_ = skia.Paint()
        lp_.setBlendMode(skia.BlendMode.kMultiply)
        c.saveLayer(v, lp_)
        c.drawRect(v, paint((206, 214, 218), 1.0))
        for xc in (X1, X2):
            p = lin(xc - 3400, 0, xc + 3400, 0, [(206, 214, 218), (255, 255, 255), (255, 255, 255), (206, 214, 218)],
                    [0.0, 0.32, 0.68, 1.0])
            c.drawRect(skia.Rect.MakeLTRB(xc - 3400, v.top(), xc + 3400, v.bottom()), p)
        c.restore()


# ------------------------------------------------------------------ type
KIND_RGB = {"print": PRINT, "grey": GREY, "red": RED, "green": GREEN, "white": WHITE, "mute": MUTE, "grease": GREASE,
            "redlt": RED_LT, "greenlt": GREEN_LT, "teal": TEAL}
ON_STEEL = {"white", "mute", "redlt", "greenlt"}


def draw_row(c, res, row, x, y, a, t):
    """One line of type. kind: print / grey / red / green (on paper), white / mute / redlt / greenlt (on steel), grease
    (pencil). t (lands): before it, ph=True draws a dashed blank where the figure goes; never a rolling number.
    wipe: written left to right (grease pencil words only; a row with a figure always lands whole)."""
    text, size, font = row["text"], row["size"], row.get("font", "lab")
    if row.get("wipe") and any(ch.isdigit() for ch in text):
        row = dict(row, wipe=None)                         # a figure is never half-written: it lands whole
    track = row.get("track", 0.02)
    align = row.get("align", "left")
    if row.get("max_w"):
        size = min(size, fit(text, row["max_w"], font, track))
    kind = row.get("kind", "print")
    rgb = row.get("rgb") or KIND_RGB.get(kind, PRINT)
    tl = row.get("t")
    w = mw(text, size, font, track)
    x0 = x - w / 2 if align == "center" else x - w if align == "right" else x
    capH = mcap(font, size)
    if tl is not None and t < tl:
        if row.get("ph"):
            gp = paint(MUTE if kind in ON_STEEL else (70, 64, 70), 0.45 * a, stroke=max(4.0, size * 0.03))
            gp.setPathEffect(skia.DashPathEffect.Make([size * 0.16, size * 0.10], 0.0))
            c.drawLine(x0, y + size * 0.04, x0 + w, y + size * 0.04, gp)
        return
    u = 1.0 if tl is None else ease_out_cubic(ramp(t, tl, 0.13))
    if row.get("t_off") is not None:
        u *= 1 - ramp(t, row["t_off"], 0.3)
    aa = a * (1.0 if row.get("wipe") else u)
    if aa <= 0.01:
        return
    s = size if row.get("wipe") else size * (1 + 0.06 * (1 - u))
    yy = y + (s - size) * 0.2
    clipped = False
    if row.get("wipe") and tl is not None:                 # written left to right
        k = ease_in_out(ramp(t, tl, row["wipe"]))
        if k < 1.0:
            c.save()
            c.clipRect(skia.Rect.MakeLTRB(x0 - s * 0.2, yy - capH * 1.8, x0 - s * 0.1 + (w + s * 0.3) * k, yy + s * 0.6))
            clipped = True
    if kind in ON_STEEL:                                   # light type on steel: a soft dark halo
        dtext(c, res, text, x, yy + s * 0.03, s, font, paint((0, 0, 0), 0.55 * aa, blur=max(3.0, s * 0.05)), track, align)
    if row.get("glow"):
        gp = paint(rgb, 0.4 * aa * row["glow"], blur=max(4.0, s * 0.06))
        dtext(c, res, text, x, yy, s, font, gp, track, align)
    if font == "pen":                                      # grease pencil: a waxy, slightly heavier stroke
        sp = paint(rgb, 0.9 * aa, stroke=max(2.0, s * 0.02))
        sp.setStrokeJoin(skia.Paint.kRound_Join)
        dtext(c, res, text, x, yy, s, font, sp, track, align)
    dtext(c, res, text, x, yy, s, font, paint(rgb, 0.97 * aa), track, align)
    if clipped:
        c.restore()


def row_span(row, x, sub, nth=0):
    """x range of the substring `sub` inside a row drawn at x (for brackets and rings)."""
    text, size, font = row["text"], row["size"], row.get("font", "lab")
    track = row.get("track", 0.02)
    if row.get("max_w"):
        size = min(size, fit(text, row["max_w"], font, track))
    w = mw(text, size, font, track)
    align = row.get("align", "center")
    x0 = x - w / 2 if align == "center" else x - w if align == "right" else x
    i = -1
    for _ in range(nth + 1):
        i = text.index(sub, i + 1)
    a = x0 + mw(text[:i], size, font, track) + (track * size if i else 0.0)
    return a, a + mw(sub, size, font, track), size


class Words(It):
    """Rows of type. (x, y) = the anchor; rows: dict(text, dy, size, font, kind, t, ph, max_w, dx, align, t_off,
    wipe, glow)."""
    z = 50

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
    """A grease-pencil (or printed) stroke drawn on along a path: underline, ring, bracket, arrow, tick. segs: path
    builders (('m', x, y), ('l', x, y), ('c', x1, y1, x2, y2, x, y), ('o', cx, cy, rx, ry) ring)."""
    z = 55

    def __init__(self, segs, t_in, dur=0.35, rgb=GREASE, width=24.0, t_out=None, away=None, sound=True, alpha=0.92,
                 head=0.0, z=None):
        super().__init__(t_in, t_out, z, sound)
        self.dur, self.rgb, self.width, self.away, self.alpha, self.head = dur, rgb, width, away, alpha, head
        self.path = skia.Path()
        for s in segs:
            if s[0] == "m":
                self.path.moveTo(s[1], s[2])
            elif s[0] == "l":
                self.path.lineTo(s[1], s[2])
            elif s[0] == "c":
                self.path.cubicTo(*s[1:])
            elif s[0] == "o":                             # a hand-drawn ring: a little over one turn, slightly tilted
                cx, cy, rx, ry = s[1:]
                n = 48
                for i in range(n + 7):
                    a_ = -2.6 + 2 * math.pi * i / n
                    wob = 1 + 0.03 * math.sin(3 * a_ + 0.7) + 0.02 * i / n
                    px, py = cx + rx * wob * math.cos(a_), cy + ry * wob * math.sin(a_) - 0.04 * ry * math.cos(a_)
                    (self.path.moveTo if i == 0 else self.path.lineTo)(px, py)
        self.L = skia.PathMeasure(self.path, False).getLength()

    def bounds(self, res):
        return self.path.computeTightBounds().makeOutset(260, 260)

    def cues(self):
        return [("pencil", self.t_in, 0.12, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        a = self.fade(t) * (1.0 if self.t_in <= -1 else (1.0 if t >= self.t_in else 0.0))
        k = 1.0 if self.t_in <= -1 else ease_in_out(ramp(t, self.t_in, self.dur))
        if a <= 0.01 or k <= 0:
            return
        seg = skia.Path()
        pm = skia.PathMeasure(self.path, False)
        pm.getSegment(0, self.L * k, seg, True)
        p = paint(self.rgb, self.alpha * a, stroke=self.width)
        p.setStrokeCap(skia.Paint.kRound_Cap)
        p.setStrokeJoin(skia.Paint.kRound_Join)
        c.drawPath(seg, p)
        if self.head and k >= 0.999:                       # an arrowhead at the end
            pos, tan = pm.getPosTan(self.L)
            ang = math.atan2(tan.y(), tan.x())
            hp = skia.Path()
            for s_ in (1, -1):
                hp.moveTo(pos.x(), pos.y())
                hp.lineTo(pos.x() - self.head * math.cos(ang - s_ * 0.5), pos.y() - self.head * math.sin(ang - s_ * 0.5))
            c.drawPath(hp, p)


class Flash(It):
    """A brief bright flare over a figure already on screen."""
    z = 57

    def __init__(self, x, y, text, size, times, rgb=(255, 150, 130), font="fig", track=0.0, z=None):
        super().__init__(-5.0, None, z, False)
        self.x, self.y, self.text, self.size, self.times, self.rgb, self.font, self.track = x, y, text, size, times, \
            rgb, font, track

    def bounds(self, res):
        w = mw(self.text, self.size, self.font, self.track)
        return skia.Rect.MakeLTRB(self.x - w / 2 - 300, self.y - self.size, self.x + w / 2 + 300, self.y + 300)

    def draw(self, c, res, t):
        k = max([bump(t, tt, 0.06, 0.7) for tt in self.times] + [0.0])
        if k <= 0.01:
            return
        p = paint(self.rgb, 0.5 * k, blur=self.size * 0.07)
        p.setBlendMode(skia.BlendMode.kPlus)
        dtext(c, res, self.text, self.x, self.y, self.size, self.font, p, self.track, "center")


# ------------------------------------------------------------------ paper on the table
class Sheet(It):
    """A sheet lying on the table: (x, y) = centre. Drops in (a little high, then flat). rows as Words, drawn on the
    paper (dy from the sheet's top, dx from its centre; align left/right count from the edges). guill: (rgb, alpha) a
    guilloche field printed faintly over the paper; border: a printed frame inset."""
    z = 40

    def __init__(self, x, y, w, h, rgb, rows=(), t_in=-5.0, rot=0.0, seed=1, away=None, t_out=None, sound=True,
                 guill=None, border=None, fibres=True, z=None):
        super().__init__(t_in, t_out, z, sound)
        self.x, self.y, self.w, self.h, self.rgb, self.rows, self.rot = x, y, w, h, rgb, list(rows), rot
        self.seed, self.away, self.guill, self.border, self.fibres = seed, away, guill, border, fibres

    def bounds(self, res):
        r = max(self.w, self.h) / 2 + 400
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def cues(self):
        return [("pop", self.t_in, 0.2, {})] if self.t_in > 0 else []

    def to_world(self, dx, dy):
        """Paper coords (dx from centre, dy from top) -> world."""
        a = math.radians(self.rot)
        px, py = dx, dy - self.h / 2
        return self.x + px * math.cos(a) - py * math.sin(a), self.y + px * math.sin(a) + py * math.cos(a)

    def extra(self, c, res, t):
        pass

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.12)
        if a <= 0.01:
            return
        e = 1.0 if self.t_in <= -1.0 else ease_out_cubic(ramp(t, self.t_in, 0.26))
        sc = 1.0 + 0.08 * (1 - e)
        w, h = self.w, self.h
        c.save()
        c.translate(self.x, self.y - 60 * (1 - e))
        c.rotate(self.rot + 2.5 * (1 - e))
        c.scale(sc, sc)
        r = skia.Rect.MakeLTRB(-w / 2, -h / 2, w / 2, h / 2)
        off = 1 + 1.6 * (1 - e)
        soft_shadow(c, res, r.makeOffset(SX * off, SY * off), 0.9 * a)
        c.saveLayer(r.makeOutset(8, 8), alpha_layer(a))
        paper_fill(c, res, r, self.rgb, self.seed, self.fibres)
        if self.guill:
            rgb_, ga = self.guill
            gp = skia.Paint()
            gp.setColorFilter(skia.ColorFilters.Blend(col(rgb_), skia.BlendMode.kSrcIn))
            gp.setAlphaf(ga)
            c.save(); c.clipRect(r.makeInset(40, 40))
            tile_rect(c, tex(res, "guill", 1024), r, BOARD.GUILL_W, gp, ox=self.seed * 53.0, oy=self.seed * 29.0, pad=0.0)
            c.restore()
        c.drawRect(r, lin(-w / 2, -h / 2, w / 2, h / 2, [(255, 255, 255, 26), (0, 0, 0, 0), (0, 0, 0, 22)], [0.0, 0.5, 1.0]))
        c.drawRect(r, paint((0, 0, 0), 0.16, stroke=4.0))
        if self.border:
            brgb, inset = self.border
            c.drawRect(r.makeInset(inset, inset), paint(brgb, 0.55, stroke=8.0))
            c.drawRect(r.makeInset(inset + 26, inset + 26), paint(brgb, 0.35, stroke=3.0))
        self.extra(c, res, t)
        for row in self.rows:
            x = row.get("dx", 0.0)
            if row.get("align") == "left":
                x = -w / 2 + row.get("dx", 220.0)
            elif row.get("align") == "right":
                x = w / 2 - row.get("dx", 220.0)
            draw_row(c, res, dict(row, align=row.get("align", "center")), x, -h / 2 + row["dy"], 1.0, t)
        c.restore()
        c.restore()


def draw_note(c, res, x0, y0, w, small=False):
    """The Z$100 trillion note RECREATION at (x0, y0) (top-left), w wide: printed background + its real text."""
    h = w / BOARD.NOTE_AR
    r = skia.Rect.MakeXYWH(x0, y0, w, h)
    if small:
        c.drawImageRect(tex(res, "note_s", 640), r, SAMPLING, None)
        return r
    c.drawImageRect(tex(res, "note_bg", 2048), r, SAMPLING, None)
    for (txt, fx, fy, fs, font, rgba, anchor) in BOARD.note_layout(w, h):
        align = {"m": "center", "l": "left", "r": "right"}[anchor[0]]
        dtext(c, res, txt, x0 + fx, y0 + fy, fs, font, paint(rgba[:3], rgba[3] / 255.0), 0.0, align)
    return r


def note_fig_zeros(w):
    """World offsets (from the note's top-left) of the centres of the 14 zeros of the big figure, and its baseline."""
    h = w / BOARD.NOTE_AR
    lay = BOARD.note_layout(w, h)
    txt, fx, fy, fs, font, _, _ = [l_ for l_ in lay if l_[0] == F.NOTE_FIG and l_[6] == "ms"][0]
    tw = mw(txt, fs, font)
    x0 = fx - tw / 2
    xs = [char_x(txt, fs, font, i, 0.0, x0)[1] for i, ch in enumerate(txt) if ch == "0"]
    return xs, fy, fs


class Note(It):
    """The Z$100 trillion note RECREATION lying on the table (unrotated): drops in at t_in. loupe: (t0, t1, x_from,
    x_to, y, r, mag) a reading loupe sliding along the figure, magnifying it; holes: (t0, dt, y, n) a row of perforating
    punch holes cancelling it, left to right."""
    z = 42

    def __init__(self, x, y, w, t_in, loupe=None, holes=None, ticks=None):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.w = x, y, w
        self.h = w / BOARD.NOTE_AR
        self.loupe, self.holes, self.ticks = loupe, holes, ticks

    def face(self, c, res, t, x0, y0):
        """The note and the inspector's grease-pencil ticks over its zeros. ticks: (times, xs, y, t_off)."""
        draw_note(c, res, x0, y0, self.w)
        if self.ticks:
            times, xs, ty, t_off = self.ticks
            k_off = 1 - ramp(t, t_off, 0.3)
            for tk, zx in zip(times, xs):
                if t < tk or k_off <= 0.01:
                    continue
                u = ease_out_cubic(ramp(t, tk, 0.08))
                p = paint(GREASE, 0.92 * k_off, stroke=20.0)
                p.setStrokeCap(skia.Paint.kRound_Cap)
                c.drawLine(zx - 24, ty, zx - 24 + 56 * u, ty - 95 * u, p)

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w / 2 - 600, self.y - self.h / 2 - 600, self.w + 1200, self.h + 1200)

    def cues(self):
        cs = [("slide", self.t_in, 0.2, {})]
        if self.holes:
            t0, dt, _, n = self.holes
            cs += [("click", t0 + k * dt, 0.12, {}) for k in range(0, n, 3)]
        return cs

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.10)
        if a <= 0.01:
            return
        e = 1.0 if self.t_in <= -1.0 else ease_out_cubic(ramp(t, self.t_in, 0.30))
        x0, y0 = self.x - self.w / 2, self.y - self.h / 2
        c.save()
        c.translate(self.x + 900 * (1 - e), self.y - 140 * (1 - e))   # slides in from the right
        c.rotate(-3.0 * (1 - e))
        c.translate(-self.x, -self.y)
        r = skia.Rect.MakeXYWH(x0, y0, self.w, self.h)
        soft_shadow(c, res, r.makeOffset(SX * 1.2, SY * 1.2), 0.9 * a, grow=0.08)
        c.saveLayer(r.makeOutset(10, 10), alpha_layer(a))
        self.face(c, res, t, x0, y0)
        c.drawRect(r, paint((0, 0, 0), 0.25, stroke=4.0))
        if self.holes:                                    # perforations: the steel shows through
            t0, dt, hy, n = self.holes
            for k in range(n):
                tk = t0 + k * dt
                if t < tk:
                    break
                u = ease_out_cubic(ramp(t, tk, 0.06))
                hx = x0 + self.w * (0.05 + 0.90 * k / (n - 1))
                rr = 46.0 * u
                hp = skia.Paint(AntiAlias=True)
                hp.setBlendMode(skia.BlendMode.kClear)
                c.drawCircle(hx, y0 + hy, rr, hp)
                c.drawCircle(hx, y0 + hy, rr + 5, paint((120, 110, 90), 0.5, stroke=6.0))
        c.restore()
        if self.holes:                                    # what shows through the holes: the dark steel
            t0, dt, hy, n = self.holes
            for k in range(n):
                tk = t0 + k * dt
                if t < tk:
                    break
                u = ease_out_cubic(ramp(t, tk, 0.06))
                hx = x0 + self.w * (0.05 + 0.90 * k / (n - 1))
                c.save()
                pth = skia.Path(); pth.addCircle(hx, y0 + hy, 46.0 * u)
                c.clipPath(pth, True)
                table_base(c, res, skia.Rect.MakeXYWH(hx - 60, y0 + hy - 60, 120, 120))
                c.drawCircle(hx + 8, y0 + hy + 12, 46.0, paint((0, 0, 0), 0.5, blur=8))
                c.restore()
        if self.loupe:
            self.draw_loupe(c, res, t, x0, y0, a)
        c.restore()

    def draw_loupe(self, c, res, t, x0, y0, a):
        t0, t1, xa, xb, ly, lr, mag = self.loupe
        if t < t0 - 0.35 or t > t1 + 0.6:
            return
        k_in = ease_out_cubic(ramp(t, t0 - 0.35, 0.35)) * (1 - ease_in_out(ramp(t, t1 + 0.15, 0.4)))
        if k_in <= 0.01:
            return
        u = ease_in_out(ramp(t, t0, t1 - t0))
        lx = xa + (xb - xa) * u
        lyy = ly + 260 * (1 - k_in)
        # the loupe's shadow on the note
        c.drawCircle(lx + 60, lyy + 110, lr * 1.05, paint((0, 0, 0), 0.35 * k_in, blur=60))
        c.save()
        pth = skia.Path(); pth.addCircle(lx, lyy, lr)
        c.clipPath(pth, True)
        c.translate(lx, lyy); c.scale(mag, mag); c.translate(-lx, -lyy)
        c.drawRect(skia.Rect.MakeXYWH(lx - lr, lyy - lr, 2 * lr, 2 * lr), paint(BG, 1.0))
        table_base(c, res, skia.Rect.MakeXYWH(lx - lr, lyy - lr, 2 * lr, 2 * lr))
        self.face(c, res, t, x0, y0)
        c.restore()
        # glass: a cool tint, a highlight arc, the dark rim and handle stub
        c.drawCircle(lx, lyy, lr, paint((200, 230, 240), 0.06 * k_in))
        hp = paint((255, 255, 255), 0.35 * k_in, stroke=lr * 0.08)
        c.drawArc(skia.Rect.MakeXYWH(lx - lr * 0.8, lyy - lr * 0.8, lr * 1.6, lr * 1.6), 200, 60, False, hp)
        c.drawCircle(lx, lyy, lr + 26, paint((18, 20, 22), 0.95 * k_in, stroke=56.0))
        c.drawCircle(lx, lyy, lr + 26, paint((120, 130, 136), 0.5 * k_in, stroke=8.0))
        hx, hy = lx + (lr + 40) * math.cos(0.75), lyy + (lr + 40) * math.sin(0.75)
        hp2 = paint((18, 20, 22), 0.95 * k_in, stroke=110.0)
        hp2.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawLine(hx, hy, hx + 420 * math.cos(0.75), hy + 420 * math.sin(0.75), hp2)


class NewSheets(It):
    """Uncut sheets of freshly printed notes (4 x 4 note tiles on cream paper) slapping down one on another: line 3's
    printing. times: when each lands."""
    z = 38

    def __init__(self, x, y, w, times, t_out=None):
        super().__init__(min(times), t_out, None, True)
        self.x, self.y, self.w, self.times = x, y, w, list(times)
        self.h = w * 0.72
        rng = np.random.default_rng(1670)
        self.offs = [(rng.uniform(-120, 120), rng.uniform(-90, 90), rng.uniform(-3.0, 3.0)) for _ in self.times]

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, 2 * self.w, 2 * self.h)

    def cues(self):
        return [("drop", tk, 0.22, {}) for tk in self.times]

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        cols, rows = 4, 4
        mx, my = 90.0, 90.0
        tw = (self.w - 2 * mx - (cols - 1) * 26) / cols
        th = tw / BOARD.NOTE_AR
        h = 2 * my + rows * th + (rows - 1) * 26
        for k, tk in enumerate(self.times):
            if t < tk - 0.18:
                break
            e = ease_out_cubic(ramp(t, tk - 0.18, 0.18))
            ox, oy, rot = self.offs[k]
            c.save()
            c.translate(self.x + ox, self.y + oy - 500 * (1 - e))
            c.rotate(rot + 6 * (1 - e))
            sc = 1 + 0.25 * (1 - e)
            c.scale(sc, sc)
            r = skia.Rect.MakeLTRB(-self.w / 2, -h / 2, self.w / 2, h / 2)
            soft_shadow(c, res, r.makeOffset(SX * (1 + 3 * (1 - e)), SY * (1 + 3 * (1 - e))), 0.8 * a * (0.5 + 0.5 * e))
            c.saveLayer(r.makeOutset(6, 6), alpha_layer(a * min(1.0, e * 3)))
            paper_fill(c, res, r, PAPER, 11 + k)
            for i in range(cols):
                for j in range(rows):
                    draw_note(c, res, -self.w / 2 + mx + i * (tw + 26), -h / 2 + my + j * (th + 26), tw, small=True)
            c.drawRect(r, paint((0, 0, 0), 0.18, stroke=4.0))
            # registration marks in the margins (a press sheet's corner crosses)
            for (px, py) in ((-self.w / 2 + 45, -h / 2 + 45), (self.w / 2 - 45, -h / 2 + 45),
                             (-self.w / 2 + 45, h / 2 - 45), (self.w / 2 - 45, h / 2 - 45)):
                c.drawLine(px - 26, py, px + 26, py, paint(PRINT, 0.6, stroke=4.0))
                c.drawLine(px, py - 26, px, py + 26, paint(PRINT, 0.6, stroke=4.0))
                c.drawCircle(px, py, 14, paint(PRINT, 0.6, stroke=3.0))
            c.restore()
            c.restore()

    def height(self):
        cols, rows = 4, 4
        tw = (self.w - 180 - (cols - 1) * 26) / cols
        return 180 + rows * tw / BOARD.NOTE_AR + (rows - 1) * 26


class Dial(It):
    """A 24-hour dial printed on the card: 24 ticks; on t0 a red arc sweeps one full turn and 0.7 hour more (24.7 h),
    the overlap riding just outside the ring; ×2 lands in the middle when it closes."""
    z = 48

    def __init__(self, x, y, r, t0, dur, frac, t_x2):
        super().__init__(-5.0, None, None, True)
        self.x, self.y, self.r, self.t0, self.dur, self.frac, self.t_x2 = x, y, r, t0, dur, frac, t_x2

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.r - 400, self.y - self.r - 400, 2 * self.r + 800, 2 * self.r + 800)

    def cues(self):
        return [("ticks", self.t0, 0.10, {})]

    def draw(self, c, res, t):
        x, y, r = self.x, self.y, self.r
        c.drawCircle(x, y, r, paint(PRINT, 0.75, stroke=10.0))
        for k in range(24):
            ang = -math.pi / 2 + 2 * math.pi * k / 24
            l0 = r * (0.84 if k % 6 else 0.76)
            c.drawLine(x + l0 * math.cos(ang), y + l0 * math.sin(ang), x + r * 0.96 * math.cos(ang),
                       y + r * 0.96 * math.sin(ang), paint(PRINT, 0.7, stroke=10.0 if k % 6 == 0 else 6.0))
        for k, lb in ((0, "0"), (6, "6"), (12, "12"), (18, "18")):
            ang = -math.pi / 2 + 2 * math.pi * k / 24
            dtext(c, res, lb, x + r * 0.60 * math.cos(ang), y + r * 0.60 * math.sin(ang) + r * 0.06, r * 0.16, "lab",
                  paint(GREY, 0.9), 0.0, "center")
        u = ease_in_out(ramp(t, self.t0, self.dur))
        if u > 0:
            sweep = 360.0 * self.frac * u
            p = paint(RED, 0.9, stroke=r * 0.13)
            p.setStrokeCap(skia.Paint.kButt_Cap)
            first = min(360.0, sweep)
            c.drawArc(skia.Rect.MakeXYWH(x - r * 1.12, y - r * 1.12, r * 2.24, r * 2.24), -90, first, False, p)
            if sweep > 360.0:                              # the extra 0.7 h, just outside the ring
                p2 = paint(RED, 0.95, stroke=r * 0.10)
                p2.setStrokeCap(skia.Paint.kButt_Cap)
                c.drawArc(skia.Rect.MakeXYWH(x - r * 1.30, y - r * 1.30, r * 2.60, r * 2.60), -90, sweep - 360.0, False, p2)
            ang = math.radians(-90 + sweep)                # the hand
            hp = paint(PRINT, 0.9, stroke=r * 0.05)
            c.drawLine(x, y, x + r * 0.70 * math.cos(ang), y + r * 0.70 * math.sin(ang), hp)
        c.drawCircle(x, y, r * 0.06, paint(PRINT, 0.9))
        if t >= self.t_x2:
            k = ease_out_cubic(ramp(t, self.t_x2, 0.14))
            s = r * 0.62 * (1 + 0.12 * (1 - k))
            c.drawCircle(x, y, r * 0.42, paint(CARD, 0.92 * k))
            dtext(c, res, "×2", x, y + s * 0.36, s, "fig", paint(RED, k), 0.0, "center")


class Tickets(It):
    """Numbered price tickets standing on a line (ILLUSTRATION): each ticket's height IS its price (unit px per 1).
    tags: [(day, price, t_land)]. Each pops up from the line on its time; the price above it, the day under the line."""
    z = 46

    def __init__(self, x, base, tags, unit=1.4, w=520.0, gap=140.0, t_in=-5.0, away=None):
        super().__init__(t_in, None, None, True)
        self.x, self.base, self.tags, self.unit, self.tw, self.gap, self.away = x, base, list(tags), unit, w, gap, away

    def tx(self, i):
        n = len(self.tags)
        tot = n * self.tw + (n - 1) * self.gap
        return self.x - tot / 2 + i * (self.tw + self.gap)

    def top(self, i):
        return self.base - self.tags[i][1] * self.unit

    def bounds(self, res):
        hmax = max(p for _, p, _ in self.tags) * self.unit
        return skia.Rect.MakeLTRB(self.tx(0) - 400, self.base - hmax - 900, self.tx(len(self.tags) - 1) + self.tw + 400,
                                  self.base + 700)

    def cues(self):
        return [("pop", tk, 0.16, {}) for _, _, tk in self.tags]

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        # the line they stand on
        c.drawLine(self.tx(0) - 120, self.base, self.tx(len(self.tags) - 1) + self.tw + 120, self.base,
                   paint(MUTE, 0.7 * a, stroke=10.0))
        for i, (day, price, tk) in enumerate(self.tags):
            x0 = self.tx(i)
            if t < tk:
                gp = paint(MUTE, 0.45 * a, stroke=8.0)
                gp.setPathEffect(skia.DashPathEffect.Make([40.0, 28.0], 0.0))
                c.drawLine(x0 + 40, self.base + 30, x0 + self.tw - 40, self.base + 30, gp)
                continue
            e = ease_out_cubic(ramp(t, tk, 0.22))
            hh = price * self.unit * e
            r = skia.Rect.MakeLTRB(x0, self.base - hh, x0 + self.tw, self.base)
            soft_shadow(c, res, r.makeOffset(SX, SY * 0.6), 0.7 * a)
            c.save()
            c.saveLayer(r.makeOutset(4, 4), alpha_layer(a))
            paper_fill(c, res, r, TICKET, 21 + i, fibres=False)
            c.drawRect(r, paint((120, 96, 40), 0.5, stroke=4.0))
            if hh > 170:                                    # a punched hole near the top, a perforated stub line
                c.drawCircle(x0 + self.tw / 2, self.base - hh + 70, 22, paint(BG, 0.9))
                dp = paint((120, 96, 40), 0.55, stroke=4.0)
                dp.setPathEffect(skia.DashPathEffect.Make([16.0, 12.0], 0.0))
                c.drawLine(x0 + 20, self.base - hh + 130, x0 + self.tw - 20, self.base - hh + 130, dp)
            c.restore()
            c.restore()
            if e > 0.6:
                k = ease_out_cubic(ramp(t, tk + 0.06, 0.12))
                dtext(c, res, f"{price:,}", x0 + self.tw / 2, self.base - hh - 70, 300 * (1 + 0.08 * (1 - k)), "fig",
                      paint((0, 0, 0), 0.5 * a * k, blur=10), 0.0, "center")
                dtext(c, res, f"{price:,}", x0 + self.tw / 2, self.base - hh - 70, 300 * (1 + 0.08 * (1 - k)), "fig",
                      paint(WHITE, a * k), 0.0, "center")
                dtext(c, res, day, x0 + self.tw / 2, self.base + 230, 190, "labb", paint(MUTE, a * k), 0.06, "center")


class RectStamp(It):
    """A rectangular rubber-stamp impression in red ink (double frame), thumped down at t_in, slightly rotated."""
    z = 60

    def __init__(self, x, y, w, h, top, bot, t_in, rot=-8.0):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.w, self.h, self.top, self.bot, self.rot = x, y, w, h, top, bot, rot
        rng = np.random.default_rng(15)
        self.specks = [(rng.uniform(-0.5, 0.5) * w, rng.uniform(-0.5, 0.5) * h, rng.uniform(5, 16)) for _ in range(150)]

    def bounds(self, res):
        r = max(self.w, self.h)
        return skia.Rect.MakeXYWH(self.x - r - 300, self.y - r - 300, 2 * r + 600, 2 * r + 600)

    def cues(self):
        return [("stamp", self.t_in, 0.35, {})]

    def shakes(self):
        return [(self.t_in, 10.0, 0.25)]

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        u = ease_out_cubic(ramp(t, self.t_in, 0.12))
        c.save()
        c.translate(self.x, self.y)
        c.rotate(self.rot)
        s = 1.0 + 0.12 * (1 - u)
        c.scale(s, s)
        w, h = self.w, self.h
        lay = skia.Paint()
        lay.setAlphaf(0.94 * u)
        c.saveLayer(skia.Rect.MakeXYWH(-w / 2 - 80, -h / 2 - 80, w + 160, h + 160), lay)
        c.drawRoundRect(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), 30, 30, paint((250, 236, 226), 0.55))
        c.drawRoundRect(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), 30, 30, paint(RED, 1.0, stroke=40.0))
        c.drawRoundRect(skia.Rect.MakeXYWH(-w / 2 + 70, -h / 2 + 70, w - 140, h - 140), 16, 16, paint(RED, 1.0, stroke=12.0))
        size = min(h * 0.46, fit(self.top, w - 260, "labb", 0.08))
        dtext(c, res, self.top, 0, -h * 0.02, size, "labb", paint(RED, 1.0), 0.08, "center")
        size2 = min(h * 0.26, fit(self.bot, w - 360, "labb", 0.3))
        dtext(c, res, self.bot, 0, h * 0.30, size2, "labb", paint(RED, 1.0), 0.3, "center")
        er = skia.Paint(AntiAlias=True)                    # the uneven ink: knock out specks
        er.setBlendMode(skia.BlendMode.kDstOut)
        er.setColor(col((0, 0, 0), 150))
        for (sx_, sy_, sr) in self.specks:
            c.drawCircle(sx_, sy_, sr, er)
        c.restore()
        c.restore()
        if u < 1:
            c.drawCircle(self.x, self.y, max(self.w, self.h) * 0.6, paint(RED, 0.10 * (1 - u), blur=60))


class Tag(It):
    """A green paper label with white type, dropped on the table: '2009: US DOLLARS'."""
    z = 58

    def __init__(self, text, x, y, size, t_in, rgb=(26, 122, 74), rot=-2.0):
        super().__init__(t_in, None, None, True)
        self.text, self.x, self.y, self.size, self.rgb, self.rot = text, x, y, size, rgb, rot

    def wh(self):
        return mw(self.text, self.size, "labb", 0.05) + self.size * 1.1, self.size * 1.5

    def bounds(self, res):
        w, h = self.wh()
        return skia.Rect.MakeXYWH(self.x - w / 2 - 400, self.y - h / 2 - 400, w + 800, h + 800)

    def cues(self):
        return [("pop", self.t_in, 0.2, {})]

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        e = ease_out_cubic(ramp(t, self.t_in, 0.2))
        w, h = self.wh()
        c.save()
        c.translate(self.x, self.y - 80 * (1 - e))
        c.rotate(self.rot + 4 * (1 - e))
        s = 1 + 0.1 * (1 - e)
        c.scale(s, s)
        r = skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h)
        soft_shadow(c, res, r.makeOffset(SX, SY), 0.8 * e)
        c.drawRoundRect(r, 24, 24, paint(self.rgb, e))
        c.drawRoundRect(r.makeInset(18, 18), 14, 14, paint((255, 255, 255), 0.4 * e, stroke=5.0))
        dtext(c, res, self.text, 0, self.size * 0.36, self.size, "labb", paint((250, 252, 248), e), 0.05, "center")
        c.restore()


class PressSheet(It):
    """THE TRUE-SCALE HERO: one uncut press sheet of cols x rows Z$100 trillion notes (the recreation, small) on cream
    paper. Rows print in from the top between t0 and t1 (a tick per row); every tile is one note."""
    z = 41

    def __init__(self, x, top, cols, rows, tw, gap, margin, t_in, t0, t1):
        super().__init__(t_in, None, None, True)
        self.x, self.top, self.cols, self.rows, self.tw, self.gap, self.m = x, top, cols, rows, tw, gap, margin
        self.th = tw / BOARD.NOTE_AR
        self.t0, self.t1 = t0, t1
        self.w = cols * tw + (cols - 1) * gap + 2 * margin
        self.h = rows * self.th + (rows - 1) * gap + 2 * margin

    def rect(self):
        return skia.Rect.MakeXYWH(self.x - self.w / 2, self.top, self.w, self.h)

    def bounds(self, res):
        return self.rect().makeOutset(500, 500)

    def row_t(self, j):
        return self.t0 + (self.t1 - self.t0) * j / max(1, self.rows - 1)

    def cues(self):
        return [("slide", self.t_in, 0.2, {})] + [("tick", self.row_t(j), 0.07, {}) for j in range(0, self.rows, 2)]

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.2)
        if a <= 0.01:
            return
        r = self.rect()
        soft_shadow(c, res, r.makeOffset(SX * 1.4, SY * 1.4), 0.9 * a, grow=0.05)
        c.saveLayer(r.makeOutset(8, 8), alpha_layer(a))
        paper_fill(c, res, r, PAPER, 77)
        c.drawRect(r, paint((0, 0, 0), 0.18, stroke=5.0))
        for j in range(self.rows):
            tj = self.row_t(j)
            if t < tj:
                break
            u = ease_out_cubic(ramp(t, tj, 0.16))
            y = r.top() + self.m + j * (self.th + self.gap)
            lp_ = alpha_layer(u)
            row_r = skia.Rect.MakeXYWH(r.left(), y - 4, r.width(), self.th + 8)
            c.saveLayer(row_r, lp_)
            for i in range(self.cols):
                draw_note(c, res, r.left() + self.m + i * (self.tw + self.gap), y, self.tw, small=True)
            c.restore()
            if u < 1:
                c.drawRect(row_r, paint((255, 255, 255), 0.5 * (1 - u)))
        # registration crosses and the colour bar in the margin
        for (px, py) in ((r.left() + self.m / 2, r.top() + self.m / 2), (r.right() - self.m / 2, r.top() + self.m / 2),
                         (r.left() + self.m / 2, r.bottom() - self.m / 2), (r.right() - self.m / 2, r.bottom() - self.m / 2)):
            c.drawLine(px - 22, py, px + 22, py, paint(PRINT, 0.6, stroke=4.0))
            c.drawLine(px, py - 22, px, py + 22, paint(PRINT, 0.6, stroke=4.0))
        c.restore()


class SaveBars(It):
    """Savings bars on the card (ILLUSTRATION): eight bars, each half the one before (what savings of 100 buy each
    time prices double); they land left to right, the percent above each; the last ones are slivers."""
    z = 47

    def __init__(self, x0, base, vals, labels, hmax, bw, gap, times, t_in=-5.0):
        super().__init__(t_in, None, None, True)
        self.x0, self.base, self.vals, self.labels, self.hmax, self.bw, self.gap, self.times = \
            x0, base, vals, labels, hmax, bw, gap, list(times)

    def bounds(self, res):
        n = len(self.vals)
        return skia.Rect.MakeLTRB(self.x0 - 300, self.base - self.hmax - 600, self.x0 + n * (self.bw + self.gap) + 300,
                                  self.base + 400)

    def cues(self):
        return [("tick", tk, 0.08, {}) for tk in self.times]

    def draw(self, c, res, t):
        c.drawLine(self.x0 - 60, self.base, self.x0 + len(self.vals) * (self.bw + self.gap) - self.gap + 60, self.base,
                   paint(PRINT, 0.7, stroke=8.0))
        for i, (v, lb, tk) in enumerate(zip(self.vals, self.labels, self.times)):
            x = self.x0 + i * (self.bw + self.gap)
            if t < tk:
                continue
            e = ease_out_cubic(ramp(t, tk, 0.18))
            hh = self.hmax * v / 100.0 * e
            rgb = GREEN if i == 0 else (mix_rgb(GREEN, RED, min(1.0, i / 4)))
            c.drawRect(skia.Rect.MakeLTRB(x, self.base - max(hh, 4.0), x + self.bw, self.base), paint(rgb, 0.92))
            k = ease_out_cubic(ramp(t, tk + 0.05, 0.12))
            size = 190 if i < 3 else 140
            dtext(c, res, lb, x + self.bw / 2, self.base - max(hh, 4.0) - 50, size, "fig", paint(rgb, k), 0.0, "center")


def mix_rgb(a, b, k):
    return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))


class CmpBars(It):
    """Two price bars to scale on the target card: 100 -> 102 (2% a year, the extra in green) and 100 -> 200 (a
    doubling, the extra in red). rows: [(y, extra_frac, rgb, t_base, t_extra)]; x0 + w = the price of 100."""
    z = 47

    def __init__(self, x0, w, h, rows):
        super().__init__(-5.0, None, None, True)
        self.x0, self.w, self.h, self.rows = x0, w, h, list(rows)

    def bounds(self, res):
        ys = [r[0] for r in self.rows]
        return skia.Rect.MakeLTRB(self.x0 - 300, min(ys) - 400, self.x0 + 2 * self.w + 400, max(ys) + self.h + 400)

    def cues(self):
        return [("slide", r[4], 0.1, {}) for r in self.rows]

    def draw(self, c, res, t):
        for (y, extra, rgb, tb, te) in self.rows:
            kb = ease_in_out(ramp(t, tb, 0.3))
            if kb <= 0:
                continue
            c.drawRect(skia.Rect.MakeXYWH(self.x0, y, self.w * kb, self.h), paint((150, 156, 160), 0.9))
            c.drawRect(skia.Rect.MakeXYWH(self.x0, y, self.w * kb, self.h), paint(PRINT, 0.6, stroke=4.0))
            ke = ease_out_cubic(ramp(t, te, 0.45))
            if ke > 0:
                r = skia.Rect.MakeXYWH(self.x0 + self.w, y, self.w * extra * ke, self.h)
                c.drawRect(r, paint(rgb, 0.95))


# ------------------------------------------------------------------ the frame's own bands
class Band(Item):
    """Bottom: from y down, the table in deep shade (opaque: nothing behind the captions). Top: a soft shade (the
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
            table_base(c, res, res.view)
            c.restore()
            c.drawRect(r, lin(0, y0, 0, Hh, [(6, 8, 9, 200), (5, 7, 8, 226), (3, 4, 5, 240)], [0.0, 0.3, 1.0]))
        else:
            c.drawRect(r, lin(0, 0, 0, y0, [(4, 5, 6, 190), (6, 8, 9, 100)]))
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
            dtext(c, res, s, x, y, fs, "note", paint((226, 232, 232), 0.95), 0.0, "center")
        c.restore()


# ------------------------------------------------------------------ the film
def build_film(doc):
    global DUR
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    DUR = dur
    BOARD.make()
    look = dict(board="charcoal.png", bg=BG, grade=(0.98, 1.0, 1.03), grain=0.02, glow=0.14, vignette=0.40,
                curve=0.10, dim=DIM)
    film = Film(dur, fps=30, look=look)
    kit.use_look("charcoal")
    film.fade_in, film.fade_out = 0.0, 0.0                       # the last frame IS the first frame
    film.room_tone = []
    add = film.add
    film._frames = []

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.40, zmax=1.4, radius=None):
        zw, zh = (RIGHT_F - LEFT_F) * FW / (x1 - x0), (BOT_F - TOP_F) * FH / (y1 - y0)
        z = min(zmax, zw, zh) * k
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
    t1_35, t1_quad, t1_dollar = W(1, "Thirty-five"), W(1, "quadrillion"), W(1, "dollar", 1)
    t2_how, t2_that, t2_value = W(2, "How"), W(2, "that"), W(2, "value")
    t3_zim, t3_cent, t3_print, t3_spend = W(3, "Zimbabwe's"), W(3, "central"), W(3, "printing"), W(3, "spending")
    t4_nov, t4_dbl, t4_24, t4_hours = W(4, "mid-November"), W(4, "doubled"), W(4, "twenty-four"), W(4, "hours")
    t5_one, t5_mon, t5_two, t5_tue = W(5, "One"), W(5, "Monday"), W(5, "two"), W(5, "Tuesday")
    t6_jan, t6_one, t6_note = W(6, "January"), W(6, "one"), W(6, "note")
    t7_one, t7_14, t7_zeros = W(7, "one"), W(7, "fourteen"), W(7, "zeros")
    t8_sw, t8_us, t8_twenty, t8_ret = W(8, "switched"), W(8, "US"), W(8, "twenty"), W(8, "retired")
    t9_bank, t9_35, t9_one = W(9, "Bank"), W(9, "thirty-five"), W(9, "one")
    t10_paper, t10_three, t10_notes = W(10, "paper"), W(10, "three"), W(10, "notes")
    t11_print, t11_wipes, t11_sav = W(11, "Printing"), W(11, "wipes"), W(11, "savings")
    t12_central, t12_steady, t12_two, t12_year = W(12, "central"), W(12, "steady"), W(12, "two"), W(12, "year")
    t12_aim, t12_low = W(12, "aim"), W(12, "low")
    t13_lose, t13_get = W(13, "Lose"), W(13, "get")

    # ============================================================ the world
    board = Table()
    film.items[film.items.index(film.board)] = board
    film.board = board
    add(Tubes())
    clusters = {}

    # ============================================================ A HOOK (frame 0; lines 1-2; the loop)
    q_size = min(560.0, fit(F.Q_TXT[1], 3300.0, "fig", 0.02))
    add(Words(X1, 0.0, [
        dict(text=F.Q_TXT[0], dy=-2530.0, size=q_size, font="fig", kind="white", track=0.02, align="center"),
        dict(text=F.Q_TXT[1], dy=-1960.0, size=q_size, font="fig", kind="white", track=0.02, align="center"),
    ], w=3500.0, h=800.0))
    PA_TOP, PA_H = -1700.0, 3380.0
    big35 = 960.0
    dig = min(330.0, fit(F.RATE_DIGITS, 3000.0, "fig", 0.0))
    hook_rows = [
        dict(text=F.RATE_HEAD, dy=270.0, size=165.0, font="labb", kind="grey", track=0.14),
        dict(text="Z$35", dy=1170.0, size=big35, font="fig", kind="red", track=0.0),
        dict(text="QUADRILLION", dy=1580.0, size=380.0, font="fig", kind="red", track=0.12),
        dict(text=F.RATE_DIGITS, dy=2000.0, size=dig, font="fig", kind="red", track=0.0),
        dict(text=F.HOOK_EQ, dy=2960.0, size=560.0, font="fig", kind="green", track=0.0),
        dict(text=F.HOOK_DATE + "  ·  " + F.HOOK_SRC, dy=3230.0, size=165.0, font="note", kind="grey", max_w=3100.0),
    ]
    proof = add(Sheet(X1, PA_TOP + PA_H / 2, 3400.0, PA_H, PAPER, rows=hook_rows, rot=0.0, seed=3,
                      border=(RED, 60.0), guill=((200, 120, 110), 0.10)))
    add(Flash(X1, PA_TOP + 1170.0, "Z$35", big35, (t1_35 - 0.03,), rgb=(255, 120, 100)))
    # line 2: a grease-pencil bracket under the 15 zeros, 15 ZEROS beside it
    dr = hook_rows[3]
    za, _, _ = row_span(dr, X1, "0", 0)
    _, zb, _ = row_span(dr, X1, "0", F.RATE_ZEROS - 1)
    yb = PA_TOP + 2000.0 + 70.0
    t_leaveA = L(3) + 0.2
    add(Pen([("m", za, yb), ("l", za + 10, yb + 70), ("l", zb - 10, yb + 70), ("l", zb, yb)], t2_that - 0.12, dur=0.4,
            width=22.0, t_out=t_leaveA))
    add(Words(X1, 0.0, [dict(text=F.ZEROS_TXT, dy=PA_TOP + 2350.0, size=240.0, font="pen", kind="grease",
                             align="center", dx=(za + zb) / 2 - X1, t=t2_that, wipe=None)], t_out=t_leaveA,
              w=3400.0, h=400.0))
    bA = (X1 - 1750.0, -3130.0, X1 + 1750.0, PA_TOP + PA_H + 80.0)
    clusters["A"] = bA

    # ============================================================ B 2008 (lines 3-5)
    # line 3: the year, the source, and uncut sheets slapping down (printing)
    add(Words(X1, 0.0, [
        dict(text=F.YEAR_TXT, dy=3450.0, size=720.0, font="fig", kind="white", t=t3_zim - 0.05),
        dict(text=F.PRINT_TXT, dy=3800.0, size=230.0, font="labb", kind="white", track=0.04, max_w=3300.0,
             t=t3_print - 0.05),
        dict(text=F.PRINT_SRC, dy=4040.0, size=150.0, font="note", kind="mute", t=t3_print),
    ], w=3400.0, h=1000.0, t_out=L(12)))
    ns_times = [t3_cent + 0.1 + k * (t3_spend + 0.25 - (t3_cent + 0.1)) / 5 for k in range(6)]
    stack = add(NewSheets(X1, 5500.0, 3000.0, ns_times))
    bB1 = (X1 - 1750.0, 2650.0, X1 + 1750.0, 5500.0 + stack.height() / 2 + 200.0)
    # line 4: the inspection card with the dial and 24.7 HOURS
    CB_TOP, CB_H = 8100.0, 2700.0
    num = min(820.0, fit(F.DBL_BIG.split()[0], 1500.0, "fig"))
    card4 = add(Sheet(X1, CB_TOP + CB_H / 2, 3350.0, CB_H, CARD, rows=[
        dict(text=F.DBL_TXT, dy=300.0, size=210.0, font="labb", kind="grey", track=0.10, max_w=3000.0),
        dict(text=F.DBL_BIG.split()[0], dy=1430.0, size=num, font="fig", kind="red", align="right", dx=230.0,
             t=t4_24 - 0.03, ph=True),
        dict(text="HOURS", dy=1780.0, size=280.0, font="fig", kind="red", align="right", dx=230.0, track=0.10,
             t=t4_24 - 0.03),
        dict(text=F.DBL_DATE, dy=2230.0, size=210.0, font="labb", kind="print", track=0.06, t=t4_nov - 0.05),
        dict(text=F.DBL_SRC, dy=2470.0, size=140.0, font="note", kind="grey", max_w=3000.0, t=t4_nov),
    ], t_in=L(4) - 0.35, rot=-0.6, seed=41))
    dx_, dy_ = card4.to_world(-860.0, 1260.0)
    add(Dial(dx_, dy_, 560.0, t4_dbl - 0.05, max(0.5, t4_24 - t4_dbl - 0.05), F.DOUBLE_HOURS / 24.0, t4_24 + 0.1))
    fx_, fy_ = card4.to_world(1675.0 - 230.0 - mw(F.DBL_BIG.split()[0], num, "fig") / 2, 1430.0)
    add(Flash(fx_, fy_, F.DBL_BIG.split()[0], num, (t4_24 - 0.03,), rgb=(255, 120, 100)))
    bB2 = (X1 - 1750.0, CB_TOP - 150.0, X1 + 1750.0, CB_TOP + CB_H + 150.0)
    # line 5: the price tickets, their height = their price
    TK_BASE = 15000.0
    tag_times = [t5_one - 0.03, t5_two - 0.03] + [t5_tue + 0.08 + 0.13 * k for k in range(3)]
    tix = add(Tickets(X1, TK_BASE, [(d, v, tt) for (d, v), tt in zip(F.TAGS, tag_times)], unit=1.4, w=540.0, gap=120.0,
                      t_in=L(5) - 0.3))
    add(Words(X1, 0.0, [
        dict(text=F.TAG_HEAD, dy=TK_BASE - 900.0, size=230.0, font="labb", kind="white", track=0.10,
             align="left", dx=-1650.0, t=L(5) - 0.2),
        dict(text=F.TAG_NOTE, dy=TK_BASE - 680.0, size=150.0, font="note", kind="mute", align="left",
             dx=-1650.0, track=0.08, t=L(5) - 0.2),
    ], w=3400.0, h=600.0))
    bB3 = (X1 - 1750.0, TK_BASE - 2330.0 - 350.0, X1 + 1750.0, TK_BASE + 380.0)
    clusters["B"] = (X1 - 1750.0, 2650.0, X1 + 1750.0, TK_BASE + 380.0)

    # ============================================================ C THE NOTE (lines 6-8)
    NW = 3300.0
    NY = 10500.0
    NH = NW / BOARD.NOTE_AR
    ntop = NY - NH / 2
    zxs, zfy, zfs = note_fig_zeros(NW)
    zx_w = [X2 - NW / 2 + x for x in zxs]
    zy_w = ntop + zfy
    lp_from, lp_to = zx_w[0] - 80.0, zx_w[-1] + 80.0
    holes = (t8_ret - 0.05, 0.035, NH * 0.30, 24)
    tick_t = [t7_one - 0.05 + (t7_14 - 0.1 - (t7_one - 0.05)) * k / (len(zx_w) - 1) for k in range(len(zx_w))]
    note = add(Note(X2, NY, NW, t6_one - 0.12, loupe=(t7_one - 0.1, t7_14 + 0.1, lp_from, lp_to, zy_w - zfs * 0.36, 420.0,
                                                     1.75), holes=holes,
                    ticks=(tick_t, zx_w, zy_w - zfs * 0.80 - 30.0, t8_ret - 0.3)))
    add(Words(X2, 0.0, [
        dict(text=F.NOTE_ISSUE, dy=ntop - 520.0, size=320.0, font="labb", kind="white", track=0.06, t=t6_jan - 0.05),
        dict(text=F.NOTE_LBL, dy=ntop - 230.0, size=150.0, font="note", kind="mute", track=0.04, max_w=3300.0,
             t=t6_one - 0.1),
        dict(text=F.NOTE_SRC, dy=ntop + NH + 230.0, size=140.0, font="note", kind="mute", track=0.02, max_w=3300.0,
             t=t6_note),
    ], w=3400.0, h=2600.0))
    # line 7: ticks over the 14 zeros as the loupe passes; 14 ZEROS on 'fourteen'
    film.cue("ticks", tick_t[0], 0.08)
    add(Words(X2, 0.0, [dict(text=F.ZEROS14, dy=ntop + NH + 640.0, size=360.0, font="pen", kind="grease",
                             align="center", t=t7_14 - 0.03)], t_out=t8_us - 0.25, w=3400.0, h=600.0))
    # line 8: the 2009 tag, the holes, the RETIRED stamp
    add(Tag(F.USD_TAG, X2 - 420.0, ntop + NH + 640.0, 250.0, t8_us - 0.05, rot=-2.5))
    add(Words(X2, 0.0, [dict(text=F.USD_SRC, dy=ntop + NH + 1070.0, size=130.0, font="note", kind="mute",
                             align="center", dx=-420.0, t=t8_us + 0.1)], w=3400.0, h=600.0))
    add(RectStamp(X2 + 700.0, NY + 430.0, 1560.0, 800.0, F.RETIRED, F.RETIRED_YR, t8_ret - 0.04, rot=-9.0))
    add(Words(X2, 0.0, [dict(text=F.RETIRED_DATES, dy=ntop + NH + 1400.0, size=170.0, font="labb", kind="white",
                             align="center", track=0.04, max_w=3300.0, t=t8_ret + 0.15)], w=3400.0, h=600.0))
    bC6 = (X2 - 1750.0, ntop - 900.0, X2 + 1750.0, ntop + NH + 380.0)
    bC7 = (X2 - 1700.0, ntop - 300.0, X2 + 1700.0, ntop + NH + 820.0)
    bC8 = (X2 - 1750.0, ntop - 900.0, X2 + 1750.0, ntop + NH + 1500.0)
    clusters["C"] = bC8

    # ============================================================ D RATE (lines 9-10)
    SL_TOP, SL_H = 5200.0, 2150.0
    slip = add(Sheet(X2, SL_TOP + SL_H / 2, 3300.0, SL_H, SLIPC, rows=[
        dict(text=F.CONV_HEAD, dy=270.0, size=190.0, font="labb", kind="grey", track=0.14),
        dict(text=F.CONV_FROM, dy=790.0, size=440.0, font="fig", kind="red", track=0.02, max_w=3000.0, ph=True,
             t=t9_35 - 0.03),
        dict(text=F.CONV_TO, dy=1560.0, size=560.0, font="fig", kind="green", ph=True, t=t9_one - 0.03),
        dict(text=F.CONV_NOTE, dy=1810.0, size=150.0, font="labb", kind="print", track=0.03, max_w=3000.0,
             t=t9_one + 0.2),
        dict(text=F.CONV_SRC, dy=2010.0, size=120.0, font="note", kind="grey", max_w=3000.0, t=t9_one + 0.3),
    ], t_in=L(9) - 0.3, rot=0.7, seed=61, border=(GREEN, 50.0)))
    ax0, ay0 = slip.to_world(0.0, 870.0)
    ax1, ay1 = slip.to_world(0.0, 1090.0)
    add(Pen([("m", ax0, ay0), ("l", ax1, ay1)], t9_35 + 0.35, dur=0.25, rgb=PRINT, width=26.0, head=90.0,
            sound=False, alpha=0.85))
    bD9 = (X2 - 1700.0, SL_TOP - 150.0, X2 + 1700.0, SL_TOP + SL_H + 150.0)
    # line 10: the 350-note press sheet (true scale), its label above it
    PS_TOP = 300.0
    ps = add(PressSheet(X2, PS_TOP, F.SHEET_COLS, F.SHEET_ROWS, 212.0, 12.0, 95.0, L(10) - 0.6, L(10) - 0.45,
                        t10_three - 0.12))
    add(Words(X2, 0.0, [
        dict(text=F.SHEET_BIG, dy=PS_TOP - 640.0, size=600.0, font="fig", kind="white", ph=True, t=t10_three - 0.03),
        dict(text=F.SHEET_EQ, dy=PS_TOP - 330.0, size=220.0, font="labb", kind="white", track=0.03, max_w=3300.0,
             t=t10_three + 0.15),
        dict(text=F.SHEET_NOTE, dy=PS_TOP - 110.0, size=140.0, font="note", kind="mute", track=0.04, max_w=3300.0,
             t=t10_three + 0.3),
    ], w=3400.0, h=900.0))
    bD10 = (X2 - 1750.0, PS_TOP - 1250.0, X2 + 1750.0, PS_TOP + ps.h + 120.0)
    clusters["D"] = (X2 - 1750.0, PS_TOP - 1250.0, X2 + 1750.0, SL_TOP + SL_H + 150.0)

    # ============================================================ E LESSON (lines 11-12)
    SV_TOP, SV_H = -4900.0, 2700.0
    card11 = add(Sheet(X2, SV_TOP + SV_H / 2, 3350.0, SV_H, CARD, rows=[
        dict(text=F.SAVE_HEAD, dy=300.0, size=250.0, font="labb", kind="print", track=0.10),
        dict(text=F.SAVE_SUB, dy=530.0, size=150.0, font="note", kind="grey", track=0.04, max_w=3000.0),
        dict(text="ILLUSTRATION", dy=SV_H - 120.0, size=120.0, font="note", kind="grey", track=0.10),
    ], t_in=L(11) - 0.3, rot=0.0, seed=71))
    bw_, gap_ = 300.0, 70.0
    n_ = len(F.SAVE_BARS)
    sb_x0, sb_base = card11.to_world(-(n_ * bw_ + (n_ - 1) * gap_) / 2, SV_H - 300.0)
    sv_times = [t11_print + 0.05 + (t11_wipes + 0.25 - (t11_print + 0.05)) * k / (n_ - 1) for k in range(n_)]
    add(SaveBars(sb_x0, sb_base, F.SAVE_BARS, F.SAVE_LBL, 1500.0, bw_, gap_, sv_times))
    bE11 = (X2 - 1720.0, SV_TOP - 150.0, X2 + 1720.0, SV_TOP + SV_H + 150.0)
    TG_TOP, TG_H = -9550.0, 3150.0
    tg_rows = [
        dict(text=F.TARGET_HEAD, dy=290.0, size=210.0, font="labb", kind="grey", track=0.16),
        dict(text=F.TARGET_BIG, dy=1180.0, size=900.0, font="fig", kind="green", align="left", dx=260.0, ph=True,
             t=t12_two - 0.03),
        dict(text=F.TARGET_TXT, dy=1180.0, size=300.0, font="fig", kind="green", align="left",
             dx=260.0 + mw(F.TARGET_BIG, 900.0, "fig") + 110.0, track=0.06, t=t12_two + 0.1),
        dict(text=F.CMP_A, dy=1560.0, size=190.0, font="labb", kind="print", align="left", dx=260.0, track=0.03,
             t=t12_two + 0.25),
        dict(text=F.CMP_A_SUB, dy=1990.0, size=140.0, font="note", kind="grey", align="left", dx=260.0, track=0.04,
             t=t12_two + 0.25),
        dict(text=F.CMP_B, dy=2320.0, size=190.0, font="labb", kind="red", align="left", dx=260.0, track=0.03,
             t=t12_low - 0.05),
        dict(text=F.CMP_B_SUB, dy=2750.0, size=140.0, font="note", kind="grey", align="left", dx=260.0, track=0.04,
             t=t12_low + 0.05),
        dict(text=F.TARGET_SRC, dy=TG_H - 130.0, size=125.0, font="note", kind="grey", max_w=3000.0, t=t12_two),
    ]
    card12 = add(Sheet(X2, TG_TOP + TG_H / 2, 3350.0, TG_H, CARD, rows=tg_rows, t_in=L(12) - 0.3, rot=0.0, seed=81))
    cbx, cby1 = card12.to_world(-1675.0 + 260.0, 1650.0)
    _, cby2 = card12.to_world(-1675.0 + 260.0, 2410.0)
    add(CmpBars(cbx, 1400.0, 150.0, [(cby1, F.TARGET_PCT / 100.0, GREEN, t12_two + 0.2, t12_two + 0.5),
                                     (cby2, 1.0, RED, t12_low - 0.05, t12_steady)]))
    bE12 = (X2 - 1720.0, TG_TOP - 150.0, X2 + 1720.0, TG_TOP + TG_H + 150.0)
    clusters["E"] = (X2 - 1720.0, TG_TOP - 150.0, X2 + 1720.0, SV_TOP + SV_H + 150.0)

    # ============================================================ camera
    z0 = frame(0.0, *bA, rot=-0.15, light=(X1, -700.0), k=0.98)
    frame(t1_dollar + 0.1, *sh(bA, 0.0, 30.0), rot=-0.1, k=0.995, light=(X1, -500.0))
    frame(t2_that + 0.15, *sh(bA, 0.0, 60.0), rot=-0.05, k=1.025, light=(X1, 200.0))
    frame(E(2) + 0.1, *sh(bA, 0.0, 80.0), rot=0.0, k=1.035, light=(X1, 300.0))
    frame(L(3) + 0.45, *bB1, rot=0.1, light=(X1, 3900.0))
    frame(E(3) + 0.02, *sh(bB1, 0.0, 30.0), rot=0.06, k=1.015, light=(X1, 4000.0))
    frame(L(4) + 0.4, *bB2, rot=-0.08, light=(X1, CB_TOP + 1300.0))
    frame(t4_24 + 0.2, *sh(bB2, 0.0, 20.0), rot=-0.04, k=1.02, light=(X1, CB_TOP + 1300.0))
    frame(E(4) + 0.02, *sh(bB2, 0.0, 30.0), rot=-0.02, k=1.03, light=(X1, CB_TOP + 1400.0))
    bB3a = (tix.tx(0) - 260.0, TK_BASE - 1150.0, tix.tx(2) + tix.tw + 260.0, TK_BASE + 380.0)  # in on the small ones
    frame(L(5) + 0.35, *bB3a, rot=0.08, light=(tix.tx(1), TK_BASE - 300.0), zmax=1.35)
    frame(t5_tue + 0.05, *sh(bB3a, 120.0, -120.0), rot=0.06, light=(tix.tx(1) + 200.0, TK_BASE - 400.0), zmax=1.25)
    frame(t5_tue + 0.38, *bB3, rot=0.03, light=(X1, TK_BASE - 1100.0))          # pull back as they double
    frame(E(5) + 0.42, *sh(bB3, 0.0, -30.0), rot=0.02, k=1.015, light=(X1, TK_BASE - 1100.0))
    frame(t6_jan + 0.35, *bC6, rot=-0.1, light=(X2, NY - 200.0))
    frame(E(6) + 0.02, *sh(bC6, 0.0, 20.0), rot=-0.06, k=1.015, light=(X2, NY - 100.0))
    frame(t7_one + 0.15, *bC7, rot=0.0, k=1.0, light=(X2, NY))
    frame(E(7) + 0.05, *sh(bC7, 0.0, 20.0), rot=0.03, k=1.02, light=(X2, NY + 100.0))
    frame(t8_us + 0.2, *bC8, rot=0.06, light=(X2, NY + 300.0))
    frame(E(8) + 0.05, *sh(bC8, 0.0, 30.0), rot=0.03, k=1.015, light=(X2, NY + 300.0))
    frame(L(9) + 0.45, *bD9, rot=-0.08, light=(X2, SL_TOP + 1000.0))
    frame(E(9) + 0.02, *sh(bD9, 0.0, 20.0), rot=-0.04, k=1.02, light=(X2, SL_TOP + 1000.0))
    bD10a = (X2 - 1750.0, PS_TOP - 250.0, X2 + 1750.0, PS_TOP + 1500.0)       # the top rows as they print
    frame(L(10) + 0.45, *bD10a, rot=0.1, light=(X2, PS_TOP + 700.0))
    frame(t10_three + 0.3, *bD10, rot=0.06, light=(X2, PS_TOP + 900.0), strength=0.32)
    frame(E(10) + 0.1, *sh(bD10, 0.0, 30.0), rot=0.03, k=1.015, light=(X2, PS_TOP + 1000.0), strength=0.32)
    frame(L(11) + 0.4, *bE11, rot=-0.08, light=(X2, SV_TOP + 1400.0))
    frame(E(11) + 0.02, *sh(bE11, 0.0, 20.0), rot=-0.04, k=1.02, light=(X2, SV_TOP + 1400.0))
    frame(L(12) + 0.15, *sh(bE11, 0.0, 30.0), rot=-0.02, k=1.025, light=(X2, SV_TOP + 1400.0))
    frame(t12_aim + 0.25, *bE12, rot=0.08, light=(X2, TG_TOP + 1400.0))
    frame(E(12) + 0.02, *sh(bE12, 0.0, 30.0), rot=0.04, k=1.02, light=(X2, TG_TOP + 1400.0))
    t_A = t13_get + 0.1                                    # back on the hook sheet as '... you get' is said
    frame(t_A, *bA, rot=-0.15, light=(X1, -700.0), k=0.98)

    def wob(t):
        hx = 7 * math.sin(t * 0.83 + 1.3) + 4 * math.sin(t * 1.71 + 0.2) + 2.5 * math.sin(t * 3.3)
        hy = 6 * math.sin(t * 0.67 + 2.1) + 3.5 * math.sin(t * 1.93 + 1.1) + 2 * math.sin(t * 2.9 + 0.5)
        hr = 0.12 * math.sin(t * 0.51 + 0.4) + 0.05 * math.sin(t * 1.37)
        return hx, hy, hr
    k0 = [k for k in film.cam_keys if k[0] == 0.0][0]
    w0 = wob(0.0)
    n0 = int(math.ceil((dur - 0.5) * 30))
    hold = [n / 30 for n in range(n0, int(math.floor(dur * 30)) + 1)] + [dur]
    assert L(13) + 0.5 < t_A < hold[0] - 0.4, ("no room for the loop", L(13), t_A, hold[0])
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

    add(Cool())
    add(Band(0.652, False))
    add(Band(0.058, True, soft=0.016))
    add(Disclaimer([F.SOURCES_TXT, F.DISCLAIMER_TXT]))

    # ============================================================ sound
    film.cue("impact", t1_35 - 0.02, 0.08)
    film.cue("impact", t4_24 - 0.02, 0.06)
    film.cue("impact", t6_one - 0.02, 0.06)
    film.cue("impact", t7_14 - 0.02, 0.05)
    film.cue("impact", t9_35 - 0.02, 0.05)
    film.cue("boom", t10_three - 0.03, 0.12)
    film.cue("impact", t12_two - 0.02, 0.05)
    film._swell = t10_three - 0.7
    film._hits_sound = dict(press=ns_times, rows=[ps.row_t(j) for j in range(ps.rows)], stamp=t8_ret - 0.04,
                            holes=[holes[0] + k * holes[1] for k in range(holes[3])], tags=tag_times,
                            bars=sv_times, ticks=tick_t, dial=(t4_dbl - 0.05, t4_24 + 0.1))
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
    film._hits = dict(t0=0.0, l1=t1_dollar + 0.3, l2=E(2) - 0.1, l3=E(3) - 0.1, l4=E(4) - 0.1, l5=E(5) - 0.05,
                      l6=E(6) - 0.05, l7=E(7) - 0.05, l8=E(8) - 0.1, l9=E(9) - 0.1, l10=E(10) - 0.05,
                      l11=E(11) - 0.1, l12=E(12) - 0.1, l13=E(13) - 0.05, loop=t_A, end=dur - 0.03)
    film._timing_report = T.report()
    return film
