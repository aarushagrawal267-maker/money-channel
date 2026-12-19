"""088 WHY DID THE TATA NANO FAIL? THE RS 1 LAKH CAR.  Vertical Short (1080x1920), charcoal look, Nano yellow accent.
Remake of 064_tata_nano: every number, date and quote comes from pipeline/specs/064_tata_nano.py (re-asserted below;
sources in script.json fact_notes). Nothing was researched again.

One board, one camera, one road. A road snakes down the board, and a little yellow Nano (top-down, drawn in code)
drives along it from the start line to a barrier where the road ends. The story's clusters sit under the road,
row by row; the car parks above each one, a date is painted on the road ahead of it, and the camera follows the
car round every bend:

   START ==A=================================B=========.        row 1   A hook (question, 203,000+, showroom photo)
         |                                    |        |                B launch (price tag swings down: RS 1 LAKH)
         .======D=================C===========|=======.        row 2   C map (Singur -> Sanand)  D plant column
         |   (the capacity column)   (the map)          |               (250,000 built for, 74,527 peak)
         .======EF================G=====================.      row 3   EF the label (stamp, typeset quote)  G AFFORDABLE / CHEAP
                                                        |
               I (lesson)    ||BARRIER<====H============.      row 4   H sales fall to 1,852; LAST BUILT, DEC 2018
                                                                        I the lesson (past the barrier)

The car drives on the left (India): its lane is on the left of its direction of travel. The last shot pulls back to
the whole road with the question over it (the Short loops into line 1).

World units are 4K px at zoom 1; a vertical frame at zoom z shows 3840/z x 6827/z. kit.Cam keeps heroes in the top
70 % / left 88 %; kit.CaptionBand keeps the caption band clean. Times come from the voice (kit.Timing).

Items written here (not in the kit): Road (the snaking road; s_at() / at() give positions along it), Car (the
top-down Nano that drives to keyed positions along the road), RoadPaint (a date painted on the asphalt), StartLine,
Barrier (a striped barrier that slams across the road's end), PriceTag (a shipping tag that drops on a string and
swings to rest), CapColumn (a capacity column: dashed outline, then a fill that rises and stalls), SalesBar (a bar
that shrinks to a sliver and leaves a dashed ghost), MapLabel and Veil (copied from 084), typeset() / swipe() (084).
"""
import math
import pathlib
import sys

import numpy as np
import skia

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "_kit"))    # films/_kit
import kit                                                                       # noqa: E402
from kit import GREEN, NAVY, RED, Cam, CaptionBand, Flow, Num, Tag, Timing, Txt, end_card, fit, put, shade_of  # noqa: E402
from engine import (GeoMap, Film, Item, PaperDoc, PenMark, Print, Route, Stamp, XMarker, clamp, draw_pin,  # noqa: E402
                    draw_text, ease_in_out, ease_out_back, ease_out_cubic, paint, ramp, text_width, tile_image)

# ------------------------------------------------------------------ facts: pipeline/specs/064_tata_nano.py
PRICE_INR, UNVEIL_YEAR = 100_000, 2008            # The Tribune, Jan 11, 2008 (Auto Expo unveiling, Jan 10, 2008)
BOOKINGS = 203_000                                # Tata Motors, May 4, 2009: "over 2.03 lakh fully paid bookings"
SINGUR_EXIT_YEAR, SANAND_CAPACITY = 2008, 250_000  # Just-auto / Al Jazeera (Oct 3, 2008); Tata Motors (Oct 7, 2008)
PEAK_SALES_FY12, SALES_FY18 = 74_527, 1_852       # Business Today, Apr 11, 2018 (company / SIAM data)
LAST_BUILD, LAST_BUILD_UNITS = "Dec 2018", 82     # PTI via Business Standard, Jan 6, 2020 (none built in 2019)
LAKH = 100_000
assert BOOKINGS > 200_000                         # "over two hundred thousand people booked this car"
assert f"{BOOKINGS / LAKH:.2f}" == "2.03"         # "OVER 2.03 LAKH"
assert PRICE_INR == 1 * LAKH                      # "one lakh rupees" = Rs 100,000
assert SINGUR_EXIT_YEAR == UNVEIL_YEAR            # "that same year"
assert 74_000 < PEAK_SALES_FY12 < 75_000          # "near seventy-five thousand a year"
SHARE = PEAK_SALES_FY12 / SANAND_CAPACITY
assert SHARE < 0.30 and round(SHARE, 3) == 0.298  # "UNDER 30% OF CAPACITY" (the column fills to 29.8 %)
assert SALES_FY18 < 2_000                         # "below two thousand"
assert LAST_BUILD.endswith("2018")                # "December twenty eighteen"
Q_RATAN = ("\u201cIt became termed as a cheapest car by the public and, I am sorry to say, by ourselves\u201d")
#                                                 Ratan Tata, TV interview as reported by OneIndia / Business Standard, Nov 30, 2013

# ------------------------------------------------------------------ the board
LOOK = "charcoal"
YEL = (252, 196, 18)                              # Nano yellow: the one accent
CREAM = (246, 243, 236)
ASPH, EDGE, DASH = (50, 50, 54), (196, 196, 190), (226, 224, 214)
TAG_INK = (34, 28, 14)
STAMP_RED = (214, 46, 38)
XL, XR, CW = -2000, 2000, 3300                    # the two columns of clusters
XRT, XLT, RC = 4250, -4250, 800                   # where the road turns, and its corner radius
RW = 600                                          # road width
LANE = RW * 0.24                                  # the car's lane: left of its direction of travel
RY = [0, 6900, 13900, 21900]                      # the road's four rows (row 3 -> 4 is taller: the quote page)
XS = -3950                                        # the start line
BARRIER_X = 150                                   # the barrier across the road's end (row 4)
XEND = 40
DARKMAP = dict(sheet=(34, 34, 36), water=(22, 24, 28), land=(74, 74, 76), border=(176, 176, 172), relief=0.22,
               neighbor=(44, 44, 47), neighbor_line=(98, 98, 102), dark=(44, 44, 47), dark_line=(98, 98, 102), frame=(120, 120, 118))


# ------------------------------------------------------------------ items written for this film
class Road(Item):
    """The road: one smooth path (straight runs joined by round corners), drawn as asphalt with light edge lines
    and a dashed centre line. at(s) -> (x, y, tx, ty) at arc length s; s_at(x, y) -> arc length nearest a point."""
    z = 5

    def __init__(self, pts, width, radius, t_in=-1.0):
        super().__init__(t_in, None, None, False)
        p = skia.Path(); p.moveTo(*pts[0])
        for a, b in zip(pts[1:-1], pts[2:]):
            p.arcTo(a[0], a[1], b[0], b[1], radius)
        p.lineTo(*pts[-1])
        self.p, self.w = p, width
        self.pm = skia.PathMeasure(p, False)
        self.length = self.pm.getLength()
        self.samples = [(d, *self._pos(d)[:2]) for d in np.arange(0, self.length, 20.0)]

    def _pos(self, s):
        pos, tan = self.pm.getPosTan(clamp(s, 0, self.length - 0.01))
        return pos.x(), pos.y(), tan.x(), tan.y()

    def at(self, s):
        return self._pos(s)

    def s_at(self, x, y):
        return min(self.samples, key=lambda q: (q[1] - x) ** 2 + (q[2] - y) ** 2)[0]

    def bounds(self, res):
        return self.p.getBounds().makeOutset(self.w, self.w)

    def draw(self, c, res, t):
        c.save(); c.translate(24, 40)
        c.drawPath(self.p, paint((0, 0, 0), 0.45, stroke=self.w + 30))
        c.restore()
        c.drawPath(self.p, paint(ASPH, 1.0, stroke=self.w))
        c.drawPath(self.p, paint(EDGE, 0.55, stroke=self.w - 70))
        c.drawPath(self.p, paint(ASPH, 1.0, stroke=self.w - 100))
        dp = paint(DASH, 0.5, stroke=20); dp.setPathEffect(skia.DashPathEffect.Make([120, 100], 0))
        c.drawPath(self.p, dp)


