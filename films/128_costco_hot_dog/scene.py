"""128 WHY IS THE COSTCO HOT DOG STILL $1.50? THE REAL REASON.  Vertical Short (1080x1920) on this film's own world,
THE COLD STORE (make_board.py textures): the inside wall of a walk-in freezer at night, seen straight on. Embossed
steel cold-store panels, frost crusting the seams and the frosted refrigerant pipes that frame every bay, caged
vapour-proof lamps, cold vapour drifting.

  THE IDEA    the price is FROZEN (the real photo of a hot dog and soda inside a block of clear ice); inflation is
              HEAT (five glass thermometers fill with ember, one scale); the membership is the card that opens the
              cold-store door (a plain MEMBER card, no logo) and its green light.
  THE TYPE    white stencil paint on the steel (Big Shoulders Stencil) for questions and figures; ice cyan = the
              frozen price, ember = inflation, green = the membership money; engraved Big Shoulders on aluminium
              (the nameplate), Space Mono on the stock tags, Encode Sans Condensed for notes. Every figure from
              facts.py; a placeholder until the word is spoken, then the figure lands whole.
  The wall is three bays wide and three tiers tall (x = C0, C1, C2; y = R0, R1, R2):
  A  (C0 R0)  frame 0 and the loop: COSTCO FOOD COURT / WHY IS IT STILL $1.50?, the frozen photo, $1.50 (SINCE
              1985) against ABOUT $4.50 (WITH INFLATION, 2025) (line 1); the lesson (10, 11) and the question again (12).
  T  (C0 R1)  five thermometers on one dollar scale, 1985 .. 2025, and the ice rod at $1.50 (line 2).
  B  (C0 R2)  two steel stock tags, JELINEK -> SINEGAL, ASKED HIM TO RAISE IT (line 3); the reply wiped into a
              frosted panel (line 4).
  C  (C1 R2)  the sign photo and the aluminium nameplate with the CEO's words, STILL $1.50 IN 2026 (line 5).
  D  (C1 R1)  the cold-store door: THE REAL / PRODUCT: ?, the card, the reader turns green, MEMBERSHIP (line 6).
  F  (C1 R0)  MEMBERSHIP FEES $5.9B, fed by the green-lit line from the reader (line 7).
  G  (C2 R0)  two sight-glass gauges on one scale: OPERATING PROFIT $11.7B, MEMBERSHIP FEES $5.9B, ABOUT HALF (line 8).
  M  (C2 R1)  84.1M PAID MEMBERS, 1 CARD = 1 MILLION (line 9).
  X  (C2 R2)  the evaporator (decor: the cold source).
Line 9 ends in a pull-back over the whole cold store; line 10 pushes into A (the lesson), line 12 pulls back to the
frame-0 key; the last 0.6 s hold it frame by frame, so the Short loops on the same picture. Everything that moves all
film long (vapour, sparkle, fans) runs a whole number of cycles.
World units are 4K px at zoom 1; a vertical frame at zoom z shows 3840/z x 6827/z. Resting frames keep lettering
between 8 % and 64 % of the height and 6 % and 86.5 % of the width; Band redraws dark steel below 65.5 % and above
6.1 % (captions, the fixed line and the player's icons sit on it).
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
from engine import (SAMPLING, Board, Film, Item, ease_in_out, ease_out_cubic, paint, partial_path, ramp,  # noqa: E402
                    text_width)

# ------------------------------------------------------------------ the look
BG = (7, 10, 13)
DIM = (2, 4, 6)
INK = (236, 244, 248)
MUTE = (156, 176, 190)
ICE = (120, 214, 250)
ICE_L = (214, 246, 255)
ICE_D = (30, 110, 150)
EMBER = (255, 118, 46)
EMBER_L = (255, 200, 140)
EMBER_D = (150, 44, 8)
GREEN = (64, 228, 138)
GREEN_L = (196, 255, 220)
GREEN_D = (16, 110, 64)
PLATE_INK = (30, 34, 40)
WARM = (255, 196, 128)
STEEL_D = (24, 30, 36)

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.08, 0.64        # a framed box sits between 8 % and 64 % of the height
LEFT_F, RIGHT_F = 0.06, 0.865    # ... and between 6 % and 86.5 % of the width

# ------------------------------------------------------------------ geography (world px, y down)
C0, C1, C2 = 0.0, 4800.0, 9600.0          # bay centres
R0, R1, R2 = 0.0, 5600.0, 11200.0         # tier centres
PANEL = 1200.0                             # cold-store panel width (vertical seams)
PIPE_R = 120.0                             # radius of the frosted pipes
PIPES = [R - 2900.0 for R in (R0, R1, R2)] + [R2 + 3300.0]      # horizontal pipes: the tops of the tiers
RISERS = [C0 - 2400.0, C1 - 2400.0, C2 - 2400.0, C2 + 2400.0]   # vertical risers between the bays
WALL = (RISERS[0] - 300, PIPES[0] - 700, RISERS[-1] + 300, PIPES[3] + 600)


# ------------------------------------------------------------------ helpers (as in films 120-127)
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


def loop_sin(t, dur, cycles, ph=0.0):
    """A sine that runs a whole number of cycles over the film (so the last frame matches the first)."""
    return math.sin(2 * math.pi * cycles * t / dur + ph)


CHROME = [(52, 58, 66), (150, 158, 168), (240, 246, 252), (190, 198, 208), (88, 96, 106), (38, 42, 48)]
CHROME_POS = [0.0, 0.18, 0.34, 0.5, 0.78, 1.0]


def chrome_h(y0, y1, a=255):
    return lin(0, y0, 0, y1, [c + (a,) for c in CHROME], CHROME_POS)


def chrome_v(x0, x1, a=255):
    return lin(x0, 0, x1, 0, [c + (a,) for c in CHROME], CHROME_POS)


def frost_in(c, res, rect, a=1.0, clip=None):
    """Hoar frost tiled over rect (optionally clipped to an rrect / path)."""
    if a <= 0.01:
        return
    c.save()
    if clip is not None:
        if isinstance(clip, skia.RRect):
            c.clipRRect(clip, True)
        else:
            c.clipPath(clip, skia.ClipOp.kIntersect, True)
    else:
        c.clipRect(rect, True)
    p = skia.Paint(AntiAlias=True)
    p.setAlphaf(min(1.0, a))
    tile_rect(c, tex(res, "frost", 512), rect, BOARD.FROST_W, 0, 0, p)
    c.restore()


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

    def appear(self, t, dur=0.3):
        return 1.0 if self.t_in <= 0 else min(1.0, max(0.0, (t - self.t_in) / dur))


# ------------------------------------------------------------------ the cold store (static furniture)
class ColdWall(Board):
    """The endless wall: embossed steel panels with a seam every PANEL world px, frost in the seams."""
    z = -100

    def __init__(self):
        super().__init__("steel.png", BOARD.STEEL_W)

    def draw(self, c, res, t):
        v = res.view
        tile_rect(c, tex(res, "steel", 1024), v, BOARD.STEEL_W, 0, 0)
        x = math.floor(v.left() / PANEL) * PANEL
        while x < v.right():
            c.drawRect(skia.Rect.MakeLTRB(x - 9, v.top(), x + 9, v.bottom()), paint((10, 13, 16), 0.85))
            c.drawRect(skia.Rect.MakeLTRB(x + 9, v.top(), x + 15, v.bottom()), paint((120, 138, 152), 0.22))
            c.drawRect(skia.Rect.MakeLTRB(x - 40, v.top(), x + 40, v.bottom()), paint((190, 214, 230), 0.035, blur=30))
            x += PANEL


class Pools(It):
    """Soft cool light pools under the lamps (on the wall, behind everything)."""
    z = -60

    def __init__(self, lamps):
        super().__init__(-5.0, None, None, False)
        self.lamps = lamps

    def bounds(self, res):
        return skia.Rect.MakeLTRB(*WALL)

    def draw(self, c, res, t):
        for (x, y) in self.lamps:
            c.drawCircle(x, y + 1500, 3600, rad(x, y + 1500, 3600, [(150, 190, 215, 34), (90, 130, 160, 14), (0, 0, 0, 0)], [0.0, 0.5, 1.0]))
            c.drawCircle(x, y + 260, 900, rad(x, y + 260, 900, [(210, 235, 250, 40), (0, 0, 0, 0)]))


class Pipe(It):
    """A frosted, insulated refrigerant pipe (horizontal or vertical) with steel straps and a frost crust."""
    z = 10

    def __init__(self, x0, y0, x1, y1, r=PIPE_R):
        super().__init__(-5.0, None, None, False)
        self.p, self.r = (x0, y0, x1, y1), r

    def bounds(self, res):
        x0, y0, x1, y1 = self.p
        return skia.Rect.MakeLTRB(min(x0, x1) - self.r - 200, min(y0, y1) - self.r - 200, max(x0, x1) + self.r + 200, max(y0, y1) + self.r + 300)

    def draw(self, c, res, t):
        x0, y0, x1, y1 = self.p
        r = self.r
        horiz = abs(y1 - y0) < 1
        if horiz:
            rect = skia.Rect.MakeLTRB(x0, y0 - r, x1, y0 + r)
            c.drawRect(skia.Rect.MakeLTRB(x0, y0 - r + 40, x1, y0 + r + 70), paint((0, 0, 0), 0.55, blur=50))
            c.drawRect(rect, lin(0, y0 - r, 0, y0 + r, [(70, 84, 96), (196, 214, 226), (150, 168, 182), (52, 62, 72)], [0.0, 0.3, 0.6, 1.0]))
            frost_in(c, res, rect, 0.75)
            c.drawRect(skia.Rect.MakeLTRB(x0, y0 - r * 0.62, x1, y0 - r * 0.38), paint((240, 250, 255), 0.25, blur=10))
            sx = math.ceil(x0 / 1600) * 1600 + 400
            while sx < x1:
                c.drawRect(skia.Rect.MakeLTRB(sx - 40, y0 - r - 14, sx + 40, y0 + r + 14), chrome_v(sx - 40, sx + 40, 220))
                c.drawRect(skia.Rect.MakeLTRB(sx - 26, y0 + r + 14, sx + 26, y0 + r + 70), paint((40, 46, 54), 0.9))
                sx += 1600
            crust = skia.Rect.MakeLTRB(x0, y0 + r - 10, x1, y0 + r + 90)
            frost_in(c, res, crust, 0.45)
        else:
            rect = skia.Rect.MakeLTRB(x0 - r, y0, x0 + r, y1)
            c.drawRect(skia.Rect.MakeLTRB(x0 - r + 50, y0, x0 + r + 60, y1), paint((0, 0, 0), 0.5, blur=50))
            c.drawRect(rect, lin(x0 - r, 0, x0 + r, 0, [(60, 72, 84), (180, 198, 212), (140, 158, 172), (46, 56, 66)], [0.0, 0.32, 0.6, 1.0]))
            frost_in(c, res, rect, 0.7)
            sy = math.ceil(y0 / 1800) * 1800 + 600
            while sy < y1:
                c.drawRect(skia.Rect.MakeLTRB(x0 - r - 14, sy - 40, x0 + r + 14, sy + 40), chrome_h(sy - 40, sy + 40, 220))
                sy += 1800


class Joint(It):
    """Where a pipe crosses a riser: a frosted elbow block."""
    z = 11

    def __init__(self, x, y):
        super().__init__(-5.0, None, None, False)
        self.x, self.y = x, y

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 400, self.y - 400, self.x + 400, self.y + 400)

    def draw(self, c, res, t):
        x, y, s = self.x, self.y, PIPE_R * 1.5
        c.drawRRect(rrect(x - s, y - s, x + s, y + s, 40), lin(x - s, y - s, x + s, y + s, [(190, 206, 218), (90, 104, 118)]))
        frost_in(c, res, skia.Rect.MakeLTRB(x - s, y - s, x + s, y + s), 0.85, rrect(x - s, y - s, x + s, y + s, 40))


class Lamp(It):
    """A caged vapour-proof bulkhead lamp, hung under a pipe."""
    z = 12

    def __init__(self, x, y):
        super().__init__(-5.0, None, None, False)
        self.x, self.y = x, y

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 700, self.y - 500, self.x + 700, self.y + 600)

    def draw(self, c, res, t):
        x, y = self.x, self.y
        w, h = 560, 260
        c.drawRect(skia.Rect.MakeLTRB(x - 24, y - 330, x + 24, y - h / 2), paint((50, 58, 66), 1.0))
        c.drawRRect(rrect(x - w / 2 - 40, y - h / 2 - 30, x + w / 2 + 40, y - h / 2 + 30, 20), chrome_h(y - h / 2 - 30, y - h / 2 + 30))
        c.drawOval(skia.Rect.MakeLTRB(x - w, y - h * 1.6, x + w, y + h * 2.0), rad(x, y, w * 1.2, [(220, 240, 255, 70), (0, 0, 0, 0)]))
        c.drawOval(skia.Rect.MakeLTRB(x - w / 2, y - h / 2, x + w / 2, y + h / 2), rad(x, y - 20, w * 0.55, [(255, 255, 255), (214, 236, 250), (150, 190, 215)], [0.0, 0.5, 1.0]))
        cage = paint((60, 70, 80), 0.95, stroke=16)
        c.drawOval(skia.Rect.MakeLTRB(x - w / 2, y - h / 2, x + w / 2, y + h / 2), cage)
        for k in (-0.3, 0.0, 0.3):
            c.drawLine(x + k * w, y - h / 2, x + k * w, y + h / 2, cage)
        c.drawLine(x - w / 2, y, x + w / 2, y, cage)


class Vapour(It):
    """Cold vapour: soft wisps drifting slowly across the wall (whole cycles: loops)."""
    z = 60

    def __init__(self, dur, wisps):
        super().__init__(-5.0, None, None, False)
        self.dur, self.wisps = dur, wisps

    def bounds(self, res):
        return skia.Rect.MakeLTRB(*WALL)

    def draw(self, c, res, t):
        v = res.view
        for (x, y, r, a, amp, cyc, ph) in self.wisps:
            xx = x + amp * loop_sin(t, self.dur, cyc, ph)
            yy = y + 0.25 * amp * loop_sin(t, self.dur, cyc + 1, ph * 1.7)
            if xx + r < v.left() or xx - r > v.right() or yy + r < v.top() or yy - r > v.bottom():
                continue
            k = 0.6 + 0.4 * (0.5 + 0.5 * loop_sin(t, self.dur, cyc, ph + 1.1))
            c.drawOval(skia.Rect.MakeLTRB(xx - r * 1.8, yy - r * 0.6, xx + r * 1.8, yy + r * 0.6),
                       rad(xx, yy, r * 1.8, [(210, 230, 245, int(255 * a * k)), (0, 0, 0, 0)]))


class Sparkle(It):
    """Frost crystals that catch the lamps: four-point glints that twinkle (whole cycles: loops)."""
    z = 62

    def __init__(self, dur, pts):
        super().__init__(-5.0, None, None, False)
        self.dur, self.pts = dur, pts

    def bounds(self, res):
        return skia.Rect.MakeLTRB(*WALL)

    def draw(self, c, res, t):
        v = res.view
        for (x, y, s, cyc, ph) in self.pts:
            if not (v.left() < x < v.right() and v.top() < y < v.bottom()):
                continue
            k = max(0.0, loop_sin(t, self.dur, cyc, ph)) ** 6
            if k < 0.02:
                continue
            p = paint((236, 248, 255), 0.85 * k, stroke=s * 0.12)
            c.drawLine(x - s, y, x + s, y, p)
            c.drawLine(x, y - s, x, y + s, p)
            c.drawCircle(x, y, s * 0.35, paint((255, 255, 255), 0.5 * k, blur=s * 0.3))


class Evaporator(It):
    """The cold source (decor, bay X): a fan-coil cabinet with three caged fans, fins and a frost beard."""
    z = 14

    def __init__(self, cx, cy, w, h, dur):
        super().__init__(-5.0, None, None, False)
        self.cx, self.cy, self.w, self.h, self.dur = cx, cy, w, h, dur

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.cx - self.w, self.cy - self.h, self.cx + self.w, self.cy + self.h)

    def draw(self, c, res, t):
        x0, y0 = self.cx - self.w / 2, self.cy - self.h / 2
        x1, y1 = x0 + self.w, y0 + self.h
        c.drawRRect(rrect(x0 + 60, y0 + 90, x1 + 60, y1 + 120, 60), paint((0, 0, 0), 0.6, blur=90))
        c.drawRRect(rrect(x0, y0, x1, y1, 60), lin(0, y0, 0, y1, [(92, 106, 118), (62, 74, 86), (44, 52, 62)]))
        for i in range(int((self.w - 240) / 60)):
            fx = x0 + 120 + i * 60
            c.drawLine(fx, y1 - 700, fx, y1 - 140, paint((24, 30, 36), 0.8, stroke=14))
        n = 3
        r = min(self.h * 0.27, self.w / (2 * n + 1))
        for i in range(n):
            fx = x0 + self.w * (i + 0.5) / n
            fy = y0 + self.h * 0.36
            c.drawCircle(fx, fy, r * 1.06, paint((20, 24, 28), 1.0))
            ang = 360.0 * 9 * t / self.dur + i * 37
            c.save(); c.translate(fx, fy); c.rotate(ang)
            for k in range(5):
                c.save(); c.rotate(k * 72)
                path = skia.Path()
                path.moveTo(0, 0); path.quadTo(r * 0.5, -r * 0.35, r * 0.92, -r * 0.08); path.quadTo(r * 0.55, r * 0.22, 0, 0)
                c.drawPath(path, paint((120, 134, 146), 0.85))
                c.restore()
            c.restore()
            c.drawCircle(fx, fy, r * 0.16, chrome_h(fy - r * 0.16, fy + r * 0.16))
            cage = paint((150, 164, 176), 0.7, stroke=12)
            for k in (0.35, 0.65, 0.95):
                c.drawCircle(fx, fy, r * k, cage)
            c.drawLine(fx - r, fy, fx + r, fy, cage); c.drawLine(fx, fy - r, fx, fy + r, cage)
        frost_in(c, res, skia.Rect.MakeLTRB(x0, y0, x1, y1), 0.55, rrect(x0, y0, x1, y1, 60))
        beard = skia.Path()
        beard.moveTo(x0 + 80, y1)
        rng = np.random.default_rng(5)
        xx = x0 + 80
        while xx < x1 - 80:
            d = float(rng.uniform(40, 120))
            beard.lineTo(xx + d / 2, y1 + float(rng.uniform(60, 260)))
            beard.lineTo(xx + d, y1)
            xx += d
        beard.close()
        c.drawPath(beard, lin(0, y1, 0, y1 + 260, [(230, 244, 252, 230), (170, 210, 230, 60)]))


# ------------------------------------------------------------------ the frozen price
class IceBlock(It):
    """A block of clear ice with the photo frozen inside: milky faces, cracks, bubbles, bevels, a frost foot."""
    z = 22

    def __init__(self, key, cx, cy, w, h, crop=(0.0, 0.0, 1.0, 1.0), t_in=-5.0):
        super().__init__(t_in, None, None, True)
        self.key, self.cx, self.cy, self.w, self.h, self.crop = key, cx, cy, w, h, crop

    def box(self):
        return self.cx - self.w / 2, self.cy - self.h / 2, self.cx + self.w / 2, self.cy + self.h / 2

    def bounds(self, res):
        x0, y0, x1, y1 = self.box()
        return skia.Rect.MakeLTRB(x0 - 300, y0 - 300, x1 + 300, y1 + 500)

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        x0, y0, x1, y1 = self.box()
        rr = rrect(x0, y0, x1, y1, 70)
        c.saveLayerAlpha(None, int(255 * a))
        c.drawRRect(rrect(x0 + 50, y0 + 110, x1 + 50, y1 + 140, 70), paint((0, 0, 0), 0.7, blur=90))
        c.save(); c.clipRRect(rr, True)
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), paint((60, 100, 124), 1.0))
        im = res.image(self.key)
        fx0, fy0, fx1, fy1 = self.crop
        src = skia.Rect.MakeLTRB(im.width() * fx0, im.height() * fy0, im.width() * fx1, im.height() * fy1)
        m = 0.045 * self.w
        dst = skia.Rect.MakeLTRB(x0 + m, y0 + m, x1 - m, y1 - m)
        c.drawImageRect(im, src, dst, SAMPLING, tinted((228, 240, 250), (8, 16, 24)))
        c.drawRect(dst, lin(0, y0, 0, y1, [(200, 235, 255, 60), (0, 0, 0, 0), (120, 190, 230, 50)], [0.0, 0.5, 1.0]))
        ice = load_img(res, "ice_body", res.prep / "ice.png", 1024)
        c.drawImageRect(ice, skia.Rect.MakeLTRB(x0, y0, x1, y1), SAMPLING, tinted((255, 255, 255), a=0.85))
        for (bx0, by0, bx1, by1) in ((x0, y0, x1, y0 + m * 1.3), (x0, y1 - m * 1.6, x1, y1), (x0, y0, x0 + m * 1.2, y1), (x1 - m * 1.2, y0, x1, y1)):
            frost_in(c, res, skia.Rect.MakeLTRB(bx0, by0, bx1, by1), 0.55)
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), lin(x0, y0, x0 + self.w * 0.6, y1,
                   [(255, 255, 255, 0), (255, 255, 255, 0), (255, 255, 255, 34), (255, 255, 255, 0)], [0.0, 0.42, 0.5, 0.6]))
        c.restore()
        c.drawRRect(rr, self._edge(x0, y0, x1, y1, 30, 1.0))
        c.drawRRect(rrect(x0 + 46, y0 + 46, x1 - 46, y1 - 46, 40), self._edge(x0, y0, x1, y1, 10, 0.45))
        rng = np.random.default_rng(3)
        xx = x0 + 120
        while xx < x1 - 160:
            ln = float(rng.uniform(60, 220)) if rng.random() < 0.55 else 0.0
            wd = float(rng.uniform(40, 80))
            if ln > 0:
                path = skia.Path()
                path.moveTo(xx, y1 - 8); path.lineTo(xx + wd / 2, y1 + ln); path.lineTo(xx + wd, y1 - 8); path.close()
                c.drawPath(path, lin(0, y1, 0, y1 + ln, [(236, 250, 255, 230), (150, 210, 235, 90)]))
            xx += wd + float(rng.uniform(30, 160))
        c.restore()

    @staticmethod
    def _edge(x0, y0, x1, y1, width, a):
        p = lin(x0, y0, x1, y1, [(250, 255, 255, int(240 * a)), (170, 226, 250, int(150 * a)), (70, 140, 180, int(120 * a))], [0.0, 0.45, 1.0])
        p.setStyle(skia.Paint.kStroke_Style)
        p.setStrokeWidth(width)
        return p


# ------------------------------------------------------------------ inflation: five thermometers
TUBE_W, LIQ_W, BULB_R = 210.0, 92.0, 165.0


class Scale(It):
    """The thermometers' shared dollar scale: faint frost lines across, $1 .. $5 at the left."""
    z = 24

    def __init__(self, x0, x1, base_y, unit, labels, t_in):
        super().__init__(t_in, None, None, False)
        self.x0, self.x1, self.base, self.unit, self.labels = x0, x1, base_y, unit, labels

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 600, self.base - self.unit * 6, self.x1 + 200, self.base + 200)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.4)
        if a <= 0.01:
            return
        for k, s in enumerate(self.labels, start=1):
            y = self.base - k * self.unit
            p = paint((190, 214, 230), 0.28 * a, stroke=8)
            p.setPathEffect(skia.DashPathEffect.Make([40, 30], 0))
            c.drawLine(self.x0 + 230, y, self.x1, y, p)
            dtext(c, res, s, self.x0, y + 55, 160, "mono", paint((0, 0, 0), 0.8 * a, blur=30), 0.0)
            dtext(c, res, s, self.x0, y + 55, 160, "mono", paint(MUTE, a), 0.0)


