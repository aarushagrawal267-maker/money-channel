"""169: DO F&O TRADERS MAKE MONEY? ONLY 0.5% PROFITED 5 YEARS.  Vertical Short (1080x1920) on this film's own world,
THE CHESS HALL AFTER THE LAST ROUND: a chess tournament hall at night seen from above, dark bottle-green felt
tablecloths in warm pools of pendant light, green-and-buff roll-up vinyl boards, boxwood Staunton pawns, gilded queens,
white carbon scoresheets written in pencil, chess clocks with blank grey LCD faces. Words in a heavy Indian didone
(Rozha One) and condensed caps (Asap Condensed); every figure comes from facts.py and lands whole on its spoken word
(never a rolling number).

  TRUE SCALE  1,000 pawns on a 25 x 40 mat = the 13.25 lakh traders who traded in all five years FY22-FY26 (1 pawn =
              1,325 traders): 656 topple and turn red (lost money every year), 5 become gold queens (profit every
              year), 339 stand (mixed years). 17 of 20 scoresheet rows lost (85% of trader-quarters); 22 of 25 red pawns
              walk on into FY25-FY26 (88% kept trading).
  Layout (x right, y down, world px):
      A   HOOK      question, 0.5%, a queen among toppled pawns                (x 0,     y -3200..700)    1, 12
      B   ROUNDS    13.25 LAKH TRADERS, five round cards FY22..FY26             (x 0,     y 1800..4050)    2
      C   MAT       1,000 pawns, the 656 card, the 5 card                       (x 5400,  y -1050..5800)   3-5
      D   LOSS      MORE THAN Rs 1.8 LAKH CRORE, a box of captured pawns         (x 5400,  y 6450..9800)    6
      E   FY26      87.7%, a vinyl strip filled red                             (x 5400,  y 10500..12750)  7
      F   SHEET     85%, a scoresheet of 20 rows                                (x 10800, y 9350..13350)   8
      G   ON        25 red pawns: 22 walk on, 3 stop; 88%                        (x 10800, y 4700..8550)    9
      H   SUM       BEFORE COSTS: -Rs 100 / +Rs 100, SUM Rs 0; costs tray; Rs 25,000 crore (x 10800, y -2350..3750) 10-11
Camera: A (frame 0) -> B -> whip right to C -> down column 2 (D, E) -> right to F -> up column 3 (G, H) -> a pull-back
over the whole hall and back into A; the last 0.5 s hold it frame by frame (handheld wobble cancelled), so the last
frame is the first.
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
BG = (10, 22, 16)
DIM = (3, 7, 5)                    # the spotlight dims towards the dark hall
CREAM = (246, 238, 216)            # type on the felt
MUTE = (196, 206, 188)
GOLD = (246, 196, 74)
RED = (236, 82, 66)
GREEN = (120, 214, 140)
INK = (26, 30, 28)                 # type on the white cards
INK_RED = (184, 36, 30)
INK_GOLD = (150, 104, 10)
INK_GREEN = (26, 120, 62)
INK_MUTE = (96, 102, 96)
SQ_G = (64, 112, 76)               # vinyl board squares
SQ_B = (222, 208, 166)
CARD = (248, 245, 236)
WALNUT = (84, 52, 30)
SHADOW = (2, 8, 5)

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.085, 0.632
LEFT_F, RIGHT_F = 0.068, 0.865
SX, SY = 12.0, 24.0                # the pendant lamps are overhead, a little behind: shadows fall down, slightly right

X1, X2, X3 = 0.0, 5400.0, 10800.0
SQ = 120.0                         # mat square
MX0 = X2 - F.COLS * SQ / 2         # mat left
MY0 = 0.0                          # mat top
PD = 0.80 * SQ                     # a standing pawn's base, seen from above
DUR = 45.0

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


def tinted(a, rgb=None):
    p = skia.Paint(AntiAlias=True)
    p.setAlphaf(max(0.0, min(1.0, a)))
    if rgb is not None:
        p.setColorFilter(skia.ColorFilters.Blend(col(rgb), skia.BlendMode.kModulate))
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


# ------------------------------------------------------------------ the felt, the lamps, the grade
def felt_base(c, res, v):
    c.drawRect(v, paint(BG, 1.0))
    tile_rect(c, tex(res, "felt", 1024), v, BOARD.FELT_W, None, pad=2.5 / max(1e-6, res.screen_scale))


class Felt(Item):
    """The board: bottle-green felt edge to edge, with the long tables' seams."""
    z = -100

    def __init__(self):
        super().__init__(-5.0, None, None, False)

    def draw(self, c, res, t):
        v = res.view
        felt_base(c, res, v)
        # the seams between the tables: a faint dark fold every column gap
        for xs in ((X1 + X2) / 2, (X2 + X3) / 2):
            if v.left() - 100 < xs < v.right() + 100:
                c.drawRect(skia.Rect.MakeLTRB(xs - 70, v.top(), xs + 70, v.bottom()), paint((4, 10, 7), 0.55, blur=40))
                c.drawRect(skia.Rect.MakeLTRB(xs - 6, v.top(), xs + 6, v.bottom()), paint((70, 110, 86), 0.25))


class Lamps(Item):
    """The pendant lamps' warm pools on the felt (added light), one per cluster."""
    z = -90

    def __init__(self, pools):
        super().__init__(-5.0, None, None, False)
        self.pools = pools                          # (x, y, r)

    def draw(self, c, res, t):
        v = res.view
        for (x, y, r) in self.pools:
            if x + r < v.left() or x - r > v.right() or y + r < v.top() or y - r > v.bottom():
                continue
            p = rad(x, y, r, [(255, 214, 150, 58), (255, 200, 130, 24), (255, 190, 120, 0)], [0.0, 0.55, 1.0])
            p.setBlendMode(skia.BlendMode.kPlus)
            c.drawCircle(x, y, r, p)


class Warm(Item):
    """A warm grade over everything: the pools of lamp light, the hall between them darker."""
    z = 88

    def __init__(self, pools):
        super().__init__(-5.0, None, None, False)
        self.pools = pools

    def draw(self, c, res, t):
        v = res.view
        lp_ = skia.Paint()
        lp_.setBlendMode(skia.BlendMode.kMultiply)
        c.saveLayer(v, lp_)
        base = (164, 160, 150)
        c.drawRect(v, paint(base, 1.0))
        lit = skia.Paint(AntiAlias=True)
        lit.setBlendMode(skia.BlendMode.kLighten)
        for (x, y, r) in self.pools:
            if x + r < v.left() or x - r > v.right() or y + r < v.top() or y - r > v.bottom():
                continue
            p = rad(x, y, r, [(255, 248, 236), (255, 248, 236), base], [0.0, 0.55, 1.0])
            p.setBlendMode(skia.BlendMode.kLighten)
            c.drawCircle(x, y, r, p)
        c.restore()


# ------------------------------------------------------------------ type
KIND = {
    "cream": dict(fill=CREAM, halo=0.7),
    "gold": dict(fill=GOLD, halo=0.7),
    "red": dict(fill=RED, halo=0.7),
    "green": dict(fill=GREEN, halo=0.7),
    "mute": dict(fill=MUTE, halo=0.7),
    "ink": dict(fill=INK, halo=0.0),
    "inkred": dict(fill=INK_RED, halo=0.0),
    "inkgold": dict(fill=INK_GOLD, halo=0.0),
    "inkgreen": dict(fill=INK_GREEN, halo=0.0),
    "inkmute": dict(fill=INK_MUTE, halo=0.0),
}


def draw_row(c, res, row, x, y, a, t):
    """One line of type: fill and (on the felt) a soft dark halo under it. t (lands): before it, ph=True draws a dashed
    blank where the figure goes; never a rolling number. Rows land whole."""
    text, size, font = row["text"], row["size"], row.get("font", "labb")
    track = row.get("track", 0.02)
    align = row.get("align", "left")
    if row.get("max_w"):
        size = min(size, fit(text, row["max_w"], font, track))
    st = KIND[row.get("kind", "cream")]
    rgb = row.get("rgb") or st["fill"]
    tl = row.get("t")
    w = mw(text, size, font, track)
    x0 = x - w / 2 if align == "center" else x - w if align == "right" else x
    if tl is not None and t < tl:
        if row.get("ph"):
            gp = paint(MUTE if st["halo"] else INK_MUTE, 0.55 * a, stroke=max(5.0, size * 0.035))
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
        dtext(c, res, text, x, yy + s * 0.03, s, font, paint((2, 6, 4), st["halo"] * aa, blur=max(3.0, s * 0.07)),
              track, align)
    if row.get("glow"):
        gp = paint(rgb, 0.45 * aa * row["glow"], blur=max(4.0, s * 0.07))
        dtext(c, res, text, x, yy, s, font, gp, track, align)
    dtext(c, res, text, x, yy, s, font, paint(rgb, 0.98 * aa), track, align)


