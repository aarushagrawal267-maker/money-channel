"""087 WHAT WILL $100 BE WORTH IN 30 YEARS? (3% INFLATION).  Vertical Short (1080x1920), paper look, vermilion accent.
Remake of 023_inflation_100: every number comes from pipeline/specs/023_inflation_100.py (its arithmetic is
repeated below and re-asserted; see script.json fact_notes).

One light desk, one camera, three columns; the camera snakes through them (up the left, down the middle, up
the right) and pulls back over the whole desk.

    THE ASSUMPTION  price signs,        THE STRIP  a $100 note in a drawer;        THE HURDLE  cash stays flat
          3%, assumed            ^            a copy slides down a 30-year rail,   ^      at $100, prices climb to
                                 |            one slice falls off per year:        |      $243; the gap between;
    HOOK  question, the note            |     $74, $55, $41                        |      growth - inflation
          shedding 30 slices,           v     AT THE FED'S 2% GOAL: $55            THE SAME BASKET  photo, and a
          $41 of today's goods                                               ->          till receipt that prints
                                                                                         longer: $134, $181, $243

The centrepiece is the strip: the same note four times down a year rail, each cut to exactly what it still
buys (solid length = 100 / 1.03^years of the whole note; the dashed outline is the whole $100 note, which
never changes). Its mirror is the receipt: the same basket, its length the price (15 px per dollar).

World units are 4K px at zoom 1; a vertical frame at zoom z shows 3840/z x 6827/z. kit.Cam keeps every hero
in the top 70 % / left 88 % of the frame; kit.CaptionBand keeps the caption band clean. Every time comes from
the voice (kit.Timing: heard word times), so a new take re-times the film.

Items written here (not in the kit; all reusable): Note (a stylised banknote, an ILLUSTRATION and not real
currency, that is cut back from the right on cue while the slices fall away and its whole outline stays as a
dashed ghost; it can slide in from another place), Rail (a year rail whose lit part runs on cue), Drawer (an
open drawer seen from above), Receipt (a till receipt that unrolls to a length on cue, with a TOTAL that
rides its end), Wedge (the area between two chart lines, filled as the upper one draws), Level (a level
line that draws on). Veil is copied from 080. In build_film: view() (a camera key by the frame's TOP edge)
and blk() (a block centred in the safe box under a wide, gentle light).
"""
import pathlib
import sys

import skia

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "_kit"))    # films/_kit
import kit                                                                       # noqa: E402
from kit import Cam, CaptionBand, LineChart, Num, Tag, Timing, Txt, end_card, fit  # noqa: E402
from engine import (Film, Item, PenMark, Print, clamp, draw_text, ease_in_out, ease_out_cubic, paint,  # noqa: E402
                    ramp, text_width, tile_image)

# ------------------------------------------------------------------ facts: copied from pipeline/specs/023_inflation_100.py
P, INF, FED = 100, 0.03, 0.02
YEARS = list(range(0, 31))
BUYS = {n: P / (1 + INF) ** n for n in (10, 20, 30)}      # today's-dollar buying power of $100 cash
NEED = {n: P * (1 + INF) ** n for n in (10, 20, 30)}      # what $100 must grow to, just to keep up
NEED_PATH = [P * (1 + INF) ** n for n in YEARS]
CASH_PATH = [P for _ in YEARS]
FED30 = P / (1 + FED) ** 30

assert round(BUYS[10]) == 74 and round(BUYS[20]) == 55 and round(BUYS[30]) == 41     # "74 / 55 / 41"
assert round(NEED[10]) == 134 and round(NEED[20]) == 181 and round(NEED[30]) == 243  # "134 / 181 / 243"
assert round(FED30) == 55                                 # "about fifty-five" at the 2% goal
assert abs(P / NEED[30] * 100 - BUYS[30]) < 1e-9          # the receipt and the note are the same sum, turned over


def left(years, rate=INF):
    """Share of the note still solid after `years` at `rate`: what $1 of cash still buys."""
    return 1 / (1 + rate) ** years


# ------------------------------------------------------------------ the look
LOOK = "paper"
INK = (20, 28, 46)                                 # brand navy as the ink on a light desk
ACC = (200, 56, 24)                                # the one accent (vermilion): what prices take; type
ACCF = (224, 82, 44)                               # the same as a fill
NLINE = (22, 104, 72)                              # the note's own ink (an object colour, not an accent)
NPAPER = (204, 229, 206)
FLINE = (44, 62, 104)                              # the second note (the 2% case): blue-grey
FPAPER = (212, 220, 236)
GREENT = (18, 122, 70)                             # green dark enough to be type on paper
WHITE = (255, 253, 248)
GREY = (150, 144, 134)
WOOD = (198, 176, 144)

# ------------------------------------------------------------------ the board: 3 columns
XA, XB, XC = -4700, 0, 4700
AT, HT = 600, 5700                                 # column A: the assumption (top), the hook (bottom)
SB = 0                                             # column B: the strip
UT, RT = 700, 6000                                 # column C: the hurdle (top), the basket and its receipt (bottom)
NW, NH = 2900, 1160                                # a note on the strip
PITCH = 1680                                       # ten years on the rail
FH = kit.FORMATS["short"]["fh"]                    # world px a vertical frame shows top to bottom at zoom 1


def inv_ease(f):
    """u with ease_in_out(u) = f."""
    lo, hi = 0.0, 1.0
    for _ in range(40):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if ease_in_out(m) < f else (lo, m)
    return lo


# ------------------------------------------------------------------ items written for this film
class Veil(Item):
    """Lets an old cluster sink back into the board: the board's own texture drawn over a world rectangle
    (no dark patch, which a dim-coloured Shade leaves on a light board). t_out lifts it. From 080."""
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


