"""133: SOCIAL SECURITY AT 62 VS 70: WAIT 8 YEARS, GET 77% MORE.  Vertical Short (1080x1920) on this film's own world,
A SMALL-TOWN POST OFFICE LOBBY AFTER HOURS (make_board.py textures): dark walnut panelling, banks of brass P.O. box
doors with little glass windows and combination dials, gold leaf lettered on the glass of the service window, sheets
of postage stamps and round postmarks. No USPS or SSA logo anywhere: every stamp, door and postmark is invented.

  THE IDEA    the monthly check is a sheet of stamps, 1 STAMP = 1% OF THE FULL BENEFIT, so the key number is seen at
              true scale: 70 stamps when claimed at 62 against 124 when claimed at 70 (100 at 67 plus three gold rows
              of 8, one per year of waiting), and the 54 extra stamps are 77% of 70. The catch is a wall of 96 P.O.
              boxes, one per month from 62 to 69, whose windows go empty one row a year; the break-even is a running
              total drawn in two lines with their true slopes (0.70 and 1.24) crossing at 80.4.
  THE TYPE    Abril Fatface in gold leaf (figures), Fjalla One (headings, tags), PT Sans Narrow Bold (labels, notes),
              Courier Prime Bold (postmarks, box numbers, the note card). Cream = type; gold leaf = the figures and
              the age-70 claimer; slate blue = the age-62 claimer; red ink = the postmarks. Every figure from facts.py;
              a placeholder until the word is spoken, then the figure lands whole.
  Layout (x: XL / XR columns, y: tops of the rows, y down):
      XL  A hook (R0)          1, 12  | the lobby clock (R0)
      XL  B the postmark (R1)  2      | F what decides it (R1)   11
      XL  C the stamp sheets   3-6    | E the running total (R2) 9, 10
      XL  D the box wall (R3)  7, 8   | (a bank of boxes)
Camera: A -> B -> C (left sheet, right sheet, both) -> D -> E -> F -> wide over the top rows -> A = the frame-0 key;
the last 0.6 s hold it frame by frame (the handheld wobble cancelled, as in 128-132). World units are 4K px at zoom 1;
a vertical frame at zoom z shows 3840/z x 6827/z. Resting frames keep lettering between 8 % and 64 % of the height
and 6 % and 86.5 % of the width; Band redraws the walnut below 65.5 % and a dark fade above 6.1 % (captions, the fixed
lines, the player's icons).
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
BG = (13, 8, 5)
DIM = (4, 2, 1)
CREAM = (246, 236, 214)
CREAM_L = (255, 251, 238)
GOLD = (238, 186, 86)
GOLD_L = (255, 232, 164)
GOLD_D = (150, 98, 30)
BLUE = (128, 182, 226)
BLUE_L = (200, 228, 250)
RED = (226, 72, 62)
RED_L = (255, 150, 128)
MUTE = (200, 184, 160)
INK = (42, 32, 24)
INK_M = (116, 102, 86)
INK_RED = (176, 36, 40)
INK_BLUE = (40, 76, 118)
POST_RED = (184, 40, 44)
PAPER = (240, 230, 208)
BRASS = (204, 158, 82)
BRASS_HI = (255, 230, 164)
BRASS_LO = (110, 76, 32)
WOOD_D = (40, 24, 13)
WOOD_M = (88, 54, 30)
WOOD_L = (140, 92, 54)
GREEN_BK = (34, 78, 58)

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.08, 0.64        # a framed box sits between 8 % and 64 % of the height
LEFT_F, RIGHT_F = 0.06, 0.865    # ... and between 6 % and 86.5 % of the width

# ------------------------------------------------------------------ geography (world px, y down)
XL, XR = -2300.0, 2300.0
RP = 6300.0                                            # row pitch
R0, R1, R2, R3 = 0.0, RP, 2 * RP, 3 * RP
HW = 1700.0                                            # half width of a cluster
DOOR_W, DOOR_H = 250.0, 293.0                          # one P.O. box door on the wall (sprite 256 x 300)


# ------------------------------------------------------------------ helpers (as in films 120-132)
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


def brass_rect(c, res, x0, y0, x1, y1, a=1.0, r=10.0):
    """A brushed-brass bar or frame piece with a lit top edge and a dark lower edge."""
    rr = rrect(x0, y0, x1, y1, r)
    c.save(); c.clipRRect(rr, True)
    pp = skia.Paint(AntiAlias=True); pp.setAlphaf(a)
    tile_rect(c, tex(res, "brass", 512), skia.Rect.MakeLTRB(x0, y0, x1, y1), BOARD.BRASS_W, 0, 0, pp)
    c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1),
               lin(0, y0, 0, y1, [(255, 240, 200, int(90 * a)), (0, 0, 0, 0), (40, 24, 6, int(120 * a))], [0.0, 0.45, 1.0]))
    c.restore()
    c.drawRRect(rr, paint((54, 34, 12), 0.9 * a, stroke=6))


def paper_rect(c, res, x0, y0, x1, y1, a=1.0, r=6.0, tint=None):
    rr = rrect(x0, y0, x1, y1, r)
    c.save(); c.clipRRect(rr, True)
    pp = skia.Paint(AntiAlias=True); pp.setAlphaf(a)
    tile_rect(c, tex(res, "paper", 512), skia.Rect.MakeLTRB(x0, y0, x1, y1), BOARD.PAPER_W, 0, 0, pp)
    if tint:
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), paint(tint, 0.25 * a))
    c.restore()


def pin(c, x, y, r=34, a=1.0):
    c.drawCircle(x + 8, y + 12, r, paint((0, 0, 0), 0.45 * a, blur=10))
    c.drawCircle(x, y, r, rad(x - r * 0.3, y - r * 0.3, r * 1.4, [(255, 238, 190), (196, 150, 70), (96, 64, 22)], [0, 0.5, 1]))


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
    """Type. Light styles on the dark wall ('cream', 'gold', 'blue', 'red', 'mute': a dark halo), 'gilt' (gold leaf as a
    sign-writer lays it on glass: a dark outline, a burnished gradient, a bright edge) or ink on paper ('ink',
    'inkred', 'inkblue', 'inkmute'). Rises in at t_in. A figure may wait in a placeholder (a dashed box with three dots)
    from t_in until t_land, when it lands whole with a small pop and a flash; it never shows any other number."""
    z = 70
    RGB = {"cream": CREAM, "gold": GOLD, "blue": BLUE, "red": RED_L, "mute": MUTE, "gilt": GOLD,
           "ink": INK, "inkred": INK_RED, "inkblue": INK_BLUE, "inkmute": INK_M}
    LIGHT = {"cream": CREAM_L, "gold": GOLD_L, "blue": BLUE_L, "red": (255, 214, 200), "mute": (226, 214, 196),
             "gilt": GOLD_L}

    def __init__(self, text, x, y, size, font="noteb", style="cream", rgb=None, t_in=-5.0, align="center", track=0.02,
                 t_land=None, max_w=None, sound=None, t_out=None, rise=True, glow=None, z=None):
        super().__init__(t_in, t_out, z, True)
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
        desc = 0.22 if any(ch in self.text for ch in "gjpqy,()$") else 0.04
        top = cap_h(res, self.font, s) * (1.12 if any(ch in self.text for ch in "$?%\u201c\"'") else 1.0)
        return x0, self.y - top, x0 + w, self.y + s * desc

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
        if st == "gilt":
            ch = cap_h(res, f, s)
            dtext(c, res, self.text, x + s * 0.02, y + s * 0.035, s, f, paint((0, 0, 0), 0.8 * a, blur=s * 0.05), tr, al)
            dtext(c, res, self.text, x, y, s, f, paint((255, 200, 90), 0.22 * a, blur=s * 0.12), tr, al)
            ol = paint((58, 34, 8), 0.95 * a, stroke=max(4.0, s * 0.045))
            ol.setStrokeJoin(skia.Paint.kRound_Join)
            dtext(c, res, self.text, x, y, s, f, ol, tr, al)
            p = lin(0, y - ch, 0, y + s * 0.02, [(255, 246, 204), (246, 206, 116), (196, 136, 46), (230, 178, 80), (255, 226, 150)],
                    [0.0, 0.3, 0.62, 0.85, 1.0])
            p.setAlphaf(a)
            dtext(c, res, self.text, x, y, s, f, p, tr, al)
            hl = lin(0, y - ch, 0, y - ch * 0.55, [(255, 255, 240, int(120 * a)), (255, 255, 240, 0)])
            dtext(c, res, self.text, x, y, s, f, hl, tr, al)
        elif self.light():
            dtext(c, res, self.text, x, y, s, f, paint((0, 0, 0), 0.85 * a, blur=s * 0.16), tr, al)
            g = self.glow if self.glow is not None else (0.3 if st in ("gold", "red", "blue") else 0.0)
            if g > 0:
                dtext(c, res, self.text, x, y, s, f, paint(self.rgb, g * a, blur=s * 0.1), tr, al)
            ch = cap_h(res, f, s)
            p = lin(0, y - ch, 0, y, [self.LIGHT[st], self.rgb, self.rgb], [0.0, 0.55, 1.0])
            p.setAlphaf(a)
            dtext(c, res, self.text, x, y, s, f, p, tr, al)
        else:
            dtext(c, res, self.text, x, y, s, f, paint(self.rgb, 0.16 * a, blur=s * 0.012), tr, al)
            dtext(c, res, self.text, x, y, s, f, paint(self.rgb, 0.95 * a), tr, al)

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
                mrgb = (206, 192, 170) if self.light() else (140, 126, 106)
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
        if self.shine is not None and self.shine <= t < self.shine + 0.8:
            u = (t - self.shine) / 0.8
            x0, y0, x1, y1 = self.box(res)
            xs = x0 - 600 + (x1 - x0 + 1200) * ease_in_out(u)
            sp = lin(xs - 420, y0, xs + 420, y1, [(255, 250, 230, 0), (255, 252, 240, int(220 * a)), (255, 250, 230, 0)])
            dtext(c, res, self.text, self.x, y, s, self.font, sp, self.track, self.align)
        if flash > 0:
            fr = (255, 255, 255) if self.light() else self.rgb
            dtext(c, res, self.text, self.x, y, s, self.font, paint(fr, 0.4 * flash * a, blur=s * 0.08), self.track, self.align)
        c.restore()


# ------------------------------------------------------------------ the lobby
class Lobby(Board):
    """The ground: the walnut-panelled lobby wall (tiled), darkened a little so brass and type carry the light."""
    z = -100

    def __init__(self):
        super().__init__("walnut.png", BOARD.WALNUT_W)

    def draw(self, c, res, t):
        v = res.view
        c.drawRect(v, paint(BG, 1.0))
        p = skia.Paint(AntiAlias=True)
        p.setAlphaf(0.72)
        tile_rect(c, tex(res, "walnut", 1024), v, BOARD.WALNUT_W, 0, 0, p)


class Pools(It):
    """Warm lamp light falling on the panelling from brass sconces (static pools; each sconce drawn small)."""
    z = -90

    def __init__(self, pts):
        super().__init__(-5.0, None, None, False)
        self.pts = pts
        xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
        self.rect = skia.Rect.MakeLTRB(min(xs) - 4000, min(ys) - 4000, max(xs) + 4000, max(ys) + 4000)

    def bounds(self, res):
        return self.rect

    def draw(self, c, res, t):
        for (x, y, r, k, lamp) in self.pts:
            p = rad(x, y, r, [(255, 196, 120, int(60 * k)), (255, 170, 90, int(26 * k)), (255, 160, 80, 0)], [0.0, 0.55, 1.0])
            p.setBlendMode(skia.BlendMode.kScreen)
            c.drawCircle(x, y, r, p)
            if lamp:                                           # a small brass sconce with a frosted shade
                ly = y - r * 0.32
                brass_rect(c, res, x - 60, ly - 30, x + 60, ly + 160, 1.0, 20)
                shade_p = skia.Path()
                shade_p.moveTo(x - 150, ly + 40); shade_p.lineTo(x + 150, ly + 40)
                shade_p.lineTo(x + 230, ly + 300); shade_p.lineTo(x - 230, ly + 300); shade_p.close()
                c.drawPath(shade_p, lin(0, ly + 40, 0, ly + 300, [(255, 244, 214), (255, 214, 150)]))
                add_glow(c, x, ly + 260, 700, (255, 200, 120), 0.5)


class BoxBank(It):
    """A bank of brass P.O. box doors in a brass-trimmed frame: cols x rows doors from (x0, y0). mail = indices
    (row-major) whose windows show an envelope; dim = how far the bank recedes (decor). wave = (t0, t1): the mail
    windows empty one after another (row by row) between t0 and t1, each with a soft click (sounded per row)."""
    z = 5

    def __init__(self, x0, y0, cols, rows, first=101, mail=(), dim=0.0, wave=None, t_in=-5.0, numbers=True):
        super().__init__(t_in, None, None, True)
        self.x0, self.y0, self.cols, self.rows, self.first = x0, y0, cols, rows, first
        self.mail, self.dim, self.wave, self.numbers = set(mail), dim, wave, numbers
        self.x1, self.y1 = x0 + cols * DOOR_W, y0 + rows * DOOR_H

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, self.y0 - 200, self.x1 + 200, self.y1 + 200)

    def cues(self):
        if not self.wave:
            return []
        t0, t1 = self.wave
        return [("click", t0 + (t1 - t0) * r / max(1, self.rows - 1), 0.35, {}) for r in range(self.rows)]

    def emptied(self, i, t):
        if not self.wave:
            return False
        t0, t1 = self.wave
        r = i // self.cols
        return t >= t0 + (t1 - t0) * r / max(1, self.rows - 1) + 0.012 * (i % self.cols)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t)
        if a <= 0.01:
            return
        m = 46.0
        brass_rect(c, res, self.x0 - m, self.y0 - m, self.x1 + m, self.y1 + m, a, 12)
        c.drawRect(skia.Rect.MakeLTRB(self.x0 - 8, self.y0 - 8, self.x1 + 8, self.y1 + 8), paint((16, 10, 5), a))
        d_e = tex(res, "door_empty", 256)
        d_m = tex(res, "door_mail", 256)
        pp = skia.Paint(AntiAlias=True); pp.setAlphaf(a)
        view = res.view
        fnt = res.font("mono", 30)
        for i in range(self.cols * self.rows):
            r, k = divmod(i, self.cols)
            x, y = self.x0 + k * DOOR_W, self.y0 + r * DOOR_H
            if x > view.right() or x + DOOR_W < view.left() or y > view.bottom() or y + DOOR_H < view.top():
                continue
            img = d_m if (i in self.mail and not self.emptied(i, t)) else d_e
            c.drawImageRect(img, skia.Rect.MakeXYWH(x, y, DOOR_W, DOOR_H), SAMPLING, pp)
            if self.numbers and res.screen_scale * DOOR_W > 110:
                s = str(self.first + i)
                c.drawString(s, x + DOOR_W / 2 - fnt.measureText(s) / 2, y + DOOR_H * 0.62, fnt, paint((236, 214, 170), 0.85 * a))
        if self.dim > 0:
            c.drawRect(skia.Rect.MakeLTRB(self.x0 - m - 4, self.y0 - m - 4, self.x1 + m + 4, self.y1 + m + 4), paint(BG, self.dim * a))


class GlassPane(It):
    """The service window: a pane of dark glass in a brass frame, a few soft reflections on it."""
    z = 8

    def __init__(self, x0, y0, x1, y1, t_in=-5.0):
        super().__init__(t_in, None, None, False)
        self.r = (x0, y0, x1, y1)

    def bounds(self, res):
        x0, y0, x1, y1 = self.r
        return skia.Rect.MakeLTRB(x0 - 300, y0 - 300, x1 + 300, y1 + 300)

    def draw(self, c, res, t):
        x0, y0, x1, y1 = self.r
        m = 110.0
        c.drawRect(skia.Rect.MakeLTRB(x0 - m + 40, y0 - m + 60, x1 + m + 40, y1 + m + 60), paint((0, 0, 0), 0.6, blur=60))
        brass_rect(c, res, x0 - m, y0 - m, x1 + m, y1 + m, 1.0, 16)
        c.drawRect(skia.Rect.MakeLTRB(x0 - 18, y0 - 18, x1 + 18, y1 + 18), paint((70, 46, 16), 1.0))
        g = skia.Rect.MakeLTRB(x0, y0, x1, y1)
        c.drawRect(g, lin(x0, y0, x1, y1, [(22, 22, 22), (12, 12, 13), (20, 19, 18)]))
        c.save(); c.clipRect(g)
        for (fx, w_, al) in ((0.12, 260, 16), (0.2, 90, 22), (0.74, 380, 10)):
            p = skia.Path()
            xa = x0 + (x1 - x0) * fx
            p.moveTo(xa, y1); p.lineTo(xa + 900, y0); p.lineTo(xa + 900 + w_, y0); p.lineTo(xa + w_, y1); p.close()
            c.drawPath(p, paint((255, 250, 240), al / 255))
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y0 + 40), paint((255, 255, 255), 0.05))
        c.restore()


class StampSheet(It):
    """A sheet of postage stamps on its paper, rows of `row`, filling from the bottom up (true scale: one stamp =
    1% of the full benefit). groups = [(count, t0, t1, sprite)]: each group's stamps tear on one by one between t0 and
    t1. ghost = (count, t): a dashed outline of the stamps it would take to reach `count`. glow = (k0, k1, t): stamps
    k0..k1-1 light up (the extra stamps)."""
    z = 20

    def __init__(self, x0, y_base, groups, row=10, pw=118.0, ph=142.0, margin=40.0, ghost=None, glow=None, t_in=-5.0):
        super().__init__(t_in, None, None, True)
        self.x0, self.yb, self.groups, self.row, self.pw, self.ph, self.m = x0, y_base, groups, row, pw, ph, margin
        self.ghost, self.glow = ghost, glow
        self.n = sum(g[0] for g in groups)
        self.times, self.sprites = [], []
        for cnt, t0, t1, spr in groups:
            for k in range(cnt):
                self.times.append(t0 + (t1 - t0) * (k / max(1, cnt - 1)) if cnt > 1 else t0)
                self.sprites.append(spr)

    def pos(self, k):
        r, cc = divmod(k, self.row)
        return self.x0 + self.m + cc * self.pw, self.yb - self.m - (r + 1) * self.ph

    def top_at(self, count):
        rows = math.ceil(count / self.row)
        return self.yb - 2 * self.m - rows * self.ph

    def width(self):
        return 2 * self.m + self.row * self.pw

    def bounds(self, res):
        rows = math.ceil(max(self.n, self.ghost[0] if self.ghost else 0) / self.row)
        return skia.Rect.MakeLTRB(self.x0 - 300, self.yb - rows * self.ph - 400, self.x0 + self.width() + 300, self.yb + 300)

    def cues(self):
        out = []
        for cnt, t0, t1, spr in self.groups:
            if t0 > 0:
                out.append(("ticks", t0, 0.22, {}))
        if self.glow and self.glow[2] > 0:
            out.append(("shimmer", self.glow[2], 0.2, {}))
        return out

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        shown = [k for k in range(self.n) if t >= self.times[k]]
        # the ghost: the stamps it would take to reach the full benefit
        if self.ghost and t >= self.ghost[1]:
            ga = a * min(1.0, (t - self.ghost[1]) / 0.4)
            cnt = self.ghost[0]
            have = len(shown)
            if cnt > have:
                yt = self.top_at(cnt) + self.m
                yh = self.top_at(have) + self.m if have else self.yb - self.m
                p = paint(CREAM, 0.55 * ga, stroke=10)
                p.setPathEffect(skia.DashPathEffect.Make([40, 26], 0))
                c.drawRect(skia.Rect.MakeLTRB(self.x0 + self.m, yt, self.x0 + self.width() - self.m, yh - 4), p)
        if not shown:
            return
        # paper backing: full rows + the last partial row
        n = len(shown)
        full = n // self.row
        rem = n - full * self.row
        x0, x1 = self.x0, self.x0 + self.width()
        ytop_full = self.yb - 2 * self.m - full * self.ph if full else self.yb - self.m
        c.drawRect(skia.Rect.MakeLTRB(x0 + 24, ytop_full - (self.ph if rem else 0) + 40, x1 + 30, self.yb + 44),
                   paint((0, 0, 0), 0.5 * a, blur=36))
        if full:
            paper_rect(c, res, x0, ytop_full, x1, self.yb, a, 8)
        if rem:
            yr = self.yb - 2 * self.m - (full + 1) * self.ph if full else self.yb - 2 * self.m - self.ph
            paper_rect(c, res, x0, yr, x0 + 2 * self.m + rem * self.pw, (ytop_full + self.m) if full else self.yb, a, 8)
        if self.glow and t >= self.glow[2]:
            k0, k1, tg = self.glow
            u = min(1.0, (t - tg) / 0.35)
            for k in range(k0, min(k1, n)):
                x, y = self.pos(k)
                c.drawRect(skia.Rect.MakeXYWH(x - 10, y - 10, self.pw + 20, self.ph + 20), paint((255, 206, 110), 0.30 * u * a, blur=26))
        pp = skia.Paint(AntiAlias=True)
        for k in shown:
            x, y = self.pos(k)
            u = min(1.0, (t - self.times[k]) / 0.12) if self.times[k] > 0 else 1.0
            s = 1.25 - 0.25 * ease_out_cubic(u)
            pp.setAlphaf(a * min(1.0, u * 2.5))
            img = tex(res, self.sprites[k], 128)
            cx_, cy_ = x + self.pw / 2, y + self.ph / 2
            w_, h_ = (self.pw - 4) * s, (self.ph - 4) * s
            c.drawImageRect(img, skia.Rect.MakeXYWH(cx_ - w_ / 2, cy_ - h_ / 2, w_, h_), SAMPLING, pp)


class Dash(It):
    """A dashed gilt rule that draws on from x0 to x1 at y."""
    z = 30

    def __init__(self, x0, x1, y, t_in, dur=0.45, rgb=GOLD_L, width=12.0, dash=(48, 30), t_out=None):
        super().__init__(t_in, t_out, None, True)
        self.x0, self.x1, self.y, self.dur, self.rgb, self.w, self.dash = x0, x1, y, dur, rgb, width, dash

    def bounds(self, res):
        return skia.Rect.MakeLTRB(min(self.x0, self.x1) - 200, self.y - 200, max(self.x0, self.x1) + 200, self.y + 200)

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        a = self.fade(t)
        u = ease_out_cubic(min(1.0, (t - self.t_in) / self.dur)) if self.t_in > 0 else 1.0
        xe = self.x0 + (self.x1 - self.x0) * u
        p = paint((0, 0, 0), 0.6 * a, stroke=self.w * 2.2, blur=6)
        c.drawLine(self.x0, self.y + 6, xe, self.y + 6, p)
        p = paint(self.rgb, 0.95 * a, stroke=self.w)
        p.setPathEffect(skia.DashPathEffect.Make(list(self.dash), 0))
        c.drawLine(self.x0, self.y, xe, self.y, p)


class Underline(It):
    """A gold-leaf (or coloured) underline stroke that draws on left to right at t_in and fades at t_out."""
    z = 71

    def __init__(self, x0, x1, y, t_in, rgb=GOLD_L, width=30.0, t_out=None, dur=0.28):
        super().__init__(t_in, t_out, None, True)
        self.x0, self.x1, self.y, self.rgb, self.w, self.dur = x0, x1, y, rgb, width, dur

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.y - 300, self.x1 + 300, self.y + 300)

    def cues(self):
        return [("marker", self.t_in, 0.25, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        a = self.fade(t)
        if a <= 0.01:
            return
        u = ease_out_cubic(min(1.0, (t - self.t_in) / self.dur))
        xe = self.x0 + (self.x1 - self.x0) * u
        p = paint((0, 0, 0), 0.6 * a, stroke=self.w * 1.8, blur=8)
        p.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawLine(self.x0, self.y + 8, xe, self.y + 8, p)
        p = paint(self.rgb, a, stroke=self.w)
        p.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawLine(self.x0, self.y, xe, self.y, p)


class Bracket(It):
    """A gilt bracket from (x, y0) to (x, y1), opening to the left, drawing on at t_in."""
    z = 31

    def __init__(self, x, y0, y1, t_in, arm=90.0, width=16.0):
        super().__init__(t_in, None, None, True)
        self.x, self.y0, self.y1, self.arm, self.w = x, y0, y1, arm, width

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 400, min(self.y0, self.y1) - 300, self.x + 400, max(self.y0, self.y1) + 300)

    def cues(self):
        return [("slide", self.t_in, 0.2, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        u = ease_out_cubic(min(1.0, (t - self.t_in) / 0.4))
        ym = (self.y0 + self.y1) / 2
        h = (self.y1 - self.y0) / 2 * u
        p = skia.Path()
        p.moveTo(self.x - self.arm, ym - h); p.lineTo(self.x, ym - h); p.lineTo(self.x, ym + h); p.lineTo(self.x - self.arm, ym + h)
        p.moveTo(self.x, ym); p.lineTo(self.x + self.arm * 0.6, ym)
        c.drawPath(p, paint((0, 0, 0), 0.6, stroke=self.w * 2.4, blur=6))
        c.drawPath(p, paint(GOLD_L, 1.0, stroke=self.w))


class Envelope(It):
    """A cream envelope, slightly turned: back-flap creases, a stamp at the top right, grey rows of a return address."""
    z = 12

    def __init__(self, x, y, w, h, rot=-1.5, t_in=-5.0):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.w, self.h, self.rot = x, y, w, h, rot

    def bounds(self, res):
        r = max(self.w, self.h) * 0.62
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def cues(self):
        return [("slide", self.t_in, 0.3, {})] if self.t_in > 0 else []

    def local(self, fx, fy):
        """World point of the envelope's fraction (fx, fy) (0..1 from the top left), rotation included."""
        dx, dy = (fx - 0.5) * self.w, (fy - 0.5) * self.h
        r = math.radians(self.rot)
        return self.x + dx * math.cos(r) - dy * math.sin(r), self.y + dx * math.sin(r) + dy * math.cos(r)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.25)
        if a <= 0.01:
            return
        dy = 0.0 if self.t_in <= 0 else 260 * (1 - ease_out_cubic(min(1.0, (t - self.t_in) / 0.35)))
        w, h = self.w, self.h
        c.save(); c.translate(self.x, self.y + dy); c.rotate(self.rot)
        c.drawRect(skia.Rect.MakeLTRB(-w / 2 + 40, -h / 2 + 60, w / 2 + 40, h / 2 + 60), paint((0, 0, 0), 0.55 * a, blur=50))
        paper_rect(c, res, -w / 2, -h / 2, w / 2, h / 2, a, 10, tint=(236, 220, 186))
        crease = paint((120, 100, 70), 0.22 * a, stroke=6)
        c.drawLine(-w / 2, h / 2, -w * 0.12, -h * 0.02, crease)
        c.drawLine(w / 2, h / 2, w * 0.12, -h * 0.02, crease)
        # the stamp, top right
        sw, sh = w * 0.095, w * 0.095 * 154 / 128
        sp = skia.Paint(AntiAlias=True); sp.setAlphaf(a)
        c.drawImageRect(tex(res, "stamp_plain", 128), skia.Rect.MakeXYWH(w / 2 - sw - w * 0.05, -h / 2 + h * 0.07, sw, sh), SAMPLING, sp)
        # return address rows, top left
        for k, ln in enumerate((0.28, 0.22, 0.25)):
            yy = -h / 2 + h * (0.11 + 0.07 * k)
            c.drawRoundRect(skia.Rect.MakeLTRB(-w / 2 + w * 0.05, yy, -w / 2 + w * (0.05 + ln), yy + h * 0.03), 8, 8,
                            paint((150, 136, 112), 0.55 * a))
        c.restore()


