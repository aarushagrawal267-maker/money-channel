"""090 REAL HOURLY WAGE: HOW A $60K SALARY BECOMES $18/HOUR.  Vertical Short (1080x1920), studio look, berry accent.
Remake of 019_real_hourly_wage: every number comes from pipeline/specs/019_real_hourly_wage.py (its arithmetic is
repeated below and re-asserted; see script.json fact_notes).

One light studio board, one camera. The centrepiece is THE WAGE EQUATION (bottom left): three columns,

        MONEY YOU KEEP   ÷   HOURS IT TAKES   =   YOUR WAGE PER HOUR

each drawn to its own scale and each keeping a dashed outline of where it started. Taxes break the top fifth
off the money column; the commute and the unpaid extras drop berry hour blocks onto the hours column; the
cost of going to work flies off the money column in three thin slices into a WORK COSTS note. At every
change the wage column sinks a step (to scale, unlabelled), until it turns berry at $18.15 under the
outline of the $28.85 it showed on paper.

      HOOK  question, office photo,              THE JOB  laptop photo, three tags;
            $28.85 ON PAPER | $18.15 REAL               THE RULE  MONEY KEPT / HOURS IT REALLY TAKES
                                                    ^
      THE WAGE EQUATION  note, three columns   ->  THE GADGET  $300 sticker, 10.4 vs 16.5 hour rows

World units are 4K px at zoom 1; a vertical frame at zoom z shows 3840/z x 6827/z. kit.Cam keeps every hero in
the top 70 % / left 88 % of the frame; kit.CaptionBand keeps the caption band clean. Every time comes from the
voice (kit.Timing: heard word times), so a new take re-times the film.

Items written here (not in the kit; reusable): MoneyColumn (a column whose top slice changes colour, breaks
off and falls, and whose thin slices fly off to targets one by one; dashed outline of the full height),
HourColumn (a column of one block per hour; groups of blocks drop onto its top), StepColumn (a column that
sinks in steps to scale under its dashed outline, then changes colour), Sticky (a sticky note whose rows
write on and whose total lands), HourRow (a row of hour blocks that fills to a fractional count), Starburst
(a price sticker that slaps on), Bracket (a vertical square bracket). Veil is copied from 080.
"""
import math
import pathlib
import sys

import skia

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "_kit"))    # films/_kit
import kit                                                                       # noqa: E402
from kit import GOLD, NAVY, Cam, CaptionBand, Num, Tag, Timing, Txt, end_card, fit, put, shade_of  # noqa: E402
from engine import (Film, Item, PenMark, Print, clamp, draw_text, ease_in_out, ease_out_back,  # noqa: E402
                    ease_out_cubic, paint, partial_path, ramp, text_width, tile_image)

# ------------------------------------------------------------------ facts: copied from pipeline/specs/019_real_hourly_wage.py
SALARY, PAID_H = 60_000, 40          # salary per year, paid hours per week
TAX = 0.20                           # example all-in tax rate (income + payroll); varies by person and state
COMMUTE_H, EXTRA_H = 4, 3            # hours/week: commute (~48 min/day) + unpaid extras (early emails, staying late)
COSTS = {"GAS / TRANSIT": 30, "LUNCHES OUT": 30, "CLOTHES & OTHER": 10}   # $ per week

week_gross = SALARY / 52
headline = week_gross / PAID_H
take_home_y = SALARY * (1 - TAX)
week_net = week_gross * (1 - TAX)
cost_w = sum(COSTS.values())
real_h = PAID_H + COMMUTE_H + EXTRA_H
real = (week_net - cost_w) / real_h
gadget_h = 300 / real
paper_h = 300 / headline

assert round(headline, 2) == 28.85            # "almost twenty-nine dollars an hour"
assert take_home_y == 48_000                  # "forty-eight thousand"
assert real_h == 47                           # "forty-seven hours"
assert cost_w == 70                           # "seventy dollars a week"
assert 18 < real < 18.5, real                 # "about eighteen dollars"
assert round(real, 2) == 18.15                # on screen $18.15 (the old description's figure)
assert 1 - real / headline > 1 / 3            # "over a third less"
assert 16 < gadget_h < 17 and round(gadget_h, 1) == 16.5     # "over sixteen" / on screen 16.5 HRS
assert 10 < paper_h < 11 and round(paper_h, 1) == 10.4       # "doesn't cost ten hours" (10.4 at the paper rate)
# the wage column's steps (drawn to scale, never typed): the old spec's own formula after each change
STEPS = [week_gross * (1 - TAX) / PAID_H,                          # after tax
         week_net / (PAID_H + COMMUTE_H),                          # + the commute
         week_net / real_h,                                        # + the unpaid extras
         real]                                                     # - the cost of going to work
assert all(a > b for a, b in zip([headline] + STEPS, STEPS))       # it only ever sinks
assert abs(COMMUTE_H * 60 / 5 - 48) < 1e-9                         # "about 48 min a day" (old spec comment)

# ------------------------------------------------------------------ the look
LOOK = "studio"
INK = (16, 28, 50)                                # brand navy as the ink of a light board
MUTE = (96, 104, 118)
BERRY = (204, 34, 100)                            # the one accent: what the job really takes; fills
BERRY_T = (176, 20, 84)                           # the same, dark enough to be type
GREENF = (34, 170, 96)                            # money: fills
GREEN_T = (14, 120, 66)                           # money: type
HOURF = (52, 74, 112)                             # paid hours
SOFT = (92, 104, 126)                             # the wage on paper
NOTE = (255, 236, 150)                            # sticky-note yellow
WHITE = (255, 255, 255)

# ------------------------------------------------------------------ the board
XL, XR = -2300, 2300                              # column centres
TOP = -6700
CW, CWW = 760, 1000                               # equation columns: money / hours width, wage width
XM, XH, XW = XL - 1300, XL - 120, XL + 1180       # money, hours, wage column centres
H_M = 2700                                        # $60,000
KM = H_M / SALARY
UNIT = 70                                         # one hour
H_W = 2700                                        # $28.85
KW = H_W / headline


# ------------------------------------------------------------------ custom items
class Veil(Item):
    """Lets an old cluster sink back into the board: the board's own texture is drawn over a world rectangle
    (no dark patch, which a dim-coloured Shade leaves on a light board). t_out lifts it. (Same item as in 080.)"""
    z = 90

    def __init__(self, film, x0, y0, x1, y1, t_in, t_out=None, strength=0.9, dur=0.5):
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


