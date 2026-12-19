"""100 WHAT HAPPENS WHEN YOU BUY A STOCK? Vertical Short (1080x1920) on this film's own board, THE PLUMBING ROOM
(make_board.py: a dark poured-concrete basement wall cast in plywood formwork, tie holes and all). The hidden plumbing
of a trade is bolted to it: copper pipes on brackets, glass pneumatic tubes, capsules that shoot through them, a
lockout tag on a shut valve, a diverter, a match chamber, a holding tank with a gauge, the clearinghouse valve, enamel
plates and sprayed stencils. One colour per thing, kept the whole film: GREEN is cash, ORANGE your buy order, BLUE
the seller's order, GOLD the share, RED "shut / not yet".

Remake of 016_buying_a_share: every figure comes from facts.py (the old spec's constants and asserts, re-run, plus a
check of every string shown); script.json fact_notes maps them line by line. Nothing was researched again. Figures
appear whole (fixed strings), never rolling through other values.

    row 0   A  HOOK (frame 0): WHO GETS YOUR MONEY?      --whip-->   B  YOUR APP = BROKER: the phone drops a BUY
               YOU -> tube -> ANOTHER INVESTOR; the                      ORDER capsule; exchange OR market maker;
               branch to THE COMPANY shut, ALMOST NEVER                  the match chamber: MATCHED
                        ^                                                        | (the pair drops)
                        | crane (the loop)                                       v
    row 1               |                          <--actuator--     C  NOT FINAL YET: the holding tank, the gauge
            D  SETTLEMENT DAY: the clearinghouse valve swaps                sweeps one day, T+1, SINCE MAY 28, 2024,
               cash (to the seller) and the share (to you)                  T+2 struck
                        | (tilt)
    row 2   E  YOU OWN A SLICE: the Apple store photo, a hairline slice; 1 SHARE OF 14,532,182,000

The last line cranes up from E back to A and lands on the frame-0 key (the Short loops on the same picture).

World units are 4K px at zoom 1; a vertical frame at zoom z shows 3840/z x 6827/z. kit.Cam keeps every hero in the top
70 % / left 88 %; kit.CaptionBand keeps the caption band clean. Every time comes from the voice (kit.Timing: heard
word times).

Items written here: Pipe (copper, shaded, couplings and wall brackets), Tube (glass pneumatic tube, flow pulses),
Capsule (rides a path on keyed distances), Wheel (handwheel valve that spins), LockTag (a lockout tag that swings),
Plate (enamel sign, can flip to new words), Spray (stencil type sprayed on the wall), Gauge (needle sweeps one turn),
Phone, Rack (blinking lights), SteelFrame (a photo bolted in a steel frame), GlassBox, Diverter, Hazard, Hairline,
Pulse; Glow, Flash and Veil are from 097.
"""
import math
import pathlib
import sys

import numpy as np
import skia

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "_kit"))                                    # films/_kit
sys.path.insert(0, str(HERE))                                                    # facts.py, make_board.py
import kit                                                                       # noqa: E402
import facts as F                                                                # noqa: E402
import make_board as BOARD                                                       # noqa: E402
from kit import Cam, CaptionBand, Tag, Timing, Txt, fit                          # noqa: E402
from engine import (LOOKS, SAMPLING, Film, Item, PenMark, Stamp, clamp, ease_in_out,  # noqa: E402
                    ease_out_back, ease_out_cubic, paint, partial_path, ramp, text_width, tile_image)

# ------------------------------------------------------------------ the look
INK = (240, 237, 228)            # stencil paint / cream type on the concrete
MUTE = (172, 170, 162)           # small print
GREEN = (46, 204, 113)           # cash
ORANGE = (255, 132, 36)          # your buy order
BLUE = (70, 160, 255)            # the seller's order
GOLD = (245, 197, 66)            # the share
RED = (226, 56, 44)              # shut / not yet
NAVY = (16, 28, 48)              # ink on enamel
ENAMEL = (236, 232, 220)
STEEL = (128, 134, 140)
BG = (9, 9, 9)
DIM = (6, 6, 6)

XL, XR = -2700, 2700             # column centres
CW = 3500                        # cluster width
FH = kit.FORMATS["short"]["fh"]


# ------------------------------------------------------------------ helpers
def rrect(x0, y0, x1, y1, r):
    return skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y1), r, r)


def mix(a, b, k):
    return tuple(int(x + (y - x) * k) for x, y in zip(a, b))


def shade(rgb, k):
    return tuple(int(clamp(v * k, 0, 255)) for v in rgb)


def rpath(pts, rad):
    """Polyline with rounded corners (rad = one radius or one per corner)."""
    p = skia.Path()
    p.moveTo(*pts[0])
    for i in range(1, len(pts) - 1):
        a, b, c = pts[i - 1], pts[i], pts[i + 1]
        r0 = rad[i - 1] if isinstance(rad, (list, tuple)) else rad
        r = min(r0, 0.5 * math.dist(a, b), 0.5 * math.dist(b, c))
        if r < 1:
            p.lineTo(*b)
        else:
            p.arcTo(b[0], b[1], c[0], c[1], r)
    p.lineTo(*pts[-1])
    return p


def dtext(c, res, text, x, y, size, font, p, track=0.0, align="center"):
    """draw_text with any paint (blur, blend), letter tracking as the engine does it."""
    f = res.font(font, size)
    widths = f.getWidths(f.textToGlyphs(text))
    gap = track * size
    total = sum(widths) + gap * (len(text) - 1)
    x0 = x - total / 2 if align == "center" else x - total if align == "right" else x
    cx = x0
    for i, ch in enumerate(text):
        c.drawString(ch, cx, y, f, p)
        cx += widths[i] + gap
    return total


def cap_h(res, font, size):
    return res.font(font, size).getMetrics().fCapHeight


# ------------------------------------------------------------------ atmosphere (from 097)
class Glow(Item):
    """A soft pool of light on the wall (screen blend): a work lamp over each cluster."""
    z = -90

    def __init__(self, x, y, r, a=0.12, rgb=(255, 214, 160), t_in=-3.0, t_out=None):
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

    def __init__(self, x, y, r, t, a=0.35, rgb=GOLD, dur=0.7):
        super().__init__(x, y, r, a, rgb, t)
        self.dur = dur

    def visible(self, t):
        return self.t_in - 0.01 <= t <= self.t_in + self.dur + 0.05

    def draw(self, c, res, t):
        u = ramp(t, self.t_in, self.dur)
        if u <= 0 or u >= 1:
            return
        A = self.a * math.sin(math.pi * u) ** 1.5
        g = skia.GradientShader.MakeRadial(skia.Point(self.x, self.y), self.r,
                                           [skia.Color(*self.rgb, int(255 * A)), skia.Color(*self.rgb, 0)], [0.0, 1.0])
        p = skia.Paint(AntiAlias=True); p.setShader(g); p.setBlendMode(skia.BlendMode.kScreen)
        c.drawCircle(self.x, self.y, self.r, p)


