"""096 CREDIT CARD MINIMUM PAYMENT TRAP: $5,000 TAKES 16 YEARS.  Vertical Short (1080x1920), this film's own PLUM board
(brushed aubergine metal, the finish of a metal card: make_board.py), HOT PINK accent for the trap (the minimum, the
interest), MINT for the way out (the fixed payment, the rule). Remake of 014_minimum_payment_trap_us: every number comes
from facts.py (the old spec's example, simulation and asserts, re-run; plus checks of every string shown); script.json
fact_notes maps them line by line. Nothing was researched again. Everything is labelled an EXAMPLE on screen.

One board read like a page, in three rows; the camera reads it left to right, then does a carriage return:

    row 0     A  HOOK (frame 0): PAY ONLY THE MINIMUM?          B  THE STATEMENT: a card-terminal photo and an example
              an example card $5,000 -> 16 YEARS        ---->      statement; NEW BALANCE $5,000.00 is big, the minimum
                                                                   due ($141.67) small: the camera pushes in to it
                                                                             |
    row 1     F  THE RULE (lines 12-14), under the hook             C  THE FORMULA: 1% OF WHAT YOU OWE + INTEREST, and
                 PAY IT IN FULL / ALL YOU CAN / PAUSE THE CARD         two bars that shrink together (balance, minimum)
                 MINIMUM ONLY, struck through                                |
                     ^                                  <----- carriage return
    row 2     D  THE LONG ROAD, one chart as wide as the board, two panels sharing the years:
                 top: BALANCE STILL OWED (a white line that crawls from $5,000 to zero in 16 years 5 months)
                 bottom: INTEREST PAID SO FAR (a pink pile that climbs past the $5,000 spent, to $7,673 = 1.5x)
                 then the mint $300-a-month plan: the balance dives to zero in 21 months, interest stops at $1,022

The camera tracks the pen along the chart, whips back for the mint plan, pulls back over the whole chart, rises to the
rule, and on the last words rises once more to the opening frame (the Short loops: the last frame IS frame 0).

World units are 4K px at zoom 1; a vertical frame at zoom z shows 3840/z x 6827/z. kit.Cam keeps every hero in the top
70 % / left 88 %; kit.CaptionBand keeps the caption band clean. Every time comes from the voice (kit.Timing: heard word
times). Figures are fixed strings from facts.py, never a rolling counter.

Items written here: Glow (a soft sheen pool on the metal), Veil (from 080), PlainCard (a generic card drawn in code, no
brand), Statement (an example statement page), Marker (a highlighter in any colour), ShrinkBar (a bar that follows a
simulated series), Series (a line or a filled pile that draws on along a simulated series, with a pen tip), Dashed (a
dashed rule that draws on), Cursor (a faint time cursor), Bracket, Check, Dot.
"""
import math
import pathlib
import sys

import skia

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "_kit"))                                    # films/_kit
sys.path.insert(0, str(HERE))                                                    # facts.py, make_board.py
import kit                                                                       # noqa: E402
import facts as F                                                                # noqa: E402
import make_board as BOARD                                                       # noqa: E402
from kit import Cam, CaptionBand, Tag, Timing, Txt, fit  # noqa: E402
from engine import (LOOKS, SAMPLING, Film, Item, PenMark, Print, Stamp, clamp, draw_text, ease_in_out,  # noqa: E402
                    ease_out_back, ease_out_cubic, paint, paper_fill, partial_path, ramp, text_width, tile_image)

# ------------------------------------------------------------------ the look
INK = (250, 244, 252)            # lilac white type
MUTE = (204, 184, 214)           # small print on the plum metal
PINK = (255, 84, 160)            # the trap: the minimum, the interest
MINT = (72, 232, 172)            # the way out: the fixed payment, the rule
DARK = (40, 14, 44)              # type on a pink or mint block
BG = (20, 10, 24)
DIM = (8, 3, 10)
PAPER_INK = (40, 28, 48)
PAPER_MUTE = (150, 140, 158)
SHEEN = (150, 90, 190)           # the metal's sheen

# ------------------------------------------------------------------ the board
XL, XR = -2600, 2600             # column centres (rows 0 and 1)
CW = 3500                        # cluster width
R0, R1, R2 = 0, 6000, 12000      # row tops
FH = kit.FORMATS["short"]["fh"]


def rrect(x0, y0, x1, y1, r):
    return skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y1), r, r)


def smooth(u):
    """Half linear, half smoothstep: a pen that starts and stops gently but keeps moving."""
    u = clamp(u)
    return 0.5 * u + 0.5 * u * u * (3 - 2 * u)


def keyed(keys):
    """t -> value through [(t, v), ...] keys (eased between keys, held outside)."""
    ks = sorted(keys)

    def f(t):
        if t <= ks[0][0]:
            return ks[0][1]
        for (ta, va), (tb, vb) in zip(ks, ks[1:]):
            if t < tb:
                return va + (vb - va) * smooth((t - ta) / max(1e-6, tb - ta))
        return ks[-1][1]
    return f


# ------------------------------------------------------------------ items
class Glow(Item):
    """A soft pool of light on the metal (screen blend), so the dark board is never flat."""
    z = -90

    def __init__(self, x, y, r, a=0.2, rgb=SHEEN, t_in=-2.0, t_out=None):
        super().__init__(t_in, t_out, None, False)
        self.x, self.y, self.r, self.a, self.rgb = x, y, r, a, rgb

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.r, self.y - self.r, self.x + self.r, self.y + self.r)

    def draw(self, c, res, t):
        k = (ramp(t, self.t_in, 0.5) if self.t_in > 0 else 1.0) * self.fade(t)
        if k <= 0:
            return
        A = self.a * k
        g = skia.GradientShader.MakeRadial(skia.Point(self.x, self.y), self.r,
                                           [skia.Color(*self.rgb, int(255 * A)), skia.Color(*self.rgb, int(255 * A * 0.35)),
                                            skia.Color(*self.rgb, 0)], [0.0, 0.45, 1.0])
        p = skia.Paint(AntiAlias=True); p.setShader(g); p.setBlendMode(skia.BlendMode.kScreen)
        c.drawCircle(self.x, self.y, self.r, p)


class Veil(Item):
    """(from 080) Lets an old cluster sink back into the board: the board's own texture drawn over a world rectangle
    (same world-anchored tiles, so no patch shows). t_out lifts it."""
    z = 90

    def __init__(self, film, x0, y0, x1, y1, t_in, t_out=None, strength=0.92, dur=0.5):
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


