"""L024_inflation: items this film adds to the kit (films/_kit/kit.py is not edited by film stages).

The world: THE PENNY. One giant copper coin lying on navy velvet, seen from straight above. A SPIRAL GROOVE is cut
into its face from the rim to the centre and the film travels it INWARD: every turn is smaller than the last (money
that quietly shrinks). Along the groove sit the STATIONS: dark mirror-polished fields (3800 x 1760, a station's content
box 3600 x 1600 inside) sunk into the copper. Between two chapters the groove passes a HALLMARK plaque (the chapter's
payoff, struck into it at the chapter's end) and a raised MEDALLION (the next chapter's numeral and title). The coin's
legend runs round its rim; the centre is a raised boss (the finale). Dark aged copper with a turned (lathe) finish and
a sheen; cream type; ONE accent, VERDIGRIS, the green that time leaves on copper: the key figure of a line, the marks,
what inflation takes. The copper gathers patina toward the centre (the later chapters): the coin ages as the film goes.
Second motif, the film's unit: ONE BILL = $100 (cream bills; buying power that is gone = a hollow verdigris bill that
is still there: "nobody took a single bill").

Written for L024 (stage 1):
    Spiral      the groove's geometry: s (arc length from station 1A) -> (x, y, phi, r); slot(j) = the j-th slot centre
    Coin        the board: velvet, the coin (copper, turned lines, sheen, patina, rim + reeding, legend, centre boss),
                the groove (reeded channel), the stations' mirror fields, the hallmark plates, the medallions (with
                their numeral, title and years). base(c, res, rect, a) redraws the plain board inside a world rect
    CoinBand    the caption mask: the plain board over the bottom of the frame
    Veil        lets an old cluster sink back into its field (the plain board drawn over a world rect at `strength`)
    Strike_     a die strike: a white flash + ring on a medallion or plate (sound "stamp", a small shake)
    Hallmark    the chapter's payoff struck into its plate (kicker, line, accent line), struck at t_in
    draw_unit   one unit token: kind 'bill' (ONE BILL = $100) or 'cent' (a small copper coin); styles 'ink', 'lost'
                (buying power gone: hollow, dashed verdigris), 'accent', 'ghost' (dashed slot), 'dim'; frac < 1 = cut
    Units       the unit chart: a grid of bills / cents; counts=[(t, n, dur)] fill / empty in order; paint=[(lo, hi, t,
                style)] restyles ranges (hi may be fractional: 96.4 -> the 97th bill is 0.4 ink, 0.6 lost);
                ghost=(n, t0, t1) dashed slots; origin 'top' (rows fill downward) or 'bottom' (a pile). cell_xy(i),
                width(), height()
    BigBill     ONE generic bill drawn big ($ + an oval, no real design); cut=(t, frac): from t the part right of
                frac turns hollow verdigris (what one dollar no longer buys)
    Envelope    a generic envelope (a bill in the mail); dashed=True = one that never comes
    PriceTags   a row of paper price tags on strings (no prices on them); each lifts (up) or sinks (down) on its cue
    Icon        generic line icons: home, basket, pump, car, cross, phone, bank, chart (draw_icon)
Copied from films/L023_netflix_blockbuster/items.py (recoloured through the constants below): Strike, Rule, Arrow,
Block, Hatch, Shift, Bracket, Words, Grow, Excerpt, NameCard, QuoteSlip, LoopArrow, Sticker, Marker, CurveArrow,
Zigzag (paper slips: dark ink on cream paper, verdigris marks).
All in world px, all with t_in / t_out and bounds(). Later stages: add new reusable items HERE (with a line in this
docstring), not in a chapter module.
"""
import math

import numpy as np
import skia
from engine import (SAMPLING, Item, clamp, draw_text, drop_anim, ease_in_out, ease_out_back, ease_out_cubic, paint, paper_fill, partial_path,
                    ramp, text_width)

import kit

# ---------------------------------------------------------------- colours (the penny)
VELVET = (12, 20, 36)              # navy velvet under the coin (brand navy)
VELVET_HI = (24, 36, 58)
COPPER = (140, 76, 46)             # aged copper, the coin's face
COPPER_DK = (86, 46, 30)
COPPER_HI = (212, 132, 86)         # the bevels, the rim's lit edge
SHEEN = (246, 172, 122)            # the key light on turned copper
GROOVE = (44, 26, 20)              # the spiral channel
FIELD = (24, 25, 31)               # a station's mirror field (sunk, polished: it reflects the dark room)
FIELD_HI = (46, 46, 54)            # the field's lit centre
MEDAL = (196, 120, 78)             # a raised medallion's face (bright copper)
MEDAL_INK = (58, 28, 16)           # type struck into bright copper
PATINA = (70, 138, 116)            # verdigris crust on the copper (decor; dull)
INK = (247, 236, 216)              # cream: type, plain figures, plain bills
MUTE = (192, 168, 148)             # warm grey: small labels, notes, sources
ACCENT = (96, 212, 178)            # THE accent: verdigris
ACCENT_FILL = (62, 176, 146)       # verdigris fills (bars, stickers)
ACCENT_DEEP = (14, 112, 92)        # verdigris as TYPE on cream paper
GHOST = (132, 100, 86)             # dashed skeletons, empty slots, waiting bills
PAPER = (243, 233, 212)            # cream slips, cards, bills
PAPER_INK = (44, 30, 26)           # ink on paper
PAPER_MUTE = (132, 114, 102)       # grey rows / small type on paper
WINDOW = FIELD                     # (names used by the copied L023 items)
RED = ACCENT

# ---------------------------------------------------------------- geometry (world px)
WIN_W, WIN_H = 3800, 1760          # a station's mirror field (its content box 3600 x 1600 sits inside it)
PLATE_W, PLATE_H = 3400, 1300      # a hallmark plate / a medallion (the turn's two signs)
SLOT = 4600.0                      # arc length between two slots along the groove
PITCH = 4600.0                     # radial distance between two turns of the groove
B_SP = PITCH / (2 * math.pi)       # r = R0 - B_SP * phi
R_END = 6500.0                     # radius of the last slot (chapter 6's hallmark)
R_BOSS = 3600.0                    # the raised centre (the finale)
R_LEGEND = 21950.0                 # the legend's baseline circle
R_RIM0, R_COIN = 21200.0, 23400.0  # the rim band: from R_RIM0 to the coin's edge
GROOVE_W = 120.0
_TEX = {}


class Spiral:
    """The groove: an Archimedean spiral r = R0 - B_SP * phi, phi clockwise from 12 o'clock (x = r sin phi,
    y = -r cos phi), coin centre (0, 0). s = arc length from slot 0 (station 1A). R0 is solved so slot n_slots-1
    lands on R_END."""

    def __init__(self, n_slots):
        self.n = n_slots
        lo, hi = 12000.0, 30000.0
        for _ in range(60):
            R0 = (lo + hi) / 2
            self._build(R0)
            if self.r_at((n_slots - 1) * SLOT) > R_END:
                hi = R0
            else:
                lo = R0
        self.R0 = R0
        self._build(R0)

    def _build(self, R0):
        ph = np.linspace(0, (R0 - 2000) / B_SP, 60000)
        r = R0 - B_SP * ph
        ds = np.sqrt(r ** 2 + B_SP ** 2)
        self._ph, self._r = ph, r
        self._s = np.concatenate([[0.0], np.cumsum(0.5 * (ds[1:] + ds[:-1]) * np.diff(ph))])

    def phi_at(self, s):
        return float(np.interp(s, self._s, self._ph))

    def r_at(self, s):
        return float(np.interp(s, self._s, self._r))

    def xy(self, s):
        p = self.phi_at(s); r = self.R0 - B_SP * p
        return r * math.sin(p), -r * math.cos(p)

    def slot(self, j):
        return self.xy(j * SLOT)

    def tangent(self, s):
        """unit direction of travel (inward, clockwise) at s"""
        x0, y0 = self.xy(s - 30); x1, y1 = self.xy(s + 30)
        d = math.hypot(x1 - x0, y1 - y0) or 1.0
        return (x1 - x0) / d, (y1 - y0) / d

    def points(self, s0, s1, step=120.0):
        """(phi, r) samples from s0 to s1 (s < 0: the lead-in from the rim at 12 o'clock is handled by Coin)"""
        ss = np.arange(max(0.0, s0), s1 + step, step)
        ph = np.interp(ss, self._s, self._ph)
        return ph, self.R0 - B_SP * ph


# ---------------------------------------------------------------- textures
def _periodic_noise(n, sigma, seed):
    """Smooth tileable noise (n x n), unit variance (from L022)."""
    rng = np.random.default_rng(seed)
    f = np.fft.fft2(rng.standard_normal((n, n)))
    k = np.fft.fftfreq(n)
    kx, ky = np.meshgrid(k, k)
    f *= np.exp(-(kx ** 2 + ky ** 2) * (2 * math.pi * sigma) ** 2 / 2)
    out = np.real(np.fft.ifft2(f))
    return (out - out.mean()) / (out.std() + 1e-9)


def _rgba_img(arr):
    return skia.Image.fromarray(np.ascontiguousarray(arr), colorType=skia.ColorType.kRGBA_8888_ColorType).withDefaultMipmaps()


def grain_tex():
    """512 x 512 tileable grey grain (alpha only): metal and velvet texture, tinted by the paint."""
    if "grain" not in _TEX:
        n = 512
        rng = np.random.default_rng(31)
        v = _periodic_noise(n, 9, 5) * 1.0 + _periodic_noise(n, 2.2, 6) * 0.7 + rng.standard_normal((n, n)) * 0.9
        v = np.clip(128 + v * 26, 0, 255).astype(np.uint8)
        arr = np.dstack([v, v, v, np.full((n, n), 255, np.uint8)])
        _TEX["grain"] = _rgba_img(arr)
    return _TEX["grain"]


def _tile(c, img, rect, tile, p):
    n = img.width()
    src = skia.Rect.MakeLTRB(1, 1, n - 1, n - 1)
    x0 = math.floor(rect.left() / tile) * tile; y0 = math.floor(rect.top() / tile) * tile
    y = y0
    while y < rect.bottom():
        x = x0
        while x < rect.right():
            c.drawImageRect(img, src, skia.Rect.MakeXYWH(x, y, tile + 0.5, tile + 0.5), SAMPLING, p, skia.Canvas.kStrict_SrcRectConstraint)
            x += tile
        y += tile


def _hash(i):
    return (math.sin(i * 12.9898 + 78.233) * 43758.5453) % 1.0


# ====================================================================== the board

