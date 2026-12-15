"""078 HOW DO BANKS MAKE MONEY FROM YOUR SAVINGS?  Vertical Short (1080x1920), night look.

One board, one camera. Left column, top to bottom: the hook ($39 vs $723) and the money-flow diagram
(you -> bank -> borrower, interest flowing back). Right column, bottom to top: the rate bars, the
5-cent split, the 69% ring, the costs, the lesson. The camera goes down the left, up the right, then
pulls back over the whole board.

World units are 4K px at zoom 1; a vertical frame at zoom z shows 3840/z x 6827/z. Captions cover the
bottom 26% and YouTube's buttons the right edge, so look() aims the camera BELOW each hero: the hero
centre sits 38% down the frame.

Every time comes from the voice (doc.L line start, doc.W spoken word). Every number comes from FACTS,
which is re-checked with asserts (sources and arithmetic: script.json fact_notes).
"""
import math

import numpy as np
import skia
from engine import (BigText, Card, Counter, Film, Item, PenMark, Print, clamp, draw_text, ease_in_out, ease_out_back,
                    ease_out_cubic, paint, ramp, text_width, tile_image)

# ------------------------------------------------------------------ facts (see script.json fact_notes)
DEPOSIT = 10_000
SAVE, MORT, CARDR = 0.39, 7.23, 22.36            # % a year: FDIC national savings rate; Freddie Mac 30-yr; Fed G.19 cards
PAID = DEPOSIT * SAVE / 100                      # interest paid to the saver in a year
EARNED = DEPOSIT * MORT / 100                    # interest earned lending the same $10,000 at the mortgage rate
SPREAD = EARNED - PAID
SHARE = PAID / EARNED                            # the saver's share of that interest
NII, NONINT = 202.901, 92.836                    # FDIC QBP Q3 2026, $ billions: net interest income, noninterest income
NII_SHARE = NII / (NII + NONINT)
assert round(PAID) == 39 and round(EARNED) == 723 and round(SPREAD) == 684
assert round(SHARE * 100) == 5 and round(100 - SHARE * 100) == 95
assert round(NII + NONINT, 1) == 295.7 and round(NII_SHARE * 100) == 69

# ------------------------------------------------------------------ palette (channel colours)
GOLD = (245, 197, 66)
GREEN = (46, 204, 113)
RED = (240, 84, 76)
INK = (244, 246, 250)
MUTE = (158, 176, 204)
PANEL = (17, 33, 60)
PANEL2 = (30, 52, 90)
NAVY = (10, 22, 40)
DIM = (2, 3, 8)

FH = 6827.0                                      # world px a vertical frame shows top to bottom at zoom 1
XL, XR = -2300, 2300                             # the two columns
COLW = 3400


# ------------------------------------------------------------------ custom items
class Txt(Item):
    """Clean type in world space: rises into place, optional type-on. y is the baseline."""
    z = 70

    def __init__(self, text, x, y, size, t_in, rgb=INK, font="cond", align="center", track=0.04, type_on=0.0,
                 alpha=1.0, t_out=None, z=None):
        super().__init__(t_in, t_out, z, False)
        self.text, self.x, self.y, self.size, self.rgb, self.font = text, x, y, size, rgb, font
        self.align, self.track, self.type_on, self.alpha = align, track, type_on, alpha

    def bounds(self, res):
        w = text_width(res, self.text, self.size, self.font, self.track)
        x0 = self.x - w / 2 if self.align == "center" else self.x - w if self.align == "right" else self.x
        return skia.Rect.MakeLTRB(x0 - 150, self.y - self.size * 1.3, x0 + w + 150, self.y + self.size * 0.6)

    def draw(self, c, res, t):
        a = ramp(t, self.t_in, 0.22) * self.fade(t) * self.alpha
        if a <= 0:
            return
        reveal = len(self.text) * ramp(t, self.t_in, self.type_on) + 0.999 if self.type_on > 0 else None
        y = self.y + (1 - ease_out_cubic(ramp(t, self.t_in, 0.35))) * self.size * 0.22
        draw_text(c, res, self.text, self.x + self.size * 0.012, y + self.size * 0.03, self.size, self.font, (0, 0, 0), 0.5 * a,
                  self.track, self.align, reveal)
        draw_text(c, res, self.text, self.x, y, self.size, self.font, self.rgb, a, self.track, self.align, reveal)


