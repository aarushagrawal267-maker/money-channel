"""079 ASK FOR A RAISE OR SWITCH JOBS? THE 10-YEAR MATH.  Vertical Short (1080x1920), charcoal look.
Remake of 033_raise_vs_switch: every number comes from pipeline/specs/033_raise_vs_switch.py (re-checked below).

One board, one camera, three columns:

    col 1 (down)            col 2 (up)                    col 3 (down)
    A  hook: $62,000        D  THE CATCH: 4.7% vs 3.4%    E  the lead shrinks: $62K -> $11K
    B  the example:         ^                             F  the other side: risk, bonuses, benefits
       Sara +3%, Leo +10%   C  salary chart, the stairs,  G  the lesson: 1 ask, 2 move
                               the gold gap = +$62K

The camera goes down column 1, whips right to the chart, climbs to the catch, whips right again and
comes down column 3, then pulls back over the whole board with the light back on the $62,000.

World units are 4K px at zoom 1; a vertical frame at zoom z shows 3840/z x 6827/z. kit.Cam puts each
hero 44 % across and 36 % down, so nothing that must be read sits under the captions (72-86 %).
Every time comes from the voice (Timing: heard word times).

Items written here (not in the kit): GapFill (the area between two LineChart series, wiped on),
Ping (a dot that pops on a chart point, with a small label), ShrinkBar (a bar and its number
shrinking from one value to another, the old length left as a dashed ghost).
"""
import pathlib
import sys

import skia

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "_kit"))    # films/_kit
import kit                                                                       # noqa: E402
from kit import (GOLD, GREEN, RED, Bars, Cam, CaptionBand, Flow, LineChart, Node, Num, Shade, Tag, Timeline,  # noqa: E402
                 Timing, Txt, end_card, hook, put, shade_of)
from engine import (Card, Film, Item, PenMark, Print, clamp, ease_in_out, ease_out_back, ease_out_cubic,  # noqa: E402
                    paint, ramp, text_width)

# ------------------------------------------------------------------ facts: pipeline/specs/033_raise_vs_switch.py
START = 60_000          # year-1 salary (example)
STAY_RAISE = 0.03       # example yearly raise for staying
SWITCH_RAISE = 0.10     # example pay bump when switching jobs
SWITCH_EVERY = 3        # switch at the start of years 4, 7 and 10
YEARS = 10
REAL_SWITCHER, REAL_STAYER = 0.047, 0.034      # Atlanta Fed Wage Growth Tracker, data to September 2026 (released Oct 8, 2026)


def path(switch, stay_raise=STAY_RAISE, switch_raise=SWITCH_RAISE):
    sal, out = START, [START]
    for year in range(2, YEARS + 1):
        bump = switch_raise if switch and (year - 1) % SWITCH_EVERY == 0 else stay_raise
        sal *= 1 + bump
        out.append(sal)
    return out


STAY, MOVE = path(False), path(True)
S10, M10 = STAY[-1], MOVE[-1]
GAP = sum(MOVE) - sum(STAY)
REAL_GAP = sum(path(True, REAL_STAYER, REAL_SWITCHER)) - sum(path(False, REAL_STAYER, REAL_SWITCHER))
SWITCH_YEARS = [y for y in range(2, YEARS + 1) if (y - 1) % SWITCH_EVERY == 0]
assert SWITCH_YEARS == [4, 7, 10]                       # "every three years": three switches in ten years
assert 78_000 < S10 < 78_500 and 95_000 < M10 < 95_500  # "about seventy-eight thousand", "about ninety-five thousand"
assert 61_500 < GAP < 62_500                            # "about sixty-two thousand dollars"
assert 10_500 < REAL_GAP < 11_500 and REAL_GAP < GAP / 5   # "shrinks to about eleven thousand"
assert round(GAP, -3) == 62_000 and round(GAP / 1e3) == 62 and round(REAL_GAP / 1e3) == 11
assert round(S10 / 1e3) == 78 and round(M10 / 1e3) == 95

LOOK = "charcoal"
STAYC = (126, 164, 214)                          # Sara / stayers: steel blue.  Leo / switchers: GREEN.  The gap: GOLD.
X1, X2, X3 = -4600, 0, 4600                      # the three columns
TOP, BOT = -2700, 8320                           # the board