class Coin(Item):
    """The board: velvet + ONE coin with its spiral groove, the stations' fields, the plates and medallions.
    fields = [(x, y)] station centres; plates = [(x, y)] hallmark plates; medals = [(x, y, numeral, title, years)];
    spiral = Spiral; s_end = arc length where the groove runs into the centre boss. Drawn live, culled to the view."""
    z = -95
    legend = "INFLATION EXPLAINED   ✦   WHY YOUR MONEY QUIETLY SHRINKS   ✦   ONE BILL = $100   ✦   DRAWN FOR THIS VIDEO, NOT A REAL COIN   ✦   "

    def __init__(self, spiral, fields, plates, medals, s_end, t_in=-5.0):
        super().__init__(t_in, None, None, False)
        self.sp, self.fields, self.plates, self.medals, self.s_end = spiral, fields, plates, medals, s_end
        # the groove's reeding ticks (every 64 px of arc) and the patina spots, precomputed
        ph, r = spiral.points(0, s_end, 64.0)
        self.tick = np.stack([r * np.sin(ph), -r * np.cos(ph), ph], axis=1)
        rng = np.random.default_rng(7)
        pts = []
        boxes = [(x, y, WIN_W / 2 + 60, WIN_H / 2 + 60) for x, y in fields] + \
                [(x, y, PLATE_W / 2 + 80, PLATE_H / 2 + 80) for x, y in plates] + \
                [(m[0], m[1], PLATE_W / 2 + 80, PLATE_H / 2 + 80) for m in medals]
        while len(pts) < 1800:
            rr = R_RIM0 * math.sqrt(rng.random()); th = rng.random() * 2 * math.pi
            w = (1 - rr / R_RIM0) ** 1.6                          # more patina toward the centre (later = older)
            if rr < R_BOSS + 200 or rng.random() > 0.15 + 0.85 * w:
                continue
            x, y = rr * math.sin(th), -rr * math.cos(th)
            if any(abs(x - bx) < hw and abs(y - by) < hh for bx, by, hw, hh in boxes):
                continue
            pts.append((x, y, 40 + 150 * rng.random() ** 2.0, (0.25 + 0.5 * rng.random()) * (0.25 + 0.75 * w)))
        self.patina = np.array(pts)

    # ---------------------------------------------------------------- drawing helpers
    def _velvet(self, c, res, rect, a):
        c.drawRect(rect, paint(VELVET, a))
        k = max(res.screen_scale, 1e-4)
        tile = 900.0
        while tile * k < 160:
            tile *= 2
        p = skia.Paint(AntiAlias=False); p.setAlphaf(clamp(a) * 0.16); p.setBlendMode(skia.BlendMode.kOverlay)
        _tile(c, grain_tex(), rect, tile, p)

    def _rings(self, c, res, rect, a):
        """the turned (lathe) finish: fine concentric lines whose brightness drifts in broad bands, culled to the view"""
        k = max(res.screen_scale, 1e-4)
        sp = 6.0 / k                                            # about 6 screen px apart
        corners = [(rect.left(), rect.top()), (rect.right(), rect.top()), (rect.left(), rect.bottom()), (rect.right(), rect.bottom())]
        inside = rect.left() <= 0 <= rect.right() and rect.top() <= 0 <= rect.bottom()
        rmax = min(R_RIM0, max(math.hypot(x, y) for x, y in corners))
        cx_ = min(max(0.0, rect.left()), rect.right()); cy_ = min(max(0.0, rect.top()), rect.bottom())
        rmin = 0.0 if inside else math.hypot(cx_, cy_)
        if rmin >= rmax:
            return
        # broad bands (world scale, the same at every zoom): a few hundred px wide, brighter and darker
        sp_b = 140.0
        for i in range(max(1, int(rmin / sp_b)), int(rmax / sp_b) + 1):
            rr = i * sp_b
            v = 0.55 * math.sin(rr / 410.0 + 1.3) + 0.35 * math.sin(rr / 1270.0 + 0.4) + 0.25 * math.sin(rr / 173.0)
            rgb = COPPER_HI if v > 0 else (40, 18, 10)
            c.drawCircle(0, 0, rr, paint(rgb, a * min(0.16, abs(v) * 0.13), stroke=sp_b))
        if sp > 300:
            return
        i0, i1 = int(rmin / sp), int(rmax / sp) + 1
        if i1 - i0 > 400:
            sp *= (i1 - i0) / 400.0
            i0, i1 = int(rmin / sp), int(rmax / sp) + 1
        lw = max(1.0 / k, sp * 0.3)
        for i in range(max(i0, 1), i1):
            h = _hash(i)
            rgb = (255, 196, 150) if h > 0.55 else (30, 14, 8)
            c.drawCircle(0, 0, i * sp, paint(rgb, a * (0.03 + 0.08 * abs(h - 0.55)), stroke=lw))

    def _sheen(self, c, rect, a):
        """turned metal under one key light: two bright lobes (and two dark ones) round the centre"""
        hi, lo = [], []
        pos = []
        for j in range(49):
            u = j / 48.0
            th = u * 2 * math.pi                             # skia sweep: 0 = 3 o'clock, clockwise
            v = math.cos(2 * (th - math.radians(-55)))
            hi.append(skia.Color(*SHEEN, int(255 * a * 0.62 * max(0.0, v) ** 2)))
            lo.append(skia.Color(0, 0, 0, int(255 * a * 0.42 * max(0.0, -v) ** 1.5)))
            pos.append(u)
        for cols in (lo, hi):
            g = skia.GradientShader.MakeSweep(0, 0, cols, pos)
            p = skia.Paint(AntiAlias=True); p.setShader(g)
            c.drawCircle(0, 0, R_COIN, p)
        # the face is very slightly domed: a soft darkening toward the rim
        rg = skia.GradientShader.MakeRadial(skia.Point(0, 0), R_RIM0, [skia.Color(0, 0, 0, 0), skia.Color(0, 0, 0, int(70 * a))],
                                            [0.55, 1.0])
        rp = skia.Paint(AntiAlias=True); rp.setShader(rg)
        c.drawCircle(0, 0, R_RIM0, rp)

    def _patina(self, c, res, rect, a):
        """verdigris crust: small clusters of specks (denser toward the centre)"""
        if not len(self.patina):
            return
        P = self.patina
        m = ((P[:, 0] > rect.left() - 300) & (P[:, 0] < rect.right() + 300) & (P[:, 1] > rect.top() - 300) & (P[:, 1] < rect.bottom() + 300))
        k = max(res.screen_scale, 1e-4)
        for j, (x, y, rad, al) in zip(np.nonzero(m)[0], P[m]):
            if rad * k < 0.8:
                continue
            for q in range(5):
                h1, h2, h3 = _hash(j * 7 + q), _hash(j * 13 + q * 3), _hash(j * 31 + q * 5)
                rr = rad * (0.25 + 0.45 * h3)
                ox, oy = (h1 - 0.5) * rad * 1.6, (h2 - 0.5) * rad * 1.6
                c.drawCircle(x + ox, y + oy, rr, paint(PATINA, a * al * (0.55 if q else 0.35)))
                if rr * k > 2:
                    c.drawCircle(x + ox - rr * 0.2, y + oy - rr * 0.25, rr * 0.45, paint((150, 206, 182), a * al * 0.35))

    def _groove(self, c, res, rect, a):
        k = max(res.screen_scale, 1e-4)
        pad = 600
        vis = skia.Rect.MakeLTRB(rect.left() - pad, rect.top() - pad, rect.right() + pad, rect.bottom() + pad)
        step = max(60.0, 6.0 / k)
        ph, r = self.sp.points(0, self.s_end, step)
        xs, ys = r * np.sin(ph), -r * np.cos(ph)
        m = (xs > vis.left()) & (xs < vis.right()) & (ys > vis.top()) & (ys < vis.bottom())
        if m.any():
            idx = np.nonzero(m)[0]
            lo, hi = max(0, idx[0] - 1), min(len(xs) - 1, idx[-1] + 1)
            for off, rgb, wd, al in ((0, GROOVE, GROOVE_W, 0.95), (GROOVE_W * 0.42, COPPER_HI, 14, 0.55), (-GROOVE_W * 0.42, (20, 10, 8), 12, 0.5)):
                rr = r[lo:hi + 1] + off
                path = skia.Path()
                path.moveTo(float(rr[0] * math.sin(ph[lo])), float(-rr[0] * math.cos(ph[lo])))
                for j in range(1, len(rr)):
                    p_ = ph[lo + j]
                    path.lineTo(float(rr[j] * math.sin(p_)), float(-rr[j] * math.cos(p_)))
                pp = paint(rgb, a * al, stroke=max(wd, 1.0 / k)); pp.setStrokeJoin(skia.Paint.kRound_Join)
                c.drawPath(path, pp)
            if k * 64 > 3.0:                                     # reeding across the channel
                T = self.tick
                mt = (T[:, 0] > vis.left()) & (T[:, 0] < vis.right()) & (T[:, 1] > vis.top()) & (T[:, 1] < vis.bottom())
                tp = paint((16, 8, 6), 0.55 * a, stroke=max(10, 1.0 / k))
                h = GROOVE_W * 0.36
                for x, y, p_ in T[mt]:
                    ux, uy = math.sin(p_), -math.cos(p_)
                    c.drawLine(x - ux * h, y - uy * h, x + ux * h, y + uy * h, tp)
        # the lead-in: from the rim straight down into station 1A (12 o'clock)
        x0, y0 = 0.0, -R_RIM0
        if vis.top() < -self.sp.R0 and vis.bottom() > y0 and vis.left() < 200 and vis.right() > -200:
            c.drawLine(x0, y0, 0, -self.sp.R0, paint(GROOVE, 0.95 * a, stroke=GROOVE_W))
            c.drawLine(GROOVE_W * 0.42, y0, GROOVE_W * 0.42, -self.sp.R0, paint(COPPER_HI, 0.55 * a, stroke=14))

    def _sunk(self, c, rect_, rad, a, fill=FIELD, hi=FIELD_HI):
        """a dark mirror field sunk into the copper: a bright lip, a shadowed top edge, a lit centre"""
        rr = skia.RRect.MakeRectXY(rect_, rad, rad)
        c.drawRRect(rr.makeOffset(0, 0), paint(COPPER_HI, 0.55 * a, stroke=34))           # the lip (catches the light)
        c.drawRRect(rr, paint(fill, a))
        g = skia.GradientShader.MakeRadial(skia.Point(rect_.centerX(), rect_.centerY() - rect_.height() * 0.08), rect_.width() * 0.62,
                                           [skia.Color(*hi, int(255 * a)), skia.Color(*fill, 0)])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g)
        c.drawRRect(rr, gp)
        sh = skia.GradientShader.MakeLinear([skia.Point(0, rect_.top()), skia.Point(0, rect_.top() + 140)],
                                            [skia.Color(0, 0, 0, int(150 * a)), skia.Color(0, 0, 0, 0)])
        sp = skia.Paint(AntiAlias=True); sp.setShader(sh)
        c.save(); c.clipRRect(rr, skia.ClipOp.kIntersect, True); c.drawRect(rect_, sp); c.restore()
        # a soft reflection across the polished field
        rg = skia.GradientShader.MakeLinear([skia.Point(rect_.left(), rect_.top()), skia.Point(rect_.right(), rect_.bottom())],
                                            [skia.Color(255, 255, 255, 0), skia.Color(255, 236, 220, int(16 * a)), skia.Color(255, 255, 255, 0)],
                                            [0.30, 0.42, 0.56])
        rgp = skia.Paint(AntiAlias=True); rgp.setShader(rg)
        c.drawRRect(rr, rgp)
        c.drawRRect(rr, paint((0, 0, 0), 0.45 * a, stroke=8))

    def _medal(self, c, res, x, y, numeral, title, years, a):
        """a raised medallion (bright copper, an oval cartouche) with the chapter's numeral, title and years"""
        w, h = PLATE_W, PLATE_H
        ov = skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h)
        c.drawOval(ov.makeOffset(40, 70), paint((0, 0, 0), 0.45 * a, blur=60))
        c.drawOval(ov, paint(MEDAL, a))
        g = skia.GradientShader.MakeLinear([skia.Point(x - w / 2, y - h / 2), skia.Point(x + w / 2, y + h / 2)],
                                           [skia.Color(255, 214, 170, int(120 * a)), skia.Color(0, 0, 0, int(70 * a))])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g)
        c.drawOval(ov, gp)
        c.drawOval(ov.makeInset(70, 70), paint(MEDAL_INK, 0.55 * a, stroke=12))
        c.drawOval(ov.makeInset(100, 100), paint(MEDAL_INK, 0.30 * a, stroke=6))
        k = max(res.screen_scale, 1e-4)
        if k * 300 < 4:
            return
        draw_text(c, res, f"CHAPTER {numeral}", x, y - 250, 120, "cond", MEDAL_INK, 0.85 * a, 0.16, "center")
        sz = min(300, kit.fit(res, title, w * 0.72, "cond", 0.04))
        draw_text(c, res, title, x, y + 110, sz, "cond", MEDAL_INK, a, 0.04, "center")
        draw_text(c, res, years, x, y + 300, 110, "cond", MEDAL_INK, 0.8 * a, 0.12, "center")

    def _rim(self, c, res, rect, a):
        k = max(res.screen_scale, 1e-4)
        ring = skia.Path(); ring.addCircle(0, 0, R_COIN); ring.addCircle(0, 0, R_RIM0); ring.setFillType(skia.PathFillType.kEvenOdd)
        c.drawPath(ring, paint(COPPER, a))
        g = skia.GradientShader.MakeRadial(skia.Point(0, 0), R_COIN,
                                           [skia.Color(*COPPER_DK, int(255 * a)), skia.Color(*COPPER_HI, int(200 * a)),
                                            skia.Color(*COPPER, int(255 * a)), skia.Color(*COPPER_DK, int(255 * a))],
                                           [R_RIM0 / R_COIN, (R_RIM0 + 250) / R_COIN, (R_COIN - 500) / R_COIN, 1.0])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g)
        c.drawPath(ring, gp)
        c.drawCircle(0, 0, R_RIM0, paint((0, 0, 0), 0.5 * a, stroke=30))
        c.drawCircle(0, 0, R_COIN - 380, paint(COPPER_HI, 0.5 * a, stroke=20))
        # reeding on the edge (culled by angle when close)
        if k * 40 > 2:
            n = 2400
            rp = paint((40, 20, 12), 0.55 * a, stroke=max(26, 1.0 / k))
            for j in range(n):
                th = 2 * math.pi * j / n
                x, y = math.sin(th) * R_COIN, -math.cos(th) * R_COIN
                if rect.left() - 400 < x < rect.right() + 400 and rect.top() - 400 < y < rect.bottom() + 400:
                    c.drawLine(math.sin(th) * (R_COIN - 300), -math.cos(th) * (R_COIN - 300), x, y, rp)
        # the legend round the rim (each glyph on the circle)
        if k * 900 > 3:
            self._legend(c, res, rect, a)

    def _legend(self, c, res, rect, a):
        size = 900
        txt = self.legend
        widths = [text_width(res, ch, size, "cond", 0.0) for ch in txt]
        circ = 2 * math.pi * R_LEGEND
        reps = max(1, int(circ // (sum(widths) * 1.15)))
        txt = txt * reps
        widths = widths * reps
        gap = (circ - sum(widths)) / len(txt)
        s = 0.0
        pad = 1500
        for ch, w in zip(txt, widths):
            th = (s + w / 2) / R_LEGEND
            s += w + gap
            x, y = R_LEGEND * math.sin(th), -R_LEGEND * math.cos(th)
            if not (rect.left() - pad < x < rect.right() + pad and rect.top() - pad < y < rect.bottom() + pad) or ch == " ":
                continue
            c.save(); c.translate(x, y); c.rotate(math.degrees(th))
            draw_text(c, res, ch, 0, size * 0.36, size, "cond", (70, 36, 22), 0.75 * a, 0.0, "center")
            draw_text(c, res, ch, -6, size * 0.36 - 8, size, "cond", (236, 170, 120), 0.55 * a, 0.0, "center")
            c.restore()

    def base(self, c, res, rect, a=1.0, shadow=True):
        """The plain board (no content) inside rect (world px)."""
        if a <= 0 or rect.width() <= 0 or rect.height() <= 0:
            return
        c.save(); c.clipRect(rect, skia.ClipOp.kIntersect, True)
        self._velvet(c, res, rect, a)
        far = max(abs(rect.left()), abs(rect.right())) > 0 and min(
            math.hypot(min(max(0.0, rect.left()), rect.right()), min(max(0.0, rect.top()), rect.bottom())), 1e9) > R_COIN + 200
        if not far:
            if shadow:
                c.drawCircle(160, 260, R_COIN, paint((0, 0, 0), 0.55 * a, blur=420))
            c.save()
            clip = skia.Path(); clip.addCircle(0, 0, R_COIN)
            c.clipPath(clip, skia.ClipOp.kIntersect, True)
            c.drawCircle(0, 0, R_COIN, paint(COPPER, a))
            k = max(res.screen_scale, 1e-4)
            tile = 700.0
            while tile * k < 140:
                tile *= 2
            gp = skia.Paint(AntiAlias=False); gp.setAlphaf(clamp(a) * 0.07); gp.setBlendMode(skia.BlendMode.kOverlay)
            _tile(c, grain_tex(), rect, tile, gp)
            self._rings(c, res, rect, a)
            self._sheen(c, rect, a)
            self._patina(c, res, rect, a)
            self._groove(c, res, rect, a)
            # the centre boss (raised)
            c.drawCircle(60, 90, R_BOSS, paint((0, 0, 0), 0.4 * a, blur=120))
            c.drawCircle(0, 0, R_BOSS, paint(MEDAL, a))
            bg = skia.GradientShader.MakeLinear([skia.Point(-R_BOSS, -R_BOSS), skia.Point(R_BOSS, R_BOSS)],
                                                [skia.Color(255, 214, 170, int(110 * a)), skia.Color(0, 0, 0, int(80 * a))])
            bp = skia.Paint(AntiAlias=True); bp.setShader(bg)
            c.drawCircle(0, 0, R_BOSS, bp)
            c.drawCircle(0, 0, R_BOSS - 120, paint(MEDAL_INK, 0.45 * a, stroke=12))
            vis = skia.Rect.MakeLTRB(rect.left() - 300, rect.top() - 300, rect.right() + 300, rect.bottom() + 300)
            for x, y in self.plates:
                r_ = skia.Rect.MakeXYWH(x - PLATE_W / 2, y - PLATE_H / 2, PLATE_W, PLATE_H)
                if skia.Rect.Intersects(r_, vis):
                    self._sunk(c, r_, 60, a)
            for x, y in self.fields:
                r_ = skia.Rect.MakeXYWH(x - WIN_W / 2, y - WIN_H / 2, WIN_W, WIN_H)
                if skia.Rect.Intersects(r_, vis):
                    self._sunk(c, r_, 150, a)
            for x, y, num, title, years in self.medals:
                r_ = skia.Rect.MakeXYWH(x - PLATE_W / 2, y - PLATE_H / 2, PLATE_W, PLATE_H)
                if skia.Rect.Intersects(r_, vis):
                    self._medal(c, res, x, y, num, title, years, a)
            self._rim(c, res, rect, a)
            c.restore()
        c.restore()

    def field_rect(self, x, y):
        return skia.Rect.MakeLTRB(x - WIN_W / 2, y - WIN_H / 2, x + WIN_W / 2, y + WIN_H / 2)

    def draw(self, c, res, t):
        self.base(c, res, res.view)


class CoinBand(Item):
    """The caption mask: the plain board over everything below `top` (a fraction of the frame height), soft edge,
    so no old cluster shows behind the burned captions. CoinBand(film, board, top=0.80, soft=0.03)"""
    z = 95

    def __init__(self, film, board, top=0.80, soft=0.03, t_in=-1.0, t_out=None):
        super().__init__(t_in, t_out, None, False)
        self.board, self.top, self.soft = board, top, soft

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        size = c.getBaseLayerSize()
        W, H = size.width(), size.height()
        y0, y1 = H * (self.top - self.soft), H * self.top
        m = c.getTotalMatrix()
        c.save(); c.resetMatrix()
        band = skia.Rect.MakeLTRB(0, y0, W, H)
        lp = skia.Paint(); lp.setAlphaf(a)
        c.saveLayer(band, lp)
        c.setMatrix(m)
        inv = skia.Matrix()
        if m.invert(inv):                                   # only the band's part of the world (a third of the work)
            pts = [inv.mapXY(x_, y_) for x_, y_ in ((0, y0), (W, y0), (0, H), (W, H))]
            xs_, ys_ = [p_.x() for p_ in pts], [p_.y() for p_ in pts]
            r_ = skia.Rect.MakeLTRB(min(xs_) - 40, min(ys_) - 40, max(xs_) + 40, max(ys_) + 40)
        else:
            r_ = res.view
        self.board.base(c, res, r_)
        c.resetMatrix()
        g = skia.GradientShader.MakeLinear([skia.Point(0, y0), skia.Point(0, y1)], [skia.Color(0, 0, 0, 0), skia.Color(0, 0, 0, 255)])
        mp = skia.Paint(); mp.setShader(g); mp.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(band, mp)
        c.restore(); c.restore()


class Veil(Item):
    """Lets an old cluster sink back into its field: the plain board drawn over a world rect at `strength`
    (0.6-0.9); t_out lifts it again.  Veil(board, x0, y0, x1, y1, t_in, t_out=None, strength=0.8, dur=0.5)"""
    z = 90

    def __init__(self, board, x0, y0, x1, y1, t_in, t_out=None, strength=0.8, dur=0.5, z=None):
        super().__init__(t_in, t_out, z, False)
        self.board, self.strength, self.dur = board, strength, dur
        self.rect = skia.Rect.MakeLTRB(min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1))

    def bounds(self, res):
        return self.rect

    def draw(self, c, res, t):
        a = ease_in_out(ramp(t, self.t_in, self.dur)) * self.fade(t) * self.strength
        v = res.view
        r = skia.Rect.MakeLTRB(max(self.rect.left(), v.left()), max(self.rect.top(), v.top()),
                               min(self.rect.right(), v.right()), min(self.rect.bottom(), v.bottom()))
        if a <= 0 or r.width() <= 0 or r.height() <= 0:
            return
        c.saveLayerAlpha(r, int(255 * clamp(a)))
        self.board.base(c, res, r, shadow=False)
        c.restore()


# ====================================================================== the turn's signs

class Strike_(Item):
    """A die strike on a medallion or plate: a white flash over the shape and an expanding verdigris-white ring, a
    stamp sound and a small shake. Strike_(x, y, w, h, t_in, oval=True)"""
    z = 74

    def __init__(self, x, y, w, h, t_in, oval=True, t_out=None, sfx=True, shake=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.w, self.h, self.oval, self.shake = x, y, w, h, oval, shake

    def visible(self, t):
        return self.t_in - 0.01 <= t < self.t_in + 0.8

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def cues(self):
        return [("stamp", self.t_in, 0.65, {})] if self.sfx else []

    def shakes(self):
        return [(self.t_in + 0.03, 5, 0.22)] if self.shake else []

    def draw(self, c, res, t):
        u = ramp(t, self.t_in, 0.6)
        if u <= 0 or u >= 1:
            return
        fl = (1 - u) ** 2
        r = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        p = paint((255, 246, 226), 0.55 * fl); p.setBlendMode(skia.BlendMode.kScreen)
        if self.oval:
            c.drawOval(r, p)
        else:
            c.drawRRect(skia.RRect.MakeRectXY(r, 60, 60), p)
        s = 1 + 0.25 * ease_out_cubic(u)
        rr = skia.Rect.MakeXYWH(self.x - self.w * s / 2, self.y - self.h * s / 2, self.w * s, self.h * s)
        rp = paint((220, 255, 240), 0.5 * fl, stroke=24)
        if self.oval:
            c.drawOval(rr, rp)
        else:
            c.drawRRect(skia.RRect.MakeRectXY(rr, 80, 80), rp)


class Hallmark(Item):
    """The chapter's payoff struck into its plate (a dark sunk plate on the groove): a small kicker, the line (cream)
    and the accent line (verdigris), punched in at t_in (scale 1.06 -> 1, a flash). Hallmark(x, y, t_in, kicker,
    line, accent, w=PLATE_W, h=PLATE_H, accent_t=None)"""
    z = 64

    def __init__(self, x, y, t_in, kicker="", line="", accent="", w=PLATE_W, h=PLATE_H, accent_t=None, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.w, self.h, self.kicker, self.line, self.accent = x, y, w, h, kicker, line, accent
        self.accent_t = accent_t

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def cues(self):
        return [("stamp", self.t_in, 0.7, {})] if self.sfx else []

    def shakes(self):
        return [(self.t_in + 0.04, 6, 0.25)]

    def texts_for_check(self, res):
        """(label, size, font, anchor) for the review tools (textsize.py)"""
        return [(self.kicker, 96, "cond", (self.x, self.y - self.h / 2 + 260)),
                (self.line, min(230, kit.fit(res, self.line, self.w * 0.84, "cond", 0.04)), "cond", (self.x, self.y + 40)),
                (self.accent, min(230, kit.fit(res, self.accent, self.w * 0.84, "cond", 0.04)), "cond", (self.x, self.y + 330))]

    def check_rect(self, res):
        return (self.x - self.w / 2, self.y - self.h / 2, self.x + self.w / 2, self.y + self.h / 2), "Hallmark"

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.08)
        if a <= 0:
            return
        s = 1.06 - 0.06 * ease_out_cubic(ramp(t, self.t_in, 0.2))
        c.save(); c.translate(self.x, self.y); c.scale(s, s)
        w = self.w
        draw_text(c, res, self.kicker, 0, -self.h / 2 + 260, 96, "cond", MUTE, a, 0.16, "center")
        c.drawLine(-w * 0.32, -self.h / 2 + 330, w * 0.32, -self.h / 2 + 330, paint(MUTE, 0.5 * a, stroke=6))
        sz = min(230, kit.fit(res, self.line, w * 0.84, "cond", 0.04))
        draw_text(c, res, self.line, 0, 40, sz, "cond", INK, a, 0.04, "center")
        aa = a if self.accent_t is None else a * ramp(t, self.accent_t, 0.3)
        if aa > 0:
            sz2 = min(230, kit.fit(res, self.accent, w * 0.84, "cond", 0.04))
            draw_text(c, res, self.accent, 0, 330, sz2, "cond", ACCENT, aa, 0.04, "center")
        c.restore()
        fl = (1 - ramp(t, self.t_in, 0.5)) ** 2
        if fl > 0:
            p = paint((255, 246, 226), 0.4 * fl); p.setBlendMode(skia.BlendMode.kScreen)
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h), 60, 60), p)


