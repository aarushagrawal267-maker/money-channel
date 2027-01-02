"""197: HOW DMART MAKES MONEY: RS 4.81 PROFIT ON EVERY RS 100.  Vertical Short (1080x1920) on this film's own world,
THE CRATE FLOOR AT NIGHT: a retail distribution centre's picking floor seen from straight above at night. Power-floated
grey concrete with saw-cut joints and pallet-truck scuffs (make_board.py), yellow lane lines, cool high-bay light pools
over each cluster and dark between. Every word and figure is ROLLED ON in floor paint (white words, signal-yellow
figures) on the word that says it: a roller wipe, a wet sheen that dries; small print on white barcode crate labels;
the annual report's sentence on a clipboard (a recreation). No logo, store front, uniform colour or mascot; the crates
are generic ventilated plastic crates.

  TRUE SCALE  Rs 100 of sales = a 10 x 10 block of crates, 1 crate = Rs 1. Frame 0: 95.38 crates in natural plastic,
              the last 4.62 yellow plus a 0.19-crate yellow sliver of other income beside the block = Rs 4.81 kept.
              Lines 4-7 tint the costs in order on their words (facts.CUM, exact): 85.70 slate (goods), 2.02 blue
              (staff), 4.43 orange (other expenses), 1.59 violet (depreciation + finance), 1.63 red (tax). The days:
              floor calendars, 1 square = 1 day: 36 squares (stock) and 8 (trade payables).
  Layout (x right, y down, world px): column A at XA (the hook, the crate block and its list, the strategy D, the
  lesson F), column B at XB (sales and stores B, the days E); props in the aisle between.
Camera: A (frame 0) -> B1 -> B2 -> the block (lines 4-7) -> D -> E1 -> E2 -> F -> the whole floor -> home to A; the
last 0.5 s holds A's frame-0 key (the handheld wobble cancelled), so the last frame is the first.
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
BG = (16, 17, 19)
WHITE = (236, 236, 230)            # floor paint, white
YEL = (252, 201, 38)               # floor paint, signal yellow
LANE = (222, 178, 36)              # painted lane lines
INK = (22, 22, 24)                 # label ink
LABEL = (244, 244, 240)
NEUTRAL = (206, 210, 212)          # natural plastic crates
CRATE_RGB = dict(goods=(92, 106, 122), staff=(48, 112, 204), othx=(236, 128, 36), depfin=(140, 86, 196),
                 tax=(214, 52, 46), kept=YEL, oi=YEL)
DIM = (4, 5, 7)
XA, XB = 0.0, 6600.0
CW = 3300.0                        # a column's content width

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.085, 0.632
LEFT_F, RIGHT_F = 0.068, 0.865

# the crate block
PC = 330.0                         # crate pitch
CS = 306.0                         # crate size
BLK_W = F.GRID * PC - (PC - CS)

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


def mix(a, b, k):
    k = max(0.0, min(1.0, k))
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


def _corners(x, y, rot, x0, y0, x1, y1):
    a = math.radians(rot)
    ca, sa = math.cos(a), math.sin(a)
    return [(x + px * ca - py * sa, y + px * sa + py * ca) for px, py in ((x0, y0), (x1, y0), (x0, y1), (x1, y1))]


def text_box(text, x, y, size, font, align="left", track=0.0):
    w = mw(text, size, font, track)
    x0 = x - w / 2 if align == "center" else x - w if align == "right" else x
    return (x0, y - capy(size, font), x0 + w, y + 0.05 * size)


def tinted(rgb, a=1.0):
    p = skia.Paint(AntiAlias=True)
    p.setColorFilter(skia.ColorFilters.Blend(col(rgb), skia.BlendMode.kModulate))
    p.setAlphaf(max(0.0, min(1.0, a)))
    return p


# ------------------------------------------------------------------ items
class It(Item):
    """Item with AWAY windows: away = [(t_leave, t_back), ...]: hidden from t_leave (a 0.3 s fade) until t_back."""
    away = None

    def _wins(self):
        if not self.away:
            return []
        return [self.away] if isinstance(self.away, tuple) else list(self.away)

    def fade(self, t):
        k = 1.0 if self.t_out is None else 1 - ramp(t, self.t_out, 0.35)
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
        return t >= self.t_in - 0.01 and (self.t_out is None or t < self.t_out + 0.4)

    def text_rows(self, t):
        """[(text, corners in world px)] of the readable type on screen now (margin checks)."""
        return []


class Floor(Item):
    """The slab: tiled concrete, saw-cut joints every FLOOR_TILE, yellow lane lines."""
    z = -100

    def __init__(self, lanes, joints=BOARD.FLOOR_TILE):
        super().__init__(-5.0, None, None, False)
        self.lanes, self.joints = lanes, joints

    def draw(self, c, res, t):
        v = res.view
        c.drawRect(v, paint(BG, 1.0))
        c.save()
        c.clipRect(v)
        tile_rect(c, tex(res, "floor", BOARD.FLOOR_TEX), v, BOARD.FLOOR_TILE, None, ox=-900.0, oy=-700.0,
                  pad=pad_px(res))
        j = self.joints
        gx0 = math.floor((v.left() + 900) / j) * j - 900 + j * 0.5
        x = gx0
        while x < v.right():
            c.drawRect(skia.Rect.MakeLTRB(x - 7, v.top(), x + 7, v.bottom()), paint((70, 72, 76), 0.9))
            c.drawRect(skia.Rect.MakeLTRB(x + 7, v.top(), x + 12, v.bottom()), paint((196, 198, 200), 0.35))
            x += j
        gy0 = math.floor((v.top() + 700) / j) * j - 700 + j * 0.5
        y = gy0
        while y < v.bottom():
            c.drawRect(skia.Rect.MakeLTRB(v.left(), y - 7, v.right(), y + 7), paint((70, 72, 76), 0.9))
            c.drawRect(skia.Rect.MakeLTRB(v.left(), y + 7, v.right(), y + 12), paint((196, 198, 200), 0.35))
            y += j
        for (x0, x1, y0, y1) in self.lanes:
            r = skia.Rect.MakeLTRB(x0, y0, x1, y1)
            if not skia.Rect.Intersects(r, v):
                continue
            c.saveLayer(r.makeOutset(20, 20), None)
            c.drawRect(r, paint(LANE, 0.88))
            m = skia.Paint()
            m.setBlendMode(skia.BlendMode.kDstIn)
            tile_rect(c, tex(res, "wear", 512), r.makeOutset(20, 20), 1500.0, m, ox=x0 * 0.3, pad=0.0)
            c.restore()
        c.restore()


class Paint(It):
    """Words and figures in floor paint: a roller wipes them on left to right at t_on, wet and glossy at first, then
    dry. Before t_on, an optional placeholder (ph) shows as a thin unpainted stencil outline (never a wrong figure)."""
    z = 30

    def __init__(self, text, x, y, size, t_on=-5.0, rgb=WHITE, font="paint", align="center", track=0.02, dur=0.32,
                 ph=None, ph_t=None, rot=0.0, t_out=None, pulses=()):
        t0 = min(t_on, ph_t) if (ph is not None and ph_t is not None) else t_on
        super().__init__(t0 - 0.01, t_out, None, t_on > 0.2)
        self.text, self.x, self.y, self.size, self.t_on, self.rgb = text, x, y, size, t_on, rgb
        self.font, self.align, self.track, self.dur, self.rot = font, align, track, dur, rot
        self.ph, self.ph_t = ph, ph_t
        self.pulses = tuple(pulses)
        self.w = mw(text, size, font, track)

    def box(self):
        return text_box(self.text, self.x, self.y, self.size, self.font, self.align, self.track)

    def bounds(self, res):
        x0, y0, x1, y1 = self.box()
        return skia.Rect.MakeLTRB(x0 - 300, y0 - 300, x1 + 300, y1 + 300)

    def cues(self):
        return [("paint", self.t_on, 0.5, {"size": self.size, "w": self.w})] if self.t_on > 0.2 else []

    def text_rows(self, t):
        if t < self.t_on + self.dur * 0.6 or self.fade(t) < 0.5:
            if self.ph is not None and self.ph_t is not None and self.ph_t <= t < self.t_on and self.fade(t) > 0.5:
                x0, y0, x1, y1 = text_box(self.ph, self.x, self.y, self.size, self.font, self.align, self.track)
                return [(self.ph, _corners(self.x, self.y, self.rot, x0 - self.x, y0 - self.y, x1 - self.x,
                                           y1 - self.y))]
            return []
        x0, y0, x1, y1 = self.box()
        return [(self.text, _corners(self.x, self.y, self.rot, x0 - self.x, y0 - self.y, x1 - self.x, y1 - self.y))]

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        s = self.size
        c.save()
        if self.rot:
            c.translate(self.x, self.y)
            c.rotate(self.rot)
            c.translate(-self.x, -self.y)
        if t < self.t_on:
            if self.ph is not None and self.ph_t is not None and t >= self.ph_t:
                k = ramp(t, self.ph_t, 0.3) * a
                p = paint(WHITE, 0.55 * k, stroke=max(6.0, s * 0.018))
                p.setStrokeCap(skia.Paint.kButt_Cap)
                dtext(c, res, self.ph, self.x, self.y, s, self.font, p, self.track, self.align)
            c.restore()
            return
        x0, y0, x1, y1 = self.box()
        u = ramp(t, self.t_on, self.dur)
        k = ease_in_out(u)
        r = skia.Rect.MakeLTRB(x0 - 0.12 * s, y0 - 0.22 * s, x1 + 0.12 * s, y1 + 0.25 * s)
        edge = r.left() + (r.right() - r.left()) * k
        c.save()
        c.clipRect(skia.Rect.MakeLTRB(r.left(), r.top(), edge, r.bottom()))
        c.saveLayer(r, None)
        dtext(c, res, self.text, self.x, self.y, s, self.font, paint(self.rgb, 0.95), self.track, self.align)
        m = skia.Paint()
        m.setBlendMode(skia.BlendMode.kDstIn)
        tile_rect(c, tex(res, "wear", 512), r, 1300.0, m, ox=self.x * 0.31, oy=self.y * 0.17, pad=0.0)
        c.restore()
        # wet sheen for a moment after the roller passes
        wet = 1 - ramp(t, self.t_on + self.dur, 1.1)
        if wet > 0.01:
            dtext(c, res, self.text, self.x, self.y, s, self.font, paint((255, 255, 255), 0.32 * wet * a), self.track,
                  self.align)
        for tp in self.pulses:
            if tp <= t < tp + 1.0:
                g = math.sin(min(1.0, (t - tp) / 1.0) * math.pi)
                dtext(c, res, self.text, self.x, self.y, s, self.font, paint(self.rgb, 0.5 * g * a, blur=s * 0.08),
                      self.track, self.align)
        c.restore()
        if u < 1.0:                                              # the roller's wet edge
            c.drawRect(skia.Rect.MakeLTRB(edge - 0.05 * s, r.top(), edge + 0.02 * s, r.bottom()),
                       paint((255, 255, 255), 0.35 * a, blur=s * 0.03))
        c.restore()


class Label(It):
    """A white barcode label stuck on the floor or a crate: lines of type left-aligned, a barcode at the right end.
    (x, y) = top-left; it pops on at t_in. style 'sticker' = a yellow warning sticker with black type."""
    z = 40

    def __init__(self, lines, x, y, size, t_in=-5.0, rot=0.0, t_out=None, style="label", barcode=True, w=None,
                 align="left"):
        super().__init__(t_in, t_out, None, t_in > 0.2)
        self.lines, self.x, self.y, self.size, self.rot, self.style = lines, x, y, size, rot, style
        self.barcode = barcode and style == "label"
        self.pad = size * 0.45
        self.lh = size * 1.18
        tw = max(mw(ln, size, "lab", 0.01) for ln in lines)
        self.bw = size * 1.6 if self.barcode else 0.0
        self.w = w or (tw + 2 * self.pad + self.bw + (self.pad * 0.6 if self.barcode else 0))
        self.h = 2 * self.pad + capy(size, "lab") + (len(lines) - 1) * self.lh
        if align == "right":
            self.x -= self.w
        elif align == "center":
            self.x -= self.w / 2

    def rect(self):
        return skia.Rect.MakeXYWH(self.x, self.y, self.w, self.h)

    def bounds(self, res):
        return self.rect().makeOutset(300, 300)

    def cues(self):
        return [("label", self.t_in, 0.35, {})] if self.t_in > 0.2 else []

    def rows(self):
        out = []
        y = self.y + self.pad + capy(self.size, "lab")
        for ln in self.lines:
            out.append((ln, self.x + self.pad, y))
            y += self.lh
        return out

    def text_rows(self, t):
        if t < self.t_in + 0.2 or self.fade(t) < 0.5:
            return []
        cx, cy = self.x + self.w / 2, self.y + self.h / 2
        out = []
        for ln, x, y in self.rows():
            w = mw(ln, self.size, "lab", 0.01)
            out.append((ln, _corners(cx, cy, self.rot, x - cx, y - capy(self.size, "lab") - cy, x + w - cx,
                                     y + 0.05 * self.size - cy)))
        return out

    def draw(self, c, res, t):
        u = ramp(t, self.t_in, 0.2)
        a = self.fade(t) * min(1.0, u * 1.6)
        if a <= 0.01:
            return
        sc = 1 + 0.08 * (1 - ease_out_cubic(u))
        cx, cy = self.x + self.w / 2, self.y + self.h / 2
        c.save()
        c.translate(cx, cy)
        c.rotate(self.rot)
        c.scale(sc, sc)
        c.translate(-cx, -cy)
        r = self.rect()
        soft_shadow(c, res, r, 0.5 * a, dx=14, dy=22, grow=0.02)
        rr = skia.RRect.MakeRectXY(r, self.size * 0.12, self.size * 0.12)
        if self.style == "sticker":
            c.drawRRect(rr, paint(YEL, a))
            ri = r.makeInset(self.size * 0.12, self.size * 0.12)
            c.drawRRect(skia.RRect.MakeRectXY(ri, self.size * 0.08, self.size * 0.08),
                        paint(INK, a, stroke=self.size * 0.07))
            ink = INK
        else:
            c.saveLayer(r.makeOutset(4, 4), None)
            c.drawRRect(rr, paint(LABEL, 1.0))
            m = skia.Paint()
            m.setBlendMode(skia.BlendMode.kModulate)
            tile_rect(c, tex(res, "paper", 256), r, 700.0, m, pad=0.0)
            c.restore()
            if a < 0.999:
                c.drawRRect(rr, paint(BG, 1 - a))
            ink = INK
            if self.barcode:
                bx1 = r.right() - self.pad * 0.8
                bx0 = bx1 - self.bw
                by0, by1 = r.top() + self.pad * 0.7, r.bottom() - self.pad * 0.7
                x = bx0
                k = 0
                while x < bx1:
                    wv = self.size * (0.035 + 0.05 * (0.5 + 0.5 * jit(k, 3)))
                    if jit(k, 9) > -0.2:
                        c.drawRect(skia.Rect.MakeLTRB(x, by0, min(bx1, x + wv), by1), paint(ink, 0.9 * a))
                    x += wv + self.size * 0.04
                    k += 1
        for ln, x, y in self.rows():
            dtext(c, res, ln, x, y, self.size, "lab", paint(ink, 0.95 * a), 0.01)
        c.restore()


def crate_row_col(i):
    return i // F.GRID, i % F.GRID


class Crates(It):
    """The block: 100 crates, 1 crate = Rs 1, row by row from the top-left. Each crate is drawn in its group's colour
    (part crates split at the exact fraction); a group takes its colour on its word (a fast sweep), and everything but
    the kept crates goes back to natural plastic at t_reset (so the last frame is the first). The 0.19-crate sliver of
    other income sits beside the last crate."""
    z = 20

    def __init__(self, x0, y0, t_key, sweep, t_reset, pulses=(), outline=(), oi_pulse=(), whole=None):
        super().__init__(-5.0, None, None, True)
        self.whole = whole
        self.x0, self.y0 = x0, y0
        self.t_key, self.sweep, self.t_reset = t_key, sweep, t_reset
        self.pulses, self.outline, self.oi_pulse = tuple(pulses), tuple(outline), tuple(oi_pulse)
        self.segs = [(k, a, b) for k, a, b in F.CUM]

    def crate_rect(self, i):
        r, cc = crate_row_col(i)
        x = self.x0 + cc * PC
        y = self.y0 + r * PC
        return skia.Rect.MakeXYWH(x, y, CS, CS)

    def sliver_rect(self):
        r = self.crate_rect(F.CRATES - 1)
        return skia.Rect.MakeXYWH(r.right() + (PC - CS), r.top(), CS * F.KEPT_OI, CS)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, self.y0 - 200, self.x0 + BLK_W + 500, self.y0 + BLK_W + 250)

    def cues(self):
        out = []
        for k, t in self.t_key.items():
            if k != "kept" and t > 0.2:
                out.append(("crates", t, 0.45, {"n": sum(1 for kk, a, b in self.segs if kk == k)}))
        return out

    def group_rects(self, key):
        """Rectangles (one per row touched) covering a group's crates."""
        out = []
        for k, a, b in self.segs:
            if k != key:
                continue
            x = a
            while x < b - 1e-9:
                row = int(x // F.GRID)
                end = min(b, (row + 1) * F.GRID)
                c0, c1 = x - row * F.GRID, end - row * F.GRID
                xl = self.x0 + math.floor(c0) * PC + (c0 - math.floor(c0)) * CS
                xr = self.x0 + (math.ceil(c1) - 1) * PC + (c1 - (math.ceil(c1) - 1)) * CS if c1 > 0 else xl
                out.append(skia.Rect.MakeLTRB(xl, self.y0 + row * PC, xr, self.y0 + row * PC + CS))
                x = end
        return out

    def colour(self, key, i, t):
        if key == "kept":
            return YEL
        t0 = self.t_key.get(key)
        if t0 is None:
            return NEUTRAL
        n_before = sum(1 for k, a, b in self.segs if k == key and a <= i)
        first = next(int(a) for k, a, b in self.segs if k == key)
        last = next(int(math.ceil(b)) for k, a, b in self.segs if k == key)
        span = max(1, last - first)
        ts = t0 + self.sweep.get(key, 0.3) * (i - first) / span
        k_on = ease_in_out(ramp(t, ts, 0.22))
        if self.t_reset is not None:
            tr = self.t_reset + 0.45 * (F.CRATES - 1 - i) / (F.CRATES - 1)
            k_on *= 1 - ease_in_out(ramp(t, tr, 0.25))
        return mix(NEUTRAL, CRATE_RGB[key], k_on)

    def flash(self, key, i, t):
        t0 = self.t_key.get(key)
        if t0 is None or key == "kept":
            return 0.0
        first = next(int(a) for k, a, b in self.segs if k == key)
        last = next(int(math.ceil(b)) for k, a, b in self.segs if k == key)
        ts = t0 + self.sweep.get(key, 0.3) * (i - first) / max(1, last - first)
        u = t - ts
        return max(0.0, 1 - abs(u - 0.08) / 0.18) if -0.1 < u < 0.3 else 0.0

    def draw(self, c, res, t):
        img = tex(res, "crate", 512)
        sh = tex(res, "rshadow", 256)
        ps = skia.Paint(AntiAlias=True)
        ps.setColorFilter(skia.ColorFilters.Blend(col((0, 0, 0)), skia.BlendMode.kSrcIn))
        ps.setAlphaf(0.55)
        v = res.view
        for i in range(F.CRATES):
            r = self.crate_rect(i)
            if not skia.Rect.Intersects(r.makeOutset(80, 80), v):
                continue
            c.drawImageRect(sh, r.makeOffset(16, 26).makeOutset(34, 40), SAMPLING, ps)
        sr = self.sliver_rect()
        c.drawImageRect(sh, sr.makeOffset(12, 22).makeOutset(20, 36), SAMPLING, ps)
        src_full = skia.Rect.MakeWH(img.width(), img.height())
        for i in range(F.CRATES):
            r = self.crate_rect(i)
            if not skia.Rect.Intersects(r, v):
                continue
            for k, a, b in self.segs:
                lo, hi = max(a, i), min(b, i + 1)
                if hi <= lo + 1e-9:
                    continue
                rgb = self.colour(k, i, t)
                cl = skia.Rect.MakeLTRB(r.left() + (lo - i) * CS, r.top() - 2, r.left() + (hi - i) * CS, r.bottom() + 2)
                c.save()
                c.clipRect(cl)
                c.drawImageRect(img, src_full, r, SAMPLING, tinted(rgb))
                fl = self.flash(k, i, t)
                if fl > 0:
                    c.drawRRect(skia.RRect.MakeRectXY(r, CS * 0.07, CS * 0.07), paint((255, 255, 255), 0.35 * fl))
                c.restore()
                if lo > i + 1e-9:                                   # a split crate: a thin seam at the exact fraction
                    x = r.left() + (lo - i) * CS
                    c.drawRect(skia.Rect.MakeLTRB(x - 3, r.top() + 6, x + 3, r.bottom() - 6), paint(INK, 0.55))
        # the sliver of other income: the left 0.19 of a yellow crate
        c.save()
        c.clipRect(sr)
        full = skia.Rect.MakeXYWH(sr.left(), sr.top(), CS, CS)
        c.drawImageRect(img, src_full, full, SAMPLING, tinted(YEL))
        c.restore()
        # pulses on the kept crates (frame 0 'kept', line 7) and the sliver
        glow = 0.0
        for tp in self.pulses:
            if tp <= t < tp + 1.1:
                glow = max(glow, math.sin(min(1.0, (t - tp) / 1.1) * math.pi))
        if glow > 0.01:
            for rr in self.group_rects("kept") + [sr]:
                c.drawRRect(skia.RRect.MakeRectXY(rr.makeOutset(10, 10), 30, 30),
                            paint((255, 236, 150), 0.55 * glow, stroke=22, blur=10))
        g2 = 0.0
        for tp in self.oi_pulse:
            if tp <= t < tp + 1.1:
                g2 = max(g2, math.sin(min(1.0, (t - tp) / 1.1) * math.pi))
        if g2 > 0.01:
            c.drawRRect(skia.RRect.MakeRectXY(sr.makeOutset(14, 14), 20, 20),
                        paint((255, 244, 180), 0.8 * g2, stroke=18, blur=6))
        if self.whole and self.whole[0] <= t < self.whole[1] + 0.3:     # line 1: all 100 crates = Rs 100
            k = ramp(t, self.whole[0], 0.25) * (1 - ramp(t, self.whole[1], 0.3))
            rr = skia.Rect.MakeLTRB(self.x0, self.y0, self.x0 + BLK_W, self.y0 + BLK_W).makeOutset(40, 40)
            c.drawRRect(skia.RRect.MakeRectXY(rr, 40, 40), paint(WHITE, 0.9 * k, stroke=20))
        # a white outline round the group being named (for a second)
        for key, t0, t1 in self.outline:
            if t0 <= t < t1 + 0.3:
                k = ramp(t, t0, 0.2) * (1 - ramp(t, t1, 0.3))
                for rr in self.group_rects(key):
                    c.drawRRect(skia.RRect.MakeRectXY(rr.makeOutset(14, 14), 26, 26),
                                paint(WHITE, 0.9 * k, stroke=16))


class Chip(It):
    """A small crate (legend swatch) that drops in with its list row."""
    z = 25

    def __init__(self, x, y, s, rgb, t_in, t_out=None, frac=1.0):
        super().__init__(t_in, t_out, None, False)
        self.x, self.y, self.s, self.rgb, self.frac = x, y, s, rgb, frac

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 100, self.y - 100, self.s + 200, self.s + 200)

    def draw(self, c, res, t):
        u = ramp(t, self.t_in, 0.22)
        a = self.fade(t) * min(1.0, u * 2)
        if a <= 0.01:
            return
        img = tex(res, "crate", 512)
        sc = 1 + 0.15 * (1 - ease_out_cubic(u))
        r = skia.Rect.MakeXYWH(self.x, self.y, self.s, self.s)
        c.save()
        c.translate(r.centerX(), r.centerY())
        c.scale(sc, sc)
        c.translate(-r.centerX(), -r.centerY())
        if self.frac < 1.0:                                      # a part crate: the rest as a dashed outline
            c.drawRRect(skia.RRect.MakeRectXY(r.makeInset(8, 8), self.s * 0.07, self.s * 0.07),
                        paint(WHITE, 0.45 * a, stroke=7))
            rs = skia.Rect.MakeLTRB(r.left(), r.top(), r.left() + self.s * self.frac, r.bottom())
            soft_shadow(c, res, rs, 0.5 * a, dx=8, dy=14, grow=0.02)
            c.drawRRect(skia.RRect.MakeRectXY(rs, 10, 10), paint(self.rgb, a))
            c.restore()
            return
        soft_shadow(c, res, r, 0.5 * a, dx=10, dy=16, grow=0.02)
        c.drawImageRect(img, skia.Rect.MakeWH(img.width(), img.height()), r, SAMPLING, tinted(self.rgb, a))
        c.restore()


