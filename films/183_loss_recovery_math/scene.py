"""183: LOSE 50%, NEED 100%: THE STOCK MARKET RECOVERY MATH.  Vertical Short (1080x1920) on this film's own world,
THE CLIMBING WALL AFTER CLOSING: a tall indoor climbing wall seen straight on at night: textured charcoal plywood
panels with a T-nut grid, muted resin holds of other routes, birch volumes on the corners, chalk, blue crash mats along
the foot, two rows of LED floods. Money is HEIGHT on the wall: 1% of the old high = U = 40 px; the floor is $0.
The S&P 500 is one route: safety-orange holds bolted at its real closes (the 2007 record, the month-ends, the 2009 low,
the 2013 record) with a rope run through them. Money left is a green-painted panel; money lost is a red tape outline
(hatched, empty). Type: white vinyl lettering (Bricolage Grotesque), gains in green vinyl, losses in red; dates on
strips of orange route tape in marker (Shantell Sans). No photo, no logo. Every figure comes from facts.py and lands
whole on its spoken word (before it: a dashed chalk outline; never a rolling number).

  TRUE SCALE  At the 2009 low 43.2% of the old high was left (a green panel 1,729 px tall). Getting even = that panel
              stacked 2.31 times (+100%, then +31%) up to the old high: +131%.
  Layout (x right, y down, world px; floor y = 0; old high y = -4000):
      A   HOOK     wall C: +131% / JUST TO GET BACK TO EVEN?; the whole route; the column: lost (red) over left (green)  1, 12
      B   RULE     wall B (x -6300..-3000): a $100 panel; the top half peels off (-50%); a copy of $50 rises (+100%)  2, 3
      C   S&P 500  wall C (x -1800..1800): the record hold, the fall to the low, the column peels and is re-stacked
                   2.31 times (+131%), the long climb to the 2013 record, ABOUT 5 1/2 YEARS                         4-7
      D   LADDER   wall D (x 3000..6300): -10% / +11%, -20% / +25%, -50% / +100%, -57% / +131% as tape bars          8-10
      E   LESSON   wall D, low: AVOID THE BIG LOSS; three route tags (SEC, Investor.gov)                           10, 11
Camera: A (frame 0) -> left to B -> right to C (top, down the fall, the whole column, along the climb) -> right to D
(down the ladder to E) -> the glide back left to C, then up to A; the last 0.5 s holds it frame by frame (handheld
wobble cancelled), so the last frame is the first.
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
from engine import SAMPLING, Film, Item, ease_in_out, ease_out_cubic, paint, ramp  # noqa: E402

# ------------------------------------------------------------------ the look
BG = (5, 6, 8)                     # the gym's dark beyond the floods
WHITE = (246, 246, 240)            # white vinyl
MUTE = (206, 210, 214)             # quiet vinyl (notes)
GREEN = (64, 208, 116)             # money left / gains
GREEN_D = (36, 150, 80)
RED = (246, 80, 66)                # money lost
ORANGE = (255, 128, 30)            # the S&P 500 route: holds, tape
TAPE_O = (255, 140, 40)
TAPE_W = (238, 236, 226)
INK = (22, 24, 28)                 # marker on tape, type on the green panels
SHADOW = (2, 3, 4)
DIM = (2, 2, 4)
U = F.U
YH = BOARD.Y_HIGH                  # the old high: -4000

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.085, 0.632
LEFT_F, RIGHT_F = 0.068, 0.865
DUR = 40.0


# ------------------------------------------------------------------ font metrics and drawing helpers
_TF = {}


def tf(font):
    if font not in _TF:
        _TF[font] = skia.Typeface.MakeFromFile(str(HERE / "fonts" / f"{font}.ttf"))
    return _TF[font]


def mw(text, size, font, track=0.0):
    f = skia.Font(tf(font), size)
    return sum(f.getWidths(f.textToGlyphs(text))) + track * size * max(0, len(text) - 1)


CAP = {}


def cap(font):
    """Cap height as a share of the size."""
    if font not in CAP:
        f = skia.Font(tf(font), 1000)
        CAP[font] = abs(f.getMetrics().fCapHeight) / 1000 or 0.7
    return CAP[font]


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


def fit(text, width, font, track=0.0, cap_=None):
    s = width / max(1e-6, mw(text, 1000, font, track)) * 1000
    return min(s, cap_) if cap_ else s


def load_img(res, key, path, side):
    if key not in res.imgs:
        im = Image.open(path).convert("RGBA")
        if max(im.size) > side:
            im.thumbnail((side, side), Image.LANCZOS)
        arr = np.ascontiguousarray(np.asarray(im))
        res.imgs[key] = skia.Image.fromarray(arr, colorType=skia.ColorType.kRGBA_8888_ColorType,
                                             alphaType=skia.AlphaType.kUnpremul_AlphaType).withDefaultMipmaps()
    return res.imgs[key]


def tex(res, name, full, path=None):
    side = int(min(full, max(64, full * res.scale / 0.28)))
    return load_img(res, f"{name}_{side}", path or (res.prep / f"{name}.png"), side)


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


def mix(a, b, k):
    return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))


def jit(seed, k):
    """A steady pseudo-random number in -1..1 for (seed, k)."""
    v = math.sin(seed * 12.9898 + k * 78.233) * 43758.5453
    return 2 * (v - math.floor(v)) - 1


def pad_px(res):
    return 2.5 / max(1e-6, res.screen_scale)


def round_shadow(c, res, x, y, rx, ry, a):
    p = skia.Paint(AntiAlias=True)
    p.setAlphaf(max(0.0, min(1.0, a)))
    p.setColorFilter(skia.ColorFilters.Blend(col(SHADOW), skia.BlendMode.kSrcIn))
    c.drawImageRect(tex(res, "shadow", 128), skia.Rect.MakeLTRB(x - rx, y - ry, x + rx, y + ry), SAMPLING, p)


def soft_shadow(c, res, r, a, grow=0.10, dx=0.0, dy=0.0):
    p = skia.Paint(AntiAlias=True)
    p.setAlphaf(max(0.0, min(1.0, a)))
    p.setColorFilter(skia.ColorFilters.Blend(col(SHADOW), skia.BlendMode.kSrcIn))
    g = max(r.width(), r.height()) * grow
    c.drawImageRect(tex(res, "rshadow", 256), r.makeOffset(dx, dy).makeOutset(g * 0.6, g), SAMPLING, p)


def tinted(rgb, a=1.0):
    """A paint that draws an image (luminance) multiplied by rgb."""
    p = skia.Paint(AntiAlias=True)
    p.setAlphaf(max(0.0, min(1.0, a)))
    p.setColorFilter(skia.ColorFilters.Blend(col(rgb), skia.BlendMode.kModulate))
    return p


class It(Item):
    """Item with AWAY windows: away = [(t_leave, t_back), ...]: hidden from t_leave (a 0.3 s fade) until t_back (a
    0.35 s fade back in; None = for good). (-10, t) = hidden until the camera arrives at t."""
    away = None

    def _wins(self):
        if not self.away:
            return []
        return [self.away] if isinstance(self.away, tuple) else list(self.away)

    def fade(self, t):
        k = 1.0 if self.t_out is None else 1 - ramp(t, self.t_out, 0.3)
        for t0, t1 in self._wins():
            if t >= t0 and (t1 is None or t < t1):
                k *= 1 - ramp(t, t0, 0.3)
            elif t1 is not None and t >= t1 and t < t1 + 0.35:
                k *= ramp(t, t1, 0.35)
        return k

    def visible(self, t):
        for t0, t1 in self._wins():
            if t0 + 0.32 <= t < (t1 if t1 is not None else 1e9):
                return False
        return t >= self.t_in - 0.01 and (self.t_out is None or t < self.t_out + 0.35)

    def appear(self, t, dur=0.25):
        return 1.0 if self.t_in <= -1.0 else ramp(t, self.t_in, dur)


# ------------------------------------------------------------------ the wall, the ceiling, the floods
WALLR = skia.Rect.MakeLTRB(*BOARD.WALL_RECT)
PAINTR = skia.Rect.MakeLTRB(BOARD.WALL_RECT[0], BOARD.WALL_TOP, BOARD.WALL_RECT[2], 0)


def ground(c, res, v):
    c.drawRect(v, paint(BG, 1.0))
    r = skia.Rect(v.left(), v.top(), v.right(), v.bottom())
    if r.intersect(PAINTR):
        c.save()
        c.clipRect(r)
        tile_rect(c, tex(res, "paint", 1024), r, BOARD.PAINT_TILE, None, ox=-217.0, oy=-131.0, pad=pad_px(res))
        c.restore()
    if v.top() < BOARD.WALL_TOP + 50:                  # the wall's steel top cap and a truss in the dark above
        y0 = BOARD.WALL_TOP
        c.drawRect(skia.Rect.MakeLTRB(WALLR.left(), y0 - 70, WALLR.right(), y0 + 10), paint((84, 86, 92), 1.0))
        c.drawRect(skia.Rect.MakeLTRB(WALLR.left(), y0 + 10, WALLR.right(), y0 + 60), paint((0, 0, 0), 0.5))
        tp = paint((40, 42, 48), 1.0, stroke=26)
        for yy in (y0 - 900, y0 - 1500):
            c.drawLine(WALLR.left(), yy, WALLR.right(), yy, tp)
        x = WALLR.left()
        k = 0
        while x < WALLR.right():
            c.drawLine(x, y0 - 900, x + 600, y0 - 1500, paint((36, 38, 44), 1.0, stroke=16))
            x += 600
            k += 1
    c.drawImageRect(tex(res, "wall", 4800), WALLR, SAMPLING, paint((255, 255, 255), 1.0))


class Ground(Item):
    z = -100

    def __init__(self):
        super().__init__(-5.0, None, None, False)

    def draw(self, c, res, t):
        ground(c, res, res.view)


class Lights(Item):
    """The floods: everything multiplied down to the gym at night, lifted back in big warm-white pools on the wall.
    Over the wall, the holds, the panels and the vinyl (z 50), under the tags' shine."""
    z = 50

    def __init__(self, pools, base=(150, 152, 160)):
        super().__init__(-5.0, None, None, False)
        self.pools, self.base = pools, base

    def draw(self, c, res, t):
        v = res.view
        lp_ = skia.Paint()
        lp_.setBlendMode(skia.BlendMode.kMultiply)
        c.saveLayer(v, lp_)
        c.drawRect(v, paint(self.base))
        for (x, y, rx, ry, warm) in self.pools:
            r_ = max(rx, ry) * 1.4
            if x + r_ < v.left() or x - r_ > v.right() or y + r_ < v.top() or y - r_ > v.bottom():
                continue
            c.save()
            c.translate(x, y)
            c.scale(rx / ry, 1.0)
            p = rad(0, 0, ry * 1.3, [warm, mix(warm, self.base, 0.4), self.base + (0,)], [0.0, 0.62, 1.0])
            p.setBlendMode(skia.BlendMode.kLighten)
            c.drawRect(skia.Rect.MakeLTRB(-ry * 1.35, -ry * 1.35, ry * 1.35, ry * 1.35), p)
            c.restore()
        c.restore()


