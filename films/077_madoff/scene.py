"""077_madoff: "How Did Bernie Madoff's Ponzi Scheme Work?"  Vertical Short (1080x1920), about 47 s.

One evidence wall, six clusters (three columns x two rows), one continuous camera:

    A cold open (mugshot, $64.8 bn, hook)   B the mechanic (office tower, Ponzi flow)   C the warnings (tally, title page, SEC)
    F the lesson (too-smooth chart)          E the verdict (court, GUILTY, 11 / 150)      D the run of 2008 (bars, SEC complaint)

The camera snakes A -> B -> C, down to D, back along E -> F, then pulls back to the whole wall with the
red string closing the loop from F up to A (the Short loops into its first line).

Vertical frame: at zoom z it shows 3840/z x 6827/z world px. Captions take the bottom 26 % and YouTube's
buttons the right 12 %, so look() aims the camera below-right of the hero: the hero sits in the safe box.
Every time comes from the voice (doc.L / doc.W), so a new take re-times the film.
"""
import math

import numpy as np
import skia

from engine import (CREAM, HILITE, INK, WHITE, BigText, Chalk, Counter, Film, Item, PaperDoc, PenMark, Print, Stamp,
                    StringLine, SAMPLING, draw_label, draw_text, ease_in_out, ease_out_back, ease_out_cubic,
                    paint, partial_path, ramp, text_width)

GOLD = (245, 197, 66)            # brand gold: money
GREEN = (46, 204, 113)           # brand green: money that came back
REDBAR = (176, 24, 20)           # the kit's name-bar red
PEN = (196, 34, 28)              # red pen, a little brighter than the kit's so it reads on dark cork
FW, FH = 3840.0, 3840.0 * 1920 / 1080

# cluster centres (world px): three columns, two rows; each cluster about 3900 wide so it fills a tall frame at zoom 0.86
X1, X2, X3 = 0, 5100, 10200
Y1, Y2 = 0, 9800
A, B, C, D, E, F = (X1, Y1), (X2, Y1), (X3, Y1), (X3, Y2), (X2, Y2), (X1, Y2)


# ------------------------------------------------------------------ custom items
class Money(Counter):
    """Counter with decimals ($64.8, $17.5)."""

    def __init__(self, *a, decimals=1, **k):
        super().__init__(*a, **k)
        self.decimals = decimals

    def draw(self, c, res, t):
        a = ramp(t, self.t_in, 0.3) * self.fade(t)
        if a <= 0:
            return
        u = ease_out_cubic(ramp(t, self.t_in, self.dur))
        v = self.start + (self.value - self.start) * u
        txt = f"{self.prefix}{v:,.{self.decimals}f}{self.suffix}"
        c.saveLayerAlpha(None, 255)
        tw = draw_text(c, res, txt, self.x, self.y, self.size, self.font, self.rgb, a, 0.03, "center")
        wp = skia.Paint(); wp.setBlendMode(skia.BlendMode.kDstOut)
        c.drawImageRect(res.wear(), skia.Rect.MakeXYWH(self.x - tw / 2 - 20, self.y - self.size, tw + 40, self.size * 1.15), SAMPLING, wp)
        c.restore()


