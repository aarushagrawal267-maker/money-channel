"""L019_costco: items this film adds to the kit (films/_kit/kit.py is not edited by film stages).

Written for this film (warehouse pictograms, white paper on a charcoal floor, one red accent):
    FloorPlan   the warehouse floor seen from above: outer wall with door gaps, racks of pallets between the aisles,
                painted chevrons between stations. Drawn live, culled to the view; only seen in moves and wide shots
    MemberCard  the recurring object: a drawn membership card (white or dark, red band, portrait box, bar code).
                Generic: no logo, no real card copied.  .h, at(fx, fy)
    Receipt     a till receipt that prints line by line (paper grows downwards): label left, amount right, rules,
                a total line.  row_y(i), value_x, bottom(t).  ALWAYS carries an ILLUSTRATION / EXAMPLE line
    Boxes       cartons stacked on a pallet, one per unit of value, the last cut to its fraction; t_lift= lifts the
                whole stack away and leaves dashed ghosts (a thought experiment: "take this away")
    Cart        a shopping cart in white line (side view) that draws itself
    PriceTag    a white warehouse price sign: a coloured band on top, one huge dark price, one small line under it
    Cartons     (stage 2) a shelf of n small cartons in a grid; `steps` repaint ranges of them on cue (100 cents of a
                dollar: 89 grey, 11 white; then nine of the eleven go dark).  xy(k), span(a, b)
    Loop        (stage 2) a SMALL ring of labelled stops: arcs with arrowheads draw from stop to stop, then a dot keeps
                circling (chapter 5 owns the big flywheel; this is the seed of it)
    QuoteSlip   (stage 2) white paper with ONE quoted phrase set large in serif and a source line; spans(res) gives
                each line's centre and width for PenMark("highlight"). A typeset quote, not a facsimile of a page
    Sketch      (copied from L018) a line drawing that draws itself; stroke lists: warehouse(x, base, w) (a plain
                shed with a roller door and an entrance; .door = the entrance), door(x, y, w, h)
    Cards       (stage 3) a row or grid of MINI membership cards, counted (n may be fractional: 21.03 cards); `steps`
                repaint ranges on cue with a state: member (white, red band), paid (red), exec (dark), plain, out
                (back to a dashed outline). Members per year, 92 of 100 renewing, half going Executive, renewals lost
    Quad        (stage 3) a flat translucent four-cornered area that wipes on: the funnel from part of one bar to
                part of another (half the members -> three quarters of the sales)
    Wheel       (stage 3) the FLYWHEEL: a heavy rim, spokes and hub that really turn (speed keys), and fixed stages
                round it that light on their cues, each joined to the next by an arc with an arrowhead on the rim.
                Small and unlabelled (labels=False) it is the recurring wheel mark of chapters 4-5
    Shelf       (stage 3) a steel rack from the front in line: uprights, shelves, cartons popping on (a few big ones,
                or crowded with tiny ones).  box(level, i)
    Arc         (stage 3) an arc of a ring that draws on, solid or dashed (a share ring 'at stake')
    Shift       (stage 3) slides any other item from one offset to another (a card closing in, a price sign pushed up)
    Rolls       (stage 4) n paper rolls seen from above in a grid (a ring with a dark core); they pop on grey and a
                sweep turns them white on cue ("all of them used")
    Tub         (stage 4) a big tub from the side in white line, filled; on cue the lower part of the filling goes
                dark and hatched (the part that is thrown away). A pictogram: no brand, no quantity

Copied unchanged from films/L018_airlines/items.py (reusable, look-aware):
    Rule        a straight (optionally dashed) line that draws on: ceilings, brackets, axes, lens guides
    Arrow       a straight arrow that draws on
    Block       a plain rectangle that grows on from one side (a bar); dash=(on, off) = a dashed 'ghost' outline
    Panel       a rounded card in the look's panel colour (pops in); put Txt / Block on top of it
    Slip        a paper index card (pin, paper texture, dark type) with a title and lines that appear on their cues
    Trail       a thick line through a list of points with rounded corners that draws on (the cart path of the finale)
    Ping        a ring that opens from a point and fades (n rings): "this one", seen from far away

All in world px, all with t_in / t_out and bounds(). Colours default to the current kit look (kit.use_look; this
film sets the kit accent to Costco red in scene.py). Later stages: add new reusable items HERE (with a line in this
docstring), not in a chapter module. More items worth copying from L018 when a chapter needs them: StackBar, Units,
CentGrid, Balance, Ticket, PieCoin, Sketch (films/L018_airlines/items.py; do not edit that file).
"""
import math

import numpy as np
import skia
from engine import (INK, Item, clamp, draw_pin, draw_text, drop_anim, ease_in_out, ease_out_back, ease_out_cubic, paint, paper_fill,
                    partial_path, ramp, text_width)

import kit

PAPER = (246, 244, 238)            # white card / receipt paper
PAPER_INK = (30, 28, 26)           # type on paper
PAPER_MUTE = (120, 114, 106)       # small type and rules on paper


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


# ====================================================================== written for L019

