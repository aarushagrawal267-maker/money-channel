"""172: HOW MUCH OF THE WORLD STOCK MARKET IS AMERICAN? 64.66%.  Vertical Short (1080x1920) on this film's own world,
THE DEPARTURES HALL AT 3 A.M.: an airport departures hall after the last flight, seen straight on. A wall of smoked-oak
acoustic slats with black felt in the gaps, cool white wall-wash scallops from the ceiling downlights and the dark
between them; black split-flap boards in brushed-aluminium frames (white flaps, the US in signal yellow), hanging
wayfinding signs (graphite panels with a yellow pictogram, and one signal-yellow sign in black type). Type: Sofia Sans
Condensed (the flaps), Public Sans (signs, labels, notes). Every figure comes from facts.py and lands whole on its
spoken word: a split flap goes from blank to the right character in one flip (never through other digits); before its
word a figure shows a blank flap or a dashed blank.

  TRUE SCALE  the flap wall: 100 x 100 = 10,000 flaps, 1 flap = 0.01% of MSCI's All Country World Index.
              6,466 flaps yellow = the United States (64.66%, 30 Nov 2026); then Japan 503, UK 312, Taiwan 306,
              Canada 304, the rest 2,109 (India's ~156 at the very end). The same wall flips to the world's people
              (420 yellow = 4.2%) and to the start of 1989 (Japan 4,000 = 40%, US 2,900 = 29%).
  Layout (x right, y down, world px):
      A   HOOK     HOW MUCH OF THE WORLD STOCK MARKET IS AMERICAN?, 64.66% on six flaps         (x 0,  top)     1, 14
      B   WALL     the 10,000-flap wall: stocks, then people, then 1989                         (x 0,  middle)  2-3, 11-12
      B2  LIST     a departures list under the wall: U.S., JAPAN, U.K., TAIWAN, CANADA, INDIA    (x 0,  lower)   4-6
      D   LESSON   a signal-yellow sign: IN THE HEADLINES "THE MARKET" = MOSTLY US COMPANIES     (x 0,  bottom)  13
      C1  WHY      a graphite sign: WHY? WEIGHTED BY MARKET VALUE, $97.7T on flaps               (x X2, bottom)  7
      C2  TOP 10   a departures board of the ten biggest holdings, the CTRY column               (x X2, middle)  8-9
      C3  APPLE    two flap blocks at one scale: APPLE 532 vs ALL OF JAPAN 503                   (x X2, top)     10
Camera: A (frame 0) -> B (the whole wall) -> down to B2 -> whip right to C1 -> up to C2 -> up to C3 -> whip back to
B (1989) -> down to D -> a pull-back over the whole hall and back into A; the last 0.5 s hold it frame by frame
(handheld wobble cancelled), so the last frame is the first.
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
from kit import Timing                                                           # noqa: E402
from engine import (SAMPLING, Film, Item, ease_in_out, ease_out_back, ease_out_cubic, paint, ramp)  # noqa: E402

# ------------------------------------------------------------------ the look
BG = (16, 14, 13)
DIM = (3, 4, 7)
WHITE = (242, 240, 234)            # flap characters, labels
MUTE = (170, 172, 176)
YEL = (255, 198, 34)               # signal yellow: the United States, the film's one accent
INK = (18, 17, 16)                 # black type on yellow
FLAP = (34, 34, 37)                # a flap's face
FLAP_D = (20, 20, 22)
ALU = (156, 160, 166)              # brushed aluminium
GRAPH = (44, 46, 50)               # graphite sign panels
C_US = YEL
C_JP = (236, 234, 226)
C_UK = (176, 180, 186)
C_TW = (140, 144, 152)
C_CA = (112, 116, 124)
C_REST = (60, 62, 68)
C_IN = (86, 206, 236)              # India's flaps when named (a highlight, not a flag colour)
C_PPL = (70, 74, 84)               # the world's people
C_OFF = (27, 27, 30)               # a blank flap
SHADOW = (2, 2, 3)
LIGHT = (222, 232, 255)            # the cool downlights
PAL = [C_OFF, C_US, C_JP, C_UK, C_TW, C_CA, C_REST, C_IN, C_PPL]
OFF, US, JP, UK, TW, CA, REST, IN, PPL = range(len(PAL))

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.085, 0.632
LEFT_F, RIGHT_F = 0.068, 0.865
X1, X2 = 0.0, 5200.0
HW = 1700.0                        # half width of a cluster
DUR = 45.0


# ------------------------------------------------------------------ font metrics and drawing helpers
_TF = {}


def tf(font):
    if font not in _TF:
        _TF[font] = skia.Typeface.MakeFromFile(str(HERE / "fonts" / f"{font}.ttf"))
    return _TF[font]


def mw(text, size, font, track=0.0):
    f = skia.Font(tf(font), size)
    return sum(f.getWidths(f.textToGlyphs(text))) + track * size * max(0, len(text) - 1)


def dtext(c, res, text, x, y, size, font, p, track=0.0, align="left"):
    total = mw(text, size, font, track)
    x0 = x - total / 2 if align == "center" else x - total if align == "right" else x
    f = res.font(font, size)
    if track == 0.0:
        c.drawString(text, x0, y, f, p)
    else:
        widths = f.getWidths(f.textToGlyphs(text))
        cx_ = x0
        for i, ch in enumerate(text):
            c.drawString(ch, cx_, y, f, p)
            cx_ += widths[i] + track * size
    return total


def fit(text, width, font, track=0.0, cap=None):
    s = width / max(1e-6, mw(text, 1000, font, track)) * 1000
    return min(s, cap) if cap else s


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
    side = int(min(full, max(64, full * res.scale / 0.28)))
    return load_img(res, f"{name}_{side}", res.prep / f"{name}.png", side)


def tile_rect(c, img, rect, tw_, p=None, ox=0.0, oy=0.0, pad=0.5):
    """Cover rect with copies of img, each tw_ world px wide (drawImageRect tiles, never an image shader)."""
    th_ = tw_ * img.height() / img.width()
    if p is None:
        p = skia.Paint()
    p.setAntiAlias(False)
    x0 = math.floor((rect.left() - ox) / tw_) * tw_ + ox
    y0 = math.floor((rect.top() - oy) / th_) * th_ + oy
    y = y0
    while y < rect.bottom():
        x = x0
        while x < rect.right():
            c.drawImageRect(img, skia.Rect.MakeXYWH(x, y, tw_ + pad, th_ + pad), SAMPLING, p)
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


def bump(t, t0, rise=0.06, decay=0.5):
    if t < t0:
        return 0.0
    if t < t0 + rise:
        return (t - t0) / rise
    return max(0.0, 1 - (t - t0 - rise) / decay)


def rrect(x0, y0, x1, y1, r):
    return skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y1), r, r)


def shade(rgb, k):
    return tuple(max(0, min(255, int(v * k))) for v in rgb)


def soft_shadow(c, res, r, a, rgb=SHADOW, grow=0.10, dx=0.0, dy=0.0):
    p = skia.Paint(AntiAlias=True)
    p.setAlphaf(max(0.0, min(1.0, a)))
    p.setColorFilter(skia.ColorFilters.Blend(col(rgb), skia.BlendMode.kSrcIn))
    g = max(r.width(), r.height()) * grow
    c.drawImageRect(tex(res, "rshadow", 256), r.makeOffset(dx, dy).makeOutset(g * 0.6, g), SAMPLING, p)


class It(Item):
    """Item with an AWAY window: away = (t_leave, t_back) fades it out from t_leave and back in from t_back."""
    away = None

    def fade(self, t):
        k = 1.0 if self.t_out is None else 1 - ramp(t, self.t_out, 0.3)
        if self.away:
            t0, t1 = self.away
            if t >= t0:
                k *= ramp(t, t1, 0.3) if (t1 is not None and t >= t1) else 1 - ramp(t, t0, 0.3)
        return k

    def visible(self, t):
        return t >= self.t_in - 0.01 and (self.t_out is None or t < self.t_out + 0.35)

    def appear(self, t, dur=0.22):
        return 1.0 if self.t_in <= -1.0 else ramp(t, self.t_in, dur)


# ------------------------------------------------------------------ the wall, the light, the grade
def wall_base(c, res, v):
    c.drawRect(v, paint(BG, 1.0))
    tile_rect(c, tex(res, "slats", 2048), v, BOARD.SLAT_TILE, None, pad=2.5 / max(1e-6, res.screen_scale))


class Slats(Item):
    """The hall's wall: smoked-oak acoustic slats, black felt in the gaps (make_board.py)."""
    z = -100

    def __init__(self):
        super().__init__(-5.0, None, None, False)

    def draw(self, c, res, t):
        wall_base(c, res, res.view)


class Scallops(Item):
    """Wall-wash scallops: each ceiling downlight throws a bright cusp at the top and a long soft fan down the wall."""
    z = -90

    def __init__(self, lamps):
        super().__init__(-5.0, None, None, False)
        self.lamps = lamps                                # (x, y_top, w, h)

    def draw(self, c, res, t):
        v = res.view
        for (x, y, w, h) in self.lamps:
            if x + w < v.left() or x - w > v.right() or y - 400 > v.bottom() or y + h < v.top():
                continue
            c.save()
            c.translate(x, y)
            c.scale(w / h, 1.0)
            p = rad(0, h * 0.10, h, [(*LIGHT, 34), (*LIGHT, 18), (*LIGHT, 6), (*LIGHT, 0)], [0.0, 0.35, 0.7, 1.0])
            p.setBlendMode(skia.BlendMode.kPlus)
            c.drawRect(skia.Rect.MakeLTRB(-h, -h * 0.1, h, h * 1.1), p)
            c.restore()
            cusp = rad(x, y, w * 0.35, [(*LIGHT, 40), (*LIGHT, 0)])
            cusp.setBlendMode(skia.BlendMode.kPlus)
            c.drawCircle(x, y, w * 0.35, cusp)


class Grade(Item):
    """A grade over everything: under the scallops the light, between them the night of the hall (multiply)."""
    z = 88

    def __init__(self, lamps):
        super().__init__(-5.0, None, None, False)
        self.lamps = lamps

    def draw(self, c, res, t):
        v = res.view
        lp_ = skia.Paint()
        lp_.setBlendMode(skia.BlendMode.kMultiply)
        c.saveLayer(v, lp_)
        base = (112, 120, 140)                           # between the lamps: dark and blue
        c.drawRect(v, paint(base, 1.0))
        for (x, y, w, h) in self.lamps:
            if x + w * 1.4 < v.left() or x - w * 1.4 > v.right() or y - 600 > v.bottom() or y + h * 1.2 < v.top():
                continue
            c.save()
            c.translate(x, y)
            c.scale(w / h, 1.0)
            p = rad(0, h * 0.25, h * 1.05, [(255, 252, 248), (250, 250, 252), base], [0.0, 0.62, 1.0])
            p.setBlendMode(skia.BlendMode.kLighten)
            c.drawRect(skia.Rect.MakeLTRB(-h * 1.1, -h * 0.9, h * 1.1, h * 1.35), p)
            c.restore()
        c.restore()


