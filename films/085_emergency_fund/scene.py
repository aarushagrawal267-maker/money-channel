"""085 EMERGENCY FUND: HOW MUCH YOU NEED AND WHERE TO KEEP IT.  Vertical Short (1080x1920), night look, green accent.
Remake of 025_emergency_fund: every number comes from pipeline/specs/025_emergency_fund.py (see script.json fact_notes).

One board, one camera. The centrepiece is the FUND STACK (bottom right): six blocks, one per month of
essentials, that land one by one on the spoken amounts. Its twin, "the same $18,000 in stocks", slides out
beside it and loses its top third (the S&P 500, Feb 19 to Mar 23, 2020). The safe home for the fund (an
insured savings account) is the bottom-left cluster; the film ends back at the base of the stack, emptied
to one gold block (the first goal), which then rebuilds as the camera pulls back.

      HOOK  question, six month cells,        ESSENTIALS  aisle photo, five tags
            3-6 MONTHS
                                              $18,000 / 6 MONTHS      NYSE photo, IN STOCKS?
      SAFE  piggy bank, shield, FDIC          |6|                     |  | -34%
            $250,000                          |5|   the fund          |  | about $12,000
            savings -> checking, 1-2 days     |4|   stack             |4|  the same
                                              |3|                     |3|  $18,000
                                              |2|                     |2|  in stocks
                                              |1|                     |1|

World units are 4K px at zoom 1; a vertical frame at zoom z shows 3840/z x 6827/z. kit.Cam keeps every
hero in the top 70 % / left 88 % of the frame; kit.CaptionBand keeps the caption band clean.
"""
import math
import pathlib
import sys

import skia

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "_kit"))    # films/_kit
import kit                                                                       # noqa: E402
from kit import GOLD, GREEN, NAVY, RED, Cam, CaptionBand, Coins, Flow, Node, Num, Shade, Tag, Timing, Txt, end_card, fit  # noqa: E402
from engine import (Film, Item, PenMark, Print, clamp, draw_text, ease_in_out, ease_out_back, ease_out_cubic,  # noqa: E402
                    paint, partial_path, ramp, text_width)

# ------------------------------------------------------------------ facts: copied from pipeline/specs/025_emergency_fund.py
ESSENTIALS = 3_000                      # example: essential spending per month
LOW, HIGH = 3 * ESSENTIALS, 6 * ESSENTIALS
FDIC = 250_000                          # FDIC standard insurance amount (fdic.gov)
SP_HI, SP_LO = 3386.15, 2237.40         # S&P 500 closing high 19 Feb 2020 -> close 23 Mar 2020 (S&P Dow Jones Indices)
DROP = 1 - SP_LO / SP_HI
AFTER = HIGH * (1 - DROP)
assert LOW == 9_000 and HIGH == 18_000              # "nine thousand", "eighteen thousand"
assert 0.33 < DROP < 0.35 and round(DROP * 100) == 34   # "about a third"; on screen -34%
assert 11_800 < AFTER < 12_000                      # on screen "ABOUT $12,000"
assert FDIC == 250_000                              # "two hundred fifty thousand dollars"
MONTHS = HIGH // ESSENTIALS                         # six blocks, one month each
assert MONTHS == 6 and LOW // ESSENTIALS == 3

# ------------------------------------------------------------------ the board
LOOK = "night"
XL, XR = -2350, 2350                              # column centres
COLW = 3400
TOP = -6000
BW, BH, GAP = 1600, 880, 70                       # one month block
PITCH = BH + GAP
BASE = 5900                                       # the ground the stacks stand on
SX, TX = XR - 900, XR + 900                       # the fund stack and its twin in stocks
STACK_TOP = BASE - MONTHS * PITCH + GAP
SKY = (126, 174, 238)                             # the twin's colour (not the accent: it is not the safe choice)


def lerp(a, b, u):
    return tuple(int(x + (y - x) * u) for x, y in zip(a, b))


