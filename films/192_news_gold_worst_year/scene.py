"""192 NEWS: GOLD'S WORST YEAR SINCE 2013 (-17% in 2026).  Vertical Short (1080x1920) on this film's own world,
THE ASSAY BENCH AT DAWN: a refinery assay lab's black soapstone bench seen from straight above in the first light.
Rosy dawn light falls through a steel-framed window in soft panes; the muffle furnace glows orange at the head of the
bench. On the stone: fire-clay crucibles, bone-ash cupels, steel tongs, a steel rule, gold bars, cream assay slips,
two real photographs laid down like prints. Type is CUT INTO THE SOAPSTONE and filled: cream lime for words, gold leaf
for the question and gold's figures, oxide red for the drop, verdigris green for savers. Every figure comes from
facts.py and lands whole on its word (before it: a dashed scribe box; never a rolling number). No logo, no seal.

  TRUE SCALE  one ounce of gold as one bar on a steel rule from $0 (ticks every $1,000): its length is the 31 Dec
              2025 close ($4,318); on "three thousand" a saw cut leaves 82.8% of it ($3,577, 31 Dec 2026 close) and
              the lost 17% stays as a red dashed ghost.
  Layout (world px, x right, y down; clusters 3400 wide):
      left  XL = -2350:  A hook (0) 1, 12 | B the bar to scale (6000) 2 | C safe haven photo (12000) 3 | D rates (18000) 4, 5
      right XR = +2350:  I minutes (0) 11 | H both ways (6000) 10 | G cheaper (12000) 9 | F dollar (18000) 8 | E 0% vs 5% (24000) 6, 7
Camera: A (frame 0) -> down the left column B, C, D -> across to E -> up the right column F, G, H, I -> left to A; the
last 0.5 s hold the frame-0 key frame by frame (handheld wobble cancelled), so the last frame is the first.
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
BG = (6, 7, 8)
DIM = (3, 4, 5)
SHADOW = (2, 3, 3)
LIME = (240, 234, 220)
LIME_T = (255, 252, 244)
MUTE = (176, 178, 170)
MUTE_T = (204, 206, 198)
GOLD_T, GOLD_M, GOLD_B = (255, 238, 170), (238, 194, 86), (184, 132, 46)
RED = (226, 92, 62)
RED_T = (255, 150, 118)
GREEN = (112, 206, 150)
GREEN_T = (176, 236, 196)
INK = (34, 30, 26)
INK_M = (120, 114, 104)
INK_R = (170, 44, 30)
HILITE = (255, 214, 90)
PAPER = (240, 234, 220)
STEEL = (176, 182, 188)
CLAY = (158, 110, 84)

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.088, 0.630
LEFT_F, RIGHT_F = 0.068, 0.862
XL, XR = -2350.0, 2350.0
R0, R1, R2, R3, R4 = 0.0, 6000.0, 12000.0, 18000.0, 24000.0
HW = 1700.0                                          # half a cluster's width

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


def pad_px(res):
    return 2.5 / max(1e-6, res.screen_scale)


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
    v = math.sin(seed * 12.9898 + k * 78.233) * 43758.5453
    return 2 * (v - math.floor(v)) - 1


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


def modulate(c, res, name, full, rect, tw_, a=1.0, ox=0.0, oy=0.0):
    m = skia.Paint()
    m.setBlendMode(skia.BlendMode.kModulate)
    m.setAlphaf(a)
    tile_rect(c, tex(res, name, full), rect, tw_, m, ox=ox, oy=oy, pad=pad_px(res))


def rrect(x0, y0, x1, y1, r):
    return skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y1), r, r)


# ------------------------------------------------------------------ items with away windows
class It(Item):
    """away = [(t_leave, t_back), ...]: hidden from t_leave (a 0.3 s fade) until t_back (0.35 s fade back in; None =
    for good). (-10, t) = hidden until t."""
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


# ------------------------------------------------------------------ the bench
SLAB_XS = (-4700.0, 0.0, 4700.0)                      # seams between the slabs (vertical), and every SLAB_H down


class Ground(Item):
    """Black soapstone slabs (tiled), their seams, a worn sheen."""
    z = -100

    def __init__(self):
        super().__init__(-5.0, None, None, False)

    def draw(self, c, res, t):
        v = res.view
        c.drawRect(v, paint(BG, 1.0))
        tile_rect(c, tex(res, "soapstone", 1536), v, BOARD.SOAP_TILE, None, ox=-211.0, oy=-97.0, pad=pad_px(res))
        sp = paint((8, 9, 9), 0.9, stroke=22)
        hp = paint((96, 104, 100), 0.35, stroke=8)
        for x in SLAB_XS:
            if v.left() - 50 < x < v.right() + 50:
                c.drawLine(x, v.top(), x, v.bottom(), sp)
                c.drawLine(x + 16, v.top(), x + 16, v.bottom(), hp)
        y = math.floor((v.top() + 1800) / BOARD.SLAB_H) * BOARD.SLAB_H - 1800
        while y < v.bottom() + 50:
            c.drawLine(v.left(), y, v.right(), y, sp)
            c.drawLine(v.left(), y + 16, v.right(), y + 16, hp)
            y += BOARD.SLAB_H


class Dawn(Item):
    """The light, multiplied over the bench and everything on it (under the inlaid type): a cool dim base, lifted by
    rosy dawn panes from the window (left) and the furnace's orange glow at the head of the bench."""
    z = 50

    def __init__(self, panes, glows, base=(150, 156, 170)):
        super().__init__(-5.0, None, None, False)
        self.panes, self.glows, self.base = panes, glows, base

    def draw(self, c, res, t):
        v = res.view
        lp_ = skia.Paint()
        lp_.setBlendMode(skia.BlendMode.kMultiply)
        c.saveLayer(v, lp_)
        c.drawRect(v, paint(self.base))
        for (x, y, w, h, sk, rgb, a) in self.panes:          # a soft parallelogram of window light
            if x + w + abs(sk) + 800 < v.left() or x - 800 > v.right() or y + h + 800 < v.top() or y - 800 > v.bottom():
                continue
            c.save()
            c.translate(x, y)
            c.skew(sk, 0.0)
            p = paint(mix(self.base, rgb, a), 1.0, blur=min(w, h) * 0.18)
            p.setBlendMode(skia.BlendMode.kLighten)
            c.drawRect(skia.Rect.MakeLTRB(0, 0, w, h), p)
            c.restore()
        for (x, y, rx, ry, rgb) in self.glows:
            r_ = max(rx, ry) * 1.4
            if x + r_ < v.left() or x - r_ > v.right() or y + r_ < v.top() or y - r_ > v.bottom():
                continue
            c.save()
            c.translate(x, y)
            c.scale(rx / ry, 1.0)
            p = rad(0, 0, ry * 1.3, [rgb, mix(rgb, self.base, 0.5), self.base + (0,)], [0.0, 0.55, 1.0])
            p.setBlendMode(skia.BlendMode.kLighten)
            c.drawRect(skia.Rect.MakeLTRB(-ry * 1.35, -ry * 1.35, ry * 1.35, ry * 1.35), p)
            c.restore()
        c.restore()
        for (x, y, w, h, sk, rgb, a) in self.panes:          # dust catching the light: a faint rosy haze
            if x + w + abs(sk) * h + 800 < v.left() or x - abs(sk) * h - 800 > v.right() or y + h + 800 < v.top() \
                    or y - 800 > v.bottom():
                continue
            c.save()
            c.translate(x, y)
            c.skew(sk, 0.0)
            p = paint(rgb, 0.045 * a, blur=min(w, h) * 0.2)
            p.setBlendMode(skia.BlendMode.kScreen)
            c.drawRect(skia.Rect.MakeLTRB(0, 0, w, h), p)
            c.restore()


class Furnace(Item):
    """The muffle furnace's open mouth at the head of the bench: firebrick jambs, the glowing muffle, heat shimmer."""
    z = 52

    def __init__(self, x, y, w, h):
        super().__init__(-5.0, None, None, False)
        self.x, self.y, self.w, self.h = x, y, w, h

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w, self.y - self.h * 2, self.x + self.w, self.y + self.h * 3)

    def draw(self, c, res, t):
        x, y, w, h = self.x, self.y, self.w, self.h
        r = skia.Rect.MakeLTRB(x - w / 2, y - h, x + w / 2, y)
        c.drawRect(r.makeOutset(260, 200), paint((54, 30, 22), 1.0))
        c.drawRect(r.makeOutset(260, 200), paint((0, 0, 0), 0.35, stroke=30))
        k = 0
        yy = r.top() - 200
        while yy < r.bottom() + 200:                       # firebrick courses
            c.drawLine(r.left() - 260, yy, r.right() + 260, yy, paint((30, 16, 12), 0.8, stroke=14))
            yy += 110
            k += 1
        flick = 0.92 + 0.05 * math.sin(t * 7.1) + 0.03 * math.sin(t * 17.3 + 1.0)
        c.drawRect(r, lin(0, r.top(), 0, r.bottom(), [(255, 120, 40), (255, 190, 90), (255, 236, 170)]))
        g = rad(x, y, w * 0.9, [(255, 170, 80, int(150 * flick)), (255, 120, 50, int(60 * flick)), (255, 100, 40, 0)],
                [0.0, 0.45, 1.0])
        g.setBlendMode(skia.BlendMode.kScreen)
        c.drawRect(skia.Rect.MakeLTRB(x - w, y - h, x + w, y + w * 0.9), g)