class Tag(Item):
    """The kit's red name bar (as under a Print), free-standing and at a phone-readable size. (x, y) = top centre."""
    z = 72

    def __init__(self, text, x, y, size, t_in, rot=0.0, rgb=REDBAR, text_rgb=(250, 246, 238), t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.text, self.x, self.y, self.size, self.rot, self.rgb, self.text_rgb = text, x, y, size, rot, rgb, text_rgb

    def bounds(self, res):
        r = len(self.text) * self.size * 0.5 + self.size * 2
        return skia.Rect.MakeLTRB(self.x - r, self.y - self.size, self.x + r, self.y + self.size * 2.5)

    def cues(self):
        return [("slide", self.t_in, 0.3, {})]

    def draw(self, c, res, t):
        a = ramp(t, self.t_in, 0.15) * self.fade(t)
        if a > 0:
            draw_label(c, res, self.text, self.x, self.y, a, size=self.size, rot=self.rot, reveal=ramp(t, self.t_in, 0.4),
                       rgb=self.rgb, text_rgb=self.text_rgb)


class Note(Item):
    """Plain condensed caps, no distress: small source lines and chart captions."""
    z = 68

    def __init__(self, text, x, y, size, t_in, rgb=CREAM, alpha=1.0, align="center", t_out=None, type_on=0.0):
        super().__init__(t_in, t_out, None, False)
        self.text, self.x, self.y, self.size, self.rgb, self.alpha, self.align, self.type_on = text, x, y, size, rgb, alpha, align, type_on

    def bounds(self, res):
        r = len(self.text) * self.size * 0.55 + self.size
        return skia.Rect.MakeLTRB(self.x - r, self.y - self.size * 1.5, self.x + r, self.y + self.size)

    def draw(self, c, res, t):
        a = ramp(t, self.t_in, 0.3) * self.fade(t) * self.alpha
        if a <= 0:
            return
        rev = len(self.text) * ramp(t, self.t_in, self.type_on) + 0.999 if self.type_on > 0 else None
        c.save(); c.translate(5, 10)
        draw_text(c, res, self.text, self.x, self.y, self.size, "cond", (0, 0, 0), 0.6 * a, 0.05, self.align, rev)
        c.restore()
        draw_text(c, res, self.text, self.x, self.y, self.size, "cond", self.rgb, a, 0.05, self.align, rev)


class HiPrint(Print):
    """A Print whose image is loaded at full prepared size (the engine caps photos at about 770 px for a
    1080-wide render, which blurs a document the camera pushes into)."""

    def draw(self, c, res, t):
        if self.key not in res.imgs:
            from PIL import Image
            im = Image.open(res.prep / "photos" / f"{self.key}.jpg").convert("RGBA")
            im.thumbnail((2600, 2600), Image.LANCZOS)
            arr = np.ascontiguousarray(np.asarray(im))
            res.imgs[self.key] = skia.Image.fromarray(arr, colorType=skia.ColorType.kRGBA_8888_ColorType).withDefaultMipmaps()
        super().draw(c, res, t)


def arrow(c, x0, y0, x1, y1, u, rgb, a, width=22, dash=None):
    """A straight arrow that draws on with u (0..1); the head lands at the end."""
    if u <= 0 or a <= 0:
        return
    p = paint(rgb, a, stroke=width)
    if dash:
        p.setPathEffect(skia.DashPathEffect.Make(list(dash), 0))
    ex, ey = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
    c.drawLine(x0, y0, ex, ey, p)
    if u > 0.85:
        th = math.atan2(y1 - y0, x1 - x0); k = width * 3.6
        hp = paint(rgb, a, stroke=width)
        for s in (-1, 1):
            c.drawLine(ex, ey, ex - k * math.cos(th + s * 0.55), ey - k * math.sin(th + s * 0.55), hp)


class PonziFlow(Item):
    """The mechanic, as a flow chart that draws on with the voice: a dashed box of the stocks that were
    never bought (crossed out), one bank account, new clients' money flowing in at the top and straight
    out at the bottom to older clients. Origin = centre of the row of boxes."""
    z = 14
    BX, BW, BH = 925, 1950, 1250         # bank account box (right: the money column runs down this side)
    SX, SW, SH = -1130, 1350, 1250       # "stocks & options" box (left, under the office photo)

    def __init__(self, x, y, t_frame, t_cross, t_bank, t_flow_in, t_flow_out, t_out=None, sfx=True):
        super().__init__(t_frame, t_out, None, sfx)
        self.x, self.y = x, y
        self.tf, self.tx, self.tb, self.ti, self.to = t_frame, t_cross, t_bank, t_flow_in, t_flow_out

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 2400, self.y - 2900, self.x + 2400, self.y + 2900)

    def cues(self):
        return [("pencil", self.tf, 0.45, {"dur": 0.5}), ("snip", self.tx, 0.9, {}), ("pop", self.tb, 0.8, {}),
                ("shimmer", self.ti, 0.45, {}), ("shimmer", self.to, 0.45, {})]

    def coins(self, c, res, t, t0, y, a):
        for i in range(5):
            u = ramp(t, t0 + 0.06 * i, 0.25)
            if u <= 0:
                continue
            x = self.BX + (i - 2) * 400; r = 160 * ease_out_back(u)
            c.drawCircle(x + 8, y + 16, r, paint((0, 0, 0), 0.45 * a, blur=14))
            c.drawCircle(x, y, r, paint(GOLD, a))
            c.drawCircle(x, y, r * 0.8, paint((150, 112, 30), 0.55 * a, stroke=10))
            draw_text(c, res, "$", x, y + 78, 230, "cond", INK, a * u, 0.0, "center")

    def flow(self, c, t, t0, y0, y1, a):
        for k in (-1, 0, 1):
            x = self.BX + k * 600
            arrow(c, x, y0, x, y1, ease_out_cubic(ramp(t, t0 + 0.08 * (k + 1), 0.35)), CREAM, 0.9 * a, 24)
            if t > t0 + 0.4:
                for j in range(2):                       # coins keep moving along the arrows: money in, money out
                    p = ((t - t0) * 1.25 + (k + 1) * 0.31 + j * 0.5) % 1.0
                    c.drawCircle(x, y0 + (y1 - y0) * p, 62, paint(GOLD, a * math.sin(math.pi * p) ** 0.6))

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        BX, BW, BH, SX, SW, SH = self.BX, self.BW, self.BH, self.SX, self.SW, self.SH
        c.save(); c.translate(self.x, self.y)
        uf = ease_out_cubic(ramp(t, self.tf, 0.5))
        # ---- the promise: stocks and options (dashed, then crossed out)
        ux = ramp(t, self.tx, 0.3)
        sa = a * ramp(t, self.tf, 0.3) * (1 - 0.5 * ux)
        sp = paint(CREAM, 0.8 * sa, stroke=14); sp.setPathEffect(skia.DashPathEffect.Make([70, 50], 0))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(SX - SW / 2, -SH / 2, SW, SH), 50, 50), sp)
        draw_text(c, res, "STOCKS &", SX, -70, 290, "cond", CREAM, 0.9 * sa, 0.05, "center")
        draw_text(c, res, "OPTIONS", SX, 290, 290, "cond", CREAM, 0.9 * sa, 0.05, "center")
        arrow(c, BX - BW / 2 - 40, 0, SX + SW / 2 + 50, 0, uf, CREAM, 0.8 * sa, 18)
        if ux > 0:
            for i, (x0, y0, x1, y1) in enumerate(((SX - SW / 2 - 60, -SH / 2 - 60, SX + SW / 2 + 60, SH / 2 + 60),
                                                   (SX + SW / 2 + 60, -SH / 2 - 60, SX - SW / 2 - 60, SH / 2 + 60))):
                u = ease_out_cubic(ramp(t, self.tx + 0.1 * i, 0.14))
                if u > 0:
                    c.drawLine(x0, y0, x0 + (x1 - x0) * u, y0 + (y1 - y0) * u, paint(PEN, 0.95 * a, stroke=58))
            la = ramp(t, self.tx + 0.22, 0.15) * a
            if la > 0:
                draw_label(c, res, "NEVER BOUGHT", SX, SH / 2 + 140, la, size=235, reveal=ramp(t, self.tx + 0.22, 0.35))
        # ---- the bank account
        ub = ramp(t, self.tb, 0.35)
        rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(BX - BW / 2, -BH / 2, BW, BH), 60, 60)
        if ub < 1:
            bp = skia.Path(); bp.addRRect(rr)
            c.drawPath(partial_path(bp, uf), paint(CREAM, 0.7 * a * (1 - ub), stroke=16))
        if ub > 0:
            s = 1 + 0.07 * (1 - ease_out_back(ub))
            c.save(); c.translate(BX, 0); c.scale(s, s); c.translate(-BX, 0)
            c.drawRRect(rr, paint((0, 0, 0), 0.35 * a * ub))
            c.drawRRect(rr, paint(GOLD, 0.2 * a * ub))
            c.drawRRect(rr, paint(GOLD, a * ub, stroke=24))
            draw_text(c, res, "ONE BANK", BX, -60, 400, "cond", GOLD, a * ub, 0.05, "center")
            draw_text(c, res, "ACCOUNT", BX, 370, 400, "cond", GOLD, a * ub, 0.05, "center")
            c.restore()
        # ---- money in (top) and straight out (bottom)
        ai = a * ramp(t, self.ti, 0.25)
        if ai > 0:
            draw_text(c, res, "NEW CLIENTS' MONEY", 960, -2330, 262, "cond", CREAM, ai, 0.05, "center")
            self.coins(c, res, t, self.ti, -1800, a)
            self.flow(c, t, self.ti + 0.15, -1560, -BH / 2 - 80, a)
        ao = a * ramp(t, self.to, 0.25)
        if ao > 0:
            self.flow(c, t, self.to, BH / 2 + 80, 1560, a)
            self.coins(c, res, t, self.to + 0.25, 1800, a)
            draw_text(c, res, "PAID TO OLDER CLIENTS", 575, 2500, 300, "cond", CREAM, a * ramp(t, self.to + 0.3, 0.3), 0.05, "center")
        c.restore()


