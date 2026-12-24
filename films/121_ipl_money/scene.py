"""121 HOW DOES THE IPL MAKE MONEY?  Vertical Short (1080x1920) on this film's own board, THE OLD SCOREBOARD
(make_board.py): the face of a hand-operated cricket scoreboard at dusk, timber boards painted deep scoreboard green.

  SIGN-WRITING    fixed labels painted in cream enamel, a little worn; a label that must land on a word is painted
                  on with a brush wipe from the left
  NUMBER PLATES   every figure hangs on dark steel plates, one per digit, in slots cut in the board. Until the voice
                  says the figure the slots are EMPTY (two brass hooks in a dark opening: the placeholder); on the
                  word every plate of the figure drops in from behind together, bounces on its hooks and swings to
                  rest. The currency sign and the unit (₹ / $, CR / B / M) are painted beside the slots.
  NAME BOARDS     cream slats that slide along steel rails and knock home (IPL, TATA IPL, BCCI, TEAMS, ...)
  FLAPS           hinged boards that flip over from blank to their words
  WINDOWS         the operator's windows: a plank shutter slides up on a credited photo
  TALLY PLATES    two rows of blank plates hung one by one are the bar chart (one plate = ₹2,000 crore, to scale)
  BULBS           marquee bulbs round the hook and the lesson

Remake of 057_ipl_money: every figure comes from facts.py (the old spec's constants and asserts, plus checks of
every string shown); script.json fact_notes maps them line by line. No logos: team, league and sponsor names are
plain lettering.

    left column (x = XL, going down)               right column (x = XR, read going UP)
    A  HOOK (frame 0, line 1 and the loop)         H  THE LESSON (11, 12)
    B  IPL + stadium window (2)                    G  ONE TEAM: Royal Challengers Bengaluru (10)
    C  ₹48,390 CR + tally rows (3, 4)              F  THE TWIST: TV + streaming, Tata -> BCCI -> teams (8, 9)
    D  WHY? + crowd window (5)                     E  TITLE SPONSOR: Tata (6, 7)

Camera: down the left column A -> B -> C -> D, right to E, up to F (pull back over the whole flow on 9), up to G and
H; on line 13 every panel lights again, the camera pulls back over the whole scoreboard (its header asks the
title's question) and pushes left into the frame-0 key of A. The last 0.6 s hold the frame-0 key frame by frame,
so the Short loops on the same picture.

World units are 4K px at zoom 1; a vertical frame at zoom z shows 3840/z x 6827/z. Every panel is framed between
8.5 % and 64.5 % of the height and between 6 % and 86 % of the width; Band redraws the plain board below 65.5 % and
above 6.6 % (the captions, the fixed source line and the player's icons sit on plain board).
"""
import math
import pathlib
import re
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
from engine import (SAMPLING, Board, Film, Item, ease_in_out, ease_out_cubic, paint, ramp,  # noqa: E402
                    text_width)

# ------------------------------------------------------------------ the look
CREAM = (240, 232, 210)          # sign-writer's enamel
GOLD = (255, 194, 66)            # money figures (saffron gold)
GOLD_FILL = (226, 160, 40)       # a gold-painted board
MUTE = (176, 202, 184)           # small notes (pale green-grey)
PLATE = (15, 26, 21)             # number-plate enamel
BOARD_CREAM = (234, 226, 203)    # a cream-painted name board
INK_G = (16, 48, 34)             # dark green lettering on cream boards
INK_D = (40, 24, 6)              # dark lettering on a gold board
FLAP = (12, 24, 19)              # flap boards
BG = (4, 8, 6)
DIM = (2, 5, 4)

XL, XR = -2450.0, 2450.0         # column centres
HW = 1650.0                      # half the content width
KL = 1790.0                      # half the keyline (panel border) width
FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.085, 0.645      # a framed panel sits between 8.5 % and 64.5 % of the height
LEFT_F, RIGHT_F = 0.06, 0.86     # ... and between 6 % and 86 % of the width
DROP = 0.085                     # a plate's fall from behind the slot lip (s)
SLIDE = 0.42                     # a name board's run along its rail (s)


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


def ca(rgb, a):
    return (int(rgb[0]), int(rgb[1]), int(rgb[2]), int(255 * max(0.0, min(1.0, a))))


def wear(c, res, rect, a, scale=640.0, ox=0.0, oy=0.0):
    """Knock chips and scratches out of what was drawn in the current layer (plate.png alpha)."""
    if a <= 0.01:
        return
    p = skia.Paint()
    p.setBlendMode(skia.BlendMode.kDstOut)
    p.setAlphaf(min(1.0, a))
    tile_rect(c, tex(res, "plate", 512), rect, scale, ox, oy, p)


def grime(c, res, rect, a, scale=640.0, rgb=(30, 26, 20), ox=0.0, oy=0.0):
    """Dark chips and scratches drawn over a painted surface (on a light board the chips show dark wood)."""
    if a <= 0.01:
        return
    p = skia.Paint()
    p.setColorFilter(skia.ColorFilters.Matrix([0, 0, 0, 0, rgb[0] / 255, 0, 0, 0, 0, rgb[1] / 255,
                                               0, 0, 0, 0, rgb[2] / 255, 0, 0, 0, a, 0]))
    tile_rect(c, tex(res, "plate", 512), rect, scale, ox, oy, p)


class It(Item):
    """Item with an AWAY window: away = (t_leave, t_back) dims it out from t_leave (the camera has moved on) and
    brings it back from t_back (the final pull-back over the whole board); t_back None = gone for good."""
    away = None

    def fade(self, t):
        k = 1.0 if self.t_out is None else 1 - ramp(t, self.t_out, 0.5)
        if self.away:
            t0, t1 = self.away
            if t >= t0:
                k *= ramp(t, t1, 0.3) if (t1 is not None and t >= t1) else 1 - ramp(t, t0, 0.4)
        return k


# ------------------------------------------------------------------ the board and the frame furniture
class ScoreBoard(Board):
    """The scoreboard face: make_board.py's tile drawn TILE x TILE world px, origin at 0, 0."""

    def __init__(self):
        super().__init__("board.png", tile=BOARD.TILE)

    def draw(self, c, res, t):
        tile_rect(c, tex(res, "board", 2048), res.view, BOARD.TILE)


class Band(Item):
    """Keeps a band of the frame clean: the plain board redrawn over the top (top=True: 0..y) or the bottom (y..1)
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
        tile_rect(c, tex(res, "board", 2048), res.view, BOARD.TILE)
        c.resetMatrix()
        g = skia.GradientShader.MakeLinear([skia.Point(*g0), skia.Point(*g1)], cols)
        mp = skia.Paint(); mp.setShader(g); mp.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(band, mp)
        c.restore(); c.restore()


class Disclaimer(Item):
    """The sources / not advice line, fixed to the frame just above the caption band, all film long."""
    z = 97

    def __init__(self, text, frac_y=0.687, size_frac=0.0158):
        super().__init__(-5.0, None, None, False)
        self.text, self.fy, self.fs = text, frac_y, size_frac

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, H = size.width(), size.height()
        c.save(); c.resetMatrix()
        fs = min(H * self.fs, fit(res, self.text, 0.76 * W, "note", 0.04))
        x, y = 0.46 * W, H * self.fy
        dtext(c, res, self.text, x, y, fs, "note", paint((0, 0, 0), 0.85, blur=fs * 0.25), 0.04, "center")
        dtext(c, res, self.text, x, y, fs, "note", paint((214, 226, 214), 0.92), 0.04, "center")
        c.restore()


# ------------------------------------------------------------------ sign-writing
class Sign(It):
    """Cream (or gold) enamel lettering painted on the boards, a little worn. y is the baseline. t_in > 0: it is
    painted on with a brush wipe from the left over dur."""
    z = 50

    def __init__(self, text, x, y, size, t_in=-5.0, rgb=CREAM, font="sign", align="center", track=0.02, max_w=None,
                 dur=0.4, sound="auto", gain=0.08, alpha=1.0, worn=0.5, t_out=None, z=None):
        super().__init__(t_in, t_out, z, True)
        self.text, self.x, self.y, self.size, self.rgb, self.font, self.align = text, x, y, size, rgb, font, align
        self.track, self.max_w, self.dur, self.alpha, self.worn = track, max_w, dur, alpha, worn
        self.sound = "marker" if sound == "auto" else sound
        self.gain = gain

    def cues(self):
        return [(self.sound, self.t_in, self.gain, {})] if (self.sound and self.t_in > 0) else []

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

    def top(self, res):
        return self.y - cap_h(res, self.font, self._size(res))

    def bounds(self, res):
        s = self._size(res)
        x0 = self.left(res)
        return skia.Rect.MakeLTRB(x0 - 200, self.y - s * 1.3 - 200, x0 + self.width(res) + 200, self.y + s * 0.4 + 200)

    def draw(self, c, res, t):
        a = self.alpha * self.fade(t)
        if a <= 0:
            return
        u = 1.0 if self.t_in <= 0 else ramp(t, self.t_in, self.dur)
        if u <= 0:
            return
        if u < 1 and any(ch.isdigit() for ch in self.text):         # a figure is never shown half painted:
            a *= ramp(t, self.t_in, 0.1)                            # it comes up whole, quickly
            u = 1.0
        size, f, tr = self._size(res), self.font, self.track
        w = tw(res, self.text, size, f, tr)
        x0 = self.x - w / 2 if self.align == "center" else self.x - w if self.align == "right" else self.x
        ch = cap_h(res, f, size)
        box = skia.Rect.MakeLTRB(x0 - size * 0.3, self.y - ch * 1.5 - size * 0.2, x0 + w + size * 0.3, self.y + size * 0.35)
        c.saveLayer(box, None)
        dtext(c, res, self.text, x0, self.y, size, f, paint(self.rgb, a), tr)
        wear(c, res, box, self.worn * 0.8, scale=max(380.0, size * 1.7), ox=x0 * 0.37, oy=self.y * 0.61)
        if u < 1:
            soft = max(60.0, size * 0.45)
            xe = x0 - soft + (w + 2 * soft) * ease_in_out(u)
            mp = lin(xe - soft, 0, xe, 0, [(0, 0, 0, 255), (0, 0, 0, 0)])
            mp.setBlendMode(skia.BlendMode.kDstIn)
            c.drawRect(box, mp)
        c.restore()


class Keyline(It):
    """A sign-writer's double rule painted round a panel, with small corner squares."""
    z = 30

    def __init__(self, x0, y0, x1, y1, rgb=CREAM, w=20.0, inner=52.0, alpha=0.8, t_out=None):
        super().__init__(-5.0, t_out, None, False)
        self.r = (x0, y0, x1, y1)
        self.rgb, self.w, self.inner, self.alpha = rgb, w, inner, alpha

    def bounds(self, res):
        x0, y0, x1, y1 = self.r
        return skia.Rect.MakeLTRB(x0 - 100, y0 - 100, x1 + 100, y1 + 100)

    def draw(self, c, res, t):
        a = self.alpha * self.fade(t)
        if a <= 0:
            return
        x0, y0, x1, y1 = self.r
        box = skia.Rect.MakeLTRB(x0 - 60, y0 - 60, x1 + 60, y1 + 60)
        c.saveLayer(box, None)
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), paint(self.rgb, a, stroke=self.w))
        i = self.inner
        c.drawRect(skia.Rect.MakeLTRB(x0 + i, y0 + i, x1 - i, y1 - i), paint(self.rgb, a * 0.85, stroke=self.w * 0.45))
        q = 70.0
        for cx, cy in ((x0, y0), (x1, y0), (x0, y1), (x1, y1)):
            c.drawRect(skia.Rect.MakeLTRB(cx - q / 2, cy - q / 2, cx + q / 2, cy + q / 2), paint(self.rgb, a))
        wear(c, res, box, 0.6, scale=520.0)
        c.restore()


