"""190: SOCIAL SECURITY TAX LIMIT 2027: IT STOPS AT $192,300.  Vertical Short (1080x1920) on this film's own world,
THE NEON BENCH AT NIGHT: a neon sign-maker's workbench seen from straight above after hours. A scratched black steel
top with scorch marks (make_board.py), sheets of kraft pattern paper taped down with masking tape, and on them every
word and figure bent in glass: a tube strikes on (a flicker, then a steady glow that lights the paper around it) on
the word that says it. Unlit glass is the placeholder ($???,??? until the figure is spoken); masking-tape strips in
black carry the small print and sources. Neon red = Social Security's 6.2%, blue = Medicare's 1.45%, violet = the
extra 0.9% withheld above $200,000, warm white = the words. Props: a ribbon burner with a row of blue gas flames,
spare glass, electrodes and wires to an unbranded transformer. No brand, logo or real pay stub is drawn.

  TRUE SCALE  the EXAMPLE year ($1,000,000 in 52 equal weekly paychecks) is four rows of 13 weeks, 1 week = W_WK world
              px; three tubes per row. The red tube is lit for the first 9.9996 weeks only ($192,300 / $1,000,000 =
              19.23% of the year's length) and dark glass for the other 42; blue runs all 52 weeks; violet from week
              10.4 ($200,000) to 52.
  Layout (x right, y down, world px): two columns of pattern sheets, right XR = +2300, left XL = -2300.
      top row:     D the pay stub (left; line 10)          A the hook (right; frame 0, line 1)
      bottom row:  C the year, to scale (left; lines 4-9)  B the rate and the maximum (right; lines 2, 3)
Camera: A (frame 0) -> down to B -> across to C -> up to D -> across home to A (the loop); the last 0.5 s holds A's
frame-0 key (the handheld wobble cancelled), so the last frame is the first.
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
BG = (12, 12, 14)
KRAFT = (150, 112, 74)             # pattern paper
TAPE = (228, 214, 174)             # masking tape
TAPE_INK = (26, 24, 28)            # black marker / print on tape
MARKER = (30, 26, 24)              # the pattern lines on the kraft
WHITE_N = (255, 236, 218)          # warm white neon
RED_N = (255, 46, 30)              # Social Security
BLUE_N = (64, 140, 255)            # Medicare
VIOLET_N = (190, 96, 255)          # the extra 0.9%
GLASS = (168, 170, 178)            # unlit glass
DIM = (4, 4, 6)
XL, XR = BOARD.XL, BOARD.XR
CW = 3300.0                        # a column's content width
x0R, x1R = XR - CW / 2, XR + CW / 2
x0L, x1L = XL - CW / 2, XL + CW / 2

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.085, 0.632
LEFT_F, RIGHT_F = 0.068, 0.865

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


_PATHS = {}


def text_path(text, size, font="neon", track=0.0):
    """Glyph outlines of text as one path, left end of the baseline at (0, 0); cached."""
    key = (text, round(size, 2), font, track)
    if key not in _PATHS:
        f = skia.Font(tf(font), size)
        g = f.textToGlyphs(text)
        ws = f.getWidths(g)
        p = skia.Path()
        x = 0.0
        for gi, w in zip(g, ws):
            gp = f.getPath(gi)
            if gp is not None and not gp.isEmpty():
                gp.offset(x, 0)
                p.addPath(gp)
            x += w + track * size
        _PATHS[key] = (p, x - track * size)
    return _PATHS[key]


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
    return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))


def jit(seed, k):
    v = math.sin(seed * 12.9898 + k * 78.233) * 43758.5453
    return 2 * (v - math.floor(v)) - 1


def pad_px(res):
    return 2.5 / max(1e-6, res.screen_scale)


def soft_shadow(c, res, r, a, dx=18.0, dy=34.0, grow=0.05):
    p = skia.Paint(AntiAlias=True)
    p.setAlphaf(max(0.0, min(1.0, a)))
    p.setColorFilter(skia.ColorFilters.Blend(col((0, 0, 0)), skia.BlendMode.kSrcIn))
    g = max(r.width(), r.height()) * grow + 30
    c.drawImageRect(tex(res, "rshadow", 256), r.makeOffset(dx, dy).makeOutset(g * 0.6, g), SAMPLING, p)


def modulate(c, res, name, full, rect, tw_, ox=0.0, oy=0.0):
    """Multiply what is already in the current layer by a texture (alpha kept)."""
    m = skia.Paint()
    m.setBlendMode(skia.BlendMode.kModulate)
    c.save()
    c.clipRect(rect)
    c.saveLayer(rect, m)
    tile_rect(c, tex(res, name, full), rect, tw_, None, ox=ox, oy=oy, pad=pad_px(res))
    c.restore()
    c.restore()


def blur_paint(rgb, a, sigma, plus=True, style=None):
    p = skia.Paint(AntiAlias=True, Color=col(rgb, 255 * max(0.0, min(1.0, a))))
    if sigma > 0:
        p.setMaskFilter(skia.MaskFilter.MakeBlur(style or skia.kNormal_BlurStyle, sigma))
    if plus:
        p.setBlendMode(skia.BlendMode.kPlus)
    return p


def glow_stroke(rgb, a, sigma, width):
    p = blur_paint(rgb, a, sigma)
    p.setStyle(skia.Paint.kStroke_Style)
    p.setStrokeWidth(width)
    p.setStrokeCap(skia.Paint.kRound_Cap)
    return p


def strike(u, seed=1):
    """Neon striking: brightness 0..1 for u seconds after the switch (a flicker, then steady with a faint hum)."""
    if u < 0:
        return 0.0
    seq = [(0.035, 0.85), (0.07, 0.12), (0.10, 1.0), (0.125, 0.35), (0.16, 1.0)]
    for tt, b in seq:
        if u < tt:
            return b
    return 0.985 + 0.015 * math.sin(u * 37.0 + seed)


# ------------------------------------------------------------------ items
class It(Item):
    """Item with AWAY windows: away = [(t_leave, t_back), ...]: hidden from t_leave (a 0.3 s fade) until t_back."""
    away = None
    group = None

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
        """[(text, corners in world px)] of the readable type on screen now (rule-5 and margin checks)."""
        return []


def _corners(x, y, rot, x0, y0, x1, y1):
    a = math.radians(rot)
    ca, sa = math.cos(a), math.sin(a)
    return [(x + px * ca - py * sa, y + px * sa + py * ca) for px, py in ((x0, y0), (x1, y0), (x0, y1), (x1, y1))]


class Bench(Item):
    z = -100

    def __init__(self):
        super().__init__(-5.0, None, None, False)

    def draw(self, c, res, t):
        draw_bench(c, res, res.view)


def draw_bench(c, res, v):
    c.drawRect(v, paint(BG, 1.0))
    c.save()
    c.clipRect(v)
    tile_rect(c, tex(res, "bench", BOARD.BENCH_TEX), v, BOARD.BENCH_TILE, None, ox=-BOARD.BENCH_TILE / 2, oy=0.0,
              pad=pad_px(res))
    c.restore()


class Sheet(Item):
    """A sheet of kraft pattern paper taped to the bench (a strip of masking tape over each corner)."""
    z = 10

    def __init__(self, x0, y0, x1, y1, rot=0.0, seed=1):
        super().__init__(-5.0, None, None, False)
        self.r = skia.Rect.MakeLTRB(x0, y0, x1, y1)
        self.rot, self.seed = rot, seed
        self.cx, self.cy = (x0 + x1) / 2, (y0 + y1) / 2

    def bounds(self, res):
        return self.r.makeOutset(500, 500)

    def draw(self, c, res, t):
        r = self.r.makeOffset(-self.cx, -self.cy)
        c.save()
        c.translate(self.cx, self.cy)
        c.rotate(self.rot)
        soft_shadow(c, res, r, 0.55, dx=20, dy=30, grow=0.01)
        pth = skia.Path()
        n = 26
        pts = []
        for side in range(4):
            for i in range(n):
                u = i / n
                if side == 0:
                    x, y = r.left() + r.width() * u, r.top()
                elif side == 1:
                    x, y = r.right(), r.top() + r.height() * u
                elif side == 2:
                    x, y = r.right() - r.width() * u, r.bottom()
                else:
                    x, y = r.left(), r.bottom() - r.height() * u
                d = 6 * jit(self.seed, side * 100 + i)
                pts.append((x + (d if side in (1, 3) else 0), y + (d if side in (0, 2) else 0)))
        pth.moveTo(*pts[0])
        for p in pts[1:]:
            pth.lineTo(*p)
        pth.close()
        lay = skia.Paint()
        c.saveLayer(r.makeOutset(20, 20), lay)
        c.drawPath(pth, paint(KRAFT, 1.0))
        modulate(c, res, "kraft", 1024, r.makeOutset(20, 20), 2400.0, ox=self.cx * 0.31, oy=self.cy * 0.27)
        mk = skia.Paint()
        mk.setBlendMode(skia.BlendMode.kDstIn)
        c.drawPath(pth, mk)
        c.restore()
        # masking tape over the corners
        for i, (cx, cy, ang) in enumerate(((r.left(), r.top(), -40), (r.right(), r.top(), 40),
                                           (r.right(), r.bottom(), -40), (r.left(), r.bottom(), 40))):
            draw_tape_strip(c, res, cx, cy, 520, 150, ang + 6 * jit(self.seed, i), self.seed * 10 + i)
        c.restore()


def tape_outline(w, h, seed):
    """A strip of masking tape centred at (0, 0): straight long edges, torn ends."""
    pth = skia.Path()
    n = 7
    pth.moveTo(-w / 2, -h / 2)
    pth.lineTo(w / 2, -h / 2)
    for i in range(1, n):
        pth.lineTo(w / 2 + 14 * jit(seed, i), -h / 2 + h * i / n)
    pth.lineTo(w / 2, h / 2)
    pth.lineTo(-w / 2, h / 2)
    for i in range(1, n):
        pth.lineTo(-w / 2 + 14 * jit(seed + 7, i), h / 2 - h * i / n)
    pth.close()
    return pth


def draw_tape_strip(c, res, x, y, w, h, rot, seed, a=1.0, fill=TAPE):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    r = skia.Rect.MakeLTRB(-w / 2, -h / 2, w / 2, h / 2)
    pth = tape_outline(w, h, seed)
    sh = skia.Path(pth)
    sh.offset(6, 10)
    c.drawPath(sh, paint((0, 0, 0), 0.25 * a, blur=10))
    lay = skia.Paint()
    lay.setAlphaf(a)
    c.saveLayer(r.makeOutset(20, 20), lay)
    c.drawPath(pth, paint(fill, 0.93))
    modulate(c, res, "tape", 256, r.makeOutset(20, 20), 300.0, ox=x * 0.3, oy=y * 0.3)
    mk = skia.Paint()
    mk.setBlendMode(skia.BlendMode.kDstIn)
    c.drawPath(pth, mk)
    c.restore()
    c.restore()


class Tape(It):
    """A masking-tape label with rows of black type (first row bold): unrolled from the left at t_in.
    x, y = the strip's centre. rows = [(text, size, bold)]."""
    z = 30

    def __init__(self, rows, x, y, t_in=-5.0, rot=0.0, padx=120.0, pady=70.0, gap=60.0, align="center", ink=TAPE_INK,
                 t_out=None, away=None, fill=TAPE, dur=0.22, z=None, group=None):
        super().__init__(t_in, t_out, z, True)
        self.rows, self.x, self.y, self.rot, self.ink, self.away, self.fill, self.dur = rows, x, y, rot, ink, away, fill, dur
        self.align, self.group = align, group
        self.gap = gap
        self.tw = max(mw(s, sz, "tapeb" if b else "tape", 0.03) for s, sz, b in rows)
        self.w = self.tw + 2 * padx
        self.h = sum(capy(sz, "tapeb" if b else "tape") for s, sz, b in rows) + gap * (len(rows) - 1) + 2 * pady
        self.pady = pady
        self.seed = int(abs(x * 0.37 + y * 0.11)) % 997

    def bounds(self, res):
        m = max(self.w, self.h) * 0.05 + 100
        return skia.Rect.MakeXYWH(self.x - self.w / 2 - m, self.y - self.h / 2 - m, self.w + 2 * m, self.h + 2 * m)

    def cues(self):
        return [("tape", self.t_in, 0.1, {})] if self.t_in > 0.2 else []

    def _layout(self):
        out = []
        y = -self.h / 2 + self.pady
        for s, sz, b in self.rows:
            font = "tapeb" if b else "tape"
            y += capy(sz, font)
            w = mw(s, sz, font, 0.03)
            x0 = -w / 2 if self.align == "center" else -self.tw / 2
            out.append((s, sz, font, x0, y, w))
            y += self.gap
        return out

    def reveal(self, t):
        return 1.0 if self.t_in <= -1.0 else ease_out_cubic(ramp(t, self.t_in, self.dur))

    def draw(self, c, res, t):
        a = self.fade(t)
        u = self.reveal(t)
        if a <= 0.01 or u <= 0.0:
            return
        c.save()
        c.translate(self.x, self.y)
        c.rotate(self.rot)
        r = skia.Rect.MakeLTRB(-self.w / 2, -self.h / 2, self.w / 2, self.h / 2)
        if u < 1.0:
            c.clipRect(skia.Rect.MakeLTRB(r.left() - 40, r.top() - 40, r.left() + r.width() * u, r.bottom() + 40))
        pth = tape_outline(self.w, self.h, self.seed)
        sh = skia.Path(pth)
        sh.offset(8, 14)
        c.drawPath(sh, paint((0, 0, 0), 0.3 * a, blur=14))
        lay = skia.Paint()
        lay.setAlphaf(a)
        c.saveLayer(r.makeOutset(30, 30), lay)
        c.drawPath(pth, paint(self.fill, 1.0))
        modulate(c, res, "tape", 256, r.makeOutset(30, 30), 300.0, ox=self.x * 0.3, oy=self.y * 0.3)
        mk = skia.Paint()
        mk.setBlendMode(skia.BlendMode.kDstIn)
        c.drawPath(pth, mk)
        for s, sz, font, x0, y, w in self._layout():
            dtext(c, res, s, x0, y, sz, font, paint(self.ink, 0.95), 0.03, "left")
        c.restore()
        c.restore()

    def text_rows(self, t):
        if t < self.t_in or self.fade(t) <= 0.3 or self.reveal(t) < 1.0:
            return []
        rows = []
        for s, sz, font, x0, y, w in self._layout():
            rows.append((s, _corners(self.x, self.y, self.rot, x0, y - capy(sz, font), x0 + w, y)))
        return rows


