"""L018_airlines: items this film adds to the kit (films/_kit/kit.py is not edited by film stages).

    SeatMap   a cabin seen from above: seats light up as passengers board, some can be 'lost' later
    Rule      a straight (optionally dashed) line that draws on: ceilings, brackets, axes
    Arrow     a straight arrow that draws on (for sums and 'this leads to that' inside a station)
    Block     a plain rectangle that grows on from one side (a bar); dash=(on, off) = a dashed 'ghost' outline
    StackBar  one horizontal bar built from segments that grow on in turn, each with a short label (years)
    Panel     a rounded card in the look's panel colour (pops in); put Txt / Coins / Block on top of it
    Units     a row of unit pictograms (suitcases, coins, blocks), one per unit of value, the last cut to its fraction
    Balance   a two-pan balance: a labelled weight drops on each pan in turn and the beam tips, then settles
    CentGrid  one dollar as a grid of 100 coins, filled group by group (a share of a whole, counted)
    Slip      a paper index card (pin, paper texture, dark type) with a title and lines that appear on their cues
    Sketch    a line drawing that draws itself stroke by stroke; flyer() = an early biplane seen from the front,
              spiral() = a falling corkscrew
    Ticket    a boarding pass (notched card with a stub and a bar code); its own text lines appear on their cues
    PieCoin   one big coin that can lose a wedge (the cut part stays as a dashed ghost): a value that shrinks
    PayCard   a drawn payment card (chip, number dots, contactless arcs); generic, no brand
    Trail     a thick line through a list of points with rounded corners that draws on (closed=True: a loop)
    Ping      a ring that opens from a point and fades (n rings): "this one", seen from far away

All in world px, all with t_in / t_out and bounds(). Colours default to the current kit look (kit.use_look).
Later stages: add new reusable items HERE (with a line in this docstring), not in a chapter module.
"""
import math

import numpy as np
import skia
from engine import (INK, Item, clamp, draw_pin, draw_text, drop_anim, ease_in_out, ease_out_back, ease_out_cubic, paint, paper_fill,
                    partial_path, ramp, text_width)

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


class Block(Item):
    """A plain rectangle that grows on from one side: a bar on one honest scale, an underline, an area.
    Block(x0, y0, x1, y1, t_in, dur=0.6, rgb=None, grow="right" | "left" | "up" | "down", radius=18, glow=True)
    dash=(on, off): only a dashed outline that fades in (a 'ghost': the part that is missing); width = its stroke."""
    z = 20

    def __init__(self, x0, y0, x1, y1, t_in, dur=0.6, rgb=None, grow="right", radius=18, glow=True, dash=None, width=12,
                 alpha=1.0, t_out=None, z=None, sfx=False, **style):
        super().__init__(t_in, t_out, z, sfx)
        self.st = kit._style(style)
        self.r = (min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1))
        self.dur, self.grow, self.radius, self.glow, self.dash, self.wd, self.alpha = dur, grow, radius, glow, dash, width, alpha
        self.rgb = rgb if rgb is not None else self.st.ink

    def bounds(self, res):
        l, t, r, b = self.r
        return skia.Rect.MakeLTRB(l - 250, t - 250, r + 250, b + 250)

    def cues(self):
        return [("pop", self.t_in, 0.5, {})] if self.sfx else []

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t) * self.alpha
        if u <= 0 or a <= 0:
            return
        l, tp, r, b = self.r
        if self.dash:
            p = paint(self.rgb, a * u, stroke=self.wd)
            p.setPathEffect(skia.DashPathEffect.Make(list(self.dash), 0))
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(l, tp, r, b), self.radius, self.radius), p)
            return
        if self.grow == "right":
            rect = skia.Rect.MakeLTRB(l, tp, l + (r - l) * u, b)
        elif self.grow == "left":
            rect = skia.Rect.MakeLTRB(r - (r - l) * u, tp, r, b)
        elif self.grow == "down":
            rect = skia.Rect.MakeLTRB(l, tp, r, tp + (b - tp) * u)
        else:
            rect = skia.Rect.MakeLTRB(l, b - (b - tp) * u, r, b)
        if self.glow:
            kit._glow_rect(c, rect, self.rgb, a, self.st)
        rad = min(self.radius, rect.width() / 2, rect.height() / 2)
        c.drawRRect(skia.RRect.MakeRectXY(rect, rad, rad), paint(self.rgb, a))