# ------------------------------------------------------------------ number plates
class Plates(It):
    """Steel number plates hung on brass hooks in slots cut in the board, one plate per character ('.' and ','
    narrow). Before t_land the slots are empty (the placeholder); at t_land every plate drops in from behind the
    slot's top lip together, bounces on its hooks and swings to rest. nudge: times the hung plates are knocked and
    swing again (a hit on a spoken word)."""
    z = 55

    def __init__(self, chars, x, y_top, h, t_land=-5.0, rgb=CREAM, align="center", gain=0.24, seed=1, nudge=(),
                 t_out=None, z=None, sound=True):
        super().__init__(-5.0, t_out, z, True)
        self.chars, self.x, self.y_top, self.h, self.t_land, self.rgb, self.align = chars, x, y_top, h, t_land, rgb, align
        self.gain, self.nudge, self.sound = gain, tuple(nudge), sound
        rng = np.random.default_rng(seed)
        self.amp = [rng.uniform(1.4, 2.6) * (1 if rng.random() < 0.5 else -1) for _ in chars]
        self.ph = [rng.uniform(-0.4, 0.4) for _ in chars]
        self.gap = 0.05 * h
        self._paints = {}

    def pw(self, ch):
        return self.h * (0.27 if ch in ".," else 0.5)

    def width(self):
        return sum(self.pw(ch) for ch in self.chars) + self.gap * (len(self.chars) - 1)

    def left(self):
        w = self.width()
        return self.x - w / 2 if self.align == "center" else self.x - w if self.align == "right" else self.x

    def right(self):
        return self.left() + self.width()

    def slots(self):
        out, x = [], self.left()
        for ch in self.chars:
            p = self.pw(ch)
            out.append((x, p))
            x += p + self.gap
        return out

    def hooks(self, x0, p):
        return [x0 + p / 2] if p < 0.4 * self.h else [x0 + 0.27 * p, x0 + 0.73 * p]

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.left() - 0.3 * self.h, self.y_top - 0.4 * self.h, self.right() + 0.3 * self.h,
                                  self.y_top + 1.3 * self.h)

    def cues(self):
        out = []
        if self.sound and self.t_land > 0:
            out += [("stamp", self.t_land + DROP, self.gain, {}), ("click", self.t_land + DROP + 0.015, self.gain * 0.6, {})]
        for tn in self.nudge:
            out.append(("click", tn, self.gain * 0.5, {}))
        return out

    def _swing(self, i, t):
        """(y offset, rotation) of plate i at t (None: not hung yet)."""
        h = self.h
        if self.t_land > 0 and t < self.t_land:
            return None
        u = t - self.t_land if self.t_land > 0 else 99.0
        if u < DROP:
            return -0.7 * h * (1 - (u / DROP) ** 2), 0.0
        v = u - DROP
        yo = -0.035 * h * math.exp(-v * 18) * abs(math.sin(v * 34)) if v < 0.6 else 0.0
        rot = self.amp[i] * math.exp(-v * 4.0) * math.sin(2 * math.pi * 1.7 * v + self.ph[i]) if v < 2.5 else 0.0
        for tn in self.nudge:
            w = t - tn
            if 0 <= w < 1.6:
                rot += 0.7 * self.amp[i] * math.exp(-w * 3.5) * math.sin(2 * math.pi * 1.8 * w)
                yo += -0.02 * h * math.exp(-w * 16) * abs(math.sin(w * 30)) if w < 0.4 else 0.0
        return yo, rot

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        h, yt = self.h, self.y_top
        sl = self.slots()
        # the empty slots and their hooks' back plates
        for x0, p in sl:
            r = skia.Rect.MakeLTRB(x0 - 0.016 * h, yt - 0.03 * h, x0 + p + 0.016 * h, yt + 1.04 * h)
            c.drawRect(r, paint((1, 4, 3), 0.86 * a))
            c.drawRect(skia.Rect.MakeLTRB(r.left(), r.top(), r.right(), r.top() + 0.16 * h),
                       lin(0, r.top(), 0, r.top() + 0.16 * h, [ca((0, 0, 0), 0.6 * a), ca((0, 0, 0), 0)]))
            c.drawRect(skia.Rect.MakeLTRB(r.left(), r.bottom() - 0.014 * h, r.right(), r.bottom()), paint((86, 116, 96), 0.55 * a))
            c.drawRect(skia.Rect.MakeLTRB(r.left(), r.top(), r.left() + 0.01 * h, r.bottom()), paint((0, 0, 0), 0.5 * a))
        s_num = 0.58 * h / max(1e-6, cap_h(res, "plate", 1.0))
        base = yt + 0.82 * h
        for i, (x0, p) in enumerate(sl):
            sw = self._swing(i, t)
            if sw is None:
                continue
            yo, rot = sw
            cx, hy = x0 + p / 2, yt + 0.075 * h
            pr = skia.Rect.MakeLTRB(x0, yt, x0 + p, yt + h)
            rr = skia.RRect.MakeRectXY(pr, 0.035 * h, 0.035 * h)
            c.save()
            c.clipRect(skia.Rect.MakeLTRB(x0 - 0.2 * h, yt - 0.03 * h, x0 + p + 0.2 * h, yt + 1.4 * h))
            c.translate(0, yo)
            c.rotate(rot, cx, hy)
            sh = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0 + 0.02 * h, yt + 0.045 * h, x0 + p + 0.02 * h, yt + 1.045 * h),
                                       0.035 * h, 0.035 * h)
            c.drawRRect(sh, paint((0, 0, 0), 0.55 * a, blur=0.03 * h))
            lay = skia.Rect.MakeLTRB(x0 - 0.05 * h, yt - 0.05 * h, x0 + p + 0.05 * h, yt + 1.05 * h)
            c.saveLayer(lay, None)
            c.drawRRect(rr, lin(0, yt, 0, yt + h, [ca((30, 46, 38), a), ca(PLATE, a), ca((9, 17, 13), a)], [0.0, 0.45, 1.0]))
            ch = self.chars[i]
            dtext(c, res, ch, cx, base, s_num, "plate", paint(self.rgb, a), 0.0, "center")
            wear(c, res, lay, 0.55, scale=max(300.0, h * 0.9), ox=x0 * 0.71 + i * 97, oy=yt * 0.33)
            c.restore()
            c.drawRRect(rr, paint((74, 98, 84), 0.75 * a, stroke=0.014 * h))
            for hx in self.hooks(x0, p):
                c.drawCircle(hx, hy, 0.03 * h, paint((0, 0, 0), 0.9 * a))
            c.restore()
        for x0, p in sl:                                            # brass hook pins, in front of the plates
            for hx in self.hooks(x0, p):
                hy = yt + 0.075 * h
                c.drawCircle(hx + 0.006 * h, hy + 0.01 * h, 0.022 * h, paint((0, 0, 0), 0.5 * a, blur=0.008 * h))
                c.drawCircle(hx, hy, 0.02 * h, paint((176, 136, 66), a))
                c.drawCircle(hx - 0.006 * h, hy - 0.006 * h, 0.008 * h, paint((246, 220, 150), 0.8 * a))


