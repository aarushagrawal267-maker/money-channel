"""196: AVERAGE STOCK MARKET RETURN: 10%, BUT RARELY IN ONE YEAR.  Vertical Short (1080x1920) on this film's own
world, THE CHALK CELLAR BY CANDLELIGHT: a wine cellar cut into pale chalk, seen straight on at night. Pick-marked
limestone with candle soot (make_board.py), warm candle and lamp pools over each cluster, cool dark between. Every
word and figure is FIRE-BRANDED into oak (a planked sign, a barrel head, wine-crate ends): it flashes ember-orange on
the word that says it and cools to black char with a wisp of smoke; before that the wood is blank. Small print is typed
on cream cellar tags; brass plates label the shelves. No brand, label or logo is drawn; the bottles carry only years.

  TRUE SCALE  the S&P 500's 98 calendar years 1928-2025 are 98 bottles in one oak rack, one bottle per year, the
              year stamped on its capsule (red wax = a year below 0%, gold foil = above 20%, tin = in between). Each
              of the 25 shelves is a 4-point band of return (brass plates "-44 TO -40%" at the bottom ... "52 TO 56%"
              at the top), aligned so 8 TO 12% is one shelf; every bottle sits on the shelf holding its year's return
              (facts.SHELVES, asserted). The rack is 11 bottles wide because the fullest shelves hold 11.
  Layout (x right, y down, world px): left column XL (the hook A at the top, the crate ends B, the lesson plank D at
  the bottom); the rack to the right (cubbies from RX0), its brass boundary plates to its left.
Camera: A (frame 0) -> down to B -> across to the rack (it fills, year by year) -> the 8-12% shelf -> down to the losses
-> up to the big years -> the whole rack -> 1928 up top, 1931 at the bottom -> across to D -> back over D and the rack
-> home to A; the last 0.5 s holds A's frame-0 key (the handheld wobble cancelled), so the last frame is the first.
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
from engine import SAMPLING, Film, Item, Spline, ease_in_out, ease_out_cubic, paint, ramp  # noqa: E402

# ------------------------------------------------------------------ the look
BG = (10, 9, 8)
CHAR = (30, 17, 10)                # branded char
SCORCH = (120, 66, 30)             # singed wood round the letters
EMBER = (255, 132, 38)
OAK_PLANK = (200, 154, 100)
OAK_CRATE = (216, 180, 126)
OAK_BARREL = (176, 124, 76)
OAK_RACK = (118, 78, 46)
IRON = (44, 42, 40)
BRASS = (190, 150, 80)
BRASS_HI = (246, 214, 140)
BRASS_INK = (46, 30, 12)
WAX, WAX_INK = (132, 22, 26), (250, 214, 196)
FOIL, FOIL_INK = (214, 170, 72), (66, 40, 8)
TIN, TIN_INK = (168, 170, 174), (34, 34, 38)
GLASS = (22, 50, 34)
TAG, TAG_INK = (238, 229, 206), (38, 30, 24)
WARM = (255, 196, 96)
DIM = (5, 4, 3)
XL = BOARD.XL
CW = 3300.0                        # the left column's content width
x0L, x1L = XL - CW / 2, XL + CW / 2

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.085, 0.632
LEFT_F, RIGHT_F = 0.068, 0.865

# the rack
PX, PY = 340.0, 310.0              # cubby pitch
NC = 11                            # cubbies per shelf
RX0 = 350.0                        # left edge of the cubbies
RX1 = RX0 + NC * PX                # right edge (4090)
Y0 = 7200.0                        # centre of the 8-12% shelf (k = 0)
STILE = (-380.0, RX0)              # the wide left stile with the brass shelf plates
LAB_X = -820.0                     # centre of the brass boundary plates (0%, +20%, AVERAGE)


def row_y(k):
    return Y0 - k * PY


def cub_x(i):
    return RX0 + (i + 0.5) * PX


RACK_TOP = row_y(F.K_MAX) - PY / 2 - 120
RACK_BOT = row_y(F.K_MIN) + PY / 2 + 120

# ------------------------------------------------------------------ fonts and drawing helpers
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
    if font not in CAP:
        f = skia.Font(tf(font), 1000)
        CAP[font] = abs(f.getMetrics().fCapHeight) / 1000 or 0.7
    return CAP[font]


def capy(size, font):
    return cap(font) * size


def dtext(c, res, text, x, y, size, font, p, track=0.0, align="left"):
    total = mw(text, size, font, track)
    x0 = x - total / 2 if align == "center" else x - total if align == "right" else x
    f = skia.Font(tf(font), size)
    f.setSubpixel(True)
    f.setEdging(skia.Font.Edging.kAntiAlias)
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


def tex(res, name, full):
    side = int(min(full, max(64, full * res.scale / 0.28)))
    return load_img(res, f"{name}_{side}", res.prep / f"{name}.png", side)


def tile_rect(c, img, rect, tw_, p=None, ox=0.0, oy=0.0, pad=0.5, th_=None):
    """Cover rect with copies of img, each tw_ world px wide (drawImageRect tiles, never an image shader)."""
    th_ = th_ or tw_ * img.height() / img.width()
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
    p.setShader(skia.GradientShader.MakeRadial(skia.Point(x, y), max(1e-3, r),
                                               [col(c[:3], c[3] if len(c) == 4 else 255) for c in cols], pos))
    return p


def mix(a, b, k):
    return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))


def jit(seed, k):
    v = math.sin(seed * 12.9898 + k * 78.233) * 43758.5453
    return 2 * (v - math.floor(v)) - 1


def pad_px(res):
    return 2.5 / max(1e-6, res.screen_scale)


def soft_shadow(c, res, r, a, dx=30.0, dy=50.0, grow=0.05):
    p = skia.Paint(AntiAlias=True)
    p.setAlphaf(max(0.0, min(1.0, a)))
    p.setColorFilter(skia.ColorFilters.Blend(col((0, 0, 0)), skia.BlendMode.kSrcIn))
    g = max(r.width(), r.height()) * grow + 40
    c.drawImageRect(tex(res, "rshadow", 256), r.makeOffset(dx, dy).makeOutset(g * 0.6, g), SAMPLING, p)


def modulate(c, res, name, full, rect, tw_, ox=0.0, oy=0.0, a=1.0):
    """Multiply what is already in the current layer by a texture (alpha kept)."""
    m = skia.Paint()
    m.setBlendMode(skia.BlendMode.kModulate)
    m.setAlphaf(a)
    tile_rect(c, tex(res, name, full), rect, tw_, m, ox=ox, oy=oy, pad=pad_px(res))


def _corners(x, y, rot, x0, y0, x1, y1):
    a = math.radians(rot)
    ca, sa = math.cos(a), math.sin(a)
    return [(x + px * ca - py * sa, y + px * sa + py * ca) for px, py in ((x0, y0), (x1, y0), (x0, y1), (x1, y1))]


def text_box(text, x, y, size, font, align="left", track=0.0):
    w = mw(text, size, font, track)
    x0 = x - w / 2 if align == "center" else x - w if align == "right" else x
    return (x0, y - capy(size, font), x0 + w, y + 0.05 * size)


# ------------------------------------------------------------------ items
class It(Item):
    """Item with AWAY windows: away = [(t_leave, t_back), ...]: hidden from t_leave (a 0.3 s fade) until t_back."""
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
            elif t1 is not None and t1 <= t < t1 + 0.35:
                k *= ramp(t, t1, 0.35)
        return k

    def visible(self, t):
        for t0, t1 in self._wins():
            if t0 + 0.32 <= t < (t1 if t1 is not None else 1e9):
                return False
        return t >= self.t_in - 0.01 and (self.t_out is None or t < self.t_out + 0.35)

    def text_rows(self, t):
        """[(text, corners in world px)] of the readable type on screen now (margin checks)."""
        return []


class Wall(Item):
    z = -100

    def __init__(self):
        super().__init__(-5.0, None, None, False)

    def draw(self, c, res, t):
        v = res.view
        c.drawRect(v, paint(BG, 1.0))
        c.save()
        c.clipRect(v)
        tile_rect(c, tex(res, "wall", BOARD.WALL_TEX), v, BOARD.WALL_TILE, None, ox=-700.0, oy=-300.0, pad=pad_px(res))
        c.restore()


def draw_oak(c, res, r, rgb, boards, seed, vertical=False, a=1.0, nails=True, edge=True):
    """A panel of oak boards over rect r (in the current transform): grain, seams, a bevelled edge, iron nails."""
    c.save()
    c.clipRect(r)
    c.drawRect(r, paint(rgb, a))
    c.save()
    if vertical:
        c.translate(r.centerX(), r.centerY())
        c.rotate(90)
        c.translate(-r.centerX(), -r.centerY())
        rr = skia.Rect.MakeXYWH(r.centerX() - r.height() / 2 - 50, r.centerY() - r.width() / 2 - 50,
                                r.height() + 100, r.width() + 100)
    else:
        rr = r.makeOutset(50, 50)
    modulate(c, res, "oak", 1024, rr, 1700.0, ox=seed * 731.0, oy=seed * 417.0, a=a)
    c.restore()
    n = max(1, boards)
    for i in range(n):                       # each board a slightly different tone
        if vertical:
            b = skia.Rect.MakeLTRB(r.left() + r.width() * i / n, r.top(), r.left() + r.width() * (i + 1) / n, r.bottom())
        else:
            b = skia.Rect.MakeLTRB(r.left(), r.top() + r.height() * i / n, r.right(), r.top() + r.height() * (i + 1) / n)
        k = jit(seed, i)
        c.drawRect(b, paint((255, 240, 210) if k > 0 else (40, 24, 10), a * abs(k) * 0.08))
        if i:
            if vertical:
                c.drawRect(skia.Rect.MakeXYWH(b.left() - 9, r.top(), 18, r.height()), paint((30, 18, 8), a * 0.55, blur=5))
                c.drawRect(skia.Rect.MakeXYWH(b.left() + 9, r.top(), 6, r.height()), paint((255, 236, 200), a * 0.18))
            else:
                c.drawRect(skia.Rect.MakeXYWH(r.left(), b.top() - 9, r.width(), 18), paint((30, 18, 8), a * 0.55, blur=5))
                c.drawRect(skia.Rect.MakeXYWH(r.left(), b.top() + 9, r.width(), 6), paint((255, 236, 200), a * 0.18))
        if nails:
            for sx in ((b.left() + 90, b.right() - 90) if not vertical else (b.centerX(),)):
                for sy in ((b.centerY(),) if not vertical else (b.top() + 90, b.bottom() - 90)):
                    c.drawCircle(sx + 4, sy + 6, 20, paint((0, 0, 0), a * 0.35, blur=6))
                    c.drawCircle(sx, sy, 17, paint(IRON, a))
                    c.drawCircle(sx - 5, sy - 5, 6, paint((150, 146, 140), a * 0.6))
    if edge:
        e = 34.0
        c.drawRect(skia.Rect.MakeLTRB(r.left(), r.top(), r.right(), r.top() + e), paint((255, 240, 214), a * 0.22))
        c.drawRect(skia.Rect.MakeLTRB(r.left(), r.bottom() - e, r.right(), r.bottom()), paint((20, 10, 4), a * 0.35))
        c.drawRect(skia.Rect.MakeLTRB(r.left(), r.top(), r.left() + e, r.bottom()), paint((255, 240, 214), a * 0.12))
        c.drawRect(skia.Rect.MakeLTRB(r.right() - e, r.top(), r.right(), r.bottom()), paint((20, 10, 4), a * 0.3))
    c.restore()


class Oak(It):
    """A planked oak sign or a wine-crate end, hung on the wall (drop shadow). A sign that arrives later drops 60 px
    into place on t_in."""
    z = 10

    def __init__(self, x0, y0, x1, y1, rgb=OAK_PLANK, boards=3, rot=0.0, seed=1, t_in=-5.0, t_out=None, vertical=False,
                 crate=False, hang=None, z=None):
        super().__init__(t_in, t_out, z, t_in > 0.2)
        self.r = skia.Rect.MakeLTRB(x0, y0, x1, y1)
        self.rgb, self.boards, self.rot, self.seed, self.vertical, self.crate = rgb, boards, rot, seed, vertical, crate
        self.hang = hang                  # chains from the top corners up to y = hang

    def bounds(self, res):
        top = self.hang if self.hang is not None else self.r.top()
        return skia.Rect.MakeLTRB(self.r.left() - 300, top - 300, self.r.right() + 300, self.r.bottom() + 400)

    def cues(self):
        return [("hang", self.t_in, 0.5, {})] if self.t_in > 0.2 else []

    def drop(self, t):
        u = ramp(t, self.t_in, 0.32)
        return (1 - ease_out_cubic(u)) * -80.0, min(1.0, u * 3)

    def draw(self, c, res, t):
        a = self.fade(t)
        dy, ka = self.drop(t)
        a *= ka
        if a <= 0.01:
            return
        r = self.r
        c.save()
        c.translate(0, dy)
        c.translate(r.centerX(), r.centerY())
        c.rotate(self.rot)
        c.translate(-r.centerX(), -r.centerY())
        if self.hang is not None:
            for hx in (r.left() + r.width() * 0.16, r.right() - r.width() * 0.16):
                y_top = self.hang - dy
                c.drawLine(hx + 20, y_top, hx + 20, r.top() + 40, paint((0, 0, 0), a * 0.35, stroke=30, blur=10))
                k = 0
                yy = y_top
                while yy < r.top():
                    c.drawRoundRect(skia.Rect.MakeXYWH(hx - 16, yy, 32, 70), 16, 16,
                                    paint((70, 66, 60) if k % 2 else (96, 90, 82), a, stroke=10))
                    yy += 56
                    k += 1
                c.drawCircle(hx, y_top, 26, paint(IRON, a))
        soft_shadow(c, res, r, 0.55 * a)
        draw_oak(c, res, r, self.rgb, self.boards, self.seed, self.vertical, a)
        if self.crate:                    # crate end: dark end-grain battens at left and right, dovetail lines
            for bx in (r.left(), r.right() - 150):
                b = skia.Rect.MakeXYWH(bx, r.top(), 150, r.height())
                c.drawRect(b, paint(mix(self.rgb, (70, 44, 20), 0.35), a))
                c.drawRect(b.makeInset(8, 0), paint((255, 236, 200), a * 0.06))
                for j in range(int(r.height() // 160)):
                    yy = r.top() + 80 + j * 160
                    c.drawLine(bx + 20, yy, bx + 130, yy + 30, paint((60, 36, 16), a * 0.35, stroke=6))
        c.restore()


class Barrel(It):
    """A barrel head seen end-on: vertical staves inside two iron hoops, the chime's dark rim, a bung plug."""
    z = 10

    def __init__(self, x, y, r, seed=4):
        super().__init__(-5.0, None, None, False)
        self.x, self.y, self.r, self.seed = x, y, r, seed

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.r - 500, self.y - self.r - 500, self.x + self.r + 500, self.y + self.r + 600)

    def draw(self, c, res, t):
        x, y, r = self.x, self.y, self.r
        c.drawCircle(x + 50, y + 80, r * 1.12, paint((0, 0, 0), 0.55, blur=r * 0.08))
        # outer stave ends (the barrel's belly seen past the head) and two hoops
        c.drawCircle(x, y, r * 1.12, paint(mix(OAK_BARREL, (40, 24, 10), 0.35)))
        for k, rr in ((0, 1.115), (1, 1.055)):
            c.drawCircle(x, y, r * rr, paint(IRON, 1.0, stroke=r * 0.045))
            c.drawCircle(x - r * 0.01, y - r * 0.012, r * rr, paint((150, 140, 130), 0.25, stroke=r * 0.01))
        # the head itself
        head = skia.Rect.MakeLTRB(x - r, y - r, x + r, y + r)
        c.save()
        pth = skia.Path()
        pth.addCircle(x, y, r)
        c.clipPath(pth, doAntiAlias=True)
        draw_oak(c, res, head, OAK_BARREL, 7, self.seed, vertical=True, nails=False, edge=False)
        c.drawCircle(x, y, r, lin(x, y - r, x, y + r, [(255, 236, 200, 40), (0, 0, 0, 0), (0, 0, 0, 90)]))
        c.restore()
        c.drawCircle(x, y, r, paint((36, 20, 8), 0.8, stroke=r * 0.035))
        c.drawCircle(x, y, r * 0.985, paint((255, 230, 190), 0.12, stroke=r * 0.01))