class StackBar(Item):
    """One horizontal bar built from segments that grow on one after another, left to right, on one scale.
    StackBar(x0, y, h, scale, segs, t_in, rgb=None, label_size=100, gap=10)
    (x0, y) = left end and centre line; scale = world px per unit of value.
    segs = [dict(value=137.7, t=.., label="2020", dur=0.4, rgb=.., where="in" | "below" | "after"), ...]
    The label sits inside its segment when it fits (dark or light ink by contrast), else below it; "after" writes it
    to the right of the segment (a sliver at the bar's end).  seg_x(i) -> (left, right);  .end_x = right end."""
    z = 20

    def __init__(self, x0, y, h, scale, segs, t_in=0.0, rgb=None, label_size=100, gap=10, t_out=None, sfx=True, **style):
        super().__init__(t_in, t_out, None, sfx)
        self.st = kit._style(style)
        self.x0, self.y, self.h, self.scale, self.segs, self.ls, self.gap = x0, y, h, scale, [dict(s) for s in segs], label_size, gap
        self.rgb = rgb if rgb is not None else self.st.accent
        x = x0
        self.xs = []
        for s in self.segs:
            w = abs(s["value"]) * scale
            self.xs.append((x, x + w)); x += w
        self.end_x = x

    def seg_x(self, i):
        return self.xs[i]

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 250, self.y - self.h / 2 - 250, self.end_x + self.ls * 6, self.y + self.h / 2 + self.ls * 2 + 250)

    def cues(self):
        return [("pop", s["t"], 0.45, {}) for s in self.segs]

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0 or t < self.t_in:
            return
        st = self.st
        for i, s in enumerate(self.segs):
            u = ease_out_cubic(ramp(t, s["t"], s.get("dur", 0.4)))
            if u <= 0:
                continue
            l, r = self.xs[i]
            rgb = s.get("rgb", self.rgb)
            g = self.gap if i < len(self.segs) - 1 else 0
            full = max(6.0, r - l - g)
            rect = skia.Rect.MakeXYWH(l, self.y - self.h / 2, full * u, self.h)
            kit._glow_rect(c, rect, rgb, a, st, 30, 50)
            rad = min(16, rect.width() / 2)
            c.drawRRect(skia.RRect.MakeRectXY(rect, rad, rad), paint(rgb, a))
            lab = s.get("label")
            if not lab:
                continue
            la = a * ramp(t, s["t"] + 0.1, 0.25)
            tw = kit.text_width(res, lab, self.ls, "cond", 0.05)
            where = s.get("where") or ("in" if tw + 50 <= full else "below")
            by = self.y + self.ls * 0.36
            if where == "in":
                ink = kit.NAVY if kit.lum(rgb) > 140 else (250, 248, 244)
                kit.draw_text(c, res, lab, (l + l + full) / 2, by, self.ls, "cond", ink, la, 0.05, "center")
            elif where == "after":
                kit.put(c, res, lab, l + full + 30, by, self.ls, rgb, la, "cond", 0.05, "left", None, st.shadow)
            else:
                kit.put(c, res, lab, (l + l + full) / 2, self.y + self.h / 2 + self.ls * 1.15, self.ls, rgb, la, "cond", 0.05, "center",
                        None, st.shadow)


class Panel(Item):
    """A rounded card in the look's panel colour with a coloured frame; pops in. Content (Txt, Coins, Block ...)
    is added on top of it as separate items.  Panel(x, y, w, h, t_in, rgb=None, dash=None, fill=True, stroke=14)
    (x, y) = centre. rgb = frame colour (default: the look's rail). dash=(on, off) + fill=False = a dashed outline."""
    z = 12

    def __init__(self, x, y, w, h, t_in, rgb=None, dash=None, fill=True, stroke=14, radius=48, t_out=None, z=None, sfx=True, **style):
        super().__init__(t_in, t_out, z, sfx)
        self.st = kit._style(style)
        self.x, self.y, self.w, self.h, self.dash, self.fill, self.stroke, self.radius = x, y, w, h, dash, fill, stroke, radius
        self.rgb = rgb if rgb is not None else self.st.rail

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w / 2 - 300, self.y - self.h / 2 - 300, self.x + self.w / 2 + 300, self.y + self.h / 2 + 300)

    def cues(self):
        return [("pop", self.t_in, 0.6, {})]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.2)
        if a <= 0:
            return
        s = 0.93 + 0.07 * ease_out_back(ramp(t, self.t_in, 0.4), 1.2)
        rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, self.w, self.h), self.radius, self.radius)
        c.save(); c.translate(self.x, self.y); c.scale(s, s)
        if self.fill:
            c.save(); c.translate(0, 26); c.drawRRect(rr, paint((0, 0, 0), 0.3 * a, blur=40)); c.restore()
            c.drawRRect(rr, paint(self.st.panel, 0.94 * a))
        sp = paint(self.rgb, a, stroke=self.stroke)
        if self.dash:
            sp.setPathEffect(skia.DashPathEffect.Make(list(self.dash), 0))
        c.drawRRect(rr, sp)
        c.restore()


class Units(Item):
    """A row of unit pictograms on one honest scale: `value` units, the last one cut to its fraction (7.4 = seven
    suitcases and 40 % of an eighth, whose outline stays as a ghost). They pop in one after another.
    Units(x0, y, value, t_in, s=240, gap=34, step=0.09, rgb=None, glyph="bag" | "coin" | "block")
    x0 = left edge, y = centre line, s = size of one unit.  tile_x(i) = centre of unit i;  .end_x = right edge of
    the last (cut) unit;  .right = right edge of the last unit's full outline."""
    z = 20

    def __init__(self, x0, y, value, t_in, s=240, gap=34, step=0.09, rgb=None, glyph="bag", ink=None, t_out=None, sfx=True, **style):
        super().__init__(t_in, t_out, None, sfx)
        self.st = kit._style(style)
        self.x0, self.y, self.value, self.s, self.gap, self.step, self.glyph = x0, y, value, s, gap, step, glyph
        self.rgb = rgb if rgb is not None else self.st.accent
        self.ink = ink if ink is not None else kit.NAVY
        self.n = int(math.ceil(value - 1e-9))
        self.end_x = x0 + (self.n - 1) * (s + gap) + s * (value - (self.n - 1))
        self.right = x0 + self.n * (s + gap) - gap

    def tile_x(self, i):
        return self.x0 + i * (self.s + self.gap) + self.s / 2

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 250, self.y - self.s - 200, self.right + 250, self.y + self.s + 200)

    def cues(self):
        return [("shimmer", self.t_in, 0.4, {})]

    def _shape(self, c, res, rgb, a, outline=False):
        s = self.s
        if self.glyph == "bag":
            body = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-0.40 * s, -0.25 * s, 0.40 * s, 0.42 * s), 0.09 * s, 0.09 * s)
            hp = skia.Path()
            hp.moveTo(-0.15 * s, -0.25 * s); hp.lineTo(-0.15 * s, -0.43 * s); hp.lineTo(0.15 * s, -0.43 * s); hp.lineTo(0.15 * s, -0.25 * s)
            if outline:
                c.drawRRect(body, paint(rgb, a, stroke=0.03 * s)); c.drawPath(hp, paint(rgb, a, stroke=0.03 * s))
                return
            c.drawPath(hp, paint(rgb, a, stroke=0.07 * s))
            c.drawRRect(body, paint(rgb, a))
            for sx in (-0.17, 0.17):
                c.drawLine(sx * s, -0.25 * s, sx * s, 0.42 * s, paint(self.ink, 0.5 * a, stroke=0.045 * s))
            for sx in (-0.24, 0.24):
                c.drawCircle(sx * s, 0.455 * s, 0.05 * s, paint(rgb, a))
        elif self.glyph == "coin":
            if outline:
                c.drawCircle(0, 0, 0.44 * s, paint(rgb, a, stroke=0.03 * s))
                return
            c.drawCircle(0, 0, 0.44 * s, paint(rgb, a))
            c.drawCircle(0, 0, 0.35 * s, paint(kit.shade_of(rgb, 0.62), 0.55 * a, stroke=0.03 * s))
            draw_text(c, res, "$", 0, 0.22 * s, 0.62 * s, "cond", self.ink, a, 0.0, "center")
        else:
            rr = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-0.45 * s, -0.45 * s, 0.45 * s, 0.45 * s), 0.1 * s, 0.1 * s)
            c.drawRRect(rr, paint(rgb, a, stroke=0.03 * s) if outline else paint(rgb, a))

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        s = self.s
        for i in range(self.n):
            u = ramp(t, self.t_in + i * self.step, 0.22)
            if u <= 0:
                continue
            frac = min(1.0, self.value - i)
            k = 0.7 + 0.3 * ease_out_back(u)
            c.save(); c.translate(self.tile_x(i), self.y); c.scale(k, k)
            if frac < 1:
                self._shape(c, res, self.st.mute, 0.8 * a * u, outline=True)
                c.clipRect(skia.Rect.MakeLTRB(-s / 2, -s, -s / 2 + s * frac, s))
            self._shape(c, res, self.rgb, a * u)
            c.restore()


