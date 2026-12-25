"""126 TERM VS WHOLE LIFE INSURANCE: THE $1M QUESTION.  Vertical Short (1080x1920) on this film's own world,
THE LANTERN GARDEN (make_board.py textures): a raked-gravel garden at night under a cool moon, seen from above.

  THE GARDEN   fine rake grooves running down the board, a few mossy rocks with raked rings, two stepping-stone
               paths, one stone per year of age from 30 (top) to 100, the age carved between them.
  THE LIGHTS   a jade paper lantern on a bamboo crook (TERM) and a gold stone lantern (WHOLE LIFE), each with "$1M" in
               its light and a price tag: the same payout, very different prices. The term light runs 20 stones and a
               bar of light closes it at 50; the gold light runs the whole path; a thin rill of banked light fills
               beside it (cash value, an illustration with no scale).
  THE TYPE     Fraunces (soft serif, static instances) for figures and headings, Asap Condensed for notes; every
               figure from facts.py; a placeholder until the word is spoken, then the figure lands whole.
  A  (paths' head)  frame 0 and the loop: SAME $1M PAYOUT, the two lanterns, $48.89 / $920 A MONTH (line 1).
  R1 (right)   the garden sign: POLICYGENIUS · OCT 2024, SAMPLE RATES, who and what (line 2).
  R2 (right)   lamp oil to scale: 1 jade drop vs 18.8 gold drops, 18.8× (line 3).
  P  (paths)   the term light runs 30 -> 50 and ends (line 4); your footprints walk on past 50: $0 (line 5); pull
               back: the gold light runs to 100, the cash-value rill fills (line 6).
  B  (left)    two bamboos, 1 segment = $10,000: $11,734 (line 7), $220,800 (line 8), what the totals leave out (9).
  SKY (above)  TERM OR WHOLE LIFE? over the whole garden (line 10); later NEED FIRST. / POLICY SECOND. (line 14).
  Q  (left)    How long do others rely on your income? Small footprints set off to the paths (line 11), walk down
               the term path and stop inside its light: A NEED THAT ENDS, TERM ✓ (12); a second trail runs the gold
               path to 100: A NEED THAT LASTS, WHOLE LIFE ✓ (13).
Line 14 rises to the sky words with the lanterns below them (the paths' lights rest under the dark band), then
settles on the frame-0 key; the last 0.6 s hold it frame by frame, so the Short loops on the same picture. Everything
that moves all film long (lantern flicker, tag sway) runs a whole number of cycles over the film.
World units are 4K px at zoom 1; a vertical frame at zoom z shows 3840/z x 6827/z. Resting frames keep lettering
between 8 % and 64 % of the height and 6 % and 86.5 % of the width; Band redraws the dark garden below 65.5 % and
above 6.1 % (captions, the fixed line and the player's icons sit on it).
"""
import math
import pathlib
import sys

import numpy as np
import skia
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "_kit"))                                    # films/_kit
sys.path.insert(0, str(HERE))                                                    # facts.py, make_board.py
import kit                                                                       # noqa: E402
import facts as F                                                                # noqa: E402
import make_board as BOARD                                                       # noqa: E402
from kit import Timing, fit                                                      # noqa: E402
from engine import (SAMPLING, Board, Film, Item, ease_in_out, ease_out_back, ease_out_cubic, paint, ramp,  # noqa: E402
                    text_width)

# ------------------------------------------------------------------ the look
BG = (9, 11, 17)
DIM = (3, 4, 8)
INK = (246, 240, 226)
MUTE = (172, 180, 198)
JADE = (112, 232, 178)
JADE_D = (18, 84, 60)          # jade ink on paper
JADE_L = (226, 255, 238)
GOLD = (252, 200, 86)
GOLD_D = (104, 66, 8)          # gold ink on paper
GOLD_L = (255, 240, 196)
TAG = (238, 226, 198)          # manila tag
MOON = (196, 210, 238)
BAMBOO_J = (96, 168, 110)      # green bamboo (term)
BAMBOO_G = (226, 184, 82)      # golden bamboo (whole life)

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.08, 0.64        # a framed box sits between 8 % and 64 % of the height
LEFT_F, RIGHT_F = 0.06, 0.865    # ... and between 6 % and 86.5 % of the width

# ------------------------------------------------------------------ geography (world px, y down)
XT, XW, XA = 950.0, 2450.0, 1700.0            # the term path, the whole-life path, the age marks between them
PITCH = 200.0                                 # one stone = one year of age
STAGGER = 135.0                               # stones alternate left / right of the path's line
A0, A1 = F.AGE, F.PAID_UP_AGE                 # 30 .. 100
YEND = (F.END_AGE - A0) * PITCH               # 4000: the bar between the 49 and 50 stones


def age_y(a):
    """Centre of the stone for age a."""
    return (a - A0) * PITCH + PITCH / 2


ROCKS = [(-900.0, 7600.0, 300.0, 1), (4300.0, 4300.0, 380.0, 2), (-1200.0, 13300.0, 420.0, 3),
         (4400.0, 13900.0, 330.0, 4), (-4200.0, 12700.0, 360.0, 5), (7600.0, 16000.0, 460.0, 6),
         (9800.0, 4600.0, 400.0, 7), (-7300.0, 3400.0, 420.0, 8)]


# ------------------------------------------------------------------ helpers (as in films 120-125)
_CAP = {}


def cap_h(res, font, size):
    if font not in _CAP:
        f = res.font(font, 1000)
        _CAP[font] = -f.getPath(f.textToGlyphs("H")[0]).computeTightBounds().top() / 1000
    return _CAP[font] * size


def tw(res, text, size, font, track=0.0):
    return text_width(res, text, size, font, track)


def dtext(c, res, text, x, y, size, font, p, track=0.0, align="left"):
    f = res.font(font, size)
    widths = f.getWidths(f.textToGlyphs(text))
    gap = track * size
    total = sum(widths) + gap * (len(text) - 1)
    x0 = x - total / 2 if align == "center" else x - total if align == "right" else x
    if track == 0.0:
        c.drawString(text, x0, y, f, p)
        return total
    cx_ = x0
    for i, ch in enumerate(text):
        c.drawString(ch, cx_, y, f, p)
        cx_ += widths[i] + gap
    return total


def load_img(res, key, path, side):
    if key not in res.imgs:
        im = Image.open(path).convert("RGBA")
        if max(im.size) > side:
            im.thumbnail((side, side), Image.LANCZOS)
        arr = np.ascontiguousarray(np.asarray(im))
        res.imgs[key] = skia.Image.fromarray(arr, colorType=skia.ColorType.kRGBA_8888_ColorType,
                                             alphaType=skia.AlphaType.kUnpremul_AlphaType).withDefaultMipmaps()
    return res.imgs[key]


def tex(res, name, full):
    """A prep image at the size this render can show (full size at 1080 x 1920)."""
    side = int(min(full, max(256, full * res.scale / 0.28)))
    return load_img(res, f"{name}_{side}", res.prep / f"{name}.png", side)


def tile_rect(c, img, rect, tw_, ox=0.0, oy=0.0, p=None, th_=None):
    """Cover rect with copies of img, each tw_ world px wide (drawImageRect tiles, never an image shader)."""
    th_ = th_ or tw_ * img.height() / img.width()
    x0 = math.floor((rect.left() - ox) / tw_) * tw_ + ox
    y0 = math.floor((rect.top() - oy) / th_) * th_ + oy
    y = y0
    while y < rect.bottom():
        x = x0
        while x < rect.right():
            c.drawImageRect(img, skia.Rect.MakeXYWH(x, y, tw_ + 0.5, th_ + 0.5), SAMPLING, p)
            x += tw_
        y += th_


def col(c, a=255):
    return skia.Color(int(c[0]), int(c[1]), int(c[2]), int(max(0, min(255, a))))


def lin(x0, y0, x1, y1, cols, pos=None):
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(x0, y0), skia.Point(x1, y1)],
                                               [col(c[:3], c[3] if len(c) == 4 else 255) for c in cols], pos))
    return p


def rad(x, y, r, cols, pos=None):
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeRadial(skia.Point(x, y), max(1.0, r),
                                               [col(c[:3], c[3] if len(c) == 4 else 255) for c in cols], pos))
    return p


def mix(a, b, k):
    return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))


def tinted(rgb_mul, add=(0, 0, 0), a=1.0):
    p = skia.Paint()
    r, g, b = (v / 255.0 for v in rgb_mul)
    p.setColorFilter(skia.ColorFilters.Matrix([r, 0, 0, 0, add[0] / 255, 0, g, 0, 0, add[1] / 255,
                                               0, 0, b, 0, add[2] / 255, 0, 0, 0, a, 0]))
    return p


def rrect(x0, y0, x1, y1, r):
    return skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y1), r, r)


def blob(cx, cy, rx, ry, seed, n=14, amp=0.10, rot=0.0):
    """An irregular rounded outline (stones, rocks), smooth through its points."""
    rng = np.random.default_rng(seed)
    k = rng.uniform(1 - amp, 1 + amp, n)
    pts = []
    ca, sa = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    for i in range(n):
        a = 2 * math.pi * i / n
        # a squarish ellipse (superellipse) reads as a cut stone
        cxp = math.copysign(abs(math.cos(a)) ** 0.62, math.cos(a)) * rx * k[i]
        syp = math.copysign(abs(math.sin(a)) ** 0.62, math.sin(a)) * ry * k[i]
        pts.append((cx + cxp * ca - syp * sa, cy + cxp * sa + syp * ca))
    p = skia.Path()
    m = [((pts[i][0] + pts[(i + 1) % n][0]) / 2, (pts[i][1] + pts[(i + 1) % n][1]) / 2) for i in range(n)]
    p.moveTo(*m[-1])
    for i in range(n):
        p.quadTo(pts[i][0], pts[i][1], m[i][0], m[i][1])
    p.close()
    return p


def loop_sin(t, dur, cycles, ph=0.0):
    """A sine that runs a whole number of cycles over the film (so the last frame matches the first)."""
    return math.sin(2 * math.pi * cycles * t / dur + ph)


class It(Item):
    """Item with an AWAY window: away = (t_leave, t_back) fades it out from t_leave and brings it back from t_back."""
    away = None

    def fade(self, t):
        k = 1.0 if self.t_out is None else 1 - ramp(t, self.t_out, 0.4)
        if self.away:
            t0, t1 = self.away
            if t >= t0:
                k *= ramp(t, t1, 0.4) if (t1 is not None and t >= t1) else 1 - ramp(t, t0, 0.4)
        return k


