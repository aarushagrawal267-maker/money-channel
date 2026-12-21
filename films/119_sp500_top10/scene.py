"""119 HOW MUCH OF THE S&P 500 IS JUST 10 STOCKS?  Vertical Short (1080x1920) on this film's own board, THE LOG YARD
AT DUSK (make_board.py): the back wall of a timber yard, a crib of old creosoted bridge timbers laid on their sides.

  THE PILE       a steel log rack holds 500 logs seen END ON, one per company; the AREA of a log's end is the company's
                 weight in the index (stack.py: the ten biggest to scale from the SPY holdings of Nov 30, 2026; the
                 490 others share the rest, their total and the 237 smallest's total to scale, each small log's own
                 size illustrative). The ten are freshly bucked (bright ends) and ringed in fluorescent marking paint.
                 On line 2 the pile re-sorts into a neat cord of 500 equal ends (same total area); on line 3 it sorts
                 back, every log growing or shrinking to its market value.
  MARKER         each of the ten gets its name and weight written on its end in black marker as it is spoken
  SPRAY PAINT    headings and big figures sprayed on the timbers in white and fluorescent orange (Teko)
  THE $100 LOG   a log on two wall brackets, sprayed $100, marked with crayon at 38.5% of its length and bucked there
  CRANE SCALES   two dial scales on a yellow beam: Apple's log in a choker chain, and the 237 smallest logs strapped
                 in one bundle (their ends to the same area scale); the dials have no numbers, the needles are honest
  TALLY BOARD    a clipboard on a spike, a tally form with ten blank rows, red lumber crayon

Remake of 072_sp500_top10: every figure comes from facts.py (the old spec's SPY constants and asserts, plus checks of
every string shown); script.json fact_notes maps them line by line.

    left column (x = XL, going down)                     right column (x = XR)
    A  HOOK + THE PILE (lines 1-7, 11-12, 14, loop)      D  THE CHECK (13): the tally board         (beside A)
    B  EVERY $100 (8, 9): the bucked log                 C  THE TWIST (10): the two crane scales     (beside B)

Camera: A (frame 0; the morph; push to Apple, Nvidia + Microsoft, up the staircase of the ten) -> down to B -> right to
C -> up-left to A (wide) -> right to D -> left onto the frame-0 key of A; the last 0.6 s hold it frame by frame, so
the Short loops on the same picture.

World units are 4K px at zoom 1; a vertical frame at zoom z shows 3840/z x 6827/z. Every cluster is framed between
8.5 % and 64.5 % of the height and between 6 % and 86 % of the width; Band redraws the wall below 65.5 % and above
6.6 % (the captions and the player's icons sit on the plain wall).
"""
import math
import pathlib
import sys

import numpy as np
import skia
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "_kit"))                                    # films/_kit
sys.path.insert(0, str(HERE))                                                    # facts.py, make_board.py, stack.py
import kit                                                                       # noqa: E402
import facts as F                                                                # noqa: E402
import make_board as BOARD                                                       # noqa: E402
import stack as STACK                                                            # noqa: E402
from kit import Timing, fit                                                      # noqa: E402
from engine import (SAMPLING, Board, Film, Item, clamp, ease_in_out, ease_out_cubic, paint,  # noqa: E402
                    ramp, text_width, tile_image)

# ------------------------------------------------------------------ the look
WHITE_P = (238, 234, 222)        # white marking paint
ORANGE = (255, 118, 30)          # fluorescent orange marking paint: the ten, the key figures
INK = (24, 20, 18)               # black paint marker on the log ends
CRAYON = (200, 38, 34)           # red lumber crayon (the tally board)
CRAYON_O = (246, 120, 36)        # orange lumber crayon (the cut mark)
YEL = (224, 170, 36)             # machine-yellow steel
FORM = (52, 50, 48)              # printed form ink
BG = (14, 10, 8)
DIM = (8, 6, 5)

XL, XR = -2450.0, 2450.0
CW = 3600.0
FH = kit.FORMATS["short"]["fh"]
FW = kit.FW
TOP_F, BOT_F = 0.085, 0.645      # a framed cluster sits between 8.5 % and 64.5 % of the height
LEFT_F, RIGHT_F = 0.06, 0.86     # ... and between 6 % and 86 % of the width
GAP = 900.0                      # between clusters in a column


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
    cx = x0
    for i, ch in enumerate(text):
        c.drawString(ch, cx, y, f, p)
        cx += widths[i] + gap
    return total


def pulse_k(pulses, t, dur=0.6, amp=0.06):
    k = 1.0
    for tp in pulses:
        if tp <= t < tp + dur:
            k *= 1 + amp * math.sin(math.pi * (t - tp) / dur)
    return k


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
    side = int(min(full, max(128, full * res.scale / 0.28)))
    return load_img(res, f"{name}_{side}", res.prep / f"{name}.png", side)


def tile_rect(c, img, rect, tw_, ox=0.0, oy=0.0, p=None):
    """Cover rect with copies of img, each tw_ world px wide (drawImageRect tiles; never an image shader: ~100x
    slower in this skia build, lesson from film 116)."""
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


def alpha_mask_paint(lo, hi):
    """DstIn paint that turns a texture's alpha a into a mask hi - a * (hi - lo)."""
    p = skia.Paint()
    p.setColorFilter(skia.ColorFilters.Matrix([0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1,
                                                0, 0, 0, lo - hi, hi]))
    p.setBlendMode(skia.BlendMode.kDstIn)
    return p


def wipe_mask(c, box, x_front, edge):
    """DstIn: keep what is left of x_front (soft edge `edge` px)."""
    g = skia.GradientShader.MakeLinear([skia.Point(x_front - edge, 0), skia.Point(x_front, 0)],
                                       [skia.Color(0, 0, 0, 255), skia.Color(0, 0, 0, 0)])
    mp = skia.Paint()
    mp.setShader(g)
    mp.setBlendMode(skia.BlendMode.kDstIn)
    c.drawRect(box, mp)


def lin(x0, y0, x1, y1, cols, pos=None):
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(x0, y0), skia.Point(x1, y1)],
                                               [skia.Color(*c) if len(c) == 4 else skia.Color(*c, 255) for c in cols], pos))
    return p


_CF = {}


def dim_paint(k):
    """Paint that scales a sprite's colour by k (cached per 1/64 step)."""
    q = round(k * 64) / 64
    if q not in _CF:
        p = skia.Paint(AntiAlias=True)
        if q < 0.999:
            p.setColorFilter(skia.ColorFilters.Matrix([q, 0, 0, 0, 0, 0, q, 0, 0, 0, 0, 0, q, 0, 0, 0, 0, 0, 1, 0]))
        _CF[q] = p
    return _CF[q]


def spring(t, t0, amp=1.0, w=9.0, decay=4.0):
    """0 before t0, then a damped overshoot that settles on 1."""
    if t < t0:
        return 0.0
    u = t - t0
    return 1 - math.exp(-decay * u) * math.cos(w * u) * amp


def steel_rect(c, res, r, a=1.0, vertical=True, base=YEL, seed=0):
    """A painted steel member face: machine yellow, worn to rust at the edges, lit from the upper left."""
    lo = tuple(int(v * 0.62) for v in base)
    hi = tuple(min(255, int(v * 1.12)) for v in base)
    if vertical:
        p = lin(r.left(), 0, r.right(), 0, [lo, hi, base, base, lo], [0.0, 0.18, 0.45, 0.85, 1.0])
    else:
        p = lin(0, r.top(), 0, r.bottom(), [hi, base, base, lo], [0.0, 0.12, 0.8, 1.0])
    p.setAlphaf(a)
    c.drawRect(r, p)
    c.save(); c.clipRect(r)
    cp = skia.Paint(); cp.setAlphaf(0.85 * a)
    tile_rect(c, tex(res, "chips", 512), r, 900.0, 37 * seed + r.left() * 0.13, r.top() * 0.07, p=cp)
    c.restore()
    c.drawRect(r, paint((60, 40, 14), 0.5 * a, stroke=4))


def bolt(c, x, y, s, a=1.0):
    c.drawCircle(x + s * 0.15, y + s * 0.2, s, paint((10, 6, 4), 0.45 * a, blur=s * 0.3))
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeRadial(skia.Point(x - s * 0.3, y - s * 0.3), s * 1.3,
                                               [skia.Color(200, 190, 170), skia.Color(110, 100, 86), skia.Color(52, 44, 36)], [0, 0.55, 1]))
    p.setAlphaf(a)
    c.drawCircle(x, y, s, p)


# ------------------------------------------------------------------ the board and the frame furniture
class WallBoard(Board):
    """The timber crib wall: make_board.py's 2048 px tile drawn TILE (5120) world px wide."""

    def __init__(self):
        super().__init__("wall.png", tile=BOARD.TILE)

    def draw(self, c, res, t):
        tile_image(c, tex(res, "wall", 2048), res.view, self.tile, clip=False)


class Band(Item):
    """Keeps a band of the frame clean: the plain wall redrawn over the top (top=True: 0..y) or the bottom (y..1) of
    the frame, with a soft edge `soft` (fractions of the height)."""
    z = 95

    def __init__(self, film, y, soft, top):
        super().__init__(-5.0, None, None, False)
        self.board, self.y, self.soft, self.top = film.board, y, soft, top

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
        tile_image(c, tex(res, "wall", 2048), res.view, self.board.tile, clip=False)
        c.resetMatrix()
        g = skia.GradientShader.MakeLinear([skia.Point(*g0), skia.Point(*g1)], cols)
        mp = skia.Paint(); mp.setShader(g); mp.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(band, mp)
        c.restore(); c.restore()


