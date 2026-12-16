"""086 A 1% INVESTMENT FEE CAN COST YOU $120,000.  Vertical Short (1080x1920), slate look, red accent (the fee).
Remake of 024_expense_ratio: every number comes from pipeline/specs/024_expense_ratio.py (its simulation is
repeated below and re-asserted; see script.json fact_notes).

One board, one camera. The centrepiece is the SLICE CHART (bottom right): one gold column per year of the
plan. As each column lands, a thin red slice (that year's 1% fee) peels off its top and flies to a pile at
the foot of the chart. The pile is drawn to the same scale as the columns: 30 slices, then the growth they
took. A wide gold bar (the final balance) then rises under the pile and lifts it to the height the same plan
reaches at a 0.05% fee, where a dashed line drawn over the column tops arrives: the pile IS the gap.

      HOOK  question, $100 bills,              THE PLAN  couple photo, $10,000, +$500, 30 years, 7%
            $123,000
                                               AT A 0.05% FEE  $687K - - - - - - - - - - - .|18%|
      THE RULE  EXPENSE RATIO,                 AT A 1% FEE     $564K ____________ . | | |  |$$$|
            the fact sheet (illustration)      1% OF YOUR BALANCE        . | | | | | | |  |   |
                                               START . . | | | | | | | | | | | | | | | |  |   |

World units are 4K px at zoom 1; a vertical frame at zoom z shows 3840/z x 6827/z. kit.Cam keeps every hero
in the top 70 % / left 88 % of the frame; kit.CaptionBand keeps the caption band clean.

Items written here (not in the kit): SliceColumns (yearly columns, a slice flies off each), SlicePile (the
pile the slices land in, with a hatched extra block and a bar that lifts it), Envelope (a dashed line over
the column tops with the gap under it filled), Level (a level line, solid or dashed), Bracket, FactSheet
(an illustrative one-row document).
"""
import math
import pathlib
import sys

import skia

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "_kit"))    # films/_kit
import kit                                                                       # noqa: E402
from kit import GOLD, NAVY, RED, Cam, CaptionBand, Flow, Num, Shade, Tag, Timing, Txt, end_card, fit, hook, put, shade_of  # noqa: E402
from engine import (BigText, Film, Item, PenMark, Print, clamp, draw_text, ease_in_out, ease_out_back,  # noqa: E402
                    ease_out_cubic, paint, paper_fill, partial_path, ramp, rot_point, text_width)

# ------------------------------------------------------------------ facts: copied from pipeline/specs/024_expense_ratio.py
START, MONTHLY, YEARS, GROSS = 10_000, 500, 30, 0.07
FEES = {"low": 0.0005, "high": 0.01}


def simulate(fee):
    """Monthly: add the contribution, grow at GROSS/12, then the fund takes fee/12 of the balance.
    (The old spec's loop; it also returns the fees paid so far at each year end, for the pile.)"""
    bal, paid, path, paid_path = START, 0.0, [START], [0.0]
    for m in range(1, YEARS * 12 + 1):
        bal += MONTHLY
        bal *= 1 + GROSS / 12
        f = bal * fee / 12
        paid += f; bal -= f
        if m % 12 == 0:
            path.append(bal); paid_path.append(paid)
    return bal, paid, path, paid_path


LOW, LOW_PAID, LP, _ = simulate(FEES["low"])
HIGH, HIGH_PAID, HP, HF = simulate(FEES["high"])
INVESTED = START + MONTHLY * 12 * YEARS
GAP = LOW - HIGH
SHARE = GAP / LOW                                    # the old spec prints it: "gap $123,097 (17.9%)"
assert INVESTED == 190_000
assert 685_000 < LOW < 690_000, LOW                  # "nearly six hundred and ninety thousand"
assert 560_000 < HIGH < 565_000, HIGH                # "about five hundred and sixty thousand"
assert 120_000 < GAP < 125_000, GAP                  # "over a hundred and twenty thousand dollars"
assert 62_000 < HIGH_PAID < 63_000, HIGH_PAID        # "over sixty-two thousand dollars" in fees
assert 3_550 < LOW_PAID < 3_650, LOW_PAID
assert round(GAP, -3) == 123_000 and round(GAP / 1e3) == 123        # on screen $123,000 / $123K
assert round(LOW / 1e3) == 687 and round(HIGH / 1e3) == 564          # on screen $687K / $564K
assert 0.175 < SHARE < 0.185 and round(SHARE * 100) == 18            # "about eighteen percent of the pot"
assert len(HP) == len(LP) == YEARS + 1 and abs(HP[-1] - HIGH) < 1e-6
assert GAP > HIGH_PAID                               # the gap is the fees PLUS the growth they would have earned

# ------------------------------------------------------------------ the board
LOOK = "slate"
XL, XR = -2350, 2350                              # column centres
TOP = -6000
K = 5.8 / 1000                                    # chart scale: world px per dollar (columns AND pile)
BASE = 3700                                       # the chart's ground line
C0, PITCH, BARW = XR - 1674, 72, 52               # yearly columns: centre of year 0, pitch, width
FX, FWD = XR + 1160, 680                          # the wide bar on the right (the pile, then the final balance)
LX = XR - 1700                                    # left edge of the chart and of its labels
CREAM = (246, 243, 236)
PAPER_INK = (36, 32, 28)


def col_x(i):
    return C0 + PITCH * i


def hy(dollars):
    """World y of a dollar amount on the chart."""
    return BASE - dollars * K