# ------------------------------------------------------------------ decor on the bench (static)
def crucible(c, res, x, y, r, a=1.0, fill=0.0, glow=0.0):
    """A fire-clay crucible from above: a thick rim, the inner cone darker toward the bottom. fill 0..1: a pool of
    molten metal inside, glow: its light."""
    round_shadow(c, res, x + r * 0.18, y + r * 0.28, r * 1.35, r * 1.35, 0.8 * a)
    c.drawCircle(x, y, r, rad(x - r * 0.35, y - r * 0.4, r * 1.8, [(196, 150, 120), CLAY, (104, 66, 48)]))
    c.save()
    c.clipPath(skia.Path().addCircle(x, y, r))
    m = skia.Paint()
    m.setBlendMode(skia.BlendMode.kMultiply)
    m.setAlphaf(0.85 * a)
    tile_rect(c, tex(res, "clay", 512), skia.Rect.MakeLTRB(x - r, y - r, x + r, y + r), BOARD.CLAY_W, m,
              ox=x * 0.31, oy=y * 0.17, pad=pad_px(res))
    c.restore()
    ri = r * 0.74
    c.drawCircle(x, y, ri, rad(x + ri * 0.25, y + ri * 0.3, ri * 1.2, [(44, 24, 16), (96, 54, 34), (150, 90, 60)],
                               [0.0, 0.7, 1.0]))
    c.drawCircle(x, y, ri, paint((60, 32, 20), 0.6 * a, stroke=r * 0.05))
    if fill > 0.001:
        rf = ri * (0.35 + 0.55 * fill)
        c.drawCircle(x, y, rf, rad(x - rf * 0.3, y - rf * 0.3, rf * 1.4, [(255, 246, 200), (255, 196, 90), (214, 120, 40)]))
        if glow > 0:
            g = rad(x, y, r * 2.2, [(255, 190, 90, int(120 * glow)), (255, 140, 60, 0)])
            g.setBlendMode(skia.BlendMode.kScreen)
            c.drawCircle(x, y, r * 2.2, g)


def cupel(c, res, x, y, r, a=1.0):
    """A bone-ash cupel from above: a chalky white square-ish cup with a shallow round dish, a bead in some."""
    round_shadow(c, res, x + r * 0.2, y + r * 0.3, r * 1.3, r * 1.3, 0.7 * a)
    c.drawCircle(x, y, r, rad(x - r * 0.4, y - r * 0.4, r * 2.2, [(214, 212, 204), (160, 158, 150)]))
    c.drawCircle(x, y, r * 0.64, rad(x + r * 0.2, y + r * 0.25, r * 0.8, [(120, 118, 112), (190, 188, 180)]))


def tongs(c, x0, y0, x1, y1, w=60, a=1.0):
    """Steel crucible tongs lying on the bench: two long arms and a bowed jaw."""
    dx, dy = x1 - x0, y1 - y0
    L = math.hypot(dx, dy)
    nx, ny = -dy / L, dx / L
    for s in (-1, 1):
        p = skia.Path()
        p.moveTo(x0, y0)
        p.quadTo((x0 + x1) / 2 + nx * s * w * 3.0, (y0 + y1) / 2 + ny * s * w * 3.0, x1 + nx * s * w * 1.2,
                 y1 + ny * s * w * 1.2)
        c.drawPath(p, paint(SHADOW, 0.6 * a, stroke=w, blur=w * 0.6))
        c.save()
        c.translate(-w * 0.4, -w * 0.6)
        c.drawPath(p, paint((150, 156, 162), a, stroke=w))
        c.drawPath(p, paint((210, 216, 222), 0.6 * a, stroke=w * 0.3))
        c.restore()


class Decor(Item):
    """Crucibles, cupels, tongs and spare bars around the clusters (z 20: under the light, over the stone)."""
    z = 20

    def __init__(self, things):
        super().__init__(-5.0, None, None, False)
        self.things = things

    def draw(self, c, res, t):
        v = res.view
        for th in self.things:
            kind, x, y = th[0], th[1], th[2]
            if not (v.left() - 1500 < x < v.right() + 1500 and v.top() - 1500 < y < v.bottom() + 1500):
                continue
            if kind == "crucible":
                crucible(c, res, x, y, th[3])
            elif kind == "cupels":
                n, r = th[3], th[4]
                for k in range(n):
                    cupel(c, res, x + k * r * 2.5, y, r)
            elif kind == "tongs":
                tongs(c, x, y, th[3], th[4], th[5])
            elif kind == "bar":
                draw_bar(c, res, x, y, th[3], th[4], 1.0)


# ------------------------------------------------------------------ inlaid type
KIND = {"lime": (LIME, LIME_T), "mute": (MUTE, MUTE_T), "gold": (GOLD_M, GOLD_T), "red": (RED, RED_T),
        "green": (GREEN, GREEN_T)}


def _text_rect(text, size, font, x, y, track, align):
    w = mw(text, size, font, track)
    x0 = x - w / 2 if align == "center" else x - w if align == "right" else x
    return skia.Rect.MakeLTRB(x0 - size * 0.3, y - size * 1.05, x0 + w + size * 0.3, y + size * 0.35), x0, w


def draw_type(c, res, text, x, y, size, font, kind, a, track=0.0, align="left", rgb=None):
    """One line of type in its material. Inlay (cut into the soapstone, filled): a dark seat, the shadowed upper
    wall, the lit lower lip, then the fill (lime grain). Ink: dark type on paper. Etch: dark lines on the steel."""
    if kind in KIND:
        base, top = KIND[kind]
        if rgb:
            base, top = rgb, mix(rgb, (255, 255, 255), 0.4)
        r, x0, w = _text_rect(text, size, font, x, y, track, align)
        dtext(c, res, text, x, y + size * 0.012, size, font, paint(SHADOW, 0.75 * a, blur=size * 0.05), track, align)
        dtext(c, res, text, x - size * 0.010, y - size * 0.014, size, font, paint((4, 5, 5), 0.95 * a), track, align)
        dtext(c, res, text, x + size * 0.009, y + size * 0.012, size, font, paint((150, 158, 154), 0.45 * a), track, align)
        c.saveLayer(r, None)
        ch = cap(font) * size
        if kind == "gold":
            p = lin(0, y - ch, 0, y, [GOLD_T, GOLD_M, GOLD_B, (226, 180, 86)], [0.0, 0.45, 0.82, 1.0])
        else:
            p = lin(0, y - ch, 0, y, [top, base, base], [0.0, 0.5, 1.0])
        p.setAlphaf(a)
        dtext(c, res, text, x, y, size, font, p, track, align)
        modulate(c, res, "lime", 512, r, BOARD.LIME_W, 1.0, ox=x * 0.37, oy=y * 0.21)
        c.restore()
    elif kind == "etch":
        dtext(c, res, text, x, y, size, font, paint((255, 255, 255), 0.35 * a), track, align)
        dtext(c, res, text, x - size * 0.02, y - size * 0.02, size, font, paint(rgb or (40, 44, 48), 0.95 * a), track, align)
    else:                                                    # ink on paper
        dtext(c, res, text, x, y, size, font, paint(rgb or {"ink": INK, "inkm": INK_M, "inkr": INK_R}[kind], 0.95 * a),
              track, align)


def placeholder(c, text, x, y, size, font, track, align, a, on_paper=False):
    w = mw(text, size, font, track)
    x0 = x - w / 2 if align == "center" else x - w if align == "right" else x
    ch = cap(font) * size
    rgb = (150, 140, 124) if on_paper else (196, 198, 190)
    gp = paint(rgb, 0.55 * a, stroke=max(9.0, size * 0.022))
    gp.setPathEffect(skia.DashPathEffect.Make([size * 0.09, size * 0.07], 0.0))
    c.drawRRect(rrect(x0 - size * 0.06, y - ch - size * 0.07, x0 + w + size * 0.06, y + size * 0.07, size * 0.05), gp)
    cy = y - ch / 2
    for k in (-1, 0, 1):
        c.drawCircle(x0 + w / 2 + k * size * 0.2, cy, size * 0.04, paint(rgb, 0.8 * a))


def draw_row(c, res, row, x, y, a, t):
    """One row. t (lands): before it nothing (or ph: a dashed scribe box where it will go); never a rolling number.
    wipe: brushed on from the left (figures whole words at a time); no wipe: lands whole, a hair large, settling,
    with a glint across it. t_off fades a row out."""
    text, size = row["text"], row["size"]
    kind = row.get("kind", "lime")
    font = row.get("font", "head")
    track = row.get("track", 0.0)
    align = row.get("align", "center")
    if row.get("max_w"):
        size = min(size, fit(text, row["max_w"], font, track))
    tl = row.get("t")
    if row.get("t_off") is not None and t >= row["t_off"] + 0.3:
        return
    r, x0, w = _text_rect(text, size, font, x, y, track, align)
    ch = cap(font) * size
    if tl is not None and t < tl:
        if row.get("ph") and (row.get("ph_t") is None or t >= row["ph_t"]):
            placeholder(c, text, x, y, size, font, track, align, a * ramp(t, row.get("ph_t") or -9, 0.2),
                        kind in ("ink", "inkm", "inkr"))
        return
    u = 1.0 if tl is None else ease_out_cubic(ramp(t, tl, 0.12))
    if row.get("t_off") is not None:
        u *= 1 - ramp(t, row["t_off"], 0.25)
    aa = a * u * row.get("alpha", 1.0)
    if aa <= 0.01:
        return
    c.save()
    wipe = row.get("wipe") and tl is not None and t < tl + row.get("wdur", 0.3)
    if wipe:
        k = ease_in_out(ramp(t, tl, row.get("wdur", 0.3)))
        if any(chh.isdigit() for chh in text):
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
    elif tl is not None and tl > 0 and t < tl + 0.2:
        k = 1.0 + 0.05 * (1 - ramp(t, tl, 0.2))
        cy_ = y - ch / 2
        cx_ = x0 + w / 2
        c.translate(cx_, cy_)
        c.scale(k, k)
        c.translate(-cx_, -cy_)
    draw_type(c, res, text, x, y, size, font, kind, aa, track, align, row.get("rgb"))
    c.restore()
    if row.get("glint") and tl is not None and tl <= t < tl + 0.6 and kind in KIND:
        uu = (t - tl) / 0.6
        xs = x0 - size + (w + 2 * size) * ease_in_out(uu)
        sp = lin(xs - size * 0.6, y - ch, xs + size * 0.6, y, [(255, 250, 230, 0), (255, 252, 240, int(200 * aa)),
                                                               (255, 250, 230, 0)])
        dtext(c, res, text, x, y, size, font, sp, track, align)