def brand_color(u):
    """Colour of branded type u seconds after the iron touched: ember -> dark red -> char."""
    if u < 0.05:
        return mix((255, 214, 140), EMBER, u / 0.05)
    if u < 0.22:
        return mix(EMBER, (150, 36, 12), (u - 0.05) / 0.17)
    if u < 0.55:
        return mix((150, 36, 12), CHAR, (u - 0.22) / 0.33)
    return CHAR


class Brand(It):
    """Type fire-branded into oak: on t_on it flashes ember, cools to char in 0.55 s, a wisp of smoke rises."""
    z = 30

    def __init__(self, text, x, y, size, font="head", t_on=0.0, align="center", track=0.0, rot=0.0, cx=None,
                 cy=None, t_out=None, glow=None, pulses=()):
        super().__init__(min(t_on, 0.0) if t_on <= 0 else t_on - 0.01, t_out, None, t_on > 0.2)
        self.text, self.x, self.y, self.size, self.font, self.t_on = text, x, y, size, font, t_on
        self.align, self.track, self.rot = align, track, rot
        self.cx, self.cy = (cx if cx is not None else x), (cy if cy is not None else y)
        self.glow = glow                  # optional warm rim light behind (the lit shelf etc.)
        self.pulses = tuple(pulses)       # times the type glows ember-warm again for a moment
        self.w = mw(text, size, font, track)

    def box(self):
        return text_box(self.text, self.x, self.y, self.size, self.font, self.align, self.track)

    def bounds(self, res):
        x0, y0, x1, y1 = self.box()
        return skia.Rect.MakeLTRB(x0 - 600, y0 - 1400, x1 + 600, y1 + 500)

    def cues(self):
        return [("brand", self.t_on, 0.6, {"size": self.size, "n": len(self.text)})] if self.t_on > 0.2 else []

    def text_rows(self, t):
        if t < self.t_on + 0.05 or self.fade(t) < 0.5:
            return []
        x0, y0, x1, y1 = self.box()
        return [(self.text, _corners(self.cx, self.cy, self.rot, x0 - self.cx, y0 - self.cy, x1 - self.cx, y1 - self.cy))]

    def draw(self, c, res, t):
        u = t - self.t_on
        if u < 0:
            return
        a = self.fade(t)
        if a <= 0.01:
            return
        s = self.size
        c.save()
        c.translate(self.cx, self.cy)
        c.rotate(self.rot)
        c.translate(-self.cx, -self.cy)
        x0, y0, x1, y1 = self.box()
        # the singed halo in the wood, grows in the first moments
        k = min(1.0, u / 0.25)
        dtext(c, res, self.text, self.x, self.y, s, self.font, paint(SCORCH, a * 0.5 * k, blur=s * 0.06), self.track,
              self.align)
        # the burned letters, with uneven char depth
        r = skia.Rect.MakeLTRB(x0 - 40, y0 - 60, x1 + 40, y1 + 60)
        c.saveLayer(r, None)
        rgb = brand_color(u)
        dtext(c, res, self.text, self.x, self.y, s, self.font, paint(rgb, 1.0), self.track, self.align)
        if u > 0.3:
            m = skia.Paint()
            m.setBlendMode(skia.BlendMode.kSrcATop)
            m.setAlphaf(0.35 * min(1.0, (u - 0.3) / 0.3))
            m.setColorFilter(skia.ColorFilters.Blend(col((96, 56, 30)), skia.BlendMode.kModulate))
            tile_rect(c, tex(res, "char", 512), r, 900.0, m, ox=self.x * 0.37, oy=self.y * 0.21, pad=pad_px(res))
        c.restore()
        if a < 0.999:
            pass
        for tp in self.pulses:            # a warm re-glow (no sound): the camera's callback to this figure
            if tp <= t < tp + 1.2:
                g = math.sin(min(1.0, (t - tp) / 1.2) * math.pi) ** 1.5
                dtext(c, res, self.text, self.x, self.y, s, self.font, paint(EMBER, 0.42 * g * a, blur=s * 0.14),
                      self.track, self.align)
                dtext(c, res, self.text, self.x, self.y, s, self.font, paint((150, 50, 14), 0.35 * g * a), self.track,
                      self.align)
        # ember glow while hot
        if u < 0.6:
            g = (1 - u / 0.6) ** 1.6
            dtext(c, res, self.text, self.x, self.y, s, self.font, paint(EMBER, 0.55 * g, blur=s * 0.12), self.track,
                  self.align)
        # smoke: soft grey puffs drifting up and out for 1.4 s
        if u < 1.4:
            n = max(3, int(self.w / (s * 0.9)))
            for i in range(n):
                sx = x0 + (i + 0.5) / n * (x1 - x0) + jit(i, 3) * s * 0.2
                ph = u + jit(i, 7) * 0.1
                if ph <= 0:
                    continue
                rise = ph * s * 1.3
                rr = s * (0.25 + ph * 0.5)
                al = 0.16 * math.sin(min(math.pi, ph / 1.4 * math.pi)) * a
                c.drawCircle(sx + math.sin(ph * 3 + i) * s * 0.15, y0 - rise, rr, paint((214, 206, 196), al, blur=rr * 0.6))
        c.restore()


