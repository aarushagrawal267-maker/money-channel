"""099 THE 4% RULE: $1 MILLION = $40,000 A YEAR?  Vertical Short (1080x1920) on this film's own board, THE WALNUT
DESK (make_board.py: the top of an old dark walnut desk under a warm lamp). Everything on it belongs to that desk:
BRASS COINS of $10,000 in a walnut counting tray ($1,000,000 = 100 coins), brass rulers engraved in years, a brass
flag at the goal, cream index cards, a red rubber stamp, two photos laid on the wood. Type is cream; the one accent
is BRASS (the rule and its money); green is money that lasted, red is risk.

Remake of 067_four_percent_rule: every number comes from facts.py (the old spec's constants and asserts, re-run,
plus a check of every string shown); script.json fact_notes maps them line by line. Nothing was researched again.

    col L (XL)                                       col R (XR)
    A  HOOK (frame 0): RETIRE ON $1 MILLION?   --->   B  YEAR 1: the 4 coins fly over from the tray ($40,000)
       the tray of 100 coins, 4 glowing                  + INFLATION -> YEAR 2: 4 coins and a sliver ($41,200)
       $40,000 A YEAR                                    |
       ^ (crane back: 25 groups of 4 = $1M, loop)     C  THE GOAL: the couple photo; a brass ruler of years with
    D  1994, BENGEN (Wall Street photo)   <--whip--      30 yearly stacks (+3%/yr example) and a flag at 30
       ruler: the bar runs to 33+; his own words
       on an index card; stamp NO GUARANTEE
       |
    E  MORNINGSTAR: rows of coins  4% $40,000  -->    F  THE RISK: a bar cracked by a crash in the first years
       3.9% $39,000 (30 yrs), 3.5% $35,000 (35 yrs)      breaks off before the goal flag (ILLUSTRATION)

World units are 4K px at zoom 1; a vertical frame at zoom z shows 3840/z x 6827/z. kit.Cam keeps every hero in the
top 70 % / left 88 %; kit.CaptionBand keeps the caption band clean. Every time comes from the voice (kit.Timing:
heard word times). Figures are fixed strings from facts.py (Fig): they appear whole, never rolling.

Items written here: coin() (a brass coin, whole or a fraction of one), Tray (the walnut counting tray: 100 wells,
glowing coins, coins that leave and come back, 2x2 group outlines), FlyCoins (coins flying across the desk), CoinRow,
Ruler (a brass rule engraved in years), YearBars (one brass stack per year), Flag (a brass pennant on a pole),
SpanBar (a bar along a ruler: how long the money lasted; crash= cracks it and lets it break off), QuoteCard (a cream
index card with real words), Bracket, Fig (a fixed figure that pops in), Veil (from 080/093).

The loop: everything the hook gains after frame 0 (the 25 group outlines, x 25 and = $1,000,000) leaves in the
tail, the four flown coins are back in their wells, and the camera ends on the frame-0 key.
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
from kit import Cam, CaptionBand, Tag, Timing, Txt, fit, put  # noqa: E402
from engine import (LOOKS, Film, Item, PenMark, Print, Stamp, clamp, draw_text, ease_in_out,  # noqa: E402
                    ease_out_back, ease_out_cubic, paint, ramp, text_width, tile_image)

# ------------------------------------------------------------------ the look: brass and cream on walnut
CREAM = (244, 233, 212)          # type on the wood
MUTE = (200, 176, 146)           # small print
BRASS = (232, 186, 92)           # the accent (type)
BRASS_HI = (255, 238, 176)
BRASS_MID = (214, 166, 74)
BRASS_DK = (120, 82, 28)
BRASS_INK = (92, 60, 18)         # engraving on brass
GREEN_T = (128, 214, 146)        # money that lasted (type)
GREEN_F = (58, 158, 94)          # (fill)
RED_T = (244, 110, 88)           # risk (type)
RED_F = (196, 58, 44)            # (fill)
STAMP_RED = (226, 64, 50)
CARD = (241, 232, 210)           # index card
CARD_INK = (46, 34, 24)
CARD_RULE = (150, 176, 196)
CARD_MARGIN = (214, 120, 112)
TRAY_HI = (122, 80, 50)          # tray frame (lighter walnut)
TRAY_LO = (70, 44, 27)
TRAY_IN = (34, 21, 13)           # the recess
BG = (20, 12, 8)
DIM = (10, 6, 4)                 # the spotlight darkens the desk to near black

# ------------------------------------------------------------------ the board
XL, XR = -2350, 2350             # column centres
CW = 3500                        # cluster width
FH = kit.FORMATS["short"]["fh"]


def mix(a, b, k):
    return tuple(int(x + (y - x) * k) for x, y in zip(a, b))


def env(t, pulses, up=0.07, down=0.6):
    """0..1 flash envelope: quick rise at each pulse time, slow decay."""
    e = 0.0
    for tp in pulses:
        if t >= tp:
            e = max(e, ramp(t, tp, up) * (1 - ramp(t, tp + up, down)))
    return e


def wedge_path(x, y, r, frac):
    """A pie wedge of `frac` of a circle, clockwise from 12 o'clock."""
    p = skia.Path()
    if frac >= 0.999:
        p.addCircle(x, y, r)
        return p
    p.moveTo(x, y)
    p.arcTo(skia.Rect.MakeLTRB(x - r, y - r, x + r, y + r), -90, 360 * frac, False)
    p.close()
    return p


def coin(c, res, x, y, r, a, frac=1.0, glow=0.0, lift=0.0, ghost=True):
    """A brass coin seen from above (radius r), with an embossed $; frac < 1 draws only that share of it (clockwise
    from 12 o'clock) and a dashed outline where the rest would be. lift raises it off the desk (bigger shadow)."""
    if a <= 0:
        return
    if glow > 0:
        c.drawCircle(x, y, r * 1.28, paint(BRASS_HI, 0.42 * glow * a, blur=r * 0.38))
    sh = 0.06 + 0.3 * lift
    c.save()
    if frac < 0.999:
        c.clipPath(wedge_path(x, y, r * 1.6, frac), skia.ClipOp.kIntersect, True)
    c.drawCircle(x + r * sh, y + r * (0.1 + 0.4 * lift), r * (1.0 + 0.05 * lift), paint((0, 0, 0), (0.55 - 0.2 * lift) * a, blur=r * (0.12 + 0.3 * lift)))
    g = skia.GradientShader.MakeRadial(skia.Point(x - 0.38 * r, y - 0.42 * r), 1.55 * r,
                                       [skia.Color(*BRASS_HI, int(255 * a)), skia.Color(*BRASS_MID, int(255 * a)),
                                        skia.Color(*BRASS_DK, int(255 * a))], [0.0, 0.5, 1.0])
    bp = skia.Paint(AntiAlias=True); bp.setShader(g)
    c.drawCircle(x, y, r, bp)
    c.drawCircle(x, y, r * 0.975, paint((84, 56, 18), 0.8 * a, stroke=r * 0.05))
    c.drawCircle(x, y, r * 0.8, paint(BRASS_DK, 0.55 * a, stroke=r * 0.045))
    c.drawCircle(x - r * 0.012, y - r * 0.02, r * 0.8, paint(BRASS_HI, 0.35 * a, stroke=r * 0.02))
    ds = r * 1.05
    draw_text(c, res, "$", x - r * 0.025, y + ds * 0.35 - r * 0.03, ds, "cond", BRASS_HI, 0.45 * a, 0.0, "center")
    draw_text(c, res, "$", x, y + ds * 0.35, ds, "cond", BRASS_INK, 0.72 * a, 0.0, "center")
    if glow > 0:
        c.drawCircle(x, y, r * 0.99, paint(BRASS_HI, 0.85 * glow * a, stroke=r * 0.09))
    c.restore()
    if frac < 0.999 and ghost:
        gp = paint(MUTE, 0.75 * a, stroke=r * 0.05)
        gp.setPathEffect(skia.DashPathEffect.Make([r * 0.16, r * 0.12], 0))
        p = skia.Path()
        p.arcTo(skia.Rect.MakeLTRB(x - r, y - r, x + r, y + r), -90 + 360 * frac, 360 * (1 - frac), True)
        c.drawPath(p, gp)
        # the cut edges of the coin
        for ang in (-90, -90 + 360 * frac):
            th = math.radians(ang)
            c.drawLine(x, y, x + r * math.cos(th), y + r * math.sin(th), paint(BRASS_DK, 0.9 * a, stroke=r * 0.04))


# ------------------------------------------------------------------ items
class Veil(Item):
    """(from 080/093) Lets an old cluster sink back into the board: the board's own texture drawn over a world
    rectangle (same world-anchored tiles, so the grain carries on unbroken; no dark patch). t_out lifts it."""
    z = 90

    def __init__(self, film, x0, y0, x1, y1, t_in, t_out=None, strength=0.97, dur=0.5):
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