# ------------------------------------------------------------------ custom items (reusable: see the report)
class MonthStack(Item):
    """A stack of equal blocks standing on one base line (block 0 at the bottom), each showing its number
    and an amount. Every block has its own list of events [(t, rgb)]: a colour = the block drops in and
    lands in that colour; None = it empties back to a dashed outline. So one stack can be built on the
    spoken amounts, emptied, and rebuilt.

    slide = (x_from, t0, dur): the whole stack glides in from another x (a twin leaving its original).
    loss  = dict(frac, t_red, t_fall, rgb): the top `frac` of the stack's height turns to `rgb`, trembles,
            breaks off and falls away to the right; a dashed ghost of it stays behind.
    rect(i) -> (x0, y0, x1, y1) of block i; cy(i); top; cut (the y of the break)."""
    z = 20

    def __init__(self, x, base, events, t_in=0.0, bw=1600, bh=880, gap=70, amount="", unit="MONTH", st=None, slide=None,
                 loss=None, drop=True, stagger=0.05, ink=NAVY, sound="drop", z=None, t_out=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.base, self.ev, self.bw, self.bh, self.gap = x, base, [sorted(e, key=lambda v: v[0]) for e in events], bw, bh, gap
        self.n, self.amount, self.unit, self.st, self.slide, self.loss = len(events), amount, unit, st, slide, loss
        self.drop, self.stagger, self.ink, self.sound = drop, stagger, ink, sound
        self.pitch = bh + gap
        self.top = base - self.n * self.pitch + gap
        self.cut = self.top + (base - self.top) * loss["frac"] if loss else None

    def rect(self, i):
        y1 = self.base - i * self.pitch
        return self.x - self.bw / 2, y1 - self.bh, self.x + self.bw / 2, y1

    def cy(self, i):
        return self.base - i * self.pitch - self.bh / 2

    def bounds(self, res):
        x0 = min(self.x, self.slide[0] if self.slide else self.x) - self.bw / 2 - 300
        extra = (2400, 3400) if self.loss else (300, 300)
        return skia.Rect.MakeLTRB(x0, self.top - 500, self.x + self.bw / 2 + extra[0], self.base + extra[1])

    def cues(self):
        out = []
        for evs in self.ev:
            for k, (te, rgb) in enumerate(evs):
                if rgb is not None and te > self.t_in + 0.05:
                    out.append((self.sound, te + 0.12, 0.5, {}))
        clears = sorted(te for evs in self.ev for te, rgb in evs if rgb is None)
        if clears:
            out.append(("slide", clears[0], 0.5, {}))
        if self.slide:
            out.append(("slide", self.slide[1], 0.55, {}))
        if self.loss:
            out.append(("impact", self.loss["t_fall"], 0.75, {}))
            out.append(("whoosh", self.loss["t_fall"] + 0.1, 0.45, {}))
        return out

    def shakes(self):
        return [(self.loss["t_fall"], 16, 0.4)] if self.loss else []

    def _face(self, c, res, i, x0, y0, rgb, a, glow=True):
        if a <= 0:
            return
        bw, bh = self.bw, self.bh
        rect = skia.Rect.MakeXYWH(x0, y0, bw, bh)
        if glow:
            c.drawRect(rect.makeOutset(40, 40), paint(rgb, 0.16 * a, blur=70))
        g = skia.GradientShader.MakeLinear([skia.Point(x0, y0), skia.Point(x0 + bw, y0 + bh)],
                                           [skia.Color(*rgb, int(255 * clamp(a))), skia.Color(*lerp(rgb, (0, 0, 0), 0.3), int(255 * clamp(a)))])
        bp = skia.Paint(AntiAlias=True); bp.setShader(g)
        c.drawRRect(skia.RRect.MakeRectXY(rect, 64, 64), bp)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x0 + 26, y0 + 22, bw - 52, 30), 15, 15), paint((255, 255, 255), 0.32 * a))
        draw_text(c, res, str(i + 1), x0 + 130, y0 + bh * 0.80, bh * 0.76, "cond", self.ink, a, 0.0, "left")
        draw_text(c, res, self.unit, x0 + bw - 120, y0 + bh * 0.40, bh * 0.235, "cond", self.ink, 0.72 * a, 0.08, "right")
        if self.amount:
            draw_text(c, res, self.amount, x0 + bw - 120, y0 + bh * 0.82, bh * 0.40, "cond", self.ink, a, 0.03, "right")

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        st = self.st
        xo = 0.0
        if self.slide:
            xo = (self.slide[0] - self.x) * (1 - ease_out_cubic(ramp(t, self.slide[1], self.slide[2])))
            a *= ramp(t, self.slide[1], 0.18)
        L = self.loss
        for i in range(self.n):
            x0, y0, x1, y1 = self.rect(i)
            x0 += xo; x1 += xo
            past = [e for e in self.ev[i] if e[0] <= t]
            cur = past[-1] if past else None
            prev = past[-2] if len(past) > 1 else None
            show = ramp(t, self.t_in + self.stagger * i, 0.22) * a
            if show <= 0:
                continue
            landed = 1.0
            if cur and cur[1] is not None and self.drop and cur[0] > self.t_in + 0.05:
                landed = ramp(t, cur[0], 0.3)
            lost_h = clamp(self.cut - y0, 0, self.bh) if L else 0.0
            gone = bool(L) and t >= L["t_fall"] and lost_h >= self.bh - 1
            if (cur is None or cur[1] is None or landed < 1) and not gone:           # the empty slot: a dashed outline
                pop = ease_out_back(ramp(t, self.t_in + self.stagger * i, 0.34), 1.4)
                cyy = (y0 + y1) / 2
                c.save(); c.translate(self.x + xo, cyy); c.scale(0.9 + 0.1 * pop, 0.9 + 0.1 * pop); c.translate(-self.x - xo, -cyy)
                rr = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y1), 64, 64)
                c.drawRRect(rr, paint(st.panel, 0.55 * show))
                op = paint(st.mute, 0.8 * show, stroke=20)
                op.setPathEffect(skia.DashPathEffect.Make([96, 64], 0))
                c.drawRRect(rr, op)
                draw_text(c, res, str(i + 1), x0 + 130, y0 + self.bh * 0.80, self.bh * 0.76, "cond", st.mute, 0.5 * show, 0.0, "left")
                c.restore()
            if cur is not None and cur[1] is None and prev is not None and prev[1] is not None:   # emptying: the old colour fades
                self._face(c, res, i, x0, y0, prev[1], (1 - ramp(t, cur[0], 0.28)) * a, glow=False)
            if cur is None or cur[1] is None:
                continue
            rgb = cur[1]
            if landed < 1:                                                           # dropping in from above
                u = ease_out_back(ramp(t, cur[0], 0.36), 1.5)
                self._face(c, res, i, x0, y0 - (1 - u) * 340, rgb, ramp(t, cur[0], 0.1) * a)
                continue
            if not L or t < L["t_red"] or lost_h <= 0:
                self._face(c, res, i, x0, y0, rgb, a)
                continue
            if lost_h < self.bh - 1:                                                 # the part of this block below the break stays
                c.save(); c.clipRect(skia.Rect.MakeLTRB(x0 - 80, y0 + lost_h, x1 + 80, y1 + 80))
                self._face(c, res, i, x0, y0, rgb, a)
                c.restore()
            if lost_h < 40:
                continue
            k = self.n - 1 - i                                                       # 0 = the top block, which goes first
            tf = L["t_fall"] + 0.09 * k
            ur = ramp(t, L["t_red"], 0.28)
            uf = ramp(t, tf, 0.8)
            ga = ramp(t, tf, 0.4) * a                                                # the ghost it leaves behind
            if ga > 0:
                gp = paint(L["rgb"], 0.42 * ga, stroke=18)
                gp.setPathEffect(skia.DashPathEffect.Make([70, 70], 0))
                c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y0 + lost_h - 6), 64, 64), gp)
            if uf < 1:
                e = uf * uf
                shake = math.sin(t * 70 + i * 2.1) * 16 * ur * (1 - clamp(uf * 6))
                pcx, pcy = (x0 + x1) / 2, y0 + lost_h / 2
                c.save()
                c.translate(e * 1700 + shake, e * 2500)
                c.translate(pcx, pcy); c.rotate(e * (20 + 9 * k)); c.translate(-pcx, -pcy)
                c.clipRect(skia.Rect.MakeLTRB(x0 - 80, y0 - 80, x1 + 80, y0 + lost_h))
                self._face(c, res, i, x0, y0, lerp(rgb, L["rgb"], ur), a * (1 - ramp(uf, 0.5, 0.5)), glow=False)
                c.restore()


