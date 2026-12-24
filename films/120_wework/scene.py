"""120 WEWORK: FROM A $47B VALUATION TO BANKRUPTCY.  Vertical Short (1080x1920) on this film's own board, THE TOWER
AT NIGHT (make_board.py): the glass curtain wall of an office tower seen face on from across the street at night.
Its windows are the pixels.

  LIT WINDOWS     an office light switches on behind a pane (lit.png, tinted): fluorescent flicker, then steady.
                  Lit windows spell the big figures in a 5 x 7 window font ($47B gold, $1.06 red) and draw every bar:
                  one lit window or floor = a fixed amount, stated on screen, so each bar is to scale.
                  A figure shows as dim question marks until the voice says it.
  PROJECTED TYPE  words and smaller figures are projected onto the facade (light type; the mullions and spandrel
                  bands break it a little, as a projection on a curtain wall does)
  PHOTO BLOCKS    the three credited photos shown across blocks of windows, floor by floor (P01 a WeWork sign,
                  P02 a bare office floor, P03 a WeWork lounge; all CC BY 2.0)
  THE BANNER      a red vinyl IPO banner unrolls down the facade and is hauled back up (an illustration)

Remake of 052_wework: every figure comes from facts.py (the old spec's constants and asserts, plus checks of every
string shown); script.json fact_notes maps them line by line.

    left column (x = XL, going down)            right column (x = XR, going down)
    A  HOOK (frame 0; line 1 and the loop)      F  THE RENT STACK (8): 47.2 floors lit red, $1B a floor
    B  SOFTBANK ROUND (2): sign photo           E  $1.06 LOST (7): red window figure
    C  LEASES / MEMBERS (3, 4)                  G  THE IPO BANNER (9)
    D  2018 (5, 6): revenue vs net loss rows    H  74% OF REVENUE (10): 10 x 10 windows
                                                I  CHAPTER 11 (11, 12): lights out; liabilities vs assets rows
                                                J  THE LESSON (13, 14)

Camera: A -> B -> C -> D down the left; right to E; up the rent stack on line 8 into a wide shot that shows the gold
$47B valuation (A) beside the 47 red floors of signed rent (F); down to G, H, I, J; on line 15 every cluster lights
again and the camera pulls back over the whole tower, then pushes into the frame-0 key of A. The last 0.6 s hold the
frame-0 key frame by frame, so the Short loops on the same picture.

World units are 4K px at zoom 1; a vertical frame at zoom z shows 3840/z x 6827/z. Every cluster is framed between
8.5 % and 64.5 % of the height and between 6 % and 86 % of the width; Band redraws the facade below 65.5 % and above
6.6 % (the captions and the player's icons sit on plain facade).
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
from engine import (SAMPLING, Board, Film, Item, clamp, ease_in_out, ease_out_cubic, paint,  # noqa: E402
                    ramp, text_width)

# ------------------------------------------------------------------ the look
WARM = (255, 222, 166)           # office light
GOLD = (255, 188, 64)            # the valuation
RED = (255, 64, 52)              # losses, rent, debts
AMBER = (255, 146, 44)           # the leases
COOL = (176, 214, 255)           # members (short deals)
CREAM = (246, 238, 222)          # projected type
GOLD_P = (255, 204, 96)
RED_P = (255, 96, 80)
COOL_P = (178, 214, 255)
AMBER_P = (255, 172, 84)
MUTE_P = (176, 188, 206)         # small projected notes
BG = (6, 8, 13)
DIM = (2, 3, 7)

BW, FLH, MW, SP = BOARD.BW, BOARD.FLH, BOARD.MW, BOARD.SP
IL0, IL1 = -28, -5               # left column: bays -28 .. -6 (23 bays)
IR0, IR1 = 5, 28                 # right column: bays 5 .. 27
LX0, LX1 = IL0 * BW, IL1 * BW
RX0, RX1 = IR0 * BW, IR1 * BW
XL, XR = (LX0 + LX1) / 2, (RX0 + RX1) / 2
CW = LX1 - LX0                   # 3680
FH = kit.FORMATS["short"]["fh"]
FW = kit.FW
TOP_F, BOT_F = 0.085, 0.645      # a framed cluster sits between 8.5 % and 64.5 % of the height
LEFT_F, RIGHT_F = 0.06, 0.86     # ... and between 6 % and 86 % of the width


# ------------------------------------------------------------------ helpers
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


def qmarks(text):
    return "".join("?" if ch.isdigit() else ch for ch in text)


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


def tile_rect(c, img, rect, tw_, ox=0.0, oy=0.0, p=None):
    """Cover rect with copies of img, each tw_ world px wide (drawImageRect tiles, never an image shader: an image
    shader is ~100x slower in this skia build)."""
    th_ = tw_ * img.height() / img.width()
    x0 = math.floor((rect.left() - ox) / tw_) * tw_ + ox
    y0 = math.floor((rect.top() - oy) / th_) * th_ + oy
    y = y0
    while y < rect.bottom():
        x = x0
        while x < rect.right():
            c.drawImageRect(img, skia.Rect.MakeXYWH(x, y, tw_ + 0.5, th_ + 0.5), SAMPLING, p)
            x += tw_
        y += th_


def lin(x0, y0, x1, y1, cols, pos=None):
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(x0, y0), skia.Point(x1, y1)],
                                               [skia.Color(*c) if len(c) == 4 else skia.Color(*c, 255) for c in cols], pos))
    return p


def grid_cut(c, rect, a_m, a_s):
    """DstOut the facade's mullions (a_m) and spandrel bands (a_s) from what was drawn in the current layer inside
    rect: light that falls on the curtain wall is broken by its frame."""
    if a_m > 0:
        pm = skia.Paint(AntiAlias=True); pm.setColor(skia.Color(0, 0, 0, int(255 * a_m))); pm.setBlendMode(skia.BlendMode.kDstOut)
        i0, i1 = math.floor(rect.left() / BW), math.ceil(rect.right() / BW)
        for i in range(i0, i1 + 1):
            c.drawRect(skia.Rect.MakeLTRB(i * BW - MW / 2, rect.top(), i * BW + MW / 2, rect.bottom()), pm)
    if a_s > 0:
        ps = skia.Paint(AntiAlias=True); ps.setColor(skia.Color(0, 0, 0, int(255 * a_s))); ps.setBlendMode(skia.BlendMode.kDstOut)
        j0, j1 = math.floor(rect.top() / FLH), math.ceil(rect.bottom() / FLH)
        for j in range(j0 - 1, j1 + 1):
            y = j * FLH + FLH - SP
            c.drawRect(skia.Rect.MakeLTRB(rect.left(), y, rect.right(), y + SP), ps)


FLICK = (0.55, 0.08, 0.85, 0.3, 1.0)          # a fluorescent tube catching: levels in steps of FLICK_DT
FLICK_DT = 0.028


def flick_level(u, pattern=FLICK, dt=FLICK_DT):
    if u < 0:
        return 0.0
    k = int(u / dt)
    return pattern[k] if k < len(pattern) else 1.0


# ------------------------------------------------------------------ the window font (5 x 7, one window a pixel)
GLYPHS = {
    "0": ["01110", "10001", "10011", "10101", "11001", "10001", "01110"],
    "1": ["010", "110", "010", "010", "010", "010", "111"],
    "2": ["01110", "10001", "00001", "00010", "00100", "01000", "11111"],
    "3": ["11110", "00001", "00001", "01110", "00001", "00001", "11110"],
    "4": ["00010", "00110", "01010", "10010", "11111", "00010", "00010"],
    "5": ["11111", "10000", "11110", "00001", "00001", "10001", "01110"],
    "6": ["00110", "01000", "10000", "11110", "10001", "10001", "01110"],
    "7": ["11111", "00001", "00010", "00100", "01000", "01000", "01000"],
    "8": ["01110", "10001", "10001", "01110", "10001", "10001", "01110"],
    "9": ["01110", "10001", "10001", "01111", "00001", "00010", "01100"],
    "$": ["00100", "01111", "10100", "01110", "00101", "11110", "00100"],
    "B": ["11110", "10001", "10001", "11110", "10001", "10001", "11110"],
    ".": ["0", "0", "0", "0", "0", "0", "1"],
    "?": ["01110", "10001", "00001", "00010", "00100", "00000", "00100"],
    "?3": ["010", "101", "001", "010", "010", "000", "010"],
    "%": ["11001", "11010", "00010", "00100", "01000", "01011", "10011"],
}


def glyph_width(text):
    return sum(len(GLYPHS[ch][0]) for ch in text) + len(text) - 1


def glyph_cells(text, i0, j0, q=False):
    """Cells (i, j, k) of text in the window font, top-left at bay i0, floor j0; k = index of the glyph.
    q=True: each digit becomes a question mark of the same width (the placeholder)."""
    out, i = [], i0
    for k, ch in enumerate(text):
        g = GLYPHS[ch]
        if q and ch.isdigit():
            g = GLYPHS["?3"] if len(g[0]) == 3 else GLYPHS["?"]
        for r, row in enumerate(g):
            for s, bit in enumerate(row):
                if bit == "1":
                    out.append((i + s, j0 + r, k))
        i += len(g[0]) + 1
    return out


class It(Item):
    """Item with an AWAY window: away = (t_leave, t_back) dims it out from t_leave (the camera has moved on) and
    brings it back from t_back (the final pull-back over the whole tower); t_back None = gone for good."""
    away = None

    def fade(self, t):
        k = 1.0 if self.t_out is None else 1 - ramp(t, self.t_out, 0.6)
        if self.away:
            t0, t1 = self.away
            if t >= t0:
                k *= ramp(t, t1, 0.3) if (t1 is not None and t >= t1) else 1 - ramp(t, t0, 0.45)
        return k


# ------------------------------------------------------------------ the board and the frame furniture
class FacadeBoard(Board):
    """The curtain wall: make_board.py's tile drawn TILE_W x TILE_H world px, origin at bay 0 / floor 0."""

    def __init__(self):
        super().__init__("facade.png", tile=BOARD.TILE_W)

    def draw(self, c, res, t):
        tile_rect(c, tex(res, "facade", 2560), res.view, BOARD.TILE_W)


