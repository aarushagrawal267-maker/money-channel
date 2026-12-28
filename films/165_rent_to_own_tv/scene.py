"""165: IS RENT-TO-OWN WORTH IT? A $300 TV FOR $832.  Vertical Short (1080x1920) on this film's own world,
THE COUCH IN TV LIGHT: a wide-wale rust corduroy sofa seen from above at night, lit by the cold blue flicker of a
generic 19-inch CRT colour TV lying on the cushions (its VCR-blue screen carries the question). On the cushions: a
store's manila swing tag ($300), fluorescent store cards hand-lettered in black marker, 52 canary weekly payment
slips dealt into a 4 x 13 grid (one per week: the true-scale hero), a white rate card, three $300 tags under a red
ribbon of the $832 deal, a white lease card. Words and figures lie on the cloth in cream; every figure comes from
facts.py and lands whole on its spoken word (a dashed blank before it, never a rolling number).

  TRUE SCALE  the slip grid: 52 slips of $16. The $300 store price is used up after 18.75 slips (a red marker line
              through slip 19); the other 33.25 slips are the $532 extra. Saving the same $16 a week: 19 slips.
  Layout (x right, y down, world px):
      A   HOOK     the TV (question on its screen), the $300 tag, $832 (x 0, y -2830..1640)          1-2, 13 (loop)
      B1  PITCH    TAKE IT HOME TODAY! / NO CREDIT CHECK! cards (x 0, y 2700..5150)               3
      B2  SLIPS    $16 A WEEK card, 52 WEEKS, the grid, 52 x $16 = $832 (x 0, y 5900..13950)        4-6, 10-12
      C1  APR      the 254% rate card (x 5000, y 10850..13650)                                     7
      C2  FTC      2-3x THE RETAIL PRICE, three $300 tags, the $832 ribbon (x 5000, y 5850..9750)  8
      C3  LEASE    WEEK-TO-WEEK LEASE, RETURN IT ANY TIME (x 5000, y 2300..5000)                   9
Camera: A (frame 0) -> down B1, B2 -> right to C1 -> up C2, C3 -> back down-left to the whole grid (10-12) -> up to
the frame-0 key; the last 0.5 s hold it frame by frame (handheld wobble cancelled), so the last frame is the first.
The TV flicker has a whole number of cycles over the film.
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
from engine import (SAMPLING, Film, Item, ease_in_out, ease_out_back, ease_out_cubic, paint, ramp)  # noqa: E402

# ------------------------------------------------------------------ the look
BG = (14, 8, 6)
DIM = (7, 4, 5)                   # the spotlight dims towards a warm black (a dark living room)
CREAM = (248, 240, 224)
CREAM_LO = (214, 204, 190)
TVBLUE = (110, 190, 255)
TVBLUE_HI = (200, 232, 255)
SCREEN = (16, 52, 206)            # the VCR-blue screen
RED = (240, 64, 52)               # the markup
RED_INK = (200, 28, 32)           # red marker on paper
INK = (22, 20, 26)                # black marker
LIME = (204, 255, 70)
PINK = (255, 96, 170)
ORANGE = (255, 120, 56)
CANARY = (250, 233, 152)
WHITE_P = (246, 244, 236)
MANILA = (226, 198, 146)
PLASTIC = (40, 40, 46)
SHADOW = (6, 3, 2)
CORD_TINT = (150, 128, 130)       # multiplies the corduroy texture (night)

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.085, 0.635
LEFT_F, RIGHT_F = 0.068, 0.865
SX, SY = 46.0, 70.0               # a lamp from the upper left: shadows fall down-right

DUR = 36.5
FL_P = 36.0                       # the TV flicker's loop period: it reaches its frame-0 phase as the final hold begins
TVC = (-315.0, -1620.0)           # the screen's centre (the light source)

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


def mix(a, b, k):
    return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))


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


def flicker(t):
    """The TV's light: a few slow wobbles, each a whole number of cycles over the film (so it loops)."""
    v = 0.0
    t = min(t, FL_P)                                  # held at the frame-0 phase through the final hold
    for k, amp, ph in ((5, 0.07, 0.3), (13, 0.05, 1.7), (29, 0.035, 0.9), (61, 0.02, 2.4)):
        v += amp * math.sin(2 * math.pi * k * t / FL_P + ph)
    return 1.0 + v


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


# ------------------------------------------------------------------ the couch
SEAMS = []                        # (x0, y0, x1, y1): piping between cushions, set by build_film


def couch_base(c, res, v):
    c.drawRect(v, paint(BG, 1.0))
    p = skia.Paint()
    p.setColorFilter(skia.ColorFilters.Blend(col(CORD_TINT), skia.BlendMode.kModulate))
    tile_rect(c, tex(res, "cord", 1024), v, BOARD.CORD_W, p, pad=2.5 / max(1e-6, res.screen_scale))
    for (x0, y0, x1, y1) in SEAMS:                 # cushion edges dip into the seam, then the piping cord
        if x0 == x1:
            r = skia.Rect.MakeLTRB(x0 - 420, y0, x0 + 420, y1)
            if not skia.Rect.Intersects(r, v):
                continue
            c.drawRect(skia.Rect.MakeLTRB(x0 - 420, y0, x0, y1), lin(x0 - 420, 0, x0, 0, [(0, 0, 0, 0), (6, 2, 1, 150)]))
            c.drawRect(skia.Rect.MakeLTRB(x0, y0, x0 + 420, y1), lin(x0, 0, x0 + 420, 0, [(6, 2, 1, 150), (0, 0, 0, 0)]))
            c.drawRect(skia.Rect.MakeLTRB(x0 - 26, y0, x0 + 26, y1), lin(x0 - 26, 0, x0 + 26, 0,
                                                                             [(40, 16, 8), (128, 60, 34), (52, 22, 12)]))
        else:
            r = skia.Rect.MakeLTRB(x0, y0 - 420, x1, y0 + 420)
            if not skia.Rect.Intersects(r, v):
                continue
            c.drawRect(skia.Rect.MakeLTRB(x0, y0 - 420, x1, y0), lin(0, y0 - 420, 0, y0, [(0, 0, 0, 0), (6, 2, 1, 150)]))
            c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y0 + 420), lin(0, y0, 0, y0 + 420, [(6, 2, 1, 150), (0, 0, 0, 0)]))
            c.drawRect(skia.Rect.MakeLTRB(x0, y0 - 26, x1, y0 + 26), lin(0, y0 - 26, 0, y0 + 26,
                                                                             [(40, 16, 8), (128, 60, 34), (52, 22, 12)]))


class Couch(Item):
    """The board: corduroy edge to edge, cushion seams, and the TV's blue light pooling around the set."""
    z = -100

    def __init__(self):
        super().__init__(-5.0, None, None, False)

    def draw(self, c, res, t):
        v = res.view
        couch_base(c, res, v)
        fl = flicker(t)
        p = rad(TVC[0], TVC[1] + 300, 4200, [(60, 125, 255, int(64 * fl)), (40, 95, 230, int(24 * fl)), (30, 60, 200, 0)],
                [0.0, 0.42, 1.0])
        p.setBlendMode(skia.BlendMode.kPlus)
        c.drawRect(skia.Rect.MakeLTRB(TVC[0] - 4300, TVC[1] - 4000, TVC[0] + 4300, TVC[1] + 4600), p)
        g = skia.Paint()                                  # the whole room breathes faintly with the set
        g.setColor(col((24, 40, 90), int(22 * (fl - 0.86) / 0.28 + 6)))
        g.setBlendMode(skia.BlendMode.kPlus)
        c.drawRect(v, g)


# ------------------------------------------------------------------ type
KIND_RGB = {"cream": CREAM, "dim": CREAM_LO, "red": RED, "blue": TVBLUE, "ink": INK, "rink": RED_INK,
            "bink": (20, 70, 170), "gink": (92, 88, 84)}


