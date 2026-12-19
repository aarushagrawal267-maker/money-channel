"""093 RULE OF 72: HOW FAST DOES YOUR MONEY DOUBLE?  Vertical Short (1080x1920), blueprint look, ORANGE accent.
Remake of 015_rule_of_72: every number comes from pipeline/specs/015_rule_of_72.py (facts.py repeats its constants,
comments and asserts and checks every string put on screen; script.json fact_notes has the mapping line by line).

One drafting sheet, one camera, two columns the camera zig-zags through (top left -> top right -> bottom left ->
bottom right -> the whole sheet):

    A  HOOK (frame 0)                           B  THE RULERS  "72" dimension line over three bars, each 72 long,
       HOW FAST DOES YOUR MONEY DOUBLE?            chopped into blocks one rate wide while it is said:
       72 ÷ 7 ≈ 10  (leader notes)                 4% -> 18 blocks   7% -> 10 + a sliver   10% -> 7 + a sliver
       one block -> two blocks  ($1,000 x2)        RULE (orange) beside EXACT (white): 18 ≈ 17.7 ...
       stamp RULE OF 72                            stamp VERY CLOSE
    C  THE STACKS  $1,000 at 10% a year:        D  PRICES  a fourth bar in red: 72 ÷ 3 -> 24 blocks,
       a curve draws on and the pile doubles        a price tag x2
       1 -> 2 -> 4 -> 8 -> 16 blocks on the words,
       then 17.45 blocks = $17,449 at year 30

The look is blueprint (deep blue grid, white line work) with ONE accent, a drafting orange, for the rule and its
answers; green is money (the blocks), red is prices (inflation). 080 used blueprint with gold and a tower; L020 with
green on a 16:9 plan.

World units are 4K px at zoom 1; a vertical frame at zoom z shows 3840/z x 6827/z. kit.Cam keeps every hero in the top
70 % / left 88 % of the frame; kit.CaptionBand keeps the caption band clean. Every time comes from the voice
(kit.Timing: heard word times). Figures land with Land(): a number that is either "?" or its real value, never a
rolling in-between figure. Items written here (reusable): Eq (a row of big type whose parts flash on their words),
Dim (a drafting dimension line), Guide (a dashed construction line), Ruler (a bar N units long chopped into blocks
one step wide, ticking in on cue), Pile (a column of money blocks that doubles), Curve (a growth curve drawn on along
a time map), PriceTag. Veil is copied from 080.
"""
import math
import pathlib
import sys

import skia

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "_kit"))    # films/_kit
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))                  # facts.py
import kit                                                                       # noqa: E402
import facts as F                                                                # noqa: E402
from kit import GREEN, NAVY, RED, Cam, CaptionBand, Num, Tag, Timing, Txt, end_card, fit, put  # noqa: E402
from engine import (Film, Item, PenMark, Stamp, clamp, draw_text, ease_in_out, ease_out_back,  # noqa: E402
                    ease_out_cubic, paint, partial_path, ramp, text_width, tile_image)

# ------------------------------------------------------------------ the look
LOOK = "blueprint"
ORANGE = (255, 146, 52)           # the one accent: the rule of 72 and its answers
ORANGE_DK = (120, 56, 10)         # orange ink on light orange
GREEN_LT = (170, 244, 200)
GREEN_DK = (16, 96, 54)
RED_LT = (255, 190, 182)
WHITE = (244, 246, 250)

# ------------------------------------------------------------------ the board
XL, XR = -2250, 2250              # column centres
CW = 3400                         # column width
X0, RW = XR - 1650, 3300          # the rulers: left end and length (72 units)
R0, RP = -6300, 2050              # first ruler row top, row pitch
R3 = 1850                         # the prices row top
BASE, BLK = 3300, 180             # the stacks: baseline and block height
PW = 500                          # pile width


def lerp(a, b, u):
    return tuple(int(x + (y - x) * u) for x, y in zip(a, b))


def env(t, pulses, up=0.07, down=0.55):
    """0..1 flash envelope: quick rise at each pulse time, slow decay."""
    e = 0.0
    for tp in pulses:
        if t >= tp:
            e = max(e, ramp(t, tp, up) * (1 - ramp(t, tp + up, down)))
    return e


def Land(x, y, size, value, t, **k):
    """A figure that lands at once on its word: no roll (start = value), so no frame ever shows a passing number."""
    return Num(x, y, size, value, t, dur=0.01, start=value, **k)


# ------------------------------------------------------------------ items
class Veil(Item):
    """(from 080) Lets an old cluster sink back into the board: the board's own texture drawn over a world rectangle
    (same world-anchored tiles, so the grid carries on unbroken; no dark patch). t_out lifts it."""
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


class Eq(Item):
    """One row of big type made of parts, centred on x, sharing the baseline y. Each part: dict(text, size, rgb,
    pulses=[t, ...], t_in=None, dy=0). A part flashes (pop + glow) at each pulse time; one with a later t_in rises in."""
    z = 70

    def __init__(self, x, y, parts, gap=120, t_in=-1.0, t_out=None, st=None, track=0.03):
        super().__init__(t_in, t_out, None, False)
        self.x, self.y, self.parts, self.gap, self.st, self.track = x, y, parts, gap, st, track
        self._lay = None

    def layout(self, res):
        if self._lay is None:
            ws = [text_width(res, p["text"], p["size"], "cond", self.track) for p in self.parts]
            tot = sum(ws) + self.gap * (len(ws) - 1)
            x, out = self.x - tot / 2, []
            for w in ws:
                out.append((x, w)); x += w + self.gap
            self._lay = out
        return self._lay

    def cx(self, res, i):
        x, w = self.layout(res)[i]
        return x + w / 2

    def width(self, res):
        lay = self.layout(res)
        return lay[-1][0] + lay[-1][1] - lay[0][0]

    def bounds(self, res):
        lay = self.layout(res); s = max(p["size"] for p in self.parts)
        return skia.Rect.MakeLTRB(lay[0][0] - 400, self.y - s * 1.3, lay[-1][0] + lay[-1][1] + 400, self.y + s * 0.5)

    def draw(self, c, res, t):
        a0 = self.fade(t)
        for (x, w), p in zip(self.layout(res), self.parts):
            ti = p.get("t_in", self.t_in)
            a = ramp(t, ti, 0.25) * a0
            if a <= 0:
                continue
            size, rgb = p["size"], p["rgb"]
            y = self.y - p.get("dy", 0) + (1 - ease_out_cubic(ramp(t, ti, 0.35))) * size * 0.2
            e = env(t, p.get("pulses", ()))
            cx, cy = x + w / 2, y - size * 0.35
            if e > 0:                                        # soft glow patch behind the part
                c.drawRoundRect(skia.Rect.MakeLTRB(x - size * 0.12, y - size * 0.78, x + w + size * 0.12, y + size * 0.06),
                                size * 0.2, size * 0.2, paint(rgb, 0.32 * e * a, blur=size * 0.22))
            s = 1 + 0.11 * e
            c.save(); c.translate(cx, cy); c.scale(s, s); c.translate(-cx, -cy)
            put(c, res, p["text"], cx, y, size, lerp(rgb, WHITE, 0.35 * e), a, "cond", self.track, "center", None, True)
            c.restore()


