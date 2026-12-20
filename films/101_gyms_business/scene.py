"""101 HOW DOES PLANET FITNESS MAKE MONEY? Vertical Short (1080x1920) on this film's own board, THE CLUB FLOOR
AFTER HOURS (make_board.py): the camera hangs straight above a black recycled-rubber gym floor laid in square tiles,
with a strip of green sled turf down the middle. Everything on it belongs to a gym floor: lettering painted on the
rubber (safety yellow and white), gym chalk (handwriting, rules, tally marks, a loop arrow), white athletic tape
holding a print down and tape labels written in marker, a club floor plan painted as a schematic, weight plates as
the revenue chart (each plate's AREA is its revenue), a clipboard with the study on it, a push sled, kettlebells and
a dumbbell. One colour per meaning, kept the whole film: YELLOW the figure that matters, RED the crowd / the costly
plan, GREEN the cheaper pass, the plate rims gold / green / blue for the three revenue streams.

Remake of 059_gyms_business: every figure comes from facts.py (the old spec's constants and asserts, re-run, plus a
check of every string shown); script.json fact_notes maps them line by line. Nothing was researched again. Figures
appear whole (fixed strings), never rolling through other values.

    column L (x = XL)                         turf               column R (x = XR)
    F  THE LESSON: MONTHLY FEE / ÷ VISITS      (sled lane)        E1 the study on a clipboard; NOT PLANET FITNESS
       = PRICE PER VISIT (line 12)                                   (lines 8, 11: the 80 percent sentence)
    A  HOOK (frame 0): 7,182 / MEMBERS IN                         E2 $70+ A MONTH, tally, 4.3 VISITS (line 9)
       ONE GYM?  + the storefront print                           E3 $17.27 vs $10 (line 10)
    B  20.8M ÷ 2,896 = 7,182 EACH (line 2)                        D  2025 REVENUE: three weight plates drop
    C  20,000 SQ FT floor plan; 7,182 dots flood        -->          (lines 5-7)
       in, then drain: NEVER ALL AT ONCE (lines 3-4)    whip

Camera: down column L (A, B, C), whip right across the turf to D, crane up to E1, down to E2 / E3, back up to E1,
whip left-up to F, and the last line tilts down from F onto the frame-0 key of A (the Short loops on one picture).

World units are 4K px at zoom 1; a vertical frame at zoom z shows 3840/z x 6827/z. kit.Cam keeps every hero in the top
70 % / left 88 %; kit.CaptionBand keeps the caption band clean. Every time comes from the voice (kit.Timing: heard
word times).

Items written here: Paint (lettering painted on rubber), ChalkText / ChalkPath (gym chalk, dust-textured), Tape
(athletic tape strip with marker text), Turf (sled lane), FloorPlan (club schematic), Crowd (7,182 member dots),
Plate (weight plate, area = value), Clipboard, Prop (sled, kettlebell, dumbbell, chalk block), Corners (painted
zone corners); Glow, Flash and Veil are from 097 / 100.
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
from kit import Cam, CaptionBand, Timing, Txt, fit                               # noqa: E402
from engine import (LOOKS, SAMPLING, Film, Item, PaperDoc, PenMark, Print, clamp, drop_anim,  # noqa: E402
                    ease_in_out, ease_out_back, ease_out_cubic, paint, partial_path, ramp, text_width, tile_image)

# ------------------------------------------------------------------ the look
PAINT = (238, 236, 228)          # white floor paint
YEL = (250, 204, 46)             # safety-yellow floor paint: the figure that matters
CHALK = (236, 236, 230)          # lifting chalk
MUTE = (150, 152, 158)           # small print
RED = (236, 74, 58)              # the crowd, the costly plan
GRN = (58, 204, 112)             # the cheaper pass
BLU = (78, 152, 238)
GOLDR = (238, 186, 52)           # plate rims
TAPE = (238, 235, 226)
TAPE_INK = (30, 32, 38)
RTAPE = (204, 42, 36)
YTAPE = (246, 198, 44)
NAVY = (16, 26, 44)
BG = (10, 10, 11)
DIM = (5, 5, 6)
BTILE = 2458                     # the engine's board tile (world px)

XL, XR = -2750, 2750             # column centres
CW = 3400                        # cluster width
FH = kit.FORMATS["short"]["fh"]


# ------------------------------------------------------------------ helpers
def rrect(x0, y0, x1, y1, r):
    return skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y1), r, r)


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


def smooth(x):
    return ease_in_out(clamp(x))


# ------------------------------------------------------------------ atmosphere (from 097 / 100)
class Glow(Item):
    """A soft pool of light on the floor (screen blend): an overhead light over each cluster."""
    z = -90

    def __init__(self, x, y, r, a=0.07, rgb=(214, 228, 255), t_in=-3.0, t_out=None):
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

    def __init__(self, x, y, r, t, a=0.3, rgb=YEL, dur=0.7):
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
    """(from 080/097/100) An old cluster sinks back into the floor: the board's own texture drawn over a world
    rectangle (same world-anchored tiles, so no patch shows). t_out lifts it."""
    z = 90

    def __init__(self, film, x0, y0, x1, y1, t_in, t_out=None, strength=0.92, dur=0.5):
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


# ------------------------------------------------------------------ paint, chalk, tape
class Paint(Item):
    """Lettering painted on the rubber floor (Anton): flat paint that takes on a little of the floor's flecks and
    wear, revealed by one roller pass left to right. whole=True is for FIGURES: they appear whole at once and settle
    (no partial number is ever on screen). y is the baseline. Present at frame 0 when t_in <= 0."""
    z = 60

    def __init__(self, text, x, y, size, t_in=-3.0, rgb=PAINT, align="center", track=0.02, max_w=None, font="paint",
                 whole=False, sweep=0.3, alpha=1.0, hit=None, t_out=None, glow=0.0, z=None, sound=True):
        super().__init__(t_in, t_out, z, sound)
        self.text, self.x, self.y, self.size, self.rgb, self.align = text, x, y, size, rgb, align
        self.track, self.max_w, self.font, self.whole, self.sweep = track, max_w, font, whole, sweep
        self.alpha, self.hit, self.glow = alpha, hit, glow

    def cues(self):
        if self.t_in <= 0:
            return []
        if self.whole:
            return [("impact", self.t_in, self.hit or 0.3, {})]
        return [("slide", self.t_in, 0.22, {})]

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
        return skia.Rect.MakeLTRB(x0 - 250, self.y - s * 1.2, x0 + self.width(res) + 250, self.y + s * 0.4)

    def draw(self, c, res, t):
        a = self.alpha * self.fade(t)
        if self.whole and self.t_in > 0:
            u = 1.0 if t >= self.t_in else 0.0
            a *= ramp(t, self.t_in, 0.06)
        else:
            u = ramp(t, self.t_in, self.sweep) if self.t_in > 0 else 1.0
        if u <= 0 or a <= 0:
            return
        size = self._size(res)
        w = text_width(res, self.text, size, self.font, self.track)
        x0 = self.left(res)
        clip = skia.Rect.MakeLTRB(x0 - size * 0.3, self.y - size * 1.1, x0 - size * 0.3 + (w + size * 0.6) * ease_out_cubic(u),
                                  self.y + size * 0.3)
        c.save()
        if self.whole and self.t_in > 0:
            k = 1 + 0.08 * (1 - ease_out_cubic(ramp(t, self.t_in, 0.28)))
            cxm, cym = x0 + w / 2, self.y - size * 0.36
            c.translate(cxm, cym); c.scale(k, k); c.translate(-cxm, -cym)
        c.clipRect(clip, skia.ClipOp.kIntersect, True)
        c.saveLayer(clip, None)
        if self.glow > 0:
            dtext(c, res, self.text, x0, self.y, size, self.font, paint(self.rgb, self.glow * a, blur=size * 0.07), self.track, "left")
        dtext(c, res, self.text, x0, self.y, size, self.font, paint(self.rgb, 0.96 * a), self.track, "left")
        fp = skia.Paint(); fp.setBlendMode(skia.BlendMode.kSrcATop); fp.setAlphaf(0.2)
        tile_image(c, res.image("rubber.png", 1024), clip, BTILE, fp)          # the floor's flecks show through the paint
        wp = skia.Paint(); wp.setBlendMode(skia.BlendMode.kDstOut); wp.setAlphaf(0.4)
        c.drawImageRect(res.wear(), skia.Rect.MakeXYWH(x0 - 20, self.y - size, w + 40, size * 1.15), SAMPLING, wp)
        c.restore(); c.restore()


def _dust(c, res, rect):
    """Mask what was drawn in the current layer with the chalk-dust texture (world-anchored tiles)."""
    dp = skia.Paint(); dp.setBlendMode(skia.BlendMode.kDstIn)
    tile_image(c, res.image("dust.png", 512), rect, 2700, dp)


class ChalkText(Item):
    """Handwriting in gym chalk (Kalam Bold) with a dusty halo and the chalk-dust grain, written left to right.
    y is the baseline."""
    z = 62

    def __init__(self, text, x, y, size, t_in=-3.0, rgb=CHALK, align="center", track=0.0, max_w=None, font="chalk",
                 dur=None, alpha=0.95, t_out=None, rot=0.0, sound=True, z=None):
        super().__init__(t_in, t_out, z, sound)
        self.text, self.x, self.y, self.size, self.rgb, self.align = text, x, y, size, rgb, align
        self.track, self.max_w, self.font, self.alpha, self.rot = track, max_w, font, alpha, rot
        self.dur = dur if dur is not None else min(0.8, 0.035 * len(text) + 0.15)

    def cues(self):
        return [] if self.t_in <= 0 else [("pencil", self.t_in, 0.45, {"dur": round(max(0.3, self.dur), 2)})]

    def _size(self, res):
        return fit(res, self.text, self.max_w, self.font, self.track, cap=self.size) if self.max_w else self.size

    def width(self, res):
        return text_width(res, self.text, self._size(res), self.font, self.track)

    def bounds(self, res):
        w = self.width(res); s = self._size(res)
        r = max(w, s) * 0.6 + s
        return skia.Rect.MakeLTRB(self.x - r - w / 2, self.y - r - s, self.x + r + w / 2, self.y + r)

    def draw(self, c, res, t):
        a = self.alpha * self.fade(t)
        u = ramp(t, self.t_in, self.dur) if self.t_in > 0 else 1.0
        if u <= 0 or a <= 0:
            return
        size = self._size(res)
        w = text_width(res, self.text, size, self.font, self.track)
        x0 = -w / 2 if self.align == "center" else -w if self.align == "right" else 0.0
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        clip = skia.Rect.MakeLTRB(x0 - size * 0.3, -size * 1.25, x0 - size * 0.3 + (w + size * 0.6) * u, size * 0.55)
        c.clipRect(clip, skia.ClipOp.kIntersect, True)
        c.saveLayer(clip, None)
        dtext(c, res, self.text, x0, 0, size, self.font, paint(self.rgb, 0.22 * a, blur=size * 0.06), self.track, "left")
        dtext(c, res, self.text, x0, 0, size, self.font, paint(self.rgb, a), self.track, "left")
        _dust(c, res, clip)
        c.restore(); c.restore()


class ChalkPath(Item):
    """A chalk stroke along a path (world coordinates) that draws on: rules, strikes, rings, tally marks, arrows."""
    z = 61

    def __init__(self, path, t_in=-3.0, dur=0.35, width=30, rgb=CHALK, alpha=0.92, t_out=None, head=None, sound=True,
                 z=None, cue="pencil"):
        super().__init__(t_in, t_out, z, sound)
        self.path, self.dur, self.wd, self.rgb, self.alpha, self.head, self.cue = path, dur, width, rgb, alpha, head, cue
        self.rect = path.computeTightBounds().makeOutset(width * 4 + (head or 0), width * 4 + (head or 0))

    def cues(self):
        if self.t_in <= 0 or not self.cue:
            return []
        if self.cue == "tick":
            return [("tick", self.t_in, 0.5, {})]
        return [(self.cue, self.t_in, 0.4, {"dur": round(max(0.3, self.dur), 2)})]

    def bounds(self, res):
        return self.rect

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)) if self.t_in > 0 else 1.0
        a = self.alpha * self.fade(t)
        if u <= 0 or a <= 0:
            return
        seg = partial_path(self.path, u)
        c.saveLayer(self.rect, None)
        c.drawPath(seg, paint(self.rgb, 0.22 * a, stroke=self.wd * 1.8, blur=self.wd * 0.5))
        c.drawPath(seg, paint(self.rgb, a, stroke=self.wd))
        if self.head and u > 0.97:
            pm = skia.PathMeasure(self.path, False)
            L = pm.getLength()
            p1, tg = pm.getPosTan(L)
            ang = math.atan2(tg.y(), tg.x())
            for sgn in (-1, 1):
                q = (p1.x() - self.head * math.cos(ang + sgn * 0.55), p1.y() - self.head * math.sin(ang + sgn * 0.55))
                c.drawLine(p1.x(), p1.y(), q[0], q[1], paint(self.rgb, a, stroke=self.wd))
        _dust(c, res, self.rect)
        c.restore()


def chalk_line(x0, y0, x1, y1, seed=1, wob=0.012):
    rng = np.random.default_rng(seed)
    L = math.hypot(x1 - x0, y1 - y0)
    nx, ny = -(y1 - y0) / max(1, L), (x1 - x0) / max(1, L)
    p = skia.Path(); p.moveTo(x0, y0)
    d1, d2 = rng.uniform(-1, 1, 2) * wob * L
    p.cubicTo(x0 + (x1 - x0) / 3 + nx * d1, y0 + (y1 - y0) / 3 + ny * d1,
              x0 + 2 * (x1 - x0) / 3 + nx * d2, y0 + 2 * (y1 - y0) / 3 + ny * d2, x1, y1)
    return p


def chalk_ring(cx, cy, rx, ry, a0=-2.2, turns=1.1, seed=2, n=90):
    rng = np.random.default_rng(seed)
    p = skia.Path()
    ph = rng.uniform(0, 6)
    for i in range(n + 1):
        th = a0 + 2 * math.pi * turns * i / n
        wob = 1 + 0.03 * math.sin(3 * th + ph) + 0.035 * (i / n)
        (p.moveTo if i == 0 else p.lineTo)(cx + math.cos(th) * rx * wob, cy + math.sin(th) * ry * wob)
    return p


class Tape(Item):
    """A strip of athletic tape stuck to the floor (or over a print): cloth weave, torn zigzag ends, a soft shadow,
    optional words written on it in marker. It unrolls left to right in its own direction."""
    z = 64

    def __init__(self, x, y, length, width, rot=0.0, t_in=-3.0, text=None, size=None, rgb=TAPE, ink=TAPE_INK,
                 font="marker", t_out=None, seed=1, sound=True, unroll=0.2, z=None, track=0.02):
        super().__init__(t_in, t_out, z, sound)
        self.x, self.y, self.len, self.wd, self.rot = x, y, length, width, rot
        self.text, self.size, self.rgb, self.ink, self.font, self.unroll, self.track = text, size, rgb, ink, font, unroll, track
        rng = np.random.default_rng(seed)
        self.teeth = [rng.uniform(0.04, 0.11) for _ in range(14)]

    def cues(self):
        return [] if self.t_in <= 0 else [("snip", self.t_in, 0.45, {})]

    def bounds(self, res):
        r = self.len * 0.6 + self.wd
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def _path(self, L):
        W, H = self.len, self.wd
        x0, x1 = -W / 2, -W / 2 + L
        n = 7
        p = skia.Path(); p.moveTo(x0, -H / 2)
        p.lineTo(x1, -H / 2)
        for i in range(n + 1):
            yy = -H / 2 + H * i / n
            p.lineTo(x1 + (self.teeth[i] * H if i % 2 else -self.teeth[i] * H * 0.4), yy)
        p.lineTo(x0, H / 2)
        for i in range(n, -1, -1):
            yy = -H / 2 + H * i / n
            p.lineTo(x0 + (-self.teeth[7 + i % 7] * H if i % 2 else self.teeth[7 + i % 7] * H * 0.4), yy)
        p.close()
        return p

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.unroll)) if self.t_in > 0 else 1.0
        a = ramp(t, self.t_in, 0.05) * self.fade(t) if self.t_in > 0 else self.fade(t)
        if u <= 0 or a <= 0:
            return
        L = self.len * (0.2 + 0.8 * u)
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        path = self._path(L)
        c.save(); c.translate(self.wd * 0.05, self.wd * 0.1)
        c.drawPath(path, paint((0, 0, 0), 0.45 * a, blur=self.wd * 0.1)); c.restore()
        c.drawPath(path, paint(self.rgb, 0.97 * a))
        c.save(); c.clipPath(path, skia.ClipOp.kIntersect, True)
        H = self.wd
        for i in range(1, 12):                                           # the cloth weave
            yy = -H / 2 + H * i / 12
            c.drawLine(-self.len / 2, yy, -self.len / 2 + L, yy, paint((0, 0, 0), 0.045 * a, stroke=H * 0.012))
        g = skia.GradientShader.MakeLinear([skia.Point(0, -H / 2), skia.Point(0, H / 2)],
                                           [skia.Color(255, 255, 255, int(40 * a)), skia.Color(0, 0, 0, int(36 * a))])
        gp = skia.Paint(); gp.setShader(g)
        c.drawRect(skia.Rect.MakeLTRB(-self.len / 2 - 50, -H / 2, self.len / 2 + 50, H / 2), gp)
        if self.text:
            size = self.size or H * 0.55
            size = min(size, fit(res, self.text, self.len * 0.86, self.font, self.track))
            ch = cap_h(res, self.font, size)
            dtext(c, res, self.text, 0, ch / 2, size, self.font, paint(self.ink, 0.92 * a), self.track, "center")
        c.restore()
        c.restore()


# ------------------------------------------------------------------ the floor's furniture
class Turf(Item):
    """The sled lane: a strip of artificial turf with painted white edge lines and short hash marks, a darker band
    where it meets the rubber, and two faint flattened tracks where sleds run."""
    z = -95

    def __init__(self, x0, y0, x1, y1):
        super().__init__(-3.0, None, None, False)
        self.r = skia.Rect.MakeLTRB(x0, y0, x1, y1)

    def bounds(self, res):
        return self.r

    def draw(self, c, res, t):
        r = self.r
        vis = skia.Rect.MakeLTRB(max(r.left(), res.view.left()), max(r.top(), res.view.top()),
                                 min(r.right(), res.view.right()), min(r.bottom(), res.view.bottom()))
        if vis.width() <= 0 or vis.height() <= 0:
            return
        c.save(); c.clipRect(r, skia.ClipOp.kIntersect, True)
        tile_image(c, res.image("turf.png", 512), vis, 1300, None, clip=False)
        w = r.width()
        for fx in (0.33, 0.67):                                           # flattened sled tracks
            x = r.left() + fx * w
            c.drawRect(skia.Rect.MakeLTRB(x - 90, vis.top(), x + 90, vis.bottom()), paint((255, 255, 255), 0.035, blur=40))
        lp = paint(PAINT, 0.82, stroke=56); lp.setStrokeCap(skia.Paint.kButt_Cap)
        for x in (r.left() + 95, r.right() - 95):
            c.drawLine(x, vis.top() - 10, x, vis.bottom() + 10, lp)
        y = math.floor(vis.top() / 1150) * 1150
        while y < vis.bottom() + 1150:
            c.drawLine(r.left() + 95, y, r.left() + 330, y, lp)
            c.drawLine(r.right() - 330, y, r.right() - 95, y, lp)
            y += 1150
        c.restore()
        ep = paint((0, 0, 0), 0.55, stroke=46, blur=30)
        c.drawRect(r, ep)


class Corners(Item):
    """Painted zone corners on the floor (yellow, worn): the area of one cluster, like a marked training zone."""
    z = -60

    def __init__(self, x0, y0, x1, y1, arm=420, rgb=YEL, alpha=0.4, width=36, t_in=-3.0, t_out=None):
        super().__init__(t_in, t_out, None, False)
        self.box, self.arm, self.rgb, self.alpha, self.wd = (x0, y0, x1, y1), arm, rgb, alpha, width

    def bounds(self, res):
        x0, y0, x1, y1 = self.box
        return skia.Rect.MakeLTRB(x0 - 100, y0 - 100, x1 + 100, y1 + 100)

    def draw(self, c, res, t):
        a = self.alpha * self.fade(t) * (ramp(t, self.t_in, 0.4) if self.t_in > 0 else 1.0)
        if a <= 0:
            return
        x0, y0, x1, y1 = self.box
        k = self.arm
        p = skia.Path()
        for (cx, cy, sx, sy) in ((x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)):
            p.moveTo(cx + sx * k, cy); p.lineTo(cx, cy); p.lineTo(cx, cy + sy * k)
        lp = paint(self.rgb, a, stroke=self.wd); lp.setStrokeCap(skia.Paint.kButt_Cap); lp.setStrokeJoin(skia.Paint.kMiter_Join)
        c.drawPath(p, lp)


class Prop(Item):
    """Set dressing seen from above, drawn in code: 'sled' (push sled), 'kb' (kettlebell), 'db' (dumbbell),
    'chalk' (a block of lifting chalk with its dust)."""
    z = -40

    def __init__(self, kind, x, y, s=1.0, rot=0.0, alpha=0.9):
        super().__init__(-3.0, None, None, False)
        self.kind, self.x, self.y, self.s, self.rot, self.alpha = kind, x, y, s, rot, alpha

    def bounds(self, res):
        r = 1100 * self.s
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def draw(self, c, res, t):
        a = self.alpha * self.fade(t)
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot); c.scale(self.s, self.s)
        sh = paint((0, 0, 0), 0.5 * a, blur=40)
        steel = (118, 122, 128); dark = (36, 37, 40)
        if self.kind == "sled":
            c.save(); c.translate(30, 50); c.drawRRect(rrect(-420, -520, 420, 520, 60), sh); c.restore()
            c.drawRRect(rrect(-420, -520, 420, 520, 60), paint((52, 54, 58), a))
            c.drawRRect(rrect(-420, -520, 420, 520, 60), paint((90, 94, 100), a, stroke=14))
            for yy in (-380, -130, 120, 370):
                c.drawLine(-360, yy, 360, yy, paint((30, 31, 34), a, stroke=10))
            for xx in (-230, 230):                                          # the two posts with plates on
                c.drawCircle(xx, 60, 175, paint((28, 28, 30), a)); c.drawCircle(xx, 60, 175, paint(GOLDR, 0.55 * a, stroke=16))
                c.drawCircle(xx, 60, 58, paint(steel, a))
            c.drawLine(-300, -520, -300, -760, paint(steel, a, stroke=46)); c.drawLine(300, -520, 300, -760, paint(steel, a, stroke=46))
            c.drawLine(-300, -760, 300, -760, paint(steel, a, stroke=46))
        elif self.kind == "kb":
            c.save(); c.translate(26, 40); c.drawCircle(0, 0, 300, sh); c.restore()
            g = skia.GradientShader.MakeRadial(skia.Point(-90, -100), 360, [skia.Color(70, 72, 78, int(255 * a)), skia.Color(*dark, int(255 * a))])
            kp = skia.Paint(AntiAlias=True); kp.setShader(g)
            c.drawCircle(0, 0, 300, kp)
            c.drawPath(chalk_ring(0, -40, 190, 150, a0=math.pi, turns=0.5, seed=5, n=30), paint((60, 62, 66), a, stroke=58))
            c.drawCircle(0, 0, 300, paint((80, 82, 88), a, stroke=8))
        elif self.kind == "db":
            c.save(); c.translate(26, 40)
            for xx in (-430, 430):
                c.drawRRect(rrect(xx - 140, -170, xx + 140, 170, 30), sh)
            c.restore()
            c.drawLine(-300, 0, 300, 0, paint(steel, a, stroke=70))
            for i in range(-5, 6):
                c.drawLine(-200 + 40 * i * 0 + i * 30, -30, -200 + i * 30 + 12, 30, paint((90, 94, 100), 0.5 * a, stroke=5))
            for xx in (-430, 430):                                          # hex heads
                hp = skia.Path()
                for k in range(6):
                    th = math.pi / 6 + k * math.pi / 3
                    (hp.moveTo if k == 0 else hp.lineTo)(xx + 175 * math.cos(th), 175 * math.sin(th))
                hp.close()
                c.drawPath(hp, paint((40, 41, 45), a)); c.drawPath(hp, paint((84, 86, 92), a, stroke=10))
        elif self.kind == "chalk":
            c.drawCircle(60, 40, 420, paint((255, 255, 255), 0.06 * a, blur=160))
            c.save(); c.rotate(12)
            c.save(); c.translate(20, 30); c.drawRRect(rrect(-170, -110, 170, 110, 30), sh); c.restore()
            c.drawRRect(rrect(-170, -110, 170, 110, 30), paint((228, 228, 222), a))
            c.drawRRect(rrect(-170, -110, 170, 110, 30), paint((180, 180, 176), a, stroke=8))
            c.restore()
        c.restore()


class FloorPlan(Item):
    """A club floor plan painted on the rubber as a schematic seen from above: the outer wall draws on (with the
    door gap at the bottom), then the machines pop in row by row: treadmills, bikes, racks, benches, a dumbbell
    rack, a mat area. A generic layout, not a real club's plan."""
    z = 20

    def __init__(self, x, y, w, h, t_in, door_w=560):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.w, self.h, self.door_w = x, y, w, h, door_w
        x0, y0, x1, y1 = x - w / 2, y - h / 2, x + w / 2, y + h / 2
        self.rect = (x0, y0, x1, y1)
        p = skia.Path()
        p.moveTo(x + door_w / 2, y1); p.lineTo(x1, y1); p.lineTo(x1, y0); p.lineTo(x0, y0); p.lineTo(x0, y1)
        p.lineTo(x - door_w / 2, y1)
        self.wall = p
        m = []                                                   # (kind, cx, cy, w, h) in world px
        for i in range(9):                                       # treadmills along the top wall
            m.append(("tread", x0 + 370 + i * 330, y0 + 340, 220, 470))
        for i in range(8):                                       # bikes
            m.append(("bike", x0 + 470 + i * 340, y0 + 930, 150, 300))
        for j, yy in enumerate((y0 + 1480, y0 + 1980)):          # squat racks
            m.append(("rack", x0 + 430, yy, 430, 400))
        for yy in (y0 + 1470, y0 + 1990):                        # benches
            for xx in (x0 + 1130, x0 + 1520, x0 + 1910):
                m.append(("bench", xx, yy, 150, 430))
        m.append(("dbrack", x1 - 230, y0 + 1720, 200, 980))     # dumbbell rack
        m.append(("mat", x0 + 2560, y0 + 1800, 620, 760))        # mat area
        self.m = m

    def bounds(self, res):
        x0, y0, x1, y1 = self.rect
        return skia.Rect.MakeLTRB(x0 - 200, y0 - 200, x1 + 200, y1 + 500)

    def cues(self):
        return [("slide", self.t_in, 0.3, {}), ("ticks", self.t_in + 0.35, 0.25, {})]

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0 or t < self.t_in:
            return
        x0, y0, x1, y1 = self.rect
        fa = ramp(t, self.t_in, 0.5)
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), paint((210, 220, 240), 0.035 * fa * a))
        u = ease_in_out(ramp(t, self.t_in, 0.75))
        wp = paint(PAINT, 0.9 * a, stroke=46); wp.setStrokeCap(skia.Paint.kButt_Cap); wp.setStrokeJoin(skia.Paint.kMiter_Join)
        c.drawPath(partial_path(self.wall, u), wp)
        # the door: two jamb ticks and a painted IN chevron
        da = ramp(t, self.t_in + 0.7, 0.2) * a
        if da > 0:
            for sx in (-1, 1):
                c.drawLine(self.x + sx * self.door_w / 2, y1 - 60, self.x + sx * self.door_w / 2, y1 + 60, paint(PAINT, 0.9 * da, stroke=30))
            ch = skia.Path(); ch.moveTo(self.x - 130, y1 + 230); ch.lineTo(self.x, y1 + 110); ch.lineTo(self.x + 130, y1 + 230)
            c.drawPath(ch, paint(YEL, 0.85 * da, stroke=40))
        line = (150, 156, 166)
        n = len(self.m)
        for i, (kind, cx, cy, w, h) in enumerate(self.m):
            tt = self.t_in + 0.3 + 0.6 * i / n
            k = ramp(t, tt, 0.25)
            if k <= 0:
                continue
            s = 0.6 + 0.4 * ease_out_back(k, 1.6)
            ka = a * min(1.0, k * 3)
            c.save(); c.translate(cx, cy); c.scale(s, s)
            lp = paint(line, 0.85 * ka, stroke=13)
            if kind == "tread":
                c.drawRRect(rrect(-w / 2, -h / 2, w / 2, h / 2, 30), paint((36, 38, 43), ka))
                c.drawRRect(rrect(-w / 2 + 34, -h / 2 + 90, w / 2 - 34, h / 2 - 24, 14), paint((20, 20, 22), ka))
                for yy in np.linspace(-h / 2 + 130, h / 2 - 60, 6):
                    c.drawLine(-w / 2 + 44, yy, w / 2 - 44, yy, paint((70, 72, 78), 0.6 * ka, stroke=5))
                c.drawRRect(rrect(-w / 2, -h / 2, w / 2, h / 2, 30), lp)
                c.drawRect(skia.Rect.MakeLTRB(-w / 2 + 10, -h / 2 + 12, w / 2 - 10, -h / 2 + 72), paint((96, 100, 108), ka))
            elif kind == "bike":
                c.drawOval(skia.Rect.MakeLTRB(-w / 2, -h / 2, w / 2, h / 2), paint((36, 38, 43), ka))
                c.drawOval(skia.Rect.MakeLTRB(-w / 2, -h / 2, w / 2, h / 2), lp)
                c.drawLine(-w * 0.7, -h * 0.32, w * 0.7, -h * 0.32, lp)
                c.drawCircle(0, h * 0.22, w * 0.28, paint((96, 100, 108), ka))
            elif kind == "rack":
                c.drawRect(skia.Rect.MakeLTRB(-w / 2, -h / 2, w / 2, h / 2), lp)
                for sx in (-1, 1):
                    for sy in (-1, 1):
                        c.drawRect(skia.Rect.MakeXYWH(sx * w / 2 - 28, sy * h / 2 - 28, 56, 56), paint((110, 114, 122), ka))
                c.drawLine(-w * 0.72, 0, w * 0.72, 0, paint((170, 174, 182), ka, stroke=16))
                for sx in (-1, 1):
                    c.drawRect(skia.Rect.MakeLTRB(sx * w * 0.6 - 18, -70, sx * w * 0.6 + 18, 70), paint((60, 62, 68), ka))
            elif kind == "bench":
                c.drawRRect(rrect(-w / 2, -h / 2, w / 2, h / 2, 40), paint((46, 48, 54), ka))
                c.drawRRect(rrect(-w / 2, -h / 2, w / 2, h / 2, 40), lp)
                c.drawLine(-w / 2, -h * 0.18, w / 2, -h * 0.18, paint((20, 20, 22), ka, stroke=8))
            elif kind == "dbrack":
                c.drawRRect(rrect(-w / 2, -h / 2, w / 2, h / 2, 20), paint((34, 36, 40), ka))
                c.drawRRect(rrect(-w / 2, -h / 2, w / 2, h / 2, 20), lp)
                for yy in np.linspace(-h / 2 + 80, h / 2 - 80, 9):
                    for sx in (-1, 1):
                        c.drawCircle(sx * w * 0.24, yy, 34, paint((96, 100, 108), ka))
            elif kind == "mat":
                dp = paint(line, 0.7 * ka, stroke=12)
                dp.setPathEffect(skia.DashPathEffect.Make([60, 40], 0))
                c.drawRRect(rrect(-w / 2, -h / 2, w / 2, h / 2, 26), dp)
            c.restore()