def tag_shape(w, h):
    """A cream cellar tag, hole end at the left (x = 0), clipped corners there; y centred."""
    p = skia.Path()
    cut = h * 0.28
    p.moveTo(cut, -h / 2)
    p.lineTo(w, -h / 2)
    p.lineTo(w, h / 2)
    p.lineTo(cut, h / 2)
    p.lineTo(0, h / 2 - cut)
    p.lineTo(0, -h / 2 + cut)
    p.close()
    return p


class Tag(It):
    """A cream card tag on a string: the string runs from an anchor (ax, ay) to the tag's hole; the tag swings in on
    t_in and settles. Lines of typed text, left aligned after the hole."""
    z = 40

    def __init__(self, lines, ax, ay, x, y, w, h, t_in, sizes=None, fonts=None, rgbs=None, rot=0.0, t_out=None,
                 swing=False):
        super().__init__(t_in, t_out, None, t_in > 0.2)
        self.lines, self.ax, self.ay, self.x, self.y, self.w, self.h = lines, ax, ay, x, y, w, h
        self.sizes = sizes or [h * 0.3] * len(lines)
        self.fonts = fonts or ["tag"] * len(lines)
        self.rgbs = rgbs or [TAG_INK] * len(lines)
        self.rot, self.swing = rot, swing

    def bounds(self, res):
        return skia.Rect.MakeLTRB(min(self.ax, self.x) - 400, min(self.ay, self.y - self.h) - 400,
                                  max(self.ax, self.x + self.w) + 400, max(self.ay, self.y + self.h) + 400)

    def cues(self):
        return [("tag", self.t_in, 0.35, {})] if self.t_in > 0.2 else []

    def angle(self, t):
        u = t - self.t_in
        if not self.swing or u > 2.0:
            return self.rot
        return self.rot + (-6.0 * math.exp(-u * 3.6) * math.cos(u * 11.0) if u > 0 else -6.0)

    def dropy(self, t):
        return -(1 - ease_out_cubic(ramp(t, self.t_in, 0.25))) * 45.0

    def layout(self):
        hole = self.h * 0.2
        lx = hole * 2 + self.h * 0.12
        n = len(self.lines)
        tot = sum(capy(s, f) for s, f in zip(self.sizes, self.fonts)) + (n - 1) * self.h * 0.12
        y = -tot / 2
        rows = []
        for ln, s, f, rgb in zip(self.lines, self.sizes, self.fonts, self.rgbs):
            y += capy(s, f)
            rows.append((ln, lx, y, s, f, rgb))
            y += self.h * 0.12
        return rows

    def text_rows(self, t):
        if t < self.t_in + 0.5 or self.fade(t) < 0.5:
            return []
        out = []
        for ln, lx, y, s, f, rgb in self.layout():
            w = mw(ln, s, f)
            out.append((ln, _corners(self.x, self.y, self.angle(t), lx, y - capy(s, f), lx + w, y + 0.05 * s)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * min(1.0, ramp(t, self.t_in, 0.12) * 1.0 + (1.0 if t >= self.t_in + 0.12 else 0.0))
        if a <= 0.01:
            return
        ang = self.angle(t)
        hole = self.h * 0.2
        dy = self.dropy(t)
        # the string (drawn to where the hole is now)
        rr = math.radians(ang)
        hx = self.x + math.cos(rr) * hole * 1.3
        hy = self.y + dy + math.sin(rr) * hole * 1.3
        sag = 40.0
        pth = skia.Path()
        pth.moveTo(self.ax, self.ay)
        pth.quadTo((self.ax + hx) / 2, (self.ay + hy) / 2 + sag, hx, hy)
        c.drawPath(pth, paint((0, 0, 0), a * 0.3, stroke=16, blur=8))
        c.drawPath(pth, paint((206, 190, 160), a, stroke=11))
        c.save()
        c.translate(self.x, self.y + dy)
        c.rotate(ang)
        shp = tag_shape(self.w, self.h)
        sh = skia.Path(shp)
        sh.offset(26, 40)
        c.drawPath(sh, paint((0, 0, 0), a * 0.45, blur=28))
        c.saveLayer(skia.Rect.MakeLTRB(-10, -self.h / 2 - 10, self.w + 10, self.h / 2 + 10), None)
        c.drawPath(shp, paint(TAG, 1.0))
        m = skia.Paint()
        m.setBlendMode(skia.BlendMode.kSrcATop)
        m.setColorFilter(skia.ColorFilters.Blend(col((255, 255, 255)), skia.BlendMode.kModulate))
        m.setAlphaf(0.5)
        tile_rect(c, tex(res, "paper", 512), skia.Rect.MakeLTRB(-10, -self.h / 2 - 10, self.w + 10, self.h / 2 + 10),
                  1400.0, m, pad=pad_px(res))
        c.restore()
        c.save()
        c.clipPath(shp, doAntiAlias=True)
        c.drawRect(skia.Rect.MakeLTRB(0, -self.h / 2, self.w, self.h / 2),
                   lin(0, -self.h / 2, 0, self.h / 2, [(255, 250, 240, 30), (0, 0, 0, 0), (60, 40, 20, 40)]))
        c.restore()
        # reinforced hole
        c.drawCircle(hole * 1.3, 0, hole * 0.95, paint((214, 196, 150), a))
        c.drawCircle(hole * 1.3, 0, hole * 0.5, paint((30, 24, 20), a))
        for ln, lx, y, s, f, rgb in self.layout():
            dtext(c, res, ln, lx, y, s, f, paint(rgb, a * 0.94))
        c.restore()
        if a < 1:
            pass


class Rack(It):
    """The oak wine rack: a frame, 25 shelves x 11 cubbies (dark holes), the wide left stile with a brass plate per
    shelf. Plates light up (warm) in the windows given by hi = {k: (t0, t1)}."""
    z = 12

    def __init__(self, hi=None):
        super().__init__(-5.0, None, None, False)
        self.hi = hi or {}

    def bounds(self, res):
        return skia.Rect.MakeLTRB(STILE[0] - 300, RACK_TOP - 300, RX1 + 450, RACK_BOT + 450)

    def plate_rect(self, k):
        y = row_y(k)
        return skia.Rect.MakeLTRB(STILE[0] + 60, y - 92, STILE[1] - 60, y + 92)

    def text_rows(self, t):
        out = []
        for k in range(F.K_MIN, F.K_MAX + 1):
            r = self.plate_rect(k)
            s = self.plate_size(k)
            w = mw(F.shelf_label(k), s, "lab")
            cx, y = r.centerX(), r.centerY() + capy(s, "lab") / 2
            out.append((F.shelf_label(k), [(cx - w / 2, y - capy(s, "lab")), (cx + w / 2, y - capy(s, "lab")),
                                           (cx - w / 2, y), (cx + w / 2, y)]))
        return out

    def plate_size(self, k):
        return min(106.0, fit(F.shelf_label(k), (STILE[1] - STILE[0] - 120) - 70, "lab"))

    def draw(self, c, res, t):
        v = res.view
        outer = skia.Rect.MakeLTRB(STILE[0], RACK_TOP, RX1 + 120, RACK_BOT)
        soft_shadow(c, res, outer, 0.7, dx=50, dy=70)
        draw_oak(c, res, outer, OAK_RACK, 1, 9, vertical=True, nails=False, edge=True)
        # the cubbies: dark holes with a lighter lower lip (the shelf board's front edge)
        k0 = max(F.K_MIN, int(math.floor((Y0 - v.bottom()) / PY)) - 1)
        k1 = min(F.K_MAX, int(math.ceil((Y0 - v.top()) / PY)) + 1)
        for k in range(k0, k1 + 1):
            y = row_y(k)
            for i in range(NC):
                x = cub_x(i)
                r = skia.Rect.MakeLTRB(x - PX / 2 + 20, y - PY / 2 + 18, x + PX / 2 - 20, y + PY / 2 - 30)
                c.drawRect(r, paint((14, 10, 7), 1.0))
                c.drawRect(r, lin(0, r.top(), 0, r.bottom(), [(0, 0, 0, 120), (30, 20, 12, 0), (40, 28, 18, 60)]))
            # the shelf board's front edge under this row
            sb = skia.Rect.MakeLTRB(RX0, y + PY / 2 - 30, RX1, y + PY / 2 + 18)
            c.drawRect(sb, paint(mix(OAK_RACK, (255, 230, 190), 0.12), 1.0))
            c.drawRect(skia.Rect.MakeLTRB(RX0, sb.top(), RX1, sb.top() + 8), paint((255, 236, 200), 0.22))
            # the brass plate on the stile
            pr = self.plate_rect(k)
            h = 0.0
            if k in self.hi:
                t0, t1 = self.hi[k]
                h = ramp(t, t0, 0.3) * (1 - (ramp(t, t1, 0.5) if t1 is not None else 0.0))
            c.drawRoundRect(pr.makeOffset(10, 16), 18, 18, paint((0, 0, 0), 0.5, blur=12))
            c.drawRoundRect(pr, 18, 18, lin(0, pr.top(), 0, pr.bottom(), [mix(BRASS_HI, (255, 240, 200), h * 0.5),
                                                                          mix(BRASS, (250, 200, 110), h * 0.6),
                                                                          mix(BRASS, (120, 90, 40), 0.35)]))
            c.drawRoundRect(pr.makeInset(10, 10), 12, 12, paint((90, 64, 24), 0.55, stroke=5))
            for sx in (pr.left() + 30, pr.right() - 30):
                c.drawCircle(sx, pr.centerY(), 11, paint((110, 80, 30), 1.0))
            s = self.plate_size(k)
            dtext(c, res, F.shelf_label(k), pr.centerX(), pr.centerY() + capy(s, "lab") / 2, s, "lab",
                  paint(BRASS_INK, 0.95), 0.0, "center")
            if h > 0.01:
                c.drawRoundRect(pr.makeOutset(30, 30), 40, 40, paint(WARM, 0.35 * h, blur=60))
        # vertical dividers between cubbies (darker oak) and the right post
        for i in range(NC + 1):
            x = RX0 + i * PX
            c.drawRect(skia.Rect.MakeLTRB(x - 20, RACK_TOP + 100, x + 20, RACK_BOT - 100), paint(mix(OAK_RACK, (0, 0, 0), 0.15)))
            c.drawRect(skia.Rect.MakeLTRB(x - 20, RACK_TOP + 100, x - 12, RACK_BOT - 100), paint((255, 230, 190), 0.14))


class Bottles(It):
    """The 98 bottles, one per year, lying neck-out in their cubbies. Each slides in on its own fill time; capsule
    red wax (a loss), gold foil (above 20%) or tin (in between), the year stamped on it. glints = [(years, t0, gap)]:
    a light sweep runs over those capsules (staggered by gap) and they keep a soft glow for the window."""
    z = 20

    def __init__(self, fill, glints):
        super().__init__(min(fill.values()) - 0.02, None, None, True)
        self.fill = fill                    # year -> time it arrives
        self.glints = glints
        self.pos = {}
        for k, ys in F.SHELVES.items():
            for i, y in enumerate(ys):
                self.pos[y] = (cub_x(i), row_y(k) - 8)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(RX0 - 200, RACK_TOP, RX1 + 200, RACK_BOT)

    def cues(self):
        return [("clink", t, 0.22, {"year": y}) for y, t in sorted(self.fill.items(), key=lambda kv: kv[1])]

    def text_rows(self, t):
        out = []
        cr = 136.0 * 0.78
        s = cr * 0.66
        for y, (x, yy) in self.pos.items():
            if t >= self.fill[y] + 0.2:
                w = mw(str(y), s, "lab", 0.02)
                h = capy(s, "lab")
                out.append((str(y), [(x - w / 2, yy - h / 2), (x + w / 2, yy - h / 2), (x - w / 2, yy + h / 2),
                                     (x + w / 2, yy + h / 2)]))
        return out

    def capsule(self, y):
        r = F.RETURNS[y]
        if r < 0:
            return WAX, WAX_INK, (210, 70, 60)
        if r > 20:
            return FOIL, FOIL_INK, (255, 214, 120)
        return TIN, TIN_INK, (255, 236, 200)

    def glow_of(self, y, t):
        g, sweep = 0.0, None
        for ys, t0, gap, t1 in self.glints:
            if y in ys:
                tj = t0 + ys.index(y) * gap
                if t >= tj:
                    g = max(g, ramp(t, tj, 0.15) * (1 - (ramp(t, t1, 0.6) if t1 is not None else 0.0)))
                    if t < tj + 0.45:
                        sweep = (t - tj) / 0.45
        return g, sweep

    def draw(self, c, res, t):
        v = res.view
        for y, (x, yy) in self.pos.items():
            tf_ = self.fill[y]
            if t < tf_:
                continue
            if not skia.Rect.Intersects(v, skia.Rect.MakeLTRB(x - 300, yy - 300, x + 300, yy + 300)):
                continue
            u = ramp(t, tf_, 0.2)
            sc = 0.62 + 0.38 * ease_out_cubic(u) + 0.04 * math.sin(min(1.0, u) * math.pi)
            a = min(1.0, u * 2.5)
            R = 136.0 * sc
            c.save()
            c.translate(x, yy)
            # the bottle's shoulder in the dark cubby: green glass, a curved highlight, a dark ring
            c.drawCircle(10, 18, R * 1.02, paint((0, 0, 0), 0.6 * a, blur=R * 0.12))
            c.drawCircle(0, 0, R, rad(-R * 0.25, -R * 0.3, R * 1.3, [(54, 96, 66), GLASS, (6, 16, 10)], [0.0, 0.55, 1.0]))
            arc = skia.Path()
            arc.addArc(skia.Rect.MakeLTRB(-R * 0.82, -R * 0.82, R * 0.82, R * 0.82), 200, 70)
            c.drawPath(arc, paint((220, 246, 226), 0.5 * a, stroke=R * 0.07, blur=R * 0.03))
            c.drawCircle(0, 0, R * 0.98, paint((0, 0, 0), 0.5 * a, stroke=R * 0.05))
            # the neck ring and the capsule
            cr = R * 0.78
            base, ink, hi = self.capsule(y)
            g, sweep = self.glow_of(y, t)
            if g > 0.01:
                c.drawCircle(0, 0, cr * 1.5, paint(hi, 0.5 * g * a, blur=cr * 0.5))
            c.drawCircle(0, 0, cr * 1.05, paint((10, 20, 12), a))
            c.drawCircle(0, 0, cr, rad(-cr * 0.3, -cr * 0.35, cr * 1.5, [mix(base, (255, 255, 255), 0.35), base,
                                                                           mix(base, (0, 0, 0), 0.45)], [0.0, 0.5, 1.0]))
            c.drawCircle(0, 0, cr * 0.92, paint(mix(base, (0, 0, 0), 0.3), 0.5 * a, stroke=cr * 0.04))
            if g > 0.01:
                c.drawCircle(0, 0, cr, paint(hi, 0.22 * g * a))
            s = cr * 0.66
            yr = str(y)
            ty = capy(s, "lab") / 2
            dtext(c, res, yr, 1.5, ty + 3, s, "lab", paint((0, 0, 0) if base != WAX else (60, 0, 0), 0.35 * a), 0.02, "center")
            dtext(c, res, yr, 0, ty, s, "lab", paint(ink, 0.95 * a), 0.02, "center")
            if sweep is not None and 0 <= sweep <= 1:
                c.save()
                pth = skia.Path()
                pth.addCircle(0, 0, cr)
                c.clipPath(pth, doAntiAlias=True)
                sx = -cr * 1.4 + sweep * cr * 2.8
                c.drawRect(skia.Rect.MakeLTRB(sx - cr * 0.35, -cr, sx + cr * 0.35, cr),
                           lin(sx - cr * 0.35, 0, sx + cr * 0.35, 0, [(255, 255, 255, 0), (255, 255, 255, 170),
                                                                     (255, 255, 255, 0)]))
                c.restore()
            c.restore()


class Plaque(It):
    """A brass plaque (boundary label or pointer) left of the rack, with an optional brass rail across the rack at
    y_rail. kind 'arrow' draws a pointer tip on the right."""
    z = 35

    def __init__(self, lines, x, y, w, h, t_in=-5.0, sizes=None, rail=None, arrow=False, t_out=None, glow_t=None):
        super().__init__(t_in, t_out, None, t_in > 0.2)
        self.lines, self.x, self.y, self.w, self.h = lines, x, y, w, h
        self.sizes = sizes or [h * 0.5]
        self.rail, self.arrow, self.glow_t = rail, arrow, glow_t

    def bounds(self, res):
        x1 = RX1 + 300 if self.rail is not None else self.x + self.w / 2 + 500
        return skia.Rect.MakeLTRB(self.x - self.w / 2 - 300, self.y - self.h / 2 - 300, x1, self.y + self.h / 2 + 300)

    def cues(self):
        return [("plate", self.t_in, 0.4, {})] if self.t_in > 0.2 else []

    def rows(self):
        n = len(self.lines)
        gap = self.h * 0.1
        tot = sum(capy(s, "head") for s in self.sizes) + gap * (n - 1)
        y = self.y - tot / 2
        out = []
        for ln, s in zip(self.lines, self.sizes):
            y += capy(s, "head")
            out.append((ln, s, y))
            y += gap
        return out

    def text_rows(self, t):
        if t < self.t_in + 0.2 or self.fade(t) < 0.5:
            return []
        out = []
        for ln, s, y in self.rows():
            w = mw(ln, s, "head")
            cx = self.x - (self.h * 0.25 if self.arrow else 0)
            out.append((ln, [(cx - w / 2, y - capy(s, "head")), (cx + w / 2, y - capy(s, "head")), (cx - w / 2, y),
                             (cx + w / 2, y)]))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.25)
        if a <= 0.01:
            return
        x0, x1 = self.x - self.w / 2, self.x + self.w / 2
        y0, y1 = self.y - self.h / 2, self.y + self.h / 2
        if self.rail is not None:                      # a brass rail across the rack's face at a shelf boundary
            yr = self.rail
            c.drawRect(skia.Rect.MakeLTRB(x1 - 20, yr - 14 + 18, RX1 + 100, yr + 14 + 22), paint((0, 0, 0), 0.4 * a, blur=10))
            c.drawRect(skia.Rect.MakeLTRB(x1 - 20, yr - 14, RX1 + 100, yr + 14),
                       lin(0, yr - 14, 0, yr + 14, [BRASS_HI, BRASS, (110, 80, 34)]))
        pth = skia.Path()
        if self.arrow:
            tip = self.h * 0.5
            pth.moveTo(x0, y0)
            pth.lineTo(x1 - tip, y0)
            pth.lineTo(x1, self.y)
            pth.lineTo(x1 - tip, y1)
            pth.lineTo(x0, y1)
            pth.close()
        else:
            pth.addRoundRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), 24, 24)
        sh = skia.Path(pth)
        sh.offset(16, 26)
        c.drawPath(sh, paint((0, 0, 0), 0.5 * a, blur=16))
        p = lin(0, y0, 0, y1, [BRASS_HI, BRASS, mix(BRASS, (100, 70, 30), 0.4)])
        p.setAlphaf(a)
        c.drawPath(pth, p)
        c.drawPath(pth, paint((90, 64, 24), 0.55 * a, stroke=6))
        if self.glow_t is not None and t >= self.glow_t:
            g = ramp(t, self.glow_t, 0.3)
            c.drawPath(pth, paint(WARM, 0.3 * g * a, blur=50))
        cx = self.x - (self.h * 0.25 if self.arrow else 0)
        for ln, s, y in self.rows():
            dtext(c, res, ln, cx, y, s, "head", paint(BRASS_INK, 0.95 * a), 0.0, "center")