def _dashed_rect(c, rect, rgb, a, width=10, dash=(46, 30)):
    p = paint(rgb, a, stroke=width)
    p.setPathEffect(skia.DashPathEffect.Make(list(dash), 0))
    c.drawRect(rect, p)


def _bar(c, rect, rgb, a, radius=14):
    kit._grad_bar(c, rect, rgb, a, radius=radius)


def _lerp(c0, c1, u):
    return tuple(int(a + (b - a) * u) for a, b in zip(c0, c1))


class MoneyColumn(Item):
    """A column of height h_full on a base line, with a dashed outline of its full height. At t_mark the top
    `cut_h` turns cut_rgb (with two lines of type inside); at t_cut that slice breaks off and falls away to
    the left. slivers = [(h, t, (tx, ty))]: at each t the next thin slice off the top flies to (tx, ty)."""
    z = 20

    def __init__(self, x, base, w, h_full, t_in, cut_h, t_mark, t_cut, slivers, label=("", ""), rgb=GREENF, cut_rgb=BERRY,
                 ghost_rgb=MUTE, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.base, self.w, self.h_full, self.cut_h = x, base, w, h_full, cut_h
        self.t_mark, self.t_cut, self.slivers, self.label = t_mark, t_cut, slivers, label
        self.rgb, self.crgb, self.grgb = rgb, cut_rgb, ghost_rgb

    def top(self, t=1e9):
        h = self.h_full - (self.cut_h if t >= self.t_cut else 0)
        for sh, ts, _ in self.slivers:
            if t >= ts:
                h -= sh
        return self.base - h

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w / 2 - 1600, self.base - self.h_full - 2400, self.x + self.w / 2 + 300, self.base + 1300)

    def cues(self):
        out = [("snip", self.t_cut, 0.6, {}), ("slide", self.t_cut + 0.05, 0.35, {}), ("pencil", self.t_mark, 0.35, {"dur": 0.25})]
        return out + [("snip", ts, 0.35, {}) for _, ts, _ in self.slivers]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x0, w, base = self.x - self.w / 2, self.w, self.base
        grow = ease_out_cubic(ramp(t, self.t_in, 0.6))
        _dashed_rect(c, skia.Rect.MakeLTRB(x0 - 14, base - self.h_full - 14, x0 + w + 14, base), self.grgb, 0.75 * a * grow)
        h_now = (base - self.top(t)) * grow
        _bar(c, skia.Rect.MakeLTRB(x0, base - h_now, x0 + w, base), self.rgb, a)
        top_full = base - self.h_full
        # the slice, before it breaks off
        if self.t_mark <= t < self.t_cut:
            u = ramp(t, self.t_mark, 0.25)
            r = skia.Rect.MakeLTRB(x0, top_full, x0 + w, top_full + self.cut_h)
            c.drawRect(r, paint(_lerp(self.rgb, self.crgb, u), a))
            c.drawLine(x0 - 30, r.bottom(), x0 + w + 30, r.bottom(), paint(WHITE, a * u, stroke=12))
            self._slice_text(c, res, x0, top_full, a * ramp(t, self.t_mark + 0.08, 0.25))
        if t >= self.t_cut:                                              # it falls away to the left
            u = ramp(t, self.t_cut, 0.85)
            if u < 1:
                e = u * u
                c.save()
                c.translate(x0 + w / 2 - 900 * ease_out_cubic(u), top_full + self.cut_h / 2 + 1500 * e)
                c.rotate(-28 * ease_out_cubic(u))
                al = a * (1 - ramp(u, 0.55, 0.45))
                c.drawRect(skia.Rect.MakeXYWH(-w / 2, -self.cut_h / 2, w, self.cut_h), paint(self.crgb, al))
                self._slice_text(c, res, -w / 2, -self.cut_h / 2, al)
                c.restore()
            fl = 1 - ramp(t, self.t_cut, 0.4)
            if fl > 0:
                c.drawCircle(x0 + w / 2, top_full + self.cut_h, 60 + 300 * (1 - fl), paint(self.crgb, 0.8 * a * fl, stroke=14))
        # the thin slices: each flashes, then flies to its target
        h = self.h_full - self.cut_h
        for sh, ts, (tx, ty) in self.slivers:
            y_top = base - h
            if ts - 0.3 <= t < ts:
                c.drawRect(skia.Rect.MakeLTRB(x0, y_top, x0 + w, y_top + sh), paint(self.crgb, a * ramp(t, ts - 0.3, 0.15)))
            elif ts <= t < ts + 0.6:
                u = ease_in_out(ramp(t, ts, 0.6))
                sx, sy = x0 + w / 2, y_top + sh / 2
                cx, cy = (sx + tx) / 2 - 300, min(sy, ty) - 500
                bx = (1 - u) ** 2 * sx + 2 * u * (1 - u) * cx + u * u * tx
                by = (1 - u) ** 2 * sy + 2 * u * (1 - u) * cy + u * u * ty
                ww = w * (1 - 0.7 * u)
                c.save(); c.translate(bx, by); c.rotate(-20 * math.sin(math.pi * u))
                c.drawRect(skia.Rect.MakeXYWH(-ww / 2, -max(sh, 22) / 2, ww, max(sh, 22)), paint(self.crgb, a * (1 - ramp(u, 0.85, 0.15))))
                c.restore()
            h -= sh

    def _slice_text(self, c, res, x0, y0, a):
        if a <= 0:
            return
        l1, l2 = self.label
        s1 = fit(res, l1, self.w * 0.84, "cond", 0.04, cap=self.cut_h * 0.5)
        s2 = fit(res, l2, self.w * 0.84, "cond", 0.08, cap=self.cut_h * 0.3)
        draw_text(c, res, l1, x0 + self.w / 2, y0 + self.cut_h * 0.56, s1, "cond", WHITE, a, 0.04, "center")
        draw_text(c, res, l2, x0 + self.w / 2, y0 + self.cut_h * 0.56 + s2 * 1.15, s2, "cond", WHITE, 0.95 * a, 0.08, "center")