class Postmark(It):
    """A round postmark slammed on in ink: a double ring with text set round it, a big centre figure and (wavy=True)
    wavy cancellation lines to its right. paper=True puts a round cream paper seal behind it (for brass or wood)."""
    z = 40

    def __init__(self, x, y, r, ring, centre, t_in, rgb=POST_RED, rot=-8.0, wavy=True, paper=False, csize=None,
                 cfont="fig", sound=True):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.r, self.ring, self.centre, self.rgb, self.rot = x, y, r, ring, centre, rgb, rot
        self.wavy, self.paper, self.csize, self.cfont, self.sound = wavy, paper, csize, cfont, sound

    def bounds(self, res):
        r = self.r * 3.2
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def cues(self):
        return [("stamp", self.t_in, 1.0, {})] if (self.t_in > 0 and self.sound) else []

    def shakes(self):
        return [(self.t_in + 0.08, 9, 0.28)] if self.t_in > 0 else []

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        u = min(1.0, (t - self.t_in) / 0.13) if self.t_in > 0 else 1.0
        a = self.fade(t) * min(1.0, u * 3)
        s = 1.6 - 0.6 * ease_out_cubic(u)
        r = self.r
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot); c.scale(s, s)
        if self.paper:
            c.drawCircle(30, 50, r * 1.18, paint((0, 0, 0), 0.55 * a, blur=40))
            c.save(); c.clipPath(skia.Path().addCircle(0, 0, r * 1.18), True)
            paper_rect(c, res, -r * 1.2, -r * 1.2, r * 1.2, r * 1.2, a, 0, tint=(236, 220, 186))
            c.restore()
            pin(c, 0, -r * 1.06, 30, a)
        ext = r * (2.6 if self.wavy else 1.1)
        c.saveLayerAlpha(skia.Rect.MakeLTRB(-r * 1.1, -r * 1.1, ext + r * 0.2, r * 1.1), int(235 * a))
        ink = paint(self.rgb, 1.0, stroke=r * 0.045)
        c.drawCircle(0, 0, r, ink)
        c.drawCircle(0, 0, r * 0.66, paint(self.rgb, 1.0, stroke=r * 0.03))
        # ring text
        fs = r * 0.2
        f = res.font("mono", fs)
        txt = self.ring
        widths = f.getWidths(f.textToGlyphs(txt))
        total = sum(widths)
        rr = r * 0.76
        circ = 2 * math.pi * rr
        gap = max(0.0, (circ - total) / len(txt))
        ang = -90.0 - 0.0
        for ch, wd in zip(txt, widths):
            step = (wd + gap) / rr * 180 / math.pi
            c.save(); c.rotate(ang + step / 2 + 90); c.translate(0, -rr)
            c.drawString(ch, -wd / 2, fs * 0.36, f, paint(self.rgb, 1.0))
            c.restore()
            ang += step
        cs = self.csize or r * 0.62
        cw = tw(res, self.centre, cs, self.cfont, 0.0)
        cs = min(cs, cs * r * 1.12 / max(1.0, cw))
        dtext(c, res, self.centre, 0, cap_h(res, self.cfont, cs) / 2, cs, self.cfont, paint(self.rgb, 1.0), 0.0, "center")
        if self.wavy:
            for k in range(5):
                yy = -r * 0.5 + k * r * 0.25
                p = skia.Path(); p.moveTo(r * 1.15, yy)
                for j in range(60):
                    xx = r * 1.15 + j * (ext - r * 1.15) / 59
                    p.lineTo(xx, yy + r * 0.06 * math.sin(xx / r * 7.0))
                c.drawPath(p, paint(self.rgb, 1.0, stroke=r * 0.035))
        wp = skia.Paint(); wp.setBlendMode(skia.BlendMode.kDstOut)
        c.drawImageRect(res.wear(), skia.Rect.MakeLTRB(-r * 1.1, -r * 1.1, ext + r * 0.2, r * 1.1), SAMPLING, wp)
        c.restore()
        c.restore()