# ------------------------------------------------------------------ vinyl lettering
KIND = {"vw": WHITE, "vm": MUTE, "vg": GREEN, "vr": RED, "vo": ORANGE, "ink": INK}


def draw_row(c, res, row, x, y, a, t):
    """One line of cut vinyl. kind: vw (white), vm (quiet), vg (green), vr (red), vo (orange), ink (dark, on a green
    panel). t (lands): before it nothing (or ph: a dashed chalk outline where the vinyl will go); never a rolling
    number. wipe: squeegeed on from the left (figures: whole words at a time); no wipe: lands whole, a hair large,
    settling. t_off fades a row out."""
    text, size = row["text"], row["size"]
    kind = row.get("kind", "vw")
    font = row.get("font", "fig")
    track = row.get("track", 0.0)
    align = row.get("align", "center")
    if row.get("max_w"):
        size = min(size, fit(text, row["max_w"], font, track))
    tl = row.get("t")
    if row.get("t_off") is not None and t >= row["t_off"] + 0.3:
        return
    w = mw(text, size, font, track)
    x0 = x - w / 2 if align == "center" else x - w if align == "right" else x
    ch = cap(font) * size
    if tl is not None and t < tl:
        if row.get("ph") and (row.get("ph_t") is None or t >= row["ph_t"]):
            gp = paint((226, 228, 230) if kind != "ink" else INK, 0.40 * a, stroke=max(9.0, size * 0.02))
            gp.setPathEffect(skia.DashPathEffect.Make([size * 0.09, size * 0.07], 0.0))
            c.drawRect(skia.Rect.MakeLTRB(x0 - size * 0.06, y - ch - size * 0.06, x0 + w + size * 0.06, y + size * 0.06),
                       gp)
        return
    u = 1.0 if tl is None else ease_out_cubic(ramp(t, tl, 0.12))
    if row.get("t_off") is not None:
        u *= 1 - ramp(t, row["t_off"], 0.25)
    aa = a * u * row.get("alpha", 1.0)
    if aa <= 0.01:
        return
    rgb = row.get("rgb") or KIND[kind]
    r = skia.Rect.MakeLTRB(x0 - size * 0.3, y - size * 1.1, x0 + w + size * 0.3, y + size * 0.4)
    c.save()
    wipe = row.get("wipe") and tl is not None and t < tl + row.get("wdur", 0.3)
    if wipe:
        k = ease_in_out(ramp(t, tl, row.get("wdur", 0.3)))
        if any(chh.isdigit() for chh in text):            # figures: whole words at a time, never a part of a number
            words = text.split(" ")
            ends, acc = [], ""
            for i_, wd in enumerate(words):
                acc = wd if i_ == 0 else acc + " " + wd
                ends.append(mw(acc, size, font, track))
            nshow = min(len(words), int(k * len(words)) + 1)
            xe = x0 + ends[nshow - 1] + size * 0.25
        else:
            xe = x0 - size * 0.2 + (w + size * 0.6) * k
        c.clipRect(skia.Rect.MakeLTRB(r.left(), r.top(), xe, r.bottom()))
        aa = a * row.get("alpha", 1.0)
    elif tl is not None and t < tl + 0.2:                  # landed: a hair large, settling
        k = 1.0 + 0.05 * (1 - ramp(t, tl, 0.2))
        cy_ = y - ch / 2
        cx_ = x0 + w / 2
        c.translate(cx_, cy_)
        c.scale(k, k)
        c.translate(-cx_, -cy_)
    if kind != "ink":                                      # vinyl: a thin contact shadow, then the film
        dtext(c, res, text, x + size * 0.012, y + size * 0.022, size, font, paint(SHADOW, 0.55 * aa, blur=size * 0.018),
              track, align)
    dtext(c, res, text, x, y, size, font, paint(rgb, aa), track, align)
    c.restore()


class Type(It):
    """Rows of vinyl. (x, y) = the anchor; rows: dict(text, dy (baseline), size, kind, font, t, ph, ph_t, wipe, max_w,
    dx, align, t_off)."""
    z = 45

    def __init__(self, x, y, rows, t_in=-5.0, t_out=None, w=3400.0, z=None):
        super().__init__(t_in, t_out, z, False)
        self.x, self.y, self.rows, self.w = x, y, list(rows), w

    def bounds(self, res):
        dys = [r["dy"] for r in self.rows] or [0.0]
        dxs = [r.get("dx", 0.0) for r in self.rows] or [0.0]
        big = max([r["size"] for r in self.rows] + [300])
        return skia.Rect.MakeLTRB(self.x + min(dxs) - self.w - 900, self.y + min(dys) - big * 1.6 - 300,
                                  self.x + max(dxs) + self.w + 900, self.y + max(dys) + 600)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.2)
        if a <= 0.01:
            return
        for row in self.rows:
            draw_row(c, res, row, self.x + row.get("dx", 0.0), self.y + row["dy"], a, t)


