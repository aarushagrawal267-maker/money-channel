"""140: SUBSCRIPTION TRAP: YOU GUESS $86, THE AVERAGE IS $219.  Vertical Short (1080x1920) on this film's own world,
THE NIGHT BILLING RUN (make_board.py textures): a 1970s data-centre print room after midnight. Two putty-and-slate
line printers sit high on a dark wall of steel cabinets under fluorescent tubes; each feeds a long run of green-bar
continuous-form paper (pale green bands, tractor holes down both margins, perforated folds every page) straight down
the wall; between them tape drives keep turning their reels with nobody there. Every cluster is printed on that paper
in impact-printer ink (black ribbon, red ribbon), and the lesson is marked up by hand in red felt-tip.

  THE IDEA    frame 0: the first page under the left printer: WHAT DO YOUR SUBSCRIPTIONS COST A MONTH?, THE AVERAGE
              GUESS $86, THE REAL AVERAGE $*** (masked, the way a printer masks an amount); $219 is overprinted on
              'two hundred'. Down the paper: THE TEST (1,000 people; ten timer cells filling one a second, in real
              time), then the itemised list (amounts masked, only the TOTAL $219 printed). TRUE SCALE: the printer types
              one $ for every dollar, 86 in black ribbon, then 133 more in red row by row; +$133 A MONTH, $133 x 12 =
              $1,596, about $1,600 A YEAR. A whip across to the second printout: 100 printed cells, 72 inked (ALL ON
              AUTOPAY), a second 100 with 42 in red (PAID FOR ONE THEY NO LONGER USED). Up the paper: AUTOPAY, two
              check boxes that stay empty while PAID AUTOMATICALLY rows print by themselves. Up again, the lesson:
              YEARLY CHECK, 3 MONTHS OF STATEMENTS as three mini statements; red felt-tip circles the rows that repeat
              in every month, strikes the one not used, CANCEL. Pull back over the print room; back to the first page,
              where $219 is masked again ($***) as the question is asked again (the loop).
  THE TYPE    Martian Mono ExtraBold condensed (the figures), Instrument Sans Bold / SemiBold condensed (headings,
              labels), JetBrains Mono ExtraBold / Bold (printout rows, notes, the fixed lines), Caveat Brush (the
              felt-tip). Black and red impact ink on green-bar paper; every figure from facts.py; a figure appears whole
              on its spoken word (the $*** mask until then where its slot shows earlier), never rolling.
  Layout (x: XL / XR paper columns, y: tops of the two-page clusters, y down; the printers sit above row R0):
      XL  A hook (R0)        1, 2, 13  | F the lesson (R0)      10, 11, 12
      XL  B the test (R1)    3, 4      | E autopay (R1)         9
      XL  C the gap (R2)     5, 6      | D why (R2)             7, 8
Camera: A -> B -> C (down the left paper) -> whip across -> D -> E -> F (up the right paper) -> wide over both printers ->
A = the frame-0 key; the last 0.6 s hold it frame by frame (the handheld wobble cancelled, as 128-139). World units are
4K px at zoom 1; a vertical frame at zoom z shows 3840/z x 6827/z. Resting frames keep lettering between 7 % and 64 % of
the height and 5 % and 88 % of the width; Band redraws the wall below 65.5 % and a dark fade above 6.1 % (captions, the
fixed lines, player icons).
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
from engine import (SAMPLING, Board, Film, Item, ease_in_out, ease_out_cubic, paint, partial_path,  # noqa: E402
                    ramp, text_width)

# ------------------------------------------------------------------ the look
BG = (13, 18, 25)
DIM = (3, 5, 9)
PAPER = (247, 245, 236)
GREENBAR = (208, 231, 206)
INK = (30, 32, 40)
INK_G = (110, 114, 122)
RED = (182, 30, 36)
MARKER = (214, 34, 44)
PUTTY = (190, 184, 168)
SLATE = (46, 54, 64)
STEEL = (150, 158, 168)
LAMP_G = (110, 255, 150)
LAMP_A = (255, 176, 48)
TUBE = (214, 236, 255)

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.08, 0.64        # a framed box sits between 8 % and 64 % of the height
LEFT_F, RIGHT_F = 0.06, 0.865    # ... and between 6 % and 86.5 % of the width

# ------------------------------------------------------------------ geography (world px, y down)
XL, XR = -2300.0, 2300.0
PW = 3400.0                       # paper width (14 7/8 in continuous form: 228.6 world px to the inch)
HPW = PW / 2
INCH = PW / 14.875
PH = 11 * INCH                    # one page (11 in) between perforations
BANDH = PH / 22                   # the green / white bands (1/2 in)
MARG = 0.5 * INCH                 # tractor margin
HOLE_R = 0.078 * INCH
CH = 2 * PH                       # a cluster = two pages
CP = 3 * PH                       # cluster pitch: two printed pages, then a page left blank (a form feed)
R0, R1, R2 = 0.0, CP, 2 * CP
Y_P0 = -700.0                     # the paper leaves the printer here
Y_P1 = R2 + CH + 1900.0
TX = 1450.0                       # text column half width
Y_PR0, Y_PR1 = -3500.0, -640.0    # printer housing top / bottom
GAP_X = 0.0                       # the tape drives stand between the two papers

LOOP = None

# ------------------------------------------------------------------ helpers (as in films 120-139)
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


def wear(c, res, rect, a=0.55, salt=0.0):
    """Knock the impact-printer speckle out of what was just drawn in the current layer."""
    p = skia.Paint(AntiAlias=True)
    p.setBlendMode(skia.BlendMode.kDstOut)
    p.setAlphaf(a)
    tile_rect(c, tex(res, "inkwear", 512), rect, BOARD.INK_W, 137.0 * salt, 71.0 * salt, p)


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
    """A line printed in impact ink ('ink', 'red', 'grey') or written in felt-tip ('marker'). Printed at t_in: it wipes
    on left to right in `wipe` seconds (a line printer's hammer pass; 0 = all at once). A figure may wait as a printed
    mask `ph` (e.g. '$***') from t_in until t_land, when it is overprinted whole with a small jolt; it never shows any
    other number. t_mask: the mask is printed over it again (the loop). pulse: times of a short emphasis jolt."""
    z = 70
    RGB = {"ink": INK, "red": RED, "grey": INK_G, "marker": MARKER}

    def __init__(self, text, x, y, size, font="label", style="ink", rgb=None, t_in=-5.0, align="center", track=0.02,
                 t_land=None, ph=None, t_mask=None, max_w=None, sound=None, t_out=None, z=None, wipe=0.16, wear=False,
                 rot=0.0, pulse=(), ph_rgb=None):
        super().__init__(t_in, t_out, z, True)
        self.text, self.x, self.y, self.size, self.font, self.style = text, x, y, size, font, style
        self.rgb = rgb or self.RGB[style]
        self.align, self.track, self.t_land, self.max_w, self.sound = align, track, t_land, max_w, sound
        self.ph, self.t_mask, self.wipe, self.wear, self.rot, self.pulse = ph, t_mask, wipe, wear, rot, pulse
        self.ph_rgb = ph_rgb or INK_G
        self.salt = hsh(int(abs(x) + abs(y)), 5)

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
        desc = 0.24 if any(ch in text for ch in "gjpqy,()$\u201c\u201d") else 0.04
        top = cap_h(res, self.font, s) * (1.12 if any(ch in text for ch in "?%\u201c\"'$\u00d7*") else 1.0)
        if self.font == "marker":
            top, desc = top * 1.15, 0.25
        return x0, self.y - top, x0 + w, self.y + s * desc

    def bounds(self, res):
        x0, y0, x1, y1 = self.box(res)
        return skia.Rect.MakeLTRB(x0 - 900, y0 - 900, x1 + 900, y1 + 1200)

    def cues(self):
        out = []
        if self.t_land is not None and self.t_land > 0:
            out.append((self.sound or "impact", self.t_land, 0.2, {}))
            if self.ph and self.t_in > 0:
                out.append(("click", self.t_in, 0.1, {}))
        elif self.style == "marker" and self.t_in > 0:
            out.append(("marker", self.t_in, 0.2, {}))
        elif self.t_in > 0:
            out.append((self.sound or "click", self.t_in, 0.1, {}))
        if self.t_mask is not None:
            out.append(("click", self.t_mask, 0.18, {}))
        return out

    def ink(self, c, res, text, x, y, s, a, rgb):
        if a <= 0.01:
            return
        x0, y0, x1, y1 = self.box(res, text)
        if self.style == "marker":
            dtext(c, res, text, x, y, s, self.font, paint(rgb, 0.92 * a), self.track, self.align)
            dtext(c, res, text, x + s * 0.01, y + s * 0.006, s, self.font, paint(shade(rgb, 0.8), 0.35 * a), self.track,
                  self.align)
            return
        if self.wear:
            r = skia.Rect.MakeLTRB(x0 - s * 0.1, y0 - s * 0.1, x1 + s * 0.1, y1 + s * 0.1)
            c.saveLayer(r, None)
        # the ribbon's ink bleeds a hair into the fibres, then the solid strike
        dtext(c, res, text, x, y, s, self.font, paint(rgb, 0.22 * a, blur=max(1.5, s * 0.012)), self.track, self.align)
        dtext(c, res, text, x, y, s, self.font, paint(rgb, 0.94 * a), self.track, self.align)
        if self.wear:
            wear(c, res, skia.Rect.MakeLTRB(x0 - s * 0.1, y0 - s * 0.1, x1 + s * 0.1, y1 + s * 0.1), 0.7, self.salt)
            c.restore()

    def state(self, t):
        """(text, rgb, jolt) shown at t, or None."""
        if self.t_land is None:
            return self.text, self.rgb, None
        if self.t_mask is not None and t >= self.t_mask:
            return (self.ph, self.ph_rgb, self.t_mask) if self.ph else None
        if t < self.t_land:
            return (self.ph, self.ph_rgb, None) if self.ph else None
        return self.text, self.rgb, self.t_land

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        st = self.state(t)
        if st is None:
            return
        text, rgb, jolt = st
        if self.t_in > 0 and t < self.t_in:
            return
        s = self.sz(res)
        c.save()
        if self.rot:
            c.translate(self.x, self.y); c.rotate(self.rot); c.translate(-self.x, -self.y)
        x0, y0, x1, y1 = self.box(res, text)
        # printing: a quick left-to-right wipe from t_in (the mask and a text printed without a mask)
        if self.t_in > 0 and self.wipe > 0 and t < self.t_in + self.wipe and (jolt is None or self.ph is None):
            u = (t - self.t_in) / self.wipe
            c.clipRect(skia.Rect.MakeLTRB(x0 - s, y0 - s, x0 + (x1 - x0 + s * 0.2) * ease_in_out(u), y1 + s))
        sc, flash = 1.0, 0.0
        if jolt is not None and t < jolt + 0.22:
            u = (t - jolt) / 0.22
            sc = 1.10 - 0.10 * ease_out_cubic(u)
            flash = 1 - u
        for tp in self.pulse:
            if tp <= t < tp + 0.32:
                u = (t - tp) / 0.32
                sc *= 1 + 0.07 * math.sin(math.pi * u)
        if sc != 1.0:
            cx_, cy_ = (x0 + x1) / 2, (y0 + y1) / 2
            c.translate(cx_, cy_); c.scale(sc, sc); c.translate(-cx_, -cy_)
        self.ink(c, res, text, self.x, self.y, s, a, rgb)
        if flash > 0:
            dtext(c, res, text, self.x, self.y, s, self.font, paint(rgb, 0.25 * flash * a, blur=s * 0.06),
                  self.track, self.align)
        c.restore()


class Room(Board):
    """The machine-room wall (tiled steel cabinets), lit from the fluorescent tubes above the printers and falling
    into the dark down the wall (world-anchored gradients)."""
    z = -100

    def __init__(self):
        super().__init__("room.png", BOARD.ROOM_W)

    def draw(self, c, res, t):
        v = res.view
        tile_rect(c, tex(res, "room", 1024), v, BOARD.ROOM_W, 0, 0)
        g = lin(0, -5200, 0, Y_P1, [(170, 205, 230, 46), (120, 150, 170, 14), (0, 0, 0, 0)], [0.0, 0.3, 1.0])
        g.setBlendMode(skia.BlendMode.kScreen)
        c.drawRect(v, g)
        c.drawRect(v, lin(0, -4000, 0, Y_P1 + 2000, [(0, 0, 0, 0), (0, 0, 0, 40), (0, 0, 0, 120)], [0.0, 0.5, 1.0]))


class Tubes(Item):
    """Fluorescent tube fittings on the ceiling over each printer (a faint 100 Hz shimmer)."""
    z = -90

    def __init__(self):
        super().__init__(-5.0, None, None, False)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(-7000, -6600, 7000, -3600)

    def draw(self, c, res, t):
        for cx in (XL, XR):
            for dx in (-1000, 1000):
                x = cx + dx
                add_glow(c, x, -4650, 2600, TUBE, 0.16, 0.45)
                c.drawRRect(rrect(x - 900, -4760, x + 900, -4560, 60), paint((60, 66, 74)))
                c.drawRRect(rrect(x - 850, -4700, x + 850, -4620, 40), paint(TUBE, 0.95))
                c.drawRRect(rrect(x - 850, -4700, x + 850, -4620, 40), paint(TUBE, 0.6, blur=40))


class Lamps(Item):
    """Indicator lamps on the cabinet doors out at the sides, blinking in loop-safe patterns."""
    z = -88

    def __init__(self):
        super().__init__(-5.0, None, None, False)
        self.pts = []
        for s in (-1, 1):
            for x in (5400.0, 6600.0, 4500.0):
                for k in range(9):
                    y = -2600 + k * 2200 + 500 * hsh(k, x)
                    for j in range(5):
                        self.pts.append((s * x + (j - 2) * 120, y, hsh(len(self.pts), 3), hsh(len(self.pts), 4)))

    def bounds(self, res):
        return skia.Rect.MakeLTRB(-7500, -4000, 7500, Y_P1 + 2000)

    def draw(self, c, res, t):
        v = res.view
        for (x, y, h1, h2) in self.pts:
            if not (v.left() - 100 < x < v.right() + 100 and v.top() - 100 < y < v.bottom() + 100):
                continue
            on = math.sin(lw(1.2 + 4.0 * h1) * t + 6.28 * h2) > 0.2 - 0.6 * h2
            rgb = LAMP_A if h1 > 0.7 else LAMP_G if h1 > 0.25 else (255, 70, 60)
            c.drawCircle(x, y, 34, paint((10, 12, 16)))
            if on:
                c.drawCircle(x, y, 24, paint(rgb, 0.95))
                add_glow(c, x, y, 120, rgb, 0.25)
            else:
                c.drawCircle(x, y, 24, paint(shade(rgb, 0.25), 0.9))


class TapeDrive(It):
    """A tape drive between the two papers: a slate cabinet, a smoked-glass door, two reels turning in fits and starts
    (loop-safe), a lamp strip."""
    z = -80

    def __init__(self, x, y, seed=0):
        super().__init__(-5.0, None, None, False)
        self.x, self.y, self.seed = x, y, seed

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 700, self.y - 1500, self.x + 700, self.y + 1500)

    def reel(self, c, x, y, r, ang, pack):
        c.drawCircle(x + 20, y + 30, r, paint((0, 0, 0), 0.5, blur=40))
        c.drawCircle(x, y, r * pack, paint((58, 40, 30)))                        # the tape pack
        c.drawCircle(x, y, r * pack, paint((90, 66, 50), 0.6, stroke=6))
        c.save(); c.translate(x, y); c.rotate(math.degrees(ang))
        fl = paint((176, 184, 194), 0.55)                                        # the clear-ish flange, three windows
        pth = skia.Path()
        pth.addCircle(0, 0, r)
        for k in range(3):
            a0 = k * 2 * math.pi / 3
            win = skia.Path()
            win.moveTo(math.cos(a0 - 0.62) * r * 0.32, math.sin(a0 - 0.62) * r * 0.32)
            win.lineTo(math.cos(a0 - 0.5) * r * 0.86, math.sin(a0 - 0.5) * r * 0.86)
            win.arcTo(skia.Rect.MakeLTRB(-r * 0.86, -r * 0.86, r * 0.86, r * 0.86), math.degrees(a0 - 0.5), 57, False)
            win.lineTo(math.cos(a0 + 0.62) * r * 0.32, math.sin(a0 + 0.62) * r * 0.32)
            win.close()
            pth = skia.Op(pth, win, skia.PathOp.kDifference_PathOp) or pth
        c.drawPath(pth, fl)
        c.drawCircle(0, 0, r, paint((210, 216, 224), 0.8, stroke=10))
        c.drawCircle(0, 0, r * 0.2, paint((196, 200, 208)))
        c.drawCircle(0, 0, r * 0.08, paint((40, 44, 50)))
        for k in range(3):
            a0 = k * 2 * math.pi / 3
            c.drawLine(math.cos(a0) * r * 0.08, math.sin(a0) * r * 0.08, math.cos(a0) * r * 0.2, math.sin(a0) * r * 0.2,
                       paint((90, 94, 100), 1.0, stroke=14))
        c.restore()

    def draw(self, c, res, t):
        x, y = self.x, self.y
        c.drawRRect(rrect(x - 560 + 40, y - 1380 + 60, x + 560 + 60, y + 1380 + 80, 40), paint((0, 0, 0), 0.6, blur=80))
        c.drawRRect(rrect(x - 560, y - 1380, x + 560, y + 1380, 40), lin(x - 560, 0, x + 560, 0, [(70, 78, 90), (98, 106, 118),
                                                                                                    (64, 72, 84)]))
        door = rrect(x - 480, y - 1290, x + 480, y + 420, 30)
        c.drawRRect(door, paint((16, 20, 26)))
        s = self.seed
        w1, w2 = lw(1.7 + 0.3 * s), lw(0.9 + 0.2 * s)
        a1 = w1 * t + 0.5 * math.sin(w2 * t + s)
        a2 = -lw(2.3 + 0.2 * s) * t - 0.4 * math.sin(w2 * t + 1.3 + s)
        self.reel(c, x, y - 860, 340, a1, 0.82)
        self.reel(c, x, y - 120, 340, a2, 0.58)
        c.drawLine(x - 300, y - 600, x - 300, y + 260, paint((58, 40, 30), 0.9, stroke=10))   # tape to the head
        c.drawRect(skia.Rect.MakeLTRB(x - 340, y + 220, x - 180, y + 330), paint((150, 156, 166)))
        c.drawRRect(door, lin(x - 480, y - 1290, x + 480, y + 420, [(255, 255, 255, 30), (255, 255, 255, 0),
                                                                     (255, 255, 255, 0), (255, 255, 255, 14)],
                              [0.0, 0.35, 0.8, 1.0]))
        c.drawRRect(door, paint((140, 150, 160), 0.6, stroke=12))
        # vacuum columns and the lamp strip below the door
        for dx in (-250, 250):
            c.drawRRect(rrect(x + dx - 110, y + 520, x + dx + 110, y + 1260, 20), paint((20, 24, 30)))
            ph = math.sin(lw(1.3 + 0.4 * s) * t + dx) * 120
            c.drawRect(skia.Rect.MakeLTRB(x + dx - 100, y + 760 + ph, x + dx + 100, y + 800 + ph), paint((58, 40, 30)))
        for j in range(4):
            on = math.sin(lw(2.0 + j * 0.7) * t + j + s) > -0.2
            rgb = LAMP_G if j < 2 else LAMP_A
            lx = x - 300 + j * 200
            c.drawCircle(lx, y + 470, 28, paint(rgb if on else shade(rgb, 0.25), 0.95))
            if on:
                add_glow(c, lx, y + 470, 110, rgb, 0.22)


class Printer(It):
    """A 1970s line printer on two steel brackets high on the wall: a putty top cover with a long smoked window onto the
    platen, where green-bar paper inches up past a print head that shuttles across it (loop-safe) between two tractor
    wheels; a slate front with the output slot and a small lamp panel."""
    z = -30

    def __init__(self, cx, seed=0):
        super().__init__(-5.0, None, None, False)
        self.cx, self.seed = cx, seed

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.cx - 2500, Y_PR0 - 400, self.cx + 2500, Y_PR1 + 900)

    def draw(self, c, res, t):
        cx = self.cx
        x0, x1 = cx - 2150, cx + 2150
        top = Y_PR0 + 600                                                       # a lower, wider body than a cabinet
        # wall brackets
        for bx in (x0 + 260, x1 - 260):
            pth = skia.Path()
            pth.moveTo(bx - 70, Y_PR1 - 20); pth.lineTo(bx + 70, Y_PR1 - 20); pth.lineTo(bx + 70, Y_PR1 + 620)
            pth.close()
            c.drawPath(pth, paint((0, 0, 0), 0.5, blur=30))
            c.drawPath(pth, paint((70, 76, 86)))
        c.drawRRect(rrect(x0 + 60, top + 90, x1 + 90, Y_PR1 + 120, 110), paint((0, 0, 0), 0.65, blur=120))
        ym = top + 1150                                                         # cover / front split
        c.drawRRect(rrect(x0, top, x1, ym + 60, 110), lin(0, top, 0, ym, [mix(PUTTY, (255, 255, 255), 0.14), PUTTY,
                                                                          shade(PUTTY, 0.8)]))
        c.drawRect(skia.Rect.MakeLTRB(x0, ym, x1, Y_PR1), lin(0, ym, 0, Y_PR1, [shade(SLATE, 1.25), SLATE, shade(SLATE, 0.7)]))
        c.drawRect(skia.Rect.MakeLTRB(x0, ym - 14, x1, ym + 14), paint((24, 26, 30), 0.9))
        c.drawRRect(rrect(x0, top, x1, top + 36, 18), paint((255, 255, 255), 0.25))
        # the window onto the platen
        wx0, wx1, wy0, wy1 = x0 + 220, x1 - 220, top + 230, ym - 200
        wr = rrect(wx0, wy0, wx1, wy1, 60)
        c.drawRRect(wr, paint((20, 23, 28)))
        c.save(); c.clipRRect(wr, True)
        px0, px1 = cx - HPW, cx + HPW
        c.drawRect(skia.Rect.MakeLTRB(px0, wy0, px1, wy1), paint(PAPER))
        band = BANDH * 0.8
        step = band * 2
        off = (t * lw(0.5) / (2 * math.pi) * step) % step                      # the paper inches up (loop-safe)
        gp = paint(GREENBAR)
        gp.setBlendMode(skia.BlendMode.kMultiply)
        y = wy0 - step + (step - off)
        k = 0
        while y < wy1:
            c.drawRect(skia.Rect.MakeLTRB(px0 + MARG, y, px1 - MARG, y + band), gp)
            for j in range(2):                                                  # printed rows on the paper
                ry = y + band * (0.35 + j * 0.9)
                ln = 0.25 + 0.6 * hsh(k * 2 + j, 7)
                c.drawRect(skia.Rect.MakeLTRB(px0 + MARG + 80, ry - 9, px0 + MARG + 80 + (PW - 2 * MARG - 160) * ln, ry + 9),
                           paint(INK, 0.45))
            y += step
            k += 1
        for hx in (px0 + MARG / 2, px1 - MARG / 2):                             # tractor wheels
            c.drawRect(skia.Rect.MakeLTRB(hx - 70, wy0, hx + 70, wy1), paint((40, 44, 50)))
            yy = wy0 - BANDH + (t * lw(0.5) / (2 * math.pi) * step * 0.5 % BANDH)
            while yy < wy1:
                c.drawCircle(hx, yy, 22, paint((150, 156, 164)))
                yy += BANDH
        # the ribbon and the rail, the shuttling head
        hy = wy1 - 150
        c.drawRect(skia.Rect.MakeLTRB(wx0, hy - 40, wx1, hy + 30), paint((16, 16, 20), 0.85))
        c.drawRect(skia.Rect.MakeLTRB(wx0, hy + 70, wx1, hy + 110), paint((176, 182, 190)))
        u = 0.5 + 0.5 * math.sin(lw(1.6 + 0.2 * self.seed) * t + 1.7 * self.seed)
        hx = px0 + MARG + 120 + (PW - 2 * MARG - 480) * u
        c.drawRRect(rrect(hx, hy - 120, hx + 240, hy + 150, 26), lin(hx, 0, hx + 240, 0, [(60, 64, 72), (120, 126, 136),
                                                                                        (50, 54, 60)]))
        c.drawRect(skia.Rect.MakeLTRB(hx + 90, hy - 40, hx + 150, hy + 30), paint((14, 14, 18)))
        c.restore()
        c.drawRRect(wr, lin(wx0, wy0, wx1, wy1, [(255, 255, 255, 54), (255, 255, 255, 0), (255, 255, 255, 0),
                                                 (255, 255, 255, 22)], [0.0, 0.3, 0.75, 1.0]))
        c.drawRRect(wr, paint((120, 116, 104), 0.9, stroke=16))
        # lamp panel on the slate front (right), vents (left)
        lx0, ly = x1 - 700, ym + 300
        c.drawRRect(rrect(lx0, ly - 130, x1 - 160, ly + 130, 26), paint((26, 30, 36)))
        for j, (rgb, w, ph) in enumerate(((LAMP_G, None, 0.0), (LAMP_A, 2.2, 0.4 + self.seed), ((230, 232, 236), 0.0, 0.0))):
            bx = lx0 + 90 + j * 150
            on = w is None or (w > 0 and math.sin(lw(w) * t + ph) > -0.1)
            c.drawRRect(rrect(bx, ly - 55, bx + 110, ly + 55, 14), paint(rgb if on else shade(rgb, 0.3), 0.95))
            if on:
                add_glow(c, bx + 55, ly, 220, rgb, 0.22)
        for k in range(7):
            vx = x0 + 200 + k * 130
            c.drawRect(skia.Rect.MakeLTRB(vx, ym + 180, vx + 60, ym + 560), paint((22, 26, 32), 0.8))
        # the output slot, its lip lit from above
        c.drawRect(skia.Rect.MakeLTRB(cx - HPW - 160, Y_PR1 - 150, cx + HPW + 160, Y_PR1 - 40), paint((8, 9, 12)))
        c.drawRect(skia.Rect.MakeLTRB(cx - HPW - 160, Y_PR1 - 40, cx + HPW + 160, Y_PR1), paint((96, 104, 116)))


class Paper(It):
    """A run of green-bar continuous-form paper hanging from its printer: paper fibres, pale green bands across the
    print area, tractor holes and micro-perforations down both margins, a perforated fold every page (alternate pages
    lean in and out), and its shadow on the wall."""
    z = -40

    def __init__(self, cx, y0, y1):
        super().__init__(-5.0, None, None, False)
        self.cx, self.y0, self.y1 = cx, y0, y1

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.cx - HPW - 300, self.y0 - 300, self.cx + HPW + 300, self.y1 + 300)

    def draw(self, c, res, t):
        v = res.view
        x0, x1 = self.cx - HPW, self.cx + HPW
        ya, yb = max(self.y0, v.top() - 300), min(self.y1, v.bottom() + 300)
        if ya >= yb:
            return
        c.drawRect(skia.Rect.MakeLTRB(x0 + 60, ya + 50, x1 + 110, yb + 70), paint((0, 0, 0), 0.6, blur=90))
        r = skia.Rect.MakeLTRB(x0, ya, x1, yb)
        c.save(); c.clipRect(r)
        tile_rect(c, tex(res, "paper", 512), r, BOARD.PAPER_W, x0, 0)
        gp = paint(GREENBAR)
        gp.setBlendMode(skia.BlendMode.kMultiply)
        k0 = math.floor((ya - R0) / BANDH)
        k1 = math.ceil((yb - R0) / BANDH)
        for k in range(k0, k1 + 1):
            if k % 2 == 0:
                c.drawRect(skia.Rect.MakeLTRB(x0 + MARG, R0 + k * BANDH, x1 - MARG, R0 + (k + 1) * BANDH), gp)
        # the folds: alternate pages lean in (lit at the top) and out (lit at the bottom)
        p0 = math.floor((ya - R0) / PH)
        p1 = math.ceil((yb - R0) / PH)
        for pg in range(p0, p1 + 1):
            yp = R0 + pg * PH
            if pg % 2 == 0:
                sh = lin(0, yp, 0, yp + PH, [(0, 0, 0, 0), (0, 0, 0, 0), (40, 30, 10, 22)], [0.0, 0.55, 1.0])
            else:
                sh = lin(0, yp, 0, yp + PH, [(40, 30, 10, 22), (0, 0, 0, 0), (255, 255, 255, 14)], [0.0, 0.45, 1.0])
            c.drawRect(skia.Rect.MakeLTRB(x0, yp, x1, yp + PH), sh)
            if yp > self.y0 + 10:
                c.drawRect(skia.Rect.MakeLTRB(x0, yp - 18, x1, yp + 2), paint((60, 50, 30), 0.16, blur=6))
                c.drawRect(skia.Rect.MakeLTRB(x0, yp + 2, x1, yp + 10), paint((255, 255, 255), 0.5))
                dp = paint((150, 146, 132), 0.8, stroke=5)
                dp.setPathEffect(skia.DashPathEffect.Make([20.0, 14.0], 0))
                c.drawLine(x0, yp, x1, yp, dp)
        # margin micro-perforations
        mp = paint((170, 166, 150), 0.7, stroke=4)
        mp.setPathEffect(skia.DashPathEffect.Make([14.0, 12.0], 0))
        for mx in (x0 + MARG, x1 - MARG):
            c.drawLine(mx, ya, mx, yb, mp)
        c.restore()
        # tractor holes (the wall shows through), with a faint torn-fibre rim
        hp = paint(shade(BG, 0.7))
        rp = paint((200, 196, 182), 0.8, stroke=3)
        k0 = math.floor((ya - R0) / BANDH)
        for k in range(k0, k1 + 1):
            hy = R0 + (k + 0.5) * BANDH
            if not (self.y0 + 30 < hy < self.y1 - 30):
                continue
            for hx in (x0 + MARG / 2, x1 - MARG / 2):
                c.drawCircle(hx, hy, HOLE_R, hp)
                c.drawCircle(hx, hy, HOLE_R, rp)
        c.drawRect(r, paint((150, 144, 128), 0.5, stroke=5))


class Leader(It):
    """A printed dot leader between a row's name and its amount."""
    z = 66

    def __init__(self, x0, x1, y, t_in, size=60, rgb=INK_G):
        super().__init__(t_in, None, None, False)
        self.x0, self.x1, self.y, self.size, self.rgb = x0, x1, y, size, rgb

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 100, self.y - 200, self.x1 + 100, self.y + 200)

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        a = self.fade(t)
        u = 1.0 if self.t_in <= 0 else ease_in_out(ramp(t, self.t_in, 0.16))
        p = paint(self.rgb, 0.8 * a)
        x = self.x0
        xe = self.x0 + (self.x1 - self.x0) * u
        while x < xe:
            c.drawCircle(x, self.y - self.size * 0.1, self.size * 0.14, p)
            x += self.size * 0.6