class TagBar(It):
    """A label bar that wipes on (a red enamel tag with cream type, or brass with dark type)."""
    z = 72

    def __init__(self, text, x, y, size, t_in, rgb=(150, 30, 28), ink=CREAM_L, rot=-2.0, font="head", brass=False):
        super().__init__(t_in, None, None, True)
        self.text, self.x, self.y, self.size, self.rgb, self.inkc, self.rot, self.font, self.brass = text, x, y, size, rgb, ink, rot, font, brass

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 3000, self.y - 900, self.x + 3000, self.y + 900)

    def cues(self):
        return [("snip", self.t_in, 0.25, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        a = self.fade(t)
        if t < self.t_in or a <= 0.01:
            return
        u = ease_out_cubic(min(1.0, (t - self.t_in) / 0.3)) if self.t_in > 0 else 1.0
        s = self.size
        w = tw(res, self.text, s, self.font, 0.06) + s * 0.9
        h = s * 1.35
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        c.save(); c.clipRect(skia.Rect.MakeLTRB(-w / 2 - 40, -h, -w / 2 + (w + 80) * u, h))
        c.drawRect(skia.Rect.MakeLTRB(-w / 2 + 30, -h / 2 + 50, w / 2 + 30, h / 2 + 50), paint((0, 0, 0), 0.55 * a, blur=s * 0.15))
        if self.brass:
            brass_rect(c, res, -w / 2, -h / 2, w / 2, h / 2, a, 12)
        else:
            c.drawRoundRect(skia.Rect.MakeLTRB(-w / 2, -h / 2, w / 2, h / 2), 14, 14, paint(self.rgb, a))
            c.drawRoundRect(skia.Rect.MakeLTRB(-w / 2 + 16, -h / 2 + 16, w / 2 - 16, h / 2 - 16), 8, 8, paint(CREAM, 0.5 * a, stroke=5))
        dtext(c, res, self.text, 0, cap_h(res, self.font, s) / 2, s, self.font, paint(self.inkc, a), 0.06, "center")
        c.restore()
        c.restore()


class NoteCard(It):
    """A cream note card pinned at the top, turned a little; rows of ink type, each typed on at its own time."""
    z = 60

    def __init__(self, x, y, w, h, rows, t_in, rot=-2.0, size=170.0, font="noteb"):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.w, self.h, self.rows, self.rot, self.size, self.font = x, y, w, h, rows, rot, size, font

    def bounds(self, res):
        r = max(self.w, self.h)
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def cues(self):
        out = [("slide", self.t_in, 0.3, {})] if self.t_in > 0 else []
        return out + [("click", tr, 0.2, {}) for _, tr, _ in self.rows if tr > 0]

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        a = self.fade(t) * min(1.0, (t - self.t_in) / 0.25)
        dy = -200 * (1 - ease_out_cubic(min(1.0, (t - self.t_in) / 0.3)))
        w, h = self.w, self.h
        c.save(); c.translate(self.x, self.y + dy); c.rotate(self.rot)
        c.drawRect(skia.Rect.MakeLTRB(-w / 2 + 30, -h / 2 + 50, w / 2 + 30, h / 2 + 50), paint((0, 0, 0), 0.55 * a, blur=40))
        paper_rect(c, res, -w / 2, -h / 2, w / 2, h / 2, a, 6)
        c.drawLine(-w / 2 + 40, -h / 2 + 150, w / 2 - 40, -h / 2 + 150, paint((190, 70, 60), 0.5 * a, stroke=5))
        for txt, tr, style in self.rows:
            if t < tr:
                continue
            u = min(1.0, (t - tr) / 0.25)
            k = self.rows.index((txt, tr, style))
            yy = -h / 2 + 135 + (k + 0.0) * (h - 150) / len(self.rows) + self.size * 0.9
            s = min(self.size, (w - 120) / max(1e-6, tw(res, txt, 1000, self.font, 0.03)) * 1000)
            rgb = INK_RED if style == "red" else INK
            dtext(c, res, txt, -w / 2 + 60, yy, s, self.font, paint(rgb, 0.95 * a * u), 0.03, "left")
        pin(c, 0, -h / 2 + 50, 34, a)
        c.restore()


class Chart(It):
    """The running total, drawn as the voice adds the checks up: two lines with their true slopes (claimed at 62:
    0.70 a year from 62; claimed at 70: 0 until 70, then 1.24 a year), on a true age axis from 62 to 90. The heads
    move together in age, so they cross at 80.4 when the voice says 'eighty'. A ring marks the crossing."""
    z = 25

    def __init__(self, x0, y0, x1, y1, t0, t1, t_cross, a0=62.0, a1=90.0, vmax=26.0):
        super().__init__(t0 - 0.4, None, None, True)
        self.x0, self.y0, self.x1, self.y1 = x0, y0, x1, y1
        self.t0, self.t1, self.tc, self.a0, self.a1, self.vmax = t0, t1, t_cross, a0, a1, vmax

    def X(self, age):
        return self.x0 + (age - self.a0) / (self.a1 - self.a0) * (self.x1 - self.x0)

    def Y(self, v):
        return self.y1 - v / self.vmax * (self.y1 - self.y0)

    @staticmethod
    def early(age):
        return max(0.0, F.PCT_62 / 100 * (age - F.EARLY_AGE))

    @staticmethod
    def late(age):
        return max(0.0, F.PCT_70 / 100 * (age - F.MAX_AGE))

    def head_age(self, t):
        u = min(1.0, max(0.0, (t - self.t0) / (self.t1 - self.t0)))
        return self.a0 + (self.a1 - self.a0) * u

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 600, self.y0 - 600, self.x1 + 600, self.y1 + 900)

    def cues(self):
        return [("pencil", self.t0, 0.35, {"dur": min(3.0, self.t1 - self.t0)}), ("pop", self.tc, 0.5, {})]

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.4)
        if a <= 0.01:
            return
        x0, y0, x1, y1 = self.x0, self.y0, self.x1, self.y1
        grid = paint(CREAM, 0.10 * a, stroke=5)
        for age in (70, 80, 90):
            c.drawLine(self.X(age), y0, self.X(age), y1, grid)
        c.drawLine(x0, y1, x1 + 60, y1, paint(CREAM, 0.85 * a, stroke=12))
        c.drawLine(x0, y0 - 40, x0, y1, paint(CREAM, 0.85 * a, stroke=12))
        for age in (62, 70, 80, 90):
            c.drawLine(self.X(age), y1, self.X(age), y1 + 50, paint(CREAM, 0.85 * a, stroke=10))
        ha = self.head_age(t)
        if t < self.t0:
            return
        for fn, rgb, wd in ((self.early, BLUE, 30), (self.late, GOLD, 34)):
            p = skia.Path()
            n = max(2, int((ha - self.a0) * 6) + 2)
            for j in range(n):
                age = self.a0 + (ha - self.a0) * j / (n - 1)
                x, y = self.X(age), self.Y(fn(age)) - (8 if fn is self.late and age <= F.MAX_AGE else 0)
                (p.moveTo if j == 0 else p.lineTo)(x, y)
            c.drawPath(p, paint((0, 0, 0), 0.55 * a, stroke=wd * 2.0, blur=8))
            c.drawPath(p, paint(rgb, 0.35 * a, stroke=wd * 2.2, blur=14))
            lp = paint(rgb, a, stroke=wd)
            lp.setStrokeCap(skia.Paint.kRound_Cap); lp.setStrokeJoin(skia.Paint.kRound_Join)
            c.drawPath(p, lp)
            if ha < self.a1:
                hx, hy = self.X(ha), self.Y(fn(ha))
                add_glow(c, hx, hy, 160, rgb, 0.6 * a)
                c.drawCircle(hx, hy, wd * 0.9, paint(CREAM_L, a))
        if t >= self.tc:
            u = min(1.0, (t - self.tc) / 0.3)
            cx_, cy_ = self.X(F.BREAKEVEN), self.Y(self.early(F.BREAKEVEN))
            dp = paint(CREAM, 0.7 * a * u, stroke=8)
            dp.setPathEffect(skia.DashPathEffect.Make([30, 22], 0))
            c.drawLine(cx_, cy_ + 120, cx_, y1, dp)
            rr = 150 * (1.5 - 0.5 * ease_out_cubic(u))
            c.drawCircle(cx_, cy_, rr, paint((0, 0, 0), 0.5 * a * u, stroke=34, blur=8))
            c.drawCircle(cx_, cy_, rr, paint(CREAM_L, 0.95 * a * u, stroke=16))