class Thermo(It):
    """A glass thermometer: the bulb glows ember; the column rises from 0 to value between t0 and t1."""
    z = 26

    def __init__(self, x, base_y, value, unit, t0, t1, top_value=5.3, t_in=-5.0):
        super().__init__(t_in, None, None, True)
        self.x, self.base, self.value, self.unit, self.t0, self.t1, self.topv = x, base_y, value, unit, t0, t1, top_value

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 500, self.base - self.topv * self.unit - 400, self.x + 500, self.base + 2 * BULB_R + 300)

    def cues(self):
        return [("tick", self.t1, 0.10, {})] if self.t1 > 0 else []

    def level(self, t):
        if t <= self.t0:
            return 0.0
        return self.value * ease_in_out(min(1.0, (t - self.t0) / max(0.05, self.t1 - self.t0)))

    def top_y(self, t=None):
        return self.base - (self.value if t is None else self.level(t)) * self.unit

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.35)
        if a <= 0.01:
            return
        x, b = self.x, self.base
        ty = b - self.topv * self.unit
        by = b + BULB_R * 0.85
        c.saveLayerAlpha(None, int(255 * a))
        c.drawRRect(rrect(x - TUBE_W / 2 + 40, ty + 40, x + TUBE_W / 2 + 40, by + 40, TUBE_W / 2), paint((0, 0, 0), 0.5, blur=50))
        c.drawCircle(x + 40, by + 40, BULB_R * 1.15, paint((0, 0, 0), 0.5, blur=50))
        glass = rrect(x - TUBE_W / 2, ty, x + TUBE_W / 2, b + 40, TUBE_W / 2)
        c.drawRRect(glass, paint((190, 224, 245), 0.12))
        lv = self.level(t)
        c.drawCircle(x, by, BULB_R * 2.2, rad(x, by, BULB_R * 2.2, [EMBER + (110,), EMBER + (0,)]))
        if lv > 0.001:
            yt = b - lv * self.unit
            col_r = skia.Rect.MakeLTRB(x - LIQ_W / 2, yt, x + LIQ_W / 2, by)
            c.drawRect(col_r.makeOutset(40, 40), paint(EMBER, 0.35, blur=50))
            c.drawRect(col_r, lin(x - LIQ_W / 2, 0, x + LIQ_W / 2, 0, [EMBER_D, EMBER, EMBER_L, EMBER, EMBER_D], [0.0, 0.25, 0.5, 0.75, 1.0]))
            c.drawCircle(x, yt, LIQ_W / 2, paint(EMBER_L, 1.0))
            c.drawCircle(x, yt, LIQ_W * 1.4, rad(x, yt, LIQ_W * 1.4, [(255, 230, 190, 150), (255, 140, 60, 0)]))
        c.drawCircle(x, by, BULB_R, rad(x - BULB_R * 0.3, by - BULB_R * 0.3, BULB_R * 1.3, [EMBER_L, EMBER, EMBER_D], [0.0, 0.45, 1.0]))
        c.drawRect(skia.Rect.MakeLTRB(x - LIQ_W / 2, b - 10, x + LIQ_W / 2, by), lin(x - LIQ_W / 2, 0, x + LIQ_W / 2, 0, [EMBER_D, EMBER, EMBER_L, EMBER, EMBER_D], [0.0, 0.25, 0.5, 0.75, 1.0]))
        rim = paint((220, 240, 252), 0.55, stroke=12)
        c.drawRRect(glass, rim)
        c.drawCircle(x, by, BULB_R, rim)
        c.drawLine(x - TUBE_W * 0.28, ty + TUBE_W * 0.5, x - TUBE_W * 0.28, b - 40, paint((255, 255, 255), 0.35, stroke=14))
        c.drawCircle(x - BULB_R * 0.38, by - BULB_R * 0.38, BULB_R * 0.18, paint((255, 255, 255), 0.55, blur=8))
        c.restore()