class MonthCells(Item):
    """A row of numbered cells (a gauge of months). Each cell starts lit, empties to an outline at
    drain[i] and fills with the accent at fill[i]. (x, y) = centre and TOP of the row."""
    z = 22

    def __init__(self, x, y, w, h, drain, fill, t_in=-1.0, gap=86, rgb=GREEN, lit=(244, 246, 250), ink=NAVY, st=None, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.w, self.h, self.drain, self.fill_t, self.gap = x, y, w, h, list(drain), list(fill), gap
        self.rgb, self.lit, self.ink, self.st = rgb, lit, ink, st
        self.n = len(self.drain)
        self.cw = (w - gap * (self.n - 1)) / self.n

    def cell_x(self, i):
        return self.x - self.w / 2 + self.cw / 2 + i * (self.cw + self.gap)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w / 2 - 200, self.y - 200, self.x + self.w / 2 + 200, self.y + self.h + 200)

    def cues(self):
        return [("tick", td, 0.6, {}) for td in self.drain] + [("pop", tf, 0.5, {}) for tf in self.fill_t]

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        st = self.st
        for i in range(self.n):
            cx = self.cell_x(i); cyy = self.y + self.h / 2
            td, tf = self.drain[i], self.fill_t[i]
            rect = skia.Rect.MakeXYWH(cx - self.cw / 2, self.y, self.cw, self.h)
            rr = skia.RRect.MakeRectXY(rect, 54, 54)
            ns = self.h * 0.78
            ny = self.y + self.h * 0.5 + ns * 0.36
            if t >= tf:                                                    # filled with the accent
                u = ease_out_back(ramp(t, tf, 0.32), 1.8)
                c.save(); c.translate(cx, cyy); c.scale(0.8 + 0.2 * u, 0.8 + 0.2 * u); c.translate(-cx, -cyy)
                c.drawRect(rect.makeOutset(36, 36), paint(self.rgb, 0.2 * a, blur=60))
                c.drawRRect(rr, paint(self.rgb, a))
                draw_text(c, res, str(i + 1), cx, ny, ns, "cond", self.ink, a, 0.0, "center")
                c.restore()
                continue
            uo = ramp(t, td, 0.22)                                         # 0 = still lit, 1 = empty
            if uo > 0:
                c.drawRRect(rr, paint(st.panel, 0.6 * a * uo))
                op = paint(st.mute, 0.85 * a * uo, stroke=18)
                op.setPathEffect(skia.DashPathEffect.Make([70, 50], 0))
                c.drawRRect(rr, op)
                draw_text(c, res, str(i + 1), cx, ny, ns, "cond", st.mute, 0.55 * a * uo, 0.0, "center")
            if uo < 1:
                c.drawRRect(rr, paint(self.lit, a * (1 - uo)))
                draw_text(c, res, str(i + 1), cx, ny, ns, "cond", self.ink, a * (1 - uo), 0.0, "center")


