"""132: WHY DID NEW COKE FAIL? COCA-COLA GAVE UP AFTER 79 DAYS.  Vertical Short (1080x1920) on this film's own
world, THE BOTTLING LINE AT NIGHT (make_board.py textures), seen side-on: the dark back wall of the bottling hall,
stainless conveyors and pipes, and backlit inspection panels (cool white light boxes) with plain glass bottles of
dark cola standing in front of them, glowing amber against the light. No label and no logo on any bottle: the only
code is the crown cap, RED for the original formula, SILVER-BLUE for the new one.

  THE IDEA    the 79 days are 79 bottles, one per day, on four short conveyor tiers in front of the first light panel
              (frame 0). The story then runs down the left column and back up the right one: the share lead as 15
              bottles whose fill levels sink (a schematic), the taste test (two clear sample cups, A and B, the new one
              stamped PREFERRED), the formula valves (the red ORIGINAL wheel turns shut, the blue NEW one opens), the
              hotline at true scale (two boards of crown caps, 40 against 150: 1 cap = 10 calls) beside a 1985 wall
              phone whose lamp flashes, the red-capped bottles sliding back onto the line on July 11, a bank of phones
              for the 31,600 calls, the twist (one red-capped bottle and the company's own words), the lesson (one
              sample cup against a whole crate) and a quality-control tag.
  THE TYPE    Russo One (figures), Teko SemiBold / Bold (headings, tags, stamps), Mohave Bold / SemiBold (labels,
              notes), Share Tech Mono (valve tags and plates). Cream = type; amber (backlit cola) = the figures; red =
              the original formula and the alarm; blue = the new formula. Every figure from facts.py; a placeholder
              until the word is spoken, then the figure lands whole.
  Layout (x: XL / XR columns, y: tops of the rows, y down):
      XL  A hook (0)            | J QC tag (0)          11
      XL  B share lead (R1)  2  | I the lesson (R1)     10
      XL  C taste test (R2) 3,4 | H the twist (R2)      9
      XL  D valves (R3)      5  | G 31,600 calls (R3)   8
      XL  E hotline (R4)     6  | F back on Jul 11 (R4) 7
Camera: A -> B -> C -> D -> E -> F -> G -> H -> I -> J -> wide over the top rows -> A = the frame-0 key; the last
0.6 s hold it frame by frame (the handheld wobble cancelled). World units are 4K px at zoom 1; a vertical frame at
zoom z shows 3840/z x 6827/z. Resting frames keep lettering between 8 % and 64 % of the height and 6 % and 86.5 % of
the width; Band redraws the hall wall below 65.5 % and a dark fade above 6.1 % (captions, the fixed lines, the icons).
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
BG = (6, 9, 14)
DIM = (2, 3, 6)
CREAM = (246, 240, 228)
CREAM_L = (255, 252, 244)
AMBER = (255, 176, 58)
AMBER_L = (255, 222, 150)
RED = (232, 44, 46)
RED_L = (255, 128, 116)
BLUE = (92, 170, 240)
BLUE_L = (176, 216, 255)
MUTE = (168, 178, 192)
INK = (34, 30, 26)
INK_M = (110, 104, 94)
INK_RED = (184, 28, 30)
INK_GREEN = (30, 120, 60)
STEEL = (164, 174, 186)
STEEL_HI = (236, 242, 250)
STEEL_LO = (52, 58, 68)
PANEL_C = (226, 238, 252)
PANEL_E = (150, 172, 198)
COLA_EDGE = (34, 11, 4)
COLA_MID = (98, 36, 10)
COLA_HI = (176, 82, 24)
CAP_RED = (214, 34, 38)
CAP_NEW = (150, 176, 206)
MANILA = (226, 204, 156)
WOOD = (168, 122, 72)

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.08, 0.64        # a framed box sits between 8 % and 64 % of the height
LEFT_F, RIGHT_F = 0.06, 0.865    # ... and between 6 % and 86.5 % of the width

# ------------------------------------------------------------------ geography (world px, y down)
XL, XR = -2300.0, 2300.0
RP = 6300.0                                            # row pitch
R0, R1, R2, R3, R4 = 0.0, RP, 2 * RP, 3 * RP, 4 * RP
HW = 1700.0                                            # half width of a cluster


# ------------------------------------------------------------------ helpers (as in films 120-131)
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


def loop_sin(t, dur, cycles, ph=0.0):
    """A sine that runs a whole number of cycles over the film (so the last frame matches the first)."""
    return math.sin(2 * math.pi * cycles * t / dur + ph)


def add_glow(c, x, y, r, rgb, a):
    """Additive pool of light."""
    if a <= 0.005:
        return
    p = rad(x, y, r, [(rgb[0], rgb[1], rgb[2], int(255 * min(1.0, a))), (rgb[0], rgb[1], rgb[2], int(90 * min(1.0, a))),
                      (rgb[0], rgb[1], rgb[2], 0)], [0.0, 0.4, 1.0])
    p.setBlendMode(skia.BlendMode.kScreen)
    c.drawCircle(x, y, r, p)


def a_mul(p, a):
    p.setAlphaf(max(0.0, min(1.0, a)))
    return p


# ------------------------------------------------------------------ drawing: bottles, caps, cups, steel
def bottle_path(x, yb, w, h):
    """A plain longneck soda bottle seen side-on (no label, not any brand's shape). Returns (path, y_shoulder,
    y_neck, y_top): yb = bottom, h = height to the top of the glass lip."""
    r = 0.14 * w
    hw, nw, lw = w / 2, 0.19 * w, 0.23 * w
    ys = yb - 0.56 * h                      # top of the straight body
    yn = ys - 0.20 * h                      # bottom of the neck
    yl = yb - 0.955 * h                     # lip
    yt = yb - h
    p = skia.Path()
    p.moveTo(x - hw, yb - r)
    p.lineTo(x - hw, ys)
    p.cubicTo(x - hw, ys - 0.11 * h, x - nw, yn + 0.07 * h, x - nw, yn)
    p.lineTo(x - nw, yl)
    p.lineTo(x - lw, yl - 0.01 * h)
    p.lineTo(x - lw, yt)
    p.lineTo(x + lw, yt)
    p.lineTo(x + lw, yl - 0.01 * h)
    p.lineTo(x + nw, yl)
    p.lineTo(x + nw, yn)
    p.cubicTo(x + nw, yn + 0.07 * h, x + hw, ys - 0.11 * h, x + hw, ys)
    p.lineTo(x + hw, yb - r)
    p.quadTo(x + hw, yb, x + hw - r, yb)
    p.lineTo(x - hw + r, yb)
    p.quadTo(x - hw, yb, x - hw, yb - r)
    p.close()
    return p, ys, yn, yt


def draw_cap(c, x, ytop, w, rgb, a=1.0):
    """A crown cap on a bottle, side-on: a short metal band with a crimped (zig-zag) lower edge."""
    cw, chh = 0.56 * w, 0.075 * w * 3.2 * 0.62
    x0, x1 = x - cw / 2, x + cw / 2
    p = skia.Path()
    p.moveTo(x0, ytop)
    p.lineTo(x1, ytop)
    n = 7
    for k in range(n + 1):
        xx = x1 - (x1 - x0) * k / n
        p.lineTo(xx, ytop + chh * (1.0 if k % 2 == 0 else 0.72))
    p.close()
    hi, lo = shade(rgb, 1.45), shade(rgb, 0.5)
    c.drawPath(p, lin(x0, 0, x1, 0, [(*lo, int(255 * a)), (*hi, int(255 * a)), (*rgb, int(255 * a)), (*lo, int(255 * a))],
                      [0.0, 0.3, 0.62, 1.0]))
    c.drawRect(skia.Rect.MakeLTRB(x0, ytop, x1, ytop + chh * 0.18), paint(shade(rgb, 1.6), 0.6 * a))


def draw_bottle(c, x, yb, w, fill=0.8, cap=CAP_RED, a=1.0, lit=1.0, h=None):
    """A bottle of dark cola in front of a light (lit=1: the liquid glows amber; lit=0: a dark silhouette).
    fill = share of the body + neck height filled (0..1)."""
    if a <= 0.01:
        return
    h = h or 3.25 * w
    path, ys, yn, yt = bottle_path(x, yb, w, h)
    hw = w / 2
    c.save()
    c.clipPath(path, skia.ClipOp.kIntersect, True)
    # empty glass: pale and cool against the light
    c.drawRect(skia.Rect.MakeLTRB(x - hw, yt, x + hw, yb), lin(x - hw, 0, x + hw, 0,
               [(90, 104, 120, int(255 * a)), (196, 210, 224, int(150 * a * lit + 60 * a)), (120, 134, 150, int(200 * a))],
               [0.0, 0.45, 1.0]))
    yf = yb - fill * (yb - (yt + 0.12 * h))
    hi = mix(COLA_MID, COLA_HI, lit)
    c.drawRect(skia.Rect.MakeLTRB(x - hw, yf, x + hw, yb), lin(x - hw, 0, x + hw, 0,
               [(*COLA_EDGE, int(255 * a)), (*COLA_MID, int(255 * a)), (*hi, int(255 * a)), (*COLA_MID, int(255 * a)),
                (*COLA_EDGE, int(255 * a))], [0.0, 0.2, 0.42, 0.75, 1.0]))
    c.drawRect(skia.Rect.MakeLTRB(x - hw, yf - 0.012 * h, x + hw, yf + 0.006 * h), paint((196, 150, 104), 0.75 * a))
    # glass highlights
    c.drawRect(skia.Rect.MakeLTRB(x - 0.30 * w, ys + 0.02 * h, x - 0.22 * w, yb - 0.07 * h), paint((255, 255, 255), 0.32 * a, blur=0.02 * w))
    c.drawRect(skia.Rect.MakeLTRB(x + 0.30 * w, ys + 0.05 * h, x + 0.34 * w, yb - 0.1 * h), paint((255, 255, 255), 0.12 * a))
    c.restore()
    c.drawPath(path, paint((10, 12, 16), 0.7 * a, stroke=0.035 * w))
    draw_cap(c, x, yt - 0.075 * w * 3.2 * 0.62 + 0.02 * h, w, cap, a)


def cap_sprite(res, rgb, key):
    """A crown cap seen face-on (21 crimps, a domed face), drawn once into an image and reused."""
    k = f"capsprite_{key}"
    if k not in res.imgs:
        n = 160
        surf = skia.Surface.MakeRaster(skia.ImageInfo.Make(n, n, skia.ColorType.kRGBA_8888_ColorType, skia.AlphaType.kPremul_AlphaType))
        with surf as c:
            c.clear(skia.Color(0, 0, 0, 0))
            cx = cy = n / 2
            r0, r1 = n * 0.47, n * 0.41
            p = skia.Path()
            for i in range(42):
                ang = math.pi * 2 * i / 42
                r = r0 if i % 2 == 0 else r1
                (p.moveTo if i == 0 else p.lineTo)(cx + r * math.cos(ang), cy + r * math.sin(ang))
            p.close()
            c.drawPath(p, paint((0, 0, 0), 0.55, blur=4))
            c.drawPath(p, rad(cx - n * 0.12, cy - n * 0.14, n * 0.6, [shade(rgb, 1.7), rgb, shade(rgb, 0.55)], [0.0, 0.45, 1.0]))
            c.drawCircle(cx, cy, n * 0.33, rad(cx - n * 0.1, cy - n * 0.12, n * 0.42, [shade(rgb, 1.55), shade(rgb, 0.95), shade(rgb, 0.7)]))
            c.drawCircle(cx, cy, n * 0.33, paint(shade(rgb, 0.45), 0.6, stroke=2.5))
            c.drawCircle(cx - n * 0.12, cy - n * 0.13, n * 0.07, paint((255, 255, 255), 0.35, blur=3))
        res.imgs[k] = surf.makeImageSnapshot().withDefaultMipmaps()
    return res.imgs[k]


def steel_rect(c, res, x0, y0, x1, y1, a=1.0, vertical=False, tint=1.0):
    """Brushed stainless: a cylindrical shading gradient across the short side, the brushed texture over it."""
    if vertical:
        p = lin(x0, 0, x1, 0, [(*STEEL_LO, int(255 * a)), (*shade(STEEL, tint), int(255 * a)), (*STEEL_HI, int(255 * a)),
                               (*shade(STEEL, 0.85 * tint), int(255 * a)), (*STEEL_LO, int(255 * a))], [0.0, 0.25, 0.42, 0.7, 1.0])
    else:
        p = lin(0, y0, 0, y1, [(*STEEL_LO, int(255 * a)), (*STEEL_HI, int(255 * a)), (*shade(STEEL, tint), int(255 * a)),
                               (*shade(STEEL, 0.7 * tint), int(255 * a)), (*STEEL_LO, int(255 * a))], [0.0, 0.18, 0.4, 0.75, 1.0])
    r = skia.Rect.MakeLTRB(x0, y0, x1, y1)
    c.drawRect(r, p)
    bp = skia.Paint(AntiAlias=True)
    bp.setAlphaf(0.22 * a)
    bp.setBlendMode(skia.BlendMode.kMultiply)
    c.save(); c.clipRect(r)
    tile_rect(c, tex(res, "brushed", 512), r, BOARD.BRUSH_W, x0 * 0.31, y0 * 0.17, bp)
    c.restore()


def cup_path(x, yb, w, h):
    """A clear plastic sample cup side-on: a tapered tumbler (top w, bottom 0.74 w)."""
    p = skia.Path()
    p.moveTo(x - w / 2, yb - h)
    p.lineTo(x + w / 2, yb - h)
    p.lineTo(x + 0.37 * w, yb)
    p.lineTo(x - 0.37 * w, yb)
    p.close()
    return p


def draw_cup(c, res, x, yb, w, h, fill=0.62, a=1.0, letter=None, lit=1.0):
    if a <= 0.01:
        return
    p = cup_path(x, yb, w, h)
    c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True)
    c.drawRect(skia.Rect.MakeLTRB(x - w, yb - h, x + w, yb), paint((210, 222, 236), 0.22 * a))
    yf = yb - fill * h
    hi = mix(COLA_MID, COLA_HI, lit)
    c.drawRect(skia.Rect.MakeLTRB(x - w, yf, x + w, yb), lin(x - w / 2, 0, x + w / 2, 0,
               [(*COLA_EDGE, int(255 * a)), (*COLA_MID, int(255 * a)), (*hi, int(255 * a)), (*COLA_MID, int(255 * a)),
                (*COLA_EDGE, int(255 * a))], [0.0, 0.22, 0.45, 0.78, 1.0]))
    c.drawRect(skia.Rect.MakeLTRB(x - w, yf - 0.025 * h, x + w, yf + 0.01 * h), paint((206, 160, 110), 0.8 * a))
    c.drawRect(skia.Rect.MakeLTRB(x - 0.34 * w, yb - 0.95 * h, x - 0.27 * w, yb - 0.08 * h), paint((255, 255, 255), 0.3 * a, blur=0.02 * w))
    c.restore()
    c.drawPath(p, paint((230, 240, 250), 0.55 * a, stroke=0.018 * w))
    c.drawRect(skia.Rect.MakeLTRB(x - w / 2 - 0.02 * w, yb - h - 0.02 * w, x + w / 2 + 0.02 * w, yb - h + 0.03 * w), paint((236, 244, 252), 0.7 * a))
    if letter:
        s = 0.42 * w
        dtext(c, res, letter, x + 0.03 * w, yb - 0.30 * h, s, "headb", paint((16, 16, 20), 0.88 * a), 0.0, "center")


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

    def appear(self, t, dur=0.3):
        return 1.0 if self.t_in <= 0 else min(1.0, max(0.0, (t - self.t_in) / dur))


class Label(It):
    """Type. Light styles on the dark wall ('cream', 'amber', 'red', 'blue', 'mute': a dark halo, a little glow) or
    ink on paper / tag ('ink', 'inkred', 'inkmute'). Rises in at t_in. A figure may wait in a placeholder (a dashed
    box with three dots) from t_in until t_land, when it lands whole with a small pop and a flash; it never shows
    any other number."""
    z = 70
    RGB = {"cream": CREAM, "amber": AMBER, "red": RED_L, "blue": BLUE, "mute": MUTE,
           "ink": INK, "inkred": INK_RED, "inkmute": INK_M, "inkgreen": INK_GREEN}
    LIGHT = {"cream": CREAM_L, "amber": AMBER_L, "red": (255, 210, 200), "blue": BLUE_L, "mute": (214, 222, 232)}

    def __init__(self, text, x, y, size, font="noteb", style="cream", rgb=None, t_in=-5.0, align="center", track=0.02,
                 t_land=None, max_w=None, sound=None, t_out=None, rise=True, glow=None):
        super().__init__(t_in, t_out, None, True)
        self.text, self.x, self.y, self.size, self.font, self.style = text, x, y, size, font, style
        self.rgb = rgb or self.RGB[style]
        self.align, self.track, self.t_land, self.max_w, self.sound, self.rise = align, track, t_land, max_w, sound, rise
        self.glow = glow
        self.shine = None                                   # a time: a bright glint sweeps across the type

    def sz(self, res):
        if self.max_w:
            return min(self.size, self.max_w / max(1e-6, tw(res, self.text, 1000, self.font, self.track)) * 1000)
        return self.size

    def width(self, res):
        return tw(res, self.text, self.sz(res), self.font, self.track)

    def box(self, res):
        s = self.sz(res)
        w = tw(res, self.text, s, self.font, self.track)
        x0 = self.x - (w / 2 if self.align == "center" else w if self.align == "right" else 0)
        desc = 0.22 if any(ch in self.text for ch in "gjpqy,()") else 0.04
        return x0, self.y - cap_h(res, self.font, s) * (1.1 if any(ch in self.text for ch in "$?\u201c\"'") else 1.0), x0 + w, self.y + s * desc

    def bounds(self, res):
        x0, y0, x1, y1 = self.box(res)
        return skia.Rect.MakeLTRB(x0 - 900, y0 - 900, x1 + 900, y1 + 1200)

    def cues(self):
        out = []
        if self.t_land is not None and self.t_land > 0:
            out.append((self.sound or "pop", self.t_land, 0.2, {}))
        elif self.sound and self.t_in > 0:
            out.append((self.sound, self.t_in, 0.1, {}))
        return out

    def light(self):
        return self.style in self.LIGHT

    def ink(self, c, res, x, y, s, a):
        st, f, tr, al = self.style, self.font, self.track, self.align
        if self.light():
            dtext(c, res, self.text, x, y, s, f, paint((0, 0, 0), 0.85 * a, blur=s * 0.16), tr, al)
            g = self.glow if self.glow is not None else (0.35 if st in ("amber", "red", "blue") else 0.0)
            if g > 0:
                dtext(c, res, self.text, x, y, s, f, paint(self.rgb, g * a, blur=s * 0.1), tr, al)
            ch = cap_h(res, f, s)
            p = lin(0, y - ch, 0, y, [self.LIGHT[st], self.rgb, self.rgb], [0.0, 0.55, 1.0])
            p.setAlphaf(a)
            dtext(c, res, self.text, x, y, s, f, p, tr, al)
        else:
            dtext(c, res, self.text, x, y, s, f, paint(self.rgb, 0.16 * a, blur=s * 0.012), tr, al)
            dtext(c, res, self.text, x, y, s, f, paint(self.rgb, 0.96 * a), tr, al)

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        s = self.sz(res)
        dy = 0.0
        if self.t_in > 0 and self.t_land is None:
            u = (t - self.t_in) / 0.3
            if u < 0:
                return
            if u < 1:
                a *= max(0.0, u)
                if self.rise:
                    dy = 0.08 * s * (1 - ease_out_cubic(max(0.0, u)))
        c.save()
        if self.t_land is not None and t < self.t_land:
            x0, y0, x1, y1 = self.box(res)
            if self.t_in > 0:
                a *= min(1.0, max(0.0, (t - self.t_in) / 0.3))
            if a > 0.01:
                ch = y1 - y0
                mrgb = (190, 196, 206) if self.light() else (140, 132, 120)
                p = paint(mrgb, 0.7 * a, stroke=max(8.0, s * 0.025))
                p.setPathEffect(skia.DashPathEffect.Make([s * 0.12, s * 0.08], 0))
                c.drawRRect(rrect(x0, y0 - ch * 0.08, x1, y1 + ch * 0.04, s * 0.1), p)
                cy = (y0 + y1) / 2
                for k in (-1, 0, 1):
                    c.drawCircle((x0 + x1) / 2 + k * s * 0.22, cy, s * 0.045, paint(mrgb, 0.85 * a))
            c.restore()
            return
        sc, flash = 1.0, 0.0
        if self.t_land is not None and t < self.t_land + 0.25:
            u = (t - self.t_land) / 0.25
            sc = 1.12 - 0.12 * ease_out_cubic(u)
            flash = 1 - u
        if sc != 1.0:
            x0, y0, x1, y1 = self.box(res)
            cx_, cy_ = (x0 + x1) / 2, (y0 + y1) / 2
            c.translate(cx_, cy_); c.scale(sc, sc); c.translate(-cx_, -cy_)
        y = self.y + dy
        self.ink(c, res, self.x, y, s, a)
        if self.shine is not None and self.shine <= t < self.shine + 0.7:
            u = (t - self.shine) / 0.7
            x0, y0, x1, y1 = self.box(res)
            xs = x0 - 600 + (x1 - x0 + 1200) * ease_in_out(u)
            sp = lin(xs - 420, y0, xs + 420, y1, [(255, 250, 230, 0), (255, 252, 240, int(230 * a)), (255, 250, 230, 0)])
            dtext(c, res, self.text, self.x, y, s, self.font, sp, self.track, self.align)
        if flash > 0:
            fr = (255, 255, 255) if self.light() else self.rgb
            dtext(c, res, self.text, self.x, y, s, self.font, paint(fr, 0.4 * flash * a, blur=s * 0.08), self.track, self.align)
        c.restore()


# ------------------------------------------------------------------ the hall
class Hall(Board):
    """The ground: the hall's back wall (dark painted concrete, tiled), a faint cool light falling from high windows
    (left to right, very soft) and the floor line far below."""
    z = -100

    def __init__(self):
        super().__init__("hall.png", BOARD.HALL_W)

    def draw(self, c, res, t):
        v = res.view
        c.drawRect(v, paint(BG, 1.0))
        p = skia.Paint(AntiAlias=True)
        p.setAlphaf(0.85)
        tile_rect(c, tex(res, "hall", 1024), v, BOARD.HALL_W, 0, 0, p)


class Bokeh(It):
    """Out-of-focus plant lights far behind the line: soft discs that breathe a little (whole cycles: loop-safe)."""
    z = -90

    def __init__(self, pts, dur):
        super().__init__(-5.0, None, None, False)
        self.pts, self.dur = pts, dur
        xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
        self.rect = skia.Rect.MakeLTRB(min(xs) - 1500, min(ys) - 1500, max(xs) + 1500, max(ys) + 1500)

    def bounds(self, res):
        return self.rect

    def draw(self, c, res, t):
        for i, (x, y, r, rgb, k) in enumerate(self.pts):
            b = 0.85 + 0.15 * loop_sin(t, self.dur, 2 + i % 3, i * 1.7)
            p = rad(x, y, r, [(*rgb, int(70 * k * b)), (*rgb, int(40 * k * b)), (*rgb, 0)], [0.0, 0.7, 1.0])
            p.setBlendMode(skia.BlendMode.kScreen)
            c.drawCircle(x, y, r, p)


class Spine(It):
    """The formula main: three vertical stainless pipes between the columns, with flanges every 1,500 px, and
    branch pipes into the clusters; a pressure gauge here and there (needles wobble in whole cycles)."""
    z = -60

    def __init__(self, y0, y1, branches, gauges, dur):
        super().__init__(-5.0, None, None, False)
        self.y0, self.y1, self.branches, self.gauges, self.dur = y0, y1, branches, gauges, dur

    def bounds(self, res):
        return skia.Rect.MakeLTRB(-3200, self.y0 - 400, 3200, self.y1 + 400)

    def draw(self, c, res, t):
        v = res.view
        ya, yb = max(self.y0, v.top() - 200), min(self.y1, v.bottom() + 200)
        if ya >= yb:
            return
        for x, w in ((-330.0, 150.0), (0.0, 210.0), (300.0, 120.0)):
            c.drawRect(skia.Rect.MakeLTRB(x - w / 2 + 40, ya, x + w / 2 + 40, yb), paint((0, 0, 0), 0.5, blur=30))
            steel_rect(c, res, x - w / 2, ya, x + w / 2, yb, 0.62, vertical=True, tint=0.7)
            fy = math.floor(ya / 1500) * 1500
            while fy < yb:
                steel_rect(c, res, x - w * 0.72, fy - 40, x + w * 0.72, fy + 40, 0.7, tint=0.75)
                for bx in (-0.55, 0.55):
                    c.drawCircle(x + bx * w, fy, 14, paint((40, 44, 50), 0.8))
                fy += 1500
        for (x0, x1, y) in self.branches:
            if v.top() - 300 < y < v.bottom() + 300:
                c.drawRect(skia.Rect.MakeLTRB(min(x0, x1), y - 60 + 40, max(x0, x1), y + 60 + 40), paint((0, 0, 0), 0.45, blur=24))
                steel_rect(c, res, min(x0, x1), y - 60, max(x0, x1), y + 60, 0.6, tint=0.7)
        for i, (x, y, r) in enumerate(self.gauges):
            if not (v.top() - r < y < v.bottom() + r):
                continue
            c.drawCircle(x + 20, y + 30, r * 1.05, paint((0, 0, 0), 0.5, blur=20))
            c.drawCircle(x, y, r, rad(x - r * 0.3, y - r * 0.3, r * 1.4, [STEEL_HI, STEEL, STEEL_LO]))
            c.drawCircle(x, y, r * 0.82, paint((228, 226, 214), 0.92))
            for k in range(11):
                ang = math.radians(-225 + 27 * k)
                c.drawLine(x + r * 0.62 * math.cos(ang), y + r * 0.62 * math.sin(ang), x + r * 0.74 * math.cos(ang),
                           y + r * 0.74 * math.sin(ang), paint((40, 40, 44), 0.8, stroke=r * 0.035))
            ang = math.radians(-90 + 18 * loop_sin(t, self.dur, 3 + i % 2, i * 2.3) + 4 * loop_sin(t, self.dur, 17, i))
            c.drawLine(x, y, x + r * 0.64 * math.cos(ang), y + r * 0.64 * math.sin(ang), paint(INK_RED, 0.95, stroke=r * 0.05))
            c.drawCircle(x, y, r * 0.07, paint((30, 30, 34), 1.0))
            c.drawCircle(x - r * 0.25, y - r * 0.3, r * 0.5, paint((255, 255, 255), 0.07))


class Conveyor(It):
    """A stainless slat conveyor side-on: guide rail above, the chain band (slats that run along: whole cycles, so
    loop-safe), the frame and legs below. Bottles stand on y (the chain's top)."""
    z = -20

    def __init__(self, x0, x1, y, dur, t_in=-5.0, speed=6, legs=True, h=110.0):
        super().__init__(t_in, None, None, False)
        self.x0, self.x1, self.y, self.dur, self.speed, self.legs, self.h = x0, x1, y, dur, speed, legs, h

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, self.y - 400, self.x1 + 200, self.y + 900)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t)
        if a <= 0.01:
            return
        x0, x1, y, h = self.x0, self.x1, self.y, self.h
        if self.legs:
            for lx in np.arange(x0 + 150, x1, 900.0):
                steel_rect(c, res, lx - 35, y + h, lx + 35, y + h + 700, 0.75 * a, vertical=True, tint=0.6)
        c.drawRect(skia.Rect.MakeLTRB(x0, y + 30, x1, y + h + 60), paint((0, 0, 0), 0.5 * a, blur=40))
        steel_rect(c, res, x0, y + 0.35 * h, x1, y + h, a, tint=0.85)
        per = 64.0
        off = (self.speed * per * t / self.dur * 10) % per
        sp = lin(x0 + off, 0, x0 + off + per, 0, [(70, 76, 86, int(255 * a)), (200, 208, 218, int(255 * a)), (120, 128, 138, int(255 * a)),
                                                  (60, 66, 74, int(255 * a))], [0.0, 0.3, 0.75, 1.0], skia.TileMode.kRepeat)
        c.drawRect(skia.Rect.MakeLTRB(x0, y, x1, y + 0.35 * h), sp)
        c.drawRect(skia.Rect.MakeLTRB(x0, y - 4, x1, y + 6), paint((255, 255, 255), 0.25 * a))