class Band(Item):
    """Keeps a band of the frame clean: the plain facade redrawn over the top (top=True: 0..y) or the bottom (y..1)
    of the frame, with a soft edge `soft` (fractions of the height)."""
    z = 95

    def __init__(self, film, y, soft, top):
        super().__init__(-5.0, None, None, False)
        self.y, self.soft, self.top = y, soft, top

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, H = size.width(), size.height()
        if self.top:
            y1, y2 = H * self.y, H * (self.y + self.soft)
            band, g0, g1 = skia.Rect.MakeLTRB(0, 0, W, y2), (0, y1), (0, y2)
            cols = [skia.Color(0, 0, 0, 255), skia.Color(0, 0, 0, 0)]
        else:
            y1, y2 = H * (self.y - self.soft), H * self.y
            band, g0, g1 = skia.Rect.MakeLTRB(0, y1, W, H), (0, y1), (0, y2)
            cols = [skia.Color(0, 0, 0, 0), skia.Color(0, 0, 0, 255)]
        m = c.getTotalMatrix()
        c.save(); c.resetMatrix()
        c.saveLayer(band, None)
        c.setMatrix(m)
        tile_rect(c, tex(res, "facade", 2560), res.view, BOARD.TILE_W)
        c.resetMatrix()
        g = skia.GradientShader.MakeLinear([skia.Point(*g0), skia.Point(*g1)], cols)
        mp = skia.Paint(); mp.setShader(g); mp.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(band, mp)
        c.restore(); c.restore()


class Disclaimer(Item):
    """The sources / not advice line, fixed to the frame just above the caption band, all film long."""
    z = 97

    def __init__(self, text, frac_y=0.687, size_frac=0.0165):
        super().__init__(-5.0, None, None, False)
        self.text, self.fy, self.fs = text, frac_y, size_frac

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, H = size.width(), size.height()
        c.save(); c.resetMatrix()
        fs = min(H * self.fs, fit(res, self.text, 0.76 * W, "lab", 0.04))
        x, y = 0.46 * W, H * self.fy
        dtext(c, res, self.text, x, y, fs, "lab", paint((0, 0, 0), 0.8, blur=fs * 0.25), 0.04, "center")
        dtext(c, res, self.text, x, y, fs, "lab", paint((206, 214, 228), 0.9), 0.04, "center")
        c.restore()


# ------------------------------------------------------------------ lit windows
class Lights(It):
    """Office lights behind window panes. cells: dicts with i, j (bay, floor), t (switched on), rgb, and optionally
    off (switched off), frac (share of the pane lit, from the left: blinds drawn on the rest), dim (level 0..1),
    flick (False: snaps on). Each pane gets its own office interior (lit.png), tinted by rgb, and spills a little
    light onto its frame."""
    z = 40

    def __init__(self, cells, t_in=None, t_out=None, sound="click", gain=0.1, spill=0.13, z=None, sfx=True, halo=0.32,
                 halo_r=70.0):
        self.cells = cells
        t0 = min(c["t"] for c in cells)
        super().__init__(t0 - 0.05 if t_in is None else t_in, t_out, z, sfx)
        xs = [c["i"] for c in cells]; ys = [c["j"] for c in cells]
        self.rect = skia.Rect.MakeLTRB(min(xs) * BW - 200, min(ys) * FLH - 200, (max(xs) + 1) * BW + 200, (max(ys) + 1) * FLH + 200)
        self.sound, self.gain, self.spill, self.halo, self.halo_r = sound, gain, spill, halo, halo_r
        self._paints = {}

    def cues(self):
        if not self.sound:
            return []
        ts = sorted(c["t"] for c in self.cells if c["t"] > 0 and not c.get("silent"))
        out, last = [], -9.0
        for tt in ts:
            if tt - last > 0.16:
                out.append((self.sound, tt, self.gain, {}))
                last = tt
        return out

    def bounds(self, res):
        return self.rect

    def level(self, c, t):
        if t < c["t"]:
            return 0.0
        lv = flick_level(t - c["t"]) if c.get("flick", True) else 1.0
        off = c.get("off")
        if off is not None and t >= off:
            lv *= max(0.0, 1 - (t - off) / 0.09)
        return lv * c.get("dim", 1.0)

    def _paint(self, rgb, a):
        key = (rgb, int(a * 40))
        p = self._paints.get(key)
        if p is None:
            a = key[1] / 40
            p = skia.Paint(AntiAlias=True)
            p.setColorFilter(skia.ColorFilters.Matrix([rgb[0] / 255 * 1.12, 0, 0, 0, 0.05, 0, rgb[1] / 255 * 1.12, 0, 0, 0.04,
                                                        0, 0, rgb[2] / 255 * 1.12, 0, 0.03, 0, 0, 0, a, 0]))
            self._paints[key] = p
        return p

    def draw(self, c, res, t):
        fa = self.fade(t)
        if fa <= 0:
            return
        img = tex(res, "lit", 1168)
        sw = img.width() / BOARD.N_LIT
        sh = img.height()
        view = res.view
        lit = []
        for cell in self.cells:
            lv = self.level(cell, t) * fa
            if lv <= 0.01:
                continue
            i, j = cell["i"], cell["j"]
            x = i * BW
            y = j * FLH
            if x > view.right() or x + BW < view.left() or y > view.bottom() or y + FLH < view.top():
                continue
            lit.append((cell, lv, i, j, x, y))
        if not lit:
            return
        # a soft glow on the glass around the lit panes (one blurred layer for the whole item)
        k = max(1e-3, res.screen_scale)
        if self.halo > 0 and self.halo_r * k > 1.5:
            sig = self.halo_r * k
            gp = skia.Paint(ImageFilter=skia.ImageFilters.Blur(sig, sig))
            gp.setAlphaf(self.halo)
            m = c.getTotalMatrix()
            xs = [cl[4] for cl in lit]; ys = [cl[5] for cl in lit]
            dev = m.mapRect(skia.Rect.MakeLTRB(min(xs), min(ys), max(xs) + BW, max(ys) + FLH))
            dev.outset(3 * sig, 3 * sig)
            sz = c.getBaseLayerSize()
            if not dev.intersect(skia.Rect.MakeWH(sz.width(), sz.height())):
                dev = skia.Rect.MakeWH(1, 1)
            c.save(); c.resetMatrix()
            c.saveLayer(dev, gp)
            c.setMatrix(m)
            for cell, lv, i, j, x, y in lit:
                fr = cell.get("frac", 1.0)
                c.drawRect(skia.Rect.MakeXYWH(x, y, BW * fr, FLH - SP), paint(cell["rgb"], lv))
            c.restore(); c.restore()
        # light on the frame around each lit pane (mullions, transom, spandrel catch it)
        for cell, lv, i, j, x, y in lit:
            fr = cell.get("frac", 1.0)
            c.drawRect(skia.Rect.MakeXYWH(x - 10, y - 8, BW * fr + 20, FLH + 8), paint(cell["rgb"], self.spill * lv))
        for cell, lv, i, j, x, y in lit:
            fr = cell.get("frac", 1.0)
            vx0, vy0, vx1, vy1 = BOARD.vision(i, j)
            v = (i * 7 + j * 13) % BOARD.N_LIT
            src = skia.Rect.MakeXYWH(v * sw, 0, sw * fr, sh)
            dst = skia.Rect.MakeLTRB(vx0, vy0, vx0 + (vx1 - vx0) * fr, vy1)
            c.drawImageRect(img, src, dst, SAMPLING, self._paint(cell["rgb"], lv))


def cells_row(i0, j, n, t0, rgb, dt=0.0, frac_last=True, **kw):
    """A row of n (may be fractional) lit windows from bay i0 on floor j, switched on left to right dt apart."""
    out = []
    full = int(math.floor(n + 1e-9))
    for k in range(full):
        out.append(dict(i=i0 + k, j=j, t=t0 + dt * k, rgb=rgb, **kw))
    rest = n - full
    if rest > 0.02 and frac_last:
        out.append(dict(i=i0 + full, j=j, t=t0 + dt * full, rgb=rgb, frac=rest, **kw))
    return out


