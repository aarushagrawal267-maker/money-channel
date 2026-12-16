"""082 WARREN BUFFETT: 99% OF HIS FORTUNE CAME AFTER 52.  Vertical Short (1080x1920), slate look, gold accent.
Remake of 032_buffett_after_50: every number comes from pipeline/specs/032_buffett_after_50.py (re-checked below).

One board, one camera, and the board IS the chart: his age runs left to right along the floor (100 world px
per year, age 11 at x = 0), his Forbes net worth runs up (8,000 px = $154 billion).

      HOOK  question, print, 99%+                      NOV 2026 · AGE 96   $154 BILLION  o  <- the curve ends here
      (top left: the empty part of the chart)                                            |]
                                                        9+ DOUBLINGS   +$77 BILLION      |]  the last doubling
                                                   - - - - - - - - half way: $77B - - - -/]
                                                        ≈16% A YEAR × 44 YEARS          /
      MARCH 1942             [sign]   AGE 52 · 1982     ×2 EVERY ~5 YEARS             /
      AGE 11                 print    $250 MILLION                               __,-'
      o----------|----------|----------|--o=======================================        <- the age line
      11         20         30         40  52        60         70         80      90  96
      [== INVESTING SINCE AGE 11 ==========]  (green bar; runs on to 96 in the last shot)

The camera starts on the hook, drops down a red string to the first pin (age 11), travels right along the
age line to the second pin (age 52, $250 million), glides on with the gold curve while it hugs the floor,
rides it up when it turns vertical, lands on $154 billion, comes back down for the pace and the doublings,
takes the top half of the chart for the last doubling, and pulls back over the whole board.

World units are 4K px at zoom 1; a vertical frame at zoom z shows 3840/z x 6827/z. kit.Cam keeps every hero
in the top 70 % / left 88 % of the frame; kit.CaptionBand keeps the caption band clean. Every time comes
from the voice (kit.Timing: heard word times), so a new take re-times the film.

Items written here (not in the kit; all reusable): Keys (value over time, invertible), AgeAxis (a rail that
draws on with ticks popping as it passes), Marker (pin on a stem), Curve (a graph revealed left to right
with a head dot, glow and a soft fill), Doublings (dots with a label popping along a curve), Bracket
(dashed level line + bracket + wash for one band of a chart), Span (a bar that grows with a reach function),
Slip (a paper strip for a stamp to land on, so red ink reads on a dark board). Veil is copied from 080.
"""
import math
import pathlib
import sys

import skia

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "_kit"))    # films/_kit
import kit                                                                       # noqa: E402
from kit import GOLD, GREEN, Cam, CaptionBand, Num, Shade, Tag, Timing, Txt, end_card, fit, put  # noqa: E402
from engine import (Film, Item, PenMark, Print, Stamp, StringLine, clamp, draw_pin, drop_anim, ease_in_out,  # noqa: E402
                    ease_out_back, ease_out_cubic, paint, paper_fill, partial_path, ramp, tile_image)

# ------------------------------------------------------------------ facts: pipeline/specs/032_buffett_after_50.py
BORN = 1930                                             # born Aug 30, 1930
FORBES_1982_YEAR, FORBES_1982_AGE, FORBES_1982_WORTH = 1982, 52, 250e6      # the first Forbes 400 list
NOW_YEAR, NOW_WORTH = 2026, 154e9                       # Forbes real-time estimate, Nov 1, 2026
FIRST_STOCK_YEAR, FIRST_STOCK_AGE = 1942, 11            # Berkshire Hathaway 2018 letter: March 11, 1942

assert FORBES_1982_YEAR - BORN == FORBES_1982_AGE                             # "at fifty-two"
NOW_AGE = NOW_YEAR - BORN
assert NOW_AGE == 96                                                          # birthday Aug 30 has passed by Nov
SHARE_AFTER_52 = (NOW_WORTH - FORBES_1982_WORTH) / NOW_WORTH
assert SHARE_AFTER_52 > 0.99                                                  # "more than ninety-nine percent"
YEARS = NOW_YEAR - FORBES_1982_YEAR
assert YEARS == 44                                                            # "for forty-four years"
MULTIPLE = NOW_WORTH / FORBES_1982_WORTH
CAGR = MULTIPLE ** (1 / YEARS) - 1
assert 0.155 < CAGR < 0.16 and round(CAGR * 100) == 16                        # "about sixteen percent a year"
DOUBLING_TIME = math.log(2) / math.log(1 + CAGR)
assert 4.5 < DOUBLING_TIME < 5.0                                              # "roughly every five years"
DOUBLINGS = math.log2(MULTIPLE)
assert 9 < DOUBLINGS < 9.5 and int(DOUBLINGS) == 9                            # "after nine doublings" (shown as 9+)
LAST_DOUBLING_GAIN = NOW_WORTH / 2
assert LAST_DOUBLING_GAIN == 77e9                                             # "the last one alone added about 77 billion"
assert LAST_DOUBLING_GAIN > NOW_WORTH / 2 - FORBES_1982_WORTH                 # ...more than all the growth before it
assert FORBES_1982_AGE - FIRST_STOCK_AGE > 40 and FIRST_STOCK_YEAR - BORN - 1 == FIRST_STOCK_AGE
assert FORBES_1982_YEAR - FIRST_STOCK_YEAR == 40                              # "four decades later"