class Neon(It):
    """A glass tube bent to a word or figure, lying on its marker pattern. It strikes on at t_on (a flicker, then a
    steady glow that lights the paper); before t_on it is unlit glass showing q (the placeholder) or the text itself.
    t_off switches it off again (the glass stays). dim = a faint glow while unlit (placeholders stay legible)."""
    z = 60

    def __init__(self, text, x, y, size, rgb, t_on=None, q=None, t_in=-5.0, t_off=None, align="center", rot=0.0,
                 dim=0.0, pattern=True, glow=1.0, away=None, t_out=None, z=None, sound=True, group=None, seed=None):
        super().__init__(t_in, t_out, z, True)
        self.text, self.x, self.y, self.size, self.rgb = text, x, y, size, rgb
        self.t_on = t_in if t_on is None else t_on
        self.q, self.t_off, self.align, self.rot, self.dim = q, t_off, align, rot, dim
        self.pattern, self.glow, self.away, self.sound, self.group = pattern, glow, away, sound, group
        self.seed = seed if seed is not None else int(abs(x * 0.13 + y * 0.07)) % 97
        self.w = mw(text, size, "neon")
        self.wq = mw(q, size, "neon") if q else self.w

    def x0(self, w):
        return -w / 2 if self.align == "center" else -w if self.align == "right" else 0.0

    def bounds(self, res):
        w = max(self.w, self.wq)
        m = self.size * 1.0 + 200
        x0 = self.x + self.x0(w)
        return skia.Rect.MakeLTRB(x0 - m, self.y - self.size - m, x0 + w + m, self.y + self.size * 0.3 + m)

    def cues(self):
        out = []
        if self.sound and self.t_on > 0.2:
            out.append(("neon", self.t_on, 0.1, {"size": self.size}))
        if self.sound and self.t_off is not None and self.t_off > 0.2:
            out.append(("neon_off", self.t_off, 0.1, {"size": self.size}))
        return out

    def state(self, t):
        if t < self.t_on:
            return (self.q or self.text), self.dim
        b = strike(t - self.t_on, self.seed) * self.glow
        if self.t_off is not None and t >= self.t_off:
            u = t - self.t_off
            b *= 0.0 if u > 0.12 else (0.5 if u < 0.05 else 0.15)
        return self.text, b

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        text, b = self.state(t)
        draw_neon(c, res, text, self.x, self.y, self.size, self.rgb, b * a, self.align, self.rot, self.pattern, a,
                  self.seed)

    def text_rows(self, t):
        if t < self.t_in or self.fade(t) <= 0.3:
            return []
        text, b = self.state(t)
        w = mw(text, self.size, "neon")
        x0 = self.x0(w)
        return [(text, _corners(self.x, self.y, self.rot, x0, -capy(self.size, "neon"), x0 + w, 0))]