class Panel(It):
    """An inspection light panel: a cool white light box (a glow, the diffuser texture, a stainless frame). on=None:
    lit from the start; else it flickers on at `on` (a fluorescent start: two quick blinks)."""
    z = -40

    def __init__(self, x0, y0, x1, y1, on=None, t_off=None, warm=0.0):
        super().__init__(-5.0, None, None, True)
        self.x0, self.y0, self.x1, self.y1, self.on, self.t_off, self.warm = x0, y0, x1, y1, on, t_off, warm

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 1200, self.y0 - 1200, self.x1 + 1200, self.y1 + 1200)

    def cues(self):
        return [("click", self.on, 0.16, {})] if self.on and self.on > 0 else []

    def level(self, t):
        if self.on is None or self.on <= 0:
            k = 1.0
        else:
            u = t - self.on
            if u < 0:
                k = 0.0
            elif u < 0.06:
                k = 0.7
            elif u < 0.12:
                k = 0.1
            elif u < 0.18:
                k = 0.85
            elif u < 0.24:
                k = 0.3
            else:
                k = min(1.0, 0.6 + (u - 0.24) * 4)
        if self.t_off is not None:
            k *= 1 - ramp(t, self.t_off, 0.25) * 0.85
        return k

    def draw(self, c, res, t):
        k = self.level(t)
        x0, y0, x1, y1 = self.x0, self.y0, self.x1, self.y1
        w, h = x1 - x0, y1 - y0
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        lc = mix(PANEL_C, (255, 236, 206), self.warm)
        if k > 0.02:
            gp = paint(lc, 0.16 * k, blur=max(w, h) * 0.12)
            gp.setBlendMode(skia.BlendMode.kScreen)
            c.drawRect(skia.Rect.MakeLTRB(x0 - 250, y0 - 250, x1 + 250, y1 + 250), gp)
        fr = 70.0
        c.drawRect(skia.Rect.MakeLTRB(x0 - fr + 40, y0 - fr + 60, x1 + fr + 40, y1 + fr + 60), paint((0, 0, 0), 0.55, blur=50))
        steel_rect(c, res, x0 - fr, y0 - fr, x1 + fr, y1 + fr, 0.95, tint=0.8)
        dark = (22, 28, 36)
        e = mix(dark, mix(PANEL_E, (210, 180, 140), self.warm), k)
        ctr = mix(dark, lc, k)
        p = rad(cx, cy, max(w, h) * 0.75, [ctr, mix(ctr, e, 0.5), e], [0.0, 0.55, 1.0])
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), p)
        dp = skia.Paint(AntiAlias=True)
        dp.setAlphaf(0.5 * (0.3 + 0.7 * k))
        c.save(); c.clipRect(skia.Rect.MakeLTRB(x0, y0, x1, y1))
        tile_rect(c, tex(res, "diffuser", 512), skia.Rect.MakeLTRB(x0, y0, x1, y1), BOARD.DIFF_W, x0, y0, dp)
        c.restore()
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), paint((10, 12, 16), 0.6, stroke=10))