class Note(Item):
    """A plain stylised banknote: an ILLUSTRATION (it says so on its face), not a reproduction of real
    currency: pale paper, two frames, '100' in three corners, a '$' medallion. (x, y) = centre at rest.

    steps = [(t, share)]   at each t the solid part is cut back, from the right, to `share` of the length;
                           the slice that came off drifts away (fall = (dx, dy)) in cut_rgb and fades.
    f0                     the share that is solid when the note appears.
    move = (t0, t1, (dx, dy))   it appears at (x + dx, y + dy) and slides to (x, y) between t0 and t1.
    pulse = t              the dashed outline of the whole note flashes at t.
    What has been cut stays as a dashed outline of the whole note. edge_x(share) = world x of a cut."""
    z = 20

    def __init__(self, x, y, w, t_in, steps=(), f0=1.0, rot=0.0, move=None, line=NLINE, paper=NPAPER, cut_rgb=ACCF, fall=(60, 240),
                 fall_dur=0.6, drop=True, pulse=None, aspect=2.5, tick_every=2, tick_gain=0.3, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.rot = x, y, w, w / aspect, rot
        self.steps, self.f0, self.move, self.line, self.paper, self.cut_rgb = sorted(steps), f0, move, line, paper, cut_rgb
        self.fall, self.fall_dur, self.drop, self.pulse, self.tick_every, self.tick_gain = fall, fall_dur, drop, pulse, tick_every, tick_gain

    def pos(self, t):
        if not self.move:
            return self.x, self.y
        t0, t1, (dx, dy) = self.move
        u = ease_in_out(ramp(t, t0, t1 - t0))
        return self.x + dx * (1 - u), self.y + dy * (1 - u)

    def share(self, t):
        f = self.f0
        for ts, fr in self.steps:
            if t < ts:
                break
            f = fr
        return f

    def edge_x(self, share=None):
        if share is None:
            share = self.steps[-1][1] if self.steps else self.f0
        return self.x - self.w / 2 + self.w * share

    def bounds(self, res):
        r = self.w * 0.6 + 400
        dx, dy = self.move[2] if self.move else (0, 0)
        return skia.Rect.MakeLTRB(self.x + min(dx, 0) - r, self.y + min(dy, 0) - r, self.x + max(dx, 0) + r + abs(self.fall[0]),
                                  self.y + max(dy, 0) + r + abs(self.fall[1]))

    def cues(self):
        out = [("pop", self.t_in, 0.7, {})] if self.drop else [("slide", self.t_in, 0.35, {})]
        return out + [("tick", ts, self.tick_gain, {}) for i, (ts, _) in enumerate(self.steps) if i % self.tick_every == 0]

    def _rr(self, inset=0.0):
        W, H = self.w, self.h
        r = max(4.0, H * 0.07 - inset)
        return skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-W / 2 + inset, -H / 2 + inset, W / 2 - inset, H / 2 - inset), r, r)

    def _face(self, c, res, a, shadow=True):
        W, H, ln = self.w, self.h, self.line
        if shadow:
            c.save(); c.translate(10, 24); c.drawRRect(self._rr(), paint((40, 30, 20), 0.3 * a, blur=26)); c.restore()
        c.drawRRect(self._rr(), paint(self.paper, a))
        c.drawRRect(self._rr(H * 0.02), paint(ln, a, stroke=H * 0.024))
        c.drawRRect(self._rr(H * 0.085), paint(ln, 0.7 * a, stroke=H * 0.009))
        oval = skia.Rect.MakeXYWH(-H * 0.29, -H * 0.27, H * 0.58, H * 0.58)
        c.drawOval(oval, paint(ln, 0.14 * a))
        c.drawOval(oval, paint(ln, a, stroke=H * 0.014))
        draw_text(c, res, "$", 0, H * 0.02 + H * 0.46 * 0.36, H * 0.46, "cond", ln, a, 0.0, "center")
        m = H * 0.16                                                    # margin of the corner numerals
        for sgn in (-1, 1):                                             # a fine rule either side of the medallion
            c.drawLine(sgn * H * 0.38, H * 0.02, sgn * (W / 2 - m), H * 0.02, paint(ln, 0.5 * a, stroke=H * 0.008))
        ns = H * 0.23
        draw_text(c, res, "100", -W / 2 + m, -H / 2 + m + ns * 0.72, ns, "cond", ln, a, 0.03, "left")
        draw_text(c, res, "100", W / 2 - m, -H / 2 + m + ns * 0.72, ns, "cond", ln, a, 0.03, "right")
        draw_text(c, res, "100", W / 2 - m, H / 2 - m, ns, "cond", ln, a, 0.03, "right")
        draw_text(c, res, "ILLUSTRATION", -W / 2 + m, H / 2 - m, H * 0.105, "cond", ln, 0.95 * a, 0.08, "left")

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.12)
        if a <= 0:
            return
        W, H = self.w, self.h
        x, y = self.pos(t)
        s = 1 + 0.12 * (1 - ease_out_cubic(ramp(t, self.t_in, 0.4))) if self.drop else 1.0
        f = self.share(t)
        cut = -W / 2 + W * f
        c.save(); c.translate(x, y); c.rotate(self.rot); c.scale(s, s)
        if f < 0.999:                                                   # what is gone: the whole note, as a dashed outline
            pu = 1 - ramp(t, self.pulse, 0.7) if (self.pulse is not None and t >= self.pulse) else 0.0
            c.save(); c.clipRect(skia.Rect.MakeLTRB(cut, -H, W, H), skia.ClipOp.kIntersect, True)
            c.drawRRect(self._rr(), paint(WHITE, (0.34 + 0.3 * pu) * a))
            c.save(); c.clipRRect(self._rr(), skia.ClipOp.kIntersect, True)
            hp = paint(self.line, 0.13 * a, stroke=7)
            xx = cut - H
            while xx < W / 2:
                c.drawLine(xx, H / 2, xx + H, -H / 2, hp); xx += 84
            c.restore()
            dp = paint(INK if pu > 0 else self.line, (0.62 + 0.38 * pu) * a, stroke=10 + 12 * pu)
            dp.setPathEffect(skia.DashPathEffect.Make([52, 36], 0))
            c.drawRRect(self._rr(H * 0.02), dp)
            c.restore()
        c.save(); c.clipRect(skia.Rect.MakeLTRB(-W, -H, cut, H * 1.5), skia.ClipOp.kIntersect, True)
        self._face(c, res, a)
        c.restore()
        if f < 0.999:
            c.drawLine(cut, -H / 2 + 4, cut, H / 2 - 4, paint(kit.shade_of(self.line, 0.7), a, stroke=9))
        c.restore()
        prev = self.f0
        for i, (ts, fr) in enumerate(self.steps):                       # the slices in the air, left where they were cut
            if t < ts:
                break
            u = (t - ts) / self.fall_dur
            if u < 1 and prev - fr > 1e-5:
                px, py = self.pos(ts)
                xa, xb = -W / 2 + W * fr, -W / 2 + W * prev
                mx = (xa + xb) / 2
                al = a * (1 - u) ** 1.4
                c.save(); c.translate(px, py); c.rotate(self.rot)
                c.translate(mx + self.fall[0] * u, self.fall[1] * u * u); c.rotate((5 + 3 * ((i * 37) % 5 - 2)) * u); c.translate(-mx, 0)
                sl = skia.Rect.MakeLTRB(xa, -H / 2, xb, H / 2)
                c.save(); c.clipRect(sl, skia.ClipOp.kIntersect, True)
                self._face(c, res, al, shadow=False)
                c.restore()
                c.drawRect(sl, paint(self.cut_rgb, 0.75 * al))
                c.restore()
            prev = fr


