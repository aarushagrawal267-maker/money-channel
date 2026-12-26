"""136: SHOULD YOU NEGOTIATE SALARY? 66% WHO ASKED GOT MORE.  Vertical Short (1080x1920) on this film's own world,
THE NIGHT BRICKYARD (make_board.py textures): a bricklayer's site after dark, an old red-brick back wall, galvanised
scaffold tubes framing every bay, a halogen work lamp clamped over each one, pallets and piers of new bricks,
plywood site boards, a poured concrete footing. Bricks are the unit of every count.

  THE IDEA    frame 0: the question, 66% stencilled in safety yellow and a pier of 66 bricks (28 yellow + 38 amber:
              1 brick = 1% of those who asked). The survey: Pew's exact question on a plywood board, then a pallet of
              100 bricks (1 brick = 1% of workers) painted on cue: 60 concrete grey (NO), 30 yellow (YES), 10 pale.
              Of those who asked: a pier of 28 yellow bricks, a pier of 38 amber; the amber bricks are carried over
              and laid on the yellow: one pier of 66; a grey pier of 35 (first offer only). The payoff at TRUE SCALE:
              1 brick = $100 of extra pay, one pier a year for 30 years, 30 bricks in year 1 up to 70.7 in year 30,
              1,427 bricks in all (about $143,000). The lesson: a concrete footing FIRST SALARY with brick courses on
              it, each chalked x1.03. A plywood checklist: ASK ONCE, POLITELY, MARKET NUMBER.
  THE TYPE    Big Shoulders Stencil Display Black (figures: spray-stencil site marking), Barlow Condensed Black / Bold
              (headings, labels), Saira Stencil One (stencil words on plywood and concrete). Cream = type; safety
              yellow = asked / more pay; amber = more, not all; concrete grey = didn't ask / first offer only. Every
              figure from facts.py; a placeholder until the word is spoken, then the figure lands whole.
  Layout (x: XL / XR columns, y: tops of the rows, y down; each cluster is one scaffold bay):
      XL  A hook (R0)                 1, 2, 13 | F checklist (R0)      13
      XL  B the question + pallet     3, 4     | E the lesson (R1)     12
      XL  C the askers' piers (R2)    5-8      | D the payoff (R2)     9-11
Camera: A -> B -> C -> D -> E -> F -> wide over the top rows -> A = the frame-0 key; the last 0.6 s hold it frame by
frame (the handheld wobble cancelled, as in 128-135). World units are 4K px at zoom 1; a vertical frame at zoom z
shows 3840/z x 6827/z. Resting frames keep lettering between 8 % and 64 % of the height and 6 % and 86.5 % of the
width; Band redraws the wall below 65.5 % and a dark fade above 6.1 % (captions, fixed lines, player icons).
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
from engine import (SAMPLING, Board, Film, Item, ease_in_out, ease_out_back, ease_out_cubic, paint, partial_path,  # noqa: E402
                    ramp, text_width)

# ------------------------------------------------------------------ the look
BG = (7, 5, 5)
DIM = (3, 2, 2)
CREAM = (246, 238, 222)
CREAM_L = (255, 252, 242)
YELLOW = (255, 198, 34)
YELLOW_L = (255, 236, 150)
AMBER = (242, 128, 32)
AMBER_L = (255, 196, 140)
GREYB = (138, 146, 154)          # concrete-grey paint on bricks
GREYT = (196, 202, 208)          # grey type
PALE = (222, 214, 198)
GOLD = (240, 186, 58)
MUTE = (200, 192, 182)
INK = (26, 22, 20)
INK_M = (82, 74, 66)
INK_RED = (164, 40, 24)
CLAY = (176, 86, 58)
STEEL = (172, 178, 182)
LAMP = (255, 214, 150)

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.08, 0.64        # a framed box sits between 8 % and 64 % of the height
LEFT_F, RIGHT_F = 0.06, 0.865    # ... and between 6 % and 86.5 % of the width

# ------------------------------------------------------------------ geography (world px, y down)
XL, XR = -2300.0, 2300.0
RP = 6300.0                                            # row pitch
R0, R1, R2 = 0.0, RP, 2 * RP
HW = 1800.0                                            # half width of a bay (to its scaffold standard)

# hero bricks (world px)
BW, BH, BG_ = 300.0, 88.0, 14.0                        # a stretcher face and the joint
HDW, HDH, HDG = 270.0, 172.0, 16.0                     # a header face (the pallet) and its gap
MBW, MBH, MBGX, MBGY = 92.0, 28.0, 16.0, 7.0           # the payoff bricks (1 brick = $100)

# ------------------------------------------------------------------ helpers (as in films 120-135)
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


def hsh(i, salt=0):
    """A steady pseudo-random 0..1 per index."""
    v = math.sin(i * 12.9898 + salt * 78.233) * 43758.5453
    return v - math.floor(v)


_BP = {}


def brick_paint(rgb, k, a):
    """A paint that tints the pale brick sprite to rgb (x k), at alpha a (filters cached)."""
    key = (rgb, round(k, 2))
    if key not in _BP:
        _BP[key] = skia.ColorFilters.Blend(col(shade(rgb, k)), skia.BlendMode.kModulate)
    p = skia.Paint(AntiAlias=True)
    p.setColorFilter(_BP[key])
    p.setAlphaf(max(0.0, min(1.0, a)))
    return p


def draw_brick(c, img, x0, y0, w, h, rgb, k, a, frac=1.0, shadow=0.5):
    """One brick, top-left (x0, y0); frac < 1 draws a cut brick (the left part)."""
    if a <= 0.01:
        return
    ww = w * frac
    if shadow > 0:
        c.drawRect(skia.Rect.MakeXYWH(x0 + w * 0.025, y0 + h * 0.18, ww, h), paint((0, 0, 0), shadow * a))
    if frac >= 0.999:
        c.drawImageRect(img, skia.Rect.MakeXYWH(x0, y0, w, h), SAMPLING, brick_paint(rgb, k, a))
    else:
        src = skia.Rect.MakeXYWH(0, 0, img.width() * frac, img.height())
        c.drawImageRect(img, src, skia.Rect.MakeXYWH(x0, y0, ww, h), SAMPLING, brick_paint(rgb, k, a))
        c.drawRect(skia.Rect.MakeXYWH(x0 + ww - max(2.0, w * 0.02), y0, max(2.0, w * 0.02), h), paint((0, 0, 0), 0.35 * a))


LOOP = None                      # the film's length, set by build_film: every periodic motion repeats exactly over it


def lw(w):
    """An angular frequency rounded to a whole number of cycles over the film, so the last frame is the first's."""
    if not LOOP:
        return w
    return max(1, round(w * LOOP / (2 * math.pi))) * 2 * math.pi / LOOP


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
    """Type. Light styles on the dark wall ('cream', 'yellow', 'amber', 'grey', 'pale', 'mute': a dark halo) or ink on
    plywood, concrete or yellow paint ('ink', 'inkred', 'inkmute'). Rises in at t_in. A figure may wait in a placeholder
    (a dashed box with three dots) from t_in until t_land, when it lands whole with a small pop and a flash; it never
    shows any other number. write=dur: revealed left to right over dur seconds from t_in."""
    z = 70
    RGB = {"cream": CREAM, "yellow": YELLOW, "amber": AMBER, "grey": GREYT, "pale": PALE, "mute": MUTE,
           "ink": INK, "inkred": INK_RED, "inkmute": INK_M}
    LIGHT = {"cream": CREAM_L, "yellow": YELLOW_L, "amber": AMBER_L, "grey": (236, 240, 244), "pale": (255, 250, 240),
             "mute": (232, 226, 218)}

    def __init__(self, text, x, y, size, font="noteb", style="cream", rgb=None, t_in=-5.0, align="center", track=0.02,
                 t_land=None, max_w=None, sound=None, t_out=None, rise=True, glow=None, z=None, write=None, halo=1.0):
        super().__init__(t_in, t_out, z, True)
        self.text, self.x, self.y, self.size, self.font, self.style = text, x, y, size, font, style
        self.rgb = rgb or self.RGB[style]
        self.align, self.track, self.t_land, self.max_w, self.sound, self.rise = align, track, t_land, max_w, sound, rise
        self.glow, self.write, self.halo = glow, write, halo
        self.shine = None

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
        top = cap_h(res, self.font, s) * (1.12 if any(ch in self.text for ch in "?%\u201c\"'\u00f7$\u00d7") else 1.0)
        return x0, self.y - top, x0 + w, self.y + s * desc

    def bounds(self, res):
        x0, y0, x1, y1 = self.box(res)
        return skia.Rect.MakeLTRB(x0 - 900, y0 - 900, x1 + 900, y1 + 1200)

    def cues(self):
        out = []
        if self.t_land is not None and self.t_land > 0:
            out.append((self.sound or "pop", self.t_land, 0.2, {}))
        elif self.write and self.t_in > 0:
            out.append(("marker", self.t_in, 0.16, {}))
        elif self.sound and self.t_in > 0:
            out.append((self.sound, self.t_in, 0.12, {}))
        return out

    def light(self):
        return self.style in self.LIGHT

    def ink(self, c, res, x, y, s, a):
        st, f, tr, al = self.style, self.font, self.track, self.align
        if self.light():
            if self.halo > 0:
                dtext(c, res, self.text, x, y, s, f, paint((0, 0, 0), 0.85 * a * self.halo, blur=s * 0.16), tr, al)
            g = self.glow if self.glow is not None else (0.28 if st in ("yellow", "amber") else 0.0)
            if g > 0:
                dtext(c, res, self.text, x, y, s, f, paint(self.rgb, g * a, blur=s * 0.1), tr, al)
            ch = cap_h(res, f, s)
            p = lin(0, y - ch, 0, y, [self.LIGHT[st], self.rgb, self.rgb], [0.0, 0.55, 1.0])
            p.setAlphaf(a)
            dtext(c, res, self.text, x, y, s, f, p, tr, al)
        else:
            dtext(c, res, self.text, x, y, s, f, paint(self.rgb, 0.93 * a), tr, al)

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        s = self.sz(res)
        dy = 0.0
        if self.t_in > 0 and self.t_land is None and not self.write:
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
                mrgb = (206, 200, 192) if self.light() else (96, 88, 80)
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
        x0, y0, x1, y1 = self.box(res)
        if sc != 1.0:
            cx_, cy_ = (x0 + x1) / 2, (y0 + y1) / 2
            c.translate(cx_, cy_); c.scale(sc, sc); c.translate(-cx_, -cy_)
        if self.write:
            if t < self.t_in:
                c.restore()
                return
            u = min(1.0, (t - self.t_in) / self.write)
            c.clipRect(skia.Rect.MakeLTRB(x0 - s, y0 - s, x0 + (x1 - x0 + s * 0.3) * ease_in_out(u), y1 + s))
        y = self.y + dy
        self.ink(c, res, self.x, y, s, a)
        if self.shine is not None and self.shine <= t < self.shine + 0.8:
            u = (t - self.shine) / 0.8
            xs = x0 - 600 + (x1 - x0 + 1200) * ease_in_out(u)
            sp = lin(xs - 420, y0, xs + 420, y1, [(255, 250, 230, 0), (255, 252, 240, int(220 * a)), (255, 250, 230, 0)])
            dtext(c, res, self.text, self.x, y, s, self.font, sp, self.track, self.align)
        if flash > 0:
            fr = (255, 255, 255) if self.light() else self.rgb
            dtext(c, res, self.text, self.x, y, s, self.font, paint(fr, 0.4 * flash * a, blur=s * 0.08), self.track, self.align)
        c.restore()