def worth(age):
    """The old spec's SMOOTHED illustration (not his actual yearly path): constant growth between the two Forbes points."""
    return FORBES_1982_WORTH * (1 + CAGR) ** (age - FORBES_1982_AGE)


assert abs(worth(NOW_AGE) - NOW_WORTH) < 1e6

# ------------------------------------------------------------------ the board
LOOK = "slate"
PPY, H = 100.0, 8000.0                           # world px per year of age; chart height for $154 billion
TOP, BOT = -9000, 2050                           # the board
RIGHT = 8900


def X(age):
    return (age - FIRST_STOCK_AGE) * PPY


def Y(value):
    return -H * value / NOW_WORTH


X52, X96 = X(FORBES_1982_AGE), X(NOW_AGE)
Y_HALF, Y_TOP = Y(LAST_DOUBLING_GAIN), Y(NOW_WORTH)


# ------------------------------------------------------------------ items written for this film
class Keys:
    """A value over time: [(t, v), ...] joined by straight pieces (v never falls). at(t) -> v, when(v) -> t."""

    def __init__(self, keys):
        self.k = sorted(keys)

    def at(self, t):
        k = self.k
        if t <= k[0][0]:
            return k[0][1]
        for (t0, v0), (t1, v1) in zip(k, k[1:]):
            if t <= t1:
                return v0 + (v1 - v0) * (t - t0) / max(1e-9, t1 - t0)
        return k[-1][1]

    def when(self, v):
        k = self.k
        if v <= k[0][1]:
            return k[0][0]
        for (t0, v0), (t1, v1) in zip(k, k[1:]):
            if v0 < v <= v1:
                return t0 + (t1 - t0) * (v - v0) / (v1 - v0)
        return k[-1][0]


class AgeAxis(Item):
    """A horizontal rail that draws on as far as reach.at(t) (in axis units), with ticks that pop as the
    rail passes them: a label under each tick and a smaller line under that. x_of(unit) -> world x."""
    z = 12

    def __init__(self, x_of, y, a0, a1, ticks, reach, t_in, label="AGE {}", sub=None, size=230, sub_size=165, tick_h=120,
                 width=14, t_out=None, sfx=True, **style):
        super().__init__(t_in, t_out, None, sfx)
        self.st = kit._style(style)
        self.x_of, self.y, self.a0, self.a1, self.reach = x_of, y, a0, a1, reach
        self.label, self.sub, self.size, self.sub_size, self.tick_h, self.wd = label, sub, size, sub_size, tick_h, width
        self.ticks = [(a, reach.when(a)) for a in ticks]

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x_of(self.a0) - 400, self.y - 200, self.x_of(self.a1) + 400, self.y + self.tick_h + self.size * 2.6)

    def cues(self):
        return [("tick", tt, 0.3, {}) for _, tt in self.ticks]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.2)
        if a <= 0:
            return
        st = self.st
        xr = self.x_of(clamp(self.reach.at(t), self.a0, self.a1))
        c.drawLine(self.x_of(self.a0), self.y, xr, self.y, paint(st.mute, 0.9 * a, stroke=self.wd))
        for age, tt in self.ticks:
            u = ramp(t, tt, 0.25)
            if u <= 0:
                continue
            x = self.x_of(age)
            c.drawLine(x, self.y, x, self.y + self.tick_h * ease_out_back(u), paint(st.ink, 0.9 * a, stroke=self.wd))
            ly = self.y + self.tick_h + self.size * 0.95
            put(c, res, self.label.format(age), x, ly, self.size, st.ink, a * u, "cond", 0.05, "center", None, st.shadow)
            if self.sub:
                put(c, res, self.sub(age), x, ly + self.sub_size * 1.25, self.sub_size, st.mute, a * u, "cond", 0.06, "center", None, st.shadow)


class Marker(Item):
    """A pin on a line: a dot on the line, a thin stem that draws up to (x, y - h), a pin at its top."""
    z = 30

    def __init__(self, x, y, h, t_in, rgb=None, width=12, r=46, t_out=None, sfx=True, **style):
        super().__init__(t_in, t_out, None, sfx)
        self.st = kit._style(style)
        self.x, self.y, self.h, self.wd, self.r = x, y, h, width, r
        self.rgb = rgb if rgb is not None else self.st.ink

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 300, self.y - self.h - 300, self.x + 300, self.y + 300)

    def cues(self):
        return [("pop", self.t_in, 0.6, {})]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.1)
        if a <= 0:
            return
        u = ease_out_cubic(ramp(t, self.t_in + 0.05, 0.45))
        c.drawLine(self.x, self.y, self.x, self.y - self.h * u, paint(self.st.mute, 0.8 * a, stroke=self.wd))
        k = ease_out_back(ramp(t, self.t_in, 0.3), 2.0)
        c.drawCircle(self.x, self.y, self.r * 1.9 * k, paint(self.rgb, 0.22 * a))
        c.drawCircle(self.x, self.y, self.r * k, paint(self.rgb, a))
        c.drawCircle(self.x, self.y, self.r * 0.42 * k, paint((14, 16, 18), a))
        if u > 0.9:
            draw_pin(c, self.x, self.y - self.h, r=38, a=a)