class Fig(Item):
    """A figure (a fixed string from facts.py) that lands whole at t: a pop and a short brass flash, never a rolling
    number. y is the baseline."""
    z = 70

    def __init__(self, text, x, y, size, t_in, rgb=BRASS, align="center", track=0.03, hit=None, t_out=None, pulses=(),
                 flash=True, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.text, self.x, self.y, self.size, self.rgb, self.align, self.track = text, x, y, size, rgb, align, track
        self.hit, self.pulses, self.flash = hit, list(pulses), flash

    def width(self, res):
        return text_width(res, self.text, self.size, "cond", self.track)

    def bounds(self, res):
        w = self.width(res)
        x0 = self.x - w / 2 if self.align == "center" else self.x - w if self.align == "right" else self.x
        return skia.Rect.MakeLTRB(x0 - 300, self.y - self.size * 1.4, x0 + w + 300, self.y + self.size * 0.6)

    def cues(self):
        return [("impact", self.t_in, self.hit, {})] if self.hit and self.t_in > 0 else []

    def draw(self, c, res, t):
        a = (ramp(t, self.t_in, 0.06) if self.t_in > 0 else 1.0) * self.fade(t)
        if a <= 0:
            return
        w = self.width(res)
        x0 = self.x - w / 2 if self.align == "center" else self.x - w if self.align == "right" else self.x
        cx, cy = x0 + w / 2, self.y - self.size * 0.36
        pop = (1 - ease_out_cubic(ramp(t, self.t_in, 0.32))) if self.t_in > 0 else 0.0
        e = max(env(t, self.pulses), pop if self.flash else 0.0)
        s = 1 + 0.16 * pop + 0.08 * env(t, self.pulses)
        if e > 0:
            c.drawRoundRect(skia.Rect.MakeLTRB(x0 - self.size * 0.15, self.y - self.size * 0.82, x0 + w + self.size * 0.15,
                                               self.y + self.size * 0.08), self.size * 0.2, self.size * 0.2,
                            paint(self.rgb, 0.3 * e * a, blur=self.size * 0.25))
        c.save(); c.translate(cx, cy); c.scale(s, s); c.translate(-cx, -cy)
        put(c, res, self.text, self.x, self.y, self.size, mix(self.rgb, (255, 255, 255), 0.35 * e), a, "cond", self.track, self.align)
        c.restore()


class Tray(Item):
    """The walnut counting tray: n x n wells, a brass coin in each. (cx, top) = top centre. glow = the wells whose
    coins glow (a set of (row, col)); pulses flash them. away = (wells, t_go, t_back): those coins are gone between
    (they fly off as FlyCoins). groups = (t_on, t_off): brass outlines pop round every 2 x 2 block in turn (25 groups
    of 4 coins), then leave."""
    z = 20

    def __init__(self, cx, top, n, pitch, d, margin, glow=(), pulses=(), away=None, groups=None, t_in=-2.0, sfx=True):
        super().__init__(t_in, None, None, sfx)
        self.cx, self.top, self.n, self.p, self.d, self.m = cx, top, n, pitch, d, margin
        self.glow, self.pulses, self.away, self.groups = set(glow), list(pulses), away, groups
        self.size = n * pitch + 2 * margin
        self.x0 = cx - self.size / 2

    def xy(self, r, c):
        return self.x0 + self.m + (c + 0.5) * self.p, self.top + self.m + (r + 0.5) * self.p

    def bottom(self):
        return self.top + self.size

    def group_t(self, k):
        t_on = self.groups[0]
        return t_on + 0.7 * k / 24

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x0 - 300, self.top - 300, self.size + 600, self.size + 600)

    def cues(self):
        if not self.groups:
            return []
        return [("tick", self.group_t(k), 0.22, {}) for k in range(0, 25, 2)]

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        s, x0, y0, m = self.size, self.x0, self.top, self.m
        outer = skia.Rect.MakeXYWH(x0, y0, s, s)
        c.drawRoundRect(outer.makeOffset(30, 60), 70, 70, paint((0, 0, 0), 0.6 * a, blur=90))
        g = skia.GradientShader.MakeLinear([skia.Point(x0, y0), skia.Point(x0 + s, y0 + s)],
                                           [skia.Color(*TRAY_HI, int(255 * a)), skia.Color(*TRAY_LO, int(255 * a))])
        bp = skia.Paint(AntiAlias=True); bp.setShader(g)
        c.drawRoundRect(outer, 70, 70, bp)
        # the frame's own grain: the board texture, faint, over the frame
        c.save(); c.clipRRect(skia.RRect.MakeRectXY(outer, 70, 70), skia.ClipOp.kIntersect, True)
        tp = skia.Paint(); tp.setAlphaf(0.35 * a); tp.setBlendMode(skia.BlendMode.kOverlay)
        tile_image(c, res.image("walnut.png", 1024), outer, 1400, tp, clip=False)
        c.restore()
        c.drawRoundRect(outer.makeInset(6, 6), 64, 64, paint((255, 220, 170), 0.18 * a, stroke=10))
        inner = outer.makeInset(m * 0.55, m * 0.55)
        c.drawRoundRect(inner, 40, 40, paint(TRAY_IN, 0.95 * a))
        c.drawRoundRect(inner, 40, 40, paint((0, 0, 0), 0.6 * a, stroke=26, blur=18))
        r = self.d / 2
        ge = env(t, self.pulses)
        for i in range(self.n):
            for j in range(self.n):
                x, y = self.xy(i, j)
                c.drawCircle(x, y, r * 1.06, paint((14, 8, 4), 0.9 * a))
                c.drawCircle(x, y - r * 0.04, r * 1.06, paint((0, 0, 0), 0.5 * a, stroke=r * 0.12, blur=r * 0.1))
                if self.away and (i, j) in self.away[0] and self.away[1] <= t < self.away[2]:
                    continue
                ka = a
                if self.away and (i, j) in self.away[0] and t >= self.away[2]:
                    ka = a * ramp(t, self.away[2], 0.3)
                gl = (0.72 + 0.28 * ge) if (i, j) in self.glow else 0.0
                coin(c, res, x, y, r, ka, glow=gl)
        if self.groups:
            t_on, t_off = self.groups
            for k in range(25):
                gi, gj = divmod(k, 5)
                tk = self.group_t(k)
                ga = ramp(t, tk, 0.12) * (1 - ramp(t, t_off, 0.35)) * a
                if ga <= 0:
                    continue
                xa, ya = self.xy(2 * gi, 2 * gj)
                pad = self.p * 0.5 - 10
                rr = skia.Rect.MakeLTRB(xa - pad, ya - pad, xa + self.p + pad, ya + self.p + pad)
                fl = 1 - ramp(t, tk, 0.4)
                c.drawRoundRect(rr, 36, 36, paint(BRASS_HI, 0.95 * ga, stroke=18))
                if fl > 0:
                    c.drawRoundRect(rr, 36, 36, paint(BRASS_HI, 0.35 * fl * ga, blur=30))


class FlyCoins(Item):
    """Coins flying across the desk: each from (x0, y0, r0) to (x1, y1, r1) on an arc, staggered; after landing they
    stay where they landed (until t_out)."""
    z = 66

    def __init__(self, paths, t0, t1, stagger=0.06, arc=900, t_out=None, sfx=True):
        super().__init__(t0, t_out, None, sfx)
        self.paths, self.t0, self.t1, self.st, self.arc = paths, t0, t1, stagger, arc

    def land_t(self, i):
        return self.t1 + i * self.st

    def bounds(self, res):
        xs = [p[0] for p in self.paths] + [p[3] for p in self.paths]
        ys = [p[1] for p in self.paths] + [p[4] for p in self.paths]
        return skia.Rect.MakeLTRB(min(xs) - 900, min(ys) - self.arc - 900, max(xs) + 900, max(ys) + 900)

    def cues(self):
        return [("tick", self.land_t(i), 0.45, {}) for i in range(len(self.paths))] + [("slide", self.t0, 0.35, {})]

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        for i, (x0, y0, r0, x1, y1, r1) in enumerate(self.paths):
            ta, tb = self.t0 + i * self.st, self.land_t(i)
            u = ease_in_out(clamp((t - ta) / max(1e-6, tb - ta)))
            mx, my = (x0 + x1) / 2, min(y0, y1) - self.arc
            x = (1 - u) ** 2 * x0 + 2 * u * (1 - u) * mx + u * u * x1
            y = (1 - u) ** 2 * y0 + 2 * u * (1 - u) * my + u * u * y1
            r = r0 + (r1 - r0) * u
            lift = math.sin(math.pi * u)
            land = 1 - ramp(t, tb, 0.3)
            coin(c, res, x, y, r * (1 + 0.12 * lift), a, glow=0.55 * lift + 0.6 * land * (t >= tb), lift=lift)