class Yard(Board):
    """The old red-brick back wall (tiled), darkened for the night."""
    z = -100

    def __init__(self):
        super().__init__("wall.png", BOARD.WALL_W)

    def draw(self, c, res, t):
        v = res.view
        tile_rect(c, tex(res, "wall", 1024), v, BOARD.WALL_W, 0, 0)
        c.drawRect(v, paint((6, 3, 2), 0.34))


class Bay(It):
    """A scaffold bay: two galvanised standards (tubes) left and right, a ledger across the top with right-angle
    couplers, a scaffold board resting on it."""
    z = -60

    def __init__(self, cx, top):
        super().__init__(-5.0, None, None, False)
        self.cx, self.top = cx, top

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.cx - HW - 300, self.top - 400, self.cx + HW + 300, self.top + RP + 200)

    @staticmethod
    def tube(c, x0, y0, x1, y1, vertical=True, a=1.0):
        r = skia.Rect.MakeLTRB(x0, y0, x1, y1)
        if vertical:
            c.drawRect(skia.Rect.MakeLTRB(x0 + 30, y0, x1 + 60, y1), paint((0, 0, 0), 0.45 * a, blur=40))
            p = lin(x0, 0, x1, 0, [(70, 74, 78), (205, 210, 214), (150, 156, 160), (88, 92, 96), (48, 50, 54)],
                    [0.0, 0.28, 0.5, 0.8, 1.0])
        else:
            c.drawRect(skia.Rect.MakeLTRB(x0, y0 + 30, x1, y1 + 60), paint((0, 0, 0), 0.45 * a, blur=40))
            p = lin(0, y0, 0, y1, [(70, 74, 78), (205, 210, 214), (150, 156, 160), (88, 92, 96), (48, 50, 54)],
                    [0.0, 0.28, 0.5, 0.8, 1.0])
        p.setAlphaf(a)
        c.drawRect(r, p)

    @staticmethod
    def coupler(c, x, y, a=1.0):
        c.drawRRect(rrect(x - 85, y - 85, x + 85, y + 85, 18), paint((0, 0, 0), 0.5 * a, blur=20))
        c.drawRRect(rrect(x - 75, y - 75, x + 75, y + 75, 16), lin(x - 75, y - 75, x + 75, y + 75,
                                                                      [(196, 200, 204), (120, 124, 128), (70, 72, 76)]))
        for dx, dy in ((-40, -40), (40, 40)):
            c.drawCircle(x + dx, y + dy, 16, paint((40, 40, 42), a))
            c.drawCircle(x + dx - 4, y + dy - 4, 6, paint((210, 214, 218), 0.8 * a))

    def draw(self, c, res, t):
        x0, x1 = self.cx - HW, self.cx + HW
        ly = self.top + 250
        for x in (x0, x1):
            self.tube(c, x - 48, self.top - 300, x + 48, self.top + RP + 100)
        self.tube(c, x0 - 220, ly - 45, x1 + 220, ly + 45, vertical=False)
        for x in (x0, x1):
            self.coupler(c, x, ly)


class WorkLamp(It):
    """A halogen site lamp on a short arm under the ledger, aimed down the bay: a yellow housing, a hot glass face and a
    warm pool of light on the wall below (additive)."""
    z = -50

    def __init__(self, x, y, reach=2800.0, k=1.0):
        super().__init__(-5.0, None, None, False)
        self.x, self.y, self.reach, self.k = x, y, reach, k

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.reach * 1.2, self.y - 400, self.x + self.reach * 1.2, self.y + self.reach * 2.2)

    def draw(self, c, res, t):
        x, y, R, k = self.x, self.y, self.reach, self.k
        fl = 1.0 + 0.015 * math.sin(t * lw(9.0)) + 0.01 * math.sin(t * lw(23.0))
        add_glow(c, x, y + R * 0.95, R * 1.25, (120, 74, 40), 0.42 * k * fl)
        add_glow(c, x, y + R * 0.55, R * 0.75, (150, 104, 60), 0.26 * k * fl)
        # the arm and the housing
        c.drawRect(skia.Rect.MakeLTRB(x - 18, y - 210, x + 18, y + 10), paint((60, 62, 64)))
        c.drawRRect(rrect(x - 260, y - 10, x + 260, y + 190, 22), paint((0, 0, 0), 0.6, blur=30))
        c.drawRRect(rrect(x - 250, y - 20, x + 250, y + 170, 20), lin(0, y - 20, 0, y + 170,
                                                                        [(255, 214, 70), (226, 170, 20), (150, 104, 10)]))
        for i in range(7):
            xx = x - 200 + i * 66
            c.drawRect(skia.Rect.MakeLTRB(xx, y - 10, xx + 22, y + 40), paint((120, 84, 8), 0.8))
        c.drawRRect(rrect(x - 205, y + 120, x + 205, y + 200, 14), paint((255, 246, 220)))
        add_glow(c, x, y + 170, 520, LAMP, 0.85 * fl)
        add_glow(c, x, y + 175, 200, (255, 255, 240), 0.9 * fl)


