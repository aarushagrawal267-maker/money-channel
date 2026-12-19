"""092 LIFESTYLE INFLATION: WHY YOUR RAISE LEAVES YOU NO RICHER.  Vertical Short (1080x1920), paper look on a
green LEDGER sheet (this film's own board texture: make_board.py), with three inks: red for what is spent (Alex),
green for what is saved (Sam), gold for the raise itself.
Remake of 027_lifestyle_inflation: every number comes from facts.py (the old spec's arithmetic and asserts).

One household ledger, one camera, six clusters in two columns. The camera goes down the left column, whips
right, and climbs the right column; then it pulls back over the whole sheet and the question returns.

      HOOK  question, showroom photo,              THE FIX  YOUR NEXT RAISE: a bar that fills
            SAME $5,000 RAISE, 20 YEARS LATER:              SAVINGS FIRST (green), then UPGRADES AFTER (gold)
            SPEND IT ALL +$0 | SAVE HALF $76K                       ^
        |                                                           |
        v                                          20 YEARS LATER  Sam's line climbs to ABOUT $76,000, Alex's
      THE RAISE  $5,000 bar, to scale: the 30%              stays flat (+$0, NORMAL LIFE); the dashed
            tax slice breaks off, $3,500 is left,           line of what Sam put in ($35,000) and the
            cut into 12 months; one month = $292 ----+      growth between them
        |  (red arrow)                               |              ^
        v                                            +-------> SAM  the same $292 splits: SAVED | ENJOYED;
      ALEX  a receipt: CAR / TAKEOUT / PHONE PLAN,     (green)       the saved half drops into the piggy bank:
            each with a red up-arrow; SPENT $292, SAVED $0            $146 A MONTH, 7% A YEAR ASSUMED

World units are 4K px at zoom 1; a vertical frame at zoom z shows 3840/z x 6827/z. kit.Cam keeps every hero
in the top 70 % / left 88 % of the frame; kit.CaptionBand keeps the caption band clean. Every time comes from
the voice (kit.Timing: heard word times), so a new take re-times the film. Facts land through Land() (a Num
that starts at its own value: no frame ever shows a passing figure).

Items written here (not in the kit; all reusable): RaiseBar (an amount as a bar: a share turns grey, breaks
off and falls; the rest parts into equal pieces; one piece flies off into a slab), Slab (a labelled block of
money that can split into two halves, one of which drops into a target), Receipt (a till receipt that prints
its rows on cue, with up-arrows and totals), Diverge (two lines over the years, to scale, plus a dashed
put-in line and a hatched gap between them), Bracket (a square bracket that draws on). Veil is from 080.
"""
import importlib.util
import math
import pathlib
import sys

import skia

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "_kit"))                                    # films/_kit
import kit                                                                       # noqa: E402
from kit import Cam, CaptionBand, Flow, Num, SplitBar, Tag, Timing, Txt, end_card, fit, shade_of  # noqa: E402
from engine import (LOOKS, Film, Item, PenMark, Print, Stamp, clamp, draw_text, ease_in_out, ease_out_back,  # noqa: E402
                    ease_out_cubic, paint, partial_path, ramp, text_width, tile_image)


def _load(name, file):
    spec = importlib.util.spec_from_file_location(name, HERE / file)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod


F = _load("facts_092", "facts.py")                 # the old spec's arithmetic, asserted on import
BOARD = _load("board_092", "make_board.py")

# ------------------------------------------------------------------ the look: a green ledger sheet
INK = (18, 32, 50)                                 # brand navy as the ink
MUTE = (78, 96, 86)                                # green-grey for small print
WHITE = (255, 255, 252)
GOLDF, GOLD_T = (242, 184, 40), (146, 98, 0)       # the raise: fill / type
GREENF, GREEN_T = (30, 152, 84), (12, 108, 56)     # saved (Sam): fill / type
REDF, RED_T = (214, 62, 50), (176, 34, 28)         # spent (Alex): fill / type
TAXF = (148, 156, 150)                             # the tax slice
RECEIPT = (253, 252, 247)

# ------------------------------------------------------------------ the board: two columns
XL, XR = -2350, 2350
CW = 3300                                          # content width of a cluster
TOP = -7400
FH = kit.FORMATS["short"]["fh"]


# ------------------------------------------------------------------ small drawing helpers
def _lerp(c0, c1, u):
    u = clamp(u)
    return tuple(int(a + (b - a) * u) for a, b in zip(c0, c1))


def _rrect(c, rect, rgb, a, r=26):
    r = min(r, rect.width() / 2, rect.height() / 2)
    c.drawRRect(skia.RRect.MakeRectXY(rect, r, r), paint(rgb, a))


def _block(c, rect, rgb, a, r=26):
    """A money block: a soft shadow, a slight top-to-bottom falloff, a lighter top edge."""
    if a <= 0 or rect.width() <= 1 or rect.height() <= 1:
        return
    c.save(); c.translate(10, 18)
    _rrect(c, rect, (40, 50, 40), 0.18 * a, r)
    c.restore()
    kit._grad_bar(c, rect, rgb, a, radius=r)
    hi = skia.Rect.MakeLTRB(rect.left() + 10, rect.top() + 8, rect.right() - 10, rect.top() + rect.height() * 0.22)
    _rrect(c, hi, (255, 255, 255), 0.16 * a, r * 0.6)


def _hatch(c, rect, rgb, a, gap=60, width=9):
    c.save(); c.clipRect(rect, skia.ClipOp.kIntersect, True)
    p = paint(rgb, a, stroke=width)
    x = rect.left() - rect.height()
    while x < rect.right():
        c.drawLine(x, rect.bottom(), x + rect.height(), rect.top(), p); x += gap
    c.restore()


def _text(c, res, s, x, y, size, rgb, a, align="center", track=0.04, font="cond"):
    if a > 0 and s:
        draw_text(c, res, s, x, y, size, font, rgb, a, track, align)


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