class FloorPlan(Item):
    """The warehouse floor from above, as pale painted lines: the outer wall (with door gaps), racks of pallets
    and chevrons on the floor. Static; drawn live and culled to the view (a few hundred rectangles at most).

    FloorPlan(wall=(l, t, r, b), doors=[(x0, x1, "top" | "bottom"), ...], racks=[(cx, w, y0, y1, cols), ...],
              chevrons=[(x, y, +1 | -1), ...], rgb=None, alpha=1.0)
    racks: centre x, total width, top, bottom, number of pallet columns (2 = back to back).
    chevrons: a painted "V" at (x, y) pointing down (+1) or up (-1): the way the cart travels.
    .lift_t / .lift: from lift_t the lines brighten by this factor over 1.2 s (the finale's wide shot)."""
    z = -50

    def __init__(self, wall, doors=(), racks=(), chevrons=(), rgb=None, alpha=1.0, pallet=470, gap=60, **style):
        super().__init__(-5.0, None, None, False)
        self.st = kit._style(style)
        self.wall, self.doors, self.racks, self.chev = wall, list(doors), list(racks), list(chevrons)
        self.rgb = rgb if rgb is not None else self.st.mute
        self.alpha, self.pallet, self.gap = alpha, pallet, gap
        self.lift_t, self.lift = None, 2.0
        rng = np.random.default_rng(19)
        self.cells = []                                     # (l, t, r, b, kind)  kind 0 = empty, 1 = boxed, 2 = boxed + cross
        for cx, w, y0, y1, cols in self.racks:
            cw = (w - gap * (cols - 1)) / cols
            n = int((y1 - y0 + gap) // (pallet + gap))
            pad = (y1 - y0 - n * pallet - (n - 1) * gap) / 2
            for k in range(n):
                for j in range(cols):
                    l = cx - w / 2 + j * (cw + gap); t = y0 + pad + k * (pallet + gap)
                    self.cells.append((l, t, l + cw, t + pallet, int(rng.choice([0, 1, 1, 2, 2, 2]))))

    def bounds(self, res):
        return None

    def draw(self, c, res, t):
        a = self.alpha
        if self.lift_t is not None:
            a *= 1 + (self.lift - 1) * ease_in_out(ramp(t, self.lift_t, 1.2))
        v = res.view
        wd = max(9.0, 2.2 / max(res.screen_scale, 1e-6))
        far = clamp((0.12 - res.screen_scale) / 0.08)       # 1 in the widest shots: fill the pallets so the racks read as blocks
        line = paint(self.rgb, clamp(0.34 * a), stroke=wd)
        fill = paint(self.rgb, clamp((0.05 + 0.12 * far) * a))
        for l, tp, r, b, kind in self.cells:
            if r < v.left() or l > v.right() or b < v.top() or tp > v.bottom():
                continue
            rect = skia.Rect.MakeLTRB(l, tp, r, b)
            if kind:
                c.drawRect(rect, fill)
            c.drawRect(rect, line)
            if kind == 2 and far < 0.5:                     # the tape on a carton seen from above
                c.drawLine(l, (tp + b) / 2, r, (tp + b) / 2, paint(self.rgb, clamp(0.2 * a), stroke=wd * 0.7))
        l, tp, r, b = self.wall
        ww = max(46.0, 5.0 / max(res.screen_scale, 1e-6))
        wp = paint(self.rgb, clamp(0.62 * a), stroke=ww); wp.setStrokeCap(skia.Paint.kSquare_Cap)
        for side, y in (("top", tp), ("bottom", b)):
            xs = [l] + [x for d in sorted(self.doors) if d[2] == side for x in (d[0], d[1])] + [r]
            for i in range(0, len(xs), 2):
                c.drawLine(xs[i], y, xs[i + 1], y, wp)
        c.drawLine(l, tp, l, b, wp); c.drawLine(r, tp, r, b, wp)
        cp = paint(self.rgb, clamp(0.42 * a), stroke=max(30.0, 3.0 / max(res.screen_scale, 1e-6))); cp.setStrokeCap(skia.Paint.kRound_Cap)
        for x, y, d in self.chev:
            if x + 300 < v.left() or x - 300 > v.right() or y + 300 < v.top() or y - 300 > v.bottom():
                continue
            for k in (-1, 0, 1):
                yy = y + k * 170 * d
                p = skia.Path(); p.moveTo(x - 210, yy - 80 * d); p.lineTo(x, yy + 80 * d); p.lineTo(x + 210, yy - 80 * d)
                c.drawPath(p, cp)


class MemberCard(Item):
    """The film's recurring object: a membership card drawn in code. A white (or dark=True) card with a coloured
    band across the top carrying `tier`, a grey portrait box with a silhouette, grey rows where the name would be
    and bar-code lines. Generic on purpose: no logo, no real card copied, no invented name or number.

    MemberCard(x, y, w, t_in, rot=0.0, tier="MEMBERSHIP CARD", dark=False, band=None)
    (x, y) = centre; height = w / 1.586 (.h).  at(fx, fy) -> world point at a fraction of the card (rotation ignored
    below 3 degrees is fine).  It drops on like a print."""
    z = 14

    def __init__(self, x, y, w, t_in, rot=0.0, tier="MEMBERSHIP CARD", dark=False, band=None, t_out=None, z=None, sfx=True, **style):
        super().__init__(t_in, t_out, z, sfx)
        self.st = kit._style(style)
        self.x, self.y, self.w, self.h, self.rot, self.tier, self.dark = x, y, w, w / 1.586, rot, tier, dark
        self.band = band if band is not None else self.st.accent

    def at(self, fx, fy):
        return self.x + (fx - 0.5) * self.w, self.y + (fy - 0.5) * self.h

    def bounds(self, res):
        r = self.w * 0.75 + 300
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def cues(self):
        return [("pop", self.t_in, 0.7, {})]

    def draw(self, c, res, t):
        s, a, lift = drop_anim(t, self.t_in)
        a *= self.fade(t)
        if a <= 0:
            return
        W, H = self.w, self.h
        body = (34, 34, 38) if self.dark else PAPER
        grey = (96, 96, 102) if self.dark else (176, 172, 164)
        rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), H * 0.075, H * 0.075)
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot + 3 * lift); c.scale(s, s)
        off = 18 + 70 * lift
        c.save(); c.translate(off * 0.4, off); c.drawRRect(rr, paint((0, 0, 0), 0.55 * a, blur=24 + 50 * lift)); c.restore()
        c.drawRRect(rr, paint(body, a))
        c.save(); c.clipRRect(rr, True)
        c.drawRect(skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H * 0.27), paint(self.band, a))
        if self.tier:
            size = min(H * 0.15, kit.fit(res, self.tier, W * 0.84, "cond", 0.06))
            draw_text(c, res, self.tier, -W * 0.44, -H / 2 + H * 0.135 + size * 0.36, size, "cond", (255, 255, 255), a, 0.06, "left")
        # portrait box with a silhouette
        px, py, pw, ph = -W * 0.44, -H * 0.16, W * 0.25, H * 0.50
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(px, py, pw, ph), H * 0.03, H * 0.03), paint(grey, 0.55 * a))
        c.save(); c.clipRect(skia.Rect.MakeXYWH(px, py, pw, ph))
        sil = (60, 60, 66) if self.dark else (236, 233, 226)
        c.drawCircle(px + pw / 2, py + ph * 0.36, pw * 0.2, paint(sil, a))
        c.drawOval(skia.Rect.MakeXYWH(px + pw * 0.12, py + ph * 0.62, pw * 0.76, ph * 0.7), paint(sil, a))
        c.restore()
        # where the name and number would be: grey rows (never invented text)
        for k, frac in enumerate((0.42, 0.30, 0.36)):
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-W * 0.13, -H * 0.12 + k * H * 0.105, W * frac, H * 0.05), 10, 10), paint(grey, 0.6 * a))
        # bar code
        rng = np.random.default_rng(5)
        x = -W * 0.13
        ink = (226, 226, 230) if self.dark else PAPER_INK
        while x < W * 0.42:
            bw = float(rng.choice([0.006, 0.006, 0.011, 0.016])) * W
            c.drawRect(skia.Rect.MakeXYWH(x, H * 0.22, bw, H * 0.14), paint(ink, 0.9 * a))
            x += bw + float(rng.choice([0.006, 0.009, 0.013])) * W
        c.restore()
        c.drawRRect(rr, paint((0, 0, 0) if not self.dark else grey, 0.25 * a, stroke=6))
        c.restore()


class Receipt(Item):
    """A till receipt that prints itself: the paper grows downwards as each row appears. Dark mono type on white
    paper, a torn zigzag edge at the bottom. A row is a dict:
        dict(label="REVENUE", value="$303.2B", t=.., rgb=None, kind="item")   label left, amount right
        dict(kind="rule", t=..)                                               a dashed rule across
        dict(label="OPERATING PROFIT", value="$11.7B", t=.., kind="total")    bigger, bold
        dict(label="ILLUSTRATION", t=.., kind="note")                         small, centred, grey
    Receipt(x, top, w, t_in, header=("COSTCO", "FISCAL 2026"), rows=[...], size=104, rot=0.0)
    (x, top) = top centre. The header is on the paper from t_in. row_y(i) = baseline of row i (world y, rot ignored),
    value_x = right edge of the amounts, label_x = left edge, bottom_y = where the paper ends when all is printed.
    RULE 7: this is an illustration of real figures, not a real receipt: one row must say so (kind="note")."""
    z = 12

    def __init__(self, x, top, w, t_in, header=(), rows=(), size=104, rot=0.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.top, self.w, self.size, self.rot = x, top, w, size, rot
        self.header, self.rows = list(header), [dict(r) for r in rows]
        self.pad = w * 0.075
        self.head_h = size * (0.9 + 1.25 * len(self.header)) + size * 0.5
        y = self.head_h
        for r in self.rows:
            k = r.get("kind", "item")
            r["h"] = size * {"item": 1.5, "rule": 0.75, "total": 2.0, "note": 1.15}[k]
            y += r["h"]; r["y"] = y - r["h"] * (0.36 if k != "rule" else 0.5)       # baseline, relative to top
        self.body_h = y
        self.foot = size * 1.1
        self.label_x, self.value_x = x - w / 2 + self.pad, x + w / 2 - self.pad
        self.bottom_y = top + self.body_h + self.foot

    def row_y(self, i):
        return self.top + self.rows[i]["y"]

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w / 2 - 300, self.top - 300, self.x + self.w / 2 + 300, self.bottom_y + 300)

    def cues(self):
        return [("slide", self.t_in, 0.4, {})] + [("pencil", r["t"], 0.35, {}) for r in self.rows if r.get("kind", "item") != "rule"]

    def _len(self, t):
        return self.head_h + sum(r["h"] * ease_out_cubic(ramp(t, r["t"] - 0.12, 0.3)) for r in self.rows) + self.foot

    def draw(self, c, res, t):
        a = ramp(t, self.t_in, 0.2) * self.fade(t)
        if a <= 0:
            return
        W, sz = self.w, self.size
        Hh = self._len(t) * ease_out_cubic(ramp(t, self.t_in, 0.45))
        c.save(); c.translate(self.x, self.top); c.rotate(self.rot)
        # paper with a zigzag bottom
        p = skia.Path(); p.moveTo(-W / 2, 0); p.lineTo(W / 2, 0); p.lineTo(W / 2, Hh)
        n = 26; zz = W / n
        for i in range(n):
            p.lineTo(W / 2 - (i + 0.5) * zz, Hh - zz * 0.45); p.lineTo(W / 2 - (i + 1) * zz, Hh)
        p.close()
        c.save(); c.translate(14, 26); c.drawPath(p, paint((0, 0, 0), 0.5 * a, blur=30)); c.restore()
        c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True)
        c.drawRect(skia.Rect.MakeXYWH(-W / 2, 0, W, Hh), paint(PAPER, a))
        paper_fill(c, res, skia.Rect.MakeXYWH(-W / 2, 0, W, Hh), 0.35 * a, 1.0)
        y = sz * 0.9
        for i, h in enumerate(self.header):
            hs = sz * (1.25 if i == 0 else 0.62)
            y += sz * (1.25 if i == 0 else 0.95)
            hs = min(hs, kit.fit(res, h, W - 2 * self.pad, "cond" if i == 0 else "mono", 0.08 if i == 0 else 0.0))
            draw_text(c, res, h, 0, y, hs, "cond" if i == 0 else "mono", PAPER_INK if i == 0 else PAPER_MUTE, a, 0.08 if i == 0 else 0.0, "center")
        lx, vx = -W / 2 + self.pad, W / 2 - self.pad
        for r in self.rows:
            u = ramp(t, r["t"], 0.22)
            if u <= 0:
                continue
            k, yy, ra = r.get("kind", "item"), r["y"], a * u
            if k == "rule":
                dp = paint(PAPER_MUTE, ra, stroke=7); dp.setPathEffect(skia.DashPathEffect.Make([26, 18], 0))
                c.drawLine(lx, yy, lx + (vx - lx) * ease_out_cubic(ramp(t, r["t"], 0.35)), yy, dp)
            elif k == "note":
                ns = min(sz * 0.6, kit.fit(res, r["label"], W - 2 * self.pad, "mono", 0.0))
                draw_text(c, res, r["label"], 0, yy, ns, "mono", r.get("rgb", PAPER_MUTE), ra, 0.0, "center")
            else:
                big = k == "total"
                ls = sz * (0.95 if big else 0.78); vs = sz * (1.5 if big else 1.0)
                vw = text_width(res, r.get("value", ""), vs, "cond", 0.03)
                ls = min(ls, kit.fit(res, r["label"], (vx - lx) - vw - sz * 1.1, "mono", 0.0))
                draw_text(c, res, r["label"], lx, yy, ls, "mono", PAPER_INK, ra, 0.0, "left", len(r["label"]) * ramp(t, r["t"], 0.25) + 0.999)
                draw_text(c, res, r.get("value", ""), vx, yy, vs, "cond", r.get("rgb", PAPER_INK), a * ramp(t, r["t"] + 0.12, 0.2), 0.03, "right")
        c.restore()
        c.restore()