class Leader(Item):
    """A drafting leader: a thin line from a part of the type down to its note, with a dot at the top. Draws on."""
    z = 30

    def __init__(self, x, y0, y1, t_in, rgb, width=10, dot=26):
        super().__init__(t_in, None, None, False)
        self.x, self.y0, self.y1, self.rgb, self.wd, self.dot = x, y0, y1, rgb, width, dot

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 100, self.y0 - 100, self.x + 100, self.y1 + 100)

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, 0.35)); a = self.fade(t) * ramp(t, self.t_in, 0.15)
        if a <= 0:
            return
        c.drawCircle(self.x, self.y0, self.dot, paint(self.rgb, 0.9 * a))
        c.drawLine(self.x, self.y0, self.x, self.y0 + (self.y1 - self.y0) * u, paint(self.rgb, 0.8 * a, stroke=self.wd))


class Dim(Item):
    """A drafting dimension line from x0 to x1 at y: end ticks, arrowheads and the label in a gap in the middle.
    Draws out from the middle at t_in; the label flashes at each pulse."""
    z = 30

    def __init__(self, x0, x1, y, label, size, t_in, rgb, line_rgb, pulses=(), tick=170, width=14, dur=0.55):
        super().__init__(t_in, None, None, True)
        self.x0, self.x1, self.y, self.label, self.size, self.rgb, self.lrgb = x0, x1, y, label, size, rgb, line_rgb
        self.pulses, self.tick, self.wd, self.dur = list(pulses), tick, width, dur

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, self.y - self.size * 1.2, self.x1 + 200, self.y + self.size)

    def cues(self):
        return [("slide", self.t_in, 0.4, {})]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.2)
        if a <= 0:
            return
        u = ease_out_cubic(ramp(t, self.t_in, self.dur))
        mid = (self.x0 + self.x1) / 2
        lw = text_width(res, self.label, self.size, "cond", 0.03)
        g = lw / 2 + self.size * 0.3
        lp = paint(self.lrgb, 0.9 * a, stroke=self.wd)
        la = mid - g - (mid - g - self.x0) * u
        rb = mid + g + (self.x1 - mid - g) * u
        c.drawLine(mid - g, self.y, la, self.y, lp)
        c.drawLine(mid + g, self.y, rb, self.y, lp)
        if u > 0.9:
            k = ramp(u, 0.9, 0.1) * a
            hp = paint(self.lrgb, 0.9 * k, stroke=self.wd)
            for xe, sg in ((self.x0, 1), (self.x1, -1)):
                c.drawLine(xe, self.y - self.tick / 2, xe, self.y + self.tick / 2, hp)
                c.drawLine(xe, self.y, xe + sg * 90, self.y - 45, hp)
                c.drawLine(xe, self.y, xe + sg * 90, self.y + 45, hp)
        e = env(t, self.pulses)
        s = 1 + 0.12 * e
        cy = self.y
        if e > 0:
            c.drawRoundRect(skia.Rect.MakeLTRB(mid - lw / 2 - 60, cy - self.size * 0.5, mid + lw / 2 + 60, cy + self.size * 0.5),
                            60, 60, paint(self.rgb, 0.3 * e * a, blur=self.size * 0.2))
        c.save(); c.translate(mid, cy); c.scale(s, s); c.translate(-mid, -cy)
        put(c, res, self.label, mid, self.y + self.size * 0.35, self.size, self.rgb, a * ramp(t, self.t_in + 0.1, 0.25), "cond", 0.03, "center")
        c.restore()


class Guide(Item):
    """A dashed construction line (vertical or any), drawn on at t_in."""
    z = 5

    def __init__(self, x0, y0, x1, y1, t_in, rgb, width=8, alpha=0.4, dash=(60, 50), t_out=None, dur=0.7):
        super().__init__(t_in, t_out, None, False)
        self.p, self.rgb, self.wd, self.alpha, self.dash, self.dur = (x0, y0, x1, y1), rgb, width, alpha, dash, dur

    def bounds(self, res):
        x0, y0, x1, y1 = self.p
        return skia.Rect.MakeLTRB(min(x0, x1) - 50, min(y0, y1) - 50, max(x0, x1) + 50, max(y0, y1) + 50)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.2) * self.alpha
        if a <= 0:
            return
        u = ease_out_cubic(ramp(t, self.t_in, self.dur))
        x0, y0, x1, y1 = self.p
        p = paint(self.rgb, a, stroke=self.wd)
        p.setPathEffect(skia.DashPathEffect.Make(list(self.dash), 0))
        c.drawLine(x0, y0, x0 + (x1 - x0) * u, y0 + (y1 - y0) * u, p)