class RaiseBar(Item):
    """An amount as one bar, to scale (x0 = left end, y = centre). At t_mark its last `cut` share turns grey
    with two lines of type in it; at t_cut that slice breaks off and falls away. At t_split the rest parts into
    len(months) equal pieces with a letter under each. At t_lift the first piece flies into `slab` (a world
    rect) and leaves a dashed gap; a Slab item drawn there takes over when it lands (t_lift + fly)."""
    z = 20

    def __init__(self, x0, y, w, h, cut, t_in, t_mark, t_cut, t_split, t_lift, slab, months="JFMAMJJASOND",
                 rgb=GOLDF, cut_rgb=TAXF, label=("", ""), letter_size=170, fly=0.55, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x0, self.y, self.w, self.h, self.cut = x0, y, w, h, cut
        self.t_mark, self.t_cut, self.t_split, self.t_lift, self.slab, self.fly = t_mark, t_cut, t_split, t_lift, slab, fly
        self.months, self.rgb, self.crgb, self.label, self.ls = months, rgb, cut_rgb, label, letter_size
        self.kw = w * (1 - cut)

    def piece(self, i, t):
        n = len(self.months)
        g = 30 * ease_out_cubic(ramp(t, self.t_split, 0.45))
        pw = (self.kw - (n - 1) * g) / n
        x = self.x0 + i * (pw + g)
        return skia.Rect.MakeLTRB(x, self.y - self.h / 2, x + pw, self.y + self.h / 2)

    def letter_y(self):
        return self.y + self.h / 2 + self.ls * 1.25

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.y - self.h - 300, self.x0 + self.w + 900, self.slab.bottom() + 300)

    def cues(self):
        return [("pencil", self.t_mark, 0.4, {"dur": 0.3}), ("snip", self.t_cut, 0.6, {}), ("drop", self.t_cut + 0.15, 0.35, {}),
                ("ticks", self.t_split, 0.4, {}), ("slide", self.t_lift, 0.45, {})]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.2)
        if a <= 0:
            return
        x0, y, w, h = self.x0, self.y, self.w, self.h
        top, bot = y - h / 2, y + h / 2
        wipe = ease_out_cubic(ramp(t, self.t_in, 0.6))
        c.save(); c.clipRect(skia.Rect.MakeLTRB(x0 - 60, top - 2000, x0 - 60 + (w + 2000) * wipe, bot + 4000))
        # the outline of the whole raise stays as a dashed ghost once the slice is gone
        if t >= self.t_cut:
            gp = paint(MUTE, 0.55 * a * ramp(t, self.t_cut, 0.4), stroke=8)
            gp.setPathEffect(skia.DashPathEffect.Make([36, 26], 0))
            c.drawRoundRect(skia.Rect.MakeLTRB(x0 + self.kw + 30, top, x0 + w, bot), 22, 22, gp)
        # what is left: one bar, or its months
        if t < self.t_split:
            _block(c, skia.Rect.MakeLTRB(x0, top, x0 + self.kw + (0 if t >= self.t_mark else 1), bot), self.rgb, a)
        else:
            for i in range(len(self.months)):
                r = self.piece(i, t)
                if i == 0 and t >= self.t_lift:
                    gp = paint(GOLD_T, 0.7 * a, stroke=8); gp.setPathEffect(skia.DashPathEffect.Make([30, 22], 0))
                    c.drawRoundRect(r, 16, 16, gp)
                    continue
                _block(c, r, self.rgb, a, 16)
            for i, m in enumerate(self.months):                         # the month letters
                la = a * ramp(t, self.t_split + 0.04 * i, 0.2)
                r = self.piece(i, t)
                _text(c, res, m, r.centerX(), self.letter_y(), self.ls, GOLD_T if i == 0 else MUTE, la)
        # the slice, before it falls: the full bar's last share
        if t < self.t_cut:
            u = ramp(t, self.t_mark, 0.3)
            sr = skia.Rect.MakeLTRB(x0 + self.kw, top, x0 + w, bot)
            if t < self.t_mark:
                _block(c, skia.Rect.MakeLTRB(x0, top, x0 + w, bot), self.rgb, a)
            else:
                self._slice(c, res, sr, a, u)
                c.drawLine(x0 + self.kw, top - 40, x0 + self.kw, bot + 40, paint(WHITE, a * u, stroke=14))
        else:                                                             # it falls away, turning
            u = ramp(t, self.t_cut, 0.95)
            if u < 1:
                e = ease_out_cubic(u)
                sw = w - self.kw
                c.save()
                c.translate(x0 + self.kw + sw / 2 + 320 * e, y + 1500 * u * u)
                c.rotate(24 * e)
                self._slice(c, res, skia.Rect.MakeXYWH(-sw / 2, -h / 2, sw, h), a * (1 - ramp(u, 0.5, 0.5)), 1.0)
                c.restore()
        c.restore()
        # the first month flies down into the slab
        if self.t_lift <= t < self.t_lift + self.fly:
            u = ease_in_out(ramp(t, self.t_lift, self.fly))
            r0, r1 = self.piece(0, t), self.slab
            cx = r0.centerX() + (r1.centerX() - r0.centerX()) * u
            cy = r0.centerY() + (r1.centerY() - r0.centerY()) * u - 500 * math.sin(math.pi * u)
            ww = r0.width() + (r1.width() - r0.width()) * u
            hh = r0.height() + (r1.height() - r0.height()) * u
            _block(c, skia.Rect.MakeXYWH(cx - ww / 2, cy - hh / 2, ww, hh), self.rgb, a, 16 + 10 * u)

    def _slice(self, c, res, rect, a, u):
        _rrect(c, rect, _lerp(self.rgb, self.crgb, u), a, 22)
        if u > 0:
            _hatch(c, rect, WHITE, 0.25 * a * u, 54, 8)
            l1, l2 = self.label
            s1 = fit(res, l1, rect.width() * 0.8, "cond", 0.04, cap=rect.height() * 0.46)
            s2 = fit(res, l2, rect.width() * 0.8, "cond", 0.1, cap=rect.height() * 0.2)
            _text(c, res, l1, rect.centerX(), rect.centerY() + s1 * 0.12, s1, WHITE, a * u)
            _text(c, res, l2, rect.centerX(), rect.centerY() + s1 * 0.12 + s2 * 1.25, s2, WHITE, 0.95 * a * u, track=0.1)


class Slab(Item):
    """A block of money with its amount on it ((x, y) = centre). split = dict(t, left=(label, rgb, (x, y)),
    right=(label, rgb, (x, y)), t_right): at t it parts into two equal halves that slide to their own centres;
    the left half takes its colour and label at once, the right one at t_right. drop = dict(t, to=(x, y),
    scale): the left half then drops into a target (a piggy bank's slot) and is gone."""
    z = 25

    def __init__(self, x, y, w, h, text, t_in, rgb=GOLDF, text_rgb=INK, split=None, drop=None, pop=True, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.w, self.h, self.text, self.rgb, self.trgb = x, y, w, h, text, rgb, text_rgb
        self.split, self.drop, self.pop = split, drop, pop

    def rect(self):
        return skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)

    def half_xy(self, side, t=1e9):
        s = self.split
        u = ease_out_back(ramp(t, s["t"], 0.55), 1.2)
        x0, y0 = self.x + side * self.w / 4, self.y
        x1, y1 = (s["left"] if side < 0 else s["right"])[2]
        return x0 + (x1 - x0) * u, y0 + (y1 - y0) * u

    def bounds(self, res):
        r = self.rect().makeOutset(1400, 900)
        if self.drop:
            tx, ty = self.drop["to"]
            r.join(skia.Rect.MakeLTRB(tx - 600, ty - 600, tx + 600, ty + 600))
        return r

    def cues(self):
        out = [("pop", self.t_in, 0.55, {})] if self.pop else []
        if self.split:
            out += [("snip", self.split["t"], 0.5, {}), ("pop", self.split.get("t_right", self.split["t"]) + 0.05, 0.4, {})]
        if self.drop:
            out += [("drop", self.drop["t"] + 0.45, 0.6, {})]
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.12)
        if a <= 0:
            return
        s = self.split
        if not s or t < s["t"]:
            k = 1 + 0.12 * (1 - ease_out_cubic(ramp(t, self.t_in, 0.35))) if self.pop else 1.0
            c.save(); c.translate(self.x, self.y); c.scale(k, k)
            r = skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, self.w, self.h)
            _block(c, r, self.rgb, a)
            ts = fit(res, self.text, self.w * 0.8, "cond", 0.03, cap=self.h * 0.7)
            _text(c, res, self.text, 0, ts * 0.36, ts, self.trgb, a, track=0.03)
            c.restore()
            return
        hw = self.w / 2 - 8
        for side, (label, rgb, _) in ((-1, s["left"]), (1, s["right"])):
            tc = s["t"] if side < 0 else s.get("t_right", s["t"])
            u = ramp(t, tc, 0.3)
            cx, cy = self.half_xy(side, t)
            sc, al = 1.0, a
            if side < 0 and self.drop and t >= self.drop["t"]:
                d = self.drop
                v = ease_in_out(ramp(t, d["t"], 0.55))
                tx, ty = d["to"]
                cx, cy = cx + (tx - cx) * v, cy + (ty - cy) * v - 300 * math.sin(math.pi * v)
                sc = 1 - (1 - d.get("scale", 0.25)) * v
                al = a * (1 - ramp(v, 0.8, 0.2))
                if al <= 0:
                    continue
            c.save(); c.translate(cx, cy); c.scale(sc, sc)
            r = skia.Rect.MakeXYWH(-hw / 2, -self.h / 2, hw, self.h)
            _block(c, r, _lerp(self.rgb, rgb, u), al, 22)
            ts = fit(res, self.text, hw * 0.8, "cond", 0.03, cap=self.h * 0.5)
            ua = ramp(t, s["t"], 0.15)                                    # the amount goes at the split: each half is only half of it
            _text(c, res, self.text, 0, ts * 0.36, ts, self.trgb, al * (1 - ua))
            ls = fit(res, label, hw * 0.82, "cond", 0.06, cap=self.h * 0.42)
            lrgb = WHITE if kit.lum(rgb) < 150 else INK
            _text(c, res, label, 0, ls * 0.36, ls, lrgb, al * ramp(u, 0.4, 0.6), track=0.06)
            c.restore()


