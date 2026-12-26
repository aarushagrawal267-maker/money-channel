"""138: POWERBALL LUMP SUM VS ANNUITY: $2.04B WAS REALLY $997.6M.  Vertical Short (1080x1920) on this film's own world,
THE DRAW STUDIO AFTER THE BROADCAST (make_board.py textures): a lottery-draw TV studio at night, a black-violet velour
starcloth with fibre-optic twinkles, every cluster a glossy black acrylic set panel with a chrome trim inside a ring of
chasing marquee bulbs, the figures on amber / green / red LED dot-matrix boards, white numbered balls dropping into a
chrome tray, two push-button lamps (ANNUITY / CASH), a clear acrylic ball drum tumbling white balls.

  THE IDEA    frame 0: the jackpot board, ADVERTISED JACKPOT $2.04 BILLION in amber LEDs, WHAT WAS IT REALLY WORTH?, and a
              CASH VALUE row waiting as $???.? on dark LEDs; it lights $997.6 MILLION on 'Nine'. The draw: six balls drop
              into the tray, 1 WINNING TICKET, CALIFORNIA, the CASH lamp lights. The annuity: thirty amber bars light one
              by one, each 5% taller (to scale), +5%. TRUE SCALE: the thirty payments stack into one $2.04B column; the
              green cash column beside it rises to 48.9% of its height; an arrow '+ 29 YEARS OF INTEREST' climbs to the
              top and the thirty segments flash; a dashed HALF line shows the cash stops just under half; the top 37% of
              the cash turns red (TOP FEDERAL RATE) and falls away, leaving about $630M (30.8% of the column). The odds:
              the drum tumbles, 1 IN 292,201,338. The lesson: BIG NUMBER $2.04B -> TODAY'S CASH $997.6M.
  THE TYPE    Anton (figures, the question), Bungee (marquee headings), Asap Condensed ExtraBold / Bold / SemiBold
              (labels, notes); LED figures drawn dot by dot (5 x 7). Amber = the headline / the annuity; green = cash;
              red = tax; white = type. Every figure from facts.py; a placeholder until the word is spoken, then whole.
  Layout (x: XL / XR columns, y: tops of the rows, y down; each cluster is one set panel):
      XL  A the jackpot board (R0)   1, 2, 13 | G the lesson (R0)      12
      XL  B the draw (R1)            3        | F the odds (R1)        11
      XL  C the annuity (R2)         4, 5     | D to scale (R2)        6-10
Camera: A -> B -> C -> D -> F -> G -> wide over the top rows -> A = the frame-0 key; the last 0.6 s hold it frame by
frame (the handheld wobble cancelled). World units are 4K px at zoom 1; a vertical frame at zoom z shows 3840/z x 6827/z.
Resting frames keep lettering between 8 % and 64 % of the height and 6 % and 86.5 % of the width; Band redraws the drape
below 65.5 % and a dark fade above 6.1 % (captions, fixed lines, player icons).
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
BG = (8, 5, 14)
DIM = (4, 2, 9)
CREAM = (242, 238, 250)
CREAM_L = (255, 255, 255)
GOLD = (255, 182, 62)
GOLD_L = (255, 236, 176)
GOLD_D = (120, 70, 10)
GREEN = (74, 232, 142)
GREEN_L = (200, 255, 220)
RED = (255, 84, 84)
RED_L = (255, 196, 190)
MUTE = (178, 168, 200)
PALE = (214, 206, 230)
BULB = (255, 214, 150)
VIOLET = (126, 92, 210)
LED_OFF = (46, 36, 66)

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.08, 0.64        # a framed box sits between 8 % and 64 % of the height
LEFT_F, RIGHT_F = 0.06, 0.865    # ... and between 6 % and 86.5 % of the width

# ------------------------------------------------------------------ geography (world px, y down)
XL, XR = -2300.0, 2300.0
RP = 6300.0                                            # row pitch
R0, R1, R2 = 0.0, RP, 2 * RP
HW = 1700.0                                            # half width of a set panel's display (inside the bulbs)
BAND = 215.0                                           # the bulb band round each panel

LOOP = None

# ------------------------------------------------------------------ helpers (as in films 120-137)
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


def lw(w):
    """An angular frequency rounded to a whole number of cycles over the film, so the last frame is the first's."""
    if not LOOP:
        return w
    return max(1, round(w * LOOP / (2 * math.pi))) * 2 * math.pi / LOOP


CHROME = [(70, 66, 84), (236, 234, 246), (128, 122, 146), (250, 248, 255), (90, 84, 104), (190, 186, 204), (60, 56, 72)]


def chrome_paint(x0, y0, x1, y1, a=1.0):
    p = lin(x0, y0, x1, y1, CHROME, [0.0, 0.16, 0.34, 0.5, 0.68, 0.86, 1.0])
    p.setAlphaf(a)
    return p


# ------------------------------------------------------------------ the LED font (5 x 7; narrow glyphs where it reads better)
GLYPHS = {
    "0": ["01110", "10001", "10011", "10101", "11001", "10001", "01110"],
    "1": ["00100", "01100", "00100", "00100", "00100", "00100", "01110"],
    "2": ["01110", "10001", "00001", "00010", "00100", "01000", "11111"],
    "3": ["11111", "00010", "00100", "00010", "00001", "10001", "01110"],
    "4": ["00010", "00110", "01010", "10010", "11111", "00010", "00010"],
    "5": ["11111", "10000", "11110", "00001", "00001", "10001", "01110"],
    "6": ["00110", "01000", "10000", "11110", "10001", "10001", "01110"],
    "7": ["11111", "00001", "00010", "00100", "01000", "01000", "01000"],
    "8": ["01110", "10001", "10001", "01110", "10001", "10001", "01110"],
    "9": ["01110", "10001", "10001", "01111", "00001", "00010", "01100"],
    "$": ["00100", "01111", "10100", "01110", "00101", "11110", "00100"],
    "?": ["01110", "10001", "00001", "00010", "00100", "00000", "00100"],
    ".": ["00", "00", "00", "00", "00", "11", "11"],
    ",": ["00", "00", "00", "00", "00", "11", "11", "10"],      # the tail drops into an 8th row
    " ": ["000"] * 7,
    "B": ["11110", "10001", "10001", "11110", "10001", "10001", "11110"],
    "I": ["111", "010", "010", "010", "010", "010", "111"],
    "L": ["10000", "10000", "10000", "10000", "10000", "10000", "11111"],
    "O": ["01110", "10001", "10001", "10001", "10001", "10001", "01110"],
    "N": ["10001", "10001", "11001", "10101", "10011", "10001", "10001"],
    "M": ["10001", "11011", "10101", "10101", "10001", "10001", "10001"],
}


def led_cols(text):
    """[(column offset, glyph)] and the total width in columns (one dark column between characters)."""
    out, x = [], 0
    for i, ch in enumerate(text):
        g = GLYPHS[ch]
        out.append((x, g))
        x += len(g[0]) + (1 if i < len(text) - 1 else 0)
    return out, x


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
    """Type on the dark panels ('cream', 'gold', 'green', 'red', 'pale', 'mute': a dark halo, a light top). Rises in at
    t_in. A figure may wait in a placeholder (a dashed box with three dots) from t_in until t_land, when it lands whole
    with a small pop and a flash; it never shows any other number. write=dur: revealed left to right over dur seconds."""
    z = 70
    RGB = {"cream": CREAM, "gold": GOLD, "green": GREEN, "red": RED, "pale": PALE, "mute": MUTE}
    LIGHT = {"cream": CREAM_L, "gold": GOLD_L, "green": GREEN_L, "red": RED_L, "pale": (250, 248, 255),
             "mute": (226, 220, 240)}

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

    def ink(self, c, res, x, y, s, a):
        st, f, tr, al = self.style, self.font, self.track, self.align
        if self.halo > 0:
            dtext(c, res, self.text, x, y, s, f, paint((0, 0, 0), 0.85 * a * self.halo, blur=s * 0.16), tr, al)
        g = self.glow if self.glow is not None else (0.22 if st in ("gold", "green", "red") else 0.0)
        if g > 0:
            dtext(c, res, self.text, x, y, s, f, paint(self.rgb, g * a, blur=s * 0.1), tr, al)
        ch = cap_h(res, f, s)
        p = lin(0, y - ch, 0, y, [self.LIGHT[st], self.rgb, self.rgb], [0.0, 0.55, 1.0])
        p.setAlphaf(a)
        dtext(c, res, self.text, x, y, s, f, p, tr, al)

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
                mrgb = (170, 160, 196)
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
            sp = lin(xs - 420, y0, xs + 420, y1, [(255, 250, 240, 0), (255, 255, 255, int(220 * a)), (255, 250, 240, 0)])
            dtext(c, res, self.text, self.x, y, s, self.font, sp, self.track, self.align)
        if flash > 0:
            dtext(c, res, self.text, self.x, y, s, self.font, paint((255, 255, 255), 0.4 * flash * a, blur=s * 0.08),
                  self.track, self.align)
        c.restore()