class Rail(Item):
    """A vertical year rail: one tick per year from (x, y0), `step` px apart; every 5th is longer, every
    10th longer still with a dot. runs = [(t0, t1, year_a, year_b)]: the lit part runs from year_a to year_b
    between t0 and t1 (eased like Note.move, so a note sliding beside it stays level with the lit end)."""
    z = 12

    def __init__(self, x, y0, years, step, runs, t_in, rgb=INK, mute=GREY, t_out=None):
        super().__init__(t_in, t_out, None, False)
        self.x, self.y0, self.n, self.step, self.runs, self.rgb, self.mute = x, y0, years, step, sorted(runs), rgb, mute

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 200, self.y0 - 200, self.x + 400, self.y0 + self.n * self.step + 200)

    def lit(self, t):
        yr = 0.0
        for t0, t1, a, b in self.runs:
            if t >= t0:
                yr = a + (b - a) * ease_in_out(ramp(t, t0, t1 - t0))
        return yr

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        u = ease_out_cubic(ramp(t, self.t_in, 0.7))
        y1 = self.y0 + self.n * self.step * u
        yr = self.lit(t)
        c.drawLine(self.x, self.y0, self.x, y1, paint(self.mute, 0.8 * a, stroke=10))
        c.drawLine(self.x, self.y0, self.x, self.y0 + yr * self.step, paint(self.rgb, a, stroke=18))
        for i in range(self.n + 1):
            yy = self.y0 + i * self.step
            if yy > y1 + 1:
                break
            on = i <= yr + 1e-6
            ln = 104 if i % 10 == 0 else 70 if i % 5 == 0 else 42
            c.drawLine(self.x, yy, self.x + ln, yy, paint(self.rgb if on else self.mute, (1.0 if on else 0.8) * a, stroke=12 if i % 10 == 0 else 9))
            if i % 10 == 0:
                c.drawCircle(self.x, yy, 34, paint(self.rgb if on else self.mute, a))


class Drawer(Item):
    """An open drawer seen from above: a tray around a w x h rectangle centred on (x, y), with a handle on
    its lower edge. Rises into place at t_in."""
    z = 15

    def __init__(self, x, y, w, h, t_in, pad=72, rgb=WOOD, ink=INK, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.w, self.h, self.pad, self.rgb, self.ink = x, y, w, h, pad, rgb, ink

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w / 2 - 300, self.y - self.h / 2 - 300, self.x + self.w / 2 + 300, self.y + self.h / 2 + 400)

    def cues(self):
        return [("slide", self.t_in, 0.4, {})]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.2)
        if a <= 0:
            return
        u = ease_out_cubic(ramp(t, self.t_in, 0.4))
        W, H, p = self.w + 2 * self.pad, self.h + 2 * self.pad, self.pad
        c.save(); c.translate(self.x, self.y - (1 - u) * 160)
        outer = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), 46, 46)
        c.save(); c.translate(10, 26); c.drawRRect(outer, paint((40, 30, 20), 0.3 * a, blur=30)); c.restore()
        c.drawRRect(outer, paint(self.rgb, a))
        inner = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-W / 2 + p * 0.55, -H / 2 + p * 0.55, W - p * 1.1, H - p * 1.1), 26, 26)
        c.drawRRect(inner, paint(kit.shade_of(self.rgb, 0.8), a))
        c.save(); c.clipRRect(inner, skia.ClipOp.kIntersect, True)       # the shadow of the near wall on the drawer's floor
        c.drawRect(skia.Rect.MakeXYWH(-W / 2, -H / 2 + p * 0.3, W, 70), paint((40, 30, 20), 0.28 * a, blur=30))
        c.restore()
        c.drawRRect(outer, paint(self.ink, a, stroke=12))
        hb = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-230, H / 2 + 22, 460, 58), 29, 29)
        c.drawRRect(hb, paint(self.ink, a))
        c.restore()


class Level(Item):
    """A level line from (x0, y) to (x1, y) that draws on; dash=(on, off) makes it dashed."""
    z = 14

    def __init__(self, x0, x1, y, t_in, rgb, width=10, dash=None, dur=0.4, alpha=0.9, t_out=None):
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