# ------------------------------------------------------------------ the garden (board)
class Garden(Board):
    """Raked gravel everywhere; round each rock a patch of smoothed gravel with raked rings; the rocks, mossy."""

    def __init__(self):
        super().__init__("raked.png", tile=BOARD.RAKED_W)
        self.rocks = []
        for (x, y, r, seed) in ROCKS:
            self.rocks.append((x, y, r, blob(x, y, r, r * 0.82, seed, n=11, amp=0.16, rot=seed * 23.0),
                               blob(x - r * 0.15, y - r * 0.25, r * 0.55, r * 0.35, seed + 50, n=9, amp=0.25)))

    def draw(self, c, res, t):
        v = res.view
        tile_rect(c, tex(res, "raked", 1024), v, BOARD.RAKED_W, 0, 0, tinted((214, 218, 232)))
        for (x, y, r, path, moss) in self.rocks:
            R = r * 2.7
            if not skia.Rect.Intersects(skia.Rect.MakeLTRB(x - R, y - R, x + R, y + R), v):
                continue
            zone = skia.Path()
            zone.addCircle(x, y, R)
            c.save(); c.clipPath(zone, skia.ClipOp.kIntersect, True)
            tile_rect(c, tex(res, "gravel", 1024), v, BOARD.RAKED_W, 0, 0, tinted((214, 218, 232)))
            k = 0
            rr = r * 1.12
            while rr < R:
                c.drawCircle(x, y, rr, paint((8, 10, 16), 0.42, stroke=26))
                c.drawCircle(x - 9, y - 12, rr + 16, paint((150, 160, 182), 0.16, stroke=14))
                rr += 64
                k += 1
            c.restore()
            # the rings fade into the straight grooves: a soft edge of raked gravel over the outer rings
            c.save(); c.clipPath(zone, skia.ClipOp.kIntersect, True)
            ring = skia.Paint(AntiAlias=True)
            ring.setShader(skia.GradientShader.MakeRadial(skia.Point(x, y), R, [col((0, 0, 0), 0), col((0, 0, 0), 0), col((0, 0, 0), 255)], [0.0, 0.72, 1.0]))
            c.saveLayer(None, None)
            tile_rect(c, tex(res, "raked", 1024), zone.getBounds(), BOARD.RAKED_W, 0, 0, tinted((214, 218, 232)))
            ring.setBlendMode(skia.BlendMode.kDstIn)
            c.drawRect(zone.getBounds(), ring)
            c.restore()
            c.restore()
            # the rock
            sh = skia.Path(path)
            sh.offset(r * 0.12, r * 0.16)
            c.drawPath(sh, paint((0, 0, 0), 0.55, blur=r * 0.12))
            c.save(); c.clipPath(path, skia.ClipOp.kIntersect, True)
            tile_rect(c, tex(res, "granite", 512), path.getBounds(), BOARD.GRANITE_W, 0, 0, tinted((120, 124, 140)))
            c.drawPath(path, lin(x - r, y - r, x + r, y + r, [(200, 210, 240, 70), (0, 0, 0, 0), (0, 0, 0, 150)], [0.0, 0.45, 1.0]))
            c.save(); c.clipPath(moss, skia.ClipOp.kIntersect, True)
            tile_rect(c, tex(res, "moss", 512), moss.getBounds(), BOARD.MOSS_W, 0, 0, tinted((150, 170, 150)))
            c.restore()
            c.restore()
            c.drawPath(path, paint((10, 12, 18), 0.6, stroke=10))


# ------------------------------------------------------------------ the paths
class Path(It):
    """One stepping-stone path: a stone per year of age (30 .. 100). light(a, t) in 0..1 lights stone a in rgb."""
    z = 10

    def __init__(self, x, rgb, seed, light):
        super().__init__(-5.0, None, None, True)
        self.x, self.rgb, self.light = x, rgb, light
        rng = np.random.default_rng(seed)
        self.stones = []
        for a in range(A0, A1 + 1):
            side = -1 if (a + seed) % 2 else 1                   # stepping stones: left foot, right foot
            cx = x + side * STAGGER + float(rng.uniform(-22, 22))
            cy = age_y(a) + float(rng.uniform(-8, 8))
            w, h = float(rng.uniform(360, 430)), float(rng.uniform(150, 176))
            rot = float(rng.uniform(-9, 9))
            self.stones.append((a, cx, cy, blob(cx, cy, w / 2, h / 2, seed * 1000 + a, n=12, amp=0.10, rot=rot), w, h))

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 700, age_y(A0) - 400, self.x + 700, age_y(A1) + 400)

    def draw(self, c, res, t):
        v = res.view
        lo, hi = v.top() - 300, v.bottom() + 300
        lit = [self.light(a, t) for (a, *_) in self.stones]
        # one soft band of light under the lit stretch (reads from far away)
        on = [i for i, L in enumerate(lit) if L > 0.01]
        if on:
            y0 = self.stones[on[0]][2] - 140
            i1 = on[-1]
            y1 = self.stones[i1][2] - 140 + 280 * lit[i1]
            c.drawRRect(rrect(self.x - 560, y0, self.x + 560, max(y0 + 1, y1), 400), paint(self.rgb, 0.07, blur=260))
        gran = tex(res, "granite", 512)
        for (a, cx, cy, path, w, h), L in zip(self.stones, lit):
            if not (lo < cy < hi):
                continue
            sh = skia.Path(path)
            sh.offset(18, 24)
            c.drawPath(sh, paint((0, 0, 0), 0.55, blur=16))
            if L > 0.01:
                c.drawOval(skia.Rect.MakeLTRB(cx - w * 0.95, cy - h * 1.35, cx + w * 0.95, cy + h * 1.35), paint(self.rgb, 0.38 * L, blur=80))
            b = 0.62 + 0.55 * L
            c.save(); c.clipPath(path, skia.ClipOp.kIntersect, True)
            tile_rect(c, gran, path.getBounds(), BOARD.GRANITE_W, (a * 173) % 900, (a * 311) % 900,
                      tinted((150 * b, 154 * b, 168 * b)))
            if L > 0.01:
                p = paint(self.rgb, 0.24 * L)
                p.setBlendMode(skia.BlendMode.kScreen)
                c.drawPath(path, p)
            c.drawPath(path, lin(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, [(210, 220, 250, 60), (0, 0, 0, 0), (0, 0, 0, 110)], [0.0, 0.5, 1.0]))
            c.restore()
            c.drawPath(path, paint((30, 48, 30), 0.55, stroke=14, blur=5))          # a little moss at the edge
            if L > 0.01:
                c.drawPath(path, paint(mix(self.rgb, (255, 255, 255), 0.4), 0.55 * L, stroke=7))


class AgeMarks(It):
    """The age, carved in the gravel between the two paths, every ten years; small dots every five."""
    z = 12

    def __init__(self):
        super().__init__(-5.0, None, None, False)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(XA - 600, -600, XA + 600, age_y(A1) + 400)

    def draw(self, c, res, t):
        size = 230.0
        ch = cap_h(res, "fig", size)
        for a in range(A0, A1 + 1, 5):
            y = age_y(a)
            if a % 10:
                c.drawCircle(XA, y, 22, paint(MUTE, 0.55))
                continue
            s = str(a)
            dtext(c, res, s, XA, y + ch / 2, size, "fig", paint((0, 0, 0), 0.7, blur=40), 0.0, "center")
            dtext(c, res, s, XA, y + ch / 2, size, "fig", paint(MUTE, 0.92), 0.0, "center")
        dtext(c, res, "AGE", XA, age_y(A0) - 270, 150, "noteb", paint((0, 0, 0), 0.7, blur=30), 0.12, "center")
        dtext(c, res, "AGE", XA, age_y(A0) - 270, 150, "noteb", paint(MUTE, 0.9), 0.12, "center")


# ------------------------------------------------------------------ the lanterns and their light
class Pool(It):
    """A lantern's light on the gravel (added light, so it warms whatever is under it)."""
    z = 14

    def __init__(self, x, y, rx, ry, rgb, strength, dur, cycles=7, ph=0.0):
        super().__init__(-5.0, None, None, False)
        self.x, self.y, self.rx, self.ry, self.rgb, self.s, self.dur, self.cyc, self.ph = x, y, rx, ry, rgb, strength, dur, cycles, ph

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.rx, self.y - self.ry, self.x + self.rx, self.y + self.ry)

    def draw(self, c, res, t):
        k = self.s * (1 + 0.035 * loop_sin(t, self.dur, self.cyc, self.ph) + 0.02 * loop_sin(t, self.dur, self.cyc * 3 + 2, self.ph))
        c.save()
        c.translate(self.x, self.y); c.scale(1.0, self.ry / self.rx)
        p = rad(0, 0, self.rx, [(*self.rgb, int(150 * k)), (*self.rgb, int(60 * k)), (*self.rgb, 0)], [0.0, 0.45, 1.0])
        p.setBlendMode(skia.BlendMode.kPlus)
        c.drawCircle(0, 0, self.rx, p)
        c.restore()


def bamboo_pole(c, x, y0, y1, w, rgb, seg=340.0):
    """A vertical bamboo pole from y0 (top) to y1 (bottom), nodes every seg."""
    c.drawRect(skia.Rect.MakeLTRB(x - w / 2, y0, x + w / 2, y1),
               lin(x - w / 2, 0, x + w / 2, 0, [mix(rgb, (0, 0, 0), 0.55), mix(rgb, (255, 255, 255), 0.15), rgb, mix(rgb, (0, 0, 0), 0.6)], [0.0, 0.3, 0.6, 1.0]))
    y = y1 - seg
    while y > y0 + 30:
        c.drawRect(skia.Rect.MakeLTRB(x - w / 2 - 4, y - 7, x + w / 2 + 4, y + 7), paint(mix(rgb, (0, 0, 0), 0.6), 0.95))
        c.drawRect(skia.Rect.MakeLTRB(x - w / 2 - 4, y - 14, x + w / 2 + 4, y - 7), paint(mix(rgb, (255, 255, 255), 0.25), 0.7))
        y -= seg