class Led(It):
    """An LED dot-matrix board line. (x, y) = centre (or left / right edge) and TOP of the dots; pitch = dot spacing.
    The dark matrix covers the widest of text / ph. Before t_on the placeholder ph shows in dim lavender (question marks,
    never a number); at t_on the figure lights whole (a flash and a small pop). t_back: back to the placeholder (the
    loop). dim=k: lit at k brightness (a figure in the past)."""
    z = 66

    def __init__(self, text, x, y, pitch, rgb=GOLD, t_on=-5.0, ph=None, align="center", t_back=None, t_out=None,
                 t_dim=None, dim_to=0.35, sound="click", t_in=-5.0, frame=True):
        super().__init__(t_in, t_out, None, True)
        self.text, self.x, self.y, self.p, self.rgb = text, x, y, pitch, rgb
        self.t_on, self.ph, self.align, self.t_back, self.sound = t_on, ph, align, t_back, sound
        self.t_dim, self.dim_to, self.frame = t_dim, dim_to, frame
        self.ncols = max(led_cols(text)[1], led_cols(ph)[1] if ph else 0)
        self.rows = max(len(GLYPHS[ch]) for ch in text + (ph or ""))
        self._paths = {}
        self.shine = None

    def width(self):
        return self.ncols * self.p

    def x0(self):
        w = self.width()
        return self.x - w / 2 if self.align == "center" else self.x - w if self.align == "right" else self.x

    def height(self):
        return self.rows * self.p

    def bounds(self, res):
        x0 = self.x0()
        return skia.Rect.MakeLTRB(x0 - 600, self.y - 600, x0 + self.width() + 600, self.y + self.height() + 600)

    def cues(self):
        out = []
        if self.t_on > 0 and self.sound:
            out.append((self.sound, self.t_on, 0.22, {}))
            out.append(("shimmer", self.t_on + 0.02, 0.08, {}))
        return out

    def paths(self, text, r):
        key = (text, r)
        if key not in self._paths:
            cols, n = led_cols(text)
            off = (self.ncols - n) / 2.0
            x0 = self.x0() + (off + 0.5) * self.p
            pth = skia.Path()
            for cx, g in cols:
                for ry, row in enumerate(g):
                    for k, bit in enumerate(row):
                        if bit == "1":
                            pth.addCircle(x0 + (cx + k) * self.p, self.y + (ry + 0.5) * self.p, r)
            self._paths[key] = pth
        return self._paths[key]

    def grid(self):
        if "grid" not in self._paths:
            pth = skia.Path()
            x0 = self.x0() + 0.5 * self.p
            for k in range(self.ncols):
                for ry in range(self.rows):
                    pth.addCircle(x0 + k * self.p, self.y + (ry + 0.5) * self.p, 0.36 * self.p)
            self._paths["grid"] = pth
        return self._paths["grid"]

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t)
        if a <= 0.01:
            return
        p = self.p
        if self.frame:
            x0, w, h = self.x0(), self.width(), self.height()
            c.drawRRect(rrect(x0 - 0.7 * p, self.y - 0.6 * p, x0 + w + 0.7 * p, self.y + h + 0.6 * p, 0.6 * p),
                        paint((2, 1, 5), 0.85 * a))
        c.drawPath(self.grid(), paint(LED_OFF, 0.55 * a))
        lit = (self.t_on <= 0 or t >= self.t_on) and not (self.t_back is not None and t >= self.t_back)
        if lit:
            text, rgb, k = self.text, self.rgb, 1.0
            if self.t_dim is not None:
                k = 1 - (1 - self.dim_to) * ramp(t, self.t_dim, 0.5)
            flash = 0.0 if self.t_on <= 0 else max(0.0, 1 - (t - self.t_on) / 0.35)
        elif self.ph:
            text, rgb, k, flash = self.ph, (150, 138, 186), 0.55, 0.0
            if self.t_back is not None and t >= self.t_back:
                k *= ramp(t, self.t_back, 0.3)
        else:
            return
        c.save()
        if flash > 0:
            x0, w, h = self.x0(), self.width(), self.height()
            cx_, cy_ = x0 + w / 2, self.y + h / 2
            sc = 1 + 0.06 * flash
            c.translate(cx_, cy_); c.scale(sc, sc); c.translate(-cx_, -cy_)
        c.drawPath(self.paths(text, 0.62 * p), paint(rgb, (0.42 + 0.4 * flash) * a * k, blur=0.75 * p))
        c.drawPath(self.paths(text, 0.40 * p), paint(rgb, a * k))
        hot = mix(rgb, (255, 255, 255), 0.55)
        c.drawPath(self.paths(text, 0.19 * p), paint(hot, (0.75 + 0.25 * flash) * a * k))
        if self.shine is not None and self.shine <= t < self.shine + 0.9 and lit:
            u = (t - self.shine) / 0.9
            x0, w = self.x0(), self.width()
            xs = x0 - 3 * p + (w + 6 * p) * ease_in_out(u)
            sp = lin(xs - 4 * p, 0, xs + 4 * p, 0, [(255, 255, 255, 0), (255, 255, 255, int(235 * a)), (255, 255, 255, 0)])
            c.drawPath(self.paths(text, 0.40 * p), sp)
        c.restore()


class Studio(Board):
    """The velour starcloth (tiled), its fibre-optic twinkles (world-anchored, loop-safe) and a soft studio wash."""
    z = -100

    def __init__(self, pools=()):
        super().__init__("drape.png", BOARD.DRAPE_W)
        self.pools = pools

    def draw(self, c, res, t):
        v = res.view
        tile_rect(c, tex(res, "drape", 1024), v, BOARD.DRAPE_W, 0, 0)
        for (x, y, r, rgb, a) in self.pools:
            if x + r < v.left() or x - r > v.right() or y + r < v.top() or y - r > v.bottom():
                continue
            add_glow(c, x, y, r, rgb, a, 1.25)
        cell = 560.0
        i0, i1 = int(math.floor(v.left() / cell)), int(math.ceil(v.right() / cell))
        j0, j1 = int(math.floor(v.top() / cell)), int(math.ceil(v.bottom() / cell))
        small = res.screen_scale < 0.12
        core = paint((255, 250, 235), 1.0)
        for i in range(i0, i1):
            for j in range(j0, j1):
                k = i * 7919 + j * 104729
                if hsh(k, 1) > 0.5:
                    continue
                x = (i + hsh(k, 2)) * cell
                y = (j + hsh(k, 3)) * cell
                w = lw(2 * math.pi * (0.25 + 0.6 * hsh(k, 4)))
                b = 0.25 + 0.75 * (0.5 + 0.5 * math.sin(w * t + 6.28 * hsh(k, 5))) ** 3
                rr = 7 + 6 * hsh(k, 6)
                tint = (255, 236, 200) if hsh(k, 7) > 0.35 else (200, 214, 255)
                if not small:
                    c.drawCircle(x, y, rr * 5.0, paint(tint, 0.10 * b, blur=rr * 2.5))
                core.setAlphaf(0.35 + 0.65 * b)
                c.drawCircle(x, y, rr, core)