class Curve(Item):
    """A function graph revealed from left to right: reach(t) -> the world x the line has reached. A thick
    line with a glow, a soft fill between it and base_y, and a bright head dot that rides the line; when
    the line is complete the head stays as the end point with one spreading ring."""
    z = 16

    def __init__(self, pts, reach, t_in, base_y, width=44, rgb=GOLD, fill=0.26, t_out=None, sfx=True, **style):
        super().__init__(t_in, t_out, None, sfx)
        self.st = kit._style(style)
        self.pts, self.reach, self.base_y, self.wd, self.rgb, self.fill = pts, reach, base_y, width, rgb, fill
        p = skia.Path(); p.moveTo(*pts[0])
        for q in pts[1:]:
            p.lineTo(*q)
        self.path = p
        f = skia.Path(p); f.lineTo(pts[-1][0], base_y); f.lineTo(pts[0][0], base_y); f.close()
        self.area = f
        self.top = min(y for _, y in pts)
        self.t_done = None

    def y_at(self, x):
        pts = self.pts
        if x <= pts[0][0]:
            return pts[0][1]
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            if x <= x1:
                return y0 + (y1 - y0) * (x - x0) / max(1e-9, x1 - x0)
        return pts[-1][1]

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.pts[0][0] - 400, self.top - 500, self.pts[-1][0] + 500, self.base_y + 300)

    def cues(self):
        return [("pencil", self.t_in, 0.45, {"dur": 1.6})]

    def draw(self, c, res, t):
        a = self.fade(t)
        x = min(self.reach(t), self.pts[-1][0])
        if a <= 0 or x <= self.pts[0][0]:
            return
        st, wd = self.st, self.wd
        done = x >= self.pts[-1][0] - 0.5
        c.save()
        c.clipRect(skia.Rect.MakeLTRB(self.pts[0][0] - 200, self.top - 400, x, self.base_y + 200), skia.ClipOp.kIntersect, True)
        g = skia.GradientShader.MakeLinear([skia.Point(0, self.top), skia.Point(0, self.base_y)],
                                           [skia.Color(*self.rgb, int(255 * self.fill * a)), skia.Color(*self.rgb, int(255 * 0.03 * a))])
        fp = skia.Paint(AntiAlias=True); fp.setShader(g)
        c.drawPath(self.area, fp)
        if st.glow > 0:
            c.drawPath(self.path, paint(self.rgb, 0.4 * a * st.glow, stroke=wd * 2.4, blur=wd))
        c.drawPath(self.path, paint(self.rgb, a, stroke=wd))
        c.restore()
        hx, hy = x, self.y_at(x)
        if done:
            if self.t_done is None:
                self.t_done = t
            w = ramp(t, self.t_done, 0.8)
            if w < 1:
                c.drawCircle(hx, hy, wd * (1.4 + 5 * ease_out_cubic(w)), paint(self.rgb, 0.7 * a * (1 - w), stroke=16))
        c.drawCircle(hx, hy, wd * 2.6, paint(self.rgb, 0.25 * a, blur=wd))
        c.drawCircle(hx, hy, wd * 1.35, paint(self.rgb, a))
        c.drawCircle(hx, hy, wd * 0.6, paint((255, 250, 236), a))


class Doublings(Item):
    """Dots that pop one after another along a curve, each with a small label (default "×2").
    pts = [dict(x, y, t, side)]: side "up" writes the label above-left of the dot, "down" below-right."""
    z = 62

    def __init__(self, pts, label="×2", size=340, r=58, rgb=GOLD, t_out=None, sfx=True, **style):
        super().__init__(min(p["t"] for p in pts), t_out, None, sfx)
        self.st = kit._style(style)
        self.pts, self.label, self.size, self.r, self.rgb = pts, label, size, r, rgb

    def bounds(self, res):
        xs = [p["x"] for p in self.pts]; ys = [p["y"] for p in self.pts]
        return skia.Rect.MakeLTRB(min(xs) - 900, min(ys) - 900, max(xs) + 900, max(ys) + 900)

    def cues(self):
        return [("pop", p["t"], min(0.7, 0.3 + 0.045 * i), {}) for i, p in enumerate(self.pts)]

    def draw(self, c, res, t):
        fa = self.fade(t)
        if fa <= 0:
            return
        for p in self.pts:
            a = fa * ramp(t, p["t"], 0.08)
            if a <= 0:
                continue
            k = ease_out_back(ramp(t, p["t"], 0.3), 2.2)
            w = ramp(t, p["t"], 0.7)
            x, y = p["x"], p["y"]
            if w < 1:
                c.drawCircle(x, y, self.r * (1 + 3.4 * ease_out_cubic(w)), paint(self.rgb, 0.7 * a * (1 - w), stroke=14))
            c.drawCircle(x, y, self.r * 1.25 * k, paint((14, 16, 18), a))
            c.drawCircle(x, y, self.r * k, paint(self.rgb, a))
            c.drawCircle(x, y, self.r * 0.45 * k, paint((14, 16, 18), a))
            la = a * ramp(t, p["t"] + 0.04, 0.2)
            if p.get("side", "up") == "up":
                put(c, res, self.label, x - self.r * 0.6, y - self.r * 2.2, self.size, self.st.ink, la, "cond", 0.02, "right", None, self.st.shadow)
            else:
                put(c, res, self.label, x + self.r * 1.9, y + self.size * 0.95, self.size, self.st.ink, la, "cond", 0.02, "left", None, self.st.shadow)


