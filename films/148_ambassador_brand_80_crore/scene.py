"""148: WHY DID THE AMBASSADOR FAIL? ITS NAME SOLD FOR RS 80 CRORE.  Vertical Short (1080x1920) on this film's own
world, THE LAST AMBASSADORS UNDER A GARAGE BULB (make_board.py textures): the bodywork of the last cars, seen from
straight above, parked side by side and never washed since the plant stopped: taxi-yellow and white panels under a
film of road dust and soot with rain runs, black rubber seams and dulled chrome trim. The story is wiped into the
grime with a finger (the clean paint shows through in the letters), marked up in red grease pencil, and told by the
car's own parts: a chrome nameplate, a red beacon dome, a taxi roof sign, a paper under the wiper blade, a manila tag.

  TRUE SCALE  a field of 24,000 wiped dots on a white bonnet, one per car sold in a peak year (150 x 160); in line 8
              the grime runs back over them until 2,214 stay clean, one per car sold in 2013-14, its last full year.
  THE TYPE    Fredoka (condensed, rounded: the finger), Baloo 2 (the rupee sign it lacks), Oswald (chrome letters,
              enamel plate, roof sign), Courier Prime (paper and tag), Barlow Condensed (fixed lines). Every figure
              comes from facts.py; a figure appears whole on its spoken word, never rolling.
  Layout (x: XL / XR columns, y: rows R[0..3], y down; one bodywork panel per cell):
      R0  A hook, nameplate     1, 2, 13 | X0 (fuel cap, white)
      R1  B official car, beacon  3      | B2 taxi roof sign   3
      R2  C the dot field  4, 5, 8, 11   | E rivals  6, 7, 12
      R3  H the plant stopped  9         | I the name sold  10
Camera: A -> B -> B2 -> C -> E -> C -> H -> I -> C -> E -> wide over rows 0-2 -> A = the frame-0 key; the last 0.6 s
hold it frame by frame (the handheld wobble cancelled, as in films 128-147). World units are 4K px at zoom 1; a vertical
frame at zoom z shows 3840/z x 6827/z. Resting frames keep lettering between 7 % and 64 % of the height and 5 % and 88 %
of the width; Band redraws the empty bodywork below 65.5 % and a dark fade above 6.1 % (captions, fixed lines, icons).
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
                    ramp)

# ------------------------------------------------------------------ the look
BG = (9, 8, 7)                    # the dark between the cars
DIM = (4, 3, 3)
WHITE_P = (222, 218, 206)         # white paint (official car)
YELLOW_P = (238, 180, 22)         # taxi-yellow paint
WHITE_W = (244, 242, 234)         # wiped letters on white: the clean paint
YELLOW_W = (255, 206, 44)         # wiped letters on yellow
WHITE_N = (214, 210, 198)         # small wiped notes on white
YELLOW_N = (240, 192, 52)         # small wiped notes on yellow
RED = (250, 66, 48)               # red grease pencil
BEACON = (230, 30, 24)
MANILA = (212, 184, 128)
PAPER = (234, 228, 210)
INK = (30, 27, 24)
INK2 = (120, 114, 104)
WARM = (255, 206, 150)
RIM = (16, 12, 9)                 # grime pushed to the edge of a wiped stroke

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.08, 0.64        # a framed box sits between 8 % and 64 % of the height
LEFT_F, RIGHT_F = 0.06, 0.865    # ... and between 6 % and 86.5 % of the width

# ------------------------------------------------------------------ geography (world px, y down)
XL, XR = -2600.0, 2600.0          # column centres
HW = 1800.0                       # half width of a cluster's content
PHW = 2450.0                      # half width of a bodywork panel
PITCH = 6400.0
R = (0.0, PITCH, 2 * PITCH, 3 * PITCH)
PANELS = {"A": (XL, R[0], "Y"), "X0": (XR, R[0], "W"), "B": (XL, R[1], "W"), "B2": (XR, R[1], "Y"),
          "C": (XL, R[2], "W"), "E": (XR, R[2], "Y"), "H": (XL, R[3], "W"), "I": (XR, R[3], "Y")}
FIELD_CELL = 21.0
FIELD_W, FIELD_H = F.GRID_COLS * FIELD_CELL, F.GRID_ROWS * FIELD_CELL        # 4200 x 2520
CHW = 2150.0                      # half width of the field cluster (wider than the rest)
FIELD_X0 = XL - FIELD_W / 2
FIELD_Y0 = R[2] + 3520.0

LOOP = None

# ------------------------------------------------------------------ helpers (as in films 120-147)
_CAP = {}


def cap_h(res, font, size):
    if font not in _CAP:
        f = res.font(font, 1000)
        _CAP[font] = -f.getPath(f.textToGlyphs("H")[0]).computeTightBounds().top() / 1000
    return _CAP[font] * size


_FB = {}


def runs(res, text, font):
    """Split text into runs the font can draw and runs for the fallback (the rupee sign: 'rupee', Baloo 2)."""
    key = (text, font)
    if key not in _FB:
        f = res.font(font, 100)
        out = []
        for ch, gi in zip(text, f.textToGlyphs(text)):
            fn = font if (gi != 0 or ch == " ") else "rupee"
            if out and out[-1][1] == fn:
                out[-1][0] += ch
            else:
                out.append([ch, fn])
        _FB[key] = [(s, fn) for s, fn in out]
    return _FB[key]


def fb_scale(res, font, fn):
    return 1.0 if fn == font else cap_h(res, font, 1000) / cap_h(res, fn, 1000)


def tw(res, text, size, font, track=0.0):
    total = 0.0
    n = 0
    for s, fn in runs(res, text, font):
        f = res.font(fn, size * fb_scale(res, font, fn))
        total += sum(f.getWidths(f.textToGlyphs(s)))
        n += len(s)
    return total + track * size * max(0, n - 1)


def dtext(c, res, text, x, y, size, font, p, track=0.0, align="left"):
    total = tw(res, text, size, font, track)
    x0 = x - total / 2 if align == "center" else x - total if align == "right" else x
    gap = track * size
    cx_ = x0
    for s, fn in runs(res, text, font):
        f = res.font(fn, size * fb_scale(res, font, fn))
        widths = f.getWidths(f.textToGlyphs(s))
        if gap == 0.0:
            c.drawString(s, cx_, y, f, p)
            cx_ += sum(widths)
        else:
            for i, ch in enumerate(s):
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
    """Cover rect with copies of img, each tw_ world px wide (drawImageRect tiles, never an image shader). The tiles
    meet edge to edge with antialiasing off, so each pixel gets exactly one tile: these textures carry alpha, and an
    overlap would draw a darker seam line."""
    th_ = th_ or tw_ * img.height() / img.width()
    if p is None:
        p = skia.Paint()
    p.setAntiAlias(False)
    x0 = math.floor((rect.left() - ox) / tw_) * tw_ + ox
    y0 = math.floor((rect.top() - oy) / th_) * th_ + oy
    y = y0
    while y < rect.bottom():
        x = x0
        while x < rect.right():
            c.drawImageRect(img, skia.Rect.MakeXYWH(x, y, tw_, th_), SAMPLING, p)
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


def streaks(c, res, rect, k, scale=1.0):
    """Knock grime streaks out of what was just drawn in this layer (kDstOut): a finger leaves ridges."""
    if k <= 0.01:
        return
    p = skia.Paint(AntiAlias=True)
    p.setBlendMode(skia.BlendMode.kDstOut)
    p.setAlphaf(min(1.0, k))
    tile_rect(c, tex(res, "wipe", 1024), rect, BOARD.WIPE_W * scale, 211.0, 97.0, p)


# ------------------------------------------------------------------ lettering styles
def wipe_style(c, res, text, x, y, s, font, rgb, a, align="left", track=0.0):
    """Wiped into the grime with a finger: a dark rim of pushed grime, the clean paint inside with soft edges, a few
    ridges of grime left in the stroke, a faint gloss on top."""
    if a <= 0.01:
        return
    w = tw(res, text, s, font, track)
    x0 = x - w / 2 if align == "center" else x - w if align == "right" else x
    dtext(c, res, text, x, y + s * 0.012, s, font, paint(RIM, 0.55 * a, blur=s * 0.045), track, align)
    r = skia.Rect.MakeLTRB(x0 - s * 0.12, y - s * 1.1, x0 + w + s * 0.12, y + s * 0.32)
    c.saveLayer(r, None)
    dtext(c, res, text, x, y, s, font, paint(rgb, a, blur=max(1.0, s * 0.006)), track, align)
    streaks(c, res, r, 0.42, max(0.35, s / 900))
    gl = lin(0, y - s * 0.75, 0, y, [(255, 255, 255, 46), (255, 255, 255, 0)])
    gl.setBlendMode(skia.BlendMode.kSrcATop)
    c.drawRect(r, gl)
    c.restore()


def grease_style(c, res, text, x, y, s, font, rgb, a, align="left", track=0.0):
    """Red grease pencil: waxy, a little broken where the pencil skipped on the grit."""
    if a <= 0.01:
        return
    w = tw(res, text, s, font, track)
    x0 = x - w / 2 if align == "center" else x - w if align == "right" else x
    dtext(c, res, text, x + s * 0.015, y + s * 0.03, s, font, paint((0, 0, 0), 0.45 * a, blur=s * 0.05), track, align)
    r = skia.Rect.MakeLTRB(x0 - s * 0.1, y - s * 1.05, x0 + w + s * 0.1, y + s * 0.3)
    c.saveLayer(r, None)
    dtext(c, res, text, x, y, s, font, paint(rgb, 0.96 * a), track, align)
    streaks(c, res, r, 0.32, max(0.25, s / 1200))
    c.restore()


def type_style(c, res, text, x, y, s, font, rgb, a, align="left", track=0.0):
    """Typewriter ink on paper: flat, a hair soft."""
    if a <= 0.01:
        return
    dtext(c, res, text, x, y, s, font, paint(rgb, 0.93 * a, blur=max(0.6, s * 0.006)), track, align)


STYLES = {"wipe": wipe_style, "grease": grease_style, "type": type_style}


# ------------------------------------------------------------------ items
class It(Item):
    """Item with an AWAY window: away = (t_leave, t_back) fades it out from t_leave and brings it back from t_back;
    dim = (t, k) multiplies it by k from t on."""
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
    """Lettering. style wipe (finger in the grime, revealed left to right over `write` s, as a finger moves),
    grease (red pencil, the same reveal) or type (on paper, rises in). A figure may wait as a placeholder `ph` ('?')
    from t_in until t_land, when it is knocked out and the figure pressed in whole; a figure never wipes on part by
    part and never shows any other number. pulse: emphasis bumps; lit: moments it brightens."""
    z = 70

    def __init__(self, text, x, y, size, font="wipe", rgb=WHITE_W, t_in=-5.0, align="center", track=0.0, style="wipe",
                 t_land=None, ph=None, max_w=None, t_out=None, pulse=(), ph_rgb=None, write=0.35, sound=True, z=None,
                 gain=0.12, dim=None, lit=(), away=None, lit_rgb=None):
        super().__init__(t_in, t_out, z, sound)
        self.text, self.x, self.y, self.size, self.font, self.rgb = text, x, y, size, font, rgb
        self.align, self.track, self.style, self.t_land, self.ph = align, track, style, t_land, ph
        self.max_w, self.pulse, self.ph_rgb, self.write, self.gain = max_w, pulse, ph_rgb or rgb, write, gain
        self.dim, self.lit, self.away, self.lit_rgb = dim, lit, away, lit_rgb or (255, 255, 255)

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
        kind = {"wipe": "slide", "grease": "pencil", "type": "tick"}[self.style]
        if self.t_land is not None and self.t_land > 0:
            out.append(("pop", self.t_land, self.gain + 0.08, {}))
        elif self.t_in > 0:
            out.append((kind, self.t_in, self.gain, {"dur": 0.4} if kind == "pencil" else {}))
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
            rgb = mix(rgb, self.lit_rgb, 0.6 * g)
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
            elif self.style == "type":
                k = ramp(t, t0, 0.2)
                dy = (1 - ease_out_cubic(ramp(t, t0, 0.3))) * s * 0.25
            else:                                               # wiped / pencilled on, left to right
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
    """A mark along a path, drawn on over dur. kind grease (red pencil) or finger (wiped through the grime in the
    panel's clean paint). closed paths (ellipses, wheels) come from path=."""
    z = 66

    def __init__(self, pts, t_in, dur=0.3, rgb=RED, w=40, kind="grease", t_out=None, sound=True, z=None, alpha=0.95,
                 gain=0.08, path=None, arrow=0.0, dim=None, away=None, dx=None):
        super().__init__(t_in, t_out, z, sound)
        if path is None:
            path = skia.Path()
            path.moveTo(*pts[0])
            for q in pts[1:]:
                path.lineTo(*q)
        self.path, self.pts = path, pts
        self.dur, self.rgb, self.w, self.kind, self.alpha, self.gain = dur, rgb, w, kind, alpha, gain
        self.arrow, self.dim, self.away, self.dx = arrow, dim, away, dx
        b = path.computeTightBounds()
        m = w + arrow + 120 + (abs(dx[0]) if dx else 0)
        self.bb = skia.Rect.MakeLTRB(b.left() - m, b.top() - m, b.right() + m, b.bottom() + m)

    def bounds(self, res):
        return self.bb

    def cues(self):
        if self.t_in <= 0:
            return []
        kind = "pencil" if self.kind == "grease" else "slide"
        return [(kind, self.t_in, self.gain, {"dur": max(0.2, self.dur)} if kind == "pencil" else {})]

    def draw(self, c, res, t):
        a = self.fade(t) * self.alpha
        if a <= 0.01 or (self.t_in > 0 and t < self.t_in):
            return
        u = 1.0 if self.t_in <= 0 or self.dur <= 0 else ease_in_out(ramp(t, self.t_in, self.dur))
        pth = partial_path(self.path, u)
        c.save()
        if self.dx:                                          # drives in: (offset, t0, dur)
            off, t0, du = self.dx
            c.translate(off * (1 - ease_out_cubic(ramp(t, t0, du))), 0)
        if self.kind == "finger":
            rim = paint(RIM, 0.55 * a, stroke=self.w * 1.25, blur=self.w * 0.35)
            c.drawPath(pth, rim)
            b = pth.computeTightBounds()
            r = skia.Rect.MakeLTRB(b.left() - self.w, b.top() - self.w, b.right() + self.w, b.bottom() + self.w)
            c.saveLayer(r, None)
            c.drawPath(pth, paint(self.rgb, a, stroke=self.w, blur=max(1.0, self.w * 0.05)))
            streaks(c, res, r, 0.38, max(0.3, self.w / 120))
            c.restore()
        else:
            sh = paint((0, 0, 0), 0.4 * a, stroke=self.w, blur=self.w * 0.5)
            c.save(); c.translate(self.w * 0.15, self.w * 0.3); c.drawPath(pth, sh); c.restore()
            b = pth.computeTightBounds()
            r = skia.Rect.MakeLTRB(b.left() - self.w, b.top() - self.w, b.right() + self.w, b.bottom() + self.w)
            c.saveLayer(r, None)
            c.drawPath(pth, paint(self.rgb, a, stroke=self.w))
            streaks(c, res, r, 0.3, max(0.25, self.w / 160))
            c.restore()
        if self.arrow and u >= 0.98 and self.pts:
            (xa, ya), (xb, yb) = self.pts[-2], self.pts[-1]
            ang = math.atan2(yb - ya, xb - xa)
            for sgn in (-1, 1):
                c.drawLine(xb, yb, xb - self.arrow * math.cos(ang + sgn * 0.5), yb - self.arrow * math.sin(ang + sgn * 0.5),
                           paint(self.rgb, a, stroke=self.w))
        c.restore()


def ellipse_path(cx, cy, rx, ry, start=-100.0, sweep=380.0):
    p = skia.Path()
    p.addArc(skia.Rect.MakeLTRB(cx - rx, cy - ry, cx + rx, cy + ry), start, min(359.9, sweep))
    if sweep > 360:
        p.arcTo(skia.Rect.MakeLTRB(cx - rx * 1.03, cy - ry * 1.05, cx + rx * 1.03, cy + ry * 1.05), start + 359.9,
                sweep - 360, False)
    return p


# side-view car outlines, x in 0..1 of the length (left = front), y up in body lengths; wheels (x, r)
CARS = {
    # the Ambassador's own kind of shape: a tall, rounded old saloon
    "saloon": dict(body=[(0.00, 0.10), (0.02, 0.20), (0.20, 0.24), (0.30, 0.25), (0.38, 0.38), (0.44, 0.41),
                         (0.68, 0.41), (0.76, 0.34), (0.86, 0.26), (0.98, 0.23), (1.00, 0.12), (0.99, 0.06),
                         (0.01, 0.06)], wheels=[(0.20, 0.075), (0.80, 0.075)]),
    "hatch": dict(body=[(0.00, 0.10), (0.03, 0.22), (0.24, 0.27), (0.38, 0.44), (0.47, 0.47), (0.88, 0.47),
                        (0.97, 0.40), (1.00, 0.26), (1.00, 0.08), (0.02, 0.06)], wheels=[(0.20, 0.09), (0.80, 0.09)]),
    "sedan": dict(body=[(0.00, 0.12), (0.02, 0.21), (0.24, 0.25), (0.36, 0.36), (0.45, 0.39), (0.64, 0.39),
                        (0.74, 0.30), (0.98, 0.27), (1.00, 0.20), (0.99, 0.08), (0.01, 0.07)],
                  wheels=[(0.19, 0.075), (0.80, 0.075)]),
    "suv": dict(body=[(0.00, 0.14), (0.02, 0.30), (0.20, 0.33), (0.30, 0.50), (0.38, 0.53), (0.96, 0.53),
                      (1.00, 0.46), (1.00, 0.10), (0.02, 0.08)], wheels=[(0.19, 0.09), (0.80, 0.09)]),
}


def car_paths(kind, x, y, w):
    """The body path and the wheel paths of a car outline: (x, y) = front bottom corner (y = ground line)."""
    d = CARS[kind]
    body = skia.Path()
    for i, (u, v) in enumerate(d["body"]):
        (body.moveTo if i == 0 else body.lineTo)(x + u * w, y - v * w)
    body.close()
    wheels = []
    for (u, r) in d["wheels"]:
        p = skia.Path()
        p.addCircle(x + u * w, y - r * w + 0.01 * w, r * w)
        wheels.append(p)
    return body, wheels


class DotField(It):
    """TRUE SCALE: cols x rows wiped dots, one per car. Rows wipe in top to bottom from t_on (over sweep s); from
    t_grime the grime runs back down over every dot but the kept ones (counted from the bottom row up, left to right),
    over grime_dur s; the kept ones then brighten."""
    z = 60

    def __init__(self, x0, y0, cell, cols, rows, kept, t_on, sweep, t_grime, grime_dur, rgb, r):
        super().__init__(t_on, None, None, True)
        self.x0, self.y0, self.cell, self.cols, self.rows = x0, y0, cell, cols, rows
        self.kept, self.sweep, self.t_grime, self.grime_dur, self.rgb, self.r = kept, sweep, t_grime, grime_dur, rgb, r
        full, rem = divmod(kept, cols)
        self.keep_row = rows - full - (1 if rem else 0)       # first row (from the top) with kept dots
        self.rem = rem
        self.rowpts = []
        for j in range(rows):
            y = y0 + (j + 0.5) * cell
            pts = [skia.Point(x0 + (i + 0.5 + 0.13 * (hsh(j * cols + i, 1) - 0.5)) * cell,
                              y + 0.13 * (hsh(j * cols + i, 2) - 0.5) * cell) for i in range(cols)]   # hand-wiped
            self.rowpts.append(pts)
        self.n_drawn = sum(1 for j in range(rows) for i in range(cols) if self.is_kept(j, i))
        assert self.n_drawn == kept, (self.n_drawn, kept)
        assert len(self.rowpts) * cols == F.PEAK

    def is_kept(self, j, i):
        if j > self.keep_row or (j == self.keep_row and self.rem == 0):
            return True
        return j == self.keep_row and i < self.rem

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.y0 - 300, self.x0 + self.cols * self.cell + 300,
                                  self.y0 + self.rows * self.cell + 300)

    def cues(self):
        return [("shimmer", self.t_in, 0.06, {}), ("slide", self.t_grime, 0.12, {})]

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or t < self.t_in:
            return
        p = paint(self.rgb, 1.0, stroke=self.r * 2)
        p.setStrokeCap(skia.Paint.kRound_Cap)
        rim = paint(RIM, 0.35, stroke=self.r * 2.6)
        rim.setStrokeCap(skia.Paint.kRound_Cap)
        bright = glow_at(t, ((self.t_grime + self.grime_dur, 1e9),))
        for j, pts in enumerate(self.rowpts):
            u_in = ramp(t, self.t_in + self.sweep * j / self.rows, 0.08)
            if u_in <= 0:
                continue
            ug = ramp(t, self.t_grime + self.grime_dur * j / max(1, self.keep_row), 0.12)
            if j < self.keep_row or (j == self.keep_row and self.rem):
                lost = pts if j < self.keep_row else pts[self.rem:]
                kept = [] if j < self.keep_row else pts[:self.rem]
            else:
                lost, kept = [], pts
            al = a * u_in * (1 - ug)
            if lost and al > 0.01:
                rim.setAlphaf(0.35 * al); c.drawPoints(skia.Canvas.kPoints_PointMode, lost, rim)
                p.setColor(col(self.rgb, 255 * 0.92 * al)); c.drawPoints(skia.Canvas.kPoints_PointMode, lost, p)
            if kept:
                ak = a * u_in
                rim.setAlphaf(0.35 * ak); c.drawPoints(skia.Canvas.kPoints_PointMode, kept, rim)
                p.setColor(col(mix(self.rgb, (255, 236, 170), 0.55 * bright), 255 * 0.95 * ak))
                c.drawPoints(skia.Canvas.kPoints_PointMode, kept, p)