class Rule(It):
    """A printed rule (a row of dashes run together), printed left to right."""
    z = 60

    def __init__(self, x0, x1, y, t_in=-5.0, t_out=None, rgb=INK, w=12, dash=None):
        super().__init__(t_in, t_out, None, False)
        self.x0, self.x1, self.y, self.rgb, self.w, self.dash = x0, x1, y, rgb, w, dash

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 50, self.y - 50, self.x1 + 50, self.y + 50)

    def draw(self, c, res, t):
        a = self.fade(t)
        u = 1.0 if self.t_in <= 0 else ease_in_out(ramp(t, self.t_in, 0.2))
        if a <= 0.01 or u <= 0:
            return
        p = paint(self.rgb, 0.8 * a, stroke=self.w)
        p.setStrokeCap(skia.Paint.kButt_Cap)
        if self.dash:
            p.setPathEffect(skia.DashPathEffect.Make(list(self.dash), 0))
        c.drawLine(self.x0, self.y, self.x0 + (self.x1 - self.x0) * u, self.y, p)


class DollarBlock(It):
    """TRUE SCALE: one printed $ per dollar, MARKS_PER_ROW to a row. The first n1 print in black ribbon (row by row
    from t1a to t1b), the next n2 in red (row by row from t2a to t2b); the row that holds both prints its black part
    first. A row appears whole, as a line printer prints a line."""
    z = 68

    def __init__(self, x0, y0, n1, n2, per_row, px, py, size, t1a, t1b, t2a, t2b):
        super().__init__(min(t1a, t2a), None, None, True)
        self.x0, self.y0, self.n1, self.n2, self.per, self.px, self.py, self.size = x0, y0, n1, n2, per_row, px, py, size
        n = n1 + n2
        self.rows = (n + per_row - 1) // per_row
        r1 = [r for r in range(self.rows) if r * per_row < n1]                    # rows with black marks
        r2 = [r for r in range(self.rows) if (r + 1) * per_row > n1]              # rows with red marks
        self.tb = {r: t1a + (t1b - t1a) * i / max(1, len(r1) - 1) for i, r in enumerate(r1)}
        self.tr = {r: t2a + (t2b - t2a) * i / max(1, len(r2) - 1) for i, r in enumerate(r2)}

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 600, self.y0 - 600, self.x0 + self.per * self.px + 600,
                                  self.y0 + self.rows * self.py + 600)

    def cues(self):
        out = [("click", t, 0.09, {}) for t in self.tb.values()]
        out += [("click", t, 0.12, {}) for t in self.tr.values()]
        return out

    def xy(self, i):
        r, k = divmod(i, self.per)
        return self.x0 + (k + 0.5) * self.px, self.y0 + r * self.py

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        f = res.font("fig", self.size)
        g = f.textToGlyphs("$")
        wd = f.getWidths(g)[0]
        for i in range(self.n1 + self.n2):
            r = i // self.per
            red = i >= self.n1
            t0 = self.tr[r] if red else self.tb[r]
            if t < t0:
                continue
            k = min(1.0, (t - t0) / 0.05) * a
            x, y = self.xy(i)
            rgb = RED if red else INK
            c.drawString("$", x - wd / 2, y, f, paint(rgb, 0.2 * k, blur=2.5))
            c.drawString("$", x - wd / 2, y, f, paint(rgb, 0.93 * k))