def text_box(text, size, font, x, y, align="center", track=0.0):
    w = mw(text, size, font, track)
    x0 = x - w / 2 if align == "center" else x - w if align == "right" else x
    return (x0, y - cap(font) * size, x0 + w, y)


# ------------------------------------------------------------------ tape: tags and bars
def torn(x0, y0, x1, y1, seed, ends=True, step=None):
    """A strip of tape: a rectangle whose two short ends are torn (zig-zag): left / right for a strip wider than tall,
    top / bottom for an upright one."""
    w, h = x1 - x0, y1 - y0
    p = skia.Path()
    if w >= h:
        step = step or h / 5
        n = max(3, int(h / step))
        p.moveTo(x0, y0)
        p.lineTo(x1, y0)
        for k in range(1, n + 1):
            p.lineTo(x1 + (jit(seed, k) * 0.5 + 0.5) * step * 0.55 * (1 if k % 2 else -0.3), y0 + h * k / n)
        p.lineTo(x0, y1)
        for k in range(1, n + 1):
            p.lineTo(x0 - (jit(seed + 3, k) * 0.5 + 0.5) * step * 0.55 * (1 if k % 2 else -0.3), y1 - h * k / n)
    else:
        step = w / 4
        n = max(3, int(w / step))
        p.moveTo(x0, y0)
        for k in range(1, n + 1):
            p.lineTo(x0 + w * k / n, y0 - (jit(seed, k) * 0.5 + 0.5) * step * 0.55 * (1 if k % 2 else -0.3))
        p.lineTo(x1, y1)
        for k in range(1, n + 1):
            p.lineTo(x1 - w * k / n, y1 + (jit(seed + 3, k) * 0.5 + 0.5) * step * 0.55 * (1 if k % 2 else -0.3))
    p.close()
    return p


def draw_tape(c, res, x0, y0, x1, y1, rgb, a, seed, k=1.0):
    """A strip of cloth tape from x0 (unrolled to a share k of its length), with a contact shadow and a sheen."""
    xe = x0 + (x1 - x0) * k
    if xe - x0 < 2:
        return
    h = y1 - y0
    pth = torn(x0, y0, xe, y1, seed, step=h / 4 if xe - x0 >= h else None)
    shp = skia.Path(pth)
    shp.offset(h * 0.05, h * 0.12)
    c.drawPath(shp, paint(SHADOW, 0.5 * a, blur=h * 0.08))
    c.save()
    c.clipPath(pth, doAntiAlias=True)
    c.drawRect(pth.computeTightBounds(), paint(rgb, a))
    m = skia.Paint()
    m.setBlendMode(skia.BlendMode.kMultiply)
    m.setAlphaf(0.9 * a)
    tile_rect(c, tex(res, "tape", 256), pth.computeTightBounds(), 64.0, m, ox=x0, oy=y0, pad=pad_px(res))
    c.drawRect(skia.Rect.MakeLTRB(x0 - 20, y0, xe + 20, y0 + h * 0.22), paint((255, 255, 255), 0.10 * a))
    c.restore()


class Tag(It):
    """A strip of route tape with marker writing: (x, y) = the strip's left end (align left) or its right end
    (align right) at its middle height; it unrolls at t_in."""
    z = 46

    def __init__(self, text, x, y, size, t_in=-5.0, rgb=TAPE_O, text_rgb=INK, align="left", font="mark", rot=0.0,
                 seed=1):
        super().__init__(t_in, None, None, True)
        self.text, self.x, self.y, self.size, self.rgb, self.trgb = text, x, y, size, rgb, text_rgb
        self.align, self.font, self.rot, self.seed = align, font, rot, seed

    def box(self):
        w = mw(self.text, self.size, self.font, 0.02) + self.size * 0.8
        h = self.size * 1.25
        x0 = self.x if self.align == "left" else self.x - w if self.align == "right" else self.x - w / 2
        return skia.Rect.MakeLTRB(x0, self.y - h / 2, x0 + w, self.y + h / 2)

    def bounds(self, res):
        return self.box().makeOutset(300, 300)

    def cues(self):
        return []

    def draw(self, c, res, t):
        a = self.fade(t)
        k = 1.0 if self.t_in <= -1.0 else ease_out_cubic(ramp(t, self.t_in, 0.22))
        if a * k <= 0.01:
            return
        b = self.box()
        c.save()
        c.translate(b.centerX(), b.centerY())
        c.rotate(self.rot)
        c.translate(-b.centerX(), -b.centerY())
        draw_tape(c, res, b.left(), b.top(), b.right(), b.bottom(), self.rgb, a, self.seed, k)
        c.save()
        c.clipRect(skia.Rect.MakeLTRB(b.left() - 10, b.top() - 10, b.left() + (b.width() + 20) * k, b.bottom() + 10))
        dtext(c, res, self.text, b.left() + self.size * 0.4, self.y + cap(self.font) * self.size / 2, self.size,
              self.font, paint(self.trgb, 0.92 * a), 0.02)
        c.restore()
        c.restore()


class TapeBar(It):
    """A horizontal bar of coloured cloth tape from x0, length L, height h (y = its top); unrolls over dur at t_in."""
    z = 44

    def __init__(self, x0, y, length, h, t_in, rgb, dur=0.35, seed=5):
        super().__init__(t_in, None, None, True)
        self.x0, self.y, self.L, self.h, self.rgb, self.dur, self.seed = x0, y, length, h, rgb, dur, seed

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, self.y - 200, self.x0 + self.L + 300, self.y + self.h + 300)

    def cues(self):
        return []

    def draw(self, c, res, t):
        a = self.fade(t)
        k = ease_in_out(ramp(t, self.t_in, self.dur))
        if a * k <= 0.01:
            return
        draw_tape(c, res, self.x0, self.y, self.x0 + self.L, self.y + self.h, self.rgb, a, self.seed, k)


class TapeLine(It):
    """White tape: a horizontal line of tape pieces (dashed) or a solid strip with end ticks (a time bracket)."""
    z = 43

    def __init__(self, x0, x1, y, t_in, h=34.0, rgb=TAPE_W, dash=None, ticks=0.0, dur=0.5):
        super().__init__(t_in, None, None, True)
        self.x0, self.x1, self.y, self.h, self.rgb, self.dash, self.ticks, self.dur = x0, x1, y, h, rgb, dash, ticks, dur

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, self.y - self.ticks - 200, self.x1 + 200, self.y + self.ticks + 200)

    def cues(self):
        return []

    def draw(self, c, res, t):
        a = self.fade(t)
        k = 1.0 if self.t_in <= -1.0 else ease_in_out(ramp(t, self.t_in, self.dur))
        if a * k <= 0.01:
            return
        xe = self.x0 + (self.x1 - self.x0) * k
        h = self.h
        if self.dash:
            on, off = self.dash
            x = self.x0
            i = 0
            while x < xe:
                draw_tape(c, res, x, self.y - h / 2, min(x + on, xe), self.y + h / 2, self.rgb, 0.8 * a, 40 + i)
                x += on + off
                i += 1
        else:
            draw_tape(c, res, self.x0, self.y - h / 2, xe, self.y + h / 2, self.rgb, a, 60)
        if self.ticks:
            for xt, kt in ((self.x0, 0.0), (self.x1, 0.92)):
                if k >= kt:
                    draw_tape(c, res, xt - h / 2, self.y - self.ticks, xt + h / 2, self.y + self.ticks, self.rgb, a,
                              70 + int(kt * 10))


