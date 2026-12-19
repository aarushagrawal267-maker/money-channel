"""089 NEWS: JAPAN RAISES RATES TO A 31-YEAR HIGH.  Vertical Short (1080x1920), night look, Japan crimson accent.
New research (news): every number, date and name is checked against the sources in script.json fact_notes
(Bank of Japan statements, Statistics Bureau of Japan, Federal Reserve, Reuters, UPI, Jiji Press), re-asserted below.

One board, one camera. The centrepiece is THE STAIRCASE across the middle of the board: Japan's policy rate as a
row of columns, one per decision, from below zero (2016 - Mar 2024) up to 1.5 % (Dec 2026); its top edge is one
glowing crimson rate line. The camera lands on the top step as it rises to 1.5 %, goes up to the board table
(nine seats, 7-2), drops to the foot of the stairs (below zero) and climbs them through the three 2026 hikes.
Then down to the reasons (prices vs the 2 % target, the weak yen), the Fed on the same scale, what it means in
Japan and a checklist, and the pull-back over the whole board under the question (the Short loops).

      HOOK   MONEY NEWS, question, BoJ at night,         SEATS  THE VOTE, nine seats, 7-2
             1.5 %, HIGHEST SINCE 1995

      STAIRCASE  -0.1 | 0-0.1 | 0.25 | 0.5 | 0.75 | 1 | 1.25 | 1.5     (2016 ... DEC 2026), title in the empty corner

      YEN    yen notes, $1 = Y161, IMPORT COSTS UP        WHY NOW?  prices vs the 2 % target (bars, dashed line)

      FED    Eccles Building, two bars, one scale         WHAT IT MEANS  savers / borrowers, checklist, PRICES UP, YEN DOWN

World units are 4K px at zoom 1; a vertical frame at zoom z shows 3840/z x 6827/z. kit.Cam keeps heroes in the top
70 % / left 88 %; kit.CaptionBand keeps the caption band clean. Times come from the voice (kit.Timing).

Items written here (not in the kit): Staircase (rate columns with one stepped rate line; a column can rise on cue
and flash), Seats (a hemicycle of board seats that light up), DashLine (a dashed level line with a label),
RangeCap (the light end of a bar that shows a range), CheckRow (a box, a label and a tick that draws on),
Arrow (a plain up / down arrow glyph; the font has none).
"""
import math
import pathlib
import sys

import skia

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "_kit"))    # films/_kit
import kit                                                                       # noqa: E402
from kit import GREEN, NAVY, Bars, Cam, CaptionBand, HBars, Node, Num, Shade, Tag, Timing, Txt, end_card, fit, put  # noqa: E402
from engine import (Film, Item, PenMark, Print, clamp, ease_in_out, ease_out_back, ease_out_cubic, paint,  # noqa: E402
                    partial_path, ramp, text_width)

# ------------------------------------------------------------------ facts (sources: script.json fact_notes)
RATE_NEW, RATE_OLD = 1.5, 1.25           # BoJ, Dec 18, 2026: call rate "around 1.5 percent" (previously around 1.25)
VOTE_YES, VOTE_NO = 7, 2                 # BoJ, Dec 18, 2026: "7-2 majority vote"; against: ASADA Toichiro, SATO Ayano
SINCE, YEAR = 1995, 2026                 # Reuters / UPI, Dec 18, 2026: highest since 1995, a 31-year high
STEPS = [                                # BoJ decisions: (date label, rate, value label)
    ("2016 \u2013 2024", -0.1, "-0.1%"),   # Jan 29, 2016: "a negative interest rate of minus 0.1 percent"
    ("MAR 2024", 0.1, "0\u20130.1%"),          # Mar 19, 2024: "around 0 to 0.1 percent" (drawn at its top, 0.1)
    ("JUL 2024", 0.25, "0.25%"),               # Jul 31, 2024
    ("JAN 2025", 0.5, "0.5%"),                 # Jan 24, 2025
    ("DEC 2025", 0.75, "0.75%"),               # Dec 19, 2025
    ("JUN 2026", 1.0, "1%"),                   # Jun 16, 2026
    ("SEP 2026", 1.25, "1.25%"),               # Sep 18, 2026
    ("DEC 2026", 1.5, "1.5%"),                 # Dec 18, 2026 (effective Dec 21)
]
CORE_CPI_NOV, TARGET = 2.6, 2.0          # Statistics Bureau of Japan, Dec 18, 2026 (CPI less fresh food, y/y); BoJ target
YEN_PER_USD = 161.30                     # Reuters, Dec 18, 2026, Asian afternoon
FED_LO, FED_HI = 4.00, 4.25              # FOMC statement, Dec 9, 2026: "4 to 4-1/4 percent"
assert round(RATE_NEW - RATE_OLD, 2) == 0.25                    # "a quarter point"
assert VOTE_YES + VOTE_NO == 9                                  # nine Policy Board members
assert YEAR - SINCE == 31                                       # "a thirty-one-year high"
hikes_2026 = [v for (d, v, _) in STEPS if d.endswith("2026")]
assert hikes_2026 == [1.0, 1.25, 1.5] and len(hikes_2026) == 3  # "third hike this year: June, September, December"
assert all(round(b - a, 2) == 0.25 for a, b in zip([0.75] + hikes_2026, hikes_2026))
assert STEPS[0][1] < 0 and STEPS[1][0] == "MAR 2024"            # "until March twenty twenty-four ... below zero"
assert STEPS[-1][1] == RATE_NEW
assert CORE_CPI_NOV > TARGET                                    # "above the two percent target"
assert round(YEN_PER_USD) == 161                                # "around one hundred sixty-one per dollar"
assert FED_LO > RATE_NEW                                        # "far higher"