class Ruler(Item):
    """A bar `units` long (drawn w world px wide) chopped into blocks `step` units wide: 72 ÷ step blocks. The empty
    bar wipes in at t_in; the blocks pop in left to right from t0 (first) to t1 (last full block), each carrying its
    step number and a tick; the remainder (a sliver) follows at t1 + 0.14. blocks() = (full, sliver fraction)."""
    z = 22

    def __init__(self, x0, y, w, h, step, t_in, t0, t1, rgb, st, units=72, num_rgb=NAVY, t_out=None, sfx=True, gap=12):
        super().__init__(t_in, t_out, None, sfx)
        self.x0, self.y, self.w, self.h, self.step, self.t0, self.t1 = x0, y, w, h, step, t0, t1
        self.rgb, self.st, self.units, self.num_rgb, self.gap = rgb, st, units, num_rgb, gap
        self.n = units / step
        self.full = int(math.floor(self.n + 1e-9))
        self.frac = self.n - self.full
        self.bw = w * step / units

    def block_t(self, i):
        return self.t0 + (self.t1 - self.t0) * (i / max(1, self.full - 1))

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, self.y - 200, self.x0 + self.w + 200, self.y + self.h + 200)

    def cues(self):
        out = [("tick", self.block_t(i), 0.32, {}) for i in range(self.full)]
        if self.frac > 1e-6:
            out.append(("tick", self.t1 + 0.14, 0.22, {}))
        return out

    def _block(self, c, res, t, x, w, ti, alpha, label):
        ub = ramp(t, ti, 0.1)
        if ub <= 0:
            return
        pop = ease_out_back(ramp(t, ti, 0.24), 2.2)
        g = self.gap
        r = skia.Rect.MakeLTRB(x + g, self.y + g, x + w - g, self.y + self.h - g)
        cy = r.centerY()
        sy = 0.55 + 0.45 * pop
        c.save(); c.translate(0, cy); c.scale(1, sy); c.translate(0, -cy)
        a = ub * alpha * self.fade(t)
        g0 = skia.GradientShader.MakeLinear([skia.Point(0, r.top()), skia.Point(0, r.bottom())],
                                            [skia.Color(*lerp(self.rgb, WHITE, 0.18), int(255 * a)), skia.Color(*kit.shade_of(self.rgb, 0.78), int(255 * a))])
        bp = skia.Paint(AntiAlias=True); bp.setShader(g0)
        rr = min(26, r.width() / 3)
        c.drawRoundRect(r, rr, rr, bp)
        fl = 1 - ramp(t, ti, 0.3)
        if fl > 0:
            c.drawRoundRect(r, rr, rr, paint(WHITE, 0.55 * fl * a))
        if label:
            size = min(r.width() * 0.62, self.h * 0.56)
            draw_text(c, res, label, r.centerX(), cy + size * 0.35, size, "cond", self.num_rgb, a, 0.0, "center")
        c.restore()

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.2)
        if a <= 0:
            return
        st = self.st
        u = ease_out_cubic(ramp(t, self.t_in, 0.45))
        well = skia.Rect.MakeXYWH(self.x0, self.y, self.w, self.h)
        c.save(); c.clipRect(skia.Rect.MakeXYWH(self.x0 - 40, self.y - 40, self.w * u + 80, self.h + 80))
        c.drawRoundRect(well, 30, 30, paint(st.panel, 0.88 * a))
        op = paint(st.mute, 0.85 * a, stroke=12)
        op.setPathEffect(skia.DashPathEffect.Make([70, 45], 0))
        c.drawRoundRect(well, 30, 30, op)
        c.restore()
        for i in range(self.full):
            self._block(c, res, t, self.x0 + i * self.bw, self.bw, self.block_t(i), 1.0, f"{self.step:g}")
        if self.frac > 1e-6:
            self._block(c, res, t, self.x0 + self.full * self.bw, self.bw * self.frac, self.t1 + 0.14, 0.6, None)
        # the cut front: a bright edge that runs with the last block
        if self.t0 <= t <= self.t1 + 0.3:
            k = clamp((t - self.t0) / max(0.01, self.t1 - self.t0))
            xf = self.x0 + self.bw * (k * (self.full - 1) + 1)
            c.drawRect(skia.Rect.MakeLTRB(xf - 14, self.y - 40, xf + 14, self.y + self.h + 40),
                       paint(WHITE, 0.7 * a * (1 - ramp(t, self.t1 + 0.05, 0.25)), blur=10))


class Pile(Item):
    """A column of money blocks standing on base (centre x, width w, block height bh). keys = [(t, n, mode)]: at t the
    pile grows to n blocks (n may end in a fraction: a part block on top). mode "fade": the new blocks appear in place;
    "drop": they drop in from above and land at t. Blocks are plain drawn money blocks (band + $), not real notes."""
    z = 24

    def __init__(self, x, base, w, bh, keys, rgb=GREEN, t_out=None, sfx=True, gap=12, drop=520):
        super().__init__(keys[0][0], t_out, None, sfx)
        self.x, self.base, self.w, self.bh, self.keys, self.rgb, self.gap, self.drop = x, base, w, bh, keys, rgb, gap, drop
        self.blocks, have = [], 0.0                  # (index, t, mode, fraction)
        for (tk, nk, mode) in keys:
            j = int(math.floor(have + 1e-9))
            while j < nk - 1e-9:
                self.blocks.append((j, tk, mode, min(1.0, nk - j)))
                j += 1
            have = nk
        self.n = have

    def top(self, n=None):
        return self.base - (self.n if n is None else n) * self.bh

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w / 2 - 100, self.top() - self.drop - 200, self.x + self.w / 2 + 100, self.base + 100)

    def cues(self):
        return [("pop", tk, 0.5, {}) for (tk, nk, mode) in self.keys if mode == "drop" and tk > 0]

    def draw(self, c, res, t):
        a0 = self.fade(t)
        if a0 <= 0:
            return
        x0, w, bh, g = self.x - self.w / 2, self.w, self.bh, self.gap
        for (j, tj, mode, f) in self.blocks:
            if mode == "drop":
                u = ease_out_cubic(ramp(t, tj - 0.2, 0.2)); a = ramp(t, tj - 0.2, 0.08) * a0
                dy = -(1 - u) * self.drop
            else:
                u = ramp(t, tj, 0.16); a = u * a0; dy = 0.0
            if a <= 0:
                continue
            y1 = self.base - j * bh + dy
            y0 = y1 - bh * f
            r = skia.Rect.MakeLTRB(x0 + g, y0 + g, x0 + w - g, y1 - g)
            part = f < 0.999
            base_rgb = lerp(self.rgb, WHITE, 0.25) if part else self.rgb
            g0 = skia.GradientShader.MakeLinear([skia.Point(0, r.top()), skia.Point(0, r.bottom())],
                                                [skia.Color(*lerp(base_rgb, WHITE, 0.2), int(255 * a)), skia.Color(*kit.shade_of(base_rgb, 0.72), int(255 * a))])
            bp = skia.Paint(AntiAlias=True); bp.setShader(g0)
            c.drawRoundRect(r, 22, 22, bp)
            if r.height() > bh * 0.45:                    # the paper band and its $ sign
                bw = w * 0.2
                band = skia.Rect.MakeLTRB(self.x - bw / 2, r.top(), self.x + bw / 2, r.bottom())
                c.drawRect(band, paint(GREEN_LT, 0.92 * a))
                ds = min(bh * 0.62, r.height() * 0.8)
                draw_text(c, res, "$", self.x, r.centerY() + ds * 0.35, ds, "cond", GREEN_DK, a, 0.0, "center")
            if mode == "drop":
                fl = 1 - ramp(t, tj, 0.3)
                if fl > 0 and t >= tj:
                    c.drawRoundRect(r, 22, 22, paint(WHITE, 0.5 * fl * a))