class Crowd(Item):
    """7,182 dots, one per member (a grid of exactly cols x rows), inside the floor plan. They flood in from the
    door at t_flood (nearest first) in red; at t_drain they leave (a few at a time), and a handful stay, turn
    yellow and keep coming and going. An illustration (labelled as such in the scene), not a measurement."""
    z = 30

    def __init__(self, rect, door, t_flood, t_drain, cols, rows, stay=90, seed=7, r=12):
        super().__init__(t_flood, None, None, False)
        x0, y0, x1, y1 = rect
        self.n = cols * rows
        rng = np.random.default_rng(seed)
        gx = np.linspace(x0 + 70, x1 - 70, cols)
        gy = np.linspace(y0 + 70, y1 - 70, rows)
        X, Y = np.meshgrid(gx, gy)
        px, py = (gx[1] - gx[0]), (gy[1] - gy[0])
        self.X = X.ravel() + rng.uniform(-0.28, 0.28, self.n) * px
        self.Y = Y.ravel() + rng.uniform(-0.28, 0.28, self.n) * py
        d = np.hypot(self.X - door[0], self.Y - door[1])
        self.arr = t_flood + 0.85 * (d / d.max()) ** 0.85 + rng.uniform(0, 0.05, self.n)
        self.leave = t_drain + 0.05 + 0.6 * rng.random(self.n) ** 1.3
        self.stay = np.zeros(self.n, bool)
        self.stay[rng.choice(self.n, stay, replace=False)] = True
        self.per = rng.uniform(2.2, 4.0, self.n)
        self.ph = rng.uniform(0, 1, self.n)
        self.t_drain, self.r = t_drain, r
        self.rect = skia.Rect.MakeLTRB(x0 - 50, y0 - 50, x1 + 50, y1 + 50)

    def bounds(self, res):
        return self.rect

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        t_y = self.t_drain + 0.25                               # when the stayers turn yellow
        crowd = (t >= self.arr) & ((t < self.leave) | (self.stay & (t < t_y)))
        if crowd.any():
            pts = [skia.Point(float(x), float(y)) for x, y in zip(self.X[crowd], self.Y[crowd])]
            p = paint(RED, 0.92 * a, stroke=2 * self.r)
            c.drawPoints(skia.Canvas.kPoints_PointMode, pts, p)
        if t >= t_y:
            ph = ((t - t_y) / self.per + self.ph) % 1.0
            k = np.clip(np.minimum(ph, 0.72 - ph) / 0.06, 0, 1)          # each stayer fades out and back in on its own beat
            k = np.where(t < t_y + 0.6, 1.0, k) * self.stay
            for lo, hi, lvl in ((0.66, 1.01, 1.0), (0.33, 0.66, 0.6), (0.02, 0.33, 0.3)):
                sel = (k > lo) & (k <= hi)
                if not sel.any():
                    continue
                pts = [skia.Point(float(x), float(y)) for x, y in zip(self.X[sel], self.Y[sel])]
                c.drawPoints(skia.Canvas.kPoints_PointMode, pts, paint(YEL, 0.28 * lvl * a, stroke=5.0 * self.r, blur=self.r * 1.2))
                c.drawPoints(skia.Canvas.kPoints_PointMode, pts, paint(YEL, lvl * a, stroke=2.6 * self.r))


