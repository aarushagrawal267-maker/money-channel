"""L020_index_funds: items this film adds to the kit (films/_kit/kit.py is not edited by film stages).

Written for this film (a blueprint plan of a six-lane running track; white line drawing, ONE green accent = the index):
    Track       the board: six lanes (lane lines, ticks), the START line, the FINISH line with a chequered band, the
                main stand above lane 1 (rows of seats). Drawn live, culled to the view; brightens from lift_t (finale)
    Race        a field of runner dots (one dot = one fund) racing a GREEN PACER line (the index) across a small
                track of its own; every dot has its own pace curve, the pacer runs at an even pace; at t1 the field
                has `behind` dots behind the pacer. t_dim greys the dots behind it.  pacer_x(t), box, lane_y(i)
    Dots        a grid of dots (funds, runners) whose ranges change state on cue: on (white), green, dim, out (dashed
                ring = gone), hollow, off. order="random" sweeps them in a shuffled order (drop-outs without counts).
                xy(i), rect
    ListSheet   a sheet of paper: a list. Header, n grey rows that print on, a footer; tick_t sweeps a green tick
                down every row ("buys every company on the list"). row_y(i), top, bottom
    SliceBar    one bar cut into slices (cap weighting, an illustration): slices pop in, t_hi lights the first k
                in green and lifts them
    Runner      one dot that runs from a to b between t0 and t1 (green = the pacer; white = an active fund), with a
                dotted trail; weave= makes it zig-zag (trading); weight= hangs a hatched block (the bill) behind it
    Hatch       a rectangle filled with diagonal hatching that grows on: money lost to fees and costs

Written for L020 (stage 2: chapters 2 and 3):
    PathRunner  one dot through waypoints at given times (many points = a curve, e.g. jumps); dotted trail spaced by distance
    PickSheet   a ListSheet worked by an active manager: lens=(t0, t1, row0, row1) magnifier, picks=[dict(row, t, t_out)]
                navy pen rings, t_skip fades the rows not picked. row_xy(i)
    NoteCard    a white card lying flat (navy type, no pin): kicker, title, lines on their own cues
    FactSheet   a fund fact sheet (ILLUSTRATION): header, sub, rows = None (grey bar) or a real label. row_xy(i), lead
    TitlePage   a journal title page typeset for the film: kicker, serif title lines, author, grey rows. spans(res), author_y()
    Marker      a highlighter stroke on paper (multiply), BLUE_MARK by default (no yellow / gold in this film)
    Hurdle      a hurdle seen from the side: two posts and a hatched bar (the fee) that springs up
    Balance     (copied from films/L018_airlines/items.py, with _spring) a two-pan balance: weights drop, the beam tips / levels

Written for L020 (stage 3: chapters 4 and 5):
    Ticket      typeset paper with texts placed by fractions (pop=True for a figure): a wager ticket with a perforated stub,
                or stub=0 a plain sheet (a report cover; bar= a top strip). at(fx, fy)
    Swarm       dots that fly from a few source points into a grid; switches=[...] replace some (shrink away, a new one flies in)
    PieCut      a pie (a whole) with wedges cut out and pulled away: "hatch" (money lost) or "dash" (no figure). tip(i, f)
    LaneBar     a result as a bar along a lane with a runner dot at its head; the value shows only once landed. head_x()
    Chequer     a finish line from above (a strip of squares)
    FlipCoin    a coin that hops, spins and lands showing a face ("½")
    LuckRace    a Race whose leaders get a die (t_dice) and whose `marks` get a ring; retarget(ahead) sets who ends ahead
    Register    a ListSheet whose rows are struck out in random order up to a fraction (fractional last row)
    DotsAt      Dots at given points (any shape: a funnel)
    BAR_BLUE    the plain bar colour (46, 78, 130)

Written for L020 (stage 4: chapter 6 and the finale):
    Caution     a warning sign: an outlined triangle with a numeral (one of the index fund's catches)
    PriceTag    a paper price tag on a string hanging from a point (a row of the list); swell=(t, k) grows it on cue
    DropBar     a bar that loses its top `frac` on cue (the fill falls, the lost part stays dashed); a rider dot falls with it
    PhotoFinish a photo-finish strip: the green runner stops `gap` short of the white line; the gap fills with hatching (a fee)
    YearGrid    funds (rows) x years (cols): cells light white on cue, whole rows get a ring (streaks), a curtain with "?" hides it
    PlanCard    a white card of numbered rules: rows type on, their rings fill green and get a green tick; row_xy(i)
    FinalField  the finale's race at stadium scale: n dots in the lanes' free strips vs a green pacer line across all lanes
    (SliceBar got slots=True: each slice owns exactly its share of the width, so the first k span their true share.)

Copied unchanged from films/L019_costco/items.py (reusable, look-aware):
    Rule, Arrow, Block, Panel, Slip, Trail, Ping, QuoteSlip (a typeset quote: only words really written; list it
    in photos.json recreations), Arc, Shift.
All in world px, all with t_in / t_out and bounds(). Colours default to the current kit look (kit.use_look; this film
sets the kit accent to GREEN in scene.py). Later stages: add new reusable items HERE (with a line in this docstring),
not in a chapter module. Worth copying when a chapter needs them: films/L018_airlines/items.py `Balance` (a beam
that tips: the zero-sum beat), `StackBar`, `Units`, `CentGrid`; films/L019_costco/items.py `Cards`, `Wheel`, `Loop`.
"""
import math

import numpy as np
import skia
from engine import (INK, Item, clamp, draw_pin, draw_text, drop_anim, ease_in_out, ease_out_back, ease_out_cubic, paint, paper_fill,
                    partial_path, ramp, text_width)

import kit

PAPER = (242, 245, 250)            # white paper (lists, quote slips, cards)
PAPER_INK = (14, 30, 60)           # navy type on paper
PAPER_MUTE = (118, 134, 162)       # small type and rules on paper
GREEN = (52, 214, 124)             # THE accent: the index, the pacer, what the investor keeps (scene.py sets it as kit accent)
GREEN_INK = (16, 128, 70)          # green that reads as type ON paper
WHITE = (240, 245, 252)            # active funds, plain values, the pen (= the look's ink)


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


# ---------------------------------------------------------------------- (copied from L019)


class QuoteSlip(Item):
    """White paper carrying ONE quoted phrase in large serif type (the lines you give it), a red opening quote mark
    and a small source line under a rule. A typeset quote for this film, NOT a facsimile of a page: set only words
    that were really written, and list it in photos.json `recreations`.
    QuoteSlip(x, y, w, h, t_in, lines=["significantly lower", "gross margins than", "most other retailers"],
              source="COSTCO FY2026 ANNUAL REPORT (FORM 10-K)", size=230, rot=0.0)
    (x, y) = centre.  spans(res) -> [((cx, cy), width), ...]: the middle of each line of type in world px (rotation
    applied), for PenMark("highlight", cx, cy, width, 0, width=size * 0.9, rot=rot)."""
    z = 12

    def __init__(self, x, y, w, h, t_in, lines=(), source="", size=230, rot=0.0, mark=None, t_out=None, z=None, sfx=True, **style):
        super().__init__(t_in, t_out, z, sfx)
        self.st = kit._style(style)
        self.x, self.y, self.w, self.h, self.lines, self.source, self.size, self.rot = x, y, w, h, list(lines), source, size, rot
        self.mark = mark if mark is not None else self.st.accent
        self.pad = w * 0.085
        self.lead = size * 1.24
        self.y0 = -h / 2 + h * 0.2 + size * 0.75                                # baseline of the first line, from the centre

    def _size(self, res):
        return min([self.size] + [kit.fit(res, ln, self.w - 2 * self.pad, "serif", 0.0) for ln in self.lines])

    def spans(self, res):
        sz = self._size(res); th = math.radians(self.rot); out = []
        for k, ln in enumerate(self.lines):
            wd = text_width(res, ln, sz, "serif", 0.0)
            dx, dy = -self.w / 2 + self.pad + wd / 2, self.y0 + k * self.lead - sz * 0.3
            out.append(((self.x + dx * math.cos(th) - dy * math.sin(th), self.y + dx * math.sin(th) + dy * math.cos(th)), wd))
        return out

    def bounds(self, res):
        r = max(self.w, self.h) * 0.7 + 300
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def cues(self):
        return [("pop", self.t_in, 0.7, {})] if self.sfx else []

    def draw(self, c, res, t):
        s, a, lift = drop_anim(t, self.t_in)
        a *= self.fade(t)
        if a <= 0:
            return
        W, H, sz = self.w, self.h, self._size(res)
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot + 2.5 * lift); c.scale(s, s)
        off = 18 + 60 * lift
        c.drawRect(skia.Rect.MakeXYWH(-W / 2 + off * 0.4, -H / 2 + off, W, H), paint((0, 0, 0), 0.55 * a, blur=24 + 46 * lift))
        c.drawRect(skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), paint(PAPER, a))
        paper_fill(c, res, skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), 0.35 * a, 1.0)
        lx = -W / 2 + self.pad
        draw_text(c, res, "“", lx - sz * 0.08, -H / 2 + H * 0.2 + sz * 0.38, sz * 1.9, "serif", self.mark, a, 0.0, "left")
        for k, ln in enumerate(self.lines):
            draw_text(c, res, ln, lx, self.y0 + k * self.lead, sz, "serif", PAPER_INK, a, 0.0, "left")
        if self.source:
            yb = H / 2 - H * 0.085
            c.drawLine(lx, yb - sz * 0.55, W / 2 - self.pad, yb - sz * 0.55, paint(PAPER_MUTE, 0.6 * a, stroke=6))
            ss = min(sz * 0.36, kit.fit(res, self.source, W - 2 * self.pad, "cond", 0.07))
            draw_text(c, res, self.source, lx, yb, ss, "cond", PAPER_MUTE, a, 0.07, "left")
        c.restore()


# ---------------------------------------------------------------------- (copied from L019)


class Arc(Item):
    """An arc of a ring that draws on clockwise: Arc(x, y, r, a0, sweep, t_in, dur=0.6, width=60, rgb=None, dash=None)
    a0 in degrees (-90 = 12 o'clock), sweep in degrees. dash=(on, off) = a dashed arc (a share that is not safe).
    pulse=True lets a dashed arc breathe."""
    z = 21

    def __init__(self, x, y, r, a0, sweep, t_in, dur=0.6, width=60, rgb=None, dash=None, pulse=False, alpha=1.0, t_out=None, z=None, sfx=False,
                 **style):
        super().__init__(t_in, t_out, z, sfx)
        self.st = kit._style(style)
        self.x, self.y, self.r, self.a0, self.sweep, self.dur, self.wd, self.dash, self.pulse, self.alpha = x, y, r, a0, sweep, dur, width, dash, pulse, alpha
        self.rgb = rgb if rgb is not None else self.st.accent

    def bounds(self, res):
        R = self.r + self.wd + 200
        return skia.Rect.MakeLTRB(self.x - R, self.y - R, self.x + R, self.y + R)

    def cues(self):
        return [("whoosh", self.t_in, 0.3, {})] if self.sfx else []

    def draw(self, c, res, t):
        u = ease_in_out(ramp(t, self.t_in, self.dur)); a = self.fade(t) * self.alpha
        if u <= 0 or a <= 0:
            return
        if self.pulse:
            a *= 0.72 + 0.28 * math.sin((t - self.t_in) * 5.0)
        p = paint(self.rgb, a, stroke=self.wd); p.setStrokeCap(skia.Paint.kButt_Cap)
        if self.dash:
            p.setPathEffect(skia.DashPathEffect.Make(list(self.dash), 0))
        c.drawArc(skia.Rect.MakeLTRB(self.x - self.r, self.y - self.r, self.x + self.r, self.y + self.r), self.a0, self.sweep * u, False, p)


class Shift(Item):
    """Slides another item: it is drawn moved by `a` = (dx, dy) until t0, then travels to `b` over `dur` and stays
    there.  add(Shift(MemberCard(...), a=(-1400, 0), b=(0, 0), t0=.., dur=0.8))   (add the Shift, not the child).
    The child keeps its own t_in / t_out, z and sounds."""

    def __init__(self, child, a=(0, 0), b=(0, 0), t0=0.0, dur=0.8, ease=ease_out_cubic):
        super().__init__(child.t_in, child.t_out, child.z, child.sfx)
        self.child, self.a, self.b, self.t0, self.dur, self.ease = child, a, b, t0, dur, ease

    def offset(self, t):
        u = self.ease(ramp(t, self.t0, self.dur))
        return self.a[0] + (self.b[0] - self.a[0]) * u, self.a[1] + (self.b[1] - self.a[1]) * u

    def visible(self, t):
        return self.child.visible(t)

    def bounds(self, res):
        bb = self.child.bounds(res)
        if bb is None:
            return None
        xs = (self.a[0], self.b[0]); ys = (self.a[1], self.b[1])
        return skia.Rect.MakeLTRB(bb.left() + min(xs), bb.top() + min(ys), bb.right() + max(xs), bb.bottom() + max(ys))

    def cues(self):
        return self.child.cues() if self.sfx else []

    def shakes(self):
        return self.child.shakes()

    def draw(self, c, res, t):
        dx, dy = self.offset(t)
        c.save(); c.translate(dx, dy); self.child.draw(c, res, t); c.restore()


# ====================================================================== written for L020 (stage 1)

def _wd(res, world, screen):
    """A stroke width: `world` px, but never thinner than `screen` px on screen (wide shots)."""
    return max(world, screen / max(res.screen_scale, 1e-6))