class Tally(It):
    """A row of blank painted tally plates hung one by one along a steel rail: n plates (the last one cut to its
    fraction), each pw wide at pitch pw + gap, dropping in from t0, dt apart. The rail and its hooks run the
    whole length `rail` (world px) from x0."""
    z = 54

    def __init__(self, n, x0, y_top, pw, h, gap, t0, dt, rgb, rail, t_out=None, gain=0.12, seed=3, t_rail=-5.0):
        super().__init__(-5.0, t_out, None, True)
        self.t_rail = t_rail
        self.n, self.x0, self.y_top, self.pw, self.h, self.gap, self.t0, self.dt, self.rgb = n, x0, y_top, pw, h, gap, t0, dt, rgb
        self.rail, self.gain = rail, gain
        rng = np.random.default_rng(seed)
        self.amp = [rng.uniform(1.0, 2.2) * (1 if rng.random() < 0.5 else -1) for _ in range(int(math.ceil(n)) + 1)]

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, self.y_top - 400, self.x0 + self.rail + 200, self.y_top + self.h * 1.3)

    def end_x(self):
        return self.x0 + self.n * (self.pw + self.gap) - self.gap

    def cues(self):
        return [("ticks", self.t0, self.gain, {})] if self.t0 > 0 else []

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        h, yt, pw, pitch = self.h, self.y_top, self.pw, self.pw + self.gap
        ra = a * (1.0 if self.t_rail <= 0 else ramp(t, self.t_rail, 0.25))
        if ra <= 0:
            return
        a0, a = a, ra
        ry0, ry1 = yt - 0.11 * h, yt - 0.03 * h
        c.drawRect(skia.Rect.MakeLTRB(self.x0 - 60, ry0 + 14, self.x0 + self.rail + 60, ry1 + 22), paint((0, 0, 0), 0.5 * a, blur=14))
        c.drawRect(skia.Rect.MakeLTRB(self.x0 - 60, ry0, self.x0 + self.rail + 60, ry1),
                   lin(0, ry0, 0, ry1, [ca((168, 174, 170), a), ca((98, 104, 102), a), ca((52, 56, 56), a)]))
        nfull = int(math.floor(self.n + 1e-9))
        frac = self.n - nfull
        cnt = nfull + (1 if frac > 0.02 else 0)
        a = a0
        for k in range(cnt):
            tk = self.t0 + self.dt * k
            if self.t0 > 0 and t < tk:
                continue
            u = t - tk if self.t0 > 0 else 9.0
            w = pw * (frac if k == nfull else 1.0)
            x = self.x0 + k * pitch
            yo = -0.25 * h * (1 - min(1.0, u / 0.07)) ** 2
            al = a * min(1.0, u / 0.04)
            rot = self.amp[k] * math.exp(-u * 4.5) * math.sin(2 * math.pi * 1.9 * u) if u < 2 else 0.0
            c.save()
            c.translate(0, yo)
            c.rotate(rot, x + w / 2, yt)
            r = skia.Rect.MakeLTRB(x, yt, x + w, yt + h)
            c.drawRect(skia.Rect.MakeLTRB(x + 14, yt + 22, x + w + 14, yt + h + 22), paint((0, 0, 0), 0.5 * al, blur=16))
            c.saveLayer(skia.Rect.MakeLTRB(x - 10, yt - 10, x + w + 10, yt + h + 10), None)
            c.drawRect(r, lin(0, yt, 0, yt + h, [ca(tuple(min(255, v * 1.08) for v in self.rgb), al), ca(self.rgb, al),
                                                  ca(tuple(v * 0.74 for v in self.rgb), al)], [0.0, 0.5, 1.0]))
            grime(c, res, r, 0.55 * al, scale=420.0, rgb=(40, 30, 18), ox=x * 0.3 + k * 51)
            c.restore()
            c.drawRect(r, paint((0, 0, 0), 0.35 * al, stroke=6))
            c.restore()
        for k in range(cnt):                                         # the hooks along the rail
            hx = self.x0 + k * pitch + pw / 2
            c.drawCircle(hx, (ry0 + ry1) / 2, 15, paint((190, 150, 80), ra))


# ------------------------------------------------------------------ name boards, flaps, windows, bulbs, arrows
class NameBoard(It):
    """A painted name board (a long timber slat) that slides along its steel rail from `side` and knocks home.
    rail=False: a fixed board (the header fascia)."""
    z = 58

    def __init__(self, text, x, y_top, w, h, t_in=-5.0, size=None, font="sign", fill=BOARD_CREAM, ink=INK_G, side=-1,
                 rail=True, track=0.04, gain=0.2, t_out=None, z=None, bolts=True):
        super().__init__(-5.0, t_out, z, True)                     # the rail is there all along; the board slides
        self.t_in = -5.0
        self.t_slide = t_in
        self.text, self.x, self.y_top, self.w, self.h, self.size, self.font = text, x, y_top, w, h, size, font
        self.fill, self.ink, self.side, self.rail, self.track, self.gain, self.bolts = fill, ink, side, rail, track, gain, bolts

    def bounds(self, res):
        m = self.w * 1.3 + self.h if self.t_slide > 0 else self.w / 2 + self.h
        return skia.Rect.MakeLTRB(self.x - m, self.y_top - self.h * 0.5, self.x + m, self.y_top + self.h * 1.5)

    def cues(self):
        if self.t_slide > 0 and self.rail:
            return [("slide", self.t_slide - 0.02, self.gain * 0.8, {}), ("stamp", self.t_slide + SLIDE - 0.03, self.gain * 0.7, {})]
        return []

    def rect(self):
        return skia.Rect.MakeLTRB(self.x - self.w / 2, self.y_top, self.x + self.w / 2, self.y_top + self.h)

    def text_size(self, res):
        s = self.size or self.h * 0.62
        room = min(self.w * 0.86, self.w - 0.75 * self.h) if self.bolts else self.w * 0.86   # clear of the end bolts
        return min([s] + [fit(res, ln, room, self.font, self.track) for ln in self.text.split("|")])

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        h, w, yt = self.h, self.w, self.y_top
        x0, x1 = self.x - w / 2, self.x + w / 2
        m = 0.22 * h
        if self.rail:
            for ry0, ry1 in ((yt - 0.12 * h, yt - 0.015 * h), (yt + h + 0.015 * h, yt + h + 0.12 * h)):
                c.drawRect(skia.Rect.MakeLTRB(x0 - m, ry0 + 10, x1 + m, ry1 + 18), paint((0, 0, 0), 0.45 * a, blur=12))
                c.drawRect(skia.Rect.MakeLTRB(x0 - m, ry0, x1 + m, ry1),
                           lin(0, ry0, 0, ry1, [ca((176, 182, 178), a), ca((104, 110, 108), a), ca((50, 54, 54), a)]))
                for bx in np.linspace(x0 - m + 50, x1 + m - 50, max(2, int(w / 700) + 2)):
                    c.drawCircle(bx, (ry0 + ry1) / 2, 0.028 * h, paint((40, 44, 44), a))
                    c.drawCircle(bx - 3, (ry0 + ry1) / 2 - 3, 0.012 * h, paint((200, 204, 200), 0.6 * a))
            c.drawRect(skia.Rect.MakeLTRB(x0 - m, yt - 0.015 * h, x1 + m, yt + h + 0.015 * h), paint((1, 4, 3), 0.7 * a))
        xo = 0.0
        if self.t_slide > 0 and self.rail:
            u = ramp(t, self.t_slide, SLIDE)
            if u <= 0:
                return
            xo = self.side * (w + 2 * m) * (1 - ease_out_cubic(u))
            if u >= 1:
                v = t - self.t_slide - SLIDE
                xo += -self.side * 0.012 * w * math.exp(-v * 20) * math.sin(v * 45) if v < 0.4 else 0.0
        c.save()
        if self.rail:
            c.clipRect(skia.Rect.MakeLTRB(x0 - m, yt - h, x1 + m, yt + 2 * h))
        c.translate(xo, 0)
        r = self.rect()
        c.drawRect(skia.Rect.MakeLTRB(x0 + 16, yt + 24, x1 + 16, yt + h + 24), paint((0, 0, 0), 0.5 * a, blur=22))
        c.saveLayer(skia.Rect.MakeLTRB(x0 - 20, yt - 20, x1 + 20, yt + h + 20), None)
        c.drawRect(r, lin(0, yt, 0, yt + h, [ca(tuple(min(255, v * 1.05) for v in self.fill), a), ca(self.fill, a),
                                              ca(tuple(v * 0.8 for v in self.fill), a)], [0.0, 0.55, 1.0]))
        for k in range(1, 3):                                          # faint board joints along the slat
            yy = yt + h * k / 3
            c.drawRect(skia.Rect.MakeLTRB(x0, yy - 1.5, x1, yy + 1.5), paint((0, 0, 0), 0.08 * a))
        s = self.text_size(res)
        lines = self.text.split("|")
        capx = cap_h(res, self.font, s)
        lead = capx * 1.45
        base = yt + h / 2 + capx / 2 - lead * (len(lines) - 1) / 2
        for k, ln in enumerate(lines):
            dtext(c, res, ln, self.x, base + k * lead, s, self.font, paint(self.ink, a), self.track, "center")
        grime(c, res, r, 0.42 * a, scale=560.0, rgb=(60, 52, 40), ox=x0 * 0.4, oy=yt * 0.2)
        c.restore()
        c.drawRect(r, paint((0, 0, 0), 0.4 * a, stroke=8))
        if self.bolts:
            for bx in (x0 + 0.18 * h, x1 - 0.18 * h):
                c.drawCircle(bx, yt + h / 2, 0.045 * h, paint((60, 62, 58), a))
                c.drawCircle(bx - 0.012 * h, yt + h / 2 - 0.012 * h, 0.018 * h, paint((210, 210, 200), 0.6 * a))
        c.restore()


