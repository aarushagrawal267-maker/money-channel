"""091 ZERODHA: HOW ZERODHA MAKES MONEY WITH ₹0 BROKERAGE.  Vertical Short (1080x1920), slate look, gold accent.
Remake of 030_zerodha: every number comes from pipeline/specs/030_zerodha.py (facts.py repeats its constants, source
comments and asserts; script.json fact_notes has the sources and dates).

One slate board, one camera, laid out as two columns that the camera snakes through (down the left, up the right):

    A  HOOK (frame 0)                         E  THE LESSON  Dalal Street photo,
       question, BSE photo, ₹0 brokerage,        INVESTING: CHEAP / TRADING: PAYS MOST OF IT
       ₹4,283 crore profit                          ^
    B  WHERE THE MONEY COMES FROM             D  NOT FREE  what an investor still pays (charges card)
       TRADERS -> ₹20 order chips                   ^
       a gold river (brokerage) and a green     C  THE CATCH  SEBI: 1,000 dots, 877 turn red (87.7%)
       river (interest), widths to scale,
       pour into ZERODHA; a pipe lends to
       MARGIN LOANS, ≈10% of revenue    ------>

World units are 4K px at zoom 1; a vertical frame at zoom z shows 3840/z x 6827/z. kit.Cam keeps every hero in the
top 70 % / left 88 % of the frame; kit.CaptionBand keeps the caption band clean. Every time comes from the voice
(kit.Timing: heard word times), so a new take re-times the film. Facts land with Land(): a number that is either
"?" or its real value, never a rolling in-between figure.

Items written here (not in the kit; reusable): River (a Sankey ribbon of a given width that pours along a path, with
streaks flowing in it), Chip (an order chip that drops in), DotGrid (a field of dots of which the first n turn a
colour in reading order), ChargeCard (a light card with header, rows of label ... value that write on, and a foot
line). Veil is copied from 080 / 090.
"""
import math
import pathlib
import sys

import skia

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "_kit"))    # films/_kit
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))                  # facts.py
import kit                                                                       # noqa: E402
import facts as F                                                                # noqa: E402
from kit import GOLD, GREEN, NAVY, RED, Cam, CaptionBand, Coins, Flow, Node, Num, SplitBar, Tag, Timing, Txt, end_card, fit  # noqa: E402
from engine import (Film, Item, PenMark, Print, Stamp, StringLine, clamp, draw_text, ease_in_out, ease_out_back,  # noqa: E402
                    ease_out_cubic, paint, paper_fill, ramp, rot_point, text_width, tile_image)

# ------------------------------------------------------------------ the look
LOOK = "slate"
INK = (246, 243, 236)
MUTE = (170, 182, 194)
GOLD_LT = (255, 226, 140)
GREEN_LT = (150, 240, 190)
GREY_DOT = (96, 108, 122)
CARD_INK = (24, 28, 36)
CARD_MUTE = (104, 106, 112)

# ------------------------------------------------------------------ the board
XL, XR = -2250, 2250                      # column centres
CW = 3300                                 # cluster width
A_TOP = -7600
K_RIV = 0.25                              # river width: world px per crore of income (to scale)
W_BROK = F.cr(F.BROKERAGE_FY26) * K_RIV   # 684.5
W_INT = F.cr(F.INTEREST_FY26) * K_RIV     # 567.25
assert abs(W_INT / W_BROK - F.INTEREST_FY26 / F.BROKERAGE_FY26) < 1e-9


# ------------------------------------------------------------------ custom items
class Veil(Item):
    """Lets an old cluster sink back into the board: the board's own texture is drawn over a world rectangle.
    t_out lifts it. (Same item as in 080 / 090.)"""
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


def _lerp(c0, c1, u):
    return tuple(int(a + (b - a) * u) for a, b in zip(c0, c1))


def s_path(x0, y0, y_bend, x1, y1):
    """A vertical path: straight down from (x0, y0) to y_bend, then a smooth S-curve sideways to (x1, y1)."""
    p = skia.Path(); p.moveTo(x0, y0); p.lineTo(x0, y_bend)
    if abs(x1 - x0) < 1:
        p.lineTo(x1, y1)
    else:
        m = (y_bend + y1) / 2
        p.cubicTo(x0, m, x1, m, x1, y1)
    return p