class Dots(It):
    """500 painted dots, 1 dot = 1 store, appearing row by row over dur from t_on."""
    z = 22

    def __init__(self, x0, y0, cols, rows, pitch, r, t_on, dur, rgb=YEL):
        super().__init__(t_on - 0.01, None, None, True)
        self.x0, self.y0, self.cols, self.rows, self.pitch, self.r = x0, y0, cols, rows, pitch, r
        self.t_on, self.dur, self.rgb = t_on, dur, rgb

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x0 - 200, self.y0 - 200, self.cols * self.pitch + 400,
                                  self.rows * self.pitch + 400)

    def cues(self):
        return [("dots", self.t_on, 0.4, {"dur": self.dur})]

    def draw(self, c, res, t):
        a = self.fade(t)
        n = self.cols * self.rows
        shown = n * ease_in_out(ramp(t, self.t_on, self.dur))
        if shown <= 0 or a <= 0.01:
            return
        p = paint(self.rgb, 0.93 * a)
        pw = paint((255, 255, 255), 0.35 * a)
        for i in range(int(math.ceil(shown))):
            rr, cc = divmod(i, self.cols)
            k = min(1.0, shown - i)
            x = self.x0 + (cc + 0.5) * self.pitch
            y = self.y0 + (rr + 0.5) * self.pitch
            c.drawCircle(x, y, self.r * (0.6 + 0.4 * k), p)
            if shown - i < 12:
                c.drawCircle(x, y, self.r * 0.9, pw)