class Tiers(It):
    """The hook: 79 bottles, one per day, on four short conveyor tiers (20 + 20 + 20 + 19) in front of the first
    light panel. Static from frame 0 (the count is the point)."""
    z = 10

    def __init__(self, x0, x1, ys, counts, w, cap=CAP_NEW, count=None):
        super().__init__(-5.0, None, None, False)
        self.x0, self.x1, self.ys, self.counts, self.w, self.cap = x0, x1, ys, counts, w, cap
        self.count = count                          # (t0, t1): a glow runs along the bottles in order

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.ys[0] - self.w * 4, self.x1 + 300, self.ys[-1] + 300)

    def draw(self, c, res, t):
        pitch = (self.x1 - self.x0) / max(self.counts)
        N = sum(self.counts)
        i = 0
        for y, n in zip(self.ys, self.counts):
            steel_rect(c, res, self.x0 - 60, y, self.x1 + 60, y + 60, 1.0, tint=0.85)
            for k in range(n):
                x = self.x0 + pitch * (k + 0.5)
                g = 0.0
                if self.count:
                    t0, t1 = self.count
                    ti = t0 + (t1 - t0) * i / (N - 1)
                    g = max(0.0, 1 - abs(t - ti) / 0.16)
                g = ease_in_out(g)
                draw_bottle(c, x, y - 0.32 * self.w * g, self.w, fill=0.8, cap=self.cap, lit=1.0 + 0.8 * g)
                i += 1