class Num(Item):
    """A number with decimals that rolls up to its value and pops as it lands. With spin_from, it shows
    question marks from that time until t_in: an open question on screen that the voice then answers."""
    z = 70

    def __init__(self, x, y, size, value, t_in, dur=0.8, decimals=0, prefix="", suffix="", rgb=INK, align="center",
                 spin_from=None, spin_rgb=MUTE, start=0.0, hit=None, t_out=None, sfx=True, track=0.03):
        super().__init__(t_in if spin_from is None else spin_from, t_out, None, sfx)
        self.x, self.y, self.size, self.value, self.t_land, self.dur = x, y, size, value, t_in, dur
        self.decimals, self.prefix, self.suffix, self.rgb, self.align = decimals, prefix, suffix, rgb, align
        self.spin_rgb, self.start, self.hit, self.track = spin_rgb, start, hit, track

    def text(self, v):
        return f"{self.prefix}{v:,.{self.decimals}f}{self.suffix}"

    def bounds(self, res):
        w = text_width(res, self.text(self.value), self.size, "cond", self.track) * 1.3
        x0 = self.x - w / 2 if self.align == "center" else self.x - w if self.align == "right" else self.x
        return skia.Rect.MakeLTRB(x0 - 200, self.y - self.size * 1.4, x0 + w + 200, self.y + self.size * 0.6)

    def cues(self):
        out = [("ticks", self.t_land, 0.55, {})] if self.dur >= 0.4 else []
        if self.hit:
            out.append(("impact", self.t_land, self.hit, {}))
        return out

    def draw(self, c, res, t):
        a = ramp(t, self.t_in, 0.25) * self.fade(t)
        if a <= 0:
            return
        if t < self.t_land:                                # still unknown: question marks that breathe (never a wrong number)
            txt = "".join("?" if ch.isdigit() else ch for ch in self.text(self.value))
            k = 0.5 + 0.5 * math.sin(t * 5.0)
            rgb = tuple(int(m + (g - m) * k) for m, g in zip(self.spin_rgb, GOLD))
            s = 1.0 + 0.03 * k
        else:
            u = ease_out_cubic(ramp(t, self.t_land, self.dur))
            txt = self.text(self.start + (self.value - self.start) * u)
            rgb = self.rgb
            s = 1 + 0.14 * (1 - ease_out_cubic(ramp(t, self.t_land, 0.45))) if self.t_land > 0 else 1.0
        w = text_width(res, txt, self.size, "cond", self.track)
        cx = self.x if self.align == "center" else self.x - w / 2 if self.align == "right" else self.x + w / 2
        cy = self.y - self.size * 0.35
        c.save(); c.translate(cx, cy); c.scale(s, s); c.translate(-cx, -cy)
        draw_text(c, res, txt, cx + self.size * 0.012, self.y + self.size * 0.03, self.size, "cond", (0, 0, 0), 0.5 * a, self.track, "center")
        draw_text(c, res, txt, cx, self.y, self.size, "cond", rgb, a, self.track, "center")
        c.restore()


class Cash(Counter):
    """The engine's Counter (whole numbers, ticks) with a clean face for the night look: no distress,
    a soft shadow and a small pop when the roll starts."""

    def draw(self, c, res, t):
        a = ramp(t, self.t_in, 0.25) * self.fade(t)
        if a <= 0:
            return
        u = ease_out_cubic(ramp(t, self.t_in, self.dur))
        txt = f"{self.prefix}{int(round(self.start + (self.value - self.start) * u)):,}{self.suffix}"
        s = 1 + 0.12 * (1 - ease_out_cubic(ramp(t, self.t_in, 0.45))) if self.t_in > 0 else 1.0
        cy = self.y - self.size * 0.35
        c.save(); c.translate(self.x, cy); c.scale(s, s); c.translate(-self.x, -cy)
        draw_text(c, res, txt, self.x + self.size * 0.012, self.y + self.size * 0.03, self.size, self.font, (0, 0, 0), 0.5 * a, 0.03, "center")
        draw_text(c, res, txt, self.x, self.y, self.size, self.font, self.rgb, a, 0.03, "center")
        c.restore()