def draw_neon(c, res, text, x, y, size, rgb, b, align="center", rot=0.0, pattern=True, a=1.0, seed=1):
    p, w = text_path(text, size)
    x0 = -w / 2 if align == "center" else -w if align == "right" else 0.0
    sw = size * 0.072                                   # the tube's width in this font
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.translate(x0, 0)
    if pattern:                                         # the marker pattern the tube was bent on
        q = skia.Path(p)
        q.offset(sw * 0.35, sw * 0.45)
        c.drawPath(q, paint(MARKER, 0.5 * a, stroke=max(4.0, sw * 0.16)))
    sh = skia.Path(p)
    sh.offset(sw * 0.9, sw * 1.5)
    c.drawPath(sh, blur_paint((0, 0, 0), 0.42 * a, sw * 0.9, plus=False))
    if b > 0.01:
        for sig, k in ((size * 0.55, 0.42), (size * 0.18, 0.62), (sw * 1.3, 0.85)):
            c.drawPath(p, blur_paint(rgb, k * b, sig))
        body = mix(rgb, (255, 255, 255), 0.22 if rgb != WHITE_N else 0.4)
        c.drawPath(p, paint(mix(mix(GLASS, (90, 90, 96), 0.3), body, min(1.0, b * 1.2)), a))
        core = blur_paint((255, 255, 255), 0.9 * min(1.0, b), sw * 0.42, plus=False, style=skia.kInner_BlurStyle)
        c.drawPath(p, core)
    else:
        c.drawPath(p, paint(mix(GLASS, rgb, 0.18), 0.42 * a))
    if b < 0.6:                                         # unlit (or dim) glass: a thin highlight along the tube
        hl = skia.Path(p)
        hl.offset(-sw * 0.12, -sw * 0.18)
        c.drawPath(hl, paint((236, 236, 242), 0.45 * a * (1 - b), stroke=max(3.0, sw * 0.16)))
        if b > 0.01:
            c.drawPath(p, blur_paint(rgb, 0.5 * b / 0.6, sw * 0.9))
    c.restore()


class Tube(It):
    """A straight glass tube from (xa, y) to (xb, y), electrodes at both ends. lit = [(s0, s1, t0, t1)]: the glow
    runs from x = s0 to x = s1 between t0 and t1 (a strike at t0) and stays. Unlit glass elsewhere."""
    z = 58

    def __init__(self, xa, xb, y, rgb, lit=(), width=70.0, t_in=-5.0, electrodes=(True, True), away=None, glow=1.0,
                 seed=1):
        super().__init__(t_in, None, None, True)
        self.xa, self.xb, self.y, self.rgb, self.lit, self.width = xa, xb, y, rgb, list(lit), width
        self.electrodes, self.away, self.glow, self.seed = electrodes, away, glow, seed

    def bounds(self, res):
        m = 700
        return skia.Rect.MakeLTRB(self.xa - m, self.y - m, self.xb + m, self.y + m)

    def cues(self):
        return [("run", s[2], 0.1, {"dur": s[3] - s[2]}) for s in self.lit if s[2] > 0.2]

    def spans(self, t):
        out = []
        for s0, s1, t0, t1 in self.lit:
            if t < t0:
                continue
            u = ease_in_out(ramp(t, t0, max(1e-3, t1 - t0)))
            out.append((s0, s0 + (s1 - s0) * u, strike(t - t0, self.seed)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        y, w = self.y, self.width
        # pattern line, shadow, unlit glass
        c.drawLine(self.xa + 20, y + w * 0.5, self.xb - 20, y + w * 0.5, paint(MARKER, 0.45 * a, stroke=10))
        c.drawLine(self.xa, y + w * 1.3, self.xb, y + w * 1.3, paint((0, 0, 0), 0.4 * a, stroke=w * 0.9, blur=w * 0.6))
        c.drawLine(self.xa, y, self.xb, y, paint(mix((110, 112, 120), self.rgb, 0.25), 0.62 * a, stroke=w))
        c.drawLine(self.xa + 10, y - w * 0.22, self.xb - 10, y - w * 0.22, paint((220, 220, 228), 0.3 * a, stroke=w * 0.14))
        for xe, side in ((self.xa, -1), (self.xb, 1)):
            if not self.electrodes[0 if side < 0 else 1]:
                continue
            # electrode: a fatter glass end and a metal cap with a wire lead
            c.drawRoundRect(skia.Rect.MakeLTRB(xe + (0 if side > 0 else -w * 2.4), y - w * 0.75,
                                               xe + (w * 2.4 if side > 0 else 0), y + w * 0.75), w * 0.7, w * 0.7,
                            paint(mix(GLASS, self.rgb, 0.12), 0.6 * a))
            xc = xe + side * w * 2.4
            c.drawRect(skia.Rect.MakeLTRB(min(xc, xc + side * w * 0.7), y - w * 0.42, max(xc, xc + side * w * 0.7),
                                          y + w * 0.42), paint((120, 116, 110), a))
        for s0, s1, b in self.spans(t):
            if s1 - s0 < 1:
                continue
            b *= a * self.glow
            for sig, k in ((260.0, 0.36), (110.0, 0.55), (w * 0.9, 0.85)):
                c.drawLine(s0, y, s1, y, glow_stroke(self.rgb, k * b, sig, w))
            body = mix(self.rgb, (255, 255, 255), 0.25)
            pl = paint(body, a, stroke=w)
            c.drawLine(s0, y, s1, y, pl)
            c.drawLine(s0, y, s1, y, paint((255, 255, 255), 0.85 * min(1.0, b), stroke=w * 0.32, blur=w * 0.1))


class Ticks(It):
    """Marker ticks and labels along a row of weeks: a short tick per week, a long one every 13."""
    z = 20

    def __init__(self, x0, y, wk, n, t_in=-5.0, first=1, away=None):
        super().__init__(t_in, None, None, False)
        self.x0, self.y, self.wk, self.n, self.first, self.away = x0, y, wk, n, first, away

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.y - 300, self.x0 + self.wk * self.n + 300, self.y + 300)

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        c.drawLine(self.x0, self.y, self.x0 + self.wk * self.n, self.y, paint(MARKER, 0.75 * a, stroke=9))
        for i in range(self.n + 1):
            big = (self.first - 1 + i) % 13 == 0
            h = 70 if big else 38
            c.drawLine(self.x0 + i * self.wk, self.y - h, self.x0 + i * self.wk, self.y + h,
                       paint(MARKER, 0.8 * a, stroke=10 if big else 7))


class MarkerLine(It):
    """A black marker line drawn on at t_in over dur (dashed if dash)."""
    z = 21

    def __init__(self, pts, t_in, dur=0.3, width=14.0, dash=None, rgb=MARKER, away=None, alpha=0.85):
        super().__init__(t_in, None, None, True)
        self.pts, self.dur, self.width, self.dash, self.rgb, self.away, self.alpha = pts, dur, width, dash, rgb, away, alpha
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        self.box = skia.Rect.MakeLTRB(min(xs) - 200, min(ys) - 200, max(xs) + 200, max(ys) + 200)

    def bounds(self, res):
        return self.box

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or t < self.t_in:
            return
        u = ease_in_out(ramp(t, self.t_in, self.dur))
        pth = skia.Path()
        pth.moveTo(*self.pts[0])
        for p in self.pts[1:]:
            pth.lineTo(*p)
        meas = skia.PathMeasure(pth, False)
        seg = skia.Path()
        meas.getSegment(0, meas.getLength() * u, seg, True)
        p = paint(self.rgb, self.alpha * a, stroke=self.width)
        if self.dash:
            p.setPathEffect(skia.DashPathEffect.Make(list(self.dash), 0))
        c.drawPath(seg, p)


class Stub(It):
    """An EXAMPLE pay stub printed on white paper (grey rules, a pale header band), taped down; rows from facts.py."""
    z = 25

    def __init__(self, x, y, w, h, head, sub, cols, rows, t_in=-5.0, rot=0.0):
        super().__init__(t_in, None, None, False)
        self.x, self.y, self.w, self.h, self.rot = x, y, w, h, rot
        self.head, self.sub, self.cols, self.rows = head, sub, cols, rows
        self.hs, self.ss, self.cs, self.rs = 210.0, 160.0, 150.0, 175.0
        self.row_h = 280.0
        self.top_rows = -h / 2 + 930.0
        self.cx1, self.cx2 = w / 2 - 1150, w / 2 - 170           # right edges of the two value columns

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w / 2 - 300, self.y - self.h / 2 - 300, self.w + 600, self.h + 600)

    def row_y(self, i):
        return self.top_rows + i * self.row_h                      # baseline of row i (relative)

    def items(self):
        """(text, size, font, x, y, align) of every printed string, relative to the centre."""
        L = -self.w / 2 + 170
        out = [(self.head, self.hs, "tapeb", L, -self.h / 2 + 150 + capy(self.hs, "tapeb"), "left"),
               (self.sub, self.ss, "tape", L, -self.h / 2 + 150 + capy(self.hs, "tapeb") + 80 + capy(self.ss, "tape"),
                "left")]
        yc = self.top_rows - self.row_h * 0.62
        out.append((self.cols[0], self.cs, "tapeb", self.cx1, yc, "right"))
        out.append((self.cols[1], self.cs, "tapeb", self.cx2, yc, "right"))
        for i, (lab, v1, v2) in enumerate(self.rows):
            yy = self.row_y(i)
            out.append((lab, self.rs, "tapeb" if i == 1 else "tape", L, yy, "left"))
            if v1:
                out.append((v1, self.rs, "tapeb" if i == 1 else "tape", self.cx1, yy, "right"))
            if v2:
                out.append((v2, self.rs, "tapeb" if i == 1 else "tape", self.cx2, yy, "right"))
        return out

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        c.save()
        c.translate(self.x, self.y)
        c.rotate(self.rot)
        r = skia.Rect.MakeLTRB(-self.w / 2, -self.h / 2, self.w / 2, self.h / 2)
        soft_shadow(c, res, r, 0.5, dx=16, dy=26, grow=0.01)
        c.drawRect(r, paint((238, 236, 230), a))
        modulate(c, res, "kraft", 1024, r, 1800.0, ox=self.x * 0.2, oy=self.y * 0.2)
        hb = skia.Rect.MakeLTRB(r.left(), r.top(), r.right(), r.top() + 580)
        c.drawRect(hb, paint((206, 218, 226), 0.9 * a))
        c.drawLine(r.left() + 120, self.top_rows - self.row_h * 0.45, r.right() - 120, self.top_rows - self.row_h * 0.45,
                   paint((90, 100, 110), 0.8 * a, stroke=6))
        for i in range(len(self.rows)):
            yy = self.row_y(i) + self.row_h * 0.38
            c.drawLine(r.left() + 120, yy, r.right() - 120, yy, paint((150, 156, 162), 0.6 * a, stroke=4))
        for i, (lab, v1, v2) in enumerate(self.rows):       # grey bars where the amount depends on the person
            yy = self.row_y(i)
            for v, xr in ((v1, self.cx1), (v2, self.cx2)):
                if v is None:
                    c.drawRoundRect(skia.Rect.MakeLTRB(xr - 620, yy - 120, xr, yy - 10), 30, 30,
                                    paint((170, 172, 176), 0.8 * a))
        for s, sz, font, x, y, al in self.items():
            dtext(c, res, s, x, y, sz, font, paint((26, 28, 34), 0.95 * a), 0.02, al)
        c.restore()

    def text_rows(self, t):
        if t < self.t_in or self.fade(t) <= 0.3:
            return []
        out = []
        for s, sz, font, x, y, al in self.items():
            w = mw(s, sz, font, 0.02)
            x0 = x - (w / 2 if al == "center" else w if al == "right" else 0)
            out.append((s, _corners(self.x, self.y, self.rot, x0, y - capy(sz, font), x0 + w, y)))
        return out

    def row_text_groups(self, t):
        """Rows of the table as phrases (label + amounts), for the rule-5 check."""
        return [" ".join(v for v in r if v) for r in self.rows] + [self.head, self.sub, " ".join(self.cols)]