# ====================================================================== the unit: ONE BILL = $100

def draw_unit(c, kind, x, y, w, style, a, frac=1.0, s=1.0, outline=True):
    """One unit centred at (x, y), width w: kind 'bill' (w x 0.46w, a cream bill: border + oval; generic, no real
    design) or 'cent' (a small copper coin, diameter w). style: 'ink', 'lost' (hollow: a faint verdigris fill and a
    dashed verdigris edge: buying power that is gone), 'accent' (verdigris), 'ghost' (dashed slot), 'dim'.
    frac < 1 draws the unit cut (a bill from the left, a coin as a sector from 12 o'clock) with the rest dashed."""
    if a <= 0 or frac <= 0:
        return
    if style == "dim":
        a *= 0.28
    c.save(); c.translate(x, y); c.scale(s, s)
    if kind == "bill":
        h = w * 0.46
        rect = skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h)
        rad = w * 0.05
        if style in ("ghost", "lost"):
            rgb = GHOST if style == "ghost" else ACCENT
            if style == "lost":
                c.drawRRect(skia.RRect.MakeRectXY(rect, rad, rad), paint(ACCENT_FILL, 0.16 * a))
            p = paint(rgb, a, stroke=max(3, w * 0.03)); p.setPathEffect(skia.DashPathEffect.Make([w * 0.09, w * 0.06], 0))
            c.drawRRect(skia.RRect.MakeRectXY(rect.makeInset(w * 0.015, w * 0.015), rad, rad), p)
        else:
            fill = ACCENT_FILL if style == "accent" else PAPER
            ink = (12, 60, 48) if style == "accent" else PAPER_INK
            part = skia.Rect.MakeXYWH(-w / 2, -h / 2, w * min(frac, 1.0), h)
            c.save(); c.clipRect(part, skia.ClipOp.kIntersect, True)
            c.drawRRect(skia.RRect.MakeRectXY(rect, rad, rad), paint(fill, a))
            c.drawRect(rect.makeInset(w * 0.07, h * 0.13), paint(ink, 0.34 * a, stroke=max(2, w * 0.018)))
            c.drawOval(skia.Rect.MakeXYWH(-w * 0.13, -h * 0.27, w * 0.26, h * 0.54), paint(ink, 0.30 * a, stroke=max(2, w * 0.018)))
            c.restore()
            if frac < 0.999 and outline:
                p = paint(GHOST, 0.9 * a, stroke=max(3, w * 0.03)); p.setPathEffect(skia.DashPathEffect.Make([w * 0.09, w * 0.06], 0))
                c.drawRRect(skia.RRect.MakeRectXY(rect.makeInset(w * 0.015, w * 0.015), rad, rad), p)
    else:                                                         # 'cent'
        r = w * 0.5
        if style in ("ghost", "lost"):
            rgb = GHOST if style == "ghost" else ACCENT
            if style == "lost":
                c.drawCircle(0, 0, r, paint(ACCENT_FILL, 0.16 * a))
            p = paint(rgb, a, stroke=max(3, w * 0.05)); p.setPathEffect(skia.DashPathEffect.Make([w * 0.14, w * 0.1], 0))
            c.drawCircle(0, 0, r * 0.94, p)
        else:
            fill = ACCENT_FILL if style == "accent" else COPPER_HI
            path = skia.Path()
            if frac >= 0.999:
                path.addCircle(0, 0, r)
            else:
                path.moveTo(0, 0); path.arcTo(skia.Rect.MakeLTRB(-r, -r, r, r), -90, 360 * frac, False); path.close()
            c.drawPath(path, paint(fill, a))
            c.save(); c.clipPath(path, skia.ClipOp.kIntersect, True)
            c.drawCircle(0, 0, r * 0.8, paint((60, 30, 18), 0.45 * a, stroke=max(2, w * 0.05)))
            c.drawCircle(-r * 0.25, -r * 0.3, r * 0.35, paint((255, 226, 190), 0.25 * a))
            c.restore()
            if frac < 0.999 and outline:
                p = paint(GHOST, 0.9 * a, stroke=max(3, w * 0.05)); p.setPathEffect(skia.DashPathEffect.Make([w * 0.14, w * 0.1], 0))
                c.drawCircle(0, 0, r * 0.94, p)
    c.restore()