class Receipt(Item):
    """An ILLUSTRATIVE till receipt (it says so) that unrolls downward: (x, y) = top centre, w = its width.
    keys = [(t, length, total)]: the paper reaches `length` AT t (the first key from nothing, starting at
    t_in; the others from the previous length, over `grow` seconds), and from then on the TOTAL line at
    its end reads `total`. Rows are grey bars, never words. end_y(i) = world y of the paper's end at key i."""
    z = 18

    def __init__(self, x, y, w, keys, t_in, title, note, grow=0.6, row_h=128, ink=INK, note_rgb=ACC, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.w, self.keys, self.title, self.note, self.grow, self.row_h = x, y, w, list(keys), title, note, grow, row_h
        self.ink, self.note_rgb = ink, note_rgb

    def end_y(self, i):
        return self.y + self.keys[i][1]

    def length(self, t):
        t0, l0, _ = self.keys[0]
        ln = l0 * ease_out_cubic(ramp(t, self.t_in, max(0.05, t0 - self.t_in)))
        prev = l0
        for tk, lk, _ in self.keys[1:]:
            ln += (lk - prev) * ease_in_out(ramp(t, tk - self.grow, self.grow))
            prev = lk
        return ln

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w / 2 - 200, self.y - 200, self.x + self.w / 2 + 200, self.y + self.keys[-1][1] + 400)

    def cues(self):
        out = [("slide", self.t_in, 0.4, {})]
        for tk, _, _ in self.keys[1:]:
            out += [("ticks", tk - self.grow, 0.3, {}), ("pop", tk, 0.45, {})]
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.12)
        ln = self.length(t)
        if a <= 0 or ln <= 2:
            return
        w, x0, y0 = self.w, self.x - self.w / 2, self.y
        c.drawRect(skia.Rect.MakeXYWH(x0 + 12, y0 + 24, w, ln + 60), paint((40, 30, 20), 0.26 * a, blur=28))
        sheet = skia.Rect.MakeXYWH(x0, y0, w, ln)
        c.drawRect(sheet, paint(WHITE, a))
        c.save(); c.clipRect(sheet, skia.ClipOp.kIntersect, True)
        ts = w * 0.118
        draw_text(c, res, self.title, self.x, y0 + w * 0.2, ts, "cond", self.ink, a, 0.05, "center")
        draw_text(c, res, self.note, self.x, y0 + w * 0.31, w * 0.078, "cond", self.note_rgb, a, 0.12, "center")
        c.drawLine(x0 + w * 0.08, y0 + w * 0.38, x0 + w * 0.92, y0 + w * 0.38, paint(self.ink, 0.85 * a, stroke=8))
        tot_h = w * 0.3
        yy = y0 + w * 0.38 + self.row_h * 0.75
        i = 0
        while yy < y0 + ln - tot_h - self.row_h * 0.2:
            ll = 0.26 + 0.24 * ((i * 7 + 3) % 5) / 4
            lv = 0.1 + 0.06 * ((i * 3 + 1) % 3) / 2
            gp = paint(GREY, 0.6 * a, stroke=self.row_h * 0.24); gp.setStrokeCap(skia.Paint.kButt_Cap)
            c.drawLine(x0 + w * 0.08, yy, x0 + w * (0.08 + ll), yy, gp)
            c.drawLine(x0 + w * (0.92 - lv), yy, x0 + w * 0.92, yy, gp)
            yy += self.row_h; i += 1
        k = max([j for j, (tk, _, _) in enumerate(self.keys) if t >= tk] or [-1])
        if k >= 0:                                                      # the TOTAL rides the end of the paper
            ty = y0 + ln - w * 0.1
            dp = paint(self.ink, 0.8 * a, stroke=7); dp.setPathEffect(skia.DashPathEffect.Make([26, 20], 0))
            c.drawLine(x0 + w * 0.08, ty - w * 0.15, x0 + w * 0.92, ty - w * 0.15, dp)
            pop = 1 + 0.12 * (1 - ease_out_cubic(ramp(t, self.keys[k][0], 0.35)))
            draw_text(c, res, "TOTAL", x0 + w * 0.08, ty, w * 0.115, "cond", self.ink, a, 0.06, "left")
            draw_text(c, res, self.keys[k][2], x0 + w * 0.92, ty, w * 0.135 * pop, "cond", self.ink, a, 0.03, "right")
        c.restore()
        roll = skia.Rect.MakeXYWH(x0 - 30, y0 + ln - 14, w + 60, 104)     # the roll the paper comes off
        g = skia.GradientShader.MakeLinear([skia.Point(0, roll.top()), skia.Point(0, roll.bottom())],
                                           [skia.Color(255, 253, 248, int(255 * a)), skia.Color(206, 200, 188, int(255 * a))])
        rp = skia.Paint(AntiAlias=True); rp.setShader(g)
        c.drawRRect(skia.RRect.MakeRectXY(roll, 52, 52), rp)
        c.drawRRect(skia.RRect.MakeRectXY(roll, 52, 52), paint(GREY, 0.9 * a, stroke=6))


class Wedge(Item):
    """The area between two lines of a chart (upper and lower: lists of world points with the same x's),
    filled and hatched from the left as the upper line draws on: t_in, dur and the easing of kit.LineChart."""
    z = 13

    def __init__(self, upper, lower, t_in, dur, rgb=ACCF, alpha=0.2, t_out=None):
        super().__init__(t_in, t_out, None, False)
        self.dur, self.rgb, self.alpha = dur, rgb, alpha
        p = skia.Path(); p.moveTo(*upper[0])
        for q in upper[1:]:
            p.lineTo(*q)
        self.up = skia.Path(p)
        for q in reversed(lower):
            p.lineTo(*q)
        p.close()
        self.p = p
        self.rect = p.getBounds()

    def bounds(self, res):
        return self.rect.makeOutset(60, 60)

    def draw(self, c, res, t):
        a = self.fade(t)
        u = ease_in_out(ramp(t, self.t_in, self.dur))
        if a <= 0 or u <= 0:
            return
        pm = skia.PathMeasure(self.up, False)
        pos = pm.getPosTan(pm.getLength() * u)
        edge = pos[0].x() if pos else self.rect.right()
        r = self.rect
        c.save()
        c.clipRect(skia.Rect.MakeLTRB(r.left() - 10, r.top() - 10, edge, r.bottom() + 10), skia.ClipOp.kIntersect, True)
        c.drawPath(self.p, paint(self.rgb, self.alpha * a))
        c.clipPath(self.p, skia.ClipOp.kIntersect, True)
        hp = paint(self.rgb, 0.4 * a, stroke=8)
        xx = r.left() - r.height()
        while xx < r.right():
            c.drawLine(xx, r.bottom(), xx + r.height(), r.top(), hp); xx += 90
        c.restore()


