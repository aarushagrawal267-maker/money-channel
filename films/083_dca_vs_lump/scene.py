"""083 LUMP SUM VS DOLLAR-COST AVERAGING: WHICH WINS MORE?  Vertical Short (1080x1920), paper look, blue-ink accent.
Remake of 039_dca_vs_lump: every number comes from pipeline/specs/039_dca_vs_lump.py (re-checked below).

One light desk, one camera, six clusters in two rows; the camera snakes through them (down, right, up, right,
down, along thin dashed arrows) and pulls back over the whole desk.

    HOOK  question, floor photo,        STUDY  Vanguard, 1976-2022,           THE CATCH  a fall right after:
          68%: which side won?    ^            100 dots: 68 blue        ->               one buy at the top,
          WHY? stocks > cash      |            (lump sum ahead)                          monthly buys lower
      |                           |                                                   |
      v                                                                               v
    THE CHART  $12,000, a pile of 12;   OUR EXAMPLE  +7% in 12 months:        HISTORY'S RANKING  three rungs:
          on one 12-month calendar ->         $12,840 vs $12,450,                   1 lump sum  (68%)
          strip: a full blue block             the sliver = about +$390              2 monthly parts  (69%)
          (all in on day 1) and a gold                                               3 waiting in cash (struck out)
          staircase ($1,000 a month);                                                every payday -> invested
          the grey triangle = cash waiting

The centrepiece is the chart: both ways of investing the same $12,000 drawn on the same grid (one block =
$1,000 invested for one month). The lump sum fills the grid; the monthly plan is a staircase, and the empty
triangle above it is the money that waited in cash.

World units are 4K px at zoom 1; a vertical frame at zoom z shows 3840/z x 6827/z. kit.Cam keeps every hero
in the top 70 % / left 88 % of the frame; kit.CaptionBand keeps the caption band clean. Every time comes from
the voice (kit.Timing: heard word times), so a new take re-times the film.

Items written here (not in the kit; all reusable): MoneyGrid (a grid of unit blocks filled column by column:
a full block, a staircase, a hatched "missing" area), Pile (a stack of slabs that later flies into place),
CalStrip (tear-off calendar pages), DotGrid (a 100-dot share field), DropChart (a schematic price line with
buy points), Rung + Chev (a ranking ladder), Dash (a dashed guide line). Veil is copied from 080, Slip from 082.
In build_film: view() (a camera key by the frame's TOP edge, for shots cut cleanly between two rows of a cluster)
and zfit() (the zoom at which a height fills the top 70 % of the frame).
"""
import math
import pathlib
import sys

import skia

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "_kit"))    # films/_kit
import kit                                                                       # noqa: E402
from kit import Cam, CaptionBand, HBars, Num, Tag, Timing, Txt, end_card, fit, put  # noqa: E402
from engine import (Film, Item, PenMark, Print, Stamp, clamp, draw_text, drop_anim, ease_in_out, ease_out_back,  # noqa: E402
                    ease_out_cubic, paint, paper_fill, ramp, text_width, tile_image)

# ------------------------------------------------------------------ facts: copied from pipeline/specs/039_dca_vs_lump.py
# Vanguard research, Finlay & Zorn, "Cost averaging: Invest now or temporarily hold your cash?", February 2023.
# Figure 2: lump sum beat cost averaging 68% of the time; cost averaging beat staying in cash 69% of the time.
# Basis: MSCI World Index returns 1976-2022, 100% equity, a lump sum vs. three equal monthly parts, wealth
# compared after one year on a rolling basis.
LS_BEATS_CA = 68                                   # %
CA_BEATS_CASH = 69                                 # %
STUDY_FROM, STUDY_TO = 1976, 2022
# illustration (computed): $12,000 now vs. $1,000 at the start of each month, steady 7% a year, uninvested
# cash earns nothing (same simplification as the Vanguard paper), value after 12 months.
TOTAL, MONTHS, ANNUAL = 12_000, 12, 0.07
_g = (1 + ANNUAL) ** (1 / 12)
LUMP = TOTAL * (1 + ANNUAL)
MONTHLY = sum(TOTAL / MONTHS * _g ** (MONTHS - k) for k in range(MONTHS))
AHEAD = LUMP - MONTHLY
STEP = TOTAL / MONTHS

assert abs(LS_BEATS_CA / 100 - 2 / 3) < 0.02                 # "two-thirds of the time"
assert abs(LUMP - 12_840) < 1e-6                             # $12,840
assert 12_440 < MONTHLY < 12_460 and round(MONTHLY) == 12_450  # about $12,450
assert 385 < AHEAD < 395 and round(AHEAD, -1) == 390         # "about three hundred ninety dollars ahead"
assert round(LUMP) - round(MONTHLY) == 390                   # the two numbers on screen differ by the number on screen
assert STEP == 1_000                                         # "a thousand a month"

# ------------------------------------------------------------------ the look
LOOK = "paper"
INK = (20, 28, 46)                                 # brand navy as the ink on a light desk
BLUE = (28, 82, 196)                               # the one accent (blue ink): the lump sum, the payoff
BLUE_D = (18, 56, 150)
GOLDF = (238, 180, 40)                             # gold as a fill: the monthly steps
GOLDT = (150, 100, 0)                              # gold dark enough to be type on paper
GREY = (150, 144, 134)                             # cash
GREYT = (92, 86, 78)
RED = (196, 40, 32)                                # the pen: catches and crossings-out
WHITE = (255, 253, 248)
CASHF = (172, 166, 154)                            # a slab of cash before it is invested

# ------------------------------------------------------------------ the board: 3 columns x 2 rows
X1, X2, X3 = -4500, 0, 4500
COLW = 3400
ROW1, ROW2 = -3000, 3600
CW, RH = 270, 92                                   # one block of the chart: $1,000 for one month
GW, GH = CW * MONTHS, RH * 12
FH = kit.FORMATS["short"]["fh"]                    # world px a vertical frame shows top to bottom at zoom 1


def lerp(a, b, u):
    return tuple(int(x + (y - x) * clamp(u)) for x, y in zip(a, b))


def slab(c, x, y, w, h, rgb, a, r=None):
    """One unit block: a rounded slab with a soft shadow, a lighter top and a darker edge. (x, y) = centre."""
    if a <= 0:
        return
    r = min(h, w) * 0.24 if r is None else r
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h), r, r)
    c.save(); c.translate(5, 9); c.drawRRect(rr, paint((40, 30, 20), 0.16 * a, blur=9)); c.restore()
    c.drawRRect(rr, paint(rgb, a))
    hi = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - w / 2 + 8, y - h / 2 + 6, w - 16, h * 0.3), r * 0.6, r * 0.6)
    c.drawRRect(hi, paint((255, 255, 255), 0.2 * a))
    c.drawRRect(rr, paint(kit.shade_of(rgb, 0.72), 0.9 * a, stroke=5))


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


class Slip(Item):
    """A strip of paper that drops onto the board: something light for a Stamp to land on when what is
    under it is dark (a photo). (x, y) = centre. From 082."""
    z = 55

    def __init__(self, x, y, w, h, t_in, rot=0.0, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.w, self.h, self.rot = x, y, w, h, rot

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w, self.y - self.w, self.x + self.w, self.y + self.w)

    def cues(self):
        return [("slide", self.t_in, 0.5, {})]

    def draw(self, c, res, t):
        s, a, lift = drop_anim(t, self.t_in, 0.3)
        a *= self.fade(t)
        if a <= 0:
            return
        r = skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, self.w, self.h)
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot + 2.5 * lift); c.scale(s, s)
        c.drawRect(r.makeOffset(10, 22 + 50 * lift), paint((0, 0, 0), 0.45 * a, blur=20 + 40 * lift))
        c.drawRect(r, paint(WHITE, a))
        paper_fill(c, res, r, 0.5 * a, 1.0)
        c.restore()