class Track(Item):
    """The board: a blueprint plan of a running track seen from above, lanes running left to right.
    Track(lanes=6, lp=3000, x0, x1, xs, xf, y_top, stand=(y0, y1), tick=1150)
    lanes of height lp from y_top down; lane lines from x0 to x1; the START line at xs, the FINISH line at xf with a
    chequered band just past it; the main stand (rows of seats) between stand[0] and stand[1] above the track.
    Drawn live and culled to the view. .lift_t = t brightens every line from t (the finale's wide shot)."""
    z = -50

    def __init__(self, lanes, lp, x0, x1, xs, xf, y_top, stand=None, tick=1150, rgb=None, alpha=1.0, **style):
        super().__init__(-5.0, None, None, False)
        self.st = kit._style(style)
        self.lanes, self.lp, self.x0, self.x1, self.xs, self.xf, self.y_top = lanes, lp, x0, x1, xs, xf, y_top
        self.y_bot = y_top + lanes * lp
        self.stand, self.tick, self.alpha = stand, tick, alpha
        self.rgb = rgb if rgb is not None else self.st.ink
        self.lift_t, self.lift = None, 1.7

    def bounds(self, res):
        return None

    def draw(self, c, res, t):
        a = self.alpha
        if self.lift_t is not None:
            a *= 1 + (self.lift - 1) * ease_in_out(ramp(t, self.lift_t, 1.2))
        v = res.view
        L, R = max(self.x0, v.left() - 500), min(self.x1, v.right() + 500)
        if L >= R:
            return
        T, B = self.y_top, self.y_bot
        # the track surface: a slightly deeper blue than the paper around it
        if not (B < v.top() or T > v.bottom()):
            c.drawRect(skia.Rect.MakeLTRB(L, max(T, v.top() - 100), R, min(B, v.bottom() + 100)), paint((6, 18, 44), clamp(0.30 * min(a, 1.4))))
        # lane lines (outer ones stronger) and the small marks along them
        for i in range(self.lanes + 1):
            y = T + i * self.lp
            if y < v.top() - 200 or y > v.bottom() + 200:
                continue
            outer = i in (0, self.lanes)
            c.drawLine(L, y, R, y, paint(self.rgb, clamp((0.58 if outer else 0.40) * a), stroke=_wd(res, 28 if outer else 18, 2.0)))
            if not outer and res.screen_scale > 0.05:
                k0 = math.ceil((max(L, self.xs) - self.xs) / self.tick)
                x = self.xs + k0 * self.tick
                tp = paint(self.rgb, clamp(0.20 * a), stroke=_wd(res, 14, 1.2))
                while x < min(R, self.xf):
                    c.drawLine(x, y - 70, x, y + 70, tp)
                    x += self.tick
        # START and FINISH lines; a chequered band just past the finish
        for x in (self.xs, self.xf):
            if v.left() - 600 < x < v.right() + 600:
                c.drawLine(x, T, x, B, paint(self.rgb, clamp(0.78 * a), stroke=_wd(res, 56, 3.0)))
        if v.left() - 800 < self.xf < v.right() + 200:
            sq = 190
            fill = paint(self.rgb, clamp(0.42 * a))
            k = 0
            y = T
            while y < B - 1:
                if v.top() - sq < y < v.bottom() + sq:
                    for j in range(2):
                        if (k + j) % 2 == 0:
                            c.drawRect(skia.Rect.MakeXYWH(self.xf + 60 + j * sq, y, sq, min(sq, B - y)), fill)
                y += sq; k += 1
        # the main stand: rows of seats, aisles, the front wall
        if self.stand:
            y0, y1 = self.stand
            if not (y1 < v.top() or y0 > v.bottom()):
                rp = paint(self.rgb, clamp(0.15 * a), stroke=_wd(res, 12, 1.0))
                y = y1 - 260
                while y > y0:
                    if v.top() - 50 < y < v.bottom() + 50:
                        c.drawLine(L, y, R, y, rp)
                    y -= 260
                ap = paint(self.rgb, clamp(0.22 * a), stroke=_wd(res, 18, 1.4))
                x = self.x0 + 1500
                while x < self.x1:
                    if L - 50 < x < R + 50:
                        c.drawLine(x, y0, x, y1, ap)
                    x += 3000
                c.drawLine(L, y1, R, y1, paint(self.rgb, clamp(0.45 * a), stroke=_wd(res, 30, 2.2)))
                c.drawLine(L, y0, R, y0, paint(self.rgb, clamp(0.30 * a), stroke=_wd(res, 22, 1.6)))


class Race(Item):
    """A field of runner dots racing a GREEN PACER (the index), seen from above, on a small track of its own.
    Race(x0, x1, y0, y1, t0, t1, n=100, lanes=10, behind=93, pace=0.70, seed=7, t_dim=None)
    x0 = the start line, x1 = the far end (fraction 1), y0..y1 = the lanes. Before t0 the dots wait in a block behind the
    start line; from t0 to t1 they run, each on its own curve (some start fast and fade); the pacer runs at an even pace
    and ends at fraction `pace`. At t1 exactly `behind` dots are behind the pacer line, the rest ahead.
    t_dim: from then the dots behind fade to grey (dim), the dots ahead stay bright.
    pacer_x(t), lane_y(i), .top / .bottom; .pacer_y = the y of the green pacer dot (above the field)."""
    z = 30

    def __init__(self, x0, x1, y0, y1, t0, t1, n=100, lanes=10, behind=93, pace=0.70, seed=7, r=None, t_dim=None, dim=0.30,
                 t_in=-1.0, t_out=None, z=None, sfx=True, **style):
        super().__init__(t_in, t_out, z, sfx)
        self.st = kit._style(style)
        self.x0, self.x1, self.y0, self.y1, self.t0, self.t1 = x0, x1, y0, y1, t0, t1
        self.n, self.lanes, self.behind, self.pace, self.t_dim, self.dim = n, lanes, behind, pace, t_dim, dim
        self.lh = (y1 - y0) / lanes
        self.r = r or self.lh * 0.30
        rng = np.random.default_rng(seed)
        f = np.concatenate([rng.uniform(0.16, pace - 0.045, behind), rng.uniform(pace + 0.045, min(0.97, pace + 0.24), n - behind)])
        isb = np.arange(n) < behind
        perm = rng.permutation(n)
        self.f, self.isb = f[perm], isb[perm]
        self.p = rng.uniform(0.62, 1.55, n)                     # < 1: starts fast and fades; > 1: starts slow and finishes strong
        self.lane = np.arange(n) % lanes
        per = math.ceil(n / lanes)
        sp = self.r * 2.05                                       # a neat block of touching dots
        self.sx = x0 - self.r * 1.6 - (np.arange(n) // lanes) * sp          # waiting block behind the start line
        self.jy = rng.uniform(-0.18, 0.18, n) * self.lh
        self.top, self.bottom = y0, y1
        self.pacer_y = y0 - self.lh * 0.75

    def lane_y(self, i):
        return self.y0 + (i + 0.5) * self.lh

    def pacer_x(self, t):
        return self.x0 + (self.x1 - self.x0) * self.pace * ramp(t, self.t0, self.t1 - self.t0)

    def _xs(self, t):
        u = ramp(t, self.t0, self.t1 - self.t0)
        g = u ** self.p
        end = self.x0 + self.f * (self.x1 - self.x0)
        return self.sx + (end - self.sx) * g

    def bounds(self, res):
        return skia.Rect.MakeLTRB(min(self.sx) - 400, self.pacer_y - 500, self.x1 + 400, self.y1 + 300)

    def cues(self):
        return [("whoosh", self.t0, 0.35, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        ink, mute, acc = self.st.ink, self.st.mute, self.st.accent
        # the field's own small track: lane lines, the start line
        lp = paint(mute, 0.22 * a, stroke=max(6, self.r * 0.12))
        for i in range(self.lanes + 1):
            y = self.y0 + i * self.lh
            c.drawLine(self.x0 - self.r * 2, y, self.x1, y, lp)
        c.drawLine(self.x0, self.y0 - self.lh * 1.2, self.x0, self.y1, paint(ink, 0.55 * a, stroke=max(10, self.r * 0.3)))
        # the pacer: a green line across the field and a green dot running above it
        px = self.pacer_x(t)
        gw = max(10, self.r * 0.32)
        c.drawLine(px, self.pacer_y, px, self.y1 + self.lh * 0.2, paint(acc, 0.25 * a * self.st.glow, stroke=gw * 4, blur=gw * 2))
        c.drawLine(px, self.pacer_y, px, self.y1 + self.lh * 0.2, paint(acc, 0.95 * a, stroke=gw))
        c.drawCircle(px, self.pacer_y, self.r * 1.5, paint(acc, 0.3 * a * self.st.glow, blur=self.r))
        c.drawCircle(px, self.pacer_y, self.r * 1.25, paint(acc, a))
        # the runners
        xs = self._xs(t)
        xs2 = self._xs(t - 0.12)
        dimk = ramp(t, self.t_dim, 0.6) if self.t_dim is not None else 0.0
        for i in range(self.n):
            x, y = xs[i], self.lane_y(self.lane[i]) + self.jy[i]
            k = dimk if self.isb[i] else 0.0
            rgb = tuple(int(w + (m - w) * k) for w, m in zip(ink, mute))
            al = a * (1 - (1 - self.dim) * k)
            v = x - xs2[i]
            if v > self.r * 0.3:
                st = min(v * 1.6, self.r * 4)
                sp = paint(rgb, 0.32 * al, stroke=self.r * 1.2); sp.setStrokeCap(skia.Paint.kRound_Cap)
                c.drawLine(x - st, y, x, y, sp)
            c.drawCircle(x, y, self.r, paint(rgb, al))


class Dots(Item):
    """A grid of dots (funds, runners) whose ranges change state on cue.
    Dots(x, y, n, cols, pitch, t_in, r=None, appear=0.6, state="on", steps=[dict(t=.., a=0, b=93, state="dim", dur=0.6,
         order="index" | "random" | "reverse", seed=3)])
    (x, y) = centre of the grid; rows fill left to right, top to bottom. States: on (white), green, dim (grey, faint),
    out (a dashed grey ring: gone), hollow (a white ring), off. A step changes the dots at positions [a, b) of its order,
    one after another over `dur`; a fractional bound (36.5) splits that dot in two (its left part keeps the old state).
    xy(i) = centre of dot i; rect = (l, t, r, b)."""
    z = 30

    def __init__(self, x, y, n, cols, pitch, t_in, r=None, appear=0.6, state="on", steps=(), seed=5, t_out=None, z=None, sfx=True,
                 **style):
        super().__init__(t_in, t_out, z, sfx)
        self.st = kit._style(style)
        self.x, self.y, self.n, self.cols, self.pitch, self.appear = x, y, n, cols, pitch, appear
        self.rows = math.ceil(n / cols)
        self.r = r or pitch * 0.34
        self.w, self.h = (cols - 1) * pitch, (self.rows - 1) * pitch
        self.rect = (x - self.w / 2 - self.r, y - self.h / 2 - self.r, x + self.w / 2 + self.r, y + self.h / 2 + self.r)
        self.tl = [[(-1e9, 0.0, state, 1.0)] for _ in range(n)]          # per dot: (t, dur, state, frac)
        self.steps = list(steps)
        for k, s in enumerate(self.steps):
            order = s.get("order", "index")
            if order == "random":
                idx = np.random.default_rng(s.get("seed", seed + k)).permutation(n)
            elif order == "reverse":
                idx = np.arange(n)[::-1]
            else:
                idx = np.arange(n)
            a_, b_ = s.get("a", 0), s.get("b", n)
            lo, hi = int(math.floor(a_)), int(math.ceil(b_))
            span = max(1e-6, b_ - a_)
            for pos in range(lo, min(hi, n)):
                frac = 1.0
                if pos < a_:
                    frac = -(1 - (a_ - pos))                          # negative: only the RIGHT part changes
                elif pos + 1 > b_:
                    frac = b_ - pos                                   # only the LEFT part changes
                tt = s["t"] + s.get("dur", 0.0) * (max(pos, a_) - a_) / span
                self.tl[idx[pos]].append((tt, 0.22, s["state"], frac))
        for lst in self.tl:
            lst.sort(key=lambda e: e[0])
        self.sfx_steps = [s for s in self.steps if s.get("sound", True)]

    def xy(self, i):
        return self.x - self.w / 2 + (i % self.cols) * self.pitch, self.y - self.h / 2 + (i // self.cols) * self.pitch

    def bounds(self, res):
        l, t, r, b = self.rect
        return skia.Rect.MakeLTRB(l - 200, t - 200, r + 200, b + 200)

    def cues(self):
        if not self.sfx:
            return []
        return [("pop", self.t_in, 0.4, {})] + [("ticks", s["t"], 0.35, {}) for s in self.sfx_steps if s.get("dur", 0) >= 0.4]

    def _paint(self, c, x, y, state, a, clip=None):
        if a <= 0 or state == "off":
            return
        r = self.r
        if clip is not None:
            c.save(); c.clipRect(skia.Rect.MakeLTRB(*clip))
        if state == "on":
            c.drawCircle(x, y, r, paint(self.st.ink, a))
        elif state == "green":
            c.drawCircle(x, y, r * 1.3, paint(self.st.accent, 0.25 * a * self.st.glow, blur=r * 0.6))
            c.drawCircle(x, y, r, paint(self.st.accent, a))
        elif state == "dim":
            c.drawCircle(x, y, r, paint(self.st.mute, 0.32 * a))
        elif state == "hollow":
            c.drawCircle(x, y, r * 0.88, paint(self.st.ink, 0.85 * a, stroke=max(4, r * 0.22)))
        elif state == "out":
            p = paint(self.st.mute, 0.5 * a, stroke=max(3, r * 0.14))
            p.setPathEffect(skia.DashPathEffect.Make([r * 0.45, r * 0.35], 0))
            c.drawCircle(x, y, r * 0.86, p)
        if clip is not None:
            c.restore()

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        for i in range(self.n):
            x, y = self.xy(i)
            ap = a * ramp(t, self.t_in + self.appear * (i // self.cols) / max(1, self.rows), 0.2)
            if ap <= 0:
                continue
            tl = self.tl[i]
            j = 0
            while j + 1 < len(tl) and tl[j + 1][0] <= t:
                j += 1
            cur = tl[j]
            prev = tl[j - 1] if j > 0 else None
            u = ramp(t, cur[0], cur[1]) if prev else 1.0
            frac = cur[3]
            base = prev[2] if prev else cur[2]
            if frac == 1.0 or prev is None:
                if u < 1 and prev is not None:
                    self._paint(c, x, y, base, ap * (1 - u))
                self._paint(c, x, y, cur[2], ap * u)
            else:                                             # a split dot: one side keeps the old state
                cut = x - self.r + 2 * self.r * abs(frac) if frac > 0 else x - self.r + 2 * self.r * (1 + frac)
                new = (x - self.r - 2, y - self.r - 2, cut, y + self.r + 2) if frac > 0 else (cut, y - self.r - 2, x + self.r + 2, y + self.r + 2)
                old = (cut, y - self.r - 2, x + self.r + 2, y + self.r + 2) if frac > 0 else (x - self.r - 2, y - self.r - 2, cut, y + self.r + 2)
                self._paint(c, x, y, base, ap, clip=old)
                self._paint(c, x, y, base, ap * (1 - u), clip=new)
                self._paint(c, x, y, cur[2], ap * u, clip=new)


class ListSheet(Item):
    """A sheet of paper that is a LIST (an index): a header, n grey rows that print on one by one, a footer.
    ListSheet(x, y, w, h, t_in, header="THE S&P 500", t_header=None, rows=36, cols=2, t_rows=None, rows_dur=1.2,
              footer="", t_footer=None, tick_t=None, tick_dur=0.9, rot=0.0)
    (x, y) = centre. Rows are drawn as a short code block and a name bar of random length (no real names).
    tick_t sweeps a green tick down every row ("buys every company on the list"). row_y(i) (column 0)."""
    z = 14

    def __init__(self, x, y, w, h, t_in, header="", t_header=None, rows=36, cols=2, t_rows=None, rows_dur=1.2, footer="", t_footer=None,
                 tick_t=None, tick_dur=0.9, rot=0.0, seed=4, t_out=None, z=None, sfx=True, **style):
        super().__init__(t_in, t_out, z, sfx)
        self.st = kit._style(style)
        self.x, self.y, self.w, self.h, self.rot = x, y, w, h, rot
        self.header, self.footer, self.nrows, self.cols = header, footer, rows, cols
        self.t_header = t_in + 0.15 if t_header is None else t_header
        self.t_rows = t_in + 0.3 if t_rows is None else t_rows
        self.rows_dur, self.t_footer, self.tick_t, self.tick_dur = rows_dur, t_footer, tick_t, tick_dur
        self.pad = w * 0.08
        self.hs = h * 0.075
        self.top_rows = -h / 2 + h * 0.08 + self.hs * 1.45
        self.bot_rows = h / 2 - h * (0.12 if footer else 0.06)
        per = math.ceil(rows / cols)
        self.per = per
        self.lead = (self.bot_rows - self.top_rows) / per
        rng = np.random.default_rng(seed)
        self.len = rng.uniform(0.35, 0.95, rows)

    def row_y(self, i):
        return self.y + self.top_rows + (i % self.per + 0.5) * self.lead

    def bounds(self, res):
        r = max(self.w, self.h) * 0.75 + 300
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def cues(self):
        out = [("pop", self.t_in, 0.6, {})]
        if self.tick_t is not None:
            out.append(("pencil", self.tick_t, 0.4, {}))
        return out if self.sfx else []

    def draw(self, c, res, t):
        s, a, lift = drop_anim(t, self.t_in)
        a *= self.fade(t)
        if a <= 0:
            return
        W, H = self.w, self.h
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot + 2.5 * lift); c.scale(s, s)
        off = 18 + 60 * lift
        c.drawRect(skia.Rect.MakeXYWH(-W / 2 + off * 0.4, -H / 2 + off, W, H), paint((0, 0, 0), 0.5 * a, blur=24 + 46 * lift))
        c.drawRect(skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), paint(PAPER, a))
        paper_fill(c, res, skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), 0.25 * a, 1.0)
        lx = -W / 2 + self.pad
        ha = a * ramp(t, self.t_header, 0.25)
        if self.header and ha > 0:
            size = min(self.hs, kit.fit(res, self.header, W - 2 * self.pad, "cond", 0.05))
            draw_text(c, res, self.header, lx, -H / 2 + H * 0.08 + self.hs * 0.85, size, "cond", PAPER_INK, ha, 0.05, "left")
        c.drawLine(lx, self.top_rows - self.lead * 0.25, W / 2 - self.pad, self.top_rows - self.lead * 0.25, paint(PAPER_MUTE, 0.7 * a, stroke=max(4, H * 0.004)))
        cw = (W - 2 * self.pad) / self.cols
        bh = self.lead * 0.36
        for i in range(self.nrows):
            ra = a * ramp(t, self.t_rows + self.rows_dur * i / self.nrows, 0.12)
            if ra <= 0:
                continue
            col, k = i // self.per, i % self.per
            x0 = lx + col * cw
            y = self.top_rows + (k + 0.5) * self.lead
            tk = ramp(t, self.tick_t + self.tick_dur * i / self.nrows, 0.15) if self.tick_t is not None else 0.0
            code_rgb = PAPER_MUTE if tk <= 0 else GREEN_INK
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x0, y - bh / 2, cw * 0.16, bh), bh / 2, bh / 2), paint(code_rgb, 0.75 * ra))
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x0 + cw * 0.21, y - bh / 2, cw * 0.58 * self.len[i], bh), bh / 2, bh / 2),
                        paint((196, 204, 218), ra))
            if tk > 0:
                tx, sz = x0 + cw * 0.86, self.lead * 0.36
                p = skia.Path(); p.moveTo(tx - sz * 0.9, y); p.lineTo(tx - sz * 0.25, y + sz * 0.6); p.lineTo(tx + sz, y - sz * 0.75)
                pp = paint(GREEN_INK, ra * tk, stroke=max(5, sz * 0.32)); pp.setStrokeCap(skia.Paint.kRound_Cap); pp.setStrokeJoin(skia.Paint.kRound_Join)
                c.drawPath(partial_path(p, ease_out_cubic(tk)) if tk < 1 else p, pp)
        if self.footer and self.t_footer is not None:
            fa = a * ramp(t, self.t_footer, 0.25)
            if fa > 0:
                fs = min(H * 0.05, kit.fit(res, self.footer, W - 2 * self.pad, "cond", 0.06))
                draw_text(c, res, self.footer, lx, H / 2 - H * 0.04, fs, "cond", PAPER_INK, fa, 0.06, "left")
        c.restore()