def tube(c, pth, w, a):
    """A chrome rail: dark edge, steel body, a thin highlight."""
    c.drawPath(pth, paint((0, 0, 0), 0.5 * a, stroke=w * 1.5, blur=w * 0.4))
    c.drawPath(pth, paint((40, 42, 46), a, stroke=w * 1.18))
    c.drawPath(pth, paint((150, 154, 160), a, stroke=w))
    c.save(); c.translate(-w * 0.18, -w * 0.18)
    c.drawPath(pth, paint((236, 238, 240), 0.85 * a, stroke=w * 0.28))
    c.restore()


class Fence(It):
    """A chrome rail fence round the field, drawn on from t_in over dur, with posts; from t_break its right side is
    bent open in the middle (the rivals came through)."""
    z = 64

    def __init__(self, x0, y0, x1, y1, t_in, dur=0.7, t_break=None, w=46.0):
        super().__init__(t_in, None, None, True)
        self.x0, self.y0, self.x1, self.y1, self.dur, self.t_break, self.w = x0, y0, x1, y1, dur, t_break, w
        p = skia.Path()
        p.moveTo(x0, y0); p.lineTo(x1, y0); p.lineTo(x1, y1); p.lineTo(x0, y1); p.close()
        self.path = p
        per = 2 * (x1 - x0) + 2 * (y1 - y0)
        self.posts = []
        n = int(per / 520)
        for k in range(n):
            s = k * per / n
            self.posts.append((s / per, self._at(s)))

    def _at(self, s):
        x0, y0, x1, y1 = self.x0, self.y0, self.x1, self.y1
        w_, h_ = x1 - x0, y1 - y0
        if s < w_:
            return x0 + s, y0
        s -= w_
        if s < h_:
            return x1, y0 + s
        s -= h_
        if s < w_:
            return x1 - s, y1
        return x0, y1 - (s - w_)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 500, self.y0 - 500, self.x1 + 900, self.y1 + 500)

    def cues(self):
        out = [("click", self.t_in, 0.12, {}), ("slide", self.t_in + 0.1, 0.1, {})]
        if self.t_break:
            out.append(("impact", self.t_break, 0.1, {}))
        return out

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or t < self.t_in:
            return
        u = ease_in_out(ramp(t, self.t_in, self.dur))
        broken = self.t_break is not None and t >= self.t_break
        if broken:
            k = ease_out_back(ramp(t, self.t_break, 0.3), 1.6)
            ym = (self.y0 + self.y1) / 2
            gap = 520 * k
            p = skia.Path()
            p.moveTo(self.x1, ym - gap); p.lineTo(self.x1, self.y0); p.lineTo(self.x0, self.y0)
            p.lineTo(self.x0, self.y1); p.lineTo(self.x1, self.y1); p.lineTo(self.x1, ym + gap)
            tube(c, p, self.w, a)
            for sgn in (-1, 1):                                  # bent ends
                q = skia.Path()
                q.moveTo(self.x1, ym + sgn * gap)
                q.quadTo(self.x1 + 60 * k, ym + sgn * gap * 0.75, self.x1 + 260 * k, ym + sgn * gap * 0.55)
                tube(c, q, self.w, a)
        else:
            tube(c, partial_path(self.path, u), self.w, a)
        for (f, (px, py)) in self.posts:
            if f > u + 1e-3:
                continue
            if broken and px == self.x1 and abs(py - (self.y0 + self.y1) / 2) < 600:
                continue
            c.drawCircle(px + 10, py + 16, self.w * 1.05, paint((0, 0, 0), 0.5 * a, blur=10))
            c.drawCircle(px, py, self.w * 0.95, rad(px - 12, py - 12, self.w * 1.1, [(240, 242, 244), (120, 124, 130),
                                                                                     (50, 52, 56)], [0.0, 0.6, 1.0]))