class MoneyGrid(Item):
    """A grid of unit blocks (cols x rows; here one block = $1,000 invested for one month). Column k holds
    filled(k) blocks, counted from the bottom, which pop in at t_cols[k] (a short stagger up the column).
    Every cell has a faint slot from t_in. hatch_t: the cells that stay empty are washed and hatched from
    left to right (the money that is not there). skip = columns another item draws (a Pile flying in).
    (x0, y0) = top left.  cell(k, j) -> centre of the j-th block from the bottom of column k."""
    z = 20

    def __init__(self, x0, y0, cols, rows, cw, rh, filled, t_cols, t_in, rgb, slot_rgb=GREY, skip=(), row_stagger=0.012,
                 hatch_t=None, hatch_rgb=GREY, hatch_dur=0.7, sound="tick", slots=True, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.slots = slots
        self.x0, self.y0, self.cols, self.rows, self.cw, self.rh = x0, y0, cols, rows, cw, rh
        self.n = [filled(k) for k in range(cols)]
        self.t_cols, self.rgb, self.slot_rgb, self.skip, self.row_stagger = list(t_cols), rgb, slot_rgb, set(skip), row_stagger
        self.hatch_t, self.hatch_rgb, self.hatch_dur, self.sound = hatch_t, hatch_rgb, hatch_dur, sound
        p = skia.Path()
        for k in range(cols):
            if self.n[k] < rows:
                p.addRect(skia.Rect.MakeXYWH(x0 + k * cw, y0, cw, (rows - self.n[k]) * rh))
        self.empty = p

    def cell(self, k, j):
        return self.x0 + (k + 0.5) * self.cw, self.y0 + (self.rows - j - 0.5) * self.rh

    def rect(self):
        return skia.Rect.MakeXYWH(self.x0, self.y0, self.cols * self.cw, self.rows * self.rh)

    def bounds(self, res):
        return self.rect().makeOutset(200, 200)

    def cues(self):
        ts = [t for k, t in enumerate(self.t_cols) if k not in self.skip and self.n[k] > 0]
        if not ts:
            return []
        out = [("whoosh", min(ts), 0.35, {})] if self.sound == "whoosh" else [(self.sound, t, 0.45, {}) for t in ts]
        if self.hatch_t is not None:
            out.append(("pencil", self.hatch_t, 0.5, {"dur": round(self.hatch_dur, 2)}))
        return out

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        sa = a * ramp(t, self.t_in, 0.3)
        cw, rh = self.cw, self.rh
        if sa > 0 and self.slots:                                    # the empty slots
            sp = paint(self.slot_rgb, 0.55 * sa, stroke=6)
            for k in range(self.cols):
                x = self.x0 + k * cw
                for j in range(self.rows):
                    y = self.y0 + j * rh
                    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x + 9, y + 8, cw - 18, rh - 16), 16, 16), sp)
        if self.hatch_t is not None and t > self.hatch_t:            # the part that never fills
            u = ease_in_out(ramp(t, self.hatch_t, self.hatch_dur))
            r = self.rect()
            c.save()
            c.clipRect(skia.Rect.MakeLTRB(r.left(), r.top(), r.left() + r.width() * u, r.bottom()), skia.ClipOp.kIntersect, True)
            c.clipPath(self.empty, skia.ClipOp.kIntersect, True)
            c.drawRect(r, paint(self.hatch_rgb, 0.3 * a))
            hp = paint(self.hatch_rgb, 0.75 * a, stroke=9)
            x = r.left() - r.height()
            while x < r.right():
                c.drawLine(x, r.bottom(), x + r.height(), r.top(), hp); x += 74
            c.restore()
        for k in range(self.cols):
            if k in self.skip:
                continue
            for j in range(self.n[k]):
                tj = self.t_cols[k] + j * self.row_stagger
                ua = ramp(t, tj, 0.08) * a
                if ua <= 0:
                    break
                s = 0.6 + 0.4 * ease_out_back(ramp(t, tj, 0.22), 1.8)
                x, y = self.cell(k, j)
                slab(c, x, y, (cw - 16) * s, (rh - 14) * s, self.rgb, ua)


class Pile(Item):
    """A stack of n slabs that drops in at t_in and at t_fly flies, slab by slab, to the places in dst
    [(x, y, w, h)], changing colour on the way (the pile becomes the first column of a MoneyGrid).
    (x, y) = centre of the bottom slab."""
    z = 26

    def __init__(self, x, y, n, w, h, pitch, t_in, t_fly, dst, rgb0=CASHF, rgb1=BLUE, fly_dur=0.42, stagger=0.018,
                 t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.n, self.w, self.h, self.pitch = x, y, n, w, h, pitch
        self.t_fly, self.dst, self.rgb0, self.rgb1, self.fly_dur, self.stagger = t_fly, dst, rgb0, rgb1, fly_dur, stagger

    def bounds(self, res):
        xs = [self.x - self.w, self.x + self.w] + [d[0] - d[2] for d in self.dst] + [d[0] + d[2] for d in self.dst]
        ys = [self.y - self.n * self.pitch - 600, self.y + self.h] + [d[1] - d[3] for d in self.dst] + [d[1] + d[3] for d in self.dst]
        return skia.Rect.MakeLTRB(min(xs), min(ys), max(xs), max(ys))

    def cues(self):
        return [("drop", self.t_in + 0.1, 0.5, {}), ("whoosh", self.t_fly, 0.3, {})]

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        for i in range(self.n):
            ti = self.t_in + 0.03 * i
            ua = ramp(t, ti, 0.1) * a
            if ua <= 0:
                continue
            fall = 1 - ease_out_cubic(ramp(t, ti, 0.3))
            jx = (-14, 10, -6, 16, 0, -12, 8, -4, 14, -10, 6, 0)[i % 12]
            sx, sy = self.x + jx, self.y - i * self.pitch - fall * 420
            u = ease_in_out(ramp(t, self.t_fly + self.stagger * (self.n - 1 - i), self.fly_dur))
            dx, dy, dw, dh = self.dst[i]
            x, y = sx + (dx - sx) * u, sy + (dy - sy) * u - math.sin(math.pi * u) * 160
            w, h = self.w + (dw - self.w) * u, self.h + (dh - self.h) * u
            slab(c, x, y, w, h, lerp(self.rgb0, self.rgb1, u), ua)


class CalStrip(Item):
    """A row of tear-off calendar pages, numbered (labels), popping in left to right. (x0, y) = top left of
    the row; one page every `pitch`; page i's centre x = page_x(i)."""
    z = 22

    def __init__(self, x0, y, labels, pitch, w, h, t_in, stagger=0.04, head_rgb=RED, ink=INK, size=None, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x0, self.y, self.labels, self.pitch, self.w, self.h = x0, y, list(labels), pitch, w, h
        self.stagger, self.head_rgb, self.ink, self.size = stagger, head_rgb, ink, size or h * 0.56

    def page_x(self, i):
        return self.x0 + (i + 0.5) * self.pitch

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, self.y - 300, self.x0 + self.pitch * len(self.labels) + 200, self.y + self.h + 300)

    def cues(self):
        return [("shimmer", self.t_in, 0.3, {})]

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        W, H = self.w, self.h
        for i, lab in enumerate(self.labels):
            ti = self.t_in + self.stagger * i
            ua = ramp(t, ti, 0.1) * a
            if ua <= 0:
                continue
            u = ease_out_back(ramp(t, ti, 0.3), 1.6)
            c.save(); c.translate(self.page_x(i), self.y + H / 2); c.scale(0.7 + 0.3 * u, 0.7 + 0.3 * u)
            rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), 22, 22)
            c.save(); c.translate(6, 12); c.drawRRect(rr, paint((40, 30, 20), 0.22 * ua, blur=12)); c.restore()
            c.drawRRect(rr, paint(WHITE, ua))
            c.save(); c.clipRRect(rr, skia.ClipOp.kIntersect, True)
            c.drawRect(skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H * 0.26), paint(self.head_rgb, ua))
            c.restore()
            for sx in (-1, 1):
                c.drawCircle(sx * W * 0.24, -H / 2 + H * 0.13, H * 0.045, paint(WHITE, ua))
            c.drawRRect(rr, paint(kit.shade_of(GREY, 0.8), 0.8 * ua, stroke=5))
            draw_text(c, res, lab, 0, H * 0.26 / 2 + self.size * 0.36, self.size, "cond", self.ink, ua, 0.02, "center")
            c.restore()