class Units(Item):
    """The unit chart: `cols` units a row from (x, y) = the grid's TOP-LEFT corner (origin 'top': rows fill downward)
    or its BOTTOM-LEFT corner (origin 'bottom': a pile that grows upward); w = a unit's width, gap between cells.
    counts = [(t, n, dur)]: from t the grid moves to n units over dur, unit by unit in order (n may be fractional:
    the unit at floor(n) is drawn cut). paint = [(lo, hi, t, style)]: units lo..hi-1 take `style` from t (0.25 s
    fade); hi may be fractional (lo, 96.4): the 97th unit is then covered 0.4 from the left, the rest of it keeps
    its style. A style range may also START on a fraction (96.4, 100): the 97th unit's right 0.6 takes the style.
    ghost=(n, t0, t1): dashed slots for n units from t0 to t1.  Units(x, y, "bill", 10, 150, t_in, counts=[(t, 100, 1.0)])"""
    z = 24

    def __init__(self, x, y, kind, cols, w, t_in, counts=(), paint=(), gap=None, ghost=None, origin="top", t_out=None, z=None,
                 sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.kind, self.cols, self.w, self.origin = x, y, kind, cols, w, origin
        self.h = w * (0.46 if kind == "bill" else 1.0)
        self.gap = w * 0.12 if gap is None else gap
        self.counts = sorted(counts)
        self.paints = sorted(paint, key=lambda p: p[2])
        self.ghost = ghost
        self.nmax = max([n for _, n, _ in self.counts] + ([ghost[0]] if ghost else [0]))

    def cell_xy(self, i):
        """centre of unit i"""
        r, k = divmod(i, self.cols)
        x = self.x + k * (self.w + self.gap) + self.w / 2
        if self.origin == "top":
            return x, self.y + r * (self.h + self.gap) + self.h / 2
        return x, self.y - r * (self.h + self.gap) - self.h / 2

    def rows(self, n=None):
        n = self.nmax if n is None else n
        return max(1, math.ceil(n / self.cols))

    def width(self):
        return self.cols * (self.w + self.gap) - self.gap

    def height(self, n=None):
        return self.rows(n) * (self.h + self.gap) - self.gap

    def check_rect(self, res):
        h = self.height()
        y0 = self.y if self.origin == "top" else self.y - h
        return (self.x, y0, self.x + self.width(), y0 + h), "Units"

    def bounds(self, res):
        h = self.height()
        y0 = self.y if self.origin == "top" else self.y - h
        return skia.Rect.MakeLTRB(self.x - 300, y0 - 300, self.x + self.width() + 300, y0 + h + 300)

    def cues(self):
        if not self.sfx:
            return []
        out, prev = [], 0.0
        for t, n, d in self.counts:
            if t > 0:
                out.append(("ticks" if n > prev else "whoosh", t, 0.35 if n > prev else 0.25, {}))
            prev = n
        return out

    def state(self, t):
        prev, c_, target = 0.0, 0.0, 0.0
        for (t0, n, d) in self.counts:
            if t < t0:
                break
            u = ease_in_out(ramp(t, t0, max(d, 1e-3)))
            c_ = prev + (n - prev) * u
            target = n
            prev = n
        return c_, target

    def segments(self, i, t):
        """[(x0, x1, style, prev_style, alpha)] for unit i at t: the unit split into parts (0..1 from the left), each
        with its style; a part whose paint is still fading in also carries the style it fades from."""
        segs = [[0.0, 1.0, "ink", "ink", 1.0]]
        for (lo, hi, tp, sty) in self.paints:
            if t < tp:
                continue
            x0, x1 = clamp(lo - i), clamp(hi - i)
            if x1 <= x0:
                continue
            al = ramp(t, tp, 0.25)
            out = []
            for s0, s1, st, pv, sa in segs:
                if s1 <= x0 or s0 >= x1:
                    out.append([s0, s1, st, pv, sa]); continue
                if s0 < x0:
                    out.append([s0, x0, st, pv, sa])
                out.append([max(s0, x0), min(s1, x1), sty, st, al])
                if s1 > x1:
                    out.append([x1, s1, st, pv, sa])
            segs = out
        return segs

    def draw(self, c, res, t):
        a = ramp(t, self.t_in, 0.2) * self.fade(t)
        if a <= 0:
            return
        if self.ghost:
            gn, g0, g1 = self.ghost
            ga = a * ramp(t, g0, 0.3) * (1 - ramp(t, g1, 0.3) if g1 is not None else 1)
            if ga > 0:
                for i in range(int(math.ceil(gn))):
                    x, y = self.cell_xy(i)
                    draw_unit(c, self.kind, x, y, self.w, "ghost", ga * 0.8)
        cur, target = self.state(t)
        if cur <= 0:
            return
        whole, frac = int(math.floor(target + 1e-9)), target - math.floor(target + 1e-9)
        n_draw = int(math.ceil(cur - 1e-9))
        for i in range(n_draw):
            x, y = self.cell_xy(i)
            f = 1.0 if i < whole else (frac if (i == whole and frac > 1e-6) else 1.0)
            pop = clamp((cur - i) * 1.5)
            s = 0.55 + 0.45 * ease_out_back(pop, 1.6) if pop < 1 else 1.0
            segs = self.segments(i, t)
            if len(segs) == 1 and segs[0][4] >= 1.0:
                draw_unit(c, self.kind, x, y, self.w, segs[0][2], a, f, s)
                continue
            ww, hh = self.w * s, self.h * s
            for s0, s1, st, pv, sa in segs:
                c.save()
                c.clipRect(skia.Rect.MakeLTRB(x - ww / 2 + ww * s0 - (2 if s0 > 0 else 40), y - hh, x - ww / 2 + ww * s1 + (2 if s1 < 1 else 40),
                                              y + hh), skia.ClipOp.kIntersect, True)
                if sa < 1.0:
                    draw_unit(c, self.kind, x, y, self.w, pv, a * (1 - sa), f, s, outline=False)
                draw_unit(c, self.kind, x, y, self.w, st, a * sa, f, s, outline=(s0 <= 0 and s1 >= 1))
                c.restore()


# ====================================================================== small drawings

class BigBill(Item):
    """ONE generic bill drawn big (w x 0.46w): cream, a border, an oval, the denomination `label` in two corners
    (generic: no portrait, seal or legal text). cut=(t, frac, dur): from t the part right of frac turns hollow
    (dashed verdigris): what the same bill no longer buys. BigBill(x, y, w, t_in, label="$1", rot=0, cut=None)"""
    z = 26

    def __init__(self, x, y, w, t_in, label="$1", rot=0.0, cut=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.label, self.rot, self.cut = x, y, w, label, rot, cut

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.w * 0.6, self.w * 2, self.w * 1.2)

    def check_rect(self, res):
        return (self.x - self.w / 2, self.y - self.w * 0.23, self.x + self.w / 2, self.y + self.w * 0.23), "BigBill"

    def cues(self):
        out = [("slide", self.t_in, 0.4, {})] if self.sfx and self.t_in > 0 else []
        if self.sfx and self.cut:
            out.append(("snip", self.cut[0], 0.5, {}))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.25)
        if a <= 0:
            return
        w = self.w; h = w * 0.46
        lift = (1 - ease_out_cubic(ramp(t, self.t_in, 0.4))) * 120
        c.save(); c.translate(self.x, self.y + lift); c.rotate(self.rot)
        rect = skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h)
        c.drawRect(rect.makeOffset(30, 50), paint((0, 0, 0), 0.4 * a, blur=40))
        keep = 1.0
        if self.cut:
            tc, fr, dur = (self.cut + (0.6,))[:3]
            keep = 1 - (1 - fr) * ease_in_out(ramp(t, tc, dur))
        solid = skia.Rect.MakeXYWH(-w / 2, -h / 2, w * keep, h)
        c.save(); c.clipRect(solid, skia.ClipOp.kIntersect, True)
        c.drawRect(rect, paint(PAPER, a))
        c.drawRect(rect.makeInset(w * 0.04, h * 0.08), paint(PAPER_INK, 0.45 * a, stroke=max(4, w * 0.008)))
        c.drawRect(rect.makeInset(w * 0.055, h * 0.11), paint(PAPER_INK, 0.25 * a, stroke=max(3, w * 0.004)))
        c.drawOval(skia.Rect.MakeXYWH(-w * 0.12, -h * 0.30, w * 0.24, h * 0.60), paint(PAPER_INK, 0.40 * a, stroke=max(4, w * 0.008)))
        for j in range(9):                                               # fine engraving inside the oval
            c.drawOval(skia.Rect.MakeXYWH(-w * 0.12 + j * w * 0.012, -h * 0.30 + j * h * 0.03, w * 0.24 - j * w * 0.024,
                                          h * 0.60 - j * h * 0.06), paint(PAPER_INK, 0.10 * a, stroke=max(2, w * 0.003)))
        sz = h * 0.26
        draw_text(c, res, self.label, -w / 2 + w * 0.08, -h / 2 + h * 0.08 + sz, sz, "cond", PAPER_INK, 0.8 * a, 0.02, "left")
        draw_text(c, res, self.label, w / 2 - w * 0.08, h / 2 - h * 0.12, sz, "cond", PAPER_INK, 0.8 * a, 0.02, "right")
        c.restore()
        if keep < 0.999:
            gone = skia.Rect.MakeLTRB(-w / 2 + w * keep, -h / 2, w / 2, h / 2)
            c.drawRect(gone, paint(ACCENT_FILL, 0.14 * a))
            p = paint(ACCENT, a, stroke=max(5, w * 0.008)); p.setPathEffect(skia.DashPathEffect.Make([w * 0.025, w * 0.016], 0))
            c.drawRect(gone.makeInset(3, 3), p)
        c.restore()