class RunBars(Item):
    """December 2008: what clients asked to withdraw against what was left (SEC complaint, paras 18 and 24)."""
    z = 14

    def __init__(self, x, y, w, t1, t2, t_out=None, sfx=True):
        super().__init__(t1, t_out, None, sfx)
        self.x, self.y, self.w, self.t1, self.t2 = x, y, w, t1, t2

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w / 2 - 300, self.y - 1300, self.x + self.w / 2 + 300, self.y + 1500)

    def cues(self):
        return [("ticks", self.t1, 0.6, {}), ("pop", self.t2, 0.8, {})]

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        w, x0, bh = self.w, -self.w / 2, 470
        c.save(); c.translate(self.x, self.y)
        a1 = a * ramp(t, self.t1 - 0.15, 0.25)
        if a1 > 0:
            u = ease_out_cubic(ramp(t, self.t1, 1.0))
            draw_text(c, res, "CLIENTS ASKED FOR", x0, -660, 310, "cond", CREAM, a1, 0.05)
            c.drawRect(skia.Rect.MakeXYWH(x0 + 10, -560 + 18, w * u, bh), paint((0, 0, 0), 0.45 * a1, blur=16))
            c.drawRect(skia.Rect.MakeXYWH(x0, -560, w * u, bh), paint(GOLD, a1))
            c.save(); c.clipRect(skia.Rect.MakeXYWH(x0, -560, w * u, bh))
            draw_text(c, res, f"ABOUT ${7 * u:.0f} BILLION", x0 + w * u - 70, -560 + bh / 2 + 118, 340, "cond", INK, a1, 0.04, "right")
            c.restore()
        a2 = a * ramp(t, self.t2, 0.2)
        if a2 > 0:
            u = ease_out_back(ramp(t, self.t2, 0.35))
            bw = w * 0.25 / 7.0                      # the middle of "approximately $200-300 million"
            draw_text(c, res, "CASH LEFT", x0, 330, 310, "cond", CREAM, a2, 0.05)
            c.drawRect(skia.Rect.MakeXYWH(x0, 430, bw * u, bh), paint(PEN, a2))
            draw_text(c, res, "ABOUT $200-300 MILLION", x0 + bw + 90, 430 + bh / 2 + 118, 340, "cond", WHITE, a2, 0.04)
        c.restore()