class Car(Item):
    """A top-down Tata Nano (a bubble hatchback drawn in code: an illustration, not a photo) that drives along
    the road. keys = [(t, s)]: at time t it is at arc length s; between two keys with different s it drives
    (ease in, ease out), between equal keys it is parked."""
    z = 40

    def __init__(self, road, keys, length=470, width=250, rgb=YEL, lane=LANE):
        super().__init__(min(k[0] for k in keys) - 5, None, None, False)
        self.road, self.keys, self.L, self.Wd, self.rgb, self.lane = road, sorted(keys), length, width, rgb, lane

    def s(self, t):
        k = self.keys
        if t <= k[0][0]:
            return k[0][1]
        for (t0, s0), (t1, s1) in zip(k, k[1:]):
            if t0 <= t <= t1:
                return s0 + (s1 - s0) * ease_in_out((t - t0) / max(t1 - t0, 1e-6))
        return k[-1][1]

    def pose(self, t):
        x, y, tx, ty = self.road.at(self.s(t))
        return x + ty * self.lane, y - tx * self.lane, math.degrees(math.atan2(ty, tx))

    def draw(self, c, res, t):
        x, y, ang = self.pose(t)
        L, W = self.L, self.Wd
        c.save(); c.translate(x, y); c.rotate(ang)
        body = skia.Rect.MakeXYWH(-L / 2, -W / 2, L, W)
        c.drawRRect(skia.RRect.MakeRectXY(body.makeOffset(14, 22), 110, 100), paint((0, 0, 0), 0.6, blur=16))
        for sx in (-0.3, 0.3):                                                  # tyres peeking out
            for sy in (-1, 1):
                c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(sx * L - 46, sy * (W / 2 - 4) - 22, 92, 44), 14, 14), paint((16, 16, 16), 1.0))
        g = skia.GradientShader.MakeLinear([skia.Point(0, -W / 2), skia.Point(0, W / 2)],
                                           [skia.Color(*shade_of(self.rgb, 0.78)), skia.Color(*self.rgb), skia.Color(*shade_of(self.rgb, 0.78))],
                                           [0.0, 0.5, 1.0])
        bp = skia.Paint(AntiAlias=True); bp.setShader(g)
        c.drawRRect(skia.RRect.MakeRectXY(body, 110, 100), bp)
        win = (26, 30, 36)
        ws = skia.Path(); ws.moveTo(L * 0.16, -W * 0.40); ws.lineTo(L * 0.31, -W * 0.33); ws.lineTo(L * 0.31, W * 0.33)
        ws.lineTo(L * 0.16, W * 0.40); ws.close()
        c.drawPath(ws, paint(win, 0.95))                                        # windscreen
        rw = skia.Path(); rw.moveTo(-L * 0.36, -W * 0.36); rw.lineTo(-L * 0.28, -W * 0.38); rw.lineTo(-L * 0.28, W * 0.38)
        rw.lineTo(-L * 0.36, W * 0.36); rw.close()
        c.drawPath(rw, paint(win, 0.9))                                         # rear window
        roof = skia.Rect.MakeLTRB(-L * 0.25, -W * 0.36, L * 0.13, W * 0.36)
        c.drawRRect(skia.RRect.MakeRectXY(roof, 40, 40), paint(shade_of(self.rgb, 1.08), 0.9))
        c.drawRRect(skia.RRect.MakeRectXY(roof, 40, 40), paint(shade_of(self.rgb, 0.7), 0.5, stroke=6))
        for sy in (-1, 1):
            c.drawOval(skia.Rect.MakeXYWH(L * 0.40, sy * W * 0.30 - 22, 52, 44), paint((255, 252, 236), 0.95))     # headlamps
            c.drawOval(skia.Rect.MakeXYWH(-L * 0.49, sy * W * 0.30 - 18, 30, 36), paint((200, 40, 30), 0.9))     # tail lamps
            c.drawOval(skia.Rect.MakeXYWH(L * 0.13, sy * (W / 2 + 14) - 16, 46, 32), paint(shade_of(self.rgb, 0.8), 1.0))   # mirrors
        c.restore()


class RoadPaint(Item):
    """A date painted on the asphalt (worn road-marking paint), wiped in from the left. (x, y) = centre, baseline."""
    z = 9

    def __init__(self, text, x, y, size, t_in, rgb=YEL, t_out=None):
        super().__init__(t_in, t_out, None, True)
        self.text, self.x, self.y, self.size, self.rgb = text, x, y, size, rgb

    def bounds(self, res):
        w = text_width(res, self.text, self.size, "cond", 0.12) / 2 + 200
        return skia.Rect.MakeLTRB(self.x - w, self.y - self.size * 1.2, self.x + w, self.y + self.size * 0.5)

    def cues(self):
        return [("slide", self.t_in, 0.25, {})]

    def draw(self, c, res, t):
        a = ramp(t, self.t_in, 0.15) * self.fade(t)
        if a <= 0:
            return
        w = text_width(res, self.text, self.size, "cond", 0.12)
        x0 = self.x - w / 2
        c.save()
        c.clipRect(skia.Rect.MakeLTRB(x0 - 50, self.y - self.size * 1.2, x0 - 50 + (w + 100) * ease_out_cubic(ramp(t, self.t_in, 0.45)),
                                      self.y + self.size * 0.5))
        c.saveLayerAlpha(None, 255)
        draw_text(c, res, self.text, self.x, self.y, self.size, "cond", self.rgb, 0.92 * a, 0.12, "center")
        kit._wear(c, res, x0, self.y, w, self.size)
        c.restore(); c.restore()


class StartLine(Item):
    """A chequered start line across the road at (x, y) (a horizontal road)."""
    z = 8

    def __init__(self, x, y, width, t_in=-1.0):
        super().__init__(t_in, None, None, False)
        self.x, self.y, self.w = x, y, width

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 300, self.y - self.w, self.x + 300, self.y + self.w)

    def draw(self, c, res, t):
        n, sq = 8, (self.w - 60) / 8
        for i in range(n):
            for j in range(2):
                rgb = (236, 234, 226) if (i + j) % 2 == 0 else (24, 24, 26)
                c.drawRect(skia.Rect.MakeXYWH(self.x + j * sq, self.y - (self.w - 60) / 2 + i * sq, sq, sq), paint(rgb, 0.95))