class SetPanel(It):
    """A set panel: glossy black acrylic with a chrome trim inside a band of marquee bulbs that chase round it."""
    z = -60

    def __init__(self, cx, y0, y1, hw=HW, step=172.0, glow=(110, 80, 200)):
        super().__init__(-5.0, None, None, False)
        self.cx, self.y0, self.y1, self.hw, self.step, self.glow_rgb = cx, y0, y1, hw, step, glow
        x0, x1 = cx - hw, cx + hw
        mid = BAND * 0.5 + 22
        bx0, by0, bx1, by1 = x0 - mid, y0 - mid, x1 + mid, y1 + mid
        per = 2 * (bx1 - bx0 + by1 - by0)
        n = int(per / step)
        pts = []
        for i in range(n):
            d = per * i / n
            if d < bx1 - bx0:
                pts.append((bx0 + d, by0))
            elif d < (bx1 - bx0) + (by1 - by0):
                pts.append((bx1, by0 + d - (bx1 - bx0)))
            elif d < 2 * (bx1 - bx0) + (by1 - by0):
                pts.append((bx1 - (d - (bx1 - bx0) - (by1 - by0)), by1))
            else:
                pts.append((bx0, by1 - (d - 2 * (bx1 - bx0) - (by1 - by0))))
        self.bulbs = pts

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.cx - self.hw - 900, self.y0 - 900, self.cx + self.hw + 900, self.y1 + 900)

    def draw(self, c, res, t):
        x0, x1, y0, y1 = self.cx - self.hw, self.cx + self.hw, self.y0, self.y1
        o = BAND + 44
        ox0, oy0, ox1, oy1 = x0 - o, y0 - o, x1 + o, y1 + o
        # the glow it throws on the drape, and its shadow
        add_glow(c, self.cx, (y0 + y1) / 2, max(x1 - x0, y1 - y0) * 0.78, self.glow_rgb, 0.22, 1.0)
        c.drawRRect(rrect(ox0 + 40, oy0 + 80, ox1 + 60, oy1 + 120, 90), paint((0, 0, 0), 0.75, blur=120))
        # the bulb band: dark lacquer between an outer and an inner chrome rim
        c.drawRRect(rrect(ox0, oy0, ox1, oy1, 80), lin(0, oy0, 0, oy1, [(30, 20, 46), (14, 9, 24), (22, 14, 36)]))
        c.drawRRect(rrect(ox0, oy0, ox1, oy1, 80), chrome_paint(ox0, oy0, ox1, oy1, 0.95))
        c.drawRRect(rrect(ox0 + 26, oy0 + 26, ox1 - 26, oy1 - 26, 62),
                    lin(0, oy0, 0, oy1, [(36, 24, 54), (16, 10, 28), (26, 16, 42)]))
        # the bulbs, chasing (every third one bright, the pattern runs clockwise)
        w = lw(2 * math.pi * 0.55)
        big = res.screen_scale > 0.1
        sock = paint((24, 20, 32), 1.0)
        rim = paint((170, 164, 190), 0.85, stroke=7)
        for i, (bx, by) in enumerate(self.bulbs):
            b = 0.22 + 0.78 * max(0.0, math.cos(2 * math.pi * i / 3 - w * t)) ** 2
            c.drawCircle(bx, by, 60, sock)
            c.drawCircle(bx, by, 60, rim)
            if big:
                gp = rad(bx, by, 260, [(255, 224, 170, int(185 * b)), (255, 200, 130, int(55 * b)), (255, 200, 130, 0)],
                         [0.0, 0.3, 1.0])
                gp.setBlendMode(skia.BlendMode.kScreen)
                c.drawCircle(bx, by, 260, gp)
            core = rad(bx - 8, by - 8, 54, [mix((236, 196, 140), (255, 255, 250), b), mix((150, 100, 50), (255, 230, 176), b),
                                            mix((80, 52, 26), (236, 168, 80), b)], [0.0, 0.55, 1.0])
            c.drawCircle(bx, by, 48, core)
        # the inner chrome trim and the acrylic display
        c.drawRRect(rrect(x0 - 36, y0 - 36, x1 + 36, y1 + 36, 54), chrome_paint(x0, y0 - 36, x1, y1 + 36, 1.0))
        r = rrect(x0, y0, x1, y1, 30)
        c.drawRRect(r, lin(0, y0, 0, y1, [(16, 12, 26), (7, 5, 12), (10, 7, 17)], [0.0, 0.45, 1.0]))
        c.save(); c.clipRRect(r, True)
        pa = skia.Paint(AntiAlias=True)
        pa.setAlphaf(0.55)
        tile_rect(c, tex(res, "acrylic", 512), skia.Rect.MakeLTRB(x0, y0, x1, y1), BOARD.ACRYL_W, x0, y0, pa)
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), paint((5, 3, 10), 0.35))
        # a long diagonal reflection of the studio lights
        sp = lin(x0, y0, x1, y1, [(255, 255, 255, 0), (255, 255, 255, 0), (210, 200, 255, 16), (255, 255, 255, 0)],
                 [0.0, 0.32, 0.38, 0.46])
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), sp)
        c.drawRRect(r, paint((0, 0, 0), 0.8, stroke=90, blur=50))
        c.restore()
        c.drawRRect(r, paint((150, 130, 220), 0.18, stroke=6))


class Rule(It):
    """A thin chrome rule across a panel (draws on from the centre)."""
    z = 60

    def __init__(self, x0, x1, y, t_in=-5.0, t_out=None):
        super().__init__(t_in, t_out, None, False)
        self.x0, self.x1, self.y = x0, x1, y

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 50, self.y - 50, self.x1 + 50, self.y + 50)

    def draw(self, c, res, t):
        a = self.fade(t)
        u = 1.0 if self.t_in <= 0 else ease_in_out(ramp(t, self.t_in, 0.5))
        if a <= 0.01 or u <= 0:
            return
        cx, hw = (self.x0 + self.x1) / 2, (self.x1 - self.x0) / 2 * u
        c.drawRect(skia.Rect.MakeLTRB(cx - hw, self.y - 7, cx + hw, self.y + 7),
                   lin(cx - hw, 0, cx + hw, 0, [(120, 110, 150, 0), (220, 214, 240, int(200 * a)), (120, 110, 150, 0)]))


class Ball(It):
    """A lottery ball dropping into the tray at t_in (a bounce), white with a dark number or red with a white one."""
    z = 64

    def __init__(self, x, y, r, num, t_in, red=False, t_out=None):
        super().__init__(t_in, t_out, None, True)
        self.x, self.y, self.r, self.num, self.red = x, y, r, num, red

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.r * 2, self.y - self.r * 6, self.x + self.r * 2, self.y + self.r * 2)

    def cues(self):
        return [("drop", self.t_in + 0.30, 0.12, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or t < self.t_in:
            return
        u = 1.0 if self.t_in <= 0 else min(1.0, (t - self.t_in) / 0.5)
        # fall (0..0.6) then two small bounces
        if u < 0.6:
            dy = -(1 - (u / 0.6) ** 2) * self.r * 1.8
            a *= min(1.0, u / 0.2)
        elif u < 0.85:
            v = (u - 0.6) / 0.25
            dy = -4 * v * (1 - v) * self.r * 0.45
        else:
            v = (u - 0.85) / 0.15
            dy = -4 * v * (1 - v) * self.r * 0.12
        x, y, r = self.x, self.y + dy, self.r
        sq = 1.0 + (0.06 if abs(dy) < r * 0.02 and u < 0.95 else 0.0)
        c.drawOval(skia.Rect.MakeLTRB(x - r * 0.95, self.y + r * 0.78, x + r * 0.95, self.y + r * 1.08),
                   paint((0, 0, 0), 0.6 * a, blur=r * 0.15))
        c.save(); c.translate(x, y); c.scale(sq, 1 / sq)
        if self.red:
            cols = [(255, 170, 160), (226, 40, 50), (150, 14, 26), (70, 6, 14)]
            ink = (255, 255, 255)
        else:
            cols = [(255, 255, 255), (238, 236, 246), (176, 170, 198), (80, 74, 100)]
            ink = (24, 18, 36)
        sp = rad(-r * 0.35, -r * 0.4, r * 1.55, cols, [0.0, 0.35, 0.75, 1.0])
        sp.setAlphaf(a)
        c.drawCircle(0, 0, r, sp)
        s = r * (0.92 if len(self.num) > 1 else 1.0)
        dtext(c, res, self.num, 0, s * 0.36, s, "fig", paint(ink, 0.95 * a), 0.0, "center")
        c.drawCircle(-r * 0.38, -r * 0.42, r * 0.22, paint((255, 255, 255), 0.55 * a, blur=r * 0.08))
        c.restore()


class Tray(It):
    """The chrome tray the balls drop into."""
    z = 62

    def __init__(self, x0, x1, y, t_in=-5.0):
        super().__init__(t_in, None, None, False)
        self.x0, self.x1, self.y = x0, x1, y

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 100, self.y - 200, self.x1 + 100, self.y + 260)

    def draw(self, c, res, t):
        a = self.fade(t)
        x0, x1, y = self.x0, self.x1, self.y
        c.drawRRect(rrect(x0, y - 40, x1, y + 120, 60), paint((0, 0, 0), 0.6 * a, blur=40))
        c.drawRRect(rrect(x0, y - 60, x1, y + 70, 60), chrome_paint(x0, y - 60, x0, y + 70, 0.95 * a))
        c.drawRRect(rrect(x0 + 40, y - 40, x1 - 40, y + 10, 30), paint((20, 14, 30), 0.9 * a))


class Lamp(It):
    """A push-button lamp with a word: dark until t_on, then it lights in rgb (dark word) with a tick."""
    z = 64

    def __init__(self, x0, y0, x1, y1, word, rgb=GREEN, t_on=None, t_in=-5.0, tick=False):
        super().__init__(t_in, None, None, True)
        self.x0, self.y0, self.x1, self.y1, self.word, self.rgb, self.t_on, self.tick = x0, y0, x1, y1, word, rgb, t_on, tick

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 400, self.y0 - 400, self.x1 + 400, self.y1 + 400)

    def cues(self):
        out = []
        if self.t_on and self.t_on > 0:
            out.append(("click", self.t_on, 0.3, {}))
            out.append(("shimmer", self.t_on + 0.05, 0.1, {}))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t)
        if a <= 0.01:
            return
        x0, y0, x1, y1 = self.x0, self.y0, self.x1, self.y1
        on = 0.0 if self.t_on is None else ramp(t, self.t_on, 0.12)
        h = y1 - y0
        c.drawRRect(rrect(x0 - 30, y0 - 30, x1 + 30, y1 + 30, h * 0.3), chrome_paint(x0, y0 - 30, x1, y1 + 30, a))
        c.drawRRect(rrect(x0, y0, x1, y1, h * 0.24), lin(0, y0, 0, y1, [(30, 24, 44), (12, 9, 20)]))
        if on > 0:
            add_glow(c, (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) * 0.85, self.rgb, 0.5 * on * a, 0.6)
            lp = lin(0, y0, 0, y1, [mix(self.rgb, (255, 255, 255), 0.55), self.rgb, shade(self.rgb, 0.7)])
            lp.setAlphaf(on * a)
            c.drawRRect(rrect(x0 + 8, y0 + 8, x1 - 8, y1 - 8, h * 0.22), lp)
        s = h * 0.46
        cx, by = (x0 + x1) / 2 - (h * 0.32 if self.tick and on > 0 else 0), (y0 + y1) / 2 + cap_h(res, "fig", s) / 2
        off_rgb = (120, 110, 150)
        ink = mix(off_rgb, (14, 30, 20), on)
        dtext(c, res, self.word, cx, by, s, "fig", paint(ink, 0.95 * a), 0.06, "center")
        if self.tick and on > 0:
            u = ease_out_cubic(ramp(t, self.t_on + 0.08, 0.25))
            tx = cx + tw(res, self.word, s, "fig", 0.06) / 2 + h * 0.18
            ty = (y0 + y1) / 2
            pth = skia.Path()
            pth.moveTo(tx, ty); pth.lineTo(tx + h * 0.14, ty + h * 0.15); pth.lineTo(tx + h * 0.42, ty - h * 0.2)
            c.drawPath(partial_path(pth, u), paint((14, 30, 20), 0.95 * a, stroke=h * 0.08))