class PlainCard(Item):
    """A generic payment card drawn in code (an illustration: no bank, no network logo): plum-lilac face with a sheen,
    a chip, the contactless mark, EXAMPLE CARD, and a balance. (x, y) = centre, w = width (ISO ratio 1.586).
    It slides in from (dx, dy) at t_in (t_in <= 0: already there)."""
    z = 30

    def __init__(self, x, y, w, t_in=-2.0, amount="$5,000", label="BALANCE", rot=0.0, slide=(0, 0), t_out=None):
        super().__init__(t_in, t_out, None, t_in > 0)
        self.x, self.y, self.w, self.h = x, y, w, w / 1.586
        self.amount, self.label, self.rot, self.slide = amount, label, rot, slide
        self.dim = None

    def bounds(self, res):
        r = self.w * 0.8 + abs(self.slide[0]) + abs(self.slide[1])
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def cues(self):
        return [("slide", self.t_in, 0.5, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, 0.45)) if self.t_in > 0 else 1.0
        a = (ramp(t, self.t_in, 0.12) if self.t_in > 0 else 1.0) * self.fade(t)
        if a <= 0:
            return
        w, h = self.w, self.h
        dx, dy = self.slide[0] * (1 - u), self.slide[1] * (1 - u)
        c.save(); c.translate(self.x + dx, self.y + dy); c.rotate(self.rot + 4 * (1 - u))
        R = 0.055 * w
        body = rrect(-w / 2, -h / 2, w / 2, h / 2, R)
        c.drawRRect(rrect(-w / 2 + 40, -h / 2 + 60, w / 2 + 40, h / 2 + 60, R), paint((0, 0, 0), 0.55 * a, blur=60))
        g = skia.GradientShader.MakeLinear([skia.Point(-w / 2, -h / 2), skia.Point(w / 2, h / 2)],
                                           [skia.Color(150, 98, 172, int(255 * a)), skia.Color(92, 50, 112, int(255 * a)),
                                            skia.Color(56, 26, 70, int(255 * a))], [0.0, 0.55, 1.0])
        bp = skia.Paint(AntiAlias=True); bp.setShader(g)
        c.drawRRect(body, bp)
        # a diagonal sheen band
        c.save(); c.clipRRect(body, skia.ClipOp.kIntersect, True)
        sg = skia.GradientShader.MakeLinear([skia.Point(-w * 0.2, -h / 2), skia.Point(w * 0.15, h / 2)],
                                            [skia.Color(255, 255, 255, 0), skia.Color(255, 240, 255, int(46 * a)), skia.Color(255, 255, 255, 0)],
                                            [0.0, 0.5, 1.0])
        sp = skia.Paint(AntiAlias=True); sp.setShader(sg)
        c.drawRect(skia.Rect.MakeLTRB(-w / 2, -h / 2, w / 2, h / 2), sp)
        c.restore()
        c.drawRRect(body, paint((255, 235, 255), 0.22 * a, stroke=8))
        # chip
        cw_, ch_ = 0.15 * w, 0.115 * w
        cx0, cy0 = -w / 2 + 0.09 * w, -h / 2 + 0.33 * h
        cg = skia.GradientShader.MakeLinear([skia.Point(cx0, cy0), skia.Point(cx0 + cw_, cy0 + ch_)],
                                            [skia.Color(240, 214, 140, int(255 * a)), skia.Color(176, 140, 64, int(255 * a))])
        cp = skia.Paint(AntiAlias=True); cp.setShader(cg)
        c.drawRRect(rrect(cx0, cy0, cx0 + cw_, cy0 + ch_, 0.02 * w), cp)
        lp = paint((120, 92, 40), 0.75 * a, stroke=max(4, 0.004 * w))
        c.drawLine(cx0, cy0 + ch_ / 3, cx0 + cw_, cy0 + ch_ / 3, lp)
        c.drawLine(cx0, cy0 + 2 * ch_ / 3, cx0 + cw_, cy0 + 2 * ch_ / 3, lp)
        c.drawLine(cx0 + cw_ / 2, cy0, cx0 + cw_ / 2, cy0 + ch_, lp)
        # contactless mark: three arcs
        ax0, ay0 = cx0 + cw_ + 0.08 * w, cy0 + ch_ / 2
        for k in range(3):
            rr = 0.03 * w + k * 0.022 * w
            arc = skia.Path(); arc.addArc(skia.Rect.MakeLTRB(ax0 - rr, ay0 - rr, ax0 + rr, ay0 + rr), -50, 100)
            c.drawPath(arc, paint(INK, 0.8 * a, stroke=max(6, 0.009 * w)))
        # words
        draw_text(c, res, "EXAMPLE CARD", -w / 2 + 0.09 * w, -h / 2 + 0.2 * h, 0.085 * w, "cond", INK, 0.92 * a, 0.1, "left")
        draw_text(c, res, self.label, -w / 2 + 0.09 * w, h / 2 - 0.4 * h, 0.06 * w, "cond", (226, 206, 236), 0.95 * a, 0.12, "left")
        draw_text(c, res, self.amount, -w / 2 + 0.09 * w, h / 2 - 0.09 * h, 0.2 * w, "cond", INK, a, 0.03, "left")
        if self.dim:
            d = self.dim(t)
            if d > 0:
                c.drawRRect(body, paint((0, 0, 0), d * a))
        c.restore()


class Statement(Item):
    """An EXAMPLE statement page drawn for the film (labelled on screen; not a real document): a plum header band,
    a sub-line, then rows. A row is None (a grey bar) or a dict:
      kind="big": label (small) over a large value;  kind="row": label left, value right on one line;
      kind="box": a small outlined box (width box_w) at the left with the label over the value.
    (x, y_top) = top centre; rot (degrees) turns the page about its centre. geom[i] holds each row's layout
    (page coordinates: x from the page centre, y from the page top); world() turns page points into world points."""
    z = 14

    def __init__(self, x, y_top, w, title, sub, rows, t_in, rot=0.0, t_out=None):
        super().__init__(t_in, t_out, None, True)
        self.x, self.y_top, self.w, self.title, self.sub, self.rows, self.rot = x, y_top, w, title, sub, rows, rot
        self.band = 0.14 * w
        self.inner = 0.84 * w
        y = self.band + 0.07 * w
        self.sub_y = y
        y += 0.05 * w
        self.geom = []
        for row in rows:
            if row is None:
                y += 120 * 1.75
                self.geom.append(dict(y=y))
            elif row["kind"] == "big":
                ly = y + row["ls"] * 1.5
                vy = ly + row["vs"] * 1.02
                self.geom.append(dict(ly=ly, vy=vy))
                y = vy + row["vs"] * 0.25
            elif row["kind"] == "row":
                y += max(row["ls"], row["vs"]) * 1.75
                self.geom.append(dict(y=y))
            elif row["kind"] == "stack":
                ly = y + row["ls"] * 1.6
                vy = ly + row["vs"] * 1.3
                self.geom.append(dict(ly=ly, vy=vy))
                y = vy + row["vs"] * 0.3
            else:                                                   # box
                pad = 0.7 * row["ls"]
                top = y + 110
                ly = top + pad + row["ls"] * 0.78
                vy = ly + row["vs"] * 1.3
                bot = vy + pad * 0.85
                self.geom.append(dict(top=top, bot=bot, ly=ly, vy=vy, pad=pad, x0=-self.inner / 2, x1=-self.inner / 2 + row["box_w"]))
                y = bot
        self.h = y + 0.08 * w

    @property
    def left(self):
        return self.x - self.inner / 2

    def world(self, px, py):
        """Page point (x from the page centre, y from the page top) -> world point, rotation included."""
        a = math.radians(self.rot)
        dx, dy = px, py - self.h / 2
        return (self.x + dx * math.cos(a) - dy * math.sin(a), self.y_top + self.h / 2 + dx * math.sin(a) + dy * math.cos(a))

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w, self.y_top - 400, self.x + self.w, self.y_top + self.h + 400)

    def cues(self):
        return [("pop", self.t_in, 0.7, {})]

    def draw(self, c, res, t):
        a = ramp(t, self.t_in, 0.12) * self.fade(t)
        if a <= 0:
            return
        lift = 1 - ease_out_cubic(ramp(t, self.t_in, 0.45))
        W, H = self.w, self.h
        c.save(); c.translate(self.x, self.y_top + H / 2 - lift * 140); c.rotate(self.rot + 3.0 * lift)
        c.translate(0, -H / 2)
        c.drawRect(skia.Rect.MakeXYWH(-W / 2 + 40, 50, W, H), paint((0, 0, 0), 0.6 * a, blur=50))
        c.drawRect(skia.Rect.MakeXYWH(-W / 2, 0, W, H), paint((250, 248, 252), a))
        paper_fill(c, res, skia.Rect.MakeXYWH(-W / 2, 0, W, H), 0.5 * a, 1.0, blend=skia.BlendMode.kMultiply)
        c.drawRect(skia.Rect.MakeXYWH(-W / 2, 0, W, self.band), paint((74, 36, 88), a))
        c.drawRect(skia.Rect.MakeXYWH(-W / 2, self.band - 0.012 * W, W, 0.012 * W), paint(PINK, a))
        draw_text(c, res, self.title, -self.inner / 2, self.band * 0.66, self.band * 0.42, "cond", (250, 244, 252), a, 0.08, "left")
        draw_text(c, res, self.sub, -self.inner / 2, self.sub_y, 0.036 * W, "labelm", (92, 80, 104), a, 0.02, "left")
        for row, g in zip(self.rows, self.geom):
            if row is None:
                y = g["y"]
                c.drawLine(-self.inner / 2, y - 40, -self.inner / 2 + self.inner * 0.5, y - 40, paint((214, 208, 218), a, stroke=46))
                c.drawLine(self.inner / 2 - self.inner * 0.14, y - 40, self.inner / 2, y - 40, paint((218, 212, 222), a, stroke=46))
            elif row["kind"] in ("big", "stack"):
                draw_text(c, res, row["label"], -self.inner / 2, g["ly"], row["ls"], "labelm", PAPER_INK, a, 0.0, "left")
                draw_text(c, res, row["value"], -self.inner / 2, g["vy"], row["vs"], "label", PAPER_INK, a, 0.0, "left")
            elif row["kind"] == "row":
                y = g["y"]
                draw_text(c, res, row["label"], -self.inner / 2, y, row["ls"], "labelm", PAPER_INK, a, 0.0, "left")
                draw_text(c, res, row["value"], self.inner / 2, y, row["vs"], "label", PAPER_INK, a, 0.0, "right")
                c.drawLine(-self.inner / 2, y + row["ls"] * 0.55, self.inner / 2, y + row["ls"] * 0.55, paint((224, 218, 228), a, stroke=5))
            else:
                r = rrect(g["x0"], g["top"], g["x1"], g["bot"], 24)
                c.drawRRect(r, paint((244, 240, 247), a))
                c.drawRRect(r, paint((150, 138, 160), a, stroke=7))
                draw_text(c, res, row["label"], g["x0"] + g["pad"], g["ly"], row["ls"], "labelm", PAPER_INK, a, 0.0, "left")
                draw_text(c, res, row["value"], g["x0"] + g["pad"], g["vy"], row["vs"], "label", PAPER_INK, a, 0.0, "left")
        c.restore()