class CoinRow(Item):
    """A row of coins (top view), left to right from x0 at height y: `amount` coins (the last one a fraction, with a
    dashed outline for the missing part), each popping in at its time in `times`."""
    z = 30

    def __init__(self, x0, y, d, pitch, amount, times, t_out=None, glow=0.0, sfx=True):
        super().__init__(min(times), t_out, None, sfx)
        self.x0, self.y, self.d, self.p, self.amount, self.times, self.glow = x0, y, d, pitch, amount, list(times), glow

    def n(self):
        return int(math.ceil(self.amount - 1e-9))

    def cx(self, i):
        return self.x0 + self.d / 2 + i * self.p

    def right(self):
        return self.cx(self.n() - 1) + self.d / 2

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, self.y - self.d, self.right() + 200, self.y + self.d)

    def cues(self):
        return [("tick", ti, 0.4, {}) for ti in self.times[:self.n()] if ti > 0]

    def draw(self, c, res, t):
        a0 = self.fade(t)
        for i in range(self.n()):
            ti = self.times[min(i, len(self.times) - 1)]
            u = ramp(t, ti, 0.18)
            if u <= 0:
                continue
            frac = min(1.0, self.amount - i)
            s = 0.6 + 0.4 * ease_out_back(ramp(t, ti, 0.28), 2.0)
            fl = 1 - ramp(t, ti, 0.45)
            coin(c, res, self.cx(i), self.y, self.d / 2 * s, u * a0, frac=frac, glow=max(self.glow, 0.8 * fl))


class Ruler(Item):
    """A brass rule engraved in years: x0..x0 + w, top y, height h; ticks every year, longer every 5 with the number
    engraved under it. Slides in (wipes on) at t_in."""
    z = 25

    def __init__(self, x0, y, w, h, years, t_in, label_size=170, dur=0.6, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x0, self.y, self.w, self.h, self.years, self.ls, self.dur = x0, y, w, h, years, label_size, dur

    def x(self, year):
        return self.x0 + self.w * year / self.years

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, self.y - 200, self.x0 + self.w + 200, self.y + self.h + 200)

    def cues(self):
        return [("slide", self.t_in, 0.35, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        a = self.fade(t) * (ramp(t, self.t_in, 0.15) if self.t_in > 0 else 1.0)
        if a <= 0:
            return
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)) if self.t_in > 0 else 1.0
        pad = 70
        body = skia.Rect.MakeLTRB(self.x0 - pad, self.y, self.x0 + self.w + pad, self.y + self.h)
        c.save(); c.clipRect(skia.Rect.MakeLTRB(body.left() - 100, body.top() - 100, body.left() + (body.width() + 200) * u, body.bottom() + 160))
        c.drawRoundRect(body.makeOffset(16, 40), 22, 22, paint((0, 0, 0), 0.55 * a, blur=40))
        g = skia.GradientShader.MakeLinear([skia.Point(0, body.top()), skia.Point(0, body.bottom())],
                                           [skia.Color(*BRASS_HI, int(255 * a)), skia.Color(*BRASS_MID, int(255 * a)),
                                            skia.Color(*BRASS_DK, int(255 * a))], [0.0, 0.35, 1.0])
        bp = skia.Paint(AntiAlias=True); bp.setShader(g)
        c.drawRoundRect(body, 22, 22, bp)
        c.drawRoundRect(body, 22, 22, paint((84, 56, 18), 0.8 * a, stroke=8))
        for yr in range(self.years + 1):
            xx = self.x(yr)
            big = yr % 5 == 0
            th = self.h * (0.42 if big else 0.22)
            c.drawLine(xx, self.y + 6, xx, self.y + th, paint(BRASS_INK, 0.95 * a, stroke=12 if big else 7))
            if big:
                draw_text(c, res, str(yr), xx + 3, self.y + self.h - self.h * 0.12 + 3, self.ls, "cond", BRASS_HI, 0.5 * a, 0.02, "center")
                draw_text(c, res, str(yr), xx, self.y + self.h - self.h * 0.12, self.ls, "cond", BRASS_INK, a, 0.02, "center")
        c.restore()


class YearBars(Item):
    """One brass stack per year standing on a ruler (years 1..n, heights in world px), popping up in turn from t0
    to t1."""
    z = 26

    def __init__(self, ruler, heights, t0, t1, width=60, t_out=None, sfx=True):
        super().__init__(t0, t_out, None, sfx)
        self.r, self.hs, self.t0, self.t1, self.wd = ruler, heights, t0, t1, width

    def bar_t(self, i):
        return self.t0 + (self.t1 - self.t0) * i / max(1, len(self.hs) - 1)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.r.x0 - 200, self.r.y - max(self.hs) - 300, self.r.x0 + self.r.w + 200, self.r.y + 100)

    def cues(self):
        return [("tick", self.bar_t(i), 0.18, {}) for i in range(0, len(self.hs), 3)]

    def draw(self, c, res, t):
        a0 = self.fade(t)
        for i, h in enumerate(self.hs):
            ti = self.bar_t(i)
            u = ease_out_back(ramp(t, ti, 0.25), 1.6)
            if u <= 0:
                continue
            x = self.r.x(i + 0.5)
            hh = h * min(1.05, u)
            rr = skia.Rect.MakeLTRB(x - self.wd / 2, self.r.y - hh, x + self.wd / 2, self.r.y - 4)
            a = a0 * ramp(t, ti, 0.1)
            c.drawRect(rr.makeOffset(10, 6), paint((0, 0, 0), 0.45 * a, blur=12))
            g = skia.GradientShader.MakeLinear([skia.Point(rr.left(), 0), skia.Point(rr.right(), 0)],
                                               [skia.Color(*BRASS_HI, int(255 * a)), skia.Color(*BRASS_MID, int(255 * a)),
                                                skia.Color(*BRASS_DK, int(255 * a))], [0.0, 0.45, 1.0])
            bp = skia.Paint(AntiAlias=True); bp.setShader(g)
            c.drawRect(rr, bp)
            k = rr.top() + 34                                  # coin edges: a stack, not a block
            while k < rr.bottom() - 10:
                c.drawLine(rr.left(), k, rr.right(), k, paint(BRASS_DK, 0.6 * a, stroke=5))
                k += 34