class Plywood(It):
    """A sheet of plywood screwed to the scaffold: plywood face (tiled), a darker edge, four screws, a soft shadow."""
    z = -20

    def __init__(self, x0, y0, x1, y1, t_in=-5.0, rot=0.0):
        super().__init__(t_in, None, None, True)
        self.r, self.rot = (x0, y0, x1, y1), rot

    def bounds(self, res):
        x0, y0, x1, y1 = self.r
        return skia.Rect.MakeLTRB(x0 - 300, y0 - 300, x1 + 300, y1 + 400)

    def cues(self):
        return [("pop", self.t_in, 0.14, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        a = self.appear(t) * self.fade(t)
        if a <= 0.01:
            return
        x0, y0, x1, y1 = self.r
        c.save()
        if self.rot:
            c.rotate(self.rot, (x0 + x1) / 2, (y0 + y1) / 2)
        c.drawRect(skia.Rect.MakeLTRB(x0 + 40, y0 + 70, x1 + 60, y1 + 110), paint((0, 0, 0), 0.6 * a, blur=60))
        r = skia.Rect.MakeLTRB(x0, y0, x1, y1)
        c.save(); c.clipRect(r, True)
        pp = skia.Paint(AntiAlias=True); pp.setAlphaf(a)
        tile_rect(c, tex(res, "plywood", 512), r, BOARD.PLY_W, x0, y0, pp)
        c.drawRect(r, lin(0, y0, 0, y1, [(255, 240, 210, int(30 * a)), (0, 0, 0, 0), (40, 20, 0, int(70 * a))], [0.0, 0.5, 1.0]))
        c.restore()
        c.drawRect(r, paint((90, 62, 30), 0.8 * a, stroke=16))
        for (sx, sy) in ((x0 + 90, y0 + 90), (x1 - 90, y0 + 90), (x0 + 90, y1 - 90), (x1 - 90, y1 - 90)):
            c.drawCircle(sx, sy, 22, paint((60, 58, 54), a))
            c.drawCircle(sx - 5, sy - 5, 9, paint((200, 200, 196), 0.8 * a))
        c.restore()


class Pier(It):
    """A pier of n bricks (n may end in a fraction), `wide` bricks a course, stack bond, laid one brick at a time from
    t_lay over dur (each drops in from above); base_y = the bottom of the lowest course. rgbs[i] = colour of brick i."""
    z = 10

    def __init__(self, x0, base_y, n, wide, rgbs, t_lay=-5.0, dur=0.6, bw=BW, bh=BH, gap=BG_, t_in=-5.0, sound=True):
        super().__init__(t_in, None, None, True)
        self.x0, self.base, self.n, self.wide, self.rgbs, self.t_lay, self.dur = x0, base_y, n, wide, rgbs, t_lay, dur
        self.bw, self.bh, self.gap, self.sound = bw, bh, gap, sound
        self.count = int(math.ceil(n - 1e-9))

    def slot(self, i):
        course, pos = divmod(i, self.wide)
        return self.x0 + pos * (self.bw + self.gap), self.base - (course + 1) * (self.bh + self.gap) + self.gap

    def top(self, n=None):
        n = self.n if n is None else n
        return self.base - math.ceil(n / self.wide - 1e-9) * (self.bh + self.gap) + self.gap

    def width(self):
        return self.wide * self.bw + (self.wide - 1) * self.gap

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.top() - 600, self.x0 + self.width() + 300, self.base + 300)

    def cues(self):
        if not self.sound or self.t_lay <= 0:
            return []
        return [("tick", self.t_lay + self.dur * k / 5, 0.1, {}) for k in range(5)]

    def t_brick(self, i):
        return self.t_lay + self.dur * i / max(1, self.count)

    def draw(self, c, res, t):
        a0 = self.fade(t)
        if a0 <= 0.01:
            return
        img = tex(res, "brick", 320)
        for i in range(self.count):
            u = (t - self.t_brick(i)) / 0.16 if self.t_lay > 0 else 1.0
            if u <= 0:
                continue
            x, y = self.slot(i)
            dy = -60 * (1 - ease_out_cubic(min(1.0, u)))
            frac = min(1.0, self.n - i)
            draw_brick(c, img, x, y + dy, self.bw, self.bh, self.rgbs[i], 0.92 + 0.12 * hsh(i, 3), a0 * min(1.0, u * 1.5), frac)


class Askers(It):
    """Cluster C: three piers of 1-per-cent bricks, three wide. P1 = 28 yellow (the full ask), P2 = 38 amber (more,
    not all), P3 = 35 grey (first offer only). At t_merge the amber bricks are carried one by one from the top of P2
    and laid on P1 (slots 28..65): one pier of 66."""
    z = 10

    def __init__(self, xs, base_y, t1, t2, t_merge, t3, d1=0.55, d2=0.6, dm=0.8, d3=0.55):
        super().__init__(-5.0, None, None, True)
        self.xs, self.base = xs, base_y
        self.t1, self.t2, self.tm, self.t3, self.d1, self.d2, self.dm, self.d3 = t1, t2, t_merge, t3, d1, d2, dm, d3
        self.p = [Pier(xs[0], base_y, F.GOT_ASKED_PCT, 3, [YELLOW] * 66, t1, d1, sound=False),
                  Pier(xs[1], base_y, F.GOT_SOME_PCT, 3, [AMBER] * 38, t2, d2, sound=False),
                  Pier(xs[2], base_y, F.FIRST_ONLY_PCT, 3, [GREYB] * 35, t3, d3, sound=False)]
        self.p66 = Pier(xs[0], base_y, F.GOT_MORE_PCT, 3, [YELLOW] * 66)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.xs[0] - 400, self.p66.top() - 800, self.xs[2] + 1300, self.base + 400)

    def cues(self):
        out = [("tick", self.t1 + self.d1 * k / 5, 0.1, {}) for k in range(5)]
        out += [("tick", self.t2 + self.d2 * k / 5, 0.1, {}) for k in range(5)]
        out += [("tick", self.tm + self.dm * k / 6 + 0.3, 0.1, {}) for k in range(6)]
        out += [("tick", self.t3 + self.d3 * k / 5, 0.1, {}) for k in range(5)]
        return out

    def draw(self, c, res, t):
        img = tex(res, "brick", 320)
        P1, P2, P3 = self.p
        P1.draw(c, res, t)
        P3.draw(c, res, t)
        n2 = F.GOT_SOME_PCT
        step = self.dm / n2
        for j in range(n2):
            k = n2 - 1 - j                                   # the k-th brick carried (from the top of P2)
            ts = self.tm + k * step
            u = (t - ts) / 0.36
            sx, sy = P2.slot(j)
            if u <= 0:                                       # still on P2 (if it has been laid)
                uu = (t - P2.t_brick(j)) / 0.16
                if uu <= 0:
                    continue
                dy = -60 * (1 - ease_out_cubic(min(1.0, uu)))
                draw_brick(c, img, sx, sy + dy, BW, BH, AMBER, 0.92 + 0.12 * hsh(j, 5), min(1.0, uu * 1.5))
                continue
            ex, ey = self.p66.slot(F.GOT_ASKED_PCT + k)
            e = ease_in_out(min(1.0, u))
            x = sx + (ex - sx) * e
            y = sy + (ey - sy) * e - 420 * math.sin(math.pi * min(1.0, u))
            draw_brick(c, img, x, y, BW, BH, AMBER, 0.92 + 0.12 * hsh(j, 5), 1.0, shadow=0.5 if u >= 1 else 0.25)