class SliceBar(Item):
    """One bar cut into slices whose widths follow `weights` (cap weighting, as an illustration): the slices pop in
    left to right; at t_hi the first k_hi slices turn the accent colour and lift.
    SliceBar(x0, y, w, h, weights=[30, 12, 9, ...], t_in, dur=0.9, t_hi=None, k_hi=1, gap=12, slots=False)
    (x0, y) = left end, vertical centre. slice_x(i) = centre x of slice i; slice_w(i). slots=True (stage 4): each slice
    owns exactly its share of w (the gap is cut from its right end), so the first k slices span sum(their weights) / total."""
    z = 22

    def __init__(self, x0, y, w, h, weights, t_in, dur=0.9, t_hi=None, k_hi=1, gap=12, rgb=None, slots=False, t_out=None, z=None, sfx=True,
                 **style):
        super().__init__(t_in, t_out, z, sfx)
        self.st = kit._style(style)
        self.x0, self.y, self.w, self.h, self.dur, self.t_hi, self.k_hi, self.gap = x0, y, w, h, dur, t_hi, k_hi, gap
        tot = float(sum(weights))
        n = len(weights)
        if slots:                                            # exact proportional slots (the gap is cut from each slot's right
            cum = [sum(weights[:i]) for i in range(n + 1)]   # end): the first k slices then span exactly their share of w
            self.xs = [x0 + w * cum[i] / tot for i in range(n)]
            self.ws = [max(2.0, w * v / tot - gap) for v in weights]
        else:
            usable = w - gap * (n - 1)
            self.ws = [usable * v / tot for v in weights]
            self.xs = [x0 + sum(self.ws[:i]) + gap * i for i in range(n)]
        self.rgb = rgb if rgb is not None else self.st.ink

    def slice_x(self, i):
        return self.xs[i] + self.ws[i] / 2

    def slice_w(self, i):
        return self.ws[i]

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, self.y - self.h * 1.5 - 200, self.x0 + self.w + 200, self.y + self.h + 200)

    def cues(self):
        out = [("ticks", self.t_in, 0.4, {})]
        if self.t_hi is not None:
            out.append(("pop", self.t_hi, 0.5, {}))
        return out if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        n = len(self.ws)
        for i in range(n):
            u = ease_out_back(ramp(t, self.t_in + self.dur * i / n, 0.25), 1.3)
            if u <= 0:
                continue
            hi = ramp(t, self.t_hi, 0.4) if (self.t_hi is not None and i < self.k_hi) else 0.0
            lift = self.h * 0.28 * ease_out_cubic(hi)
            hh = self.h * min(1.0, u)
            rect = skia.Rect.MakeXYWH(self.xs[i], self.y - hh / 2 - lift, self.ws[i], hh)
            rgb = tuple(int(w + (g - w) * hi) for w, g in zip(self.rgb, self.st.accent))
            if hi > 0:
                kit._glow_rect(c, rect, self.st.accent, a * hi, self.st)
            rad = min(14, self.ws[i] / 2)
            c.drawRRect(skia.RRect.MakeRectXY(rect, rad, rad), paint(rgb, a * (0.92 if i else 1.0)))


class Runner(Item):
    """One dot running from a to b between t0 and t1, with a dotted trail behind it. Green = the pacer (even pace);
    white = an active fund (weave=amplitude makes it zig-zag across its lane: trading).
    Runner(a, b, t0, t1, t_in=None, rgb=None, r=70, weave=0.0, weave_n=3, ease=False, weight=None, t_weight=None)
    weight=(w, h): a hatched block (the bill) hangs behind the dot on a short line, from t_weight. pos(t)."""
    z = 35

    def __init__(self, a, b, t0, t1, t_in=None, rgb=None, r=70, weave=0.0, weave_n=3, ease=False, weight=None, t_weight=None, trail=True,
                 t_out=None, z=None, sfx=True, **style):
        super().__init__(t0 - 0.3 if t_in is None else t_in, t_out, z, sfx)
        self.st = kit._style(style)
        self.a, self.b, self.t0, self.t1, self.r, self.weave, self.wn, self.ease = a, b, t0, t1, r, weave, weave_n, ease
        self.weight, self.t_weight, self.trail = weight, t_weight, trail
        self.rgb = rgb if rgb is not None else self.st.accent

    def _u(self, t):
        u = ramp(t, self.t0, self.t1 - self.t0)
        return ease_in_out(u) if self.ease else u

    def pos(self, t):
        u = self._u(t)
        (x0, y0), (x1, y1) = self.a, self.b
        x, y = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
        if self.weave:
            L = math.hypot(x1 - x0, y1 - y0) or 1.0
            nx, ny = -(y1 - y0) / L, (x1 - x0) / L
            o = self.weave * math.sin(u * self.wn * 2 * math.pi)
            x, y = x + nx * o, y + ny * o
        return x, y

    def bounds(self, res):
        (x0, y0), (x1, y1) = self.a, self.b
        m = self.r * 4 + abs(self.weave) + (max(self.weight) if self.weight else 0) * 1.5 + 200
        return skia.Rect.MakeLTRB(min(x0, x1) - m, min(y0, y1) - m, max(x0, x1) + m, max(y0, y1) + m)

    def cues(self):
        return [("whoosh", self.t0, 0.25, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.25)
        if a <= 0:
            return
        u = self._u(t)
        if self.trail and u > 0:
            n = int(60 * u) + 1
            for k in range(n):
                tk = self.t0 + (self.t1 - self.t0) * (k / 60.0)
                x, y = self.pos(tk)
                c.drawCircle(x, y, self.r * 0.16, paint(self.rgb, 0.45 * a))
        x, y = self.pos(t)
        if self.weight and self.t_weight is not None:
            wa = a * ramp(t, self.t_weight, 0.3)
            if wa > 0:
                ww, wh = self.weight
                drop = (1 - ease_out_back(ramp(t, self.t_weight, 0.4), 1.6)) * wh
                bx, by = x - self.r * 1.4 - ww, y + self.r * 0.4 - drop * 0.3
                c.drawLine(x - self.r * 0.9, y, bx + ww, by + wh * 0.2, paint(self.st.mute, 0.8 * wa, stroke=max(5, self.r * 0.12)))
                _hatch(c, skia.Rect.MakeXYWH(bx, by, ww, wh), self.st.ink, wa, spacing=max(18, wh * 0.16), width=max(4, wh * 0.035))
        if self.rgb == self.st.accent:
            c.drawCircle(x, y, self.r * 1.6, paint(self.rgb, 0.28 * a * self.st.glow, blur=self.r * 0.9))
        c.drawCircle(x, y, self.r, paint(self.rgb, a))


def _hatch(c, rect, rgb, a, spacing=40, width=7, frame=True, ang=45):
    """Diagonal hatching inside rect (and a thin frame): money that is lost."""
    if a <= 0 or rect.width() <= 0 or rect.height() <= 0:
        return
    c.save(); c.clipRect(rect)
    p = paint(rgb, 0.75 * a, stroke=width)
    h = rect.height()
    x = rect.left() - h
    while x < rect.right():
        c.drawLine(x, rect.bottom(), x + h, rect.top(), p)
        x += spacing
    c.restore()
    if frame:
        c.drawRect(rect, paint(rgb, 0.9 * a, stroke=width * 1.2))


class Hatch(Item):
    """A rectangle filled with diagonal hatching that grows on: money lost to fees and costs.
    Hatch(x0, y0, x1, y1, t_in, dur=0.5, rgb=None, grow="right" | "left" | "up" | "down", spacing=40, width=7)"""
    z = 22

    def __init__(self, x0, y0, x1, y1, t_in, dur=0.5, rgb=None, grow="right", spacing=40, width=7, frame=True, alpha=1.0, t_out=None, z=None,
                 sfx=False, **style):
        super().__init__(t_in, t_out, z, sfx)
        self.st = kit._style(style)
        self.r = (min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1))
        self.dur, self.grow, self.spacing, self.wd, self.frame, self.alpha = dur, grow, spacing, width, frame, alpha
        self.rgb = rgb if rgb is not None else self.st.ink

    def bounds(self, res):
        l, t, r, b = self.r
        return skia.Rect.MakeLTRB(l - 200, t - 200, r + 200, b + 200)

    def cues(self):
        return [("pencil", self.t_in, 0.35, {})] if self.sfx else []

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t) * self.alpha
        if u <= 0 or a <= 0:
            return
        l, tp, r, b = self.r
        if self.grow == "right":
            rect = skia.Rect.MakeLTRB(l, tp, l + (r - l) * u, b)
        elif self.grow == "left":
            rect = skia.Rect.MakeLTRB(r - (r - l) * u, tp, r, b)
        elif self.grow == "down":
            rect = skia.Rect.MakeLTRB(l, tp, r, tp + (b - tp) * u)
        else:
            rect = skia.Rect.MakeLTRB(l, b - (b - tp) * u, r, b)
        _hatch(c, rect, self.rgb, a, self.spacing, self.wd, self.frame)


# ====================================================================== written for L020 (stage 2: chapters 2 and 3)

BLUE_MARK = (150, 198, 250)        # a blueprint-blue highlighter on white paper (multiply): no yellow, no gold