class Boxes(Item):
    """Cartons stacked on a pallet: one carton per unit of value, the last one cut to its fraction (5.8 = five cartons
    and 80 % of a sixth, whose outline stays as a thin ghost). They stack up from the bottom row, left to right.
    Boxes(x, base_y, value, cols=2, box_w=330, box_h=250, gap=24, t_in=0, dur=0.9, rgb=None, t_lift=None, lift=560, pallet=True)
    (x, base_y) = centre of the pallet's top face. t_lift: the cartons rise and fade and leave dashed ghosts ("take this
    away"; the pallet stays). top_y = top of the stack, width = pallet width, box_xy(i) = centre of carton i."""
    z = 18

    def __init__(self, x, base_y, value, cols=2, box_w=330, box_h=250, gap=24, t_in=0.0, dur=0.9, rgb=None, t_lift=None, lift=560,
                 pallet=True, t_out=None, z=None, sfx=True, **style):
        super().__init__(t_in, t_out, z, sfx)
        self.st = kit._style(style)
        self.x, self.base, self.value, self.cols, self.bw, self.bh, self.gap = x, base_y, value, cols, box_w, box_h, gap
        self.dur, self.t_lift, self.lift, self.pallet = dur, t_lift, lift, pallet
        self.rgb = rgb if rgb is not None else self.st.ink
        self.n = int(math.ceil(value - 1e-9))
        self.rows = (self.n + cols - 1) // cols
        self.width = cols * box_w + (cols - 1) * gap
        self.top_y = base_y - self.rows * (box_h + gap)

    def box_xy(self, i):
        col, row = i % self.cols, i // self.cols
        return (self.x - self.width / 2 + col * (self.bw + self.gap) + self.bw / 2, self.base - self.gap - row * (self.bh + self.gap) - self.bh / 2)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.width / 2 - 300, self.top_y - self.lift - 300, self.x + self.width / 2 + 300, self.base + 350)

    def cues(self):
        out = [("pop", self.t_in + self.dur * k / max(1, self.n), 0.4, {}) for k in range(0, self.n, max(1, self.n // 4))]
        if self.t_lift is not None:
            out.append(("whoosh", self.t_lift, 0.45, {}))
        return out

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0 or t < self.t_in - 0.3:
            return
        st = self.st
        if self.pallet:                                     # the pallet: a plank on three feet
            pa = a * ramp(t, self.t_in - 0.3, 0.25)
            wood = kit.shade_of(st.mute, 0.6)
            pw = self.width + 90
            c.drawRect(skia.Rect.MakeXYWH(self.x - pw / 2, self.base, pw, 34), paint(wood, pa))
            c.drawRect(skia.Rect.MakeXYWH(self.x - pw / 2, self.base + 78, pw, 26), paint(wood, pa))
            for fx in (-pw / 2, -30, pw / 2 - 60):
                c.drawRect(skia.Rect.MakeXYWH(self.x + fx, self.base + 34, 60, 44), paint(wood, pa))
        ul = ease_in_out(ramp(t, self.t_lift, 0.7)) if self.t_lift is not None else 0.0
        tape = kit.shade_of(self.rgb, 0.72)
        for i in range(self.n):
            u = ramp(t, self.t_in + self.dur * i / max(1, self.n), 0.26)
            if u <= 0:
                continue
            bx, by = self.box_xy(i)
            frac = self.value - i if i == self.n - 1 else 1.0
            frac = clamp(frac)
            full = skia.Rect.MakeXYWH(bx - self.bw / 2, by - self.bh / 2, self.bw, self.bh)
            if frac < 0.999 or ul > 0:                      # ghost: the missing part / the carton that was taken away
                gp = paint(self.rgb, 0.75 * a * (max(ul, 0.0) if frac >= 0.999 else 1.0) * clamp(u * 2), stroke=8)
                gp.setPathEffect(skia.DashPathEffect.Make([30, 22], 0))
                c.drawRRect(skia.RRect.MakeRectXY(full, 14, 14), gp)
            ba = a * clamp(u * 2) * (1 - ul)
            if ba <= 0:
                continue
            drop = (1 - ease_out_back(u, 1.3)) * 140 + ul * self.lift
            c.save(); c.translate(0, -drop)
            part = skia.Rect.MakeXYWH(full.left(), full.top(), self.bw * frac, self.bh)
            kit._glow_rect(c, part, self.rgb, 0.6 * ba, st, 20, 40)
            c.drawRRect(skia.RRect.MakeRectXY(part, 14, 14), paint(self.rgb, ba))
            c.save(); c.clipRect(part)
            c.drawRect(skia.Rect.MakeXYWH(bx - self.bw * 0.07, full.top(), self.bw * 0.14, self.bh), paint(tape, 0.8 * ba))     # tape
            c.drawRect(skia.Rect.MakeXYWH(full.left(), full.bottom() - self.bh * 0.09, self.bw, self.bh * 0.09), paint((0, 0, 0), 0.12 * ba))
            c.restore()
            c.restore()


class Cart(Item):
    """A shopping cart in line (side view, facing right) that draws itself: basket with a grid, handle, two wheels.
    Cart(x, y, w, t_in, dur=0.7, rgb=None, width=16).  (x, y) = centre of the basket; height is about 0.85 w."""
    z = 18

    def __init__(self, x, y, w, t_in, dur=0.7, rgb=None, width=16, t_out=None, z=None, sfx=True, **style):
        super().__init__(t_in, t_out, z, sfx)
        self.st = kit._style(style)
        self.x, self.y, self.w, self.dur, self.wd = x, y, w, dur, width
        self.rgb = rgb if rgb is not None else self.st.ink
        W = w
        p = skia.Path()
        p.moveTo(-W * 0.62, -W * 0.36); p.lineTo(-W * 0.46, -W * 0.36); p.lineTo(-W * 0.30, W * 0.20)       # handle and back
        p.lineTo(W * 0.36, W * 0.20); p.lineTo(W * 0.50, -W * 0.22); p.lineTo(-W * 0.42, -W * 0.22)        # basket
        for k in (1, 2, 3):                                                                              # bars
            xx = -W * 0.42 + k * W * 0.23
            p.moveTo(xx, -W * 0.22); p.lineTo(xx + W * 0.02 - k * W * 0.012, W * 0.20)
        p.moveTo(-W * 0.36, -W * 0.02); p.lineTo(W * 0.43, -W * 0.02)
        p.moveTo(-W * 0.30, W * 0.20); p.lineTo(-W * 0.24, W * 0.34); p.lineTo(W * 0.34, W * 0.34)          # frame under the basket
        self.path = p
        self.wheels = [(-W * 0.2, W * 0.43), (W * 0.3, W * 0.43)]

    def bounds(self, res):
        r = self.w * 0.8 + 200
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def cues(self):
        return [("pencil", self.t_in, 0.4, {})]

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        c.save(); c.translate(self.x, self.y)
        lp = paint(self.rgb, a, stroke=self.wd); lp.setStrokeCap(skia.Paint.kRound_Cap); lp.setStrokeJoin(skia.Paint.kRound_Join)
        c.drawPath(partial_path(self.path, u) if u < 1 else self.path, lp)
        for k, (wx, wy) in enumerate(self.wheels):
            wu = ramp(t, self.t_in + self.dur * (0.6 + 0.2 * k), 0.2)
            if wu > 0:
                c.drawCircle(wx, wy, self.w * 0.065 * ease_out_back(wu), paint(self.rgb, a, stroke=self.wd))
        c.restore()


class PriceTag(Item):
    """A warehouse price sign: a white card, a coloured band on top carrying `top`, one huge dark price (`big`) and a
    small line under it (`small`). It drops on like a print.
    PriceTag(x, y, w, h, t_in, big="$1.50", small="HOT DOG + SODA", top="", rot=0.0, band=None, big_rgb=None)
    (x, y) = centre. big_t / small_t = when the price / the small line appear (default: with the card).
    strike_y = world y of the price's middle (for a pen strike)."""
    z = 14

    def __init__(self, x, y, w, h, t_in, big="", small="", top="", rot=0.0, band=None, big_rgb=None, big_t=None, small_t=None,
                 t_out=None, z=None, sfx=True, **style):
        super().__init__(t_in, t_out, z, sfx)
        self.st = kit._style(style)
        self.x, self.y, self.w, self.h, self.rot, self.big, self.small, self.top_text = x, y, w, h, rot, big, small, top
        self.band = band if band is not None else self.st.accent
        self.big_rgb = big_rgb if big_rgb is not None else PAPER_INK
        self.big_t = t_in + 0.05 if big_t is None else big_t
        self.small_t = t_in + 0.15 if small_t is None else small_t
        self.strike_y = y + h * 0.08

    def bounds(self, res):
        r = max(self.w, self.h) * 0.8 + 300
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def cues(self):
        return [("pop", self.t_in, 0.6, {})]

    def draw(self, c, res, t):
        s, a, lift = drop_anim(t, self.t_in, 0.4)
        a *= self.fade(t)
        if a <= 0:
            return
        W, H = self.w, self.h
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot + 2.5 * lift); c.scale(s, s)
        off = 14 + 60 * lift
        c.drawRect(skia.Rect.MakeXYWH(-W / 2 + off * 0.4, -H / 2 + off, W, H), paint((0, 0, 0), 0.55 * a, blur=20 + 46 * lift))
        c.drawRect(skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), paint(PAPER, a))
        bh = H * 0.2
        c.drawRect(skia.Rect.MakeXYWH(-W / 2, -H / 2, W, bh), paint(self.band, a))
        if self.top_text:
            ts = min(bh * 0.7, kit.fit(res, self.top_text, W * 0.88, "cond", 0.07))
            draw_text(c, res, self.top_text, 0, -H / 2 + bh / 2 + ts * 0.36, ts, "cond", (255, 255, 255), a, 0.07, "center")
        ba = a * ramp(t, self.big_t, 0.2)
        if self.big and ba > 0:
            has_small = bool(self.small)
            bs = min(H * (0.46 if has_small else 0.6), kit.fit(res, self.big, W * 0.86, "cond", 0.02))
            draw_text(c, res, self.big, 0, -H / 2 + bh + (H - bh) * (0.40 if has_small else 0.52) + bs * 0.36, bs, "cond", self.big_rgb, ba, 0.02, "center")
        sa = a * ramp(t, self.small_t, 0.2)
        if self.small and sa > 0:
            ss = min(H * 0.15, kit.fit(res, self.small, W * 0.86, "cond", 0.06))
            draw_text(c, res, self.small, 0, H / 2 - H * 0.07, ss, "cond", PAPER_MUTE, sa, 0.06, "center")
        c.restore()


# ====================================================================== added by stage 2 (chapters 2-3)

class Sketch(Item):
    """A line drawing that draws itself, stroke after stroke (copied from films/L018_airlines/items.py).
    Sketch(strokes, t_in, dur=1.4, width=10, rgb=None)
    strokes = [(points, width_factor), ...] in world px, each `points` a polyline [(x, y), ...]; they are drawn in
    order and share `dur` by length. warehouse(...) and door(...) below make stroke lists."""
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
        return [("pencil", self.t_in, 0.5, {"dur": round(max(0.3, self.dur), 2)})] if self.sfx else []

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


def warehouse(x, base, w):
    """Strokes for Sketch: a plain warehouse seen from the front (a long low shed, ribbed walls, a roller door on the
    left, an entrance with a canopy on the right), w wide, standing on y = base, centred on x. A pictogram, not a
    drawing of any real building. Returns (strokes, door) with door = (cx, top, w, h) of the entrance."""
    h = 0.40 * w
    l, r, top = x - w / 2, x + w / 2, base - h
    out = [([(l - 0.06 * w, base), (r + 0.06 * w, base)], 1.0),                                   # the ground
           ([(l, base), (l, top + 0.05 * w), (x, top), (r, top + 0.05 * w), (r, base)], 1.5)]      # walls and a shallow roof
    out.append(([(l, top + 0.115 * w), (r, top + 0.115 * w)], 0.7))                               # the eaves band
    for k in range(1, 24):                                                                        # ribbed cladding
        xx = l + w * k / 24
        out.append(([(xx, top + 0.125 * w), (xx, top + 0.165 * w)], 0.4))
    dl, dr, dt = l + 0.10 * w, l + 0.36 * w, base - 0.21 * w                                       # roller door
    out.append(([(dl, base), (dl, dt), (dr, dt), (dr, base)], 1.2))
    for k in range(1, 6):
        yy = dt + (base - dt) * k / 6
        out.append(([(dl, yy), (dr, yy)], 0.4))
    ex, ew, eh = x + 0.25 * w, 0.13 * w, 0.17 * w                                                  # the entrance
    out.append(([(ex - ew / 2, base), (ex - ew / 2, base - eh), (ex + ew / 2, base - eh), (ex + ew / 2, base)], 1.3))
    out.append(([(ex, base), (ex, base - eh)], 0.6))
    out.append(([(ex - ew * 0.8, base - eh - 0.025 * w), (ex + ew * 0.8, base - eh - 0.025 * w)], 1.6))     # canopy
    return out, (ex, base - eh, ew, eh)


def door(x, y, w, h):
    """Strokes for Sketch: a door in its frame, standing a little open, centred on (x, y): frame, leaf, handle, floor."""
    l, r, t, b = x - w / 2, x + w / 2, y - h / 2, y + h / 2
    out = [([(l - 0.25 * w, b), (r + 0.25 * w, b)], 1.0),
           ([(l, b), (l, t), (r, t), (r, b)], 1.6),
           ([(l + 0.09 * w, b), (l + 0.09 * w, t + 0.05 * h), (r - 0.09 * w, t + 0.09 * h), (r - 0.09 * w, b - 0.04 * h), (l + 0.09 * w, b)], 1.0)]
    hx, hy = r - 0.22 * w, y + 0.06 * h
    out.append(([(hx - 0.07 * w, hy), (hx + 0.03 * w, hy)], 2.2))
    return out


class Cartons(Item):
    """A shelf of n small cartons in a grid, filled column by column from the top left: a whole that can be counted
    (one dollar as 100 cartons). They are dashed outlines from t_in; `steps` repaint ranges of them on cue:
        steps=[dict(a=0, b=100, rgb=(196, 194, 190), t=.., dur=0.8), dict(a=0, b=89, rgb=GREY, t=.., dur=0.9),
               dict(a=89, b=100, rgb=WHITE, t=.., glow=True), dict(a=0, b=9, dark=True, t=.., dur=1.5)]
    A step sweeps its range [a, b) over `dur`; a later step overrides an earlier one; dark=True = the carton goes out
    (a dim box with a dashed edge).  Cartons(x, y, n, cols, t_in, steps, box_w=150, box_h=105, gap=18)
    (x, y) = centre of the grid.  xy(k) = centre of carton k;  span(a, b) = (l, t, r, b) around cartons a..b-1; .w, .h."""
    z = 18

    def __init__(self, x, y, n, cols, t_in, steps=(), box_w=150, box_h=105, gap=18, t_out=None, z=None, sfx=True, **style):
        super().__init__(t_in, t_out, z, sfx)
        self.st = kit._style(style)
        self.x, self.y, self.n, self.cols, self.bw, self.bh, self.gap = x, y, n, cols, box_w, box_h, gap
        self.rows = (n + cols - 1) // cols
        self.steps = [dict(s) for s in steps]
        self.w, self.h = cols * (box_w + gap) - gap, self.rows * (box_h + gap) - gap

    def xy(self, k):
        col, row = divmod(k, self.rows)
        return (self.x - self.w / 2 + col * (self.bw + self.gap) + self.bw / 2, self.y - self.h / 2 + row * (self.bh + self.gap) + self.bh / 2)

    def span(self, a, b):
        pts = [self.xy(k) for k in range(a, b)]
        return (min(p[0] for p in pts) - self.bw / 2, min(p[1] for p in pts) - self.bh / 2,
                max(p[0] for p in pts) + self.bw / 2, max(p[1] for p in pts) + self.bh / 2)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w / 2 - 250, self.y - self.h / 2 - 250, self.x + self.w / 2 + 250, self.y + self.h / 2 + 250)

    def cues(self):
        return [("shimmer", s["t"], 0.35, {}) for s in self.steps if s.get("sfx", True)] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0 or t < self.t_in:
            return
        st = self.st
        dp = paint(st.mute, 0.6 * a, stroke=7); dp.setPathEffect(skia.DashPathEffect.Make([22, 16], 0))
        for k in range(self.n):
            x, y = self.xy(k)
            rect = skia.Rect.MakeXYWH(x - self.bw / 2, y - self.bh / 2, self.bw, self.bh)
            rr = skia.RRect.MakeRectXY(rect, 10, 10)
            rgb, lit, dark, glow = None, 0.0, 0.0, 0.0
            for s in self.steps:
                if not s["a"] <= k < s["b"]:
                    continue
                u = ramp(t, s["t"] + s.get("dur", 0.5) * (k - s["a"]) / max(1, s["b"] - s["a"]), 0.22)
                if u <= 0:
                    continue
                if s.get("dark"):
                    dark = u
                else:
                    new = s["rgb"]
                    rgb = new if rgb is None else tuple(o + (v - o) * u for o, v in zip(rgb, new))
                    lit = max(lit, u); dark = 0.0
                    glow = u if s.get("glow") else glow * (1 - u)
            oa = a * ramp(t, self.t_in + 0.003 * k, 0.25)
            if rgb is None or lit < 1 or dark > 0:
                c.drawRRect(rr, dp if oa >= 1 else paint(st.mute, 0.6 * oa, stroke=7))
            if rgb is None:
                continue
            fa = a * lit * (1 - 0.88 * dark)
            if glow > 0 and dark <= 0:
                kit._glow_rect(c, rect, rgb, 0.7 * fa * glow, st, 18, 36)
            c.drawRRect(rr, paint(rgb, fa))
            c.drawRect(skia.Rect.MakeXYWH(x - self.bw * 0.07, rect.top(), self.bw * 0.14, self.bh), paint(kit.shade_of(rgb, 0.72), 0.8 * fa))
            c.drawRect(skia.Rect.MakeXYWH(rect.left(), rect.bottom() - self.bh * 0.1, self.bw, self.bh * 0.1), paint((0, 0, 0), 0.12 * fa))


