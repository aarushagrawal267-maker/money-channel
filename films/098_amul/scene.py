"""098 AMUL BUSINESS MODEL: DO FARMERS GET ₹80 OF ₹100?  Vertical Short (1080x1920) on this film's own board, KRAFT
CARTON (make_board.py: the brown corrugated face of a dispatch carton, the box a dairy's packs travel in from the
plant to the shop). Everything on it belongs to that world: carton ink (near-black, a deep farmer GREEN, a flexo RED
for everyone else's share), white shipping labels and photos stuck on with brown packing tape, rubber stamps,
glass measuring jugs, aluminium milk cans and steel vats, and MILK, which runs down the carton from the farmers' cans
through the co-operative chain while the farmers' rupees run back up in a green river.

Remake of 049_amul: every number comes from facts.py (the old spec's constants and asserts, re-run, plus a check of
every string shown); script.json fact_notes maps them line by line. Nothing was researched again. The ₹80 share is
attributed on screen and in speech as Amul's own estimate.

    col L (XL)                                          col R (XR)
    A  HOOK (frame 0): DO FARMERS GET ₹80 OF ₹100?  -->  B  ELSEWHERE ≈ ₹33 OF ₹100: a second jug, 33 | 33 | 33
       butter photo + AMUL jug (milk to ₹80)              (farmer | processor | shop)      line 3: pull back, HOW?
       ^ crane (the loop)                                 |
    F  THE LESSON: THIN MARGIN × HUGE VOLUME = A GIANT    C  THE CHAIN (ride down with the milk): FARMER-OWNED,
       ^                                                     36 cans (3.6 million owners), village co-ops, 18 milk
    E  31 MILLION LITRES, EVERY DAY (a pouring can)          unions (vats), 1 federation, BRAND: AMUL, shops;
       ^                                                     A SHOPPER PAYS ₹100 -> ₹80 | ≤ ₹20: the green river
    D  ₹1 LAKH CRORE+ = ₹1 TRILLION, $10B+   <--whip--       carries ₹80 back up to the cans, a red bracket
       (billboard photo)                                     claims the rest for everything else

World units are 4K px at zoom 1; a vertical frame at zoom z shows 3840/z x 6827/z. kit.Cam keeps every hero in the top
70 % / left 88 %; kit.CaptionBand keeps the caption band clean. Every time comes from the voice (kit.Timing: heard
word times). Figures are fixed strings from facts.py: they appear whole, never rolling through other values.

Items written here: Tape (packing tape), Label (a white shipping label taped on), Jug (a graduated glass measuring
jug that fills with milk or with coloured shares, to exact values, and can reset for the loop), Can (an aluminium milk
can; ghost= prints its dashed outline on the carton before it pops in; open_=True for the pour), Vat (a steel
processing vat), Stream (milk running along a path), Pour (milk pouring straight down, wavering, with a splash),
Bracket (a red ink bracket), Veil (from 080/097).

The loop: everything the hook gains during line 1 (milk, FARMERS, the underline, the stamp, the AMUL tag and ₹80 of the
line-3 pair shot) leaves while the hook is veiled, so the last frame is the first frame again.
"""
import math
import pathlib
import sys

import skia

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "_kit"))                                    # films/_kit
sys.path.insert(0, str(HERE))                                                    # facts.py, make_board.py
import kit                                                                       # noqa: E402
import facts as F                                                                # noqa: E402
import make_board as BOARD                                                       # noqa: E402
from kit import Cam, CaptionBand, Flow, SplitBar, Tag, Timing, Txt, fit, put  # noqa: E402
from engine import (LOOKS, Film, Item, PenMark, Print, Stamp, clamp, draw_text, ease_in_out,  # noqa: E402
                    ease_out_back, ease_out_cubic, paint, partial_path, ramp, text_width, tile_image)

# ------------------------------------------------------------------ the look: carton inks on kraft
INK = (34, 25, 18)               # carton black
MUTE = (82, 58, 36)              # small print (dark brown ink)
GREEN = (16, 96, 52)             # the farmers' share, as type
GREEN_F = (30, 128, 70)          # the farmers' share, as a fill
RED = (172, 34, 26)              # everyone else's share; stamps
RED_F = (188, 52, 38)
MILK = (251, 249, 243)
MILK_EDGE = (204, 198, 186)
PAPER = (247, 243, 233)          # shipping labels
BUTTER = (247, 199, 64)          # the brand sticker
GREY_F = (112, 100, 88)          # the processor's share (elsewhere)
STEEL = ((106, 112, 118), (168, 174, 180), (243, 245, 247), (214, 218, 222), (158, 164, 170), (100, 106, 112))
TAPE = (186, 140, 82)
BG = (150, 112, 74)
DIM = (38, 25, 15)               # the spotlight darkens the carton to a deep brown

# ------------------------------------------------------------------ the board
XL, XR = -2600, 2600             # column centres
CW = 3500                        # cluster width
FH = kit.FORMATS["short"]["fh"]


def mix(a, b, k):
    return tuple(int(x + (y - x) * k) for x, y in zip(a, b))


def tape_strip(c, x, y, w, h, rot, a):
    """A strip of brown packing tape with torn ends, drawn in the current transform."""
    c.save(); c.translate(x, y); c.rotate(rot)
    hw, hh, n = w / 2, h / 2, 6
    p = skia.Path(); p.moveTo(-hw, -hh); p.lineTo(hw, -hh)
    for i in range(1, n + 1):
        p.lineTo(hw + (w * 0.018 if i % 2 else -w * 0.012), -hh + 2 * hh * i / n)
    p.lineTo(-hw, hh)
    for i in range(1, n + 1):
        p.lineTo(-hw + (-w * 0.018 if i % 2 else w * 0.012), hh - 2 * hh * i / n)
    p.close()
    c.drawPath(p, paint(TAPE, 0.74 * a))
    c.drawLine(-hw * 0.94, -hh * 0.42, hw * 0.94, -hh * 0.42, paint((255, 244, 220), 0.20 * a, stroke=hh * 0.22))
    c.drawPath(p, paint(mix(TAPE, INK, 0.35), 0.35 * a, stroke=max(2.0, h * 0.025)))
    c.restore()


def steel_shader(x0, x1):
    return skia.GradientShader.MakeLinear([skia.Point(x0, 0), skia.Point(x1, 0)], [skia.Color(*s) for s in STEEL],
                                          [0.0, 0.16, 0.33, 0.5, 0.8, 1.0])


# ------------------------------------------------------------------ items
class Veil(Item):
    """(from 080 / 097) Lets an old cluster sink back into the carton: the board's own texture drawn over a world
    rectangle (same world-anchored tiles, so no patch shows). t_out lifts it."""
    z = 90

    def __init__(self, film, x0, y0, x1, y1, t_in, t_out=None, strength=0.96, dur=0.5):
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


class Tape(Item):
    """A loose strip of packing tape (over a photo's corner). (x, y) = centre."""
    z = 21

    def __init__(self, x, y, w, h, rot, t_in, t_out=None):
        super().__init__(t_in, t_out, None, False)
        self.x, self.y, self.w, self.h, self.rot = x, y, w, h, rot

    def bounds(self, res):
        r = max(self.w, self.h)
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def draw(self, c, res, t):
        a = (ramp(t, self.t_in, 0.12) if self.t_in > 0 else 1.0) * self.fade(t)
        if a > 0:
            tape_strip(c, self.x, self.y, self.w, self.h, self.rot, a)