class SlipRow(It):
    """Line 2: 15 bottles (one per year) whose fill levels sink one after another, a schematic of a lead slipping;
    a red dashed line joins the liquid tops as they fall."""
    z = 10

    def __init__(self, x0, x1, y, n, w, t0, t1, t_in=None):
        super().__init__(t0 - 0.4 if t_in is None else t_in, None, None, True)
        self.x0, self.x1, self.y, self.n, self.w, self.t0, self.t1 = x0, x1, y, n, w, t0, t1

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.y - self.w * 4, self.x1 + 300, self.y + 300)

    def cues(self):
        return [("slide", self.t0, 0.18, {})]

    def fill(self, k, t):
        u = ease_in_out(ramp(t, self.t0 + (self.t1 - self.t0) * 0.55 * k / self.n, (self.t1 - self.t0) * 0.45))
        return 0.86 - u * 0.034 * k

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t)
        if a <= 0.01:
            return
        pitch = (self.x1 - self.x0) / self.n
        h = 3.25 * self.w
        tops = []
        for k in range(self.n):
            x = self.x0 + pitch * (k + 0.5)
            f = self.fill(k, t)
            draw_bottle(c, x, self.y, self.w, fill=f, cap=CAP_RED, a=a)
            path, ys, yn, yt = bottle_path(x, self.y, self.w, h)
            tops.append((x, self.y - f * (self.y - (yt + 0.12 * h))))
        u = ramp(t, self.t0, 0.3)
        if u > 0:
            p = skia.Path()
            p.moveTo(*tops[0])
            for q in tops[1:]:
                p.lineTo(*q)
            pp = paint(RED, 0.9 * a * u, stroke=26)
            pp.setPathEffect(skia.DashPathEffect.Make([70.0, 46.0], 0))
            c.drawPath(p, paint((0, 0, 0), 0.6 * a * u, stroke=46, blur=10))
            c.drawPath(p, pp)


class Cups(It):
    """Line 3-4: the taste test: two clear sample cups (A, B) on a steel tray in front of a light panel."""
    z = 10

    def __init__(self, x, y, w, h, t_in, gap=1300.0, single=False, tray=1600.0):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.w, self.h, self.gap, self.single, self.tray = x, y, w, h, gap, single, tray

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 2000, self.y - self.h - 400, self.x + 2000, self.y + 400)

    def cues(self):
        return [("pop", self.t_in, 0.15, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t)
        if a <= 0.01:
            return
        steel_rect(c, res, self.x - self.tray, self.y, self.x + self.tray, self.y + 80, a, tint=0.9)
        cups = ((0.0, None),) if self.single else ((-self.gap / 2, "A"), (self.gap / 2, "B"))
        for k, (dx, letter) in enumerate(cups):
            u = ease_out_back(min(1.0, max(0.0, (t - self.t_in - 0.12 * k) / 0.35))) if self.t_in > 0 else 1.0
            if u <= 0:
                continue
            c.save(); c.translate(0, (1 - u) * -120)
            draw_cup(c, res, self.x + dx, self.y, self.w, self.h, 0.62, a * min(1.0, u * 1.5), letter)
            c.restore()


class StampBox(It):
    """A rubber stamp slammed on: a rounded box, condensed caps, slightly rotated, worn."""
    z = 76

    def __init__(self, lines, x, y, size, t_in, rgb=RED, rot=-6.0, t_out=None, font="headb"):
        super().__init__(t_in, t_out, None, True)
        self.lines, self.x, self.y, self.size, self.rgb, self.rot, self.font = lines, x, y, size, rgb, rot, font

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 3000, self.y - 1500, self.x + 3000, self.y + 1500)

    def cues(self):
        return [("stamp", self.t_in, 0.35, {})]

    def shakes(self):
        return [(self.t_in, 10.0, 0.25)]

    def draw(self, c, res, t):
        a = self.fade(t)
        if t < self.t_in or a <= 0.01:
            return
        u = min(1.0, (t - self.t_in) / 0.18)
        sc = 1.6 - 0.6 * ease_out_cubic(u)
        a *= min(1.0, u * 2)
        s = self.size
        wd = max(tw(res, ln, s, self.font, 0.06) for ln in self.lines) + s * 0.9
        ht = len(self.lines) * s * 1.15 + s * 0.5
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot); c.scale(sc, sc)
        c.saveLayer(skia.Rect.MakeLTRB(-wd, -ht, wd, ht), None)
        c.drawRRect(rrect(-wd / 2, -ht / 2, wd / 2, ht / 2, s * 0.15), paint(self.rgb, 0.92 * a, stroke=s * 0.12))
        for i, ln in enumerate(self.lines):
            yy = -ht / 2 + s * 0.25 + (i + 1) * s * 1.15 - s * 0.22
            dtext(c, res, ln, 0, yy, s, self.font, paint(self.rgb, 0.95 * a), 0.06, "center")
        mk = skia.Paint(AntiAlias=True)
        mk.setBlendMode(skia.BlendMode.kDstOut)
        mk.setAlphaf(0.8)
        tile_rect(c, res.wear(), skia.Rect.MakeLTRB(-wd, -ht, wd, ht), 1400.0, 0, 0, mk)
        c.restore()
        c.restore()


class Valve(It):
    """A formula line: a vertical stainless pipe from the header, a valve body with a handwheel (front view, coloured),
    a sight glass below it in which the cola runs while the valve is open, a stamped steel tag. The wheel turns
    (shut or open) over 0.7 s at t_turn; open_ before, not open_ after (and back again at t_back)."""
    z = 12

    def __init__(self, x, y_top, y_bot, wheel_y, rgb, open_, t_turn, r=420.0):
        super().__init__(-5.0, None, None, True)
        self.x, self.y_top, self.y_bot, self.wy, self.rgb, self.open0 = x, y_top, y_bot, wheel_y, rgb, open_
        self.t_turn, self.r = t_turn, r

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 900, self.y_top - 200, self.x + 900, self.y_bot + 300)

    def cues(self):
        return [("click", self.t_turn, 0.25, {}), ("slide", self.t_turn + 0.05, 0.2, {})]

    def openness(self, t):
        k = ease_in_out(ramp(t, self.t_turn, 0.7))
        return (1 - k) if self.open0 else k

    def angle(self, t):
        return 540.0 * ease_in_out(ramp(t, self.t_turn, 0.7)) * (-1 if self.open0 else 1)

    def draw(self, c, res, t):
        x, r = self.x, self.r
        pw = 200.0
        c.drawRect(skia.Rect.MakeLTRB(x - pw / 2 + 40, self.y_top, x + pw / 2 + 40, self.y_bot), paint((0, 0, 0), 0.5, blur=30))
        steel_rect(c, res, x - pw / 2, self.y_top, x + pw / 2, self.y_bot, 1.0, vertical=True)
        for fy in (self.wy - r - 140, self.wy + r + 140):
            steel_rect(c, res, x - pw * 0.75, fy - 45, x + pw * 0.75, fy + 45, 1.0, tint=0.85)
        # valve body
        steel_rect(c, res, x - 260, self.wy - 230, x + 260, self.wy + 230, 1.0, tint=0.9)
        # sight glass: the cola runs down while open
        o = self.openness(t)
        sy0, sy1 = self.wy + r + 260, self.wy + r + 940
        c.drawRRect(rrect(x - 120, sy0, x + 120, sy1, 60), paint((20, 24, 30), 1.0))
        if o > 0.01:
            c.save(); c.clipRRect(rrect(x - 95, sy0 + 25, x + 95, sy1 - 25, 50), skia.ClipOp.kIntersect, True)
            off = (t * 900.0) % 160.0
            cc = lin(x - 95, 0, x + 95, 0, [(*COLA_EDGE, int(255 * o)), (*COLA_HI, int(255 * o)), (*COLA_EDGE, int(255 * o))])
            c.drawRect(skia.Rect.MakeLTRB(x - 95, sy0, x + 95, sy1), cc)
            yy = sy0 - 160 + off
            while yy < sy1:
                c.drawRect(skia.Rect.MakeLTRB(x - 95, yy, x + 95, yy + 40), paint((255, 200, 140), 0.25 * o))
                yy += 160
            c.restore()
            add_glow(c, x, (sy0 + sy1) / 2, 420, AMBER, 0.18 * o)
        c.drawRRect(rrect(x - 120, sy0, x + 120, sy1, 60), paint(STEEL, 0.9, stroke=26))
        # the handwheel
        c.save(); c.translate(x, self.wy); c.rotate(self.angle(t))
        c.drawCircle(30, 50, r, paint((0, 0, 0), 0.55, blur=40, stroke=90))
        hi, lo = shade(self.rgb, 1.4), shade(self.rgb, 0.55)
        rp = paint(self.rgb, 1.0, stroke=95)
        rp.setShader(skia.GradientShader.MakeLinear([skia.Point(-r, -r), skia.Point(r, r)], [col(hi), col(self.rgb), col(lo)]))
        for k in range(5):
            ang = math.radians(90 + 72 * k)
            c.drawLine(0, 0, r * math.cos(ang), r * math.sin(ang), paint(shade(self.rgb, 0.8), 1.0, stroke=60))
        c.drawCircle(0, 0, r, rp)
        c.drawCircle(0, 0, 120, rad(-30, -30, 160, [hi, self.rgb, lo]))
        c.drawCircle(0, 0, 45, paint((40, 40, 44), 1.0))
        c.restore()