class Stair(It):
    """The 30 annuity payments as bars to scale (bar k = 1.05^k of the first): they light one after another from t0,
    dt apart; trace=t draws a line over their tops."""
    z = 62

    def __init__(self, x0, base, pitch, bar_w, h1, growth, t0, dt, rgb=GOLD, trace=None, t_out=None, t_slots=None):
        super().__init__((t0 if t_slots is None else t_slots) - 0.05, t_out, None, True)
        self.t_slots = t_slots
        self.x0, self.base, self.pitch, self.bw, self.h1, self.g = x0, base, pitch, bar_w, h1, growth
        self.t0, self.dt, self.rgb, self.trace = t0, dt, rgb, trace

    def bar_x(self, i):
        return self.x0 + i * self.pitch + self.bw / 2

    def bar_top(self, i):
        return self.base - self.h1 * self.g[i]

    def bounds(self, res):
        n = len(self.g)
        return skia.Rect.MakeLTRB(self.x0 - 300, self.bar_top(n - 1) - 400, self.x0 + n * self.pitch + 300, self.base + 300)

    def cues(self):
        return [("ticks", self.t0, 0.16, {})] + ([("marker", self.trace, 0.14, {})] if self.trace else [])

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        n = len(self.g)
        c.drawRect(skia.Rect.MakeLTRB(self.x0 - 60, self.base, self.x0 + n * self.pitch + 40, self.base + 14),
                   paint(PALE, 0.7 * a))
        lt = mix(self.rgb, (255, 255, 255), 0.5)
        if self.t_slots is not None:
            sa = a * ramp(t, self.t_slots, 0.4)
            for i in range(n):
                if t >= self.t0 + i * self.dt + 0.14:
                    continue
                x = self.x0 + i * self.pitch
                c.drawRect(skia.Rect.MakeLTRB(x, self.bar_top(i), x + self.bw, self.base), paint(LED_OFF, 0.55 * sa))
        for i in range(n):
            ti = self.t0 + i * self.dt
            if t < ti:
                break
            u = ease_out_cubic(ramp(t, ti, 0.14))
            x, top = self.x0 + i * self.pitch, self.base - self.h1 * self.g[i] * u
            r = skia.Rect.MakeLTRB(x, top, x + self.bw, self.base)
            c.drawRect(skia.Rect.MakeLTRB(x - 14, top - 14, x + self.bw + 14, self.base),
                       paint(self.rgb, 0.22 * a, blur=40))
            c.drawRect(r, lin(0, top, 0, self.base, [lt, self.rgb, shade(self.rgb, 0.55)], [0.0, 0.12, 1.0]))
            fl = max(0.0, 1 - (t - ti) / 0.3)
            if fl > 0:
                c.drawRect(r, paint((255, 255, 255), 0.6 * fl * a))
        if self.trace is not None and t >= self.trace:
            u = ease_in_out(ramp(t, self.trace, 0.9))
            pth = skia.Path()
            pth.moveTo(self.bar_x(0), self.bar_top(0) - 60)
            for i in range(1, n):
                pth.lineTo(self.bar_x(i), self.bar_top(i) - 60)
            pp = partial_path(pth, u)
            c.drawPath(pp, paint(CREAM, 0.35 * a, stroke=36, blur=14))
            c.drawPath(pp, paint(CREAM, 0.95 * a, stroke=16))


class Stack(It):
    """The 30 payments stacked into one column (bottom = the first, the smallest): they drop in bottom to top from
    t_build; t_flash runs a light up through them (one segment after another)."""
    z = 62

    def __init__(self, x0, x1, base, height, growth, t_build, t_flash=None, flash_dur=1.0, rgb=GOLD, t_in=None):
        super().__init__(t_build - 0.05 if t_in is None else t_in, None, None, True)
        self.x0, self.x1, self.base, self.H, self.g = x0, x1, base, height, growth
        self.t_build, self.t_flash, self.fd, self.rgb = t_build, t_flash, flash_dur, rgb
        tot = sum(growth)
        self.hs = [height * v / tot for v in growth]

    def top(self):
        return self.base - self.H

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.base - self.H - 300, self.x1 + 300, self.base + 300)

    def cues(self):
        out = [("ticks", self.t_build, 0.18, {})]
        if self.t_flash:
            out.append(("shimmer", self.t_flash, 0.14, {}))
        return out

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        n = len(self.hs)
        y = self.base
        lt = mix(self.rgb, (255, 255, 255), 0.45)
        c.drawRect(skia.Rect.MakeLTRB(self.x0 - 20, self.top() - 20, self.x1 + 20, self.base),
                   paint(self.rgb, 0.16 * a * ramp(t, self.t_build + 0.5, 0.4), blur=60))
        for i in range(n):
            h = self.hs[i]
            ti = self.t_build + 0.7 * i / n
            if t < ti:
                break
            u = ease_out_cubic(ramp(t, ti, 0.12))
            y0 = y - h
            dy = -(1 - u) * 260
            r = skia.Rect.MakeLTRB(self.x0, y0 + 5 + dy, self.x1, y - 5 + dy)
            c.drawRect(r, lin(self.x0, 0, self.x1, 0, [shade(self.rgb, 0.7), lt, self.rgb, shade(self.rgb, 0.6)],
                                [0.0, 0.3, 0.6, 1.0]))
            if self.t_flash is not None:
                tf = self.t_flash + self.fd * i / n
                fl = max(0.0, 1 - abs(t - tf) / 0.16)
                if fl > 0:
                    c.drawRect(r, paint((255, 255, 255), 0.75 * fl * a))
                    c.drawRect(skia.Rect.MakeLTRB(self.x0 - 40, y0, self.x1 + 40, y), paint(GOLD_L, 0.35 * fl * a, blur=40))
            y = y0


