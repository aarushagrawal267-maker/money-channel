"""L018_airlines: items this film adds to the kit (films/_kit/kit.py is not edited by film stages).

    SeatMap   a cabin seen from above: seats light up as passengers board, some can be 'lost' later
    Rule      a straight (optionally dashed) line that draws on: ceilings, brackets, axes
    Arrow     a straight arrow that draws on (for sums and 'this leads to that' inside a station)

All in world px, all with t_in / t_out and bounds(). Colours default to the current kit look (kit.use_look).
Later stages: add new reusable items HERE (with a line in this docstring), not in a chapter module.
"""
import math

import numpy as np
import skia
from engine import Item, clamp, ease_out_back, ease_out_cubic, paint, ramp

import kit


class SeatMap(Item):
    """A single-aisle cabin from above, nose to the right: `rows` x 6 seats (3 + aisle + 3).

    SeatMap(x, y, rows=30, filled=151, t_in=.., t_fill=.., fill_dur=2.4, lost=((row, k), ...), t_lost=..)
    (x, y) = centre of the seat block. At t_in the fuselage and the empty seat outlines appear; from t_fill
    `filled` seats light up front to back over fill_dur (which seats stay empty is fixed by `seed`); at
    t_lost the seats in `lost` (row 0 = front, k = 0..5 top to bottom) go dark with a red outline.
    seat_xy(row, k) -> world centre of a seat;  .w, .h = size of the seat block;  lost_box() -> (cx, cy, w, h)."""
    z = 20

    def __init__(self, x, y, rows=30, filled=151, t_in=0.0, t_fill=None, fill_dur=2.4, lost=(), t_lost=None, seed=4,
                 seat=66, pitch=90, row_pitch=88, aisle=110, nose=420, tail=480, t_out=None, on_rgb=None, sfx=True, **style):
        super().__init__(t_in, t_out, None, sfx)
        self.st = kit._style(style)
        self.x, self.y, self.rows, self.seat, self.pitch, self.row_pitch, self.aisle = x, y, rows, seat, pitch, row_pitch, aisle
        self.nose, self.tail = nose, tail
        self.t_fill = t_in + 0.4 if t_fill is None else t_fill
        self.fill_dur, self.t_lost = fill_dur, t_lost
        self.on_rgb = on_rgb if on_rgb is not None else self.st.ink
        self.w = (rows - 1) * pitch + seat
        self.h = 5 * row_pitch + aisle + seat
        self.lost = [tuple(s) for s in lost]
        n = rows * 6
        rng = np.random.default_rng(seed)
        order = [i for i in rng.permutation(n) if (i // 6, i % 6) not in self.lost]
        self.empty = set(int(i) for i in order[: n - filled])           # seats nobody sits in
        assert n - len(self.empty) == filled

    def seat_xy(self, row, k):
        x = self.x + self.w / 2 - self.seat / 2 - row * self.pitch       # row 0 at the nose (right)
        y = self.y - self.h / 2 + self.seat / 2 + k * self.row_pitch + (self.aisle if k >= 3 else 0)
        return x, y

    def lost_box(self):
        pts = [self.seat_xy(r, k) for r, k in self.lost]
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        return ((min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2, max(xs) - min(xs) + self.seat, max(ys) - min(ys) + self.seat)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w / 2 - 300 - self.tail, self.y - self.h / 2 - 300, self.x + self.w / 2 + 300 + self.nose, self.y + self.h / 2 + 300)

    def cues(self):
        out = [("ticks", self.t_fill, 0.4, {})]
        if self.t_lost is not None and self.lost:
            out.append(("snip", self.t_lost, 0.6, {}))
        return out

    def _hull(self):
        """Fuselage outline: a tube round the seats, a rounded nose on the right, a tapering tail on the left."""
        L, R = self.x - self.w / 2 - 170, self.x + self.w / 2 + 150
        T, B = self.y - self.h / 2 - 90, self.y + self.h / 2 + 90
        m = (T + B) / 2
        p = skia.Path()
        p.moveTo(L, T); p.lineTo(R, T)
        n, tl = self.nose, self.tail
        p.cubicTo(R + n * 0.55, T, R + n, m - 110, R + n, m)             # nose
        p.cubicTo(R + n, m + 110, R + n * 0.55, B, R, B)
        p.lineTo(L, B)
        p.cubicTo(L - tl * 0.45, B, L - tl * 0.9, m + 140, L - tl, m + 55)   # tail cone
        p.lineTo(L - tl, m - 55)
        p.cubicTo(L - tl * 0.9, m - 140, L - tl * 0.45, T, L, T)
        p.close()
        return p

    def draw(self, c, res, t):
        a = ramp(t, self.t_in, 0.35) * self.fade(t)
        if a <= 0:
            return
        st = self.st
        hull = self._hull()
        c.drawPath(hull, paint(st.panel, 0.92 * a))
        c.drawPath(hull, paint(st.rail, a, stroke=10))
        s = self.seat
        n_rows = self.rows
        for r in range(n_rows):
            for k in range(6):
                i = r * 6 + k
                x, y = self.seat_xy(r, k)
                rect = skia.Rect.MakeXYWH(x - s / 2, y - s / 2, s, s)
                c.drawRoundRect(rect, 12, 12, paint(st.rail, 0.9 * a, stroke=5))
                if i in self.empty:
                    continue
                t_on = self.t_fill + self.fill_dur * (r + 0.12 * k) / n_rows
                u = ramp(t, t_on, 0.22)
                if u <= 0:
                    continue
                gone = (r, k) in self.lost and self.t_lost is not None
                off = ramp(t, self.t_lost, 0.3) if gone else 0.0
                k_pop = 0.7 + 0.3 * ease_out_back(u)
                rr = skia.Rect.MakeXYWH(x - s / 2 * k_pop, y - s / 2 * k_pop, s * k_pop, s * k_pop)
                if off < 1:
                    c.drawRoundRect(rr, 14, 14, paint(self.on_rgb, a * u * (1 - off)))
                if off > 0:
                    c.drawRoundRect(rect, 14, 14, paint((0, 0, 0), 0.55 * a * off))
                    c.drawRoundRect(rect.makeOutset(5, 5), 16, 16, paint(st.bad, a * off, stroke=11))


class Rule(Item):
    """A straight line that draws on from a to b. dash=(on, off) makes it dashed.
    Rule((x0, y0), (x1, y1), t_in, dur=0.5, width=12, rgb=None, dash=None)"""
    z = 60

    def __init__(self, a, b, t_in, dur=0.5, width=12, rgb=None, dash=None, t_out=None, z=None, sfx=False, **style):
        super().__init__(t_in, t_out, z, sfx)
        self.st = kit._style(style)
        self.a, self.b, self.dur, self.wd, self.dash = a, b, dur, width, dash
        self.rgb = rgb if rgb is not None else self.st.ink

    def bounds(self, res):
        (x0, y0), (x1, y1) = self.a, self.b
        return skia.Rect.MakeLTRB(min(x0, x1) - 200, min(y0, y1) - 200, max(x0, x1) + 200, max(y0, y1) + 200)

    def cues(self):
        return [("pencil", self.t_in, 0.35, {})] if self.sfx else []

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        (x0, y0), (x1, y1) = self.a, self.b
        p = paint(self.rgb, a, stroke=self.wd)
        p.setStrokeCap(skia.Paint.kRound_Cap)
        if self.dash:
            p.setPathEffect(skia.DashPathEffect.Make(list(self.dash), 0))
        c.drawLine(x0, y0, x0 + (x1 - x0) * u, y0 + (y1 - y0) * u, p)


class Arrow(Rule):
    """A Rule with an arrowhead at b.  Arrow((x0, y0), (x1, y1), t_in, dur=0.5, width=14, head=70)"""

    def __init__(self, a, b, t_in, dur=0.5, width=14, head=70, **k):
        super().__init__(a, b, t_in, dur, width, **k)
        self.head = head

    def draw(self, c, res, t):
        super().draw(c, res, t)
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t)
        if u <= 0.05 or a <= 0:
            return
        (x0, y0), (x1, y1) = self.a, self.b
        ex, ey = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
        th = math.atan2(y1 - y0, x1 - x0); h = self.head * clamp(u * 3)
        p = skia.Path()
        p.moveTo(ex + math.cos(th) * h * 0.5, ey + math.sin(th) * h * 0.5)
        p.lineTo(ex + math.cos(th + 2.5) * h, ey + math.sin(th + 2.5) * h)
        p.lineTo(ex + math.cos(th - 2.5) * h, ey + math.sin(th - 2.5) * h)
        p.close()
        c.drawPath(p, paint(self.rgb, a))