def draw_row(c, res, row, x, y, a, t, on_paper=False):
    """One line of type. kind: cream / dim / red / blue (on the cloth), ink / rink / bink / gink (on paper).
    t (lands): before it, ph=True draws a dashed blank where the figure goes; never a rolling number."""
    text, size, font = row["text"], row["size"], row.get("font", "lab")
    track = row.get("track", 0.02)
    align = row.get("align", "center")
    if row.get("max_w"):
        size = min(size, fit(text, row["max_w"], font, track))
    kind = row.get("kind", "ink" if on_paper else "cream")
    rgb = row.get("rgb") or KIND_RGB.get(kind, CREAM)
    tl = row.get("t")
    w = mw(text, size, font, track)
    x0 = x - w / 2 if align == "center" else x - w if align == "right" else x
    capH = mcap(font, size)
    if tl is not None and t < tl:
        if row.get("ph"):
            pc = (60, 56, 60) if on_paper else (236, 226, 214)
            gp = paint(pc, (0.42 if on_paper else 0.34) * a, stroke=max(4.0, size * 0.03))
            gp.setPathEffect(skia.DashPathEffect.Make([size * 0.16, size * 0.10], 0.0))
            c.drawLine(x0, y + size * 0.04, x0 + w, y + size * 0.04, gp)
        return
    u = 1.0 if tl is None else ease_out_cubic(ramp(t, tl, 0.13))
    if row.get("t_off") is not None:
        u *= 1 - ramp(t, row["t_off"], 0.3)
    aa = a * u
    if aa <= 0.01:
        return
    s = size * (1 + 0.07 * (1 - u))
    yy = y + (s - size) * 0.2
    if row.get("wipe") and tl is not None:                 # written left to right (marker)
        k = ease_in_out(ramp(t, tl, row["wipe"]))
        c.save()
        c.clipRect(skia.Rect.MakeLTRB(x0 - s * 0.2, yy - capH * 1.6, x0 - s * 0.2 + (w + s * 0.4) * k, yy + s * 0.5))
        s, yy = size, y
    if row.get("halo"):
        hp = paint(row["halo"], 0.9 * aa, stroke=s * 0.11)
        hp.setStrokeJoin(skia.Paint.kRound_Join)
        dtext(c, res, text, x, yy, s, font, hp, track, align)
    elif not on_paper:
        sh = paint((0, 0, 0), 0.62 * aa, blur=max(2.0, s * 0.03))
        dtext(c, res, text, x + s * 0.02, yy + s * 0.035, s, font, sh, track, align)
    if row.get("glow"):
        gp = paint(rgb, 0.55 * aa * row["glow"], blur=max(4.0, s * 0.08))
        dtext(c, res, text, x, yy, s, font, gp, track, align)
    dtext(c, res, text, x, yy, s, font, paint(rgb, 0.97 * aa), track, align)
    if row.get("wipe") and tl is not None:
        c.restore()


class Words(It):
    """Rows of type lying on the cloth. (x, y) = the anchor; rows: dict(text, dy, size, font, kind, t, ph, max_w,
    dx, align, t_off, glow)."""
    z = 50

    def __init__(self, x, y, rows, t_in=-5.0, away=None, t_out=None, w=3400.0, h=1200.0):
        super().__init__(t_in, t_out, None, False)
        self.x, self.y, self.rows, self.away, self.w, self.h = x, y, list(rows), away, w, h

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w / 2 - 300, self.y - 700, self.w + 600, self.h + 1400)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.2)
        if a <= 0.01:
            return
        for row in self.rows:
            draw_row(c, res, row, self.x + row.get("dx", 0.0), self.y + row["dy"], a, t)


# ------------------------------------------------------------------ paper: store cards, rate cards
def paper_fill(c, res, r, rgb, seed, k=1.0):
    c.drawRect(r, paint(shade(rgb, k), 1.0))
    lp_ = skia.Paint()
    lp_.setBlendMode(skia.BlendMode.kMultiply)
    c.save()
    c.clipRect(r)
    c.saveLayer(r, lp_)                                   # tiles overlap in the layer, then multiply once (no seams)
    tile_rect(c, tex(res, "paper", 512), r, BOARD.PAPER_W, None, ox=seed * 211.0, oy=seed * 137.0, pad=2.0)
    c.restore()
    c.restore()


class Card(It):
    """A card lying on the cushions: (x, y) = centre. Drops in (a little high, then flat, with a slap). rows as
    Words, drawn on the paper (dy from the card's top, dx from its centre). tape: two strips of clear tape."""
    z = 40

    def __init__(self, x, y, w, h, rgb, rows=(), t_in=-5.0, rot=0.0, seed=1, away=None, t_out=None, sound=True,
                 tape=False, fluor=False, corner=60.0):
        super().__init__(t_in, t_out, None, sound)
        self.x, self.y, self.w, self.h, self.rgb, self.rows, self.rot = x, y, w, h, rgb, list(rows), rot
        self.seed, self.away, self.tape, self.fluor, self.corner = seed, away, tape, fluor, corner

    def bounds(self, res):
        r = max(self.w, self.h) / 2 + 400
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def cues(self):
        return [("pop", self.t_in, 0.22, {})] if self.t_in > 0 else []

    def top(self):
        return self.y - self.h / 2

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.12)
        if a <= 0.01:
            return
        e = 1.0 if self.t_in <= -1.0 else ease_out_cubic(ramp(t, self.t_in, 0.26))
        sc = 1.0 + 0.09 * (1 - e)
        w, h = self.w, self.h
        c.save()
        c.translate(self.x, self.y - 60 * (1 - e))
        c.rotate(self.rot + 3.0 * (1 - e))
        c.scale(sc, sc)
        r = skia.Rect.MakeLTRB(-w / 2, -h / 2, w / 2, h / 2)
        off = 1 + 1.6 * (1 - e)
        soft_shadow(c, res, r.makeOffset(SX * off, SY * off), 0.85 * a)
        c.saveLayer(r.makeOutset(6, 6), alpha_layer(a))
        rr = skia.RRect.MakeRectXY(r, self.corner * 0.25, self.corner * 0.25)
        c.save()
        c.clipRRect(rr, True)
        paper_fill(c, res, r, self.rgb, self.seed)
        if self.fluor:                                   # day-glo: brighter at the centre, a hint of glow
            c.drawRect(r, rad(0, -h * 0.1, max(w, h) * 0.7, [(255, 255, 255, 40), (255, 255, 255, 0)]))
        c.drawRect(r, lin(-w / 2, -h / 2, w / 2, h / 2, [(255, 255, 255, 26), (0, 0, 0, 0), (0, 0, 0, 34)], [0.0, 0.5, 1.0]))
        c.restore()
        c.drawRRect(rr, paint((0, 0, 0), 0.25, stroke=5.0))
        if self.tape:
            for sx_ in (-1, 1):
                c.save()
                c.translate(sx_ * (w / 2 - 160), -h / 2 + 10)
                c.rotate(sx_ * 28)
                tr = skia.Rect.MakeXYWH(-170, -55, 340, 110)
                c.drawRect(tr, paint((250, 248, 236), 0.42))
                c.drawRect(tr, paint((255, 255, 255), 0.35, stroke=3.0))
                c.restore()
        for row in self.rows:
            x = row.get("dx", 0.0)
            if row.get("align") == "left":
                x = -w / 2 + row.get("dx", 150.0)
            elif row.get("align") == "right":
                x = w / 2 - row.get("dx", 150.0)
            draw_row(c, res, row, x, -h / 2 + row["dy"], 1.0, t, on_paper=True)
        c.restore()
        c.restore()