class Loop(Item):
    """A small ring of labelled stops that turns: a faint ring from t_in, each stop (a dot and its label) on its cue,
    an arc with an arrowhead from the stop before it, and from t_turn a bright dot that keeps circling.
    Loop(x, y, r, stops=[dict(label="PAY TO JOIN", t=..), ...], t_in=.., t_turn=.., size=105, width=16, period=2.6)
    Stops are spread evenly, clockwise from 12 o'clock; the first label sits above the ring, the others below their dots."""
    z = 30

    def __init__(self, x, y, r, stops, t_in, t_turn=None, size=105, width=16, period=2.6, rgb=None, ink=None, t_out=None, z=None, sfx=True,
                 **style):
        super().__init__(t_in, t_out, z, sfx)
        self.st = kit._style(style)
        self.x, self.y, self.r, self.stops, self.t_turn, self.size, self.wd, self.period = x, y, r, [dict(s) for s in stops], t_turn, size, width, period
        self.rgb = rgb if rgb is not None else self.st.accent
        self.ink = ink if ink is not None else self.st.ink

    def bounds(self, res):
        r = self.r + self.size * 6 + 200
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def cues(self):
        out = [("pop", s["t"], 0.4, {}) for s in self.stops]
        if self.t_turn is not None:
            out.append(("whoosh", self.t_turn, 0.3, {}))
        return out if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        n, r = len(self.stops), self.r
        c.drawCircle(self.x, self.y, r, paint(self.st.mute, 0.35 * a, stroke=self.wd * 0.6))
        oval = skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)
        step = 360.0 / n
        gap = math.degrees(math.asin(min(0.9, (self.wd * 3.4) / r)))             # keep the arcs off the dots
        for k, s in enumerate(self.stops):
            ang = -90 + k * step
            nxt = self.stops[(k + 1) % n]
            t_arc = nxt["t"] - 0.3 if k < n - 1 else (self.t_turn if self.t_turn is not None else nxt["t"]) - 0.3
            u = ease_out_cubic(ramp(t, t_arc, 0.4))
            if u > 0:
                sweep = (step - 2 * gap) * u
                ap = paint(self.rgb, a, stroke=self.wd); ap.setStrokeCap(skia.Paint.kRound_Cap)
                c.drawArc(oval, ang + gap, sweep, False, ap)
                th = math.radians(ang + gap + sweep)
                hx, hy = self.x + math.cos(th) * r, self.y + math.sin(th) * r
                hd = self.wd * 3.0 * clamp(u * 3)
                p = skia.Path()
                for da in (0.0, 2.45, -2.45):
                    q = (hx + math.cos(th + math.pi / 2 + da) * hd, hy + math.sin(th + math.pi / 2 + da) * hd)
                    (p.moveTo if da == 0.0 else p.lineTo)(*q)
                p.close(); c.drawPath(p, paint(self.rgb, a))
            su = ramp(t, s["t"], 0.25)
            if su > 0:
                th = math.radians(ang)
                dx, dy = self.x + math.cos(th) * r, self.y + math.sin(th) * r
                c.drawCircle(dx, dy, self.wd * 2.2 * ease_out_back(su), paint(self.ink, a))
                ly = dy - self.wd * 3.6 if math.sin(th) < -0.5 else dy + self.wd * 3.2 + self.size * 0.8
                kit.put(c, res, s["label"], dx, ly, self.size, self.ink, a * su, "cond", 0.05, "center", None, self.st.shadow)
        if self.t_turn is not None and t >= self.t_turn:
            th = math.radians(-90 + 360 * ((t - self.t_turn) / self.period % 1.0))
            da = a * ramp(t, self.t_turn, 0.3)
            c.drawCircle(self.x + math.cos(th) * r, self.y + math.sin(th) * r, self.wd * 2.6, paint(self.rgb, 0.3 * da, blur=self.wd * 1.5))
            c.drawCircle(self.x + math.cos(th) * r, self.y + math.sin(th) * r, self.wd * 1.5, paint((255, 255, 255), da))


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