class Barrier(Item):
    """A striped red-and-white barrier slammed across the road's end (a horizontal road): (x, y) = its centre."""
    z = 45

    def __init__(self, x, y, span, t_in, thick=170):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.span, self.thick = x, y, span, thick

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 600, self.y - self.span, self.x + 600, self.y + self.span)

    def cues(self):
        return [("impact", self.t_in + 0.12, 0.5, {}), ("stamp", self.t_in + 0.1, 0.4, {})]

    def shakes(self):
        return [(self.t_in + 0.12, 12, 0.3)]

    def draw(self, c, res, t):
        u = ramp(t, self.t_in, 0.14)
        if u <= 0:
            return
        a = min(1.0, u * 3) * self.fade(t)
        s = 1.6 - 0.6 * ease_out_cubic(u)
        c.save(); c.translate(self.x, self.y); c.scale(s, s)
        H, T = self.span, self.thick
        r = skia.Rect.MakeXYWH(-T / 2, -H / 2, T, H)
        c.drawRect(r.makeOffset(22, 34), paint((0, 0, 0), 0.6 * a, blur=18))
        c.save(); c.clipRect(r, skia.ClipOp.kIntersect, True)
        c.drawRect(r, paint((246, 244, 238), a))
        k = -H
        while k < H:
            p = skia.Path(); p.moveTo(-T, k); p.lineTo(T, k + 2 * T * 0.7); p.lineTo(T, k + 2 * T * 0.7 + 130); p.lineTo(-T, k + 130); p.close()
            c.drawPath(p, paint((206, 36, 30), a)); k += 260
        c.restore()
        c.drawRect(r, paint((30, 30, 30), 0.8 * a, stroke=10))
        for sy in (-1, 1):                                                       # the two posts
            c.drawCircle(0, sy * (H / 2 + 40), 70, paint((30, 30, 32), a))
            c.drawCircle(0, sy * (H / 2 + 40), 46, paint((206, 36, 30), a))
        c.restore()


class PriceTag(Item):
    """A shipping tag on a string that drops from its pin and swings to rest, landing at t_land.
    (x, y) = the pin; the tag (w x h, top corners cut, a hole near the top) hangs `drop` below it."""
    z = 36

    def __init__(self, x, y, w, h, t_land, lines, drop=380, rgb=YEL, ink=TAG_INK, swing=22.0, fall=0.45, t_text=None, blank="\u20b9?",
                 t_out=None, sfx=True):
        super().__init__(t_land - fall, t_out, None, sfx)
        self.x, self.y, self.w, self.h, self.t_land, self.lines, self.drop = x, y, w, h, t_land, lines, drop
        self.rgb, self.ink, self.swing = rgb, ink, swing
        self.t_text = t_land if t_text is None else t_text                 # the price appears on the tag here
        self.blank = blank

    def bounds(self, res):
        r = self.h + self.drop + 600
        return skia.Rect.MakeLTRB(self.x - r, self.y - 2400, self.x + r, self.y + r)

    def cues(self):
        out = [("whoosh", self.t_in, 0.3, {}), ("pop", self.t_land, 0.6, {})]
        return out + ([("impact", self.t_text, 0.5, {})] if self.t_text > self.t_land + 0.05 else [])

    def angle(self, t):
        if t < self.t_land:
            return -self.swing * 0.8
        dt = t - self.t_land
        a = self.swing * math.exp(-dt / 0.5) * math.sin(2 * math.pi * dt / 0.95 + math.pi * 1.25) * 1.15
        if t > self.t_text > self.t_land + 0.05:                             # a second, smaller kick when the price lands
            d2 = t - self.t_text
            a += self.swing * 0.45 * math.exp(-d2 / 0.45) * math.sin(2 * math.pi * d2 / 0.8)
        return a

    def draw(self, c, res, t):
        a = ramp(t, self.t_in, 0.08) * self.fade(t)
        if a <= 0:
            return
        off = -2200 * (1 - ease_out_cubic(ramp(t, self.t_in, self.t_land - self.t_in)))
        w, h, d = self.w, self.h, self.drop
        c.save(); c.translate(self.x, self.y + off)
        c.save(); c.rotate(self.angle(t))
        cut = w * 0.2
        tag = skia.Path()
        tag.moveTo(-w / 2 + cut, d - 140); tag.lineTo(w / 2 - cut, d - 140); tag.lineTo(w / 2, d - 140 + cut)
        tag.lineTo(w / 2, d - 140 + h); tag.lineTo(-w / 2, d - 140 + h); tag.lineTo(-w / 2, d - 140 + cut); tag.close()
        c.save(); c.translate(26, 46); c.drawPath(tag, paint((0, 0, 0), 0.55 * a, blur=26)); c.restore()
        c.drawPath(tag, paint(self.rgb, a))
        c.drawPath(tag, paint(shade_of(self.rgb, 0.72), 0.8 * a, stroke=10))
        c.drawCircle(0, d, 92, paint(shade_of(self.rgb, 0.82), a))                # the hole's reinforcement ring
        c.drawCircle(0, d, 50, paint((28, 28, 30), a))
        c.drawLine(0, 0, 0, d - 20, paint((222, 214, 196), 0.95 * a, stroke=14))  # the string
        top_, bot_ = d + 150, d - 140 + h - 90                              # the body under the hole
        if t < self.t_text:                                                  # not said yet: a question mark
            size = self.lines[0][1]
            draw_text(c, res, self.blank, 0, (top_ + bot_) / 2 + size * 0.36, size, "cond", self.ink, 0.35 * a, 0.03, "center")
        else:
            k = 1 + 0.18 * (1 - ease_out_cubic(ramp(t, self.t_text, 0.35)))
            cy = (top_ + bot_) / 2
            c.save(); c.translate(0, cy); c.scale(k, k); c.translate(0, -cy)
            cap = [size * 0.72 for _, size in self.lines]                   # Bebas caps are about 0.72 em tall
            gap = self.lines[-1][1] * 0.2
            y = cy - (sum(cap) + gap * (len(cap) - 1)) / 2
            for (text, size), ch in zip(self.lines, cap):
                y += ch
                draw_text(c, res, text, 0, y, size, "cond", self.ink, a, 0.03, "center")
                y += gap
            c.restore()
        c.restore()
        draw_pin(c, 0, 0, r=46, a=a)
        c.restore()


class CapColumn(Item):
    """A capacity column: the dashed outline of the full column draws up from the base at t_in (empty: what the
    plant was built for); at t_fill a fill rises to `frac` of it and stalls there. (x, base) = bottom centre."""
    z = 22

    def __init__(self, x, base, w, h, frac, t_in, t_fill, dur=0.65, rgb=YEL, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.base, self.w, self.h, self.frac, self.t_fill, self.dur, self.rgb = x, base, w, h, frac, t_fill, dur, rgb

    def top(self):
        return self.base - self.h

    def fill_top(self):
        return self.base - self.h * self.frac

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w, self.base - self.h - 400, self.x + self.w, self.base + 300)

    def cues(self):
        return [("slide", self.t_in, 0.35, {}), ("riser", self.t_fill, 0.3, {"dur": round(self.dur, 2)}), ("impact", self.t_fill + self.dur, 0.35, {})]

    def draw(self, c, res, t):
        a = ramp(t, self.t_in, 0.2) * self.fade(t)
        if a <= 0:
            return
        x0, w, h = self.x - self.w / 2, self.w, self.h
        u = ease_out_cubic(ramp(t, self.t_in, 0.6))
        full = skia.Rect.MakeXYWH(x0, self.base - h, w, h)
        c.drawLine(x0 - 160, self.base, x0 + w + 160, self.base, paint((150, 150, 146), 0.9 * a, stroke=14))
        c.save(); c.clipRect(skia.Rect.MakeLTRB(x0 - 60, self.base - h * u - 30, x0 + w + 60, self.base + 30))
        c.drawRRect(skia.RRect.MakeRectXY(full, 22, 22), paint((62, 62, 66), 0.35 * a))
        op = paint(CREAM, 0.85 * a, stroke=16); op.setPathEffect(skia.DashPathEffect.Make([70, 46], 0))
        c.drawRRect(skia.RRect.MakeRectXY(full, 22, 22), op)
        c.restore()
        f = ramp(t, self.t_fill, self.dur)
        if f > 0:
            k = ease_out_back(f, 1.6) if f < 1 else 1.0                     # it overshoots a little and settles: a stall
            fh = h * self.frac * k
            bar = skia.Rect.MakeXYWH(x0 + 22, self.base - fh, w - 44, fh)
            c.drawRect(bar.makeOutset(40, 40), paint(self.rgb, 0.18 * a, blur=60))
            kit._grad_bar(c, bar, self.rgb, a, radius=14)