class Tag(It):
    """A store's manila swing tag, (x, y) = centre, the hole at the left end, its string tied to `anchor`."""
    z = 45

    def __init__(self, x, y, w, h, rows=(), t_in=-5.0, rot=0.0, anchor=None, seed=3, away=None, sound=False,
                 rgb=MANILA):
        super().__init__(t_in, None, None, sound)
        self.x, self.y, self.w, self.h, self.rows, self.rot = x, y, w, h, list(rows), rot
        self.anchor, self.seed, self.away, self.rgb = anchor, seed, away, rgb

    def bounds(self, res):
        r = max(self.w, self.h) / 2 + 500
        b = skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)
        if self.anchor:
            b.join(skia.Rect.MakeLTRB(self.anchor[0] - 60, self.anchor[1] - 60, self.anchor[0] + 60, self.anchor[1] + 60))
        return b

    def cues(self):
        return [("pop", self.t_in, 0.14, {})] if (self.t_in > 0 and self.sfx) else []

    def hole(self):
        a = math.radians(self.rot)
        hx, hy = -self.w / 2 + self.h * 0.30, 0.0
        return self.x + hx * math.cos(a) - hy * math.sin(a), self.y + hx * math.sin(a) + hy * math.cos(a)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.15)
        if a <= 0.01:
            return
        w, h = self.w, self.h
        if self.anchor:                                    # the string (behind the tag), slack in a gentle curve
            hx, hy = self.hole()
            ax, ay = self.anchor
            path = skia.Path()
            path.moveTo(ax, ay)
            path.cubicTo(ax + 120, ay + 500, hx - 420, hy - 260, hx, hy)
            c.save()
            c.translate(SX * 0.5, SY * 0.5)
            c.drawPath(path, paint((0, 0, 0), 0.45 * a, stroke=16.0, blur=6))
            c.restore()
            c.drawPath(path, paint((236, 230, 214), 0.95 * a, stroke=11.0))
        c.save()
        c.translate(self.x, self.y)
        c.rotate(self.rot)
        cut = h * 0.24
        path = skia.Path()
        path.moveTo(-w / 2 + cut, -h / 2)
        path.lineTo(w / 2, -h / 2)
        path.lineTo(w / 2, h / 2)
        path.lineTo(-w / 2 + cut, h / 2)
        path.lineTo(-w / 2, h / 2 - cut)
        path.lineTo(-w / 2, -h / 2 + cut)
        path.close()
        r = skia.Rect.MakeLTRB(-w / 2, -h / 2, w / 2, h / 2)
        soft_shadow(c, res, r.makeOffset(SX * 0.8, SY * 0.8), 0.8 * a)
        c.saveLayer(r.makeOutset(6, 6), alpha_layer(a))
        c.save()
        c.clipPath(path, True)
        paper_fill(c, res, r, self.rgb, self.seed)
        c.drawRect(r, lin(-w / 2, -h / 2, w / 2, h / 2, [(255, 255, 255, 30), (0, 0, 0, 0), (0, 0, 0, 40)], [0.0, 0.5, 1.0]))
        c.restore()
        c.drawPath(path, paint((60, 40, 20), 0.35, stroke=5.0))
        hx = -w / 2 + h * 0.30
        hr = h * 0.085
        c.drawCircle(hx, 0, hr * 1.9, paint((246, 236, 210), 1.0))            # reinforcing ring
        c.drawCircle(hx, 0, hr * 1.9, paint((120, 96, 60), 0.5, stroke=4.0))
        c.drawCircle(hx, 0, hr, paint((26, 12, 8), 1.0))                       # the hole: cloth shows through
        for row in self.rows:
            draw_row(c, res, row, row.get("dx", h * 0.28), -h / 2 + row["dy"], 1.0, t, on_paper=True)
        c.restore()
        c.restore()


# ------------------------------------------------------------------ the TV
class TV(It):
    """A generic 19-inch CRT colour set lying face up on the cushions (no brand): charcoal plastic, a pillowed
    glass screen glowing VCR-blue with the question on it, two knobs, speaker slots, a red power light."""
    z = 30

    def __init__(self, x0, y0, x1, y1, rows, pulse=()):
        super().__init__(-5.0, None, None, False)
        self.r = skia.Rect.MakeLTRB(x0, y0, x1, y1)
        self.rows, self.pulse = rows, pulse
        self.scr = skia.Rect.MakeLTRB(x0 + 140, y0 + 140, x1 - 530, y1 - 220)
        self.knobs = [(x1 - 265, y0 + 420), (x1 - 265, y0 + 860)]

    def bounds(self, res):
        return self.r.makeOutset(500, 500)

    def draw(self, c, res, t):
        r, s = self.r, self.scr
        fl = flicker(t)
        soft_shadow(c, res, r.makeOffset(SX * 1.4, SY * 1.4), 0.95, grow=0.08)
        case = skia.RRect.MakeRectXY(r, 170, 170)
        c.drawRRect(case, lin(0, r.top(), 0, r.bottom(), [(62, 62, 70), PLASTIC, (24, 24, 28)], [0.0, 0.35, 1.0]))
        c.drawRRect(case, rad(r.centerX() - 600, r.top() + 200, 2600, [(255, 255, 255, 18), (255, 255, 255, 0)]))
        c.drawRRect(case, paint((0, 0, 0), 0.7, stroke=10.0))
        inner = skia.RRect.MakeRectXY(r.makeInset(26, 26), 150, 150)
        c.drawRRect(inner, paint((150, 150, 165), 0.12, stroke=8.0))
        # the screen surround (a recessed bezel)
        bz = s.makeOutset(70, 70)
        c.drawRRect(skia.RRect.MakeRectXY(bz, 250, 250), lin(0, bz.top(), 0, bz.bottom(), [(14, 14, 18), (30, 30, 36)]))
        # the glass: VCR blue, brighter in the middle, darker at the curved edges
        glass = skia.RRect.MakeRectXY(s, 230, 230)
        c.save()
        c.clipRRect(glass, True)
        base = shade(SCREEN, 0.92 + 0.08 * fl)
        c.drawRect(s, paint(base, 1.0))
        c.drawRect(s, rad(s.centerX(), s.centerY(), max(s.width(), s.height()) * 0.62,
                          [(70, 130, 255, 120), (40, 90, 240, 40), (0, 0, 30, 170)], [0.0, 0.6, 1.0]))
        k = 1.0
        for tp in self.pulse:
            k += 0.35 * bump(t, tp, 0.1, 0.9)
        for row in self.rows:
            rr = dict(row, rgb=TVBLUE_HI, glow=0.9 * k)
            draw_row(c, res, rr, s.centerX() + row.get("dx", 0.0), row["dy"], 1.0, t, on_paper=True)
            rr2 = dict(row, rgb=(255, 255, 255), glow=0.0)
            draw_row(c, res, rr2, s.centerX() + row.get("dx", 0.0), row["dy"], min(1.0, 0.9 * k), t, on_paper=True)
        p = skia.Paint(AntiAlias=True)                     # faint horizontal phosphor rows (very soft, not scan lines)
        p.setColor(col((0, 0, 40), 26))
        yy = s.top()
        while yy < s.bottom():
            c.drawRect(skia.Rect.MakeLTRB(s.left(), yy, s.right(), yy + 7), p)
            yy += 22
        gl = lin(s.left(), s.top(), s.left() + s.width() * 0.6, s.top() + s.height() * 0.7,
                 [(255, 255, 255, 70), (255, 255, 255, 14), (255, 255, 255, 0)], [0.0, 0.35, 1.0])
        c.drawRect(skia.Rect.MakeLTRB(s.left(), s.top(), s.right(), s.top() + s.height() * 0.42), gl)
        c.restore()
        c.drawRRect(glass, paint((0, 0, 0), 0.8, stroke=14.0))
        # controls: two knobs, speaker slots, power button and its red light
        for (kx, ky) in self.knobs:
            c.drawCircle(kx + 14, ky + 22, 150, paint((0, 0, 0), 0.6, blur=14))
            c.drawCircle(kx, ky, 150, rad(kx - 50, ky - 60, 230, [(120, 120, 128), (52, 52, 58), (22, 22, 26)]))
            c.drawCircle(kx, ky, 150, paint((0, 0, 0), 0.7, stroke=8.0))
            for i in range(24):
                a_ = 2 * math.pi * i / 24
                c.drawLine(kx + 118 * math.cos(a_), ky + 118 * math.sin(a_), kx + 146 * math.cos(a_),
                           ky + 146 * math.sin(a_), paint((10, 10, 12), 0.7, stroke=7.0))
            c.drawLine(kx, ky, kx + 70, ky - 80, paint((210, 210, 214), 0.75, stroke=14.0))
        sx0, sx1 = r.right() - 400, r.right() - 130
        yy = r.top() + 1150
        while yy < r.bottom() - 420:
            c.drawRoundRect(skia.Rect.MakeLTRB(sx0, yy, sx1, yy + 34), 17, 17, paint((8, 8, 10), 0.9))
            yy += 78
        px, py = r.right() - 265, r.bottom() - 300
        c.drawRoundRect(skia.Rect.MakeLTRB(px - 110, py - 60, px + 110, py + 60), 30, 30, paint((18, 18, 22), 1.0))
        c.drawRoundRect(skia.Rect.MakeLTRB(px - 110, py - 60, px + 110, py + 60), 30, 30, paint((90, 90, 98), 0.6, stroke=6.0))
        c.drawCircle(px, py + 150, 26, paint((255, 40, 30), 1.0))
        c.drawCircle(px, py + 150, 60, paint((255, 40, 30), 0.35, blur=24))