class Envelope(Item):
    """A generic envelope (a bill in the mail), w x 0.62w, cream with the flap's V; dashed=True: only a dashed outline
    (one that never comes). Envelope(x, y, w, t_in, rot=0, dashed=False)"""
    z = 26

    def __init__(self, x, y, w, t_in, rot=0.0, dashed=False, rgb=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.rot, self.dashed = x, y, w, rot, dashed
        self.rgb = rgb or (ACCENT if dashed else PAPER)

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.w, self.w * 2, self.w * 2)

    def cues(self):
        return [("pop", self.t_in, 0.4, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.25)
        if a <= 0:
            return
        w = self.w; h = w * 0.62
        s = 0.9 + 0.1 * ease_out_back(ramp(t, self.t_in, 0.35), 1.4)
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot); c.scale(s, s)
        rect = skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h)
        flap = skia.Path(); flap.moveTo(-w / 2, -h / 2); flap.lineTo(0, h * 0.08); flap.lineTo(w / 2, -h / 2)
        if self.dashed:
            p = paint(self.rgb, a, stroke=max(6, w * 0.014)); p.setPathEffect(skia.DashPathEffect.Make([w * 0.04, w * 0.028], 0))
            c.drawRect(rect, p); c.drawPath(flap, p)
        else:
            c.drawRect(rect.makeOffset(24, 40), paint((0, 0, 0), 0.4 * a, blur=36))
            c.drawRect(rect, paint(self.rgb, a))
            c.drawPath(flap, paint(PAPER_MUTE, 0.8 * a, stroke=max(5, w * 0.01)))
            c.drawRect(skia.Rect.MakeXYWH(w / 2 - w * 0.2, -h / 2 + w * 0.05, w * 0.14, w * 0.12), paint(PAPER_MUTE, 0.5 * a, stroke=5))
        c.restore()


class PriceTags(Item):
    """A row of paper price tags hanging on strings from a rail at y (no prices on them: grey rows). tags =
    [(x, t, dy)]: tag at x moves by dy (negative = up) at t with a small verdigris arrow (up) or a grey one (down).
    PriceTags(tags, y, t_in, w=300)"""
    z = 26

    def __init__(self, tags, y, t_in, w=300, rail=True, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.tags, self.y, self.w, self.rail = list(tags), y, w, rail

    def bounds(self, res):
        xs = [x for x, _, _ in self.tags]
        return skia.Rect.MakeLTRB(min(xs) - 600, self.y - 1200, max(xs) + 600, self.y + 1400)

    def check_rect(self, res):
        xs = [x for x, _, _ in self.tags]
        return (min(xs) - self.w / 2, self.y - 20, max(xs) + self.w / 2 + 80, self.y + 220 + self.w * 1.45 + 120), "PriceTags"

    def cues(self):
        return [("tick", t, 0.25, {}) for _, t, _ in self.tags] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        w = self.w; h = w * 1.45
        if self.rail:
            xs = [x for x, _, _ in self.tags]
            c.drawLine(min(xs) - w, self.y, max(xs) + w, self.y, paint(MUTE, 0.45 * a, stroke=8))
        for j, (x, tt, dy) in enumerate(self.tags):
            u = ease_out_back(ramp(t, tt, 0.45), 1.3)
            off = dy * u
            sway = math.sin(max(0.0, t - tt) * 7) * math.exp(-max(0.0, t - tt) * 3) * 4 if t > tt else 0
            ty = self.y + 220 + off
            c.drawLine(x, self.y, x, ty, paint(MUTE, 0.7 * a, stroke=5))
            c.save(); c.translate(x, ty); c.rotate(sway + (j % 3 - 1) * 2.0)
            path = skia.Path()
            path.moveTo(-w / 2, w * 0.25); path.lineTo(0, 0); path.lineTo(w / 2, w * 0.25); path.lineTo(w / 2, h); path.lineTo(-w / 2, h); path.close()
            c.save(); c.translate(14, 22); c.drawPath(path, paint((0, 0, 0), 0.35 * a, blur=20)); c.restore()
            c.drawPath(path, paint(PAPER, a))
            c.drawCircle(0, w * 0.22, w * 0.07, paint(FIELD, a))
            for r_ in range(3):
                c.drawRect(skia.Rect.MakeXYWH(-w * 0.32, w * 0.55 + r_ * w * 0.26, w * (0.64 if r_ != 1 else 0.44), w * 0.09), paint(PAPER_MUTE, 0.55 * a))
            c.restore()
            if t >= tt and dy:
                aa = a * ramp(t, tt + 0.15, 0.25)
                up = dy < 0
                ax_ = x + w * 0.75
                ay0, ay1 = (ty + h * 0.75, ty + h * 0.25) if up else (ty + h * 0.25, ty + h * 0.75)
                rgb = ACCENT if up else MUTE
                c.drawLine(ax_, ay0, ax_, ay1, paint(rgb, aa, stroke=14))
                hd = 50 if up else -50
                hp = skia.Path(); hp.moveTo(ax_, ay1 - hd * 0.4); hp.lineTo(ax_ - 40, ay1 + hd * 0.6); hp.lineTo(ax_ + 40, ay1 + hd * 0.6); hp.close()
                c.drawPath(hp, paint(rgb, aa))


def draw_icon(c, res, kind, x, y, w, rgb, a, lw=None, bg=FIELD):
    """A line icon centred at (x, y), width w, in `rgb` (generic drawings, no brand): 'home', 'basket', 'pump' (a fuel
    pump), 'car', 'cross' (a medical cross), 'phone', 'bank' (columns), 'chart' (a rising line)."""
    if a <= 0:
        return
    lw = lw or max(8.0, w * 0.06)
    p = paint(rgb, a, stroke=lw); p.setStrokeJoin(skia.Paint.kRound_Join); p.setStrokeCap(skia.Paint.kRound_Cap)
    f = paint(rgb, a)
    c.save(); c.translate(x, y)
    h = w
    if kind == "home":
        path = skia.Path(); path.moveTo(-w * 0.42, -h * 0.02); path.lineTo(0, -h * 0.40); path.lineTo(w * 0.42, -h * 0.02); c.drawPath(path, p)
        c.drawRect(skia.Rect.MakeLTRB(-w * 0.30, -h * 0.10, w * 0.30, h * 0.36), p)
        c.drawRect(skia.Rect.MakeLTRB(-w * 0.08, h * 0.10, w * 0.08, h * 0.36), p)
    elif kind == "basket":
        path = skia.Path(); path.moveTo(-w * 0.44, -h * 0.08); path.lineTo(w * 0.44, -h * 0.08); path.lineTo(w * 0.32, h * 0.34)
        path.lineTo(-w * 0.32, h * 0.34); path.close(); c.drawPath(path, p)
        c.drawArc(skia.Rect.MakeLTRB(-w * 0.26, -h * 0.40, w * 0.26, h * 0.12), 180, 180, False, p)
        for k in (-1, 0, 1):
            c.drawLine(k * w * 0.13, -h * 0.02, k * w * 0.10, h * 0.28, p)
    elif kind == "pump":
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-w * 0.30, -h * 0.40, w * 0.10, h * 0.38), w * 0.04, w * 0.04), p)
        c.drawRect(skia.Rect.MakeLTRB(-w * 0.22, -h * 0.30, w * 0.02, h * -0.10), f)
        path = skia.Path(); path.moveTo(w * 0.10, -h * 0.20); path.lineTo(w * 0.30, -h * 0.05); path.lineTo(w * 0.30, h * 0.22)
        path.lineTo(w * 0.40, h * 0.22); path.lineTo(w * 0.40, -h * 0.25); c.drawPath(path, p)
    elif kind == "car":
        path = skia.Path(); path.moveTo(-w * 0.44, h * 0.14); path.lineTo(-w * 0.44, -h * 0.02); path.lineTo(-w * 0.28, -h * 0.06)
        path.lineTo(-w * 0.16, -h * 0.26); path.lineTo(w * 0.18, -h * 0.26); path.lineTo(w * 0.30, -h * 0.06); path.lineTo(w * 0.44, -h * 0.02)
        path.lineTo(w * 0.44, h * 0.14); path.close(); c.drawPath(path, p)
        for k in (-1, 1):
            c.drawCircle(k * w * 0.25, h * 0.16, w * 0.09, paint(bg, a)); c.drawCircle(k * w * 0.25, h * 0.16, w * 0.09, p)
    elif kind == "cross":
        r = w * 0.36
        c.drawCircle(0, 0, r * 1.15, p)
        c.drawRect(skia.Rect.MakeLTRB(-r * 0.22, -r * 0.7, r * 0.22, r * 0.7), f)
        c.drawRect(skia.Rect.MakeLTRB(-r * 0.7, -r * 0.22, r * 0.7, r * 0.22), f)
    elif kind == "phone":
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-w * 0.20, -h * 0.40, w * 0.20, h * 0.40), w * 0.06, w * 0.06), p)
        c.drawLine(-w * 0.06, h * 0.30, w * 0.06, h * 0.30, p)
    elif kind == "bank":
        path = skia.Path(); path.moveTo(-w * 0.44, -h * 0.16); path.lineTo(0, -h * 0.40); path.lineTo(w * 0.44, -h * 0.16); path.close(); c.drawPath(path, p)
        for k in range(4):
            xx = -w * 0.30 + k * w * 0.20
            c.drawLine(xx, -h * 0.08, xx, h * 0.26, p)
        c.drawLine(-w * 0.44, h * 0.36, w * 0.44, h * 0.36, p)
    elif kind == "chart":
        c.drawLine(-w * 0.40, -h * 0.38, -w * 0.40, h * 0.34, p); c.drawLine(-w * 0.40, h * 0.34, w * 0.42, h * 0.34, p)
        path = skia.Path(); path.moveTo(-w * 0.30, h * 0.20); path.lineTo(-w * 0.06, h * 0.02); path.lineTo(w * 0.10, h * 0.10); path.lineTo(w * 0.36, -h * 0.26)
        c.drawPath(path, p)
    c.restore()