class Candle(Item):
    """A church candle in a pool of its own light: wax, a flickering flame."""
    z = 45

    def __init__(self, x, y, h=420.0, w=150.0, seed=1):
        super().__init__(-5.0, None, None, False)
        self.x, self.y, self.h, self.w, self.seed = x, y, h, w, seed

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 700, self.y - self.h - 900, self.x + 700, self.y + 300)

    def flick(self, t):
        s = self.seed
        return 0.86 + 0.08 * math.sin(t * 7.1 + s) + 0.05 * math.sin(t * 13.3 + 2 * s) + 0.03 * math.sin(t * 23.0 + s)

    def draw(self, c, res, t):
        x, y, h, w = self.x, self.y, self.h, self.w
        f = self.flick(t)
        c.drawOval(skia.Rect.MakeLTRB(x - w * 1.0, y - 30, x + w * 1.2, y + 40), paint((0, 0, 0), 0.5, blur=20))
        body = skia.Rect.MakeLTRB(x - w / 2, y - h, x + w / 2, y)
        c.drawRect(body, lin(x - w / 2, 0, x + w / 2, 0, [(200, 184, 150), (246, 236, 212), (170, 150, 118)]))
        c.drawRect(skia.Rect.MakeLTRB(x - w / 2, y - h, x + w / 2, y - h + 60),
                   lin(0, y - h, 0, y - h + 60, [(255, 236, 190, 200), (255, 236, 190, 0)]))
        drip = skia.Path()
        drip.addRoundRect(skia.Rect.MakeLTRB(x + w * 0.18, y - h, x + w * 0.34, y - h + 150), 20, 20)
        c.drawPath(drip, paint((236, 224, 196), 0.9))
        # wick and flame
        fx, fy = x + math.sin(t * 3.1 + self.seed) * 6, y - h - 30
        c.drawLine(x, y - h, x + 3, y - h - 40, paint((30, 20, 14), 1.0, stroke=10))
        c.drawCircle(fx, fy - 60, 260 * f, paint((255, 170, 70), 0.22, blur=120))
        fl = skia.Path()
        fh_ = 170 * f
        fl.moveTo(fx, fy - fh_)
        fl.cubicTo(fx + 42, fy - fh_ * 0.5, fx + 36, fy + 8, fx, fy + 12)
        fl.cubicTo(fx - 36, fy + 8, fx - 42, fy - fh_ * 0.5, fx, fy - fh_)
        c.drawPath(fl, paint((255, 190, 80), 0.9, blur=6))
        inner = skia.Path(fl)
        m = skia.Matrix()
        m.setScale(0.55, 0.6, fx, fy)
        inner.transform(m)
        c.drawPath(inner, paint((255, 246, 214), 0.95, blur=3))
        c.drawCircle(fx, fy + 4, 14, paint((90, 120, 255), 0.5, blur=6))