class HourColumn(Item):
    """One block per hour, stacked on a base line: n0 blocks rise in at t_in; each group (dict n, t, text)
    drops its blocks onto the top at t, in add_rgb, with `text` set inside the group."""
    z = 20

    def __init__(self, x, base, w, unit, n0, groups, t_in, rgb=HOURF, add_rgb=BERRY, gap=10, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.base, self.w, self.unit, self.n0, self.groups = x, base, w, unit, n0, groups
        self.rgb, self.argb, self.gap = rgb, add_rgb, gap
        self.n = n0 + sum(g["n"] for g in groups)

    def top(self, t=1e9):
        n = self.n0 + sum(g["n"] for g in self.groups if t >= g["t"])
        return self.base - n * self.unit

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w / 2 - 300, self.base - self.n * self.unit - 1200, self.x + self.w / 2 + 300, self.base + 100)

    def cues(self):
        out = []
        for g in self.groups:
            out += [("tick", g["t"] + 0.3 + 0.06 * j, 0.35, {}) for j in range(g["n"])]
            out.append(("impact", g["t"] + 0.3, 0.3, {}))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.2)
        if a <= 0:
            return
        x0, w, u = self.x - self.w / 2, self.w, self.unit
        for i in range(self.n0):
            g = ease_out_cubic(ramp(t, self.t_in + 0.012 * i, 0.3))
            if g <= 0:
                continue
            y1 = self.base - i * u - self.gap / 2
            r = skia.Rect.MakeLTRB(x0, y1 - (u - self.gap) * g, x0 + w, y1)
            c.drawRoundRect(r, 8, 8, paint(self.rgb if (i // 8) % 2 == 0 else shade_of(self.rgb, 0.86), a))
        k = self.n0
        for gr in self.groups:
            for j in range(gr["n"]):
                tj = gr["t"] + 0.06 * j
                d = ramp(t, tj, 0.36)
                if d <= 0:
                    continue
                y1 = self.base - (k + j) * u - self.gap / 2
                drop = (1 - ease_out_back(d, 1.2)) * 900
                r = skia.Rect.MakeLTRB(x0, y1 - (u - self.gap) - drop, x0 + w, y1 - drop)
                c.drawRoundRect(r, 8, 8, paint(self.argb, a * ramp(t, tj, 0.1)))
            ta = ramp(t, gr["t"] + 0.32 + 0.06 * gr["n"], 0.25)
            if ta > 0 and gr.get("text"):
                gy0, gy1 = self.base - (k + gr["n"]) * u, self.base - k * u
                s = fit(res, gr["text"], w * 0.8, "cond", 0.04, cap=(gy1 - gy0) * 0.66)
                draw_text(c, res, gr["text"], self.x, (gy0 + gy1) / 2 + s * 0.36, s, "cond", WHITE, a * ta, 0.04, "center")
            k += gr["n"]


class StepColumn(Item):
    """A column that starts at h_full and sinks in steps [(t, h)] to scale; its dashed outline keeps the
    full height and the emptied part is lightly hatched. At t_turn it changes colour to turn_rgb."""
    z = 20

    def __init__(self, x, base, w, h_full, steps, t_in, t_turn, rgb=SOFT, turn_rgb=BERRY, ghost_rgb=MUTE, hatch_rgb=BERRY, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.base, self.w, self.h_full, self.steps, self.t_turn = x, base, w, h_full, steps, t_turn
        self.rgb, self.trgb, self.grgb, self.hrgb = rgb, turn_rgb, ghost_rgb, hatch_rgb

    def h(self, t):
        h = self.h_full
        for ts, hs in self.steps:
            h = h + (hs - h) * ease_in_out(ramp(t, ts, 0.45))
        return h

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w / 2 - 300, self.base - self.h_full - 1100, self.x + self.w / 2 + 300, self.base + 100)

    def cues(self):
        return [("slide", ts, 0.3, {}) for ts, _ in self.steps] + [("impact", self.t_turn, 0.35, {})]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x0, w, base = self.x - self.w / 2, self.w, self.base
        grow = ease_out_cubic(ramp(t, self.t_in, 0.6))
        h = self.h(t) * grow
        top_full = base - self.h_full * grow
        empty = skia.Rect.MakeLTRB(x0, top_full, x0 + w, base - h)
        if empty.height() > 4 and t > self.steps[0][0]:
            c.save(); c.clipRect(empty, skia.ClipOp.kIntersect, True)
            c.drawRect(empty, paint(self.hrgb, 0.07 * a))
            hp = paint(self.hrgb, 0.22 * a, stroke=8)
            xx = x0 - empty.height()
            while xx < x0 + w:
                c.drawLine(xx, empty.bottom(), xx + empty.height(), empty.top(), hp); xx += 70
            c.restore()
        _dashed_rect(c, skia.Rect.MakeLTRB(x0 - 14, top_full - 14, x0 + w + 14, base), self.grgb, 0.75 * a * grow)
        rgb = _lerp(self.rgb, self.trgb, ramp(t, self.t_turn, 0.35))
        _bar(c, skia.Rect.MakeLTRB(x0, base - h, x0 + w, base), rgb, a)
        for ts, _ in self.steps:                                         # a flash on the new top at each step
            fl = ramp(t, ts + 0.3, 0.5)
            if 0 < fl < 1:
                c.drawLine(x0 - 40, base - h, x0 + w + 40, base - h, paint(self.hrgb, a * (1 - fl), stroke=16))
        fl = ramp(t, self.t_turn, 0.5)
        if 0 < fl < 1:
            c.drawRect(skia.Rect.MakeLTRB(x0, base - h, x0 + w, base), paint(WHITE, 0.45 * (1 - fl) * a))


class Sticky(Item):
    """An illustrative sticky note (drawn in code, labelled EXAMPLE): a title, rows (label, value, t) that
    write on, a rule and a total (text, t) that lands in the accent. row_xy(i) = the value's position."""
    z = 30

    def __init__(self, x, y, w, h, rot, t_in, title, note, rows, total, row_size=170, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.w, self.h, self.rot = x, y, w, h, rot
        self.title, self.note, self.rows, self.total, self.rs = title, note, rows, total, row_size
        self.pad = w * 0.075

    def _ry(self, i):
        return -self.h / 2 + self.h * (0.37 + 0.14 * i)

    def row_xy(self, i):
        dx, dy = self.w / 2 - self.pad - self.rs * 0.9, self._ry(i) - self.rs * 0.35
        r = math.radians(self.rot)
        return self.x + dx * math.cos(r) - dy * math.sin(r), self.y + dx * math.sin(r) + dy * math.cos(r)

    def bounds(self, res):
        r = max(self.w, self.h) * 0.75 + 200
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def cues(self):
        return [("pop", self.t_in, 0.7, {})] + [("pencil", tr, 0.4, {"dur": 0.3}) for _, _, tr in self.rows] + \
               [("impact", self.total[1], 0.4, {})]

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, 0.4))
        a = ramp(t, self.t_in, 0.1) * self.fade(t)
        if a <= 0:
            return
        W, H, p = self.w, self.h, self.pad
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot + 4 * (1 - u)); s = 1.12 - 0.12 * u; c.scale(s, s)
        c.drawRect(skia.Rect.MakeXYWH(-W / 2 + 14, -H / 2 + 34, W, H), paint((0, 0, 0), 0.16 * a, blur=30))
        g = skia.GradientShader.MakeLinear([skia.Point(0, -H / 2), skia.Point(0, H / 2)],
                                           [skia.Color(*NOTE, int(255 * a)), skia.Color(*shade_of(NOTE, 0.93), int(255 * a))])
        bp = skia.Paint(AntiAlias=True); bp.setShader(g)
        c.drawRect(skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), bp)
        c.drawRect(skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H * 0.07), paint(shade_of(NOTE, 0.88), 0.6 * a))    # the glue strip
        ts = H * 0.13
        draw_text(c, res, self.title, -W / 2 + p, -H / 2 + H * 0.22, ts, "cond", INK, a, 0.05, "left")
        draw_text(c, res, self.note, W / 2 - p, -H / 2 + H * 0.22, ts * 0.7, "cond", BERRY_T, a, 0.1, "right")
        c.drawLine(-W / 2 + p, -H / 2 + H * 0.27, W / 2 - p, -H / 2 + H * 0.27, paint(INK, 0.5 * a, stroke=6))
        rs = min([self.rs] + [fit(res, lab + "  " + val, W - 2 * p, "cond", 0.05) for lab, val, _ in self.rows])
        for i, (lab, val, tr) in enumerate(self.rows):
            ra = ramp(t, tr, 0.25)
            if ra <= 0:
                continue
            yy = self._ry(i)
            rev = len(lab) * ramp(t, tr, 0.3) + 0.999
            draw_text(c, res, lab, -W / 2 + p, yy, rs, "cond", INK, a * ra, 0.05, "left", rev)
            draw_text(c, res, val, W / 2 - p, yy, rs, "cond", INK, a * ramp(t, tr + 0.2, 0.2), 0.05, "right")
        tt = self.total[1]
        if t >= tt - 0.3:
            yl = self._ry(len(self.rows)) - self.rs * 0.55
            lu = ease_out_cubic(ramp(t, tt - 0.3, 0.3))
            c.drawLine(-W / 2 + p, yl, -W / 2 + p + (W - 2 * p) * lu, yl, paint(INK, a, stroke=10))
            if t >= tt:
                ts2 = self.rs * 1.45
                pop = 1 + 0.18 * (1 - ease_out_cubic(ramp(t, tt, 0.4)))
                yy = yl + ts2 * 1.05
                c.save(); c.translate(W / 2 - p, yy - ts2 * 0.35); c.scale(pop, pop)
                draw_text(c, res, self.total[0], 0, ts2 * 0.35, ts2, "cond", BERRY_T, a, 0.04, "right")
                c.restore()
                draw_text(c, res, "=", -W / 2 + p, yy, ts2 * 0.8, "cond", INK, a * ramp(t, tt, 0.2), 0.04, "left")
        c.restore()