# ====================================================================== added by stage 3 (chapters 4-5)

class Cards(Item):
    """Mini membership cards in a grid, filled row by row from the top left: people you can count. n may be
    fractional (21.03 = 21 cards and 3 % of another: the last card is cut to its fraction). Dashed outlines from
    t_in; `steps` repaint ranges on cue, in order (a later step lies over an earlier one):
        steps=[dict(a=0, b=100, state="member", t=.., dur=0.6), dict(a=0, b=92.3, state="paid", t=.., dur=1.2),
               dict(a=92.3, b=100, state="out", t=..)]
    a, b = card units (floats: half a card can change). A step sweeps its range over `dur`.  States: "member" (white
    card, accent band), "paid" (accent card), "exec" (dark card, accent band, pale edge), "plain" (white, grey band),
    "out" (whatever was there fades back to the dashed outline).
    Cards(x, y, n, cols, t_in, steps=(), w=150, gap=20, order=None)     (x, y) = centre of the grid; card height w / 1.586.
    order = a list of card indices: the sequence in which sweeps visit the cards (e.g. a shuffled one: they drop out
    at random).  xy(k), span(a, b) = (l, t, r, b) round cards a..b-1, edge_x(v) = x at v cards along a single row; .w, .h"""
    z = 18

    def __init__(self, x, y, n, cols, t_in, steps=(), w=150, gap=20, order=None, t_out=None, z=None, sfx=True, **style):
        super().__init__(t_in, t_out, z, sfx)
        self.st = kit._style(style)
        self.x, self.y, self.n, self.cols, self.cw, self.ch, self.gap = x, y, n, cols, w, w / 1.586, gap
        self.count = int(math.ceil(n - 1e-9))
        self.rows = (self.count + cols - 1) // cols
        self.steps = [dict(s) for s in steps]
        self.w, self.h = cols * (w + gap) - gap, self.rows * (self.ch + gap) - gap
        order = list(order) if order is not None else list(range(self.count))
        self.rank = {k: i for i, k in enumerate(order)}

    def xy(self, k):
        row, col = divmod(k, self.cols)
        return (self.x - self.w / 2 + col * (self.cw + self.gap) + self.cw / 2, self.y - self.h / 2 + row * (self.ch + self.gap) + self.ch / 2)

    def span(self, a, b):
        pts = [self.xy(k) for k in range(a, b)]
        return (min(p[0] for p in pts) - self.cw / 2, min(p[1] for p in pts) - self.ch / 2,
                max(p[0] for p in pts) + self.cw / 2, max(p[1] for p in pts) + self.ch / 2)

    def edge_x(self, v):
        k = int(v)
        return self.x - self.w / 2 + k * (self.cw + self.gap) + (v - k) * self.cw

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w / 2 - 250, self.y - self.h / 2 - 250, self.x + self.w / 2 + 250, self.y + self.h / 2 + 250)

    def cues(self):
        return [("shimmer", s["t"], 0.35, {}) for s in self.steps if s.get("sfx", True)] if self.sfx else []

    def _card(self, c, rect, state, a):
        W, H = rect.width(), rect.height()
        rr = skia.RRect.MakeRectXY(rect, H * 0.11, H * 0.11)
        acc = self.st.accent
        body, band, row, edge = {"member": (PAPER, acc, (176, 172, 164), None),
                                 "paid": (acc, kit.shade_of(acc, 0.62), (255, 255, 255), None),
                                 "exec": ((46, 46, 52), acc, (120, 120, 128), (176, 176, 184)),
                                 "plain": (PAPER, (150, 150, 156), (176, 172, 164), None)}[state]
        c.drawRRect(rr, paint(body, a))
        c.save(); c.clipRRect(rr, True)
        c.drawRect(skia.Rect.MakeXYWH(rect.left(), rect.top(), W, H * 0.3), paint(band, a))
        c.drawRect(skia.Rect.MakeXYWH(rect.left() + W * 0.12, rect.top() + H * 0.46, W * 0.2, H * 0.36), paint(row, 0.55 * a))
        for j, fr in enumerate((0.46, 0.34)):
            c.drawRect(skia.Rect.MakeXYWH(rect.left() + W * 0.4, rect.top() + H * (0.5 + 0.2 * j), W * fr, H * 0.1), paint(row, 0.6 * a))
        c.restore()
        if edge is not None:
            c.drawRRect(rr, paint(edge, 0.9 * a, stroke=max(4.0, H * 0.05)))

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0 or t < self.t_in:
            return
        st = self.st
        for k in range(self.count):
            x, y = self.xy(k)
            rect = skia.Rect.MakeXYWH(x - self.cw / 2, y - self.ch / 2, self.cw, self.ch)
            end = min(1.0, self.n - k)                                          # the last card may be cut
            layers = []
            for s in self.steps:
                lo, hi = max(s["a"], k), min(s["b"], k + 1)
                if hi - lo <= 1e-6:
                    continue
                pos = clamp((self.rank.get(k, k) - s["a"]) / max(1e-6, s["b"] - s["a"]))
                u = ramp(t, s["t"] + s.get("dur", 0.5) * pos, s.get("fade", 0.22))
                if u > 0:
                    layers.append((lo - k, hi - k, s["state"], u))
            cuts = sorted({0.0, end} | {v for l in layers for v in l[:2] if v < end})
            oa = a * ramp(t, self.t_in + 0.004 * k, 0.25)
            c.save(); c.clipRect(skia.Rect.MakeXYWH(rect.left() - 8, rect.top() - 8, self.cw * end + (16 if end >= 1 else 8), self.ch + 16))
            solid = 0.0
            for f0, f1 in zip(cuts, cuts[1:]):
                stack = []                                                      # [state, alpha] bottom to top for this slice
                for lo, hi, state, u in layers:
                    if lo <= f0 + 1e-9 and hi >= f1 - 1e-9:
                        if state == "out":
                            stack = [[s_, a_ * (1 - u)] for s_, a_ in stack]
                        else:
                            stack.append([state, u])
                if not stack:
                    continue
                c.save(); c.clipRect(skia.Rect.MakeLTRB(rect.left() + self.cw * f0, rect.top() - 8, rect.left() + self.cw * f1, rect.bottom() + 8))
                cover = 0.0
                for state, al in stack:
                    if al > 0.01:
                        self._card(c, rect, state, a * al)
                        cover = max(cover, al)
                c.restore()
                solid += cover * (f1 - f0) / max(end, 1e-6)
            if solid < 0.98 and oa > 0:                                         # the dashed outline shows wherever no card is
                dp = paint(st.mute, 0.6 * oa * (1 - solid), stroke=6)
                dp.setPathEffect(skia.DashPathEffect.Make([20, 15], 0))
                c.drawRRect(skia.RRect.MakeRectXY(rect, self.ch * 0.11, self.ch * 0.11), dp)
            c.restore()