class Curve(Item):
    """A growth curve y = f(year) drawn on along a time map: prog = [(t, year), ...] (piecewise linear). pts(year)
    gives the world point. A bright dot rides the tip."""
    z = 27

    def __init__(self, pt, y0, y1, prog, rgb, width=24, t_out=None, step=0.1):
        super().__init__(prog[0][0], t_out, None, False)
        self.pt, self.y0, self.y1, self.prog, self.rgb, self.wd = pt, y0, y1, prog, rgb, width
        n = int(round((y1 - y0) / step))
        self.ys = [y0 + (y1 - y0) * i / n for i in range(n + 1)]
        xs = [pt(v) for v in self.ys]
        self.box = skia.Rect.MakeLTRB(min(p[0] for p in xs) - 200, min(p[1] for p in xs) - 200,
                                      max(p[0] for p in xs) + 200, max(p[1] for p in xs) + 200)

    def year(self, t):
        pr = self.prog
        if t <= pr[0][0]:
            return pr[0][1]
        for (ta, ya), (tb, yb) in zip(pr, pr[1:]):
            if t <= tb:
                return ya + (yb - ya) * ease_in_out(clamp((t - ta) / max(1e-6, tb - ta))) if tb > ta else yb
        return pr[-1][1]

    def bounds(self, res):
        return self.box

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.15)
        if a <= 0:
            return
        yr = self.year(t)
        path = skia.Path()
        pts = [self.pt(v) for v in self.ys if v <= yr] + [self.pt(yr)]
        path.moveTo(*pts[0])
        for p in pts[1:]:
            path.lineTo(*p)
        c.drawPath(path, paint(self.rgb, 0.35 * a, stroke=self.wd * 3, blur=30))
        lp = paint(self.rgb, a, stroke=self.wd); lp.setStrokeCap(skia.Paint.kRound_Cap); lp.setStrokeJoin(skia.Paint.kRound_Join)
        c.drawPath(path, lp)
        tx, ty = pts[-1]
        c.drawCircle(tx, ty, self.wd * 2.2, paint(self.rgb, 0.4 * a, blur=20))
        c.drawCircle(tx, ty, self.wd * 1.3, paint(WHITE, a))


class PriceTag(Item):
    """A plain drawn price tag (no price): a pointed card with a hole, a string and the word on it. Pops in."""
    z = 40

    def __init__(self, x, y, w, h, t_in, text, rgb, ink, rot=-6.0, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.w, self.h, self.text, self.rgb, self.ink, self.rot = x, y, w, h, text, rgb, ink, rot

    def bounds(self, res):
        r = max(self.w, self.h)
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def cues(self):
        return [("pop", self.t_in, 0.5, {})]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.12)
        if a <= 0:
            return
        s = ease_out_back(ramp(t, self.t_in, 0.3), 1.8)
        w, h = self.w, self.h
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot); c.scale(0.6 + 0.4 * s, 0.6 + 0.4 * s)
        p = skia.Path()
        n = h * 0.42
        p.moveTo(-w / 2, 0); p.lineTo(-w / 2 + n, -h / 2); p.lineTo(w / 2, -h / 2); p.lineTo(w / 2, h / 2); p.lineTo(-w / 2 + n, h / 2); p.close()
        c.save(); c.translate(16, 28); c.drawPath(p, paint((0, 0, 0), 0.35 * a, blur=26)); c.restore()
        c.drawPath(p, paint(self.rgb, a))
        c.drawPath(p, paint(WHITE, 0.5 * a, stroke=10))
        hx = -w / 2 + n * 0.75
        c.drawCircle(hx, 0, h * 0.09, paint((8, 24, 52), a))
        sp = paint(WHITE, 0.75 * a, stroke=9)
        path = skia.Path(); path.moveTo(hx, 0); path.cubicTo(hx - h * 0.4, -h * 0.5, hx - h * 0.9, -h * 0.1, hx - h * 0.85, -h * 0.75)
        c.drawPath(path, sp)
        size = min(h * 0.46, (w - n * 1.1) / max(1, len(self.text)) * 2.0)
        draw_text(c, res, self.text, n * 0.45, size * 0.35, size, "cond", self.ink, a, 0.06, "center")
        c.restore()