def _spring(u, k=3.4, w=7.5):
    """0 -> 1 with a damped swing (a balance beam settling)."""
    return 0.0 if u <= 0 else 1 - math.exp(-k * u) * math.cos(w * u)


class Balance(Item):
    """A two-pan balance. The empty scale stands level from t_in; a labelled weight drops onto each pan on its cue
    and the beam swings (damped) to the tilt given for that moment.
    Balance(x, y, t_in, left=dict(text="$165B", label="FEES", t=.., t_num=.., rgb=..), right=dict(...),
            tilts=(deg after the first weight, deg after the second), half=1080, drop=620)
    (x, y) = the pivot. Positive tilt = the LEFT pan goes down. The weight shows its text with "?" for digits
    until t_num (the moment the narrator says the figure). The weights are drawn the same size: the TILT, not the
    box, carries the comparison, so keep the final tilt small when the two values are close."""
    z = 20

    def __init__(self, x, y, t_in, left, right, tilts=(10.0, 2.0), half=1080, drop=620, pan_w=880, box=(720, 400), text_size=290,
                 label_size=130, t_out=None, sfx=True, **style):
        super().__init__(t_in, t_out, None, sfx)
        self.st = kit._style(style)
        self.x, self.y, self.half, self.drop, self.pan_w, self.box, self.ts, self.ls = x, y, half, drop, pan_w, box, text_size, label_size
        self.sides = (dict(left), dict(right))
        self.tilts = tilts
        self.order = sorted((0, 1), key=lambda i: self.sides[i]["t"])
        self.base_y = y + drop + 420

    def bounds(self, res):
        r = self.half + self.pan_w / 2 + 300
        return skia.Rect.MakeLTRB(self.x - r, self.y - 700, self.x + r, self.base_y + 300)

    def cues(self):
        return [("slide", self.t_in, 0.3, {})] + [("impact", s["t"] + 0.22, 0.3, {}) for s in self.sides]

    def tilt(self, t):
        a1, a2 = self.tilts
        first, second = (self.sides[i] for i in self.order)
        sgn = 1.0 if self.order[0] == 0 else -1.0
        return sgn * a1 * _spring(t - first["t"] - 0.22) + (a2 - sgn * a1) * _spring(t - second["t"] - 0.22)

    def pan_xy(self, i, t):
        """World point of the middle of pan i's plate (0 = left, 1 = right) at time t."""
        th = math.radians(self.tilt(t)); sgn = -1 if i == 0 else 1
        ex, ey = self.x + sgn * self.half * math.cos(th), self.y - sgn * self.half * math.sin(th)
        return ex, ey + self.drop

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        st = self.st
        th = math.radians(self.tilt(t))
        rail = paint(st.mute, a, stroke=30); rail.setStrokeCap(skia.Paint.kRound_Cap)
        thin = paint(st.mute, 0.9 * a, stroke=10)
        c.drawLine(self.x, self.y, self.x, self.base_y, rail)                              # post
        c.drawLine(self.x - 400, self.base_y, self.x + 400, self.base_y, rail)             # foot
        ends = []
        for sgn in (-1, 1):
            ends.append((self.x + sgn * self.half * math.cos(th), self.y - sgn * self.half * math.sin(th)))
        beam = paint(st.ink, a, stroke=34); beam.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawLine(*ends[0], *ends[1], beam)
        c.drawCircle(self.x, self.y, 58, paint(st.accent, a)); c.drawCircle(self.x, self.y, 22, paint(kit.NAVY, a))
        bw, bh = self.box
        for i, (ex, ey) in enumerate(ends):
            s = self.sides[i]
            py = ey + self.drop
            c.drawLine(ex, ey, ex - self.pan_w / 2, py, thin); c.drawLine(ex, ey, ex + self.pan_w / 2, py, thin)
            plate = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(ex - self.pan_w / 2 - 30, py, ex + self.pan_w / 2 + 30, py + 34), 17, 17)
            c.drawRRect(plate, paint(st.ink, a))
            c.drawCircle(ex, ey, 26, paint(st.ink, a))
            u = ramp(t, s["t"], 0.24)
            if u > 0:
                fall = (1 - u * u) * 420                                                    # the weight drops onto the plate
                rgb = s.get("rgb", st.accent)
                rect = skia.Rect.MakeLTRB(ex - bw / 2, py - bh - fall, ex + bw / 2, py - fall)
                kit._glow_rect(c, rect, rgb, a * u, st)
                c.drawRRect(skia.RRect.MakeRectXY(rect, 40, 40), paint(rgb, a * min(1.0, u * 2)))
                txt = s["text"]
                if t < s.get("t_num", s["t"]):
                    txt = "".join("?" if ch.isdigit() else ch for ch in txt)
                ink = kit.NAVY if kit.lum(rgb) > 140 else (250, 248, 244)
                size = min(self.ts, kit.fit(res, s["text"], bw - 110, "cond", 0.03))
                pop = 1 + 0.12 * (1 - ease_out_cubic(ramp(t, s.get("t_num", s["t"]), 0.4))) if t >= s.get("t_num", s["t"]) else 1.0
                cy = py - fall - bh / 2
                c.save(); c.translate(ex, cy); c.scale(pop, pop)
                draw_text(c, res, txt, 0, size * 0.36, size, "cond", ink, a * u, 0.03, "center")
                c.restore()
            la = a * ramp(t, s.get("t_label", s["t"]), 0.25)
            if s.get("label") and la > 0:
                kit.put(c, res, s["label"], ex, py + 34 + self.ls * 1.25, self.ls, s.get("label_rgb", st.ink), la, "cond", 0.05, "center",
                        None, st.shadow, max_w=self.half * 1.25)