# ------------------------------------------------------------------ type
KIND = {
    "white": dict(fill=WHITE, halo=0.8),
    "mute": dict(fill=MUTE, halo=0.8),
    "yel": dict(fill=YEL, halo=0.8),
    "cyan": dict(fill=C_IN, halo=0.8),
    "ink": dict(fill=INK, halo=0.0),                      # black type on yellow or bone
}


def draw_row(c, res, row, x, y, a, t):
    """One line of type: fill and a soft dark halo under it. t (lands): before it, ph=True draws a dashed blank where
    the figure goes; never a rolling number. Rows land whole (a quick flap-like drop); t_off fades a row out."""
    text, size, font = row["text"], row["size"], row.get("font", "sign")
    track = row.get("track", 0.0)
    align = row.get("align", "left")
    if row.get("max_w"):
        size = min(size, fit(text, row["max_w"], font, track))
    st = KIND[row.get("kind", "white")]
    rgb = row.get("rgb") or st["fill"]
    tl = row.get("t")
    w = mw(text, size, font, track)
    x0 = x - w / 2 if align == "center" else x - w if align == "right" else x
    if row.get("t_off") is not None and t >= row["t_off"] + 0.2:
        return
    if tl is not None and t < tl:
        if row.get("ph") and t >= row.get("ph_from", -99.0):
            gp = paint(row.get("ph_rgb", MUTE), 0.6 * a, stroke=max(5.0, size * 0.04))
            gp.setPathEffect(skia.DashPathEffect.Make([size * 0.16, size * 0.10], 0.0))
            c.drawLine(x0, y + size * 0.04, x0 + w, y + size * 0.04, gp)
        return
    u = 1.0 if tl is None else ease_out_cubic(ramp(t, tl, 0.12))
    if row.get("t_off") is not None:
        u *= 1 - ramp(t, row["t_off"], 0.18)
    aa = a * u
    if aa <= 0.01:
        return
    # a flap-like landing: the type drops from the line above and its height settles
    c.save()
    cy_ = y - size * 0.36
    c.translate(0, cy_)
    c.scale(1.0, 0.55 + 0.45 * u)
    c.translate(0, -cy_)
    if st["halo"]:
        dtext(c, res, text, x, y + size * 0.03, size, font, paint((2, 2, 3), st["halo"] * aa, blur=max(3.0, size * 0.08)),
              track, align)
    if row.get("glow"):
        gp = paint(rgb, 0.45 * aa * row["glow"], blur=max(4.0, size * 0.07))
        dtext(c, res, text, x, y, size, font, gp, track, align)
    dtext(c, res, text, x, y, size, font, paint(rgb, 0.98 * aa), track, align)
    c.restore()


class Words(It):
    """Rows of type. (x, y) = the anchor; rows: dict(text, dy, size, font, kind, t, ph, max_w, dx, align, t_off, glow)."""
    z = 70

    def __init__(self, x, y, rows, t_in=-5.0, away=None, t_out=None, w=3400.0, z=None):
        super().__init__(t_in, t_out, z, False)
        self.x, self.y, self.rows, self.away, self.w = x, y, list(rows), away, w

    def bounds(self, res):
        dys = [r["dy"] for r in self.rows] or [0.0]
        dxs = [r.get("dx", 0.0) for r in self.rows] or [0.0]
        return skia.Rect.MakeLTRB(self.x + min(dxs) - self.w - 600, self.y + min(dys) - 1400,
                                  self.x + max(dxs) + self.w + 600, self.y + max(dys) + 500)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.2)
        if a <= 0.01:
            return
        for row in self.rows:
            draw_row(c, res, row, self.x + row.get("dx", 0.0), self.y + row["dy"], a, t)


class Flash(It):
    """A brief bright flare over a figure already on screen."""
    z = 72

    def __init__(self, x, y, w, h, times, rgb=YEL):
        super().__init__(-5.0, None, None, False)
        self.x, self.y, self.w, self.h, self.times, self.rgb = x, y, w, h, times, rgb

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def draw(self, c, res, t):
        k = max([bump(t, t0, 0.05, 0.6) for t0 in self.times] + [0.0])
        if k <= 0.01:
            return
        p = rad(self.x, self.y, self.w * 0.6, [(*self.rgb, int(70 * k)), (*self.rgb, 0)])
        p.setBlendMode(skia.BlendMode.kPlus)
        c.save()
        c.translate(self.x, self.y)
        c.scale(1.0, self.h / self.w)
        c.translate(-self.x, -self.y)
        c.drawCircle(self.x, self.y, self.w * 0.6, p)
        c.restore()


# ------------------------------------------------------------------ split flaps
def flap_body(c, x, y, w, h, a, face=FLAP):
    r = min(w, h) * 0.07
    c.drawRRect(rrect(x, y, x + w, y + h, r),
                lin(0, y, 0, y + h, [(*shade(face, 1.22), int(255 * a)), (*face, int(255 * a)),
                                     (*shade(face, 0.78), int(255 * a)), (*shade(face, 0.62), int(255 * a))],
                    [0.0, 0.49, 0.51, 1.0]))


def draw_flap(c, res, x, y, w, h, old, new, u, ink_old, ink_new, a, font="flap", size_k=0.74):
    """One split-flap module at (x, y) (top-left), w x h, going from character `old` to `new`; u = flip progress
    (<= 0: still old, >= 1: settled on new). Mid-flip: the top shows new, the bottom old, and the flap falls about the
    hinge (first old's top half folding down, then new's bottom half unfolding)."""
    hy = y + h / 2
    size = h * size_k
    base = hy + size * 0.355                             # Sofia Sans caps / figures: centred on the split
    top = skia.Rect.MakeLTRB(x - 1, y - 1, x + w + 1, hy)
    bot = skia.Rect.MakeLTRB(x - 1, hy, x + w + 1, y + h + 1)

    def half(rect, ch, ink, dark=0.0):
        c.save()
        c.clipRect(rect)
        flap_body(c, x, y, w, h, a)
        if ch and ch != " ":
            dtext(c, res, ch, x + w / 2, base, size, font, paint(ink, 0.97 * a), 0.0, "center")
        if dark > 0.005:
            c.drawRect(rect, paint((0, 0, 0), dark * a))
        c.restore()

    if u >= 1.0:
        half(top, new, ink_new)
        half(bot, new, ink_new)
    elif u <= 0.0:
        half(top, old, ink_old)
        half(bot, old, ink_old)
    else:
        half(top, new, ink_new)
        half(bot, old, ink_old)
        if u < 0.5:
            k = math.cos(math.pi * u)
            c.save()
            c.translate(0, hy)
            c.scale(1.0, max(k, 0.002))
            c.translate(0, -hy)
            half(top, old, ink_old, 0.6 * (1 - k))
            c.restore()
        else:
            k = -math.cos(math.pi * u)
            c.save()
            c.translate(0, hy)
            c.scale(1.0, max(k, 0.002))
            c.translate(0, -hy)
            half(bot, new, ink_new, 0.4 * (1 - k))
            c.restore()
    sw = max(2.0, h * 0.022)
    c.drawRect(skia.Rect.MakeLTRB(x, hy - sw / 2, x + w, hy + sw / 2), paint((5, 5, 6), 0.95 * a))
    c.drawRect(skia.Rect.MakeLTRB(x - w * 0.035, hy - h * 0.05, x + w * 0.02, hy + h * 0.05), paint(ALU, 0.6 * a))
    c.drawRect(skia.Rect.MakeLTRB(x + w * 0.98, hy - h * 0.05, x + w * 1.035, hy + h * 0.05), paint(ALU, 0.6 * a))


def align_text(text, n, align):
    text = text[:n]
    if align == "right":
        return text.rjust(n)
    if align == "center":
        p = (n - len(text)) // 2
        return (" " * p + text).ljust(n)
    return text.ljust(n)


class FlapRow(It):
    """A row of n split-flap modules. states: [(t, text, ink)] in time order; each module flips only when its
    character changes, left to right with a small stagger. The first state may be blank ('')."""
    z = 60

    def __init__(self, x, y, n, mw_, mh, states, gap=None, stagger=0.03, dur=0.16, align="left", t_in=-5.0,
                 t_out=None, font="flap", size_k=0.74, z=None, sound=True):
        super().__init__(t_in, t_out, z, False)
        self.x, self.y, self.n, self.mw, self.mh = x, y, n, mw_, mh
        self.gap = mw_ * 0.08 if gap is None else gap
        self.dur, self.font, self.size_k, self.sound = dur, font, size_k, sound
        self.timeline = [[(-99.0, " ", WHITE)] for _ in range(n)]
        self.flips = []
        for (ts, text, ink) in states:
            chars = align_text(text, n, align)
            k = 0
            for i in range(n):
                prev = self.timeline[i][-1]
                if chars[i] != prev[1] or (chars[i] != " " and ink != prev[2]):
                    tt = ts + stagger * k
                    self.timeline[i].append((tt, chars[i], ink))
                    self.flips.append(tt)
                    k += 1

    def width(self):
        return self.n * self.mw + (self.n - 1) * self.gap

    def mx(self, i):
        return self.x + i * (self.mw + self.gap)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 60, self.y - 60, self.x + self.width() + 60, self.y + self.mh + 60)

    def cues(self):
        return []

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.2)
        if a <= 0.01:
            return
        for i in range(self.n):
            tl = self.timeline[i]
            j = max(k for k in range(len(tl)) if tl[k][0] <= t) if t >= tl[0][0] else 0
            cur = tl[j]
            prev = tl[j - 1] if j > 0 else tl[0]
            u = ramp(t, cur[0], self.dur) if j > 0 else 1.0
            draw_flap(c, res, self.mx(i), self.y, self.mw, self.mh, prev[1], cur[1], u, prev[2], cur[2], a,
                      self.font, self.size_k)


class Housing(It):
    """A split-flap board's housing: a black case in a brushed-aluminium frame, with a soft shadow on the slats."""
    z = 50

    def __init__(self, x0, y0, x1, y1, t_in=-5.0, rim=26.0, t_out=None):
        super().__init__(t_in, t_out, None, False)
        self.r = (x0, y0, x1, y1)
        self.rim = rim

    def bounds(self, res):
        x0, y0, x1, y1 = self.r
        return skia.Rect.MakeLTRB(x0 - 300, y0 - 300, x1 + 300, y1 + 400)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.25)
        if a <= 0.01:
            return
        x0, y0, x1, y1 = self.r
        rect = skia.Rect.MakeLTRB(x0, y0, x1, y1)
        soft_shadow(c, res, rect, 0.85 * a, dy=60.0)
        rim = self.rim
        c.drawRRect(rrect(x0, y0, x1, y1, rim * 1.2),
                    lin(x0, y0, x1, y1, [(*shade(ALU, 1.15), int(255 * a)), (*shade(ALU, 0.8), int(255 * a)),
                                         (*shade(ALU, 1.05), int(255 * a)), (*shade(ALU, 0.7), int(255 * a))],
                        [0.0, 0.4, 0.62, 1.0]))
        c.drawRRect(rrect(x0 + rim, y0 + rim, x1 - rim, y1 - rim, rim * 0.5), paint((10, 10, 11), a))
        c.drawRRect(rrect(x0 + rim, y0 + rim, x1 - rim, y1 - rim, rim * 0.5),
                    paint((255, 255, 255), 0.10 * a, stroke=3.0))