class PaperLantern(It):
    """TERM: a round paper lantern glowing jade, hanging from a bamboo crook, "$1M" painted on its paper."""
    z = 30

    def __init__(self, cx, cy, w, h, pole_x, ground_y, dur):
        super().__init__(-5.0, None, None, False)
        self.cx, self.cy, self.w, self.h, self.px, self.gy, self.dur = cx, cy, w, h, pole_x, ground_y, dur
        self.top = cy - h / 2 - 420

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.px - 1500, self.top - 1500, self.cx + self.w / 2 + 1500, self.gy + 600)

    def body(self):
        p = skia.Path()
        p.addOval(skia.Rect.MakeLTRB(self.cx - self.w / 2, self.cy - self.h / 2, self.cx + self.w / 2, self.cy + self.h / 2))
        return p

    def draw(self, c, res, t):
        cx, cy, w, h = self.cx, self.cy, self.w, self.h
        k = 1 + 0.04 * loop_sin(t, self.dur, 7, 0.3) + 0.025 * loop_sin(t, self.dur, 23, 1.1)
        sway = 0.9 * loop_sin(t, self.dur, 4, 0.5)
        # the pole's shadow on the gravel, the pole, the arm
        c.drawOval(skia.Rect.MakeLTRB(self.px - 120, self.gy - 40, self.px + 260, self.gy + 60), paint((0, 0, 0), 0.6, blur=30))
        bamboo_pole(c, self.px, self.top, self.gy, 66, (88, 104, 62))
        c.drawRect(skia.Rect.MakeLTRB(self.px - 30, self.top - 26, cx + 60, self.top + 26),
                   lin(0, self.top - 26, 0, self.top + 26, [(120, 136, 84), (70, 84, 48)]))
        # glow halo
        halo = rad(cx, cy, h * 1.55, [(*JADE, int(120 * k)), (*JADE, int(40 * k)), (*JADE, 0)], [0.0, 0.4, 1.0])
        halo.setBlendMode(skia.BlendMode.kPlus)
        c.drawCircle(cx, cy, h * 1.55, halo)
        c.save()
        c.rotate(sway, cx, self.top)
        c.drawLine(cx, self.top, cx, cy - h / 2 - 40, paint((40, 30, 20), 1.0, stroke=10))
        body = self.body()
        c.drawPath(body, rad(cx - w * 0.08, cy - h * 0.05, h * 0.62,
                             [mix(JADE_L, (255, 255, 255), 0.2 * (k - 1) * 10), JADE_L, mix(JADE, JADE_L, 0.35), mix(JADE, (20, 70, 50), 0.45)],
                             [0.0, 0.3, 0.72, 1.0]))
        c.save(); c.clipPath(body, skia.ClipOp.kIntersect, True)
        for i in range(1, 12):                       # the paper's ribs, curving with the body
            yy = cy - h / 2 + h * i / 12
            half = w / 2 * math.sqrt(max(0.0, 1 - ((yy - cy) / (h / 2)) ** 2))
            pth = skia.Path()
            pth.moveTo(cx - half, yy - 18)
            pth.quadTo(cx, yy + 34, cx + half, yy - 18)
            c.drawPath(pth, paint((30, 90, 64), 0.30, stroke=9))
        c.drawRect(skia.Rect.MakeLTRB(cx - w / 2, cy - h / 2, cx - w * 0.30, cy + h / 2), paint((10, 50, 36), 0.18, blur=40))
        c.drawRect(skia.Rect.MakeLTRB(cx + w * 0.30, cy - h / 2, cx + w / 2, cy + h / 2), paint((10, 50, 36), 0.24, blur=40))
        c.restore()
        s = h * 0.27
        ch = cap_h(res, "head", s)
        dtext(c, res, F.LANTERN_TXT, cx, cy + ch / 2, s, "head", paint(JADE_D, 0.88), 0.0, "center")
        # caps and tassel
        for (yy, ww) in ((cy - h / 2 + 10, w * 0.46), (cy + h / 2 - 10, w * 0.40)):
            c.drawRRect(rrect(cx - ww / 2, yy - 42, cx + ww / 2, yy + 42, 16), lin(0, yy - 42, 0, yy + 42, [(70, 44, 26), (36, 22, 12)]))
        c.drawLine(cx, cy + h / 2 + 30, cx, cy + h / 2 + 140, paint((24, 70, 50), 1.0, stroke=12))
        tas = skia.Path()
        tas.moveTo(cx - 34, cy + h / 2 + 140); tas.lineTo(cx + 34, cy + h / 2 + 140); tas.lineTo(cx + 46, cy + h / 2 + 330)
        tas.lineTo(cx - 46, cy + h / 2 + 330); tas.close()
        c.drawPath(tas, lin(0, cy + h / 2 + 140, 0, cy + h / 2 + 330, [(40, 120, 86), (14, 50, 36)]))
        c.restore()


class StoneLantern(It):
    """WHOLE LIFE: a granite lantern (plinth, shaft, platform, fire box, roof, finial); gold light in its window with
    "$1M" on the paper screen."""
    z = 30

    def __init__(self, cx, base_y, dur, s=1.0):
        super().__init__(-5.0, None, None, False)
        self.cx, self.by, self.dur, self.s = cx, base_y, dur, s
        y = base_y
        S = s
        parts = []
        for (w, h, kind) in ((900, 210, "plinth"), (330, 600, "shaft"), (800, 150, "platform"), (600, 520, "box")):
            parts.append((kind, cx - w * S / 2, y - h * S, cx + w * S / 2, y))
            y -= h * S
        self.parts = parts
        self.box = parts[3]
        self.roof_y = y
        self.top = y - 330 * S - 230 * S

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.cx - 1700, self.top - 1500, self.cx + 1700, self.by + 600)

    def window(self):
        x0, y0, x1, y1 = self.box[1:]
        m = (x1 - x0) * 0.2
        return x0 + m, y0 + (y1 - y0) * 0.17, x1 - m, y1 - (y1 - y0) * 0.17

    def stone(self, c, res, path, light_side=-1):
        b = path.getBounds()
        c.save(); c.clipPath(path, skia.ClipOp.kIntersect, True)
        tile_rect(c, tex(res, "granite", 512), b, BOARD.GRANITE_W, 120, 340, tinted((150, 152, 166)))
        c.drawRect(b, lin(b.left(), 0, b.right(), 0, [(255, 236, 190, 46), (0, 0, 0, 0), (0, 0, 0, 150)], [0.0, 0.45, 1.0]))
        c.restore()
        c.drawPath(path, paint((12, 12, 16), 0.65, stroke=9))

    def draw(self, c, res, t):
        S = self.s
        cx = self.cx
        k = 1 + 0.035 * loop_sin(t, self.dur, 6, 1.7) + 0.02 * loop_sin(t, self.dur, 19, 0.4)
        c.drawOval(skia.Rect.MakeLTRB(cx - 560 * S, self.by - 80, cx + 700 * S, self.by + 120), paint((0, 0, 0), 0.6, blur=40))
        wx0, wy0, wx1, wy1 = self.window()
        wcx, wcy = (wx0 + wx1) / 2, (wy0 + wy1) / 2
        halo = rad(wcx, wcy, 1500 * S, [(*GOLD, int(120 * k)), (*GOLD, int(40 * k)), (*GOLD, 0)], [0.0, 0.38, 1.0])
        halo.setBlendMode(skia.BlendMode.kPlus)
        c.drawCircle(wcx, wcy, 1500 * S, halo)
        for (kind, x0, y0, x1, y1) in self.parts:
            p = skia.Path()
            if kind == "shaft":
                p.moveTo(x0 + 20, y0); p.lineTo(x1 - 20, y0); p.lineTo(x1, y1); p.lineTo(x0, y1); p.close()
            else:
                p.addRRect(rrect(x0, y0, x1, y1, 22))
            self.stone(c, res, p)
            if kind == "box":
                c.drawRect(skia.Rect.MakeLTRB(wx0 - 14, wy0 - 14, wx1 + 14, wy1 + 14), paint((0, 0, 0), 0.8))
                c.drawRect(skia.Rect.MakeLTRB(wx0, wy0, wx1, wy1),
                           rad(wcx, wcy, (wx1 - wx0) * 0.75, [mix(GOLD_L, (255, 255, 255), 0.3), GOLD_L, mix(GOLD, GOLD_L, 0.2)], [0.0, 0.45, 1.0]))
                c.drawLine(wcx, wy0, wcx, wy1, paint(GOLD_D, 0.22, stroke=8))       # the paper screen's frame
                c.drawLine(wx0, wcy - (wy1 - wy0) * 0.28, wx1, wcy - (wy1 - wy0) * 0.28, paint(GOLD_D, 0.18, stroke=8))
                s = (wx1 - wx0) * 0.42
                ch = cap_h(res, "head", s)
                dtext(c, res, F.LANTERN_TXT, wcx, wcy + ch / 2 + 22, s, "head", paint(GOLD_D, 0.9), 0.0, "center")
        # roof: a wide cap with upturned corners
        ry = self.roof_y
        rw, rh = 1180 * S, 330 * S
        roof = skia.Path()
        roof.moveTo(cx - rw / 2, ry - 30 * S)
        roof.quadTo(cx - rw * 0.36, ry - rh * 0.25, cx - rw * 0.2, ry - rh * 0.55)
        roof.quadTo(cx, ry - rh * 1.02, cx + rw * 0.2, ry - rh * 0.55)
        roof.quadTo(cx + rw * 0.36, ry - rh * 0.25, cx + rw / 2, ry - 30 * S)
        roof.quadTo(cx + rw * 0.45, ry + 40 * S, cx + rw * 0.3, ry + 30 * S)
        roof.lineTo(cx - rw * 0.3, ry + 30 * S)
        roof.quadTo(cx - rw * 0.45, ry + 40 * S, cx - rw / 2, ry - 30 * S)
        roof.close()
        self.stone(c, res, roof)
        c.drawPath(roof, lin(0, ry - rh, 0, ry + 30, [(220, 230, 255, 40), (0, 0, 0, 0)]))
        fy = ry - rh * 0.9
        fin = skia.Path()
        fin.addOval(skia.Rect.MakeLTRB(cx - 95 * S, fy - 230 * S, cx + 95 * S, fy))
        self.stone(c, res, fin)
        # warm light spilling on the stone round the window
        sp = rad(wcx, wcy, 700 * S, [(*GOLD, int(70 * k)), (*GOLD, 0)])
        sp.setBlendMode(skia.BlendMode.kPlus)
        c.drawCircle(wcx, wcy, 700 * S, sp)


class Tag(It):
    """A manila price tag on a string: name, figure, per month. Sways a little (whole cycles over the film)."""
    z = 40

    def __init__(self, ax, ay, cx, cy, w, h, name, figure, sub, ink, dur, ph=0.0):
        super().__init__(-5.0, None, None, False)
        self.ax, self.ay, self.cx, self.cy, self.w, self.h = ax, ay, cx, cy, w, h
        self.name, self.figure, self.sub, self.ink, self.dur, self.ph = name, figure, sub, ink, dur, ph

    def bounds(self, res):
        return skia.Rect.MakeLTRB(min(self.ax, self.cx - self.w) - 300, min(self.ay, self.cy - self.h) - 300,
                                  max(self.ax, self.cx + self.w) + 300, self.cy + self.h + 300)

    def boxes(self, res):
        """Text boxes (for the edge check)."""
        x0, y0, x1, y1 = self.cx - self.w / 2, self.cy - self.h / 2, self.cx + self.w / 2, self.cy + self.h / 2
        return [(x0 + 60, y0 + 120, x1 - 60, y1 - 60)]

    def draw(self, c, res, t):
        x0, y0, x1, y1 = self.cx - self.w / 2, self.cy - self.h / 2, self.cx + self.w / 2, self.cy + self.h / 2
        hole = (self.cx, y0 + 95)
        rot = 1.1 * loop_sin(t, self.dur, 3, self.ph)
        c.save()
        c.rotate(rot, self.ax, self.ay)
        st = skia.Path()
        st.moveTo(self.ax, self.ay)
        st.quadTo((self.ax + hole[0]) / 2 + 40, (self.ay + hole[1]) / 2, hole[0], hole[1])
        c.drawPath(st, paint((30, 24, 18), 0.95, stroke=9))
        cut = 120
        tg = skia.Path()
        tg.moveTo(x0 + cut, y0); tg.lineTo(x1 - cut, y0); tg.lineTo(x1, y0 + cut); tg.lineTo(x1, y1 - 30)
        tg.quadTo(x1, y1, x1 - 30, y1); tg.lineTo(x0 + 30, y1); tg.quadTo(x0, y1, x0, y1 - 30); tg.lineTo(x0, y0 + cut); tg.close()
        sh = skia.Path(tg)
        sh.offset(30, 40)
        c.drawPath(sh, paint((0, 0, 0), 0.6, blur=36))
        c.drawPath(tg, lin(0, y0, 0, y1, [mix(TAG, (255, 255, 255), 0.25), TAG, mix(TAG, (120, 100, 70), 0.25)]))
        c.drawPath(tg, paint((120, 98, 64), 0.8, stroke=8))
        c.drawCircle(hole[0], hole[1], 46, paint((160, 130, 90), 1.0))
        c.drawCircle(hole[0], hole[1], 26, paint((20, 16, 12), 1.0))
        # the type
        s1 = self.h * 0.135
        dtext(c, res, self.name, self.cx, y0 + self.h * 0.34, s1, "noteb", paint(self.ink, 0.95), 0.08, "center")
        s2 = min(self.h * 0.40, fit(res, self.figure, self.w * 0.86, "fig"))
        ch = cap_h(res, "fig", s2)
        dtext(c, res, self.figure, self.cx, y0 + self.h * 0.40 + ch + self.h * 0.03, s2, "fig", paint(self.ink, 1.0), 0.0, "center")
        s3 = self.h * 0.115
        dtext(c, res, self.sub, self.cx, y1 - self.h * 0.07, s3, "noteb", paint(mix(self.ink, TAG, 0.25), 0.95), 0.1, "center")
        c.restore()