class CentGrid(Item):
    """One dollar as a grid of coins (cols x rows = 100 cents), filled group by group, column by column from the
    left: a share of a whole that can be counted.
    CentGrid(x, y, parts, t_in, cols=25, rows=4, pitch=136, r=56)
    parts = [dict(n=72, rgb=.., t=.., dur=0.7), ...] in filling order; the n must add up to cols * rows.
    (x, y) = centre. Empty outlines appear at t_in.  span(i) = (left, right) world x of group i;  .w, .h = size."""
    z = 20

    def __init__(self, x, y, parts, t_in, cols=25, rows=4, pitch=136, r=56, t_out=None, sfx=True, **style):
        super().__init__(t_in, t_out, None, sfx)
        self.st = kit._style(style)
        self.x, self.y, self.parts, self.cols, self.rows, self.pitch, self.r = x, y, [dict(p) for p in parts], cols, rows, pitch, r
        assert sum(p["n"] for p in self.parts) == cols * rows, "the groups must add up to the whole grid"
        self.w, self.h = (cols - 1) * pitch + 2 * r, (rows - 1) * pitch + 2 * r
        self.own, self.first = [], []
        for i, p in enumerate(self.parts):
            self.first.append(len(self.own)); self.own += [i] * p["n"]

    def xy(self, k):
        col, row = divmod(k, self.rows)
        return self.x - (self.cols - 1) / 2 * self.pitch + col * self.pitch, self.y - (self.rows - 1) / 2 * self.pitch + row * self.pitch

    def span(self, i):
        ks = [k for k, o in enumerate(self.own) if o == i]
        return self.xy(ks[0])[0] - self.r, self.xy(ks[-1])[0] + self.r

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w / 2 - 250, self.y - self.h / 2 - 250, self.x + self.w / 2 + 250, self.y + self.h / 2 + 250)

    def cues(self):
        return [("shimmer", p["t"], 0.4, {}) for p in self.parts]

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0 or t < self.t_in:
            return
        st = self.st
        for k, i in enumerate(self.own):
            x, y = self.xy(k)
            oa = a * ramp(t, self.t_in + 0.004 * k, 0.25)
            p = self.parts[i]
            u = ramp(t, p["t"] + p.get("dur", 0.7) * (k - self.first[i]) / max(1, p["n"]), 0.2)
            if u < 1 and oa > 0:
                c.drawCircle(x, y, self.r - 4, paint(st.mute, 0.5 * oa, stroke=8))
            if u > 0:
                r = self.r * (0.6 + 0.4 * ease_out_back(u))
                c.drawCircle(x, y, r, paint(p["rgb"], a * min(1.0, u * 1.5)))
                c.drawCircle(x, y, r * 0.72, paint(kit.shade_of(p["rgb"], 0.6), 0.5 * a * u, stroke=r * 0.09))