# ------------------------------------------------------------------ the slips (the true-scale hero)
class Slips(It):
    """52 canary weekly payment slips in a 4 x 13 grid (row by row). deal: per-slip landing times. Then:
    price line (red marker staircase after 18.75 slips) + the extra slips blushing red (t_x0 .. t_x1);
    the saved run: slips 1..19 turning TV-blue at blue[k]; a blue outline round the 19 at t19 (.. t19_off)."""
    z = 35

    def __init__(self, x0, y0, sw, sh, gx, gy, deal, t_x0, t_x1, t_line, blue, t19, t19_off, t_in=-5.0, src=None):
        super().__init__(t_in, None, None, True)
        self.src = src
        self.x0, self.y0, self.sw, self.sh, self.gx, self.gy = x0, y0, sw, sh, gx, gy
        self.deal, self.t_x0, self.t_x1, self.t_line = deal, t_x0, t_x1, t_line
        self.blue, self.t19, self.t19_off = blue, t19, t19_off
        self.cols, self.n = 4, F.WEEKS
        self.rng = np.random.default_rng(165)
        self.jit = [(self.rng.normal(0, 7), self.rng.normal(0, 6), self.rng.normal(0, 0.8), self.rng.uniform(-1, 1))
                    for _ in range(self.n)]

    def cell(self, k):
        r_, c_ = divmod(k, self.cols)
        return self.x0 + c_ * (self.sw + self.gx), self.y0 + r_ * (self.sh + self.gy)

    def width(self):
        return self.cols * self.sw + (self.cols - 1) * self.gx

    def height(self):
        rows = -(-self.n // self.cols)
        return rows * self.sh + (rows - 1) * self.gy

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x0 - 500, self.y0 - 600, self.width() + 1000, self.height() + 1200)

    def cues(self):
        out = [("tick", tk, 0.07 + 0.03 * (k % 2), {}) for k, tk in enumerate(self.deal) if k % 3 == 0]
        out.append(("marker", self.t_line, 0.16, {}))
        out += [("tick", tb, 0.06, {}) for k, tb in enumerate(self.blue) if k % 2 == 0]
        out.append(("marker", self.t19, 0.14, {}))
        return out

    def stair(self, n_full, frac, pad=26.0):
        """Outline of the first n_full slips + frac of the next one (row by row), padded."""
        sw, sh, gx, gy, C = self.sw, self.sh, self.gx, self.gy, self.cols
        rows_full, rem = divmod(n_full, C)
        x0, y0 = self.x0 - pad, self.y0 - pad
        xr = self.x0 + self.width() + pad
        last_x = self.x0 + rem * (sw + gx) + frac * sw + (pad if frac or rem else 0)
        yb_full = self.y0 + rows_full * (sh + gy) - gy + pad
        yb_part = self.y0 + (rows_full + 1) * (sh + gy) - gy + pad
        p = skia.Path()
        p.moveTo(x0, y0)
        p.lineTo(xr, y0)
        p.lineTo(xr, yb_full)
        if rem or frac:
            p.lineTo(last_x, yb_full)
            p.lineTo(last_x, yb_part)
            p.lineTo(x0, yb_part)
        else:
            p.lineTo(x0, yb_full)
        p.close()
        return p

    def draw_on(self, c, path, k, rgb, a, width):
        if k <= 0 or a <= 0.01:
            return
        pm = skia.PathMeasure(path, False)
        L = pm.getLength()
        seg = skia.Path()
        pm.getSegment(0, L * min(1.0, k), seg, True)
        c.save()
        c.translate(10, 14)
        c.drawPath(seg, paint((0, 0, 0), 0.35 * a, stroke=width, blur=6))
        c.restore()
        p = paint(rgb, 0.92 * a, stroke=width)
        p.setStrokeCap(skia.Paint.kRound_Cap)
        p.setStrokeJoin(skia.Paint.kRound_Join)
        c.drawPath(seg, p)

    def draw(self, c, res, t):
        sw, sh = self.sw, self.sh
        x_amt = ramp(t, self.t_x0, 0.35) * (1 - ramp(t, self.t_x1, 0.45))
        f_mono = res.font("mono", 56)
        f_amt = res.font("mono", 118)
        f_wk = res.font("mono", 74)
        for k in range(self.n):
            td = self.deal[k]
            if t < td - 0.2:
                continue
            u = ease_out_cubic(ramp(t, td - 0.2, 0.2))
            jx, jy, jr, js = self.jit[k]
            x, y = self.cell(k)
            tx_, ty_ = x + sw / 2 + jx, y + sh / 2 + jy
            if self.src:                                   # flies off the top of the pad, in a low arc
                px_, py_ = self.src
                cx_ = px_ + (tx_ - px_) * u
                cy_ = py_ + (ty_ - py_) * u - 260 * math.sin(math.pi * u)
            else:
                cx_, cy_ = tx_ + (1 - u) * (-260 - 180 * js), ty_ + (1 - u) * -420
            c.save()
            c.translate(cx_, cy_)
            c.rotate(jr + (1 - u) * 22 * js)
            sc = 1 + 0.16 * math.sin(math.pi * u) * (1 - u) + 0.04 * (1 - u)
            c.scale(sc, sc)
            r = skia.Rect.MakeLTRB(-sw / 2, -sh / 2, sw / 2, sh / 2)
            soft_shadow(c, res, r.makeOffset(SX * 0.45 * (1 + 2 * (1 - u)), SY * 0.45 * (1 + 2 * (1 - u))), 0.7 * u, grow=0.1)
            a = min(1.0, u * 1.6)
            c.saveLayer(r.makeOutset(4, 4), alpha_layer(a))
            paper_fill(c, res, r, CANARY, k + 5)
            stub = 150
            # extra: the slips past the $300 line blush red (slip 19 only after its 3/4 mark)
            if x_amt > 0 and k >= 18:
                xa = -sw / 2 + (0.75 * sw if k == 18 else 0)
                c.drawRect(skia.Rect.MakeLTRB(xa, -sh / 2, sw / 2, sh / 2), paint((240, 70, 60), 0.55 * x_amt))
            # saved: TV-blue
            if k < len(self.blue):
                b = ramp(t, self.blue[k], 0.18) * (1 - ramp(t, DUR - 0.9, 0.3))
                if b > 0:
                    c.drawRect(r, paint((120, 200, 255), 0.62 * b))
                    c.drawRect(r, paint((255, 255, 255), 0.5 * bump(t, self.blue[k], 0.05, 0.35)))
            ink = paint((70, 50, 30), 0.85)
            gp = paint((120, 96, 60), 0.7, stroke=4.0)
            gp.setPathEffect(skia.DashPathEffect.Make([14.0, 12.0], 0.0))
            c.drawLine(-sw / 2 + stub, -sh / 2 + 14, -sw / 2 + stub, sh / 2 - 14, gp)          # perforation
            wk = f"{k + 1:02d}"
            c.drawString("WK", -sw / 2 + 28, -sh / 2 + 96, f_mono, ink)
            c.drawString(wk, -sw / 2 + 26, -sh / 2 + 200, f_wk, paint((40, 30, 20), 0.9))
            c.drawString(F.SLIP_HEAD, -sw / 2 + stub + 34, -sh / 2 + 92, f_mono, ink)
            c.drawLine(-sw / 2 + stub + 34, -sh / 2 + 122, sw / 2 - 34, -sh / 2 + 122, paint((120, 96, 60), 0.45, stroke=4.0))
            amt = F.SLIP_AMT
            aw = sum(f_amt.getWidths(f_amt.textToGlyphs(amt)))
            c.drawString(amt, sw / 2 - 34 - aw, sh / 2 - 46, f_amt, paint((40, 26, 16), 0.95))
            c.drawRect(r, paint((0, 0, 0), 0.22, stroke=4.0))
            c.restore()
            c.restore()
        # the $300 line: a red marker staircase round the first 18.75 slips, drawn on
        kl = ease_in_out(ramp(t, self.t_line, 0.75))
        al = 1 - ramp(t, self.t_x1, 0.4)
        self.draw_on(c, self.stair(18, 0.75), kl, RED_INK, al, 30.0)
        # the 19 saved weeks: a blue outline
        k19 = ease_in_out(ramp(t, self.t19, 0.6))
        a19 = 1 - ramp(t, self.t19_off, 0.35)
        self.draw_on(c, self.stair(19, 0.0, pad=48.0), k19, (30, 110, 230), a19, 30.0)