# ------------------------------------------------------------------ custom items (reusable: see the report)
class SliceColumns(Item):
    """Columns standing on one base line that rise one after another (column i lands at times[i]). The top
    `cut[i]` of each is drawn in cut_rgb while it rises; on landing that slice peels off and flies in an
    arc to (pile_x, pile_y[i]). keep / cut are heights in world px. ticks = [(i, "LABEL")] under the base.
    ghost=True shows each column's slot faintly before it rises."""
    z = 20

    def __init__(self, x0, base, pitch, bar_w, keep, cut, times, pile_x, pile_y, t_in=0.0, rgb=GOLD, cut_rgb=RED, rise=0.3,
                 fly=0.5, min_cut=12, land_w=300, ticks=(), tick_size=185, ghost=True, st=None, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x0, self.base, self.pitch, self.bw, self.keep, self.cut, self.times = x0, base, pitch, bar_w, keep, cut, times
        self.px, self.py, self.rgb, self.crgb, self.rise, self.fly, self.min_cut, self.land_w = pile_x, pile_y, rgb, cut_rgb, rise, fly, min_cut, land_w
        self.ticks, self.ts, self.st, self.ghost = list(ticks), tick_size, st, ghost
        self.n = len(keep)

    def x(self, i):
        return self.x0 + self.pitch * i

    def top(self, i):
        return self.base - self.keep[i]

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 400, self.base - max(self.keep) - 700, max(self.px, self.x(self.n - 1)) + 600, self.base + 500)

    def cues(self):
        out = [("tick", self.times[i], 0.3 + 0.012 * i, {}) for i in range(1, self.n) if i % 3 == 0]
        return out + [("slide", self.times[1] - 0.1, 0.3, {})]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        st, bw = self.st, self.bw
        bu = ease_out_cubic(ramp(t, self.t_in, 0.7))
        x_end = self.x(self.n - 1) + bw
        c.drawLine(self.x0 - bw, self.base, self.x0 - bw + (x_end - self.x0 + bw) * bu, self.base, paint(st.mute, 0.9 * a, stroke=12))
        for i, lab in self.ticks:
            lit = ramp(t, self.times[i] - 0.1, 0.3)
            rgb = tuple(int(m + (k - m) * lit) for m, k in zip(st.mute, st.ink))
            c.drawLine(self.x(i), self.base, self.x(i), self.base + 46, paint(rgb, 0.9 * a * bu, stroke=10))
            put(c, res, lab, self.x(i), self.base + 70 + self.ts * 0.74, self.ts, rgb, a * bu * (0.6 + 0.4 * lit), "cond", 0.05, "center")
        flying = []
        for i in range(self.n):
            ti = self.times[i]
            u = ease_out_cubic(ramp(t, ti - self.rise, self.rise))
            x = self.x(i)
            if u < 1 and self.ghost:                                     # the slot the column will fill
                g = a * ramp(t, self.t_in + 0.012 * i, 0.3) * (1 - u)
                c.drawRect(skia.Rect.MakeXYWH(x - bw / 2, self.base - self.keep[i], bw, self.keep[i]), paint(st.rail, 0.42 * g))
            if u <= 0:
                continue
            cut = max(self.cut[i], self.min_cut) if self.cut[i] > 0 else 0.0
            if t < ti:                                                   # rising: the slice is still on top, in red
                h = (self.keep[i] + cut) * u
                kit._grad_bar(c, skia.Rect.MakeXYWH(x - bw / 2, self.base - h, bw, h), self.rgb, a, radius=8)
                if cut > 0:
                    c.drawRect(skia.Rect.MakeXYWH(x - bw / 2, self.base - h, bw, min(cut, h)), paint(self.crgb, a))
                continue
            h = self.keep[i]
            kit._grad_bar(c, skia.Rect.MakeXYWH(x - bw / 2, self.base - h, bw, h), self.rgb, a, radius=8)
            flash = 1 - ramp(t, ti, 0.4)
            if flash > 0:
                c.drawRect(skia.Rect.MakeXYWH(x - bw / 2, self.base - h, bw, h), paint((255, 255, 255), 0.4 * flash * a))
            if cut > 0 and t < ti + self.fly:
                flying.append((i, cut, (t - ti) / self.fly))
            ring = ramp(t, ti, 0.45)
            if cut > 0 and ring < 1:                                     # a ring where the slice was cut
                c.drawCircle(x, self.base - h, 26 + 110 * ease_out_cubic(ring), paint(self.crgb, 0.85 * a * (1 - ring), stroke=12))
        for i, cut, uf in flying:                                        # the slices in the air, over every column
            x, y0 = self.x(i), self.top(i) - cut / 2
            x1, y1 = self.px, self.py[i]
            ctrl = (x + (x1 - x) * 0.45, min(y0, y1) - 320 - 0.06 * abs(x1 - x))
            for g in range(5, -1, -1):                                   # a short trail behind it
                e = ease_in_out(clamp(uf - 0.05 * g))
                if g and e <= 0:
                    continue
                bx = (1 - e) ** 2 * x + 2 * e * (1 - e) * ctrl[0] + e * e * x1
                by = (1 - e) ** 2 * y0 + 2 * e * (1 - e) * ctrl[1] + e * e * y1
                w = bw * 1.5 + (self.land_w - bw * 1.5) * e
                al = a * (1.0 if g == 0 else 0.3 / g) * (1 - ramp(uf, 0.85, 0.15))
                c.save(); c.translate(bx, by); c.rotate(math.sin(math.pi * e) * 14)
                if g == 0:
                    c.drawRect(skia.Rect.MakeXYWH(-w / 2 - 30, -cut / 2 - 30, w + 60, cut + 60), paint(self.crgb, 0.55 * al * st.glow, blur=36))
                c.drawRect(skia.Rect.MakeXYWH(-w / 2, -cut / 2, w, cut), paint((255, 132, 118) if g == 0 else self.crgb, al))
                c.restore()