class Disclaimer(Item):
    """The source / not a stock tip / not advice line, fixed to the frame just above the caption band, all film long."""
    z = 97

    def __init__(self, text, frac_y=0.687, size_frac=0.0165):
        super().__init__(-5.0, None, None, False)
        self.text, self.fy, self.fs = text, frac_y, size_frac

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, H = size.width(), size.height()
        c.save(); c.resetMatrix()
        fs = min(H * self.fs, fit(res, self.text, 0.76 * W, "lab", 0.03))
        x, y = 0.46 * W, H * self.fy
        dtext(c, res, self.text, x, y, fs, "lab", paint((6, 4, 3), 0.85, blur=fs * 0.25), 0.03, "center")
        dtext(c, res, self.text, x, y, fs, "lab", paint((232, 226, 212), 0.9), 0.03, "center")
        c.restore()


# ------------------------------------------------------------------ spray paint on the timbers
class Spray(Item):
    """Lettering sprayed on the wall through a cut stencil: soft overspray around it, a scatter of paint dots at the
    edges, the odd drip. Sprayed on left to right over dur at t_in (t_in <= 0: there from the start). q_from: faint
    question marks for the digits from q_from until t_in (never a wrong number). t_out: gone over `fade` s. y is the
    baseline."""
    z = 60

    def __init__(self, text, x, y, size, t_in=-5.0, rgb=WHITE_P, font="spray", align="center", track=0.01, max_w=None,
                 dur=0.3, t_out=None, fade=0.25, q_from=None, pulses=(), drips=(), sound="auto", gain=0.10, alpha=1.0, z=None):
        super().__init__(t_in if q_from is None else q_from, t_out, z, True)
        self.text, self.x, self.y, self.size, self.rgb, self.font, self.align = text, x, y, size, rgb, font, align
        self.track, self.max_w, self.dur, self.q_from, self.pulses, self.alpha = track, max_w, dur, q_from, tuple(pulses), alpha
        self.t_land, self.fade_d, self.drips = t_in, fade, tuple(drips)
        self.sound = "marker" if sound == "auto" else sound
        self.gain = gain

    def visible(self, t):
        return t >= self.t_in - 0.01 and (self.t_out is None or t < self.t_out + self.fade_d)

    def fade(self, t):
        return 1.0 if self.t_out is None else 1 - ramp(t, self.t_out, self.fade_d)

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

    def cap(self, res):
        return cap_h(res, self.font, self._size(res))

    def bounds(self, res):
        s = self._size(res)
        x0 = self.left(res)
        return skia.Rect.MakeLTRB(x0 - 300, self.y - s * 1.3 - 300, x0 + self.width(res) + 300, self.y + s * 0.6 + 300)

    def draw(self, c, res, t):
        a = self.alpha * self.fade(t)
        if a <= 0:
            return
        text, size, f, tr = self.text, self._size(res), self.font, self.track
        placeholder = self.q_from is not None and t < self.t_land
        if placeholder:
            text = qmarks(text)
            a *= (ramp(t, self.q_from, 0.25) if self.q_from > 0 else 1.0)
        elif self.t_land > 0 and t < self.t_land:
            return
        u = 1.0 if (placeholder or self.t_land <= 0) else ramp(t, self.t_land, self.dur)
        w = tw(res, text, size, f, tr)
        x0 = self.x - w / 2 if self.align == "center" else self.x - w if self.align == "right" else self.x
        ch = cap_h(res, f, size)
        box = skia.Rect.MakeLTRB(x0 - size * 0.5, self.y - ch - size * 0.45, x0 + w + size * 0.5, self.y + size * 0.5)
        k = pulse_k(self.pulses, t)
        c.save()
        if k != 1.0:
            cx_, cy_ = x0 + w / 2, self.y - ch * 0.5
            c.translate(cx_, cy_); c.scale(k, k); c.translate(-cx_, -cy_)
        c.saveLayer(box, None)
        if placeholder:
            dtext(c, res, text, x0, self.y, size, f, paint(self.rgb, 0.26 * a), tr)
            c.restore(); c.restore()
            return
        # overspray: a soft haze and a ring of paint dots
        dtext(c, res, text, x0, self.y, size, f, paint(self.rgb, 0.16 * a, blur=size * 0.07), tr)
        c.saveLayer(box, None)
        dtext(c, res, text, x0, self.y, size, f, paint(self.rgb, 0.9, blur=size * 0.05), tr)
        c.save(); c.clipRect(box)
        sp = skia.Paint(); sp.setBlendMode(skia.BlendMode.kDstIn)
        tile_rect(c, tex(res, "speckle", 512), box, max(600.0, size * 1.6), 53, 17, p=sp)
        c.restore()
        c.restore()
        # the paint itself, a little thin in places where the timber grain shows through
        dtext(c, res, text, x0, self.y, size, f, paint(self.rgb, 0.94 * a), tr)
        for fx, ln in self.drips:
            dx = x0 + fx * w
            dl = ln * size
            c.drawLine(dx, self.y - ch * 0.05, dx, self.y + dl, paint(self.rgb, 0.85 * a, stroke=size * 0.022))
            c.drawCircle(dx, self.y + dl, size * 0.02, paint(self.rgb, 0.9 * a))
        if u < 1:
            wipe_mask(c, box, x0 - size * 0.3 + (w + size * 0.6) * ease_in_out(u), size * 0.35)
        c.restore()
        c.restore()


class Chevron(Item):
    """A sprayed '>' (greater than) between two figures: two thick strokes, overspray, sprayed on at t_in. (x, y) =
    its centre, h = its height."""
    z = 60

    def __init__(self, x, y, h, t_in, rgb=ORANGE):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.h, self.rgb = x, y, h, rgb

    def cues(self):
        return [("marker", self.t_in, 0.12, {})]

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.h, self.y - self.h, self.x + self.h, self.y + self.h)

    def draw(self, c, res, t):
        u = ease_in_out(ramp(t, self.t_in, 0.25))
        if u <= 0:
            return
        h, x, y = self.h, self.x, self.y
        p = skia.Path()
        p.moveTo(x - 0.28 * h, y - 0.5 * h); p.lineTo(x + 0.3 * h, y); p.lineTo(x - 0.28 * h, y + 0.5 * h)
        from engine import partial_path
        pp = partial_path(p, u)
        c.drawPath(pp, paint(self.rgb, 0.22, stroke=h * 0.3, blur=h * 0.06))
        c.drawPath(pp, paint(self.rgb, 0.95, stroke=h * 0.19))


# ------------------------------------------------------------------ the log rack
class Rack(Item):
    """Two yellow steel stanchions and a floor beam (an I-beam seen face on) bolted to the timbers; the beam carries
    two stencilled lines. (x0, x1) = the inside faces of the stanchions, y_top = their tops, y_floor = the beam's top
    face (where the logs rest)."""
    z = 30

    def __init__(self, x0, x1, y_top, y_floor, beam_h, lines, t_in=-5.0):
        super().__init__(t_in, None, None, False)
        self.x0, self.x1, self.yt, self.yf, self.bh, self.lines = x0, x1, y_top, y_floor, beam_h, lines
        self.sw = 190.0

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - self.sw - 400, self.yt - 300, self.x1 + self.sw + 400, self.yf + self.bh + 400)

    def draw(self, c, res, t):
        x0, x1, yt, yf, bh, sw = self.x0, self.x1, self.yt, self.yf, self.bh, self.sw
        # the dark hollow behind the logs (the pile is deep: little light gets between them)
        back = skia.Rect.MakeLTRB(x0, yt + 120, x1, yf)
        c.drawRect(back, paint((6, 4, 3), 0.9, blur=60))
        # stanchions
        for sx in (x0 - sw, x1):
            r = skia.Rect.MakeLTRB(sx, yt, sx + sw, yf + bh)
            c.drawRect(r.makeOffset(40, 50), paint((6, 4, 2), 0.55, blur=40))
            steel_rect(c, res, r, vertical=True, seed=int(sx) % 7)
            c.drawLine(sx + sw * 0.5, yt + 20, sx + sw * 0.5, yf + bh - 20, paint((90, 62, 16), 0.35, stroke=6))
            for by in (yt + 110, yt + 330, yf + bh * 0.5):
                bolt(c, sx + sw * 0.5, by, 30)
            c.drawRect(skia.Rect.MakeLTRB(sx - 20, yt - 34, sx + sw + 20, yt + 6), paint((120, 90, 30), 1.0))
        # the floor beam: top flange, web, bottom flange
        r = skia.Rect.MakeLTRB(x0 - sw - 60, yf, x1 + sw + 60, yf + bh)
        c.drawRect(r.makeOffset(40, 60), paint((6, 4, 2), 0.6, blur=50))
        steel_rect(c, res, r, vertical=False, seed=3)
        fl = bh * 0.13
        c.drawRect(skia.Rect.MakeLTRB(r.left(), yf + fl, r.right(), yf + fl + 10), paint((70, 50, 12), 0.6))
        c.drawRect(skia.Rect.MakeLTRB(r.left(), yf + bh - fl - 10, r.right(), yf + bh - fl), paint((255, 236, 170), 0.35))
        for bx in (x0 + 300, (x0 + x1) / 2, x1 - 300):
            bolt(c, bx, yf + fl * 0.5, 22)
        # stencil lines on the web
        for text, size, font, yb in self.lines:
            dtext(c, res, text, (x0 + x1) / 2, yb, size, font, paint((20, 16, 10), 0.9), 0.06, "center")