# ------------------------------------------------------------------ the board
LOOK = "night"
JP = (238, 58, 76)                       # Japan crimson: the one accent (type and lines)
JP_FILL = (206, 26, 50)                  # the same hue, deeper, for bars and tag fills
CREAM = (246, 243, 236)
STEEL = (120, 156, 214)                  # below zero
FEDC = (214, 222, 238)                   # the Fed's bar: plain light, not the accent
XL, XR, CW = -2350, 2350, 3300           # two columns of clusters
TOP = -7700                              # top of the hook
Z = 4300                                 # the staircase's zero line
SC = 2000                                # world px per percentage point (staircase)
X0 = -3760                               # left end of the staircase
COLW = [1500] + [860] * 7                # column widths
R3 = Z + 1750                            # top of row 3 (why: prices, yen)
R4 = R3 + 6300                           # top of row 4 (the Fed, what it means)


def col_x(i):
    """Left and right edge of staircase column i."""
    x = X0 + sum(COLW[:i])
    return x, x + COLW[i]


# ------------------------------------------------------------------ items written for this film
class Staircase(Item):
    """Japan's policy rate as a staircase: one column per decision (width = its column), a soft crimson fill and
    ONE stepped rate line along the tops, with the value above each step and the date under the zero line.
    cols = [dict(value, label, date, w, rise=(t0, dur, from_value) optional, flash=[t, ...] optional)].
    Negative values hang below the zero line in steel blue. A flashed column stays lit (brighter fill, accent date)."""
    z = 18

    def __init__(self, x0, zero_y, scale, cols, t_in, label_size=300, date_size=230, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x0, self.z0, self.k, self.cols = x0, zero_y, scale, [dict(c) for c in cols]
        self.ls, self.ds = label_size, date_size
        xs = [x0]
        for c in self.cols:
            xs.append(xs[-1] + c["w"])
        self.xs = xs

    def top_y(self, i, t=None):
        return self.z0 - self.val(i, 1e9 if t is None else t) * self.k

    def val(self, i, t):
        c = self.cols[i]
        if "rise" in c:
            t0, dur, v0 = c["rise"]
            return v0 + (c["value"] - v0) * ease_out_cubic(ramp(t, t0, dur))
        return c["value"]

    def lit(self, i, t):
        f = [x for x in self.cols[i].get("flash", []) if x <= t]
        if not f:
            return 0.0, 0.0
        last = max(f)
        return 1.0, math.exp(-(t - last) * 3.2)                 # stays lit; a pulse right after each flash

    def bounds(self, res):
        top = self.z0 - max(c["value"] for c in self.cols) * self.k - self.ls * 2
        return skia.Rect.MakeLTRB(self.xs[0] - 500, top - 300, self.xs[-1] + 500, self.z0 + 1200)

    def cues(self):
        out = []
        for c in self.cols:
            if "rise" in c:
                out.append(("whoosh", c["rise"][0], 0.35, {}))
            for f in c.get("flash", []):
                out.append(("pop", f, 0.55, {}))
        return out

    def draw(self, c, res, t):
        a = ramp(t, self.t_in, 0.45) * self.fade(t)
        if a <= 0:
            return
        z0, n = self.z0, len(self.cols)
        # zero line
        c.drawLine(self.xs[0] - 160, z0, self.xs[-1] + 160, z0, paint(kit.MUTE, 0.75 * a, stroke=12))
        put(c, res, "0%", self.xs[0] - 200, z0 + 75, 220, kit.MUTE, 0.9 * a, "cond", 0.04, "right")
        # columns
        for i, col in enumerate(self.cols):
            x0, x1 = self.xs[i], self.xs[i + 1]
            v = self.val(i, t)
            on, pulse = self.lit(i, t)
            neg = v < 0
            rgb = STEEL if neg else JP_FILL
            yt = z0 - v * self.k
            rect = skia.Rect.MakeLTRB(x0 + 10, min(yt, z0), x1 - 10, max(yt, z0))
            if rect.height() > 1:
                k_top = (0.34 + 0.30 * on + 0.35 * pulse) * a
                k_bot = (0.05 + 0.10 * on) * a
                p0, p1 = (skia.Point(0, rect.top()), skia.Point(0, rect.bottom())) if not neg else \
                         (skia.Point(0, rect.bottom()), skia.Point(0, rect.top()))
                g = skia.GradientShader.MakeLinear([p0, p1], [skia.Color(*rgb, int(255 * clamp(k_top))),
                                                              skia.Color(*rgb, int(255 * clamp(k_bot)))])
                bp = skia.Paint(AntiAlias=True); bp.setShader(g)
                c.drawRect(rect, bp)
                if pulse > 0.02:
                    c.drawRect(rect.makeOutset(30, 30), paint(rgb, 0.35 * pulse * a, blur=70))
        # the rate line: one stepped path along the tops
        p = skia.Path()
        for i in range(n):
            x0, x1 = self.xs[i], self.xs[i + 1]
            y = z0 - self.val(i, t) * self.k
            if i == 0:
                p.moveTo(x0, y)
            else:
                p.lineTo(x0, y)
            p.lineTo(x1, y)
        c.drawPath(p, paint(JP, 0.30 * a, stroke=90, blur=40))
        c.drawPath(p, paint(JP, a, stroke=30))
        neg_seg = skia.Path(); y0 = z0 - self.val(0, t) * self.k
        neg_seg.moveTo(self.xs[0], y0); neg_seg.lineTo(self.xs[1], y0)
        c.drawPath(neg_seg, paint(STEEL, a, stroke=30))                       # the part below zero in steel
        # values above the steps, dates under the zero line
        for i, col in enumerate(self.cols):
            x0, x1 = self.xs[i], self.xs[i + 1]
            cx = (x0 + x1) / 2
            on, pulse = self.lit(i, t)
            if col.get("label") and not col.get("no_label"):
                la = a * (ramp(t, col["rise"][0] + col["rise"][1] * 0.8, 0.2) if "rise" in col else 1.0)
                v = self.val(i, t)
                ly = z0 - max(v, 0) * self.k - 95
                s = 1 + 0.16 * pulse
                c.save(); c.translate(cx, ly - self.ls * 0.35); c.scale(s, s); c.translate(-cx, -(ly - self.ls * 0.35))
                put(c, res, col["label"], cx, ly, self.ls, JP if on else CREAM, la, "cond", 0.03, "center", max_w=(x1 - x0) * 0.94)
                c.restore()
            da = a * (0.85 + 0.15 * on)
            lit_rgb = STEEL if col["value"] < 0 else JP
            put(c, res, col["date"], cx, z0 + 480, self.ds, lit_rgb if on else kit.MUTE, da, "cond", 0.05, "center", max_w=(x1 - x0) * 0.94)


class Seats(Item):
    """The Policy Board as a hemicycle of n seats (centre (x, y) = the middle of the arc's chord, radius R).
    yes = [(seat index, t)]: the seat fills crimson with a glow; wait = [(seat index, t)]: a light ring stays hollow."""
    z = 22

    def __init__(self, x, y, R, n, yes, wait, t_in, r=210, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.R, self.n, self.r = x, y, R, n, r
        self.yes, self.wait = dict(yes), dict(wait)

    def seat(self, i):
        th = math.pi * (1 - i / (self.n - 1))
        return self.x + self.R * math.cos(th), self.y - self.R * math.sin(th)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.R - 600, self.y - self.R - 600, self.x + self.R + 600, self.y + 600)

    def cues(self):
        return [("pop", t, 0.3, {}) for t in list(self.yes.values()) + list(self.wait.values())]

    def draw(self, c, res, t):
        a = ramp(t, self.t_in, 0.35) * self.fade(t)
        if a <= 0:
            return
        arc = skia.Path(); arc.addArc(skia.Rect.MakeLTRB(self.x - self.R, self.y - self.R, self.x + self.R, self.y + self.R), 180, 180)
        c.drawPath(arc, paint(kit.PANEL2, 0.9 * a, stroke=26))
        for i in range(self.n):
            x, y = self.seat(i)
            c.drawCircle(x, y, self.r, paint((14, 20, 34), 0.95 * a))
            c.drawCircle(x, y, self.r, paint(kit.MUTE, 0.45 * a, stroke=14))
            if i in self.yes:
                u = ease_out_back(ramp(t, self.yes[i], 0.3), 1.6)
                if u > 0:
                    c.drawCircle(x, y, self.r * 1.25, paint(JP, 0.35 * a * min(1, u), blur=50))
                    c.drawCircle(x, y, self.r * u, paint(JP_FILL, a))
                    c.drawCircle(x, y, self.r * u, paint(JP, a, stroke=16))
            if i in self.wait:
                u = ease_out_cubic(ramp(t, self.wait[i], 0.3))
                if u > 0:
                    c.drawCircle(x, y, self.r, paint(CREAM, 0.9 * a * u, stroke=22))
                    c.drawLine(x - self.r * 0.45, y, x - self.r * 0.45 + self.r * 0.9 * u, y, paint(CREAM, 0.9 * a * u, stroke=22))


class DashLine(Item):
    """A dashed level line that draws on from the left, with a label at its right end (above the line)."""
    z = 26

    def __init__(self, x0, x1, y, t_in, label=None, size=220, rgb=CREAM, width=16, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x0, self.x1, self.y, self.label, self.size, self.rgb, self.wd = x0, x1, y, label, size, rgb, width

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, self.y - self.size * 2, self.x1 + 200, self.y + 200)

    def cues(self):
        return [("pencil", self.t_in, 0.4, {"dur": 0.4})]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.1)
        u = ease_out_cubic(ramp(t, self.t_in, 0.45))
        if a <= 0 or u <= 0:
            return
        dp = paint(self.rgb, 0.95 * a, stroke=self.wd); dp.setPathEffect(skia.DashPathEffect.Make([70, 45], 0))
        c.drawLine(self.x0, self.y, self.x0 + (self.x1 - self.x0) * u, self.y, dp)
        if self.label:
            put(c, res, self.label, self.x1, self.y - 60, self.size, self.rgb, a * ramp(t, self.t_in + 0.3, 0.25), "cond", 0.06, "right")