class Icon(Item):
    """A generic line icon (draw_icon) that pops in; t_hi: turns verdigris. Icon(kind, x, y, w, t_in, rgb=INK)"""
    z = 30

    def __init__(self, kind, x, y, w, t_in, rgb=INK, t_hi=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.kind, self.x, self.y, self.w, self.rgb, self.t_hi = kind, x, y, w, rgb, t_hi

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.w, self.w * 2, self.w * 2)

    def cues(self):
        return [("pop", self.t_in, 0.3, {})] if self.sfx else []

    def draw(self, c, res, t):
        u = ramp(t, self.t_in, 0.3); a = self.fade(t) * min(1.0, u * 2)
        if a <= 0:
            return
        s = 0.6 + 0.4 * ease_out_back(u, 1.6)
        rgb = self.rgb
        if self.t_hi is not None and t >= self.t_hi:
            v = ramp(t, self.t_hi, 0.3)
            rgb = tuple(int(self.rgb[i] + (ACCENT[i] - self.rgb[i]) * v) for i in range(3))
        c.save(); c.translate(self.x, self.y); c.scale(s, s)
        draw_icon(c, res, self.kind, 0, 0, self.w, rgb, a)
        c.restore()


# ====================================================================== copied from films/L023_netflix_blockbuster/items.py

class Strike(Item):
    """A grease-pencil strike through a rect: two slightly crooked strokes that draw on (cerise). Strike(x0, y0, x1,
    y1, t_in, dur=0.35, width=26)"""
    z = 66

    def __init__(self, x0, y0, x1, y1, t_in, dur=0.35, width=26, rgb=ACCENT, t_out=None, z=None, sfx=True, passes=2):
        super().__init__(t_in, t_out, z, sfx)
        self.r = (x0, y0, x1, y1); self.dur, self.wd, self.rgb, self.passes = dur, width, rgb, passes

    def bounds(self, res):
        x0, y0, x1, y1 = self.r
        return skia.Rect.MakeLTRB(min(x0, x1) - 200, min(y0, y1) - 200, max(x0, x1) + 200, max(y0, y1) + 200)

    def cues(self):
        return [("pencil", self.t_in, 0.5, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t)
        x0, y0, x1, y1 = self.r
        for k in range(self.passes):
            u = ease_out_cubic(ramp(t, self.t_in + k * self.dur * 0.7, self.dur))
            if u <= 0 or a <= 0:
                continue
            dy = (k - 0.5) * (y1 - y0) * 0.18
            p = paint(self.rgb, a * (0.95 - 0.15 * k), stroke=self.wd * (1 - 0.2 * k)); p.setStrokeCap(skia.Paint.kRound_Cap)
            path = skia.Path(); path.moveTo(x0, (y0 + y1) / 2 + dy + (y1 - y0) * 0.1)
            path.quadTo((x0 + x1) / 2, (y0 + y1) / 2 + dy - (y1 - y0) * 0.12, x1, (y0 + y1) / 2 + dy - (y1 - y0) * 0.06)
            c.drawPath(partial_path(path, u), p)


class Rule(Item):
    """A straight line that draws on from a to b. dash=(on, off) makes it dashed.
    Rule((x0, y0), (x1, y1), t_in, dur=0.5, width=12, rgb=INK, dash=None)"""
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
    Block(x0, y0, x1, y1, t_in, dur=0.6, rgb=INK, grow="right" | "left" | "up" | "down", radius=10)
    dash=(on, off): only a dashed outline that fades in (a 'ghost' / an empty slot); width = its stroke."""
    z = 20

    def __init__(self, x0, y0, x1, y1, t_in, dur=0.6, rgb=None, grow="right", radius=10, dash=None, width=12,
                 alpha=1.0, t_out=None, z=None, sfx=False, ease=ease_out_cubic, **style):
        super().__init__(t_in, t_out, z, sfx)
        self.ease = ease                                   # stage 3: e.g. a gentle linear growth over several seconds
        self.st = kit._style(style)
        self.r = (min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1))
        self.dur, self.grow, self.radius, self.dash, self.wd, self.alpha = dur, grow, radius, dash, width, alpha
        self.rgb = rgb if rgb is not None else self.st.ink

    def bounds(self, res):
        l, t, r, b = self.r
        return skia.Rect.MakeLTRB(l - 250, t - 250, r + 250, b + 250)

    def cues(self):
        return [("pop", self.t_in, 0.5, {})] if self.sfx else []

    def draw(self, c, res, t):
        u = self.ease(ramp(t, self.t_in, self.dur)); a = self.fade(t) * self.alpha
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
        rad = min(self.radius, rect.width() / 2, rect.height() / 2)
        c.drawRRect(skia.RRect.MakeRectXY(rect, rad, rad), paint(self.rgb, a))


def _hatch(c, rect, rgb, a, spacing=40, width=7, frame=True, ang=45):
    if a <= 0 or rect.width() <= 0 or rect.height() <= 0:
        return
    c.save(); c.clipRect(rect)
    p = paint(rgb, 0.8 * a, stroke=width)
    h = rect.height()
    x = rect.left() - h
    while x < rect.right():
        c.drawLine(x, rect.bottom(), x + h, rect.top(), p)
        x += spacing
    c.restore()
    if frame:
        c.drawRect(rect, paint(rgb, 0.9 * a, stroke=width * 1.2))


class Hatch(Item):
    """A rectangle filled with diagonal hatching that grows on (orange by default: a gap that is growth; ICE: melted).
    Hatch(x0, y0, x1, y1, t_in, dur=0.5, rgb=ACCENT, grow="right" | "left" | "up" | "down", spacing=40, width=7)"""
    z = 22

    def __init__(self, x0, y0, x1, y1, t_in, dur=0.5, rgb=ACCENT, grow="right", spacing=40, width=7, frame=True, alpha=1.0, t_out=None,
                 z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.r = (min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1))
        self.dur, self.grow, self.spacing, self.wd, self.frame, self.alpha, self.rgb = dur, grow, spacing, width, frame, alpha, rgb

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


class Shift(Item):
    """Slides another item: drawn moved by `a` = (dx, dy) until t0, then travels to `b` over `dur` and stays there.
    add(Shift(card, a=(-1400, 0), b=(0, 0), t0=.., dur=0.8))   (add the Shift, not the child)."""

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


class Bracket(Item):
    """A bracket drawn on left -> right: a line from x0 to x1 at y with end ticks `tick` long (positive = ticks point
    down, negative = up). Bracket(x0, x1, y, t_in, tick=60, dur=0.45, width=12, rgb=ACCENT)"""
    z = 55

    def __init__(self, x0, x1, y, t_in, tick=60, dur=0.45, width=12, rgb=ACCENT, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.x1, self.y, self.tick, self.dur, self.wd, self.rgb = x0, x1, y, tick, dur, width, rgb

    def bounds(self, res):
        return skia.Rect.MakeLTRB(min(self.x0, self.x1) - 200, self.y - abs(self.tick) - 200, max(self.x0, self.x1) + 200,
                                  self.y + abs(self.tick) + 200)

    def cues(self):
        return [("pencil", self.t_in, 0.35, {})] if self.sfx else []

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        p = paint(self.rgb, a, stroke=self.wd); p.setStrokeCap(skia.Paint.kRound_Cap)
        xe = self.x0 + (self.x1 - self.x0) * u
        c.drawLine(self.x0, self.y + self.tick, self.x0, self.y, p)
        c.drawLine(self.x0, self.y, xe, self.y, p)
        if u > 0.98:
            c.drawLine(self.x1, self.y, self.x1, self.y + self.tick, p)


class Words(Item):
    """One line of type in several colours: runs = [(text, rgb), ...] drawn side by side (cond caps), rises in like
    kit Txt. (x, y) = baseline anchor (align left / center / right of the whole line). width(res)."""
    z = 70

    def __init__(self, runs, x, y, size, t_in=0.0, align="left", track=0.04, font="cond", t_out=None, z=None, max_w=None):
        super().__init__(t_in, t_out, z, False)
        self.runs, self.x, self.y, self.size, self.align, self.track, self.font, self.max_w = list(runs), x, y, size, align, track, font, max_w

    def _size(self, res):
        if not self.max_w:
            return self.size
        return min(self.size, kit.fit(res, "".join(t for t, _ in self.runs), self.max_w, self.font, self.track))

    def width(self, res):
        sz = self._size(res)
        return sum(text_width(res, t, sz, self.font, self.track) for t, _ in self.runs)

    def bounds(self, res):
        w = self.width(res)
        x0 = self.x - w / 2 if self.align == "center" else self.x - w if self.align == "right" else self.x
        return skia.Rect.MakeLTRB(x0 - 150, self.y - self.size * 1.3, x0 + w + 150, self.y + self.size * 0.6)

    def draw(self, c, res, t):
        a = ramp(t, self.t_in, 0.22) * self.fade(t)
        if a <= 0:
            return
        sz = self._size(res)
        w = self.width(res)
        x = self.x - w / 2 if self.align == "center" else self.x - w if self.align == "right" else self.x
        y = self.y + (1 - ease_out_cubic(ramp(t, self.t_in, 0.35))) * sz * 0.22
        for txt, rgb in self.runs:
            draw_text(c, res, txt, x, y, sz, self.font, rgb, a, self.track, "left")
            x += text_width(res, txt, sz, self.font, self.track)


class Grow(Item):
    """Scales another item about an anchor (ax, ay): drawn at s0 until t0, grows to s1 over dur, then stays; optional
    pulses (t, amp, dur) add a brief swell. Replace the child in film.items with the Grow (copied from L021).
    Grow(child, ax, ay, s0=1.0, s1=1.25, t0=.., dur=0.8, pulses=())"""

    def __init__(self, child, ax, ay, s0=1.0, s1=1.25, t0=0.0, dur=0.8, pulses=()):
        super().__init__(child.t_in, child.t_out, child.z, child.sfx)
        self.child, self.ax, self.ay, self.s0, self.s1, self.t0, self.dur, self.pulses = child, ax, ay, s0, s1, t0, dur, list(pulses)

    def scale(self, t):
        s = self.s0 + (self.s1 - self.s0) * ease_in_out(ramp(t, self.t0, self.dur))
        for tp, amp, d in self.pulses:
            if tp <= t < tp + d:
                s *= 1 + amp * math.sin(math.pi * (t - tp) / d)
        return s

    def visible(self, t):
        return self.child.visible(t)

    def bounds(self, res):
        bb = self.child.bounds(res)
        if bb is None:
            return None
        k = max(self.s0, self.s1) * 1.15
        return skia.Rect.MakeLTRB(self.ax + (bb.left() - self.ax) * k, self.ay + (bb.top() - self.ay) * k,
                                  self.ax + (bb.right() - self.ax) * k, self.ay + (bb.bottom() - self.ay) * k)

    def cues(self):
        return self.child.cues() if self.sfx else []

    def shakes(self):
        return self.child.shakes()

    def draw(self, c, res, t):
        s = self.scale(t)
        c.save(); c.translate(self.ax, self.ay); c.scale(s, s); c.translate(-self.ax, -self.ay)
        self.child.draw(c, res, t); c.restore()


class Excerpt(Item):
    """A typeset page of a real document lying on the sheet: white paper, a kicker (what it is, its date), grey rows
    (never filler words) and ONE real passage in serif, with '…' where it is cut. A RECREATION: set only words that
    were really written, say so on screen (TYPESET EXCERPT) and list it in photos.json recreations.
    Excerpt(x, y, w, h, t_in, kicker="APPLE 10-K · FISCAL 1997", text="significant voluntary employee turnover",
            size=120, rows_before=3, rows_after=3, rot=0.0, lead=None)
    spans(res, phrase) -> [((cx, cy), width)] of the phrase on each wrapped line (rotation applied): for a red
    PenMark('underline', cx, cy + size*0.2, width, ...)."""
    z = 12

    def __init__(self, x, y, w, h, t_in, kicker="", text="", size=120, rows_before=3, rows_after=3, rot=0.0, lead=None,
                 seed=7, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.kicker, self.text, self.size, self.rot = x, y, w, h, kicker, text, size, rot
        self.rb, self.ra = rows_before, rows_after
        self.lead = lead or size * 1.42
        self.pad = w * 0.09
        rng = np.random.default_rng(seed)
        self.lens = [rng.uniform(0.6, 0.98) for _ in range(rows_before + rows_after)]
        self._lines = None

    def lines(self, res):
        if self._lines is None:
            out, line, maxw = [], "", self.w - 2 * self.pad
            for wd in self.text.split():
                trial = (line + " " + wd).strip()
                if text_width(res, trial, self.size, "serif") > maxw and line:
                    out.append(line); line = wd
                else:
                    line = trial
            out.append(line)
            self._lines = out
        return self._lines

    def _y0(self):
        nk = len(self.kicker.split("\n")) if self.kicker else 1       # a kicker with "\n" takes two lines
        return -self.h / 2 + self.h * 0.13 + self.size * 1.6 + (nk - 1) * self.size * 0.62 * 1.2   # first grey row

    def _ty(self, k):
        return self._y0() + (self.rb + k) * self.lead                    # baseline of text line k (local)

    def margin(self, res):
        """Paper left below the lowest row (or line of type), as a share of the page height. Keep it >= 0.07: the
        rows and the passage must sit ON the paper (ch1 F's first excerpt ran its last rows off the slip)."""
        n = len(self.lines(res))
        last = self._ty(n + self.ra - 1) - self.size * 0.3 + self.size * 0.15 if self.ra else self._ty(n - 1) + self.size * 0.3
        return (self.h / 2 - last) / self.h

    def spans(self, res, phrase):
        lines = self.lines(res)
        full = " ".join(lines)
        i = full.find(phrase)
        if i < 0:
            raise ValueError(f"{phrase!r} not in {full!r}")
        out, pos, th = [], 0, math.radians(self.rot)
        for k, ln in enumerate(lines):
            a, b = max(i, pos), min(i + len(phrase), pos + len(ln))
            if a < b:
                x0 = -self.w / 2 + self.pad + text_width(res, ln[:a - pos], self.size, "serif")
                pw = text_width(res, ln[a - pos:b - pos].strip(), self.size, "serif")
                dx, dy = x0 + pw / 2, self._ty(k) - self.size * 0.3
                out.append(((self.x + dx * math.cos(th) - dy * math.sin(th), self.y + dx * math.sin(th) + dy * math.cos(th)), pw))
            pos += len(ln) + 1
        return out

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
        off = 16 + 60 * lift
        c.drawRect(skia.Rect.MakeXYWH(-W / 2 + off * 0.4, -H / 2 + off, W, H), paint((60, 50, 40), 0.35 * a, blur=26 + 46 * lift))
        c.drawRect(skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), paint(PAPER, a))
        paper_fill(c, res, skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), 0.18 * a, 1.0)
        lx = -W / 2 + self.pad
        if self.kicker:
            kl = self.kicker.split("\n")
            ks = min([self.size * 0.62] + [kit.fit(res, k_, W - 2 * self.pad, "cond", 0.08) for k_ in kl])
            yk = -H / 2 + H * 0.13
            for j, k_ in enumerate(kl):
                draw_text(c, res, k_, lx, yk + j * self.size * 0.62 * 1.2, ks, "cond", PAPER_MUTE, a, 0.08, "left")
            yr = yk + (len(kl) - 1) * self.size * 0.62 * 1.2 + ks * 0.45
            c.drawLine(lx, yr, W / 2 - self.pad, yr, paint(PAPER_MUTE, 0.5 * a, stroke=5))
        rp = paint((196, 190, 182), 0.9 * a, stroke=self.size * 0.3); rp.setStrokeCap(skia.Paint.kRound_Cap)
        lines = self.lines(res)
        for k in range(self.rb):
            yy = self._y0() + k * self.lead - self.size * 0.3
            c.drawLine(lx, yy, lx + (W - 2 * self.pad) * self.lens[k], yy, rp)
        for k, ln in enumerate(lines):
            draw_text(c, res, ln, lx, self._ty(k), self.size, "serif", PAPER_INK, a, 0.0, "left")
        for k in range(self.ra):
            yy = self._ty(len(lines) + k) - self.size * 0.3
            c.drawLine(lx, yy, lx + (W - 2 * self.pad) * self.lens[self.rb + k], yy, rp)
        c.restore()