# ------------------------------------------------------------------ projected type
class Proj(It):
    """Type projected onto the curtain wall: it flicks on with the projector (a figure shows as faint question marks
    from q_from until t_in), glows a little and is broken by the mullions and spandrel bands. y is the baseline."""
    z = 60

    def __init__(self, text, x, y, size, t_in=-5.0, rgb=CREAM, font="head", align="left", track=0.02, max_w=None,
                 t_out=None, q_from=None, sound="auto", gain=0.08, alpha=1.0, glow=0.32, cut=0.42, z=None,
                 waver=None):
        super().__init__(t_in if q_from is None else q_from, t_out, z, True)
        self.text, self.x, self.y, self.size, self.rgb, self.font, self.align = text, x, y, size, rgb, font, align
        self.track, self.max_w, self.q_from, self.alpha, self.glow, self.cut = track, max_w, q_from, alpha, glow, cut
        self.t_land = t_in
        self.sound = ("shimmer" if gain >= 0.12 else None) if sound == "auto" else sound
        self.gain = gain
        self.waver = waver                     # (t0, t1): the projection wavers (an unsteady light)

    def cues(self):
        if self.t_land > 0 and self.sound:
            return [(self.sound, self.t_land, self.gain, {})]
        return []

    def _size(self, res):
        if self.max_w:
            return min(self.size, self.max_w / max(1e-6, tw(res, self.text, 1000, self.font, self.track)) * 1000)
        return self.size

    def width(self, res):
        return tw(res, self.text, self._size(res), self.font, self.track)

    def left(self, res):
        w = self.width(res)
        return self.x - w / 2 if self.align == "center" else self.x - w if self.align == "right" else self.x

    def right(self, res):
        return self.left(res) + self.width(res)

    def cap(self, res):
        return cap_h(res, self.font, self._size(res))

    def top(self, res):
        return self.y - self.cap(res)

    def bounds(self, res):
        s = self._size(res)
        x0 = self.left(res)
        return skia.Rect.MakeLTRB(x0 - 300, self.y - s * 1.3 - 300, x0 + self.width(res) + 300, self.y + s * 0.4 + 300)

    def draw(self, c, res, t):
        a = self.alpha * self.fade(t)
        if a <= 0:
            return
        text, size, f, tr = self.text, self._size(res), self.font, self.track
        placeholder = self.q_from is not None and t < self.t_land
        if placeholder:
            text = qmarks(text)
            a *= 0.3 * (ramp(t, self.q_from, 0.25) if self.q_from > 0 else 1.0)
        elif self.t_land > 0:
            a *= flick_level(t - self.t_land, (0.6, 0.15, 0.9, 0.5, 1.0), 0.03)
        if self.waver and self.waver[0] <= t < self.waver[1]:
            u = t - self.waver[0]
            a *= 0.55 + 0.45 * (0.5 + 0.5 * math.cos(u * 23.0)) * (0.6 + 0.4 * math.sin(u * 7.3))
        if a <= 0.01:
            return
        w = tw(res, text, size, f, tr)
        x0 = self.x - w / 2 if self.align == "center" else self.x - w if self.align == "right" else self.x
        ch = cap_h(res, f, size)
        box = skia.Rect.MakeLTRB(x0 - size * 0.4, self.y - ch * 1.4 - size * 0.3, x0 + w + size * 0.4, self.y + size * 0.4)
        c.saveLayer(box, None)
        if self.glow > 0 and not placeholder:
            dtext(c, res, text, x0, self.y, size, f, paint(self.rgb, self.glow * a, blur=size * 0.07), tr)
        dtext(c, res, text, x0, self.y, size, f, paint(self.rgb, 0.97 * a), tr)
        grid_cut(c, box, self.cut * 0.75, self.cut)
        c.restore()


class ProjLine(It):
    """A projected line (a path of points) that draws on from the first point over dur; arrow=True adds a head."""
    z = 58

    def __init__(self, pts, t_in, dur=0.35, rgb=CREAM, width=26.0, arrow=False, head=110.0, t_out=None, dash=None,
                 alpha=0.95, sound=None):
        super().__init__(t_in, t_out, None, True)
        self.pts, self.dur, self.rgb, self.width, self.arrow, self.head, self.dash, self.alpha = pts, dur, rgb, width, arrow, head, dash, alpha
        self.sound = sound
        xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
        self.rect = skia.Rect.MakeLTRB(min(xs) - 300, min(ys) - 300, max(xs) + 300, max(ys) + 300)

    def cues(self):
        return [(self.sound, self.t_in, 0.12, {})] if self.sound and self.t_in > 0 else []

    def bounds(self, res):
        return self.rect

    def draw(self, c, res, t):
        u = 1.0 if self.t_in <= 0 else ease_out_cubic(ramp(t, self.t_in, self.dur))
        a = self.fade(t) * self.alpha
        if u <= 0 or a <= 0:
            return
        path = skia.Path()
        path.moveTo(*self.pts[0])
        for p in self.pts[1:]:
            path.lineTo(*p)
        meas = skia.PathMeasure(path, False)
        L = meas.getLength()
        seg = skia.Path()
        meas.getSegment(0, L * u, seg, True)
        c.saveLayer(self.rect, None)
        p = paint(self.rgb, a, stroke=self.width)
        p.setStrokeCap(skia.Paint.kRound_Cap)
        if self.dash:
            p.setPathEffect(skia.DashPathEffect.Make(list(self.dash), 0))
        c.drawPath(seg, paint(self.rgb, 0.3 * a, stroke=self.width * 2.2, blur=self.width))
        c.drawPath(seg, p)
        if self.arrow and u > 0.98:
            pos, tan = meas.getPosTan(L)
            ang = math.atan2(tan.y(), tan.x())
            hp = skia.Path()
            hx, hy = pos.x(), pos.y()
            hp.moveTo(hx + math.cos(ang) * self.head * 0.4, hy + math.sin(ang) * self.head * 0.4)
            hp.lineTo(hx + math.cos(ang + 2.5) * self.head, hy + math.sin(ang + 2.5) * self.head)
            hp.lineTo(hx + math.cos(ang - 2.5) * self.head, hy + math.sin(ang - 2.5) * self.head)
            hp.close()
            c.drawPath(hp, paint(self.rgb, a))
        grid_cut(c, self.rect, 0.3, 0.35)
        c.restore()


# ------------------------------------------------------------------ photos shown across blocks of windows
class PhotoBlock(It):
    """A photo shown across a block of windows (bays i0 .. i0+ni-1, floors j0 .. j0+nj-1): it comes on floor by
    floor from the top (each floor with a flicker) and the facade's frame runs through it."""
    z = 45

    def __init__(self, key, i0, j0, ni, nj, t_in, focus=(0.5, 0.5), t_out=None, sweep=0.45, sound="auto", bright=1.08,
                 meta=None):
        super().__init__(t_in, t_out, None, True)
        self.key, self.i0, self.j0, self.ni, self.nj, self.sweep, self.bright = key, i0, j0, ni, nj, sweep, bright
        iw, ih = meta[key]["w"], meta[key]["h"]                     # crop the photo to the block's aspect at focus
        ba = ni * BW / (nj * FLH)
        if iw / ih > ba:
            cw_ = ih * ba / iw
            l = min(1 - cw_, max(0.0, focus[0] - cw_ / 2))
            self.crop = (l, 0.0, l + cw_, 1.0)
        else:
            chh = iw / ba / ih
            tp = min(1 - chh, max(0.0, focus[1] - chh / 2))
            self.crop = (0.0, tp, 1.0, tp + chh)
        self.rect = skia.Rect.MakeLTRB(i0 * BW, j0 * FLH, (i0 + ni) * BW, (j0 + nj) * FLH)
        self.sound = "ticks" if sound == "auto" else sound
        self._p = None

    def cues(self):
        return [(self.sound, self.t_in, 0.14, {})] if self.sound and self.t_in > 0 else []

    def bounds(self, res):
        r = skia.Rect(self.rect.left(), self.rect.top(), self.rect.right(), self.rect.bottom())
        r.outset(200, 200)
        return r

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        img = res.image(self.key)
        W_, H_ = img.width(), img.height()
        l, tp, r, b = self.crop
        src = skia.Rect.MakeLTRB(l * W_, tp * H_, r * W_, b * H_)
        if self._p is None:
            k = self.bright
            self._p = skia.Paint(AntiAlias=True)
            self._p.setColorFilter(skia.ColorFilters.Matrix([k, 0, 0, 0, 0.01, 0, k, 0, 0, 0.01, 0, 0, k, 0, 0.015, 0, 0, 0, 1, 0]))
        c.saveLayer(self.rect, None)
        for rr in range(self.nj):
            ts = self.t_in + self.sweep * rr / max(1, self.nj - 1) if self.t_in > 0 else -5.0
            lv = flick_level(t - ts) * a if self.t_in > 0 else a
            if lv <= 0.01:
                continue
            row = skia.Rect.MakeLTRB(self.rect.left(), (self.j0 + rr) * FLH, self.rect.right(), (self.j0 + rr + 1) * FLH)
            c.save(); c.clipRect(row)
            self._p.setAlphaf(lv)
            c.drawImageRect(img, src, self.rect, SAMPLING, self._p)
            c.restore()
        grid_cut(c, self.rect, 0.5, 0.58)
        c.restore()