class Words(It):
    """Rows of type. (x, y) = the anchor; rows: dict(text, dy, size, font, kind, t, ph, max_w, dx, align, t_off, glow)."""
    z = 70

    def __init__(self, x, y, rows, t_in=-5.0, away=None, t_out=None, w=3400.0, z=None):
        super().__init__(t_in, t_out, z, False)
        self.x, self.y, self.rows, self.away, self.w = x, y, list(rows), away, w

    def bounds(self, res):
        dys = [r["dy"] for r in self.rows] or [0.0]
        return skia.Rect.MakeLTRB(self.x - self.w / 2 - 600, self.y + min(dys) - 1400, self.x + self.w / 2 + 600,
                                  self.y + max(dys) + 500)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.2)
        if a <= 0.01:
            return
        for row in self.rows:
            draw_row(c, res, dict(row, align=row.get("align", "center")), self.x + row.get("dx", 0.0), self.y + row["dy"],
                     a, t)


class Card(It):
    """A white tournament card lying on the felt: paper, a thin double green rule, a soft shadow; rows drawn on it
    (dy from its top). lift: it pops in slightly large."""
    z = 60

    def __init__(self, x, y, w, h, rows, t_in, t_out=None, z=None, sound=True, rule=INK_GREEN, rot=0.0, away=None):
        super().__init__(t_in, t_out, z, sound)
        self.x, self.y, self.w, self.h, self.rows, self.rule, self.rot = x, y, w, h, list(rows), rule, rot
        self.away = away

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w / 2 - 300, self.y - self.h / 2 - 300, self.w + 600, self.h + 600)

    def cues(self):
        return [("pop", self.t_in, 0.12, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.12)
        if a <= 0.01:
            return
        e = 1.0 if self.t_in <= -1.0 else ease_out_cubic(ramp(t, self.t_in, 0.22))
        sc = 1.0 + 0.05 * (1 - e)
        c.save()
        c.translate(self.x, self.y)
        c.rotate(self.rot)
        c.scale(sc, sc)
        r = skia.Rect.MakeLTRB(-self.w / 2, -self.h / 2, self.w / 2, self.h / 2)
        soft_shadow(c, res, r.makeOffset(SX * 2, SY * 2), 0.85 * a, grow=0.05)
        c.saveLayer(r.makeOutset(40, 40), alpha_layer(a))
        c.drawRect(r, paint(CARD, 1.0))
        c.save()
        c.clipRect(r)
        tile_rect(c, tex(res, "paper", 1024), r, BOARD.PAPER_W, None, ox=self.x, oy=self.y, pad=2.0)
        c.restore()
        c.drawRect(r, lin(0, -self.h / 2, 0, self.h / 2, [(255, 255, 255, 30), (0, 0, 0, 0), (0, 0, 0, 22)],
                          [0.0, 0.6, 1.0]))
        if self.rule:
            c.drawRect(r.makeInset(40, 40), paint(self.rule, 0.85, stroke=10.0))
            c.drawRect(r.makeInset(62, 62), paint(self.rule, 0.55, stroke=4.0))
        for row in self.rows:
            draw_row(c, res, dict(row, align=row.get("align", "center")), row.get("dx", 0.0), -self.h / 2 + row["dy"],
                     1.0, t)
        c.restore()
        c.restore()


class Pen(It):
    """A pencil / marker stroke drawn on along a path: ring, strike, arrow, line. segs: ('m', x, y), ('l', x, y),
    ('o', cx, cy, rx, ry) ring."""
    z = 66

    def __init__(self, segs, t_in, dur=0.35, rgb=GOLD, width=30.0, t_out=None, away=None, sound=True, alpha=0.95,
                 halo=0.45, z=None):
        super().__init__(t_in, t_out, z, sound)
        self.dur, self.rgb, self.width, self.away, self.alpha, self.halo = dur, rgb, width, away, alpha, halo
        self.path = skia.Path()
        for s in segs:
            if s[0] == "m":
                self.path.moveTo(s[1], s[2])
            elif s[0] == "l":
                self.path.lineTo(s[1], s[2])
            elif s[0] == "o":                             # a hand-drawn ring: a little over one turn, slightly tilted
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
        if self.halo:
            p = paint((2, 6, 4), self.halo * a, stroke=self.width * 1.6, blur=self.width * 0.5)
            c.drawPath(seg, p)
        p = paint(self.rgb, self.alpha * a, stroke=self.width)
        c.drawPath(seg, p)


class Flash(It):
    """A brief bright flare over a figure already on screen."""
    z = 72

    def __init__(self, x, y, text, size, times, rgb=(255, 224, 150), font="fig", track=0.0, z=None, align="center"):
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


# ------------------------------------------------------------------ boards and pieces
def squares(c, res, x0, y0, cols, rows, sq, margin=60.0, a=1.0, light=True):
    """A roll-up vinyl board: a buff margin, green and buff squares, the vinyl grain multiplied over it."""
    r = skia.Rect.MakeXYWH(x0, y0, cols * sq, rows * sq)
    soft_shadow(c, res, r.makeOutset(margin, margin).makeOffset(SX, SY), 0.7 * a, grow=0.02)
    c.drawRect(r.makeOutset(margin, margin), paint((232, 224, 196), a))
    v = res.view
    c0 = max(0, int((v.left() - x0) // sq) - 1)
    c1 = min(cols - 1, int((v.right() - x0) // sq) + 1)
    r0 = max(0, int((v.top() - y0) // sq) - 1)
    r1 = min(rows - 1, int((v.bottom() - y0) // sq) + 1)
    pg, pb = paint(SQ_G, a), paint(SQ_B, a)
    for j in range(r0, r1 + 1):
        for i in range(c0, c1 + 1):
            c.drawRect(skia.Rect.MakeXYWH(x0 + i * sq, y0 + j * sq, sq + 0.6, sq + 0.6), pg if (i + j) % 2 else pb)
    mp = skia.Paint()
    mp.setBlendMode(skia.BlendMode.kMultiply)
    mp.setAlphaf(a)
    c.save()
    c.clipRect(r.makeOutset(margin, margin))
    tile_rect(c, tex(res, "vinyl", 512), r.makeOutset(margin, margin), BOARD.VINYL_W, mp, pad=2.0)
    c.restore()
    c.drawRect(r, paint((40, 70, 50), 0.8 * a, stroke=8.0))


def piece_up(c, res, x, y, d, a=1.0, kind="box", tint=None, lift=0.0):
    """A standing piece seen from above at (x, y), base d across: contact shadow, then the sprite."""
    sh = tex(res, "shadow", 128)
    shp = skia.Paint()
    shp.setColorFilter(skia.ColorFilters.Blend(col(SHADOW), skia.BlendMode.kSrcIn))
    shp.setAlphaf(max(0.0, min(1.0, 0.75 * a)))
    off = 1.0 + 1.5 * lift
    c.drawImageRect(sh, skia.Rect.MakeXYWH(x - d * 0.62 + SX * 0.5 * off, y - d * 0.62 + SY * 0.5 * off, d * 1.24,
                                           d * 1.24), SAMPLING, shp)
    name = {"box": "pawn_up", "eb": "pawn_eb", "queen": "queen"}[kind]
    img = tex(res, name, 192 if kind == "queen" else 160)
    s = d * (1 + 0.12 * lift)
    c.drawImageRect(img, skia.Rect.MakeXYWH(x - s / 2, y - s / 2, s, s), SAMPLING, tinted(a, tint))


def piece_down(c, res, x, y, length, ang, a=1.0, red=True, k=1.0):
    """A pawn lying on its side: its base near (x, y), its head along ang (degrees); k < 1 while it falls."""
    img = tex(res, "pawn_red" if red else "pawn_dn", 256)
    w = length * 0.5
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    sh = tex(res, "rshadow", 256)
    shp = skia.Paint()
    shp.setColorFilter(skia.ColorFilters.Blend(col(SHADOW), skia.BlendMode.kSrcIn))
    shp.setAlphaf(max(0.0, min(1.0, 0.6 * a)))
    L_ = length * (0.35 + 0.65 * k)
    c.drawImageRect(sh, skia.Rect.MakeLTRB(-L_ * 0.05 + 8, -w * 0.55 + 10, L_ * 1.02 + 8, w * 0.55 + 10), SAMPLING, shp)
    c.drawImageRect(img, skia.Rect.MakeLTRB(0, -w / 2, L_, w / 2), SAMPLING, tinted(a))
    c.restore()


class Mat(It):
    """THE TRUE-SCALE HERO: a 25 x 40 roll-up mat, one boxwood pawn per square (1,000). Each stands up on t_up, may
    topple on t_fall (it swings down along ang and turns red, lacquered: lost money every year) or become a gilded
    queen on t_queen (profit every year)."""
    z = 40
    FALL = 0.2

    def __init__(self, t_up, t_fall, t_queen, ang):
        super().__init__(-5.0, None, None, True)
        self.t_up, self.t_fall, self.t_queen, self.ang = t_up, t_fall, t_queen, ang

    def cx(self, i):
        return MX0 + SQ / 2 + SQ * i

    def cy(self, j):
        return MY0 + SQ / 2 + SQ * j

    def rect(self):
        return skia.Rect.MakeXYWH(MX0, MY0, F.COLS * SQ, F.ROWS * SQ)

    def bounds(self, res):
        return self.rect().makeOutset(400, 400)

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        squares(c, res, MX0, MY0, F.COLS, F.ROWS, SQ, margin=70.0, a=a)
        v = res.view
        c0 = max(0, int((v.left() - MX0) // SQ) - 1)
        c1 = min(F.COLS - 1, int((v.right() - MX0) // SQ) + 1)
        r0 = max(0, int((v.top() - MY0) // SQ) - 2)
        r1 = min(F.ROWS - 1, int((v.bottom() - MY0) // SQ) + 1)
        glow_pts = []
        for j in range(r0, r1 + 1):
            for i in range(c0, c1 + 1):
                k = j * F.COLS + i
                tu, tfl, tq = self.t_up[k], self.t_fall[k], self.t_queen[k]
                if t < tu:
                    continue
                x, y = self.cx(i), self.cy(j)
                e_up = ease_out_cubic(ramp(t, tu, 0.16))
                if t < tfl and t < tq:
                    piece_up(c, res, x, y - 30 * (1 - e_up), PD, a * min(1.0, e_up * 2.0), lift=1 - e_up)
                elif t >= tfl:
                    e = ramp(t, tfl, self.FALL)
                    g = e * e                                   # gravity: slow, then fast
                    if e < 1:
                        piece_up(c, res, x, y, PD, a * (1 - g))
                    ang = self.ang[k]
                    bx = x - 0.42 * SQ * math.cos(math.radians(ang))
                    by = y - 0.42 * SQ * math.sin(math.radians(ang))
                    piece_down(c, res, bx, by, 1.22 * SQ, ang, a * min(1.0, 0.2 + g), red=True, k=g)
                else:
                    e = ease_out_cubic(ramp(t, tq, 0.25))
                    if e < 1:
                        piece_up(c, res, x, y, PD, a * (1 - e))
                    piece_up(c, res, x, y, PD * 1.12, a * e, kind="queen", lift=0.6 * (1 - e))
                    glow_pts.append((x, y, e, tq))
        for (x, y, e, tq) in glow_pts:
            k_ = e * (0.55 + 0.45 * bump(t, tq, 0.05, 0.9))
            p = rad(x, y, SQ * 1.6, [(255, 214, 110, int(150 * k_)), (255, 200, 90, 0)])
            p.setBlendMode(skia.BlendMode.kPlus)
            c.drawCircle(x, y, SQ * 1.6, p)


class SmallBoard(It):
    """A small roll-up board (cols x rows squares) with no pieces of its own."""
    z = 35

    def __init__(self, x0, y0, cols, rows, sq, t_in=-5.0, margin=50.0, t_out=None, away=None):
        super().__init__(t_in, t_out, None, False)
        self.x0, self.y0, self.cols, self.rows, self.sq, self.margin, self.away = x0, y0, cols, rows, sq, margin, away

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x0, self.y0, self.cols * self.sq, self.rows * self.sq).makeOutset(300, 300)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.2)
        if a > 0.01:
            squares(c, res, self.x0, self.y0, self.cols, self.rows, self.sq, self.margin, a)


class Pieces(It):
    """Pieces that may move: each dict(kind='box'|'eb'|'queen'|'down'|'downbox', d, keys=[(t, x, y)], t_in, tint,
    ang, glow). Moving pieces lift a little while they travel."""
    z = 45

    def __init__(self, pieces, t_in=-5.0, t_out=None, away=None, sound=False):
        super().__init__(min([p.get("t_in", -5.0) for p in pieces] + [t_in]), t_out, None, sound)
        self.pieces = pieces
        self.away = away
        xs = [k[1] for p in pieces for k in p["keys"]]
        ys = [k[2] for p in pieces for k in p["keys"]]
        self.box = skia.Rect.MakeLTRB(min(xs) - 400, min(ys) - 400, max(xs) + 400, max(ys) + 400)

    def bounds(self, res):
        return self.box

    @staticmethod
    def pos(p, t):
        ks = p["keys"]
        if t <= ks[0][0]:
            return ks[0][1], ks[0][2], 0.0
        for (t0, x0, y0), (t1, x1, y1) in zip(ks, ks[1:]):
            if t < t1:
                u = ease_in_out((t - t0) / max(1e-6, t1 - t0))
                moving = 1.0 if (x0, y0) != (x1, y1) else 0.0
                return x0 + (x1 - x0) * u, y0 + (y1 - y0) * u, moving * math.sin(math.pi * u)
        return ks[-1][1], ks[-1][2], 0.0

    def draw(self, c, res, t):
        a0 = self.fade(t)
        if a0 <= 0.01:
            return
        for p in self.pieces:
            ti = p.get("t_in", -5.0)
            if t < ti:
                continue
            a = a0 * (1.0 if ti <= -1 else ease_out_cubic(ramp(t, ti, 0.18)))
            if p.get("t_out") is not None:
                a *= 1 - ramp(t, p["t_out"], 0.25)
            if a <= 0.01:
                continue
            x, y, lift = self.pos(p, t)
            kind = p.get("kind", "box")
            if kind in ("down", "downbox"):
                piece_down(c, res, x, y, p["d"], p.get("ang", 0.0), a, red=(kind == "down"))
            else:
                piece_up(c, res, x, y, p["d"], a, kind=kind, tint=p.get("tint"), lift=lift)
            if p.get("glow"):
                gp = rad(x, y, p["d"] * 1.4, [(255, 214, 110, int(130 * a)), (255, 200, 90, 0)])
                gp.setBlendMode(skia.BlendMode.kPlus)
                c.drawCircle(x, y, p["d"] * 1.4, gp)


class Coins(It):
    """Steel coins that slide along keys [(t, x, y)] (a little lift mid-way), each appears at its first key."""
    z = 50

    def __init__(self, coins, r=70.0, t_out=None):
        super().__init__(min(cn["keys"][0][0] for cn in coins), t_out, None, False)
        self.coins, self.r = coins, r
        xs = [k[1] for cn in coins for k in cn["keys"]]
        ys = [k[2] for cn in coins for k in cn["keys"]]
        self.box = skia.Rect.MakeLTRB(min(xs) - 400, min(ys) - 400, max(xs) + 400, max(ys) + 400)

    def bounds(self, res):
        return self.box

    def draw(self, c, res, t):
        a0 = self.fade(t)
        if a0 <= 0.01:
            return
        img = tex(res, "coin", 160)
        sh = tex(res, "shadow", 128)
        shp = skia.Paint()
        shp.setColorFilter(skia.ColorFilters.Blend(col(SHADOW), skia.BlendMode.kSrcIn))
        for cn in self.coins:
            if t < cn["keys"][0][0]:
                continue
            a = a0 * ease_out_cubic(ramp(t, cn["keys"][0][0], 0.12))
            if cn.get("t_out") is not None:
                a *= 1 - ramp(t, cn["t_out"], 0.2)
            if a <= 0.01:
                continue
            x, y, lift = Pieces.pos(cn, t)
            r = self.r * (1 + 0.25 * lift)
            shp.setAlphaf(0.7 * a)
            o = 1 + 2.5 * lift
            c.drawImageRect(sh, skia.Rect.MakeXYWH(x - r * 1.15 + SX * 0.5 * o, y - r * 1.15 + SY * 0.5 * o, r * 2.3,
                                                   r * 2.3), SAMPLING, shp)
            c.drawImageRect(img, skia.Rect.MakeXYWH(x - r, y - r, 2 * r, 2 * r), SAMPLING, tinted(a, cn.get("tint")))


class Clock(It):
    """A chess clock seen from above (decor): a dark body, two grey LCD windows showing dashes, two buttons, a little
    flag. No digits."""
    z = 30

    def __init__(self, x, y, w=900.0, rot=0.0):
        super().__init__(-5.0, None, None, False)
        self.x, self.y, self.w, self.rot = x, y, w, rot

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.w, 2 * self.w, 2 * self.w)

    def draw(self, c, res, t):
        w, h = self.w, self.w * 0.42
        c.save()
        c.translate(self.x, self.y)
        c.rotate(self.rot)
        r = skia.Rect.MakeLTRB(-w / 2, -h / 2, w / 2, h / 2)
        soft_shadow(c, res, r.makeOffset(SX * 2, SY * 2), 0.85, grow=0.06)
        c.drawRoundRect(r, h * 0.16, h * 0.16, paint((30, 30, 32), 1.0))
        c.drawRoundRect(r, h * 0.16, h * 0.16, lin(0, -h / 2, 0, h / 2, [(255, 255, 255, 34), (0, 0, 0, 0),
                                                                     (0, 0, 0, 60)]))
        for sgn in (-1, 1):
            lr = skia.Rect.MakeXYWH(sgn * w * 0.25 - w * 0.17, -h * 0.18, w * 0.34, h * 0.42)
            c.drawRoundRect(lr, 10, 10, paint((150, 162, 140), 1.0))
            c.drawRoundRect(lr, 10, 10, lin(0, lr.top(), 0, lr.bottom(), [(255, 255, 255, 40), (0, 0, 0, 30)]))
            for k in range(4):
                xx = lr.left() + lr.width() * (0.14 + 0.2 * k + (0.08 if k > 1 else 0))
                c.drawRect(skia.Rect.MakeXYWH(xx, lr.centerY() - 6, lr.width() * 0.12, 12), paint((40, 46, 40), 0.85))
            c.drawCircle(sgn * w * 0.25 - w * 0.03, lr.centerY() - 22, 6, paint((40, 46, 40), 0.85))
            c.drawCircle(sgn * w * 0.25 - w * 0.03, lr.centerY() + 22, 6, paint((40, 46, 40), 0.85))
            br = skia.Rect.MakeXYWH(sgn * w * 0.25 - w * 0.09, -h * 0.47, w * 0.18, h * 0.16)
            c.drawRoundRect(br, 8, 8, paint((200, 60, 50) if sgn < 0 else (60, 60, 64), 1.0))
        c.restore()


class Tray(It):
    """A walnut tray lined with green baize (the costs box, the captured-pieces box), seen from above."""
    z = 36

    def __init__(self, x, y, w, h, t_in=-5.0, label=None, label_size=200.0, t_out=None, away=None):
        super().__init__(t_in, t_out, None, False)
        self.x, self.y, self.w, self.h, self.label, self.ls, self.away = x, y, w, h, label, label_size, away

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w / 2 - 300, self.y - self.h / 2 - 300, self.w + 600, self.h + 600)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.2)
        if a <= 0.01:
            return
        r = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        soft_shadow(c, res, r.makeOffset(SX * 2, SY * 2), 0.9 * a, grow=0.05)
        c.drawRoundRect(r, 30, 30, paint(WALNUT, a))
        c.drawRoundRect(r, 30, 30, lin(r.left(), r.top(), r.right(), r.bottom(), [(255, 220, 180, 40), (0, 0, 0, 0),
                                                                              (0, 0, 0, 70)]))
        inner = r.makeInset(60, 60)
        c.drawRect(inner, paint((22, 50, 36), a))
        c.drawRect(inner, paint((0, 0, 0), 0.35 * a, stroke=26.0, blur=14.0))
        if self.label:
            dtext(c, res, self.label, self.x, r.top() + 46 + self.ls * 0.0, self.ls, "labb", paint((0, 0, 0), 0.0))


class Bar(It):
    """A vinyl strip of squares that fills red to frac on t_fill (the share of traders who lost money)."""
    z = 42

    def __init__(self, x0, y0, w, h, frac, t_fill, dur=0.5, n=20):
        super().__init__(-5.0, None, None, False)
        self.x0, self.y0, self.w, self.h, self.frac, self.t_fill, self.dur, self.n = x0, y0, w, h, frac, t_fill, dur, n

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x0, self.y0, self.w, self.h).makeOutset(300, 300)

    def draw(self, c, res, t):
        sq = self.w / self.n
        squares(c, res, self.x0, self.y0, self.n, max(1, int(round(self.h / sq))), sq, margin=40.0)
        k = ease_out_cubic(ramp(t, self.t_fill, self.dur)) if t >= self.t_fill else 0.0
        if k <= 0:
            return
        r = skia.Rect.MakeXYWH(self.x0, self.y0, self.w * self.frac * k, self.h)
        c.drawRect(r, paint(RED_FILL, 0.93))
        c.drawRect(r, lin(0, r.top(), 0, r.bottom(), [(255, 255, 255, 60), (255, 255, 255, 0), (0, 0, 0, 50)],
                          [0.0, 0.4, 1.0]))
        c.drawRect(skia.Rect.MakeLTRB(r.right() - 10, r.top() - 50, r.right() + 10, r.bottom() + 50),
                   paint(CREAM, 0.95 * min(1.0, k * 3)))


RED_FILL = (204, 52, 40)


class Sheet(It):
    """A white carbon scoresheet: printed heading and rule, two columns of rows; the results are written in pencil
    on their times (red for a loss)."""
    z = 55

    def __init__(self, x, y, w, h, results, times, head, t_in=-5.0):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.w, self.h, self.results, self.times, self.head = x, y, w, h, results, times, head

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w / 2 - 300, self.y - 300, self.w + 600, self.h + 600)

    def cues(self):
        return [("pencil", min(self.times) - 0.05, 0.12, {"dur": max(self.times) - min(self.times) + 0.3})]

    def row_xy(self, k):
        half = len(self.results) // 2
        colx = self.x - self.w / 2 + (0.25 if k < half else 0.75) * self.w
        top = self.y + 330.0
        rh = (self.h - 400.0) / half
        return colx, top + (k % half + 0.5) * rh, rh

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.2)
        if a <= 0.01:
            return
        r = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y, self.w, self.h)
        soft_shadow(c, res, r.makeOffset(SX * 2, SY * 2), 0.85 * a, grow=0.04)
        c.saveLayer(r.makeOutset(20, 20), alpha_layer(a))
        c.drawRect(r, paint(CARD, 1.0))
        c.save()
        c.clipRect(r)
        tile_rect(c, tex(res, "paper", 1024), r, BOARD.PAPER_W, None, ox=self.x, oy=self.y, pad=2.0)
        c.restore()
        ink = paint(INK_GREEN, 0.85, stroke=6.0)
        dtext(c, res, self.head, self.x, self.y + 205, 175.0, "labb", paint(INK_GREEN, 0.95), 0.06, "center")
        c.drawLine(r.left() + 60, self.y + 270, r.right() - 60, self.y + 270, paint(INK_GREEN, 0.9, stroke=10.0))
        half = len(self.results) // 2
        _, _, rh = self.row_xy(0)
        for k in range(half + 1):
            yy = self.y + 330.0 + k * rh
            c.drawLine(r.left() + 60, yy, r.right() - 60, yy, ink)
        c.drawLine(self.x, self.y + 300, self.x, self.y + 330 + half * rh, paint(INK_GREEN, 0.9, stroke=8.0))
        for k, (res_, tk) in enumerate(zip(self.results, self.times)):
            if t < tk:
                continue
            cx, cy, _ = self.row_xy(k)
            u = ramp(t, tk, 0.12)
            txt = F.F_LOSS if res_ else F.F_WIN
            size = rh * 0.86
            w_ = mw(txt, size, "pen")
            c.save()
            c.clipRect(skia.Rect.MakeLTRB(cx - w_ / 2 - 20, cy - size, cx - w_ / 2 + (w_ + 40) * u, cy + size))
            dtext(c, res, txt, cx, cy + size * 0.36, size, "pen", paint(INK_RED if res_ else (60, 62, 66), 0.95),
                  0.06, "center")
            c.restore()
        c.restore()


class RoundCards(It):
    """Five round cards in a row (ROUND 1 FY22 ... ROUND 5 FY26); each lights on its time (a gold rule, the year in
    ink) as a boxwood pawn walks along them."""
    z = 60

    def __init__(self, x, y, cw, ch, pitch, times):
        super().__init__(-5.0, None, None, True)
        self.x, self.y, self.cw, self.ch, self.pitch, self.times = x, y, cw, ch, pitch, times

    def cx(self, i):
        return self.x + (i - 2) * self.pitch

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 2.5 * self.pitch - 300, self.y - self.ch / 2 - 300, 5 * self.pitch + 600,
                                  self.ch + 600)

    def cues(self):
        return [("tick", tt, 0.1, {}) for tt in self.times]

    def draw(self, c, res, t):
        for i, ((rd, yr), tk) in enumerate(zip(F.B_ROUNDS, self.times)):
            x = self.cx(i)
            on = ease_out_cubic(ramp(t, tk, 0.18)) if t >= tk else 0.0
            r = skia.Rect.MakeXYWH(x - self.cw / 2, self.y - self.ch / 2 - 18 * on, self.cw, self.ch)
            soft_shadow(c, res, r.makeOffset(SX * 2, SY * 2 + 20 * on), 0.85, grow=0.05)
            c.drawRect(r, paint(CARD, 1.0))
            c.save()
            c.clipRect(r)
            tile_rect(c, tex(res, "paper", 1024), r, BOARD.PAPER_W, None, ox=x, oy=self.y, pad=2.0)
            c.restore()
            c.drawRect(r.makeInset(26, 26), paint(INK_GREEN, 0.8, stroke=6.0))
            if on > 0:
                c.drawRect(r.makeInset(14, 14), paint(INK_GOLD, on, stroke=24.0))
            ys = min(300.0, fit(yr, self.cw - 120, "fig"))
            dtext(c, res, yr, x, r.top() + 330, ys, "fig", paint(INK, 1.0), 0.0, "center")
            if on > 0:                                   # a green pencil tick under the year
                tp = skia.Path()
                tp.moveTo(x - 90, r.top() + 470)
                tp.lineTo(x - 25, r.top() + 535)
                tp.lineTo(x + 110, r.top() + 400)
                pm = skia.PathMeasure(tp, False)
                seg = skia.Path()
                pm.getSegment(0, pm.getLength() * on, seg, True)
                c.drawPath(seg, paint(INK_GREEN, 0.95, stroke=26.0))
        # the pawn that walks the rounds
        t0 = self.times[0] - 0.25
        if t >= t0:
            pos = 0.0
            for i, tk in enumerate(self.times):
                if t >= tk:
                    pos = float(i)
            k = len([tk for tk in self.times if t >= tk]) - 1
            if 0 <= k < 4:
                pos = k + ease_in_out(ramp(t, self.times[k] + 0.02, max(0.05, self.times[k + 1] - self.times[k] - 0.04)))
            pos = max(0.0, pos)
            x = self.x + (pos - 2) * self.pitch
            lift = math.sin(math.pi * (pos % 1.0)) if 0 < pos < 4 else 0.0
            a = ease_out_cubic(ramp(t, t0, 0.2))
            piece_up(c, res, x, self.y + self.ch / 2 + 190, 170.0, a, lift=lift)


# ------------------------------------------------------------------ the frame's own bands
class Band(Item):
    """Bottom: from y down, the felt in deep shade (opaque: nothing behind the captions). Top: a soft shade (the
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
            felt_base(c, res, res.view)
            c.restore()
            c.drawRect(r, lin(0, y0, 0, Hh, [(3, 8, 5, 214), (3, 7, 5, 232), (2, 5, 3, 244)], [0.0, 0.3, 1.0]))
        else:
            c.drawRect(r, lin(0, 0, 0, y0, [(2, 6, 4, 190), (3, 8, 5, 100)]))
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
        c.save()
        c.resetMatrix()
        fs = min([Hh * self.fs] + [fit(s, 0.78 * W, "note", 0.0) for s in self.lines])
        for i, s in enumerate(self.lines):
            x, y = 0.465 * W, Hh * (self.fy + i * self.gap)
            dtext(c, res, s, x, y, fs, "note", paint((0, 0, 0), 0.6, blur=fs * 0.25), 0.0, "center")
            dtext(c, res, s, x, y, fs, "note", paint((232, 236, 222), 0.95), 0.0, "center")
        c.restore()


# ------------------------------------------------------------------ the film
def build_film(doc):
    global DUR
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    DUR = dur
    BOARD.make()
    look = dict(board="charcoal.png", bg=BG, grade=(1.0, 1.01, 0.98), grain=0.02, glow=0.14, vignette=0.40,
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
    t1_zero, t1_profited, t1_running = W(1, "zero"), W(1, "profited"), W(1, "running")
    t2_count, t2_stayed, t2_all, t2_five, t2_years = W(2, "count"), W(2, "stayed"), W(2, "all"), W(2, "five"), \
        W(2, "years")
    t3_thousand, t3_pawns = W(3, "thousand"), W(3, "pawns")
    t4_six, t4_fifty, t4_lost, t4_every = W(4, "Six"), W(4, "fifty-six"), W(4, "lost"), W(4, "every")
    t5_five, t5_won = W(5, "five"), W(5, "won")
    t6_22, t6_lost, t6_one, t6_lakh, t6_rupees = W(6, "twenty-two"), W(6, "lost"), W(6, "one"), W(6, "lakh"), \
        W(6, "rupees")
    t7_26, t7_87, t7_still = W(7, "twenty-six"), W(7, "eighty-seven"), W(7, "still")
    t8_85, t8_quarters, t8_loss = W(8, "Eighty-five"), W(8, "quarters"), W(8, "loss")
    t9_88, t9_ten, t9_kept = W(9, "eighty-eight"), W(9, "ten"), W(9, "kept")
    t10_before, t10_zero, t10_loss, t10_gain = W(10, "Before"), W(10, "zero"), W(10, "loss"), W(10, "gain")
    t11_costs, t11_below, t11_25, t11_year = W(11, "Costs"), W(11, "below"), W(11, "twenty-five"), W(11, "year")
    t12_won = W(12, "won")

    # ============================================================ the world
    board = Felt()
    film.items[film.items.index(film.board)] = board
    film.board = board
    pools = [(X1, -1300, 3600), (X1, 3600, 3000), (X2, 1900, 4600), (X2, 8000, 3300), (X2, 11600, 3100),
             (X3, 11300, 3500), (X3, 6600, 3400), (X3, 700, 4000)]
    add(Lamps(pools))
    for (x, y, rot) in ((X1 - 300, 5500, -8), (X2 + 2650, 10050, 74), (X3 - 2700, 3900, 96), (X1 + 2700, -3900, -84),
                        (X3 + 400, 14100, 4), (X1 - 2650, 9000, 88)):
        add(Clock(x, y, 900.0, rot))
    clusters = {}

    # ============================================================ A HOOK (frame 0; line 1; the loop)
    q_size = min(600.0, fit(F.Q_TXT[0], 3250.0, "fig", 0.01))
    QY = -2520.0
    big = min(1300.0, fit(F.HOOK_BIG, 2250.0, "fig", 0.0))
    BIG_Y = -330.0
    big_x = X1 - 430.0
    hook_rows = [
        dict(text=F.Q_TXT[0], dy=QY, size=q_size, font="fig", kind="cream", track=0.01),
        dict(text=F.Q_TXT[1], dy=QY + q_size * 1.02, size=q_size, font="fig", kind="cream", track=0.01),
        dict(text=F.HOOK_BIG, dy=BIG_Y, size=big, font="fig", kind="gold", track=0.0, dx=big_x - X1, glow=0.6),
        dict(text=F.HOOK_KICK, dy=260.0, size=270.0, font="labb", kind="cream", track=0.05, max_w=3300.0),
        dict(text=F.HOOK_SRC, dy=520.0, size=160.0, font="note", kind="mute", track=0.04, max_w=3300.0),
    ]
    add(Words(X1, 0.0, hook_rows, w=3500.0))
    add(Flash(big_x, BIG_Y, F.HOOK_BIG, big, (t1_zero - 0.03,)))
    # the vignette: a gold queen on a 2 x 2 board, three toppled red pawns on the other squares
    vb_sq = 400.0
    vbx, vby = X1 + 1330.0 - vb_sq, -1480.0
    add(SmallBoard(vbx, vby, 2, 2, vb_sq, margin=40.0))
    vq = (vbx + 1.5 * vb_sq, vby + 1.5 * vb_sq)
    vig = [dict(kind="queen", d=330.0, keys=[(0.0, vq[0], vq[1])], glow=True)]
    for (i, j, ang) in ((0, 0, 42), (1, 0, 55), (0, 1, 30)):
        cx_, cy_ = vbx + (i + 0.5) * vb_sq, vby + (j + 0.5) * vb_sq
        bx = cx_ - 0.42 * vb_sq * math.cos(math.radians(ang))
        by = cy_ - 0.42 * vb_sq * math.sin(math.radians(ang))
        vig.append(dict(kind="down", d=1.2 * vb_sq, ang=ang, keys=[(0.0, bx, by)]))
    add(Pieces(vig))
    bA = (X1 - 1750.0, QY - q_size * 0.82 - 90.0, X1 + 1750.0, 640.0)
    clusters["A"] = bA

    # ============================================================ B THE FIVE ROUNDS (line 2)
    BH = 2750.0
    r_times = [t2_stayed + k * max(0.08, (t2_years + 0.15 - t2_stayed) / 4) for k in range(5)]
    add(Words(X1, 0.0, [
        dict(text=F.B_HEAD, dy=BH, size=440.0, font="fig", kind="cream", track=0.01, max_w=3300.0, t=t2_count - 0.1),
        dict(text=F.B_SUB, dy=BH + 330.0, size=250.0, font="labb", kind="gold", track=0.05, t=t2_count - 0.1),
        dict(text=F.B_SRC, dy=BH + 2080.0, size=170.0, font="note", kind="mute", track=0.05, t=t2_count - 0.1),
    ], w=3400.0))
    add(RoundCards(X1, BH + 1040.0, 620.0, 620.0, 690.0, r_times))
    bB = (X1 - 1750.0, BH - 440.0, X1 + 1750.0, BH + 2180.0)
    clusters["B"] = bB

    # ============================================================ C THE MAT (lines 3-5)
    n = F.PAWNS
    t_up = [0.0] * n
    t_fall = [1e9] * n
    t_queen = [1e9] * n
    rng = np.random.default_rng(169)
    ang = [0.0] * n
    up0 = t3_thousand - 0.25
    for k in range(n):
        j, i = divmod(k, F.COLS)
        t_up[k] = up0 + 0.85 * j / (F.ROWS - 1) + 0.004 * i + rng.uniform(0, 0.03)
        ang[k] = 62.0 + rng.uniform(-38, 38) + (12 if (i + j) % 2 else -12)
    fall0 = t4_six - 0.08
    fall_end = max(t4_fifty + 0.15, t4_lost - 0.05)
    for k in range(F.LOSS_PAWNS):                          # the first 656 squares, row by row: 26 rows and 6
        j, i = divmod(k, F.COLS)
        t_fall[k] = fall0 + (fall_end - fall0) * (j + i / F.COLS) / (F.LOSS_PAWNS / F.COLS) + rng.uniform(0, 0.03)
    QUEENS = [(29, 4), (31, 19), (34, 10), (36, 22), (38, 6)]  # (row, col): among the 344 still standing
    for q, (j, i) in enumerate(QUEENS):
        k = j * F.COLS + i
        assert k >= F.LOSS_PAWNS
        t_queen[k] = t5_five - 0.05 + 0.07 * q
    assert sum(1 for x in t_fall if x < 1e8) == F.LOSS_PAWNS and sum(1 for x in t_queen if x < 1e8) == F.WIN_PAWNS
    mat = add(Mat(t_up, t_fall, t_queen, ang))
    mr = mat.rect()
    film._mat_counts = dict(fallen=F.LOSS_PAWNS, queens=F.WIN_PAWNS, standing=F.MIXED_PAWNS)
    t_hd = t4_six - 0.12                                   # the heading changes from the scale to the 656
    add(Words(X2, 0.0, [
        dict(text=F.C_HEAD, dy=-500.0, size=560.0, font="fig", kind="cream", track=0.01, t=t3_thousand - 0.05,
             ph=True, t_off=t_hd),
        dict(text=F.C_EQ, dy=-170.0, size=290.0, font="labb", kind="gold", track=0.05, t=t3_pawns - 0.05,
             t_off=t_hd),
    ], w=3400.0))
    # line 4: 656 over the mat, its words beside it
    n656 = 640.0
    w656 = mw(F.C_LOSS_BIG, n656, "fig")
    tx4 = MX0 + w656 + 110.0
    lt = F.C_LOSS_TXT.split(" EVERY ")
    add(Words(MX0, 0.0, [
        dict(text=F.C_LOSS_BIG, dy=-150.0, size=n656, font="fig", kind="red", track=0.0, align="left",
             t=t4_six - 0.03, glow=0.4),
        dict(text=lt[0], dy=-600.0, size=250.0, font="labb", kind="cream", track=0.05, align="left", dx=tx4 - MX0,
             t=t4_six + 0.05),
        dict(text="EVERY " + lt[1], dy=-350.0, size=250.0, font="labb", kind="cream", track=0.05, align="left",
             dx=tx4 - MX0, t=t4_six + 0.05),
        dict(text=F.C_LOSS_SUB, dy=-150.0, size=165.0, font="note", kind="mute", track=0.05, align="left",
             dx=tx4 - MX0, t=t4_lost),
    ], w=3400.0))
    # line 5: rings round the queens, then the card below the mat
    for q, (j, i) in enumerate(QUEENS):
        add(Pen([("o", mat.cx(i), mat.cy(j), 105.0, 105.0)], t5_five + 0.05 + 0.07 * q, dur=0.3, width=16.0,
                rgb=GOLD, t_out=E(5) + 0.5, sound=(q == 0)))
    C5_Y = mr.bottom() + 560.0
    add(Card(X2, C5_Y, 3000.0, 820.0, [
        dict(text=F.C_WIN_BIG, dy=600.0, size=560.0, font="fig", kind="inkgold", track=0.0, dx=-1130.0,
             t=t5_five - 0.03, ph=True),
        dict(text=F.C_WIN_TXT, dy=380.0, size=245.0, font="labb", kind="ink", track=0.05, dx=-820.0, align="left",
             t=t5_five - 0.03),
        dict(text=F.C_WIN_SUB, dy=600.0, size=175.0, font="note", kind="inkmute", track=0.05, dx=-820.0,
             align="left", t=t5_won),
    ], t5_five - 0.15))
    bC3 = (X2 - 1750.0, -1050.0, X2 + 1750.0, mr.bottom() + 120.0)
    bC5 = (X2 - 1750.0, MY0 + 25 * SQ, X2 + 1750.0, C5_Y + 520.0)
    clusters["C"] = (X2 - 1750.0, -1050.0, X2 + 1750.0, C5_Y + 520.0)

    # ============================================================ D THREE YEARS OF LOSSES (line 6)
    D_TOP = 7050.0
    d_big = min(1150.0, fit(F.D_BIG, 2600.0, "fig"))
    add(Words(X2, 0.0, [
        dict(text=F.D_LBL, dy=D_TOP + 250.0, size=260.0, font="labb", kind="cream", track=0.05),
        dict(text=F.D_OVER, dy=D_TOP + 600.0, size=230.0, font="labb", kind="red", track=0.08, t=L(6) + 0.3),
        dict(text=F.D_BIG, dy=D_TOP + 600.0 + d_big * 0.92, size=d_big, font="fig", kind="red", track=0.0,
             t=t6_one - 0.03, ph=True, glow=0.4),
        dict(text=F.D_UNIT, dy=D_TOP + 600.0 + d_big * 0.92 + 470.0, size=420.0, font="fig", kind="cream",
             track=0.01, t=L(6) + 0.3),
        dict(text=F.D_SUB, dy=D_TOP + 600.0 + d_big * 0.92 + 790.0, size=210.0, font="labb", kind="cream",
             track=0.04, max_w=3300.0, t=t6_rupees - 0.05),
        dict(text=F.D_SRC, dy=D_TOP + 600.0 + d_big * 0.92 + 1030.0, size=160.0, font="note", kind="mute",
             track=0.05, t=t6_rupees - 0.05),
    ], w=3400.0))
    D_BOT = D_TOP + 600.0 + d_big * 0.92 + 1100.0
    TRAY_Y = D_BOT + 420.0
    add(Tray(X2, TRAY_Y, 3100.0, 640.0))
    cap = []
    rng2 = np.random.default_rng(6)
    t_cap0 = L(6) + 0.45
    cap_step = max(0.03, (t6_rupees - t_cap0) / 34)
    for q in range(34):
        tx = X2 - 1350.0 + rng2.uniform(0, 2700.0)
        ty = TRAY_Y - 150.0 + rng2.uniform(0, 300.0)
        tt = t_cap0 + q * cap_step
        cap.append(dict(kind="down", d=150.0, ang=float(rng2.uniform(0, 360)), t_in=tt,
                        keys=[(tt, tx, ty - 260.0), (tt + 0.2, tx, ty)]))
    add(Pieces(cap))
    film.cue("drop", t_cap0, 0.1)
    bD = (X2 - 1750.0, D_TOP - 50.0, X2 + 1750.0, TRAY_Y + 380.0)
    clusters["D"] = bD

    # ============================================================ E FY26 (line 7)
    E_TOP = bD[3] + 1300.0
    e_big = 1000.0
    add(Words(X2, 0.0, [
        dict(text=F.E_LBL, dy=E_TOP + 250.0, size=260.0, font="labb", kind="cream", track=0.05, t=L(7) - 0.2),
        dict(text=F.E_BIG, dy=E_TOP + 250.0 + e_big * 0.95, size=e_big, font="fig", kind="red", track=0.0,
             t=t7_87 - 0.03, ph=True, glow=0.4),
        dict(text=F.E_SUB, dy=E_TOP + 250.0 + e_big * 0.95 + 760.0, size=210.0, font="labb", kind="cream",
             track=0.04, max_w=3300.0, t=t7_still),
        dict(text=F.E_SRC, dy=E_TOP + 250.0 + e_big * 0.95 + 990.0, size=160.0, font="note", kind="mute",
             track=0.05, t=t7_still),
    ], w=3400.0))
    BAR_Y = E_TOP + 250.0 + e_big * 0.95 + 200.0
    add(Bar(X2 - 1600.0, BAR_Y, 3200.0, 320.0, float(F.LOSS_FY26_PCT) / 100, t7_87 - 0.05, dur=0.55))
    bE = (X2 - 1750.0, E_TOP - 50.0, X2 + 1750.0, E_TOP + 250.0 + e_big * 0.95 + 1060.0)
    clusters["E"] = bE

    # ============================================================ F THE SCORESHEET (line 8)
    F_TOP = bE[1] - 650.0
    f_big = 900.0
    add(Words(X3, 0.0, [
        dict(text=F.F_HEAD, dy=F_TOP + 250.0, size=260.0, font="labb", kind="cream", track=0.06),
        dict(text=F.F_BIG, dy=F_TOP + 250.0 + f_big * 0.95, size=f_big, font="fig", kind="red", track=0.0,
             t=t8_85 - 0.03, ph=True, glow=0.4),
        dict(text=F.F_TXT, dy=F_TOP + 250.0 + f_big * 0.95 + 360.0, size=270.0, font="labb", kind="cream",
             track=0.05, t=t8_85 + 0.1),
        dict(text=F.F_SUB, dy=F_TOP + 250.0 + f_big * 0.95 + 600.0, size=170.0, font="note", kind="mute",
             track=0.05, t=t8_quarters),
    ], w=3400.0))
    SHEET_Y = F_TOP + 250.0 + f_big * 0.95 + 760.0
    wins = {3, 11, 16}
    results = [k not in wins for k in range(F.SHEET_ROWS)]
    assert sum(results) == F.SHEET_LOSS
    s_t0 = L(8) - 0.25
    s_times = [s_t0 + k * max(0.05, (t8_loss - s_t0) / F.SHEET_ROWS) for k in range(F.SHEET_ROWS)]
    add(Sheet(X3, SHEET_Y, 3000.0, 2400.0, results, s_times, "SCORESHEET  \u00b7  " + F.F_ROW))
    bF = (X3 - 1750.0, F_TOP - 50.0, X3 + 1750.0, SHEET_Y + 2450.0)
    clusters["F"] = bF

    # ============================================================ G KEPT TRADING (line 9)
    G_TOP = 4700.0
    gs = 200.0
    GB_Y = G_TOP + 740.0
    lb_x0, rb_x0 = X3 - 1600.0, X3 + 600.0
    add(SmallBoard(lb_x0, GB_Y, 5, 5, gs, margin=40.0))
    add(SmallBoard(rb_x0, GB_Y, 5, 5, gs, margin=40.0))
    add(Words(X3, 0.0, [
        dict(text=F.G_HEAD, dy=G_TOP + 250.0, size=270.0, font="labb", kind="cream", track=0.05),
        dict(text=F.G_HEAD_SUB, dy=G_TOP + 520.0, size=170.0, font="note", kind="mute", track=0.05),
        dict(text="FY22\u2013FY24", dy=GB_Y + 5 * gs + 230.0, size=170.0, font="labb", kind="mute", track=0.05,
             dx=lb_x0 + 2.5 * gs - X3),
        dict(text="FY25\u2013FY26", dy=GB_Y + 5 * gs + 230.0, size=170.0, font="labb", kind="mute", track=0.05,
             dx=rb_x0 + 2.5 * gs - X3),
        dict(text=F.G_LEFT, dy=GB_Y + 5 * gs + 520.0, size=170.0, font="labb", kind="mute", track=0.06,
             t=t9_kept + 0.3),
    ], w=3400.0))
    movers = []
    stop = {4, 12, 20}
    t_go = t9_kept - 0.15
    sx_ = 0
    for q in range(F.CONT_N):
        j, i = divmod(q, 5)
        x0_, y0_ = lb_x0 + (i + 0.5) * gs, GB_Y + (j + 0.5) * gs
        tq = t_go + 0.025 * q
        if q in stop:
            x1_, y1_ = X3 - 260.0 + 260.0 * sx_, GB_Y + 5 * gs + 330.0
            sx_ += 1
            keys = [(L(9) - 0.3, x0_, y0_), (tq, x0_, y0_), (tq + 0.45, x1_, y1_)]
            movers.append(dict(kind="box", d=150.0, keys=keys, tint=(236, 150, 140), t_in=L(9) - 0.3))
        else:
            x1_, y1_ = rb_x0 + (i + 0.5) * gs, GB_Y + (j + 0.5) * gs
            keys = [(L(9) - 0.3, x0_, y0_), (tq, x0_, y0_), (tq + 0.5, x1_, y1_)]
            movers.append(dict(kind="box", d=150.0, keys=keys, tint=(236, 150, 140), t_in=L(9) - 0.3))
    add(Pieces(movers))
    film.cue("slide", t_go, 0.12)
    assert sum(1 for m in movers if m["keys"][-1][1] > X3 + 500) == F.CONT_ON
    g_big = 850.0
    G_NUM = GB_Y + 5 * gs + 600.0 + g_big * 0.92
    w88 = mw(F.G_BIG, g_big, "fig")
    g_x0 = X3 - (w88 + 90.0 + mw(F.G_TXT, 280.0, "labb", 0.05)) / 2
    add(Words(g_x0, 0.0, [
        dict(text=F.G_BIG, dy=G_NUM, size=g_big, font="fig", kind="gold", track=0.0, align="left", t=t9_88 - 0.03,
             ph=True, glow=0.4),
        dict(text=F.G_TXT, dy=G_NUM - 330.0, size=280.0, font="labb", kind="cream", track=0.05, dx=w88 + 90.0,
             align="left", t=t9_88 + 0.1),
        dict(text=F.G_SUB, dy=G_NUM - 60.0, size=200.0, font="labb", kind="mute", track=0.05, dx=w88 + 90.0,
             align="left", t=t9_88 + 0.1),
    ], w=3400.0))
    bG = (X3 - 1750.0, G_TOP - 50.0, X3 + 1750.0, G_NUM + 120.0)
    clusters["G"] = bG

    # ============================================================ H ZERO-SUM BEFORE COSTS, then the costs (10-11)
    H_TOP = -2350.0
    PL = (X3 - 1050.0, H_TOP + 1300.0)
    PR = (X3 + 1050.0, H_TOP + 1300.0)
    add(SmallBoard(X3 - 1400.0, H_TOP + 950.0, 4, 1, 700.0, margin=40.0))
    add(Pieces([dict(kind="box", d=300.0, keys=[(0.0, PL[0], PL[1])], tint=(240, 140, 128)),
                dict(kind="box", d=300.0, keys=[(0.0, PR[0], PR[1])], tint=(170, 236, 180))]))
    add(Coins([dict(keys=[(t10_loss - 0.1, PL[0] + 260.0, PL[1]), (t10_gain - 0.05, PR[0] - 260.0, PR[1])],
                    t_out=t11_costs + 0.1)], r=95.0))
    film.cue("slide", t10_loss - 0.1, 0.1)
    film.cue("click", t10_gain - 0.05, 0.1)
    add(Pen([("m", X3, H_TOP + 880.0), ("l", X3, H_TOP + 1720.0)], t10_before, dur=0.3, rgb=CREAM, width=18.0,
            sound=False))
    sum_y = H_TOP + 2650.0
    add(Words(X3, 0.0, [
        dict(text=F.H_HEAD, dy=H_TOP + 250.0, size=270.0, font="labb", kind="cream", track=0.06, t=t10_before - 0.05,
             t_off=t11_costs + 0.1),
        dict(text=F.H_LOSS, dy=H_TOP + 2150.0, size=380.0, font="labb", kind="red", track=0.02,
             dx=PL[0] - X3, t=t10_loss - 0.03),
        dict(text=F.H_GAIN, dy=H_TOP + 2150.0, size=380.0, font="labb", kind="green", track=0.02,
             dx=PR[0] - X3, t=t10_gain - 0.03),
        dict(text=F.H_SUM, dy=sum_y, size=480.0, font="fig", kind="cream", track=0.01, t=t10_zero - 0.03,
             t_off=t11_below - 0.05),
        dict(text=F.H_EX, dy=sum_y + 230.0, size=160.0, font="note", kind="mute", track=0.08, t=t10_zero),
        dict(text=F.I_SUM, dy=sum_y, size=480.0, font="fig", kind="red", track=0.01, max_w=3300.0,
             t=t11_below - 0.03),
    ], w=3400.0))
    quote = F.H_QUOTE
    qa, qb = quote[:quote.index("ACTIVITY") + len("ACTIVITY")], quote[quote.index("ACTIVITY") + len("ACTIVITY") + 1:]
    add(Words(X3, 0.0, [
        dict(text=qa, dy=H_TOP + 500.0, size=165.0, font="note", kind="mute", track=0.04, t=t10_zero + 0.1,
             t_off=t11_costs + 0.1),
        dict(text=qb + "  \u00b7  AUG 2026", dy=H_TOP + 700.0, size=165.0, font="note", kind="mute", track=0.04,
             t=t10_zero + 0.1, t_off=t11_costs + 0.1),
    ], w=3400.0))
    # line 11: chips slide from both pawns into the costs tray; the sum drops below zero; the yearly cost lands
    CT_Y = sum_y + 650.0
    add(Tray(X3, CT_Y, 2200.0, 520.0, t_in=t11_costs - 0.2))
    add(Words(X3 - 520.0, 0.0, [dict(text="COSTS", dy=CT_Y + 80.0, size=230.0, font="labb", kind="cream",
                                      track=0.15, t=t11_costs - 0.2)], w=1200.0))
    chips = []
    for q in range(6):
        src = PL if q % 2 == 0 else PR
        tt = t11_costs - 0.1 + 0.07 * q
        chips.append(dict(keys=[(tt, src[0] + (200.0 if q % 2 == 0 else -200.0), src[1] + 220.0),
                                (tt + 0.45, X3 + 120.0 + 165.0 * q, CT_Y + (-60.0 if q % 2 else 60.0))]))
    add(Coins(chips, r=80.0))
    film.cue("click", t11_costs, 0.1)
    i_big = min(620.0, fit(F.I_BIG, 3200.0, "fig"))
    I_Y = CT_Y + 380.0 + i_big * 0.95
    add(Words(X3, 0.0, [
        dict(text=F.I_BIG, dy=I_Y, size=i_big, font="fig", kind="gold", track=0.01, t=t11_25 - 0.03, ph=True,
             glow=0.3),
        dict(text=F.I_TXT, dy=I_Y + 320.0, size=260.0, font="labb", kind="cream", track=0.05, t=t11_25 + 0.1),
        dict(text=F.I_SUB, dy=I_Y + 560.0, size=170.0, font="note", kind="mute", track=0.04, max_w=3300.0,
             t=t11_year - 0.2),
        dict(text=F.I_SRC, dy=I_Y + 770.0, size=150.0, font="note", kind="mute", track=0.04, max_w=3300.0,
             t=t11_year - 0.2),
    ], w=3400.0))
    bH = (X3 - 1750.0, H_TOP - 50.0, X3 + 1750.0, sum_y + 320.0)
    bI = (X3 - 1750.0, H_TOP + 880.0, X3 + 1750.0, I_Y + 850.0)
    clusters["H"] = (X3 - 1750.0, H_TOP - 50.0, X3 + 1750.0, I_Y + 850.0)

    # ============================================================ camera
    z0 = frame(0.0, *bA, rot=-0.15, light=(X1, -1100.0), k=0.98)
    frame(t1_profited, *sh(bA, 0.0, 30.0), rot=-0.1, k=1.0, light=(X1, -900.0))
    frame(E(1) - 0.05, *sh(bA, 0.0, 120.0), rot=-0.05, k=1.015, light=(X1, -700.0))
    # B
    frame(L(2) + 0.35, *bB, rot=0.08, light=(X1, BH + 900.0))
    frame(t2_years + 0.1, *sh(bB, 0.0, 20.0), rot=0.04, k=1.02, light=(X1, BH + 1000.0))
    frame(E(2) + 0.25, *sh(bB, 0.0, 30.0), rot=0.02, k=1.03, light=(X1, BH + 1000.0))
    # C: the mat
    frame(L(3) + 0.3, *bC3, rot=-0.06, light=(X2, 1900.0), strength=0.32)
    frame(E(3) + 0.05, *sh(bC3, 0.0, 20.0), rot=-0.04, k=1.01, light=(X2, 1900.0), strength=0.32)
    bC4 = (X2 - 1750.0, -1000.0, X2 + 1750.0, 3300.0)
    frame(t4_six + 0.15, *bC4, rot=0.04, light=(X2, 1500.0), strength=0.34, anchor="top")
    frame(t4_every - 0.1, *sh(bC4, 0.0, 30.0), rot=0.03, k=1.015, light=(X2, 1500.0), strength=0.34, anchor="top")
    frame(E(4) + 0.12, *bC3, rot=0.0, light=(X2, 1900.0), strength=0.3)
    frame(L(5) + 0.15, *bC5, rot=-0.04, light=(X2, MY0 + 33 * SQ), strength=0.36)
    frame(E(5) + 0.3, *sh(bC5, 0.0, 30.0), rot=-0.02, k=1.04, light=(X2, MY0 + 33 * SQ), strength=0.36)
    # D, E
    frame(L(6) + 0.35, *bD, rot=-0.05, light=(X2, D_TOP + 1500.0))
    frame(E(6) + 0.05, *sh(bD, 0.0, 30.0), rot=-0.03, k=1.02, light=(X2, D_TOP + 1600.0))
    frame(L(7) + 0.3, *bE, rot=0.05, light=(X2, E_TOP + 1100.0), anchor="top")
    frame(E(7) + 0.2, *sh(bE, 0.0, 20.0), rot=0.03, k=1.02, light=(X2, E_TOP + 1100.0), anchor="top")
    # F, G, H
    frame(L(8) + 0.2, *bF, rot=-0.05, light=(X3, F_TOP + 2000.0))
    frame(E(8) + 0.05, *sh(bF, 0.0, 30.0), rot=-0.03, k=1.02, light=(X3, F_TOP + 2000.0))
    frame(L(9) + 0.3, *bG, rot=0.05, light=(X3, G_TOP + 1800.0))
    frame(E(9) + 0.2, *sh(bG, 0.0, 30.0), rot=0.03, k=1.02, light=(X3, G_TOP + 1800.0))
    frame(L(10) + 0.3, *bH, rot=-0.05, light=(X3, H_TOP + 1500.0))
    frame(E(10) + 0.05, *sh(bH, 0.0, 30.0), rot=-0.03, k=1.02, light=(X3, H_TOP + 1500.0))
    frame(t11_below + 0.1, *bI, rot=0.04, light=(X3, sum_y + 900.0))
    frame(E(11) + 0.1, *sh(bI, 0.0, 30.0), rot=0.03, k=1.02, light=(X3, sum_y + 900.0))
    # the pull-back over the whole hall, then back into A as '... every year?' ends
    wide = (X1 - 2000.0, -3300.0, X3 + 2000.0, 13600.0)
    t_wide = L(12) + 0.75
    frame(t_wide, *wide, rot=0.0, light=(X2, 5000.0), strength=0.12, radius=14000.0)
    t_A = max(E(12) + 0.15, t_wide + 0.9)
    frame(t_A, *bA, rot=-0.15, light=(X1, -1100.0), k=0.98)

    def wob(t):
        hx = 7 * math.sin(t * 0.83 + 1.3) + 4 * math.sin(t * 1.71 + 0.2) + 2.5 * math.sin(t * 3.3)
        hy = 6 * math.sin(t * 0.67 + 2.1) + 3.5 * math.sin(t * 1.93 + 1.1) + 2 * math.sin(t * 2.9 + 0.5)
        hr = 0.12 * math.sin(t * 0.51 + 0.4) + 0.05 * math.sin(t * 1.37)
        return hx, hy, hr
    k0 = [k for k in film.cam_keys if k[0] == 0.0][0]
    w0 = wob(0.0)
    n0 = int(math.ceil((dur - 0.5) * 30))
    hold = [m / 30 for m in range(n0, int(math.floor(dur * 30)) + 1)] + [dur]
    assert L(12) + 0.4 < t_A < hold[0] - 0.2, ("no room for the loop", L(12), t_A, hold[0])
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

    add(Warm(pools))
    add(Band(0.652, False))
    add(Band(0.058, True, soft=0.016))
    add(Disclaimer([F.SOURCES_TXT, F.DISCLAIMER_TXT]))

    # ============================================================ sound
    film.cue("impact", t1_zero - 0.02, 0.08)
    film.cue("ticks", up0 + 0.05, 0.1)
    film.cue("drop", fall0 + 0.05, 0.12)
    film.cue("shimmer", t5_five - 0.05, 0.12)
    film.cue("impact", t6_one - 0.02, 0.06)
    film.cue("impact", t7_87 - 0.02, 0.06)
    film.cue("impact", t8_85 - 0.02, 0.05)
    film.cue("impact", t9_88 - 0.02, 0.05)
    film.cue("stamp", t11_below - 0.02, 0.06)
    film.cue("impact", t11_25 - 0.02, 0.05)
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
    film._hits_sound = dict(up=sorted(t_up), falls=sorted(x for x in t_fall if x < 1e8),
                            queens=sorted(x for x in t_queen if x < 1e8), rounds=r_times,
                            cap=[p_["keys"][-1][0] for p_ in cap], sheet=s_times, go=t_go,
                            coin=(t10_loss - 0.1, t10_gain - 0.05), chips=[ch["keys"][-1][0] for ch in chips],
                            below=t11_below, wide=t_wide, t_A=t_A)
    film._z0 = z0
    film._clusters = clusters
    film._hits = dict(t0=0.0, l1=E(1) - 0.1, l2=E(2) - 0.05, l3=E(3) - 0.05, l4=E(4) - 0.05, l5a=t5_won + 0.1,
                      l5=E(5) + 0.2, l6=E(6) - 0.05, l7=E(7) - 0.05, l8=E(8) - 0.05, l9=E(9) + 0.1, l10=E(10) - 0.05,
                      l11=E(11) - 0.05, wide=t_wide, loop=t_A, end=dur - 0.03)
    film._timing_report = T.report()
    return film
