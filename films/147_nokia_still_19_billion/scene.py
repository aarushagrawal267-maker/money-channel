"""147: IS NOKIA DEAD? IT SOLD EUR 19.9 BILLION WITHOUT PHONES.  Vertical Short (1080x1920) on this film's own world,
THE CABLE WORKS FLOOR AT NIGHT (make_board.py textures), seen from straight above: a dark power-trowelled concrete
factory floor with worn yellow lane lines and hatched keep-clear boxes under warm work lamps. Birch-plywood cable drums
lie flat on it (steel hubs, bolt heads, stencilled flanges), and cables in many jackets run between them: one company
cable runs from drum to drum through Nokia's businesses (wood pulp, rubber boots, cables, phones) and on to networks
and patents. The story is told in floor paint (yellow and white, worn), black stencil on the plywood, white flag tags
zip-tied to the cables and ink-jet print along the cable jackets.

  TRUE SCALE  a measuring lane is painted on the floor, one mark per EUR 1 billion: the 2014 phone deal runs out as a
              grey cable 5.44 marks long; Nokia's 2025 net sales run out beside it as a blue-and-gold cable 19.889 marks
              long (network customers EUR 18.4B in blue, patent licensees EUR 1.5B in gold), 3.66 times as long.
  THE TYPE    Anton (floor paint), Saira Stencil (plywood), Doto (ink-jet jacket print), Saira Condensed (tags, notes),
              Barlow Condensed (fixed lines). Every figure comes from facts.py; a figure appears whole on its spoken word,
              never rolling.
  Layout (x: XL / XR columns, y: rows R[0..3] and the lane below, y down):
      R0  A hook            1, 2, 13 | F12 judge the business  12
      R1  B 1865 pulp mill  3        | F11 product != company 11
      R2  C 1967 merger     4        | (a coil, keep-clear hatch)
      R3  D phones          5, 6     | E kept: networks, patents  8
      lane (x = 0, below R3): the deal cable 7, the sales cable 9; the list pull-back 10 over B..E.
Camera: A -> B -> C -> D (down the left) -> the lane (7) -> E (8) -> the whole lane (9) -> B..E wide (10) -> F11 ->
F12 -> pull back over row 0 -> A = the frame-0 key; the last 0.6 s hold it frame by frame (the handheld wobble
cancelled, as in films 128-146). World units are 4K px at zoom 1; a vertical frame at zoom z shows 3840/z x 6827/z.
Resting frames keep lettering between 7 % and 64 % of the height and 5 % and 88 % of the width; Band redraws the empty
floor below 65.5 % and a dark fade above 6.1 % (captions, the fixed lines, player icons).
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
from engine import (SAMPLING, Film, Item, ease_in_out, ease_out_back, ease_out_cubic, paint, partial_path,  # noqa: E402
                    ramp, text_width)

# ------------------------------------------------------------------ the look
BG = (12, 12, 14)
DIM = (3, 3, 5)
YEL = (246, 198, 52)              # floor paint, yellow
WHITE = (234, 234, 226)           # floor paint, white
RED = (228, 64, 52)               # floor paint, red
GREEN = (96, 214, 120)            # floor paint, green
BLUE = (64, 150, 236)             # the network cable (and its paint)
GOLD = (232, 184, 62)             # the patents cable
INK = (30, 27, 24)                # stencil ink on plywood
INK_RED = (170, 40, 30)
TAG = (240, 240, 234)             # flag tags
PRINT2 = (176, 178, 176)          # small notes on the floor
WARM = (255, 206, 150)
STEEL = (150, 154, 160)
CREAM_C = (214, 198, 160)         # paper-wrapped cable (1865)
BLACK_C = (46, 46, 50)            # rubber-jacketed cable
ORANGE_C = (222, 120, 48)         # the cable works' cable
GREY_C = (150, 152, 158)          # the phones cable / the deal cable

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.08, 0.64        # a framed box sits between 8 % and 64 % of the height
LEFT_F, RIGHT_F = 0.06, 0.865    # ... and between 6 % and 86.5 % of the width

# ------------------------------------------------------------------ geography (world px, y down)
XL, XR = -2600.0, 2600.0          # column centres
HW = 1800.0                       # half width of a cluster's content
PITCH = 6400.0
R = (0.0, PITCH, 2 * PITCH, 3 * PITCH)
YS = R[3] + 6200.0                # the lane's START line (TRUE SCALE begins here)
XD, XS = -650.0, 650.0            # lane x of the deal cable and the sales cable
LANE_HW = 1700.0
CLUSTERS = {"A": (XL, R[0]), "B": (XL, R[1]), "C": (XL, R[2]), "D": (XL, R[3]),
            "E": (XR, R[3]), "F11": (XR, R[1]), "F12": (XR, R[0])}

LOOP = None

# ------------------------------------------------------------------ helpers (as in films 120-146)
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
    side = int(min(full, max(64, full * res.scale / 0.28)))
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


def lin(x0, y0, x1, y1, cols, pos=None, mode=skia.TileMode.kClamp):
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(x0, y0), skia.Point(x1, y1)],
                                               [col(c[:3], c[3] if len(c) == 4 else 255) for c in cols], pos, mode))
    return p


def rad(x, y, r, cols, pos=None):
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeRadial(skia.Point(x, y), max(1.0, r),
                                               [col(c[:3], c[3] if len(c) == 4 else 255) for c in cols], pos))
    return p


def mix(a, b, k):
    return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))


def shade(rgb, k):
    return tuple(int(max(0, min(255, v * k))) for v in rgb)


def rrect(x0, y0, x1, y1, r):
    return skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y1), r, r)


def add_glow(c, x, y, r, rgb, a, sy=1.0):
    """Additive pool of light (sy squashes it vertically)."""
    if a <= 0.005:
        return
    p = rad(0, 0, r, [(rgb[0], rgb[1], rgb[2], int(255 * min(1.0, a))), (rgb[0], rgb[1], rgb[2], int(90 * min(1.0, a))),
                      (rgb[0], rgb[1], rgb[2], 0)], [0.0, 0.4, 1.0])
    p.setBlendMode(skia.BlendMode.kScreen)
    c.save(); c.translate(x, y); c.scale(1.0, sy)
    c.drawCircle(0, 0, r, p)
    c.restore()


def hsh(i, salt=0):
    """A steady pseudo-random 0..1 per index."""
    v = math.sin(i * 12.9898 + salt * 78.233) * 43758.5453
    return v - math.floor(v)


def pop_scale(t, t0, dur=0.24, k=0.12):
    """A press-in: 1+k -> 1 with a small overshoot."""
    if t < t0:
        return 1.0 + k
    u = min(1.0, (t - t0) / dur)
    return 1.0 + k * (1 - ease_out_back(u, 2.2))


def bump(t, t0, rise=0.08, decay=0.7):
    """0 -> 1 at t0 + rise -> back to 0 over decay."""
    if t < t0:
        return 0.0
    if t < t0 + rise:
        return (t - t0) / rise
    return max(0.0, 1 - (t - t0 - rise) / decay)


def glow_at(t, lit, decay=0.9):
    """Light level from a lit list: a time = a flash (bump); a (t_on, t_off) pair = lit and held, then let go."""
    g = 0.0
    for e in lit:
        if isinstance(e, tuple):
            g = max(g, ramp(t, e[0], 0.1) * (1 - ramp(t, e[1], 0.4)))
        else:
            g = max(g, bump(t, e, 0.08, decay))
    return g


def wear(c, res, rect, k):
    """Erode what was just drawn in the current layer: the wear mask's specks punch through (kDstOut)."""
    if k <= 0.01:
        return
    p = skia.Paint(AntiAlias=True)
    p.setBlendMode(skia.BlendMode.kDstOut)
    p.setAlphaf(min(1.0, k))
    tile_rect(c, tex(res, "wear", 1024), rect, BOARD.WEAR_W, 137.0, 91.0, p)


# ------------------------------------------------------------------ lettering styles
def paint_style(c, res, text, x, y, s, font, rgb, a, align="left", track=0.0):
    """Floor paint: flat colour, a soft dark edge for the phone, worn by the traffic."""
    if a <= 0.01:
        return
    dtext(c, res, text, x + s * 0.015, y + s * 0.03, s, font, paint((0, 0, 0), 0.42 * a, blur=s * 0.05), track, align)
    w = tw(res, text, s, font, track)
    x0 = x - w / 2 if align == "center" else x - w if align == "right" else x
    r = skia.Rect.MakeLTRB(x0 - s * 0.1, y - s * 1.05, x0 + w + s * 0.1, y + s * 0.3)
    c.saveLayer(r, None)
    dtext(c, res, text, x, y, s, font, paint(rgb, 0.95 * a), track, align)
    wear(c, res, r, 0.55)
    c.restore()


def sten_style(c, res, text, x, y, s, font, rgb, a, align="left", track=0.0):
    """Stencil spray on plywood: an overspray halo under crisp letters, the grain showing through a little."""
    if a <= 0.01:
        return
    dtext(c, res, text, x, y, s, font, paint(rgb, 0.16 * a, blur=s * 0.045), track, align)
    w = tw(res, text, s, font, track)
    x0 = x - w / 2 if align == "center" else x - w if align == "right" else x
    r = skia.Rect.MakeLTRB(x0 - s * 0.1, y - s * 1.05, x0 + w + s * 0.1, y + s * 0.3)
    c.saveLayer(r, None)
    dtext(c, res, text, x, y, s, font, paint(rgb, 0.93 * a), track, align)
    wear(c, res, r, 0.35)
    c.restore()


def flat_style(c, res, text, x, y, s, font, rgb, a, align="left", track=0.0):
    """Printed note on the floor: flat ink with a faint shadow for the phone."""
    if a <= 0.01:
        return
    dtext(c, res, text, x + s * 0.02, y + s * 0.04, s, font, paint((0, 0, 0), 0.55 * a, blur=s * 0.06), track, align)
    dtext(c, res, text, x, y, s, font, paint(rgb, 0.96 * a), track, align)