# ------------------------------------------------------------------ the film
def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    film = Film(doc.duration, fps=30, look=LOOK)
    S = kit.use_look(LOOK)
    kit._cur.update(ink=INK, accent=ACC, good=GREENT, bad=ACC)       # this film's ink and accent for every kit item made below
    S.ink, S.accent, S.good, S.bad = INK, ACC, GREENT, ACC
    film.look["dim"] = (112, 104, 94)              # a softer falloff than the stock paper look: the desk stays light
    film.look["vignette"] = 0.34
    film.fade_in, film.fade_out = 0.0, 0.0         # light board: a fade to black would flash on every loop
    add, cue = film.add, film.cue
    cam = Cam(film, "short")
    res = doc.res()
    add(CaptionBand(film))
    t_back = W(13, "because") - 0.1                # every veil lifts here, for the final pull-back

    def tw(text, size, track=0.04):
        return text_width(res, text, size, "cond", track)

    def blk(t, x, y, w, h, zoom=None, rot=0.0, strength=0.22, radius=None, light=None, margin=0.93):
        """A block (centre x, y) centred in the safe box, under a wide, gentle light."""
        z = zoom or cam.fit(w, h, margin)
        cam(t, x, y, z, rot, radius=radius or max(w, h) * 1.1, strength=strength, light=light, at=0.35, ax=0.44)
        return z

    def view(t, x, y_top, zoom, rot=0.0, light=None, radius=None, strength=0.24):
        """A camera key by the frame's TOP edge: world x at 44 % across, world y_top just under the top edge.
        The light defaults to the middle of what the top 70 % of the frame shows."""
        lt = light or (x, y_top + 0.34 * FH / zoom)
        return cam(t, x, y_top, zoom, rot, radius=radius or 2500 / zoom, strength=strength, light=lt, at=0.012, ax=0.44)

    # ============================================================ 1  HOOK (column A, bottom; frame 0: question, the note, $41)
    q1, q2 = "WHAT WILL $100", "BUY IN 30 YEARS?"
    qs = min(fit(res, q, 3200, "cond", 0.04, cap=760) for q in (q1, q2))
    y1 = HT + qs * 0.80
    y2 = y1 + qs
    add(Txt(q1, XA, y1, qs, -2.0))
    add(Txt(q2, XA, y2, qs, -2.0, rgb=ACC))
    add(PenMark("underline", XA, y2 + qs * 0.15, tw(q2, qs) * 1.02, qs * 0.05, t_in=0.08, dur=0.55, width=max(20, qs * 0.038), seed=2, rgb=ACC))
    HW = 2950                                       # the hook's note
    HH = HW / 2.5
    hny = y2 + qs * 0.32 + 170 + HH / 2
    t41 = W(1, "forty") - 0.05
    h_steps = [(0.16 + (t41 - 0.16) * (i / 30) ** 0.85, left(i)) for i in range(1, 31)]    # one slice per year, the last on "forty-one"
    hnote = add(Note(XA, hny, HW, -2.0, steps=h_steps, rot=-1.2, fall=(90, 520), fall_dur=0.7, drop=False, tick_every=3, tick_gain=0.22))
    PS = 1180                                       # the payoff
    py = hny + HH / 2 + 210 + PS * 0.72
    px0 = XA - 1600
    n41 = add(Num(px0, py, PS, round(BUYS[30]), -1.0, dur=0.01, prefix="$", rgb=ACC, align="left", sfx=False))
    n41w = n41.width(res)
    tx = px0 + n41w + 300
    add(Txt("OF TODAY'S", tx, py - PS * 0.72 + 390 * 0.72 + 40, 390, -1.0, align="left", max_w=XA + 1600 - tx))
    add(Txt("GOODS", tx, py - 30, 390, -1.0, align="left", max_w=XA + 1600 - tx))
    add(Txt("ILLUSTRATION  ·  ASSUMES 3% INFLATION A YEAR", XA, py + 350, 152, -1.0, rgb=S.mute, track=0.06, max_w=3200))
    HB = py + 410                                   # bottom of the hook
    hh, hcy = HB - HT, (HT + HB) / 2
    w1, w100 = tw(q1, qs), tw("$100", qs)
    add(PenMark("underline", XA + w1 / 2 - w100 / 2, y1 + qs * 0.13, w100 * 1.04, qs * 0.05, t_in=W(1, "hundred") - 0.05, dur=0.35,
                width=24, seed=5, rgb=INK))
    add(PenMark("ellipse", px0 + n41w / 2 + 45, py - PS * 0.36, n41w + 190, PS * 0.9, t_in=t41, dur=0.5, width=28, seed=8, rot=-1.5, rgb=INK))
    add(PenMark("underline", tx + tw("GOODS", 390) / 2, py + 55, tw("GOODS", 390) * 1.05, 36, t_in=W(1, "today") - 0.05, dur=0.35, width=22,
                seed=4, rgb=INK))
    cue("impact", 0.04, 0.45)
    cue("boom", t41 + 0.02, 0.4)
    film.shake(t41 + 0.02, 9, 0.3)
    z0 = cam.fit(3200, hh, 0.88)                    # the block is nearly as wide as the safe box: the push ends at 0.93
    blk(0.0, XA, hcy, 3200, hh, z0, -0.5, strength=0.14)
    blk(W(1, "hundred") + 0.2, XA, hcy + 10, 3200, hh, z0 * 1.02, -0.3, strength=0.16)
    blk(t41 + 0.45, XA, hcy + 25, 3200, hh, z0 * 1.05, 0.1, strength=0.26, light=(XA - 400, py - 500), radius=3200)
    blk(E(1) + 0.12, XA, hcy + 30, 3200, hh, z0 * 1.057, 0.2, strength=0.26, light=(XA - 400, py - 500), radius=3200)
    add(Veil(film, XA - 1950, HT - 200, XA + 1950, HB + 150, L(2) + 0.55, t_back, strength=0.97))

    # ============================================================ 2-3  THE ASSUMPTION (column A, top)
    ax0, ax1 = XA - 1600, XA + 1600
    add(Tag("THE ASSUMPTION", ax0, AT, 300, L(2) - 0.15, rgb=INK, align="left"))
    PW1 = 3160
    ph1 = PW1 * doc.meta["P01"]["h"] / doc.meta["P01"]["w"]
    pcy = AT + 520 + ph1 / 2
    add(Print("P01", XA, pcy, PW1, rot=0.8, t_in=L(2) - 0.1, pin=False, border=0.02))
    TS = 1450                                       # the 3%
    ty3 = pcy + ph1 / 2 + 230 + TS * 0.72
    t3 = W(2, "three") - 0.05
    n3 = add(Num(ax0, ty3, TS, INF * 100, t3, dur=0.01, suffix="%", rgb=ACC, align="left", hit=0.5))
    n3w = n3.width(res)
    rx = ax0 + n3w + 290
    add(Txt("PRICES RISE", rx, ty3 - TS * 0.72 + 340 * 0.72 + 30, 340, W(2, "prices") - 0.08, align="left", max_w=ax1 - rx))
    add(Txt("EACH YEAR", rx, ty3 - TS * 0.72 + 340 * 0.72 + 30 + 420, 340, W(2, "year") - 0.2, align="left", max_w=ax1 - rx))
    film.shake(t3, 8, 0.3)
    t_as = W(3, "round") - 0.1
    add(Tag("ASSUMED", rx + 20, ty3 - 330, 300, t_as, rot=-3, rgb=ACCF, text_rgb=WHITE, align="left"))
    add(PenMark("ellipse", ax0 + n3w / 2 + 60, ty3 - TS * 0.36, n3w + 110, TS * 0.88, t_in=t_as + 0.15, dur=0.5, width=28, seed=6, rot=-2, rgb=INK))
    cy3 = ty3 + 500
    add(Txt("REAL INFLATION VARIES", XA, cy3, 400, W(3, "Real") - 0.08, type_on=0.45, max_w=3200))
    add(PenMark("underline", XA, cy3 + 75, 3150, 40, t_in=W(3, "every") - 0.05, dur=0.4, width=24, seed=9, rgb=ACC))
    AB = cy3 + 160                                  # bottom of the cluster
    ah, acy = AB - AT, (AT + AB) / 2
    za = cam.fit(3200, ah, 0.875)
    blk(L(2) + 0.45, XA, acy, 3200, ah, za, 0.3, light=(XA, pcy + 300))
    blk(t3 + 0.4, XA, acy + 15, 3200, ah, za * 1.025, 0.1, strength=0.26, light=(XA - 500, ty3 - 500), radius=3200)
    blk(t_as + 0.45, XA, acy + 20, 3200, ah, za * 1.03, -0.1, strength=0.26, light=(XA - 200, ty3 - 400), radius=3200)
    blk(W(3, "every") + 0.3, XA, acy + 30, 3200, ah, za * 1.035, -0.2, strength=0.26, light=(XA, cy3 - 500), radius=3200)
    blk(E(3) + 0.12, XA, acy + 32, 3200, ah, za * 1.04, -0.25, strength=0.26, light=(XA, cy3 - 500), radius=3200)
    add(Veil(film, XA - 1950, AT - 200, XA + 1950, AB + 150, L(4) + 0.5, t_back, strength=0.97))

    # ============================================================ 4-7  THE STRIP (column B): one slice a year
    nx0, nx1 = XB - NW / 2, XB + NW / 2
    R = [SB + 1700 + PITCH * k for k in range(4)]   # centres of the four notes: today, year 10, 20, 30
    railx = XB - 1610
    add(Tag("WHAT $100 CASH CAN BUY", railx - 20, SB, 300, L(4) - 0.25, rgb=INK, align="left"))
    add(Txt("ILLUSTRATION  ·  ASSUMES 3% INFLATION A YEAR", railx - 20, SB + 630, 170, L(4) - 0.1, rgb=S.mute, align="left", track=0.06,
            max_w=3050))
    t_note = W(4, "hundred") - 0.1
    t_dr = W(4, "drawer") - 0.12
    add(Drawer(XB, R[0], NW, NH, t_dr))
    add(Note(XB, R[0], NW, t_note))
    add(Txt("TODAY", nx0, R[0] - NH / 2 - 165, 240, t_note + 0.1, align="left"))
    add(Txt("IN A DRAWER", nx1, R[0] - NH / 2 - 165, 200, t_dr + 0.1, rgb=S.mute, align="right", track=0.07))
    # each later note is a copy that slides ten years down the rail, losing one slice a year, and lands on its number
    slide = [None,
             (W(5, "ten") - 0.3, W(5, "seventy") - 0.12),
             (L(6) - 0.2, W(6, "fifty") - 0.1),
             (L(7) - 0.2, W(7, "forty") - 0.1)]
    sizes = [None, 600, 760, 960]
    runs, lands = [], [None]
    for k in (1, 2, 3):
        ta, tb = slide[k]
        steps = [(ta + (tb - ta) * inv_ease(i / 10), left(10 * (k - 1) + i)) for i in range(1, 11)]
        nk = add(Note(XB, R[k], NW, ta, steps=steps, f0=left(10 * (k - 1)), move=(ta, tb, (0, -PITCH)), drop=False,
                      pulse=W(9, "never") - 0.1 + 0.08 * k, z=20 + k))
        runs.append((ta, tb, 10 * (k - 1), 10 * k))
        add(Txt(f"YEAR {10 * k}", nx0, R[k] - NH / 2 - 90, 240, tb - 0.15, align="left"))
        val = round(BUYS[10 * k])
        ex = nk.edge_x()
        t_land = tb + 0.07
        lands.append(t_land)
        add(Num((ex + nx1) / 2, R[k] + sizes[k] * 0.36, sizes[k], val, t_land, dur=0.01, prefix="$", rgb=ACC if k == 3 else INK,
                max_w=nx1 - ex - 150, hit=0.55 if k == 3 else 0.4))
        assert abs((ex - nx0) / NW * 100 - BUYS[10 * k]) < 1e-6          # the note is cut to exactly what it buys
    add(Rail(railx, R[0], 30, PITCH / 10, runs, L(4) - 0.1))
    add(Txt("OF TODAY'S GOODS", nx1, R[1] - NH / 2 - 90, 210, W(5, "today") - 0.1, rgb=S.mute, align="right", track=0.07))
    ex3 = nx0 + NW * left(30)
    add(PenMark("ellipse", (ex3 + nx1) / 2, R[3], tw("$41", 960, 0.03) + 330, 900, t_in=lands[3] + 0.12, dur=0.45, width=26, seed=11, rot=-2,
                rgb=INK))
    cue("boom", lands[3], 0.35)
    film.shake(lands[3], 9, 0.3)
    ytop = SB - 260                                 # frame top just above the cluster's title
    view(L(4) + 0.42, XB, ytop, 0.93, 0.2, light=(XB, R[0]))
    view(E(4) + 0.05, XB, ytop + 30, 0.94, 0.1, light=(XB, R[0] + 200))
    view(slide[1][1] + 0.4, XB, ytop + 120, 0.95, -0.1, light=(XB + 300, R[1]))
    view(E(5) + 0.05, XB, ytop + 160, 0.955, -0.2, light=(XB + 300, R[1]))
    gap = [R[k] + NH / 2 + 200 for k in range(4)]   # a clean frame top: between a note (and the drawer's handle) and the next label
    view(slide[2][1] + 0.35, XB, gap[0], 0.96, 0.0, light=(XB + 400, R[2]))               # rows 1 and 2
    view(E(6) + 0.05, XB, gap[0] + 15, 0.965, 0.1, light=(XB + 400, R[2]))
    view(lands[3] + 0.4, XB, gap[1] - 40, 0.97, 0.2, light=(XB + 500, R[3]), strength=0.3)  # rows 2 and 3
    view(E(7) + 0.2, XB, gap[1] - 25, 0.985, 0.3, light=(XB + 500, R[3]), strength=0.3)

    # ============================================================ 8  AT THE FED'S 2% GOAL (column B, under the strip)
    FT = R[3] + NH / 2 + 420                        # top of the tag
    ftag = add(Tag("AT THE FED'S 2% GOAL", nx0, FT + 50, 250, W(8, "Federal") - 0.15, rgb=FLINE, text_rgb=WHITE, align="left"))
    RF = FT + 375 + 170 + NH / 2
    t_f0, t_f1 = W(8, "thirty") - 0.1, W(8, "fifty") - 0.12
    f_steps = [(t_f0 + (t_f1 - t_f0) * (i / 30), left(i, FED)) for i in range(1, 31)]
    fnote = add(Note(XB, RF, NW, W(8, "Federal") + 0.1, steps=f_steps, line=FLINE, paper=FPAPER, tick_every=3, tick_gain=0.25))
    add(Txt("YEAR 30", nx1, FT + 300, 240, W(8, "Federal") + 0.2, align="right", max_w=NW - ftag.width(res) - 110))
    exf = fnote.edge_x()
    assert abs((exf - nx0) / NW * 100 - FED30) < 1e-6
    t55 = t_f1 + 0.07
    add(Num((exf + nx1) / 2, RF + 760 * 0.36, 760, round(FED30), t55, dur=0.01, prefix="$", rgb=FLINE, max_w=nx1 - exf - 150, hit=0.45))
    add(Txt("FEDERAL RESERVE  ·  LONGER-RUN GOAL: 2% INFLATION", XB, RF + NH / 2 + 260, 180, W(8, "goal") - 0.1, rgb=S.mute, track=0.05, max_w=NW))
    add(Txt("PCE PRICE INDEX  ·  SOURCE: FEDERALRESERVE.GOV", XB, RF + NH / 2 + 490, 180, W(8, "goal") + 0.15, rgb=S.mute, track=0.05, max_w=NW))
    SBOT = RF + NH / 2 + 560                        # bottom of column B
    view(L(8) + 0.5, XB, gap[2] - 30, 0.96, 0.0, light=(XB, FT + 300))
    view(W(8, "two") + 0.35, XB, gap[2] - 20, 0.97, -0.1, light=(XB, RF))
    view(t55 + 0.4, XB, gap[2] - 5, 0.985, -0.2, light=(XB + 400, RF), strength=0.3)
    view(E(8) + 0.15, XB, gap[2], 0.99, -0.25, light=(XB + 400, RF), strength=0.3)

    # ============================================================ 9  THE BILL NEVER CHANGED (the whole staircase)
    t_nv = W(9, "never") - 0.1
    add(Tag("STILL A $100 BILL", XB + 420, R[3] - NH / 2 - 60 - 365, 290, t_nv, rot=-2, rgb=NLINE, text_rgb=WHITE))
    cue("shimmer", t_nv, 0.35)
    zw = 0.7 * FH / (R[3] + NH / 2 + 330 - (SB - 300))     # the caption band's edge falls between the 30-year note and the 2% row
    view(L(9) + 0.45, XB, SB - 300, zw, 0.0, light=(XB, R[2]), radius=4200, strength=0.16)
    view(W(9, "Prices") - 0.15, XB, SB - 290, zw * 1.02, 0.1, light=(XB, R[2]), radius=4200, strength=0.16)

    # ============================================================ 10-11  THE SAME BASKET (column C, bottom): the receipt
    cx0, cx1 = XC - 1600, XC + 1600
    add(Tag("THE SAME BASKET", cx0, RT, 300, W(9, "Prices"), rgb=ACCF, text_rgb=WHITE, align="left"))
    add(Txt("ILLUSTRATION  ·  ASSUMES 3% INFLATION A YEAR", cx0, RT + 620, 170, E(9) - 0.1, rgb=S.mute, align="left", track=0.06, max_w=3050))
    y0 = RT + 770
    PW2 = 1700
    ph2 = PW2 * doc.meta["P02"]["h"] / doc.meta["P02"]["w"]
    K = 15.0                                        # receipt scale, world px per dollar: the $243 receipt is 2.43 x the $100 one
    add(Print("P02", cx0 + PW2 / 2 + 20, y0 + ph2 / 2, PW2, rot=-1.0, t_in=E(9) - 0.25, pin=False, border=0.02))
    add(Tag("TODAY: $100", cx0 + PW2 / 2 + 20, y0 + ph2 - 250, 250, W(10, "hundred") - 0.08, rot=-1.0, rgb=INK))
    t134, t181, t243 = W(10, "one") - 0.05, W(10, "one", 1) - 0.05, W(11, "two") - 0.05
    RWD = 1150
    rcx = cx1 - RWD / 2 - 40
    rc = add(Receipt(rcx, y0, RWD, [(W(10, "basket") + 0.25, K * P, "$100"), (t134, K * NEED[10], f"${NEED[10]:.0f}"),
                                    (t181, K * NEED[20], f"${NEED[20]:.0f}"), (t243, K * NEED[30], f"${NEED[30]:.0f}")],
                     L(10) + 0.1, "THE SAME BASKET", "ILLUSTRATION"))
    lx1 = rcx - RWD / 2 - 60
    for i, (yrs, tn, tl, size, rgb) in enumerate(((10, t134, W(10, "ten") - 0.12, 480, INK), (20, t181, W(10, "twenty") - 0.12, 560, INK),
                                                  (30, t243, W(11, "thirty") - 0.12, 720, ACC)), start=1):
        ly = rc.end_y(i)
        add(Level(cx0, lx1 + 40, ly, tn - 0.05, S.mute, width=8, dash=(40, 30), alpha=0.8))
        add(Num(lx1, ly - 55, size, round(NEED[yrs]), tn, dur=0.01, prefix="$", rgb=rgb, align="right", hit=0.55 if yrs == 30 else 0.4))
        room = lx1 - tw(f"${NEED[yrs]:.0f}", size, 0.03) - 130 - cx0
        if room > 800:                                # the label shares the number's line when it fits, else it sits above it
            add(Txt(f"IN {yrs} YEARS", cx0, ly - 55, 240, tl, align="left", max_w=room))
        else:
            add(Txt(f"IN {yrs} YEARS", cx0, ly - 55 - size * 0.72 - 80, 240, tl, align="left"))
    cue("boom", t243, 0.35)
    film.shake(t243, 9, 0.3)
    CB = rc.end_y(3) + 150                          # bottom of the cluster
    rtop = RT - 240
    view(E(9) + 0.1, XC, rtop, 0.93, 0.2, light=(XC, y0 + 700))
    view(W(10, "basket") + 0.3, XC, rtop + 25, 0.935, 0.15, light=(XC + 100, y0 + 800))
    view(t134 + 0.4, XC, rtop + 60, 0.94, 0.1, light=(XC + 200, rc.end_y(1) - 300))
    view(t181 + 0.4, XC, rtop + 130, 0.95, -0.1, light=(XC + 200, rc.end_y(2) - 300))
    view(E(10) + 0.02, XC, rtop + 160, 0.955, -0.15, light=(XC + 200, rc.end_y(2) - 200))
    low = RT + 475                                  # frame top between the tag and the assumption line: the long receipt clears the band
    view(t243 + 0.4, XC, low, 0.985, -0.25, light=(XC, rc.end_y(3) - 500), strength=0.3)
    view(E(11) + 0.15, XC, low + 10, 0.995, -0.3, light=(XC, rc.end_y(3) - 500), strength=0.3)
    add(Veil(film, XC - 1950, RT - 150, XC + 1950, CB + 200, L(12) + 0.35, t_back, strength=0.97))

    # ============================================================ 12-13  THE HURDLE (column C, top)
    add(Tag("THE HURDLE", cx0, UT, 300, L(12) - 0.12, rgb=INK, align="left"))
    CWD, CHT = 2700, 2450
    ccx, ccy = XC + 250, UT + 640 + CHT / 2
    t_cash = W(12, "money") - 0.1
    t_pr, t_pr1 = W(12, "grow") - 0.1, W(12, "prices") + 0.05
    chart = add(LineChart(ccx, ccy, CWD, CHT, [
        dict(values=CASH_PATH, t=t_cash, dur=1.3, rgb=INK, label="CASH IN A DRAWER", label_pos="below"),
        dict(values=NEED_PATH, t=t_pr, dur=t_pr1 - t_pr, rgb=ACC, width=34),
    ], t_in=L(12) - 0.15, y_min=60, y_max=262, x_labels=[(0.0, "TODAY"), (1 / 3, "10"), (2 / 3, "20"), (1.0, "30 YEARS")],
        y_labels=[(P, f"${P}")], note="ILLUSTRATION  ·  ASSUMES 3% A YEAR", label_size=230, tick_size=175))
    up = [chart.point(1, i) for i in range(31)]
    lo = [chart.point(0, i) for i in range(31)]
    add(Wedge(up, lo, t_pr, t_pr1 - t_pr))
    ex_, ey_ = up[-1]
    cl = ccx - CWD / 2
    add(Level(cl, ex_, ey_, t_pr1, S.mute, width=8, dash=(40, 30), alpha=0.8))
    add(Num(cl + 90, ey_ - 70, 420, round(NEED[30]), t_pr1, dur=0.01, prefix="$", rgb=ACC, align="left", hit=0.4))
    add(Txt("PRICES", cl + 90 + tw("$243", 420, 0.03) + 110, ey_ - 70, 260, W(12, "prices") - 0.05, rgb=ACC, align="left"))
    eqy = ccy + CHT / 2 + 175 * 2.6 + 520           # under the chart's note
    parts = [("YOUR GROWTH", GREENT, W(12, "least") - 0.1), ("  -  INFLATION", ACC, W(12, "fast") - 0.05), ("  =  REAL GROWTH", INK, L(13) + 0.05)]
    es = fit(res, "".join(p[0] for p in parts), 3150, "cond", 0.04, cap=330)
    exx = XC - tw("".join(p[0] for p in parts), es) / 2
    for txt, rgb, tp in parts:
        add(Txt(txt, exx, eqy, es, tp, rgb=rgb, align="left"))
        exx += tw(txt, es) + es * 0.04
    add(PenMark("underline", XC, eqy + 80, 3150, 40, t_in=W(13, "stand") - 0.05, dur=0.4, width=24, seed=12, rgb=INK))
    UB = eqy + 170                                  # bottom of the cluster
    utop = UT - 240
    view(L(12) + 0.45, XC, utop, 0.93, -0.2, light=(XC, ccy))
    view(t_pr + 0.5, XC, utop + 40, 0.94, -0.1, light=(XC + 300, ccy - 200))
    view(t_pr1 + 0.35, XC, utop + 80, 0.955, 0.1, light=(XC, ccy - 300), strength=0.28)
    view(W(13, "stand") + 0.3, XC, utop + 110, 0.965, 0.2, light=(XC, eqy - 700), strength=0.28)

    # ============================================================ 13 (end)  the whole desk; the question returns (loop)
    end_card(film, doc, "WHAT WILL $100 BUY IN 30 YEARS?", (XA - 1680, min(SB, AT, UT) - 60, XC + 1680, max(HB, SBOT, CB) + 60),
             t_move=E(13) + 0.12, t_in=W(13, "because") - 0.1, sub="ABOUT $41 OF TODAY'S GOODS  ·  AT 3% A YEAR", rgb=INK, text_rgb=WHITE,
             light=(XB, R[2]))
    assert AB + 150 < HT - 600 and UB + 150 < RT - 300, (AB, HT, UB, RT)
    if "--report" in sys.argv:
        print(T.report())
    return film