# ------------------------------------------------------------------ money as height: panels and the lost outline
class Panel(It):
    """Money left: a green-painted panel from y0 to y1 (world, y1 = the bottom) and x0..x1, lifted off the wall by a
    shadow, the wall's T-nuts showing through the paint. rise = (t0, dur, dy): it starts dy lower and slides up into
    place (a copy hoisted from below). peel = (t0, dur): it comes away and drops to the mats. label rows are drawn
    inside, in dark ink, centred: dict(text, dy (baseline from the centre), size, font, t, ph)."""
    z = 30

    def __init__(self, x0, x1, y0, y1, t_in=-5.0, rise=None, peel=None, labels=(), rgb=GREEN, outline=None,
                 until=None, pop=False):
        super().__init__(t_in, None, None, True)
        self.x0, self.x1, self.y0, self.y1 = x0, x1, y0, y1
        self.rise, self.peel, self.labels, self.rgb, self.outline = rise, peel, list(labels), rgb, outline
        self.until, self.pop = until, pop               # until: gone at once (replaced by its halves); pop: no fade-in

    def bounds(self, res):
        dy = self.rise[2] if self.rise else 0.0
        return skia.Rect.MakeLTRB(self.x0 - 400, self.y0 - 400, self.x1 + 400, max(self.y1 + dy, 900) + 400)

    def cues(self):
        return []

    def offset(self, t):
        dy, rot, a = 0.0, 0.0, 1.0
        if self.rise:
            t0, d, dist = self.rise
            if t < t0:
                return None
            dy = dist * (1 - ease_in_out(ramp(t, t0, d)))
        if self.peel and t >= self.peel[0]:
            u = (t - self.peel[0]) / self.peel[1]
            dy += 900 * u * u * 2.2 + 60 * u
            rot = 9 * u
            a = 1 - ramp(t, self.peel[0] + self.peel[1] * 0.55, self.peel[1] * 0.45)
        return dy, rot, a

    def draw(self, c, res, t):
        if self.until is not None and t >= self.until:
            return
        o = self.offset(t)
        if o is None:
            return
        dy, rot, ka = o
        a = self.fade(t) * (1.0 if self.pop else self.appear(t, 0.25)) * ka
        if a <= 0.01:
            return
        r = skia.Rect.MakeLTRB(self.x0, self.y0 + dy, self.x1, self.y1 + dy)
        c.save()
        if rot:
            c.translate(r.left(), r.top())
            c.rotate(rot)
            c.translate(-r.left(), -r.top())
        lifted = self.rise and t < self.rise[0] + self.rise[1] + 0.2
        soft_shadow(c, res, r, (0.75 if lifted else 0.55) * a, grow=0.05, dx=40 if lifted else 22, dy=70 if lifted else 34)
        c.drawRect(r, paint(self.rgb, 0.93 * a))
        m = skia.Paint()
        m.setBlendMode(skia.BlendMode.kMultiply)
        m.setAlphaf(0.55 * a)
        c.save()
        c.clipRect(r)
        tile_rect(c, tex(res, "paint", 1024), r, BOARD.PAINT_TILE * 0.5, m, ox=-217.0, oy=-131.0, pad=pad_px(res))
        tn = paint((10, 40, 20), 0.55 * a)                     # the T-nuts through the paint
        gx0 = math.floor(r.left() / BOARD.TNUT) * BOARD.TNUT + BOARD.TNUT / 2
        gy0 = math.floor((r.top() - dy) / BOARD.TNUT) * BOARD.TNUT + BOARD.TNUT / 2
        if res.screen_scale * BOARD.TNUT > 6:
            yy = gy0
            while yy < r.bottom() - dy + BOARD.TNUT:
                xx = gx0
                while xx < r.right():
                    c.drawCircle(xx, yy + dy, 8.0, tn)
                    xx += BOARD.TNUT
                yy += BOARD.TNUT
        c.drawRect(skia.Rect.MakeLTRB(r.left(), r.top(), r.right(), r.top() + 26), paint((255, 255, 255), 0.22 * a))
        c.drawRect(skia.Rect.MakeLTRB(r.left(), r.bottom() - 26, r.right(), r.bottom()), paint((0, 0, 0), 0.22 * a))
        c.restore()
        if self.outline:
            c.drawRect(r, paint(self.outline, 0.9 * a, stroke=18))
        cx, cy = (r.left() + r.right()) / 2, (r.top() + r.bottom()) / 2
        for row in self.labels:
            draw_row(c, res, dict(row, kind="ink", align="center"), cx, cy + row["dy"], a, t)
        c.restore()


class Gone(It):
    """Money lost: an empty frame of red tape where the panel was, hatched with thin red tape; it wipes down from the
    top at t_in. It sits over the panels: when a green copy is hoisted into it (t_fill), the hatching fades and the
    red frame stays round the green."""
    z = 32

    def __init__(self, x0, x1, y0, y1, t_in=-5.0, dur=0.4, t_fill=None):
        super().__init__(t_in, None, None, True)
        self.x0, self.x1, self.y0, self.y1, self.dur, self.t_fill = x0, x1, y0, y1, dur, t_fill

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, self.y0 - 200, self.x1 + 200, self.y1 + 200)

    def cues(self):
        return []

    def draw(self, c, res, t):
        a = self.fade(t)
        k = 1.0 if self.t_in <= -1.0 else ease_in_out(ramp(t, self.t_in, self.dur))
        if a * k <= 0.01:
            return
        x0, x1, y0, y1 = self.x0, self.x1, self.y0, self.y1
        ye = y0 + (y1 - y0) * k
        c.save()
        c.clipRect(skia.Rect.MakeLTRB(x0 - 60, y0 - 60, x1 + 60, ye + 2))
        fa = a * (1.0 if self.t_fill is None else 1 - ramp(t, self.t_fill - 0.2, 0.3))
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), paint((60, 6, 6), 0.35 * fa))
        c.save()
        c.clipRect(skia.Rect.MakeLTRB(x0, y0, x1, y1))
        hp = paint(RED, 0.30 * fa, stroke=16)
        x = x0 - (y1 - y0)
        while x < x1:
            c.drawLine(x, y1, x + (y1 - y0), y0, hp)
            x += 130.0
        c.restore()
        w = 30.0
        for (a0, b0, a1, b1) in ((x0, y0, x1, y0 + w), (x0, y1 - w, x1, y1), (x0, y0, x0 + w, y1), (x1 - w, y0, x1, y1)):
            draw_tape(c, res, a0, b0, a1, b1, RED, a, int(a0 + b0) % 97, 1.0)
        c.restore()


# ------------------------------------------------------------------ the route: holds and the rope
class Route(It):
    """The S&P 500's route: an orange hold at each close, the rope run through them. times = when the rope reaches
    each point (None: all there). big = indices of the big holds (the record, the low, the new record)."""
    z = 40

    def __init__(self, pts, times=None, t_in=-5.0, big=(), r=52.0, rbig=96.0, rope=28.0, pulses=()):
        super().__init__(t_in, None, None, True)
        self.pts, self.times, self.big, self.r, self.rbig, self.rope = pts, times, set(big), r, rbig, rope
        self.pulses = list(pulses)                          # (t, index): a ring of chalk light round a hold

    def bounds(self, res):
        xs = [p[0] for p in self.pts]
        ys = [p[1] for p in self.pts]
        return skia.Rect.MakeLTRB(min(xs) - 400, min(ys) - 400, max(xs) + 400, max(ys) + 400)

    def cues(self):
        return []

    def progress(self, t):
        """(index of the last point reached, share of the next segment drawn)."""
        if self.times is None:
            return len(self.pts) - 1, 0.0
        ts = self.times
        if t < ts[0]:
            return -1, 0.0
        for i in range(len(ts) - 1):
            if t < ts[i + 1]:
                return i, (t - ts[i]) / max(1e-6, ts[i + 1] - ts[i])
        return len(ts) - 1, 0.0

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.25)
        if a <= 0.01:
            return
        i, u = self.progress(t)
        if i < 0:
            return
        pts = self.pts
        path = skia.Path()
        path.moveTo(*pts[0])
        for k in range(1, i + 1):
            path.lineTo(*pts[k])
        if i < len(pts) - 1 and u > 0:
            (xa, ya), (xb, yb) = pts[i], pts[i + 1]
            path.lineTo(xa + (xb - xa) * u, ya + (yb - ya) * u)
        rw = self.rope
        sp = paint(SHADOW, 0.55 * a, stroke=rw * 1.1, blur=rw * 0.5)
        sp.setStrokeJoin(skia.Paint.kRound_Join)
        sp.setStrokeCap(skia.Paint.kRound_Cap)
        c.save()
        c.translate(rw * 0.5, rw * 0.9)
        c.drawPath(path, sp)
        c.restore()
        rp = paint((234, 228, 212), a, stroke=rw)
        rp.setStrokeJoin(skia.Paint.kRound_Join)
        rp.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawPath(path, rp)
        fp = paint(ORANGE, 0.85 * a, stroke=rw * 0.55)
        fp.setPathEffect(skia.DashPathEffect.Make([rw * 0.7, rw * 1.1], 0.0))
        c.drawPath(path, fp)
        hp = paint((255, 255, 255), 0.18 * a, stroke=rw * 0.25)
        c.save()
        c.translate(-rw * 0.18, -rw * 0.22)
        c.drawPath(path, hp)
        c.restore()
        for k in range(0, i + 1):
            x, y = pts[k]
            tk = -9.0 if self.times is None else self.times[k]
            g = ease_out_cubic(ramp(t, tk, 0.16))
            if g <= 0:
                continue
            rr = (self.rbig if k in self.big else self.r) * (0.6 + 0.4 * g) * (1 + 0.15 * (1 - g))
            round_shadow(c, res, x + rr * 0.18, y + rr * 0.3, rr * 1.15, rr * 1.0, 0.6 * a * g)
            img = tex(res, f"hold{(k * 7) % 6}", 256)
            p = skia.Paint(AntiAlias=True)
            p.setAlphaf(a * g)
            s = rr * 256 / 78 / 2
            c.save()
            c.translate(x, y)
            c.rotate(jit(5, k) * 60)
            c.drawImageRect(img, skia.Rect.MakeLTRB(-s, -s, s, s), SAMPLING, p)
            c.restore()
        for (tp, k) in self.pulses:
            if tp <= t < tp + 0.8 and k <= i:
                x, y = pts[k]
                q = ramp(t, tp, 0.8)
                rr = self.rbig * (1.2 + 1.6 * q)
                c.drawCircle(x, y, rr, paint((255, 236, 200), 0.55 * a * (1 - q), stroke=14))