class Shield(Item):
    """A shield that draws on as one pen line, takes a soft wash of its colour, then gets its tick at
    t_check (protection, insurance, a guarantee). (x, y) = centre, h = height."""
    z = 24

    def __init__(self, x, y, h, t_in, t_check=None, rgb=GREEN, dur=0.6, width=40, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.h, self.w, self.t_check, self.rgb, self.dur, self.wd = x, y, h, h * 0.84, t_check, rgb, dur, width
        w = self.w
        p = skia.Path()
        p.moveTo(0, -h / 2)
        p.cubicTo(w * 0.2, -h * 0.42, w * 0.38, -h * 0.37, w / 2, -h * 0.36)
        p.lineTo(w / 2, h * 0.02)
        p.cubicTo(w / 2, h * 0.26, w * 0.22, h * 0.42, 0, h / 2)
        p.cubicTo(-w * 0.22, h * 0.42, -w / 2, h * 0.26, -w / 2, h * 0.02)
        p.lineTo(-w / 2, -h * 0.36)
        p.cubicTo(-w * 0.38, -h * 0.37, -w * 0.2, -h * 0.42, 0, -h / 2)
        p.close()
        self.p = p
        k = skia.Path()
        k.moveTo(-w * 0.22, h * 0.0); k.lineTo(-w * 0.05, h * 0.15); k.lineTo(w * 0.25, -h * 0.17)
        self.k = k

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w / 2 - 250, self.y - self.h / 2 - 250, self.x + self.w / 2 + 250, self.y + self.h / 2 + 250)

    def cues(self):
        out = [("pencil", self.t_in, 0.5, {"dur": round(self.dur, 2)})]
        if self.t_check is not None:
            out.append(("shimmer", self.t_check, 0.5, {}))
        return out

    def draw(self, c, res, t):
        a = self.fade(t)
        u = ease_in_out(ramp(t, self.t_in, self.dur))
        if a <= 0 or u <= 0:
            return
        c.save(); c.translate(self.x, self.y)
        wash = ramp(t, self.t_in + self.dur * 0.7, 0.4)
        if wash > 0:
            c.drawPath(self.p, paint(self.rgb, 0.12 * a * wash, blur=90))
            c.drawPath(self.p, paint(self.rgb, 0.16 * a * wash))
        sp = paint(self.rgb, a, stroke=self.wd); sp.setStrokeJoin(skia.Paint.kRound_Join)
        c.drawPath(partial_path(self.p, u), sp)
        if self.t_check is not None and t >= self.t_check:
            uk = ease_out_cubic(ramp(t, self.t_check, 0.3))
            kp = paint((244, 246, 250), a, stroke=self.wd * 1.9); kp.setStrokeCap(skia.Paint.kRound_Cap); kp.setStrokeJoin(skia.Paint.kRound_Join)
            c.drawPath(partial_path(self.k, uk), kp)
        c.restore()