class Quad(Item):
    """A flat translucent area with four corners that wipes on from its first edge to its last: the funnel between a
    part of one bar and a part of another.  Quad([(x, y) top left, top right, bottom right, bottom left], t_in, dur=0.7,
    rgb=None, alpha=0.2, edge=10)   edge = width of the two side lines (0 = none)."""
    z = 16

    def __init__(self, pts, t_in, dur=0.7, rgb=None, alpha=0.2, edge=10, t_out=None, z=None, sfx=False, **style):
        super().__init__(t_in, t_out, z, sfx)
        self.st = kit._style(style)
        self.pts, self.dur, self.alpha, self.edge = [tuple(p) for p in pts], dur, alpha, edge
        self.rgb = rgb if rgb is not None else self.st.ink

    def bounds(self, res):
        xs = [p[0] for p in self.pts]; ys = [p[1] for p in self.pts]
        return skia.Rect.MakeLTRB(min(xs) - 200, min(ys) - 200, max(xs) + 200, max(ys) + 200)

    def cues(self):
        return [("whoosh", self.t_in, 0.3, {})] if self.sfx else []

    def draw(self, c, res, t):
        u = ease_in_out(ramp(t, self.t_in, self.dur)); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        (ax, ay), (bx, by), (cx, cy), (dx, dy) = self.pts
        ex, ey = ax + (dx - ax) * u, ay + (dy - ay) * u                         # the left edge, as far as it has come
        fx, fy = bx + (cx - bx) * u, by + (cy - by) * u
        p = skia.Path(); p.moveTo(ax, ay); p.lineTo(bx, by); p.lineTo(fx, fy); p.lineTo(ex, ey); p.close()
        c.drawPath(p, paint(self.rgb, self.alpha * a))
        if self.edge:
            lp = paint(self.rgb, 0.75 * a, stroke=self.edge)
            c.drawLine(ax, ay, ex, ey, lp); c.drawLine(bx, by, fx, fy, lp)