class RangeCap(Item):
    """The light end of a horizontal bar that stands for a range (e.g. 4.00 to 4.25): a paler block that grows
    after the bar has landed, with thin stripes."""
    z = 21

    def __init__(self, x0, x1, y, h, t_in, rgb=FEDC, t_out=None):
        super().__init__(t_in, t_out, None, False)
        self.x0, self.x1, self.y, self.h, self.rgb = x0, x1, y, h, rgb

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 100, self.y - 100, self.x1 + 100, self.y + self.h + 100)

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, 0.3)) * self.fade(t)
        if u <= 0:
            return
        r = skia.Rect.MakeLTRB(self.x0, self.y, self.x0 + (self.x1 - self.x0) * u, self.y + self.h)
        c.save(); c.clipRect(r)
        c.drawRect(r, paint(self.rgb, 0.35))
        x = self.x0 - self.h
        while x < self.x1 + self.h:
            c.drawLine(x, self.y + self.h, x + self.h, self.y, paint(self.rgb, 0.7, stroke=18))
            x += 70
        c.restore()
        c.drawRect(r, paint(self.rgb, 0.9, stroke=8))


class CheckRow(Item):
    """A checklist row: a box, a label, and a tick that draws into the box on its word. (x, y) = the box's
    left edge and the label's baseline."""
    z = 72

    def __init__(self, x, y, text, size, t_in, t_tick, rgb=None, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.text, self.size, self.t_tick = x, y, text, size, t_tick
        self.rgb = rgb or JP
        b = size * 0.82
        self.box = skia.Rect.MakeXYWH(x, y - b * 0.98, b, b)
        p = skia.Path()
        p.moveTo(x + b * 0.18, y - b * 0.5); p.lineTo(x + b * 0.42, y - b * 0.2); p.lineTo(x + b * 0.98, y - b * 1.05)
        self.tick = p

    def bounds(self, res):
        w = text_width(res, self.text, self.size, "cond", 0.05)
        return skia.Rect.MakeLTRB(self.x - 200, self.y - self.size * 1.4, self.x + self.size * 1.3 + w + 200, self.y + 300)

    def cues(self):
        return [("pencil", self.t_tick, 0.7, {"dur": 0.3})]

    def draw(self, c, res, t):
        a = ramp(t, self.t_in, 0.25) * self.fade(t)
        if a <= 0:
            return
        c.drawRect(self.box, paint(CREAM, 0.9 * a, stroke=18))
        on = ramp(t, self.t_tick, 0.25)
        put(c, res, self.text, self.x + self.size * 1.15, self.y, self.size, CREAM if on < 1 else CREAM, a, "cond", 0.05, "left")
        u = ease_out_cubic(on)
        if u > 0:
            seg = partial_path(self.tick, u)
            tp = paint(self.rgb, a, stroke=self.size * 0.17); tp.setStrokeCap(skia.Paint.kRound_Cap); tp.setStrokeJoin(skia.Paint.kRound_Join)
            c.drawPath(seg, paint(self.rgb, 0.35 * a, stroke=self.size * 0.4, blur=30))
            c.drawPath(seg, tp)


class Arrow(Item):
    """A plain thick arrow glyph (the condensed font has no arrows): up or down, centred on (x, y), h tall."""
    z = 73

    def __init__(self, x, y, h, t_in, up=True, rgb=CREAM, t_out=None):
        super().__init__(t_in, t_out, None, False)
        self.x, self.y, self.h, self.up, self.rgb = x, y, h, up, rgb

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.h, self.y - self.h, self.x + self.h, self.y + self.h)

    def draw(self, c, res, t):
        a = ramp(t, self.t_in, 0.2) * self.fade(t)
        if a <= 0:
            return
        u = ease_out_back(ramp(t, self.t_in, 0.35), 1.5)
        h = self.h; w = h * 0.62; sh = h * 0.2
        s = 1 if self.up else -1
        dy = (1 - u) * h * 0.3 * s
        p = skia.Path()
        p.moveTo(0, -h / 2); p.lineTo(w / 2, -h / 2 + w * 0.55); p.lineTo(sh / 2, -h / 2 + w * 0.55)
        p.lineTo(sh / 2, h / 2); p.lineTo(-sh / 2, h / 2); p.lineTo(-sh / 2, -h / 2 + w * 0.55); p.lineTo(-w / 2, -h / 2 + w * 0.55); p.close()
        c.save(); c.translate(self.x, self.y + dy)
        if not self.up:
            c.scale(1, -1)
        c.drawPath(p, paint(self.rgb, a))
        c.restore()