# ------------------------------------------------------------------ the pile of 500 logs
class Pile(Item):
    """The 500 log ends (stack.json), at world (ox, oy) = the pile's top left. eq = (t0, t1): from t0 the pile re-sorts
    into the equal cord, from t1 back (staggered per log; the ten grow last). dim = (t0, t1): the 490 others dim,
    the ten stay lit. ripple = t: a band of light runs across all 500. labels: {rank: dict(name, weight, t_name, t_w,
    q_w)} written in marker on the ten; all labels fade from t_lab_out. pulses: the ten swell a little."""
    z = 40

    def __init__(self, st, ox, oy, eq, dim, ripple, labels, t_lab_out, pulses=()):
        super().__init__(-5.0, None, None, True)
        self.st, self.ox, self.oy = st, ox, oy
        self.eq, self.dim, self.ripple, self.labels, self.t_lab_out, self.pulses = eq, dim, ripple, labels, t_lab_out, tuple(pulses)
        self.logs = st["logs"]
        self.ten = [l for l in self.logs if l["name"]]
        self.rest = [l for l in self.logs if not l["name"]]
        self.re = st["r_eq"]

    def cues(self):
        out = [("ticks", self.eq[0] + 0.1, 0.35, {}), ("slide", self.eq[0] + 0.05, 0.3, {}),
               ("ticks", self.eq[1] + 0.1, 0.35, {}), ("slide", self.eq[1] + 0.05, 0.3, {}),
               ("impact", self.eq[1] + 1.05, 0.28, {})]
        for lab in self.labels.values():
            out.append(("marker", lab["t_name"], 0.15, {}))
            if lab["t_w"] > lab["t_name"] + 0.25:
                out.append(("marker", lab["t_w"], 0.12, {}))
        return out

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.ox - 300, self.oy - 600, self.ox + self.st["W"] + 300, self.oy + self.st["H"] + 300)

    def m(self, l, t):
        """0 = the real pile, 1 = the equal cord."""
        d = l["delay"]
        if l["name"]:
            fwd = ease_in_out(ramp(t, self.eq[0] + 0.05 + 0.15 * d, 0.85))
            back = ease_in_out(ramp(t, self.eq[1] + 0.3 + 0.05 * (10 - l["rank"]) / 10, 0.7))
        else:
            fwd = ease_in_out(ramp(t, self.eq[0] + 0.35 * d, 0.8))
            back = ease_in_out(ramp(t, self.eq[1] + 0.2 * d, 0.7))
        return fwd - back

    def pos(self, l, t):
        m = self.m(l, t)
        x = l["x"] + (l["xe"] - l["x"]) * m
        y = l["y"] + (l["ye"] - l["y"]) * m - 70 * math.sin(math.pi * clamp(m))
        r = l["r"] + (self.re - l["r"]) * m
        return self.ox + x, self.oy + y, r, m

    def bright(self, l, t, x):
        k = 1.0
        if not l["name"]:
            k -= 0.6 * (ease_in_out(ramp(t, self.dim[0], 0.45)) - ease_in_out(ramp(t, self.dim[1], 0.45)))
        if self.ripple is not None and self.ripple - 0.1 < t < self.ripple + 1.4:
            xw = self.ox - 600 + (self.st["W"] + 1200) * ramp(t, self.ripple, 1.0)
            k += 0.28 * math.exp(-((x - xw) / 420) ** 2)
        return k

    def draw(self, c, res, t):
        shadow = tex(res, "shadow", 128)
        place = []
        for l in self.rest + self.ten:
            x, y, r, m = self.pos(l, t)
            place.append((l, x, y, r, m))
        sp = paint((0, 0, 0), 0.8)
        for l, x, y, r, m in place:
            s = r * 1.28
            c.drawImageRect(shadow, skia.Rect.MakeLTRB(x - s + r * 0.10, y - s + r * 0.16, x + s + r * 0.10, y + s + r * 0.16), SAMPLING, sp)
        for l, x, y, r, m in place:
            k = self.bright(l, t, x)
            img = tex(res, l["sprite"], 1024 if l["name"] else 384)
            s = r / 0.47 * 0.5
            if l["name"]:
                s *= pulse_k(self.pulses, t, 0.55, 0.05)
            c.save()
            c.translate(x, y); c.rotate(l["rot"])
            p = dim_paint(min(1.25, k)) if k < 0.999 else skia.Paint(AntiAlias=True)
            if k > 1.001:
                c.drawImageRect(img, skia.Rect.MakeLTRB(-s, -s, s, s), SAMPLING, p)
                c.drawCircle(0, 0, r * 0.96, paint((255, 236, 200), min(0.35, (k - 1) * 1.2)))
            else:
                c.drawImageRect(img, skia.Rect.MakeLTRB(-s, -s, s, s), SAMPLING, p)
            c.restore()
            if l["name"]:
                rr = r * (s / (r / 0.47 * 0.5))
                c.drawCircle(x, y, rr * 0.93, paint(ORANGE, 0.28, stroke=rr * 0.17, blur=rr * 0.04))
                c.drawCircle(x, y, rr * 0.93, paint(ORANGE, 0.92, stroke=rr * 0.10))
                if m > 0.3:                       # in the equal cord the ten are sprayed solid: easy to count
                    c.drawCircle(x, y, rr * 0.9, paint(ORANGE, 0.9 * ease_in_out((m - 0.3) / 0.7)))
        # marker writing on the ten
        for l, x, y, r, m in place:
            lab = self.labels.get(l["rank"])
            if not lab or m > 0.02:
                continue
            a = 1 - ramp(t, self.t_lab_out, 0.35)
            if lab.get("hide") is not None:
                a *= 1 - ramp(t, lab["hide"], 0.22) + ramp(t, lab["back"], 0.35)
            if a <= 0 or t < lab["t_name"]:
                continue
            ns, ws = lab["ns"], lab["ws"]
            chn, chw = cap_h(res, "spraym", ns), cap_h(res, "spray", ws)
            g = lab.get("gap", 0.14) * r
            top = y - (chn + g + chw) / 2 + lab.get("dy", 0.0) * r
            yb_n, yb_w = top + chn, top + chn + g + chw
            self._ink(c, res, lab["name"], x, yb_n, ns, "spraym", t, lab["t_name"], a)
            if lab.get("q_w") is not None and lab["q_w"] <= t < lab["t_w"]:
                dtext(c, res, qmarks(lab["weight"]), x, yb_w, ws, "spray", paint(INK, 0.3 * a), 0.01, "center")
            elif t >= lab["t_w"]:
                self._ink(c, res, lab["weight"], x, yb_w, ws, "spray", t, lab["t_w"], a)

    def _ink(self, c, res, text, x, yb, size, font, t, t0, a):
        u = ramp(t, t0, 0.28)
        w = tw(res, text, size, font, 0.01)
        ch = cap_h(res, font, size)
        box = skia.Rect.MakeLTRB(x - w / 2 - size * 0.3, yb - ch - size * 0.3, x + w / 2 + size * 0.3, yb + size * 0.35)
        c.saveLayer(box, None)
        dtext(c, res, text, x, yb, size, font, paint(INK, 0.25 * a, blur=size * 0.03), 0.01, "center")
        dtext(c, res, text, x, yb, size, font, paint(INK, 0.93 * a), 0.01, "center")
        if u < 1:
            wipe_mask(c, box, x - w / 2 - size * 0.2 + (w + size * 0.4) * ease_in_out(u), size * 0.3)
        c.restore()