class Plate(It):
    """An enamel plate hung on the fence by two wires: cream enamel, a dark red border, chrome-font lettering."""
    z = 74

    def __init__(self, lines, x, y, w, sizes, t_in, wire_y=None, gain=0.2):
        super().__init__(t_in, None, None, True)
        self.lines, self.x, self.y, self.w, self.sizes, self.wire_y, self.gain = lines, x, y, w, sizes, wire_y, gain

    def h(self, res):
        return sum(s * 1.32 for s in self.sizes) + 200

    def box(self, res):
        h = self.h(res)
        return self.x - self.w / 2, self.y, self.x + self.w / 2, self.y + h

    def bounds(self, res):
        x0, y0, x1, y1 = self.box(res)
        return skia.Rect.MakeLTRB(x0 - 300, min(y0, self.wire_y or y0) - 300, x1 + 300, y1 + 300)

    def cues(self):
        return [("click", self.t_in, self.gain, {})]

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or t < self.t_in:
            return
        a *= ramp(t, self.t_in, 0.06)
        sc = pop_scale(t, self.t_in, 0.25, 0.1)
        x0, y0, x1, y1 = self.box(res)
        if self.wire_y is not None:
            for xw in (x0 + 180, x1 - 180):
                c.drawLine(xw, self.wire_y, xw, y0 + 60, paint((30, 30, 32), a, stroke=14))
        c.save()
        c.translate(self.x, y0); c.scale(sc, sc); c.translate(-self.x, -y0)
        c.drawRRect(rrect(x0 + 24, y0 + 40, x1 + 24, y1 + 40, 60), paint((0, 0, 0), 0.55 * a, blur=40))
        c.drawRRect(rrect(x0, y0, x1, y1, 60), lin(0, y0, 0, y1, [(244, 238, 222, int(255 * a)), (214, 206, 186, int(255 * a))]))
        c.drawRRect(rrect(x0 + 40, y0 + 40, x1 - 40, y1 - 40, 36), paint((150, 30, 26), a, stroke=22))
        yy = y0 + 100
        for s, size in zip(self.lines, self.sizes):
            yy += size * 1.32
            dtext(c, res, s, self.x, yy - size * 0.32, size, "chrome", paint((120, 24, 20), 0.97 * a), 0.02, "center")
        for xb in (x0 + 180, x1 - 180):                                     # rivets
            c.drawCircle(xb, y0 + 75, 22, paint((110, 108, 104), a))
        c.restore()