class CashColumn(It):
    """The cash value as a green column to the same scale: it rises at t_rise; at t_tax its top `cut` share turns red and
    hatched; at t_cut that slice lifts away and fades, leaving a dashed outline of what went."""
    z = 62

    def __init__(self, x0, x1, base, height, t_rise, t_tax=None, cut=0.37, t_cut=None, rgb=GREEN):
        super().__init__(t_rise - 0.05, None, None, True)
        self.x0, self.x1, self.base, self.H = x0, x1, base, height
        self.t_rise, self.t_tax, self.cut, self.t_cut, self.rgb = t_rise, t_tax, cut, t_cut, rgb

    def top(self):
        return self.base - self.H

    def cut_y(self):
        return self.base - self.H * (1 - self.cut)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.base - self.H - 900, self.x1 + 300, self.base + 300)

    def cues(self):
        out = [("slide", self.t_rise, 0.2, {})]
        if self.t_tax:
            out.append(("stamp", self.t_tax, 0.2, {}))
        if self.t_cut:
            out.append(("snip", self.t_cut, 0.25, {}))
        return out

    def body(self, c, y0, y1, rgb, a):
        r = skia.Rect.MakeLTRB(self.x0, y0, self.x1, y1)
        lt = mix(rgb, (255, 255, 255), 0.45)
        p = lin(self.x0, 0, self.x1, 0, [shade(rgb, 0.65), lt, rgb, shade(rgb, 0.55)], [0.0, 0.3, 0.6, 1.0])
        p.setAlphaf(a)
        c.drawRect(r, p)

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or t < self.t_rise:
            return
        u = ease_in_out(ramp(t, self.t_rise, 0.75))
        top = self.base - self.H * u
        c.drawRect(skia.Rect.MakeLTRB(self.x0 - 20, top - 20, self.x1 + 20, self.base), paint(self.rgb, 0.18 * a, blur=60))
        cy = self.cut_y()
        tax = 0.0 if self.t_tax is None else ramp(t, self.t_tax, 0.3)
        gone = 0.0 if self.t_cut is None else ramp(t, self.t_cut, 0.7)
        if tax <= 0 or u < 1:
            self.body(c, top, self.base, self.rgb, a)
            return
        self.body(c, cy, self.base, self.rgb, a)
        # the slice that tax takes: red, hatched; then it lifts away
        lift = -520 * ease_in_out(gone)
        sa = a * (1 - gone)
        if gone > 0:
            gp = paint(MUTE, 0.75 * a * ramp(t, self.t_cut + 0.2, 0.3), stroke=12)
            gp.setPathEffect(skia.DashPathEffect.Make([50, 34], 0))
            c.drawRect(skia.Rect.MakeLTRB(self.x0, top, self.x1, cy), gp)
        if sa > 0.01:
            r = skia.Rect.MakeLTRB(self.x0, top + lift, self.x1, cy + lift)
            self.body(c, r.top(), r.bottom(), mix(self.rgb, RED, tax), sa)
            c.save(); c.clipRect(r)
            hp = paint((90, 0, 10), 0.45 * sa * tax, stroke=22)
            k = -3 * (r.height() + r.width())
            while k < 3 * (r.height() + r.width()):
                c.drawLine(r.left() + k, r.bottom(), r.left() + k + r.height(), r.top(), hp)
                k += 110
            c.restore()
            c.drawRect(r, paint(RED_L, 0.6 * sa * tax, stroke=10))


class Arrow(It):
    """A line that draws on along pts (rounded corners) and ends in an arrowhead."""
    z = 66

    def __init__(self, pts, t_in, dur=0.7, rgb=GOLD, width=26.0, head=90.0, t_out=None, corner=220.0):
        super().__init__(t_in, t_out, None, True)
        self.pts, self.dur, self.rgb, self.w, self.head = pts, dur, rgb, width, head
        pth = skia.Path()
        pth.moveTo(*pts[0])
        for i in range(1, len(pts) - 1):
            pth.arcTo(skia.Point(*pts[i]), skia.Point(*pts[i + 1]), corner)
        pth.lineTo(*pts[-1])
        self.path = pth

    def bounds(self, res):
        xs, ys = [p[0] for p in self.pts], [p[1] for p in self.pts]
        return skia.Rect.MakeLTRB(min(xs) - 300, min(ys) - 300, max(xs) + 300, max(ys) + 300)

    def cues(self):
        return [("pencil", self.t_in, 0.14, {"dur": self.dur})]

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or t < self.t_in:
            return
        u = ease_in_out(ramp(t, self.t_in, self.dur))
        pp = partial_path(self.path, u)
        c.drawPath(pp, paint(self.rgb, 0.3 * a, stroke=self.w * 2.4, blur=self.w))
        c.drawPath(pp, paint(self.rgb, a, stroke=self.w))
        if u > 0.97:
            (xa, ya), (xb, yb) = self.pts[-2], self.pts[-1]
            ang = math.atan2(yb - ya, xb - xa)
            h = self.head
            pth = skia.Path()
            pth.moveTo(xb + math.cos(ang) * h * 0.4, yb + math.sin(ang) * h * 0.4)
            pth.lineTo(xb + math.cos(ang + 2.5) * h, yb + math.sin(ang + 2.5) * h)
            pth.lineTo(xb + math.cos(ang - 2.5) * h, yb + math.sin(ang - 2.5) * h)
            pth.close()
            c.drawPath(pth, paint(self.rgb, a))


class Dashed(It):
    """A dashed line drawing on from x0 to x1."""
    z = 67

    def __init__(self, x0, x1, y, t_in, rgb=CREAM, width=16.0, dur=0.5, t_out=None):
        super().__init__(t_in, t_out, None, True)
        self.x0, self.x1, self.y, self.rgb, self.w, self.dur = x0, x1, y, rgb, width, dur

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 100, self.y - 100, self.x1 + 100, self.y + 100)

    def cues(self):
        return [("snip", self.t_in, 0.12, {})]

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or t < self.t_in:
            return
        u = ease_in_out(ramp(t, self.t_in, self.dur))
        x1 = self.x0 + (self.x1 - self.x0) * u
        p = paint(self.rgb, 0.95 * a, stroke=self.w)
        p.setPathEffect(skia.DashPathEffect.Make([70, 45], 0))
        c.drawLine(self.x0, self.y, x1, self.y, paint((0, 0, 0), 0.6 * a, stroke=self.w * 2.2, blur=10))
        c.drawLine(self.x0, self.y, x1, self.y, p)