class Plate(Item):
    """A weight plate seen from above, dropped onto the floor on its word: black rubber with a coloured rim stripe,
    two pressed rings, a steel hub, the value embossed in the upper face and the label below the hub. A puff of
    chalk dust and a thud as it lands. Radius r is the chart: AREA = value (the scene sets r)."""
    z = 40

    def __init__(self, x, y, r, t_in, rim, value, label, sub=None, rot=0.0, fall=0.26):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.r, self.rim, self.value, self.label, self.sub, self.rot = x, y, r, rim, value, label, sub, rot
        self.fall = fall
        self.t_land = t_in + fall

    def cues(self):
        return [("whoosh", self.t_in - 0.05, 0.18, {}), ("impact", self.t_land, 0.62, {})]

    def shakes(self):
        return [(self.t_land, 22, 0.38)]

    def bounds(self, res):
        R = self.r * 1.5
        return skia.Rect.MakeLTRB(self.x - R, self.y - R, self.x + R, self.y + R)

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        a = ramp(t, self.t_in, 0.07) * self.fade(t)
        u = ramp(t, self.t_in, self.fall)
        s = 1 + 0.38 * (1 - u * u)                                # falls toward the floor (accelerating)
        b = ramp(t, self.t_land, 0.25)
        if 0 < b < 1:
            s *= 1 - 0.03 * math.sin(math.pi * b)
        r = self.r
        lift = (s - 1) / 0.38
        # chalk-dust puff on landing
        if 0 < b < 1:
            pr = r * (1.02 + 0.35 * ease_out_cubic(b))
            c.drawCircle(self.x, self.y, pr, paint((235, 235, 228), 0.22 * (1 - b) * a, stroke=r * 0.18, blur=r * 0.12))
        c.save(); c.translate(self.x + r * 0.05 * (1 + 4 * lift), self.y + r * 0.08 * (1 + 4 * lift))
        c.drawCircle(0, 0, r * s, paint((0, 0, 0), 0.6 * a * (1 - 0.5 * lift), blur=r * (0.05 + 0.25 * lift)))
        c.restore()
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot); c.scale(s, s)
        g = skia.GradientShader.MakeRadial(skia.Point(-0.3 * r, -0.35 * r), 1.4 * r,
                                           [skia.Color(62, 63, 68, int(255 * a)), skia.Color(30, 30, 33, int(255 * a)),
                                            skia.Color(20, 20, 22, int(255 * a))], [0.0, 0.6, 1.0])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g)
        c.drawCircle(0, 0, r, gp)
        c.drawCircle(0, 0, r * 0.905, paint(self.rim, 0.92 * a, stroke=r * 0.075))       # rim stripe
        c.drawCircle(0, 0, r * 0.995, paint((10, 10, 11), a, stroke=r * 0.012))
        for rr in (0.80, 0.36):                                                          # pressed rings
            c.drawCircle(0, 0, rr * r, paint((0, 0, 0), 0.45 * a, stroke=r * 0.012))
            c.drawCircle(-r * 0.004, -r * 0.006, rr * r, paint((110, 112, 118), 0.25 * a, stroke=r * 0.006))
        hg = skia.GradientShader.MakeLinear([skia.Point(-0.2 * r, -0.2 * r), skia.Point(0.2 * r, 0.2 * r)],
                                            [skia.Color(214, 218, 224, int(255 * a)), skia.Color(112, 116, 124, int(255 * a))])
        hp = skia.Paint(AntiAlias=True); hp.setShader(hg)
        c.drawCircle(0, 0, 0.2 * r, hp)
        c.drawCircle(0, 0, 0.105 * r, paint((12, 12, 13), a))
        vs = min(0.42 * r, fit(res, self.value, 1.25 * r, "paint", 0.01))
        dtext(c, res, self.value, 0, -0.33 * r, vs, "paint", paint((242, 240, 232), 0.96 * a), 0.01, "center")
        ls = min(0.16 * r, fit(res, self.label, 1.15 * r, "cond", 0.06))
        dtext(c, res, self.label, 0, 0.52 * r, ls, "cond", paint(self.rim, a), 0.06, "center")
        if self.sub:
            ss = min(0.095 * r, fit(res, self.sub, 1.0 * r, "cond", 0.06))
            dtext(c, res, self.sub, 0, 0.52 * r + ls * 0.95, ss, "cond", paint((200, 200, 204), 0.9 * a), 0.06, "center")
        c.restore()