class Slip(Item):
    """A paper index card pinned to the board (paper texture, a pin, dark type): for dated notes in a documentary
    beat. It drops on like a print; the title and each line appear on their own cues, inside the card's rotation.
    Slip(x, y, w, h, t_in, title="1989", title_size=190, lines=[("BERKSHIRE BUYS", t), ("US AIR PREFERRED", t, rgb)],
         line_size=100, rot=0.0, bar=None)
    (x, y) = centre. bar = colour of a strip along the top edge (None = no strip). Lines shrink to the card."""
    z = 12

    def __init__(self, x, y, w, h, t_in, title="", title_size=190, lines=(), line_size=100, rot=0.0, bar=None, t_title=None,
                 pin=True, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.rot = x, y, w, h, rot
        self.title, self.ts, self.lines, self.ls, self.bar, self.pin = title, title_size, list(lines), line_size, bar, pin
        self.t_title = t_in + 0.1 if t_title is None else t_title

    def bounds(self, res):
        r = max(self.w, self.h) * 0.8 + 300
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def cues(self):
        return [("pop", self.t_in, 0.7, {})]

    def draw(self, c, res, t):
        s, a, lift = drop_anim(t, self.t_in)
        a *= self.fade(t)
        if a <= 0:
            return
        W, H = self.w, self.h
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot + 3 * lift); c.scale(s, s)
        off = 16 + 60 * lift
        c.drawRect(skia.Rect.MakeXYWH(-W / 2 + off * 0.4, -H / 2 + off, W, H), paint((0, 0, 0), 0.55 * a, blur=20 + 46 * lift))
        paper_fill(c, res, skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), a, 1.0)
        if self.bar is not None:
            c.drawRect(skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H * 0.07), paint(self.bar, a))
        pad = W * 0.085
        y = -H / 2 + H * 0.16 + self.ts * 0.8
        ta = a * ramp(t, self.t_title, 0.2)
        if self.title and ta > 0:
            size = min(self.ts, kit.fit(res, self.title, W - 2 * pad, "cond", 0.03))
            draw_text(c, res, self.title, -W / 2 + pad, y, size, "cond", INK, ta, 0.03, "left")
        c.drawLine(-W / 2 + pad, y + self.ls * 0.5, W / 2 - pad, y + self.ls * 0.5, paint((150, 140, 124), 0.7 * a, stroke=6))
        y += self.ls * 0.5
        for ln in self.lines:
            txt, lt = ln[0], ln[1]
            rgb = ln[2] if len(ln) > 2 else INK
            y += self.ls * 1.38
            la = a * ramp(t, lt, 0.22)
            if la > 0:
                size = min(self.ls, kit.fit(res, txt, W - 2 * pad, "cond", 0.04))
                draw_text(c, res, txt, -W / 2 + pad, y, size, "cond", rgb, la, 0.04, "left")
        if self.pin:
            draw_pin(c, 0, -H / 2 + H * 0.035, r=max(24, 0.03 * W), a=a)
        c.restore()


class Sketch(Item):
    """A line drawing that draws itself, stroke after stroke, like chalk on the board.
    Sketch(strokes, t_in, dur=1.4, width=10, rgb=None)
    strokes = [(points, width_factor), ...] in world px, each `points` a polyline [(x, y), ...]; they are drawn in
    order and share `dur` by length. flyer(...) and spiral(...) below make stroke lists."""
    z = 30

    def __init__(self, strokes, t_in, dur=1.4, width=10, rgb=None, alpha=1.0, t_out=None, z=None, sfx=True, **style):
        super().__init__(t_in, t_out, z, sfx)
        self.st = kit._style(style)
        self.strokes, self.dur, self.wd, self.alpha = [(list(p), k) for p, k in strokes], dur, width, alpha
        self.rgb = rgb if rgb is not None else self.st.ink
        self.lens = [sum(math.dist(p[j], p[j + 1]) for j in range(len(p) - 1)) for p, _ in self.strokes]
        self.total = max(1.0, sum(self.lens))
        xs = [q[0] for p, _ in self.strokes for q in p]; ys = [q[1] for p, _ in self.strokes for q in p]
        self.box = skia.Rect.MakeLTRB(min(xs) - 250, min(ys) - 250, max(xs) + 250, max(ys) + 250)

    def bounds(self, res):
        return self.box

    def cues(self):
        return [("pencil", self.t_in, 0.5, {"dur": round(max(0.3, self.dur), 2)})]

    def draw(self, c, res, t):
        a = self.fade(t) * self.alpha
        done = ease_in_out(ramp(t, self.t_in, self.dur)) * self.total
        if a <= 0 or done <= 0:
            return
        acc = 0.0
        for (pts, k), ln in zip(self.strokes, self.lens):
            left = done - acc
            acc += ln
            if left <= 0:
                break
            path = skia.Path(); path.moveTo(*pts[0])
            for j in range(len(pts) - 1):
                d = math.dist(pts[j], pts[j + 1])
                if left >= d:
                    path.lineTo(*pts[j + 1]); left -= d
                else:
                    f = left / max(d, 1e-6)
                    path.lineTo(pts[j][0] + (pts[j + 1][0] - pts[j][0]) * f, pts[j][1] + (pts[j + 1][1] - pts[j][1]) * f); left = 0
                    break
            pp = paint(self.rgb, a, stroke=self.wd * k)
            pp.setStrokeCap(skia.Paint.kRound_Cap); pp.setStrokeJoin(skia.Paint.kRound_Join)
            c.drawPath(path, pp)


def flyer(x, y, w):
    """Strokes for Sketch: an early biplane (two wings, struts, bracing wires, twin propellers, skids) seen from the
    front, w wide, centred on (x, y). A schematic drawing, not a plan of any real aircraft."""
    h = 0.17 * w
    top, bot = y - h / 2, y + h / 2
    out = []
    for yy, k in ((top, 1.5), (bot, 1.5)):
        out.append(([(x - w / 2, yy + 0.022 * w), (x - w * 0.3, yy), (x + w * 0.3, yy), (x + w / 2, yy + 0.022 * w)], k))
    cols = [-0.44, -0.33, -0.22, -0.11, 0.11, 0.22, 0.33, 0.44]
    for f in cols:
        out.append(([(x + f * w, top + (0.012 * w if abs(f) > 0.4 else 0)), (x + f * w, bot + (0.012 * w if abs(f) > 0.4 else 0))], 1.0))
    for f0, f1 in zip(cols[:3], cols[1:4]):
        for a, b in ((f0, f1), (-f0, -f1)):
            out.append(([(x + a * w, top), (x + b * w, bot)], 0.45))
            out.append(([(x + a * w, bot), (x + b * w, top)], 0.45))
    for sx in (-1, 1):                                                       # propellers behind the wings
        px = x + sx * 0.165 * w
        out.append(([(px - 0.07 * w, y - 0.045 * w), (px + 0.07 * w, y + 0.045 * w)], 1.2))
        out.append(([(px - 0.012 * w, y), (px + 0.012 * w, y)], 2.2))
    out.append(([(x - 0.045 * w, bot - 0.02 * w), (x + 0.03 * w, bot - 0.02 * w), (x + 0.05 * w, bot - 0.045 * w)], 2.4))   # the pilot, lying on the wing
    for sx in (-1, 1):                                                       # skids
        out.append(([(x + sx * 0.07 * w, bot), (x + sx * 0.085 * w, bot + 0.075 * w)], 1.0))
    out.append(([(x - 0.12 * w, bot + 0.075 * w), (x + 0.12 * w, bot + 0.075 * w)], 1.0))
    out.append(([(x - 0.16 * w, top - 0.07 * w), (x + 0.16 * w, top - 0.07 * w)], 1.2))   # the front elevator, above
    out.append(([(x - 0.16 * w, top - 0.11 * w), (x + 0.16 * w, top - 0.11 * w)], 1.2))
    for sx in (-1, 1):
        out.append(([(x + sx * 0.1 * w, top - 0.11 * w), (x + sx * 0.08 * w, top)], 0.6))
    return out