class Drum(It):
    """A clear acrylic ball drum on a chrome stand, tumbling white balls (loop-safe motion)."""
    z = 62

    def __init__(self, cx, cy, R, n=22, t_in=-5.0, t_spin=None):
        super().__init__(t_in, None, None, True)
        self.cx, self.cy, self.R, self.n, self.t_spin = cx, cy, R, n, t_spin

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.cx - self.R - 500, self.cy - self.R - 400, self.cx + self.R + 500, self.cy + self.R * 1.6)

    def cues(self):
        return [("ticks", self.t_spin, 0.12, {})] if self.t_spin else []

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t)
        if a <= 0.01:
            return
        cx, cy, R = self.cx, self.cy, self.R
        # the stand
        sp = skia.Path()
        sp.moveTo(cx - R * 0.28, cy + R * 0.92); sp.lineTo(cx + R * 0.28, cy + R * 0.92)
        sp.lineTo(cx + R * 0.62, cy + R * 1.42); sp.lineTo(cx - R * 0.62, cy + R * 1.42); sp.close()
        c.drawPath(sp, chrome_paint(cx - R * 0.62, 0, cx + R * 0.62, 0, a))
        c.drawRRect(rrect(cx - R * 0.78, cy + R * 1.38, cx + R * 0.78, cy + R * 1.52, 30), chrome_paint(cx - R, 0, cx + R, 0, a))
        # the inside of the sphere
        c.drawCircle(cx, cy, R, rad(cx, cy - R * 0.2, R * 1.1, [(40, 30, 70, int(200 * a)), (14, 10, 26, int(220 * a))]))
        # the balls (a stir that speeds up at t_spin)
        sp_k = 1.0 if self.t_spin is None else 1.0 + 1.2 * ramp(t, self.t_spin, 0.6)
        rb = R * 0.15
        rr = R - rb - 40
        balls = []
        for i in range(self.n):
            w1 = lw(2 * math.pi * (0.45 + 0.5 * hsh(i, 11)) * sp_k)
            w2 = lw(2 * math.pi * (0.55 + 0.45 * hsh(i, 12)) * sp_k)
            w3 = lw(2 * math.pi * (0.3 + 0.3 * hsh(i, 13)))
            x = cx + rr * 0.68 * math.sin(w1 * t + 6.28 * hsh(i, 14))
            y = cy + rr * 0.68 * math.sin(w2 * t + 6.28 * hsh(i, 15))
            dpt = 0.5 + 0.5 * math.sin(w3 * t + 6.28 * hsh(i, 16))
            balls.append((dpt, x, y))
        balls.sort()
        for dpt, x, y in balls:
            r = rb * (0.78 + 0.22 * dpt)
            k = 0.55 + 0.45 * dpt
            bp = rad(x - r * 0.35, y - r * 0.4, r * 1.5, [(255, 255, 255), shade((238, 236, 246), k),
                                                          shade((150, 144, 172), k), shade((70, 64, 90), k)],
                     [0.0, 0.35, 0.75, 1.0])
            bp.setAlphaf(a)
            c.drawCircle(x, y, r, bp)
            c.drawCircle(x, y, r * 0.42, paint((60, 54, 80), 0.25 * a * k, stroke=r * 0.06))
        # the glass: rim, highlights
        c.drawCircle(cx, cy, R, paint((200, 190, 255), 0.35 * a, stroke=18))
        c.drawCircle(cx, cy, R + 14, paint((255, 255, 255), 0.18 * a, stroke=6))
        hp = skia.Path()
        hp.addArc(skia.Rect.MakeLTRB(cx - R * 0.86, cy - R * 0.86, cx + R * 0.86, cy + R * 0.86), 200, 70)
        c.drawPath(hp, paint((255, 255, 255), 0.45 * a, stroke=R * 0.05, blur=R * 0.02))
        hp2 = skia.Path()
        hp2.addArc(skia.Rect.MakeLTRB(cx - R * 0.9, cy - R * 0.9, cx + R * 0.9, cy + R * 0.9), 20, 40)
        c.drawPath(hp2, paint((255, 255, 255), 0.22 * a, stroke=R * 0.03, blur=R * 0.02))