class Veil(Item):
    """(from 080/097) An old cluster sinks back into the wall: the board's own texture drawn over a world rectangle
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


# ------------------------------------------------------------------ the plumbing
class Pipe(Item):
    """A copper pipe along a polyline (rounded bends), shaded as a cylinder lit from the upper left, with couplings
    and steel wall brackets. draw=seconds makes it run on from its first point."""
    z = 3

    def __init__(self, pts, r=80, t_in=-3.0, t_out=None, rad=None, couplings=(), brackets=0, draw=0.0, alpha=1.0,
                 rgb=(176, 100, 54), caps=True, z=None):
        super().__init__(t_in, t_out, z, False)
        self.pts, self.r, self.draw_t, self.alpha, self.rgb, self.caps = pts, r, draw, alpha, rgb, caps
        self.path = rpath(pts, rad if rad is not None else 2.4 * r)
        self.pm = skia.PathMeasure(self.path, False)
        self.len = self.pm.getLength()
        marks = [("c", f) for f in couplings]
        if brackets:
            marks += [("b", (i + 0.5) / brackets) for i in range(brackets)]
        self.marks = marks
        self.box = self.path.getBounds().makeOutset(3 * r + 80, 3 * r + 80)

    def bounds(self, res):
        return self.box

    def _band(self, c, d, along, across, rgb, a, bolt=False):
        ok = self.pm.getPosTan(d)
        (pt, tan) = ok
        ang = math.degrees(math.atan2(tan.y(), tan.x()))
        c.save(); c.translate(pt.x(), pt.y()); c.rotate(ang)
        R = skia.Rect.MakeXYWH(-along / 2, -across / 2, along, across)
        c.drawRect(R.makeOffset(self.r * 0.2, self.r * 0.45), paint((0, 0, 0), 0.45 * a, blur=self.r * 0.3))
        g = skia.GradientShader.MakeLinear([skia.Point(0, -across / 2), skia.Point(0, across / 2)],
                                           [skia.Color(*shade(rgb, 1.25), int(255 * a)), skia.Color(*rgb, int(255 * a)),
                                            skia.Color(*shade(rgb, 0.5), int(255 * a))], [0.0, 0.35, 1.0])
        bp = skia.Paint(AntiAlias=True); bp.setShader(g)
        c.drawRRect(skia.RRect.MakeRectXY(R, along * 0.2, along * 0.2), bp)
        if bolt:
            for s in (-1, 1):
                c.drawCircle(0, s * (across / 2 + self.r * 0.25), self.r * 0.2, paint(shade(rgb, 0.55), a))
                c.drawCircle(-self.r * 0.04, s * (across / 2 + self.r * 0.25) - self.r * 0.04, self.r * 0.1, paint(shade(rgb, 1.3), a))
        c.restore()

    def draw(self, c, res, t):
        a = self.alpha * self.fade(t) * (ramp(t, self.t_in, 0.3) if self.t_in > 0 and self.draw_t <= 0 else 1.0)
        if a <= 0:
            return
        u = ease_in_out(ramp(t, self.t_in, self.draw_t)) if self.draw_t > 0 else 1.0
        if u <= 0:
            return
        path = partial_path(self.path, u)
        r = self.r

        def stroke(rgb, w, dx, dy, aa=1.0, blur=None):
            p = paint(rgb, a * aa, stroke=w, blur=blur)
            p.setStrokeCap(skia.Paint.kButt_Cap)
            if dx or dy:
                c.save(); c.translate(dx, dy); c.drawPath(path, p); c.restore()
            else:
                c.drawPath(path, p)

        stroke((0, 0, 0), 2 * r, r * 0.3, r * 0.6, 0.55, r * 0.5)                     # shadow on the wall
        base = self.rgb
        stroke(shade(base, 0.48), 2 * r, 0, 0)
        stroke(shade(base, 0.82), 1.66 * r, -0.05 * r, -0.07 * r)
        stroke(base, 1.08 * r, -0.17 * r, -0.21 * r)
        stroke(shade(base, 1.28), 0.42 * r, -0.33 * r, -0.39 * r, 0.85)
        stroke((255, 226, 196), 0.10 * r, -0.40 * r, -0.47 * r, 0.55)
        for kind, f in self.marks:
            d = f * self.len
            if d > u * self.len:
                continue
            if kind == "c":
                self._band(c, d, 0.55 * r, 2.32 * r, shade(base, 0.92), a)
            else:
                self._band(c, d, 0.42 * r, 2.5 * r, STEEL, a, bolt=True)
        if self.caps and u >= 1:
            for d in (1.0, self.len - 1.0):
                self._band(c, d, 0.5 * r, 2.4 * r, shade(base, 0.85), a)


class Tube(Item):
    """A glass pneumatic tube along a polyline: two bright edges, a faint glass body, a highlight, steel collars at
    the ends. pulses = [(t0, dur, rgb)]: a glow runs along it (something flowing)."""
    z = 5

    def __init__(self, pts, r=150, t_in=-3.0, t_out=None, rad=None, pulses=(), alpha=1.0, collars=True, draw=0.0, z=None):
        super().__init__(t_in, t_out, z, False)
        self.pts, self.r, self.alpha, self.collars, self.draw_t = pts, r, alpha, collars, draw
        self.path = rpath(pts, rad if rad is not None else 2.6 * r)
        self.pm = skia.PathMeasure(self.path, False)
        self.len = self.pm.getLength()
        self.pulses = list(pulses)
        self.box = self.path.getBounds().makeOutset(2 * r + 80, 2 * r + 80)

    def bounds(self, res):
        return self.box

    def segment(self, d0, d1):
        out = skia.Path()
        self.pm.getSegment(max(0.0, d0), min(self.len, d1), out, True)
        return out

    def draw(self, c, res, t):
        a = self.alpha * self.fade(t) * (ramp(t, self.t_in, 0.3) if self.t_in > 0 and self.draw_t <= 0 else 1.0)
        if a <= 0:
            return
        u = ease_in_out(ramp(t, self.t_in, self.draw_t)) if self.draw_t > 0 else 1.0
        if u <= 0:
            return
        path = partial_path(self.path, u)
        r = self.r

        def sp(rgb, aa, w, blur=None, cap=skia.Paint.kButt_Cap):
            p = paint(rgb, a * aa, stroke=w, blur=blur); p.setStrokeCap(cap)
            return p

        c.save(); c.translate(r * 0.25, r * 0.5)
        c.drawPath(path, sp((0, 0, 0), 0.22, 2 * r, r * 0.6))                         # faint shadow
        c.restore()
        c.drawPath(path, sp((160, 190, 200), 0.10, 2 * r))                            # the glass body
        c.drawPath(path, sp((0, 0, 0), 0.18, 1.5 * r))                                # darker inside
        for (t0, dur, rgb) in self.pulses:                                            # flow glow
            k = ramp(t, t0, dur)
            if 0 < k < 1:
                head = ease_in_out(k) * (self.len + 0.5 * self.len) - 0.0
                seg = self.segment(head - 0.5 * self.len, head)
                fa = math.sin(math.pi * k) ** 0.6
                c.drawPath(seg, sp(rgb, 0.35 * fa, 1.8 * r, r * 0.6))
                c.drawPath(seg, sp(rgb, 0.55 * fa, 0.7 * r, r * 0.2))
        # the two edges: a bright ring of glass
        c.saveLayerAlpha(self.box, int(255 * a))
        c.drawPath(path, sp((214, 232, 238), 0.75, 2 * r))
        ep = sp((0, 0, 0), 1.0, 2 * r - 0.16 * r); ep.setBlendMode(skia.BlendMode.kDstOut)
        c.drawPath(path, ep)
        c.restore()
        c.save(); c.translate(-0.42 * r, -0.5 * r)
        c.drawPath(path, sp((255, 255, 255), 0.30, 0.10 * r))                        # highlight streak
        c.restore()
        if self.collars and u >= 1:
            for d in (2.0, self.len - 2.0):
                pt, tan = self.pm.getPosTan(d)
                ang = math.degrees(math.atan2(tan.y(), tan.x()))
                c.save(); c.translate(pt.x(), pt.y()); c.rotate(ang)
                R = skia.Rect.MakeXYWH(-0.35 * r, -1.18 * r, 0.7 * r, 2.36 * r)
                g = skia.GradientShader.MakeLinear([skia.Point(0, R.top()), skia.Point(0, R.bottom())],
                                                   [skia.Color(196, 202, 206, int(255 * a)), skia.Color(110, 116, 122, int(255 * a)),
                                                    skia.Color(52, 56, 60, int(255 * a))], [0.0, 0.4, 1.0])
                bp = skia.Paint(AntiAlias=True); bp.setShader(g)
                c.drawRRect(skia.RRect.MakeRectXY(R, 0.1 * r, 0.1 * r), bp)
                c.restore()


class Pulse(Item):
    """A glow running once along any path (a signal down a copper line)."""
    z = 8

    def __init__(self, path, t0, dur, rgb, width, tail=0.45):
        super().__init__(t0, None, None, False)
        self.path, self.t0, self.dur, self.rgb, self.w, self.tail = path, t0, dur, rgb, width, tail
        self.pm = skia.PathMeasure(path, False)
        self.len = self.pm.getLength()
        self.box = path.getBounds().makeOutset(width * 2 + 100, width * 2 + 100)

    def visible(self, t):
        return self.t0 - 0.01 <= t <= self.t0 + self.dur + 0.05

    def bounds(self, res):
        return self.box

    def draw(self, c, res, t):
        k = ramp(t, self.t0, self.dur)
        if k <= 0 or k >= 1:
            return
        head = ease_in_out(k) * self.len * (1 + self.tail)
        seg = skia.Path()
        self.pm.getSegment(max(0.0, head - self.tail * self.len), min(self.len, head), seg, True)
        fa = min(1.0, 4 * (1 - k)) * min(1.0, 6 * k)
        for w, aa, bl in ((2.6, 0.30, 0.8), (1.2, 0.55, 0.3), (0.45, 0.9, None)):
            p = paint(self.rgb, aa * fa, stroke=self.w * w, blur=self.w * bl if bl else None)
            p.setStrokeCap(skia.Paint.kRound_Cap); p.setBlendMode(skia.BlendMode.kScreen)
            c.drawPath(seg, p)


class Capsule(Item):
    """A pneumatic capsule riding a path: keys = [(t, d)], d = world px along the path (held before the first key and
    after the last, eased in between). The body follows the path's direction (until fix_from px, then keeps that
    angle); the label never reads upside down. ghost=True draws a dashed outline (a route it could also take)."""
    z = 30

    def __init__(self, path, keys, rgb, label, r=120, length=480, t_in=-3.0, t_out=None, label_size=None, ghost=False,
                 fix_from=None, font="cond", z=None, whoosh=True, angle=None):
        super().__init__(t_in, t_out, z, True)
        self.angle = angle
        self.path, self.keys, self.rgb, self.label = path, sorted(keys), rgb, label
        self.r, self.L, self.ls, self.ghost, self.fix_from, self.font = r, length, label_size or 1.15 * r, ghost, fix_from, font
        self.pm = skia.PathMeasure(path, False)
        self.len = self.pm.getLength()
        self.box = path.getBounds().makeOutset(length + 800, length + 800)
        self.whoosh = whoosh

    def cues(self):
        if not self.whoosh or self.ghost:
            return []
        out = []
        for (t0, d0), (t1, d1) in zip(self.keys, self.keys[1:]):
            if abs(d1 - d0) > 300:
                out.append(("slide", t0, 0.45, {}))
        return out

    def dist(self, t):
        k = self.keys
        if t <= k[0][0]:
            return k[0][1]
        for (t0, d0), (t1, d1) in zip(k, k[1:]):
            if t <= t1:
                return d0 + (d1 - d0) * ease_in_out((t - t0) / max(1e-6, t1 - t0))
        return k[-1][1]

    def speed(self, t):
        return abs(self.dist(t + 0.02) - self.dist(t - 0.02)) / 0.04

    def bounds(self, res):
        return self.box

    def pose(self, t):
        d = max(0.0, self.dist(t))
        pt, tan = self.pm.getPosTan(min(d, self.len))
        x, y = pt.x(), pt.y()
        if d > self.len:                                                 # run on past the end (into a plate)
            x += tan.x() * (d - self.len); y += tan.y() * (d - self.len)
        if self.fix_from is not None and d > self.fix_from:
            _, tan = self.pm.getPosTan(self.fix_from)
        ang = self.angle if self.angle is not None else math.degrees(math.atan2(tan.y(), tan.x()))
        return x, y, ang

    def draw(self, c, res, t):
        a = self.fade(t) * (ramp(t, self.t_in, 0.2) if self.t_in > 0 else 1.0)
        if a <= 0:
            return
        x, y, ang = self.pose(t)
        r, L = self.r, self.L
        v = self.speed(t)
        c.save(); c.translate(x, y); c.rotate(ang)
        body = rrect(-L / 2, -r, L / 2, r, r)
        if self.ghost:
            p = paint(self.rgb, 0.75 * a, stroke=r * 0.14)
            p.setPathEffect(skia.DashPathEffect.Make([r * 0.45, r * 0.3], 0))
            c.drawRRect(body, p)
            c.drawRRect(body, paint(self.rgb, 0.10 * a))
        else:
            if v > 1500:                                                                 # motion streak
                k = min(1.0, (v - 1500) / 6000)
                for i in range(1, 5):
                    off = -math.copysign(1, self.dist(t + 0.02) - self.dist(t - 0.02)) * i * 0.18 * L * k
                    c.drawRRect(rrect(-L / 2 + off, -r, L / 2 + off, r, r), paint(self.rgb, 0.12 * a * (1 - i / 5)))
            c.drawRRect(rrect(-L / 2 + r * 0.25, -r + r * 0.5, L / 2 + r * 0.25, r + r * 0.5, r), paint((0, 0, 0), 0.5 * a, blur=r * 0.35))
            # steel ends, coloured band
            g = skia.GradientShader.MakeLinear([skia.Point(0, -r), skia.Point(0, r)],
                                               [skia.Color(226, 230, 232, int(255 * a)), skia.Color(140, 146, 152, int(255 * a)),
                                                skia.Color(70, 74, 80, int(255 * a))], [0.0, 0.45, 1.0])
            bp = skia.Paint(AntiAlias=True); bp.setShader(g)
            c.drawRRect(body, bp)
            band = skia.Rect.MakeLTRB(-L / 2 + 0.17 * L, -r, L / 2 - 0.17 * L, r)
            g2 = skia.GradientShader.MakeLinear([skia.Point(0, -r), skia.Point(0, r)],
                                                [skia.Color(*shade(self.rgb, 1.18), int(255 * a)), skia.Color(*self.rgb, int(255 * a)),
                                                 skia.Color(*shade(self.rgb, 0.55), int(255 * a))], [0.0, 0.4, 1.0])
            b2 = skia.Paint(AntiAlias=True); b2.setShader(g2)
            c.save(); c.clipRRect(body, skia.ClipOp.kIntersect, True)
            c.drawRect(band, b2)
            for sx in (band.left(), band.right()):
                c.drawLine(sx, -r, sx, r, paint((20, 20, 22), 0.6 * a, stroke=r * 0.07))
            c.drawLine(-L / 2 + r * 0.6, -0.55 * r, L / 2 - r * 0.6, -0.55 * r, paint((255, 255, 255), 0.35 * a, stroke=r * 0.12))
            c.restore()
        # the label, upright
        flip = 90 < (ang % 360) < 270
        if flip:
            c.rotate(180)
        ink = (14, 16, 20) if kit.lum(self.rgb) > 120 else (250, 248, 240)
        if self.ghost:
            ink = self.rgb
        size = min(self.ls, fit(res, self.label, 0.62 * L, self.font, 0.04))
        f = res.font(self.font, size)
        ch = f.getMetrics().fCapHeight
        dtext(c, res, self.label, 0, ch / 2, size, self.font, paint(ink, a), 0.04, "center")
        c.restore()


class Wheel(Item):
    """A valve handwheel seen face on (rim, five spokes, hub), on a stem; spins = [(t0, dur, turns)]."""
    z = 34

    def __init__(self, x, y, r, rgb=RED, t_in=-3.0, spins=(), body=None, jolt=None, z=None):
        super().__init__(t_in, None, z, True)
        self.x, self.y, self.r, self.rgb, self.spins, self.body, self.jolt = x, y, r, rgb, list(spins), body, jolt

    def cues(self):
        out = [("ticks", t0, 0.55, {}) for (t0, dur, n) in self.spins]
        if self.jolt is not None:
            out.append(("click", self.jolt, 0.8, {}))
        return out

    def bounds(self, res):
        R = self.r * 1.6
        return skia.Rect.MakeLTRB(self.x - R, self.y - R, self.x + R, self.y + R)

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        ang = sum(ease_in_out(ramp(t, t0, d)) * 360 * n for (t0, d, n) in self.spins)
        if self.jolt is not None:
            k = ramp(t, self.jolt, 0.5)
            if 0 < k < 1:
                ang += 9 * math.sin(k * math.pi * 5) * (1 - k)
        r = self.r
        c.save(); c.translate(self.x, self.y)
        if self.body:                                                    # the valve body under the wheel
            bw, bh = self.body
            c.drawRRect(rrect(-bw / 2 + 30, -bh / 2 + 50, bw / 2 + 30, bh / 2 + 50, 40), paint((0, 0, 0), 0.5 * a, blur=40))
            g = skia.GradientShader.MakeLinear([skia.Point(-bw / 2, 0), skia.Point(bw / 2, 0)],
                                               [skia.Color(150, 118, 70, int(255 * a)), skia.Color(206, 170, 108, int(255 * a)),
                                                skia.Color(104, 80, 46, int(255 * a))], [0.0, 0.35, 1.0])
            bp = skia.Paint(AntiAlias=True); bp.setShader(g)
            c.drawRRect(rrect(-bw / 2, -bh / 2, bw / 2, bh / 2, 40), bp)
        c.drawCircle(r * 0.12, r * 0.22, r * 1.02, paint((0, 0, 0), 0.5 * a, blur=r * 0.15))
        c.drawCircle(0, 0, r * 0.34, paint((60, 62, 66), a))                       # stem nut behind
        c.rotate(ang)
        dk, lt = shade(self.rgb, 0.55), shade(self.rgb, 1.22)
        for i in range(5):
            th = math.radians(i * 72 - 90)
            c.drawLine(math.cos(th) * r * 0.2, math.sin(th) * r * 0.2, math.cos(th) * r * 0.9, math.sin(th) * r * 0.9,
                       paint(dk, a, stroke=r * 0.15))
            c.drawLine(math.cos(th) * r * 0.2 - r * 0.02, math.sin(th) * r * 0.2 - r * 0.02, math.cos(th) * r * 0.9 - r * 0.02,
                       math.sin(th) * r * 0.9 - r * 0.02, paint(self.rgb, a, stroke=r * 0.08))
        c.drawCircle(0, 0, r * 0.9, paint(dk, a, stroke=r * 0.2))
        c.drawCircle(0, 0, r * 0.9, paint(self.rgb, a, stroke=r * 0.13))
        c.drawArc(skia.Rect.MakeLTRB(-r * 0.9, -r * 0.9, r * 0.9, r * 0.9), 190, 80, False, paint(lt, 0.8 * a, stroke=r * 0.05))
        for i in range(10):                                                          # grip bumps
            th = math.radians(i * 36 + 18)
            c.drawCircle(math.cos(th) * r * 0.9, math.sin(th) * r * 0.9, r * 0.085, paint(dk, a))
        c.drawCircle(0, 0, r * 0.24, paint(shade(self.rgb, 0.7), a))
        c.drawCircle(0, 0, r * 0.13, paint((70, 72, 76), a))
        c.drawCircle(-r * 0.03, -r * 0.03, r * 0.06, paint((200, 204, 208), a))
        c.restore()


class LockTag(Item):
    """A lockout tag on a wire from (ax, ay): a red card with a black header band, swinging after jolt."""
    z = 36

    def __init__(self, ax, ay, x, y, w, h, header, lines, t_in=-3.0, jolt=None, rgb=RED, rot=4.0, period=3.7):
        super().__init__(t_in, None, None, False)
        self.period = period
        self.ax, self.ay, self.x, self.y, self.w, self.h = ax, ay, x, y, w, h
        self.header, self.lines, self.jolt, self.rgb, self.rot = header, lines, jolt, rgb, rot

    def bounds(self, res):
        R = max(self.w, self.h)
        return skia.Rect.MakeLTRB(min(self.ax, self.x) - R, min(self.ay, self.y) - R, max(self.ax, self.x) + R, max(self.ay, self.y) + R)

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        sw = 1.2 * math.sin(2 * math.pi * t / self.period)
        if self.jolt is not None:
            k = t - self.jolt
            if k > 0:
                sw += 7 * math.sin(k * 7.5) * math.exp(-k * 1.6)
        w, h = self.w, self.h
        ex, ey = self.x, self.y - h / 2 + 0.11 * h                   # the eyelet
        rot = self.rot + sw
        # pivot about the wire's attach point: rotate the whole tag+wire around (ax, ay)
        c.save(); c.translate(self.ax, self.ay); c.rotate(rot); c.translate(-self.ax, -self.ay)
        c.drawLine(self.ax, self.ay, ex, ey, paint((30, 30, 30), 0.9 * a, stroke=14))
        c.drawLine(self.ax, self.ay, ex, ey, paint((150, 150, 150), 0.6 * a, stroke=5))
        c.save(); c.translate(self.x, self.y)
        cut = 0.16 * w
        p = skia.Path()
        p.moveTo(-w / 2 + cut, -h / 2); p.lineTo(w / 2 - cut, -h / 2); p.lineTo(w / 2, -h / 2 + cut)
        p.lineTo(w / 2, h / 2); p.lineTo(-w / 2, h / 2); p.lineTo(-w / 2, -h / 2 + cut); p.close()
        c.save(); c.translate(26, 46); c.drawPath(p, paint((0, 0, 0), 0.5 * a, blur=30)); c.restore()
        c.drawPath(p, paint(self.rgb, a))
        c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True)
        c.drawRect(skia.Rect.MakeLTRB(-w / 2, -h / 2 + 0.2 * h, w / 2, -h / 2 + 0.42 * h), paint((18, 18, 20), a))
        c.restore()
        c.drawCircle(0, -h / 2 + 0.11 * h, 0.055 * w, paint((40, 40, 40), a))
        c.drawCircle(0, -h / 2 + 0.11 * h, 0.035 * w, paint((210, 210, 210), a))
        hs = 0.13 * h
        dtext(c, res, self.header, 0, -h / 2 + 0.31 * h + hs * 0.36, hs, "cond", paint((250, 246, 238), a), 0.12)
        y = -h / 2 + 0.48 * h
        for text, size in self.lines:
            y += size * 0.92
            dtext(c, res, text, 0, y, size, "cond", paint((255, 250, 244), a), 0.04)
            y += size * 0.12
        c.restore(); c.restore()


class Plate(Item):
    """An enamel sign screwed to the wall: rim, enamel face, four screws, chipped corners. lines = [(text, size,
    font, rgb)] stacked and centred. swap = (t, lines) flips it over to new words at t."""
    z = 40

    def __init__(self, x, y, w, h, lines, t_in=-3.0, t_out=None, bg=ENAMEL, ink=NAVY, rot=0.0, swap=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.lines, self.bg, self.ink, self.rot = x, y, w, h, lines, bg, ink, rot
        self.swaps = [] if swap is None else ([swap] if isinstance(swap[0], (int, float)) else list(swap))

    def cues(self):
        out = [("pop", self.t_in, 0.7, {})] if self.t_in > 0 else []
        for sw in self.swaps:
            if len(sw) < 3 or sw[2]:                                # (t, lines, False) = a silent swap (off screen)
                out.append(("click", sw[0], 0.8, {}))
        return out

    def bounds(self, res):
        R = max(self.w, self.h) * 0.75 + 200
        return skia.Rect.MakeLTRB(self.x - R, self.y - R, self.x + R, self.y + R)

    def draw(self, c, res, t):
        a = self.fade(t) * (ramp(t, self.t_in, 0.15) if self.t_in > 0 else 1.0)
        if a <= 0:
            return
        s = 1 + 0.12 * (1 - ease_out_cubic(ramp(t, self.t_in, 0.35))) if self.t_in > 0 else 1.0
        lines = self.lines
        sy = 1.0
        for sw in self.swaps:
            ts, new = sw[0], sw[1]
            k = ramp(t, ts - 0.12, 0.24)
            if k > 0.5:
                lines = new
            if 0 < k < 1:
                sy = max(abs(math.cos(math.pi * k)), 0.04)
        w, h = self.w, self.h
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot); c.scale(s, s * sy)
        R = rrect(-w / 2, -h / 2, w / 2, h / 2, 0.07 * min(w, h))
        c.drawRRect(rrect(-w / 2 + 24, -h / 2 + 44, w / 2 + 24, h / 2 + 44, 0.07 * min(w, h)), paint((0, 0, 0), 0.55 * a, blur=34))
        c.drawRRect(R, paint(shade(self.bg, 0.55), a))
        inset = 0.035 * min(w, h)
        g = skia.GradientShader.MakeLinear([skia.Point(0, -h / 2), skia.Point(0, h / 2)],
                                           [skia.Color(*shade(self.bg, 1.04), int(255 * a)), skia.Color(*shade(self.bg, 0.9), int(255 * a))])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g)
        c.drawRRect(rrect(-w / 2 + inset, -h / 2 + inset, w / 2 - inset, h / 2 - inset, 0.05 * min(w, h)), gp)
        m = 2.2 * inset
        c.drawRRect(rrect(-w / 2 + m, -h / 2 + m, w / 2 - m, h / 2 - m, 0.04 * min(w, h)), paint(self.ink, 0.85 * a, stroke=max(8, 0.012 * min(w, h))))
        for sx in (-1, 1):                                                          # screws
            for syy in (-1, 1):
                cx, cy = sx * (w / 2 - 1.2 * m), syy * (h / 2 - 1.2 * m)
                if h < 520:
                    cy = 0 if syy < 0 else None
                    if cy is None:
                        continue
                rr = max(16, 0.028 * min(w, h))
                c.drawCircle(cx, cy, rr, paint((92, 94, 98), a)); c.drawCircle(cx - rr * 0.2, cy - rr * 0.2, rr * 0.55, paint((190, 192, 196), a))
                c.drawLine(cx - rr * 0.7, cy + rr * 0.3, cx + rr * 0.7, cy - rr * 0.3, paint((60, 62, 66), a, stroke=rr * 0.25))
        rng = np.random.default_rng(int(abs(self.x) + abs(self.y)) % 9973)            # chips at two corners
        for (cx, cy) in ((-w / 2 + inset * 1.2, h / 2 - inset * 1.4), (w / 2 - inset * 1.6, -h / 2 + inset * 1.2)):
            for _ in range(3):
                c.drawCircle(cx + rng.uniform(-1, 1) * inset, cy + rng.uniform(-1, 1) * inset, rng.uniform(0.3, 0.8) * inset,
                             paint((40, 40, 44), 0.85 * a))
        tot = sum(sz * 1.12 for _, sz, _, _ in lines) - lines[-1][1] * 0.12
        y = -tot / 2
        for text, size, font, rgb in lines:
            size = min(size, fit(res, text, w - 4.2 * m, font, 0.04))
            ch = cap_h(res, font, size)
            y += size * 1.12
            dtext(c, res, text, 0, y - (size * 1.12 - ch) / 2 - size * 0.06, size, font, paint(rgb or self.ink, a), 0.04)
        c.restore()


class Spray(Item):
    """Stencil type sprayed on the wall: overspray halo, a little speckle, revealed by a quick left-to-right pass.
    y is the baseline. (Present at frame 0 when t_in <= 0.)"""
    z = 70

    def __init__(self, text, x, y, size, t_in=0.0, rgb=INK, align="center", track=0.02, sweep=0.28, alpha=1.0, t_out=None,
                 max_w=None, font="stencil", hit=None, z=None, whole=False):
        super().__init__(t_in, t_out, z, True)
        self.whole = whole                     # a FIGURE: appears whole at once (no partial number), settles in scale
        self.text, self.x, self.y, self.size, self.rgb, self.align = text, x, y, size, rgb, align
        self.track, self.sweep, self.alpha, self.max_w, self.font, self.hit = track, sweep, alpha, max_w, font, hit

    def cues(self):
        if self.t_in <= 0:
            return []
        return [("impact", self.t_in, self.hit, {})] if self.hit else [("slide", self.t_in, 0.25, {})]

    def _size(self, res):
        return fit(res, self.text, self.max_w, self.font, self.track, cap=self.size) if self.max_w else self.size

    def width(self, res):
        return text_width(res, self.text, self._size(res), self.font, self.track)

    def left(self, res):
        w = self.width(res)
        return self.x - w / 2 if self.align == "center" else self.x - w if self.align == "right" else self.x

    def bounds(self, res):
        x0 = self.left(res)
        s = self._size(res)
        return skia.Rect.MakeLTRB(x0 - 200, self.y - s * 1.2, x0 + self.width(res) + 200, self.y + s * 0.4)

    def draw(self, c, res, t):
        a = self.alpha * self.fade(t)
        if a <= 0:
            return
        u = ramp(t, self.t_in, self.sweep) if self.t_in > 0 else 1.0
        if self.whole and self.t_in > 0:
            u = 1.0 if t >= self.t_in else 0.0
            a *= ramp(t, self.t_in, 0.08)
        if u <= 0 or a <= 0:
            return
        size = self._size(res)
        w = text_width(res, self.text, size, self.font, self.track)
        x0 = self.left(res)
        clip = skia.Rect.MakeLTRB(x0 - size, self.y - size * 1.3, x0 - size * 0.2 + (w + size * 0.4) * ease_out_cubic(u), self.y + size * 0.5)
        c.save()
        if self.whole and self.t_in > 0:
            k = 1 + 0.07 * (1 - ease_out_cubic(ramp(t, self.t_in, 0.3)))
            cxm, cym = x0 + w / 2, self.y - size * 0.35
            c.translate(cxm, cym); c.scale(k, k); c.translate(-cxm, -cym)
        c.clipRect(clip, skia.ClipOp.kIntersect, True)
        c.saveLayer(clip, None)
        dtext(c, res, self.text, x0 + size * 0.02, self.y + size * 0.03, size, self.font, paint((0, 0, 0), 0.35 * a, blur=size * 0.03), self.track, "left")
        dtext(c, res, self.text, x0, self.y, size, self.font, paint(self.rgb, 0.22 * a, blur=size * 0.045), self.track, "left")
        dtext(c, res, self.text, x0, self.y, size, self.font, paint(self.rgb, 0.96 * a), self.track, "left")
        wp = skia.Paint(); wp.setBlendMode(skia.BlendMode.kDstOut); wp.setAlphaf(0.5)
        c.drawImageRect(res.wear(), skia.Rect.MakeXYWH(x0 - 20, self.y - size, w + 40, size * 1.15), SAMPLING, wp)
        c.restore(); c.restore()


class Gauge(Item):
    """A round gauge: chrome bezel, cream face, 48 ticks, a red needle that sweeps one full turn (t0..t1) and leaves
    a gold sector behind it. Words on the face only, no numbers."""
    z = 40

    def __init__(self, x, y, r, t0, t1, top="", bottom="", t_in=-3.0, bottom_t=None):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.r, self.t0, self.t1, self.top, self.bottom = x, y, r, t0, t1, top, bottom
        self.bottom_t = bottom_t if bottom_t is not None else t1

    def cues(self):
        return [("clock", self.t0, 0.5, {"dur": round(self.t1 - self.t0, 2)})]

    def bounds(self, res):
        R = self.r * 1.3
        return skia.Rect.MakeLTRB(self.x - R, self.y - R, self.x + R, self.y + R)

    def draw(self, c, res, t):
        a = self.fade(t) * (ramp(t, self.t_in, 0.2) if self.t_in > 0 else 1.0)
        if a <= 0:
            return
        r = self.r
        c.save(); c.translate(self.x, self.y)
        c.drawCircle(r * 0.08, r * 0.16, r * 1.04, paint((0, 0, 0), 0.55 * a, blur=r * 0.12))
        g = skia.GradientShader.MakeSweep(0, 0, [skia.Color(230, 232, 236, int(255 * a)), skia.Color(90, 94, 100, int(255 * a)),
                                                  skia.Color(210, 214, 220, int(255 * a)), skia.Color(70, 74, 80, int(255 * a)),
                                                  skia.Color(230, 232, 236, int(255 * a))])
        bp = skia.Paint(AntiAlias=True); bp.setShader(g)
        c.drawCircle(0, 0, r, bp)
        c.drawCircle(0, 0, r * 0.88, paint((238, 234, 222), a))
        c.drawCircle(0, 0, r * 0.88, paint((40, 40, 44), 0.8 * a, stroke=r * 0.012))
        k = ease_in_out(ramp(t, self.t0, self.t1 - self.t0))
        if k > 0:
            sp = paint(GOLD, 0.55 * a)
            pth = skia.Path(); pth.moveTo(0, 0)
            pth.arcTo(skia.Rect.MakeLTRB(-r * 0.78, -r * 0.78, r * 0.78, r * 0.78), -90, 360 * k if k < 1 else 359.9, False); pth.close()
            c.drawPath(pth, sp)
        for i in range(48):
            th = math.radians(i * 7.5 - 90)
            big = i % 4 == 0
            r0 = r * (0.70 if big else 0.76)
            c.drawLine(math.cos(th) * r0, math.sin(th) * r0, math.cos(th) * r * 0.84, math.sin(th) * r * 0.84,
                       paint(NAVY, a, stroke=r * (0.022 if big else 0.01)))
        c.drawPath(_tri(0, -r * 0.84, r * 0.07), paint(RED, a))
        if self.top:
            dtext(c, res, self.top, 0, -r * 0.36, r * 0.15, "cond", paint(NAVY, 0.9 * a), 0.1)
        if self.bottom:
            ba = ramp(t, self.bottom_t, 0.25)
            dtext(c, res, self.bottom, 0, r * 0.5, r * 0.15, "cond", paint(NAVY, 0.9 * a * ba), 0.08)
        th = -90 + 360 * k
        c.save(); c.rotate(th)
        c.drawLine(-r * 0.16, 0, r * 0.74, 0, paint((0, 0, 0), 0.35 * a, stroke=r * 0.05, blur=r * 0.02))
        c.drawLine(-r * 0.16, 0, r * 0.74, 0, paint(RED, a, stroke=r * 0.035))
        c.restore()
        c.drawCircle(0, 0, r * 0.07, paint((40, 40, 44), a)); c.drawCircle(-r * 0.015, -r * 0.015, r * 0.03, paint((200, 200, 204), a))
        c.drawArc(skia.Rect.MakeLTRB(-r * 0.86, -r * 0.86, r * 0.86, r * 0.86), 200, 70, False, paint((255, 255, 255), 0.35 * a, stroke=r * 0.05))
        c.restore()


def _tri(x, y, s):
    p = skia.Path(); p.moveTo(x - s, y - s * 0.2); p.lineTo(x + s, y - s * 0.2); p.lineTo(x, y + s * 1.4); p.close()
    return p


class Phone(Item):
    """A phone bolted to the wall: a generic trading screen (no brand) with an orange BUY button; tap at t_tap."""
    z = 40

    def __init__(self, x, y, w, h, t_in=-3.0, t_tap=None):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.w, self.h, self.t_tap = x, y, w, h, t_tap

    def cues(self):
        return [("click", self.t_tap, 0.9, {})] if self.t_tap is not None else []

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w, self.y - self.h, self.x + self.w, self.y + self.h)

    def button(self):
        w, h = self.w, self.h
        return skia.Rect.MakeLTRB(self.x - 0.36 * w, self.y + 0.2 * h, self.x + 0.36 * w, self.y + 0.2 * h + 0.17 * h)

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        w, h, x, y = self.w, self.h, self.x, self.y
        c.drawRRect(rrect(x - w / 2 + 40, y - h / 2 + 70, x + w / 2 + 40, y + h / 2 + 70, 0.14 * w), paint((0, 0, 0), 0.6 * a, blur=60))
        g = skia.GradientShader.MakeLinear([skia.Point(x - w / 2, y), skia.Point(x + w / 2, y)],
                                           [skia.Color(70, 72, 78, int(255 * a)), skia.Color(28, 29, 32, int(255 * a)),
                                            skia.Color(52, 54, 58, int(255 * a))], [0.0, 0.5, 1.0])
        bp = skia.Paint(AntiAlias=True); bp.setShader(g)
        c.drawRRect(rrect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.14 * w), bp)
        e = 0.05 * w
        scr = rrect(x - w / 2 + e, y - h / 2 + e, x + w / 2 - e, y + h / 2 - e, 0.1 * w)
        c.drawRRect(scr, paint((10, 16, 26), a))
        c.drawRRect(rrect(x - 0.13 * w, y - h / 2 + 2.2 * e, x + 0.13 * w, y - h / 2 + 3.4 * e, 0.06 * w), paint((0, 0, 0), a))
        # screen content: a generic order ticket
        dtext(c, res, "ORDER", x, y - 0.27 * h, 0.07 * h, "cond", paint((130, 146, 170), a), 0.14)
        dtext(c, res, "1 SHARE", x, y - 0.06 * h, 0.15 * h, "cond", paint((240, 242, 246), a), 0.04)
        c.drawLine(x - 0.32 * w, y + 0.06 * h, x + 0.32 * w, y + 0.06 * h, paint((50, 62, 84), a, stroke=8))
        B = self.button()
        pressed = 0.0
        sent = False
        if self.t_tap is not None:
            k = t - self.t_tap
            pressed = clamp(1 - abs(k - 0.08) / 0.1) if -0.02 < k < 0.2 else 0.0
            sent = k > 0.25
        col = shade(ORANGE, 1 - 0.3 * pressed)
        c.drawRRect(skia.RRect.MakeRectXY(B.makeInset(B.width() * 0.02 * pressed, B.height() * 0.04 * pressed), 0.06 * w, 0.06 * w), paint(col, a))
        label = "SENT" if sent else "BUY"
        dtext(c, res, label, x, B.centerY() + 0.045 * h, 0.12 * h, "cond", paint((24, 14, 6), a), 0.08)
        if self.t_tap is not None:                                                  # tap ripple
            k = ramp(t, self.t_tap, 0.6)
            if 0 < k < 1:
                c.drawCircle(B.centerX() + 0.1 * w, B.centerY(), 0.08 * w + 0.5 * w * k, paint((255, 255, 255), 0.6 * (1 - k) * a, stroke=14))
        # glass sheen
        c.save(); c.clipRRect(scr, skia.ClipOp.kIntersect, True)
        p = skia.Path(); p.moveTo(x - w / 2, y - h / 2); p.lineTo(x + 0.1 * w, y - h / 2); p.lineTo(x - w / 2, y + 0.15 * h); p.close()
        c.drawPath(p, paint((255, 255, 255), 0.05 * a))
        c.restore()


class Rack(Item):
    """A steel cabinet of lights blinking fast (a firm trading all day); dark until t_on."""
    z = 40

    def __init__(self, x, y, w, h, t_in=-3.0, t_on=None, rows=8, cols=12):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.w, self.h, self.t_on, self.rows, self.cols = x, y, w, h, t_on, rows, cols
        rng = np.random.default_rng(42)
        self.ph = rng.uniform(0, 100, (rows, cols)); self.rate = rng.uniform(5, 14, (rows, cols))
        self.colr = rng.random((rows, cols))

    def cues(self):
        return [("ticks", self.t_on, 0.35, {})] if self.t_on is not None else []

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w, self.y - self.h, self.x + self.w, self.y + self.h)

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        w, h, x, y = self.w, self.h, self.x, self.y
        c.drawRect(skia.Rect.MakeLTRB(x - w / 2 + 30, y - h / 2 + 50, x + w / 2 + 30, y + h / 2 + 50), paint((0, 0, 0), 0.55 * a, blur=40))
        g = skia.GradientShader.MakeLinear([skia.Point(x - w / 2, y), skia.Point(x + w / 2, y)],
                                           [skia.Color(96, 100, 106, int(255 * a)), skia.Color(52, 55, 60, int(255 * a)),
                                            skia.Color(78, 82, 88, int(255 * a))], [0.0, 0.5, 1.0])
        bp = skia.Paint(AntiAlias=True); bp.setShader(g)
        c.drawRRect(rrect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 30), bp)
        m = 0.07 * w
        inner = skia.Rect.MakeLTRB(x - w / 2 + m, y - h / 2 + m, x + w / 2 - m, y + h / 2 - m)
        c.drawRect(inner, paint((14, 15, 17), a))
        on = ramp(t, self.t_on, 0.3) if self.t_on is not None else 0.0
        cw, chh = inner.width() / self.cols, inner.height() / self.rows
        rr = 0.26 * min(cw, chh)
        for i in range(self.rows):
            for j in range(self.cols):
                cx, cy = inner.left() + (j + 0.5) * cw, inner.top() + (i + 0.5) * chh
                lit = on > 0 and (math.sin(t * self.rate[i, j] + self.ph[i, j]) > 0.15)
                col = GREEN if self.colr[i, j] < 0.62 else (ORANGE if self.colr[i, j] < 0.85 else BLUE)
                if lit:
                    c.drawCircle(cx, cy, rr * 2.2, paint(col, 0.18 * on * a, blur=rr))
                    c.drawCircle(cx, cy, rr, paint(col, on * a))
                else:
                    c.drawCircle(cx, cy, rr, paint((40, 44, 46), a))
        for sx in (-1, 1):
            for sy in (-1, 1):
                c.drawCircle(x + sx * (w / 2 - m / 2), y + sy * (h / 2 - m / 2), m * 0.22, paint((40, 42, 46), a))


class SteelFrame(Item):
    """A photo bolted to the wall in a steel frame (four hex bolts); pops in at t_in (if > 0)."""
    z = 40

    def __init__(self, key, x, y, w, t_in=-3.0, t_out=None, rot=0.0, border=0.045):
        super().__init__(t_in, t_out, None, True)
        self.key, self.x, self.y, self.w, self.rot, self.border = key, x, y, w, rot, border

    def cues(self):
        return [("pop", self.t_in, 0.8, {})] if self.t_in > 0 else []

    def size(self, meta):
        m = meta[self.key]
        return self.w, self.w * m["h"] / m["w"]

    def bounds(self, res):
        w, h = self.size(res.meta)
        R = max(w, h) * 0.8 + 300
        return skia.Rect.MakeLTRB(self.x - R, self.y - R, self.x + R, self.y + R)

    def draw(self, c, res, t):
        a = self.fade(t) * (ramp(t, self.t_in, 0.12) if self.t_in > 0 else 1.0)
        if a <= 0:
            return
        s = 1 + 0.1 * (1 - ease_out_cubic(ramp(t, self.t_in, 0.4))) if self.t_in > 0 else 1.0
        w, h = self.size(res.meta)
        b = self.border * min(w, h) + 20
        W, H = w + 2 * b, h + 2 * b
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot); c.scale(s, s)
        c.drawRect(skia.Rect.MakeXYWH(-W / 2 + 30, -H / 2 + 60, W, H), paint((0, 0, 0), 0.6 * a, blur=50))
        g = skia.GradientShader.MakeLinear([skia.Point(-W / 2, -H / 2), skia.Point(W / 2, H / 2)],
                                           [skia.Color(150, 156, 162, int(255 * a)), skia.Color(70, 74, 80, int(255 * a)),
                                            skia.Color(120, 126, 132, int(255 * a)), skia.Color(48, 50, 54, int(255 * a))], [0.0, 0.35, 0.6, 1.0])
        bp = skia.Paint(AntiAlias=True); bp.setShader(g)
        c.drawRRect(rrect(-W / 2, -H / 2, W / 2, H / 2, b * 0.25), bp)
        c.drawRect(skia.Rect.MakeXYWH(-w / 2 - 8, -h / 2 - 8, w + 16, h + 16), paint((20, 20, 22), a))
        ip = skia.Paint(AntiAlias=True); ip.setAlphaf(a)
        c.drawImageRect(res.image(self.key), skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), SAMPLING, ip)
        c.drawRect(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), paint((0, 0, 0), 0.5 * a, stroke=10))
        for sx in (-1, 1):
            for sy in (-1, 1):
                cx, cy = sx * (W / 2 - b / 2), sy * (H / 2 - b / 2)
                rr = b * 0.26
                hp = skia.Path()
                for i in range(6):
                    th = math.radians(60 * i + 15)
                    (hp.moveTo if i == 0 else hp.lineTo)(cx + rr * math.cos(th), cy + rr * math.sin(th))
                hp.close()
                c.drawPath(hp, paint((58, 60, 64), a)); c.drawCircle(cx - rr * 0.15, cy - rr * 0.15, rr * 0.45, paint((170, 174, 180), a))
        c.restore()


class GlassBox(Item):
    """A glass chamber with steel flanges top and bottom (a match chamber, a holding tank, a drop duct)."""
    z = 25

    def __init__(self, x, y, w, h, t_in=-3.0, flange=60, tint=(180, 205, 215), lit=None, lit_rgb=GOLD):
        super().__init__(t_in, None, None, False)
        self.x, self.y, self.w, self.h, self.fl, self.tint, self.lit, self.lit_rgb = x, y, w, h, flange, tint, lit, lit_rgb

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w, self.y - self.h, self.x + self.w, self.y + self.h)

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        x0, y0, x1, y1 = self.x - self.w / 2, self.y - self.h / 2, self.x + self.w / 2, self.y + self.h / 2
        R = skia.Rect.MakeLTRB(x0, y0, x1, y1)
        c.drawRect(R.makeOffset(30, 60), paint((0, 0, 0), 0.25 * a, blur=60))
        c.drawRect(R, paint(self.tint, 0.08 * a))
        if self.lit:
            k = ramp(t, self.lit, 0.4)
            if k > 0:
                c.drawRect(R, paint(self.lit_rgb, 0.10 * k * a))
        c.drawRect(R, paint((214, 232, 238), 0.55 * a, stroke=14))
        for i in range(3):                                                              # reflections
            xx = x0 + (0.15 + 0.12 * i) * self.w
            c.drawLine(xx, y0 + 30, xx + 0.18 * self.h, y1 - 30, paint((255, 255, 255), (0.10 - 0.025 * i) * a, stroke=20 - 5 * i))
        for yy in (y0, y1):
            g = skia.GradientShader.MakeLinear([skia.Point(0, yy - self.fl / 2), skia.Point(0, yy + self.fl / 2)],
                                               [skia.Color(200, 206, 212, int(255 * a)), skia.Color(96, 100, 106, int(255 * a)),
                                                skia.Color(52, 54, 58, int(255 * a))], [0.0, 0.45, 1.0])
            bp = skia.Paint(AntiAlias=True); bp.setShader(g)
            c.drawRect(skia.Rect.MakeLTRB(x0 - 40, yy - self.fl / 2, x1 + 40, yy + self.fl / 2), bp)
            for xx in np.linspace(x0, x1, max(3, int(self.w / 380))):
                c.drawCircle(xx, yy, self.fl * 0.18, paint((40, 42, 46), a))


class Diverter(Item):
    """A round bronze diverter at a junction; an arrow inside turns from `a0` to `a1` degrees at t_flip."""
    z = 36

    def __init__(self, x, y, r, a0, a1, t_flip, rgb=ORANGE):
        super().__init__(-3.0, None, None, True)
        self.x, self.y, self.r, self.a0, self.a1, self.t_flip, self.rgb = x, y, r, a0, a1, t_flip, rgb

    def cues(self):
        return [("click", self.t_flip, 0.8, {})]

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 2 * self.r, self.y - 2 * self.r, self.x + 2 * self.r, self.y + 2 * self.r)

    def draw(self, c, res, t):
        r = self.r
        c.save(); c.translate(self.x, self.y)
        c.drawCircle(r * 0.15, r * 0.3, r * 1.02, paint((0, 0, 0), 0.5, blur=r * 0.2))
        g = skia.GradientShader.MakeLinear([skia.Point(-r, -r), skia.Point(r, r)],
                                           [skia.Color(214, 176, 112), skia.Color(150, 114, 62), skia.Color(96, 72, 40)], [0.0, 0.5, 1.0])
        bp = skia.Paint(AntiAlias=True); bp.setShader(g)
        c.drawCircle(0, 0, r, bp)
        c.drawCircle(0, 0, r * 0.78, paint((24, 22, 20), 1.0))
        k = ease_out_back(ramp(t, self.t_flip, 0.3), 1.6)
        ang = self.a0 + (self.a1 - self.a0) * k
        c.rotate(ang)
        p = skia.Path(); p.moveTo(-r * 0.5, -r * 0.13); p.lineTo(r * 0.18, -r * 0.13); p.lineTo(r * 0.18, -r * 0.34)
        p.lineTo(r * 0.62, 0); p.lineTo(r * 0.18, r * 0.34); p.lineTo(r * 0.18, r * 0.13); p.lineTo(-r * 0.5, r * 0.13); p.close()
        c.drawPath(p, paint(self.rgb, 1.0))
        c.restore()


class Hazard(Item):
    """A strip of yellow-and-black hazard tape, worn, wiping on left to right."""
    z = 20

    def __init__(self, x0, y0, x1, y1, t_in=-3.0, t_out=None):
        super().__init__(t_in, t_out, None, False)
        self.r = skia.Rect.MakeLTRB(x0, y0, x1, y1)

    def bounds(self, res):
        return self.r.makeOutset(100, 100)

    def draw(self, c, res, t):
        a = self.fade(t)
        u = ease_out_cubic(ramp(t, self.t_in, 0.35)) if self.t_in > 0 else 1.0
        if a <= 0 or u <= 0:
            return
        R = self.r
        clip = skia.Rect.MakeLTRB(R.left(), R.top(), R.left() + R.width() * u, R.bottom())
        c.save(); c.clipRect(clip, skia.ClipOp.kIntersect, True)
        c.drawRect(R.makeOffset(16, 30), paint((0, 0, 0), 0.4 * a, blur=20))
        c.drawRect(R, paint((236, 190, 40), a))
        hgt = R.height()
        x = R.left() - hgt
        while x < R.right():
            p = skia.Path(); p.moveTo(x, R.bottom()); p.lineTo(x + hgt * 0.55, R.bottom()); p.lineTo(x + hgt * 1.55, R.top()); p.lineTo(x + hgt, R.top()); p.close()
            c.drawPath(p, paint((22, 22, 22), a))
            x += hgt * 1.1
        wp = skia.Paint(); wp.setBlendMode(skia.BlendMode.kDstOut); wp.setAlphaf(0.35)
        c.drawImageRect(res.wear(), R, SAMPLING, wp)
        c.restore()


class Hairline(Item):
    """A single gold hairline drawn down across a photo, with a glow (one share's slice, not to scale)."""
    z = 48

    def __init__(self, x, y0, y1, t_in, rgb=GOLD, width=10):
        super().__init__(t_in, None, None, True)
        self.x, self.y0, self.y1, self.rgb, self.wd = x, y0, y1, rgb, width

    def cues(self):
        return [("shimmer", self.t_in, 0.5, {})]

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 300, self.y0 - 100, self.x + 300, self.y1 + 100)

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, 0.45))
        if u <= 0:
            return
        a = self.fade(t)
        yb = self.y0 + (self.y1 - self.y0) * u
        pulse = 0.7 + 0.3 * math.sin(t * 6)
        c.drawLine(self.x, self.y0, self.x, yb, paint(self.rgb, 0.35 * a * pulse, stroke=self.wd * 9, blur=self.wd * 5))
        c.drawLine(self.x, self.y0, self.x, yb, paint(self.rgb, a, stroke=self.wd))
        c.drawCircle(self.x, yb, self.wd * 2.2, paint((255, 245, 210), a))