# ------------------------------------------------------------------ the $100 log on its brackets
class SideLog(Item):
    """A log seen from the side resting on two steel wall brackets (at fractions br of its length). At t_mark an orange
    crayon line goes round it at fraction f; at t_cut it is bucked there: the short piece slides left, the long one
    right, a puff of sawdust."""
    z = 45

    def __init__(self, x0, yc, length, d, f, t_mark, t_cut, br=(0.19, 0.69), t_in=-5.0):
        super().__init__(t_in, None, None, True)
        self.x0, self.yc, self.L, self.d, self.f, self.t_mark, self.t_cut, self.br = x0, yc, length, d, f, t_mark, t_cut, br
        self.bracket_drop = 300.0
        rng = np.random.default_rng(1191)
        self.dust = [(rng.uniform(-1, 1), rng.uniform(-1.6, -0.2), rng.uniform(8, 26), rng.uniform(0.5, 1.0)) for _ in range(90)]

    def cues(self):
        return [("pencil", self.t_mark, 0.3, {"dur": 0.4}), ("snip", self.t_cut - 0.05, 0.5, {}), ("stamp", self.t_cut + 0.05, 0.55, {}),
                ("slide", self.t_cut, 0.25, {})]

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 600, self.yc - self.d - 600, self.x0 + self.L + 600, self.yc + self.d + 900)

    def x_cut(self):
        return self.x0 + self.f * self.L

    def offsets(self, t):
        u = ease_out_cubic(ramp(t, self.t_cut, 0.45))
        return -110 * u, 70 * u

    def _piece(self, c, res, xa, xb, end_left, end_right, a=1.0):
        d, yc = self.d, self.yc
        body = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(xa, yc - d / 2, xb, yc + d / 2), d * 0.08, d * 0.5)
        sh = skia.RRect(body); sh.offset(30, 60)
        c.drawRRect(sh, paint((6, 4, 2), 0.5, blur=40))
        c.save(); c.clipRRect(body, True)
        bp = skia.Paint(); bp.setAlphaf(a)
        tile_rect(c, tex(res, "bark", 1024), body.rect(), d * 2.6, xa * 0.0 + self.x0, yc - d / 2, p=bp)
        c.drawRect(body.rect(), lin(0, yc - d / 2, 0, yc + d / 2, [(255, 240, 210, 40), (255, 255, 255, 0), (0, 0, 0, 0), (0, 0, 0, 150)],
                                    [0.0, 0.35, 0.6, 1.0]))
        c.restore()
        # end faces: narrow ovals of end grain (seen a little from the right)
        for ex, show in ((xa, end_left), (xb, end_right)):
            if not show:
                continue
            ew = d * 0.16
            img = tex(res, "fresh_3", 1024)
            c.save()
            c.translate(ex, yc); c.scale(ew / d, 1.0)
            c.drawImageRect(img, skia.Rect.MakeLTRB(-d / 2 / 0.94, -d / 2 / 0.94, d / 2 / 0.94, d / 2 / 0.94), SAMPLING, skia.Paint(AntiAlias=True))
            c.restore()

    def draw(self, c, res, t):
        x0, L, d, yc = self.x0, self.L, self.d, self.yc
        # brackets under the log
        dl, dr = self.offsets(t)
        for i, fr in enumerate(self.br):
            bx = x0 + fr * L
            plate = skia.Rect.MakeLTRB(bx - 70, yc + d * 0.2, bx + 70, yc + d / 2 + self.bracket_drop)
            c.drawRect(plate.makeOffset(30, 40), paint((6, 4, 2), 0.5, blur=30))
            steel_rect(c, res, plate, vertical=True, seed=11 + i)
            arm = skia.Rect.MakeLTRB(bx - 240, yc + d / 2 - 6, bx + 240, yc + d / 2 + 80)
            c.drawRect(arm.makeOffset(30, 40), paint((6, 4, 2), 0.5, blur=30))
            steel_rect(c, res, arm, vertical=False, seed=13 + i)
            for by in (yc + d / 2 + 150, yc + d / 2 + 245):
                bolt(c, bx, by, 22)
            # a lip that keeps the log from rolling
            for lx in (bx - 240, bx + 210):
                c.drawRect(skia.Rect.MakeLTRB(lx, yc + d / 2 - 70, lx + 30, yc + d / 2), paint((150, 112, 30), 1.0))
        xc = self.x_cut()
        if t < self.t_cut:
            self._piece(c, res, x0, x0 + L, False, True)
        else:
            c.save(); c.translate(dr, 0)
            self._piece(c, res, xc, x0 + L, False, True)
            c.restore()
            c.save(); c.translate(dl, 0)
            self._piece(c, res, x0, xc, False, True)
            c.restore()
        # the crayon line round the log
        if t >= self.t_mark:
            u = ease_in_out(ramp(t, self.t_mark, 0.28))
            xm = xc + (dl if t >= self.t_cut else 0.0)
            if t < self.t_cut + 0.05:
                c.drawLine(xm, yc - d / 2 + 6, xm, yc - d / 2 + 6 + (d - 12) * u, paint(CRAYON_O, 0.95, stroke=26))
        # sawdust
        if self.t_cut <= t < self.t_cut + 1.2:
            u = t - self.t_cut
            for dx, dy, s, k in self.dust:
                px = xc + dx * 500 * u * k
                py = yc - d * 0.1 + dy * 520 * u * k + 1400 * u * u
                c.drawCircle(px, py, s, paint((236, 214, 170), 0.9 * (1 - u / 1.2)))


# ------------------------------------------------------------------ the crane scales
def chain(c, x0, y0, x1, y1, a=1.0, link=46.0, w=11.0):
    n = max(2, int(math.hypot(x1 - x0, y1 - y0) / (link * 0.78)))
    ang = math.degrees(math.atan2(y1 - y0, x1 - x0))
    for i in range(n):
        u = (i + 0.5) / n
        x, y = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
        c.save(); c.translate(x, y); c.rotate(ang)
        if i % 2 == 0:
            r = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-link / 2, -link * 0.3, link / 2, link * 0.3), link * 0.3, link * 0.3)
        else:
            r = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-link / 2, -w * 0.5, link / 2, w * 0.5), w * 0.5, w * 0.5)
        sh = skia.RRect(r); sh.offset(6, 10)
        c.drawRRect(sh, paint((6, 4, 2), 0.4 * a, stroke=w, blur=6))
        c.drawRRect(r, paint((70, 70, 72), a, stroke=w))
        c.drawRRect(r, paint((190, 190, 194), 0.5 * a, stroke=w * 0.35))
        c.restore()


def chain_arc(c, cx, cy, R, a0, a1, a=1.0, link=46.0, w=11.0):
    n = max(3, int(abs(a1 - a0) * R / (link * 0.78)))
    for i in range(n):
        th = a0 + (a1 - a0) * (i + 0.5) / n
        x, y = cx + R * math.cos(th), cy + R * math.sin(th)
        c.save(); c.translate(x, y); c.rotate(math.degrees(th) + 90)
        if i % 2 == 0:
            r = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-link / 2, -link * 0.3, link / 2, link * 0.3), link * 0.3, link * 0.3)
        else:
            r = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-link / 2, -w * 0.5, link / 2, w * 0.5), w * 0.5, w * 0.5)
        c.drawRRect(r, paint((70, 70, 72), a, stroke=w))
        c.drawRRect(r, paint((190, 190, 194), 0.5 * a, stroke=w * 0.35))
        c.restore()