class SlicePile(Item):
    """The pile the slices land in, on the same scale as the columns. arrivals = [(t, height so far)].
    extra = (t, dur, h): a hatched block of height h that grows on top (something that is not in the pile
    itself but belongs to it). lift = (t, dur, h): a bar in riser_rgb grows from the base to height h under
    the pile and carries it up. block() = the pile's final rectangle (after the lift)."""
    z = 21

    def __init__(self, x, base, w, arrivals, extra=None, lift=None, rgb=RED, riser_rgb=GOLD, t_in=0.0, st=None, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.base, self.w, self.arr, self.extra, self.lift, self.rgb, self.rrgb, self.st = x, base, w, arrivals, extra, lift, rgb, riser_rgb, st
        self.solid = arrivals[-1][1]
        self.total = self.solid + (extra[2] if extra else 0.0)

    def block(self):
        up = self.lift[2] if self.lift else 0.0
        return self.x - self.w / 2, self.base - up - self.total, self.x + self.w / 2, self.base - up

    def bounds(self, res):
        up = self.lift[2] if self.lift else 0.0
        return skia.Rect.MakeLTRB(self.x - self.w / 2 - 200, self.base - up - self.total - 300, self.x + self.w / 2 + 200, self.base + 200)

    def cues(self):
        out = []
        if self.extra:
            out.append(("slide", self.extra[0], 0.5, {}))
        if self.lift:
            out += [("riser", self.lift[0], 0.3, {"dur": round(self.lift[1], 2)}), ("impact", self.lift[0] + self.lift[1], 0.4, {})]
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        st, x0, w = self.st, self.x - self.w / 2, self.w
        c.drawLine(x0 - 40, self.base, x0 + w + 40, self.base, paint(st.mute, 0.9 * a, stroke=12))
        off = 0.0
        if self.lift:
            off = self.lift[2] * ease_in_out(ramp(t, self.lift[0], self.lift[1]))
            if off > 1:
                bar = skia.Rect.MakeXYWH(x0, self.base - off, w, off)
                kit._glow_rect(c, bar, self.rrgb, a, st)
                kit._grad_bar(c, bar, self.rrgb, a, radius=18)
        h = 0.0
        prev = 0.0
        seps = []
        for ta, cum in self.arr:
            if t < ta:
                break
            h = prev + (cum - prev) * ease_out_cubic(ramp(t, ta, 0.14))
            if cum - prev >= 6:
                seps.append(prev)
            prev = cum
        if h <= 0:
            return
        y1 = self.base - off
        pile = skia.Rect.MakeXYWH(x0, y1 - h, w, h)
        kit._glow_rect(c, pile, self.rgb, a, st, spread=30, blur=50, k=0.2)
        c.drawRect(pile, paint(self.rgb, a))
        sp = paint(shade_of(self.rgb, 0.62), 0.9 * a, stroke=5)
        for s in seps:                                                   # one line per slice: they get thicker towards the top
            if 0 < s < h:
                c.drawLine(x0, y1 - s, x0 + w, y1 - s, sp)
        c.drawRect(skia.Rect.MakeXYWH(x0, y1 - h, w, min(10, h)), paint((255, 255, 255), 0.35 * a))
        if self.extra and t >= self.extra[0]:
            he = self.extra[2] * ease_out_cubic(ramp(t, self.extra[0], self.extra[1]))
            ex = skia.Rect.MakeXYWH(x0, y1 - h - he, w, he)
            c.drawRect(ex, paint(shade_of(self.rgb, 0.34), 0.96 * a))
            c.save(); c.clipRect(ex, skia.ClipOp.kIntersect, True)
            hp = paint(self.rgb, 0.85 * a, stroke=12)
            xx = ex.left() - ex.height()
            while xx < ex.right():
                c.drawLine(xx, ex.bottom(), xx + ex.height(), ex.top(), hp); xx += 64
            c.restore()
            c.drawRect(ex.makeInset(6, 6), paint(self.rgb, a, stroke=12))


class Envelope(Item):
    """A dashed line drawn on from left to right through `tops` (a second, higher series over a row of
    columns), carried on level to end_x; under it, on every column, the gap from the column's own top
    (`keeps`) up to the line is filled in cap_rgb as the line passes. reach(x) = when the wipe gets to x."""
    z = 22

    def __init__(self, xs, tops, keeps, bar_w, end_x, t_in, dur, rgb=CREAM, cap_rgb=RED, width=16, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.xs, self.tops, self.keeps, self.bw, self.end_x, self.dur, self.rgb, self.crgb, self.wd = xs, tops, keeps, bar_w, end_x, dur, rgb, cap_rgb, width
        p = skia.Path(); p.moveTo(xs[0], tops[0])
        for x, y in zip(xs[1:], tops[1:]):
            p.lineTo(x, y)
        p.lineTo(end_x, tops[-1])
        self.p = p

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.xs[0] - 200, min(self.tops) - 300, self.end_x + 200, max(self.keeps) + 200)

    def cues(self):
        return [("slide", self.t_in, 0.45, {}), ("whoosh", self.t_in + self.dur * 0.55, 0.3, {})]

    def reach(self, x):
        f = clamp((x - self.xs[0]) / (self.end_x - self.xs[0]))
        lo, hi = 0.0, 1.0
        for _ in range(40):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if ease_in_out(m) < f else (lo, m)
        return self.t_in + self.dur * lo

    def y_at(self, x):
        xs, ys = self.xs, self.tops
        if x >= xs[-1]:
            return ys[-1]
        for i in range(len(xs) - 1):
            if xs[i] <= x <= xs[i + 1]:
                return ys[i] + (ys[i + 1] - ys[i]) * (x - xs[i]) / (xs[i + 1] - xs[i])
        return ys[0]

    def draw(self, c, res, t):
        a = self.fade(t)
        u = ease_in_out(ramp(t, self.t_in, self.dur))
        if a <= 0 or u <= 0:
            return
        edge = self.xs[0] + (self.end_x - self.xs[0]) * u
        c.save()
        c.clipRect(skia.Rect.MakeLTRB(self.xs[0] - 300, min(self.tops) - 300, edge, max(self.keeps) + 300), skia.ClipOp.kIntersect, True)
        for x, yt, yk in zip(self.xs, self.tops, self.keeps):
            if yk - yt > 1:
                c.drawRect(skia.Rect.MakeLTRB(x - self.bw / 2, yt, x + self.bw / 2, yk), paint(self.crgb, 0.92 * a))
        lp = paint(self.rgb, a, stroke=self.wd)
        lp.setPathEffect(skia.DashPathEffect.Make([70, 46], 0))
        c.drawPath(self.p, lp)
        c.restore()
        if u < 1:
            c.drawCircle(edge, self.y_at(edge), 40, paint(self.rgb, a))
            c.drawCircle(edge, self.y_at(edge), 90, paint(self.rgb, 0.25 * a, blur=40))


class Level(Item):
    """A level line from (x0, y) to (x1, y) that draws on; dash=(on, off) makes it dashed."""
    z = 14

    def __init__(self, x0, x1, y, t_in, rgb, width=10, dash=None, dur=0.45, alpha=0.9, t_out=None):
        super().__init__(t_in, t_out, None, False)
        self.x0, self.x1, self.y, self.rgb, self.wd, self.dash, self.dur, self.alpha = x0, x1, y, rgb, width, dash, dur, alpha

    def bounds(self, res):
        return skia.Rect.MakeLTRB(min(self.x0, self.x1) - 50, self.y - 50, max(self.x0, self.x1) + 50, self.y + 50)

    def draw(self, c, res, t):
        a = self.fade(t) * self.alpha
        u = ease_out_cubic(ramp(t, self.t_in, self.dur))
        if a <= 0 or u <= 0:
            return
        p = paint(self.rgb, a, stroke=self.wd)
        if self.dash:
            p.setPathEffect(skia.DashPathEffect.Make(list(self.dash), 0))
        c.drawLine(self.x0, self.y, self.x0 + (self.x1 - self.x0) * u, self.y, p)


class Bracket(Item):
    """A square bracket that draws on beside a block: from (x, y0) out by `depth`, down to y1 and back."""
    z = 60

    def __init__(self, x, y0, y1, depth, t_in, rgb, width=18, dur=0.4, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.rgb, self.wd, self.dur = rgb, width, dur
        p = skia.Path(); p.moveTo(x, y0); p.lineTo(x + depth, y0); p.lineTo(x + depth, y1); p.lineTo(x, y1)
        self.p = p

    def bounds(self, res):
        return self.p.getBounds().makeOutset(100, 100)

    def cues(self):
        return [("pencil", self.t_in, 0.5, {"dur": 0.4})]

    def draw(self, c, res, t):
        a = self.fade(t)
        u = ease_out_cubic(ramp(t, self.t_in, self.dur))
        if a > 0 and u > 0:
            sp = paint(self.rgb, a, stroke=self.wd); sp.setStrokeJoin(skia.Paint.kRound_Join); sp.setStrokeCap(skia.Paint.kRound_Cap)
            c.drawPath(partial_path(self.p, u), sp)


class FactSheet(Item):
    """An ILLUSTRATIVE document drawn in code (not a real one, and labelled so): a sheet of paper with a
    title, a small note, grey table rows and ONE legible row (label left, value right) for a pen mark.
    row_xy() / value_xy() give that row's centre and the value's centre in world px; row_h its height."""
    z = 12

    def __init__(self, x, y, w, h, rot, t_in, title, note, row_label, row_value, rows=8, row_i=3, seed=4, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.w, self.h, self.rot = x, y, w, h, rot
        self.title, self.note, self.rl, self.rv, self.rows, self.ri = title, note, row_label, row_value, rows, row_i
        self.top = -h / 2 + h * 0.27                          # y of the first row line (sheet coordinates)
        self.row_h = h * 0.66 / rows
        self.lens = [(0.24 + 0.21 * ((i * 7 + seed) % 5) / 4, 0.09 + 0.05 * ((i * 3 + seed) % 3) / 2) for i in range(rows)]

    def _row_y(self, i):
        return self.top + (i + 0.5) * self.row_h

    def row_xy(self):
        return rot_point(self.x, self.y, 0, self._row_y(self.ri), self.rot)

    def value_xy(self, res):
        vw = text_width(res, self.rv, self.row_h * 0.62, "cond", 0.04)
        return rot_point(self.x, self.y, self.w * 0.43 - vw / 2, self._row_y(self.ri), self.rot), vw

    def bounds(self, res):
        r = max(self.w, self.h) * 0.8 + 300
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def cues(self):
        return [("pop", self.t_in, 0.8, {})]

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, 0.45))
        a = ramp(t, self.t_in, 0.12) * self.fade(t)
        if a <= 0:
            return
        W, H = self.w, self.h
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot + 3 * (1 - u)); c.scale(1.14 - 0.14 * u, 1.14 - 0.14 * u)
        off = 20 + 70 * (1 - u)
        c.drawRect(skia.Rect.MakeXYWH(-W / 2 + off * 0.4, -H / 2 + off, W, H), paint((0, 0, 0), 0.55 * a, blur=24 + 50 * (1 - u)))
        paper_fill(c, res, skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), a, 1.0)
        ts = H * 0.085
        draw_text(c, res, self.title, -W * 0.43, -H / 2 + H * 0.15, ts, "cond", PAPER_INK, a, 0.05, "left")
        draw_text(c, res, self.note, W * 0.43, -H / 2 + H * 0.15, ts * 0.42, "cond", (150, 60, 50), a, 0.1, "right")
        c.drawLine(-W * 0.43, -H / 2 + H * 0.2, W * 0.43, -H / 2 + H * 0.2, paint(PAPER_INK, 0.85 * a, stroke=10))
        grey = (150, 140, 124)
        for i in range(self.rows):
            yy = self._row_y(i)
            c.drawLine(-W * 0.43, yy + self.row_h / 2, W * 0.43, yy + self.row_h / 2, paint(grey, 0.35 * a, stroke=4))
            if i == self.ri:
                rs = self.row_h * 0.62
                draw_text(c, res, self.rl, -W * 0.43, yy + rs * 0.36, rs, "cond", PAPER_INK, a, 0.04, "left")
                draw_text(c, res, self.rv, W * 0.43, yy + rs * 0.36, rs, "cond", PAPER_INK, a, 0.04, "right")
                continue
            ll, lv = self.lens[i]
            c.drawLine(-W * 0.43, yy, -W * 0.43 + W * ll, yy, paint(grey, 0.55 * a, stroke=self.row_h * 0.26))
            c.drawLine(W * 0.43 - W * lv, yy, W * 0.43, yy, paint(grey, 0.55 * a, stroke=self.row_h * 0.26))
        c.restore()