class Flap(It):
    """A board on a horizontal centre pivot: blank until t_in, then it flips over to show its words."""
    z = 57

    def __init__(self, text, x, y_top, w, h, t_in, size=None, font="signs", fill=FLAP, ink=CREAM, track=0.03,
                 gain=0.16, t_out=None, z=None):
        super().__init__(-5.0, t_out, z, True)
        self.text, self.x, self.y_top, self.w, self.h, self.size, self.font = text, x, y_top, w, h, size, font
        self.fill, self.ink, self.track, self.gain, self.t_flip = fill, ink, track, gain, t_in

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w / 2 - 200, self.y_top - 200, self.x + self.w / 2 + 200, self.y_top + self.h + 200)

    def cues(self):
        return [("click", self.t_flip, self.gain, {}), ("click", self.t_flip + 0.24, self.gain * 0.8, {})] if self.t_flip > 0 else []

    def text_size(self, res):
        s = self.size or self.h * 0.6
        return min(s, fit(res, self.text, self.w * 0.88, self.font, self.track))

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        h, w, yt = self.h, self.w, self.y_top
        x0, x1 = self.x - w / 2, self.x + w / 2
        cy = yt + h / 2
        u = 1.0 if self.t_flip <= 0 else ramp(t, self.t_flip, 0.26)
        sc = abs(math.cos(math.pi * u))
        front = u >= 0.5
        c.drawRect(skia.Rect.MakeLTRB(x0 - 0.04 * h, yt - 0.04 * h, x1 + 0.04 * h, yt + 1.04 * h), paint((1, 4, 3), 0.75 * a))
        c.save()
        c.translate(0, cy); c.scale(1.0, max(0.02, sc)); c.translate(0, -cy)
        r = skia.Rect.MakeLTRB(x0, yt, x1, yt + h)
        c.saveLayer(skia.Rect.MakeLTRB(x0 - 10, yt - 10, x1 + 10, yt + h + 10), None)
        shade = 0.55 + 0.45 * sc
        c.drawRect(r, lin(0, yt, 0, yt + h, [ca(tuple(v * 1.6 * shade for v in self.fill), a), ca(tuple(v * shade for v in self.fill), a)]))
        if front:
            s = self.text_size(res)
            base = cy + cap_h(res, self.font, s) / 2
            dtext(c, res, self.text, self.x, base, s, self.font, paint(tuple(v * (0.6 + 0.4 * sc) for v in self.ink), a), self.track, "center")
        wear(c, res, r, 0.4, scale=500.0, ox=x0 * 0.5, oy=yt * 0.5)
        c.restore()
        c.drawRect(r, paint((84, 110, 94), 0.55 * a, stroke=10))
        c.restore()
        for px in (x0 - 0.02 * h, x1 + 0.02 * h):
            c.drawCircle(px, cy, 0.05 * h, paint((176, 136, 66), a))


class Window(It):
    """An operator's window in the scoreboard: a bare-timber frame round an opening that shows a credited photo
    (cropped to the opening inside `crop`); a plank shutter slides up out of the way at t_open."""
    z = 45

    def __init__(self, key, x, y_top, w, h, t_open, meta, crop=(0, 0, 1, 1), focus=(0.5, 0.5), fw=120.0, gain=0.24,
                 t_out=None):
        super().__init__(-5.0, t_out, None, True)
        self.key, self.x, self.y_top, self.w, self.h, self.t_open, self.fw, self.gain = key, x, y_top, w, h, t_open, fw, gain
        iw, ih = meta[key]["w"], meta[key]["h"]
        l, tp, r, b = crop
        cw, chh = (r - l) * iw, (b - tp) * ih
        ba = w / h
        if cw / chh > ba:
            nw = chh * ba / iw
            cx = l + (r - l) * focus[0]
            l2 = min(r - nw, max(l, cx - nw / 2))
            self.src = (l2, tp, l2 + nw, b)
        else:
            nh = cw / ba / ih
            cy = tp + (b - tp) * focus[1]
            t2 = min(b - nh, max(tp, cy - nh / 2))
            self.src = (l, t2, r, t2 + nh)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w / 2 - 300, self.y_top - 300, self.x + self.w / 2 + 300, self.y_top + self.h + 400)

    def cues(self):
        return [("slide", self.t_open, self.gain, {}), ("click", self.t_open + 0.55, self.gain * 0.6, {})] if self.t_open > 0 else []

    def opening(self):
        return skia.Rect.MakeLTRB(self.x - self.w / 2, self.y_top, self.x + self.w / 2, self.y_top + self.h)

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        op = self.opening()
        fw = self.fw
        outer = skia.Rect.MakeLTRB(op.left() - fw, op.top() - fw, op.right() + fw, op.bottom() + fw * 1.4)
        c.drawRect(skia.Rect.MakeLTRB(outer.left() + 20, outer.top() + 30, outer.right() + 20, outer.bottom() + 30),
                   paint((0, 0, 0), 0.5 * a, blur=30))
        # the frame: weathered bare timber
        c.saveLayer(outer, None)
        wp = skia.Paint(); wp.setAlphaf(a)
        tile_rect(c, tex(res, "wood", 1024), outer, 900.0, op.left(), op.top(), wp)
        c.drawRect(outer, paint((60, 54, 44), 0.25 * a))
        c.restore()
        c.drawRect(skia.Rect.MakeLTRB(outer.left(), outer.top(), outer.right(), outer.top() + 8), paint((200, 192, 176), 0.4 * a))
        c.drawRect(skia.Rect.MakeLTRB(outer.left(), op.bottom() + 4, outer.right(), op.bottom() + 20), paint((210, 200, 182), 0.35 * a))
        c.drawRect(skia.Rect.MakeLTRB(op.left() - 10, op.top() - 10, op.right() + 10, op.bottom() + 10), paint((0, 0, 0), 0.8 * a))
        # the photo through the opening
        img = res.image(self.key)
        W_, H_ = img.width(), img.height()
        l, tp, r, b = self.src
        src = skia.Rect.MakeLTRB(l * W_, tp * H_, r * W_, b * H_)
        ip = skia.Paint(AntiAlias=True); ip.setAlphaf(a)
        c.save(); c.clipRect(op)
        c.drawImageRect(img, src, op, SAMPLING, ip)
        c.drawRect(skia.Rect.MakeLTRB(op.left(), op.top(), op.right(), op.top() + 0.12 * self.h),
                   lin(0, op.top(), 0, op.top() + 0.12 * self.h, [ca((0, 0, 0), 0.55 * a), ca((0, 0, 0), 0)]))
        c.drawRect(skia.Rect.MakeLTRB(op.left(), op.top(), op.left() + 0.03 * self.w, op.bottom()),
                   lin(op.left(), 0, op.left() + 0.03 * self.w, 0, [ca((0, 0, 0), 0.45 * a), ca((0, 0, 0), 0)]))
        # the shutter
        u = 1.0 if self.t_open <= 0 else ease_in_out(ramp(t, self.t_open, 0.55))
        if u < 1:
            sb = op.top() + self.h * (1 - u)
            sr = skia.Rect.MakeLTRB(op.left(), op.top(), op.right(), sb)
            c.drawRect(skia.Rect.MakeLTRB(op.left(), sb, op.right(), sb + 60), lin(0, sb, 0, sb + 60, [ca((0, 0, 0), 0.6 * a), ca((0, 0, 0), 0)]))
            c.save(); c.clipRect(sr)
            sp = skia.Paint(); sp.setAlphaf(a)
            sp.setColorFilter(skia.ColorFilters.Matrix([1.08, 0, 0, 0, 0.01, 0, 1.08, 0, 0, 0.01, 0, 0, 1.08, 0, 0.01, 0, 0, 0, 1, 0]))
            tile_rect(c, tex(res, "board", 2048), skia.Rect.MakeLTRB(op.left(), sb - self.h - 10, op.right(), sb), BOARD.TILE,
                      op.left() + 333, sb - self.h + 77, sp)
            for k in range(1, 6):                                        # the shutter's own plank joints
                yj = sb - self.h * k / 6
                c.drawRect(skia.Rect.MakeLTRB(op.left(), yj - 5, op.right(), yj + 3), paint((0, 0, 0), 0.55 * a))
                c.drawRect(skia.Rect.MakeLTRB(op.left(), yj + 3, op.right(), yj + 7), paint((90, 120, 100), 0.35 * a))
            c.restore()
            c.drawRect(skia.Rect.MakeLTRB(op.left(), sb - 26, op.right(), sb), paint((0, 0, 0), 0.4 * a))
            hx0, hx1 = self.x - 0.12 * self.w, self.x + 0.12 * self.w
            c.drawRect(skia.Rect.MakeLTRB(hx0, sb - 110, hx1, sb - 70), lin(0, sb - 110, 0, sb - 70,
                       [ca((190, 194, 190), a), ca((80, 84, 84), a)]))
        c.restore()