class Bracket(Item):
    """One band of a chart, marked: a dashed level line from xl to xr at y0, a bracket at x from y0 up to
    y1 (tick > 0: ticks point left, < 0: right), and a faint wash over the band from xl to xr."""
    z = 15

    def __init__(self, x, y0, y1, xl, t_in, xr=None, dur=0.7, rgb=GOLD, width=24, tick=170, wash=0.07, t_out=None, sfx=True, **style):
        super().__init__(t_in, t_out, None, sfx)
        self.st = kit._style(style)
        self.x, self.y0, self.y1, self.xl, self.dur, self.rgb, self.wd, self.tick = x, y0, y1, xl, dur, rgb, width, tick
        self.xr, self.wash = (x if xr is None else xr), wash
        p = skia.Path(); p.moveTo(x - tick, y0); p.lineTo(x, y0); p.lineTo(x, y1); p.lineTo(x - tick, y1)
        self.path = p

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.xl - 300, min(self.y0, self.y1) - 300, max(self.x, self.xr) + 300, max(self.y0, self.y1) + 300)

    def cues(self):
        return [("pencil", self.t_in, 0.5, {"dur": round(self.dur, 2)}), ("slide", self.t_in, 0.4, {})]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.1)
        if a <= 0:
            return
        u = ease_out_cubic(ramp(t, self.t_in, self.dur * 0.6))
        dp = paint(self.st.ink, 0.6 * a, stroke=12); dp.setPathEffect(skia.DashPathEffect.Make([70, 56], 0))
        c.drawLine(self.xl, self.y0, self.xl + (self.xr - self.xl) * u, self.y0, dp)
        v = ease_in_out(ramp(t, self.t_in + self.dur * 0.3, self.dur * 0.7))
        if v > 0:
            yv = self.y0 + (self.y1 - self.y0) * v
            c.drawRect(skia.Rect.MakeLTRB(self.xl, min(yv, self.y0), self.xr, max(yv, self.y0)), paint(self.rgb, self.wash * a))
            c.drawPath(partial_path(self.path, v), paint(self.rgb, a, stroke=self.wd))


class Span(Item):
    """A horizontal bar from x0 that grows as far as reach(t) (world x): a round start cap, a bright head."""
    z = 13

    def __init__(self, x0, y, reach, t_in, x1, h=84, rgb=GREEN, t_out=None, sfx=True, **style):
        super().__init__(t_in, t_out, None, sfx)
        self.st = kit._style(style)
        self.x0, self.y, self.reach, self.x1, self.h, self.rgb = x0, y, reach, x1, h, rgb

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.y - 300, self.x1 + 300, self.y + 300)

    def cues(self):
        return [("slide", self.t_in, 0.35, {})]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.15)
        x = min(self.reach(t), self.x1)
        if a <= 0:
            return
        h = self.h
        c.drawCircle(self.x0, self.y, h * 0.95, paint(self.rgb, a))
        if x > self.x0:
            r = skia.Rect.MakeLTRB(self.x0, self.y - h / 2, x, self.y + h / 2)
            if self.st.glow > 0:
                c.drawRect(r.makeOutset(30, 30), paint(self.rgb, 0.16 * a, blur=50))
            c.drawRRect(skia.RRect.MakeRectXY(r, h / 2, h / 2), paint(self.rgb, a))
            c.drawCircle(x, self.y, h * 0.8, paint(self.rgb, a))
            c.drawCircle(x, self.y, h * 0.36, paint((236, 255, 244), a))


class Slip(Item):
    """A strip of paper that drops onto the board (something light for a Stamp to land on: red stamp ink is
    hard to read on a dark board). (x, y) = centre."""
    z = 55

    def __init__(self, x, y, w, h, t_in, rot=0.0, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.w, self.h, self.rot = x, y, w, h, rot

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w, self.y - self.w, self.x + self.w, self.y + self.w)

    def cues(self):
        return [("slide", self.t_in, 0.5, {})]

    def draw(self, c, res, t):
        s, a, lift = drop_anim(t, self.t_in, 0.35)
        a *= self.fade(t)
        if a <= 0:
            return
        r = skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, self.w, self.h)
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot + 2.5 * lift); c.scale(s, s)
        c.drawRect(r.makeOffset(10, 22 + 50 * lift), paint((0, 0, 0), 0.55 * a, blur=20 + 40 * lift))
        paper_fill(c, res, r, a, 1.0)
        c.restore()


class Veil(Item):
    """Lets an old cluster sink back into the board: the board's own texture drawn over a world rectangle
    (no dark patch, which a dim-coloured Shade leaves on a textured board). t_out lifts it. From 080."""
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