class DownArrow(Item):
    """A straight down arrow (shaft + head) that drops in. (x, y) = centre, h = length."""
    z = 45

    def __init__(self, x, y, h, t_in, rgb=INK, width=34):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.h, self.rgb, self.wd = x, y, h, rgb, width

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.h, self.y - self.h, self.x + self.h, self.y + self.h)

    def cues(self):
        return [("tick", self.t_in, 0.5, {})]

    def draw(self, c, res, t):
        u = ease_out_back(ramp(t, self.t_in, 0.3), 1.6)
        a = ramp(t, self.t_in, 0.1) * self.fade(t)
        if a <= 0:
            return
        y = self.y - (1 - u) * 120
        hh = self.h / 2
        head = self.h * 0.42
        c.drawLine(self.x, y - hh, self.x, y + hh - head * 0.6, paint(self.rgb, a, stroke=self.wd))
        p = skia.Path(); p.moveTo(self.x - head * 0.55, y + hh - head); p.lineTo(self.x + head * 0.55, y + hh - head)
        p.lineTo(self.x, y + hh); p.close()
        c.drawPath(p, paint(self.rgb, a))


class Marker(Item):
    """A highlighter stroke in any colour (multiply blend on paper), drawn left to right."""
    z = 20

    def __init__(self, x0, x1, y, h, t_in, dur=0.45, rgb=PINK, alpha=0.45, rot=0.0):
        super().__init__(t_in, None, None, True)
        self.x0, self.x1, self.y, self.h, self.dur, self.rgb, self.alpha, self.rot = x0, x1, y, h, dur, rgb, alpha, rot

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, self.y - self.h, self.x1 + 200, self.y + self.h)

    def cues(self):
        return [("marker", self.t_in, 0.8, {})]

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur))
        a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        p = paint(self.rgb, self.alpha * a)
        p.setBlendMode(skia.BlendMode.kMultiply)
        c.save(); c.translate((self.x0 + self.x1) / 2, self.y); c.rotate(self.rot)
        L = self.x1 - self.x0
        c.drawRRect(rrect(-L / 2, -self.h / 2, -L / 2 + L * u, self.h / 2, self.h * 0.18), p)
        c.restore()


class ShrinkBar(Item):
    """A bar that follows a simulated series: width = w * frac(t) (frac from 1 down), over a faint track of its start
    length, so the shrink shows. (x, y) = left end, top."""
    z = 22

    def __init__(self, x, y, w, h, frac, t_in, rgb=INK):
        super().__init__(t_in, None, None, False)
        self.x, self.y, self.w, self.h, self.frac, self.rgb = x, y, w, h, frac, rgb

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 100, self.y - 100, self.x + self.w + 100, self.y + self.h + 100)

    def draw(self, c, res, t):
        a = ramp(t, self.t_in, 0.25) * self.fade(t)
        if a <= 0:
            return
        grow = ease_out_cubic(ramp(t, self.t_in, 0.4))
        c.drawRRect(rrect(self.x, self.y, self.x + self.w * grow, self.y + self.h, self.h * 0.2), paint(self.rgb, 0.16 * a))
        c.drawRRect(rrect(self.x, self.y, self.x + self.w * grow, self.y + self.h, self.h * 0.2), paint(self.rgb, 0.35 * a, stroke=6))
        fw = self.w * grow * clamp(self.frac(t))
        if fw > 2:
            kit._grad_bar(c, skia.Rect.MakeLTRB(self.x, self.y, self.x + fw, self.y + self.h), self.rgb, a, False, self.h * 0.2)


class Series(Item):
    """A line (or a filled pile) that draws on along a simulated monthly series: point k at
    (x0 + k * px, base - values[k] * sy). months(t) -> how many months are drawn (float). area=True fills down to
    the base. tip=True puts a glowing pen tip on the leading end while it moves."""
    z = 24

    def __init__(self, x0, base, px, sy, values, months, t_in, rgb=INK, width=36, area=False, area_alpha=0.26, tip=True,
                 glow=True, t_out=None):
        super().__init__(t_in, t_out, None, False)
        self.x0, self.base, self.px, self.sy, self.v = x0, base, px, sy, list(values)
        self.months, self.rgb, self.wd, self.area, self.area_alpha, self.tip, self.glow = months, rgb, width, area, area_alpha, tip, glow
        self.n = len(self.v) - 1

    def pt(self, m):
        m = clamp(m, 0, self.n)
        k = min(int(m), self.n - 1)
        f = m - k
        val = self.v[k] + (self.v[k + 1] - self.v[k]) * f if self.n > 0 else self.v[0]
        return self.x0 + m * self.px, self.base - val * self.sy

    def bounds(self, res):
        top = self.base - max(self.v) * self.sy
        return skia.Rect.MakeLTRB(self.x0 - 200, top - 400, self.x0 + self.n * self.px + 200, self.base + 200)

    def draw(self, c, res, t):
        a = ramp(t, self.t_in, 0.15) * self.fade(t)
        m = self.months(t)
        if a <= 0 or m <= 0:
            return
        k_end = int(m)
        path = skia.Path()
        x, y = self.pt(0); path.moveTo(x, y)
        for k in range(1, k_end + 1):
            path.lineTo(*self.pt(k))
        ex, ey = self.pt(m)
        path.lineTo(ex, ey)
        if self.area:
            ap = skia.Path(path)
            ap.lineTo(ex, self.base); ap.lineTo(self.x0, self.base); ap.close()
            top = self.base - max(self.v) * self.sy
            g = skia.GradientShader.MakeLinear([skia.Point(0, top), skia.Point(0, self.base)],
                                               [skia.Color(*self.rgb, int(255 * self.area_alpha * 1.25 * a)),
                                                skia.Color(*self.rgb, int(255 * self.area_alpha * 0.55 * a))])
            fp = skia.Paint(AntiAlias=True); fp.setShader(g)
            c.drawPath(ap, fp)
        if self.glow:
            c.drawPath(path, paint(self.rgb, 0.22 * a, stroke=self.wd * 3.2, blur=self.wd * 1.6))
        lp = paint(self.rgb, a, stroke=self.wd)
        lp.setStrokeCap(skia.Paint.kRound_Cap); lp.setStrokeJoin(skia.Paint.kRound_Join)
        c.drawPath(path, lp)
        if self.tip and m < self.n - 1e-3:
            c.drawCircle(ex, ey, self.wd * 2.4, paint(self.rgb, 0.35 * a, blur=self.wd * 1.5))
            c.drawCircle(ex, ey, self.wd * 1.15, paint((255, 255, 255), a))


class Dashed(Item):
    """A dashed rule that draws on from x0 to x1 at height y."""
    z = 16

    def __init__(self, x0, x1, y, t_in, rgb=MUTE, width=14, dash=70, gap=55, dur=0.5, alpha=0.8, t_bright=None):
        super().__init__(t_in, None, None, False)
        self.x0, self.x1, self.y, self.rgb, self.wd, self.dash, self.gap, self.dur, self.alpha = x0, x1, y, rgb, width, dash, gap, dur, alpha
        self.t_bright = t_bright

    def bounds(self, res):
        return skia.Rect.MakeLTRB(min(self.x0, self.x1) - 100, self.y - 100, max(self.x0, self.x1) + 100, self.y + 100)

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur))
        a = self.fade(t) * self.alpha
        if self.t_bright is not None:
            a = min(1.0, a + 0.5 * ramp(t, self.t_bright, 0.3))
        if u <= 0 or a <= 0:
            return
        p = paint(self.rgb, a, stroke=self.wd)
        p.setPathEffect(skia.DashPathEffect.Make([self.dash, self.gap], 0))
        c.drawLine(self.x0, self.y, self.x0 + (self.x1 - self.x0) * u, self.y, p)