def spiral(x, y, r, turns=2.2, drop=None, n=90):
    """Strokes for Sketch: a corkscrew falling from (x, y): `turns` loops of radius r, sinking `drop` px in all."""
    drop = r * 3.2 if drop is None else drop
    pts = []
    for i in range(n + 1):
        u = i / n; th = 2 * math.pi * turns * u
        pts.append((x + math.sin(th) * r * (1 - 0.35 * u), y + drop * u - math.cos(th) * r * 0.32 * (1 - 0.35 * u) + r * 0.32))
    return [(pts, 1.0)]


class Ticket(Item):
    """A boarding pass on the board: a card in the look's panel colour with a coloured frame, two notches and a dashed
    perforation before the stub, a bar code in the stub. Its text is drawn inside its rotation, each line on its cue.
    Ticket(x, y, w, h, t_in, rot=0.0, rgb=None, title="BOARDING PASS", lines=[dict(text=, fx=, fy=, size=, t=, rgb=, align=)])
    (x, y) = centre. fx / fy = position on the card as fractions of w / h from the centre (-0.5 .. 0.5); fy is the
    baseline. A line with t_out fades again (a price that is replaced). at(fx, fy) -> world point (for pen marks)."""
    z = 12
    STUB = 0.27                                            # the stub's share of the width (right-hand end)

    def __init__(self, x, y, w, h, t_in, rot=0.0, rgb=None, title="BOARDING PASS", title_size=None, lines=(), t_out=None, z=None,
                 sfx=True, **style):
        super().__init__(t_in, t_out, z, sfx)
        self.st = kit._style(style)
        self.x, self.y, self.w, self.h, self.rot, self.title = x, y, w, h, rot, title
        self.ts = title_size or h * 0.085
        self.lines = [dict(ln) for ln in lines]
        self.rgb = rgb if rgb is not None else self.st.accent

    def at(self, fx, fy):
        th = math.radians(self.rot); dx, dy = fx * self.w, fy * self.h
        return self.x + dx * math.cos(th) - dy * math.sin(th), self.y + dx * math.sin(th) + dy * math.cos(th)

    def bounds(self, res):
        r = max(self.w, self.h) * 0.75 + 300
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def cues(self):
        return [("slide", self.t_in, 0.5, {})]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.2)
        if a <= 0:
            return
        st, W, H = self.st, self.w, self.h
        s = 0.93 + 0.07 * ease_out_back(ramp(t, self.t_in, 0.4), 1.2)
        px, nr = W / 2 - W * self.STUB, H * 0.075
        body = skia.Path(); body.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), H * 0.07, H * 0.07))
        holes = skia.Path(); holes.addCircle(px, -H / 2, nr); holes.addCircle(px, H / 2, nr)
        shape = skia.Op(body, holes, skia.PathOp.kDifference_PathOp)
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot); c.scale(s, s)
        c.save(); c.translate(10, 30); c.drawPath(shape, paint((0, 0, 0), 0.35 * a, blur=40)); c.restore()
        c.drawPath(shape, paint(st.panel, 0.96 * a))
        c.drawRect(skia.Rect.MakeLTRB(-W / 2 + 7, -H / 2 + 7, px - nr * 0.2, -H / 2 + H * 0.17), paint(self.rgb, 0.16 * a))    # header strip
        c.drawPath(shape, paint(self.rgb, a, stroke=13))
        dp = paint(st.mute, 0.8 * a, stroke=8)
        dp.setPathEffect(skia.DashPathEffect.Make([30, 26], 0))
        c.drawLine(px, -H / 2 + nr + 24, px, H / 2 - nr - 24, dp)
        if self.title:
            draw_text(c, res, self.title, -W / 2 + W * 0.045, -H / 2 + H * 0.17 - (H * 0.17 - self.ts * 0.72) / 2, self.ts, "cond", self.rgb, a, 0.1,
                      "left")
        rng = np.random.default_rng(11)                    # the bar code in the stub
        bx, bx1 = px + W * 0.05, W / 2 - W * 0.05
        while bx < bx1:
            bw = float(rng.choice([8, 8, 14, 22])) * W / 1600
            c.drawRect(skia.Rect.MakeLTRB(bx, -H * 0.27, min(bx + bw, bx1), H * 0.27), paint(st.ink, 0.78 * a))
            bx += bw + float(rng.choice([10, 16, 24])) * W / 1600
        for ln in self.lines:
            la = a * ramp(t, ln["t"], 0.2)
            if ln.get("t_out") is not None:
                la *= 1 - ramp(t, ln["t_out"], 0.35)
            if la > 0:
                rgb = ln.get("rgb") or st.ink
                size = ln["size"]
                if ln.get("max_w"):
                    size = min(size, kit.fit(res, ln["text"], ln["max_w"], "cond", ln.get("track", 0.03)))
                draw_text(c, res, ln["text"], ln["fx"] * W, ln["fy"] * H, size, "cond", rgb, la, ln.get("track", 0.03), ln.get("align", "left"))
        c.restore()