class FlapWall(It):
    """The true-scale mosaic: cols x rows small flaps (1 flap = 0.01%). states: [(t0, sweep, codes, refresh)], codes =
    an int array (cols*rows) of palette indices; each state lands as a wave in reading order (the board updating row
    by row); refresh=True makes every flap flip even where its colour stays."""
    z = 55

    def __init__(self, x0, y0, cols, rows, cell, states, gap=4.0, dur=0.14, t_in=-5.0):
        super().__init__(t_in, None, None, False)
        self.x0, self.y0, self.cols, self.rows, self.cell, self.gap, self.dur = x0, y0, cols, rows, cell, gap, dur
        n = cols * rows
        idx = np.arange(n)
        rng = np.random.default_rng(1720)
        order = idx / n
        jit = rng.uniform(0.0, 1.0, n)
        self.states = []
        for (t0, sweep, codes, refresh) in states:
            tt = t0 + sweep * order + 0.05 * jit
            self.states.append((np.asarray(codes, np.int16), tt, refresh))
        self.flip_runs = [(t0, t0 + sweep) for (t0, sweep, _, _) in states[1:]]

    @property
    def x1(self):
        return self.x0 + self.cols * self.cell

    @property
    def y1(self):
        return self.y0 + self.rows * self.cell

    def cell_xy(self, i):
        r, c_ = divmod(i, self.cols)
        return self.x0 + c_ * self.cell, self.y0 + r * self.cell

    def range_rects(self, a, b):
        C = self.cols
        ra, ca = divmod(a, C)
        rb, cb = divmod(b - 1, C)
        cb += 1
        if ra == rb:
            return [(ca, ra, cb, ra + 1)]
        out = [(ca, ra, C, ra + 1)]
        if rb > ra + 1:
            out.append((0, ra + 1, C, rb))
        out.append((0, rb, cb, rb + 1))
        return out

    def range_path(self, a, b, inset=0.0):
        path = None
        for (c0, r0, c1, r1) in self.range_rects(a, b):
            p = skia.Path()
            p.addRect(skia.Rect.MakeLTRB(self.x0 + c0 * self.cell + inset, self.y0 + r0 * self.cell + inset,
                                         self.x0 + c1 * self.cell - inset, self.y0 + r1 * self.cell - inset))
            path = p if path is None else skia.Op(path, p, skia.PathOp.kUnion_PathOp)
        return path

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 100, self.y0 - 100, self.x1 + 100, self.y1 + 100)

    def state_at(self, t):
        codes0 = self.states[0][0]
        cur = codes0.copy()
        prev = codes0.copy()
        tf_ = np.full(cur.shape, -99.0)
        refr = np.zeros(cur.shape, bool)
        for (codes, tt, refresh) in self.states[1:]:
            m = t >= tt
            if not m.any():
                continue
            prev[m] = cur[m]
            cur[m] = codes[m]
            tf_[m] = tt[m]
            refr[m] = refresh
        anim = (t - tf_ < self.dur) & ((prev != cur) | refr)
        return cur, prev, tf_, anim

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.2)
        if a <= 0.01:
            return
        cur, prev, tf_, anim = self.state_at(t)
        C, R, s = self.cols, self.rows, self.cell
        x0, y0 = self.x0, self.y0
        v = res.view
        r_lo = max(0, int((v.top() - y0) // s) - 1)
        r_hi = min(R, int((v.bottom() - y0) // s) + 2)
        if r_hi <= r_lo:
            return
        c.drawRect(skia.Rect.MakeLTRB(x0, y0 + r_lo * s, self.x1, y0 + r_hi * s), paint((7, 7, 8), a))
        grid = cur.reshape(R, C)
        an = anim.reshape(R, C)
        pts = {}
        for r in range(r_lo, r_hi):
            row = grid[r].copy()
            row[an[r]] = -1
            edges = np.flatnonzero(np.diff(row)) + 1
            starts = np.concatenate([[0], edges])
            ends = np.concatenate([edges, [C]])
            y = y0 + r * s
            for c0, c1 in zip(starts, ends):
                code = int(row[c0])
                if code < 0:
                    continue
                pts.setdefault(code, []).append(skia.Rect.MakeLTRB(x0 + c0 * s, y, x0 + c1 * s, y + s))
        for code, rects in pts.items():
            p = paint(PAL[code], a)
            for rr in rects:
                c.drawRect(rr, p)
        # flaps mid-flip: the top half already new, the bottom half still old, a dark falling flap between
        ii = np.flatnonzero(anim)
        if len(ii):
            ii = ii[(ii // C >= r_lo) & (ii // C < r_hi)]
            u = np.clip((t - tf_[ii]) / self.dur, 0, 1)
            for i, uu in zip(ii, u):
                cx_, cy_ = x0 + (i % C) * s, y0 + (i // C) * s
                c.drawRect(skia.Rect.MakeLTRB(cx_, cy_, cx_ + s, cy_ + s / 2), paint(PAL[int(cur[i])], a))
                c.drawRect(skia.Rect.MakeLTRB(cx_, cy_ + s / 2, cx_ + s, cy_ + s), paint(PAL[int(prev[i])], a))
                k = abs(math.cos(math.pi * uu))
                if uu < 0.5:
                    c.drawRect(skia.Rect.MakeLTRB(cx_, cy_ + s / 2 - k * s / 2, cx_ + s, cy_ + s / 2),
                               paint(shade(PAL[int(prev[i])], 0.55 + 0.45 * k), a))
                else:
                    c.drawRect(skia.Rect.MakeLTRB(cx_, cy_ + s / 2, cx_ + s, cy_ + s / 2 + k * s / 2),
                               paint(shade(PAL[int(cur[i])], 0.55 + 0.45 * k), a))
        # the lower half of every flap a shade darker, then the gaps and the split lines
        yb, ye = y0 + r_lo * s, y0 + r_hi * s
        dk = paint((0, 0, 0), 0.20 * a)
        for r in range(r_lo, r_hi):
            y = y0 + r * s
            c.drawRect(skia.Rect.MakeLTRB(x0, y + s / 2, self.x1, y + s), dk)
        gp = paint((6, 6, 7), a)
        g = self.gap
        for k in range(C + 1):
            x = x0 + k * s
            c.drawRect(skia.Rect.MakeLTRB(x - g / 2, yb, x + g / 2, ye), gp)
        for r in range(r_lo, r_hi + 1):
            y = y0 + r * s
            c.drawRect(skia.Rect.MakeLTRB(x0, y - g / 2, self.x1, y + g / 2), gp)
        sp = paint((4, 4, 5), 0.85 * a)
        for r in range(r_lo, r_hi):
            y = y0 + r * s + s / 2
            c.drawRect(skia.Rect.MakeLTRB(x0, y - 0.9, self.x1, y + 0.9), sp)


class RangeGlow(It):
    """Light a run of flaps on the wall (cells a..b-1 in reading order): a bright rim and a soft added glow."""
    z = 62

    def __init__(self, wall, a, b, t_in, t_out=None, rgb=WHITE, pulse=True, width=14.0):
        super().__init__(t_in, t_out, None, False)
        self.wall, self.a, self.b, self.rgb, self.pulse, self.width = wall, a, b, rgb, pulse, width
        self._path = None

    def path(self):
        if self._path is None:
            self._path = self.wall.range_path(self.a, self.b)
        return self._path

    def bounds(self, res):
        return self.wall.bounds(res)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.15)
        if a <= 0.01:
            return
        k = 1.0 + (0.8 * bump(t, self.t_in, 0.06, 0.7) if self.pulse else 0.0)
        p = self.path()
        g = paint(self.rgb, 0.16 * a * k)
        g.setBlendMode(skia.BlendMode.kPlus)
        c.drawPath(p, g)
        c.drawPath(p, paint(self.rgb, 0.55 * a * k, stroke=self.width * 2.2, blur=self.width * 1.5))
        c.drawPath(p, paint(self.rgb, 0.95 * a, stroke=self.width))


class Ghost(It):
    """A dashed outline of an earlier block on the wall (kept for comparison), with its small tag."""
    z = 63

    def __init__(self, wall, a, b, t_in, t_out, rgb=YEL):
        super().__init__(t_in, t_out, None, False)
        self.wall, self.a, self.b, self.rgb = wall, a, b, rgb

    def bounds(self, res):
        return self.wall.bounds(res)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.25)
        if a <= 0.01:
            return
        p = self.wall.range_path(self.a, self.b, 6.0)
        gp = paint(self.rgb, 0.95 * a, stroke=16.0)
        gp.setPathEffect(skia.DashPathEffect.Make([70.0, 46.0], 0.0))
        c.drawPath(p, paint((0, 0, 0), 0.5 * a, stroke=30.0, blur=10.0))
        c.drawPath(p, gp)


class FlapBlock(It):
    """n flaps in a block `cols` wide, standing on (x0, y_base) and growing up row by row: flap k (from the bottom
    left) flips from blank to rgb at t_fill + sweep * k / n."""
    z = 56

    def __init__(self, x0, y_base, n, cols, cell, rgb, t_in, t_fill, sweep=0.7, gap=4.0, dur=0.13):
        super().__init__(t_in, None, None, False)
        self.x0, self.yb, self.n, self.cols, self.cell, self.rgb = x0, y_base, n, cols, cell, rgb
        self.t_fill, self.sweep, self.gap, self.dur = t_fill, sweep, gap, dur
        self.rows = -(-n // cols)

    def top(self):
        return self.yb - self.rows * self.cell

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 100, self.top() - 100, self.x0 + self.cols * self.cell + 100, self.yb + 100)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.2)
        if a <= 0.01:
            return
        s, g = self.cell, self.gap
        ps = {}
        for k in range(self.n):
            r, cc = divmod(k, self.cols)
            x = self.x0 + cc * s
            y = self.yb - (r + 1) * s
            tk = self.t_fill + self.sweep * k / self.n
            u = ramp(t, tk, self.dur)
            rect = skia.Rect.MakeLTRB(x + g / 2, y + g / 2, x + s - g / 2, y + s - g / 2)
            if u >= 1.0:
                ps.setdefault("on", []).append(rect)
            elif u <= 0.0:
                ps.setdefault("off", []).append(rect)
            else:
                c.drawRect(skia.Rect.MakeLTRB(rect.left(), rect.top(), rect.right(), y + s / 2), paint(self.rgb, a))
                c.drawRect(skia.Rect.MakeLTRB(rect.left(), y + s / 2, rect.right(), rect.bottom()), paint(C_OFF, a))
                kk = abs(math.cos(math.pi * u))
                if u < 0.5:
                    c.drawRect(skia.Rect.MakeLTRB(rect.left(), y + s / 2 - kk * s / 2, rect.right(), y + s / 2),
                               paint(shade(C_OFF, 0.6), a))
                else:
                    c.drawRect(skia.Rect.MakeLTRB(rect.left(), y + s / 2, rect.right(), y + s / 2 + kk * s / 2),
                               paint(shade(self.rgb, 0.6 + 0.4 * kk), a))
        for key, rgb in (("off", C_OFF), ("on", self.rgb)):
            p = paint(rgb, a)
            for rr in ps.get(key, []):
                c.drawRect(rr, p)
        dk = paint((0, 0, 0), 0.20 * a)
        sp = paint((4, 4, 5), 0.85 * a)
        for k in range(self.n):
            r, cc = divmod(k, self.cols)
            x = self.x0 + cc * s
            y = self.yb - (r + 1) * s
            c.drawRect(skia.Rect.MakeLTRB(x + g / 2, y + s / 2, x + s - g / 2, y + s - g / 2), dk)
            c.drawRect(skia.Rect.MakeLTRB(x + g / 2, y + s / 2 - 0.9, x + s - g / 2, y + s / 2 + 0.9), sp)


# ------------------------------------------------------------------ wayfinding signs
def picto(c, res, kind, x, y, s, a, bg=YEL, fg=INK):
    """A wayfinding pictogram in a rounded square (x, y = top-left, s = side): '?' or an arrow."""
    c.drawRRect(rrect(x, y, x + s, y + s, s * 0.1), paint(bg, a))
    if kind == "?":
        dtext(c, res, "?", x + s / 2, y + s * 0.80, s * 0.86, "signb", paint(fg, a), 0.0, "center")
    elif kind == "arrow":
        p = skia.Path()
        m = s * 0.18
        sh = s * 0.11
        hx = x + s * 0.56
        p.moveTo(x + m, y + s / 2 - sh)
        p.lineTo(hx, y + s / 2 - sh)
        p.lineTo(hx, y + m)
        p.lineTo(x + s - m, y + s / 2)
        p.lineTo(hx, y + s - m)
        p.lineTo(hx, y + s / 2 + sh)
        p.lineTo(x + m, y + s / 2 + sh)
        p.close()
        c.drawPath(p, paint(fg, a))


class Sign(It):
    """A hanging wayfinding sign: two steel rods from the ceiling, a panel (graphite or signal yellow), an optional
    pictogram, rows of type (draw_row; dy = baseline from the panel top)."""
    z = 58

    def __init__(self, x0, y0, x1, y1, rows, t_in, style="graphite", pic=None, pic_t=None, t_out=None, rod=1500.0):
        super().__init__(t_in, t_out, None, False)
        self.r = (x0, y0, x1, y1)
        self.rows, self.style, self.pic, self.pic_t, self.rod = rows, style, pic, pic_t, rod

    def bounds(self, res):
        x0, y0, x1, y1 = self.r
        return skia.Rect.MakeLTRB(x0 - 300, y0 - self.rod - 100, x1 + 300, y1 + 400)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.25)
        if a <= 0.01:
            return
        x0, y0, x1, y1 = self.r
        drop = (1 - ease_out_back(ramp(t, self.t_in, 0.35), 1.2)) * -120.0 if self.t_in > -1.0 else 0.0
        c.save()
        c.translate(0, drop)
        for rx in (x0 + (x1 - x0) * 0.18, x1 - (x1 - x0) * 0.18):
            c.drawRect(skia.Rect.MakeLTRB(rx - 9, y0 - self.rod, rx + 9, y0 + 10),
                       lin(rx - 9, 0, rx + 9, 0, [(*shade(ALU, 0.6), int(255 * a)), (*ALU, int(255 * a)),
                                                  (*shade(ALU, 0.5), int(255 * a))]))
        rect = skia.Rect.MakeLTRB(x0, y0, x1, y1)
        soft_shadow(c, res, rect, 0.8 * a, dy=70.0)
        face = YEL if self.style == "yellow" else GRAPH
        c.drawRRect(rrect(x0, y0, x1, y1, 30.0),
                    lin(0, y0, 0, y1, [(*shade(face, 1.08), int(255 * a)), (*face, int(255 * a)),
                                       (*shade(face, 0.88), int(255 * a))]))
        c.drawRRect(rrect(x0, y0, x1, y1, 30.0), paint((255, 255, 255), 0.18 * a, stroke=5.0))
        c.drawRRect(rrect(x0 + 6, y0 + 6, x1 - 6, y1 - 6, 26.0), paint((0, 0, 0), 0.25 * a, stroke=4.0))
        if self.pic:
            kind, px, py, ps = self.pic
            pa = a if self.pic_t is None else a * ramp(t, self.pic_t, 0.12)
            if pa > 0.01:
                picto(c, res, kind, px, py, ps, pa)
        for row in self.rows:
            draw_row(c, res, row, row.get("x", x0 + 120.0), y0 + row["dy"], a, t)
        c.restore()


# ------------------------------------------------------------------ the frame's own bands
class Band(Item):
    """Bottom: from y down, the wall in deep shade (opaque: nothing behind the captions). Top: a soft shade (the
    player's icons)."""
    z = 95

    def __init__(self, y, top, soft=0.022):
        super().__init__(-5.0, None, None, False)
        self.y, self.top, self.soft = y, top, soft

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, Hh = size.width(), size.height()
        m = c.getTotalMatrix()
        c.save()
        c.resetMatrix()
        if self.top:
            y0, y1 = Hh * (self.y + self.soft / 2), Hh * (self.y - self.soft / 2)
            r = skia.Rect.MakeLTRB(0, 0, W, y0)
        else:
            y0, y1 = Hh * (self.y - self.soft / 2), Hh * (self.y + self.soft / 2)
            r = skia.Rect.MakeLTRB(0, y0, W, Hh)
        c.saveLayer(r, None)
        if not self.top:
            c.drawRect(r, paint(BG, 1.0))
            c.save()
            c.clipRect(r)
            c.setMatrix(m)
            wall_base(c, res, res.view)
            c.restore()
            c.drawRect(r, lin(0, y0, 0, Hh, [(4, 4, 6, 222), (4, 4, 6, 238), (2, 2, 4, 248)], [0.0, 0.3, 1.0]))
        else:
            c.drawRect(r, lin(0, 0, 0, y0, [(3, 3, 6, 190), (4, 4, 7, 100)]))
        mk = lin(0, y0, 0, y1, [(0, 0, 0, 0), (0, 0, 0, 255)])
        mk.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(skia.Rect.MakeLTRB(0, min(y0, y1), W, max(y0, y1)), mk)
        c.restore()
        c.restore()


class Disclaimer(Item):
    """The fixed lines just under the scene, all film long."""
    z = 97

    def __init__(self, lines, frac_y=0.684, size_frac=0.0150, gap=0.022):
        super().__init__(-5.0, None, None, False)
        self.lines, self.fy, self.fs, self.gap = lines, frac_y, size_frac, gap

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, Hh = size.width(), size.height()
        c.save()
        c.resetMatrix()
        fs = min([Hh * self.fs] + [fit(s, 0.76 * W, "note", 0.03) for s in self.lines])
        for i, s in enumerate(self.lines):
            x, y = 0.465 * W, Hh * (self.fy + i * self.gap)
            dtext(c, res, s, x, y, fs, "note", paint((0, 0, 0), 0.6, blur=fs * 0.25), 0.03, "center")
            dtext(c, res, s, x, y, fs, "note", paint((226, 226, 222), 0.95), 0.03, "center")
        c.restore()


# ------------------------------------------------------------------ the film
def codes_for(parts):
    """[(n, code), ...] in reading order -> an int array of N_FLAPS palette indices."""
    out = np.concatenate([np.full(n, k, np.int16) for n, k in parts])
    assert len(out) == F.N_FLAPS, len(out)
    return out


def build_film(doc):
    global DUR
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    DUR = dur
    BOARD.make()
    look = dict(board="charcoal.png", bg=BG, grade=(1.0, 1.0, 1.02), grain=0.018, glow=0.20, vignette=0.42,
                curve=0.14, dim=DIM)
    film = Film(dur, fps=30, look=look)
    kit.use_look("charcoal")
    film.fade_in, film.fade_out = 0.0, 0.0                       # the last frame IS the first frame
    film.room_tone = []
    add = film.add
    film._frames = []

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.40, zmax=1.6, radius=None, anchor="center"):
        zw, zh = (RIGHT_F - LEFT_F) * FW / (x1 - x0), (BOT_F - TOP_F) * FH / (y1 - y0)
        z = min(zmax, zw, zh) * k
        if anchor == "top":                                  # the box's top on the top margin
            y1 = y0 + (BOT_F - TOP_F) * FH / z
        film._frames.append((round(t, 2), round(zw, 3), round(zh, 3)))
        cx = (x0 + x1) / 2 + (0.5 - (LEFT_F + RIGHT_F) / 2) * FW / z
        cy = (y0 + y1) / 2 + (0.5 - (TOP_F + BOT_F) / 2) * FH / z
        film.cam(t, cx, cy, z, rot)
        lx, ly = light or ((x0 + x1) / 2, (y0 + y1) / 2)
        film.focus(t, lx, ly, radius or 0.80 * FH / z, strength)
        return z

    def sh(b, dx=0.0, dy=0.0):
        return (b[0] + dx, b[1] + dy, b[2] + dx, b[3] + dy)

    # ------------------------------------------------------------ word times
    t1_64 = W(1, "Sixty")
    t2_much, t2_msci, t2_all, t2_world, t2_am = W(2, "much"), W(2, "MSCI's"), W(2, "All"), W(2, "World"), \
        W(2, "American")
    t3_am, t3_four, t3_world, t3_ppl = W(3, "America"), W(3, "four"), W(3, "world's"), W(3, "people")
    t4_next, t4_japan, t4_five = W(4, "Next"), W(4, "Japan"), W(4, "five")
    t5_brit, t5_tai, t5_can, t5_three, t5_each = W(5, "Britain"), W(5, "Taiwan"), W(5, "Canada"), W(5, "three"), \
        W(5, "each")
    t6_india, t6_one = W(6, "India"), W(6, "one")
    t7_why, t7_weights, t7_market, t7_value = W(7, "Why"), W(7, "weights"), W(7, "market"), W(7, "value")
    t8_am, t8_giants = W(8, "America"), W(8, "giants")
    t9_nine, t9_ten, t9_hold, t9_am = W(9, "Nine"), W(9, "ten"), W(9, "holdings"), W(9, "American")
    t10_apple, t10_five, t10_more, t10_japan = W(10, "Apple"), W(10, "five"), W(10, "More"), W(10, "Japan")
    t11_mix, t11_19, t11_japan, t11_40, t11_mkt = W(11, "mix"), W(11, "nineteen"), W(11, "Japan"), W(11, "forty"), \
        W(11, "market")
    t12_am, t12_29 = W(12, "America"), W(12, "twenty")
    t13_head, t13_mkt, t13_mostly, t13_am = W(13, "headlines"), W(13, "market"), W(13, "mostly"), W(13, "American")
    t14_today, t14_share = W(14, "Today"), W(14, "share")

    board = Slats()
    film.items[film.items.index(film.board)] = board
    film.board = board
    clusters = {}
    AX = X1 - HW + 40.0                                         # left edge of the type, column 1
    CW = 2 * HW - 80.0                                          # usable width of a cluster (3320)

    # ============================================================ A HOOK (frame 0; line 1; the loop)
    q_size = min(330.0, min(fit(s, CW, "signb") for s in F.Q_TXT))
    QL = q_size * 1.06
    QY = -3700.0                                                # baseline of the first question row
    q_rows = [dict(text=s, dy=QY + k * QL, size=q_size, font="signb", kind="yel" if k == 2 else "white")
              for k, s in enumerate(F.Q_TXT)]
    # 64.66% on six split-flap modules in a housing
    NM = len(F.HOOK_NUM)
    MOD_W, MOD_H = 486.0, 700.0
    MGAP = 34.0
    num_w = NM * MOD_W + (NM - 1) * MGAP
    HX0 = X1 - num_w / 2
    HY0 = QY + 2 * QL + q_size * 0.30 + 220.0
    PADH = 70.0
    hook_items = [add(Housing(HX0 - PADH, HY0 - PADH, HX0 + num_w + PADH, HY0 + MOD_H + PADH))]
    hook_num = FlapRow(HX0, HY0, NM, MOD_W, MOD_H, [(-99.0, F.HOOK_NUM, YEL)], gap=MGAP, font="flapb", size_k=0.80)
    hook_items.append(add(hook_num))
    add(Flash(X1, HY0 + MOD_H / 2, num_w * 0.62, MOD_H * 0.9, (t1_64 - 0.03,)))
    KICK_Y = HY0 + MOD_H + PADH + 330.0
    kick_size = min(300.0, fit(F.HOOK_KICK, CW, "signb", 0.04))
    SUB_Y = KICK_Y + 230.0
    sub_size = min(150.0, fit(F.HOOK_SUB, CW, "note", 0.03))
    hook_items.append(add(Words(AX, 0.0, q_rows + [
        dict(text=F.HOOK_KICK, dy=KICK_Y, size=kick_size, font="signb", kind="yel", track=0.04),
        dict(text=F.HOOK_SUB, dy=SUB_Y, size=sub_size, font="note", kind="mute", track=0.03),
    ], w=3400.0)))
    A_TOP = QY - q_size * 0.78 - 40.0
    A_BOT = SUB_Y + 80.0
    bA = (X1 - HW, A_TOP, X1 + HW, A_BOT)
    clusters["A"] = bA

    # ============================================================ B THE FLAP WALL (lines 2-3, 11-12)
    CELL = 32.0
    WALL_W = F.COLS * CELL                                      # 3200
    B_TOP = A_BOT + 420.0
    h_head = min(230.0, fit(F.B_HEAD, CW, "signb", 0.02))
    HEAD_Y = B_TOP + h_head * 0.74
    SUBH_Y = HEAD_Y + 200.0
    WX0 = X1 - WALL_W / 2
    WY0 = SUBH_Y + 190.0
    WY1 = WY0 + F.ROWS * CELL
    PADW = 50.0
    add(Housing(WX0 - PADW, WY0 - PADW, WX0 + WALL_W + PADW, WY1 + PADW, rim=22.0))
    # the wall's states
    c26 = codes_for([(F.W_US, US), (F.W_JP, JP), (F.W_UK, UK), (F.W_TW, TW), (F.W_CA, CA), (F.W_REST, REST),
                     (F.W_IN, REST)])
    c26i = codes_for([(F.W_US, US), (F.W_JP, JP), (F.W_UK, UK), (F.W_TW, TW), (F.W_CA, CA), (F.W_REST, REST),
                      (F.W_IN, IN)])
    cppl = codes_for([(F.W_PPL, US), (F.N_FLAPS - F.W_PPL, PPL)])
    c89 = codes_for([(F.W89_JP, JP), (F.W89_US, US), (F.W89_REST, REST)])
    t_refresh = t2_much - 0.1                                   # line 2: the board updates (same colours)
    t_ppl = t3_am - 0.15                                        # line 3: the people (done by 'four')
    t_back = E(3) + 0.12                                        # back to the stocks before 'Japan'
    t_89 = t11_19 - 0.55                                        # 1989 (done by 'eighty-nine')
    t_end = L(14) - 0.05                                        # the loop: back to Nov 2026 as line 14 starts
    SW = 0.75
    assert t_ppl + SW + 0.05 < t3_four + 0.05, ("people wave late", t_ppl, t3_four)
    wall = FlapWall(WX0, WY0, F.COLS, F.ROWS, CELL, [
        (-99.0, 0.0, c26, False),
        (t_refresh, 0.9, c26, True),
        (t_ppl, SW, cppl, False),
        (t_back, 0.6, c26, False),
        (t6_india - 0.12, 0.25, c26i, False),
        (L(8), 0.25, c26, False),                               # unseen (the camera is on the top-10 board)
        (t_89, SW, c89, False),
        (t_end, 0.7, c26, False),
    ])
    add(wall)
    wall_runs = [(t_refresh, t_refresh + 0.9), (t_ppl, t_ppl + SW), (t_back, t_back + 0.6),
                 (t6_india - 0.12, t6_india + 0.13), (t_89, t_89 + SW), (t_end, t_end + 0.7)]
    # the header: three versions (stocks, people, 1989), each flipping in as its wave passes
    t_ppl_lab = t_ppl + 0.05
    t_89_lab = t_89 + 0.05
    t_end_lab = t_end + 0.05
    head_rows = []
    for text, sub, t0, t1 in ((F.B_HEAD, F.B_SUB, None, t_ppl_lab), (F.B_PPL_HEAD, F.B_PPL_SUB, t_ppl_lab, t_back),
                              (F.B_HEAD, F.B_SUB, t_back + 0.02, t_89_lab), (F.B89_HEAD, F.B89_SUB, t_89_lab, t_end_lab),
                              (F.B_HEAD, F.B_SUB, t_end_lab, None)):
        hs_ = min(h_head, fit(text, CW, "signb", 0.02))
        ss_ = min(150.0, fit(sub, CW, "note", 0.03))
        t0 = None if t0 is None else t0 + 0.2                   # the old line is gone before the new one lands
        head_rows += [dict(text=text, dy=HEAD_Y, size=hs_, font="signb", kind="white", track=0.02, t=t0, t_off=t1),
                      dict(text=sub, dy=SUBH_Y, size=ss_, font="note", kind="mute", track=0.03, t=t0, t_off=t1)]
    add(Words(AX, 0.0, head_rows, w=3400.0))
    # under the wall: the key, the source (three versions)
    KEY_Y = WY1 + PADW + 200.0
    SRC_Y = KEY_Y + 215.0
    key_txt = f"{F.B_KEY}{F.DOT}{F.B_KEY2}"
    k_size = min(185.0, fit(key_txt, CW, "sign", 0.03))
    foot = [dict(text=key_txt, dy=KEY_Y, size=k_size, font="sign", kind="white", track=0.03)]
    for text, t0, t1 in ((F.B_SRC, None, t_ppl_lab), (F.B_PPL_SRC, t_ppl_lab, t_back), (F.B_SRC, t_back + 0.02, t_89_lab),
                         (F.B89_SRC, t_89_lab, t_end_lab), (F.B_SRC, t_end_lab, None)):
        t0 = None if t0 is None else t0 + 0.2
        foot.append(dict(text=text, dy=SRC_Y, size=min(165.0, fit(text, CW, "note", 0.03)), font="note", kind="mute",
                         track=0.03, t=t0, t_off=t1))
    wall_foot = add(Words(AX, 0.0, foot, w=3400.0))
    wall_foot.away = (t5_brit, L(11) - 0.2)                     # off while the camera is down on the list
    # labels on the wall
    us_rows = math.ceil(F.W_US / F.COLS)                        # 65 rows hold the US block
    LX = WX0 + 120.0
    us_num = min(900.0, fit(F.B_US_PCT, WALL_W - 240.0, "signb"))
    us_lab = min(300.0, fit(F.B_US, WALL_W - 240.0, "signb", 0.04))
    US_LAB_Y = WY0 + 7 * CELL + us_lab * 0.74
    US_NUM_Y = US_LAB_Y + 90.0 + us_num * 0.74
    wl = []
    t_lab_end = max(E(14) + 0.12, L(14) + 0.5 + 0.85) - 0.6      # = t_A - 0.6: gone before the camera is back on A
    us_windows = [(t_refresh + 0.35, t_ppl_lab - 0.05), (L(11) - 0.3, t_89_lab - 0.05), (t_end + 0.5, t_lab_end)]
    for t0, t1 in us_windows:
        wl += [dict(text=F.B_US, dy=US_LAB_Y, size=us_lab, font="signb", kind="ink", track=0.04, t=t0, t_off=t1),
               dict(text=F.B_US_PCT, dy=US_NUM_Y, size=us_num, font="signb", kind="ink", track=0.0, t=t0, t_off=t1)]
    # people: the 420 yellow flaps sit in rows 0-4; the label below them on the grey
    ppl_rows = math.ceil(F.W_PPL / F.COLS)
    P_LAB_Y = WY0 + (ppl_rows + 3) * CELL + 280.0 * 0.74
    p_num = min(860.0, fit(F.B_PPL_PCT, 1800.0, "signb"))
    P_NUM_Y = P_LAB_Y + 120.0 + p_num * 0.74
    P_TXT_Y = P_NUM_Y + 250.0
    p_txt = min(210.0, fit(F.B_PPL_TXT, WALL_W - 240.0, "sign", 0.03))
    wl += [dict(text="UNITED STATES", dy=P_LAB_Y, size=280.0, font="signb", kind="yel", track=0.04, t=t_ppl + 0.25,
                t_off=t_back - 0.05),
           dict(text=F.B_PPL_PCT, dy=P_NUM_Y, size=p_num, font="signb", kind="yel", track=0.0, t=t3_four - 0.03,
                ph=True, ph_from=t_ppl + 0.25, t_off=t_back - 0.05, ph_rgb=WHITE),
           dict(text=F.B_PPL_TXT, dy=P_TXT_Y, size=p_txt, font="sign", kind="white", track=0.03, t=t3_ppl - 0.1,
                t_off=t_back - 0.05)]
    # the ghost of the 64.66% block, tagged at its lower right
    add(Ghost(wall, 0, F.W_US, t_ppl + SW * 0.7, t_back - 0.1))
    g_size = 200.0
    G_Y = WY0 + us_rows * CELL - 60.0
    wl.append(dict(text=F.B_PPL_GHOST, dy=G_Y, size=g_size, font="signb", kind="yel", track=0.03,
                   t=t3_world - 0.1, t_off=t_back - 0.1))
    # 1989: Japan's 4,000 white flaps (rows 0-39), the US's 2,900 yellow (rows 40-68)
    j_lab = 300.0
    J_LAB_Y = WY0 + 9 * CELL + j_lab * 0.74
    j_num = min(900.0, fit(F.B89_JP_PCT, 1600.0, "signb"))
    J_NUM_Y = J_LAB_Y + 90.0 + j_num * 0.74
    u89_lab, u89_num = 230.0, min(640.0, fit(F.B89_US_PCT, 1300.0, "signb"))
    U89_LAB_Y = WY0 + 41.5 * CELL + u89_lab * 0.74
    U89_NUM_Y = U89_LAB_Y + 70.0 + u89_num * 0.74
    assert J_NUM_Y < WY0 + 40 * CELL - 60.0, "Japan's 1989 label leaves its block"
    assert U89_NUM_Y < WY0 + 69 * CELL - 40.0, "the US 1989 label leaves its block"
    wl += [dict(text=F.B89_JP, dy=J_LAB_Y, size=j_lab, font="signb", kind="ink", track=0.04, t=t11_japan - 0.05,
                t_off=t_end_lab - 0.05),
           dict(text=F.B89_JP_PCT, dy=J_NUM_Y, size=j_num, font="signb", kind="ink", track=0.0, t=t11_40 - 0.03,
                ph=True, ph_from=t11_japan - 0.05, ph_rgb=INK, t_off=t_end_lab - 0.05),
           dict(text=F.B89_US, dy=U89_LAB_Y, size=u89_lab, font="signb", kind="ink", track=0.04, t=t12_am - 0.05,
                t_off=t_end - 0.05 + 0.3),
           dict(text=F.B89_US_PCT, dy=U89_NUM_Y, size=u89_num, font="signb", kind="ink", track=0.0, t=t12_29 - 0.03,
                ph=True, ph_from=t12_am - 0.05, ph_rgb=INK, t_off=t_end - 0.05 + 0.3)]
    add(Words(LX, 0.0, wl, w=3400.0))
    B_BOT = SRC_Y + 80.0
    bB = (X1 - HW, B_TOP - 60.0, X1 + HW, B_BOT)
    clusters["B"] = bB

    # ============================================================ B2 THE DEPARTURES LIST (lines 4-6)
    L_TOP = B_BOT + 600.0
    NL = 14                                                     # chip, 6 name modules, gap, 6 weight modules
    LW = 3320.0
    lmw = LW / (NL + (NL - 1) * 0.07)
    lgap = lmw * 0.07
    lmh = lmw * 1.45
    LPAD = 60.0
    lh_size = 170.0
    LHEAD_Y = L_TOP + LPAD + lh_size * 0.74 + 30.0
    LR0 = LHEAD_Y + 90.0
    lpitch = lmh + 70.0
    LX0 = X1 - (NL * lmw + (NL - 1) * lgap) / 2
    short = {"UNITED STATES": "U.S.", "UNITED KINGDOM": "U.K."}
    row_t = [None, t4_japan - 0.05, t5_brit - 0.05, t5_tai - 0.05, t5_can - 0.05, t6_india - 0.05]
    chip = [US, JP, UK, TW, CA, IN]
    l_rows_y = []
    for k, (_, name, wt) in enumerate(F.LIST_ROWS):
        y = LR0 + k * lpitch + (60.0 if k == 5 else 0.0)
        l_rows_y.append(y)
        nm = short.get(name, name)
        ink = YEL if k == 0 else (C_IN if k == 5 else WHITE)
        t0 = row_t[k]
        st_name = [(-99.0, nm if t0 is None else "", ink)] + ([] if t0 is None else [(t0, nm, ink)])
        add(FlapRow(LX0 + lmw + lgap, y, 6, lmw, lmh, st_name, gap=lgap))
        wt_t = None if t0 is None else (t4_five - 0.05 if k == 1 else t5_three - 0.05 if k in (2, 3, 4)
                                        else t6_one - 0.05)
        st_w = [(-99.0, wt if wt_t is None else "", ink)] + ([] if wt_t is None else [(wt_t, wt, ink)])
        add(FlapRow(LX0 + 8 * (lmw + lgap), y, 6, lmw, lmh, st_w, gap=lgap, align="right", stagger=0.018))
    L_BOT_IN = l_rows_y[-1] + lmh + LPAD
    add(Housing(LX0 - LPAD, L_TOP, LX0 + NL * lmw + (NL - 1) * lgap + LPAD, L_BOT_IN, rim=22.0))

    class Chip(It):
        """The colour chip at the head of a list row: the same flap colour as that market's band on the wall."""
        z = 61

        def __init__(self, x, y, w, h, code, t_in, glow_t=None):
            super().__init__(t_in, None, None, False)
            self.x, self.y, self.w, self.h, self.code, self.glow_t = x, y, w, h, code, glow_t

        def bounds(self, res):
            return skia.Rect.MakeXYWH(self.x - 100, self.y - 100, self.w + 200, self.h + 200)

        def draw(self, c, res, t):
            a = self.fade(t) * self.appear(t, 0.15)
            if a <= 0.01:
                return
            m = self.w * 0.16
            r = skia.Rect.MakeLTRB(self.x + m, self.y + self.h * 0.22, self.x + self.w - m, self.y + self.h * 0.78)
            c.drawRRect(skia.RRect.MakeRectXY(r, 10, 10), paint(PAL[self.code], a))
            if self.glow_t is not None:
                k = bump(t, self.glow_t, 0.05, 0.8)
                if k > 0.01:
                    g = paint(PAL[self.code], 0.6 * k * a, blur=40.0)
                    g.setBlendMode(skia.BlendMode.kPlus)
                    c.drawRRect(skia.RRect.MakeRectXY(r, 10, 10), g)

    for k in range(6):
        add(Chip(LX0, l_rows_y[k], lmw, lmh, chip[k], -5.0 if row_t[k] is None else row_t[k],
                 None if row_t[k] is None else row_t[k]))
    # the date over the board, then the header labels above the columns
    add(Words(AX, 0.0, [dict(text=F.LIST_DATE, dy=L_TOP - 90.0, size=min(160.0, fit(F.LIST_DATE, CW, "note", 0.03)),
                             font="note", kind="mute", track=0.03)], w=3400.0))
    add(Words(0.0, 0.0, [
        dict(text=F.LIST_HEAD[1], dy=LHEAD_Y, size=lh_size, font="signb", kind="mute", track=0.08,
             dx=LX0 + lmw + lgap),
        dict(text=F.LIST_HEAD[2], dy=LHEAD_Y, size=lh_size, font="signb", kind="mute", track=0.08,
             dx=LX0 + NL * lmw + (NL - 1) * lgap, align="right"),
    ], w=3400.0))
    # the India footnote under the board
    NOTE_Y = L_BOT_IN + 220.0
    n1_, n2_ = F.LIST_NOTE.split(" (MSCI FACTSHEETS)")
    n2_ = "MSCI FACTSHEETS" + n2_
    note_size = min(160.0, fit(n1_, CW, "note", 0.02), fit(n2_, CW, "note", 0.02))
    add(Words(AX, 0.0, [dict(text=n1_, dy=NOTE_Y, size=note_size, font="note", kind="mute", track=0.02,
                             t=t6_one - 0.05),
                        dict(text=n2_, dy=NOTE_Y + note_size * 1.25, size=note_size, font="note", kind="mute",
                             track=0.02, t=t6_one - 0.05)], w=3400.0))
    NOTE_Y += note_size * 1.25
    # the bands on the wall light up with their rows
    b0 = F.W_US
    band_ranges = []
    for n, tt in ((F.W_JP, t4_japan - 0.05), (F.W_UK, t5_brit - 0.05), (F.W_TW, t5_tai - 0.05),
                  (F.W_CA, t5_can - 0.05)):
        band_ranges.append((b0, b0 + n, tt))
        b0 += n
    glow_out = L(7) + 0.4
    for (a_, b_, tt) in band_ranges:
        add(RangeGlow(wall, a_, b_, tt, glow_out, rgb=WHITE, width=10.0))
    add(RangeGlow(wall, F.N_FLAPS - F.W_IN, F.N_FLAPS, t6_india - 0.05, glow_out, rgb=C_IN, width=10.0))
    L_BOT = NOTE_Y + 60.0
    bL = (X1 - HW, L_TOP - 60.0, X1 + HW, L_BOT)
    clusters["B2"] = bL

    # ============================================================ D THE LESSON (line 13)
    D_TOP = L_BOT + 2400.0
    d1 = min(200.0, fit(F.D_SIGN[0], 2600.0, "signb", 0.06))
    d2 = min(560.0, fit(F.D_SIGN[1], CW - 260.0, "signb"))
    d3 = min(250.0, fit(F.D_SIGN[2], CW - 260.0, "signb", 0.02))
    SX0, SX1 = X1 - HW, X1 + HW
    pic_s = 300.0
    rows_d = [
        dict(text=F.D_SIGN[0], dy=130.0 + d1 * 0.74, size=d1, font="signb", kind="ink", track=0.06,
             x=SX0 + 130.0 + pic_s + 70.0, t=t13_head - 0.1),
        dict(text=F.D_SIGN[1], dy=130.0 + pic_s + 120.0 + d2 * 0.74, size=d2, font="signb", kind="ink",
             x=SX0 + 130.0, t=t13_mkt - 0.08),
        dict(text=F.D_SIGN[2], dy=130.0 + pic_s + 120.0 + d2 + 60.0 + d3 * 0.74, size=d3, font="signb", kind="ink",
             track=0.02, x=SX0 + 130.0, t=t13_mostly - 0.08),
    ]
    D_H = 130.0 + pic_s + 120.0 + d2 + 60.0 + d3 + 150.0
    sign_d = Sign(SX0, D_TOP, SX1, D_TOP + D_H, rows_d, L(13) - 0.3, style="yellow",
                  pic=("arrow", SX0 + 130.0, D_TOP + 110.0, pic_s), pic_t=L(13) - 0.1, rod=1400.0)
    add(sign_d)
    # tie the picto arrow to the first row's baseline
    DSUB_Y = D_TOP + D_H + 300.0
    dsub = min(190.0, fit(F.D_SUB, CW, "sign", 0.04))
    add(Words(AX, 0.0, [dict(text=F.D_SUB, dy=DSUB_Y, size=dsub, font="sign", kind="white", track=0.04,
                             t=t13_am + 0.1)], w=3400.0))
    D_BOT = DSUB_Y + 80.0
    bD = (X1 - HW, D_TOP - 80.0, X1 + HW, D_BOT)
    clusters["D"] = bD

    # ============================================================ C1 WHY (line 7), column 2, low
    C1_TOP = bL[1] + 300.0
    AX2 = X2 - HW + 40.0
    w_q = min(420.0, fit(F.C1_Q, 1200.0, "signb"))
    c1_s = min(300.0, min(fit(s, CW - 520.0, "signb", 0.02) for s in F.C1_SIGN))
    PIC2 = 360.0
    C1_H = 120.0 + PIC2 + 110.0 + 2 * c1_s * 1.1 + 110.0
    rows_c1 = [
        dict(text=F.C1_Q, dy=120.0 + PIC2 * 0.5 + w_q * 0.36, size=w_q, font="signb", kind="yel",
             x=X2 - HW + 120.0 + PIC2 + 80.0, t=t7_why - 0.08),
        dict(text=F.C1_SIGN[0], dy=120.0 + PIC2 + 110.0 + c1_s * 0.74, size=c1_s, font="signb", kind="white",
             track=0.02, x=X2 - HW + 120.0, t=t7_weights - 0.08),
        dict(text=F.C1_SIGN[1], dy=120.0 + PIC2 + 110.0 + c1_s * 1.1 + c1_s * 0.74, size=c1_s, font="signb",
             kind="yel", track=0.02, x=X2 - HW + 120.0, t=t7_market - 0.08),
    ]
    add(Sign(X2 - HW, C1_TOP, X2 + HW, C1_TOP + C1_H, rows_c1, L(7) - 0.45, style="graphite",
             pic=("?", X2 - HW + 120.0, C1_TOP + 120.0, PIC2), pic_t=t7_why - 0.1, rod=1300.0))
    # $97.7T on flaps
    NC1 = len(F.C1_NUM)
    c1mw, c1mh = 400.0, 580.0
    c1g = 28.0
    c1w = NC1 * c1mw + (NC1 - 1) * c1g
    C1N_Y = C1_TOP + C1_H + 330.0
    add(Housing(X2 - c1w / 2 - 60.0, C1N_Y - 60.0, X2 + c1w / 2 + 60.0, C1N_Y + c1mh + 60.0, t_in=L(7) - 0.3))
    c1num = FlapRow(X2 - c1w / 2, C1N_Y, NC1, c1mw, c1mh, [(-99.0, "", WHITE), (t7_value - 0.05, F.C1_NUM, WHITE)],
                    gap=c1g, font="flapb", size_k=0.78, t_in=L(7) - 0.3, stagger=0.018)
    add(c1num)
    C1T_Y = C1N_Y + c1mh + 60.0 + 230.0
    c1t = min(220.0, fit(F.C1_NUM_TXT, CW, "sign", 0.03))
    C1S_Y = C1T_Y + 200.0
    add(Words(AX2, 0.0, [
        dict(text=F.C1_NUM_TXT, dy=C1T_Y, size=c1t, font="sign", kind="white", track=0.03, t=t7_value + 0.05),
        dict(text=F.C1_SRC, dy=C1S_Y, size=min(140.0, fit(F.C1_SRC, CW, "note", 0.03)), font="note", kind="mute",
             track=0.03, t=t7_value + 0.05),
    ], w=3400.0))
    C1_BOT = C1S_Y + 80.0
    bC1 = (X2 - HW, C1_TOP - 80.0, X2 + HW, C1_BOT)
    clusters["C1"] = bC1

    # ============================================================ C2 TOP 10 (lines 8-9), column 2, middle
    C2_BOT_TARGET = C1_TOP - 1500.0 - 1300.0                    # leave room for the C1 sign's rods
    NC2 = 13                                                    # 10 name modules, gap, 2 country modules
    c2mw = 3320.0 / (NC2 + (NC2 - 1) * 0.07)
    c2g = c2mw * 0.07
    c2mh = c2mw * 1.30
    c2pitch = c2mh + 46.0
    c2h_size = min(300.0, fit(F.C2_HEAD, CW, "signb", 0.03))
    c2_board_h = 60.0 + 10 * c2pitch - 46.0 + 60.0
    nine_t = 250.0
    nine_size = min(440.0, fit(F.C2_NINE, CW - mw(F.C2_NINE_TXT, nine_t, "signb", 0.03) - 100.0, "signb"))
    C2_H = nine_size + 200.0 + 250.0 + c2_board_h
    C2_TOP = C2_BOT_TARGET - C2_H
    C2H_Y = C2_TOP + nine_size * 0.74
    C2S_Y = C2H_Y + 190.0
    C2B_Y = C2S_Y + 250.0
    C2X0 = X2 - (NC2 * c2mw + (NC2 - 1) * c2g) / 2
    c2_rows_y = []
    t_names = [t8_am - 0.15 + 0.11 * k for k in range(10)]
    t_ctry = [t9_nine - 0.05 + 0.085 * k for k in range(10)]
    short2 = {"AMAZON.COM": "AMAZON", "TAIWAN SEMICONDUCTOR": "TSMC", "META PLATFORMS A": "META"}
    for k, (name, ctry, wt) in enumerate(F.C2_ROWS):
        y = C2B_Y + 60.0 + k * c2pitch
        c2_rows_y.append(y)
        nm = short2.get(name, name)
        add(FlapRow(C2X0, y, 10, c2mw, c2mh, [(-99.0, "", WHITE), (t_names[k], nm, WHITE)], gap=c2g,
                    t_in=L(8) - 0.5))
        ink = YEL if ctry == "US" else WHITE
        add(FlapRow(C2X0 + 11 * (c2mw + c2g), y, 2, c2mw, c2mh, [(-99.0, "", WHITE), (t_ctry[k], ctry, ink)],
                    gap=c2g, t_in=L(8) - 0.5))
    add(Housing(C2X0 - 60.0, C2B_Y, C2X0 + NC2 * c2mw + (NC2 - 1) * c2g + 60.0, C2B_Y + c2_board_h, rim=22.0,
                t_in=L(8) - 0.5))
    add(Words(0.0, 0.0, [
        dict(text=F.C2_COLS[0], dy=C2B_Y - 40.0, size=150.0, font="signb", kind="mute", track=0.08, dx=C2X0,
             t=L(8) - 0.3),
        dict(text=F.C2_COLS[1], dy=C2B_Y - 40.0, size=150.0, font="signb", kind="mute", track=0.08,
             dx=C2X0 + NC2 * c2mw + (NC2 - 1) * c2g, align="right", t=L(8) - 0.3),
    ], w=3400.0))
    C2N_Y = C2H_Y                                               # '9 OF 10 ARE AMERICAN' takes the header's place
    add(Words(AX2, 0.0, [
        dict(text=F.C2_HEAD, dy=C2H_Y, size=c2h_size, font="signb", kind="white", track=0.03, t=L(8) - 0.3,
             t_off=t9_nine - 0.15),
        dict(text=F.C2_SUB, dy=C2S_Y, size=min(150.0, fit(F.C2_SUB, CW, "note", 0.03)), font="note", kind="mute",
             track=0.03, t=L(8) - 0.3),
        dict(text=F.C2_NINE, dy=C2N_Y, size=nine_size, font="signb", kind="yel", track=0.0, t=t9_ten - 0.03,
             ph=True, ph_from=t9_nine + 0.05, glow=0.3),
        dict(text=F.C2_NINE_TXT, dy=C2N_Y - nine_size * 0.36 + nine_t * 0.36, size=nine_t, font="signb",
             kind="white", track=0.03, dx=mw(F.C2_NINE, nine_size, "signb") + 90.0, t=t9_am - 0.05),
    ], w=3400.0))
    C2_BOT = C2B_Y + c2_board_h + 40.0
    bC2 = (X2 - HW, C2_TOP - 60.0, X2 + HW, C2_BOT)
    clusters["C2"] = bC2

    # ============================================================ C3 APPLE VS JAPAN (line 10), column 2, top
    C3_BOT_TARGET = C2_TOP - 1500.0
    c3h = min(250.0, fit(F.C3_HEAD, CW, "signb", 0.03))
    CELL3 = 52.0
    COLS3 = 22
    bw3 = COLS3 * CELL3                                         # 1000
    rows_a = -(-F.W_APPLE // COLS3)
    rows_j = -(-F.W_JP // COLS3)
    blk_h = rows_a * CELL3
    c3mw = (bw3 - 4 * 12.0) / 5.0                               # flap modules for the two figures (5 each)
    c3n = c3mw / 0.70
    c3_lab = 230.0
    C3_H = c3h + 140.0 + c3_lab * 2.2 + 80.0 + c3n + 120.0 + blk_h + 260.0 + 150.0
    C3_TOP = C3_BOT_TARGET - C3_H
    C3H_Y = C3_TOP + c3h * 0.74
    BXA = X2 - 160.0 - bw3                                      # Apple's block, left
    BXJ = X2 + 160.0                                            # Japan's block, right
    LAB_TOP = C3H_Y + 140.0
    NUM3_Y = LAB_TOP + c3_lab * 2.2 + 110.0
    BASE3 = NUM3_Y + c3n + 120.0 + blk_h
    add(FlapBlock(BXA, BASE3, F.W_APPLE, COLS3, CELL3, YEL, t_in=L(10) - 0.45, t_fill=t10_apple - 0.05, sweep=0.75))
    add(FlapBlock(BXJ, BASE3, F.W_JP, COLS3, CELL3, C_JP, t_in=L(10) - 0.45, t_fill=t10_more - 0.05, sweep=0.75))
    na = len(F.C3_A_PCT)
    nj = len(F.C3_J_PCT)
    add(Housing(BXA - 30.0, NUM3_Y - 40.0, BXA + na * c3mw + (na - 1) * 12.0 + 30.0, NUM3_Y + c3n + 40.0,
                t_in=L(10) - 0.45, rim=14.0))
    add(FlapRow(BXA, NUM3_Y, na, c3mw, c3n, [(-99.0, "", YEL), (t10_five - 0.05, F.C3_A_PCT, YEL)], gap=12.0,
                t_in=L(10) - 0.45, font="flapb", size_k=0.76, stagger=0.018))
    add(Housing(BXJ - 30.0, NUM3_Y - 40.0, BXJ + nj * c3mw + (nj - 1) * 12.0 + 30.0, NUM3_Y + c3n + 40.0,
                t_in=L(10) - 0.45, rim=14.0))
    add(FlapRow(BXJ, NUM3_Y, nj, c3mw, c3n, [(-99.0, "", WHITE), (t10_japan - 0.05, F.C3_J_PCT, WHITE)], gap=12.0,
                t_in=L(10) - 0.45, font="flapb", size_k=0.76, stagger=0.018))
    assert na * c3mw + (na - 1) * 12.0 <= bw3 + 40.0 and nj * c3mw + (nj - 1) * 12.0 <= bw3 + 40.0
    KEY3_Y = BASE3 + 230.0
    add(Words(0.0, 0.0, [
        dict(text=F.C3_HEAD, dy=C3H_Y, size=c3h, font="signb", kind="white", track=0.03, dx=AX2, t=L(10) - 0.3),
        dict(text=F.C3_A, dy=LAB_TOP + c3_lab * 2.05, size=c3_lab * 1.3, font="signb", kind="yel", track=0.03,
             dx=BXA, t=t10_apple - 0.05),
        dict(text=F.C3_J[0], dy=LAB_TOP + c3_lab * 0.62, size=c3_lab * 0.78, font="signb", kind="white", track=0.05,
             dx=BXJ, t=t10_more - 0.05),
        dict(text=F.C3_J[1], dy=LAB_TOP + c3_lab * 2.05, size=c3_lab * 1.3, font="signb", kind="white", track=0.03,
             dx=BXJ, t=t10_japan - 0.05),
        dict(text=F.C3_KEY, dy=KEY3_Y, size=min(160.0, fit(F.C3_KEY, CW, "sign", 0.03)), font="sign", kind="white",
             track=0.03, dx=AX2, t=L(10) - 0.2),
        dict(text=F.C3_SRC, dy=KEY3_Y + 180.0, size=min(140.0, fit(F.C3_SRC, CW, "note", 0.03)), font="note",
             kind="mute", track=0.03, dx=AX2, t=L(10) - 0.2),
    ], w=3400.0))
    C3_BOT = KEY3_Y + 180.0 + 80.0
    bC3 = (X2 - HW, C3_TOP - 60.0, X2 + HW, C3_BOT)
    clusters["C3"] = bC3

    lamps = [((b[0] + b[2]) / 2, b[1] - 450.0, 2600.0, (b[3] - b[1]) + 1500.0) for b in clusters.values()]
    add(Scallops(lamps))

    # ============================================================ camera
    lightA = (X1, (bA[1] + bA[3]) / 2 + 300.0)
    bA0 = (bA[0], bA[1] - 40.0, bA[2], bA[3] + 40.0)
    frame(0.0, *bA0, rot=-0.10, light=lightA, anchor="top")
    frame(E(1) + 0.05, *sh(bA0, 0.0, 30.0), rot=-0.06, k=1.012, light=lightA, anchor="top")
    # line 2: down to the whole wall as the board refreshes
    bBw = (bB[0], HEAD_Y - h_head - 40.0, bB[2], bB[3])
    frame(t2_much + 0.35, *bBw, rot=0.05, light=(X1, (WY0 + WY1) / 2))
    frame(E(2) + 0.05, *sh(bBw, 0.0, 25.0), rot=0.03, k=1.015, light=(X1, (WY0 + WY1) / 2))
    # line 3: the people (the same wall), a slow push onto its top half
    bBp = (bB[0], HEAD_Y - h_head - 40.0, bB[2], WY0 + 0.75 * (WY1 - WY0))
    frame(t3_four + 0.2, *bBw, rot=-0.03, k=1.03, light=(X1, WY0 + 1200.0))
    frame(E(3) + 0.05, *sh(bBw, 0.0, 30.0), rot=-0.05, k=1.045, light=(X1, WY0 + 1300.0))
    # lines 4-6: down to the lower wall + the list
    bL4 = (X1 - HW, WY0 + 62 * CELL, X1 + HW, l_rows_y[1] + lmh + 120.0)
    bL5 = (X1 - HW, L_TOP - 280.0, X1 + HW, l_rows_y[4] + lmh + 160.0)
    bL6 = (X1 - HW, L_TOP - 280.0, X1 + HW, L_BOT)
    frame(t4_japan + 0.15, *bL4, rot=0.04, light=(X1, (bL4[1] + bL4[3]) / 2))
    frame(E(4) + 0.05, *sh(bL4, 0.0, 30.0), rot=0.03, k=1.01, light=(X1, (bL4[1] + bL4[3]) / 2))
    frame(t5_tai + 0.1, *bL5, rot=0.01, light=(X1, (bL5[1] + bL5[3]) / 2))
    frame(E(5) + 0.05, *sh(bL5, 0.0, 30.0), rot=-0.01, k=1.015, light=(X1, (bL5[1] + bL5[3]) / 2))
    frame(t6_india + 0.15, *bL6, rot=-0.02, light=(X1, (bL6[1] + bL6[3]) / 2))
    frame(E(6) + 0.05, *sh(bL6, 0.0, 30.0), rot=-0.03, k=1.02, light=(X1, (bL6[1] + bL6[3]) / 2))
    # line 7: whip right to the WHY sign
    frame(L(7) + 0.35, *bC1, rot=-0.05, light=(X2, (bC1[1] + bC1[3]) / 2))
    frame(E(7) + 0.05, *sh(bC1, 0.0, 25.0), rot=-0.02, k=1.02, light=(X2, (bC1[1] + bC1[3]) / 2))
    # lines 8-9: up to the top-10 board
    frame(L(8) + 0.3, *bC2, rot=0.05, light=(X2, (bC2[1] + bC2[3]) / 2))
    frame(E(8) + 0.05, *sh(bC2, 0.0, 20.0), rot=0.03, k=1.01, light=(X2, (bC2[1] + bC2[3]) / 2))
    frame(t9_ten + 0.2, *sh(bC2, 0.0, 30.0), rot=0.01, k=1.018, light=(X2, bC2[3] - 1200.0))
    frame(E(9) + 0.05, *sh(bC2, 0.0, 40.0), rot=0.0, k=1.025, light=(X2, bC2[3] - 1300.0))
    # line 10: up to Apple vs Japan
    frame(L(10) + 0.3, *bC3, rot=-0.04, light=(X2, (bC3[1] + bC3[3]) / 2))
    frame(E(10) + 0.05, *sh(bC3, 0.0, 30.0), rot=-0.02, k=1.03, light=(X2, (bC3[1] + bC3[3]) / 2))
    # lines 11-12: whip back to the wall (1989)
    frame(L(11) + 0.45, *bBw, rot=0.04, light=(X1, (WY0 + WY1) / 2))
    frame(E(11) + 0.05, *sh(bBw, 0.0, 25.0), rot=0.02, k=1.02, light=(X1, (WY0 + WY1) / 2))
    frame(E(12) + 0.05, *sh(bBw, 0.0, 40.0), rot=0.0, k=1.03, light=(X1, (WY0 + WY1) / 2))
    # line 13: down past the list to the lesson
    frame(L(13) + 0.4, *bD, rot=-0.04, light=(X1, (bD[1] + bD[3]) / 2))
    frame(E(13) + 0.02, *sh(bD, 0.0, 25.0), rot=-0.02, k=1.02, light=(X1, (bD[1] + bD[3]) / 2))
    # the pull-back over the whole hall, then back into A as '... share is' ends
    wide = (X1 - HW - 300.0, min(bA[1], bC3[1]) - 300.0, X2 + HW + 300.0, max(bD[3], bC1[3]) + 300.0)
    t_wide = L(14) + 0.5
    frame(t_wide, *wide, rot=0.0, light=((wide[0] + wide[2]) / 2, (wide[1] + wide[3]) / 2), strength=0.10,
          radius=30000.0)
    t_A = max(E(14) + 0.12, t_wide + 0.85)
    assert abs(t_lab_end - (t_A - 0.6)) < 1e-9
    for it in hook_items:                                       # A leaves the frame's top while the camera is on B
        it.away = (t2_much + 0.05, t_wide - 0.45)
    frame(t_A, *bA0, rot=-0.10, light=lightA, anchor="top")

    def wob(t):
        hx = 7 * math.sin(t * 0.83 + 1.3) + 4 * math.sin(t * 1.71 + 0.2) + 2.5 * math.sin(t * 3.3)
        hy = 6 * math.sin(t * 0.67 + 2.1) + 3.5 * math.sin(t * 1.93 + 1.1) + 2 * math.sin(t * 2.9 + 0.5)
        hr = 0.12 * math.sin(t * 0.51 + 0.4) + 0.05 * math.sin(t * 1.37)
        return hx, hy, hr
    k0 = [k for k in film.cam_keys if k[0] == 0.0][0]
    w0 = wob(0.0)
    n0 = int(math.ceil((dur - 0.5) * 30))
    hold = [m / 30 for m in range(n0, int(math.floor(dur * 30)) + 1)] + [dur]
    assert L(14) + 0.3 < t_A < hold[0] - 0.1, ("no room for the loop", L(14), t_A, hold[0])
    for th_ in hold:
        w1 = wob(th_)
        film.cam_keys.append((th_, k0[1] + (w0[0] - w1[0]) / k0[3], k0[2] + (w0[1] - w1[1]) / k0[3], k0[3],
                              k0[4] + w0[2] - w1[2]))
    f0 = [x for x in film.focus_keys if x[0] == 0.0][0]
    film.focus(dur - 0.5, *f0[1:])
    film.focus(dur, *f0[1:])
    film._cam = None
    for th_ in hold:
        c0_, c1_ = film.camera(0.0), film.camera(th_)
        assert max(abs(a - b) for a, b in zip(c0_, c1_)) < 1e-3, (th_, c0_, c1_)
    assert t_end + 0.7 + 0.2 < hold[0], ("the wall is still flipping at the loop", t_end, hold[0])

    add(Grade(lamps))
    add(Band(0.652, False))
    add(Band(0.058, True, soft=0.016))
    add(Disclaimer([F.SOURCES_TXT, F.DISCLAIMER_TXT]))

    # ============================================================ sound
    film.cue("impact", t1_64 - 0.02, 0.07)
    film.cue("impact", t3_four - 0.02, 0.05)
    film.cue("impact", t9_ten - 0.02, 0.05)
    film.cue("impact", t11_40 - 0.02, 0.06)
    auto = [x for x in film.all_cues() if x["type"] == "whoosh" and x["gain"] >= 0.3]
    film.auto_whoosh = False
    starts = [L(i) for i in sorted(doc.seg)]
    ends = [E(i) for i in sorted(doc.seg)]
    for x in auto:
        t_w, g_w = max(0.0, x["t"] - 0.08), round(min(0.36, 0.5 * x["gain"]), 2)
        for s in starts:
            if t_w + 0.15 <= s <= t_w + 0.65:
                t_w, g_w = max(0.0, s - 0.68), min(g_w, 0.2)
            elif t_w - 0.4 <= s < t_w + 0.15:
                g_w = min(g_w, 0.14)
        for e in ends:
            if e - 0.4 <= t_w < e:
                t_w, g_w = e + 0.02, min(g_w, 0.25)
        if any(-0.2 <= s - t_w <= 0.9 for s in starts):
            g_w = min(g_w, 0.12)
        if any(s - 0.1 <= t_w <= e for s, e in zip(starts, ends)):
            g_w = min(g_w, 0.16)
        film.cue("whoosh", t_w, g_w)
    cues = film.all_cues()
    film.auto_cues = False
    film.sfx = []
    for x in cues:
        g = x["gain"]
        if x["type"] not in ("whoosh", "boom", "riser") and any(-0.15 <= x["t"] - s0 <= 0.3 for s0 in starts if s0 > 0.5):
            g = min(g, 0.05)
        film.sfx.append(dict(x, gain=round(g, 3)))
    # what make_score.py needs: every split-flap run (the clatter) and the hits
    flap_rows = []
    for it in film.items:
        if isinstance(it, FlapRow):
            flap_rows += [tt for tt in it.flips if 0.0 <= tt <= dur]
    blocks = [(t10_apple - 0.05, t10_apple + 0.7), (t10_more - 0.05, t10_more + 0.7)]
    film._hits_sound = dict(hook=t1_64, wall=wall_runs, flaps=sorted(flap_rows), blocks=blocks, four=t3_four,
                            nine=t9_ten, forty=t11_40, tw9=t12_29, lesson=(L(13), t13_mkt), signs=[L(7) - 0.45,
                                                                                                     L(13) - 0.3],
                            wide=t_wide, t_A=t_A, sections=(L(4), L(7), L(11), L(13)))
    film._clusters = clusters
    film._hits = dict(t0=0.0, l1=E(1) - 0.1, l2=E(2) - 0.05, l3=E(3) - 0.05, l4=E(4) - 0.05, l5=E(5) - 0.05,
                      l6=E(6) - 0.05, l7=E(7) - 0.05, l8=E(8) - 0.05, l9=E(9) - 0.05, l10=E(10) - 0.05,
                      l11=E(11) - 0.05, l12=E(12) - 0.05, l13=E(13) - 0.05, wide=t_wide, loop=t_A, end=dur - 0.03)
    film._timing_report = T.report()
    return film
