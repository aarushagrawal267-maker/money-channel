"""146: HOW CROCS CAME BACK: $185.1M LOSS TO $4.1B SALES.  Vertical Short (1080x1920) on this film's own world,
THE MOULD SHOP AFTER THE SHIFT (make_board.py textures): the steel mould wall of a foam-clog moulding plant at night.
Dark brushed-steel plates with welded seams and bolt rows carry eight cut sheets of closed-cell foam in clog colours
(teal, navy, plum, graphite, rust, forest, deep green, maroon), each clamped at its corners, with a band of vent holes
punched along its top like the upper of a clog. Caged work lamps hang from the top beam and leave warm pools. The story
is built ON the foam: questions and figures are cut from foam and pressed on as raised letters (cream, lime for sales,
coral for losses, amber for highlights), labels are pad-printed, the auditors' words are sprayed through a stencil on a
steel plate, crates of stock stack up, style swatches hang on a rail.

  TRUE SCALE  one lit vent hole = $10 million of sales (rounded to the nearest hole): 2006 35 holes, 2007 85, 2008 72
              (13 go dark), 2024 410, so the record sheet's lime light climbs 5.7 times as high as 2008's block. The
              share-price bars are to scale (1 world px = $0.025): $75.21 is 3,008 px tall, $0.79 a 32-px sliver. One
              crate = $10 million of inventory ($248.4M at the end of 2007 = 25 crates).
  THE TYPE    Fredoka Bold (raised foam letters), Nunito ExtraBold (labels), Big Shoulders Stencil (sprayed on steel),
              Barlow Condensed (notes, fixed lines). Every figure comes from facts.py; a figure appears whole on its
              spoken word (a foam ? until then where its slot shows earlier), never rolling.
  Layout (x: XL / XR columns, y: sheet tops TY[0..3], y down):
      XL  A hook            1, 2, 13 | H the lesson      11, 12
      XL  B the boom        3, 4     | G the record      10
      XL  C 2008 sales      5        | F the 2014 plan   9
      XL  D the shares      6        | E doubt and cuts  7, 8
Camera: A -> B -> C -> D (down the left) -> whip across -> E -> F -> G -> H (up the right) -> wide over the whole wall ->
A = the frame-0 key; the last 0.6 s hold it frame by frame (the handheld wobble cancelled, as 128-145). World units are
4K px at zoom 1; a vertical frame at zoom z shows 3840/z x 6827/z. Resting frames keep lettering between 7 % and 64 %
of the height and 5 % and 88 % of the width; Band redraws the empty wall below 65.5 % and a dark fade above 6.1 %
(captions, the fixed lines, player icons).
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
BG = (14, 15, 17)
DIM = (3, 4, 6)
CREAM = (246, 238, 216)
LIME = (178, 228, 70)
CORAL = (255, 116, 90)
AMBER = (255, 198, 74)
PRINT = (214, 218, 210)           # pad-printed labels
PRINT2 = (176, 184, 180)          # notes
WARM = (255, 214, 160)
STEEL_HI = (150, 156, 162)
CARD = (190, 146, 96)             # crates

SHEETS = {                         # foam colours, darkened for the night
    "A": (24, 76, 80), "B": (30, 46, 92), "C": (82, 38, 68), "D": (54, 55, 62),
    "E": (84, 46, 36), "F": (34, 70, 46), "G": (18, 50, 42), "H": (92, 36, 44),
}

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.08, 0.64        # a framed box sits between 8 % and 64 % of the height
LEFT_F, RIGHT_F = 0.06, 0.865    # ... and between 6 % and 86.5 % of the width

# ------------------------------------------------------------------ geography (world px, y down)
XL, XR = -2500.0, 2500.0          # column centres
HW = 1650.0                       # half width of a cluster's content
SHW = 1850.0                      # half width of a foam sheet
SH = 5700.0                       # sheet height
PITCH = 6300.0
TY = (0.0, PITCH, 2 * PITCH, 3 * PITCH)
WX0, WX1 = -4800.0, 4800.0        # the steel wall
WY0, WY1 = -1700.0, TY[3] + SH + 900.0
CLUSTERS = {"A": (XL, TY[0]), "B": (XL, TY[1]), "C": (XL, TY[2]), "D": (XL, TY[3]),
            "E": (XR, TY[3]), "F": (XR, TY[2]), "G": (XR, TY[1]), "H": (XR, TY[0])}

LOOP = None

# ------------------------------------------------------------------ helpers (as in films 120-145)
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


def raised(c, res, text, x, y, s, font, rgb, a, align="left", track=0.0):
    """Cut-foam letters pressed onto a sheet: soft shadow, an extruded side, a face lit from above."""
    if a <= 0.01:
        return
    d = s * 0.034
    dtext(c, res, text, x + d * 1.0, y + d * 1.9, s, font, paint((0, 0, 0), 0.55 * a, blur=s * 0.05), track, align)
    side = shade(rgb, 0.5)
    for k in (1.0, 0.66, 0.33):
        dtext(c, res, text, x + d * 0.45 * k, y + d * k, s, font, paint(side, a), track, align)
    dtext(c, res, text, x, y - s * 0.012, s, font, paint(mix(rgb, (255, 255, 255), 0.55), 0.55 * a), track, align)
    ch = cap_h(res, font, s)
    face = lin(0, y - ch, 0, y, [mix(rgb, (255, 255, 255), 0.14) + (int(255 * a),), rgb + (int(255 * a),),
                                 shade(rgb, 0.86) + (int(255 * a),)], [0.0, 0.5, 1.0])
    dtext(c, res, text, x, y, s, font, face, track, align)


def flat(c, res, text, x, y, s, font, rgb, a, align="left", track=0.0):
    """Pad-printed label: flat ink with a faint shadow for the phone."""
    if a <= 0.01:
        return
    dtext(c, res, text, x + s * 0.02, y + s * 0.04, s, font, paint((0, 0, 0), 0.5 * a, blur=s * 0.06), track, align)
    dtext(c, res, text, x, y, s, font, paint(rgb, 0.96 * a), track, align)


def spray(c, res, text, x, y, s, font, rgb, a, align="left", track=0.0):
    """Stencil paint on steel: a soft overspray halo under crisp letters."""
    if a <= 0.01:
        return
    dtext(c, res, text, x, y, s, font, paint(rgb, 0.22 * a, blur=s * 0.05), track, align)
    dtext(c, res, text, x + s * 0.01, y + s * 0.02, s, font, paint((0, 0, 0), 0.45 * a, blur=s * 0.03), track, align)
    dtext(c, res, text, x, y, s, font, paint(rgb, 0.95 * a), track, align)


STYLES = {"raised": raised, "flat": flat, "spray": spray}


# ------------------------------------------------------------------ items
class It(Item):
    """Item with an AWAY window: away = (t_leave, t_back) fades it out from t_leave and brings it back from t_back."""
    away = None

    def fade(self, t):
        k = 1.0 if self.t_out is None else 1 - ramp(t, self.t_out, 0.3)
        if self.away:
            t0, t1 = self.away
            if t >= t0:
                k *= ramp(t, t1, 0.3) if (t1 is not None and t >= t1) else 1 - ramp(t, t0, 0.3)
        return k


class Word(It):
    """Lettering. style raised (cut foam, pressed on with a small overshoot), flat (pad-printed, rises in) or spray
    (stencil on steel, wiped on left to right in `write` s). A figure may wait as a placeholder `ph` ('?') from t_in
    until t_land, when it is knocked out and the figure pressed in whole; it never shows any other number. t_mask: the
    figure is knocked out and the placeholder pressed back (the loop). pulse: emphasis bumps."""
    z = 70

    def __init__(self, text, x, y, size, font="foam", rgb=CREAM, t_in=-5.0, align="center", track=0.0, style="raised",
                 t_land=None, ph=None, t_mask=None, max_w=None, t_out=None, pulse=(), ph_rgb=None, write=0.5,
                 sound=True, z=None, gain=0.16):
        super().__init__(t_in, t_out, z, sound)
        self.text, self.x, self.y, self.size, self.font, self.rgb = text, x, y, size, font, rgb
        self.align, self.track, self.style, self.t_land, self.ph, self.t_mask = align, track, style, t_land, ph, t_mask
        self.max_w, self.pulse, self.ph_rgb, self.write, self.gain = max_w, pulse, ph_rgb or rgb, write, gain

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
        desc = 0.22 if any(ch in text for ch in "gjpqy,()$\u00a2") else 0.06
        return x0, self.y - top, x0 + w, self.y + s * desc

    def bounds(self, res):
        x0, y0, x1, y1 = self.box(res)
        return skia.Rect.MakeLTRB(x0 - 600, y0 - 600, x1 + 600, y1 + 700)

    def cues(self):
        out = []
        kind = {"raised": "pop", "flat": "tick", "spray": "slide"}[self.style]
        if self.t_land is not None and self.t_land > 0:
            out.append(("pop", self.t_land, self.gain + 0.08, {}))
            if self.ph and self.t_in > 0:
                out.append(("pop", self.t_in, self.gain * 0.7, {}))
        elif self.t_in > 0:
            out.append((kind, self.t_in, self.gain, {}))
        if self.t_mask is not None:
            out.append(("pop", self.t_mask, self.gain, {}))
        return out

    def state(self, t):
        """(text, rgb, t_swap) shown at t, or None."""
        if self.t_land is None:
            return self.text, self.rgb, None
        if self.t_mask is not None and t >= self.t_mask:
            return (self.ph, self.ph_rgb, self.t_mask) if self.ph else None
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
        s = self.sz(res)
        x0, y0, x1, y1 = self.box(res, text)
        cx_, cy_ = (x0 + x1) / 2, (y0 + y1) / 2
        c.save()
        sc, k, dy = 1.0, 1.0, 0.0
        t0 = swap if swap is not None else (self.t_in if self.t_in > 0 else None)
        if t0 is not None and t < t0 + 0.4:
            if swap is not None:
                old = self.ph if text == self.text else self.text
                if old and t < t0 + 0.09:                       # the old one knocked out fast
                    k_old = 1 - ramp(t, t0, 0.09)
                    STYLES[self.style](c, res, old, self.x, self.y, s, self.font,
                                       self.ph_rgb if old == self.ph else self.rgb, a * k_old, self.align, self.track)
            if self.style == "raised" or swap is not None:
                sc = pop_scale(t, t0)
                k = ramp(t, t0, 0.07)
            elif self.style == "flat":
                k = ramp(t, t0, 0.2)
                dy = (1 - ease_out_cubic(ramp(t, t0, 0.3))) * s * 0.25
            else:                                               # spray: wiped on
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

    def __init__(self, pts, t_in, dur=0.35, rgb=CREAM, w=22, dash=None, arrow=0.0, t_out=None, sound=True, z=None,
                 alpha=0.92):
        super().__init__(t_in, t_out, z, sound)
        p = skia.Path()
        p.moveTo(*pts[0])
        for q in pts[1:]:
            p.lineTo(*q)
        self.path, self.pts = p, pts
        self.dur, self.rgb, self.w, self.dash, self.arrow, self.alpha = dur, rgb, w, dash, arrow, alpha
        b = p.computeTightBounds()
        m = w + arrow + 60
        self.bb = skia.Rect.MakeLTRB(b.left() - m, b.top() - m, b.right() + m, b.bottom() + m)

    def bounds(self, res):
        return self.bb

    def cues(self):
        return [("marker", self.t_in, 0.08, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        a = self.fade(t) * self.alpha
        if a <= 0.01 or (self.t_in > 0 and t < self.t_in):
            return
        u = 1.0 if self.t_in <= 0 or self.dur <= 0 else ease_in_out(ramp(t, self.t_in, self.dur))
        pth = partial_path(self.path, u)
        sh = paint((0, 0, 0), 0.45 * a, stroke=self.w, blur=self.w * 0.6)
        p = paint(self.rgb, a, stroke=self.w)
        if self.dash:
            for pp in (p, sh):
                pp.setPathEffect(skia.DashPathEffect.Make(list(self.dash), 0))
        c.save(); c.translate(self.w * 0.3, self.w * 0.5); c.drawPath(pth, sh); c.restore()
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


def hole(c, x, y, r, a=1.0):
    """An unlit vent hole: a dark recess with its lower rim catching the light."""
    c.drawCircle(x, y, r, paint((6, 7, 8), 0.95 * a))
    c.drawCircle(x, y - r * 0.18, r * 0.82, paint((0, 0, 0), 0.6 * a, blur=r * 0.25))
    pr = lin(0, y - r, 0, y + r, [(255, 255, 255, 0), (255, 255, 255, 0), (255, 255, 255, int(70 * a))], [0.0, 0.6, 1.0])
    pr.setStyle(skia.Paint.kStroke_Style); pr.setStrokeWidth(r * 0.14)
    c.drawCircle(x, y, r * 0.95, pr)


def lit_hole(c, x, y, r, rgb, a=1.0, glow=True):
    """A vent hole with the light behind the foam shining through."""
    if a <= 0.01:
        return
    if glow:
        add_glow(c, x, y, r * 2.4, rgb, 0.32 * a)
    c.drawCircle(x, y, r, paint(shade(rgb, 0.6), a))
    c.drawCircle(x, y, r * 0.86, rad(x, y - r * 0.15, r * 0.9, [mix(rgb, (255, 255, 255), 0.6) + (int(255 * a),),
                                                             rgb + (int(255 * a),)], [0.0, 1.0]))


class Grid(It):
    """TRUE SCALE: a perforated panel, cols x rows vent holes (pitch apart; row 0 at the bottom, y0 = its centre).
    lights: [(i0, i1, t0, t1, rgb)] hole i0..i1-1 light up one by one from t0 to t1 (filled bottom-up, left to right).
    darks: [(i0, i1, t0, t1)] holes go dark again (top down), leaving a faint coral ring."""
    z = 60

    def __init__(self, x0, y0, cols, rows, pitch, r, lights, darks=(), t_in=-5.0, t_out=None, ring=CORAL, glow=True):
        super().__init__(t_in, t_out, None, True)
        self.x0, self.y0, self.cols, self.rows, self.pitch, self.r = x0, y0, cols, rows, pitch, r
        self.lights, self.darks, self.ring, self.glow = lights, darks, ring, glow

    def xy(self, i):
        row, k = divmod(i, self.cols)
        return self.x0 + k * self.pitch, self.y0 - row * self.pitch

    def top_y(self, n):
        """Top edge of the n-th hole's row (for labels and the camera)."""
        return self.y0 - ((n - 1) // self.cols) * self.pitch - self.r

    def bounds(self, res):
        m = self.r * 3
        return skia.Rect.MakeLTRB(self.x0 - m, self.y0 - (self.rows - 1) * self.pitch - m,
                                  self.x0 + (self.cols - 1) * self.pitch + m, self.y0 + m)

    def cues(self):
        out = []
        for (i0, i1, t0, t1, rgb) in self.lights:
            if t0 > 0:
                out.append(("ticks", t0, 0.09, {}))
        for (i0, i1, t0, t1) in self.darks:
            out.append(("drop", t0, 0.12, {}))
        return out

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or t < self.t_in:
            return
        k_in = ramp(t, self.t_in, 0.3) if self.t_in > 0 else 1.0
        n = self.cols * self.rows
        state = [None] * n
        for (i0, i1, t0, t1, rgb) in self.lights:
            for i in range(i0, min(i1, n)):
                ti = t0 + (t1 - t0) * ((i - i0) / max(1, i1 - i0 - 1)) if i1 - i0 > 1 else t0
                if t >= ti:
                    state[i] = (rgb, ramp(t, ti, 0.08))
        dark = [0.0] * n
        for (i0, i1, t0, t1) in self.darks:
            for i in range(i0, min(i1, n)):
                j = i1 - 1 - i                                   # top down
                ti = t0 + (t1 - t0) * (j / max(1, i1 - i0 - 1))
                dark[i] = max(dark[i], ramp(t, ti, 0.1))
        for i in range(n):
            x, y = self.xy(i)
            hole(c, x, y, self.r, a * k_in)
            if state[i] and dark[i] < 1:
                rgb, u = state[i]
                lit_hole(c, x, y, self.r, rgb, a * u * (1 - dark[i]), self.glow)
            if dark[i] > 0:
                c.drawCircle(x, y, self.r * 1.12, paint(self.ring, 0.75 * a * dark[i], stroke=self.r * 0.16))


class Crates(It):
    """Crates of stock stacked cols wide from the bottom (x0 = left, yb = floor), one by one from t0 to t1;
    a crate above `line_row` rows takes `over_rgb`."""
    z = 58

    def __init__(self, x0, yb, cols, n, size, gap, t0, t1, rgb=CARD, line_row=None, over_rgb=CORAL, t_out=None):
        super().__init__(t0 - 0.05, t_out, None, True)
        self.x0, self.yb, self.cols, self.n, self.size, self.gap = x0, yb, cols, n, size, gap
        self.t0, self.t1, self.rgb, self.line_row, self.over_rgb = t0, t1, rgb, line_row, over_rgb

    def ti(self, i):
        return self.t0 + (self.t1 - self.t0) * i / max(1, self.n - 1)

    def xy(self, i):
        row, k = divmod(i, self.cols)
        p = self.size + self.gap
        return self.x0 + k * p, self.yb - (row + 1) * p + self.gap

    def bounds(self, res):
        rows = (self.n + self.cols - 1) // self.cols
        p = self.size + self.gap
        return skia.Rect.MakeLTRB(self.x0 - 300, self.yb - rows * p - 600, self.x0 + self.cols * p + 300, self.yb + 300)

    def cues(self):
        return [("ticks", self.t0, 0.1, {})]

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or t < self.t0:
            return
        s = self.size
        for i in range(self.n):
            ti = self.ti(i)
            if t < ti:
                break
            u = ramp(t, ti, 0.18)
            x, y = self.xy(i)
            y -= (1 - ease_out_cubic(u)) * s * 0.8
            row = i // self.cols
            rgb = self.over_rgb if (self.line_row is not None and row >= self.line_row) else self.rgb
            k = min(1.0, u * 3) * a
            c.drawRect(skia.Rect.MakeLTRB(x + s * 0.06, y + s * 0.1, x + s * 1.06, y + s * 1.08), paint((0, 0, 0), 0.45 * k, blur=s * 0.08))
            c.drawRect(skia.Rect.MakeLTRB(x, y, x + s, y + s), lin(0, y, 0, y + s, [mix(rgb, (255, 255, 255), 0.1), shade(rgb, 0.8)]))
            c.drawRect(skia.Rect.MakeLTRB(x, y, x + s, y + s * 0.2), paint(shade(rgb, 0.72), k))          # the lid
            c.drawRect(skia.Rect.MakeLTRB(x, y, x + s, y + s), paint(shade(rgb, 0.5), k, stroke=s * 0.04))
            c.drawRect(skia.Rect.MakeLTRB(x + s * 0.36, y + s * 0.5, x + s * 0.64, y + s * 0.62), paint(shade(rgb, 0.55), k))


class PriceBars(It):
    """TRUE SCALE share price: the left bar (Q4 2007 high) stands from t_in; the right bar starts as tall and drops to
    its low between t_drop and t_drop + dur (falling, gravity-like), then settles with a small bounce."""
    z = 58

    def __init__(self, xl, xr, w, yb, h_hi, h_lo, t_in, t_drop, dur=0.6, rgb_l=CREAM, rgb_r=CORAL):
        super().__init__(t_in, None, None, True)
        self.xl, self.xr, self.w, self.yb, self.h_hi, self.h_lo = xl, xr, w, yb, h_hi, h_lo
        self.t_drop, self.dur, self.rgb_l, self.rgb_r = t_drop, dur, rgb_l, rgb_r

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.xl - self.w - 300, self.yb - self.h_hi - 600, self.xr + self.w + 300, self.yb + 300)

    def cues(self):
        return [("pop", self.t_in, 0.12, {}), ("drop", self.t_drop, 0.2, {}), ("impact", self.t_drop + self.dur, 0.14, {})]

    def h_right(self, t):
        if t < self.t_drop:
            return self.h_hi
        u = ramp(t, self.t_drop, self.dur)
        h = self.h_hi + (self.h_lo - self.h_hi) * (u ** 2.2)
        if u >= 1:
            v = t - self.t_drop - self.dur
            h = self.h_lo + 18 * math.exp(-v * 9) * abs(math.sin(v * 22))
        return h

    def bar(self, c, x, h, rgb, a):
        x0, x1, y0, y1 = x - self.w / 2, x + self.w / 2, self.yb - h, self.yb
        d = 34
        c.drawRect(skia.Rect.MakeLTRB(x0 + d, y0 + d * 1.6, x1 + d * 1.2, y1 + 20), paint((0, 0, 0), 0.5 * a, blur=40))
        c.drawRect(skia.Rect.MakeLTRB(x0 + d * 0.5, y0 + d, x1 + d * 0.5, y1), paint(shade(rgb, 0.5), a))
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), lin(x0, 0, x1, 0, [mix(rgb, (255, 255, 255), 0.12) + (int(255 * a),),
                                                                       shade(rgb, 0.88) + (int(255 * a),)]))
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y0 + min(h, 14)), paint(mix(rgb, (255, 255, 255), 0.5), 0.6 * a))

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or t < self.t_in:
            return
        k = ramp(t, self.t_in, 0.35)
        hl = self.h_hi * ease_out_cubic(k)
        self.bar(c, self.xl, hl, self.rgb_l, a)
        hr = self.h_right(t) * ease_out_cubic(k)
        if t < self.t_drop:
            self.bar(c, self.xr, hr, shade(self.rgb_l, 0.75), a * 0.55)               # where it stood
        else:
            ghost = 1 - ramp(t, self.t_drop, 0.5)
            if ghost > 0:
                self.bar(c, self.xr, self.h_hi, shade(self.rgb_l, 0.75), a * 0.55 * ghost)
            self.bar(c, self.xr, hr, self.rgb_r, a)
        c.drawLine(self.xl - self.w, self.yb + 6, self.xr + self.w, self.yb + 6, paint(PRINT, 0.8 * a, stroke=16))