class Phone(It):
    """A 1985 wall telephone, front view: a beige body with a 4 x 3 keypad, the handset on its hook at the left, a
    curly cord, and a call lamp that flashes red while it rings (ring windows: [(t0, t1)]) or stays lit (solid)."""
    z = 12

    def __init__(self, x, y, s, rings=(), solid=None, t_in=-5.0):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.s, self.rings, self.solid = x, y, s, rings, solid

    def bounds(self, res):
        s = self.s
        return skia.Rect.MakeLTRB(self.x - 1.3 * s, self.y - 1.0 * s, self.x + 1.3 * s, self.y + 2.6 * s)

    def cues(self):
        out = [("pop", self.t_in, 0.12, {})] if self.t_in > 0 else []
        for (t0, t1) in self.rings:
            tt = t0
            while tt < t1:
                out.append(("tick", tt, 0.1, {}))
                tt += 0.33
        return out

    def ringing(self, t):
        return any(t0 <= t < t1 for (t0, t1) in self.rings)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t)
        if a <= 0.01:
            return
        s = self.s
        x, y = self.x, self.y
        jig = 0.0
        if self.ringing(t):
            jig = 6.0 * math.sin(t * 2 * math.pi * 14)
        c.save(); c.translate(x + jig, y)
        body = (214, 202, 176)
        c.drawRRect(rrect(-0.5 * s + 50, -0.8 * s + 70, 0.62 * s + 50, 0.95 * s + 70, 0.12 * s), paint((0, 0, 0), 0.55 * a, blur=0.08 * s))
        c.drawRRect(rrect(-0.5 * s, -0.8 * s, 0.62 * s, 0.95 * s, 0.12 * s),
                    lin(-0.5 * s, -0.8 * s, 0.62 * s, 0.95 * s, [(*shade(body, 1.12), int(255 * a)), (*body, int(255 * a)), (*shade(body, 0.72), int(255 * a))]))
        # keypad
        for row in range(4):
            for cc_ in range(3):
                bx, by = -0.02 * s + cc_ * 0.19 * s, -0.12 * s + row * 0.2 * s
                c.drawRRect(rrect(bx, by, bx + 0.14 * s, by + 0.14 * s, 0.03 * s), paint(shade(body, 0.62), a))
                c.drawRRect(rrect(bx + 0.01 * s, by + 0.005 * s, bx + 0.13 * s, by + 0.12 * s, 0.03 * s), paint(shade(body, 1.08), a))
        # the call lamp
        lx, ly = 0.42 * s, -0.55 * s
        on = 0.0
        if self.ringing(t):
            on = 1.0 if math.sin(t * 2 * math.pi * 3.0) > 0 else 0.15
        if self.solid is not None and t >= self.solid:
            on = 1.0
        c.drawCircle(lx, ly, 0.07 * s, paint((60, 16, 16), a))
        if on > 0:
            c.drawCircle(lx, ly, 0.06 * s, paint(mix((120, 20, 20), (255, 70, 60), on), a))
            add_glow(c, lx, ly, 0.5 * s, RED, 0.55 * on * a)
        # the handset on its hook (left side, vertical)
        hs = skia.Path()
        hx = -0.3 * s
        hs.addRRect(rrect(hx - 0.1 * s, -0.62 * s, hx + 0.1 * s, 0.78 * s, 0.1 * s))
        c.drawPath(hs, paint((0, 0, 0), 0.5 * a, blur=0.04 * s))
        for yy in (-0.62 * s, 0.5 * s):
            c.drawRRect(rrect(hx - 0.17 * s, yy, hx + 0.17 * s, yy + 0.28 * s, 0.1 * s), paint(shade(body, 0.9), a))
        c.drawRRect(rrect(hx - 0.09 * s, -0.5 * s, hx + 0.09 * s, 0.65 * s, 0.08 * s),
                    lin(hx - 0.1 * s, 0, hx + 0.1 * s, 0, [(*shade(body, 0.75), int(255 * a)), (*shade(body, 1.15), int(255 * a)), (*shade(body, 0.8), int(255 * a))]))
        # curly cord
        cp = skia.Path()
        cy0 = 0.78 * s
        cp.moveTo(hx, cy0)
        n = 46
        for k in range(1, n + 1):
            u = k / n
            yy = cy0 + u * 1.45 * s
            xx = hx + 0.25 * s * math.sin(u * math.pi) + 0.06 * s * math.sin(u * n * 1.6)
            cp.lineTo(xx, yy - 0.035 * s * math.cos(u * n * 1.6))
        cp.lineTo(0.1 * s, cy0 + 1.4 * s)
        cp.lineTo(0.1 * s, 0.95 * s)
        c.drawPath(cp, paint(shade(body, 0.7), a, stroke=0.035 * s))
        if self.ringing(t):
            for k in (1, 2):
                rr = 0.55 * s + k * 0.17 * s
                arc = skia.Path()
                arc.addArc(skia.Rect.MakeLTRB(lx - rr, ly - rr, lx + rr, ly + rr), -60, 50)
                c.drawPath(arc, paint(RED_L, 0.7 * a, stroke=0.03 * s))
        c.restore()


class CapBoard(It):
    """True scale: n crown caps in rows of `cols` on a dark board (1 cap = 10 calls). The caps fill in row by row
    over `dur` from t_fill (nothing numeric is shown while they fill)."""
    z = 10

    def __init__(self, x0, y0, n, cols, pitch, rgb, key, t_in, t_fill, dur=0.6):
        super().__init__(t_in, None, None, True)
        self.x0, self.y0, self.n, self.cols, self.pitch, self.rgb, self.key = x0, y0, n, cols, pitch, rgb, key
        self.t_fill, self.dur = t_fill, dur
        self.rows = (n + cols - 1) // cols

    def size(self):
        return self.cols * self.pitch, self.rows * self.pitch

    def bounds(self, res):
        w, h = self.size()
        return skia.Rect.MakeLTRB(self.x0 - 300, self.y0 - 300, self.x0 + w + 300, self.y0 + h + 300)

    def cues(self):
        return [("ticks", self.t_fill, 0.15, {})]

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t)
        if a <= 0.01:
            return
        w, h = self.size()
        m = self.pitch * 0.25
        c.drawRRect(rrect(self.x0 - m + 30, self.y0 - m + 50, self.x0 + w + m + 30, self.y0 + h + m + 50, 30), paint((0, 0, 0), 0.5 * a, blur=40))
        c.drawRRect(rrect(self.x0 - m, self.y0 - m, self.x0 + w + m, self.y0 + h + m, 30), paint((24, 28, 36), 0.95 * a))
        c.drawRRect(rrect(self.x0 - m, self.y0 - m, self.x0 + w + m, self.y0 + h + m, 30), paint(STEEL, 0.6 * a, stroke=16))
        img = cap_sprite(res, self.rgb, self.key)
        shown = self.n if self.t_fill <= 0 else int(self.n * min(1.0, max(0.0, (t - self.t_fill) / self.dur)) + 1e-6)
        d = self.pitch * 0.92
        ip = skia.Paint(AntiAlias=True)
        ip.setAlphaf(a)
        for k in range(self.cols * self.rows):
            r_, c_ = divmod(k, self.cols)
            cx = self.x0 + (c_ + 0.5) * self.pitch
            cy = self.y0 + (r_ + 0.5) * self.pitch
            if k < self.n:
                if k < shown:
                    c.drawImageRect(img, skia.Rect.MakeXYWH(cx - d / 2, cy - d / 2, d, d), SAMPLING, ip)
                else:
                    c.drawCircle(cx, cy, d * 0.36, paint((60, 66, 78), 0.5 * a, stroke=6))


class Slide(It):
    """Line 7: red-capped bottles slide back onto the line from the left, one after another, from t0."""
    z = 10

    def __init__(self, x0, x1, y, n, w, t0, gap=0.11, t_in=-5.0):
        super().__init__(t_in, None, None, True)
        self.x0, self.x1, self.y, self.n, self.w, self.t0, self.gap = x0, x1, y, n, w, t0, gap

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 2500, self.y - self.w * 4, self.x1 + 300, self.y + 300)

    def cues(self):
        return [("slide", self.t0, 0.25, {})]

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        if t < self.t0:
            pitch = (self.x1 - self.x0) / self.n
            for k in range(self.n):
                draw_bottle(c, self.x0 + pitch * (k + 0.5), self.y, self.w, fill=0.8, cap=CAP_NEW, a=a * self.appear(t))
            return
        pitch = (self.x1 - self.x0) / self.n
        c.save(); c.clipRect(skia.Rect.MakeLTRB(self.x0 - 60, self.y - self.w * 5, self.x1 + 60, self.y + 200))
        out = ease_in_out(min(1.0, max(0.0, (t - self.t0 + 0.05) / 0.9)))
        if out < 1.0:                                 # the new formula's bottles run off to the right
            for k in range(self.n):
                x = self.x0 + pitch * (k + 0.5) + out * (self.x1 - self.x0 + 300)
                draw_bottle(c, x, self.y, self.w, fill=0.8, cap=CAP_NEW, a=a)
        c.restore()
        for k in range(self.n):
            j = self.n - 1 - k                        # the rightmost arrives first
            u = ease_out_cubic(min(1.0, max(0.0, (t - self.t0 - self.gap * k) / 0.55)))
            if u <= 0:
                continue
            xt = self.x0 + pitch * (j + 0.5)
            x = (self.x0 - 900) + (xt - (self.x0 - 900)) * u
            c.save(); c.clipRect(skia.Rect.MakeLTRB(self.x0 - 60, self.y - self.w * 5, self.x1 + 400, self.y + 200))
            draw_bottle(c, x, self.y, self.w, fill=0.8, cap=CAP_RED, a=a)
            c.restore()