# ------------------------------------------------------------------ the film
def build_film(doc):
    T = Timing(doc); L, E, W = T.L, T.E, T.W
    dur = doc.duration
    film = Film(dur, fps=30, look=LOOK)
    S = kit.use_look(LOOK)
    film.look["vignette"] = 0.55                                                # heroes sit in the upper half of a tall frame
    film.fade_in, film.fade_out = 0.0, 0.25
    film.room_tone = [[0, dur]]
    add, cue = film.add, film.cue
    cam = Cam(film, "short")
    add(CaptionBand(film))
    res = doc.res()
    RED_STAMP = (206, 36, 30)
    t_back = L(11) + 0.05                                                       # the veil lifts for the pull-back

    def view(t, left, top, zoom, rot=0.0, light=None, radius=None, strength=0.45):
        """Camera key by the frame's LEFT and TOP edge (world px): for shots composed against the frame,
        e.g. so that the caption band falls in the gap between two clusters."""
        fw, fh = kit.frame(zoom, "short")
        film.cam(t, left + fw / 2, top + fh / 2, zoom, rot)
        lx, ly = light or (left + 0.44 * fw, top + 0.36 * fh)
        film.focus(t, lx, ly, radius or 2300 / zoom, strength)

    # ============================================================ A  1  the hook: everything on screen at frame 0
    QX, QW = 1625, 3350                                                         # the block: x -50 .. 3300
    q_lines = ["WHEN DID", "BUFFETT MAKE", "HIS FORTUNE?"]
    qs = min(fit(res, ln, QW, cap=720) for ln in q_lines)
    y = TOP + qs * 0.8
    for i, ln in enumerate(q_lines):
        add(Txt(ln, QX, y, qs, -2.0, rgb=GOLD if i == 2 else S.ink))
        y += qs if i < 2 else 0
    q_bot = y
    add(PenMark("underline", QX, q_bot + qs * 0.15, kit.text_width(res, q_lines[2], qs, "cond", 0.04) * 1.02, qs * 0.05, t_in=0.08, dur=0.55,
                width=28, seed=2, rgb=GOLD))
    row = q_bot + qs * 0.32 + 120                                               # top of the print / number row
    PW = 1250; m = doc.meta["P01"]; PH = PW * m["h"] / m["w"]; pb = 0.035 * PW
    px, py = -50 + PW / 2 + pb, row + PH / 2 + pb
    add(Print("P01", px, py, PW, rot=-1.5, t_in=-1.0, sfx=False))
    p_bot = row + PH + 2 * pb
    add(Tag("WARREN BUFFETT", -40, p_bot + 30, 225, -1.0, rot=-1.5, align="left", sfx=False))
    NX, NW = 2390, 1820                                                         # the number column, right of the print (never on his face)
    ny = row + 245 + 665                                                        # baseline of 99%+
    add(Num(NX, ny, 950, 99, -1.0, suffix="%+", rgb=GOLD, sfx=False, max_w=NW))
    s2 = min(fit(res, "OF HIS FORTUNE", NW, cap=340), fit(res, "CAME AFTER 52", NW, cap=340))
    y52 = ny + 360 + s2 * 1.08
    add(Txt("OF HIS FORTUNE", NX, ny + 360, s2, -1.0))
    add(Txt("CAME AFTER 52", NX, y52, s2, -1.0))
    add(Txt("FORBES ESTIMATES:", NX, y52 + 350, 190, -1.0, rgb=S.mute, track=0.06))
    add(Txt("1982 AND NOV 1, 2026", NX, y52 + 350 + 235, 190, -1.0, rgb=S.mute, track=0.06))
    hook_bot = max(p_bot + 30 + 225 * 1.25, y52 + 350 + 235 + 40)
    hook_cy, hook_h = (TOP + hook_bot) / 2, hook_bot - TOP
    cue("boom", 0.02, 0.45)
    t99 = W(1, "ninety")
    add(PenMark("ellipse", NX, ny - 330, 2180, 1080, t_in=t99 + 0.05, dur=0.6, width=30, seed=8, rot=-1.5, rgb=GOLD))
    add(PenMark("underline", NX, y52 + 80, NW * 0.98, 30, t_in=W(1, "fifty") - 0.05, dur=0.4, width=26, seed=5, rgb=GOLD))

    z0 = cam.block(0.0, QX, hook_cy, QW, hook_h, rot=-0.5, strength=0.3, margin=0.93)
    film.focus_keys[-1] = (0.0, QX, hook_cy, 5600, 0.26)                        # frame 0: the whole block lit
    for t, k, rot, lgt in ((t99 + 0.6, 1.02, 0.2, (NX - 250, ny - 250)), (W(1, "fifty") + 0.4, 1.035, 0.4, (NX - 250, ny + 100)),
                           (E(1) + 0.15, 1.04, 0.4, (NX - 250, ny + 100))):
        cam.block(t, QX, hook_cy, QW, hook_h, rot=rot, zoom=z0 * k)             # a slow push; nothing leaves the frame
        film.focus_keys[-1] = (t, lgt[0], lgt[1], 4300, 0.32)

    # ============================================================ B  2-3  down the string to the first pin: age 11
    SX, SY = 300, p_bot + 30 + 225 * 1.25 - 40                                  # where the string leaves the name tag
    M11 = 1950                                                                  # height of the age-11 stem
    add(StringLine((SX, SY), (X(11), -M11), t_in=L(2) - 0.1, dur=0.8, sag=0.03, width=30, persist=True))
    rail = Keys([(L(3) - 0.25, 11), (L(3) + 0.9, 36), (L(4), 36), (W(4, "Forbes") - 0.15, 58), (L(5), 58),
                 (W(5, "then"), 82), (E(5) + 0.15, NOW_AGE)])
    add(AgeAxis(X, 0, FIRST_STOCK_AGE, NOW_AGE, [20, 30, 40, 50, 60, 70, 80, 90], rail, L(3) - 0.25,
                sub=lambda a: str(BORN + a)))
    add(Marker(X(11), 0, M11, L(3) - 0.2))
    TX = X(11) + 130                                                            # the cluster's left edge, right of the stem
    add(Tag("MARCH 1942", TX, -M11 + 30, 280, L(3) + 0.05, rot=-0.6, align="left"))
    t11 = W(3, "eleven")
    add(Num(TX, -720, 900, FIRST_STOCK_AGE, t11, dur=0.01, align="left", fmt=lambda v: f"AGE {v:.0f}", spin_from=L(3) - 0.1, hit=0.4))
    add(Txt("FIRST STOCK PURCHASE", TX, -370, 270, W(3, "first") - 0.05, align="left", track=0.06))
    add(Txt("BERKSHIRE HATHAWAY 2018 LETTER", TX, -130, 160, t11 + 0.25, rgb=S.mute, align="left", track=0.06))
    add(Txt("SO WHEN DID HE START?", X(11) + 270, -2700, 300, W(2, "late") - 0.05, align="left", track=0.06, type_on=0.5, t_out=L(4) + 0.1))
    add(Veil(film, -700, TOP - 500, 3620, hook_bot + 160, L(3) + 0.1, t_back, 0.97))            # the hook sinks back into the board

    cam.block(L(2) + 0.1, QX, hook_cy + 150, QW, hook_h, rot=0.3, zoom=z0 * 1.04)
    film.focus_keys[-1] = (L(2) + 0.1, NX - 250, ny + 100, 4300, 0.32)
    cam(W(2, "late") + 0.35, 900, -3300, 0.82, -0.4, radius=3800, strength=0.4)                 # half-way down the string
    cam(L(3) + 0.2, 1250, -1000, 0.97, -0.3, radius=2800, light=(1100, -1000))                  # 3 the first pin
    cam(t11 + 0.4, 1230, -1030, 1.06, 0.1, radius=2600, light=(1100, -900))
    cam(E(3) + 0.2, 1230, -1030, 1.07, 0.2, radius=2600, light=(1100, -900))

    # ============================================================ C  4  along the age line to the second pin: 52
    BAR_Y = 820
    t_time = W(11, "time") - 0.05
    bar = Keys([(L(4) + 0.05, X(11)), (W(4, "Forbes") - 0.1, X52), (t_time, X52), (t_time + 1.0, X96)])
    add(Span(X(11), BAR_Y, bar.at, L(4) + 0.05, X96))
    add(Txt("INVESTING SINCE AGE 11", X(11) + 70, BAR_Y + 330, 240, W(4, "decades") + 0.1, rgb=GREEN, align="left", track=0.06))
    M52 = 2520
    t52 = W(4, "Forbes") - 0.15
    add(Marker(X52, 0, M52, t52))
    FX = X52 + 90
    add(Tag("AGE 52 · 1982", FX, -M52 + 20, 300, t52 + 0.12, rot=-0.5, align="left"))
    t250 = W(4, "two")
    add(Num(FX, -1450, 520, FORBES_1982_WORTH / 1e6, t250, dur=0.01, align="left", fmt=lambda v: f"${v:.0f} MILLION",
            spin_from=t52 + 0.3, hit=0.45))
    add(Txt("THE FIRST FORBES 400 LIST", FX, -1090, 210, t250 + 0.55, rgb=S.mute, align="left", track=0.06))
    SGX = 3215                                                                  # the sign print, left of the stem
    m2 = doc.meta["P02"]; SGW = 1300; SGH = SGW * m2["h"] / m2["w"]
    add(Print("P02", SGX, -2080, SGW, rot=1.4, t_in=W(4, "net") - 0.1))
    sg_bot = -2080 + SGH / 2 + 0.035 * SGH
    add(Tag("CHAIRMAN OF", SGX, sg_bot + 40, 178, W(4, "worth"), rot=1.4))
    add(Tag("BERKSHIRE HATHAWAY", SGX, sg_bot + 40 + 178 * 1.25 + 26, 178, W(4, "worth") + 0.15, rot=1.4))

    cam(L(4) + 0.1, 1300, -1000, 1.02, 0.2, radius=2700, light=(1300, -700))
    cam(W(4, "Forbes") + 0.2, 4470, -1400, 0.8, -0.2, radius=3300, strength=0.42, light=(4500, -1500))    # the travel lands
    cam(t250 + 0.5, 4480, -1420, 0.805, -0.3, radius=3300, strength=0.42, light=(5000, -1500))
    cam(E(4) + 0.15, 4480, -1430, 0.81, -0.3, radius=3300, strength=0.42, light=(5000, -1500))

    # ============================================================ D  5  the curve: flat for decades, then vertical
    ages = [FORBES_1982_AGE + 0.25 * i for i in range(int((NOW_AGE - FORBES_1982_AGE) * 4) + 1)]
    pts = [(X(a), Y(worth(a))) for a in ages]
    t_then = W(5, "then")
    t_top = E(5) + 0.2
    grow = Keys([(L(5) + 0.05, 52), (t_then, 76.5), (t_top, NOW_AGE)])
    add(Curve(pts, lambda t: X(grow.at(t)), L(5) + 0.05, 0))
    add(Txt("SMOOTHED ILLUSTRATION  ·  NOT HIS ACTUAL YEARLY VALUES", X52 + 250, BAR_Y + 330, 170, L(5) + 0.35, rgb=S.mute, align="left",
            track=0.06, max_w=3900))
    cue("riser", t_then - 0.75, 0.4, dur=0.95)

    cam(L(5) + 0.45, 4950, -560, 0.97, 0.2, radius=2600, light=(4900, -200))                 # down to the floor
    cam(W(5, "flat") + 0.2, 5600, -540, 1.0, 0.3, radius=2500, light=(5600, -150))           # gliding with the line
    cam(t_then - 0.05, 6500, -560, 1.0, 0.4, radius=2600, light=(6600, -300))
    cam(t_then + 0.5, 6800, -3300, 0.86, 0.9, radius=3600, strength=0.4, light=(8000, -3300))   # riding it up

    # ============================================================ E  6  the top: $154 billion
    RX = 7600                                                                   # right edge of the type left of the curve
    add(Tag("NOV 2026", RX, Y_TOP - 520, 300, W(6, "November") + 0.15, rot=0.6, align="right"))
    add(Tag("AGE 96", RX - 1310, Y_TOP - 520 - 14, 300, W(6, "age") + 0.02, rot=0.6, align="right"))
    t154 = W(6, "one")
    add(Num(RX, -7080, 1250, NOW_WORTH / 1e9, t154, dur=0.01, align="right", rgb=GOLD, prefix="$", spin_from=L(6) + 0.3, hit=0.5))
    add(Txt("BILLION", RX, -6500, 560, t154 + 0.03, rgb=GOLD, align="right", track=0.05))
    cue("boom", t154, 0.4)
    add(Txt("FORBES REAL-TIME ESTIMATE, NOV 1, 2026", RX, -6180, 205, W(6, "billion") + 0.05, align="right", track=0.06, max_w=2800))
    add(Txt("NET WORTH ESTIMATES MOVE DAILY", RX, -5930, 165, W(6, "billion") + 0.3, rgb=S.mute, align="right", track=0.06))

    view(L(6) + 0.3, 4560, -9950, 0.84, 0.5, light=(6900, -7500), radius=3300, strength=0.42)
    view(W(6, "age") + 0.4, 4640, -9850, 0.86, 0.3, light=(6900, -7500), radius=3200, strength=0.42)
    view(t154 + 0.5, 4690, -9760, 0.88, 0.1, light=(6600, -7100), radius=3000)
    view(E(6) + 0.2, 4700, -9740, 0.89, 0.0, light=(6600, -7100), radius=3000)

    # ============================================================ F  7  the pace
    PX_ = X52 + 150                                                             # left edge of the pace cluster
    t16 = W(7, "sixteen")
    pace = add(Num(PX_, -3150, 760, round(CAGR * 100), t16, dur=0.01, align="left", prefix="≈", suffix="%", spin_from=L(7) + 0.3, hit=0.4))
    pw = pace.width(res)
    add(Txt("A YEAR", PX_ + pw + 150, -3470, 300, W(7, "a year") - 0.05, align="left", track=0.06))
    t44 = W(7, "forty")
    yrs = f"× {YEARS} YEARS"
    yw = kit.text_width(res, yrs, 300, "cond", 0.06)
    add(Txt(yrs, PX_ + pw + 150, -3150, 300, t44 - 0.05, align="left", track=0.06, rgb=GOLD))
    add(PenMark("underline", PX_ + pw + 150 + yw / 2, -3080, yw, 30, t_in=t44 + 0.2, dur=0.35, width=22, seed=4, rgb=GOLD))

    # the pace frame: its top edge falls between the $154 cluster and the +$77 one, the caption band under the Forbes line
    view(L(7) + 0.5, 4040, -5800, 0.9, -0.3, light=(5500, -3300), radius=3000)
    view(t16 + 0.45, 4055, -5785, 0.915, -0.1, light=(5300, -3300), radius=2800)
    view(E(7) + 0.1, 4060, -5780, 0.92, 0.0, light=(5600, -3300), radius=2800)

    # ============================================================ G  8  the doublings climb the curve
    t_dbl = W(8, "doubles") - 0.05
    step = (E(8) - 0.15 - t_dbl) / 8
    dots = []
    for k in range(1, int(DOUBLINGS) + 1):
        a = FORBES_1982_AGE + DOUBLING_TIME * k
        assert abs(worth(a) - FORBES_1982_WORTH * 2 ** k) < 1e3                 # each dot is exactly one doubling
        dots.append(dict(x=X(a), y=Y(worth(a)), t=t_dbl + step * (k - 1), side="up"))
    assert len(dots) == 9
    add(Doublings(dots))
    add(Txt("×2 EVERY ~5 YEARS", PX_, -2760, 330, W(8, "every") - 0.05, rgb=GOLD, align="left", track=0.06, t_out=L(10) - 0.1))

    view(t_dbl - 0.05, 3000, -7000, 0.64, 0.2, light=(5800, -700), radius=4600, strength=0.36)             # pulling back: the floor
    view(E(8) - 0.05, 2450, -8830, 0.488, 0.2, light=(7400, -4300), radius=7400, strength=0.3)             # the whole curve
    view(W(9, "nine") + 0.3, 2470, -8800, 0.495, 0.1, light=(7200, -5200), radius=7000, strength=0.3)

    # ============================================================ H  9  the last doubling: the top half of the chart
    t_last = W(9, "last") - 0.05
    BX = 7860                                                                   # the bracket stands between the type and the curve
    add(Txt(f"{int(DOUBLINGS)}+ DOUBLINGS SINCE {FORBES_1982_YEAR}", RX, -5430, 250, W(9, "nine") - 0.05, align="right", track=0.06))
    add(Bracket(BX, Y_HALF, Y_TOP, X52 + 100, t_last, xr=X96 + 70, dur=0.9, tick=-150))
    add(Txt("HALF WAY UP: $77 BILLION", X52 + 180, Y_HALF - 80, 200, t_last + 0.3, rgb=S.mute, align="left", track=0.06))
    t77 = W(9, "seventy")
    add(Num(RX, -4780, 644, LAST_DOUBLING_GAIN / 1e9, t77, dur=0.01, align="right", rgb=GOLD, fmt=lambda v: f"+${v:.0f} BILLION",
            spin_from=t_last + 0.2, hit=0.5))
    add(Txt("THE FINAL DOUBLING", RX, -4410, 250, t77 + 0.5, align="right", track=0.06))

    # the top half in one frame: first with the pace under it, then closer (the caption band lands on the half-way line)
    view(t_last + 0.6, 4170, -9000, 0.738, -0.2, light=(6800, -5200), radius=3400, strength=0.42)
    view(t77 - 0.3, 4172, -8996, 0.74, -0.3, light=(6700, -5100), radius=3200, strength=0.44)      # hold: the pace still under it
    view(t77 + 0.5, 4200, -9610, 0.8, -0.4, light=(6300, -4850), radius=2100, strength=0.5)
    view(E(9) + 0.15, 4205, -9600, 0.805, -0.4, light=(6300, -4850), radius=2100, strength=0.5)

    # ============================================================ I  10  exceptional: not a forecast
    t_exc = W(10, "exceptional")
    add(PenMark("ellipse", PX_ + pw / 2 - 10, -3430, pw + 190, 930, t_in=t_exc, dur=0.55, width=26, seed=6, rot=-2, rgb=GOLD))
    t_cnt = W(10, "count") - 0.05
    add(Slip(PX_ + 1380, -2835, 2650, 440, W(10, "nobody") - 0.05, rot=-2.5))
    add(Stamp("NOT A FORECAST", PX_ + 1380, -2835, size=275, rot=-2.5, t_in=t_cnt, rgb=RED_STAMP))

    view(L(10) + 0.5, 4060, -5780, 0.92, 0.3, light=(5400, -3250), radius=2100, strength=0.52)
    view(t_cnt + 0.4, 4085, -5775, 0.945, 0.5, light=(5600, -3050), radius=2000, strength=0.52)
    view(E(10) + 0.1, 4090, -5775, 0.95, 0.5, light=(5600, -3050), radius=2000, strength=0.52)

    # ============================================================ J  11-12  the lesson: the whole board
    add(PenMark("ellipse", TX + 1000, -1000, 2750, 1330, t_in=W(11, "start") - 0.05, dur=0.6, width=64, seed=12, rot=-1.5, rgb=GREEN))
    t_dec = W(11, "decades") - 0.05
    add(Txt(f"FROM AGE {FIRST_STOCK_AGE} TO AGE {NOW_AGE}", (X(11) + X96) / 2, BAR_Y + 1080, 680, t_dec, rgb=GREEN, track=0.06))
    cue("impact", t_dec, 0.35)
    e = end_card(film, doc, "NOT HIS RETURNS. HIS TIME.", (-200, TOP, RIGHT, BOT), t_move=L(12), t_in=L(12) - 0.2,
                 sub="PAST RETURNS DON'T PREDICT FUTURE RETURNS  ·  NOT INVESTMENT ADVICE", keys=False, frac=0.05, margin=0.92)
    (ex, ey), ez = e.cam, e.zoom
    t_wide = t_time + 0.45
    film.cam(t_wide, ex + 60, ey + 650, ez * 1.1, 0.3); film.focus(t_wide, 6000, -300, 9500, 0.22)
    film.cam(W(11, "start") + 0.5, ex + 40, ey + 450, ez * 1.07, 0.1); film.focus(W(11, "start") + 0.5, 1200, -900, 6500, 0.3)
    film.cam(t_dec + 0.5, ex + 20, ey + 150, ez * 1.03, 0.0); film.focus(t_dec + 0.5, 4250, 600, 9500, 0.22)
    film.cam(L(12) + 0.3, ex, ey, ez, 0.0); film.focus(L(12) + 0.4, NX - 500, ny - 300, 8500, 0.25)     # the light goes back to the 99%+
    film.cam(dur, ex, ey, ez * 0.975, 0.0); film.focus(dur, NX - 500, ny - 300, 8500, 0.25)
    return film