class IceRod(It):
    """The frozen price as a level: an ice bar at $1.50 across the thermometers that draws on left to right."""
    z = 30

    def __init__(self, x0, x1, y, t_in, dur=0.6, h=56.0):
        super().__init__(t_in, None, None, True)
        self.x0, self.x1, self.y, self.dur, self.h = x0, x1, y, dur, h

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, self.y - 300, self.x1 + 200, self.y + 300)

    def cues(self):
        return [("shimmer", self.t_in, 0.12, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or t < self.t_in:
            return
        u = ease_out_cubic(min(1.0, (t - self.t_in) / self.dur))
        xe = self.x0 + (self.x1 - self.x0) * u
        y, h = self.y, self.h
        r = skia.Rect.MakeLTRB(self.x0, y - h / 2, xe, y + h / 2)
        c.drawRect(r.makeOutset(30, 30), paint(ICE, 0.45 * a, blur=40))
        c.drawRRect(skia.RRect.MakeRectXY(r, h / 2, h / 2), lin(0, y - h / 2, 0, y + h / 2, [ICE_L + (int(255 * a),), ICE + (int(230 * a),), ICE_D + (int(220 * a),)]))
        frost_in(c, res, r, 0.5 * a)


# ------------------------------------------------------------------ the quote: stock tags, arrow, frosted panel
class StockTag(It):
    """A steel stock tag on a wire from a hook: drops in at t_in and swings to rest."""
    z = 34

    def __init__(self, cx, top, w, h, rows, t_in, hook_y, rot=0.0):
        super().__init__(t_in, None, None, True)
        self.cx, self.top, self.w, self.h, self.rows, self.hook_y, self.rot = cx, top, w, h, rows, hook_y, rot

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.cx - self.w, self.hook_y - 200, self.cx + self.w, self.top + self.h + 400)

    def cues(self):
        return [("drop", self.t_in, 0.14, {})] if self.t_in > 0 else []

    def angle(self, t):
        if self.t_in <= 0:
            return self.rot
        s = max(0.0, t - self.t_in)
        return self.rot + 9.0 * math.exp(-s * 2.2) * math.cos(s * 7.5)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.2)
        if a <= 0.01:
            return
        u = 1.0 if self.t_in <= 0 else ease_out_cubic(min(1.0, (t - self.t_in) / 0.35))
        cx, top, w, h = self.cx, self.top, self.w, self.h
        hole_y = top + 0.13 * h
        c.saveLayerAlpha(None, int(255 * a))
        c.save()
        c.translate(0, -500 * (1 - u))
        c.drawCircle(cx, self.hook_y, 50, chrome_h(self.hook_y - 50, self.hook_y + 50))
        c.rotate(self.angle(t), cx, self.hook_y)
        c.drawLine(cx, self.hook_y, cx - 0.18 * w, hole_y, paint((170, 180, 190), 0.95, stroke=12))
        c.drawLine(cx, self.hook_y, cx + 0.18 * w, hole_y, paint((170, 180, 190), 0.95, stroke=12))
        body = rrect(cx - w / 2, top, cx + w / 2, top + h, 70)
        c.drawRRect(rrect(cx - w / 2 + 50, top + 80, cx + w / 2 + 50, top + h + 100, 70), paint((0, 0, 0), 0.7, blur=70))
        c.drawRRect(body, lin(0, top, 0, top + h, [(222, 228, 234), (190, 198, 206), (160, 170, 180)]))
        frost_in(c, res, skia.Rect.MakeLTRB(cx - w / 2, top, cx + w / 2, top + h * 0.22), 0.45, body)
        p = paint((90, 100, 110), 0.9, stroke=14)
        c.drawRRect(body, p)
        for hx in (cx - 0.18 * w, cx + 0.18 * w):
            c.drawCircle(hx, hole_y, 40, paint(STEEL_D, 1.0))
            c.drawCircle(hx, hole_y, 40, paint((120, 130, 140), 1.0, stroke=10))
        for (txt, size, font, rgb, y) in self.rows:
            dtext(c, res, txt, cx, top + y, size, font, paint((255, 255, 255), 0.5), 0.02, "center")
            dtext(c, res, txt, cx, top + y - 5, size, font, paint(rgb, 1.0), 0.02, "center")
        c.restore()
        c.restore()