# ------------------------------------------------------------------ type
class Label(It):
    """Type on the gravel: a dark halo behind it. Rises in at t_in. A figure may wait in a placeholder slot (a dim
    dashed box with three dots) from t_in until t_land, when it lands whole with a small pop and a flash; it never
    shows any other number."""
    z = 70

    def __init__(self, text, x, y, size, font="head", rgb=INK, t_in=-5.0, align="left", track=0.02, glow=0.0,
                 t_land=None, halo=0.85, max_w=None, sound=None, rise=True, frame_rel=None):
        super().__init__(t_in, None, None, True)
        self.text, self.x, self.y, self.size, self.font, self.rgb = text, x, y, size, font, rgb
        self.align, self.track, self.glow, self.t_land, self.halo, self.sound, self.rise = align, track, glow, t_land, halo, sound, rise
        self.max_w = max_w

    def sz(self, res):
        if self.max_w:
            return min(self.size, self.max_w / max(1e-6, tw(res, self.text, 1000, self.font, self.track)) * 1000)
        return self.size

    def box(self, res):
        s = self.sz(res)
        w = tw(res, self.text, s, self.font, self.track)
        x0 = self.x - (w / 2 if self.align == "center" else w if self.align == "right" else 0)
        desc = 0.22 if any(ch in self.text for ch in "gjpqy,") else 0.04
        return x0, self.y - cap_h(res, self.font, s) * (1.08 if any(ch in self.text for ch in "$?✓") else 1.0), x0 + w, self.y + s * desc

    def bounds(self, res):
        x0, y0, x1, y1 = self.box(res)
        return skia.Rect.MakeLTRB(x0 - 900, y0 - 900, x1 + 900, y1 + 900)

    def cues(self):
        out = []
        if self.t_land is not None and self.t_land > 0:
            out.append((self.sound or "pop", self.t_land, 0.16, {}))
        elif self.sound and self.t_in > 0:
            out.append((self.sound, self.t_in, 0.08, {}))
        return out

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        s = self.sz(res)
        dy = 0.0
        if self.t_in > 0 and self.t_land is None:
            u = (t - self.t_in) / 0.3
            if u < 1:
                a *= max(0.0, u)
                dy = 0.08 * s * (1 - ease_out_cubic(max(0.0, u))) if self.rise else 0.0
        if self.t_land is not None and t < self.t_land:
            x0, y0, x1, y1 = self.box(res)
            if self.t_in > 0:
                a *= min(1.0, max(0.0, (t - self.t_in) / 0.3))
            if a <= 0.01:
                return
            ch = y1 - y0
            p = paint(MUTE, 0.40 * a, stroke=max(8.0, s * 0.025))
            p.setPathEffect(skia.DashPathEffect.Make([s * 0.12, s * 0.08], 0))
            c.drawRRect(rrect(x0, y0 - ch * 0.08, x1, y1 + ch * 0.04, s * 0.1), p)
            cy = (y0 + y1) / 2
            for k in (-1, 0, 1):
                c.drawCircle((x0 + x1) / 2 + k * s * 0.22, cy, s * 0.045, paint(MUTE, 0.6 * a))
            return
        sc = 1.0
        flash = 0.0
        if self.t_land is not None and t < self.t_land + 0.25:
            u = (t - self.t_land) / 0.25
            sc = 1.12 - 0.12 * ease_out_cubic(u)
            flash = 1 - u
        x0, y0, x1, y1 = self.box(res)
        c.save()
        if sc != 1.0:
            cx_, cy_ = (x0 + x1) / 2, (y0 + y1) / 2
            c.translate(cx_, cy_); c.scale(sc, sc); c.translate(-cx_, -cy_)
        y = self.y + dy
        if self.halo > 0:
            dtext(c, res, self.text, self.x, y, s, self.font, paint((0, 0, 0), self.halo * a, blur=s * 0.22), self.track, self.align)
        if self.glow > 0:
            dtext(c, res, self.text, self.x, y, s, self.font, paint(self.rgb, self.glow * 0.5 * a, blur=s * 0.12), self.track, self.align)
        dtext(c, res, self.text, self.x, y, s, self.font, paint(self.rgb, a), self.track, self.align)
        if flash > 0:
            dtext(c, res, self.text, self.x, y, s, self.font, paint((255, 255, 255), 0.6 * flash * a, blur=s * 0.08), self.track, self.align)
        c.restore()


# ------------------------------------------------------------------ the garden sign
class Sign(It):
    """A weathered cedar sign on two posts. Rises in at t_in."""
    z = 50

    def __init__(self, x0, y0, x1, y1, t_in, ground):
        super().__init__(t_in, None, None, True)
        self.r = (x0, y0, x1, y1)
        self.ground = ground

    def bounds(self, res):
        x0, y0, x1, y1 = self.r
        return skia.Rect.MakeLTRB(x0 - 400, y0 - 400, x1 + 400, self.ground + 400)

    def cues(self):
        return [("pop", self.t_in, 0.12, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        a = self.fade(t) * min(1.0, max(0.0, (t - self.t_in) / 0.3))
        if a <= 0.01:
            return
        x0, y0, x1, y1 = self.r
        dy = 80 * (1 - ease_out_cubic(min(1.0, max(0.0, (t - self.t_in) / 0.35))))
        c.saveLayerAlpha(None, int(255 * a))
        c.translate(0, dy)
        for px in (x0 + 420, x1 - 420):
            c.drawOval(skia.Rect.MakeLTRB(px - 140, self.ground - 40, px + 220, self.ground + 60), paint((0, 0, 0), 0.6, blur=30))
            c.drawRect(skia.Rect.MakeLTRB(px - 70, y1 - 50, px + 70, self.ground),
                       lin(px - 70, 0, px + 70, 0, [(64, 44, 30), (96, 70, 48), (40, 28, 18)]))
        bd = rrect(x0, y0, x1, y1, 40)
        sh = skia.RRect(bd)
        sh.offset(40, 60)
        c.drawRRect(sh, paint((0, 0, 0), 0.65, blur=60))
        c.save(); c.clipRRect(bd, skia.ClipOp.kIntersect, True)
        tile_rect(c, tex(res, "cedar", 1024), bd.rect(), BOARD.CEDAR_W, x0, y0, tinted((150, 140, 132)))
        c.drawRect(bd.rect(), lin(x0, y0, x1, y1, [(255, 230, 190, 30), (0, 0, 0, 40), (0, 0, 0, 120)], [0.0, 0.5, 1.0]))
        c.restore()
        c.drawRRect(bd, paint((24, 16, 10), 0.9, stroke=22))
        inner = rrect(x0 + 70, y0 + 70, x1 - 70, y1 - 70, 26)
        c.drawRRect(inner, paint((214, 190, 150), 0.22, stroke=8))
        c.restore()


# ------------------------------------------------------------------ lamp-oil drops (line 3)
def drop_path(cx, cy, w, h):
    """A teardrop: point up, round at the bottom; (cx, cy) = centre of the round part."""
    r = w / 2
    p = skia.Path()
    top = cy - h + r
    p.moveTo(cx, top)
    p.cubicTo(cx + r * 0.25, top + (h - r) * 0.45, cx + r, cy - r * 0.55, cx + r, cy)
    p.arcTo(skia.Rect.MakeLTRB(cx - r, cy - r, cx + r, cy + r), 0, 180, False)
    p.cubicTo(cx - r, cy - r * 0.55, cx - r * 0.25, top + (h - r) * 0.45, cx, top)
    p.close()
    return p


class Drops(It):
    """Drops of lamp oil, to scale (1 drop = one term premium): each falls in at its time; `fill` < 1 fills a drop
    only partly, from the bottom."""
    z = 45

    def __init__(self, drops, w=250.0, h=360.0):
        super().__init__(min(d[4] for d in drops) - 0.3, None, None, True)
        self.drops, self.w, self.h = drops, w, h       # (x, y, rgb, fill, t)

    def bounds(self, res):
        xs = [d[0] for d in self.drops]
        ys = [d[1] for d in self.drops]
        return skia.Rect.MakeLTRB(min(xs) - 600, min(ys) - 900, max(xs) + 600, max(ys) + 600)

    def cues(self):
        return [("tick", d[4] + 0.16, 0.07 if i else 0.12, {}) for i, d in enumerate(self.drops) if d[4] > 0]

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        for (x, y, rgb, fill, t0) in self.drops:
            if t < t0:
                continue
            u = min(1.0, (t - t0) / 0.18)
            yy = y - 320 * (1 - u * u)
            sq = 1.0 if u < 1 else 1 + 0.12 * math.exp(-(t - t0 - 0.18) * 18) * math.sin((t - t0 - 0.18) * 40)
            p = drop_path(x, yy, self.w * sq, self.h / sq)
            c.drawPath(p, paint(rgb, 0.30 * a * u, blur=60))
            if fill >= 1:
                c.drawPath(p, rad(x - self.w * 0.15, yy - self.h * 0.1, self.h * 0.7, [mix(rgb, (255, 255, 255), 0.55), rgb, mix(rgb, (0, 0, 0), 0.35)], [0.0, 0.45, 1.0]))
            else:
                c.drawPath(p, paint(rgb, 0.26 * a))
                top = yy + self.w / 2 - (self.h * fill)
                c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True)
                c.clipRect(skia.Rect.MakeLTRB(x - self.w, top, x + self.w, yy + self.w), skia.ClipOp.kIntersect, True)
                c.drawPath(p, rad(x - self.w * 0.15, yy - self.h * 0.1, self.h * 0.7, [mix(rgb, (255, 255, 255), 0.55), rgb, mix(rgb, (0, 0, 0), 0.35)], [0.0, 0.45, 1.0]))
                c.restore()
                c.drawLine(x - self.w * 0.46, top, x + self.w * 0.46, top, paint(mix(rgb, (255, 255, 255), 0.5), 0.8 * a, stroke=8))
                c.drawPath(p, paint(rgb, 0.9 * a, stroke=10))
            c.drawCircle(x - self.w * 0.18, yy - self.w * 0.12, self.w * 0.09, paint((255, 255, 255), 0.55 * a))


# ------------------------------------------------------------------ bamboo (lines 7-9)
class Bamboo(It):
    """A bamboo culm that grows to `segs` segments (each seg_h world px = $10,000) between t0 and t1; a flat cut at the
    top; nodes at every segment."""
    z = 40

    def __init__(self, x, base_y, segs, seg_h, w, rgb, t0, t1, leaves=()):
        super().__init__(t0 - 0.2, None, None, True)
        self.x, self.by, self.segs, self.sh, self.w, self.rgb, self.t0, self.t1 = x, base_y, segs, seg_h, w, rgb, t0, t1
        self.leaves = leaves          # (node index, side, length)

    def height(self, t):
        u = min(1.0, max(0.0, (t - self.t0) / max(1e-6, self.t1 - self.t0)))
        return self.segs * self.sh * (1 - (1 - u) ** 2.4)

    def top(self, t=1e9):
        return self.by - self.height(t)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 900, self.by - self.segs * self.sh - 600, self.x + 900, self.by + 400)

    def cues(self):
        return [("slide", self.t0, 0.22, {})]

    def draw(self, c, res, t):
        a = self.fade(t)
        h = self.height(t)
        if a <= 0.01 or h <= 1:
            return
        x, w, rgb = self.x, self.w, self.rgb
        top = self.by - h
        c.drawOval(skia.Rect.MakeLTRB(x - w, self.by - 50, x + w * 1.6, self.by + 70), paint((0, 0, 0), 0.6 * a, blur=30))
        c.drawRect(skia.Rect.MakeLTRB(x - w * 1.6, top, x + w * 1.6, self.by), paint(rgb, 0.10 * a, blur=120))
        body = lin(x - w / 2, 0, x + w / 2, 0, [mix(rgb, (0, 0, 0), 0.6), mix(rgb, (255, 255, 255), 0.25), rgb, mix(rgb, (0, 0, 0), 0.55)], [0.0, 0.28, 0.6, 1.0])
        body.setAlphaf(a)
        c.drawRect(skia.Rect.MakeLTRB(x - w / 2, top, x + w / 2, self.by), body)
        n = int(h / self.sh)
        for i in range(1, n + 1):
            y = self.by - i * self.sh
            if y < top + 4:
                break
            c.drawRRect(rrect(x - w / 2 - 10, y - 12, x + w / 2 + 10, y + 12, 10), paint(mix(rgb, (0, 0, 0), 0.5), 0.95 * a))
            c.drawRect(skia.Rect.MakeLTRB(x - w / 2 - 10, y - 26, x + w / 2 + 10, y - 12), paint(mix(rgb, (255, 255, 255), 0.35), 0.6 * a))
        for (ni, side, ln) in self.leaves:
            y = self.by - ni * self.sh
            if y < top + 40:
                continue
            for j, ang in enumerate((-28, 6, 30)):
                lp = skia.Path()
                lx = x + side * w / 2
                ex = lx + side * ln * math.cos(math.radians(ang))
                ey = y - 20 + ln * math.sin(math.radians(ang)) * 0.6
                lp.moveTo(lx, y - 20)
                lp.quadTo((lx + ex) / 2, (y + ey) / 2 - 90, ex, ey)
                lp.quadTo((lx + ex) / 2, (y + ey) / 2 + 40, lx, y - 20)
                c.drawPath(lp, paint(mix(rgb, (20, 60, 30), 0.55), 0.85 * a))
        # the cut top
        c.drawOval(skia.Rect.MakeLTRB(x - w / 2, top - 22, x + w / 2, top + 22), paint(mix(rgb, (255, 255, 255), 0.45), a))
        c.drawOval(skia.Rect.MakeLTRB(x - w / 2 + 26, top - 11, x + w / 2 - 26, top + 11), paint(mix(rgb, (0, 0, 0), 0.4), a))