class Pad(It):
    """The tear-off book the slips come from: a pad of canary slips on a grey board under a black binding strip.
    It thins as the slips are dealt (deal = landing times) and fades once it is empty."""
    z = 34

    def __init__(self, x, y, w, h, deal, t_in, t_amt=None):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.w, self.h, self.deal, self.t_amt = x, y, w, h, deal, t_amt
        self.t_gone = max(deal) + 0.05

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w / 2 - 300, self.y - self.h / 2 - 300, self.w + 600, self.h + 600)

    def cues(self):
        return [("pop", self.t_in, 0.18, {})]

    def visible(self, t):
        return t >= self.t_in - 0.01 and t < self.t_gone + 0.4

    def draw(self, c, res, t):
        a = self.appear(t, 0.15) * (1 - ramp(t, self.t_gone, 0.3))
        if a <= 0.01:
            return
        e = ease_out_cubic(ramp(t, self.t_in, 0.26))
        left = sum(1 for td in self.deal if td - 0.2 > t)
        w, h = self.w, self.h
        c.save()
        c.translate(self.x, self.y - 50 * (1 - e))
        c.rotate(-2.0 + 2.5 * (1 - e))
        board = skia.Rect.MakeLTRB(-w / 2 - 40, -h / 2 - 110, w / 2 + 40, h / 2 + 40)
        soft_shadow(c, res, board.makeOffset(SX, SY), 0.85 * a)
        c.saveLayer(board.makeOutset(8, 8), alpha_layer(a))
        c.drawRect(board, lin(0, board.top(), 0, board.bottom(), [(120, 112, 100), (92, 86, 78)]))
        n = min(9, int(math.ceil(left / 6)))
        for i in range(n, 0, -1):                          # the stack's edges
            r = skia.Rect.MakeLTRB(-w / 2 + 6 * i, -h / 2 + 7 * i, w / 2 + 6 * i, h / 2 + 7 * i)
            c.drawRect(r, paint(shade(CANARY, 0.86 - 0.02 * i), 1.0))
            c.drawRect(r, paint((90, 70, 40), 0.35, stroke=3.0))
        if left > 0:
            r = skia.Rect.MakeLTRB(-w / 2, -h / 2, w / 2, h / 2)
            paper_fill(c, res, r, CANARY, 3)
            k = F.WEEKS - left
            q = h / 640.0
            f1, f2, f3 = res.font("mono", 80 * q), res.font("mono", 180 * q), res.font("mono", 104 * q)
            ink = paint((70, 50, 30), 0.9)
            gp = paint((120, 96, 60), 0.7, stroke=5.0 * q)
            gp.setPathEffect(skia.DashPathEffect.Make([18.0 * q, 14.0 * q], 0.0))
            c.drawLine(-w / 2 + 300 * q, -h / 2 + 20, -w / 2 + 300 * q, h / 2 - 20, gp)
            c.drawString("WK", -w / 2 + 50 * q, -h / 2 + 150 * q, f1, ink)
            c.drawString(f"{k + 1:02d}", -w / 2 + 46 * q, -h / 2 + 330 * q, f3, paint((40, 30, 20), 0.95))
            c.drawString(F.SLIP_HEAD, -w / 2 + 360 * q, -h / 2 + 150 * q, f1, ink)
            aw = sum(f2.getWidths(f2.textToGlyphs(F.SLIP_AMT)))
            if self.t_amt is not None and t < self.t_amt:      # the amount prints on 'sixteen': a blank before
                bp_ = paint((90, 70, 40), 0.55, stroke=6.0 * q)
                bp_.setPathEffect(skia.DashPathEffect.Make([30.0 * q, 18.0 * q], 0.0))
                c.drawLine(w / 2 - 60 * q - aw, h / 2 - 70 * q, w / 2 - 60 * q, h / 2 - 70 * q, bp_)
            else:
                c.drawString(F.SLIP_AMT, w / 2 - 60 * q - aw, h / 2 - 70 * q, f2, paint((40, 26, 16), 0.95))
            c.drawRect(r, paint((0, 0, 0), 0.25, stroke=4.0))
        c.drawRect(skia.Rect.MakeLTRB(-w / 2 - 40, -h / 2 - 110, w / 2 + 40, -h / 2 + 10),
                   lin(0, -h / 2 - 110, 0, -h / 2 + 10, [(46, 44, 48), (18, 18, 22)]))
        for i in range(7):                                  # staples in the binding
            sx_ = -w / 2 + 120 + i * (w - 240) / 6
            c.drawRect(skia.Rect.MakeLTRB(sx_ - 40, -h / 2 - 60, sx_ + 40, -h / 2 - 46), paint((190, 190, 196), 0.8))
        c.restore()
        c.restore()


# ------------------------------------------------------------------ the FTC ribbon
class Ribbon(It):
    """A red ribbon laid across the three $300 tags: it runs out from x0 to x0 + L on cue, with $832 on its end."""
    z = 48

    def __init__(self, x0, y, L, h, t_in, t_done, label, t_label):
        super().__init__(t_in, None, None, True)
        self.x0, self.y, self.L, self.h, self.t_done, self.label, self.t_label = x0, y, L, h, t_done, label, t_label

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.y - 600, self.x0 + self.L + 500, self.y + self.h + 600)

    def cues(self):
        return [("slide", self.t_in, 0.2, {})]

    def draw(self, c, res, t):
        k = ease_in_out(ramp(t, self.t_in, max(0.05, self.t_done - self.t_in)))
        if k <= 0:
            return
        L = self.L * k
        r = skia.Rect.MakeLTRB(self.x0, self.y, self.x0 + L, self.y + self.h)
        c.drawRect(r.makeOffset(SX * 0.5, SY * 0.5), paint((0, 0, 0), 0.5, blur=12))
        c.drawRect(r, lin(0, r.top(), 0, r.bottom(), [(255, 90, 76), RED, (176, 32, 28)]))
        c.drawRect(skia.Rect.MakeLTRB(r.left(), r.top() + 10, r.right(), r.top() + 22), paint((255, 255, 255), 0.18))
        if t >= self.t_label:
            u = ease_out_cubic(ramp(t, self.t_label, 0.13))
            size = self.h * 0.66
            dtext(c, res, self.label, r.right() - 40, r.bottom() - self.h * 0.22, size, "lab",
                  paint((255, 250, 240), u), 0.02, "right")