class Label(Item):
    """A white shipping label slapped onto the carton and taped at its top corners: a thin printed frame, the title in
    big condensed caps, a smaller line under it. (x, y) = centre. edge() gives points on its sides (for streams)."""
    z = 14

    def __init__(self, x, y, w, h, t_in, title="", sub="", ts=None, ss=None, rgb=PAPER, ink=INK, sub_ink=MUTE, rot=0.0,
                 tape=True, frame=True, t_out=None, sfx=True, z=None):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.title, self.sub = x, y, w, h, title, sub
        self.ts = ts or h * (0.34 if sub else 0.42)
        self.ss = ss or self.ts * 0.62
        self.rgb, self.ink, self.sub_ink, self.rot, self.tape, self.frame = rgb, ink, sub_ink, rot, tape, frame

    def edge(self, side, f=0.5, out=0.0):
        x0, y0 = self.x - self.w / 2, self.y - self.h / 2
        return {"top": (x0 + self.w * f, y0 - out), "bottom": (x0 + self.w * f, y0 + self.h + out),
                "left": (x0 - out, y0 + self.h * f), "right": (x0 + self.w + out, y0 + self.h * f)}[side]

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w / 2 - 300, self.y - self.h / 2 - 300, self.x + self.w / 2 + 300,
                                  self.y + self.h / 2 + 300)

    def cues(self):
        return [("pop", self.t_in, 0.55, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        u = ramp(t, self.t_in, 0.26) if self.t_in > 0 else 1.0
        a = min(1.0, u * 4) * self.fade(t)
        if a <= 0:
            return
        e = ease_out_cubic(u)
        s, lift = 1 + 0.12 * (1 - e), 1 - e
        W, H = self.w, self.h
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot + 2.0 * lift); c.scale(s, s)
        r = skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H)
        c.drawRect(r.makeOffset(12 + 40 * lift, 20 + 70 * lift), paint((40, 24, 10), 0.32 * a, blur=16 + 40 * lift))
        g = skia.GradientShader.MakeLinear([skia.Point(0, -H / 2), skia.Point(0, H / 2)],
                                           [skia.Color(*mix(self.rgb, (255, 255, 255), 0.25), int(255 * a)),
                                            skia.Color(*mix(self.rgb, (190, 180, 165), 0.10), int(255 * a))])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g)
        c.drawRect(r, gp)
        if self.frame:
            m = min(W, H) * 0.07
            c.drawRect(r.makeInset(m, m), paint(self.ink, 0.5 * a, stroke=max(6.0, H * 0.012)))
        ty = self.ts * 0.36 - (self.ss * 0.62 if self.sub else 0)
        put(c, res, self.title, 0, ty, self.ts, self.ink, a, "cond", 0.05, "center", None, False, max_w=W * 0.84)
        if self.sub:
            put(c, res, self.sub, 0, ty + self.ss * 1.32, self.ss, self.sub_ink, a, "cond", 0.07, "center", None, False,
                max_w=W * 0.84)
        if self.tape:
            tw_, th_ = min(W * 0.26, H * 0.9), min(H * 0.30, 150)
            tape_strip(c, -W / 2 + tw_ * 0.18, -H / 2 + th_ * 0.1, tw_, th_, -38, a)
            tape_strip(c, W / 2 - tw_ * 0.18, -H / 2 + th_ * 0.1, tw_, th_, 38, a)
        c.restore()


class Jug(Item):
    """A glass measuring jug graduated ₹0 to ₹100 (the shopper's ₹100), printed scale ticks inside the right wall.
    layers = [dict(v0, v1, t, dur, rgb or None for milk)]: each share fills from v0 up to v1 on its cue (milk pours in
    from above). refs = [dict(v, t, rgb)]: a dashed line at a value. labels = values whose ₹ figure is printed to the
    right of the glass; hi = (value, t): that figure turns green and grows at t.
    (x, top) = centre of the glass mouth; w, h = the glass. level(v) = the y of value v."""
    z = 18

    def __init__(self, x, top, w, h, t_in=-2.0, layers=(), refs=(), labels=(0, 20, 40, 60, 80, 100), size=190, hi=None,
                 t_reset=None, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.t_reset = t_reset                                       # from then on: empty again (for the loop)
        self.x, self.top, self.w, self.h = x, top, w, h
        self.layers, self.refs, self.labels, self.size, self.hi = list(layers), list(refs), labels, size, hi
        self.y100 = top + 0.08 * h
        self.y0 = top + h - 0.035 * h

    def level(self, v):
        return self.y0 - (self.y0 - self.y100) * v / 100.0

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w / 2 - 300, self.top - 700, self.x + self.w / 2 + 700, self.top + self.h + 200)

    def cues(self):
        return [("slide", L["t"], 0.45, {}) for L in self.layers if L.get("rgb") is None and L["t"] > 0]

    def _cur(self, L, t):
        u = ease_in_out(ramp(t, L["t"], L.get("dur", 0.8)))
        return u, L["v0"] + (L["v1"] - L["v0"]) * u

    def draw(self, c, res, t):
        a = (ramp(t, self.t_in, 0.25) if self.t_in > 0 else 1.0) * self.fade(t)
        if a <= 0:
            return
        x0, x1, top, yb, w = self.x - self.w / 2, self.x + self.w / 2, self.top, self.top + self.h, self.w
        R = w * 0.10
        reset = self.t_reset is not None and t >= self.t_reset
        layers = [] if reset else self.layers
        hi = None if reset else self.hi
        inner = skia.Path()
        inner.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, top - 400, x1, yb), R, R))
        # the glass: a faint pale body and a soft shadow on the carton
        c.drawRect(skia.Rect.MakeLTRB(x0 + 30, top + 60, x1 + 70, yb + 40), paint((40, 24, 10), 0.22 * a, blur=40))
        c.save(); c.clipPath(inner, skia.ClipOp.kIntersect, True)
        c.drawRect(skia.Rect.MakeLTRB(x0, top, x1, yb), paint((255, 250, 240), 0.16 * a))
        # contents, bottom up
        for L in layers:
            u, v1 = self._cur(L, t)
            if u <= 0:
                continue
            ya = self.level(v1)
            yb_ = yb if L["v0"] <= 0 else self.level(L["v0"])
            rect = skia.Rect.MakeLTRB(x0, ya, x1, yb_)
            if L.get("rgb") is None:                                             # milk
                g = skia.GradientShader.MakeLinear([skia.Point(x0, 0), skia.Point(x1, 0)],
                                                   [skia.Color(*MILK_EDGE), skia.Color(*MILK), skia.Color(255, 255, 253),
                                                    skia.Color(*MILK), skia.Color(*mix(MILK_EDGE, MILK, 0.4))],
                                                   [0.0, 0.2, 0.42, 0.75, 1.0])
                mp = skia.Paint(AntiAlias=True); mp.setShader(g); mp.setAlphaf(a)
                c.drawRect(rect, mp)
                c.drawOval(skia.Rect.MakeLTRB(x0, ya - w * 0.045, x1, ya + w * 0.045), paint((255, 255, 254), a))
                c.drawOval(skia.Rect.MakeLTRB(x0 + w * 0.04, ya - w * 0.035, x1 - w * 0.04, ya + w * 0.035),
                           paint(MILK_EDGE, 0.55 * a, stroke=6))
            else:
                g = skia.GradientShader.MakeLinear([skia.Point(x0, 0), skia.Point(x1, 0)],
                                                   [skia.Color(*mix(L["rgb"], (0, 0, 0), 0.25)), skia.Color(*L["rgb"]),
                                                    skia.Color(*mix(L["rgb"], (255, 255, 255), 0.18)),
                                                    skia.Color(*mix(L["rgb"], (0, 0, 0), 0.2))], [0.0, 0.3, 0.45, 1.0])
                lp = skia.Paint(AntiAlias=True); lp.setShader(g); lp.setAlphaf(0.95 * a)
                c.drawRect(rect, lp)
                c.drawLine(x0, ya, x1, ya, paint(mix(L["rgb"], (255, 255, 255), 0.35), 0.9 * a, stroke=10))
        c.restore()
        # milk pouring in from above while a milk layer rises
        for L in layers:
            if L.get("rgb") is not None:
                continue
            d = L.get("dur", 0.8)
            if not (L["t"] - 0.05 <= t <= L["t"] + d + 0.35):
                continue
            u, v1 = self._cur(L, t)
            sx = self.x - w * 0.16
            ys0 = top - 220
            head = ys0 + (self.level(v1) - ys0) * min(1.0, ramp(t, L["t"] - 0.05, 0.18))
            tail = ys0 + (self.level(v1) - ys0) * ease_in_out(ramp(t, L["t"] + d - 0.05, 0.35))
            if head - tail < 4:
                continue
            sw = w * 0.085 * (1 - 0.5 * ramp(t, L["t"] + d - 0.2, 0.3))
            g = skia.GradientShader.MakeLinear([skia.Point(0, ys0), skia.Point(0, ys0 + 200)],
                                               [skia.Color(*MILK, 0), skia.Color(*MILK, int(255 * a))])
            sp = skia.Paint(AntiAlias=True); sp.setShader(g); sp.setStrokeWidth(sw); sp.setStyle(skia.Paint.kStroke_Style)
            ep = skia.Paint(AntiAlias=True); ep.setStrokeWidth(sw + 10); ep.setStyle(skia.Paint.kStroke_Style)
            eg = skia.GradientShader.MakeLinear([skia.Point(0, ys0), skia.Point(0, ys0 + 200)],
                                                [skia.Color(*MILK_EDGE, 0), skia.Color(*MILK_EDGE, int(255 * a))])
            ep.setShader(eg)
            c.drawLine(sx, tail, sx, head, ep)
            c.drawLine(sx, tail, sx, head, sp)
        # the glass walls, lip and shine
        lip = w * 0.07
        p = skia.Path()
        p.moveTo(x0 - lip, top - lip * 0.5); p.lineTo(x0, top + lip * 0.5); p.lineTo(x0, yb - R)
        p.quadTo(x0, yb, x0 + R, yb); p.lineTo(x1 - R, yb); p.quadTo(x1, yb, x1, yb - R)
        p.lineTo(x1, top + lip * 0.5); p.lineTo(x1 + lip * 0.6, top - lip * 0.4)
        c.drawPath(p, paint(INK, 0.85 * a, stroke=w * 0.026))
        c.drawLine(x0 + w * 0.11, top + 0.10 * self.h, x0 + w * 0.11, yb - 0.08 * self.h,
                   paint((255, 255, 255), 0.38 * a, stroke=w * 0.045))
        c.drawLine(x1 - w * 0.07, top + 0.14 * self.h, x1 - w * 0.07, yb - 0.14 * self.h,
                   paint((255, 255, 255), 0.16 * a, stroke=w * 0.02))
        # graduation ticks (printed on the glass) and the ₹ scale beside it
        for v in range(0, 101, 5):
            y = self.level(v)
            long_ = v % 10 == 0
            c.drawLine(x1 - w * (0.24 if long_ else 0.13), y, x1 - w * 0.03, y, paint(INK, 0.8 * a, stroke=11 if long_ else 7))
        for v in self.labels:
            y = self.level(v)
            k = 0.0
            if hi and hi[0] == v:
                k = ease_out_back(ramp(t, hi[1], 0.35)) if hi[1] > 0 else 1.0
            size = self.size * (1 + 0.45 * k)
            rgb = mix(INK, GREEN, clamp(k))
            draw_text(c, res, f"₹{v}", x1 + 70, y + size * 0.36, size, "cond", rgb, a, 0.04, "left")
        for rf in self.refs:
            u = ease_out_cubic(ramp(t, rf["t"], 0.5))
            if u <= 0:
                continue
            y = self.level(rf["v"])
            dp = paint(rf.get("rgb", GREEN), 0.95 * a, stroke=16)
            dp.setPathEffect(skia.DashPathEffect.Make([46, 30], 0))
            xa, xb = x0 - 80, x1 + 60
            c.drawLine(xa, y, xa + (xb - xa) * u, y, dp)