class HourRow(Item):
    """A row of hour blocks (cell wide, h tall, from x0) that fills to `value` blocks between t_in and
    t_in + dur; the last block is drawn partly filled. width() = the filled length."""
    z = 20

    def __init__(self, x0, y, cell, h, value, t_in, dur=0.7, rgb=SOFT, gap=22, ghost=True, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x0, self.y, self.cell, self.hh, self.value, self.dur, self.rgb, self.gap, self.ghost = x0, y, cell, h, value, dur, rgb, gap, ghost

    def end_x(self):
        full = int(self.value)
        return self.x0 + full * self.cell + (self.value - full) * (self.cell - self.gap)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 100, self.y - 200, self.x0 + math.ceil(self.value) * self.cell + 200, self.y + self.hh + 200)

    def cues(self):
        n = math.ceil(self.value)
        return [("tick", self.t_in + self.dur * i / n, 0.22, {}) for i in range(0, n, 2)]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in - 0.3, 0.3)
        if a <= 0:
            return
        n = math.ceil(self.value)
        filled = self.value * ease_out_cubic(ramp(t, self.t_in, self.dur))
        for i in range(n):
            x = self.x0 + i * self.cell
            cw = self.cell - self.gap
            frac = clamp(min(1.0, self.value - i))
            if self.ghost:
                _dashed_rect(c, skia.Rect.MakeXYWH(x, self.y, cw * frac, self.hh), MUTE, 0.45 * a, width=6, dash=(24, 18))
            f = clamp(filled - i)
            if f <= 0:
                continue
            f = min(f, frac)
            pop = 1 + 0.25 * (1 - ease_out_cubic(clamp((filled - i) * 2)))
            r = skia.Rect.MakeXYWH(x, self.y + self.hh * (1 - pop) / 2, cw * f, self.hh * pop)
            c.drawRoundRect(r, 8, 8, paint(self.rgb, a))


class Starburst(Item):
    """A price sticker that slaps onto the board: a many-pointed star in rgb with `text` in text_rgb."""
    z = 30

    def __init__(self, x, y, r, t_in, text, rgb=GOLD, text_rgb=INK, points=18, rot=-8, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.r, self.text, self.rgb, self.trgb, self.points, self.rot = x, y, r, text, rgb, text_rgb, points, rot
        p = skia.Path()
        for i in range(points * 2 + 1):
            ang = math.pi * i / points
            rr = r if i % 2 == 0 else r * 0.84
            (p.moveTo if i == 0 else p.lineTo)(rr * math.cos(ang), rr * math.sin(ang))
        p.close()
        self.path = p

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.r * 1.6, self.y - self.r * 1.6, self.x + self.r * 1.6, self.y + self.r * 1.6)

    def cues(self):
        return [("stamp", self.t_in, 0.7, {})]

    def shakes(self):
        return [(self.t_in + 0.08, 8, 0.25)]

    def draw(self, c, res, t):
        u = ramp(t, self.t_in, 0.22)
        if u <= 0:
            return
        a = self.fade(t) * min(1, u * 3)
        s = 1.45 - 0.45 * ease_out_back(u, 1.6)
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot - 14 * (1 - ease_out_cubic(u))); c.scale(s, s)
        c.save(); c.translate(16, 34); c.drawPath(self.path, paint((0, 0, 0), 0.18 * a, blur=26)); c.restore()
        c.drawPath(self.path, paint(self.rgb, a))
        c.drawCircle(0, 0, self.r * 0.70, paint(shade_of(self.rgb, 0.86), a, stroke=12))
        ts = fit(res, self.text, self.r * 1.18, "cond", 0.03, cap=self.r * 0.72)
        draw_text(c, res, self.text, 0, ts * 0.36, ts, "cond", self.trgb, a, 0.03, "center")
        c.restore()