class Arrow(It):
    """An ember arrow along a quadratic curve that draws on, with a head at the end."""
    z = 38

    def __init__(self, p0, ctrl, p1, t_in, dur=0.45, width=38.0, rgb=EMBER):
        super().__init__(t_in, None, None, True)
        self.p0, self.ctrl, self.p1, self.dur, self.width, self.rgb = p0, ctrl, p1, dur, width, rgb
        path = skia.Path()
        path.moveTo(*p0); path.quadTo(*ctrl, *p1)
        self.path = path

    def bounds(self, res):
        xs = [self.p0[0], self.ctrl[0], self.p1[0]]
        ys = [self.p0[1], self.ctrl[1], self.p1[1]]
        return skia.Rect.MakeLTRB(min(xs) - 400, min(ys) - 400, max(xs) + 400, max(ys) + 400)

    def cues(self):
        return [("slide", self.t_in, 0.14, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or t < self.t_in:
            return
        u = ease_out_cubic(min(1.0, (t - self.t_in) / self.dur))
        part = partial_path(self.path, u)
        c.drawPath(part, paint((0, 0, 0), 0.6 * a, stroke=self.width * 1.8, blur=self.width * 0.5))
        c.drawPath(part, paint(self.rgb, 0.45 * a, stroke=self.width * 2.4, blur=self.width * 0.9))
        p = paint(self.rgb, a, stroke=self.width)
        p.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawPath(part, p)
        if u > 0.75:
            k = (u - 0.75) / 0.25
            m = skia.PathMeasure(self.path, False)
            L = m.getLength()
            pos, tan = m.getPosTan(L * u)
            ang = math.atan2(tan.y(), tan.x())
            hl = self.width * 3.6 * k
            for s_ in (-1, 1):
                hx = pos.x() - hl * math.cos(ang + s_ * 0.55)
                hy = pos.y() - hl * math.sin(ang + s_ * 0.55)
                c.drawLine(pos.x(), pos.y(), hx, hy, p)


class FrostPanel(It):
    """A patch of thick hoar frost on the steel (where the reply gets wiped in by hand)."""
    z = 30

    def __init__(self, x0, y0, x1, y1, t_in=-5.0):
        super().__init__(t_in, None, None, False)
        self.r = (x0, y0, x1, y1)

    def bounds(self, res):
        x0, y0, x1, y1 = self.r
        return skia.Rect.MakeLTRB(x0 - 300, y0 - 300, x1 + 300, y1 + 300)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.5)
        if a <= 0.01:
            return
        x0, y0, x1, y1 = self.r
        rr = rrect(x0, y0, x1, y1, 160)
        c.drawRRect(rrect(x0 - 60, y0 - 60, x1 + 60, y1 + 60, 220), paint((200, 225, 240), 0.10 * a, blur=80))
        c.drawRRect(rr, paint((150, 176, 194), 0.78 * a))
        frost_in(c, res, skia.Rect.MakeLTRB(x0, y0, x1, y1), a, rr)
        frost_in(c, res, skia.Rect.MakeLTRB(x0 + 300, y0 + 200, x1 - 300, y1 - 200), 0.5 * a, rr)


class FrostBloom(It):
    """Frost that grows over an area and melts again (the stencilled rows change under it)."""
    z = 76

    def __init__(self, x0, y0, x1, y1, events):
        super().__init__(-5.0, None, None, True)
        self.r, self.events = (x0, y0, x1, y1), events

    def bounds(self, res):
        x0, y0, x1, y1 = self.r
        return skia.Rect.MakeLTRB(x0 - 300, y0 - 300, x1 + 300, y1 + 300)

    def cues(self):
        return [("shimmer", te - 0.2, 0.10, {}) for te in self.events if te > 0]

    def level(self, t):
        k = 0.0
        for te in self.events:
            if te - 0.28 <= t <= te + 0.45:
                k = max(k, ease_in_out((t - te + 0.28) / 0.28) if t < te else 1 - ease_in_out((t - te) / 0.45))
        return k

    def draw(self, c, res, t):
        a = self.level(t)
        if a <= 0.01:
            return
        x0, y0, x1, y1 = self.r
        rr = rrect(x0, y0, x1, y1, 200)
        c.drawRRect(rr, paint((150, 176, 194), 0.82 * a, blur=60))
        frost_in(c, res, skia.Rect.MakeLTRB(x0, y0, x1, y1), a, rr)


# ------------------------------------------------------------------ the nameplate, the photo
class Nameplate(It):
    """A riveted brushed-aluminium plate (the engraved words are Labels in style 'plate')."""
    z = 32

    def __init__(self, x0, y0, x1, y1, t_in):
        super().__init__(t_in, None, None, True)
        self.r = (x0, y0, x1, y1)

    def bounds(self, res):
        x0, y0, x1, y1 = self.r
        return skia.Rect.MakeLTRB(x0 - 300, y0 - 300, x1 + 300, y1 + 400)

    def cues(self):
        return [("stamp", self.t_in + 0.12, 0.10, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.3)
        if a <= 0.01:
            return
        u = 1.0 if self.t_in <= 0 else ease_out_cubic(min(1.0, (t - self.t_in) / 0.35))
        x0, y0, x1, y1 = self.r
        c.save()
        c.translate(0, 220 * (1 - u))
        c.saveLayerAlpha(None, int(255 * a))
        c.drawRRect(rrect(x0 + 50, y0 + 80, x1 + 50, y1 + 100, 50), paint((0, 0, 0), 0.7, blur=80))
        body = rrect(x0, y0, x1, y1, 50)
        c.drawRRect(body, lin(0, y0, 0, y1, [(214, 220, 226), (192, 200, 208), (170, 178, 188)]))
        c.save(); c.clipRRect(body, True)
        rng = np.random.default_rng(8)
        for _ in range(110):
            yy = float(rng.uniform(y0, y1))
            c.drawLine(x0, yy, x1, yy, paint((255, 255, 255) if rng.random() < 0.5 else (120, 128, 138), 0.10, stroke=float(rng.uniform(3, 9))))
        c.restore()
        c.drawRRect(body, paint((255, 255, 255), 0.6, stroke=10))
        c.drawRRect(rrect(x0 + 40, y0 + 40, x1 - 40, y1 - 40, 30), paint((110, 118, 128), 0.6, stroke=8))
        for rx, ry in ((x0 + 110, y0 + 110), (x1 - 110, y0 + 110), (x0 + 110, y1 - 110), (x1 - 110, y1 - 110)):
            c.drawCircle(rx, ry, 46, rad(rx - 14, ry - 14, 60, [(250, 252, 255), (150, 158, 168), (90, 98, 108)], [0.0, 0.6, 1.0]))
        c.restore()
        c.restore()

    def dy(self, t):
        return 0.0 if self.t_in <= 0 else 220 * (1 - ease_out_cubic(min(1.0, max(0.0, (t - self.t_in) / 0.35))))


class Snap(It):
    """A photo print with a white border, taped to the cold steel (frost on the tape); slides up into place."""
    z = 20

    def __init__(self, key, cx, cy, w, rot, t_in, border=0.035):
        super().__init__(t_in, None, None, True)
        self.key, self.cx, self.cy, self.w, self.rot, self.border = key, cx, cy, w, rot, border
        self._h = None

    def height(self, res):
        if self._h is None:
            im = res.image(self.key)
            self._h = self.w * im.height() / im.width()
        return self._h

    def bounds(self, res):
        h = self.height(res)
        return skia.Rect.MakeLTRB(self.cx - self.w, self.cy - h, self.cx + self.w, self.cy + h)

    def cues(self):
        return [("slide", self.t_in, 0.16, {})] if self.t_in > 0 else []

    def box(self, res):
        h = self.height(res)
        b = self.w * self.border
        return self.cx - self.w / 2 - b, self.cy - h / 2 - b, self.cx + self.w / 2 + b, self.cy + h / 2 + b

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.25)
        if a <= 0.01:
            return
        u = 1.0 if self.t_in <= 0 else ease_out_cubic(min(1.0, (t - self.t_in) / 0.45))
        im = res.image(self.key)
        h = self.height(res)
        x0, y0, x1, y1 = self.box(res)
        c.save()
        c.translate(0, 260 * (1 - u))
        c.rotate(self.rot * (0.4 + 0.6 * u), self.cx, self.cy)
        c.saveLayerAlpha(None, int(255 * a))
        c.drawRect(skia.Rect.MakeLTRB(x0 + 40, y0 + 60, x1 + 40, y1 + 60), paint((0, 0, 0), 0.7, blur=70))
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), lin(0, y0, 0, y1, [(246, 248, 250), (222, 228, 232)]))
        dst = skia.Rect.MakeLTRB(self.cx - self.w / 2, self.cy - h / 2, self.cx + self.w / 2, self.cy + h / 2)
        c.drawImageRect(im, dst, SAMPLING, skia.Paint(AntiAlias=True))
        c.drawRect(dst, paint((0, 0, 0), 0.25, stroke=6))
        tw_, th_ = self.w * 0.2, self.w * 0.065
        for tx, ang in ((x0 + self.w * 0.08, -32), (x1 - self.w * 0.08, 32)):
            c.save(); c.translate(tx, y0 + th_ * 0.2); c.rotate(ang)
            r = skia.Rect.MakeXYWH(-tw_ / 2, -th_ / 2, tw_, th_)
            c.drawRect(r, paint((228, 236, 240), 0.75))
            frost_in(c, res, r, 0.6)
            c.restore()
        c.restore()
        c.restore()


# ------------------------------------------------------------------ the door, the reader, the card, the line
class Door(It):
    """The cold-store door: insulated steel slab in a steel jamb, chrome hinges, a lever latch. The latch jumps on
    t_catch; from t_open the door cracks open and warm light from the warehouse spills through the gap."""
    z = 16

    def __init__(self, x0, y0, x1, y1, t_catch, t_open, dur):
        super().__init__(-5.0, None, None, True)
        self.r, self.t_catch, self.t_open, self.dur = (x0, y0, x1, y1), t_catch, t_open, dur

    def bounds(self, res):
        x0, y0, x1, y1 = self.r
        return skia.Rect.MakeLTRB(x0 - 600, y0 - 400, x1 + 1400, y1 + 400)

    def cues(self):
        out = []
        if self.t_catch > 0:
            out.append(("stamp", self.t_catch, 0.16, {}))
        if self.t_open > 0:
            out.append(("click", self.t_open, 0.2, {}))
        return out

    def gap(self, t):
        return 0.0 if t < self.t_open else 150.0 * ease_out_cubic(min(1.0, (t - self.t_open) / 0.7))

    def draw(self, c, res, t):
        x0, y0, x1, y1 = self.r
        j = 130
        c.drawRect(skia.Rect.MakeLTRB(x0 - j + 60, y0 - j + 80, x1 + j + 60, y1 + j + 100), paint((0, 0, 0), 0.6, blur=90))
        c.drawRect(skia.Rect.MakeLTRB(x0 - j, y0 - j, x1 + j, y1 + j), lin(0, y0, 0, y1, [(96, 110, 122), (70, 82, 94)]))
        c.drawRect(skia.Rect.MakeLTRB(x0 - j, y0 - j, x1 + j, y0 - j + 24), paint((200, 220, 232), 0.4))
        g = self.gap(t)
        if g > 0:
            gr = skia.Rect.MakeLTRB(x1 - g, y0, x1, y1)
            c.drawRect(gr, lin(x1 - g, 0, x1, 0, [(255, 236, 200), (255, 190, 120)]))
            c.drawOval(skia.Rect.MakeLTRB(x1 - 1500, y0 - 600, x1 + 1500, y1 + 600),
                       rad(x1, (y0 + y1) / 2, 2400, [WARM + (int(120 * g / 150),), WARM + (0,)]))
        slab = skia.Rect.MakeLTRB(x0, y0, x1 - g, y1)
        c.save(); c.clipRect(slab, True)
        tile_rect(c, tex(res, "steel", 1024), slab, BOARD.STEEL_W * 0.7, 0, 0, tinted((330, 340, 352)))
        c.drawRect(slab, lin(x0, 0, x1, 0, [(255, 255, 255, 18), (0, 0, 0, 0), (0, 0, 0, 60)]))
        c.restore()
        c.drawRect(slab, paint((20, 22, 26), 1.0, stroke=40))
        frost_in(c, res, skia.Rect.MakeLTRB(x0, y0, x1 - g, y0 + 160), 0.6)
        frost_in(c, res, skia.Rect.MakeLTRB(x0, y0, x0 + 120, y1), 0.45)
        frost_in(c, res, skia.Rect.MakeLTRB(x1 - g - 120, y0, x1 - g, y1), 0.45)
        for hy in (y0 + 700, y1 - 900):
            c.drawRRect(rrect(x0 - 150, hy - 260, x0 + 170, hy + 260, 40), chrome_v(x0 - 150, x0 + 170))
            c.drawRRect(rrect(x0 - 150, hy - 260, x0 + 170, hy + 260, 40), paint((40, 44, 50), 0.8, stroke=10))
        hx, hy = x1 - g - 250, (y0 + y1) / 2 + 600
        ang = 0.0
        if self.t_catch <= t < self.t_catch + 0.6:
            s = t - self.t_catch
            ang = 14 * math.exp(-s * 6) * math.cos(s * 22)
        if t >= self.t_open:
            ang += 32 * ease_out_cubic(min(1.0, (t - self.t_open) / 0.3))
        c.drawRRect(rrect(hx - 150, hy - 300, hx + 150, hy + 300, 50), lin(0, hy - 300, 0, hy + 300, [(120, 130, 140), (70, 78, 88)]))
        c.save(); c.rotate(ang, hx, hy)
        c.drawRRect(rrect(hx - 900, hy - 70, hx + 40, hy + 70, 70), chrome_h(hy - 70, hy + 70))
        c.restore()
        c.drawCircle(hx, hy, 110, rad(hx - 30, hy - 30, 140, [(250, 252, 255), (150, 158, 168), (70, 76, 86)], [0.0, 0.55, 1.0]))


class Reader(It):
    """A card reader on the wall: a steel box, a contactless face, an LED that turns from red to green at t_ok."""
    z = 28

    def __init__(self, cx, cy, w, h, t_ok):
        super().__init__(-5.0, None, None, True)
        self.cx, self.cy, self.w, self.h, self.t_ok = cx, cy, w, h, t_ok

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.cx - self.w * 2, self.cy - self.h * 1.5, self.cx + self.w * 2, self.cy + self.h * 1.5)

    def cues(self):
        return [("shimmer", self.t_ok + 0.05, 0.14, {})] if self.t_ok > 0 else []

    def draw(self, c, res, t):
        x0, y0 = self.cx - self.w / 2, self.cy - self.h / 2
        x1, y1 = x0 + self.w, y0 + self.h
        c.drawRRect(rrect(x0 + 40, y0 + 60, x1 + 40, y1 + 80, 60), paint((0, 0, 0), 0.7, blur=60))
        c.drawRRect(rrect(x0, y0, x1, y1, 60), lin(0, y0, 0, y1, [(70, 80, 90), (40, 46, 54)]))
        c.drawRRect(rrect(x0, y0, x1, y1, 60), paint((140, 154, 166), 0.7, stroke=10))
        cx, cy = self.cx, self.cy + self.h * 0.12
        ok = t >= self.t_ok
        k = ease_out_cubic(min(1.0, max(0.0, (t - self.t_ok) / 0.25))) if ok else 0.0
        for i, r in enumerate((0.16, 0.26, 0.36)):
            c.drawArc(skia.Rect.MakeLTRB(cx - r * self.w * 1.2, cy - r * self.w * 1.2, cx + r * self.w * 1.2, cy + r * self.w * 1.2),
                      -50, 100, False, paint(mix((150, 166, 180), GREEN, k), 0.8, stroke=16))
        lx0, lx1, ly = x0 + self.w * 0.2, x1 - self.w * 0.2, y0 + self.h * 0.12
        rgb = mix((200, 40, 30), GREEN, k)
        c.drawRRect(rrect(lx0, ly - 30, lx1, ly + 30, 30), paint(rgb, 0.55 + 0.45 * k))
        c.drawRRect(rrect(lx0 - 60, ly - 90, lx1 + 60, ly + 90, 90), paint(rgb, 0.35 * (0.4 + k), blur=60))
        if ok and t < self.t_ok + 1.2:
            s = (t - self.t_ok) / 1.2
            for d in (0.0, 0.25):
                ss = s - d
                if 0 < ss < 1:
                    c.drawCircle(cx, cy, self.w * (0.4 + 1.6 * ss), paint(GREEN, 0.6 * (1 - ss), stroke=20))
        if ok:
            c.drawCircle(cx, cy, self.w * 1.4, rad(cx, cy, self.w * 1.4, [GREEN + (int(70 * k),), GREEN + (0,)]))