class Spot(Item):
    """A dashed ring painted on the floor where a plate will land (the plate covers it)."""
    z = 18

    def __init__(self, x, y, r, t_in):
        super().__init__(t_in, None, None, False)
        self.x, self.y, self.r = x, y, r

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.r - 100, self.y - self.r - 100, self.x + self.r + 100, self.y + self.r + 100)

    def draw(self, c, res, t):
        a = ramp(t, self.t_in, 0.35) * self.fade(t)
        if a <= 0:
            return
        u = ease_out_cubic(ramp(t, self.t_in, 0.5))
        p = paint(PAINT, 0.45 * a, stroke=26)
        p.setPathEffect(skia.DashPathEffect.Make([110, 80], 360 * u))
        c.drawCircle(self.x, self.y, self.r * (0.92 + 0.08 * u), p)
        c.drawCircle(self.x, self.y, 0.11 * self.r, paint(PAINT, 0.3 * a, stroke=14))


class Clipboard(Item):
    """A hardboard clipboard lying on the floor. part='board' (under the page) or 'clip' (the steel clip, over it).
    Drops in like a print."""

    def __init__(self, x, y, w, h, t_in, rot=0.0, part="board"):
        super().__init__(t_in, None, 11 if part == "board" else 13, part == "board")
        self.x, self.y, self.w, self.h, self.rot, self.part = x, y, w, h, rot, part

    def cues(self):
        return [("drop", self.t_in, 0.5, {})]

    def bounds(self, res):
        R = max(self.w, self.h) * 0.8 + 300
        return skia.Rect.MakeLTRB(self.x - R, self.y - R, self.x + R, self.y + R)

    def draw(self, c, res, t):
        s, a, lift = drop_anim(t, self.t_in)
        a *= self.fade(t)
        if a <= 0:
            return
        W, H = self.w, self.h
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot + 3 * lift); c.scale(s, s)
        if self.part == "board":
            off = 22 + 70 * lift
            c.drawRRect(rrect(-W / 2 + off * 0.4, -H / 2 + off, W / 2 + off * 0.4, H / 2 + off, 70), paint((0, 0, 0), 0.6 * a, blur=30 + 50 * lift))
            c.drawRRect(rrect(-W / 2, -H / 2, W / 2, H / 2, 70), paint((118, 82, 50), a))
            for i in range(26):
                yy = -H / 2 + H * (i + 0.5) / 26
                c.drawLine(-W / 2 + 30, yy, W / 2 - 30, yy + 8 * math.sin(i), paint((90, 60, 36), 0.25 * a, stroke=6))
            c.drawRRect(rrect(-W / 2, -H / 2, W / 2, H / 2, 70), paint((70, 46, 26), a, stroke=12))
        else:
            cw, chh = W * 0.34, 300
            y0 = -H / 2 + 40
            c.save(); c.translate(14, 30)
            c.drawRRect(rrect(-cw / 2, y0, cw / 2, y0 + chh, 50), paint((0, 0, 0), 0.5 * a, blur=26)); c.restore()
            g = skia.GradientShader.MakeLinear([skia.Point(0, y0), skia.Point(0, y0 + chh)],
                                               [skia.Color(226, 230, 236, int(255 * a)), skia.Color(120, 124, 132, int(255 * a))])
            gp = skia.Paint(AntiAlias=True); gp.setShader(g)
            c.drawRRect(rrect(-cw / 2, y0, cw / 2, y0 + chh, 50), gp)
            c.drawRRect(rrect(-cw / 2, y0, cw / 2, y0 + chh, 50), paint((80, 84, 90), a, stroke=8))
            for sx in (-1, 1):
                c.drawCircle(sx * cw * 0.36, y0 + chh * 0.55, 30, paint((90, 94, 100), a))
            c.drawRRect(rrect(-cw * 0.22, y0 - 70, cw * 0.22, y0 + 40, 40), paint((150, 154, 160), a, stroke=26))
        c.restore()