class SortCase(It):
    """A walnut sorting case of three pigeonholes, brass label holders under them. A letter drops into each hole at
    its time: kinds 'pulse' (a card with a heartbeat line), 'book' (a savings passbook), 'photo' (a postcard: P01)."""
    z = 15

    def __init__(self, x0, y0, x1, y1, slots, t_in=-5.0):
        super().__init__(t_in, None, None, True)
        self.x0, self.y0, self.x1, self.y1, self.slots = x0, y0, x1, y1, slots     # slots: [(kind, t)]

    def hole(self, k):
        n = len(self.slots)
        m, g = 90.0, 70.0
        w = (self.x1 - self.x0 - 2 * m - (n - 1) * g) / n
        hx0 = self.x0 + m + k * (w + g)
        return hx0, self.y0 + m, hx0 + w, self.y1 - 420

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 400, self.y0 - 1400, self.x1 + 400, self.y1 + 400)

    def cues(self):
        return [("slide", tk, 0.45, {}) for _, tk in self.slots if tk > 0]

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t)
        if a <= 0.01:
            return
        x0, y0, x1, y1 = self.x0, self.y0, self.x1, self.y1
        c.drawRect(skia.Rect.MakeLTRB(x0 + 50, y0 + 70, x1 + 50, y1 + 70), paint((0, 0, 0), 0.6 * a, blur=60))
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), lin(0, y0, 0, y1, [WOOD_L, WOOD_M, WOOD_D], [0, 0.2, 1]))
        pp = skia.Paint(AntiAlias=True); pp.setAlphaf(0.5 * a)
        c.save(); c.clipRect(skia.Rect.MakeLTRB(x0, y0, x1, y1))
        tile_rect(c, tex(res, "walnut", 1024), skia.Rect.MakeLTRB(x0, y0, x1, y1), BOARD.WALNUT_W * 0.6, 0, 0, pp)
        c.restore()
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y0 + 30), paint((255, 220, 170), 0.18 * a))
        for k, (kind, tk) in enumerate(self.slots):
            hx0, hy0, hx1, hy1 = self.hole(k)
            c.drawRect(skia.Rect.MakeLTRB(hx0, hy0, hx1, hy1), lin(0, hy0, 0, hy1, [(10, 6, 3), (34, 22, 12)]))
            c.drawRect(skia.Rect.MakeLTRB(hx0, hy0, hx1, hy0 + 90), paint((0, 0, 0), 0.5 * a, blur=30))
            # the letter, dropping in from above
            if t >= tk:
                u = min(1.0, (t - tk) / 0.42)
                e = ease_out_back(u, 1.2)
                lw, lh = (hx1 - hx0) * 0.80, (hy1 - hy0) * 0.86
                cx_ = (hx0 + hx1) / 2
                yb = hy1 - 30
                yoff = -1200 * (1 - e)
                la = a * min(1.0, u * 3)
                c.save()
                c.clipRect(skia.Rect.MakeLTRB(hx0 - 400, y0 - 1600, hx1 + 400, hy1))
                c.translate(cx_, yb - lh / 2 + yoff); c.rotate((k - 1) * 1.6)
                self.letter(c, res, kind, lw, lh, la)
                c.restore()
            # brass label holder
            ly0 = y1 - 370
            brass_rect(c, res, hx0 + 20, ly0, hx1 - 20, ly0 + 300, a, 12)
            paper_rect(c, res, hx0 + 55, ly0 + 32, hx1 - 55, ly0 + 268, a, 4)

    def letter(self, c, res, kind, w, h, a):
        c.drawRect(skia.Rect.MakeLTRB(-w / 2 + 20, -h / 2 + 30, w / 2 + 20, h / 2 + 30), paint((0, 0, 0), 0.5 * a, blur=30))
        if kind == "photo":
            paper_rect(c, res, -w / 2, -h / 2, w / 2, h / 2, a, 4, tint=(255, 255, 255))
            img = res.image("P01", 1800)
            m = w * 0.06
            iw, ih = w - 2 * m, h - 2 * m - w * 0.10
            sw, sh = img.width(), img.height()
            k = max(iw / sw, ih / sh)
            src_w, src_h = iw / k, ih / k
            src = skia.Rect.MakeXYWH((sw - src_w) / 2, (sh - src_h) * 0.35, src_w, src_h)
            pp = skia.Paint(AntiAlias=True); pp.setAlphaf(a)
            c.drawImageRect(img, src, skia.Rect.MakeXYWH(-iw / 2, -h / 2 + m, iw, ih), SAMPLING, pp)
        elif kind == "pulse":
            paper_rect(c, res, -w / 2, -h / 2, w / 2, h / 2, a, 6)
            for k in range(6):
                yy = -h / 2 + h * (0.12 + 0.13 * k)
                c.drawLine(-w / 2 + 50, yy, w / 2 - 50, yy, paint((150, 180, 200), 0.35 * a, stroke=4))
            p = skia.Path()
            ym = -h * 0.05
            pts = [(-0.42, 0), (-0.18, 0), (-0.1, -0.05), (-0.04, 0.06), (0.02, -0.30), (0.08, 0.16), (0.14, 0), (0.42, 0)]
            for j, (fx, fy) in enumerate(pts):
                (p.moveTo if j == 0 else p.lineTo)(fx * w, ym + fy * h)
            pk = paint((200, 40, 44), a, stroke=w * 0.035)
            pk.setStrokeJoin(skia.Paint.kRound_Join); pk.setStrokeCap(skia.Paint.kRound_Cap)
            c.drawPath(p, pk)
            hx, hy, hs = 0.0, h * 0.3, w * 0.13                         # a small heart
            hp = skia.Path()
            hp.moveTo(hx, hy + hs * 0.9)
            hp.cubicTo(hx - hs * 1.6, hy - hs * 0.2, hx - hs * 0.6, hy - hs * 1.3, hx, hy - hs * 0.45)
            hp.cubicTo(hx + hs * 0.6, hy - hs * 1.3, hx + hs * 1.6, hy - hs * 0.2, hx, hy + hs * 0.9)
            c.drawPath(hp, paint((200, 40, 44), a))
        else:                                                           # a savings passbook
            c.drawRoundRect(skia.Rect.MakeLTRB(-w / 2, -h / 2, w / 2, h / 2), 18, 18,
                            lin(0, -h / 2, 0, h / 2, [shade(GREEN_BK, 1.3), GREEN_BK, shade(GREEN_BK, 0.7)]))
            c.drawRoundRect(skia.Rect.MakeLTRB(-w / 2 + 40, -h / 2 + 40, w / 2 - 40, h / 2 - 40), 10, 10,
                            paint((226, 190, 110), 0.85 * a, stroke=8))
            c.drawRect(skia.Rect.MakeLTRB(-w / 2 + 6, -h / 2, -w / 2 + 40, h / 2), paint((0, 0, 0), 0.25 * a))
            for k, wf in enumerate((0.5, 0.36)):
                yy = -h * 0.12 + k * h * 0.1
                c.drawRoundRect(skia.Rect.MakeLTRB(-w * wf / 2, yy, w * wf / 2, yy + h * 0.035), 6, 6, paint((226, 190, 110), 0.8 * a))
            r_ = w * 0.13
            c.drawCircle(0, h * 0.22, r_, paint((226, 190, 110), 0.85 * a, stroke=8))
            c.drawCircle(0, h * 0.22, r_ * 0.35, paint((226, 190, 110), 0.85 * a))