class Type(It):
    """Rows of type. (x, y) = the anchor; rows: dict(text, dy (baseline), size, kind, font, t, ph, ph_t, wipe, max_w,
    dx, align, t_off, track, glint)."""
    z = 62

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


# ------------------------------------------------------------------ gold, steel, paper
def draw_bar(c, res, x0, y0, L, h, a, face=None, shade=1.0, cut_l=False, cut_r=False):
    """A cast gold bar from straight above: the wide base, the narrower top face (bevelled sides), a soft shine."""
    if a <= 0.01:
        return
    b = h * 0.16
    soft_shadow(c, res, skia.Rect.MakeLTRB(x0, y0, x0 + L, y0 + h), 0.75 * a, 0.06, h * 0.12, h * 0.22)
    base = [mix(GOLD_B, (0, 0, 0), 1 - shade), mix(GOLD_M, (0, 0, 0), 1 - shade)]
    p = lin(0, y0, 0, y0 + h, [base[1], base[0]])
    p.setAlphaf(a)
    c.drawRRect(rrect(x0, y0, x0 + L, y0 + h, h * 0.06), p)
    tl, tr = x0 + (0 if cut_l else b), x0 + L - (0 if cut_r else b)
    path = skia.Path()
    path.moveTo(tl, y0 + b)
    path.lineTo(tr, y0 + b)
    path.lineTo(tr, y0 + h - b)
    path.lineTo(tl, y0 + h - b)
    path.close()
    tp = lin(0, y0 + b, 0, y0 + h - b, [mix(GOLD_T, (0, 0, 0), 1 - shade), mix(GOLD_M, (0, 0, 0), 1 - shade),
                                        mix((214, 162, 64), (0, 0, 0), 1 - shade)], [0.0, 0.5, 1.0])
    tp.setAlphaf(a)
    c.drawPath(path, tp)
    sh = lin(x0, 0, x0 + L, 0, [(255, 255, 255, 0), (255, 255, 240, int(70 * a * shade)), (255, 255, 255, 0)],
             [0.2, 0.42, 0.62])
    c.drawPath(path, sh)
    c.drawRRect(rrect(x0, y0, x0 + L, y0 + h, h * 0.06), paint((120, 80, 24), 0.7 * a, stroke=max(4.0, h * 0.012)))
    for (xc, on) in ((x0, cut_l), (x0 + L, cut_r)):
        if on:                                           # a freshly sawn face: bright, fine lines
            c.drawLine(xc, y0, xc, y0 + h, paint((255, 246, 210), 0.9 * a, stroke=h * 0.03))


class Bar(It):
    """The true-scale bar. Before t_cut: whole (length L). At t_mark a red scribe line marks the cut at frac; at t_cut
    the saw goes through: the left part stays (bright sawn face), the right part lifts and fades into a red dashed
    ghost (the lost share) with hatching. t_cut <= -1: cut from the start (the hook's small bar)."""
    z = 30

    def __init__(self, x0, y0, L, h, frac=None, t_mark=None, t_cut=None, t_in=-5.0, ghost=True):
        super().__init__(t_in, None, None, True)
        self.x0, self.y0, self.L, self.h, self.frac = x0, y0, L, h, frac
        self.t_mark, self.t_cut, self.ghost = t_mark, t_cut, ghost

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 600, self.y0 - 600, self.x0 + self.L + 900, self.y0 + self.h + 700)

    def cues(self):
        out = []
        if self.t_in > 0:
            out.append(("slide", self.t_in, 0.25, {}))
        if self.t_cut is not None and self.t_cut > 0:
            out.append(("snip", self.t_cut - 0.02, 0.45, {}))
        return out

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        lift = 0.0
        if self.t_in > 0:
            u = ramp(t, self.t_in, 0.35)
            a *= ramp(t, self.t_in, 0.12)
            lift = 1 - ease_out_cubic(u)
        x0, y0, L, h = self.x0, self.y0, self.L, self.h
        if lift > 0:
            c.save()
            cx_, cy_ = x0 + L / 2, y0 + h / 2
            c.translate(cx_, cy_)
            c.scale(1 + 0.06 * lift, 1 + 0.06 * lift)
            c.translate(-cx_, -cy_)
        if self.frac is None or self.t_cut is None or t < self.t_cut:
            draw_bar(c, res, x0, y0, L, h, a)
            if self.t_mark is not None and self.frac is not None and t >= self.t_mark:
                xm = x0 + L * self.frac
                k = ease_out_cubic(ramp(t, self.t_mark, 0.25))
                mp = paint(RED, 0.95 * a, stroke=h * 0.045)
                mp.setPathEffect(skia.DashPathEffect.Make([h * 0.12, h * 0.08], 0.0))
                c.drawLine(xm, y0 - h * 0.25, xm, y0 - h * 0.25 + (h * 1.5) * k, mp)
        else:
            xm = x0 + L * self.frac
            u = ease_out_cubic(ramp(t, self.t_cut, 0.5))
            draw_bar(c, res, x0, y0, xm - x0, h, a, cut_r=True)
            sl = L - (xm - x0)
            ga = a * (1 - 0.82 * u)
            if ga > 0.01:
                draw_bar(c, res, xm + 60 * u, y0 - 40 * u, sl, h, ga, shade=1 - 0.4 * u, cut_l=True)
            if self.ghost and u > 0.02:
                gx0, gx1 = xm + 70, x0 + L + 10
                gp = paint(RED, 0.9 * a * u, stroke=h * 0.035)
                gp.setPathEffect(skia.DashPathEffect.Make([h * 0.1, h * 0.07], 0.0))
                c.drawRect(skia.Rect.MakeLTRB(gx0, y0, gx1, y0 + h), gp)
                c.save()
                c.clipRect(skia.Rect.MakeLTRB(gx0, y0, gx1, y0 + h))
                hp = paint(RED, 0.35 * a * u, stroke=h * 0.02)
                xx = gx0 - h
                while xx < gx1 + h:
                    c.drawLine(xx, y0 + h, xx + h, y0, hp)
                    xx += h * 0.22
                c.restore()
            if t < self.t_cut + 0.25:                          # sparks off the saw
                uu = (t - self.t_cut) / 0.25
                for k in range(7):
                    ang = -1.9 + 0.5 * k + 0.2 * jit(5, k)
                    d = h * (0.3 + 1.1 * uu) * (0.7 + 0.3 * jit(7, k))
                    c.drawCircle(xm + math.cos(ang) * d, y0 + h * 0.5 + math.sin(ang) * d, h * 0.025,
                                 paint((255, 226, 150), (1 - uu) * a))
        if lift > 0:
            c.restore()


class Rule(It):
    """A steel rule: brushed steel, etched ticks every $1,000 (minor every $250), figures under the ticks."""
    z = 28

    def __init__(self, x0, y0, L, h, vmax, ticks, px_per, t_in=-5.0):
        super().__init__(t_in, None, None, False)
        self.x0, self.y0, self.L, self.h, self.vmax, self.ticks, self.k = x0, y0, L, h, vmax, ticks, px_per

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 400, self.y0 - 400, self.x0 + self.L + 400, self.y0 + self.h + 500)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.3)
        if a <= 0.01:
            return
        x0, y0, L, h = self.x0, self.y0, self.L, self.h
        r = skia.Rect.MakeLTRB(x0 - 120, y0, x0 + L + 300, y0 + h)
        soft_shadow(c, res, r, 0.8 * a, 0.04, 20, 40)
        c.save()
        c.clipRect(r)
        sp = skia.Paint()
        sp.setAlphaf(a)
        tile_rect(c, tex(res, "steel", 512), r, BOARD.STEEL_W, sp, ox=x0, oy=y0, pad=pad_px(res))
        c.restore()
        c.drawRect(r, lin(0, y0, 0, y0 + h, [(255, 255, 255, int(60 * a)), (0, 0, 0, 0), (0, 0, 0, int(70 * a))]))
        c.drawRect(r, paint((60, 64, 70), 0.8 * a, stroke=10))
        v = 0
        while v <= self.vmax + 1e-6:
            x = x0 + v * self.k
            major = abs(v / 1000 - round(v / 1000)) < 1e-6
            tl = h * (0.42 if major else 0.2)
            c.drawLine(x, y0, x, y0 + tl, paint((34, 38, 42), 0.95 * a, stroke=14 if major else 8))
            c.drawLine(x + 6, y0, x + 6, y0 + tl, paint((255, 255, 255), 0.3 * a, stroke=4))
            if major:
                s = "$0" if v == 0 else f"${v:,.0f}"
                al = "left" if v == 0 else "center"
                xx = x + (20 if v == 0 else 0)
                draw_type(c, res, s, xx, y0 + h * 0.86, h * 0.37, "lab", "etch", a, 0.02, al)
            v += 250