class Nameplate(It):
    """Chrome letters bolted to the bodywork (the film's own type, not the car's badge). glints: times a light sweeps
    across; off: per-letter times when a letter is unbolted (lifts, then drops away), leaving its two bolt holes."""
    z = 68

    def __init__(self, text, x, y, size, t_in=-5.0, glints=(), off=None, gain=0.1):
        super().__init__(t_in, None, None, True)
        self.text, self.x, self.y, self.size, self.glints, self.off, self.gain = text, x, y, size, glints, off, gain

    def letters(self, res):
        f = res.font("chrome", self.size)
        g = f.textToGlyphs(self.text)
        widths = f.getWidths(g)
        track = self.size * 0.06
        total = sum(widths) + track * (len(self.text) - 1)
        x = self.x - total / 2
        out = []
        for ch, wd in zip(self.text, widths):
            out.append((ch, x, wd))
            x += wd + track
        return out, total

    def box(self, res):
        _, total = self.letters(res)
        ch = cap_h(res, "chrome", self.size)
        return self.x - total / 2, self.y - ch, self.x + total / 2, self.y

    def bounds(self, res):
        x0, y0, x1, y1 = self.box(res)
        return skia.Rect.MakeLTRB(x0 - 400, y0 - 600, x1 + 400, y1 + 1400)

    def cues(self):
        out = [("shimmer", g, self.gain, {}) for g in self.glints if g > 0]
        if self.off:
            out += [("click", t, 0.1, {}) for t in self.off[::2]]
            out += [("drop", self.off[-1] + 0.25, 0.1, {})]
        return out

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or (self.t_in > 0 and t < self.t_in):
            return
        f = res.font("chrome", self.size)
        ch = cap_h(res, "chrome", self.size)
        lets, total = self.letters(res)
        y = self.y
        for i, (L, x, wd) in enumerate(lets):
            if L == " ":
                continue
            t_off = self.off[i] if self.off else None
            k, lift, drop = 1.0, 0.0, 0.0
            if t_off is not None and t >= t_off:
                lift = ramp(t, t_off, 0.12)
                drop = ease_in_out(ramp(t, t_off + 0.12, 0.35))
                k = 1 - drop
            # the bolt holes (always there; seen once a letter is gone)
            for fx in (0.3, 0.7):
                c.drawCircle(x + wd * fx, y - ch * 0.5, self.size * 0.035, paint((12, 10, 8), 0.8 * a))
            if k <= 0.01:
                continue
            c.save()
            c.translate(x + wd / 2, y - ch / 2)
            sc = 1 + 0.06 * lift - 0.25 * drop
            c.scale(sc, sc)
            c.translate(-(x + wd / 2), -(y - ch / 2) + 900 * drop * drop)
            sh_off = self.size * (0.03 + 0.08 * lift)
            c.drawString(L, x + sh_off, y + sh_off * 1.6, f, paint((0, 0, 0), 0.55 * a * k, blur=self.size * 0.05))
            c.drawString(L, x, y, f, paint((30, 32, 36), a * k, stroke=self.size * 0.05))
            body = lin(0, y - ch, 0, y, [(250, 250, 252, int(255 * a * k)), (150, 154, 160, int(255 * a * k)),
                                         (70, 72, 78, int(255 * a * k)), (200, 204, 210, int(255 * a * k)),
                                         (110, 112, 118, int(255 * a * k))], [0.0, 0.42, 0.5, 0.62, 1.0])
            c.drawString(L, x, y, f, body)
            c.restore()
        # glints: a bright band sweeping across the letters
        for tg in self.glints:
            u = ramp(t, tg, 0.5)
            if 0 < u < 1:
                gx = self.x - total / 2 - 400 + (total + 800) * u
                c.save()
                pth = skia.Path()
                for (L, x, wd) in lets:
                    if L != " ":
                        pth.addPath(f.getPath(f.textToGlyphs(L)[0]), x, y)
                c.clipPath(pth, skia.ClipOp.kIntersect, True)
                gp = lin(gx - 220, 0, gx + 220, 0, [(255, 255, 255, 0), (255, 255, 255, int(230 * a)), (255, 255, 255, 0)])
                c.drawRect(skia.Rect.MakeLTRB(gx - 240, y - ch - 50, gx + 240, y + 50), gp)
                c.restore()


class Beacon(It):
    """A red beacon dome on a chrome base (the official car's light). lit: (t_on, t_off) windows it turns and glows."""
    z = 62

    def __init__(self, x, y, r, t_in=-5.0, lit=()):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.r, self.lit = x, y, r, lit

    def bounds(self, res):
        m = self.r * 3.2
        return skia.Rect.MakeLTRB(self.x - m, self.y - m, self.x + m, self.y + m)

    def cues(self):
        return [("pop", e[0] if isinstance(e, tuple) else e, 0.14, {}) for e in self.lit if (e[0] if isinstance(e, tuple) else e) > 0]

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        x, y, r = self.x, self.y, self.r
        g = glow_at(t, self.lit)
        c.drawCircle(x + r * 0.12, y + r * 0.2, r * 1.32, paint((0, 0, 0), 0.6 * a, blur=r * 0.2))
        c.drawCircle(x, y, r * 1.25, rad(x - r * 0.3, y - r * 0.3, r * 1.5, [(236, 238, 240), (120, 124, 130),
                                                                             (40, 42, 46)], [0.0, 0.55, 1.0]))
        base = mix((110, 16, 12), BEACON, 0.35 + 0.65 * g)
        c.drawCircle(x, y, r, rad(x - r * 0.35, y - r * 0.4, r * 1.3, [mix(base, (255, 210, 200), 0.5), base,
                                                                       shade(base, 0.45)], [0.0, 0.5, 1.0]))
        if g > 0.01:                                                     # the turning light
            ang = (t * 300) % 360
            c.save(); c.translate(x, y); c.rotate(ang)
            c.drawRect(skia.Rect.MakeLTRB(-r * 0.18, -r * 0.95, r * 0.18, r * 0.95), paint((255, 230, 220), 0.55 * a * g, blur=r * 0.12))
            c.restore()
            add_glow(c, x, y, r * 4.2, (255, 60, 40), 0.42 * a * g)
        c.drawCircle(x - r * 0.35, y - r * 0.4, r * 0.22, paint((255, 255, 255), 0.5 * a, blur=r * 0.08))


class RoofSign(It):
    """A taxi roof sign seen from above: a black box with a chrome rim and TAXI lettering that lights up."""
    z = 62

    def __init__(self, x, y, w, h, text, t_in=-5.0, lit=()):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.w, self.h, self.text, self.lit = x, y, w, h, text, lit

    def box(self, res):
        return self.x - self.w / 2, self.y - self.h / 2, self.x + self.w / 2, self.y + self.h / 2

    def bounds(self, res):
        x0, y0, x1, y1 = self.box(res)
        return skia.Rect.MakeLTRB(x0 - 900, y0 - 900, x1 + 900, y1 + 900)

    def cues(self):
        return [("click", e[0] if isinstance(e, tuple) else e, 0.16, {}) for e in self.lit]

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        x0, y0, x1, y1 = self.box(res)
        g = glow_at(t, self.lit)
        c.drawRRect(rrect(x0 + 40, y0 + 70, x1 + 40, y1 + 70, 120), paint((0, 0, 0), 0.6 * a, blur=60))
        c.drawRRect(rrect(x0 - 40, y0 - 40, x1 + 40, y1 + 40, 150), lin(0, y0, 0, y1, [(220, 222, 226), (90, 92, 98), (180, 182, 188)]))
        c.drawRRect(rrect(x0, y0, x1, y1, 120), lin(0, y0, 0, y1, [(34, 34, 36), (16, 16, 18)]))
        s = self.h * 0.62
        if g > 0.01:
            add_glow(c, self.x, self.y, self.w * 0.9, (255, 200, 60), 0.35 * a * g, 0.5)
        rgb = mix((120, 96, 30), (255, 214, 70), g)
        dtext(c, res, self.text, self.x, self.y + cap_h(res, "chrome", s) / 2, s, "chrome", paint(rgb, a), 0.12, "center")
        c.drawRRect(rrect(x0 + 60, y0 + 40, x1 - 60, y0 + self.h * 0.22, 60), paint((255, 255, 255), 0.06 * a))


class Paper(It):
    """A sheet of paper tucked under the wiper blade (a recreation, labelled): typed lines, grey rows."""
    z = 66

    def __init__(self, x, y, w, h, lines, t_in, rot=-2.0, rows=4, label=None, gain=0.16):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.w, self.h, self.lines, self.rot, self.rows, self.label, self.gain = \
            x, y, w, h, lines, rot, rows, label, gain

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w / 2 - 500, self.y - self.h / 2 - 500, self.x + self.w / 2 + 500,
                                  self.y + self.h / 2 + 500)

    def cues(self):
        return [("slide", self.t_in, self.gain, {})]

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or t < self.t_in:
            return
        u = ease_out_cubic(ramp(t, self.t_in, 0.35))
        a *= ramp(t, self.t_in, 0.1)
        c.save()
        c.translate(self.x, self.y - 300 * (1 - u)); c.rotate(self.rot)
        x0, y0, x1, y1 = -self.w / 2, -self.h / 2, self.w / 2, self.h / 2
        c.drawRect(skia.Rect.MakeLTRB(x0 + 30, y0 + 60, x1 + 40, y1 + 70), paint((0, 0, 0), 0.55 * a, blur=50))
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), lin(0, y0, 0, y1, [mix(PAPER, (255, 255, 255), 0.3) + (int(255 * a),),
                                                                         shade(PAPER, 0.88) + (int(255 * a),)]))
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), paint((160, 140, 110), 0.25 * a, stroke=6))
        yy = y0 + 160
        for (s, size, bold) in self.lines:
            yy += size * 1.25
            dtext(c, res, s, x0 + 170, yy, size, "type", paint(INK, (0.95 if bold else 0.85) * a, blur=0.8), 0.0, "left")
        yy += 140
        for k in range(self.rows):
            wk = (self.w - 340) * (0.92 - 0.25 * hsh(k, 3))
            c.drawRRect(rrect(x0 + 170, yy, x0 + 170 + wk, yy + 46, 14), paint(INK2, 0.42 * a))
            yy += 120
        if self.label:
            s = 150
            dtext(c, res, self.label, x1 - 140, y1 - 110, s, "type", paint((150, 40, 30), 0.85 * a), 0.06, "right")
        c.restore()