# ------------------------------------------------------------------ the film
def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    film = Film(doc.duration, fps=30, look=LOOK)
    S = kit.use_look(LOOK)
    kit._cur.update(accent=RED)                      # this film's accent: the fee
    S.accent = RED
    film.look["grain"] = 0.018
    film.look["vignette"] = 0.55
    film.fade_in, film.fade_out = 0.0, 0.25
    add, cue = film.add, film.cue
    cam = Cam(film, "short")
    res = doc.res()
    add(CaptionBand(film))
    t_back = W(13, "invest") + 0.1                   # every Shade lifts here: the board comes back for the pull-back

    def blk(t, x, y, w, h, zoom=None, rot=0.0, strength=0.3, radius=None, light=None, margin=0.94):
        """A block centred in the safe box, with a wide, gentle light (cam.block lights too tightly)."""
        z = zoom or cam.fit(w, h, margin)
        cam(t, x, y, z, rot, radius=radius or max(w, h) * 1.15, strength=strength, light=light, at=0.35, ax=0.44)
        return z

    def corner(t, x_left, y_top, zoom, rot=0.0, strength=0.4, light=None, radius=None):
        """Camera with world point (x_left, y_top) just inside the top-left corner of the frame: push-ins
        that keep a clean top and left edge."""
        return cam(t, x_left, y_top, zoom, rot, radius=radius, strength=strength, light=light, at=0.012, ax=0.012)

    # ============================================================ 1-2  HOOK (frame 0: question, the bills, $123,000)
    hk = hook(film, doc, "HOW MUCH DOES|A 1% FEE COST?", x=XL, y=TOP, w=3300, photo="P01", photo_max_h=1450,
              kicker="ON ONE 30-YEAR PLAN: ABOUT", payoff=dict(value=round(GAP, -3), prefix="$"),
              source="ILLUSTRATION  ·  ASSUMES 7% A YEAR BEFORE FEES")
    add(Txt("NOT FINANCIAL ADVICE", XL, hk.bottom + 230, 150, -1.0, rgb=S.mute, track=0.08))
    HB = hk.bottom + 290                             # bottom of the hook
    hcy, hh = (TOP + HB) / 2, HB - TOP
    q2 = hk.question[1]
    qs = q2._size(res)
    qw = text_width(res, q2.text, qs, "cond", 0.04)
    wa, wb = text_width(res, "A ", qs, "cond", 0.04), text_width(res, "A 1%", qs, "cond", 0.04)
    add(PenMark("ellipse", XL - qw / 2 + (wa + wb) / 2 + qs * 0.05, q2.y - qs * 0.36, (wb - wa) + qs * 0.42, qs * 1.0, t_in=W(1, "one") - 0.05,
                dur=0.45, width=26, seed=5, rot=-2, rgb=S.ink))
    ph_ = hk.photo
    pw_, phh = ph_.size_from(doc.meta)
    tiny = add(Tag("TINY?", XL + pw_ / 2 - 560, ph_.y + phh / 2 - 520, 360, W(1, "tiny") - 0.1, rot=-5, rgb=RED, text_rgb=(255, 250, 244), z=73))
    add(PenMark("strike", tiny.x, tiny.y + 225, 1100, 130, t_in=W(2, "cost") - 0.05, dur=0.26, width=36, seed=7, rot=-5, rgb=S.ink, z=74))
    ks = hk.kicker._size(res)
    add(PenMark("underline", XL, hk.kicker.y + ks * 0.24, hk.kicker.width(res), 30, t_in=W(2, "plan") - 0.1, dur=0.4, width=22, seed=3,
                rgb=S.ink))
    ny = hk.payoff_y - 430                            # the middle of the big number
    t123 = W(2, "hundred") - 0.05
    add(PenMark("ellipse", XL, ny, hk.payoff.width(res) + 420, 1120, t_in=t123, dur=0.55, width=28, seed=8, rot=-1.5, rgb=S.ink))
    cue("impact", 0.04, 0.45)
    cue("boom", t123 + 0.1, 0.4)
    film.shake(t123 + 0.1, 9, 0.3)
    z0 = cam.fit(3300, hh, 0.93)
    blk(0.0, XL, hcy, 3300, hh, z0, -0.5, strength=0.16)
    blk(W(1, "tiny") + 0.2, XL, hcy, 3300, hh, z0 * 1.025, -0.3, strength=0.2)
    blk(L(2) + 0.1, XL, hcy + 10, 3300, hh, z0 * 1.04, -0.1, strength=0.22)
    blk(W(2, "it"), XL, hcy + 15, 3300, hh, z0 * 1.05, 0.0, strength=0.24)                # the whole hook holds, then a quick push
    ytop = q2.y + 195                                 # between the question's underline and the photo: a clean top edge
    cam(t123 + 0.5, XL + 30, ytop, 0.955, 0.3, radius=2900, light=(XL, ny), at=0.012)       # push in on the number
    cam(E(2) + 0.1, XL + 40, ytop, 0.975, 0.4, radius=2800, light=(XL, ny), at=0.012)
    add(Shade(XL - 1950, TOP - 300, XL + 1950, HB + 150, L(3) + 0.25, t_back))

    # ============================================================ 3-4  THE PLAN (top right)
    add(Tag("THE PLAN", LX, TOP + 20, 330, L(3) - 0.15, rgb=GOLD, align="left"))
    PW = 1350
    pph = PW * doc.meta["P02"]["h"] / doc.meta["P02"]["w"]
    add(Print("P02", XR + 980, TOP + 600 + pph / 2, PW, rot=1.5, t_in=L(3) - 0.1, pin=False, border=0.02))
    rows = [("STARTING SUM", "$10,000", W(3, "Ten")), ("EVERY MONTH", "+$500", W(3, "five")), ("KEPT UP FOR", "30 YEARS", W(3, "thirty"))]
    for r, (lab, val, tw_) in enumerate(rows):
        y = TOP + 840 + r * 900
        add(Txt(lab, LX, y, 215, tw_ - 0.25, rgb=S.mute, align="left", track=0.08))
        add(Txt(val, LX, y + 540, 560, tw_ - 0.06, rgb=S.ink, align="left", max_w=1900))
        cue("pop", tw_ - 0.06, 0.45)
    y7 = TOP + 600 + pph + 880                        # baseline of the 7%
    t7 = W(4, "seven") - 0.05
    add(Num(XR + 980, y7, 760, GROSS * 100, t7, dur=0.01, suffix="%", rgb=GOLD, hit=0.4))
    add(Txt("YEARLY RETURN", XR + 980, y7 + 300, 215, t7 + 0.2, rgb=S.ink, track=0.07, max_w=1500))
    add(Txt("ASSUMED, BEFORE FEES", XR + 980, y7 + 570, 215, W(4, "before") - 0.1, rgb=S.mute, track=0.06, max_w=1500))
    yv = max(TOP + 840 + 2 * 900 + 540, y7 + 570) + 420
    add(Txt("RETURNS VARY  ·  NOT GUARANTEED", XR, yv, 220, W(4, "Real") - 0.05, rgb=S.ink, track=0.07, type_on=0.4, max_w=3300))
    PB = yv + 120                                     # bottom of the plan
    pcy, phgt = (TOP + PB) / 2, PB - TOP
    zp = cam.fit(3450, phgt, 0.93)
    blk(L(3) + 0.4, XR - 25, pcy, 3450, phgt, zp, 0.3, strength=0.3)
    blk(W(3, "thirty") + 0.3, XR - 25, pcy + 20, 3450, phgt, zp * 1.02, 0.1, strength=0.3)
    blk(t7 + 0.45, XR - 25, pcy + 40, 3450, phgt, zp * 1.04, -0.1, strength=0.42, light=(XR + 700, y7 - 100), radius=2700)
    blk(E(4) + 0.05, XR - 25, pcy + 50, 3450, phgt, zp * 1.05, -0.2, strength=0.4, light=(XR + 300, y7 + 200), radius=3000)
    add(Shade(XR - 1950, TOP - 300, XR + 1950, PB + 100, L(5) + 0.2, t_back))
    assert PB + 150 < BASE - 5470, (PB, BASE)         # the plan stays out of the chart's widest frame

    # ============================================================ 5-11  THE SLICE CHART (bottom right)
    keep = [v * K for v in HP]
    cut = [0.0] + [(HF[i] - HF[i - 1]) * K for i in range(1, YEARS + 1)]          # each year's fee, to scale
    cum = [v * K for v in HF]                                                     # the pile so far, to scale
    t_s, t_e = W(5, "Every") + 0.2, W(6, "slice", 1) + 0.05
    times = [L(5) - 0.3] + [t_s + (t_e - t_s) * (i - 1) / (YEARS - 1) for i in range(1, YEARS + 1)]
    FLY = 0.65
    t_ch = L(5) - 0.4
    cols = add(SliceColumns(C0, BASE, PITCH, BARW, keep, cut, times, FX, [BASE - v for v in cum], t_in=t_ch, fly=FLY, land_w=FWD * 0.55,
                            ticks=[(0, "START"), (10, "YEAR 10"), (20, "YEAR 20"), (30, "YEAR 30")], st=S))
    solid, extra_h, lift_h = HIGH_PAID * K, (GAP - HIGH_PAID) * K, HIGH * K
    t_extra = W(8, "plus") + 0.05
    t_lift = L(9) + 0.05
    pile = add(SlicePile(FX, BASE, FWD, [(times[i] + FLY * 0.92, cum[i]) for i in range(1, YEARS + 1)],
                         extra=(t_extra, 0.9, extra_h), lift=(t_lift, 0.95, lift_h), t_in=t_ch, st=S))
    bx0, by0, bx1, by1 = pile.block()                 # the red block once it sits on the gold bar
    assert abs(by0 - hy(LOW)) < 1 and abs(by1 - hy(HIGH)) < 1                    # the pile fills the gap exactly
    add(Txt("THE FEES", FX, BASE + 70 + 185 * 0.74, 185, times[3], rgb=RED, track=0.06, t_out=t_lift - 0.3))
    add(Txt("FINAL POT", FX, BASE + 70 + 185 * 0.74, 185, t_lift + 0.75, rgb=S.ink, track=0.05, max_w=FWD + 20))
    # --- the notes at the top left of the chart
    for k_, note in enumerate(("ILLUSTRATION ONLY", "ASSUMES 7% A YEAR", "BEFORE FEES")):
        add(Txt(note, LX, BASE - 5060 + 195 * k_, 160, t_ch + 0.3 + 0.1 * k_, rgb=S.mute, align="left", track=0.08, max_w=1200, alpha=0.85))
    # --- 5: 1% of the balance, every year
    t1 = W(5, "one") - 0.05
    add(Num(LX - 10, BASE - 1770, 700, FEES["high"] * 100, t1, dur=0.01, suffix="%", rgb=RED, align="left", hit=0.4))
    add(Txt("OF YOUR BALANCE", LX, BASE - 1480, 215, W(5, "balance") - 0.2, rgb=S.ink, align="left", track=0.06))
    add(Txt("EVERY YEAR", LX, BASE - 1200, 215, L(5) + 0.05, rgb=S.mute, align="left", track=0.08))
    add(Txt("ILLUSTRATION ONLY", LX, BASE - 930, 135, L(5) + 0.3, rgb=S.mute, align="left", track=0.1, alpha=0.9))
    # --- 7-8: the pile, close
    PX = XR + 1170                                    # centre of the room above the pile (right of the last column)
    t62 = W(7, "sixty") - 0.05
    add(Txt("ILLUSTRATION  ·  7% A YEAR ASSUMED", PX, BASE - 1790, 110, L(7) + 0.2, rgb=S.mute, track=0.08, max_w=1120, t_out=t_lift - 0.35))
    add(Txt("FEES PAID", PX, BASE - 1490, 200, L(7) + 0.1, rgb=S.mute, track=0.1, t_out=t_lift - 0.35))
    add(Num(PX, BASE - 1120, 360, 62_000, t62, dur=0.01, prefix="$", suffix="+", rgb=RED, max_w=1120, hit=0.5, t_out=t_lift - 0.35))
    add(Txt("+ LOST GROWTH", PX, BASE - solid - extra_h - 130, 200, W(8, "growth") - 0.12, rgb=S.ink, track=0.06, max_w=1100,
            t_out=t_lift - 0.35))
    # --- 9: the final balance lifts the pile
    t564 = W(9, "five") - 0.05
    yH, yL = hy(HIGH), hy(LOW)
    n564 = add(Num(LX - 10, yH + 210, 600, HIGH / 1e3, t564, dur=0.01, rgb=GOLD, align="left", hit=0.45, fmt=lambda v: f"${v:.0f}K"))
    add(Txt("AT A 1% FEE", LX, yH + 505, 235, L(9) + 0.2, rgb=GOLD, align="left", track=0.07, max_w=1180))
    add(Level(LX + n564.width(res) + 110, bx0 - 20, yH, t564 + 0.1, GOLD, width=9, alpha=0.75))
    # --- 10: the same plan at 0.05%
    t_env = W(10, "five") + 0.15
    t687 = W(10, "six") - 0.05
    xs = [col_x(i) for i in range(YEARS + 1)]
    env = add(Envelope(xs, [hy(v) for v in LP], [hy(v) for v in HP], BARW, bx1, t_env, max(1.0, t687 + 0.15 - t_env)))
    add(Txt("AT A 0.05% FEE", LX, yL - 345, 235, W(10, "five") - 0.1, rgb=S.ink, align="left", track=0.07, max_w=1180))
    n687 = add(Num(LX - 10, yL + 210, 600, LOW / 1e3, t687, dur=0.01, rgb=S.ink, align="left", hit=0.5, fmt=lambda v: f"${v:.0f}K"))
    add(Level(LX + n687.width(res) + 110, xs[-1] - 60, yL, t687 + 0.1, S.mute, width=8, dash=(40, 40), alpha=0.7))
    # --- 11: the gap
    tg = W(11, "gap") - 0.1
    t18 = W(11, "eighteen") - 0.05
    add(Bracket(bx1 + 50, by0 + 10, by1 - 10, 90, tg, S.ink))
    add(Num(FX, (by0 + by1) / 2 + 85, 240, GAP / 1e3, tg + 0.12, dur=0.01, rgb=(255, 250, 244), fmt=lambda v: f"${v:.0f}K", max_w=FWD - 90,
            sfx=False))
    TX = XR + 1000                                    # the 18% over the bar
    add(Num(TX, yL - 520, 640, round(SHARE * 100), t18, dur=0.01, suffix="%", rgb=RED, hit=0.55))
    add(Txt("OF THE FINAL POT", TX, yL - 190, 200, W(11, "pot") - 0.2, rgb=S.ink, track=0.07, max_w=1330))
    cue("boom", t18 + 0.05, 0.35)

    # --- the camera on the chart
    def wide(t, zoom=0.81, rot=0.0, strength=0.3, light=None, radius=3600):
        """The whole chart: its ground line at 64.5 % of the frame height, so the notes at the top are in
        (zoom 0.825 at most, or the top note is cut)."""
        return cam(t, XR - 25, BASE, zoom, rot, radius=radius, strength=strength, light=light or (XR, BASE - 1800), at=0.645, ax=0.44)

    def low(t, zoom, rot=0.0, strength=0.36, light=None, radius=2600):
        """The lower part of the chart, closer: the ground line at 64 % of the frame, the left labels just inside."""
        return cam(t, LX - 130, BASE, zoom, rot, radius=radius, strength=strength, light=light, at=0.64, ax=0.012)
    low(L(5) + 0.4, 1.4, 0.2, light=(XR - 900, BASE - 900))                                             # 5 the columns start
    low(t1 + 0.35, 1.5, 0.1, light=(XR - 1000, BASE - 1200))
    corner(W(6, "thin") + 0.35, LX - 110, BASE - 2540, 1.72, -0.3, light=(XR - 700, BASE - 900), radius=1900)   # 6 a thin slice, close
    corner(W(6, "slice") + 0.3, LX - 100, BASE - 2540, 1.78, -0.2, light=(XR - 500, BASE - 1000), radius=1900)
    wide(W(6, "grows") + 0.25, 0.806, 0.2, light=(XR + 500, BASE - 1900), strength=0.34)                # ... and it grows
    wide(E(6) + 0.1, 0.82, 0.3, light=(XR + 700, BASE - 1700), strength=0.36)
    cam(L(7) + 0.5, PX, BASE, 1.72, -0.3, radius=1600, strength=0.5, light=(PX, BASE - 700), at=0.62, ax=0.44)   # 7 the pile
    cam(t62 + 0.45, PX, BASE, 1.8, -0.1, radius=1550, strength=0.5, light=(PX, BASE - 800), at=0.62, ax=0.44)
    cam(W(8, "growth") + 0.3, PX, BASE, 1.86, 0.1, radius=1550, strength=0.5, light=(PX, BASE - 700), at=0.62, ax=0.44)
    cam(E(8) + 0.1, PX, BASE, 1.88, 0.2, radius=1550, strength=0.5, light=(PX, BASE - 700), at=0.62, ax=0.44)
    wide(L(9) + 0.75, 0.805, 0.1, light=(XR + 300, yH + 500), strength=0.32)                            # 9 the bar lifts the pile
    wide(t564 + 0.5, 0.814, -0.1, light=(XR - 200, yH + 300), strength=0.36, radius=3400)
    wide(E(9) + 0.1, 0.822, -0.2, light=(XR - 200, yH + 300), strength=0.36, radius=3400)
    corner(t_env + 0.6, LX - 240, BASE - 5260, 0.92, 0.0, light=(XR - 200, yL + 900), radius=3300, strength=0.36)   # 10 the dashed line climbs
    corner(t687 + 0.45, LX - 230, BASE - 5260, 0.955, 0.2, light=(XR, yL + 300), radius=3200, strength=0.38)
    corner(E(10) + 0.05, LX - 230, BASE - 5260, 0.965, 0.2, light=(XR, yL + 300), radius=3200, strength=0.38)
    corner(tg + 0.5, XR - 420, BASE - 5080, 1.3, -0.2, light=(TX, yL + 100), radius=1900, strength=0.5)  # 11 the gap, close
    corner(t18 + 0.45, XR - 400, BASE - 5080, 1.36, -0.3, light=(TX, yL - 100), radius=1800, strength=0.5)
    corner(E(11) + 0.1, XR - 400, BASE - 5080, 1.38, -0.3, light=(TX, yL - 100), radius=1800, strength=0.5)

    # ============================================================ 12-13  THE RULE (bottom left)
    RY = HB + 950                                     # top of the cluster
    cue("riser", L(12) - 0.9, 0.35, dur=0.85)
    add(Txt("1% A YEAR", XL, RY + 540, 620, L(12) - 0.1, rgb=RED, track=0.05))
    add(Flow([(XL, RY + 650), (XL, RY + 880)], W(12, "called") - 0.1, dur=0.35, width=26, rgb=GOLD, tokens=False, sound="slide", gain=0.25))
    es = fit(res, "EXPENSE RATIO", 3050, "cond", 0.04, cap=640)
    ey = RY + 1000 + es * 0.86                        # baseline: the gold block's top edge is at RY + 1000
    add(BigText("EXPENSE RATIO", XL, ey, es, W(12, "expense") - 0.1, rgb=NAVY, grunge=False, shadow=False, bar=GOLD, bar_h=0.92, hit=0.5))
    SW, SH = 2750, 2100
    sy = ey + es * 0.07 + 300 + SH / 2
    sheet = add(FactSheet(XL, sy, SW, SH, -1.5, L(12) + 0.3, "FUND FACT SHEET", "ILLUSTRATION", "EXPENSE RATIO", "1.00%", rows=4, row_i=1))
    rx, ry = sheet.row_xy()
    add(PenMark("highlight", rx, ry, SW * 0.9, 0, t_in=W(13, "fund") - 0.1, dur=0.45, width=sheet.row_h * 0.8, seed=6, rot=-1.5))
    (vx, vy), vw = sheet.value_xy(res)
    add(PenMark("ellipse", vx, vy, vw + 330, sheet.row_h * 1.25, t_in=W(13, "sheet") + 0.12, dur=0.4, width=24, seed=9, rot=-3, rgb=(196, 34, 28)))
    add(Tag("CHECK FIRST", XL + 560, sy + SH / 2 - 330, 330, W(13, "before") - 0.08, rot=3, rgb=RED, text_rgb=(255, 250, 244), z=73))
    RB = sy + SH / 2 + 160                            # bottom of the cluster
    corner(L(12) + 0.45, XL - 1900, RY - 200, 0.93, 0.3, light=(XL, RY + 600), radius=1500, strength=0.6)       # the sheet waits in the half-light
    corner(W(12, "expense") + 0.5, XL - 1890, RY - 200, 0.95, 0.1, light=(XL, RY + 1000), radius=1500, strength=0.6)
    corner(L(13) + 0.4, XL - 1890, RY - 200, 0.96, -0.1, light=(XL, sy - 200), radius=2600, strength=0.42)
    corner(W(13, "sheet") + 0.5, XL - 1885, RY - 200, 0.985, -0.2, light=(rx + 200, ry + 200), radius=2500, strength=0.45)
    corner(W(13, "invest") + 0.05, XL - 1880, RY - 200, 1.0, -0.3, light=(rx + 200, ry + 200), radius=2500, strength=0.45)

    # ============================================================ 13 (end)  the whole board; the question returns (loop)
    end_card(film, doc, "HOW MUCH DOES A 1% FEE COST?", (XL - 1780, TOP - 50, XR + 1790, max(RB, BASE + 330)),
             t_move=E(13) + 0.1, t_in=W(13, "because") - 0.15, sub="CHECK THE EXPENSE RATIO", rgb=GOLD, text_rgb=NAVY,
             light=((bx0 + bx1) / 2 - 900, yL + 900))
    if "--report" in sys.argv:
        print(T.report())
    return film