# ------------------------------------------------------------------ the film
def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    film = Film(dur, fps=30, look=LOOK)
    S = kit.use_look(LOOK)
    kit._cur.update(accent=ORANGE)                 # the film's one accent (kit items default to it)
    S.accent = ORANGE
    film.look["grain"] = 0.016
    film.fade_in, film.fade_out = 0.0, 0.25
    film.room_tone = [[0, dur]]
    add, cue = film.add, film.cue
    cam = Cam(film, "short")
    res = doc.res()
    add(CaptionBand(film))
    FH = kit.FORMATS["short"]["fh"]

    def tw(text, size, track=0.03):
        return text_width(res, text, size, "cond", track)

    def ctop(t, xc, ytop, zoom, rot=0.0, strength=0.36, light_y=None):
        """Camera key with the frame's TOP edge at world y = ytop (placed in a gap between clusters, so nothing is
        cut by the edge) and xc in the middle of the safe width; the light sits on the safe box's centre."""
        ly = light_y if light_y is not None else ytop + 0.35 * FH / zoom
        return cam(t, xc, ytop, zoom, rot, at=0.0, ax=0.44, light=(xc, ly), radius=0.5 * FH / zoom, strength=strength)

    t_back = L(15) + 0.15                          # every veil lifts here, for the final pull-back

    # ============================================================ A  HOOK (left, top; frame 0): lines 1-3
    HT = -7450
    qlines = ["HOW FAST DOES", "YOUR MONEY", "DOUBLE?"]
    qs = min(fit(res, ln, CW, "cond", 0.04, cap=660) for ln in qlines)
    cur = HT
    for i, ln in enumerate(qlines):
        cur += qs * (0.8 if i == 0 else 0.98)
        add(Txt(ln, XL, cur, qs, -2.0, rgb=ORANGE if i == len(qlines) - 1 else S.ink, track=0.04))
    q_bottom = cur
    add(PenMark("underline", XL, cur + qs * 0.14, tw(qlines[-1], qs, 0.04) * 1.04, qs * 0.05, t_in=0.06, dur=0.5,
                width=max(20, qs * 0.04), seed=2, rgb=ORANGE))
    # the payoff equation: 72 ÷ 7 ≈ 10
    ES = 1000
    parts = lambda es: [dict(text="72", size=es, rgb=ORANGE), dict(text="÷", size=es * 0.74, rgb=S.mute, dy=es * 0.09),  # noqa: E731
                        dict(text="7", size=es, rgb=S.ink), dict(text="≈", size=es * 0.74, rgb=S.mute, dy=es * 0.09),
                        dict(text="10", size=es, rgb=ORANGE)]
    probe = Eq(XL, 0, parts(ES), gap=ES * 0.17)
    ES = ES * min(1.0, CW * 0.97 / probe.width(res))
    y_eq = q_bottom + qs * 0.5 + ES * 0.74
    ps = parts(ES)
    ps[0]["pulses"] = [W(1, "seventy") - 0.02]
    ps[1]["pulses"] = [W(1, "Divide") - 0.02]
    ps[2]["pulses"] = [W(1, "return") - 0.02]
    ps[4]["pulses"] = [W(2, "years") - 0.02, W(2, "double") - 0.02]
    eq = add(Eq(XL, y_eq, ps, gap=ES * 0.17, t_in=-2.0))
    x7, x10 = eq.cx(res, 2), eq.cx(res, 4)
    NS = 225
    y_note = y_eq + 120 + 260 + NS * 0.72
    r10 = x10 + tw("10", ES) / 2                                 # the notes end where the 10 ends (clear of the right 12 %)
    w_yrs, w_pct = tw("YEARS TO DOUBLE", NS, 0.05), tw("7% A YEAR", NS, 0.05)
    x_pct = min(x7, r10 - w_yrs - 140 - w_pct / 2)
    assert x_pct + w_pct / 2 + 100 < r10 - w_yrs
    for xx, xt, txt, al in ((x7, x_pct, "7% A YEAR", "center"), (x10, r10, "YEARS TO DOUBLE", "right")):
        add(Leader(xx, y_eq + 120, y_eq + 330, -2.0, S.mute))
        add(Txt(txt, xt, y_note, NS, -2.0, rgb=S.ink, track=0.05, align=al))
    y_disc = y_note + 330
    add(Txt("EXAMPLE RATE  ·  RETURNS NOT GUARANTEED  ·  NOT FINANCIAL ADVICE", XL, y_disc, 165, -2.0, rgb=S.mute, track=0.06, max_w=CW))
    hook_bottom0 = y_disc + 60
    # line 2: one money block becomes two ($1,000 -> $2,000); the 10 is ringed on "years"
    add(PenMark("ellipse", x10, y_eq - ES * 0.36, tw("10", ES) + 420, ES * 1.12, t_in=W(2, "years") - 0.05, dur=0.45, width=24,
                seed=5, rot=-3, rgb=S.ink))
    HBW, HBH = 720, 240                            # hook blocks: a little bigger than the chart's
    BB = hook_bottom0 + 380 + 2 * HBH + 120        # baseline of the two hook piles
    bx1, bx2 = XL - 1260, XL - 120
    t_one = L(2) + 0.1
    t_dbl = W(2, "double") - 0.02
    add(Pile(bx1, BB, HBW, HBH, [(t_one, 1, "fade")]))
    add(Pile(bx2, BB, HBW, HBH, [(t_dbl - 0.3, 1, "fade"), (t_dbl, 2, "drop")]))
    add(PenMark("arrow", (bx1 + bx2) / 2, BB - HBH * 0.55, 330, 110, t_in=W(2, "takes") - 0.1, dur=0.3, width=24, seed=3, rgb=S.ink))
    add(Txt("×2", (bx1 + bx2) / 2, BB - HBH * 0.55 - 190, 250, t_dbl, rgb=ORANGE))
    add(Txt("$1,000", bx1, BB + 320, 260, t_one + 0.05, rgb=S.ink))
    add(Txt("$2,000", bx2, BB + 320, 260, t_dbl, rgb=GREEN_LT))
    # line 3: the name, stamped (shown, not said)
    t_name = W(3, "name") - 0.05
    add(Stamp("RULE OF 72", XL + 1010, BB - 260, size=330, rot=-7, t_in=t_name, rgb=ORANGE))
    cue("boom", t_name, 0.35)
    hook_bottom = BB + 400
    # camera: the question + equation fill the safe box at frame 0; then the whole hook, blocks and stamp, under it
    hb0 = hook_bottom0 - HT
    cam.block(0.0, XL, (HT + hook_bottom0) / 2, CW, hb0, rot=-0.5, strength=0.3, margin=0.9)
    cam.block(W(1, "return") + 0.2, XL, (HT + hook_bottom0) / 2 + 40, CW, hb0, rot=-0.3, strength=0.32, margin=0.93)
    hb1 = hook_bottom - HT + 150
    zh = cam.block(L(2) + 0.5, XL, (HT + hook_bottom) / 2, CW + 150, hb1, rot=0.0, strength=0.3, margin=0.93)
    cam.block(W(2, "double") + 0.3, XL, (HT + hook_bottom) / 2 + 10, CW + 150, hb1, rot=0.2, strength=0.3, zoom=zh * 1.01)
    cam.block(E(3) + 0.1, XL + 30, (HT + hook_bottom) / 2 + 25, CW + 150, hb1, rot=0.35, strength=0.34, zoom=zh * 1.025)
    cam.block(L(4) - 0.12, XL + 40, (HT + hook_bottom) / 2 + 30, CW + 150, hb1, rot=0.4, strength=0.34, zoom=zh * 1.03)
    add(Veil(film, XL - 1900, HT - 200, XL + 1900, hook_bottom + 200, L(4) + 0.35, t_back, strength=0.95))

    # ============================================================ B  THE RULERS (right, top): lines 4-9
    rows = [dict(r=4, t_lab=W(4, "four") - 0.1, t_div=W(4, "seventy") - 0.05, t0=W(4, "divided"), t_ans=W(4, "eighteen"),
                 label="AT 4% A YEAR"),
            dict(r=7, t_lab=L(5) - 0.05, t_div=W(5, "seven") + 0.05, t0=W(5, "seven") + 0.25, t_ans=W(5, "ten"),
                 label="AT 7% A YEAR"),
            dict(r=10, t_lab=L(6) - 0.05, t_div=W(6, "ten") + 0.05, t0=W(6, "ten") + 0.25, t_ans=W(6, "seven"),
                 label="AT 10% A YEAR")]
    t_hdr = L(4) - 0.3
    HDR = R0 - 1300                                # top of the header tag
    add(Tag("EXAMPLE RATES", X0, HDR, 250, t_hdr, rgb=ORANGE, align="left"))
    add(Txt("YEARLY COMPOUNDING  ·  RETURNS NOT GUARANTEED", X0, R0 - 760, 175, t_hdr + 0.1, rgb=S.mute, align="left", track=0.06, max_w=RW))
    add(Dim(X0, X0 + RW, R0 - 400, "72", 400, t_hdr + 0.05, ORANGE, S.ink, pulses=[W(4, "seventy") - 0.02]))
    BAR_H = 340
    NB = 1700                                      # number baseline, from the row top
    NS_R, NS_E = 820, 660
    g_end = R0 + 2 * RP + 420 + BAR_H + 120
    add(Guide(X0, R0 - 400, X0, g_end, t_hdr + 0.2, S.ink, alpha=0.35))
    add(Guide(X0 + RW, R0 - 400, X0 + RW, g_end, t_hdr + 0.2, S.ink, alpha=0.35))
    t_acc = W(7, "accurate") - 0.15
    exact_t = [W(8, "seventeen") - 0.02, W(8, "ten") - 0.02, W(8, "seven", 2) - 0.02]
    t_close = W(9, "Very") - 0.02
    for i, rw in enumerate(rows):
        ry = R0 + i * RP
        r = rw["r"]
        add(Txt(rw["label"], X0, ry + 290, 300, rw["t_lab"], align="left", track=0.04))
        add(Txt(f"72 ÷ {r}", X0 + RW, ry + 300, 330, rw["t_div"], rgb=ORANGE, align="right"))
        add(Ruler(X0, ry + 420, RW, BAR_H, r, rw["t_lab"] + 0.1, rw["t0"], rw["t_ans"] - 0.06, ORANGE, S))
        val, dec = F.rule[r], (0 if r == 4 else 1)
        assert f"{val:.{dec}f}" == F.RULE_TXT[r]
        nx = X0 + 20
        add(Land(nx, ry + NB, NS_R, val, rw["t_ans"] - 0.02, decimals=dec, rgb=ORANGE, align="left", hit=0.35))
        w_num = tw(F.RULE_TXT[r], NS_R)
        add(Txt("YEARS", nx + w_num + 70, ry + NB, 250, rw["t_ans"] + 0.05, align="left", track=0.05))
        rule_end = nx + w_num + 70 + tw("YEARS", 250, 0.05)
        ex_x = X0 + RW - 20
        ex_w = tw(F.EXACT_TXT[r], NS_E)
        assert f"{F.exact[r]:.1f}" == F.EXACT_TXT[r]
        add(Land(ex_x, ry + NB, NS_E, F.exact[r], exact_t[i], decimals=1, rgb=S.ink, align="right", spin_from=t_acc + 0.08 * i, hit=0.25))
        add(Txt("RULE", nx, ry + NB - NS_R * 0.72 - 70, 190, t_acc - 0.1 + 0.08 * i, rgb=ORANGE, align="left", track=0.12))
        add(Txt("EXACT", ex_x, ry + NB - NS_R * 0.72 - 70, 190, t_acc + 0.08 * i, rgb=S.mute, align="right", track=0.12))
        mid = (rule_end + ex_x - ex_w) / 2
        add(Txt("≈", mid, ry + NB - NS_E * 0.12, 520, t_close + 0.06 * i, rgb=GREEN))
        assert (ex_x - ex_w) - rule_end > 300, f"row {r}: no room for the ≈ sign"
    R2 = R0 + 2 * RP
    stamp_y = R2 + NB + 470
    add(Stamp("VERY CLOSE", XR, stamp_y, size=330, rot=-5, t_in=W(9, "close") - 0.05, rgb=GREEN))
    note_y = stamp_y + 540
    add(Txt("UNDER 4 MONTHS APART AT ALL THREE RATES", XR, note_y, 200, W(9, "close") + 0.25, rgb=S.ink, track=0.06, max_w=RW))
    rul_bottom = note_y + 60
    cue("riser", L(7) - 0.9, 0.35, dur=0.85)
    # camera: header + row 1; then rows 1-2 and rows 2-3 with the frame's top edge in the gaps between rows;
    # pull back over all three for "accurate?"; tilt down to the stamp for "very close"; hold, then whip
    zr = cam.fit(RW + 100, 1000, 0.95)                          # width-limited zoom for a row
    r1_h = R0 + NB + 80 - (HDR - 60)
    cam.block(L(4) + 0.3, XR, (HDR - 60 + R0 + NB + 80) / 2, RW + 100, r1_h, rot=0.3, strength=0.36, zoom=zr)
    cam.block(W(4, "eighteen") + 0.3, XR, (HDR - 60 + R0 + NB + 80) / 2 + 60, RW + 100, r1_h, rot=0.1, strength=0.36, zoom=zr * 1.01)
    gap0 = R0 - 90                                               # between the 72 dimension line and row 1's label
    gap1 = R0 + NB + (RP - NB) / 2 + 20                          # between row 1's numbers and row 2's label
    ctop(L(5) + 0.25, XR, gap0, zr, -0.2)
    ctop(E(5) + 0.15, XR, gap0 + 30, zr * 1.01, -0.1)
    ctop(L(6) + 0.25, XR, gap1, zr, 0.2)
    ctop(E(6) + 0.2, XR, gap1 + 30, zr * 1.01, 0.3)
    allh = R2 + NB + 80 - (HDR - 80)
    za = cam.block(L(7) + 0.35, XR, (HDR - 80 + R2 + NB + 80) / 2, RW + 300, allh, rot=-0.2, strength=0.25, margin=0.95)
    cam.block(W(8, "seven", 2) + 0.2, XR, (HDR - 80 + R2 + NB + 80) / 2 + 40, RW + 300, allh, rot=0.0, strength=0.25, zoom=za * 1.02)
    z9 = cam.fit(RW + 300, rul_bottom + 100 - gap0, 0.97)
    ctop(W(9, "Very") + 0.25, XR, gap0, z9, 0.2, strength=0.25)
    ctop(L(10) - 0.12, XR, gap0 + 20, z9 * 1.01, 0.25, strength=0.25)
    add(Veil(film, X0 - 250, HDR - 200, X0 + RW + 250, rul_bottom + 150, L(10) + 0.4, t_back, strength=0.96))

    # ============================================================ C  THE STACKS (left, bottom): lines 10-12
    SH = -1150                                      # top of the cluster (the tag)
    t_st = L(10) - 0.25
    add(Tag("$1,000 AT 10% A YEAR", XL, SH, 260, t_st, rgb=GREEN, text_rgb=NAVY))
    lg_w = 300 + 60 + tw("1 BLOCK = $1,000", 220, 0.05)       # the legend sits in the empty corner above the low piles
    lg_x, lg_y = XL - 400 - lg_w / 2, BASE - 1900
    add(Pile(lg_x + 150, lg_y - 10, 300, 100, [(t_st + 0.15, 1, "fade")], sfx=False))
    add(Txt("1 BLOCK = $1,000", lg_x + 360, lg_y, 220, t_st + 0.15, align="left", track=0.05))
    legend_bottom = SH + 260 * 1.25 + 20                          # what is above the push-in frame: the tag
    span = CW - PW
    xcol = lambda yr: XL - CW / 2 + PW / 2 + span * yr / 30.0          # noqa: E731
    pt = lambda yr: (xcol(min(yr, 30)), BASE - (F.P * 1.10 ** yr / F.P) * BLK)   # noqa: E731
    add(Guide(XL - CW / 2 - 60, BASE, XL + CW / 2 + 60, BASE, t_st + 0.1, S.ink, width=14, alpha=0.8, dash=(10000, 1), dur=0.6))
    w_doub = [W(11, "doubles"), W(11, "about"), W(11, "four"), W(11, "times")]
    t_over, t_17 = W(12, "over"), W(12, "seventeen")
    t_30 = W(11, "thirty")
    add(Pile(xcol(0), BASE, PW, BLK, [(t_st + 0.2, 1, "fade")]))
    for k in range(1, 5):
        tk = w_doub[k - 1] - 0.02
        x = xcol(F.T_DOUBLE[k]) if k < 4 else xcol(30)
        keys = [(tk - 0.16, F.STACK[k - 1], "fade"), (tk, F.STACK[k], "drop")]
        if k == 4:
            keys.append((t_17 - 0.05, F.END_10 / F.P, "drop"))
        add(Pile(x, BASE, PW, BLK, keys))
        add(Txt("×2", x, BASE + 300, 250, tk, rgb=ORANGE))
    add(Txt("$1,000", xcol(0), BASE + 300, 230, t_st + 0.2, rgb=S.ink))
    add(Txt("START", xcol(0), BASE + 600, 200, t_st + 0.3, rgb=S.mute, track=0.08))
    add(Txt("YEAR 30", xcol(30), BASE + 600, 200, t_30 - 0.02, rgb=S.ink, track=0.08))
    add(Txt("DOUBLES ABOUT EVERY 7.2 YEARS  (72 ÷ 10)", XL, BASE + 930, 210, t_30 + 0.3, rgb=ORANGE, track=0.05, max_w=CW))
    # the disclaimer as a drafting note in the empty top-left corner of the chart (above the low piles and the curve)
    nx0, ny0 = XL - CW / 2 + 140, lg_y - 1250
    for j, ln in enumerate(["ILLUSTRATION", "COMPOUNDED YEARLY", "RETURNS NOT GUARANTEED", "NOT FINANCIAL ADVICE"]):
        add(Txt(ln, nx0, ny0 + j * 230, 175, t_st + 0.25 + 0.05 * j, rgb=S.mute, align="left", track=0.07))
    add(Guide(nx0 - 80, ny0 - 160, nx0 - 80, ny0 + 3 * 230 + 30, t_st + 0.2, S.mute, width=10, alpha=0.7, dash=(10000, 1), dur=0.4))
    assert pt(F.T_DOUBLE[2])[1] > ny0 + 3 * 230 + 300                  # the note sits well above the curve
    st_bottom = BASE + 990
    # the growth curve through every pile's top: $1,000 x 1.1^year, drawn on in time with the doublings
    prog = [(L(11) - 0.05, 0.0)] + [(w_doub[k] - 0.02, F.T_DOUBLE[k + 1]) for k in range(4)] + \
           [(t_over - 0.05, F.T_DOUBLE[4]), (t_17 - 0.05, 30.0)]
    add(Curve(pt, 0.0, 30.0, prog, WHITE, width=22))
    top4 = BASE - (F.END_10 / F.P) * BLK
    lab_y = top4 - 170
    add(Land(xcol(30) + PW / 2, lab_y, 480, F.END_10, t_17, prefix="$", rgb=GREEN_LT, align="right", hit=0.5))
    add(PenMark("underline", xcol(30) + PW / 2 - tw("$17,449", 480) / 2, lab_y + 60, tw("$17,449", 480) * 1.05, 30,
                t_in=t_17 + 0.25, dur=0.35, width=24, seed=8, rgb=GREEN_LT))
    # camera: the whole chart as the pile doubles; then a push in on the right half, the frame's top edge between
    # the legend and $17,449, the left edge right of the legend
    zs = cam.block(L(10) + 0.3, XL, (SH - 60 + st_bottom) / 2, CW + 120, st_bottom - SH + 120, rot=-0.4, strength=0.3, margin=0.93)
    cam.block(w_doub[0] - 0.1, XL, (SH - 60 + st_bottom) / 2 + 20, CW + 120, st_bottom - SH + 120, rot=-0.2, strength=0.3, zoom=zs * 1.01)
    cam.block(t_30 + 0.25, XL, (SH - 60 + st_bottom) / 2 + 40, CW + 120, st_bottom - SH + 120, rot=0.0, strength=0.3, zoom=zs * 1.02)
    ytop12 = (legend_bottom + (lab_y - 480 * 0.72)) / 2
    z12 = cam.fit(CW + 260, 100, 0.97)                           # the full column width (no label cut at the side)
    assert ytop12 + 0.7 * FH / z12 > BASE + 700, "YEAR 30 must stay above the caption band"
    xc12 = XL + 40
    ctop(L(12) + 0.45, xc12 + 60, ytop12, z12 * 0.98, 0.2, strength=0.36)
    ctop(t_17 + 0.35, xc12, ytop12, z12, 0.3, strength=0.4)
    ctop(E(12) + 0.3, xc12 - 10, ytop12 + 10, z12 * 1.01, 0.35, strength=0.4)
    add(Veil(film, XL - CW / 2 - 200, SH - 200, XL + CW / 2 + 200, st_bottom + 150, L(13) + 0.35, t_back, strength=0.96))

    # ============================================================ D  PRICES (right, bottom): lines 13-14
    t_pr = L(13) - 0.3                              # in place before the whip lands (no empty frame mid-move)
    PT = R3 - 600                                   # top of the PRICES tag
    add(Tag("PRICES", X0, PT, 250, t_pr, rgb=RED, text_rgb=WHITE, align="left"))
    add(Txt("AT 3% INFLATION", X0, R3 + 290, 300, W(14, "three") - 0.08, align="left", track=0.04))
    add(Txt("72 ÷ 3", X0 + RW, R3 + 300, 330, W(14, "inflation") - 0.05, rgb=RED, align="right"))
    t24 = W(14, "twenty") - 0.02
    add(Ruler(X0, R3 + 420, RW, BAR_H, F.INF, t_pr + 0.1, W(14, "inflation") + 0.15, t24 - 0.06, RED, S, num_rgb=WHITE))
    add(Land(X0 + 20, R3 + NB, NS_R, 72 / F.INF, t24, rgb=RED, align="left", hit=0.45))
    y_end = X0 + 20 + tw("24", NS_R) + 70
    add(Txt("YEARS", y_end, R3 + NB, 250, t24 + 0.05, align="left", track=0.05))
    t_dbl2 = W(14, "double") - 0.03
    x2_w = tw("×2", 560)
    add(Txt("×2", X0 + RW - 20, R3 + NB - 20, 560, t_dbl2, rgb=RED, align="right"))
    tag_r = X0 + RW - 20 - x2_w - 220
    add(PriceTag(tag_r - 470, R3 + NB - 260, 940, 420, t_pr + 0.25, "PRICE", RED, WHITE, rot=-8))
    cue("impact", t_dbl2, 0.35)
    add(Txt("EXAMPLE: 3% EVERY YEAR", X0, R3 + NB + 360, 190, t24 + 0.15, rgb=S.mute, align="left", track=0.06))
    pr_bottom = R3 + NB + 420
    zp = cam.block(L(13) + 0.3, XR, (PT - 60 + pr_bottom) / 2, RW + 200, pr_bottom - PT + 160, rot=0.4, strength=0.36, margin=0.95)
    cam.block(t24 + 0.3, XR, (PT - 60 + pr_bottom) / 2 + 40, RW + 200, pr_bottom - PT + 160, rot=0.2, strength=0.36, zoom=zp * 1.02)
    cam.block(L(15) + 0.2, XR, (PT - 60 + pr_bottom) / 2 + 50, RW + 200, pr_bottom - PT + 160, rot=0.15, strength=0.36, zoom=zp * 1.03)

    # ============================================================ E  pull back over the whole sheet; the question returns (loop)
    board = (XL - CW / 2 - 80, HDR - 60, X0 + RW + 120, max(st_bottom, pr_bottom) + 40)
    end_card(film, doc, "HOW FAST DOES YOUR MONEY DOUBLE?", board, t_move=L(15) + 1.1, t_in=W(15, "how") - 0.1,
             sub="72 ÷ RATE  ≈  YEARS TO DOUBLE", light=((board[0] + board[2]) / 2, (board[1] + board[3]) / 2))
    return film