def _up_arrow(c, x, y, s, rgb, a, k=1.0):
    """A bold up-arrow, (x, y) = its centre, s = its height, k = scale (pop)."""
    if a <= 0:
        return
    c.save(); c.translate(x, y); c.scale(k, k)
    p = skia.Path()
    hw, sw = s * 0.42, s * 0.16
    p.moveTo(0, -s / 2); p.lineTo(hw, -s / 2 + hw * 1.05); p.lineTo(sw, -s / 2 + hw * 1.05); p.lineTo(sw, s / 2)
    p.lineTo(-sw, s / 2); p.lineTo(-sw, -s / 2 + hw * 1.05); p.lineTo(-hw, -s / 2 + hw * 1.05); p.close()
    c.drawPath(p, paint(rgb, a))
    c.restore()


class Receipt(Item):
    """A till receipt drawn in code (an illustration, and it says so): a title and a note, rows that print on at
    their times (text + a red up-arrow), a dashed rule and total rows (label, value, t, rgb, size). (x, y) = TOP
    centre; rot in degrees. row_xy(i) = the world point at the end of row i (for pen marks and the camera)."""
    z = 30

    def __init__(self, x, y, w, h, rot, t_in, title, note, rows, totals, row_size=250, arrow_rgb=REDF, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.w, self.h, self.rot = x, y, w, h, rot
        self.title, self.note, self.rows, self.totals, self.rs, self.arrow = title, note, rows, totals, row_size, arrow_rgb
        self.pad = w * 0.08

    def _ry(self, i):
        return self.h * (0.34 + 0.115 * i)

    def _ty(self, j):
        return self.h * (0.34 + 0.115 * len(self.rows) + 0.09 + 0.15 * j)

    def world(self, lx, ly):
        r = math.radians(self.rot)
        return self.x + lx * math.cos(r) - ly * math.sin(r), self.y + lx * math.sin(r) + ly * math.cos(r)

    def total_xy(self, j):
        return self.world(self.w / 2 - self.pad - 250, self._ty(j) - self.totals[j][4] * 0.35)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w, self.y - 400, self.x + self.w, self.y + self.h + 600)

    def cues(self):
        return [("pop", self.t_in, 0.6, {})] + [("click", tr, 0.5, {}) for _, tr in self.rows] + \
               [("impact", tt, 0.35, {}) for _, _, tt, _, _ in self.totals]

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, 0.45))
        a = ramp(t, self.t_in, 0.12) * self.fade(t)
        if a <= 0:
            return
        W, H, p = self.w, self.h, self.pad
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot + 3 * (1 - u))
        reveal = H * (0.25 + 0.75 * u)                                   # it prints out downwards
        edge = skia.Path(); edge.moveTo(-W / 2, 0); edge.lineTo(W / 2, 0)
        n = 18; zz = W / n
        edge.lineTo(W / 2, reveal)
        for i in range(n):
            edge.lineTo(W / 2 - (i + 0.5) * zz, reveal + (34 if i % 2 == 0 else 0))
            edge.lineTo(W / 2 - (i + 1) * zz, reveal)
        edge.close()
        c.save(); c.translate(14, 30); c.drawPath(edge, paint((30, 40, 30), 0.16 * a, blur=26)); c.restore()
        c.drawPath(edge, paint(RECEIPT, a))
        c.save(); c.clipPath(edge, skia.ClipOp.kIntersect, True)
        ts = H * 0.085
        _text(c, res, self.title, -W / 2 + p, H * 0.13, ts, INK, a, "left", 0.05)
        _text(c, res, self.note, -W / 2 + p, H * 0.13 + ts * 0.85, ts * 0.42, MUTE, a, "left", 0.14)
        dp = paint(INK, 0.55 * a, stroke=7); dp.setPathEffect(skia.DashPathEffect.Make([22, 16], 0))
        c.drawLine(-W / 2 + p, H * 0.215, W / 2 - p, H * 0.215, dp)
        for i, (label, tr) in enumerate(self.rows):
            ra = ramp(t, tr, 0.18)
            yy = self._ry(i)
            # an empty dotted line waits for each row
            gp = paint(MUTE, 0.35 * a, stroke=5); gp.setPathEffect(skia.DashPathEffect.Make([8, 18], 0))
            c.drawLine(-W / 2 + p, yy + 20, W / 2 - p, yy + 20, gp)
            if ra <= 0:
                continue
            rev = len(label) * ramp(t, tr, 0.25) + 0.999
            draw_text(c, res, label, -W / 2 + p, yy, self.rs, "cond", INK, a * ra, 0.05, "left", rev)
            k = 1 + 0.5 * (1 - ease_out_back(ramp(t, tr + 0.12, 0.35), 2.0))
            _up_arrow(c, W / 2 - p - self.rs * 0.4, yy - self.rs * 0.36, self.rs * 0.92, self.arrow, a * ramp(t, tr + 0.12, 0.12), k)
        yl = self._ty(0) - self.totals[0][4] * 1.15 if self.totals else H * 0.8
        c.drawLine(-W / 2 + p, yl, W / 2 - p, yl, dp)
        for j, (label, val, tt, rgb, vs) in enumerate(self.totals):
            ta = ramp(t, tt, 0.2)
            if ta <= 0:
                continue
            yy = self._ty(j)
            _text(c, res, label, -W / 2 + p, yy, self.rs * 0.95, INK, a * ta, "left", 0.08)
            k = 1 + 0.18 * (1 - ease_out_cubic(ramp(t, tt, 0.4)))
            c.save(); c.translate(W / 2 - p, yy - vs * 0.35); c.scale(k, k)
            _text(c, res, val, 0, vs * 0.35, vs, rgb, a * ta, "right", 0.03)
            c.restore()
        c.restore()
        c.restore()