class Wiper(It):
    """A wiper arm and blade lying across the paper: steel arm, black rubber blade, a pivot."""
    z = 67

    def __init__(self, x0, y0, x1, y1, t_in=-5.0):
        super().__init__(t_in, None, None, False)
        self.p0, self.p1 = (x0, y0), (x1, y1)

    def bounds(self, res):
        (x0, y0), (x1, y1) = self.p0, self.p1
        return skia.Rect.MakeLTRB(min(x0, x1) - 400, min(y0, y1) - 400, max(x0, x1) + 400, max(y0, y1) + 400)

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        (x0, y0), (x1, y1) = self.p0, self.p1
        c.drawLine(x0 + 30, y0 + 60, x1 + 30, y1 + 60, paint((0, 0, 0), 0.6 * a, stroke=130, blur=40))
        c.drawLine(x0, y0, x1, y1, paint((14, 14, 16), a, stroke=90))                       # rubber blade
        c.drawLine(x0, y0 - 6, x1, y1 - 6, paint((60, 60, 64), a, stroke=22))
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        c.drawLine(mx, my, mx + 2200, my - 900, paint((0, 0, 0), 0.5 * a, stroke=90, blur=30))
        c.drawLine(mx, my, mx + 2200, my - 900, paint((44, 44, 48), a, stroke=64))           # arm
        c.drawLine(mx, my - 10, mx + 2200, my - 910, paint((120, 122, 128), a, stroke=12))
        for (px, py) in ((x0 + (x1 - x0) * 0.25, y0 + (y1 - y0) * 0.25), (mx, my), (x0 + (x1 - x0) * 0.75, y0 + (y1 - y0) * 0.75)):
            c.drawCircle(px, py, 46, paint((70, 70, 74), a))


class Tag(It):
    """A manila price tag on a string: (x, y) = the tag's top-left; tie = where the string is tied."""
    z = 72

    def __init__(self, lines, x, y, size, t_in, tie=None, rot=0.0, sizes=None, gain=0.2, t_out=None):
        super().__init__(t_in, t_out, None, True)
        self.lines, self.x, self.y, self.size, self.tie, self.rot, self.gain = lines, x, y, size, tie, rot, gain
        self.sizes = sizes or [size] * len(lines)

    def wh(self, res):
        w = max(tw(res, s, z, "type", 0.0) for s, z in zip(self.lines, self.sizes)) + self.size * 2.4
        return w, sum(z * 1.3 for z in self.sizes) + self.size * 0.9

    def box(self, res):
        w, h = self.wh(res)
        return self.x, self.y, self.x + w, self.y + h

    def bounds(self, res):
        w, h = self.wh(res)
        tx, ty = self.tie or (self.x, self.y)
        return skia.Rect.MakeLTRB(min(self.x, tx) - 400, min(self.y, ty) - 400, self.x + w + 400, self.y + h + 400)

    def cues(self):
        return [("click", self.t_in, self.gain, {})]

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or (self.t_in > 0 and t < self.t_in):
            return
        w, h = self.wh(res)
        a *= ramp(t, self.t_in, 0.06) if self.t_in > 0 else 1.0
        sc = pop_scale(t, self.t_in, 0.25, 0.1) if self.t_in > 0 else 1.0
        x0, y0, x1, y1 = self.x, self.y, self.x + w, self.y + h
        hx, hy = x0 + self.size * 0.7, (y0 + y1) / 2
        if self.tie:
            tx, ty = self.tie
            pth = skia.Path(); pth.moveTo(tx, ty); pth.quadTo((tx + hx) / 2, max(ty, hy) + 160, hx, hy)
            c.drawPath(pth, paint((0, 0, 0), 0.4 * a, stroke=26, blur=10))
            c.drawPath(pth, paint((226, 220, 204), a, stroke=16))
        c.save()
        c.translate(x0, y0); c.rotate(self.rot); c.scale(sc, sc); c.translate(-x0, -y0)
        cut = h * 0.28
        shape = skia.Path()
        shape.moveTo(x0 + cut, y0); shape.lineTo(x1, y0); shape.lineTo(x1, y1); shape.lineTo(x0 + cut, y1)
        shape.lineTo(x0, y1 - cut); shape.lineTo(x0, y0 + cut); shape.close()
        c.save(); c.translate(22, 40); c.drawPath(shape, paint((0, 0, 0), 0.5 * a, blur=36)); c.restore()
        c.drawPath(shape, lin(0, y0, 0, y1, [mix(MANILA, (255, 255, 255), 0.25) + (int(255 * a),), shade(MANILA, 0.9) + (int(255 * a),)]))
        c.drawCircle(hx, hy, self.size * 0.26, paint((190, 170, 120), a))
        c.drawCircle(hx, hy, self.size * 0.13, paint((20, 16, 12), a))
        yy = y0 + self.size * 0.45
        for s, z in zip(self.lines, self.sizes):
            yy += z * 1.3
            dtext(c, res, s, x0 + self.size * 1.5, yy - z * 0.3, z, "type", paint(INK, 0.95 * a, blur=0.8), 0.0, "left")
        c.restore()


class Dressing(It):
    """Static parts of the bodywork: a chrome fuel cap, a door handle (no logos)."""
    z = 20

    def __init__(self, kind, x, y, s):
        super().__init__(-5.0, None, None, False)
        self.kind, self.x, self.y, self.s = kind, x, y, s

    def bounds(self, res):
        m = self.s * 2.5
        return skia.Rect.MakeLTRB(self.x - m, self.y - m, self.x + m, self.y + m)

    def draw(self, c, res, t):
        x, y, s = self.x, self.y, self.s
        if self.kind == "cap":
            c.drawCircle(x + s * 0.1, y + s * 0.16, s * 1.05, paint((0, 0, 0), 0.6, blur=s * 0.12))
            c.drawCircle(x, y, s, rad(x - s * 0.3, y - s * 0.3, s * 1.3, [(236, 238, 240), (130, 134, 140), (50, 52, 56)], [0, 0.6, 1]))
            c.drawCircle(x, y, s * 0.78, paint((60, 62, 66), 0.9, stroke=s * 0.05))
            for k in range(12):
                ang = k * math.pi / 6
                c.drawLine(x + math.cos(ang) * s * 0.82, y + math.sin(ang) * s * 0.82, x + math.cos(ang) * s * 0.95,
                           y + math.sin(ang) * s * 0.95, paint((40, 42, 46), 0.8, stroke=s * 0.04))
        elif self.kind == "handle":
            r = skia.Rect.MakeLTRB(x - s, y - s * 0.18, x + s, y + s * 0.18)
            c.drawRRect(skia.RRect.MakeRectXY(r.makeOffset(s * 0.06, s * 0.12), s * 0.18, s * 0.18), paint((0, 0, 0), 0.6, blur=s * 0.08))
            c.drawRRect(skia.RRect.MakeRectXY(r, s * 0.18, s * 0.18), lin(0, r.top(), 0, r.bottom(), [(240, 242, 244), (110, 114, 120), (200, 204, 210)]))
            c.drawCircle(x - s * 0.7, y, s * 0.08, paint((30, 30, 32), 0.9))


class Board(Item):
    """The static world: the dark between the cars, the bodywork panels (paint, grime, seams), the chrome strip
    between the columns, the warm bulb light. Drawn every frame; Band draws it again under the captions."""
    z = -100

    def __init__(self):
        super().__init__(-5.0, None, None, False)

    def draw(self, c, res, t, empty=False):
        v = res.view
        c.drawRect(v, paint(BG, 1.0))
        grime = tex(res, "grime", 1024)
        for key, (cx, ry, kind) in PANELS.items():
            r = skia.Rect.MakeLTRB(cx - PHW, ry + 60, cx + PHW, ry + PITCH - 60)
            if not skia.Rect.Intersects(r, v):
                continue
            rr = skia.RRect.MakeRectXY(r, 240, 240)
            base = WHITE_P if kind == "W" else YELLOW_P
            c.drawRRect(rr.makeOffset(0, 40) if hasattr(rr, "makeOffset") else rr, paint((0, 0, 0), 0.7, blur=60))
            c.save()
            c.clipRRect(rr, skia.ClipOp.kIntersect, True)
            c.drawRect(r, lin(r.left(), r.top(), r.right(), r.bottom(), [mix(base, (255, 255, 255), 0.12), base,
                                                                         shade(base, 0.82)], [0.0, 0.45, 1.0]))
            vis = skia.Rect.MakeLTRB(max(r.left(), v.left()), max(r.top(), v.top()), min(r.right(), v.right()),
                                     min(r.bottom(), v.bottom()))
            k_ = list(PANELS).index(key)                                  # stable per panel (never hash(): it is salted per process)
            tile_rect(c, grime, vis, BOARD.GRIME_W, 517.0 * ((3 * k_) % 7), 311.0 * ((2 * k_) % 5))
            # the gloss of the clear coat under the grime: one soft diagonal band
            c.drawRect(r, lin(r.left(), r.top(), r.right(), r.bottom(), [(255, 255, 255, 0), (255, 255, 255, 16),
                                                                         (255, 255, 255, 0)], [0.25, 0.4, 0.55]))
            c.restore()
            c.drawRRect(rr, paint((8, 6, 5), 0.85, stroke=46))                       # the panel gap
            c.drawRRect(skia.RRect.MakeRectXY(r.makeInset(40, 40), 210, 210), paint((255, 240, 220), 0.06, stroke=12))
        # the chrome strip between the columns and the rubber seals between the rows
        y0, y1 = max(v.top(), -1000), min(v.bottom(), R[3] + PITCH + 1000)
        if v.left() < 200 and v.right() > -200 and y1 > y0:
            c.drawRect(skia.Rect.MakeLTRB(-70, y0, 70, y1), lin(-70, 0, 70, 0, [(60, 62, 66), (210, 214, 220), (120, 124, 130),
                                                                               (230, 232, 236), (70, 72, 76)],
                                                                [0.0, 0.3, 0.5, 0.65, 1.0]))
        for cx, ry in [(cx, ry) for (cx, ry, _) in PANELS.values()]:
            if v.top() - 2000 < ry + 3000 < v.bottom() + 2000:
                add_glow(c, cx, ry + 2900, 4600, WARM, 0.08, 0.95)
        if not empty:
            sp = tex(res, "speck", 1024)
            tile_rect(c, sp, v, BOARD.SPECK_W, 91.0, 57.0)