class PathRunner(Item):
    """One dot that runs through waypoints: pts=[(x, y), ...] reached at the times ts=[t, ...] (straight between
    points; pass many points for a curve, e.g. a jump arc), with a dotted trail. Green = the pacer; white = an
    active fund.  PathRunner(pts, ts, t_in=None, rgb=None, r=70, trail=True)   pos(t)."""
    z = 35

    def __init__(self, pts, ts, t_in=None, rgb=None, r=70, trail=True, t_out=None, z=None, sfx=True, **style):
        super().__init__(ts[0] - 0.3 if t_in is None else t_in, t_out, z, sfx)
        self.st = kit._style(style)
        assert len(pts) == len(ts) >= 2 and all(b >= a for a, b in zip(ts, ts[1:]))
        self.pts, self.ts, self.r, self.trail = [tuple(p) for p in pts], list(ts), r, trail
        self.rgb = rgb if rgb is not None else self.st.accent

    def pos(self, t):
        ts, pts = self.ts, self.pts
        if t <= ts[0]:
            return pts[0]
        if t >= ts[-1]:
            return pts[-1]
        k = max(i for i in range(len(ts) - 1) if ts[i] <= t)
        u = (t - ts[k]) / max(1e-6, ts[k + 1] - ts[k])
        (x0, y0), (x1, y1) = pts[k], pts[k + 1]
        return x0 + (x1 - x0) * u, y0 + (y1 - y0) * u

    def bounds(self, res):
        xs = [p[0] for p in self.pts]; ys = [p[1] for p in self.pts]; m = self.r * 4 + 200
        return skia.Rect.MakeLTRB(min(xs) - m, min(ys) - m, max(xs) + m, max(ys) + m)

    def cues(self):
        return [("whoosh", self.ts[0], 0.25, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.25)
        if a <= 0:
            return
        if self.trail and t > self.ts[0]:                              # trail dots evenly spaced along the path
            gap, carry = self.r * 0.62, 0.0
            pts = [p for p, tt in zip(self.pts, self.ts) if tt < t] + [self.pos(t)]
            tp = paint(self.rgb, 0.45 * a)
            for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
                seg = math.hypot(xb - xa, yb - ya)
                d = carry
                while d < seg:
                    u = d / seg
                    c.drawCircle(xa + (xb - xa) * u, ya + (yb - ya) * u, self.r * 0.16, tp)
                    d += gap
                carry = d - seg
        x, y = self.pos(t)
        if self.rgb == self.st.accent:
            c.drawCircle(x, y, self.r * 1.6, paint(self.rgb, 0.28 * a * self.st.glow, blur=self.r * 0.9))
        c.drawCircle(x, y, self.r, paint(self.rgb, a))


class PickSheet(ListSheet):
    """The list again (ListSheet), now worked by an ACTIVE manager: a magnifier sweeps the rows (research), some rows
    get a navy pen ring (picks), from t_skip every row that is not picked fades (skips), and picks can be dropped
    and new ones ringed later (trading). Same arguments as ListSheet, plus
        lens=(t0, t1, row0, row1)      the magnifier moves from row0 to row1 between t0 and t1 (column 0), then lifts off
        picks=[dict(row=i, t=.., t_out=None), ...]   a ring drawn on at t, dropped (fades) at t_out
        t_skip=t                        unpicked rows fade from t (a picked row comes back while it is picked)
    row_xy(i) -> world (x, y) of the middle of row i (rotation applied)."""

    def __init__(self, x, y, w, h, t_in, lens=None, picks=(), t_skip=None, **k):
        super().__init__(x, y, w, h, t_in, **k)
        self.lens, self.picks, self.t_skip = lens, [dict(p) for p in picks], t_skip

    def _local(self, i):
        lx = -self.w / 2 + self.pad
        cw = (self.w - 2 * self.pad) / self.cols
        col, k = i // self.per, i % self.per
        return lx + col * cw, self.top_rows + (k + 0.5) * self.lead, cw

    def row_xy(self, i):
        x0, y, cw = self._local(i)
        th = math.radians(self.rot)
        dx, dy = x0 + cw * 0.45, y
        return self.x + dx * math.cos(th) - dy * math.sin(th), self.y + dx * math.sin(th) + dy * math.cos(th)

    def _picked(self, i, t):
        v = 0.0
        for p in self.picks:
            if p["row"] == i:
                v = max(v, ramp(t, p["t"], 0.25) * (1 - (ramp(t, p["t_out"], 0.3) if p.get("t_out") is not None else 0.0)))
        return v

    def cues(self):
        out = super().cues()
        if self.sfx:                                       # one pencil per cluster of rings (stage 4: four rings in 0.8 s were a burst)
            ts = sorted(p["t"] for p in self.picks)
            groups = []
            for t in ts:
                if groups and t - groups[-1][-1] < 0.5:
                    groups[-1].append(t)
                else:
                    groups.append([t])
            out += [("pencil", g[0], 0.4, {"dur": round(max(0.3, g[-1] - g[0] + 0.3), 2)}) for g in groups]
        return out

    def draw(self, c, res, t):
        super().draw(c, res, t)
        s, a, lift = drop_anim(t, self.t_in)
        a *= self.fade(t)
        if a <= 0:
            return
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot + 2.5 * lift); c.scale(s, s)
        if self.t_skip is not None:                                    # the rest fade out: skipped
            sk = ramp(t, self.t_skip, 0.5)
            if sk > 0:
                for i in range(self.nrows):
                    d = sk * (1 - self._picked(i, t))
                    if d > 0:
                        x0, y, cw = self._local(i)
                        c.drawRect(skia.Rect.MakeXYWH(x0 - 10, y - self.lead * 0.45, cw * 0.98, self.lead * 0.9), paint(PAPER, 0.62 * d * a))
        for p in self.picks:                                           # the pen rings
            u = ease_out_cubic(ramp(t, p["t"], 0.35))
            if u <= 0:
                continue
            pa = a * (1 - (ramp(t, p["t_out"], 0.3) if p.get("t_out") is not None else 0.0))
            if pa <= 0:
                continue
            x0, y, cw = self._local(p["row"])
            rw, rh = cw * 0.98, self.lead * 1.25
            path = skia.Path()
            for j in range(61):
                th = -2.2 + 2 * math.pi * 1.08 * j / 60
                (path.moveTo if j == 0 else path.lineTo)(x0 + cw * 0.46 + math.cos(th) * rw / 2, y + math.sin(th) * rh / 2)
            pp = paint(PAPER_INK, 0.9 * pa, stroke=max(6, self.lead * 0.09)); pp.setStrokeCap(skia.Paint.kRound_Cap)
            c.drawPath(partial_path(path, u) if u < 1 else path, pp)
        if self.lens is not None:                                      # the magnifier (research)
            t0, t1, r0, r1 = self.lens
            la = a * ramp(t, t0 - 0.2, 0.25) * (1 - ramp(t, t1, 0.3))
            if la > 0:
                u = ease_in_out(ramp(t, t0, t1 - t0))
                x0, ya, cw = self._local(r0)
                _, yb, _ = self._local(r1)
                ly = ya + (yb - ya) * u
                lx = x0 + cw * (0.35 + 0.25 * math.sin(u * math.pi * 3))
                R = self.lead * 2.1
                c.drawCircle(lx + 14, ly + 26, R * 1.05, paint((0, 0, 0), 0.25 * la, blur=24))
                c.drawCircle(lx, ly, R, paint((210, 232, 255), 0.30 * la))
                hp = paint(PAPER_INK, la, stroke=R * 0.28); hp.setStrokeCap(skia.Paint.kRound_Cap)
                c.drawLine(lx + R * 0.72, ly + R * 0.72, lx + R * 1.75, ly + R * 1.75, hp)
                c.drawCircle(lx, ly, R, paint(PAPER_INK, la, stroke=R * 0.16))
                c.drawArc(skia.Rect.MakeLTRB(lx - R * 0.7, ly - R * 0.7, lx + R * 0.7, ly + R * 0.7), 200, 60, False,
                          paint((255, 255, 255), 0.7 * la, stroke=R * 0.08))
        c.restore()


class NoteCard(Item):
    """A white paper card lying flat on the plan (this film's paper, navy type, no pin): a small kicker line, a title
    in big condensed caps and a few lines, each on its own cue. NOT a facsimile: real words only; if it could pass for
    a real document, say so on screen (TYPESET FOR THIS FILM) and list it in photos.json recreations.
    NoteCard(x, y, w, h, t_in, kicker="", title="", t_title=None, title_size=170, lines=[("TEXT", t), ("TEXT", t, rgb)],
             line_size=100, rot=0.0, bar=None)   (x, y) = centre; bar = colour of a strip along the top edge."""
    z = 12

    def __init__(self, x, y, w, h, t_in, kicker="", title="", t_title=None, title_size=170, lines=(), line_size=100, rot=0.0, bar=None,
                 t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.rot = x, y, w, h, rot
        self.kicker, self.title, self.ts, self.lines, self.ls, self.bar = kicker, title, title_size, list(lines), line_size, bar
        self.t_title = t_in + 0.1 if t_title is None else t_title
        self.pad = w * 0.08

    def line_y(self, k):
        """Local baseline (from the card's centre) of line k."""
        y = -self.h / 2 + self.h * 0.10 + (self.ls * 0.9 if self.kicker else 0) + self.ts * 1.05
        return y + self.ls * 0.55 + self.ls * 1.4 * (k + 1)

    def bounds(self, res):
        r = max(self.w, self.h) * 0.75 + 300
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def cues(self):
        return [("pop", self.t_in, 0.6, {})] if self.sfx else []

    def draw(self, c, res, t):
        s, a, lift = drop_anim(t, self.t_in)
        a *= self.fade(t)
        if a <= 0:
            return
        W, H = self.w, self.h
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot + 2.5 * lift); c.scale(s, s)
        off = 18 + 60 * lift
        c.drawRect(skia.Rect.MakeXYWH(-W / 2 + off * 0.4, -H / 2 + off, W, H), paint((0, 0, 0), 0.5 * a, blur=24 + 46 * lift))
        c.drawRect(skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), paint(PAPER, a))
        paper_fill(c, res, skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), 0.25 * a, 1.0)
        if self.bar is not None:
            c.drawRect(skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H * 0.05), paint(self.bar, a))
        lx, wd = -W / 2 + self.pad, W - 2 * self.pad
        y = -H / 2 + H * 0.10
        if self.kicker:
            y += self.ls * 0.9
            ks = min(self.ls * 0.8, kit.fit(res, self.kicker, wd, "cond", 0.08))
            draw_text(c, res, self.kicker, lx, y, ks, "cond", PAPER_MUTE, a, 0.08, "left")
        y += self.ts * 1.05
        ta = a * ramp(t, self.t_title, 0.2)
        if self.title and ta > 0:
            size = min(self.ts, kit.fit(res, self.title, wd, "cond", 0.03))
            draw_text(c, res, self.title, lx, y, size, "cond", PAPER_INK, ta, 0.03, "left")
        c.drawLine(lx, y + self.ls * 0.55, W / 2 - self.pad, y + self.ls * 0.55, paint(PAPER_MUTE, 0.7 * a, stroke=6))
        for k, ln in enumerate(self.lines):
            txt, lt = ln[0], ln[1]
            rgb = ln[2] if len(ln) > 2 else PAPER_INK
            la = a * ramp(t, lt, 0.22)
            if la > 0:
                size = min(self.ls, kit.fit(res, txt, wd, "cond", 0.04))
                draw_text(c, res, txt, lx, self.line_y(k), size, "cond", rgb, la, 0.04, "left")
        c.restore()


class FactSheet(Item):
    """A fund fact sheet on white paper (an ILLUSTRATION, not a real fund's): a header, a sub line, then rows. Each row
    is None (a grey bar: no filler words) or a label in navy type with a grey value bar after it.
    FactSheet(x, y, w, h, t_in, header="FUND FACT SHEET", sub="ILLUSTRATION", rows=[None, None, "EXPENSE RATIO", ...],
              t_rows=None, rows_dur=0.8, rot=0.0)
    row_xy(i) -> world centre of row i (rotation applied); row_w = a row's width."""
    z = 14

    def __init__(self, x, y, w, h, t_in, header="", sub="", rows=(), t_rows=None, rows_dur=0.8, rot=0.0, seed=9, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.rot, self.header, self.sub, self.rows = x, y, w, h, rot, header, sub, list(rows)
        self.t_rows = t_in + 0.25 if t_rows is None else t_rows
        self.rows_dur = rows_dur
        self.pad = w * 0.09
        self.hs = h * 0.075
        self.top = -h / 2 + h * 0.08 + self.hs * 2.3
        self.lead = (h / 2 - h * 0.06 - self.top) / max(1, len(self.rows))
        self.row_w = w - 2 * self.pad
        rng = np.random.default_rng(seed)
        self.len = rng.uniform(0.45, 0.95, len(self.rows))

    def row_xy(self, i):
        dy = self.top + (i + 0.5) * self.lead
        th = math.radians(self.rot)
        return self.x - dy * math.sin(th), self.y + dy * math.cos(th)

    def bounds(self, res):
        r = max(self.w, self.h) * 0.75 + 300
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def cues(self):
        return [("pop", self.t_in, 0.6, {})] if self.sfx else []

    def draw(self, c, res, t):
        s, a, lift = drop_anim(t, self.t_in)
        a *= self.fade(t)
        if a <= 0:
            return
        W, H = self.w, self.h
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot + 2.5 * lift); c.scale(s, s)
        off = 18 + 60 * lift
        c.drawRect(skia.Rect.MakeXYWH(-W / 2 + off * 0.4, -H / 2 + off, W, H), paint((0, 0, 0), 0.5 * a, blur=24 + 46 * lift))
        c.drawRect(skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), paint(PAPER, a))
        paper_fill(c, res, skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), 0.25 * a, 1.0)
        lx, wd = -W / 2 + self.pad, W - 2 * self.pad
        y = -H / 2 + H * 0.08 + self.hs
        if self.header:
            hs = min(self.hs, kit.fit(res, self.header, wd, "cond", 0.05))
            draw_text(c, res, self.header, lx, y, hs, "cond", PAPER_INK, a, 0.05, "left")
        if self.sub:
            draw_text(c, res, self.sub, lx, y + self.hs * 0.95, self.hs * 0.6, "cond", PAPER_MUTE, a, 0.1, "left")
        c.drawLine(lx, self.top - self.lead * 0.15, W / 2 - self.pad, self.top - self.lead * 0.15, paint(PAPER_INK, 0.8 * a, stroke=max(5, H * 0.004)))
        bh = self.lead * 0.30
        n = max(1, len(self.rows))
        for i, lab in enumerate(self.rows):
            ra = a * ramp(t, self.t_rows + self.rows_dur * i / n, 0.15)
            if ra <= 0:
                continue
            y = self.top + (i + 0.5) * self.lead
            if lab:
                ls = min(self.lead * 0.62, kit.fit(res, lab, wd * 0.66, "cond", 0.05))
                draw_text(c, res, lab, lx, y + ls * 0.36, ls, "cond", PAPER_INK, ra, 0.05, "left")
                c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(lx + wd * 0.72, y - bh / 2, wd * 0.28, bh), bh / 2, bh / 2), paint((196, 204, 218), ra))
            else:
                c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(lx, y - bh / 2, wd * 0.55 * self.len[i], bh), bh / 2, bh / 2), paint((196, 204, 218), ra))
                c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(lx + wd * 0.72, y - bh / 2, wd * 0.28 * self.len[-1 - i], bh), bh / 2, bh / 2),
                            paint((214, 220, 230), ra))
            if i < n - 1:
                c.drawLine(lx, y + self.lead * 0.5, W / 2 - self.pad, y + self.lead * 0.5, paint(PAPER_MUTE, 0.25 * ra, stroke=3))
        c.restore()