# ------------------------------------------------------------------ items written for this film
class GapFill(Item):
    """The area between two series of a kit LineChart, wiped on from left to right (the money between
    the two lines). lo / hi = series indices."""
    z = 13

    def __init__(self, chart, lo, hi, t_in, dur=1.2, rgb=GOLD, alpha=0.36, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.dur, self.rgb, self.alpha = dur, rgb, alpha
        up = [chart.point(hi, i) for i in range(len(chart.series[hi]["values"]))]
        dn = [chart.point(lo, i) for i in range(len(chart.series[lo]["values"]))]
        p = skia.Path(); p.moveTo(*up[0])
        for q in up[1:] + dn[::-1]:
            p.lineTo(*q)
        p.close()
        self.p, self.box = p, p.getBounds()

    def bounds(self, res):
        return self.box.makeOutset(200, 200)

    def cues(self):
        return [("whoosh", self.t_in, 0.3, {})]

    def draw(self, c, res, t):
        u = ease_in_out(ramp(t, self.t_in, self.dur)); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        b = self.box
        edge = b.left() + b.width() * u
        c.save(); c.clipRect(skia.Rect.MakeLTRB(b.left() - 10, b.top() - 10, edge, b.bottom() + 10), skia.ClipOp.kIntersect, True)
        c.drawPath(self.p, paint(self.rgb, self.alpha * a))
        c.clipPath(self.p, skia.ClipOp.kIntersect, True)
        hp = paint(self.rgb, 0.22 * a, stroke=10)                               # fine hatching: reads as an area, not a third series
        x = b.left() - b.height()
        while x < b.right():
            c.drawLine(x, b.bottom(), x + b.height(), b.top(), hp); x += 130
        c.restore()
        if u < 1:                                                               # the bright leading edge of the wipe
            c.save(); c.clipPath(self.p, skia.ClipOp.kIntersect, True)
            c.drawLine(edge, b.top(), edge, b.bottom(), paint(self.rgb, 0.9 * a, stroke=22))
            c.restore()


class Ping(Item):
    """A dot that pops on a chart point with a ring that spreads out, and a small label beside it."""
    z = 60

    def __init__(self, x, y, t_in, r=52, rgb=GREEN, label=None, size=170, dx=45, dy=185, align="left", t_out=None, sfx=True, gain=0.55):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.r, self.rgb, self.label, self.size, self.dx, self.dy, self.gain = x, y, r, rgb, label, size, dx, dy, gain
        self.align = align

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 900, self.y - 500, self.x + 900, self.y + 700)

    def cues(self):
        return [("pop", self.t_in, self.gain, {})]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.08)
        if a <= 0:
            return
        k = ease_out_back(ramp(t, self.t_in, 0.3), 2.2)
        w = ramp(t, self.t_in, 0.7)
        if w < 1:
            c.drawCircle(self.x, self.y, self.r * (1 + 3.2 * ease_out_cubic(w)), paint(self.rgb, 0.7 * a * (1 - w), stroke=14))
        c.drawCircle(self.x, self.y, self.r * k, paint(self.rgb, a))
        c.drawCircle(self.x, self.y, self.r * 0.42 * k, paint((12, 12, 12), a))
        if self.label:
            put(c, res, self.label, self.x + self.dx, self.y + self.dy, self.size, self.rgb, a * ramp(t, self.t_in + 0.05, 0.2), "cond", 0.04, self.align)