class River(Item):
    """A Sankey ribbon: money pouring along a path at a width that carries the amount. Draws on from the start
    over `dur` (a soft glowing front), then keeps flowing: lighter streaks run along it while it is on screen."""
    z = 22

    def __init__(self, path, width, t_in, dur, rgb, light, t_out=None, speed=900, sfx=True, gain=0.4):
        super().__init__(t_in, t_out, None, sfx)
        self.p, self.wd, self.dur, self.rgb, self.light, self.speed, self.gain = path, width, dur, rgb, light, speed, gain
        self.pm = skia.PathMeasure(path, False)
        self.len = self.pm.getLength()
        self.box = path.getBounds().makeOutset(width + 300, width + 300)

    def at(self, f):
        pos = self.pm.getPosTan(self.len * clamp(f))
        return (pos[0].x(), pos[0].y()) if pos else (0.0, 0.0)

    def reach(self, y):
        """When the pouring front passes world height y (the path runs downwards)."""
        lo, hi = 0.0, 1.0
        for _ in range(40):
            m = (lo + hi) / 2
            if self.at(ease_in_out(m))[1] < y:
                lo = m
            else:
                hi = m
        return self.t_in + self.dur * lo

    def bounds(self, res):
        return self.box

    def cues(self):
        return [("whoosh", self.t_in, self.gain, {})]

    def draw(self, c, res, t):
        u = ease_in_out(ramp(t, self.t_in, self.dur)); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        tip = max(1.0, self.len * u)
        seg = skia.Path(); self.pm.getSegment(0, tip, seg, True)
        c.drawPath(seg, paint(self.rgb, 0.22 * a, stroke=self.wd * 1.25 + 60, blur=self.wd * 0.35 + 30))      # glow
        bp = paint(kit.shade_of(self.rgb, 0.62), 0.95 * a, stroke=self.wd); bp.setStrokeCap(skia.Paint.kButt_Cap)
        c.drawPath(seg, bp)
        for wf, al in ((0.84, 0.55), (0.6, 0.75), (0.34, 0.6)):                                         # bright core
            cp = paint(self.rgb if wf > 0.4 else self.light, al * a, stroke=self.wd * wf, blur=self.wd * 0.06)
            cp.setStrokeCap(skia.Paint.kButt_Cap)
            c.drawPath(seg, cp)
        el = t - self.t_in
        for k, (wf, al, on, off, spd, ph0) in enumerate(((0.5, 0.22, 260.0, 520.0, 1.0, 0.0), (0.26, 0.34, 120.0, 380.0, 1.35, 170.0),
                                                         (0.1, 0.45, 60.0, 300.0, 1.7, 90.0))):
            sp = paint(self.light, al * a, stroke=self.wd * wf, blur=self.wd * wf * 0.18); sp.setStrokeCap(skia.Paint.kRound_Cap)
            sp.setPathEffect(skia.DashPathEffect.Make([on, off], (-el * self.speed * spd + ph0) % (on + off)))
            c.drawPath(seg, sp)
        if u < 0.999:                                                     # the pouring front
            (px, py) = self.at(u)
            c.drawCircle(px, py, self.wd * 0.55, paint(self.light, 0.5 * a, blur=self.wd * 0.3))


class Chip(Item):
    """An order chip that drops in: a gold rounded tile with a small label and a big value."""
    z = 24

    def __init__(self, x, y, w, h, t_in, label, value, rot=0.0, rgb=GOLD, ink=NAVY, drop=380, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.w, self.h, self.label, self.value, self.rot = x, y, w, h, label, value, rot
        self.rgb, self.ink, self.drop = rgb, ink, drop

    def bounds(self, res):
        r = max(self.w, self.h) + self.drop + 200
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def cues(self):
        return [("pop", self.t_in, 0.7, {})]

    def draw(self, c, res, t):
        a = ramp(t, self.t_in, 0.1) * self.fade(t)
        if a <= 0:
            return
        u = ease_out_back(ramp(t, self.t_in, 0.42), 1.5)
        W, H = self.w, self.h
        sw = (ramp(t, self.t_out, 0.6) ** 2) * 900 if self.t_out is not None else 0.0       # swept down the river
        c.save(); c.translate(self.x, self.y - (1 - u) * self.drop + sw); c.rotate(self.rot * u + 8 * (1 - u))
        rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), 40, 40)
        c.save(); c.translate(14, 30); c.drawRRect(rr, paint((0, 0, 0), 0.45 * a, blur=34)); c.restore()
        c.drawRRect(rr, paint(self.rgb, a))
        c.drawRRect(rr, paint(kit.shade_of(self.rgb, 0.7), 0.7 * a, stroke=12))
        ls = fit(res, self.label, W * 0.8, "cond", 0.08, cap=H * 0.31)
        draw_text(c, res, self.label, 0, -H / 2 + H * 0.38, ls, "cond", self.ink, 0.85 * a, 0.08, "center")
        vs = fit(res, self.value, W * 0.82, "cond", 0.03, cap=H * 0.52)
        draw_text(c, res, self.value, 0, H / 2 - H * 0.12, vs, "cond", self.ink, a, 0.03, "center")
        c.restore()


class DotGrid(Item):
    """A field of cols x rows dots (one per share of a whole). They appear in a quick wave at t_in; from t_fill the
    first n_hot dots (reading order) turn hot_rgb over fill_dur, each with a small pop."""
    z = 20

    def __init__(self, x, y_top, cols, rows, pitch, r, t_in, t_fill, fill_dur, n_hot, base_rgb, hot_rgb, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x0, self.y0 = x - cols * pitch / 2, y_top
        self.cols, self.rows, self.pitch, self.r = cols, rows, pitch, r
        self.t_fill, self.fill_dur, self.n_hot, self.base, self.hot = t_fill, fill_dur, n_hot, base_rgb, hot_rgb

    def bottom(self):
        return self.y0 + self.rows * self.pitch

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, self.y0 - 200, self.x0 + self.cols * self.pitch + 200, self.bottom() + 200)

    def cues(self):
        return [("shimmer", self.t_in, 0.4, {}), ("ticks", self.t_fill, 0.5, {})]

    def draw(self, c, res, t):
        fa = self.fade(t)
        if fa <= 0:
            return
        n = self.cols * self.rows
        span = self.cols + self.rows
        hot_p = paint(self.hot, fa)
        for i in range(n):
            row, col = divmod(i, self.cols)
            a = ramp(t, self.t_in + 0.45 * (col + row) / span, 0.18) * fa
            if a <= 0:
                continue
            cx, cy = self.x0 + (col + 0.5) * self.pitch, self.y0 + (row + 0.5) * self.pitch
            rr = self.r
            if i < self.n_hot:
                ti = self.t_fill + self.fill_dur * i / self.n_hot
                u = ramp(t, ti, 0.12)
                if u > 0:
                    rr = self.r * (1 + 0.35 * math.sin(math.pi * u))
                    c.drawCircle(cx, cy, rr, paint(_lerp(self.base, self.hot, u), a) if u < 1 else hot_p)
                    continue
            c.drawCircle(cx, cy, rr, paint(self.base, a))