class TitlePage(Item):
    """A journal title page TYPESET FOR THIS FILM (a recreation: only words really printed; list it in photos.json):
    a kicker line at the top (the journal), the title in large serif lines, the author, then grey rows (the text;
    no filler words). TitlePage(x, y, w, h, t_in, kicker="", title=["The Arithmetic", "of Active Management"],
    author="", size=150, rot=0.0)  (x, y) = centre.
    spans(res) -> [((cx, cy), width), ...]: the middle of each title line (x-height), world px, rotation applied."""
    z = 12

    def __init__(self, x, y, w, h, t_in, kicker="", title=(), author="", size=150, rot=0.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.kicker, self.title, self.author, self.size, self.rot = x, y, w, h, kicker, list(title), author, size, rot
        self.pad = w * 0.1
        self.y_k = -h / 2 + h * 0.09
        self.y_t0 = self.y_k + h * 0.06 + size * 1.0
        self.lead = size * 1.22
        rng = np.random.default_rng(13)
        self.len = rng.uniform(0.7, 1.0, 40)

    def _size(self, res):
        return min([self.size] + [kit.fit(res, ln, self.w - 2 * self.pad, "serif", 0.0) for ln in self.title])

    def spans(self, res):
        sz = self._size(res); th = math.radians(self.rot); out = []
        for k, ln in enumerate(self.title):
            wd = text_width(res, ln, sz, "serif", 0.0)
            dx, dy = -self.w / 2 + self.pad + wd / 2, self.y_t0 + k * self.lead - sz * 0.33
            out.append(((self.x + dx * math.cos(th) - dy * math.sin(th), self.y + dx * math.sin(th) + dy * math.cos(th)), wd))
        return out

    def author_y(self):
        return self.y_t0 + (len(self.title) - 1) * self.lead + self.size * 1.05

    def bounds(self, res):
        r = max(self.w, self.h) * 0.75 + 300
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def cues(self):
        return [("pop", self.t_in, 0.7, {})] if self.sfx else []

    def draw(self, c, res, t):
        s, a, lift = drop_anim(t, self.t_in)
        a *= self.fade(t)
        if a <= 0:
            return
        W, H, sz = self.w, self.h, self._size(res)
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot + 2.5 * lift); c.scale(s, s)
        off = 18 + 60 * lift
        c.drawRect(skia.Rect.MakeXYWH(-W / 2 + off * 0.4, -H / 2 + off, W, H), paint((0, 0, 0), 0.55 * a, blur=24 + 46 * lift))
        c.drawRect(skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), paint(PAPER, a))
        paper_fill(c, res, skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), 0.3 * a, 1.0)
        lx, wd = -W / 2 + self.pad, W - 2 * self.pad
        if self.kicker:
            ks = min(sz * 0.36, kit.fit(res, self.kicker, wd, "cond", 0.1))
            draw_text(c, res, self.kicker, lx, self.y_k + ks, ks, "cond", PAPER_MUTE, a, 0.1, "left")
            c.drawLine(lx, self.y_k + ks * 1.6, W / 2 - self.pad, self.y_k + ks * 1.6, paint(PAPER_INK, 0.7 * a, stroke=5))
        for k, ln in enumerate(self.title):
            draw_text(c, res, ln, lx, self.y_t0 + k * self.lead, sz, "serif", PAPER_INK, a, 0.0, "left")
        ya = self.author_y()
        if self.author:
            asz = min(sz * 0.5, kit.fit(res, self.author, wd, "cond", 0.06))
            draw_text(c, res, self.author, lx, ya, asz, "cond", PAPER_INK, a, 0.06, "left")
        y = ya + sz * 0.75
        c.drawLine(lx, y, W / 2 - self.pad, y, paint(PAPER_MUTE, 0.6 * a, stroke=4))
        bh, lead, k = sz * 0.13, sz * 0.36, 0
        y += lead * 1.2
        cw = (wd - sz * 0.3) / 2
        while y < H / 2 - H * 0.06:                                   # two columns of grey text rows
            for col in range(2):
                ln = cw * (self.len[k % 40] if (k % 9) != 8 else 0.45)
                c.drawRect(skia.Rect.MakeXYWH(lx + col * (cw + sz * 0.3), y - bh / 2, ln, bh), paint((190, 198, 212), 0.9 * a))
                k += 1
            y += lead
        c.restore()


class Marker(Item):
    """A highlighter stroke over type on paper (multiply blend: the type stays dark), drawn on left to right.
    Marker(x, y, w, h, t_in, dur=0.45, rgb=BLUE_MARK, rot=0.0)  (x, y) = centre of the stroke, h = its height."""
    z = 50

    def __init__(self, x, y, w, h, t_in, dur=0.45, rgb=BLUE_MARK, rot=0.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.dur, self.rgb, self.rot = x, y, w, h, dur, rgb, rot

    def bounds(self, res):
        r = self.w / 2 + self.h + 100
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def cues(self):
        return [("marker", self.t_in, 0.7, {})] if self.sfx else []

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        p = paint(self.rgb, 0.85 * a)
        p.setBlendMode(skia.BlendMode.kMultiply)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, self.w * u, self.h), self.h * 0.15, self.h * 0.15), p)
        c.restore()


class Hurdle(Item):
    """A hurdle seen from the side: two posts standing on a ground line and a hatched bar on top (the fee: money
    lost). It springs up from the ground at t_in.  Hurdle(x, ground_y, w, h, t_in, bar=70, rgb=None)
    (x, ground_y) = middle of its foot; h = height to the TOP of the bar."""
    z = 30

    def __init__(self, x, ground_y, w, h, t_in, bar=70, rgb=None, t_out=None, z=None, sfx=True, **style):
        super().__init__(t_in, t_out, z, sfx)
        self.st = kit._style(style)
        self.x, self.gy, self.w, self.h, self.bar = x, ground_y, w, h, bar
        self.rgb = rgb if rgb is not None else self.st.ink

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w - 200, self.gy - self.h * 1.4 - 200, self.x + self.w + 200, self.gy + 200)

    def cues(self):
        return [("pop", self.t_in, 0.35, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.12)
        if a <= 0:
            return
        u = ease_out_back(ramp(t, self.t_in, 0.35), 1.6)
        h = self.h * u
        x0, x1 = self.x - self.w / 2, self.x + self.w / 2
        pw = max(8, self.w * 0.07)
        pp = paint(self.st.mute, a, stroke=pw); pp.setStrokeCap(skia.Paint.kRound_Cap)
        for xx in (x0, x1):
            c.drawLine(xx, self.gy, xx, self.gy - h, pp)
            c.drawLine(xx - self.w * 0.14, self.gy, xx + self.w * 0.14, self.gy, pp)
        if h > self.bar:
            _hatch(c, skia.Rect.MakeLTRB(x0 - pw, self.gy - h, x1 + pw, self.gy - h + self.bar), self.rgb, a,
                   spacing=max(16, self.bar * 0.32), width=max(4, self.bar * 0.07))


def _spring(u, k=3.4, w=7.5):
    """0 -> 1 with a damped swing (a balance beam settling)."""
    return 0.0 if u <= 0 else 1 - math.exp(-k * u) * math.cos(w * u)


class Balance(Item):
    """(copied from films/L018_airlines/items.py) A two-pan balance. The empty scale stands level from t_in; a labelled
    weight drops onto each pan on its cue and the beam swings (damped) to the tilt given for that moment.
    Balance(x, y, t_in, left=dict(text="+1", label="...", t=.., t_num=.., rgb=..), right=dict(...),
            tilts=(deg after the first weight, deg after the second), half=1080, drop=620)
    (x, y) = the pivot. Positive tilt = the LEFT pan goes down. The weight shows its text with "?" for digits until
    t_num. The weights are drawn the same size: the TILT carries the comparison."""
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
        return [("slide", self.t_in, 0.3, {})] + [("impact", s["t"] + 0.22, 0.3, {}) for s in self.sides] if self.sfx else []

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
        c.drawLine(self.x, self.y, self.x, self.base_y, rail)
        c.drawLine(self.x - 400, self.base_y, self.x + 400, self.base_y, rail)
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
                fall = (1 - u * u) * 420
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


# ====================================================================== written for L020 (stage 3: chapters 4 and 5)

BAR_BLUE = (46, 78, 130)           # a plain bar / area on the blueprint (money, not yet split): no accent


def _pop(t, t0, k=0.14):
    """A landing pop: 1 + k at t0, easing back to 1 over 0.45 s."""
    return 1 + k * (1 - ease_out_cubic(ramp(t, t0, 0.45))) if t >= t0 else 1.0


def _hatch_path(c, path, rgb, a, spacing=34, width=7, frame=True):
    """Diagonal white hatching inside any path (and its outline): money lost."""
    if a <= 0:
        return
    b = path.getBounds()
    c.save(); c.clipPath(path, skia.ClipOp.kIntersect, True)
    p = paint(rgb, 0.75 * a, stroke=width)
    h = b.height(); x = b.left() - h
    while x < b.right():
        c.drawLine(x, b.bottom(), x + h, b.top(), p)
        x += spacing
    c.restore()
    if frame:
        c.drawPath(path, paint(rgb, 0.9 * a, stroke=width * 1.2))


class Ticket(Item):
    """A wager ticket TYPESET FOR THIS FILM (not a facsimile: real words only; list it in photos.json recreations):
    white paper, a stub on the left behind a perforation (a dashed line and two punched notches), navy type placed
    by fractions of the ticket.
    Ticket(x, y, w, h, t_in, stub=0.22, texts=[dict(text=, t=, fx=, fy=, size=, rgb=PAPER_INK, align="left",
           pop=False, max_w=None, track=0.04, font="cond")], rules=[dict(fy=, t=, fx0=, fx1=)], rot=0.0)
    fx 0..1 across the whole ticket, fy 0..1 down (fy = the baseline; max_w a fraction of the width).
    pop=True: the text lands with a pop and an impact (a figure). at(fx, fy) -> world point (rotation applied).
    stub=0: a plain typeset sheet (no perforation), e.g. a report cover; bar=rgb: a strip along its top edge."""
    z = 12

    def __init__(self, x, y, w, h, t_in, stub=0.22, texts=(), rules=(), rot=0.0, bar=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.stub, self.rot, self.bar = x, y, w, h, stub, rot, bar
        self.texts, self.rules = [dict(d) for d in texts], [dict(d) for d in rules]

    def at(self, fx, fy):
        dx, dy = (fx - 0.5) * self.w, (fy - 0.5) * self.h
        th = math.radians(self.rot)
        return self.x + dx * math.cos(th) - dy * math.sin(th), self.y + dx * math.sin(th) + dy * math.cos(th)

    def bounds(self, res):
        r = max(self.w, self.h) * 0.75 + 300
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def cues(self):
        if not self.sfx:
            return []
        return [("pop", self.t_in, 0.6, {})] + [("impact", d["t"], 0.25, {}) for d in self.texts if d.get("pop")]

    def draw(self, c, res, t):
        s, a, lift = drop_anim(t, self.t_in)
        a *= self.fade(t)
        if a <= 0:
            return
        W, H = self.w, self.h
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot + 2.5 * lift); c.scale(s, s)
        sx, nr = -W / 2 + W * self.stub, H * 0.055
        body = skia.Path(); body.addRect(skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H))
        for sy in ((-H / 2, H / 2) if self.stub > 0 else ()):          # stub=0: a plain sheet (a report cover)
            notch = skia.Path(); notch.addCircle(sx, sy, nr)
            body = skia.Op(body, notch, skia.PathOp.kDifference_PathOp)
        off = 18 + 60 * lift
        c.save(); c.translate(off * 0.4, off); c.drawPath(body, paint((0, 0, 0), 0.5 * a, blur=24 + 46 * lift)); c.restore()
        c.drawPath(body, paint(PAPER, a))
        c.save(); c.clipPath(body, skia.ClipOp.kIntersect, True)
        paper_fill(c, res, skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), 0.25 * a, 1.0)
        c.restore()
        if self.stub > 0:
            pp = paint(PAPER_MUTE, 0.85 * a, stroke=max(5, W * 0.004))
            pp.setPathEffect(skia.DashPathEffect.Make([H * 0.028, H * 0.022], 0))
            c.drawLine(sx, -H / 2 + nr * 1.4, sx, H / 2 - nr * 1.4, pp)
        if self.bar is not None:
            c.drawRect(skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H * 0.035), paint(self.bar, a))
        for d in self.rules:
            t0 = d.get("t", self.t_in)
            ra = a * ramp(t, t0, 0.3)
            if ra > 0:
                y = (d["fy"] - 0.5) * H
                x0, x1 = (d.get("fx0", self.stub + 0.05) - 0.5) * W, (d.get("fx1", 0.95) - 0.5) * W
                c.drawLine(x0, y, x0 + (x1 - x0) * ease_out_cubic(ramp(t, t0, 0.4)), y, paint(PAPER_MUTE, 0.7 * ra, stroke=6))
        for d in self.texts:
            ta = a * ramp(t, d["t"], 0.2)
            if ta <= 0:
                continue
            x, y = (d["fx"] - 0.5) * W, (d["fy"] - 0.5) * H
            font, track = d.get("font", "cond"), d.get("track", 0.04)
            size = d["size"]
            if d.get("max_w"):
                size = min(size, kit.fit(res, d["text"], d["max_w"] * W, font, track))
            k = _pop(t, d["t"]) if d.get("pop") else 1.0
            c.save(); c.translate(x, y - size * 0.35); c.scale(k, k); c.translate(-x, -(y - size * 0.35))
            draw_text(c, res, d["text"], x, y, size, font, d.get("rgb", PAPER_INK), ta, track, d.get("align", "left"))
            c.restore()
        c.restore()