class ShrinkBar(Item):
    """A horizontal bar with its number above it. The bar wipes in at full length (v0), then at t_shrink
    both the bar and the number run down to v1; the old length stays behind as a dashed ghost with a label.
    (x0, y) = left end and TOP of the bar."""
    z = 20

    def __init__(self, x0, y, w, h, v0, v1, t_in, t_shrink, dur=1.0, rgb=GOLD, fmt="${:.0f}K", num_size=880, ghost_label=None,
                 ghost_size=190, t_out=None, sfx=True, **style):
        super().__init__(t_in, t_out, None, sfx)
        self.st = kit._style(style)
        self.x0, self.y, self.w, self.h, self.v0, self.v1, self.t_shrink, self.dur = x0, y, w, h, v0, v1, t_shrink, dur
        self.rgb, self.fmt, self.ns, self.ghost_label, self.gs = rgb, fmt, num_size, ghost_label, ghost_size

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.y - self.ns * 1.5, self.x0 + self.w + 300, self.y + self.h + 300)

    def cues(self):
        return [("pop", self.t_in, 0.5, {}), ("whoosh", self.t_shrink, 0.4, {}), ("ticks", self.t_shrink, 0.55, {})]

    def end_x(self):
        return self.x0 + self.w * self.v1 / self.v0

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.25)
        if a <= 0:
            return
        st = self.st
        grow = ease_out_cubic(ramp(t, self.t_in, 0.5))
        u = ease_in_out(ramp(t, self.t_shrink, self.dur))
        v = self.v0 + (self.v1 - self.v0) * u
        full = skia.Rect.MakeXYWH(self.x0, self.y, self.w, self.h)
        if u > 0:                                                               # what the bar used to be
            gp = paint(st.mute, 0.75 * a * clamp(u * 3), stroke=12); gp.setPathEffect(skia.DashPathEffect.Make([64, 44], 0))
            c.drawRRect(skia.RRect.MakeRectXY(full, 26, 26), gp)
            if self.ghost_label:
                put(c, res, self.ghost_label, self.x0 + self.w - 90, self.y + self.h / 2 + self.gs * 0.36, self.gs, st.mute,
                    a * ramp(t, self.t_shrink + self.dur * 0.6, 0.3), "cond", 0.05, "right", None, st.shadow)
        bw = max(30.0, self.w * v / self.v0 * grow)
        bar = skia.Rect.MakeXYWH(self.x0, self.y, bw, self.h)
        c.drawRect(bar.makeOutset(40, 40), paint(self.rgb, 0.16 * a * st.glow, blur=60))
        g = skia.GradientShader.MakeLinear([skia.Point(bar.right(), 0), skia.Point(bar.left(), 0)],
                                           [skia.Color(*self.rgb, int(255 * a)), skia.Color(*shade_of(self.rgb, 0.66), int(255 * a))])
        bp = skia.Paint(AntiAlias=True); bp.setShader(g)
        c.drawRRect(skia.RRect.MakeRectXY(bar, 26, 26), bp)
        pop = 1 + 0.10 * (1 - ease_out_cubic(ramp(t, self.t_shrink + self.dur, 0.45))) if t >= self.t_shrink + self.dur else 1.0
        txt = self.fmt.format(v)
        ny = self.y - self.ns * 0.16
        c.save(); c.translate(self.x0, ny); c.scale(pop, pop); c.translate(-self.x0, -ny)
        put(c, res, txt, self.x0, ny, self.ns, self.rgb, a, "cond", 0.03, "left", None, st.shadow)
        c.restore()


def steps(values):
    """Yearly values as a staircase: flat through each year, a riser where the next year starts."""
    n = len(values); xs, vs = [], []
    for i, v in enumerate(values):
        xs += [i / n, (i + 1) / n]; vs += [v / 1e3, v / 1e3]
    return xs, vs


def reach_time(pts, idx, t0, dur):
    """When a LineChart series drawn from t0 over dur (ease in-out, by path length) reaches point idx."""
    d = [0.0]
    for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
        d.append(d[-1] + ((xb - xa) ** 2 + (yb - ya) ** 2) ** 0.5)
    f = d[idx] / d[-1]
    lo, hi = 0.0, 1.0
    for _ in range(40):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if ease_in_out(m) < f else (lo, m)
    return t0 + dur * lo