class ChargeCard(Item):
    """A light card (paper texture) with a header, rows of 'label ..... value' that write on at their times, and a
    foot line. rows = [dict(label, value, t, rgb=None)]. row_xy(i, 'value'|'label') = world point of a row's text."""
    z = 16

    def __init__(self, x, y, w, h, t_in, title, sub, rows, foot, rot=-0.8, row_size=200, rows_h=None, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.w, self.h, self.title, self.sub, self.rows, self.foot, self.rot = x, y, w, h, title, sub, rows, foot, rot
        self.rs = row_size
        self.pad = w * 0.07
        self.top_rows = -h / 2 + self.rs * 3.6
        self.gap = (rows_h or (h - self.rs * 3.6 - self.rs * 1.6)) / max(1, len(rows))

    def row_local(self, i):
        return -self.h / 2 + self.rs * 3.6 + self.gap * (i + 0.62)

    def row_xy(self, i, which="value"):
        lx = self.w / 2 - self.pad if which == "value" else -self.w / 2 + self.pad
        return rot_point(self.x, self.y, lx, self.row_local(i) - self.rs * 0.34, self.rot)

    def bounds(self, res):
        r = max(self.w, self.h) * 0.75 + 300
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def cues(self):
        return [("pop", self.t_in, 0.7, {})] + [("tick", rw["t"], 0.5, {}) for rw in self.rows]

    def draw(self, c, res, t):
        u = ease_out_back(ramp(t, self.t_in, 0.45), 1.2)
        a = ramp(t, self.t_in, 0.15) * self.fade(t)
        if a <= 0:
            return
        W, H, P, rs = self.w, self.h, self.pad, self.rs
        c.save(); c.translate(self.x, self.y + (1 - u) * 160); c.rotate(self.rot)
        rect = skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H)
        c.save(); c.translate(18, 40); c.drawRect(rect, paint((0, 0, 0), 0.5 * a, blur=46)); c.restore()
        c.drawRect(rect, paint((242, 238, 228), a))
        paper_fill(c, res, rect, 0.55 * a, 1.0, skia.BlendMode.kMultiply)
        c.drawRect(skia.Rect.MakeXYWH(-W / 2, -H / 2, W, rs * 0.32), paint(GOLD, a))                    # gold top edge
        ts = fit(res, self.title, W - 2 * P, "cond", 0.05, cap=rs * 1.3)
        draw_text(c, res, self.title, -W / 2 + P, -H / 2 + rs * 1.75, ts, "cond", CARD_INK, a, 0.05, "left")
        ss = fit(res, self.sub, W - 2 * P, "cond", 0.07, cap=rs * 0.7)
        draw_text(c, res, self.sub, -W / 2 + P, -H / 2 + rs * 2.55, ss, "cond", CARD_MUTE, a, 0.07, "left")
        c.drawLine(-W / 2 + P, -H / 2 + rs * 2.95, W / 2 - P, -H / 2 + rs * 2.95, paint(CARD_INK, 0.6 * a, stroke=8))
        for i, rw in enumerate(self.rows):
            ra = ramp(t, rw["t"], 0.25) * a
            if ra <= 0:
                continue
            y = self.row_local(i) + (1 - ease_out_cubic(ramp(t, rw["t"], 0.3))) * rs * 0.3
            lw = text_width(res, rw["label"], rs, "cond", 0.04)
            vw = text_width(res, rw["value"], rs * 1.12, "cond", 0.03)
            draw_text(c, res, rw["label"], -W / 2 + P, y, rs, "cond", CARD_INK, ra, 0.04, "left")
            draw_text(c, res, rw["value"], W / 2 - P, y, rs * 1.12, "cond", rw.get("rgb") or CARD_INK, ra, 0.03, "right")
            x0, x1 = -W / 2 + P + lw + 40, W / 2 - P - vw - 40
            if x1 > x0:
                dp = paint(CARD_MUTE, 0.7 * ra, stroke=10); dp.setPathEffect(skia.DashPathEffect.Make([10.0, 26.0], 0))
                dp.setStrokeCap(skia.Paint.kRound_Cap)
                c.drawLine(x0, y - 8, x1, y - 8, dp)
            if i < len(self.rows) - 1:
                c.drawLine(-W / 2 + P, y + self.gap * 0.38, W / 2 - P, y + self.gap * 0.38, paint(CARD_MUTE, 0.25 * ra, stroke=4))
        fs = fit(res, self.foot, W - 2 * P, "cond", 0.07, cap=rs * 0.62)
        draw_text(c, res, self.foot, -W / 2 + P, H / 2 - rs * 0.62, fs, "cond", CARD_MUTE, a * ramp(t, self.t_in + 0.3, 0.3), 0.07, "left")
        c.restore()


def Land(x, y, size, value, t, **k):
    """A figure that lands at once on its word: no roll (start = value), so no frame ever shows a passing number."""
    return Num(x, y, size, value, t, dur=0.01, start=value, **k)