class Band(Item):
    """Bottom (top=False): from y down, the bodywork again, empty and darkened, so the captions and the fixed lines sit
    on a plain surface and nothing of the story shows through. Top (top=True): a dark fade (the player's icons)."""
    z = 95

    def __init__(self, board, y, top, soft=0.022):
        super().__init__(-5.0, None, None, False)
        self.board, self.y, self.top, self.soft = board, y, top, soft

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
            self.board.draw(c, res, t, empty=True)
            c.restore()
            c.drawRect(r, lin(0, y0, 0, H, [(0, 0, 0, 130), (0, 0, 0, 160), (0, 0, 0, 205)], [0.0, 0.3, 1.0]))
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
    look = dict(board="grime.png", bg=BG, grade=(1.0, 0.99, 0.96), grain=0.018, glow=0.12, vignette=0.5, curve=0.12,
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

    hold0 = math.ceil((dur - 0.6) * 30) / 30                     # the last 0.6 s hold the frame-0 key

    # ------------------------------------------------------------ word times
    t1_eighty, t1_peugeot, t1_name = W(1, "Eighty"), W(1, "Peugeot"), W(1, "name")
    t2_cars, t2_name = W(2, "cars"), W(2, "name")
    t3_decades, t3_official, t3_taxi = W(3, "decades"), W(3, "official"), W(3, "taxi")
    t4_peak, t4_twenty, t4_year = W(4, "peak"), W(4, "twenty-four"), W(4, "year")
    t5_licence, t5_foreign, t5_out, t5_barely = W(5, "Licence"), W(5, "foreign"), W(5, "out"), W(5, "barely")
    t6_eighties, t6_maruti, t6_arrived = W(6, "eighties"), W(6, "Maruti"), W(6, "arrived")
    t7_mid, t7_suvs, t7_cost = W(7, "mid-size"), W(7, "SUVs"), W(7, "cost")
    t8_last, t8_two, t8_sold = W(8, "last"), W(8, "two"), W(8, "sold")
    t9_may, t9_stopped, t9_buyers, t9_cash = W(9, "May"), W(9, "stopped"), W(9, "buyers"), W(9, "cash")
    t10_name, t10_peugeot, t10_dues, t10_workers, t10_lenders = W(10, "name"), W(10, "Peugeot"), W(10, "dues"), \
        W(10, "workers"), W(10, "lenders")
    t11_protected, t11_not, t11_moat = W(11, "protected"), W(11, "not"), W(11, "moat")
    t12_rivals, t12_product, t12_win, t12_own = W(12, "rivals"), W(12, "product"), W(12, "win"), W(12, "own")
    t13_so, t13_fail = W(13, "So"), W(13, "fail")

    # ============================================================ the world
    board = Board()
    film.items[film.items.index(film.board)] = board
    film.board = board

    def box(key, y0, y1, pad=80.0, hw=HW):
        cx, ry, _ = PANELS[key]
        return (cx - hw - pad, ry + y0, cx + hw + pad, ry + y1)

    add(Dressing("cap", XR + 900, R[0] + 2300, 420))
    add(Dressing("handle", XR - 700, R[0] + 4300, 520))
    add(Dressing("handle", XL + 1200, R[3] + 5900, 420))
    add(Dressing("handle", XR + 1100, R[1] + 5300, 480))
    add(Dressing("cap", XR - 1300, R[1] + 5200, 330))

    # ============================================================ A: the hook (frame 0, lines 1, 2 and 13)
    xa, ya, _ = PANELS["A"]
    npl = add(Nameplate("AMBASSADOR", xa, ya + 1080, 520, glints=(t1_name - 0.1, t2_name - 0.05)))
    q1 = wd("WHY DID", xa - HW, ya + 2050, 640, rgb=YELLOW_W, align="left")
    q2 = wd("IT FAIL?", xa - HW, ya + 2750, 640, rgb=YELLOW_W, align="left")
    wd("ITS NAME SOLD FOR", xa - HW, ya + 3260, 250, rgb=YELLOW_N, align="left", track=0.03)
    hero = wd(f"{F.RUPEE}{F.DEAL_CRORE}", xa - HW, ya + 4450, 1350, rgb=YELLOW_W, align="left",
              pulse=(t1_eighty - 0.03,))
    hb = hero.box(res)
    cr = wd("CRORE", hb[2] + 140, ya + 4450, 600, rgb=YELLOW_W, align="left", max_w=xa + HW - hb[2] - 140)
    wd(f"IN {F.DEAL_YEAR}", hb[2] + 150, ya + 3700, 260, rgb=YELLOW_N, align="left")
    wd("BUYER: PEUGEOT SA", xa - HW, ya + 4930, 260, rgb=YELLOW_N, align="left", t_in=t1_peugeot - 0.05, track=0.03,
       t_out=L(3) + 0.1)
    assert cr.box(res)[2] <= xa + HW + 5, ("CRORE too wide", cr.box(res))
    t_l2_out = L(3) + 0.1
    car_a, wh_a = car_paths("saloon", xa - HW + 40, ya + 5690, 1250)
    add(Stroke(None, t2_cars - 0.35, dur=0.3, rgb=YELLOW_W, w=34, kind="finger", path=car_a, t_out=t_l2_out, sound=False))
    for wp in wh_a:
        add(Stroke(None, t2_cars - 0.1, dur=0.15, rgb=YELLOW_W, w=30, kind="finger", path=wp, t_out=t_l2_out, sound=False))
    add(Stroke([(xa - HW - 20, ya + 5110), (xa - HW + 1330, ya + 5730)], t2_cars + 0.05, dur=0.14, rgb=RED, w=56,
               t_out=t_l2_out, gain=0.12))
    add(Stroke([(xa - HW - 20, ya + 5730), (xa - HW + 1330, ya + 5110)], t2_cars + 0.17, dur=0.14, rgb=RED, w=56,
               t_out=t_l2_out, sound=False))
    wd("BRAND +", xa - HW + 1550, ya + 5330, 280, rgb=YELLOW_N, align="left", t_in=t2_name - 0.1, t_out=t_l2_out)
    wd("TRADEMARKS ONLY", xa - HW + 1550, ya + 5700, 280, rgb=YELLOW_N, align="left", t_in=t2_name, t_out=t_l2_out,
       max_w=xa + HW - (xa - HW + 1550))
    nb = npl.box(res)
    add(Stroke(None, t2_name + 0.05, dur=0.35, rgb=RED, w=40, t_out=t_l2_out, gain=0.1,
               path=ellipse_path((nb[0] + nb[2]) / 2, (nb[1] + nb[3]) / 2, (nb[2] - nb[0]) / 2 + 260,
                                 (nb[3] - nb[1]) / 2 + 200)))
    assert q1.box(res)[1] > nb[3] + 250, "question hits the nameplate"

    # ============================================================ B / B2: official car and taxi (line 3)
    xb, yb, _ = PANELS["B"]
    wd("INDIA, FOR DECADES", xb - HW, yb + 1000, 300, rgb=WHITE_N, align="left", t_in=t3_decades - 0.1, track=0.03)
    add(Beacon(xb + 1000, yb + 2300, 620, lit=((t3_official - 0.05, L(4)),)))
    o1 = wd("OFFICIAL", xb - HW, yb + 4000, 760, rgb=WHITE_W, align="left", t_in=t3_official - 0.08)
    wd("CAR", xb - HW, yb + 4850, 760, rgb=WHITE_W, align="left", t_in=t3_official + 0.18)
    assert o1.box(res)[2] <= xb + HW + 5, ("OFFICIAL too wide", o1.box(res))
    xb2, yb2, _ = PANELS["B2"]
    add(RoofSign(xb2, yb2 + 2900, 2700, 1100, "TAXI", lit=((t3_taxi - 0.05, L(4) + 0.3),)))

    # ============================================================ C: the dot field (lines 4, 5, 8, 11)
    xc, yc, _ = PANELS["C"]
    cl = xc - CHW                                                           # the cluster's left edge
    t_c4_out = t8_last - 0.3
    wd(f"PEAK {F.MID} {F.PEAK_DECADE_TXT}", cl, yc + 850, 300, rgb=WHITE_N, align="left", t_in=t4_peak - 0.1,
       track=0.03, t_out=t5_licence - 0.1)                      # line 5 pushes in below it
    peak_n = wd(F.PEAK_TXT, cl, yc + 2000, 1100, rgb=WHITE_W, align="left", t_in=L(4) - 0.05, ph="?",
                t_land=t4_twenty - 0.03, t_out=t_c4_out)
    pnb = peak_n.box(res)
    wd("CARS", pnb[2] + 130, yc + 1500, 330, rgb=WHITE_N, align="left", t_in=t4_year - 0.1, t_out=t_c4_out)
    wd("A YEAR", pnb[2] + 130, yc + 2000, 330, rgb=WHITE_N, align="left", t_in=t4_year, t_out=t_c4_out,
       max_w=xc + CHW - pnb[2] - 130)
    dot_k = wd("1 DOT = 1 CAR", cl, yc + 2560, 260, rgb=WHITE_N, align="left", t_in=t4_twenty + 0.25, track=0.03,
                t_out=L(11) - 0.25)
    t_grime = t8_last - 0.1
    field = add(DotField(FIELD_X0, FIELD_Y0, FIELD_CELL, F.GRID_COLS, F.GRID_ROWS, F.SALES_FY14, t4_twenty - 0.05,
                         0.45, t_grime, max(0.5, t8_two - 0.05 - t_grime), WHITE_W, 7.4))
    fx0, fy0, fx1, fy1 = FIELD_X0 - 95, FIELD_Y0 - 95, FIELD_X0 + FIELD_W + 95, FIELD_Y0 + FIELD_H + 95
    add(Fence(fx0, fy0, fx1, fy1, t5_licence - 0.05, dur=0.7, t_break=L(8) - 0.2))
    plate = add(Plate(["LICENCE RAJ", "IMPORTS OF CARS AND", "TECHNOLOGY BLOCKED"], xc + 1130, fy0 - 1080, 2000,
                      (270, 165, 165), t5_foreign - 0.1, wire_y=fy0))
    pl = plate.box(res)
    db = dot_k.box(res)
    assert pl[3] < fy0 - 30 and pl[1] > yc + 2100 and pl[0] > db[2] + 100, ("plate does not fit above the fence", pl)
    assert pl[2] <= xc + CHW + 30, ("plate too wide", pl)
    bc = wd("BARELY CHANGED", cl, yc + 3200, 300, rgb=RED, style="grease", font="wipe", align="left",
            t_in=t5_barely - 0.05, t_out=L(6), max_w=pl[0] - 120 - cl)
    assert bc.box(res)[2] < pl[0] - 80, ("BARELY CHANGED hits the plate", bc.box(res), pl)
    # line 8: what was left
    t_c8_out = L(11) - 0.2
    wd(f"{F.FY14_TXT} {F.MID} {F.FY14_SPAN_TXT}", cl, yc + 850, 260, rgb=WHITE_N, align="left",
       t_in=t8_last - 0.05, track=0.02, t_out=t_c8_out)
    fy_n = wd(F.SALES_FY14_TXT, cl, yc + 2000, 1100, rgb=WHITE_W, align="left", t_in=t8_last, ph="?",
              t_land=t8_two - 0.03, t_out=t_c8_out)
    fnb = fy_n.box(res)
    wd("SOLD", fnb[2] + 130, yc + 1500, 330, rgb=WHITE_N, align="left", t_in=t8_sold - 0.1, t_out=t_c8_out)
    lt = wd("< 1/10 OF PEAK", fnb[2] + 130, yc + 2000, 300, rgb=RED, style="grease", font="wipe", align="left",
            t_in=t8_sold + 0.15, t_out=t_c8_out, max_w=xc + CHW - fnb[2] - 130)
    # line 11: the lesson, over the fenced field
    t11_in = L(11) - 0.15
    wd("LESSON", cl, yc + 750, 260, rgb=WHITE_N, align="left", t_in=t11_in, track=0.04)
    pm = wd("PROTECTED MARKET", cl, yc + 1450, 560, rgb=WHITE_W, align="left", t_in=t11_protected - 0.05,
            max_w=2 * CHW)
    chq = cap_h(res, "wipe", 680)
    nx0, nyb = cl + 30, yc + 2250
    for k_, fy in enumerate((0.66, 0.34)):                                 # a wiped not-equal sign
        add(Stroke([(nx0, nyb - chq * fy), (nx0 + 440, nyb - chq * fy)], t11_not - 0.1 + 0.04 * k_, dur=0.08,
                   rgb=WHITE_W, w=84, kind="finger", sound=False))
    add(Stroke([(nx0 + 340, nyb - chq * 1.02), (nx0 + 100, nyb + chq * 0.02)], t11_not, dur=0.08, rgb=WHITE_W, w=74,
               kind="finger", gain=0.06))
    mo = wd("MOAT", cl + 640, nyb, 680, rgb=WHITE_W, align="left", t_in=t11_moat - 0.06)
    mb = mo.box(res)
    assert mb[2] < pl[0] - 60 or mb[3] < pl[1] - 30, ("MOAT hits the plate", mb, pl)
    # the key line '1 DOT = 1 CAR' sits under both heroes: keep it clear of the lesson's not-equal sign
    assert db[1] > nyb + 40, ("1 DOT row hits the lesson row", db, nyb)

    # ============================================================ E: the rivals (lines 6, 7) and lesson 2 (line 12)
    xe, ye, _ = PANELS["E"]
    t_e_out = t12_win - 0.25                                                # the rivals stay until the lesson is wiped
    wd(F.MARUTI_DECADE_TXT, xe - HW, ye + 900, 320, rgb=YELLOW_N, align="left", t_in=t6_eighties - 0.05,
       t_out=L(12) - 0.25)                                                    # clears the line-12 heading
    road_y = ye + 2350
    add(Stroke([(xe - HW + 1650, road_y + 60), (xe - HW - 500, road_y + 60)], t6_eighties, dur=0.4, rgb=YELLOW_N, w=26,
               kind="finger", t_out=t_e_out, sound=False))
    hatch, wh_h = car_paths("hatch", xe - HW + 100, road_y, 1500)
    t_drive = L(6) - 0.1                                                    # it drives in from the right
    add(Stroke(None, t_drive, dur=0.35, rgb=YELLOW_W, w=40, kind="finger", path=hatch, t_out=t_e_out,
               dx=(2600, t_drive, t6_maruti + 0.1 - t_drive)))
    for wp in wh_h:
        add(Stroke(None, t_drive + 0.2, dur=0.15, rgb=YELLOW_W, w=36, kind="finger", path=wp, t_out=t_e_out,
                   sound=False, dx=(2600, t_drive, t6_maruti + 0.1 - t_drive)))
    mn = wd(F.MARUTI_NAME_TXT, xe - HW + 1750, road_y - 330, 420, rgb=YELLOW_W, align="left", t_in=t6_maruti + 0.1,
            t_out=t_e_out, max_w=xe + HW - (xe - HW + 1750))
    wd("ARRIVES", xe - HW + 1750, road_y + 40, 300, rgb=YELLOW_N, align="left", t_in=t6_arrived - 0.05,
       t_out=t_e_out)
    road2 = ye + 3700
    sedan, wh_s = car_paths("sedan", xe - HW + 100, road2, 1650)
    add(Stroke(None, t7_mid - 0.15, dur=0.3, rgb=YELLOW_W, w=38, kind="finger", path=sedan, t_out=t_e_out,
               dx=(1400, t7_mid - 0.15, 0.55)))
    for wp in wh_s:
        add(Stroke(None, t7_mid + 0.05, dur=0.15, rgb=YELLOW_W, w=34, kind="finger", path=wp, t_out=t_e_out,
                   sound=False, dx=(1400, t7_mid - 0.15, 0.55)))
    wd("MID-SIZE", xe - HW + 1900, road2 - 380, 340, rgb=YELLOW_W, align="left", t_in=t7_mid, t_out=t_e_out)
    wd("CARS", xe - HW + 1900, road2 - 10, 340, rgb=YELLOW_W, align="left", t_in=t7_mid + 0.12, t_out=t_e_out)
    road3 = ye + 5000
    suv, wh_u = car_paths("suv", xe - HW + 100, road3, 1600)
    add(Stroke(None, t7_suvs - 0.15, dur=0.3, rgb=YELLOW_W, w=38, kind="finger", path=suv, t_out=t_e_out,
               dx=(1400, t7_suvs - 0.15, 0.55)))
    for wp in wh_u:
        add(Stroke(None, t7_suvs + 0.05, dur=0.15, rgb=YELLOW_W, w=34, kind="finger", path=wp, t_out=t_e_out,
                   sound=False, dx=(1400, t7_suvs - 0.15, 0.55)))
    wd("SUVs", xe - HW + 1900, road3 - 200, 440, rgb=YELLOW_W, align="left", t_in=t7_suvs, t_out=t_e_out)
    hc = wd("HIGH COST TO MAKE", xe - HW, ye + 5750, 360, rgb=RED, style="grease", font="wipe", align="left",
            t_in=t7_cost - 0.08, t_out=t_e_out)
    assert hc.box(res)[2] <= xe + HW + 5, ("cost note too wide", hc.box(res))
    # line 12
    wd("WHEN RIVALS ARRIVE", xe - HW, ye + 1300, 330, rgb=YELLOW_N, align="left", t_in=t12_rivals - 0.1, track=0.02,
       max_w=2 * HW)
    w1 = wd("WIN ON", xe - HW, ye + 2700, 900, rgb=YELLOW_W, align="left", t_in=t12_win - 0.08)
    w2 = wd("MERIT", xe - HW, ye + 3800, 900, rgb=YELLOW_W, align="left", t_in=t12_win + 0.12)
    assert w1.box(res)[2] <= xe + HW + 5 and w2.box(res)[2] <= xe + HW + 5
    add(Stroke([(xe - HW, ye + 4050), (xe - HW + w2.width(res) + 60, ye + 4020)], t12_own - 0.05, dur=0.25, rgb=RED,
               w=48, gain=0.1))
    wd("EDUCATION ONLY " + F.MID + " NOT FINANCIAL ADVICE", xe - HW, ye + 4550, 190, rgb=YELLOW_N, align="left",
       t_in=t12_win + 0.3, max_w=2 * HW)

    # ============================================================ H: the plant stopped (line 9)
    xh, yh, _ = PANELS["H"]
    wd(f"MAY {F.SUSPENDED.year}", xh - HW, yh + 950, 300, rgb=WHITE_N, align="left", t_in=t9_may - 0.08, track=0.03)
    wd("PLANT STOPPED", xh - HW, yh + 1650, 560, rgb=WHITE_W, align="left", t_in=t9_stopped - 0.1, max_w=2 * HW)
    paper = add(Paper(xh, yh + 3150, 3300, 1950, [("SUSPENSION OF WORK", 230, True), (F.PLANT_TXT, 200, False),
                                                  (f"W.E.F. {F.SUSPENDED_TXT}", 200, False)],
                      t9_may - 0.15, rot=-2.0, rows=2, label="RECREATION"))
    add(Wiper(xh - 1900, yh + 2200, xh + 1500, yh + 2050))
    wd("LACK OF DEMAND", xh - HW, yh + 4750, 320, rgb=WHITE_W, align="left", t_in=t9_buyers - 0.08)
    wd("SHORTAGE OF FUNDS", xh - HW, yh + 5250, 320, rgb=WHITE_W, align="left", t_in=t9_cash - 0.1, max_w=2 * HW)
    wd("THE COMPANY'S WORDS", xh - HW, yh + 5650, 190, rgb=WHITE_N, align="left", t_in=t9_cash + 0.2, track=0.03)

    # ============================================================ I: the name sold (line 10)
    xi, yi, _ = PANELS["I"]
    letters = "AMBASSADOR"
    offs = [t10_name - 0.05 + k * max(0.05, (t10_peugeot - t10_name) / len(letters)) for k in range(len(letters))]
    np2 = add(Nameplate(letters, xi, yi + 1080, 520, off=offs))
    nb2 = np2.box(res)
    tag = add(Tag(["SOLD TO PEUGEOT SA", f"AGREEMENT {F.DEAL_DATE_TXT}"], xi - HW + 100, yi + 1500, 240,
                  t10_peugeot - 0.05, tie=(nb2[0] + 300, nb2[3] - 150), sizes=(250, 215), rot=1.5))
    tb = tag.box(res)
    assert tb[2] <= xi + HW + 120, ("tag too wide", tb)
    i_hero = wd(f"{F.RUPEE}{F.DEAL_CRORE}", xi - HW, yi + 3900, 1150, rgb=YELLOW_W, align="left", t_in=t10_peugeot + 0.15)
    ihb = i_hero.box(res)
    wd("CRORE", ihb[2] + 120, yi + 3900, 560, rgb=YELLOW_W, align="left", t_in=t10_peugeot + 0.25,
       max_w=xi + HW - ihb[2] - 120)
    wd("TO CLEAR DUES TO", xi - HW, yi + 4650, 280, rgb=YELLOW_N, align="left", t_in=t10_dues - 0.1, track=0.02)
    wd("WORKERS", xi - HW, yi + 5300, 420, rgb=YELLOW_W, align="left", t_in=t10_workers - 0.08)
    wk = wd("+ LENDERS", xi - HW + 1850, yi + 5300, 420, rgb=YELLOW_W, align="left", t_in=t10_lenders - 0.08,
            max_w=xi + HW - (xi - HW + 1850))
    assert ihb[1] > tb[3] + 150, ("hero hits the tag", ihb, tb)

    # ============================================================ camera
    bA = box("A", 560, 5900)
    bB = box("B", 600, 5100)
    bB2 = box("B2", 1300, 4500)
    bC = box("C", 450, 6200, hw=CHW)
    bC5 = (xc - CHW - 80, yc + 2250, xc + CHW + 80, fy0 + 1900)
    bE = box("E", 450, 6000)
    bE12 = box("E", 700, 4800)
    bH = box("H", 500, 5800)
    bI = box("I", 600, 5650)
    b13 = (-5000.0, 300.0, 5000.0, R[1] + 6300)
    z0 = frame(0.0, *bA, rot=-0.1, strength=0.16)
    frame(t1_eighty + 0.1, *bA, rot=-0.07, k=1.012, strength=0.18, light=(xa, ya + 3600))
    frame(t1_name + 0.15, *bA, rot=-0.05, k=1.02, strength=0.2, light=(xa, ya + 2500))
    frame(t2_name + 0.2, *bA, rot=-0.04, k=1.025, strength=0.2, light=(xa, ya + 3500))
    frame(E(2) + 0.12, *bA, rot=-0.035, k=1.028, strength=0.2, light=(xa, ya + 3500))
    frame(L(3) + 0.45, *bB, rot=0.08, strength=0.2, light=(xb, yb + 3000))
    frame(t3_taxi - 0.25, *bB, rot=0.06, k=1.03, strength=0.2, light=(xb, yb + 3200))
    frame(t3_taxi + 0.35, *bB2, rot=-0.05, strength=0.2, light=(xb2, yb2 + 2900))
    frame(E(3) + 0.05, *bB2, rot=-0.04, k=1.02, strength=0.2, light=(xb2, yb2 + 2900))
    frame(L(4) + 0.3, *bC, rot=0.06, strength=0.18, light=(xc, yc + 3500))
    frame(E(4) + 0.1, *bC, rot=0.05, k=1.02, strength=0.18, light=(xc, yc + 3500))
    frame(t5_foreign + 0.25, *bC5, rot=-0.05, strength=0.2, light=(xc + 300, fy0 - 400))
    frame(E(5) + 0.05, *bC5, rot=-0.04, k=1.02, strength=0.2, light=(xc + 300, fy0 - 400))
    frame(L(6) + 0.3, *bE, rot=0.06, strength=0.2, light=(xe, ye + 2500))
    frame(E(6) + 0.05, *bE, rot=0.05, k=1.015, strength=0.2, light=(xe, ye + 2800))
    frame(t7_suvs + 0.2, *bE, rot=0.04, k=1.03, strength=0.2, light=(xe, ye + 4200))
    frame(E(7) + 0.05, *bE, rot=0.03, k=1.035, strength=0.2, light=(xe, ye + 4500))
    frame(L(8) + 0.3, *bC, rot=-0.06, strength=0.18, light=(xc, yc + 3800))
    frame(E(8) + 0.05, *bC, rot=-0.05, k=1.02, strength=0.18, light=(xc, yc + 4800))
    frame(L(9) + 0.3, *bH, rot=0.07, strength=0.2, light=(xh, yh + 3100))
    frame(E(9) + 0.05, *bH, rot=0.05, k=1.02, strength=0.2, light=(xh, yh + 4300))
    frame(L(10) + 0.3, *bI, rot=-0.06, strength=0.2, light=(xi, yi + 2200))
    frame(E(10) + 0.05, *bI, rot=-0.04, k=1.02, strength=0.2, light=(xi, yi + 4300))
    frame(L(11) + 0.3, *bC, rot=0.06, strength=0.18, light=(xc, yc + 2500))
    frame(E(11) + 0.05, *bC, rot=0.05, k=1.02, strength=0.18, light=(xc, yc + 2500))
    frame(L(12) + 0.3, *bE12, rot=-0.05, strength=0.2, light=(xe, ye + 2700))
    frame(E(12) + 0.1, *bE12, rot=-0.04, k=1.02, strength=0.2, light=(xe, ye + 2700))
    t_wide = L(13) + 0.25
    frame(t_wide, *b13, rot=0.05, strength=0.12, light=(0, R[1] + 3000), radius=0.8 * FH / 0.3)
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

    add(Band(board, 0.655, False))
    add(Band(board, 0.061, True, soft=0.014))
    add(Disclaimer([F.SOURCES_TXT, F.DISCLAIMER_TXT]))

    film.cue("impact", t1_eighty + 0.02, 0.12)
    film.cue("boom", t4_twenty + 0.02, 0.1)
    film.cue("riser", t8_last - 0.5, 0.06, dur=0.6)
    film.cue("impact", t8_two + 0.02, 0.12)
    film.cue("drop", t9_stopped + 0.05, 0.08)
    film.cue("shimmer", t10_peugeot + 0.2, 0.07)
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
    # every cue (the items' own and the scene's): kept soft on a line's first word, so its consonant cuts through, and
    # the small texture sounds (wipes, pencil, ticks, clicks) kept under any spoken word (heard words: audio/words.json;
    # a wipe on 'what' and on 'a year' made Whisper hear 'but' and 'the year' in the first mix)
    import json as _json
    spans = []
    wj = doc.dir / "audio" / "words.json"
    if wj.exists():
        for ln in _json.loads(wj.read_text()).get("lines", {}).values():
            spans += [tuple(w_) for w_ in ln]
    cues = film.all_cues()
    film.auto_cues = False
    film.sfx = []
    for x in cues:
        g = x["gain"]
        if x["type"] in ("slide", "tick", "pencil"):
            g = min(g, 0.1)
        if x["type"] != "whoosh" and any(-0.15 <= x["t"] - s0 <= 0.3 for s0 in starts if s0 > 0.5):
            g = min(g, 0.05)
        if x["type"] in ("slide", "tick", "pencil", "click", "shimmer") and \
                any(a_ - 0.05 <= x["t"] <= b_ for a_, b_ in spans):
            g = min(g, 0.035)
        film.sfx.append(dict(x, gain=round(g, 3)))
    film._z0 = z0
    film._hits = dict(t0=0.0, l1=E(1) - 0.1, l2=E(2), l3a=t3_taxi - 0.3, l3=E(3), l4=E(4), l5=E(5), l6=E(6),
                      l7=E(7) + 0.05, l8=E(8) + 0.1, l9=E(9) + 0.05, l10=E(10) + 0.1, l11=E(11) + 0.1,
                      l12=E(12) + 0.1, wide=t_wide + 0.1, end=dur - 0.2)
    film._timing_report = T.report()
    return film