class Swarm(Item):
    """Dots that fly out of a few source points into a grid (one holder's money spread over many funds); on cue some
    are SWITCHED: the old dot shrinks away and a new one flies in from a source to the same place (a ring flashes).
    Swarm(x, y, n, cols, pitch, sources=[(x, y), ...], t_fly, spread=1.0, fly=0.55, r=None, seed=3, rgb=None,
          switches=[dict(t=.., k=14, dur=1.0)])
    (x, y) = centre of the grid; dot i leaves a random source at t_fly + spread * (its random rank) / n and lands
    `fly` seconds later. xy(i) = its slot; rect = (l, t, r, b)."""
    z = 30

    def __init__(self, x, y, n, cols, pitch, sources, t_fly, spread=1.0, fly=0.55, r=None, seed=3, rgb=None, switches=(),
                 t_out=None, z=None, sfx=True, **style):
        super().__init__(t_fly - 0.05, t_out, z, sfx)
        self.st = kit._style(style)
        self.x, self.y, self.n, self.cols, self.pitch, self.src, self.fly = x, y, n, cols, pitch, list(sources), fly
        self.t_fly, self.switches = t_fly, [dict(s) for s in switches]
        self.rows = math.ceil(n / cols)
        self.r = r or pitch * 0.32
        self.rgb = rgb if rgb is not None else self.st.ink
        w, h = (cols - 1) * pitch, (self.rows - 1) * pitch
        self.rect = (x - w / 2 - self.r, y - h / 2 - self.r, x + w / 2 + self.r, y + h / 2 + self.r)
        rng = np.random.default_rng(seed)
        self.lives = [[] for _ in range(n)]                             # per dot: [(t_start, source index), ...]
        for rank, i in enumerate(rng.permutation(n)):
            self.lives[i].append((t_fly + spread * rank / max(1, n - 1), int(rng.integers(len(self.src)))))
        for s in self.switches:
            idx = rng.choice(n, s.get("k", 12), replace=False)
            for j, i in enumerate(idx):
                ts = s["t"] + s.get("dur", 1.0) * j / max(1, len(idx) - 1)
                self.lives[i].append((ts, int(rng.integers(len(self.src)))))
        for lv in self.lives:
            lv.sort()

    def xy(self, i):
        w, h = (self.cols - 1) * self.pitch, (self.rows - 1) * self.pitch
        return self.x - w / 2 + (i % self.cols) * self.pitch, self.y - h / 2 + (i // self.cols) * self.pitch

    def bounds(self, res):
        xs = [p[0] for p in self.src] + [self.rect[0], self.rect[2]]
        ys = [p[1] for p in self.src] + [self.rect[1], self.rect[3]]
        return skia.Rect.MakeLTRB(min(xs) - 400, min(ys) - 900, max(xs) + 400, max(ys) + 400)

    def cues(self):
        if not self.sfx:
            return []
        return [("whoosh", self.t_fly, 0.35, {}), ("ticks", self.t_fly + 0.2, 0.3, {})] + [("ticks", s["t"], 0.3, {}) for s in self.switches]

    def _pos(self, i, ts, si, t):
        u = ease_in_out(ramp(t, ts, self.fly))
        (x0, y0), (x1, y1) = self.src[si], self.xy(i)
        cx, cy = (x0 + x1) / 2, min(y0, y1) - 0.22 * math.hypot(x1 - x0, y1 - y0)
        x = (1 - u) ** 2 * x0 + 2 * (1 - u) * u * cx + u * u * x1
        y = (1 - u) ** 2 * y0 + 2 * (1 - u) * u * cy + u * u * y1
        return x, y, u

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        r, rgb = self.r, self.rgb
        for i, lv in enumerate(self.lives):
            k = max((j for j, (ts, _) in enumerate(lv) if ts <= t), default=-1)
            if k < 0:
                continue
            ts, si = lv[k]
            if k > 0:                                               # the switched-out dot shrinks away at its slot
                v = ramp(t, ts, 0.28)
                if v < 1:
                    ox, oy = self.xy(i)
                    c.drawCircle(ox, oy, r * (1 - v), paint(rgb, a * (1 - v)))
            x, y, u = self._pos(i, ts, si, t)
            if u < 1:
                x2, y2, _ = self._pos(i, ts, si, t - 0.06)
                sp = paint(rgb, 0.3 * a, stroke=r * 0.9); sp.setStrokeCap(skia.Paint.kRound_Cap)
                c.drawLine(x2, y2, x, y, sp)
            c.drawCircle(x, y, r * (0.55 + 0.45 * u), paint(rgb, a))
            if k > 0 and u >= 1:                                    # a new manager: a ring flashes
                v = ramp(t, ts + self.fly, 0.45)
                if v < 1:
                    c.drawCircle(x, y, r * (1.1 + 1.3 * v), paint(rgb, a * (1 - v), stroke=max(4, r * 0.18)))


class PieCut(Item):
    """A pie = a whole (a fund's assets) that sweeps on at t_in; on cue a wedge is cut out of it and pulled away from
    the centre: kind "hatch" (white hatching: money lost to fees) or "dash" (a dashed outline: a cost with no figure).
    PieCut(x, y, r, t_in, cuts=[dict(a0=-4.5, sweep=9.0, t=.., kind="hatch", pull=170)], rgb=BAR_BLUE)
    Angles in degrees, 0 = 3 o'clock, clockwise. tip(i, f=1.0) = world point on cut i's bisector, f * r from its
    pulled apex (once landed)."""
    z = 20

    def __init__(self, x, y, r, t_in, cuts=(), rgb=BAR_BLUE, t_out=None, z=None, sfx=True, **style):
        super().__init__(t_in, t_out, z, sfx)
        self.st = kit._style(style)
        self.x, self.y, self.r, self.cuts, self.rgb = x, y, r, [dict(cu) for cu in cuts], rgb

    def _pull(self, cu, t):
        return cu.get("pull", 150) * ease_out_back(ramp(t, cu["t"], 0.5), 1.3)

    def tip(self, i, f=1.0, t=1e9):
        cu = self.cuts[i]; mid = math.radians(cu["a0"] + cu["sweep"] / 2)
        d = self._pull(cu, t) + f * self.r
        return self.x + math.cos(mid) * d, self.y + math.sin(mid) * d

    def _wedge(self, cu, dx=0.0, dy=0.0):
        o = skia.Rect.MakeLTRB(self.x - self.r + dx, self.y - self.r + dy, self.x + self.r + dx, self.y + self.r + dy)
        p = skia.Path(); p.moveTo(self.x + dx, self.y + dy); p.arcTo(o, cu["a0"], cu["sweep"], False); p.close()
        return p

    def bounds(self, res):
        R = self.r + max([cu.get("pull", 150) for cu in self.cuts] + [0]) * 1.4 + 300
        return skia.Rect.MakeLTRB(self.x - R, self.y - R, self.x + R, self.y + R)

    def cues(self):
        if not self.sfx:
            return []
        return [("whoosh", self.t_in, 0.3, {})] + [("snip" if cu.get("kind") == "hatch" else "pencil", cu["t"], 0.5, {}) for cu in self.cuts]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.25)
        if a <= 0:
            return
        ink = self.st.ink
        u = ease_out_cubic(ramp(t, self.t_in, 0.7))
        o = skia.Rect.MakeLTRB(self.x - self.r, self.y - self.r, self.x + self.r, self.y + self.r)
        body = skia.Path()
        if u < 0.999:
            body.moveTo(self.x, self.y); body.arcTo(o, -90, max(0.5, 360.0 * u), False); body.close()
        else:
            body.addCircle(self.x, self.y, self.r)                     # whole: no seam at 12 o'clock
        for cu in self.cuts:
            if t >= cu["t"]:
                body = skia.Op(body, self._wedge(cu), skia.PathOp.kDifference_PathOp)
        c.drawPath(body, paint(self.rgb, a))
        c.drawPath(body, paint(ink, 0.85 * a, stroke=10))
        for cu in self.cuts:
            if t < cu["t"]:
                continue
            mid = math.radians(cu["a0"] + cu["sweep"] / 2)
            p = self._pull(cu, t)
            w = self._wedge(cu, math.cos(mid) * p, math.sin(mid) * p)
            h = ramp(t, cu["t"] + 0.1, 0.35)
            if cu.get("kind", "hatch") == "hatch":
                c.drawPath(w, paint(self.rgb, a * (1 - h)))
                c.drawPath(w, paint((0, 0, 0), 0.25 * a * h, blur=30))
                _hatch_path(c, w, ink, a * max(h, 0.15), spacing=cu.get("spacing", 30), width=cu.get("width", 7))
            else:
                dp = paint(ink, 0.9 * a * max(h, 0.2), stroke=9)
                dp.setPathEffect(skia.DashPathEffect.Make([26, 18], 0))
                c.drawPath(w, dp)


class LaneBar(Item):
    """One runner's result as a bar along its lane: the runner dot waits at x0 from t_in, then the bar grows `length`
    on cue (t, dur) with the dot riding its head; `text` appears beside the dot, with a pop, only once the bar has
    landed (no passing figures). LaneBar(x0, y, length, t, dur=0.6, h=64, r=None, rgb=None, text="", text_size=120,
    text_rgb=None, t_in=None). head_x() = x of the dot once landed."""
    z = 30

    def __init__(self, x0, y, length, t, dur=0.6, h=64, r=None, rgb=None, text="", text_size=120, text_rgb=None, t_in=None,
                 t_out=None, z=None, sfx=True, **style):
        super().__init__(t - 0.3 if t_in is None else t_in, t_out, z, sfx)
        self.st = kit._style(style)
        self.x0, self.y, self.len, self.t, self.dur, self.h = x0, y, length, t, dur, h
        self.r = r or h * 0.85
        self.rgb = rgb if rgb is not None else self.st.ink
        self.text, self.ts = text, text_size
        self.trgb = text_rgb if text_rgb is not None else self.rgb

    def head_x(self):
        return self.x0 + self.len

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - self.r - 200, self.y - self.ts - 200, self.x0 + self.len + self.r + self.ts * 6, self.y + self.ts + 200)

    def cues(self):
        return [("whoosh" if self.dur >= 0.5 else "pop", self.t, 0.35, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.25)
        if a <= 0:
            return
        u = ease_out_cubic(ramp(t, self.t, self.dur))
        xe = self.x0 + self.len * u
        green = self.rgb == self.st.accent
        if u > 0:
            rect = skia.Rect.MakeLTRB(self.x0, self.y - self.h / 2, max(self.x0 + 2, xe), self.y + self.h / 2)
            if green:
                kit._glow_rect(c, rect, self.rgb, a, self.st)
            c.drawRRect(skia.RRect.MakeRectXY(rect, self.h / 2, self.h / 2), paint(self.rgb, 0.9 * a))
        if green:
            c.drawCircle(xe, self.y, self.r * 1.6, paint(self.rgb, 0.28 * a * self.st.glow, blur=self.r * 0.9))
        c.drawCircle(xe, self.y, self.r, paint(self.rgb, a))
        if self.text and u >= 0.999:
            ta = a * ramp(t, self.t + self.dur, 0.15)
            k = _pop(t, self.t + self.dur)
            tx = xe + self.r + 40
            c.save(); c.translate(tx, self.y); c.scale(k, k); c.translate(-tx, -self.y)
            kit.put(c, res, self.text, tx, self.y + self.ts * 0.36, self.ts, self.trgb, ta, "cond", 0.03, "left", None, self.st.shadow)
            c.restore()


class Chequer(Item):
    """A finish line seen from above: a vertical strip of alternating white squares, two squares wide, that draws down
    from the top on cue.  Chequer(x, y0, y1, t_in, w=70, dur=0.5, rgb=None)"""
    z = 18

    def __init__(self, x, y0, y1, t_in, w=70, dur=0.5, rgb=None, alpha=0.9, t_out=None, z=None, sfx=False, **style):
        super().__init__(t_in, t_out, z, sfx)
        self.st = kit._style(style)
        self.x, self.y0, self.y1, self.w, self.dur, self.alpha = x, y0, y1, w, dur, alpha
        self.rgb = rgb if rgb is not None else self.st.ink

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w * 2 - 200, self.y0 - 200, self.x + self.w * 2 + 200, self.y1 + 200)

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t) * self.alpha
        if u <= 0 or a <= 0:
            return
        s = self.w / 2
        n = int((self.y1 - self.y0) / s)
        p = paint(self.rgb, a)
        for k in range(int(n * u)):
            for col in range(2):
                if (k + col) % 2 == 0:
                    c.drawRect(skia.Rect.MakeXYWH(self.x - s + col * s, self.y0 + k * s, s, s), p)
        c.drawRect(skia.Rect.MakeLTRB(self.x - s, self.y0, self.x + s, self.y0 + (self.y1 - self.y0) * u), paint(self.rgb, 0.8 * a, stroke=4))


class FlipCoin(Item):
    """A coin flip: a white coin pops in at t_in, hops and spins (its width swings, face and back alternate) until
    t_land, then rests showing `face` (e.g. "½").  FlipCoin(x, y, r, t_in, t_land, face="½", spins=3, rgb=None)"""
    z = 40

    def __init__(self, x, y, r, t_in, t_land, face="½", spins=3, rgb=None, ink=PAPER_INK, t_out=None, z=None, sfx=True, **style):
        super().__init__(t_in, t_out, z, sfx)
        self.st = kit._style(style)
        self.x, self.y, self.r, self.t_land, self.face, self.spins, self.ink = x, y, r, t_land, face, spins, ink
        self.rgb = rgb if rgb is not None else self.st.ink

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.r - 300, self.y - self.r * 3 - 300, self.x + self.r + 300, self.y + self.r + 300)

    def cues(self):
        return [("shimmer", self.t_in, 0.3, {}), ("tick", self.t_land, 0.5, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.15)
        if a <= 0:
            return
        dur = max(0.05, self.t_land - self.t_in)
        u = ramp(t, self.t_in, dur)
        ph = math.pi * self.spins * 2 * ease_out_cubic(u)
        sx = math.cos(ph) if u < 1 else 1.0
        hop = self.r * 1.6 * math.sin(math.pi * u) if u < 1 else 0.0
        land = ramp(t, self.t_land, 0.3)
        sq = 1 - 0.08 * math.sin(math.pi * land) if t >= self.t_land else 1.0
        y = self.y - hop
        c.drawOval(skia.Rect.MakeLTRB(self.x - self.r * (1 - 0.3 * hop / (self.r * 1.6 + 1e-6)), self.y + self.r * 0.85,
                                      self.x + self.r * (1 - 0.3 * hop / (self.r * 1.6 + 1e-6)), self.y + self.r * 1.05),
                   paint((0, 0, 0), 0.35 * a, blur=18))
        c.save(); c.translate(self.x, y); c.scale(max(0.06, abs(sx)), sq)
        c.drawCircle(0, 0, self.r, paint(self.rgb if sx >= 0 else (200, 210, 226), a))
        c.drawCircle(0, 0, self.r * 0.82, paint(PAPER_MUTE, 0.6 * a, stroke=max(4, self.r * 0.06)))
        if sx >= 0:
            draw_text(c, res, self.face, 0, self.r * 0.36, self.r * 1.0, "cond", self.ink, a, 0.0, "center")
        c.restore()


class LuckRace(Race):
    """A Race (one dot = one fund) whose dots AHEAD of the pacer at the end each get a small white die from t_dice
    (ahead partly by chance), and whose dots in `marks` get a white ring from t_mark (e.g. last year's leaders, seen
    again in next year's race). Same arguments as Race, plus t_dice=None, marks=(), t_mark=None.
    ahead() -> indices of the dots that end ahead. retarget(ahead_idx): make exactly these dots end ahead (keeps lanes)."""

    def __init__(self, *a, t_dice=None, marks=(), t_mark=None, **k):
        super().__init__(*a, **k)
        self.t_dice, self.marks, self.t_mark = t_dice, list(marks), t_mark

    def ahead(self):
        return [int(i) for i in np.where(~self.isb)[0]]

    def retarget(self, ahead_idx, seed=5):
        rng = np.random.default_rng(seed)
        ahead_idx = set(int(i) for i in ahead_idx)
        for i in range(self.n):
            if i in ahead_idx:
                self.f[i] = rng.uniform(self.pace + 0.05, min(0.97, self.pace + 0.24)); self.isb[i] = False
            else:
                self.f[i] = rng.uniform(0.16, self.pace - 0.05); self.isb[i] = True
        self.behind = int(self.isb.sum())

    def _die(self, c, x, y, s, pips, a):
        rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - s / 2, y - s / 2, s, s), s * 0.2, s * 0.2)
        c.drawRRect(rr, paint((0, 0, 0), 0.3 * a, blur=s * 0.2))
        c.drawRRect(rr, paint(PAPER, a))
        d, pr = s * 0.27, s * 0.1
        spots = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, -1), (-1, 1), (1, 1)],
                 5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)], 6: [(-1, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (1, 1)]}[pips]
        for px, py in spots:
            c.drawCircle(x + px * d, y + py * d, pr, paint(PAPER_INK, a))

    def draw(self, c, res, t):
        super().draw(c, res, t)
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        xs = self._xs(t)
        if self.t_mark is not None:
            ma = a * ramp(t, self.t_mark, 0.3)
            if ma > 0:
                for i in self.marks:
                    x, y = xs[i], self.lane_y(self.lane[i]) + self.jy[i]
                    c.drawCircle(x, y, self.r * 1.75, paint(self.st.ink, ma, stroke=max(5, self.r * 0.2)))
        if self.t_dice is not None:
            for j, i in enumerate(self.ahead()):
                u = ramp(t, self.t_dice + 0.08 * j, 0.25)
                if u <= 0:
                    continue
                x, y = xs[i], self.lane_y(self.lane[i]) + self.jy[i]
                s = self.r * 2.1 * ease_out_back(u, 1.8)
                sy = -1.45 if j % 2 == 0 else 1.45                       # alternate above / below: neighbours' dice do not stack
                self._die(c, x + self.r * 1.55, y + sy * self.r, s, 1 + (i * 7 + j) % 6, a * min(1.0, u * 2))