class PieCoin(Item):
    """One big coin. At t_cut a wedge (`cut` of the disc, from 12 o'clock clockwise) slides out and turns into a dashed
    ghost in the look's red: the value that is gone.  PieCoin(x, y, r, t_in, cut=0.29, t_cut=None, label="M")
    wedge_xy() = world point in the middle of the ghost wedge (for a label or a pen mark)."""
    z = 16

    def __init__(self, x, y, r, t_in, cut=0.0, t_cut=None, label="M", rgb=None, ink=None, ghost=None, slide=0.2, t_out=None, z=None, sfx=True,
                 **style):
        super().__init__(t_in, t_out, z, sfx)
        self.st = kit._style(style)
        self.x, self.y, self.r, self.cut, self.t_cut, self.label, self.slide = x, y, r, cut, t_cut, label, slide
        self.rgb = rgb if rgb is not None else self.st.accent
        self.ink = ink if ink is not None else kit.NAVY
        self.ghost = ghost if ghost is not None else self.st.bad

    def _dir(self):
        th = math.radians(-90 + 360 * self.cut / 2)
        return math.cos(th), math.sin(th)

    def wedge_xy(self, k=0.62):
        dx, dy = self._dir(); d = self.r * (k + self.slide)
        return self.x + dx * d, self.y + dy * d

    def bounds(self, res):
        r = self.r * 1.5 + 200
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def cues(self):
        out = [("shimmer", self.t_in, 0.4, {})] if self.sfx else []
        if self.t_cut is not None:
            out.append(("snip", self.t_cut, 0.7, {}))
        return out

    def _wedge(self, r):
        p = skia.Path(); p.moveTo(0, 0)
        p.arcTo(skia.Rect.MakeLTRB(-r, -r, r, r), -90, 360 * self.cut, False); p.close()
        return p

    def draw(self, c, res, t):
        a = self.fade(t); u = ramp(t, self.t_in, 0.3)
        if a <= 0 or u <= 0:
            return
        r = self.r * ease_out_back(u)
        k = 0.0 if self.t_cut is None else ease_out_cubic(ramp(t, self.t_cut, 0.5))
        c.save(); c.translate(self.x, self.y)
        disc = skia.Path(); disc.addCircle(0, 0, r)
        body = skia.Op(disc, self._wedge(r * 1.2), skia.PathOp.kDifference_PathOp) if k > 0 and self.cut > 0 else disc
        c.save(); c.translate(r * 0.04, r * 0.08); c.drawPath(body, paint((0, 0, 0), 0.45 * a, blur=r * 0.08)); c.restore()
        c.drawCircle(0, 0, r * 1.08, paint(self.rgb, 0.10 * a * self.st.glow, blur=r * 0.25))
        c.save(); c.clipPath(body, skia.ClipOp.kIntersect, True)
        c.drawCircle(0, 0, r, paint(self.rgb, a))
        c.drawCircle(0, 0, r * 0.82, paint(kit.shade_of(self.rgb, 0.62), 0.55 * a, stroke=r * 0.05))
        if self.label:
            draw_text(c, res, self.label, 0, r * 0.4, r * 1.15, "cond", self.ink, a * u, 0.0, "center")
        c.restore()
        if k > 0 and self.cut > 0:                          # the wedge: slides out, gold -> a dashed red ghost
            dx, dy = self._dir(); off = r * self.slide * k
            w = skia.Op(disc, self._wedge(r * 1.2), skia.PathOp.kIntersect_PathOp)
            c.save(); c.translate(dx * off, dy * off)
            if k < 1:
                c.drawPath(w, paint(self.rgb, a * (1 - k)))
            gp = paint(self.ghost, a * k, stroke=max(10, r * 0.035))
            gp.setPathEffect(skia.DashPathEffect.Make([r * 0.11, r * 0.08], 0))
            c.drawPath(w, paint(self.ghost, 0.14 * a * k))
            c.drawPath(w, gp)
            c.restore()
        c.restore()


class PayCard(Item):
    """A drawn payment card, no brand: rounded card in the look's panel colour, a gold chip, four groups of number
    dots, contactless arcs and one small line of type.  PayCard(x, y, w, t_in, rot=0.0, text="REWARDS CARD")
    (x, y) = centre; the height is w / 1.586 (.h)."""
    z = 12

    def __init__(self, x, y, w, t_in, rot=0.0, text="REWARDS CARD", rgb=None, t_out=None, z=None, sfx=True, **style):
        super().__init__(t_in, t_out, z, sfx)
        self.st = kit._style(style)
        self.x, self.y, self.w, self.h, self.rot, self.text = x, y, w, w / 1.586, rot, text
        self.rgb = rgb if rgb is not None else self.st.accent

    def bounds(self, res):
        r = self.w * 0.75 + 300
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def cues(self):
        return [("slide", self.t_in, 0.5, {})]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.2)
        if a <= 0:
            return
        st, W, H = self.st, self.w, self.h
        s = 0.92 + 0.08 * ease_out_back(ramp(t, self.t_in, 0.4), 1.3)
        rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), H * 0.09, H * 0.09)
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot); c.scale(s, s)
        c.save(); c.translate(10, 30); c.drawRRect(rr, paint((0, 0, 0), 0.4 * a, blur=40)); c.restore()
        c.drawRRect(rr, paint(kit.shade_of(st.mute, 0.42), a))
        c.save(); c.clipRRect(rr, True)                     # a soft diagonal sheen
        sh = skia.Path(); sh.moveTo(-W * 0.1, -H / 2); sh.lineTo(W * 0.5, -H / 2); sh.lineTo(W * 0.1, H / 2); sh.lineTo(-W * 0.5, H / 2); sh.close()
        c.drawPath(sh, paint(st.ink, 0.05 * a))
        c.restore()
        c.drawRRect(rr, paint(self.rgb, a, stroke=12))
        chip = skia.Rect.MakeXYWH(-W * 0.4, -H * 0.2, W * 0.16, H * 0.2)
        c.drawRRect(skia.RRect.MakeRectXY(chip, H * 0.03, H * 0.03), paint(self.rgb, a))
        c.drawLine(chip.left(), chip.centerY(), chip.right(), chip.centerY(), paint(kit.NAVY, 0.5 * a, stroke=5))
        c.drawLine(chip.centerX(), chip.top(), chip.centerX(), chip.bottom(), paint(kit.NAVY, 0.5 * a, stroke=5))
        for k in range(3):                                  # contactless arcs
            ar = H * (0.07 + 0.055 * k)
            c.drawArc(skia.Rect.MakeLTRB(W * 0.27 - ar, -H * 0.1 - ar, W * 0.27 + ar, -H * 0.1 + ar), -40, 80, False, paint(st.ink, 0.85 * a, stroke=9))
        for g in range(4):                                  # number dots
            for d in range(4):
                c.drawCircle(-W * 0.4 + g * W * 0.21 + d * W * 0.04, H * 0.16, W * 0.012, paint(st.ink, 0.8 * a))
        if self.text:
            draw_text(c, res, self.text, -W * 0.4, H * 0.37, H * 0.1, "cond", st.mute, a, 0.1, "left")
        c.restore()