# ------------------------------------------------------------------ the film
def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    film = Film(dur, fps=30, look=LOOK)
    S = kit.use_look(LOOK)
    kit._cur.update(ink=INK, mute=MUTE, accent=GOLD, good=GREEN, bad=RED)
    film.look["vignette"] = 0.62
    film.fade_in, film.fade_out = 0.0, 0.25
    film.room_tone = [[0, dur]]
    add, cue = film.add, film.cue
    cam = Cam(film, "short")
    res = doc.res()
    add(CaptionBand(film))
    SAFE = kit.FORMATS["short"]

    def tw(s, size, track=0.04):
        return text_width(res, s, size, "cond", track)

    def blk(t, x0, y0, x1, y1, rot=0.0, strength=0.34, light=None, radius=None, zmax=1.3, margin=0.9, zoom=None):
        """Frame the world rectangle (x0, y0)-(x1, y1) in the safe box; the light on its centre (or on `light`)."""
        w, h = x1 - x0, y1 - y0
        z = zoom or min(zmax, cam.fit(w, h, margin))
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        cam(t, cx, cy, z, rot, radius=radius or max(w, h) * 0.62, strength=strength, light=light or (cx, cy),
            at=SAFE["safe_h"] / 2, ax=SAFE["safe_w"] / 2)
        return z

    # ============================================================ A  1-2  HOOK (frame 0)
    q = [("HOW DOES", INK), ("ZERODHA", GOLD), ("MAKE MONEY?", INK)]
    qs = min(fit(res, ln, CW, "cond", 0.04, cap=700) for ln, _ in q)
    y = A_TOP
    for i, (ln, rgb) in enumerate(q):
        y += qs * (0.80 if i == 0 else 0.97)
        add(Txt(ln, XL, y, qs, -2.0, rgb=rgb))
    add(PenMark("underline", XL, y + qs * 0.15, tw(q[2][0], qs) * 1.03, qs * 0.05, t_in=0.06, dur=0.5, width=max(22, qs * 0.04),
                seed=2, rgb=GOLD))
    q_bot = y
    PW = 2500
    ph = PW * doc.meta["P01"]["h"] / doc.meta["P01"]["w"]
    p_top = q_bot + qs * 0.32 + 80
    add(Print("P01", XL, p_top + ph / 2, PW, rot=-1.0, t_in=-1.0, pin=False, border=0.02, sfx=False))
    p_bot = p_top + ph + PW * 0.02 * 2
    add(Tag("BOMBAY STOCK EXCHANGE, MUMBAI", XL - PW / 2 + 110, p_bot - 300, 140, -1.0, rot=-1.0, rgb=(22, 28, 36), text_rgb=INK,
            align="left", sfx=False))
    NX = XL - 1620                                       # numbers' left edge
    NS = 880                                             # hero number size
    y1 = p_bot + 110 + NS * 0.74                         # baseline, row 1: ₹0 brokerage
    n0 = add(Land(NX, y1, NS, F.DELIVERY_FEE, -1.0, prefix="₹", rgb=GREEN, align="left", sfx=False))
    w0 = n0.width(res)
    lx1 = NX + w0 + 150
    add(Txt("BROKERAGE", lx1, y1 - NS * 0.38, 330, -1.0, align="left", max_w=XL + 1650 - lx1))
    add(Txt("TO BUY & HOLD SHARES", lx1, y1 - 10, 230, -1.0, rgb=MUTE, align="left", track=0.05, max_w=XL + 1650 - lx1))
    y2 = y1 + NS * 1.1                                   # baseline, row 2: ₹4,283 crore profit
    n2 = add(Land(NX, y2, NS, F.cr(F.PROFIT_FY26), -1.0, prefix="₹", rgb=GOLD, align="left", sfx=False))
    w2 = n2.width(res)
    lx2 = NX + w2 + 130
    add(Txt("CRORE", lx2, y2 - NS * 0.38, 330, -1.0, rgb=GOLD, align="left", max_w=XL + 1650 - lx2))
    add(Txt("PROFIT", lx2, y2 - 10, 330, -1.0, align="left", max_w=XL + 1650 - lx2))
    t_zero = W(1, "zero")
    add(PenMark("ellipse", NX + w0 / 2, y1 - NS * 0.36, w0 + 330, NS * 1.08, t_in=t_zero - 0.06, dur=0.42, width=28, seed=8, rot=-3,
                rgb=GREEN))
    t43 = W(2, "forty")
    tag_y = y2 + 140
    add(Tag("= ₹43 BILLION", NX, tag_y, 270, t43 - 0.04, rot=-1.0, rgb=GOLD, align="left"))
    assert f"= ₹{round(F.bn(F.PROFIT_FY26))} BILLION" == "= ₹43 BILLION"
    add(Txt("1 CRORE = 10 MILLION", XL + 1650, tag_y + 270, 175, t43 + 0.25, rgb=MUTE, align="right", track=0.06))
    add(PenMark("ellipse", NX + w2 / 2, y2 - NS * 0.36, w2 + 260, NS * 1.1, t_in=t43 + 0.05, dur=0.45, width=28, seed=5, rot=2,
                rgb=GOLD))
    y3 = tag_y + 340 + 280
    add(Txt(f"{F.FY_LABEL}  ·  {F.ZERODHA_SRC}", XL, y3, 170, -1.0, rgb=MUTE, track=0.06, max_w=CW))
    A_BOT = y3 + 70
    cue("impact", 0.04, 0.4)
    cue("boom", t43 + 0.02, 0.45)
    a_box = (XL - 1700, A_TOP - 80, XL + 1700, A_BOT + 60)
    z0 = blk(0.0, *a_box, rot=-0.4, strength=0.18, radius=5200, margin=0.96)
    blk(t_zero + 0.35, *a_box, rot=-0.2, strength=0.22, light=(XL, y1 - 300), radius=4200, zoom=z0 * 1.012)
    blk(E(1) - 0.05, *a_box, rot=0.0, strength=0.24, light=(XL, y2 - 400), radius=4000, zoom=z0 * 1.022)
    r_box = (XL - 1900, p_bot - 500, XL + 1750, A_BOT + 40)
    zr = blk(t43 + 0.35, *r_box, rot=0.2, strength=0.3, light=(XL, y2 - 300), radius=2800)
    blk(E(2) - 0.15, *r_box, rot=0.3, strength=0.3, light=(XL, y2 - 300), radius=2800, zoom=zr * 1.012)

    # ============================================================ B  3-8  WHERE THE MONEY COMES FROM
    BT = A_BOT + 1350
    ts_ = fit(res, "WHERE THE MONEY COMES FROM", CW, "cond", 0.05, cap=330)
    t_who = W(3, "who")
    add(Txt("WHERE THE MONEY COMES FROM", XL, BT + ts_ * 0.8, ts_, t_who - 0.12, rgb=INK, track=0.05))
    add(kit._Rule(XL - 1650, BT + ts_ * 0.8 + 90, XL + 1650, BT + ts_ * 0.8 + 90, t_who, GOLD, 12))
    # --- TRADERS (a dashed "?" box first: who pays?)
    TR_Y, TR_H = BT + 1050, 900
    t_tr = W(4, "Traders")
    add(Node(XL, TR_Y, CW, TR_H, t_who - 0.02, title="?", rgb=GOLD, kind="dashed", title_size=640, t_out=t_tr - 0.45))
    traders = add(Node(XL, TR_Y, CW, TR_H, t_tr - 0.05, title="TRADERS", sub="INTRADAY  ·  FUTURES  ·  OPTIONS", rgb=GOLD, kind="tint",
                       title_size=380, sub_size=200))
    TR_BOT = TR_Y + TR_H / 2
    GX, IX = XL - 1250, XL - 430                       # river centres (gold: brokerage, green: interest)
    TX0, TX1 = XL - 30, XL + 1600                      # the text column, right of the rivers
    TXC, TXW = (TX0 + TX1) / 2, TX1 - TX0
    # --- MAX ₹20 PER ORDER; three order chips drop into the gold lane (the river sweeps them down later)
    t20 = W(4, "twenty")
    m_y = TR_BOT + 860
    add(Txt(f"MAX ₹{F.MAX_ORDER_FEE}", TXC, m_y, 680, t20 - 0.04, rgb=GOLD, max_w=TXW))
    add(Txt("PER ORDER", TXC, m_y + 320, 260, t20 + 0.1, rgb=INK, track=0.08, max_w=TXW))
    add(Txt("ZERODHA CHARGES PAGE", TXC, m_y + 600, 160, t20 + 0.3, rgb=MUTE, track=0.06, max_w=TXW))
    add(Txt("CHECKED NOV 22, 2026", TXC, m_y + 800, 160, t20 + 0.3, rgb=MUTE, track=0.06, max_w=TXW))
    # --- the rivers pour into ZERODHA
    ZT = TR_BOT + 4900                                  # top of the ZERODHA box
    Z_H = 900
    BR_Y = TR_BOT + 2650                                # brokerage label block (baseline of its number)
    IN_Y = BR_Y + 1300                                  # interest label block
    t_riv = L(5) - 0.1
    gold = add(River(s_path(GX, TR_BOT - 10, ZT - 950, XL - 880, ZT + 10), W_BROK, t_riv, 1.5, GOLD, GOLD_LT))
    CH_W, CH_H = 1000, 520
    chip_y = [TR_BOT + 400, TR_BOT + 960, TR_BOT + 1520]
    chips = [("INTRADAY", "≤ ₹20", W(4, "intraday")), ("FUTURES", "≤ ₹20", W(4, "futures")), ("OPTIONS", "₹20 FLAT", W(4, "options"))]
    for (lab, val, tt), cy_, rr in zip(chips, chip_y, (-2.5, 1.8, -1.2)):
        add(Chip(GX + 30, cy_, CH_W, CH_H, tt - 0.06, lab, val, rot=rr, t_out=gold.reach(cy_ - CH_H / 2) - 0.05))
    t_int = W(6, "interest")
    I_TOP = IN_Y - 1050
    add(River(s_path(IX, I_TOP, ZT - 950, XL - 120, ZT + 10), W_INT, t_int - 0.15, 1.1, GREEN, GREEN_LT))
    add(Coins(IX, I_TOP - 20, 1, t_int - 0.25, r=230, symbol="₹", rgb=GREEN))
    t27 = W(5, "twenty")
    add(Txt("BROKERAGE INCOME", TXC, BR_Y - 560, 250, L(5) + 0.05, rgb=GOLD, track=0.06, max_w=TXW))
    add(Land(TXC, BR_Y, 560, F.cr(F.BROKERAGE_FY26), t27 - 0.04, prefix="₹", suffix=" CR", rgb=INK, max_w=TXW, hit=0.4,
             spin_from=L(5) + 0.1))
    add(Txt(f"≈ ₹{round(F.bn(F.BROKERAGE_FY26))} BILLION", TXC, BR_Y + 260, 220, t27 + 0.15, rgb=MUTE, track=0.06, max_w=TXW))
    t23 = W(6, "twenty")
    add(Txt("INTEREST INCOME", TXC, IN_Y - 560, 250, t_int - 0.05, rgb=GREEN, track=0.06, max_w=TXW))
    add(Land(TXC, IN_Y, 560, F.cr(F.INTEREST_FY26), t23 - 0.04, prefix="₹", suffix=" CR", rgb=INK, max_w=TXW, hit=0.4,
             spin_from=t_int + 0.05))
    add(Txt(f"≈ ₹{round(F.bn(F.INTEREST_FY26))} BILLION", TXC, IN_Y + 260, 220, t23 + 0.15, rgb=MUTE, track=0.06, max_w=TXW))
    add(Txt("RIVER WIDTHS TO SCALE", TXC, IN_Y + 560, 160, t23 + 0.4, rgb=MUTE, track=0.06, max_w=TXW))
    zer = add(Node(XL, ZT + Z_H / 2, CW, Z_H, gold.reach(ZT - 200), title="ZERODHA", sub=F.FY_LABEL, rgb=GOLD, kind="solid",
                   title_size=400, sub_size=190))
    ZB = ZT + Z_H
    # --- margin loans
    LN_X, LN_W, LN_H = XL - 860, 1560, 820
    LN_Y = ZB + 720 + LN_H / 2
    t_lend = W(7, "lends")
    loans = add(Node(LN_X, LN_Y, LN_W, LN_H, t_lend - 0.2, title="MARGIN LOANS", sub="LENT TO TRADERS TO BUY SHARES", rgb=INK,
                     kind="solid", title_size=230, sub_size=120))
    fa_dn = (XL - 1250 - (XL - CW / 2)) / CW
    fb_dn = (XL - 1250 - (LN_X - LN_W / 2)) / LN_W
    add(Flow.link(zer, loans, t_lend - 0.1, fa=fa_dn, fb=fb_dn, width=70, rgb=INK, coin_rgb=GOLD, label="LENDS", label_size=200, dur=0.5))
    t_tenth = W(8, "tenth")
    fa_up = (XL - 470 - (LN_X - LN_W / 2)) / LN_W
    fb_up = (XL - 470 - (XL - CW / 2)) / CW
    add(Flow.link(loans, zer, W(8, "bring") - 0.1, fa=fa_up, fb=fb_up, width=70, rgb=GOLD, dur=0.5))
    RX0, RX1 = XL + 80, XL + 1600
    RXC, RXW = (RX0 + RX1) / 2, RX1 - RX0
    r10_y = ZB + 1000
    add(Land(RXC, r10_y, 620, F.MTF_SHARE * 100, t_tenth - 0.04, prefix="≈", suffix="%", rgb=GOLD, max_w=RXW, hit=0.4,
             spin_from=W(8, "bring")))
    add(Txt("OF REVENUE", RXC, r10_y + 290, 260, t_tenth + 0.1, rgb=INK, track=0.08, max_w=RXW))
    sb_y = r10_y + 700
    add(Txt("ALL REVENUE", RX1, sb_y - 170, 170, W(8, "margin"), rgb=MUTE, align="right", track=0.08))
    add(SplitBar(RXC, sb_y, RXW, 200, F.MTF_SHARE, W(8, "margin") - 0.1, t_tenth - 0.02, None, part_rgb=GOLD, lift=100))
    add(Txt("ZERODHA, AUG 26, 2026", RXC, sb_y + 360, 160, t_tenth + 0.3, rgb=MUTE, track=0.06))
    B_BOT = max(LN_Y + LN_H / 2, sb_y + 360) + 80
    cue("riser", L(9) - 0.9, 0.28, dur=0.85)

    # --- camera on B
    top_box = (XL - 1700, BT - 80, XL + 1700, chip_y[-1] + CH_H / 2 + 80)
    zt = blk(L(3) + 0.5, *top_box, rot=0.4, strength=0.3)
    blk(t_tr + 0.3, *top_box, rot=0.2, strength=0.32, light=(XL, TR_Y), zoom=zt * 1.01)
    blk(t20 + 0.3, *top_box, rot=0.0, strength=0.34, light=(TXC - 300, m_y), zoom=zt * 1.02)
    blk(W(4, "intraday") + 0.3, *top_box, rot=-0.1, strength=0.34, light=(GX + 300, chip_y[0] + 200), zoom=zt * 1.03)
    blk(W(4, "options") + 0.25, *top_box, rot=-0.2, strength=0.34, light=(GX + 300, chip_y[1]), zoom=zt * 1.04)
    br_box = (XL - 1700, TR_BOT + 300, XL + 1700, BR_Y + 400)
    zb = blk(L(5) + 0.45, *br_box, rot=-0.3, strength=0.34, light=(XL - 300, BR_Y - 600))
    blk(t27 + 0.3, *br_box, rot=-0.2, strength=0.36, light=(TXC - 200, BR_Y - 300), zoom=zb * 1.03)
    both = (XL - 1700, TR_BOT + 200, XL + 1700, ZB + 100)
    zbo = blk(L(6) + 0.3, *both, rot=0.2, strength=0.24, light=(XL - 300, IN_Y - 600), radius=4200, margin=0.92)
    blk(t23 + 0.3, *both, rot=0.1, strength=0.26, light=(TXC - 300, IN_Y - 300), radius=3800, zoom=zbo * 1.025)
    blk(E(6) - 0.1, *both, rot=0.0, strength=0.26, light=(XL - 500, IN_Y), radius=4000, zoom=zbo * 1.035)
    ln_box = (XL - 1700, ZT - 250, XL + 1700, B_BOT + 60)
    zl = blk(L(7) + 0.5, *ln_box, rot=-0.3, strength=0.32, light=(XL - 700, LN_Y - 600))
    blk(t_lend + 0.6, *ln_box, rot=-0.2, strength=0.34, light=(LN_X, LN_Y - 300), zoom=zl * 1.012)
    blk(W(8, "margin") + 0.1, *ln_box, rot=-0.1, strength=0.34, light=(XL, LN_Y - 400), zoom=zl * 1.022)
    blk(t_tenth + 0.3, *ln_box, rot=0.0, strength=0.36, light=(RXC, r10_y), zoom=zl * 1.035)
    blk(E(8) - 0.1, *ln_box, rot=0.1, strength=0.36, light=(RXC, r10_y + 200), zoom=zl * 1.045)

    # ============================================================ right column: E (top), D (middle), C (bottom)
    # --- E  the lesson
    ET = A_TOP
    PW2 = 3100
    ph2 = PW2 * doc.meta["P02"]["h"] / doc.meta["P02"]["w"]
    add(Print("P02", XR, ET + 60 + ph2 / 2, PW2, rot=1.0, t_in=L(12) - 0.45, pin=False, border=0.02))
    e_pb = ET + 60 + ph2 + PW2 * 0.04
    add(Tag("DALAL STREET, MUMBAI", XR + PW2 / 2 - 120, e_pb - 330, 150, L(12) - 0.1, rot=1.0, rgb=(22, 28, 36), text_rgb=INK,
            align="right"))
    t_cheap = W(12, "little")
    t_bill = W(13, "bill")
    LX = XR - 1640
    r1 = e_pb + 380
    TGS = 400
    tg1 = add(Tag("INVESTING", LX, r1, TGS, W(12, "investing") - 0.05, rot=-1.0, rgb=GREEN, text_rgb=NAVY, align="left"))
    c1x = LX + tg1.width(res) + 150
    add(Txt("CHEAP", c1x, r1 + TGS * 1.04, 600, t_cheap - 0.04, rgb=INK, align="left", max_w=XR + 1650 - c1x))
    r2 = r1 + 900
    tg2 = add(Tag("TRADING", LX, r2, TGS, L(13) - 0.05, rot=1.0, rgb=GOLD, text_rgb=NAVY, align="left"))
    c2x = LX + tg2.width(res) + 150
    add(Txt("PAYS MOST", c2x, r2 + TGS * 1.04, 600, t_bill - 0.04, rgb=GOLD, align="left", max_w=XR + 1650 - c2x))
    add(PenMark("underline", LX + tg2.width(res) / 2, r2 + TGS * 1.25 + 70, tg2.width(res) * 1.02, 40, t_in=W(13, "trade") - 0.08,
                dur=0.35, width=26, seed=6, rgb=GOLD))
    E_BOT = r2 + TGS * 1.25 + 220
    # --- C  the catch (bottom of the right column, beside ZERODHA and the loans)
    C_H = 5150
    CT = B_BOT - C_H
    t_catch = W(9, "catch")
    add(Tag("THE CATCH", XR - 1650, CT, 340, t_catch - 0.05, rot=-1.5, rgb=(200, 40, 34), text_rgb=INK, align="left"))
    t_sebi = W(9, "Sebi")
    add(Txt("SEBI STUDY", XR - 1650, CT + 1030, 560, t_sebi - 0.05, rgb=INK, align="left"))
    add(Txt("INDIVIDUAL F&O TRADERS  ·  FY2025-26", XR - 1650, CT + 1330, 220, W(9, "year") - 0.15, rgb=MUTE, align="left", track=0.05,
            max_w=CW))
    COLS, ROWS, PITCH = 40, 25, 82.5
    t_fill = W(10, "nine") - 0.1
    dots = add(DotGrid(XR, CT + 1550, COLS, ROWS, PITCH, 29, t_catch + 0.2, t_fill, max(0.6, W(10, "lost") - t_fill - 0.15),
                       F.LOSER_DOTS, GREY_DOT, RED))
    assert COLS * ROWS == 1000
    add(Txt("EACH DOT = 0.1% OF TRADERS", XR + 1650, dots.bottom() + 230, 160, t_catch + 0.7, rgb=MUTE, align="right", track=0.06))
    n_y = dots.bottom() + 230 + 950
    n87 = add(Land(XR - 1650, n_y, 900, F.FO_LOSERS_FY26 * 100, t_fill + 0.02, decimals=1, suffix="%", rgb=RED, align="left",
                   spin_from=W(10, "Nearly") - 0.1, hit=0.5))
    l87 = XR - 1650 + n87.width(res) + 140
    add(Txt("LOST", l87, n_y - 900 * 0.38, 380, W(10, "lost") - 0.04, rgb=RED, align="left", max_w=XR + 1650 - l87))
    add(Txt("MONEY", l87, n_y - 10, 380, W(10, "money") - 0.06, rgb=RED, align="left", max_w=XR + 1650 - l87))
    add(Txt(F.SEBI_SRC, XR, n_y + 300, 170, t_fill + 0.4, rgb=MUTE, track=0.06, max_w=CW))
    C_BOT = n_y + 380
    add(StringLine((XL + 1650, TR_Y), (XR - 1700, CT + 200), L(9) - 0.25, dur=0.9, sag=0.08, hold=3.0))
    cue("impact", t_fill + 0.02, 0.5)
    # --- D  not free: what an investor still pays (between E and C)
    CARD_W, CARD_H, RS = 3250, 3300, 225
    D_H = 520 + CARD_H + 140
    DT = (E_BOT + CT) / 2 - D_H / 2
    t_d0 = W(11, "zero")
    add(Txt("WHAT AN INVESTOR STILL PAYS", XR, DT + 280, 310, L(11) - 0.15, rgb=INK, track=0.05, max_w=CW))
    rows = [dict(label="BROKERAGE", value=f"₹{F.DELIVERY_FEE}", t=t_d0 - 0.05, rgb=(20, 132, 70)),
            dict(label="DP CHARGE, PER STOCK SOLD", value=f"₹{F.DP_CHARGE_PER_SELL:.2f}", t=W(11, "charges") - 0.1),
            dict(label="ACCOUNT FEE, A YEAR*", value=f"₹{F.AMC_PER_YEAR} + GST", t=W(11, "charges") + 0.15),
            dict(label="TAXES: STT, STAMP DUTY", value="APPLY", t=W(11, "taxes") - 0.05)]
    card_cy = DT + 520 + CARD_H / 2
    card = add(ChargeCard(XR, card_cy, CARD_W, CARD_H, L(11) - 0.1, "ZERODHA CHARGES  ·  BUY & HOLD", "SUMMARY TYPESET FOR THIS FILM",
                          rows, "*MOST DEMAT ACCOUNTS  ·  " + F.CHARGES_SRC, rot=-0.8, row_size=RS, rows_h=RS * 7.2))
    t_not = W(11, "not")
    add(Stamp("NOT FREE", XR + 640, card_cy + CARD_H / 2 - 660, size=380, rot=-7, t_in=t_not - 0.03, rgb=(206, 40, 34)))
    D_BOT = DT + D_H

    # --- camera on C, D, E
    c_top = (XR - 1700, CT - 120, XR + 1700, dots.bottom() + 320)
    zc = blk(L(9) + 0.55, *c_top, rot=0.4, strength=0.32, light=(XR, CT + 1500))
    blk(t_sebi + 0.3, *c_top, rot=0.2, strength=0.32, light=(XR - 300, CT + 1200), zoom=zc * 1.012)
    c_all = (XR - 1700, CT - 120, XR + 1700, C_BOT + 60)
    zc2 = blk(L(10) + 0.3, *c_all, rot=0.0, strength=0.3, light=(XR, dots.bottom() - 200), radius=3400)
    blk(t_fill + 0.9, *c_all, rot=-0.1, strength=0.3, light=(XR, dots.bottom() - 400), radius=3400, zoom=zc2 * 1.008)
    blk(W(10, "lost") + 0.25, *c_all, rot=-0.2, strength=0.32, light=(XR - 400, n_y - 600), radius=3200, zoom=zc2 * 1.015)
    blk(E(10) - 0.05, *c_all, rot=-0.3, strength=0.32, light=(XR - 400, n_y - 600), radius=3200, zoom=zc2 * 1.025)
    d_box = (XR - 1700, DT - 60, XR + 1700, D_BOT)
    zd = blk(L(11) + 0.5, *d_box, rot=0.3, strength=0.3, light=(XR, DT + 1500))
    blk(t_not + 0.3, *d_box, rot=0.1, strength=0.32, light=(XR + 300, DT + 2300), zoom=zd * 1.015)
    blk(W(11, "charges") + 0.3, *d_box, rot=0.05, strength=0.32, light=(XR, DT + 2400), zoom=zd * 1.022)
    blk(E(11) - 0.15, *d_box, rot=0.0, strength=0.32, light=(XR, DT + 2500), zoom=zd * 1.03)
    e_box = (XR - 1700, ET - 60, XR + 1700, E_BOT + 40)
    ze = blk(L(12) + 0.5, *e_box, rot=-0.3, strength=0.3, light=(XR, r1))
    blk(t_cheap + 0.3, *e_box, rot=-0.1, strength=0.32, light=(XR, r1 + 300), zoom=ze * 1.012)
    blk(t_bill + 0.3, *e_box, rot=0.1, strength=0.32, light=(XR, r2 + 300), zoom=ze * 1.025)
    blk(W(13, "trade") + 0.05, *e_box, rot=0.15, strength=0.32, light=(XR, r2 + 300), zoom=ze * 1.03)

    # ============================================================ veils, then the pull-back (loops into line 1)
    t_fin = W(13, "lot")
    t_back = t_fin - 0.1
    add(Veil(film, XL - 1800, A_TOP - 200, XL + 1800, A_BOT + 200, L(3) + 0.3, t_back, strength=0.92))
    add(Veil(film, XL - 1800, BT - 200, XL + 1800, TR_BOT + 120, L(7) + 0.1, t_back, strength=0.9))
    add(Veil(film, XL - 200, TR_BOT + 120, XL + 1800, ZT - 60, L(7) + 0.1, t_back, strength=0.9))
    board = (XL - 1700, A_TOP - 60, XR + 1700, max(B_BOT, C_BOT) + 40)
    end_card(film, doc, "HOW DOES ZERODHA MAKE MONEY?", board, t_move=t_fin + 0.5, t_in=t_fin + 0.1,
             sub="TRADERS' ORDERS  ·  INTEREST  ·  MARGIN LOANS", rgb=GOLD, text_rgb=NAVY, frac=0.042,
             light=(0, (A_TOP + B_BOT) / 2))
    if "--report" in sys.argv:
        print(T.report(), file=sys.stderr)
    print(f"A {A_TOP:.0f}..{A_BOT:.0f}  B {BT:.0f}..{B_BOT:.0f}  E ..{E_BOT:.0f}  D {DT:.0f}..{D_BOT:.0f}  C {CT:.0f}..{C_BOT:.0f}  "
          f"z0 {z0:.3f} qs {qs:.0f}", file=sys.stderr)
    return film