class DotGrid(Item):
    """A share shown as dots: cols x rows rings pop in; the first k turn rgb_on at their times in t_fill
    (row by row from the top left), the others turn rgb_rest from t_rest. (x, y) = top left of the grid;
    pitch = centre to centre. width() / height() give its size."""
    z = 20

    def __init__(self, x, y, cols, rows, pitch, r, t_in, k, t_fill, t_rest=None, rgb_on=BLUE, rgb_rest=GOLDF, rgb_off=GREY,
                 t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.cols, self.rows, self.pitch, self.r, self.k = x, y, cols, rows, pitch, r, k
        self.t_fill, self.t_rest, self.rgb_on, self.rgb_rest, self.rgb_off = list(t_fill), t_rest, rgb_on, rgb_rest, rgb_off

    def width(self):
        return self.pitch * self.cols

    def height(self):
        return self.pitch * self.rows

    def pos(self, i):
        row, col = divmod(i, self.cols)
        return self.x + (col + 0.5) * self.pitch, self.y + (row + 0.5) * self.pitch

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 200, self.y - 200, self.width() + 400, self.height() + 400)

    def cues(self):
        out = [("shimmer", self.t_in, 0.3, {}), ("ticks", self.t_fill[0], 0.5, {})]
        if len(self.t_fill) > 30:
            out.append(("ticks", self.t_fill[len(self.t_fill) // 2], 0.5, {}))
        if self.t_rest is not None:
            out.append(("slide", self.t_rest, 0.35, {}))
        return out

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        r = self.r
        for i in range(self.cols * self.rows):
            ti = self.t_in + 0.004 * i
            ua = ramp(t, ti, 0.12) * a
            if ua <= 0:
                continue
            x, y = self.pos(i)
            if i < self.k:
                on, rgb = ramp(t, self.t_fill[i], 0.14), self.rgb_on
            else:
                on, rgb = (ramp(t, self.t_rest + 0.012 * (i - self.k), 0.16) if self.t_rest is not None else 0.0), self.rgb_rest
            if on < 1:
                c.drawCircle(x, y, r * 0.86 * ease_out_back(ramp(t, ti, 0.25), 1.6), paint(self.rgb_off, 0.7 * ua, stroke=9))
            if on > 0:
                pop = 1 + 0.25 * math.sin(math.pi * on) if on < 1 else 1.0
                c.drawCircle(x + 4, y + 8, r * pop, paint((40, 30, 20), 0.16 * ua * on, blur=8))
                c.drawCircle(x, y, r * pop, paint(rgb, ua * on))
                c.drawCircle(x - r * 0.28, y - r * 0.3, r * 0.26, paint((255, 255, 255), 0.22 * ua * on))


class DropChart(Item):
    """A SCHEMATIC price line (an illustration, never data) on a rail of n months, drawn on from t_in over
    `dur`: pts = [(u, v)] with u = 0..1 along the months and v = 0..1 up. One big dot buys at the first
    point, with a dashed line at that price across the chart; from t_dots, small dots (one per month) pop
    along the line, left to right; the wash between the dashed line and the price is the lump sum's loss
    on paper. (x, y) = top left of the plot; pt(u) -> world point on the line."""
    z = 18

    def __init__(self, x, y, w, h, pts, t_in, dur=1.5, t_dots=None, n=12, dot_stagger=0.05, line_rgb=INK, first_rgb=BLUE,
                 dot_rgb=GOLDF, loss_rgb=RED, rail_rgb=GREYT, note=kit.ILLUSTRATION, note_size=165, t_out=None, sfx=True):
        super().__init__(t_in - 0.3, t_out, None, sfx)
        self.x, self.y, self.w, self.h, self.pts, self.t0, self.dur = x, y, w, h, list(pts), t_in, dur
        self.t_dots, self.n, self.dot_stagger = t_dots, n, dot_stagger
        self.line_rgb, self.first_rgb, self.dot_rgb, self.loss_rgb, self.rail_rgb = line_rgb, first_rgb, dot_rgb, loss_rgb, rail_rgb
        self.note, self.note_size = note, note_size
        p = skia.Path(); p.moveTo(*self._w(*self.pts[0]))
        for q in self.pts[1:]:
            p.lineTo(*self._w(*q))
        self.path = p
        lv = self._w(0, self.pts[0][1])[1]
        f = skia.Path(p); f.lineTo(x + w, lv); f.lineTo(x, lv); f.close()
        self.loss = f

    def _w(self, u, v):
        return self.x + u * self.w, self.y + (1 - v) * self.h

    def v_at(self, u):
        pts = self.pts
        for (u0, v0), (u1, v1) in zip(pts, pts[1:]):
            if u <= u1:
                return v0 + (v1 - v0) * (u - u0) / max(1e-9, u1 - u0)
        return pts[-1][1]

    def pt(self, u):
        return self._w(u, self.v_at(u))

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 300, self.y - 300, self.w + 600, self.h + 800)

    def cues(self):
        out = [("pencil", self.t0, 0.5, {"dur": round(self.dur, 2)})]
        if self.t_dots is not None:
            out += [("tick", self.t_dots + self.dot_stagger * k, 0.45, {}) for k in range(1, self.n)]
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.25)
        if a <= 0:
            return
        x, y, w, h = self.x, self.y, self.w, self.h
        base = y + h
        c.drawLine(x, base, x + w, base, paint(self.rail_rgb, 0.9 * a, stroke=12))
        for k in range(self.n + 1):
            xx = x + w * k / self.n
            c.drawLine(xx, base, xx, base + 60, paint(self.rail_rgb, 0.9 * a, stroke=10))
        put(c, res, "MONTH 1", x, base + 60 + self.note_size * 1.15, self.note_size, self.rail_rgb, a, "cond", 0.06, "left", None, False)
        put(c, res, self.note, x + w, base + 60 + self.note_size * 1.15, self.note_size, self.rail_rgb, a, "cond", 0.06, "right", None, False)
        u = ramp(t, self.t0, self.dur)
        u = u * u * (3 - 2 * u) if u < 1 else 1.0
        if u <= 0:
            return
        fx, fy = self._w(*self.pts[0])
        reach = x + w * u
        dp = paint(self.first_rgb, 0.8 * a, stroke=10); dp.setPathEffect(skia.DashPathEffect.Make([60, 46], 0))
        c.drawLine(fx, fy, reach, fy, dp)
        c.save(); c.clipRect(skia.Rect.MakeLTRB(x - 100, y - 200, reach, base), skia.ClipOp.kIntersect, True)
        c.drawPath(self.loss, paint(self.loss_rgb, 0.11 * a))
        c.drawPath(self.path, paint(self.line_rgb, a, stroke=30))
        c.restore()
        hx, hy = self.pt(u)
        if u < 1:
            c.drawCircle(hx, hy, 40, paint(self.line_rgb, a))
        if self.t_dots is not None:
            for k in range(1, self.n):
                tk = self.t_dots + self.dot_stagger * k
                ua = ramp(t, tk, 0.08) * a
                if ua <= 0:
                    break
                px, py = self.pt(k / self.n)
                s = ease_out_back(ramp(t, tk, 0.25), 2.0)
                c.drawCircle(px, py, 74 * s, paint(WHITE, ua))
                c.drawCircle(px, py, 60 * s, paint(self.dot_rgb, ua))
                c.drawCircle(px, py, 60 * s, paint(kit.shade_of(self.dot_rgb, 0.7), ua, stroke=8))
        s = ease_out_back(ramp(t, self.t0, 0.3), 2.0)                # the one buy at the first price
        ring = ramp(t, self.t0, 0.8)
        if ring < 1:
            c.drawCircle(fx, fy, 105 * (1 + 2.2 * ease_out_cubic(ring)), paint(self.first_rgb, 0.6 * a * (1 - ring), stroke=14))
        c.drawCircle(fx, fy, 122 * s, paint(WHITE, a))
        c.drawCircle(fx, fy, 105 * s, paint(self.first_rgb, a))
        if self.t_dots is not None:
            d = ease_out_back(ramp(t, self.t_dots, 0.25), 2.0)
            if d > 0:
                c.drawCircle(fx, fy, 50 * d, paint(self.dot_rgb, a))


class Rung(Item):
    """One rung of a ranking: a paper slab with a colour band on the left carrying the rank, a title and
    an optional smaller line. dim_t: it steps back (crossed out by the scene). (x, y) = centre."""
    z = 14

    def __init__(self, x, y, w, h, rank, title, t_in, sub=None, rgb=BLUE, rank_rgb=WHITE, ink=INK, mute=GREYT, dim_t=None,
                 title_size=None, sub_size=None, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.w, self.h, self.rank, self.title, self.sub = x, y, w, h, rank, title, sub
        self.rgb, self.rank_rgb, self.ink, self.mute, self.dim_t = rgb, rank_rgb, ink, mute, dim_t
        self.ts = title_size or h * (0.44 if sub else 0.52)
        self.ss = sub_size or h * 0.25

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w / 2 - 200, self.y - self.h / 2 - 300, self.w + 400, self.h + 600)

    def cues(self):
        return [("pop", self.t_in, 0.7, {})]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.15)
        if a <= 0:
            return
        if self.dim_t is not None:
            a *= 1 - 0.5 * ramp(t, self.dim_t, 0.4)
        W, H = self.w, self.h
        u = ease_out_back(ramp(t, self.t_in, 0.4), 1.3)
        c.save(); c.translate(self.x, self.y + (1 - u) * 120); c.scale(0.94 + 0.06 * u, 0.94 + 0.06 * u)
        rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), 50, 50)
        c.save(); c.translate(8, 22); c.drawRRect(rr, paint((40, 30, 20), 0.26 * a, blur=30)); c.restore()
        c.drawRRect(rr, paint(WHITE, a))
        bw = H * 0.92
        c.save(); c.clipRRect(rr, skia.ClipOp.kIntersect, True)
        c.drawRect(skia.Rect.MakeXYWH(-W / 2, -H / 2, bw, H), paint(self.rgb, a))
        c.restore()
        c.drawRRect(rr, paint(self.rgb, a, stroke=16))
        draw_text(c, res, self.rank, -W / 2 + bw / 2, H * 0.66 * 0.36, H * 0.66, "cond", self.rank_rgb, a, 0.0, "center")
        tx = -W / 2 + bw + H * 0.22
        room = W - bw - H * 0.44
        ty = self.ts * 0.36 - (self.ss * 0.7 if self.sub else 0)
        put(c, res, self.title, tx, ty, self.ts, self.ink, a, "cond", 0.04, "left", None, False, max_w=room)
        if self.sub:
            put(c, res, self.sub, tx, ty + self.ss * 1.32, self.ss, self.mute, a * ramp(t, self.t_in + 0.15, 0.3), "cond", 0.05, "left",
                None, False, max_w=room)
        c.restore()