STYLES = {"paint": paint_style, "sten": sten_style, "flat": flat_style}


# ------------------------------------------------------------------ items
class It(Item):
    """Item with an AWAY window: away = (t_leave, t_back) fades it out from t_leave and brings it back from t_back;
    dim = (t, k) multiplies it by k from t on (an old, sold thing)."""
    away = None
    dim = None

    def fade(self, t):
        k = 1.0 if self.t_out is None else 1 - ramp(t, self.t_out, 0.3)
        if self.away:
            t0, t1 = self.away
            if t >= t0:
                k *= ramp(t, t1, 0.3) if (t1 is not None and t >= t1) else 1 - ramp(t, t0, 0.3)
        if self.dim:
            k *= 1 - (1 - self.dim[1]) * ramp(t, self.dim[0], 0.5)
        return k


class Word(It):
    """Lettering. style paint (floor paint, sprayed on left to right in `write` s), sten (stencil on plywood, the
    same wipe) or flat (printed note, rises in). A figure may wait as a placeholder `ph` ('?') from t_in until
    t_land, when it is knocked out and the figure pressed in whole; it never shows any other number. pulse: emphasis
    bumps; glow: (t, rgb) list of moments it lights up."""
    z = 70

    def __init__(self, text, x, y, size, font="paint", rgb=WHITE, t_in=-5.0, align="center", track=0.0, style="paint",
                 t_land=None, ph=None, max_w=None, t_out=None, pulse=(), ph_rgb=None, write=0.35, sound=True, z=None,
                 gain=0.14, dim=None, lit=()):
        super().__init__(t_in, t_out, z, sound)
        self.text, self.x, self.y, self.size, self.font, self.rgb = text, x, y, size, font, rgb
        self.align, self.track, self.style, self.t_land, self.ph = align, track, style, t_land, ph
        self.max_w, self.pulse, self.ph_rgb, self.write, self.gain = max_w, pulse, ph_rgb or rgb, write, gain
        self.dim, self.lit = dim, lit

    def sz(self, res):
        if self.max_w:
            w = max(tw(res, s, 1000, self.font, self.track) for s in ([self.text] + ([self.ph] if self.ph else [])))
            return min(self.size, self.max_w / max(1e-6, w) * 1000)
        return self.size

    def width(self, res, text=None):
        return tw(res, text or self.text, self.sz(res), self.font, self.track)

    def box(self, res, text=None):
        text = text or self.text
        s = self.sz(res)
        w = tw(res, text, s, self.font, self.track)
        x0 = self.x - (w / 2 if self.align == "center" else w if self.align == "right" else 0)
        top = cap_h(res, self.font, s) * 1.1
        desc = 0.22 if any(ch in text for ch in "gjpqy,()$") else 0.06
        return x0, self.y - top, x0 + w, self.y + s * desc

    def bounds(self, res):
        x0, y0, x1, y1 = self.box(res)
        return skia.Rect.MakeLTRB(x0 - 600, y0 - 600, x1 + 600, y1 + 700)

    def cues(self):
        out = []
        kind = {"paint": "slide", "sten": "slide", "flat": "tick"}[self.style]
        if self.t_land is not None and self.t_land > 0:
            out.append(("pop", self.t_land, self.gain + 0.08, {}))
        elif self.t_in > 0:
            out.append((kind, self.t_in, self.gain, {}))
        return out

    def state(self, t):
        """(text, rgb, t_swap) shown at t, or None."""
        if self.t_land is None:
            return self.text, self.rgb, None
        if t < self.t_land:
            return (self.ph, self.ph_rgb, None) if self.ph else None
        return self.text, self.rgb, self.t_land

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or (self.t_in > 0 and t < self.t_in):
            return
        st = self.state(t)
        if st is None:
            return
        text, rgb, swap = st
        g = glow_at(t, self.lit)
        if g > 0:
            rgb = mix(rgb, YEL if self.style != "sten" else INK_RED, g)
        s = self.sz(res)
        x0, y0, x1, y1 = self.box(res, text)
        cx_, cy_ = (x0 + x1) / 2, (y0 + y1) / 2
        c.save()
        sc, k, dy = 1.0, 1.0, 0.0
        t0 = swap if swap is not None else (self.t_in if self.t_in > 0 else None)
        if t0 is not None and t < t0 + max(0.4, self.write):
            if swap is not None or any(ch.isdigit() for ch in text):     # a figure lands whole, never wiped on
                old = (self.ph if text == self.text else self.text) if swap is not None else None
                if old and t < t0 + 0.09:                       # the old one knocked out fast
                    k_old = 1 - ramp(t, t0, 0.09)
                    STYLES[self.style](c, res, old, self.x, self.y, s, self.font,
                                       self.ph_rgb if old == self.ph else self.rgb, a * k_old, self.align, self.track)
                sc = pop_scale(t, t0)
                k = ramp(t, t0, 0.07)
            elif self.style == "flat":
                k = ramp(t, t0, 0.2)
                dy = (1 - ease_out_cubic(ramp(t, t0, 0.3))) * s * 0.25
            else:                                               # paint / stencil: sprayed on, left to right
                u = ramp(t, t0, self.write)
                if u < 1:
                    c.clipRect(skia.Rect.MakeLTRB(x0 - s, y0 - s, x0 + (x1 - x0 + s * 0.1) * ease_in_out(u), y1 + s))
        for tp in self.pulse:
            if tp <= t < tp + 0.34:
                sc *= 1 + 0.07 * math.sin(math.pi * (t - tp) / 0.34)
        if sc != 1.0:
            c.translate(cx_, cy_); c.scale(sc, sc); c.translate(-cx_, -cy_)
        STYLES[self.style](c, res, text, self.x, self.y + dy, s, self.font, rgb, a * k, self.align, self.track)
        c.restore()