class Bulbs(It):
    """Marquee bulbs in brass sockets. level(i, t) -> 0..1 for bulb i."""
    z = 52

    def __init__(self, pts, r, level, t_out=None, cues=()):
        super().__init__(-5.0, t_out, None, True)
        self.pts, self.r, self.level, self._cues = pts, r, level, list(cues)
        xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
        self.rect = skia.Rect.MakeLTRB(min(xs) - 5 * r, min(ys) - 5 * r, max(xs) + 5 * r, max(ys) + 5 * r)

    def bounds(self, res):
        return self.rect

    def cues(self):
        return self._cues

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        r = self.r
        for i, (x, y) in enumerate(self.pts):
            lv = self.level(i, t) * a
            c.drawCircle(x + 0.15 * r, y + 0.25 * r, 1.45 * r, paint((0, 0, 0), 0.5 * a, blur=0.3 * r))
            c.drawCircle(x, y, 1.4 * r, paint((120, 92, 44), a))
            c.drawCircle(x, y, 1.18 * r, paint((30, 24, 14), a))
            g = skia.Paint(AntiAlias=True)
            g.setShader(skia.GradientShader.MakeRadial(skia.Point(x - 0.3 * r, y - 0.3 * r), 1.3 * r,
                                                       [skia.Color(*ca((120, 96, 56), a)), skia.Color(*ca((44, 32, 16), a))]))
            c.drawCircle(x, y, r, g)
            if lv > 0.01:
                c.drawCircle(x, y, 2.6 * r, paint((255, 168, 60), 0.32 * lv, blur=1.3 * r))
                c.drawCircle(x, y, r, paint((255, 214, 130), 0.92 * lv))
                c.drawCircle(x, y, 0.55 * r, paint((255, 248, 222), lv))
            c.drawCircle(x - 0.38 * r, y - 0.4 * r, 0.22 * r, paint((255, 255, 255), 0.5 * a))


class Arrow(It):
    """A painted arrow (a sign-writer's brush stroke) that draws on along pts over dur, head at the end."""
    z = 51

    def __init__(self, pts, t_in, dur=0.35, rgb=CREAM, width=40.0, head=150.0, t_out=None, sound="marker", gain=0.08):
        super().__init__(t_in, t_out, None, True)
        self.pts, self.dur, self.rgb, self.width, self.head, self.sound, self.gain = pts, dur, rgb, width, head, sound, gain
        xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
        self.rect = skia.Rect.MakeLTRB(min(xs) - 300, min(ys) - 300, max(xs) + 300, max(ys) + 300)

    def bounds(self, res):
        return self.rect

    def cues(self):
        return [(self.sound, self.t_in, self.gain, {})] if self.sound and self.t_in > 0 else []

    def draw(self, c, res, t):
        u = 1.0 if self.t_in <= 0 else ease_out_cubic(ramp(t, self.t_in, self.dur))
        a = self.fade(t)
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
        p.setStrokeJoin(skia.Paint.kRound_Join)
        c.drawPath(seg, p)
        if u > 0.9:
            k = (u - 0.9) / 0.1
            pos, tan = meas.getPosTan(L)
            ang = math.atan2(tan.y(), tan.x())
            hd = self.head * (0.6 + 0.4 * k)
            hx, hy = pos.x() + math.cos(ang) * hd * 0.35, pos.y() + math.sin(ang) * hd * 0.35
            hp = skia.Path()
            hp.moveTo(hx, hy)
            hp.lineTo(hx + math.cos(ang + 2.6) * hd, hy + math.sin(ang + 2.6) * hd)
            hp.lineTo(hx + math.cos(ang - 2.6) * hd, hy + math.sin(ang - 2.6) * hd)
            hp.close()
            c.drawPath(hp, paint(self.rgb, a))
        wear(c, res, self.rect, 0.5, scale=420.0)
        c.restore()