class Can(Item):
    """An aluminium milk can (the village dairy kind): body with two rolled rings, a shoulder, a neck and a lid with
    a knob. (x, base) = bottom centre, w = body width (height 1.38 w). Pops up on its cue."""
    z = 16

    def __init__(self, x, base, w, t_in, t_out=None, sfx=False, open_=False, ghost=None):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.base, self.w, self.h, self.open, self.ghost = x, base, w, 1.38 * w, open_, ghost

    def visible(self, t):
        t0 = self.t_in if self.ghost is None else min(self.t_in, self.ghost)
        return t >= t0 - 0.01 and (self.t_out is None or t < self.t_out + 0.6)

    def mouth(self):
        return self.x, self.base - self.h * 0.86

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w, self.base - self.h * 1.1, self.x + self.w, self.base + self.w * 0.3)

    def cues(self):
        return [("pop", self.t_in, 0.25, {})]

    def draw(self, c, res, t):
        u = ramp(t, self.t_in, 0.3) if self.t_in > 0 else 1.0
        a = min(1.0, u * 3) * self.fade(t)
        w, h = self.w, self.h
        if self.ghost is not None and t < self.t_in + 0.1:          # a can outline printed on the carton, waiting
            ga = 0.45 * ramp(t, self.ghost, 0.4) * (1 - ramp(t, self.t_in, 0.1))
            if ga > 0:
                g = skia.Path()
                g.moveTo(-w / 2, 0); g.lineTo(-w / 2, -h * 0.63); g.cubicTo(-w / 2, -h * 0.72, -w * 0.26, -h * 0.74, -w * 0.26, -h * 0.79)
                g.lineTo(-w * 0.26, -h * 0.86); g.lineTo(-w * 0.33, -h * 0.86); g.lineTo(-w * 0.33, -h * 0.93)
                g.lineTo(w * 0.33, -h * 0.93); g.lineTo(w * 0.33, -h * 0.86); g.lineTo(w * 0.26, -h * 0.86)
                g.lineTo(w * 0.26, -h * 0.79); g.cubicTo(w * 0.26, -h * 0.74, w / 2, -h * 0.72, w / 2, -h * 0.63); g.lineTo(w / 2, 0)
                g.close()
                gp = paint(INK, ga, stroke=w * 0.035)
                gp.setPathEffect(skia.DashPathEffect.Make([w * 0.12, w * 0.08], 0))
                c.save(); c.translate(self.x, self.base); c.drawPath(g, gp); c.restore()
        if a <= 0:
            return
        s = ease_out_back(u, 1.7) if self.t_in > 0 else 1.0
        c.save(); c.translate(self.x, self.base); c.scale(s, s)
        c.drawOval(skia.Rect.MakeLTRB(-w * 0.5, -w * 0.06, w * 0.66, w * 0.12), paint((40, 24, 10), 0.35 * a, blur=w * 0.06))
        sp = skia.Paint(AntiAlias=True); sp.setShader(steel_shader(-w / 2, w / 2)); sp.setAlphaf(a)
        op = paint(INK, 0.55 * a, stroke=w * 0.024)
        body = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-w / 2, -h * 0.64, w / 2, 0), w * 0.07, w * 0.07)
        sh = skia.Path(); sh.moveTo(-w / 2, -h * 0.63); sh.lineTo(w / 2, -h * 0.63)
        sh.cubicTo(w / 2, -h * 0.72, w * 0.26, -h * 0.74, w * 0.26, -h * 0.79)
        sh.lineTo(-w * 0.26, -h * 0.79); sh.cubicTo(-w * 0.26, -h * 0.74, -w / 2, -h * 0.72, -w / 2, -h * 0.63); sh.close()
        neck = skia.Rect.MakeLTRB(-w * 0.26, -h * 0.86, w * 0.26, -h * 0.78)
        lid = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-w * 0.33, -h * 0.93, w * 0.33, -h * 0.855), w * 0.03, w * 0.03)
        knob = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-w * 0.09, -h * 0.985, w * 0.09, -h * 0.925), w * 0.03, w * 0.03)
        for shape in ((body, sh, neck) if self.open else (body, sh, neck, lid, knob)):
            if isinstance(shape, skia.Path):
                c.drawPath(shape, sp); c.drawPath(shape, op)
            elif isinstance(shape, skia.RRect):
                c.drawRRect(shape, sp); c.drawRRect(shape, op)
            else:
                c.drawRect(shape, sp); c.drawRect(shape, op)
        if self.open:                                                # an open mouth, milk inside
            m = skia.Rect.MakeLTRB(-w * 0.26, -h * 0.875, w * 0.26, -h * 0.845)
            c.drawOval(m.makeOutset(w * 0.02, w * 0.01), paint((150, 155, 160), a))
            c.drawOval(m, paint(MILK, a))
        for yy in (-h * 0.08, -h * 0.55):
            c.drawLine(-w / 2 + 4, yy, w / 2 - 4, yy, paint(INK, 0.35 * a, stroke=w * 0.035))
            c.drawLine(-w / 2 + 4, yy + w * 0.03, w / 2 - 4, yy + w * 0.03, paint((255, 255, 255), 0.35 * a, stroke=w * 0.015))
        c.restore()