class RecoveryBar(Item):
    """Of the $17.5 billion of principal lost by claimants, how much the trustee has recovered so far."""
    z = 14

    def __init__(self, x, y, w, frac, value, t_in, dur=1.3, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.w, self.frac, self.value, self.dur = x, y, w, frac, value, dur

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w / 2 - 300, self.y - 700, self.x + self.w / 2 + 300, self.y + 1300)

    def cues(self):
        return [("ticks", self.t_in + 0.1, 0.5, {})]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.25)
        if a <= 0:
            return
        w, x0, bh = self.w, -self.w / 2, 430
        u = ease_out_cubic(ramp(t, self.t_in + 0.1, self.dur))
        c.save(); c.translate(self.x, self.y)
        c.drawRect(skia.Rect.MakeXYWH(x0, -bh / 2, w, bh), paint((0, 0, 0), 0.4 * a))
        c.drawRect(skia.Rect.MakeXYWH(x0, -bh / 2, w * self.frac * u, bh), paint(GREEN, a))
        c.drawRect(skia.Rect.MakeXYWH(x0, -bh / 2, w, bh), paint(CREAM, 0.9 * a, stroke=14))
        draw_text(c, res, f"ABOUT ${self.value * u:.1f} BILLION RECOVERED", 0, bh / 2 + 380, 290, "cond", GREEN, a, 0.05, "center")
        c.restore()


class SmoothChart(Item):
    """Schematic (labelled as an illustration): a jagged market line against a line that only climbs."""
    z = 14

    def __init__(self, x, y, w, h, t_in, t_market, t_smooth, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.w, self.h, self.tm, self.ts = x, y, w, h, t_market, t_smooth
        rng = np.random.default_rng(8)
        n = 44
        v = np.cumsum(np.concatenate([[0], rng.normal(0.55, 3.6, n)]))
        v[18:24] -= np.linspace(0, 9, 6); v[24:] -= 9          # one hard fall, as markets have
        v = (v - v.min()) / (v.max() - v.min())
        x0, y0 = -w / 2 + 120, h / 2 - 120
        pw, ph = w - 240, h - 300
        self.market = skia.Path(); self.smooth = skia.Path()
        for i in range(n + 1):
            px = x0 + pw * i / n
            (self.market.moveTo if i == 0 else self.market.lineTo)(px, y0 - ph * (0.2 + 0.58 * v[i]))
            sv = 0.05 + 0.9 * i / n + 0.006 * math.sin(i * 1.3)
            (self.smooth.moveTo if i == 0 else self.smooth.lineTo)(px, y0 - ph * sv)
        self.smooth_end = y0 - ph * 0.95

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w / 2 - 200, self.y - self.h / 2 - 200, self.x + self.w / 2 + 200, self.y + self.h / 2 + 500)

    def cues(self):
        return [("pencil", self.tm, 0.5, {"dur": 0.8}), ("pencil", self.ts, 0.6, {"dur": 0.6})]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.25)
        if a <= 0:
            return
        w, h = self.w, self.h
        c.save(); c.translate(self.x, self.y)
        ax = skia.Path(); ax.moveTo(-w / 2, -h / 2); ax.lineTo(-w / 2, h / 2); ax.lineTo(w / 2, h / 2)
        c.drawPath(partial_path(ax, ease_out_cubic(ramp(t, self.t_in, 0.45))), paint(CREAM, 0.8 * a, stroke=16))
        um = ease_in_out(ramp(t, self.tm, 0.9))
        if um > 0:
            c.drawPath(partial_path(self.market, um), paint(CREAM, 0.85 * a, stroke=22))
            draw_text(c, res, "THE STOCK MARKET", w / 2 - 60, h / 2 - 90, 290, "cond", CREAM, a * ramp(t, self.tm + 0.5, 0.3), 0.05, "right")
        us = ease_in_out(ramp(t, self.ts, 0.7))
        if us > 0:
            seg = partial_path(self.smooth, us)
            c.drawPath(seg, paint(GOLD, 0.35 * a, stroke=70, blur=30))
            c.drawPath(seg, paint(GOLD, a, stroke=34))
            draw_text(c, res, "HIS REPORTED RETURNS", w / 2 - 20, self.smooth_end - 130, 290, "cond", GOLD, a * ramp(t, self.ts + 0.45, 0.3), 0.05, "right")
        draw_text(c, res, "ILLUSTRATION, NOT REAL DATA", w / 2, h / 2 + 260, 190, "cond", CREAM, 0.6 * a, 0.06, "right")
        c.restore()