# ------------------------------------------------------------------ the bands and the fixed lines
class Band(Item):
    """Bottom: from y down, the wall in deep night (opaque: nothing behind the captions). Top: a faint shade."""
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
            ground(c, res, res.view)
            c.restore()
            mp = paint((46, 48, 54), 1.0)
            mp.setBlendMode(skia.BlendMode.kMultiply)
            c.drawRect(r, mp)
            c.drawRect(r, lin(0, y0, 0, Hh, [(0, 0, 0, 60), (0, 0, 0, 110), (0, 0, 0, 150)], [0.0, 0.4, 1.0]))
        else:
            c.drawRect(r, lin(0, 0, 0, y0, [(0, 0, 0, 90), (0, 0, 0, 20)]))
        mk = lin(0, y0, 0, y1, [(0, 0, 0, 0), (0, 0, 0, 255)])
        mk.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(skia.Rect.MakeLTRB(0, min(y0, y1), W, max(y0, y1)), mk)
        c.restore()
        c.restore()


class Disclaimer(Item):
    """The fixed lines just under the scene, all film long, in light type on the shaded wall."""
    z = 97

    def __init__(self, lines, frac_y=0.684, size_frac=0.0150, gap=0.022):
        super().__init__(-5.0, None, None, False)
        self.lines, self.fy, self.fs, self.gap = lines, frac_y, size_frac, gap

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, Hh = size.width(), size.height()
        c.save()
        c.resetMatrix()
        fs = min([Hh * self.fs] + [fit(s, 0.76 * W, "labs", 0.02) for s in self.lines])
        for i, s in enumerate(self.lines):
            x, y = 0.465 * W, Hh * (self.fy + i * self.gap)
            dtext(c, res, s, x, y, fs, "labs", paint((0, 0, 0), 0.6, blur=fs * 0.2), 0.02, "center")
            dtext(c, res, s, x, y, fs, "labs", paint((236, 238, 230), 0.95), 0.02, "center")
        c.restore()


# ------------------------------------------------------------------ the film
def route_pts():
    """World points of the S&P 500 route: x = the date (the old high's day .. the new record's day), y = the close as a
    height on the wall (the old high = -4000)."""
    out = []
    for d, v in F.ROUTE:
        x = BOARD.RX0 + (d - F.PEAK_DATE).days / F.GONE_DAYS * (BOARD.RX1 - BOARD.RX0)
        y = -v / F.PEAK * 100 * U
        out.append((x, y))
    return out


