"""094 DIVIDENDS VS BUYBACKS: WHICH PAYS YOU MORE?  Vertical Short (1080x1920), this film's own CERTIFICATE board
(deep green engraved security paper, make_board.py), GOLD accent (you, your share, the payoff, buybacks) and MINT for
the dividend path (cash paid out). Remake of 050_dividends_buybacks: every number comes from facts.py (the old spec's
constants, source comments and asserts, plus checks of every string shown); script.json fact_notes maps them by line.

One sheet, one camera, a 2 x 3 grid the camera zig-zags through, then the whole sheet:

    A  HOOK (frame 0)                        B  THE COMPANY (an EXAMPLE): $10,000, a ring of 100 slices (shares);
       DIVIDEND OR BUYBACK: WHICH PAYS          one slice turns gold and slides out (YOURS, $100); $100 of spare
       YOU MORE?  path A $99 + $1 -> $100       cash sits in the middle of the ring
                  path B $100     -> $100     /  (mint path)            | (gold path)
    C  PATH A, DIVIDEND: the cash bursts     D  PATH B, BUYBACK: the cash buys one slice, which lifts out and
       into 100 coins, one per slice; yours     leaves (BOUGHT BACK); the ring closes the gap;
       flies out to YOU; $9,900 / 100 = $99;    $9,900 / 99 = $100; YOUR SLICE 1 OF 100 -> 1 OF 99
       $99 + $1 = $100
    E  THE REAL WORLD: stock exchange photo, F  THE DIFFERENCES: taxed when paid / taxed when you sell;
       S&P 500, 12 months to Sept 2025:         a buyback only helps at a fair price (OVERPAY: remaining
       buybacks $1.020T, dividends $664.9B       owners lose)

World units are 4K px at zoom 1; a vertical frame at zoom z shows 3840/z x 6827/z. kit.Cam keeps every hero in the
top 70 % / left 88 % of the frame; kit.CaptionBand keeps the caption band clean. Every time comes from the voice
(kit.Timing: heard word times). Figures land with Land() or as fixed Txt: never a rolling in-between number.

Items written here (reusable): Ring (a company as a ring of N share slices: sweep in, your slice pops out, cash in
the hole, dividend burst, buyback lift-out and gap close), CoinBurst (one coin per slice flying out of the hole),
HBar (a bar that grows to scale), Slip (a card with a colour edge and two lines), Verdict (a pill with a drawn tick
or cross). Eq is from 093, Veil from 080.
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
from kit import NAVY, Cam, CaptionBand, Flow, Num, Tag, Timing, Txt, end_card, fit, put  # noqa: E402
from engine import (LOOKS, Film, Item, PenMark, Print, Stamp, clamp, draw_text, ease_in_out,  # noqa: E402
                    ease_out_back, ease_out_cubic, paint, ramp, text_width, tile_image)

# ------------------------------------------------------------------ the look
IVORY = (246, 241, 226)          # ink
SAGE = (158, 190, 172)           # small print
GOLD = (245, 197, 66)            # the one accent: you, your share, the payoff, buybacks
GOLD_LT = (255, 226, 140)
MINT = (112, 230, 166)           # the dividend path: cash paid out
MINT_DK = (20, 92, 58)
CORAL = (244, 108, 88)           # strike, overpay
CREAM = (232, 226, 204)          # the share slices (certificate paper)
CREAM_DK = (176, 168, 140)
PANEL = (17, 46, 37)
RAIL = (44, 82, 66)
BG = (12, 33, 27)
NOTE = (164, 222, 178)           # banknote green

# ------------------------------------------------------------------ the board: 2 columns x 3 rows
XL, XR = -2300, 2300
CW = 3300
R1, R2, R3 = -9800, -3250, 3300  # row tops
FH = kit.FORMATS["short"]["fh"]
RING_R, RING_r = 1180, 540       # ring outer / inner radius
RDX = 410                        # ring centre sits right of the column centre (room for the YOU label on its left)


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


def wedge(cx, cy, r0, r1, a0, a1):
    """Annular sector from angle a0 to a1 (degrees, clockwise from +x), radii r0..r1."""
    p = skia.Path()
    p.arcTo(skia.Rect.MakeLTRB(cx - r1, cy - r1, cx + r1, cy + r1), a0, a1 - a0, True)
    p.arcTo(skia.Rect.MakeLTRB(cx - r0, cy - r0, cx + r0, cy + r0), a1, -(a1 - a0), False)
    p.close()
    return p


def note_bundle(c, res, x, y, w, h, a, label="$100", s=1.0):
    """A small stack of three plain drawn notes (no real banknote design) with the amount on the top one."""
    if a <= 0 or s <= 0.01:
        return
    c.save(); c.translate(x, y); c.scale(s, s)
    for k, (dx, dy, rot) in enumerate(((-34, 40, -5), (26, 20, 4), (0, 0, -1))):
        c.save(); c.translate(dx, dy); c.rotate(rot)
        r = skia.Rect.MakeLTRB(-w / 2, -h / 2, w / 2, h / 2)
        c.drawRoundRect(r.makeOffset(10, 18), 26, 26, paint((0, 0, 0), 0.35 * a, blur=22))
        c.drawRoundRect(r, 26, 26, paint(lerp(NOTE, (255, 255, 255), 0.06 * k), a))
        c.drawRoundRect(r.makeInset(26, 26), 16, 16, paint(MINT_DK, 0.55 * a, stroke=8))
        if k == 2:
            c.drawOval(skia.Rect.MakeLTRB(-h * 0.36, -h * 0.36, h * 0.36, h * 0.36), paint(MINT_DK, 0.18 * a))
            draw_text(c, res, label, 0, h * 0.2, h * 0.56, "cond", MINT_DK, a, 0.02, "center")
        c.restore()
    c.restore()


# ------------------------------------------------------------------ items
class Veil(Item):
    """(from 080) Lets an old cluster sink back into the board: the board's own texture drawn over a world rectangle
    (same world-anchored tiles, so the engraving carries on unbroken; no dark patch). t_out lifts it."""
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
    """(from 093) One row of big type made of parts, centred on x (or starting at x with align="left"), sharing the
    baseline y. Each part: dict(text, size, rgb, pulses=[t, ...], t_in=None, dy=0). A part flashes (pop + glow) at
    each pulse time; one with a later t_in rises in. Parts are fixed strings: a number never rolls."""
    z = 70

    def __init__(self, x, y, parts, gap=120, t_in=-1.0, t_out=None, track=0.03, align="center"):
        super().__init__(t_in, t_out, None, False)
        self.x, self.y, self.parts, self.gap, self.track, self.align = x, y, parts, gap, track, align
        self._lay = None

    def layout(self, res):
        if self._lay is None:
            ws = [text_width(res, p["text"], p["size"], "cond", self.track) for p in self.parts]
            tot = sum(ws) + self.gap * (len(ws) - 1)
            x = self.x - tot / 2 if self.align == "center" else self.x if self.align == "left" else self.x - tot
            out = []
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
            if e > 0:
                c.drawRoundRect(skia.Rect.MakeLTRB(x - size * 0.12, y - size * 0.78, x + w + size * 0.12, y + size * 0.06),
                                size * 0.2, size * 0.2, paint(rgb, 0.32 * e * a, blur=size * 0.22))
            s = 1 + 0.11 * e
            c.save(); c.translate(cx, cy); c.scale(s, s); c.translate(-cx, -cy)
            put(c, res, p["text"], cx, y, size, lerp(rgb, (255, 255, 255), 0.3 * e), a, "cond", self.track, "center", None, True)
            c.restore()


class Ring(Item):
    """A company drawn as a ring of n share slices around a hole (the hole holds its spare cash).

    t_in, sweep    the slices appear one by one clockwise from the top over `sweep` seconds (t_in < 0: already there)
    you, t_you     index of your slice; at t_you it turns gold and slides out of the ring by `pop` (glow= pulse times)
    cash           (t_show, t_go) the note bundle in the hole: pops in at t_show; at t_go it leaves (mode decides how)
    mode           None | "dividend" (the bundle shrinks away at t_go while a CoinBurst takes over)
                   | "buyback": dict(k=slice, t_go, t_lift, t_gone, t_close, park=(x, y)): the bundle flies into slice k
                   at t_go; k lifts out at t_lift and travels to `park`, fades at t_gone; the other slices close the gap
                   from t_close (each one 1/(n-1) of the circle).
    centre_txt     [(t, top_line, big_line)]: words shown in the hole once the cash has gone."""
    z = 25

    def __init__(self, x, y, R, r, n, t_in, sweep=0.8, you=None, t_you=-9.0, pop=150, cash=None, mode=None, glow=(),
                 centre_txt=(), t_out=None, sfx=True, gap=0.62, leader=None, t_well=None):
        super().__init__(min(t_in, t_well if t_well is not None else t_in) - 0.01, t_out, None, sfx)
        self.t_well, self.t_sweep = t_well, t_in
        self.x, self.y, self.R, self.r, self.n, self.sweep, self.leader = x, y, R, r, n, sweep, leader
        self.you, self.t_you, self.pop, self.cash, self.mode, self.glow = you, t_you, pop, cash, mode, list(glow)
        self.centre_txt, self.gap = list(centre_txt), gap
        self.a0 = -90.0
        self.s0 = 360.0 / n

    def mid(self, i, r=None):
        """World point in the middle of slice i (before any close), at radius r (default: mid ring)."""
        a = math.radians(self.a0 + (i + 0.5) * self.s0)
        rr = (self.R + self.r) / 2 if r is None else r
        return self.x + rr * math.cos(a), self.y + rr * math.sin(a)

    def angle(self, i):
        return self.a0 + (i + 0.5) * self.s0

    def bounds(self, res):
        m = self.R + 2600
        return skia.Rect.MakeLTRB(self.x - m, self.y - m, self.x + m, self.y + m)

    def cues(self):
        out = []
        if self.t_sweep > 0:
            out.append(("slide", self.t_sweep, 0.35, {}))
        if self.t_you > 0:
            out.append(("pop", self.t_you, 0.6, {}))
        if self.cash and self.cash[0] > 0:
            out.append(("pop", self.cash[0], 0.5, {}))
        if isinstance(self.mode, dict):
            m = self.mode
            out += [("slide", m["t_lift"], 0.5, {}), ("whoosh", m["t_close"], 0.25, {})]
        return out

    def _layout(self, t):
        """[(i, start_deg, span_deg)] for the slices on the ring at time t (the bought slice excluded once lifted)."""
        n, s0 = self.n, self.s0
        m = self.mode if isinstance(self.mode, dict) else None
        if not m or t < m["t_lift"]:
            return [(i, self.a0 + i * s0, s0) for i in range(n)]
        k = m["k"]; s1 = 360.0 / (n - 1)
        u = ease_in_out(ramp(t, m["t_close"], 0.75))
        out = []
        for j in range(n - 1):
            i = (k + 1 + j) % n
            old = self.a0 + i * s0
            if i < k + 1:
                old += 360.0
            new = self.a0 + k * s0 + j * s1
            out.append((i, old + (new - old) * u, s0 + (s1 - s0) * u))
        return out

    def draw(self, c, res, t):
        a_all = self.fade(t)
        if a_all <= 0:
            return
        cx, cy, R, r, n = self.x, self.y, self.R, self.r, self.n
        if self.t_well is not None:                     # an empty well where the ring will be (dashed rims, faint fill)
            wa = ramp(t, self.t_well, 0.3) * a_all * (1 - 0.6 * ramp(t, self.t_sweep + self.sweep, 0.3))
            if wa > 0:
                c.drawPath(wedge(cx, cy, r, R, 0, 359.99), paint(RAIL, 0.35 * wa))
                for rr in (R, r):
                    dp = paint(SAGE, 0.55 * wa, stroke=10)
                    dp.setPathEffect(skia.DashPathEffect.Make([60, 45], 0))
                    c.drawCircle(cx, cy, rr, dp)
        # soft shadow under the ring
        c.drawCircle(cx + 30, cy + 60, R * 1.02, paint((0, 0, 0), 0.32 * a_all * ramp(t, self.t_sweep, 0.4), blur=90))
        c.drawCircle(cx, cy, r * 0.98, paint(BG, 0.9 * a_all * ramp(t, self.t_sweep, 0.4)))
        shader = skia.GradientShader.MakeRadial(skia.Point(cx, cy), R, [skia.Color(*lerp(CREAM, (255, 255, 255), 0.0)),
                                                                        skia.Color(*CREAM), skia.Color(*lerp(CREAM, (255, 250, 236), 0.4))],
                                                [0.0, r / R, 1.0])
        g = self.gap
        you_on = ramp(t, self.t_you, 0.25)
        you_pop = ease_out_back(ramp(t, self.t_you, 0.45), 1.6) if t >= self.t_you else 0.0
        e = env(t, self.glow, 0.08, 0.7)
        for (i, a0, sp) in self._layout(t):
            ti = self.t_sweep + self.sweep * i / n
            u = ramp(t, ti, 0.12)
            if u <= 0:
                continue
            a = u * a_all
            rr = R * (0.94 + 0.06 * ease_out_cubic(ramp(t, ti, 0.25)))
            if i == self.you:
                mid = math.radians(a0 + sp / 2)
                off = self.pop * you_pop
                ox, oy = off * math.cos(mid), off * math.sin(mid)
                col = lerp(CREAM, GOLD, you_on)
                p = wedge(cx + ox, cy + oy, r, rr, a0 + g / 2, a0 + sp - g / 2)
                if you_on > 0:
                    c.drawPath(p, paint(GOLD, (0.45 + 0.4 * e) * a * you_on, blur=40 + 40 * e))
                    if self.leader:
                        tx, ty = cx + ox + (rr + 40) * math.cos(mid), cy + oy + (rr + 40) * math.sin(mid)
                        lu = ease_out_cubic(ramp(t, self.t_you + 0.15, 0.3))
                        lx, ly = self.leader
                        c.drawLine(tx, ty, tx + (lx - tx) * lu, ty + (ly - ty) * lu, paint(GOLD, 0.85 * a * you_on, stroke=14))
                        c.drawCircle(tx, ty, 22, paint(GOLD, a * you_on))
                c.drawPath(p, paint(lerp(col, (255, 244, 200), 0.35 * e), a))
                continue
            p = wedge(cx, cy, r, rr, a0 + g / 2, a0 + sp - g / 2)
            fp = skia.Paint(AntiAlias=True); fp.setShader(shader); fp.setAlphaf(a)
            if isinstance(self.mode, dict) and i == self.mode["k"]:
                fl = env(t, [self.mode["t_go"] + 0.35], 0.06, 0.5)
                if fl > 0:
                    c.drawPath(p, paint(MINT, 0.6 * fl * a, blur=30))
            c.drawPath(p, fp)
        # the bought slice: lifts out and travels to its parking spot
        if isinstance(self.mode, dict) and t >= self.mode["t_lift"]:
            m = self.mode
            k = m["k"]; a0 = self.a0 + k * self.s0; mid = math.radians(a0 + self.s0 / 2)
            u1 = ease_out_cubic(ramp(t, m["t_lift"], 0.25))
            u2 = ease_in_out(ramp(t, m["t_lift"] + 0.2, 0.55))
            mx, my = self.mid(k)
            lx, ly = 260 * u1 * math.cos(mid), 260 * u1 * math.sin(mid)
            px, py = m["park"]
            dx = lx + (px - mx - lx) * u2; dy = ly + (py - my - ly) * u2
            a = a_all * (1 - ramp(t, m["t_gone"], 0.3))
            if a > 0:
                p = wedge(cx + dx, cy + dy, r, R, a0 + g / 2, a0 + self.s0 - g / 2)
                c.drawPath(p, paint((0, 0, 0), 0.4 * a, blur=26))
                c.drawPath(p, paint(CREAM, a))
                c.drawPath(p, paint(MINT, 0.9 * a * (1 - ramp(t, m["t_lift"] + 0.6, 0.4)), stroke=14))
        # the cash in the hole
        if self.cash:
            t_show, t_go = self.cash
            ca = ramp(t, t_show, 0.15) * a_all
            s = ease_out_back(ramp(t, t_show, 0.35), 1.8) if t_show > 0 else 1.0
            bx, by = cx, cy
            if self.mode == "dividend":
                s *= 1 - ease_in_out(ramp(t, t_go, 0.3))
            elif isinstance(self.mode, dict):
                u = ease_in_out(ramp(t, t_go, 0.4))
                kx, ky = self.mid(self.mode["k"])
                bx, by = cx + (kx - cx) * u, cy + (ky - cy) * u
                s *= 1 - 0.65 * u
                ca *= 1 - ramp(t, t_go + 0.32, 0.12)
            note_bundle(c, res, bx, by, r * 1.32, r * 0.66, ca, "$100", s)
        for (tt, top, big) in self.centre_txt:
            ta = ramp(t, tt, 0.3) * a_all
            if ta > 0:
                bs = r * 0.62
                put(c, res, big, cx, cy + bs * 0.38, bs, IVORY, ta, "cond", 0.03, "center")
                put(c, res, top, cx, cy - bs * 0.62, r * 0.24, SAGE, ta, "cond", 0.1, "center")


class CoinBurst(Item):
    """One coin per slice flying out of a Ring's hole to just outside its slice (a dividend: every share gets the
    same). Your coin (index you) carries on to `target` and grows there."""
    z = 40

    def __init__(self, ring, t0, you=None, target=None, spread=0.35, fly=0.38, rc=34, rgb=MINT, t_out=None, sfx=True, grow=3.6):
        super().__init__(t0, t_out, None, sfx)
        self.grow = grow
        self.ring, self.t0, self.you, self.target, self.spread, self.fly, self.rc, self.rgb = ring, t0, you, target, spread, fly, rc, rgb
        self.delay = [spread * ((i * 37) % ring.n) / ring.n for i in range(ring.n)]

    def bounds(self, res):
        return self.ring.bounds(res)

    def cues(self):
        return [("ticks", self.t0 + 0.05, 0.5, {}), ("pop", self.t0, 0.4, {})]

    def coin(self, c, res, x, y, rc, a, label=None):
        c.drawCircle(x + rc * 0.15, y + rc * 0.3, rc, paint((0, 0, 0), 0.35 * a, blur=rc * 0.4))
        c.drawCircle(x, y, rc, paint(self.rgb, a))
        c.drawCircle(x, y, rc * 0.78, paint(MINT_DK, 0.45 * a, stroke=max(3, rc * 0.08)))
        c.drawCircle(x - rc * 0.3, y - rc * 0.32, rc * 0.25, paint((255, 255, 255), 0.45 * a))
        if label:
            draw_text(c, res, label, x, y + rc * 0.34, rc * 0.95, "cond", MINT_DK, a, 0.0, "center")

    def draw(self, c, res, t):
        rg = self.ring
        a0 = self.fade(t)
        if a0 <= 0 or t < self.t0:
            return
        ro = rg.R + self.rc + 45
        for i in range(rg.n):
            ti = self.t0 + self.delay[i]
            u = ease_out_cubic(ramp(t, ti, self.fly))
            if ramp(t, ti, 0.05) <= 0:
                continue
            ang = math.radians(rg.angle(i))
            rr = rg.r * 0.3 + (ro - rg.r * 0.3) * u
            x, y = rg.x + rr * math.cos(ang), rg.y + rr * math.sin(ang)
            rc = self.rc * (0.6 + 0.4 * u)
            if i == self.you and self.target is not None:
                u2 = ease_in_out(ramp(t, ti + self.fly + 0.05, 0.45))
                tx, ty = self.target
                x, y = x + (tx - x) * u2, y + (ty - y) * u2
                rc = rc + (self.rc * self.grow - rc) * u2
                self.coin(c, res, x, y, rc, a0, "$1" if u2 > 0.6 else None)
                continue
            self.coin(c, res, x, y, rc, a0 * ramp(t, ti, 0.05))


class HBar(Item):
    """A horizontal bar that grows from x0 to x0 + w (to scale) at t_in over dur; rounded, with a soft glow.
    track=(width, t): an empty rail of that width (the full scale) shown from t, before the bar grows into it."""
    z = 30

    def __init__(self, x0, y, w, h, t_in, rgb, dur=0.55, t_out=None, sfx=True, track=None):
        super().__init__(t_in if track is None else min(t_in, track[1]), t_out, None, sfx)
        self.x0, self.y, self.w, self.h, self.rgb, self.dur, self.track = x0, y, w, h, rgb, dur, track
        self.t_bar = t_in

    def bounds(self, res):
        w = max(self.w, self.track[0] if self.track else 0)
        return skia.Rect.MakeLTRB(self.x0 - 200, self.y - 200, self.x0 + w + 200, self.y + self.h + 200)

    def cues(self):
        return [("slide", self.t_bar, 0.45, {})]

    def draw(self, c, res, t):
        if self.track:
            ta = self.fade(t) * ramp(t, self.track[1], 0.3)
            if ta > 0:
                tr = skia.Rect.MakeXYWH(self.x0, self.y, self.track[0], self.h)
                c.drawRoundRect(tr, 34, 34, paint(RAIL, 0.45 * ta))
                dp = paint(SAGE, 0.5 * ta, stroke=8); dp.setPathEffect(skia.DashPathEffect.Make([50, 40], 0))
                c.drawRoundRect(tr, 34, 34, dp)
        a = self.fade(t) * ramp(t, self.t_bar, 0.1)
        if a <= 0:
            return
        u = ease_out_cubic(ramp(t, self.t_bar, self.dur))
        rect = skia.Rect.MakeXYWH(self.x0, self.y, max(self.h * 0.6, self.w * u), self.h)
        c.drawRoundRect(rect.makeOutset(30, 30), 60, 60, paint(self.rgb, 0.16 * a, blur=60))
        g = skia.GradientShader.MakeLinear([skia.Point(0, rect.top()), skia.Point(0, rect.bottom())],
                                           [skia.Color(*lerp(self.rgb, (255, 255, 255), 0.18), int(255 * a)),
                                            skia.Color(*kit.shade_of(self.rgb, 0.74), int(255 * a))])
        bp = skia.Paint(AntiAlias=True); bp.setShader(g)
        c.drawRoundRect(rect, 34, 34, bp)


class Slip(Item):
    """A card: rounded panel with a colour edge on the left, a small coloured title and a big line under it.
    (x, y) = top left; rises into place at t_in; the big line at t_big (default t_in)."""
    z = 35

    def __init__(self, x, y, w, h, t_in, title, big, rgb, t_big=None, title_size=230, big_size=400, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.w, self.h, self.title, self.big, self.rgb = x, y, w, h, title, big, rgb
        self.t_big = t_in if t_big is None else t_big
        self.ts, self.bs = title_size, big_size

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 200, self.y - 200, self.w + 400, self.h + 400)

    def cues(self):
        return [("pop", self.t_in, 0.45, {})]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.2)
        if a <= 0:
            return
        dy = (1 - ease_out_cubic(ramp(t, self.t_in, 0.4))) * 160
        r = skia.Rect.MakeXYWH(self.x, self.y + dy, self.w, self.h)
        c.drawRoundRect(r.makeOffset(16, 30), 40, 40, paint((0, 0, 0), 0.4 * a, blur=40))
        c.drawRoundRect(r, 40, 40, paint(PANEL, 0.96 * a))
        c.drawRoundRect(r, 40, 40, paint(RAIL, 0.9 * a, stroke=8))
        c.save(); c.clipRRect(skia.RRect.MakeRectXY(r, 40, 40))
        c.drawRect(skia.Rect.MakeXYWH(r.left(), r.top(), 46, r.height()), paint(self.rgb, a))
        c.restore()
        pad = 150
        put(c, res, self.title, r.left() + pad, r.top() + 90 + self.ts * 0.72, self.ts, self.rgb, a, "cond", 0.08, "left")
        ba = a * ramp(t, self.t_big, 0.2)
        bs = fit(res, self.big, self.w - pad - 90, "cond", 0.03, cap=self.bs)
        yb = r.top() + 90 + self.ts * 0.72 + 90 + bs * 0.78 + (1 - ease_out_cubic(ramp(t, self.t_big, 0.35))) * bs * 0.2
        put(c, res, self.big, r.left() + pad, yb, bs, IVORY, ba, "cond", 0.03, "left")


class Verdict(Item):
    """A pill with a drawn tick (ok=True) or cross and a word: pops in at t_in. (x, y) = centre."""
    z = 60

    def __init__(self, x, y, text, ok, t_in, size=260, rgb=MINT, ink=NAVY, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.text, self.ok, self.size, self.rgb, self.ink = x, y, text, ok, size, rgb, ink

    def width(self, res):
        return text_width(res, self.text, self.size, "cond", 0.06) + self.size * 2.3

    def bounds(self, res):
        w = self.width(res)
        return skia.Rect.MakeLTRB(self.x - w, self.y - self.size * 2, self.x + w, self.y + self.size * 2)

    def cues(self):
        return [("pop", self.t_in, 0.55, {})]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.1)
        if a <= 0:
            return
        s = 0.7 + 0.3 * ease_out_back(ramp(t, self.t_in, 0.3), 2.0)
        w, h = self.width(res), self.size * 1.55
        c.save(); c.translate(self.x, self.y); c.scale(s, s)
        r = skia.Rect.MakeLTRB(-w / 2, -h / 2, w / 2, h / 2)
        c.drawRoundRect(r.makeOffset(12, 24), h / 2, h / 2, paint((0, 0, 0), 0.4 * a, blur=30))
        c.drawRoundRect(r, h / 2, h / 2, paint(self.rgb, a))
        ix, iz = -w / 2 + h * 0.62, h * 0.24
        c.drawCircle(ix, 0, h * 0.36, paint(self.ink, 0.92 * a))
        ip = paint(self.rgb, a, stroke=h * 0.09); ip.setStrokeCap(skia.Paint.kRound_Cap); ip.setStrokeJoin(skia.Paint.kRound_Join)
        p = skia.Path()
        if self.ok:
            p.moveTo(ix - iz * 0.75, 0); p.lineTo(ix - iz * 0.15, iz * 0.6); p.lineTo(ix + iz * 0.85, -iz * 0.6)
        else:
            p.moveTo(ix - iz * 0.6, -iz * 0.6); p.lineTo(ix + iz * 0.6, iz * 0.6)
            p.moveTo(ix + iz * 0.6, -iz * 0.6); p.lineTo(ix - iz * 0.6, iz * 0.6)
        c.drawPath(p, ip)
        draw_text(c, res, self.text, ix + h * 0.55, self.size * 0.36, self.size, "cond", self.ink, a, 0.06, "left")
        c.restore()


# ------------------------------------------------------------------ the film
def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    BOARD.make()                                                   # assets/prep/certificate.png (once)
    look = dict(LOOKS["night"], board="certificate.png", bg=BG, grade=(1.0, 1.01, 0.99), dim=(3, 9, 7), glow=0.26,
                vignette=0.7, grain=0.018, curve=0.25)
    film = Film(dur, fps=30, look=look)
    S = kit.use_look("night")
    kit._cur.update(ink=IVORY, mute=SAGE, panel=PANEL, rail=RAIL, accent=GOLD, good=MINT, bad=CORAL, dim=(3, 9, 7))
    S.ink, S.mute, S.accent, S.good, S.bad = IVORY, SAGE, GOLD, MINT, CORAL
    film.fade_in, film.fade_out = 0.0, 0.25
    film.room_tone = [[0, dur]]
    add, cue = film.add, film.cue
    cam = Cam(film, "short")
    res = doc.res()
    add(CaptionBand(film))
    ZMAX = 0.88                                    # full-width clusters: at most this zoom (>= 60 px side margin at 1080)

    def tw(text, size, track=0.04):
        return text_width(res, text, size, "cond", track)

    def blk(t, x, y0, y1, k=1.0, rot=0.0, strength=0.32, light=None, dy=0.0):
        """Frame the full-width block y0..y1 of column x in the safe box (zoom capped at ZMAX, times k); the light on
        `light` (default the block centre). Returns the zoom."""
        z = min(ZMAX, cam.fit(CW + 260, y1 - y0, 0.93)) * k
        F_ = cam.F
        cy = (y0 + y1) / 2 + dy
        cam(t, x, cy, z, rot, radius=0.42 * FH / z, strength=strength, light=light or (x, cy), at=F_["safe_h"] / 2, ax=F_["safe_w"] / 2)
        return z

    def ctop(t, xc, ytop, zoom, rot=0.0, strength=0.34, light=None):
        """Camera key with the frame's TOP edge at world y = ytop and xc in the middle of the safe width."""
        lt = light or (xc, ytop + 0.35 * FH / zoom)
        return cam(t, xc, ytop, zoom, rot, at=0.0, ax=0.44, light=lt, radius=0.45 * FH / zoom, strength=strength)

    t_back = L(16) + 0.1                                           # every veil lifts here, for the final pull-back
    XL0, XR0 = XL - CW / 2, XR - CW / 2                            # left edges of the two columns
    PAD = 120                                                      # label column inset from the column edge

    # ============================================================ A  HOOK (left, top; frame 0): lines 1-2
    HT = R1
    q0 = "DIVIDEND OR BUYBACK:"
    s0 = fit(res, q0, CW, "cond", 0.04, cap=520)
    y = HT + s0 * 0.82
    add(Txt(q0, XL, y, s0, -2.0, rgb=IVORY, track=0.04))
    qlines = ["WHICH PAYS", "YOU MORE?"]
    qs = min(fit(res, ln, CW, "cond", 0.04, cap=900) for ln in qlines)
    y += 120 + qs * 0.86
    add(Txt(qlines[0], XL, y, qs, -2.0, rgb=IVORY, track=0.04))
    y += qs * 0.98
    add(Txt(qlines[1], XL, y, qs, -2.0, rgb=GOLD, track=0.04))
    add(PenMark("underline", XL, y + qs * 0.12, tw(qlines[1], qs) * 1.03, qs * 0.05, t_in=0.05, dur=0.5,
                width=max(22, qs * 0.035), seed=2, rgb=GOLD))
    # the two paths, already on screen: pill -> arrow -> $100 (gold); the breakdown under each pill
    PS, VS = 235, 600                                              # pill size, payoff size
    rows_y = y + qs * 0.32 + 330
    row_h = 1150
    t_tie = W(2, "tie") - 0.03
    pulses100 = [W(2, "day") - 0.02, W(2, "hundred") - 0.02]
    pay = []
    for j, (lab, rgb, sub) in enumerate((("A  DIVIDEND", MINT, "$99 SHARE + $1 CASH"), ("B  BUYBACK", GOLD, "$100 SHARE"))):
        ry = rows_y + j * row_h
        tag = add(Tag(lab, XL0, ry, PS, -2.0, rgb=rgb, text_rgb=NAVY, align="left", sfx=False))
        tag_r = XL0 + tag.width(res)
        cy = ry + PS * 1.25 / 2
        add(Txt(sub, XL0 + 10, ry + PS * 1.25 + 90 + 200 * 0.72, 200, -2.0, rgb=rgb, align="left", track=0.06))
        eq = add(Eq(XL0 + CW, cy + VS * 0.35, [dict(text="$100", size=VS, rgb=GOLD, pulses=pulses100)], align="right", t_in=-2.0))
        v_l = XL0 + CW - tw("$100", VS, 0.03)
        add(Flow([(tag_r + 70, cy), (v_l - 90, cy)], -2.0, dur=0.4, width=26, rgb=rgb, coin_rgb=lerp(rgb, (255, 255, 255), 0.45),
                 head=110, speed=700, sfx=False))
        pay.append((eq, cy))
    note_y = rows_y + 2 * row_h - 120
    add(Txt(F.EXAMPLE_LABEL, XL, note_y, 170, -2.0, rgb=SAGE, track=0.06, max_w=CW))
    hook_bottom = note_y + 60
    add(Stamp("SAME $100", XL0 + CW - 560, (pay[0][1] + pay[1][1]) / 2 + 40, size=230, rot=-7, t_in=t_tie, rgb=GOLD))
    cue("boom", t_tie, 0.3)
    # camera: the whole hook in the safe box at frame 0, a slow push while it is asked; a nudge onto the paths for 'tie'
    zh = cam.block(0.0, XL, (HT - 60 + hook_bottom + 40) / 2, CW + 260, hook_bottom + 100 - HT, rot=-0.4, strength=0.28, margin=0.88)
    cam.block(E(1), XL, (HT - 60 + hook_bottom + 40) / 2, CW + 260, hook_bottom + 100 - HT, rot=-0.2, strength=0.28, zoom=zh * 1.02)
    cam.block(t_tie + 0.2, XL, (HT - 60 + hook_bottom + 40) / 2 + 100, CW + 260, hook_bottom + 100 - HT, rot=0.1, strength=0.3,
              zoom=zh * 1.04)
    cam.block(L(3) - 0.15, XL, (HT - 60 + hook_bottom + 40) / 2 + 120, CW + 260, hook_bottom + 100 - HT, rot=0.2, strength=0.3,
              zoom=zh * 1.05)
    add(Veil(film, XL0 - 300, HT - 400, XL0 + CW + 300, hook_bottom + 300, L(3) + 0.3, t_back, strength=0.94))

    # ============================================================ B  THE COMPANY (right, top): lines 3-5
    CT = R1
    t_co = L(3) - 0.35
    add(Tag("EXAMPLE COMPANY", XR0, CT, 240, t_co, rgb=GOLD, text_rgb=NAVY, align="left"))
    t_10k = W(3, "ten") - 0.03
    ny = CT + 300 + 130 + 700 * 0.74
    add(Land(XR0, ny, 700, F.COMPANY_VALUE, t_10k, prefix="$", rgb=IVORY, align="left", hit=0.35))
    t_sh = W(3, "hundred") - 0.03
    add(Txt(f"{F.SHARES} SHARES", XR0 + CW, ny - 330, 280, t_sh, rgb=IVORY, align="right", track=0.05))
    add(Txt(f"× {F.usd(F.price0)} EACH", XR0 + CW, ny, 280, t_sh + 0.2, rgb=GOLD, align="right", track=0.05))
    assert XR0 + tw(F.usd(F.COMPANY_VALUE), 700, 0.03) + 200 < XR0 + CW - tw(f"{F.SHARES} SHARES", 280, 0.05)
    rcx, rcy = XR + RDX, ny + 470 + RING_R
    YOU_I = 75                                                     # the slice pointing left (180 degrees)
    t_you = W(4, "yours") - 0.05
    t_each = W(4, "hundred") - 0.03
    t_cash = W(5, "Spare") - 0.03
    lab_x = XR0 + PAD                                              # label column, right clusters
    lab_l = XL0 + PAD                                              # label column, left clusters
    ring0 = add(Ring(rcx, rcy, RING_R, RING_r, F.SHARES, t_sh - 0.05, sweep=0.75, you=YOU_I, t_you=t_you,
                     cash=(t_cash, 99.0), glow=[t_each + 0.02], leader=(lab_x + 480, rcy - 30), t_well=t_co + 0.1))
    add(Txt("YOU", lab_x, rcy - 120, 330, t_you + 0.1, rgb=GOLD, align="left", track=0.05))
    add(Txt("1 SHARE", lab_x, rcy + 300, 230, t_you + 0.2, rgb=IVORY, align="left", track=0.08))
    add(Txt("= $100", lab_x, rcy + 570, 240, t_each, rgb=GOLD, align="left", track=0.06))
    ring_bot = rcy + RING_R
    add(Txt("SPARE CASH: $100", rcx, ring_bot + 330, 260, t_cash + 0.1, rgb=MINT, track=0.05))
    add(Txt("PART OF THE $10,000", rcx, ring_bot + 600, 190, t_cash + 0.25, rgb=SAGE, track=0.08))
    co_bottom = ring_bot + 660
    cue("riser", L(3) - 0.9, 0.25, dur=0.7)
    # camera: whip right to the whole company; then the frame's top edge just under the numbers, on the ring and YOU
    blk(L(3) + 0.25, XR, CT - 60, co_bottom + 40, rot=0.3, light=(XR, ny))
    blk(t_sh + 0.35, XR, CT - 60, co_bottom + 40, k=1.015, rot=0.2, light=(rcx, rcy - 300))
    blk(t_you + 0.3, XR, ny - 620, co_bottom + 40, k=1.0, rot=-0.3, light=(rcx - 500, rcy))
    blk(t_cash + 0.3, XR, ny - 620, co_bottom + 40, k=1.0, rot=-0.1, light=(rcx, rcy + 300), dy=60)
    blk(L(6) - 0.25, XR, ny - 620, co_bottom + 40, k=1.01, rot=0.0, light=(rcx, rcy + 300), dy=80)

    # ============================================================ C  PATH A, DIVIDEND (left, middle): lines 6-8
    AT = R2
    t_a = L(6) - 0.1
    t_burst = W(6, "gets") - 0.05
    t_one = W(6, "one") - 0.03
    acx, acy = XL + RDX, AT + 720 + 80 + RING_R
    add(Flow([(rcx - RING_R * 0.72, rcy + RING_R * 0.72), (acx + RING_R * 0.55, acy - RING_R * 0.95)], t_a - 0.15, dur=0.6,
             width=40, rgb=MINT, bend=-0.12, speed=900))
    add(Tag("A · DIVIDEND", XL0, AT, 250, t_a, rgb=MINT, text_rgb=NAVY, align="left"))
    add(Txt("$1 PER SHARE", lab_l, AT + 330 + 90 + 260 * 0.74, 260, t_one, rgb=MINT, align="left", track=0.05))
    coin_t = (lab_l + 190, acy + 170)                              # where your $1 coin ends up (under YOU)
    ringA = add(Ring(acx, acy, RING_R, RING_r, F.SHARES, -1.0, you=YOU_I, t_you=-1.0, cash=(-1.0, t_burst), mode="dividend",
                     centre_txt=[(L(7) + 0.1, "COMPANY", F.usd(F.AFTER))]))
    add(CoinBurst(ringA, t_burst, you=YOU_I, target=coin_t, rc=36, grow=5.2))
    add(Txt("YOU", lab_l, acy - 250, 300, t_a + 0.2, rgb=GOLD, align="left", track=0.05))
    add(Txt("+$1 CASH", lab_l, acy + 780, 200, W(6, "dollar") + 0.25, rgb=MINT, align="left", track=0.06))
    assert lab_l + tw("+$1 CASH", 200, 0.06) < acx - math.sqrt((RING_R + 120) ** 2 - (780 - 150) ** 2) - 40, \
        (lab_l + tw("+$1 CASH", 200, 0.06), acx - math.sqrt((RING_R + 120) ** 2 - (780 - 150) ** 2))
    ringA_bot = acy + RING_R + 80
    t_99 = W(7, "ninety") - 0.03
    PSZ = 400
    py = ringA_bot + 280 + PSZ * 0.74
    add(Eq(XL, py, [dict(text=F.usd(F.AFTER), size=PSZ, rgb=IVORY, t_in=L(7) - 0.05),
                    dict(text="÷", size=PSZ * 0.8, rgb=SAGE, t_in=L(7) + 0.05, dy=PSZ * 0.06),
                    dict(text=f"{F.SHARES}", size=PSZ, rgb=IVORY, t_in=L(7) + 0.1),
                    dict(text="=", size=PSZ * 0.8, rgb=SAGE, t_in=t_99 - 0.1, dy=PSZ * 0.06),
                    dict(text=F.usd(F.price_after_div), size=PSZ, rgb=MINT, t_in=t_99, pulses=[t_99 + 0.02])], gap=90))
    add(Txt("PER SHARE, IN THEORY", XL, py + 270, 220, W(7, "theory") - 0.05, rgb=SAGE, track=0.08))
    SS = 600
    sy = py + 260 + 330 + SS * 0.74
    t8a, t8b, t8c = W(8, "Ninety") - 0.03, W(8, "dollar") - 0.03, W(8, "hundred") - 0.03
    add(Eq(XL, sy, [dict(text=F.usd(F.price_after_div), size=SS, rgb=IVORY, t_in=t8a),
                    dict(text="+", size=SS * 0.8, rgb=SAGE, t_in=W(8, "plus") - 0.05, dy=SS * 0.05),
                    dict(text=F.usd(F.div_per_share), size=SS, rgb=MINT, t_in=t8b),
                    dict(text="=", size=SS * 0.8, rgb=SAGE, t_in=t8c - 0.12, dy=SS * 0.05),
                    dict(text=F.usd(F.you_div), size=SS, rgb=GOLD, t_in=t8c, pulses=[t8c + 0.02])], gap=110))
    cue("impact", t8c, 0.4)
    a_bottom = sy + 100
    # camera: drop down-left onto ring A as the mint path draws; the light walks down: ring, price row, the sum
    blk(L(6) + 0.4, XL, AT - 80, a_bottom + 40, k=1.0, rot=-0.3, light=(acx, acy), dy=-150)
    blk(t_burst + 0.45, XL, AT - 80, a_bottom + 40, k=1.01, rot=-0.15, light=(acx, acy), dy=-150)
    blk(L(7) + 0.2, XL, AT - 80, a_bottom + 40, k=1.02, rot=0.1, light=(XL, py - 200), dy=-60)
    blk(L(8) + 0.1, XL, AT - 80, a_bottom + 40, k=1.03, rot=0.25, light=(XL, sy - 250), dy=0)
    blk(L(9) - 0.25, XL, AT - 80, a_bottom + 40, k=1.035, rot=0.3, light=(XL, sy - 250), dy=20)
    add(Veil(film, XL0 - 300, AT - 300, XL0 + CW + 300, a_bottom + 250, L(9) + 0.35, t_back, strength=0.94))
    add(Veil(film, XR0 - 300, CT - 400, XR0 + CW + 300, co_bottom + 300, L(6) + 0.6, t_back, strength=0.94))

    # ============================================================ D  PATH B, BUYBACK (right, middle): lines 9-11
    BT = R2
    t_b = L(9) - 0.1
    bcx, bcy = XR + RDX, BT + 720 + 80 + RING_R
    K = 0                                                          # the bought slice: the one at 12 o'clock
    t_go = W(9, "buys") - 0.05
    t_lift = W(9, "one") - 0.05
    t_close = L(10) + 0.05
    park = (bcx - 50, BT + 250)                                    # lifted straight up out of the ring, beside the tag
    gx = bcx - 380                                                 # the gold path lands left of the ring's top
    add(Flow([(rcx - 250, ring_bot + 760), (gx, bcy - RING_R - 110)], t_b - 0.15, dur=0.55, width=40, rgb=GOLD, speed=900))
    tagB = add(Tag("B · BUYBACK", XR0, BT, 250, t_b, rgb=GOLD, text_rgb=NAVY, align="left"))
    assert XR0 + tagB.width(res) + 150 < park[0] - 60, "the lifted slice must clear the tag"
    add(Ring(bcx, bcy, RING_R, RING_r, F.SHARES, -1.0, you=YOU_I, t_you=-1.0, cash=(-1.0, t_go),
             mode=dict(k=K, t_go=t_go, t_lift=t_lift, t_gone=L(10) + 1.3, t_close=t_close, park=park),
             glow=[W(11, "slice") - 0.05, W(11, "bigger") - 0.05], centre_txt=[(L(10) + 0.25, "COMPANY", F.usd(F.AFTER))]))
    SZ = 200
    st_w = tw("BOUGHT BACK", SZ, 0.05) + 2 * SZ * 0.42
    st_x = park[0] + 120 + st_w / 2
    assert st_x + st_w / 2 < XR0 + CW - 30, (st_x + st_w / 2, XR0 + CW)
    add(Stamp("BOUGHT BACK", st_x, BT + 300, size=SZ, rot=-8, t_in=t_lift + 0.35, rgb=CORAL, t_out=L(10) + 1.3))
    add(Txt(f"FOR {F.usd(F.price0)}", st_x, BT + 300 + 390, 250, t_lift + 0.5, rgb=MINT, track=0.08, t_out=L(10) + 1.3))
    assert BT + 300 + 390 < bcy - math.sqrt(RING_R ** 2 - (st_x - tw("FOR $100", 250, 0.08) / 2 - bcx) ** 2) - 60, "note hits the ring"
    add(Txt("YOU", lab_x, bcy - 250, 300, t_b + 0.2, rgb=GOLD, align="left", track=0.05))
    add(Txt("1 SHARE", lab_x, bcy + 330, 230, t_b + 0.3, rgb=IVORY, align="left", track=0.08))
    ringB_bot = bcy + RING_R + 80
    t_9b = W(10, "Ninety") - 0.03
    t_100b = W(10, "hundred") - 0.03
    py_b = ringB_bot + 280 + PSZ * 0.74
    add(Eq(XR, py_b, [dict(text=F.usd(F.AFTER), size=PSZ, rgb=IVORY, t_in=L(10) + 0.05),
                      dict(text="÷", size=PSZ * 0.8, rgb=SAGE, t_in=t_9b - 0.05, dy=PSZ * 0.06),
                      dict(text=f"{F.shares_after:.0f}", size=PSZ, rgb=GOLD, t_in=t_9b, pulses=[t_9b + 0.02]),
                      dict(text="=", size=PSZ * 0.8, rgb=SAGE, t_in=t_100b - 0.1, dy=PSZ * 0.06),
                      dict(text=F.usd(F.price_after_bb), size=PSZ, rgb=GOLD, t_in=t_100b, pulses=[t_100b + 0.02])], gap=90))
    add(Txt("PER SHARE: STILL $100", XR, py_b + 270, 220, t_100b + 0.1, rgb=SAGE, track=0.08))
    t_sl = W(11, "slice") - 0.05
    t_big = W(11, "bigger") - 0.05
    yh = py_b + 260 + 400
    YSZ = 440
    ys = yh + 110 + YSZ * 0.74
    add(Txt("YOUR SLICE", XR, yh, 230, t_sl, rgb=GOLD, track=0.12))
    l1 = add(Txt("1 OF 100", lab_x, ys, YSZ, t_sl, rgb=SAGE, align="left", track=0.03))
    r1 = add(Txt("1 OF 99", XR0 + CW - PAD, ys, YSZ, t_big, rgb=GOLD, align="right", track=0.03))
    ax0 = lab_x + l1.width(res) + 110
    ax1 = XR0 + CW - PAD - r1.width(res) - 110
    assert ax1 - ax0 > 300, (ax0, ax1)
    add(Flow([(ax0, ys - YSZ * 0.36), (ax1, ys - YSZ * 0.36)], t_sl + 0.2, dur=0.35, width=26, rgb=GOLD, tokens=False, head=110,
             sfx=False))
    cue("impact", t_big, 0.3)
    b_bottom = ys + 100
    blk(L(9) + 0.35, XR, BT - 250, b_bottom + 40, rot=0.3, light=(bcx, bcy), dy=-120)
    blk(t_lift + 0.4, XR, BT - 250, b_bottom + 40, k=1.01, rot=0.15, light=(bcx, bcy - 300), dy=-120)
    blk(L(10) + 0.25, XR, BT - 250, b_bottom + 40, k=1.02, rot=-0.1, light=(XR, py_b - 300), dy=-40)
    blk(L(11) + 0.1, XR, BT - 250, b_bottom + 40, k=1.03, rot=-0.25, light=(XR, ys - 400), dy=0)
    blk(L(12) - 0.25, XR, BT - 250, b_bottom + 40, k=1.035, rot=-0.3, light=(XR, ys - 400), dy=20)
    add(Veil(film, XR0 - 300, BT - 300, XR0 + CW + 300, b_bottom + 250, L(12) + 0.35, t_back, strength=0.94))

    # ============================================================ E  THE REAL WORLD (left, bottom): lines 12-13
    ST = R3
    t_e = L(12) - 0.3
    pw = CW
    m = doc.meta["P01"]
    ph = pw * m["h"] / m["w"]
    add(Print("P01", XL, ST + 200 + ph / 2, pw, rot=-0.6, t_in=t_e, pin=False, border=0.018))
    add(Tag("REAL WORLD · S&P 500", XL0 + 60, ST + 40, 250, t_e + 0.15, rgb=GOLD, text_rgb=NAVY, align="left", rot=-0.6))
    yt = ST + 200 + ph + 160 + 280 * 0.74
    add(Txt(F.DATE_LABEL, lab_l, yt, 280, t_e + 0.3, rgb=IVORY, align="left", track=0.05))
    t_tr = W(12, "trillion") - 0.03
    t_dv = W(13, "sixty") - 0.03
    BH = 420
    BX, BW = lab_l, CW - 2 * PAD
    yb1 = yt + 180 + 250
    add(Txt("BUYBACKS", BX, yb1 - 60, 250, t_e + 0.45, rgb=GOLD, align="left", track=0.08))
    add(HBar(BX, yb1, BW, BH, t_tr - 0.35, GOLD, dur=0.4, track=(BW, t_e + 0.4)))
    add(Txt(F.BB_TXT, BX + BW - 60, yb1 + BH / 2 + 330 * 0.36, 330, t_tr, rgb=NAVY, align="right", track=0.03))
    cue("impact", t_tr, 0.45)
    yb2 = yb1 + BH + 170 + 250
    add(Txt("DIVIDENDS", BX, yb2 - 60, 250, t_e + 0.55, rgb=MINT, align="left", track=0.08))
    w2 = BW * F.BAR_RATIO
    add(HBar(BX, yb2, w2, BH, t_dv - 0.4, MINT, dur=0.4, track=(BW, t_e + 0.5)))
    add(Txt(F.DV_TXT, BX + w2 - 60, yb2 + BH / 2 + 330 * 0.36, 330, t_dv, rgb=NAVY, align="right", track=0.03))
    assert tw(F.DV_TXT, 330, 0.03) + 160 < w2
    yn = yb2 + BH + 250
    add(Txt("BOTH RECORDS", BX, yn, 220, W(13, "twelve") - 0.05, rgb=IVORY, align="left", track=0.08))
    add(Txt("SOURCE: " + F.SOURCE_LABEL, BX, yn + 250, 165, W(13, "twelve") + 0.05, rgb=SAGE, align="left", track=0.05, max_w=BW))
    e_bottom = yn + 300
    cue("riser", L(12) - 0.95, 0.3, dur=0.85)
    blk(L(12) + 0.3, XL, ST - 60, e_bottom + 40, rot=-0.3, light=(XL, ST + 200 + ph / 2))
    blk(t_tr + 0.25, XL, ST - 60, e_bottom + 40, k=1.015, rot=-0.15, light=(XL, yb1))
    blk(t_dv + 0.3, XL, ST - 60, e_bottom + 40, k=1.025, rot=0.0, light=(XL, yb2), dy=40)
    blk(L(14) - 0.2, XL, ST - 60, e_bottom + 40, k=1.03, rot=0.1, light=(XL, yb2), dy=50)
    add(Veil(film, XL0 - 300, ST - 300, XL0 + CW + 300, e_bottom + 250, L(14) + 0.35, t_back, strength=0.94))

    # ============================================================ F  THE DIFFERENCES (right, bottom): lines 14-15
    t_f = L(14) - 0.25
    add(Tag("THE DIFFERENCES", XR0, ST, 250, t_f, rgb=IVORY, text_rgb=NAVY, align="left"))
    SH = 1060
    s1y = ST + 330 + 130
    add(Slip(XR0, s1y, CW, SH, L(14) - 0.15, "DIVIDENDS", "TAXED WHEN PAID", MINT, t_big=W(14, "paid") - 0.1,
             title_size=240, big_size=440))
    s2y = s1y + SH + 140
    add(Slip(XR0, s2y, CW, SH, L(14) + 0.05, "BUYBACK GAINS", "TAXED WHEN YOU SELL", GOLD, t_big=W(14, "sell") - 0.1,
             title_size=240, big_size=440))
    ny1 = s2y + SH + 120 + 180 * 0.74
    add(Txt("USUALLY, IN TAXABLE ACCOUNTS · RULES VARY BY COUNTRY", XR0 + 20, ny1, 180, W(14, "sell") + 0.2, rgb=SAGE,
            align="left", track=0.05, max_w=CW - 40))
    add(Txt("US COMPANIES ALSO PAY A 1% TAX ON NET BUYBACKS", XR0 + 20, ny1 + 235, 180, W(14, "sell") + 0.35, rgb=SAGE,
            align="left", track=0.05, max_w=CW - 40))
    vy = ny1 + 235 + 400
    t_fair = W(15, "helps") - 0.05
    t_over = W(15, "overpay") - 0.05
    add(Txt("THE PRICE IT PAYS", XR0 + 20, vy, 240, L(15) - 0.05, rgb=IVORY, align="left", track=0.1))
    VZ = 220
    v1 = add(Verdict(0, 0, "FAIR PRICE", True, t_fair, size=VZ, rgb=MINT))
    v2 = add(Verdict(0, 0, "OVERPAY", False, t_over, size=VZ, rgb=CORAL))
    vw = max(v1.width(res), v2.width(res))
    r1y = vy + 140 + VZ * 0.78
    r2y = r1y + VZ * 1.55 + 120
    v1.x, v1.y = XR0 + 20 + v1.width(res) / 2, r1y
    v2.x, v2.y = XR0 + 20 + v2.width(res) / 2, r2y
    tx = XR0 + 20 + vw + 110
    add(Txt("YOUR SHARE STAYS $100", tx, r1y + 230 * 0.36, 230, t_fair + 0.2, rgb=MINT, align="left", track=0.05,
            max_w=XR0 + CW - tx))
    add(Txt("REMAINING OWNERS LOSE", tx, r2y + 230 * 0.36, 230, t_over + 0.2, rgb=CORAL, align="left", track=0.05,
            max_w=XR0 + CW - tx))
    f_bottom = r2y + VZ * 0.78 + 60
    blk(L(14) + 0.3, XR, ST - 60, f_bottom + 40, rot=0.3, light=(XR, s1y + SH))
    blk(W(14, "sell") + 0.2, XR, ST - 60, f_bottom + 40, k=1.015, rot=0.15, light=(XR, s2y + SH / 2))
    blk(L(15) + 0.15, XR, ST - 60, f_bottom + 40, k=1.025, rot=-0.1, light=(XR, r1y + 150), dy=40)
    blk(L(16) - 0.05, XR, ST - 60, f_bottom + 40, k=1.03, rot=-0.2, light=(XR, r2y), dy=60)

    # ============================================================ G  the whole sheet; the question returns (loop)
    board = (XL0 - 120, R1 - 80, XR0 + CW + 120, max(e_bottom, f_bottom) + 40)
    end_card(film, doc, "DIVIDEND OR BUYBACK?", board, t_move=L(16) + 1.0, t_in=W(16, "ask") - 0.15,
             sub="SAME $100 ON DAY ONE · TAXES AND PRICE DIFFER", light=((board[0] + board[2]) / 2, (board[1] + board[3]) / 2))
    return film