class Trail(Item):
    """A thick line through a list of world points, corners rounded, that draws on from the first point (a route seen
    from far away). closed=True joins the last point to the first.  Trail(pts, t_in, dur=2.0, width=110, corner=900)
    dot=True: a round head leads the line while it draws; stops=True: a ring at every point once the line has passed."""
    z = 28

    def __init__(self, pts, t_in, dur=2.0, width=110, rgb=None, corner=900, closed=False, dot=True, alpha=1.0, t_out=None, z=None, sfx=True,
                 **style):
        super().__init__(t_in, t_out, z, sfx)
        self.st = kit._style(style)
        self.pts, self.dur, self.wd, self.corner, self.closed, self.dot, self.alpha = list(pts), dur, width, corner, closed, dot, alpha
        self.rgb = rgb if rgb is not None else self.st.accent
        raw = skia.Path(); raw.moveTo(*self.pts[0])
        for q in self.pts[1:]:
            raw.lineTo(*q)
        if closed:
            raw.close()
        self.raw = raw
        self.box = raw.getBounds().makeOutset(width * 4 + 300, width * 4 + 300)

    def bounds(self, res):
        return self.box

    def cues(self):
        return [("whoosh", self.t_in, 0.45, {})] if self.sfx else []

    def draw(self, c, res, t):
        u = ease_in_out(ramp(t, self.t_in, self.dur)); a = self.fade(t) * self.alpha
        if u <= 0 or a <= 0:
            return
        seg = partial_path(self.raw, u) if u < 1 else self.raw
        ce = skia.CornerPathEffect.Make(self.corner)
        gl = paint(self.rgb, 0.16 * a * self.st.glow, stroke=self.wd * 3.2, blur=self.wd * 1.2); gl.setPathEffect(ce)
        c.drawPath(seg, gl)
        sh = paint((0, 0, 0), 0.4 * a, stroke=self.wd, blur=self.wd * 0.3); sh.setPathEffect(ce)
        c.save(); c.translate(self.wd * 0.2, self.wd * 0.4); c.drawPath(seg, sh); c.restore()
        p = paint(self.rgb, a, stroke=self.wd); p.setPathEffect(ce)
        c.drawPath(seg, p)
        if self.dot and u < 1:
            pm = skia.PathMeasure(self.raw, False); pos = pm.getPosTan(pm.getLength() * u)
            if pos:
                c.drawCircle(pos[0].x(), pos[0].y(), self.wd * 1.5, paint(self.rgb, a))


class Ping(Item):
    """A ring that opens from a point and fades, n times: marks a place in a very wide shot.
    Ping(x, y, r, t_in, n=2, dur=0.9, width=None, rgb=None, hold=True)  r = the radius it opens to.
    hold=True leaves a thin ring at 60 % of r when the pulses are over."""
    z = 70

    def __init__(self, x, y, r, t_in, n=2, dur=0.9, width=None, rgb=None, hold=True, t_out=None, z=None, sfx=True, **style):
        super().__init__(t_in, t_out, z, sfx)
        self.st = kit._style(style)
        self.x, self.y, self.r, self.n, self.dur, self.hold = x, y, r, n, dur, hold
        self.wd = width or r * 0.09
        self.rgb = rgb if rgb is not None else self.st.accent

    def bounds(self, res):
        r = self.r * 1.2 + self.wd * 3
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def cues(self):
        return [("shimmer", self.t_in, 0.4, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0 or t < self.t_in:
            return
        for k in range(self.n):
            u = ramp(t, self.t_in + k * self.dur * 0.45, self.dur)
            if 0 < u < 1:
                e = ease_out_cubic(u)
                c.drawCircle(self.x, self.y, self.r * (0.15 + 0.85 * e), paint(self.rgb, a * (1 - u) ** 1.5, stroke=self.wd * (1.6 - 0.9 * e)))
        if self.hold:
            h = ramp(t, self.t_in + 0.1, 0.4)
            c.drawCircle(self.x, self.y, self.r * 0.6, paint(self.rgb, 0.16 * a * h * self.st.glow, stroke=self.wd * 2.4, blur=self.wd))
            c.drawCircle(self.x, self.y, self.r * 0.6, paint(self.rgb, 0.95 * a * h, stroke=self.wd * 0.7))