class SalesBar(Item):
    """A horizontal bar that wipes in at full length at t_in, then at t_shrink shrinks to `frac` of it (the old
    length stays behind as a dashed ghost). (x0, y) = left end and TOP of the bar. end_x() = right end after."""
    z = 22

    def __init__(self, x0, y, w, h, frac, t_in, t_shrink, dur=0.45, rgb=YEL, end_rgb=RED, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x0, self.y, self.w, self.h, self.frac, self.t_shrink, self.dur, self.rgb, self.end_rgb = x0, y, w, h, frac, t_shrink, dur, rgb, end_rgb

    def end_x(self):
        return self.x0 + max(36.0, self.w * self.frac)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.y - 300, self.x0 + self.w + 300, self.y + self.h + 300)

    def cues(self):
        return [("slide", self.t_in, 0.35, {}), ("whoosh", self.t_shrink, 0.45, {})]

    def draw(self, c, res, t):
        a = ramp(t, self.t_in, 0.15) * self.fade(t)
        if a <= 0:
            return
        grow = ease_out_cubic(ramp(t, self.t_in, 0.4))
        u = ease_in_out(ramp(t, self.t_shrink, self.dur))
        full = skia.Rect.MakeXYWH(self.x0, self.y, self.w, self.h)
        if u > 0:
            gp = paint((150, 150, 146), 0.8 * a * clamp(u * 3), stroke=12); gp.setPathEffect(skia.DashPathEffect.Make([64, 44], 0))
            c.drawRRect(skia.RRect.MakeRectXY(full, 20, 20), gp)
        bw = max(36.0, self.w * (1 - (1 - self.frac) * u) * grow)
        rgb = tuple(int(p + (q - p) * u) for p, q in zip(self.rgb, self.end_rgb))
        bar = skia.Rect.MakeXYWH(self.x0, self.y, bw, self.h)
        c.drawRect(bar.makeOutset(40, 40), paint(rgb, 0.16 * a, blur=60))
        kit._grad_bar(c, bar, rgb, a, vertical=False, radius=18)


class MapLabel(Item):
    """Lettering on a map sheet: letter-spaced type with no shadow, fading in. (x, y) = centre, baseline. From 084."""
    z = 26

    def __init__(self, text, x, y, size, t_in, rgb=(150, 150, 146), font="cond", track=0.22, alpha=0.9, t_out=None):
        super().__init__(t_in, t_out, None, False)
        self.text, self.x, self.y, self.size, self.rgb, self.font, self.track, self.alpha = text, x, y, size, rgb, font, track, alpha

    def bounds(self, res):
        w = text_width(res, self.text, self.size, self.font, self.track) / 2 + 200
        return skia.Rect.MakeLTRB(self.x - w, self.y - self.size * 1.4, self.x + w, self.y + self.size * 0.6)

    def draw(self, c, res, t):
        a = ramp(t, self.t_in, 0.45) * self.fade(t) * self.alpha
        if a > 0:
            draw_text(c, res, self.text, self.x, self.y, self.size, self.font, self.rgb, a, self.track, "center")


class Veil(Item):
    """Lets an old cluster sink back into the board: the board's own texture drawn over a world rectangle
    (no dark patch, which a dim-coloured Shade leaves on a textured board). t_out lifts it. From 080 / 084."""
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


def typeset(res, x, y_top, w, header, sentence, size, t_in, rot=0.0, lead=1.5, extra_rows=1, seed=21):
    """A PaperDoc sized to its sentence: header lines, one grey row, the real sentence, `extra_rows` grey rows.
    (x, y_top) = top centre. Returns the PaperDoc (its .h is the page height). From 084."""
    probe = PaperDoc(0, 0, w, 1000, sentence=sentence, sentence_size=size)
    n = len(probe.wrap(res))
    rg = size * lead
    hh = sum(s * 1.45 for _, s, _ in header)
    rows = n + 1 + extra_rows
    h = (hh + (rows + 1.0) * rg) / 0.89
    row_start = (0.09 * h + hh + 0.75 * rg) / h
    return PaperDoc(x, y_top + h / 2, w, h, rot=rot, t_in=t_in, rows=rows, sentence=sentence, sentence_row=1, sentence_size=size,
                    row_gap=rg, row_start=row_start, header=header, seed=seed)