class Burner(Item):
    """A ribbon burner: a brass manifold with a row of small blue gas flames (they flicker), lying on the bench."""
    z = 15

    def __init__(self, x0, x1, y, n=22):
        super().__init__(-5.0, None, None, False)
        self.x0, self.x1, self.y, self.n = x0, x1, y, n

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 700, self.y - 700, self.x1 + 900, self.y + 700)

    def draw(self, c, res, t):
        y = self.y
        c.drawRect(skia.Rect.MakeLTRB(self.x0, y - 40, self.x1, y + 140), paint((0, 0, 0), 0.5, blur=40))
        c.drawRoundRect(skia.Rect.MakeLTRB(self.x0, y - 70, self.x1, y + 70), 60, 60,
                        lin(0, y - 70, 0, y + 70, [(196, 150, 70), (120, 84, 36), (60, 40, 18)]))
        # the gas hose off the right end
        pth = skia.Path()
        pth.moveTo(self.x1, y)
        pth.cubicTo(self.x1 + 500, y + 60, self.x1 + 300, y + 700, self.x1 + 900, y + 900)
        c.drawPath(pth, paint((20, 20, 22), 1.0, stroke=60))
        c.drawPath(pth, paint((70, 60, 60), 0.5, stroke=14))
        for i in range(self.n):
            fx = self.x0 + 120 + (self.x1 - self.x0 - 240) * i / (self.n - 1)
            h = 150 * (1 + 0.18 * math.sin(t * 23 + i * 1.7) + 0.1 * math.sin(t * 41 + i * 0.6))
            fl = skia.Path()
            fl.moveTo(fx - 34, y - 40)
            fl.quadTo(fx - 20, y - 40 - h * 0.6, fx, y - 40 - h)
            fl.quadTo(fx + 20, y - 40 - h * 0.6, fx + 34, y - 40)
            fl.close()
            c.drawPath(fl, blur_paint((60, 120, 255), 0.55, 26))
            c.drawPath(fl, blur_paint((150, 200, 255), 0.5, 6))
        c.drawRect(skia.Rect.MakeLTRB(self.x0 + 60, y - 160, self.x1 - 60, y - 40), blur_paint((40, 90, 255), 0.16, 90))


class Spare(Item):
    """Spare glass tubes lying on the bench (unlit), and a coil of wire."""
    z = 14

    def __init__(self, tubes, coil=None):
        super().__init__(-5.0, None, None, False)
        self.tubes, self.coil = tubes, coil
        xs = [p for tb in tubes for p in (tb[0], tb[2])] + ([coil[0]] if coil else [])
        ys = [p for tb in tubes for p in (tb[1], tb[3])] + ([coil[1]] if coil else [])
        self.box = skia.Rect.MakeLTRB(min(xs) - 700, min(ys) - 700, max(xs) + 700, max(ys) + 700)

    def bounds(self, res):
        return self.box

    def draw(self, c, res, t):
        for (xa, ya, xb, yb, w) in self.tubes:
            c.drawLine(xa + w, ya + w * 1.4, xb + w, yb + w * 1.4, paint((0, 0, 0), 0.45, stroke=w, blur=w * 0.6))
            c.drawLine(xa, ya, xb, yb, paint(GLASS, 0.5, stroke=w))
            c.drawLine(xa, ya - w * 0.22, xb, yb - w * 0.22, paint((236, 236, 242), 0.45, stroke=w * 0.18))
        if self.coil:
            x, y, r = self.coil
            for i in range(5):
                c.drawOval(skia.Rect.MakeXYWH(x - r + i * 18, y - r * 0.8 + i * 10, 2 * r, 1.6 * r),
                           paint((16, 16, 18), 1.0, stroke=40))
                c.drawOval(skia.Rect.MakeXYWH(x - r + i * 18, y - r * 0.8 + i * 10, 2 * r, 1.6 * r),
                           paint((90, 80, 76), 0.3, stroke=10))