# doc.W spreads a line's pauses evenly; these words sit next to a long pause in the Kokoro take, so the
# estimate is 0.15-0.55 s off. Measured with ffmpeg silencedetect + faster-whisper word times (seconds to add).
ADJ = {(1, "sixty"): -0.6, (2, "where"): 0.2, (4, "paid"): -0.2,
       (5, "Harry"): -0.3, (5, "warned"): -0.3, (5, "three"): -0.35, (5, "times"): -0.3,
       (6, "Fund"): -0.3, (6, "Fraud"): -0.15, (7, "verified"): -0.25, (7, "trading"): -0.3,
       (8, "two thousand"): -0.15, (8, "eight"): -0.2, (8, "seven"): -0.2,
       (10, "eleven"): -0.15, (10, "one hundred"): 0.3, (11, "seventeen"): 0.3, (12, "too smooth"): -0.2,
       (13, "who"): -0.2, (13, "holds"): -0.4, (13, "money"): -0.55, (13, "Paper"): -0.25}


def fit(res, text, width, font="cond", track=0.04, cap=None):
    """Font size at which `text` is `width` world px wide."""
    s = width / text_width(res, text, 1000, font, track) * 1000
    return min(s, cap) if cap else s


# ------------------------------------------------------------------ the film
def build_film(doc):
    L, E_ = doc.L, doc.E
    res = doc.res()

    def W(i, word, nth=0):
        """doc.W plus a small correction where this take's pauses throw the letter-share estimate off."""
        return doc.W(i, word, nth) + ADJ.get((i, word), 0.0)

    dur = min(doc.duration, E_(13) + 1.4)          # never more than 1.4 s of tail: the Short loops
    film = Film(dur, fps=30, look="wall")
    film.look["vignette"] = 0.55                    # heroes sit in the upper half of a tall frame
    film.fade_in, film.fade_out = 0.0, 0.25
    film.room_tone = [[0, dur]]
    add, cue = film.add, film.cue

    def look(t, x, y, z, rot=0.0, radius=None, strength=0.55):
        """Camera + spotlight with (x, y) in the middle of the safe box (top 70 %, left 88 % of the frame).
        At zoom z the safe box is 3380/z wide and 4780/z tall."""
        film.cam(t, x + 0.06 * FW / z, y + 0.15 * FH / z, z, rot)
        film.focus(t, x, y, radius or 2000 / z, strength)

    # ============================================================ A  COLD OPEN (1-2)
    ax, ay = A
    add(Print("P01", ax, ay - 2380, 2000, rot=-1.2, t_in=-1.0))
    add(Tag("BERNARD L. MADOFF", ax, ay - 1090, 330, -1.0, rot=-1.2))
    add(Money(ax, ay + 830, 1700, 64.8, -3.3, dur=3.2, prefix="$", rgb=WHITE, sfx=False))
    add(BigText("BILLION", ax, ay + 1570, 760, -1.0, rgb=WHITE))
    add(BigText("WHERE DID IT GO?", ax, ay + 3560, 600, -1.0, rgb=(30, 26, 22), shadow=False, bar=HILITE, bar_h=0.92))
    cue("boom", 0.02, 0.5)
    cue("ticks", 0.05, 0.5)
    # 1 "...On paper."
    t_paper = W(1, "On paper")
    add(Note("ON CLIENT STATEMENTS, NOV. 2008", ax, ay + 1970, 280, W(1, "sixty") - 0.3, type_on=0.6))   # as the number is spoken
    add(Stamp("ON PAPER", ax, ay + 2500, size=470, rot=-5, t_in=t_paper - 0.05, rgb=PEN))
    # 2 "Most of it never existed. So where was the money?"
    add(PenMark("strike", ax, ay + 360, 3700, 220, t_in=W(2, "never") - 0.05, dur=0.32, width=110, seed=4, rgb=PEN))
    add(PenMark("ellipse", ax, ay + 3320, 4450, 1150, t_in=W(2, "where") - 0.1, dur=0.6, width=44, seed=9, rot=-1.5, rgb=PEN))

    look(0.0, ax, ay, 0.615, -0.8, radius=3600, strength=0.4)
    look(W(1, "sixty") - 0.5, ax, ay + 100, 0.64, -0.6, radius=3400, strength=0.4)
    look(W(1, "sixty") + 0.6, ax, ay + 800, 0.81, -0.1, radius=2500)          # push in on the number as it is said
    look(t_paper - 0.15, ax, ay + 1000, 0.82, 0.1, radius=2500)
    look(t_paper + 0.35, ax, ay + 1450, 0.80, 0.3, radius=2600)
    look(E_(1) + 0.2, ax, ay + 1500, 0.82, 0.5, radius=2500)
    look(W(2, "never") + 0.3, ax, ay + 1000, 0.84, -0.3, radius=2400)
    look(W(2, "where") + 0.45, ax, ay + 2300, 0.74, -0.8, radius=2700)
    look(E_(2) + 0.1, ax, ay + 2400, 0.76, -1.0, radius=2600)

    # ============================================================ B  THE MECHANIC (3-4)
    bx, by = B
    add(StringLine((ax + 1120, ay - 2500), (bx - 1810, by - 2480), t_in=E_(2) - 0.05, dur=0.6, sag=0.05, width=34, persist=True))
    add(Print("P02", bx - 880, by - 2450, 1700, rot=1.4, t_in=L(3) - 0.2))
    add(Tag("885 THIRD AVENUE", bx - 880, by - 1470, 250, L(3) + 0.1, rot=1.4))
    add(Tag("MANHATTAN", bx - 888, by - 1120, 250, L(3) + 0.3, rot=1.4))
    add(PonziFlow(bx, by + 100, t_frame=L(3) + 0.3, t_cross=W(3, "never") + 0.1, t_bank=W(3, "bank") - 0.1,
                  t_flow_in=W(4, "New") - 0.05, t_flow_out=W(4, "paid") - 0.05))
    add(BigText("PONZI SCHEME", bx, by + 3750, 700, W(4, "Ponzi") - 0.1, rgb=(30, 26, 22), shadow=False, bar=HILITE, bar_h=0.92, hit=0.4))

    look(L(3) + 0.25, bx - 300, by - 1700, 0.90, 0.8, radius=2300)
    look(W(3, "never") + 0.25, bx + 30, by - 950, 0.83, 0.3, radius=2500)
    look(W(3, "invested") + 0.4, bx + 30, by - 900, 0.84, 0.1, radius=2500)
    look(W(3, "bank") + 0.3, bx + 30, by - 1000, 0.83, -0.4, radius=2500)
    look(E_(3) + 0.1, bx + 30, by - 950, 0.84, -0.5, radius=2500)
    look(W(4, "New") + 0.45, bx + 30, by - 100, 0.82, -0.2, radius=2800)
    look(W(4, "paid") + 0.45, bx + 30, by + 250, 0.82, 0.3, radius=2800)
    look(W(4, "Ponzi") + 0.3, bx + 30, by + 1100, 0.82, 0.6, radius=2800)
    look(E_(4) + 0.15, bx + 30, by + 1200, 0.84, 0.8, radius=2700)

    # ============================================================ C  THE WARNINGS (5-7)
    cx, cy = C
    add(StringLine((bx + 1930, by - 350), (cx - 1600, cy - 3930), t_in=E_(4) + 0.05, dur=0.6, sag=0.03, width=34, persist=True))
    # 5 "Analyst Harry Markopolos warned regulators three times."
    add(Tag("HARRY MARKOPOLOS", cx, cy - 4150, 400, L(5) - 0.15, rot=-0.8))
    memo = add(PaperDoc(cx, cy - 500, 2700, 2600, rot=1.5, t_in=W(5, "Harry") + 0.1, rows=8, row_gap=290, row_start=0.15,
                        sentence="The World's Largest Hedge Fund is a Fraud", sentence_row=1, sentence_size=232))
    t3 = [W(5, "three") - 0.14, W(5, "three") + 0.1, W(5, "times") + 0.02]
    add(Chalk(cx - 900, cy - 3520, t3, height=620, gap=900, rgb=WHITE, width=52, seed=6))
    for k, yr in enumerate(("2000", "2001", "2005")):
        add(BigText(yr, cx - 900 + 900 * k, cy - 2400, 380, t3[k] + 0.05, rgb=HILITE))
    # 6 "His last report: The World's Largest Hedge Fund Is a Fraud."
    spans = memo.phrase_spans(res, "The World's Largest Hedge Fund is a Fraud")
    hl_t = [W(6, "World") - 0.2, W(6, "Largest") - 0.05, W(6, "Fund") - 0.05, W(6, "Fraud") - 0.2]
    for k, ((hx, hy), hw) in enumerate(spans):
        add(PenMark("highlight", hx, hy - 6, hw + 70, 0, t_in=hl_t[min(k, 3)], dur=0.4, width=270, rot=1.5, seed=11 + k))
    # 7 "They never verified his trading with an outside party."
    t_ver = W(7, "verified") - 0.05
    add(Tag("THE REGULATOR: U.S. SEC", cx, cy + 1000, 270, L(7) - 0.05, rot=-1.2))
    sec = add(Print("P03", cx, cy + 2420, 2800, rot=-1.2, t_in=L(7) - 0.3))
    sec.dim = lambda t: 0.42 * ramp(t, t_ver, 0.15)
    add(Stamp("NEVER VERIFIED", cx, cy + 2450, size=400, rot=-9, t_in=t_ver, rgb=(214, 40, 32)))
    add(Counter(cx - 1600, cy + 4500, 800, 6, W(7, "trading"), dur=0.5, rgb=WHITE))
    add(Note("COMPLAINTS TO THE SEC", cx - 1250, cy + 4170, 300, W(7, "trading") + 0.2, align="left"))
    add(Note("1992-2008 (SEC WATCHDOG REPORT)", cx - 1250, cy + 4500, 215, W(7, "trading") + 0.35, alpha=0.8, align="left"))

    look(L(5) + 0.3, cx, cy - 2200, 0.90, -0.5, radius=2500)
    look(W(5, "three") + 0.2, cx, cy - 1900, 0.86, -0.2, radius=2700, strength=0.45)
    look(E_(5) + 0.1, cx, cy - 1850, 0.87, 0.0, radius=2700, strength=0.45)
    look(W(6, "World") + 0.1, cx, cy - 1000, 1.04, 1.0, radius=1900)
    look(E_(6) + 0.1, cx, cy - 900, 1.12, 1.4, radius=1750)
    look(L(7) + 0.5, cx, cy + 2500, 0.90, -1.0, radius=2300)
    look(W(7, "verified") + 0.3, cx, cy + 2650, 0.92, -1.3, radius=2300)
    look(E_(7) + 0.1, cx, cy + 2800, 0.90, -1.1, radius=2400)

    # ============================================================ D  THE RUN (8-9)
    dx, dy = D
    cue("riser", L(8) - 1.0, 0.45, dur=0.95)
    add(StringLine((cx + 1500, cy + 4700), (dx + 1250, dy - 3450), t_in=E_(7) + 0.05, dur=0.55, sag=0.02, width=34, persist=True))
    # 8 "Then came 2008. Clients wanted about $7 billion back."
    add(BigText("2008", dx, dy - 2100, 1700, L(8) - 0.2, rgb=WHITE, hit=0.45))
    add(PenMark("underline", dx, dy - 1830, 2500, 70, t_in=W(8, "eight") + 0.05, dur=0.35, width=54, seed=14, rgb=PEN))
    add(RunBars(dx, dy - 550, 3400, t1=W(8, "seven") - 0.35, t2=W(9, "wasn't") - 0.05))
    add(Note("SOURCE: SEC COMPLAINT, DEC. 11, 2008", dx - 1700, dy + 640, 215, W(9, "wasn't") + 0.3, alpha=0.8, align="left"))
    # 9 "It wasn't there. He told employees: it's all just one big lie."
    add(Print("P04", dx - 150, dy + 1560, 2500, rot=-1.6, t_in=W(9, "He told") - 0.15))
    clip = add(HiPrint("P05", dx, dy + 2850, 3700, rot=1.0, t_in=W(9, "employees") - 0.05, paper=True, z=13))
    qx, qy = doc.on(clip, 0.615, 0.60)
    add(PenMark("highlight", qx, qy, 0.24 * 3700, 0, t_in=W(9, "all just") - 0.1, dur=0.6, width=176, rot=1.0, seed=17))
    for k in range(3):
        cue("heartbeat", W(9, "it's") - 0.3 + k * 0.85, 0.5)

    look(L(8) + 0.35, dx, dy - 2950, 1.0, 0.6, radius=2200)
    look(W(8, "eight") + 0.3, dx, dy - 2700, 0.96, 0.4, radius=2300)
    look(W(8, "seven") + 0.1, dx, dy - 1400, 0.88, 0.1, radius=2700)
    look(E_(8) + 0.1, dx, dy - 1350, 0.89, 0.0, radius=2700)
    look(W(9, "wasn't") + 0.35, dx, dy - 1000, 0.90, -0.3, radius=2600)
    look(W(9, "employees") + 0.2, dx, dy + 2000, 0.82, 0.5, radius=2600)
    look(W(9, "all just") + 0.2, qx - 100, qy - 80, 1.34, 0.9, radius=1500)
    look(E_(9) + 0.1, qx - 40, qy - 50, 1.5, 1.0, radius=1400)

    # ============================================================ E  THE VERDICT (10-11)
    ex, ey = E
    add(StringLine((dx - 1450, dy + 1300), (ex + 1760, ey - 2700), t_in=E_(9) + 0.05, dur=0.5, sag=0.03, width=34, persist=True))
    # 10 "Guilty on eleven counts. Sentence: 150 years."
    t_g = W(10, "Guilty") + 0.12
    court = add(Print("P06", ex, ey - 2700, 3300, rot=1.0, t_in=L(10) - 0.45))
    court.dim = lambda t: 0.5 * ramp(t, t_g, 0.15)
    add(Tag("FEDERAL COURT, MANHATTAN", ex, ey - 1650, 290, L(10) - 0.15, rot=1.0))
    add(Stamp("GUILTY", ex, ey - 2720, size=680, rot=-8, t_in=t_g, rgb=(214, 40, 32)))
    add(Counter(ex - 1000, ey - 100, 1050, 11, W(10, "eleven") - 0.15, dur=0.6, rgb=WHITE))
    add(Note("COUNTS", ex - 1000, ey + 330, 340, W(10, "eleven") + 0.15))
    add(Note("MARCH 12, 2009", ex - 1000, ey + 670, 250, W(10, "eleven") + 0.3, rgb=HILITE))
    add(Counter(ex + 1000, ey - 100, 1050, 150, W(10, "one hundred") - 0.15, dur=0.9, rgb=WHITE))
    add(Note("YEARS", ex + 1000, ey + 330, 340, W(10, "fifty") + 0.1))
    add(Note("JUNE 29, 2009", ex + 1000, ey + 670, 250, W(10, "fifty") + 0.25, rgb=HILITE))
    # 11 "Real cash lost: about $17.5 billion."
    sz = fit(res, "$17.5 BILLION", 3450, track=0.03)
    add(Money(ex, ey + 2150, sz, 17.5, W(11, "seventeen") - 0.3, dur=0.75, prefix="$", suffix=" BILLION", rgb=WHITE))
    add(Note("PRINCIPAL LOST BY CLAIMANTS", ex, ey + 2570, 300, W(11, "seventeen") + 0.3))
    add(RecoveryBar(ex, ey + 3150, 3450, 15.511 / 17.5, 15.5, W(11, "seventeen") + 0.4, dur=0.6))

    look(L(10) + 0.1, ex, ey - 2300, 0.92, 0.8, radius=2300)
    add(Note("MADOFF TRUSTEE, NOV. 2026", ex, ey + 4060, 200, W(11, "seventeen") + 0.9, alpha=0.75))

    look(W(10, "eleven") + 0.25, ex, ey - 1500, 0.86, 0.3, radius=2800, strength=0.45)
    look(W(10, "one hundred") + 0.4, ex + 50, ey - 1400, 0.87, 0.0, radius=2800, strength=0.45)
    look(E_(10) + 0.1, ex + 50, ey - 1300, 0.88, -0.2, radius=2700, strength=0.45)
    look(W(11, "seventeen") + 0.2, ex, ey + 1500, 0.86, -0.5, radius=2700)
    look(E_(11) + 0.3, ex, ey + 1800, 0.88, -0.3, radius=2700)

    # ============================================================ F  THE LESSON (12-13)
    fx, fy = F
    add(StringLine((ex - 1760, ey - 2700), (fx + 1780, fy - 2400), t_in=E_(11) + 0.1, dur=0.5, sag=0.05, width=34, persist=True))
    # 12 "So distrust returns that look too smooth."
    add(SmoothChart(fx, fy - 2400, 3450, 2500, L(12) - 0.2, t_market=L(12) + 0.1, t_smooth=W(12, "returns") - 0.1))
    add(BigText("TOO SMOOTH", fx, fy - 150, 640, W(12, "too smooth") - 0.1, rgb=(30, 26, 22), shadow=False, bar=HILITE, bar_h=0.92, hit=0.35))
    add(Note("3 DOWN MONTHS VS THE MARKET'S 26", fx, fy + 340, 290, W(12, "too smooth") + 0.3))
    add(Note("MARKOPOLOS, 2001 (PER SEC WATCHDOG REPORT)", fx, fy + 650, 190, W(12, "too smooth") + 0.45, alpha=0.75))
    # 13 "And ask who really holds your money. Paper proves nothing. Just ask..."
    s1 = fit(res, "YOUR MONEY?", 3450)
    add(BigText("WHO HOLDS", fx, fy + 1900, s1, W(13, "who") - 0.1, rgb=WHITE, hit=0.4))
    add(BigText("YOUR MONEY?", fx, fy + 1900 + s1 * 0.98, s1, W(13, "holds") - 0.05, rgb=GOLD))
    add(StringLine((fx - 1750, fy - 3780), (ax - 1750, ay + 4000), t_in=W(13, "Just") - 0.35, dur=0.9, sag=0.02, width=40, persist=True))

    look(L(12) + 0.3, fx, fy - 2100, 0.90, 0.5, radius=2500)
    look(W(12, "too smooth") + 0.3, fx, fy - 1500, 0.86, 0.2, radius=2800, strength=0.45)
    look(E_(12) + 0.15, fx, fy - 1350, 0.86, 0.0, radius=2800, strength=0.45)
    look(W(13, "who") + 0.35, fx, fy + 900, 0.84, -0.4, radius=3000, strength=0.45)
    look(W(13, "money") + 0.3, fx, fy + 1150, 0.82, -0.5, radius=3200, strength=0.4)
    look(W(13, "Paper") + 0.5, 1900, 7600, 0.42, -0.2, radius=9000, strength=0.25)
    look(W(13, "Just") + 0.25, 4600, 5200, 0.262, 0.0, radius=20000, strength=0.12)
    look(dur - 0.6, 5050, 4800, 0.232, 0.0, radius=30000, strength=0.08)
    look(dur, 5100, 4750, 0.226, 0.0, radius=30000, strength=0.08)
    return film