class Seam(Item):
    """A thin rule (cast in the wall look: light, slightly worn)."""
    z = 18

    def __init__(self, x0, y0, x1, y1, t_in, rgb, width=10, t_out=None):
        super().__init__(t_in, t_out, None, False)
        self.p, self.rgb, self.wd = (x0, y0, x1, y1), rgb, width

    def bounds(self, res):
        x0, y0, x1, y1 = self.p
        return skia.Rect.MakeLTRB(min(x0, x1) - 100, min(y0, y1) - 100, max(x0, x1) + 100, max(y0, y1) + 100)

    def draw(self, c, res, t):
        a = self.fade(t) * (ramp(t, self.t_in, 0.25) if self.t_in > 0 else 1.0)
        if a > 0:
            x0, y0, x1, y1 = self.p
            u = ease_out_cubic(ramp(t, self.t_in, 0.4)) if self.t_in > 0 else 1.0
            c.drawLine(x0, y0, x0 + (x1 - x0) * u, y0 + (y1 - y0) * u, paint(self.rgb, a, stroke=self.wd))


# ------------------------------------------------------------------ the film
def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    BOARD.make()                                                   # assets/prep/concrete.png (once)
    look = dict(LOOKS["charcoal"], board="concrete.png", bg=BG, grade=(1.0, 1.0, 1.01), dim=DIM, glow=0.22, vignette=0.6,
                grain=0.022, curve=0.22)
    film = Film(dur, fps=30, look=look)
    S = kit.use_look("charcoal")
    kit._cur.update(ink=INK, mute=MUTE, accent=GOLD, good=GREEN, bad=RED, on_accent=NAVY, dim=DIM)
    film.fade_in, film.fade_out = 0.0, 0.0                         # the last frame IS the first frame: no dip to black
    film.room_tone = [[0, dur]]
    add, cue = film.add, film.cue
    cam = Cam(film, "short")
    res = doc.res()
    add(CaptionBand(film))
    SAFE_W, SAFE_H = cam.F["safe_w"], cam.F["safe_h"]

    def tw(text, size, font="cond", track=0.04):
        return text_width(res, text, size, font, track)

    def blk(t, x, y0, y1, k=1.0, rot=0.0, strength=0.32, light=None, w=CW + 300, zmax=0.95, radius=None, ax=None):
        """Frame the block y0..y1 (width w, centred on x) in the safe box (zoom capped at zmax, times k)."""
        z = min(zmax, cam.fit(w, y1 - y0, 0.95)) * k
        cy = (y0 + y1) / 2
        cam(t, x, cy, z, rot, radius=radius or 0.45 * FH / z, strength=strength, light=light or (x, cy),
            at=SAFE_H / 2, ax=SAFE_W / 2 if ax is None else ax)
        return z

    # ============================================================ the wall's own plumbing (dim, always there)
    add(Pipe([(-6200, -3700), (6200, -3700)], r=70, couplings=(0.2, 0.47, 0.8), brackets=7, alpha=0.8))
    add(Pipe([(-6200, 5170), (6200, 5170)], r=70, couplings=(0.3, 0.62), brackets=7, alpha=0.8))
    add(Pipe([(-6200, 9300), (-250, 9300)], r=60, couplings=(0.4,), brackets=3, alpha=0.75))
    for xr, rr in ((-260, 66), (260, 54)):
        add(Pipe([(xr, -4600), (xr, 17600)], r=rr, couplings=(0.12, 0.33, 0.55, 0.78), brackets=14, alpha=0.75))
    add(Pipe([(5900, -4600), (5900, 12000)], r=64, couplings=(0.25, 0.6), brackets=9, alpha=0.7))
    add(Pipe([(-880, -1150), (1120, -1150)], r=62, couplings=(0.5,), brackets=2, alpha=0.85))      # the line the whip follows
    add(Pipe([(-5900, -4600), (-5900, 17600)], r=64, couplings=(0.25, 0.6), brackets=12, alpha=0.7))

    # ============================================================ A  HOOK (frame 0): lines 1-3
    AX0, AX1 = XL - CW / 2, XL + CW / 2
    KY = -2760
    add(Txt("YOU TAP BUY.", XL, KY, 300, -3.0, rgb=MUTE, track=0.16))
    QS = min(840, fit(res, "YOUR MONEY?", CW, "stencil", 0.02))
    qch = cap_h(res, "stencil", QS)
    q1 = KY + 170 + qch
    q2 = q1 + qch + 0.2 * QS
    add(Spray("WHO GETS", XL, q1, QS, -3.0, rgb=INK))
    add(Spray("YOUR MONEY?", XL, q2, QS, -3.0, rgb=GREEN))
    JX = XL + 720                                                  # the junction under THE COMPANY
    CPW, CPH = 2050, 560
    cpy = q2 + 360 + CPH / 2
    add(Plate(JX - 60, cpy, CPW, CPH, [("THE COMPANY", 330, "stencil", None)]))
    VY = cpy + CPH / 2 + 520                                       # the shut valve on the branch
    TR = 175                                                       # main tube radius
    MY = VY + 760                                                  # the main tube
    WR = 290
    add(Pipe([(JX, cpy + CPH / 2 - 20), (JX, MY - TR - 10)], r=92, couplings=(0.18,), caps=True))
    t_co = W(1, "company")
    add(Wheel(JX, VY, WR, RED, body=(300, 420), jolt=t_co - 0.05))
    tag_ax, tag_ay = JX + 0.93 * WR, VY - 0.25 * WR
    add(LockTag(tag_ax, tag_ay, tag_ax + 470, VY + 130, 780, 680, "SHUT", [("ALMOST", 245), ("NEVER", 245)],
                jolt=t_co - 0.05, rot=-3.0, period=doc.duration / 10))
    assert VY + 130 + 340 < VY + 760 - TR - 40                     # the tag clears the main tube
    # the main line: YOU -> tube -> the outlet over ANOTHER INVESTOR
    YPX = XL - 1380
    add(Plate(YPX, MY, 640, 470, [("YOU", 300, "stencil", None)]))
    ox = XL + 1380
    ipw, iph = 2050, 600
    ipx, ipy = XL + 640, MY + 560 + iph / 2
    main_pts = [(YPX + 320, MY), (ox, MY), (ox, ipy - iph / 2 + 40)]
    t_inv = W(2, "another")
    main = add(Tube(main_pts, r=TR, pulses=[(t_inv - 0.1, 0.8, GREEN)]))
    t_reset = E(14) + 0.15                                          # A goes back to its frame-0 state (camera far away)
    add(Plate(ipx, ipy, ipw, iph, [("?", 420, "stencil", None)],
              swap=[(t_inv + 0.45, [("ANOTHER INVESTOR", 300, "stencil", None)]), (t_reset, [("?", 420, "stencil", None)], False)]))
    t_sell = W(2, "selling")
    add(Tag("SELLING", ipx, ipy + iph / 2 + 70, 250, t_sell - 0.1, rgb=BLUE, text_rgb=(250, 250, 255), t_out=t_reset - 0.6))
    # the cash capsule: waits left of the junction at frame 0, shoots on to the investor on 'another'
    d_wait = (XL - 430) - (YPX + 320)
    cash_a = add(Capsule(main.path, [(0.0, d_wait), (t_inv - 0.05, d_wait), (t_inv + 0.55, main.len + 330),
                                     (t_reset, main.len + 330), (t_reset + 0.01, d_wait)], GREEN, "$",
                         r=135, length=470, label_size=230, font="stencil", whoosh=False))
    cue("slide", t_inv - 0.05, 0.5)
    cue("impact", t_inv + 0.5, 0.35)
    # line 3: the company was paid when it first sold the shares (a green trace up the branch, the note)
    t_first = W(3, "first")
    branch = rpath([(JX, MY - TR - 10), (JX, cpy + CPH / 2 - 20)], 0)
    add(Pulse(branch, t_first - 0.25, 0.9, GREEN, 120, tail=0.6))
    nx = AX0 + 40
    add(Txt("PAID WHEN IT", nx, VY - 260, 270, t_first - 0.15, rgb=GREEN, align="left", track=0.05, t_out=t_reset - 0.6))
    add(Txt("FIRST SOLD", nx, VY + 60, 270, t_first + 0.05, rgb=GREEN, align="left", track=0.05, t_out=t_reset - 0.6))
    add(Txt("THE SHARES", nx, VY + 380, 270, W(3, "sold") + 0.05, rgb=GREEN, align="left", track=0.05, t_out=t_reset - 0.6))
    assert nx + tw("PAID WHEN IT", 270, track=0.05) < JX - 60 - CPW / 2 - 40     # clear of THE COMPANY plate
    assert nx + tw("PAID WHEN IT", 270, track=0.05) < JX - WR - 60, (nx + tw("PAID WHEN IT", 270, track=0.05), JX - WR)
    add(Flash(JX - 60, cpy, 1200, t_first + 0.4, a=0.22, rgb=GREEN, dur=0.9))
    AT = KY - 300 * 0.75 - 60
    AB = ipy + iph / 2 + 70 + 250 * 1.25 + 60
    AB0 = ipy + iph / 2 + 90                                       # bottom of the frame-0 picture
    add(Glow(XL, (AT + AB) / 2, 3400, a=0.10))
    # frame 0 and the end: the same key
    z0 = min(0.9, cam.fit(3620, AB0 - AT + 80, 0.95))
    hook_cy = (AT + AB0) / 2
    hook_key = dict(x=XL, y=hook_cy, zoom=z0, rot=-0.3, radius=0.85 * FH / z0, strength=0.12, light=(XL, hook_cy),
                    at=SAFE_H / 2, ax=SAFE_W / 2)
    cam(0.0, **hook_key)
    cam(W(1, "money") + 0.1, **{**hook_key, "zoom": z0 * 1.012, "rot": -0.2})
    cam(t_co + 0.25, **{**hook_key, "y": hook_cy + 80, "zoom": z0 * 1.03, "rot": -0.1, "light": (JX, VY)})
    cam(t_inv + 0.35, **{**hook_key, "y": hook_cy + 260, "zoom": z0 * 1.0, "rot": 0.05, "light": (ipx, ipy - 300)})
    cam(E(2) + 0.1, **{**hook_key, "y": hook_cy + 300, "zoom": z0 * 1.005, "rot": 0.1, "light": (XL, MY)})
    # line 3: push in on the company branch and the note
    n_y0, n_y1 = cpy - CPH / 2 - 120, VY + 760
    blk(L(3) + 0.35, XL, n_y0, n_y1, k=1.0, rot=0.2, light=(XL - 200, VY), zmax=1.05, strength=0.35)
    blk(t_first + 0.4, XL, n_y0, n_y1, k=1.025, rot=0.3, light=(XL - 500, VY + 150), zmax=1.05, strength=0.38)
    blk(E(3) + 0.05, XL, n_y0, n_y1, k=1.04, rot=0.35, light=(XL - 400, VY + 200), zmax=1.05, strength=0.38)

    # ============================================================ B  THE ROUTE (right, row 0): lines 4-7
    PX, PW_, PH_ = XR - 880, 1100, 2000
    PY = -1900
    t4 = L(4)
    phone_tap = W(5, "sends") - 0.12
    ph = add(Phone(PX, PY, PW_, PH_, t_tap=phone_tap))
    RC = XR + 830
    add(Txt("YOUR APP =", RC, PY - 260, 300, t4 - 0.1, rgb=INK, track=0.08))
    bs = min(760, fit(res, "BROKER", 1650, "stencil", 0.02))
    add(Spray("BROKER", RC, PY - 260 + 120 + cap_h(res, "stencil", bs), bs, W(4, "broker") - 0.12, rgb=ORANGE, hit=0.35))
    assert RC + tw("BROKER", bs, "stencil", 0.02) / 2 < XR + CW / 2 + 60
    # the exchange (left) and the market maker (right); a diverter above the exchange sends a branch right
    EX, MX = XR - 900, XR + 1010
    EYc = 1450
    ew = 1450
    m01 = doc.meta["P01"]
    eh = ew * m01["h"] / m01["w"]
    t_ex = W(5, "exchange") - 0.1
    add(SteelFrame("P01", EX, EYc, ew, t_in=t_ex))
    mw, mh = 1180, eh
    t_mm = W(6, "market") - 0.1
    add(Rack(MX, EYc, mw, mh, t_on=t_mm))
    eb = 0.045 * min(ew, eh) + 20                                 # frame border
    DY = 280
    t_or = W(6, "or") - 0.05
    add(Diverter(PX, DY, 210, 90, 0, t_or))
    GX = (EX + ew / 2 + eb + MX - mw / 2) / 2                        # merge column between the two
    ctr = 128                                                      # tube radius in B
    lab_y = EYc + eh / 2 + eb + 120
    es = min(330, fit(res, "AN EXCHANGE", min(ew + 120, 2 * (GX - ctr - 60 - EX)), "stencil", 0.02))
    add(Spray("AN EXCHANGE", EX, lab_y + cap_h(res, "stencil", es), es, t_ex + 0.15, rgb=INK))
    m_l = GX + ctr + 70                                            # the market maker's labels start right of the merge tube
    m_r = XR + CW / 2 + 40
    mlx = (m_l + m_r) / 2
    ms = min(330, fit(res, "MARKET MAKER", m_r - m_l, "stencil", 0.02))
    mly = lab_y + cap_h(res, "stencil", ms)
    add(Spray("MARKET MAKER", mlx, mly, ms, t_mm + 0.1, rgb=INK))
    t_firm = W(6, "firm") - 0.1
    add(Txt("A FIRM TRADING", mlx, mly + 300, 235, t_firm, rgb=MUTE, track=0.06, max_w=m_r - m_l))
    add(Txt("ALL DAY", mlx, mly + 560, 235, t_firm + 0.25, rgb=MUTE, track=0.06, max_w=m_r - m_l))
    assert m_l - (GX + ctr) > 40 and es <= 330
    add(Spray("OR", GX, DY + 560, 300, t_or, rgb=ORANGE))
    # the match chamber and the seller
    CHX, CHY, CHW, CHH = XR - 280, 3420, 1420, 620
    SPX = XR + 1240
    t7 = L(7)
    t_seller = W(7, "seller") - 0.05
    t_match = W(7, "matched") - 0.05
    add(GlassBox(CHX, CHY, CHW, CHH, lit=t_match, lit_rgb=GREEN))
    add(Plate(SPX, CHY, 860, 470, [("A SELLER", 230, "stencil", None)], t_in=t_seller - 0.25))
    add(Tube([(SPX - 430, CHY), (CHX + CHW / 2, CHY)], r=ctr, collars=True))
    # tubes: phone -> diverter -> exchange (straight down); diverter -> market maker; exchange/rack -> merge -> chamber
    ph_bot = PY + PH_ / 2
    t_down = add(Tube([(PX, ph_bot - 10), (PX, EYc - eh / 2 - eb + 10)], r=ctr))
    add(Tube([(PX + 200, DY), (MX, DY), (MX, EYc - mh / 2 + 10)], r=ctr, pulses=[(t_or + 0.05, 0.7, ORANGE)]))
    add(Tube([(EX + ew / 2 + eb - 10, EYc), (GX, EYc), (GX, CHY - CHH / 2 - 20)], r=ctr))
    add(Tube([(MX - mw / 2 + 10, EYc), (GX + ctr * 0.2, EYc)], r=ctr, collars=False))
    # the orange order capsule: phone -> behind the exchange photo; on line 7 on through the merge into the chamber
    rest_o = CHX - 250
    opath = rpath([(PX, ph_bot - 60), (PX, EYc), (GX, EYc), (GX, CHY), (rest_o, CHY)], [0, 260, 300])
    opm = skia.PathMeasure(opath, False)
    o_len = opm.getLength()
    d_photo = (EYc - (ph_bot - 60))
    t_drop = phone_tap + 0.12
    cap_o = add(Capsule(opath, [(t_drop, 0.0), (t_ex + 0.05, d_photo), (t7 - 0.1, d_photo), (t_match - 0.12, o_len)], ORANGE, "BUY",
                        r=112, length=430, t_in=t_drop, fix_from=o_len - 1, label_size=170, z=30))
    # the ghost route: OR to the market maker
    gpath = rpath([(PX, DY), (MX, DY), (MX, EYc)], 300)
    gpm = skia.PathMeasure(gpath, False)
    add(Capsule(gpath, [(t_or + 0.05, 0.0), (t_mm + 0.3, gpm.getLength())], ORANGE, "BUY", r=112, length=430,
                t_in=t_or + 0.05, t_out=L(7) + 0.2, ghost=True, label_size=170, z=29))
    # the seller's capsule slides in from behind the plate and locks on
    spath = rpath([(SPX + 100, CHY), (rest_o + 430, CHY)], 0)
    spm = skia.PathMeasure(spath, False)
    cap_s = add(Capsule(spath, [(t_seller, 0.0), (t_match - 0.05, spm.getLength())], BLUE, "SELL", r=112, length=430,
                        t_in=t_seller, label_size=170, z=29))
    add(Flash(rest_o + 215, CHY, 900, t_match - 0.02, a=0.45, rgb=GREEN, dur=0.6))
    mts = 560
    mt_y = CHY + CHH / 2 + 170 + cap_h(res, "stencil", mts)
    add(Spray("MATCHED", CHX, mt_y, mts, t_match + 0.02, rgb=GREEN, hit=0.45, sweep=0.18))
    ai_y = mt_y + 330
    add(Txt("ALMOST INSTANTLY", CHX, ai_y, 260, W(7, "instantly") - 0.1, rgb=INK, track=0.1))
    BB = ai_y + 80
    add(Glow(XR, -1200, 3000, a=0.09)); add(Glow(XR, 2400, 3000, a=0.08))
    # camera: whip right to the phone and BROKER; tilt down with the capsule to the exchange; take in the market maker;
    # tilt down to the chamber as the order arrives and the seller locks on
    top_b0, top_b1 = PY - PH_ / 2 - 200, ph_bot + 250
    blk(t4 + 0.4, XR, top_b0, top_b1, k=1.0, rot=0.3, light=(XR, PY), zmax=0.95)
    blk(phone_tap + 0.05, XR, top_b0, top_b1, k=1.015, rot=0.2, light=(PX, ph_bot - 300), zmax=0.95)
    mid0, mid1 = DY - 450, lab_y + 900
    blk(t_ex + 0.35, XR, mid0, mid1, k=1.0, rot=-0.1, light=(EX, EYc), zmax=0.95)
    blk(t_mm + 0.25, XR, mid0, mid1, k=1.01, rot=-0.2, light=(MX, EYc), zmax=0.95)
    blk(E(6) + 0.05, XR, mid0, mid1, k=1.02, rot=-0.25, light=(XR, EYc), zmax=0.95)
    low0, low1 = lab_y - 200, BB + 120
    blk(t7 + 0.55, XR, low0, low1, k=1.0, rot=0.1, light=(GX, CHY - 500), zmax=0.95)
    blk(t_match + 0.25, XR, low0, low1, k=1.03, rot=0.2, light=(CHX, CHY + 200), zmax=0.95)
    blk(E(7) + 0.05, XR, low0, low1, k=1.04, rot=0.22, light=(CHX, CHY + 300), zmax=0.95)

    # ============================================================ C  NOT FINAL YET (right, row 1): lines 8-10
    t8 = L(8)
    TKX, TKY, TKW, TKH = CHX, 5950, 2300, 900
    add(GlassBox(CHX, (CHY + CHH / 2 + TKY - TKH / 2) / 2, 1000, (TKY - TKH / 2) - (CHY + CHH / 2) - 60, flange=40))   # drop duct
    add(GlassBox(TKX, TKY, TKW, TKH, lit=W(9, "plus") - 0.1, lit_rgb=GOLD))
    t_pair = t8 - 0.05
    # the locked pair drops into the tank (both capsules, horizontal)
    drop_o = rpath([(rest_o, CHY), (rest_o, TKY + 40)], 0)
    drop_s = rpath([(rest_o + 430, CHY), (rest_o + 430, TKY + 40)], 0)
    Ld = TKY + 40 - CHY
    cap_o.t_out = t_pair
    cap_s.t_out = t_pair
    cap_o.fade = (lambda tt, _c=cap_o: 1.0 if tt < _c.t_out else 0.0)
    cap_s.fade = (lambda tt, _c=cap_s: 1.0 if tt < _c.t_out else 0.0)
    add(Capsule(drop_o, [(t_pair, 0.0), (t8 + 0.6, Ld)], ORANGE, "BUY", r=112, length=430, t_in=t_pair - 0.01, angle=180.0,
                label_size=170, z=31, whoosh=False))
    add(Capsule(drop_s, [(t_pair, 0.0), (t8 + 0.6, Ld)], BLUE, "SELL", r=112, length=430, t_in=t_pair - 0.01, angle=180.0,
                label_size=170, z=31, whoosh=False))
    cue("drop", t8 + 0.55, 0.7)
    hz_y = TKY + TKH / 2 + 170
    add(Hazard(XR - CW / 2, hz_y, XR + CW / 2, hz_y + 150, t_in=W(8, "final") - 0.25))
    nfs = min(640, fit(res, "NOT FINAL YET", CW, "stencil", 0.02))
    nf_y = hz_y + 150 + 170 + cap_h(res, "stencil", nfs)
    add(Spray("NOT FINAL YET", XR, nf_y, nfs, W(8, "final") - 0.1, rgb=RED, hit=0.4))
    # the gauge sweeps one turn while "one business day later" is said; T+1 lands on "T plus one"
    t9 = L(9)
    GR = 640
    GXc, GYc = XR - CW / 2 + GR + 40, nf_y + 330 + GR
    t_one = W(9, "one")
    t_later = W(9, "later")
    t_T = W(9, "plus") - 0.22                                      # "T" is a single letter: time it off "plus"
    add(Gauge(GXc, GYc, GR, t_one - 0.15, t_later + 0.25, top="TRADE", bottom="+1 BUSINESS DAY", bottom_t=t_later + 0.2))
    rx = (GXc + GR + XR + CW / 2) / 2 + 60
    t1s = min(1120, fit(res, F.T1_TXT, (XR + CW / 2) - (GXc + GR) - 160, "stencil", 0.02))
    t1_base = GYc + cap_h(res, "stencil", t1s) / 2 + 120
    add(Txt("US SETTLEMENT", rx, t1_base - cap_h(res, "stencil", t1s) - 110, 250, t9 - 0.05, rgb=MUTE, track=0.1))
    add(Spray(F.T1_TXT, rx, t1_base, t1s, t_T - 0.05, rgb=GOLD, hit=0.5, whole=True))
    add(Flash(rx, GYc, 1300, t_T, a=0.3, rgb=GOLD, dur=0.8))
    bd_y = GYc + GR + 300
    add(Txt("1 BUSINESS DAY AFTER THE TRADE", XR, bd_y, 240, t_later - 0.05, rgb=INK, track=0.06, max_w=CW))
    # line 10: the dated rule plate; the old T+2, struck
    t10 = L(10)
    t_may = W(10, "May") - 0.1
    rpx, rpy, rpw, rph = XR - 520, bd_y + 280 + 460, 2380, 920
    add(Plate(rpx, rpy, rpw, rph, [("US RULE SINCE", 200, "stencil", None), (F.T1_START_TXT, 310, "stencil", None),
                                   (F.SEC_TXT, 120, "mono", (70, 76, 90))], t_in=t_may))
    t2x = XR + 1330
    t2s = 440
    add(Spray(F.T2_TXT, t2x, rpy + cap_h(res, "stencil", t2s) / 2 - 40, t2s, W(10, "used") - 0.1, rgb=MUTE, alpha=0.6, whole=True))
    t_two = W(10, "two") - 0.05
    add(PenMark("strike", t2x, rpy - 60, tw(F.T2_TXT, t2s, "stencil", 0.02) * 1.35, 80, t_in=t_two, dur=0.22, width=44, seed=3, rgb=RED))
    add(Txt("BEFORE:", t2x, rpy + rph / 2 - 120, 190, t_two + 0.1, rgb=MUTE, track=0.08))
    add(Txt(F.DAYS_BEFORE_TXT, t2x, rpy + rph / 2 + 120, 210, t_two + 0.15, rgb=INK, track=0.06))
    assert t2x + tw(F.DAYS_BEFORE_TXT, 210, track=0.06) / 2 < XR + CW / 2 + 100
    CB = rpy + rph / 2 + 250
    add(Glow(XR, TKY + 400, 3000, a=0.08)); add(Glow(XR, GYc + 800, 3000, a=0.08))
    # camera: tilt down with the pair into the tank and NOT FINAL YET; down to the gauge and T+1; down to the plate
    c0, c1 = TKY - TKH / 2 - 250, nf_y + 200
    blk(t8 + 0.35, XR, c0, c1, k=1.0, rot=-0.2, light=(TKX, TKY), zmax=0.95)
    blk(E(8) + 0.05, XR, c0, c1, k=1.02, rot=-0.1, light=(XR, nf_y - 300), zmax=0.95)
    g0, g1 = GYc - GR - 250, bd_y + 150
    blk(t9 + 0.4, XR, g0, g1, k=1.0, rot=0.15, light=(GXc, GYc), zmax=0.95)
    blk(t_T + 0.2, XR, g0, g1, k=1.03, rot=0.25, light=(rx, GYc), zmax=0.95)
    blk(E(9) + 0.05, XR, g0, g1, k=1.035, rot=0.25, light=(XR, GYc + 300), zmax=0.95)
    add(Veil(film, XR - CW / 2 - 300, TKY - TKH / 2 - 200, XR + CW / 2 + 300, nf_y + 120, t10 + 0.2, E(14) + 0.05, strength=0.93))
    p0, p1 = GYc - 200, CB
    blk(t10 + 0.45, XR, p0, p1, k=1.0, rot=-0.1, light=(rpx, rpy - 400), zmax=0.95)
    blk(t_two + 0.25, XR, p0, p1, k=1.02, rot=-0.2, light=(XR + 300, rpy), zmax=0.95)
    blk(E(10) + 0.1, XR, p0, p1, k=1.03, rot=-0.25, light=(XR, rpy), zmax=0.95)

    # ============================================================ D  SETTLEMENT DAY (left, row 1): lines 11-12
    t11 = L(11)
    sds = min(600, fit(res, "SETTLEMENT DAY", 3150, "stencil", 0.02))
    sd_y = 5650 + cap_h(res, "stencil", sds)
    add(Spray("SETTLEMENT DAY", XL, sd_y, sds, t11 - 0.05, rgb=INK))
    BODY_R = 520
    cph = 330
    cpy_d = sd_y + 200 + cph / 2                                    # CLEARINGHOUSE plate under the title
    VBY = cpy_d + cph / 2 + 380 + BODY_R                            # valve body centre
    U, LO = VBY - 200, VBY + 200                                    # cash line (top), share line (bottom)
    t_sw = W(11, "swaps") - 0.05
    add(Wheel(XL, VBY, 370, (64, 146, 226), spins=[(t_sw, 0.9, 1.25)], z=36))
    # the valve body (drawn over the capsules passing through it)
    class Body(Item):
        z = 35

        def bounds(self, r_):
            return skia.Rect.MakeLTRB(XL - BODY_R - 100, VBY - BODY_R - 100, XL + BODY_R + 100, VBY + BODY_R + 100)

        def draw(self, c, r_, t):
            c.drawCircle(XL + 40, VBY + 80, BODY_R, paint((0, 0, 0), 0.55, blur=60))
            g = skia.GradientShader.MakeLinear([skia.Point(XL - BODY_R, VBY - BODY_R), skia.Point(XL + BODY_R, VBY + BODY_R)],
                                               [skia.Color(170, 176, 182), skia.Color(92, 96, 102), skia.Color(54, 56, 60)], [0.0, 0.5, 1.0])
            bp = skia.Paint(AntiAlias=True); bp.setShader(g)
            c.drawCircle(XL, VBY, BODY_R, bp)
            c.drawCircle(XL, VBY, BODY_R * 0.86, paint((30, 32, 36), 0.6, stroke=16))
            for i in range(8):
                th = math.radians(i * 45 + 22.5)
                c.drawCircle(XL + math.cos(th) * BODY_R * 0.93, VBY + math.sin(th) * BODY_R * 0.93, 24, paint((40, 42, 46), 1.0))
    add(Body(-3.0))
    cps = min(230, fit(res, "CLEARINGHOUSE", 2000, "stencil", 0.02))
    add(Plate(XL, cpy_d, 2200, cph, [("CLEARINGHOUSE", cps, "stencil", None)], t_in=W(11, "clearinghouse") - 0.1, z=37))
    ypw, sppw, pph = 560, 720, 1100
    ypx, sppx = XL - 1300, XL + 1300
    add(Plate(ypx, VBY, ypw, pph, [("YOU", 250, "stencil", None)], t_in=t11 + 0.1, z=38))
    add(Plate(sppx, VBY, sppw, pph, [("SELLER", 230, "stencil", None)], t_in=t11 + 0.2, z=38))
    dr = 118
    cash_line = add(Tube([(ypx + ypw / 2 - 10, U), (sppx - sppw / 2 + 10, U)], r=dr))
    share_line = add(Tube([(sppx - sppw / 2 + 10, LO), (ypx + ypw / 2 - 10, LO)], r=dr))
    t_sg = W(12, "seller") + 0.1
    t_mo = W(12, "money")
    t_yg = W(12, "you", 1) - 0.05                                   # the second "you" ("your" comes first)
    t_sh = W(12, "share", 0)
    xa, xb = ypx + ypw / 2 - 10, sppx - sppw / 2 + 10               # the two lines run from YOU to SELLER
    lx, rx_ = (xa + XL - BODY_R) / 2, (XL + BODY_R + xb) / 2         # middle of the visible left / right runs
    assert (XL - BODY_R) - xa > 400 and xb - (XL + BODY_R) > 380
    add(Capsule(cash_line.path, [(t11, lx - xa), (t_sw, lx - xa), (t_sw + 0.5, XL - xa), (t_sg, XL - xa),
                                 (t_mo + 0.1, rx_ - xa)], GREEN, "$", r=94, length=340, t_in=t11 + 0.1, label_size=170,
                font="stencil", z=30))
    add(Capsule(share_line.path, [(t11, xb - rx_), (t_sw, xb - rx_), (t_sw + 0.5, xb - XL), (t_yg, xb - XL),
                                  (t_sh + 0.1, xb - lx)], GOLD, "SHARE", r=94, length=340, t_in=t11 + 0.15,
                label_size=120, z=30))
    add(Txt("CASH TO SELLER", sppx + sppw / 2, VBY + pph / 2 + 340, 260, t_mo - 0.05, rgb=GREEN, track=0.06, align="right"))
    add(Txt("SHARE TO YOU", ypx - ypw / 2, VBY + pph / 2 + 340, 260, t_sh - 0.05, rgb=GOLD, track=0.06, align="left"))
    assert tw("CASH TO SELLER", 260, track=0.06) + tw("SHARE TO YOU", 260, track=0.06) < (sppx + sppw / 2) - (ypx - ypw / 2) - 150
    cue("impact", t_mo + 0.1, 0.3)
    cue("impact", t_sh + 0.12, 0.35)
    add(Flash(sppx, VBY, 900, t_mo + 0.1, a=0.3, rgb=GREEN, dur=0.6))
    add(Flash(ypx, VBY, 900, t_sh + 0.1, a=0.3, rgb=GOLD, dur=0.6))
    # the actuator line from the tank to the clearinghouse wheel (a pulse runs along it as line 11 starts)
    ay = VBY - BODY_R - 200
    act = add(Pipe([(TKX - TKW / 2 - 40, TKY), (-760, TKY), (-760, ay), (XL, ay), (XL, VBY - BODY_R + 30)], r=58,
                   couplings=(0.5,), caps=True))
    assert ay - 58 > cpy_d + cph / 2 + 40
    add(Pulse(act.path, t11 - 0.3, 1.0, ORANGE, 70, tail=0.35))
    DB = VBY + pph / 2 + 450
    add(Glow(XL, VBY - 300, 3000, a=0.1))
    # camera: whip left across along the actuator to SETTLEMENT DAY + the valve; hold through the swap
    d0, d1 = sd_y - sds * 0.8 - 160, VBY + pph / 2 + 420
    dw = (sppx + sppw / 2) - (ypx - ypw / 2) + 340
    zD = blk(t11 + 0.5, XL, d0, d1, k=1.0, rot=0.25, light=(XL, VBY - 400), zmax=0.95, w=dw)
    blk(t_sw + 0.2, XL, d0, d1, k=1.015, rot=0.15, light=(XL, VBY), zmax=0.95, w=dw)
    blk(t_sg - 0.1, XL, d0, d1, k=1.025, rot=0.0, light=(XL + 500, VBY), zmax=0.95, w=dw)
    blk(t_yg + 0.1, XL, d0, d1, k=1.035, rot=-0.15, light=(XL - 500, VBY), zmax=0.95, w=dw)
    blk(E(12) + 0.05, XL, d0, d1, k=1.04, rot=-0.2, light=(XL - 300, VBY), zmax=0.95, w=dw)

    # ============================================================ E  YOU OWN A SLICE (left, row 2): lines 13-14
    t13 = L(13)
    ET = 9900
    yos = min(640, fit(res, "YOU OWN A SLICE", CW, "stencil", 0.02))
    yo_y = ET + cap_h(res, "stencil", yos)
    t_own = W(13, "own") - 0.1
    add(Spray("YOU OWN A SLICE", XL, yo_y, yos, t_own, rgb=INK))
    add(Txt("OF A REAL COMPANY", XL, yo_y + 330, 270, W(13, "real") - 0.1, rgb=MUTE, track=0.12))
    pw = 2900
    m02 = doc.meta["P02"]
    phh = pw * m02["h"] / m02["w"]
    pcy = yo_y + 330 + 260 + phh / 2 + 100
    add(SteelFrame("P02", XL, pcy, pw, t_in=t13 + 0.05, rot=0.4))
    t_slice = W(13, "slice") - 0.05
    hx = XL + 0.14 * pw
    add(Hairline(hx, pcy - phh / 2, pcy + phh / 2, t_slice, width=9))
    pb = pcy + phh / 2 + 0.045 * min(pw, phh) + 20
    add(Txt("YOUR SLICE  ·  NOT TO SCALE", hx, pb + 230, 170, t_slice + 0.25, rgb=GOLD, track=0.08, font="mono", max_w=2200))
    # line 14: 1 SHARE OF 14,532,182,000 (whole, never rolling)
    t14 = L(14)
    t_app = W(14, "Apple") - 0.1
    t_14 = W(14, "fourteen") - 0.08
    ss = 600
    s1_y = pb + 560 + cap_h(res, "stencil", ss)
    add(Spray("1 APPLE SHARE", XL, s1_y, ss, t_app, rgb=GOLD, max_w=CW, hit=0.3, whole=True))
    ofs = min(640, fit(res, "OF " + F.AAPL_TXT, CW, "stencil", 0.02))
    of_y = s1_y + 140 + cap_h(res, "stencil", ofs)
    add(Spray("OF " + F.AAPL_TXT, XL, of_y, ofs, t_14, rgb=INK, hit=0.5, whole=True))
    sp_y = of_y + 300
    add(Txt("APPLE SHARES OUTSTANDING, " + F.AAPL_DATE_TXT, XL, sp_y, 190, t_14 + 0.35, rgb=MUTE, track=0.03, font="mono",
            max_w=CW))
    add(Txt("SOURCE: " + F.AAPL_SRC_TXT, XL, sp_y + 250, 190, t_14 + 0.45, rgb=MUTE, track=0.03, font="mono", max_w=CW))
    add(Txt("1 SHARE = " + F.SLICE_TXT + " OF APPLE", XL, sp_y + 620, 270, W(14, "billion") - 0.05, rgb=GOLD, track=0.05, max_w=CW))
    add(Txt("A SIZE EXAMPLE, NOT A RECOMMENDATION", XL, sp_y + 900, 180, t_14 + 0.5, rgb=MUTE, track=0.03, font="mono", max_w=CW))
    EB = sp_y + 1000
    add(Glow(XL, pcy, 3000, a=0.08)); add(Glow(XL, of_y, 2600, a=0.08))
    # camera: tilt down from the valve to YOU OWN A SLICE and the photo; the slice; down to the number
    e0, e1 = ET - 200, pb + 380
    blk(t13 + 0.45, XL, e0, e1, k=1.0, rot=0.2, light=(XL, pcy - 300), zmax=0.95)
    blk(t_slice + 0.2, XL, e0, e1, k=1.03, rot=0.3, light=(hx, pcy), zmax=0.95)
    blk(E(13) + 0.05, XL, e0, e1, k=1.04, rot=0.3, light=(hx, pcy), zmax=0.95)
    f0, f1 = pcy + 200, EB
    blk(t14 + 0.35, XL, f0, f1, k=1.0, rot=-0.1, light=(XL, s1_y), zmax=0.95)
    blk(t_14 + 0.3, XL, f0, f1, k=1.02, rot=-0.2, light=(XL, of_y - 200), zmax=0.95)
    blk(E(14) - 0.15, XL, f0, f1, k=1.03, rot=-0.25, light=(XL, of_y), zmax=0.95)

    # ============================================================ the close: crane up the wall to the opening frame
    t15 = L(15)
    t_home = dur - 0.4
    t_up = E(14) + 0.05
    zmid = 0.4
    mid_y = 5200
    cam(t15 + 0.45, 0.0, mid_y, zmid, 0.25, radius=0.9 * FH / zmid, strength=0.05, light=(0.0, mid_y), at=SAFE_H / 2, ax=0.5)
    cam(t_home, **hook_key)
    cam(dur, **hook_key)
    cue("riser", t_up, 0.3, dur=1.0)
    # every line flows once as the whole wall shows
    for tb, (t0_, rgb) in ((main, (t15 - 0.1, GREEN)), (cash_line, (t15 + 0.05, GREEN)), (share_line, (t15 + 0.1, GOLD))):
        tb.pulses.append((t0_, 0.9, rgb))
    add(Pulse(act.path, t15 - 0.05, 0.9, ORANGE, 70, tail=0.35))

    # ============================================================ veils: old clusters sink back while the camera is away
    lift = t_up
    add(Veil(film, XR - CW / 2 - 300, -3300, XR + CW / 2 + 300, BB + 200, L(8) + 0.7, lift, strength=0.92))       # B above C
    add(Veil(film, XL - CW / 2 - 300, 5400, XL + CW / 2 + 300, DB, t13 + 0.6, lift, strength=0.92))              # D above E
    add(Veil(film, XL - CW / 2 - 300, AT - 200, XL + CW / 2 + 300, AB + 200, L(4) + 0.6, lift, strength=0.92))   # A while away
    return film