class Cursor(Item):
    """A faint vertical time cursor at x(t) from y0 to y1, shown while the pen moves (t_in..t_end)."""
    z = 15

    def __init__(self, xfn, y0, y1, t_in, t_end, rgb=INK):
        super().__init__(t_in, None, None, False)
        self.xfn, self.y0, self.y1, self.t_end, self.rgb = xfn, y0, y1, t_end, rgb

    def bounds(self, res):
        return None

    def visible(self, t):
        return self.t_in - 0.01 <= t <= self.t_end + 0.6

    def draw(self, c, res, t):
        a = ramp(t, self.t_in, 0.2) * (1 - ramp(t, self.t_end, 0.5))
        if a <= 0:
            return
        x = self.xfn(t)
        c.drawLine(x, self.y0, x, self.y1, paint(self.rgb, 0.28 * a, stroke=10))


class Bracket(Item):
    """A vertical bracket from y0 to y1 at x (ticks point left), drawn on from the bottom."""
    z = 40

    def __init__(self, x, y0, y1, t_in, rgb=PINK, width=26, tick=110, dur=0.4):
        super().__init__(t_in, None, None, True)
        self.x, self.y0, self.y1, self.rgb, self.wd, self.tick, self.dur = x, y0, y1, rgb, width, tick, dur

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 300, min(self.y0, self.y1) - 100, self.x + 300, max(self.y0, self.y1) + 100)

    def cues(self):
        return [("pencil", self.t_in, 0.5, {"dur": self.dur})]

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur))
        a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        p = skia.Path()
        p.moveTo(self.x - self.tick, self.y1); p.lineTo(self.x, self.y1); p.lineTo(self.x, self.y0); p.lineTo(self.x - self.tick, self.y0)
        sp = paint(self.rgb, a, stroke=self.wd); sp.setStrokeCap(skia.Paint.kRound_Cap); sp.setStrokeJoin(skia.Paint.kRound_Join)
        c.drawPath(partial_path(p, u), sp)


class Check(Item):
    """A check mark that draws itself on. (x, y) = centre, s = size."""
    z = 45

    def __init__(self, x, y, s, t_in, rgb=MINT, width=None, dur=0.35):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.s, self.rgb, self.wd, self.dur = x, y, s, rgb, width or s * 0.13, dur

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.s, self.y - self.s, self.x + self.s, self.y + self.s)

    def cues(self):
        return [("pencil", self.t_in, 0.5, {"dur": self.dur})]

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur))
        a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        s = self.s
        p = skia.Path(); p.moveTo(self.x - 0.42 * s, self.y + 0.02 * s); p.lineTo(self.x - 0.12 * s, self.y + 0.32 * s)
        p.lineTo(self.x + 0.46 * s, self.y - 0.36 * s)
        sp = paint(self.rgb, a, stroke=self.wd); sp.setStrokeCap(skia.Paint.kRound_Cap); sp.setStrokeJoin(skia.Paint.kRound_Join)
        c.drawPath(partial_path(p, u), sp)


class Dot(Item):
    """A marker dot that pops in (ring + core)."""
    z = 30

    def __init__(self, x, y, r, t_in, rgb=PINK, t_out=None):
        super().__init__(t_in, t_out, None, False)
        self.x, self.y, self.r, self.rgb = x, y, r, rgb

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.r * 4, self.y - self.r * 4, self.x + self.r * 4, self.y + self.r * 4)

    def draw(self, c, res, t):
        u = ease_out_back(ramp(t, self.t_in, 0.3), 2.0)
        a = ramp(t, self.t_in, 0.08) * self.fade(t)
        if a <= 0:
            return
        c.drawCircle(self.x, self.y, self.r * 2.2 * u, paint(self.rgb, 0.3 * a, blur=self.r))
        c.drawCircle(self.x, self.y, self.r * u, paint(self.rgb, a))
        c.drawCircle(self.x, self.y, self.r * 0.45 * u, paint((255, 255, 255), a))