class Print(It):
    """A photograph laid on the bench: white border, a curl of shadow, two strips of lab tape; the credit under it."""
    z = 26

    def __init__(self, key, x, y, w, rot=-1.5, t_in=-5.0, aspect=1.5, credit=None):
        super().__init__(t_in, None, None, True)
        self.key, self.x, self.y, self.w, self.rot, self.aspect, self.credit = key, x, y, w, rot, aspect, credit
        self.src = HERE / "assets" / "prep" / "photos" / f"{key}.jpg"

    def h(self):
        return self.w / self.aspect

    def bounds(self, res):
        r = max(self.w, self.h()) * 0.75 + 500
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def cues(self):
        return [("slide", self.t_in + 0.05, 0.3, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        sc, lift = 1.0, 0.0
        if self.t_in > 0:
            u = ramp(t, self.t_in, 0.4)
            a *= ramp(t, self.t_in, 0.12)
            lift = 1 - ease_out_cubic(u)
            sc = 1 + 0.08 * lift
        w, h = self.w, self.h()
        bw = w * 0.035
        c.save()
        c.translate(self.x, self.y)
        c.rotate(self.rot)
        c.scale(sc, sc)
        outer = skia.Rect.MakeLTRB(-w / 2 - bw, -h / 2 - bw, w / 2 + bw, h / 2 + bw * 2.6)
        soft_shadow(c, res, outer, (0.8 - 0.3 * lift) * a, 0.05, w * 0.012 + lift * 90, w * 0.02 + lift * 140)
        c.drawRect(outer, paint(PAPER, a))
        c.save()
        c.clipRect(outer)
        modulate(c, res, "paper", 512, outer, BOARD.PAPER_W, 1.0)
        c.restore()
        img = load_img(res, f"photo_{self.key}_{int(res.scale * 100)}", self.src, int(max(600, 2400 * res.scale / 0.28)))
        p = skia.Paint(AntiAlias=True)
        p.setAlphaf(a)
        c.drawImageRect(img, skia.Rect.MakeLTRB(-w / 2, -h / 2, w / 2, h / 2), SAMPLING, p)
        c.drawRect(skia.Rect.MakeLTRB(-w / 2, -h / 2, w / 2, h / 2), paint((0, 0, 0), 0.25 * a, stroke=6))
        if self.credit:
            cs_ = min(bw * 0.95, fit(self.credit, w * 0.96, "labs", 0.03))
            draw_type(c, res, self.credit, -w / 2, h / 2 + bw * 1.3 + cap("labs") * cs_ / 2, cs_, "labs", "inkm", a, 0.03,
                      "left", rgb=(86, 80, 72))
        for (tx, ty, tr) in ((-w / 2 + w * 0.08, -h / 2 - bw * 0.3, -32.0), (w / 2 - w * 0.08, -h / 2 - bw * 0.3, 28.0)):
            c.save()
            c.translate(tx, ty)
            c.rotate(tr)
            tr_ = skia.Rect.MakeLTRB(-w * 0.07, -w * 0.018, w * 0.07, w * 0.018)
            c.drawRect(tr_, paint((236, 230, 210), 0.78 * a))
            c.drawRect(tr_, paint((200, 190, 170), 0.5 * a, stroke=4))
            c.restore()
        c.restore()


class Slip(It):
    """A cream assay slip (a paper ticket) with typed rows; rows: (text, dx, dy, size, font, kind, align, t)."""
    z = 32

    def __init__(self, x, y, w, h, rows, t_in=-5.0, rot=1.0):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.w, self.h, self.rows, self.rot = x, y, w, h, rows, rot

    def bounds(self, res):
        r = max(self.w, self.h) * 0.75 + 500
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def cues(self):
        return [("slide", self.t_in + 0.05, 0.25, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        lift = 0.0
        if self.t_in > 0:
            u = ramp(t, self.t_in, 0.35)
            a *= ramp(t, self.t_in, 0.12)
            lift = 1 - ease_out_cubic(u)
        w, h = self.w, self.h
        c.save()
        c.translate(self.x, self.y)
        c.rotate(self.rot)
        c.scale(1 + 0.06 * lift, 1 + 0.06 * lift)
        r = skia.Rect.MakeLTRB(-w / 2, -h / 2, w / 2, h / 2)
        soft_shadow(c, res, r, 0.75 * a, 0.05, 20 + 80 * lift, 40 + 120 * lift)
        c.drawRect(r, paint(PAPER, a))
        c.save()
        c.clipRect(r)
        modulate(c, res, "paper", 512, r, BOARD.PAPER_W, 1.0)
        c.restore()
        c.drawCircle(-w / 2 + h * 0.12, -h / 2 + h * 0.14, h * 0.035, paint((90, 80, 70), 0.6 * a))   # the punch hole
        c.drawLine(-w / 2 + 60, -h / 2 + h * 0.3, w / 2 - 60, -h / 2 + h * 0.3, paint(INK_M, 0.5 * a, stroke=6))
        for (text, dx, dy, size, font, kind, align, tt) in self.rows:
            if tt is not None and t < tt:
                continue
            aa = a * (1.0 if tt is None else ramp(t, tt, 0.12))
            draw_type(c, res, text, dx, dy, size, font, kind, aa, 0.0, align)
        c.restore()


class Minutes(It):
    """The minutes of the 8-9 Dec 2026 meeting, first page: a RECREATION drawn in code. Title, date, grey rows for
    the body; the quoted sentence set in full, highlighted line by line as it is spoken."""
    z = 32

    def __init__(self, x, y, w, h, lines, t_lines, t_in=-5.0, rot=-1.0):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.w, self.h, self.lines, self.t_lines, self.rot = x, y, w, h, lines, t_lines, rot
        self.size = 196.0
        self.lead = 262.0
        self.q_top = -h / 2 + 1020

    def bounds(self, res):
        r = max(self.w, self.h) * 0.75 + 500
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def cues(self):
        out = [("slide", self.t_in + 0.05, 0.3, {})] if self.t_in > 0 else []
        return out + [("marker", tt, 0.18, {}) for tt in self.t_lines]

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        lift = 0.0
        if self.t_in > 0:
            u = ramp(t, self.t_in, 0.4)
            a *= ramp(t, self.t_in, 0.12)
            lift = 1 - ease_out_cubic(u)
        w, h = self.w, self.h
        c.save()
        c.translate(self.x, self.y)
        c.rotate(self.rot)
        c.scale(1 + 0.06 * lift, 1 + 0.06 * lift)
        r = skia.Rect.MakeLTRB(-w / 2, -h / 2, w / 2, h / 2)
        soft_shadow(c, res, r, 0.8 * a, 0.05, 30 + 80 * lift, 50 + 130 * lift)
        c.drawRect(r, paint((246, 243, 236), a))
        c.save()
        c.clipRect(r)
        modulate(c, res, "paper", 512, r, BOARD.PAPER_W, 1.0)
        c.restore()
        lx = -w / 2 + 230
        draw_type(c, res, F.I_DOC_T, 0, -h / 2 + 330, min(128.0, fit(F.I_DOC_T, w - 460, "serif")), "serif", "ink", a,
                  0.0, "center")
        draw_type(c, res, F.I_DOC_D, 0, -h / 2 + 520, 124, "serif", "inkm", a, 0.0, "center")
        gy = -h / 2 + 720
        for k in range(2):                                     # body copy before the quote: grey rows
            L = (w - 460) * (0.97 if k == 0 else 0.55)
            c.drawRRect(rrect(lx, gy + k * 150 - 26, lx + L, gy + k * 150 + 26, 26), paint((150, 146, 138), 0.55 * a))
        for i, s in enumerate(self.lines):
            yb = self.q_top + i * self.lead
            tt = self.t_lines[i]
            if t >= tt:
                k = ease_in_out(ramp(t, tt, 0.35))
                tw_ = mw(s, self.size, "serif")
                hp = paint(HILITE, 0.62 * a)
                hp.setBlendMode(skia.BlendMode.kMultiply)
                c.drawRect(skia.Rect.MakeLTRB(lx - 30, yb - self.size * 0.78, lx - 30 + (tw_ + 60) * k,
                                              yb + self.size * 0.22), hp)
            draw_type(c, res, s, lx, yb, self.size, "serif", "ink", a, 0.0, "left")
        gy = self.q_top + len(self.lines) * self.lead + 60
        k = 0
        while gy + k * 150 < h / 2 - 160:
            L = (w - 460) * (0.92 if k % 4 != 3 else 0.6) - 60 * (k % 3)
            c.drawRRect(rrect(lx, gy + k * 150 - 26, lx + L, gy + k * 150 + 26, 26), paint((150, 146, 138), 0.5 * a))
            k += 1
        c.restore()


class Crucibles(It):
    """The two crucibles of line 6-7: gold's stays empty (0%), the bond's fills with a glowing pool (5.06%)."""
    z = 30

    def __init__(self, pts, r, t_fill, t_in=-5.0):
        super().__init__(t_in, None, None, True)
        self.pts, self.r, self.t_fill = pts, r, t_fill

    def bounds(self, res):
        xs = [p[0] for p in self.pts]
        ys = [p[1] for p in self.pts]
        return skia.Rect.MakeLTRB(min(xs) - 3 * self.r, min(ys) - 3 * self.r, max(xs) + 3 * self.r, max(ys) + 3 * self.r)

    def cues(self):
        return [("shimmer", self.t_fill, 0.3, {})]

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.3)
        if a <= 0.01:
            return
        crucible(c, res, self.pts[0][0], self.pts[0][1], self.r, a)
        u = ease_out_cubic(ramp(t, self.t_fill, 0.6))
        crucible(c, res, self.pts[1][0], self.pts[1][1], self.r, a, fill=u, glow=u * (0.85 + 0.15 * math.sin(t * 5)))


class RateBars(It):
    """The Fed's target range in three steps, bars from a visible 0% line (length = the range's top)."""
    z = 30

    def __init__(self, x0, y0, rows, px_per, bar_h, pitch, t_in=-5.0):
        super().__init__(t_in, None, None, True)
        self.x0, self.y0, self.rows, self.k, self.bh, self.pitch = x0, y0, rows, px_per, bar_h, pitch

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 500, self.y0 - 600, self.x0 + 4000, self.y0 + self.pitch * 3 + 600)

    def cues(self):
        return [("click", r["t"] + 0.1, 0.2, {}) for r in self.rows if r["t"] > 0]

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.3)
        if a <= 0.01:
            return
        x0 = self.x0
        ytop, ybot = self.y0 - 80, self.y0 + self.pitch * (len(self.rows) - 1) + self.bh + 80
        c.drawLine(x0, ytop, x0, ybot, paint(MUTE, 0.8 * a, stroke=14))
        for i, r in enumerate(self.rows):
            if t < r["t"]:
                continue
            u = ease_out_cubic(ramp(t, r["t"], 0.35))
            y = self.y0 + i * self.pitch
            L = r["top"] * self.k * u
            rgb = r["rgb"]
            soft_shadow(c, res, skia.Rect.MakeLTRB(x0, y, x0 + L, y + self.bh), 0.7 * a, 0.04, 15, 30)
            c.drawRRect(rrect(x0, y, x0 + L, y + self.bh, 18), lin(0, y, 0, y + self.bh,
                                                                    [mix(rgb, (255, 255, 255), 0.35), rgb,
                                                                     mix(rgb, (0, 0, 0), 0.25)]))
            if u > 0.98:
                s = self.bh * 0.62
                draw_type(c, res, r["text"], x0 + L - 40, y + self.bh / 2 + cap("lab") * s / 2, s, "lab", "ink",
                          a * ramp(t, r["t"] + 0.3, 0.12), 0.01, "right", rgb=(20, 18, 16))


class Arrow(It):
    """An arrow cut into the stone (inlaid like the type), drawn on from its tail."""
    z = 61

    def __init__(self, pts, t_in, kind="lime", w=80.0, dur=0.35, head=1.0):
        super().__init__(t_in, None, None, True)
        self.pts, self.kind, self.w, self.dur, self.head = pts, kind, w, dur, head

    def bounds(self, res):
        xs = [p[0] for p in self.pts]
        ys = [p[1] for p in self.pts]
        return skia.Rect.MakeLTRB(min(xs) - 800, min(ys) - 800, max(xs) + 800, max(ys) + 800)

    def cues(self):
        return [("marker", self.t_in, 0.12, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or t < self.t_in:
            return
        k = ease_in_out(ramp(t, self.t_in, self.dur))
        path = skia.Path()
        path.moveTo(*self.pts[0])
        if len(self.pts) == 3:
            path.quadTo(*self.pts[1], *self.pts[2])
        else:
            path.lineTo(*self.pts[-1])
        meas = skia.PathMeasure(path, False)
        L = meas.getLength()
        seg = skia.Path()
        meas.getSegment(0, L * k, seg, True)
        base, top = KIND[self.kind]
        c.save()
        c.translate(-self.w * 0.12, -self.w * 0.16)
        c.drawPath(seg, paint((4, 5, 5), 0.9 * a, stroke=self.w))
        c.restore()
        c.drawPath(seg, paint(base, a, stroke=self.w))
        if k > 0.9:
            pos, tan = meas.getPosTan(L * k)
            ang = math.atan2(tan.y(), tan.x())
            hs = self.w * 3.2 * self.head
            hp = skia.Path()
            hp.moveTo(pos.x() + math.cos(ang) * hs * 0.6, pos.y() + math.sin(ang) * hs * 0.6)
            hp.lineTo(pos.x() + math.cos(ang + 2.5) * hs, pos.y() + math.sin(ang + 2.5) * hs)
            hp.lineTo(pos.x() + math.cos(ang - 2.5) * hs, pos.y() + math.sin(ang - 2.5) * hs)
            hp.close()
            ha = a * ramp(t, self.t_in + self.dur * 0.9, 0.08)
            c.save()
            c.translate(-self.w * 0.12, -self.w * 0.16)
            c.drawPath(hp, paint((4, 5, 5), 0.9 * ha))
            c.restore()
            c.drawPath(hp, paint(base, ha))


class Ring(It):
    """A red wax-pencil ring drawn round a figure."""
    z = 66

    def __init__(self, x, y, rx, ry, t_in, w=26.0, rgb=RED, dur=0.35):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.rx, self.ry, self.w, self.rgb, self.dur = x, y, rx, ry, w, rgb, dur

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.rx - 300, self.y - self.ry - 300, self.x + self.rx + 300,
                                  self.y + self.ry + 300)

    def cues(self):
        return [("marker", self.t_in, 0.15, {})]

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or t < self.t_in:
            return
        k = ease_in_out(ramp(t, self.t_in, self.dur))
        path = skia.Path()
        n = 60
        for i in range(n + 1):
            u = -0.6 + 2 * math.pi * 1.08 * i / n
            rr = 1 + 0.03 * math.sin(i * 0.7)
            x = self.x + math.cos(u) * self.rx * rr
            y = self.y + math.sin(u) * self.ry * rr
            if i == 0:
                path.moveTo(x, y)
            else:
                path.lineTo(x, y)
        meas = skia.PathMeasure(path, False)
        seg = skia.Path()
        meas.getSegment(0, meas.getLength() * k, seg, True)
        c.drawPath(seg, paint((0, 0, 0), 0.5 * a, stroke=self.w * 1.4, blur=self.w * 0.6))
        c.drawPath(seg, paint(self.rgb, 0.95 * a, stroke=self.w))


class Weight(It):
    """A round iron weight stamped US$, dropped onto a gold bar on its word (the dollar's pressure)."""
    z = 36

    def __init__(self, x, y, r, t_in, label="US$"):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.r, self.label = x, y, r, label

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.r * 3, self.y - self.r * 3, self.x + self.r * 3, self.y + self.r * 3)

    def cues(self):
        return [("impact", self.t_in + 0.28, 0.35, {})]

    def shakes(self):
        return [(self.t_in + 0.28, 10.0, 0.3)]

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or t < self.t_in:
            return
        u = ramp(t, self.t_in, 0.3)
        fall = 1 - u * u
        a *= ramp(t, self.t_in, 0.1)
        s = 1 + 0.5 * fall
        x, y, r = self.x, self.y, self.r
        round_shadow(c, res, x + r * (0.2 + 0.9 * fall), y + r * (0.3 + 1.2 * fall), r * 1.4 * s, r * 1.4 * s,
                     (0.85 - 0.5 * fall) * a)
        c.save()
        c.translate(x, y)
        c.scale(s, s)
        c.drawCircle(0, 0, r, rad(-r * 0.35, -r * 0.4, r * 1.9, [(120, 124, 128), (62, 64, 66), (30, 31, 32)]))
        c.drawCircle(0, 0, r * 0.82, paint((20, 21, 22), 0.6 * a, stroke=r * 0.04))
        c.drawCircle(0, 0, r * 0.2, rad(-r * 0.05, -r * 0.06, r * 0.3, [(140, 144, 148), (50, 52, 54)]))
        sz = r * 0.42
        dtext(c, res, self.label, 0, r * 0.62, sz, "fig", paint((8, 8, 9), 0.9 * a), 0.0, "center")
        dtext(c, res, self.label, r * 0.012, r * 0.62 + r * 0.014, sz, "fig", paint((176, 180, 184), 0.85 * a), 0.0,
              "center")
        c.restore()


class Badge(It):
    """The MONEY NEWS badge: an oxide-red enamel tag with white condensed caps, world-anchored at the top of the hook."""
    z = 72

    def __init__(self, text, x0, y0, size, t_in=-5.0, rgb=(196, 54, 38)):
        super().__init__(t_in, None, None, False)
        self.text, self.x0, self.y0, self.size, self.rgb = text, x0, y0, size, rgb

    def height(self):
        return self.size * 1.3

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 800, self.y0 - 800, self.x0 + 4000, self.y0 + 1200)

    def draw(self, c, res, t):
        s = self.size
        w = mw(self.text, s, "head", 0.08) + s * 0.8
        h = s * 1.3
        x0, y0 = self.x0, self.y0
        c.drawRect(skia.Rect.MakeLTRB(x0 + 20, y0 + 40, x0 + w + 20, y0 + h + 40), paint((0, 0, 0), 0.55, blur=s * 0.15))
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x0 + w, y0 + h), paint(self.rgb, 1.0))
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x0 + w, y0 + h * 0.12), paint((255, 255, 255), 0.18))
        dtext(c, res, self.text, x0 + s * 0.4, y0 + h / 2 + cap("head") * s / 2, s, "head", paint((255, 255, 255), 1.0),
              0.08)