class Pallet(It):
    """Cluster B: a pallet of 100 bricks seen end-on (10 x 10 header faces) on a timber pallet; raw clay until painted
    on cue: rows 0-5 concrete grey (t_no), rows 6-8 safety yellow (t_yes), row 9 pale (t_dk). Each block is sprayed
    left to right over 0.35 s."""
    z = 10

    def __init__(self, x0, y0, t_no, t_yes, t_dk, t_in=-5.0):
        super().__init__(t_in, None, None, True)
        self.x0, self.y0, self.t_no, self.t_yes, self.t_dk = x0, y0, t_no, t_yes, t_dk
        self.w = 10 * HDW + 9 * HDG
        self.h = 10 * HDH + 9 * HDG

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.y0 - 300, self.x0 + self.w + 300, self.y0 + self.h + 500)

    def cues(self):
        return [("slide", self.t_no, 0.16, {}), ("slide", self.t_yes, 0.16, {}), ("slide", self.t_dk, 0.1, {})]

    def block(self, r):
        return (self.t_no, GREYB) if r < 6 else (self.t_yes, YELLOW) if r < 9 else (self.t_dk, PALE)

    def draw(self, c, res, t):
        a = self.appear(t) * self.fade(t)
        if a <= 0.01:
            return
        img = tex(res, "header", 200)
        x0, y0, w, h = self.x0, self.y0, self.w, self.h
        # the timber pallet under the stack
        py = y0 + h + 30
        c.drawRect(skia.Rect.MakeLTRB(x0 - 40, py + 40, x0 + w + 80, py + 250), paint((0, 0, 0), 0.6 * a, blur=50))
        for (ya, yb) in ((py, py + 60), (py + 150, py + 210)):
            c.drawRect(skia.Rect.MakeLTRB(x0 - 60, ya, x0 + w + 60, yb), lin(0, ya, 0, yb, [(150, 116, 74), (104, 78, 46)]))
        for xx in (x0 - 60, x0 + w / 2 - 90, x0 + w - 120):
            c.drawRect(skia.Rect.MakeLTRB(xx, py + 60, xx + 180, py + 150), paint((70, 50, 28), a))
        # strapping bands
        c.drawRect(skia.Rect.MakeLTRB(x0 - 20, y0 - 30, x0 + w + 20, y0 + h + 30), paint((0, 0, 0), 0.55 * a, blur=60))
        for r in range(10):
            t_p, rgb = self.block(r)
            for cc in range(10):
                x = x0 + cc * (HDW + HDG)
                y = y0 + r * (HDH + HDG)
                k = 0.9 + 0.14 * hsh(r * 10 + cc, 7)
                s = ramp(t, t_p + 0.035 * cc, 0.12) if t_p > 0 else 1.0
                col_ = mix(CLAY, rgb, s)
                draw_brick(c, img, x, y, HDW, HDH, col_, k, a, shadow=0.0)
        for sx in (x0 + w * 0.22, x0 + w * 0.78):
            c.drawRect(skia.Rect.MakeLTRB(sx - 26, y0 - 40, sx + 26, y0 + h + 40), paint((30, 30, 34), 0.85 * a))
            c.drawRect(skia.Rect.MakeLTRB(sx - 26, y0 - 40, sx - 12, y0 + h + 40), paint((120, 124, 130), 0.6 * a))


class MoneyPiers(It):
    """Cluster D: one pier a year for 30 years, 1 brick = $100 of extra pay (true scale: 30 bricks in year 1, 30 x
    1.03^(k-1) in year k, the last brick of each pier cut to its fraction; 1,427.3 bricks in all). Pier 1 is laid from
    t1 over d1; piers 2..30 from t2 to t3 (each laid in 0.25 s). A concrete strip under them."""
    z = 10

    def __init__(self, x0, base_y, t1, d1, t2, t3):
        super().__init__(-5.0, None, None, True)
        self.x0, self.base, self.t1, self.d1, self.t2, self.t3 = x0, base_y, t1, d1, t2, t3
        self.pitch = MBW + MBGX
        self.counts = F.PIER_BRICKS
        self.w = F.YEARS * self.pitch - MBGX
        self.hmax = math.ceil(self.counts[-1]) * (MBH + MBGY)

    def px(self, k):
        return self.x0 + k * self.pitch

    def ptop(self, k):
        return self.base - math.ceil(self.counts[k] - 1e-9) * (MBH + MBGY) + MBGY

    def t_pier(self, k):
        return self.t1 if k == 0 else self.t2 + (self.t3 - self.t2) * (k - 1) / (F.YEARS - 2)

    def d_pier(self, k):
        return self.d1 if k == 0 else 0.25

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 400, self.base - self.hmax - 400, self.x0 + self.w + 400, self.base + 500)

    def cues(self):
        out = [("tick", self.t1 + self.d1 * k / 6, 0.1, {}) for k in range(6)]
        out += [("tick", self.t_pier(k), 0.07, {}) for k in range(1, F.YEARS, 2)]
        return out

    def draw(self, c, res, t):
        a0 = self.fade(t)
        img = tex(res, "brick", 320)
        # the concrete strip footing
        r = skia.Rect.MakeLTRB(self.x0 - 120, self.base + 8, self.x0 + self.w + 120, self.base + 130)
        c.drawRect(skia.Rect.MakeLTRB(r.left() + 20, r.top() + 30, r.right() + 40, r.bottom() + 60), paint((0, 0, 0), 0.6, blur=40))
        c.save(); c.clipRect(r, True)
        tile_rect(c, tex(res, "concrete", 512), r, BOARD.CONC_W, 0, 0)
        c.restore()
        for k in range(F.YEARS):
            t0, d = self.t_pier(k), self.d_pier(k)
            if t < t0:
                continue
            n = self.counts[k]
            m = int(math.ceil(n - 1e-9))
            x = self.px(k)
            for i in range(m):
                ti = t0 + d * i / m
                u = (t - ti) / 0.12
                if u <= 0:
                    break
                y = self.base - (i + 1) * (MBH + MBGY) + MBGY - 30 * (1 - ease_out_cubic(min(1.0, u)))
                frac = min(1.0, n - i)
                kk = 0.9 + 0.14 * hsh(k * 100 + i, 11)
                draw_brick(c, img, x, y, MBW, MBH, GOLD, kk, a0 * min(1.0, u * 1.6), frac, shadow=0.4)