class Calendar(It):
    """A floor calendar in white paint: 7 columns, rows of day squares; n squares fill one by one from t_fill to
    t_done (1 square = 1 day)."""
    z = 22

    def __init__(self, x0, y0, cell, rows, n, t_in, t_fill, t_done, rgb, gap=26.0):
        super().__init__(t_in, None, None, True)
        self.x0, self.y0, self.cell, self.rows, self.n = x0, y0, cell, rows, n
        self.t_fill, self.t_done, self.rgb, self.gap = t_fill, t_done, rgb, gap

    def width(self):
        return 7 * self.cell + 6 * self.gap

    def height(self):
        return self.rows * self.cell + (self.rows - 1) * self.gap

    def cell_rect(self, i):
        rr, cc = divmod(i, 7)
        return skia.Rect.MakeXYWH(self.x0 + cc * (self.cell + self.gap), self.y0 + rr * (self.cell + self.gap),
                                  self.cell, self.cell)

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x0 - 200, self.y0 - 200, self.width() + 400, self.height() + 400)

    def cues(self):
        return [("tick", self.t_fill, 0.3, {"n": self.n, "dur": self.t_done - self.t_fill})]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0.01:
            return
        po = paint(WHITE, 0.75 * a, stroke=14)
        for i in range(self.n):
            r = self.cell_rect(i)
            c.drawRect(r, po)
        shown = self.n * ramp(t, self.t_fill, max(0.05, self.t_done - self.t_fill))
        for i in range(int(math.ceil(shown))):
            k = min(1.0, shown - i)
            r = self.cell_rect(i).makeInset(18, 18)
            c.drawRect(r, paint(self.rgb, 0.92 * a * k))
            if shown - i < 1.5:
                c.drawRect(r, paint((255, 255, 255), 0.4 * a * k))