class Tag(It):
    """A cut foam tag with a punched hole, pressed on at t_in: (x, y) = left end, centre line."""
    z = 68

    def __init__(self, text, x, y, size, t_in, bg=AMBER, ink=(26, 24, 30), font="note", t_out=None, sound=True, gain=0.2):
        super().__init__(t_in, t_out, None, sound)
        self.text, self.x, self.y, self.size, self.bg, self.ink, self.font, self.gain = text, x, y, size, bg, ink, font, gain

    def wh(self, res):
        w = tw(res, self.text, self.size, self.font, 0.02) + self.size * 1.5
        return w, self.size * 1.55

    def bounds(self, res):
        w, h = self.wh(res)
        return skia.Rect.MakeLTRB(self.x - 300, self.y - h - 300, self.x + w + 300, self.y + h + 300)

    def cues(self):
        return [("stamp", self.t_in, self.gain, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or (self.t_in > 0 and t < self.t_in):
            return
        w, h = self.wh(res)
        sc = pop_scale(t, self.t_in, 0.22, 0.14) if self.t_in > 0 else 1.0
        k = ramp(t, self.t_in, 0.06) if self.t_in > 0 else 1.0
        a *= k
        c.save()
        cx_, cy_ = self.x + w / 2, self.y
        c.translate(cx_, cy_); c.scale(sc, sc); c.translate(-cx_, -cy_)
        x0, x1, y0, y1 = self.x, self.x + w, self.y - h / 2, self.y + h / 2
        r = h * 0.28
        d = h * 0.07
        c.drawRRect(rrect(x0 + d, y0 + d * 1.6, x1 + d, y1 + d * 1.6, r), paint((0, 0, 0), 0.5 * a, blur=h * 0.08))
        c.drawRRect(rrect(x0 + d * 0.4, y0 + d, x1 + d * 0.4, y1 + d, r), paint(shade(self.bg, 0.55), a))
        c.drawRRect(rrect(x0, y0, x1, y1, r), lin(0, y0, 0, y1, [mix(self.bg, (255, 255, 255), 0.15) + (int(255 * a),),
                                                                 shade(self.bg, 0.9) + (int(255 * a),)]))
        hole(c, x0 + h * 0.42, self.y, h * 0.14, a)
        dtext(c, res, self.text, x0 + h * 0.78, self.y + cap_h(res, self.font, self.size) / 2, self.size, self.font,
              paint(self.ink, 0.95 * a), 0.02, "left")
        c.restore()


class Rack(It):
    """Style swatches hanging on a steel rail; the ones not in `keep` unhook one after another from t_drop and fall
    away (spinning, fading)."""
    z = 57

    def __init__(self, x0, x1, y, n, w, h, keep, t_in, t_drop, cols):
        super().__init__(t_in, None, None, True)
        self.x0, self.x1, self.y, self.n, self.w, self.h, self.keep, self.t_drop, self.cols = x0, x1, y, n, w, h, keep, t_drop, cols
        self.order = [i for i in range(n) if i not in keep]

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.y - 300, self.x1 + 300, self.y + self.h + 4000)

    def cues(self):
        return [("pop", self.t_in, 0.1, {}), ("drop", self.t_drop, 0.16, {})]

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or t < self.t_in:
            return
        k = ramp(t, self.t_in, 0.3)
        c.drawRect(skia.Rect.MakeLTRB(self.x0 + 20, self.y - 10, self.x1 + 30, self.y + 60), paint((0, 0, 0), 0.5 * a, blur=24))
        c.drawRRect(rrect(self.x0, self.y - 30, self.x1, self.y + 30, 30), lin(0, self.y - 30, 0, self.y + 30, [STEEL_HI, (80, 84, 90), (40, 42, 46)]))
        pitch = (self.x1 - self.x0) / self.n
        for i in range(self.n):
            x = self.x0 + (i + 0.5) * pitch
            rgb = self.cols[i % len(self.cols)]
            dx, dy, rot, al = 0.0, 0.0, 0.0, 1.0
            if i in self.order:
                td = self.t_drop + 0.045 * self.order.index(i)
                if t >= td:
                    v = t - td
                    dy = 0.5 * 16000 * v * v
                    dx = (hsh(i, 3) - 0.5) * 900 * v
                    rot = (hsh(i, 4) - 0.5) * 240 * v
                    al = 1 - ramp(t, td + 0.25, 0.3)
            if al <= 0.01:
                continue
            aa = a * k * al
            c.save(); c.translate(x + dx, self.y + 40 + dy); c.rotate(rot)
            w, h = self.w, self.h
            c.drawLine(0, -40, 0, 30, paint(STEEL_HI, aa, stroke=14))                    # the hook
            c.drawRRect(rrect(-w / 2 + 16, 46, w / 2 + 16, h + 46, 40), paint((0, 0, 0), 0.45 * aa, blur=24))
            c.drawRRect(rrect(-w / 2, 30, w / 2, h + 30, 40), lin(0, 30, 0, h + 30, [mix(rgb, (255, 255, 255), 0.12) + (int(255 * aa),),
                                                                                  shade(rgb, 0.85) + (int(255 * aa),)]))
            hole(c, 0, 90, 22, aa)
            for j in range(3):                                                           # a few vent holes
                hole(c, -w * 0.22 + j * w * 0.22, h * 0.62 + 30, 16, aa * 0.9)
            c.restore()


def clog_path():
    """A generic foam clog in side view (no brand mark), length 1 (heel x=0 -> toe x=1), sole at y=0.40."""
    p = skia.Path()
    p.moveTo(0.02, 0.40)
    p.lineTo(0.90, 0.40)
    p.cubicTo(0.99, 0.40, 1.02, 0.33, 0.99, 0.27)          # toe
    p.cubicTo(0.95, 0.14, 0.82, 0.03, 0.64, 0.02)          # over the vamp
    p.cubicTo(0.58, 0.02, 0.55, 0.06, 0.50, 0.10)          # into the collar
    p.cubicTo(0.38, 0.16, 0.20, 0.14, 0.10, 0.12)          # the opening
    p.cubicTo(0.04, 0.12, 0.00, 0.22, 0.00, 0.30)          # heel back
    p.cubicTo(0.00, 0.36, 0.01, 0.40, 0.02, 0.40)
    p.close()
    return p


CLOG = clog_path()
CLOG_HOLES = [(0.62, 0.12), (0.71, 0.10), (0.80, 0.13), (0.66, 0.21), (0.75, 0.20), (0.84, 0.22), (0.90, 0.29),
              (0.58, 0.29), (0.68, 0.30), (0.78, 0.31)]


class Clog(It):
    """The product as a cut-foam shape: generic clog (no logo) with its vent holes, strap and sole. (x, y) = centre,
    L = length. Pops in at t_in; glow_t lights its holes from behind (the light of the film)."""
    z = 64

    def __init__(self, x, y, L, rgb, t_in=-5.0, glow_t=None, glow_rgb=LIME, pulse=(), t_out=None, flip=False, sound=True,
                 glow_sfx=True):
        super().__init__(t_in, t_out, None, sound)
        self.x, self.y, self.L, self.rgb, self.glow_t, self.glow_rgb, self.pulse, self.flip = x, y, L, rgb, glow_t, glow_rgb, pulse, flip
        self.glow_sfx = glow_sfx

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.L, self.y - self.L * 0.6, self.x + self.L, self.y + self.L * 0.6)

    def cues(self):
        out = [("pop", self.t_in, 0.2, {})] if self.t_in > 0 else []
        if self.glow_t and self.glow_sfx:
            out.append(("shimmer", self.glow_t, 0.08, {}))
        return out

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or (self.t_in > 0 and t < self.t_in):
            return
        sc = pop_scale(t, self.t_in, 0.3, 0.15) if self.t_in > 0 else 1.0
        a *= ramp(t, self.t_in, 0.08) if self.t_in > 0 else 1.0
        for tp in self.pulse:
            if tp <= t < tp + 0.4:
                sc *= 1 + 0.06 * math.sin(math.pi * (t - tp) / 0.4)
        L = self.L * sc
        c.save()
        c.translate(self.x, self.y)
        if self.flip:
            c.scale(-1, 1)
        c.translate(-L / 2, -L * 0.22)
        c.scale(L, L)
        u = 1.0 / L
        rgb = self.rgb
        # shadow, extrusion, body
        c.save(); c.translate(0.025, 0.04); c.drawPath(CLOG, paint((0, 0, 0), 0.5 * a, blur=0.03)); c.restore()
        c.save(); c.translate(0.012, 0.02); c.drawPath(CLOG, paint(shade(rgb, 0.5), a)); c.restore()
        c.drawPath(CLOG, lin(0, 0.0, 0, 0.4, [mix(rgb, (255, 255, 255), 0.18) + (int(255 * a),), rgb + (int(255 * a),),
                                             shade(rgb, 0.8) + (int(255 * a),)], [0.0, 0.5, 1.0]))
        # the sole band
        c.save(); c.clipPath(CLOG, skia.ClipOp.kIntersect, True)
        c.drawRect(skia.Rect.MakeLTRB(-0.1, 0.345, 1.1, 0.45), paint(shade(rgb, 0.62), a))
        c.drawRect(skia.Rect.MakeLTRB(-0.1, 0.338, 1.1, 0.35), paint(mix(rgb, (255, 255, 255), 0.3), 0.5 * a))
        c.restore()
        # the collar lip
        lip = skia.Path(); lip.moveTo(0.50, 0.10); lip.cubicTo(0.38, 0.16, 0.20, 0.14, 0.10, 0.12)
        c.drawPath(lip, paint(shade(rgb, 0.55), a, stroke=0.022))
        # vent holes (lit from behind once glow_t passes)
        g = ramp(t, self.glow_t, 0.35) if self.glow_t is not None else 0.0
        for (hx, hy) in CLOG_HOLES:
            hole(c, hx, hy, 0.026, a)
            if g > 0:
                lit_hole(c, hx, hy, 0.026, self.glow_rgb, a * g, glow=True)
        # the heel strap and its rivet
        st = skia.Path(); st.moveTo(0.40, 0.16); st.cubicTo(0.25, 0.30, 0.05, 0.33, -0.015, 0.22)
        c.drawPath(st, paint(shade(rgb, 0.45), a, stroke=0.05))
        c.drawPath(st, paint(mix(rgb, (255, 255, 255), 0.05), a, stroke=0.038))
        c.drawCircle(0.40, 0.17, 0.03, paint(shade(rgb, 0.6), a))
        c.drawCircle(0.40, 0.17, 0.018, paint(mix(rgb, (255, 255, 255), 0.25), a))
        del u
        c.restore()