# ------------------------------------------------------------------ the bands and the fixed lines
class Band(Item):
    """Bottom: from y down, the soapstone in deep shade (opaque: nothing behind the captions). Top: a faint shade."""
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
            tile_rect(c, tex(res, "soapstone", 1536), res.view, BOARD.SOAP_TILE, None, ox=-211.0, oy=-97.0,
                      pad=pad_px(res))
            c.restore()
            mp = paint((96, 100, 110), 1.0)
            mp.setBlendMode(skia.BlendMode.kMultiply)
            c.drawRect(r, mp)
            c.drawRect(r, lin(0, y0, 0, Hh, [(0, 0, 0, 50), (0, 0, 0, 110), (0, 0, 0, 160)], [0.0, 0.4, 1.0]))
        else:
            c.drawRect(r, lin(0, 0, 0, y0, [(0, 0, 0, 110), (0, 0, 0, 30)]))
        mk = lin(0, y0, 0, y1, [(0, 0, 0, 0), (0, 0, 0, 255)])
        mk.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(skia.Rect.MakeLTRB(0, min(y0, y1), W, max(y0, y1)), mk)
        c.restore()
        c.restore()


class Disclaimer(Item):
    """The fixed lines just under the scene, all film long, light type on the shaded stone."""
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
            dtext(c, res, s, x, y, fs, "labs", paint((232, 230, 222), 0.95), 0.02, "center")
        c.restore()