# ------------------------------------------------------------------ marks on the paths
class Light(It):
    """A horizontal bar of light across a path (the term cover ends here)."""
    z = 22

    def __init__(self, x, y, w, rgb, t_in):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.w, self.rgb = x, y, w, rgb

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w, self.y - 500, self.x + self.w, self.y + 500)

    def cues(self):
        return [("impact", self.t_in, 0.22, {})]

    def draw(self, c, res, t):
        a = self.fade(t)
        if t < self.t_in or a <= 0.01:
            return
        u = min(1.0, (t - self.t_in) / 0.25)
        half = self.w / 2 * ease_out_cubic(u)
        flash = max(0.0, 1 - (t - self.t_in) / 0.5)
        c.drawRRect(rrect(self.x - half, self.y - 22, self.x + half, self.y + 22, 22), paint(self.rgb, (0.5 + 0.5 * flash) * a, blur=50))
        c.drawRRect(rrect(self.x - half, self.y - 13, self.x + half, self.y + 13, 13), paint(mix(self.rgb, (255, 255, 255), 0.5), a))


class Bracket(It):
    """A vertical bracket beside a path, drawn on from y0 to y1 between t_in and t_in + dur; ticks point to the path."""
    z = 24

    def __init__(self, x, y0, y1, rgb, t_in, dur=0.5, side=1, tick=120.0, width=16.0):
        super().__init__(t_in, None, None, True)
        self.x, self.y0, self.y1, self.rgb, self.dur, self.side, self.tick, self.wd = x, y0, y1, rgb, dur, side, tick, width
        self.t_draw = t_in

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 300, self.y0 - 300, self.x + 300, self.y1 + 300)

    def draw(self, c, res, t):
        a = self.fade(t)
        if t < self.t_in or a <= 0.01:
            return
        u = ease_in_out(min(1.0, (t - self.t_in) / max(1e-6, self.dur)))
        ye = self.y0 + (self.y1 - self.y0) * u
        p = paint(self.rgb, 0.95 * a, stroke=self.wd)
        p.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawLine(self.x, self.y0, self.x, ye, paint(self.rgb, 0.35 * a, stroke=self.wd * 3, blur=20))
        c.drawLine(self.x, self.y0, self.x + self.side * self.tick, self.y0, p)
        c.drawLine(self.x, self.y0, self.x, ye, p)
        if u >= 1:
            c.drawLine(self.x, self.y1, self.x + self.side * self.tick, self.y1, p)


class Check(It):
    """A check mark drawn on in one stroke."""
    z = 72

    def __init__(self, x, y, s, rgb, t_in):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.s, self.rgb = x, y, s, rgb

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.s, self.y - self.s, self.x + self.s * 2, self.y + self.s)

    def draw(self, c, res, t):
        a = self.fade(t)
        if t < self.t_in or a <= 0.01:
            return
        u = min(1.0, (t - self.t_in) / 0.28)
        s = self.s
        pts = [(self.x, self.y - s * 0.35), (self.x + s * 0.38, self.y), (self.x + s * 1.1, self.y - s * 0.95)]
        p = skia.Path()
        p.moveTo(*pts[0])
        seg1 = 0.35
        if u < seg1:
            k = u / seg1
            p.lineTo(pts[0][0] + (pts[1][0] - pts[0][0]) * k, pts[0][1] + (pts[1][1] - pts[0][1]) * k)
        else:
            k = (u - seg1) / (1 - seg1)
            p.lineTo(*pts[1])
            p.lineTo(pts[1][0] + (pts[2][0] - pts[1][0]) * k, pts[1][1] + (pts[2][1] - pts[1][1]) * k)
        sp = paint((0, 0, 0), 0.7 * a, stroke=s * 0.2, blur=s * 0.12)
        c.drawPath(p, sp)
        pp = paint(self.rgb, a, stroke=s * 0.16)
        pp.setStrokeCap(skia.Paint.kRound_Cap); pp.setStrokeJoin(skia.Paint.kRound_Join)
        c.drawPath(p, pp)


def sole(cx, cy, s, ang, left):
    """A footprint (ball and heel), s = length, pointing along ang (degrees, 90 = down the board)."""
    p = skia.Path()
    p.addOval(skia.Rect.MakeLTRB(-0.20 * s, -0.50 * s, 0.20 * s, 0.02 * s))
    p.addOval(skia.Rect.MakeLTRB(-0.15 * s, 0.12 * s, 0.15 * s, 0.50 * s))
    m = skia.Matrix()
    m.setRotate(ang - 270 + (6 if left else -6))
    m.postTranslate(cx, cy)
    p.transform(m)
    return p


class Steps(It):
    """Footprints along points [(x, y, t)], alternating feet; each fades in at its time."""
    z = 26

    def __init__(self, pts, s, rgb, alpha=0.85, glow=0.0):
        super().__init__(min(p[2] for p in pts) - 0.1, None, None, True)
        self.pts, self.s, self.rgb, self.alpha, self.glow = pts, s, rgb, alpha, glow

    def bounds(self, res):
        xs = [p[0] for p in self.pts]
        ys = [p[1] for p in self.pts]
        return skia.Rect.MakeLTRB(min(xs) - 400, min(ys) - 400, max(xs) + 400, max(ys) + 400)

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        n = len(self.pts)
        for i, (x, y, t0) in enumerate(self.pts):
            if t < t0:
                break
            u = min(1.0, (t - t0) / 0.12)
            j = min(n - 1, i + 1)
            k = max(0, i - 1)
            ang = math.degrees(math.atan2(self.pts[j][1] - self.pts[k][1], self.pts[j][0] - self.pts[k][0] + 1e-6))
            left = i % 2 == 0
            nx, ny = -math.sin(math.radians(ang)), math.cos(math.radians(ang))
            off = (0.26 if left else -0.26) * self.s
            p = sole(x + nx * off, y + ny * off, self.s, ang, left)
            if self.glow:
                c.drawPath(p, paint(self.rgb, self.glow * a * u, blur=self.s * 0.25))
            c.drawPath(p, paint(self.rgb, self.alpha * a * u))