class Flow(Item):
    """CHART 1 building block, the money-flow diagram: money moving along a path. The stream draws on behind
    an arrowhead, then coins keep travelling along it. Its WIDTH is the amount (a $723 stream is drawn
    about 18 times as thick as a $39 one), so the diagram is a small Sankey that builds with the voice."""
    z = 30

    def __init__(self, pts, t_in, dur=0.7, width=60, rgb=GREEN, coin_rgb=None, t_out=None, bend=0.0, speed=1100,
                 head=None, sfx=True, sound="whoosh", gain=0.35):
        super().__init__(t_in, t_out, None, sfx)
        self.dur, self.wd, self.rgb, self.speed, self.sound, self.gain = dur, width, rgb, speed, sound, gain
        self.coin_rgb = coin_rgb or tuple(min(255, int(v * 0.45 + 255 * 0.55)) for v in rgb)
        self.head = head if head is not None else max(110.0, width * 0.95)
        p = skia.Path(); p.moveTo(*pts[0])
        if len(pts) == 2 and bend:
            (x0, y0), (x1, y1) = pts
            d = math.hypot(x1 - x0, y1 - y0); nx, ny = -(y1 - y0) / d, (x1 - x0) / d
            p.quadTo((x0 + x1) / 2 + nx * d * bend, (y0 + y1) / 2 + ny * d * bend, x1, y1)
        else:
            for i in range(1, len(pts) - 1):
                p.arcTo(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], 260)
            p.lineTo(*pts[-1])
        self.p = p
        self.pm = skia.PathMeasure(p, False)
        self.len = self.pm.getLength()
        self.box = p.getBounds().makeOutset(width + 200, width + 200)

    def bounds(self, res):
        return self.box

    def cues(self):
        return [(self.sound, self.t_in, self.gain, {})]

    def draw(self, c, res, t):
        u = ease_in_out(ramp(t, self.t_in, self.dur)); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        tip = self.len * u
        body = skia.Path()
        self.pm.getSegment(0, max(1.0, tip - self.head * 0.55), body, True)
        c.drawPath(body, paint(self.rgb, 0.16 * a, stroke=self.wd * 1.9 + 30, blur=self.wd * 0.5 + 14))     # soft glow
        bp = paint(self.rgb, 0.95 * a, stroke=self.wd); bp.setStrokeCap(skia.Paint.kButt_Cap)
        c.drawPath(body, bp)
        gap = max(self.wd * 2.2, 240.0)                                                             # coins on the move
        d = ((t - self.t_in) * self.speed) % gap
        r = max(self.wd * 0.2, 20.0) if self.wd >= 60 else max(self.wd * 1.3, 24.0)
        while d < tip - self.head * 0.8:
            pos = self.pm.getPosTan(d)
            if pos:
                edge = clamp(min(d, tip - self.head * 0.8 - d) / 120.0)
                c.drawCircle(pos[0].x(), pos[0].y(), r, paint(self.coin_rgb, 0.95 * a * edge))
            d += gap
        pos = self.pm.getPosTan(clamp(tip, 0.5, self.len))                                          # arrowhead rides the tip
        if pos:
            (px, py), (tx, ty) = (pos[0].x(), pos[0].y()), (pos[1].x(), pos[1].y())
            h = self.head
            bx, by = px - tx * h * 0.75, py - ty * h * 0.75
            tri = skia.Path(); tri.moveTo(px + tx * h * 0.25, py + ty * h * 0.25)
            tri.lineTo(bx - ty * h * 0.62, by + tx * h * 0.62); tri.lineTo(bx + ty * h * 0.62, by - tx * h * 0.62); tri.close()
            c.drawPath(tri, paint(self.rgb, a))


class Bars(Item):
    """CHART 2, the bar comparison: columns that grow from one baseline, each on its own spoken cue, with
    the rate riding on top of its bar and counting up. One scale for all three, so the 0.39% bar is a sliver."""
    z = 20

    def __init__(self, x, base_y, bars, px_per_pt=150.0, bar_w=720, pitch=1150, t_in=0.0, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.base, self.bars, self.k, self.bw, self.pitch = x, base_y, bars, px_per_pt, bar_w, pitch
        self.xs = [x + (i - (len(bars) - 1) / 2) * pitch for i in range(len(bars))]
        self.top = base_y - max(b["value"] for b in bars) * px_per_pt

    def bar_x(self, i):
        return self.xs[i]

    def bar_top(self, i):
        return self.base - self.bars[i]["value"] * self.k

    def bounds(self, res):
        half = self.pitch * len(self.bars) / 2 + 200
        return skia.Rect.MakeLTRB(self.x - half, self.top - 900, self.x + half, self.base + 900)

    def cues(self):
        return [("whoosh" if b.get("dur", 0.6) >= 0.9 else "pop", b["t"], 0.5, {}) for b in self.bars] + \
               [("ticks", b["t"], 0.5, {}) for b in self.bars if b.get("dur", 0.6) >= 0.9]

    def draw(self, c, res, t):
        a = ramp(t, self.t_in, 0.3) * self.fade(t)
        if a <= 0:
            return
        half = self.pitch * len(self.bars) / 2
        wipe = ease_out_cubic(ramp(t, self.t_in, 0.5))
        c.drawLine(self.x - half, self.base, self.x - half + 2 * half * wipe, self.base, paint(MUTE, 0.8 * a, stroke=14))
        for i, b in enumerate(self.bars):
            x = self.xs[i]
            la = a * ramp(t, b.get("t_label", self.t_in + 0.1 * i), 0.3)
            draw_text(c, res, b["label"], x, self.base + 300, 240, "cond", INK, la, 0.04, "center")
            draw_text(c, res, b["sub"], x, self.base + 520, 165, "cond", b.get("sub_rgb", MUTE), la, 0.06, "center")
            u = ease_out_cubic(ramp(t, b["t"], b.get("dur", 0.6)))
            if u <= 0:
                continue
            h = max(10.0, b["value"] * self.k * u)
            rect = skia.Rect.MakeLTRB(x - self.bw / 2, self.base - h, x + self.bw / 2, self.base - 7)
            c.drawRect(rect.makeOutset(40, 40), paint(b["rgb"], 0.14 * a, blur=60))
            g = skia.GradientShader.MakeLinear([skia.Point(0, self.base - h), skia.Point(0, self.base)],
                                               [skia.Color(*b["rgb"], int(255 * a)), skia.Color(*[int(v * 0.62) for v in b["rgb"]], int(255 * a))])
            bp = skia.Paint(AntiAlias=True); bp.setShader(g)
            r = min(26.0, h / 2)
            c.drawRRect(skia.RRect.MakeRectXY(rect, r, r), bp)
            txt = f"{b['value'] * u:.2f}%"
            vs = b.get("vsize", 400)
            draw_text(c, res, txt, x + vs * 0.012, self.base - h - 90 + vs * 0.03, vs, "cond", (0, 0, 0), 0.5 * a, 0.03, "center")
            draw_text(c, res, txt, x, self.base - h - 90, vs, "cond", b.get("vrgb", b["rgb"]), a * ramp(t, b["t"], 0.2), 0.03, "center")


class SplitBar(Item):
    """One dollar as a bar: a thin slice lights up for the saver, then the rest fills for the bank."""
    z = 20

    def __init__(self, x, y, w, h, frac, t_in, t_slice, t_rest, rest_dur=0.7, t_out=None):
        super().__init__(t_in, t_out, None, True)
        self.x, self.y, self.w, self.h, self.frac = x, y, w, h, frac
        self.t_slice, self.t_rest, self.rest_dur = t_slice, t_rest, rest_dur

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w / 2 - 200, self.y - self.h - 300, self.x + self.w / 2 + 200, self.y + self.h + 300)

    def cues(self):
        return [("pop", self.t_slice, 0.7, {}), ("whoosh", self.t_rest, 0.35, {})]

    def slice_x(self):
        return self.x - self.w / 2 + self.w * self.frac / 2

    def draw(self, c, res, t):
        a = ramp(t, self.t_in, 0.25) * self.fade(t)
        if a <= 0:
            return
        x0, y0 = self.x - self.w / 2, self.y - self.h / 2
        wipe = ease_out_cubic(ramp(t, self.t_in, 0.5))
        c.save(); c.clipRect(skia.Rect.MakeXYWH(x0 - 20, y0 - 200, (self.w + 40) * wipe, self.h + 400))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x0, y0, self.w, self.h), 30, 30), paint(PANEL2, a))
        c.restore()
        sw = self.w * self.frac
        ur = ease_in_out(ramp(t, self.t_rest, self.rest_dur))
        if ur > 0:
            rest = skia.Rect.MakeLTRB(x0 + sw + 26, y0, x0 + sw + 26 + (self.w - sw - 26) * ur, y0 + self.h)
            c.drawRect(rest.makeOutset(30, 30), paint(GREEN, 0.14 * a, blur=50))
            c.drawRRect(skia.RRect.MakeRectXY(rest, 22, 22), paint(GREEN, a))
        us = ease_out_back(ramp(t, self.t_slice, 0.4), 1.6)
        if us > 0:
            lift = 70 * us
            sl = skia.Rect.MakeXYWH(x0, y0 - lift, sw, self.h + lift)
            c.drawRect(sl.makeOutset(40, 40), paint(INK, 0.22 * a, blur=45))
            c.drawRRect(skia.RRect.MakeRectXY(sl, 18, 18), paint(INK, a * clamp(us)))