class Register(ListSheet):
    """The list as a register of funds (ListSheet rows) whose rows are struck through one by one, in random order, from
    t0 over `dur`, until a fraction `frac` of the rows is struck (a fractional last row is struck part of its width):
    funds that closed or merged away. Struck rows fade. Same arguments as ListSheet, plus strike=(t0, dur, frac, seed).
    row_xy(i) -> world centre of row i (rotation applied)."""

    def __init__(self, x, y, w, h, t_in, strike=None, **k):
        super().__init__(x, y, w, h, t_in, **k)
        self.strike = strike
        if strike is not None:
            t0, dur, frac, seed = strike
            order = np.random.default_rng(seed).permutation(self.nrows)
            m = frac * self.nrows
            self.struck = []                                             # (row, t, part of the width)
            for j in range(math.ceil(m)):
                self.struck.append((int(order[j]), t0 + dur * j / max(1.0, m - 1), min(1.0, m - j)))

    def _local(self, i):
        lx = -self.w / 2 + self.pad
        cw = (self.w - 2 * self.pad) / self.cols
        col, k = i // self.per, i % self.per
        return lx + col * cw, self.top_rows + (k + 0.5) * self.lead, cw

    def row_xy(self, i):
        x0, y, cw = self._local(i)
        th = math.radians(self.rot)
        dx, dy = x0 + cw * 0.45, y
        return self.x + dx * math.cos(th) - dy * math.sin(th), self.y + dx * math.sin(th) + dy * math.cos(th)

    def cues(self):
        out = super().cues()
        if self.sfx and self.strike is not None:
            out.append(("pencil", self.strike[0], 0.4, {"dur": round(max(0.3, self.strike[1]), 2)}))
        return out

    def draw(self, c, res, t):
        super().draw(c, res, t)
        if self.strike is None:
            return
        s, a, lift = drop_anim(t, self.t_in)
        a *= self.fade(t)
        if a <= 0:
            return
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot + 2.5 * lift); c.scale(s, s)
        for row, ts, part in self.struck:
            u = ease_out_cubic(ramp(t, ts, 0.18))
            if u <= 0:
                continue
            x0, y, cw = self._local(row)
            wd = cw * 0.86 * part
            c.drawRect(skia.Rect.MakeXYWH(x0 - 6, y - self.lead * 0.42, wd + 12, self.lead * 0.84), paint(PAPER, 0.55 * a * u))
            p = paint(PAPER_INK, 0.9 * a, stroke=max(4, self.lead * 0.12)); p.setStrokeCap(skia.Paint.kRound_Cap)
            c.drawLine(x0 - 4, y, x0 - 4 + (wd + 8) * u, y, p)
        c.restore()


class DotsAt(Dots):
    """Dots (same states and steps) at the given points instead of a grid: a field of any shape (e.g. a funnel).
    DotsAt(pts=[(x, y), ...], t_in, r=20, appear=0.6, state="on", steps=[...])   they appear in the order given."""

    def __init__(self, pts, t_in, r=20, **k):
        super().__init__(0.0, 0.0, len(pts), 1, 1.0, t_in, r=r, **k)
        self.pts = [tuple(p) for p in pts]
        xs = [p[0] for p in self.pts]; ys = [p[1] for p in self.pts]
        self.rect = (min(xs) - r, min(ys) - r, max(xs) + r, max(ys) + r)

    def xy(self, i):
        return self.pts[i]


# ====================================================================== written for L020 (stage 4: chapter 6 and the finale)

class Caution(Item):
    """A warning sign drawn on the plan: an outlined triangle (rounded corners, a faint fill) with a numeral inside:
    one of the index fund's catches.  Caution(x, y, size, num, t_in, rgb=None)   (x, y) = centre, size = its height."""
    z = 40

    def __init__(self, x, y, size, num, t_in, rgb=None, t_out=None, z=None, sfx=True, **style):
        super().__init__(t_in, t_out, z, sfx)
        self.st = kit._style(style)
        self.x, self.y, self.size, self.num = x, y, size, str(num)
        self.rgb = rgb if rgb is not None else self.st.ink

    def bounds(self, res):
        r = self.size * 0.9
        return skia.Rect.MakeLTRB(self.x - r - 100, self.y - r - 100, self.x + r + 100, self.y + r + 100)

    def cues(self):
        return [("pop", self.t_in, 0.5, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.15)
        if a <= 0:
            return
        k = 0.55 + 0.45 * ease_out_back(ramp(t, self.t_in, 0.4), 1.8)
        h = self.size
        w = h * 1.16
        p = skia.Path()
        p.moveTo(0, -h / 2); p.lineTo(w / 2, h / 2); p.lineTo(-w / 2, h / 2); p.close()
        c.save(); c.translate(self.x, self.y); c.scale(k, k)
        c.drawPath(p, paint(self.st.panel, 0.85 * a))
        sp = paint(self.rgb, a, stroke=h * 0.075); sp.setStrokeJoin(skia.Paint.kRound_Join)
        sp.setPathEffect(skia.CornerPathEffect.Make(h * 0.09))
        c.drawPath(p, sp)
        draw_text(c, res, self.num, 0, h / 2 - h * 0.13, h * 0.58, "cond", self.rgb, a, 0.0, "center")
        c.restore()


class PriceTag(Item):
    """A paper price tag on a string (a luggage-tag shape: a pointed end with a punched hole) hanging from an anchor
    point (e.g. a row of the list); it drops on and swings a little. swell=(t, k): on cue it grows k times (about its
    hole): a price that looks too high.  PriceTag(anchor, x, y, w, h, t_in, text="$", size=None, rot=0.0, swell=None)
    (x, y) = the hole; the tag body runs to the right of it."""
    z = 24

    def __init__(self, anchor, x, y, w, h, t_in, text="$", size=None, rot=0.0, swell=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.anchor, self.x, self.y, self.w, self.h, self.text, self.rot, self.swell = anchor, x, y, w, h, text, rot, swell
        self.size = size or h * 0.62

    def scale(self, t):
        if not self.swell:
            return 1.0
        ts, k = self.swell
        return 1 + (k - 1) * ease_out_back(ramp(t, ts, 0.45), 1.5)

    def bounds(self, res):
        k = self.swell[1] if self.swell else 1.0
        r = self.w * k + 300
        ax, ay = self.anchor
        return skia.Rect.MakeLTRB(min(ax, self.x - 200) - 100, self.y - r, self.x + r, self.y + r)

    def cues(self):
        if not self.sfx:
            return []
        out = [("pop", self.t_in, 0.35, {})]
        if self.swell:
            out.append(("pop", self.swell[0], 0.55, {}))
        return out

    def draw(self, c, res, t):
        s, a, lift = drop_anim(t, self.t_in, 0.4)
        a *= self.fade(t)
        if a <= 0:
            return
        ax, ay = self.anchor
        sw = 3.0 * math.sin(max(0.0, t - self.t_in) * 4.2) * math.exp(-max(0.0, t - self.t_in) * 1.6)
        sp = paint(PAPER, 0.75 * a, stroke=7); sp.setStrokeCap(skia.Paint.kRound_Cap)
        mid = ((ax + self.x) / 2, (ay + self.y) / 2 + 40)
        path = skia.Path(); path.moveTo(ax, ay); path.quadTo(mid[0], mid[1], self.x, self.y)
        c.drawPath(path, sp)
        c.drawCircle(ax, ay, 12, paint(PAPER, a))
        k = self.scale(t) * s
        W, H = self.w, self.h
        n = H * 0.42
        body = skia.Path()
        body.moveTo(-H * 0.18, 0); body.lineTo(n - H * 0.18, -H / 2); body.lineTo(W, -H / 2); body.lineTo(W, H / 2)
        body.lineTo(n - H * 0.18, H / 2); body.close()
        hole = skia.Path(); hole.addCircle(0, 0, H * 0.085)
        body = skia.Op(body, hole, skia.PathOp.kDifference_PathOp)
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot + sw + 3 * lift); c.scale(k, k)
        c.save(); c.translate(10 + 30 * lift, 14 + 40 * lift); c.drawPath(body, paint((0, 0, 0), 0.45 * a, blur=16 + 30 * lift)); c.restore()
        c.drawPath(body, paint(PAPER, a))
        c.drawPath(body, paint(PAPER_MUTE, 0.6 * a, stroke=4))
        size = min(self.size, kit.fit(res, self.text, W - n - H * 0.1, "cond", 0.03))
        draw_text(c, res, self.text, (n + W) / 2 - H * 0.06, size * 0.36, size, "cond", PAPER_INK, a, 0.03, "center")
        c.restore()


class DropBar(Item):
    """A bar standing on a base line (a fund's value; green by default) that loses its top `frac` on cue: the fill falls
    (and settles with a small bounce) and the part lost stays as a dashed outline. rider=r puts a runner dot (the
    pacer) on its top, falling with it.  DropBar(x, base, w, h, t_in, frac=0.37, t_drop=None, dur=0.45, rgb=None,
    rider=0)  top(t) = y of the fill's top; lost_mid() = centre of the dashed part."""
    z = 26

    def __init__(self, x, base, w, h, t_in, frac=0.37, t_drop=None, dur=0.45, rgb=None, rider=0, t_out=None, z=None, sfx=True,
                 **style):
        super().__init__(t_in, t_out, z, sfx)
        self.st = kit._style(style)
        self.x, self.base, self.w, self.h, self.frac, self.t_drop, self.dur, self.rider = x, base, w, h, frac, t_drop, dur, rider
        self.rgb = rgb if rgb is not None else self.st.accent

    def _hfill(self, t):
        h = self.h * ease_out_cubic(ramp(t, self.t_in, 0.6))
        if self.t_drop is None or t < self.t_drop:
            return h
        u = ramp(t, self.t_drop, self.dur)
        fall = u * u                                                     # accelerates down ...
        bounce = 0.05 * math.sin(math.pi * ramp(t, self.t_drop + self.dur, 0.35)) * (1 - ramp(t, self.t_drop + self.dur, 0.35))
        return self.h * (1 - self.frac * fall) + self.h * self.frac * bounce

    def top(self, t):
        return self.base - self._hfill(t)

    def lost_mid(self):
        return self.x, self.base - self.h * (1 - self.frac / 2)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w - 300, self.base - self.h - self.rider * 3 - 300, self.x + self.w + 300, self.base + 300)

    def cues(self):
        if not self.sfx:
            return []
        return [("drop", self.t_drop, 0.7, {})] if self.t_drop is not None else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.2)
        if a <= 0:
            return
        x0, x1 = self.x - self.w / 2, self.x + self.w / 2
        if self.t_drop is not None and t >= self.t_drop:
            da = a * ramp(t, self.t_drop, 0.25)
            pp = paint(self.st.ink, 0.8 * da, stroke=10)
            pp.setPathEffect(skia.DashPathEffect.Make([34, 24], 0))
            c.drawRect(skia.Rect.MakeLTRB(x0, self.base - self.h, x1, self.base - self.h * (1 - self.frac)), pp)
        hf = self._hfill(t)
        rect = skia.Rect.MakeLTRB(x0, self.base - hf, x1, self.base)
        kit._glow_rect(c, rect, self.rgb, a, self.st)
        c.drawRect(rect, paint(self.rgb, 0.92 * a))
        if self.rider:
            r = self.rider
            cy = self.base - hf - r - 6
            c.drawCircle(self.x, cy, r * 1.6, paint(self.st.accent, 0.28 * a * self.st.glow, blur=r * 0.9))
            c.drawCircle(self.x, cy, r, paint(self.st.accent, a))
            c.drawCircle(self.x, cy, r, paint(kit.NAVY, 0.5 * a, stroke=6))


class PhotoFinish(Item):
    """A finish seen as a photo-finish strip (an illustration): a dark frame with time marks along its top edge and a
    white finish line; a green runner dot runs in from the left and stops `gap` px short of the line (it never
    crosses); from t_gap the gap fills with white hatching (the fee).
    PhotoFinish(x, y, w, h, t_in, t_run, t_stop, line=0.70, r=90, gap=90, t_gap=None)  line_x(), dot_x()"""
    z = 20

    def __init__(self, x, y, w, h, t_in, t_run, t_stop, line=0.70, r=90, gap=90, t_gap=None, t_out=None, z=None, sfx=True, **style):
        super().__init__(t_in, t_out, z, sfx)
        self.st = kit._style(style)
        self.x, self.y, self.w, self.h, self.t_run, self.t_stop, self.line, self.r, self.gap, self.t_gap = \
            x, y, w, h, t_run, t_stop, line, r, gap, t_gap

    def line_x(self):
        return self.x - self.w / 2 + self.w * self.line

    def dot_x(self, t=1e9):
        x_end = self.line_x() - self.gap - self.r
        x_start = self.x - self.w / 2 - self.r * 2
        return x_start + (x_end - x_start) * ease_out_cubic(ramp(t, self.t_run, self.t_stop - self.t_run))

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w / 2 - 300, self.y - self.h / 2 - 300, self.x + self.w / 2 + 300, self.y + self.h / 2 + 300)

    def cues(self):
        if not self.sfx:
            return []
        out = [("whoosh", self.t_run, 0.35, {})]
        if self.t_gap is not None:
            out.append(("pencil", self.t_gap, 0.4, {"dur": 0.35}))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.25)
        if a <= 0:
            return
        W, H = self.w, self.h
        l, tp = self.x - W / 2, self.y - H / 2
        rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(l, tp, W, H), 22, 22)
        c.save(); c.translate(0, 24); c.drawRRect(rr, paint((0, 0, 0), 0.3 * a, blur=36)); c.restore()
        c.drawRRect(rr, paint(self.st.panel, 0.95 * a))
        c.drawRRect(rr, paint(self.st.mute, 0.8 * a, stroke=10))
        tk = paint(self.st.mute, 0.7 * a, stroke=6)
        n = 24
        for i in range(1, n):
            x = l + W * i / n
            c.drawLine(x, tp + 14, x, tp + (60 if i % 4 == 0 else 34), tk)
            c.drawLine(x, tp + H - 14, x, tp + H - (60 if i % 4 == 0 else 34), tk)
        lx = self.line_x()
        c.save(); c.clipRRect(rr, skia.ClipOp.kIntersect, True)
        c.drawLine(lx, tp + 70, lx, tp + H - 70, paint(self.st.ink, 0.95 * a, stroke=16))
        x = self.dot_x(t)
        v = x - self.dot_x(t - 0.1)
        if v > 4:
            st = min(v * 2.2, self.r * 5)
            sp = paint(self.st.accent, 0.35 * a, stroke=self.r * 1.3); sp.setStrokeCap(skia.Paint.kRound_Cap)
            c.drawLine(x - st, self.y, x, self.y, sp)
        c.drawCircle(x, self.y, self.r * 1.6, paint(self.st.accent, 0.28 * a * self.st.glow, blur=self.r * 0.9))
        c.drawCircle(x, self.y, self.r, paint(self.st.accent, a))
        if self.t_gap is not None:
            ga = a * ramp(t, self.t_gap, 0.3)
            if ga > 0:
                _hatch(c, skia.Rect.MakeLTRB(x + self.r + 8, self.y - self.r * 1.15, lx - 10, self.y + self.r * 1.15), self.st.ink, ga,
                       spacing=22, width=6, frame=False)
        c.restore()