class Rill(It):
    """The cash-value rill: a thin channel of banked gold light beside the whole-life path, widening a little with
    the years; it fills down the path between t0 and t1. An illustration with no scale."""
    z = 16

    def __init__(self, x, y0, y1, w0, w1, rgb, t0, t1):
        super().__init__(t0 - 0.1, None, None, True)
        self.x, self.y0, self.y1, self.w0, self.w1, self.rgb, self.t0, self.t1 = x, y0, y1, w0, w1, rgb, t0, t1

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 600, self.y0 - 300, self.x + self.w1 + 600, self.y1 + 300)

    def cues(self):
        return [("shimmer", self.t0, 0.12, {})]

    def draw(self, c, res, t):
        a = self.fade(t)
        u = ease_in_out(min(1.0, max(0.0, (t - self.t0) / max(1e-6, self.t1 - self.t0))))
        if a <= 0.01 or u <= 0:
            return
        ye = self.y0 + (self.y1 - self.y0) * u
        p = skia.Path()
        p.moveTo(self.x, self.y0)
        p.lineTo(self.x + self.w0, self.y0)
        p.lineTo(self.x + self.w0 + (self.w1 - self.w0) * (ye - self.y0) / (self.y1 - self.y0), ye)
        p.lineTo(self.x, ye)
        p.close()
        c.drawPath(p, paint(self.rgb, 0.35 * a, blur=60))
        c.drawPath(p, lin(0, self.y0, 0, self.y1, [(*mix(self.rgb, (255, 255, 255), 0.3), int(220 * a)), (*self.rgb, int(240 * a))]))
        c.drawLine(self.x, self.y0, self.x, ye, paint(mix(self.rgb, (255, 255, 255), 0.6), 0.8 * a, stroke=8))


# ------------------------------------------------------------------ fireflies
class Fireflies(It):
    """A few fireflies drifting over the garden, blinking slowly. Every motion runs whole cycles over the film."""
    z = 60

    def __init__(self, dur, region, n=70, seed=12):
        super().__init__(-5.0, None, None, False)
        rng = np.random.default_rng(seed)
        x0, y0, x1, y1 = region
        self.dur = dur
        self.f = [(float(rng.uniform(x0, x1)), float(rng.uniform(y0, y1)), float(rng.uniform(120, 380)),
                   float(rng.uniform(80, 260)), int(rng.integers(1, 4)), int(rng.integers(1, 3)), float(rng.uniform(0, 6.28)),
                   float(rng.uniform(0, 6.28)), int(rng.integers(3, 8)), float(rng.uniform(16, 26))) for _ in range(n)]

    def draw(self, c, res, t):
        v = res.view
        for (bx, by, ax, ay, kx, ky, px, py, kb, r) in self.f:
            x = bx + ax * loop_sin(t, self.dur, kx, px)
            y = by + ay * loop_sin(t, self.dur, ky, py)
            if not v.contains(x, y):
                continue
            b = 0.5 + 0.5 * loop_sin(t, self.dur, kb, px + py)
            b = b ** 2
            if b < 0.03:
                continue
            c.drawCircle(x, y, r * 7, paint((210, 255, 150), 0.10 * b))
            c.drawCircle(x, y, r * 2.2, paint((220, 255, 170), 0.35 * b))
            c.drawCircle(x, y, r, paint((250, 255, 220), 0.95 * b))


# ------------------------------------------------------------------ frame furniture
class Band(Item):
    """Frame furniture. Bottom (top=False): from y down, the garden in deep shadow (world-anchored gravel, very dark),
    so the captions and the fixed line sit on the same world and nothing of the story shows through.
    Top (top=True): a dark fade from the top edge to y (the player's icons)."""
    z = 95

    def __init__(self, y, top, soft=0.022, tint=34):
        super().__init__(-5.0, None, None, False)
        self.y, self.top, self.soft, self.tint = y, top, soft, tint

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, H = size.width(), size.height()
        m = c.getTotalMatrix()
        c.save(); c.resetMatrix()
        if self.top:
            y0, y1 = H * (self.y + self.soft / 2), H * (self.y - self.soft / 2)
            r = skia.Rect.MakeLTRB(0, 0, W, y0)
        else:
            y0, y1 = H * (self.y - self.soft / 2), H * (self.y + self.soft / 2)
            r = skia.Rect.MakeLTRB(0, y0, W, H)
        c.saveLayer(r, None)
        c.drawRect(r, paint(BG, 1.0))
        c.save(); c.clipRect(r); c.setMatrix(m)
        tile_rect(c, tex(res, "raked", 1024), res.view, BOARD.RAKED_W, 0, 0, tinted((self.tint, self.tint * 1.04, self.tint * 1.2)))
        c.restore()
        if not self.top:
            c.drawRect(r, lin(0, y0, 0, H, [(0, 0, 0, 40), (0, 0, 0, 0), (0, 0, 0, 150)], [0.0, 0.3, 1.0]))
        mk = lin(0, y0, 0, y1, [(0, 0, 0, 0), (0, 0, 0, 255)])
        mk.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(skia.Rect.MakeLTRB(0, min(y0, y1), W, max(y0, y1)), mk)
        c.restore()
        c.restore()


class Disclaimer(Item):
    """The fixed line just under the scene, all film long."""
    z = 97

    def __init__(self, lines, frac_y=0.684, size_frac=0.0135, gap=0.022):
        super().__init__(-5.0, None, None, False)
        self.lines, self.fy, self.fs, self.gap = lines, frac_y, size_frac, gap

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, H = size.width(), size.height()
        c.save(); c.resetMatrix()
        fs = min([H * self.fs] + [fit(res, s, 0.78 * W, "note", 0.03) for s in self.lines])
        for i, s in enumerate(self.lines):
            x, y = 0.465 * W, H * (self.fy + i * self.gap)
            dtext(c, res, s, x, y, fs, "note", paint((0, 0, 0), 0.85, blur=fs * 0.25), 0.03, "center")
            dtext(c, res, s, x, y, fs, "note", paint((200, 208, 226), 0.92), 0.03, "center")
        c.restore()