def build_film(doc):
    global DUR
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    DUR = dur
    BOARD.make()
    look = dict(board="charcoal.png", bg=BG, grade=(1.01, 1.0, 0.99), grain=0.016, glow=0.12, vignette=0.34,
                curve=0.12, dim=DIM)
    film = Film(dur, fps=30, look=look)
    kit.use_look("night")
    film.fade_in, film.fade_out = 0.0, 0.0                       # the last frame IS the first frame
    film.room_tone = []
    add = film.add
    film._frames = []

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.22, zmax=1.6, radius=None):
        zw, zh = (RIGHT_F - LEFT_F) * FW / (x1 - x0), (BOT_F - TOP_F) * FH / (y1 - y0)
        z = min(zmax, zw, zh) * k
        film._frames.append((round(t, 2), round(zw, 3), round(zh, 3)))
        cx = (x0 + x1) / 2 + (0.5 - (LEFT_F + RIGHT_F) / 2) * FW / z
        cy = (y0 + y1) / 2 + (0.5 - (TOP_F + BOT_F) / 2) * FH / z
        film.cam(t, cx, cy, z, rot)
        lx, ly = light or ((x0 + x1) / 2, (y0 + y1) / 2)
        film.focus(t, lx, ly, radius or 0.85 * FH / z, strength)
        return z

    def sh(b, dx=0.0, dy=0.0):
        return (b[0] + dx, b[1] + dy, b[2] + dx, b[3] + dy)

    def mid(b):
        return ((b[0] + b[2]) / 2, (b[1] + b[3]) / 2)

    # ------------------------------------------------------------ word times
    t1_hund, t1_needed, t1_even = W(1, "hundred"), W(1, "needed"), W(1, "even.")
    t2_lose, t2_pct, t2_hund, t2_fifty2 = W(2, "Lose"), W(2, "percent:"), W(2, "hundred"), W(2, "fifty.")
    t3_hund, t3_doub, t3_left = W(3, "hundred"), W(3, "doubling"), W(3, "left.")
    t4_two, t4_record, t4_fift = W(4, "two"), W(4, "record:"), W(4, "fifteen")
    t5_march, t5_nine, t5_down, t5_fifty = W(5, "March"), W(5, "nine,"), W(5, "down"), W(5, "fifty-seven")
    t6_get, t6_needed, t6_hund, t6_pct = W(6, "Getting"), W(6, "needed"), W(6, "hundred"), W(6, "percent.")
    t7_next, t7_march, t7_thirt, t7_five, t7_later = (W(7, "next"), W(7, "March"), W(7, "thirteen:"), W(7, "five"),
                                                      W(7, "later."))
    t8_small, t8_gains, t8_ten, t8_eleven = W(8, "Small"), W(8, "gains:"), W(8, "ten"), W(8, "eleven.")
    t9_twenty, t9_tf = W(9, "twenty,"), W(9, "twenty-five.")
    t10_big, t10_loss, t10_avoid = W(10, "big"), W(10, "loss"), W(10, "avoid.")
    t11_spread, t11_never, t11_borrowed, t11_cash = W(11, "Spread"), W(11, "Never"), W(11, "borrowed"), W(11, "cash")
    t12_fall, t12_way = W(12, "fall,"), W(12, "way")

    owners = {}

    def own_since(key, mark):
        done = {id(i) for v in owners.values() for i in v}
        for it in film.items[mark:]:
            if isinstance(it, It) and id(it) not in done:
                owners.setdefault(key, []).append(it)

    RP = route_pts()
    I_LOW = [d for d, _ in F.ROUTE].index(F.LOW_DATE)
    BIG = (0, I_LOW, len(RP) - 1)
    Y_LEFT = -F.LEFT_PCT * U                                  # -1729: the top of what was left
    cx0, cx1 = BOARD.C_COL
    CXM = (cx0 + cx1) / 2
    bx0, bx1 = BOARD.B_COL
    BXM = (bx0 + bx1) / 2

    # ============================================================ A HOOK (frame 0; lines 1, 12)
    mark = len(film.items)
    big_s = min(1700.0, fit(F.A_BIG, 3150, "fig"))
    q_s = min(450.0, fit(F.A_Q, 3300, "fig", 0.01))
    n_s = min(250.0, fit(F.A_NOTE, 3200, "lab", 0.03))
    y_top = -6660.0
    yA1 = y_top + cap("fig") * big_s
    yA2 = yA1 + 150 + cap("fig") * q_s
    yA3 = yA2 + 120 + cap("lab") * n_s
    assert yA3 < -4880, yA3
    headA = add(Type(0.0, 0.0, [
        dict(text=F.A_BIG, dy=yA1, size=big_s, kind="vg"),
        dict(text=F.A_Q, dy=yA2, size=q_s, kind="vw", track=0.01),
        dict(text=F.A_NOTE, dy=yA3, size=n_s, kind="vm", font="lab", track=0.03),
    ]))
    routeA = add(Route(RP, None, big=BIG, pulses=[(t1_needed, len(RP) - 1), (t1_even, I_LOW)]))
    colA = [add(Panel(cx0, cx1, Y_LEFT, 0.0, labels=[
                dict(text=F.C_LEFT, dy=-230, size=330, font="fig"),
                dict(text=F.C_LEFT2, dy=40, size=210, font="lab")])),
            add(Gone(cx0, cx1, YH, Y_LEFT))]
    dropA = add(Type(CXM, (YH + Y_LEFT) / 2, [dict(text=F.A_DROP, dy=cap("fig") * 300 / 2, size=300, kind="vr",
                                                    max_w=cx1 - cx0 - 80)], w=900))
    bA = (-1800, y_top - 90, 1800, 140)
    own_since("A", mark)

    # ============================================================ B THE RULE (lines 2, 3)
    mark = len(film.items)
    yB = -5000.0
    add(Type(BOARD.XB, 0.0, [
        dict(text=F.B_HEAD, dy=yB - 420, size=560, kind="vw", track=0.04),
        dict(text=F.B_KEY, dy=yB - 60, size=230, kind="vm", font="lab", track=0.06),
    ]))
    for v, s in F.B_TICKS:                                     # the scale beside the column
        yy = -v * U
        add(TapeLine(bx0 - 190, bx0 - 40, yy, L(2) - 0.3, h=26, dur=0.01))
        add(Type(bx0 - 230, yy + cap("lab") * 190 / 2, [dict(text=s, dy=0.0, size=190, kind="vm", font="lab",
                                                             align="right")], w=600))
    t_peel = t2_pct + 0.02
    add(Panel(bx0, bx1, YH, 0.0, labels=[dict(text=F.B_START, dy=100, size=420, font="fig")], until=t_peel))
    add(Panel(bx0, bx1, YH, YH / 2, t_in=t_peel, pop=True, peel=(t_peel, 0.75)))
    add(Panel(bx0, bx1, YH / 2, 0.0, t_in=t_peel, pop=True, labels=[
        dict(text=F.B_LEFT, dy=40, size=430, font="fig", t=t2_fifty2 - 0.03, ph=True, ph_t=t_peel),
        dict(text=F.B_LEFT2, dy=290, size=220, font="lab", t=t2_fifty2 + 0.1)]))
    t_brise = t3_hund - 0.35
    add(Gone(bx0, bx1, YH, YH / 2, t_in=t_peel + 0.05, t_fill=t_brise + 0.5))
    add(Type(BXM, YH * 0.75 + cap("fig") * 340 / 2, [dict(text=F.B_LOSS, dy=0.0, size=340, kind="vr", t=t_peel + 0.05,
                                                          max_w=bx1 - bx0 - 80, t_off=t_brise)], w=900))
    add(Panel(bx0, bx1, YH, YH / 2, rise=(t_brise, 0.6, -YH / 2), labels=[
        dict(text=F.B_NEED, dy=cap("fig") * 400 / 2, size=400, font="fig", t=t3_hund - 0.02, ph=True,
             ph_t=t3_hund - 0.35)]))
    add(Type(-3580.0, -2600.0, [
        dict(text=F.B_X2, dy=0.0, size=400, kind="vw", t=t3_doub - 0.03, ph=True, ph_t=L(3)),
        dict(text=F.B_X2B, dy=140 + cap("fig") * 400, size=400, kind="vg", t=t3_doub + 0.25, ph=True, ph_t=L(3)),
    ], w=1300))
    bB = (-6080, yB - 420 - cap("fig") * 560 - 90, -2950, 140)
    own_since("B", mark)

    # ============================================================ C THE S&P 500 (lines 4-7)
    mark = len(film.items)
    hs = min(950.0, fit(F.C_HEAD, 3000, "fig", 0.02))
    yC1 = y_top + cap("fig") * hs + 120
    head_C = add(Type(0.0, 0.0, [
        dict(text=F.C_HEAD, dy=yC1, size=hs, kind="vo", track=0.02, t_off=L(5) + 0.1),
        dict(text=F.C_HEAD2, dy=yC1 + 150 + cap("lab") * 240, size=240, kind="vm", font="lab", track=0.06,
             t_off=L(5) + 0.1),
        dict(text=F.C_SRC, dy=yC1 + 150 + cap("lab") * 240 + 110 + cap("labs") * 180, size=180, kind="vm",
             font="labs", track=0.06, t_off=L(5) + 0.1),
    ]))
    # the route, bolted on as it is told: the record hold first, the fall on line 5, the climb on line 7
    times = [None] * len(RP)
    times[0] = L(4) - 0.45
    t_f0, t_f1 = t5_march - 0.15, t5_nine + 0.35
    for k in range(1, I_LOW + 1):
        times[k] = t_f0 + (t_f1 - t_f0) * k / I_LOW
    t_c0, t_c1 = t7_next - 0.1, t7_thirt + 0.25
    n_c = len(RP) - 1 - I_LOW
    for k in range(I_LOW + 1, len(RP)):
        times[k] = t_c0 + (t_c1 - t_c0) * (k - I_LOW) / n_c
    routeC = add(Route(RP, times, big=BIG, pulses=[(t4_record, 0), (t5_nine + 0.4, I_LOW), (t7_thirt + 0.3, len(RP) - 1)]))
    oh = add(TapeLine(cx1 + 30, 1700.0, YH, L(4) + 0.2, h=30, dash=(150, 90), dur=0.8))  # the old high, across the wall
    oh.z = 38
    # the peak tag (line 4), above the record hold
    px, py = RP[0]
    tx0 = px - 300
    pk_s = 280.0
    add(Type(tx0, 0.0, [
        dict(text=F.C_PEAK, dy=py - 590, size=pk_s, kind="vw", align="left", t=t4_fift - 0.03, ph=True,
             ph_t=L(4) + 0.3),
        dict(text=F.C_PEAK_L, dy=py - 150, size=180, kind="vm", font="lab", align="left", track=0.05,
             t=t4_record - 0.05, wipe=True),
    ], w=1500))
    add(Tag(F.C_PEAK_D, tx0, py - 420, 150, t_in=L(4) + 0.35, seed=11))
    # the column: the full panel (the old high = 100%), peeled on 'down', re-stacked on line 6
    t_cpeel = t5_down - 0.02
    add(Panel(cx0, cx1, YH, 0.0, t_in=L(4) - 0.45, until=t_cpeel))
    add(Panel(cx0, cx1, YH, Y_LEFT, t_in=t_cpeel, pop=True, peel=(t_cpeel, 0.8)))
    add(Panel(cx0, cx1, Y_LEFT, 0.0, t_in=t_cpeel, pop=True, labels=[
        dict(text=F.C_LEFT, dy=-230, size=330, font="fig", t=t5_nine + 0.35, ph=True, ph_t=t_cpeel),
        dict(text=F.C_LEFT2, dy=40, size=210, font="lab", t=t5_nine + 0.45)]))
    add(Gone(cx0, cx1, YH, Y_LEFT, t_in=t_cpeel + 0.05, t_fill=t6_needed + 0.4))
    add(Type(CXM, (YH + Y_LEFT) / 2, [dict(text=F.C_DROP, dy=cap("fig") * 300 / 2, size=300, kind="vr",
                                           t=t5_fifty - 0.03, ph=True, ph_t=t_cpeel + 0.2, max_w=cx1 - cx0 - 80,
                                           t_off=t6_get + 0.05)], w=900))
    # the low tag (line 5), below and right of the low hold
    lx, ly = RP[I_LOW]
    lx0 = lx + 130
    add(Type(lx0, 0.0, [
        dict(text=F.C_LOW, dy=ly + 150 + cap("fig") * 300, size=300, kind="vw", align="left", t=t5_nine + 0.35,
             ph=True, ph_t=t5_march),
        dict(text=F.C_LOW_L, dy=ly + 150 + cap("fig") * 300 + 450, size=180, kind="vm", font="lab", align="left",
             track=0.05, t=t5_nine + 0.45, wipe=True),
    ], w=1500))
    add(Tag(F.C_LOW_D, lx0, ly + 150 + cap("fig") * 300 + 210, 150, t_in=t5_march, seed=12))
    # line 6: what was left, stacked 2.31 times
    h_left = -Y_LEFT
    copy1 = add(Panel(cx0, cx1, Y_LEFT - h_left, Y_LEFT, rise=(t6_get + 0.05, 0.6, h_left), labels=[
        dict(text=F.C_STACK1, dy=cap("fig") * 330 / 2, size=330, font="fig", t=t6_get + 0.4)]))
    h_part = YH - (Y_LEFT - h_left)                           # negative: the 0.31 piece's height
    piece = add(Panel(cx0, cx1, YH, Y_LEFT - h_left, rise=(t6_needed + 0.05, 0.55, 2 * h_left), labels=[
        dict(text=F.C_STACK2, dy=cap("fig") * 230 / 2, size=230, font="fig", t=t6_needed + 0.4)]))
    assert abs(-h_part - F.STACK_PART * h_left) < 0.01, (h_part, F.STACK_PART * h_left)
    need6 = add(Type(0.0, 0.0, [
        dict(text=F.C_NEED, dy=yA1, size=big_s, kind="vg", t=t6_hund - 0.03, ph=True, ph_t=t6_get - 0.05,
             t_off=L(7) + 0.1),
        dict(text=F.C_NEED_SUB, dy=yA1 + 150 + cap("lab") * 260, size=260, kind="vm", font="lab", track=0.04,
             t=t6_pct - 0.05, wipe=True, t_off=L(7) + 0.1),
    ]))
    # line 7: the climb to the new record, its tag, and the time line along the foot
    rx, ry = RP[-1]
    add(Type(1700.0, 0.0, [
        dict(text=F.C_REC, dy=ry - 590, size=pk_s, kind="vw", align="right", t=t7_thirt + 0.25, ph=True,
             ph_t=t7_next),
        dict(text=F.C_REC_L, dy=ry - 150, size=180, kind="vm", font="lab", align="right", track=0.05,
             t=t7_next - 0.05, wipe=True),
    ], w=1500))
    add(Tag(F.C_REC_D, 1700.0, ry - 420, 150, t_in=t7_march, align="right", seed=13))
    yt = -560.0
    add(TapeLine(RP[0][0], RP[-1][0], yt, t7_five - 0.25, h=30, ticks=110, dur=0.55))
    add(Type((RP[0][0] + RP[-1][0]) / 2, 0.0, [dict(text=F.C_GONE, dy=yt + 140 + cap("lab") * 230, size=230, kind="vw",
                                                     font="lab", track=0.04, t=t7_five - 0.03, wipe=True,
                                                     max_w=RP[-1][0] - RP[0][0] - 100)], w=1500))
    own_since("C", mark)
    bC4 = (-1800, y_top - 60, 1800, YH + 250)
    bC5 = (-1800, YH - 900, 1500, -700)
    bC6 = (-1800, y_top - 90, 1800, 140)
    bC7 = (-1800, YH - 900, 1800, -120)

    # ============================================================ D THE LADDER (lines 8-10)
    mark = len(film.items)
    xd0, xd1 = BOARD.FACES["D"]
    yD1 = -6620.0 + cap("fig") * 430
    d1 = min(430.0, fit(F.D_HEAD, 3150, "fig", 0.02))
    d2 = min(430.0, fit(F.D_HEAD2, 3150, "fig", 0.02))
    add(Type(BOARD.XD, 0.0, [
        dict(text=F.D_HEAD, dy=yD1, size=d1, kind="vw", track=0.02, t=t8_small - 0.1, wipe=True),
        dict(text=F.D_HEAD2, dy=yD1 + 130 + cap("fig") * d2, size=d2, kind="vg", track=0.02, t=t8_gains - 0.1,
             wipe=True),
    ]))
    XL = 3740.0                                               # bars start; the row's two labels to the left
    S = 2480.0 / F.NEED_PCT                                   # px per 1% (131% = 2,480 px)
    yh = yD1 + 130 + cap("fig") * d2 + 260
    rows_t = [(t8_ten, t8_eleven), (t9_twenty, t9_tf), (t10_big - 0.05, t10_big + 0.2), (t10_loss - 0.05, t10_loss + 0.2)]
    ph_ts = [L(8) + 0.2, L(9) - 0.15, L(10) - 0.2, L(10) - 0.2]
    y_rows = []
    bh = 190.0
    for i, ((ls, gs), (lt, gt)) in enumerate(zip(F.D_ROWS, rows_t)):
        lpct, gpct = F.LADDER[i]
        yr = yh + i * 720
        y_rows.append(yr)
        slow = 0.15 if gpct > 60 else 0.0
        add(TapeBar(XL, yr, lpct * S, bh, lt - 0.05, RED, dur=0.25, seed=20 + i))
        add(TapeBar(XL, yr + bh + 30, gpct * S, bh, gt - 0.05, GREEN, dur=0.25 + slow, seed=30 + i))
        add(Type(0.0, 0.0, [
            dict(text=ls, dy=yr + bh / 2 + cap("fig") * 300 / 2, size=300, kind="vr", align="right", dx=XL - 60,
                 t=lt - 0.03, ph=True, ph_t=ph_ts[i]),
            dict(text=gs, dy=yr + bh + 30 + bh / 2 + cap("fig") * 300 / 2, size=300, kind="vg", align="right",
                 dx=XL - 60, t=gt - 0.03 + slow, ph=True, ph_t=ph_ts[i]),
        ], w=2600))
    add(Tag(F.D_S_P, XL + F.LADDER[3][0] * S + 70, y_rows[3] + bh / 2, 125, t_in=t10_loss + 0.25, seed=14))
    bD8 = (2950, -6700, 6300, y_rows[1] + 2 * bh + 160)
    bD10 = (2950, -6720, 6300, -1480)
    own_since("D", mark)

    # ============================================================ E THE LESSON (lines 10, 11)
    mark = len(film.items)
    e_s = min(470.0, fit(F.E_HEAD, 3200, "fig", 0.02))
    yE = -1830.0
    add(Type(BOARD.XD, 0.0, [
        dict(text=F.E_HEAD, dy=yE, size=e_s, kind="vw", track=0.02, t=t10_avoid - 0.08, wipe=True),
        dict(text=F.E_NOTE, dy=yE + 210, size=170, kind="vm", font="lab", track=0.06, t=t10_avoid + 0.3),
    ]))
    tag_t = [t11_spread, t11_borrowed, t11_cash]
    for i, ((tt, sub), t0) in enumerate(zip(F.E_TAGS, tag_t)):
        yt_ = -1320.0 + i * 470
        add(Tag(tt, xd0 + 80, yt_, 210, t_in=t0 - 0.08, rgb=TAPE_W, seed=40 + i, rot=jit(9, i) * 0.8))
        add(Type(xd0 + 100, 0.0, [dict(text=sub, dy=yt_ + 160 + cap("lab") * 170, size=170, kind="vm", font="lab",
                                       align="left", track=0.04, t=t0 + 0.25, wipe=True, max_w=3000)], w=3000))
    add(Type(xd1 - 60, 0.0, [dict(text=F.E_SRC, dy=-1320.0 + cap("lab") * 170 / 2, size=170, kind="vm", font="lab",
                                  align="right", track=0.06, t=t11_never)], w=1500))
    bE = (2950, -2400, 6300, 60)
    own_since("E", mark)

    # ------------------------------------------------------------ the wall and the light
    board = Ground()
    film.items[film.items.index(film.board)] = board
    film.board = board
    pools = []
    for (fx, fy) in ((BOARD.XB, -4600), (BOARD.XB, -1400), (0, -5400), (0, -2600), (0, -300),
                     (BOARD.XD, -5200), (BOARD.XD, -2600), (BOARD.XD, -500)):
        pools.append((fx, fy, 2700, 2300, (255, 250, 238)))
    add(Lights(pools))

    # ============================================================ camera
    lightA = mid(bA)
    frame(0.0, *bA, rot=-0.08, light=lightA)
    frame(t1_hund, *sh(bA, 0.0, 20.0), rot=-0.06, k=1.012, light=lightA)
    frame(E(1) + 0.05, *sh(bA, 0.0, -80.0), rot=-0.03, k=1.03, light=lightA)
    frame(L(2) + 0.35, *bB, rot=0.06, light=mid(bB))
    frame(E(2) + 0.02, *sh(bB, 0.0, 30.0), rot=0.04, k=1.012, light=mid(bB))
    frame(E(3) - 0.1, *sh(bB, 0.0, -40.0), rot=0.02, k=1.03, light=mid(bB))
    frame(L(4) + 0.4, *bC4, rot=-0.05, light=mid(bC4))
    frame(E(4) + 0.02, *sh(bC4, 0.0, 30.0), rot=-0.03, k=1.012, light=mid(bC4))
    frame(L(5) + 0.45, *bC5, rot=0.05, light=mid(bC5))
    frame(E(5) + 0.02, *sh(bC5, 0.0, 30.0), rot=0.03, k=1.012, light=mid(bC5))
    frame(L(6) + 0.4, *bC6, rot=-0.04, light=mid(bC6))
    frame(E(6) + 0.08, *sh(bC6, 0.0, 25.0), rot=-0.03, k=1.008, light=mid(bC6))
    frame(L(7) + 0.4, *bC7, rot=0.04, light=mid(bC7))
    frame(E(7) + 0.02, *sh(bC7, 40.0, 20.0), rot=0.03, k=1.012, light=mid(bC7))
    frame(L(8) + 0.4, *bD8, rot=-0.05, light=mid(bD8))
    frame(E(9) + 0.02, *sh(bD8, 0.0, 40.0), rot=-0.03, k=1.012, light=mid(bD8))
    frame(L(10) + 0.3, *bD10, rot=0.04, light=mid(bD10))
    frame(E(10) + 0.02, *sh(bD10, 0.0, 20.0), rot=0.03, k=1.01, light=mid(bD10))
    frame(L(11) + 0.3, *bE, rot=-0.04, light=mid(bE))
    t_go = E(11) + 0.08
    frame(t_go, *sh(bE, 0.0, -20.0), rot=-0.02, k=1.01, light=mid(bE))
    t_A = E(12) + 0.15
    bG = (-1800, -4600, 1800, 120)                            # back on wall C: the column and the fall
    t_g = (t_go + t_A) / 2 + 0.15
    frame(t_g, *bG, rot=0.03, light=mid(bG))
    frame(t_A, *bA, rot=-0.08, light=lightA)
    # away windows: a cluster is hidden until the camera comes, and fades once it has gone
    t_back = t_g - 1.25
    leave = dict(A=[(L(2) + 0.1, t_back)],
                 B=[(-10.0, L(2) - 0.3), (L(4) + 0.15, None)],
                 C=[(-10.0, L(4) - 0.45), (L(8) + 0.25, None)],
                 D=[(-10.0, L(8) - 0.45), (L(11) - 0.1, None)],
                 E=[(-10.0, L(8) - 0.45), (t_go + 0.12, None)])
    for key, items in owners.items():
        for it in items:
            it.away = leave[key]
    headA.away = [(L(2) + 0.1, t_A - 0.7)]
    for it in (head_C,):
        it.away = [(-10.0, L(4) - 0.45), (L(8) + 0.25, None)]

    def wob(t):
        hx = 7 * math.sin(t * 0.83 + 1.3) + 4 * math.sin(t * 1.71 + 0.2) + 2.5 * math.sin(t * 3.3)
        hy = 6 * math.sin(t * 0.67 + 2.1) + 3.5 * math.sin(t * 1.93 + 1.1) + 2 * math.sin(t * 2.9 + 0.5)
        hr = 0.12 * math.sin(t * 0.51 + 0.4) + 0.05 * math.sin(t * 1.37)
        return hx, hy, hr
    k0 = [k for k in film.cam_keys if k[0] == 0.0][0]
    w0 = wob(0.0)
    n0 = int(math.ceil((dur - 0.5) * 30))
    hold = [m / 30 for m in range(n0, int(math.floor(dur * 30)) + 1)] + [dur]
    assert E(12) - 0.4 < t_A < hold[0] - 0.1, ("no room for the loop", E(12), t_A, hold[0])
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

    add(Band(0.652, False))
    add(Band(0.058, True, soft=0.016))
    add(Disclaimer([F.SOURCES_TXT, F.DISCLAIMER_TXT]))

    # ============================================================ sound (make_score.py reads film._sound)
    film.cue("impact", t5_fifty + 0.02, 0.10)
    film.cue("impact", t6_hund + 0.02, 0.10)
    auto = [x for x in film.all_cues() if x["type"] == "whoosh" and x["gain"] >= 0.3]
    film.auto_whoosh = False
    starts = [L(i) for i in sorted(doc.seg)]
    ends = [E(i) for i in sorted(doc.seg)]
    for x in auto:
        t_w, g_w = max(0.0, x["t"] - 0.08), round(min(0.34, 0.5 * x["gain"]), 2)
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
        if x["type"] not in ("whoosh", "boom", "riser", "stamp", "impact") and \
                any(-0.15 <= x["t"] - s0 <= 0.3 for s0 in starts if s0 > 0.5):
            g = min(g, 0.05)
        film.sfx.append(dict(x, gain=round(g, 3)))
    vinyl, tapes = [], []
    for it in film.items:
        if isinstance(it, Type):
            for r in it.rows:
                if r.get("t") is not None and r["t"] > 0.2:
                    vinyl.append((r["t"], r.get("wdur", 0.3) if r.get("wipe") else 0.12, r["size"], bool(r.get("wipe"))))
        if isinstance(it, (Tag, TapeBar, TapeLine)) and it.t_in > 0.2:
            tapes.append((it.t_in, getattr(it, "dur", 0.22)))
    holds = [tk for tk in times if tk is not None and tk > 0.2]
    film._sound = dict(sections=(L(2), L(4), L(8), L(10)), t_A=t_A, vinyl=vinyl, tapes=tapes, holds=holds,
                       peels=[(t_peel, 0.75), (t_cpeel, 0.8)],
                       rises=[(t3_hund - 0.35, 0.6), (t6_get + 0.05, 0.6), (t6_needed + 0.05, 0.55)],
                       fall=(t_f0, t_f1), climb=(t_c0, t_c1), subs=(t5_fifty + 0.02, t6_hund + 0.02),
                       chime=[t7_thirt + 0.3], clink=[t4_record, t7_thirt + 0.3],
                       tense=(L(5), L(6)), lesson=L(10))
    film._hits = dict(t0=0.0, l1=E(1) - 0.05, l2=E(2) - 0.05, l3=E(3) - 0.05, l4=E(4) - 0.05, l5=E(5) - 0.05,
                      l6=E(6) - 0.05, l7=E(7) - 0.05, l8=E(8) - 0.05, l9=E(9) - 0.05, l10=E(10) - 0.05,
                      l11=E(11) - 0.05, glide=t_g, loop=t_A, end=dur - 0.03)
    film._timing_report = T.report()
    return film