# ------------------------------------------------------------------ the film
def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    BOARD.make()                                                   # assets/prep/plum.png (once)
    look = dict(LOOKS["night"], board="plum.png", bg=BG, grade=(1.0, 0.985, 1.03), dim=DIM, glow=0.24, vignette=0.66,
                grain=0.022, curve=0.24)
    film = Film(dur, fps=30, look=look)
    S = kit.use_look("night")
    kit._cur.update(ink=INK, mute=MUTE, accent=PINK, good=MINT, bad=PINK, on_accent=DARK, dim=DIM, panel=(54, 30, 62),
                    rail=(92, 62, 104))
    S.ink, S.mute, S.accent, S.good, S.bad = INK, MUTE, PINK, MINT, PINK
    film.fade_in, film.fade_out = 0.0, 0.0                         # the last frame IS the first frame: no dip to black
    film.room_tone = [[0, dur]]
    add, cue = film.add, film.cue
    cam = Cam(film, "short")
    res = doc.res()
    add(CaptionBand(film))
    SAFE_W, SAFE_H = cam.F["safe_w"], cam.F["safe_h"]

    def tw(text, size, track=0.04, font="cond"):
        return text_width(res, text, size, font, track)

    def blk(t, x, y0, y1, k=1.0, rot=0.0, strength=0.32, light=None, w=CW + 300, zmax=0.9, radius=None):
        """Frame the block y0..y1 (width w, centred on x) in the safe box (zoom capped at zmax, times k)."""
        z = min(zmax, cam.fit(w, y1 - y0, 0.93)) * k
        cy = (y0 + y1) / 2
        cam(t, x, cy, z, rot, radius=radius or 0.42 * FH / z, strength=strength, light=light or (x, cy),
            at=SAFE_H / 2, ax=SAFE_W / 2)
        return z

    # ============================================================ A  HOOK (frame 0): line 1
    HW = 3500
    kick_y = R0 + 210
    add(Txt("EXAMPLE CARD  ·  " + F.APR_TXT + "  ·  NO NEW PURCHASES", XL, kick_y, 200, -2.0, rgb=MUTE, track=0.1, max_w=HW))
    q_lines = ["PAY ONLY THE", "MINIMUM?"]
    qs = min(fit(res, q_lines[0], HW, "cond", 0.03, cap=900), 900)
    qy1 = kick_y + 170 + qs * 0.82
    qy2 = qy1 + qs * 0.94
    add(Txt(q_lines[0], XL, qy1, qs, -2.0, rgb=INK, track=0.03))
    add(Txt(q_lines[1], XL, qy2, qs, -2.0, rgb=PINK, track=0.03))
    add(PenMark("underline", XL, qy2 + qs * 0.12, tw(q_lines[1], qs, 0.03) * 1.04, qs * 0.05, t_in=-1.0, dur=0.3,
                width=max(24, qs * 0.035), seed=2, rgb=PINK, sfx=False))
    CWD = 2050
    CHD = CWD / 1.586
    card_top = qy2 + qs * 0.12 + 330
    card_x, card_y = XL - 120, card_top + CHD / 2
    add(PlainCard(card_x, card_y, CWD, -2.0, amount=F.BAL_TXT, rot=-3.0))
    S16 = min(1250, fit(res, F.YEARS_TXT, HW * 0.9, "cond", 0.03))
    y16 = card_top + CHD + 300 + S16 * 0.74
    add(Txt(F.YEARS_TXT, XL, y16, S16, -2.0, rgb=PINK, track=0.03))
    add(Txt("TO PAY IT OFF, AT THE MINIMUM", XL, y16 + 330, 230, -2.0, rgb=INK, track=0.08, max_w=HW))
    assert F.YEARS_TXT == "16 YEARS"
    # a down arrow from the card to the payoff
    add(DownArrow(card_x + CWD / 2 + 330, card_y + CHD * 0.3, 520, -2.0, rgb=INK, width=30))
    HB = y16 + 330 + 40
    hook_glows = [((XL, (R0 + HB) / 2, 3600), dict(a=0.22)), ((XL, y16 - S16 * 0.35, 1900), dict(a=0.16, rgb=PINK))]
    for (gx, gy, gr), kw in hook_glows:                            # they leave with the hook's veil and come back for the loop
        add(Glow(gx, gy, gr, t_out=L(12) - 0.3, **kw))
        add(Glow(gx, gy, gr, t_in=E(14) - 0.1, **kw))
    t_16 = W(1, "Sixteen") - 0.05
    w16 = tw(F.YEARS_TXT, S16, 0.03)
    add(PenMark("ellipse", XL, y16 - S16 * 0.37, w16 * 1.04, S16 * 1.0, t_in=t_16, dur=0.45, width=28, seed=5, rgb=PINK,
                t_out=L(2) + 0.5))                                 # gone again by the loop: the last frame = frame 0
    cue("impact", t_16 + 0.05, 0.35)
    # frame 0 and the end: the same key (the Short loops on a still frame)
    z0 = min(0.9, cam.fit(HW + 300, HB - R0 + 260, 0.93))
    hook_cy = (R0 - 130 + HB + 130) / 2
    hook_key = dict(x=XL, y=hook_cy, zoom=z0, rot=-0.3, radius=0.75 * FH / z0, strength=0.12, light=(XL, hook_cy),
                    at=SAFE_H / 2, ax=0.47)                       # a little right of the safe centre: off the left edge
    fw0 = kit.FW / z0
    assert XL - HW / 2 > XL - 0.47 * fw0 + 0.085 * fw0 and XL + HW / 2 < XL + (SAFE_W - 0.47) * fw0 - 0.02 * fw0
    cam(0.0, **hook_key)
    cam(W(1, "credit") + 0.1, **{**hook_key, "zoom": z0 * 1.012, "rot": -0.2})
    cam(W(1, "Sixteen") - 0.1, **{**hook_key, "zoom": z0 * 1.025, "rot": -0.05, "light": (XL, y16 - 400)})
    cam(E(1) + 0.05, **{**hook_key, "zoom": z0 * 1.035, "rot": 0.05, "light": (XL, y16 - 400)})

    # ============================================================ B  THE STATEMENT (right, row 0): line 2
    BX0, BX1 = XR - CW / 2, XR + CW / 2
    t2 = L(2)
    t_stmt = t2 - 0.15
    PW = 2100
    ph = PW * doc.meta["P01"]["h"] / doc.meta["P01"]["w"]
    pcx, pcy = BX0 + PW / 2 + 40, R0 + 250 + ph / 2
    add(Print("P01", pcx, pcy, PW, rot=-3.0, t_in=t2 - 0.3, pin=False))
    lx = BX0 + PW + 250
    for k, s in enumerate(("PHOTO:", "PAYING", "BY CARD")):
        add(Txt(s, lx, R0 + 560 + 210 * k, 175, t2 - 0.1, rgb=MUTE, align="left", track=0.1, max_w=BX1 - lx))
    SW_ = 3000
    sx = BX1 - SW_ / 2
    s_top = R0 + 250 + ph - 330
    box_w = max(tw("Minimum payment due", 125, 0.0, "labelm"), tw(F.MIN_TXT, 150, 0.0, "label")) + 2 * 0.7 * 125
    rows = [dict(kind="big", label="New balance", value=F.BAL_STMT_TXT, ls=140, vs=290),
            dict(kind="stack", label="Interest rate (APR)", value=F.APR_STMT_TXT, ls=125, vs=135),
            None, None,
            dict(kind="box", label="Minimum payment due", value=F.MIN_TXT, ls=125, vs=150, box_w=box_w),
            None]
    stmt = add(Statement(sx, s_top, SW_, "CREDIT CARD STATEMENT", "EXAMPLE ACCOUNT  ·  NOT A REAL BANK", rows, t_stmt, rot=0.8))
    assert tw(F.BAL_STMT_TXT, 290, 0.0, "label") < stmt.inner
    s_bot = s_top + stmt.h
    add(Txt("EXAMPLE STATEMENT,", stmt.left, s_bot + 190, 165, t_stmt + 0.4, rgb=MUTE, align="left", track=0.08))
    add(Txt("DRAWN FOR THIS FILM", stmt.left, s_bot + 375, 165, t_stmt + 0.4, rgb=MUTE, align="left", track=0.08))
    assert F.MIN_TXT == "$141.67" and F.BAL_STMT_TXT == "$5,000.00"
    # the minimum box: highlight on 'minimum due', ring round $141.67 on 'hundred'
    g = stmt.geom[4]
    t_min = W(2, "minimum") - 0.05
    hx0, hy0 = stmt.world(g["x0"] + g["pad"] - 40, g["ly"] - 125 * 0.34)
    hx1, _ = stmt.world(g["x0"] + g["pad"] + tw("Minimum payment due", 125, 0.0, "labelm") + 40, g["ly"])
    add(Marker(hx0, hx1, hy0, 175, t_min, dur=0.5, rgb=PINK, alpha=0.45, rot=stmt.rot))
    vw = tw(F.MIN_TXT, 150, 0.0, "label")
    rx_, ry_ = stmt.world(g["x0"] + g["pad"] + vw / 2, g["vy"] - 150 * 0.36)
    t_140 = W(2, "hundred") - 0.1
    add(PenMark("ellipse", rx_, ry_, vw * 1.3, 150 * 1.6, t_in=t_140, dur=0.45, width=17, seed=7, rgb=PINK, rot=stmt.rot))
    BB = s_bot + 480
    # camera: whip right onto the photo + statement; push in to the minimum box on 'minimum'
    blk(t2 + 0.3, XR, R0 - 60, BB, rot=0.4, light=(XR, (R0 + BB) / 2))
    blk(W(2, "harmless") + 0.05, XR, R0 - 60, BB, k=1.015, rot=0.25, light=stmt.world(0, stmt.h * 0.6))
    blk(W(2, "minimum") - 0.25, XR, R0 - 60, BB, k=1.03, rot=0.15, light=stmt.world(0, stmt.h * 0.75))
    bcx, bcy = stmt.world((g["x0"] + g["x1"]) / 2, (g["top"] + g["bot"]) / 2)
    # the push-in: the frame's left edge just left of the page's text column, so the big balance, the APR and the box all
    # sit in the left 88 %; the big balance's top and the recreation caption both inside the top 70 %
    big_w = tw(F.BAL_STMT_TXT, 290, 0.0, "label")
    ZM = min(1.9, 0.86 * SAFE_W * kit.FW / (big_w + 240))
    fw_m, fh_m = kit.FW / ZM, FH / ZM
    AX_M = (bcx - (stmt.left - 230)) / fw_m
    g0 = stmt.geom[0]
    big_top = stmt.world(-stmt.inner / 2, g0["ly"] - 140 * 0.8)[1]       # top of the 'New balance' label
    cap_bot = s_bot + 375 + 50
    AT_M = (bcy - big_top + 150) / fh_m                              # the balance block 150 px under the frame top
    assert big_w + 230 < 0.86 * fw_m and box_w + 230 < 0.86 * fw_m
    assert (cap_bot - bcy) / fh_m + AT_M < 0.67, ("caption under the band", (cap_bot - bcy) / fh_m + AT_M)
    assert ZM > 1.4, ZM
    cam(t_min + 0.3, bcx, bcy, ZM, 0.6, light=(bcx, bcy), radius=1300, strength=0.45, ax=AX_M, at=AT_M)
    cam(E(2) + 0.05, bcx + 15, bcy + 15, ZM * 1.02, 0.8, light=(bcx, bcy), radius=1300, strength=0.45, ax=AX_M, at=AT_M)

    # ============================================================ C  THE FORMULA (right, row 1): lines 3-4
    t3 = L(3)
    CT = R1
    add(Tag("HOW THIS CARD SETS ITS MINIMUM", BX0, CT, 250, t3 - 0.1, rgb=PINK, text_rgb=DARK, align="left"))
    FS = min(470, fit(res, "+ THE MONTH'S INTEREST", CW, "cond", 0.03))
    fy1 = CT + 250 * 1.25 + 230 + FS * 0.8
    add(Txt("MINIMUM DUE =", BX0, fy1, FS, t3 + 0.05, rgb=INK, align="left", track=0.03))
    t_pct = W(3, "one") - 0.05
    add(Txt(F.PCT_TXT + " OF WHAT YOU OWE", BX0, fy1 + FS * 1.05, FS, t_pct, rgb=PINK, align="left", track=0.03, max_w=CW))
    t_int = W(3, "interest") - 0.05
    add(Txt("+ THE MONTH'S INTEREST", BX0, fy1 + FS * 2.1, FS, t_int, rgb=INK, align="left", track=0.03, max_w=CW))
    small_y = fy1 + FS * 2.1 + 290
    add(Txt("NEVER BELOW " + F.FLOOR_TXT + "  ·  EXAMPLE TERMS: CARDS VARY", BX0, small_y, 175, t_int + 0.3, rgb=MUTE,
            align="left", track=0.08, max_w=CW))
    # line 4: the two bars shrink together (months 0..60 of the simulation, each bar to its own starting value)
    t4 = L(4)
    t_fall = W(4, "falls") - 0.1
    t_fall2 = W(4, "falls", 1) - 0.1
    m_of_t = keyed([(t_fall - 0.15, 0.0), (E(4) + 0.25, 60.0)])

    def series_frac(vals, t):
        m = m_of_t(t); k = min(int(m), len(vals) - 2); f = m - k
        return (vals[k] + (vals[k + 1] - vals[k]) * f) / vals[0]
    bar_top = small_y + 640
    BH = 230
    t_bal = W(3, "balance") - 0.05
    t_mind = t_int + 0.25
    add(Txt("BALANCE", BX0, bar_top, 280, t_bal, rgb=INK, align="left", track=0.06))
    add(ShrinkBar(BX0, bar_top + 90, CW, BH, lambda t: series_frac(F.MB_MIN, t), t_bal, rgb=INK))
    add(DownArrow(BX0 + tw("BALANCE", 280, 0.06) + 150, bar_top - 100, 260, t_fall, rgb=INK, width=28))
    bar2 = bar_top + 90 + BH + 440
    add(Txt("MINIMUM DUE", BX0, bar2, 280, t_mind, rgb=PINK, align="left", track=0.06))
    add(ShrinkBar(BX0, bar2 + 90, CW, BH, lambda t: series_frac(F.MD_MIN, t), t_mind, rgb=PINK))
    add(DownArrow(BX0 + tw("MINIMUM DUE", 280, 0.06) + 150, bar2 - 100, 260, t_fall2, rgb=PINK, width=28))
    CB = bar2 + 90 + BH + 310
    add(Txt("THE FIRST 5 YEARS, MONTH BY MONTH", BX0, CB, 170, t4 + 0.1, rgb=MUTE, align="left", track=0.08, max_w=CW))
    CB += 80
    add(Glow(XR, (CT + CB) / 2, 3400, a=0.18, t_out=L(5) - 0.4))
    # camera: down to the formula (the bars' place below stays in frame); then the bars
    blk(t3 + 0.3, XR, CT - 100, CB + 60, k=1.0, rot=-0.4, light=(XR, fy1 + FS))
    blk(t_int + 0.25, XR, CT - 100, CB + 60, k=1.02, rot=-0.2, light=(XR, fy1 + FS * 1.6))
    blk(t4 + 0.25, XR, CT - 100, CB + 60, k=1.03, rot=0.2, light=(XR, (bar_top + CB) / 2))
    blk(E(4) + 0.05, XR, CT - 100, CB + 60, k=1.05, rot=0.35, light=(XR, (bar_top + CB) / 2))

    # ============================================================ D  THE LONG ROAD: the chart (row 2): lines 5-11
    X0 = -3900                                                     # year 0
    PXY = 360                                                      # world px per year
    PXM = PXY / 12
    XE = X0 + F.X_YEARS * PXY                                      # year 17
    SYD = 0.34                                                     # world px per dollar (both panels)
    TOPT = R2 + 330                                                # top panel title baseline
    YB1 = R2 + 600 + F.BAL0 * SYD                                  # top panel base ($0)
    BT_ = YB1 + 620                                                # bottom panel title baseline
    YB2 = BT_ + 200 + F.Y_MAX * SYD                                # bottom panel base ($0)
    XLAB = YB2 + 380
    t5 = L(5)
    t9 = L(9)
    t_ax = t5 - 0.45
    add(kit._Rule(X0, YB1, XE, YB1, t_ax, MUTE, width=12))
    add(kit._Rule(X0, YB2, XE, YB2, t_ax, MUTE, width=12))
    for yr in range(0, F.X_YEARS + 1):
        x = X0 + yr * PXY
        big = yr % 5 == 0
        add(kit._Rule(x, YB2, x, YB2 + (90 if big else 50), t_ax + 0.02 * yr, MUTE, width=10 if big else 7))
        add(kit._Rule(x, YB1, x, YB1 + (60 if big else 35), t_ax + 0.02 * yr, MUTE, width=8 if big else 6))
        if big and yr < 15:
            add(Txt(str(yr), x, XLAB, 320, t_ax + 0.1, rgb=MUTE, track=0.04))
    add(Txt("YEARS", XE + 80, XLAB, 320, t_ax + 0.1, rgb=MUTE, align="left", track=0.06))
    add(Txt("BALANCE STILL OWED", X0, TOPT, 340, t_ax, rgb=INK, align="left", track=0.05))
    add(Txt("INTEREST PAID SO FAR", X0, BT_, 340, t_ax + 0.1, rgb=PINK, align="left", track=0.05, t_out=t9 - 0.35))
    # the $5,000 spent, dashed across the interest panel
    y5k = YB2 - F.BAL0 * SYD
    add(Dashed(X0, XE, y5k, t_ax + 0.2, rgb=INK, width=14, alpha=0.55, t_bright=W(8, "one") - 0.4))
    add(Txt("SPENT ON THE CARD: " + F.BAL_TXT, X0 + 30, y5k - 90, 260, t_ax + 0.3, rgb=INK, align="left", track=0.06))
    # the pen: months drawn over time (minimum only)
    t5_five = W(5, "five") + 0.05
    t6_16 = W(6, "sixteen") + 0.2
    pen = keyed([(t5 + 0.05, 0.0), (t5_five + 0.15, 60.0), (E(5) + 0.05, 60.0), (t6_16, float(F.m_min))])
    add(Series(X0, YB1, PXM, SYD, F.MB_MIN, pen, t5 - 0.1, rgb=INK, width=36))
    add(Series(X0, YB2, PXM, SYD, F.MI_MIN, pen, t5 - 0.1, rgb=PINK, width=34, area=True, area_alpha=0.30))
    add(Cursor(lambda t: X0 + pen(t) * PXM, YB1 - F.BAL0 * SYD - 150, YB2, t5, t6_16))
    cue("clock", t5 + 0.1, 0.25, dur=round(t6_16 - t5 - 0.2, 2))   # the years ticking by
    # line 5: HALF, then the year-5 marker (they fade as the pen moves on, so nothing collides later)
    t_5out = E(5) + 0.1
    yhalf = YB1 - F.BAL0 / 2 * SYD
    t_half = W(5, "half") - 0.1
    hl = add(Dashed(X0, X0 + 7 * PXY, yhalf, t_half, rgb=MUTE, width=10, dash=45, gap=40, alpha=0.75, dur=0.4))
    hl.t_out = t_5out
    add(Txt("HALF", X0 + 40, yhalf + 240, 230, t_half + 0.1, rgb=MUTE, align="left", track=0.1, t_out=t_5out))
    x5 = X0 + 5 * PXY
    y5 = YB1 - F.bal_min[5] * SYD
    t_y5 = t5_five + 0.15
    add(kit._Rule(x5, y5, x5, YB1, t_y5 - 0.05, PINK, width=10, t_out=t_5out))
    add(Dot(x5, y5, 44, t_y5, rgb=PINK, t_out=t_5out))
    add(Txt(F.Y5_TXT + " STILL OWED", x5 + 110, y5 - 210, 410, t_y5, rgb=PINK, align="left", track=0.04, t_out=t_5out))
    add(Txt("AFTER 5 YEARS  ·  STILL OVER HALF", x5 + 110, y5 - 210 + 290, 240, t_y5 + 0.15, rgb=INK, align="left",
            track=0.06, t_out=t_5out))
    cue("impact", t_y5, 0.25)
    assert F.Y5_TXT == "$2,736" and F.bal_min[5] > F.BAL0 / 2
    # the right-end labels leave while the camera is back at the left (lines 9-10: they would be cut by the frame's
    # right edge) and come back for the pull-back over the whole chart (line 11)
    t_hide = t9 - 0.35
    t_back = W(11, "Total") + 0.1

    def lab2(text, x, y, size, t_in, **k):
        add(Txt(text, x, y, size, t_in, t_out=t_hide, **k))
        add(Txt(text, x, y, size, t_back, **k))
    # line 6: 16 YEARS where the line reaches zero
    x_end = X0 + F.m_min * PXM
    t_16b = W(6, "sixteen") - 0.05
    add(Dot(x_end, YB1, 44, t6_16 - 0.02, rgb=INK))
    lab2(F.YEARS_TXT, x_end + 80, YB1 - 880, 660, t_16b + 0.15, rgb=INK, align="right", track=0.03)
    lab2("15", X0 + 15 * PXY, XLAB, 320, E(5) + 0.4, rgb=MUTE, track=0.04)   # in the right 12 % while the camera is left
    lab2(F.MONTHS_MIN_TXT, x_end + 80, YB1 - 580, 240, t_16b + 0.3, rgb=MUTE, align="right", track=0.07)
    # the label must clear the line: where the text starts, the balance is below its baseline
    m_at = (x_end + 80 - tw(F.MONTHS_MIN_TXT, 240, 0.07) - X0) / PXM
    assert YB1 - F.MB_MIN[int(m_at)] * SYD > YB1 - 580 + 40, m_at
    cue("impact", t_16b + 0.15, 0.4)
    # line 7: $7,673 at the top of the pile
    y_peak = YB2 - F.int_min * SYD
    t_76 = W(7, "seven") - 0.05
    lab2(F.INT_MIN_TXT, x_end + 60, y_peak - 170, 640, t_76, rgb=PINK, align="right", track=0.03)
    lab2("IN INTEREST", x_end + 60 - tw(F.INT_MIN_TXT, 640, 0.03) - 90, y_peak - 170, 270, t_76 + 0.15, rgb=INK, align="right",
         track=0.08)
    assert y_peak - 170 - 640 * 0.72 > YB1 + 120, "the $7,673 label must clear the top panel's axis"
    cue("impact", t_76 + 0.02, 0.45)
    # line 8: the bracket from the spent line to the peak, 1.5x
    t_15 = W(8, "one") - 0.05
    brx = XE + 170
    add(Bracket(brx, y_peak, y5k, t_15 - 0.25, rgb=PINK, tick=150))
    lab2(F.RATIO_TXT, brx + 120, (y_peak + y5k) / 2 + 680 * 0.36, 680, t_15, rgb=PINK, align="left", track=0.02)
    lab2(F.BAL_TXT + " SPENT", brx + 120, y5k + 320, 230, t_15 + 0.2, rgb=INK, align="left", track=0.06)
    cue("impact", t_15 + 0.02, 0.4)
    # the mint plan: $300 every month (lines 9-11). Its labels sit in the lane under the top panel, left
    t_300 = W(9, "three") - 0.05
    t_two = W(10, "two") + 0.05
    t_tot = W(11, "Total") - 0.05
    t_k = W(11, "thousand") - 0.05
    pen_fix = keyed([(t_300 + 0.25, 0.0), (t_two, float(F.m_fix))])
    MIF = F.MI_FIX + [F.MI_FIX[-1]] * (F.X_YEARS * 12 - F.m_fix)
    pen_fix_int = keyed([(t_300 + 0.25, 0.0), (t_two, float(F.m_fix)), (t_tot + 0.1, float(F.m_fix)),
                         (t_k - 0.05, float(F.X_YEARS * 12))])
    add(Series(X0, YB1, PXM, SYD, F.MB_FIX, pen_fix, t_300 + 0.2, rgb=MINT, width=36))
    add(Series(X0, YB2, PXM, SYD, MIF, pen_fix_int, t_300 + 0.2, rgb=MINT, width=34, area=False))
    add(Tag(F.FIXED_TXT, X0, YB1 + 190, 300, t_300, rgb=MINT, text_rgb=DARK, align="left"))
    x21 = X0 + F.m_fix * PXM
    add(Dot(x21, YB1, 44, t_two - 0.02, rgb=MINT))
    y21 = YB1 + 190 + 300 * 1.25 + 180 + 450 * 0.74
    add(Txt(F.MONTHS_FIX_TXT, X0, y21, 450, t_two, rgb=MINT, align="left", track=0.04))
    add(Check(X0 + tw(F.MONTHS_FIX_TXT, 450, 0.04) + 260, y21 - 450 * 0.36, 360, t_two + 0.1, rgb=MINT))
    add(Txt("DEBT GONE", X0, y21 + 280, 240, t_two + 0.15, rgb=INK, align="left", track=0.1))
    assert y21 + 280 < y5k - 90 - 260 * 0.75 - 60, "the mint labels must clear the SPENT label"
    cue("impact", t_two + 0.02, 0.35)
    assert F.MONTHS_FIX_TXT == "21 MONTHS" and F.FIXED_TXT == "$300 EVERY MONTH"
    y_fix = YB2 - F.int_fix * SYD
    add(Txt("INTEREST", XE + 290, y_fix - 620 * 0.74 - 90, 230, t_k + 0.15, rgb=INK, align="left", track=0.08))
    add(Txt(F.INT_FIX_TXT, XE + 290, y_fix + 620 * 0.3, 620, t_k, rgb=MINT, align="left", track=0.03))
    cue("impact", t_k + 0.02, 0.4)
    cue("riser", t9 - 0.9, 0.3, dur=0.8)
    # small print under the chart: two lines, each readable in the left and the right framing
    sp_y = XLAB + 340
    SP1 = "EXAMPLE: " + F.BAL_TXT + "  ·  " + F.APR_TXT + "  ·  MINIMUM = " + F.PCT_TXT + " + INTEREST, " + F.FLOOR_TXT + " FLOOR"
    SP2 = "NO NEW PURCHASES  ·  CARD TERMS VARY  ·  NOT FINANCIAL ADVICE"
    # each line shows only while the camera frames its end of the chart (and in the pull-back), so neither is ever cut
    add(Txt(SP1, X0, sp_y, 195, t_ax + 0.3, rgb=MUTE, align="left", track=0.06, t_out=E(5) + 0.05))
    add(Txt(SP1, X0, sp_y, 195, t9 + 0.3, rgb=MUTE, align="left", track=0.06))
    DL = X0 - 200
    right_edge = max(brx + 120 + tw(F.RATIO_TXT, 680, 0.02), XE + 290 + tw(F.INT_FIX_TXT, 620, 0.03),
                     XE + 80 + tw("YEARS", 320, 0.06))
    DR = right_edge + 120
    add(Txt(SP2, DR - 120, sp_y + 260, 195, E(5) + 0.7, rgb=MUTE, align="right", track=0.06, t_out=t_hide))
    add(Txt(SP2, DR - 120, sp_y + 260, 195, t_back, rgb=MUTE, align="right", track=0.06))
    DT, DB = R2 + 60, sp_y + 260 + 90
    add(Glow((DL + DR) / 2, (DT + DB) / 2, 5200, a=0.14))
    # camera on the chart: the whole height in the safe box, x following the pen
    zD = min(0.9, 0.95 * SAFE_H * FH / (DB - DT + 260))
    sw = SAFE_W * kit.FW / zD                                      # safe width at that zoom
    assert X0 + tw(SP1, 195, 0.06) < DL + sw - 80, (tw(SP1, 195, 0.06), sw)
    assert tw(SP2, 195, 0.06) < sw - 400
    cyD = (DT + DB) / 2

    def chart(t, xc, z=None, rot=0.0, light=None, strength=0.3):
        z = z or zD
        cam(t, xc, cyD, z, rot, radius=0.5 * FH / z, strength=strength, light=light or (xc, cyD), at=SAFE_H / 2, ax=SAFE_W / 2)
    x_left = DL + sw / 2 - 40                                      # the chart's left edge at the safe box's left
    x_right = DR - sw / 2 + 40                                     # its right edge at the safe box's right
    chart(t5 + 0.3, x_left, rot=-0.3)
    chart(t5_five + 0.3, x_left + 60, zD * 1.005, rot=-0.15, light=(x5, (y5 + YB2) / 2))
    chart(E(5) + 0.15, x_left + 160, zD * 1.005, rot=0.0, light=(x5 + 600, cyD))
    chart(t6_16 + 0.15, x_right, zD * 1.0, rot=0.2, light=(x_end - 600, cyD))
    chart(W(7, "seven") + 0.25, x_right, zD * 1.01, rot=0.3, light=(x_end, y_peak))
    chart(t_15 + 0.25, x_right, zD * 1.015, rot=0.2, light=(brx, (y_peak + y5k) / 2))
    chart(E(8) + 0.1, x_right, zD * 1.02, rot=0.1, light=(brx, (y_peak + y5k) / 2))
    # whip back left for the mint plan
    chart(t9 + 0.35, x_left, zD * 1.01, rot=-0.3, light=(X0 + 900, YB1))
    chart(t_two + 0.2, x_left + 40, zD * 1.02, rot=-0.15, light=(x21 + 400, YB1 + 400))
    chart(E(10) + 0.1, x_left + 60, zD * 1.025, rot=-0.1, light=(x21 + 400, YB1 + 400))
    # pull back over the whole chart for the totals
    zW = min(zD, 0.94 * SAFE_W * kit.FW / (DR - DL + 120))
    chart(t_tot + 0.35, (DL + DR) / 2, zW, rot=0.0, strength=0.18, light=((DL + DR) / 2, cyD))
    chart(E(11) + 0.05, (DL + DR) / 2, zW * 1.015, rot=0.1, strength=0.18, light=((DL + DR) / 2, cyD))
    for xc, z in ((x_left, zD), (x_right, zD), ((DL + DR) / 2, zW)):
        l_, t_, r_, b_ = cam.safe(xc, cyD, z, at=SAFE_H / 2, ax=SAFE_W / 2)
        assert t_ < DT and b_ > DB, ((l_, t_, r_, b_), (DL, DT, DR, DB))
    assert cam.safe(x_left, cyD, zD, at=SAFE_H / 2, ax=SAFE_W / 2)[0] < DL + 1
    assert cam.safe(x_right, cyD, zD, at=SAFE_H / 2, ax=SAFE_W / 2)[2] > DR - 1
    l_, _, r_, _ = cam.safe((DL + DR) / 2, cyD, zW, at=SAFE_H / 2, ax=SAFE_W / 2)
    assert l_ < DL and r_ > DR, (l_, r_, DL, DR)

    # ============================================================ F  THE RULE (left, row 1): lines 12-14
    t12 = L(12)
    FT = R1
    FX0 = XL - CW / 2
    NX = FX0 + 170                                                 # the numbers' column
    TX = FX0 + 420                                                 # the text column
    add(Tag("THE RULE", FX0, FT, 330, t12 + 0.25, rgb=MINT, text_rgb=DARK, align="left"))
    RS = min(480, fit(res, "PAY IT IN FULL", CW - 420 - 600, "cond", 0.03))
    ry1 = FT + 330 * 1.25 + 280 + RS * 0.8
    t_full = W(12, "pay") - 0.05
    add(Txt("1", NX, ry1, RS, t_full - 0.05, rgb=MINT, track=0.0))
    add(Txt("PAY IT IN FULL", TX, ry1, RS, t_full, rgb=INK, align="left", track=0.03))
    t_every = W(12, "every") - 0.05
    add(Txt("EACH MONTH", TX, ry1 + RS * 0.95, RS, t_every, rgb=MINT, align="left", track=0.03))
    add(Check(TX + tw("EACH MONTH", RS, 0.03) + 280, ry1 + RS * 0.95 - RS * 0.36, 400, t_every + 0.25, rgb=MINT))
    ry2 = ry1 + RS * 0.95 + 600
    t_cant = W(13, "Can't") - 0.05
    RS2 = min(420, fit(res, "CAN'T? PAY ALL YOU CAN", CW - 420, "cond", 0.03))
    add(Txt("2", NX, ry2, RS2, t_cant, rgb=MINT, track=0.0))
    add(Txt("CAN'T? PAY ALL YOU CAN", TX, ry2, RS2, t_cant + 0.05, rgb=INK, align="left", track=0.03))
    # the card, paused
    t_stop = W(13, "stop") - 0.05
    CW2 = 1550
    c2x, c2y = TX + CW2 / 2, ry2 + 380 + CW2 / 1.586 / 2
    card2 = add(PlainCard(c2x, c2y, CW2, t_stop - 0.15, amount=F.BAL_TXT, rot=3.0, slide=(-900, 0)))
    add(Txt("3", NX, c2y + RS2 * 0.36, RS2, t_stop - 0.1, rgb=MINT, track=0.0))
    px_ = c2x + CW2 / 2 + 160
    add(Txt("+ PAUSE", px_, c2y - 50, 340, t_stop + 0.05, rgb=INK, align="left", track=0.04, max_w=FX0 + CW - px_))
    add(Txt("THE CARD", px_, c2y + 300, 340, t_stop + 0.1, rgb=INK, align="left", track=0.04, max_w=FX0 + CW - px_))
    t_card = W(13, "card") - 0.05
    add(Stamp("PAUSED", c2x, c2y + 30, size=320, rot=-9, t_in=t_card, rgb=PINK))
    card2.dim = lambda t: 0.3 * ease_in_out(ramp(t, t_card, 0.4))
    # line 14: MINIMUM ONLY, struck through
    MS = min(600, fit(res, "MINIMUM ONLY", CW * 0.92, "cond", 0.04))
    ry4 = c2y + CW2 / 1.586 / 2 + 330 + MS * 0.8
    add(Txt("MINIMUM ONLY", XL, ry4, MS, E(13) + 0.05, rgb=PINK, track=0.04))
    t_never = W(14, "Never") + 0.05
    add(PenMark("strike", XL, ry4 - MS * 0.36, tw("MINIMUM ONLY", MS, 0.04) * 1.1, 70, t_in=t_never, dur=0.3, width=50,
                seed=4, rgb=INK))
    FB = ry4 + 140
    add(Glow(XL, (FT + FB) / 2, 3500, a=0.18, rgb=(110, 150, 150)))
    # camera: up-left to the rule (the whole card in frame, its rows arriving); hold on MINIMUM ONLY; then rise to frame 0
    chart(t12 + 0.05, (DL + DR) / 2, zW * 1.02, rot=0.12, strength=0.18, light=((DL + DR) / 2, cyD))   # hold the pull-back
    top_b = ry2 + 200                                              # rows 1-2: framed in the middle of the safe box first
    blk(t_full + 0.1, XL, FT - 100, top_b, rot=0.3, light=(XL, ry1))
    blk(W(12, "every") + 0.2, XL, FT - 100, top_b, k=1.01, rot=0.2, light=(XL, ry1 + RS))
    blk(t_cant + 0.2, XL, FT - 100, top_b + 500, k=1.0, rot=0.05, light=(XL, ry2))
    blk(t_stop + 0.2, XL, FT - 100, FB + 80, k=1.03, rot=-0.1, light=(XL, c2y))
    blk(t_never + 0.2, XL, FT - 100, FB + 80, k=1.04, rot=-0.2, light=(XL, ry4 - 300))
    blk(E(14) + 0.05, XL, FT - 100, FB + 80, k=1.045, rot=-0.25, light=(XL, ry4 - 300))
    t_home = min(dur - 0.3, E(14) + 0.75)
    cam(t_home, **hook_key)
    cam(dur, **hook_key)
    add(Veil(film, FX0 - 300, FT - 300, FX0 + CW + 300, FB + 300, E(14) + 0.05, None, strength=1.0, dur=0.3))  # F sinks as we leave
    # the hook sits right above the rule card: hidden while the camera is on the rule, back (fully) before the loop lands
    add(Veil(film, XL - HW / 2 - 300, R0 - 300, XL + HW / 2 + 300, FT - 150, t12 - 0.3, E(14) - 0.1, strength=1.0))
    assert E(14) - 0.1 + 0.6 < t_home
    cue("riser", E(14) - 0.2, 0.22, dur=0.5)

    # ============================================================ veils: old clusters sink back while the camera is lower
    add(Veil(film, BX0 - 300, CT - 300, BX1 + 300, CB + 300, L(5) - 0.3, None, strength=1.0))      # C, under the chart pull-back
    add(Veil(film, BX0 - 300, R0 - 300, BX1 + 300, BB + 300, L(3) - 0.2, None, strength=1.0))      # B
    return film