# ------------------------------------------------------------------ the film
def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    BOARD.make()
    look = dict(board="soapstone.png", bg=BG, grade=(0.99, 1.0, 1.02), grain=0.016, glow=0.18, vignette=0.38,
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

    owners = {}

    def own_since(key, mark):
        done = {id(i) for v in owners.values() for i in v}
        for it in film.items[mark:]:
            if isinstance(it, It) and id(it) not in done:
                owners.setdefault(key, []).append(it)

    def row(text, dy, size, **kw):
        d = dict(text=text, dy=dy, size=size)
        d.update(kw)
        return d

    # ------------------------------------------------------------ word times
    t2_four, t2_to, t2_three2, t2_seventy = W(2, "four"), W(2, "to"), W(2, "three", 1), W(2, "seventy-seven.")
    t3_often, t3_safe, t3_still, t3_tense = W(3, "Often"), W(3, "safe"), W(3, "still"), W(3, "tense")
    t4_main, t4_rep, t4_int = W(4, "main"), W(4, "reported:"), W(4, "interest")
    t5_fed, t5_raised, t5_twice = W(5, "Fed"), W(5, "raised"), W(5, "twice.")
    t6_gold, t6_no, t6_int = W(6, "Gold"), W(6, "no"), W(6, "interest.")
    t7_ten, t7_pay, t7_five, t7_hold, t7_giving = W(7, "ten-year"), W(7, "pay"), W(7, "five"), W(7, "holding"), \
        W(7, "giving")
    t8_str, t8_dollar, t8_added, t8_press = W(8, "stronger"), W(8, "dollar"), W(8, "added"), W(8, "pressure.")
    t9_buyers, t9_metal, t9_less, t9_year = W(9, "buyers,"), W(9, "metal"), W(9, "less"), W(9, "year")
    t10_higher, t10_cut, t10_sav, t10_earn, t10_loans, t10_cost = (W(10, "Higher"), W(10, "cut"), W(10, "savings"),
                                                                   W(10, "earn"), W(10, "loans"), W(10, "cost"))
    t11_min, t11_rel, t11_dec, t11_almost, t11_judged, t11_further, t11_likely, t11_approp = (
        W(11, "minutes"), W(11, "released"), W(11, "December"), W(11, "almost"), W(11, "judged"), W(11, "further"),
        W(11, "likely"), W(11, "appropriate."))
    t12_story = W(12, "story")

    # ============================================================ A HOOK (frame 0; lines 1, 12)
    mark = len(film.items)
    xa0 = XL - HW
    badge = add(Badge(F.A_BADGE, xa0, R0, 210))
    ya = R0 + badge.height()
    yat = R0 + badge.height() * 0.5 + cap("lab") * 170 / 2
    hs = min(560.0, fit(F.A_HEAD, 3400, "head", 0.02))
    ya1 = ya + 230 + cap("head") * hs
    ns = min(1500.0, fit(F.HERO_PCT, 3300, "fig"))
    ya2 = ya1 + 240 + cap("fig") * ns
    bar_y = ya2 + 260
    bar_h = 360.0
    sub_s = min(330.0, fit(F.A_SUB, 3400, "head", 0.02))
    ya3 = bar_y + bar_h + 250 + cap("head") * sub_s
    q1, q2 = "WHY DID THE", "SAFE HAVEN FALL?"
    assert q1 + " " + q2 == F.A_Q
    qs = min(560.0, fit(q2, 3400, "head", 0.01))
    ya4 = ya3 + 260 + cap("head") * qs
    ya5 = ya4 + 120 + cap("head") * qs
    note_s = min(165.0, fit(F.A_NOTE, 3400, "labs", 0.04))
    ya6 = ya5 + 180 + cap("labs") * note_s
    add(Type(xa0, 0.0, [row(F.A_KICK, yat, 170, kind="mute", font="lab", align="right", dx=2 * HW, track=0.08)]))
    hook = add(Type(XL, 0.0, [
        row(F.A_HEAD, ya1, hs, kind="lime", track=0.02),
        row(F.HERO_PCT, ya2, ns, kind="red", font="fig"),
        row(F.A_SUB, ya3, sub_s, kind="lime", track=0.02),
        row(q1, ya4, qs, kind="gold", track=0.01),
        row(q2, ya5, qs, kind="gold", track=0.01),
        row(F.A_NOTE, ya6, note_s, kind="mute", font="labs", track=0.04),
    ]))
    hook_bar = add(Bar(xa0 + 50, bar_y, 3300, bar_h, frac=F.SHARE_LEFT, t_cut=-5.0))
    bA = (xa0 - 40, R0 - 60, XL + HW + 40, ya6 + 110)
    own_since("A", mark)

    # ============================================================ B THE BAR TO SCALE (line 2)
    mark = len(film.items)
    xb0 = XL - HW
    hb = min(440.0, fit(F.B_HEAD, 3400, "head", 0.02))
    yb1 = R1 + cap("head") * hb
    kb = min(170.0, fit(F.B_KEY, 3400, "labs", 0.04))
    yb2 = yb1 + 130 + cap("labs") * kb
    fs = min(480.0, fit(F.P_2025, 1850, "fig"))
    yb3 = yb2 + 300 + cap("fig") * fs
    w25 = mw(F.P_2025, fs, "fig")
    ls = min(200.0, fit(F.B_L25, 3400 - w25 - 160, "lab", 0.04))
    px = 3080.0 / F.RULE_MAX
    Lbar = F.GOLD_SPOT_CLOSE_2025 * px
    bar2_y = yb3 + 190
    bar2_h = 420.0
    rule_y = bar2_y + bar2_h + 90
    rule_h = 430.0
    yb4 = rule_y + rule_h + 300 + cap("fig") * fs
    yb5 = yb4 + 150 + cap("lab") * 200
    lab26 = min(200.0, fit(F.B_L26, 3400, "lab", 0.03))
    t_bar = L(2) - 0.35
    add(Type(xb0, 0.0, [
        row(F.B_HEAD, yb1, hb, kind="lime", align="left", track=0.02, t=L(2) - 0.4, wipe=True),
        row(F.B_KEY, yb2, kb, kind="mute", font="labs", align="left", track=0.04, t=L(2) - 0.2),
        row(F.P_2025, yb3, fs, kind="gold", font="fig", align="left", t=t2_four - 0.03, ph=True, ph_t=L(2) - 0.3,
            glint=True),
        row(F.B_L25.rsplit(" ", 1)[0], yb3 - cap("lab") * ls - 90, ls, kind="lime", font="lab", align="left", dx=w25 + 160,
            track=0.04, t=t2_four),
        row(F.B_L25.rsplit(" ", 1)[1], yb3, ls, kind="lime", font="lab", align="left", dx=w25 + 160, track=0.04, t=t2_four),
        row(F.P_2026, yb4, fs, kind="gold", font="fig", align="left", t=t2_three2 - 0.03, ph=True, ph_t=L(2) - 0.3,
            glint=True),
        row(F.HERO_PCT, yb4, fs, kind="red", font="fig", align="right", dx=2 * HW, t=t2_seventy - 0.05, ph=True,
            ph_t=t2_three2),
        row(F.B_L26, yb5, lab26, kind="lime", font="lab", align="left", track=0.03, t=t2_three2 + 0.1, wipe=True),
    ]))
    bar = add(Bar(xb0 + 50, bar2_y, Lbar, bar2_h, frac=F.SHARE_LEFT, t_mark=t2_to - 0.1, t_cut=t2_three2 - 0.02,
                  t_in=t_bar))
    add(Rule(xb0 + 50, rule_y, F.RULE_MAX * px, rule_h, F.RULE_MAX, F.RULE_TICKS, px, t_in=t_bar))
    assert abs((bar.L * bar.frac) / px - F.GOLD_SPOT_CLOSE_2026) < 1e-6        # the cut sits at $3,577 on the rule
    bB = (xb0 - 40, R1 - 60, XL + HW + 40, yb5 + 110)
    own_since("B", mark)

    # ============================================================ C SAFE HAVEN (line 3)
    mark = len(film.items)
    cs1 = 250.0
    yc1 = R2 + cap("lab") * cs1
    cs2 = min(560.0, fit(F.C_HEAD2, 3400, "head", 0.02))
    yc2 = yc1 + 110 + cap("head") * cs2
    pw = 3200.0
    ph_ = pw / (1024 / 768)
    pcy = yc2 + 200 + ph_ / 2 + 60
    add(Print("P01", XL, pcy, pw, rot=-1.2, t_in=L(3) - 0.35, aspect=1024 / 768,
              credit="PHOTO: BRIAN GIESEN / CC BY 2.0"))
    ycr = pcy + ph_ / 2 + 0.035 * pw * 2.6
    cs3 = min(480.0, fit(F.C_YET, 3400, "head", 0.02))
    yc3 = ycr + 260 + cap("head") * cs3
    add(Type(XL, 0.0, [
        row(F.C_HEAD, yc1, cs1, kind="lime", font="lab", track=0.08, t=t3_often - 0.05, wipe=True),
        row(F.C_HEAD2, yc2, cs2, kind="gold", track=0.02, t=t3_safe - 0.08, wipe=True),
        row(F.C_YET, yc3, cs3, kind="red", track=0.02, t=t3_still - 0.1, wipe=True),
    ]))
    bC = (XL - HW - 40, R2 - 60, XL + HW + 40, yc3 + 110)
    own_since("C", mark)

    # ============================================================ D RATES (lines 4, 5)
    mark = len(film.items)
    ds1 = 250.0
    yd1 = R3 + cap("lab") * ds1
    ds2 = min(600.0, fit(F.D_HEAD2, 3400, "head", 0.02))
    yd2 = yd1 + 110 + cap("head") * ds2
    dsrc = min(160.0, fit(F.D_SRC, 3400, "labs", 0.04))
    yd3 = yd2 + 120 + cap("labs") * dsrc
    pw2 = 3200.0
    ph2 = pw2 / (1024 / 656)
    pcy2 = yd3 + 160 + ph2 / 2 + 60
    add(Print("P02", XL, pcy2, pw2, rot=1.0, t_in=L(4) - 0.35, aspect=1024 / 656,
              credit="PHOTO: PEDRIK / CC BY 2.0" + F.DOT + "THE FED, WASHINGTON"))
    ycr2 = pcy2 + ph2 / 2 + 0.035 * pw2 * 2.6
    dk = min(230.0, fit(F.D_KEY, 3400, "lab", 0.04))
    yd4 = ycr2 + 300 + cap("lab") * dk
    rb_y = yd4 + 120 + 90 + cap("lab") * 190
    rb_h, rb_p = 300.0, 640.0
    rpx = 2600.0 / 4.25
    rows_r = []
    d_rows = []
    rgbs = [(150, 156, 162), (196, 170, 120), (226, 110, 80)]
    tts = [L(5) - 0.15, t5_raised, t5_twice - 0.05]
    for i, ((lbl, txt), hi) in enumerate(zip(F.D_STEPS, (F.FFR_END_2025, F.FFR_AFTER_SEP_16_2026,
                                                           F.FFR_AFTER_DEC_9_2026))):
        rows_r.append(dict(top=hi[1], text=txt, rgb=rgbs[i], t=tts[i]))
        d_rows.append(row(lbl, rb_y + i * rb_p - 60, 190, kind="mute", font="lab", align="left", dx=20, track=0.05,
                          t=tts[i]))
    add(RateBars(XL - HW + 20, rb_y, rows_r, rpx, rb_h, rb_p, t_in=L(5) - 0.3))
    yd5 = rb_y + 2 * rb_p + rb_h
    add(Type(XL - HW, 0.0, [
        row(F.D_HEAD, yd1, ds1, kind="lime", font="lab", align="left", track=0.08, t=L(4) - 0.2, wipe=True),
        row(F.D_HEAD2, yd2, ds2, kind="gold", align="left", track=0.02, t=t4_int - 0.08, wipe=True),
        row(F.D_SRC, yd3, dsrc, kind="mute", font="labs", align="left", track=0.04, t=t4_rep),
        row(F.D_KEY, yd4, dk, kind="lime", font="lab", align="left", track=0.04, t=L(5) - 0.25, wipe=True),
    ] + d_rows))
    bD4 = (XL - HW - 40, R3 - 60, XL + HW + 40, ycr2 + 110)
    bD5 = (XL - HW - 40, pcy2 - 300, XL + HW + 40, yd5 + 110)
    own_since("D", mark)

    # ============================================================ E 0% vs 5% (lines 6, 7)
    mark = len(film.items)
    xe_l, xe_r = XR - 850, XR + 850
    et = min(360.0, fit("US TREASURY", 1550, "head", 0.02))
    ye0 = R4 + cap("lab") * 200
    ye1 = ye0 + 100 + cap("head") * et
    cr = 620.0
    cy_ = ye1 + 180 + cr
    add(Crucibles([(xe_l, cy_), (xe_r, cy_)], cr, t7_pay - 0.05, t_in=L(6) - 0.3))
    es = min(620.0, fit(F.UST10, 1550, "fig"))
    ye2 = cy_ + cr + 260 + cap("fig") * es
    bn1, bn2 = F.E_BOND_NOTE.split(F.DOT, 1)
    assert (bn1, bn2) == ("YIELD ON 30 DEC 2026", "NOMINAL" + F.DOT + "FRED")
    en = min(165.0, fit(bn1, 1600, "labs", 0.03))
    ye3 = ye2 + 200 + cap("labs") * en
    ye3b = ye3 + 90 + cap("labs") * en
    eg = min(400.0, fit(F.E_GIVE, 3400, "head", 0.02))
    ye4 = ye3b + 330 + cap("head") * eg
    add(Type(XR, 0.0, [
        row("GOLD", ye0, 200, kind="mute", font="lab", dx=-850, track=0.08, t=L(6) - 0.2),
        row("PAYS", ye1, et, kind="lime", dx=-850, track=0.02, t=t6_gold),
        row(F.GOLD0, ye2, es, kind="lime", font="fig", dx=-850, t=t6_no - 0.03, ph=True, ph_t=L(6) - 0.2),
        row(F.E_BOND.split(" ")[0], ye0, 200, kind="mute", font="lab", dx=850, track=0.08, t=t7_ten - 0.05),
        row(F.E_BOND.split(" ", 1)[1], ye1, et, kind="lime", dx=850, track=0.02, t=t7_ten),
        row(F.UST10, ye2, es, kind="gold", font="fig", dx=850, t=t7_five - 0.03, ph=True, ph_t=L(7) - 0.1, glint=True),
        row(bn1, ye3, en, kind="mute", font="labs", dx=850, track=0.03, t=t7_five + 0.2),
        row(bn2, ye3b, en, kind="mute", font="labs", dx=850, track=0.03, t=t7_five + 0.2),
        row(F.E_GIVE, ye4, eg, kind="red", track=0.02, t=t7_hold - 0.08, wipe=True),
    ]))
    w506 = mw(F.UST10, es, "fig")
    add(Ring(xe_r, ye2 - cap("fig") * es / 2, w506 / 2 + 130, cap("fig") * es / 2 + 150, t7_giving - 0.1, w=30))
    bE = (XR - HW - 40, R4 - 60, XR + HW + 40, ye4 + 110)
    bE6 = (XR - HW - 40, R4 - 60, XR + 350, ye2 + 160)          # line 6: gold's crucible and its 0%
    own_since("E", mark)

    # ============================================================ F THE DOLLAR (line 8)
    mark = len(film.items)
    fh = min(500.0, fit(F.F_HEAD, 3400, "head", 0.02))
    yf1 = R3 + cap("head") * fh
    fn = min(1000.0, fit(F.USD_PCT, 2500, "fig"))
    yf2 = yf1 + 260 + cap("fig") * fn
    fnote = min(165.0, fit(F.F_NOTE, 3400, "labs", 0.04))
    yf3 = yf2 + 160 + cap("labs") * fnote
    fbar_y = yf3 + 420
    fbar_h = 520.0
    add(Type(XR, 0.0, [
        row(F.F_HEAD, yf1, fh, kind="lime", track=0.02, t=t8_str - 0.08, wipe=True),
        row(F.USD_PCT, yf2, fn, kind="green", font="fig", align="right", dx=HW, t=t8_dollar - 0.03, glint=False),
        row(F.F_NOTE, yf3, fnote, kind="mute", font="labs", track=0.04, t=t8_dollar + 0.15),
    ]))
    add(Arrow([(XR - HW + 380, yf2 + 60), (XR - HW + 380, yf2 - cap("fig") * fn - 20)], t8_dollar - 0.1, kind="green",
              w=110, dur=0.3, head=1.0))
    add(Bar(XR - 1500, fbar_y, 3000, fbar_h, t_in=L(8) - 0.3))
    add(Weight(XR + 250, fbar_y + fbar_h / 2, 560, t8_added - 0.05))
    bF = (XR - HW - 40, R3 - 60, XR + HW + 40, fbar_y + fbar_h + 260)
    own_since("F", mark)

    # ============================================================ G CHEAPER (line 9)
    mark = len(film.items)
    gh = min(470.0, fit(F.G_HEAD, 3400, "head", 0.02))
    yg1 = R2 + cap("head") * gh
    sw, sh_ = 3100.0, 1350.0
    scy = yg1 + 230 + sh_ / 2
    ms = 300.0
    add(Slip(XR, scy, sw, sh_, [
        (F.G_SPOT, -sw / 2 + 330, -sh_ / 2 + 250, min(120.0, fit(F.G_SPOT, sw - 530, "mono")), "mono", "inkm", "left", None),
        ("2025", -sw / 2 + 200, -sh_ / 2 + 730, ms, "mono", "ink", "left", None),
        (F.P_2025, sw / 2 - 200, -sh_ / 2 + 730, ms, "mono", "ink", "right", None),
        ("2026", -sw / 2 + 200, -sh_ / 2 + 1130, ms, "mono", "inkr", "left", t9_less - 0.1),
        (F.P_2026, sw / 2 - 200, -sh_ / 2 + 1130, ms, "mono", "inkr", "right", t9_less - 0.1),
    ], t_in=L(9) - 0.35, rot=1.2))
    gi = min(430.0, fit(F.G_INR, 3400, "head", 0.02))
    yg2 = scy + sh_ / 2 + 300 + cap("head") * gi
    gn = min(190.0, fit(F.G_INR_NOTE, 3400, "lab", 0.03))
    yg3 = yg2 + 140 + cap("lab") * gn
    gs = min(160.0, fit(F.G_INR_SRC, 3400, "labs", 0.04))
    yg4 = yg3 + 110 + cap("labs") * gs
    w_pre = mw("IN RUPEES ABOUT ", gi, "head", 0.02)
    w_all = mw(F.G_INR, gi, "head", 0.02)
    add(Type(XR, 0.0, [
        row(F.G_HEAD, yg1, gh, kind="lime", track=0.02, t=t9_metal - 0.1, wipe=True),
        row("IN RUPEES ABOUT", yg2, gi, kind="lime", align="left", dx=-w_all / 2, track=0.02, t=t9_year - 0.15),
        row(F.INR_PCT, yg2, gi, kind="red", align="left", dx=-w_all / 2 + w_pre, track=0.02, t=t9_year - 0.15),
        row(F.G_INR_NOTE, yg3, gn, kind="lime", font="lab", track=0.03, t=t9_year),
        row(F.G_INR_SRC, yg4, gs, kind="mute", font="labs", track=0.04, t=t9_year + 0.1),
    ]))
    bG = (XR - HW - 40, R2 - 60, XR + HW + 40, yg4 + 110)
    own_since("G", mark)

    # ============================================================ H BOTH WAYS (line 10)
    mark = len(film.items)
    hh = min(560.0, fit(F.H_HEAD, 3400, "head", 0.02))
    yh1 = R1 + cap("head") * hh
    ah = 700.0
    ya_top = yh1 + 200
    yh2 = ya_top + ah + 120 + cap("head") * 330
    sav1, sav2 = "SAVERS", "CAN EARN MORE"
    bor1, bor2 = "BORROWERS", "PAY MORE"
    assert sav1 + " " + sav2 == F.H_SAVE and bor1 + " " + bor2 == F.H_LOAN
    s2 = min(330.0, fit(sav2, 1550, "head", 0.02), fit(bor1, 1550, "head", 0.02))
    yh2 = ya_top + ah + 120 + cap("head") * s2
    yh3 = yh2 + 100 + cap("head") * s2
    hm = 240.0
    yh4 = yh3 + 330 + cap("lab") * hm
    mn = min(820.0, fit(F.MORT1, 2000, "fig"))
    yh5 = yh4 + 170 + cap("fig") * mn
    hn = min(165.0, fit(F.H_MORT_NOTE, 3400, "labs", 0.04))
    yh6 = yh5 + 150 + cap("labs") * hn
    add(Type(XR, 0.0, [
        row(F.H_HEAD, yh1, hh, kind="lime", track=0.02, t=t10_higher - 0.08, wipe=True),
        row(sav1, yh2, s2, kind="green", dx=-850, track=0.02, t=t10_sav - 0.08, wipe=True),
        row(sav2, yh3, s2, kind="green", dx=-850, track=0.02, t=t10_earn - 0.1, wipe=True),
        row(bor1, yh2, s2, kind="red", dx=850, track=0.02, t=t10_loans - 0.08, wipe=True),
        row(bor2, yh3, s2, kind="red", dx=850, track=0.02, t=t10_cost - 0.1, wipe=True),
        row(F.H_MORT, yh4, hm, kind="lime", font="lab", align="left", dx=-HW, track=0.06, t=t10_loans),
        row(F.MORT1, yh5, mn, kind="red", font="fig", align="left", dx=-HW, t=t10_cost, glint=False),
        row(F.H_MORT_NOTE, yh6, hn, kind="mute", font="labs", align="left", dx=-HW, track=0.04, t=t10_cost + 0.15),
    ]))
    add(Arrow([(XR - 850, ya_top + ah), (XR - 850, ya_top + 40)], t10_sav - 0.05, kind="green", w=110, dur=0.3))
    add(Arrow([(XR + 850, ya_top + ah), (XR + 850, ya_top + 40)], t10_loans - 0.05, kind="red", w=110, dur=0.3))
    bH = (XR - HW - 40, R1 - 60, XR + HW + 40, yh6 + 110)
    own_since("H", mark)

    # ============================================================ I THE MINUTES (line 11)
    mark = len(film.items)
    ih = min(400.0, fit(F.I_HEAD, 3400, "head", 0.02))
    yi1 = R0 + cap("head") * ih
    dw, dh = 3250.0, 2750.0
    dcy = yi1 + 200 + dh / 2
    qt = [t11_almost - 0.05, t11_further - 0.08, t11_further + 0.35, t11_further + 0.75, t11_approp - 0.08]
    qt[3] = max(qt[3], min(t11_likely - 0.1, qt[4] - 0.3))
    add(Minutes(XR, dcy, dw, dh, F.I_QUOTE, qt, t_in=L(11) - 0.35, rot=-0.8))
    ir = min(160.0, fit(F.I_REC, 3400, "labs", 0.04))
    yi2 = dcy + dh / 2 + 150 + cap("labs") * ir
    ij = min(400.0, fit(F.I_JUDGE, 3400, "head", 0.02))
    yi3 = yi2 + 250 + cap("head") * ij
    add(Type(XR, 0.0, [
        row(F.I_HEAD, yi1, ih, kind="lime", track=0.02, t=t11_min - 0.1, wipe=True),
        row(F.I_REC, yi2, ir, kind="mute", font="labs", track=0.04, t=L(11) - 0.1),
        row(F.I_JUDGE, yi3, ij, kind="gold", track=0.02, t=t11_likely - 0.05, wipe=True),
    ]))
    bI = (XR - HW - 40, R0 - 60, XR + HW + 40, yi3 + 110)
    own_since("I", mark)

    # ------------------------------------------------------------ the bench, the furnace and the light
    board = Ground()
    film.items[film.items.index(film.board)] = board
    film.board = board
    add(Furnace(XL - 300, R0 - 1150, 2600, 700))
    things = []
    for (x, y) in ((-4650, 5300), (4650, 8600), (-4650, 14300), (4650, 20300), (-4650, 21500), (4650, 26500),
                   (4650, 2400)):
        things.append(("crucible", x, y, 380 + 50 * jit(1, x + y)))
    for (x, y) in ((-5300, 9000), (5200, 14600), (-5300, 17600), (5200, -600)):
        things.append(("cupels", x, y, 3, 150))
    things.append(("bar", 3900, -1900, 1400, 300))
    add(Decor(things))
    ROSE = (255, 222, 204)
    panes = []
    for ry in (R0, R1, R2, R3, R4):
        for k in range(3):
            for j in range(2):
                panes.append((-6200 + j * 2300, ry - 800 + k * 1900, 2050, 1650, -0.35, ROSE, 0.75))
                panes.append((-1600 + j * 2300, ry + 200 + k * 1900, 2050, 1650, -0.35, ROSE, 0.6))
    glows = [(XL - 300, R0 - 700, 3600, 2400, (255, 214, 170))]
    add(Dawn(panes, glows))

    # ============================================================ camera
    lightA = mid(bA)
    frame(0.0, *bA, rot=-0.06, light=lightA, strength=0.2)
    frame(E(1) - 0.3, *sh(bA, 0.0, 20.0), rot=-0.04, k=1.02, light=lightA, strength=0.2)
    frame(L(2) + 0.35, *bB, rot=0.05, light=mid(bB))
    frame(E(2) + 0.02, *sh(bB, 0.0, 30.0), rot=0.03, k=1.015, light=mid(bB))
    frame(L(3) + 0.35, *bC, rot=-0.05, light=mid(bC))
    frame(E(3) + 0.02, *sh(bC, 0.0, 30.0), rot=-0.03, k=1.015, light=mid(bC))
    frame(L(4) + 0.35, *bD4, rot=0.04, light=mid(bD4))
    frame(E(4) + 0.02, *sh(bD4, 0.0, 30.0), rot=0.03, k=1.012, light=mid(bD4))
    frame(L(5) + 0.3, *bD5, rot=-0.04, light=mid(bD5))
    frame(E(5) + 0.02, *sh(bD5, 0.0, 30.0), rot=-0.03, k=1.012, light=mid(bD5))
    frame(L(6) + 0.35, *bE6, rot=0.05, light=mid(bE6))
    frame(E(6) + 0.02, *sh(bE6, 0.0, 15.0), rot=0.04, k=1.015, light=mid(bE6))
    frame(L(7) + 0.45, *sh(bE, 0.0, 20.0), rot=0.03, k=1.0, light=mid(bE))
    frame(E(7) + 0.02, *sh(bE, 0.0, 40.0), rot=0.02, k=1.025, light=mid(bE))
    frame(L(8) + 0.35, *bF, rot=-0.05, light=mid(bF))
    frame(E(8) + 0.02, *sh(bF, 0.0, 30.0), rot=-0.03, k=1.015, light=mid(bF))
    frame(L(9) + 0.35, *bG, rot=0.05, light=mid(bG))
    frame(E(9) + 0.02, *sh(bG, 0.0, 30.0), rot=0.03, k=1.015, light=mid(bG))
    frame(L(10) + 0.35, *bH, rot=-0.04, light=mid(bH))
    frame(E(10) + 0.02, *sh(bH, 0.0, 30.0), rot=-0.03, k=1.012, light=mid(bH))
    frame(L(11) + 0.35, *bI, rot=0.04, light=mid(bI))
    t_go = E(11) + 0.05
    frame(t_go, *sh(bI, 0.0, 30.0), rot=0.03, k=1.012, light=mid(bI))
    t_A = E(12) + 0.15
    bG2 = (-2780.0, -600.0, 2780.0, 5200.0)                     # the glide: a pull-back over the minutes and the hook
    t_g = (t_go + t_A) / 2
    frame(t_g, *bG2, rot=0.02, light=(0.0, 2300.0), strength=0.12, radius=0.85 * FH / 0.5)
    frame(t_A, *bA, rot=-0.06, light=lightA, strength=0.2)
    # away windows: a cluster is hidden until its line, and fades once the camera has gone
    leave = dict(A=[],
                 B=[(-10.0, L(2) - 0.5), (L(3) + 0.25, None)],
                 C=[(-10.0, L(3) - 0.5), (L(4) + 0.25, None)],
                 D=[(-10.0, L(4) - 0.5), (L(6) + 0.3, None)],
                 E=[(-10.0, L(6) - 0.5), (L(8) + 0.3, None)],
                 F=[(-10.0, L(8) - 0.5), (L(9) + 0.25, None)],
                 G=[(-10.0, L(9) - 0.5), (L(10) + 0.25, None)],
                 H=[(-10.0, L(10) - 0.5), (L(11) + 0.25, None)],
                 I=[(-10.0, L(11) - 0.5)])                     # off the frame-0 view: may stay to the end
    for key, items in owners.items():
        for it in items:
            it.away = leave[key]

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
    film.cue("impact", t2_three2 + 0.02, 0.10)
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
        if x["type"] not in ("whoosh", "boom", "riser", "stamp", "impact", "snip") and \
                any(-0.15 <= x["t"] - s0 <= 0.3 for s0 in starts if s0 > 0.5):
            g = min(g, 0.06)
        film.sfx.append(dict(x, gain=round(g, 3)))
    scrapes, lands = [], []
    for it in film.items:
        if isinstance(it, Type):
            for r in it.rows:
                if r.get("t") is not None and r["t"] > 0.2:
                    if r.get("font") == "fig":
                        lands.append(r["t"])
                    else:
                        scrapes.append((r["t"], r.get("wdur", 0.3) if r.get("wipe") else 0.12, r["size"],
                                        bool(r.get("wipe"))))
    film._sound = dict(sections=(L(2), L(4), L(6), L(9), L(11)), t_A=t_A, scrapes=scrapes, lands=lands,
                       cut=(t2_to - 0.1, t2_three2 - 0.02), weight=t8_added + 0.23, fill=t7_pay - 0.05,
                       tense=(L(3), E(3)), lesson=L(9))
    film._hits = dict(t0=0.0, l1=E(1) - 0.05, l2=E(2) - 0.05, l3=E(3) - 0.05, l4=E(4) - 0.05, l5=E(5) - 0.05,
                      l6=E(6) - 0.05, l7=E(7) - 0.05, l8=E(8) - 0.05, l9=E(9) - 0.05, l10=E(10) - 0.05,
                      l11=E(11) - 0.05, glide=t_g, loop=t_A, end=dur - 0.03)
    film._boxes = dict(A=bA, B=bB, C=bC, D4=bD4, D5=bD5, E=bE, F=bF, G=bG, H=bH, I=bI)
    film._timing_report = T.report()
    return film