class Wire(Item):
    """A black GTO cable lying on the bench (a cubic from a to b)."""
    z = 16

    def __init__(self, a, b, c1, c2, width=36.0):
        super().__init__(-5.0, None, None, False)
        self.pth = skia.Path()
        self.pth.moveTo(*a)
        self.pth.cubicTo(*c1, *c2, *b)
        self.width = width
        self.box = self.pth.getBounds().makeOutset(300, 300)

    def bounds(self, res):
        return self.box

    def draw(self, c, res, t):
        sh = skia.Path(self.pth)
        sh.offset(14, 22)
        c.drawPath(sh, paint((0, 0, 0), 0.5, stroke=self.width, blur=14))
        c.drawPath(self.pth, paint((18, 18, 20), 1.0, stroke=self.width))
        hl = skia.Path(self.pth)
        hl.offset(-6, -8)
        c.drawPath(hl, paint((110, 110, 118), 0.35, stroke=self.width * 0.22))


class Box(Item):
    """An unbranded neon transformer: a grey steel box with four bolts and two lead terminals."""
    z = 16

    def __init__(self, x, y, w=1100, h=700):
        super().__init__(-5.0, None, None, False)
        self.r = skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h)

    def bounds(self, res):
        return self.r.makeOutset(300, 300)

    def draw(self, c, res, t):
        r = self.r
        c.drawRect(r.makeOffset(24, 36), paint((0, 0, 0), 0.55, blur=40))
        c.drawRoundRect(r, 40, 40, lin(r.left(), r.top(), r.right(), r.bottom(), [(118, 120, 124), (70, 72, 76)]))
        c.drawRoundRect(r.makeInset(60, 60), 24, 24, paint((40, 42, 46), 0.5, stroke=8))
        for bx, by in ((r.left() + 90, r.top() + 90), (r.right() - 90, r.top() + 90), (r.left() + 90, r.bottom() - 90),
                       (r.right() - 90, r.bottom() - 90)):
            c.drawCircle(bx, by, 30, paint((160, 162, 166), 1.0))
            c.drawCircle(bx, by, 30, paint((40, 40, 44), 0.6, stroke=6))


class Light(Item):
    """The room after hours: everything multiplied down to a cool dark, with a warm work-lamp pool over each sheet."""
    z = 50

    def __init__(self, pools, ambient=(70, 72, 88)):
        super().__init__(-5.0, None, None, False)
        self.pools, self.ambient = pools, ambient

    def draw(self, c, res, t):
        v = res.view
        mp = skia.Paint()
        mp.setBlendMode(skia.BlendMode.kMultiply)
        c.saveLayer(v, mp)
        c.drawRect(v, paint(self.ambient, 1.0))
        for (x, y, rx, ry, k) in self.pools:
            if not skia.Rect.Intersects(v, skia.Rect.MakeLTRB(x - rx, y - ry, x + rx, y + ry)):
                continue
            m = skia.Matrix()
            m.setScaleTranslate(rx, ry, x, y)
            g = skia.GradientShader.MakeRadial(skia.Point(0, 0), 1.0,
                                               [col((255, 236, 206), int(255 * k)), col((246, 224, 196), int(225 * k)),
                                                col((200, 190, 190), int(90 * k)), col((160, 160, 180), 0)],
                                               [0.0, 0.5, 0.8, 1.0], skia.TileMode.kClamp, 0, m)
            p = skia.Paint(AntiAlias=True)
            p.setShader(g)
            c.drawRect(skia.Rect.MakeLTRB(x - rx, y - ry, x + rx, y + ry), p)
        c.restore()


class Band(Item):
    """Bottom: from y down, the bench in deep shade (opaque: nothing behind the captions). Top: a faint shade."""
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
            y0, y1 = math.ceil(Hh * (self.y + self.soft / 2)), math.floor(Hh * (self.y - self.soft / 2))
            r = skia.Rect.MakeLTRB(0, 0, W, y0)
        else:
            y0, y1 = math.floor(Hh * (self.y - self.soft / 2)), math.ceil(Hh * (self.y + self.soft / 2))
            r = skia.Rect.MakeLTRB(0, y0, W, Hh)
        c.saveLayer(r, None)
        if not self.top:
            c.drawRect(r, paint(BG, 1.0))
            c.save()
            c.clipRect(r)
            c.setMatrix(m)
            draw_bench(c, res, res.view)
            c.restore()
            mp = paint((36, 36, 44), 1.0)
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
    """The fixed lines just under the scene, all film long, in light type on the shaded bench."""
    z = 97

    def __init__(self, lines, frac_y=0.684, size_frac=0.0152, gap=0.022):
        super().__init__(-5.0, None, None, False)
        self.lines, self.fy, self.fs, self.gap = lines, frac_y, size_frac, gap

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, Hh = size.width(), size.height()
        c.save()
        c.resetMatrix()
        fs = min([Hh * self.fs] + [fit(s, 0.76 * W, "tape", 0.03) for s in self.lines])
        for i, s in enumerate(self.lines):
            x, y = 0.465 * W, Hh * (self.fy + i * self.gap)
            dtext(c, res, s, x, y, fs, "tape", paint((0, 0, 0), 0.6, blur=fs * 0.2), 0.03, "center")
            dtext(c, res, s, x, y, fs, "tape", paint((236, 234, 228), 0.96), 0.03, "center")
        c.restore()