class Cells(It):
    """Printed cells (TRUE SCALE): cols x rows boxes printed at t_in (grey outlines), the first n of them inked solid
    (row by row from t_fill over dur, or one a second from t_fill when every=1)."""
    z = 66

    def __init__(self, x0, y0, cols, rows, cell, pitch, n, t_in, t_fill, rgb=INK, dur=0.35, every=None, cue_until=None):
        super().__init__(t_in, None, None, True)
        self.x0, self.y0, self.cols, self.rows, self.cell, self.pitch = x0, y0, cols, rows, cell, pitch
        self.n, self.t_fill, self.rgb, self.dur, self.every, self.cue_until = n, t_fill, rgb, dur, every, cue_until

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 500, self.y0 - 500, self.x0 + self.cols * self.pitch + 500,
                                  self.y0 + self.rows * self.pitch + 500)

    def t_of(self, i):
        if self.every:
            return self.t_fill + self.every * (i + 1)
        return self.t_fill + self.dur * (i // self.cols) / max(1, self.rows - 1)

    def cues(self):
        if self.every:
            return [("tick", self.t_of(i), 0.16, {}) for i in range(self.n)
                    if self.cue_until is None or self.t_of(i) < self.cue_until]
        return [("ticks", self.t_fill, 0.12, {}), ("click", self.t_in, 0.08, {})]

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        a = self.fade(t) * self.appear(t, 0.12)
        if a <= 0.01:
            return
        op = paint(INK_G, 0.55 * a, stroke=8)
        for i in range(self.cols * self.rows):
            r, k = divmod(i, self.cols)
            x, y = self.x0 + k * self.pitch, self.y0 + r * self.pitch
            rc = skia.Rect.MakeLTRB(x, y, x + self.cell, y + self.cell)
            if i < self.n and t >= self.t_of(i):
                u = min(1.0, (t - self.t_of(i)) / 0.06)
                c.drawRect(rc, paint(self.rgb, 0.18 * a * u, blur=3))
                c.drawRect(rc, paint(self.rgb, 0.9 * a * u))
            else:
                c.drawRect(rc, op)


class Box(It):
    """An empty printed check box (it stays empty)."""
    z = 66

    def __init__(self, x, y, s, t_in):
        super().__init__(t_in, None, None, False)
        self.x, self.y, self.s = x, y, s

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 300, self.y - 300, self.x + self.s + 300, self.y + self.s + 300)

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        a = self.fade(t) * self.appear(t, 0.1)
        c.drawRect(skia.Rect.MakeLTRB(self.x, self.y, self.x + self.s, self.y + self.s), paint(INK, 0.9 * a, stroke=22))