class CraneScale(Item):
    """A dial crane scale hanging from a shackle at (x, y_top): round housing, cream dial with ticks and NO numbers
    (0 to 10 % of the index over 270 degrees), a red needle; a hook below. At t_load the load (Apple's log end, or the
    bundle of the 237 smallest) drops onto the hook in a choker chain and the needle swings to its weight."""
    z = 50

    def __init__(self, x, y_top, load, weight, t_load, R=300.0, st=None, apple=None, k=1.0):
        super().__init__(-5.0, None, None, True)
        self.x, self.yt, self.load, self.w, self.t_load, self.R, self.st, self.apple = x, y_top, load, weight, t_load, R, st, apple
        self.k = k                                      # both loads to the same area scale (k x the pile's)
        self.y_dial = y_top + 210 + R
        self.y_hook = self.y_dial + R + 260
        self.r_load = (apple["r"] if load == "apple" else st["bundle_R"] + 20) * k
        self.y_load = self.y_hook + 260 + self.r_load * 1.18

    def cues(self):
        return [("pop", self.t_load, 0.35, {}), ("click", self.t_load + 0.05, 0.4, {}), ("ticks", self.t_load + 0.05, 0.3, {}),
                ("stamp", self.t_load + 0.12, 0.4, {})]

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.r_load - 600, self.yt - 300, self.x + self.r_load + 600, self.y_load + self.r_load + 600)

    def needle(self, t):
        return -135 + 270 * (self.w / 10.0) * clamp(spring(t, self.t_load + 0.08, 1.0, 8.0, 3.2), 0, 1.2)

    def draw(self, c, res, t):
        x, R = self.x, self.R
        # shackle from the beam
        c.drawLine(x, self.yt - 20, x, self.y_dial - R + 10, paint((60, 60, 62), 1.0, stroke=34))
        c.drawLine(x, self.yt - 20, x, self.y_dial - R + 10, paint((180, 180, 184), 0.5, stroke=10))
        # the housing: shadow, painted steel ring, bezel, dial face
        yd = self.y_dial
        c.drawCircle(x + 40, yd + 60, R * 1.05, paint((6, 4, 2), 0.55, blur=45))
        p = skia.Paint(AntiAlias=True)
        p.setShader(skia.GradientShader.MakeRadial(skia.Point(x - R * 0.35, yd - R * 0.4), R * 1.5,
                                                   [skia.Color(250, 210, 90), skia.Color(214, 160, 30), skia.Color(120, 84, 14)], [0, 0.5, 1]))
        c.drawCircle(x, yd, R, p)
        c.drawCircle(x, yd, R * 0.86, paint((70, 70, 74), 1.0))
        c.drawCircle(x, yd, R * 0.86, paint((220, 220, 224), 0.5, stroke=8))
        c.drawCircle(x, yd, R * 0.8, paint((240, 234, 214), 1.0))
        for i in range(51):
            th = math.radians(-135 + 270 * i / 50 - 90)
            r0 = R * (0.62 if i % 5 == 0 else 0.7)
            c.drawLine(x + r0 * math.cos(th), yd + r0 * math.sin(th), x + R * 0.76 * math.cos(th), yd + R * 0.76 * math.sin(th),
                       paint((40, 36, 32), 0.9, stroke=12 if i % 5 == 0 else 5))
        th = math.radians(self.needle(t) - 90)
        c.drawLine(x - R * 0.15 * math.cos(th) + 8, yd - R * 0.15 * math.sin(th) + 12, x + R * 0.7 * math.cos(th) + 8,
                   yd + R * 0.7 * math.sin(th) + 12, paint((0, 0, 0), 0.3, stroke=16, blur=6))
        c.drawLine(x - R * 0.15 * math.cos(th), yd - R * 0.15 * math.sin(th), x + R * 0.7 * math.cos(th), yd + R * 0.7 * math.sin(th),
                   paint((200, 30, 26), 1.0, stroke=16))
        c.drawCircle(x, yd, R * 0.07, paint((40, 40, 44), 1.0))
        # the glass: a soft highlight
        c.drawArc(skia.Rect.MakeLTRB(x - R * 0.74, yd - R * 0.74, x + R * 0.74, yd + R * 0.74), 200, 70, False, paint((255, 255, 255), 0.25, stroke=R * 0.06))
        # the hook
        yh = self.y_hook
        c.drawLine(x, yd + R, x, yh - 90, paint((60, 60, 62), 1.0, stroke=40))
        hp = skia.Path()
        hp.moveTo(x, yh - 120)
        hp.lineTo(x, yh)
        hp.cubicTo(x, yh + 150, x - 170, yh + 150, x - 170, yh + 30)
        c.drawPath(hp, paint((6, 4, 2), 0.45, stroke=56, blur=12))
        c.drawPath(hp, paint((96, 96, 100), 1.0, stroke=50))
        c.drawPath(hp, paint((210, 210, 214), 0.45, stroke=14))
        if t < self.t_load:
            return
        # the load drops onto the hook and bounces
        u = t - self.t_load
        dy = -260 * (1 - ease_out_cubic(clamp(u / 0.22))) + 34 * math.exp(-5 * u) * math.sin(14 * u) if u < 1.6 else 0.0
        a = clamp(u / 0.12)
        c.save(); c.translate(0, dy)
        yl, rl = self.y_load, self.r_load
        # choker: two legs from the hook to the sides of the load, then round under it
        sa = math.radians(28)
        lx, ly = x - rl * math.cos(sa) * 1.02, yl - rl * math.sin(sa) * 1.02
        rx, ry = x + rl * math.cos(sa) * 1.02, yl - rl * math.sin(sa) * 1.02
        c.drawCircle(x + 50, yl + 70, rl * 1.03, paint((6, 4, 2), 0.55 * a, blur=60))
        if self.load == "apple":
            l = self.apple
            img = tex(res, l["sprite"], 1024)
            s = rl / 0.47 * 0.5
            c.save(); c.translate(x, yl); c.rotate(l["rot"])
            ip = skia.Paint(AntiAlias=True); ip.setAlphaf(a)
            c.drawImageRect(img, skia.Rect.MakeLTRB(-s, -s, s, s), SAMPLING, ip)
            c.restore()
            c.drawCircle(x, yl, rl * 0.93, paint(ORANGE, 0.28 * a, stroke=rl * 0.17, blur=rl * 0.04))
            c.drawCircle(x, yl, rl * 0.93, paint(ORANGE, 0.92 * a, stroke=rl * 0.10))
        else:
            k = self.k
            bR = self.st["bundle_R"] * k
            c.drawCircle(x, yl, bR + 8, paint((8, 6, 4), 0.95 * a))
            for b in self.st["bundle"]:
                img = tex(res, b["sprite"], 384)
                s = b["r"] * k / 0.47 * 0.5
                c.save(); c.translate(x + b["x"] * k, yl + b["y"] * k); c.rotate(b["rot"])
                ip = skia.Paint(AntiAlias=True); ip.setAlphaf(a)
                c.drawImageRect(img, skia.Rect.MakeLTRB(-s, -s, s, s), SAMPLING, ip)
                c.restore()
            # the steel strap round the bundle
            c.drawCircle(x, yl, bR + 14, paint((40, 40, 44), a, stroke=26))
            c.drawCircle(x, yl, bR + 14, paint((190, 190, 196), 0.55 * a, stroke=8))
            c.drawRect(skia.Rect.MakeLTRB(x - 60, yl + bR - 10, x + 60, yl + bR + 42), paint((70, 70, 76), a))
        chain(c, x - 150, self.y_hook + 40, lx, ly, a)
        chain(c, x - 150, self.y_hook + 40, rx, ry, a)
        chain_arc(c, x, yl, rl * 1.05, math.radians(180 + 28), math.radians(-28), a)
        c.restore()


class Beam(Item):
    """A yellow I-beam on two wall plates, the scales hang from it."""
    z = 48

    def __init__(self, x0, x1, y, h=220.0):
        super().__init__(-5.0, None, None, False)
        self.x0, self.x1, self.y, self.h = x0, x1, y, h

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.y - 600, self.x1 + 300, self.y + self.h + 300)

    def draw(self, c, res, t):
        for px in (self.x0 + 200, self.x1 - 200):
            plate = skia.Rect.MakeLTRB(px - 110, self.y - 420, px + 110, self.y + self.h)
            c.drawRect(plate.makeOffset(30, 40), paint((6, 4, 2), 0.5, blur=30))
            steel_rect(c, res, plate, vertical=True, seed=21)
            for by in (self.y - 330, self.y - 140):
                bolt(c, px, by, 24)
        r = skia.Rect.MakeLTRB(self.x0, self.y, self.x1, self.y + self.h)
        c.drawRect(r.makeOffset(40, 60), paint((6, 4, 2), 0.6, blur=45))
        steel_rect(c, res, r, vertical=False, seed=23)
        fl = self.h * 0.16
        c.drawRect(skia.Rect.MakeLTRB(self.x0, self.y + fl, self.x1, self.y + fl + 8), paint((70, 50, 12), 0.6))
        c.drawRect(skia.Rect.MakeLTRB(self.x0, self.y + self.h - fl - 8, self.x1, self.y + self.h - fl), paint((255, 236, 170), 0.35))


# ------------------------------------------------------------------ the tally board
class Tally(Item):
    """A clipboard hung on a spike: brown hardboard, a steel clip, a printed tally form (header rows, ten numbered
    blank rows, a total row with a blank). Red lumber crayon: a tick at t_tick by the header, a '?' in the total's
    blank at t_q, an underline under the total at t_line."""
    z = 50

    def __init__(self, x, y_top, w, h, rows, t_in, t_tick, t_q, t_line):
        super().__init__(t_in, None, None, True)
        self.x, self.yt, self.w, self.h, self.rows = x, y_top, w, h, rows
        self.t_tick, self.t_q, self.t_line = t_tick, t_q, t_line
        self.geo = {}

    def cues(self):
        return [("slide", self.t_in, 0.2, {}), ("click", self.t_in + 0.06, 0.3, {}), ("pencil", self.t_tick, 0.35, {"dur": 0.4}),
                ("pencil", self.t_q, 0.3, {"dur": 0.4}), ("pencil", self.t_line, 0.3, {"dur": 0.5})]

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w / 2 - 500, self.yt - 500, self.x + self.w / 2 + 500, self.yt + self.h + 500)

    def draw(self, c, res, t):
        u = ramp(t, self.t_in, 0.18) if self.t_in > 0 else 1.0
        if u <= 0:
            return
        x, yt, w, h = self.x, self.yt, self.w, self.h
        c.save()
        c.translate(0, -80 * (1 - ease_out_cubic(u)))
        sw = 1.4 * math.exp(-3 * max(0.0, t - self.t_in)) * math.sin(9 * max(0.0, t - self.t_in)) if self.t_in > 0 else 0.0
        c.translate(x, yt); c.rotate(sw - 0.4); c.translate(-x, -yt)
        board = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x - w / 2, yt, x + w / 2, yt + h), 60, 60)
        sh = skia.RRect(board); sh.offset(45, 70)
        c.drawRRect(sh, paint((6, 4, 2), 0.6, blur=50))
        c.drawRRect(board, lin(0, yt, 0, yt + h, [(124, 84, 50), (104, 68, 40), (88, 56, 32)], [0, 0.5, 1]))
        c.drawRRect(board, paint((50, 32, 18), 0.8, stroke=6))
        # the hanging hole and the spike through it
        c.drawCircle(x, yt + 70, 44, paint((14, 10, 8), 1.0))
        bolt(c, x, yt + 62, 30)
        # the paper
        m = 110.0
        pr = skia.Rect.MakeLTRB(x - w / 2 + m, yt + 300, x + w / 2 - m, yt + h - m)
        c.drawRect(pr.makeOffset(10, 16), paint((20, 12, 6), 0.35, blur=12))
        c.drawRect(pr, paint((242, 238, 226), 1.0))
        c.save(); c.clipRect(pr)
        fp = skia.Paint(); fp.setAlphaf(0.7)
        tile_rect(c, tex(res, "fibre", 512), pr, 700.0, 111, 37, p=fp)
        c.restore()
        # the clip
        cl = skia.Rect.MakeLTRB(x - 520, yt + 170, x + 520, yt + 400)
        c.drawRect(cl.makeOffset(16, 26), paint((6, 4, 2), 0.5, blur=16))
        c.drawRRect(skia.RRect.MakeRectXY(cl, 40, 40), lin(0, cl.top(), 0, cl.bottom(), [(230, 230, 234), (150, 150, 156), (96, 96, 102)], [0, 0.5, 1]))
        bolt(c, x - 380, yt + 285, 22)
        bolt(c, x + 380, yt + 285, 22)
        # printed form
        g = self.geo
        for kind, text, size, font, yb, align, xo in self.rows:
            if kind == "text":
                xx = pr.left() + xo if align == "left" else (pr.centerX() if align == "center" else pr.right() - xo)
                dtext(c, res, text, xx, yb, size, font, paint(FORM, 0.94), 0.03, align)
            elif kind == "rule":
                c.drawLine(pr.left() + xo, yb, pr.right() - 330, yb, paint((150, 146, 138), 0.9, stroke=6))
                dtext(c, res, text, pr.left() + 140, yb - 18, size, font, paint(FORM, 0.9), 0.0, "center")
                dtext(c, res, "%", pr.right() - 200, yb - 18, size, font, paint(FORM, 0.9), 0.0, "center")
            elif kind == "blank":
                c.drawLine(xo[0], yb, xo[1], yb, paint(FORM, 0.9, stroke=8))
                g["blank"] = (xo[0], xo[1], yb)
            elif kind == "head_tick":
                g["tick"] = (xo, yb)
        # crayon
        if t >= self.t_tick and "tick" in g:
            tx, ty = g["tick"]
            pth = skia.Path()
            pth.moveTo(tx - 120, ty - 90); pth.lineTo(tx - 30, ty + 10); pth.lineTo(tx + 170, ty - 260)
            self._crayon(c, pth, ramp(t, self.t_tick, 0.3))
        if t >= self.t_q and "blank" in g:
            x0_, x1_, yb = g["blank"]
            a = ramp(t, self.t_q, 0.2)
            dtext(c, res, "?", (x0_ + x1_) / 2, yb - 26, 330, "mark", paint(CRAYON, 0.92 * a), 0.0, "center")
        if t >= self.t_line and "blank" in g:
            x0_, x1_, yb = g["blank"]
            pth = skia.Path()
            pth.moveTo(pr.left() + 60, yb + 70); pth.cubicTo(pr.left() + 700, yb + 100, x1_ - 400, yb + 60, pr.right() - 60, yb + 85)
            self._crayon(c, pth, ramp(t, self.t_line, 0.35))
        c.restore()

    def _crayon(self, c, pth, u):
        from engine import partial_path
        pp = partial_path(pth, ease_in_out(u))
        c.drawPath(pp, paint(CRAYON, 0.35, stroke=46, blur=4))
        c.drawPath(pp, paint(CRAYON, 0.9, stroke=30))