class Plate(It):
    """A brushed-steel plate riveted to the foam (the stencilled quote sits on it)."""
    z = 56

    def __init__(self, x0, y0, x1, y1, t_in, t_out=None):
        super().__init__(t_in, t_out, None, True)
        self.r = (x0, y0, x1, y1)

    def bounds(self, res):
        x0, y0, x1, y1 = self.r
        return skia.Rect.MakeLTRB(x0 - 300, y0 - 300, x1 + 300, y1 + 300)

    def cues(self):
        return [("impact", self.t_in, 0.12, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or (self.t_in > 0 and t < self.t_in):
            return
        u = ramp(t, self.t_in, 0.25) if self.t_in > 0 else 1.0
        x0, y0, x1, y1 = self.r
        dy = (1 - ease_out_cubic(u)) * -120
        a *= min(1.0, u * 2)
        r = skia.Rect.MakeLTRB(x0, y0 + dy, x1, y1 + dy)
        c.drawRect(r.makeOffset(30, 50), paint((0, 0, 0), 0.6 * a, blur=60))
        c.save(); c.clipRect(r)
        pp = skia.Paint(AntiAlias=True); pp.setAlphaf(a)
        tile_rect(c, tex(res, "steel", 1024), r, BOARD.STEEL_W * 0.6, 900, 300, pp)
        c.drawRect(r, paint((150, 156, 164), 0.28 * a))
        c.drawRect(r, lin(0, r.top(), 0, r.bottom(), [(255, 255, 255, int(40 * a)), (0, 0, 0, 0), (0, 0, 0, int(80 * a))]))
        c.restore()
        c.drawRect(r, paint((20, 22, 24), a, stroke=14))
        for (bx, by) in ((x0 + 110, y0 + 110), (x1 - 110, y0 + 110), (x0 + 110, y1 - 110), (x1 - 110, y1 - 110)):
            bolt(c, bx, by + dy, 46, a)


def bolt(c, x, y, r, a=1.0):
    c.drawCircle(x + r * 0.2, y + r * 0.35, r, paint((0, 0, 0), 0.55 * a, blur=r * 0.3))
    c.drawCircle(x, y, r, lin(x - r, y - r, x + r, y + r, [(196, 200, 206, int(255 * a)), (90, 94, 100, int(255 * a)),
                                                           (50, 52, 56, int(255 * a))], [0.0, 0.5, 1.0]))
    c.drawCircle(x, y, r * 0.55, paint((70, 74, 80), 0.6 * a, stroke=r * 0.12))


class Wall(Item):
    """The static world: the steel mould wall (plates, welded seams, bolt rows), the top beam with caged work lamps and
    their pools, and the eight foam sheets (foam texture, bevel, shadow, corner clamps, a band of vent holes along the
    top). Drawn every frame (tiled with drawImageRect); Band draws it again under the captions."""
    z = -100

    def __init__(self):
        super().__init__(-5.0, None, None, False)

    def draw(self, c, res, t, empty=False):
        v = res.view
        tile_rect(c, tex(res, "steel", 1024), v, BOARD.STEEL_W, 0, 0)
        # plate seams: vertical every 2400, horizontal at the sheet gaps; bolts along them
        sx = [-4800 + 2400 * k for k in range(5)]
        sy = [TY[k] - 300 for k in range(4)] + [TY[3] + SH + 300]
        for x in sx:
            if v.left() - 100 < x < v.right() + 100:
                c.drawLine(x, max(v.top(), WY0), x, min(v.bottom(), WY1), paint((10, 11, 12), 0.9, stroke=18))
                c.drawLine(x + 12, max(v.top(), WY0), x + 12, min(v.bottom(), WY1), paint((120, 126, 132), 0.35, stroke=6))
        for y in sy:
            if v.top() - 100 < y < v.bottom() + 100:
                c.drawLine(max(v.left(), WX0), y, min(v.right(), WX1), y, paint((10, 11, 12), 0.9, stroke=18))
                c.drawLine(max(v.left(), WX0), y + 12, min(v.right(), WX1), y + 12, paint((120, 126, 132), 0.35, stroke=6))
                for k in range(-12, 13):
                    bx = k * 400.0
                    if v.left() - 100 < bx < v.right() + 100 and abs(bx) > 60:
                        bolt(c, bx, y + 120, 34, 0.9)
        # the top beam and its caged work lamps
        if v.top() < -500:
            beam = skia.Rect.MakeLTRB(WX0, -1500, WX1, -1150)
            c.drawRect(beam.makeOffset(0, 60), paint((0, 0, 0), 0.6, blur=60))
            c.drawRect(beam, lin(0, -1500, 0, -1150, [(110, 92, 40), (176, 146, 52), (90, 74, 30)]))
            for k in range(-24, 25):                                                     # hazard stripes
                x = k * 400.0
                pth = skia.Path(); pth.moveTo(x, -1500); pth.lineTo(x + 200, -1500); pth.lineTo(x + 50, -1150); pth.lineTo(x - 150, -1150); pth.close()
                c.save(); c.clipRect(beam); c.drawPath(pth, paint((24, 22, 20), 0.85)); c.restore()
            for lx in (XL, XR):
                self.lamp(c, lx, -1150)
        for lx in (XL, XR):
            for ty in TY:
                if v.top() - 3000 < ty + 1800 < v.bottom() + 3000:
                    add_glow(c, lx, ty + 1500, 3800, WARM, 0.05, 0.85)
        for key, (cx, ty) in CLUSTERS.items():
            self.sheet(c, res, key, cx, ty, v)

    def lamp(self, c, x, y):
        c.drawLine(x, y, x, y + 380, paint((30, 30, 32), 1.0, stroke=26))
        c.drawRRect(rrect(x - 220, y + 360, x + 220, y + 640, 90), paint((40, 40, 44)))
        add_glow(c, x, y + 700, 900, WARM, 0.5, 0.7)
        c.drawCircle(x, y + 640, 150, paint((255, 236, 190)))
        for k in range(-3, 4):                                                           # the cage
            c.drawLine(x + k * 50, y + 600, x + k * 60, y + 790, paint((50, 46, 40), 0.9, stroke=12))
        c.drawLine(x - 200, y + 760, x + 200, y + 760, paint((50, 46, 40), 0.9, stroke=14))

    def sheet(self, c, res, key, cx, ty, v):
        x0, x1, y0, y1 = cx - SHW, cx + SHW, ty, ty + SH
        r = skia.Rect.MakeLTRB(x0, y0, x1, y1)
        if not skia.Rect.Intersects(r.makeOutset(400, 400), v):
            return
        rgb = SHEETS[key]
        rr = rrect(x0, y0, x1, y1, 90)
        c.drawRRect(rrect(x0 + 50, y0 + 90, x1 + 80, y1 + 120, 90), paint((0, 0, 0), 0.7, blur=110))
        c.drawRRect(rrect(x0 + 18, y0 + 30, x1 + 18, y1 + 30, 90), paint(shade(rgb, 0.45)))         # the foam's edge
        c.save(); c.clipRRect(rr, True)
        c.drawRect(r, lin(0, y0, 0, y1, [mix(rgb, (255, 255, 255), 0.06), rgb, shade(rgb, 0.82)], [0.0, 0.35, 1.0]))
        pf = skia.Paint(AntiAlias=True); pf.setBlendMode(skia.BlendMode.kOverlay); pf.setAlphaf(0.9)
        vis = skia.Rect.MakeLTRB(max(x0, v.left()), max(y0, v.top()), min(x1, v.right()), min(y1, v.bottom()))
        if not vis.isEmpty():
            tile_rect(c, tex(res, "foam", 512), vis, BOARD.FOAM_W, 300.0 * (ord(key) % 5), 211.0 * (ord(key) % 7), pf)
        c.drawRect(r, lin(x0, 0, x1, 0, [(255, 255, 255, 10), (0, 0, 0, 0), (0, 0, 0, 40)]))
        add_glow(c, cx, y0 + 1500, 2600, WARM, 0.07, 0.8)                                   # the lamp's pool on the foam
        c.restore()
        c.drawRRect(rr, lin(0, y0, 0, y1, [mix(rgb, (255, 255, 255), 0.3) + (110,), (0, 0, 0, 0), (0, 0, 0, 90)], [0.0, 0.08, 1.0]))
        # the vent band: two staggered rows of holes along the top
        for row, yy in enumerate((y0 + 190, y0 + 340)):
            n = 17 - row
            for k in range(n):
                hx = x0 + 300 + (k + 0.5 * row) * (2 * SHW - 600) / 16
                if v.left() - 100 < hx < v.right() + 100 and v.top() - 100 < yy < v.bottom() + 100:
                    hole(c, hx, yy, 46)
        # corner clamps
        for (qx, qy) in ((x0 + 10, y0 + 10), (x1 - 10, y0 + 10), (x0 + 10, y1 - 10), (x1 - 10, y1 - 10)):
            c.drawRect(skia.Rect.MakeLTRB(qx - 110 + 20, qy - 80 + 34, qx + 110 + 20, qy + 80 + 34), paint((0, 0, 0), 0.55, blur=26))
            c.drawRRect(rrect(qx - 110, qy - 80, qx + 110, qy + 80, 18), lin(qx - 110, qy - 80, qx + 110, qy + 80, [(170, 176, 182), (96, 100, 106), (60, 62, 66)]))
            c.drawCircle(qx, qy, 34, paint((40, 42, 46)))
            c.drawCircle(qx - 8, qy - 8, 14, paint((190, 194, 200), 0.6))


class Band(Item):
    """Bottom (top=False): from y down, the wall again, empty and darkened, so the captions and the fixed lines sit on
    a plain board and nothing of the story shows through. Top (top=True): a dark fade (the player's icons)."""
    z = 95

    def __init__(self, wall, y, top, soft=0.022):
        super().__init__(-5.0, None, None, False)
        self.wall, self.y, self.top, self.soft = wall, y, top, soft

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
            self.wall.draw(c, res, t)
            c.restore()
            c.drawRect(r, lin(0, y0, 0, H, [(0, 0, 0, 120), (0, 0, 0, 140), (0, 0, 0, 190)], [0.0, 0.3, 1.0]))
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
    look = dict(board="steel.png", bg=BG, grade=(1.0, 1.0, 1.0), grain=0.016, glow=0.14, vignette=0.45, curve=0.12, dim=DIM)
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
    t1_one, t1_million, t1_lost, t1_eight = W(1, "One"), W(1, "million"), W(1, "lost"), W(1, "eight")
    t2_four, t2_sales, t2_twenty, t2_same, t2_clog = W(2, "Four"), W(2, "sales"), W(2, "twenty"), W(2, "Same"), W(2, "clog")
    t3_two, t3_seven, t3_crocs, t3_doubled, t3_sales = W(3, "two"), W(3, "seven"), W(3, "Crocs"), W(3, "doubled"), W(3, "sales")
    t4_keep, t4_capacity, t4_warehouses, t4_inventory = W(4, "keep"), W(4, "capacity"), W(4, "warehouses"), W(4, "inventory")
    t5_demand, t5_fell, t5_dropped, t5_seven = W(5, "demand"), W(5, "fell"), W(5, "dropped"), W(5, "seven")
    t6_shares, t6_traded, t6_low, t6_seventy, t6_cents = W(6, "shares"), W(6, "traded"), W(6, "low"), W(6, "seventy"), W(6, "cents")
    t7_auditors, t7_substantial, t7_doubt, t7_keep = W(7, "auditors"), W(7, "substantial"), W(7, "doubt"), W(7, "keep")
    t8_shut, t8_jobs, t8_trimmed, t8_spending = W(8, "shut"), W(8, "jobs"), W(8, "trimmed"), W(8, "spending")
    t9_twenty, t9_styles, t9_stores, t9_refocused, t9_core, t9_molded = (W(9, "twenty"), W(9, "styles"), W(9, "stores"),
                                                                       W(9, "refocused"), W(9, "core"), W(9, "molded"))
    t10_twenty, t10_sales, t10_record, t10_four, t10_billion = (W(10, "twenty"), W(10, "sales"), W(10, "record"),
                                                                W(10, "four", 1), W(10, "billion"))
    t11_fad, t11_supply, t11_ahead, t11_demand = W(11, "fad"), W(11, "supply"), W(11, "outruns"), W(11, "demand")
    t12_brands, t12_survive, t12_fix, t12_basics = W(12, "Brands"), W(12, "survive"), W(12, "fix"), W(12, "basics")
    t13_remember, t13_started = W(13, "Remember"), W(13, "started")
    t_wide = L(13) + 0.05

    # ============================================================ the world
    wall = Wall()
    film.items[film.items.index(film.board)] = wall
    film.board = wall

    def box(key, y0=300.0, y1=5540.0, pad=90.0):
        cx, ty = CLUSTERS[key]
        return (cx - HW - pad, ty + y0, cx + HW + pad, ty + y1)

    # ============================================================ A: the hook (frame 0, lines 1, 2 and 13)
    xa, ya = CLUSTERS["A"]
    Q = ("HOW DID", "CROCS", "COME BACK?")
    s_q = min(600.0, min(fit(res, q, 2 * HW, "foam", 0.0) for q in Q))
    qw = [wd(q, xa - HW, ya + 1260 + i * 640, s_q, "foam", AMBER if i == 2 else CREAM, align="left") for i, q in enumerate(Q)]
    crocs_r = qw[1].box(res)[2]
    clog_a = add(Clog((crocs_r + xa + HW) / 2 + 40, ya + 1660, min(1350.0, xa + HW - crocs_r - 120), (236, 120, 70),
                      glow_t=t2_clog - 0.05, pulse=(t2_same - 0.05,), glow_sfx=False))
    r1, r2 = ya + 3900, ya + 5060                                   # the two rows' number baselines
    wd(f"{F.LOSS_YEAR} {F.MID} NET LOSS", xa - HW, r1 - 700, 250, "note", PRINT, align="left", style="flat")
    wd(F.LOSS_TXT, xa - HW, r1, 800, "foam", CORAL, align="left", pulse=(t1_million - 0.05,))
    wd(f"{F.RECORD_YEAR} {F.MID} SALES", xa - HW, r2 - 700, 250, "note", PRINT, align="left", style="flat")
    t_mask = t13_remember - 0.15
    wd(F.REV24_TXT, xa - HW, r2, 800, "foam", LIME, align="left", t_land=t2_four - 0.04, ph=F.PH, t_mask=t_mask)

    # ============================================================ B: the boom (lines 3, 4)
    xb, yb = CLUSTERS["B"]
    wd("THE BOOM", xb - HW, yb + 760, 300, "note", PRINT, align="left", style="flat", t_in=L(3) - 0.35)
    wd(F.HOLE_KEY_TXT, xb - HW, yb + 1060, 190, "noteb", PRINT2, align="left", style="flat", t_in=L(3) - 0.2)
    pitch_b, r_b = 112.0, 40.0
    g06x, g07x = xb - 1550.0, xb + 1550.0 - 9 * pitch_b
    gyb = yb + 2600.0                                               # the bottom rows' centres
    add(Grid(g06x, gyb, 10, 9, pitch_b, r_b, [(0, F.HOLES_2006, L(3) - 0.1, t3_two + 0.35, CREAM)], t_in=L(3) - 0.3))
    add(Grid(g07x, gyb, 10, 9, pitch_b, r_b, [(0, F.HOLES_2007, t3_seven - 0.05, t3_doubled + 0.05, LIME)], t_in=L(3) - 0.3))
    gw = 9 * pitch_b
    wd(F.REV06_TXT, g06x + gw / 2, yb + 1450, 330, "foam", CREAM, t_in=t3_two + 0.2)
    wd(F.REV07_TXT, g07x + gw / 2, yb + 1450, 330, "foam", LIME, t_in=t3_doubled + 0.05)
    wd(f"{F.Y2006}", g06x + gw / 2, gyb + 420, 300, "stencil", PRINT, style="flat", t_in=L(3) - 0.1)
    wd(f"{F.Y2007}", g07x + gw / 2, gyb + 420, 300, "stencil", PRINT, style="flat", t_in=t3_seven - 0.05)
    add(Stroke([(xb - 260, gyb - 520), (xb + 260, gyb - 520)], t3_seven + 0.15, dur=0.3, rgb=AMBER, w=30, arrow=110))
    wd("MORE THAN 2" + F.TIMES, xb, gyb + 1010, 380, "foam", AMBER, t_in=t3_doubled - 0.02)
    # line 4: the build-up
    ty4 = yb + 3920
    tag("+ CAPACITY", xb - HW, ty4, 215, t4_capacity - 0.05)
    tw4 = tag("+ WAREHOUSES", xb - HW, ty4 + 500, 215, t4_warehouses - 0.05)
    tag("+ INVENTORY", xb - HW, ty4 + 1000, 215, t4_inventory - 0.05, bg=CORAL)
    cr_x0 = xb + HW - 5 * 194.0 + 14
    assert xb - HW + tw4.wh(res)[0] + 80 < cr_x0, ("line 4 tags hit the crates", tw4.wh(res)[0])
    add(Crates(cr_x0, yb + 4960, 5, F.INV_BOXES, 180, 14, t4_keep, t4_inventory + 0.3, rgb=CARD))
    inv = wd(F.INV07_TXT, xb + HW, yb + 5330, 330, "foam", CREAM, align="right", t_in=t4_inventory + 0.3)
    invl = wd(F.INV_LABEL_TXT, xb - HW, yb + 5330, 200, "noteb", PRINT2, align="left", style="flat",
              t_in=t4_inventory + 0.1)
    assert invl.box(res)[2] + 120 < inv.box(res)[0], "inventory row collides"

    # ============================================================ C: 2008 sales (line 5)
    xc, yc = CLUSTERS["C"]
    wd(f"{F.LOSS_YEAR} SALES", xc - HW, yc + 760, 300, "note", PRINT, align="left", style="flat", t_in=L(5) - 0.35)
    wd(F.DROP_TXT, xc, yc + 2330, 270, "note", CORAL, style="flat", t_in=t5_seven + 0.15)
    wd(F.REV08_TXT, xc, yc + 1820, 820, "foam", CREAM, t_land=t5_seven - 0.04, ph=F.PH, t_in=L(5) - 0.3)
    pitch_c, r_c = 190.0, 68.0
    gcx = xc - 9 * pitch_c / 2
    gcy = yc + 4150.0
    gc = add(Grid(gcx, gcy, 10, 9, pitch_c, r_c, [(0, F.HOLES_2007, -5.0, -5.0, LIME)],
                  darks=[(F.HOLES_2008, F.HOLES_2007, t5_fell - 0.05, t5_fell + 0.4)], t_in=L(5) - 0.3))
    wd(f"{F.Y2007}", gcx - 120, gc.top_y(F.HOLES_2007) + 100, 230, "stencil", PRINT2, align="right", style="flat", t_in=L(5) - 0.2)
    wd(f"{F.LOSS_YEAR}", gcx + 9 * pitch_c + 120, gc.top_y(F.HOLES_2008) + 100, 230, "stencil", CORAL, align="left", style="flat",
       t_in=t5_fell + 0.4)
    wd(F.HOLE_KEY_TXT, xc, gcy + 470, 200, "noteb", PRINT2, style="flat", t_in=L(5) - 0.2)
    wd(F.HOLE_NOTE_TXT, xc, gcy + 720, 180, "noteb", PRINT2, style="flat", t_in=L(5) - 0.1)

    # ============================================================ D: the shares (line 6)
    xd, yd = CLUSTERS["D"]
    wd("SHARE PRICE", xd - HW, yd + 760, 300, "note", PRINT, align="left", style="flat", t_in=L(6) - 0.35)
    wd("NASDAQ " + F.MID + " BARS TO SCALE", xd - HW, yd + 1060, 190, "noteb", PRINT2, align="left", style="flat",
       t_in=L(6) - 0.2)
    ybar = yd + 4950.0
    bxl, bxr, bw = xd - 950.0, xd + 950.0, 1000.0
    add(PriceBars(bxl, bxr, bw, ybar, F.BAR_HIGH, F.BAR_LOW, L(6) - 0.3, t6_traded, dur=max(0.35, t6_low - t6_traded)))
    wd(F.PX_HIGH_TXT, bxl, ybar - F.BAR_HIGH - 120, 400, "foam", CREAM, t_in=L(6) - 0.1)
    wd(F.PX_LOW_TXT, bxr, ybar - 260, 620, "foam", CORAL, t_land=t6_seventy - 0.04, ph=F.PH, t_in=t6_low + 0.05)
    wd(F.PX_HIGH_LABEL_TXT, bxl, ybar + 330, 250, "noteb", PRINT, style="flat", t_in=L(6) - 0.1)
    wd(F.PX_LOW_LABEL_TXT, bxr, ybar + 330, 250, "noteb", CORAL, style="flat", t_in=t6_low)

    # ============================================================ E: doubt and cuts (lines 7, 8)
    xe, ye = CLUSTERS["E"]
    add(Plate(xe - HW, ye + 520, xe + HW, ye + 2700, L(7) - 0.3))
    s_qt = min(380.0, min(fit(res, q, 2 * HW - 420, "stencil", 0.03) for q in F.QUOTE_TXT))
    for i, q in enumerate(F.QUOTE_TXT):
        wd(q, xe, ye + 1140 + i * 440, s_qt, "stencil", CREAM, style="spray", track=0.03,
           t_in=t7_auditors - 0.05 + 0.17 * i, write=0.3)
    wd(F.QUOTE_SRC_TXT, xe, ye + 2990, 190, "noteb", PRINT2, style="flat", t_in=t7_substantial, max_w=2 * HW)
    wd(f"{F.LOSS_YEAR} CUTS", xe - HW, ye + 3520, 280, "note", PRINT, align="left", style="flat", t_in=L(8) - 0.3)
    tag("FACTORIES SHUT", xe - HW, ye + 3950, 230, t8_shut - 0.04, bg=CORAL)
    wd("CANADA " + F.MID + " BRAZIL", xe - HW + 90, ye + 4400, 210, "noteb", PRINT, align="left", style="flat",
       t_in=t8_shut + 0.2)
    tag("JOBS CUT", xe - HW, ye + 4760, 230, t8_jobs - 0.04, bg=CORAL)
    tag("SPENDING TRIMMED", xe - HW, ye + 5200, 230, t8_trimmed - 0.04, bg=CORAL)

    # ============================================================ F: the 2014 plan (line 9)
    xf, yf = CLUSTERS["F"]
    wd(F.PLAN_TXT, xf - HW, yf + 760, 320, "stencil", AMBER, align="left", style="flat", t_in=L(9) - 0.35)
    wd(F.PLAN_SRC_TXT, xf - HW, yf + 1060, 190, "noteb", PRINT2, align="left", style="flat",
       t_in=L(9) - 0.2)
    sw_cols = [(90, 160, 200), (230, 120, 70), (200, 190, 60), (150, 90, 170), (60, 160, 110), (220, 90, 120),
               (240, 200, 160), (80, 110, 200)]
    add(Rack(xf - HW, xf + HW, yf + 1380, 10, 290, 600, {1, 5, 8}, L(9) - 0.3, t9_styles - 0.05, sw_cols))
    add(Rack(xf - HW, xf + HW, yf + 2180, 10, 290, 600, {3, 7}, L(9) - 0.2, t9_styles + 0.12, sw_cols[3:] + sw_cols[:3]))
    wd("FEWER STYLES", xf, yf + 3230, 340, "foam", CREAM, t_in=t9_styles + 0.3)
    wd(F.STORES_TXT, xf, yf + 3840, 520, "foam", AMBER, t_in=t9_stores - 0.04)
    wd("OWN STORES TO CLOSE OR CONVERT", xf, yf + 4130, 220, "noteb", PRINT, style="flat", t_in=t9_stores + 0.1,
       max_w=2 * HW)
    add(Clog(xf, yf + 4740, 1450.0, (236, 120, 70), t_in=t9_core - 0.1, glow_t=t9_molded + 0.1))
    wd("CORE MOLDED FOOTWEAR", xf, yf + 5330, 280, "note", CREAM, style="flat", t_in=t9_molded + 0.05, max_w=2 * HW)

    # ============================================================ G: the record (line 10)
    xg, yg = CLUSTERS["G"]
    wd(f"{F.RECORD_YEAR} RECORD SALES", xg - HW, yg + 740, 250, "note", PRINT, align="left", style="flat",
       t_in=L(10) - 0.35, max_w=2 * HW)
    big = wd(F.REV24_TXT, xg - HW, yg + 1900, 900, "foam", LIME, align="left", t_in=t10_four - 0.04, gain=0.24)
    mult = wd(F.MULT_TXT, xg + HW, yg + 1450, 520, "foam", AMBER, align="right", t_in=t10_billion + 0.15)
    wd(f"{F.LOSS_YEAR} SALES", xg + HW, yg + 1720, 200, "noteb", PRINT, align="right", style="flat", t_in=t10_billion + 0.25)
    wd("INCL. HEYDUDE", xg + HW, yg + 1960, 180, "noteb", PRINT2, align="right", style="flat", t_in=t10_billion + 0.35)
    assert big.box(res)[2] + 150 < mult.box(res)[0], "record row collides"
    pitch_g, r_g = 136.0, 48.0
    ggx = xg - 19 * pitch_g / 2
    ggy = yg + 4960.0
    t_fill0 = max(t10_sales, L(10) + 0.5)
    add(Grid(ggx, ggy, 20, 21, pitch_g, r_g, [(0, F.HOLES_2008, L(10) - 0.2, L(10) + 0.3, CREAM),
                                               (F.HOLES_2008, F.HOLES_2024, t_fill0, t10_four - 0.02, LIME)],
             t_in=L(10) - 0.35))
    assert ggy - 20 * pitch_g - r_g > yg + 1900 + 0.22 * 900 + 40, "grid hits the number"
    y08 = ggy - (F.HOLES_2008 // 20 + 1) * pitch_g + pitch_g / 2 - 2
    add(Stroke([(ggx - 80, y08), (ggx + 19 * pitch_g + 80, y08)], L(10) + 0.25, dur=0.3, rgb=CREAM, w=18, dash=(56.0, 38.0)))
    tag(f"{F.LOSS_YEAR}: {F.REV08_TXT}", ggx - 60, y08 - 150, 190, L(10) + 0.3, bg=(36, 38, 42), ink=CREAM, font="noteb",
        gain=0.1)
    wd(F.HOLE_KEY_TXT, xg, ggy + 320, 190, "noteb", PRINT2, style="flat", t_in=L(10) - 0.2)

    # ============================================================ H: the lesson (lines 11, 12)
    xh, yh = CLUSTERS["H"]
    les = wd("LESSON", xh - HW, yh + 1050, 400, "foam", CREAM, align="left", t_in=L(11) - 0.4)
    lb = les.box(res)
    add(Stroke([(lb[0] - 90, lb[1] - 90), (lb[2] + 90, lb[1] - 90), (lb[2] + 90, lb[3] + 70), (lb[0] - 90, lb[3] + 70),
                (lb[0] - 90, lb[1] - 90)], L(11) - 0.25, dur=0.4, rgb=CREAM, w=18, sound=False))   # silent: 'Fads' must cut through
    size_h, gap_h = 220.0, 14.0
    cr_h0 = xh - (5 * (size_h + gap_h) - gap_h) / 2
    cr_floor = yh + 3150.0
    demand_rows = 3
    y_dem = cr_floor - demand_rows * (size_h + gap_h) + gap_h / 2 - 8
    add(Stroke([(xh - HW, y_dem), (xh + HW - 40, y_dem)], L(11) - 0.2, dur=0.35, rgb=AMBER, w=22, dash=(70.0, 46.0),
               sound=False))
    dm = wd("DEMAND", xh + HW, y_dem - 70, 210, "note", AMBER, align="right", style="flat", t_in=t11_demand - 0.1)
    add(Crates(cr_h0, cr_floor, 5, F.INV_BOXES, size_h, gap_h, L(11) + 0.4, t11_ahead + 0.1, rgb=CARD,
               line_row=demand_rows))
    wd("ILLUSTRATION", xh + HW, cr_floor - 30, 170, "noteb", PRINT2, align="right", style="flat", t_in=L(11) + 0.3)
    sp = wd("SUPPLY", xh - HW, cr_floor - 300, 210, "note", CARD, align="left", style="flat", t_in=t11_supply - 0.05)
    assert sp.box(res)[2] + 60 < cr_h0 and dm.box(res)[0] - 60 > cr_h0 + 5 * (size_h + gap_h), "lesson labels hit the crates"
    wd("THE BASICS", xh - HW, yh + 4150, 300, "note", PRINT, align="left", style="flat", t_in=t12_survive)
    xs = xh - HW
    for i, (word, tt) in enumerate((("COSTS", t12_fix - 0.1), ("INVENTORY", t12_fix + 0.17), ("FOCUS", t12_fix + 0.44))):
        tg = tag(word, xs, yh + 4620, 215, tt, bg=LIME, font="noteb")
        xs += tg.wh(res)[0] + 70
    assert xs - 70 < xh + HW + 20, ("basics row too wide", xs)
    wd("EDUCATION, NOT FINANCIAL ADVICE", xh, yh + 5220, 190, "noteb", PRINT2, style="flat", t_in=t12_survive)

    # ============================================================ camera
    bx = {k: box(k) for k in CLUSTERS}
    wide = (WX0 - 200, WY0 - 200, WX1 + 200, WY1)
    b_up = box("B", 500, 3700)
    e_up = box("E", 450, 3350)
    g_grid = box("G", 3900, 5450)
    h_up = box("H", 450, 3700)
    z0 = frame(0.0, *bx["A"], rot=-0.1, strength=0.16)
    frame(t1_million + 0.1, *bx["A"], rot=-0.07, k=1.012, strength=0.18, light=(xa, ya + 3500))
    frame(t2_four + 0.25, *bx["A"], rot=-0.04, k=1.025, strength=0.2, light=(xa, ya + 4300))
    frame(E(2) + 0.05, *bx["A"], rot=-0.03, k=1.03, strength=0.2, light=(xa, ya + 3000))
    frame(L(3) + 0.3, *b_up, rot=0.08, strength=0.2, light=(xb, yb + 2100))
    frame(E(3) + 0.05, *b_up, rot=0.05, k=1.02, strength=0.2, light=(xb, yb + 2300))
    frame(L(4) + 0.35, *bx["B"], rot=-0.04, strength=0.2, light=(xb, yb + 4400))
    frame(E(4) + 0.05, *bx["B"], rot=-0.02, k=1.02, strength=0.2, light=(xb, yb + 4400))
    frame(L(5) + 0.3, *bx["C"], rot=-0.08, strength=0.2, light=(xc, yc + 2800))
    frame(t5_seven + 0.2, *bx["C"], rot=-0.05, k=1.02, strength=0.2, light=(xc, yc + 2300))
    frame(E(5) + 0.05, *bx["C"], rot=-0.04, k=1.03, strength=0.2, light=(xc, yc + 2300))
    frame(L(6) + 0.3, *bx["D"], rot=0.07, strength=0.2, light=(xd, yd + 3000))
    frame(t6_seventy + 0.2, *bx["D"], rot=0.05, k=1.02, strength=0.2, light=(xd + 400, yd + 4000))
    frame(E(6) + 0.05, *bx["D"], rot=0.04, k=1.03, strength=0.2, light=(xd + 400, yd + 4000))
    frame(L(7) + 0.35, *e_up, rot=-0.07, strength=0.2, light=(xe, ye + 1800))
    frame(E(7) + 0.05, *e_up, rot=-0.05, k=1.02, strength=0.2, light=(xe, ye + 2000))
    frame(L(8) + 0.3, *bx["E"], rot=0.05, strength=0.2, light=(xe, ye + 4300))
    frame(E(8) + 0.05, *bx["E"], rot=0.03, k=1.02, strength=0.2, light=(xe, ye + 4300))
    frame(L(9) + 0.3, *bx["F"], rot=-0.06, strength=0.2, light=(xf, yf + 2000))
    frame(t9_molded + 0.3, *bx["F"], rot=-0.04, k=1.02, strength=0.2, light=(xf, yf + 3800))
    frame(E(9) + 0.05, *bx["F"], rot=-0.03, k=1.03, strength=0.2, light=(xf, yf + 3800))
    frame(L(10) + 0.3, *g_grid, rot=0.06, strength=0.2, light=(xg, yg + 4600))
    frame(t10_four + 0.25, *bx["G"], rot=0.04, strength=0.2, light=(xg, yg + 2800))
    frame(E(10) + 0.05, *bx["G"], rot=0.03, k=1.02, strength=0.2, light=(xg, yg + 2800))
    frame(L(11) + 0.3, *h_up, rot=-0.06, strength=0.2, light=(xh, yh + 2400))
    frame(E(11) + 0.05, *h_up, rot=-0.05, k=1.02, strength=0.2, light=(xh, yh + 2600))
    frame(L(12) + 0.3, *bx["H"], rot=0.04, strength=0.2, light=(xh, yh + 4300))
    frame(E(12) + 0.08, *bx["H"], rot=0.03, k=1.02, strength=0.2, light=(xh, yh + 4300))
    frame(t_wide + 0.55, *wide, rot=-0.06, strength=0.1, radius=0.75 * FH / 0.12, light=(0, 12000))
    frame(t_wide + 1.0, *wide, rot=-0.08, k=1.02, strength=0.1, radius=0.75 * FH / 0.12, light=(0, 12000))
    t_A = hold0 - 0.06
    frame(t_A, *bx["A"], rot=-0.1, strength=0.16)

    def wob(t):
        hx = 7 * math.sin(t * 0.83 + 1.3) + 4 * math.sin(t * 1.71 + 0.2) + 2.5 * math.sin(t * 3.3)
        hy = 6 * math.sin(t * 0.67 + 2.1) + 3.5 * math.sin(t * 1.93 + 1.1) + 2 * math.sin(t * 2.9 + 0.5)
        hr = 0.12 * math.sin(t * 0.51 + 0.4) + 0.05 * math.sin(t * 1.37)
        return hx, hy, hr
    k0 = [k for k in film.cam_keys if k[0] == 0.0][0]
    w0 = wob(0.0)
    n0 = int(math.ceil((dur - 0.6) * 30))
    hold = [n / 30 for n in range(n0, int(math.floor(dur * 30)) + 1)] + [dur]
    assert t_wide + 1.05 < t_A < hold[0] - 0.05, ("no room for the loop", t_wide, t_A, hold[0])
    assert t_mask < hold[0] - 0.3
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

    add(Band(wall, 0.655, False))
    add(Band(wall, 0.061, True, soft=0.014))
    add(Disclaimer([F.SOURCES_TXT, F.DISCLAIMER_TXT]))

    film.cue("impact", t1_million + 0.02, 0.12)
    film.cue("impact", t2_four + 0.02, 0.14)
    film.cue("boom", t10_four + 0.02, 0.12)
    film.cue("riser", L(10) - 0.9, 0.08, dur=0.85)
    film.cue("shimmer", t10_billion + 0.1, 0.08)
    film.cue("heartbeat", L(7) + 0.05, 0.1)
    film.cue("heartbeat", L(7) + 0.95, 0.08)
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
                g_w = min(g_w, 0.14 if s - t_w >= 0.6 else 0.05)  # a short gap: the tail would mask the first word
        film.cue("whoosh", t_w, g_w)
    film._z0 = z0
    film._hits = dict(t0=0.0, l1=E(1) - 0.1, l2=E(2), l3=E(3), l4=E(4), l5=E(5), l6=E(6) + 0.1, l7=E(7) + 0.1,
                      l8=E(8) + 0.1, l9=E(9) + 0.1, l10=E(10) + 0.1, l11=E(11) + 0.1, l12=E(12) + 0.1, wide=t_wide + 0.9,
                      l13=t13_remember, end=dur - 0.2)
    film._timing_report = T.report()
    film._boxes = dict(bx, WIDE=wide)
    return film