class Band(Item):
    """Bottom (top=False): from y down, the drape again (world-anchored), darkened, so the captions and the fixed lines sit
    on the drape and nothing of the story shows through. Top (top=True): a dark fade (the player's icons)."""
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
        tile_rect(c, tex(res, "drape", 1024), res.view, BOARD.DRAPE_W, 0, 0, pp)
        c.restore()
        if not self.top:
            c.drawRect(r, lin(0, y0, 0, H, [(0, 0, 0, 60), (0, 0, 0, 40), (0, 0, 0, 160)], [0.0, 0.3, 1.0]))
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
            dtext(c, res, s, x, y, fs, "noteb", paint((224, 218, 236), 0.92), 0.03, "center")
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
    look = dict(board="drape.png", bg=BG, grade=(1.0, 0.99, 1.03), grain=0.02, glow=0.34, vignette=0.6, curve=0.2, dim=DIM)
    film = Film(dur, fps=30, look=look)
    kit.use_look("night")
    film.fade_in, film.fade_out = 0.0, 0.0                       # the last frame IS the first frame
    film.room_tone = [[0, dur]]
    add = film.add
    film._frames = []
    film._labels = []
    res = doc.res()

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.24, zmax=1.6, radius=None, anchor="center"):
        """Camera key that frames the world box x0..x1, y0..y1 between LEFT_F..RIGHT_F and TOP_F..BOT_F (anchor 'top' /
        'bottom': when the box is width-limited its top edge sits at TOP_F / its bottom edge at BOT_F)."""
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

    def lab(*a, **kw):
        it = add(Label(*a, **kw))
        film._labels.append(it)
        return it

    hold0 = math.ceil((dur - 0.6) * 30) / 30                     # the last 0.6 s hold the frame-0 key

    # ------------------------------------------------------------ word times
    t1_two, t1_bill, t1_rec, t1_pb, t1_jack = W(1, "Two"), W(1, "billion"), W(1, "record"), W(1, "Powerball"), W(1, "jackpot")
    t2_real, t2_cash, t2_nine, t2_mill = W(2, "real"), W(2, "cash"), W(2, "Nine"), W(2, "million")
    t3_cal, t3_ticket, t3_won, t3_winner, t3_took, t3_cash = (W(3, "California"), W(3, "ticket"), W(3, "won"),
                                                              W(3, "winner"), W(3, "took"), W(3, "cash"))
    t4_head, t4_ann, t4_thirty, t4_pay, t4_twenty, t4_years = (W(4, "headline"), W(4, "annuity"), W(4, "thirty"),
                                                               W(4, "payments"), W(4, "twenty"), W(4, "years"))
    t5_each, t5_five, t5_big, t5_last = W(5, "each"), W(5, "five"), W(5, "bigger"), W(5, "last")
    t6_cash, t6_value, t6_pool, t6_draw = W(6, "cash"), W(6, "value"), W(6, "pool"), W(6, "draw")
    t7_inv, t7_twenty, t7_years, t7_pay, t7_all = (W(7, "Invested"), W(7, "twenty"), W(7, "years"), W(7, "pay"),
                                                   W(7, "all"))
    t8_less, t8_half, t8_head = W(8, "Less"), W(8, "half"), W(8, "headline")
    t9_fed, t9_tax, t9_top, t9_thirty = W(9, "federal"), W(9, "tax"), W(9, "top"), W(9, "thirty")
    t10_rate, t10_rough, t10_six, t10_left = W(10, "rate"), W(10, "roughly"), W(10, "six"), W(10, "left")
    t11_odds, t11_win, t11_one, t11_mill = W(11, "odds"), W(11, "winning"), W(11, "One"), W(11, "million")
    t12_lesson, t12_big, t12_today, t12_cash, t12_exc = (W(12, "Lesson"), W(12, "big"), W(12, "today"), W(12, "cash"),
                                                         W(12, "excited"))
    t13_even, t13_head = W(13, "Even"), W(13, "headline")
    t_wide = L(13) + 0.45

    # ============================================================ the studio and the set panels
    panels = {
        "A": (XL, R0 + 520, R0 + 5150), "B": (XL, R1 + 520, R1 + 5150), "C": (XL, R2 + 520, R2 + 5150),
        "D": (XR, R2 + 520, R2 + 5250), "F": (XR, R1 + 520, R1 + 5150), "G": (XR, R0 + 520, R0 + 4500),
    }
    pools = []
    for key, (cx, y0, y1) in panels.items():
        add(SetPanel(cx, y0, y1))
        pools.append((cx, (y0 + y1) / 2, 3600, (70, 40, 150), 0.30))
    world = Studio(pools)
    film.items[film.items.index(film.board)] = world
    film.board = world

    # ============================================================ A: the jackpot board (frame 0, lines 1, 2, 13)
    xa = XL
    lab("ADVERTISED JACKPOT", xa, R0 + 930, 270, "label", "cream", track=0.08, max_w=3100, z=72)
    lab("POWERBALL  \u00b7  NOV 7, 2022 DRAW  \u00b7  U.S. RECORD", xa, R0 + 1170, 165, "noteb", "mute", track=0.06,
        max_w=3100, z=72)
    led_j = add(Led(F.JACKPOT_NUM_TXT, xa, R0 + 1340, 112, GOLD))
    led_j.shine = t1_two - 0.05
    led_b = add(Led("BILLION", xa, R0 + 2250, 62, GOLD))
    led_b.shine = t1_bill - 0.05
    lab("WHAT WAS IT", xa, R0 + 3200, 420, "fig", "cream", track=0.03, max_w=3100, z=72)
    lab("REALLY WORTH?", xa, R0 + 3680, 420, "fig", "cream", track=0.03, max_w=3100, z=72)
    add(Rule(xa - 1450, xa + 1450, R0 + 3880))
    lab("CASH VALUE", xa, R0 + 4160, 240, "label", "green", track=0.1, max_w=3000, z=72)
    # line 2 lights the cash row; it goes back to the placeholder in the final wide shot (the loop)
    t_back = t_wide + 0.25
    led_c = add(Led(F.CASH_NUM_TXT, xa, R0 + 4290, 74, GREEN, t_on=t2_nine - 0.04, ph="$???.?", t_back=t_back))
    lab("MILLION  \u00b7  BEFORE TAXES", xa, R0 + 5000, 185, "noteb", "green", t_in=t2_nine + 0.12, track=0.08,
        max_w=3000, z=72, t_out=t_back)
    PB = BAND + 60
    a_box0 = (XL - HW - PB, R0 + 600, XL + HW + PB, R0 + 5100)

    # ============================================================ B: the draw (line 3)
    xb = XL
    lab("THE DRAW  \u00b7  NOV 7, 2022", xb, R1 + 930, 250, "label", "cream", t_in=L(3) - 0.5, track=0.08, max_w=3100, z=72)
    br, bgap = 225.0, 42.0
    bx0 = xb - (6 * 2 * br + 5 * bgap) / 2 + br
    by = R1 + 1620
    add(Tray(xb - 1560, xb + 1560, by + br + 40))
    t_balls = L(3) - 0.35
    for i, n in enumerate(F.BALLS_TXT):
        add(Ball(bx0 + i * (2 * br + bgap), by, br, n, t_balls + 0.11 * i, red=(i == 5)))
    lab(f"{F.WINNING_TICKETS} WINNING TICKET", xb, R1 + 2560, 380, "fig", "cream", t_in=L(3) - 0.05, track=0.03,
        max_w=3100, z=72)
    lab(F.WIN_STATE, xb, R1 + 3170, 560, "fig", "gold", t_in=t3_cal - 0.08, track=0.04, max_w=3100, z=72, sound="pop")
    add(Rule(xb - 1450, xb + 1450, R1 + 3420, t_in=t3_winner - 0.3))
    lab("PAYOUT CHOSEN", xb, R1 + 3700, 220, "label", "mute", t_in=t3_winner - 0.2, track=0.12, max_w=3000, z=72)
    add(Lamp(xb - 1450, R1 + 3880, xb - 120, R1 + 4460, "ANNUITY", GOLD, None, t_in=t3_winner - 0.15))
    add(Lamp(xb + 120, R1 + 3880, xb + 1450, R1 + 4460, "CASH", GREEN, t3_cash - 0.03, t_in=t3_winner - 0.1, tick=True))
    lab("CALIFORNIA LOTTERY  \u00b7  FEB 14, 2023", xb, R1 + 4800, 170, "noteb", "mute", t_in=t3_cash + 0.1, track=0.06,
        max_w=3000, z=72)
    b_box = (XL - HW - PB, R1 + 600, XL + HW + PB, R1 + 5100)

    # ============================================================ C: the annuity (lines 4, 5)
    xc = XL
    lab("THE HEADLINE = THE ANNUITY", xc, R2 + 930, 250, "label", "cream", t_in=t4_head - 0.2, track=0.06, max_w=3100, z=72)
    st_x0, st_base, pitch, bw = xc - 1520, R2 + 4000, 101.0, 76.0
    h1 = 2350.0 / F.LAST_OVER_FIRST
    stair = add(Stair(st_x0, st_base, pitch, bw, h1, F.GROWTH, t4_thirty - 0.05, 0.034, GOLD, trace=t5_big - 0.1,
                      t_slots=L(4) - 0.4))
    lab(F.PAY_TXT, xc - 1520, R2 + 1720, 440, "fig", "gold", t_in=t4_thirty - 0.1, align="left", track=0.03, z=72,
        max_w=2000)
    lab("ACROSS 29 YEARS", xc - 1520, R2 + 2060, 240, "label", "cream", t_in=t4_twenty - 0.1, align="left", track=0.06,
        z=72, max_w=1900)
    lab("YEAR 0", stair.bar_x(0) - bw / 2, R2 + 4250, 170, "noteb", "mute", t_in=t4_thirty, align="left", track=0.06, z=72)
    lab("YEAR 29", stair.bar_x(29) + bw / 2, R2 + 4250, 170, "noteb", "mute", t_in=t4_years - 0.1, align="right",
        track=0.06, z=72)
    lab("EACH ONE", xc - 1520, R2 + 2480, 230, "label", "cream", t_in=t5_each - 0.1, align="left", track=0.1, z=72)
    lab(F.STEP_TXT, xc - 1520, R2 + 3060, 560, "fig", "gold", t_in=t5_five - 0.15, t_land=t5_five - 0.03, align="left",
        track=0.02, z=72, sound="impact")
    lab("POWERBALL.COM PRIZE RULES (2026)  \u00b7  BARS TO SCALE", xc, R2 + 4700, 165, "noteb", "mute", t_in=t5_last - 0.1,
        track=0.06, max_w=3050, z=72)
    c_box = (XL - HW - PB, R2 + 600, XL + HW + PB, R2 + 5100)

    # ============================================================ D: to scale (lines 6-10)
    xd = XR
    base = R2 + 4950
    HJ = 3500.0
    sx0, sx1 = xd - 1560, xd - 920
    kx0, kx1 = xd - 660, xd - 20
    t_stack = E(5) + 0.05
    stack = add(Stack(sx0, sx1, base, HJ, F.GROWTH, t_stack, t_flash=t7_all - 0.1, flash_dur=0.9))
    lab("ALL 30 PAYMENTS", sx0 - 40, R2 + 830, 200, "label", "gold", t_in=t_stack + 0.2, align="left", track=0.06, z=72)
    lab(F.JACKPOT_SHORT, sx0 - 40, R2 + 1170, 320, "fig", "gold", t_in=t_stack + 0.45, align="left", track=0.02, z=72)
    hk = HJ * F.CASH_SHARE
    cash = add(CashColumn(kx0, kx1, base, hk, t6_cash - 0.05, t_tax=t9_thirty - 0.05, cut=F.TOP_RATE_PCT / 100,
                          t_cut=t10_rough - 0.05))
    lab("CASH VALUE", kx0, R2 + 2520, 210, "label", "green", t_in=t6_cash - 0.05, align="left", track=0.08, z=72)
    lab(F.CASH_SHORT, kx0, R2 + 2870, 300, "fig", "green", t_in=t6_value - 0.05, align="left", track=0.02, z=72)
    zx = xd + 160
    lab("IN THE POOL", zx, R2 + 3560, 230, "label", "cream", t_in=t6_pool - 0.1, align="left", track=0.06, z=72,
        t_out=t7_inv - 0.1, max_w=1400)
    lab("NOV 7, 2022", zx, R2 + 3800, 180, "noteb", "mute", t_in=t6_draw - 0.05, align="left", track=0.06, z=72,
        t_out=t7_inv - 0.1)
    lab("DRAWN TO SCALE", xd + 1580, R2 + 5090, 150, "noteb", "mute", t_in=t6_cash + 0.3, align="right", track=0.08, z=72)
    # line 7: the cash, invested, climbs to the top
    ax = xd + 700
    add(Arrow([(kx1 + 40, cash.top() + 170), (ax, cash.top() + 170), (ax, stack.top() - 60), (sx1 + 60, stack.top() - 60)],
              t7_inv - 0.05, dur=1.0, rgb=GOLD, width=24, head=95, corner=160, t_out=t8_less - 0.15))
    lab("+ 29 YEARS", kx0, R2 + 1760, 290, "fig", "gold", t_in=t7_twenty - 0.1, align="left", track=0.02, z=72,
        max_w=1300, t_out=t9_fed - 0.3)
    lab("OF INTEREST", kx0, R2 + 2060, 200, "label", "cream", t_in=t7_years - 0.05, align="left", track=0.08, z=72,
        max_w=1300, t_out=t9_fed - 0.3)
    lab("PAYS ALL 30", ax + 120, R2 + 1560, 190, "label", "gold", t_in=t7_all - 0.05, align="left", track=0.06, z=72,
        max_w=820, t_out=t9_fed - 0.3)
    # line 8: half of the headline
    yh = base - HJ / 2
    add(Dashed(sx0 - 30, xd + 1580, yh, t8_less - 0.1, CREAM, 16, 0.5))
    lab("HALF", xd + 1580, yh - 55, 165, "noteb", "pale", t_in=t8_less + 0.15, align="right", track=0.1, z=72,
        rise=False)
    lab("UNDER HALF", zx, yh + 360, 300, "fig", "cream", t_in=t8_half - 0.15, align="left", track=0.03, z=72,
        t_out=t9_fed - 0.2, max_w=1420)
    lab(F.SHARE_TXT + " OF " + F.JACKPOT_SHORT, zx, yh + 640, 210, "label", "green", t_in=t8_head - 0.15, align="left",
        track=0.05, z=72, t_out=t9_fed - 0.2, max_w=1420)
    # lines 9-10: tax at the top rate, and what is left
    t9_out = min(t10_rate - 0.1, t10_six - 0.55)
    lab(F.RATE_TXT, zx, R2 + 3830, 560, "fig", "red", t_in=t9_top - 0.1, t_land=t9_thirty - 0.03, align="left",
        track=0.02, z=72, sound="impact", t_out=t9_out)
    lab("TOP FEDERAL RATE", zx, R2 + 4080, 185, "label", "cream", t_in=t9_top - 0.1, align="left", track=0.06, z=72,
        t_out=t9_out, max_w=1420)
    lab("IRS  \u00b7  TAX YEAR 2026", zx, R2 + 4300, 165, "noteb", "mute", t_in=t9_top + 0.1, align="left", track=0.06,
        z=72, t_out=t9_out)
    lab(F.MINUS + F.RATE_TXT, (kx0 + kx1) / 2, cash.top() + (cash.cut_y() - cash.top()) / 2 + 80, 210, "fig", "red",
        t_in=t10_rough + 0.55, track=0.02, z=72, halo=0.8)
    lab(F.AFTER_TXT, zx, R2 + 4000, 520, "fig", "green", t_in=min(t9_out + 0.3, t10_six - 0.15), t_land=t10_six - 0.03,
        align="left",
        track=0.02, z=72, sound="impact", max_w=1420)
    lab("ROUGHLY  \u00b7  FEDERAL ONLY", zx, R2 + 4260, 165, "noteb", "green", t_in=t10_left - 0.1, align="left",
        track=0.06, z=72, max_w=1420)
    lab(F.AFTER_MATH_TXT, zx, R2 + 4480, 150, "noteb", "mute", t_in=t10_left, align="left", track=0.04, z=72,
        max_w=1420)
    d_box = (XR - HW - PB, R2 + 600, XR + HW + PB, R2 + 5200)
    d_low = (kx0 - 260, R2 + 2380, XR + HW + 40, R2 + 5150)

    # ============================================================ F: the odds (line 11)
    xf = XR
    lab("ODDS OF THE JACKPOT", xf, R1 + 930, 250, "label", "cream", t_in=L(11) - 0.4, track=0.08, max_w=3100, z=72)
    add(Drum(xf, R1 + 2180, 920, 22, t_in=E(10) - 0.2, t_spin=t11_odds))
    lab("1 IN", xf, R1 + 4000, 360, "fig", "cream", t_in=t11_one - 0.2, track=0.04, z=72)
    led_o = add(Led(F.ODDS_TXT, xf, R1 + 4170, 50, GOLD, t_on=t11_one + 0.02, ph="???,???,???", t_in=L(11) - 0.2))
    lab("PER $2 PLAY  \u00b7  POWERBALL PRIZE CHART (2026)", xf, R1 + 4830, 165, "noteb", "mute", t_in=t11_mill,
        track=0.06, max_w=3050, z=72)
    f_box = (XR - HW - PB, R1 + 600, XR + HW + PB, R1 + 5100)

    # ============================================================ G: the lesson (line 12)
    xg = XR
    lab("LESSON", xg, R0 + 1250, 440, "sign", "gold", t_in=t12_lesson - 0.12, track=0.04, max_w=3000, z=72, sound="impact")
    lab("BIG NUMBER", xg, R0 + 1720, 220, "label", "mute", t_in=t12_big - 0.1, track=0.1, z=72)
    add(Led(F.JACKPOT_SHORT, xg, R0 + 1840, 60, GOLD, t_on=t12_big - 0.02, t_in=L(12) - 0.4, t_dim=t12_exc - 0.2))
    add(Arrow([(xg, R0 + 2400), (xg, R0 + 2780)], t12_today - 0.35, dur=0.3, rgb=CREAM, width=26, head=100))
    lab("TODAY'S CASH", xg, R0 + 3120, 240, "label", "green", t_in=t12_today - 0.1, track=0.1, z=72)
    add(Led(F.CASH_SHORT, xg, R0 + 3250, 66, GREEN, t_on=t12_cash - 0.02, t_in=L(12) - 0.3))
    lab("EDUCATION, NOT FINANCIAL ADVICE", xg, R0 + 4150, 160, "noteb", "mute", t_in=t12_cash + 0.3, track=0.08, z=72)
    g_box = (XR - HW - PB, R0 + 600, XR + HW + PB, R0 + 4450)

    # ============================================================ camera
    boxWide = (XL - HW - BAND - 250, R0 + 150, XR + HW + BAND + 250, R1 + 5420)
    z0 = frame(0.0, *a_box0, rot=-0.1, strength=0.18, light=(XL, R0 + 2600))
    frame(t1_pb, *a_box0, rot=-0.06, k=1.03, strength=0.18, light=(XL, R0 + 2400))
    frame(t2_nine + 0.1, *a_box0, rot=0.04, k=1.035, strength=0.2, light=(XL, R0 + 4100))
    frame(E(2) + 0.05, *a_box0, rot=0.02, k=1.05, strength=0.2, light=(XL, R0 + 4300))
    frame(L(3) + 0.3, *b_box, rot=0.08, strength=0.22, light=(XL, R1 + 2400))
    frame(t3_winner, *b_box, rot=0.05, k=1.02, strength=0.22, light=(XL, R1 + 3000))
    frame(E(3) + 0.05, *b_box, rot=0.03, k=1.04, strength=0.22, light=(XL, R1 + 3800))
    frame(L(4) + 0.3, *c_box, rot=-0.07, strength=0.22, light=(XL, R2 + 2600))
    frame(E(4) + 0.05, *c_box, rot=-0.04, k=1.02, strength=0.22, light=(XL, R2 + 2800))
    frame(E(5) + 0.05, *c_box, rot=-0.02, k=1.035, strength=0.22, light=(XL, R2 + 3000))
    frame(L(6) + 0.3, *d_box, rot=0.06, strength=0.22, light=(XR, R2 + 3000))
    frame(E(6) + 0.05, *d_box, rot=0.04, k=1.015, strength=0.22, light=(XR, R2 + 3000))
    frame(t7_all + 0.2, *d_box, rot=0.02, k=1.03, strength=0.22, light=(XR, R2 + 2300))
    frame(E(7) + 0.1, *d_box, rot=0.0, k=1.035, strength=0.22, light=(XR, R2 + 2800))
    frame(E(8) + 0.05, *d_box, rot=-0.02, k=1.045, strength=0.22, light=(XR, R2 + 3300))
    frame(t9_top + 0.1, *d_low, rot=-0.05, strength=0.22, light=(XR + 300, R2 + 3800), anchor="bottom")
    frame(E(9) + 0.05, *d_low, rot=-0.04, k=1.015, strength=0.22, light=(XR + 300, R2 + 3900), anchor="bottom")
    frame(E(10) + 0.05, *d_low, rot=-0.02, k=1.03, strength=0.22, light=(XR + 300, R2 + 4000), anchor="bottom")
    frame(L(11) + 0.35, *f_box, rot=0.07, strength=0.22, light=(XR, R1 + 2800))
    frame(E(11) + 0.05, *f_box, rot=0.05, k=1.025, strength=0.22, light=(XR, R1 + 3400))
    frame(L(12) + 0.3, *g_box, rot=-0.06, strength=0.22)
    frame(E(12) + 0.1, *g_box, rot=-0.04, k=1.025, strength=0.22)
    frame(t_wide, *boxWide, rot=-0.06, strength=0.3, radius=0.62 * FH / 0.3, light=(0, R1))
    frame(t_wide + 0.2, *boxWide, rot=-0.08, k=1.02, strength=0.3, radius=0.62 * FH / 0.3, light=(0, R1))
    t_A = hold0 - 0.06
    frame(t_A, *a_box0, rot=-0.1, strength=0.18, light=(XL, R0 + 2600))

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

    film.cue("impact", t1_two + 0.02, 0.12)
    film.cue("shimmer", t1_two - 0.05, 0.1)
    film.cue("boom", t8_half + 0.02, 0.08)
    film.cue("riser", L(11) - 1.0, 0.18, dur=0.9)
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
    film._hits = dict(t0=0.0, l1=E(1) - 0.2, l2=t2_mill + 0.4, l3=t3_cash + 0.4, l4=t4_years + 0.3, l5=t5_last + 0.4,
                      l6=t6_draw + 0.4, l7=t7_all + 0.6, l8=t8_head + 0.3, l9=t9_thirty + 0.5, l10=t10_left + 0.4,
                      l11=t11_mill + 0.3, l12=t12_exc + 0.3, l13=t13_head, wide=t_wide + 0.3, end=dur - 0.2)
    film._timing_report = T.report()
    film._boxes = dict(A0=a_box0, B=b_box, C=c_box, D=d_box, DL=d_low, F=f_box, G=g_box, WIDE=boxWide)
    return film