class Chev(Item):
    """Upward chevrons between two rungs of a ranking ("the one above came out ahead"). (x, y) = centre."""
    z = 16

    def __init__(self, x, y, size, t_in, n=2, rgb=BLUE, t_out=None, sfx=False):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.size, self.n, self.rgb = x, y, size, n, rgb

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.size * 2, self.y - self.size * 2, self.size * 4, self.size * 4)

    def draw(self, c, res, t):
        a = self.fade(t)
        s = self.size
        for i in range(self.n):
            ti = self.t_in + 0.1 * (self.n - 1 - i)
            ua = ramp(t, ti, 0.15) * a
            if ua <= 0:
                continue
            yy = self.y + (i - (self.n - 1) / 2) * s * 0.62 + (1 - ease_out_cubic(ramp(t, ti, 0.3))) * s * 0.4
            p = skia.Path(); p.moveTo(self.x - s * 0.5, yy + s * 0.22); p.lineTo(self.x, yy - s * 0.22); p.lineTo(self.x + s * 0.5, yy + s * 0.22)
            c.drawPath(p, paint(self.rgb, ua, stroke=s * 0.17))


class Dash(Item):
    """A dashed guide line that draws on from (x0, y0) to (x1, y1)."""
    z = 40

    def __init__(self, x0, y0, x1, y1, t_in, rgb=INK, width=10, dur=0.35, dash=(46, 34), t_out=None):
        super().__init__(t_in, t_out, None, False)
        self.p, self.rgb, self.wd, self.dur, self.dash = (x0, y0, x1, y1), rgb, width, dur, dash

    def bounds(self, res):
        x0, y0, x1, y1 = self.p
        return skia.Rect.MakeLTRB(min(x0, x1) - 100, min(y0, y1) - 100, max(x0, x1) + 100, max(y0, y1) + 100)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.1)
        if a <= 0:
            return
        x0, y0, x1, y1 = self.p; u = ease_out_cubic(ramp(t, self.t_in, self.dur))
        dp = paint(self.rgb, 0.9 * a, stroke=self.wd); dp.setPathEffect(skia.DashPathEffect.Make(list(self.dash), 0))
        c.drawLine(x0, y0, x0 + (x1 - x0) * u, y0 + (y1 - y0) * u, dp)