# ================================================================== the film
def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    BOARD.make()
    st = STACK.load()
    look = dict(board="wall.png", bg=BG, grade=(1.03, 1.0, 0.96), grain=0.016, glow=0.06, vignette=0.55, curve=0.14, dim=DIM)
    film = Film(dur, fps=30, look=look)
    wb = WallBoard()
    film.items[film.items.index(film.board)] = wb
    film.board = wb
    kit.use_look("wall")
    film.fade_in, film.fade_out = 0.0, 0.0                         # the last frame IS the first frame
    film.room_tone = [[0, dur]]
    add = film.add
    res = doc.res()
    film._frames = []
    geo = {}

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
        elif anchor == "bottom":
            cy = y1 - (BOT_F - 0.5) * FH / z
        film.cam(t, cx, cy, z, rot)
        lx, ly = light or ((x0 + x1) / 2, (y0 + y1) / 2)
        film.focus(t, lx, ly, radius or 0.55 * FH / z, strength)
        return z

    def ch(font, size):
        return cap_h(res, font, size)

    def spray(text, x, y, size, t=-5.0, **k):
        return add(Spray(text, x, y, size, t, **k))

    # ============================================================ A  HOOK + THE PILE (left column, top)
    A0 = 0.0
    LX0, LX1 = XL - CW / 2, XL + CW / 2
    s_top = fit(res, f"S&P 500 · {F.DATE_TXT}", CW, "spray", 0.01, cap=470)
    y_top = A0 + 100 + ch("spray", s_top)
    s_fig = fit(res, F.TOP10_TXT, CW * 0.86, "spray", 0.01, cap=1180)
    y_fig = y_top + 0.30 * s_fig + ch("spray", s_fig)
    s_slot = 300.0
    slot_txt = {"real": f"= 10 OF ITS {F.N_TXT} COMPANIES", "equal": f"IF ALL {F.N_TXT} WEIGHED THE SAME",
                "fund": "= 10 GIANTS IN YOUR FUND", "still": f"STILL {F.N_TXT} COMPANIES · NOT EQUAL WEIGHTS"}
    s_slot = min(s_slot, min(fit(res, v, CW, "spray", 0.01) for v in slot_txt.values() if "STILL" not in v))
    y_slot = y_fig + 190 + ch("spray", s_slot)
    y_rt = y_slot + 240                                   # stanchion tops
    y_pt = y_rt + 260                                     # the pile's highest bark
    PX0 = XL - st["W"] / 2
    y_floor = y_pt + st["H"]
    beam_h = 400.0
    A1 = y_floor + beam_h
    geo["A"] = (A0, A1)

    # times
    t2, t3 = L(2), L(3)
    t_all2, t_two2 = W(2, "all"), W(2, "two")
    t_wt3, t_val3 = W(3, "weighted"), W(3, "value")
    t_big4, t_slice4 = W(4, "Bigger"), W(4, "slice")
    t_apple5, t_eight5 = W(5, "Apple"), W(5, "eight")
    t_nv6, t_ms6, t_six6 = W(6, "En-vidia"), W(6, "Microsoft"), W(6, "six")
    t7 = L(7)
    t_names7 = [W(7, "Alphabet"), W(7, "Amazon"), W(7, "Broadcom"), W(7, "Meta"), W(7, "Tesla"), W(7, "Eli"), W(7, "Berkshire")]
    t11, t_fund11, t_giants11 = L(11), W(11, "fund"), W(11, "giants")
    t12, t_still12, t_not12 = L(12), W(12, "Still"), W(12, "not")
    t13 = L(13)

    # the sprayed hook: date line, the figure, the slot under it (the slot and the figure follow the pile's state)
    spray(f"S&P 500 · {F.DATE_TXT}", XL, y_top, s_top)
    fig0 = spray(F.TOP10_TXT, XL, y_fig, s_fig, rgb=ORANGE, t_out=t_all2 + 0.05, fade=0.2, drips=((0.12, 0.07), (0.63, 0.045)),
                 pulses=(W(1, "thirty") - 0.05,))
    spray(F.EQUAL_TXT, XL, y_fig, s_fig, t_two2 - 0.04, rgb=WHITE_P, q_from=t_all2 + 0.2, t_out=t_wt3 + 0.1, fade=0.2, gain=0.14)
    spray(F.TOP10_TXT, XL, y_fig, s_fig, t_val3 + 0.05, rgb=ORANGE, drips=((0.12, 0.07), (0.63, 0.045)), gain=0.14,
          pulses=(t_giants11,))
    spray(slot_txt["real"], XL, y_slot, s_slot, t_out=t_all2 + 0.05, fade=0.2)
    spray(slot_txt["equal"], XL, y_slot, s_slot, t_all2 + 0.15, t_out=t_wt3 + 0.1, fade=0.2)
    spray(slot_txt["real"], XL, y_slot, s_slot, t_val3 + 0.15, t_out=t_fund11 - 0.1, fade=0.2, sound=None)
    spray(slot_txt["fund"], XL, y_slot, s_slot, t_fund11, t_out=t_still12 - 0.1, fade=0.2)
    spray(slot_txt["still"], XL, y_slot, s_slot, t_still12, t_out=t13 + 0.4, fade=0.2, max_w=CW)
    spray(slot_txt["real"], XL, y_slot, s_slot, t13 + 0.7, sound=None)

    # the rack, its stencils, the pile
    add(Rack(PX0 - 10, PX0 + st["W"] + 10, y_rt, y_floor, beam_h, []))
    # the key to the picture, sprayed under the rack (below the frame-0 view; the camera shows it on lines 3-4)
    n1, n2 = "LOG END AREA = WEIGHT IN THE INDEX", f"TOP 10 TO SCALE · THE OTHER {F.N_OTHER_TXT} ILLUSTRATIVE"
    s_n1 = fit(res, n1, CW, "spray", 0.01, cap=250)
    s_n2 = fit(res, n2, CW * 0.95, "spraym", 0.01, cap=175)
    y_n1 = A1 + 170 + ch("spray", s_n1)
    y_n2 = y_n1 + 0.4 * s_n2 + ch("spraym", s_n2)
    spray(n1, XL, y_n1, s_n1, t_wt3 - 0.05, t_out=t_apple5 - 0.35, fade=0.3)
    spray(n2, XL, y_n2, s_n2, t_wt3 + 0.25, t_out=t_apple5 - 0.35, fade=0.3, font="spraym", alpha=0.85, sound=None)
    A1n = y_n2 + 60
    ten = {l["name"]: l for l in st["logs"] if l["name"]}
    labels = {}
    order7 = ["Alphabet", "Amazon", "Broadcom", "Meta", "Tesla", "Eli Lilly", "Berkshire Hathaway"]
    for name, l in ten.items():
        r = l["r"]
        nm, wt = F.NAMES[name], F.W_TXT[name]
        ns = min(fit(res, nm, (1.8 if name == "Berkshire Hathaway" else 1.72) * r, "spraym", 0.01), 0.62 * r)
        ws = min(fit(res, wt, 1.25 * r, "spray", 0.01), 0.72 * r)
        if name == "Apple":
            tn, twt, qw = t_apple5, t_eight5 - 0.03, t_apple5 + 0.1
        elif name == "Nvidia":
            tn, twt, qw = t_nv6, t_six6 - 0.03, t_nv6 + 0.1
        elif name == "Microsoft":
            tn, twt, qw = t_ms6, t_six6 + 0.06, t_ms6 + 0.1
        else:
            tn = t_names7[order7.index(name)] - 0.02
            twt, qw = tn + 0.12, None
        if name == "Apple":
            hide = t_nv6 - 0.2
        elif name in ("Nvidia", "Microsoft"):
            hide = t7 - 0.05
        elif name in ("Amazon", "Broadcom"):
            hide = t_names7[2] + 0.32
        else:
            hide = None
        labels[l["rank"]] = dict(name=nm, weight=wt, ns=ns, ws=ws, t_name=tn, t_w=twt, q_w=qw, hide=hide, back=t11 + 0.15)
    pile = add(Pile(st, PX0, y_pt, eq=(t_all2, t_wt3), dim=(t_fund11 - 0.1, t_still12 - 0.05), ripple=t_still12 + 0.05,
                    labels=labels, t_lab_out=t13 + 0.3, pulses=(W(1, "Ten"), t_big4 + 0.02, t_giants11, W(14, "ten"))))

    def wx(name):
        return PX0 + ten[name]["x"]

    def wy(name):
        return y_pt + ten[name]["y"]

    boxA = (XL - 2000, A0 - 40, XL + 2000, A1 + 40)

    def a_key(t, k=1.0, rot=-0.3, strength=0.22):
        return frame(t, *boxA, rot=rot, k=k, strength=strength, light=(XL, (A0 + A1) / 2 + 400))

    zA = a_key(0.0)
    a_key(W(1, "thirty") + 0.3, k=1.015, rot=-0.22)
    a_key(E(1) + 0.02, k=1.03, rot=-0.14, strength=0.24)

    # B starts below what A's frame shows down to the caption band (65.5 %): the loop's last frame = frame 0
    zA_ = min(1.0, (RIGHT_F - LEFT_F) * FW / (boxA[2] - boxA[0]), (BOT_F - TOP_F) * FH / (boxA[3] - boxA[1]))
    a_bottom = (boxA[1] + boxA[3]) / 2 + (0.5 - (TOP_F + BOT_F) / 2) * FH / zA_ + (0.66 - 0.5) * FH / zA_

    # ============================================================ B  EVERY $100 (left column, below A)
    t8, t9 = L(8), L(9)
    t_hun8, t_38_8, t_50_8, t_ten8 = W(8, "hundred"), W(8, "thirty-eight"), W(8, "fifty"), W(8, "ten")
    t_four9, t_rest9 = W(9, "four"), W(9, "rest")
    B0 = max(A1n + GAP, a_bottom + 150)
    hb1, hb2 = "EVERY $100 IN AN", "S&P 500 FUND"
    s_bh = min(fit(res, hb1, CW, "spray", 0.01, cap=560), fit(res, hb2, CW, "spray", 0.01, cap=560))
    y_bh1 = B0 + 100 + ch("spray", s_bh)
    y_bh = y_bh1 + 0.28 * s_bh + ch("spray", s_bh)
    spray(hb1, XL, y_bh1, s_bh, t8 - 0.3)
    spray(hb2, XL, y_bh, s_bh, t8 - 0.15, sound=None)
    d_log = 1080.0
    yc_log = y_bh + 380 + d_log / 2
    logB = add(SideLog(LX0 + 60, yc_log, CW - 120, d_log, round(F.top10, 1) / 100, t_38_8 - 0.05, t_50_8 - 0.02))
    s_100 = 600.0
    spray(F.HUNDRED, XL + 250, yc_log + ch("spray", s_100) / 2, s_100, t_hun8 - 0.05, t_out=t_50_8 + 0.05, fade=0.2)
    xcut = logB.x_cut()
    s_val = min(700.0, fit(res, F.TOP10_USD, (xcut - LX0) - 120, "spray", 0.01), fit(res, F.REST_USD, (LX1 - xcut) * 0.9, "spray", 0.01))
    y_lab1 = yc_log + d_log / 2 + logB.bracket_drop + 170 + ch("spray", s_val)
    xl_c = (LX0 + xcut) / 2 - 20
    xr_c = (xcut + LX1) / 2 + 40
    spray(F.TOP10_USD, xl_c, y_lab1, s_val, t_50_8 + 0.02, rgb=ORANGE, q_from=t_38_8, gain=0.14)
    s_lab = 420.0
    y_lab2 = y_lab1 + 0.3 * s_lab + ch("spray", s_lab)
    spray("TOP 10", xl_c, y_lab2, s_lab, t_ten8 - 0.03)
    spray(F.REST_USD, xr_c, y_lab1, s_val, t_rest9 - 0.03, q_from=t9, gain=0.14)
    spray(f"OTHER {F.N_OTHER_TXT}", xr_c, y_lab2, s_lab, t_four9 - 0.03)
    B1 = y_lab2 + 120
    geo["B"] = (B0, B1)
    boxB = (LX0 - 120, B0 - 40, LX1 + 120, B1 + 40)

    # ============================================================ C  THE TWIST (right column, beside B)
    t10 = L(10)
    t_apple10, t_out10, t_two10, t_comb10 = W(10, "Apple"), W(10, "outweighs"), W(10, "two"), W(10, "combined")
    RX0, RX1 = XR - CW / 2, XR + CW / 2
    C0 = B0 - 200
    y_beam = C0 + 450
    add(Beam(RX0 - 80, RX1 + 80, y_beam, 220.0))
    xs_l, xs_r = XR - 930, XR + 930
    KC = 1.42
    sc_l = add(CraneScale(xs_l, y_beam + 220, "apple", F.TOP10["Apple"], t_apple10 - 0.05, R=380.0, st=st, apple=ten["Apple"], k=KC))
    sc_r = add(CraneScale(xs_r, y_beam + 220, "bundle", F.SMALLEST_SUM, t_two10 - 0.05, R=380.0, st=st, apple=ten["Apple"], k=KC))
    # Apple's log on the scale carries its marker writing, like in the pile
    y_lowest = max(sc_l.y_load + sc_l.r_load, sc_r.y_load + sc_r.r_load)
    s_c1 = min(420.0, fit(res, f"{F.N_SMALL_TXT} SMALLEST", 1660, "spray", 0.01))
    s_c2 = min(700.0, fit(res, F.W_TXT["Apple"], 1400, "spray", 0.01))
    yc1 = y_lowest + 230 + ch("spray", s_c1)
    yc2 = yc1 + 0.32 * s_c1 + ch("spray", s_c1)
    yc3 = yc2 + 0.3 * s_c2 + ch("spray", s_c2)
    spray("APPLE", xs_l, yc1, s_c1, t_apple10)
    spray("ALONE", xs_l, yc2, s_c1, W(10, "alone"))
    spray(F.W_TXT["Apple"], xs_l, yc3, s_c2, t_out10, rgb=ORANGE, gain=0.14)
    spray(f"{F.N_SMALL_TXT} SMALLEST", xs_r, yc1, s_c1, t_two10)
    spray("COMBINED", xs_r, yc2, s_c1, t_comb10 - 0.03)
    spray(F.SMALL_TXT, xs_r, yc3, s_c2, t_comb10 + 0.05, q_from=t_two10 + 0.1, gain=0.14)
    add(Chevron(XR, yc3 - ch("spray", s_c2) * 0.5, ch("spray", s_c2) * 0.62, t_comb10 + 0.45))
    C1 = yc3 + 120
    geo["C"] = (C0, C1)
    boxC = (RX0 - 120, C0 - 40, RX1 + 120, C1 + 40)
    apple_lab = labels[ten["Apple"]["rank"]]

    class ScaleInk(Item):
        z = 52

        def __init__(self):
            super().__init__(t_apple10 + 0.2, None, None, False)

        def bounds(self, r_):
            return skia.Rect.MakeLTRB(xs_l - 700, sc_l.y_load - 700, xs_l + 700, sc_l.y_load + 900)

        def draw(self, c, r_, t):
            u = t - sc_l.t_load
            dy = -260 * (1 - ease_out_cubic(clamp(u / 0.22))) + 34 * math.exp(-5 * u) * math.sin(14 * u) if u < 1.6 else 0.0
            x, y, r = xs_l, sc_l.y_load + dy, ten["Apple"]["r"] * KC
            ns, ws = apple_lab["ns"] * KC, apple_lab["ws"] * KC
            chn, chw = cap_h(r_, "spraym", ns), cap_h(r_, "spray", ws)
            g = 0.14 * r
            top = y - (chn + g + chw) / 2
            dtext(c, r_, apple_lab["name"], x, top + chn, ns, "spraym", paint(INK, 0.93), 0.01, "center")
            dtext(c, r_, apple_lab["weight"], x, top + chn + g + chw, ws, "spray", paint(INK, 0.93), 0.01, "center")
    add(ScaleInk())

    # ============================================================ D  THE CHECK (right column, beside A)
    t_check13, t_top13, t_even13 = W(13, "Check"), W(13, "top"), W(13, "evenly")
    D0 = A0 + 200
    s_dh = fit(res, "THE CHECK", CW, "spray", 0.01, cap=620)
    y_dh = D0 + 100 + ch("spray", s_dh)
    spray("THE CHECK", XR, y_dh, s_dh, t13 - 0.3)
    tw_ = 3300.0
    ty0 = y_dh + 260
    m_ = 110.0
    pl = XR - tw_ / 2 + m_
    yy = ty0 + 300
    rows = []
    s_f0, s_f1, s_fr, s_ft = 170.0, 340.0, 185.0, 320.0
    yy += 100 + ch("lab", s_f0)
    rows.append(("text", "TALLY SHEET", s_f0, "lab", yy, "left", 150))
    yy += 0.5 * s_f1 + ch("labb", s_f1)
    rows.append(("text", "YOUR FUND", s_f1, "labb", yy, "left", 150))
    rows.append(("head_tick", "", 0, "", yy - 60, "", pl + 150 + tw(res, "YOUR FUND", s_f1, "labb", 0.03) + 260))
    yy += 0.28 * s_f1 + ch("labb", s_f1)
    rows.append(("text", "TOP 10 HOLDINGS", s_f1, "labb", yy, "left", 150))
    yy += 120
    for i in range(10):
        yy += 215
        rows.append(("rule", str(i + 1), s_fr, "lab", yy, "", 300))
    yy += 200 + ch("labb", s_ft)
    rows.append(("text", "TOP 10 TOGETHER =", s_ft, "labb", yy, "left", 150))
    yy += 0.55 * s_ft + ch("labb", s_ft)
    x_b0 = pl + 150
    rows.append(("blank", "", 0, "", yy + 10, "", (x_b0, x_b0 + 760)))
    rows.append(("text", "% OF THE FUND", s_ft, "labb", yy, "left", 150 + 820))
    th_ = yy - ty0 + 330
    tally = add(Tally(XR, ty0, tw_, th_, rows, t13 - 0.2, t_check13 + 0.05, t_top13 + 0.1, t_even13))
    y_total = yy
    D1 = ty0 + th_ + 60
    geo["D"] = (D0, D1)
    boxD = (RX0 - 120, D0 - 40, RX1 + 120, D1 + 40)

    # ============================================================ camera
    # line 2: the cord; line 3: back; line 4: into the pile
    a_key(t2 + 0.25, k=1.04, rot=0.1, strength=0.26)
    a_key(t_two2 + 0.3, k=1.05, rot=0.18, strength=0.26)
    a_key(t3 + 0.2, k=1.03, rot=0.05, strength=0.26)
    a_key(t_val3 + 0.4, k=1.04, rot=-0.08, strength=0.26)
    boxP = (PX0 - 260, y_pt - 150, PX0 + st["W"] + 260, A1n + 40)
    frame(t_big4 + 0.35, *boxP, rot=-0.2, strength=0.3, anchor="top")
    frame(E(4) + 0.05, *boxP, rot=-0.25, k=1.025, strength=0.3, anchor="top")
    # line 5: Apple
    xa, ya, ra = wx("Apple"), wy("Apple"), ten["Apple"]["r"]
    frame(t_apple5 + 0.15, xa - ra - 520, ya - ra - 420, xa + ra + 520, ya + ra + 60, rot=0.25, strength=0.36, zmax=1.45, anchor="bottom")
    frame(E(5) + 0.02, xa - ra - 520, ya - ra - 420, xa + ra + 520, ya + ra + 60, rot=0.3, k=1.03, strength=0.36, zmax=1.45, anchor="bottom")
    # line 6: Nvidia and Microsoft
    xn, yn, rn = wx("Nvidia"), wy("Nvidia"), ten["Nvidia"]["r"]
    xm, ym, rm = wx("Microsoft"), wy("Microsoft"), ten["Microsoft"]["r"]
    box6 = (xn - rn - 140, min(yn - rn, ym - rm) - 260, xm + rm + 140, max(yn + rn, ym + rm) + 60)
    frame(t_nv6 + 0.1, *box6, rot=-0.15, strength=0.34, zmax=1.4, anchor="bottom")
    frame(E(6) + 0.02, *box6, rot=-0.2, k=1.02, strength=0.34, zmax=1.4, anchor="bottom")
    # line 7: the staircase of the ten, two groups
    g1 = ["Alphabet", "Amazon", "Broadcom"]
    g2 = ["Meta", "Tesla", "Eli Lilly", "Berkshire Hathaway"]

    def gbox(names, mx, my):
        return (min(wx(n) - ten[n]["r"] for n in names) - mx, min(wy(n) - ten[n]["r"] for n in names) - my,
                max(wx(n) + ten[n]["r"] for n in names) + mx, max(wy(n) + ten[n]["r"] for n in names) + my)
    box71 = gbox(g1, 120, 160)
    box72 = gbox(g2, 100, 220)
    box72 = (box72[0], box72[1], box72[2] + 10, box72[3])
    frame(t7 + 0.15, *box71, rot=0.2, strength=0.36, zmax=1.5, anchor="center")
    frame(t_names7[2] + 0.25, *box71, rot=0.25, k=1.02, strength=0.36, zmax=1.5, anchor="center")
    frame(t_names7[3] - 0.06, *box72, rot=0.1, strength=0.38, zmax=1.85, anchor="center")
    frame(E(7) + 0.02, *box72, rot=0.05, k=1.02, strength=0.38, zmax=1.85, anchor="center")
    # lines 8-9: B
    frame(t8 + 0.3, *boxB, rot=-0.15, strength=0.3, anchor="center")
    frame(t_50_8 + 0.5, *boxB, rot=-0.08, k=1.015, strength=0.3, anchor="center")
    frame(t9 + 0.4, *boxB, rot=0.0, k=1.02, strength=0.3, anchor="center")
    frame(E(9) + 0.05, *boxB, rot=0.05, k=1.03, strength=0.3, anchor="center")
    # line 10: C
    frame(t10 + 0.3, *boxC, rot=0.15, strength=0.3, anchor="center")
    frame(t_two10 + 0.4, *boxC, rot=0.1, k=1.012, strength=0.3, anchor="center")
    frame(E(10) - 0.12, *boxC, rot=0.06, k=1.025, strength=0.3, anchor="center")
    # lines 11-12: A again, wide
    a_key(t11 + 0.35, k=1.0, rot=-0.15, strength=0.2)
    a_key(t12 + 0.1, k=1.02, rot=-0.05, strength=0.2)
    a_key(E(12) + 0.05, k=1.035, rot=0.05, strength=0.2)
    # line 13: D
    frame(t13 + 0.3, *boxD, rot=0.15, strength=0.3, anchor="center")
    frame(t_top13 + 0.3, *boxD, rot=0.1, k=1.015, strength=0.3, anchor="center")

    # ============================================================ the loop: left onto the frame-0 key of A
    hold0 = math.ceil((dur - 0.6) * 30) / 30
    t_A = min(hold0 - 0.06, L(14) + 1.05)
    t_back = E(13) + 0.12
    frame(t_back, *boxD, rot=0.08, k=1.03, strength=0.3, anchor="center")
    a_key(t_A, k=1.0, rot=-0.3)

    def wob(t):
        hx = 7 * math.sin(t * 0.83 + 1.3) + 4 * math.sin(t * 1.71 + 0.2) + 2.5 * math.sin(t * 3.3)
        hy = 6 * math.sin(t * 0.67 + 2.1) + 3.5 * math.sin(t * 1.93 + 1.1) + 2 * math.sin(t * 2.9 + 0.5)
        hr = 0.12 * math.sin(t * 0.51 + 0.4) + 0.05 * math.sin(t * 1.37)
        return hx, hy, hr
    k0 = [k for k in film.cam_keys if k[0] == 0.0][0]
    # between arriving on A and the frame-0 hold: a slow drift, ending exactly on the frame-0 key
    w0 = wob(0.0)
    n0 = int(math.ceil((dur - 0.6) * 30))
    hold = [n / 30 for n in range(n0, int(math.floor(dur * 30)) + 1)] + [dur]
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
    assert t_A < hold[0] - 0.05, ("no room for the loop", t_A, hold[0])
    add(Band(film, 0.655, 0.012, top=False))                       # clean from 65.5 % down: the fixed line and
    add(Band(film, 0.066, 0.016, top=True))                        # the captions sit on the plain wall
    add(Disclaimer(F.DISCLAIMER_TXT))
    # score-like moments
    film.cue("impact", t_two2 + 0.02, 0.26)
    film.cue("impact", t_eight5 + 0.02, 0.24)
    film.cue("impact", t_50_8 + 0.02, 0.3)
    film.cue("impact", t_comb10 + 0.05, 0.32)
    film.cue("riser", t_two10 - 1.2, 0.2, dur=1.4)
    # whooshes on the camera's whips, a little early and soft, so none sits on the first word of a line (in the
    # first mix a full-level whoosh at the C -> A whip turned line 11's "So" into "though" for Whisper)
    film.auto_whoosh = False
    n, i, last = int(dur * 30), 0, -9.0
    while i < n:
        t = i / 30
        if film.screen_speed(t) > 90 and t - last > 1.4:
            j, peak = i, 0.0
            while j < n and film.screen_speed(j / 30) > 60:
                peak = max(peak, film.screen_speed(j / 30)); j += 1
            film.cue("whoosh", round(max(0.0, t - 0.22), 3), round(min(0.42, 0.2 + peak / 900), 2))
            last = t; i = j
        i += 1
    film._zA = zA
    film._layout = geo
    film._timing_report = T.report()
    _ = (fig0, pile, tally, logB)
    return film