class Stroke(It):
    """A painted line along a path, drawn on over dur. dash=(on, off); arrow=size puts an arrowhead at the end."""
    z = 66

    def __init__(self, pts, t_in, dur=0.3, rgb=WHITE, w=22, dash=None, arrow=0.0, t_out=None, sound=True, z=None,
                 alpha=0.94, kind="marker", gain=0.08):
        super().__init__(t_in, t_out, z, sound)
        p = skia.Path()
        p.moveTo(*pts[0])
        for q in pts[1:]:
            p.lineTo(*q)
        self.path, self.pts = p, pts
        self.dur, self.rgb, self.w, self.dash, self.arrow, self.alpha = dur, rgb, w, dash, arrow, alpha
        self.kind, self.gain = kind, gain
        b = p.computeTightBounds()
        m = w + arrow + 60
        self.bb = skia.Rect.MakeLTRB(b.left() - m, b.top() - m, b.right() + m, b.bottom() + m)

    def bounds(self, res):
        return self.bb

    def cues(self):
        return [(self.kind, self.t_in, self.gain, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        a = self.fade(t) * self.alpha
        if a <= 0.01 or (self.t_in > 0 and t < self.t_in):
            return
        u = 1.0 if self.t_in <= 0 or self.dur <= 0 else ease_in_out(ramp(t, self.t_in, self.dur))
        pth = partial_path(self.path, u)
        sh = paint((0, 0, 0), 0.4 * a, stroke=self.w, blur=self.w * 0.5)
        sh.setStrokeCap(skia.Paint.kRound_Cap)
        p = paint(self.rgb, a, stroke=self.w)
        p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
        if self.dash:
            for pp in (p, sh):
                pp.setPathEffect(skia.DashPathEffect.Make(list(self.dash), 0))
        c.save(); c.translate(self.w * 0.15, self.w * 0.3); c.drawPath(pth, sh); c.restore()
        c.drawPath(pth, p)
        if self.arrow and u >= 0.98:
            (xa, ya), (xb, yb) = self.pts[-2], self.pts[-1]
            ang = math.atan2(yb - ya, xb - xa)
            tri = skia.Path()
            tri.moveTo(xb + math.cos(ang) * self.arrow * 0.4, yb + math.sin(ang) * self.arrow * 0.4)
            for sgn in (-1, 1):
                tri.lineTo(xb - self.arrow * math.cos(ang + sgn * 0.55), yb - self.arrow * math.sin(ang + sgn * 0.55))
            tri.close()
            c.drawPath(tri, paint(self.rgb, a))


def route(pts, r=320.0):
    """A cable path through pts with rounded corners."""
    p = skia.Path()
    p.moveTo(*pts[0])
    for i in range(1, len(pts) - 1):
        (x0, y0), (x1, y1), (x2, y2) = pts[i - 1], pts[i], pts[i + 1]
        d0 = math.hypot(x1 - x0, y1 - y0); d1 = math.hypot(x2 - x1, y2 - y1)
        rr = min(r, d0 * 0.5, d1 * 0.5)
        p.arcTo(x1, y1, x2, y2, rr)
    p.lineTo(*pts[-1])
    return p


def seg(path, f0, f1):
    """Part of a path from fraction f0 to f1 of its length."""
    pm = skia.PathMeasure(path, False)
    L_ = pm.getLength()
    dst = skia.Path()
    if f1 > f0:
        pm.getSegment(L_ * f0, L_ * f1, dst, True)
    return dst


def point_at(path, f):
    pm = skia.PathMeasure(path, False)
    pos, tan = pm.getPosTan(pm.getLength() * max(0.0, min(1.0, f)))
    return (pos.x(), pos.y()), (tan.x(), tan.y())


def tube(c, pth, w, rgb, a, sheen=0.55):
    """A round cable seen from above, light from the upper left: shadow, dark edge, body, highlight."""
    if a <= 0.01:
        return
    def sp(rgb_, alpha, width, blur=None):
        p = paint(rgb_, alpha, stroke=width, blur=blur)
        p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
        return p
    c.save(); c.translate(w * 0.22, w * 0.38); c.drawPath(pth, sp((0, 0, 0), 0.6 * a, w * 1.05, w * 0.3)); c.restore()
    c.drawPath(pth, sp(shade(rgb, 0.5), a, w))
    c.drawPath(pth, sp(rgb, a, w * 0.8))
    c.save(); c.translate(-w * 0.13, -w * 0.15)
    c.drawPath(pth, sp(mix(rgb, (255, 255, 255), 0.5), sheen * a, w * 0.22))
    c.restore()


def copper_end(c, x, y, w, a, tx=0.0, ty=1.0):
    """A cut cable end: the jacket ring and the copper strands."""
    c.drawCircle(x, y, w * 0.46, paint((24, 22, 20), a))
    for k in range(7):
        ang = k / 7 * 2 * math.pi
        rr = 0 if k == 0 else w * 0.2
        c.drawCircle(x + math.cos(ang) * rr, y + math.sin(ang) * rr, w * 0.11, paint((214, 136, 72), a))


class Cable(It):
    """A cable along pts (rounded corners), run out from its start over dur from t_in. cut = (frac, t_cut): snipped
    there (copper ends show, a gap opens) and the far part dims. print_txt: ink-jet print repeated along it."""
    z = 30

    def __init__(self, pts, w, rgb, t_in=-5.0, dur=0.0, r=320.0, t_out=None, cut=None, print_txt=None, sound=True,
                 dim=None, lit=(), z=None, gain=0.1):
        super().__init__(t_in, t_out, z, sound)
        self.pts, self.path, self.w, self.rgb, self.dur, self.cut = pts, route(pts, r), w, rgb, dur, cut
        self.print_txt, self.dim, self.lit, self.gain = print_txt, dim, lit, gain
        b = self.path.computeTightBounds()
        m = w * 2 + 200
        self.bb = skia.Rect.MakeLTRB(b.left() - m, b.top() - m, b.right() + m, b.bottom() + m)
        self.length = skia.PathMeasure(self.path, False).getLength()

    def bounds(self, res):
        return self.bb

    def cues(self):
        out = [("slide", self.t_in, self.gain, {})] if (self.t_in > 0 and self.dur > 0) else []
        if self.cut:
            out.append(("snip", self.cut[1], 0.28, {}))
        return out

    def print_on(self, c, res, pth_len, a):
        if not self.print_txt or self.w < 60:
            return
        s = self.w * 0.42
        pm = skia.PathMeasure(self.path, False)
        step = tw(res, self.print_txt, s, "jack", 0.0) + s * 3
        d = s * 2
        f = res.font("jack", s)
        while d + step < pth_len:
            pos, tan = pm.getPosTan(d)
            pos2, tan2 = pm.getPosTan(d + step - s * 3)
            if abs(tan.x() * tan2.y() - tan.y() * tan2.x()) < 0.02:          # a straight run: print it
                ang = math.degrees(math.atan2(tan.y(), tan.x()))
                c.save(); c.translate(pos.x(), pos.y()); c.rotate(ang)
                c.drawString(self.print_txt, 0, s * 0.36, f, paint((236, 236, 230), 0.55 * a))
                c.restore()
            d += step

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or (self.t_in > 0 and t < self.t_in):
            return
        u = 1.0 if self.t_in <= 0 or self.dur <= 0 else ease_in_out(ramp(t, self.t_in, self.dur))
        g = glow_at(t, self.lit)
        rgb = mix(self.rgb, (255, 255, 255), 0.35 * g)
        if g > 0:
            pth = partial_path(self.path, u)
            gp = paint(self.rgb, 0.35 * g * a, stroke=self.w * 3.2, blur=self.w * 1.2)
            gp.setBlendMode(skia.BlendMode.kScreen)
            c.drawPath(pth, gp)
        if self.cut and t >= self.cut[1]:
            f, tc = self.cut
            gap = (self.w * 0.9 + 140 * ease_out_cubic(ramp(t, tc, 0.4))) / self.length
            p1, p2 = seg(self.path, 0, min(u, f - gap / 2)), seg(self.path, f + gap / 2, max(u, f + gap / 2))
            tube(c, p1, self.w, rgb, a)
            tube(c, p2, self.w, shade(rgb, 0.7), a * 0.85)
            for ff in (f - gap / 2, f + gap / 2):
                (x, y), _ = point_at(self.path, ff)
                copper_end(c, x, y, self.w, a)
        else:
            pth = partial_path(self.path, u)
            tube(c, pth, self.w, rgb, a)
            self.print_on(c, res, self.length * u, a)


class LaneCable(It):
    """TRUE SCALE: a straight cable down the measuring lane from (x, y0), parts = [(length, rgb)] end to end, run out
    from t0 to t1 (eased). A white metre-band every `mark` px (1 mark = EUR 1 billion); the copper tip shows."""
    z = 34

    def __init__(self, x, y0, parts, w, t0, t1, mark, print_txt=None, glow_t=None):
        super().__init__(t0 - 0.02, None, None, True)
        self.x, self.y0, self.parts, self.w, self.t0, self.t1, self.mark = x, y0, parts, w, t0, t1, mark
        self.total = sum(p[0] for p in parts)
        self.print_txt, self.glow_t = print_txt, glow_t

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w * 3, self.y0 - 300, self.x + self.w * 3, self.y0 + self.total + 300)

    def cues(self):
        return [("slide", self.t0, 0.16, {}), ("ticks", self.t0 + 0.05, 0.07, {})]

    def length(self, t):
        return self.total * ease_in_out(ramp(t, self.t0, self.t1 - self.t0))

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or t < self.t0:
            return
        L_ = self.length(t)
        y = self.y0
        for (ln, rgb) in self.parts:
            y1 = min(self.y0 + L_, y + ln)
            if y1 > y:
                p = skia.Path(); p.moveTo(self.x, y); p.lineTo(self.x, y1)
                tube(c, p, self.w, rgb, a)
            y += ln
        k = 1
        while k * self.mark <= L_ + 1e-6:                                        # metre bands
            yy = self.y0 + k * self.mark
            c.drawRect(skia.Rect.MakeLTRB(self.x - self.w * 0.42, yy - 14, self.x + self.w * 0.42, yy + 14),
                       paint((246, 246, 240), 0.9 * a))
            k += 1
        if self.print_txt and self.w >= 60:
            s = self.w * 0.36
            f = res.font("jack", s)
            for k in range(int(L_ // self.mark)):
                yy = self.y0 + k * self.mark + self.mark * 0.5
                c.save(); c.translate(self.x, yy); c.rotate(90)
                dtext(c, res, self.print_txt, 0, s * 0.36, s, "jack", paint((240, 240, 234), 0.5 * a), 0.0, "center")
                c.restore()
        copper_end(c, self.x, self.y0 + L_, self.w, a)
        if self.glow_t is not None and t >= self.glow_t:
            g = 0.5 + 0.5 * math.sin((t - self.glow_t) * 4.0)
            add_glow(c, self.x, self.y0 + L_, self.w * 4, WARM, 0.25 * g * a)


def _ply_disc(c, res, x, y, r, rot, a):
    c.save()
    c.clipPath(skia.Path.Circle(x, y, r), skia.ClipOp.kIntersect, True)
    c.translate(x, y); c.rotate(rot)
    pp = skia.Paint(AntiAlias=True); pp.setAlphaf(a)
    tile_rect(c, tex(res, "ply", 1024), skia.Rect.MakeLTRB(-r * 1.5, -r * 1.5, r * 1.5, r * 1.5), BOARD.PLY_W,
              300.0 * (rot % 7), 200.0 * (rot % 5), pp)
    c.restore()


def bolt(c, x, y, r, a=1.0):
    c.drawCircle(x + r * 0.25, y + r * 0.4, r, paint((0, 0, 0), 0.5 * a, blur=r * 0.35))
    hexp = skia.Path()
    for k in range(6):
        ang = math.pi / 6 + k * math.pi / 3
        (hexp.moveTo if k == 0 else hexp.lineTo)(x + math.cos(ang) * r, y + math.sin(ang) * r)
    hexp.close()
    c.drawPath(hexp, lin(x - r, y - r, x + r, y + r, [(206, 210, 214, int(255 * a)), (110, 114, 120, int(255 * a)),
                                                     (60, 62, 66, int(255 * a))], [0.0, 0.5, 1.0]))
    c.drawCircle(x, y, r * 0.5, paint((90, 94, 100), 0.7 * a, stroke=r * 0.12))


class Drum(It):
    """A birch-plywood cable drum lying flat, seen from above: shadow, flange edge, plywood face, six bolt heads, the
    steel hub with its arbor hole. Pops in at t_in (if > 0). lit: moments it lights up (a warm rim and a lift of the
    face); dim = (t, k): it greys out (sold)."""
    z = 40

    def __init__(self, x, y, r, t_in=-5.0, rot=0.0, lit=(), dim=None, t_out=None, sound=True, gain=0.16):
        super().__init__(t_in, t_out, None, sound)
        self.x, self.y, self.r, self.rot, self.lit, self.dim, self.gain = x, y, r, rot, lit, dim, gain

    def bounds(self, res):
        r = self.r * 1.5
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def cues(self):
        out = [("impact", self.t_in, self.gain, {})] if self.t_in > 0 else []
        for tl in self.lit:
            out.append(("click", tl[0] if isinstance(tl, tuple) else tl, 0.12, {}))
        return out

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or (self.t_in > 0 and t < self.t_in):
            return
        x, y, r = self.x, self.y, self.r
        c.save()
        if self.t_in > 0 and t < self.t_in + 0.4:
            sc = pop_scale(t, self.t_in, 0.3, 0.08)
            c.translate(x, y); c.scale(sc, sc); c.translate(-x, -y)
            a *= ramp(t, self.t_in, 0.08)
        g = glow_at(t, self.lit)
        if g > 0:
            add_glow(c, x, y, r * 1.5, WARM, 0.7 * g * a)
        c.drawCircle(x + r * 0.06, y + r * 0.1, r * 1.01, paint((0, 0, 0), 0.65 * a, blur=r * 0.07))
        c.drawCircle(x, y, r, paint((120, 92, 58), a))                                    # the flange's edge
        _ply_disc(c, res, x, y, r * 0.975, self.rot, a)
        c.drawCircle(x, y, r * 0.975, rad(x - r * 0.4, y - r * 0.45, r * 1.6,
                                          [(255, 244, 220, int(46 * a)), (0, 0, 0, 0), (0, 0, 0, int(95 * a))], [0.0, 0.45, 1.0]))
        c.drawCircle(x, y, r * 0.975, paint((70, 52, 32), 0.7 * a, stroke=r * 0.012))
        pr = lin(x - r, y - r, x + r, y + r, [(255, 240, 210, int(120 * a)), (255, 240, 210, 0), (0, 0, 0, 0)], [0.0, 0.35, 1.0])
        pr.setStyle(skia.Paint.kStroke_Style); pr.setStrokeWidth(r * 0.018)
        c.drawCircle(x, y, r * 0.99, pr)
        for k in range(6):                                                                # tie-rod bolt heads
            ang = math.pi / 6 + k * math.pi / 3 + math.radians(self.rot)
            bolt(c, x + math.cos(ang) * r * 0.86, y + math.sin(ang) * r * 0.86, r * 0.035, a)
        h = r * 0.15                                                                      # the hub plate
        c.drawCircle(x + h * 0.1, y + h * 0.16, h, paint((0, 0, 0), 0.5 * a, blur=h * 0.15))
        c.drawCircle(x, y, h, lin(x - h, y - h, x + h, y + h, [(196, 200, 206, int(255 * a)), (112, 116, 122, int(255 * a)),
                                                               (66, 68, 72, int(255 * a))], [0.0, 0.5, 1.0]))
        for k in range(4):
            ang = math.pi / 4 + k * math.pi / 2
            c.drawCircle(x + math.cos(ang) * h * 0.68, y + math.sin(ang) * h * 0.68, h * 0.1, paint((50, 52, 56), 0.9 * a))
        c.drawCircle(x, y, h * 0.42, paint((8, 8, 9), a))                                 # the arbor hole
        c.drawCircle(x - h * 0.06, y - h * 0.08, h * 0.42, paint((70, 72, 76), 0.5 * a, stroke=h * 0.05))
        if g > 0:
            c.drawCircle(x, y, r * 0.975, paint((255, 236, 200), 0.14 * g * a))
            gp = paint(YEL, 0.9 * g * a, stroke=r * 0.06)
            c.drawCircle(x, y, r * 1.03, gp)
        if self.dim:
            k = ramp(t, self.dim[0], 0.5) * (1 - self.dim[1])
            if k > 0:
                c.drawCircle(x, y, r * 1.0, paint((10, 10, 12), 0.75 * k * a))
        c.restore()


# icons (unit box 0..1, y down), stencil-filled with even-odd holes
def icon_path(kind):
    p = skia.Path()
    if kind == "tree":
        for (w, y0, y1) in ((0.28, 0.0, 0.34), (0.4, 0.2, 0.58), (0.5, 0.42, 0.82)):
            p.moveTo(0.5, y0); p.lineTo(0.5 + w, y1); p.lineTo(0.5 - w, y1); p.close()
        p.addRect(skia.Rect.MakeLTRB(0.43, 0.82, 0.57, 1.0))
    elif kind == "boot":
        p.moveTo(0.18, 0.0); p.lineTo(0.56, 0.0); p.lineTo(0.56, 0.58)
        p.cubicTo(0.66, 0.62, 0.92, 0.66, 0.98, 0.80); p.lineTo(0.98, 0.94); p.lineTo(0.12, 0.94)
        p.lineTo(0.12, 1.0); p.lineTo(0.98, 1.0); p.lineTo(0.98, 0.94)
        p.lineTo(0.12, 0.94); p.lineTo(0.14, 0.62); p.close()
        p.addRect(skia.Rect.MakeLTRB(0.16, 0.05, 0.54, 0.1))
    elif kind == "cable":
        p.addCircle(0.5, 0.5, 0.5)
        p.addCircle(0.5, 0.5, 0.36)
        for k in range(3):
            ang = -math.pi / 2 + k * 2 * math.pi / 3
            p.addCircle(0.5 + math.cos(ang) * 0.17, 0.5 + math.sin(ang) * 0.17, 0.13)
        p.setFillType(skia.PathFillType.kEvenOdd)
    elif kind == "phone":
        p.addRRect(rrect(0.2, 0.0, 0.8, 1.0, 0.12))
        p.addRRect(rrect(0.28, 0.12, 0.72, 0.46, 0.04))
        for i in range(4):
            for j in range(3):
                p.addCircle(0.36 + j * 0.14, 0.56 + i * 0.11, 0.04)
        p.addRRect(rrect(0.4, 0.04, 0.6, 0.07, 0.015))
        p.setFillType(skia.PathFillType.kEvenOdd)
    elif kind == "mast":
        p.moveTo(0.5, 0.02); p.lineTo(0.66, 1.0); p.lineTo(0.34, 1.0); p.close()
        p.moveTo(0.5, 0.22); p.lineTo(0.585, 0.92); p.lineTo(0.415, 0.92); p.close()
        p.setFillType(skia.PathFillType.kEvenOdd)
        for s in (-1, 1):
            for k, rr in enumerate((0.16, 0.28)):
                arc = skia.Path()
                rect = skia.Rect.MakeLTRB(0.5 - rr, 0.16 - rr, 0.5 + rr, 0.16 + rr)
                arc.addArc(rect, -40 if s > 0 else 140, 80)
                st = skia.Path()
                skia.StrokeRec(skia.StrokeRec.InitStyle.kFill_InitStyle)
                pp = skia.Paint(); pp.setStyle(skia.Paint.kStroke_Style); pp.setStrokeWidth(0.045)
                pp.getFillPath(arc, st)
                p.addPath(st)
    elif kind == "patent":
        p.moveTo(0.18, 0.0); p.lineTo(0.66, 0.0); p.lineTo(0.84, 0.18); p.lineTo(0.84, 1.0); p.lineTo(0.18, 1.0); p.close()
        for k in range(4):
            p.addRect(skia.Rect.MakeLTRB(0.28, 0.24 + k * 0.1, 0.72, 0.28 + k * 0.1))
        p.addCircle(0.62, 0.78, 0.12)
        p.setFillType(skia.PathFillType.kEvenOdd)
    return p


class Icon(It):
    """A stencil icon on plywood (style 'sten', dark ink) or a painted floor outline (style 'outline'), size h,
    centred at (x, y)."""
    z = 68

    def __init__(self, kind, x, y, h, t_in=-5.0, rgb=INK, style="sten", t_out=None, sound=False, dim=None, w=None):
        super().__init__(t_in, t_out, None, sound)
        self.kind, self.x, self.y, self.h, self.rgb, self.style, self.dim = kind, x, y, h, rgb, style, dim
        self.w = w or 28.0

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.h, self.y - self.h, self.x + self.h, self.y + self.h)

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or (self.t_in > 0 and t < self.t_in):
            return
        k = ramp(t, self.t_in, 0.15) if self.t_in > 0 else 1.0
        a *= k
        p = icon_path(self.kind)
        m = skia.Matrix.Translate(self.x - self.h / 2, self.y - self.h / 2); m.preScale(self.h, self.h)
        q = skia.Path(); p.transform(m, q)
        if self.style == "outline":
            c.save(); c.translate(self.w * 0.15, self.w * 0.3)
            c.drawPath(q, paint((0, 0, 0), 0.4 * a, stroke=self.w, blur=self.w * 0.5)); c.restore()
            pp = paint(self.rgb, 0.93 * a, stroke=self.w); pp.setStrokeJoin(skia.Paint.kRound_Join)
            c.drawPath(q, pp)
        else:
            c.drawPath(q, paint(self.rgb, 0.16 * a, blur=self.h * 0.03))
            r = q.computeTightBounds().makeOutset(self.h * 0.05, self.h * 0.05)
            c.saveLayer(r, None)
            c.drawPath(q, paint(self.rgb, 0.92 * a))
            wear(c, res, r, 0.35)
            c.restore()


class Tag(It):
    """A white plastic flag tag zip-tied to a cable: (x, y) = the tag's top-left; tie = the point on the cable."""
    z = 72

    def __init__(self, lines, x, y, size, t_in, tie=None, bg=TAG, ink=(24, 24, 26), font="tag", t_out=None,
                 sound=True, gain=0.22, rot=0.0):
        super().__init__(t_in, t_out, None, sound)
        self.lines, self.x, self.y, self.size, self.tie = lines, x, y, size, tie
        self.bg, self.ink, self.font, self.gain, self.rot = bg, ink, font, gain, rot

    def wh(self, res):
        w = max(tw(res, s, self.size, self.font, 0.02) for s in self.lines) + self.size * 1.1
        return w, self.size * (0.5 + 1.25 * len(self.lines))

    def box(self, res):
        w, h = self.wh(res)
        return self.x, self.y, self.x + w, self.y + h

    def bounds(self, res):
        w, h = self.wh(res)
        x0, y0 = min(self.x, (self.tie or (self.x, 0))[0]), min(self.y, (self.tie or (0, self.y))[1])
        return skia.Rect.MakeLTRB(x0 - 300, y0 - 300, self.x + w + 300, self.y + h + 300)

    def cues(self):
        return [("click", self.t_in, self.gain, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or (self.t_in > 0 and t < self.t_in):
            return
        w, h = self.wh(res)
        sc = pop_scale(t, self.t_in, 0.22, 0.12) if self.t_in > 0 else 1.0
        a *= ramp(t, self.t_in, 0.06) if self.t_in > 0 else 1.0
        x0, y0, x1, y1 = self.x, self.y, self.x + w, self.y + h
        if self.tie:                                                                 # the zip tie
            tx, ty = self.tie
            ax, ay = (x0 + h * 0.3, (y0 + y1) / 2)
            c.drawLine(tx, ty, ax, ay, paint((0, 0, 0), 0.45 * a, stroke=34, blur=10))
            c.drawLine(tx, ty, ax, ay, paint((40, 40, 44), a, stroke=24))
            c.drawCircle(tx, ty, 34, paint((40, 40, 44), a))
        c.save()
        c.translate(x0, y0); c.rotate(self.rot); c.scale(sc, sc); c.translate(-x0, -y0)
        rr = h * 0.18
        d = self.size * 0.07
        c.drawRRect(rrect(x0 + d, y0 + d * 1.6, x1 + d, y1 + d * 1.6, rr), paint((0, 0, 0), 0.5 * a, blur=self.size * 0.1))
        c.drawRRect(rrect(x0, y0, x1, y1, rr), lin(0, y0, 0, y1, [mix(self.bg, (255, 255, 255), 0.4) + (int(255 * a),),
                                                                  shade(self.bg, 0.9) + (int(255 * a),)]))
        c.drawCircle(x0 + h * 0.3 if len(self.lines) == 1 else x0 + self.size * 0.35, (y0 + y1) / 2, self.size * 0.12,
                     paint((60, 60, 64), a))
        ch = cap_h(res, self.font, self.size)
        for i, s in enumerate(self.lines):
            yy = y0 + self.size * 0.25 + ch + i * self.size * 1.25 + (self.size * 1.25 - ch) / 2 - self.size * 0.12
            dtext(c, res, s, x0 + self.size * 0.75, yy, self.size, self.font, paint(self.ink, 0.95 * a), 0.02, "left")
        c.restore()


class Coil(It):
    """Set dressing: a coil of spare cable lying on the floor (a flat spiral)."""
    z = 32

    def __init__(self, x, y, r0, r1, turns, w, rgb):
        super().__init__(-5.0, None, None, False)
        p = skia.Path()
        n = int(turns * 90)
        for i in range(n + 1):
            u = i / n
            ang = u * turns * 2 * math.pi
            rr = r0 + (r1 - r0) * u
            (p.moveTo if i == 0 else p.lineTo)(x + math.cos(ang) * rr, y + math.sin(ang) * rr)
        self.path, self.x, self.y, self.r1, self.w, self.rgb = p, x, y, r1, w, rgb

    def bounds(self, res):
        r = self.r1 + 400
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def draw(self, c, res, t):
        tube(c, self.path, self.w, self.rgb, 0.9, 0.4)


class Floor(Item):
    """The static world: concrete (tiled), the warm pools of the work lamps, worn yellow lane lines, hatched
    keep-clear boxes and the measuring lane with its painted ruler (one tick per EUR 1 billion). Drawn every frame;
    Band draws it again under the captions."""
    z = -100

    def __init__(self):
        super().__init__(-5.0, None, None, False)

    def draw(self, c, res, t, empty=False):
        v = res.view
        tile_rect(c, tex(res, "concrete", 1024), v, BOARD.CONC_W, 0, 0)
        for (cx, cy) in [(XL, R[k] + 2700) for k in range(4)] + [(XR, R[k] + 2600) for k in range(4)] + \
                        [(0.0, YS + 2500), (0.0, YS + 7500)]:
            if v.top() - 4000 < cy < v.bottom() + 4000:
                add_glow(c, cx, cy, 4200, WARM, 0.07, 0.9)
        # worn yellow lane lines: the outer aisles and the walkway between the columns
        for x in (-4950.0, -4800.0, 4800.0, 4950.0, -330.0, 330.0):
            if v.left() - 100 < x < v.right() + 100:
                y0, y1 = max(v.top(), -3000), min(v.bottom(), YS - 900 if abs(x) < 400 else 40000)
                if y1 > y0:
                    c.drawLine(x, y0, x, y1, paint(YEL, 0.42, stroke=60))
        # hatched keep-clear boxes in the empty bays
        for (hx, hy, hw_, hh_) in ((XR, R[2] + 600, 1700, 1100), (XR, R[2] + 4700, 1700, 900)):
            r = skia.Rect.MakeLTRB(hx - hw_, hy, hx + hw_, hy + hh_)
            if skia.Rect.Intersects(r, v):
                c.save(); c.clipRect(r)
                for k in range(-12, 24):
                    x = hx - hw_ + k * 260
                    c.drawLine(x, hy + hh_, x + hh_, hy, paint(YEL, 0.38, stroke=70))
                c.restore()
                c.drawRect(r, paint(YEL, 0.45, stroke=60))
        # the measuring lane: edges, START bar, a tick per EUR 1 billion, labels every 5
        lane = skia.Rect.MakeLTRB(-LANE_HW - 1200, YS - 1000, LANE_HW + 100, YS + 10900)
        if skia.Rect.Intersects(lane, v):
            for x in (-LANE_HW, LANE_HW):
                c.drawLine(x, YS - 700, x, YS + 10500, paint(YEL, 0.55, stroke=70))
            c.drawLine(-LANE_HW, YS, LANE_HW, YS, paint(WHITE, 0.8, stroke=60))
            for k in range(1, 21):
                y = YS + k * F.PX_PER_BN
                major = k % 5 == 0
                c.drawLine(-LANE_HW + 60, y, LANE_HW - 60, y, paint(WHITE, 0.5 if major else 0.22, stroke=26 if major else 12))
                if major:
                    lab = f"{F.EUR}{k}B"
                    s = 360.0
                    yy = y + cap_h(res, "note", s) / 2
                    dtext(c, res, lab, -LANE_HW - 140, yy, s, "note", paint((0, 0, 0), 0.5, blur=20), 0.0, "right")
                    dtext(c, res, lab, -LANE_HW - 140, yy, s, "note", paint(WHITE, 0.7), 0.0, "right")


class Band(Item):
    """Bottom (top=False): from y down, the floor again, empty and darkened, so the captions and the fixed lines sit
    on a plain floor and nothing of the story shows through. Top (top=True): a dark fade (the player's icons)."""
    z = 95

    def __init__(self, floor, y, top, soft=0.022):
        super().__init__(-5.0, None, None, False)
        self.floor, self.y, self.top, self.soft = floor, y, top, soft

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
        if not self.top:
            c.save(); c.clipRect(r); c.setMatrix(m)
            self.floor.draw(c, res, t)
            c.restore()
            c.drawRect(r, lin(0, y0, 0, H, [(0, 0, 0, 120), (0, 0, 0, 150), (0, 0, 0, 195)], [0.0, 0.3, 1.0]))
        else:
            c.drawRect(r, paint((0, 0, 0), 0.55))
        mk = lin(0, y0, 0, y1, [(0, 0, 0, 0), (0, 0, 0, 255)])
        mk.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(skia.Rect.MakeLTRB(0, min(y0, y1), W, max(y0, y1)), mk)
        c.restore()
        c.restore()


class Disclaimer(Item):
    """The fixed lines just under the scene, all film long."""
    z = 97

    def __init__(self, lines, frac_y=0.684, size_frac=0.0145, gap=0.023):
        super().__init__(-5.0, None, None, False)
        self.lines, self.fy, self.fs, self.gap = lines, frac_y, size_frac, gap

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, H = size.width(), size.height()
        c.save(); c.resetMatrix()
        fs = min([H * self.fs] + [fit(res, s, 0.78 * W, "fixed", 0.02) for s in self.lines])
        for i, s in enumerate(self.lines):
            x, y = 0.465 * W, H * (self.fy + i * self.gap)
            dtext(c, res, s, x, y, fs, "fixed", paint((0, 0, 0), 0.85, blur=fs * 0.25), 0.02, "center")
            dtext(c, res, s, x, y, fs, "fixed", paint((226, 230, 226), 0.92), 0.02, "center")
        c.restore()


# ------------------------------------------------------------------ build
def build_film(doc):
    global LOOP
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    # the delivered video has round(dur * fps) - 3 frames (the AAC mux's -shortest drops the last three)
    LOOP = (round(dur * 30) - 3) / 30
    BOARD.make()
    look = dict(board="concrete.png", bg=BG, grade=(1.0, 1.0, 1.0), grain=0.016, glow=0.14, vignette=0.45, curve=0.12,
                dim=DIM)
    film = Film(dur, fps=30, look=look)
    kit.use_look("night")
    film.fade_in, film.fade_out = 0.0, 0.0                       # the last frame IS the first frame
    film.room_tone = [[0, dur]]
    add = film.add
    film._frames = []
    film._labels = []
    res = doc.res()

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.22, zmax=1.6, radius=None, anchor="center"):
        """Camera key that frames the world box x0..x1, y0..y1 between LEFT_F..RIGHT_F and TOP_F..BOT_F."""
        zw, zh = (RIGHT_F - LEFT_F) * FW / (x1 - x0), (BOT_F - TOP_F) * FH / (y1 - y0)
        z = min(zmax, zw, zh) * k
        film._frames.append((round(t, 2), round(zw, 3), round(zh, 3)))
        cx = (x0 + x1) / 2 + (0.5 - (LEFT_F + RIGHT_F) / 2) * FW / z
        cy = (y0 + y1) / 2 + (0.5 - (TOP_F + BOT_F) / 2) * FH / z
        if anchor == "top":
            cy = y0 + (0.5 - TOP_F) * FH / z
        elif anchor == "bottom":
            cy = y1 - (BOT_F - 0.5) * FH / z
        film.cam(t, cx, cy, z, rot)
        lx, ly = light or ((x0 + x1) / 2, (y0 + y1) / 2)
        film.focus(t, lx, ly, radius or 0.66 * FH / z, strength)
        return z

    def wd(*a, **kw):
        it = add(Word(*a, **kw))
        film._labels.append(it)
        return it

    def tag(*a, **kw):
        it = add(Tag(*a, **kw))
        film._labels.append(it)
        return it

    hold0 = math.ceil((dur - 0.6) * 30) / 30                     # the last 0.6 s hold the frame-0 key

    # ------------------------------------------------------------ word times
    t1_nineteen, t1_sales, t1_twenty = W(1, "nineteen"), W(1, "sales"), W(1, "twenty")
    t2_doesnt, t2_phones, t2_anymore = W(2, "doesn't"), W(2, "phones"), W(2, "anymore")
    t3_eighteen, t3_pulp, t3_finland = W(3, "eighteen"), W(3, "pulp"), W(3, "Finland")
    t4_merged, t4_rubber, t4_boots, t4_cables = W(4, "merged"), W(4, "rubber"), W(4, "boots"), W(4, "cables")
    t5_nineties, t5_phones, t5_famous = W(5, "nineties"), W(5, "phones"), W(5, "famous")
    t6_april, t6_sold, t6_microsoft = W(6, "April"), W(6, "sold"), W(6, "Microsoft")
    t7_deal, t7_five, t7_billion = W(7, "deal"), W(7, "five"), W(7, "billion")
    t8_kept, t8_network, t8_patents = W(8, "kept"), W(8, "network"), W(8, "patents")
    t9_now, t9_bring, t9_three, t9_times = W(9, "Now"), W(9, "bring"), W(9, "three"), W(9, "times")
    t10 = [W(10, w_) for w_ in ("Pulp", "boots", "cables", "phones", "networks")]
    t10_off = E(10) + 0.25
    t11_product, t11_die, t11_company, t11_lives = W(11, "product"), W(11, "die"), W(11, "company"), W(11, "lives")
    t12_judge, t12_business, t12_logo = W(12, "Judge"), W(12, "business"), W(12, "logo")
    t13_so, t13_dead = W(13, "So"), W(13, "dead")

    # ============================================================ the world
    floor = Floor()
    film.items[film.items.index(film.board)] = floor
    film.board = floor

    def box(key, y0, y1, pad=80.0, hw=HW):
        cx, ry = CLUSTERS[key]
        return (cx - hw - pad, ry + y0, cx + hw + pad, ry + y1)

    # ============================================================ A: the hook (frame 0, lines 1, 2 and 13)
    xa, ya = CLUSTERS["A"]
    q1 = wd("IS NOKIA", xa - HW, ya + 1250, 720, "paint", YEL, align="left")
    q2 = wd("DEAD?", xa - HW, ya + 2000, 720, "paint", YEL, align="left")
    qb = q2.box(res)
    ph_x = (qb[2] + xa + HW) / 2 + 60
    ph_h = 1180.0
    add(Icon("phone", ph_x, ya + 1430, ph_h, rgb=WHITE, style="outline", w=34))
    strike = add(Stroke([(ph_x + 420, ya + 1430 - 600), (ph_x - 420, ya + 1430 + 600)], t2_doesnt - 0.02, dur=0.18,
                        rgb=RED, w=70, t_out=L(9), kind="slide", gain=0.2))
    da = add(Drum(xa, ya + 3750, 1350, rot=12))
    wd(F.SALES_LABEL_TXT, xa, ya + 3750 - 840, 220, "sten", INK, style="sten", track=0.04)
    sales_a = wd(F.SALES_TXT, xa, ya + 3750 - 260, 700, "stenw", INK, style="sten", pulse=(t1_nineteen - 0.03,))
    add(Cable([(xa + 1150, ya + 4450), (xa + 1700, ya + 5000), (xa + 2700, ya + 5000)], 120, BLUE, r=400))
    hmd = tag(["PHONES WITH THE NOKIA NAME:", "MADE UNDER LICENCE BY HMD"], xa - HW, ya + 5300, 165, t2_anymore - 0.1,
              t_out=L(9))
    assert hmd.box(res)[2] < xa + HW + 60, ("HMD tag too wide", hmd.box(res))
    assert qb[2] + 200 < ph_x - ph_h * 0.3, "phone hits DEAD?"
    assert q1.box(res)[2] < ph_x - ph_h * 0.3 or ya + 1250 < ya + 1430 - ph_h / 2, "phone hits IS NOKIA"

    # ============================================================ B: 1865, the pulp mill (line 3)
    xb, yb = CLUSTERS["B"]
    dby = yb + 2750
    wd("WHERE IT BEGAN", xb - HW, yb + 850, 300, "paint", WHITE, align="left", t_in=L(3) - 0.35)
    add(Drum(xb, dby, 1300, rot=-20, lit=((t10[0], t10_off),)))
    wd(f"{F.FOUNDED}", xb, dby - 300, 560, "stenw", INK, style="sten", t_in=t3_eighteen - 0.03, lit=((t10[0], t10_off),))
    add(Icon("tree", xb, dby + 520, 560, t_in=t3_pulp - 0.05))
    wd("PULP MILL", xb, dby + 1040, 260, "sten", INK, style="sten", t_in=t3_pulp + 0.05)
    wd("TAMMERKOSKI RAPIDS", xb - HW, dby + 1300 + 330, 210, "note", WHITE, align="left", style="flat",
       t_in=t3_finland - 0.1)
    wd("FINLAND", xb - HW, dby + 1300 + 590, 210, "note", WHITE, align="left", style="flat", t_in=t3_finland)

    # ============================================================ C: the 1967 merger (line 4)
    xc, yc = CLUSTERS["C"]
    dcy = yc + 2750
    rc = 800.0
    xc1, xc2 = xc - 1000, xc + 1000
    wd(f"{F.MERGER}", xc - HW, yc + 900, 460, "paint", YEL, align="left", t_in=t4_merged - 0.05)
    mg = wd("MERGER", xc - HW, yc + 1450, 460, "paint", YEL, align="left", t_in=t4_merged + 0.1)
    assert mg.box(res)[2] < xc - 200, ("MERGER hits the cable", mg.box(res))
    add(Drum(xc1, dcy, rc, rot=40, t_in=t4_rubber - 0.08, lit=((t10[1], t10_off),)))
    add(Drum(xc2, dcy, rc, rot=-35, t_in=t4_cables - 0.08, lit=((t10[2], t10_off),)))
    wd("BOOTS", xc1, dcy - 300, 300, "sten", INK, style="sten", t_in=t4_boots - 0.05, lit=((t10[1], t10_off),))
    add(Icon("boot", xc1, dcy + 400, 430, t_in=t4_boots))
    wd("CABLES", xc2, dcy - 300, 300, "sten", INK, style="sten", t_in=t4_cables - 0.03, lit=((t10[2], t10_off),))
    add(Icon("cable", xc2, dcy + 400, 400, t_in=t4_cables + 0.05))
    wd("RUBBER WORKS", xc - HW, dcy + rc + 330, 190, "note", WHITE, align="left", style="flat", t_in=t4_rubber)
    wd(f"EST. {F.RUBBER_WORKS_FOUNDED}", xc - HW, dcy + rc + 560, 190, "note", PRINT2, align="left", style="flat",
       t_in=t4_rubber + 0.1)
    wd("CABLE WORKS", xc + HW, dcy + rc + 330, 190, "note", WHITE, align="right", style="flat", t_in=t4_cables)
    wd(f"EST. {F.CABLE_WORKS_FOUNDED}", xc + HW, dcy + rc + 560, 190, "note", PRINT2, align="right", style="flat",
       t_in=t4_cables + 0.1)

    # ============================================================ D: phones (lines 5, 6)
    xd, yd = CLUSTERS["D"]
    ddy = yd + 2750
    rd = 1150.0
    sold = t6_sold - 0.02
    add(Drum(xd, ddy, rd, rot=8, t_in=L(5) - 0.15, lit=(t5_famous, t10[3]), dim=(sold + 0.3, 0.55)))
    wd(f"{F.PHONES_FROM_TXT}{F.DASH}{F.SALE_YEAR}", xd, ddy - 720, 200, "sten", INK, style="sten", t_in=t5_nineties - 0.05,
       dim=(sold + 0.3, 0.55))
    wd("PHONES", xd, ddy - 260, 400, "sten", INK, style="sten", t_in=t5_phones - 0.05, dim=(sold + 0.3, 0.55),
       lit=(t10[3],))
    add(Icon("phone", xd, ddy + 560, 640, t_in=t5_phones, dim=(sold + 0.3, 0.55)))

    # ============================================================ the company cable (1865 -> 1967 -> phones)
    y_cut = yd + 1050
    add(Cable([(xb, dby + 1250), (xb, yc + 1500)], 110, CREAM_C, print_txt=f"{F.FOUNDED} WOOD PULP", lit=((t10[0], t10_off),)))
    add(Cable([(xc, yc + 1500), (xc, dcy + 1300)], 110, CREAM_C, print_txt=f"{F.FOUNDED} WOOD PULP"))
    add(Cable([(xc1 + rc * 0.6, dcy + rc * 0.6), (xc - 170, dcy + 1100), (xc - 170, dcy + 1300)], 100, BLACK_C,
              t_in=t4_boots, dur=0.4, r=260, lit=((t10[1], t10_off),)))
    add(Cable([(xc2 - rc * 0.6, dcy + rc * 0.6), (xc + 170, dcy + 1100), (xc + 170, dcy + 1300)], 100, ORANGE_C,
              t_in=t4_cables + 0.05, dur=0.4, r=260, lit=((t10[2], t10_off),)))
    add(Splice(xc, dcy + 1420, 520, 260, t_in=t4_cables + 0.3))
    main = add(Cable([(xc, dcy + 1550), (xd, ddy - rd + 30)], 150, BLACK_C, t_in=L(5) - 0.3, dur=0.5,
                     cut=((y_cut - (dcy + 1550)) / (ddy - rd + 30 - (dcy + 1550)), sold), print_txt=f"NOKIA {F.MERGER}",
                     lit=(t5_famous,)))
    st = tag(["SOLD TO MICROSOFT", F.SALE_DATE_TXT], xd - HW - 20, y_cut + 150, 180, sold + 0.12, tie=(xd, y_cut - 260))
    assert st.box(res)[2] < xd - 150, ("sold tag hits the cable", st.box(res))

    # ============================================================ the deal (line 7): grey cable into the lane
    add(Cable([(xd, ddy + rd - 40), (xd, YS - 1300), (XD, YS - 1300), (XD, YS + 2)], 150, GREY_C, t_in=t6_microsoft,
              dur=0.6, r=420))
    add(LaneCable(XD, YS, [(F.LEN_DEAL, GREY_C)], 180, t7_deal - 0.05, t7_five - 0.03, F.PX_PER_BN,
                  print_txt=f"{F.SALE_YEAR} DEAL"))
    yde = YS + F.LEN_DEAL
    deal_w = wd(F.DEAL_TXT, XD, yde + 900, 680, "paint", WHITE, t_in=t7_five - 0.04, gain=0.2)
    wd(f"{F.SALE_YEAR} PHONE DEAL", XD, yde + 1300, 260, "note", WHITE, style="flat", t_in=t7_five + 0.1)
    wd(f"{F.DEAL_BUS_TXT} PHONE BUSINESS", XD, yde + 1640, 200, "note", PRINT2, style="flat", t_in=t7_five + 0.3,
       t_out=t9_now - 0.3)
    wd(f"+ {F.DEAL_PAT_TXT} PATENT LICENCE", XD, yde + 1890, 200, "note", PRINT2, style="flat", t_in=t7_five + 0.4,
       t_out=t9_now - 0.3)
    sk1 = wd("1 MARK =", -LANE_HW - 140, YS + 520, 300, "note", WHITE, align="right", style="flat", t_in=t7_deal - 0.1)
    sk2 = wd(f"{F.EUR}1 BILLION", -LANE_HW - 140, YS + 900, 300, "note", WHITE, align="right", style="flat", t_in=t7_deal)
    assert deal_w.box(res)[2] < XS - 200, ("deal label hits the sales cable", deal_w.box(res))

    # ============================================================ E: kept (line 8)
    xe, ye = CLUSTERS["E"]
    dey = ye + 2750
    xe1, re1 = xe - 750, 950.0
    xe2, re2 = xe + 1170, 620.0
    kp = wd("KEPT", xe - HW, ye + 1520, 460, "paint", YEL, align="left", t_in=t8_kept - 0.05)
    add(Drum(xe1, dey, re1, rot=25, t_in=t8_network - 0.1, lit=((t10[4], t10_off),)))
    add(Drum(xe2, dey, re2, rot=-10, t_in=t8_patents - 0.1))
    wd("NETWORK", xe1, dey - 420, 230, "sten", INK, style="sten", t_in=t8_network - 0.05, lit=((t10[4], t10_off),))
    wd("GEAR", xe1, dey - 170, 230, "sten", INK, style="sten", t_in=t8_network + 0.05, lit=((t10[4], t10_off),))
    add(Icon("mast", xe1, dey + 470, 440, t_in=t8_network + 0.1))
    wd("PATENTS", xe2, dey - 190, 165, "sten", INK, style="sten", t_in=t8_patents - 0.03)
    add(Icon("patent", xe2, dey + 300, 300, t_in=t8_patents + 0.05))
    yb_e = yd + 500
    add(Cable([(xd, yb_e), (xe1, yb_e), (xe1, dey - re1 + 30)], 130, BLUE, t_in=t8_kept, dur=0.5, r=360,
              print_txt="NETWORKS", lit=((t10[4], t10_off),)))
    add(Cable([(xd, yb_e + 230), (xe2, yb_e + 230), (xe2, dey - re2 + 30)], 100, GOLD, t_in=t8_patents - 0.15, dur=0.45,
              r=300))
    # their cables run down to the lane and splice into the sales cable
    add(Cable([(xe1, dey + re1 - 40), (xe1, YS - 900), (XS, YS - 900), (XS, YS - 300)], 150, BLUE, t_in=t9_now - 0.25,
              dur=0.35, r=420))
    add(Cable([(xe2, dey + re2 - 40), (xe2, YS - 650), (XS + 120, YS - 650), (XS + 120, YS - 300)], 100, GOLD,
              t_in=t9_now - 0.2, dur=0.35, r=300))
    add(Splice(XS + 40, YS - 210, 300, 300, t_in=t9_now - 0.05, vertical=True))

    # ============================================================ the lane (line 9): TRUE SCALE
    t_run0, t_run1 = t9_now + 0.05, t9_three - 0.05
    add(LaneCable(XS, YS, [(F.LEN_BLUE, BLUE), (F.LEN_GOLD, GOLD)], 180, t_run0, t_run1, F.PX_PER_BN,
                  print_txt=f"FY{F.SALES_YEAR} SALES", glow_t=t9_three + 0.1))
    yse = YS + F.LEN_SALES
    mult = wd(F.MULT_TXT, XD - 30, YS + 6300, 1400, "paint", YEL, t_in=t9_three - 0.04, gain=0.24, max_w=1900)
    assert mult.box(res)[2] < XS - 200 and mult.box(res)[0] > -LANE_HW + 60, ("3.7x does not fit", mult.box(res))
    sales_lab = wd(f"FY{F.SALES_YEAR} NET SALES", XD - 1050, yse - 1000, 300, "note", WHITE, align="left", style="flat",
                   t_in=t9_three + 0.05)
    sales_l = wd(F.SALES_TXT, XD - 1050, yse - 100, 820, "paint", WHITE, align="left", t_in=t9_three + 0.05)
    assert sales_l.box(res)[2] < XS - 160, ("sales label hits its cable", sales_l.box(res))
    assert mult.box(res)[3] + 300 < sales_lab.box(res)[1], "3.7x hits the sales label"
    assert mult.box(res)[1] > yde + 2100, "3.7x hits the deal notes"
    xr = LANE_HW + 220
    wd(f"FY{F.SALES_YEAR}, BY CUSTOMER", xr, YS + F.LEN_BLUE * 0.5 - 860, 230, "note", PRINT2, align="left",
       style="flat", t_in=t9_times)
    wd("NETWORK", xr, YS + F.LEN_BLUE * 0.5 - 380, 330, "note", BLUE, align="left", style="flat", t_in=t9_times + 0.05)
    wd("CUSTOMERS", xr, YS + F.LEN_BLUE * 0.5, 330, "note", BLUE, align="left", style="flat", t_in=t9_times + 0.05)
    wd(F.NETWORK_TXT, xr, YS + F.LEN_BLUE * 0.5 + 560, 520, "paint", BLUE, align="left", t_in=t9_times + 0.1)
    wd("PATENT LICENSEES", xr, yse - 260, 300, "note", GOLD, align="left", style="flat", t_in=t9_times + 0.2)
    wd(F.LICENSEES_TXT, xr, yse + 300, 440, "paint", GOLD, align="left", t_in=t9_times + 0.25)

    # ============================================================ F11: product != company (line 11)
    xf, yf = CLUSTERS["F11"]
    wd("LESSON", xf - HW, yf + 900, 340, "paint", WHITE, align="left", t_in=L(11) - 0.35)
    prod = wd("PRODUCT", xf - HW, yf + 2050, 760, "paint", WHITE, align="left", t_in=t11_product - 0.05)
    pb = prod.box(res)
    add(Icon("phone", (pb[2] + xf + HW) / 2, yf + 1700, 760, rgb=WHITE, style="outline", w=30, t_in=t11_product))
    add(Stroke([((pb[2] + xf + HW) / 2 + 300, yf + 1300), ((pb[2] + xf + HW) / 2 - 300, yf + 2100)], t11_die - 0.03,
               dur=0.16, rgb=RED, w=60, kind="slide", gain=0.16))
    chq = cap_h(res, "paint", 760)
    nx0, nyb = xf - HW + 40, yf + 3000
    for k_, fy in enumerate((0.64, 0.36)):                                 # a painted not-equal sign
        add(Stroke([(nx0, nyb - chq * fy), (nx0 + 380, nyb - chq * fy)], t11_company - 0.16 + 0.04 * k_, dur=0.08,
                   rgb=YEL, w=70, sound=False))
    add(Stroke([(nx0 + 300, nyb - chq * 0.98), (nx0 + 80, nyb - chq * 0.02)], t11_company - 0.08, dur=0.08, rgb=YEL,
               w=60, gain=0.06))
    wd("COMPANY", xf - HW + 560, yf + 3000, 760, "paint", BLUE, align="left", t_in=t11_company - 0.05, max_w=2 * HW - 560)
    add(Cable([(xf - HW, yf + 3400), (xf + HW, yf + 3400)], 120, BLUE, t_in=t11_lives - 0.1, dur=0.4, lit=(t11_lives + 0.3,)))

    # ============================================================ F12: judge the business (line 12)
    xg, yg = CLUSTERS["F12"]
    wd("JUDGE", xg - HW, yg + 900, 340, "paint", WHITE, align="left", t_in=t12_judge - 0.05)
    bus = wd("THE BUSINESS", xg - HW, yg + 1900, 620, "paint", WHITE, align="left", t_in=t12_business - 0.05,
             max_w=2 * HW - 900)
    logo = wd("THE LOGO", xg - HW, yg + 2950, 620, "paint", PRINT2, align="left", t_in=t12_logo - 0.08)
    bx_ = bus.box(res)
    ck = xg + HW - 300
    add(Stroke([(ck - 260, yg + 1650), (ck - 60, yg + 1860), (ck + 300, yg + 1400)], t12_business + 0.15, dur=0.22,
               rgb=GREEN, w=80, kind="marker", gain=0.12))
    lx = logo.box(res)
    add(Stroke([(ck - 230, yg + 2500), (ck + 230, yg + 2960)], t12_logo + 0.12, dur=0.12, rgb=RED, w=80, gain=0.1))
    add(Stroke([(ck + 230, yg + 2500), (ck - 230, yg + 2960)], t12_logo + 0.22, dur=0.12, rgb=RED, w=80, gain=0.1))
    assert bx_[2] + 200 < ck - 260 and lx[2] + 200 < ck - 230, ("judge rows hit their marks", bx_, lx)
    wd("EDUCATION ONLY " + F.MID + " NOT FINANCIAL ADVICE", xg, yg + 3600, 190, "note", PRINT2, style="flat",
       t_in=t12_judge, max_w=2 * HW)

    # set dressing in the empty bay
    add(Coil(XR, R[2] + 2850, 300, 1350, 4.5, 90, BLACK_C))

    # ============================================================ camera
    bA = box("A", 560, 5880)
    bB = box("B", 450, 4400)
    bC = box("C", 450, 4350)
    bD = box("D", 400, 4050)
    bE = box("E", 450, 3900)
    bF11 = box("F11", 450, 3700)
    bF12 = box("F12", 450, 3800)
    b7 = (-3400.0, YS - 1500, 1150.0, YS + 5350)
    b9 = (-3400.0, YS - 700, 4300.0, yse + 600)
    b10 = (-4500.0, R[1] + 500, 4500.0, R[3] + 4100)
    b13 = (-4500.0, 400.0, 4500.0, 5900.0)
    z0 = frame(0.0, *bA, rot=-0.1, strength=0.16)
    frame(t1_nineteen + 0.1, *bA, rot=-0.07, k=1.012, strength=0.18, light=(xa, ya + 3500))
    frame(t2_doesnt + 0.2, *bA, rot=-0.05, k=1.015, strength=0.2, light=(xa + 800, ya + 2000))
    frame(E(2) + 0.1, *bA, rot=-0.04, k=1.015, strength=0.2, light=(xa, ya + 4500))
    frame(L(3) + 0.3, *bB, rot=0.08, strength=0.2, light=(xb, dby))
    frame(E(3) + 0.05, *bB, rot=0.05, k=1.02, strength=0.2, light=(xb, dby))
    frame(L(4) + 0.3, *bC, rot=-0.07, strength=0.2, light=(xc, dcy))
    frame(E(4) + 0.05, *bC, rot=-0.05, k=1.02, strength=0.2, light=(xc, dcy))
    frame(L(5) + 0.25, *bD, rot=0.06, strength=0.2, light=(xd, ddy))
    frame(E(5) + 0.1, *bD, rot=0.05, k=1.015, strength=0.2, light=(xd, ddy - 300))
    frame(t6_sold + 0.25, *bD, rot=0.04, k=1.03, strength=0.2, light=(xd, y_cut + 300))
    frame(E(6) + 0.1, *bD, rot=0.03, k=1.035, strength=0.2, light=(xd, y_cut + 300))
    frame(L(7) + 0.25, *b7, rot=-0.05, strength=0.2, light=(XD, YS + 1500))
    frame(E(7) + 0.05, *b7, rot=-0.04, k=1.02, strength=0.2, light=(XD, YS + 1800))
    frame(L(8) + 0.3, *bE, rot=0.06, strength=0.2, light=(xe, dey))
    frame(E(8) + 0.05, *bE, rot=0.04, k=1.02, strength=0.2, light=(xe, dey))
    frame(t9_three + 0.3, *b9, rot=-0.05, strength=0.14, light=(XD + 600, YS + 5000), radius=0.8 * FH / 0.33)
    frame(E(9) + 0.05, *b9, rot=-0.04, k=1.02, strength=0.14, light=(XD + 600, YS + 5000), radius=0.8 * FH / 0.33)
    frame(L(10) + 0.3, *b10, rot=0.05, strength=0.1, light=(0, R[2] + 2700), radius=0.8 * FH / 0.24)
    frame(E(10) + 0.05, *b10, rot=0.04, k=1.02, strength=0.1, light=(0, R[2] + 2700), radius=0.8 * FH / 0.24)
    frame(L(11) + 0.3, *bF11, rot=-0.06, strength=0.2, light=(xf, yf + 2300))
    frame(E(11) + 0.05, *bF11, rot=-0.04, k=1.02, strength=0.2, light=(xf, yf + 2300))
    frame(L(12) + 0.3, *bF12, rot=0.05, strength=0.2, light=(xg, yg + 2200))
    frame(E(12) + 0.1, *bF12, rot=0.04, k=1.02, strength=0.2, light=(xg, yg + 2200))
    t_wide = L(13) + 0.25
    frame(t_wide, *b13, rot=-0.05, strength=0.12, light=(0, 3000), radius=0.8 * FH / 0.4, anchor="top")
    t_A = hold0 - 0.06
    frame(t_A, *bA, rot=-0.1, strength=0.16)

    def wob(t):
        hx = 7 * math.sin(t * 0.83 + 1.3) + 4 * math.sin(t * 1.71 + 0.2) + 2.5 * math.sin(t * 3.3)
        hy = 6 * math.sin(t * 0.67 + 2.1) + 3.5 * math.sin(t * 1.93 + 1.1) + 2 * math.sin(t * 2.9 + 0.5)
        hr = 0.12 * math.sin(t * 0.51 + 0.4) + 0.05 * math.sin(t * 1.37)
        return hx, hy, hr
    k0 = [k for k in film.cam_keys if k[0] == 0.0][0]
    w0 = wob(0.0)
    n0 = int(math.ceil((dur - 0.6) * 30))
    hold = [n / 30 for n in range(n0, int(math.floor(dur * 30)) + 1)] + [dur]
    assert t_wide + 0.4 < t_A < hold[0] - 0.05, ("no room for the loop", t_wide, t_A, hold[0])
    for th_ in hold:
        w1 = wob(th_)
        film.cam_keys.append((th_, k0[1] + (w0[0] - w1[0]) / k0[3], k0[2] + (w0[1] - w1[1]) / k0[3], k0[3], k0[4] + w0[2] - w1[2]))
    f0 = [x for x in film.focus_keys if x[0] == 0.0][0]
    film.focus(dur - 0.6, *f0[1:])
    film.focus(dur, *f0[1:])
    film._cam = None
    for th_ in hold:
        c0_, c1_ = film.camera(0.0), film.camera(th_)
        assert max(abs(a - b) for a, b in zip(c0_, c1_)) < 1e-3, (th_, c0_, c1_)

    add(Band(floor, 0.655, False))
    add(Band(floor, 0.061, True, soft=0.014))
    add(Disclaimer([F.SOURCES_TXT, F.DISCLAIMER_TXT]))

    film.cue("impact", t1_nineteen + 0.02, 0.12)
    film.cue("riser", t9_now - 0.6, 0.07, dur=0.7)
    film.cue("boom", t9_three + 0.02, 0.12)
    film.cue("shimmer", t9_times + 0.1, 0.07)
    auto = [x for x in film.all_cues() if x["type"] == "whoosh" and x["gain"] >= 0.3]
    film.auto_whoosh = False
    starts = [L(i) for i in sorted(doc.seg)]
    ends = [E(i) for i in sorted(doc.seg)]
    for x in auto:
        t_w, g_w = max(0.0, x["t"] - 0.08), round(min(0.4, 0.55 * x["gain"]), 2)
        for s in starts:                                  # keep the whoosh off the first word of a line
            if t_w + 0.15 <= s <= t_w + 0.65:
                t_w, g_w = max(0.0, s - 0.68), min(g_w, 0.2)
            elif t_w - 0.4 <= s < t_w + 0.15:
                g_w = min(g_w, 0.14)
        for e in ends:                                    # ... and off the last word: after it
            if e - 0.4 <= t_w < e:
                t_w, g_w = e + 0.02, min(g_w, 0.25)
        for s in starts:                                  # a whoosh (0.55 s, peak at 0.25 s) peaks in the gap
            if s - 0.9 <= t_w <= s + 0.1:
                e_prev = max([e for e in ends if e <= s] or [s - 0.64])
                t_w = max(e_prev - 0.08, s - 0.64)
                g_w = min(g_w, 0.14 if s - t_w >= 0.6 else 0.05)
        film.cue("whoosh", t_w, g_w)
    # every cue (the items' own and the scene's): kept soft on a line's first word, so its consonant cuts through
    cues = film.all_cues()
    film.auto_cues = False
    film.sfx = []
    for x in cues:
        g = x["gain"]
        if x["type"] in ("slide", "tick"):
            g = min(g, 0.11)
        if x["type"] != "whoosh" and any(-0.15 <= x["t"] - s0 <= 0.3 for s0 in starts if s0 > 0.5):
            g = min(g, 0.05)
        film.sfx.append(dict(x, gain=round(g, 3)))
    film._z0 = z0
    film._hits = dict(t0=0.0, l1=E(1) - 0.1, l2=E(2), l3=E(3), l4=E(4), l5=E(5), l6=E(6) + 0.05, l7=E(7) + 0.1,
                      l8=E(8) + 0.1, l9=E(9) + 0.05, l10=E(10) + 0.1, l11=E(11) + 0.1, l12=E(12) + 0.1,
                      wide=t_wide + 0.1, end=dur - 0.2)
    film._timing_report = T.report()
    return film


class Splice(It):
    """A heat-shrink splice sleeve where cables join (black, glossy)."""
    z = 36

    def __init__(self, x, y, w, h, t_in=-5.0, vertical=False):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.w, self.h, self.vertical = x, y, w, h, vertical

    def bounds(self, res):
        m = max(self.w, self.h)
        return skia.Rect.MakeLTRB(self.x - m, self.y - m, self.x + m, self.y + m)

    def cues(self):
        return [("pop", self.t_in, 0.1, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or (self.t_in > 0 and t < self.t_in):
            return
        a *= ramp(t, self.t_in, 0.1) if self.t_in > 0 else 1.0
        w, h = (self.h, self.w) if self.vertical else (self.w, self.h)
        x0, y0, x1, y1 = self.x - w / 2, self.y - h / 2, self.x + w / 2, self.y + h / 2
        c.drawRRect(rrect(x0 + 20, y0 + 34, x1 + 20, y1 + 34, min(w, h) * 0.4), paint((0, 0, 0), 0.55 * a, blur=26))
        c.drawRRect(rrect(x0, y0, x1, y1, min(w, h) * 0.4), lin(x0, y0, x1, y1, [(70, 70, 76, int(255 * a)),
                                                                                  (22, 22, 26, int(255 * a))]))
        c.drawRRect(rrect(x0 + w * 0.12, y0 + h * 0.15, x1 - w * 0.5, y0 + h * 0.3, h * 0.07), paint((255, 255, 255), 0.18 * a))