# ------------------------------------------------------------------ the film
def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    BOARD.make()
    look = dict(board="charcoal.png", bg=BG, grade=(1.0, 1.0, 1.02), grain=0.016, glow=0.16, vignette=0.34,
                curve=0.12, dim=DIM)
    film = Film(dur, fps=30, look=look)
    kit.use_look("night")
    film.fade_in, film.fade_out = 0.0, 0.0                       # the last frame IS the first frame
    film.room_tone = []
    add = film.add
    film._frames = []

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.16, zmax=1.6, radius=None):
        zw, zh = (RIGHT_F - LEFT_F) * FW / (x1 - x0), (BOT_F - TOP_F) * FH / (y1 - y0)
        z = min(zmax, zw, zh) * k
        film._frames.append((round(t, 2), round(zw, 3), round(zh, 3)))
        cx = (x0 + x1) / 2 + (0.5 - (LEFT_F + RIGHT_F) / 2) * FW / z
        cy = (y0 + y1) / 2 + (0.5 - (TOP_F + BOT_F) / 2) * FH / z
        film.cam(t, cx, cy, z, rot)
        lx, ly = light or ((x0 + x1) / 2, (y0 + y1) / 2)
        film.focus(t, lx, ly, radius or 0.9 * FH / z, strength)
        return z

    add(Bench())

    # ------------------------------------------------------------ word times
    w1 = dict(tw=W(1, "twenty-seven,"), soc=W(1, "Social"), stops=W(1, "stops"), one=W(1, "one"),
              earn=W(1, "earnings."))
    w2 = dict(soc=W(2, "Social"), rate=W(2, "rate"), emp=W(2, "employees"), six=W(2, "six"), pay=W(2, "pay."))
    w3 = dict(most=W(3, "most"), emp=W(3, "employee"), elev=W(3, "eleven"), cents=W(3, "cents."))
    w4 = dict(ex=W(4, "Example:"), mil=W(4, "one-million-dollar"), sal=W(4, "salary,"), weekly=W(4, "weekly"),
              pay=W(4, "paychecks."))
    w5 = dict(sal=W(5, "salary"), passes=W(5, "passes"), one=W(5, "one"), ten=W(5, "ten"), weeks=W(5, "weeks."))
    w6 = dict(other=W(6, "other"), ft=W(6, "forty-two"), soc=W(6, "Social"), out=W(6, "out."))
    w7 = dict(med=W(7, "Medicare"), limit=W(7, "limit:"), one=W(7, "one"), every=W(7, "every"), dollar=W(7, "dollar."))
    w8 = dict(above=W(8, "Above"), two=W(8, "two"), emp=W(8, "employers"), extra=W(8, "extra"), zero=W(8, "zero"),
              med=W(8, "Medicare."))
    w9 = dict(pay=W(9, "Payroll"), not_=W(9, "not"), flat=W(9, "flat"), rate=W(9, "rate."))
    w10 = dict(read=W(10, "Read"), stub=W(10, "stub,"), find=W(10, "find"), soc=W(10, "Social"), line=W(10, "line."))

    t_A = dur - 0.62                                             # the glide home lands on frame 0

    # ============================================================ A  THE HOOK (frame 0; line 1) - right column, top
    yA0 = 0.0
    add(Sheet(XR - 1800, yA0 - 330, XR + 1800, yA0 + 4180, rot=0.3, seed=3))
    k_s = 250.0
    y_k = yA0 + capy(k_s, "neon")
    add(Neon(F.A_KICK, XR, y_k, k_s, WHITE_N, group="A_q"))
    q_s = min(560.0, fit(F.A_Q[0], CW - 300, "neon"), fit(F.A_Q[1], CW - 300, "neon"))
    yq1 = y_k + 190 + capy(q_s, "neon")
    yq2 = yq1 + q_s * 1.12
    yq3 = yq2 + q_s * 1.12
    add(Neon(F.A_Q[0], XR, yq1, q_s, WHITE_N, group="A_q"))
    add(Neon(F.A_Q[1], XR, yq2, q_s, RED_N, group="A_q"))
    add(Neon(F.A_Q[2], XR, yq3, q_s, WHITE_N, group="A_q"))
    n_s = min(840.0, fit(F.CAP_TXT, CW - 250, "neon"), fit(F.CAP_Q, CW - 250, "neon"))
    y_n = yq3 + 360 + capy(n_s, "neon")
    t_cap = w1["one"] - 0.04
    add(Neon(F.CAP_TXT, XR, y_n, n_s, RED_N, t_on=t_cap, q=F.CAP_Q, dim=0.22, group="A_n", t_out=L(10) - 0.5,
             seed=5))
    # after the loop the placeholder shows again: a second tube set for the glide home (same place, unlit)
    add(Neon(F.CAP_Q, XR, y_n, n_s, RED_N, t_on=1e9, dim=0.22, t_in=L(10) - 0.5, group="A_n", seed=5))
    u_s = 250.0
    y_u = y_n + 170 + capy(u_s, "neon")
    add(Neon(F.A_UNDER, XR, y_u, u_s, WHITE_N, group="A_u"))
    ta = Tape([(F.A_TAPE[0], 175.0, True), (F.A_TAPE[1], 175.0, False)], XR + 60, 0, rot=-0.8, group="A_t")
    ta.y = y_u + 140 + ta.h / 2
    add(ta)
    bA = (x0R - 80, yA0 - 90, x1R + 80, ta.y + ta.h / 2 + 60)

    # ============================================================ B  THE RATE, THE MAXIMUM (lines 2, 3) - right, bottom
    yB0 = 6700.0
    add(Sheet(XR - 1800, yB0 - 380, XR + 1800, yB0 + 4450, rot=-0.4, seed=5))
    s_s = min(400.0, fit(F.B_WHO, CW - 500, "neon"))
    y_s = yB0 + capy(s_s, "neon")
    t_B = L(2) - 0.25
    t_Bout = L(4) + 0.9
    add(Neon(F.B_WHO, XR, y_s, s_s, WHITE_N, t_on=w2["soc"] - 0.05, t_in=t_B - 1.0, dim=0.0, t_out=t_Bout))
    r_s = min(1400.0, fit(F.R_SS, CW - 500, "neon"))
    y_r = y_s + 230 + capy(r_s, "neon")
    t_r = w2["six"] - 0.04
    add(Neon(F.R_SS, XR, y_r, r_s, RED_N, t_on=t_r, q="?.?%", dim=0.22, t_in=t_B - 1.0, seed=7, t_out=t_Bout))
    tb1 = Tape([(F.B_HEAD, 190.0, True)], x0R + 60, 0, rot=1.0, align="left")
    tb1.x = x0R + tb1.w / 2 - 40
    tb1.y = y_r + 170 + tb1.h / 2
    tb1.t_in, tb1.t_out = w2["emp"] - 0.1, t_Bout
    add(tb1)
    tb2 = Tape([(F.B_EMP[0], 170.0, False), (F.B_EMP[1], 170.0, False)], 0, 0, rot=-1.2)
    tb2.x = x1R - tb2.w / 2 + 40
    tb2.y = tb1.y + tb1.h / 2 + 50 + tb2.h / 2
    tb2.t_in, tb2.t_out = w2["pay"] - 0.05, t_Bout
    add(tb2)
    m_s = min(330.0, fit(F.B_MATH, CW - 700, "neon"))
    y_m = tb2.y + tb2.h / 2 + 200 + capy(m_s, "neon")
    t_m = L(3) - 0.1
    add(Neon(F.B_MATH + " =", XR, y_m, m_s, WHITE_N, t_on=t_m, t_in=t_r + 0.35, t_out=t_Bout, group="B_m"))
    wm = mw(F.B_MATH + " =", m_s, "neon")
    x_cap_txt = XR - wm / 2 + mw(F.R_SS + " \u00d7 ", m_s, "neon") + mw(F.CAP_TXT, m_s, "neon") / 2
    tb4 = Tape([(F.A_UNDER, 150.0, True)], x_cap_txt, 0, rot=-0.8, padx=70, pady=42, group="B_lim")
    tb4.y = y_m + 60 + tb4.h / 2
    tb4.t_in, tb4.t_out = t_r + 0.35, t_Bout
    add(tb4)
    x_s = min(800.0, fit(F.MAX_TXT, CW - 250, "neon"), fit(F.MAX_Q, CW - 250, "neon"))
    y_x = tb4.y + tb4.h / 2 + 170 + capy(x_s, "neon")
    t_max = w3["elev"] - 0.04
    add(Neon(F.MAX_TXT, XR, y_x, x_s, WHITE_N, t_on=t_max, q=F.MAX_Q, dim=0.2, t_in=t_r + 0.35, seed=9, t_out=t_Bout,
             group="B_m"))
    tb3 = Tape([(F.B_MAX_LABEL, 185.0, True), (F.B_TAPE[0], 170.0, False)], XR, 0, rot=0.6)
    tb3.y = y_x + 160 + tb3.h / 2
    tb3.t_in, tb3.t_out = t_max + 0.35, t_Bout
    add(tb3)
    bB1 = (x0R - 80, yB0 - 100, x1R + 80, tb2.y + tb2.h / 2 + 60)
    bB = (x0R - 80, yB0 - 100, x1R + 80, tb3.y + tb3.h / 2 + 60)
    assert tb3.y + tb3.h / 2 < yB0 + 4250, (tb3.y + tb3.h / 2)

    # ============================================================ C  THE YEAR, TO SCALE (lines 4-9) - left, bottom
    yC0 = 6100.0
    W_WK = 240.0                                                  # 1 week = $19,230.77 = this long
    RUN = 13 * W_WK                                               # a row = 13 weeks
    xr0 = XL - RUN / 2 + 60                                       # week 0 of each row
    t_C = L(4) - 0.2
    tag = Tape([(F.C_TAG, 250.0, True)], 0, 0, rot=-2.0, ink=(178, 30, 24))
    tag.x, tag.y = x0L + tag.w / 2 + 20, yC0 + tag.h / 2
    tag.t_in = w4["ex"] - 0.05
    add(tag)
    sl_s = 300.0                                                  # SALARY, on the tag's line at the right
    c_head = [tag]
    c_head.append(add(Neon(F.C_SAL_LABEL, x1L - 40, tag.y + capy(sl_s, "neon") / 2, sl_s, WHITE_N, t_on=w4["sal"] - 0.05,
             align="right", t_in=t_C - 1.5, group="C_sal")))
    assert tag.x + tag.w / 2 + 200 < x1L - 40 - mw(F.C_SAL_LABEL, sl_s, "neon")
    sal_s = min(660.0, fit(F.SAL_TXT, CW - 300, "neon"), fit(F.qmarks(F.SAL_TXT), CW - 300, "neon"))
    y_sal = tag.y + tag.h / 2 + 190 + capy(sal_s, "neon")
    t_sal = w4["mil"] - 0.04
    c_head.append(add(Neon(F.SAL_TXT, XL, y_sal, sal_s, WHITE_N, t_on=t_sal, q=F.qmarks(F.SAL_TXT), dim=0.2,
                           t_in=t_C - 1.5, seed=11, group="C_sal")))
    tc1 = Tape([(F.C_TAPE[0], 175.0, True), (F.C_TAPE[1], 175.0, False)], XL + 80, 0, rot=0.7)
    tc1.y = y_sal + 170 + tc1.h / 2
    tc1.t_in = w4["weekly"] - 0.05
    add(tc1)
    c_head.append(tc1)
    t_red = w5["passes"] - 0.05                                   # the red run starts
    t_ten = w5["ten"] + 0.08                                      # ... and lands at week 10
    t_blue0 = w7["one"] - 0.1
    t_add = w8["two"] - 0.04
    t_vio = w8["zero"] - 0.04
    # the four rows of 13 weeks (the cap labels sit in the gap above row 1)
    row_top = tc1.y + tc1.h / 2 + 820
    PITCH = 720.0
    DY = (0.0, 115.0, 230.0)                                      # red, blue, violet tube offsets in a row
    rows_y = [row_top + r * PITCH for r in range(4)]
    x_cap = xr0 + F.WEEK_AT_CAP * W_WK                            # 9.9996 weeks into row 1
    x_add = xr0 + F.WEEK_AT_ADD * W_WK                            # 10.4 weeks into row 1
    assert abs((x_cap - xr0) / (4 * RUN) - F.CAP / F.EX_SALARY) < 1e-9      # to scale: 19.23% of the year
    assert abs((x_add - xr0) / (4 * RUN) - F.ADD_HI_FROM / F.EX_SALARY) < 1e-9
    t_rows = t_C - 1.0
    for r in range(4):
        y = rows_y[r]
        add(Ticks(xr0, y + DY[2] + 120, W_WK, 13, t_in=t_rows, first=13 * r + 1))
        # red: lit weeks 0..9.9996 of row 1 only (the run from week 1 to week 10), dark glass after
        red_lit = [(xr0, x_cap, t_red, t_ten)] if r == 0 else []
        add(Tube(xr0, xr0 + RUN, y + DY[0], RED_N, lit=red_lit, t_in=t_rows, seed=30 + r, width=62.0))
        t_b = t_blue0 + 0.16 * r
        add(Tube(xr0, xr0 + RUN, y + DY[1], BLUE_N, lit=[(xr0, xr0 + RUN, t_b, t_b + 0.3)], t_in=t_rows, seed=40 + r,
                 width=62.0))
        t_v = t_vio + 0.14 * r
        v_lit = [(x_add if r == 0 else xr0, xr0 + RUN, t_v, t_v + (0.2 if r == 0 else 0.3))]
        add(Tube(xr0, xr0 + RUN, y + DY[2], VIOLET_N, lit=v_lit, t_in=t_rows, seed=50 + r, width=62.0))
    # each row's weeks on a strip of tape above its start
    for r in range(4):
        y = rows_y[r]
        tw_ = Tape([(f"WEEKS {13 * r + 1}\u2013{13 * r + 13}", 150.0, True)], 0, 0, rot=0.0, padx=70, pady=45,
                   group=f"C_wk{r}")
        tw_.x, tw_.y = xr0 - 60 + tw_.w / 2, y - 160
        tw_.t_in = t_rows
        add(tw_)
    # the cap: a dashed marker line at week 10 through row 1, labels above it
    t_c5 = w5["one"] - 0.04                                       # '$192,300' in line 5
    add(MarkerLine([(x_cap, rows_y[0] - 190), (x_cap, rows_y[0] + DY[2] + 190)], t_c5, dur=0.3, width=16,
                   dash=(50, 34), alpha=0.9))
    cl_s = 240.0
    cap_lbl = Neon(F.CAP_TXT, x_cap - 50, rows_y[0] - 210, cl_s, RED_N, t_on=t_c5, t_in=t_c5 - 0.01, align="right",
                   group="C_cap")
    add(cap_lbl)
    tcap = Tape([(str(F.YEAR) + " LIMIT" + F.DOT + F.C_CAPWEEK, 155.0, True)], 0, 0, rot=0.0, padx=70, pady=45,
                group="C_cap")
    tcap.x = x_cap - 50 - tcap.w / 2 + 40
    tcap.y = rows_y[0] - 210 - capy(cl_s, "neon") - 90 - tcap.h / 2
    tcap.t_in = t_ten + 0.2
    add(tcap)
    assert x_cap - 50 - max(mw(F.CAP_TXT, cl_s, "neon"), tcap.w) > xr0 - 60 + 1000, (x_cap, tcap.w)
    assert tcap.y - tcap.h / 2 > tc1.y + tc1.h / 2 + 60, (tcap.y - tcap.h / 2, tc1.y + tc1.h / 2)
    # weeks 11-52: the red glass stays dark; a red marker tape says so (line 6)
    t_off = w6["ft"] - 0.05
    toff = Tape([(F.C_OFF, 175.0, True)], 0, 0, rot=-1.0, ink=(178, 30, 24), padx=90, pady=50)
    toff.x = xr0 + RUN - toff.w / 2 + 30
    toff.y = rows_y[1] - 165
    assert toff.h < 250, toff.h
    toff.t_in = t_off
    add(toff)
    # the extra 0.9% starts at $200,000 (week 10.4): a short violet marker tick under row 1
    add(MarkerLine([(x_add, rows_y[0] + DY[2] - 60), (x_add, rows_y[0] + DY[2] + 190)], t_add, dur=0.2, width=14,
                   rgb=(120, 60, 190), alpha=0.95))
    # the legend under the year: a short sample of each tube with its name (each appears as it is spoken)
    lg_s = 215.0
    y_lg0 = rows_y[3] + DY[2] + 120 + 300 + capy(lg_s, "neon")
    lg_pitch = 300.0
    lg_x = x0L + 520
    legend = [(F.C_SS, RED_N, t_red, None), (F.C_HI, BLUE_N, t_blue0, None),
              (F.C_ADD + " " + F.C_ADD_FROM, VIOLET_N, t_vio, F.C_ADD_Q + " " + F.C_ADD_FROM)]
    for i, (txt, rgb, t_on, q) in enumerate(legend):
        yy = y_lg0 + i * lg_pitch
        add(Tube(x0L + 40, x0L + 380, yy - capy(lg_s, "neon") / 2, rgb, lit=[(x0L + 40, x0L + 380, t_on, t_on + 0.05)],
                 width=60.0, electrodes=(False, False), t_in=t_on - 0.01 if i < 2 else t_add - 0.01, seed=20 + i))
        if i < 2:
            add(Neon(txt, lg_x, yy, lg_s, rgb, t_on=t_on, t_in=t_on - 0.01, align="left", group=f"C_lg{i}"))
        else:
            # '+0.9% ABOVE $200,000': ABOVE $200,000 appears on 'two hundred thousand', +0.9% strikes on 'zero point nine'
            add(Neon(F.C_ADD, lg_x, yy, lg_s, rgb, t_on=t_vio, q=F.C_ADD_Q, dim=0.2, t_in=t_add - 0.01, align="left",
                     group="C_lg2"))
            add(Neon(F.C_ADD_FROM, lg_x + mw(F.C_ADD + "  ", lg_s, "neon"), yy, lg_s, rgb, t_on=t_add, t_in=t_add - 0.01,
                     align="left", group="C_lg2"))
    y_lg_end = y_lg0 + 2 * lg_pitch + 60
    assert lg_x + mw(legend[2][0] + " ", lg_s, "neon") < x1L
    ykey = y_lg_end + 170
    tkey = Tape([(F.C_KEY, 170.0, True)], XL, 0, rot=-0.5)
    tkey.y = ykey + tkey.h / 2
    tkey.t_in = w4["pay"] - 0.1
    add(tkey)
    nf_s = 520.0
    y_nf = tkey.y + tkey.h / 2 + 220 + capy(nf_s, "neon")
    t_nf = w9["not_"] - 0.04
    add(Neon(F.C_FLAT, XL, y_nf, nf_s, WHITE_N, t_on=t_nf, t_in=t_nf - 0.01))
    yC_end = y_nf + 120
    t_run_hold = max(t_ten + 0.5 + 0.85, L(6) + 0.2)              # (the camera holds the finished run until here)
    for it in c_head:
        it.away = (t_run_hold - 0.35, w9["not_"] + 0.25)      # gone before the camera moves down
    add(Sheet(XL - 1800, yC0 - 330, XL + 1800, yC_end + 250, rot=0.25, seed=7))
    bC4 = (x0L - 80, yC0 - 80, x1L + 80, rows_y[3] + DY[2] + 220)   # the whole year (52 weeks), unlit
    bC5 = (x0L - 80, rows_y[0] - 700, x1L + 80, y_lg_end + 40)
    bC_all = (x0L - 80, yC0 - 80, x1L + 80, yC_end + 80)
    bC_row1 = (x0L - 80, rows_y[0] - 700, x1L + 80, rows_y[1] + DY[2] + 150)

    # ============================================================ D  THE PAY STUB (line 10) - left, top
    yD0 = 250.0
    t_D = L(10) - 0.6
    st_w, st_h = 3300.0, 2700.0
    stub = Stub(XL, yD0 + st_h / 2, st_w, st_h, F.D_TAG, F.SAL_TXT + " SALARY" + F.DOT + str(F.YEAR), F.D_COLS,
                F.D_ROWS, rot=-0.6)
    add(stub)
    add(Sheet(XL - 1800, yD0 - 420, XL + 1800, yD0 + st_h + 520, rot=-0.3, seed=9))
    # the red neon ring around the Social Security row, struck on 'Social Security line'
    ss_y = stub.y + stub.row_y(1) - capy(stub.rs, "tapeb") / 2
    ring_rx, ring_ry = st_w / 2 + 60, 176.0
    t_ring = w10["soc"] - 0.05
    film._ring = (stub.x, ss_y, ring_rx, ring_ry, t_ring)
    add(Ring(stub.x, ss_y, ring_rx, ring_ry, RED_N, t_ring, rot=-0.6))
    bD = (x0L - 80, yD0 - 120, x1L + 80, yD0 + st_h + 120)

    # ============================================================ props
    add(Burner(-1500, 1500, 5250))
    add(Spare([(4300, 1500, 4900, 5200, 60), (4450, 1400, 5150, 4900, 55), (-4300, 7200, -4800, 11200, 60)],
              coil=(-4500, 4700, 380)))
    add(Box(-4300, yC_end + 700))
    for r in range(4):                                            # each row's leads run off the sheet to the transformer
        y = rows_y[r]
        add(Wire((xr0 - 200, y + 135), (-4300, yC_end + 380), (xr0 - 700, y + 200), (-4600, y + 900)))
    add(Wire((x1L + 150, rows_y[0] + 135), (x1L + 150, rows_y[1] + 135), (x1L + 700, rows_y[0] + 200),
             (x1L + 700, rows_y[1] + 100), width=30))
    add(Wire((x1L + 150, rows_y[2] + 135), (x1L + 150, rows_y[3] + 135), (x1L + 700, rows_y[2] + 200),
             (x1L + 700, rows_y[3] + 100), width=30))

    # ============================================================ the light
    pools = []
    for (x0, y0, x1, y1) in [bA, bB, bC_all, bD]:
        pools.append(((x0 + x1) / 2 - 150, (y0 + y1) / 2 - 0.05 * (y1 - y0), (x1 - x0) * 0.62 + 900,
                      (y1 - y0) * 0.62 + 1100, 0.95))
    add(Light(pools))

    # ============================================================ camera
    fr = frame
    fr(0.0, *bA)
    fr(w1["one"] - 0.3, *bA, k=1.02, rot=0.05)
    fr(E(1) + 0.02, *bA, k=1.03, rot=0.1)
    fr(L(2) + 0.35, *bB, rot=-0.15)
    fr(w2["pay"] + 0.1, *bB, k=1.015, rot=-0.1)
    fr(L(3) + 0.3, *bB, k=1.025, rot=0.1)
    fr(E(3) - 0.2, *bB, k=1.02, rot=0.1)
    fr(L(4) + 0.45, *bC4, rot=-0.1)
    fr(w4["pay"] + 0.1, *bC4, k=1.02)
    y_l1 = rows_y[0] - 700                                        # the cap labels' gap above row 1
    bRun = (x0L - 80, yC0 - 300, x1L + 80, rows_y[0] + 340)         # the heading, row 1 and the cap
    fr(w5["sal"] - 0.1, *bRun, rot=0.1)
    fr(t_ten, *bRun, k=1.02, rot=0.05)
    t_red_done = t_ten + 0.3 + 0.2                                # the run, the cap line and its labels are on
    t_run_hold = max(t_red_done + 0.85, L(6) + 0.2)
    fr(t_run_hold, *bRun, k=1.03, rot=0.05)                       # holds >= 0.8 s
    fr(t_run_hold + 1.0, *bC5, rot=-0.05)
    fr(w6["out"], *bC5, k=1.01, rot=-0.05)
    fr(L(7) + 0.3, *bC5, k=1.01, rot=-0.05)
    fr(w7["dollar"], *bC5, k=1.02)
    fr(w8["two"] + 0.1, *bC5, k=1.03, rot=0.08)
    t_vio_done = t_vio + 0.14 * 3 + 0.3 + 0.2
    fr(t_vio_done, *bC5, rot=0.05)
    fr(max(t_vio_done + 0.85, L(9) - 0.1), *bC5, k=1.01, rot=0.05)   # the finished year holds >= 0.8 s
    fr(w9["not_"] + 0.3, *bC_all, rot=-0.05)
    fr(E(9) + 0.05, *bC_all, k=1.01)
    fr(L(10) + 0.35, *bD, rot=0.1)
    fr(t_ring + 0.9, *bD, k=1.02, rot=0.1)
    t_glide = t_ring + 0.9
    fr(t_A, *bA)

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
    strikes, tapes, runs, offs = [], [], [], []
    for x in cues:
        if x["type"] in ("whoosh", "boom", "riser", "impact"):
            film.sfx.append(dict(x, gain=round(x["gain"], 3)))
        elif x["type"] == "neon":
            strikes.append((x["t"], x.get("size", 300)))
        elif x["type"] == "neon_off":
            offs.append(x["t"])
        elif x["type"] == "tape":
            tapes.append(x["t"])
        elif x["type"] == "run":
            runs.append((x["t"], x.get("dur", 0.3)))
    film._sound = dict(strikes=strikes, tapes=tapes, runs=runs, offs=offs, lesson=L(9), t_A=t_A, glide=t_glide,
                       subs=(t_cap, t_r, t_max, t_sal, t_ten, t_vio), dark=(t_ten, L(7)), sections=(L(2), L(4), L(10)))
    film._hits = dict(t0=0.0, **{f"l{i}": E(i) - 0.05 for i in range(1, 11)}, red=t_red_done + 0.85, vio=t_vio_done + 0.85,
                      glide=t_glide, loop=t_A, end=dur - 0.03)
    film._boxes = dict(A=bA, B1=bB1, B=bB, C4=bC4, C5=bC5, Crow1=bC_row1, Call=bC_all, D=bD)
    film._timing_report = T.report()
    return film