# ------------------------------------------------------------------ the film
def build_film(doc):
    T = Timing(doc); L, E, W = T.L, T.E, T.W
    dur = doc.duration
    film = Film(dur, fps=30, look=LOOK)
    S = kit.use_look(LOOK)
    kit._cur.update(accent=YEL); S.accent = YEL
    film.look["vignette"] = 0.55
    film.fade_in, film.fade_out = 0.0, 0.25
    film.room_tone = [[0, dur]]
    add, cue = film.add, film.cue
    cam = Cam(film, "short")
    add(CaptionBand(film))
    res = doc.res()
    t_back = W(12, "Ask") + 0.1                                                 # every Veil lifts here: the board comes back

    def top(t, xc, ytop, zoom, rot=0.0, light=None, radius=None, strength=0.42, ax=0.46):
        """Camera key with world y `ytop` at the frame's top edge and x `xc` at `ax` across."""
        return cam(t, xc, ytop, zoom, rot, radius=radius or 2500 / zoom * 0.9, strength=strength, light=light or (xc, ytop + 2200),
                   at=0.0, ax=ax)

    def via(t, x, y, zoom, rot=0.0, light=None, radius=4400, strength=0.3):
        """A key in the middle of a whip: frame centre at (x, y)."""
        film.cam(t, x, y, zoom, rot); film.focus(t, *(light or (x, y)), radius, strength)

    def veil(x0, y0, x1, y1, t, lift=None):
        add(Veil(film, x0, y0, x1, y1, t, lift, strength=0.88))

    def swipe(page, phrase, t0, t1, seed, width):
        """Highlighter strokes over `phrase` on a PaperDoc, spread from t0 to t1 (one stroke per wrapped line)."""
        spans = page.phrase_spans(res, phrase)
        tot, t = sum(w for _, w in spans), t0
        for k, ((hx, hy), hw) in enumerate(spans):
            d = (t1 - t0) * hw / tot
            add(PenMark("highlight", hx, hy - width * 0.06, hw + width * 0.25, 0, t_in=t, dur=max(0.22, d * 0.9), width=width,
                        rot=page.rot, seed=seed + k))
            t += d
        return spans

    # ============================================================ THE ROAD (always on the board)
    pts = [(XS, RY[0]), (XRT, RY[0]), (XRT, RY[1]), (XLT, RY[1]), (XLT, RY[2]), (XRT, RY[2]), (XRT, RY[3]), (XEND, RY[3])]
    road = add(Road(pts, RW, RC))
    add(StartLine(XS + 80, RY[0], RW))

    def S_(x, r):
        return road.s_at(x, RY[r])

    def lane_y(r):
        """y of the car's lane on row r: rows 0 and 2 run right (lane above the centre), rows 1 and 3 run left."""
        return RY[r] - LANE if r % 2 == 0 else RY[r] + LANE

    def paint_date(text, x, r, t):
        add(RoadPaint(text, x, lane_y(r) + 230 * 0.36, 230, t))

    # parking spots (x on each row); the car's timetable is built line by line below
    P_A, P_B = XS + 520, 1000
    P_C, P_D = 3000, -1000
    P_EF, P_G = -3000, 1000
    P_H, P_STOP = 3050, BARRIER_X + 360
    keys = [(-1.0, S_(P_A, 0))]

    # ============================================================ A  1  the hook: everything on screen at frame 0
    y0 = RY[0] + 520
    q_lines = [("WHY DID THE", S.ink), ("\u20b91 LAKH CAR", YEL), ("FAIL?", S.ink)]
    qs = min(min(fit(res, ln, CW, "cond", 0.04, cap=760) for ln, _ in q_lines[:2]), 760)
    y = y0
    for i, (ln, rgb) in enumerate(q_lines):
        y += qs * (0.80 if i == 0 else 0.98)
        add(Txt(ln, XL, y, qs, -2.0, rgb=rgb))
    q_bot = y
    fail_w = text_width(res, "FAIL?", qs, "cond", 0.04)
    PW = 3000; ph = PW * doc.meta["P01"]["h"] / doc.meta["P01"]["w"]
    p_top = q_bot + 230
    add(Print("P01", XL, p_top + ph / 2, PW, rot=-1.0, t_in=-1.0, pin=False, border=0.02, sfx=False))
    p_bot = p_top + ph + PW * 0.02 * 2
    ky = p_bot + 330
    add(Txt("FULLY PAID BOOKINGS, 2009", XL, ky, 250, -1.0, rgb=S.ink, track=0.06))
    ny = ky + 960                                                               # baseline of the big number
    num = add(Num(XL, ny, 1000, BOOKINGS, -1.0, rgb=YEL, fmt=lambda v: f"{v:,.0f}+", max_w=CW, sfx=False))
    sy_ = ny + 270
    add(Txt(f"OVER {BOOKINGS / LAKH:.2f} LAKH  \u00b7  TATA MOTORS, MAY 4, 2009", XL, sy_, 165, -1.0, rgb=S.mute, track=0.06, max_w=CW))
    A_BOT = sy_ + 80
    cue("boom", 0.02, 0.4)
    t_two = W(1, "two")
    add(PenMark("ellipse", XL, ny - 370, num.width(res) * 1.16, 1010, t_in=t_two + 0.05, dur=0.55, width=30, seed=8, rot=-1.5, rgb=YEL))
    t_flop = W(1, "flopped")
    add(Stamp("FLOPPED", XL + 380, p_top + ph * 0.52, size=520, rot=-9, t_in=t_flop - 0.05, rgb=STAMP_RED))
    t_why = W(1, "Why")
    add(PenMark("ellipse", XL, q_bot - qs * 0.36, fail_w * 1.45, qs * 1.18, t_in=t_why - 0.08, dur=0.4, width=30, seed=4, rot=-3, rgb=STAMP_RED))
    a_top = RY[0] - RW / 2 - 260
    a_cy, a_h = (a_top + A_BOT) / 2, A_BOT - a_top
    z0 = cam.block(0.0, XL, a_cy, CW + 400, a_h, rot=-0.4, strength=0.22, margin=0.95)
    film.focus_keys[-1] = (0.0, XL, a_cy, 5200, 0.22)
    cam.block(t_two + 0.6, XL, a_cy + 40, CW + 400, a_h, rot=-0.2, zoom=z0 * 1.025)
    film.focus_keys[-1] = (t_two + 0.6, XL, ny - 900, 4200, 0.3)
    cam.block(t_flop + 0.2, XL, a_cy + 60, CW + 400, a_h, rot=0.1, zoom=z0 * 1.04)
    film.focus_keys[-1] = (t_flop + 0.2, XL, p_top + ph / 2, 4400, 0.3)
    cam.block(E(1) + 0.05, XL, a_cy + 50, CW + 400, a_h, rot=0.2, zoom=z0 * 1.05)
    film.focus_keys[-1] = (E(1) + 0.05, XL, q_bot, 4400, 0.3)
    veil(XL - CW / 2 - 200, RY[0] + RW / 2 + 60, XL + CW / 2 + 200, A_BOT + 200, L(2) + 0.45)

    # ============================================================ B  2  the launch: the price tag
    t_go = E(1) + 0.05
    t_arr = L(2) + 0.65
    keys += [(t_go, S_(P_A, 0)), (t_arr, S_(P_B, 0))]
    y0 = RY[0] + 560
    BX0 = XR - CW / 2
    add(Tag("TATA NANO", BX0, y0, 330, W(2, "Nano") - 0.05, rgb=YEL, align="left"))
    add(Txt("UNVEILED AT THE AUTO EXPO", BX0, y0 + 760, 260, W(2, "unveiled") - 0.05, align="left", track=0.06))
    add(Txt("JAN 10, 2008", BX0, y0 + 1250, 480, W(2, "two") - 0.05, rgb=CREAM, align="left"))
    paint_date("JAN 2008", P_B + 1250, 0, W(2, "two"))
    TGW, TGH = 2100, 1900
    pin_y = y0 + 1480
    t_lakh = W(2, "lakh")
    add(PriceTag(XR, pin_y, TGW, TGH, W(2, "unveiled") + 0.25, [("\u20b91", 960), ("LAKH", 640)], drop=420, fall=0.5, t_text=t_lakh - 0.04))
    tag_bot = pin_y + 420 - 140 + TGH
    add(Txt(f"= \u20b9{PRICE_INR:,}  \u00b7  BEFORE TAX AND TRANSPORT", XR, tag_bot + 380, 240, W(2, "rupees") + 0.05, track=0.05, max_w=CW))
    add(Txt("THE TRIBUNE, JAN 11, 2008", XR, tag_bot + 640, 165, W(2, "rupees") + 0.25, rgb=S.mute, track=0.06, max_w=CW))
    B_BOT = tag_bot + 700
    via(L(2) - 0.05, *cam.pos(XL + 1400, RY[0] + 2000, z0), z0, 0.1, light=(XL + 1600, RY[0] + 1500), radius=5000)   # the whip right begins
    top(t_arr + 0.1, XR, RY[0] - 600, 0.95, 0.3, light=(XR - 300, y0 + 1300), radius=2700, strength=0.38)
    top(W(2, "two") + 0.3, XR, RY[0] - 560, 0.96, 0.2, light=(XR - 200, y0 + 1600), radius=2700, strength=0.4)
    top(t_lakh + 0.2, XR, RY[0] + 60, 0.95, -0.2, light=(XR, pin_y + 1300), radius=2500, strength=0.42)
    top(E(2) + 0.1, XR, RY[0] + 100, 0.955, -0.3, light=(XR, pin_y + 1500), radius=2500, strength=0.42)
    veil(BX0 - 200, RY[0] + RW / 2 + 60, XR + CW / 2 + 200, B_BOT + 200, L(3) + 0.3)

    # ============================================================ C  3  the factory moves: Singur -> Sanand
    t_go = E(2) - 0.1
    t_arr = L(3) + 0.6
    keys += [(t_go, S_(P_B, 0)), (t_arr, S_(P_C, 1))]
    y0 = RY[1] + 560
    add(Tag("THE FACTORY MOVES", XR - CW / 2, y0, 330, W(3, "same") - 0.1, rgb=STAMP_RED, align="left"))
    paint_date("OCT 2008", P_C - 1300, 1, W(3, "year"))
    m = doc.map("india")
    fx0, fy0, fx1, fy1 = m["frame"]
    K = CW / (fx1 - fx0)
    map_top = y0 + 620
    india = add(GeoMap(m, K, origin=(XR - K * (fx0 + fx1) / 2, map_top - K * fy0), look=DARKMAP))
    sheet = india.sheet()
    SING, SAN = india.place("Singur"), india.place("Sanand")
    add(MapLabel("INDIA", sheet.left() + 0.42 * sheet.width(), sheet.bottom() - 520, 280, -1.0, track=0.3, alpha=0.7))
    t_farm, t_prot, t_forced = W(3, "farmland"), W(3, "protests"), W(3, "forced")
    t_move, t_guj = W(3, "move"), W(3, "Gujarat")
    add(XMarker(*SING, None, t_in=t_farm - 0.1, size=2.6))
    add(Txt("SINGUR", SING[0] - 120, SING[1] + 420, 300, t_farm - 0.05, align="right"))
    add(Txt("WEST BENGAL", SING[0] - 120, SING[1] + 640, 175, t_farm + 0.1, rgb=S.mute, align="right", track=0.08))
    add(Tag("FARMLAND PROTESTS", SING[0] + 150, SING[1] - 640, 230, t_prot - 0.05, rgb=STAMP_RED, align="right", rot=-1.5))
    for k_, rr in enumerate((-1, 1)):
        add(PenMark("strike", SING[0], SING[1], 420, 30, t_in=t_forced + 0.05 * k_, dur=0.18, width=34, seed=11 + k_, rot=45 * rr,
                    rgb=STAMP_RED))
    add(Txt("LEFT, OCT 2008", SING[0] - 120, SING[1] + 860, 175, t_forced + 0.2, rgb=(255, 120, 108), align="right", track=0.08))
    add(Route(SING, SAN, t_move - 0.15, dur=t_guj - t_move + 0.15, bend=0.2, width=44, rgb=YEL))
    add(XMarker(*SAN, None, t_in=t_guj, size=2.8))
    add(Txt("SANAND", SAN[0] - 100, SAN[1] + 420, 330, t_guj + 0.02, rgb=YEL, align="left"))
    add(Txt("GUJARAT", SAN[0] - 100, SAN[1] + 640, 175, t_guj + 0.12, rgb=S.mute, align="left", track=0.08))
    add(Txt("NEW PLANT", SAN[0] - 100, SAN[1] + 860, 175, t_guj + 0.2, align="left", track=0.08))
    my = sheet.bottom() + 330
    add(Txt("TATA MOTORS BLAMED THE LAND AGITATION", XR, my, 215, t_guj + 0.25, track=0.05, max_w=CW))
    add(Txt("JUST-AUTO, AL JAZEERA (OCT 2008)  \u00b7  TATA MOTORS, OCT 7, 2008", XR, my + 250, 155, t_guj + 0.35, rgb=S.mute, track=0.06,
            max_w=CW))
    C_BOT = my + 300
    via(E(2) + 0.25, *cam.pos(XR + 1200, RY[0] + 1800, 0.62), 0.62, 0.0, light=(XRT, RY[0] + 900))
    via(L(3) + 0.15, *cam.pos(XRT - 800, (RY[0] + RY[1]) / 2 + 1500, 0.56), 0.56, -0.6, light=(XRT, (RY[0] + RY[1]) / 2 + 1500))
    top(t_arr + 0.15, XR, RY[1] - 600, 0.95, -0.3, light=(XR, map_top + 900), radius=2700, strength=0.36)
    top(t_prot + 0.3, XR + 60, RY[1] - 470, 0.97, -0.1, light=(SING[0] - 300, SING[1] + 200), radius=2000, strength=0.42)
    top(t_move + 0.05, XR + 30, RY[1] - 520, 0.97, 0.1, light=((SING[0] + SAN[0]) / 2, SING[1]), radius=2500, strength=0.36)
    top(t_guj + 0.35, XR, RY[1] - 480, 0.975, 0.3, light=(SAN[0] + 500, SAN[1] + 400), radius=2400, strength=0.4)
    top(E(3) + 0.15, XR, RY[1] - 470, 0.98, 0.35, light=(SAN[0] + 700, SAN[1] + 600), radius=2500, strength=0.4)
    veil(XR - CW / 2 - 200, RY[1] + RW / 2 + 60, XR + CW / 2 + 200, C_BOT + 200, E(3) + 0.35)

    # ============================================================ D  4-5  the Sanand plant: built for 250,000, peak 74,527
    t_go = E(3) + 0.1
    t_arr = L(4) + 0.55
    keys += [(t_go, S_(P_C, 1)), (t_arr, S_(P_D, 1))]
    y0 = RY[1] + 560
    DX0 = XL - CW / 2
    add(Tag("THE SANAND PLANT", DX0, y0, 330, L(4) + 0.05, rgb=YEL, align="left"))
    COLX, COLW, COLH = DX0 + 470, 900, 3300
    col_top = y0 + 820
    base = col_top + COLH
    t_built, t250 = W(4, "built"), W(4, "two")
    t_peak, t75 = W(5, "peaked"), W(5, "seventy")
    col = add(CapColumn(COLX, base, COLW, COLH, SHARE, t_built - 0.15, t_peak - 0.05, dur=t75 - t_peak + 0.05))
    TX = COLX + COLW / 2 + 210                                                  # the text column
    TW_ = XL + CW / 2 - TX
    add(Txt("BUILT FOR", TX, col_top + 40, 250, t_built - 0.05, rgb=S.mute, align="left", track=0.08))
    add(Num(TX - 10, col_top + 640, 640, SANAND_CAPACITY, t250, dur=0.01, align="left", max_w=TW_, hit=0.35))
    add(Txt("CARS PER YEAR", TX, col_top + 940, 260, W(4, "cars") - 0.05, align="left", track=0.06))
    add(Txt("TATA MOTORS, OCT 7, 2008", TX, col_top + 1170, 160, W(4, "cars") + 0.2, rgb=S.mute, align="left", track=0.06, max_w=TW_))
    ft = col.fill_top()
    add(Num(TX - 10, ft + 210, 600, PEAK_SALES_FY12, t75, dur=0.01, align="left", rgb=YEL, max_w=TW_, hit=0.4))
    add(Txt("PEAK SALES, 2011-12", TX, ft + 500, 250, t75 + 0.15, align="left", track=0.06, max_w=TW_))
    t_th = W(5, "thousand")
    utag = add(Tag("UNDER 30% OF CAPACITY", TX, ft + 650, 225, t_th + 0.05, rgb=YEL, align="left"))
    assert utag.width(res) <= TW_ + 20, (utag.width(res), TW_)
    add(Txt("BUSINESS TODAY, APR 11, 2018", TX, ft + 650 + 281 + 220, 160, t_th + 0.3, rgb=S.mute, align="left", track=0.06, max_w=TW_))
    paint_date("2011-12", P_D - 1300, 1, t75 + 0.1)
    D_BOT = max(base + 60, ft + 650 + 281 + 270)
    via(E(3) + 0.35, *cam.pos(XR - 1500, RY[1] + 1900, 0.66), 0.66, 0.0, light=(0, RY[1] + 1500), radius=5000)
    top(t_arr + 0.05, XL, RY[1] - 600, 0.95, -0.3, light=(XL - 300, col_top + 800), radius=2600, strength=0.4)
    top(t250 + 0.3, XL + 20, RY[1] - 540, 0.965, -0.1, light=(TX + 600, col_top + 400), radius=2300, strength=0.42)
    top(E(4) + 0.05, XL + 25, RY[1] - 510, 0.97, 0.1, light=(TX + 500, col_top + 600), radius=2400, strength=0.42)
    top(t75 + 0.3, XL, RY[1] + 120, 0.95, 0.3, light=(COLX + 800, ft + 100), radius=2500, strength=0.42)
    top(E(5) + 0.2, XL, RY[1] + 150, 0.955, 0.35, light=(COLX + 800, ft + 200), radius=2600, strength=0.42)
    veil(XL - CW / 2 - 200, RY[1] + RW / 2 + 60, XL + CW / 2 + 200, D_BOT + 200, E(5) + 0.5)

    # ============================================================ EF  6-7  the label, and who used it
    t_go = E(5) + 0.15
    t_arr = L(6) + 0.75
    keys += [(t_go, S_(P_D, 1)), (t_arr, S_(P_EF, 2))]
    y0 = RY[2] + 560
    add(Tag("THE LABEL", XL - CW / 2, y0, 330, W(6, "label") - 0.05, rgb=STAMP_RED, align="left"))
    P2W = 2500; p2h = P2W * doc.meta["P02"]["h"] / doc.meta["P02"]["w"]
    p2_top = y0 + 700
    add(Print("P02", XL, p2_top + p2h / 2, P2W, rot=1.2, t_in=L(6) + 0.15, pin=False, border=0.02))
    t_cheap = W(6, "cheapest")
    add(Stamp("WORLD'S CHEAPEST CAR", XL, p2_top + p2h * 0.55, size=290, rot=-7, t_in=t_cheap - 0.08, rgb=STAMP_RED))
    p2_bot = p2_top + p2h + P2W * 0.04
    pg_top = p2_bot + 380
    page = add(typeset(res, XL, pg_top, CW, (("RATAN TATA, TV INTERVIEW", 190, "serif"), ("AS REPORTED, NOV 30, 2013", 110, "mono")),
                       Q_RATAN, 180, L(7) - 0.05, rot=-0.8, seed=7))
    pg_bot = pg_top + page.h
    add(Txt("PAGE TYPESET FOR THIS FILM  \u00b7  WORDS AS REPORTED", XL, pg_bot + 250, 150, L(7) + 0.5, rgb=S.mute, track=0.06, max_w=CW))
    add(Txt("BY ONEINDIA AND BUSINESS STANDARD", XL, pg_bot + 440, 150, L(7) + 0.6, rgb=S.mute, track=0.06, max_w=CW))
    paint_date("NOV 2013", P_EF + 1300, 2, L(7) - 0.1)
    s1 = swipe(page, "termed as a cheapest car", W(7, "said") - 0.1, W(7, "from") - 0.05, 3, 225)
    s2 = swipe(page, "by the public", W(7, "the") - 0.05, W(7, "and") - 0.05, 6, 225)
    s3 = swipe(page, "I am sorry to say, by ourselves", W(7, "his") - 0.05, E(7) - 0.15, 9, 225)
    EF_BOT = pg_bot + 500
    via(E(5) + 0.45, *cam.pos(XL - 1300, RY[1] + 2600, 0.62), 0.62, 0.0, light=(XLT, RY[1] + 2000))
    via(L(6) + 0.25, *cam.pos(XLT + 900, RY[2] - 1300, 0.6), 0.6, 0.5, light=(XLT + 700, RY[2] - 600))
    top(t_arr + 0.1, XL, RY[2] - 600, 0.95, 0.3, light=(XL, p2_top + p2h / 2), radius=2600, strength=0.4)
    top(W(6, "label") + 0.1, XL, RY[2] - 380, 0.97, 0.1, light=(XL, p2_top + p2h / 2), radius=2300, strength=0.44)
    top(t_cheap + 0.35, XL, RY[2] - 300, 0.98, -0.2, light=(XL, p2_top + p2h * 0.55), radius=2200, strength=0.46)
    sx_ = (s1[0][0][0] + s3[-1][0][0]) / 2
    sy_ = (s1[0][0][1] + s3[-1][0][1]) / 2
    top(L(7) + 0.5, XL, pg_top - 900, 0.95, 0.4, light=(XL, sy_ - 200), radius=2300, strength=0.44)
    top(W(7, "public") + 0.2, XL, pg_top - 760, 0.97, 0.5, light=(sx_, sy_), radius=2100, strength=0.46)
    top(W(7, "words"), XL, pg_top - 700, 0.985, 0.6, light=s3[0][0], radius=2000, strength=0.46)
    top(E(7) + 0.05, XL, pg_top - 690, 0.99, 0.65, light=s3[-1][0], radius=2000, strength=0.46)
    veil(XL - CW / 2 - 200, RY[2] + RW / 2 + 60, XL + CW / 2 + 200, EF_BOT + 200, E(7) + 0.35)

    # ============================================================ G  8  affordable, not cheap
    t_go = E(7) - 0.1
    t_arr = L(8) + 0.4
    keys += [(t_go, S_(P_EF, 2)), (t_arr, S_(P_G, 2))]
    y0 = RY[2] + 560
    GX0 = XR - CW / 2
    add(Txt("RATAN TATA, JULY 2015", GX0, y0 + 230, 260, L(8) - 0.05, rgb=S.mute, align="left", track=0.08))
    paint_date("JULY 2015", P_G + 1300, 2, L(8) + 0.05)
    add(Txt("MARKET IT AS", GX0, y0 + 700, 340, W(8, "sold") - 0.1, align="left", track=0.06))
    aff = fit(res, "\u201cAFFORDABLE\u201d", CW, "cond", 0.04, cap=800)
    ya = y0 + 700 + 160 + aff * 0.82
    add(Txt("\u201cAFFORDABLE\u201d", XR, ya, aff, W(8, "affordable") - 0.05, rgb=YEL))
    cue("impact", W(8, "affordable"), 0.35)
    yn = ya + 430
    t_not = W(8, "not")
    add(Txt("NOT", XR, yn, 300, t_not - 0.08, rgb=S.mute, track=0.12))
    yc = yn + 760
    cheap = add(Txt("\u201cCHEAP\u201d", XR, yc, 720, t_not - 0.02, rgb=CREAM))
    cw_ = cheap.width(res)
    add(PenMark("strike", XR, yc - 720 * 0.34, cw_ * 1.15, 90, t_in=W(8, "cheap") + 0.08, dur=0.22, width=46, seed=5, rot=-4, rgb=STAMP_RED))
    add(Txt("IANS VIA BUSINESS STANDARD AND BUSINESS TODAY, JULY 15, 2015", XR, yc + 330, 155, W(8, "cheap") + 0.2, rgb=S.mute, track=0.06,
            max_w=CW))
    G_BOT = yc + 380
    via(E(7) + 0.3, *cam.pos(0, RY[2] + 1600, 0.6), 0.6, 0.0, light=(0, RY[2] + 800), radius=4600)
    top(t_arr + 0.1, XR, RY[2] - 600, 0.95, -0.3, light=(XR, y0 + 1400), radius=2600, strength=0.4)
    top(W(8, "affordable") + 0.3, XR, RY[2] - 520, 0.97, -0.1, light=(XR, ya - 250), radius=2300, strength=0.42)
    top(W(8, "cheap") + 0.3, XR, RY[2] - 440, 0.98, 0.1, light=(XR, yc - 300), radius=2400, strength=0.42)
    veil(XR - CW / 2 - 200, RY[2] + RW / 2 + 60, XR + CW / 2 + 200, G_BOT + 200, E(8) + 0.35)

    # ============================================================ H  9-10  sales fall; the last Nanos
    t_go = E(8) - 0.1
    t_arr = L(9) + 0.35
    keys += [(t_go, S_(P_G, 2)), (t_arr, S_(P_H, 3))]
    y0 = RY[3] + 560
    HX0 = XR - CW / 2
    add(Txt("NANO SALES A YEAR", HX0, y0 + 230, 260, L(9) - 0.1, rgb=S.mute, align="left", track=0.08))
    bar_y = y0 + 760
    t_fell, t2k = W(9, "fell"), W(9, "two")
    add(SalesBar(HX0, bar_y, CW, 380, SALES_FY18 / PEAK_SALES_FY12, L(9) - 0.15, t_fell, dur=0.42))
    add(Txt(f"{PEAK_SALES_FY12:,} IN 2011-12", HX0 + CW - 200, bar_y - 90, 220, L(9) - 0.05, rgb=S.mute, align="right", track=0.05))
    n18 = add(Num(HX0 - 10, bar_y + 380 + 900, 900, SALES_FY18, t2k, dur=0.01, align="left", rgb=RED, hit=0.45))
    add(Txt("IN 2017-18", HX0 + n18.width(res) + 160, bar_y + 380 + 900, 330, t2k + 0.12, align="left", track=0.05))
    add(Txt("BUSINESS TODAY, APR 11, 2018", HX0, bar_y + 380 + 1170, 160, t2k + 0.3, rgb=S.mute, align="left", track=0.06))
    paint_date("2017-18", P_H - 1350, 3, t2k + 0.05)
    t_last, t_built, t_dec = W(10, "last"), W(10, "built"), W(10, "December")
    keys += [(L(10) + 0.05, S_(P_H, 3)), (t_built + 0.05, S_(P_STOP, 3))]
    add(Barrier(BARRIER_X, RY[3], RW + 200, t_last - 0.05))
    ey = bar_y + 380 + 1350                                                     # the end block
    add(Stamp("LAST BUILT", XR, ey + 380, size=430, rot=-6, t_in=t_built - 0.05, rgb=STAMP_RED))
    add(Txt("DEC 2018", XR, ey + 1260, 640, t_dec - 0.05, rgb=YEL))
    add(Txt(f"{LAST_BUILD_UNITS} CARS THAT MONTH  \u00b7  NONE IN 2019", XR, ey + 1590, 240, W(10, "eighteen") + 0.1, track=0.05, max_w=2900))
    add(Txt("PTI VIA BUSINESS STANDARD, JAN 6, 2020", XR, ey + 1830, 160, W(10, "eighteen") + 0.3, rgb=S.mute, track=0.06, max_w=2900))
    add(Txt("TATA MOTORS SAID IT HAD NOT FORMALLY ENDED THE MODEL", XR, ey + 2030, 160, W(10, "eighteen") + 0.4, rgb=S.mute, track=0.06,
            max_w=2900))
    H_BOT = ey + 2100
    via(E(8) + 0.25, *cam.pos(XR + 1300, RY[2] + 2200, 0.6), 0.6, 0.0, light=(XRT, RY[2] + 2000), radius=4600)
    top(t_arr + 0.05, XR, RY[3] - 600, 0.95, 0.3, light=(XR, bar_y + 300), radius=2600, strength=0.4)
    top(t2k + 0.3, XR, RY[3] - 540, 0.965, 0.1, light=(XR - 600, bar_y + 900), radius=2400, strength=0.42)
    top(L(10) + 0.25, XR - 110, RY[3] - 620, 0.88, -0.2, light=(BARRIER_X + 900, RY[3] + 500), radius=2600, strength=0.4)
    top(t_built + 0.3, XR - 100, RY[3] - 560, 0.885, -0.3, light=(XR - 200, ey + 450), radius=2900, strength=0.42)
    top(E(10) + 0.1, XR - 80, RY[3] - 280, 0.89, -0.35, light=(XR, ey + 900), radius=2900, strength=0.42)
    veil(XR - CW / 2 - 200, RY[3] + RW / 2 + 60, XR + CW / 2 + 200, H_BOT + 200, E(10) + 0.4, lift=t_back)

    # ============================================================ I  11-12  the lesson, past the barrier
    y0 = RY[3] + 560
    add(Tag("THE LESSON", XL, y0, 360, W(11, "lesson") - 0.1, rgb=YEL))
    c1, c2, colw = XL - 840, XL + 840, 1560
    sz = min(fit(res, "POSITIONING", colw, "cond", 0.04, cap=470), fit(res, "ATTENTION", colw, "cond", 0.04, cap=470))
    ya = y0 + 700 + sz * 0.82
    yb = ya + 760 + sz * 0.82
    add(Txt("PRICE", c1, ya, sz, W(11, "price") - 0.05))
    add(Flow([(c1, ya + 120), (c1, yb - sz * 0.82 - 120)], W(11, "gets") - 0.05, dur=0.3, width=26, rgb=S.ink, tokens=False, sound="slide",
             gain=0.25))
    add(Txt("ATTENTION", c1, yb, sz, W(11, "attention") - 0.05))
    add(Txt("POSITIONING", c2, ya, sz, W(11, "Positioning") - 0.05, rgb=YEL))
    add(Flow([(c2, ya + 120), (c2, yb - sz * 0.82 - 120)], W(11, "decides") - 0.05, dur=0.3, width=26, rgb=YEL, tokens=False, sound="slide",
             gain=0.25))
    add(Txt("BUYERS", c2, yb, sz, W(11, "buys") - 0.12, rgb=YEL))
    cue("impact", W(11, "buys"), 0.3)
    yt = yb + 420
    add(Tag("CHEAP GETS", XL, yt, 300, W(12, "Cheap") - 0.08, rgb=STAMP_RED))
    sh = min(fit(res, "HEADLINES: YES.", CW, "cond", 0.04, cap=620), 620)
    yh = yt + 380 + 180 + sh * 0.82
    add(Txt("HEADLINES: YES.", XL, yh, sh, W(12, "headlines") - 0.05, rgb=GREEN))
    add(Txt("LOYALTY: NO.", XL, yh + sh * 1.02, sh, W(12, "loyalty") - 0.05, rgb=RED))
    I_BOT = yh + sh * 1.02 + 120
    via(E(10) + 0.3, *cam.pos(XR - 900, RY[3] + 2000, 0.74), 0.74, 0.0, light=(BARRIER_X, RY[3] + 1000), radius=4000)
    top(L(11) + 0.35, XL, RY[3] - 400, 0.95, 0.3, light=(XL, ya), radius=2400, strength=0.42)
    top(W(11, "attention") + 0.25, XL, RY[3] - 320, 0.965, 0.1, light=(c1 + 200, yb - 300), radius=2400, strength=0.42)
    top(W(11, "buys") + 0.2, XL, RY[3] - 260, 0.975, -0.1, light=(c2 - 200, yb - 300), radius=2400, strength=0.42)
    top(W(12, "headlines") + 0.15, XL, RY[3] + 80, 0.95, -0.2, light=(XL, yh - 200), radius=2500, strength=0.42)
    top(W(12, "loyalty") + 0.35, XL, RY[3] + 100, 0.955, -0.3, light=(XL, yh + 200), radius=2500, strength=0.42)

    # ============================================================ the pull-back: the end of the road (loops into line 1)
    keys.append((dur + 1, S_(P_STOP, 3)))
    add(Car(road, keys))
    t_fin = W(12, "Ask") - 0.05
    board = (XL - CW / 2 - 150, RY[3] - RW / 2 - 150, XR + CW / 2 + 150, max(I_BOT, H_BOT) + 60)
    e = end_card(film, doc, "WHY DID THE \u20b91 LAKH CAR FAIL?", board, t_move=t_fin + 0.5, t_in=t_fin + 0.2,
                 sub="SOURCES: TATA MOTORS \u00b7 SIAM DATA \u00b7 PTI (SEE DESCRIPTION)", keys=False, frac=0.04, margin=0.92)
    (ex, ey_), ez = e.cam, e.zoom
    film.cam(t_fin + 0.5, ex, ey_, ez, 0.0); film.focus(t_fin + 0.5, (board[0] + board[2]) / 2, (board[1] + board[3]) / 2, 6500, 0.2)
    film.cam(dur, ex, ey_, ez * 0.975, 0.0); film.focus(dur, P_STOP, RY[3] + 1500, 6500, 0.2)
    print(f"end zoom {ez:.3f}", file=sys.stderr)
    if "--report" in sys.argv:
        print(T.report())
    return film