def wrap_words(text, size, font, width):
    words = text.split(" ")
    lines, cur = [], []
    for w_ in words:
        if cur and mw(" ".join(cur + [w_]), size, font) > width:
            lines.append(cur)
            cur = [w_]
        else:
            cur.append(w_)
    if cur:
        lines.append(cur)
    return lines


class Clipboard(It):
    """A hardboard clipboard with a steel clip holding one typed page: the report's own sentence (a recreation),
    quoted exactly, two phrases highlighted in yellow marker on their words."""
    z = 35

    def __init__(self, x, y, w, h, quote, src, hi, t_in, size, rot=0.0, t_out=None):
        super().__init__(t_in, t_out, None, t_in > 0.2)
        self.x, self.y, self.w, self.h, self.quote, self.src, self.hi = x, y, w, h, quote, src, hi
        self.rot, self.size = rot, size
        m = w * 0.075
        self.page = skia.Rect.MakeLTRB(x + m, y + h * 0.11, x + w - m, y + h - m)
        self.lh = size * 1.38
        self.lines = wrap_words(quote, size, "quote", self.page.width() - 2 * size * 0.9)

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 300, self.y - 300, self.w + 600, self.h + 600)

    def cues(self):
        return [("board", self.t_in, 0.45, {})] + [("marker", t0, 0.4, {}) for _, t0 in self.hi]

    def layout(self):
        """[(word, x, y_baseline, width)] for every word on the page, and the source line's position."""
        out = []
        p = self.page
        y = p.top() + self.size * 1.5 + capy(self.size, "quote")
        sp = mw(" ", self.size, "quote")
        for ln in self.lines:
            x = p.left() + self.size * 0.9
            for w_ in ln:
                ww = mw(w_, self.size, "quote")
                out.append((w_, x, y, ww))
                x += ww + sp
            y += self.lh
        return out, (p.left() + self.size * 0.9, y + self.size * 0.5)

    def phrase_boxes(self, phrase):
        words, _ = self.layout()
        toks = [w_ for w_, *_r in words]
        ph = phrase.split(" ")
        for i in range(len(toks) - len(ph) + 1):
            if [t_.strip("\u2026,.") for t_ in toks[i:i + len(ph)]] == ph:
                seg = words[i:i + len(ph)]
                rows = {}
                for w_, x, y, ww in seg:
                    rows.setdefault(y, []).append((x, ww))
                return [(min(x for x, _ in v), max(x + ww for x, ww in v), y) for y, v in sorted(rows.items())]
        raise ValueError(phrase)

    def text_rows(self, t):
        if t < self.t_in + 0.3 or self.fade(t) < 0.5:
            return []
        words, (sx, sy) = self.layout()
        rows = {}
        for w_, x, y, ww in words:
            rows.setdefault(y, []).append((w_, x, ww))
        cx, cy = self.x + self.w / 2, self.y + self.h / 2
        out = []
        for y, v in sorted(rows.items()):
            x0, x1 = v[0][1], v[-1][1] + v[-1][2]
            out.append((" ".join(w_ for w_, _, _ in v), _corners(cx, cy, self.rot, x0 - cx, y - capy(self.size, "quote")
                                                                  - cy, x1 - cx, y + 0.2 * self.size - cy)))
        ss = self.size * 0.62
        w = mw(self.src, ss, "lab", 0.02)
        out.append((self.src, _corners(cx, cy, self.rot, sx - cx, sy - capy(ss, "lab") - cy, sx + w - cx, sy - cy)))
        return out

    def draw(self, c, res, t):
        u = ramp(t, self.t_in, 0.35)
        a = self.fade(t) * min(1.0, u * 2)
        if a <= 0.01:
            return
        dy = (1 - ease_out_cubic(u)) * 160
        cx, cy = self.x + self.w / 2, self.y + self.h / 2
        c.save()
        c.translate(cx, cy + dy)
        c.rotate(self.rot)
        c.translate(-cx, -cy)
        b = skia.Rect.MakeXYWH(self.x, self.y, self.w, self.h)
        soft_shadow(c, res, b, 0.7 * a, dx=40, dy=70, grow=0.04)
        rb = skia.RRect.MakeRectXY(b, self.w * 0.03, self.w * 0.03)
        c.saveLayer(b.makeOutset(4, 4), None)
        c.drawRRect(rb, paint((134, 96, 60), 1.0))
        m = skia.Paint()
        m.setBlendMode(skia.BlendMode.kModulate)
        tile_rect(c, tex(res, "board", 512), b, 1600.0, m, pad=0.0)
        c.restore()
        p = self.page
        soft_shadow(c, res, p, 0.45 * a, dx=10, dy=16, grow=0.01)
        c.saveLayer(p.makeOutset(4, 4), None)
        c.drawRect(p, paint((246, 245, 240), 1.0))
        m = skia.Paint()
        m.setBlendMode(skia.BlendMode.kModulate)
        tile_rect(c, tex(res, "paper", 256), p, 800.0, m, pad=0.0)
        c.restore()
        # marker highlights (under the type)
        for phrase, t0 in self.hi:
            if t < t0:
                continue
            boxes = self.phrase_boxes(phrase)
            total = sum(x1 - x0 for x0, x1, _ in boxes)
            done = total * ease_in_out(ramp(t, t0, 0.55))
            hp = paint((255, 224, 40), 0.62 * a)
            hp.setBlendMode(skia.BlendMode.kMultiply)
            for x0, x1, y in boxes:
                seg = min(done, x1 - x0)
                if seg <= 0:
                    break
                c.drawRect(skia.Rect.MakeLTRB(x0 - 14, y - capy(self.size, "quote") * 1.18, x0 + seg + 14,
                                              y + self.size * 0.2), hp)
                done -= (x1 - x0)
        words, (sx, sy) = self.layout()
        for w_, x, y, ww in words:
            dtext(c, res, w_, x, y, self.size, "quote", paint(INK, 0.95 * a))
        ss = self.size * 0.62
        dtext(c, res, self.src, sx, sy, ss, "lab", paint((90, 90, 92), 0.95 * a), 0.02)
        # the steel clip
        cw, ch = self.w * 0.36, self.h * 0.085
        clip = skia.Rect.MakeXYWH(cx - cw / 2, self.y + self.h * 0.035, cw, ch)
        soft_shadow(c, res, clip, 0.6 * a, dx=12, dy=22, grow=0.03)
        c.drawRRect(skia.RRect.MakeRectXY(clip, ch * 0.3, ch * 0.3),
                    lin(0, clip.top(), 0, clip.bottom(), [(214, 218, 222), (150, 154, 160), (110, 114, 120)]))
        c.drawRRect(skia.RRect.MakeRectXY(clip.makeInset(ch * 0.18, ch * 0.3), ch * 0.2, ch * 0.2),
                    paint((90, 94, 100), 0.8 * a, stroke=8))
        c.restore()