class Vat(Item):
    """A small steel processing vat: a cylinder with a domed top and two short legs. (x, base) = bottom centre."""
    z = 16

    def __init__(self, x, base, w, t_in, t_out=None, sfx=False):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.base, self.w, self.h = x, base, w, 1.25 * w

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w, self.base - self.h * 1.2, self.x + self.w, self.base + self.w * 0.3)

    def draw(self, c, res, t):
        u = ramp(t, self.t_in, 0.28) if self.t_in > 0 else 1.0
        a = min(1.0, u * 3) * self.fade(t)
        if a <= 0:
            return
        s = ease_out_back(u, 1.7) if self.t_in > 0 else 1.0
        w, h = self.w, self.h
        c.save(); c.translate(self.x, self.base); c.scale(s, s)
        c.drawOval(skia.Rect.MakeLTRB(-w * 0.55, -w * 0.05, w * 0.7, w * 0.11), paint((40, 24, 10), 0.33 * a, blur=w * 0.06))
        sp = skia.Paint(AntiAlias=True); sp.setShader(steel_shader(-w / 2, w / 2)); sp.setAlphaf(a)
        op = paint(INK, 0.55 * a, stroke=w * 0.026)
        for lx in (-w * 0.32, w * 0.32):
            c.drawLine(lx, -h * 0.12, lx, 0, paint(INK, 0.7 * a, stroke=w * 0.07))
        p = skia.Path()
        p.moveTo(-w / 2, -h * 0.12); p.lineTo(-w / 2, -h * 0.78)
        p.cubicTo(-w / 2, -h * 1.02, w / 2, -h * 1.02, w / 2, -h * 0.78); p.lineTo(w / 2, -h * 0.12)
        p.quadTo(0, -h * 0.05, -w / 2, -h * 0.12); p.close()
        c.drawPath(p, sp); c.drawPath(p, op)
        c.drawLine(-w / 2 + 4, -h * 0.70, w / 2 - 4, -h * 0.70, paint(INK, 0.3 * a, stroke=w * 0.03))
        c.drawCircle(0, -h * 0.42, w * 0.10, paint(INK, 0.35 * a, stroke=w * 0.025))
        c.restore()


class Stream(Item):
    """Milk running along a path (drawn on from its start): a white body with a darker edge, a soft shadow on the
    carton and faint ripples travelling along it. pts = [(x, y), ...]; joined with smooth vertical S-bends."""
    z = 9

    def __init__(self, pts, t_in, dur=0.8, width=60, t_out=None, sfx=True, gain=0.2, speed=700):
        super().__init__(t_in, t_out, None, sfx)
        self.wd, self.dur, self.gain, self.speed = width, dur, gain, speed
        p = skia.Path(); p.moveTo(*pts[0])
        for (ax, ay), (bx, by) in zip(pts, pts[1:]):
            if abs(ax - bx) < 1 or abs(ay - by) < 1:
                p.lineTo(bx, by)
            else:
                my = (ay + by) / 2
                p.cubicTo(ax, my, bx, my, bx, by)
        self.p = p
        self.pm = skia.PathMeasure(p, False)
        self.len = self.pm.getLength()
        self.box = p.getBounds().makeOutset(width + 120, width + 120)

    def bounds(self, res):
        return self.box

    def cues(self):
        return [("slide", self.t_in, self.gain, {})]

    def draw(self, c, res, t):
        u = ease_in_out(ramp(t, self.t_in, self.dur))
        a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        seg = skia.Path()
        self.pm.getSegment(0, max(1.0, self.len * u), seg, True)
        w = self.wd
        sh = skia.Path(seg); sh.offset(w * 0.25 + 6, w * 0.4 + 10)
        c.drawPath(sh, paint((40, 24, 10), 0.22 * a, stroke=w + 4, blur=w * 0.3 + 6))
        c.drawPath(seg, paint(MILK_EDGE, a, stroke=w + max(8.0, w * 0.2)))
        c.drawPath(seg, paint(MILK, a, stroke=w))
        c.save(); c.translate(-w * 0.2, 0)
        c.drawPath(seg, paint((255, 255, 255), 0.9 * a, stroke=w * 0.12))
        c.restore()
        rp = paint((228, 223, 212), 0.75 * a, stroke=w * 0.28)
        per = max(w * 3.2, 160.0)
        rp.setPathEffect(skia.DashPathEffect.Make([per * 0.35, per * 0.65], -(t * self.speed) % per))
        c.drawPath(seg, rp)
        pos = self.pm.getPosTan(self.len * u)
        if pos and u < 1:
            c.drawCircle(pos[0].x(), pos[0].y(), w * 0.62, paint(MILK, a))


class Pour(Item):
    """Milk pouring straight down from (x, y0) into (x, y1): a wavering stream that narrows as it falls, a bright
    edge, ripples sliding down it and a splash crown where it lands. Starts at t_in (the head falls), stops at
    t_stop (the tail falls after it)."""
    z = 17

    def __init__(self, x, y0, y1, w, t_in, t_stop, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y0, self.y1, self.w, self.t_stop = x, y0, y1, w, t_stop

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w * 3, self.y0 - 100, self.x + self.w * 3, self.y1 + self.w * 2)

    def cues(self):
        return [("slide", self.t_in, 0.35, {})]

    def draw(self, c, res, t):
        a = self.fade(t)
        span = self.y1 - self.y0
        fall = 0.45
        head = self.y0 + span * ease_in_out(ramp(t, self.t_in, fall))
        tail = self.y0 + span * ease_in_out(ramp(t, self.t_stop, fall))
        if a <= 0 or head - tail < 2:
            return
        n = 40
        left, right = [], []
        for i in range(n + 1):
            y = tail + (head - tail) * i / n
            f = (y - self.y0) / span
            half = self.w / 2 * (1.0 - 0.28 * f)
            dx = self.w * 0.10 * math.sin(y / 260.0 - t * 7.0) * f + self.w * 0.04 * math.sin(y / 97.0 + t * 11.0)
            left.append((self.x + dx - half, y)); right.append((self.x + dx + half, y))
        p = skia.Path(); p.moveTo(*left[0])
        for pt in left[1:]:
            p.lineTo(*pt)
        for pt in reversed(right):
            p.lineTo(*pt)
        p.close()
        sh = skia.Path(p); sh.offset(self.w * 0.3, self.w * 0.35)
        c.drawPath(sh, paint((40, 24, 10), 0.2 * a, blur=self.w * 0.4))
        c.drawPath(p, paint(MILK, a))
        c.drawPath(p, paint(MILK_EDGE, a, stroke=max(6.0, self.w * 0.06)))
        hl = skia.Path(); hl.moveTo(left[0][0] + self.w * 0.18, left[0][1])
        for (lx, ly), (rx, ry) in zip(left[1:], right[1:]):
            hl.lineTo(lx + (rx - lx) * 0.2, ly)
        c.drawPath(hl, paint((255, 255, 255), 0.95 * a, stroke=self.w * 0.09))
        rp = paint((226, 221, 210), 0.8 * a, stroke=self.w * 0.22)
        per = self.w * 3.0
        rp.setPathEffect(skia.DashPathEffect.Make([per * 0.3, per * 0.7], -(t * 1600) % per))
        mid = skia.Path(); mid.moveTo((left[0][0] + right[0][0]) / 2 + self.w * 0.1, left[0][1])
        for (lx, ly), (rx, ry) in zip(left[1:], right[1:]):
            mid.lineTo((lx + rx) / 2 + self.w * 0.1, ly)
        c.drawPath(mid, rp)
        if head >= self.y1 - 1 and tail < self.y1 - 40:              # splash crown where it lands
            for k in range(7):
                ph = (t * 2.3 + k * 0.137) % 1.0
                ang = math.pi * (0.15 + 0.7 * ((k * 0.383) % 1.0))
                r = self.w * (0.6 + 1.6 * ph)
                dx, dy = math.cos(ang) * r * (1 if k % 2 else -1), -math.sin(ang) * r * 0.9 + 0.5 * (ph * 2.2) ** 2 * self.w
                c.drawCircle(self.x + dx, self.y1 + dy, self.w * 0.12 * (1 - ph), paint(MILK, a * (1 - ph)))


