"""185 JAGUAR LAND ROVER: TATA PAID $2.3B. WAS IT A BARGAIN?  Vertical Short (1080x1920) on this film's own world,
THE TAPE-DRAWING WALL AFTER HOURS: a car-design studio's full-size tape-drawing wall seen straight on at night. White
drafting film with a faint blue design grid, one warm work lamp over each
cluster and cool blue shade between them. Designers draw cars full size in crepe tape; here every line, bar and
letter is laid in tape: black crepe for the words and prices, racing green for profits, signal red for losses and
the question; notes, scales and sources in graphite pencil. A generic car outline in tape (no real model, no badge)
runs along the top of the wall; spare tape rolls are stuck to it. Every figure comes from facts.py and lands whole on
its word (before it: a dashed pencil box; never a rolling number). No logo.

  TRUE SCALE  one grid square = $1 billion (1,000 world px). Tapes laid to that scale: the 2008 price (2.3 squares),
              Ford's 1989 + 2000 prices (2.5 + 2.7), Ford's 2006 loss (12.6: it runs off the frame), the 2008 price in
              FY25 dollars (3.3, a pencil run), FY25's profit ($3.2B, 3.2 squares), and FY26's profit (~$19M: a green
              sliver 19 px wide beside a 3,190 px pencil ghost of FY25; the camera pushes in to find it).
  Layout (world px, x right, y down; clusters 3400 wide, left edges on grid lines):
      left  x0 = -4000:  A hook (0) 1, 12 | B what Ford paid (6000) 2, 3 | C cash-hungry Ford (12000) 4 | D FY25 (18000) 5, 6
      right x0 = +1000:  H lesson (0) 10, 11 | G latest quarter (6000) 9 | F FY26 (12000) 8 | E cyber attack (18000) 7
Camera: A (frame 0) -> down the left column B, C, D -> across to E -> up the right column F, G, H -> left to A; the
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
BG = (238, 237, 232)
DIM = (30, 34, 44)
SHADOW = (40, 38, 40)
TAPE_K = (44, 44, 48)                 # black crepe
TAPE_R = (204, 46, 40)                # signal red
TAPE_G = (26, 112, 70)                # racing green
TAPE_M = (232, 222, 196)              # masking tape (tabs)
PENCIL = (78, 80, 88)
PENCIL_D = (52, 54, 62)
GRID_C = (128, 170, 206)
CORE = (196, 170, 128)                # cardboard core of a tape roll
TAG = (226, 204, 156)                 # manila price tag
KIND = {"k": TAPE_K, "r": TAPE_R, "g": TAPE_G}

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.088, 0.630
LEFT_F, RIGHT_F = 0.068, 0.862
CW = 3400.0                            # a cluster's width
XL0, XR0 = -4000.0, 1000.0             # left edges (on grid lines)
R0, R1, R2, R3 = 0.0, 6000.0, 12000.0, 18000.0
GRID = BOARD.GRID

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


def modulate(c, res, name, full, rect, tw_, a=1.0, ox=0.0, oy=0.0):
    m = skia.Paint()
    m.setBlendMode(skia.BlendMode.kModulate)
    m.setAlphaf(a)
    tile_rect(c, tex(res, name, full), rect, tw_, m, ox=ox, oy=oy, pad=pad_px(res))


def rrect(x0, y0, x1, y1, r):
    return skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y1), r, r)


def _text_rect(text, size, font, x, y, track, align):
    w = mw(text, size, font, track)
    x0 = x - w / 2 if align == "center" else x - w if align == "right" else x
    return skia.Rect.MakeLTRB(x0 - size * 0.3, y - size * 1.1, x0 + w + size * 0.3, y + size * 0.4), x0, w


# ------------------------------------------------------------------ tape and pencil
def tape_layer_finish(c, res, r, rgb, a, ox, oy):
    """Inside a saveLayer holding a tape shape: crepe crinkle, then a soft sheen across it."""
    modulate(c, res, "crepe", 512, r, BOARD.CREPE_W, 1.0, ox=ox, oy=oy)
    sp = lin(r.left(), r.top(), r.right(), r.bottom(),
             [(255, 255, 255, 0), (255, 255, 255, int(34 * a)), (255, 255, 255, 0), (255, 255, 255, int(16 * a)),
              (255, 255, 255, 0)], [0.0, 0.3, 0.5, 0.75, 1.0])
    sp.setBlendMode(skia.BlendMode.kSrcATop)
    c.drawRect(r, sp)


def draw_tape_text(c, res, text, x, y, size, font, rgb, a, track=0.0, align="left", lift=0.0):
    """Letters laid in crepe tape: a soft contact shadow, the tape colour with crinkle and sheen."""
    r, x0, w = _text_rect(text, size, font, x, y, track, align)
    k = 1 + 3 * lift
    dtext(c, res, text, x + size * 0.008 * k, y + size * 0.016 * k, size, font,
          paint(SHADOW, min(1.0, 0.30 * a * (1 + lift)), blur=size * 0.018 * k), track, align)
    c.saveLayer(r, None)
    ch = cap(font) * size
    p = lin(0, y - ch, 0, y, [mix(rgb, (255, 255, 255), 0.10), rgb, mix(rgb, (0, 0, 0), 0.10)], [0.0, 0.45, 1.0])
    p.setAlphaf(a)
    dtext(c, res, text, x, y, size, font, p, track, align)
    tape_layer_finish(c, res, r, rgb, a, x * 0.37, y * 0.21)
    c.restore()


def draw_pencil_text(c, res, text, x, y, size, font, a, rgb=PENCIL, track=0.02, align="left"):
    r, x0, w = _text_rect(text, size, font, x, y, track, align)
    c.saveLayer(r, None)
    dtext(c, res, text, x, y, size, font, paint(rgb, 0.95 * a), track, align)
    g = skia.Paint()
    g.setBlendMode(skia.BlendMode.kDstIn)
    tile_rect(c, tex(res, "pencil", 256), r, BOARD.PENCIL_W, g, ox=x * 0.29, oy=y * 0.13, pad=pad_px(res))
    c.restore()


def torn_path(x0, y0, L, h, seed, torn_l=True, torn_r=True):
    """A strip of tape from (x0, y0), L long, h tall, with torn (zig-zag) ends."""
    p = skia.Path()
    j = min(h * 0.07, max(0.0, L * 0.25))
    n = 7
    p.moveTo(x0, y0)
    p.lineTo(x0 + L, y0)
    for i in range(1, n + 1):
        yy = y0 + h * i / n
        xx = x0 + L + (jit(seed, i) * j if torn_r else 0.0)
        p.lineTo(xx, yy)
    p.lineTo(x0, y0 + h)
    for i in range(n - 1, 0, -1):
        yy = y0 + h * i / n
        xx = x0 + (jit(seed + 7, i) * j if torn_l else 0.0)
        p.lineTo(xx, yy)
    p.close()
    return p


def draw_strip(c, res, x0, y0, L, h, rgb, a, seed=1, torn_l=True, torn_r=True, lift=0.0):
    if L <= 0.2 or a <= 0.01:
        return
    path = torn_path(x0, y0, L, h, seed, torn_l, torn_r)
    k = 1 + 3 * lift
    sp = paint(SHADOW, min(1.0, 0.28 * a * (1 + lift)), blur=h * 0.05 * k)
    c.save()
    c.translate(h * 0.02 * k, h * 0.05 * k)
    c.drawPath(path, sp)
    c.restore()
    r = path.getBounds().makeOutset(4, 4)
    c.saveLayer(r, None)
    p = lin(0, y0, 0, y0 + h, [mix(rgb, (255, 255, 255), 0.12), rgb, mix(rgb, (0, 0, 0), 0.12)], [0.0, 0.4, 1.0])
    p.setAlphaf(a)
    c.drawPath(path, p)
    tape_layer_finish(c, res, r, rgb, a, x0 * 0.31 + seed * 97, y0 * 0.17)
    c.restore()


def pencil_paint(a, w, rgb=PENCIL, dash=None):
    p = paint(rgb, 0.85 * a, stroke=w)
    p.setStrokeCap(skia.Paint.kRound_Cap)
    if dash:
        p.setPathEffect(skia.DashPathEffect.Make(list(dash), 0.0))
    return p


def placeholder(c, text, x, y, size, font, track, align, a):
    w = mw(text, size, font, track)
    x0 = x - w / 2 if align == "center" else x - w if align == "right" else x
    ch = cap(font) * size
    gp = pencil_paint(0.7 * a, max(8.0, size * 0.02), PENCIL, (size * 0.09, size * 0.07))
    c.drawRRect(rrect(x0 - size * 0.06, y - ch - size * 0.07, x0 + w + size * 0.06, y + size * 0.07, size * 0.04), gp)
    cy = y - ch / 2
    for k in (-1, 0, 1):
        c.drawCircle(x0 + w / 2 + k * size * 0.2, cy, size * 0.035, paint(PENCIL, 0.7 * a))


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


# ------------------------------------------------------------------ the wall
class Ground(Item):
    """Drafting film (tiled) and the blue design grid (no seams: a seam or tab at a frame edge read as a stray mark)."""
    z = -100

    def __init__(self):
        super().__init__(-5.0, None, None, False)

    def draw(self, c, res, t):
        v = res.view
        c.drawRect(v, paint(BG, 1.0))
        tile_rect(c, tex(res, "film", 1536), v, BOARD.FILM_TILE, None, ox=-211.0, oy=-97.0, pad=pad_px(res))
        k = res.screen_scale
        minor = paint(GRID_C, 0.20, stroke=max(4.0, 1.0 / k))
        major = paint(GRID_C, 0.50, stroke=max(8.0, 1.4 / k))
        step = 250.0
        x = math.floor(v.left() / step) * step
        while x < v.right():
            c.drawLine(x, v.top(), x, v.bottom(), major if abs(x / GRID - round(x / GRID)) < 1e-6 else minor)
            x += step
        y = math.floor(v.top() / step) * step
        while y < v.bottom():
            c.drawLine(v.left(), y, v.right(), y, major if abs(y / GRID - round(y / GRID)) < 1e-6 else minor)
            y += step


class Lamp(Item):
    """The light, multiplied over the wall and everything on it: cool blue shade lifted by a warm work-lamp pool
    over each cluster."""
    z = 50

    def __init__(self, pools, base=(166, 175, 194)):
        super().__init__(-5.0, None, None, False)
        self.pools, self.base = pools, base

    def draw(self, c, res, t):
        v = res.view
        lp = skia.Paint()
        lp.setBlendMode(skia.BlendMode.kMultiply)
        c.saveLayer(v, lp)
        c.drawRect(v, paint(self.base))
        for (x, y, rx, ry, rgb) in self.pools:
            r_ = max(rx, ry) * 1.4
            if x + r_ < v.left() or x - r_ > v.right() or y + r_ < v.top() or y - r_ > v.bottom():
                continue
            c.save()
            c.translate(x, y)
            c.scale(rx / ry, 1.0)
            p = rad(0, 0, ry * 1.3, [rgb, mix(rgb, self.base, 0.45), self.base + (0,)], [0.0, 0.55, 1.0])
            p.setBlendMode(skia.BlendMode.kLighten)
            c.drawRect(skia.Rect.MakeLTRB(-ry * 1.35, -ry * 1.35, ry * 1.35, ry * 1.35), p)
            c.restore()
        c.restore()


def tape_roll(c, res, x, y, r, rgb):
    """A roll of crepe tape stuck to the wall, seen face on: the tape ring, the cardboard core, the hole."""
    round_shadow(c, res, x + r * 0.12, y + r * 0.22, r * 1.25, r * 1.25, 0.55)
    c.drawCircle(x, y, r, rad(x - r * 0.3, y - r * 0.35, r * 1.6, [mix(rgb, (255, 255, 255), 0.25), rgb,
                                                                       mix(rgb, (0, 0, 0), 0.25)]))
    for k in range(4):
        c.drawCircle(x, y, r * (0.62 + 0.09 * k), paint(mix(rgb, (0, 0, 0), 0.35), 0.35, stroke=r * 0.012))
    c.drawCircle(x, y, r * 0.60, paint(CORE))
    c.drawCircle(x, y, r * 0.60, paint((150, 124, 88), 0.7, stroke=r * 0.02))
    c.drawCircle(x, y, r * 0.50, rad(x + r * 0.1, y + r * 0.15, r * 0.6, [(214, 212, 206), (190, 190, 186)]))
    c.drawCircle(x, y, r * 0.50, paint((120, 100, 70), 0.6, stroke=r * 0.015))


CAR = [  # a generic crossover side elevation (no real model): body outline, glasshouse, wheels, arches, door cuts
    ("poly", [(0.02, 0.86), (0.0, 0.70), (0.03, 0.58), (0.14, 0.50), (0.27, 0.46), (0.36, 0.22), (0.44, 0.08),
              (0.74, 0.07), (0.86, 0.12), (0.97, 0.40), (1.0, 0.58), (0.99, 0.86)], False),
    ("poly", [(0.37, 0.44), (0.45, 0.14), (0.62, 0.13), (0.62, 0.44)], True),
    ("poly", [(0.65, 0.44), (0.65, 0.13), (0.82, 0.15), (0.90, 0.42)], True),
    ("poly", [(0.62, 0.46), (0.62, 0.86)], False),
    ("poly", [(0.36, 0.46), (0.35, 0.86)], False),
    ("arc", 0.205, 0.86, 0.11), ("arc", 0.795, 0.86, 0.11),
    ("wheel", 0.205, 0.86, 0.085), ("wheel", 0.795, 0.86, 0.085),
    ("poly", [(0.31, 0.86), (0.69, 0.86)], False),
    ("poly", [(0.03, 0.62), (0.27, 0.56), (0.97, 0.52)], False),
]


class Decor(Item):
    """Spare tape rolls on the wall and the generic car drawn full width in tape along its top (z 20: under the
    light, over the film)."""
    z = 20

    def __init__(self, rolls, car=None):
        super().__init__(-5.0, None, None, False)
        self.rolls, self.car = rolls, car

    def draw(self, c, res, t):
        v = res.view
        for (x, y, r, rgb) in self.rolls:
            if v.left() - r < x < v.right() + r and v.top() - r < y < v.bottom() + r:
                tape_roll(c, res, x, y, r, rgb)
        if self.car is None:
            return
        x0, y0, w, h, wt = self.car
        if x0 > v.right() or x0 + w < v.left() or y0 > v.bottom() or y0 + h < v.top():
            return
        sh = pencil_paint(0.35, wt * 1.1, SHADOW)
        sh.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, wt * 0.3))
        tp = paint(TAPE_K, 0.92, stroke=wt)
        tp.setStrokeJoin(skia.Paint.kRound_Join)
        for part in CAR:
            if part[0] == "poly":
                pts = [(x0 + u * w, y0 + v_ * h) for u, v_ in part[1]]
                p = skia.Path()
                p.moveTo(*pts[0])
                for q in pts[1:]:
                    p.lineTo(*q)
                if part[2]:
                    p.close()
            else:
                _, u, v_, rr = part
                p = skia.Path()
                if part[0] == "arc":
                    p.addArc(skia.Rect.MakeLTRB(x0 + (u - rr * h / w) * w, y0 + (v_ - rr) * h,
                                                x0 + (u + rr * h / w) * w, y0 + (v_ + rr) * h), 180, 180)
                else:
                    p.addCircle(x0 + u * w, y0 + v_ * h, rr * h)
            c.save()
            c.translate(wt * 0.08, wt * 0.18)
            c.drawPath(p, sh)
            c.restore()
            c.drawPath(p, tp)
        pp = pencil_paint(0.6, 10, PENCIL, (60, 40))                    # the ground line in pencil
        c.drawLine(x0 - 300, y0 + h * (0.86 + 0.085), x0 + w + 300, y0 + h * (0.86 + 0.085), pp)


# ------------------------------------------------------------------ type rows
def draw_row(c, res, row, x, y, a, t):
    """One row. t (lands): before it nothing (or ph: a dashed pencil box where it will go); never a rolling number.
    Tape rows (kind k / r / g) are laid from the left (figures a whole word at a time) unless land=True: a figure
    presses down whole, a hair large and lifted, settling. Pencil rows (p / pd) write on from the left."""
    text, size = row["text"], row["size"]
    kind = row.get("kind", "k")
    font = row.get("font", "head" if kind in KIND else "labs")
    track = row.get("track", 0.0 if kind in KIND else 0.03)
    align = row.get("align", "left")
    if row.get("max_w"):
        size = min(size, fit(text, row["max_w"], font, track))
    tl = row.get("t")
    if row.get("t_off") is not None and t >= row["t_off"] + 0.3:
        return
    r, x0, w = _text_rect(text, size, font, x, y, track, align)
    ch = cap(font) * size
    if tl is not None and t < tl:
        if row.get("ph") and (row.get("ph_t") is None or t >= row["ph_t"]):
            placeholder(c, text, x, y, size, font, track, align, a * ramp(t, row.get("ph_t") or -9, 0.2))
        return
    u = 1.0 if tl is None else ease_out_cubic(ramp(t, tl, 0.10))
    if row.get("t_off") is not None:
        u *= 1 - ramp(t, row["t_off"], 0.25)
    aa = a * u * row.get("alpha", 1.0)
    if aa <= 0.01:
        return
    c.save()
    lift = 0.0
    wipe = (not row.get("land")) and tl is not None and tl > 0 and t < tl + row.get("wdur", 0.28)
    if wipe:
        k = ease_in_out(ramp(t, tl, row.get("wdur", 0.28)))
        if any(chh.isdigit() for chh in text):
            words = text.split(" ")
            ends, acc = [], ""
            for i_, wd in enumerate(words):
                acc = wd if i_ == 0 else acc + " " + wd
                ends.append(mw(acc, size, font, track))
            nshow = min(len(words), int(k * len(words)) + 1)
            xe = x0 + ends[nshow - 1] + size * 0.2
        else:
            xe = x0 - size * 0.2 + (w + size * 0.5) * k
        c.clipRect(skia.Rect.MakeLTRB(r.left() - size, r.top() - size, xe, r.bottom() + size))
        aa = a * row.get("alpha", 1.0)
    elif tl is not None and tl > 0 and t < tl + 0.22:
        lift = 1 - ramp(t, tl, 0.22)
        kk = 1.0 + 0.045 * lift
        cy_, cx_ = y - ch / 2, x0 + w / 2
        c.translate(cx_, cy_)
        c.scale(kk, kk)
        c.translate(-cx_, -cy_)
    if kind in KIND:
        draw_tape_text(c, res, text, x, y, size, font, row.get("rgb") or KIND[kind], aa, track, align, lift)
    else:
        draw_pencil_text(c, res, text, x, y, size, font, aa, PENCIL_D if kind == "pd" else PENCIL, track, align)
    c.restore()


class Type(It):
    """Rows of type. (x, y) = the anchor; rows: dict(text, dy (baseline), size, kind, font, t, ph, ph_t, land,
    max_w, dx, align, t_off, track)."""
    z = 40

    def __init__(self, x, y, rows, t_in=-5.0, t_out=None, w=CW, z=None):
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


# ------------------------------------------------------------------ tape laid to scale, pencil marks
class TapeBar(It):
    """A strip of tape laid to scale from (x0, y): L long, h tall, pulled off the roll from the left over dur from t
    (t <= -1: already there). A roll rides the leading end while it is laid."""
    z = 30

    def __init__(self, x0, y, L, h, rgb, t=-5.0, dur=0.5, seed=1, roll=True, torn=True):
        super().__init__(min(t, -5.0) if t <= -1 else t - 0.05, None, None, True)
        self.x0, self.y0, self.L, self.h, self.rgb = x0, y, L, h, rgb
        self.t, self.dur, self.seed, self.roll, self.torn = t, dur, seed, roll, torn

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 500, self.y0 - 900, self.x0 + self.L + 900, self.y0 + self.h + 900)

    def cues(self):
        return [("tape", self.t, 0.5, {"dur": self.dur})] if self.t > 0 else []

    def prog(self, t):
        return 1.0 if self.t <= -1 else ease_in_out(ramp(t, self.t, self.dur))

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        u = self.prog(t)
        if u <= 0.0:
            return
        L = self.L * u
        torn = self.torn and self.L > 60
        draw_strip(c, res, self.x0, self.y0, L, self.h, self.rgb, a, self.seed, torn_l=torn, torn_r=torn and u >= 1.0)
        if self.roll and 0.0 < u < 1.0 and self.L > 400:
            rr = self.h * 1.45
            tape_roll(c, res, self.x0 + L, self.y0 + self.h / 2 - rr * 0.15, rr, self.rgb)


class Pencil(It):
    """Pencil marks drawn on in time. shapes: dict(kind, t, dur, ...) with kind line (x0 y0 x1 y1), rect (x0 y0 x1
    y1; dashed), ellipse (cx cy rx ry), bracket (x y0 y1 d: a curly bracket opening left), tick (x y0 y1); w, dash,
    rgb optional."""
    z = 35

    def __init__(self, shapes, t_in=-5.0):
        super().__init__(t_in, None, None, True)
        self.shapes = shapes
        xs, ys = [], []
        for s in shapes:
            for k in ("x0", "x1", "cx", "x"):
                if k in s:
                    xs.append(s[k])
            for k in ("y0", "y1", "cy", "y"):
                if k in s:
                    ys.append(s[k])
        self.box = (min(xs) - 900, min(ys) - 900, max(xs) + 900, max(ys) + 900)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(*self.box)

    def cues(self):
        return [("pencil", s["t"], 0.35, {"dur": s.get("dur", 0.4)}) for s in self.shapes if s.get("t", -5) > 0]

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        for s in self.shapes:
            t0 = s.get("t", -5.0)
            if t < t0:
                continue
            u = 1.0 if t0 <= -1 else ease_in_out(ramp(t, t0, s.get("dur", 0.4)))
            w = s.get("w", 14.0)
            p = pencil_paint(a * s.get("alpha", 1.0), w, s.get("rgb", PENCIL), s.get("dash"))
            kind = s["kind"]
            path = skia.Path()
            if kind in ("line", "tick"):
                if kind == "tick":
                    x0 = x1 = s["x"]
                    y0, y1 = s["y0"], s["y1"]
                else:
                    x0, y0, x1, y1 = s["x0"], s["y0"], s["x1"], s["y1"]
                path.moveTo(x0, y0)
                path.lineTo(x0 + (x1 - x0) * u, y0 + (y1 - y0) * u)
            elif kind == "rect":
                x0, y0, x1, y1 = s["x0"], s["y0"], s["x1"], s["y1"]
                full = skia.Path()
                full.addRect(skia.Rect.MakeLTRB(x0, y0, x1, y1))
                path = partial(full, u)
            elif kind == "ellipse":
                full = skia.Path()
                full.addOval(skia.Rect.MakeLTRB(s["cx"] - s["rx"], s["cy"] - s["ry"], s["cx"] + s["rx"], s["cy"] + s["ry"]))
                path = partial(full, u * 1.06)
            elif kind == "bracket":
                x, y0, y1, d = s["x"], s["y0"], s["y1"], s["d"]
                ym = (y0 + y1) / 2
                full = skia.Path()
                full.moveTo(x - d * 0.3, y0)
                full.quadTo(x, y0, x, y0 + d * 0.5)
                full.lineTo(x, ym - d * 0.5)
                full.quadTo(x, ym, x + d * 0.5, ym)
                full.quadTo(x, ym, x, ym + d * 0.5)
                full.lineTo(x, y1 - d * 0.5)
                full.quadTo(x, y1, x - d * 0.3, y1)
                path = partial(full, u)
            c.drawPath(path, p)


def partial(path, u):
    if u >= 1.0:
        return path
    meas = skia.PathMeasure(path, False)
    out = skia.Path()
    total = 0.0
    lens = []
    while True:
        lens.append(meas.getLength())
        total += lens[-1]
        if not meas.nextContour():
            break
    meas = skia.PathMeasure(path, False)
    left = total * max(0.0, u)
    for L in lens:
        if left <= 0:
            break
        meas.getSegment(0, min(L, left), out, True)
        left -= L
        if not meas.nextContour():
            break
    return out


# ------------------------------------------------------------------ the calendar (line 7)
class Calendar(It):
    """Sep-Oct 2025 drawn in pencil as weeks (Mon-Sun): rows from Mon 1 Sep. Red tape runs over the days from 2 Sep
    to 7 Oct, one week at a time, from t_tape to t_tape + dur; pencil rings round 2 Sep and 8 Oct."""
    z = 32

    def __init__(self, x0, y0, cw, chh, t_tape, dur, t_ring1, t_ring2, t_in=-5.0):
        super().__init__(t_in, None, None, True)
        self.x0, self.y0, self.cw, self.ch = x0, y0, cw, chh
        self.t_tape, self.dur, self.t_r1, self.t_r2 = t_tape, dur, t_ring1, t_ring2
        self.days = []                                                   # (label, row, col)
        for d in range(1, 31):
            k = d - 1
            self.days.append((str(d), k // 7, k % 7, (9, d)))
        for d in range(1, 13):
            k = 30 + d - 1
            self.days.append(("OCT 1" if d == 1 else str(d), k // 7, k % 7, (10, d)))
        self.rows = 6

    def cell(self, row, colm):
        return self.x0 + colm * self.cw, self.y0 + row * self.ch

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 600, self.y0 - 700, self.x0 + 7 * self.cw + 600,
                                  self.y0 + self.rows * self.ch + 700)

    def cues(self):
        out = [("tape", self.t_tape + k * self.dur / self.rows, 0.35, {"dur": self.dur / self.rows})
               for k in range(self.rows)]
        out += [("pencil", self.t_r1, 0.3, {"dur": 0.35}), ("pencil", self.t_r2, 0.3, {"dur": 0.35})]
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t)
        if a <= 0.01:
            return
        x0, y0, cw, chh = self.x0, self.y0, self.cw, self.ch
        gp = pencil_paint(0.55 * a, 7)
        for r in range(self.rows + 1):
            c.drawLine(x0, y0 + r * chh, x0 + 7 * cw, y0 + r * chh, gp)
        for k in range(8):
            c.drawLine(x0 + k * cw, y0, x0 + k * cw, y0 + self.rows * chh, gp)
        hs = 150.0
        for k, d in enumerate("MTWTFSS"):
            draw_pencil_text(c, res, d, x0 + k * cw + cw / 2, y0 - 70, hs, "lab", a * 0.9, PENCIL, 0.0, "center")
        ds = 150.0
        for (lab, r, k, md) in self.days:
            xx, yy = self.cell(r, k)
            rgb = PENCIL_D
            draw_pencil_text(c, res, lab, xx + 36, yy + 36 + cap("mono") * ds, ds if len(lab) < 4 else ds * 0.86,
                             "mono", a, rgb, 0.0, "left")
        # red tape over 2 Sep .. 7 Oct, one week (row) at a time
        spans = []                                                        # (row, col_from, col_to inclusive)
        spans.append((0, 1, 6))
        for r in (1, 2, 3, 4):
            spans.append((r, 0, 6))
        spans.append((5, 0, 1))
        per = self.dur / len(spans)
        for i, (r, c0, c1) in enumerate(spans):
            u = ease_in_out(ramp(t, self.t_tape + i * per, per))
            if u <= 0:
                continue
            xa, ya = self.cell(r, c0)
            L = (c1 - c0 + 1) * cw - 60
            hh = chh * 0.34
            draw_strip(c, res, xa + 30, ya + chh * 0.50, L * u, hh, TAPE_R, a * 0.93, seed=40 + i,
                       torn_r=u >= 1.0)
        for (tt, (r, k), rgb) in ((self.t_r1, (0, 1), TAPE_R), (self.t_r2, (5, 2), TAPE_G)):
            if t < tt:
                continue
            u = ease_in_out(ramp(t, tt, 0.35))
            xx, yy = self.cell(r, k)
            full = skia.Path()
            full.addOval(skia.Rect.MakeLTRB(xx - 40, yy - 30, xx + cw + 40, yy + chh + 30))
            c.drawPath(partial(full, u * 1.05), pencil_paint(a, 22, mix(rgb, (0, 0, 0), 0.1)))


# ------------------------------------------------------------------ price tags (line 11)
class Tags(It):
    """Two manila price tags on strings, pinned to the wall; at t_strike a strip of red tape crosses both."""
    z = 34

    def __init__(self, x0, y0, w, h, gap, labels, t_strike, t_in=-5.0):
        super().__init__(t_in, None, None, True)
        self.x0, self.y0, self.w, self.h, self.gap, self.labels, self.t_s = x0, y0, w, h, gap, labels, t_strike

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 700, self.y0 - 900, self.x0 + 2 * self.w + self.gap + 700,
                                  self.y0 + self.h + 700)

    def cues(self):
        return [("rip", self.t_s, 0.55, {})]

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t)
        if a <= 0.01:
            return
        for i, lab in enumerate(self.labels):
            x = self.x0 + i * (self.w + self.gap)
            y = self.y0
            rot = (-3.0, 2.5)[i]
            c.save()
            c.rotate(rot, x + self.w / 2, y)
            c.drawLine(x + self.w * 0.18, y + self.h * 0.5, x + self.w * 0.45, y - 420, pencil_paint(a, 9, (120, 110, 96)))
            path = skia.Path()
            cut = self.h * 0.32
            path.moveTo(x + cut, y)
            path.lineTo(x + self.w, y)
            path.lineTo(x + self.w, y + self.h)
            path.lineTo(x + cut, y + self.h)
            path.lineTo(x, y + self.h - cut)
            path.lineTo(x, y + cut)
            path.close()
            c.save()
            c.translate(14, 26)
            c.drawPath(path, paint(SHADOW, 0.25 * a, blur=22))
            c.restore()
            c.drawPath(path, lin(x, y, x + self.w, y + self.h, [mix(TAG, (255, 255, 255), 0.15), TAG]))
            c.drawPath(path, paint((150, 126, 86), 0.6 * a, stroke=6))
            c.drawCircle(x + self.w * 0.18, y + self.h * 0.5, self.h * 0.07, paint((200, 196, 188), a))
            c.drawCircle(x + self.w * 0.18, y + self.h * 0.5, self.h * 0.07, paint((120, 100, 70), a, stroke=8))
            s = min(self.h * 0.42, fit(lab, self.w * 0.66, "head"))
            draw_tape_text(c, res, lab, x + self.w * 0.32, y + self.h / 2 + cap("head") * s / 2, s, "head", TAPE_K, a)
            c.restore()
        if t >= self.t_s:
            u = ease_in_out(ramp(t, self.t_s, 0.4))
            L = 2 * self.w + self.gap + 400
            c.save()
            c.rotate(-7.0, self.x0 - 200, self.y0 + self.h / 2)
            draw_strip(c, res, self.x0 - 200, self.y0 + self.h / 2 - 95, L * u, 190, TAPE_R, a * 0.95, seed=77,
                       torn_r=u >= 1.0)
            c.restore()


# ------------------------------------------------------------------ the bands and the fixed lines
class Band(Item):
    """Bottom: from y down, the film in shade (opaque: nothing behind the captions). Top: a faint shade."""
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
            tile_rect(c, tex(res, "film", 1536), res.view, BOARD.FILM_TILE, None, ox=-211.0, oy=-97.0, pad=pad_px(res))
            c.restore()
            mp = paint((150, 156, 170), 1.0)
            mp.setBlendMode(skia.BlendMode.kMultiply)
            c.drawRect(r, mp)
            c.drawRect(r, lin(0, y0, 0, Hh, [(0, 0, 0, 10), (0, 0, 0, 40), (0, 0, 0, 90)], [0.0, 0.4, 1.0]))
        else:
            c.drawRect(r, lin(0, 0, 0, y0, [(10, 14, 24, 90), (10, 14, 24, 20)]))
        mk = lin(0, y0, 0, y1, [(0, 0, 0, 0), (0, 0, 0, 255)])
        mk.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(skia.Rect.MakeLTRB(0, min(y0, y1), W, max(y0, y1)), mk)
        c.restore()
        c.restore()


class Disclaimer(Item):
    """The fixed lines just under the scene, all film long, dark graphite on the shaded film."""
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
            dtext(c, res, s, x, y, fs, "labs", paint((255, 255, 255), 0.35, blur=fs * 0.15), 0.02, "center")
            dtext(c, res, s, x, y, fs, "labs", paint((34, 36, 44), 0.92), 0.02, "center")
        c.restore()


# ------------------------------------------------------------------ the film
def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    BOARD.make()
    look = dict(board="film.png", bg=BG, grade=(1.0, 1.0, 1.0), grain=0.012, glow=0.05, vignette=0.34,
                curve=0.10, dim=DIM)
    film = Film(dur, fps=30, look=look)
    kit.use_look("studio")
    film.fade_in, film.fade_out = 0.0, 0.0                       # the last frame IS the first frame
    film.room_tone = []
    add = film.add
    film._frames = []

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.20, zmax=1.6, radius=None):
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

    def capy(font, size):
        return cap(font) * size

    # ------------------------------------------------------------ word times
    t1_dollars, t1_tata, t1_thousand = W(1, "dollars"), W(1, "Tata"), W(1, "thousand")
    t2_five, t2_money = W(2, "five"), W(2, "money")
    t3_tata, t3_less, t3_half = W(3, "Tata"), W(3, "less"), W(3, "half.")
    t4_losing, t4_bill, t4_focus = W(4, "Losing"), W(4, "billions,"), W(4, "focus")
    t5_fiscal, t5_two, t5_before = W(5, "fiscal"), W(5, "two point"), W(5, "before")
    t6_best, t6_nearly, t6_whole, t6_infl = W(6, "best"), W(6, "nearly"), W(6, "whole"), W(6, "inflation.")
    t7_sept, t7_cyber, t7_stopped = W(7, "September"), W(7, "cyber"), W(7, "stopped")
    t8_tariffs, t8_next, t8_fourteen = W(8, "tariffs"), W(8, "next"), W(8, "fourteen")
    t9_latest, t9_sept, t9_six = W(9, "Latest"), W(9, "September"), W(9, "six million")
    t10_worth, t10_owner, t10_earn, t10_every = W(10, "worth"), W(10, "owner"), W(10, "earn,"), W(10, "every")
    t11_last, t11_paid = W(11, "last"), W(11, "paid.")
    t12_bargain = W(12, "bargain")

    # ============================================================ A HOOK (frame 0; lines 1, 12)
    mark = len(film.items)
    x0 = XL0
    ks = min(300.0, fit(F.A_KICK, CW, "head"))
    ya1 = R0 + capy("head", ks)
    bs = min(1250.0, fit(F.A_BIG, CW, "head"))
    ya2 = ya1 + 200 + capy("head", bs)
    fs_ = min(300.0, fit(F.A_FOR, CW, "head"))
    ya3 = ya2 + 210 + capy("head", fs_)
    tick_s = 150.0
    ya4 = ya3 + 250 + capy("lab", tick_s)                                  # the scale's tick labels
    bar_y = ya4 + 70
    bar_h = 250.0
    key_s = min(165.0, fit(F.A_KEY, CW, "labs", 0.03))
    ya5 = bar_y + bar_h + 150 + capy("labs", key_s)
    qs = min(560.0, fit(F.A_Q, CW, "head"))
    ya6 = ya5 + 260 + capy("head", qs)
    ns = min(165.0, fit(F.A_INR, CW, "labs", 0.03))
    ya7 = ya6 + 200 + capy("labs", ns)
    ss = min(150.0, fit(F.A_SRC, CW, "labs", 0.03))
    ya8 = ya7 + 110 + capy("labs", ss)
    add(Type(x0, 0.0, [
        row(F.A_KICK, ya1, ks, kind="k"),
        row(F.A_BIG, ya2, bs, kind="k"),
        row(F.A_FOR, ya3, fs_, kind="k"),
        row("$0", ya4, tick_s, kind="p", font="lab", align="center"),
        row("$1B", ya4, tick_s, kind="p", font="lab", align="center", dx=GRID),
        row("$2B", ya4, tick_s, kind="p", font="lab", align="center", dx=2 * GRID),
        row(F.usd_b(F.PRICE_USD), bar_y + bar_h * 0.5 + capy("head", 230) / 2, 230, kind="k", dx=F.L_PRICE + 110),
        row(F.A_KEY, ya5, key_s, kind="p"),
        row(F.A_Q, ya6, qs, kind="r"),
        row(F.A_INR, ya7, ns, kind="pd"),
        row(F.A_SRC, ya8, ss, kind="p"),
    ]))
    add(TapeBar(x0, bar_y, F.L_PRICE, bar_h, TAPE_K, t=-5.0, seed=5))
    add(Pencil([dict(kind="tick", x=x0 + k * GRID, y0=bar_y - 60, y1=bar_y + bar_h + 60, w=10, t=-5.0)
                for k in range(4)]))
    w_all, w_pre = mw(F.A_FOR, fs_, "head"), mw(F.A_FOR[:-4], fs_, "head")
    assert F.A_FOR.endswith(str(F.DEAL_YEAR))
    k_pre = mw("THE PRICE ", ks, "head")
    assert F.A_KICK.startswith("THE PRICE TATA MOTORS")
    marks = add(Pencil([
        dict(kind="line", x0=x0 + k_pre, y0=ya1 + 60, x1=x0 + k_pre + mw("TATA MOTORS", ks, "head"), y1=ya1 + 52,
             w=12, t=t1_tata, dur=0.35, rgb=PENCIL_D),
        dict(kind="line", x0=x0 + 10, y0=ya2 + 95, x1=x0 + mw(F.A_BIG, bs, "head"), y1=ya2 + 80, w=18,
             t=t1_dollars, dur=0.45, rgb=PENCIL_D),
        dict(kind="ellipse", cx=x0 + (w_all + w_pre) / 2 + 10, cy=ya3 - capy("head", fs_) / 2,
             rx=(w_all - w_pre) / 2 + 90, ry=capy("head", fs_) * 0.95, w=16, t=t1_thousand, dur=0.45, rgb=TAPE_R),
    ]))
    marks.t_out = E(11) - 0.35                              # gone before the glide home: the loop's frame stays clean
    bA = (x0 - 40, R0 - 60, x0 + CW + 40, ya8 + 110)
    own_since("A", mark)

    # ============================================================ B WHAT FORD PAID (lines 2, 3)
    mark = len(film.items)
    hb = min(430.0, fit(F.B_HEAD, CW, "head"))
    yb1 = R1 + capy("head", hb)
    lbl = 280.0                                          # the figures beside each tape
    pl = 195.0                                           # their pencil labels
    strip_h = 210.0
    yb2 = yb1 + 250 + capy("head", lbl)                  # $2.5B / JAGUAR 1989
    sj = yb2 + 80
    yb3 = sj + strip_h + 190 + capy("head", lbl)          # $2.7B / LAND ROVER 2000
    sl = yb3 + 80
    sum_s = 380.0
    yb4 = sl + strip_h + 210 + capy("head", sum_s)       # = $5.2B
    sl_s = min(170.0, fit(F.B_SUM_L, CW, "labs", 0.03))
    yb4b = yb4 + 120 + capy("labs", sl_s)
    yb5 = yb4b + 260 + capy("head", lbl)                 # $2.3B / TATA MOTORS 2008
    st = yb5 + 80
    half_s = 165.0
    yb6 = st + strip_h + 130 + capy("labs", half_s)       # HALF OF $5.2B = $2.6B (under the tick)
    us = 420.0
    yb7 = yb6 + 170 + capy("head", us)                   # UNDER HALF
    nts = min(150.0, fit(F.B_NOTE, CW, "labs", 0.03))
    yb8 = yb7 + 160 + capy("labs", nts)
    yb9 = yb8 + 100 + capy("labs", nts)
    wj = mw(F.B_JAG, lbl, "head")
    add(Type(XL0, 0.0, [
        row(F.B_HEAD, yb1, hb, kind="k", t=L(2) - 0.35),
        row(F.B_JAG, yb2, lbl, kind="k", t=t2_five - 0.35, land=True),
        row(F.B_JAG_L, yb2, pl, kind="p", font="lab", dx=wj + 90, t=t2_five - 0.3),
        row(F.B_LR, yb3, lbl, kind="k", t=t2_five - 0.05, land=True),
        row(F.B_LR_L, yb3, pl, kind="p", font="lab", dx=wj + 90, t=t2_five),
        row(F.B_SUM, yb4, sum_s, kind="k", t=t2_five + 0.1, land=True, ph=True, ph_t=L(2) - 0.2),
        row(F.B_SUM_L, yb4b, sl_s, kind="pd", t=t2_money - 0.1),
        row(F.B_TATA, yb5, lbl, kind="k", t=t3_tata - 0.05, land=True),
        row(F.B_TATA_L, yb5, pl, kind="p", font="lab", dx=wj + 90, t=t3_tata),
        row(F.B_HALF, yb6, half_s, kind="pd", align="center", dx=F.L_HALF, t=t3_less - 0.1),
        row(F.B_LESS, yb7, us, kind="r", t=t3_half - 0.1),
        row(F.B_NOTE, yb8, nts, kind="p", t=t3_half + 0.2),
        row(F.B_SRC, yb9, nts, kind="p", t=L(2)),
    ]))
    add(TapeBar(XL0, sj, F.L_JAG, strip_h, TAPE_K, t=t2_five - 0.35, dur=0.45, seed=11))
    add(TapeBar(XL0, sl, F.L_LR, strip_h, TAPE_K, t=t2_five - 0.05, dur=0.45, seed=12))
    add(TapeBar(XL0, st, F.L_PRICE, strip_h, TAPE_K, t=t3_tata - 0.05, dur=0.45, seed=13))
    add(Pencil([
        dict(kind="bracket", x=XL0 + F.L_LR + 120, y0=sj - 20, y1=sl + strip_h + 20, d=110, w=12, t=t2_five + 0.1,
             dur=0.35),
        dict(kind="tick", x=XL0 + F.L_HALF, y0=yb4b + 90, y1=st + strip_h + 60, w=12, dash=(50, 34), t=t3_less - 0.25,
             dur=0.35),
        dict(kind="tick", x=XL0, y0=sj - 100, y1=st + strip_h + 60, w=10, t=L(2) - 0.2, dur=0.3),
    ]))
    bB = (XL0 - 40, R1 - 60, XL0 + CW + 40, yb9 + 110)
    own_since("B", mark)

    # ============================================================ C CASH-HUNGRY FORD (line 4)
    mark = len(film.items)
    wy = 220.0
    yc0 = R2 + capy("labs", wy)
    hc = min(520.0, fit(F.C_HEAD, CW, "head"))
    yc1 = yc0 + 170 + capy("head", hc)
    n6 = min(900.0, fit(F.C_L06, CW * 0.72, "head"))
    yc2 = yc1 + 280 + capy("head", n6)
    l6s = 220.0
    yc3 = yc2 + 150 + capy("lab", l6s)
    s6 = yc3 + 90
    yc4 = s6 + strip_h + 360 + capy("head", n6 * 0.72)
    yc5 = yc4 + 150 + capy("lab", l6s)
    s7 = yc5 + 90
    yc6 = s7 + strip_h + 200 + capy("labs", 165)
    yc7 = yc6 + 100 + capy("labs", 150)
    add(Type(XL0, 0.0, [
        row(F.C_WHY, yc0, wy, kind="p", t=L(4) - 0.35),
        row(F.C_HEAD, yc1, hc, kind="k", t=L(4) - 0.3),
        row(F.C_L06, yc2, n6, kind="r", t=t4_bill - 0.05, land=True, ph=True, ph_t=L(4) - 0.3),
        row(F.C_L06_L, yc3, l6s, kind="p", font="lab", t=t4_bill),
        row(F.C_L07, yc4, n6 * 0.72, kind="r", t=t4_bill + 0.35, land=True, ph=True, ph_t=L(4) - 0.3),
        row(F.C_L07_L, yc5, l6s, kind="p", font="lab", t=t4_bill + 0.4),
        row("TO SCALE: 12.6 SQUARES, OFF THE WALL " + F.ARROW, yc6, 165.0, kind="pd", t=t4_focus - 0.3),
        row(F.C_SRC, yc7, 150.0, kind="p", t=L(4)),
    ]))
    assert abs(F.FORD_LOSS_2006_USD * F.PX_PER_USD - 12600) < 1e-6
    add(TapeBar(XL0, s6, F.FORD_LOSS_2006_USD * F.PX_PER_USD, strip_h, TAPE_R, t=t4_bill, dur=0.9, seed=21))
    add(TapeBar(XL0, s7, F.FORD_LOSS_2007_USD * F.PX_PER_USD, strip_h, TAPE_R, t=t4_bill + 0.35, dur=0.45, seed=22))
    bC = (XL0 - 40, R2 - 60, XL0 + CW + 40, yc7 + 110)
    own_since("C", mark)

    # ============================================================ D FY2025 AND THE TRUE SCALE (lines 5, 6)
    mark = len(film.items)
    ys_ = 430.0
    yd1 = R3 + capy("head", ys_)
    wyr = mw(F.D_YEAR, ys_, "head")
    yl_s = min(220.0, fit(F.D_YEAR_L, CW - wyr - 120, "lab", 0.03))
    db = min(1000.0, fit(F.D_BIG, CW, "head"))
    yd2 = yd1 + 240 + capy("head", db)
    dw = min(185.0, fit(F.D_WHAT, CW, "labs", 0.03))
    yd3 = yd2 + 190 + capy("labs", dw)
    bst = min(330.0, fit(F.D_BEST, CW, "head"))
    yd4 = yd3 + 330 + capy("head", bst)
    yd5 = yd4 + 300 + capy("lab", tick_s)                  # tick labels
    pls = min(230.0, fit(F.D_P, CW, "head"))
    yd6 = yd5 + 190 + capy("head", pls)                    # TATA'S PRICE, 2008: $2.3B
    sp_ = yd6 + 70
    prs = min(165.0, fit(F.D_PR, CW, "labs", 0.03))
    yd7 = sp_ + strip_h + 110 + capy("labs", prs)
    gls = pls
    yd8 = yd7 + 230 + capy("head", gls)                    # FY25 PROFIT ~ $3.2B
    sg = yd8 + 70
    fxs = min(160.0, fit(F.D_G_FX, CW, "labs", 0.03))
    yd9 = sg + strip_h + 110 + capy("labs", fxs)
    shs = min(300.0, fit(F.D_SHARE, CW, "head"))
    yd10 = yd9 + 260 + capy("head", shs)
    yd11 = yd10 + 160 + capy("labs", 150)
    add(Type(XL0, 0.0, [
        row(F.D_YEAR, yd1, ys_, kind="k", t=L(5) - 0.35, t_off=t6_best + 0.2),
        row(F.D_YEAR_L, yd1, yl_s, kind="p", font="lab", dx=wyr + 110, t=t5_fiscal, t_off=t6_best + 0.2),
        row(F.D_BIG, yd2, db, kind="g", t=t5_two - 0.03, land=True, ph=True, ph_t=L(5) - 0.3, t_off=t6_best + 0.2),
        row(F.D_WHAT, yd3, dw, kind="pd", t=t5_before - 0.15, t_off=t6_best + 0.2),
        row(F.D_BEST, yd4, bst, kind="k", t=t6_best - 0.08),
        row("$0", yd5, tick_s, kind="p", font="lab", align="center", t=t6_best),
        row("$1B", yd5, tick_s, kind="p", font="lab", align="center", dx=GRID, t=t6_best),
        row("$2B", yd5, tick_s, kind="p", font="lab", align="center", dx=2 * GRID, t=t6_best),
        row("$3B", yd5, tick_s, kind="p", font="lab", align="center", dx=3 * GRID, t=t6_best),
        row(F.D_P, yd6, pls, kind="k", t=t6_best + 0.1),
        row(F.D_PR, yd7, prs, kind="pd", t=t6_infl - 0.1),
        row(F.D_G, yd8, gls, kind="g", t=t6_nearly - 0.2, ph=True, ph_t=t6_best),
        row(F.D_G_FX, yd9, fxs, kind="p", t=t6_nearly),
        row(F.D_SHARE, yd10, shs, kind="k", t=t6_infl + 0.05, ph=True, ph_t=t6_nearly),
        row(F.D_SRC, yd11, 150.0, kind="p", t=L(5)),
    ]))
    add(TapeBar(XL0, sp_, F.L_PRICE, strip_h, TAPE_K, t=t6_best + 0.1, dur=0.4, seed=31))
    add(TapeBar(XL0, sg, F.L_FY25, strip_h, TAPE_G, t=t6_nearly - 0.2, dur=0.55, seed=32))
    add(Pencil([dict(kind="tick", x=XL0 + k * GRID, y0=sp_ - 110, y1=sg + strip_h + 60, w=9, t=t6_best, dur=0.3)
                for k in range(4)] + [
        dict(kind="rect", x0=XL0 + F.L_PRICE, y0=sp_, x1=XL0 + F.L_PRICE_REAL, y1=sp_ + strip_h, w=12,
             dash=(44, 30), t=t6_whole, dur=0.45, rgb=PENCIL_D),
    ]))
    bD5 = (XL0 - 40, R3 - 60, XL0 + CW + 40, yd4 + 140)
    bD6 = (XL0 - 40, yd3 + 60, XL0 + CW + 40, yd11 + 110)
    bD = (XL0 - 40, R3 - 60, XL0 + CW + 40, yd11 + 110)
    own_since("D", mark)

    # ============================================================ E THE CYBER ATTACK (line 7)
    mark = len(film.items)
    es = min(560.0, fit(F.E_HEAD, CW, "head"))
    ye1 = R3 + capy("head", es)
    ss2 = min(310.0, fit(F.E_SUB, CW, "head"))
    ye2 = ye1 + 170 + capy("head", ss2)
    ml = 200.0
    ye3 = ye2 + 250 + capy("lab", ml)                      # SEP 2025
    cal_y = ye3 + 230
    cw_, chh = CW / 7, 300.0
    cal = add(Calendar(XR0, cal_y, cw_, chh, t7_cyber - 0.05, max(0.9, t7_stopped + 0.35 - t7_cyber), t7_cyber - 0.1,
                       t7_stopped + 0.3, t_in=L(7) - 0.35))
    ye4 = cal_y + 6 * chh + 230 + capy("lab", 190)
    ye4b = ye4 + 110 + capy("lab", 190)
    dys = 420.0
    ye5 = ye4b + 230 + capy("head", dys)
    ye6 = ye5 + 170 + capy("labs", 150)
    add(Type(XR0, 0.0, [
        row(F.E_HEAD, ye1, es, kind="r", t=L(7) - 0.3),
        row(F.E_SUB, ye2, ss2, kind="k", t=t7_stopped - 0.05),
        row(F.E_M1, ye3, ml, kind="p", font="lab", t=L(7) - 0.2),
        row(F.E_ANN, ye4, 190.0, kind="pd", font="lab", t=t7_cyber),
        row(F.E_RES, ye4b, 190.0, kind="pd", font="lab", t=t7_stopped + 0.3),
        row(F.E_DAYS, ye5, dys, kind="r", t=t7_stopped + 0.45, land=True, ph=True, ph_t=t7_cyber),
        row(F.E_SRC, ye6, 150.0, kind="p", t=L(7)),
    ]))
    bE = (XR0 - 40, R3 - 60, XR0 + CW + 40, ye6 + 110)
    own_since("E", mark)

    # ============================================================ F FY2026 (line 8)
    mark = len(film.items)
    t_push = t8_fourteen + 0.75                             # the camera drops from the causes to £14M and the scale
    yf1 = R2 + capy("head", ys_)
    wyf = mw(F.F_YEAR, ys_, "head")
    fyl = min(220.0, fit(F.F_YEAR_L, CW - wyf - 120, "lab", 0.03))
    wys = min(290.0, fit(F.F_WHY, CW, "head"))
    yf8 = yf1 + 250 + capy("head", wys)
    t1, t2 = F.F_TARIFF.split(": ", 1)
    tf1 = t1 + ": " + t2.split(" WITHIN")[0]
    tf2 = "WITHIN" + t2.split(" WITHIN")[1]
    assert (tf1 + " " + tf2) == F.F_TARIFF
    trs = min(170.0, fit(tf1, CW, "labs", 0.03), fit(tf2, CW, "labs", 0.03))
    yf9 = yf8 + 170 + capy("labs", trs)
    yf10 = yf9 + 90 + capy("labs", trs)
    fsrc = min(150.0, fit(F.F_SRC, CW, "labs", 0.03))
    yf10s = yf10 + 110 + capy("labs", fsrc)
    fb = min(1000.0, fit(F.F_BIG, CW * 0.45, "head"))
    yf2 = yf10s + 330 + capy("head", fb)                    # £14M, with AFTER TAX / -£244M beside it
    wb = mw(F.F_BIG, fb, "head")
    pat1, pat2 = F.F_PAT.split(": ")
    pat1 += ":"
    p2s = min(430.0, fit(pat2, CW - wb - 220, "head"))
    p1s = min(230.0, fit(pat1, CW - wb - 220, "head"))
    fws = min(185.0, fit(F.F_WHAT, CW * 0.85, "labs", 0.03))
    yf3 = yf2 + 180 + capy("labs", fws)
    yf5 = yf3 + 330 + capy("lab", tick_s)                   # the scale's tick labels
    gy = yf5 + 120                                          # the ghost row and the stub
    gh = strip_h
    yf6 = gy + gh + 240 + capy("head", 250)                 # FY26 ~ $19M (the stub's label)
    yf7 = yf6 + 110 + capy("labs", 160)
    off = dict(t_off=t_push - 0.05)
    add(Type(XR0, 0.0, [
        row(F.F_YEAR, yf1, ys_, kind="k", t=L(8) - 0.35, **off),
        row(F.F_YEAR_L, yf1, fyl, kind="p", font="lab", dx=wyf + 110, t=t8_next, **off),
        row(F.F_WHY, yf8, wys, kind="k", t=t8_tariffs - 0.25, **off),
        row(tf1, yf9, trs, kind="p", t=t8_tariffs - 0.05, **off),
        row(tf2, yf10, trs, kind="p", t=t8_tariffs + 0.05, **off),
        row(F.F_SRC, yf10s, fsrc, kind="p", t=L(8), **off),
        row(F.F_BIG, yf2, fb, kind="g", t=t8_fourteen - 0.03, land=True, ph=True, ph_t=L(8) - 0.3),
        row(pat1, yf2 - capy("head", p2s) - 120, p1s, kind="r", dx=wb + 220, t=t8_fourteen + 0.3),
        row(pat2, yf2, p2s, kind="r", dx=wb + 220, t=t8_fourteen + 0.3, land=True, ph=True, ph_t=L(8) - 0.3),
        row(F.F_WHAT, yf3, fws, kind="pd", t=t8_fourteen + 0.1),
        row("$0", yf5, tick_s, kind="p", font="lab", align="center", t=t_push - 0.2),
        row("$1B", yf5, tick_s, kind="p", font="lab", align="center", dx=GRID, t=t_push - 0.2),
        row("$2B", yf5, tick_s, kind="p", font="lab", align="center", dx=2 * GRID, t=t_push - 0.2),
        row("$3B", yf5, tick_s, kind="p", font="lab", align="center", dx=3 * GRID, t=t_push - 0.2),
        row(F.F_GHOST, gy + gh / 2 + capy("lab", 150) / 2, 150.0, kind="p", font="lab", dx=1.5 * GRID,
            align="center", t=t_push),
        row(F.F_STUB, yf6, 250.0, kind="g", t=t_push + 0.45, ph=True, ph_t=t_push),
        row(F.F_STUB_FX, yf7, 160.0, kind="p", t=t_push + 0.55),
    ]))
    add(Pencil([dict(kind="tick", x=XR0 + k * GRID, y0=gy - 110, y1=gy + gh + 60, w=9, t=t_push - 0.2, dur=0.3)
                for k in range(1, 4)] + [
        dict(kind="rect", x0=XR0, y0=gy, x1=XR0 + F.L_FY25, y1=gy + gh, w=12, dash=(44, 30), t=t_push - 0.1,
             dur=0.5, rgb=PENCIL_D),
        dict(kind="ellipse", cx=XR0 + 9, cy=gy + gh / 2, rx=170, ry=200, w=16, t=t_push + 0.3, dur=0.4,
             rgb=TAPE_G),
        dict(kind="line", x0=XR0 + 130, y0=gy + gh + 190, x1=XR0 + 60, y1=gy + gh + 70, w=14, t=t_push + 0.45,
             dur=0.2, rgb=TAPE_G),
    ]))
    stub = add(TapeBar(XR0, gy, F.L_FY26, gh, TAPE_G, t=t_push + 0.35, dur=0.15, seed=41, roll=False, torn=False))
    stub.z = 36                                             # over the ghost's dashed edge
    bF8 = (XR0 - 40, R2 - 60, XR0 + CW + 40, yf3 + 120)
    bF = (XR0 - 40, R2 - 60, XR0 + CW + 40, yf7 + 110)
    stub_box = (XR0 - 300, yf2 - capy("head", fb) - 80, XR0 + 2900, yf7 + 130)
    own_since("F", mark)

    # ============================================================ G THE LATEST QUARTER, THE OWNER TODAY (line 9)
    mark = len(film.items)
    gs1 = min(430.0, fit(F.G_HEAD, CW, "head"))
    yg1 = R1 + capy("head", gs1)
    gs2 = min(300.0, fit(F.G_HEAD_L, CW, "head"))
    yg2 = yg1 + 170 + capy("head", gs2)
    gb = min(1150.0, fit(F.G_BIG, CW * 0.5, "head"))
    yg3 = yg2 + 240 + capy("head", gb)
    gws = min(185.0, fit(F.G_WHAT, CW, "labs", 0.03))
    yg4 = yg3 + 190 + capy("labs", gws)
    gps = min(220.0, fit(F.G_PREV, CW, "lab", 0.03))
    yg5 = yg4 + 220 + capy("lab", gps)
    ges = min(240.0, fit(F.G_EXC, CW, "head"))
    yg6 = yg5 + 250 + capy("head", ges)
    gos = 180.0
    yg7 = yg6 + 330 + capy("labs", gos)
    go2 = min(290.0, fit(F.G_OWN2, CW, "head"))
    yg8 = yg7 + 120 + capy("head", go2)
    go3 = min(170.0, fit(F.G_OWN3, CW, "labs", 0.03))
    yg9 = yg8 + 130 + capy("labs", go3)
    src1, src2 = F.G_SRC.split(F.DOT + "TATA")
    src2 = "TATA" + src2
    assert src1 + F.DOT + src2 == F.G_SRC
    gss = min(150.0, fit(src1, CW, "labs", 0.03), fit(src2, CW, "labs", 0.03))
    yg10 = yg9 + 170 + capy("labs", gss)
    yg11 = yg10 + 90 + capy("labs", gss)
    add(Type(XR0, 0.0, [
        row(F.G_HEAD, yg1, gs1, kind="k", t=L(9) - 0.35),
        row(F.G_HEAD_L, yg2, gs2, kind="k", t=t9_sept - 0.05, ph=True, ph_t=L(9) - 0.3),
        row(F.G_BIG, yg3, gb, kind="g", t=t9_six - 0.03, land=True, ph=True, ph_t=L(9) - 0.3),
        row(F.G_WHAT, yg4, gws, kind="pd", t=t9_six + 0.1),
        row(F.G_PREV, yg5, gps, kind="p", font="lab", t=t9_six + 0.3, ph=True, ph_t=L(9) - 0.3),
        row(F.G_EXC, yg6, ges, kind="r", t=t9_six + 0.55, ph=True, ph_t=L(9) - 0.3),
        row(F.G_OWN, yg7, gos, kind="p", t=L(9) + 0.85),
        row(F.G_OWN2, yg8, go2, kind="k", t=L(9) + 0.95),
        row(F.G_OWN3, yg9, go3, kind="p", t=L(9) + 1.1),
        row(src1, yg10, gss, kind="p", t=L(9)),
        row(src2, yg11, gss, kind="p", t=L(9)),
    ]))
    bG = (XR0 - 40, R1 - 60, XR0 + CW + 40, yg11 + 110)
    own_since("G", mark)

    # ============================================================ H THE LESSON (lines 10, 11)
    mark = len(film.items)
    hs0 = 240.0
    yh0 = R0 + capy("labs", hs0)
    h1 = min(580.0, fit(F.H_T1, CW, "head"))
    yh1 = yh0 + 200 + capy("head", h1)
    h2 = min(540.0, fit(F.H_T2, CW, "head"), fit(F.H_T3, CW, "head"))
    yh2 = yh1 + 170 + capy("head", h2)
    yh3 = yh2 + 130 + capy("head", h2)
    h4 = min(580.0, fit(F.H_T4, CW, "head"))
    yh4 = yh3 + 170 + capy("head", h4)
    hn = min(360.0, fit(F.H_NOT, CW, "head"))
    yh5 = yh4 + 320 + capy("head", hn)
    tag_y = yh5 + 500
    tag_w, tag_h, tag_gap = 1500.0, 500.0, 260.0
    yh6 = tag_y + tag_h + 240 + capy("labs", 170)
    add(Type(XR0, 0.0, [
        row(F.H_HEAD, yh0, hs0, kind="p", t=L(10) - 0.35),
        row(F.H_T1, yh1, h1, kind="k", t=t10_worth - 0.1),
        row(F.H_T2, yh2, h2, kind="k", t=t10_owner - 0.15),
        row(F.H_T3, yh3, h2, kind="k", t=t10_earn - 0.2),
        row(F.H_T4, yh4, h4, kind="g", t=t10_every - 0.05),
        row(F.H_NOT, yh5, hn, kind="r", t=L(11) - 0.05),
        row(F.H_NOTE, yh6, 170.0, kind="p", t=t11_paid),
    ]))
    add(Tags(XR0 + 60, tag_y, tag_w, tag_h, tag_gap, [F.H_TAG1, F.H_TAG2], t11_last, t_in=L(11) - 0.1))
    bH10 = (XR0 - 40, R0 - 60, XR0 + CW + 40, yh4 + 160)
    bH = (XR0 - 40, R0 - 60, XR0 + CW + 40, yh6 + 110)
    bH11 = bH
    own_since("H", mark)

    # ------------------------------------------------------------ the wall, the light, the decor
    board = Ground()
    film.items[film.items.index(film.board)] = board
    film.board = board
    rolls = [(-4250.0, -1900.0, 230.0, TAPE_K), (-3820.0, -2050.0, 200.0, TAPE_R), (4450.0, -1750.0, 220.0, TAPE_G)]
    add(Decor(rolls, car=(-3300.0, -4300.0, 7000.0, 2500.0, 60.0)))
    WARM = (255, 246, 226)
    pools = []
    for (bx, by) in (mid(bA), mid(bB), mid(bC), mid(bD5), mid(bD6), mid(bE), mid(bF), mid(bG), mid(bH)):
        pools.append((bx, by, 2600.0, 3300.0, WARM))
    add(Lamp(pools))

    # ============================================================ camera
    lightA = mid(bA)
    frame(0.0, *bA, rot=-0.05, light=lightA, strength=0.18)
    frame(E(1) - 0.3, *sh(bA, 0.0, 20.0), rot=-0.03, k=1.02, light=lightA, strength=0.18)
    frame(L(2) + 0.35, *bB, rot=0.05, light=mid(bB))
    frame(E(3) + 0.02, *sh(bB, 0.0, 40.0), rot=0.03, k=1.02, light=mid(bB))
    frame(L(4) + 0.35, *bC, rot=-0.05, light=mid(bC))
    frame(E(4) + 0.02, *sh(bC, 350.0, 30.0), rot=-0.03, k=1.0, light=mid(sh(bC, 350.0, 0.0)))
    frame(L(5) + 0.35, *bD5, rot=0.04, light=mid(bD5))
    frame(t6_best - 0.1, *sh(bD5, 0.0, 30.0), rot=0.03, k=1.01, light=mid(bD5))
    frame(t6_best + 0.45, *bD6, rot=-0.03, light=mid(bD6))
    frame(E(6) + 0.02, *sh(bD6, 0.0, 30.0), rot=-0.02, k=1.015, light=mid(bD6))
    frame(L(7) + 0.35, *bE, rot=0.05, light=mid(bE))
    frame(E(7) + 0.02, *sh(bE, 0.0, 30.0), rot=0.03, k=1.015, light=mid(bE))
    frame(L(8) + 0.35, *bF8, rot=-0.04, light=mid(bF8))
    frame(t_push - 0.1, *sh(bF8, 0.0, 30.0), rot=-0.03, k=1.01, light=mid(bF8))
    frame(t_push + 0.5, *stub_box, rot=0.02, light=mid(stub_box), strength=0.22)
    frame(L(9) + 0.35, *sh(stub_box, 0.0, 10.0), rot=0.03, k=1.03, light=mid(stub_box), strength=0.22)
    frame(L(9) + 0.85, *bG, rot=0.04, light=mid(bG))
    frame(L(10) - 0.1, *sh(bG, 0.0, 30.0), rot=0.03, k=1.012, light=mid(bG))
    frame(L(10) + 0.45, *bH10, rot=-0.04, light=mid(bH10))
    frame(E(10) + 0.02, *sh(bH10, 0.0, 30.0), rot=-0.03, k=1.01, light=mid(bH10))
    frame(L(11) + 0.3, *bH11, rot=0.03, light=mid(bH11))
    t_go = E(11) + 0.05
    frame(t_go, *sh(bH11, 0.0, 30.0), rot=0.02, k=1.01, light=mid(bH11))
    t_A = E(12) + 0.15
    bG2 = (XL0 - 300, -1200.0, XR0 + CW + 300, 5600.0)             # the glide: a pull-back over the top row
    t_g = (t_go + t_A) / 2
    frame(t_g, *bG2, rot=0.02, light=(200.0, 2200.0), strength=0.10, radius=0.85 * FH / 0.5)
    frame(t_A, *bA, rot=-0.05, light=lightA, strength=0.18)
    # away windows: a cluster is hidden until its line, and fades once the camera has gone
    leave = dict(A=[],
                 B=[(-10.0, L(2) - 0.5), (L(4) + 0.25, None)],
                 C=[(-10.0, L(4) - 0.5), (L(5) + 0.25, None)],
                 D=[(-10.0, L(5) - 0.5), (L(7) + 0.3, None)],
                 E=[(-10.0, L(7) - 0.5), (L(8) + 0.3, None)],
                 F=[(-10.0, L(8) - 0.5), (L(9) + 0.5, None)],
                 G=[(-10.0, L(9) - 0.5), (L(10) + 0.25, None)],
                 H=[(-10.0, L(10) - 0.5)])                     # off the frame-0 view: may stay to the end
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
    small = []
    for x in cues:
        if x["type"] in ("tape", "pencil", "rip"):
            small.append(x)
            continue
        film.sfx.append(dict(x, gain=round(x["gain"], 3)))
    lays, presses = [], []
    for it in film.items:
        if isinstance(it, Type):
            for r in it.rows:
                if r.get("t") is not None and r["t"] > 0.2:
                    (presses if r.get("land") else lays).append((r["t"], r["size"], r.get("kind", "k")))
    film._sound = dict(sections=(L(2), L(5), L(7), L(10)), t_A=t_A, small=small, lays=lays, presses=presses,
                       stub=(E(8) - 0.35, E(8) - 0.2), strike=t11_last, lesson=L(10), fall=L(7))
    film._hits = dict(t0=0.0, l1=E(1) - 0.05, l2=E(2) - 0.05, l3=E(3) - 0.05, l4=E(4) - 0.05, l5=E(5) - 0.05,
                      l6=E(6) - 0.05, l7=E(7) - 0.05, l8=E(8) - 0.05, l9=E(9) - 0.05, l10=E(10) - 0.05,
                      l11=E(11) - 0.05, glide=t_g, loop=t_A, end=dur - 0.03)
    film._boxes = dict(A=bA, B=bB, C=bC, D5=bD5, D6=bD6, E=bE, F8=bF8, Fs=stub_box, G=bG, H10=bH10, H11=bH11)
    film._timing_report = T.report()
    return film