class Sheet(It):
    """A mini monthly statement printed on the paper: a ruled box, a header line, charge rows as grey description bars
    and masked amounts ($**.**). Rows print top to bottom from t_in. row_y(i) gives a row's centre line."""
    z = 64

    def __init__(self, x0, y0, w, h, title, rows, t_in, size=120):
        super().__init__(t_in, None, None, True)
        self.x0, self.y0, self.w, self.h, self.title, self.rows, self.size = x0, y0, w, h, title, rows, size
        self.top = y0 + 300
        self.pitch = (h - 380) / len(rows)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 400, self.y0 - 400, self.x0 + self.w + 400, self.y0 + self.h + 400)

    def cues(self):
        return [("click", self.t_in, 0.1, {})]

    def row_y(self, i):
        return self.top + (i + 0.5) * self.pitch

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        a = self.fade(t)
        u = ramp(t, self.t_in, 0.45)
        x0, y0, x1, y1 = self.x0, self.y0, self.x0 + self.w, self.y0 + self.h
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), paint(INK, 0.75 * a * min(1.0, u * 4), stroke=10))
        dtext(c, res, self.title, (x0 + x1) / 2, y0 + 200, 150, "noteb", paint(INK, 0.9 * a * min(1.0, u * 4)), 0.04,
              "center")
        c.drawLine(x0 + 40, y0 + 270, x1 - 40, y0 + 270, paint(INK, 0.6 * a * min(1.0, u * 4), stroke=6))
        f = res.font("mono", self.size)
        amt = "$**.**"
        aw = tw(res, amt, self.size, "mono")
        for i, frac in enumerate(self.rows):
            if u < (i + 1) / (len(self.rows) + 1):
                break
            yy = self.row_y(i)
            bw = (self.w - aw - 200) * frac
            c.drawRect(skia.Rect.MakeLTRB(x0 + 60, yy - 26, x0 + 60 + bw, yy + 26), paint(INK_G, 0.55 * a))
            c.drawString(amt, x1 - 50 - aw, yy + self.size * 0.36, f, paint(INK, 0.85 * a))