class Light(Item):
    """The cellar at night: everything multiplied down to a cool dark, a warm pool over each cluster (flickering a
    little with the candles)."""
    z = 50

    def __init__(self, pools, ambient=(64, 66, 80)):
        super().__init__(-5.0, None, None, False)
        self.pools, self.ambient = pools, ambient

    def draw(self, c, res, t):
        v = res.view
        mp = skia.Paint()
        mp.setBlendMode(skia.BlendMode.kMultiply)
        c.saveLayer(v, mp)
        c.drawRect(v, paint(self.ambient, 1.0))
        for j, (x, y, rx, ry, k) in enumerate(self.pools):
            if not skia.Rect.Intersects(v, skia.Rect.MakeLTRB(x - rx, y - ry, x + rx, y + ry)):
                continue
            k = k * (0.96 + 0.03 * math.sin(t * 5.3 + j * 1.7) + 0.015 * math.sin(t * 11.1 + j))
            m = skia.Matrix()
            m.setScaleTranslate(rx, ry, x, y)
            g = skia.GradientShader.MakeRadial(skia.Point(0, 0), 1.0,
                                               [col((255, 232, 196), int(255 * k)), col((250, 220, 184), int(230 * k)),
                                                col((196, 170, 150), int(110 * k)), col((150, 150, 170), 0)],
                                               [0.0, 0.5, 0.8, 1.0], skia.TileMode.kClamp, 0, m)
            p = skia.Paint(AntiAlias=True)
            p.setShader(g)
            p.setBlendMode(skia.BlendMode.kLighten)
            c.drawRect(skia.Rect.MakeLTRB(x - rx, y - ry, x + rx, y + ry), p)
        c.restore()


class Spot(Item):
    """The spotlight, drawn UNDER the caption band and the fixed lines (the engine's own is drawn over everything):
    keys (t, x, y, radius, strength); everything past 0.68 x 2.4 x radius dims towards the look's dim colour."""
    z = 90

    def __init__(self, keys, dim=DIM):
        super().__init__(-5.0, None, None, False)
        self.keys, self.dim, self._sp = keys, dim, None

    def at(self, t):
        if self._sp is None:
            k = sorted(self.keys)
            self._sp = [Spline([(a[0], a[i]) for a in k]) for i in (1, 2, 3, 4)]
        return tuple(sp(t) for sp in self._sp)

    def draw(self, c, res, t):
        fx, fy, fr, fs = self.at(t)
        if fs <= 0.005:
            return
        dr, dg, db = self.dim
        g = skia.GradientShader.MakeRadial(skia.Point(fx, fy), max(10, fr * 2.4),
                                           [skia.Color(0, 0, 0, 0), skia.Color(0, 0, 0, 0),
                                            skia.Color(dr, dg, db, int(255 * max(0.0, min(1.0, fs)))),
                                            skia.Color(dr, dg, db, int(255 * min(0.92, fs + 0.25)))], [0.0, 0.3, 0.68, 1.0])
        p = skia.Paint()
        p.setShader(g)
        c.drawRect(res.view, p)


class Band(Item):
    """Bottom: from y down, the wall in deep shade (opaque: nothing behind the captions). Top: a faint shade."""
    z = 95

    def __init__(self, y, top, soft=0.022, solid=False):
        super().__init__(-5.0, None, None, False)
        self.y, self.top, self.soft, self.solid = y, top, soft, solid

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, Hh = size.width(), size.height()
        m = c.getTotalMatrix()
        c.save()
        c.resetMatrix()
        if self.top:
            y0, y1 = math.ceil(Hh * (self.y + self.soft / 2)), math.floor(Hh * (self.y - self.soft / 2))
            r = skia.Rect.MakeLTRB(0, 0, W, y0)
        else:
            y0, y1 = math.floor(Hh * (self.y - self.soft / 2)), math.ceil(Hh * (self.y + self.soft / 2))
            r = skia.Rect.MakeLTRB(0, y0, W, Hh)
        c.saveLayer(r, None)
        if not self.top or self.solid:
            c.drawRect(r, paint(BG, 1.0))
            c.save()
            c.clipRect(r)
            c.setMatrix(m)
            v = res.view
            tile_rect(c, tex(res, "wall", BOARD.WALL_TEX), v, BOARD.WALL_TILE, None, ox=-700.0, oy=-300.0, pad=pad_px(res))
            c.restore()
            mp = paint((34, 32, 34), 1.0)
            mp.setBlendMode(skia.BlendMode.kMultiply)
            c.drawRect(r, mp)
            c.drawRect(r, lin(0, y0, 0, Hh, [(0, 0, 0, 30), (0, 0, 0, 80), (0, 0, 0, 130)], [0.0, 0.4, 1.0]))
        else:
            c.drawRect(r, lin(0, 0, 0, y0, [(0, 0, 0, 90), (0, 0, 0, 0)]))
        mk = lin(0, y0, 0, y1, [(0, 0, 0, 0), (0, 0, 0, 255)])
        mk.setBlendMode(skia.BlendMode.kDstIn)
        mk.setAntiAlias(False)
        c.drawRect(skia.Rect.MakeLTRB(0, min(y0, y1) - 2, W, max(y0, y1)), mk)
        c.restore()
        c.restore()


class Disclaimer(Item):
    """The fixed lines just under the scene, all film long, in light type on the shaded wall."""
    z = 97

    def __init__(self, lines, frac_y=0.684, size_frac=0.0150, gap=0.0215):
        super().__init__(-5.0, None, None, False)
        self.lines, self.fy, self.fs, self.gap = lines, frac_y, size_frac, gap

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, Hh = size.width(), size.height()
        c.save()
        c.resetMatrix()
        fs = min([Hh * self.fs] + [fit(s, 0.76 * W, "labs", 0.02) for s in self.lines])
        for i, s in enumerate(self.lines):
            x, y = 0.466 * W, Hh * (self.fy + i * self.gap)
            dtext(c, res, s, x, y, fs, "labs", paint((0, 0, 0), 0.6, blur=fs * 0.2), 0.02, "center")
            dtext(c, res, s, x, y, fs, "labs", paint((238, 232, 220), 0.96), 0.02, "center")
        c.restore()