class Stack(It):
    """Props in the aisle: a stack of empty natural crates (drawn as crates with a slight offset per level)."""
    z = 12

    def __init__(self, x, y, levels=3, rgb=NEUTRAL, rot=0.0):
        super().__init__(-5.0, None, None, False)
        self.x, self.y, self.levels, self.rgb, self.rot = x, y, levels, rgb, rot

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 300, self.y - 300, CS + 600, CS + 600)

    def draw(self, c, res, t):
        img = tex(res, "crate", 512)
        full = skia.Rect.MakeWH(img.width(), img.height())
        c.save()
        c.translate(self.x + CS / 2, self.y + CS / 2)
        c.rotate(self.rot)
        c.translate(-CS / 2, -CS / 2)
        for lv in range(self.levels):
            r = skia.Rect.MakeXYWH(-lv * 10, -lv * 16, CS, CS)
            soft_shadow(c, res, r, 0.55, dx=18 + lv * 8, dy=28 + lv * 10, grow=0.03)
            c.drawImageRect(img, full, r, SAMPLING, tinted(mix(self.rgb, (255, 255, 255), 0.06 * lv)))
        c.restore()


class PalletJack(It):
    """A plain yellow hand pallet truck, seen from above (prop)."""
    z = 12

    def __init__(self, x, y, rot=0.0):
        super().__init__(-5.0, None, None, False)
        self.x, self.y, self.rot = x, y, rot

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 1400, self.y - 1400, 2800, 2800)

    def draw(self, c, res, t):
        c.save()
        c.translate(self.x, self.y)
        c.rotate(self.rot)
        fw, fl, gap = 170.0, 1150.0, 190.0
        body = skia.Rect.MakeXYWH(-fw - gap / 2, -fl, 2 * fw + gap, 260)
        for sx in (-1, 1):
            r = skia.Rect.MakeXYWH(sx * (gap / 2 + fw / 2) - fw / 2, -fl, fw, fl)
            soft_shadow(c, res, r, 0.55, dx=20, dy=30, grow=0.03)
            c.drawRRect(skia.RRect.MakeRectXY(r, 30, 30), lin(r.left(), 0, r.right(), 0,
                                                              [(206, 160, 30), (246, 196, 44), (196, 150, 26)]))
        soft_shadow(c, res, body, 0.55, dx=20, dy=30, grow=0.03)
        c.drawRRect(skia.RRect.MakeRectXY(body, 40, 40), paint((236, 186, 36), 1.0))
        c.drawCircle(0, -fl + 130, 95, paint((40, 40, 42), 1.0))
        hp = skia.Path()
        hp.moveTo(0, -fl + 130)
        hp.lineTo(0, -fl - 620)
        c.drawPath(hp, paint((0, 0, 0), 0.4, stroke=64, blur=14))
        c.drawPath(hp, paint((52, 52, 56), 1.0, stroke=52))
        hr = skia.Rect.MakeXYWH(-170, -fl - 700, 340, 120)
        c.drawRRect(skia.RRect.MakeRectXY(hr, 60, 60), paint((30, 30, 32), 1.0))
        c.restore()


class Light(Item):
    """The hall at night: everything multiplied down to a cool dark, a cool white pool under each high-bay lamp."""
    z = 50

    def __init__(self, pools, ambient=(58, 62, 72)):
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
            m = skia.Matrix()
            m.setScaleTranslate(rx, ry, x, y)
            g = skia.GradientShader.MakeRadial(skia.Point(0, 0), 1.0,
                                               [col((255, 255, 255), int(255 * k)), col((246, 250, 255), int(236 * k)),
                                                col((170, 180, 200), int(110 * k)), col((120, 130, 150), 0)],
                                               [0.0, 0.55, 0.82, 1.0], skia.TileMode.kClamp, 0, m)
            p = skia.Paint(AntiAlias=True)
            p.setShader(g)
            p.setBlendMode(skia.BlendMode.kLighten)
            c.drawRect(skia.Rect.MakeLTRB(x - rx, y - ry, x + rx, y + ry), p)
        c.restore()


class Spot(Item):
    """The spotlight, drawn UNDER the caption band and the fixed lines: keys (t, x, y, radius, strength)."""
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
    """Bottom: from y down, the floor in deep shade (opaque: nothing behind the captions). Top: a solid dark band."""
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
        c.drawRect(r, paint(BG, 1.0))
        c.save()
        c.clipRect(r)
        c.setMatrix(m)
        tile_rect(c, tex(res, "floor", BOARD.FLOOR_TEX), res.view, BOARD.FLOOR_TILE, None, ox=-900.0, oy=-700.0,
                  pad=pad_px(res))
        c.restore()
        mp = paint((30, 32, 36), 1.0)
        mp.setBlendMode(skia.BlendMode.kMultiply)
        c.drawRect(r, mp)
        if not self.top:
            c.drawRect(r, lin(0, y0, 0, Hh, [(0, 0, 0, 30), (0, 0, 0, 80), (0, 0, 0, 130)], [0.0, 0.4, 1.0]))
        mk = lin(0, y0, 0, y1, [(0, 0, 0, 0), (0, 0, 0, 255)])
        mk.setBlendMode(skia.BlendMode.kDstIn)
        mk.setAntiAlias(False)
        c.drawRect(skia.Rect.MakeLTRB(0, min(y0, y1) - 2, W, max(y0, y1)), mk)
        c.restore()
        c.restore()


class Disclaimer(Item):
    """The fixed lines just under the scene, all film long, in light type on the shaded floor."""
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
            dtext(c, res, s, x, y, fs, "labs", paint((238, 238, 232), 0.96), 0.02, "center")
        c.restore()