class Felt(It):
    """Red felt-tip: a hand-drawn ellipse ('ring', with an overshoot) or a stroke ('line'), drawn on over dur."""
    z = 75

    def __init__(self, kind, x, y, w, h, t_in, dur=0.3, width=26, rot=-2.0, seed=0, sound=True):
        super().__init__(t_in, None, None, True)
        self.kind, self.x, self.y, self.w, self.h, self.dur, self.width, self.rot, self.seed = kind, x, y, w, h, dur, width, rot, seed
        self.snd = sound
        p = skia.Path()
        if kind == "ring":
            a0 = -2.5 + 0.4 * hsh(seed, 1)
            n = 60
            for k in range(n + 1):
                a = a0 + (2 * math.pi + 0.45) * k / n
                rr = 1 + 0.035 * math.sin(3 * a + seed) + 0.05 * (k / n)
                px, py = x + math.cos(a) * w / 2 * rr, y + math.sin(a) * h / 2 * rr
                if k == 0:
                    p.moveTo(px, py)
                else:
                    p.lineTo(px, py)
        else:
            p.moveTo(x - w / 2, y + h / 2)
            p.quadTo(x, y + h * 0.1 - 20, x + w / 2, y - h / 2)
        self.path = p

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w, self.y - self.h - 300, self.x + self.w, self.y + self.h + 300)

    def cues(self):
        return [("marker" if self.kind == "ring" else "snip", self.t_in, 0.16, {})] if self.snd else []

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        a = self.fade(t)
        u = ease_in_out(ramp(t, self.t_in, self.dur))
        pth = partial_path(self.path, u)
        c.save()
        c.translate(self.x, self.y); c.rotate(self.rot); c.translate(-self.x, -self.y)
        c.drawPath(pth, paint(MARKER, 0.85 * a, stroke=self.width))
        c.drawPath(pth, paint(shade(MARKER, 0.75), 0.3 * a, stroke=self.width * 0.45))
        c.restore()