class Clock(It):
    """The lobby clock: a brass bezel, a cream dial with minute marks, black hands. The second hand ticks a whole
    turn over the film (one tick per film-second, give or take), so the last frame matches the first."""
    z = 10

    def __init__(self, x, y, r, dur):
        super().__init__(-5.0, None, None, False)
        self.x, self.y, self.r, self.dur = x, y, r, dur
        self.n = max(1, round(dur))

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.r * 1.5, self.y - self.r * 1.5, self.x + self.r * 1.5, self.y + self.r * 1.5)

    def draw(self, c, res, t):
        x, y, r = self.x, self.y, self.r
        c.drawCircle(x + 40, y + 60, r * 1.1, paint((0, 0, 0), 0.6, blur=60))
        c.drawCircle(x, y, r * 1.1, lin(0, y - r, 0, y + r, [BRASS_HI, BRASS, BRASS_LO]))
        c.drawCircle(x, y, r * 0.98, paint((60, 38, 12), 1.0, stroke=14))
        paper_rect(c, res, x - r, y - r, x + r, y + r, 1.0, r)
        c.drawCircle(x, y, r * 0.97, paint((0, 0, 0), 0.18, stroke=r * 0.06, blur=20))
        for k in range(60):
            ang = 2 * math.pi * k / 60
            r0 = r * (0.80 if k % 5 == 0 else 0.86)
            c.drawLine(x + math.sin(ang) * r0, y - math.cos(ang) * r0, x + math.sin(ang) * r * 0.91,
                       y - math.cos(ang) * r * 0.91, paint(INK, 0.9, stroke=r * (0.022 if k % 5 == 0 else 0.008)))
        for hr in range(1, 13):
            ang = 2 * math.pi * hr / 12
            s_ = r * 0.17
            dtext(c, res, str(hr), x + math.sin(ang) * r * 0.66, y - math.cos(ang) * r * 0.66 + cap_h(res, "fig", s_) / 2,
                  s_, "fig", paint(INK, 0.92), 0.0, "center")

        def hand(ang_deg, ln, wd, rgb):
            ang = math.radians(ang_deg)
            c.drawLine(x - math.sin(ang) * ln * 0.15, y + math.cos(ang) * ln * 0.15, x + math.sin(ang) * ln,
                       y - math.cos(ang) * ln, paint(rgb, 1.0, stroke=wd))
        c.save(); c.translate(14, 20)
        hand(209, r * 0.5, r * 0.06, (0, 0, 0)); hand(348, r * 0.74, r * 0.04, (0, 0, 0))
        c.restore()
        hand(209, r * 0.5, r * 0.06, INK)                                  # nearly 7 o'clock
        hand(348, r * 0.74, r * 0.04, INK)
        k = math.floor(t / self.dur * self.n + 1e-6)
        hand(360.0 * k / self.n, r * 0.82, r * 0.012, (170, 34, 30))
        c.drawCircle(x, y, r * 0.04, paint((170, 34, 30), 1.0))