# ------------------------------------------------------------------ the film
def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    film = Film(doc.duration, fps=30, look=LOOK)
    S = kit.use_look(LOOK)
    kit._cur.update(accent=JP)                     # this film's accent for every kit item made below
    S.accent = JP
    film.look["grain"] = 0.016
    film.look["vignette"] = 0.55
    film.fade_in, film.fade_out = 0.0, 0.25
    add, cue = film.add, film.cue
    film.room_tone = [[0, doc.duration]]
    cam = Cam(film, "short")
    res = doc.res()
    add(CaptionBand(film))
    dur = doc.duration

    def blk(t, x, y, w, h, zoom, rot=0.0, strength=0.3, radius=None, light=None):
        """A block centred in the safe box at a given zoom, under a wide, gentle light."""
        return cam(t, x, y, zoom, rot, radius=radius or max(w, h) * 1.1, strength=strength, light=light, at=0.35, ax=0.44)

    # ============================================================ 1-2  HOOK (frame 0): question, BoJ at night, 1.5 %
    news = add(Tag("MONEY NEWS", XL - CW / 2, TOP, 250, -1.0, rgb=JP_FILL, text_rgb=(255, 250, 246), align="left", sfx=False))
    add(Txt("DEC 18, 2026", XL + CW / 2, TOP + 280, 240, -1.0, rgb=S.mute, align="right", track=0.08))
    qlines = ["WHY IS JAPAN", "RAISING RATES?"]
    qs = min(fit(res, ln, CW, "cond", 0.04, cap=CW * 0.24) for ln in qlines)
    cur = TOP + 330 + 150
    for i, ln in enumerate(qlines):
        cur += qs * (0.80 if i == 0 else 1.0)
        add(Txt(ln, XL, cur, qs, -2.0, rgb=JP if i == 1 else S.ink))
    add(PenMark("underline", XL, cur + qs * 0.15, text_width(res, qlines[1], qs, "cond", 0.04) * 1.02, qs * 0.05, t_in=-1.0, dur=0.55,
                width=max(20, qs * 0.038), seed=2, rgb=JP, sfx=False))
    PW = 3050
    ph = PW * doc.meta["P01"]["h"] / doc.meta["P01"]["w"]
    p_top = cur + qs * 0.32 + 120
    boj = add(Print("P01", XL, p_top + ph / 2, PW, rot=-0.8, t_in=-1.0, pin=False, border=0.02, sfx=False))
    p_bot = p_top + ph + PW * 0.02
    NS = 1250                                      # the payoff number
    py = p_bot + 180 + NS * 0.80                   # its baseline
    nx = XL - CW / 2 + 40
    pay = add(Num(nx, py, NS, RATE_NEW, -1.0, dur=0.01, decimals=1, suffix="%", rgb=JP, align="left", sfx=False))
    pw_ = pay.width(res)
    rx = nx + pw_ + 170                            # right column beside the number
    add(Txt("JAPAN'S", rx, py - NS * 0.72 + 250, 260, -1.0, rgb=S.ink, align="left", track=0.08))
    add(Txt("POLICY RATE", rx, py - NS * 0.72 + 560, 260, -1.0, rgb=S.ink, align="left", track=0.08, max_w=XL + CW / 2 - rx))
    hs = 300
    hi_tag = add(Tag("HIGHEST SINCE 1995", XL, py + 190, hs, -1.0, rgb=CREAM, text_rgb=NAVY, sfx=False))
    hi_w = hi_tag.width(res)
    src_y = py + 190 + hs * 1.25 + 300
    add(Txt("SOURCE: BANK OF JAPAN", XL, src_y, 205, -1.0, rgb=S.mute, track=0.08))
    HB = src_y + 60
    hcy, hh = (TOP + HB) / 2, HB - TOP
    # line 1: the ring lands on HIGHEST SINCE 1995
    marks = []                                     # line 1-2 marks on the hook: they leave before the loop's last frame
    marks.append(PenMark("ellipse", XL, py + 190 + hs * 0.62, hi_w + 420, hs * 2.1, t_in=W(1, "thirty") - 0.1, dur=0.5, width=26, seed=4, rot=-1.5, rgb=JP))
    add(marks[-1])
    cue("impact", 0.04, 0.4)
    # line 2: the date, the building, the quarter point
    dw = text_width(res, "DEC 18, 2026", 240, "cond", 0.08)
    marks.append(PenMark("underline", XL + CW / 2 - dw / 2, TOP + 340, dw * 1.05, 30, t_in=W(2, "December") - 0.05, dur=0.4, width=22, seed=6, rgb=JP))
    add(marks[-1])
    bx, by_ = doc.on(boj, 0.30, 0.74)
    marks.append(Tag("HEAD OFFICE \u00b7 TOKYO", bx, by_, 230, W(2, "Bank") - 0.05, rot=-0.8, rgb=JP_FILL, text_rgb=(255, 250, 246)))
    add(marks[-1])
    marks.append(Tag("+0.25 POINT", XL + CW / 2 - 60, p_bot - 170, 300, W(2, "quarter") - 0.05, rot=-3.0, rgb=JP_FILL, text_rgb=(255, 250, 246),
            align="right"))
    add(marks[-1])
    cue("impact", W(2, "quarter") - 0.03, 0.45)
    z0 = cam.fit(CW + 200, hh, 0.93)
    blk(0.0, XL, hcy, CW, hh, z0, -0.5, strength=0.14)
    blk(1.3, XL, hcy, CW, hh, z0 * 1.02, -0.3, strength=0.16)
    blk(E(1), XL, hcy + 40, CW, hh, z0 * 1.035, -0.1, strength=0.2)
    def anchor(t, x, y_top, zoom, rot=0.0, strength=0.42, light=None, radius=2600):
        """Camera with world line y_top just inside the top edge of the frame (nothing above it is cut in half)."""
        return cam(t, x, y_top, zoom, rot, radius=radius, strength=strength, light=light, at=0.012)
    pt_ = p_top - 90
    anchor(L(2) + 0.5, XL, pt_, 0.95, 0.3, light=(XL, p_top + ph * 0.55))                         # into the building
    anchor(W(2, "Bank") + 0.4, XL, pt_, 0.965, 0.4, light=(XL, p_top + ph * 0.6))
    anchor(W(2, "quarter") + 0.25, XL, pt_, 0.98, 0.1, light=(XL + 300, p_bot))                   # the chip and the number
    anchor(E(2) + 0.1, XL, pt_, 0.99, 0.0, light=(XL + 300, p_bot + 300))

    # ============================================================ 3, 5, 6  THE STAIRCASE
    t_stairs = L(3) - 0.45
    t_rise = W(3, "one") - 0.3
    cols = []
    for i, (d, v, lab) in enumerate(STEPS):
        cols.append(dict(value=v, label=lab, date=d, w=COLW[i]))
    cols[7].update(rise=(t_rise, 0.5, RATE_OLD), no_label=True)
    cols[0]["no_label"] = True                     # its value is the big -0.1% of line 5
    cols[0]["flash"] = [W(5, "below") - 0.05]
    cols[5]["flash"] = [W(6, "June") - 0.05]
    cols[6]["flash"] = [W(6, "September") - 0.05]
    cols[7]["flash"] = [W(3, "half") - 0.05, W(6, "December") - 0.05]
    st = add(Staircase(X0, Z, SC, cols, t_stairs))
    x7a, x7b = col_x(7)
    x7 = (x7a + x7b) / 2
    top7 = Z - RATE_NEW * SC
    big = add(Num(x7 - 150, top7 - 170, 900, RATE_NEW, W(3, "one") - 0.05, dur=0.01, decimals=1, suffix="%", rgb=JP, hit=0.5))
    add(Txt("EFFECTIVE DEC 21", x7 - 150, top7 - 170 - 900 * 0.8 - 110, 215, W(3, "half") + 0.1, rgb=S.mute, track=0.08))
    # the title, in the empty corner above the low steps
    TX = -2050
    add(Txt("JAPAN'S POLICY RATE", TX, Z - 2700, 370, t_stairs + 0.1, rgb=S.ink, track=0.05, max_w=3000))
    add(Txt("BANK OF JAPAN DECISIONS, 2016 \u2013 2026", TX, Z - 2330, 210, t_stairs + 0.2, rgb=S.mute, track=0.07, max_w=3000))
    # line 5: below zero
    x0a, x0b = col_x(0)
    x0c = (x0a + x0b) / 2
    add(Tag("BELOW ZERO", x0c, Z - 1300, 330, W(5, "below") - 0.05, rgb=STEEL, text_rgb=NAVY))
    add(Num(x0c, Z - 330, 560, -0.1, W(5, "zero") - 0.1, dur=0.01, decimals=1, suffix="%", rgb=STEEL, fmt=lambda v: "-0.1%"))
    add(PenMark("ellipse", (col_x(1)[0] + col_x(1)[1]) / 2, Z + 400, 980, 380, t_in=W(5, "March") - 0.05, dur=0.4, width=22, seed=8,
                rot=-2, rgb=JP))
    # line 6: the three hikes of 2026
    bx0, bx1 = col_x(5)[0] + 40, col_x(7)[1] - 40
    yb = Z + 640
    add(kit._Rule(bx0, yb, bx1, yb, W(6, "third") - 0.1, JP, width=18))
    add(Tag("3 HIKES IN 2026", (bx0 + bx1) / 2, yb + 90, 300, W(6, "third"), rgb=JP_FILL, text_rgb=(255, 250, 246)))
    # camera: land on the top step as it rises
    cam(L(3) + 0.35, x7 - 500, top7 - 250, 0.9, -0.3, radius=2600, strength=0.45)
    cam(W(3, "half") + 0.35, x7 - 450, top7 - 280, 0.93, -0.1, radius=2500, strength=0.45)

    # ============================================================ 4  THE VOTE (top right): nine seats
    SY = -1900                                     # the hemicycle's chord (its lowest seats)
    R = 1350
    t_seats = L(4) - 0.4
    add(Txt("THE VOTE", XR, SY - R - 520, 330, t_seats, rgb=S.mute, track=0.12))
    ty = W(4, "Seven") - 0.08
    yes = [(i, ty + 0.06 * i) for i in range(VOTE_YES)]
    tw_ = W(4, "wait") - 0.1
    wait = [(7, tw_), (8, tw_ + 0.08)]
    seats = add(Seats(XR, SY, R, 9, yes, wait, t_seats))
    add(Num(XR - 250, SY - 120, 1000, VOTE_YES, ty, dur=0.01, rgb=JP, align="right", hit=0.4))
    add(Txt("\u2013", XR - 70, SY - 120, 1000, W(4, "Two") - 0.1, rgb=S.mute))
    add(Num(XR + 110, SY - 120, 1000, VOTE_NO, W(4, "Two") - 0.05, dur=0.01, rgb=CREAM, align="left"))
    add(Txt("YES", XR - 800, SY + 380, 290, ty + 0.2, rgb=JP, track=0.1))
    add(Txt("AGAINST", XR + 700, SY + 380, 290, tw_ + 0.1, rgb=CREAM, track=0.1))
    add(Txt("ASADA \u00b7 SATO", XR + 700, SY + 690, 230, tw_ + 0.3, rgb=S.mute, track=0.1))
    add(Txt("BANK OF JAPAN POLICY BOARD, DEC 18, 2026", XR, SY + 1050, 200, ty + 0.4, rgb=S.mute, track=0.07, max_w=3200))
    s_top = SY - R - 520 - 330
    s_bot = SY + 1100
    cam(L(4) + 0.35, XR - 120, SY - 650, 0.92, 0.3, radius=2700, strength=0.45)
    cam(W(4, "wait") + 0.2, XR - 110, SY - 600, 0.95, 0.1, radius=2700, strength=0.45)
    cam(E(4) + 0.15, XR - 110, SY - 590, 0.955, 0.0, radius=2700, strength=0.45)

    # ============================================================ 5-6  down to the foot of the stairs, then climb
    cam(L(5) + 0.45, x0c + 600, Z - 650, 0.9, -0.3, radius=2600, strength=0.45)
    cam(W(5, "below") + 0.3, x0c + 550, Z - 620, 0.93, -0.1, radius=2500, strength=0.45)
    cam(E(5) + 0.05, x0c + 560, Z - 630, 0.935, 0.0, radius=2500, strength=0.45)
    x5 = sum(col_x(5)) / 2
    cam(W(6, "this") + 0.1, -300, Z - 800, 0.86, 0.3, radius=3000, strength=0.4)
    cam(W(6, "June") + 0.25, x5 + 350, Z - 1450, 0.84, 0.4, radius=3000, strength=0.4)
    cam(W(6, "December") + 0.3, x7 - 1000, Z - 1500, 0.86, 0.2, radius=3000, strength=0.4,
        light=(x5 + 400, Z - 1300))
    cam(E(6) + 0.1, x7 - 1010, Z - 1480, 0.87, 0.1, radius=3000, strength=0.4, light=(x5 + 400, Z - 1300))
    add(Shade(XR - 1950, s_top - 300, XR + 1950, s_bot + 150, L(5) + 0.2, None, strength=0.8))    # seats step back (t_out set below)

    # ============================================================ 7-8  WHY NOW? prices vs the 2 % target (row 3, right)
    t_why = W(7, "why") - 0.1
    cue("riser", L(7) - 0.9, 0.3, dur=0.9 + (t_why - L(7)))            # the re-hook: WHY NOW?
    wy = R3 + 820
    add(Txt("WHY NOW?", XR, wy, 900, t_why, rgb=JP, type_on=0.35))
    add(PenMark("underline", XR, wy + 120, text_width(res, "WHY NOW?", 900, "cond", 0.04) * 1.0, 40, t_in=W(7, "now") + 0.05, dur=0.35,
                width=28, seed=3, rgb=S.ink))
    add(Txt("PRICES, EXCL. FRESH FOOD, VS A YEAR EARLIER", XR, wy + 560, 215, W(7, "prices") - 0.1, rgb=S.mute, track=0.07, max_w=3300))
    base = wy + 560 + 2900
    BH_ = 2300
    tgt_t = W(7, "check") - 0.1
    six = W(8, "six") - 0.1
    bars = add(Bars(XR, base, [
        dict(label="TARGET", sub="BANK OF JAPAN", value=TARGET, t=tgt_t, dur=0.4, rgb=(120, 132, 156), vrgb=CREAM,
             fmt=lambda v: "2%" if v >= TARGET - 1e-6 else ""),
        dict(label="NOVEMBER", sub="2026", value=CORE_CPI_NOV, t=six - 0.55, dur=0.6, rgb=JP_FILL, vrgb=JP,
             fmt=lambda v, t0=six: "2.6%" if v >= CORE_CPI_NOV - 1e-6 else ""),
    ], height=BH_, bar_w=1050, pitch=1650, t_in=L(7) + 0.2, label_size=270, sub_size=190, value_size=520, sfx=True))
    ty2 = base - TARGET / CORE_CPI_NOV * BH_
    add(DashLine(XR - 1700, XR + 1700, ty2, W(8, "target") - 0.15))
    add(Txt("STATISTICS BUREAU OF JAPAN, DEC 18, 2026", XR, base + 880, 200, W(8, "November") - 0.1, rgb=S.mute, track=0.07, max_w=3300))
    why_bot = base + 940
    anchor(L(7) + 0.45, XR, R3 - 60, 0.88, -0.3, light=(XR, wy), radius=2800)
    anchor(W(7, "prices") + 0.2, XR, R3 - 60, 0.89, -0.2, light=(XR, wy + 1500), radius=3000)
    anchor(L(8) + 0.35, XR, R3 + 120, 0.9, 0.2, light=(XR, base - 1300), radius=3000)
    anchor(W(8, "six") + 0.35, XR, R3 + 140, 0.91, 0.3, light=(XR + 300, base - 1500), radius=3000)
    anchor(W(8, "target") + 0.2, XR, R3 + 150, 0.915, 0.2, light=(XR, base - 1500), radius=3000)
    add(Shade(-4000, st.bounds(res).top() - 100, 4000, Z + 1250, L(7) + 0.15, None, strength=0.8))       # the stairs step back

    # ============================================================ 9  THE WEAK YEN (row 3, left)
    YW = 3000
    yh = YW * doc.meta["P02"]["h"] / doc.meta["P02"]["w"]
    y_top = R3 + 150
    add(Print("P02", XL, y_top + yh / 2, YW, rot=1.0, t_in=W(9, "weak") - 0.15, pin=False, border=0.02))
    add(Tag("WEAK YEN", XL - YW / 2 + 120, y_top + yh - 180, 300, W(9, "yen") - 0.05, rot=1.0, rgb=JP_FILL, text_rgb=(255, 250, 246),
            align="left"))
    ny = y_top + yh + 1050
    add(Num(XL, ny, 880, YEN_PER_USD, W(9, "hundred") - 0.15, dur=0.01, fmt=lambda v: "$1 = \u00a5161", rgb=CREAM, hit=0.45, max_w=3300))
    add(Txt("DEC 18, 2026  \u00b7  REUTERS", XL, ny + 380, 205, W(9, "per") - 0.05, rgb=S.mute, track=0.08))
    imp_y = ny + 640
    imp = Tag("IMPORT COSTS", XL - 250, imp_y, 360, W(9, "import") - 0.1, rot=-2.0, rgb=JP_FILL, text_rgb=(255, 250, 246))
    add(imp)
    iw = imp.width(res)
    add(Arrow(XL - 250 + iw / 2 + 330, imp_y + 230, 560, W(9, "costs") - 0.1, up=True, rgb=JP))
    cue("impact", W(9, "import") - 0.08, 0.4)
    yen_bot = imp_y + 520
    anchor(L(9) + 0.4, XL + 60, R3 - 60, 0.9, 0.3, light=(XL, y_top + yh * 0.5), radius=2800)
    anchor(W(9, "hundred") + 0.3, XL + 60, R3 - 40, 0.91, 0.2, light=(XL, ny - 300), radius=2900)
    anchor(W(9, "import") + 0.2, XL + 60, R3 - 20, 0.92, 0.0, light=(XL, ny + 200), radius=2900)
    anchor(E(9) + 0.15, XL + 60, R3 - 10, 0.925, -0.1, light=(XL, ny + 200), radius=2900)
    add(Shade(XR - 1950, R3 - 100, XR + 1950, why_bot + 150, L(9) + 0.2, None, strength=0.86))

    # ============================================================ 10  THE FED, SAME SCALE (row 4, left)
    FW_ = 2900
    fh = FW_ * doc.meta["P03"]["h"] / doc.meta["P03"]["w"]
    f_top = R4 + 100
    add(Print("P03", XL, f_top + fh / 2, FW_, rot=-1.0, t_in=W(10, "America") - 0.1, pin=False, border=0.02))
    add(Tag("US FEDERAL RESERVE", XL, f_top + fh - 120, 270, W(10, "Fed") - 0.05, rot=-1.0, rgb=CREAM, text_rgb=NAVY))
    hb_y = f_top + fh + 420
    HW = 3300
    four = W(10, "four") - 0.1
    hb = add(HBars(XL, hb_y, HW, [
        dict(label="BANK OF JAPAN", sub="DEC 18, 2026", value=RATE_NEW, t=L(10) + 0.1, dur=0.5, rgb=JP_FILL,
             fmt=lambda v: "1.5%" if v >= RATE_NEW - 1e-6 else ""),
        dict(label="US FED", sub="DEC 9, 2026", value=FED_LO, t=four, dur=0.6, rgb=FEDC,
             fmt=lambda v: "4.00\u20134.25%" if v >= FED_LO - 1e-6 else ""),
    ], t_in=L(10), bar_h=440, gap=260, label_size=280, value_size=330, vmax=FED_HI))
    x_lo = XL - HW / 2 + HW * FED_LO / FED_HI
    add(RangeCap(x_lo, XL + HW / 2, hb.row_y(1) - 220, 440, four + 0.65))
    add(Txt("SAME SCALE  \u00b7  FOMC STATEMENT, DEC 9, 2026", XL, hb_y + hb.height() + 330, 200, four + 0.3, rgb=S.mute, track=0.07,
            max_w=3300))
    fed_bot = hb_y + hb.height() + 400
    cam(L(10) + 0.4, XL + 100, f_top + fh * 0.7, 0.9, -0.3, radius=2800, strength=0.42)
    cam(W(10, "four") + 0.3, XL + 50, hb_y + 200, 0.89, -0.1, radius=3000, strength=0.42)
    cam(E(10) + 0.15, XL + 50, hb_y + 230, 0.9, 0.1, radius=3000, strength=0.42)
    add(Shade(XL - 1950, R3 - 100, XL + 1950, yen_bot + 150, L(10) + 0.15, None, strength=0.86))

    # ============================================================ 11-13  WHAT IT MEANS IN JAPAN (row 4, right)
    my = R4 + 380
    add(Txt("WHAT IT MEANS IN JAPAN", XR, my, 300, L(11) - 0.15, rgb=S.mute, track=0.1, max_w=3300))
    ny2 = my + 900
    add(Node(XR - 850, ny2, 1580, 1080, W(11, "savers") - 0.1, title="SAVERS", sub="MORE INTEREST", kind="tint", rgb=GREEN))
    add(Node(XR + 850, ny2, 1580, 1080, W(11, "borrowers") - 0.1, title="BORROWERS", sub="HIGHER COSTS", kind="tint", rgb=JP))
    add(Arrow(XR - 850 + 650, ny2 - 600, 380, W(11, "more") - 0.05, up=True, rgb=GREEN))
    add(Arrow(XR + 850 + 650, ny2 - 600, 380, W(11, "pay") - 0.05, up=True, rgb=JP))
    n1 = ny2 + 540 + 330
    for k, ln in enumerate(["AFTER JUNE'S HIKE, JAPAN'S 3 MEGABANKS RAISED",
                            "SAVINGS RATES 0.3% TO 0.4%; 2 RAISED PRIME RATES",
                            "JIJI PRESS, JUN 17, 2026"]):
        add(Txt(ln, XR, n1 + 250 * k, 190, W(11, "pay") + 0.1 + 0.08 * k, rgb=S.mute, track=0.05, max_w=3300))
    cy0 = n1 + 500 + 540
    add(Txt("YOUR MOVE: CHECK", XR - 1650, cy0, 330, W(12, "Rates") - 0.05, rgb=JP, align="left", track=0.08))
    add(CheckRow(XR - 1650, cy0 + 520, "WHAT YOUR SAVINGS PAY", 300, W(12, "live") - 0.05, W(12, "savings") - 0.05))
    add(CheckRow(XR - 1650, cy0 + 960, "WHAT YOUR LOANS COST", 300, W(12, "live") + 0.05, W(12, "loan") - 0.05))
    py2 = cy0 + 1330
    t_pr, t_yen = W(13, "Prices") - 0.08, W(13, "yen") - 0.08
    pt = add(Tag("PRICES", XR - 1650, py2, 340, t_pr, rgb=JP_FILL, text_rgb=(255, 250, 246), align="left"))
    pw2 = pt.width(res)
    add(Arrow(XR - 1650 + pw2 + 230, py2 + 215, 400, t_pr + 0.1, up=True, rgb=JP))
    yt = add(Tag("YEN", XR + 250, py2, 340, t_yen, rgb=CREAM, text_rgb=NAVY, align="left"))
    add(Arrow(XR + 250 + yt.width(res) + 230, py2 + 215, 400, t_yen + 0.1, up=False, rgb=CREAM))
    mean_bot = py2 + 340 * 1.25 + 60
    anchor(L(11) + 0.4, XR, R4 - 120, 0.9, 0.3, light=(XR, ny2 - 100), radius=2800)
    anchor(W(11, "borrowers") + 0.3, XR, R4 - 110, 0.91, 0.1, light=(XR, ny2 + 200), radius=2900)
    anchor(L(12) + 0.35, XR, R4 - 40, 0.92, -0.2, light=(XR, cy0 + 300), radius=2800)
    anchor(W(12, "loan") + 0.2, XR, R4 - 20, 0.93, -0.1, light=(XR, cy0 + 500), radius=2800)
    anchor(W(13, "yen") + 0.1, XR, R4 + 60, 0.935, 0.1, light=(XR, py2 - 300), radius=2800)
    anchor(W(13, "so") - 0.05, XR, R4 + 70, 0.94, 0.15, light=(XR, py2 - 300), radius=2800)
    add(Shade(XL - 1950, R4 - 100, XL + 1950, fed_bot + 150, L(11) + 0.15, None, strength=0.86))

    # ============================================================ the pull-back: the whole board, the question again (loop)
    # whole board under the question, then a dive back into the hook: the last frame is the first frame (loop)
    t_move = W(13, "so") + 0.35
    t_dive = t_move + 0.5
    t_home = dur - 0.3                             # back on the frame-0 shot, held to the end
    t_back = t_move - 0.55
    for it in film.items:
        if isinstance(it, Shade):
            it.t_out = t_back
    board = (XL - CW / 2 - 150, TOP - 80, XR + CW / 2 + 150, mean_bot + 80)
    e = end_card(film, doc, "WHY IS JAPAN RAISING RATES?", board, t_move=t_move, t_in=t_move - 0.3, keys=False,
                 sub="SOURCES: BANK OF JAPAN \u00b7 STATISTICS BUREAU \u00b7 FED \u00b7 REUTERS", frac=0.042)
    bcx, bcy = (board[0] + board[2]) / 2, (board[1] + board[3]) / 2
    film.cam(t_move, *e.cam, e.zoom, 0.0); film.focus(t_move, bcx, bcy, 16000, 0.15)
    film.cam(t_dive, e.cam[0], e.cam[1] - 150, e.zoom * 1.02, 0.0); film.focus(t_dive, bcx, bcy, 16000, 0.15)
    e.label.t_out = t_dive - 0.1
    if e.sub is not None:
        e.sub.t_out = t_dive - 0.1
    for m in marks:
        m.t_out = t_dive - 0.3
    blk(t_home, XL, hcy, CW, hh, z0, -0.5, strength=0.14)                                       # = the frame-0 key
    blk(dur, XL, hcy, CW, hh, z0, -0.5, strength=0.14)
    film.fade_out = 0.0                            # the last frame IS the first frame: no dip to black on the loop
    if "--report" in sys.argv:
        print(T.report())
    print(f"hook zoom {z0:.3f}  dur {dur:.2f}  t_move {t_move:.2f}", file=sys.stderr)
    return film