class Band(Item):
    """Bottom (top=False): from y down, the wall again (world-anchored), darkened, so the captions and the fixed lines
    sit on the dark wall and nothing of the story shows through. Top (top=True): a dark fade (the player's icons)."""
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
        tile_rect(c, tex(res, "room", 1024), res.view, BOARD.ROOM_W, 0, 0, pp)
        c.restore()
        if not self.top:
            c.drawRect(r, lin(0, y0, 0, H, [(0, 0, 0, 90), (0, 0, 0, 70), (0, 0, 0, 180)], [0.0, 0.3, 1.0]))
        else:
            c.drawRect(r, paint((0, 0, 0), 0.5))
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
        fs = min([H * self.fs] + [fit(res, s, 0.78 * W, "noteb", 0.02) for s in self.lines])
        for i, s in enumerate(self.lines):
            x, y = 0.465 * W, H * (self.fy + i * self.gap)
            dtext(c, res, s, x, y, fs, "noteb", paint((0, 0, 0), 0.85, blur=fs * 0.25), 0.02, "center")
            dtext(c, res, s, x, y, fs, "noteb", paint((222, 228, 236), 0.92), 0.02, "center")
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
    look = dict(board="room.png", bg=BG, grade=(1.0, 1.0, 1.02), grain=0.018, glow=0.18, vignette=0.5, curve=0.15, dim=DIM)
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
    t1_eighty, t1_month, t1_guessed, t1_subs = W(1, "Eighty"), W(1, "month"), W(1, "guessed"), W(1, "subscriptions")
    t2_real, t2_two, t2_dollars = W(2, "real"), W(2, "Two"), W(2, "dollars")
    t3_twenty, t3_research, t3_thousand, t3_people, t3_ten, t3_guess, t3_total = (
        W(3, "twenty"), W(3, "research"), W(3, "thousand"), W(3, "people"), W(3, "ten"), W(3, "guess"), W(3, "total"))
    t4_later, t4_each, t4_stream, t4_clothes, t4_cosm, t4_food = (W(4, "Later"), W(4, "each"), W(4, "streaming"),
                                                                  W(4, "clothes"), W(4, "cosmetics"), W(4, "food"))
    t5_gap, t5_hundred, t5_thirty, t5_month = W(5, "gap"), W(5, "hundred"), W(5, "thirty"), W(5, "month")
    t6_about, t6_sixteen, t6_year = W(6, "about"), W(6, "sixteen"), W(6, "year")
    t7_seventy, t7_every, t7_auto = W(7, "Seventy"), W(7, "every"), W(7, "autopay")
    t8_forty, t8_stopped, t8_forgot, t8_paying = W(8, "Forty"), W(8, "stopped"), W(8, "forgot"), W(8, "paying")
    t9_bill, t9_open, t9_nothing, t9_approve = W(9, "bill"), W(9, "open"), W(9, "Nothing"), W(9, "approve")
    t10_once, t10_year, t10_three, t10_state = W(10, "once"), W(10, "year"), W(10, "three"), W(10, "statements")
    t11_circle, t11_charge, t11_repeats = W(11, "Circle"), W(11, "charge"), W(11, "repeats")
    t12_use, t12_last, t12_cancel = W(12, "use"), W(12, "last"), W(12, "Cancel")
    t13_ask, t13_what, t13_really, t13_cost = W(13, "ask"), W(13, "what"), W(13, "really"), W(13, "cost")
    t_wide = L(13) + 0.1

    # ============================================================ the world
    room = Room()
    film.items[film.items.index(film.board)] = room
    film.board = room
    add(Tubes())
    add(Lamps())
    for i, ty in enumerate((R0 + 1500, R0 + CH + 1300, R1 + 1500, R1 + CH + 1300, R2 + 1500, R2 + CH + 1300)):
        add(TapeDrive(GAP_X, ty, seed=i))
    for i, cx in enumerate((XL, XR)):
        add(Printer(cx, seed=i))
        add(Paper(cx, Y_P0, Y_P1))

    def box(cx, y0, y1, pad=90):
        return (cx - HPW - pad, y0 - pad, cx + HPW + pad, y1 + pad)

    def head(cx, y0, text, t_in=-5.0, size=175):
        return lab(text, cx, y0 + 420, size, "labelm", "grey", t_in=t_in, track=0.1, max_w=2 * TX)

    s_q = min(470.0, fit(res, "SUBSCRIPTIONS", 2 * TX, "label", 0.01))

    # ============================================================ A: the hook (frame 0, lines 1, 2, 13)
    xa, ya = XL, R0
    head(xa, ya, "C+R RESEARCH SURVEY  \u00b7  " + F.RESP_TXT + " CONSUMERS  \u00b7  " + F.YEAR_LABEL)
    lab("WHAT DO YOUR", xa, ya + 1080, s_q, "label", "ink", track=0.01, max_w=2 * TX)
    lab("SUBSCRIPTIONS", xa, ya + 1620, s_q, "label", "ink", track=0.01, max_w=2 * TX)
    lab("COST A MONTH?", xa, ya + 2160, s_q, "label", "red", track=0.01, max_w=2 * TX)
    lab("THE AVERAGE GUESS", xa, ya + PH + 400, 280, "label", "ink", track=0.06, max_w=2 * TX)
    g86 = lab(F.GUESS_TXT, xa, ya + PH + 1195, 780, "fig", "ink", track=0.0, max_w=2 * TX, wear=True,
              pulse=(t1_eighty - 0.02,))
    ring = add(Felt("ring", xa, ya + PH + 1195 - 300, 1650, 900, t1_guessed - 0.1, dur=0.35, width=26, rot=-3, seed=11))
    ring.t_out = t_wide + 0.55
    lab("THE REAL AVERAGE", xa, ya + PH + 1565, 280, "label", "ink", track=0.06, max_w=2 * TX)
    t_mask = t13_really - 0.05
    lab(F.REAL_TXT, xa, ya + PH + 2357, 780, "fig", "red", track=0.0, max_w=2 * TX, wear=True, t_land=t2_two - 0.04,
        ph="$***", t_mask=t_mask, sound="stamp")

    # ============================================================ B: the test (lines 3, 4)
    xb, yb = XL, R1
    head(xb, yb, "THE TEST  \u00b7  " + F.SURVEY_TXT, t_in=L(3) - 0.35)
    lab("C+R RESEARCH ASKED", xb, yb + 900, 300, "label", "ink", t_in=L(3) + 0.15, track=0.06, max_w=2 * TX)
    s_k = 650.0
    wk = tw(res, F.RESP_TXT, s_k, "fig")
    wp = tw(res, "PEOPLE", 300, "label", 0.08)
    kx = xb - (wk + 110 + wp) / 2
    lab(F.RESP_TXT, kx, yb + 1640, s_k, "fig", "ink", t_in=t3_thousand - 0.04, align="left", track=0.0, wear=True,
        wipe=0.0, sound="impact")
    lab("PEOPLE", kx + wk + 110, yb + 1640, 300, "label", "ink", t_in=t3_people - 0.04, align="left", track=0.08)
    lab(F.SECONDS_TXT + " SECONDS TO GUESS", xb, yb + 2010, 300, "label", "red", t_in=t3_ten - 0.05, track=0.04,
        max_w=2 * TX)
    t_tick0 = L(3) - 0.8                                       # 10 real seconds: cell 1 at L(3)+0.2 ... cell 10 as B is left
    add(Cells(xb - TX + 10, yb + 2095, F.TIMER_CELLS, 1, 200, 290, F.TIMER_CELLS, L(3) - 0.3, t_tick0, rgb=RED,
              every=1.0, cue_until=L(5) - 0.4))
    head(xb, yb + PH, "LATER: ONE BY ONE", t_in=t4_later - 0.05, size=230)
    rows_t = (t4_stream, t4_clothes, t4_cosm, t4_food, t4_food + 0.28)
    for i, (name, tt) in enumerate(zip(F.CATEGORIES, rows_t)):
        yy = yb + PH + 840 + i * 290
        lab(name, xb - TX, yy, 220, "mono", "ink", t_in=tt - 0.04, align="left", track=0.0, max_w=1500)
        add(Leader(xb - TX + tw(res, name, 220, "mono") + 60, xb + TX - tw(res, "$**.**", 220, "mono") - 60, yy, tt + 0.04,
                   size=110))
        lab("$**.**", xb + TX, yy, 220, "mono", "grey", t_in=tt + 0.08, align="right", track=0.0, wipe=0.08)
    t_tot = t4_food + 0.5
    add(Rule(xb - TX, xb + TX, yb + PH + 2180, t_in=t_tot - 0.12, w=10, dash=(36.0, 18.0)))
    lab("TOTAL", xb - TX, yb + PH + 2420, 250, "mono", "ink", t_in=t_tot, align="left", track=0.0)
    lab(F.REAL_TXT, xb + TX, yb + PH + 2420, 250, "mono", "red", t_in=t_tot, align="right", track=0.0)

    # ============================================================ C: the gap, at true scale (lines 5, 6)
    xc, yc = XL, R2
    head(xc, yc, "THE GAP  \u00b7  " + F.MARK_KEY_TXT + "  \u00b7  " + F.YEAR_LABEL + " AVERAGES", t_in=L(5) - 0.45)
    dpx, dpy, dsz = 2 * TX / F.MARKS_PER_ROW, 160.0, 160.0
    blk = add(DollarBlock(xc - TX, yc + 720, F.GUESS_MARKS, F.GAP_MARKS, F.MARKS_PER_ROW, dpx, dpy, dsz,
                          L(5) - 0.35, L(5) + 0.05, t5_gap + 0.05, t5_thirty + 0.05))
    assert (blk.rows - 1) * dpy + 720 + 0.15 * dsz < PH - 150, blk.rows
    lab("BLACK: THE GUESS  \u00b7  RED: WHAT IT MISSED", xc, yc + PH + 360, 190, "labelm", "grey", t_in=L(5) + 0.05,
        track=0.06, max_w=2 * TX)
    lab(F.GAP_TXT, xc, yc + PH + 1170, 780, "fig", "red", t_in=t5_hundred - 0.04, track=0.0, max_w=2 * TX, wear=True,
        wipe=0.0, sound="impact")
    lab("A MONTH", xc, yc + PH + 1550, 290, "label", "ink", t_in=t5_month - 0.05, track=0.08, max_w=2 * TX)
    lab(F.YEAR_MATH_TXT, xc, yc + PH + 1840, 185, "mono", "ink", t_in=t6_sixteen - 0.04, track=0.0, max_w=2 * TX)
    s_y = 430.0
    wy = tw(res, F.YEAR_TXT, s_y, "fig")
    wa = tw(res, "A YEAR", 290, "label", 0.06)
    ywx = xc - (wy + 120 + wa) / 2
    lab(F.YEAR_TXT, ywx, yc + PH + 2360, s_y, "fig", "ink", t_in=t6_sixteen - 0.04, align="left", track=0.0, wear=True,
        wipe=0.0, sound="impact")
    lab("A YEAR", ywx + wy + 120, yc + PH + 2360, 290, "label", "ink", t_in=t6_year - 0.05, align="left", track=0.06)

    # ============================================================ D: why (lines 7, 8)
    xd, yd = XR, R2
    head(xd, yd, "WHY?  \u00b7  " + F.GRID_KEY_TXT, t_in=L(7) - 0.4)
    cell, pitch = 104.0, 128.0
    add(Cells(xd - TX, yd + 700, 10, 10, cell, pitch, F.AUTOPAY_ALL_PCT, L(7) - 0.3, t7_seventy - 0.02, rgb=INK))
    gx = xd - TX + 10 * pitch + 140
    lab(F.AUTOPAY_TXT, gx, yd + 1380, 700, "fig", "ink", t_in=t7_seventy - 0.04, align="left", track=0.0,
        max_w=xd + TX - gx, wear=True, wipe=0.0, sound="impact")
    lab("ALL ON", gx, yd + 1720, 290, "label", "ink", t_in=t7_every - 0.05, align="left", track=0.06, max_w=xd + TX - gx)
    lab("AUTOPAY", gx, yd + 2040, 290, "label", "ink", t_in=t7_auto - 0.05, align="left", track=0.06, max_w=xd + TX - gx)
    gx2 = xd + TX - 10 * pitch + (pitch - cell)
    add(Cells(gx2, yd + PH + 380, 10, 10, cell, pitch, F.FORGOT_PCT, L(8) - 0.3, t8_forty - 0.02, rgb=RED))
    lab(F.FORGOT_TXT, xd - TX, yd + PH + 1060, 700, "fig", "red", t_in=t8_forty - 0.04, align="left", track=0.0,
        max_w=gx2 - 140 - (xd - TX), wear=True, wipe=0.0, sound="impact")
    for i, (txt, tt) in enumerate((("PAID FOR ONE", t8_stopped), ("THEY NO", t8_forgot - 0.2), ("LONGER USED", t8_forgot))):
        lab(txt, xd - TX, yd + PH + 1400 + i * 300, 260, "label", "ink", t_in=tt - 0.05, align="left", track=0.05,
            max_w=gx2 - 140 - (xd - TX))
    lab(F.SRC_TXT, xd, yd + PH + 2330, 165, "noteb", "grey", t_in=t8_paying, track=0.06, max_w=2 * TX)

    # ============================================================ E: autopay (line 9)
    xe, ye = XR, R1
    head(xe, ye, "EVERY MONTH, BY ITSELF", t_in=L(9) - 0.4)
    lab("AUTOPAY", xe, ye + 1250, 760, "fig", "ink", t_in=L(9) - 0.3, track=0.0, max_w=2 * TX, wear=True, wipe=0.12)
    for i, (txt, tt) in enumerate((("BILL OPENED", t9_bill), ("CHARGE APPROVED", t9_approve - 0.1))):
        yy = ye + 1750 + i * 360
        add(Box(xe - TX, yy - 240, 240, tt - 0.05))
        lab(txt, xe - TX + 360, yy, 270, "label", "ink", t_in=tt - 0.05, align="left", track=0.05, max_w=2 * TX - 360)
    for i in range(6):
        tt = L(9) + 0.05 + 0.33 * i
        yy = ye + PH + 420 + i * 300
        lab("CHARGE", xe - TX, yy, 180, "mono", "ink", t_in=tt, align="left", track=0.0, wipe=0.1)
        add(Leader(xe - TX + tw(res, "CHARGE", 180, "mono") + 50,
                   xe + TX - tw(res, "PAID AUTOMATICALLY", 180, "mono") - 50, yy, tt + 0.05, size=100))
        lab("PAID AUTOMATICALLY", xe + TX, yy, 180, "mono", "red", t_in=tt + 0.1, align="right", track=0.0, wipe=0.1)

    # ============================================================ F: the lesson (lines 10, 11, 12)
    xf, yf = XR, R0
    head(xf, yf, "LESSON  \u00b7  EDUCATION, NOT FINANCIAL ADVICE", t_in=L(10) - 0.4)
    lab(F.LESSON_EVERY, xf, yf + 1120, 520, "label", "ink", t_in=t10_once - 0.05, track=0.03, max_w=2 * TX)
    lab(F.LESSON_MONTHS_TXT, xf, yf + 1580, 300, "label", "ink", t_in=t10_three - 0.05, track=0.05, max_w=2 * TX)
    lab("SAME CHARGE, EVERY MONTH", xf, yf + 2080, 290, "label", "red", t_in=t11_charge - 0.05, track=0.05, max_w=2 * TX)
    sw, sg = 880.0, 130.0
    sy0, sh = yf + PH + 250, 1900.0
    pattern = [0.55, 0.8, 0.35, 0.7, 0.45, 0.62, 0.9, 0.5]
    sheets = []
    for m in range(F.LESSON_MONTHS):
        rows = [pattern[i] if i in F.LESSON_REPEATS else 0.25 + 0.65 * hsh(i * 7 + m, 9) for i in range(F.LESSON_ROWS)]
        sheets.append(add(Sheet(xf - TX + m * (sw + sg), sy0, sw, sh, f"MONTH {m + 1}", rows, t10_state - 0.25 + 0.12 * m)))
    for j, r in enumerate(F.LESSON_REPEATS):
        for m, sh_ in enumerate(sheets):
            add(Felt("ring", sh_.x0 + sw / 2, sh_.row_y(r), sw - 40, 200, t11_repeats - 0.35 + 0.09 * (3 * j + m), dur=0.26,
                     width=22, seed=3 * j + m, sound=(m == 0)))
    for m, sh_ in enumerate(sheets):
        add(Felt("line", sh_.x0 + sw / 2, sh_.row_y(F.LESSON_UNUSED), sw - 120, 60, t12_cancel - 0.3 + 0.08 * m, dur=0.16,
                 width=30, rot=-3, seed=m, sound=(m == 0)))
    lab("NOT USED LAST MONTH?", xf, yf + PH + 2390, 280, "label", "red", t_in=t12_use - 0.05, track=0.05, max_w=2 * TX)
    lab("CANCEL", xf + 470, sheets[0].row_y(F.LESSON_UNUSED) + 360, 500, "marker", "marker", t_in=t12_cancel, rot=-6,
        track=0.02, wipe=0.35)

    # ============================================================ camera
    a_box = box(XL, R0, R0 + CH)
    b_box, c_box = box(XL, R1, R1 + CH), box(XL, R2, R2 + CH)
    d_box, e_box, f_box = box(XR, R2, R2 + CH), box(XR, R1, R1 + CH), box(XR, R0, R0 + CH)
    wide = (XL - HPW - 700, Y_PR0 - 700, XR + HPW + 700, R0 + CH + 300)
    z0 = frame(0.0, *a_box, rot=-0.1, strength=0.16)
    frame(t1_eighty + 0.1, *a_box, rot=-0.07, k=1.015, strength=0.18, light=(XL, R0 + PH + 900))
    frame(E(1) + 0.02, *a_box, rot=-0.05, k=1.025, strength=0.18, light=(XL, R0 + PH + 1300))
    frame(t2_two + 0.25, *a_box, rot=-0.03, k=1.035, strength=0.2, light=(XL, R0 + PH + 1900))
    frame(E(2) + 0.05, *a_box, rot=-0.02, k=1.04, strength=0.2, light=(XL, R0 + PH + 2000))
    b_top = box(XL, R1, R1 + PH + 300)
    frame(L(3) + 0.3, *b_top, rot=0.08, strength=0.2, light=(XL, R1 + 1300), anchor="top")
    frame(t3_ten + 0.2, *b_top, rot=0.06, k=1.015, strength=0.2, light=(XL, R1 + 1800), anchor="top")
    frame(E(3) + 0.05, *b_top, rot=0.04, k=1.025, strength=0.2, light=(XL, R1 + 2100), anchor="top")
    frame(t4_stream + 0.1, *b_box, rot=0.03, k=1.03, strength=0.2, light=(XL, R1 + PH + 1200))
    frame(E(4) + 0.02, *b_box, rot=0.02, k=1.04, strength=0.2, light=(XL, R1 + PH + 1700))
    zc = frame(L(5) + 0.3, *box(XL, R2, R2 + PH + 400), rot=-0.08, strength=0.22, light=(XL, R2 + 1500), anchor="top")
    frame(t5_thirty + 0.3, *box(XL, R2, R2 + PH + 400), rot=-0.05, k=1.0, strength=0.22, light=(XL, R2 + PH + 800),
          anchor="top")
    frame(L(6) + 0.25, *c_box, rot=-0.03, k=1.0, strength=0.2, light=(XL, R2 + PH + 1700))
    frame(E(6) + 0.05, *c_box, rot=-0.01, k=1.02, strength=0.2, light=(XL, R2 + PH + 2000))
    d_top = box(XR, R2, R2 + PH + 300)
    frame(L(7) + 0.32, *d_top, rot=0.08, strength=0.2, light=(XR, R2 + 1400), anchor="top")
    frame(t7_auto + 0.1, *d_top, rot=0.06, k=1.015, strength=0.2, light=(XR, R2 + 1700), anchor="top")
    frame(L(8) + 0.25, *d_box, rot=0.04, k=1.025, strength=0.2, light=(XR, R2 + PH + 1100))
    frame(E(8) + 0.05, *d_box, rot=0.03, k=1.04, strength=0.2, light=(XR, R2 + PH + 1500))
    frame(L(9) + 0.3, *e_box, rot=-0.07, strength=0.2, light=(XR, R1 + 1700))
    frame(E(9) + 0.05, *e_box, rot=-0.05, k=1.025, strength=0.2, light=(XR, R1 + PH))
    frame(L(10) + 0.3, *f_box, rot=0.07, strength=0.2, light=(XR, R0 + 1500))
    frame(t10_state + 0.2, *f_box, rot=0.05, k=1.015, strength=0.2, light=(XR, R0 + PH + 600))
    frame(t11_repeats + 0.2, *f_box, rot=0.04, k=1.025, strength=0.2, light=(XR, R0 + PH + 1100))
    frame(t12_cancel + 0.2, *f_box, rot=0.03, k=1.035, strength=0.2, light=(XR, R0 + PH + 1500))
    frame(E(12) + 0.1, *f_box, rot=0.02, k=1.04, strength=0.2, light=(XR, R0 + PH + 1500))
    frame(t_wide + 0.5, *wide, rot=-0.06, strength=0.1, radius=0.75 * FH / 0.3, light=(0, R0 + 1500))
    frame(t_wide + 1.0, *wide, rot=-0.08, k=1.02, strength=0.1, radius=0.75 * FH / 0.3, light=(0, R0 + 1500))
    t_A = hold0 - 0.06
    frame(t_A, *a_box, rot=-0.1, strength=0.16)

    def wob(t):
        hx = 7 * math.sin(t * 0.83 + 1.3) + 4 * math.sin(t * 1.71 + 0.2) + 2.5 * math.sin(t * 3.3)
        hy = 6 * math.sin(t * 0.67 + 2.1) + 3.5 * math.sin(t * 1.93 + 1.1) + 2 * math.sin(t * 2.9 + 0.5)
        hr = 0.12 * math.sin(t * 0.51 + 0.4) + 0.05 * math.sin(t * 1.37)
        return hx, hy, hr
    k0 = [k for k in film.cam_keys if k[0] == 0.0][0]
    w0 = wob(0.0)
    n0 = int(math.ceil((dur - 0.6) * 30))
    hold = [n / 30 for n in range(n0, int(math.floor(dur * 30)) + 1)] + [dur]
    assert t_wide + 1.1 < t_A < hold[0] - 0.05, ("no room for the loop", t_wide, t_A, hold[0])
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

    add(Band(0.655, False))
    add(Band(0.061, True, soft=0.014))
    add(Disclaimer([F.SOURCES_TXT, F.DISCLAIMER_TXT]))

    film.cue("impact", t1_eighty + 0.02, 0.1)
    film.cue("boom", t5_hundred + 0.02, 0.1)
    film.cue("riser", L(5) - 0.9, 0.1, dur=0.85)
    film.cue("boom", t12_cancel + 0.05, 0.06)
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
    film._hits = dict(t0=0.0, l1=E(1) - 0.2, l2=t2_dollars + 0.3, l3=t3_total + 0.1, l4=E(4) + 0.1, l5=t5_month + 0.2,
                      l6=t6_year + 0.3, l7=t7_auto + 0.4, l8=t8_paying + 0.3, l9=t9_approve + 0.3, l10=t10_state + 0.6,
                      l11=t11_repeats + 0.6, l12=t12_cancel + 0.6, wide=t_wide + 0.9, l13=t13_cost, end=dur - 0.2)
    film._timing_report = T.report()
    film._boxes = dict(A=a_box, B=b_box, C=c_box, D=d_box, E=e_box, F=f_box, WIDE=wide)
    return film