class NameCard(Item):
    """A white index card lying on the sheet: a small kicker (cond, grey), a NAME in serif (keeps lowercase: NeXT,
    iMac, Gil Amelio) and a few short lines in cond, each on its own cue. bar = a strip along the top (RED / INK).
    NameCard(x, y, w, h, t_in, kicker="", name="", t_name=None, name_size=170, lines=[("TEXT", t), ("TEXT", t, rgb)],
             line_size=100, rot=0.0, bar=None, name_font="serif")   (x, y) = centre."""
    z = 14

    def __init__(self, x, y, w, h, t_in, kicker="", name="", t_name=None, name_size=170, lines=(), line_size=100, rot=0.0,
                 bar=None, name_font="serif", t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.rot = x, y, w, h, rot
        self.kicker, self.name, self.ns, self.lines, self.ls, self.bar, self.nf = kicker, name, name_size, list(lines), line_size, bar, name_font
        self.t_name = t_in + 0.1 if t_name is None else t_name
        self.pad = w * 0.08

    def bounds(self, res):
        r = max(self.w, self.h) * 0.75 + 300
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def spare(self, res):
        """Card left under the last line's baseline, as a share of the card height (stage 3: assert >= 0.06; a card
        whose lines run off its bottom edge reads as a mistake)."""
        y = -self.h / 2 + self.h * 0.11
        if self.kicker:
            y += min(self.ls * 0.82, kit.fit(res, self.kicker, self.w - 2 * self.pad, "cond", 0.08))
        y += self.ns * 1.02 + self.ls * 0.5 + self.ls * 1.36 * len(self.lines)
        return (self.h / 2 - y) / self.h

    def cues(self):
        return [("pop", self.t_in, 0.55, {})] if self.sfx else []

    def draw(self, c, res, t):
        s, a, lift = drop_anim(t, self.t_in)
        a *= self.fade(t)
        if a <= 0:
            return
        W, H = self.w, self.h
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot + 2.5 * lift); c.scale(s, s)
        off = 16 + 60 * lift
        c.drawRect(skia.Rect.MakeXYWH(-W / 2 + off * 0.4, -H / 2 + off, W, H), paint((60, 50, 40), 0.35 * a, blur=24 + 46 * lift))
        c.drawRect(skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), paint(PAPER, a))
        paper_fill(c, res, skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), 0.18 * a, 1.0)
        if self.bar is not None:
            c.drawRect(skia.Rect.MakeXYWH(-W / 2, -H / 2, W, max(24, H * 0.05)), paint(self.bar, a))
        lx, wd = -W / 2 + self.pad, W - 2 * self.pad
        y = -H / 2 + H * 0.11
        if self.kicker:
            ks = min(self.ls * 0.82, kit.fit(res, self.kicker, wd, "cond", 0.08))
            y += ks
            draw_text(c, res, self.kicker, lx, y, ks, "cond", PAPER_MUTE, a, 0.08, "left")
        y += self.ns * 1.02
        na = a * ramp(t, self.t_name, 0.2)
        if self.name and na > 0:
            size = min(self.ns, kit.fit(res, self.name, wd, self.nf, 0.0))
            draw_text(c, res, self.name, lx, y, size, self.nf, PAPER_INK, na, 0.0, "left")
        c.drawLine(lx, y + self.ls * 0.5, W / 2 - self.pad, y + self.ls * 0.5, paint(PAPER_MUTE, 0.6 * a, stroke=6))
        y += self.ls * 0.5
        for ln in self.lines:
            txt, lt = ln[0], ln[1]
            rgb = ln[2] if len(ln) > 2 else PAPER_INK
            fnt = ln[3] if len(ln) > 3 else "cond"            # "serif" for a line that must keep lowercase (from NeXT)
            y += self.ls * 1.36
            la = a * ramp(t, lt, 0.22)
            if la > 0:
                tr = 0.04 if fnt == "cond" else 0.0
                size = min(self.ls * (1.12 if fnt != "cond" else 1.0), kit.fit(res, txt, wd, fnt, tr))
                draw_text(c, res, txt, lx, y, size, fnt, rgb, la, tr, "left")
        c.restore()


class QuoteSlip(Item):
    """White paper carrying ONE quoted passage in serif (the lines you give it), a red opening quote mark and a small
    source line under a rule. A typeset quote, NOT a facsimile: only words really said or written; list it in
    photos.json recreations.  QuoteSlip(x, y, w, h, t_in, lines=[...], source="...", size=150, rot=0.0)
    spans(res) -> [((cx, cy), width), ...]: the middle of each line of type in world px (rotation applied)."""
    z = 12

    def __init__(self, x, y, w, h, t_in, lines=(), source="", size=150, rot=0.0, mark=ACCENT, t_out=None, z=None, sfx=True,
                 src_size=None):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.lines, self.source, self.size, self.rot, self.mark = x, y, w, h, list(lines), source, size, rot, mark
        self.src_size = src_size          # stage 2: a source that must read at 1080p (>= 18 px caps): pass e.g. 66 and
        self.pad = w * 0.085              # split it over two lines with "\n"
        self.lead = size * 1.26
        self.y0 = -h / 2 + h * 0.2 + size * 0.75

    def _size(self, res):
        return min([self.size] + [kit.fit(res, ln, self.w - 2 * self.pad, "serif", 0.0) for ln in self.lines])

    def src_lines(self, res):
        """[(text, size)] of the source line(s) (split on '\\n')."""
        if not self.source:
            return []
        sz = self._size(res)
        cap = self.src_size or sz * 0.42
        lns = self.source.split("\n")
        ss = min([cap] + [kit.fit(res, ln, self.w - 2 * self.pad, "cond", 0.07) for ln in lns])
        return [(ln, ss) for ln in lns]

    def spare(self, res):
        """gap (world px) between the last quoted line's baseline and the source's rule: keep it >= 0.3 x the type"""
        sz = self._size(res)
        sl = self.src_lines(res)
        if not sl:
            return 999
        ss = sl[0][1]
        yb = self.h / 2 - self.h * 0.085
        rule = yb - (len(sl) - 1) * ss * 1.22 - max(sz * 0.55, ss * 1.3)
        return rule - (self.y0 + (len(self.lines) - 1) * self.lead)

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
        c.drawRect(skia.Rect.MakeXYWH(-W / 2 + off * 0.4, -H / 2 + off, W, H), paint((60, 50, 40), 0.35 * a, blur=24 + 46 * lift))
        c.drawRect(skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), paint(PAPER, a))
        paper_fill(c, res, skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), 0.18 * a, 1.0)
        lx = -W / 2 + self.pad
        draw_text(c, res, "“", lx - sz * 0.08, -H / 2 + H * 0.2 + sz * 0.38, sz * 1.9, "serif", self.mark, a, 0.0, "left")
        for k, ln in enumerate(self.lines):
            draw_text(c, res, ln, lx, self.y0 + k * self.lead, sz, "serif", PAPER_INK, a, 0.0, "left")
        sl = self.src_lines(res)
        if sl:
            yb = H / 2 - H * 0.085
            ss = sl[0][1]
            ry = yb - (len(sl) - 1) * ss * 1.22 - max(sz * 0.55, ss * 1.3)
            c.drawLine(lx, ry, W / 2 - self.pad, ry, paint(PAPER_MUTE, 0.6 * a, stroke=6))
            for j, (ln, s_) in enumerate(sl):
                draw_text(c, res, ln, lx, yb - (len(sl) - 1 - j) * ss * 1.22, s_, "cond", PAPER_MUTE, a, 0.07, "left")
        c.restore()