class YearGrid(Item):
    """Funds (rows) by years (columns), an ILLUSTRATION: a cell lights WHITE when that fund beat the index that year;
    the others stay faint outlines (trailed). streaks=[(row, t)]: a white ring is drawn round a whole row (a fund that
    beat it every year). curtain=(t0, dur): an opaque dashed screen slides over every cell from the left, a "?" on each
    row (who will it be, in advance?); t_lift: it slides away again.
    YearGrid(x, y, rows, cols, cell, gap, t_in, wins=[(row, col, t)], streaks=[], curtain=None, t_lift=None)  cell_xy(r, c)"""
    z = 24

    def __init__(self, x, y, rows, cols, cell, gap, t_in, wins=(), streaks=(), curtain=None, t_lift=None, t_out=None, z=None, sfx=True,
                 **style):
        super().__init__(t_in, t_out, z, sfx)
        self.st = kit._style(style)
        self.x, self.y, self.rows, self.cols, self.cell, self.gap = x, y, rows, cols, cell, gap
        self.wins = {(r_, c_): t_ for r_, c_, t_ in wins}
        self.streaks, self.curtain, self.t_lift = list(streaks), curtain, t_lift
        self.W = cols * cell + (cols - 1) * gap
        self.H = rows * cell + (rows - 1) * gap

    def cell_xy(self, r, c):
        return (self.x - self.W / 2 + c * (self.cell + self.gap) + self.cell / 2,
                self.y - self.H / 2 + r * (self.cell + self.gap) + self.cell / 2)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.W / 2 - 300, self.y - self.H / 2 - 300, self.x + self.W / 2 + 300, self.y + self.H / 2 + 300)

    def cues(self):
        if not self.sfx:
            return []
        out = [("pop", self.t_in, 0.35, {})]
        if self.wins:
            out.append(("ticks", min(self.wins.values()), 0.4, {}))
        out += [("pencil", t_, 0.45, {"dur": 0.4}) for _, t_ in self.streaks[:1]]
        if self.curtain:
            out.append(("slide", self.curtain[0], 0.5, {}))
        if self.t_lift is not None:
            out.append(("slide", self.t_lift, 0.4, {}))
        return out

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        cs, rad = self.cell, self.cell * 0.16
        for r in range(self.rows):
            for col in range(self.cols):
                ap = a * ramp(t, self.t_in + 0.04 * (r + col), 0.2)
                if ap <= 0:
                    continue
                cx, cy = self.cell_xy(r, col)
                rect = skia.Rect.MakeXYWH(cx - cs / 2, cy - cs / 2, cs, cs)
                tw = self.wins.get((r, col))
                u = ramp(t, tw, 0.18) if tw is not None else 0.0
                c.drawRRect(skia.RRect.MakeRectXY(rect, rad, rad), paint(self.st.mute, 0.55 * ap * (1 - u), stroke=6))
                if u > 0:
                    k = 1 + 0.18 * (1 - ease_out_cubic(ramp(t, tw, 0.35)))
                    rr = skia.Rect.MakeXYWH(cx - cs * k / 2, cy - cs * k / 2, cs * k, cs * k)
                    c.drawRRect(skia.RRect.MakeRectXY(rr, rad, rad), paint(self.st.ink, ap * u))
        for r, ts in self.streaks:
            u = ease_out_cubic(ramp(t, ts, 0.45))
            if u <= 0:
                continue
            x0 = self.x - self.W / 2 - 34
            _, cy = self.cell_xy(r, 0)
            rect = skia.Rect.MakeLTRB(x0, cy - self.cell / 2 - 26, x0 + (self.W + 68) * u, cy + self.cell / 2 + 26)
            c.drawRRect(skia.RRect.MakeRectXY(rect, 40, 40), paint(self.st.ink, 0.95 * a, stroke=12))
        if self.curtain:
            t0, dur = self.curtain
            u = ease_in_out(ramp(t, t0, dur))
            v = ease_in_out(ramp(t, self.t_lift, 0.6)) if self.t_lift is not None else 0.0
            if u > 0 and v < 1:
                L, T = self.x - self.W / 2 - 40, self.y - self.H / 2 - 24
                R, B = self.x + self.W / 2 + 40, self.y + self.H / 2 + 24
                xr = L + (R - L) * u
                xl = L + (R - L) * v
                rect = skia.Rect.MakeLTRB(xl, T, xr, B)
                c.drawRect(rect, paint(self.st.panel, 0.98 * a))
                pp = paint(self.st.ink, 0.85 * a, stroke=10); pp.setPathEffect(skia.DashPathEffect.Make([30, 22], 0))
                c.drawRect(rect, pp)
                c.save(); c.clipRect(rect)
                for r in range(self.rows):
                    _, cy = self.cell_xy(r, 0)
                    qx = self.x - self.W / 2 + self.cell / 2
                    draw_text(c, res, "?", qx, cy + self.cell * 0.30, self.cell * 0.8, "cond", self.st.mute, a, 0.0, "center")
                c.restore()


class PlanCard(Item):
    """A white card of numbered rules (the principles): a title, then rows; each row is a numeral in a navy ring and a
    word that types on at its cue (until then a dashed grey line waits); when a row lights its ring fills green and a
    green tick is drawn at the row's end.
    PlanCard(x, y, w, h, t_in, title="", t_title=None, rows=[dict(num="1", text="COSTS", t=..)], rot=0.0)  row_xy(i)"""
    z = 14

    def __init__(self, x, y, w, h, t_in, title="", t_title=None, rows=(), rot=0.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.title, self.rot = x, y, w, h, title, rot
        self.t_title = t_in + 0.1 if t_title is None else t_title
        self.rows = [dict(d) for d in rows]
        self.pad = w * 0.08
        self.top = -h / 2 + h * 0.215
        self.lead = (h / 2 - h * 0.05 - self.top) / max(1, len(self.rows))

    def _row(self, i):
        return -self.w / 2 + self.pad, self.top + (i + 0.5) * self.lead

    def row_xy(self, i):
        lx, y = self._row(i)
        dx, dy = 0.0, y
        th = math.radians(self.rot)
        return self.x + dx * math.cos(th) - dy * math.sin(th), self.y + dx * math.sin(th) + dy * math.cos(th)

    def bounds(self, res):
        r = max(self.w, self.h) * 0.75 + 300
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def cues(self):
        if not self.sfx:
            return []
        return [("pop", self.t_in, 0.6, {})] + [("pencil", d["t"] + 0.25, 0.35, {"dur": 0.3}) for d in self.rows]

    def draw(self, c, res, t):
        s, a, lift = drop_anim(t, self.t_in)
        a *= self.fade(t)
        if a <= 0:
            return
        W, H = self.w, self.h
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot + 2.5 * lift); c.scale(s, s)
        off = 18 + 60 * lift
        c.drawRect(skia.Rect.MakeXYWH(-W / 2 + off * 0.4, -H / 2 + off, W, H), paint((0, 0, 0), 0.5 * a, blur=24 + 46 * lift))
        c.drawRect(skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), paint(PAPER, a))
        paper_fill(c, res, skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), 0.25 * a, 1.0)
        lx, wd = -W / 2 + self.pad, W - 2 * self.pad
        ta = a * ramp(t, self.t_title, 0.2)
        ts = H * 0.095
        if self.title and ta > 0:
            k = _pop(t, self.t_title, 0.08)
            size = min(ts, kit.fit(res, self.title, wd, "cond", 0.06))
            c.save(); c.translate(lx, -H / 2 + H * 0.135); c.scale(k, k)
            draw_text(c, res, self.title, 0, 0, size, "cond", PAPER_INK, ta, 0.06, "left")
            c.restore()
        c.drawLine(lx, -H / 2 + H * 0.17, W / 2 - self.pad, -H / 2 + H * 0.17, paint(PAPER_MUTE, 0.7 * a, stroke=6))
        rr = self.lead * 0.30
        for i, d in enumerate(self.rows):
            _, y = self._row(i)
            cx = lx + rr
            u = ramp(t, d["t"], 0.25)
            if u > 0:
                c.drawCircle(cx, y, rr * (1 + 0.15 * (1 - ease_out_cubic(ramp(t, d["t"], 0.4)))), paint(GREEN, a * u))
            c.drawCircle(cx, y, rr, paint(PAPER_INK, a * (1 - u) + 0.0, stroke=max(6, rr * 0.12)))
            ns = rr * 1.25
            num_rgb = tuple(int(p + (w - p) * u) for p, w in zip(PAPER_INK, (255, 255, 255)))
            draw_text(c, res, d["num"], cx, y + ns * 0.36, ns, "cond", num_rgb, a, 0.0, "center")
            tx = cx + rr + self.lead * 0.28
            avail = W / 2 - self.pad - tx - self.lead * 0.55
            if u <= 0:
                pp = paint(PAPER_MUTE, 0.6 * a, stroke=6); pp.setPathEffect(skia.DashPathEffect.Make([22, 16], 0))
                c.drawLine(tx, y + rr * 0.55, tx + avail, y + rr * 0.55, pp)
            else:
                size = min(self.lead * 0.46, kit.fit(res, d["text"], avail, "cond", 0.04))
                nch = math.ceil(len(d["text"]) * ease_out_cubic(ramp(t, d["t"], 0.35)))         # types on
                draw_text(c, res, d["text"], tx, y + size * 0.36, size, "cond", PAPER_INK, a, 0.04, "left", nch)
                tk = ramp(t, d["t"] + 0.25, 0.3)
                if tk > 0:
                    sz = self.lead * 0.2
                    kx = W / 2 - self.pad - sz
                    p = skia.Path(); p.moveTo(kx - sz * 0.9, y); p.lineTo(kx - sz * 0.25, y + sz * 0.6); p.lineTo(kx + sz, y - sz * 0.75)
                    pk = paint(GREEN_INK, a * tk, stroke=max(8, sz * 0.3)); pk.setStrokeCap(skia.Paint.kRound_Cap)
                    pk.setStrokeJoin(skia.Paint.kRound_Join)
                    c.drawPath(partial_path(p, ease_out_cubic(tk)) if tk < 1 else p, pk)
        c.restore()


class FinalField(Item):
    """The finale's race at stadium scale: n runner dots (one dot = one fund in 100) run the whole straight in the free
    strips of the lanes (above and below the stations), racing a GREEN PACER: a line across every lane and a dot in
    front of the stand, at an even pace from xs to xf. At t1 the pacer stands on the finish line with `behind` dots
    behind it (they dim from t_dim) and the rest just past it. Before t0 the dots wait in short queues behind xs.
    FinalField(xs, xf, strips=[y, ...], t0, t1, n=100, behind=93, r=150, jit=60, seed=5, t_dim=None, pacer_y=..,
               line=(y0, y1), behind_x=(xa, xb), ahead_x=(xa, xb), t_in=None)"""
    z = 92

    def __init__(self, xs, xf, strips, t0, t1, n=100, behind=93, r=150, jit=60, seed=5, t_dim=None, pacer_y=0.0, line=(0.0, 1.0),
                 behind_x=None, ahead_x=None, dim=0.32, t_in=None, t_out=None, z=None, sfx=True, **style):
        super().__init__(t0 - 0.35 if t_in is None else t_in, t_out, z, sfx)
        self.st = kit._style(style)
        self.xs, self.xf, self.t0, self.t1, self.n, self.behind, self.r, self.t_dim, self.dim = xs, xf, t0, t1, n, behind, r, t_dim, dim
        self.pacer_y, self.line = pacer_y, line
        rng = np.random.default_rng(seed)
        bx = behind_x or (xs + 0.45 * (xf - xs), xf - 2.5 * r)
        ax_ = ahead_x or (xf + 2.5 * r, xf + 8 * r)
        self.isb = np.arange(n) < behind
        self.end = np.concatenate([rng.uniform(bx[0], bx[1], behind), rng.uniform(ax_[0], ax_[1], n - behind)])
        perm = rng.permutation(n)
        self.end, self.isb = self.end[perm], self.isb[perm]
        self.strip = np.arange(n) % len(strips)
        rng.shuffle(self.strip)
        self.yy = np.array([strips[s] for s in self.strip]) + rng.uniform(-jit, jit, n)
        q = np.zeros(n)
        seen = {}
        for i in np.argsort(-self.end):                                   # the fastest of each strip waits at the front
            s = int(self.strip[i]); q[i] = seen.get(s, 0); seen[s] = q[i] + 1
        self.sx = xs - r * 1.6 - q * r * 2.1
        self.p = rng.uniform(0.62, 1.55, n)

    def pacer_x(self, t):
        return self.xs + (self.xf - self.xs) * ramp(t, self.t0, self.t1 - self.t0)

    def _xs(self, t):
        g = ramp(t, self.t0, self.t1 - self.t0) ** self.p
        return self.sx + (self.end - self.sx) * g

    def bounds(self, res):
        return skia.Rect.MakeLTRB(min(self.sx) - 600, self.pacer_y - 900, max(self.end) + 900, self.line[1] + 600)

    def cues(self):
        return [("whoosh", self.t0, 0.5, {}), ("whoosh", self.t1 - 0.5, 0.3, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        ink, mute, acc = self.st.ink, self.st.mute, self.st.accent
        px = self.pacer_x(t)
        gw = max(_wd(res, 60, 3.0), self.r * 0.3)
        y0, y1 = self.line
        c.drawLine(px, self.pacer_y, px, y1, paint(acc, 0.25 * a * self.st.glow, stroke=gw * 4, blur=gw * 2))
        c.drawLine(px, self.pacer_y, px, y1, paint(acc, 0.95 * a, stroke=gw))
        pr = self.r * 2.0
        c.drawCircle(px, self.pacer_y, pr * 1.5, paint(acc, 0.3 * a * self.st.glow, blur=pr))
        c.drawCircle(px, self.pacer_y, pr, paint(acc, a))
        xs = self._xs(t)
        xs2 = self._xs(t - 0.1)
        dimk = ramp(t, self.t_dim, 0.6) if self.t_dim is not None else 0.0
        for i in range(self.n):
            x, y = xs[i], self.yy[i]
            k = dimk if self.isb[i] else 0.0
            rgb = tuple(int(w + (m - w) * k) for w, m in zip(ink, mute))
            al = a * (1 - (1 - self.dim) * k)
            v = x - xs2[i]
            if v > self.r * 0.3:
                st = min(v * 1.4, self.r * 6)
                sp = paint(rgb, 0.3 * al, stroke=self.r * 1.2); sp.setStrokeCap(skia.Paint.kRound_Cap)
                c.drawLine(x - st, y, x, y, sp)
            c.drawCircle(x, y, self.r, paint(rgb, al))