class Card(It):
    """A plain member card (no logo, not any real card's design): frosted white, a green band, MEMBER, grey rows.
    keys = [(t, x, y, rot, scale)], eased between keys."""
    z = 40

    def __init__(self, keys, w, h, text, t_in, t_out=None):
        super().__init__(t_in, t_out, None, True)
        self.keys, self.w, self.h, self.text = keys, w, h, text

    def bounds(self, res):
        xs = [k[1] for k in self.keys]
        ys = [k[2] for k in self.keys]
        return skia.Rect.MakeLTRB(min(xs) - self.w * 2, min(ys) - self.w * 2, max(xs) + self.w * 2, max(ys) + self.w * 2)

    def cues(self):
        return [("slide", self.keys[0][0], 0.12, {})] if self.keys[0][0] > 0 else []

    def pose(self, t):
        ks = self.keys
        if t <= ks[0][0]:
            return ks[0][1:]
        for a_, b_ in zip(ks, ks[1:]):
            if t <= b_[0]:
                u = ease_in_out((t - a_[0]) / max(1e-6, b_[0] - a_[0]))
                return tuple(a_[i] + (b_[i] - a_[i]) * u for i in range(1, 5))
        return ks[-1][1:]

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.25)
        if a <= 0.01:
            return
        x, y, rot, s = self.pose(t)
        w, h = self.w, self.h
        c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
        c.saveLayerAlpha(None, int(255 * a))
        c.drawRRect(rrect(-w / 2 + 40, -h / 2 + 60, w / 2 + 40, h / 2 + 80, 60), paint((0, 0, 0), 0.6, blur=60))
        body = rrect(-w / 2, -h / 2, w / 2, h / 2, 60)
        c.drawRRect(body, lin(-w / 2, -h / 2, w / 2, h / 2, [(246, 250, 252), (214, 224, 232), (236, 242, 246)]))
        c.save(); c.clipRRect(body, True)
        c.drawRect(skia.Rect.MakeLTRB(-w / 2, h / 2 - h * 0.26, w / 2, h / 2), lin(-w / 2, 0, w / 2, 0, [GREEN_D, GREEN, GREEN_D]))
        c.drawRect(skia.Rect.MakeLTRB(-w / 2, -h / 2, w / 2, h / 2), lin(-w / 2, -h / 2, w * 0.1, h / 2,
                   [(255, 255, 255, 0), (255, 255, 255, 70), (255, 255, 255, 0)], [0.3, 0.5, 0.7]))
        c.restore()
        dtext(c, res, self.text, -w / 2 + w * 0.08, -h / 2 + h * 0.3, h * 0.22, "sten", paint(PLATE_INK, 1.0), 0.06)
        for i, ww in enumerate((0.55, 0.38)):
            c.drawRRect(rrect(-w / 2 + w * 0.08, -h / 2 + h * (0.42 + 0.13 * i), -w / 2 + w * (0.08 + ww), -h / 2 + h * (0.42 + 0.13 * i) + h * 0.06, h * 0.03), paint((150, 160, 170), 0.8))
        c.drawRRect(body, paint((255, 255, 255), 0.7, stroke=8))
        c.restore()
        c.restore()


class Line(It):
    """A conduit on the wall (a steel tube); from t_on a green light runs along it and stays lit, pulses travel."""
    z = 18

    def __init__(self, pts, t_on, dur=0.9):
        super().__init__(-5.0, None, None, True)
        self.pts, self.t_on, self.dur = pts, t_on, dur
        path = skia.Path()
        path.moveTo(*pts[0])
        for p in pts[1:]:
            path.lineTo(*p)
        self.path = path
        self.L = skia.PathMeasure(path, False).getLength()

    def bounds(self, res):
        xs = [p[0] for p in self.pts]
        ys = [p[1] for p in self.pts]
        return skia.Rect.MakeLTRB(min(xs) - 300, min(ys) - 300, max(xs) + 300, max(ys) + 300)

    def cues(self):
        return [("riser", self.t_on, 0.10, {"dur": self.dur})] if self.t_on > 0 else []

    def draw(self, c, res, t):
        p = paint((30, 36, 42), 1.0, stroke=70)
        p.setStrokeJoin(skia.Paint.kRound_Join)
        c.drawPath(self.path, paint((0, 0, 0), 0.5, stroke=90, blur=30))
        c.drawPath(self.path, p)
        c.drawPath(self.path, paint((120, 134, 146), 0.6, stroke=20))
        if t < self.t_on:
            return
        u = ease_in_out(min(1.0, (t - self.t_on) / self.dur))
        part = partial_path(self.path, u)
        c.drawPath(part, paint(GREEN, 0.45, stroke=120, blur=50))
        c.drawPath(part, paint(GREEN_L, 1.0, stroke=26))
        m = skia.PathMeasure(self.path, False)
        for k in range(3):
            d = ((t - self.t_on) * 2600 + k * self.L / 3) % self.L
            if d > self.L * u:
                continue
            pos, _ = m.getPosTan(d)
            c.drawCircle(pos.x(), pos.y(), 90, rad(pos.x(), pos.y(), 90, [(240, 255, 245, 230), GREEN + (0,)]))


class Junction(It):
    """A round steel junction lamp at the end of the green line; it lights green at t_on."""
    z = 19

    def __init__(self, x, y, t_on, r=110.0):
        super().__init__(-5.0, None, None, False)
        self.x, self.y, self.t_on, self.r = x, y, t_on, r

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 600, self.y - 600, self.x + 600, self.y + 600)

    def draw(self, c, res, t):
        x, y, r = self.x, self.y, self.r
        k = ease_out_cubic(min(1.0, max(0.0, (t - self.t_on) / 0.3))) if t >= self.t_on else 0.0
        c.drawCircle(x + 20, y + 30, r * 1.5, paint((0, 0, 0), 0.6, blur=30))
        c.drawCircle(x, y, r * 1.45, chrome_h(y - r * 1.45, y + r * 1.45))
        c.drawCircle(x, y, r, rad(x - r * 0.3, y - r * 0.3, r * 1.3, [mix((90, 100, 110), GREEN_L, k), mix((40, 46, 54), GREEN, k), mix((20, 24, 28), GREEN_D, k)], [0.0, 0.5, 1.0]))
        if k > 0:
            c.drawCircle(x, y, r * 4, rad(x, y, r * 4, [GREEN + (int(110 * k),), GREEN + (0,)]))


# ------------------------------------------------------------------ fees and profit, members
class Gauge(It):
    """A horizontal sight-glass gauge: a steel frame with bolts, a glass tube, liquid that fills to frac."""
    z = 26

    def __init__(self, x0, y, w, h, frac, t0, t1, rgb, rgb_l, rgb_d, t_in):
        super().__init__(t_in, None, None, True)
        self.x0, self.y, self.w, self.h, self.frac, self.t0, self.t1 = x0, y, w, h, frac, t0, t1
        self.rgb, self.rgb_l, self.rgb_d = rgb, rgb_l, rgb_d

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.y - self.h - 300, self.x0 + self.w + 300, self.y + self.h + 300)

    def cues(self):
        return [("riser", self.t0, 0.08, {"dur": max(0.3, self.t1 - self.t0)})] if self.t0 > 0 else []

    def inner(self):
        m = 120
        return self.x0 + m, self.x0 + self.w - m

    def level_x(self, t):
        a, b = self.inner()
        if t <= self.t0:
            k = 0.0
        else:
            k = self.frac * ease_in_out(min(1.0, (t - self.t0) / max(0.05, self.t1 - self.t0)))
        return a + (b - a) * k

    def draw(self, c, res, t):
        al = self.fade(t) * self.appear(t, 0.35)
        if al <= 0.01:
            return
        x0, y, w, h = self.x0, self.y, self.w, self.h
        c.saveLayerAlpha(None, int(255 * al))
        fr = rrect(x0, y - h / 2, x0 + w, y + h / 2, 60)
        c.drawRRect(rrect(x0 + 40, y - h / 2 + 60, x0 + w + 40, y + h / 2 + 80, 60), paint((0, 0, 0), 0.6, blur=60))
        c.drawRRect(fr, lin(0, y - h / 2, 0, y + h / 2, [(110, 122, 134), (70, 80, 92), (46, 54, 62)]))
        for bx in (x0 + 60, x0 + w - 60):
            for by in (y - h / 2 + 60, y + h / 2 - 60):
                c.drawCircle(bx, by, 26, rad(bx - 8, by - 8, 34, [(240, 244, 250), (110, 118, 128)]))
        a, b = self.inner()
        gh = h * 0.56
        tube = rrect(a, y - gh / 2, b, y + gh / 2, gh / 2)
        c.drawRRect(tube, paint((14, 18, 22), 1.0))
        xl = self.level_x(t)
        if xl > a + 1:
            lr = skia.Rect.MakeLTRB(a, y - gh / 2 + 18, xl, y + gh / 2 - 18)
            c.drawRect(lr.makeOutset(30, 30), paint(self.rgb, 0.35, blur=40))
            c.save(); c.clipRRect(tube, True)
            c.drawRect(lr, lin(0, y - gh / 2, 0, y + gh / 2, [self.rgb_l, self.rgb, self.rgb_d], [0.0, 0.4, 1.0]))
            c.drawRect(skia.Rect.MakeLTRB(xl - 30, y - gh / 2, xl + 6, y + gh / 2), paint((255, 255, 255), 0.5, blur=8))
            c.restore()
        c.drawRRect(tube, paint((210, 230, 244), 0.6, stroke=12))
        c.drawLine(a + gh / 2, y - gh * 0.3, b - gh / 2, y - gh * 0.3, paint((255, 255, 255), 0.3, stroke=12))
        c.restore()