class BigBottle(It):
    """Line 9: one bottle of the original, large, in front of its own light."""
    z = 10

    def __init__(self, x, y, w, t_in):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.w = x, y, w

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 1000, self.y - self.w * 4, self.x + 1000, self.y + 300)

    def cues(self):
        return [("pop", self.t_in, 0.15, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.4)
        if a <= 0.01:
            return
        add_glow(c, self.x, self.y - 1.4 * self.w, 2.2 * self.w, AMBER, 0.12 * a)
        draw_bottle(c, self.x, self.y, self.w, fill=0.82, cap=CAP_RED, a=a)


class Crate(It):
    """Line 10: a wooden crate side-on with bottles in it (their necks and red caps above the top slat)."""
    z = 10

    def __init__(self, x0, y0, x1, y1, t_in, n=6):
        super().__init__(t_in, None, None, True)
        self.x0, self.y0, self.x1, self.y1, self.n = x0, y0, x1, y1, n

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.y0 - 1200, self.x1 + 300, self.y1 + 300)

    def cues(self):
        return [("drop", self.t_in, 0.2, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.35)
        if a <= 0.01:
            return
        dy = (1 - ease_out_cubic(min(1.0, max(0.0, (t - self.t_in) / 0.35)))) * -200 if self.t_in > 0 else 0.0
        c.save(); c.translate(0, dy)
        x0, y0, x1, y1 = self.x0, self.y0, self.x1, self.y1
        w = (x1 - x0) / self.n
        bw = w * 0.72
        for k in range(self.n):
            draw_bottle(c, x0 + w * (k + 0.5), y1 - 40, bw, fill=0.82, cap=CAP_RED, a=a, lit=0.6)
        c.drawRect(skia.Rect.MakeLTRB(x0 + 40, y0 + 60, x1 + 40, y1 + 60), paint((0, 0, 0), 0.45 * a, blur=40))
        slat_h = (y1 - y0) / 5
        for k in (0, 2, 4):
            ya = y0 + k * slat_h
            c.drawRect(skia.Rect.MakeLTRB(x0, ya, x1, ya + slat_h), lin(0, ya, 0, ya + slat_h,
                       [(*shade(WOOD, 1.2), int(255 * a)), (*WOOD, int(255 * a)), (*shade(WOOD, 0.7), int(255 * a))]))
            for gx in np.arange(x0 + 120, x1, 380.0):
                c.drawLine(gx, ya + slat_h * 0.3, gx + 160, ya + slat_h * 0.34, paint(shade(WOOD, 0.75), 0.5 * a, stroke=6))
        for px in (x0, x1 - 120):
            c.drawRect(skia.Rect.MakeLTRB(px, y0 - 40, px + 120, y1), lin(px, 0, px + 120, 0,
                       [(*shade(WOOD, 0.8), int(255 * a)), (*shade(WOOD, 1.1), int(255 * a)), (*shade(WOOD, 0.65), int(255 * a))]))
        c.restore()


class QCTag(It):
    """Line 11: a manila quality-control tag on a string: a heading and two rows; the first row gets a green tick at
    t_tick, the second a red ring and a question mark at t_ring."""
    z = 14

    def __init__(self, x, y, w, h, t_in, t_tick, t_ring, head, rows, rot=3.0):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.w, self.h, self.t_tick, self.t_ring = x, y, w, h, t_tick, t_ring
        self.head, self.rows, self.rot = head, rows, rot

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w, self.y - self.h, self.x + self.w, self.y + self.h)

    def cues(self):
        return [("slide", self.t_in, 0.15, {}), ("marker", self.t_tick, 0.25, {}), ("marker", self.t_ring, 0.3, {})]

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.35)
        if a <= 0.01:
            return
        w, h = self.w, self.h
        sw = 0.0 if self.t_in <= 0 else 4.0 * math.exp(-max(0.0, t - self.t_in) * 3) * math.sin((t - self.t_in) * 9)
        c.save(); c.translate(self.x, self.y - h / 2); c.rotate(self.rot + sw); c.translate(0, h / 2)
        # string
        c.drawLine(0, -h / 2 + 140, -260, -h / 2 - 700, paint((236, 226, 200), 0.9 * a, stroke=14))
        p = skia.Path()
        cut = 0.16 * w
        p.moveTo(-w / 2 + cut, -h / 2); p.lineTo(w / 2 - cut, -h / 2); p.lineTo(w / 2, -h / 2 + cut); p.lineTo(w / 2, h / 2)
        p.lineTo(-w / 2, h / 2); p.lineTo(-w / 2, -h / 2 + cut); p.close()
        c.drawPath(p, paint((0, 0, 0), 0.55 * a, blur=40))
        c.drawPath(p, lin(0, -h / 2, 0, h / 2, [(*shade(MANILA, 1.05), int(255 * a)), (*MANILA, int(255 * a)), (*shade(MANILA, 0.88), int(255 * a))]))
        c.drawCircle(0, -h / 2 + 140, 70, paint(shade(MANILA, 0.78), a, stroke=26))
        c.drawCircle(0, -h / 2 + 140, 44, paint((20, 18, 16), a))
        hs = fit(res, self.head, w * 0.84, "headb", 0.04, cap=300)
        dtext(c, res, self.head, 0, -h / 2 + 560, hs, "headb", paint(INK, 0.95 * a), 0.04, "center")
        c.drawLine(-w * 0.42, -h / 2 + 660, w * 0.42, -h / 2 + 660, paint(INK, 0.6 * a, stroke=10))
        rs = 330.0
        for i, row in enumerate(self.rows):
            yy = -h / 2 + 1150 + i * 560
            dtext(c, res, row, -w * 0.40, yy, rs, "headb", paint(INK, 0.92 * a), 0.03, "left")
            bx = w * 0.30
            c.drawRect(skia.Rect.MakeLTRB(bx - 120, yy - 250, bx + 120, yy - 10), paint(INK, 0.7 * a, stroke=14))
            if i == 0:
                u = ramp(t, self.t_tick, 0.3)
                if u > 0:
                    tk = skia.Path(); tk.moveTo(bx - 110, yy - 140); tk.lineTo(bx - 20, yy - 30); tk.lineTo(bx + 170, yy - 330)
                    seg = skia.Path()
                    skia.PathMeasure(tk, False).getSegment(0, skia.PathMeasure(tk, False).getLength() * u, seg, True)
                    c.drawPath(seg, paint(INK_GREEN, 0.95 * a, stroke=40))
            else:
                u = ramp(t, self.t_ring, 0.35)
                if u > 0:
                    dtext(c, res, "?", bx, yy - 20, 300, "headb", paint(INK_RED, 0.95 * a * min(1.0, u * 2)), 0.0, "center")
                    ring = skia.Path()
                    ring.addOval(skia.Rect.MakeLTRB(-w * 0.44, yy - 330, w * 0.44, yy + 80))
                    seg = skia.Path()
                    pm = skia.PathMeasure(ring, False)
                    pm.getSegment(0, pm.getLength() * u, seg, True)
                    c.drawPath(seg, paint(INK_RED, 0.9 * a, stroke=26))
        c.restore()


class TagBar(It):
    """A name bar: a coloured bar with cream caps (the brand name, typed; no logo)."""
    z = 72

    def __init__(self, text, x, y, size, t_in=-5.0, rgb=RED, rot=-1.5, font="headb"):
        super().__init__(t_in, None, None, True)
        self.text, self.x, self.y, self.size, self.rgb, self.rot, self.font = text, x, y, size, rgb, rot, font

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 2500, self.y - 1000, self.x + 2500, self.y + 1000)

    def cues(self):
        return [("snip", self.t_in, 0.25, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        a = self.fade(t)
        if t < self.t_in or a <= 0.01:
            return
        u = ease_out_cubic(min(1.0, (t - self.t_in) / 0.3))
        s = self.size
        w = tw(res, self.text, s, self.font, 0.06) + s * 0.9
        h = s * 1.25
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        c.save(); c.clipRect(skia.Rect.MakeLTRB(-w / 2, -h, -w / 2 + w * u, h))
        c.drawRect(skia.Rect.MakeLTRB(-w / 2 + 30, -h / 2 + 50, w / 2 + 30, h / 2 + 50), paint((0, 0, 0), 0.55 * a, blur=s * 0.15))
        c.drawRect(skia.Rect.MakeLTRB(-w / 2, -h / 2, w / 2, h / 2), paint(self.rgb, a))
        c.drawRect(skia.Rect.MakeLTRB(-w / 2, -h / 2, w / 2, -h / 2 + h * 0.12), paint((255, 255, 255), 0.18 * a))
        dtext(c, res, self.text, 0, cap_h(res, self.font, s) / 2, s, self.font, paint(CREAM_L, a), 0.06, "center")
        c.restore()
        c.restore()


class Plate(It):
    """A stamped steel plate (valve tag): a small brushed rectangle with mono caps."""
    z = 14

    def __init__(self, text, x, y, size, rgb=INK, t_in=-5.0, bar=None):
        super().__init__(t_in, None, None, False)
        self.text, self.x, self.y, self.size, self.rgb, self.bar = text, x, y, size, rgb, bar

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 2000, self.y - 600, self.x + 2000, self.y + 600)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t)
        if a <= 0.01:
            return
        s = self.size
        w = tw(res, self.text, s, "plate", 0.04) + s * 0.9
        h = s * 1.45
        x0, y0 = self.x - w / 2, self.y - h / 2
        c.drawRect(skia.Rect.MakeLTRB(x0 + 20, y0 + 30, x0 + w + 20, y0 + h + 30), paint((0, 0, 0), 0.5 * a, blur=20))
        steel_rect(c, res, x0, y0, x0 + w, y0 + h, a, tint=1.1)
        if self.bar:
            c.drawRect(skia.Rect.MakeLTRB(x0, y0, x0 + s * 0.22, y0 + h), paint(self.bar, a))
        for bx in (x0 + s * 0.38, x0 + w - s * 0.2):
            c.drawCircle(bx, self.y, s * 0.06, paint((50, 54, 60), a))
        dtext(c, res, self.text, self.x + (s * 0.08 if self.bar else 0), self.y + cap_h(res, "plate", s) / 2, s, "plate",
              paint(self.rgb, 0.92 * a), 0.04, "center")


class HPipe(It):
    """A horizontal stainless pipe (a header or a manifold) with flanges at both ends."""
    z = 11

    def __init__(self, x0, x1, y, w=150.0):
        super().__init__(-5.0, None, None, False)
        self.x0, self.x1, self.y, self.w = min(x0, x1), max(x0, x1), y, w

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.y - 300, self.x1 + 300, self.y + 300)

    def draw(self, c, res, t):
        h = self.w / 2
        c.drawRect(skia.Rect.MakeLTRB(self.x0, self.y - h + 40, self.x1, self.y + h + 40), paint((0, 0, 0), 0.5, blur=26))
        steel_rect(c, res, self.x0, self.y - h, self.x1, self.y + h, 0.95, tint=0.85)
        for fx in (self.x0 + 40, self.x1 - 40):
            steel_rect(c, res, fx - 45, self.y - h * 1.5, fx + 45, self.y + h * 1.5, 0.95, vertical=True, tint=0.8)


# ------------------------------------------------------------------ frame furniture
class Band(Item):
    """Bottom (top=False): from y down, the hall wall again (world-anchored), darkened, so the captions and the fixed
    lines sit on the wall and nothing of the story shows through. Top (top=True): a dark fade (the player's icons)."""
    z = 95

    def __init__(self, y, top, soft=0.022):
        super().__init__(-5.0, None, None, False)
        self.y, self.top, self.soft = y, top, soft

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
        pp = skia.Paint(AntiAlias=True)
        pp.setAlphaf(0.6)
        tile_rect(c, tex(res, "hall", 1024), res.view, BOARD.HALL_W, 0, 0, pp)
        c.restore()
        if not self.top:
            c.drawRect(r, lin(0, y0, 0, H, [(0, 0, 0, 60), (0, 0, 0, 40), (0, 0, 0, 160)], [0.0, 0.3, 1.0]))
        else:
            c.drawRect(r, paint((0, 0, 0), 0.4))
        mk = lin(0, y0, 0, y1, [(0, 0, 0, 0), (0, 0, 0, 255)])
        mk.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(skia.Rect.MakeLTRB(0, min(y0, y1), W, max(y0, y1)), mk)
        c.restore()
        c.restore()


class Disclaimer(Item):
    """The fixed lines just under the scene, all film long."""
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
            dtext(c, res, s, x, y, fs, "note", paint((214, 220, 228), 0.92), 0.03, "center")
        c.restore()