# ------------------------------------------------------------------ frame furniture
class Band(Item):
    """Bottom (top=False): from y down, the walnut again (world-anchored), darkened, so the captions and the fixed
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
        pp.setAlphaf(0.55)
        tile_rect(c, tex(res, "walnut", 1024), res.view, BOARD.WALNUT_W, 0, 0, pp)
        c.restore()
        if not self.top:
            c.drawRect(r, lin(0, y0, 0, H, [(0, 0, 0, 70), (0, 0, 0, 50), (0, 0, 0, 170)], [0.0, 0.3, 1.0]))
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
        fs = min([H * self.fs] + [fit(res, s, 0.78 * W, "noteb", 0.03) for s in self.lines])
        for i, s in enumerate(self.lines):
            x, y = 0.465 * W, H * (self.fy + i * self.gap)
            dtext(c, res, s, x, y, fs, "noteb", paint((0, 0, 0), 0.85, blur=fs * 0.25), 0.03, "center")
            dtext(c, res, s, x, y, fs, "noteb", paint((226, 216, 200), 0.92), 0.03, "center")
        c.restore()


# ------------------------------------------------------------------ build
def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    BOARD.make()
    res0 = doc.res()
    look = dict(board="walnut.png", bg=BG, grade=(1.03, 1.0, 0.95), grain=0.022, glow=0.3, vignette=0.6, curve=0.2, dim=DIM)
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

    world = Lobby()
    film.items[film.items.index(film.board)] = world
    film.board = world
    hold0 = math.ceil((dur - 0.6) * 30) / 30                     # the last 0.6 s hold the frame-0 key

    # ------------------------------------------------------------ word times
    t1_month, t1_gap, t1_sec = W(1, "month"), W(1, "gap"), W(1, "Security")
    t1_sixty, t1_seventy = W(1, "sixty-two"), W(1, "seventy.")
    t2_born, t2_nine, t2_full, t2_sixty = W(2, "Born"), W(2, "nineteen"), W(2, "full"), W(2, "sixty-seven")
    t3_claim, t3_seventy, t3_full, t3_life = W(3, "Claim"), W(3, "seventy"), W(3, "full"), W(3, "life")
    t4_wait, t4_sixty, t4_year, t4_adds, t4_eight = W(4, "Wait"), W(4, "sixty"), W(4, "year"), W(4, "adds"), W(4, "eight")
    t5_seventy, t5_hund = W(5, "seventy"), W(5, "hundred")
    t6_hund, t6_div, t6_seventy, t6_one, t6_seven2 = W(6, "hundred"), W(6, "divided"), W(6, "seventy"), W(6, "one"), W(6, "seven.")
    t7_why, t7_wait = W(7, "why"), W(7, "wait")
    t8_those, t8_eight, t8_coll, t8_noth = W(8, "those"), W(8, "eight"), W(8, "collect"), W(8, "nothing")
    t9_add, t9_check, t9_wait, t9_ahead, t9_eighty = W(9, "Add"), W(9, "check"), W(9, "waiting"), W(9, "ahead"), W(9, "eighty")
    t10_simple, t10_cost, t10_int = W(10, "simple"), W(10, "cost"), W(10, "interest")
    t11_right, t11_health, t11_sav, t11_spouse = W(11, "right"), W(11, "health"), W(11, "savings"), W(11, "spouse")
    t11_dep = W(11, "depends")
    t12_know = W(12, "know")

    # ============================================================ the lobby: lamp pools, sconces, decor banks, clock
    pools = []
    for (x, y) in ((XL, R0 + 1500), (XL, R1 + 1500), (XL, R2 + 2200), (XL, R3 + 2000),
                   (XR, R0 + 1500), (XR, R1 + 1500), (XR, R2 + 2200), (XR, R3 + 2000)):
        pools.append((x, y, 3800.0, 1.0, False))
    add(Pools(pools))
    # decor banks between the clusters (they recede: dim)
    add(BoxBank(XL - 13 * DOOR_W / 2, R0 + 4750, 13, 3, first=201, mail={1, 4, 9, 15, 20, 27, 31, 36}, dim=0.45))
    add(BoxBank(XL - 13 * DOOR_W / 2, R1 + 3550, 13, 7, first=301, mail={2, 7, 11, 18, 24, 30, 41, 49, 55, 62, 70, 77, 85}, dim=0.45))
    add(BoxBank(XL - 13 * DOOR_W / 2, R2 + 5050, 13, 3, first=401, mail={3, 8, 16, 22, 29, 33}, dim=0.45))
    add(BoxBank(XL - 13 * DOOR_W / 2, R3 + 4500, 13, 6, first=601, mail={5, 12, 19, 26, 40, 51, 60, 66}, dim=0.45))
    add(BoxBank(XR - 13 * DOOR_W / 2, R0 + 3250, 13, 4, first=101, mail={0, 6, 10, 17, 23, 28, 37, 44}, dim=0.4))
    add(BoxBank(XR - 13 * DOOR_W / 2, R1 + 3950, 13, 6, first=501, mail={4, 9, 14, 21, 35, 40, 52, 58, 67}, dim=0.45))
    add(BoxBank(XR - 13 * DOOR_W / 2, R2 + 4950, 13, 11, first=701, mail={1, 8, 13, 20, 27, 34, 46, 53, 60, 75, 82, 99, 110, 121, 130}, dim=0.45))
    add(Clock(XR, R0 + 1500, 1050.0, dur))

    # ============================================================ A: the hook (frame 0, lines 1 and 12)
    xa = XL
    pane = (xa - HW + 60, R0 + 40, xa + HW - 60, R0 + 2950)
    add(GlassPane(*pane))
    lab("SOCIAL SECURITY", xa, R0 + 400, 300, "head", "cream", track=0.12, max_w=3000)
    n77 = lab(F.MORE_TXT, xa, R0 + 1880, 1450, "fig", "gilt", track=0.0, max_w=3000)
    n77.shine = t1_month - 0.1
    lab("MORE EVERY MONTH", xa, R0 + 2470, 400, "head", "cream", track=0.06, max_w=3000)
    lab(F.AARP_DATE_TXT + "  \u00b7  " + F.SSA_DATE_TXT, xa, R0 + 2790, 160, "noteb", "mute", track=0.05, max_w=3000)
    q1 = lab("CLAIM AT " + F.AGE62_TXT, xa, R0 + 3620, 560, "head", "cream", track=0.03, max_w=3300)
    q2 = lab("OR AT " + F.AGE70_TXT + "?", xa, R0 + 4260, 560, "head", "gold", track=0.03, max_w=3300)
    for q, pre, num, tq, rgb in ((q1, "CLAIM AT ", F.AGE62_TXT, t1_sixty, BLUE), (q2, "OR AT ", F.AGE70_TXT, t1_seventy, GOLD_L)):
        s_ = q.sz(res0)
        x_l = q.x - q.width(res0) / 2
        u0 = x_l + tw(res0, pre, s_, q.font, q.track)
        u1 = x_l + tw(res0, pre + num, s_, q.font, q.track) - s_ * q.track
        add(Underline(u0, u1, q.y + 75, tq - 0.05, rgb=rgb, width=34, t_out=E(1) + 0.35))
    a_bot = R0 + 4330

    # ============================================================ B: the postmark (line 2)
    xb = XL
    yb = R1
    lab("AGE FOR YOUR FULL BENEFIT", xb, yb + 330, 330, "head", "cream", t_in=L(2) - 0.1, track=0.05, max_w=2850)
    env = add(Envelope(xb, yb + 1680, 3200, 1950, rot=-1.5, t_in=L(2) - 0.25))
    ax_, ay_ = env.local(0.08, 0.80)
    lab(F.BORN_TXT, ax_, ay_, 230, "mono", "ink", align="left", t_in=L(2) - 0.1, t_land=t2_nine, track=0.0, max_w=2000)
    add(Postmark(*env.local(0.40, 0.42), 560, "FULL BENEFIT AGE \u2022 SSA \u2022 ", F.AGE67_TXT, t2_sixty - 0.04,
                 rot=-9.0, wavy=True))
    lab(F.SSA_DATE_TXT, xb, yb + 3020, 175, "noteb", "mute", t_in=t2_sixty + 0.3, track=0.05, max_w=3300)

    # ============================================================ C: the stamp sheets (lines 3-6)
    xc = XL
    yc = R2
    base = yc + 3300
    pw_, ph_, mg = 118.0, 142.0, 40.0
    sheet_w = 2 * mg + 10 * pw_
    xl0 = xc - 1600
    xr0 = xc + 1600 - sheet_w
    lab(F.STAMP_KEY_TXT, xc, yc + 240, 200, "noteb", "mute", t_in=L(4) - 0.2, track=0.05, max_w=3300)
    key1, key2 = F.STAMP_KEY_TXT.split(" OF ")                    # line 3 only: the key beside the first sheet
    lab(key1, xc - 1600, yc + 1300, 300, "head", "gold", align="left", t_in=L(3) - 0.2, track=0.04, max_w=1700,
        t_out=L(4) - 0.3)
    lab("OF " + key2, xc - 1600, yc + 1530, 190, "noteb", "cream", align="left", t_in=L(3) - 0.1, track=0.05, max_w=1700,
        t_out=L(4) - 0.3)
    left = add(StampSheet(xl0, base, [(F.STAMPS_62, t3_claim + 0.1, t3_seventy - 0.05, "stamp_blue")], pw=pw_, ph=ph_,
                          margin=mg, ghost=(F.STAMPS_FRA, t3_full), t_in=L(3) - 0.2))
    gold_t = [t4_year - 0.05, t4_adds - 0.05, t4_eight - 0.05]
    right = add(StampSheet(xr0, base, [(F.STAMPS_FRA, t4_wait + 0.05, t4_sixty + 0.35, "stamp_blue")] +
                           [(F.DRC_PER_YEAR, g, g + 0.22, "stamp_gold") for g in gold_t], pw=pw_, ph=ph_, margin=mg,
                           glow=(F.STAMPS_62, F.STAMPS_70, t6_one - 0.05), t_in=L(4) - 0.2))
    assert right.n == F.STAMPS_70 == 124 and left.n == F.STAMPS_62 == 70
    y_full = left.top_at(F.STAMPS_FRA) + mg                       # the top of 10 full rows (100 stamps)
    y_62 = left.top_at(F.STAMPS_62)                               # the top of the age-62 sheet (paper)
    y70 = base - mg - (F.STAMPS_62 // F.STAMP_ROW) * ph_          # the top of the 70th stamp (both sheets)
    y_top = base - mg - math.ceil(F.STAMPS_70 / F.STAMP_ROW) * ph_  # the top of the 124th stamp's row
    add(Dash(xc - 1650, xc + 1650, y_full - 6, t3_full - 0.05, dur=0.5))
    lab("FULL BENEFIT (AT " + F.AGE67_TXT + ")", xl0 + 10, y_full - 70, 185, "noteb", "cream", align="left",
        t_in=t4_sixty, track=0.05)
    lab(F.PCT62_TXT, xl0 + sheet_w / 2, yc + 3900, 560, "fig", "gilt", t_in=L(3) - 0.1, t_land=t3_seventy, track=0.0)
    lab(F.PCT70_TXT, xr0 + sheet_w / 2, yc + 3900, 560, "fig", "gilt", t_in=L(4) - 0.1, t_land=t5_hund, track=0.0)
    lab("CLAIMED AT " + F.AGE62_TXT, xl0 + sheet_w / 2, yc + 4260, 270, "head", "blue", t_in=L(3) - 0.1, track=0.05,
        max_w=sheet_w + 40)
    lab("CLAIMED AT " + F.AGE70_TXT, xr0 + sheet_w / 2, yc + 4260, 270, "head", "gold", t_in=L(4) - 0.1, track=0.05,
        max_w=sheet_w + 40)
    add(TagBar("FOR LIFE", xl0 + sheet_w / 2, (y_full + y_62) / 2 + 10, 175, t3_life - 0.05, rot=-3.0))
    lab(F.DRC_TXT + " A YEAR", xr0 + sheet_w / 2, right.top_at(F.STAMPS_70) - 110, 250, "head", "gold", t_in=t4_eight,
        track=0.05, t_out=t6_div)
    lab(F.SSA_DATE_TXT + "  \u00b7  +8% A YEAR = 2/3 OF 1% A MONTH, UNTIL " + F.AGE70_TXT, xc, yc + 4570, 165, "noteb",
        "mute", t_in=t4_eight + 0.3, track=0.04, max_w=3300)
    assert F.DRC_PER_YEAR == 8 and (F.DRC_PER_MONTH_NUM, F.DRC_PER_MONTH_DEN) == (2, 3)
    # line 6: the equation, the level line and the extra stamps
    lab(F.EQ_TXT, xc, yc + 800, 440, "fig", "gilt", t_in=L(6) - 0.1, t_land=t6_one, track=0.0, max_w=3200)
    add(Dash(xl0, xr0 + sheet_w + 40, y70, t6_div - 0.05, dur=0.55, rgb=BLUE_L, width=10))
    add(Bracket(xr0 + sheet_w + 70, y_top, y70, t6_one - 0.05))
    lab(F.MORE_TXT + " MORE", xc - 120, right.top_at(F.STAMPS_70) - 110, 330, "head", "gold", t_in=t6_seven2 + 0.15,
        track=0.05)

    # ============================================================ D: the box wall (lines 7, 8)
    xd = XL
    yd = R3
    lab("WHY NOT WAIT?", xd, yd + 520, 560, "head", "cream", t_in=L(7) - 0.1, track=0.04, max_w=3300)
    bx0 = xd - 1400
    by0 = yd + 860
    wall = add(BoxBank(bx0, by0, F.BOX_COLS, F.BOX_ROWS, first=1, mail=set(range(F.WAIT_MONTHS)),
                       wave=(t8_those - 0.05, t8_noth - 0.2), numbers=False))
    for r, age in enumerate(F.BOX_AGES):
        lab(str(age), bx0 - 75, by0 + r * DOOR_H + DOOR_H * 0.5 + 60, 170, "noteb", "cream", align="right",
            t_in=L(7) - 0.2, track=0.0)
    lab("AGE", bx0 - 75, by0 - 70, 130, "noteb", "mute", align="right", t_in=L(7) - 0.2, track=0.02)
    add(Postmark(xd + 250, by0 + 4 * DOOR_H, 540, "IF YOU WAIT FOR 70 \u2022 NO CHECK \u2022 ", "$0", t8_noth - 0.04,
                 rot=-7.0, wavy=False, paper=True))
    yb8 = wall.y1 + 560
    s8a, s8b, g8 = 340.0, 290.0, 90.0
    w8a, w8b = tw(res0, F.WAIT_TXT, s8a, "fig"), tw(res0, "= " + F.MONTHS_TXT, s8b, "head", 0.04)
    x8 = xd - (w8a + g8 + w8b) / 2
    assert w8a + g8 + w8b < 3200, (w8a, w8b)
    lab(F.WAIT_TXT, x8, yb8, s8a, "fig", "gilt", align="left", t_in=L(8) - 0.1, t_land=t8_eight, track=0.0)
    lab("= " + F.MONTHS_TXT, x8 + w8a + g8, yb8, s8b, "head", "cream", align="left", t_in=t8_eight + 0.25, track=0.04)
    lab("1 BOX = 1 MONTH WITHOUT A CHECK", xd, yb8 + 330, 175, "noteb", "mute", t_in=t8_eight + 0.35, track=0.05, max_w=3300)

    # ============================================================ E: the running total (lines 9, 10)
    xe = XR
    ye = R2
    lab("TOTAL COLLECTED", xe, ye + 400, 380, "head", "cream", t_in=L(9) - 0.15, track=0.05, max_w=3300)
    lab("\u2014 CLAIMED AT " + F.AGE62_TXT, xe - 820, ye + 700, 190, "noteb", "blue", t_in=L(9) - 0.1, track=0.04)
    lab("\u2014 CLAIMED AT " + F.AGE70_TXT, xe + 820, ye + 700, 190, "noteb", "gold", t_in=L(9) - 0.1, track=0.04)
    cx0, cx1, cy0, cy1 = xe - 1350, xe + 1450, ye + 1000, ye + 3300
    span = 90.0 - 62.0
    frac_be = (F.BREAKEVEN - 62.0) / span
    t_c0 = t9_add - 0.05
    t_c1 = t_c0 + (t9_eighty - t_c0) / frac_be
    chart = add(Chart(cx0, cy0, cx1, cy1, t_c0, t_c1, t9_eighty))
    for age in (62, 70, 80, 90):
        lab(str(age), chart.X(age), cy1 + 250, 190, "noteb", "gold" if age == 80 else "cream", t_in=L(9) - 0.3, track=0.0)
    lab("BREAK-EVEN", xe - 100, ye + 4000, 300, "head", "cream", align="right", t_in=t9_ahead, track=0.05)
    lab("\u2248 AGE " + str(F.BREAKEVEN_AGE), xe - 20, ye + 4000, 470, "fig", "gilt", align="left", t_in=t9_ahead,
        t_land=t9_eighty, track=0.0, max_w=1700)
    lab(F.BE_EQ_TXT.replace("  \u2192  ", ":  "), xe, ye + 4330, 160, "noteb", "mute", t_in=t9_eighty + 0.35, track=0.03,
        max_w=3300)
    add(NoteCard(xe - 420, ye + 1450, 1800, 760, [("SIMPLE SUM", t10_simple - 0.05, "ink"),
                                                    ("NO COST-OF-LIVING RAISES", t10_cost - 0.05, "red"),
                                                    ("NO INTEREST", t10_int - 0.05, "red")],
                 L(10) - 0.2, rot=-2.0, size=165))

    # ============================================================ F: what decides it (line 11)
    xf = XR
    yf = R1
    lab("WHAT DECIDES IT", xf, yf + 430, 460, "head", "cream", t_in=L(11) - 0.1, track=0.05, max_w=3300)
    case = add(SortCase(xf - 1650, yf + 700, xf + 1650, yf + 2850,
                        [("pulse", t11_health - 0.1), ("book", t11_sav - 0.1), ("photo", t11_spouse - 0.1)]))
    for k, (txt, tk) in enumerate((("HEALTH", t11_health), ("SAVINGS", t11_sav), ("A SPOUSE", t11_spouse))):
        hx0, hy0, hx1, hy1 = case.hole(k)
        lab(txt, (hx0 + hx1) / 2, case.y1 - 160, 200, "head", "ink", t_in=tk - 0.1, track=0.05, max_w=hx1 - hx0 - 160)
    hx0, hy0, hx1, hy1 = case.hole(2)
    lab("PHOTO: GARRYKNIGHT / CC BY 2.0", (hx0 + hx1) / 2, case.y1 + 190, 130, "noteb", "mute", t_in=t11_spouse + 0.2,
        track=0.04, max_w=hx1 - hx0 + 300)
    add(TagBar("EDUCATION, NOT ADVICE", xf, yf + 3330, 230, t11_dep, brass=True, ink=(40, 26, 10), rot=-1.0))

    # ============================================================ camera
    boxA = (XL - HW, R0 - 60, XL + HW, a_bot + 60)
    boxB = (XL - HW, R1 - 60, XL + HW, R1 + 3080)
    boxC = (XL - HW, R2 - 60, XL + HW, R2 + 4640)
    boxC3 = (XL - HW, R2 + 1020, XL - 240, R2 + 4350)
    boxC4 = (XL - HW, R2 + 700, XL + HW, R2 + 4640)
    boxD = (XL - HW, R3 - 60, XL + HW, R3 + 860 + 8 * DOOR_H + 960)
    boxE = (XR - HW, R2 - 60, XR + HW, R2 + 4400)
    boxF = (XR - HW, R1 - 60, XR + HW, R1 + 3560)
    boxWide = (XL - HW - 250, R0 - 300, XR + HW + 250, R1 + 3650)
    z0 = frame(0.0, *boxA, rot=-0.1, strength=0.2, light=(XL, R0 + 2000))
    frame(t1_month + 0.1, *boxA, rot=-0.06, k=1.015, strength=0.2, light=(XL, R0 + 2000))
    frame(t1_sec, *boxA, rot=-0.03, k=1.03, strength=0.2, light=(XL, R0 + 2600))
    frame(E(1) + 0.02, *boxA, rot=0.0, k=1.04, strength=0.2, light=(XL, R0 + 2600))
    frame(L(2) + 0.3, *boxB, rot=0.08, strength=0.22)
    frame(t2_full, *boxB, rot=0.06, k=1.06, strength=0.22, light=(XL - 300, R1 + 1600))
    frame(E(2) + 0.05, *boxB, rot=0.04, k=1.075, strength=0.22, light=(XL - 300, R1 + 1600))
    frame(L(3) + 0.35, *boxC3, rot=-0.08, strength=0.22)
    frame(E(3) + 0.05, *boxC3, rot=-0.05, k=1.025, strength=0.22)
    frame(L(4) + 0.3, *boxC4, rot=0.08, strength=0.22)
    frame(E(4) + 0.05, *boxC4, rot=0.05, k=1.02, strength=0.22)
    frame(E(5) + 0.05, *boxC4, rot=0.03, k=1.04, strength=0.22, light=(XL + 800, R2 + 3000))
    frame(L(6) + 0.35, *boxC, rot=-0.06, strength=0.22)
    frame(E(6) + 0.05, *boxC, rot=-0.04, k=1.02, strength=0.22)
    frame(L(7) + 0.3, *boxD, rot=0.08, strength=0.22)
    frame(E(8) + 0.05, *boxD, rot=0.04, k=1.03, strength=0.22)
    frame(L(9) + 0.35, *boxE, rot=-0.08, strength=0.22)
    frame(E(9) + 0.05, *boxE, rot=-0.05, k=1.02, strength=0.22)
    frame(L(10) + 0.25, *boxE, rot=0.04, k=1.01, strength=0.22, light=(XR - 420, R2 + 1700))
    frame(E(10) + 0.05, *boxE, rot=0.07, k=1.02, strength=0.22, light=(XR - 420, R2 + 1900))
    frame(L(11) + 0.3, *boxF, rot=0.08, strength=0.22)
    frame(E(11) + 0.05, *boxF, rot=0.05, k=1.025, strength=0.22)
    frame(L(12) + 0.55, *boxWide, rot=-0.06, strength=0.3, radius=0.62 * FH / 0.25, light=(0, R1))
    frame(L(12) + 1.0, *boxWide, rot=-0.08, k=1.03, strength=0.3, radius=0.62 * FH / 0.25, light=(0, R1))
    t_A = hold0 - 0.06
    frame(t_A, *boxA, rot=-0.1, strength=0.2, light=(XL, R0 + 2000))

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

    film.cue("impact", t3_seventy + 0.02, 0.12)
    film.cue("impact", t5_hund + 0.02, 0.15)
    film.cue("boom", t8_noth + 0.02, 0.12)
    film.cue("shimmer", t6_seven2, 0.14)
    film.cue("impact", t9_eighty + 0.02, 0.12)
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
    film._hits = dict(t0=0.0, l1=E(1) - 0.2, l2=t2_sixty + 0.5, l3=t3_life + 0.4, l4=t4_eight + 0.5, l5=t5_hund + 0.6,
                      l6=t6_seven2 + 0.5, l7=t7_wait + 0.3, l8=t8_noth + 0.4, l9=t9_eighty + 0.5, l10=t10_int + 0.5,
                      l11=t11_spouse + 0.6, l12=L(12) + 0.9, end=dur - 0.2)
    film._timing_report = T.report()
    film._boxes = dict(A=boxA, B=boxB, C=boxC, C3=boxC3, C4=boxC4, D=boxD, E=boxE, F=boxF, WIDE=boxWide)
    return film