class Wheel(Item):
    """The flywheel. A heavy rim with bolts, spokes and a hub that REALLY turn (the turning is the point), and around
    it fixed STAGES, clockwise from 12 o'clock: each stage lights on its cue (a disc on the rim and its label outside
    the rim), and the piece of rim to the next stage turns to the accent colour with an arrowhead (`t_arc`, default:
    0.35 s before the next stage lights; the last stage's arc leads back to the first).
        Wheel(x, y, r, stages=[dict(label="LOW PRICES", t=.., t_arc=..), ...], t_in=.., spin=[(t, deg_per_s), ...],
              size=160, width=None, labels=True)
    spin = speed keys (degrees per second, clockwise): linear between keys, the first held before, the last after.
    width = rim thickness (default 0.17 r).  labels=False: no type (a small wheel mark).  stop_xy(k) = a stage's
    place on the rim;  label_y(k) = its label's baseline."""
    z = 22

    def __init__(self, x, y, r, stages=(), t_in=0.0, spin=((0.0, 20.0),), size=160, width=None, labels=True, spokes=6, rgb=None, ink=None,
                 t_out=None, z=None, sfx=True, **style):
        super().__init__(t_in, t_out, z, sfx)
        self.st = kit._style(style)
        self.x, self.y, self.r, self.size, self.labels, self.nsp = x, y, r, size, labels, spokes
        self.wd = width or r * 0.17
        self.stages = [dict(s) for s in stages]
        self.rgb = rgb if rgb is not None else self.st.accent
        self.ink = ink if ink is not None else self.st.ink
        n = len(self.stages)
        for k, s in enumerate(self.stages):
            if "t_arc" not in s and n > 1:
                s["t_arc"] = self.stages[(k + 1) % n]["t"] - 0.35
        self.spin = sorted((float(a), float(b)) for a, b in spin)
        self.cum = [0.0]
        for (t0, w0), (t1, w1) in zip(self.spin, self.spin[1:]):
            self.cum.append(self.cum[-1] + (w0 + w1) / 2 * (t1 - t0))

    def angle(self, t):
        """(degrees turned, speed) at time t."""
        sp = self.spin
        if t <= sp[0][0]:
            return sp[0][1] * (t - sp[0][0]), sp[0][1]
        for i, ((t0, w0), (t1, w1)) in enumerate(zip(sp, sp[1:])):
            if t <= t1:
                d = t - t0; k = (w1 - w0) / max(1e-6, t1 - t0)
                return self.cum[i] + w0 * d + 0.5 * k * d * d, w0 + k * d
        return self.cum[-1] + sp[-1][1] * (t - sp[-1][0]), sp[-1][1]

    def stop_xy(self, k):
        th = math.radians(-90 + k * 360.0 / max(1, len(self.stages)))
        return self.x + math.cos(th) * self.r, self.y + math.sin(th) * self.r

    def label_y(self, k):
        th = math.radians(-90 + k * 360.0 / max(1, len(self.stages)))
        s = math.sin(th)
        if s < -0.5:
            return self.y - self.r - self.wd * 0.5 - self.size * 0.5
        if s > 0.5:
            return self.y + self.r + self.wd * 0.5 + self.size * 1.08
        return self.y + math.sin(th) * self.r + self.size * 0.36

    def bounds(self, res):
        R = self.r + self.wd + (self.size * 7 if self.labels else 0) + 250
        return skia.Rect.MakeLTRB(self.x - R, self.y - R, self.x + R, self.y + R)

    def cues(self):
        if not self.sfx:
            return []
        out = [("pop", s["t"], 0.5, {}) for s in self.stages if self.labels]
        for (t0, w0), (t1, w1) in zip(self.spin, self.spin[1:]):
            if w1 - w0 >= 150:
                out.append(("whoosh", t0, 0.4, {}))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        x, y, r, wd, n = self.x, self.y, self.r, self.wd, len(self.stages)
        ang, speed = self.angle(t)
        grow = 0.9 + 0.1 * ease_out_back(ramp(t, self.t_in, 0.5), 1.2)
        c.save(); c.translate(x, y); c.scale(grow, grow)
        c.drawCircle(wd * 0.12, wd * 0.3, r, paint((0, 0, 0), 0.5 * a, stroke=wd * 1.1, blur=wd * 0.5))             # shadow on the floor
        steel, pale = (88, 88, 96), (176, 176, 184)
        # ---- the part that turns: spokes, hub, the bolts on the rim
        c.save(); c.rotate(ang)
        blur = clamp((abs(speed) - 110) / 260)                                  # fast: the spokes smear
        for j in range(self.nsp):
            c.save(); c.rotate(j * 360.0 / self.nsp)
            if blur > 0:
                for q in range(1, 5):
                    c.save(); c.rotate(-q * speed * 0.011)
                    c.drawLine(r * 0.2, 0, r - wd * 0.55, 0, paint(pale, 0.16 * a * blur * (1 - q / 5), stroke=wd * 0.3))
                    c.restore()
            sp = paint(pale, a * (1 - 0.35 * blur), stroke=wd * 0.3); sp.setStrokeCap(skia.Paint.kButt_Cap)
            c.drawLine(r * 0.14, 0, r - wd * 0.5, 0, sp)
            c.restore()
        c.restore()
        c.drawCircle(0, 0, r, paint(steel, a, stroke=wd))                        # the rim
        c.drawCircle(0, 0, r + wd / 2, paint(pale, 0.8 * a, stroke=max(5.0, wd * 0.07)))
        c.drawCircle(0, 0, r - wd / 2, paint(pale, 0.55 * a, stroke=max(4.0, wd * 0.05)))
        c.save(); c.rotate(ang)
        nb = self.nsp * 2
        for j in range(nb):
            th = math.radians(j * 360.0 / nb + 15)
            c.drawCircle(math.cos(th) * r, math.sin(th) * r, wd * 0.11, paint((30, 30, 34), 0.9 * a))
        wp = paint(self.ink, 0.95 * a, stroke=wd * 0.5); wp.setStrokeCap(skia.Paint.kButt_Cap)           # one white mark: the turning reads
        oval_in = skia.Rect.MakeLTRB(-r + wd * 0.02, -r + wd * 0.02, r - wd * 0.02, r - wd * 0.02)
        c.drawArc(oval_in, -4 - 22 * blur, 8 + 22 * blur, False, wp)
        c.drawCircle(0, 0, r * 0.17, paint(pale, a)); c.drawCircle(0, 0, r * 0.17, paint((30, 30, 34), 0.5 * a, stroke=max(4.0, wd * 0.06)))
        c.drawCircle(0, 0, r * 0.06, paint((30, 30, 34), a))
        c.restore()
        # ---- the fixed stages: arcs on the rim, discs, labels
        oval = skia.Rect.MakeLTRB(-r, -r, r, r)
        step = 360.0 / max(1, n)
        gap = math.degrees(math.asin(min(0.9, wd * 0.95 / r)))
        for k, s in enumerate(self.stages):
            a0 = -90 + k * step
            if n > 1:
                u = ease_in_out(ramp(t, s["t_arc"], 0.5))
                if u > 0:
                    sweep = (step - 2 * gap) * u
                    c.drawArc(oval, a0 + gap, sweep, False, paint(self.rgb, 0.22 * a * self.st.glow, stroke=wd * 1.3, blur=wd * 0.5))
                    ap = paint(self.rgb, a, stroke=wd * 0.56); ap.setStrokeCap(skia.Paint.kButt_Cap)
                    c.drawArc(oval, a0 + gap, sweep, False, ap)
                    th = math.radians(a0 + gap + sweep)
                    hx, hy = math.cos(th) * r, math.sin(th) * r
                    hd = wd * 0.8 * clamp(u * 3)
                    p = skia.Path()
                    for da in (0.0, 2.35, -2.35):
                        q = (hx + math.cos(th + math.pi / 2 + da) * hd, hy + math.sin(th + math.pi / 2 + da) * hd)
                        (p.moveTo if da == 0.0 else p.lineTo)(*q)
                    p.close(); c.drawPath(p, paint(self.rgb, a))
            th = math.radians(a0)
            dx, dy = math.cos(th) * r, math.sin(th) * r
            su = ramp(t, s["t"], 0.28)
            c.drawCircle(dx, dy, wd * 0.62, paint((30, 30, 34), a)); c.drawCircle(dx, dy, wd * 0.62, paint(pale, 0.7 * a, stroke=max(5.0, wd * 0.08)))
            if su > 0:
                pulse = 1 - ease_out_cubic(ramp(t, s["t"], 0.7))
                c.drawCircle(dx, dy, wd * (0.62 + 1.4 * (1 - pulse)), paint(self.ink, 0.5 * a * pulse, stroke=wd * 0.12))
                c.drawCircle(dx, dy, wd * 0.62 * ease_out_back(su), paint(self.ink, a))
            if self.labels and s.get("label") and su > 0:
                cs, sn = math.cos(th), math.sin(th)
                if abs(sn) > 0.5:
                    lx, al = dx, "center"
                else:
                    lx, al = dx + (wd * 0.5 + self.size * 0.55) * (1 if cs > 0 else -1), ("left" if cs > 0 else "right")
                kit.put(c, res, s["label"], lx, self.label_y(k) - y, self.size, self.ink, a * su, "cond", 0.05, al, None, self.st.shadow)
        c.restore()