# ------------------------------------------------------------------ the film
def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    film = Film(doc.duration, fps=30, look=LOOK)
    S = kit.use_look(LOOK)
    kit._cur.update(accent=GREEN, good=GREEN)        # this film's accent for every kit item made below
    S.accent = S.good = GREEN
    film.look["grain"] = 0.016
    film.look["vignette"] = 0.5
    film.fade_in, film.fade_out = 0.0, 0.25
    add, cue = film.add, film.cue
    cam = Cam(film, "short")
    res = doc.res()
    add(CaptionBand(film))
    t_back = L(13) + 0.05                           # every Shade lifts here: the board comes back for the pull-back

    # ============================================================ 1-2  HOOK (frame 0: question, six month cells, 3-6 MONTHS)
    QW = 3250
    qlines = ["PAYCHECK STOPS.", "HOW MANY MONTHS", "COULD YOU LAST?"]
    qs = min(fit(res, ln, QW, "cond", 0.04, cap=QW * 0.23) for ln in qlines)
    cur = TOP
    qy = []
    for i, ln in enumerate(qlines):
        cur += qs * (0.80 if i == 0 else 1.0)
        qy.append(cur)
        add(Txt(ln, XL, cur, qs, -2.0, rgb=S.accent if i == 2 else S.ink))
    add(PenMark("underline", XL, cur + qs * 0.15, text_width(res, qlines[2], qs, "cond", 0.04) * 1.02, qs * 0.05, t_in=0.08, dur=0.55,
                width=max(20, qs * 0.038), seed=2, rgb=S.accent))
    full = text_width(res, qlines[0], qs, "cond", 0.04)
    pw = text_width(res, "PAYCHECK", qs, "cond", 0.04)
    add(PenMark("strike", XL - full / 2 + pw / 2, qy[0] - qs * 0.34, pw * 1.06, 90, t_in=W(1, "stopped") - 0.05, dur=0.28, width=36,
                seed=7, rot=-2, rgb=RED))
    cells_y = cur + qs * 0.32 + 150
    CH = 800
    t_how = W(1, "how")
    drain = [t_how + (5 - i) * (E(1) - 0.1 - t_how) / 5 for i in range(6)]          # 6, 5, 4 ... empty as the question is asked
    t3, t6 = W(2, "three") - 0.05, W(2, "six") - 0.05
    fill = [t3, t3 + 0.07, t3 + 0.14, t6, t6 + 0.07, t6 + 0.14]
    cells = add(MonthCells(XL, cells_y, QW, CH, drain, fill, st=S))
    ky = cells_y + CH + 420
    add(Txt("A COMMON GUIDELINE:", XL, ky, 250, -1.0, rgb=S.ink, track=0.07))
    ptxt = "3-6 MONTHS"
    ps = fit(res, ptxt, QW, "cond", 0.04, cap=QW * 0.27)
    py = ky + ps * 0.98
    add(Txt(ptxt, XL, py, ps, -1.0, rgb=S.accent))
    add(PenMark("underline", XL, py + ps * 0.13, text_width(res, ptxt, ps, "cond", 0.04) * 1.0, ps * 0.05, t_in=W(2, "months") - 0.1,
                dur=0.45, width=30, seed=4, rgb=S.ink))
    sy = py + 400
    add(Txt("OF ESSENTIAL EXPENSES", XL, sy, 270, -1.0, rgb=S.ink, track=0.06))
    add(PenMark("underline", XL, sy + 70, text_width(res, "OF ESSENTIAL EXPENSES", 270, "cond", 0.06), 20, t_in=W(2, "essential") - 0.05,
                dur=0.4, width=20, seed=11, rgb=S.accent))
    HB = sy + 130                                   # bottom of the hook
    hcy, hh = (TOP + HB) / 2, HB - TOP
    cue("impact", 0.04, 0.45)

    def blk(t, x, y, w, h, zoom, rot=0.0, strength=0.3, radius=None, light=None):
        """A block centred in the safe box at a given zoom, with a wide, gentle light (cam.block lights too tightly)."""
        return cam(t, x, y, zoom, rot, radius=radius or max(w, h) * 1.15, strength=strength, light=light, at=0.375, ax=0.44)

    def anchor(t, x, y_top, zoom, rot=0.0, strength=0.45, light=None, radius=None):
        """Camera with world line y_top just inside the top edge of the frame and x at 44 % across: a push-in
        that keeps a clean top edge (nothing above y_top is ever cut in half)."""
        return cam(t, x, y_top, zoom, rot, radius=radius, strength=strength, light=light, at=0.012)
    z0 = cam.fit(QW, hh, 0.9)
    blk(0.0, XL, hcy, QW, hh, z0, -0.5, strength=0.16)
    blk(1.5, XL, hcy, QW, hh, z0 * 1.02, -0.3, strength=0.2)
    blk(E(1) + 0.1, XL, hcy, QW, hh, z0 * 1.035, -0.1, strength=0.25)
    blk(L(2) + 0.5, XL, hcy + 10, QW, hh, z0 * 1.05, 0.15, light=(XL, cells_y + 700), radius=3400, strength=0.4)   # push in: the cells and the number
    blk(W(2, "six") + 0.4, XL, hcy + 15, QW, hh, z0 * 1.062, 0.25, light=(XL, cells_y + 900), radius=3400, strength=0.4)
    blk(E(2) - 0.1, XL, hcy + 15, QW, hh, z0 * 1.068, 0.3, light=(XL, cells_y + 900), radius=3400, strength=0.4)
    add(Shade(XL - 1950, TOP - 250, XL + 1950, HB + 200, L(3) + 0.25, t_back))

    # ============================================================ 3  ESSENTIALS (top right): the aisle and five tags
    add(Txt("ESSENTIALS", XR, TOP + 480, 540, L(3) - 0.2, rgb=S.ink, track=0.08))
    PW = 3000
    ph = PW * doc.meta["P01"]["h"] / doc.meta["P01"]["w"]
    add(Print("P01", XR, TOP + 660 + ph / 2, PW, rot=1.0, t_in=L(3) - 0.15, pin=False, border=0.02))
    ty1 = TOP + 660 + ph + 170
    rows = [[("RENT", "Rent"), ("FOOD", "food"), ("BILLS", "bills")], [("INSURANCE", "insurance"), ("TRANSPORT", "getting")]]
    for r, row in enumerate(rows):
        tags = [Tag(txt, 0, ty1 + r * 500, 330, W(3, w) - 0.04, rgb=S.ink) for txt, w in row]
        ws = [tg.width(res) for tg in tags]
        x = XR - (sum(ws) + 150 * (len(ws) - 1)) / 2
        for tg, w_ in zip(tags, ws):
            tg.x = x + w_ / 2
            x += w_ + 150
            add(tg)
    EB = ty1 + 500 + 415                             # bottom of the essentials cluster
    ecy, eh = (TOP + EB) / 2, EB - TOP
    cam.block(L(3) + 0.3, XR, ecy, COLW, eh, rot=0.4, strength=0.35, margin=0.9)
    cam.block(E(3) - 0.05, XR, ecy + 40, COLW, eh, rot=0.5, strength=0.35, margin=0.93)
    add(Shade(XR - 1950, TOP - 250, XR + 1950, EB + 60, L(4) + 0.12, t_back))

    # ============================================================ 4-5  THE FUND STACK: $3,000 a month, $9,000, $18,000
    t1 = W(4, "three") - 0.08
    t9 = W(4, "nine") - 0.1
    t18 = W(5, "eighteen") - 0.15
    tz = W(12, "zero") - 0.02                        # line 12: the stack empties ...
    tg1 = W(12, "one") - 0.08                        # ... one gold block lands ...
    tb = W(13, "build") - 0.05                       # ... and it builds again
    ev = [
        [(t1, GREEN), (tz + 0.20, None), (tg1, GOLD)],
        [(t9, GREEN), (tz + 0.16, None), (tb, GREEN)],
        [(t9 + 0.14, GREEN), (tz + 0.12, None), (tb + 0.09, GREEN)],
        [(t18, GREEN), (tz + 0.08, None), (tb + 0.18, GREEN)],
        [(t18 + 0.12, GREEN), (tz + 0.04, None), (tb + 0.27, GREEN)],
        [(t18 + 0.24, GREEN), (tz, None), (tb + 0.36, GREEN)],
    ]
    amount = f"${ESSENTIALS:,}"
    fund = add(MonthStack(SX, BASE, ev, t_in=L(4) - 0.45, bw=BW, bh=BH, gap=GAP, amount=amount, st=S))
    LX = SX + BW / 2 + 200                           # rung labels to the right of the stack (they leave before the twin arrives)
    t_rung_out = W(5, "eighteen") - 0.2             # ... as the camera rides up
    add(Txt("EXAMPLE", LX, fund.rect(0)[1] + 190, 250, L(4) + 0.05, rgb=S.accent, align="left", track=0.14, t_out=t_rung_out))
    add(Num(LX - 10, fund.rect(0)[1] + 770, 600, ESSENTIALS, t1 + 0.1, dur=0.01, prefix="$", rgb=S.ink, align="left", max_w=1580,
            t_out=t_rung_out, sfx=False))
    add(Txt("A MONTH", LX, fund.rect(0)[1] + 1080, 270, t1 + 0.3, rgb=S.mute, align="left", track=0.08, t_out=t_rung_out))
    add(Num(LX - 10, fund.rect(2)[1] + 770, 680, LOW, t9 + 0.22, dur=0.01, prefix="$", rgb=S.accent, align="left", max_w=1580, hit=0.4,
            t_out=t_rung_out))
    add(Txt("3 MONTHS", LX, fund.rect(2)[1] + 1090, 290, t9 + 0.4, rgb=S.ink, align="left", track=0.08, t_out=t_rung_out))
    add(Num(SX, STACK_TOP - 370, 580, HIGH, t18 + 0.3, dur=0.01, prefix="$", rgb=S.accent, max_w=BW, hit=0.5))
    add(Txt("6 MONTHS", SX, STACK_TOP - 1060, 330, t18 + 0.5, rgb=S.ink, track=0.08))
    cam(L(4) + 0.5, XR - 100, fund.cy(1) + 100, 0.9, -0.3, strength=0.4, radius=3000)       # drop to the base
    cam(W(4, "nine") + 0.45, XR - 100, fund.cy(2) + 500, 0.9, -0.1, strength=0.4, radius=3000)
    cam(W(5, "eighteen") + 0.6, SX, STACK_TOP + 1050, 0.88, 0.2, strength=0.4, radius=3200)   # ride up to the top
    cam(E(5) + 0.2, SX, STACK_TOP + 1000, 0.88, 0.3, strength=0.4, radius=3200)

    # ============================================================ 6-8  THE TWIN IN STOCKS: it loses its top third
    t_slide = L(6) + 0.08
    t_red = W(7, "stocks") - 0.05
    t_fall = W(7, "fell") - 0.05
    stock = add(MonthStack(TX, BASE, [[(t_slide - 1.0, SKY)] for _ in range(MONTHS)], t_in=t_slide, bw=BW, bh=BH, gap=GAP, amount=amount,
                           st=S, slide=(SX, t_slide, 0.55), loss=dict(frac=DROP, t_red=t_red, t_fall=t_fall, rgb=RED), drop=False,
                           stagger=0.0, z=19))
    HP = 1600                                        # the header over the twin: the exchange, and the question
    hph = HP * doc.meta["P03"]["h"] / doc.meta["P03"]["w"]
    HPY = STACK_TOP - 520 - hph / 2
    add(Print("P03", TX, HPY - 220, HP, rot=-0.8, t_in=W(6, "live") - 0.15, pin=False, border=0.02))
    q_top = HPY - 220 + hph / 2 - 200
    add(Tag("IN STOCKS?", TX, q_top, 300, W(6, "live") + 0.1, rot=-0.8, rgb=RED, text_rgb=(255, 250, 244), z=73))
    add(PenMark("strike", TX, q_top + 190, 1560, 120, t_in=W(6, "stock") - 0.05, dur=0.28, width=34, seed=7, rot=-3, rgb=S.ink, z=74))
    add(Tag("FEB 19, 2020", TX, STACK_TOP - 345, 250, W(7, "early") - 0.05, rgb=S.ink, z=73))
    vy = STACK_TOP                                   # the gap the fall leaves: y from the old top to the break
    add(Num(TX, vy + 760, 720, -round(DROP * 100), W(7, "third") - 0.1, dur=0.01, suffix="%", rgb=RED, max_w=BW - 120, hit=0.55))
    add(Txt("S&P 500", TX, vy + 1075, 255, W(7, "third") + 0.2, rgb=S.ink, track=0.1))
    t12 = W(7, "month") - 0.3
    aw = text_width(res, "ABOUT", 250, "cond", 0.06)
    nw = text_width(res, "$12,000", 340, "cond", 0.03)
    ax = TX - (aw + 70 + nw) / 2
    add(Txt("ABOUT", ax, vy + 1490, 250, t12, rgb=S.ink, align="left", track=0.06))
    add(Num(ax + aw + 70, vy + 1490, 340, 12_000, t12, dur=0.01, prefix="$", rgb=S.ink, align="left", sfx=False))
    add(Tag("MAR 23, 2020", TX, stock.cut - 355, 250, t12 + 0.25, rgb=S.ink, z=73))
    b4 = stock.rect(3)[1]
    add(Tag("JUST WHEN YOU", TX, b4 + 100, 250, W(8, "millions") - 0.05, rot=-3, rgb=RED, text_rgb=(255, 250, 244), z=73))
    add(Tag("NEED THE CASH", TX, b4 + 470, 250, W(8, "jobs") - 0.2, rot=-3, rgb=RED, text_rgb=(255, 250, 244), z=73))
    HT = HPY - 220 - hph / 2 - 60                    # top of the header zone
    cue("riser", L(7) - 0.2, 0.35, dur=W(7, "fell") - L(7) + 0.1)

    def top_at(t, zoom, rot=0.0, strength=0.35, light=None):
        """Both stacks with the header's top edge just inside the frame: the push-in never cuts the header."""
        return anchor(t, XR, HT - 120, zoom, rot, strength, light=light or (XR, STACK_TOP + 900), radius=4300)
    top_at(L(6) + 0.6, 0.80, -0.2)
    top_at(W(6, "stock") + 0.3, 0.81, -0.1)
    top_at(W(7, "early") + 0.4, 0.82, 0.1)
    top_at(W(7, "fell") + 0.4, 0.835, 0.25, 0.4, light=(TX - 300, STACK_TOP + 900))
    top_at(W(7, "month") + 0.2, 0.845, 0.15, 0.4, light=(TX - 300, STACK_TOP + 1100))
    top_at(L(8) + 0.45, 0.855, -0.1, 0.42, light=(TX - 300, STACK_TOP + 1700))
    top_at(E(8) + 0.15, 0.86, -0.2, 0.42, light=(TX - 300, STACK_TOP + 1700))
    add(Shade(TX - BW / 2 - 90, HT - 150, TX + BW / 2 + 400, BASE + 300, L(9) + 0.35, t_back, strength=0.88))

    # ============================================================ 9-11  THE SAFE HOME (bottom left): insured savings
    SY = HB + 800                                    # top of the cluster
    add(Txt("HIGH-YIELD SAVINGS", XL, SY + 520, 470, W(9, "high") - 0.05, rgb=S.ink, type_on=0.45, max_w=3300))
    GW = 1600
    gh = GW * doc.meta["P02"]["h"] / doc.meta["P02"]["w"]
    g_top = SY + 880
    add(Print("P02", XL - 850, g_top + gh / 2, GW, rot=-1.2, t_in=L(9) + 0.02, pin=False, border=0.02))
    sh_cy = g_top + gh / 2 - 130
    add(PenMark("underline", XL, SY + 600, 3000, 30, t_in=W(9, "account") - 0.05, dur=0.4, width=24, seed=3, rgb=S.accent))
    add(Shield(XL + 850, sh_cy, 1560, W(9, "bank") - 0.15, W(9, "insured") + 0.25, rgb=S.accent))
    add(Tag("FDIC INSURED", XL + 850, sh_cy + 900, 270, W(9, "F D I C") - 0.05, rgb=GREEN))
    c1b = g_top + gh                                 # bottom of the photo row
    add(Txt("DEPOSITS COVERED UP TO", XL, c1b + 620, 270, L(10) + 0.05, rgb=S.mute, track=0.08, type_on=0.4))
    n_y = c1b + 1620
    big = add(Num(XL, n_y, 1000, FDIC, W(10, "two") - 0.05, dur=0.01, prefix="$", rgb=S.accent, max_w=3300, hit=0.6))
    add(PenMark("underline", XL, n_y + 120, big.width(res) * 0.98, 30, t_in=W(10, "thousand") + 0.15, dur=0.4, width=26, seed=5, rgb=S.ink))
    pa, pb = "PER DEPOSITOR,", "PER INSURED BANK"
    wa, wb = (text_width(res, p_, 265, "cond", 0.05) for p_ in (pa, pb))
    px = XL - (wa + 110 + wb) / 2
    add(Txt(pa, px, n_y + 520, 265, W(10, "per") - 0.05, rgb=S.ink, align="left", track=0.05))
    add(Txt(pb, px + wa + 110, n_y + 520, 265, W(10, "per", 1) - 0.05, rgb=S.ink, align="left", track=0.05))
    add(Txt("SOURCE: FDIC.GOV", XL, n_y + 900, 240, W(10, "bank") + 0.25, rgb=S.mute, track=0.1))
    ny2 = n_y + 2080                                 # centre of the two account boxes
    NX = 1000
    sav = add(Node(XL - NX, ny2, 1400, 1000, L(11) - 0.05, title="SAVINGS", kind="tint", rgb=GREEN))
    add(Coins(XL - NX, ny2 - 500, 3, W(11, "earns") - 0.02, r=125))
    add(Txt("+ INTEREST", XL - NX, ny2 - 790, 300, W(11, "interest") - 0.05, rgb=S.accent, track=0.06, max_w=1400))
    chk = add(Node(XL + NX, ny2, 1400, 1000, W(11, "move") - 0.15, title="CHECKING", rgb=S.mute))
    add(Flow.link(sav, chk, W(11, "move") + 0.05, width=60, rgb=GREEN, coin_rgb=GOLD, dur=0.6))
    add(Txt("1-2 DAYS", XL + NX, ny2 - 790, 300, W(11, "day") - 0.08, rgb=S.ink, track=0.06, max_w=1400))
    add(PenMark("underline", XL + NX, ny2 - 720, 900, 24, t_in=W(11, "two") - 0.05, dur=0.3, width=22, seed=8, rgb=S.accent))
    SB = ny2 + 500 + 120                             # bottom of the cluster
    y9 = HB + 160                                    # line 9: the frame starts just under the hook
    anchor(L(9) + 0.5, XL, y9, 0.9, 0.3, light=(XL, SY + 1500))
    anchor(W(9, "insured") + 0.35, XL, y9, 0.925, 0.1, light=(XL + 400, sh_cy))
    anchor(E(9) + 0.05, XL, y9, 0.93, 0.0, light=(XL + 400, sh_cy))
    y10 = SY + 660                                   # line 10: the piggy bank, the shield and the number in one frame
    anchor(L(10) + 0.5, XL, y10, 0.9, -0.3, light=(XL, n_y - 500), radius=2900)
    anchor(W(10, "two") + 0.6, XL, y10, 0.925, -0.1, light=(XL, n_y - 350), radius=2800)
    anchor(W(10, "per") + 0.3, XL, y10, 0.935, 0.1, light=(XL, n_y - 250), radius=2800)
    anchor(E(10) + 0.05, XL, y10, 0.94, 0.2, light=(XL, n_y - 250), radius=2800)
    y11 = c1b + 300                                  # line 11: the number stays on top, the two accounts under it
    anchor(L(11) + 0.5, XL, y11, 0.9, 0.3, light=(XL, ny2 - 300), radius=2500)
    anchor(W(11, "move") + 0.5, XL, y11, 0.925, 0.1, light=(XL, ny2 - 300), radius=2500)
    anchor(E(11) + 0.1, XL, y11, 0.935, 0.0, light=(XL, ny2 - 300), radius=2500)

    # ============================================================ 12  FROM ZERO: one month first
    add(Tag("FIRST GOAL", SX, fund.rect(1)[1] + 250, 300, W(12, "Aim") - 0.05, rgb=GOLD, z=73, t_out=tb - 0.1))
    add(PenMark("ellipse", SX, fund.cy(0), BW + 330, BH + 300, t_in=W(12, "month") - 0.1, dur=0.45, width=28, seed=9, rot=-1.5, rgb=S.ink,
                t_out=tb + 0.1))
    y12 = fund.rect(2)[1] - GAP / 2                  # the frame's top edge runs through the gap above block 3
    anchor(L(12) + 0.5, XR - 250, y12, 0.93, -0.3, light=(SX, fund.cy(1)), radius=2600)
    anchor(W(12, "one") + 0.4, XR - 250, y12, 0.965, -0.1, light=(SX, fund.cy(0)), radius=2400)
    anchor(E(12) + 0.1, XR - 250, y12, 0.975, 0.0, light=(SX, fund.cy(0)), radius=2400)

    # ============================================================ 13  it builds again; pull back in two steps; the question returns (loop)
    cam.block(tb + 0.5, XR, (HT + BASE) / 2 + 100, COLW, BASE - HT + 400, rot=0.1, strength=0.3)    # step 1: both stacks, whole
    end_card(film, doc, "HOW MANY MONTHS COULD YOU LAST?", (XL - 1750, TOP - 50, XR + 1750, max(SB, BASE + 150)),
             t_move=W(13, "ask") + 0.6, t_in=W(13, "ask") - 0.1, sub="KEEP IT SAFE  ·  START WITH ONE MONTH", light=(XR - 600, 1800))
    if "--report" in sys.argv:
        print(T.report())
    return film