class Ring(It):
    """A neon ring (an ellipse bent in glass) that strikes on at t_on around something on the paper."""
    z = 62

    def __init__(self, x, y, rx, ry, rgb, t_on, rot=0.0, width=64.0):
        super().__init__(t_on - 0.01, None, None, True)
        self.x, self.y, self.rx, self.ry, self.rgb, self.t_on, self.rot, self.width = x, y, rx, ry, rgb, t_on, rot, width

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.rx - 800, self.y - self.ry - 800, self.x + self.rx + 800,
                                  self.y + self.ry + 800)

    def cues(self):
        return [("neon", self.t_on, 0.1, {"size": 600})] if self.t_on > 0.2 else []

    def draw(self, c, res, t):
        if t < self.t_on:
            return
        b = strike(t - self.t_on, 3)
        c.save()
        c.translate(self.x, self.y)
        c.rotate(self.rot)
        r = skia.Rect.MakeLTRB(-self.rx, -self.ry, self.rx, self.ry)
        pth = skia.Path()
        pth.addArc(r, 94, 352)                                   # a small gap where the electrodes meet
        w = self.width
        sh = skia.Path(pth)
        sh.offset(w, w * 1.5)
        c.drawPath(sh, paint((0, 0, 0), 0.4, stroke=w, blur=w * 0.7))
        for sig, k in ((260.0, 0.42), (100.0, 0.6), (w * 1.1, 0.85)):
            c.drawPath(pth, glow_stroke(self.rgb, k * b, sig, w))
        p = paint(mix(self.rgb, (255, 255, 255), 0.25), 1.0, stroke=w)
        c.drawPath(pth, p)
        c.drawPath(pth, paint((255, 255, 255), 0.85 * min(1.0, b), stroke=w * 0.32, blur=w * 0.1))
        c.restore()