class Flag(Item):
    """A brass flag on a pole standing on a ruler at `year`: the pennant points left and carries `text` (two lines
    allowed with |)."""
    z = 34

    def __init__(self, ruler, year, height, text, size, t_in, rgb=BRASS, ink=(48, 30, 10), t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.r, self.year, self.hgt, self.text, self.size, self.rgb, self.ink = ruler, year, height, text, size, rgb, ink

    def bounds(self, res):
        x = self.r.x(self.year)
        return skia.Rect.MakeLTRB(x - 2600, self.r.y - self.hgt - 400, x + 400, self.r.y + 200)

    def cues(self):
        return [("pop", self.t_in, 0.5, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        a = self.fade(t) * (ramp(t, self.t_in, 0.12) if self.t_in > 0 else 1.0)
        if a <= 0:
            return
        u = ease_out_cubic(ramp(t, self.t_in, 0.4)) if self.t_in > 0 else 1.0
        x, yb = self.r.x(self.year), self.r.y
        top = yb - self.hgt * u
        c.drawLine(x + 14, yb, x + 14, top + 20, paint((0, 0, 0), 0.4 * a, stroke=26, blur=10))
        c.drawLine(x, yb + 10, x, top, paint(BRASS_MID, a, stroke=22))
        c.drawLine(x - 5, yb + 10, x - 5, top, paint(BRASS_HI, 0.6 * a, stroke=7))
        c.drawCircle(x, top - 10, 34, paint(BRASS_HI, a))
        lines = self.text.split("|")
        wv = max(text_width(res, ln, self.size, "cond", 0.05) for ln in lines) + self.size * 1.2
        hv = self.size * (1.25 * len(lines) + 0.35)
        k = ease_out_back(ramp(t, self.t_in + 0.15, 0.35), 1.5) if self.t_in > 0 else 1.0
        if k <= 0:
            return
        c.save(); c.translate(x, top); c.scale(k, 1)
        p = skia.Path()
        p.moveTo(0, 0); p.lineTo(-wv, 0); p.lineTo(-wv + self.size * 0.45, hv / 2); p.lineTo(-wv, hv); p.lineTo(0, hv); p.close()
        c.save(); c.translate(14, 26); c.drawPath(p, paint((0, 0, 0), 0.45 * a, blur=20)); c.restore()
        c.drawPath(p, paint(self.rgb, a))
        c.drawPath(p, paint(BRASS_HI, 0.6 * a, stroke=8))
        for i, ln in enumerate(lines):
            draw_text(c, res, ln, -wv / 2 - self.size * 0.05 + self.size * 0.2, self.size * (0.36 + 1.25 * i) + self.size * 0.85,
                      self.size, "cond", self.ink, a, 0.05, "center")
        c.restore()


class SpanBar(Item):
    """A bar along a ruler from year 0 to `year` (its top at y, height h): how long the money lasted. It grows from
    t0 to t1. crash=(t_crack, y_from, y_to, t_break, year_break): a red crack splits the bar between those years at
    t_crack, the bar goes red and breaks off ragged at year_break (fading out towards it) by t_break."""
    z = 28

    def __init__(self, ruler, y, h, year, t0, t1, rgb=GREEN_F, crash=None, t_out=None, sfx=True):
        super().__init__(t0, t_out, None, sfx)
        self.r, self.y, self.h, self.year, self.t0, self.t1, self.rgb, self.crash = ruler, y, h, year, t0, t1, rgb, crash

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.r.x0 - 300, self.y - 600, self.r.x(self.year) + 400, self.y + self.h + 300)

    def cues(self):
        out = [("slide", self.t0, 0.4, {})]
        if self.crash:
            out.append(("impact", self.crash[0], 0.55, {}))
        return out

    def end_year(self, t):
        if self.crash:
            tc, y0, y1, tb, yb = self.crash
            if t <= tc:
                return self.year * ease_in_out(clamp((t - self.t0) / max(1e-6, self.t1 - self.t0)))
            y_at_c = self.year * ease_in_out(clamp((tc - self.t0) / max(1e-6, self.t1 - self.t0)))
            return y_at_c + (yb - y_at_c) * ease_out_cubic(clamp((t - tc) / max(1e-6, tb - tc)))
        return self.year * ease_in_out(clamp((t - self.t0) / max(1e-6, self.t1 - self.t0)))

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t0, 0.1)
        if a <= 0:
            return
        ye = self.end_year(t)
        x0, x1 = self.r.x(0), self.r.x(ye)
        if x1 - x0 < 4:
            return
        rr = skia.Rect.MakeLTRB(x0, self.y, x1, self.y + self.h)
        rgb = self.rgb
        red = 0.0
        if self.crash:
            red = ramp(t, self.crash[0], 0.4)
            rgb = mix(self.rgb, RED_F, red)
        c.drawRoundRect(rr.makeOffset(14, 26), 30, 30, paint((0, 0, 0), 0.5 * a, blur=26))
        if self.crash and red > 0:
            # the broken end: the bar fades out towards its ragged end
            yb = self.crash[4]
            xf = self.r.x(max(0.0, yb - 7))
            g = skia.GradientShader.MakeLinear([skia.Point(xf, 0), skia.Point(self.r.x(yb), 0)],
                                               [skia.Color(*rgb, int(255 * a)), skia.Color(*rgb, int(40 * a))])
            bp = skia.Paint(AntiAlias=True); bp.setShader(g)
        else:
            g = skia.GradientShader.MakeLinear([skia.Point(0, rr.top()), skia.Point(0, rr.bottom())],
                                               [skia.Color(*mix(rgb, (255, 255, 255), 0.25), int(255 * a)),
                                                skia.Color(*kit.shade_of(rgb, 0.7), int(255 * a))])
            bp = skia.Paint(AntiAlias=True); bp.setShader(g)
        if self.crash and red > 0:
            # ragged right end
            p = skia.Path()
            p.moveTo(x0 + 30, self.y); p.lineTo(x1, self.y)
            n = 6
            for k in range(1, n + 1):
                yy = self.y + self.h * k / n
                p.lineTo(x1 - (60 if k % 2 else 0) - 30 * (k % 3), yy)
            p.lineTo(x0 + 30, self.y + self.h); p.quadTo(x0, self.y + self.h, x0, self.y + self.h - 30)
            p.lineTo(x0, self.y + 30); p.quadTo(x0, self.y, x0 + 30, self.y); p.close()
            c.drawPath(p, bp)
        else:
            c.drawRoundRect(rr, 30, 30, bp)
        if self.crash and t >= self.crash[0]:
            tc, y0, y1 = self.crash[:3]
            u = ease_out_cubic(ramp(t, tc, 0.2))
            xa, xb = self.r.x(y0), self.r.x(y1)
            pts = [(xa, self.y - 180), (xa + (xb - xa) * 0.55, self.y + self.h * 0.35), (xa + (xb - xa) * 0.25, self.y + self.h * 0.6),
                   (xb, self.y + self.h + 180)]
            p = skia.Path(); p.moveTo(*pts[0])
            for q in pts[1:]:
                p.lineTo(*q)
            seg = skia.Path()
            from engine import partial_path
            seg = partial_path(p, u)
            c.drawPath(seg, paint((20, 6, 4), 0.9 * a, stroke=60))
            lp = paint(RED_T, a, stroke=30); lp.setStrokeJoin(skia.Paint.kMiter_Join)
            c.drawPath(seg, lp)
            fl = 1 - ramp(t, tc, 0.5)
            if fl > 0:
                c.drawPath(seg, paint(RED_T, 0.5 * fl * a, stroke=120, blur=50))


class QuoteCard(Item):
    """A cream index card (ruled lines, red margin) laid on the desk with real words typed on it, and a small
    attribution line. (x, y) = centre. line_xy(i) gives the baseline start of each quote line."""
    z = 32

    def __init__(self, x, y, w, h, lines, size, attrib, attrib_size, t_in, rot=-0.8, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.w, self.h, self.lines, self.size, self.rot = x, y, w, h, lines, size, rot
        self.attrib, self.asize = attrib, attrib_size
        self.lx = -w / 2 + w * 0.08
        self.ly0 = -h / 2 + h * 0.18 + size

    def line_y(self, i):
        return self.ly0 + i * self.size * 1.32

    def world(self, lx, ly):
        th = math.radians(self.rot)
        return (self.x + lx * math.cos(th) - ly * math.sin(th), self.y + lx * math.sin(th) + ly * math.cos(th))

    def bounds(self, res):
        r = max(self.w, self.h) * 0.6
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def cues(self):
        return [("slide", self.t_in, 0.4, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        a = self.fade(t) * (ramp(t, self.t_in, 0.12) if self.t_in > 0 else 1.0)
        if a <= 0:
            return
        u = ease_out_cubic(ramp(t, self.t_in, 0.4)) if self.t_in > 0 else 1.0
        c.save(); c.translate(self.x + (1 - u) * 500, self.y + (1 - u) * 120); c.rotate(self.rot)
        r = skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, self.w, self.h)
        c.drawRect(r.makeOffset(24, 44), paint((0, 0, 0), 0.6 * a, blur=50))
        c.drawRect(r, paint(CARD, a))
        # ruled lines and the red margin of an index card
        y = -self.h / 2 + self.h * 0.18
        c.drawLine(-self.w / 2, y, self.w / 2, y, paint(CARD_MARGIN, 0.7 * a, stroke=8))
        k = y + self.size * 1.32
        while k < self.h / 2 - 40:
            c.drawLine(-self.w / 2, k + self.size * 0.2, self.w / 2, k + self.size * 0.2, paint(CARD_RULE, 0.45 * a, stroke=5))
            k += self.size * 1.32
        for i, ln in enumerate(self.lines):
            draw_text(c, res, ln, self.lx, self.line_y(i), self.size, "serif", CARD_INK, a, 0.0, "left")
        draw_text(c, res, self.attrib, self.w / 2 - self.w * 0.06, self.h / 2 - self.h * 0.1, self.asize, "cond",
                  (96, 74, 56), a, 0.06, "right")
        c.restore()


class Bracket(Item):
    """A brass leader from (x, y0) down to (x, y1) with a small arrowhead; draws on at t_in."""
    z = 36

    def __init__(self, x, y0, y1, t_in, rgb=BRASS, width=22, t_out=None):
        super().__init__(t_in, t_out, None, False)
        self.x, self.y0, self.y1, self.rgb, self.wd = x, y0, y1, rgb, width

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 200, self.y0 - 100, self.x + 200, self.y1 + 100)

    def draw(self, c, res, t):
        a = self.fade(t) * (ramp(t, self.t_in, 0.1) if self.t_in > 0 else 1.0)
        if a <= 0:
            return
        u = ease_out_cubic(ramp(t, self.t_in, 0.3)) if self.t_in > 0 else 1.0
        yb = self.y0 + (self.y1 - self.y0) * u
        c.drawLine(self.x, self.y0, self.x, yb, paint(self.rgb, a, stroke=self.wd))
        c.drawLine(self.x - 160, self.y0, self.x + 160, self.y0, paint(self.rgb, a, stroke=self.wd))
        if u > 0.9:
            k = 70
            c.drawLine(self.x, yb, self.x - k, yb - k, paint(self.rgb, a, stroke=self.wd))
            c.drawLine(self.x, yb, self.x + k, yb - k, paint(self.rgb, a, stroke=self.wd))


class Dash(Item):
    """A dashed brass marker line (vertical) from y0 to y1, drawn down at t_in."""
    z = 33

    def __init__(self, x, y0, y1, t_in, rgb=BRASS, width=16, t_out=None):
        super().__init__(t_in, t_out, None, False)
        self.x, self.y0, self.y1, self.rgb, self.wd = x, y0, y1, rgb, width

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 100, self.y0 - 100, self.x + 100, self.y1 + 100)

    def draw(self, c, res, t):
        a = self.fade(t) * (ramp(t, self.t_in, 0.1) if self.t_in > 0 else 1.0)
        if a <= 0:
            return
        u = ease_out_cubic(ramp(t, self.t_in, 0.35)) if self.t_in > 0 else 1.0
        p = paint(self.rgb, a, stroke=self.wd)
        p.setPathEffect(skia.DashPathEffect.Make([50, 34], 0))
        c.drawLine(self.x, self.y0, self.x, self.y0 + (self.y1 - self.y0) * u, p)


class Spark(Item):
    """A small falling market line (an illustration, no data): rises a little, then drops hard at t_drop."""
    z = 30

    def __init__(self, x0, y0, w, h, t_in, t_drop, rgb=RED_T, t_out=None):
        super().__init__(t_in, t_out, None, False)
        self.x0, self.y0, self.w, self.h, self.t_drop, self.rgb = x0, y0, w, h, t_drop, rgb
        self.pts = [(0.0, 0.55), (0.12, 0.42), (0.22, 0.5), (0.34, 0.3), (0.44, 0.36), (0.52, 0.22),
                    (0.62, 0.68), (0.7, 0.6), (0.82, 0.92), (0.9, 0.86), (1.0, 1.0)]

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, self.y0 - 200, self.x0 + self.w + 200, self.y0 + self.h + 200)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.1)
        if a <= 0:
            return
        u1 = ease_in_out(ramp(t, self.t_in, max(0.05, self.t_drop - self.t_in)))
        u2 = ease_out_cubic(ramp(t, self.t_drop, 0.35))
        p = skia.Path()
        for i, (fx, fy) in enumerate(self.pts):
            lim = 0.52 * u1 + 0.48 * u2
            if fx > lim + 1e-6:
                pv = self.pts[i - 1]
                k = (lim - pv[0]) / (fx - pv[0])
                fx, fy = lim, pv[1] + (fy - pv[1]) * k
                p.lineTo(self.x0 + fx * self.w, self.y0 + fy * self.h)
                break
            (p.moveTo if i == 0 else p.lineTo)(self.x0 + fx * self.w, self.y0 + fy * self.h)
        col = mix(CREAM, self.rgb, u2)
        c.drawPath(p, paint(col, 0.35 * a, stroke=60, blur=30))
        lp = paint(col, a, stroke=26); lp.setStrokeJoin(skia.Paint.kRound_Join); lp.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawPath(p, lp)