class Diverge(Item):
    """Two people's extra wealth over the years on one plot, to scale. x0 = left end of the axis, base = the
    zero line, (w, h) = plot size, vmax = the value at the top. a_m / b_m = values per month (same length);
    both lines draw on together between t0 and t1 with a dot riding each tip. put_m (optional) draws as a
    dashed line at t_put; at t_gap the area between it and line a fills with a hatch. pt(m, v) = world point."""
    z = 22

    def __init__(self, x0, base, w, h, vmax, a_m, b_m, t_in, t0, t1, put_m=None, t_put=None, t_gap=None,
                 a_rgb=GREENF, b_rgb=REDF, put_rgb=INK, ticks=(), lab_size=185, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x0, self.base, self.w, self.h, self.vmax = x0, base, w, h, vmax
        self.a_m, self.b_m, self.put_m, self.n = a_m, b_m, put_m, len(a_m) - 1
        self.t0, self.t1, self.t_put, self.t_gap = t0, t1, t_put, t_gap
        self.a_rgb, self.b_rgb, self.put_rgb, self.ticks, self.ls = a_rgb, b_rgb, put_rgb, ticks, lab_size

    def pt(self, m, v):
        return self.x0 + self.w * m / self.n, self.base - self.h * v / self.vmax

    def _path(self, vals, upto, lift=0.0):
        p = skia.Path()
        m_end = self.n * upto
        k = int(m_end)
        for m in range(0, k + 1):
            x, y = self.pt(m, vals[m])
            (p.moveTo if m == 0 else p.lineTo)(x, y - lift)
        if k < self.n and m_end > k:
            f = m_end - k
            v = vals[k] + (vals[k + 1] - vals[k]) * f
            x, y = self.pt(m_end, v)
            p.lineTo(x, y - lift)
        return p

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 700, self.base - self.h - 400, self.x0 + self.w + 400, self.base + 500)

    def cues(self):
        out = [("riser", self.t0, 0.25, {"dur": max(0.6, self.t1 - self.t0)})]
        if self.t_put is not None:
            out.append(("pencil", self.t_put, 0.5, {"dur": 0.6}))
        if self.t_gap is not None:
            out.append(("shimmer", self.t_gap, 0.4, {}))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x0, base, w, h = self.x0, self.base, self.w, self.h
        g = ease_out_cubic(ramp(t, self.t_in, 0.5))
        ap = paint(INK, a, stroke=14); ap.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawLine(x0, base, x0 + (w + 60) * g, base, ap)
        c.drawLine(x0, base, x0, base - (h + 80) * g, ap)
        for m, label in self.ticks:
            x, _ = self.pt(m, 0)
            c.drawLine(x, base, x, base + 40, paint(INK, a * g, stroke=10))
            _text(c, res, label, x, base + 50 + self.ls * 1.05, self.ls, MUTE, a * g, "center", 0.06)
        _text(c, res, "$0", x0 - 50, base + self.ls * 0.36, self.ls * 1.05, MUTE, a * g, "right", 0.04)
        # the gap between what was put in and what it became: the growth
        if self.t_gap is not None and self.put_m is not None and t >= self.t_gap:
            u = ease_in_out(ramp(t, self.t_gap, 0.8))
            area = skia.Path()
            for m in range(self.n + 1):
                x, y = self.pt(m, self.a_m[m]); (area.moveTo if m == 0 else area.lineTo)(x, y)
            for m in range(self.n, -1, -1):
                x, y = self.pt(m, self.put_m[m]); area.lineTo(x, y)
            area.close()
            c.save(); c.clipPath(area, skia.ClipOp.kIntersect, True)
            clip = skia.Rect.MakeLTRB(x0, base - h - 50, x0 + w * u, base)
            c.drawRect(clip, paint(GREENF, 0.2 * a))
            _hatch(c, clip, GREENF, 0.45 * a, 56, 9)
            c.restore()
        # the put-in line (dashed, straight)
        if self.put_m is not None and self.t_put is not None and t >= self.t_put:
            u = ease_in_out(ramp(t, self.t_put, 0.6))
            pp = paint(self.put_rgb, a, stroke=18); pp.setPathEffect(skia.DashPathEffect.Make([56, 34], 0))
            pp.setStrokeCap(skia.Paint.kButt_Cap)
            c.drawPath(self._path(self.put_m, u), pp)
        # the two lines and their riding dots
        u = ease_in_out(ramp(t, self.t0, self.t1 - self.t0))
        if u > 0:
            for vals, rgb, lift in ((self.b_m, self.b_rgb, 22), (self.a_m, self.a_rgb, 0)):
                lp = paint(rgb, a, stroke=32); lp.setStrokeCap(skia.Paint.kRound_Cap); lp.setStrokeJoin(skia.Paint.kRound_Join)
                c.drawPath(self._path(vals, u, lift), lp)
                m = self.n * u
                k = min(int(m), self.n - 1)
                v = vals[k] + (vals[k + 1] - vals[k]) * (m - k)
                x, y = self.pt(m, v)
                c.drawCircle(x, y - lift, 56, paint(rgb, a))
                c.drawCircle(x, y - lift, 24, paint(WHITE, a))