# ------------------------------------------------------------------ the film
def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    BOARD.make()
    look = dict(board="charcoal.png", bg=BG, grade=(0.99, 1.0, 1.02), grain=0.016, glow=0.16, vignette=0.34,
                curve=0.12, dim=DIM)
    film = Film(dur, fps=30, look=look)
    film.items = [it for it in film.items if it is not film.board]
    kit.use_look("night")
    film.fade_in, film.fade_out = 0.0, 0.0                       # the last frame IS the first frame
    film.room_tone = []
    add = film.add
    film._frames = []
    spot_keys = []

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.3, zmax=1.6, radius=None):
        zw, zh = (RIGHT_F - LEFT_F) * FW / (x1 - x0), (BOT_F - TOP_F) * FH / (y1 - y0)
        z = min(zmax, zw, zh) * k
        film._frames.append((round(t, 2), round(zw, 3), round(zh, 3)))
        cx = (x0 + x1) / 2 + (0.5 - (LEFT_F + RIGHT_F) / 2) * FW / z
        cy = (y0 + y1) / 2 + (0.5 - (TOP_F + BOT_F) / 2) * FH / z
        film.cam(t, cx, cy, z, rot)
        lx, ly = light or ((x0 + x1) / 2, (y0 + y1) / 2)
        spot_keys.append((t, lx, ly, radius or 0.9 * FH / z, strength))
        return z

    # ------------------------------------------------------------ word times
    w1 = dict(four=W(1, "Four"), hundred=W(1, "hundred"), kept=W(1, "kept."))
    w2 = dict(year=W(2, "year"), march=W(2, "March"), sales=W(2, "sales"), sixty=W(2, "sixty-seven"),
              crore=W(2, "crore"))
    w3 = dict(ended=W(3, "ended"), five=W(3, "five"), stores=W(3, "stores."))
    w4 = dict(eighty=W(4, "eighty-five"), paid=W(4, "paid"), goods=W(4, "goods."))
    w5 = dict(staff=W(5, "Staff,"), two=W(5, "two"), other=W(5, "Other"), four=W(5, "four"))
    w6 = dict(dep=W(6, "Depreciation"), one=W(6, "one"), tax=W(6, "Tax,"), one2=W(6, "one", 1))
    w7 = dict(other=W(7, "other"), four=W(7, "four"), left=W(7, "left."))
    w8 = dict(calls=W(8, "calls"), every=W(8, "Every"), price=W(8, "Price."))
    w9 = dict(low=W(9, "Low"), buying=W(9, "buying"), costs=W(9, "costs,"), special=W(9, "special"))
    w10 = dict(stock=W(10, "Goods"), th=W(10, "thirty-six"), days=W(10, "days."))
    w11 = dict(year=W(11, "year-end,"), owed=W(11, "owed"), eight=W(11, "eight"), purch=W(11, "purchases."))
    w12 = dict(dm=W(12, "DMart's"), show=W(12, "show"), thin=W(12, "thin"), big=W(12, "big"), money=W(12, "money"),
               turns=W(12, "turns"), fast=W(12, "fast."))

    t_A = dur - 0.55                                             # the glide home lands on frame 0
    t_reset = t_A - 1.0                                          # the block returns to frame 0's colours

    pools = []
    lanes = []

    # ============================================================ A  THE HOOK (frame 0; line 1) + the block (4-7)
    yA0 = 0.0
    q_s = min(640.0, fit(F.A_Q[1], CW + 150, "paint", 0.02))
    yq1 = yA0 + capy(q_s, "paint")
    yq2 = yq1 + 170 + capy(q_s, "paint")
    A_q = [add(Paint(F.A_Q[0], XA, yq1, q_s, -5.0)), add(Paint(F.A_Q[1], XA, yq2, q_s, -5.0))]
    # Rs 4.81 on the left, PER Rs 100 / OF SALES stacked to its right
    per1, per2 = F.A_PER.split(" OF ")
    per2 = "OF " + per2
    p_s = 330.0
    wp = max(mw(per1, p_s, "paint", 0.03), mw(per2, p_s, "paint", 0.03))
    n_s = min(1400.0, fit(F.A_NUM, CW + 40 - wp - 130, "paint", 0.01))
    wn = mw(F.A_NUM, n_s, "paint", 0.01)
    xl = XA - (wn + 130 + wp) / 2
    y_num = yq2 + 250 + capy(n_s, "paint")
    numA = add(Paint(F.A_NUM, xl, y_num, n_s, -5.0, rgb=YEL, track=0.01, align="left", pulses=(w1["kept"] - 0.1,)))
    xp = xl + wn + 130
    perA = [add(Paint(per1, xp, y_num - capy(n_s, "paint") + capy(p_s, "paint") + 40, p_s, -5.0, align="left",
                      track=0.03)),
            add(Paint(per2, xp, y_num - capy(n_s, "paint") + 2 * capy(p_s, "paint") + 160, p_s, -5.0, align="left",
                      track=0.03))]
    y_per = y_num
    yB = y_per + 320                                              # the block's top
    bx0 = XA - BLK_W / 2
    key_s = 210.0
    t_key = {"goods": w4["eighty"] - 0.08, "staff": w5["staff"] - 0.05, "othx": w5["other"] - 0.05,
             "depfin": w6["dep"] - 0.05, "tax": w6["tax"] - 0.05}
    sweep = {"goods": 0.85, "staff": 0.12, "othx": 0.2, "depfin": 0.12, "tax": 0.12}
    outline = [("staff", w5["staff"] - 0.05, w5["other"] - 0.2), ("othx", w5["other"] - 0.05, E(5) + 0.1),
               ("depfin", w6["dep"] - 0.05, w6["tax"] - 0.2), ("tax", w6["tax"] - 0.05, E(6) + 0.1),
               ("kept", w7["four"] - 0.05, E(7) + 0.3)]
    crates = add(Crates(bx0, yB, t_key, sweep, t_reset, pulses=(w1["kept"] - 0.1, w7["four"] - 0.05),
                        outline=outline, oi_pulse=(w7["other"] - 0.05,), whole=(w1["hundred"] - 0.1, w1["kept"] - 0.3)))
    yB_end = yB + BLK_W
    keyA = add(Label([F.A_KEY], XA + BLK_W / 2, yB_end + 110, key_s, -5.0, align="right", barcode=True))
    yA_end = yB_end + 110 + keyA.h
    bA = (XA - CW / 2 - 40, yA0 - 60, XA + CW / 2 + 40, yA_end + 20)
    pools += [(XA, (yA0 + yB) / 2, 3400, 2400, 0.95), (XA, yB + BLK_W / 2, 3300, 2700, 1.0)]

    # the list under the block (lines 4-7)
    yL0 = yA_end + 170
    row_h = 400.0
    lab_s, val_s = 235.0, 300.0
    chip = 240.0
    rows_t = {"goods": w4["eighty"] - 0.05, "staff": w5["two"] - 0.05, "othx": w5["four"] - 0.05,
              "depfin": w6["one"] - 0.05, "tax": w6["one2"] - 0.05, "oi": w7["other"] - 0.05,
              "kept": w7["four"] - 0.05}
    list_items = []
    lx0, lx1 = XA - CW / 2, XA + CW / 2
    for j, (key, lab, val) in enumerate(F.C_ROWS):
        yr = yL0 + j * row_h
        t_r = rows_t[key]
        base = yr + chip / 2 + capy(lab_s, "lab") / 2
        kept = key == "kept"
        list_items.append(add(Chip(lx0, yr, chip, CRATE_RGB[key], t_r, frac=(F.KEPT_OI if key == "oi" else 1.0))))
        list_items.append(add(Paint(lab, lx0 + chip + 90, base, lab_s * (1.12 if kept else 1.0), t_r,
                                    font=("paint" if kept else "lab"), align="left", track=0.03, dur=0.25,
                                    rgb=(YEL if kept else WHITE))))
        vs = val_s * (1.3 if kept else 1.0)
        list_items.append(add(Paint(val, lx1, base + (capy(vs, "paint") - capy(lab_s, "lab")) / 2, vs,
                                    t_r + 0.08, rgb=YEL, align="right", track=0.01, dur=0.22)))
    yL_end = yL0 + (len(F.C_ROWS) - 1) * row_h + chip
    rnd = add(Label([F.C_ROUNDED], lx0, yB_end + 110, 200, w4["eighty"] + 0.35, style="sticker", rot=-2.0))
    rnd_note = add(Label([F.C_ROUND_NOTE, F.C_SRC], lx0, yL_end + 120, 170, w4["goods"] + 0.15))
    list_items += [rnd, rnd_note]
    yC_end = yL_end + 120 + rnd_note.h
    pools += [(XA, (yL0 + yC_end) / 2, 3200, 2200, 0.9)]

    # ============================================================ B  SALES AND STORES (lines 2, 3) - column B
    yB1 = y_num - 2300
    h_s = min(340.0, fit(F.B_HEAD, CW, "paint", 0.03))
    y_h = yB1 + capy(h_s, "paint")
    B_head = add(Paint(F.B_HEAD, XB, y_h, h_s, L(2) + 0.45, track=0.03))
    fy_s = min(250.0, fit(F.B_FY, CW - 100, "lab", 0.03))
    y_fy = y_h + 150 + capy(fy_s, "lab")
    add(Paint(F.B_FY, XB, y_fy, fy_s, w2["march"] - 0.05, font="lab", track=0.03))
    num_txt, num_cr = F.B_NUM.split(" ")
    bn_s = min(1150.0, fit(num_txt, CW - 100, "paint", 0.01))
    y_bn = y_fy + 240 + capy(bn_s, "paint")
    numB = add(Paint(num_txt, XB, y_bn, bn_s, w2["sixty"] - 0.05, rgb=YEL, track=0.01, ph=F.qmarks(num_txt),
                     ph_t=L(2) - 0.2))
    cr_s = 420.0
    y_cr = y_bn + 170 + capy(cr_s, "paint")
    add(Paint(num_cr, XB, y_cr, cr_s, w2["crore"] - 0.05, rgb=YEL, track=0.06, ph=num_cr, ph_t=L(2) - 0.2))
    tagB = add(Label(F.B_TAG, XB, y_cr + 190, 200, w2["sales"] + 0.25, align="center"))
    yB1_end = y_cr + 190 + tagB.h
    bB1 = (XB - CW / 2 - 40, yB1 - 60, XB + CW / 2 + 40, yB1_end + 30)
    pools += [(XB, (yB1 + yB1_end) / 2, 3300, 2600, 0.95)]

    yB2 = yB1_end + 900
    s5_s = 1150.0
    y_5 = yB2 + capy(s5_s, "paint")
    st_s = min(330.0, fit(F.B_STORES_SUB, CW - 200, "paint", 0.03))
    w5_ = mw(F.B_STORES, s5_s, "paint", 0.01)
    add(Paint(F.B_STORES, XB, y_5, s5_s, w3["five"] - 0.05, rgb=YEL, track=0.01, ph=F.qmarks(F.B_STORES),
              ph_t=L(3) - 0.2))
    y_st = y_5 + 170 + capy(st_s, "paint")
    add(Paint(F.B_STORES_SUB, XB, y_st, st_s, L(3) + 0.35, track=0.03))
    d_cols, d_rows, d_p = 25, 20, 128.0
    assert d_cols * d_rows == F.STORES
    dx0 = XB - d_cols * d_p / 2
    dy0 = y_st + 230
    add(Dots(dx0, dy0, d_cols, d_rows, d_p, 44.0, w3["five"] + 0.05, 1.1))
    tagB2 = add(Label([F.B_DOTS, F.B_STORES_SRC], XB, dy0 + d_rows * d_p + 150, 190, w3["five"] + 0.3,
                      align="center"))
    yB2_end = dy0 + d_rows * d_p + 150 + tagB2.h
    bB2 = (XB - CW / 2 - 40, yB2 - 60, XB + CW / 2 + 40, yB2_end + 30)
    pools += [(XB, (yB2 + yB2_end) / 2, 3300, 2800, 0.95)]

    # ============================================================ D  THE STRATEGY (lines 8, 9) - column A
    yD0 = yC_end + 1500
    e_s = min(900.0, fit(F.D_BIG, CW - 200, "paint", 0.03))
    y_e = yD0 + capy(e_s, "paint")
    D_txt = [add(Paint(F.D_BIG, XA, y_e, e_s, w8["every"] - 0.08, track=0.03, dur=0.45))]
    ds_s = min(240.0, fit(F.D_SUB, CW - 300, "lab", 0.03))
    y_ds = y_e + 170 + capy(ds_s, "lab")
    D_txt.append(add(Paint(F.D_SUB, XA, y_ds, ds_s, w8["every"] + 0.5, font="lab", track=0.03)))
    cb_w = CW + 60
    q_size = 196.0
    cb_tmp = Clipboard(XA - cb_w / 2, y_ds + 230, cb_w, 100.0, F.D_QUOTE, F.D_QUOTE_SRC, [], 0.0, q_size)
    words_, (sx_, sy_) = cb_tmp.layout()
    cb_h = (sy_ + q_size * 1.2 - cb_tmp.y) + cb_w * 0.075 + 60
    board = add(Clipboard(XA - cb_w / 2, y_ds + 230, cb_w, cb_h, F.D_QUOTE, F.D_QUOTE_SRC,
                          [(F.D_HI1, w9["buying"] - 0.05), (F.D_HI2, w9["special"] - 0.05)], L(8) + 0.25, q_size,
                          rot=-0.6))
    yD_end = y_ds + 230 + cb_h
    bD = (XA - CW / 2 - 60, yD0 - 60, XA + CW / 2 + 60, yD_end + 40)
    pools += [(XA, (yD0 + yD_end) / 2, 3400, 3000, 0.95)]

    # ============================================================ E  THE DAYS (lines 10, 11) - column B
    yE1 = yB2_end + 2600
    eh_s = min(300.0, fit(F.E1_HEAD, CW - 100, "paint", 0.03))
    y_eh = yE1 + capy(eh_s, "paint")
    add(Paint(F.E1_HEAD, XB, y_eh, eh_s, L(10) + 0.35, track=0.03))
    cell = 380.0
    cal1 = Calendar(0, 0, cell, 6, F.N_INV_SQ, 0, 0, 0, CRATE_RGB["goods"])
    cal_w = cal1.width()
    c1y = y_eh + 200
    cal1 = add(Calendar(XB - cal_w / 2, c1y, cell, 6, F.N_INV_SQ, L(10) + 0.1, w10["stock"] + 0.1,
                        w10["th"] - 0.05, (120, 136, 156)))
    en_s = 700.0
    # the figure sits in the empty squares of the last row (36 = 5 weeks + 1 day)
    y_en = c1y + 5 * (cell + 26) + cell / 2 + capy(en_s, "paint") / 2 - 20
    add(Paint(F.E1_NUM, XB + cal_w / 2 - 40, y_en, en_s, w10["th"] - 0.05, rgb=YEL, align="right", track=0.01,
              ph=F.qmarks(F.E1_NUM), ph_t=L(10) + 0.1))
    how_s = min(170.0, fit(F.E1_HOW, CW - 250, "lab", 0.01))
    how1 = add(Label([F.E1_HOW], XB, c1y + cal1.height() + 140, how_s, L(10) + 0.6, align="center"))
    yE1_end = c1y + cal1.height() + 140 + how1.h
    bE1 = (XB - CW / 2 - 40, yE1 - 60, XB + CW / 2 + 40, yE1_end + 30)
    pools += [(XB, (yE1 + yE1_end) / 2, 3300, 3000, 0.95)]

    yE2 = yE1_end + 1400
    y_eh2 = yE2 + capy(eh_s, "paint")
    add(Paint(F.E2_HEAD, XB, y_eh2, min(eh_s, fit(F.E2_HEAD, CW - 100, "paint", 0.03)), L(11) + 0.25, track=0.03))
    c2y = y_eh2 + 200
    cal2 = add(Calendar(XB - cal_w / 2, c2y, cell, 2, F.N_PAY_SQ, L(11) + 0.1, w11["owed"], w11["eight"] - 0.05,
                        CRATE_RGB["staff"]))
    add(Paint(F.E2_NUM, XB + cal_w / 2 - 40, c2y + (cell + 26) + cell / 2 + capy(en_s, "paint") / 2 - 20, en_s,
              w11["eight"] - 0.05, rgb=YEL, align="right", track=0.01, ph=F.qmarks(F.E2_NUM), ph_t=L(11) + 0.1))
    how2 = add(Label([F.E2_HOW], XB, c2y + cal2.height() + 140, how_s, L(11) + 0.6, align="center"))
    key_e = add(Label([F.E_KEY], XB, c2y + cal2.height() + 140 + how2.h + 60, how_s, L(11) + 0.9,
                      align="center", barcode=False))
    yE2_end = c2y + cal2.height() + 140 + how2.h + 60 + key_e.h
    bE2 = (XB - CW / 2 - 40, yE2 - 60, XB + CW / 2 + 40, yE2_end + 30)
    pools += [(XB, (yE2 + yE2_end) / 2, 3300, 2400, 0.95)]

    # ============================================================ F  THE LESSON (line 12) - column A, bottom
    yF0 = yD_end + 1500
    fl_s = min(700.0, fit(F.F_LESSON[1], CW - 100, "paint", 0.02))
    y_f1 = yF0 + capy(fl_s, "paint")
    add(Paint(F.F_LESSON[0], XA, y_f1, fl_s, w12["thin"] - 0.05, track=0.02))
    y_f2 = y_f1 + 200 + capy(fl_s, "paint")
    add(Paint(F.F_LESSON[1], XA, y_f2, fl_s, w12["turns"] - 0.05, rgb=YEL, track=0.02))
    fs_s = min(230.0, fit(F.F_SUB, CW - 300, "lab", 0.03))
    tagF = add(Label([F.F_SUB], XA, y_f2 + 220, fs_s, w12["dm"] + 0.1, align="center", barcode=False))
    yF_end = y_f2 + 220 + tagF.h
    bF = (XA - CW / 2 - 40, yF0 - 60, XA + CW / 2 + 40, yF_end + 30)
    pools += [(XA, (yF0 + yF_end) / 2, 3300, 2400, 0.95)]

    # ------------------------------------------------------------ the floor, props, light
    lanes += [(XA - CW / 2 - 520, XA - CW / 2 - 440, yA0 - 3000, yF_end + 3000),
              (XA + CW / 2 + 820, XA + CW / 2 + 900, yA0 - 3000, yF_end + 3000),
              (XB - CW / 2 - 520, XB - CW / 2 - 440, yA0 - 3000, yF_end + 3000),
              (XB + CW / 2 + 820, XB + CW / 2 + 900, yA0 - 3000, yF_end + 3000)]
    add(Floor(lanes))
    mid = (XA + CW / 2 + 900 + XB - CW / 2 - 520) / 2
    for (x, y, lv, rt) in ((mid - 380, yB - 300, 3, 4.0), (mid + 60, yB + 200, 2, -6.0), (mid - 300, yL0 + 900, 4, 2.0),
                           (mid - 200, yD0 + 1200, 2, -3.0), (mid + 100, yE1 + 2600, 3, 5.0),
                           (XA - CW / 2 - 1500, yB + 800, 3, -4.0), (XB + CW / 2 + 1500, yB2 + 1200, 2, 3.0)):
        add(Stack(x, y, lv, rot=rt))
    add(PalletJack(mid + 150, yF0 - 400, rot=18.0))
    add(Light(pools))

    # ============================================================ camera
    fr = frame
    DR = 0.985                                                     # a slow pull-out drift (never past the margins)
    z0 = fr(0.0, *bA, rot=-0.15, strength=0.22)
    fr(L(2) - 0.3, *bA, k=DR, rot=-0.05, strength=0.22)
    fr(L(2) + 0.55, *bB1, rot=0.25, strength=0.3)
    fr(E(2) + 0.05, *bB1, k=DR, rot=0.15, strength=0.3)
    fr(L(3) + 0.45, *bB2, rot=-0.2, strength=0.3)
    fr(E(3) + 0.1, *bB2, k=DR, rot=-0.1, strength=0.3)
    # the block and the list (lines 4-7)
    blk = (XA - CW / 2 - 40, yB - 120, XA + CW / 2 + 40, yL0 + chip + 60)
    fr(L(4) + 0.5, *blk, rot=0.2, strength=0.3)
    fr(E(4), *blk, k=DR, rot=0.1, strength=0.3)
    low = (XA - CW / 2 - 40, yB + 7 * PC - 70, XA + CW / 2 + 180, yL0 + 3 * row_h + 60)
    fr(L(5) + 0.35, *low, rot=-0.1, strength=0.24)
    fr(E(5), *low, k=DR, rot=-0.05, strength=0.24)
    low2 = (XA - CW / 2 - 40, yB + 8 * PC - 70, XA + CW / 2 + 180, yL0 + 5 * row_h + 60)
    fr(L(6) + 0.3, *low2, rot=-0.2, strength=0.24)
    fr(E(6), *low2, k=DR, rot=-0.1, strength=0.24)
    low3 = (XA - CW / 2 - 40, yB + 8 * PC - 70, XA + CW / 2 + 180, yC_end + 40)
    fr(L(7) + 0.3, *low3, rot=0.1, strength=0.24)
    fr(E(7) + 0.1, *low3, k=DR, rot=0.15, strength=0.24)
    # the strategy
    fr(L(8) + 0.55, *bD, rot=-0.2, strength=0.3)
    fr(E(8) + 0.05, *bD, k=DR, rot=-0.15, strength=0.3)
    quote_box = (XA - CW / 2 - 20, board.page.top() - 80, XA + CW / 2 + 20, board.page.bottom() + 60)
    fr(L(9) + 0.35, *quote_box, rot=-0.4, strength=0.32)
    fr(E(9) + 0.1, *quote_box, k=DR, rot=-0.3, strength=0.32)
    # the days
    fr(L(10) + 0.5, *bE1, rot=0.2, strength=0.3)
    fr(E(10) + 0.05, *bE1, k=DR, rot=0.1, strength=0.3)
    fr(L(11) + 0.45, *bE2, rot=-0.15, strength=0.3)
    fr(E(11) + 0.05, *bE2, k=DR, rot=-0.1, strength=0.3)
    # the lesson, then a swoop out over the whole floor and home to frame 0
    fr(L(12) + 0.45, *bF, rot=0.1, strength=0.3)
    t_hold = E(12) - 0.05
    fr(t_hold, *bF, k=DR, rot=0.05, strength=0.3)
    whole = (XA - CW / 2 - 600, yA0 - 400, XB + CW / 2 + 600, yF_end + 400)
    t_whole = (t_hold + t_A) / 2
    fr(t_whole, *whole, rot=0.0, strength=0.05, radius=40000)
    t_glide = t_hold
    fr(t_A, *bA, rot=-0.15, strength=0.22)

    # old clusters' type leaves while the camera works elsewhere; the list goes before the glide home
    for it in list_items:
        it.t_out = t_reset - 0.1
    for it in A_q + [numA, keyA] + perA:
        it.away = (L(4) - 0.2, t_whole - 0.2)
    for it in D_txt:                                              # the quote close-up would cut them at the top
        it.away = (L(9) - 0.05, t_whole - 0.2)

    # the loop: hold frame 0's key for the last 0.5 s with the handheld wobble cancelled
    def wob(t):
        hx = 7 * math.sin(t * 0.83 + 1.3) + 4 * math.sin(t * 1.71 + 0.2) + 2.5 * math.sin(t * 3.3)
        hy = 6 * math.sin(t * 0.67 + 2.1) + 3.5 * math.sin(t * 1.93 + 1.1) + 2 * math.sin(t * 2.9 + 0.5)
        hr = 0.12 * math.sin(t * 0.51 + 0.4) + 0.05 * math.sin(t * 1.37)
        return hx, hy, hr
    k0 = [k for k in film.cam_keys if k[0] == 0.0][0]
    w0 = wob(0.0)
    n0 = int(math.ceil((dur - 0.5) * 30))
    hold = [m / 30 for m in range(n0, int(math.floor(dur * 30)) + 1)] + [dur]
    assert t_glide < t_A < hold[0] - 0.02, ("no room for the loop", t_glide, t_A, hold[0])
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
    snd = dict(paint=[], label=[], crates=[], dots=[], tick=[], board=[], marker=[])
    for x in cues:
        if x["type"] in ("whoosh", "boom", "riser", "impact"):
            film.sfx.append(dict(x, gain=round(x["gain"], 3)))
        elif x["type"] in snd:
            snd[x["type"]].append({k: v for k, v in x.items() if k != "type"})
    film._sound = dict(snd, t_A=t_A, glide=t_glide, reset=t_reset, lesson=L(12),
                       sections=(L(2), L(4), L(8), L(10), L(12)),
                       subs=(w2["sixty"], w3["five"], w4["eighty"], w7["four"], w10["th"], w11["eight"]),
                       kept=(w1["kept"] - 0.1, w7["four"] - 0.05))
    film._hits = dict(t0=0.0, **{f"l{i}": E(i) - 0.05 for i in range(1, 13)}, glide=t_glide, loop=t_A, end=dur - 0.03)
    film._boxes = dict(A=bA, B1=bB1, B2=bB2, blk=blk, low=low, low2=low2, low3=low3, D=bD, quote=quote_box, E1=bE1,
                       E2=bE2, F=bF, whole=whole)
    film._timing_report = T.report()
    film._z0 = z0
    return film