# ------------------------------------------------------------------ the film
def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    BOARD.make()                                                   # assets/prep/walnut.png (once)
    look = dict(LOOKS["wall"], board="walnut.png", bg=BG, grade=(1.03, 1.0, 0.95), dim=DIM, glow=0.16, vignette=0.7,
                grain=0.02, curve=0.22)
    film = Film(dur, fps=30, look=look)
    kit.use_look("wall")
    kit._cur.update(ink=CREAM, mute=MUTE, accent=BRASS, good=GREEN_T, bad=RED_T, on_accent=(48, 30, 10), dim=DIM,
                    panel=(44, 28, 18), rail=(96, 66, 42))
    film.fade_in, film.fade_out = 0.0, 0.0                         # the last frame IS the first frame: no dip
    film.room_tone = [[0, dur]]
    add, cue = film.add, film.cue
    cam = Cam(film, "short")
    res = doc.res()
    add(CaptionBand(film))
    SAFE_W, SAFE_H = cam.F["safe_w"], cam.F["safe_h"]

    def tw(text, size, track=0.04, font="cond"):
        return text_width(res, text, size, font, track)

    def blk(t, x, y0, y1, k=1.0, rot=0.0, strength=0.3, light=None, w=CW + 60, zmax=0.95, radius=None):
        """Frame the block y0..y1 (width w, centred on x) in the safe box (zoom capped at zmax, times k)."""
        z = min(zmax, cam.fit(w, y1 - y0, 0.95)) * k
        cy = (y0 + y1) / 2
        cam(t, x, cy, z, rot, radius=radius or 0.45 * FH / z, strength=strength, light=light or (x, cy),
            at=SAFE_H / 2, ax=SAFE_W / 2)
        return z

    def ctop(t, xc, ytop, zoom, rot=0.0, strength=0.3, light_y=None):
        """Camera key with the frame's TOP edge at world y = ytop (in a gap between rows, so nothing is cut by the
        edge) and xc in the middle of the safe width; the light sits on the safe box's centre."""
        ly = light_y if light_y is not None else ytop + 0.35 * FH / zoom
        return cam(t, xc, ytop, zoom, rot, at=0.0, ax=SAFE_W / 2, light=(xc, ly), radius=0.5 * FH / zoom, strength=strength)

    def photo(key, x, y, w, t_in, rot=0.0, t_out=None):
        m = doc.meta[key]
        h = w * m["h"] / m["w"]
        pr = add(Print(key, x, y, w, rot=rot, t_in=t_in, pin=False, border=0.025, t_out=t_out))
        return pr, h

    t_back = L(11) + 0.15                                          # every veil lifts here (the pull-back over the desk)

    # ============================================================ A  HOOK (frame 0): line 1; and the close (11-12)
    AX0, AX1 = XL - CW / 2, XL + CW / 2
    Q1, Q2 = "RETIRE ON", "$1 MILLION?"
    QS = min(760, fit(res, Q2, CW * 0.98, "cond", 0.03), fit(res, Q1, CW * 0.98, "cond", 0.03))
    q1y = QS * 0.76
    q2y = q1y + QS * 0.98
    t_mil = W(1, "million") - 0.05
    t_mil_end = W(12, "million") - 0.03
    add(Txt(Q1, XL, q1y, QS, -2.0, rgb=CREAM, track=0.03))
    add(Fig(Q2, XL, q2y, QS, -2.0, rgb=BRASS, track=0.03, pulses=[t_mil, t_mil_end], sfx=False))
    leg_y = q2y + 330
    LEG = "100 COINS × " + F.COIN_TXT + " = " + F.NEST_TXT
    add(Txt(LEG, XL, leg_y, 230, -2.0, rgb=MUTE, track=0.06, max_w=CW * 0.96))
    TT = leg_y + 170
    P_, D_, M_ = 266, 228, 120
    GLOW = {(8, 4), (8, 5), (9, 4), (9, 5)}
    t_four = W(1, "four") - 0.05
    t_40 = W(1, "forty") - 0.05
    t_fly = W(1, "year") + 0.02                                   # the four coins leave for B
    t_refill = L(6)                                                # back in their wells (A is veiled then)
    t_grp = W(11, "twenty") - 0.05
    t_rs = E(12) + 0.12                                            # the loop reset starts
    tray = add(Tray(XL, TT, 10, P_, D_, M_, glow=GLOW, pulses=[t_four, t_40], away=(GLOW, t_fly, t_refill),
                    groups=(t_grp, t_rs)))
    TB = tray.bottom()
    t_rs = E(12) + 0.12                                            # the loop reset starts
    add(Tag(F.RULE_TXT + " RULE", tray.x0 - 40, TB - 250, 280, t_four, rot=-3.0, rgb=BRASS, text_rgb=(48, 30, 10), align="left",
            t_out=t_rs))
    gx, gy = (tray.xy(8, 4)[0] + tray.xy(8, 5)[0]) / 2, tray.xy(9, 4)[1] + D_ / 2 + 30
    PY = TB + 180                                                  # top of the payoff row
    PS = 780
    w40, wyr = tw(F.Y1_TXT, PS, 0.03), tw("A YEAR", 380, 0.05)
    PSc = min(1.0, (CW * 0.97) / (w40 + 110 + wyr))
    PS, wyr_s = PS * PSc, 380 * PSc
    w40, wyr = tw(F.Y1_TXT, PS, 0.03), tw("A YEAR", wyr_s, 0.05)
    px0 = XL - (w40 + 110 + wyr) / 2
    pby = PY + PS * 0.76
    add(Bracket(gx, gy, PY - 20, t_40 - 0.25, rgb=BRASS, t_out=t_rs))
    p40 = add(Fig(F.Y1_TXT, px0, pby, PS, -2.0, rgb=BRASS, align="left", pulses=[t_40, W(12, "forty") - 0.05], sfx=False))
    ayr = add(Txt("A YEAR", px0 + w40 + 110, pby, wyr_s, -2.0, rgb=CREAM, align="left", track=0.05, t_out=W(12, "twenty") - 0.35))
    t25 = W(12, "twenty") - 0.05
    add(Fig("× " + F.MULT_TXT, px0 + w40 + 110, pby, PS * 0.86, t25, rgb=BRASS, align="left", hit=0.35, t_out=t_rs - 0.12))
    add(Txt("A YEAR", px0 + w40 + 110, pby, wyr_s, t_rs + 0.4, rgb=CREAM, align="left", track=0.05))
    t_1m = W(12, "million") - 0.05
    EQY = pby + 160 + 720 * 0.76
    add(Fig("= " + F.NEST_TXT, XL, EQY, 720, t_1m, rgb=GREEN_T, hit=0.5, t_out=t_rs - 0.12))
    disc_y = pby + 300
    add(Txt("A RULE OF THUMB FROM PAST US DATA  ·  NOT A GUARANTEE  ·  NOT ADVICE", XL, disc_y, 175, -2.0, rgb=MUTE,
            track=0.06, max_w=CW * 0.98, t_out=t25 - 0.2))
    add(Txt("A RULE OF THUMB FROM PAST US DATA  ·  NOT A GUARANTEE  ·  NOT ADVICE", XL, disc_y, 175, t_rs + 0.4, rgb=MUTE,
            track=0.06, max_w=CW * 0.98))
    AB = disc_y + 80
    cue("impact", t_40 + 0.05, 0.35)
    # the close (line 11): the 25 groups of four; what each group is
    t_tgt = W(11, "yearly") - 0.1
    add(Txt("TARGET: 25 GROUPS OF 4 COINS  ·  EACH = ONE YEAR'S SPENDING", XL, leg_y, 230, t_tgt, rgb=BRASS, track=0.05,
            max_w=CW * 0.96, t_out=t_rs, z=91))
    add(Veil(film, AX0 - 200, leg_y - 260, AX1 + 200, leg_y + 80, t_tgt - 0.3, t_rs, strength=1.0, dur=0.3))  # the legend steps aside
    # the frame-0 key: the whole hook in the safe box
    A_top, A_bot = -60, AB + 40
    hook_z = min(0.9, cam.fit(CW + 200, A_bot - A_top, 0.95))
    hook_key = dict(x=XL, y=(A_top + A_bot) / 2, zoom=hook_z, rot=-0.4, radius=0.5 * FH / hook_z, strength=0.26,
                    light=(XL, (A_top + A_bot) / 2), at=SAFE_H / 2, ax=SAFE_W / 2)
    cam(0.0, **hook_key)
    cam(t_40 - 0.1, **dict(hook_key, zoom=hook_z * 1.03, rot=-0.15))
    cam(t_fly - 0.05, **dict(hook_key, zoom=hook_z * 1.045, rot=0.0, y=hook_key["y"] + 60))

    # ============================================================ B  YEAR 1 -> YEAR 2 (right, top): lines 2-3
    BX0 = XR - CW / 2 + 80
    BT = 80
    R1Y = BT + 300                                                 # YEAR 1 label baseline
    DB, PB = 600, 700                                              # coin diameter, pitch
    DB2, PB2 = 560, 660                                            # year 2 (five places)
    c1y = R1Y + 140 + DB / 2
    t_y1 = W(2, "one") - 0.02
    add(Txt("YEAR 1", BX0, R1Y, 330, t_fly + 0.3, rgb=CREAM, align="left", track=0.05))
    paths = []
    order = [(8, 4), (8, 5), (9, 4), (9, 5)]
    for i, (r, cc) in enumerate(order):
        x0, y0 = tray.xy(r, cc)
        paths.append((x0, y0, D_ / 2, BX0 + DB / 2 + i * PB, c1y, DB / 2))
    fly = add(FlyCoins(paths, t_fly, t_y1 - 0.18, stagger=0.06, arc=900))
    v1y = c1y + DB / 2 + 170 + 640 * 0.76
    add(Fig(F.Y1_TXT, BX0, v1y, 640, t_y1 + 0.1, rgb=BRASS, align="left", hit=0.3))
    # + INFLATION: a brass arrow down to year 2
    t_inf = W(2, "inflation") - 0.1
    R2Y = v1y + 900
    add(PenMark("arrow", BX0 + 330, v1y + 460, 560, 150, t_in=t_inf - 0.1, dur=0.4, width=26, seed=4, rot=90, rgb=BRASS))
    add(Txt("+ INFLATION", BX0 + 620, v1y + 560, 320, t_inf, rgb=CREAM, align="left", track=0.05))
    # YEAR 2: four coins and a sliver
    add(Txt("YEAR 2", BX0, R2Y + 330, 330, t_inf + 0.1, rgb=CREAM, align="left", track=0.05))
    c2y = R2Y + 330 + 140 + DB2 / 2
    t_y2 = W(3, "year") - 0.05
    t_412 = W(3, "forty") - 0.05
    add(CoinRow(BX0, c2y, DB2, PB2, 4, [t_y2 + 0.04 * i for i in range(4)]))
    t_sl = t_412 + 0.2
    sliver = add(CoinRow(BX0 + 4 * PB2, c2y, DB2, PB2, F.COINS_Y2 - 4, [t_sl], glow=0.0))
    v2y = c2y + DB2 / 2 + 170 + 640 * 0.76
    add(Fig(F.Y2_TXT, BX0, v2y, 640, t_412, rgb=BRASS, align="left", hit=0.35))
    sx = sliver.cx(0)
    add(Txt(F.INFL_ADD_TXT, BX0 + 4 * PB2 + DB2, v2y - 60, 320, t_sl + 0.15, rgb=GREEN_T, align="right", track=0.03))
    add(PenMark("ellipse", sx + 40, c2y, DB2 * 0.9, DB2 * 1.2, t_in=t_sl + 0.1, dur=0.4, width=18, seed=6, rgb=GREEN_T))
    note_y = v2y + 300
    add(Txt("AT " + F.INFL_TXT + " INFLATION  ·  AN EXAMPLE, NOT A FORECAST", BX0, note_y, 200, W(3, "three") - 0.1,
            rgb=MUTE, align="left", track=0.06, max_w=3050))
    BB = note_y + 80
    assert sx + DB2 / 2 < XR + CW / 2 + 60, "the sliver coin runs past the column"
    # camera: whip right with the coins; settle on year 1; tilt to year 2
    bx1 = BX0 + (3 * PB + DB) / 2                                    # centre of the year-1 row
    blk(t_y1 + 0.15, bx1, BT - 60, v1y + 120, k=1.0, rot=0.3, strength=0.3, zmax=1.15, w=3 * PB + DB + 200, light=(bx1, c1y))
    blk(W(2, "Then") + 0.1, bx1, BT - 60, v1y + 120, k=1.02, rot=0.2, strength=0.3, zmax=1.15, w=3 * PB + DB + 200, light=(bx1, c1y))
    bxc = BX0 + (4 * PB2 + DB2) / 2                                  # centre of the whole of B
    blk(t_inf + 0.3, bxc, BT - 60, R2Y + 200, k=1.0, rot=0.1, strength=0.3, zmax=1.0, w=4 * PB2 + DB2 + 200)
    WB = 4 * PB2 + DB2 + 200
    blk(L(3) + 0.3, bxc, BT - 60, BB + 60, k=1.0, rot=-0.1, strength=0.3, zmax=0.98, w=WB)
    blk(t_412 + 0.3, bxc, BT - 40, BB + 60, k=1.02, rot=-0.2, strength=0.3, zmax=0.98, w=WB, light=(bxc, c2y))
    blk(E(3) + 0.05, bxc, BT - 40, BB + 60, k=1.03, rot=-0.25, strength=0.3, zmax=0.98, w=WB, light=(bxc, c2y))

    # ============================================================ C  THE GOAL: 30 YEARS (right, middle): line 4
    CT = BB + 1100
    t_goal = W(4, "goal") - 0.1
    PW1 = 2700
    p1, p1h = photo("P01", XR, CT + 0.5 * PW1 * doc.meta["P01"]["h"] / doc.meta["P01"]["w"], PW1, L(4) - 0.35, rot=-1.2)
    add(Tag("THE GOAL", XR - PW1 / 2 - 40, CT - 120, 300, t_goal, rot=-3.0, rgb=BRASS, text_rgb=(48, 30, 10), align="left"))
    RY = CT + p1h + 1950                                           # ruler top (the bars stand on it)
    RW = 3300
    ruler1 = add(Ruler(XR - RW / 2, RY, RW, 300, 35, L(4) - 0.1, label_size=190))
    heights = [520 * v / F.Y1 for v in F.YEARLY]
    t_b0, t_30 = W(4, "money") - 0.05, W(4, "thirty") - 0.05
    add(YearBars(ruler1, heights, t_b0, t_30 - 0.08, width=62))
    add(Flag(ruler1, 30, max(heights) + 480, "30 YEARS", 270, t_30, rgb=BRASS))
    cue("impact", t_30 + 0.05, 0.3)
    add(Txt("YEARS IN RETIREMENT", XR - RW / 2, RY + 300 + 230, 190, L(4) + 0.1, rgb=MUTE, align="left", track=0.07))
    add(Txt("ONE WITHDRAWAL A YEAR, +3% EACH YEAR (EXAMPLE)", XR - RW / 2, RY + 300 + 470, 190, t_b0 + 0.2, rgb=MUTE,
            align="left", track=0.06, max_w=RW))
    CB = RY + 300 + 520
    assert ruler1.x(30) + 60 < XR + CW / 2
    blk(L(4) + 0.25, XR, CT - 200, CB + 60, k=1.0, rot=0.3, strength=0.3, zmax=0.9)
    blk(t_30 + 0.25, XR, CT - 200, CB + 60, k=1.03, rot=0.15, strength=0.3, zmax=0.9, light=(ruler1.x(26), RY - 400))
    blk(E(4) + 0.12, XR, CT - 200, CB + 60, k=1.04, rot=0.1, strength=0.3, zmax=0.9, light=(ruler1.x(26), RY - 400))

    # ============================================================ D  1994: BENGEN (left, middle): lines 5-7
    DT = AB + 1500
    t_94 = W(5, "ninety") - 0.1
    PW2 = 3100
    p2h = PW2 * doc.meta["P02"]["h"] / doc.meta["P02"]["w"]
    p2, _ = photo("P02", XL, DT + p2h / 2, PW2, L(5) - 0.35, rot=1.0)
    yrow = DT + p2h + 200 + 1000 * 0.76
    f94 = add(Fig(F.YEAR_TXT, AX0 + 60, yrow, 1000, t_94, rgb=BRASS, align="left", hit=0.4))
    nx = AX0 + 60 + tw(F.YEAR_TXT, 1000, 0.03) + 150
    t_ben = W(5, "William") - 0.05
    add(Txt("WILLIAM BENGEN", nx, yrow - 420, 330, t_ben, rgb=CREAM, align="left", track=0.04, max_w=AX1 - nx))
    add(Txt("FINANCIAL PLANNER", nx, yrow - 120, 240, t_ben + 0.15, rgb=MUTE, align="left", track=0.07, max_w=AX1 - nx))
    l2y = yrow + 330
    t_hist = W(5, "market") - 0.1
    add(Txt("TESTED ON US STOCK, BOND AND INFLATION DATA", XL, l2y, 240, t_hist, rgb=CREAM, track=0.05, max_w=CW - 100))
    add(Txt("JOURNAL OF FINANCIAL PLANNING  ·  OCT 1994", XL, l2y + 260, 190, t_hist + 0.15, rgb=MUTE, track=0.07, max_w=CW - 100))
    D1B = l2y + 320
    # line 6: the ruler and the bar to 33+
    t6 = L(6)
    t_33 = W(6, "thirty") - 0.05
    la_y = D1B + 650                                               # first label baseline
    RE = XL + RW / 2                                               # the ruler's end (year 35)
    w33 = tw(F.LASTED_TXT + "+", 640, 0.03)
    lab_w = (RE - w33 - 160) - (AX0 + 100)
    add(Txt("HALF STOCKS, HALF BONDS", AX0 + 100, la_y, 260, t6 + 0.05, rgb=CREAM, align="left", track=0.05, max_w=lab_w))
    add(Txt("SHORTEST IT LASTED IN PAST US DATA", AX0 + 100, la_y + 270, 200, t6 + 0.2, rgb=MUTE, align="left", track=0.06,
            max_w=lab_w))
    add(Fig(F.LASTED_TXT + "+", RE, la_y + 270, 640, t_33, rgb=GREEN_T, align="right", hit=0.45))
    add(Txt("YEARS", RE, la_y + 520, 230, t_33 + 0.05, rgb=GREEN_T, align="right", track=0.06))
    BY = la_y + 640                                                # bar top
    R2T = BY + 260 + 40                                            # ruler top
    ruler2 = add(Ruler(XL - RW / 2, R2T, RW, 280, 35, t6 - 0.2, label_size=180))
    add(SpanBar(ruler2, BY, 260, F.SHORTEST_LASTED, W(6, "never") - 0.1, t_33, rgb=GREEN_F))
    # the goal line at 30: a dashed brass line across the bar, its label under the ruler
    gl_x = ruler2.x(F.HORIZON_YEARS)
    add(Dash(gl_x, BY - 60, R2T + 280 + 40, t6, rgb=BRASS))
    add(Txt("GOAL: 30", gl_x, R2T + 280 + 230, 210, t6 + 0.2, rgb=BRASS, track=0.06))
    # the index card: his own words (the 50/50 test)
    QSZ = 176
    qlines = ["\u201cIn no past case has it caused a", "portfolio to be exhausted before", "33 years.\u201d"]
    qw = max(tw(ln, QSZ, 0.0, "serif") for ln in qlines)
    CWd = min(CW - 60, qw / 0.84)
    CHd = QSZ * 1.32 * 3 + QSZ * 2.3
    CY = R2T + 280 + 420 + CHd / 2
    card = add(QuoteCard(XL + 40, CY, CWd, CHd, qlines, QSZ, "W. BENGEN, 1994  ·  50% STOCKS, 50% BONDS", 140, t_33 - 0.6, rot=-0.8))
    ly = card.line_y(2)
    hx0 = card.lx
    hw = tw("33 years.", QSZ, 0.0, "serif")
    hx, hy = card.world(hx0 + hw / 2, ly - QSZ * 0.32)
    add(PenMark("highlight", hx, hy, hw * 1.05, 0, t_in=t_33 + 0.15, dur=0.35, width=QSZ * 0.95, rot=card.rot, seed=3))
    D2B = CY + CHd / 2 + 60
    # line 7: the catch
    t_prom = W(7, "promise") - 0.08
    add(Stamp("NO GUARANTEE", card.x + 120, CY + 20, size=430, rot=-6, t_in=t_prom, rgb=STAMP_RED))
    cue("boom", t_prom + 0.02, 0.45)
    cue("riser", L(7) - 0.85, 0.3, dur=0.8)
    disc2 = D2B + 270
    add(Txt("PAST US DATA  ·  PAST RESULTS DON'T GUARANTEE FUTURE RETURNS", XL, disc2, 190, W(7, "rule") - 0.1, rgb=MUTE,
            track=0.06, max_w=CW - 60))
    DB_ = disc2 + 80
    # camera: whip left to the photo + 1994; tilt down to the ruler and the card; pull back for the catch
    blk(L(5) + 0.3, XL, DT - 100, D1B + 80, k=1.0, rot=-0.3, strength=0.3, zmax=0.9)
    blk(t_94 + 0.3, XL, DT - 100, D1B + 80, k=1.03, rot=-0.15, strength=0.3, zmax=0.9, light=(XL, yrow - 300))
    blk(E(5) + 0.05, XL, DT - 100, D1B + 80, k=1.04, rot=-0.1, strength=0.3, zmax=0.9, light=(XL, yrow - 300))
    ytop6 = yrow + 90                                              # the frame's top edge: in the gap under 1994
    z6 = cam.fit(CW + 150, 100, 0.97)
    ctop(L(6) + 0.3, XL, ytop6, z6, 0.2)
    ctop(t_33 + 0.3, XL, ytop6 + 20, z6 * 1.015, 0.3, light_y=BY + 300)
    ctop(E(6) + 0.1, XL, ytop6 + 30, z6 * 1.02, 0.3, light_y=BY + 300)
    blk(L(7) + 0.3, XL, DT - 100, DB_ + 60, k=1.0, rot=0.0, strength=0.2, zmax=0.9)
    blk(t_prom - 0.08, XL, DT - 100, DB_ + 60, k=1.02, rot=-0.1, strength=0.2, zmax=0.9, light=(XL, BY))
    # the stamp lands: punch in on the stamped card
    blk(t_prom + 0.4, card.x, CY - CHd / 2 - 1000, disc2 + 120, k=1.0, rot=-0.4, strength=0.3, zmax=0.85, w=CWd + 300,
        light=(card.x, CY))
    blk(E(7) + 0.08, card.x, CY - CHd / 2 - 1000, disc2 + 120, k=1.01, rot=-0.5, strength=0.3, zmax=0.85, w=CWd + 300,
        light=(card.x, CY))

    # ============================================================ E  MORNINGSTAR: rows of coins (left, bottom): 8-9
    ET = DB_ + 1500
    t8 = L(8)
    add(Tag("MORNINGSTAR", AX0 + 60, ET, 300, t8 - 0.25, rot=-2.0, rgb=CARD, text_rgb=CARD_INK, align="left"))
    add(Txt("THE STATE OF RETIREMENT INCOME  ·  DEC 3, 2025", AX0 + 60, ET + 560, 190, t8 - 0.15, rgb=MUTE, align="left",
            track=0.06, max_w=CW - 120))
    add(Txt("A YEAR, FROM " + F.NEST_TXT, AX0 + 60, ET + 870, 250, t8 - 0.1, rgb=CREAM, align="left", track=0.05))
    DE, PE = 400, 450
    rows = [
        dict(rate=F.RULE_TXT, who="THE 4% RULE  ·  30 YEARS", amount=F.COINS_Y1, val=F.Y1_TXT, t=t8 - 0.2, rgb=BRASS,
             vt=t8 - 0.1, ct=[t8 - 0.15 + 0.04 * i for i in range(4)]),
        dict(rate=F.MSTAR_TXT, who="MORNINGSTAR  ·  30 YEARS", amount=F.COINS_MSTAR, val=F.MSTAR_Y1_TXT,
             t=W(8, "three") - 0.05, rgb=GREEN_T, vt=W(8, "percent") - 0.05, ct=[W(8, "three") + 0.04 * i for i in range(4)]),
        dict(rate=F.M35_TXT, who="MORNINGSTAR  ·  35 YEARS", amount=F.COINS_35Y, val=F.M35_Y1_TXT,
             t=W(9, "three") - 0.05, rgb=GREEN_T, vt=W(9, "five", 1) - 0.05, ct=[W(9, "three") + 0.04 * i for i in range(4)]),
    ]
    RP_ = 1280
    y_r0 = ET + 870 + 300
    row_y = []
    for i, rw in enumerate(rows):
        ry = y_r0 + i * RP_
        row_y.append(ry)
        rb = ry + 520 * 0.76
        add(Fig(rw["rate"], AX0 + 60, rb, 520, rw["t"], rgb=rw["rgb"], align="left", hit=0.3 if i else None))
        add(Txt(rw["who"], AX0 + 60 + tw(rw["rate"], 520, 0.03) + 120, rb - 40, 230, rw["t"] + 0.05, rgb=CREAM if i else MUTE,
                align="left", track=0.05, max_w=AX1 - (AX0 + 60 + tw(rw["rate"], 520, 0.03) + 120) - 40))
        cy_ = rb + 140 + DE / 2
        crow = add(CoinRow(AX0 + 60, cy_, DE, PE, rw["amount"], rw["ct"]))
        add(Fig(rw["val"], AX1 - 40, cy_ + 480 * 0.3, 480, rw["vt"], rgb=CREAM if i == 0 else rw["rgb"], align="right"))
        assert crow.right() + 140 < AX1 - 40 - tw(rw["val"], 480, 0.03), f"row {i}: coins and value collide"
    small_y = row_y[-1] + RP_ - 60
    add(Txt("90% CHANCE OF NOT RUNNING OUT  ·  30–50% STOCKS  ·  NO SOCIAL SECURITY", AX0 + 60, small_y, 175, W(8, "percent"),
            rgb=MUTE, align="left", track=0.06, max_w=CW - 120))
    add(Txt("NOT FINANCIAL ADVICE", AX0 + 60, small_y + 230, 175, W(8, "percent") + 0.1, rgb=MUTE, align="left", track=0.06))
    EB = small_y + 300
    blk(L(8) + 0.3, XL, ET - 150, row_y[1] + RP_ - 150, k=1.0, rot=0.3, strength=0.3, zmax=0.9)
    blk(W(8, "percent") + 0.2, XL, ET - 150, row_y[1] + RP_ - 150, k=1.02, rot=0.15, strength=0.3, zmax=0.9,
        light=(XL, row_y[1] + 300))
    blk(L(9) + 0.2, XL, ET - 150, EB + 40, k=1.0, rot=-0.1, strength=0.3, zmax=0.9)
    blk(W(9, "five", 1) + 0.15, XL, ET - 150, EB + 40, k=1.02, rot=-0.25, strength=0.3, zmax=0.9, light=(XL, row_y[2] + 300))

    # ============================================================ F  THE RISK: a crash in the first years (right, bottom)
    FT = ET + 300
    t10 = L(10)
    t_cr = W(10, "crash") - 0.05
    t_brk = W(10, "break") - 0.05
    FX0 = XR - RW / 2
    add(Tag("THE RISK", FX0, FT, 330, t10 - 0.35, rot=-2.0, rgb=RED_F, text_rgb=(255, 244, 236), align="left"))
    hdr_y = FT + 440 + 420 * 0.76
    add(Txt("A CRASH, EARLY ON", FX0, hdr_y, 420, t_cr, rgb=RED_T, align="left", track=0.04))
    SPY = hdr_y + 320                                              # the little market line (an illustration)
    add(Spark(FX0, SPY, 2500, 900, t10 - 0.2, t_cr, rgb=RED_T))
    FBY = SPY + 900 + 1500                                         # bar top
    R3T = FBY + 260 + 40
    ruler3 = add(Ruler(FX0, R3T, RW, 280, 35, t10 - 0.25, label_size=180))
    add(Flag(ruler3, F.HORIZON_YEARS, 1350, "GOAL|30 YEARS", 210, t10 - 0.2, rgb=BRASS))
    yb_ = 21.0                                                     # where the illustrated bar breaks off (no data)
    add(SpanBar(ruler3, FBY, 260, F.SHORTEST_LASTED, t10 + 0.15, t10 + 1.6, rgb=GREEN_F,
                crash=(t_cr + 0.05, 1.0, 3.5, t_brk + 0.1, yb_)))
    qx = ruler3.x(yb_) + 160
    add(Fig("?", qx, FBY + 260 * 0.85, 560, t_brk + 0.05, rgb=RED_T, hit=0.4))
    add(Txt("CAN RUN OUT SOONER", ruler3.x(yb_) - 120, FBY - 120, 270, t_brk + 0.1, rgb=RED_T, align="right", track=0.05))
    add(Txt("ILLUSTRATION, NOT REAL DATA", FX0, R3T + 280 + 240, 190, t10, rgb=MUTE, align="left", track=0.07))
    FB = R3T + 280 + 300
    blk(L(10) + 0.3, XR, FT - 150, FB + 60, k=1.0, rot=-0.3, strength=0.3, zmax=1.0, w=CW + 100)
    blk(t_cr + 0.3, XR, FT - 150, FB + 60, k=1.02, rot=-0.1, strength=0.3, zmax=1.0, w=CW + 100, light=(XR, FBY))
    blk(t_brk + 0.3, XR, FT - 150, FB + 60, k=1.04, rot=0.1, strength=0.3, zmax=1.0, w=CW + 100, light=(XR, FBY))

    # ============================================================ the close: up over the desk, back to the tray
    board = (AX0 - 150, A_top - 100, XR + CW / 2 + 150, max(EB, FB) + 100)
    bx, by = (board[0] + board[2]) / 2, (board[1] + board[3]) / 2
    zw = cam.fit(board[2] - board[0], board[3] - board[1], 0.97)
    t_wide = L(11) + 0.95
    cam(t_wide, bx, by, zw, 0.0, radius=0.9 * FH / zw, strength=0.1, light=(bx, by), at=SAFE_H / 2, ax=SAFE_W / 2)
    t_home1 = t_grp - 0.15
    assert t_home1 - t_wide > 0.6, (t_wide, t_home1)
    # on the tray: a little lower, so the payoff row and = $1,000,000 sit in the safe box
    A2_top, A2_bot = A_top, EQY + 140
    z2 = min(hook_z * 1.05, cam.fit(CW + 200, A2_bot - A2_top, 0.95))
    k2 = dict(x=XL, y=(A2_top + A2_bot) / 2, zoom=z2, rot=0.2, radius=0.5 * FH / z2, strength=0.26,
              light=(XL, (A2_top + A2_bot) / 2), at=SAFE_H / 2, ax=SAFE_W / 2)
    cam(t_home1, **k2)
    cam(t_1m + 0.2, **dict(k2, zoom=z2 * 1.02, rot=0.05))
    cam(t_rs + 0.15, **dict(k2, zoom=z2 * 1.025, rot=-0.1))
    cam(dur - 0.12, **hook_key)
    cam(dur + 0.5, **hook_key)
    assert dur - 0.12 - (t_rs + 0.15) > 0.45, (t_rs, dur)
    cue("riser", t_home1 - 0.8, 0.22, dur=0.75)

    # ============================================================ veils: old clusters sink back while the camera is away
    add(Veil(film, AX0 - 300, A_top - 400, AX1 + 300, AB + 500, L(2) + 0.55, t_back, strength=1.0))          # A
    add(Veil(film, XR - CW / 2 - 300, BT - 400, XR + CW / 2 + 300, BB + 300, L(4) + 0.3, t_back, strength=1.0))  # B
    add(Veil(film, XR - CW / 2 - 300, CT - 500, XR + CW / 2 + 300, CB + 300, L(5) + 0.4, t_back, strength=1.0))  # C
    add(Veil(film, AX0 - 300, DT - 400, AX1 + 300, DB_ + 300, L(8) + 0.35, t_back, strength=1.0))             # D
    add(Veil(film, AX0 - 300, ET - 400, AX1 + 300, EB + 300, L(10) + 0.4, t_back, strength=1.0))              # E
    assert t_refill < t_back - 1.0
    return film