class Bracket(Item):
    """A vertical square bracket that draws on: from (x, y0) out by `depth` (negative = to the left),
    down to y1 and back."""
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


# ------------------------------------------------------------------ the film
def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    film = Film(doc.duration, fps=30, look=LOOK)
    S = kit.use_look(LOOK)
    kit._cur.update(ink=INK, mute=MUTE, accent=BERRY_T, good=GREEN_T, bad=BERRY_T)   # this film's colours for every kit item
    film.look["vignette"] = 0.26
    film.fade_in, film.fade_out = 0.0, 0.0                # light look: no fade to black on the loop
    add, cue = film.add, film.cue
    cam = Cam(film, "short")
    res = doc.res()
    add(CaptionBand(film))
    t_back = L(15) + 0.05                                 # every Veil lifts here: the board comes back for the pull-back

    def blk(t, x, y, w, h, zoom, rot=0.0, strength=0.22, radius=None, light=None):
        """A block centred in the safe box at a zoom, with a wide, gentle light."""
        return cam(t, x, y, zoom, rot, radius=radius or max(w, h) * 1.1, strength=strength, light=light, at=0.35, ax=0.44)

    def tw(text, size, track=0.04):
        return text_width(res, text, size, "cond", track)

    # ============================================================ 1-2  HOOK (frame 0)
    HW = 3300
    qlines = ["WHAT'S YOUR REAL", "HOURLY WAGE?"]
    qs = min(fit(res, ln, HW, "cond", 0.04, cap=760) for ln in qlines)
    cur = TOP
    qy = []
    for i, ln in enumerate(qlines):
        cur += qs * (0.80 if i == 0 else 1.0)
        qy.append(cur)
        add(Txt(ln, XL, cur, qs, -2.0, rgb=BERRY_T if i == 1 else INK))
    add(PenMark("underline", XL, cur + qs * 0.15, tw(qlines[1], qs) * 1.02, qs * 0.05, t_in=0.06, dur=0.5, width=max(20, qs * 0.04),
                seed=2, rgb=BERRY))
    cur += qs * 0.32
    PW1 = 3000
    ph1 = PW1 * doc.meta["P01"]["h"] / doc.meta["P01"]["w"]
    add(Print("P01", XL, cur + 60 + ph1 / 2, PW1, rot=-0.8, t_in=-1.0, pin=False, border=0.02, sfx=False))
    cur += ph1 + 60 + 40
    ks = 260
    cur += ks * 1.35
    kicker = "ON A $60,000 SALARY"
    add(Txt(kicker, XL, cur, ks, -1.0, rgb=INK, track=0.06))
    kw_ = tw(kicker, ks, 0.06)
    w60a = tw("ON A ", ks, 0.06)
    w60b = tw("ON A $60,000", ks, 0.06)
    add(PenMark("underline", XL - kw_ / 2 + (w60a + w60b) / 2, cur + 40, (w60b - w60a) * 1.05, 24, t_in=W(1, "Sixty") + 0.05, dur=0.35,
                width=22, seed=3, rgb=GREENF))
    ls = 220
    ns = 800
    hw = HW / 2 - 90
    xl_, xr_ = XL - HW / 4 - 20, XL + HW / 4 + 20
    cur += ls * 1.9
    add(Txt("ON PAPER", xl_, cur, ls, -1.0, rgb=MUTE, track=0.08))
    add(Txt("REAL", xr_, cur, ls, -1.0, rgb=BERRY_T, track=0.08))
    cur += ns * 0.98
    ny = cur
    n_paper = add(Num(xl_, ny, ns, headline, -1.0, decimals=2, prefix="$", rgb=INK, max_w=hw, sfx=False))
    n_real = add(Num(xr_, ny, ns, real, -1.0, decimals=2, prefix="$", rgb=BERRY_T, max_w=hw, sfx=False))
    add(kit._Rule(XL, ny - ns * 0.95, XL, ny + 40, -1.0, (170, 172, 178), 10))
    ss = 165
    cur += ss * 1.7
    add(Txt("$60,000 ÷ (40 HRS × 52 WEEKS)", xl_, cur, ss, -1.0, rgb=MUTE, track=0.05, max_w=hw))
    add(Txt("AFTER TAX, TIME AND COSTS", xr_, cur, ss, -1.0, rgb=BERRY_T, track=0.05, max_w=hw))
    cur += ss * 1.9
    add(Txt("EXAMPLE  ·  20% TAX, 7 EXTRA HRS AND $70 COSTS A WEEK", XL, cur, 160, -1.0, rgb=MUTE, track=0.06, max_w=HW))
    HB = cur + 90                                         # bottom of the hook
    hcy, hh = (TOP + HB) / 2, HB - TOP
    pw_ = n_paper.width(res)
    nyc = ny - ns * 0.36
    t29 = W(1, "twenty") - 0.05
    add(PenMark("ellipse", xl_, nyc, pw_ + 330, ns * 1.18, t_in=t29, dur=0.45, width=26, seed=8, rot=-2, rgb=INK))
    add(PenMark("strike", xl_, nyc, pw_ + 160, 120, t_in=W(2, "Or") - 0.05, dur=0.25, width=34, seed=7, rot=-4, rgb=BERRY))
    rw_ = n_real.width(res)
    add(PenMark("ellipse", xr_, nyc, rw_ + 330, ns * 1.18, t_in=W(2, "it") - 0.12, dur=0.4, width=28, seed=5, rot=2, rgb=BERRY))
    cue("impact", 0.04, 0.45)
    cue("impact", W(2, "it"), 0.35)
    z0 = cam.fit(HW, hh, 0.93)
    blk(0.0, XL, hcy, HW, hh, z0, -0.4, strength=0.14)
    blk(W(1, "Sixty") + 0.4, XL, hcy + 20, HW, hh, z0 * 1.02, -0.2, strength=0.16)
    blk(W(1, "twenty") + 0.3, XL, hcy + 30, HW, hh, z0 * 1.03, 0.0, strength=0.2, light=(XL, ny - 600), radius=3000)
    blk(E(2) - 0.05, XL, hcy + 40, HW, hh, z0 * 1.04, 0.2, strength=0.22, light=(XL, ny - 500), radius=3000)
    add(Veil(film, XL - 1950, TOP - 200, XL + 1950, HB + 150, L(3) + 0.15, t_back, strength=0.93))

    # ============================================================ 3-10  THE WAGE EQUATION (bottom left)
    STICKY_H, SW = 1250, 1600
    BASE = HB + 900 + 4650                                # the equation's base line
    ET = BASE - 4650                                      # the top of the cluster (top of the note)
    t3 = L(3) - 0.25                                      # the equation is drawn as the camera arrives
    # --- the money column
    t_mark = W(3, "twenty") - 0.1
    t_cut = W(4, "keep") + 0.05
    SX, SY = XM - 200, ET + STICKY_H / 2 + 25           # clear of the hour labels to its right
    sticky_rows = [(k, f"${v}", W(7, w_) - 0.05) for (k, v), w_ in zip(COSTS.items(), ("gas", "lunches", "clothes"))]
    t70 = W(8, "seventy") - 0.05
    sticky = Sticky(SX, SY, SW, STICKY_H, -2.0, L(7) + 0.1, "WORK COSTS", "EXAMPLE", sticky_rows, ("$70 A WEEK", t70), row_size=200)
    slivers = [(v * 52 * KM, tr + 0.08, sticky.row_xy(i)) for i, ((k, v), (_, _, tr)) in enumerate(zip(COSTS.items(), sticky_rows))]
    money = add(MoneyColumn(XM, BASE, CW, H_M, t3, TAX * H_M, t_mark, t_cut, slivers, label=("20%", "TAX")))
    add(sticky)
    # --- the hours column
    t4 = W(5, "four") - 0.05
    t3h = W(6, "three") - 0.05
    hours = add(HourColumn(XH, BASE, CW, UNIT, PAID_H, [dict(n=COMMUTE_H, t=t4, text="+4"), dict(n=EXTRA_H, t=t3h, text="+3")], t3 + 0.1))
    # --- the wage column
    t_turn = W(9, "real") - 0.05
    t18 = W(9, "eighteen") - 0.05
    steps = [(t_cut + 0.25, STEPS[0] * KW), (t4 + 0.4, STEPS[1] * KW), (t3h + 0.4, STEPS[2] * KW), (L(9) + 0.15, STEPS[3] * KW)]
    wage = add(StepColumn(XW, BASE, CWW, H_W, steps, t3 + 0.2, t_turn))
    H_R = real * KW
    # --- ground line, operators, labels under the base
    add(kit._Rule(XM - CW / 2 - 120, BASE + 6, XW + CWW / 2 + 120, BASE + 6, t3, INK, 14))
    for sx, sym in ((XL - 710, "÷"), (XL + 470, "=")):
        add(Txt(sym, sx, BASE - 1350, 560, t3 + 0.3, rgb=INK))
    for cx_, a_, b_, col in ((XM, "MONEY", "YOU KEEP", GREEN_T), (XH, "HOURS", "IT TAKES", HOURF), (XW, "YOUR WAGE", "PER HOUR", INK)):
        add(Txt(a_, cx_, BASE + 330, 270, t3 + 0.2, rgb=col, track=0.06, max_w=1180))
        add(Txt(b_, cx_, BASE + 580, 200, t3 + 0.3, rgb=MUTE, track=0.08, max_w=1180))
    add(Txt("EXAMPLE ONLY  ·  YOURS WILL DIFFER", XW + CWW / 2 + 20, BASE + 900, 170, t3 + 0.5, rgb=MUTE, track=0.08, max_w=2120,
            align="right"))
    EB = BASE + 980                                       # bottom of the cluster
    # --- the values on the columns
    VS = 340
    yM = BASE - H_M - 110
    add(Txt("A YEAR", XM, yM - VS * 0.9, 180, t3 + 0.3, rgb=MUTE, track=0.08))
    add(Num(XM, yM, VS, SALARY, t3 + 0.3, dur=0.01, prefix="$", rgb=GREEN_T, max_w=1150, sfx=False))
    add(PenMark("strike", XM, yM - VS * 0.36, tw("$60,000", VS) + 120, 80, t_in=W(4, "keep") + 0.1, dur=0.25, width=26, seed=4, rot=-3,
                rgb=BERRY))
    y48 = BASE - (H_M - TAX * H_M) - 120
    t48 = W(4, "forty") - 0.05
    add(Num(XM, y48, 360, take_home_y, t48, dur=0.01, prefix="$", rgb=GREEN_T, max_w=1150, hit=0.45))
    y70 = money.top() - 60
    add(Txt("−$70/WK", XM, y70, 190, t70 + 0.1, rgb=BERRY_T, track=0.05, max_w=CW))
    yH0 = BASE - PAID_H * UNIT - 110
    t_47 = E(6) - 0.25
    add(Txt("A WEEK", XH, yH0 - VS * 0.9, 180, t3 + 0.35, rgb=MUTE, track=0.08, t_out=t4 - 0.3))
    add(Txt("40 HRS", XH, yH0, VS, t3 + 0.35, rgb=HOURF, track=0.04, t_out=t4 - 0.3))
    yC = BASE - (PAID_H + COMMUTE_H) * UNIT - 110
    add(Txt("COMMUTE", XH, yC - VS * 0.92, 230, t4 + 0.1, rgb=INK, track=0.07, t_out=t3h - 0.55, max_w=1200))
    add(Txt("+4 HRS", XH, yC, VS, t4 + 0.25, rgb=BERRY_T, track=0.04, t_out=t3h - 0.55))
    yX = BASE - real_h * UNIT - 110
    add(Txt("UNPAID EXTRAS", XH, yX - VS * 0.92, 230, t3h + 0.1, rgb=INK, track=0.07, t_out=t_47 - 0.7, max_w=1200))
    add(Txt("+3 HRS", XH, yX, VS, t3h + 0.25, rgb=BERRY_T, track=0.04, t_out=t_47 - 0.7))
    add(Txt("A WEEK", XH, yX - VS * 0.9, 180, t_47 + 0.1, rgb=MUTE, track=0.08))
    add(Num(XH, yX, 380, real_h, t_47, dur=0.01, suffix=" HRS", rgb=BERRY_T, hit=0.45))
    yW = BASE - H_W - 110
    add(Txt("ON PAPER", XW, yW - VS * 0.92, 190, t3 + 0.4, rgb=MUTE, track=0.08))
    add(Num(XW, yW, VS + 20, headline, t3 + 0.4, dur=0.01, decimals=2, prefix="$", rgb=INK, max_w=CWW, sfx=False))
    yR = BASE - H_R - 120
    add(Txt("REAL", XW, yR - 430 * 0.9, 210, t18 - 0.1, rgb=BERRY_T, track=0.1))
    add(Num(XW, yR, 430, real, t18, dur=0.01, decimals=2, prefix="$", rgb=BERRY_T, max_w=CWW - 40, hit=0.55))
    cue("boom", t18 + 0.05, 0.35)
    cue("riser", L(9) - 0.85, 0.3, dur=0.85)                # into "put it together"
    # --- 10: over a third less
    t3rd = W(10, "third") - 0.15
    bx = XW + CWW / 2 + 70
    add(Bracket(bx, BASE - H_W, BASE - H_R, 110, t3rd, BERRY, width=20))
    TXo = bx + 190
    add(Txt("OVER ⅓", TXo, BASE - (H_W + H_R) / 2 - 40, 330, t3rd + 0.12, rgb=BERRY_T, align="left", track=0.04))
    add(Txt("LESS", TXo, BASE - (H_W + H_R) / 2 + 290, 330, t3rd + 0.22, rgb=BERRY_T, align="left", track=0.04))

    # --- the camera on the equation. corner(): world point (x, y) at the frame's top-left corner. Every frame
    # edge falls in a gap between columns (or past the board), so no column or label is cut in half.
    def corner(t, x, y, zoom, rot=0.0, strength=0.3, light=None, radius=None):
        return cam(t, x, y, zoom, rot, radius=radius, strength=strength, light=light, at=0.0, ax=0.0)
    zA = 0.96 * min(0.7 * kit.FORMATS["short"]["fh"] / (EB - (BASE - 3500) + 120), 0.88 * 3840 / 3760)
    corner(L(3) + 0.35, XL - 2120, BASE - 3550, zA, 0.3, strength=0.18, light=(XL, BASE - 1800), radius=3600)       # 3 the equation
    corner(t_mark + 0.3, XL - 1910, BASE - 3450, 1.5, 0.0, strength=0.34, light=(XM, BASE - 2400), radius=1700)       # the slice
    corner(E(3) - 0.1, XL - 1905, BASE - 3445, 1.52, -0.2, strength=0.34, light=(XM, BASE - 2400), radius=1700)
    corner(E(4) + 0.1, XL - 1900, BASE - 3440, 1.5, -0.3, strength=0.32, light=(XM + 300, BASE - 2300), radius=1900)   # 4 kept
    zH = 0.97 * min(0.7 * kit.FORMATS["short"]["fh"] / (EB - (BASE - 4000)), 0.88 * 3840 / 3850)
    corner(L(5) + 0.45, XL - 2110, BASE - 4120, zH, 0.2, strength=0.2, light=(XH + 300, BASE - 2500), radius=2800)    # 5-6 the whole equation
    corner(t4 + 0.45, XL - 2100, BASE - 4110, zH * 1.01, 0.3, strength=0.22, light=(XH + 200, BASE - 2700), radius=2700)
    corner(t3h + 0.4, XL - 2090, BASE - 4100, zH * 1.02, 0.1, strength=0.22, light=(XH + 200, BASE - 2800), radius=2700)
    corner(E(6) - 0.05, XL - 2085, BASE - 4095, zH * 1.025, 0.0, strength=0.22, light=(XH + 100, BASE - 2900), radius=2700)
    corner(L(7) + 0.4, XL - 2470, ET - 150, 1.22, -0.3, strength=0.32, light=(SX, SY + 300), radius=2200)            # 7 the note
    corner(W(7, "lunches") + 0.1, XL - 2468, ET - 148, 1.23, -0.2, strength=0.34, light=(SX, SY + 350), radius=2100)
    corner(t70 + 0.35, XL - 2465, ET - 145, 1.24, 0.0, strength=0.34, light=(SX + 100, SY + 500), radius=2100)       # 8 $70 a week
    zL = 0.96 * min(0.7 * kit.FORMATS["short"]["fh"] / (EB - ET + 300), 0.88 * 3840 / 4400)
    corner(L(9) + 0.45, XL - 2580, ET - 300, zL, 0.2, strength=0.2, light=(XW, BASE - 1800), radius=3600)          # 9 together
    corner(t18 + 0.35, XL - 2575, ET - 295, zL * 1.008, 0.3, strength=0.24, light=(XW, BASE - 1900), radius=3200)
    corner(E(9) - 0.05, XL - 2570, ET - 290, zL * 1.014, 0.3, strength=0.24, light=(XW, BASE - 1900), radius=3200)
    corner(t3rd + 0.35, XL + 612, BASE - 3500, 1.5, 0.1, strength=0.3, light=(XW + 500, BASE - 2200), radius=2000)    # 10 over a third
    corner(E(10) + 0.05, XL + 614, BASE - 3495, 1.52, -0.1, strength=0.3, light=(XW + 500, BASE - 2200), radius=2000)
    add(Veil(film, XL - 2500, ET - 300, XR - 1700, EB + 200, L(11) + 0.25, t_back, strength=0.93))

    # ============================================================ 11-12  THE GADGET (bottom right)
    GT = BASE - 4300
    t300 = W(11, "three") - 0.05
    sb_x, sb_y, sb_r = XR - 880, GT + 820, 760
    add(Starburst(sb_x, sb_y, sb_r, t300, "$300"))
    add(Txt("WHAT IT COSTS", XR - 20, GT + 720, 280, t300 + 0.15, rgb=INK, align="left", track=0.05, max_w=1640))
    add(Txt("IN HOURS OF WORK", XR - 20, GT + 1030, 240, t300 + 0.3, rgb=MUTE, align="left", track=0.06, max_w=1640))
    CELL, RH = 200, 250
    X0 = XR - 1650
    t10 = W(11, "ten") - 0.1
    yA = GT + 1900
    add(Txt("AT $28.85 AN HOUR", X0, yA - 60, 210, W(11, "doesn't") - 0.3, rgb=MUTE, align="left", track=0.06))
    rowA = add(HourRow(X0, yA, CELL, RH, paper_h, W(11, "doesn't") - 0.05, dur=t10 + 0.05 - W(11, "doesn't"), rgb=SOFT))
    add(Num(rowA.end_x() + 110, yA + RH * 0.86, 330, paper_h, t10 + 0.06, dur=0.01, decimals=1, suffix=" HRS", rgb=INK, align="left", sfx=False))
    add(PenMark("strike", rowA.end_x() + 110 + tw("10.4 HRS", 330) / 2, yA + RH * 0.86 - 120, tw("10.4 HRS", 330) + 120, 90,
                t_in=W(11, "life") - 0.05, dur=0.25, width=28, seed=11, rot=-4, rgb=BERRY))
    t16 = W(12, "sixteen") - 0.08
    yB = GT + 2700
    add(Txt("AT $18.15 A REAL HOUR", X0, yB - 60, 210, L(12) - 0.1, rgb=BERRY_T, align="left", track=0.06))
    rowB = add(HourRow(X0, yB, CELL, RH, gadget_h, L(12) + 0.1, dur=t16 - L(12) + 0.1, rgb=BERRY))
    add(Num(XR + 1650, yB + RH + 560, 560, gadget_h, t16 + 0.1, dur=0.01, decimals=1, suffix=" HRS", rgb=BERRY_T, align="right", hit=0.5))
    GB = yB + RH + 640
    gcy, gh = (GT + GB) / 2, GB - GT
    zg = cam.fit(3400, gh, 0.95)
    blk(L(11) + 0.4, XR, gcy, 3400, gh, zg, -0.3, strength=0.22, light=(XR - 300, GT + 1200))
    blk(t10 + 0.5, XR, gcy + 30, 3400, gh, zg * 1.03, -0.1, strength=0.24, light=(XR - 200, yA + 100))
    blk(t16 + 0.35, XR, gcy + 60, 3400, gh, zg * 1.06, 0.1, strength=0.26, light=(XR, yB + 200))
    blk(E(12) + 0.1, XR, gcy + 70, 3400, gh, zg * 1.07, 0.2, strength=0.26, light=(XR, yB + 200))
    add(Veil(film, XR - 1900, GT - 300, XR + 1950, GB + 200, L(13) + 0.3, t_back, strength=0.93))

    # ============================================================ 13-14  THE JOB, THE RULE (top right)
    JT = TOP
    PW2 = 2900
    ph2 = PW2 * doc.meta["P02"]["h"] / doc.meta["P02"]["w"]
    py2 = JT + 80 + ph2 / 2
    add(Print("P02", XR, py2, PW2, rot=1.0, t_in=L(13) - 0.4, pin=False, border=0.02))
    add(Tag("PAYS A LITTLE LESS", XR - 1450, py2 + ph2 / 2 - 260, 250, W(13, "less") - 0.1, rot=-2, rgb=INK, align="left", z=73))
    add(Tag("NO COMMUTE", XR + 1400, JT + 300, 290, W(13, "commute") - 0.1, rot=2.5, rgb=GREENF, text_rgb=WHITE, align="right", z=73))
    add(Tag("MORE PER HOUR?", XR, py2 + ph2 / 2 + 180, 330, W(13, "more") - 0.1, rot=-1.5, rgb=BERRY, text_rgb=WHITE, z=73))
    RT = py2 + ph2 / 2 + 1000                              # the rule
    t_rule = L(14) - 0.1
    add(Tag("THE RULE", XR, RT, 250, t_rule, rgb=GOLD, z=73))
    mk = 600
    add(Txt("MONEY KEPT", XR, RT + 380 + mk * 0.8, mk, W(14, "keep") - 0.2, rgb=GREEN_T, track=0.05, max_w=3200))
    ly = RT + 380 + mk * 0.8 + 170
    add(kit._Rule(XR - 1550, ly, XR + 1550, ly, W(14, "divided") - 0.1, INK, 26))
    hk_ = fit(res, "HOURS IT REALLY TAKES", 3200, "cond", 0.04, cap=470)
    add(Txt("HOURS IT REALLY TAKES", XR, ly + 120 + hk_ * 0.8, hk_, W(14, "hours") - 0.15, rgb=INK, track=0.04))
    JB = ly + 120 + hk_ * 0.8 + 120
    jcy = (JT + py2 + ph2 / 2 + 600) / 2
    jh = py2 + ph2 / 2 + 600 - JT
    zj = cam.fit(3400, jh, 0.94)
    blk(L(13) + 0.25, XR, jcy, 3400, jh, zj, 0.4, strength=0.2)
    blk(W(13, "commute") + 0.2, XR, jcy + 20, 3400, jh, zj * 1.02, 0.2, strength=0.22)
    blk(W(13, "more") + 0.3, XR, jcy + 40, 3400, jh, zj * 1.03, 0.0, strength=0.24, light=(XR, py2 + ph2 / 2))
    zr = 0.95 * 0.7 * kit.FORMATS["short"]["fh"] / (JB - JT + 200)
    blk(L(14) + 0.35, XR, (JT + JB) / 2, 3400, JB - JT, zr, -0.2, strength=0.3, light=(XR, ly), radius=2400)
    blk(W(14, "hours") + 0.3, XR, (JT + JB) / 2 + 20, 3400, JB - JT, zr * 1.015, -0.4, strength=0.3, light=(XR, ly + 200), radius=2400)

    # ============================================================ 15 (end)  the whole board; the question returns (loop)
    end_card(film, doc, "WHAT'S YOUR REAL HOURLY WAGE?", (SX - SW / 2 - 100, TOP - 60, XR + 1800, EB),
             t_move=L(15) + 1.0, t_in=L(15) + 0.2, sub="MONEY KEPT ÷ HOURS IT REALLY TAKES", rgb=BERRY, text_rgb=WHITE,
             light=(0, (TOP + EB) / 2))
    if "--report" in sys.argv:
        print(T.report())
    return film