class Donut(Item):
    """A ring that sweeps on to a share of the whole (net interest income as a share of bank revenue)."""
    z = 20

    def __init__(self, x, y, r, width, frac, t_in, t_arc, dur=1.0, rgb=GOLD, rest=PANEL2, t_out=None):
        super().__init__(t_in, t_out, None, True)
        self.x, self.y, self.r, self.wd, self.frac, self.t_arc, self.dur, self.rgb, self.rest = x, y, r, width, frac, t_arc, dur, rgb, rest

    def bounds(self, res):
        R = self.r + self.wd + 200
        return skia.Rect.MakeLTRB(self.x - R, self.y - R, self.x + R, self.y + R)

    def cues(self):
        return [("whoosh", self.t_arc, 0.4, {})]

    def draw(self, c, res, t):
        a = ramp(t, self.t_in, 0.3) * self.fade(t)
        if a <= 0:
            return
        oval = skia.Rect.MakeLTRB(self.x - self.r, self.y - self.r, self.x + self.r, self.y + self.r)
        tp = paint(self.rest, a, stroke=self.wd); tp.setStrokeCap(skia.Paint.kButt_Cap)
        c.drawArc(oval, -90, 360 * ease_out_cubic(ramp(t, self.t_in, 0.6)), False, tp)
        u = ease_in_out(ramp(t, self.t_arc, self.dur))
        if u > 0:
            sweep = 360 * self.frac * u
            gp = paint(self.rgb, 0.2 * a, stroke=self.wd * 1.5, blur=50); gp.setStrokeCap(skia.Paint.kButt_Cap)
            c.drawArc(oval, -90, sweep, False, gp)
            ap = paint(self.rgb, a, stroke=self.wd); ap.setStrokeCap(skia.Paint.kButt_Cap)
            c.drawArc(oval, -90, sweep, False, ap)


class Shade(Item):
    """Old clusters dim while the camera is elsewhere (so nothing bright sits under the captions), then
    come back for the final pull-back. A soft dark sheet over one region of the board."""
    z = 90

    def __init__(self, x0, y0, x1, y1, t_in, t_out, strength=0.86):
        super().__init__(t_in, t_out, None, False)
        self.rect, self.strength = skia.Rect.MakeLTRB(x0, y0, x1, y1), strength

    def bounds(self, res):
        return self.rect.makeOutset(400, 400)

    def draw(self, c, res, t):
        a = ease_in_out(ramp(t, self.t_in, 0.6)) * self.fade(t)
        if a > 0:
            c.drawRect(self.rect, paint(DIM, self.strength * a, blur=110))