class Shelf(Item):
    """A steel rack seen from the front, in line: two uprights, `levels` shelves and cartons standing on each, popping
    on from the left. A few big cartons (per=3) or crowded with tiny ones (per=14, rows=3): range, not a count.
    Shelf(x, y, w, h, t_in, levels=3, per=3, rows=1, dur=0.8, rgb=None, mix=None, seed=4)
    (x, y) = centre. mix = colours to pick the cartons from at random (default: all rgb).  box(level, i, row=0) =
    (l, t, r, b) of a carton (level 0 = the top shelf, row 0 = standing on the shelf)."""
    z = 18

    def __init__(self, x, y, w, h, t_in, levels=3, per=3, rows=1, dur=0.8, rgb=None, mix=None, seed=4, line=12, t_out=None, z=None, sfx=True,
                 **style):
        super().__init__(t_in, t_out, z, sfx)
        self.st = kit._style(style)
        self.x, self.y, self.w, self.h, self.levels, self.per, self.rows, self.dur, self.line = x, y, w, h, levels, per, rows, dur, line
        self.rgb = rgb if rgb is not None else self.st.ink
        rng = np.random.default_rng(seed)
        mix = list(mix) if mix else [self.rgb]
        self.cols = [[[mix[int(rng.integers(len(mix)))] for _ in range(per)] for _ in range(rows)] for _ in range(levels)]
        self.lh = h / levels
        pad = w * 0.045
        self.gap = max(8.0, (w - 2 * pad) / per * 0.09)
        self.bw = (w - 2 * pad - (per - 1) * self.gap) / per
        self.bh = (self.lh * 0.8 - (rows - 1) * self.gap * 0.5) / rows
        self.pad = pad

    def box(self, level, i, row=0):
        l = self.x - self.w / 2 + self.pad + i * (self.bw + self.gap)
        b = self.y - self.h / 2 + (level + 1) * self.lh - self.line - row * (self.bh + self.gap * 0.5)
        return l, b - self.bh, l + self.bw, b

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w / 2 - 250, self.y - self.h / 2 - 250, self.x + self.w / 2 + 250, self.y + self.h / 2 + 300)

    def cues(self):
        return [("pencil", self.t_in, 0.4, {}), ("pop", self.t_in + 0.25, 0.4, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t)
        u = ease_out_cubic(ramp(t, self.t_in, 0.5))
        if a <= 0 or u <= 0:
            return
        l, r, top, bot = self.x - self.w / 2, self.x + self.w / 2, self.y - self.h / 2, self.y + self.h / 2
        lp = paint(self.st.mute, a, stroke=self.line); lp.setStrokeCap(skia.Paint.kSquare_Cap)
        for xx in (l, r):
            c.drawLine(xx, bot + 40, xx, bot + 40 - (bot + 40 - top) * u, lp)
        for k in range(self.levels):
            yy = top + (k + 1) * self.lh
            c.drawLine(l, yy, l + (r - l) * u, yy, lp)
        total = self.levels * self.rows * self.per
        idx = 0
        for k in range(self.levels):
            for row in range(self.rows):
                for i in range(self.per):
                    bu = ramp(t, self.t_in + 0.2 + self.dur * idx / total, 0.22)
                    idx += 1
                    if bu <= 0:
                        continue
                    bl, bt, br, bb = self.box(k, i, row)
                    rgb = self.cols[k][row][i]
                    drop = (1 - ease_out_back(bu, 1.2)) * self.bh * 0.35
                    rect = skia.Rect.MakeLTRB(bl, bt - drop, br, bb - drop)
                    rad = min(12.0, self.bw * 0.08)
                    c.drawRRect(skia.RRect.MakeRectXY(rect, rad, rad), paint(rgb, a * clamp(bu * 2)))
                    c.drawRect(skia.Rect.MakeXYWH((bl + br) / 2 - self.bw * 0.07, rect.top(), self.bw * 0.14, self.bh), paint(kit.shade_of(rgb, 0.72), 0.8 * a * clamp(bu * 2)))
                    c.drawRect(skia.Rect.MakeXYWH(bl, rect.bottom() - self.bh * 0.1, self.bw, self.bh * 0.1), paint((0, 0, 0), 0.14 * a * clamp(bu * 2)))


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


# ====================================================================== added by stage 4 (chapter 6)

class Rolls(Item):
    """n paper rolls seen from above, in a grid: each a disc with a dark core. They pop on in grey (row by row) and a
    sweep turns them white from t_use ("every one of them gets used").
    Rolls(x, y, n, cols, t_in, r=70, gap=22, dur=0.5, t_use=None, use_dur=0.7, rgb=None, dim=(128, 126, 124))
    (x, y) = centre of the grid;  .w, .h = its size."""
    z = 18

    def __init__(self, x, y, n, cols, t_in, r=70, gap=22, dur=0.5, t_use=None, use_dur=0.7, rgb=None, dim=(128, 126, 124), t_out=None, z=None,
                 sfx=True, **style):
        super().__init__(t_in, t_out, z, sfx)
        self.st = kit._style(style)
        self.x, self.y, self.n, self.cols, self.r, self.gap, self.dur = x, y, n, cols, r, gap, dur
        self.t_use, self.use_dur, self.dim = t_use, use_dur, dim
        self.rgb = rgb if rgb is not None else self.st.ink
        self.rows = (n + cols - 1) // cols
        self.w, self.h = cols * 2 * r + (cols - 1) * gap, self.rows * 2 * r + (self.rows - 1) * gap

    def xy(self, k):
        p = 2 * self.r + self.gap
        return self.x - self.w / 2 + self.r + (k % self.cols) * p, self.y - self.h / 2 + self.r + (k // self.cols) * p

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w / 2 - 200, self.y - self.h / 2 - 200, self.x + self.w / 2 + 200, self.y + self.h / 2 + 200)

    def cues(self):
        out = [("pop", self.t_in, 0.4, {})]
        if self.t_use is not None:
            out.append(("ticks", self.t_use, 0.35, {}))
        return out

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0 or t < self.t_in:
            return
        for k in range(self.n):
            u = ramp(t, self.t_in + self.dur * k / self.n, 0.22)
            if u <= 0:
                continue
            x, y = self.xy(k)
            s = ease_out_back(u, 1.4)
            v = ramp(t, self.t_use + self.use_dur * k / self.n, 0.18) if self.t_use is not None else 0.0
            col = tuple(self.dim[i] + (self.rgb[i] - self.dim[i]) * v for i in range(3))
            if v > 0:
                c.drawCircle(x, y, self.r * 1.25, paint(self.rgb, 0.10 * a * v * self.st.glow, blur=self.r * 0.5))
            c.drawCircle(x, y, self.r * s, paint(col, a * clamp(u * 2)))
            c.drawCircle(x, y, self.r * 0.70 * s, paint((0, 0, 0), 0.10 * a, stroke=self.r * 0.07))       # the wound paper
            c.drawCircle(x, y, self.r * 0.36 * s, paint((24, 24, 26), a * clamp(u * 2)))                 # the core
            c.drawCircle(x, y, self.r * 0.36 * s, paint((120, 104, 84), 0.9 * a * clamp(u * 2), stroke=self.r * 0.09))


class Tub(Item):
    """A big tub seen from the side, in white line: tapered body, a rim, a handle. It is filled (pale) up to `level`;
    from t_waste the lower `waste` share of the filling goes dark and hatched: the part that is thrown away.
    Tub(x, y, w, h, t_in, level=0.86, waste=0.6, t_waste=None, dur=0.6, width=16)   (x, y) = centre.
    A pictogram (rule 7: say ILLUSTRATION next to it); no brand and no quantity is drawn."""
    z = 18

    def __init__(self, x, y, w, h, t_in, level=0.86, waste=0.6, t_waste=None, dur=0.6, width=16, rgb=None, fill=(196, 194, 190), t_out=None,
                 z=None, sfx=True, **style):
        super().__init__(t_in, t_out, z, sfx)
        self.st = kit._style(style)
        self.x, self.y, self.w, self.h, self.level, self.waste, self.t_waste, self.dur, self.wd = x, y, w, h, level, waste, t_waste, dur, width
        self.rgb = rgb if rgb is not None else self.st.ink
        self.fill = fill

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w / 2 - 300, self.y - self.h / 2 - 400, self.x + self.w / 2 + 300, self.y + self.h / 2 + 300)

    def cues(self):
        out = [("pop", self.t_in, 0.5, {})] if self.sfx else []
        if self.sfx and self.t_waste is not None:
            out.append(("slide", self.t_waste, 0.4, {}))
        return out

    def _body(self):
        W, H = self.w, self.h
        tw, bw = W * 0.5, W * 0.39                              # half widths at the top and at the bottom
        p = skia.Path()
        p.moveTo(-tw, -H / 2); p.lineTo(tw, -H / 2); p.lineTo(bw, H / 2 - 40); p.quadTo(bw, H / 2, bw - 40, H / 2)
        p.lineTo(-bw + 40, H / 2); p.quadTo(-bw, H / 2, -bw, H / 2 - 40); p.close()
        return p

    def draw(self, c, res, t):
        u = ramp(t, self.t_in, 0.35); a = self.fade(t) * clamp(u * 2)
        if a <= 0:
            return
        W, H = self.w, self.h
        s = ease_out_back(u, 1.2)
        body = self._body()
        c.save(); c.translate(self.x, self.y); c.scale(s, s)
        c.save(); c.clipPath(body, skia.ClipOp.kIntersect, True)
        top = -H / 2 + H * (1 - self.level)
        c.drawRect(skia.Rect.MakeLTRB(-W / 2, top, W / 2, H / 2), paint(self.fill, a))
        if self.t_waste is not None:
            v = ease_out_cubic(ramp(t, self.t_waste, self.dur))
            if v > 0:
                wt = H / 2 - (H / 2 - top) * self.waste * v
                c.drawRect(skia.Rect.MakeLTRB(-W / 2, wt, W / 2, H / 2), paint((58, 58, 62), a))
                c.save(); c.clipRect(skia.Rect.MakeLTRB(-W / 2, wt, W / 2, H / 2))
                hp = paint((120, 120, 126), 0.8 * a, stroke=9)
                for k in range(-10, 30):
                    c.drawLine(-W / 2 + k * 70, H / 2, -W / 2 + k * 70 + H, -H / 2, hp)
                c.restore()
                c.drawLine(-W / 2, wt, W / 2, wt, paint(self.rgb, a, stroke=8))
        c.restore()
        lp = paint(self.rgb, a, stroke=self.wd); lp.setStrokeJoin(skia.Paint.kRound_Join); lp.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawPath(body, lp)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-W * 0.54, -H / 2 - 62, W * 0.54, -H / 2 + 8), 24, 24), paint((34, 34, 38), a))      # the rim
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-W * 0.54, -H / 2 - 62, W * 0.54, -H / 2 + 8), 24, 24), lp)
        hd = skia.Path(); hd.moveTo(-W * 0.5, -H / 2 + 60); hd.cubicTo(-W * 0.36, H * 0.18, W * 0.36, H * 0.18, W * 0.5, -H / 2 + 60)       # the handle, hanging
        c.drawPath(hd, paint(self.rgb, 0.55 * a, stroke=self.wd * 0.6))
        c.restore()