class Bracket(Item):
    """A vertical square bracket that draws on: from (x, y0) out by `depth` (negative = to the left), down to
    y1 and back. dash=(on, off) makes it dashed."""
    z = 60

    def __init__(self, x, y0, y1, depth, t_in, rgb, width=18, dur=0.4, dash=None, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.rgb, self.wd, self.dur, self.dash = rgb, width, dur, dash
        p = skia.Path(); p.moveTo(x, y0); p.lineTo(x + depth, y0); p.lineTo(x + depth, y1); p.lineTo(x, y1)
        self.p = p

    def bounds(self, res):
        return self.p.getBounds().makeOutset(100, 100)

    def cues(self):
        return [("pencil", self.t_in, 0.4, {"dur": 0.35})]

    def draw(self, c, res, t):
        a = self.fade(t)
        u = ease_out_cubic(ramp(t, self.t_in, self.dur))
        if a > 0 and u > 0:
            sp = paint(self.rgb, a, stroke=self.wd); sp.setStrokeJoin(skia.Paint.kRound_Join); sp.setStrokeCap(skia.Paint.kRound_Cap)
            if self.dash:
                sp.setPathEffect(skia.DashPathEffect.Make(list(self.dash), 0))
            c.drawPath(partial_path(self.p, u), sp)


# ------------------------------------------------------------------ the film
def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    BOARD.make()                                                  # assets/prep/ledger.png (once)
    look = dict(LOOKS["paper"], board="ledger.png", bg=(231, 238, 223), grade=(1.0, 1.0, 1.0), dim=(96, 108, 98),
                vignette=0.3, grain=0.018)
    film = Film(doc.duration, fps=30, look=look)
    S = kit.use_look("paper")
    kit._cur.update(ink=INK, mute=MUTE, accent=RED_T, good=GREEN_T, bad=RED_T, rail=(206, 216, 204), panel=RECEIPT)
    S.ink, S.mute, S.accent, S.good, S.bad = INK, MUTE, RED_T, GREEN_T, RED_T
    film.fade_in, film.fade_out = 0.0, 0.0                        # light look: no fade to black on the loop
    add, cue = film.add, film.cue
    cam = Cam(film, "short")
    res = doc.res()
    add(CaptionBand(film))

    def tw(text, size, track=0.04):
        return text_width(res, text, size, "cond", track)

    def Land(x, y, size, value, t, **k):
        """A figure that lands at once on its word: no roll (start = value), so no frame shows a passing number."""
        return Num(x, y, size, value, t, dur=0.01, start=value, **k)

    def blk(t, x, y, zoom, rot=0.0, strength=0.22, light=None, radius=None):
        """Camera key: world point (x, y) at the centre of the safe box, with a wide, gentle light."""
        return cam(t, x, y, zoom, rot, radius=radius or 0.85 * FH / zoom * 0.5, strength=strength, light=light, at=0.35, ax=0.44)

    def zfit(w, h, margin=0.93):
        return cam.fit(w, h, margin)

    # ============================================================ 1-2  HOOK (left, top; frame 0)
    cur = TOP
    add(Tag("LIFESTYLE INFLATION", XL, cur, 230, -1.0, rgb=INK, text_rgb=WHITE, sfx=False))
    cur += 230 * 1.25 + 190
    qlines = ["WHY DOES A RAISE", "LEAVE YOU NO RICHER?"]
    qs = min(fit(res, ln, CW, "cond", 0.04, cap=660) for ln in qlines)
    for i, ln in enumerate(qlines):
        cur += qs * (0.80 if i == 0 else 1.0)
        add(Txt(ln, XL, cur, qs, -2.0, rgb=INK if i == 0 else RED_T))
    add(PenMark("underline", XL, cur + qs * 0.15, tw(qlines[1], qs) * 1.02, qs * 0.05, t_in=0.06, dur=0.5, width=max(20, qs * 0.04),
                seed=2, rgb=REDF))
    cur += qs * 0.34
    pw1 = CW
    ph1 = pw1 * doc.meta["P01"]["h"] / doc.meta["P01"]["w"]
    add(Print("P01", XL, cur + 60 + ph1 / 2, pw1, rot=-0.8, t_in=-1.0, pin=False, border=0.02, sfx=False))
    cur += ph1 + 60 + 70
    ks = 250
    cur += ks * 1.3
    kicker = "SAME $5,000 RAISE  ·  20 YEARS LATER"
    add(Txt(kicker, XL, cur, ks, -1.0, rgb=INK, track=0.06, max_w=CW))
    kw_ = tw(kicker, ks, 0.06)
    k0 = XL - kw_ / 2
    a1, a2 = tw("SAME ", ks, 0.06), tw("SAME $5,000", ks, 0.06)
    add(PenMark("underline", k0 + (a1 + a2) / 2, cur + 40, (a2 - a1) * 1.08, 24, t_in=W(1, "five") - 0.05, dur=0.35, width=24, seed=3,
                rgb=GOLDF))
    b1 = tw("SAME $5,000 RAISE  ·  ", ks, 0.06)
    add(PenMark("underline", k0 + (b1 + kw_) / 2, cur + 40, (kw_ - b1) * 1.04, 24, t_in=W(2, "Twenty") - 0.05, dur=0.4, width=22, seed=4,
                rgb=INK))
    hw = CW / 2 - 90
    xl_, xr_ = XL - CW / 4 - 20, XL + CW / 4 + 20
    ls = 240
    cur += ls * 1.95
    add(Txt("SPEND IT ALL", xl_, cur, ls, -1.0, rgb=RED_T, track=0.08))
    add(Txt("SAVE HALF", xr_, cur, ls, -1.0, rgb=GREEN_T, track=0.08))
    ns = 880
    cur += ns * 0.97
    ny = cur
    n0 = add(Land(xl_, ny, ns, 0, -1.0, fmt=lambda v: "+$0", rgb=RED_T, max_w=hw, sfx=False))
    add(Land(xr_, ny, ns, F.SHOW_SAM / 1000, -1.0, fmt=lambda v: f"${v:.0f}K", rgb=GREEN_T, max_w=hw, sfx=False))
    add(kit._Rule(XL, ny - ns * 0.92, XL, ny + 30, -1.0, (150, 166, 152), 10))
    ss = 185
    cur += ss * 1.75
    add(Txt("NO RICHER", xl_, cur, ss, -1.0, rgb=RED_T, track=0.1))
    add(Txt("ABOUT, INVESTED", xr_, cur, ss, -1.0, rgb=GREEN_T, track=0.1))
    cur += 165 * 2.0
    add(Txt("EXAMPLE  ·  30% TAX  ·  ASSUMES 7% A YEAR  ·  NOT FINANCIAL ADVICE", XL, cur, 158, -1.0, rgb=MUTE, track=0.06, max_w=CW))
    HB = cur + 100
    hcy, hh = (TOP + HB) / 2, HB - TOP
    nyc = ny - ns * 0.36
    add(PenMark("ellipse", xl_, nyc + 10, n0.width(res) + 300, ns * 1.0, t_in=W(2, "richer") - 0.2, dur=0.45, width=28, seed=8, rot=-3,
                rgb=REDF))
    cue("impact", 0.04, 0.45)
    cue("impact", W(2, "richer"), 0.35)
    z0 = zfit(CW + 150, hh)
    blk(0.0, XL, hcy, z0, -0.4, strength=0.12)
    blk(W(1, "five") + 0.35, XL, hcy + 20, z0 * 1.015, -0.2, strength=0.14)
    blk(W(2, "richer") + 0.2, XL, hcy + 40, z0 * 1.03, 0.1, strength=0.2, light=(XL, ny - 500), radius=3000)
    blk(E(2) + 0.12, XL, hcy + 50, z0 * 1.035, 0.2, strength=0.2, light=(XL, ny - 500), radius=3000)

    # ============================================================ 14-15  THE FIX (right, top): laid out first, the chart hangs under it
    F0 = TOP
    t_f = L(14) - 0.3
    add(Tag("THE FIX", XR - CW / 2, F0, 270, t_f, rgb=GREENF, text_rgb=WHITE, align="left"))
    qn = fit(res, "YOUR NEXT RAISE", CW, "cond", 0.04, cap=640)
    yq = F0 + 340 + 170 + qn * 0.8
    add(Txt("YOUR NEXT RAISE", XR, yq, qn, L(14) - 0.05, rgb=INK))
    FBH = 620
    FBY = yq + 280 + FBH / 2
    t_sv = W(14, "savings") - 0.12
    t_up = W(15, "upgrade") - 0.1
    sb = add(SplitBar(XR, FBY, CW, FBH, 0.5, L(14) + 0.15, t_sv, t_up, part_rgb=GREENF, rest_rgb=GOLDF, part_dur=0.45,
                      rest_dur=0.55, lift=0, outline=True, rail=(214, 224, 212), ink=INK))
    add(Txt("1", sb.part_x(), FBY + FBH * 0.33, FBH * 0.78, t_sv + 0.25, rgb=WHITE))
    add(Txt("2", sb.rest_x(), FBY + FBH * 0.33, FBH * 0.78, t_up + 0.3, rgb=INK))
    st_s = 430
    y1_ = FBY + FBH / 2 + 260 + st_s * 0.8
    add(Txt("1 · SAVINGS FIRST", XR - CW / 2, y1_, st_s, t_sv + 0.1, rgb=GREEN_T, align="left", track=0.05, max_w=CW))
    y2_ = y1_ + st_s * 1.2
    add(Txt("2 · UPGRADES AFTER", XR - CW / 2, y2_, st_s, t_up + 0.1, rgb=GOLD_T, align="left", track=0.05, max_w=CW))
    FB = y2_ + 170
    fcy, fh = (F0 + FB) / 2, FB - F0
    zf = zfit(CW + 300, fh, 0.92)

    # ============================================================ 11-13  20 YEARS LATER (right, middle): geometry
    C0 = FB + 1250
    PW, PH = 2200, 2300
    X0 = XR - CW / 2 + 150
    X1 = X0 + PW
    PT = C0 + 1350
    BASE = PT + PH
    AY = BASE + 260 + 700                                 # Alex's row under the chart
    dy0 = AY + 400                                        # the two disclaimer lines
    CB = dy0 + 300

    # ============================================================ 3-5  THE RAISE (left, middle): its slab must sit under the chart
    BH, letter_size = 600, 170
    SLW, SLH = 1250, 620
    off_slab_top = 325 + 150 + 640 * 0.82 + 270 + BH + letter_size * 1.25 + 330 + 240     # R0 -> top of the month slab
    R0 = max(HB + 1450, CB + 330 - off_slab_top)
    t_r = L(3) - 0.35
    add(Tag("THE RAISE", XL - CW / 2, R0, 260, t_r, rgb=GOLDF, text_rgb=INK, align="left"))
    hy = R0 + 325 + 150 + 640 * 0.82
    add(Land(XL - CW / 2, hy, 640, F.RAISE, t_r + 0.1, prefix="$", rgb=GOLD_T, align="left", sfx=False))
    w5 = tw("$5,000", 640, 0.03)
    add(Txt("A YEAR", XL - CW / 2 + w5 + 100, hy - 300, 260, t_r + 0.2, rgb=INK, align="left", track=0.06))
    add(Txt("BEFORE TAX", XL - CW / 2 + w5 + 100, hy - 10, 220, t_r + 0.25, rgb=MUTE, align="left", track=0.08))
    BY = hy + 270 + BH / 2
    RY0 = BY + BH / 2 + letter_size * 1.25 + 330          # the result row
    SLX = XL + CW / 2 - SLW / 2 - 40
    SLY = RY0 + 240 + SLH / 2
    assert abs((SLY - SLH / 2) - (R0 + off_slab_top)) < 1e-6 and CB < SLY - SLH / 2 - 300, (CB, SLY)
    slab_rect = skia.Rect.MakeXYWH(SLX - SLW / 2, SLY - SLH / 2, SLW, SLH)
    t_mark = W(3, "thirty") - 0.08
    t_cut = W(4, "keep") - 0.05
    t_split = L(5) - 0.25
    t_lift = W(5, "Almost") + 0.05
    t292 = W(5, "three") - 0.05
    add(RaiseBar(XL - CW / 2, BY, CW, BH, F.TAX, t_r + 0.15, t_mark, t_cut, t_split, t_lift, slab_rect,
                 label=("30% TAX", "EXAMPLE"), letter_size=letter_size, fly=max(0.3, t292 - t_lift)))
    add(Slab(SLX, SLY, SLW, SLH, f"${F.SHOW_KEPT_M}", t292))
    add(Txt("A MONTH", SLX, SLY + SLH / 2 + 300, 260, t292 + 0.1, rgb=INK, track=0.08))
    KX = XL - CW / 2
    add(Txt("YOU KEEP", KX, RY0 + 230, 240, W(4, "keep") - 0.1, rgb=INK, align="left", track=0.08))
    t35 = W(4, "three") - 0.05
    n35 = add(Land(KX, RY0 + 230 + 560, 560, F.kept_y, t35, prefix="$", rgb=INK, align="left", hit=0.45))
    add(Txt("A YEAR", KX, RY0 + 230 + 560 + 290, 240, t35 + 0.1, rgb=MUTE, align="left", track=0.08))
    gap_l, gap_r = KX + n35.width(res), slab_rect.left()
    assert gap_r - gap_l > 520, (gap_l, gap_r)
    add(Txt("÷ 12", (gap_l + gap_r) / 2, SLY + 110, 280, t_split + 0.2, rgb=MUTE, track=0.04))
    RB = SLY + SLH / 2 + 380                              # bottom of the cluster
    rcy, rh = (R0 + RB) / 2, RB - R0
    cue("boom", t292 + 0.02, 0.3)
    zr = zfit(CW + 200, rh, 0.94)
    zt = zfit(CW + 250, 1, 0.97)                          # the bar's full width, pushed in
    blk(L(3) + 0.3, XL, rcy, zr, 0.3, strength=0.18, light=(XL, BY))
    blk(t_mark + 0.35, XL, BY + 350, zt, 0.1, strength=0.3, light=(XL + CW / 2 - CW * F.TAX / 2, BY), radius=1700)
    blk(t_cut + 0.2, XL, BY + 420, zt * 0.99, -0.1, strength=0.28, light=(XL - 300, BY + 300), radius=2000)
    blk(t35 + 0.35, XL, rcy + 40, zr * 1.02, -0.2, strength=0.2, light=(KX + 600, RY0 + 500), radius=2600)
    blk(t_split + 0.4, XL, rcy + 50, zr * 1.03, 0.0, strength=0.2, light=(XL, BY + 400), radius=2600)
    blk(t292 + 0.3, XL + 40, rcy + 60, zr * 1.04, 0.2, strength=0.22, light=(SLX - 400, SLY - 300), radius=2600)
    blk(E(5) + 0.05, XL + 45, rcy + 70, zr * 1.045, 0.25, strength=0.22, light=(SLX - 400, SLY - 300), radius=2600)   # hold

    # ============================================================ 6-7  ALEX (left, bottom)
    A0 = RB + 1250
    t_a = L(6) - 0.12
    add(Tag("ALEX", XL - CW / 2, A0, 330, t_a, rgb=REDF, text_rgb=WHITE, align="left"))
    add(Txt("SPENDS IT ALL", XL - CW / 2, A0 + 330 * 1.25 + 340, 330, W(6, "spends") - 0.05, rgb=RED_T, align="left", track=0.06))
    RCT = A0 + 1050
    RCW, RCH = 2850, 3050
    t_car, t_take, t_phone = W(7, "car") - 0.1, W(7, "takeout") - 0.1, W(7, "phone") - 0.1
    t_spent = W(6, "all") - 0.05
    t_saved0 = E(7) - 0.25
    rc = add(Receipt(XL + 120, RCT, RCW, RCH, -1.3, L(6) - 0.05, "ALEX'S NEW MONTH", "ILLUSTRATION",
                     [("CAR", t_car), ("TAKEOUT", t_take), ("PHONE PLAN", t_phone)],
                     [("SPENT", f"${F.SHOW_KEPT_M}", t_spent, RED_T, 380), ("SAVED", "$0", t_saved0, INK, 470)], row_size=280))
    add(Flow([(SLX, RB - 30), (SLX, RCT - 90)], L(6) - 0.45, dur=0.55, width=64, rgb=REDF, label="EVERY MONTH", label_size=230,
             label_side=-1, gain=0.3))
    sx_, sy_ = rc.total_xy(1)
    add(PenMark("ellipse", sx_ + 40, sy_, 700, 560, t_in=E(7) - 0.05, dur=0.4, width=24, seed=12, rot=-4, rgb=REDF))
    AB = RCT + RCH + 200
    acy, ah = (A0 + AB) / 2, AB - A0
    za = zfit(CW + 300, ah, 0.94)
    blk(L(6) + 0.4, XL + 100, acy, za, -0.3, strength=0.2, light=(XL, RCT + 900))
    blk(t_spent + 0.3, XL + 110, acy + 20, za * 1.02, -0.2, strength=0.22, light=(XL + 300, RCT + RCH * 0.8))
    blk(t_take + 0.2, XL + 130, acy + 50, za * 1.04, 0.0, strength=0.24, light=(XL, RCT + RCH * 0.45))
    blk(E(7) - 0.1, XL + 140, acy + 70, za * 1.05, 0.2, strength=0.24, light=(XL + 300, RCT + RCH * 0.85))

    # ============================================================ 8-10  SAM (right, bottom)
    S0 = A0
    t_s = L(8) - 0.15
    add(Tag("SAM", XR - CW / 2, S0, 330, t_s, rgb=GREENF, text_rgb=WHITE, align="left"))
    add(Txt("SAVES HALF", XR - CW / 2, S0 + 330 * 1.25 + 340, 330, W(8, "saves") - 0.05, rgb=GREEN_T, align="left", track=0.06))
    S2W, S2H = 2000, 700                                  # the same month, bigger: it is the hero here
    S2X, S2Y = XR + 320, S0 + 1500
    add(Flow([(slab_rect.right() + 40, SLY), (S2X, SLY), (S2X, S2Y - S2H / 2 - 90)], L(8) - 0.75, dur=0.75, width=64,
             rgb=GREENF, label="SAME RAISE", label_size=230, label_side=1, gain=0.3, corner=420))
    t_half = W(8, "half") - 0.1
    t_enjoy = W(8, "enjoys") - 0.05
    pw2 = 1500
    ph2 = pw2 * doc.meta["P02"]["h"] / doc.meta["P02"]["w"]
    PX, PY = XR - CW / 2 + pw2 / 2 + 20, S2Y + S2H / 2 + 300 + ph2 / 2
    pig = Print("P02", PX, PY, pw2, rot=1.2, t_in=t_half + 0.15, pin=False, border=0.025)
    RX = XR + 900                                         # the right column, beside the photo
    add(Slab(S2X, S2Y, S2W, S2H, f"${F.SHOW_KEPT_M}", L(8) - 0.05,
             split=dict(t=t_half, left=("SAVED", GREENF, (PX, S2Y)), right=("ENJOYED", GOLDF, (RX, S2Y)), t_right=t_enjoy),
             drop=dict(t=L(9) - 0.05, to=doc.on(pig, 0.47, 0.42), scale=0.22)))
    add(pig)
    ry = S2Y + S2H / 2 + 330
    t146 = W(9, "forty") - 0.2
    add(Txt("ABOUT", RX, ry + 230, 230, W(9, "about") - 0.1, rgb=MUTE, track=0.1))
    add(Land(RX, ry + 230 + 700, 700, F.SHOW_SAVE_M, t146, prefix="$", rgb=GREEN_T, hit=0.45, max_w=CW / 2 - 200))
    add(Txt("A MONTH", RX, ry + 230 + 700 + 290, 250, t146 + 0.1, rgb=GREEN_T, track=0.08))
    iy = ry + 230 + 700 + 290 + 330
    add(Txt("INVESTED AT", RX, iy + 220, 220, W(10, "invested") - 0.1, rgb=INK, track=0.1))
    t7 = W(10, "seven") - 0.08
    add(Land(RX, iy + 220 + 620, 620, 7, t7, suffix="%", rgb=INK, hit=0.35))
    add(Txt("A YEAR", RX, iy + 220 + 620 + 270, 240, t7 + 0.1, rgb=INK, track=0.08))
    sty = iy + 220 + 620 + 270 + 330
    add(Stamp("ASSUMED", RX, sty, 200, rot=-7, t_in=t7 + 0.3, rgb=RED_T))
    SB = max(PY + ph2 / 2, sty + 200) + 330
    t_real = W(10, "Real") - 0.1
    add(Txt("REAL RETURNS VARY AND CAN BE NEGATIVE", XR, SB, 210, t_real, rgb=RED_T, track=0.06, max_w=CW))
    SBB = SB + 150
    zs1 = min(zfit(CW + 300, (S2Y + S2H / 2 + 300) - (S0 - 100), 0.9), 1.02)
    s1y = (S0 + S2Y + S2H / 2) / 2 + 150
    blk(L(8) - 0.15, 0, (SLY + S2Y) / 2, 0.5, 0.0, strength=0.1, light=(XR, S2Y), radius=5000)   # the whip: both lanes
    blk(L(8) + 0.5, XR, s1y, zs1, 0.3, strength=0.2, light=(S2X, S2Y), radius=2600)
    blk(t_enjoy + 0.25, XR, s1y + 40, zs1 * 1.02, 0.1, strength=0.22, light=(XR, S2Y), radius=2600)
    blk(E(8) + 0.05, XR, s1y + 50, zs1 * 1.025, 0.0, strength=0.22, light=(XR, S2Y), radius=2600)                 # hold
    s2t = S2Y - S2H / 2 - 100
    zs2 = zfit(CW + 300, SBB - s2t, 0.94)
    s2y = (s2t + SBB) / 2
    blk(L(9) + 0.35, XR, s2y, zs2, -0.2, strength=0.22, light=(PX, PY - 300), radius=2400)
    blk(t146 + 0.4, XR, s2y + 20, zs2 * 1.01, -0.3, strength=0.24, light=(RX, ry + 700), radius=2400)
    blk(t7 + 0.3, XR, s2y + 40, zs2 * 1.02, 0.0, strength=0.24, light=(RX, iy + 600), radius=2600)
    blk(E(10) + 0.1, XR, s2y + 50, zs2 * 1.025, 0.2, strength=0.2, light=(XR, SB - 600), radius=3000)

    # ============================================================ 11-13  20 YEARS LATER (right, middle)
    t_c = L(11) - 0.3
    add(Tag("20 YEARS LATER", XR - CW / 2, C0, 270, t_c, rgb=INK, text_rgb=WHITE, align="left"))
    add(Txt("EXTRA WEALTH FROM THE SAME RAISE", XR - CW / 2, C0 + 340 + 250, 220, t_c + 0.15, rgb=MUTE, align="left", track=0.08))
    VMAX = 80_000
    months = list(range(0, F.YEARS * 12 + 1))
    sam_m = [F.fv(m) for m in months]
    put_m = [F.save_m * m for m in months]
    alex_m = [0.0 for _ in months]
    assert abs(put_m[-1] - F.put_in) < 1e-6 and abs(sam_m[-1] - F.SAM) < 1e-6 and sam_m[-1] < VMAX
    t_line0 = W(11, "Twenty") - 0.05
    t76 = W(11, "seventy") - 0.08
    t_put = W(13, "put") - 0.1
    t_gap = W(13, "rest") - 0.1
    ch = add(Diverge(X0, BASE, PW, PH, VMAX, sam_m, alex_m, t_c + 0.1, t_line0, t76, put_m=put_m, t_put=t_put, t_gap=t_gap,
                     ticks=((0, "NOW"), (120, "YEAR 10"), (240, "YEAR 20"))))
    lgx, lgy = X0 + 110, PT + 260                          # legend in the empty upper-left of the plot
    for i, (name, sub, rgb, trgb) in enumerate((("SAM", "SAVES HALF", GREENF, GREEN_T), ("ALEX", "SPENDS IT ALL", REDF, RED_T))):
        yy = lgy + i * 330
        add(kit._Rule(lgx, yy - 80, lgx + 200, yy - 80, t_line0 + 0.1 * i, rgb, 30))
        add(Txt(name, lgx + 260, yy, 250, t_line0 + 0.1 * i, rgb=trgb, align="left", track=0.06))
        add(Txt(sub, lgx + 260 + tw(name, 250, 0.06) + 60, yy, 180, t_line0 + 0.1 * i + 0.1, rgb=MUTE, align="left", track=0.08))
    ex, ey = ch.pt(240, F.SAM)
    v76x = X1 + 520
    n76b = add(Land(v76x, PT - 90, 520, F.SHOW_SAM, t76, prefix="$", rgb=GREEN_T, align="right", hit=0.5))
    add(Txt("ABOUT", v76x - n76b.width(res) - 60, PT - 90, 230, t76, rgb=GREEN_T, align="right", track=0.08))
    cue("boom", t76 + 0.02, 0.4)
    yP = ch.pt(240, F.put_in)[1]                          # the right column: what Sam put in, and the growth
    BX = X1 + 90
    add(Bracket(BX, BASE - 6, yP + 14, 70, t_put + 0.25, INK, width=18))
    add(Bracket(BX, yP - 14, ey + 6, 70, t_gap + 0.1, GREENF, width=22))
    t35k = W(13, "thirty") - 0.06
    add(Land(BX + 140, (BASE + yP) / 2 + 40, 330, F.put_in, t35k, prefix="$", rgb=INK, align="left", hit=0.35))
    add(Txt("PUT IN", BX + 140, (BASE + yP) / 2 + 40 + 250, 220, t35k + 0.1, rgb=INK, align="left", track=0.08))
    gy = (yP + ey) / 2
    add(Txt("GROWTH", BX + 140, gy, 330, W(13, "growth") - 0.15, rgb=GREEN_T, align="left", track=0.05))
    add(Txt("MORE THAN", BX + 140, gy + 260, 200, E(13) - 0.3, rgb=GOLD_T, align="left", track=0.08))
    add(Txt("DOUBLE", BX + 140, gy + 260 + 220, 200, E(13) - 0.2, rgb=GOLD_T, align="left", track=0.08))
    t_alex = W(12, "Alex") - 0.05                          # Alex's row under the chart (line 12)
    add(Txt("ALEX", X0 - 120, AY, 300, t_alex - 0.05, rgb=RED_T, align="left", track=0.08))
    nx0 = X0 - 120 + tw("ALEX", 300, 0.08) + 90
    n0b = add(Land(nx0, AY + 60, 560, 0, t_alex, fmt=lambda v: "+$0", rgb=RED_T, align="left", hit=0.4))
    nl_w = tw("NORMAL LIFE", 250, 0.05) + 250 * 0.84
    add(Stamp("NORMAL LIFE", nx0 + n0b.width(res) + 140 + nl_w / 2, AY - 120, 250, rot=-6, t_in=W(12, "normal") - 0.05, rgb=RED_T))
    add(Txt("ILLUSTRATION  ·  ASSUMES 7% A YEAR, MONTHLY DEPOSITS, NO FEES OR TAXES", XR, dy0, 160, t_c + 0.3, rgb=MUTE, track=0.06,
            max_w=CW))
    add(Txt("PAST PERFORMANCE DOESN'T GUARANTEE FUTURE RESULTS  ·  NOT INVESTMENT ADVICE", XR, dy0 + 230, 160, t_c + 0.35, rgb=MUTE,
            track=0.06, max_w=CW))
    ccy, chh = (C0 + CB) / 2, CB - C0
    zc = zfit(CW + 600, chh, 0.93)
    blk(L(11) + 0.4, XR + 80, ccy, zc, 0.3, strength=0.2, light=(XR, PT + PH * 0.6), radius=3200)
    blk(t76 + 0.3, XR + 90, ccy + 10, zc * 1.01, 0.1, strength=0.24, light=(X1, PT + 200), radius=2600)
    blk(E(11) + 0.05, XR + 95, ccy + 15, zc * 1.015, 0.0, strength=0.24, light=(X1, PT + 200), radius=2600)      # hold
    zal = zfit(CW + 400, 1, 0.95)
    blk(L(12) + 0.35, XR, BASE - 300, zal, -0.2, strength=0.28, light=(XR - 300, AY - 100), radius=2400)
    blk(E(12) - 0.05, XR + 10, BASE - 280, zal * 1.01, -0.3, strength=0.28, light=(XR - 200, AY - 100), radius=2400)
    blk(L(13) + 0.35, XR + 150, PT + PH * 0.55, zal, 0.0, strength=0.26, light=(X1 + 300, BASE - 700), radius=2400)
    blk(t_gap + 0.15, XR + 150, PT + PH * 0.52, zal * 1.01, 0.2, strength=0.24, light=(X1, gy), radius=2400)
    blk(E(13) + 0.1, XR + 80, ccy, zc, 0.3, strength=0.2, light=(XR + 200, PT + PH * 0.5), radius=3400)

    # ============================================================ 14-15  THE FIX: camera
    blk(L(14) + 0.45, XR, fcy, zf, -0.3, strength=0.2, light=(XR, FBY), radius=2800)
    blk(t_sv + 0.3, XR, fcy + 20, zf * 1.01, -0.1, strength=0.24, light=(sb.part_x(), FBY + 400), radius=2200)
    blk(t_up + 0.3, XR, fcy + 30, zf * 1.02, 0.1, strength=0.22, light=(XR, FBY + 400), radius=2800)
    blk(W(15, "Otherwise") - 0.1, XR, fcy + 35, zf * 1.025, 0.2, strength=0.22, light=(XR, FBY + 400), radius=2800)   # hold

    # ============================================================ veils: old clusters sink back into the ledger
    add(Veil(film, XL - 1950, TOP - 300, XL + 1950, HB + 200, L(3) + 0.25, None, strength=1.0))          # hook
    add(Veil(film, XL - 1950, R0 - 300, XL + 1950, RB + 100, L(9) + 0.2, None, strength=1.0))            # raise
    add(Veil(film, XL - 1950, A0 - 300, XL + 1950, AB + 200, L(9) + 0.2, None, strength=1.0))            # alex
    add(Veil(film, XR - 1950, SLY - 450, XR + 1950, SBB + 300, L(11) + 0.2, None, strength=1.0))         # sam + its arrow
    add(Veil(film, XR - 1950, C0 - 300, XR + 1950, CB + 200, L(14) + 0.2, None, strength=1.0))           # chart

    # ============================================================ end: the whole ledger; the question returns (loop)
    t_move = E(15) + 0.12
    t_back = W(15, "Otherwise") - 0.05
    for it in film.items:
        if isinstance(it, Veil):
            it.t_out = t_back
    board = (XL - CW / 2 - 150, TOP - 60, XR + CW / 2 + 400, max(AB, SBB) + 100)
    end_card(film, doc, "WHY DOES A RAISE LEAVE YOU NO RICHER?", board, t_move=t_move, t_in=t_move - 0.3,
             sub="SAVINGS FIRST, UPGRADES AFTER", rgb=INK, text_rgb=WHITE, light=(0, (TOP + board[3]) / 2))
    if "--report" in sys.argv:
        print(T.report())
        print(dict(HB=HB, FB=FB, C0=C0, CB=CB, R0=R0, SLY=SLY, RB=RB, A0=A0, AB=AB, SBB=SBB))
    return film