class Dashed(It):
    """A dashed mark that draws on (the halfway mark)."""
    z = 36

    def __init__(self, x0, y0, x1, y1, t_in, rgb=GREEN, width=22.0, dur=0.35):
        super().__init__(t_in, None, None, True)
        self.p, self.rgb, self.width, self.dur = (x0, y0, x1, y1), rgb, width, dur

    def bounds(self, res):
        x0, y0, x1, y1 = self.p
        return skia.Rect.MakeLTRB(min(x0, x1) - 300, min(y0, y1) - 300, max(x0, x1) + 300, max(y0, y1) + 300)

    def cues(self):
        return [("snip", self.t_in, 0.10, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or t < self.t_in:
            return
        u = ease_out_cubic(min(1.0, (t - self.t_in) / self.dur))
        x0, y0, x1, y1 = self.p
        xe, ye = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
        c.drawLine(x0, y0, xe, ye, paint((0, 0, 0), 0.6 * a, stroke=self.width * 2, blur=self.width * 0.6))
        p = paint(self.rgb, a, stroke=self.width)
        p.setPathEffect(skia.DashPathEffect.Make([self.width * 3, self.width * 2], 0))
        c.drawLine(x0, y0, xe, ye, p)


class CardField(It):
    """n_full tiny cards in a grid plus a last fraction of one (1 card = 1 million members); they light green in
    order between t0 and t1."""
    z = 30

    def __init__(self, x0, y0, cols, cw, chh, gx, gy, n_full, frac, t0, t1, t_in):
        super().__init__(t_in, None, None, True)
        self.x0, self.y0, self.cols, self.cw, self.ch, self.gx, self.gy = x0, y0, cols, cw, chh, gx, gy
        self.n_full, self.frac, self.t0, self.t1 = n_full, frac, t0, t1

    def n_total(self):
        return self.n_full + (1 if self.frac > 0 else 0)

    def bounds(self, res):
        rows = math.ceil(self.n_total() / self.cols)
        return skia.Rect.MakeLTRB(self.x0 - 300, self.y0 - 300, self.x0 + self.cols * self.gx + 300, self.y0 + rows * self.gy + 300)

    def cues(self):
        return [("ticks", self.t0, 0.08, {})] if self.t0 > 0 else []

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.35)
        if a <= 0.01:
            return
        n = self.n_total()
        for i in range(n):
            r_, k_ = divmod(i, self.cols)
            x, y = self.x0 + k_ * self.gx, self.y0 + r_ * self.gy
            body = rrect(x, y, x + self.cw, y + self.ch, self.ch * 0.14)
            ti = self.t0 + (self.t1 - self.t0) * i / max(1, n - 1)
            u = min(1.0, max(0.0, (t - ti) / 0.12))
            c.drawRRect(body, paint((180, 200, 214), 0.28 * a))
            c.drawRRect(body, paint((200, 220, 232), 0.45 * a, stroke=8))
            if u > 0:
                wfrac = self.frac if (i == n - 1 and self.frac > 0) else 1.0
                lit = skia.Rect.MakeLTRB(x, y, x + self.cw * wfrac, y + self.ch)
                c.save(); c.clipRRect(body, True)
                c.drawRect(lit, lin(0, y, 0, y + self.ch, [GREEN_L, GREEN, GREEN_D]))
                c.restore()
                if wfrac == 1.0:
                    c.drawRect(skia.Rect.MakeLTRB(x + self.cw * 0.12, y + self.ch * 0.2, x + self.cw * 0.6, y + self.ch * 0.34), paint((255, 255, 255), 0.5 * u * a))
                c.drawRRect(body, paint(GREEN, 0.3 * u * a, blur=24))


# ------------------------------------------------------------------ type
class Label(It):
    """Type on the steel (or on a plate / tag). style: 'sten' (white stencil paint), 'ice' / 'ember' / 'green'
    (paint that glows in its colour), 'ink' (frost white with a dark halo), 'plate' (engraved on aluminium),
    'wipe' (wiped into frost by hand: dark steel showing through, revealed left to right). Rises in at t_in.
    A figure may wait in a placeholder slot (a dashed box with three dots, or ph='?') from t_in until t_land, when it
    lands whole with a small pop and a flash; it never shows any other number. dy_fn(t) moves it with its plate."""
    z = 70
    RGB = {"sten": INK, "ice": ICE, "ember": EMBER, "green": GREEN, "ink": INK, "plate": PLATE_INK, "wipe": (26, 34, 42)}
    LIGHT = {"ice": ICE_L, "ember": EMBER_L, "green": GREEN_L}

    def __init__(self, text, x, y, size, font="noteb", style="ink", rgb=None, t_in=-5.0, align="left", track=0.02,
                 t_land=None, max_w=None, sound=None, dy_fn=None, ph=None, t_out=None, rise=True):
        super().__init__(t_in, t_out, None, True)
        self.text, self.x, self.y, self.size, self.font, self.style = text, x, y, size, font, style
        self.rgb = rgb or self.RGB[style]
        self.align, self.track, self.t_land, self.max_w, self.sound = align, track, t_land, max_w, sound
        self.dy_fn, self.ph, self.rise = dy_fn, ph, rise

    def sz(self, res):
        if self.max_w:
            return min(self.size, self.max_w / max(1e-6, tw(res, self.text, 1000, self.font, self.track)) * 1000)
        return self.size

    def box(self, res):
        s = self.sz(res)
        w = tw(res, self.text, s, self.font, self.track)
        x0 = self.x - (w / 2 if self.align == "center" else w if self.align == "right" else 0)
        desc = 0.22 if any(ch in self.text for ch in "gjpqy,") else 0.04
        return x0, self.y - cap_h(res, self.font, s) * (1.1 if any(ch in self.text for ch in "$?\u201c\"'") else 1.0), x0 + w, self.y + s * desc

    def bounds(self, res):
        x0, y0, x1, y1 = self.box(res)
        return skia.Rect.MakeLTRB(x0 - 900, y0 - 900, x1 + 900, y1 + 1200)

    def cues(self):
        out = []
        if self.t_land is not None and self.t_land > 0:
            out.append((self.sound or "pop", self.t_land, 0.18, {}))
        elif self.sound and self.t_in > 0:
            out.append((self.sound, self.t_in, 0.08, {}))
        return out

    def ink(self, c, res, x, y, s, a):
        st, f, tr, al = self.style, self.font, self.track, self.align
        if st == "plate":
            dtext(c, res, self.text, x, y + 0.035 * s, s, f, paint((255, 255, 255), 0.55 * a), tr, al)
            dtext(c, res, self.text, x, y, s, f, paint(self.rgb, a), tr, al)
        elif st == "wipe":
            dtext(c, res, self.text, x, y, s, f, paint((20, 26, 32), 0.55 * a, blur=s * 0.05), tr, al)
            dtext(c, res, self.text, x, y + 0.03 * s, s, f, paint((236, 248, 255), 0.35 * a), tr, al)
            dtext(c, res, self.text, x, y, s, f, paint(self.rgb, 0.96 * a), tr, al)
        elif st in ("ice", "ember", "green"):
            dtext(c, res, self.text, x, y, s, f, paint((0, 0, 0), 0.8 * a, blur=s * 0.16), tr, al)
            dtext(c, res, self.text, x, y, s, f, paint(self.rgb, 0.5 * a, blur=s * 0.09), tr, al)
            ch = cap_h(res, f, s)
            p = lin(0, y - ch, 0, y, [self.LIGHT[st], self.rgb, self.rgb], [0.0, 0.55, 1.0])
            p.setAlphaf(a)
            dtext(c, res, self.text, x, y, s, f, p, tr, al)
        elif st == "sten":
            dtext(c, res, self.text, x, y, s, f, paint((0, 0, 0), 0.75 * a, blur=s * 0.12), tr, al)
            dtext(c, res, self.text, x, y, s, f, paint(self.rgb, 0.18 * a, blur=s * 0.05), tr, al)
            dtext(c, res, self.text, x, y, s, f, paint(self.rgb, a), tr, al)
        else:
            dtext(c, res, self.text, x, y, s, f, paint((0, 0, 0), 0.85 * a, blur=s * 0.2), tr, al)
            dtext(c, res, self.text, x, y, s, f, paint(self.rgb, a), tr, al)

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        s = self.sz(res)
        dy = 0.0
        reveal = None
        if self.t_in > 0 and self.t_land is None:
            u = (t - self.t_in) / (0.35 if self.style == "wipe" else 0.3)
            if u < 0:
                return
            if self.style == "wipe":
                reveal = min(1.0, u)
            elif u < 1:
                a *= max(0.0, u)
                if self.rise:
                    dy = 0.08 * s * (1 - ease_out_cubic(max(0.0, u)))
        c.save()
        if self.dy_fn:
            c.translate(0, self.dy_fn(t))
        if self.t_land is not None and t < self.t_land:
            x0, y0, x1, y1 = self.box(res)
            if self.t_in > 0:
                a *= min(1.0, max(0.0, (t - self.t_in) / 0.3))
            if a > 0.01:
                ch = y1 - y0
                mrgb = (110, 118, 128) if self.style in ("plate", "wipe") else MUTE
                p = paint(mrgb, 0.5 * a, stroke=max(8.0, s * 0.025))
                p.setPathEffect(skia.DashPathEffect.Make([s * 0.12, s * 0.08], 0))
                c.drawRRect(rrect(x0, y0 - ch * 0.08, x1, y1 + ch * 0.04, s * 0.1), p)
                cy = (y0 + y1) / 2
                if self.ph:
                    dtext(c, res, self.ph, (x0 + x1) / 2, cy + cap_h(res, self.font, s * 0.8) / 2, s * 0.8, self.font, paint(mrgb, 0.8 * a), 0.0, "center")
                else:
                    for k in (-1, 0, 1):
                        c.drawCircle((x0 + x1) / 2 + k * s * 0.22, cy, s * 0.045, paint(mrgb, 0.75 * a))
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
        if reveal is not None and reveal < 1:
            x0, y0, x1, y1 = self.box(res)
            c.clipRect(skia.Rect.MakeLTRB(x0 - 50, y0 - s, x0 - 50 + (x1 - x0 + 100) * ease_in_out(reveal), y1 + s), True)
        self.ink(c, res, self.x, y, s, a)
        if flash > 0:
            dtext(c, res, self.text, self.x, y, s, self.font, paint((255, 255, 255), 0.55 * flash * a, blur=s * 0.08), self.track, self.align)
        c.restore()


# ------------------------------------------------------------------ frame furniture
class Band(Item):
    """Bottom (top=False): from y down, the steel wall in deep shadow (world-anchored), so the captions and the fixed
    line sit on the same world and nothing of the story shows through. Top (top=True): a dark fade (the player's icons)."""
    z = 95

    def __init__(self, y, top, soft=0.022, tint=44):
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
        k = self.tint / 255.0
        tile_rect(c, tex(res, "steel", 1024), res.view, BOARD.STEEL_W, 0, 0, tinted((255 * k * 2.2, 255 * k * 2.2, 255 * k * 2.3)))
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
            dtext(c, res, s, x, y, fs, "note", paint((206, 216, 224), 0.92), 0.03, "center")
        c.restore()


# ------------------------------------------------------------------ build
def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    BOARD.make()
    res0 = doc.res()
    look = dict(board="steel.png", bg=BG, grade=(0.985, 1.0, 1.025), grain=0.022, glow=0.30, vignette=0.62, curve=0.22, dim=DIM)
    film = Film(dur, fps=30, look=look)
    kit.use_look("night")
    film.fade_in, film.fade_out = 0.0, 0.0                       # the last frame IS the first frame
    film.room_tone = [[0, dur]]
    add = film.add
    film._frames = []
    film._labels = []

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.26, zmax=1.6, radius=None):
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

    wall = ColdWall()
    film.items[film.items.index(film.board)] = wall
    film.board = wall
    hold0 = math.ceil((dur - 0.6) * 30) / 30                     # the last 0.6 s hold the frame-0 key

    # ============================================================ the cold store
    lamps = [(cx_, P + PIPE_R + 330) for P in PIPES[:3] for cx_ in (C0, C1, C2)]
    add(Pools(lamps))
    for P in PIPES:
        add(Pipe(WALL[0], P, WALL[2], P))
    for X in RISERS:
        add(Pipe(X, WALL[1], X, WALL[3]))
        for P in PIPES:
            add(Joint(X, P))
    for (lx, ly) in lamps:
        add(Lamp(lx, ly))
    rng = np.random.default_rng(128)
    wisps = []
    for _ in range(54):
        wisps.append((float(rng.uniform(WALL[0], WALL[2])), float(rng.uniform(WALL[1], WALL[3])), float(rng.uniform(500, 1300)),
                      float(rng.uniform(0.03, 0.07)), float(rng.uniform(200, 600)), int(rng.integers(1, 3)), float(rng.uniform(0, 6.28))))
    add(Vapour(dur, wisps))
    pts = []
    for P in PIPES:
        for _ in range(26):
            pts.append((float(rng.uniform(WALL[0], WALL[2])), P + float(rng.uniform(-PIPE_R, PIPE_R + 60)), float(rng.uniform(40, 90)),
                        int(rng.integers(2, 6)), float(rng.uniform(0, 6.28))))
    for X in RISERS:
        for _ in range(14):
            pts.append((X + float(rng.uniform(-PIPE_R, PIPE_R)), float(rng.uniform(WALL[1], WALL[3])), float(rng.uniform(40, 90)),
                        int(rng.integers(2, 6)), float(rng.uniform(0, 6.28))))
    add(Sparkle(dur, pts))
    add(Evaporator(C2, R2 - 600, 3300, 2700, dur))

    # ============================================================ A: frame 0, the question (line 1), lesson (10-11)
    t1_hot, t1_dollar, t1_nineteen, t1_why = W(1, "hot"), W(1, "dollar"), W(1, "nineteen"), W(1, "Why")
    t10_lesson, t10_cheap, t10_ask = W(10, "lesson"), W(10, "cheap"), W(10, "ask")
    t11_here, t11_member = W(11, "Here"), W(11, "membership")
    t12_hot = W(12, "hot")
    t_q_off = t10_lesson - 0.05                                   # frost blooms over the question
    t_l2_swap = t11_here - 0.05                                   # row 2 of the lesson turns into the answer
    t_q_back = t12_hot - 0.25                                     # frost blooms; the question comes back
    Y_KICK, Y_Q = R0 - 2080, R0 - 1560
    a_kick = lab(F.KICK_TXT, C0, Y_KICK, 230, "noteb", "ink", rgb=MUTE, align="center", track=0.06, max_w=3300, t_out=t_q_off)
    q_full = F.Q_TXT[0] + F.Q_TXT[1]
    q_size = min(440.0, 3300 / tw(res0, q_full, 1000, "sten", 0.02) * 1000)
    q_w0 = tw(res0, F.Q_TXT[0], q_size, "sten", 0.02)
    q_x0 = C0 - tw(res0, q_full, q_size, "sten", 0.02) / 2
    a_q1 = lab(F.Q_TXT[0], q_x0, Y_Q, q_size, "sten", "sten", track=0.02, t_out=t_q_off)
    a_q2 = lab(F.Q_TXT[1], q_x0 + q_w0, Y_Q, q_size, "sten", "ice", track=0.02, t_out=t_q_off)
    # the question again (from t_q_back: identical to frame 0 once risen)
    lab(F.KICK_TXT, C0, Y_KICK, 230, "noteb", "ink", rgb=MUTE, align="center", track=0.06, max_w=3300, t_in=t_q_back + 0.15)
    lab(F.Q_TXT[0], q_x0, Y_Q, q_size, "sten", "sten", track=0.02, t_in=t_q_back + 0.2)
    lab(F.Q_TXT[1], q_x0 + q_w0, Y_Q, q_size, "sten", "ice", track=0.02, t_in=t_q_back + 0.25)
    # the lesson in the same place
    lab(F.LESSON_TXT[0], C0, Y_KICK + 110, 370, "sten", "sten", align="center", track=0.02, max_w=3300, t_in=t10_cheap - 0.1, t_out=t_q_back)
    lab(F.LESSON_TXT[1], C0, Y_Q + 40, 380, "sten", "ice", align="center", track=0.02, max_w=3300, t_in=t10_ask - 0.05, t_out=t_l2_swap)
    lab(F.HERE_TXT[0] + " " + F.HERE_TXT[1], C0, Y_Q + 40, 380, "sten", "green", align="center", track=0.02, max_w=3300,
        t_in=t11_member - 0.1, t_out=t_q_back)
    add(FrostBloom(C0 - 1750, Y_KICK - 380, C0 + 1750, Y_Q + 160, [t_q_off + 0.25, t_l2_swap + 0.2, t_q_back + 0.2]))
    ice = add(IceBlock("P01", C0, R0 - 400, 3100, 1880, crop=(0.0, 0.08, 1.0, 0.99)))
    ix0, iy0, ix1, iy1 = ice.box()
    lab(F.P01_TXT, ix0 + 60, iy1 + 150, 118, "note", "ink", rgb=MUTE, align="left", track=0.04)
    VX_L, VX_R, VY = C0 - 840, C0 + 840, R0 + 1580
    lab(F.PRICE_TXT, VX_L, VY, 800, "sten", "ice", align="center", track=0.0, max_w=1500)
    lab(F.HOOK_L_SUB, VX_L, VY + 330, 260, "sten", "sten", align="center", track=0.06, max_w=1500)
    lab(F.HOOK_R_PRE, VX_R, VY - 640, 210, "noteb", "ember", align="center", track=0.12)
    lab(F.ABOUT_TXT, VX_R, VY, 800, "sten", "ember", align="center", track=0.0, max_w=1500)
    lab(F.HOOK_R_SUB, VX_R, VY + 320, 220, "noteb", "ink", rgb=EMBER_L, align="center", track=0.04, max_w=1500)

    class Divider(It):
        z = 40

        def bounds(self, res):
            return skia.Rect.MakeLTRB(C0 - 300, VY - 900, C0 + 300, VY + 600)

        def draw(self, c, res, t):
            c.drawRect(skia.Rect.MakeLTRB(C0 - 8, VY - 700, C0 + 8, VY + 380), lin(0, VY - 700, 0, VY + 380, [ICE + (0,), (220, 230, 240, 160), EMBER + (0,)]))
    add(Divider(-5.0, None, None, False))
    boxA = (C0 - 1700, R0 - 2330, C0 + 1700, VY + 420)
    boxA_top = (C0 - 1700, R0 - 2420, C0 + 1700, R0 + 120)

    # ============================================================ T: five thermometers (line 2)
    t2_adj, t2_infl, t2_four, t2_twenty = W(2, "Adjusted"), W(2, "inflation"), W(2, "four"), W(2, "twenty")
    UNIT = 500.0
    TBASE = R1 + 1230
    TX = [C0 - 1020 + i * 640 for i in range(5)]
    lab(F.T_HEAD_TXT, C0 - 1650, R1 - 1930, 470, "sten", "ember", t_in=L(2) - 0.25, track=0.02)
    lab(F.T_SUB_TXT, C0 - 1650, R1 - 1610, 210, "noteb", "ink", t_in=L(2) - 0.15, track=0.04, max_w=3300)
    lab(F.T_SRC_TXT, C0 - 1650, R1 - 1420, 150, "note", "ink", rgb=MUTE, t_in=L(2) - 0.1, track=0.06)
    add(Scale(C0 - 1660, C0 + 1650, TBASE, UNIT, F.T_SCALE, L(2) - 0.3))
    fill = [(L(2) - 0.05, L(2) + 0.35)]
    span = max(0.6, t2_four - (L(2) + 0.35))
    for i in range(1, 5):
        a_ = L(2) + 0.35 + span * (i - 1) / 4
        fill.append((a_, L(2) + 0.35 + span * i / 4))
    thermos = []
    for i, (yr, v, s) in enumerate(zip(F.YEARS, F.REAL, F.REAL_TXT)):
        th = add(Thermo(TX[i], TBASE, v, UNIT, fill[i][0], fill[i][1], top_value=5.1, t_in=L(2) - 0.3))
        thermos.append(th)
        lab(str(yr), TX[i], TBASE + 2 * BULB_R + 300, 240, "head", "ink", align="center", t_in=L(2) - 0.3, track=0.02)
        land = t2_four if i == 4 else None
        lab(s, TX[i], th.top_y() - 150, 230 if i < 4 else 260, "head", "ember" if i == 4 else "ink",
            rgb=None if i == 4 else EMBER_L, align="center", t_in=(fill[i][1] - 0.05) if i < 4 else L(2) - 0.1, t_land=land, track=0.0,
            sound="impact" if i == 4 else None)
    add(IceRod(C0 - 1420, C0 + 1650, TBASE - F.PRICE * UNIT, L(2) + 0.1))
    add(IceRod(C0 - 1650, C0 - 1320, TBASE + 2 * BULB_R + 540, L(2) + 0.3, dur=0.3, h=46))
    lab(F.T_ICE_TXT, C0 - 1230, TBASE + 2 * BULB_R + 620, 230, "noteb", "ice", t_in=L(2) + 0.3, track=0.04, max_w=2880)
    boxT = (C0 - 1700, R1 - 2480, C0 + 1700, TBASE + 2 * BULB_R + 700)

    # ============================================================ B: the tags and the reply (lines 3-4)
    t3_jel, t3_sin, t3_asking, t3_raise, t3_recalls = W(3, "Jelinek"), W(3, "Sinegal"), W(3, "asking"), W(3, "raise"), W(3, "recalls")
    t4_kill, t4_figure = W(4, "kill"), W(4, "Figure")
    TAG_W, TAG_H, TAG_TOP = 1460, 1060, R2 - 2120
    rows_j = [(F.JEL_TXT[0], 250, "noteb", PLATE_INK, 430), (F.JEL_TXT[1], 300, "noteb", PLATE_INK, 730), (F.JEL_TXT[2], 190, "mono", EMBER_D, 940)]
    rows_s = [(F.SIN_TXT[0], 250, "noteb", PLATE_INK, 430), (F.SIN_TXT[1], 300, "noteb", PLATE_INK, 730), (F.SIN_TXT[2], 190, "mono", EMBER_D, 940)]
    add(StockTag(C0 - 860, TAG_TOP, TAG_W, TAG_H, rows_j, min(t3_jel - 0.3, L(3) + 0.05), PIPES[2] + PIPE_R + 10, rot=-1.5))
    add(StockTag(C0 + 860, TAG_TOP, TAG_W, TAG_H, rows_s, W(3, "Jim") - 0.25, PIPES[2] + PIPE_R + 10, rot=1.2))
    add(Arrow((C0 - 860, TAG_TOP + TAG_H + 90), (C0, TAG_TOP + TAG_H + 520), (C0 + 760, TAG_TOP + TAG_H + 110), t3_sin - 0.05, dur=0.5))
    lab(F.ASK_TXT, C0, TAG_TOP + TAG_H + 560, 250, "noteb", "ember", align="center", t_in=t3_raise - 0.15, track=0.04, max_w=3300)
    lab(F.RECALL_TXT, C0, TAG_TOP + TAG_H + 790, 170, "note", "ink", rgb=MUTE, align="center", t_in=t3_recalls - 0.1, track=0.06, max_w=3300)
    PNL = (C0 - 1700, R2 - 100, C0 + 1700, R2 + 1560)
    add(FrostPanel(*PNL, t_in=L(4) - 0.45))
    lab(F.REPLY_TXT[0], C0, R2 + 560, 520, "head", "wipe", align="center", t_in=t4_kill - 0.35, track=0.02, max_w=3150, sound="slide")
    lab(F.REPLY_TXT[1], C0, R2 + 1260, 560, "head", "wipe", align="center", t_in=t4_figure - 0.1, track=0.02, max_w=3150, sound="slide")
    lab(F.REPLY_SRC1_TXT, C0, R2 + 1860, 220, "noteb", "ink", align="center", t_in=L(4) + 0.1, track=0.04, max_w=3300)
    lab(F.REPLY_SRC2_TXT, C0, R2 + 2080, 165, "note", "ink", rgb=MUTE, align="center", t_in=L(4) + 0.2, track=0.06, max_w=3300)
    boxB = (C0 - 1700, R2 - 2350, C0 + 1700, R2 + 2230)
    boxB3 = (C0 - 1700, R2 - 2350, C0 + 1700, R2 + 1000)
    boxB4 = (C0 - 1700, R2 - 700, C0 + 1700, R2 + 2130)

    # ============================================================ C: the sign photo and the nameplate (line 5)
    t5_ceo, t5_change, t5_around = W(5, "CEO"), W(5, "change"), W(5, "around")
    snap = add(Snap("P02", C1 - 80, R2 - 1560, 2300, -1.4, L(5) - 0.35))
    lab(F.P02_TXT, C1 - 1150, R2 - 730, 200, "noteb", "ink", t_in=L(5) - 0.2, track=0.05)
    lab(F.P02_CREDIT_TXT, C1 - 1150, R2 - 540, 125, "note", "ink", rgb=MUTE, t_in=L(5) - 0.2, track=0.04)
    NP = (C1 - 1680, R2 - 330, C1 + 1680, R2 + 1400)
    t_ceo_ = t5_ceo - 0.25
    plate = add(Nameplate(*NP, t_ceo_))
    for j, s in enumerate(F.VACHRIS_Q_TXT):
        lab(s, C1, R2 + 150 + j * 360, 330, "head", "plate", align="center", t_in=t_ceo_, track=0.03, max_w=3000, dy_fn=plate.dy, rise=False)
    lab(F.VACHRIS_BY_TXT, C1, R2 + 1240, 200, "noteb", "plate", rgb=(70, 78, 88), align="center", t_in=t_ceo_, track=0.06, max_w=3000, dy_fn=plate.dy, rise=False)
    lab(F.STILL_TXT, C1, R2 + 2030, 430, "sten", "ice", align="center", t_in=t5_around - 0.15, track=0.03, max_w=3300, sound="shimmer")
    boxC = (C1 - 1700, R2 - 2350, C1 + 1700, R2 + 2100)

    # ============================================================ D: the door, the reader, the card (line 6)
    t6_catch, t6_real, t6_product, t6_membership = W(6, "catch"), W(6, "real"), W(6, "product"), W(6, "membership")
    DOOR = (C1 - 1480, R1 - 2250, C1 + 420, R1 + 3000)
    door = add(Door(*DOOR, t6_catch - 0.05, t6_membership + 0.25, dur))
    DCX = (DOOR[0] + DOOR[2]) / 2
    lab(F.CATCH_TXT, DCX, R1 - 1950, 250, "sten", "ember", align="center", t_in=t6_catch - 0.1, track=0.12, sound="stamp")
    lab(F.DOOR1_TXT, DCX, R1 - 1500, 430, "sten", "sten", align="center", t_in=t6_real - 0.2, track=0.04)
    lab(F.DOOR2_TXT, DCX, R1 - 1020, 430, "sten", "sten", align="center", t_in=t6_product - 0.2, track=0.04)
    lab(F.MEMBERSHIP_TXT, DCX, R1 - 300, 400, "sten", "green", align="center", t_in=t6_product + 0.1, t_land=t6_membership,
        track=0.04, max_w=1700, ph="?", sound="impact")
    RD = (C1 + 1060, R1 + 120, 520, 820)
    add(Reader(*RD, t6_membership))
    card_keys = [(L(6) + 0.6, C1 + 1060, R1 - 1350, -9.0, 0.8), (t6_membership - 0.35, C1 + 1060, R1 - 1250, -6.0, 0.8),
                 (t6_membership, C1 + 1060, R1 + 120, 0.0, 0.76)]
    add(Card(card_keys, 1000, 630, F.CARD_TXT, L(6) + 0.4))
    boxD = (C1 - 1700, R1 - 2380, C1 + 1700, R1 + 1150)

    # ============================================================ F: membership fees (line 7)
    t7_fees, t7_five, t7_fiscal = W(7, "Fees"), W(7, "five"), W(7, "fiscal")
    add(Line([(RD[0], RD[1] - RD[3] / 2), (RD[0], R0 + 1230)], L(7) - 0.3, dur=0.8))
    add(Junction(RD[0], R0 + 1230, L(7) + 0.5))
    lab(F.F_HEAD_TXT, C1, R0 - 1700, 440, "sten", "sten", align="center", t_in=L(7) - 0.25, track=0.04, max_w=3300)
    lab(F.FEES_TXT, C1, R0 + 250, 1500, "sten", "green", align="center", t_in=L(7) - 0.2, t_land=t7_five, track=0.0, max_w=3200, sound="impact")
    lab(F.F_SUB_TXT, C1, R0 + 700, 230, "noteb", "ink", align="center", t_in=t7_fiscal - 0.1, track=0.04, max_w=3300)
    lab(F.F_SRC_TXT, C1, R0 + 960, 165, "note", "ink", rgb=MUTE, align="center", t_in=t7_fiscal, track=0.06, max_w=3300)
    boxF = (C1 - 1700, R0 - 2250, C1 + 1700, R0 + 1250)

    # ============================================================ G: two gauges on one scale (line 8)
    t8_equal, t8_half, t8_operating = W(8, "equal"), W(8, "half"), W(8, "operating")
    GX0, GW, GH = C2 - 1650, 3300, 470
    lab(F.G_HEAD_TXT, C2 - 1650, R0 - 1950, 220, "noteb", "ink", rgb=MUTE, t_in=L(8) - 0.3, track=0.08)
    op_w = tw(res0, F.OP_TXT, 430, "head", 0.0)
    lab(F.G_OP_TXT, C2 - 1650, R0 - 1500, 270, "noteb", "ink", t_in=L(8) - 0.25, track=0.04, max_w=3300 - op_w - 200)
    t_opfull = min(t8_equal + 0.3, t8_half - 0.3)
    lab(F.OP_TXT, C2 + 1650, R0 - 1500, 430, "head", "sten", align="right", t_in=L(8) - 0.25, t_land=t_opfull, track=0.0)
    add(Gauge(GX0, R0 - 1050, GW, GH, 1.0, L(8) - 0.1, t_opfull, (226, 236, 244), (255, 255, 255), (130, 146, 160), L(8) - 0.3))
    lab(F.G_FEES_TXT, C2 - 1650, R0 - 400, 280, "noteb", "green", t_in=L(8) - 0.25, track=0.04)
    gfee = add(Gauge(GX0, R0 + 50, GW, GH, F.FEES / F.OP_INC, -5.0, -4.0, GREEN, GREEN_L, GREEN_D, L(8) - 0.3))
    lab(F.FEES_TXT, gfee.level_x(99) + 90, R0 + 50 + 150, 400, "head", "green", t_in=L(8) - 0.25, track=0.0)
    ga, gb = gfee.inner()
    HX = (ga + gb) / 2
    add(Dashed(HX, R0 - 1380, HX, R0 + 420, t8_half - 0.25))
    lab(F.G_HALF_TXT, HX, R0 + 1000, 460, "sten", "green", align="center", t_in=t8_half - 0.05, track=0.04, max_w=3300)
    boxG = (C2 - 1700, R0 - 2250, C2 + 1700, R0 + 1250)

    # ============================================================ M: 84.1 million paid members (line 9)
    t9_eighty, t9_paid = W(9, "eighty"), W(9, "paid")
    lab(F.MEMBERS_TXT, C2, R1 - 1000, 1400, "sten", "green", align="center", t_in=L(9) - 0.25, t_land=t9_eighty, track=0.0, max_w=3300, sound="impact")
    lab(F.M_SUB_TXT, C2, R1 - 480, 440, "sten", "sten", align="center", t_in=t9_paid - 0.1, track=0.06)
    n_full = int(F.PAID_MEMBERS // F.CARD_UNIT)
    frac = F.PAID_MEMBERS / F.CARD_UNIT - n_full
    add(CardField(C2 - 1650, R1 - 150, 12, 240, 150, 276, 215, n_full, frac, L(9) - 0.05, t9_eighty, L(9) - 0.3))
    lab(F.CARD_UNIT_TXT, C2 - 1650, R1 + 1720, 180, "note", "ink", rgb=MUTE, t_in=t9_eighty, track=0.06, max_w=3300)
    lab(F.RENEW_TXT, C2 - 1650, R1 + 1960, 170, "note", "ink", rgb=MUTE, t_in=t9_eighty + 0.1, track=0.04, max_w=3300)
    boxM = (C2 - 1700, R1 - 2420, C2 + 1700, R1 + 2050)
    boxWall = (WALL[0] + 100, PIPES[0] - 300, WALL[2] - 100, R2 + 2500)

    # ============================================================ camera
    z0 = frame(0.0, *boxA, rot=-0.12, strength=0.22)
    frame(t1_hot + 0.1, *boxA, rot=-0.08, k=1.012, strength=0.24, light=(C0, R0 - 500))
    frame(t1_dollar + 0.1, *boxA, rot=-0.05, k=1.024, strength=0.24, light=(VX_L, VY - 300))
    frame(t1_why, *boxA, rot=-0.03, k=1.025, strength=0.24, light=(VX_R, VY - 300))
    frame(E(1) + 0.02, *boxA, rot=-0.02, k=1.03, strength=0.24, light=(VX_R, VY - 300))
    frame(L(2) + 0.3, *boxT, rot=0.1, strength=0.24)
    frame(t2_four + 0.2, *boxT, rot=0.06, k=1.02, strength=0.24, light=(TX[4], R1 - 300))
    frame(E(2) + 0.05, *boxT, rot=0.04, k=1.028, strength=0.24, light=(TX[3], R1))
    frame(L(3) + 0.3, *boxB3, rot=-0.08, strength=0.24)
    frame(E(3) + 0.05, *boxB3, rot=-0.05, k=1.015, strength=0.24)
    frame(L(4) + 0.3, *boxB, rot=0.06, strength=0.24, light=(C0, R2 + 400))
    frame(E(4) + 0.05, *boxB, rot=0.04, k=1.02, strength=0.24, light=(C0, R2 + 600))
    frame(L(5) + 0.3, *boxC, rot=-0.08, strength=0.24)
    frame(E(5) + 0.05, *boxC, rot=-0.05, k=1.015, strength=0.24)
    frame(L(6) + 0.35, *boxD, rot=0.08, strength=0.24)
    frame(t6_membership + 0.1, *boxD, rot=0.05, k=1.02, strength=0.24, light=(C1 + 300, R1 - 300))
    frame(E(6) + 0.05, *boxD, rot=0.03, k=1.03, strength=0.24, light=(C1 + 300, R1 - 300))
    frame(L(7) + 0.35, *boxF, rot=-0.08, strength=0.24)
    frame(E(7) + 0.05, *boxF, rot=-0.05, k=1.02, strength=0.24)
    frame(L(8) + 0.35, *boxG, rot=0.08, strength=0.24)
    frame(E(8) + 0.05, *boxG, rot=0.05, k=1.02, strength=0.24)
    frame(L(9) + 0.3, *boxM, rot=-0.06, strength=0.24)
    frame(max(t9_eighty + 0.6, E(9) - 0.1), *boxM, rot=-0.04, k=1.02, strength=0.24)
    frame(E(9) + 0.75, *boxWall, rot=0.0, strength=0.08, radius=1.2 * FH / 0.2)
    frame(E(9) + 1.05, *boxWall, rot=0.0, k=1.03, strength=0.08, radius=1.2 * FH / 0.2)
    frame(t10_cheap + 0.35, *boxA, rot=0.06, strength=0.24, light=(C0, R0 - 1500))
    frame(E(10) + 0.05, *boxA, rot=0.04, k=1.01, strength=0.24, light=(C0, R0 - 1500))
    frame(t11_member + 0.3, *boxA, rot=0.02, k=1.018, strength=0.24, light=(C0, R0 - 1500))
    t_A = hold0 - 0.06
    frame(t_A, *boxA, rot=-0.12, strength=0.22)

    def wob(t):
        hx = 7 * math.sin(t * 0.83 + 1.3) + 4 * math.sin(t * 1.71 + 0.2) + 2.5 * math.sin(t * 3.3)
        hy = 6 * math.sin(t * 0.67 + 2.1) + 3.5 * math.sin(t * 1.93 + 1.1) + 2 * math.sin(t * 2.9 + 0.5)
        hr = 0.12 * math.sin(t * 0.51 + 0.4) + 0.05 * math.sin(t * 1.37)
        return hx, hy, hr
    k0 = [k for k in film.cam_keys if k[0] == 0.0][0]
    w0 = wob(0.0)
    n0 = int(math.ceil((dur - 0.6) * 30))
    hold = [n / 30 for n in range(n0, int(math.floor(dur * 30)) + 1)] + [dur]
    assert t_A < hold[0] - 0.05 and t11_member + 0.6 < t_A, ("no room for the loop", t11_member, t_A, hold[0])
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
    assert t_q_back + 0.25 + 0.3 + 0.45 + 0.1 < hold0, ("the question is not back before the loop", t_q_back, hold0)

    add(Band(0.655, False))
    add(Band(0.061, True, soft=0.014))
    add(Disclaimer([F.DISCLAIMER_TXT]))

    film.cue("boom", t1_dollar + 0.02, 0.10)
    film.cue("riser", L(2) + 0.2, 0.08, dur=max(0.5, t2_four - L(2) - 0.2))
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
    film._hits = dict(t0=0.0, l1=E(1) - 0.2, l2=t2_four + 0.5, l3=t3_recalls + 0.4, l4=t4_figure + 0.6, l5=t5_around + 0.4,
                      l6=t6_membership + 0.5, l7=t7_fiscal + 0.4, l8=t8_half + 0.5, l9=t9_eighty + 0.5, wall=E(9) + 0.9,
                      l10=E(10) - 0.1, l11=E(11) - 0.05, l12=E(12) - 0.3, end=dur - 0.2)
    film._timing_report = T.report()
    film._boxes = dict(A=boxA, A_top=boxA_top, T=boxT, B=boxB, C=boxC, D=boxD, F=boxF, G=boxG, M=boxM, WALL=boxWall)
    return film
