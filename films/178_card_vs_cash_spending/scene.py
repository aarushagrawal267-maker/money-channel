"""178: DO YOU SPEND MORE WITH A CREDIT CARD? ABOUT 2X, MIT FOUND.  Vertical Short (1080x1920) on this film's own
world, THE OPEN WALLET: a giant cognac saddle-leather wallet opened flat and seen from above under a warm desk lamp
at night; pebble grain, cream saddle-stitched pockets, a soft fold (the spine) between its two halves; silver-foil
heat-stamped figures, cream-printed labels and red-thread stitches as the pen; thermal receipts printed in mono,
kraft sealed-bid envelopes with red wax seals, stylised $1 notes (no portrait, no real note design), a matte-black
card with no brand, two paper game tickets (team name typed, no logo). Type: DM Serif Display (foil figures), Encode
Sans Condensed (labels), DM Mono (receipts), Nanum Pen Script (the handwritten limit). Every figure comes from
facts.py and lands whole on its spoken word (before it: a dashed blank; never a rolling number).

  TRUE SCALE  1 note = $1: the average cash bid is a grid of 29 notes, the average card bid a grid of 61 notes (3 a
              row, same note size, same pitch), side by side from one baseline. On line 8, red stitches outline two
              'cash stacks' of 29 notes inside the card grid (1x, 2x) with 3 notes to spare: 61 / 29 = 2.1x.
  Layout (x right, y down, world px; the left half of the wallet is x X1, the right half X2, the fold between):
      A   HOOK     pocket with two tickets: ONE GROUP BID ABOUT 2x, CASH OR CARD?    (X1, top)      1, 2, 14
      B   AUCTION  a receipt (the study), two sealed-bid envelopes                     (X1)           3, 4, 5
      C   NOTES    the two grids of $1 notes (true scale), 2.1x                         (X1, bottom)   6, 7, 8
      D   WHY      a receipt quoting the 1998 paper; the note and the card              (X2, bottom)   9, 10
      E   FINE     a receipt: the second test                                           (X2)           11
      F   LESSON   the card in its slot with a limit label; the week strip              (X2, top)      12, 13
Camera: A (frame 0) -> B -> C (ride up the card grid, then both) -> whip right across the fold to D -> up to E ->
up to F -> a glide left across the fold into A; the last 0.5 s holds it frame by frame (handheld wobble cancelled),
so the last frame is the first.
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
BG = (36, 20, 11)                  # under everything
CREAM = (248, 236, 212)            # printed labels on leather
CMUTE = (222, 196, 164)            # quieter cream
SIL1, SIL2, SIL3 = (255, 255, 255), (168, 176, 190), (236, 240, 246)
RED = (226, 62, 48)                # red thread
REDINK = (196, 34, 30)             # red ink on paper
INK = (34, 32, 30)                 # thermal print
INKM = (104, 100, 94)              # faint thermal print
KINK = (58, 34, 16)                # ink on kraft
PEN = (30, 54, 150)                # blue ballpoint
THREAD = (234, 214, 176)           # cream thread
SHADOW = (20, 10, 4)
DIM = (14, 7, 3)                   # the spotlight's falloff

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.085, 0.632
LEFT_F, RIGHT_F = 0.068, 0.865
X1, X2 = 0.0, 5200.0
SPINE = (X1 + X2) / 2
DUR = 40.0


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


def mix(a, b, k):
    return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))


def jit(seed, k):
    """A steady pseudo-random number in -1..1 for (seed, k)."""
    v = math.sin(seed * 12.9898 + k * 78.233) * 43758.5453
    return 2 * (v - math.floor(v)) - 1


def pad_px(res):
    return 2.5 / max(1e-6, res.screen_scale)


def soft_shadow(c, res, r, a, rgb=SHADOW, grow=0.10, dx=0.0, dy=0.0):
    p = skia.Paint(AntiAlias=True)
    p.setAlphaf(max(0.0, min(1.0, a)))
    p.setColorFilter(skia.ColorFilters.Blend(col(rgb), skia.BlendMode.kSrcIn))
    g = max(r.width(), r.height()) * grow
    c.drawImageRect(tex(res, "rshadow", 256), r.makeOffset(dx, dy).makeOutset(g * 0.6, g), SAMPLING, p)


def stitch_paint(rgb, a, width, dash=(36.0, 24.0), phase=0.0):
    p = paint(rgb, a, stroke=width)
    p.setStrokeCap(skia.Paint.kButt_Cap)
    p.setPathEffect(skia.DashPathEffect.Make(list(dash), phase))
    return p


def draw_stitches(c, path, a, rgb=THREAD, width=10.0, dash=(36.0, 24.0)):
    """Saddle stitching along a path: holes, a shadow, the thread."""
    hole = paint((24, 12, 6), 0.55 * a, stroke=width * 0.9)
    hole.setPathEffect(skia.DashPathEffect.Make([0.1, dash[0] + dash[1] - 0.1], -dash[0] * 0.5))
    c.drawPath(path, hole)
    c.save()
    c.translate(width * 0.35, width * 0.45)
    c.drawPath(path, stitch_paint((20, 10, 4), 0.45 * a, width * 1.05, dash))
    c.restore()
    c.drawPath(path, stitch_paint(rgb, 0.95 * a, width, dash))


class It(Item):
    """Item with AWAY windows: away = [(t_leave, t_back), ...]: hidden from t_leave (a 0.3 s fade) until t_back (a
    0.35 s fade back in; None = for good). (-10, t) = hidden until the camera arrives at t."""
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
            elif t1 is not None and t >= t1 and t < t1 + 0.35:
                k *= ramp(t, t1, 0.35)
        return k

    def visible(self, t):
        for t0, t1 in self._wins():
            if t0 + 0.32 <= t < (t1 if t1 is not None else 1e9):
                return False
        return t >= self.t_in - 0.01 and (self.t_out is None or t < self.t_out + 0.35)

    def appear(self, t, dur=0.25):
        return 1.0 if self.t_in <= -1.0 else ramp(t, self.t_in, dur)


# ------------------------------------------------------------------ the leather, the fold
def ground(c, res, v):
    c.drawRect(v, paint(BG, 1.0))
    tile_rect(c, tex(res, "leather", 1024), v, BOARD.LEATHER_TILE, None, ox=-300.0, oy=-500.0, pad=pad_px(res))


class Leather(Item):
    """The open wallet: leather everywhere, the soft fold of the spine between its two halves."""
    z = -100

    def __init__(self):
        super().__init__(-5.0, None, None, False)

    def draw(self, c, res, t):
        v = res.view
        ground(c, res, v)
        if v.left() < SPINE + 700 and v.right() > SPINE - 700:
            r = skia.Rect.MakeLTRB(SPINE - 600, v.top(), SPINE + 600, v.bottom())
            c.drawRect(r, lin(SPINE - 600, 0, SPINE + 600, 0,
                              [(0, 0, 0, 0), (0, 0, 0, 70), (255, 220, 180, 28), (0, 0, 0, 150), (255, 220, 180, 22),
                               (0, 0, 0, 60), (0, 0, 0, 0)], [0.0, 0.3, 0.42, 0.5, 0.56, 0.7, 1.0]))
            for dx in (-420.0, 420.0):                           # the stitch lines either side of the fold
                p = skia.Path()
                p.moveTo(SPINE + dx, v.top())
                p.lineTo(SPINE + dx, v.bottom())
                draw_stitches(c, p, 0.85)


class Pocket(It):
    """A leather pocket sewn onto the wallet: a face a shade lighter, a burnished cut edge on top (the mouth),
    saddle stitching round it, and its own shadow on the leather below."""
    z = 30

    def __init__(self, x0, y0, x1, y1, t_in=-5.0, inset=70.0, seed=1, z=None):
        super().__init__(t_in, None, z, False)
        self.b, self.inset, self.seed = (x0, y0, x1, y1), inset, seed

    def bounds(self, res):
        x0, y0, x1, y1 = self.b
        return skia.Rect.MakeLTRB(x0 - 300, y0 - 300, x1 + 300, y1 + 300)

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        x0, y0, x1, y1 = self.b
        r = skia.Rect.MakeLTRB(x0, y0, x1, y1)
        soft_shadow(c, res, r, 0.55 * a, grow=0.03, dx=40, dy=55)
        c.save()
        c.clipRect(r)
        tp = skia.Paint()
        tp.setAlphaf(a)
        tile_rect(c, tex(res, "leather", 1024), r, BOARD.LEATHER_TILE * 0.93, tp, ox=313.0 * self.seed,
                  oy=171.0 * self.seed, pad=pad_px(res))
        c.drawRect(r, paint((196, 124, 70), 0.16 * a))
        c.drawRect(r, lin(x0, y0, x1, y1, [(255, 230, 200, int(26 * a)), (0, 0, 0, 0), (0, 0, 0, int(40 * a))]))
        c.restore()
        # the cut edges: burnished dark, a hair of light just inside
        c.drawRect(r, paint((70, 36, 16), 0.9 * a, stroke=16))
        c.drawRect(r.makeInset(14, 14), paint((214, 150, 100), 0.35 * a, stroke=5))
        c.drawRect(skia.Rect.MakeLTRB(x0, y0 - 8, x1, y0 + 10), paint((240, 196, 150), 0.55 * a))
        k = self.inset
        p = skia.Path()
        p.addRect(skia.Rect.MakeLTRB(x0 + k, y0 + k, x1 - k, y1 - k))
        draw_stitches(c, p, a)


# ------------------------------------------------------------------ type
KIND = {"foil": SIL2, "cream": CREAM, "cmute": CMUTE, "ink": INK, "inkm": INKM, "red": REDINK, "kink": KINK,
        "pen": PEN, "rthread": RED}
FONT = {"foil": "fig", "cream": "lab", "cmute": "labs", "ink": "rcpt", "inkm": "rcpt", "red": "rcpt", "kink": "lab",
        "pen": "pen", "rthread": "lab"}
ON_LEATHER = ("foil", "cream", "cmute", "rthread")


def foil_paint(y, size, a):
    return lin(0, y - size * 0.75, 0, y + size * 0.05, [SIL1 + (int(255 * a),), SIL2 + (int(255 * a),),
                                                       SIL3 + (int(255 * a),)], [0.0, 0.55, 1.0])


def draw_row(c, res, row, x, y, a, t):
    """One line of type. t (lands): before it nothing (or ph: a dashed blank); never a rolling number. t_off fades a
    row out; t_back brings the placeholder back (the loop)."""
    text, size = row["text"], row["size"]
    kind = row.get("kind", "cream")
    font = row.get("font", FONT[kind])
    track = row.get("track", 0.0)
    align = row.get("align", "center")
    if row.get("max_w"):
        size = min(size, fit(text, row["max_w"], font, track))
    tl = row.get("t")
    back = row.get("t_back")
    if back is not None and tl is not None and t >= back:
        tl = 1e9                                           # the loop: the row is unset again
    if row.get("t_off") is not None and t >= row["t_off"] + 0.3:
        return
    w = mw(text, size, font, track)
    x0 = x - w / 2 if align == "center" else x - w if align == "right" else x
    if tl is not None and t < tl:
        if row.get("ph"):
            gp = paint(CMUTE if kind in ON_LEATHER else INKM, 0.5 * a, stroke=max(6.0, size * 0.035))
            gp.setPathEffect(skia.DashPathEffect.Make([size * 0.16, size * 0.11], 0.0))
            c.drawLine(x0, y + size * 0.04, x0 + w, y + size * 0.04, gp)
        return
    u = 1.0 if tl is None else ease_out_cubic(ramp(t, tl, 0.12))
    if row.get("t_off") is not None:
        u *= 1 - ramp(t, row["t_off"], 0.25)
    aa = a * u
    if aa <= 0.01:
        return
    c.save()
    printed = kind in ("ink", "inkm", "red")
    if tl is not None and t < tl + 0.2 and not printed:    # stamped in: a hair large, settling
        k = 1.0 + 0.06 * (1 - ramp(t, tl, 0.2))
        cy_ = y - size * 0.36
        cx_ = x0 + w / 2
        c.translate(cx_, cy_)
        c.scale(k, k)
        c.translate(-cx_, -cy_)
    if printed and tl is not None and t < tl + 0.16:       # printed: the line feeds out of the printer, top down
        k = ramp(t, tl, 0.16)
        c.clipRect(skia.Rect.MakeLTRB(x0 - 50, y - size * 1.1, x0 + w + 50, y - size * 1.1 + size * 1.5 * k))
    d = max(2.0, size * 0.03)
    if kind == "foil":                                     # heat-stamped foil: pressed in (dark upper rim), bright
        dtext(c, res, text, x - d * 0.6, y - d * 0.7, size, font, paint((20, 8, 2), 0.85 * aa), track, align)
        dtext(c, res, text, x + d * 0.6, y + d * 0.7, size, font, paint((255, 214, 170), 0.35 * aa), track, align)
        dtext(c, res, text, x, y, size, font, foil_paint(y, size, aa), track, align)
        if tl is not None and tl < t < tl + 0.9:           # the lamp catches the new foil
            g = ramp(t, tl, 0.9)
            gx = x0 - w * 0.2 + (w * 1.4) * g
            gp = lin(gx - size * 0.9, y - size, gx + size * 0.9, y, [(255, 255, 255, 0), (255, 255, 255, int(220 * aa)),
                                                                     (255, 255, 255, 0)])
            c.saveLayer(skia.Rect.MakeLTRB(x0 - 40, y - size * 1.1, x0 + w + 40, y + size * 0.3), None)
            dtext(c, res, text, x, y, size, font, paint((255, 255, 255), 1.0), track, align)
            gp.setBlendMode(skia.BlendMode.kSrcIn)
            c.drawRect(skia.Rect.MakeLTRB(x0 - 40, y - size * 1.1, x0 + w + 40, y + size * 0.3), gp)
            c.restore()
    elif kind in ON_LEATHER:                               # printed on leather
        dtext(c, res, text, x + d * 0.5, y + d * 0.7, size, font, paint((20, 8, 2), 0.55 * aa, blur=max(2.0, size * 0.03)),
              track, align)
        dtext(c, res, text, x, y, size, font, paint(row.get("rgb") or KIND[kind], 0.96 * aa), track, align)
    else:                                                  # ink on paper
        dtext(c, res, text, x, y, size, font, paint(row.get("rgb") or KIND[kind], 0.95 * aa), track, align)
    c.restore()


class Type(It):
    """Rows of type. (x, y) = the anchor; rows: dict(text, dy, size, kind, t, ph, max_w, dx, align, t_off, t_back)."""
    z = 70

    def __init__(self, x, y, rows, t_in=-5.0, t_out=None, w=3400.0, z=None, rot=0.0):
        super().__init__(t_in, t_out, z, False)
        self.x, self.y, self.rows, self.w, self.rot = x, y, list(rows), w, rot

    def bounds(self, res):
        dys = [r["dy"] for r in self.rows] or [0.0]
        dxs = [r.get("dx", 0.0) for r in self.rows] or [0.0]
        return skia.Rect.MakeLTRB(self.x + min(dxs) - self.w - 600, self.y + min(dys) - 1400,
                                  self.x + max(dxs) + self.w + 600, self.y + max(dys) + 500)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.2)
        if a <= 0.01:
            return
        if self.rot:
            c.save()
            c.translate(self.x, self.y)
            c.rotate(self.rot)
            c.translate(-self.x, -self.y)
        for row in self.rows:
            draw_row(c, res, row, self.x + row.get("dx", 0.0), self.y + row["dy"], a, t)
        if self.rot:
            c.restore()


# ------------------------------------------------------------------ paper, props
class Receipt(It):
    """A thermal receipt lying on the leather: zig-zag torn ends, a soft shadow, a slight curl of light."""
    z = 40

    def __init__(self, cx, y0, w, h, t_in=-5.0, rot=0.0, kind="thermal", teeth=True, rules=(), grow=()):
        super().__init__(t_in, None, None, False)
        self.cx, self.y0, self.w, self.h, self.rot, self.kind, self.teeth = cx, y0, w, h, rot, kind, teeth
        self.rules = list(rules)                       # (dy, t): dashed rules printed across
        self.grow = sorted(grow)                       # (t, h): the paper feeds out to h as each row prints
        self.hmax = max([h] + [g[1] for g in self.grow])

    def h_at(self, t):
        if not self.grow:
            return self.h
        h = self.h
        for (tk, hk) in self.grow:
            if t >= tk:
                h = h + (hk - h) * ease_out_cubic(ramp(t, tk, 0.16))
        return h

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.cx - self.w / 2 - 400, self.y0 - 400, self.cx + self.w / 2 + 400,
                                  self.y0 + self.hmax + 400)

    def path(self, h):
        x0, x1, y0, y1 = self.cx - self.w / 2, self.cx + self.w / 2, self.y0, self.y0 + h
        p = skia.Path()
        tooth = 46.0
        n = max(2, int(self.w / tooth))
        p.moveTo(x0, y0)
        for i in range(n):
            xa = x0 + (x1 - x0) * (i + 0.5) / n
            xb = x0 + (x1 - x0) * (i + 1) / n
            p.lineTo(xa, y0 + (18 if self.teeth else 0))
            p.lineTo(xb, y0)
        p.lineTo(x1, y1)
        for i in range(n):
            xa = x1 - (x1 - x0) * (i + 0.5) / n
            xb = x1 - (x1 - x0) * (i + 1) / n
            p.lineTo(xa, y1 - (18 if self.teeth else 0))
            p.lineTo(xb, y1)
        p.close()
        return p

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.3)
        if a <= 0.01:
            return
        c.save()
        c.translate(self.cx, self.y0)                  # pivot: top centre (as the rows' Type)
        c.rotate(self.rot)
        c.translate(-self.cx, -self.y0)
        h = self.h_at(t)
        p = self.path(h)
        b = p.computeTightBounds()
        soft_shadow(c, res, b, 0.7 * a, grow=0.025, dx=36, dy=48)
        c.drawPath(p, paint((247, 245, 239) if self.kind == "thermal" else (198, 157, 104), a))
        c.save()
        c.clipPath(p, skia.ClipOp.kIntersect, True)
        tp = skia.Paint()
        tp.setAlphaf(a)
        tile_rect(c, tex(res, self.kind, 512), b, BOARD.PAPER_TILE, tp, ox=self.cx * 0.31, oy=self.y0 * 0.17,
                  pad=pad_px(res))
        c.drawRect(b, lin(b.left(), 0, b.right(), 0, [(0, 0, 0, int(22 * a)), (255, 255, 255, 0), (0, 0, 0, 0),
                                                      (0, 0, 0, int(30 * a))], [0.0, 0.12, 0.85, 1.0]))
        c.restore()
        for (dy, tr) in self.rules:
            if t >= tr:
                rp = paint(INKM, 0.8 * a * ramp(t, tr, 0.15), stroke=9)
                rp.setStrokeCap(skia.Paint.kButt_Cap)
                rp.setPathEffect(skia.DashPathEffect.Make([30.0, 22.0], 0.0))
                c.drawLine(self.cx - self.w / 2 + 120, self.y0 + dy, self.cx + self.w / 2 - 120, self.y0 + dy, rp)
        c.restore()


class Envelope(It):
    """A kraft sealed-bid envelope: the closed flap's edge near the top, a red wax seal with SEALED BID round it.
    It slides in from below and settles."""
    z = 40

    def __init__(self, cx, cy, w, h, t_in, rot=0.0, seal_t=None):
        super().__init__(t_in, None, None, True)
        self.cx, self.cy, self.w, self.h, self.rot = cx, cy, w, h, rot
        self.seal_t = t_in if seal_t is None else seal_t      # the wax seal presses on

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.cx - self.w / 2 - 400, self.cy - self.h / 2 - 600, self.cx + self.w / 2 + 400,
                                  self.cy + self.h / 2 + 900)

    def cues(self):
        return [("slide", self.t_in, 0.32, {})]

    def offset(self, t):
        u = ease_out_cubic(ramp(t, self.t_in, 0.35))
        return (1 - u) * 520.0, u

    def draw(self, c, res, t):
        a = self.fade(t)
        dy, u = self.offset(t)
        a *= min(1.0, u * 1.6)
        if a <= 0.01:
            return
        c.save()
        c.translate(self.cx, self.cy + dy)
        c.rotate(self.rot)
        x0, y0, x1, y1 = -self.w / 2, -self.h / 2, self.w / 2, self.h / 2
        r = skia.Rect.MakeLTRB(x0, y0, x1, y1)
        soft_shadow(c, res, r, 0.75 * a, grow=0.03, dx=40, dy=55)
        c.drawRect(r, paint((198, 157, 104), a))
        c.save()
        c.clipRect(r)
        tp = skia.Paint()
        tp.setAlphaf(a)
        tile_rect(c, tex(res, "kraft", 512), r, BOARD.PAPER_TILE, tp, ox=self.cx * 0.13, pad=pad_px(res))
        fl = y0 + 170
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, fl), paint((176, 136, 86), 0.55 * a))       # the flap, folded over
        c.drawLine(x0, fl, x1, fl, paint((110, 74, 40), 0.7 * a, stroke=8))
        c.drawLine(x0, fl + 8, x1, fl + 8, paint((236, 206, 160), 0.4 * a, stroke=5))
        c.restore()
        c.drawRect(r, paint((120, 84, 46), 0.6 * a, stroke=6))
        # the wax seal over the flap's edge, pressed on at seal_t (a hair large, settling)
        if t < self.seal_t:
            c.restore()
            return
        ks = ease_out_cubic(ramp(t, self.seal_t, 0.18))
        sx, sy, sr = 0.0, fl, 120.0 * (1.35 - 0.35 * ks)
        a *= min(1.0, ks * 2.0)
        c.drawCircle(sx + 14, sy + 18, sr * 1.04, paint(SHADOW, 0.45 * a, blur=18))
        sp = skia.Path()
        for k in range(28):
            ang = 2 * math.pi * k / 28
            rr = sr * (1 + 0.06 * jit(int(self.cx), k))
            (sp.moveTo if k == 0 else sp.lineTo)(sx + rr * math.cos(ang), sy + rr * math.sin(ang))
        sp.close()
        c.drawPath(sp, rad(sx - 30, sy - 40, sr * 1.3, [(236, 78, 64, int(255 * a)), (170, 28, 24, int(255 * a)),
                                                        (120, 14, 12, int(255 * a))], [0.0, 0.6, 1.0]))
        c.drawCircle(sx, sy, sr * 0.62, paint((110, 12, 10), 0.6 * a, stroke=8))
        c.drawCircle(sx - 34, sy - 40, 22, paint((255, 190, 170), 0.35 * a))
        c.restore()


class Img(It):
    """A prepared image (note, card, ticket) lying on the leather with a soft shadow. slide=(dx, dy, t0, dur) moves
    it in from an offset; tap=t gives it a press (the card on a reader)."""
    z = 35

    def __init__(self, name, cx, cy, w, t_in=-5.0, rot=0.0, z=None, slide=None, tap=None, aspect=None, shadow=0.75,
                 drift=None):
        super().__init__(t_in, None, z, False)
        self.name, self.cx, self.cy, self.w, self.rot = name, cx, cy, w, rot
        self.aspect = aspect
        self.slide, self.tap, self.sh, self.drift = slide, tap, shadow, drift

    def h(self, res=None):
        return self.w / self.aspect

    def bounds(self, res):
        r = max(self.w, self.h()) * 0.8 + 900
        return skia.Rect.MakeLTRB(self.cx - r, self.cy - r, self.cx + r, self.cy + r)

    def pose(self, t):
        x, y, s = self.cx, self.cy, 1.0
        if self.slide:
            dx, dy, t0, d = self.slide
            u = ease_out_cubic(ramp(t, t0, d))
            x, y = x + dx * (1 - u), y + dy * (1 - u)
        if self.drift:                                     # (dx, dy, t0, dur): moves away (cash leaving the hand)
            dx, dy, t0, d = self.drift
            u = ease_in_out(ramp(t, t0, d))
            x, y = x + dx * u, y + dy * u
        if self.tap is not None:
            g = ramp(t, self.tap, 0.12) * (1 - ramp(t, self.tap + 0.12, 0.25))
            s = 1 - 0.05 * g
        return x, y, s

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.2)
        if a <= 0.01:
            return
        img = tex(res, self.name, 1024)
        x, y, s = self.pose(t)
        w, h = self.w * s, self.h() * s
        c.save()
        c.translate(x, y)
        c.rotate(self.rot)
        r = skia.Rect.MakeLTRB(-w / 2, -h / 2, w / 2, h / 2)
        soft_shadow(c, res, r, self.sh * a, grow=0.04, dx=34 * s, dy=46 * s)
        p = skia.Paint(AntiAlias=True)
        p.setAlphaf(a)
        c.drawImageRect(img, r, SAMPLING, p)
        c.restore()


ASPECT = {"note": 1024 / 436, "card": 1024 / 646, "ticket": 1024 / 420}


class Label(It):
    """A cream sticky label on the card: a slight lift at one corner (a soft shadow) and a handwritten line that
    writes on from left to right."""
    z = 45

    def __init__(self, cx, cy, w, h, rot, lines, t_in=-5.0):
        super().__init__(t_in, None, None, False)
        self.cx, self.cy, self.w, self.h, self.rot, self.lines = cx, cy, w, h, rot, lines   # (text, dy, size, t, dur)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.cx - self.w, self.cy - self.h, self.cx + self.w, self.cy + self.h)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.2)
        if a <= 0.01:
            return
        c.save()
        c.translate(self.cx, self.cy)
        c.rotate(self.rot)
        r = skia.Rect.MakeLTRB(-self.w / 2, -self.h / 2, self.w / 2, self.h / 2)
        soft_shadow(c, res, r, 0.8 * a, grow=0.05, dx=26, dy=36)
        c.drawRect(r, paint((250, 238, 196), a))
        c.drawRect(r, lin(0, -self.h / 2, 0, self.h / 2, [(255, 255, 255, int(40 * a)), (0, 0, 0, 0),
                                                          (120, 90, 30, int(36 * a))]))
        c.drawRect(skia.Rect.MakeLTRB(-self.w / 2, -self.h / 2, self.w / 2, -self.h / 2 + 60),
                   paint((230, 206, 140), 0.5 * a))
        for (text, dy, size, tw, dur) in self.lines:
            if t < tw:
                continue
            k = ramp(t, tw, dur)
            wd = mw(text, size, "pen")
            x0 = -self.w / 2 + 90
            c.save()
            c.clipRect(skia.Rect.MakeLTRB(x0 - 20, -self.h, x0 - 20 + (wd + 40) * k, self.h))
            dtext(c, res, text, x0, -self.h / 2 + dy, size, "pen", paint(PEN, 0.95 * a))
            c.restore()
        c.restore()


class Ticks(It):
    """The week strip: seven boxes printed on a receipt, a letter in each."""
    z = 46

    def __init__(self, cx, y0, bw, bh, days, t_in=-5.0):
        super().__init__(t_in, None, None, False)
        self.cx, self.y0, self.bw, self.bh, self.days = cx, y0, bw, bh, days

    def box(self, i):
        x0 = self.cx - self.bw * len(self.days) / 2 + i * self.bw
        return skia.Rect.MakeLTRB(x0 + 18, self.y0, x0 + self.bw - 18, self.y0 + self.bh)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.cx - self.bw * 4 - 300, self.y0 - 300, self.cx + self.bw * 4 + 300,
                                  self.y0 + self.bh + 300)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.2)
        if a <= 0.01:
            return
        for i, d in enumerate(self.days):
            r = self.box(i)
            c.drawRect(r, paint(INK, 0.85 * a, stroke=9))
            dtext(c, res, d, r.centerX(), r.top() + self.bh * 0.36, self.bh * 0.26, "rcpt", paint(INK, 0.9 * a),
                  align="center")


# ------------------------------------------------------------------ the true-scale notes
class NoteGrid(It):
    """n stylised $1 notes in a grid, 3 a row, from a baseline up (1 note = $1). Notes deal in one by one from t0
    to t1 (the last lands at t1); each drops in a hair large and settles. Cells fill left to right, row by row."""
    z = 38

    def __init__(self, cx, base_y, n, t0, t1, nw=500.0, gap=30.0, pitch=236.0, per=3, seed=1):
        super().__init__(-5.0, None, None, True)
        self.cx, self.by, self.n, self.t0, self.t1 = cx, base_y, n, t0, t1
        self.nw, self.nh, self.gap, self.pitch, self.per, self.seed = nw, nw / ASPECT["note"], gap, pitch, per, seed
        self.width = per * nw + (per - 1) * gap

    def cell(self, i):
        r, k = divmod(i, self.per)
        x = self.cx - self.width / 2 + k * (self.nw + self.gap) + self.nw / 2
        y = self.by - self.pitch * r - self.pitch / 2
        return x, y

    def cell_rect(self, i, grow=0.0):
        x, y = self.cell(i)
        return skia.Rect.MakeLTRB(x - self.nw / 2 - self.gap / 2 - grow, y - self.pitch / 2 - grow,
                                  x + self.nw / 2 + self.gap / 2 + grow, y + self.pitch / 2 + grow)

    def top(self):
        return self.by - self.pitch * math.ceil(self.n / self.per)

    def land(self, i):
        if self.n <= 1:
            return self.t1
        return self.t0 + (self.t1 - self.t0) * (i / (self.n - 1)) ** 0.85

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.cx - self.width / 2 - 300, self.top() - 400, self.cx + self.width / 2 + 300,
                                  self.by + 300)

    def cues(self):
        return []                                          # make_score.py: a paper flick per note

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        img = tex(res, "note", 1024)
        for i in range(self.n):
            tl = self.land(i)
            if t < tl - 0.10:
                break
            u = ease_out_cubic(ramp(t, tl - 0.10, 0.10))
            x, y = self.cell(i)
            s = 1.18 - 0.18 * u
            rot = 1.6 * jit(self.seed, i)
            c.save()
            c.translate(x + 6 * jit(self.seed + 3, i), y - (1 - u) * 60)
            c.rotate(rot)
            c.scale(s, s)
            r = skia.Rect.MakeLTRB(-self.nw / 2, -self.nh / 2, self.nw / 2, self.nh / 2)
            soft_shadow(c, res, r, 0.55 * a * u, grow=0.05, dx=16, dy=22)
            p = skia.Paint(AntiAlias=True)
            p.setAlphaf(a * min(1.0, u * 1.5))
            c.drawImageRect(img, r, SAMPLING, p)
            c.restore()


def cell_segments(grid, i0, i1, grow=24.0):
    """The outline of the cells i0..i1-1 of a grid as segments (edges shared by two cells dropped)."""
    edges = {}
    for i in range(i0, i1):
        r, k = divmod(i, grid.per)
        for e in (((k, r), (k + 1, r)), ((k, r + 1), (k + 1, r + 1)), ((k, r), (k, r + 1)), ((k + 1, r), (k + 1, r + 1))):
            edges[e] = edges.get(e, 0) + 1
    segs = []
    x_l = grid.cx - grid.width / 2 - grid.gap / 2
    cw = grid.nw + grid.gap

    def pt(k, r):
        return (x_l + k * cw, grid.by - r * grid.pitch)
    for (p0, p1), cnt in edges.items():
        if cnt == 1:
            segs.append((pt(*p0), pt(*p1)))
    return segs


class Outline(It):
    """Red-thread stitches round a group of notes, drawn on over dur."""
    z = 60

    def __init__(self, segs, t_in, dur=0.5, rgb=RED, t_out=None):
        super().__init__(t_in, t_out, None, True)
        self.segs, self.dur, self.rgb = segs, dur, rgb
        xs = [p[0] for s in segs for p in s]
        ys = [p[1] for s in segs for p in s]
        self.bb = (min(xs), min(ys), max(xs), max(ys))

    def bounds(self, res):
        x0, y0, x1, y1 = self.bb
        return skia.Rect.MakeLTRB(x0 - 200, y0 - 200, x1 + 200, y1 + 200)

    def cues(self):
        return []                                          # make_score.py: stitches

    def draw(self, c, res, t):
        a = self.fade(t)
        u = ramp(t, self.t_in, self.dur)
        if a <= 0.01 or u <= 0:
            return
        x0, y0, x1, y1 = self.bb
        c.save()
        c.clipRect(skia.Rect.MakeLTRB(x0 - 100, y1 - (y1 - y0 + 200) * ease_out_cubic(u) - 50, x1 + 100, y1 + 100))
        p = skia.Path()
        for (pa, pb) in self.segs:
            p.moveTo(*pa)
            p.lineTo(*pb)
        draw_stitches(c, p, a, rgb=self.rgb, width=30.0, dash=(60.0, 34.0))
        c.restore()


# ------------------------------------------------------------------ marks
class Mark(It):
    """A red-thread mark sewn on over dur: 'underline', 'tick', 'sting' (short radiating stitches)."""
    z = 75

    def __init__(self, kind, x, y, w, h, t_in, dur=0.35, width=16.0, rgb=RED, seed=1, n=6, t_out=None, t_back=None):
        super().__init__(t_in, t_out, None, True)
        self.kind, self.x, self.y, self.w, self.h, self.dur, self.width, self.rgb = kind, x, y, w, h, dur, width, rgb
        self.seed, self.n, self.t_back = seed, n, t_back

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - abs(self.w) - 400, self.y - abs(self.h) - 400, self.x + abs(self.w) + 400,
                                  self.y + abs(self.h) + 400)

    def cues(self):
        return []                                          # make_score.py: stitches

    def paths(self):
        out = []
        if self.kind == "underline":
            p = skia.Path()
            p.moveTo(self.x - self.w / 2, self.y)
            p.lineTo(self.x + self.w / 2, self.y + 6)
            out.append(p)
        elif self.kind == "tick":
            p = skia.Path()
            p.moveTo(self.x - self.w * 0.45, self.y - self.h * 0.05)
            p.lineTo(self.x - self.w * 0.10, self.y + self.h * 0.40)
            p.lineTo(self.x + self.w * 0.50, self.y - self.h * 0.50)
            out.append(p)
        else:                                              # sting: short strokes radiating round an ellipse
            for k in range(self.n):
                ang = 2 * math.pi * (k + 0.5 * jit(self.seed, k) * 0.4) / self.n - math.pi * 0.5
                r0x, r0y = self.w / 2 * 1.02, self.h / 2 * 1.06
                ln = 260 + 70 * jit(self.seed + 5, k)
                xa, ya = self.x + r0x * math.cos(ang), self.y + r0y * math.sin(ang)
                xb, yb = xa + ln * math.cos(ang), ya + ln * math.sin(ang)
                p = skia.Path()
                p.moveTo(xa, ya)
                p.lineTo((xa + xb) / 2 + 30 * math.cos(ang + 1.57), (ya + yb) / 2 + 30 * math.sin(ang + 1.57))
                p.lineTo(xb, yb)
                out.append(p)
        return out

    def draw(self, c, res, t):
        if self.t_back is not None and t >= self.t_back:
            return
        a = self.fade(t)
        u = ramp(t, self.t_in, self.dur)
        if u <= 0 or a <= 0.01:
            return
        from engine import partial_path
        for j, p in enumerate(self.paths()):
            k = u if self.kind != "sting" else ramp(u, 0.6 * j / max(1, len(self.paths())), 0.4)
            if k <= 0:
                continue
            draw_stitches(c, partial_path(p, k), a, rgb=self.rgb, width=self.width,
                          dash=(self.width * 2.6, self.width * 1.6))


class Rings(It):
    """Contactless rings: three arcs that grow out of the card and fade (a tap)."""
    z = 50

    def __init__(self, x, y, t_in, r0=120.0, r1=620.0, dur=0.7, rgb=(236, 240, 248)):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.r0, self.r1, self.dur, self.rgb = x, y, r0, r1, dur, rgb

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.r1 - 100, self.y - self.r1 - 100, self.x + self.r1 + 100,
                                  self.y + self.r1 + 100)

    def cues(self):
        return []                                          # make_score.py: the reader's beep

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        for k in range(3):
            u = ramp(t, self.t_in + 0.12 * k, self.dur)
            if u <= 0 or u >= 1:
                continue
            r = self.r0 + (self.r1 - self.r0) * ease_out_cubic(u)
            al = (1 - u) * a
            ov = skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)
            c.drawArc(ov, -50, 100, False, paint(self.rgb, 0.9 * al, stroke=26))


# ------------------------------------------------------------------ the lamp, the frame's own bands
class Lamp(Item):
    """A desk lamp at night: everything multiplied down to a warm dark, lifted back in a soft pool over each
    cluster (the lamp's circle)."""
    z = 88

    def __init__(self, pools):
        super().__init__(-5.0, None, None, False)
        self.pools = pools

    def draw(self, c, res, t):
        v = res.view
        lp_ = skia.Paint()
        lp_.setBlendMode(skia.BlendMode.kMultiply)
        c.saveLayer(v, lp_)
        c.drawRect(v, paint((128, 104, 92)))
        for (x, y, rx, ry, warm) in self.pools:
            if x + rx * 1.4 < v.left() or x - rx * 1.4 > v.right() or y + ry * 1.4 < v.top() or y - ry * 1.4 > v.bottom():
                continue
            c.save()
            c.translate(x, y)
            c.scale(rx / ry, 1.0)
            p = rad(-ry * 0.08, -ry * 0.10, ry * 1.35, [warm, mix(warm, (236, 214, 196), 0.45), (128, 104, 92, 0)],
                    [0.0, 0.58, 1.0])
            p.setBlendMode(skia.BlendMode.kLighten)
            c.drawRect(skia.Rect.MakeLTRB(-ry * 1.4, -ry * 1.4, ry * 1.4, ry * 1.4), p)
            c.restore()
        c.restore()


class Band(Item):
    """Bottom: from y down, the plain leather in deep shade (opaque: nothing behind the captions).
    Top: a faint shade (the player's icons)."""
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
            ground(c, res, res.view)
            c.restore()
            mp = paint((92, 74, 66), 1.0)
            mp.setBlendMode(skia.BlendMode.kMultiply)
            c.drawRect(r, mp)
            c.drawRect(r, lin(0, y0, 0, Hh, [(0, 0, 0, 70), (0, 0, 0, 120), (0, 0, 0, 160)], [0.0, 0.4, 1.0]))
        else:
            c.drawRect(r, lin(0, 0, 0, y0, [(0, 0, 0, 80), (0, 0, 0, 20)]))
        mk = lin(0, y0, 0, y1, [(0, 0, 0, 0), (0, 0, 0, 255)])
        mk.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(skia.Rect.MakeLTRB(0, min(y0, y1), W, max(y0, y1)), mk)
        c.restore()
        c.restore()


class Disclaimer(Item):
    """The fixed lines just under the scene, all film long, in light type on the shaded leather."""
    z = 97

    def __init__(self, lines, frac_y=0.684, size_frac=0.0150, gap=0.022):
        super().__init__(-5.0, None, None, False)
        self.lines, self.fy, self.fs, self.gap = lines, frac_y, size_frac, gap

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, Hh = size.width(), size.height()
        c.save()
        c.resetMatrix()
        fs = min([Hh * self.fs] + [fit(s, 0.76 * W, "labs", 0.02) for s in self.lines])
        for i, s in enumerate(self.lines):
            x, y = 0.465 * W, Hh * (self.fy + i * self.gap)
            dtext(c, res, s, x, y, fs, "labs", paint((0, 0, 0), 0.6, blur=fs * 0.2), 0.02, "center")
            dtext(c, res, s, x, y, fs, "labs", paint((244, 232, 214), 0.95), 0.02, "center")
        c.restore()


# ------------------------------------------------------------------ the film
def build_film(doc):
    global DUR
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    DUR = dur
    BOARD.make()
    look = dict(board="charcoal.png", bg=BG, grade=(1.03, 1.0, 0.96), grain=0.016, glow=0.12, vignette=0.30,
                curve=0.10, dim=DIM)
    film = Film(dur, fps=30, look=look)
    kit.use_look("charcoal")
    film.fade_in, film.fade_out = 0.0, 0.0                       # the last frame IS the first frame
    film.room_tone = []
    add = film.add
    film._frames = []

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.26, zmax=1.6, radius=None):
        zw, zh = (RIGHT_F - LEFT_F) * FW / (x1 - x0), (BOT_F - TOP_F) * FH / (y1 - y0)
        z = min(zmax, zw, zh) * k
        film._frames.append((round(t, 2), round(zw, 3), round(zh, 3)))
        cx = (x0 + x1) / 2 + (0.5 - (LEFT_F + RIGHT_F) / 2) * FW / z
        cy = (y0 + y1) / 2 + (0.5 - (TOP_F + BOT_F) / 2) * FH / z
        film.cam(t, cx, cy, z, rot)
        lx, ly = light or ((x0 + x1) / 2, (y0 + y1) / 2)
        film.focus(t, lx, ly, radius or 0.85 * FH / z, strength)
        return z

    def sh(b, dx=0.0, dy=0.0):
        return (b[0] + dx, b[1] + dy, b[2] + dx, b[3] + dy)

    def mid(b):
        return ((b[0] + b[2]) / 2, (b[1] + b[3]) / 2)

    # ------------------------------------------------------------ word times
    t1_twice, t1_same = W(1, "twice"), W(1, "same")
    t2_diff, t2_how, t2_winner, t2_pay = W(2, "difference"), W(2, "how"), W(2, "winner"), W(2, "pay")
    t3_mit, t3_students, t3_sealed, t3_bids = W(3, "M.I.T"), W(3, "students"), W(3, "sealed"), W(3, "bids")
    t3_sold, t3_tickets = W(3, "sold-out"), W(3, "tickets")
    t4_half, t4_winner, t4_cash = W(4, "Half"), W(4, "winner"), W(4, "cash")
    t5_other, t5_credit = W(5, "other"), W(5, "credit")
    t6_cash, t6_twenty = W(6, "Cash"), W(6, "twenty-nine")
    t7_card, t7_sixty = W(7, "Card"), W(7, "sixty-one")
    t8_more, t8_double, t8_same = W(8, "More"), W(8, "double"), W(8, "same")
    t9_research, t9_pain = W(9, "Researchers"), W(9, "pain")
    t10_stings, t10_leaves, t10_tap, t10_less = W(10, "stings"), W(10, "leaves"), W(10, "Tapping"), W(10, "less")
    t11_small, t11_study, t11_gap, t11_always = W(11, "small"), W(11, "study"), W(11, "gap"), W(11, "always")
    t12_set, t12_limit, t12_tap = W(12, "set"), W(12, "limit"), W(12, "tap")
    t13_check, t13_week = W(13, "check"), W(13, "week")

    board = Leather()
    film.items[film.items.index(film.board)] = board
    film.board = board
    owners = {}

    def own_since(key, mark):
        done = {id(i) for v in owners.values() for i in v}
        for it in film.items[mark:]:
            if isinstance(it, It) and id(it) not in done:
                owners.setdefault(key, []).append(it)

    pools = []

    # ============================================================ A HOOK (frame 0; lines 1-2; the loop)
    mark = len(film.items)
    A_TOP = -16200.0
    t_resetA = L(5)                                          # A is away: its line-2 marks quietly reset
    add(Img("ticket", X1 - 560, A_TOP + 420, 1560, rot=-5.0, aspect=ASPECT["ticket"], z=25))
    add(Img("ticket", X1 + 600, A_TOP + 380, 1560, rot=4.0, aspect=ASPECT["ticket"], z=26))
    add(Pocket(X1 - 1900, A_TOP + 760, X1 + 1900, A_TOP + 4420, seed=1))
    add(Img("note", X1 - 1290, A_TOP + 2520, 840, rot=-9.0, aspect=ASPECT["note"], z=36))
    add(Img("card", X1 + 1300, A_TOP + 2520, 790, rot=8.0, aspect=ASPECT["card"], z=36))
    add(Type(X1, A_TOP, [
        dict(text=F.A_KICK, dy=1300, size=250, kind="cream", font="labs", track=0.06, max_w=3300),
        dict(text=F.A_BIG_PRE, dy=1720, size=270, kind="cream", track=0.03, max_w=3300),
        dict(text=F.A_BIG, dy=3000, size=1300, kind="foil", max_w=1560),
        dict(text=F.A_CASH, dx=-1290, dy=3120, size=240, kind="cream", track=0.08, t=t2_how, t_back=t_resetA),
        dict(text=F.A_CARD, dx=1300, dy=3120, size=240, kind="cream", track=0.08, t=t2_winner, t_back=t_resetA),
        dict(text=F.A_Q, dy=3760, size=540, kind="foil", font="lab", max_w=3300, track=0.01),
        dict(text=F.A_SRC, dy=4150, size=160, kind="cmute", track=0.05, max_w=3300),
    ]))
    add(Mark("underline", X1, A_TOP + 3860, 3150, 0, t2_pay - 0.15, dur=0.3, width=24, t_back=t_resetA))
    bA = (X1 - 1950, A_TOP - 80, X1 + 1950, A_TOP + 4260)
    pools.append((X1, A_TOP + 2000, 2700, 3200, (255, 240, 222)))
    own_since("A", mark)

    # ============================================================ B THE AUCTION
    mark = len(film.items)
    B_TOP = -11000.0
    t_pr = L(3) + 0.05
    RY = B_TOP + 650
    add(Type(X1, B_TOP, [dict(text=F.B_HEAD, dy=430, size=480, kind="foil", font="lab", t=t_pr, track=0.02)]))
    add(Receipt(X1, RY, 3300, 180, t_in=L(3) - 0.35, rot=-0.6, rules=[(1430, t3_sold + 0.2)],
                grow=[(t3_mit - 0.04, 480), (t3_sealed - 0.04, 820), (t3_bids + 0.06, 1150),
                      (t3_sold - 0.04, 1530), (t3_tickets - 0.04, 2180)]))
    add(Type(X1, RY, [
        dict(text=F.B_R1, dy=330, size=215, kind="ink", t=t3_mit, max_w=3000),
        dict(text=F.B_R2, dy=670, size=280, kind="ink", t=t3_sealed),
        dict(text=F.B_R3, dy=1000, size=250, kind="ink", t=t3_bids + 0.1, max_w=3000),
        dict(text=F.B_R4, dy=1310, size=230, kind="ink", t=t3_sold, max_w=3000),
        dict(text=F.B_R5, dy=1710, size=170, kind="inkm", t=t3_tickets, max_w=3000),
        dict(text=F.B_R6, dy=1930, size=170, kind="inkm", t=t3_tickets + 0.08, max_w=3000),
    ], rot=-0.6, t_in=L(3) - 0.35))
    EY = B_TOP + 3780
    EH = 1380.0
    add(Envelope(X1 - 900, EY, 1720, EH, L(3) + 0.25, rot=-2.0, seal_t=t3_sealed))
    add(Envelope(X1 + 900, EY + 20, 1720, EH, L(3) + 0.4, rot=1.5, seal_t=t3_sealed + 0.12))
    e0 = EY - EH / 2
    add(Type(X1 - 900, e0, [
        dict(text=F.B_SEAL, dy=430, size=130, kind="kink", track=0.12, t=t3_sealed + 0.05),
        dict(text=F.B_ENV1, dy=700, size=330, kind="kink", track=0.06, t=t4_half),
        dict(text=F.B_ENV1B, dy=950, size=210, kind="kink", track=0.04, t=t4_winner),
        dict(text=F.B_ENV1S, dy=1220, size=310, kind="red", font="lab", t=t4_cash, ph=True, track=0.03),
        dict(text=F.B_ENV1C, dy=1330, size=120, kind="kink", track=0.08, t=t4_cash + 0.15),
    ], rot=-2.0, t_in=L(3) + 0.25))
    add(Type(X1 + 900, e0 + 20, [
        dict(text=F.B_SEAL, dy=430, size=130, kind="kink", track=0.12, t=t3_sealed + 0.17),
        dict(text=F.B_ENV2, dy=700, size=330, kind="kink", track=0.06, t=t5_other),
        dict(text=F.B_ENV2B, dy=950, size=210, kind="kink", track=0.04, t=t5_other + 0.12),
        dict(text=F.B_ENV2S, dy=1220, size=310, kind="red", font="lab", t=t5_credit, ph=True, track=0.03),
    ], rot=1.5, t_in=L(3) + 0.4))
    bB3 = (X1 - 1850, B_TOP - 150, X1 + 1850, RY + 2300)
    bB4 = (X1 - 1850, B_TOP - 150, X1 + 1850, EY + EH / 2 + 150)
    pools.append((X1, B_TOP + 1300, 2600, 2400, (255, 238, 218)))
    pools.append((X1, EY, 2600, 1700, (252, 236, 214)))
    own_since("B", mark)

    # ============================================================ C THE NOTES (true scale)
    mark = len(film.items)
    C_BASE = -400.0
    XC1, XC2 = X1 - 990, X1 + 990
    add(Pocket(X1 - 1950, C_BASE + 60, X1 + 1950, C_BASE + 1500, seed=3))
    t_cash0 = t6_cash + 0.05
    gC = add(NoteGrid(XC1, C_BASE, F.N_CASH, t_cash0, t6_twenty - 0.04, seed=11))
    gK = add(NoteGrid(XC2, C_BASE, F.N_CARD, t7_card - 0.05, t7_sixty - 0.04, seed=12))
    add(Type(X1, C_BASE, [
        dict(text=F.C_CASH, dx=XC1 - X1, dy=420, size=330, kind="cream", track=0.08),
        dict(text=F.C_CARD, dx=XC2 - X1, dy=420, size=330, kind="cream", track=0.08),
        dict(text=F.C_KEY, dy=700, size=220, kind="cmute", track=0.06),
        dict(text=F.C_SRC, dy=930, size=170, kind="cmute", track=0.03, max_w=3500),
    ]))
    add(Type(XC1, gC.top(), [dict(text=F.C_CASH_BID, dy=-150, size=640, kind="foil", t=t6_twenty, ph=True)]))
    add(Type(XC2, gK.top(), [dict(text=F.C_CARD_BID, dy=-150, size=640, kind="foil", t=t7_sixty, ph=True)]))
    XL = XC1 - gC.width / 2
    add(Type(XL, -5300.0, [
        dict(text=F.C_HEAD, dy=0, size=290, kind="cream", track=0.06, align="left"),
        dict(text=F.C_RATIO, dy=750, size=760, kind="foil", t=t8_double, align="left"),
        dict(text=F.C_RATIO_TXT, dy=1090, size=250, kind="cream", track=0.05, t=t8_double + 0.08, align="left"),
    ]))
    s1 = cell_segments(gK, 0, F.N_CASH)
    s2 = cell_segments(gK, F.N_CASH, 2 * F.N_CASH)
    add(Outline(s1, t8_more - 0.05, 0.45))
    add(Outline(s2, t8_more + 0.35, 0.45))
    y_g1 = (C_BASE + gK.cell(F.N_CASH - 1)[1]) / 2
    y_g2 = (gK.cell(F.N_CASH)[1] + gK.cell(2 * F.N_CASH - 1)[1]) / 2
    add(Type(X1, 0.0, [
        dict(text="1" + F.X, dy=y_g1 + 110, size=330, kind="foil", font="lab", t=t8_more + 0.1),
        dict(text="2" + F.X, dy=y_g2 + 110, size=330, kind="foil", font="lab", t=t8_more + 0.5),
    ]))
    bC6 = (X1 - 1950, -3650, X1 + 1950, C_BASE + 1000)
    bC = (X1 - 1950, -5900, X1 + 1950, C_BASE + 1000)
    pools.append((X1, -2700, 2700, 3900, (252, 238, 220)))
    own_since("C", mark)

    # ============================================================ D WHY
    mark = len(film.items)
    D_TOP = -5900.0
    add(Type(X2, D_TOP, [dict(text=F.D_HEAD, dy=650, size=700, kind="foil", font="lab")]))
    QY = D_TOP + 950
    add(Receipt(X2, QY, 3300, 560, t_in=L(9) - 0.35, rot=0.7,
                grow=[(t9_research + 0.06, 880), (t9_research + 0.21, 1200), (t9_research + 0.31, 1650)]))
    add(Type(X2, QY, [
        dict(text=F.D_RB[0], dy=420, size=235, kind="ink", t=t9_research - 0.05),
        dict(text=F.D_RB[1], dy=740, size=235, kind="ink", t=t9_research + 0.1),
        dict(text=F.D_RB[2], dy=1060, size=235, kind="ink", t=t9_research + 0.25),
        dict(text=F.D_SRC, dy=1400, size=165, kind="inkm", t=t9_research + 0.35),
    ], rot=0.7, t_in=L(9) - 0.35))
    pw = mw("PAIN OF PAYING", 235, "rcpt")
    tw_ = mw(F.D_RB[2], 235, "rcpt")
    ux = X2 - tw_ / 2 + mw("THE ", 235, "rcpt") + pw / 2
    add(Mark("underline", ux, QY + 1060 + 70, pw + 40, 0, t9_pain - 0.05, dur=0.4, width=16))
    NY = -2350.0
    add(Img("note", X2 - 930, NY, 1560, rot=-4.0, aspect=ASPECT["note"], z=36, drift=(-140, -260, t10_leaves, 0.7)))
    add(Img("card", X2 + 1000, NY, 1340, rot=3.0, aspect=ASPECT["card"], z=36, tap=t10_tap + 0.05))
    add(Rings(X2 + 1000 + 1340 * 0.5 - 60, NY - 40, t10_tap + 0.05, r0=200, r1=700))
    nh_ = 1560 / ASPECT["note"]
    add(Mark("sting", X2 - 930 - 140, NY - 260, 1560, nh_, t10_stings - 0.05, dur=0.5, width=26, n=8, seed=3))
    add(Mark("sting", X2 + 1000, NY, 1340, 1340 / ASPECT["card"], t10_less - 0.05, dur=0.3, width=22, n=1, seed=7))
    add(Type(X2, NY, [
        dict(text=F.D_CASH, dx=-930, dy=760, size=300, kind="cream", track=0.08, t=t10_stings - 0.3),
        dict(text=F.D_CARD, dx=1000, dy=760, size=300, kind="cream", track=0.08, t=t10_tap - 0.1),
    ]))
    bD9 = (X2 - 1950, D_TOP + 50, X2 + 1950, QY + 1800)
    bD10 = (X2 - 1950, D_TOP + 50, X2 + 1950, NY + 880)
    pools.append((X2, QY + 300, 2600, 2300, (255, 240, 222)))
    pools.append((X2, NY, 2600, 1700, (252, 236, 216)))
    own_since("D", mark)

    # ============================================================ E THE FINE PRINT
    mark = len(film.items)
    E_TOP = -10900.0
    RE = E_TOP + 650
    add(Type(X2, E_TOP, [dict(text=F.E_HEAD, dy=430, size=480, kind="foil", font="lab", t=L(11) - 0.05, track=0.02)]))
    add(Receipt(X2, RE, 3000, 1000, t_in=L(11) - 0.35, rot=-0.8, rules=[(1830, t11_always + 0.1)],
                grow=[(t11_gap + 0.06, 1260),
                      (t11_always - 0.04, 1560), (t11_always + 0.06, 1900), (t11_always + 0.16, 2480)]))
    add(Type(X2, RE, [
        dict(text=F.E_TIX, dy=330, size=230, kind="ink", t=t11_study, max_w=2700),
        dict(text=F.E_DIN, dy=710, size=230, kind="ink", t=t11_gap - 0.05, max_w=2700),
        dict(text=F.E_DIN2, dy=1070, size=330, kind="red", t=t11_gap + 0.1, ph=True),
        dict(text=F.E_DIN3, dy=1430, size=290, kind="red", t=t11_always, max_w=2700),
        dict(text=F.E_DIN4, dy=1680, size=150, kind="inkm", t=t11_always + 0.1, max_w=2700),
        dict(text=F.E_SRC1, dy=2060, size=160, kind="inkm", t=t11_always + 0.2, max_w=2700),
        dict(text=F.E_SRC2, dy=2270, size=160, kind="inkm", t=t11_always + 0.25, max_w=2700),
    ], rot=-0.8, t_in=L(11) - 0.35))
    bE = (X2 - 1800, E_TOP - 100, X2 + 1800, RE + 2580)
    pools.append((X2, E_TOP + 1500, 2500, 2400, (255, 240, 222)))
    own_since("E", mark)

    # ============================================================ F THE LESSON
    mark = len(film.items)
    F_TOP = -16200.0
    CW = 2300.0
    add(Img("card", X2 - 80, F_TOP + 1150, CW, rot=-3.0, aspect=ASPECT["card"], z=28))
    add(Pocket(X2 - 1900, F_TOP + 1700, X2 + 1900, F_TOP + 4420, seed=5))
    add(Label(X2 + 520, F_TOP + 900, 1200, 680, 5.0, [
        ("My limit:", 250, 220, t12_limit - 0.15, 0.35),
        ("$ ______", 540, 300, t12_limit + 0.2, 0.4),
    ], t_in=t12_set - 0.1))
    add(Type(X2, F_TOP, [
        dict(text=F.F_T1 + ",", dy=2330, size=430, kind="foil", font="lab", t=t12_limit, track=0.02),
        dict(text=F.F_T1B, dy=2800, size=430, kind="foil", font="lab", t=t12_tap, track=0.02),
        dict(text=F.F_T2 + " " + F.F_T2B, dy=3200, size=260, kind="cream", track=0.05, t=t13_check),
        dict(text=F.F_NOTE, dy=4230, size=165, kind="cmute", track=0.08, t=L(13) + 0.2),
    ]))
    tk = add(Ticks(X2, F_TOP + 3380, 440, 560, F.F_DAYS, t_in=L(13) - 0.1))
    bx = tk.box(6)
    add(Mark("tick", bx.centerX(), bx.centerY() + 70, 330, 380, t13_week - 0.05, dur=0.3, width=28))
    bF12 = (X2 - 1950, F_TOP + 250, X2 + 1950, F_TOP + 2950)
    bF13 = (X2 - 1950, F_TOP + 250, X2 + 1950, F_TOP + 4350)
    pools.append((X2, F_TOP + 2200, 2700, 3000, (255, 240, 222)))
    own_since("F", mark)

    add(Lamp(pools))

    # ============================================================ camera
    lightA = mid(bA)
    frame(0.0, *bA, rot=-0.10, light=lightA)
    frame(t1_same - 0.2, *sh(bA, 0.0, 25.0), rot=-0.06, k=1.012, light=lightA)
    frame(E(2) + 0.15, *sh(bA, 0.0, 60.0), rot=-0.02, k=1.03, light=lightA)
    frame(L(3) + 0.45, *bB4, rot=0.06, light=mid(bB3))
    frame(E(3) - 0.1, *sh(bB4, 0.0, 20.0), rot=0.03, k=1.01, light=mid(bB3))
    frame(L(4) + 0.35, *sh(bB4, 0.0, 40.0), rot=-0.04, k=1.02, light=(X1, EY - 300))
    frame(E(5) + 0.1, *sh(bB4, 0.0, 60.0), rot=-0.02, k=1.03, light=(X1, EY - 300))
    frame(L(6) + 0.45, *bC6, rot=0.05, light=mid(bC6))
    frame(E(6) + 0.05, *sh(bC6, 0.0, 20.0), rot=0.03, k=1.01, light=mid(bC6))
    frame(t7_sixty - 0.05, *bC, rot=-0.04, light=mid(bC), strength=0.22)
    frame(E(7) + 0.2, *sh(bC, 0.0, 15.0), rot=-0.02, k=1.006, light=mid(bC), strength=0.22)
    frame(E(8) + 0.1, *sh(bC, 0.0, 35.0), rot=0.02, k=1.014, light=mid(bC), strength=0.22)
    frame(L(9) + 0.45, *bD9, rot=0.05, light=mid(bD9))
    frame(E(9) + 0.05, *sh(bD9, 0.0, 20.0), rot=0.03, k=1.01, light=mid(bD9))
    frame(L(10) + 0.4, *bD10, rot=-0.04, light=mid(bD10))
    frame(E(10) + 0.05, *sh(bD10, 0.0, 15.0), rot=-0.02, k=1.012, light=mid(bD10))
    frame(L(11) + 0.45, *bE, rot=0.05, light=mid(bE))
    frame(E(11) + 0.05, *sh(bE, 0.0, 20.0), rot=0.03, k=1.012, light=mid(bE))
    frame(L(12) + 0.4, *bF12, rot=-0.04, light=mid(bF12))
    frame(L(13) + 0.3, *bF13, rot=0.03, light=mid(bF13))
    t_go = E(13) + 0.1
    frame(t_go, *sh(bF13, 0.0, 25.0), rot=0.02, k=1.01, light=mid(bF13))
    t_A = E(14) + 0.15
    frame(t_A, *bA, rot=-0.10, light=lightA)
    # away windows: a cluster is hidden until the camera comes, and fades once it has gone
    leave = dict(A=[(L(3) + 0.1, L(14) + 0.25)],
                 B=[(-10.0, L(3) - 0.35), (L(6) + 0.15, None)],
                 C=[(-10.0, L(6) - 0.35), (L(9) + 0.25, None)],
                 D=[(-10.0, L(9) - 0.35), (L(11) + 0.2, None)],
                 E=[(-10.0, L(11) - 0.35), (L(12) + 0.2, None)],
                 F=[(-10.0, L(12) - 0.35), (t_A - 0.5, None)])
    for key, items in owners.items():
        for it in items:
            it.away = leave[key]

    def wob(t):
        hx = 7 * math.sin(t * 0.83 + 1.3) + 4 * math.sin(t * 1.71 + 0.2) + 2.5 * math.sin(t * 3.3)
        hy = 6 * math.sin(t * 0.67 + 2.1) + 3.5 * math.sin(t * 1.93 + 1.1) + 2 * math.sin(t * 2.9 + 0.5)
        hr = 0.12 * math.sin(t * 0.51 + 0.4) + 0.05 * math.sin(t * 1.37)
        return hx, hy, hr
    k0 = [k for k in film.cam_keys if k[0] == 0.0][0]
    w0 = wob(0.0)
    n0 = int(math.ceil((dur - 0.5) * 30))
    hold = [m / 30 for m in range(n0, int(math.floor(dur * 30)) + 1)] + [dur]
    assert E(14) - 0.4 < t_A < hold[0] - 0.1, ("no room for the loop", E(14), t_A, hold[0])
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

    add(Band(0.652, False))
    add(Band(0.058, True, soft=0.016))
    add(Disclaimer([F.SOURCES_TXT, F.DISCLAIMER_TXT]))

    # ============================================================ sound
    film.cue("stamp", t6_twenty + 0.02, 0.30)
    film.cue("impact", t7_sixty + 0.02, 0.06)
    film.cue("stamp", t8_double + 0.02, 0.26)
    film.cue("stamp", t12_limit + 0.02, 0.22)
    film.cue("stamp", t12_tap + 0.02, 0.18)
    auto = [x for x in film.all_cues() if x["type"] == "whoosh" and x["gain"] >= 0.3]
    film.auto_whoosh = False
    starts = [L(i) for i in sorted(doc.seg)]
    ends = [E(i) for i in sorted(doc.seg)]
    for x in auto:
        t_w, g_w = max(0.0, x["t"] - 0.08), round(min(0.34, 0.5 * x["gain"]), 2)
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
    cues = film.all_cues()
    film.auto_cues = False
    film.sfx = []
    for x in cues:
        g = x["gain"]
        if x["type"] not in ("whoosh", "boom", "riser", "stamp") and \
                any(-0.15 <= x["t"] - s0 <= 0.3 for s0 in starts if s0 > 0.5):
            g = min(g, 0.05)
        film.sfx.append(dict(x, gain=round(g, 3)))
    marks = [it for it in film.items if isinstance(it, (Mark, Outline))]
    film._sound = dict(sections=(L(3), L(6), L(9), L(12)), t_A=t_A, grids=(gC, gK),
                       subs=(t6_twenty + 0.02, t7_sixty + 0.02, t8_double + 0.02),
                       prints=[t3_mit, t3_sealed, t3_bids + 0.1, t3_sold, t3_tickets, t9_research - 0.05,
                               t9_research + 0.1, t9_research + 0.25, t11_study, t11_gap - 0.05,
                               t11_gap + 0.1, t11_always],
                       stitches=[(m.t_in, m.dur, getattr(m, "t_back", None)) for m in marks],
                       tap=t10_tap + 0.05, pen=(t12_limit - 0.15, 0.9))
    film._hits = dict(t0=0.0, l1=E(1) - 0.05, l2=E(2) - 0.05, l3=E(3) - 0.05, l4=E(4) - 0.05, l5=E(5) - 0.05,
                      l6=E(6) - 0.05, l7=E(7) - 0.05, l8=E(8) - 0.05, l9=E(9) - 0.05, l10=E(10) - 0.05,
                      l11=E(11) - 0.05, l12=E(12) - 0.05, l13=t_go, glide=(t_go + t_A) / 2, loop=t_A, end=dur - 0.03)
    film._timing_report = T.report()
    return film