class Footing(It):
    """A poured concrete footing (board-formed), with a lit top arris and a shadow."""
    z = 5

    def __init__(self, x0, y0, x1, y1, t_in=-5.0):
        super().__init__(t_in, None, None, True)
        self.r = (x0, y0, x1, y1)

    def bounds(self, res):
        x0, y0, x1, y1 = self.r
        return skia.Rect.MakeLTRB(x0 - 300, y0 - 300, x1 + 300, y1 + 400)

    def cues(self):
        return [("impact", self.t_in, 0.12, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        a = self.appear(t, 0.25) * self.fade(t)
        if a <= 0.01:
            return
        x0, y0, x1, y1 = self.r
        dy = -80 * (1 - ease_out_cubic(self.appear(t, 0.25))) if self.t_in > 0 else 0.0
        r = skia.Rect.MakeLTRB(x0, y0 + dy, x1, y1 + dy)
        c.drawRect(skia.Rect.MakeLTRB(x0 + 40, y0 + 60, x1 + 70, y1 + 120), paint((0, 0, 0), 0.65 * a, blur=60))
        c.save(); c.clipRect(r, True)
        pp = skia.Paint(AntiAlias=True); pp.setAlphaf(a)
        tile_rect(c, tex(res, "concrete", 512), r, BOARD.CONC_W, x0, y0, pp)
        c.drawRect(r, lin(0, r.top(), 0, r.bottom(), [(255, 255, 255, int(50 * a)), (0, 0, 0, 0), (0, 0, 0, int(90 * a))],
                          [0.0, 0.3, 1.0]))
        c.restore()
        c.drawRect(skia.Rect.MakeLTRB(x0, r.top(), x1, r.top() + 14), paint((235, 235, 230), 0.5 * a))


class Course(It):
    """One course of new bricks in running bond (half bricks at the ends), width w centred on cx, bottom at y; laid
    from t_in left to right over dur."""
    z = 8

    def __init__(self, cx, y, w, t_in, dur=0.35, offset=False, rgb=CLAY, bw=BW, bh=BH, gap=BG_):
        super().__init__(t_in, None, None, True)
        self.cx, self.y, self.w, self.dur, self.offset, self.rgb = cx, y, w, dur, offset, rgb
        self.bw, self.bh, self.gap = bw, bh, gap

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.cx - self.w / 2 - 300, self.y - self.bh - 300, self.cx + self.w / 2 + 300, self.y + 300)

    def cues(self):
        return [("tick", self.t_in + self.dur * k / 3, 0.08, {}) for k in range(3)]

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        a0 = self.fade(t)
        img = tex(res, "brick", 320)
        x0, x1 = self.cx - self.w / 2, self.cx + self.w / 2
        BW_, BH_ = self.bw, self.bh
        pitch = BW_ + self.gap
        xs = []
        x = x0 - (pitch / 2 if self.offset else 0)
        while x < x1 - 1:
            xa, xb = max(x, x0), min(x + BW_, x1)
            if xb - xa > 20:
                xs.append((xa, xb))
            x += pitch
        n = len(xs)
        for i, (xa, xb) in enumerate(xs):
            ti = self.t_in + self.dur * i / max(1, n)
            u = (t - ti) / 0.14
            if u <= 0:
                break
            dy = -50 * (1 - ease_out_cubic(min(1.0, u)))
            frac = (xb - xa) / BW_
            draw_brick(c, img, xa, self.y - BH_ + dy, BW_, BH_, self.rgb, 0.92 + 0.14 * hsh(i + int(self.y), 13),
                       a0 * min(1.0, u * 1.5), frac)


class Tick(It):
    """A check mark in yellow paint marker, drawn on over 0.25 s."""
    z = 75

    def __init__(self, x, y, s, t_in, rgb=YELLOW, width=60.0):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.s, self.rgb, self.width = x, y, s, rgb, width

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.s - 200, self.y - self.s - 200, self.x + self.s + 200, self.y + self.s + 200)

    def cues(self):
        return [("marker", self.t_in, 0.2, {})]

    def draw(self, c, res, t):
        u = (t - self.t_in) / 0.25
        if u <= 0:
            return
        a = self.fade(t)
        x, y, s = self.x, self.y, self.s
        p = skia.Path()
        p.moveTo(x - 0.45 * s, y - 0.02 * s)
        p.lineTo(x - 0.12 * s, y + 0.32 * s)
        p.lineTo(x + 0.55 * s, y - 0.55 * s)
        pp = partial_path(p, min(1.0, u))
        st = paint((0, 0, 0), 0.4 * a, stroke=self.width * 1.2, blur=12)
        st.setStrokeCap(skia.Paint.kRound_Cap); st.setStrokeJoin(skia.Paint.kRound_Join)
        c.save(); c.translate(10, 14); c.drawPath(pp, st); c.restore()
        st = paint(self.rgb, 0.96 * a, stroke=self.width)
        st.setStrokeCap(skia.Paint.kRound_Cap); st.setStrokeJoin(skia.Paint.kRound_Join)
        c.drawPath(pp, st)


class Box(It):
    """An empty checkbox stencilled on the plywood."""
    z = 60

    def __init__(self, x, y, s, t_in=-5.0):
        super().__init__(t_in, None, None, False)
        self.x, self.y, self.s = x, y, s

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.s, self.y - self.s, self.x + self.s, self.y + self.s)

    def draw(self, c, res, t):
        a = self.appear(t) * self.fade(t)
        if a <= 0.01:
            return
        h = self.s / 2
        c.drawRect(skia.Rect.MakeLTRB(self.x - h, self.y - h, self.x + h, self.y + h), paint(INK, 0.85 * a, stroke=26))


class ChalkLine(It):
    """A chalk rule drawn left to right over 0.25 s (the line under a sum)."""
    z = 74

    def __init__(self, x0, x1, y, t_in, width=26.0, rgb=PALE):
        super().__init__(t_in, None, None, True)
        self.x0, self.x1, self.y, self.width, self.rgb = x0, x1, y, width, rgb

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, self.y - 200, self.x1 + 200, self.y + 200)

    def cues(self):
        return [("pencil", self.t_in, 0.12, {"dur": 0.3})]

    def draw(self, c, res, t):
        u = (t - self.t_in) / 0.25
        if u <= 0:
            return
        x = self.x0 + (self.x1 - self.x0) * ease_in_out(min(1.0, u))
        p = paint((0, 0, 0), 0.6 * self.fade(t), stroke=self.width * 1.6, blur=10)
        p.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawLine(self.x0, self.y + 6, x, self.y + 6, p)
        p = paint(self.rgb, 0.9 * self.fade(t), stroke=self.width)
        p.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawLine(self.x0, self.y, x, self.y, p)