# ------------------------------------------------------------------ the frame's own bands
class Band(Item):
    """Bottom: from y down, the couch in deep shade (opaque: nothing behind the captions). Top: a soft shade (the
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
            couch_base(c, res, res.view)
            c.restore()
            c.drawRect(r, lin(0, y0, 0, Hh, [(8, 4, 3, 180), (8, 4, 3, 210), (4, 2, 2, 232)], [0.0, 0.3, 1.0]))
        else:
            c.drawRect(r, lin(0, 0, 0, y0, [(4, 2, 2, 190), (8, 4, 3, 110)]))
        mk = lin(0, y0, 0, y1, [(0, 0, 0, 0), (0, 0, 0, 255)])
        mk.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(skia.Rect.MakeLTRB(0, min(y0, y1), W, max(y0, y1)), mk)
        c.restore()
        c.restore()


class Disclaimer(Item):
    """The fixed lines just under the scene, all film long."""
    z = 97

    def __init__(self, lines, frac_y=0.688, size_frac=0.0158, gap=0.024):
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
            dtext(c, res, s, x, y, fs, "note", paint((236, 230, 220), 0.95), 0.0, "center")
        c.restore()


# ------------------------------------------------------------------ the film
def build_film(doc):
    global DUR, FL_P
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    DUR = dur
    FL_P = math.ceil((dur - 0.5) * 30) / 30
    BOARD.make()
    look = dict(board="charcoal.png", bg=BG, grade=(1.02, 0.99, 1.0), grain=0.022, glow=0.12, vignette=0.45,
                curve=0.12, dim=DIM)
    film = Film(dur, fps=30, look=look)
    kit.use_look("night")
    film.fade_in, film.fade_out = 0.0, 0.0                       # the last frame IS the first frame
    film.room_tone = []
    add = film.add
    film._frames = []

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.5, zmax=1.0, radius=None):
        zw, zh = (RIGHT_F - LEFT_F) * FW / (x1 - x0), (BOT_F - TOP_F) * FH / (y1 - y0)
        z = min(zmax, zw, zh) * k
        film._frames.append((round(t, 2), round(zw, 3), round(zh, 3)))
        cx = (x0 + x1) / 2 + (0.5 - (LEFT_F + RIGHT_F) / 2) * FW / z
        cy = (y0 + y1) / 2 + (0.5 - (TOP_F + BOT_F) / 2) * FH / z
        film.cam(t, cx, cy, z, rot)
        lx, ly = light or ((x0 + x1) / 2, (y0 + y1) / 2)
        film.focus(t, lx, ly, radius or 0.78 * FH / z, strength)
        return z

    def sh(b, dx=0.0, dy=0.0):
        return (b[0] + dx, b[1] + dy, b[2] + dx, b[3] + dy)

    # ------------------------------------------------------------ word times
    t1_eight, t1_three = W(1, "Eight"), W(1, "three")
    t2_rent, t2_worth = W(2, "rent"), W(2, "worth")
    t3_take, t3_home, t3_no, t3_check = W(3, "take"), W(3, "home"), W(3, "No"), W(3, "check")
    t4_cong, t4_ex, t4_six, t4_week = W(4, "Congressional"), W(4, "example"), W(4, "sixteen"), W(4, "week")
    t5_fifty, t5_weeks = W(5, "fifty-two"), W(5, "weeks")
    t6_add, t6_eight = W(6, "Add"), W(6, "eight")
    t7_counted, t7_int, t7_two, t7_year = W(7, "Counted"), W(7, "interest"), W(7, "two"), W(7, "year")
    t8_cong, t8_prices, t8_two, t8_three, t8_times, t8_retail = W(8, "Congress"), W(8, "prices"), W(8, "two"), \
        W(8, "three"), W(8, "times"), W(8, "retail")
    t9_hand, t9_back, t9_any, t9_week = W(9, "hand"), W(9, "back"), W(9, "any"), W(9, "week")
    t10_pay, t10_yours, t10_five, t10_store = W(10, "pay"), W(10, "yours"), W(10, "five"), W(10, "store")
    t11_save, t11_six, t11_week = W(11, "save"), W(11, "sixteen"), W(11, "week")
    t12_nine, t12_buy, t12_out = W(12, "nineteen"), W(12, "buy"), W(12, "outright")
    t13_rent, t13_year, t13_pay = W(13, "rent"), W(13, "year"), W(13, "pay")

    # ============================================================ the world
    board = Couch()
    film.items[film.items.index(film.board)] = board
    film.board = board
    CX = 5600.0                                                  # column C
    clusters = {}
    SEAMS[:] = [(2560.0, -9000.0, 2560.0, 20000.0), (-9000.0, 2150.0, 2560.0, 2150.0),
                (-9000.0, 5560.0, 2560.0, 5560.0), (2560.0, 5420.0, 12000.0, 5420.0),
                (2560.0, 10330.0, 12000.0, 10330.0), (-9000.0, -4300.0, 12000.0, -4300.0),
                (-9000.0, 14550.0, 12000.0, 14550.0)]

    # ============================================================ A HOOK (frame 0; lines 1-2; the loop)
    tv = add(TV(-1670.0, -2730.0, 1430.0, -430.0, rows=[
        dict(text=F.HOOK_Q[0], dy=-1711.0, size=360.0, font="lab", track=0.03, max_w=2250.0),
        dict(text=F.HOOK_Q[1], dy=-1277.0, size=430.0, font="lab", track=0.03, max_w=2250.0),
    ], pulse=(t2_rent - 0.05, t2_worth - 0.05)))
    add(Tag(880.0, -300.0, 1040.0, 620.0, rows=[
        dict(text=F.TAG_TOP, dy=205.0, size=100.0, font="lab", kind="gink", track=0.04, max_w=590.0, dx=175.0),
        dict(text=F.TAG_PRICE, dy=495.0, size=280.0, font="fig", kind="ink", track=0.0, max_w=600.0, dx=175.0),
    ], rot=7.0, anchor=tv.knobs[1]))
    hook_w = add(Words(-120.0, 0.0, [
        dict(text=F.HOOK_BIG, dy=940.0, size=1020.0, font="fig", track=0.0, max_w=3100.0, kind="cream"),
        dict(text=F.HOOK_SUB, dy=1300.0, size=280.0, font="lab", track=0.1, max_w=3000.0, kind="cream"),
        dict(text=F.HOOK_SRC, dy=1540.0, size=140.0, font="note", track=0.02, max_w=3100.0, kind="dim"),
    ], w=3400.0, h=1700.0, away=(L(3) - 0.1, t13_rent)))
    add(Flash(-120.0, 940.0, F.HOOK_BIG, 1020.0, (t1_eight - 0.03,)))
    bA = (-1720.0, -2830.0, 1720.0, 1640.0)
    clusters["A"] = bA

    # ============================================================ B1 PITCH (line 3)
    add(Card(-150.0, 3360.0, 3000.0, 1180.0, LIME, rows=[
        dict(text=F.PITCH[0], dy=510.0, size=400.0, font="mark", kind="ink", track=0.0, max_w=2650.0),
        dict(text=F.PITCH[1], dy=990.0, size=400.0, font="mark", kind="ink", track=0.0, max_w=2650.0),
    ], t_in=t3_take - 0.12, rot=-2.5, seed=11, fluor=True))
    add(Card(130.0, 4520.0, 3000.0, 820.0, PINK, rows=[
        dict(text=" ".join(F.PITCH2), dy=560.0, size=360.0, font="mark", kind="ink", track=0.0, max_w=2700.0),
    ], t_in=t3_no - 0.1, rot=2.0, seed=12, fluor=True))
    add(Words(0.0, 0.0, [dict(text=F.PITCH_SRC, dy=5120.0, size=135.0, font="note", kind="dim", max_w=3200.0)],
              t_in=t3_no, w=3400.0, h=5200.0, away=(L(4) + 0.1, None)))
    bB1 = (-1720.0, 2650.0, 1720.0, 5170.0)
    clusters["B1"] = bB1

    # ============================================================ B2 SLIPS (lines 4-6, 10-12)
    SW_, SH_, GX, GY = 700.0, 300.0, 40.0, 36.0
    GX0, GY0 = -1460.0, 7960.0
    t_card_out = L(5) - 0.05
    add(Card(-60.0, 6640.0, 2900.0, 1380.0, WHITE_P, rows=[
        dict(text=F.CRS_CARD[0], dy=380.0, size=300.0, font="lab", kind="ink", track=0.08, max_w=2600.0),
        dict(text=F.CRS_CARD[1], dy=620.0, size=150.0, font="note", kind="gink", track=0.04, max_w=2600.0),
        dict(text=F.CRS_CARD[2], dy=930.0, size=165.0, font="note", kind="gink", track=0.02, max_w=2600.0),
        dict(text=F.CRS_CARD[3], dy=1200.0, size=250.0, font="lab", kind="ink", track=0.04, max_w=2600.0),
    ], t_in=t4_cong - 0.12, rot=1.8, seed=14, tape=True, away=(t4_six + 0.12, None)))
    wk = add(Card(0.0, 6560.0, 3000.0, 1150.0, ORANGE, rows=[
        dict(text=F.WEEK_CARD[0], dy=840.0, size=720.0, font="mark", kind="ink", track=0.0, align="right", dx=None),
        dict(text=F.WEEK_CARD[1], dy=840.0, size=420.0, font="mark", kind="ink", track=0.0, align="left", dx=None),
    ], t_in=t4_six - 0.12, rot=-1.5, seed=13, fluor=True, away=(t_card_out, None)))
    # centre the "$16 A WEEK" pair on the card: "$16" right-aligned at xm, "A WEEK" left-aligned after a gap
    w16, wwk, gap = mw(F.WEEK_CARD[0], 720.0, "mark"), mw(F.WEEK_CARD[1], 420.0, "mark"), 150.0
    xm = -(w16 + gap + wwk) / 2 + w16
    wk.rows[0]["dx"], wk.rows[0]["align"] = 1500.0 - xm, "right"
    wk.rows[1]["dx"], wk.rows[1]["align"] = xm + gap + 1500.0, "left"
    add(Words(0.0, 0.0, [dict(text=F.WEEK_SRC, dy=7330.0, size=135.0, font="note", kind="dim", max_w=3000.0)],
              t_in=t4_six, away=(t_card_out, None), w=3400.0, h=7400.0))
    # header, key, totals
    head = add(Words(0.0, 0.0, [
        dict(text=F.GRID_HEAD, dy=7810.0, size=330.0, font="fig", track=0.02, max_w=3000.0, ph=True, t=t5_fifty - 0.03),
    ], t_in=L(4) + 0.4, away=(L(11) - 0.1, None), w=3400.0, h=7900.0))
    add(Words(0.0, 0.0, [dict(text=F.GRID_KEY, dy=12470.0, size=130.0, font="note", kind="dim", max_w=2900.0,
                              t=t5_weeks)], t_in=t5_weeks, w=3400.0, h=12500.0))
    tot = add(Words(0.0, 0.0, [
        dict(text=F.TOTAL_EQ, dy=12920.0, size=330.0, font="lab", track=0.06, max_w=3000.0, t=t6_add - 0.05),
        dict(text=F.TOTAL_BIG, dy=13720.0, size=820.0, font="fig", track=0.0, max_w=3100.0, ph=True, t=t6_eight - 0.03),
    ], t_in=t6_add - 0.3, away=(t10_five - 0.35, None), w=3400.0, h=13800.0))
    add(Flash(0.0, 13720.0, F.TOTAL_BIG, 820.0, (t6_eight - 0.03,), away=(t10_five - 0.35, None)))
    add(Words(0.0, 0.0, [
        dict(text=F.EXTRA_BIG, dy=13330.0, size=820.0, font="fig", track=0.0, max_w=3100.0, kind="red", ph=True,
             t=t10_five - 0.03),
        dict(text=F.EXTRA_TXT, dy=13780.0, size=330.0, font="lab", track=0.06, max_w=3000.0, t=t10_five + 0.25),
    ], t_in=t10_five - 0.3, away=(L(11) + 0.6, None), w=3400.0, h=13800.0))
    # the grid
    deal0, deal1 = t5_fifty - 0.12, E(5) + 0.15
    deal = [deal0 + (deal1 - deal0) * (k / (F.WEEKS - 1)) ** 0.9 for k in range(F.WEEKS)]
    t_x0, t_line = t10_yours - 0.1, t10_pay
    t_x1 = L(11) - 0.05
    blue0, blue1 = t11_save + 0.05, t12_nine - 0.02
    blue = [blue0 + (blue1 - blue0) * (k / (F.SAVE_WEEKS - 1)) for k in range(F.SAVE_WEEKS)]
    t19 = t12_nine + 0.02
    PADX, PADY = 0.0, 8780.0
    add(Pad(PADX, PADY, 2100.0, 880.0, deal, L(4) + 0.5, t_amt=t4_six - 0.03))
    slips = add(Slips(GX0, GY0, SW_, SH_, GX, GY, deal, t_x0, t_x1, t_line, blue, t19, DUR - 0.9, src=(PADX, PADY - 60.0)))
    # the $300 label written in red marker over rows 2-3 (inside the store-price region)
    x_lbl, y_lbl = GX0 + slips.width() / 2, GY0 + 1 * (SH_ + GY) + SH_ + GY / 2 + 150
    add(Words(x_lbl, y_lbl, [dict(text=F.PRICE_LINE, dy=0.0, size=360.0, font="mark", kind="rink", rgb=RED_INK,
                                  track=0.0, max_w=2700.0, t=t10_pay + 0.25, wipe=0.55, halo=CANARY)],
              t_in=t10_pay, away=(t_x1, None), w=3000.0, h=400.0))
    # lines 11-12: the top slot
    add(Words(0.0, 0.0, [
        dict(text=" ".join(F.SAVE_TXT), dy=6260.0, size=420.0, font="lab", track=0.06, kind="blue", max_w=3000.0,
             t=t11_save - 0.05, glow=0.4),
        dict(text=F.SAVE_BIG, dy=7020.0, size=560.0, font="fig", track=0.0, kind="blue", max_w=3000.0, ph=True,
             t=t12_nine - 0.03, glow=0.5),
        dict(text=F.SAVE_EQ, dy=7440.0, size=330.0, font="lab", track=0.06, max_w=3000.0, t=t12_nine + 0.3),
        dict(text=F.SAVE_TXT2, dy=7830.0, size=360.0, font="lab", track=0.08, kind="blue", max_w=3000.0,
             t=t12_buy - 0.05, glow=0.4),
    ], t_in=t11_save - 0.35, away=(DUR - 0.9, None), w=3400.0, h=8000.0))
    bB2 = (-1720.0, 5900.0, 1720.0, 13950.0)
    clusters["B2"] = bB2

    # ============================================================ C1 APR (line 7)
    add(Card(CX, 12250.0, 3100.0, 2600.0, WHITE_P, rows=[
        dict(text=F.APR_ABOUT, dy=420.0, size=250.0, font="lab", kind="gink", track=0.14),
        dict(text=F.APR_BIG, dy=1270.0, size=880.0, font="fig", kind="rink", track=0.0, max_w=2750.0, ph=True,
             t=t7_two - 0.03),
        dict(text=F.APR_TXT[0], dy=1690.0, size=300.0, font="lab", kind="ink", track=0.06, max_w=2700.0, t=t7_two + 0.3),
        dict(text=F.APR_TXT[1], dy=2030.0, size=300.0, font="lab", kind="ink", track=0.06, max_w=2700.0, t=t7_two + 0.3),
        dict(text=F.APR_SRC, dy=2400.0, size=135.0, font="note", kind="gink", max_w=2750.0, t=t7_two + 0.3),
    ], t_in=t7_counted - 0.1, rot=1.2, seed=21, tape=True))
    bC1 = (CX - 1680.0, 10850.0, CX + 1680.0, 13650.0)
    clusters["C1"] = bC1

    # ============================================================ C2 FTC (line 8)
    TAGP = 1040.0
    tx = [CX - TAGP, CX, CX + TAGP]
    for i, x_ in enumerate(tx):
        add(Tag(x_, 8240.0, 1000.0, 560.0, rows=[
            dict(text=F.TAGS3[i], dy=410.0, size=280.0, font="fig", kind="ink", track=0.0, max_w=620.0, dx=150.0)],
            t_in=L(8) + 0.2 + 0.14 * i, rot=(-2.0, 1.0, 2.5)[i], seed=31 + i, sound=True))
    add(Ribbon(tx[0] - 500.0, 8640.0, F.MULT * TAGP, 230.0, t8_two - 0.1, t8_times + 0.1, F.HOOK_BIG, t8_times + 0.12))
    add(Words(CX, 0.0, [
        dict(text=F.FTC_SUB, dy=6260.0, size=260.0, font="lab", track=0.06, max_w=3000.0, t=t8_cong - 0.1),
        dict(text=F.FTC_BIG, dy=7260.0, size=900.0, font="fig", track=0.0, max_w=3000.0, ph=True, t=t8_two - 0.03),
        dict(text=F.FTC_TXT, dy=7690.0, size=320.0, font="lab", track=0.08, max_w=3000.0, t=t8_three + 0.1),
        dict(text=F.DEAL_MULT, dy=9330.0, size=300.0, font="lab", track=0.06, kind="red", max_w=3000.0,
             t=t8_retail - 0.05),
        dict(text=F.FTC_SRC, dy=9640.0, size=135.0, font="note", kind="dim", max_w=3000.0, t=t8_cong),
    ], t_in=L(8) - 0.3, w=3400.0, h=9700.0))
    bC2 = (CX - 1680.0, 5850.0, CX + 1680.0, 9760.0)
    clusters["C2"] = bC2

    # ============================================================ C3 LEASE (line 9)
    add(Card(CX, 3650.0, 2900.0, 2500.0, WHITE_P, rows=[
        dict(text=F.BACK_TXT[0], dy=420.0, size=280.0, font="lab", kind="gink", track=0.08, max_w=2600.0),
        dict(text=F.BACK_TXT[1], dy=1060.0, size=500.0, font="fig", kind="ink", track=0.0, max_w=2600.0),
        dict(text=F.BACK_TXT[2], dy=1620.0, size=500.0, font="fig", kind="bink", track=0.0, max_w=2600.0),
        dict(text=F.BACK_SUB, dy=2000.0, size=150.0, font="note", kind="ink", max_w=2600.0, t=t9_any),
        dict(text=F.BACK_SRC, dy=2290.0, size=130.0, font="note", kind="gink", max_w=2600.0, t=t9_any),
    ], t_in=t9_hand - 0.15, rot=-1.5, seed=41, tape=True))
    bC3 = (CX - 1550.0, 2300.0, CX + 1550.0, 5000.0)
    clusters["C3"] = bC3

    # ============================================================ camera
    bA_t = (-1720.0, -2830.0, 1720.0, 1640.0)
    z0 = frame(0.0, *bA_t, rot=-0.15, light=(-120.0, -700.0))
    frame(t1_three, *sh(bA_t, 0.0, 30.0), rot=-0.1, k=1.012, light=(-120.0, -500.0))
    frame(L(2) + 0.1, *sh(bA_t, 0.0, 10.0), rot=-0.05, k=1.04, light=TVC)
    frame(E(2) + 0.12, *sh(bA_t, 0.0, -20.0), rot=0.0, k=1.06, light=TVC)
    # B1 PITCH
    frame(L(3) + 0.3, *bB1, rot=0.12, light=(0.0, 3700.0))
    frame(E(3) + 0.05, *sh(bB1, 0.0, 60.0), rot=0.06, k=1.025, light=(0.0, 4200.0))
    # B2 top: the $16 card over the empty stretch
    b4 = (-1720.0, 5900.0, 1720.0, 9450.0)
    frame(L(4) + 0.35, *b4, rot=-0.1, light=(0.0, 6600.0))
    frame(E(4) + 0.02, *sh(b4, 0.0, 120.0), rot=-0.05, k=1.02, light=(0.0, 6800.0))
    # B2 the grid
    b5 = (-1720.0, 7520.0, 1720.0, 12350.0)
    frame(t5_fifty + 0.1, *b5, rot=0.05, light=(0.0, 9600.0), strength=0.42)
    frame(E(5) + 0.1, *sh(b5, 0.0, 60.0), rot=0.03, k=1.01, light=(0.0, 10000.0), strength=0.42)
    b6 = (-1720.0, 7560.0, 1720.0, 13950.0)
    frame(t6_eight + 0.1, *b6, rot=-0.06, light=(0.0, 11500.0), strength=0.4)
    frame(E(6) + 0.3, *sh(b6, 0.0, 40.0), rot=-0.03, k=1.02, light=(0.0, 11800.0), strength=0.4)
    # C1, C2, C3
    frame(L(7) + 0.35, *bC1, rot=0.1, light=(CX, 12200.0))
    frame(E(7) + 0.05, *sh(bC1, 0.0, 30.0), rot=0.06, k=1.03, light=(CX, 12300.0))
    frame(L(8) + 0.4, *bC2, rot=-0.08, light=(CX, 7600.0))
    frame(t8_times + 0.2, *sh(bC2, 0.0, 30.0), rot=-0.05, k=1.015, light=(CX, 8300.0))
    frame(E(8) + 0.1, *sh(bC2, 0.0, 45.0), rot=-0.03, k=1.025, light=(CX, 8500.0))
    frame(L(9) + 0.3, *bC3, rot=0.1, light=(CX, 3600.0))
    frame(E(9) + 0.05, *sh(bC3, 0.0, 25.0), rot=0.06, k=1.025, light=(CX, 3700.0))
    # back to the whole grid
    b10 = (-1720.0, 7560.0, 1720.0, 13950.0)
    frame(L(10) + 0.4, *b10, rot=-0.06, light=(0.0, 10700.0), strength=0.4)
    frame(E(10) + 0.1, *sh(b10, 0.0, 40.0), rot=-0.03, k=1.01, light=(0.0, 11000.0), strength=0.4)
    b11 = (-1720.0, 5850.0, 1720.0, 12360.0)
    frame(L(11) + 0.35, *b11, rot=0.06, light=(0.0, 8800.0), strength=0.4)
    frame(t12_nine + 0.2, *sh(b11, 0.0, 30.0), rot=0.04, k=1.01, light=(0.0, 8600.0), strength=0.4)
    frame(E(12) + 0.05, *sh(b11, 0.0, 50.0), rot=0.02, k=1.02, light=(0.0, 8400.0), strength=0.4)
    t_A = E(13) + 0.25
    frame(t_A, *bA_t, rot=-0.15, light=(-120.0, -700.0))

    def wob(t):
        hx = 7 * math.sin(t * 0.83 + 1.3) + 4 * math.sin(t * 1.71 + 0.2) + 2.5 * math.sin(t * 3.3)
        hy = 6 * math.sin(t * 0.67 + 2.1) + 3.5 * math.sin(t * 1.93 + 1.1) + 2 * math.sin(t * 2.9 + 0.5)
        hr = 0.12 * math.sin(t * 0.51 + 0.4) + 0.05 * math.sin(t * 1.37)
        return hx, hy, hr
    k0 = [k for k in film.cam_keys if k[0] == 0.0][0]
    w0 = wob(0.0)
    n0 = int(math.ceil((dur - 0.5) * 30))
    hold = [n / 30 for n in range(n0, int(math.floor(dur * 30)) + 1)] + [dur]
    assert E(13) + 0.1 < t_A < hold[0] - 0.05, ("no room for the loop", E(13), t_A, hold[0])
    for th_ in hold:
        w1 = wob(th_)
        film.cam_keys.append((th_, k0[1] + (w0[0] - w1[0]) / k0[3], k0[2] + (w0[1] - w1[1]) / k0[3], k0[3],
                              k0[4] + w0[2] - w1[2]))
    f0 = [x for x in film.focus_keys if x[0] == 0.0][0]
    film.focus(t_A, *f0[1:])
    film.focus(dur - 0.5, *f0[1:])
    film.focus(dur, *f0[1:])
    film._cam = None
    for th_ in hold:
        c0_, c1_ = film.camera(0.0), film.camera(th_)
        assert max(abs(a - b) for a, b in zip(c0_, c1_)) < 1e-3, (th_, c0_, c1_)

    add(Band(0.655, False))
    add(Band(0.058, True, soft=0.016))
    add(Disclaimer([F.SOURCES_TXT, F.DISCLAIMER_TXT]))

    # ============================================================ sound
    film.cue("impact", t1_eight - 0.02, 0.08)
    film.cue("impact", t4_six - 0.02, 0.07)
    film.cue("impact", t5_fifty - 0.02, 0.06)
    film.cue("impact", t6_eight - 0.02, 0.1)
    film.cue("boom", t7_two - 0.03, 0.12)
    film.cue("impact", t8_two - 0.02, 0.07)
    film.cue("impact", t10_five - 0.02, 0.09)
    film.cue("shimmer", t12_nine - 0.02, 0.1)
    film._deal = (deal[0] - 0.2, deal[-1])
    film._deal_t = [d_ for k_, d_ in enumerate(deal) if k_ % 2 == 0]
    film._swell = t7_two - 0.6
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
        if x["type"] in ("slide", "tick", "pencil", "ticks", "marker", "click", "stamp"):
            g = min(g, 0.12)
        if x["type"] not in ("whoosh", "boom", "riser") and any(-0.15 <= x["t"] - s0 <= 0.3 for s0 in starts if s0 > 0.5):
            g = min(g, 0.06)
        if x["type"] in ("slide", "tick", "pencil", "click", "shimmer", "ticks", "marker", "pop", "drop", "snip", "stamp") and \
                any(a_ - 0.05 <= x["t"] <= b_ for a_, b_ in spans):
            g = min(g, 0.05)
        film.sfx.append(dict(x, gain=round(g, 3)))
    film._z0 = z0
    film._clusters = clusters
    film._hits = dict(t0=0.0, l1=t1_eight + 0.3, l2=E(2) - 0.1, l3=E(3) - 0.1, l4=E(4) - 0.1, l5=E(5) + 0.1,
                      l6=E(6) - 0.1, l7=E(7) - 0.1, l8=E(8) - 0.1, l9=E(9) - 0.05, l10=E(10) - 0.1, l11=E(11) - 0.1,
                      l12=E(12) - 0.1, l13=E(13) - 0.1, loop=t_A, end=dur - 0.03)
    film._timing_report = T.report()
    return film


class Flash(It):
    """A brief warm flare over a figure already on screen (the hook $832 on 'Eight hundred')."""
    z = 52

    def __init__(self, x, y, text, size, times, away=None):
        super().__init__(-5.0, None, None, False)
        self.x, self.y, self.text, self.size, self.times, self.away = x, y, text, size, times, away

    def bounds(self, res):
        w = mw(self.text, self.size, "fig")
        return skia.Rect.MakeLTRB(self.x - w / 2 - 300, self.y - self.size, self.x + w / 2 + 300, self.y + 300)

    def draw(self, c, res, t):
        k = max([bump(t, tt, 0.06, 0.7) for tt in self.times] + [0.0]) * self.fade(t)
        if k <= 0.01:
            return
        p = paint((255, 236, 200), 0.55 * k, blur=self.size * 0.06)
        p.setBlendMode(skia.BlendMode.kPlus)
        dtext(c, res, self.text, self.x, self.y, self.size, "fig", p, 0.0, "center")