# ------------------------------------------------------------------ the IPO banner
class Banner(It):
    """A red vinyl banner on a steel pole fixed to the facade. It unrolls down from the pole at t_in and is rolled
    back up at t_pull, then the pole is hauled up out of sight. lines: (text, size, y from the banner top, font, rgb)."""
    z = 64

    def __init__(self, x, y_top, w, length, t_in, t_pull, lines, rgb=(176, 24, 30)):
        super().__init__(t_in - 0.05, None, None, True)
        self.x, self.y_top, self.w, self.length, self.t_pull, self.lines, self.rgb = x, y_top, w, length, t_pull, lines, rgb

    def cues(self):
        return [("slide", self.t_in, 0.22, {}), ("drop", self.t_in + 0.5, 0.12, {}),
                ("slide", self.t_pull, 0.4, {}), ("whoosh", self.t_pull + 0.42, 0.3, {})]

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w, self.y_top - 3500, self.x + self.w, self.y_top + self.length + 600)

    def _len(self, t):
        if t < self.t_in:
            return 0.0
        u = ramp(t, self.t_in, 0.6)
        L = self.length * min(1.04, 1 - (1 - u) ** 3 * 1.0 + 0.06 * math.sin(math.pi * u) * (u > 0.7))
        if t >= self.t_pull:
            L *= 1 - ease_in_out(ramp(t, self.t_pull, 0.42))
        return max(0.0, L)

    def draw(self, c, res, t):
        lift = 0.0
        if t >= self.t_pull + 0.42:
            lift = ease_in_out(ramp(t, self.t_pull + 0.42, 0.45))
            if lift >= 1:
                return
        a = 1 - lift
        L = self._len(t)
        x0, x1 = self.x - self.w / 2, self.x + self.w / 2
        yp = self.y_top - 3200 * lift
        c.save()
        # the banner
        if L > 2:
            r = skia.Rect.MakeLTRB(x0, yp, x1, yp + L)
            c.drawRect(skia.Rect.MakeLTRB(x0 + 40, yp + 40, x1 + 60, yp + L + 60), paint((0, 0, 0), 0.45 * a, blur=50))
            c.saveLayer(r, None)
            c.drawRect(r, paint(self.rgb, a))
            # fabric: soft vertical sag shading and the vinyl weave
            c.drawRect(r, lin(x0, 0, x1, 0, [(0, 0, 0, 60), (255, 255, 255, 18), (0, 0, 0, 0), (255, 255, 255, 14), (0, 0, 0, 70)],
                              [0.0, 0.25, 0.5, 0.75, 1.0]))
            vp = skia.Paint(); vp.setAlphaf(0.5 * a)
            vp.setColorFilter(skia.ColorFilters.Matrix([0, 0, 0, 0, 0] * 3 + [0, 0, 0, 1, 0]))
            tile_rect(c, tex(res, "vinyl", 512), r, 700.0, x0, self.y_top, p=vp)
            for text, size, ty, font, rgb in self.lines:
                if ty + size * 0.2 < L:
                    dtext(c, res, text, self.x, yp + ty, size, font, paint(rgb, 0.97 * a), 0.02, "center")
            # hem and grommets
            c.drawRect(skia.Rect.MakeLTRB(x0, yp, x1, yp + 70), paint((0, 0, 0), 0.25 * a))
            for gx in np.linspace(x0 + 120, x1 - 120, 6):
                c.drawCircle(gx, yp + 36, 20, paint((210, 210, 214), a))
                c.drawCircle(gx, yp + 36, 11, paint((40, 10, 12), a))
            c.restore()
            # the roll at the bottom edge while it is rolled up
            if self.t_pull <= t:
                d = 90 + 120 * ramp(t, self.t_pull, 0.42)
                rr = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0 - 10, yp + L - d / 2, x1 + 10, yp + L + d / 2), d / 2, d / 2)
                c.drawRRect(rr, lin(0, yp + L - d / 2, 0, yp + L + d / 2, [(120, 14, 20), (210, 60, 64), (90, 8, 14)]))
            else:
                c.drawRect(skia.Rect.MakeLTRB(x0 - 20, yp + L - 30, x1 + 20, yp + L + 30), lin(0, yp + L - 30, 0, yp + L + 30,
                           [(200, 204, 210), (120, 124, 132), (70, 74, 80)]))
        # the pole and its two brackets
        c.drawRect(skia.Rect.MakeLTRB(x0 - 160, yp - 40, x1 + 160, yp + 40), lin(0, yp - 40, 0, yp + 40,
                   [(220, 224, 230, int(255 * a)), (140, 146, 156, int(255 * a)), (70, 74, 82, int(255 * a))]))
        for bx in (x0 + 60, x1 - 60):
            c.drawRect(skia.Rect.MakeLTRB(bx - 22, yp - 150, bx + 22, yp - 20), paint((110, 116, 126), a))
        for bx in (x0 - 160, x1 + 160):
            c.drawCircle(bx, yp, 52, paint((180, 184, 192), a))
        c.restore()