class Band(Item):
    """Bottom (top=False): from y down, the wall again (world-anchored), darkened, so the captions and the fixed lines sit
    on the wall and nothing of the story shows through. Top (top=True): a dark fade (the player's icons)."""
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
        pp.setAlphaf(0.42)
        tile_rect(c, tex(res, "wall", 1024), res.view, BOARD.WALL_W, 0, 0, pp)
        c.restore()
        if not self.top:
            c.drawRect(r, lin(0, y0, 0, H, [(0, 0, 0, 70), (0, 0, 0, 50), (0, 0, 0, 170)], [0.0, 0.3, 1.0]))
        else:
            c.drawRect(r, paint((0, 0, 0), 0.45))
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
            dtext(c, res, s, x, y, fs, "noteb", paint((226, 222, 216), 0.92), 0.03, "center")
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
    look = dict(board="wall.png", bg=BG, grade=(1.02, 1.0, 0.97), grain=0.024, glow=0.30, vignette=0.62, curve=0.22, dim=DIM)
    film = Film(dur, fps=30, look=look)
    kit.use_look("night")
    film.fade_in, film.fade_out = 0.0, 0.0                       # the last frame IS the first frame
    film.room_tone = [[0, dur]]
    add = film.add
    film._frames = []
    film._labels = []
    res = doc.res()

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.24, zmax=1.6, radius=None, anchor="center"):
        """Camera key that frames the world box x0..x1, y0..y1 between LEFT_F..RIGHT_F and TOP_F..BOT_F (anchor 'top':
        when the box is width-limited its top edge sits at TOP_F instead of the box being centred)."""
        zw, zh = (RIGHT_F - LEFT_F) * FW / (x1 - x0), (BOT_F - TOP_F) * FH / (y1 - y0)
        z = min(zmax, zw, zh) * k
        film._frames.append((round(t, 2), round(zw, 3), round(zh, 3)))
        cx = (x0 + x1) / 2 + (0.5 - (LEFT_F + RIGHT_F) / 2) * FW / z
        cy = (y0 + y1) / 2 + (0.5 - (TOP_F + BOT_F) / 2) * FH / z
        if anchor == "top":
            cy = y0 + (0.5 - TOP_F) * FH / z
        film.cam(t, cx, cy, z, rot)
        lx, ly = light or ((x0 + x1) / 2, (y0 + y1) / 2)
        film.focus(t, lx, ly, radius or 0.66 * FH / z, strength)
        return z

    def lab(*a, **kw):
        it = add(Label(*a, **kw))
        film._labels.append(it)
        return it

    world = Yard()
    film.items[film.items.index(film.board)] = world
    film.board = world
    hold0 = math.ceil((dur - 0.6) * 30) / 30                     # the last 0.6 s hold the frame-0 key

    # ------------------------------------------------------------ word times
    t1_sixty, t1_asked, t1_more = W(1, "Sixty"), W(1, "asked"), W(1, "more", 1)
    t2_yet, t2_six, t2_ask = W(2, "Yet"), W(2, "six"), W(2, "ask")
    t3_pew, t3_last, t3_ask, t3_more = W(3, "Pew"), W(3, "last"), W(3, "ask for"), W(3, "more")
    t4_sixty, t4_no, t4_thirty, t4_yes = W(4, "Sixty"), W(4, "no"), W(4, "Thirty"), W(4, "yes")
    t5_asked, t5_twenty, t5_got = W(5, "asked"), W(5, "twenty"), W(5, "got")
    t6_another, t6_thirty, t6_more, t6_not = W(6, "Another"), W(6, "thirty"), W(6, "more"), W(6, "not all")
    t7_sixty, t7_ahead = W(7, "sixty"), W(7, "ahead")
    t8_thirty, t8_first = W(8, "Thirty"), W(8, "first")
    t9_matters, t9_say, t9_three, t9_start = W(9, "matters"), W(9, "say"), W(9, "three"), W(9, "starting")
    t10_three, t10_raises, t10_thirty = W(10, "three"), W(10, "raises"), W(10, "thirty")
    t11_about, t11_one, t11_tax = W(11, "about"), W(11, "one"), W(11, "tax")
    t12_first, t12_base, t12_every, t12_mult = W(12, "first"), W(12, "base"), W(12, "every"), W(12, "multiplies")
    t13_once, t13_pol, t13_market, t13_because = W(13, "once"), W(13, "politely"), W(13, "market"), W(13, "because")

    # ============================================================ the yard: bays and lamps
    for (x, r) in ((XL, R0), (XL, R1), (XL, R2), (XR, R0), (XR, R1), (XR, R2)):
        add(Bay(x, r))
        add(WorkLamp(x, r + 430, 2900, 1.0))

    # ============================================================ A: the hook (frame 0, lines 1, 2, 13)
    xa = XL
    lab("SHOULD YOU NEGOTIATE", xa, R0 + 1010, 400, "head", "cream", track=0.02, max_w=3250, z=72)
    lab("YOUR SALARY?", xa, R0 + 1440, 400, "head", "yellow", track=0.03, max_w=3250, z=72)
    pa_x = xa + 560
    pier_a = add(Pier(pa_x, R0 + 3900, F.GOT_MORE_PCT, 3, [YELLOW] * F.GOT_ASKED_PCT + [AMBER] * F.GOT_SOME_PCT))
    n66 = lab(F.GOT_MORE_TXT, xa - 1630, R0 + 2830, 1250, "fig", "yellow", align="left", track=0.0, max_w=2150, z=74, halo=0.7)
    n66.shine = t1_sixty - 0.05
    sa1 = lab("OF THOSE WHO ASKED", xa - 1620, R0 + 3200, 250, "head", "cream", align="left", track=0.02, max_w=2100, z=74)
    sa2 = lab("GOT MORE THAN", xa - 1620, R0 + 3480, 250, "head", "cream", align="left", track=0.02, max_w=2100, z=74)
    sa3 = lab("THE FIRST OFFER", xa - 1620, R0 + 3760, 250, "head", "cream", align="left", track=0.02, max_w=2100, z=74)
    sa1.shine = t1_asked - 0.1
    sa2.shine = t1_more - 0.15
    sa3.shine = t1_more
    lab("1 BRICK = 1% OF ASKERS", pa_x + pier_a.width() / 2, R0 + 4110, 150, "noteb", "mute", track=0.05, max_w=1150, z=74)
    # line 2: YET 60% DIDN'T ASK (the 60% waits in a placeholder until "six")
    s2 = 360
    w_yet = tw(res, "YET ", s2, "head", 0.03)
    w_60 = tw(res, F.DIDNT_TXT, s2 * 1.25, "fig", 0.0)
    w_da = tw(res, " DIDN'T ASK", s2, "head", 0.03)
    x2 = xa - (w_yet + w_60 + w_da) / 2
    y2 = R0 + 4470
    # (they leave during the final wide shot: the loop's last frame must equal frame 0)
    t_l2 = max(t13_market + 0.95, t13_because + 0.25) - 0.15
    lab("YET", x2, y2, s2, "head", "cream", t_in=t2_yet - 0.1, align="left", track=0.03, z=74, t_out=t_l2)
    lab(F.DIDNT_TXT, x2 + w_yet, y2, s2 * 1.25, "fig", "grey", t_in=t2_yet - 0.05, t_land=t2_six, align="left", track=0.0, z=74,
        t_out=t_l2)
    lab("DIDN'T ASK", x2 + w_yet + w_60 + tw(res, " ", s2, "head", 0.03), y2, s2, "head", "cream", t_in=t2_yet, align="left",
        track=0.03, z=74, t_out=t_l2)
    lab("U.S. WORKERS, WHEN LAST HIRED  \u00b7  PEW RESEARCH, FEB 2023", xa, R0 + 4720, 165, "noteb", "mute", track=0.04,
        max_w=3300, z=74)
    a_box = (XL - 1700, R0 + 620, XL + 1700, R0 + 4780)

    # ============================================================ B: the question + the pallet (lines 3, 4)
    xb = XL
    add(Plywood(xb - 1680, R1 + 640, xb + 1680, R1 + 2640, t_in=L(3) - 0.35))
    lab("THE QUESTION", xb, R1 + 1000, 250, "stencil", "ink", t_in=L(3) - 0.25, track=0.06, max_w=3000, z=74)
    q_lines = ["\u201cTHINKING ABOUT THE LAST TIME YOU", "WERE HIRED FOR A JOB, DID YOU ASK",
               "FOR HIGHER PAY THAN WHAT WAS", "OFFERED AT FIRST?\u201d"]
    q_t = [t3_pew, t3_pew + 0.35, t3_last, t3_ask]
    for i, (s_, tq) in enumerate(zip(q_lines, q_t)):
        lab(s_, xb, R1 + 1330 + i * 250, 205, "head", "ink", t_in=tq - 0.1, track=0.03, max_w=3000, z=74)
    lab(F.FIELD_TXT + "  \u00b7  PEW", xb, R1 + 2460, 150, "noteb", "inkmute", t_in=t3_ask + 0.1, track=0.05, max_w=3000, z=74)
    pal = add(Pallet(xb - (10 * HDW + 9 * HDG) / 2, R1 + 2880, t4_sixty - 0.05, t4_thirty - 0.05, t4_yes + 0.15, t_in=L(3) + 0.4))
    gy0 = pal.y0
    lab(F.DIDNT_TXT + " NO", xb, gy0 + 3 * (HDH + HDG) + 230, 620, "fig", "cream", t_in=t4_sixty - 0.05, t_land=t4_sixty + 0.05,
        track=0.02, z=74, halo=1.0)
    lab(F.ASKED_TXT + " YES", xb, gy0 + 7.5 * (HDH + HDG) + 175, 470, "fig", "ink", t_in=t4_thirty - 0.05, t_land=t4_thirty + 0.05,
        track=0.02, z=74)
    lab(F.DONT_REM_TXT + "  DON'T REMEMBER", xb, gy0 + 9 * (HDH + HDG) + 152, 190, "head", "ink", t_in=t4_yes + 0.2, track=0.06,
        z=74)
    lab(F.BRICK_PCT_KEY + "  \u00b7  FEB 2023", xb, gy0 + pal.h + 440, 180, "noteb", "mute", t_in=L(4) - 0.2, track=0.05,
        max_w=3100, z=74)
    b_box_top = (XL - 1700, R1 + 600, XL + 1700, R1 + 2700)
    b_box = (XL - 1700, R1 + 600, XL + 1700, gy0 + pal.h + 480)

    # ============================================================ C: the askers' piers (lines 5-8)
    xc = XL
    lab("THE " + F.ASKED_TXT + " WHO ASKED", xc, R2 + 900, 380, "head", "cream", t_in=L(5) - 0.3, track=0.03, max_w=3150, z=74)
    lab("1 BRICK = 1% OF THEM  \u00b7  " + f"{F.N_ASKED:,}" + " ASKED  \u00b7  FEB 2023", xc, R2 + 1130, 165, "noteb", "mute",
        t_in=L(5) - 0.2, track=0.05, max_w=3150, z=74)
    pw = 3 * BW + 2 * BG_
    xs = [xc - 1150 - pw / 2, xc - pw / 2, xc + 1150 - pw / 2]
    cb = R2 + 4150
    t_merge = E(6) - 0.15
    ask = add(Askers(xs, cb, L(5) + 0.1, L(6) - 0.05, t_merge, L(8) - 0.05, d1=max(0.4, t5_twenty - L(5) - 0.2),
                     d2=max(0.4, t6_thirty - L(6) - 0.1),
                     dm=max(0.5, t7_sixty - t_merge - 0.25), d3=max(0.4, t8_thirty - L(8) - 0.1)))
    P1, P2, P3 = ask.p
    add(Footing(xs[0] - 160, cb + 8, xs[2] + pw + 160, cb + 120))
    cx_ = [x + pw / 2 for x in xs]
    lab(F.GOT_ASKED_TXT, cx_[0], P1.top() - 110, 420, "fig", "yellow", t_in=L(5) + 0.1, t_land=t5_twenty, track=0.0, z=74,
        t_out=t_merge - 0.25)
    lab(F.GOT_SOME_TXT, cx_[1], P2.top() - 110, 420, "fig", "amber", t_in=L(6) - 0.1, t_land=t6_thirty, track=0.0, z=74,
        t_out=t_merge - 0.25)
    lab(F.GOT_MORE_TXT, cx_[0], ask.p66.top() - 100, 660, "fig", "yellow", t_in=t_merge, t_land=t7_sixty, track=0.0, z=74)
    lab(F.FIRST_ONLY_TXT, cx_[2], P3.top() - 110, 420, "fig", "grey", t_in=L(8) - 0.1, t_land=t8_thirty, track=0.0, z=74)
    cy1, cy2 = cb + 390, cb + 610
    lab("THE FULL", cx_[0], cy1, 210, "head", "yellow", t_in=t5_twenty + 0.2, track=0.04, max_w=1120, z=74, t_out=t_merge)
    lab("ASK", cx_[0], cy2, 210, "head", "yellow", t_in=t5_twenty + 0.2, track=0.04, max_w=1120, z=74, t_out=t_merge)
    lab("MORE,", cx_[1], cy1, 210, "head", "amber", t_in=t6_more, track=0.04, max_w=1120, z=74, t_out=t_merge)
    lab("NOT ALL", cx_[1], cy2, 210, "head", "amber", t_in=t6_not, track=0.04, max_w=1120, z=74, t_out=t_merge)
    lab("ABOVE THE", cx_[0], cy1, 210, "head", "yellow", t_in=t7_sixty + 0.25, track=0.04, max_w=1120, z=74)
    lab("FIRST OFFER", cx_[0], cy2, 210, "head", "yellow", t_in=t7_sixty + 0.25, track=0.04, max_w=1120, z=74)
    lab("FIRST OFFER", cx_[2], cy1, 210, "head", "grey", t_in=t8_first, track=0.04, max_w=1120, z=74)
    lab("ONLY", cx_[2], cy2, 210, "head", "grey", t_in=t8_first, track=0.04, max_w=1120, z=74)
    # the sum, chalked in the slot P2 left: 28% + 38% = 66% (F.SUM_TXT as a column)
    sx_ = cx_[1] + 430
    lab(F.GOT_ASKED_TXT, sx_, cb - 1720, 300, "head", "yellow", t_in=t7_sixty + 0.15, align="right", track=0.03, z=74)
    lab("+ " + F.GOT_SOME_TXT, sx_, cb - 1370, 300, "head", "amber", t_in=t7_sixty + 0.3, align="right", track=0.03, z=74)
    add(ChalkLine(cx_[1] - 430, sx_, cb - 1250, t7_sixty + 0.45))
    lab("= " + F.GOT_MORE_TXT, sx_, cb - 880, 380, "head", "yellow", t_in=t7_ahead - 0.15, align="right", track=0.03, z=74)
    lab("SHARES ROUNDED  \u00b7  PEW, FEB 2023", xc, cb + 880, 160, "noteb", "mute", t_in=t8_first + 0.2, track=0.05,
        max_w=3100, z=74)
    c_box = (XL - 1700, R2 + 560, XL + 1700, cb + 960)

    # ============================================================ D: the payoff at true scale (lines 9-11)
    xd = XR
    mb = R2 + 4500
    mx0 = xd - (F.YEARS * (MBW + MBGX) - MBGX) / 2
    t_p1 = L(9) + 0.15
    money = add(MoneyPiers(mx0, mb, t_p1, max(0.5, t9_three - t_p1), t10_three - 0.1, t10_thirty + 0.25))
    p1x = money.px(0)
    # the close-up on year 1 (line 9): these leave before the other piers rise
    t_away = L(10) - 0.05
    lab(F.EXTRA_TXT, p1x + 250, mb - 820, 320, "fig", "yellow", t_in=L(9) - 0.1, t_land=t9_three, align="left", track=0.0,
        z=74, t_out=t_away, max_w=980)
    lab("TO YOUR FIRST SALARY", p1x + 262, mb - 620, 125, "head", "cream", t_in=t9_three + 0.1, align="left", track=0.04, z=74,
        t_out=t_away, max_w=960)
    lab("YEAR 1", p1x + 262, mb - 440, 125, "head", "cream", t_in=L(9) + 0.1, align="left", track=0.06, z=74, t_out=t_away)
    lab(F.BRICK_USD_KEY, p1x + 262, mb - 280, 92, "noteb", "mute", t_in=L(9) + 0.25, align="left", track=0.05, z=74, t_out=t_away,
        max_w=960)
    lab("EXAMPLE", p1x + 262, mb - 150, 92, "noteb", "mute", t_in=L(9) + 0.35, align="left", track=0.08, z=74, t_out=t_away)
    # the whole chart (lines 10, 11)
    lab(F.TOTAL_TXT, xd, R2 + 1500, 760, "fig", "yellow", t_in=L(10), t_land=t11_one, track=0.0, max_w=3200, z=74, halo=0.8)
    lab("EXTRA PAY  \u00b7  " + F.YEARS_TXT + "  \u00b7  BEFORE TAX", xd, R2 + 1760, 210, "head", "cream", t_in=t11_one + 0.2,
        track=0.05, max_w=3150, z=74)
    lab(F.FORMULA_TXT, xd, R2 + 1950, 150, "noteb", "mute", t_in=t11_one + 0.5, track=0.03, max_w=3000, z=74)
    lab("YEAR 1: " + F.YEAR1_TXT, mx0 - 20, mb + 330, 190, "head", "cream", t_in=t10_three, align="left", track=0.04, z=74)
    lab("YEAR 30: " + F.YEAR30_TXT, mx0 + money.w + 20, mb + 330, 190, "head", "yellow", t_in=t10_thirty + 0.2, align="right",
        track=0.04, z=74)
    lab(F.BRICK_USD_KEY + "  \u00b7  " + F.RAISE_TXT, xd, mb + 560, 175, "noteb", "cream", t_in=t10_raises, track=0.05,
        max_w=3150, z=74)
    lab(F.EXAMPLE_TXT, xd, mb + 750, 150, "noteb", "mute", t_in=t10_raises + 0.2, track=0.06, max_w=3100, z=74)
    d_close = (p1x - 260, mb - 1350, p1x + 1250, mb + 120)
    d_box = (XR - 1700, R2 + 600, XR + 1700, mb + 820)

    # ============================================================ E: the lesson (line 12)
    xe = XR
    lab("THE LESSON", xe, R1 + 980, 400, "head", "cream", t_in=L(12) - 0.3, track=0.08, max_w=3100, z=74)
    lab("EVERY RAISE IS A % OF YOUR PAY", xe, R1 + 1320, 230, "head", "cream", t_in=t12_every - 0.05, track=0.04, max_w=3100, z=74)
    fy0, fy1 = R1 + 2900, R1 + 3440
    add(Footing(xe - 1550, fy0, xe + 1550, fy1, t_in=t12_first - 0.15))
    lab("FIRST SALARY", xe, fy0 + 380, 330, "stencil", "ink", t_in=t12_first - 0.05, track=0.05, max_w=2850, z=74)
    lab("= THE BASE", xe, fy1 + 560, 560, "fig", "yellow", t_in=t12_base - 0.1, track=0.03, max_w=3100, z=74, sound="impact")
    lab("A 3% RAISE = \u00d71.03", xe, fy1 + 800, 180, "noteb", "mute", t_in=t12_mult + 0.2, track=0.05, max_w=3000, z=74)
    n_c = 5
    cbw, cbh, cbg = 460.0, 150.0, 20.0
    t_c0, t_c1 = t12_every - 0.05, t12_mult + 0.35
    for k in range(n_c):
        wk = 2150 * (1 + F.RAISE) ** (k + 1)
        yk = fy0 - k * (cbh + cbg)
        tk = t_c0 + (t_c1 - t_c0) * k / (n_c - 1)
        add(Course(xe - 230, yk, wk, tk, dur=0.25, offset=(k % 2 == 1), bw=cbw, bh=cbh, gap=cbg))
        lab("\u00d71.03", xe - 230 + wk / 2 + 45, yk - 12, 200, "head", "pale", t_in=tk + 0.15, align="left", track=0.0, z=74,
            halo=0.9)
    e_box = (XR - 1700, R1 + 600, XR + 1700, fy1 + 860)

    # ============================================================ F: the checklist (line 13)
    xf = XR
    lab("HOW TO ASK", xf, R0 + 1000, 420, "head", "cream", t_in=L(13) - 0.3, track=0.08, max_w=3100, z=74)
    add(Plywood(xf - 1600, R0 + 1300, xf + 1600, R0 + 3720, t_in=L(13) - 0.35, rot=0.0))
    rows = [("ASK ONCE", t13_once), ("POLITELY", t13_pol), ("MARKET NUMBER", t13_market)]
    for i, (s_, tk) in enumerate(rows):
        yb = R0 + 1980 + i * 690
        add(Box(xf - 1180, yb - 130, 260, t_in=L(13) - 0.3))
        lab(s_, xf - 900, yb, 330, "head", "ink", t_in=L(13) - 0.25 + 0.08 * i, align="left", track=0.04, max_w=2300, z=74)
        add(Tick(xf - 1165, yb - 150, 330, tk - 0.05))
    lab("MARKET NUMBER = WHAT THE SAME ROLE PAYS", xf, R0 + 4030, 185, "noteb", "cream", t_in=t13_market + 0.15, track=0.04,
        max_w=3100, z=74)
    lab("EDUCATION, NOT ADVICE", xf, R0 + 4260, 150, "noteb", "mute", t_in=t13_market + 0.3, track=0.06, z=74)
    f_box = (XR - 1700, R0 + 600, XR + 1700, R0 + 4320)

    # ============================================================ camera
    boxWide = (XL - HW - 250, R0 - 200, XR + HW + 250, R1 + 5200)
    z0 = frame(0.0, *a_box, rot=-0.1, strength=0.18, light=(XL, R0 + 2600))
    frame(t1_more, *a_box, rot=-0.06, k=1.02, strength=0.18, light=(XL, R0 + 2600))
    frame(t2_six, *a_box, rot=0.04, k=1.03, strength=0.2, light=(XL, R0 + 3800))
    frame(E(2) + 0.05, *a_box, rot=0.02, k=1.035, strength=0.2, light=(XL, R0 + 3800))
    frame(L(3) + 0.35, *b_box_top, rot=0.08, strength=0.22, light=(XL, R1 + 1700))
    frame(E(3) - 0.2, *b_box_top, rot=0.05, k=1.03, strength=0.22, light=(XL, R1 + 1700))
    frame(t4_sixty + 0.1, *b_box, rot=-0.06, strength=0.22, light=(XL, gy0 + 900))
    frame(E(4) + 0.05, *b_box, rot=-0.03, k=1.025, strength=0.22, light=(XL, gy0 + 1300))
    frame(L(5) + 0.3, cx_[0] - 760, cb - 1650, cx_[0] + 760, cb + 680, rot=0.12, strength=0.22, light=(cx_[0], cb - 600))
    frame(t5_got, cx_[0] - 760, cb - 1650, cx_[0] + 760, cb + 680, rot=0.09, k=1.03, strength=0.22, light=(cx_[0], cb - 600))
    frame(L(6) + 0.3, XL - 1700, cb - 1800, XL + 900, cb + 680, rot=0.05, strength=0.22, light=(cx_[1] - 400, cb - 700))
    frame(t6_not, XL - 1700, cb - 1800, XL + 900, cb + 680, rot=0.03, k=1.02, strength=0.22, light=(cx_[1] - 400, cb - 700))
    frame(t7_sixty + 0.2, *c_box, rot=0.02, k=1.03, strength=0.22, light=(cx_[0], cb - 1200))
    frame(L(8) + 0.25, *c_box, rot=0.0, k=1.035, strength=0.22, light=(xc, cb - 900))
    frame(E(8) + 0.05, *c_box, rot=-0.02, k=1.03, strength=0.22, light=(xc, cb - 900))
    frame(L(9) + 0.35, *d_close, rot=-0.15, zmax=2.6, strength=0.2, light=(p1x + 400, mb - 600))
    frame(t9_start, *d_close, rot=-0.1, zmax=2.6, k=1.04, strength=0.2, light=(p1x + 400, mb - 600))
    frame(E(9) + 0.05, *d_close, rot=-0.08, zmax=2.6, k=1.05, strength=0.2, light=(p1x + 400, mb - 600))
    frame(t10_thirty + 0.3, *d_box, rot=0.05, strength=0.22, light=(xd, mb - 1300))
    frame(t11_one + 0.2, *d_box, rot=0.03, k=1.02, strength=0.22, light=(xd, R2 + 2400))
    frame(E(11) + 0.05, *d_box, rot=0.02, k=1.03, strength=0.22, light=(xd, R2 + 2400))
    frame(L(12) + 0.3, *e_box, rot=-0.07, strength=0.22)
    frame(E(12) + 0.05, *e_box, rot=-0.04, k=1.025, strength=0.22)
    frame(L(13) + 0.3, *f_box, rot=0.07, strength=0.22)
    frame(t13_market + 0.5, *f_box, rot=0.05, k=1.025, strength=0.22)
    t_wide = max(t13_market + 0.95, t13_because + 0.25)
    frame(t_wide, *boxWide, rot=-0.06, strength=0.3, radius=0.62 * FH / 0.3, light=(0, R1))
    frame(t_wide + 0.22, *boxWide, rot=-0.08, k=1.02, strength=0.3, radius=0.62 * FH / 0.3, light=(0, R1))
    t_A = hold0 - 0.06
    frame(t_A, *a_box, rot=-0.1, strength=0.18, light=(XL, R0 + 2600))

    def wob(t):
        hx = 7 * math.sin(t * 0.83 + 1.3) + 4 * math.sin(t * 1.71 + 0.2) + 2.5 * math.sin(t * 3.3)
        hy = 6 * math.sin(t * 0.67 + 2.1) + 3.5 * math.sin(t * 1.93 + 1.1) + 2 * math.sin(t * 2.9 + 0.5)
        hr = 0.12 * math.sin(t * 0.51 + 0.4) + 0.05 * math.sin(t * 1.37)
        return hx, hy, hr
    k0 = [k for k in film.cam_keys if k[0] == 0.0][0]
    w0 = wob(0.0)
    n0 = int(math.ceil((dur - 0.6) * 30))
    hold = [n / 30 for n in range(n0, int(math.floor(dur * 30)) + 1)] + [dur]
    assert t_wide + 0.3 < t_A < hold[0] - 0.05, ("no room for the loop", t_wide, t_A, hold[0])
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

    film.cue("impact", t1_sixty + 0.02, 0.12)
    film.cue("impact", t7_sixty + 0.02, 0.14)
    film.cue("shimmer", t7_sixty - 0.05, 0.1)
    film.cue("impact", t11_one + 0.02, 0.16)
    film.cue("shimmer", t11_one - 0.05, 0.12)
    film.cue("boom", t11_one + 0.05, 0.08)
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
    film._hits = dict(t0=0.0, l1=E(1) - 0.2, l2=t2_ask + 0.3, l3=t3_more + 0.2, l4=t4_yes + 0.5, l5=t5_got + 0.4,
                      l6=t6_not + 0.3, l7=t7_ahead + 0.3, l8=t8_first + 0.4, l9=t9_start + 0.3, l10=t10_thirty + 0.5,
                      l11=t11_tax + 0.3, l12=t12_mult + 0.5, l13=t13_market + 0.4, wide=t_wide + 0.3, end=dur - 0.2)
    film._timing_report = T.report()
    film._boxes = dict(A=a_box, B=b_box, BT=b_box_top, C=c_box, D=d_box, DC=d_close, E=e_box, F=f_box, WIDE=boxWide)
    return film