class LoopArrow(Item):
    """An arc of a ring with an arrowhead at its end, drawn on (pen): one leg of a loop diagram.
    LoopArrow(x, y, r, a0, sweep, t_in, dur=0.5, width=16, head=70, rgb=INK)   a0 in degrees (0 = 3 o'clock, -90 = 12
    o'clock); a NEGATIVE sweep runs counter-clockwise on screen."""
    z = 24

    def __init__(self, x, y, r, a0, sweep, t_in, dur=0.5, width=16, head=70, rgb=INK, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.a0, self.sweep, self.dur, self.wd, self.head, self.rgb = x, y, r, a0, sweep, dur, width, head, rgb

    def bounds(self, res):
        R = self.r + self.head + 300
        return skia.Rect.MakeLTRB(self.x - R, self.y - R, self.x + R, self.y + R)

    def cues(self):
        return [("pencil", self.t_in, 0.4, {"dur": round(max(0.3, self.dur), 2)})] if self.sfx else []

    def draw(self, c, res, t):
        u = ease_in_out(ramp(t, self.t_in, self.dur)); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        p = paint(self.rgb, a, stroke=self.wd)
        R = skia.Rect.MakeLTRB(self.x - self.r, self.y - self.r, self.x + self.r, self.y + self.r)
        c.drawArc(R, self.a0, self.sweep * u, False, p)
        if u < 0.12:
            return
        th = math.radians(self.a0 + self.sweep * u)
        ex, ey = self.x + self.r * math.cos(th), self.y + self.r * math.sin(th)
        d = -1.0 if self.sweep < 0 else 1.0                  # tangent direction of travel
        tx, ty = -math.sin(th) * d, math.cos(th) * d
        ang = math.atan2(ty, tx); h = self.head * clamp((u - 0.12) * 4)
        hp = skia.Path()
        hp.moveTo(ex + math.cos(ang) * h * 0.55, ey + math.sin(ang) * h * 0.55)
        hp.lineTo(ex + math.cos(ang + 2.5) * h, ey + math.sin(ang + 2.5) * h)
        hp.lineTo(ex + math.cos(ang - 2.5) * h, ey + math.sin(ang - 2.5) * h)
        hp.close()
        c.drawPath(hp, paint(self.rgb, a))




class Sticker(Item):
    """A round sticker slapped on (scale 1.5 -> 1, a stamp sound): cerise with white type by default ('LATE'). `text`
    may hold '\\n'. flip_t: the sticker flips over (0.5 s) and shows its back: `back` text on back_rgb (white paper
    with cerise type by default): the fee customers hated turned into the selling point.
    Sticker(x, y, r, t_in, text="LATE", rot=-12, flip_t=None, back="NO LATE\\nFEES")"""
    z = 62

    def __init__(self, x, y, r, t_in, text="LATE", rgb=ACCENT_FILL, text_rgb=(255, 255, 255), rot=-12.0, flip_t=None, back="",
                 back_rgb=PAPER, back_text_rgb=ACCENT_DEEP, t_out=None, z=None, sfx=True, shake=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.text, self.rgb, self.text_rgb, self.rot = x, y, r, text, rgb, text_rgb, rot
        self.flip_t, self.back, self.back_rgb, self.back_text_rgb, self.shake = flip_t, back, back_rgb, back_text_rgb, shake

    def bounds(self, res):
        R = self.r * 1.8 + 200
        return skia.Rect.MakeLTRB(self.x - R, self.y - R, self.x + R, self.y + R)

    def cues(self):
        out = [("stamp", self.t_in, 0.7, {})] if self.sfx else []
        if self.sfx and self.flip_t is not None:
            out.append(("whoosh", self.flip_t, 0.35, {}))
        return out

    def shakes(self):
        return [(self.t_in + 0.08, 6, 0.25)] if self.shake else []

    def _face(self, c, res, text, rgb, trgb, a):
        r = self.r
        c.drawCircle(0, 0, r, paint(rgb, a))
        c.drawCircle(0, 0, r * 0.9, paint(trgb, 0.35 * a, stroke=max(4, r * 0.02)))
        lns = text.split("\n")
        n = len(lns)
        sz = min([r * (0.62 if n == 1 else 0.44)] + [kit.fit(res, ln, r * (1.5 if n == 1 else 1.42), "cond", 0.04) for ln in lns])
        lead = sz * 1.02
        y0 = -(n - 1) * lead / 2 + sz * 0.36
        for j, ln in enumerate(lns):
            draw_text(c, res, ln, 0, y0 + j * lead, sz, "cond", trgb, a, 0.04, "center")

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.12)
        if a <= 0:
            return
        ss = 1.5 - 0.5 * ease_out_cubic(ramp(t, self.t_in, 0.18))
        sx, back, lift = 1.0, False, 0.0
        if self.flip_t is not None and t >= self.flip_t:
            u = ease_in_out(ramp(t, self.flip_t, 0.5))
            sx = abs(math.cos(math.pi * u))
            back = u >= 0.5
            lift = math.sin(math.pi * u)
        c.save(); c.translate(self.x, self.y - 60 * lift); c.rotate(self.rot + (8 * lift)); c.scale(ss * (1 + 0.12 * lift), ss * (1 + 0.12 * lift))
        c.drawCircle(14 + 40 * lift, 22 + 60 * lift, self.r * max(sx, 0.05), paint((0, 0, 0), 0.4 * a, blur=24 + 40 * lift))
        c.scale(max(sx, 0.02), 1.0)
        if back:
            self._face(c, res, self.back, self.back_rgb, self.back_text_rgb, a)
        else:
            self._face(c, res, self.text, self.rgb, self.text_rgb, a)
        c.restore()


class Marker(Item):
    """A grease-pencil highlight over a phrase on paper (cerise, multiply blend so the type stays dark): a bar w x h
    centred at (x, y), swept left -> right from t_in over dur. Use Excerpt.spans() for the positions; rot = the
    paper's rotation. Marker(x, y, w, h, t_in, dur=0.5, rot=0.0)"""
    z = 13

    def __init__(self, x, y, w, h, t_in, dur=0.5, rot=0.0, rgb=ACCENT, alpha=0.55, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.dur, self.rot, self.rgb, self.alpha = x, y, w, h, dur, rot, rgb, alpha

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w / 2 - 200, self.y - self.h - 200, self.x + self.w / 2 + 200, self.y + self.h + 200)

    def cues(self):
        return [("marker", self.t_in, 0.7, {})] if self.sfx else []

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        p = paint(self.rgb, self.alpha * a); p.setBlendMode(skia.BlendMode.kMultiply)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-self.w / 2 - 12, -self.h / 2, (self.w + 24) * u, self.h), 10, 10), p)
        c.restore()


def _arrowhead(c, x, y, ang, h, rgb, a):
    hp = skia.Path()
    hp.moveTo(x + math.cos(ang) * h * 0.55, y + math.sin(ang) * h * 0.55)
    hp.lineTo(x + math.cos(ang + 2.5) * h, y + math.sin(ang + 2.5) * h)
    hp.lineTo(x + math.cos(ang - 2.5) * h, y + math.sin(ang - 2.5) * h)
    hp.close()
    c.drawPath(hp, paint(rgb, a))


class CurveArrow(Item):
    """A curved pen arrow drawn on from a to b (a quadratic bend: bend = the sideways bow as a share of the length,
    + bows to the left of the direction of travel). dash=(on, off). CurveArrow((x0, y0), (x1, y1), t_in, bend=0.25)"""
    z = 58

    def __init__(self, a, b, t_in, bend=0.25, dur=0.5, width=16, head=64, rgb=INK, dash=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.a, self.b, self.dur, self.wd, self.head, self.rgb, self.dash = a, b, dur, width, head, rgb, dash
        (x0, y0), (x1, y1) = a, b
        dx, dy = x1 - x0, y1 - y0
        L = math.hypot(dx, dy) or 1.0
        self.ctrl = ((x0 + x1) / 2 + dy / L * bend * L, (y0 + y1) / 2 - dx / L * bend * L)
        self.path = skia.Path(); self.path.moveTo(x0, y0); self.path.quadTo(*self.ctrl, x1, y1)

    def bounds(self, res):
        r = self.path.getBounds()
        return skia.Rect.MakeLTRB(r.left() - 200, r.top() - 200, r.right() + 200, r.bottom() + 200)

    def mid(self):
        """the curve's middle point (for a label)"""
        (x0, y0), (x1, y1), (cx, cy) = self.a, self.b, self.ctrl
        return 0.25 * x0 + 0.5 * cx + 0.25 * x1, 0.25 * y0 + 0.5 * cy + 0.25 * y1

    def cues(self):
        return [("pencil", self.t_in, 0.4, {})] if self.sfx else []

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        p = paint(self.rgb, a, stroke=self.wd); p.setStrokeCap(skia.Paint.kRound_Cap)
        if self.dash:
            p.setPathEffect(skia.DashPathEffect.Make(list(self.dash), 0))
        pm = skia.PathMeasure(self.path, False)
        L = pm.getLength()
        c.drawPath(partial_path(self.path, max(0.0, u - self.head * 0.4 / max(L, 1))), p)
        if u > 0.1:
            pos, tan = pm.getPosTan(L * u)
            _arrowhead(c, pos.x(), pos.y(), math.atan2(tan.y(), tan.x()), self.head * clamp((u - 0.1) * 4), self.rgb, a)


class Zigzag(Item):
    """A grease-pencil zigzag (a clash, a spark) drawn on from a to b: n teeth of amplitude amp. Zigzag(a, b, t_in)"""
    z = 64

    def __init__(self, a, b, t_in, n=5, amp=90, dur=0.35, width=18, rgb=ACCENT, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        (x0, y0), (x1, y1) = a, b
        L = math.hypot(x1 - x0, y1 - y0) or 1.0
        nx, ny = -(y1 - y0) / L, (x1 - x0) / L
        self.path = skia.Path(); self.path.moveTo(x0, y0)
        for k in range(1, 2 * n):
            f = k / (2 * n)
            s = amp if k % 2 else -amp
            self.path.lineTo(x0 + (x1 - x0) * f + nx * s, y0 + (y1 - y0) * f + ny * s)
        self.path.lineTo(x1, y1)
        self.dur, self.wd, self.rgb = dur, width, rgb

    def bounds(self, res):
        r = self.path.getBounds()
        return skia.Rect.MakeLTRB(r.left() - 200, r.top() - 200, r.right() + 200, r.bottom() + 200)

    def cues(self):
        return [("pencil", self.t_in, 0.5, {})] if self.sfx else []

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        p = paint(self.rgb, a, stroke=self.wd); p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
        c.drawPath(partial_path(self.path, u), p)