class CaptionBand(Item):
    """Keeps the caption band clean. Everything below 70% of the frame height is covered with the plain
    board again (the same world-anchored tiles, so it is the board, not a patch), with a short soft edge
    above it. Whatever old cluster the camera leaves below the hero can never sit behind the captions.
    Drawn before the spotlight, so the band is lit exactly like the rest of the board."""
    z = 95

    def __init__(self, board, top=0.70, soft=0.025):
        super().__init__(-1, None, None, False)
        self.board, self.top, self.soft = board, top, soft

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, H = size.width(), size.height()
        y0, y1 = H * (self.top - self.soft), H * self.top
        m = c.getTotalMatrix()
        c.save(); c.resetMatrix()
        band = skia.Rect.MakeLTRB(0, y0, W, H)
        c.saveLayer(band, None)
        c.setMatrix(m)
        tile_image(c, res.image(self.board.texture, 1024), res.view, self.board.tile, clip=False)
        c.resetMatrix()
        g = skia.GradientShader.MakeLinear([skia.Point(0, y0), skia.Point(0, y1)], [skia.Color(0, 0, 0, 0), skia.Color(0, 0, 0, 255)])
        mp = skia.Paint(); mp.setShader(g); mp.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(band, mp)
        c.restore(); c.restore()


# ------------------------------------------------------------------ the film
def build_film(doc):
    L, E, W = doc.L, doc.E, doc.W
    film = Film(doc.duration, fps=30, look="night")
    film.look["grain"] = 0.016
    add, cue = film.add, film.cue
    add(CaptionBand(film.board))                  # nothing from the board ever sits behind the captions
    END = film.duration

    def look(t, x, y, zoom, rot=0.0, radius=None, strength=0.5, light=None, at=0.38):
        """Camera + spotlight for a vertical Short: the hero centre (x, y) sits 38% down the frame."""
        film.cam(t, x, y + (0.5 - at) * FH / zoom, zoom, rot)
        lx, ly = light or (x, y)
        film.focus(t, lx, ly, radius or 2300 / zoom, strength)

    # ============================================================ 1-2  HOOK (frame 0: question, photo, $39 vs ?)
    add(BigText("HOW DO BANKS", XL, -2080, 690, -2.0, rgb=INK, grunge=False, sfx=False))
    add(BigText("MAKE MONEY?", XL, -1390, 690, -2.0, rgb=GOLD, grunge=False, sfx=False))
    add(Print("P01", XL, -165, 3300, rot=-0.8, t_in=-1.0, pin=False, border=0.02, sfx=False))
    add(Txt("ON $10,000 IN SAVINGS, IN ONE YEAR", XL, 1230, 240, -1.0))
    xa, xb = XL - 960, XL + 770
    add(Txt("YOU GET", xa, 1610, 215, -1.0, rgb=MUTE, track=0.07))
    add(Txt("THE BANK CAN EARN", xb, 1610, 215, -1.0, rgb=MUTE, track=0.07))
    add(Cash(xa, 2460, 900, round(PAID), -1.0, prefix="$", sfx=False))
    t723 = W(2, "seven") - 0.05
    add(Num(xb, 2460, 900, round(EARNED), t723, dur=0.5, prefix="$", rgb=GREEN, spin_from=-1.0, spin_rgb=(126, 150, 140), hit=0.5, start=round(EARNED) - 60))
    add(Txt("AVERAGE U.S. SAVINGS RATE 0.39%  ·  FDIC, NOV 16, 2026", XL, 2760, 150, -1.0, rgb=MUTE, track=0.06))
    add(PenMark("underline", XL, -1290, 3250, 36, t_in=0.08, dur=0.55, width=26, seed=2, rgb=GOLD))
    add(PenMark("underline", xa, 2560, 1150, 50, t_in=W(1, "thirty") - 0.1, dur=0.4, width=30, seed=3, rgb=RED))
    add(PenMark("underline", XL - 905, 1290, 640, 30, t_in=W(1, "ten") - 0.1, dur=0.35, width=20, seed=5, rgb=GOLD))
    add(PenMark("ellipse", xb, 2190, 1900, 820, t_in=t723 + 0.45, dur=0.55, width=24, seed=8, rot=-2, rgb=GOLD))
    cue("boom", t723, 0.42)
    add(Flow([(XL, 2960), (XL, 3610)], W(2, "Here's") - 0.05, dur=0.5, width=54, rgb=GOLD, gain=0.3))

    look(0.0, XL, 80, 0.78, -0.5, radius=4200, strength=0.35, at=0.355)
    look(W(1, "pays") - 0.1, XL, 200, 0.80, -0.3, radius=4000, strength=0.4, at=0.355)
    look(W(1, "thirty") + 0.45, XL + 110, 1930, 0.9, 0.2, radius=2800)
    look(E(1) + 0.1, XL + 130, 1960, 0.92, 0.3, radius=2800)
    look(t723 + 0.3, XL + 200, 2000, 0.95, 0.5, radius=2700)
    look(W(2, "lending") + 0.5, XL + 210, 2050, 0.97, 0.3, radius=2700)

    # ============================================================ 3-6  CHART 1: the money-flow diagram
    Y1, Y2, Y3 = 4250, 7050, 9850                 # the three steps: you, the bank, a borrower
    G1, G2 = Y1 + 550, Y2 + 750                   # tops of the two gaps between the cards (each 1500 tall)
    XD, XU = XL - 1350, XL + 1350                 # money goes down the left side, interest comes back up the right
    card = dict(rgb=PANEL, text_rgb=INK, accent=GOLD, title_size=240, body_size=200)
    t_you = W(2, "Here's") + 0.3
    add(Card(XL, Y1, COLW, 1100, t_you, title="1  YOU DEPOSIT", lines=["$10,000 in savings"], **card))
    add(Print("P02", XL + 1130, Y1, 800, rot=3.0, t_in=W(3, "deposit") - 0.1, pin=False, border=0.03, z=14))
    add(Flow([(XD, G1), (XD, G1 + 1500)], W(3, "deposit") + 0.25, dur=0.6, width=120, rgb=INK, coin_rgb=GOLD))
    add(Txt("$10,000", XD + 170, G1 + 470, 330, W(3, "deposit") + 0.45, align="left"))
    add(Card(XL, Y2, COLW, 1500, W(3, "bank") - 0.15, title="2  THE BANK", lines=[], **card))
    add(Flow([(XU, G1 + 1500), (XU, G1)], W(3, "pays") - 0.05, dur=0.6, width=16, rgb=INK, gain=0.2, sound="slide"))
    add(Num(XL, G1 + 1160, 600, SAVE, W(3, "zero") - 0.05, dur=0.7, decimals=2, suffix="%"))
    add(Cash(XU - 480, G1 + 470, 330, round(PAID), W(3, "zero") + 0.7, dur=0.5, prefix="$", sfx=False))
    add(Txt("A YEAR", XU - 130, G1 + 660, 170, W(3, "zero") + 0.9, align="right", track=0.08))
    add(Txt("FDIC  ·  NOV 16, 2026", XL, G1 + 1400, 185, W(3, "zero") + 0.3, rgb=MUTE, track=0.06))

    add(Txt("lends it out", XL - 1428, Y2 + 70, 210, W(4, "lends") - 0.05, font="labelm", align="left", track=0.0, rgb=MUTE))
    add(Flow([(XD, G2), (XD, G2 + 1500)], W(4, "lends") + 0.1, dur=0.7, width=120, rgb=INK, coin_rgb=GOLD))
    add(Txt("$10,000", XD + 170, G2 + 470, 330, W(4, "money") + 0.2, align="left"))
    add(Card(XL, Y3, COLW, 1100, W(4, "out") + 0.1, title="3  A BORROWER", lines=["30-year mortgage"], **card))
    add(Print("P03", XL + 1090, Y3, 1000, rot=-2.5, t_in=W(4, "mortgage") - 0.1, pin=False, border=0.03, z=14))
    add(Num(XL, G2 + 1160, 600, MORT, W(4, "seven") - 0.05, dur=0.8, decimals=2, suffix="%", rgb=GREEN))
    add(Txt("FREDDIE MAC  ·  DEC 10, 2026", XL, G2 + 1400, 185, W(4, "seven") + 0.3, rgb=MUTE, track=0.06))

    t_int = W(5, "seven") - 0.1
    add(Flow([(XU, G2 + 1500), (XU, G2)], t_int, dur=0.9, width=300, rgb=GREEN, gain=0.5, speed=1300))
    add(Cash(XU - 620, G2 + 470, 330, round(EARNED), t_int + 0.15, dur=0.8, prefix="$", rgb=GREEN))
    add(Txt("A YEAR", XU - 250, G2 + 660, 170, t_int + 0.6, rgb=GREEN, align="right", track=0.08))

    t_spread = W(6, "six") - 0.05
    XS = XL + 760
    add(Cash(XS, Y2 + 190, 600, round(SPREAD), t_spread, dur=0.9, prefix="$", rgb=GOLD))
    add(Txt("$723  −  $39", XS, Y2 + 545, 200, L(6) + 0.1, rgb=MUTE, track=0.05))
    add(PenMark("ellipse", XS, Y2 - 10, 1650, 600, t_in=W(6, "spread") - 0.15, dur=0.5, width=22, seed=11, rot=-2, rgb=GOLD))
    add(BigText("THE SPREAD", XS, Y2 - 435, 200, W(6, "spread") - 0.1, rgb=NAVY, track=0.1, type_on=0.3, grunge=False, shadow=False,
                bar=GOLD, bar_h=0.92))
    cue("impact", t_spread, 0.4)
    t_back = E(11) + 0.15                                                      # when the shades lift for the pull-back
    add(Shade(XL - 2100, -3000, XL + 2100, 3050, L(3) + 0.3, t_back, 0.75))

    look(L(3) + 0.3, XL, Y1 + 200, 0.92, -0.3, radius=2500)                    # 3 YOU card
    look(W(3, "pays") + 0.3, XL, G1 + 500, 0.9, 0.0, radius=2600)
    look(E(3) + 0.1, XL, G1 + 800, 0.88, 0.3, radius=2700)                     # the rate between you and the bank
    look(W(4, "lends") + 0.5, XL, Y2 + 300, 0.86, 0.2, radius=2700)            # 4 the bank, money heading down
    look(W(4, "mortgage") + 0.3, XL, G2 + 850, 0.86, -0.2, radius=2800)
    look(E(4) + 0.1, XL, G2 + 1000, 0.88, -0.4, radius=2700)                   # the borrower + 7.23%
    look(t_int + 0.5, XL + 230, G2 + 550, 0.95, -0.2, radius=2500)             # 5 interest stream climbs
    look(E(5) + 0.1, XL + 230, G2 + 350, 0.93, 0.2, radius=2500)
    look(t_spread + 0.35, XL + 330, Y2 + 50, 1.0, 0.4, radius=2300)            # 6 what stays in the bank
    look(W(6, "spread") + 0.55, XL, Y2, 0.615, 0.0, radius=5400, strength=0.4, at=0.37)  # pull back: the whole diagram
    look(E(6) + 0.15, XL + 60, Y2 + 10, 0.605, -0.2, radius=5400, strength=0.4, at=0.37)

    # ============================================================ 7  CHART 2: the bars
    BASE = 9950
    t_card = W(7, "Twenty") - 0.15
    add(Flow([(XL + 1700, Y2 + 350), (XR - 1730, BASE - 560)], L(7) - 0.25, dur=0.55, width=26, rgb=GOLD, bend=-0.22, gain=0.3))
    bars = add(Bars(XR, BASE, [
        dict(label="SAVINGS", sub="PAYS YOU", value=SAVE, rgb=INK, t=L(7) - 0.05, dur=0.4, vsize=330),
        dict(label="MORTGAGE", sub="CHARGES", value=MORT, rgb=GREEN, t=L(7) + 0.2, dur=0.5, vsize=330),
        dict(label="CREDIT CARD", sub="CHARGES", value=CARDR, rgb=GREEN, t=t_card, dur=1.1, vsize=420, t_label=W(7, "credit") - 0.1),
    ], t_in=L(7) - 0.2))
    add(Print("P04", XR - 560, 7230, 1750, rot=-3.0, t_in=W(7, "credit") + 0.05, pin=False, border=0.025))
    add(Txt("FDIC NOV 16  ·  FREDDIE MAC DEC 10  ·  FED G.19, Q3 2026", XR, BASE + 770, 150, L(7) + 0.4, rgb=MUTE, track=0.04))
    film.shake(t_card + 1.0, 9, 0.3)
    cue("impact", t_card + 1.0, 0.35)

    look(L(7) + 0.4, XR + 80, BASE - 850, 0.88, 0.3, radius=2700)              # the sliver and the mortgage bar
    look(t_card + 0.15, XR + 100, BASE - 1050, 0.86, 0.2, radius=2900)
    look(t_card + 0.95, XR + 150, BASE - 2300, 0.82, -0.3, radius=3300)        # ride the card bar up
    look(E(7) + 0.25, XR + 120, BASE - 1750, 0.76, 0.0, radius=3600, strength=0.42, at=0.365)  # all three, one scale

    # ============================================================ 8  five cents of every dollar
    SY = 4860
    add(Txt("OF EVERY $1 YOUR MONEY EARNS", XR, SY - 420, 230, L(8) + 0.1, rgb=MUTE, track=0.06))
    split = add(SplitBar(XR, SY, COLW, 400, SHARE, L(8) + 0.1, W(8, "five") - 0.1, W(8, "every") - 0.05))
    x5 = XR - COLW / 2
    add(Num(x5, SY + 800, 560, round(SHARE * 100), W(8, "five") - 0.05, dur=0.3, suffix="¢", align="left"))
    add(Txt("YOU", x5 + 520, SY + 800, 250, W(8, "five") + 0.15, align="left", rgb=INK))
    add(Num(XR + COLW / 2 - 1020, SY + 800, 560, round(100 - SHARE * 100), W(8, "every") + 0.1, dur=0.6, suffix="¢", align="right", rgb=GREEN, start=40))
    add(Txt("THE BANK", XR + COLW / 2, SY + 800, 250, W(8, "every") + 0.35, align="right", rgb=GREEN))
    add(PenMark("ellipse", x5 + 95, SY - 30, 560, 780, t_in=W(8, "five") + 0.25, dur=0.45, width=20, seed=14, rot=4, rgb=RED))

    add(Shade(XR - 2000, SY + 1050, XR + 2100, BASE + 1100, L(8) + 0.25, t_back))                # the bars step back

    look(L(8) + 0.55, XR + 170, SY + 150, 0.9, 0.2, radius=2500)
    look(W(8, "five") + 0.35, XR + 120, SY + 200, 0.92, 0.4, radius=2300, light=(XR - 900, SY + 200))   # the thin slice
    look(W(8, "every") + 0.6, XR + 180, SY + 170, 0.92, 0.0, radius=2500)
    look(E(8) + 0.1, XR + 170, SY + 150, 0.9, -0.2, radius=2500)

    # ============================================================ 9  69% of revenue
    DY = 2700
    add(Txt("U.S. BANK REVENUE", XR, DY - 1270, 230, L(9) + 0.1, rgb=MUTE, track=0.07))
    add(Donut(XR, DY, 900, 250, NII_SHARE, L(9) + 0.1, W(9, "sixty") - 0.15, dur=1.0))
    add(Cash(XR + 30, DY + 190, 640, round(NII_SHARE * 100), W(9, "sixty") - 0.1, dur=1.0, suffix="%", rgb=GOLD))
    add(Txt("THE GAP", XR, DY + 430, 190, W(9, "sixty") + 0.5, rgb=INK, track=0.1))
    add(Txt("NET INTEREST INCOME  ·  FDIC, Q3 2026", XR, DY + 1330, 170, W(9, "sixty") + 0.3, rgb=MUTE, track=0.06))
    cue("impact", W(9, "sixty") + 0.85, 0.3)

    add(Shade(XR - 2000, SY - 700, XR + 2100, SY + 1050, L(9) + 0.25, t_back))

    look(L(9) + 0.6, XR, DY + 50, 0.88, -0.2, radius=2600)
    look(W(9, "sixty") + 0.6, XR, DY + 60, 0.97, 0.2, radius=2400)
    look(E(9) + 0.1, XR, DY + 60, 1.0, 0.3, radius=2400)

    # ============================================================ 10  not all profit
    CY = 560
    add(Txt("THE $684 SPREAD", XR, CY - 830, 420, L(10) + 0.05, rgb=GOLD, track=0.06))
    add(PenMark("underline", XR, CY - 740, 2300, 40, t_in=W(10, "profit") - 0.1, dur=0.4, width=22, seed=19, rgb=GOLD))
    add(Txt("ALSO PAYS FOR", XR, CY - 500, 240, W(10, "Banks") - 0.05, rgb=INK, track=0.08))
    for k, (label, word) in enumerate((("STAFF", "staff"), ("BRANCHES", "branches"), ("BAD LOANS", "bad"))):
        x = XR + (k - 1) * 1150
        tk = W(10, word) - 0.1
        add(Card(x, CY, 1080, 600, tk, rgb=PANEL, accent=GOLD, radius=30))
        add(Txt(label, x + 20, CY + 85, 250, tk + 0.08, rgb=INK))
    add(Shade(XR - 2000, DY - 1550, XR + 2100, SY - 700, L(10) + 0.25, t_back))

    look(L(10) + 0.6, XR + 150, CY - 250, 0.86, 0.2, radius=2600, at=0.33)
    look(W(10, "bad") + 0.4, XR + 160, CY - 230, 0.88, -0.2, radius=2600, at=0.33)
    look(E(10) + 0.1, XR + 150, CY - 230, 0.89, -0.3, radius=2600, at=0.33)

    # ============================================================ 11  the lesson
    LY = -1650
    add(Card(XR, LY, COLW, 1800, L(11) + 0.05, rgb=PANEL, accent=GOLD))
    add(Txt("SAVINGS RATE", XR - 1420, LY - 560, 210, L(11) + 0.2, rgb=GOLD, align="left", track=0.1))
    add(Txt("U.S. AVERAGE", XR - 1420, LY - 60, 300, L(11) + 0.3, rgb=MUTE, align="left"))
    add(Txt("0.39%", XR + 1500, LY - 60, 460, L(11) + 0.3, align="right"))
    add(Txt("YOURS", XR - 1420, LY + 610, 300, W(11, "Compare") - 0.1, align="left"))
    add(Txt("?.??%", XR + 1500, LY + 610, 560, W(11, "Compare") - 0.1, rgb=GOLD, align="right"))
    add(PenMark("ellipse", XR + 890, LY + 420, 1500, 780, t_in=W(11, "yours") - 0.15, dur=0.45, width=22, seed=17, rot=-3, rgb=GOLD))

    add(Shade(XR - 2000, CY - 1150, XR + 2100, DY - 1550, L(11) + 0.25, t_back))

    look(L(11) + 0.5, XR + 170, LY - 20, 0.88, 0.2, radius=2600, at=0.3)
    look(W(11, "Compare") + 0.35, XR + 170, LY + 60, 0.92, -0.2, radius=2500, at=0.3)
    look(E(11) + 0.1, XR + 170, LY + 60, 0.93, -0.3, radius=2500, at=0.3)

    # ============================================================ 12  the whole board, the light back on $39
    look(E(12) + 0.15, 0, 4590, 0.318, 0.0, radius=11000, strength=0.3, light=(XL + 300, 1600))
    look(END, 0, 4570, 0.31, 0.0, radius=11000, strength=0.3, light=(XL, 1500))

    film.fade_in, film.fade_out = 0.0, 0.25
    return film