# ------------------------------------------------------------------ build
def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    BOARD.make()
    look = dict(board="raked.png", bg=BG, grade=(0.99, 1.0, 1.035), grain=0.02, glow=0.30, vignette=0.6, curve=0.2, dim=DIM)
    film = Film(dur, fps=30, look=look)
    kit.use_look("night")
    film.fade_in, film.fade_out = 0.0, 0.0                       # the last frame IS the first frame
    film.room_tone = [[0, dur]]
    add = film.add
    res = doc.res()
    film._frames = []
    film._labels = []

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.28, zmax=1.6, radius=None):
        """Camera key that frames the world box x0..x1, y0..y1 between LEFT_F..RIGHT_F and TOP_F..BOT_F."""
        zw, zh = (RIGHT_F - LEFT_F) * FW / (x1 - x0), (BOT_F - TOP_F) * FH / (y1 - y0)
        z = min(zmax, zw, zh) * k
        film._frames.append((round(t, 2), round(zw, 3), round(zh, 3)))
        cx = (x0 + x1) / 2 + (0.5 - (LEFT_F + RIGHT_F) / 2) * FW / z
        cy = (y0 + y1) / 2 + (0.5 - (TOP_F + BOT_F) / 2) * FH / z
        film.cam(t, cx, cy, z, rot)
        lx, ly = light or ((x0 + x1) / 2, (y0 + y1) / 2)
        film.focus(t, lx, ly, radius or 0.66 * FH / z, strength)
        return z

    def lab(*a, **kw):
        it = add(Label(*a, **kw))
        film._labels.append(it)
        return it

    def away(items, t0, t1=None):
        for it in items:
            it.away = (t0, t1)

    garden = Garden()
    film.items[film.items.index(film.board)] = garden
    film.board = garden
    hold0 = math.ceil((dur - 0.6) * 30) / 30                     # the last 0.6 s hold the frame-0 key

    # ------------------------------------------------------------ timing of the story beats
    t4_cov, t4_years, t4_ends = W(4, "covers"), W(4, "years"), W(4, "ends")
    t5_out, t5_nothing = W(5, "Outlive"), W(5, "nothing")
    t6_lasts, t6_life2, t6_builds, t6_cash = W(6, "lasts"), W(6, "life", 1), W(6, "builds"), W(6, "cash")
    t14_need, t14_policy, t14_other = W(14, "Need"), W(14, "policy"), W(14, "Otherwise")
    t_reset = L(14) + 0.75                                       # the paths' lights rest (camera up in the sky)

    # ============================================================ P: the two paths and their light
    def term_light(a, t):
        if a >= F.END_AGE:
            return 0.0
        f = A0 + (F.END_AGE - A0) * ease_in_out(min(1.0, max(0.0, (t - t4_cov + 0.05) / max(0.3, t4_years + 0.25 - t4_cov))))
        if t < t4_cov - 0.05:
            return 0.0
        return min(1.0, max(0.0, f - a)) * (1 - ramp(t, t_reset, 0.35))

    def whole_light(a, t):
        t0, t1 = t6_lasts - 0.15, t6_life2 + 0.35
        if t < t0:
            return 0.0
        f = A0 + (A1 + 1 - A0) * ease_in_out(min(1.0, (t - t0) / (t1 - t0)))
        return min(1.0, max(0.0, f - a)) * (1 - ramp(t, t_reset, 0.35))

    add(Fireflies(dur, (-7000.0, -9500.0, 11000.0, 16000.0)))
    add(Path(XT, JADE, 3, term_light))
    add(Path(XW, GOLD, 5, whole_light))
    add(AgeMarks())

    # ============================================================ A: the lanterns (frame 0 and the loop)
    ground = -620.0
    LY = -2560.0                                                 # the paper lantern's centre
    pl = add(PaperLantern(XT - 40, LY, 760, 900, XT - 800, ground, dur))
    sl = add(StoneLantern(XW + 40, ground, dur, s=1.13))
    add(Pool(XT, ground + 200, 1650, 1250, JADE, 0.95, dur, 7, 0.3))
    add(Pool(XW, ground + 200, 1650, 1250, GOLD, 0.95, dur, 6, 1.7))
    tagT = add(Tag(XT - 40, LY + 450 + 330, XT - 90, -1310, 1440, 940, F.TERM_NAME_TXT, F.TERM_TAG_TXT, F.PER_MO_TXT, JADE_D, dur, 0.4))
    tagW = add(Tag(XW + 600, sl.roof_y - 10, XW + 150, -1310, 1440, 940, F.WHOLE_NAME_TXT, F.WHOLE_TAG_TXT, F.PER_MO_TXT, GOLD_D, dur, 2.1))
    hA1 = lab(F.HOOK1_TXT, XA, -4330, 700, "head", INK, align="center", track=0.0, max_w=3350)
    hA2 = lab(F.HOOK2_TXT, XA, -3640, 700, "head", GOLD, align="center", track=0.0, max_w=3350, glow=0.35)
    boxA = (0.0, -4900.0, 3400.0, 380.0)

    # ============================================================ R1: the garden sign (line 2)
    RX0, RX1 = 5650.0, 8950.0
    t2_sample, t2_healthy, t2_man = W(2, "sample"), W(2, "healthy"), W(2, "man")
    sign = add(Sign(RX0, -6250, RX1, -2450, L(2) - 0.35, -1900))
    sx = RX0 + 230
    r1 = [sign]
    r1.append(lab(F.SRC_TXT, sx, -5650, 230, "noteb", INK, t_in=L(2) - 0.05, track=0.06, max_w=2850))
    r1.append(lab(F.SRC_HEAD_TXT, sx, -4950, 560, "head", GOLD, t_in=t2_sample - 0.05, max_w=2850, glow=0.3))
    r1.append(lab(F.SRC_WHO_TXT, sx, -4450, 230, "note", INK, t_in=t2_healthy - 0.05, track=0.03, max_w=2850))
    t2_thirty = W(2, "thirty")
    r1.append(lab(F.SRC_COVER_TXT, sx, -4130, 230, "note", INK, t_in=t2_healthy + 0.25, track=0.03, max_w=2850))
    r1.append(lab(F.SRC_TERM_TXT, sx, -3600, 210, "note", JADE, t_in=t2_thirty - 0.05, track=0.03, max_w=2850))
    r1.append(lab(F.SRC_WHOLE_TXT, sx, -3310, 210, "note", GOLD, t_in=t2_thirty + 0.2, track=0.03, max_w=2850))
    r1.append(lab(F.ILLUS_TXT, sx, -2800, 230, "noteb", INK, t_in=t2_thirty + 0.4, track=0.06, max_w=2850))
    boxR1 = (RX0, -6250.0, RX1, -1900.0)

    # ============================================================ R2: lamp oil to scale (line 3)
    t3_costs, t3_nineteen, t3_why = W(3, "costs"), W(3, "nineteen"), W(3, "Why")
    r2 = []
    r2.append(lab(F.RATIO_TXT, RX0 + 60, -700, 1450, "fig", GOLD, t_in=L(3) - 0.1, t_land=t3_nineteen, glow=0.45, max_w=3150, sound="impact"))
    r2.append(lab(F.RATIO_SUB_TXT + " " + F.PER_MO_TXT, RX0 + 80, -280, 250, "noteb", MUTE, t_in=t3_nineteen + 0.15, track=0.05, max_w=3100))
    dT = (RX0 + 330, 1000.0)
    drops = [(dT[0], dT[1], JADE, 1.0, L(3) - 0.15)]
    gx0, gy0, gpx, gpy = RX0 + 1180, 1000.0, 440.0, 520.0
    nfull = int(F.DROPS_WHOLE)
    t_d0, t_d1 = t3_costs - 0.1, t3_nineteen - 0.12
    for i in range(nfull + 1):
        fill = 1.0 if i < nfull else F.DROPS_WHOLE - nfull
        drops.append((gx0 + (i % 5) * gpx, gy0 + (i // 5) * gpy, GOLD, fill, t_d0 + (t_d1 - t_d0) * i / nfull))
    r2.append(add(Drops(drops, w=300.0, h=430.0)))
    r2.append(lab(F.TERM_NAME_TXT, dT[0], 330, 210, "noteb", JADE, t_in=L(3) - 0.15, align="center", track=0.08))
    r2.append(lab(F.WHOLE_NAME_TXT, gx0 - 125, 330, 210, "noteb", GOLD, t_in=t3_costs - 0.15, track=0.08))
    r2.append(lab(F.DROP_TXT, RX0 + 80, 2900, 210, "note", MUTE, t_in=L(3) + 0.2, track=0.04, max_w=3100))
    boxR2 = (RX0, -1950.0, RX1, 3050.0)

    # ============================================================ P: the term light runs 20 stones and ends (line 4)
    p4 = []
    p4.append(add(Bracket(XT - 470, age_y(A0) - 90, YEND, JADE, t4_cov, dur=max(0.3, t4_years + 0.25 - t4_cov), side=1)))
    p4.append(lab(F.YEARS_TXT, XT - 660, 2350, 1050, "fig", JADE, t_in=t4_cov, t_land=t4_years, align="right", glow=0.4))
    p4.append(lab("YEARS", XT - 670, 2780, 360, "head", INK, t_in=t4_years, align="right", track=0.04))
    p4.append(add(Light(XT, YEND, 980, JADE, t4_ends - 0.03)))
    p4.append(lab(F.ENDS_TXT, XT - 660, YEND + 130, 330, "noteb", INK, t_in=t4_ends, align="right", track=0.05, max_w=2900))
    boxP4 = (-2450.0, -3250.0, 3400.0, 4600.0)

    # ============================================================ P: you walk on past 50 (line 5)
    steps_you = []
    a_start, a_stop = F.END_AGE - 3, F.END_AGE + 15
    for j, a in enumerate(range(a_start, a_stop + 1)):
        side = -1 if (a + 3) % 2 else 1
        steps_you.append((XT + side * STAGGER, age_y(a), L(5) - 0.1 + (t5_nothing + 0.2 - (L(5) - 0.1)) * j / (a_stop - a_start)))
    p5 = [add(Steps(steps_you, 290.0, INK, alpha=0.85, glow=0.3))]
    p5.append(lab(F.ZERO_TXT, XT - 660, 6450, 1050, "fig", INK, t_in=L(5) - 0.05, t_land=t5_nothing, align="right", glow=0.25))
    p5.append(lab(F.OUTLIVE_TXT, XT - 660, 6870, 320, "noteb", INK, t_in=t5_nothing, align="right", track=0.05, max_w=2800))
    boxP5 = (-2450.0, 3650.0, 3400.0, 7100.0)

    # ============================================================ P wide: the gold light lasts; the rill (line 6)
    rill = add(Rill(XW + 400, age_y(A0) - 80, age_y(A1) + 60, 70, 380, GOLD, t6_builds - 0.05, E(6) + 0.25))
    LX = 3200.0
    p6 = []
    p6.append(lab(F.CASH_TXT, LX, 5300, 1150, "head", GOLD, t_in=t6_cash - 0.05, glow=0.35, max_w=6600))
    p6.append(lab(F.LIFE_TXT.split(" ", 1)[0], LX, 11300, 1150, "head", INK, t_in=t6_life2 - 0.05, max_w=6000))
    p6.append(lab(F.LIFE_TXT.split(" ", 1)[1], LX, 12550, 1150, "head", GOLD, t_in=t6_life2 + 0.05, glow=0.35, max_w=6000))
    boxP6 = (-600.0, -2050.0, 9200.0, age_y(A1) + 450)

    # ============================================================ B: the bamboo grove (lines 7-9)
    BX0, BX1 = -5500.0, -1900.0
    t7_about, t7_twelve = W(7, "about"), W(7, "twelve")
    t8_two = W(8, "two")
    t9_ignore, t9_cash, t9_div = W(9, "ignore"), W(9, "cash"), W(9, "dividends")
    base = 9900.0
    SEG = 280.0
    xJ, xG = -4750.0, -2380.0
    bJ = add(Bamboo(xJ, base, F.TERM_SEGS, SEG, 240, BAMBOO_J, L(7) + 0.35, t7_twelve + 0.05))
    bG = add(Bamboo(xG, base, F.WHOLE_SEGS, SEG, 270, BAMBOO_G, L(8) - 0.3, t8_two + 0.08))
    b7 = [bJ, bG]
    hy = base - 2650
    b7.append(lab(F.TOT_HEAD1_TXT, BX0 + 60, hy, 400, "head", INK, t_in=L(7) - 0.25, max_w=2600))
    b7.append(lab(F.TOT_HEAD2_TXT, BX0 + 60, hy + 470, 400, "head", INK, t_in=L(7) - 0.15, max_w=2600))
    b7.append(lab(F.SEG_TXT, BX0 + 70, hy + 840, 220, "noteb", MUTE, t_in=L(7) + 0.05, track=0.05, max_w=2600))
    b7.append(lab(F.CALC_TXT, BX0 + 70, hy + 1130, 200, "note", MUTE, t_in=L(7) + 0.3, track=0.04, max_w=2600))
    yJ = base - F.TERM_SEGS * SEG
    b7.append(lab(F.TERM_NAME_TXT, xJ + 300, yJ - 720, 220, "noteb", JADE, t_in=L(7) + 0.35, track=0.08))
    b7.append(lab(F.TERM_TOT_TXT, xJ + 290, yJ - 90, 600, "fig", JADE, t_in=L(7) + 0.35, t_land=t7_twelve, glow=0.4))
    yG = base - F.WHOLE_SEGS * SEG
    b8 = []
    b8.append(lab(F.WHOLE_NAME_TXT, xG - 260, yG - 720, 240, "noteb", GOLD, t_in=L(8) - 0.1, align="right", track=0.08))
    b8.append(lab(F.WHOLE_TOT_TXT, xG - 250, yG - 70, 680, "fig", GOLD, t_in=L(8) - 0.1, t_land=t8_two, align="right", glow=0.45, max_w=2650))
    b9 = []
    cardY = yG + 1250
    b9.append(lab(F.IGNORE1_TXT, BX0 + 60, cardY, 300, "noteb", GOLD, t_in=t9_ignore - 0.1, track=0.05, max_w=2600))
    b9.append(lab(F.IGNORE2_TXT.rsplit(" ", 2)[0], BX0 + 60, cardY + 520, 400, "head", INK, t_in=t9_cash - 0.12, max_w=2650))
    b9.append(lab(" ".join(F.IGNORE2_TXT.rsplit(" ", 2)[1:]), BX0 + 60, cardY + 1000, 400, "head", INK, t_in=t9_cash - 0.05, max_w=2650))
    b9.append(lab(F.IGNORE3_TXT, BX0 + 60, cardY + 1450, 330, "noteb", INK, t_in=t9_div - 0.1, track=0.04, max_w=2650))
    boxB7 = (BX0, hy - 650, BX1, base + 300)
    boxB8 = (BX0, yG - 1100, BX1, yG + 2700)
    boxB9 = (BX0, yG - 1100, BX1, cardY + 1650)

    # ============================================================ SKY: the question over the whole garden (line 10)
    t10_better, t10_depends = W(10, "better"), W(10, "depends")
    SKY = -8100.0
    s10 = [lab(F.Q1_TXT, XA, SKY, 1250, "head", INK, t_in=t10_better - 0.15, align="center", max_w=12500, glow=0.2),
           lab(F.Q2_TXT, XA, SKY + 900, 620, "noteb", GOLD, t_in=t10_depends - 0.1, align="center", track=0.06, max_w=9000)]
    boxSky10 = (-5800.0, SKY - 1100, 9200.0, age_y(A1) - 3000)

    # ============================================================ Q: the question (line 11), the small footprints
    QX0, QX1 = -5600.0, -1900.0
    t11_others, t11_income = W(11, "someone"), W(11, "income")
    q11 = [lab(F.Q3A_TXT, QX0 + 40, -5000, 620, "head", INK, t_in=L(11) - 0.05, max_w=3600),
           lab(F.Q3B_TXT, QX0 + 40, -4300, 620, "head", GOLD, t_in=t11_others - 0.1, max_w=3600, glow=0.3),
           lab(F.KIDS_TXT, QX0 + 60, -3700, 250, "note", MUTE, t_in=t11_income - 0.05, track=0.04, max_w=3400)]
    boxQ = (QX0, -5800.0, QX1, -2400.0)

    # the small footprints: from under the question across to the term path's head, then down it (line 12)
    t12_fixed, t12_years, t12_fits = W(12, "fixed"), W(12, "years"), W(12, "fits")
    STOP = 46                                                    # an illustration: the trail stops inside the light
    walk = []
    nW = 15
    xs = np.linspace(-4300, XT - 420, nW)
    ys = np.linspace(-3000, age_y(A0) - 200, nW)
    tq0, tq1 = t11_others + 0.1, L(12) - 0.1
    for j in range(nW):
        walk.append((float(xs[j]), float(ys[j]) + 60 * math.sin(j * 1.3), tq0 + (tq1 - tq0) * j / (nW - 1)))
    tw0 = L(12) + 0.05
    for j, a in enumerate(range(A0, STOP + 1)):
        walk.append((XT + (-1 if (a + 3) % 2 else 1) * STAGGER, age_y(a), tw0 + (t12_years + 0.25 - tw0) * j / (STOP - A0)))
    kids = add(Steps(walk, 250.0, (255, 226, 190), alpha=0.95, glow=0.5))
    q12 = [kids]
    q12.append(add(Bracket(XT - 600, age_y(A0) - 90, age_y(STOP) + 90, JADE, t12_fixed - 0.1, dur=0.5, side=1)))
    q12.append(lab(F.FIXED_TXT, XT - 760, 1350, 300, "noteb", INK, t_in=t12_fixed - 0.05, align="right", track=0.05, max_w=2600))
    q12.append(lab(F.TERM_FITS_TXT, XT - 1240, 2250, 680, "head", JADE, t_in=t12_fits - 0.12, align="right", glow=0.4))
    q12.append(add(Check(XT - 1130, 2120, 520, JADE, t12_fits - 0.05)))
    boxQ12 = (-2300.0, -1000.0, 3400.0, 4300.0)

    # a second small trail runs the gold path to 100 (line 13)
    t13_need, t13_fits = W(13, "need"), W(13, "fits")
    walk2 = []
    tv0, tv1 = L(13) - 0.05, t13_fits - 0.15
    for j, a in enumerate(range(A0, A1 + 1)):
        walk2.append((XW + (-1 if (a + 5) % 2 else 1) * STAGGER, age_y(a), tv0 + (tv1 - tv0) * j / (A1 - A0)))
    q13 = [add(Steps(walk2, 250.0, (255, 226, 190), alpha=0.95, glow=0.5))]
    q13.append(add(Bracket(XW + 330 + 300, age_y(A0) - 90, age_y(A1) + 90, GOLD, t13_need - 0.15, dur=0.9, side=-1, tick=160, width=30)))
    q13.append(lab(F.LIFELONG_TXT, LX + 200, 6300, 900, "noteb", INK, t_in=t13_need - 0.1, track=0.04, max_w=7300))
    q13.append(lab(F.WHOLE_FITS_TXT.split()[0], LX + 200, 7900, 1350, "head", GOLD, t_in=t13_fits - 0.12, glow=0.4, max_w=7300))
    q13.append(lab(F.WHOLE_FITS_TXT.split()[1], LX + 200, 9350, 1350, "head", GOLD, t_in=t13_fits - 0.12, glow=0.4, max_w=7300))
    q13.append(add(Check(LX + 3350, 9200, 1100, GOLD, t13_fits - 0.02)))
    boxQ13 = (-600.0, -2050.0, 9200.0, age_y(A1) + 450)

    # ============================================================ SKY: need first (line 14)
    s14 = [lab(F.NEED1_TXT, XA, SKY - 350, 1000, "head", INK, t_in=t14_need - 0.1, align="center", max_w=9000),
           lab(F.NEED2_TXT, XA, SKY + 700, 1000, "head", GOLD, t_in=t14_policy - 0.1, align="center", max_w=9000, glow=0.3)]
    boxSky14 = (-3200.0, SKY - 1500, 6600.0, SKY + 900)

    # ============================================================ clusters leave when the camera does
    away(r1, L(3) + 0.2)
    away(r2, L(4) + 0.15)
    away(p4[:3], L(5) - 0.15)
    away(p4[3:], L(6) + 0.2)
    away(p5, L(6) + 0.2)
    away(p6, L(7) - 0.1)
    away([rill], t_reset)
    away(b7[2:] + b8 + b9, L(10) + 0.25)
    away(b7[:2], L(11) + 0.2)
    away(s10, L(11) - 0.1)
    away(q11, L(12) + 0.4)
    away(q12, L(13) + 0.35)
    away(q13, L(14) + 0.6)
    away(s14, hold0 - 1.0)
    # (the paths' own light rests at t_reset inside term_light / whole_light)

    # ============================================================ camera
    z0 = frame(0.0, *boxA, rot=-0.15, strength=0.22)
    frame(W(1, "forty") + 0.2, *boxA, rot=-0.1, k=1.015, strength=0.24, light=(XT, -2600))
    frame(W(1, "hundred") + 0.2, *boxA, rot=-0.05, k=1.025, strength=0.24, light=(XW, -2600))
    frame(E(1) + 0.05, *boxA, rot=-0.02, k=1.03, strength=0.24)
    frame(L(2) + 0.35, *boxR1, rot=0.12, strength=0.26)
    frame(E(2) + 0.12, *boxR1, rot=0.08, k=1.015, strength=0.26)
    frame(L(3) + 0.35, *boxR2, rot=-0.1, strength=0.26)
    frame(E(3) - 0.1, *boxR2, rot=-0.06, k=1.015, strength=0.26)
    frame(L(4) + 0.35, *boxP4, rot=0.1, strength=0.24)
    frame(E(4) + 0.05, *boxP4, rot=0.06, k=1.012, strength=0.24)
    frame(L(5) + 0.3, *boxP5, rot=-0.08, strength=0.24)
    frame(E(5) + 0.05, *boxP5, rot=-0.05, k=1.012, strength=0.24)
    frame(t6_life2 + 0.2, *boxP6, rot=0.0, strength=0.12, radius=1.0 * FH / 0.2)
    frame(E(6) + 0.1, *boxP6, rot=0.02, k=1.02, strength=0.12, radius=1.0 * FH / 0.2)
    frame(L(7) + 0.4, *boxB7, rot=-0.1, strength=0.24)
    frame(E(7) + 0.05, *boxB7, rot=-0.06, k=1.012, strength=0.24)
    frame(t8_two + 0.15, *boxB8, rot=0.08, strength=0.24)
    frame(E(8) + 0.05, *boxB8, rot=0.05, k=1.012, strength=0.24)
    frame(L(9) + 0.45, *boxB9, rot=-0.05, strength=0.2)
    frame(E(9) + 0.05, *boxB9, rot=-0.03, k=1.012, strength=0.2)
    frame(L(10) + 0.55, *boxSky10, rot=0.0, strength=0.1, radius=1.0 * FH / 0.2)
    frame(E(10) + 0.05, *boxSky10, rot=0.0, k=1.015, strength=0.1, radius=1.0 * FH / 0.2)
    frame(L(11) + 0.35, *boxQ, rot=0.1, strength=0.24)
    frame(E(11) - 0.05, *boxQ, rot=0.06, k=1.01, strength=0.24)
    frame(L(12) + 0.45, *boxQ12, rot=-0.08, strength=0.22)
    frame(E(12) + 0.05, *boxQ12, rot=-0.05, k=1.012, strength=0.22)
    frame(t13_need + 0.25, *boxQ13, rot=0.0, strength=0.12, radius=1.0 * FH / 0.22)
    frame(E(13) + 0.05, *boxQ13, rot=0.02, k=1.015, strength=0.12, radius=1.0 * FH / 0.22)
    frame(L(14) + 0.3, *boxQ13, rot=0.03, k=1.02, strength=0.12, radius=1.0 * FH / 0.22)
    frame(t14_policy + 0.1, *boxSky14, rot=0.0, strength=0.14)
    frame(t14_other + 0.05, *boxSky14, rot=0.0, k=1.015, strength=0.14)
    t_A = hold0 - 0.06
    frame(t_A, *boxA, rot=-0.15, strength=0.22)

    def wob(t):
        hx = 7 * math.sin(t * 0.83 + 1.3) + 4 * math.sin(t * 1.71 + 0.2) + 2.5 * math.sin(t * 3.3)
        hy = 6 * math.sin(t * 0.67 + 2.1) + 3.5 * math.sin(t * 1.93 + 1.1) + 2 * math.sin(t * 2.9 + 0.5)
        hr = 0.12 * math.sin(t * 0.51 + 0.4) + 0.05 * math.sin(t * 1.37)
        return hx, hy, hr
    k0 = [k for k in film.cam_keys if k[0] == 0.0][0]
    w0 = wob(0.0)
    n0 = int(math.ceil((dur - 0.6) * 30))
    hold = [n / 30 for n in range(n0, int(math.floor(dur * 30)) + 1)] + [dur]
    assert t_A < hold[0] - 0.05 and t14_other + 0.6 < t_A, ("no room for the loop", t14_other, t_A, hold[0])
    for th_ in hold:
        w1 = wob(th_)
        film.cam_keys.append((th_, k0[1] + (w0[0] - w1[0]) / k0[3], k0[2] + (w0[1] - w1[1]) / k0[3], k0[3], k0[4] + w0[2] - w1[2]))
    f0 = [f for f in film.focus_keys if f[0] == 0.0][0]
    film.focus(dur - 0.6, *f0[1:])
    film.focus(dur, *f0[1:])
    film._cam = None
    for th_ in hold:
        c0_, c1_ = film.camera(0.0), film.camera(th_)
        assert max(abs(a - b) for a, b in zip(c0_, c1_)) < 1e-3, (th_, c0_, c1_)

    add(Band(0.655, False))
    add(Band(0.061, True, soft=0.014))
    add(Disclaimer([F.DISCLAIMER_TXT]))

    film.cue("shimmer", t4_cov, 0.10)
    film.cue("shimmer", t6_lasts - 0.1, 0.12)
    film.cue("boom", t3_nineteen + 0.02, 0.12)
    auto = [c for c in film.all_cues() if c["type"] == "whoosh"]
    film.auto_whoosh = False
    starts = [L(i) for i in sorted(doc.seg)]
    for c in auto:
        t_w, g_w = max(0.0, c["t"] - 0.08), round(min(0.4, 0.55 * c["gain"]), 2)
        for s in starts:                                  # keep the whoosh off the first word of a line
            if t_w + 0.15 <= s <= t_w + 0.55:
                t_w, g_w = max(0.0, s - 0.5), min(g_w, 0.3)
            elif t_w - 0.4 <= s < t_w + 0.15:
                g_w = min(g_w, 0.18)
        film.cue("whoosh", t_w, g_w)
    film._z0 = z0
    film._hits = dict(t0=0.0, l1=E(1) - 0.3, l2=E(2) - 0.05, l3=t3_nineteen + 0.5, l4=t4_ends + 0.4, l5=t5_nothing + 0.4,
                      l6=E(6) - 0.1, l7=t7_twelve + 0.5, l8=t8_two + 0.5, l9=E(9) - 0.2, l10=E(10) - 0.1,
                      l11=E(11) - 0.1, l12=t12_fits + 0.45, l13=t13_fits + 0.4, l14=t14_policy + 0.5, end=dur - 0.2)
    film._timing_report = T.report()
    film._boxes = dict(A=boxA, R1=boxR1, R2=boxR2, P4=boxP4, P5=boxP5, P6=boxP6, B7=boxB7, B8=boxB8, B9=boxB9,
                       S10=boxSky10, Q=boxQ, Q12=boxQ12, Q13=boxQ13, S14=boxSky14)
    return film