# ------------------------------------------------------------------ the film
def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    BOARD.make()
    look = dict(board="charcoal.png", bg=BG, grade=(1.03, 1.0, 0.96), grain=0.018, glow=0.18, vignette=0.36,
                curve=0.12, dim=DIM)
    film = Film(dur, fps=30, look=look)
    kit.use_look("night")
    film.fade_in, film.fade_out = 0.0, 0.0                       # the last frame IS the first frame
    film.room_tone = []
    add = film.add
    film._frames = []
    spot_keys = []

    SNAP_F = 0.078                                              # the top band is clear from 7.8% down

    def snap(cy, z):
        """Shift cy so that a shelf boundary of the rack sits where the top band clears: the row above lies under the
        solid band, the first row shows whole (no half-faded ghost of a row at the top edge)."""
        y_line = cy - 0.5 * FH / z + SNAP_F * FH / z
        if not (RACK_TOP + 100 < y_line < RACK_BOT - 100):
            return cy
        kb = round((Y0 - PY / 2 - y_line) / PY)
        if kb in (2, -3):                                         # the 20% / 0% plaques sit on those boundaries
            kb -= 1
        b = Y0 - PY / 2 - kb * PY                                 # top edge of row kb
        return cy + (b - y_line)

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.18, zmax=1.7, radius=None, snap_=False):
        zw, zh = (RIGHT_F - LEFT_F) * FW / (x1 - x0), (BOT_F - TOP_F) * FH / (y1 - y0)
        z = min(zmax, zw, zh) * k
        film._frames.append((round(t, 2), round(zw, 3), round(zh, 3)))
        cx = (x0 + x1) / 2 + (0.5 - (LEFT_F + RIGHT_F) / 2) * FW / z
        cy = (y0 + y1) / 2 + (0.5 - (TOP_F + BOT_F) / 2) * FH / z
        if snap_:
            cy = snap(cy, z)
        film.cam(t, cx, cy, z, rot)
        lx, ly = light or ((x0 + x1) / 2, (y0 + y1) / 2)
        spot_keys.append((t, lx, ly, radius or 0.9 * FH / z, strength))
        return z

    def edges(t, xl, xr, y_hero, at=0.36, rot=0.0, light=None, radius=None, strength=0.18, snap_=True):
        """A camera key whose LEFT and RIGHT frame edges fall exactly on xl / xr (in gaps between things)."""
        z = FW / (xr - xl)
        cx, cy = (xl + xr) / 2, y_hero + (0.5 - at) * FH / z
        if snap_:
            cy = snap(cy, z)
        film.cam(t, cx, cy, z, rot)
        lx, ly = light or (cx, y_hero)
        spot_keys.append((t, lx, ly, radius or 0.9 * FH / z, strength))
        return z

    add(Wall())

    # ------------------------------------------------------------ word times
    w1 = dict(what=W(1, "What"), avg=W(1, "average?"), hear=W(1, "hear:"), ten=W(1, "ten"), year=W(1, "year."))
    w2 = dict(nyu=W(2, "NYU"), five=W(2, "five"), data=W(2, "data,"), nin=W(2, "nineteen"), twf=W(2, "twenty twenty-five"),
              agrees=W(2, "agrees:"))
    w3 = dict(div=W(3, "dividends,"), inf=W(3, "inflation,"), comp=W(3, "compounded"), ten=W(3, "ten"), year=W(3, "year."))
    w4 = dict(look=W(4, "look"), year=W(4, "year"), by=W(4, "by"))
    w5 = dict(four=W(5, "four"), nin=W(5, "ninety-eight"), ended=W(5, "ended"), eight=W(5, "eight "),
              twelve=W(5, "twelve"))
    w6 = [W(6, "Nineteen sixty-eight"), W(6, "nineteen ninety-three"), W(6, "two thousand"), W(6, "twenty sixteen")]
    w7 = dict(tw=W(7, "Twenty-six"), lost=W(7, "lost"), money=W(7, "money."))
    w8 = dict(th=W(8, "Thirty-six"), gained=W(8, "gained"), twenty=W(8, "twenty"))
    w9 = dict(avg=W(9, "average"), real=W(9, "real,"), years=W(9, "years"), wild=W(9, "wild:"))
    w10 = dict(up=W(10, "up"), f1=W(10, "forty-three"), y28=W(10, "twenty-eight"), down=W(10, "down"),
               f2=W(10, "forty-three", 1), y31=W(10, "thirty-one."))
    w11 = dict(avg=W(11, "average"), dec=W(11, "decades,"), not_=W(11, "not"), next=W(11, "next"))
    w12 = dict(know=W(12, "know"), range=W(12, "range"), behind=W(12, "behind"), avg=W(12, "average."))

    t_A = dur - 0.62                                             # the glide home lands on frame 0

    # ============================================================ A  THE HOOK (frame 0; line 1) - left column, top
    yA0 = 0.0
    nA = len(film.items)
    pl_w = CW + 100
    q_s = min(560.0, fit(F.A_Q[0], pl_w - 360, "head"), fit(F.A_Q[1], pl_w - 360, "head"))
    k_s = 190.0
    yk = yA0 + 170 + capy(k_s, "head")
    yq1 = yk + 150 + capy(q_s, "head")
    yq2 = yq1 + 130 + capy(q_s, "head")
    plA = add(Oak(XL - pl_w / 2, yA0, XL + pl_w / 2, yq2 + 190, OAK_PLANK, 3, rot=-0.4, seed=2, hang=yA0 - 900))
    A_rot = plA.rot
    A_c = (XL, (yA0 + yq2 + 190) / 2)
    bA_items = []
    bA_items.append(add(Brand(F.A_KICK, XL, yk, k_s, "head", -2.0, track=0.06, rot=A_rot, cx=A_c[0], cy=A_c[1])))
    add(Brand(F.A_Q[0], XL, yq1, q_s, "head", -2.0, rot=A_rot, cx=A_c[0], cy=A_c[1]))
    add(Brand(F.A_Q[1], XL, yq2, q_s, "head", -2.0, rot=A_rot, cx=A_c[0], cy=A_c[1]))
    # the barrel head under the sign: 10% A YEAR
    bR = 1060.0
    byc = yq2 + 190 + 260 + bR
    add(Barrel(XL - 150, byc, bR))
    n_s = min(880.0, fit(F.A_NUM, bR * 1.62, "brand"))
    y_num = byc + capy(n_s, "brand") * 0.42
    numA = add(Brand(F.A_NUM, XL - 150, y_num, n_s, "brand", -2.0))
    u_s = 230.0
    add(Brand(F.A_UNIT, XL - 150, y_num + 120 + capy(u_s, "head"), u_s, "head", -2.0, track=0.08))
    # the tag on the barrel's tap: which average (typed)
    tg_w, tg_h = 1500.0, 470.0
    tapx, tapy = XL - 150 + bR * 0.80, byc + bR * 0.55
    A_note = F.A_NOTE.split(F.DOT)
    assert A_note == ["COMPOUNDED", "DIVIDENDS INCLUDED", "BEFORE INFLATION"]
    tagA = add(Tag(A_note, tapx, tapy, XL + 80, byc + bR + 230, tg_w,
                   tg_h, -1.0, sizes=[96, 96, 96], rot=4.0, swing=False))
    add(Candle(XL - 150 - bR * 0.86, byc + bR * 1.02, h=380, w=140, seed=1))
    yA_end = byc + bR + 230 + tg_h / 2 + 40
    A_txt = [it for it in film.items[nA:] if isinstance(it, Brand)]
    bA = (x0L - 60, yA0 - 60, x1L + 60, yA_end)
    add(Candle(XL + pl_w / 2 + 150, yA0 + 420, h=300, w=120, seed=5))

    # ============================================================ B  THE SOURCE, WHICH AVERAGE (lines 2, 3) - left
    yB0 = yA_end + 1400
    nB1 = len(film.items)
    B1h = 2050.0
    crB1 = add(Oak(x0L - 40, yB0, x1L + 40, yB0 + B1h, OAK_CRATE, 4, rot=0.35, seed=6, crate=True))
    cB1 = (XL, yB0 + B1h / 2)
    who_s = 440.0
    y_who = yB0 + 230 + capy(who_s, "head")
    add(Brand(F.B_WHO, XL, y_who, who_s, "head", w2["nyu"] - 0.05, rot=crB1.rot, cx=cB1[0], cy=cB1[1]))
    add(Tag([F.B_WHO_TAG], XL - CW / 2 + 60, y_who + 90, XL - CW / 2 + 180, y_who + 330, CW - 240, 230,
            w2["nyu"] + 0.35, sizes=[min(92.0, fit(F.B_WHO_TAG, CW - 240 - 200, "tag"))], rot=0.0))
    sp_s = 470.0
    y_sp = y_who + 330 + 230 + 160 + capy(sp_s, "brand")
    gap_sp = 120.0
    w_sp, w_yr = mw(F.B_SP, sp_s, "brand"), mw(F.B_YEARS, sp_s * 0.78, "brand")
    tot = w_sp + gap_sp + w_yr
    if tot > CW - 300:
        sp_s *= (CW - 300) / tot
        w_sp, w_yr = mw(F.B_SP, sp_s, "brand"), mw(F.B_YEARS, sp_s * 0.78, "brand")
        tot = w_sp + gap_sp + w_yr
    xs0 = XL - tot / 2
    add(Brand(F.B_SP, xs0, y_sp, sp_s, "brand", w2["five"] - 0.05, align="left", rot=crB1.rot, cx=cB1[0], cy=cB1[1]))
    add(Brand(F.B_YEARS, xs0 + w_sp + gap_sp, y_sp, sp_s * 0.78, "brand", w2["nin"] - 0.03, align="left", rot=crB1.rot,
              cx=cB1[0], cy=cB1[1]))
    sp_tag = F.B_SP_TAG.rsplit(F.DOT, 1)
    assert sp_tag == ["S&P 500" + F.DOT + "BEFORE 1957 ITS 90-STOCK FORERUNNER", "DIVIDENDS INCLUDED"]
    t_sp_tag = max(w2["twf"] + 0.1, w2["nin"] + 0.4)
    sz_tag = min(90.0, fit(sp_tag[0], CW - 240 - 200, "tag"))
    add(Tag(sp_tag, XL - CW / 2 + 60, y_sp + 80, XL - CW / 2 + 180, y_sp + 360, CW - 240, 330, t_sp_tag,
            sizes=[sz_tag, sz_tag], rot=0.0))
    yB1_end = yB0 + B1h
    bB1 = (x0L - 80, yB0 - 80, x1L + 80, yB1_end + 80)

    nB2 = len(film.items)
    yB2 = yB1_end + 900
    B2h = 2760.0
    crB2 = add(Oak(x0L - 40, yB2, x1L + 40, yB2 + B2h, OAK_CRATE, 5, rot=-0.3, seed=8, crate=True))
    cB2 = (XL, yB2 + B2h / 2)
    d_s = min(260.0, fit(F.B_DIV, CW - 320, "head"), fit(F.B_INF, CW - 320, "head"))
    y_d1 = yB2 + 210 + capy(d_s, "head")
    y_d = y_d1 + 120 + capy(d_s, "head")
    add(Brand(F.B_DIV, XL, y_d1, d_s, "head", w3["div"] - 0.05, rot=crB2.rot, cx=cB2[0], cy=cB2[1]))
    add(Brand(F.B_INF, XL, y_d, d_s, "head", w3["inf"] - 0.05, rot=crB2.rot, cx=cB2[0], cy=cB2[1]))
    c_s = 330.0
    y_c = y_d + 200 + capy(c_s, "head")
    add(Brand(F.B_COMP, XL, y_c, c_s, "head", w3["comp"] - 0.05, track=0.08, rot=crB2.rot, cx=cB2[0], cy=cB2[1]))
    g_s = 820.0
    gu_s = 300.0
    w_g, w_gu = mw(F.B_GEO, g_s, "brand"), mw(F.B_GEO_UNIT, gu_s, "head")
    y_g = y_c + 170 + capy(g_s, "brand")
    xg0 = XL - (w_g + 80 + w_gu) / 2
    add(Brand(F.B_GEO, xg0, y_g, g_s, "brand", w3["ten"] - 0.05, align="left", rot=crB2.rot, cx=cB2[0], cy=cB2[1]))
    add(Brand(F.B_GEO_UNIT, xg0 + w_g + 80, y_g, gu_s, "head", w3["ten"] + 0.15, align="left", rot=crB2.rot, cx=cB2[0],
              cy=cB2[1]))
    ar_s = min(82.0, fit(F.B_ARITH[1], CW - 240 - 200, "tag"))
    add(Tag(F.B_ARITH, XL - CW / 2 + 60, y_g + 140, XL - CW / 2 + 180, y_g + 390, CW - 240, 300, w3["year"] - 0.1,
            sizes=[ar_s, ar_s]))
    yB2_end = yB2 + B2h
    bB2 = (x0L - 80, yB2 - 80, x1L + 80, yB2_end + 80)
    nB3 = len(film.items)
    B1_txt = [it for it in film.items[nB1:nB2] if isinstance(it, (Brand, Tag))]
    B2_txt = [it for it in film.items[nB2:nB3] if isinstance(it, (Brand, Tag))]
    add(Candle(x1L + 240, yB2 + 700, h=330, w=130, seed=3))

    # ============================================================ C  THE RACK (lines 4-10, 12) - right
    t_fill0 = L(4) + 0.15
    fill_span = max(1.6, min(2.6, (L(5) + 0.35) - t_fill0))
    fill = {y: t_fill0 + i * fill_span / (F.N_YEARS - 1) for i, y in enumerate(F.YEARS)}
    t_band = w5["four"] - 0.1
    t_loss = w7["tw"] - 0.1
    t_big = w8["th"] - 0.1
    t_calm = L(9) + 0.1
    glints = [(F.BAND_YEARS, t_band, 0.07, t_calm + 2.5),
              (F.LOSS_YEARS, t_loss, 0.025, L(8)),
              (F.BIG_YEARS, t_big, 0.02, L(9) + 0.2)]
    for j, y in enumerate(F.BAND_YEARS):                          # each of the four lights again on its year
        glints.append(([y], w6[j] - 0.05, 0.0, L(7)))
    rack = add(Rack(hi={0: (t_band, None), -3: (t_loss, L(8)), -4: (t_loss, L(8)), 3: (t_big, L(9) + 0.2)}))
    bottles = add(Bottles(fill, glints))
    # header plank over the rack: ONE BOTTLE = ONE YEAR
    hx0, hx1 = STILE[0] - 40, RX1 + 160
    hy1 = RACK_TOP - 160
    h_s = min(400.0, fit(F.C_HEAD, 3000.0, "head"))
    ht_s = min(84.0, fit(F.C_HEAD_TAG, hx1 - hx0 - 600, "tag"))
    hy0 = hy1 - (150 + capy(h_s, "head") + 200)
    add(Oak(hx0, hy0, hx1, hy1, OAK_PLANK, 2, rot=0.2, seed=11, hang=hy0 - 700))
    hcx, hcy = (hx0 + hx1) / 2, (hy0 + hy1) / 2
    head_txt = [add(Brand(F.C_HEAD, hcx, hy0 + 150 + capy(h_s, "head"), h_s, "head", L(4) - 0.05, track=0.04, rot=0.2,
                          cx=hcx, cy=hcy))]
    head_txt.append(add(Tag([F.C_HEAD_TAG], hx0 + 200, hy1 - 20, hx0 + 300, hy1 + 150, (hx1 - hx0) - 560, 190, L(4) + 0.4,
            sizes=[ht_s], rot=0.0)))

    # boundary plaques left of the rack: +20% and 0% (with brass rails across), the AVERAGE pointer (line 9)
    y_b20 = row_y(3) + PY / 2
    y_b0 = row_y(-2) + PY / 2
    add(Plaque(["+20%"], LAB_X, y_b20, 620, 240, L(4) + 0.2, sizes=[170], rail=y_b20, glow_t=t_big))
    add(Plaque(["0%"], LAB_X, y_b0, 620, 240, L(4) + 0.2, sizes=[170], rail=y_b0, glow_t=t_loss))

    # line 5: 4 OF 98 on a slat over the empty cubbies of the 8-12% shelf (cubbies 4..10)
    sx0, sx1 = RX0 + 4 * PX + 14, RX1 - 14
    syc = row_y(0)
    add(Oak(sx0, syc - PY / 2 + 22, sx1, syc + PY / 2 - 10, OAK_PLANK, 1, seed=12, t_in=t_band, z=24))
    b4_s = min(235.0, fit(F.C_BAND, sx1 - sx0 - 300, "brand"))
    b4 = add(Brand(F.C_BAND, (sx0 + sx1) / 2, syc + capy(b4_s, "brand") / 2 + 6, b4_s, "brand", w5["four"] + 0.02))

    # line 7: 26 over empty cubbies of the low shelves (rows -13..-6, cubbies 3..10); line 8: 36 (rows 6..11, 4..10)
    def sign(i0, k_top, k_bot, big, sub, t_on, t_off, seed):
        x0, x1 = RX0 + i0 * PX + 14, RX1 - 14
        y0, y1 = row_y(k_top) - PY / 2 + 14, row_y(k_bot) + PY / 2 - 14
        add(Oak(x0, y0, x1, y1, OAK_PLANK, max(2, int((y1 - y0) // 420)), rot=0.0, seed=seed, t_in=t_on - 0.2,
                t_out=t_off, z=24))
        cx_ = (x0 + x1) / 2
        bs = min((y1 - y0) * 0.5, fit(big, (x1 - x0) * 0.62, "brand"))
        ss = min(230.0, fit(sub, (x1 - x0) - 260, "head"))
        tot_h = capy(bs, "brand") + 170 + capy(ss, "head")
        yb = (y0 + y1) / 2 - tot_h / 2 + capy(bs, "brand")
        add(Brand(big, cx_, yb, bs, "brand", t_on, t_out=t_off))
        add(Brand(sub, cx_, yb + 170 + capy(ss, "head"), ss, "head", t_on + 0.35, t_out=t_off))
        return (x0, y0, x1, y1)
    t_signs_off = L(9) - 0.05
    s26 = sign(3, -6, -13, F.C_LOSS, F.C_LOSS_SUB, w7["tw"] - 0.02, t_signs_off, 13)
    s36 = sign(4, 11, 6, F.C_BIG, F.C_BIG_SUB, w8["th"] - 0.02, t_signs_off, 14)

    # line 10: the wild years' tags (cream cards on strings from the capsule), line 12: 1954
    def wild_tag(year, k, t_on, lines_, rgb2, on_top):
        """The tag hangs in the empty cubbies right of the shelf's last bottle. on_top: centred on the shelf's top board
        (the string runs along the board, over the other bottles' shoulders, never across a year)."""
        i_cap = F.SHELVES[k].index(year)
        n_row = len(F.SHELVES[k])
        cx_, cy_ = cub_x(i_cap), row_y(k)
        x = RX0 + max(n_row, len(F.SHELVES.get(k + 1, [])) if on_top else n_row) * PX + 50
        tw_, th_ = RX1 - x - 50, 300.0
        s1 = min(200.0, fit(lines_[0] + "  " + lines_[1], tw_ - 300, "tag"))
        if on_top:
            yt = cy_ - PY / 2 + 6
            return add(Tag([lines_[0] + "  " + lines_[1]], cx_ + 50, cy_ - 8 - 112, x, yt, tw_, th_, t_on,
                           sizes=[s1], rgbs=[rgb2], rot=0.0))
        return add(Tag([lines_[0] + "  " + lines_[1]], cx_ + 100, cy_ - 8, x, cy_ - 4, tw_, th_, t_on,
                       sizes=[s1], rgbs=[rgb2], rot=0.0))
    tag28 = wild_tag(1928, 8, w10["f1"] - 0.08, F.C_WILD[1928], (120, 70, 0), True)
    tag31 = wild_tag(1931, F.K_MIN, w10["f2"] - 0.08, F.C_WILD[1931], (150, 20, 20), False)
    assert F.SHELVES[8].index(1928) == 0 and F.SHELVES[F.K_MIN] == [1931]

    # ============================================================ D  THE LESSON (lines 11, 12) - left, bottom
    yD0 = yB2_end + 700
    Dh = 2700.0
    plD = add(Oak(x0L - 40, yD0, x1L + 40, yD0 + Dh, OAK_PLANK, 4, rot=0.3, seed=15, hang=yD0 - 500))
    cD = (XL, yD0 + Dh / 2)
    l1_s = min(360.0, fit(F.D_LESSON[0], CW - 300, "head"))
    y_l1 = yD0 + 230 + capy(l1_s, "head")
    add(Brand(F.D_LESSON[0], XL, y_l1, l1_s, "head", w11["avg"] - 0.05, rot=plD.rot, cx=cD[0], cy=cD[1]))
    l2_s = min(620.0, fit(F.D_LESSON[1], CW - 400, "brand"))
    y_l2 = y_l1 + 150 + capy(l2_s, "brand")
    add(Brand(F.D_LESSON[1], XL, y_l2, l2_s, "brand", w11["dec"] - 0.05, rot=plD.rot, cx=cD[0], cy=cD[1]))
    l3_s = min(220.0, fit(F.D_LESSON_SUB, CW - 300, "head"))
    y_l3 = y_l2 + 150 + capy(l3_s, "head")
    add(Brand(F.D_LESSON_SUB, XL, y_l3, l3_s, "head", w11["not_"] - 0.05, rot=plD.rot, cx=cD[0], cy=cD[1]))
    r1_s = min(230.0, fit(F.D_RANGE, CW - 300, "head"))
    y_r1 = y_l3 + 260 + capy(r1_s, "head")
    add(Brand(F.D_RANGE, XL, y_r1, r1_s, "head", w12["range"] - 0.05, rot=plD.rot, cx=cD[0], cy=cD[1]))
    r2_s = min(400.0, fit(F.C_RANGE[1], CW - 300, "brand"))
    y_r2 = y_r1 + 140 + capy(r2_s, "brand")
    add(Brand(F.C_RANGE[1], XL, y_r2, r2_s, "brand", w12["behind"] - 0.05, rot=plD.rot, cx=cD[0], cy=cD[1]))
    rn_s = min(84.0, fit(F.C_RANGE_NOTE, CW - 240 - 200, "tag"))
    add(Tag([F.C_RANGE_NOTE], XL - CW / 2 + 60, y_r2 + 70, XL - CW / 2 + 180, y_r2 + 250, CW - 240, 200,
            w12["avg"] - 0.2, sizes=[rn_s]))
    add(Candle(x0L - 250, yD0 + 900, h=340, w=130, seed=7))
    bD = (x0L - 80, yD0 - 80, x1L + 80, yD0 + Dh + 80)

    # ============================================================ the light
    pools = []
    for (x0, y0, x1, y1) in [bA, bB1, bB2, bD]:
        pools.append(((x0 + x1) / 2 - 150, (y0 + y1) / 2 - 0.05 * (y1 - y0), (x1 - x0) * 0.62 + 900,
                      (y1 - y0) * 0.62 + 1100, 0.95))
    for yy in np.linspace(RACK_TOP + 600, RACK_BOT - 600, 5):
        pools.append(((STILE[0] + RX1) / 2 - 300, yy, 3800.0, 2600.0, 0.9))
    add(Light(pools))
    add(Candle(RX1 + 300, hy1 - 20, h=300, w=120, seed=9))

    # ============================================================ camera
    fr = frame
    bRack = (LAB_X - 480, hy0 - 260, RX1 + 200, RACK_BOT + 60)
    bBand = (STILE[0] - 60, row_y(1) - PY / 2 - 40, RX1 + 60, row_y(-1) + PY / 2 + 40)
    bBand4 = (STILE[0] - 60, row_y(0) - PY / 2 - 330, RX0 + 4 * PX + 80, row_y(0) + PY / 2 + 330)
    bLoss = (LAB_X - 360, y_b0 - 200, RX1 + 60, RACK_BOT + 20)
    bBig = (LAB_X - 360, RACK_TOP - 40, RX1 + 60, y_b20 + 200)
    b28 = (STILE[0] - 60, row_y(10) - PY / 2 - 60, RX1 + 60, row_y(6) + PY / 2 + 60)
    b31 = (STILE[0] - 60, row_y(-9) - PY / 2 - 60, RX1 + 60, RACK_BOT + 40)

    fr(0.0, *bA)
    fr(w1["ten"] - 0.2, *bA, k=1.02, rot=0.05)
    fr(E(1) + 0.02, *bA, k=1.035, rot=0.1)
    fr(L(2) + 0.35, *bB1, rot=-0.15)
    fr(w2["nin"] + 0.2, *bB1, k=1.015, rot=-0.1)
    fr(E(2), *bB1, k=1.03, rot=0.0)
    fr(L(3) + 0.3, *bB2, rot=0.1)
    fr(w3["ten"] + 0.2, *bB2, k=1.02, rot=0.1)
    fr(E(3) + 0.1, *bB2, k=1.03, rot=0.05)
    fr(L(4) + 0.5, *bRack, rot=-0.1)
    fr(t_fill0 + fill_span + 0.1, *bRack, k=1.02, rot=-0.05)
    lb = (cub_x(3), row_y(0))
    edges(w5["four"] + 0.15, LAB_X - 580.0, RX1 + 150, row_y(0), at=0.40, rot=0.05, light=lb, radius=2100, strength=0.42)
    edges(E(5) - 0.1, LAB_X - 580.0, RX1 + 150, row_y(0), at=0.405, rot=0.03, light=lb, radius=2100, strength=0.42)
    l4 = (cub_x(1.3), row_y(0))
    xl6, xr6 = -445.0, RX0 + 7 * PX                             # frame edges in the gaps: plaques | stile, cubby 6 | 7
    edges(L(6) + 0.25, xl6, xr6, row_y(0), rot=-0.05, light=l4, radius=1100, strength=0.7)
    edges(E(6), xl6, xr6, row_y(0), rot=0.03, light=l4, radius=1100, strength=0.7)
    ll = (cub_x(4), row_y(-8))
    fr(w7["tw"] + 0.3, *bLoss, rot=0.1, light=ll, radius=2500, strength=0.42, snap_=True)
    fr(E(7) + 0.05, *bLoss, k=1.02, rot=0.1, light=ll, radius=2500, strength=0.42, snap_=True)
    lg = (cub_x(4), row_y(6))
    fr(w8["th"] + 0.3, *bBig, rot=-0.1, light=lg, radius=2500, strength=0.42)
    fr(E(8) + 0.1, *bBig, k=1.02, rot=-0.1, light=lg, radius=2500, strength=0.42)
    fr(L(9) + 0.45, *bA, rot=0.05)                              # "the average is real": back to the 10% barrel
    fr(w9["wild"] - 0.15, *bA, k=1.02, rot=0.05)
    l28 = (cub_x(4), row_y(8))
    xlw, xrw = LAB_X - 580.0, RX1 + 150                           # the plaques inside, the crates outside
    edges(w10["f1"] + 0.35, xlw, xrw, row_y(8), at=0.44, rot=-0.05, light=l28, radius=1900, strength=0.45)
    edges(w10["down"] - 0.05, xlw, xrw, row_y(8), at=0.45, rot=-0.03, light=l28, radius=1900, strength=0.45)
    l31 = (cub_x(4), row_y(-12))
    edges(w10["f2"] + 0.35, xlw, xrw, row_y(-12), at=0.40, rot=0.08, light=l31, radius=1900, strength=0.45)
    edges(E(10) + 0.1, xlw, xrw, row_y(-12), at=0.41, rot=0.1, light=l31, radius=1900, strength=0.45)
    fr(L(11) + 0.4, *bD, rot=-0.1)
    fr(E(11), *bD, k=1.02, rot=-0.1)
    t_glide = max(E(12) - 0.05, w12["avg"] + 0.3)
    fr(t_glide, *bD, k=1.035, rot=-0.05)
    fr(t_A, *bA)
    # old clusters' type leaves while the camera works elsewhere (nothing readable cut at the frame's edge)
    tagA.away = (L(2) + 0.15, L(9) - 0.25)
    for it in A_txt:                                             # the rack's wide views would show A at their edge
        it.away = (L(4) + 0.3, L(9) - 0.25)
    numA.pulses = (w1["ten"] - 0.1, w9["real"] - 0.3)
    b4.away = (L(6) + 0.0, E(6) + 0.15)                          # the close-up's right edge would cut it
    for it in head_txt:                                          # L5 / L6 frames put the header under the top band
        it.away = (w5["four"] - 0.35, E(6) + 0.3)
    for it in B1_txt:
        it.away = (L(3) + 0.15, t_glide)
    for it in B2_txt:
        it.away = (L(4) + 0.25, t_glide)

    def wob(t):
        hx = 7 * math.sin(t * 0.83 + 1.3) + 4 * math.sin(t * 1.71 + 0.2) + 2.5 * math.sin(t * 3.3)
        hy = 6 * math.sin(t * 0.67 + 2.1) + 3.5 * math.sin(t * 1.93 + 1.1) + 2 * math.sin(t * 2.9 + 0.5)
        hr = 0.12 * math.sin(t * 0.51 + 0.4) + 0.05 * math.sin(t * 1.37)
        return hx, hy, hr
    k0 = [k for k in film.cam_keys if k[0] == 0.0][0]
    w0 = wob(0.0)
    n0 = int(math.ceil((dur - 0.5) * 30))
    hold = [m / 30 for m in range(n0, int(math.floor(dur * 30)) + 1)] + [dur]
    assert t_glide < t_A < hold[0] - 0.05, ("no room for the loop", t_glide, t_A, hold[0])
    for th_ in hold:
        w1_ = wob(th_)
        film.cam_keys.append((th_, k0[1] + (w0[0] - w1_[0]) / k0[3], k0[2] + (w0[1] - w1_[1]) / k0[3], k0[3],
                              k0[4] + w0[2] - w1_[2]))
    f0 = [x for x in spot_keys if x[0] == 0.0][0]
    spot_keys.append((dur - 0.5,) + tuple(f0[1:]))
    spot_keys.append((dur,) + tuple(f0[1:]))
    add(Spot(spot_keys))
    film._cam = None
    for th_ in hold:
        c0_, c1_ = film.camera(0.0), film.camera(th_)
        assert max(abs(a - b) for a, b in zip(c0_, c1_)) < 1e-3, (th_, c0_, c1_)

    add(Band(0.652, False, soft=0.03))
    add(Band(0.072, True, soft=0.012, solid=True))
    add(Disclaimer([F.SOURCES_TXT, F.DISCLAIMER_TXT]))

    # ============================================================ sound (make_score.py reads film._sound)
    auto = [x for x in film.all_cues() if x["type"] == "whoosh" and x["gain"] >= 0.3]
    film.auto_whoosh = False
    starts = [L(i) for i in sorted(doc.seg)]
    ends = [E(i) for i in sorted(doc.seg)]
    for x in auto:
        t_w, g_w = max(0.0, x["t"] - 0.08), round(min(0.3, 0.5 * x["gain"]), 2)
        if any(s - 0.1 <= t_w <= e for s, e in zip(starts, ends)):
            g_w = min(g_w, 0.14)
        film.cue("whoosh", t_w, g_w)
    cues = film.all_cues()
    film.auto_cues = False
    film.sfx = []
    brands, tags, clinks, hangs, plates = [], [], [], [], []
    for x in cues:
        if x["type"] in ("whoosh", "boom", "riser", "impact"):
            film.sfx.append(dict(x, gain=round(x["gain"], 3)))
        elif x["type"] == "brand":
            brands.append((x["t"], x.get("size", 300), x.get("n", 6)))
        elif x["type"] == "tag":
            tags.append(x["t"])
        elif x["type"] == "clink":
            clinks.append(x["t"])
        elif x["type"] == "hang":
            hangs.append(x["t"])
        elif x["type"] == "plate":
            plates.append(x["t"])
    film._sound = dict(brands=brands, tags=tags, clinks=clinks, hangs=hangs, plates=plates, t_A=t_A, glide=t_glide,
                       glints=[(t_band, 4, 0.07), (t_loss, F.N_LOSS, 0.025), (t_big, F.N_BIG, 0.02)] +
                              [(w6[j] - 0.05, 1, 0.0) for j in range(4)],
                       lesson=L(11), sections=(L(2), L(4), L(7), L(9), L(11)), wild=(w10["f1"], w10["f2"]),
                       subs=(w3["ten"], w5["four"], w7["tw"], w8["th"], w10["f1"], w10["f2"], w12["behind"]))
    film._hits = dict(t0=0.0, **{f"l{i}": E(i) - 0.05 for i in range(1, 13)}, fill=t_fill0 + fill_span + 0.2,
                      glide=t_glide, loop=t_A, end=dur - 0.03)
    film._boxes = dict(A=bA, B1=bB1, B2=bB2, rack=bRack, band=bBand, band4=bBand4, loss=bLoss, big=bBig, y28=b28,
                       y31=b31, D=bD)
    film._timing_report = T.report()
    return film