# ------------------------------------------------------------------ the film
def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    film = Film(dur, fps=30, look=LOOK)
    S = kit.use_look(LOOK)
    kit._cur.update(ink=INK, mute=GREYT, accent=BLUE, good=BLUE, bad=RED)   # this film's ink and accent for every kit item below
    S.ink, S.mute, S.accent, S.good, S.bad = INK, GREYT, BLUE, BLUE, RED
    film.look["dim"] = (128, 116, 98)              # a warm, soft falloff: the desk stays light away from the hero
    film.look["vignette"] = 0.3
    film.fade_in, film.fade_out = 0.0, 0.0         # light board: a fade to black would flash on every loop
    add, cue = film.add, film.cue
    cam = Cam(film, "short")
    add(CaptionBand(film))
    res = doc.res()
    tw = lambda s, size, track=0.04: text_width(res, s, size, "cond", track)     # noqa: E731
    ZW = 0.88 * kit.FW / COLW                                                    # zoom at which a column is as wide as the safe box

    def view(t, x, y_top, zoom, rot=0.0, light=None, radius=None, strength=0.24):
        """Camera key by the frame's TOP edge (world y_top), column centre x at 44 % across: for shots cut
        cleanly between two rows of a cluster. The light defaults to 35 % down the frame."""
        return cam(t, x, y_top + 0.35 * FH / zoom, zoom, rot, radius=radius, strength=strength, light=light, at=0.35)

    def zfit(h, m=0.93, wm=0.95):
        """Zoom at which h world px fill the top 70 % of the frame (times m), never wider than the safe box."""
        return min(m * 0.70 * FH / h, wm * ZW)

    # ============================================================ A  1-2  HOOK (frame 0: question, photo, 68%: which side?)
    QW = 3300
    q_lines = ["LUMP SUM", "OR MONTHLY?"]
    qs = min(fit(res, ln, QW, cap=800) for ln in q_lines)
    y = ROW1 + qs * 0.8
    add(Txt(q_lines[0], X1, y, qs, -2.0))
    y += qs
    add(Txt(q_lines[1], X1, y, qs, -2.0, rgb=BLUE))
    add(PenMark("underline", X1, y + qs * 0.15, tw(q_lines[1], qs) * 1.02, qs * 0.05, t_in=0.08, dur=0.55, width=30, seed=2, rgb=BLUE))
    ky = y + qs * 0.15 + 330
    add(Txt("ALL IN TODAY, OR A LITTLE EVERY MONTH", X1, ky, 215, -1.0, rgb=S.mute, track=0.07, max_w=QW))
    m = doc.meta["P01"]; PW = 3200; PH = PW * m["h"] / m["w"]; pb = 0.02 * PH
    ptop = ky + 150
    add(Print("P01", X1, ptop + pb + PH / 2, PW, rot=-0.7, t_in=-1.0, pin=False, border=0.02, sfx=False))
    pbot = ptop + PH + 2 * pb
    ny = pbot + 1010                                                             # baseline of the 68%
    NX = X1 - 1650
    n68 = add(Num(NX, ny, 1080, LS_BEATS_CA, -1.0, suffix="%", rgb=BLUE, align="left", sfx=False))
    rx = NX + n68.width(res) + 190                                               # the column right of the number
    rw = X1 + 1650 - rx
    s_a = fit(res, "ONE SIDE WON", rw, cap=420)
    add(Txt("ONE SIDE WON", rx, ny - 500, s_a, -1.0, align="left"))
    t_ans = W(1, "All at once", 1) - 0.05
    add(Txt("WHICH ONE?", rx, ny - 500 + s_a * 1.12, s_a, -1.0, rgb=RED, align="left", t_out=t_ans - 0.5))
    add(PenMark("underline", rx + tw("WHICH ONE?", s_a) / 2, ny - 500 + s_a * 1.27, tw("WHICH ONE?", s_a), 30, t_in=W(1, "monthly") - 0.1,
                dur=0.35, width=24, seed=5, rgb=RED, t_out=t_ans - 0.5))
    add(Tag("LUMP SUM WON", rx, ny - 500 + s_a * 0.3, fit(res, "LUMP SUM WON", rw - 150, "cond", 0.06, cap=380), t_ans, rgb=BLUE,
            text_rgb=WHITE, align="left"))
    add(Txt(f"VANGUARD STUDY, FEB 2023  ·  GLOBAL STOCKS {STUDY_FROM}–{STUDY_TO}", X1, ny + 330, 185, -1.0, rgb=S.mute, track=0.06, max_w=QW))
    add(Txt("LUMP SUM VS 3 MONTHLY PARTS  ·  SHARE OF 1-YEAR PERIODS", X1, ny + 580, 165, -1.0, rgb=S.mute, track=0.06, max_w=QW))
    hook_bot = ny + 660
    t_23 = W(1, "two-thirds")
    add(PenMark("ellipse", NX + n68.width(res) / 2, ny - 380, n68.width(res) + 330, 1120, t_in=t_23, dur=0.5, width=30, seed=7, rot=-2, rgb=BLUE))
    cue("impact", 0.04, 0.45)
    cue("impact", t_ans, 0.5)
    film.shake(t_ans, 8, 0.3)
    # 2  why: stocks > cash
    t_why = W(2, "Why")
    add(Slip(X1 + 1090, pbot - 150, 1330, 620, t_why - 0.12, rot=-6))
    add(Stamp("WHY?", X1 + 1090, pbot - 150, size=400, rot=-6, t_in=t_why + 0.03, rgb=RED))
    cy2 = hook_bot + 400                                                         # top of the chips
    t_st, t_ca = W(2, "Stocks") - 0.05, W(2, "cash") - 0.05
    add(Tag("STOCKS", X1 - 850, cy2, 400, t_st, rgb=BLUE, text_rgb=WHITE))
    add(Txt(">", X1 + 40, cy2 + 420, 560, W(2, "beat") - 0.08, rgb=INK))
    add(Txt("USUALLY", X1 + 40, cy2 - 50, 200, W(2, "usually") - 0.05, rgb=S.mute, track=0.1))
    add(Tag("CASH", X1 + 870, cy2, 400, t_ca, rgb=GREY, text_rgb=INK))
    chips_bot = cy2 + 500

    hh, hcy = hook_bot - ROW1, (ROW1 + hook_bot) / 2
    z0 = cam.block(0.0, X1, hcy, QW, hh, rot=-0.5, strength=0.2, margin=0.9)
    cam.block(1.5, X1, hcy + 5, QW, hh, rot=-0.35, strength=0.2, zoom=z0 * 1.012)
    cam.block(t_ans + 0.3, X1, hcy + 10, QW, hh, rot=0.1, strength=0.24, zoom=z0 * 1.03)
    cam.block(E(1) + 0.08, X1, hcy + 15, QW, hh, rot=0.3, strength=0.24, zoom=z0 * 1.04)
    v2 = ptop + 200                                                              # frame top: cuts into the photo (the camera sinks)
    z2 = zfit(chips_bot - v2, 0.95, 0.89)
    view(t_st + 0.25, X1, v2, z2, 0.0, light=(X1, hook_bot - 300), radius=3000)
    view(E(2) + 0.15, X1, v2 + 20, z2 * 1.012, -0.2, light=(X1, hook_bot - 100), radius=3000)

    # ============================================================ B  3-5  THE CHART: one $12,000, two ways, one calendar
    C0 = ROW2
    GX0 = X1 - GW / 2
    GA = C0 + 2040                                                               # top of the lump-sum grid
    ST = GA + GH + 70                                                            # top of the calendar strip
    GB = ST + 350 + 56                                                           # top of the monthly grid
    t_back = L(13) + 0.05                                                        # every veil lifts here, for the final pull-back
    t12 = W(3, "twelve") - 0.05
    add(Num(GX0, C0 + 760, 820, TOTAL, t12, dur=0.01, prefix="$", align="left", hit=0.4))
    add(Txt("TO INVEST", GX0 + 10, C0 + 1050, 240, t12 + 0.25, rgb=S.mute, align="left", track=0.08))
    t_all = W(4, "All") - 0.05
    t_today = W(4, "today")
    gridA = add(MoneyGrid(GX0, GA, MONTHS, 12, CW, RH, lambda k: 12, [t_today + 0.05 + 0.045 * k for k in range(MONTHS)], L(3) + 0.25, BLUE,
                          skip={0}, row_stagger=0.006, sound="whoosh"))
    PX = X1 + 1210
    add(Pile(PX, C0 + 950, 12, 800, 70, 84, L(3) - 0.05, t_all, [(*gridA.cell(0, j), CW - 16, RH - 14) for j in range(12)]))
    add(Txt("12 × $1,000", PX, C0 + 1215, 210, W(3, "thousand") + 0.05, rgb=S.mute, track=0.06, t_out=t_all - 0.25))
    add(Tag("LUMP SUM", GX0, GA - 640, 270, t_all, rgb=BLUE, text_rgb=WHITE, align="left"))
    add(Txt(f"ALL ${TOTAL:,} ON DAY 1", GX0 + GW, GA - 640 + 262, 210, t_today + 0.1, rgb=S.mute, align="right", track=0.06))
    add(Tag("INVESTED ALL 12 MONTHS", X1 + CW / 2, GA + GH / 2 - 160, 250, t_today + 0.6, rgb=BLUE_D, text_rgb=WHITE, sfx=False))
    add(CalStrip(GX0, ST, [str(i + 1) for i in range(MONTHS)], CW, CW - 26, 350, L(3) + 0.35, stagger=0.035))
    t_th = W(4, "thousand") - 0.08
    add(MoneyGrid(GX0, GB, MONTHS, 12, CW, RH, lambda k: k + 1, [t_th + 0.075 * k for k in range(MONTHS)], L(4) + 0.2, GOLDF,
                  row_stagger=0.0, hatch_t=W(5, "waiting") - 0.1, hatch_dur=0.8))
    add(Tag("MONTHLY", GX0, GB + GH + 80, 270, W(4, "or") + 0.05, rgb=GOLDF, text_rgb=INK, align="left"))
    add(Txt(f"${STEP:,.0f} × {MONTHS}", GX0 + GW, GB + GH + 80 + 262, 210, W(4, "month") - 0.05, rgb=S.mute, align="right", track=0.06))
    add(Txt(f"ONE BLOCK = ${STEP:,.0f} INVESTED FOR ONE MONTH", X1, GB + GH + 640, 170, t_th + 0.6, rgb=S.mute, track=0.06, max_w=GW))
    CB = GB + GH + 720                                                           # bottom of the chart cluster
    # 5  the triangle: money still waiting in cash
    add(Txt("CASH WAITING", GX0 + 90, GB + 330, 290, W(5, "sidelines") - 0.1, rgb=INK, align="left", track=0.06))
    t_miss = W(5, "missed") - 0.03
    add(Slip(GX0 + 800, GB + 640, 1560, 370, t_miss - 0.14, rot=-6))
    add(Stamp("MISSED GROWTH", GX0 + 800, GB + 640, size=215, rot=-6, t_in=t_miss, rgb=RED))

    add(Veil(film, X1 - 1900, ROW1 - 300, X1 + 1900, chips_bot + 160, L(3) + 0.15, t_back, strength=0.97))
    v3 = C0 - 650                                                                # the header, the empty grid and the months
    z3 = zfit(ST + 350 + 90 - v3, 0.95, 0.95)
    view(L(3) + 0.4, X1, v3, z3, 0.3, light=(X1, C0 + 600), radius=3000)
    view(E(3) + 0.05, X1, v3 + 30, z3 * 1.006, 0.2, light=(X1, C0 + 700), radius=3000)
    v4 = GA - 880                                                                # frame top: above the LUMP SUM tag, under TO INVEST
    zc = zfit(CB - v4, 0.93, 0.95)
    view(L(4) + 0.45, X1, v4, zc, -0.2, light=(X1, GA + 500), radius=3200)
    view(t_th + 0.6, X1, v4 + 10, zc * 1.008, 0.0, light=(X1, GB + 500), radius=3200)
    view(E(4) + 0.1, X1, v4 + 15, zc * 1.012, 0.1, light=(X1, GB + 500), radius=3200)
    v5 = GA - 250                                                                # frame top: just above the blue block
    view(W(5, "waiting") + 0.45, X1, v5, 0.985, -0.3, light=(GX0 + 900, GB + 420), radius=2400, strength=0.32)
    view(t_miss + 0.4, X1, v5 + 25, 0.995, -0.5, light=(GX0 + 900, GB + 480), radius=2300, strength=0.34)
    view(E(5) + 0.1, X1, v5 + 30, 0.998, -0.5, light=(GX0 + 900, GB + 480), radius=2300, strength=0.34)

    # ============================================================ C  6  OUR EXAMPLE: a steady +7% year
    R0 = ROW2 + 600
    HX0 = X2 - GW / 2
    ex = add(Tag("OUR EXAMPLE", HX0, R0, 270, L(6) - 0.1, rgb=INK, text_rgb=WHITE, align="left"))
    t7 = W(6, "seven") - 0.05
    exw = ex.width(res)
    add(Txt("+7% IN 12 MONTHS", HX0 + exw + 130, R0 + 262, 290, t7, rgb=BLUE, align="left", track=0.05, max_w=GW - exw - 130))
    t_l, t_m = W(6, "all") - 0.05, W(6, "ends") - 0.02
    t_go = t7 + 0.15                                                             # both bars set off together: the year runs
    land = lambda final: (lambda v: f"${final:,.0f}" if v >= final * 0.9995 else "")   # noqa: E731  the value shows when the bar arrives
    hb = add(HBars(X2, R0 + 560, GW, [
        dict(label="LUMP SUM", value=LUMP, t=t_go, dur=t_l - t_go, rgb=BLUE, fmt=land(LUMP), t_label=L(6) + 0.35),
        dict(label="MONTHLY", value=MONTHLY, t=t_go, dur=t_m - t_go, rgb=GOLDF, fmt=land(MONTHLY), t_label=L(6) + 0.45),
    ], bar_h=420, gap=190, label_size=250, fmt="${:,.0f}", vmax=LUMP))
    xm = HX0 + GW * MONTHLY / LUMP                                               # where the shorter bar ends
    t390 = W(6, "three") - 0.05
    add(Dash(xm, hb.row_y(0) - 330, xm, hb.row_y(1) - 250, t390 - 0.35, rgb=INK))
    add(PenMark("ellipse", (xm + HX0 + GW) / 2, hb.row_y(0), 360, 700, t_in=t390 - 0.2, dur=0.4, width=24, seed=9, rot=4, rgb=RED))
    NY = R0 + 560 + hb.height() + 1010                                           # baseline of +$390
    add(Txt("ABOUT", HX0 + 10, NY - 700, 230, t390 - 0.15, rgb=S.mute, align="left", track=0.1))
    n390 = add(Num(HX0, NY, 860, round(AHEAD, -1), t390, dur=0.01, rgb=BLUE, align="left", fmt=lambda v: f"+${v:,.0f}", hit=0.5))
    ax = HX0 + n390.width(res) + 170
    add(Txt("AHEAD AFTER", ax, NY - 340, 300, W(6, "ahead") - 0.2, align="left", max_w=HX0 + GW - ax))
    add(Txt("12 MONTHS", ax, NY - 10, 300, W(6, "ahead") - 0.05, align="left", max_w=HX0 + GW - ax))
    add(Txt("OUR OWN EXAMPLE, NOT FROM THE VANGUARD STUDY", X2, NY + 340, 175, t7 + 0.4, rgb=S.mute, track=0.06, max_w=GW))
    add(Txt("CASH WAITING EARNS 0%  ·  NO FEES OR TAXES", X2, NY + 590, 175, t7 + 0.6, rgb=S.mute, track=0.06, max_w=GW))
    add(Txt("REAL RETURNS VARY AND CAN BE NEGATIVE", X2, NY + 850, 190, t_l + 0.2, rgb=INK, track=0.06, max_w=GW))
    RB = NY + 930
    film.shake(t390, 8, 0.3)
    v6 = R0 - 330
    zr = zfit(RB - v6, 0.93, 0.955)
    view(L(6) + 0.5, X2, v6, zr * 0.985, 0.2, light=(X2, R0 + 900), radius=3400)
    view(t_l + 0.4, X2, v6 + 5, zr * 0.992, 0.1, light=(X2, hb.row_y(0) + 300), radius=3200)
    view(t390 + 0.4, X2, v6 + 10, zr, -0.1, light=(HX0 + 1300, NY - 500), radius=3000, strength=0.3)
    view(E(6) + 0.15, X2, v6 + 15, zr * 1.005, -0.2, light=(HX0 + 1300, NY - 500), radius=3000, strength=0.3)

    # ============================================================ D  7-8  THE STUDY: 100 dots
    S0 = ROW1 + 100
    SX0 = X2 - 1700
    add(Tag("VANGUARD STUDY", SX0, S0, 300, L(7) + 0.05, rgb=INK, text_rgb=WHITE, align="left"))
    add(Txt("FEB 2023", X2 + 1700, S0 + 290, 290, W(7, "studied") - 0.05, rgb=S.mute, align="right", track=0.06))
    m2 = doc.meta["P02"]; P2W = 1500; P2H = P2W * m2["h"] / m2["w"]
    add(Print("P02", SX0 + 40 + P2W / 2, S0 + 510 + P2H / 2, P2W, rot=-1.4, t_in=L(7) + 0.15, pin=False, border=0.025))
    TXL = SX0 + P2W + 240                                                         # the type right of the print
    TRW = X2 + 1700 - TXL
    t_gl = W(7, "global") - 0.05
    add(Txt("GLOBAL STOCKS", TXL, S0 + 900, 330, t_gl, align="left", max_w=TRW))
    add(Txt("MSCI WORLD INDEX", TXL, S0 + 1190, 205, t_gl + 0.35, rgb=S.mute, align="left", track=0.06, max_w=TRW))
    add(Txt("ROLLING 1-YEAR PERIODS", TXL, S0 + 1440, 205, t_gl + 0.55, rgb=S.mute, align="left", track=0.06, max_w=TRW))
    t76, t22 = W(7, "nineteen") - 0.05, W(7, "twenty") - 0.05
    YR = S0 + 2260                                                               # baseline of the two years
    n76 = add(Num(SX0 + 10, YR, 470, STUDY_FROM, t76, dur=0.01, align="left", rgb=BLUE, fmt=lambda v: f"{v:.0f}", hit=0.3))
    n22 = add(Num(X2 + 1700, YR, 470, STUDY_TO, t22, dur=0.01, align="right", rgb=BLUE, fmt=lambda v: f"{v:.0f}", hit=0.3))
    rail0, rail1 = SX0 + 10 + n76.width(res) + 130, X2 + 1700 - n22.width(res) - 130
    add(kit.Flow([(rail0, YR - 165), (rail1, YR - 165)], t76 + 0.3, dur=max(0.4, t22 - t76 - 0.35), width=22, rgb=BLUE, tokens=False,
                 head=150, gain=0.2, sound="slide"))
    DY = YR + 210                                                                # top of the dot field
    DP = 214
    t_f0, t_f1 = L(8) + 0.1, W(8, "sixty") + 0.12
    fill = [t_f0 + (t_f1 - t_f0) * (i / (LS_BEATS_CA - 1)) ** 0.9 for i in range(LS_BEATS_CA)]
    t_rest = W(8, "of") - 0.05
    dots = add(DotGrid(SX0, DY, 10, 10, DP, 80, L(7) + 0.5, LS_BEATS_CA, fill, t_rest))
    RX = SX0 + dots.width() + 150                                                # the column right of the dots
    RW = X2 + 1700 - RX
    add(Tag("LUMP SUM", RX, DY + 30, fit(res, "LUMP SUM", RW - 250, "cond", 0.06, cap=280), L(8) + 0.05, rgb=BLUE, text_rgb=WHITE, align="left"))
    add(Txt("VS 3 EQUAL", RX, DY + 620, 215, W(8, "three") - 0.05, align="left", max_w=RW))
    add(Txt("MONTHLY PARTS", RX, DY + 870, 215, W(8, "monthly") - 0.05, align="left", max_w=RW))
    t68 = W(8, "sixty") - 0.03
    add(Num(RX - 10, DY + 1620, 760, LS_BEATS_CA, t68, dur=0.01, suffix="%", rgb=BLUE, align="left", hit=0.5, max_w=RW))
    add(Txt("LUMP SUM AHEAD", RX, DY + 1890, 215, t68 + 0.25, rgb=BLUE, align="left", max_w=RW))
    add(DotGrid(RX, DY + 1990, 1, 1, 150, 56, t_rest, 0, [], t_rest, sfx=False))
    add(Txt("THE REST", RX + 190, DY + 2122, 215, t_rest + 0.1, rgb=GOLDT, align="left"))
    add(Txt("ONE DOT = 1% OF THE 1-YEAR PERIODS", X2, DY + dots.height() + 230, 175, L(8) + 0.4, rgb=S.mute, track=0.06, max_w=COLW - 100))
    add(Txt("PAST RESULTS DON'T GUARANTEE FUTURE RETURNS", X2, DY + dots.height() + 500, 195, t68 + 0.5, rgb=INK, track=0.06,
            max_w=COLW - 60))
    SB = DY + dots.height() + 580
    film.shake(t68, 8, 0.3)
    cam(L(7) + 0.5, X2, S0 + 1050, 0.96, -0.3, light=(X2 - 300, S0 + 1000))
    cam(t76 + 0.4, X2, S0 + 1380, 0.965, -0.1, light=(X2 - 600, YR - 200), radius=2600)
    cam(t22 + 0.3, X2, S0 + 1450, 0.96, 0.0, light=(X2 + 700, YR - 200), radius=2600)
    v8 = S0 + 1700                                                               # frame top: between the print and the years
    zs = zfit(SB - v8, 0.93, 0.95)
    view(L(8) + 0.45, X2, v8, zs, 0.2, light=(X2 - 500, DY + 900), radius=3200)
    view(t68 + 0.4, X2, v8 + 10, zs * 1.008, 0.3, light=(X2 + 300, DY + 1100), radius=3200, strength=0.28)
    view(E(8) + 0.15, X2, v8 + 15, zs * 1.012, 0.3, light=(X2 + 300, DY + 1100), radius=3200, strength=0.28)

    # ============================================================ E  9  THE CATCH: a fall right after
    K0 = ROW1 + 600
    KX0 = X3 - GW / 2
    cue("riser", L(9) - 0.8, 0.35, dur=0.8)
    add(Tag("THE CATCH", X3 - 1700, K0 + 60, 360, W(9, "catch") - 0.1, rot=-2, rgb=RED, text_rgb=WHITE, align="left"))
    P3W = 1500
    add(Print("P03", X3 + 900, K0 + 500, P3W, rot=2.0, t_in=L(9) + 0.2, pin=False, border=0.025))
    t_dr = W(9, "drops") - 0.05
    add(Txt("PRICES FALL", X3 - 1690, K0 + 880, 300, t_dr - 0.2, align="left", max_w=1560))
    add(Txt("RIGHT AFTER YOU BUY", X3 - 1690, K0 + 1150, 230, W(9, "right") - 0.05, rgb=RED, align="left", max_w=1560))
    KY, KH = K0 + 1500, 1650
    price = [(0, .86), (.03, .89), (.07, .80), (.11, .84), (.16, .66), (.20, .70), (.25, .52), (.29, .56), (.34, .38), (.38, .30),
             (.43, .36), (.48, .33), (.54, .42), (.60, .40), (.66, .49), (.72, .46), (.79, .55), (.86, .52), (.93, .60), (1.0, .63)]
    assert all(v <= price[0][1] + 0.031 for _, v in price) and price[-1][1] < price[0][1]   # a fall, and every later buy is no dearer
    t_sp = W(9, "spreading") - 0.05
    ch = add(DropChart(KX0, KY, GW, KH, price, L(9) + 0.45, dur=t_dr + 0.75 - (L(9) + 0.45), t_dots=t_sp))
    fx, fy = ch.pt(0)
    add(Txt("LUMP SUM BUYS HERE", fx + 170, fy - 130, 215, L(9) + 0.6, rgb=BLUE, align="left", track=0.05))
    add(Txt("MONTHLY BUYS LOWER", KX0 + GW, KY + KH * 0.36, 250, t_sp + 0.1, rgb=GOLDT, align="right", track=0.05))
    t_win = W(9, "wins") - 0.05
    add(Tag("THIS TIME, MONTHLY WINS", X3, KY + KH + 420, 280, t_win, rgb=GOLDF, text_rgb=INK))
    KB = KY + KH + 420 + 360
    cue("impact", t_win, 0.4)
    v9 = K0 - 420
    zk = zfit(KB - v9, 0.93, 0.95)
    view(L(9) + 0.55, X3, v9, zk * 0.985, -0.3, light=(X3, K0 + 700), radius=3400)
    view(t_dr + 0.6, X3, v9 + 10, zk, -0.1, light=(X3 - 300, KY + 800), radius=3200, strength=0.28)
    view(E(9) + 0.12, X3, v9 + 20, zk * 1.012, 0.1, light=(X3 + 300, KY + 900), radius=3200, strength=0.28)

    # ============================================================ F  10-12  HISTORY'S RANKING: three rungs
    U0 = ROW2
    RWD, RHT = COLW, 640
    Y1r, Y2r, Y3r = U0 + 880, U0 + 2180, U0 + 3740
    t_r3 = W(10, "cash") - 0.08
    t_x = W(11, "cash") - 0.05
    rk = add(Tag("HISTORY'S RANKING", X3 - 1700, U0, 270, L(10) + 0.35, rgb=INK, text_rgb=WHITE, align="left"))
    add(Txt("VANGUARD, FEB 2023", X3 + 1700, U0 + 262, 185, L(10) + 0.5, rgb=S.mute, align="right", track=0.06,
            max_w=COLW - rk.width(res) - 120))
    add(Rung(X3, Y1r, RWD, RHT, "1", "LUMP SUM", L(10) + 0.25, sub="HIGHER EXPECTED RETURN", rgb=BLUE))
    add(Rung(X3, Y2r, RWD, RHT, "2", "MONTHLY PARTS", L(10) + 0.4, sub="CAN LIMIT THE DROP AND THE REGRET", rgb=GOLDF, rank_rgb=INK))
    add(Rung(X3, Y3r, RWD, RHT, "3", "WAITING IN CASH", t_r3, rgb=GREY, rank_rgb=WHITE, dim_t=t_x))
    ly1 = (Y1r + Y2r) / 2
    add(Chev(X3 - 1420, ly1, 230, L(10) + 0.55, rgb=BLUE))
    add(Txt(f"AHEAD IN {LS_BEATS_CA}% OF PERIODS", X3 - 1180, ly1 + 85, 270, L(10) + 0.6, rgb=BLUE, align="left", track=0.05))
    ly2 = (Y2r + Y3r) / 2
    t69 = W(10, "sixty") - 0.03
    add(Chev(X3 - 1420, ly2, 300, t_r3 + 0.15, n=3, rgb=GOLDT))
    n69 = add(Num(X3 - 1160, ly2 + 235, 700, CA_BEATS_CASH, t69, dur=0.01, suffix="%", rgb=GOLDT, align="left", hit=0.5))
    cx69 = X3 - 1160 + n69.width(res) + 150
    add(Txt("OF PERIODS:", cx69, ly2 - 70, 250, t69 + 0.2, align="left", max_w=X3 + 1700 - cx69))
    add(Txt("AHEAD OF CASH", cx69, ly2 + 235, 250, t69 + 0.4, rgb=GOLDT, align="left", max_w=X3 + 1700 - cx69))
    film.shake(t69, 8, 0.3)
    add(Txt("PAST RESULTS DON'T GUARANTEE FUTURE RETURNS", X3, Y3r + RHT / 2 + 215, 170, t69 + 0.7, rgb=S.mute, track=0.06, max_w=COLW - 100))
    # 11  fear: cash is struck out, the middle rung is ringed
    add(Tag("FEAR OF A CRASH?", X3 + 1700, Y3r - RHT / 2 - 150, 215, W(11, "fear") - 0.08, rot=-3, rgb=RED, text_rgb=WHITE, align="right"))
    add(PenMark("strike", X3 + 250, Y3r + 10, 2500, 120, t_in=t_x, dur=0.35, width=46, seed=4, rgb=RED))
    cue("snip", t_x, 0.6)
    t_steps = W(11, "steps") - 0.08
    add(PenMark("ellipse", X3, Y2r, RWD + 330, RHT + 330, t_in=t_steps, dur=0.6, width=34, seed=12, rot=-1, rgb=RED))
    cue("impact", t_steps + 0.5, 0.35)
    # 12  every payday
    PY0 = Y3r + RHT / 2 + 330                                                    # top of the payday row
    t_pay = W(12, "each") - 0.1
    t_slab = W(12, "paycheck") - 0.05
    NP, PP = 5, 370
    px0 = X3 + 1700 - NP * PP
    add(Txt("EVERY PAYDAY", X3 - 1700, PY0 + 330, 320, t_pay, align="left", track=0.05, max_w=px0 - 110 - (X3 - 1700)))
    add(CalStrip(px0, PY0, [""] * NP, PP, PP - 60, 440, t_pay + 0.05, stagger=0.05, sfx=False))
    add(MoneyGrid(px0, PY0 + 175, NP, 1, PP, 200, lambda k: 1, [t_slab + 0.13 * k for k in range(NP)], t_pay, GOLDF, row_stagger=0.0,
                  slots=False)).z = 24                                           # on top of the pages
    t_keep = W(12, "Keep") - 0.05
    add(Txt("INVESTED AS SOON AS YOU HAVE IT", X3, PY0 + 850, 250, t_keep, rgb=BLUE, track=0.05, max_w=COLW))
    add(PenMark("underline", X3, PY0 + 930, 3000, 30, t_in=t_keep + 0.25, dur=0.4, width=22, seed=6, rgb=BLUE))
    UB = PY0 + 990
    v10 = U0 - 380
    zu = zfit(Y3r + RHT / 2 + 300 - v10, 0.93, 0.945)
    view(L(10) + 0.7, X3, v10, zu * 0.99, 0.2, light=(X3, Y2r - 300), radius=3400)
    view(t69 + 0.4, X3, v10 + 10, zu, 0.0, light=(X3 - 300, ly2), radius=3000, strength=0.3)
    view(E(10) + 0.15, X3, v10 + 15, zu * 1.005, -0.1, light=(X3 - 300, ly2), radius=3000, strength=0.3)
    view(t_x + 0.35, X3, v10 + 60, zu * 1.012, -0.3, light=(X3, Y3r), radius=2700, strength=0.32)
    view(t_steps + 0.5, X3, v10 + 40, zu * 1.012, -0.1, light=(X3, Y2r), radius=2700, strength=0.34)
    v12 = Y1r + RHT / 2 + 70                                                     # frame top: just under the first rung
    zl = zfit(UB - v12, 0.93, 0.95)
    view(t_pay + 0.45, X3, v12, zl, 0.2, light=(X3, PY0 + 400), radius=3000, strength=0.3)
    view(E(12) + 0.1, X3, v12 + 15, zl * 1.008, 0.3, light=(X3, PY0 + 400), radius=3000, strength=0.3)

    # ---- the path: thin dashed arrows from cluster to cluster (they draw on as the camera leaves; the pull-back shows the route)
    def path(pts, t):
        add(kit.Flow(pts, t, dur=0.5, width=16, rgb=GREYT, tokens=False, dash=(60, 44), head=120, gain=0.15, sound="slide"))
    path([(X1 - 1500, chips_bot + 120), (X1 - 1500, C0 + 60)], L(3) - 0.15)
    path([(X1 + 1780, hb.row_y(0)), (X2 - 1780, hb.row_y(0))], L(6) - 0.1)
    path([(X2, R0 - 170), (X2, SB + 300)], L(7) - 0.1)
    path([(X2 + 1780, KY + 500), (X3 - 1780, KY + 500)], L(9) - 0.1)
    path([(X3, KB + 170), (X3, U0 - 170)], L(10) - 0.1)

    # ============================================================ 13  the whole desk; the question returns (loop)
    end_card(film, doc, "LUMP SUM OR MONTHLY?", (X1 - 1750, ROW1 - 60, X3 + 1750, max(CB, RB, UB) + 60), t_move=L(13) + 0.62,
             t_in=L(13) + 0.1, sub="PAST RESULTS DON'T GUARANTEE FUTURE RETURNS  ·  NOT FINANCIAL ADVICE", rgb=INK, text_rgb=WHITE,
             light=(X1 + 800, 1200), strength=0.16)
    return film