# ------------------------------------------------------------------ the film
def build_film(doc):
    T = Timing(doc); L, E, W = T.L, T.E, T.W
    film = Film(doc.duration, fps=30, look=LOOK)
    S = kit.use_look(LOOK)
    film.look["grain"] = 0.02
    film.look["vignette"] = 0.55                                                # the hook's type reaches the frame's corners
    add, cue = film.add, film.cue
    cam = Cam(film, "short")
    add(CaptionBand(film))
    res = doc.res()
    t_back = L(14) - 0.05                                                       # the shades lift for the pull-back
    link = dict(width=26, rgb=GOLD, tokens=False, sound="slide", gain=0.25)     # the thin gold arrows the camera follows

    # ============================================================ A  1-2  the hook: everything on screen at frame 0
    hk = hook(film, doc, "ASK FOR A RAISE|OR SWITCH JOBS?", x=X1, y=TOP, w=3300, photo="P01",
              kicker="THE 10-YEAR PRICE OF STAYING: ABOUT",
              payoff=dict(value=round(GAP, -3), prefix="$"),
              source="EXAMPLE RAISES ONLY  ·  3% A YEAR VS 10% PER SWITCH", cam=cam)
    film.focus_keys[-1] = (0.0, X1, hk.cy - 500, 5400, 0.28)                    # frame 0: the whole block lit, question included
    ny = hk.payoff_y - 430                                                      # the middle of the big number
    t62 = W(1, "sixty")
    add(PenMark("ellipse", X1, ny, 3260, 1150, t_in=t62 + 0.1, dur=0.6, width=28, seed=8, rot=-1.5, rgb=GOLD))
    cue("boom", t62 + 0.1, 0.4)
    ks = hk.kicker._size(res)                                                   # underline "10-YEAR" as the voice says "ten years"
    kw = text_width(res, hk.kicker.text, ks, "cond", 0.04)
    k0, k1, k2, k3 = (text_width(res, s, ks, "cond", 0.04) for s in ("THE ", "THE 10-YEAR", "THE 10-YEAR ", "THE 10-YEAR PRICE OF STAYING"))
    add(PenMark("underline", X1 - kw / 2 + (k2 + k3) / 2, hk.kicker.y + ks * 0.22, k3 - k2, 30, t_in=W(1, "staying") - 0.05, dur=0.4,
                width=22, seed=3, rgb=GOLD))
    add(PenMark("underline", X1 - kw / 2 + (k0 + k1) / 2, hk.kicker.y + ks * 0.22, k1 - k0, 30, t_in=W(1, "ten") - 0.05, dur=0.35,
                width=22, seed=5, rgb=GOLD))
    B0 = hk.bottom + 1200                                                       # top of the example cluster
    add(Flow([(X1, hk.bottom + 110), (X1, B0 - 70)], L(2) - 0.05, dur=0.55, **link))

    cam(W(1, "staying") - 0.1, X1, hk.cy - 550, hk.zoom * 0.95, -0.3, radius=5000, strength=0.3, at=0.30)
    cam(t62 + 0.5, X1 + 40, ny - 150, 0.97, 0.3, radius=2900, at=0.39)          # push in on the number
    cam(W(1, "ten") + 0.5, X1 + 60, ny - 100, 1.0, 0.5, radius=2800, at=0.39)
    cam(L(2) + 0.1, X1 + 60, ny - 40, 1.0, 0.4, radius=2800, at=0.39)

    # ============================================================ B  3-5  the example
    add(Txt("EXAMPLE: YEAR-1 SALARY", X1, B0 + 250, 240, W(2, "math") - 0.1, rgb=S.mute, track=0.08))
    add(Num(X1, B0 + 1150, 820, START, W(3, "sixty") - 0.05, dur=0.01, prefix="$", hit=0.4,
            spin_from=L(3) - 0.4))                                             # "$??,???" until the voice says it
    cy = B0 + 2700; cw, ch = 1620, 1900
    xs, xl = X1 - 870, X1 + 870                                                 # Sara's card, Leo's card
    add(Tag("SARA", xs, cy - ch / 2 - 190, 300, W(3, "Two") - 0.05, rot=-1.0, rgb=STAYC))
    add(Tag("LEO", xl, cy - ch / 2 - 190, 300, W(3, "people") - 0.05, rot=1.0, rgb=GREEN))
    for x, t0, rgb in ((xs, L(4) - 0.1, STAYC), (xl, L(5) - 0.1, GREEN)):
        add(Card(x, cy, cw, ch, t0, rgb=(36, 36, 40), accent=rgb, radius=44))
    add(Txt("STAYS PUT", xs, cy - 400, 240, L(4) + 0.1, rgb=S.mute, track=0.07))
    add(Num(xs + 20, cy + 350, 740, STAY_RAISE * 100, W(4, "three") - 0.05, dur=0.01, prefix="+", suffix="%", rgb=STAYC, max_w=cw * 0.8))
    add(Txt("EVERY YEAR", xs, cy + 720, 240, W(4, "year") - 0.1, track=0.06))
    add(Txt("CHANGES JOBS", xl, cy - 400, 240, L(5) + 0.1, rgb=S.mute, track=0.07))
    add(Num(xl + 20, cy + 350, 740, SWITCH_RAISE * 100, W(5, "ten") - 0.05, dur=0.01, prefix="+", suffix="%", rgb=GREEN, max_w=cw * 0.8, hit=0.3))
    add(Txt("EVERY 3 YEARS", xl, cy + 720, 240, W(5, "every") - 0.05, track=0.06))
    ty = cy + ch / 2 + 640
    add(Timeline(X1, ty, 2800, [
        dict(label="YEAR 1", sub="START", t=W(5, "switches") - 0.05, rgb=GREEN, pos=0.0),
        dict(label=f"YEAR {SWITCH_YEARS[0]}", sub="SWITCH 1", t=W(5, "every") + 0.05, rgb=GREEN, pos=(SWITCH_YEARS[0] - 1) / 9),
        dict(label=f"YEAR {SWITCH_YEARS[1]}", sub="SWITCH 2", t=W(5, "three") + 0.05, rgb=GREEN, pos=(SWITCH_YEARS[1] - 1) / 9),
        dict(label=f"YEAR {SWITCH_YEARS[2]}", sub="SWITCH 3", t=W(5, "years") + 0.05, rgb=GREEN, pos=(SWITCH_YEARS[2] - 1) / 9),
    ], t_in=L(5) + 0.1, size=270))
    add(Shade(X1 - 2100, TOP - 400, X1 + 2100, hk.bottom + 140, L(3) + 0.2, t_back, 0.8))   # the hook steps back

    cam(L(3) + 0.3, X1, B0 + 1150, 0.92, -0.3, radius=2700)                     # 3 the starting salary
    cam(E(3) + 0.1, X1, B0 + 1300, 0.93, -0.1, radius=2700)
    cam(L(4) + 0.4, X1 - 230, cy - 250, 0.96, 0.3, radius=2500, light=(xs, cy))             # 4 Sara
    cam(E(4) + 0.1, X1 - 200, cy - 200, 0.97, 0.4, radius=2500, light=(xs, cy))
    cam(L(5) + 0.4, X1 + 230, cy - 200, 0.96, -0.2, radius=2500, light=(xl, cy))            # 5 Leo
    cam(W(5, "every") + 0.45, X1 + 60, cy + 340, 0.9, -0.3, radius=3100, light=(X1 + 300, cy + 700))   # ... and his switches
    cam(E(5) + 0.05, X1 + 60, cy + 370, 0.9, -0.2, radius=3100, light=(X1 + 300, cy + 700))

    # ============================================================ C  6-7  the salary chart
    CB, CH, CWD = BOT - 520, 3400, 2900                                          # plot bottom, height, width
    cx0, cyc = X2 + 250, CB - CH / 2
    sx, sv = steps(STAY); mx, mv = steps(MOVE)
    add(Flow([(X1 + 1900, cyc), (X2 - 2050, cyc)], E(5) - 0.1, dur=0.5, **link))
    add(Txt("SALARY, YEAR 1 TO YEAR 10", X2, CB - CH - 250, 240, L(6) - 0.15, rgb=S.mute, track=0.08))
    t_sara, d_sara = L(6) + 0.15, 1.35
    t_leo, d_leo = W(6, "thousand") + 0.25, W(6, "ninety") - W(6, "thousand") - 0.3
    chart = add(LineChart(cx0, cyc, CWD, CH, [
        dict(values=sv, xs=sx, t=t_sara, dur=d_sara, rgb=STAYC, width=28),
        dict(values=mv, xs=mx, t=t_leo, dur=d_leo, rgb=GREEN, width=36, glow=True),
    ], t_in=L(6) - 0.3, y_min=55, y_max=105, x_labels=[(0.0, "YEAR 1"), (1.0, "YEAR 10")],
        y_labels=[(60, "$60K"), (80, "$80K"), (100, "$100K")], note="EXAMPLE ONLY  ·  YOURS WILL DIFFER"))
    RX = cx0 + CWD / 2
    leo_pts = [chart.point(1, i) for i in range(len(mv))]
    for k, yr in enumerate(SWITCH_YEARS):                                       # a ping on each riser: +10%, +10%, +10%
        i = 2 * (yr - 1)
        (px, py), (_, py0) = leo_pts[i], leo_pts[i - 1]                         # the top and the foot of the riser
        add(Ping(px, py, reach_time(leo_pts, i, t_leo, d_leo), label=f"+{SWITCH_RAISE:.0%}", size=185, dx=-70,
                 dy=(py0 - py) / 2 + 66, align="right"))
    ys10, ym10 = chart.y_of(S10 / 1e3), chart.y_of(M10 / 1e3)
    add(Num(RX, ys10 + 800, 330, S10 / 1e3, W(6, "seventy") - 0.05, dur=0.6, start=START / 1e3, rgb=STAYC, align="right",
            fmt=lambda v: f"SARA ${v:.0f}K"))
    add(Num(RX, ym10 - 170, 350, M10 / 1e3, W(6, "ninety") - 0.05, dur=0.7, start=START / 1e3, rgb=GREEN, align="right",
            fmt=lambda v: f"LEO ${v:.0f}K", hit=0.35))
    gx, gy = X2 - 420, CB - CH + 1010                                            # the empty upper left of the plot
    t_gap = W(7, "sixty") - 0.05
    add(GapFill(chart, 0, 1, L(7) + 0.1, dur=max(0.8, t_gap + 0.5 - L(7))))
    add(Num(gx, gy, 860, GAP / 1e3, t_gap, dur=0.7, rgb=GOLD, fmt=lambda v: f"+${v:.0f}K", max_w=1400, hit=0.5))
    add(Txt("EXTRA PAY, ALL 10 YEARS", gx, gy + 330, 210, t_gap + 0.45, track=0.06, max_w=1400))
    add(PenMark("underline", gx, gy + 80, 1300, 34, t_in=W(7, "more") - 0.1, dur=0.35, width=24, seed=4, rgb=GOLD))

    cbx, cby, cbw, cbh = X2 - 70, (CB - CH - 500 + BOT) / 2, 3400, CH + 1020           # the whole chart as one block
    cam.block(L(6) + 0.3, cbx, cby, cbw, cbh, 0.3, zoom=0.88)                               # 6 the chart draws
    cam.block(W(6, "seventy") + 0.3, cbx, cby, cbw, cbh, 0.1, zoom=0.905)
    cam.block(t_leo + d_leo * 0.55, cbx, cby, cbw, cbh, -0.2, zoom=0.92)                    # Leo's stairs climb
    ex_, ey_ = RX - 520, CB - CH + 1300                                                     # the two line ends, close
    cam(W(6, "ninety") + 0.5, ex_, ey_, 1.33, -0.5, radius=1900, at=0.27, ax=0.46)
    cam(E(6) + 0.1, ex_ + 20, ey_, 1.35, -0.4, radius=1900, at=0.27, ax=0.46)
    cam.block(L(7) + 0.5, cbx, cby, cbw, cbh, 0.1, zoom=0.9)                                # 7 the gap fills
    cam.block(t_gap + 0.5, cbx, cby, cbw, cbh, 0.3, zoom=0.93)
    cam.block(E(7) + 0.05, cbx, cby, cbw, cbh, 0.3, zoom=0.94)

    # ============================================================ D  8-10  the catch: real US pay growth
    BASE = TOP + 4250
    add(Flow([(X2, CB - CH - 580), (X2, TOP + 5560)], L(8) - 0.25, dur=0.55, **link))
    cue("riser", L(8) - 1.0, 0.35, dur=1.0)
    add(Tag("THE CATCH", X2, TOP + 50, 340, L(8) + 0.2, rot=-1.2, rgb=GOLD))
    add(Txt("REAL US PAY GROWTH, PER YEAR", X2, TOP + 880, 240, W(8, "real") + 0.15, track=0.07, max_w=3300))
    add(Txt("ATLANTA FED WAGE GROWTH TRACKER", X2, TOP + 1190, 190, W(9, "US") - 0.05, rgb=S.mute, track=0.07))
    add(Txt("MEDIAN  ·  3-MONTH AVERAGE  ·  DATA TO SEPT 2026", X2, TOP + 1420, 165, W(9, "US") + 0.2, rgb=S.mute, track=0.06))
    t_sw, t_st = W(9, "four") - 0.1, W(10, "three") - 0.1
    bars = add(Bars(X2, BASE, [
        dict(label="JOB STAYERS", value=REAL_STAYER * 100, rgb=STAYC, t=t_st, dur=0.7, t_label=W(9, "switchers") - 0.2),
        dict(label="JOB SWITCHERS", value=REAL_SWITCHER * 100, rgb=GREEN, t=t_sw, dur=0.95, t_label=W(9, "switchers") - 0.1),
    ], height=1900, bar_w=860, pitch=1400, t_in=W(9, "switchers") - 0.3, fmt="{:.1f}%", value_size=460, label_size=250))
    add(PenMark("underline", bars.bar_x(1), BASE + 400, 1250, 30, t_in=W(9, "switchers") + 0.1, dur=0.35, width=22, seed=6, rgb=GREEN))
    add(PenMark("underline", bars.bar_x(0), BASE + 400, 1080, 30, t_in=W(10, "stayers"), dur=0.35, width=22, seed=9, rgb=STAYC))
    cue("impact", t_sw + 0.9, 0.3)

    cam(L(8) + 0.6, X2, TOP + 700, 1.06, -0.4, radius=2300)                                 # 8 the catch, close
    cam(E(8) + 0.1, X2, TOP + 760, 1.08, -0.3, radius=2300)
    cam(W(9, "US") + 0.45, X2, TOP + 900, 1.08, 0.1, radius=2300)                           # 9 the source
    cam(W(9, "switchers") + 0.55, X2, TOP + 2640, 0.845, 0.2, radius=3400, strength=0.4, light=(X2, TOP + 3000))   # down to the bars
    cam(t_sw + 0.8, X2 + 30, TOP + 2650, 0.855, 0.4, radius=3200, strength=0.45, light=(bars.bar_x(1), BASE - 1100))
    cam(E(9) + 0.05, X2 + 30, TOP + 2660, 0.86, 0.4, radius=3200, strength=0.45, light=(bars.bar_x(1), BASE - 1100))
    cam(t_st + 0.55, X2 - 30, TOP + 2670, 0.865, -0.2, radius=3200, strength=0.45, light=(bars.bar_x(0), BASE - 900))   # 10 stayers
    cam(E(10) + 0.1, X2, TOP + 2680, 0.87, -0.3, radius=3400, strength=0.4, light=(X2, TOP + 3000))

    # ============================================================ E  11  the lead shrinks
    EY = TOP + 1500                                                             # top of the lead bar
    ex0, ew = X3 - 1550, 3100
    add(Flow([(X2 + 1900, EY - 300), (X3 - 2250, EY - 300)], L(11) - 0.2, dur=0.5, **link))
    add(Txt("LEO'S 10-YEAR LEAD", ex0, TOP + 270, 250, L(11) + 0.15, rgb=S.mute, align="left", track=0.08))
    t_shr = W(11, "shrinks") - 0.05
    add(ShrinkBar(ex0, EY, ew, 440, GAP / 1e3, REAL_GAP / 1e3, L(11) + 0.2, t_shr, dur=max(0.8, W(11, "eleven") + 0.15 - t_shr),
                  num_size=1000, ghost_label=f"${GAP / 1e3:.0f}K AT THE EXAMPLE RAISES"))
    add(Txt(f"SAME EXAMPLE AT {REAL_SWITCHER:.1%} AND {REAL_STAYER:.1%}", ex0, EY + 830, 200, W(11, "eleven") + 0.3, rgb=S.mute, align="left",
            track=0.06, max_w=ew))
    cue("impact", W(11, "eleven") + 0.15, 0.4)

    cam(L(11) + 0.5, X3, EY - 250, 0.9, 0.2, radius=3000, strength=0.4)                     # 11 the full bar
    cam(t_shr + 0.1, X3, EY - 230, 0.91, 0.1, radius=3000, strength=0.4)
    cam(W(11, "eleven") + 0.5, X3 - 60, EY - 300, 0.97, -0.3, radius=2500, light=(ex0 + 700, EY - 300))   # what is left
    cam(E(11) + 0.1, X3 - 60, EY - 280, 0.98, -0.3, radius=2500, light=(ex0 + 700, EY - 300))

    # ============================================================ F  12  the other side
    FY = TOP + 4650                                                             # centre of the photo
    add(Flow([(X3, EY + 1010), (X3, FY - 1450)], L(12) - 0.2, dur=0.45, **link))
    add(Txt("THE OTHER SIDE", X3, FY - 1100, 250, L(12) + 0.05, rgb=S.mute, track=0.1))
    pr = add(Print("P02", X3, FY, 3200, rot=0.8, t_in=L(12) + 0.1, pin=False, border=0.02))
    costs = (("NEW-JOB RISK", X3 - 620, FY + 640, -2.0, W(12, "risk") - 0.05),
             ("LOST BONUSES", X3 + 560, FY + 1090, 1.5, W(12, "bonuses") - 0.05),
             ("BENEFITS RESET", X3 - 380, FY + 1540, -1.0, W(12, "benefits") - 0.05))
    for text, x, y, rot, t0 in costs:
        add(Tag(text, x, y, 310, t0, rot=rot, rgb=RED))
        cue("impact", t0, 0.22)
    add(Shade(X3 - 2100, TOP - 300, X3 + 2100, EY + 960, L(12) + 0.2, t_back, 0.8))          # the lead bar steps back

    cam(L(12) + 0.5, X3, FY + 450, 0.9, -0.2, radius=3200, strength=0.4)                    # 12 the office
    cam(W(12, "risk") + 0.35, X3 - 40, FY + 520, 0.92, 0.2, radius=3000, strength=0.42)
    cam(W(12, "benefits") + 0.4, X3, FY + 620, 0.94, -0.1, radius=2900, strength=0.42)
    cam(E(12) + 0.1, X3, FY + 640, 0.94, -0.2, radius=2900, strength=0.42)

    # ============================================================ G  13  the lesson
    n2y = BOT - 470; n1y = n2y - 1620
    add(Flow([(X3, FY + 2020), (X3, n1y - 1150)], L(13) - 0.2, dur=0.4, **link))
    add(Txt("KNOW YOUR MARKET VALUE", X3, n1y - 720, 330, L(13) + 0.1, rgb=GOLD, track=0.06, max_w=3300))
    n1 = add(Node(X3, n1y, 3300, 1000, W(13, "ask") - 0.1, title="1   ASK FOR A RAISE", sub="WITH MARKET DATA", kind="tint", rgb=GOLD))
    n2 = add(Node(X3, n2y, 3300, 900, W(13, "move") - 0.05, title="2   SWITCH JOBS", kind="solid", rgb=GREEN))
    add(Flow.link(n1, n2, W(13, "and") - 0.05, dur=0.45, fa=0.14, fb=0.14, width=64, rgb=GREEN, label="IF THE ANSWER IS NO",
                  label_size=260, gain=0.3))
    add(Shade(X3 - 2100, FY - 1500, X3 + 2100, FY + 2000, L(13) + 0.2, t_back, 0.8))         # the costs step back

    cam(L(13) + 0.5, X3, n1y + 420, 0.92, 0.2, radius=2900, light=(X3, n1y - 100))          # 13 ask
    cam(W(13, "move") + 0.4, X3 + 40, n1y + 640, 0.9, -0.2, radius=3100, strength=0.42, light=(X3, n1y + 700))   # ... then move
    cam(E(13) + 0.05, X3 + 40, n1y + 670, 0.9, -0.2, radius=3100, strength=0.42, light=(X3, n1y + 700))

    # ============================================================ 14  the whole board; the light back on the $62,000
    end_card(film, doc, "ASK FOR A RAISE OR SWITCH JOBS?", (X1 - 1800, TOP, X3 + 1800, BOT), t_move=E(14) + 0.2,
             sub="THE 10-YEAR MATH", light=(X1, ny), frac=0.052)
    film.fade_in, film.fade_out = 0.0, 0.25
    return film