# ------------------------------------------------------------------ build
def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    BOARD.make()
    res0 = doc.res()
    look = dict(board="hall.png", bg=BG, grade=(1.0, 1.0, 1.02), grain=0.02, glow=0.32, vignette=0.6, curve=0.22, dim=DIM)
    film = Film(dur, fps=30, look=look)
    kit.use_look("night")
    film.fade_in, film.fade_out = 0.0, 0.0                       # the last frame IS the first frame
    film.room_tone = [[0, dur]]
    add = film.add
    film._frames = []
    film._labels = []

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.24, zmax=1.6, radius=None):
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

    world = Hall()
    film.items[film.items.index(film.board)] = world
    film.board = world
    hold0 = math.ceil((dur - 0.6) * 30) / 30                     # the last 0.6 s hold the frame-0 key

    # ------------------------------------------------------------ word times
    t1_days, t1_gone, t1_nine = W(1, "days"), W(1, "gone"), W(1, "nineteen")
    t2_lead, t2_slipped, t2_fif, t2_years = W(2, "lead"), W(2, "slipped"), W(2, "fifteen"), W(2, "years")
    t3_tested, t3_formula, t3_nearly, t3_two, t3_cons = W(3, "tested"), W(3, "formula"), W(3, "nearly"), W(3, "two"), W(3, "consumers")
    t4_won = W(4, "won")
    t5_april, t5_orig, t5_repl = W(5, "April"), W(5, "original"), W(5, "replaced")
    t6_hot, t6_four, t6_fif, t6_june = W(6, "Hotline"), W(6, "four"), W(6, "fifteen"), W(6, "June")
    t7_july, t7_came, t7_classic = W(7, "July"), W(7, "came"), W(7, "Classic")
    t8_next, t8_hot, t8_thirty, t8_calls = W(8, "next"), W(8, "hotline"), W(8, "thirty"), W(8, "calls")
    t9_twist, t9_losing, t9_loved = W(9, "twist"), W(9, "losing"), W(9, "loved")
    t10_lesson, t10_sip, t10_loyal = W(10, "lesson"), W(10, "sip"), W(10, "loyalty")
    t11_change, t11_know, t11_really = W(11, "change"), W(11, "know"), W(11, "really")

    # ============================================================ the hall: bokeh, the formula main, row conveyors
    rng = np.random.default_rng(132)
    pts = []
    for _ in range(46):
        x = float(rng.uniform(-7000, 7000)); y = float(rng.uniform(-3000, R4 + 6000))
        r = float(rng.uniform(380, 1100))
        rgb = [(255, 190, 110), (200, 220, 255), (255, 230, 190), (255, 150, 90)][int(rng.integers(0, 4))]
        pts.append((x, y, r, rgb, float(rng.uniform(0.4, 1.0))))
    add(Bokeh(pts, dur))
    branches = []
    for yrow in (R0, R1, R2, R3, R4):
        branches += [(-330.0, XL - HW - 300, yrow - 420), (300.0, XR + HW + 300, yrow - 420)]
    gauges = [(0.0, R0 + 2600, 260.0), (0.0, R1 + 3100, 260.0), (0.0, R2 + 2400, 260.0), (0.0, R3 + 2900, 260.0), (0.0, R4 + 2500, 260.0)]
    add(Spine(-3500.0, R4 + 7000.0, branches, gauges, dur))
    for yrow in (R0, R1, R2, R3, R4):
        add(Conveyor(XL - HW - 600, XR + HW + 600, yrow + 5050, dur, speed=6))

    # ============================================================ A: the hook (frame 0, lines 1 and 12)
    xa = XL
    y79 = R0 + 1250
    n79 = lab(F.DAYS_TXT, xa - HW, y79, 1500, "fig", "amber", align="left", track=0.0)
    n79.shine = t1_days - 0.15
    w79 = n79.width(res0)
    xd = xa - HW + w79 + 120
    lab("DAYS", xd, y79, 640, "fig", "cream", align="left", track=0.02, max_w=xa + HW - xd)
    lab(F.RANGE_TXT, xd, y79 - 820, 200, "noteb", "mute", align="left", track=0.04, max_w=xa + HW - xd)
    lab("WHY DID", xa, R0 + 1900, 420, "head", "cream", track=0.04)
    lab("NEW COKE FAIL?", xa, R0 + 2560, 640, "head", "cream", track=0.02, max_w=2 * HW)
    pa = (xa - HW + 40, R0 + 2780, xa + HW - 40, R0 + 4300)
    add(Panel(*pa))
    tier_ys = [pa[1] + 330 + k * 330 for k in range(4)]
    tiers = add(Tiers(pa[0] + 70, pa[2] - 70, tier_ys, [F.ROW_N, F.ROW_N, F.ROW_N, F.BOTTLES - 3 * F.ROW_N], 92.0,
                      count=(0.45, t1_gone)))
    assert sum(tiers.counts) == F.BOTTLES == 79
    lab("COCA-COLA  \u00b7  1 BOTTLE = 1 DAY", xa, R0 + 4560, 190, "noteb", "mute", track=0.05, max_w=2 * HW)
    a_bot = R0 + 4600

    # ============================================================ B: the share lead (line 2)
    xb = XL
    yb_ = R1
    lab("SHARE LEAD OVER ITS CHIEF RIVAL", xb, yb_ + 300, 250, "noteb", "cream", t_in=L(2) - 0.1, track=0.03, max_w=2 * HW)
    pb = (xb - HW + 40, yb_ + 520, xb + HW - 40, yb_ + 1900)
    add(Panel(*pb, on=L(2) - 0.35))
    add(SlipRow(pb[0] + 80, pb[2] - 80, pb[3] - 130, F.SLIP_YEARS, 182.0, t2_slipped - 0.1, t2_years + 0.2, t_in=L(2) - 0.25))
    n15 = lab(F.SLIP_TXT, xb - HW + 70, yb_ + 3250, 1050, "fig", "amber", align="left", t_in=L(2) - 0.1, t_land=t2_fif, track=0.0)
    w15 = n15.width(res0)
    xs_ = xb - HW + 70 + w15 + 130
    lab("YEARS IN A ROW", xs_, yb_ + 2720, 380, "head", "cream", align="left", t_in=t2_fif, track=0.03, max_w=xb + HW - xs_)
    lab("SLIPPING", xs_, yb_ + 3230, 420, "head", "red", align="left", t_in=t2_slipped, track=0.05, max_w=xb + HW - xs_)
    lab("SCHEMATIC, 1 BOTTLE = 1 YEAR  \u00b7  AS OF " + str(F.SLIP_ASOF), xb, yb_ + 3700, 175, "note", "mute", t_in=L(2) + 0.2,
        track=0.04, max_w=2 * HW)

    # ============================================================ C: the taste test (lines 3, 4)
    xc = XL
    yc = R2
    lab("TASTE TESTS", xc, yc + 420, 460, "head", "cream", t_in=L(3) - 0.1, track=0.05)
    pc = (xc - HW + 40, yc + 650, xc + HW - 40, yc + 2300)
    add(Panel(*pc, on=L(3) - 0.35))
    add(Cups(xc, pc[3] - 120, 880.0, 1080.0, t3_tested - 0.1))
    lab("ORIGINAL", xc - 650, pc[3] + 300, 230, "noteb", "red", t_in=t3_formula, track=0.05)
    lab("NEW", xc + 650, pc[3] + 300, 230, "noteb", "blue", t_in=t3_formula, track=0.05)
    lab("NEARLY", xc, yc + 2980, 250, "noteb", "mute", t_in=t3_nearly - 0.05, track=0.08)
    lab(F.TESTERS_TXT, xc, yc + 3700, 860, "fig", "amber", t_in=t3_tested + 0.1, t_land=t3_two, track=0.0, max_w=3200)
    lab("CONSUMERS", xc, yc + 4090, 330, "head", "cream", t_in=t3_two + 0.1, track=0.08)
    lab(F.TESTS_WHEN_TXT, xc, yc + 4390, 175, "note", "mute", t_in=t3_two + 0.2, track=0.05, max_w=2 * HW)
    add(StampBox(["PREFERRED"], xc + 650, pc[1] + 520, 230, t4_won - 0.05, rgb=BLUE, rot=-8.0))

    # ============================================================ D: the valves (line 5)
    xdv = XL
    yd = R3
    lab(F.ANN_TXT, xdv, yd + 700, 600, "fig", "amber", t_in=L(5) - 0.15, t_land=t5_april, track=0.0, max_w=3150)
    hdr_y = yd + 1000
    xo, xn = xdv - 700, xdv + 700
    add(HPipe(-330.0, xo - 75, hdr_y))
    add(HPipe(xo - 75, 300.0, yd + 3400))
    vo = add(Valve(xo, hdr_y, yd + 3400, yd + 1950, CAP_RED, True, t5_orig + 0.05, r=360.0))
    vn = add(Valve(xn, hdr_y, yd + 3400, yd + 1950, (70, 140, 210), False, t5_orig + 0.05, r=360.0))
    add(Plate("ORIGINAL", xo, yd + 1290, 190, bar=CAP_RED))
    add(Plate("NEW", xn, yd + 1290, 190, bar=(70, 140, 210)))
    lab("CLOSED", xo, yd + 3820, 260, "headb", "red", t_in=t5_repl - 0.05, track=0.06)
    lab("\u201cNEW COKE\u201d", xn, yd + 3820, 260, "headb", "blue", t_in=t5_repl + 0.1, track=0.04)
    lab(F.YEARS99_TXT, xdv, yd + 4220, 230, "noteb", "cream", t_in=t5_april + 0.6, track=0.04, max_w=2 * HW)

    # ============================================================ E: the hotline (line 6)
    xe = XL
    ye = R4
    lab("CONSUMER HOTLINE", xe - HW, ye + 420, 460, "head", "cream", align="left", t_in=L(6) - 0.1, track=0.04)
    lab("CALLS A DAY", xe - HW, ye + 740, 250, "noteb", "mute", align="left", t_in=L(6) - 0.1, track=0.06)
    pitch = 150.0
    bw_ = 10 * pitch
    xb0, xb1 = xe - HW + 30, xe + HW - 30 - bw_
    lab(F.BEFORE_TXT, xb0 + bw_ / 2, ye + 1500, 560, "fig", "cream", t_in=L(6) - 0.1, t_land=t6_four, track=0.0, max_w=bw_)
    lab(F.JUNE_TXT, xb1 + bw_ / 2, ye + 1500, 560, "fig", "amber", t_in=L(6) - 0.1, t_land=t6_fif, track=0.0, max_w=bw_)
    lab("BEFORE THE CHANGE", xb0 + bw_ / 2, ye + 1780, 190, "noteb", "mute", t_in=t6_four, track=0.04, max_w=bw_)
    lab(F.JUNE_LBL, xb1 + bw_ / 2, ye + 1780, 190, "noteb", "amber", t_in=t6_fif, track=0.04, max_w=bw_)
    add(CapBoard(xb0, ye + 1980, F.CAPS_BEFORE, 10, pitch, CAP_NEW, "new", L(6) - 0.1, t6_four - 0.05, dur=0.35))
    add(CapBoard(xb1, ye + 1980, F.CAPS_JUNE, 10, pitch, CAP_RED, "red", L(6) - 0.1, t6_fif - 0.05, dur=0.9))
    lab(F.CAP_KEY_TXT, xb0 + bw_ / 2, ye + 2900, 190, "noteb", "cream", t_in=L(6) + 0.2, track=0.05, max_w=bw_)
    add(Phone(xb0 + bw_ / 2 + 60, ye + 3550, 640, rings=[(t6_hot, E(6) + 0.2)], t_in=L(6) - 0.2))

    # ============================================================ F: back on July 11 (line 7)
    xf = XR
    yf = R4
    lab(F.RET_TXT, xf, yf + 700, 600, "fig", "amber", t_in=L(7) - 0.15, t_land=t7_july, track=0.0, max_w=3150)
    lab(F.LATER_TXT, xf, yf + 1270, 420, "head", "cream", t_in=t7_july + 0.25, track=0.05, max_w=2 * HW)
    pf = (xf - HW + 40, yf + 1580, xf + HW - 40, yf + 2820)
    add(Panel(*pf, on=L(7) - 0.4, warm=0.25))
    steel_y = pf[3] - 130
    add(Conveyor(pf[0] - 300, pf[2] + 60, steel_y, dur, speed=4, legs=False, h=90.0))
    add(Slide(pf[0] + 60, pf[2] - 60, steel_y, 11, 210.0, t7_came - 0.15, t_in=L(7) - 0.35))
    add(TagBar("COCA-COLA CLASSIC", xf, yf + 3330, 300, t_in=t7_classic - 0.1, rgb=RED, rot=-1.5))

    # ============================================================ G: 31,600 calls (line 8)
    xg = XR
    yg = R3
    lab(F.CALLS2_TXT, xg, yg + 1350, 1000, "fig", "amber", t_in=L(8) - 0.15, t_land=t8_thirty, track=0.0, max_w=3200)
    lab("CALLS IN " + str(F.CALLS_2DAYS_DAYS) + " DAYS", xg, yg + 1950, 440, "head", "cream", t_in=t8_next, track=0.05, max_w=2 * HW)
    lab(F.CALLS2_WHEN_TXT, xg, yg + 2280, 205, "noteb", "mute", t_in=t8_next + 0.1, track=0.04, max_w=3150)
    for k in range(4):
        add(Phone(xg - 1240 + k * 830, yg + 3050, 430, rings=[(t8_hot - 0.1 + 0.07 * k, E(8) + 0.3)], t_in=L(8) - 0.2 + 0.06 * k))

    # ============================================================ H: the twist (line 9)
    xh = XR
    yh = R2
    lab("THE TWIST", xh, yh + 420, 480, "head", "red", t_in=L(9) - 0.1, track=0.06)
    ph = (xh - 1100, yh + 650, xh + 1100, yh + 2950)
    add(Panel(*ph, on=L(9) - 0.35, warm=0.35))
    add(BigBottle(xh, ph[3] - 120, 560.0, t9_losing - 0.1))
    lab("\u201c\u2026MORE THAN JUST", xh, yh + 3520, 470, "head", "cream", t_in=t9_losing, track=0.03, max_w=2 * HW)
    lab("A SOFT DRINK\u201d", xh, yh + 4040, 470, "head", "amber", t_in=t9_losing + 0.15, track=0.03, max_w=2 * HW)
    lab("THE COCA-COLA COMPANY, HISTORY PAGE", xh, yh + 4330, 175, "note", "mute", t_in=t9_losing + 0.2, track=0.05, max_w=2 * HW)

    # ============================================================ I: the lesson (line 10)
    xi = XR
    yi = R1
    lab("THE LESSON", xi, yi + 420, 480, "head", "amber", t_in=L(10) - 0.1, track=0.06)
    pi_ = (xi - HW + 40, yi + 650, xi + HW - 40, yi + 2300)
    add(Panel(*pi_, on=L(10) - 0.35))
    add(Cups(xi - 1050, pi_[3] - 120, 560.0, 700.0, t10_lesson + 0.25, single=True, tray=520.0))
    add(Crate(xi - 350, pi_[3] - 470, xi + HW - 160, pi_[3] - 60, t10_sip - 0.1))
    lab("ONE SIP", xi - 1100, pi_[3] + 330, 300, "head", "cream", t_in=t10_sip - 0.2, track=0.05)
    lab("LOYALTY", xi + 620, pi_[3] + 330, 300, "head", "amber", t_in=t10_loyal - 0.1, track=0.05)
    lab("\u201cWHAT THESE TESTS DIDN\u2019T SHOW\u2026", xi, yi + 3250, 330, "head", "cream", t_in=t10_loyal + 0.15, track=0.03, max_w=2 * HW)
    lab("WAS THE BOND\u201d", xi, yi + 3640, 400, "head", "amber", t_in=t10_loyal + 0.3, track=0.03, max_w=2 * HW)
    lab("THE COCA-COLA COMPANY, HISTORY PAGE", xi, yi + 3930, 175, "note", "mute", t_in=t10_loyal + 0.3, track=0.05, max_w=2 * HW)

    # ============================================================ J: the QC tag (line 11)
    xj = XR
    yj = R0
    add(QCTag(xj, yj + 2450, 3000, 3300, L(11) - 0.25, t11_change, t11_really, "CHECK BEFORE A CHANGE",
              ["THE TASTE", "THE BOND"], rot=2.5))

    # ============================================================ camera
    boxA = (XL - HW, R0 - 60, XL + HW, a_bot + 60)
    boxB = (XL - HW, R1 - 60, XL + HW, R1 + 3780)
    boxC = (XL - HW, R2 - 60, XL + HW, R2 + 4450)
    boxD = (XL - HW, R3 - 60, XL + HW, R3 + 4330)
    boxE = (XL - HW, R4 - 60, XL + HW, R4 + 4400)
    boxF = (XR - HW, R4 - 60, XR + HW, R4 + 3640)
    boxG = (XR - HW, R3 - 60, XR + HW, R3 + 4000)
    boxH = (XR - HW, R2 - 60, XR + HW, R2 + 4400)
    boxI = (XR - HW, R1 - 60, XR + HW, R1 + 4000)
    boxJ = (XR - HW, R0 + 100, XR + HW, R0 + 4300)
    boxWide = (XL - HW - 200, R0 - 300, XR + HW + 200, R1 + 4300)
    z0 = frame(0.0, *boxA, rot=-0.1, strength=0.2, light=(XL, R0 + 2600))
    frame(t1_days + 0.1, *boxA, rot=-0.06, k=1.015, strength=0.2, light=(XL, R0 + 2600))
    frame(t1_gone, *boxA, rot=-0.03, k=1.035, strength=0.2, light=(XL, R0 + 3200))
    frame(E(1) + 0.02, *boxA, rot=0.0, k=1.045, strength=0.2, light=(XL, R0 + 3200))
    frame(L(2) + 0.3, *boxB, rot=0.08, strength=0.22)
    frame(E(2) + 0.05, *boxB, rot=0.05, k=1.025, strength=0.22)
    frame(L(3) + 0.3, *boxC, rot=-0.08, strength=0.22)
    frame(E(3) + 0.05, *boxC, rot=-0.05, k=1.02, strength=0.22)
    frame(E(4) + 0.05, *boxC, rot=-0.03, k=1.022, strength=0.22, light=(XL, R2 + 1600))
    frame(L(5) + 0.3, *boxD, rot=0.08, strength=0.22)
    frame(E(5) + 0.05, *boxD, rot=0.05, k=1.025, strength=0.22)
    frame(L(6) + 0.3, *boxE, rot=-0.08, strength=0.22)
    frame(E(6) + 0.05, *boxE, rot=-0.05, k=1.02, strength=0.22)
    frame(L(7) + 0.35, *boxF, rot=0.08, strength=0.22)
    frame(E(7) + 0.05, *boxF, rot=0.05, k=1.025, strength=0.22)
    frame(L(8) + 0.3, *boxG, rot=-0.08, strength=0.22)
    frame(E(8) + 0.05, *boxG, rot=-0.05, k=1.025, strength=0.22)
    frame(L(9) + 0.3, *boxH, rot=0.08, strength=0.22)
    frame(E(9) + 0.05, *boxH, rot=0.05, k=1.025, strength=0.22)
    frame(L(10) + 0.3, *boxI, rot=-0.08, strength=0.22)
    frame(E(10) + 0.05, *boxI, rot=-0.05, k=1.025, strength=0.22)
    frame(L(11) + 0.3, *boxJ, rot=0.08, strength=0.22)
    frame(E(11) + 0.05, *boxJ, rot=0.05, k=1.025, strength=0.22)
    frame(L(12) + 0.55, *boxWide, rot=-0.06, strength=0.3, radius=0.62 * FH / 0.25, light=(0, R1))
    frame(L(12) + 1.0, *boxWide, rot=-0.08, k=1.03, strength=0.3, radius=0.62 * FH / 0.25, light=(0, R1))
    t_A = hold0 - 0.06
    frame(t_A, *boxA, rot=-0.1, strength=0.2, light=(XL, R0 + 2600))

    def wob(t):
        hx = 7 * math.sin(t * 0.83 + 1.3) + 4 * math.sin(t * 1.71 + 0.2) + 2.5 * math.sin(t * 3.3)
        hy = 6 * math.sin(t * 0.67 + 2.1) + 3.5 * math.sin(t * 1.93 + 1.1) + 2 * math.sin(t * 2.9 + 0.5)
        hr = 0.12 * math.sin(t * 0.51 + 0.4) + 0.05 * math.sin(t * 1.37)
        return hx, hy, hr
    k0 = [k for k in film.cam_keys if k[0] == 0.0][0]
    w0 = wob(0.0)
    n0 = int(math.ceil((dur - 0.6) * 30))
    hold = [n / 30 for n in range(n0, int(math.floor(dur * 30)) + 1)] + [dur]
    assert L(12) + 1.15 < t_A < hold[0] - 0.05, ("no room for the loop", L(12), t_A, hold[0])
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

    add(Band(0.655, False))
    add(Band(0.061, True, soft=0.014))
    add(Disclaimer([F.SOURCES_TXT, F.DISCLAIMER_TXT]))

    film.cue("impact", t2_fif + 0.02, 0.12)
    film.cue("boom", t5_repl + 0.02, 0.12)
    film.cue("impact", t8_thirty + 0.02, 0.15)
    film.cue("shimmer", t9_losing, 0.12)
    auto = [x for x in film.all_cues() if x["type"] == "whoosh" and x["gain"] >= 0.3]
    film.auto_whoosh = False
    starts = [L(i) for i in sorted(doc.seg)]
    for x in auto:
        t_w, g_w = max(0.0, x["t"] - 0.08), round(min(0.4, 0.55 * x["gain"]), 2)
        for s in starts:                                  # keep the whoosh off the first word of a line
            if t_w + 0.15 <= s <= t_w + 0.55:
                t_w, g_w = max(0.0, s - 0.5), min(g_w, 0.3)
            elif t_w - 0.4 <= s < t_w + 0.15:
                g_w = min(g_w, 0.18)
        film.cue("whoosh", t_w, g_w)
    film._z0 = z0
    film._hits = dict(t0=0.0, l1=E(1) - 0.2, l2=t2_years + 0.4, l3=t3_cons + 0.4, l4=t4_won + 0.4, l5=t5_repl + 0.8,
                      l6=t6_june + 0.4, l7=t7_classic + 0.5, l8=t8_calls + 0.3, l9=t9_loved + 0.3, l10=t10_loyal + 0.6,
                      l11=t11_really + 0.5, l12=L(12) + 0.9, end=dur - 0.2)
    film._timing_report = T.report()
    film._boxes = dict(A=boxA, B=boxB, C=boxC, D=boxD, E=boxE, F=boxF, G=boxG, H=boxH, I=boxI, J=boxJ, WIDE=boxWide)
    return film