# ------------------------------------------------------------------ the film
def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    BOARD.make()
    look = dict(board="facade.png", bg=BG, grade=(0.99, 1.0, 1.03), grain=0.018, glow=0.34, vignette=0.6, curve=0.16,
                dim=DIM)
    film = Film(dur, fps=30, look=look)
    fb = FacadeBoard()
    film.items[film.items.index(film.board)] = fb
    film.board = fb
    kit.use_look("night")
    film.fade_in, film.fade_out = 0.0, 0.0                         # the last frame IS the first frame
    film.room_tone = [[0, dur]]
    add = film.add
    res = doc.res()
    film._frames = []
    geo = {}
    mark = []                       # (cluster, index of its first item in film.items)

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.3, zmax=1.0, radius=None, anchor="auto"):
        """Camera key that frames the world box x0..x1, y0..y1 between LEFT_F..RIGHT_F and TOP_F..BOT_F of the frame
        (zoom capped at zmax, times k: k > 1 pushes in on the box's centre)."""
        zw, zh = (RIGHT_F - LEFT_F) * FW / (x1 - x0), (BOT_F - TOP_F) * FH / (y1 - y0)
        z = min(zmax, zw, zh) * k
        film._frames.append((round(t, 2), round(zw, 3), round(zh, 3)))
        cx = (x0 + x1) / 2 + (0.5 - (LEFT_F + RIGHT_F) / 2) * FW / z
        cy = (y0 + y1) / 2 + (0.5 - (TOP_F + BOT_F) / 2) * FH / z
        if anchor == "top" or (anchor == "auto" and zh > zw * 1.06 and z < zh):
            cy = y0 + (0.5 - TOP_F) * FH / z
        film.cam(t, cx, cy, z, rot)
        lx, ly = light or ((x0 + x1) / 2, (y0 + y1) / 2)
        film.focus(t, lx, ly, radius or 0.55 * FH / z, strength)
        return z

    def ch(font, size):
        return cap_h(res, font, size)

    def proj(text, x, y, size, t=-5.0, **k):
        return add(Proj(text, x, y, size, t, **k))

    def note(text, x, y, size, t=-5.0, **k):
        k.setdefault("rgb", MUTE_P)
        k.setdefault("track", 0.05)
        k.setdefault("sound", None)
        k.setdefault("glow", 0.18)
        k.setdefault("cut", 0.3)
        return add(Proj(text, x, y, size, t, font="lab", **k))

    def row_y(j):
        return j * FLH

    def snap_j(y):
        return int(math.ceil(y / FLH))

    # ============================================================ LEFT COLUMN
    mark.append(("A", len(film.items)))
    # ------------------------------------------------ A  HOOK (frame 0): line 1, and the loop
    t1_bank, t1_why = W(1, "Bankrupt") - 0.05, W(1, "Why") - 0.05
    A0 = 0.0
    s_ww = fit(res, "WEWORK", CW * 0.62, "head", 0.06, cap=640)
    y_ww = A0 + 160 + ch("head", s_ww)
    proj("WEWORK", XL, y_ww, s_ww, align="center", track=0.06, rgb=CREAM)
    jA = snap_j(y_ww + 170)                                         # the $47B: 7 floors of lit windows
    gw = glyph_width(F.VAL_TXT)
    assert gw <= IL1 - IL0, gw
    iA = IL0 + (IL1 - IL0 - gw) // 2
    cellsA = [dict(i=i, j=j, t=-5.0, rgb=GOLD, glyph=k) for i, j, k in glyph_cells(F.VAL_TXT, iA, jA)]
    # on "Bankrupt" the gold windows stutter (a few go dark for a moment, then come back)
    for cA in cellsA:                                                # a brown-out: every window dips together
        cA["blink"] = ((t1_bank, 0.07), (t1_bank + 0.15, 0.1))
    lightsA = add(StutterLights(cellsA, sound=None))
    yA_num_bot = (jA + 7) * FLH
    s_val = fit(res, f"VALUED · {F.VAL_DATE_TXT}", CW * 0.86, "head", 0.04, cap=430)
    y_val = yA_num_bot + 150 + ch("head", s_val)
    proj(f"VALUED · {F.VAL_DATE_TXT}", XL, y_val, s_val, align="center", track=0.04, rgb=GOLD_P)
    y_ar0, y_ar1 = y_val + 170, y_val + 640
    add(ProjLine([(XL, y_ar0), (XL, y_ar1)], -5.0, rgb=RED_P, width=30, arrow=True, head=130))
    s_bk = fit(res, "BANKRUPT", CW * 0.8, "headb", 0.03, cap=900)
    y_bk = y_ar1 + 110 + ch("headb", s_bk)
    bkA = proj("BANKRUPT", XL, y_bk, s_bk, align="center", font="headb", track=0.03, rgb=RED_P, glow=0.4)
    bkA.waver = None
    s_nov = fit(res, F.CH11_MON_TXT, CW * 0.5, "head", 0.06, cap=420)
    y_nov = y_bk + 140 + ch("head", s_nov)
    proj(F.CH11_MON_TXT, XL, y_nov, s_nov, align="center", track=0.06, rgb=RED_P)
    A1 = y_nov + 80
    boxA = (LX0 - 120, A0 - 40, LX1 + 120, A1 + 60)
    geo["A"] = (A0, A1)

    def a_key(t, k=1.0, rot=-0.3, strength=0.22):
        return frame(t, *boxA, rot=rot, k=k, strength=strength, light=(XL, (A0 + A1) / 2 + 200))

    zA = a_key(0.0)
    a_key(t1_bank + 0.15, k=1.02, rot=-0.2)
    a_key(t1_why + 0.1, k=1.05, rot=-0.1, strength=0.24)
    a_key(E(1) + 0.1, k=1.06, rot=-0.06, strength=0.24)

    # B starts below what A's frame shows down to the caption band (65.5 %): the loop's last frame = frame 0
    zA_ = min(1.0, (RIGHT_F - LEFT_F) * FW / (boxA[2] - boxA[0]), (BOT_F - TOP_F) * FH / (boxA[3] - boxA[1]))
    a_bottom = (boxA[1] + boxA[3]) / 2 + (0.5 - (TOP_F + BOT_F) / 2) * FH / zA_ + (0.66 - 0.5) * FH / zA_

    mark.append(("B", len(film.items)))
    # ------------------------------------------------ B  SOFTBANK ROUND (line 2): the sign photo
    t2 = L(2)
    t_soft2, t_round2 = W(2, "SoftBank") - 0.05, W(2, "round") - 0.05
    B0 = a_bottom + 200
    s_bh = fit(res, "SOFTBANK ROUND", CW * 0.9, "head", 0.03, cap=560)
    y_bh = B0 + 120 + ch("head", s_bh)
    proj("SOFTBANK ROUND", XL, y_bh, s_bh, t_soft2, align="center", track=0.03, rgb=GOLD_P)
    s_bd = fit(res, F.VAL_DATE_TXT, CW * 0.5, "head", 0.06, cap=330)
    y_bd = y_bh + 130 + ch("head", s_bd)
    proj(F.VAL_DATE_TXT, XL, y_bd, s_bd, t_soft2 + 0.15, align="center", track=0.06, rgb=CREAM, sound=None)
    jB = snap_j(y_bd + 160)
    niB, njB = 21, 9
    iB = IL0 + 1
    phB = add(PhotoBlock("P01", iB, jB, niB, njB, t2 - 0.1, focus=(0.5, 0.42), meta=doc.meta))
    s_np = fit(res, "NOT A STOCK MARKET VALUE", CW * 0.84, "lab", 0.05, cap=270)
    y_np1 = (jB + njB) * FLH + 150 + ch("lab", s_np)
    note("A PRIVATE PRICE,", XL, y_np1, s_np, t_round2 + 0.1, align="center", rgb=CREAM)
    y_np2 = y_np1 + 0.42 * s_np + ch("lab", s_np)
    note("NOT A STOCK MARKET VALUE", XL, y_np2, s_np, t_round2 + 0.25, align="center", rgb=CREAM)
    B1 = y_np2 + 80
    geo["B"] = (B0, B1)
    boxB = (LX0 - 120, B0 - 40, LX1 + 120, B1 + 60)

    mark.append(("C", len(film.items)))
    # ------------------------------------------------ C  LEASES (line 3) / MEMBERS (line 4)
    t3, t4 = L(3), L(4)
    t_sig3, t_fif3, t_yrs3 = W(3, "signed") - 0.05, W(3, "fifteen") - 0.05, W(3, "years") - 0.05
    t_mem4, t_sho4 = W(4, "Members") - 0.05, W(4, "shorter") - 0.05
    C0 = B1 + 700
    s_ch = fit(res, "OFFICE LEASES", CW * 0.9, "head", 0.03, cap=560)
    y_ch = C0 + 120 + ch("head", s_ch)
    proj("OFFICE LEASES", XL, y_ch, s_ch, t3 - 0.15, align="center", track=0.03, rgb=AMBER_P)
    jC = snap_j(y_ch + 160)
    niC, njC = 21, 7
    iC = IL0 + 1
    add(PhotoBlock("P02", iC, jC, niC, njC, t3 - 0.05, focus=(0.5, 0.5), meta=doc.meta))
    # the lease: one floor of 15 windows, one a year, lit one by one
    jLe = jC + njC + 1
    iLe = IL0 + (IL1 - IL0 - F.US_LEASE_YEARS) // 2
    span3 = max(0.6, (t_yrs3 + 0.25) - t_sig3)
    cellsLe = [dict(i=iLe + k, j=jLe, t=t_sig3 + span3 * k / (F.US_LEASE_YEARS - 1), rgb=AMBER, silent=k % 3 != 0)
               for k in range(F.US_LEASE_YEARS)]
    leaseL = add(Lights(cellsLe, sound="click", gain=0.08))
    s_yr = 190
    y_yr = (jLe + 1) * FLH + 40 + ch("lab", s_yr)
    note("YEAR 1", iLe * BW + BW / 2, y_yr, s_yr, t_sig3 + 0.05, align="center", rgb=AMBER_P)
    note(f"YEAR {F.US_LEASE_YEARS}", (iLe + F.US_LEASE_YEARS - 1) * BW + BW / 2, y_yr, s_yr, t_yrs3 + 0.2, align="center", rgb=AMBER_P)
    s_ly = fit(res, f"{F.YEARS_TXT} · U.S. AVERAGE", CW * 0.86, "head", 0.04, cap=380)
    y_ly = y_yr + 150 + ch("head", s_ly)
    proj(f"{F.YEARS_TXT} · U.S. AVERAGE", XL, y_ly, s_ly, t_fif3, align="center", track=0.04, rgb=CREAM)
    # members: rows of cool windows that blink on and off (short deals)
    s_mh = fit(res, "MEMBERS", CW * 0.6, "head", 0.04, cap=560)
    y_mh = y_ly + 330 + ch("head", s_mh)
    proj("MEMBERS", XL, y_mh, s_mh, t_mem4, align="center", track=0.04, rgb=COOL_P)
    jP3 = snap_j(y_mh + 140)
    niP3, njP3 = 21, 7
    add(PhotoBlock("P03", IL0 + 1, jP3, niP3, njP3, t_mem4 - 0.05, focus=(0.5, 0.55), meta=doc.meta, sweep=0.35))
    jMe = jP3 + njP3 + 1
    nMe = 3
    rngm = np.random.default_rng(4)
    cellsMe = []
    for r in range(nMe):
        for k in range(IL1 - IL0 - 2):
            tt = t_mem4 + 0.3 + rngm.uniform(0.0, 0.9)
            while tt < dur:
                on = rngm.uniform(0.25, 0.7)
                cellsMe.append(dict(i=IL0 + 1 + k, j=jMe + r, t=tt, off=tt + on, rgb=COOL, silent=True,
                                    dim=rngm.uniform(0.75, 1.0)))
                tt += on + rngm.uniform(0.35, 1.2)
    membersL = add(Lights(cellsMe, sound=None, spill=0.08))
    s_sd = fit(res, "SHORTER DEALS", CW * 0.7, "head", 0.04, cap=430)
    y_sd = (jMe + nMe) * FLH + 150 + ch("head", s_sd)
    proj("SHORTER DEALS", XL, y_sd, s_sd, t_sho4, align="center", track=0.04, rgb=COOL_P)
    C1 = y_sd + 80
    geo["C"] = (C0, C1)
    boxC3 = (LX0 - 120, C0 - 40, LX1 + 120, y_ly + 80)
    boxC4 = (LX0 - 120, y_ly - 700, LX1 + 120, C1 + 60)

    mark.append(("D", len(film.items)))
    # ------------------------------------------------ D  2018 (lines 5, 6): revenue vs net loss, $100M a window
    t5, t6 = L(5), L(6)
    t_tw5, t_one5 = W(5, "twenty") - 0.05, W(5, "one") - 0.05
    t_lost6, t_one6 = W(6, "lost") - 0.05, W(6, "one") - 0.05
    D0 = C1 + 700
    s_dh = fit(res, "2018", CW * 0.4, "headb", 0.03, cap=760)
    y_dh = D0 + 120 + ch("headb", s_dh)
    proj("2018", XL, y_dh, s_dh, t_tw5, align="center", font="headb", track=0.03, rgb=CREAM)
    s_lab = 300
    s_fig = 640
    # revenue
    y_rl = y_dh + 330 + ch("head", s_fig)
    proj("REVENUE", LX0 + 30, y_rl, s_lab, t5 + 0.1, rgb=WARM, font="head", track=0.05, sound=None)
    proj(F.REV_TXT, LX1 - 30, y_rl, s_fig, t_one5, align="right", rgb=WARM, q_from=t5 + 0.1, gain=0.12)
    jRv = snap_j(y_rl + 90)
    iRow = IL0
    cellsRv = cells_row(iRow, jRv, F.REV_WINDOWS, t5 + 0.15, WARM, dt=max(0.02, (t_one5 + 0.1 - t5 - 0.15) / F.REV_WINDOWS))
    for cc in cellsRv:
        cc["silent"] = True
    revL = add(Lights(cellsRv, sound=None))
    # net loss
    y_ll = (jRv + 1) * FLH + 300 + ch("head", s_fig)
    proj("NET LOSS", LX0 + 30, y_ll, s_lab, t6, rgb=RED_P, font="head", track=0.05, sound=None)
    proj(F.LOSS_TXT, LX1 - 30, y_ll, s_fig, t_one6, align="right", rgb=RED_P, q_from=t6, gain=0.12)
    jLs = snap_j(y_ll + 90)
    cellsLs = cells_row(iRow, jLs, F.LOSS_WINDOWS, t_lost6, RED, dt=max(0.02, (t_one6 + 0.15 - t_lost6) / F.LOSS_WINDOWS))
    for cc in cellsLs:
        cc["silent"] = True
    lossL = add(Lights(cellsLs, sound=None))
    s_dn = fit(res, "ONE WINDOW = $100 MILLION", CW * 0.7, "lab", 0.05, cap=240)
    y_dn = (jLs + 1) * FLH + 150 + ch("lab", s_dn)
    note("ONE WINDOW = $100 MILLION", XL, y_dn, s_dn, t5 + 0.6, align="center", rgb=CREAM)
    s_ds = fit(res, F.S1_TXT, CW * 0.6, "lab", 0.05, cap=210)
    y_ds = y_dn + 0.45 * s_dn + ch("lab", s_ds)
    note(F.S1_TXT, XL, y_ds, s_ds, t_one6 + 0.3, align="center")
    D1 = y_ds + 80
    geo["D"] = (D0, D1)
    boxD = (LX0 - 120, D0 - 40, LX1 + 120, D1 + 60)

    # ============================================================ RIGHT COLUMN
    mark.append(("F", len(film.items)))
    # ------------------------------------------------ F  THE RENT STACK (line 8): 47.2 floors, $1B a floor
    t8 = L(8)
    t_tw8, t_rent8, t_for8, t_too8 = W(8, "twist") - 0.05, W(8, "rent") - 0.05, W(8, "forty") - 0.05, W(8, "too") - 0.05
    s_f2 = fit(res, F.LEASE_TXT, CW * 0.9, "headb", 0.02, cap=1500)
    y_f2 = (jA + 7) * FLH - 30                                     # level with the bottom of the gold $47B
    s_f1 = fit(res, "FUTURE RENT SIGNED", CW * 0.96, "head", 0.03, cap=680)
    y_f1 = y_f2 - ch("headb", s_f2) - 200
    s_f3 = fit(res, "ONE FLOOR = $1 BILLION", CW * 0.9, "lab", 0.05, cap=520)
    y_f3 = y_f2 + 200 + ch("lab", s_f3)
    s_f4 = fit(res, f"AS OF {F.LEASE_DATE_TXT}", CW * 0.9, "lab", 0.05, cap=470)
    y_f4 = y_f3 + 0.35 * s_f3 + ch("lab", s_f4)
    jF0 = snap_j(y_f4 + 180)                                        # the top floor of the stack
    nfl = F.LEASE_FLOORS
    full_fl = int(nfl)
    jF_bot = jF0 + full_fl                                          # floor of the bottom row (the stack's base)
    t_stack0, t_stack1 = t_tw8 + 0.1, t_for8 + 0.05
    cellsF = []
    for f in range(full_fl):                                        # f = 0 is the base
        jf = jF_bot - f
        tt = t_stack0 + (t_stack1 - t_stack0) * f / full_fl
        for k in range(IR1 - IR0):
            cellsF.append(dict(i=IR0 + k, j=jf, t=tt + 0.004 * k, rgb=RED, silent=k != 0 or f % 6 != 0, flick=False))
    part = nfl - full_fl
    for cc in cells_row(IR0, jF_bot - full_fl, part * (IR1 - IR0), t_stack1, RED, dt=0.01):
        cc["silent"] = True
        cc["flick"] = False
        cellsF.append(cc)
    stackL = add(Lights(cellsF, sound="tick", gain=0.12, spill=0.1))
    proj("FUTURE RENT SIGNED", XR, y_f1, s_f1, t_rent8 - 0.05, align="center", track=0.03, rgb=CREAM)
    proj(F.LEASE_TXT, XR, y_f2, s_f2, t_for8, align="center", font="headb", rgb=RED_P, q_from=t_rent8, glow=0.45, gain=0.14)
    note("ONE FLOOR = $1 BILLION", XR, y_f3, s_f3, t_for8 + 0.3, align="center", rgb=CREAM)
    note(f"AS OF {F.LEASE_DATE_TXT}", XR, y_f4, s_f4, t_for8 + 0.45, align="center")
    # floor counts beside the stack (in the gap between the columns)
    s_fc = 460
    for f in (10, 20, 30, 40):
        yf = (jF_bot - f + 1) * FLH + ch("lab", s_fc) / 2
        note(str(f), RX0 - 90, yf, s_fc, t_stack0 + (t_stack1 - t_stack0) * f / full_fl, align="right", rgb=RED_P, alpha=0.85)
    # the comparison: the gold $47B valuation (A) beside the 47 red floors
    y_eq = (jA + 3.5) * FLH
    eq = add(ProjLine([(LX1 + 120, y_eq), (RX0 + 40, y_eq)], t_for8 + 0.15, dur=0.35, rgb=GOLD_P, width=40, dash=(80, 70), alpha=0.6,
                        t_out=E(8) + 0.25))
    s_eqs = 1100
    proj("≈", (LX1 + RX0) / 2, y_eq + ch("head", s_eqs) * 0.5, s_eqs, t_for8 + 0.4, align="center", rgb=GOLD_P, font="head",
         t_out=E(8) + 0.25)
    F1 = (jF_bot + 1) * FLH
    geo["F"] = (y_f1 - ch("head", s_f1), F1)

    mark.append(("E", len(film.items)))
    # ------------------------------------------------ E  $1.06 LOST (line 7): below the stack
    t7 = L(7)
    t_dol7, t_six7, t_lost7, t_rev7 = W(7, "dollar") - 0.05, W(7, "six") - 0.05, W(7, "lost") - 0.05, W(7, "revenue") - 0.05
    E0 = F1 + 500
    s_el = fit(res, "LOST", CW * 0.4, "headb", 0.04, cap=640)
    y_el = E0 + 120 + ch("headb", s_el)
    jE = snap_j(y_el + 150)
    gwE = glyph_width(F.LPD_TXT)
    assert gwE <= IR1 - IR0, gwE
    iE = IR0 + (IR1 - IR0 - gwE) // 2
    cellsEq = [dict(i=i, j=j, t=t7 - 0.1, off=t_six7 + 0.02, rgb=RED, dim=0.28, silent=True)
               for i, j, k in glyph_cells(F.LPD_TXT, iE, jE, q=True) if F.LPD_TXT[k].isdigit()]
    cellsE = [dict(i=i, j=j, t=(t7 - 0.1 if F.LPD_TXT[k] in "$." else t_six7), rgb=RED, silent=k != 0)
              for i, j, k in glyph_cells(F.LPD_TXT, iE, jE)]
    add(Lights(cellsEq, sound=None))
    lpdL = add(Lights(cellsE, sound="click", gain=0.14))
    proj("LOST", XR, y_el, s_el, t_lost7, align="center", font="headb", track=0.04, rgb=RED_P, glow=0.4)
    s_e1 = fit(res, "FOR EVERY $1.00", CW * 0.7, "head", 0.04, cap=470)
    y_e1 = (jE + 7) * FLH + 170 + ch("head", s_e1)
    proj("FOR EVERY $1.00", XR, y_e1, s_e1, t_dol7 + 0.25, align="center", track=0.04, rgb=CREAM)
    s_e2 = fit(res, "OF REVENUE", CW * 0.5, "head", 0.04, cap=470)
    y_e2 = y_e1 + 0.3 * s_e1 + ch("head", s_e2)
    proj("OF REVENUE", XR, y_e2, s_e2, t_rev7, align="center", track=0.04, rgb=WARM, sound=None)
    E1 = y_e2 + 80
    geo["E"] = (E0, E1)
    boxE = (RX0 - 120, E0 - 40, RX1 + 120, E1 + 60)

    mark.append(("G", len(film.items)))
    # ------------------------------------------------ G  THE IPO BANNER (line 9)
    t9 = L(9)
    t_fil9, t_pul9 = W(9, "filing") - 0.05, W(9, "pulled") - 0.05
    G0 = E1 + 700
    s_gh = fit(res, F.S1_TXT, CW * 0.8, "lab", 0.05, cap=250)
    y_gh = G0 + 100 + ch("lab", s_gh)
    note("IPO FILING · " + F.S1_TXT.split(" · ")[1], XR, y_gh, s_gh, t_fil9, align="center", rgb=CREAM)
    y_pole = y_gh + 400
    ban_w, ban_L = 2100.0, 3300.0
    s_ipo = 1250
    s_bs = 330
    banner = add(Banner(XR, y_pole, ban_w, ban_L, t9 - 0.3, t_pul9,
                        [("IPO", s_ipo, 300 + ch("headb", s_ipo), "headb", (250, 244, 236)),
                         (F.IPO_MON_TXT, s_bs, 300 + ch("headb", s_ipo) + 260 + ch("head", s_bs), "head", (250, 226, 210))]))
    s_pl = fit(res, "PULLED", CW * 0.74, "headb", 0.04, cap=1100)
    y_pl = y_pole + 1000 + ch("headb", s_pl)
    proj("PULLED", XR, y_pl, s_pl, t_pul9 + 0.05, align="center", font="headb", track=0.04, rgb=RED_P, glow=0.45, gain=0.14)
    s_pd = fit(res, F.IPO_DAY_TXT, CW * 0.6, "head", 0.05, cap=420)
    y_pd = y_pl + 200 + ch("head", s_pd)
    proj(F.IPO_DAY_TXT, XR, y_pd, s_pd, t_pul9 + 0.2, align="center", track=0.05, rgb=CREAM, sound=None)
    G1 = max(y_pole + ban_L + 100, y_pd + 80)
    geo["G"] = (G0, G1)
    boxG = (RX0 - 120, G0 - 40, RX1 + 120, G1 + 60)

    mark.append(("H", len(film.items)))
    # ------------------------------------------------ H  74% (line 10): a 10 x 10 block of windows = revenue
    t10 = L(10)
    t_spa10, t_ate10, t_sev10, t_rev10 = W(10, "space") - 0.05, W(10, "ate") - 0.05, W(10, "seventy") - 0.05, W(10, "revenue") - 0.05
    H0 = G1 + 700
    s_hh = fit(res, "PAYING FOR SPACE", CW * 0.96, "head", 0.03, cap=560)
    y_hh = H0 + 120 + ch("head", s_hh)
    proj("PAYING FOR SPACE", XR, y_hh, s_hh, t_spa10, align="center", track=0.03, rgb=CREAM)
    jH = snap_j(y_hh + 200)
    iH = IR0 + 1
    order = [(r, k) for r in range(9, -1, -1) for k in range(10)]       # bottom row first, left to right
    cellsH = []
    span10 = max(0.5, t_sev10 + 0.05 - t_ate10)
    for n, (r, k) in enumerate(order):
        base = dict(i=iH + k, j=jH + r, t=t10 + 0.02 * (9 - r), rgb=WARM, silent=True)
        if n < F.SPACE_LIT:
            base["off"] = t_ate10 + span10 * n / F.SPACE_LIT
            cellsH.append(base)
            cellsH.append(dict(i=iH + k, j=jH + r, t=base["off"], rgb=RED, silent=n % 8 != 0, flick=False))
        else:
            cellsH.append(base)
    blockH = add(Lights(cellsH, sound="tick", gain=0.08))
    xH = (iH + 10) * BW + (RX1 - (iH + 10) * BW) / 2
    s_74 = fit(res, F.SPACE_TXT, RX1 - (iH + 10) * BW - 160, "headb", 0.0, cap=1200)
    y_74 = jH * FLH + 1000 + ch("headb", s_74) * 0.5
    proj(F.SPACE_TXT, xH, y_74, s_74, t_sev10, align="center", font="headb", track=0.0, rgb=RED_P, q_from=t10, glow=0.45, gain=0.14)
    s_or = fit(res, "OF REVENUE", RX1 - (iH + 10) * BW - 200, "head", 0.04, cap=330)
    y_or = y_74 + 140 + ch("head", s_or)
    proj("OF REVENUE", xH, y_or, s_or, t_rev10, align="center", track=0.04, rgb=CREAM, sound=None)
    s_hq = fit(res, "Q2 2023 · ONE WINDOW = 1% OF REVENUE", CW * 0.9, "lab", 0.05, cap=230)
    y_hq = (jH + 10) * FLH + 150 + ch("lab", s_hq)
    note("Q2 2023 · ONE WINDOW = 1% OF REVENUE", XR, y_hq, s_hq, t10 + 0.4, align="center", rgb=CREAM)
    H1 = y_hq + 80
    geo["H"] = (H0, H1)
    boxH = (RX0 - 120, H0 - 40, RX1 + 120, H1 + 60)

    mark.append(("I", len(film.items)))
    # ------------------------------------------------ I  CHAPTER 11 (line 11) and the balance sheet (line 12)
    t11, t12 = L(11), L(12)
    t_nov11, t_fil11, t_cha11 = W(11, "November") - 0.05, W(11, "filed") - 0.05, W(11, "Chapter") - 0.05
    t_eig12, t_ass12, t_fif12 = W(12, "eighteen") - 0.05, W(12, "Assets") - 0.05, W(12, "fifteen") - 0.05
    I0 = H1 + 700
    # a block of lit offices that goes dark, floor by floor from the top, on "filed"
    jIo = snap_j(I0 + 60)
    nIo = 4
    cellsIo = []
    for r in range(nIo):
        for k in range(IR1 - IR0):
            cellsIo.append(dict(i=IR0 + k, j=jIo + r, t=t11 - 0.25 + 0.01 * k, off=t_fil11 + 0.16 * r + 0.006 * k,
                                rgb=WARM, silent=True, flick=False))
    darkI = add(Lights(cellsIo, sound=None))
    for r in range(nIo):
        film.cue("click", t_fil11 + 0.16 * r, 0.2)
    s_c11 = fit(res, "CHAPTER 11", CW * 0.94, "headb", 0.03, cap=1000)
    y_c11 = (jIo + 2) * FLH + ch("headb", s_c11) * 0.5
    proj("CHAPTER 11", XR, y_c11, s_c11, t_cha11, align="center", font="headb", track=0.03, rgb=RED_P, glow=0.5, gain=0.16)
    s_cd = fit(res, f"FILED {F.CH11_DAY_TXT}", CW * 0.6, "head", 0.05, cap=400)
    y_cd = (jIo + nIo) * FLH + 160 + ch("head", s_cd)
    proj(f"FILED {F.CH11_DAY_TXT}", XR, y_cd, s_cd, t_cha11 + 0.35, align="center", track=0.05, rgb=CREAM, sound=None)
    # line 12: liabilities vs assets, $1B a window
    s_lab12 = 280
    s_fig12 = 600
    y_li = y_cd + 420 + ch("head", s_fig12)
    proj("LIABILITIES", RX0 + 30, y_li, s_lab12, t12, rgb=RED_P, font="head", track=0.05, sound=None)
    proj(F.LIAB_TXT, RX1 - 30, y_li, s_fig12, t_eig12, align="right", rgb=RED_P, q_from=t12, gain=0.12)
    jLi = snap_j(y_li + 90)
    cellsLi = cells_row(IR0, jLi, F.LIAB_WINDOWS, t12 + 0.05, RED, dt=max(0.02, (t_eig12 + 0.1 - t12 - 0.05) / F.LIAB_WINDOWS))
    for cc in cellsLi:
        cc["silent"] = True
    liabL = add(Lights(cellsLi, sound=None))
    y_as = (jLi + 1) * FLH + 300 + ch("head", s_fig12)
    proj("ASSETS", RX0 + 30, y_as, s_lab12, t_ass12, rgb=WARM, font="head", track=0.05, sound=None)
    proj(F.ASSET_TXT, RX1 - 30, y_as, s_fig12, t_fif12, align="right", rgb=WARM, q_from=t_ass12, gain=0.12)
    jAs = snap_j(y_as + 90)
    cellsAs = cells_row(IR0, jAs, F.ASSET_WINDOWS, t_ass12 + 0.05, WARM, dt=max(0.02, (t_fif12 + 0.1 - t_ass12 - 0.05) / F.ASSET_WINDOWS))
    for cc in cellsAs:
        cc["silent"] = True
    assL = add(Lights(cellsAs, sound=None))
    # the gap: a bracket under the assets row from its end to the liabilities' end
    xg0, xg1 = IR0 * BW + F.ASSET_WINDOWS * BW, IR0 * BW + F.LIAB_WINDOWS * BW
    yg = (jAs + 1) * FLH + 40
    add(ProjLine([(xg0, yg - 80), (xg0, yg), (xg1, yg), (xg1, yg - 80)], t_fif12 + 0.35, dur=0.3, rgb=GOLD_P, width=24))
    s_gap = 330
    y_gap = yg + 120 + ch("head", s_gap)
    proj(f"GAP {F.GAP_TXT}", (xg0 + xg1) / 2, y_gap, s_gap, t_fif12 + 0.5, align="center", rgb=GOLD_P, track=0.04, sound=None)
    s_in = fit(res, f"ONE WINDOW = $1 BILLION · AS OF {F.BAL_DATE_TXT}", CW * 0.96, "lab", 0.05, cap=220)
    y_in = y_gap + 200 + ch("lab", s_in)
    note(f"ONE WINDOW = $1 BILLION · AS OF {F.BAL_DATE_TXT}", XR, y_in, s_in, t12 + 0.5, align="center", rgb=CREAM)
    I1 = y_in + 80
    geo["I"] = (I0, I1)
    boxI11 = (RX0 - 120, I0 - 40, RX1 + 120, y_cd + 80)
    boxI12 = (RX0 - 120, I0 - 40, RX1 + 120, I1 + 60)

    mark.append(("J", len(film.items)))
    # ------------------------------------------------ J  THE LESSON (lines 13, 14)
    t13, t14 = L(13), L(14)
    t_les13, t_val13, t_opi13 = W(13, "lesson") - 0.05, W(13, "valuation") - 0.05, W(13, "opinion") - 0.05
    t_pro14, t_cas14, t_bil14 = W(14, "Profit") - 0.05, W(14, "cash") - 0.05, W(14, "bills") - 0.05
    J0 = I1 + 700
    s_jh = fit(res, "THE LESSON", CW * 0.6, "head", 0.06, cap=420)
    y_jh = J0 + 120 + ch("head", s_jh)
    proj("THE LESSON", XR, y_jh, s_jh, t_les13, align="center", track=0.06, rgb=CREAM)
    s_v1 = fit(res, "A VALUATION", CW * 0.92, "headb", 0.03, cap=900)
    y_v1 = y_jh + 250 + ch("headb", s_v1)
    proj("A VALUATION", XR, y_v1, s_v1, t_val13, align="center", font="headb", track=0.03, rgb=GOLD_P, glow=0.4,
         waver=(t_opi13 + 0.1, E(13) + 0.6))
    s_v2 = fit(res, "= AN OPINION", CW * 0.8, "head", 0.03, cap=640)
    y_v2 = y_v1 + 200 + ch("head", s_v2)
    proj("= AN OPINION", XR, y_v2, s_v2, t_opi13, align="center", track=0.03, rgb=CREAM)
    s_w1 = fit(res, "WHAT PAYS THE BILLS:", CW * 0.8, "head", 0.04, cap=380)
    y_w1 = y_v2 + 420 + ch("head", s_w1)
    proj("WHAT PAYS THE BILLS:", XR, y_w1, s_w1, t_pro14 - 0.1, align="center", track=0.04, rgb=CREAM, sound=None)
    s_pc = fit(res, "PROFIT + CASH", CW * 0.94, "headb", 0.03, cap=900)
    y_pc = y_w1 + 230 + ch("headb", s_pc)
    proj("PROFIT + CASH", XR, y_pc, s_pc, t_pro14 + 0.05, align="center", font="headb", track=0.03, rgb=WARM, glow=0.45, gain=0.12)
    jPc = snap_j(y_pc + 140)
    cellsPc = cells_row(IR0, jPc, IR1 - IR0, t_cas14, WARM, dt=0.025)
    for cc in cellsPc:
        cc["silent"] = True
    pcL = add(Lights(cellsPc, sound=None))
    film.cue("ticks", t_cas14, 0.15)
    J1 = (jPc + 1) * FLH + 80
    geo["J"] = (J0, J1)
    boxJ13 = (RX0 - 120, J0 - 40, RX1 + 120, y_v2 + 100)
    boxJ14 = (RX0 - 120, J0 - 40, RX1 + 120, J1 + 60)

    mark.append(("end", len(film.items)))
    groups = {k: film.items[a:b] for (k, a), (_, b) in zip(mark, mark[1:])}

    # ============================================================ camera
    # line 2: B
    frame(t2 + 0.2, *boxB, rot=0.2, strength=0.3, anchor="center")
    frame(t_round2 + 0.1, *boxB, rot=0.12, k=1.012, strength=0.3, anchor="center")
    frame(E(2) + 0.05, *boxB, rot=0.08, k=1.02, strength=0.3, anchor="center")
    # line 3: C (leases)
    frame(t3 + 0.2, *boxC3, rot=-0.2, strength=0.3, anchor="center")
    frame(t_yrs3 + 0.1, *boxC3, rot=-0.12, k=1.012, strength=0.3, anchor="center")
    frame(E(3) + 0.05, *boxC3, rot=-0.08, k=1.02, strength=0.3, anchor="center")
    # line 4: C (members)
    frame(t4 + 0.15, *boxC4, rot=0.1, strength=0.3)
    frame(E(4) + 0.1, *boxC4, rot=0.05, k=1.015, strength=0.3)
    # lines 5-6: D
    frame(t5 + 0.2, *boxD, rot=0.15, strength=0.3, anchor="center")
    frame(t_one5 + 0.3, *boxD, rot=0.1, k=1.012, strength=0.3, anchor="center")
    frame(t6 + 0.1, *boxD, rot=0.05, k=1.02, strength=0.3, anchor="center")
    frame(E(6) + 0.05, *boxD, rot=0.02, k=1.03, strength=0.3, anchor="center")
    # line 7: E (right column, below the stack)
    frame(t7 + 0.15, *boxE, rot=-0.15, strength=0.3, anchor="center")
    frame(t_six7 + 0.3, *boxE, rot=-0.1, k=1.015, strength=0.3, anchor="center")
    frame(E(7) + 0.05, *boxE, rot=-0.06, k=1.025, strength=0.3, anchor="center")
    # line 8: up the stack from its base, into the wide shot of the stack beside the $47B
    yb = (jF_bot + 1) * FLH
    frame(t8 + 0.3, RX0 - 120, yb - 4200, RX1 + 120, yb + 600, rot=0.0, strength=0.3)
    ymid = (jF_bot - full_fl / 2) * FLH
    frame((t8 + t_for8) / 2 + 0.2, RX0 - 900, ymid - 2600, RX1 + 600, ymid + 4200, rot=0.1, strength=0.25)
    wide = (LX0 - 200, A0 - 120, RX1 + 200, yb + 200)
    frame(t_for8 + 0.35, *wide, rot=0.0, strength=0.12, light=(0, (wide[1] + wide[3]) / 2), anchor="center")
    frame(E(8) + 0.2, *wide, rot=0.0, k=1.012, strength=0.12, light=(0, (wide[1] + wide[3]) / 2), anchor="center")
    # line 9: G
    frame(t9 + 0.3, *boxG, rot=0.12, strength=0.3, anchor="center")
    frame(t_pul9 + 0.1, *boxG, rot=0.06, k=1.012, strength=0.3, anchor="center")
    frame(E(9) + 0.3, *boxG, rot=0.03, k=1.02, strength=0.3, anchor="center")
    # line 10: H
    frame(t10 + 0.3, *boxH, rot=-0.12, strength=0.3, anchor="center")
    frame(t_sev10 + 0.3, *boxH, rot=-0.06, k=1.012, strength=0.3, anchor="center")
    frame(E(10) + 0.05, *boxH, rot=-0.03, k=1.02, strength=0.3, anchor="center")
    # line 11: I
    frame(t11 + 0.15, *boxI11, rot=0.12, strength=0.3, anchor="center")
    frame(t_cha11 + 0.3, *boxI11, rot=0.06, k=1.015, strength=0.3, anchor="center")
    frame(E(11) + 0.05, *boxI11, rot=0.03, k=1.02, strength=0.3, anchor="center")
    # line 12: I (rows)
    frame(t12 + 0.15, *boxI12, rot=-0.1, strength=0.3, anchor="center")
    frame(t_fif12 + 0.3, *boxI12, rot=-0.05, k=1.012, strength=0.3, anchor="center")
    frame(E(12) + 0.05, *boxI12, rot=-0.03, k=1.02, strength=0.3, anchor="center")
    # lines 13-14: J
    frame(t13 + 0.15, *boxJ13, rot=0.12, strength=0.3, anchor="center")
    frame(t_opi13 + 0.3, *boxJ13, rot=0.06, k=1.015, strength=0.3, anchor="center")
    frame(t14 + 0.1, *boxJ14, rot=0.0, strength=0.3, anchor="center")
    frame(E(14) + 0.05, *boxJ14, rot=-0.04, k=1.012, strength=0.3, anchor="center")

    # ============================================================ the loop: pull back over the tower, into A
    t15 = L(15)
    hold0 = math.ceil((dur - 0.6) * 30) / 30
    t_A = hold0 - 0.06
    allb = (LX0 - 400, A0 - 300, RX1 + 400, J1 + 300)
    zall = frame(E(14) + 0.75, *allb, rot=0.0, strength=0.05, light=(0, (allb[1] + allb[3]) / 2), anchor="center")
    frame(E(14) + 1.05, *allb, rot=0.0, k=1.02, strength=0.05, light=(0, (allb[1] + allb[3]) / 2), anchor="center")
    film._zall = zall
    t_rel = E(14) + 0.02
    leave = {"B": t3 - 0.1, "C": t5 - 0.1, "D": t7 - 0.05, "E": t8 + 0.45, "G": t10 - 0.05, "H": E(10) + 0.05,
             "I": t13 - 0.05}
    order_rel = ["J", "I", "H", "G", "E", "F", "D", "C", "B", "A"]
    for it in groups["A"]:
        if isinstance(it, It):
            it.away = (E(1) + 0.08, t8 + 0.4)
    for k, t_l in leave.items():
        for it in groups[k]:
            if isinstance(it, It):
                it.away = (t_l, t_rel + 0.05 * order_rel.index(k))
    a_key(t_A, k=1.0, rot=-0.3)

    def wob(t):
        hx = 7 * math.sin(t * 0.83 + 1.3) + 4 * math.sin(t * 1.71 + 0.2) + 2.5 * math.sin(t * 3.3)
        hy = 6 * math.sin(t * 0.67 + 2.1) + 3.5 * math.sin(t * 1.93 + 1.1) + 2 * math.sin(t * 2.9 + 0.5)
        hr = 0.12 * math.sin(t * 0.51 + 0.4) + 0.05 * math.sin(t * 1.37)
        return hx, hy, hr
    k0 = [k for k in film.cam_keys if k[0] == 0.0][0]
    w0 = wob(0.0)
    n0 = int(math.ceil((dur - 0.6) * 30))
    hold = [n / 30 for n in range(n0, int(math.floor(dur * 30)) + 1)] + [dur]
    assert t_A < hold[0] - 0.05 and E(14) + 1.05 < t_A - 0.5, ("no room for the loop", t15, t_A, hold[0])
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
    add(Band(film, 0.655, 0.012, top=False))                       # clean from 65.5 % down: the fixed line and
    add(Band(film, 0.066, 0.016, top=True))                        # the captions sit on the plain facade
    add(Disclaimer(F.DISCLAIMER_TXT))
    # score-like moments
    film.cue("riser", t8 - 0.9, 0.25, dur=1.0)
    film.cue("boom", t_for8 + 0.02, 0.4)
    film.cue("impact", t_six7 + 0.02, 0.3)
    film.cue("impact", t_cha11 + 0.02, 0.34)
    film.cue("impact", t_sev10 + 0.02, 0.26)
    # the camera's whooshes, softer than the engine's automatic ones (a full-level whoosh can mask a spoken "s")
    t_ban = t_pul9 + 0.42
    auto = [c for c in film.all_cues() if c["type"] == "whoosh" and abs(c["t"] - t_ban) > 0.05]
    film.auto_whoosh = False
    for c in auto:
        film.cue("whoosh", max(0.0, c["t"] - 0.08), round(min(0.42, 0.55 * c["gain"]), 2))
    film._zA = zA
    film._layout = geo
    film._timing_report = T.report()
    _ = (lightsA, phB, leaseL, membersL, revL, lossL, stackL, eq, lpdL, banner, blockH, darkI, liabL, assL, pcL)
    return film


class StutterLights(Lights):
    """Lights whose cells may blink off for a moment (cell['blink'] = (t, length)) and come straight back."""

    def level(self, c, t):
        lv = super().level(c, t)
        for b0, bl in c.get("blink", ()):
            if b0 <= t < b0 + bl:
                return lv * 0.35
        return lv