# ================================================================== the film
def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    BOARD.make()                                                   # assets/prep/rubber.png, turf.png, dust.png (once)
    look = dict(LOOKS["charcoal"], board="rubber.png", bg=BG, grade=(1.0, 1.0, 1.02), dim=DIM, glow=0.24, vignette=0.62,
                grain=0.022, curve=0.22)
    film = Film(dur, fps=30, look=look)
    S = kit.use_look("charcoal")
    kit._cur.update(ink=PAINT, mute=MUTE, accent=YEL, good=GRN, bad=RED, on_accent=NAVY, dim=DIM)
    film.fade_in, film.fade_out = 0.0, 0.0                         # the last frame IS the first frame: no dip to black
    film.room_tone = [[0, dur]]
    add, cue = film.add, film.cue
    cam = Cam(film, "short")
    res = doc.res()
    add(CaptionBand(film))
    SAFE_W, SAFE_H = cam.F["safe_w"], cam.F["safe_h"]

    def tw(text, size, font="cond", track=0.04):
        return text_width(res, text, size, font, track)

    def blk(t, x, y0, y1, k=1.0, rot=0.0, strength=0.32, light=None, w=CW + 400, zmax=0.95, radius=None, ax=None):
        """Frame the block y0..y1 (width w, centred on x) in the safe box (zoom capped at zmax, times k)."""
        z = min(zmax, cam.fit(w, y1 - y0, 0.95)) * k
        cy = (y0 + y1) / 2
        cam(t, x, cy, z, rot, radius=radius or 0.45 * FH / z, strength=strength, light=light or (x, cy),
            at=SAFE_H / 2, ax=SAFE_W / 2 if ax is None else ax)
        return z

    def hold(t):
        """Repeat the latest camera and spotlight key at t: a dead hold, so the spline cannot start drifting toward the
        next cluster before the move (the engine's monotone spline keeps moving through keys on a run)."""
        ck = max(film.cam_keys, key=lambda k: k[0]); film.cam(t, *ck[1:])
        fk = max(film.focus_keys, key=lambda k: k[0]); film.focus(t, *fk[1:])

    def note(text, x, y, t, size=190, rgb=MUTE, **k):
        return add(Txt(text, x, y, size, t, rgb=rgb, track=k.pop("track", 0.07), max_w=k.pop("max_w", CW), **k))

    # ============================================================ the floor itself
    TURF = (-820, -10500, 820, 15500)
    add(Turf(*TURF))
    for (gx, gy) in ((XL, -600), (XL, 5200), (XL, 9900), (XR, 9800), (XR, 4200), (XR, -900), (XL, -5800), (0, 2000)):
        add(Glow(gx, gy, 3300, a=0.065))
    add(Prop("sled", 0, 10400, 1.0, 0))
    add(Prop("kb", -200, -5200, 0.9, 0)); add(Prop("kb", 260, -4500, 0.75, 30))
    add(Prop("db", 0, 4300, 0.85, 82))
    add(Prop("db", 4900, 6400, 0.8, 64))
    add(Prop("kb", -4950, 11800, 0.8, 0))

    # ============================================================ A  HOOK (frame 0): line 1
    A0 = -2750
    add(Txt("PLANET FITNESS  ·  AVERAGE PER CLUB, END OF 2025", XL, A0 + 190, 205, -3.0, rgb=MUTE, track=0.08, max_w=CW))
    S7 = min(1750, fit(res, F.PER_CLUB_TXT, 3000, "paint", 0.02))
    y7 = A0 + 190 + 170 + cap_h(res, "paint", S7)
    add(Paint(F.PER_CLUB_TXT, XL, y7, S7, -3.0, rgb=YEL, glow=0.18, sound=False))
    SQ = min(760, fit(res, "MEMBERS IN", CW, "paint", 0.02))
    qch = cap_h(res, "paint", SQ)
    yq1 = y7 + 250 + qch
    yq2 = yq1 + 0.3 * SQ + qch
    add(Paint("MEMBERS IN", XL, yq1, SQ, -3.0, sound=False))
    add(Paint("ONE GYM?", XL, yq2, SQ, -3.0, sound=False))
    pw = 3050
    m01 = doc.meta["P01"]
    ph = pw * m01["h"] / m01["w"]
    pcy = yq2 + 300 + ph / 2 + 60
    add(Print("P01", XL, pcy, pw, rot=-1.0, t_in=-3.0, pin=False, sfx=False))
    for (fx, fy, rt) in ((-0.5, -0.5, -38), (0.5, -0.5, 38), (0.5, 0.5, -36)):
        add(Tape(XL + fx * pw, pcy + fy * ph, 640, 170, rot=rt - 1.0, t_in=-3.0, seed=int(fx * 10 + fy * 7 + 20), sound=False))
    A1 = pcy + ph / 2 + 80
    # a chalk ring round the number on 'fit' (gone again before the loop, so frame 0 and the last frame match)
    t_fit = W(1, "fit") - 0.08
    w7 = tw(F.PER_CLUB_TXT, S7, "paint", 0.02)
    add(ChalkPath(chalk_ring(XL, y7 - cap_h(res, "paint", S7) / 2, w7 / 2 + 300, cap_h(res, "paint", S7) / 2 + 230, seed=11),
                  t_fit, dur=0.45, width=34, t_out=L(4)))
    add(Corners(XL - CW / 2 - 150, A0 - 60, XL + CW / 2 + 150, A1 + 40))

    def a_key(t):
        return blk(t, XL, A0 - 40, A1, rot=-0.3, zmax=0.95)

    zA = a_key(0.0)
    blk(W(1, "How") - 0.2, XL, A0 - 40, A1, k=1.025, rot=-0.15)
    blk(E(1) - 0.2, XL, A0 - 40, A1, k=1.04, rot=0.0, light=(XL, y7 + 600))
    hold(E(1) - 0.1)

    # ============================================================ B  20.8M ÷ 2,896 = 7,182 EACH: line 2
    B0 = A1 + 650
    BX0 = XL - CW / 2
    rows = [("20.8M", "MEMBERS", PAINT, W(2, "Twenty") - 0.06),
            ("÷ " + F.CLUBS_TXT, "CLUBS", PAINT, W(2, "twenty-nine") - 0.06),
            ("= " + F.PER_CLUB_TXT, "EACH", YEL, E(2) - 0.4)]
    assert rows[0][0] == F.MEMBERS_TXT
    BS = min(900, min(fit(res, r[0], CW - tw(r[1], 330, "cond", 0.06) - 160, "paint", 0.02) for r in rows))
    bch = cap_h(res, "paint", BS)
    yb = B0
    b_rows = []
    for i, (num, word, rgb, tt) in enumerate(rows):
        yb += bch + (520 if i == 2 else 300)
        add(Paint(num, BX0, yb, BS, tt, rgb=rgb, align="left", whole=True, hit=0.4 if i == 2 else 0.25,
                  glow=0.16 if rgb == YEL else 0.0))
        add(Txt(word, BX0 + tw(num, BS, "paint", 0.02) + 150, yb, 330, tt + 0.12, rgb=PAINT if i < 2 else YEL,
                align="left", track=0.06))
        b_rows.append(yb)
    rule_y = b_rows[1] + 260
    add(ChalkPath(chalk_line(BX0 - 40, rule_y, BX0 + CW + 40, rule_y + 20, seed=3), E(2) - 0.75, dur=0.3, width=34))
    B1 = b_rows[2] + 340
    note("PLANET FITNESS FORM 10-K FOR 2025  ·  END OF 2025", XL, B1, W(2, "clubs"), size=195)
    add(Flash(XL, b_rows[2] - bch / 2, 1900, E(2) - 0.4, a=0.22))
    add(Corners(XL - CW / 2 - 150, B0 + 40, XL + CW / 2 + 150, B1 + 160))
    blk(L(2) + 0.25, XL, B0 - 100, b_rows[0] + 900, rot=0.35, zmax=1.0, light=(XL, b_rows[0] - bch / 2))
    blk(W(2, "million"), XL, B0 - 100, b_rows[0] + 900, k=1.02, rot=0.3, zmax=1.0, light=(XL, b_rows[0] - bch / 2))
    blk(W(2, "twenty-nine") + 0.15, XL, B0, b_rows[1] + 700, rot=0.2, zmax=1.0, light=(XL, b_rows[1] - bch / 2))
    blk(E(2) - 0.3, XL, B0 + 40, B1 + 100, rot=0.05, light=(XL, b_rows[2]))
    blk(E(2) + 0.05, XL, B0 + 40, B1 + 100, k=1.02, rot=0.0, light=(XL, b_rows[2]))
    hold(E(2) + 0.1)

    # ============================================================ C  20,000 SQ FT; the flood; never all at once: lines 3-4
    C0 = B1 + 700
    t3 = L(3)
    SS = min(980, fit(res, F.SQFT_TXT + " SQ FT", CW, "paint", 0.02))
    ysq = C0 + cap_h(res, "paint", SS)
    add(Paint(F.SQFT_TXT + " SQ FT", XL, ysq, SS, W(3, "twenty") - 0.06, rgb=YEL, whole=True, hit=0.35, glow=0.16))
    add(Txt("A TYPICAL PLANET FITNESS CLUB, PER ITS 10-K", XL, ysq + 300, 215, W(3, "typically") - 0.1, rgb=PAINT, track=0.07,
            max_w=CW))
    PW_, PH_ = 3400, 2400
    pcy_c = ysq + 300 + 260 + PH_ / 2
    plan = add(FloorPlan(XL, pcy_c, PW_, PH_, t3 + 0.02))
    px0, py0, px1, py1 = plan.rect
    t_flood = W(3, "feet") + 0.2
    t_never = W(4, "never") - 0.02
    cols, nrows = 114, 63
    assert cols * nrows == round(F.per_club)                     # one dot per member of the average club
    add(Crowd(plan.rect, (XL, py1 + 60), t_flood, t_never, cols, nrows, stay=90))
    film.cue("whoosh", t_flood, 0.3)
    film.cue("slide", t_never + 0.05, 0.35)
    lab_y = py1 + 330 + 300
    q = add(ChalkText("ALL " + F.PER_CLUB_TXT + " AT ONCE?", XL, lab_y, 430, t_flood + 0.15, max_w=CW - 200, dur=0.55))
    qw = q.width(res)
    add(ChalkPath(chalk_line(XL - qw / 2 - 60, lab_y - 130, XL + qw / 2 + 60, lab_y - 170, seed=9), t_never, dur=0.22, width=30,
                  cue="snip"))
    add(Tape(XL + 120, lab_y + 330, 2500, 250, rot=-2.0, t_in=t_never + 0.45, text="A FRACTION AT A TIME", rgb=YTAPE, ink=NAVY,
             seed=4))
    note("1 DOT = 1 MEMBER OF AN AVERAGE CLUB  ·  ILLUSTRATION", XL, lab_y + 700, t_flood + 0.3, size=175)
    C1 = lab_y + 760
    add(Corners(XL - CW / 2 - 150, C0 - 120, XL + CW / 2 + 150, C1 + 80))
    blk(t3 + 0.3, XL, C0 - 100, py1 + 60, rot=-0.25, zmax=0.92)
    blk(W(3, "twenty") + 0.2, XL, C0 - 100, py1 + 60, k=1.02, rot=-0.15, light=(XL, ysq))
    blk(L(4) + 0.05, XL, C0 - 100, C1 - 150, rot=0.0, zmax=0.92, light=(XL, pcy_c))
    blk(t_never + 0.15, XL, C0 - 100, C1 - 150, k=1.02, rot=0.15, light=(XL, pcy_c + 300))
    blk(E(4) - 0.05, XL, C0 - 100, C1 - 150, k=1.04, rot=0.25, light=(XL, pcy_c + 500))
    hold(E(4) + 0.02)

    # ============================================================ D  2025 REVENUE: three plates: lines 5-7
    D0 = C0 - 200                                                  # the same row as C: a level whip across the turf
    hs = min(700, fit(res, "2025 REVENUE", CW, "paint", 0.02))
    yh = D0 + cap_h(res, "paint", hs)
    add(Paint("2025 REVENUE", XR, yh, hs, L(5) - 0.05))
    add(Txt("PLANET FITNESS  ·  TOTAL " + F.REV_TOTAL_TXT, XR, yh + 290, 225, L(5) + 0.25, rgb=PAINT, track=0.07, max_w=CW))
    add(Txt("EACH PLATE'S AREA IS ITS REVENUE  ·  FORM 10-K FOR 2025", XR, yh + 520, 165, L(5) + 0.45, rgb=MUTE, track=0.07,
            max_w=CW))
    R1 = 1080
    rad = {k: R1 * F.PLATE_R[k] for k in F.PLATE_ORDER}
    p1 = (XR - 640, yh + 700 + rad["own_clubs"])
    p2 = (XR + 700, p1[1] + 1720)
    p3 = (XR - 740, p2[1] + 1540)
    assert math.dist(p1, p2) > rad["own_clubs"] + rad["franchise"] + 60
    assert math.dist(p2, p3) > rad["franchise"] + rad["equipment"] + 60
    t_p1 = W(5, "dues") - 0.3
    for (pp, kk, tt_) in ((p1, "own_clubs", L(5) + 0.15), (p2, "franchise", L(5) + 0.3), (p3, "equipment", L(5) + 0.45)):
        add(Spot(*pp, rad[kk] + 40, tt_))                          # where each plate will land, painted on the floor
    spots = film.items[-3:]
    t_p2 = W(6, "royalties") - 0.24
    t_p3 = W(7, "equipment") - 0.22
    for sp, tl in zip(spots, (t_p1, t_p2, t_p3)):
        sp.t_out = tl + 0.2                                        # the ring goes once its plate covers it
    add(Plate(*p1, rad["own_clubs"], t_p1, GOLDR, F.REV_TXT["own_clubs"], "OWN CLUBS", "DUES AND FEES", rot=-3))
    add(Plate(*p2, rad["franchise"], t_p2, GRN, F.REV_TXT["franchise"], "FRANCHISE", "ROYALTIES AND FEES", rot=4))
    add(Plate(*p3, rad["equipment"], t_p3, BLU, F.REV_TXT["equipment"], "EQUIPMENT", "SOLD TO FRANCHISEES", rot=-2))
    # chalk notes beside the plates
    n1x = p1[0] + rad["own_clubs"] + 640
    add(ChalkText(F.CORP_TXT, n1x, p1[1] - 140, 520, W(5, "own") - 0.08, dur=0.3))
    add(ChalkText("OWN CLUBS", n1x, p1[1] + 170, 220, W(5, "own") + 0.1, dur=0.35))
    n2x = p2[0] - rad["franchise"] - 760
    add(ChalkText(F.FRAN_TXT, n2x, p2[1] - 60, 440, W(6, "franchise") - 0.08, dur=0.35))
    add(ChalkText("FRANCHISED", n2x, p2[1] + 210, 220, W(6, "franchise") + 0.12, dur=0.35))
    add(ChalkText("CLUBS", n2x, p2[1] + 430, 220, W(6, "owners") - 0.05, dur=0.25))
    t_rep = W(7, "replace") - 0.12
    add(ChalkPath(chalk_ring(*p3, rad["equipment"] + 110, rad["equipment"] + 110, a0=-math.pi / 2 - 0.3, turns=0.75, seed=13,
                             n=70), t_rep, dur=0.55, width=30, head=130))
    n3x = p3[0] + rad["equipment"] + 970
    add(ChalkText("REPLACED", n3x, p3[1] - 60, 260, t_rep + 0.15, dur=0.3))
    add(ChalkText("ABOUT EVERY", n3x, p3[1] + 220, 220, t_rep + 0.3, dur=0.3))
    add(ChalkText(F.REPLACE_TXT.replace("EVERY ", ""), n3x, p3[1] + 520, 280, t_rep + 0.45, dur=0.3))
    D1 = p3[1] + rad["equipment"] + 120
    add(Corners(XR - CW / 2 - 150, D0 - 120, XR + CW / 2 + 150, D1 + 60))
    # camera: whip right across the turf; header; each plate lands on its word; pull back over all three
    t_wD = E(4) + 0.05
    blk(L(5) + 0.3, XR, D0 - 100, p1[1] + rad["own_clubs"] + 100, rot=0.3, zmax=0.95)
    blk(t_p1 + 0.35, XR, D0 - 100, p1[1] + rad["own_clubs"] + 100, k=1.03, rot=0.2, light=p1)
    blk(W(5, "own") + 0.1, XR, D0 + 300, p1[1] + rad["own_clubs"] + 300, k=1.05, rot=0.1, light=(p1[0] + 600, p1[1]))
    blk(L(6) + 0.12, XR, p1[1] - rad["own_clubs"] + 200, p2[1] + rad["franchise"] + 120, rot=-0.2, light=p2, zmax=0.9)
    blk(E(6) - 0.1, XR, p1[1] - rad["own_clubs"] + 200, p2[1] + rad["franchise"] + 120, k=1.03, rot=-0.3, light=(p2[0] - 600, p2[1]))
    blk(L(7) + 0.15, XR, p2[1] - rad["franchise"] + 100, D1, rot=0.2, light=p3, zmax=0.9)
    zD = blk(W(7, "buy") - 0.05, XR, D0 - 100, D1 + 100, rot=0.1, strength=0.2)
    blk(E(7) + 0.05, XR, D0 - 100, D1 + 100, k=1.02, rot=0.0, strength=0.2, light=(p3[0] + 600, p3[1]))
    hold(E(7) + 0.12)
    _ = t_wD

    # ============================================================ E1  THE STUDY on a clipboard: line 8 (and 11)
    CBW, CBH = 3000, 3900
    E1y = -1700
    t_cb = W(8, "go") - 0.12
    add(Clipboard(XR, E1y, CBW, CBH, t_cb, rot=1.2, part="board"))
    add(Clipboard(XR, E1y, CBW, CBH, t_cb, rot=1.2, part="clip"))
    PDW, PDH = 2660, 3360
    hdr = (("AMERICAN ECONOMIC REVIEW  ·  VOL. 96, NO. 3  ·  2006", 58, "mono"),
           (F.PAPER_TITLE, 182, "serifb"),
           ("By Stefano DellaVigna and Ulrike Malmendier", 84, "serif"))
    page = add(PaperDoc(XR, E1y + 150, PDW, PDH, rot=1.2, t_in=t_cb, header=hdr, rows=15, sentence=F.PAPER_SENTENCE,
                        sentence_row=5, sentence_size=96, row_start=0.27, pin=False, sfx=False))
    E1_top, E1_bot = E1y - CBH / 2, E1y + CBH / 2
    t_three = W(8, "three") - 0.06
    tg1 = E1_bot + 420
    add(ChalkText(F.STUDY_TXT + "  ·  3 U.S. HEALTH CLUBS", XR, tg1, 300, W(8, "tracked") - 0.06, max_w=CW, dur=0.45))
    add(ChalkText("1997-2001", XR, tg1 + 360, 300, t_three, dur=0.25))
    add(Tape(XR + 520, E1y + 1300, 2100, 270, rot=-8, t_in=W(8, "pricey") - 0.05, text="NOT PLANET FITNESS", rgb=RTAPE,
             ink=(252, 246, 240), seed=6))
    note("DELLAVIGNA & MALMENDIER, AMERICAN ECONOMIC REVIEW, 2006  ·  PAGE RECREATED", XR, tg1 + 640, t_three + 0.2, size=150)
    E1_end = tg1 + 700
    add(Corners(XR - CW / 2 - 150, E1_top - 120, XR + CW / 2 + 150, E1_end + 60))
    cue("riser", L(8) - 1.05, 0.32, dur=1.0)
    blk(t_cb + 0.25, XR, E1_top - 60, E1_bot + 150, rot=-0.3, zmax=0.95)
    ty_title = E1y + 150 - 1112                                    # the page title's baseline (PaperDoc header layout)
    cam(W(8, "famous") + 0.05, XR, ty_title + 250, 1.12, 0.3, radius=1700, strength=0.4, light=(XR, ty_title))
    cam(W(8, "tracked"), XR, ty_title + 280, 1.15, 0.45, radius=1700, strength=0.4, light=(XR, ty_title))
    blk(t_three + 0.15, XR, E1_top + 200, E1_end, rot=0.05, zmax=0.95, light=(XR, E1_bot))
    blk(E(8) - 0.05, XR, E1_top + 200, E1_end, k=1.025, rot=0.15, light=(XR + 300, E1_bot - 200))
    hold(E(8) + 0.02)

    # ============================================================ E2  $70+ A MONTH, 4.3 VISITS: line 9
    E2_0 = E1_end + 560
    fs = 560
    y70 = E2_0 + fs * 0.75
    add(ChalkText(F.FEE_TXT + " A MONTH", XR, y70, fs, W(9, "seventy") - 0.1, max_w=CW, dur=0.45))
    add(Txt("ON THE STUDY'S MONTHLY PLANS", XR, y70 + 260, 190, W(9, "month") - 0.1, rgb=MUTE, track=0.07, max_w=CW))
    ty0 = y70 + 560
    tally_h = 900
    tx0 = XR - 1500
    t_four = W(9, "four") - 0.04
    for i in range(4):
        x = tx0 + i * 230
        add(ChalkPath(chalk_line(x, ty0, x + 40, ty0 + tally_h, seed=20 + i), t_four + 0.09 * i, dur=0.12, width=44, cue="tick"))
    x = tx0 + 4 * 230
    stub = tally_h * 0.3                                           # 0.3 of a visit
    t_pt3 = W(9, "three") - 0.06
    add(ChalkPath(chalk_line(x, ty0 + tally_h - stub, x + 14, ty0 + tally_h, seed=25), t_pt3, dur=0.1, width=44, cue="tick",
                  rgb=YEL))
    vs43 = 1100
    add(Paint(F.VISITS_TXT, XR + 750, ty0 + tally_h - 20, vs43, t_pt3, rgb=YEL, whole=True, hit=0.35, glow=0.18))
    add(Txt("VISITS PER MONTH, ON AVERAGE", XR, ty0 + tally_h + 330, 250, W(9, "visits") - 0.08, rgb=PAINT, track=0.06,
            max_w=CW))
    E2_1 = ty0 + tally_h + 400
    blk(L(9) + 0.35, XR, E2_0 - 150, E2_1 + 80, rot=0.3, zmax=0.95)
    blk(t_four + 0.2, XR, E2_0 - 150, E2_1 + 80, k=1.03, rot=0.15, light=(XR, ty0 + 400))
    blk(E(9) - 0.05, XR, E2_0 - 150, E2_1 + 80, k=1.05, rot=0.0, light=(XR + 600, ty0 + 500))
    hold(E(9) + 0.02)

    # ============================================================ E3  $17.27 vs $10: line 10
    E3_0 = E2_1 + 600
    vsz = min(1000, fit(res, F.PPV_TXT, 1800, "paint", 0.01))
    yv = E3_0 + cap_h(res, "paint", vsz)
    lx_, rx_ = XR - 800, XR + 1050
    t17 = W(10, "seventeen") - 0.06
    t10 = W(10, "ten") - 0.06
    add(Paint(F.PPV_TXT, lx_, yv, vsz, t17, rgb=RED, whole=True, hit=0.35, glow=0.12, track=0.01))
    add(Txt("PER VISIT", lx_, yv + 300, 250, t17 + 0.15, rgb=PAINT, track=0.06))
    add(Txt("ON THE MONTHLY PLAN", lx_, yv + 540, 190, t17 + 0.25, rgb=MUTE, track=0.06, max_w=1800))
    l_right = lx_ + tw(F.PPV_TXT, vsz, "paint", 0.01) / 2
    r_left = rx_ - tw(F.PASS_TXT, vsz, "paint", 0.01) / 2
    assert r_left - l_right > 450, (l_right, r_left)
    add(ChalkText("VS", (l_right + r_left) / 2, yv - vsz * 0.3, 330, W(10, "versus") - 0.06, dur=0.2))
    add(Paint(F.PASS_TXT, rx_, yv, vsz, t10, rgb=GRN, whole=True, hit=0.3, glow=0.12, track=0.01))
    add(Txt("PER VISIT", rx_, yv + 300, 250, t10 + 0.12, rgb=PAINT, track=0.06))
    add(Txt("WITH A 10-VISIT PASS", rx_, yv + 540, 190, W(10, "ten-visit") - 0.05, rgb=MUTE, track=0.06, max_w=1350))
    add(Txt("THE STUDY'S AVERAGE, FIRST 6 MONTHS OF MEMBERSHIP", XR, yv + 820, 165, t17 + 0.5, rgb=MUTE, track=0.06,
            max_w=CW))
    E3_1 = yv + 880
    assert E3_1 + 300 < D0 - 100                                   # E3 ends above the revenue header
    blk(L(10) + 0.3, XR, E3_0 - 150, E3_1 + 80, rot=-0.25, zmax=0.95)
    blk(t10 + 0.15, XR, E3_0 - 150, E3_1 + 80, k=1.03, rot=-0.1, light=(XR + 500, yv - 300))
    blk(W(10, "pass") + 0.1, XR, E3_0 - 150, E3_1 + 80, k=1.045, rot=0.0, light=(XR + 500, yv - 300))
    hold(W(10, "pass") + 0.17)

    # ============================================================ E1 again: the paper's own sentence: line 11
    spans = page.phrase_spans(res, "The remaining 80 percent would have saved money")
    t80 = W(11, "Eighty") + 0.0
    tt = t80
    for i, ((sx, sy), sw) in enumerate(spans):
        d = 0.32 if i == 0 else 0.32
        add(PenMark("highlight", sx, sy - 6, sw + 40, 0, tt, dur=d, width=112, rot=1.2, seed=31 + i))
        tt += d
    (ex, ey), ew = page.phrase_pos(res, "80 percent")
    add(PenMark("ellipse", ex, ey - 10, ew + 170, 230, W(11, "saved") - 0.1, dur=0.45, width=14, rot=1.2, rgb=(196, 30, 24), seed=41))
    cue("boom", t80, 0.35)
    (lx0, ly0), _lw = page.line_pos(res, 0)
    hx_, hy_ = XR, ly0 + 150                                       # the middle of the quoted sentence
    zin = 1.28                                                     # the page title (2,450 wide) stays inside the safe box
    cam(L(11) - 0.05, hx_, hy_, zin * 0.97, 0.6, radius=1400, strength=0.42, light=(hx_, hy_))
    cam(W(11, "saved"), hx_, hy_ + 20, zin, 0.8, radius=1400, strength=0.45, light=(hx_, hy_))
    cam(E(11) - 0.05, hx_, hy_ + 40, zin * 1.01, 0.9, radius=1400, strength=0.45, light=(hx_, hy_))
    hold(E(11) + 0.03)

    # ============================================================ F  THE LESSON (column L, above the hook): line 12
    F1 = A0 - 700
    lsz = 600
    t12 = L(12)
    yf3 = F1 - 1000
    yf2 = yf3 - 1150
    yf1 = yf2 - 780
    yf0 = yf1 - 900
    add(Tape(XL - 600, yf0, 1900, 300, rot=-3, t_in=W(12, "lesson") + 0.05, text="THE LESSON", rgb=YTAPE, ink=NAVY, seed=8))
    add(ChalkText("MONTHLY FEE", XL, yf1, lsz, W(12, "monthly") - 0.06, max_w=CW, dur=0.4))
    add(ChalkText("÷ VISITS", XL, yf2, lsz, W(12, "divided") - 0.06, max_w=CW, dur=0.35))
    add(ChalkPath(chalk_line(XL - 1650, yf2 + 230, XL + 1650, yf2 + 210, seed=51), W(12, "visits") + 0.05, dur=0.25, width=36))
    add(ChalkText("= PRICE PER VISIT", XL, yf2 + 230 + 640, 560, W(12, "is") - 0.06, rgb=YEL, max_w=CW, dur=0.45))
    add(ChalkText("YOURS:  $____ ÷ ____ = $____", XL, yf3 + 150, 330, W(12, "price") - 0.05, max_w=CW, dur=0.5, alpha=0.8))
    F0 = yf0 - 260
    add(Corners(XL - CW / 2 - 150, F0 - 100, XL + CW / 2 + 150, yf3 + 360))
    blk(t12 + 0.35, XL, F0, yf3 + 300, rot=-0.3, zmax=0.95)
    blk(W(12, "divided") + 0.1, XL, F0, yf3 + 300, k=1.02, rot=-0.15, light=(XL, yf2))
    blk(E(12) - 0.1, XL, F0, yf3 + 300, k=1.04, rot=0.0, light=(XL, yf2 + 600))
    hold(L(13) + 0.1)

    # ============================================================ the close: tilt down from the lesson onto the opening frame
    t13 = L(13)
    zmid = 0.5
    my = (F0 + A1) / 2
    cam(W(13, "the", nth=1), XL + 200, my, zmid, 0.2, radius=0.9 * FH / zmid, strength=0.1, light=(XL, my), at=SAFE_H / 2,
        ax=0.5)
    t_home = dur - 0.55
    a_key(t_home)
    a_key(dur)
    cue("riser", t13 - 0.1, 0.22, dur=1.0)

    # ============================================================ veils: old clusters sink back while the camera is away
    lift = t13 - 0.15
    pad = 300
    add(Veil(film, XL - CW / 2 - pad, A0 - 200, XL + CW / 2 + pad, A1 + 200, L(2) + 0.15, lift))          # A while away
    add(Veil(film, XL - CW / 2 - pad, B0 - 100, XL + CW / 2 + pad, B1 + 300, L(3) + 0.35, lift))          # B above C
    add(Veil(film, XR - CW / 2 - pad, E1_top - 300, XR + CW / 2 + pad, E1_end + 150, L(9) + 0.35, W(10, "pass") - 0.25, strength=0.97))  # E1 over E2/E3
    add(Veil(film, XR - CW / 2 - pad, E2_0 - 200, XR + CW / 2 + pad, E2_1 + 200, L(10) + 0.4, lift, strength=0.97))      # E2 above E3
    add(Veil(film, XR - CW / 2 - pad, E3_0 - 200, XR + CW / 2 + pad, E3_1 + 200, L(11) + 0.4, lift))      # E3 under E1
    add(Veil(film, XR - CW / 2 - pad, D0 - 300, XR + CW / 2 + 600, D1 + 300, L(8) + 0.1, lift, strength=0.97))         # D under E2 / E3
    return film