class Bracket(Item):
    """A red ink bracket ']' from y0 to y1 at x, drawing on, with a short tick out of its middle (pointing right) or
    a foot that runs left into the thing it claims (foot = (x, y) end point)."""
    z = 40

    def __init__(self, x, y0, y1, t_in, k=170, width=30, rgb=RED, dur=0.55, foot=None, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y0, self.y1, self.k, self.wd, self.rgb, self.dur = x, y0, y1, k, width, rgb, dur
        p = skia.Path()
        p.moveTo(x - k, y0); p.lineTo(x, y0); p.lineTo(x, y1)
        if foot:
            p.lineTo(foot[0], foot[1])
        else:
            p.lineTo(x - k, y1)
        self.p = p
        self.box = skia.Rect.MakeLTRB(min(x - k, foot[0] if foot else x) - 100, y0 - 100, x + 200, max(y1, foot[1] if foot else y1) + 100)

    def bounds(self, res):
        return self.box

    def cues(self):
        return [("marker", self.t_in, 0.5, {})]

    def draw(self, c, res, t):
        u = ease_in_out(ramp(t, self.t_in, self.dur))
        a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        c.drawPath(partial_path(self.p, u), paint(self.rgb, 0.95 * a, stroke=self.wd))


# ------------------------------------------------------------------ the film
def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    BOARD.make()                                                   # assets/prep/kraft.png (once)
    look = dict(LOOKS["paper"], board="kraft.png", bg=BG, grade=(1.02, 1.0, 0.965), dim=DIM, glow=0.05, vignette=0.55,
                grain=0.022, curve=0.16)
    film = Film(dur, fps=30, look=look)
    kit.use_look("paper")
    kit._cur.update(ink=INK, mute=MUTE, accent=GREEN, good=GREEN, bad=RED, on_accent=(255, 255, 255), dim=DIM,
                    panel=PAPER, rail=(150, 116, 80), shadow=False, glow=0.0)
    film.fade_in, film.fade_out = 0.0, 0.0                         # the last frame IS the first frame: no dip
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

    def photo(key, x, y, w, t_in, rot=0.0, tapes=((-0.5, -0.5, -40), (0.5, -0.5, 40)), t_out=None):
        """A photo stuck on with packing tape: a print without a pin, tape over two corners."""
        m = doc.meta[key]
        h = w * m["h"] / m["w"]
        pr = add(Print(key, x, y, w, rot=rot, t_in=t_in, pin=False, border=0.03, t_out=t_out))
        b = 0.03 * min(w, h)
        for fx, fy, r in tapes:
            px, py = x + fx * (w + 2 * b), y + fy * (h + 2 * b)
            add(Tape(px, py, 0.26 * w, 0.075 * w, r + rot, t_in + 0.22 if t_in > 0 else t_in, t_out=t_out))
        return pr, h

    # ============================================================ A  HOOK (frame 0): line 1
    AX0, AX1 = XL - CW / 2, XL + CW / 2
    Q1, Q2a, Q2b = "DO FARMERS GET", "₹80", " OF ₹100?"
    QS1 = min(700, fit(res, Q1, CW * 0.96, "cond", 0.03))
    QS2 = min(820, fit(res, Q2a + Q2b, CW * 0.96, "cond", 0.03))
    q1y = QS1 * 0.74
    q2y = q1y + 140 + QS2 * 0.74
    add(Txt(Q1, XL, q1y, QS1, -2.0, rgb=INK, track=0.03))
    w2a, w2b = tw(Q2a, QS2, 0.03), tw(Q2b, QS2, 0.03)
    q2x0 = XL - (w2a + w2b) / 2
    add(Txt(Q2a, q2x0, q2y, QS2, -2.0, rgb=GREEN, align="left", track=0.03))
    add(Txt(Q2b, q2x0 + w2a, q2y, QS2, -2.0, rgb=INK, align="left", track=0.03))
    RT = q2y + 300                                                 # top of the photo / jug row
    # the butter pack, taped on (left) and the AMUL jug (right)
    PW = 1720
    p1, p1h = photo("P01", AX0 + PW / 2 + 40, RT + 0.5 * PW * doc.meta["P01"]["h"] / doc.meta["P01"]["w"] + 40, PW, -2.0,
                    rot=-1.6)
    JW, JH = 800, 2500
    jA_x = AX1 - 430 - JW / 2
    t_spend = W(1, "spend") - 0.1
    t_80 = W(1, "eighty") - 0.05
    t_reset = L(13) - 1.3                                          # A is veiled then: back to its frame-0 state
    jA = add(Jug(jA_x, RT, JW, JH, -2.0, layers=[dict(v0=0, v1=F.JUG_AMUL, t=t_80 - 0.75, dur=0.8)],
                 hi=(F.FARMER_SHARE_LOW, t_80), t_reset=t_reset))
    assert jA_x + JW / 2 + 70 + max(tw("₹100", 190, 0.04), tw("₹80", 190 * 1.45, 0.04)) < AX1 + 60, "jug scale too wide"
    assert AX0 + PW + 40 < jA_x - JW / 2 - 200, "photo and jug collide"
    t_farm = W(1, "farmers") - 0.05
    add(Txt("FARMERS", jA_x - 20, jA.level(F.JUG_AMUL * 0.45), 175, t_farm, rgb=GREEN, track=0.08, t_out=t_reset - 0.65))
    add(PenMark("underline", q2x0 + w2a / 2, q2y + 70, w2a * 1.05, 40, t_in=t_80, dur=0.35, width=26, rgb=GREEN, seed=5,
                t_out=t_reset - 0.65))
    cue("impact", t_80 + 0.05, 0.35)
    # under the photo: the attribution
    py_b = RT + p1h + 140
    add(Txt("AMUL SAYS " + F.SHARE_RANGE_TXT + " OF EVERY " + F.OF_TXT, p1.x, py_b + 200, 205, -2.0, rgb=INK, track=0.05,
            max_w=PW))
    add(Txt("JAYEN MEHTA, GCMMF  ·  RURAL VOICE, JUN 25, 2022", p1.x, py_b + 430, 150, -2.0, rgb=MUTE, track=0.06, max_w=PW))
    t_est = t_farm + 0.35
    add(Stamp("AMUL'S OWN ESTIMATE", p1.x, py_b + 760, 190, rot=-4.0, t_in=t_est, rgb=RED, t_out=t_reset - 0.65))
    AB = max(py_b + 960, RT + JH + 60)                             # hook bottom
    # frame 0 and the end: the same key
    z0 = min(0.9, cam.fit(CW + 260, AB - (q1y - QS1 * 0.8) + 260, 0.95))
    hook_cy = ((q1y - QS1 * 0.8 - 120) + (AB + 120)) / 2
    hook_key = dict(x=XL, y=hook_cy, zoom=z0, rot=-0.25, radius=0.8 * FH / z0, strength=0.12, light=(XL, hook_cy),
                    at=SAFE_H / 2, ax=0.47)
    fw0 = kit.FW / z0
    assert AX0 > XL - 0.47 * fw0 + 0.03 * fw0 and AX1 < XL + (SAFE_W - 0.47) * fw0, (AX0, AX1, fw0)
    cam(0.0, **hook_key)
    cam(t_spend, **{**hook_key, "zoom": z0 * 1.015, "rot": -0.15})
    cam(t_80 + 0.35, **{**hook_key, "y": hook_cy + 120, "zoom": z0 * 1.05, "rot": 0.0, "light": (jA_x - 400, RT + JH * 0.5)})
    cam(E(1) + 0.05, **{**hook_key, "y": hook_cy + 160, "zoom": z0 * 1.065, "rot": 0.1, "light": (XL, RT + JH * 0.55)})

    # ============================================================ B  ELSEWHERE (right, row 0): line 2
    BX0, BX1 = XR - CW / 2, XR + CW / 2
    t2 = L(2)
    t_third = W(2, "third") - 0.05
    add(Txt("ELSEWHERE", XR, q1y, QS1, t2 - 0.1, rgb=INK, track=0.03))
    b2a, b2b = F.ELSE_TXT, " OF ₹100"
    QSb = min(QS2, fit(res, b2a + b2b, CW * 0.96, "cond", 0.03))
    wb2a, wb2b = tw(b2a, QSb, 0.03), tw(b2b, QSb, 0.03)
    bx0 = XR - (wb2a + wb2b) / 2
    add(Txt(b2a, bx0, q2y, QSb, t_third + 0.05, rgb=GREEN, align="left", track=0.03))
    add(Txt(b2b, bx0 + wb2a, q2y, QSb, t_third + 0.05, rgb=INK, align="left", track=0.03))
    assert wb2a + wb2b < CW
    for k_, line_ in enumerate(("JAYEN MEHTA,", "GCMMF", "RURAL VOICE,", "JUN 25, 2022")):
        add(Txt(line_, XR + JW / 2 + 110, RT + JH * 0.42 + k_ * 225, 165, t2 + 0.2, rgb=MUTE, align="left", track=0.06,
                t_out=L(3) - 0.1))
    assert XR + JW / 2 + 110 + tw("JUN 25, 2022", 165, 0.06) < BX1
    jB_x = XR
    v1, v2, v3 = F.JUG_ELSE
    t_fill = min(W(2, "farmers") - 0.1, t_third - 0.6)               # the milk creeps up to a third, landing on 'third'
    jB = add(Jug(jB_x, RT, JW, JH, t2 - 0.15, labels=(0, 100), layers=[
        dict(v0=0, v1=v1, t=t_fill, dur=t_third + 0.05 - t_fill),
        dict(v0=v1, v1=v1 + v2, t=t_third + 0.1, dur=0.35, rgb=GREY_F),
        dict(v0=v1 + v2, v1=100, t=t_third + 0.35, dur=0.35, rgb=RED_F)],
        refs=[dict(v=F.JUG_AMUL, t=t_third + 0.55, rgb=GREEN)]))
    # each third named inside its layer, its ≈ ₹33 under the name
    for (lo, hi_, name, rgb, tt) in ((0, v1, "FARMER", GREEN, t_third), (v1, v1 + v2, "PROCESSOR", PAPER, t_third + 0.3),
                                     (v1 + v2, 100, "SHOP", PAPER, t_third + 0.55)):
        my = jB.level((lo + hi_) / 2)
        add(Txt(name, jB_x - 20, my - 30, 165, tt, rgb=rgb, track=0.06, max_w=JW - 190))
        add(Txt(F.ELSE_TXT, jB_x - 20, my + 210, 230, tt + 0.05, rgb=rgb, track=0.03))
    assert abs(F.ELSEWHERE_EACH * 2 + F.FARMER_SHARE_ELSEWHERE - 1) < 1e-9
    add(Txt("AMUL'S ₹80", jB_x + JW / 2 + 110, jB.level(F.JUG_AMUL) + 70, 200, t_third + 0.6, rgb=GREEN, align="left",
            track=0.05, t_out=L(3) - 0.1))
    assert jB_x + JW / 2 + 110 + tw("AMUL'S ₹80", 200, 0.05) < BX1
    cue("impact", t_third + 0.1, 0.3)
    # camera: whip right; ride the fill
    blk(t2 + 0.3, XR, -100, RT + JH + 150, k=0.98, rot=0.3, strength=0.18, light=(XR, RT + 900), zmax=0.9)
    blk(t_third + 0.2, XR, -100, RT + JH + 150, k=1.02, rot=0.15, strength=0.18, light=(XR, jB.level(30)), zmax=0.9)
    blk(E(2) + 0.1, XR, -100, RT + JH + 150, k=1.035, rot=0.05, strength=0.18, light=(XR, jB.level(50)), zmax=0.9)

    # ============================================================ line 3: the two jugs side by side, HOW?
    t3 = L(3)
    t_how = W(3, "how") - 0.05
    t_reset_tags = t_reset - 0.65
    hx = (jA_x + jB_x) / 2
    HS = 1300
    hby = RT - 330                                                 # baseline, just above the jugs' mouths
    hy = hby - HS * 0.36
    add(Txt("HOW?", hx, hby, HS, t_how, rgb=INK, track=0.03, z=92, t_out=L(4) + 0.3))
    add(PenMark("underline", hx, hby + 110, tw("HOW?", HS, 0.03) * 1.1, 50, t_in=t_how + 0.3, dur=0.35, width=36,
                rgb=RED, seed=8, z=92, t_out=L(4) + 0.3))
    cue("impact", t_how + 0.05, 0.3)
    tgy0 = RT + JH + 110
    add(Tag("AMUL", jA_x, tgy0, 300, t3 + 0.25, rgb=BUTTER, text_rgb=INK, t_out=t_reset_tags))
    add(Tag("ELSEWHERE", jB_x, tgy0, 300, t3 + 0.35, rgb=INK, text_rgb=PAPER))
    NSZ = 760                                                      # the two farmer shares, big, under their jugs
    nby = tgy0 + 300 * 1.25 + 180 + NSZ * 0.74
    add(Txt(F.SHARE_TXT, jA_x, nby, NSZ, t3 + 0.3, rgb=GREEN, track=0.02, t_out=t_reset_tags))
    add(Txt(F.ELSE_TXT, jB_x, nby, NSZ, t3 + 0.4, rgb=GREEN, track=0.02))
    add(Txt("TO FARMERS", jA_x, nby + 270, 210, t3 + 0.35, rgb=INK, track=0.08, t_out=t_reset_tags))
    add(Txt("TO FARMERS", jB_x, nby + 270, 210, t3 + 0.45, rgb=INK, track=0.08))
    assert tw(F.ELSE_TXT, NSZ, 0.02) / 2 + tw(F.SHARE_TXT, NSZ, 0.02) / 2 < jB_x - jA_x - 300
    # the rest of rows 0 sinks back for this shot (the question, the photo, B's headline): only the jugs are left
    VA = (AX0 - 300, -900, BX1 + 300, RT - 60)
    VP = (AX0 - 300, RT - 130, jA_x - JW / 2 - 260, AB + 400)
    add(Veil(film, *VA, t3 - 0.05, t_reset_tags + 0.2, strength=1.0, dur=0.45))
    add(Veil(film, *VP, t3 - 0.05, t_reset_tags + 0.2, strength=1.0, dur=0.45))
    px0, px1 = jA_x - JW / 2 - 350, jB_x + JW / 2 + 450
    pw = px1 - px0
    zP = blk(t3 + 0.5, (px0 + px1) / 2, hby - HS - 250, nby + 420, w=pw, rot=0.0, strength=0.25, light=(hx, RT + 900),
             zmax=0.8)
    blk(E(3) + 0.15, (px0 + px1) / 2, hby - HS - 250, nby + 420, w=pw, k=1.025, rot=-0.15, strength=0.25,
        light=(hx, RT + 900), zmax=0.8)

    # ============================================================ C  THE CHAIN (right column, rows 1-2): lines 4-8
    CT = max(AB, nby + 400) + 1700
    t4 = L(4)
    t_own = W(4, "farmers") - 0.05                                # the stamp lands as the camera arrives
    t_36 = W(4, "Three") - 0.05
    add(Stamp("FARMER-OWNED", XR, CT + 330, 400, rot=-4.0, t_in=t_own, rgb=RED))
    tty = CT + 760 + 470 * 0.74
    add(Txt(F.FARMERS_TXT + " OWNERS", XR, tty, 470, t_36, rgb=GREEN, track=0.03))
    add(Txt(F.CAN_TXT, XR, tty + 300, 190, t_36 + 0.35, rgb=MUTE, track=0.06))
    cue("impact", t_36 + 0.05, 0.35)
    cue("shimmer", t_36 + 0.1, 0.4)
    CANW, PX, PY, NC, NR = 250, 365, 440, 9, 4
    assert NC * NR == F.CANS
    gt = tty + 300 + 260
    can_x = [XR + (j - (NC - 1) / 2) * PX for j in range(NC)]
    bases = [gt + 1.38 * CANW + i * PY for i in range(NR)]
    for i in range(NR):
        for j in range(NC):
            add(Can(can_x[j], bases[i], CANW, t_36 + 0.018 * (i * NC + j), ghost=t4 + 0.15))
    CB = bases[-1] + 40
    # line 5: nine streams of milk pour down and gather into the village co-ops
    t5 = L(5)
    t_vil = W(5, "Village") - 0.1
    SX = XR + 160                                                  # the main stream's x (runs between two vats)
    VT = CB + 650
    LW = 2900
    vil = add(Label(XR, VT + 280, LW, 560, t_vil + 0.25, "VILLAGE CO-OPERATIVES", "COLLECT THE MILK", ts=245, ss=165,
                    rot=-0.6))
    for j in range(NC):
        add(Stream([(can_x[j], CB - 30), (SX + (j - 4) * 70, VT + 40)], t_vil - 0.15 + 0.03 * abs(j - 4), dur=0.75, width=34,
                   sfx=(j == 4)))
    # line 6: on to the 18 milk unions (vats)
    t_18 = W(6, "Eighteen") - 0.05
    UT = VT + 560 + 560
    uni = add(Label(XR, UT + 260, LW, 520, t_18, "18 MILK UNIONS", "AT DISTRICT LEVEL  ·  PROCESS IT", ts=250, ss=160,
                    rot=0.5))
    assert F.UNIONS_TXT == "18"
    VW, VPX, VPY = 205, 320, 330
    vat_x = [XR + (j - 4) * VPX for j in range(9)]
    vbase = [UT + 520 + 130 + 1.25 * VW, UT + 520 + 130 + 1.25 * VW + VPY]
    k = 0
    for i in range(2):
        for j in range(9):
            add(Vat(vat_x[j], vbase[i], VW, t_18 + 0.12 + 0.025 * k)); k += 1
    assert k == F.DISTRICT_UNIONS
    assert abs(SX - XR) > VW / 2 + 45 and abs(SX - (XR + VPX)) > VW / 2 + 45     # the stream passes between two vats
    add(Stream([(SX, VT + 520), (SX, UT + 40)], t_18 - 0.35, dur=0.45, width=80))
    cue("impact", t_18 + 0.05, 0.25)
    # line 7: on to the federation, the brand, the shops
    t_fed = W(7, "federation") - 0.1
    t_brand = W(7, "brand") - 0.1
    FT = vbase[-1] + 520
    fed = add(Label(XR, FT + 280, LW, 560, t_fed + 0.1, "1 FEDERATION", "GCMMF  ·  SELLS IT", ts=270, ss=170, rot=-0.4))
    add(Stream([(SX, UT + 480), (SX, FT + 40)], t_fed - 0.45, dur=0.55, width=100))
    brand = add(Label(XR + 830, FT + 560 + 330, 1300, 400, t_brand, "BRAND: AMUL", ts=250, rgb=BUTTER, frame=False, rot=4.0,
                      tape=True, z=15))
    assert XR + 830 + 650 + 60 < XR + LW / 2 + 200 - 60, "brand sticker runs into the bracket"
    ST = FT + 560 + 700
    shop = add(Label(XR - 250, ST + 230, 2200, 460, E(7) - 0.25, "SHOPS", ts=270, rot=0.8))
    add(Stream([(SX, FT + 520), (SX - 250, ST + 40)], E(7) - 0.55, dur=0.4, width=100))
    # line 8: THE TWIST. A shopper pays ₹100; ₹80 goes back up to the farmers, at most ₹20 is left for everything else
    t8 = L(8)
    t_twist = W(8, "twist") - 0.1
    t_leaves = W(8, "leaves") - 0.05
    t_20 = W(8, "twenty") - 0.05
    t_else = W(8, "everything") - 0.05
    PT = ST + 460 + 330
    pay = add(Label(XR, PT + 250, 2700, 500, t_twist, "A SHOPPER PAYS ₹100", ts=270, rot=-0.5))
    add(Stream([(SX - 250, ST + 420), (SX - 250, PT + 30)], t_twist - 0.2, dur=0.3, width=70, sfx=False))
    BY = PT + 500 + 230
    BWD, BH = 2700, 330
    bar = add(SplitBar(XR, BY + BH / 2, BWD, BH, F.FARMER_SHARE_LOW / 100, t_leaves - 0.3, t_leaves - 0.1, t_20 - 0.15,
                       part_rgb=GREEN_F, rest_rgb=RED_F, part_dur=0.45, rest_dur=0.35, lift=0, outline=False))
    gx = XR - BWD / 2 + BWD * 0.4
    add(Txt(F.SHARE_TXT + "  BACK TO FARMERS", gx, BY + BH / 2 + 205 * 0.36, 205, t_leaves + 0.1, rgb=PAPER, track=0.06,
            z=72))
    rcx = XR - BWD / 2 + BWD * 0.9
    add(Txt("≤ " + F.LEFT_TXT, rcx, BY + BH / 2 + 220 * 0.36, 220, t_20 + 0.1, rgb=PAPER, track=0.03, z=72))
    assert tw(F.SHARE_TXT + "  BACK TO FARMERS", 205, 0.06) < BWD * 0.8 - 120 and tw("≤ " + F.LEFT_TXT, 220, 0.03) < BWD * 0.2 - 60
    tgy = BY + BH + 200
    tag = add(Tag("≤ " + F.LEFT_TXT + " FOR EVERYTHING ELSE", XR, tgy, 300, t_20 + 0.2, rgb=RED, text_rgb=PAPER))
    add(Txt("SHOPS INCLUDED  ·  AMUL'S OWN ESTIMATE", XR, tgy + 300 * 1.25 + 230, 175, t_else, rgb=INK, track=0.06))
    assert tw("≤ " + F.LEFT_TXT + " FOR EVERYTHING ELSE", 300, 0.06) + 300 < CW
    CB2 = tgy + 300 * 1.25 + 330
    # the green river: ₹80 runs from the bar back up the left side to the farmers' cans
    RX = XR - CW / 2 - 150
    river = add(Flow([(XR - BWD / 2 - 40, BY + BH / 2), (RX, BY + BH / 2), (RX, bases[1] - 150),
                      (can_x[0] - CANW / 2 - 80, bases[1] - 150)], t_leaves + 0.25, dur=1.3, width=110, rgb=GREEN_F,
                     coin_rgb=BUTTER, speed=1400, head=150, corner=300))
    # the red bracket: everything else (village co-ops to shops) shares what is left
    BRX = XR + LW / 2 + 200
    add(Bracket(BRX, VT, BY + BH / 2, t_20 + 0.05, k=200, width=30, foot=(XR + BWD / 2 + 40, BY + BH / 2), dur=0.6))
    cue("riser", t8 - 0.9, 0.3, dur=0.85)
    cue("impact", t_20 + 0.05, 0.45)
    # camera: down the right column, riding the milk
    blk(t4 + 0.35, XR, CT - 100, CB + 60, k=1.03, rot=-0.3, strength=0.35, zmax=0.92, light=(XR, CT + 330))
    blk(t_own + 0.3, XR, CT - 100, CB + 60, k=1.015, rot=-0.2, strength=0.3, zmax=0.92, light=(XR, CT + 600))
    blk(t_36 + 0.3, XR, CT - 100, CB + 60, k=1.0, rot=-0.1, strength=0.3, zmax=0.92, light=(XR, (gt + CB) / 2))
    blk(t_vil + 0.1, XR, gt - 200, VT + 640, k=1.0, rot=0.1, strength=0.3, zmax=0.92, light=(XR, VT))
    blk(t_18 + 0.15, XR, VT - 300, vbase[-1] + 120, k=1.0, rot=0.25, strength=0.3, zmax=0.92, light=(XR, UT + 500))
    blk(t_fed + 0.15, XR, UT + 400, FT + 1150, k=1.0, rot=0.1, strength=0.3, zmax=0.92, light=(XR, FT + 400))
    blk(t_brand + 0.2, XR, UT + 600, ST + 500, k=1.0, rot=-0.1, strength=0.3, zmax=0.92, light=(XR + 300, FT + 600))
    blk(t_twist + 0.2, XR, ST - 200, CB2 + 80, k=1.0, rot=-0.2, strength=0.3, zmax=0.95, light=(XR, PT + 400))
    blk(t_20 + 0.25, XR, ST - 250, CB2 + 100, k=1.0, rot=-0.1, strength=0.3, zmax=0.95, light=(XR + 300, BY))
    cxW = (RX + BRX) / 2
    zW = blk(t_else + 0.3, cxW, VT - 250, CB2 + 120, k=1.0, rot=0.0, strength=0.25, w=BRX - RX + 700, zmax=0.8,
             light=(XR, (VT + CB2) / 2))
    blk(E(8) + 0.1, cxW, VT - 250, CB2 + 120, k=1.015, rot=0.1, strength=0.25, w=BRX - RX + 700, zmax=0.8,
        light=(XR, (VT + CB2) / 2))
    assert zW > 0.5, zW

    # ============================================================ D  ₹1 LAKH CRORE (left, bottom): lines 9-10
    t9 = L(9)
    t_tr = W(9, "trillion") - 0.05
    t_10 = W(10, "ten") - 0.05
    DT = CB2 - 3850
    D_PW = 1500
    p2, p2h = photo("P02", AX0 + D_PW / 2 + 60, DT + 0.5 * D_PW * doc.meta["P02"]["h"] / doc.meta["P02"]["w"], D_PW,
                    t9 - 0.15, rot=1.4, tapes=((-0.5, -0.5, -40), (0.5, 0.5, -40)))
    tx = AX0 + D_PW + 300
    add(Txt("AMUL BRAND", tx, DT + 380, 300, t9, rgb=INK, align="left", track=0.04))
    add(Txt("TURNOVER", tx, DT + 380 + 330, 300, t9 + 0.1, rgb=INK, align="left", track=0.04))
    add(Txt("FY2025-26", tx, DT + 380 + 660, 240, t9 + 0.2, rgb=GREEN, align="left", track=0.05))
    add(Txt("APR 2025 – MAR 2026", tx, DT + 380 + 900, 160, t9 + 0.25, rgb=MUTE, align="left", track=0.06))
    assert tx + tw("APR 2025 – MAR 2026", 160, 0.06) < AX1 + 100 and tx + tw("AMUL BRAND", 300, 0.04) < AX1 + 100
    BS = min(640, fit(res, F.BRAND_TXT + "+", CW, "cond", 0.02))
    by = DT + p2h + 260 + BS * 0.74
    add(Txt(F.BRAND_TXT + "+", XL, by, BS, t_tr, rgb=INK, track=0.02))
    add(Txt("= ₹1 TRILLION  ·  GCMMF RESULTS, APR 5, 2026", XL, by + 300, 175, t_tr + 0.3, rgb=MUTE, track=0.06, max_w=CW))
    assert F.BRAND_TURNOVER_FY26 == 1e12
    cue("impact", t_tr + 0.05, 0.5)
    tg2 = by + 560
    add(Tag("$10B+", XL, tg2, 430, t_10, rgb=GREEN_F, text_rgb=PAPER))
    assert F.usd_now > 10e9
    add(Txt("≈ " + F.USD_TXT + " AT " + F.FX_TXT, XL, tg2 + 430 * 1.25 + 260, 165, t_10 + 0.3, rgb=MUTE, track=0.06,
            max_w=CW))
    cue("impact", t_10 + 0.05, 0.4)
    DB = tg2 + 430 * 1.25 + 360
    blk(t9 + 0.35, XL, DT - 150, DB + 80, k=1.0, rot=-0.25, strength=0.3, zmax=0.92, light=(XL, DT + 900))
    blk(t_tr + 0.25, XL, DT - 150, DB + 80, k=1.02, rot=-0.1, strength=0.3, zmax=0.92, light=(XL, by - 200))
    blk(t_10 + 0.25, XL, DT - 150, DB + 80, k=1.04, rot=0.1, strength=0.3, zmax=0.92, light=(XL, tg2 + 200))
    blk(E(10) + 0.05, XL, DT - 150, DB + 80, k=1.05, rot=0.15, strength=0.3, zmax=0.92, light=(XL, tg2 + 200))

    # ============================================================ E  31 MILLION LITRES A DAY (left, above D): line 11
    t11 = L(11)
    t_31 = W(11, "thirty") - 0.05
    t_day = W(11, "day") - 0.1
    ET = DT - 3600
    BCW = 1050
    bcx = AX0 + BCW / 2 + 260
    bcb = ET + 600 + 1.38 * BCW + 300
    bigcan = add(Can(bcx, bcb, BCW, t11 - 0.1, sfx=True, open_=True))
    add(Pour(bcx, ET - 1300, bigcan.mouth()[1] + 5, 150, t11 - 0.5, E(11) - 0.35))   # stops before the camera climbs
    nx = (bcx + BCW / 2 + AX1) / 2 + 80
    add(Txt("31", nx, ET + 600 + 1150 * 0.74, 1150, t_31, rgb=INK, track=0.02))
    add(Txt("MILLION", nx, ET + 600 + 1150 * 0.74 + 420, 380, t_31 + 0.08, rgb=INK, track=0.04))
    add(Txt("LITRES", nx, ET + 600 + 1150 * 0.74 + 420 + 360, 300, t_31 + 0.18, rgb=MUTE, track=0.08))
    assert F.LITRES_TXT == "31 MILLION"
    cue("impact", t_31 + 0.05, 0.45)
    add(Stamp("EVERY DAY", nx, ET + 600 + 1150 * 0.74 + 420 + 360 + 430, 330, rot=-3.0, t_in=t_day, rgb=RED))
    add(Txt("GCMMF, FY2025-26", XL, bcb + 760, 165, t_day + 0.3, rgb=MUTE, track=0.06))
    EB = bcb + 860
    assert EB < DT - 300, (EB, DT)
    blk(t11 + 0.35, XL, ET - 400, EB + 60, k=1.0, rot=0.2, strength=0.3, zmax=0.92, light=(XL, ET + 1200))
    blk(t_31 + 0.3, XL, ET - 400, EB + 60, k=1.02, rot=0.05, strength=0.3, zmax=0.92, light=(nx - 300, ET + 1200))
    blk(t_day + 0.25, XL, ET - 400, EB + 60, k=1.04, rot=-0.1, strength=0.3, zmax=0.92, light=(XL, bcb))

    # ============================================================ F  THE LESSON (left, above E): line 12
    t12 = L(12)
    t_thin = W(12, "thin") - 0.05
    t_huge = W(12, "huge") - 0.05
    t_giant = W(12, "giant") - 0.1
    FTp = ET - 4700
    add(Tag("THE LESSON", XL, FTp, 340, t12 - 0.1, rgb=INK, text_rgb=PAPER))
    CNW, CNPX, CNPY = 300, 390, 480
    base = FTp + 425 + 350 + 3 * CNPY + 1.38 * CNW
    tx1, tx2 = XL - 1050, XL + 950
    # thin margin: a thin red sliver lying flat (the ₹20 at most that is left)
    add(SplitBar(tx1, base - 40, 1500, 80, 1.0, t_thin, t_thin, None, part_rgb=RED_F, part_dur=0.35, lift=0, outline=False))
    add(Txt("THIN MARGIN", tx1, base + 400, 330, t_thin + 0.1, rgb=RED, track=0.05))
    add(Txt("×", XL - 80, base - 330, 600, t_huge - 0.25, rgb=INK))
    # huge volume: a tall stack of cans
    for r in range(4):
        for q in range(3):
            add(Can(tx2 + (q - 1) * CNPX, base - r * CNPY, CNW, t_huge + 0.025 * (r * 3 + q), ghost=t12 + 0.2))
    add(Txt("HUGE VOLUME", tx2, base + 400, 330, t_huge + 0.1, rgb=INK, track=0.05))
    assert tx1 - 750 > AX0 - 100 and tx2 + CNPX + CNW / 2 < AX1 + 100
    add(Stamp("= A GIANT", XL, base + 1050, 560, rot=-3.0, t_in=t_giant, rgb=GREEN))
    FB = base + 1560
    assert FB < ET - 500, (FB, ET)
    cue("impact", t_giant + 0.05, 0.4)
    blk(t12 + 0.35, XL, FTp - 250, FB + 60, k=1.0, rot=-0.2, strength=0.3, zmax=0.92, light=(XL, base - 300))
    blk(t_huge + 0.2, XL, FTp - 250, FB + 60, k=1.02, rot=-0.05, strength=0.3, zmax=0.92, light=(tx2, base - 400))
    blk(t_giant + 0.25, XL, FTp - 250, FB + 60, k=1.04, rot=0.1, strength=0.3, zmax=0.92, light=(XL, base + 400))
    assert FTp - 400 > AB + 400, (FTp, AB)

    # ============================================================ the close: crane up to the opening frame (line 13)
    t13 = L(13)
    t_home = min(dur - 0.35, W(13, "remember") + 0.1)
    mid_y = (hook_cy + (FTp + FB) / 2) / 2
    zmid = z0 * 0.6
    cam(t13 + 0.6, XL, mid_y, zmid, 0.3, radius=0.9 * FH / zmid, strength=0.12, light=(XL, mid_y), at=SAFE_H / 2, ax=0.47)
    cam(t_home, **hook_key)
    cam(dur, **hook_key)
    assert t_home - (t13 + 0.6) > 0.6, (t13, t_home)
    assert t_reset > L(12) + 0.5                                   # A was veiled long before (from line 4)
    cue("riser", t_home - 0.9, 0.22, dur=0.85)

    # ============================================================ veils: old clusters sink back while the camera is away
    VB = max(AB, nby + 400) + 300
    add(Veil(film, AX0 - 300, -900, AX1 + 300, VB, t4 - 0.1, t13 - 0.25, strength=1.0))               # A, above F
    add(Veil(film, BX0 - 300, -900, BX1 + 300, VB, t4 - 0.1, None, strength=1.0))                      # B, above C
    add(Veil(film, hx - 900, -900, hx + 900, AB + 700, t4 - 0.1, None, strength=1.0))                  # HOW?
    add(Veil(film, RX - 300, CT - 400, BRX + 400, CB2 + 300, t9 + 0.3, None, strength=1.0))            # C, off right
    add(Veil(film, AX0 - 300, DT - 300, AX1 + 300, DB + 300, t11 - 0.05, None, strength=1.0))         # D, below E
    add(Veil(film, AX0 - 300, ET - 500, AX1 + 300, EB + 200, t12 - 0.05, None, strength=1.0))         # E, below F
    return film