# ------------------------------------------------------------------ the film
def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    BOARD.make()
    look = dict(board="board.png", bg=BG, grade=(1.02, 1.0, 0.97), grain=0.02, glow=0.3, vignette=0.62, curve=0.18,
                dim=DIM)
    film = Film(dur, fps=30, look=look)
    sb = ScoreBoard()
    film.items[film.items.index(film.board)] = sb
    film.board = sb
    kit.use_look("night")
    film.fade_in, film.fade_out = 0.0, 0.0                         # the last frame IS the first frame
    film.room_tone = [[0, dur]]
    add = film.add
    res = doc.res()
    film._frames = []
    geo = {}
    mark = []                       # (panel, index of its first item in film.items)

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

    def sign(text, x, y, size, t=-5.0, **k):
        return add(Sign(text, x, y, size, t, **k))

    def note(text, x, y, size, t=-5.0, **k):
        k.setdefault("rgb", MUTE)
        k.setdefault("track", 0.05)
        k.setdefault("sound", None)
        k.setdefault("worn", 0.3)
        k.setdefault("font", "note")
        return add(Sign(text, x, y, size, t, **k))

    def figure(text, x, y_top, h, t_land, rgb, seed, gain=0.24, nudge=(), align="center", sound=True):
        """A figure: the currency sign painted, the digits on plates, the unit painted; the group centred on x.
        Returns (left, right, plates)."""
        m = re.match(r"^([^\d]*)([\d.,]+)(.*)$", text)
        pre, dig, suf = m.group(1).strip(), m.group(2), m.group(3).strip()
        s_sign = 0.58 * h / ch("sign", 1.0)
        gx = 0.1 * h
        w_pre = tw(res, pre, s_sign, "sign") if pre else 0.0
        w_suf = tw(res, suf, s_sign, "sign") if suf else 0.0
        pl = Plates(dig, 0.0, y_top, h, t_land, rgb=rgb, align="left", gain=gain, seed=seed, nudge=nudge, sound=sound)
        total = w_pre + (gx if pre else 0) + pl.width() + (gx if suf else 0) + w_suf
        x0 = x - total / 2 if align == "center" else x
        base = y_top + 0.82 * h
        if pre:
            sign(pre, x0, base, s_sign, align="left", rgb=rgb, worn=0.35, track=0.0)
        pl.x = x0 + w_pre + (gx if pre else 0)
        add(pl)
        if suf:
            sign(suf, pl.right() + gx, base, s_sign, align="left", rgb=rgb, worn=0.35, track=0.0)
        return x0, x0 + total, pl

    def keyline(x, y0, y1):
        return add(Keyline(x - KL, y0, x + KL, y1))

    def marquee(x, y0, y1, level, step=430.0, r=46.0, cues=()):
        n = max(2, int(round(2 * KL / step)))
        xs = np.linspace(x - KL + 150, x + KL - 150, n)
        pts = [(float(px), y0) for px in xs] + [(float(px), y1) for px in xs[::-1]]
        return add(Bulbs(pts, r, level, cues=cues))

    # ============================================================ LEFT COLUMN
    mark.append(("A", len(film.items)))
    # ------------------------------------------------ A  HOOK (frame 0): line 1, and the loop
    t1_six, t1_fiv = W(1, "Six") - 0.05, W(1, "five") - 0.05
    A0 = 0.0
    head_a = f"IPL · TV + STREAMING RIGHTS · {F.MEDIA_YRS_TXT}"
    s_ha = fit(res, head_a, 2 * HW * 0.98, "sign", 0.03, cap=330)
    y = A0 + 250 + ch("sign", s_ha)
    sign(head_a, XL, y, s_ha, track=0.03)
    hA = 1300
    yA_fig = y + 230
    fxA0, fxA1, plA = figure(F.MEDIA_USD_TXT, XL, yA_fig, hA, -5.0, GOLD, seed=11, nudge=(t1_six + 0.02,))
    s_rt = fit(res, "THE RIGHT TO SHOW", 2 * HW * 0.9, "sign", 0.03, cap=620)
    y = yA_fig + hA + 230 + ch("sign", s_rt)
    sign("THE RIGHT TO SHOW", XL, y, s_rt, track=0.03)
    h5 = 900
    y5 = y + 230
    s_ss = 0.58 * h5 / ch("sign", 1.0)
    w_ss = tw(res, "SEASONS", s_ss, "sign", 0.03)
    pl5 = Plates(F.SEASONS_TXT, 0.0, y5, h5, -5.0, rgb=CREAM, align="left", seed=5, nudge=(t1_fiv + 0.02,))
    g5 = pl5.width() + 0.14 * h5 + w_ss
    pl5.x = XL - g5 / 2
    add(pl5)
    sign("SEASONS", pl5.right() + 0.14 * h5, y5 + 0.82 * h5, s_ss, align="left", track=0.03)
    s_oc = fit(res, "OF CRICKET", 2 * HW * 0.62, "sign", 0.03, cap=s_rt)
    y = y5 + h5 + 210 + ch("sign", s_oc)
    sign("OF CRICKET", XL, y, s_oc, track=0.03)
    s_an = 185
    y = y + 200 + ch("note", s_an)
    note(f"{F.MEDIA_RATE_TXT} · ESPNCRICINFO", XL, y, s_an, max_w=2 * HW)
    A1 = y + 230
    keyline(XL, A0, A1)

    def lvA(i, t):                                                 # steady at frame 0 and at the end; a chase on 1
        if t1_six <= t < E(1) - 0.1:
            k = int((t - t1_six) * 10)
            return 0.22 if (i + k) % 3 == 0 else 1.0
        return 1.0
    marquee(XL, A0, A1, lvA)
    boxA = (XL - KL - 40, A0 - 80, XL + KL + 40, A1 + 80)
    geo["A"] = (A0, A1)

    def a_key(t, k=1.0, rot=-0.3, strength=0.22):
        return frame(t, *boxA, rot=rot, k=k, strength=strength, light=(XL, (A0 + A1) / 2), anchor="center")

    zA = a_key(0.0)
    a_key(t1_six + 0.15, k=1.015, rot=-0.22)
    a_key(t1_fiv + 0.1, k=1.03, rot=-0.12, strength=0.24)
    a_key(E(1) + 0.1, k=1.04, rot=-0.06, strength=0.24)

    # B starts below what A's frame shows down to 66 % of the height: the loop's last frame = frame 0
    zA_ = min(1.0, (RIGHT_F - LEFT_F) * FW / (boxA[2] - boxA[0]), (BOT_F - TOP_F) * FH / (boxA[3] - boxA[1]))
    a_bottom = (boxA[1] + boxA[3]) / 2 + (0.5 - (TOP_F + BOT_F) / 2) * FH / zA_ + (0.66 - 0.5) * FH / zA_

    mark.append(("B", len(film.items)))
    # ------------------------------------------------ B  THE IPL (line 2): the stadium through the operator's window
    t2 = L(2)
    t_ipl2, t_top2 = W(2, "IPL") - 0.05, W(2, "top") - 0.05
    B0 = max(A1 + 750, a_bottom + 200)
    hB = 760
    yB = B0 + 230
    add(NameBoard("IPL", XL, yB, 2000, hB, t_ipl2 - SLIDE + 0.1, size=600, side=-1))
    s_ipl = fit(res, "INDIAN PREMIER LEAGUE", 2 * HW * 0.86, "sign", 0.04, cap=380)
    y = yB + hB + 0.12 * hB + 170 + ch("sign", s_ipl)
    sign("INDIAN PREMIER LEAGUE", XL, y, s_ipl, track=0.04)
    yW = y + 300
    hW = 1560
    winB = add(Window("P01", XL, yW, 2 * HW - 120, hW, t2 + 0.05, doc.meta, crop=(0.0, 0.0, 1.0, 0.8), focus=(0.5, 0.5)))
    hFl = 470
    yFl = yW + hW + 120 * 1.4 + 200
    add(Flap("TOP LEAGUE IN INDIAN CRICKET", XL, yFl, 2 * HW, hFl, t_top2 - 0.08, size=320))
    B1 = yFl + hFl + 230
    keyline(XL, B0, B1)
    boxB = (XL - KL - 40, B0 - 80, XL + KL + 40, B1 + 80)
    geo["B"] = (B0, B1)

    mark.append(("C", len(film.items)))
    # ------------------------------------------------ C  IN RUPEES (line 3) and ALMOST THREE TIMES (line 4)
    t3, t4 = L(3), L(4)
    t_rup3, t_for3, t_tv3, t_cro3 = W(3, "rupees") - 0.05, W(3, "forty") - 0.04, W(3, "TV") - 0.05, W(3, "crore") - 0.05
    t_alm4, t_thr4, t_pre4 = W(4, "Almost") - 0.05, W(4, "three") - 0.04, W(4, "previous") - 0.05
    C0 = B1 + 750
    s_ir = fit(res, "IN RUPEES", 2 * HW * 0.5, "sign", 0.05, cap=440)
    y = C0 + 250 + ch("sign", s_ir)
    sign("IN RUPEES", XL, y, s_ir, t3 + 0.02, track=0.05, dur=0.35)
    hC = 760
    yC_fig = y + 230
    fxC0, fxC1, plC = figure(F.MEDIA_CR_TXT, XL, yC_fig, hC, t_for3, GOLD, seed=21, gain=0.28)
    s_tv = fit(res, f"TV + STREAMING · SEASONS {F.MEDIA_YRS_TXT}", 2 * HW * 0.96, "signs", 0.03, cap=330)
    y = yC_fig + hC + 220 + ch("signs", s_tv)
    sign(f"TV + STREAMING · SEASONS {F.MEDIA_YRS_TXT}", XL, y, s_tv, t_tv3 - 0.1, font="signs", track=0.03, dur=0.4)
    s_cr = fit(res, F.CRORE_TXT, 2 * HW * 0.8, "noteb", 0.05, cap=300)
    y = y + 200 + ch("noteb", s_cr)
    sign(F.CRORE_TXT, XL, y, s_cr, t_cro3 + 0.15, font="noteb", rgb=CREAM, track=0.05, dur=0.3, worn=0.25)
    s_cn = 185
    y = y + 160 + ch("note", s_cn)
    note(f"BCCI · {F.MEDIA_DATE_TXT}", XL, y, s_cn)
    C_mid = y + 120
    # line 4: the old row is up as the camera arrives; the new row then grows past 1x, 2x and almost 3x of it,
    # and 2.96x lands when it is complete (after the voice has said "three")
    t_old0 = t4 - 0.3
    t_new0 = t4 + 0.15
    dt_new = 0.04
    t_new1 = t_new0 + dt_new * F.NEW_PLATES
    t_rail_old, t_rail_new = t_old0 - 0.15, t_new0 - 0.25
    # the tally rows: one plate = ₹2,000 crore
    pw, gp, hT = 120.0, 16.0, 500.0
    pitch = pw + gp
    xT0 = XL - HW
    rail_new = F.NEW_PLATES * pitch
    assert rail_new <= 2 * HW + 10, rail_new
    s_rl = 330
    y = C_mid + 520 + ch("sign", s_rl)
    sign(F.PREV_YRS_TXT, xT0, y, s_rl, t_old0 - 0.15, align="left", track=0.03, dur=0.3)
    sign(F.PREV_CR_TXT, XL + HW, y, s_rl, t_old0 - 0.05, align="right", track=0.02, dur=0.3, font="signs")
    yT_old = y + 170
    add(Tally(F.OLD_PLATES, xT0, yT_old, pw, hT, gp, t_old0, 0.022, (196, 204, 192), rail=F.OLD_PLATES * pitch + 40,
              t_rail=t_rail_old))
    y = yT_old + hT + 230 + ch("sign", s_rl)
    sign(F.MEDIA_YRS_TXT, xT0, y, s_rl, t_new0 - 0.2, align="left", track=0.03, rgb=GOLD, dur=0.3)
    sign(F.MEDIA_CR_TXT, XL + HW, y, s_rl, t_new0 - 0.1, align="right", track=0.02, rgb=GOLD, dur=0.3, font="signs")
    yT_new = y + 170
    tallyN = add(Tally(F.NEW_PLATES, xT0, yT_new, pw, hT, gp, t_new0, dt_new, GOLD_FILL, rail=rail_new + 40, gain=0.16,
                       t_rail=t_rail_new))
    # three brackets, each the old row's length, under the new row (the third ends just past it: 2.96, not 3)
    yb = yT_new + hT + 70
    Lold = F.OLD_PLATES * pitch
    for k in range(3):
        bx0, bx1 = xT0 + k * Lold + 14, xT0 + (k + 1) * Lold - 14
        tk = min(t_new1, t_new0 + dt_new * F.OLD_PLATES * (k + 1))        # as the new row passes k + 1 old rows
        add(Arrow([(bx0, yb), (bx0, yb + 90), (bx1, yb + 90), (bx1, yb)], tk - 0.12, dur=0.2, rgb=CREAM,
                  width=22, head=0, sound=None))
        note(f"{k + 1}×", (bx0 + bx1) / 2, yb + 90 + 60 + ch("noteb", 230), 230, tk - 0.02, font="noteb",
             rgb=CREAM, dur=0.15)
    y = yb + 90 + 60 + ch("noteb", 230) + 200
    hR = 700
    assert t_new1 + 0.05 > t_thr4 + 0.1, (t_new1, t_thr4)                  # 2.96x only after "three" is heard
    fxR0, fxR1, plR = figure(F.RATIO_TXT, XL, y, hR, t_new1 + 0.05, GOLD, seed=31, gain=0.26)
    s_pl = 210
    y = y + hR + 170 + ch("noteb", s_pl)
    note(F.PLATE_TXT, XL, y, s_pl, rgb=CREAM, font="noteb")
    C1 = y + 230
    keyline(XL, C0, C1)
    boxC3 = (XL - KL - 40, C0 - 80, XL + KL + 40, C_mid + 80)
    boxC4 = (XL - KL - 40, C_mid + 260, XL + KL + 40, C1 + 80)
    geo["C"] = (C0, C1)

    mark.append(("D", len(film.items)))
    # ------------------------------------------------ D  WHY? (line 5): the crowd through the second window
    t5 = L(5)
    t_why5, t_cro5, t_wat5, t_adv5, t_pay5 = (W(5, "Why") - 0.05, W(5, "crowds") - 0.05, W(5, "watch") - 0.05,
                                             W(5, "advertisers") - 0.05, W(5, "pay") - 0.05)
    D0 = C1 + 750
    hWy = 600
    yD = D0 + 230
    add(Flap("WHY?", XL, yD, 1500, hWy, t_why5 - 0.1, size=470, font="sign"))
    yW2 = yD + hWy + 260
    hW2 = 1520
    winD = add(Window("P02", XL, yW2, 2 * HW - 120, hW2, t_cro5 - 0.25, doc.meta, crop=(0.0, 0.2, 0.88, 1.0), focus=(0.45, 0.4)))
    s_ph = 170
    y = yW2 + hW2 + 120 * 1.4 + 60 + ch("note", s_ph)
    note("PHOTO: CRICKET WORLD CUP 2015", XL + HW - 60, y, s_ph, align="right")
    hNb = 540
    yN1 = y + 200
    add(NameBoard("MILLIONS WATCH", XL, yN1, 2 * HW - 300, hNb, t_wat5 - SLIDE + 0.12, size=380, side=-1))
    ya0, ya1 = yN1 + hNb + 0.12 * hNb + 40, yN1 + hNb + 0.12 * hNb + 400
    add(Arrow([(XL, ya0), (XL, ya1)], t_adv5 - 0.25, dur=0.3, rgb=GOLD, width=46, head=150))
    yN2 = ya1 + 0.12 * hNb + 90
    add(NameBoard("ADVERTISERS PAY", XL, yN2, 2 * HW - 300, hNb, t_pay5 - SLIDE + 0.12, size=380, side=1, fill=GOLD_FILL,
                  ink=INK_D))
    D1 = yN2 + hNb + 0.12 * hNb + 230
    keyline(XL, D0, D1)
    boxD = (XL - KL - 40, D0 - 80, XL + KL + 40, D1 + 80)
    geo["D"] = (D0, D1)

    # ============================================================ RIGHT COLUMN (H at the top, read going up)
    mark.append(("H", len(film.items)))
    # ------------------------------------------------ H  THE LESSON (lines 11, 12)
    t11, t12 = L(11), L(12)
    t_les11, t_own11, t_mil11, t_wat11 = W(11, "lesson") - 0.05, W(11, "own") - 0.05, W(11, "millions") - 0.05, W(11, "watch") - 0.05
    t_sel12, t_acc12 = W(12, "sell") - 0.05, W(12, "access") - 0.05
    H0 = 0.0
    s_hl = fit(res, "THE LESSON", 2 * HW * 0.5, "sign", 0.08, cap=440)
    y = H0 + 260 + ch("sign", s_hl)
    sign("THE LESSON", XR, y, s_hl, t_les11 - 0.15, track=0.08, dur=0.3)
    s_ow = fit(res, "MILLIONS WATCH", 2 * HW * 0.92, "sign", 0.03, cap=720)
    y = y + 300 + ch("sign", s_ow)
    sign("OWN WHAT", XR, y, s_ow, t_own11 - 0.05, track=0.03, dur=0.3)
    y = y + 170 + ch("sign", s_ow)
    sign("MILLIONS WATCH", XR, y, s_ow, t_mil11 - 0.05, track=0.03, dur=0.45)
    s_sa = fit(res, "SELL ACCESS.", 2 * HW * 0.96, "sign", 0.03, cap=1100)
    y = y + 330 + ch("sign", s_sa)
    sign("SELL ACCESS.", XR, y, s_sa, t_sel12 - 0.05, track=0.03, rgb=GOLD, dur=0.4, worn=0.4, gain=0.12)
    H1 = y + 300
    keyline(XR, H0, H1)

    def lvH(i, t, n=[0]):
        if t < t_les11:
            return 0.0
        k = (t - t_les11) / 0.5                                    # they come on round the panel in half a second
        if i / max(1, n[0]) > k:
            return 0.0
        if t_sel12 <= t < E(12) + 0.2:
            j = int((t - t_sel12) * 12)
            return 0.2 if (i + j) % 4 == 0 else 1.0
        return 1.0
    bH = marquee(XR, H0, H1, lvH, cues=[("ticks", t_les11, 0.1, {})])
    lvH.__defaults__[0][0] = len(bH.pts)
    boxH11 = (XR - KL - 40, H0 - 80, XR + KL + 40, H1 + 80)
    geo["H"] = (H0, H1)

    mark.append(("G", len(film.items)))
    # ------------------------------------------------ G  ONE TEAM (line 10): Royal Challengers Bengaluru
    t10 = L(10)
    t_mar10, t_dea10, t_ben10, t_one10 = W(10, "March") - 0.05, W(10, "deal") - 0.05, W(10, "Bengaluru") - 0.05, W(10, "one") - 0.04
    G0 = H1 + 750
    s_ot = fit(res, "ONE TEAM", 2 * HW * 0.5, "sign", 0.08, cap=440)
    y = G0 + 260 + ch("sign", s_ot)
    sign("ONE TEAM", XR, y, s_ot, t10 + 0.02, track=0.08, dur=0.3)
    hRc = 600
    yRc = y + 230
    add(NameBoard("ROYAL CHALLENGERS BENGALURU", XR, yRc, 2 * HW, hRc, t_ben10 - SLIDE + 0.1, size=360, side=1))
    hG = 1000
    yG_fig = yRc + hRc + 0.12 * hRc + 220
    figure(F.RCB_USD_TXT, XR, yG_fig, hG, t_one10, GOLD, seed=41, gain=0.3)
    hG2 = 640
    yG_fig2 = yG_fig + hG + 200
    figure(F.RCB_CR_TXT, XR, yG_fig2, hG2, t_one10 + 0.14, CREAM, seed=43, gain=0.2)
    s_gd = fit(res, f"DEAL ANNOUNCED {F.RCB_MON_TXT}", 2 * HW * 0.8, "noteb", 0.05, cap=270)
    y = yG_fig2 + hG2 + 220 + ch("noteb", s_gd)
    sign(f"DEAL ANNOUNCED {F.RCB_MON_TXT}", XR, y, s_gd, t_mar10 + 0.05, font="noteb", rgb=CREAM, track=0.05, dur=0.3, worn=0.25)
    y = y + 120 + ch("noteb", s_gd)
    sign("SUBJECT TO APPROVALS", XR, y, s_gd, t_dea10 + 0.1, font="noteb", rgb=GOLD, track=0.05, dur=0.3, worn=0.25)
    s_gs = 185
    y = y + 170 + ch("note", s_gs)
    note(f"UNITED SPIRITS FILING, {F.RCB_DATE_TXT}", XR, y, s_gs, max_w=2 * HW)
    y = y + 90 + ch("note", s_gs)
    note(F.RCB_RATE_TXT, XR, y, s_gs, max_w=2 * HW)
    G1 = y + 230
    keyline(XR, G0, G1)
    boxG = (XR - KL - 40, G0 - 80, XR + KL + 40, G1 + 80)
    geo["G"] = (G0, G1)

    mark.append(("F", len(film.items)))
    # ------------------------------------------------ F  THE TWIST (lines 8, 9): the money's path, drawn downward
    t8, t9 = L(8), L(9)
    t_twi8, t_mon8, t_cri8 = W(8, "twist") - 0.05, W(8, "money") - 0.05, W(8, "cricket") - 0.05
    t_tea9, t_sha9, t_spo9, t_tic9 = W(9, "Teams") - 0.05, W(9, "share") - 0.05, W(9, "sponsors") - 0.05, W(9, "ticket") - 0.05
    F0 = G1 + 750
    s_tw = fit(res, "THE TWIST", 2 * HW * 0.62, "sign", 0.06, cap=560)
    y = F0 + 260 + ch("sign", s_tw)
    f8 = [sign("THE TWIST", XR, y, s_tw, t_twi8 - 0.12, track=0.06, rgb=GOLD, dur=0.35, gain=0.1)]
    hS = 470
    yS = y + 260
    wS1, wS2 = 1950, 1150
    xS1 = XR - HW + wS1 / 2 + 0.22 * hS
    xS2 = XR + HW - wS2 / 2 - 0.22 * hS
    f8.append(add(NameBoard("TV + STREAMING", xS1, yS, wS1, hS, t8 - 0.1, size=320, side=-1, gain=0.14)))
    f8.append(add(NameBoard("TATA", xS2, yS, wS2, hS, t8 + 0.1, size=320, side=1, gain=0.14)))
    hBc = 800
    yBc = yS + hS + 0.12 * hS + 520
    f8.append(add(Arrow([(xS1, yS + hS + 0.12 * hS + 50), (XR - 300, yBc - 0.12 * hBc - 60)], t_mon8 - 0.05, dur=0.35, width=40,
                        head=140)))
    f8.append(add(Arrow([(xS2, yS + hS + 0.12 * hS + 50), (XR + 300, yBc - 0.12 * hBc - 60)], t_mon8 + 0.05, dur=0.35, width=40,
                        head=140, sound=None)))
    add(NameBoard("BCCI", XR, yBc, 2400, hBc, t_cri8 - SLIDE + 0.15, size=640, side=-1, gain=0.24))
    s_bo = fit(res, "BOARD OF CONTROL FOR CRICKET IN INDIA", 2 * HW * 0.96, "noteb", 0.04, cap=240)
    y = yBc + hBc + 0.12 * hBc + 140 + ch("noteb", s_bo)
    sign("BOARD OF CONTROL FOR CRICKET IN INDIA", XR, y, s_bo, t_cri8 + 0.15, font="noteb", rgb=CREAM, track=0.04, dur=0.35, worn=0.25)
    s_sr = fit(res, "SELLS THE RIGHTS", 2 * HW * 0.6, "signs", 0.04, cap=360)
    y = y + 150 + ch("signs", s_sr)
    sign("SELLS THE RIGHTS", XR, y, s_sr, E(8) - 0.35, font="signs", track=0.04, dur=0.3)
    F_mid = y + 100
    ya0 = y + 120
    hTe = 680
    yTe = ya0 + 420
    add(Arrow([(XR, ya0), (XR, yTe - 0.12 * hTe - 50)], t_tea9 - 0.3, dur=0.3, rgb=GOLD, width=46, head=150))
    add(NameBoard("TEAMS", XR, yTe, 2200, hTe, t_tea9 - SLIDE + 0.12, size=540, side=1, gain=0.22))
    hFp = 430
    yF1 = yTe + hTe + 0.12 * hTe + 160
    add(Flap("A SHARE", XR, yF1, 2 * HW - 200, hFp, t_sha9 - 0.1, size=330))
    add(Flap("+ OWN SPONSORS", XR, yF1 + hFp + 110, 2 * HW - 200, hFp, t_spo9 - 0.12, size=330))
    add(Flap("+ TICKETS", XR, yF1 + 2 * (hFp + 110), 2 * HW - 200, hFp, t_tic9 - 0.12, size=330))
    F1 = yF1 + 3 * hFp + 2 * 110 + 230
    keyline(XR, F0, F1)
    boxF8 = (XR - KL - 40, F0 - 80, XR + KL + 40, F_mid + 80)
    boxF9 = (XR - KL - 40, yBc - 0.12 * hBc - 160, XR + KL + 40, F1 + 80)
    geo["F"] = (F0, F1)

    mark.append(("E", len(film.items)))
    # ------------------------------------------------ E  TITLE SPONSOR (lines 6, 7): Tata
    t6, t7 = L(6), L(7)
    t_tat6, t_nam6 = W(6, "Tata") - 0.05, W(6, "name") - 0.05
    t_two7, t_thr7, t_fiv7 = W(7, "Two") - 0.04, W(7, "three") - 0.04, W(7, "five", 1) - 0.05
    E0 = F1 + 750
    s_ts = fit(res, "TITLE SPONSOR", 2 * HW * 0.7, "sign", 0.06, cap=460)
    y = E0 + 260 + ch("sign", s_ts)
    sign("TITLE SPONSOR", XR, y, s_ts, t6 + 0.02, track=0.06, dur=0.35)
    hTa = 780
    yTa = y + 250
    add(NameBoard("TATA IPL", XR, yTa, 2900, hTa, t_nam6 - SLIDE + 0.1, size=600, side=-1, gain=0.24))
    hE = 840
    yE_fig = yTa + hTa + 0.12 * hTa + 240
    figure(F.TITLE_CR_TXT, XR, yE_fig, hE, t_two7, GOLD, seed=51, gain=0.28)
    hE2 = 620
    yE_fig2 = yE_fig + hE + 200
    figure("≈ " + F.TITLE_USD_TXT, XR, yE_fig2, hE2, t_thr7, CREAM, seed=53, gain=0.22)
    hS5 = 440
    yS5 = yE_fig2 + hE2 + 220
    add(Flap(f"{F.SEASONS} SEASONS · {F.TITLE_YRS_TXT}", XR, yS5, 2400, hS5, t_fiv7 - 0.1, size=320))
    s_es = 185
    y = yS5 + hS5 + 200 + ch("note", s_es)
    note(f"BCCI / IPL · REUTERS · {F.TITLE_DATE_TXT}", XR, y, s_es, max_w=2 * HW)
    y = y + 90 + ch("note", s_es)
    note(F.TITLE_RATE_TXT, XR, y, s_es, max_w=2 * HW)
    E1 = y + 230
    keyline(XR, E0, E1)
    boxE6 = (XR - KL - 40, E0 - 80, XR + KL + 40, yE_fig + hE + 120)
    boxE7 = (XR - KL - 40, E0 - 80, XR + KL + 40, E1 + 80)
    geo["E"] = (E0, E1)

    # ------------------------------------------------ the header across the top of the scoreboard
    mark.append(("hdr", len(film.items)))
    hHd = 2300
    yHd = min(A0, H0) - 1500 - hHd
    hdr = add(NameBoard("HOW DOES THE IPL|MAKE MONEY?", 0.0, yHd, XR - XL + 2 * KL, hHd, -5.0, size=1000, rail=False,
                        track=0.05))
    mark.append(("end", len(film.items)))
    groups = {k: film.items[a:b] for (k, a), (_, b) in zip(mark, mark[1:])}

    # ============================================================ camera
    # line 2: B
    frame(t2 + 0.2, *boxB, rot=0.2, strength=0.3, anchor="center")
    frame(t_top2 + 0.1, *boxB, rot=0.12, k=1.012, strength=0.3, anchor="center")
    frame(E(2) + 0.05, *boxB, rot=0.08, k=1.02, strength=0.3, anchor="center")
    # line 3: C (the figure)
    frame(t3 + 0.2, *boxC3, rot=-0.2, strength=0.3, anchor="center")
    frame(t_for3 + 0.25, *boxC3, rot=-0.12, k=1.015, strength=0.3, anchor="center")
    frame(E(3) + 0.02, *boxC3, rot=-0.08, k=1.025, strength=0.3, anchor="center")
    # line 4: C (the tally rows)
    frame(t4 + 0.2, *boxC4, rot=0.12, strength=0.3, anchor="center")
    frame(t_new1 + 0.2, *boxC4, rot=0.06, k=1.015, strength=0.3, anchor="center")
    frame(E(4) + 0.05, *boxC4, rot=0.03, k=1.025, strength=0.3, anchor="center")
    # line 5: D
    frame(t5 + 0.15, *boxD, rot=-0.15, strength=0.3, anchor="center")
    frame(t_wat5 + 0.2, *boxD, rot=-0.1, k=1.012, strength=0.3, anchor="center")
    frame(E(5) + 0.05, *boxD, rot=-0.06, k=1.02, strength=0.3, anchor="center")
    # line 6: right to E (the top: title sponsor + board)
    frame(t6 + 0.3, *boxE7, rot=0.15, strength=0.3, anchor="center")
    frame(E(6) + 0.02, *boxE7, rot=0.1, k=1.008, strength=0.3, anchor="center")
    # line 7: E, pushing in a little
    frame(t7 + 0.25, *boxE7, rot=0.05, k=1.016, strength=0.3, anchor="center")
    frame(t_thr7 + 0.25, *boxE7, rot=0.0, k=1.026, strength=0.3, anchor="center")
    frame(E(7) + 0.05, *boxE7, rot=-0.04, k=1.036, strength=0.3, anchor="center")
    # line 8: up to F (twist, sources, BCCI)
    frame(t8 + 0.3, *boxF8, rot=-0.15, strength=0.3, anchor="center")
    frame(t_cri8 + 0.3, *boxF8, rot=-0.1, k=1.015, strength=0.3, anchor="center")
    frame(E(8) + 0.02, *boxF8, rot=-0.06, k=1.025, strength=0.3, anchor="center")
    # line 9: pull back over the whole flow
    frame(t9 + 0.35, *boxF9, rot=0.0, strength=0.25, anchor="center")
    frame(t_spo9 + 0.2, *boxF9, rot=0.05, k=1.012, strength=0.25, anchor="center")
    frame(E(9) + 0.05, *boxF9, rot=0.08, k=1.02, strength=0.25, anchor="center")
    # line 10: up to G
    frame(t10 + 0.3, *boxG, rot=0.15, strength=0.3, anchor="center")
    frame(t_one10 + 0.25, *boxG, rot=0.1, k=1.015, strength=0.3, anchor="center")
    frame(E(10) + 0.05, *boxG, rot=0.06, k=1.025, strength=0.3, anchor="center")
    # lines 11-12: up to H
    frame(t11 + 0.25, *boxH11, rot=-0.12, strength=0.3, anchor="center")
    frame(t_mil11 + 0.2, *boxH11, rot=-0.06, k=1.015, strength=0.3, anchor="center")
    frame(t_sel12 + 0.2, *boxH11, rot=0.0, k=1.03, strength=0.3, anchor="center")
    frame(E(12) + 0.05, *boxH11, rot=0.03, k=1.04, strength=0.3, anchor="center")

    # ============================================================ the loop: pull back over the scoreboard, into A
    hold0 = math.ceil((dur - 0.6) * 30) / 30
    t_A = hold0 - 0.06
    allb = (XL - KL - 300, yHd - 250, XR + KL + 300, max(D1, E1) + 250)
    t_pb = E(12) + 0.7
    zall = frame(t_pb, *allb, rot=0.0, strength=0.05, light=(0, (allb[1] + allb[3]) / 2), anchor="center")
    frame(t_pb + 0.3, *allb, rot=0.0, k=1.02, strength=0.05, light=(0, (allb[1] + allb[3]) / 2), anchor="center")
    film._zall = zall
    t_rel = E(12) + 0.02
    leave = {"B": E(2) + 0.05, "C": E(4) + 0.05, "D": E(5) + 0.05, "E": E(7) + 0.05, "F": E(9) + 0.05, "G": E(10) + 0.05}
    order_rel = ["H", "G", "F", "E", "D", "C", "B", "A"]
    for it in groups["A"]:
        if isinstance(it, It):
            it.away = (E(1) + 0.08, t_rel + 0.05 * order_rel.index("A"))
    for k, t_l in leave.items():
        for it in groups[k]:
            if isinstance(it, It):
                it.away = (t_l, t_rel + 0.05 * order_rel.index(k))
    for it in f8:                                                  # the flow's top leaves the frame on line 9
        it.away = (E(8) + 0.08, t_rel + 0.05 * order_rel.index("F"))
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
    assert t_A < hold[0] - 0.05 and t_pb + 0.3 < t_A - 0.5, ("no room for the loop", L(13), t_A, hold[0])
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
    add(Band(film, 0.066, 0.016, top=True))                        # the captions sit on plain board
    add(Disclaimer(F.DISCLAIMER_TXT))
    # score-like moments
    film.cue("impact", t_for3 + DROP, 0.3)
    film.cue("boom", t_new1 + 0.05 + DROP, 0.3)
    film.cue("riser", t8 - 0.9, 0.22, dur=0.9)
    film.cue("impact", t_one10 + DROP, 0.32)
    # the camera's whooshes, softer than the engine's automatic ones (a full-level whoosh can mask a spoken "s")
    auto = [c for c in film.all_cues() if c["type"] == "whoosh"]
    film.auto_whoosh = False
    for c in auto:
        film.cue("whoosh", max(0.0, c["t"] - 0.08), round(min(0.4, 0.55 * c["gain"]), 2))
    film._zA = zA
    film._layout = geo
    film._timing_report = T.report()
    _ = (plA, pl5, winB, plC, tallyN, plR, winD, bH, hdr, fxA0, fxA1, fxC0, fxC1, fxR0, fxR1)
    return film
