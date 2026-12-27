"""163: NIRMA VS SURF: HOW A RS 3 DETERGENT TOOK ON A GIANT.  Vertical Short (1080x1920) on this film's own world,
THE WASH LINE: a whitewashed rooftop wall in Ahmedabad on a bright morning, seen straight on. Warm lime plaster in
sun with neem-leaf shade drifting over it, the stair-tower overhang's shade at the top of the frame and the parapet's
shade at the bottom (under the captions); coir washing lines on iron hooks; wet cotton cloths on wooden pegs, every
word and figure block-printed on them in indigo and madder red (a figure prints whole on its spoken word: a faint
pencil box before it, never a rolling number); a concrete ledge where things stand: stacks of one-rupee coins, a tin
basin heaped with yellow powder, a jute sack, a transistor radio; a bicycle's shadow; polythene packets pegged in a
row. Cloths sway a little and their shadows fall on the plaster. Daylight: dark ink on light cloth.

  TRUE SCALE  the 1969 price of a kilo as stacks of one-rupee coins drawn to one scale: about 3 coins (Nirma) against
              13 (Surf); a red mark cuts the 13 stack at a third (4.33 coins) and the 3 stack stays under it.
  FIGURES     every figure comes from facts.py and lands whole on its word.
  Layout (x right, y down, world px):
      A1 HOOK     question bedsheet, NIRMA / SURF price cloths, coin stacks (x 0, y -3500..1050)    1, 14 (loop)
      A2 DUEL     a handkerchief vs a giant blue sheet (x 0, y 2700..5100)                          2
      A3 1969     lab coat on a hanger, the 1969 towel (x 0, y 6800..9200)                          3
      A4 HOME     AHMEDABAD cloth, basin of yellow powder, jute sack (x 0, y 10900..13700)          4
      A5 CYCLE    packets pegged in a row, HOUSE BY HOUSE, a bicycle's shadow (x 0, y 15400..18200) 5
      B1 PRICE    1 KILO · 1969, the price cloths, coins drop to scale, the third mark (x BX)        6-8
      B2 RISE     a line filling with packets, a radio sending up notes, the list cloth (x BX)       9
      B3 AHEAD    1980s towel; the yellow cloth slides past the blue one (x BX)                     10
      B4 WHEEL    the giant's sheet; a small blue WHEEL cloth beside the small NIRMA one (x BX)      11-12
      B5 LESSON   one premium sheet over a line crowded with small cloths (x BX, y -3500..)         13
Camera: A1 (frame 0) -> down A2..A5 -> right to B1 -> up B2..B5 -> back left to the frame-0 key; the last 0.6 s
hold it frame by frame (handheld wobble cancelled), so the last frame is the first. Every periodic motion (sway,
leaf shade) has a whole number of cycles over the film, so it loops too.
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
BG = (214, 206, 190)
DIM = (92, 84, 74)                # the spotlight dims towards warm grey (daylight)
INDIGO = (30, 42, 92)             # block-print ink
INDIGO_W = (52, 66, 120)          # ink on the wall (a little paler)
MADDER = (178, 40, 30)            # madder-red print
YELLOW = (247, 201, 52)           # the underdog's cloth / the powder
YELLOW_LO = (214, 160, 28)
BLUE = (40, 82, 160)              # the giant's cloth
BLUE_LO = (24, 52, 112)
CLOTH = (246, 244, 236)           # white cotton
CREAM = (240, 230, 206)
ROPE = (150, 106, 58)
ROPE_HI = (196, 152, 96)
PEG = (206, 168, 114)
PEG_LO = (150, 112, 68)
IRON = (62, 58, 56)
TIN = (176, 182, 182)
COIN = (204, 206, 200)
COIN_LO = (128, 130, 126)
CONC = (198, 192, 180)
JUTE = (178, 142, 90)
SHADOW = (34, 40, 66)             # cool cast shadows on the sunlit plaster
WHITE_INK = (248, 246, 240)
SUN = (255, 236, 196)

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.085, 0.635
LEFT_F, RIGHT_F = 0.068, 0.865
SX, SY = 70.0, 115.0              # the sun's offset for cloth shadows (upper left, morning)

LOOP = None
DUR = 45.0

# ------------------------------------------------------------------ font metrics without a renderer
_TF = {}


def tf(font):
    if font not in _TF:
        _TF[font] = skia.Typeface.MakeFromFile(str(HERE / "fonts" / f"{font}.ttf"))
    return _TF[font]


def mw(text, size, font, track=0.0):
    f = skia.Font(tf(font), size)
    return sum(f.getWidths(f.textToGlyphs(text))) + track * size * max(0, len(text) - 1)


_CAP = {}


def mcap(font, size):
    if font not in _CAP:
        f = skia.Font(tf(font), 1000)
        _CAP[font] = -f.getPath(f.textToGlyphs("H")[0]).computeTightBounds().top() / 1000
    return _CAP[font] * size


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


def alpha_paint(a):
    p = skia.Paint(AntiAlias=True)
    p.setAlphaf(max(0.0, min(1.0, a)))
    return p


def mult():
    p = skia.Paint(AntiAlias=True)
    p.setBlendMode(skia.BlendMode.kMultiply)
    return p


def shade(rgb, k):
    return tuple(max(0, min(255, int(v * k))) for v in rgb)


def mix(a, b, k):
    return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))


def bump(t, t0, rise=0.06, decay=0.5):
    if t < t0:
        return 0.0
    if t < t0 + rise:
        return (t - t0) / rise
    return max(0.0, 1 - (t - t0 - rise) / decay)


def keyed(keys, t, ease=True):
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, v0), (t1, v1) in zip(keys, keys[1:]):
        if t < t1:
            if t1 - t0 <= 1e-6:
                return v1
            u = (t - t0) / (t1 - t0)
            return v0 + (v1 - v0) * (ease_in_out(u) if ease else u)
    return keys[-1][1]


def om(k):
    """An angular speed with exactly k cycles over the film (so every sway loops)."""
    return 2 * math.pi * k / DUR


def soft_shadow(c, res, r, a, rgb=SHADOW, grow=0.12):
    """A soft rounded-rect shadow under rect r (rshadow sprite, tinted)."""
    p = skia.Paint(AntiAlias=True)
    p.setAlphaf(max(0.0, min(1.0, a)))
    p.setColorFilter(skia.ColorFilters.Blend(col(rgb), skia.BlendMode.kSrcIn))
    g = max(r.width(), r.height()) * grow
    c.drawImageRect(tex(res, "rshadow", 256), r.makeOutset(g * 0.6, g), SAMPLING, p)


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

    def appear(self, t, dur=0.22):
        return 1.0 if self.t_in <= -1.0 else ramp(t, self.t_in, dur)


# ------------------------------------------------------------------ the wall
def wall_base(c, res, v, t):
    c.drawRect(v, paint(BG, 1.0))
    tile_rect(c, tex(res, "plaster", 1024), v, BOARD.PLASTER_W, pad=2.5 / max(1e-6, res.screen_scale))


class Wall(Item):
    """The board: whitewashed plaster in morning sun, edge to edge."""
    z = -100

    def __init__(self):
        super().__init__(-5.0, None, None, False)

    def draw(self, c, res, t):
        wall_base(c, res, res.view, t)


class WallInk(It):
    """Words stencilled straight on the plaster in indigo (multiplied, so the plaster shows through)."""
    z = 35

    def __init__(self, text, x, y, size, t_in=-5.0, rgb=INDIGO_W, font="lab", align="center", track=0.03, max_w=None,
                 t_out=None, away=None, sound=False, alpha=0.92):
        super().__init__(t_in, t_out, None, sound)
        self.text, self.x, self.y, self.rgb, self.font, self.align, self.track = text, x, y, rgb, font, align, track
        self.size = min(size, fit(text, max_w, font, track)) if max_w else size
        self.away, self.sound, self.alpha = away, sound, alpha

    def width(self):
        return mw(self.text, self.size, self.font, self.track)

    def box(self):
        w = self.width()
        x0 = self.x - w / 2 if self.align == "center" else self.x - w if self.align == "right" else self.x
        return skia.Rect.MakeLTRB(x0, self.y - mcap(self.font, self.size), x0 + w, self.y)

    def bounds(self, res):
        return self.box().makeOutset(300, 300)

    def cues(self):
        return [("tick", self.t_in, 0.1, {})] if (self.sound and self.t_in > 0) else []

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.18)
        if a <= 0.01:
            return
        u = 1.0 if self.t_in <= -1 else ramp(t, self.t_in, 0.16)
        s = self.size * (1 + 0.08 * (1 - ease_out_cubic(u)))
        p = mult()
        p.setColor(col(self.rgb))
        p.setAlphaf(self.alpha * a)
        dtext(c, res, self.text, self.x, self.y, s, self.font, p, self.track, self.align)


# ------------------------------------------------------------------ washing lines
class Rope(It):
    """A coir washing line between two iron hooks in the wall, with a slight sag and its shadow."""
    z = 20

    def __init__(self, x0, x1, y, sag=26.0, t_in=-5.0, t_out=None, width=30.0, hooks=True):
        super().__init__(t_in, t_out, None, False)
        self.x0, self.x1, self.y, self.sag, self.width, self.hooks = x0, x1, y, sag, width, hooks

    def y_at(self, x):
        hw = (self.x1 - self.x0) / 2
        u = (x - (self.x0 + self.x1) / 2) / hw
        return self.y + self.sag * (1 - u * u)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, self.y - 200, self.x1 + 300, self.y + self.sag + 400)

    def path(self, dx=0.0, dy=0.0):
        p = skia.Path()
        xm = (self.x0 + self.x1) / 2
        p.moveTo(self.x0 + dx, self.y + dy)
        p.quadTo(xm + dx, self.y + 2 * self.sag + dy, self.x1 + dx, self.y + dy)
        return p

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.3)
        if a <= 0.01:
            return
        w = self.width
        sh = paint(SHADOW, 0.22 * a, stroke=w * 0.9, blur=w * 0.5)
        c.drawPath(self.path(SX * 0.5, SY * 0.5), sh)
        pr = paint(ROPE, a, stroke=w)
        pr.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawPath(self.path(), pr)
        # the twist: short light strokes stamped along the line
        mark = skia.Path()
        mark.moveTo(-w * 0.22, -w * 0.42); mark.lineTo(w * 0.08, -w * 0.42); mark.lineTo(w * 0.22, w * 0.42)
        mark.lineTo(-w * 0.08, w * 0.42); mark.close()
        pt = paint(ROPE_HI, 0.75 * a)
        pt.setPathEffect(skia.Path1DPathEffect.Make(mark, w * 0.62, 0, skia.Path1DPathEffect.Style.kRotate_Style))
        c.drawPath(self.path(), pt)
        c.drawPath(self.path(0, w * 0.22), paint((70, 46, 22), 0.35 * a, stroke=w * 0.25))
        if self.hooks:
            for hx in (self.x0, self.x1):
                c.drawCircle(hx + 14, self.y + 22, w * 1.0, paint(SHADOW, 0.25 * a, blur=10))
                c.drawCircle(hx, self.y, w * 0.95, paint(IRON, a, stroke=w * 0.38))
                c.drawCircle(hx, self.y - w * 0.95, w * 0.42, paint(IRON, a))


def draw_peg(c, x, y, a, h=190.0, rot=0.0):
    """A wooden clothes peg clipped over the line at (x, y): two jaws and a steel spring."""
    w = h * 0.27
    c.save(); c.translate(x, y); c.rotate(rot)
    r = skia.Rect.MakeXYWH(-w / 2, -h * 0.42, w, h)
    c.drawRRect(skia.RRect.MakeRectXY(r.makeOffset(SX * 0.25, SY * 0.25), w * 0.35, w * 0.35), paint(SHADOW, 0.28 * a, blur=10))
    c.drawRRect(skia.RRect.MakeRectXY(r, w * 0.35, w * 0.35), lin(-w / 2, 0, w / 2, 0, [shade(PEG, 1.1), PEG, PEG_LO]))
    c.drawLine(0, -h * 0.40, 0, h * 0.56, paint(PEG_LO, 0.8 * a, stroke=w * 0.08))
    c.drawRect(skia.Rect.MakeXYWH(-w * 0.62, -h * 0.05, w * 1.24, h * 0.1), paint((150, 152, 156), a))
    c.drawRect(skia.Rect.MakeXYWH(-w * 0.62, -h * 0.05, w * 1.24, h * 0.03), paint((220, 222, 226), a))
    c.restore()


class Cloth(It):
    """A wet cotton cloth hanging from a line on pegs, with words block-printed on it. (x, top) = centre of its top
    edge (on the line). rows = dicts(text, dy (baseline from the top), size, font, rgb, align ('center' | 'left' |
    'right'), dx (from the centre, or the edge for left/right), track, max_w, t (prints then, with a stamp), ph (a
    faint pencil box before it prints), check (a printed tick to its left)). stripes = [(y0_frac, h_frac, rgb)].
    slide = [(t, x)]: slides along the line. It drops onto the line at t_in and swings a little."""
    z = 40

    def __init__(self, x, top, w, h, rgb=CLOTH, rows=(), t_in=-5.0, t_out=None, away=None, sway=0.35, k=3, phase=0.0,
                 stripes=(), border=None, pegs=None, slide=None, sound=True, z=None, folds=5, seed=0):
        super().__init__(t_in, t_out, z, sound)
        self.x, self.top, self.w, self.h, self.rgb = x, top, w, h, rgb
        self.rows = [dict(r) for r in rows]
        for r_ in self.rows:
            if r_.get("max_w"):
                r_["size"] = min(r_["size"], fit(r_["text"], r_["max_w"], r_.get("font", "fig"), r_.get("track", 0.0)))
        self.away, self.sway, self.k, self.phase = away, sway, k, phase
        self.stripes, self.border, self.slide, self.sound = stripes, border, slide, sound
        self.pegs = pegs
        self.folds, self.seed = folds, seed
        rng = np.random.default_rng(seed + 7)
        self.fold_pos = sorted(rng.uniform(0.08, 0.92, folds).tolist())
        self.fold_amp = rng.uniform(0.05, 0.11, folds).tolist()

    def cx(self, t):
        return keyed(self.slide, t) if self.slide else self.x

    def bounds(self, res):
        x0 = min([self.x] + [k_[1] for k_ in (self.slide or [])])
        x1 = max([self.x] + [k_[1] for k_ in (self.slide or [])])
        return skia.Rect.MakeLTRB(x0 - self.w / 2 - 300, self.top - 500, x1 + self.w / 2 + 400, self.top + self.h + 500)

    def prints(self):
        return [r_["t"] for r_ in self.rows if r_.get("t") is not None]

    def cues(self):
        if not self.sound:
            return []
        out = [("click", self.t_in + 0.32, 0.25, {}), ("slide", self.t_in, 0.12, {})] if self.t_in > 0 else []
        if self.slide:
            out.append(("slide", self.slide[1][0], 0.3, {}))
        return out + [("stamp", tr, 0.16, {}) for tr in self.prints() if tr > 0]

    def row_box(self, row, x0, top):
        s, font, al = row["size"], row.get("font", "fig"), row.get("align", "center")
        w = mw(row["text"], s, font, row.get("track", 0.0))
        if al == "center":
            xl = x0 + row.get("dx", 0.0) - w / 2
        elif al == "right":
            xl = x0 + self.w / 2 - row.get("dx", 0.0) - w
        else:
            xl = x0 - self.w / 2 + row.get("dx", 0.0)
        yb = top + row["dy"]
        return skia.Rect.MakeLTRB(xl, yb - mcap(font, s), xl + w, yb)

    def outline(self, x, top, t):
        w, h = self.w, self.h
        p = skia.Path()
        l, r = x - w / 2, x + w / 2
        tp = 0.012 * w
        p.moveTo(l, top - 14)
        p.lineTo(r, top - 14)
        p.cubicTo(r + 6, top + h * 0.35, r - tp * 0.5, top + h * 0.7, r - tp, top + h)
        n = 10
        ph = om(self.k + 1) * t + self.phase
        for i in range(1, n + 1):
            u = i / n
            xx = (r - tp) + ((l + tp) - (r - tp)) * u
            yy = top + h + 0.012 * h * math.sin(u * math.pi * 3 + ph) + 0.01 * h * math.sin(u * math.pi * 7 + 1.3)
            p.lineTo(xx, yy)
        p.cubicTo(l + tp * 0.5, top + h * 0.7, l - 6, top + h * 0.35, l, top - 14)
        p.close()
        return p

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.18)
        if a <= 0.01:
            return
        x = self.cx(t)
        top = self.top
        dy = 0.0
        swing = 0.0
        if self.t_in > -1:
            u = ramp(t, self.t_in, 0.32)
            dy = -(1 - ease_out_cubic(u)) * 260.0
            te = t - self.t_in - 0.32
            if te > 0:
                swing = 2.4 * math.exp(-te * 3.2) * math.sin(te * 9.0)
        if self.slide:
            v = (keyed(self.slide, t + 0.02) - keyed(self.slide, t - 0.02)) / 0.04
            swing -= max(-3.0, min(3.0, v * 0.0016))
        ang = self.sway * math.sin(om(self.k) * t + self.phase) + swing
        c.save()
        c.translate(0, dy)
        c.translate(x, top); c.rotate(ang); c.translate(-x, -top)
        body = skia.Rect.MakeXYWH(x - self.w / 2, top - 14, self.w, self.h + 14)
        c.saveLayerAlpha(body.makeOutset(400, 500), int(255 * a))
        # shadow on the plaster (falls further than the cloth swings)
        c.save()
        c.translate(SX, SY); c.translate(x, top); c.rotate(ang * 0.4); c.translate(-x, -top)
        c.drawPath(self.outline(x, top, t), paint(SHADOW, 0.24, blur=34))
        c.restore()
        path = self.outline(x, top, t)
        c.save(); c.clipPath(path, True)
        c.drawRect(body, lin(0, top, 0, top + self.h, [shade(self.rgb, 1.03), self.rgb, shade(self.rgb, 0.92)]))
        for y0f, hf, srgb in self.stripes:
            c.drawRect(skia.Rect.MakeXYWH(body.left(), top + y0f * self.h, self.w, hf * self.h), paint(srgb, 0.95))
        if self.border:
            bw, brgb = self.border
            ins = bw * 1.6
            rr = skia.Rect.MakeLTRB(body.left() + ins, top + ins, body.right() - ins, top + self.h - ins)
            c.drawRect(rr, paint(brgb, 0.85, stroke=bw))
        # the printed words
        for row in self.rows:
            rt = row.get("t")
            b = self.row_box(row, x, top)
            font = row.get("font", "fig")
            rgb = row.get("rgb", INDIGO)
            if rt is not None and t < rt:
                if row.get("ph"):
                    pp = paint(INDIGO, 0.22, stroke=7) if sum(self.rgb) > 400 else paint(WHITE_INK, 0.35, stroke=7)
                    pp.setPathEffect(skia.DashPathEffect.Make([28, 22], 0))
                    c.drawRect(b.makeOutset(row["size"] * 0.12, row["size"] * 0.1), pp)
                continue
            k = 1.0 if rt is None else ease_out_cubic(ramp(t, rt, 0.14))
            s = row["size"]
            c.save()
            if k < 0.999:
                sc = 1 + 0.1 * (1 - k)
                c.translate(b.centerX(), b.centerY()); c.scale(sc, sc); c.translate(-b.centerX(), -b.centerY())
            pt = paint(rgb, 0.94 * min(1.0, k * 1.4))
            dtext(c, res, row["text"], b.left(), b.bottom(), s, font, pt, row.get("track", 0.0))
            if row.get("check"):
                cx_, cy_ = b.left() - 0.7 * s, b.bottom() - 0.4 * s
                ck = skia.Path(); ck.moveTo(cx_ - 0.3 * s, cy_); ck.lineTo(cx_ - 0.07 * s, cy_ + 0.26 * s)
                ck.lineTo(cx_ + 0.34 * s, cy_ - 0.34 * s)
                pk = paint(MADDER, 0.94 * k, stroke=0.16 * s); pk.setStrokeCap(skia.Paint.kRound_Cap)
                pk.setStrokeJoin(skia.Paint.kRound_Join)
                c.drawPath(ck, pk)
            c.restore()
        # cotton weave over cloth and print alike, then the folds and the light
        pw = mult()
        tile_rect(c, tex(res, "weave", 256), body, 240.0, pw)
        stops, cols_ = [0.0], [(255, 255, 255)]
        for fp, fa in zip(self.fold_pos, self.fold_amp):
            stops += [max(0.0, fp - 0.05), fp, min(1.0, fp + 0.05)]
            cols_ += [(255, 255, 255), shade((255, 252, 246), 1 - fa), (255, 255, 255)]
        stops.append(1.0); cols_.append((255, 255, 255))
        order = sorted(range(len(stops)), key=lambda i: stops[i])
        pf = lin(body.left(), 0, body.right(), 0, [cols_[i] for i in order], [stops[i] for i in order])
        pf.setBlendMode(skia.BlendMode.kMultiply)
        c.drawRect(body, pf)
        pg = lin(0, top - 14, 0, top + self.h, [(225, 222, 216), (255, 255, 255), (255, 255, 255), (238, 236, 232)],
                 [0.0, 0.07, 0.75, 1.0])
        pg.setBlendMode(skia.BlendMode.kMultiply)
        c.drawRect(body, pg)
        c.restore()
        c.drawPath(path, paint(shade(self.rgb, 0.6), 0.35, stroke=4))
        # pegs
        pegs = self.pegs
        if pegs is None:
            m = min(110.0, self.w * 0.14)
            pegs = [-self.w / 2 + m, self.w / 2 - m] + ([0.0] if self.w > 2200 else [])
        hp = min(200.0, max(130.0, self.w * 0.12))
        for i, px in enumerate(pegs):
            draw_peg(c, x + px, top + 6, 1.0, hp, rot=(-3 if i % 2 else 2.5))
        c.restore()
        c.restore()


class Hanger(It):
    """A white lab coat on a wire hanger hooked over the line. (x, top) = the hook on the line."""
    z = 41

    def __init__(self, x, top, w, h, t_in=-5.0, t_out=None, k=2, phase=0.6):
        super().__init__(t_in, t_out, None, True)
        self.x, self.top, self.w, self.h, self.k, self.phase = x, top, w, h, k, phase

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w / 2 - 300, self.top - 400, self.w + 700, self.h + 900)

    def cues(self):
        return [("click", self.t_in + 0.3, 0.2, {})] if self.t_in > 0 else []

    def coat(self, x, y):
        w, h = self.w, self.h
        sh = 0.30 * h                          # the hanger's shoulders
        p = skia.Path()
        p.moveTo(x - 0.12 * w, y + 0.16 * h)               # collar left
        p.lineTo(x - 0.44 * w, y + 0.24 * h)               # shoulder
        p.cubicTo(x - 0.52 * w, y + 0.30 * h, x - 0.52 * w, y + 0.55 * h, x - 0.50 * w, y + 0.80 * h)  # sleeve outer
        p.lineTo(x - 0.36 * w, y + 0.81 * h)                # cuff
        p.lineTo(x - 0.34 * w, y + 0.42 * h)                # sleeve inner up
        p.lineTo(x - 0.33 * w, y + h)                       # coat hem left
        p.lineTo(x + 0.33 * w, y + h)
        p.lineTo(x + 0.34 * w, y + 0.42 * h)
        p.lineTo(x + 0.36 * w, y + 0.81 * h)
        p.lineTo(x + 0.50 * w, y + 0.80 * h)
        p.cubicTo(x + 0.52 * w, y + 0.55 * h, x + 0.52 * w, y + 0.30 * h, x + 0.44 * w, y + 0.24 * h)
        p.lineTo(x + 0.12 * w, y + 0.16 * h)
        p.close()
        return p, sh

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.2)
        if a <= 0.01:
            return
        x, y = self.x, self.top
        dy = 0.0
        sw = 0.0
        if self.t_in > -1:
            u = ramp(t, self.t_in, 0.3)
            dy = -(1 - ease_out_cubic(u)) * 240.0
            te = t - self.t_in - 0.3
            if te > 0:
                sw = 2.0 * math.exp(-te * 3) * math.sin(te * 8)
        ang = 0.45 * math.sin(om(self.k) * t + self.phase) + sw
        c.save(); c.translate(0, dy); c.translate(x, y); c.rotate(ang); c.translate(-x, -y)
        c.saveLayerAlpha(skia.Rect.MakeXYWH(x - self.w, y - 400, self.w * 2, self.h + 900), int(255 * a))
        w, h = self.w, self.h
        body, _ = self.coat(x, y)
        c.save(); c.translate(SX * 1.1, SY * 1.1)
        c.drawPath(body, paint(SHADOW, 0.24, blur=34))
        c.restore()
        # wire hanger: hook over the line, shoulders
        hk = skia.Path()
        hk.moveTo(x, y + 0.08 * h); hk.lineTo(x, y + 0.02 * h)
        hk.cubicTo(x, y - 0.07 * h, x + 0.09 * w, y - 0.07 * h, x + 0.08 * w, y - 0.0 * h)
        ph = paint((150, 150, 154), 1.0, stroke=16); ph.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawPath(hk, ph)
        c.drawLine(x, y + 0.08 * h, x - 0.43 * w, y + 0.23 * h, ph)
        c.drawLine(x, y + 0.08 * h, x + 0.43 * w, y + 0.23 * h, ph)
        c.save(); c.clipPath(body, True)
        r = body.computeTightBounds()
        c.drawRect(r, lin(r.left(), 0, r.right(), 0, [(236, 236, 232), (250, 250, 246), (246, 246, 242), (226, 226, 222)],
                          [0.0, 0.35, 0.7, 1.0]))
        # the front opening, lapels and a breast pocket with a pen
        lap = skia.Path()
        lap.moveTo(x - 0.12 * w, y + 0.16 * h); lap.lineTo(x - 0.02 * w, y + 0.50 * h); lap.lineTo(x + 0.02 * w, y + 0.50 * h)
        lap.lineTo(x + 0.12 * w, y + 0.16 * h)
        c.drawPath(lap, paint((200, 200, 196), 1.0, stroke=10))
        c.drawLine(x, y + 0.50 * h, x, y + h, paint((196, 196, 192), 1.0, stroke=8))
        for i in range(3):
            c.drawCircle(x + 0.04 * w, y + (0.58 + 0.13 * i) * h, 0.018 * w, paint((214, 214, 210), 1.0))
            c.drawCircle(x + 0.04 * w, y + (0.58 + 0.13 * i) * h, 0.018 * w, paint((160, 160, 156), 1.0, stroke=4))
        pk = skia.Rect.MakeXYWH(x - 0.27 * w, y + 0.36 * h, 0.15 * w, 0.11 * h)
        c.drawRect(skia.Rect.MakeXYWH(pk.left() + 0.10 * pk.width(), pk.top() - 0.06 * h, 0.028 * w, 0.09 * h),
                   paint(MADDER, 1.0))
        c.drawRect(pk, paint((244, 244, 240), 1.0))
        c.drawRect(pk, paint((190, 190, 186), 1.0, stroke=6))
        c.drawLine(x - 0.335 * w, y + 0.62 * h, x - 0.335 * w, y + 0.98 * h, paint((206, 206, 202), 1.0, stroke=6))
        c.drawLine(x + 0.335 * w, y + 0.62 * h, x + 0.335 * w, y + 0.98 * h, paint((206, 206, 202), 1.0, stroke=6))
        tile_rect(c, tex(res, "weave", 256), r, 240.0, mult())
        c.restore()
        c.drawPath(body, paint((150, 150, 146), 0.5, stroke=5))
        c.restore()
        c.restore()


# ------------------------------------------------------------------ the ledge and what stands on it
class Ledge(It):
    """A concrete ledge along the wall: (x0, x1), y = its top surface's back edge."""
    z = 30

    def __init__(self, x0, x1, y, depth=80.0, face=170.0, t_in=-5.0, t_out=None):
        super().__init__(t_in, t_out, None, False)
        self.x0, self.x1, self.y, self.depth, self.face = x0, x1, y, depth, face

    def top_y(self):
        return self.y + self.depth * 0.5

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 100, self.y - 100, self.x1 + 200, self.y + self.depth + self.face + 400)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.3)
        if a <= 0.01:
            return
        y, d, f = self.y, self.depth, self.face
        sh = skia.Rect.MakeLTRB(self.x0, y + d + f, self.x1 + SX * 0.6, y + d + f + 220)
        c.drawRect(sh, lin(0, sh.top(), 0, sh.bottom(), [(*SHADOW, int(110 * a)), (*SHADOW, 0)]))
        top = skia.Rect.MakeLTRB(self.x0, y, self.x1, y + d)
        c.drawRect(top, lin(0, y, 0, y + d, [shade(CONC, 1.08), shade(CONC, 1.02)]))
        fr = skia.Rect.MakeLTRB(self.x0, y + d, self.x1, y + d + f)
        c.drawRect(fr, lin(0, fr.top(), 0, fr.bottom(), [shade(CONC, 0.86), shade(CONC, 0.74)]))
        p = mult(); p.setAlphaf(a)
        cr_ = skia.Rect.MakeLTRB(self.x0, y, self.x1, y + d + f)
        c.save(); c.clipRect(cr_)
        tile_rect(c, tex(res, "concrete", 256), cr_, 380.0, p)
        c.restore()
        c.drawLine(self.x0, y + d, self.x1, y + d, paint((255, 250, 238), 0.55 * a, stroke=6))


def coin_paths(x, yc, R, T):
    """A coin seen from the front and a little above: top ellipse centred at yc, thickness T."""
    ry = R * 0.26
    top = skia.Path(); top.addOval(skia.Rect.MakeLTRB(x - R, yc - ry, x + R, yc + ry))
    side = skia.Path()
    side.moveTo(x - R, yc); side.lineTo(x - R, yc + T)
    side.arcTo(skia.Rect.MakeLTRB(x - R, yc + T - ry, x + R, yc + T + ry), 180, -180, False)
    side.lineTo(x + R, yc); side.close()
    return top, side, ry


class Coins(It):
    """A stack of one-rupee coins standing on the ledge. drops = the time each coin lands (bottom first; -5 = there
    from the start). Generic faces, one scale for every stack; each coin sits a little off the one below."""
    z = 50

    def __init__(self, x, base, drops, R=270.0, T=96.0, t_out=None, glints=(), seed=0):
        super().__init__(-5.0, t_out, None, False)
        self.x, self.base, self.drops, self.R, self.T, self.glints = x, base, list(drops), R, T, glints
        rng = np.random.default_rng(seed + 11)
        self.jit = [float(v) for v in rng.uniform(-0.035, 0.035, len(self.drops)) * R]
        self.jit[0] = 0.0

    def top_of(self, n):
        return self.base - n * self.T

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.R - 200, self.base - len(self.drops) * self.T - 900,
                                  self.x + self.R + 300, self.base + 300)

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        R, T = self.R, self.T
        fall = 0.18
        n_on = sum(1 for d in self.drops if t >= d - fall)
        if n_on == 0:
            return
        c.drawOval(skia.Rect.MakeLTRB(self.x - R * 1.05 + SX * 0.3, self.base - R * 0.2, self.x + R * 1.1 + SX * 0.5,
                                      self.base + R * 0.22), paint(SHADOW, 0.3 * a, blur=22))
        g = sum(bump(t, gt, 0.05, 0.6) for gt in self.glints)
        for i, d in enumerate(self.drops):
            if t < d - fall:
                break
            x = self.x + self.jit[i]
            yc = self.base - (i + 1) * self.T
            ka = 1.0
            if t < d:
                u = (t - (d - fall)) / fall
                yc -= (1 - u * u) * 280.0
                ka = min(1.0, u * 3.0)
            elif t < d + 0.16:
                yc -= math.sin((t - d) / 0.16 * math.pi) * 18.0
            top, side, ry = coin_paths(x, yc, R, T)
            c.saveLayerAlpha(skia.Rect.MakeLTRB(x - R - 20, yc - ry - 20, x + R + 20, yc + T + ry + 20), int(255 * a * ka))
            c.drawPath(side, lin(x - R, 0, x + R, 0, [shade(COIN_LO, 0.95), shade(COIN, 1.08), COIN, shade(COIN_LO, 0.8)],
                                 [0.0, 0.3, 0.62, 1.0]))
            pr = paint(shade(COIN_LO, 0.85), 0.28, stroke=4)
            for j in range(30):
                xx = x - R + (j + 0.5) * 2 * R / 30
                c.drawLine(xx, yc + ry * 0.35 + 6, xx, yc + T * 0.82 + ry * 0.35, pr)
            bot = skia.Path()
            bot.addArc(skia.Rect.MakeLTRB(x - R, yc + T - ry, x + R, yc + T + ry), 0, 180)
            c.drawPath(bot, paint((70, 72, 70), 0.75, stroke=7))
            c.drawPath(top, lin(x - R, yc - ry, x + R, yc + ry, [shade(COIN, 1.14), COIN, shade(COIN, 0.88)]))
            c.drawOval(skia.Rect.MakeLTRB(x - R * 0.84, yc - ry * 0.84, x + R * 0.84, yc + ry * 0.84),
                       paint(COIN_LO, 0.5, stroke=6))
            c.drawOval(skia.Rect.MakeLTRB(x - R * 0.3, yc - ry * 0.3, x + R * 0.3, yc + ry * 0.3), paint(COIN_LO, 0.3))
            fr = skia.Path(); fr.addArc(skia.Rect.MakeLTRB(x - R, yc - ry, x + R, yc + ry), 0, 180)
            c.drawPath(fr, paint((255, 255, 255), 0.7, stroke=5))
            c.drawPath(top, paint(shade(COIN_LO, 0.6), 0.6, stroke=4))
            if g > 0.01 and i == len(self.drops) - 1:
                c.drawOval(skia.Rect.MakeLTRB(x - R * 0.6, yc - ry * 0.5, x + R * 0.2, yc + ry * 0.3),
                           paint((255, 255, 255), 0.6 * min(1.0, g), blur=30))
            c.restore()


class ThirdMark(It):
    """A red dashed cut across the coin stacks at height y, drawn on from x0 to x1, with its label."""
    z = 55

    def __init__(self, x0, x1, y, t_in, label, lx, ly, size=190.0):
        super().__init__(t_in, None, None, True)
        self.x0, self.x1, self.y, self.label, self.lx, self.ly, self.size = x0, x1, y, label, lx, ly, size

    def bounds(self, res):
        return skia.Rect.MakeLTRB(min(self.x0, self.x1, self.lx - 1500) - 200, self.y - 600,
                                  max(self.x0, self.x1, self.lx + 1500) + 200, self.ly + 300)

    def cues(self):
        return [("pencil", self.t_in, 0.3, {"dur": 0.5})]

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        u = ease_out_cubic(ramp(t, self.t_in, 0.45))
        xe = self.x0 + (self.x1 - self.x0) * u
        p = paint(MADDER, 0.95, stroke=22)
        p.setPathEffect(skia.DashPathEffect.Make([70, 40], 0))
        c.drawLine(self.x0, self.y, xe, self.y, p)
        c.drawLine(self.x0, self.y - 60, self.x0, self.y + 60, paint(MADDER, 0.95, stroke=22))
        k = ease_out_cubic(ramp(t, self.t_in + 0.25, 0.2))
        if k > 0.01:
            pt = mult(); pt.setColor(col(MADDER)); pt.setAlphaf(0.95 * k)
            dtext(c, res, self.label, self.lx, self.ly, self.size, "lab", pt, 0.03, "center")


class Basin(It):
    """A galvanised tin basin on the ledge, heaped with yellow detergent powder. heap = [(t, 0..1)]."""
    z = 50

    def __init__(self, x, base, w, h, heap, heap_h=520.0, t_in=-5.0):
        super().__init__(t_in, None, None, True)
        self.x, self.base, self.w, self.h, self.heap, self.heap_h = x, base, w, h, heap, heap_h
        rng = np.random.default_rng(5)
        self.grains = [(rng.uniform(-1, 1), rng.uniform(0, 1), rng.uniform(5, 13), rng.uniform(0.5, 1.0)) for _ in range(260)]

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w, self.base - self.h - self.heap_h - 300, self.x + self.w, self.base + 300)

    def cues(self):
        return [("slide", self.heap[1][0], 0.18, {})] if len(self.heap) > 1 and self.heap[1][0] > 0 else []

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.3)
        if a <= 0.01:
            return
        x, b, w, h = self.x, self.base, self.w, self.h
        rt = b - h                                       # rim height
        ry = 0.09 * w
        c.drawOval(skia.Rect.MakeLTRB(x - 0.45 * w + SX * 0.4, b - 50, x + 0.5 * w + SX * 0.8, b + 60), paint(SHADOW, 0.32 * a, blur=26))
        k = keyed(self.heap, t)
        # the heap (behind the front wall of the basin)
        hh = self.heap_h * k
        if hh > 2:
            hp = skia.Path()
            hp.moveTo(x - 0.47 * w, rt)
            hp.cubicTo(x - 0.30 * w, rt - hh * 0.55, x - 0.14 * w, rt - hh, x + 0.02 * w, rt - hh)
            hp.cubicTo(x + 0.18 * w, rt - hh, x + 0.32 * w, rt - hh * 0.5, x + 0.47 * w, rt)
            hp.close()
            c.save(); c.clipPath(hp, True)
            c.drawRect(hp.computeTightBounds(), lin(x - 0.4 * w, rt - hh, x + 0.4 * w, rt,
                                                   [shade(YELLOW, 1.06), YELLOW, YELLOW_LO]))
            for gx, gy, gr, ga in self.grains:
                px, py = x + gx * 0.46 * w, rt - gy * hh
                c.drawCircle(px, py, gr, paint((255, 236, 150) if gx < 0 else YELLOW_LO, 0.5 * ga))
            c.restore()
        # basin body
        body = skia.Path()
        body.moveTo(x - 0.5 * w, rt); body.lineTo(x + 0.5 * w, rt)
        body.lineTo(x + 0.40 * w, b); body.lineTo(x - 0.40 * w, b); body.close()
        c.drawPath(body, lin(x - 0.5 * w, 0, x + 0.5 * w, 0, [shade(TIN, 0.82), shade(TIN, 1.12), TIN, shade(TIN, 0.7)],
                             [0.0, 0.3, 0.62, 1.0]))
        for i in range(1, 4):
            yy = rt + h * i / 4
            xx = 0.5 * w - 0.1 * w * i / 4
            c.drawLine(x - xx, yy, x + xx, yy, paint(shade(TIN, 0.75), 0.6, stroke=8))
        c.drawRect(skia.Rect.MakeLTRB(x - 0.52 * w, rt - ry * 0.35, x + 0.52 * w, rt + ry * 0.35),
                   lin(0, rt - ry * 0.35, 0, rt + ry * 0.35, [shade(TIN, 1.2), shade(TIN, 0.8)]))
        c.drawPath(body, paint(shade(TIN, 0.5), 0.5, stroke=5))


class Sack(It):
    """A jute sack slumped on the ledge, stencilled with its contents."""
    z = 49

    def __init__(self, x, base, w, h, text, t_in=-5.0):
        super().__init__(t_in, None, None, False)
        self.x, self.base, self.w, self.h, self.text = x, base, w, h, text

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w, self.base - self.h - 300, self.x + self.w, self.base + 300)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.3)
        if a <= 0.01:
            return
        x, b, w, h = self.x, self.base, self.w, self.h
        p = skia.Path()
        p.moveTo(x - 0.42 * w, b)
        p.cubicTo(x - 0.56 * w, b - 0.4 * h, x - 0.46 * w, b - 0.82 * h, x - 0.30 * w, b - 0.92 * h)
        p.lineTo(x - 0.18 * w, b - h)                       # the tied neck
        p.lineTo(x + 0.14 * w, b - h * 1.02)
        p.lineTo(x + 0.30 * w, b - 0.9 * h)
        p.cubicTo(x + 0.50 * w, b - 0.78 * h, x + 0.58 * w, b - 0.35 * h, x + 0.44 * w, b)
        p.close()
        c.save(); c.translate(SX * 0.5, SY * 0.3); c.drawPath(p, paint(SHADOW, 0.28 * a, blur=26)); c.restore()
        c.save(); c.clipPath(p, True)
        r = p.computeTightBounds()
        c.drawRect(r, lin(r.left(), 0, r.right(), 0, [shade(JUTE, 0.86), shade(JUTE, 1.08), JUTE, shade(JUTE, 0.72)],
                          [0.0, 0.3, 0.65, 1.0]))
        pt = mult(); pt.setColor(col((40, 34, 30))); pt.setAlphaf(0.75)
        s = fit(self.text, 0.66 * w, "lab", 0.08, cap=180)
        dtext(c, res, self.text, x, b - 0.38 * h, s, "lab", pt, 0.08, "center")
        pw = mult()
        tile_rect(c, tex(res, "weave", 256), r, 70.0, pw)
        tile_rect(c, tex(res, "weave", 256), r, 70.0, pw)
        c.restore()
        c.drawPath(p, paint(shade(JUTE, 0.5), 0.5 * a, stroke=6))


class Packet(It):
    """A small polythene packet of yellow powder, tied at the neck and pegged to a line at (x, top)."""
    z = 42

    def __init__(self, x, top, w, h, t_in=-5.0, t_out=None, k=4, phase=0.0, sound=True):
        super().__init__(t_in, t_out, None, sound)
        self.x, self.top, self.w, self.h, self.k, self.phase = x, top, w, h, k, phase
        self.sound = sound

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w - 200, self.top - 300, self.w * 2 + 400, self.h + 600)

    def cues(self):
        return [("pop", self.t_in, 0.14, {})] if (self.sound and self.t_in > 0) else []

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.12)
        if a <= 0.01:
            return
        x, y, w, h = self.x, self.top, self.w, self.h
        s = 1.0
        if self.t_in > -1:
            u = ramp(t, self.t_in, 0.22)
            s = 0.6 + 0.4 * ease_out_back(u)
        ang = 1.2 * math.sin(om(self.k) * t + self.phase)
        c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s); c.translate(-x, -y)
        c.saveLayerAlpha(skia.Rect.MakeXYWH(x - w, y - 200, 2 * w + 300, h + 500), int(255 * a))
        bag = skia.Path()
        bag.moveTo(x - 0.06 * w, y + 0.12 * h)
        bag.cubicTo(x - 0.5 * w, y + 0.22 * h, x - 0.52 * w, y + 0.6 * h, x - 0.46 * w, y + h)
        bag.lineTo(x + 0.46 * w, y + h)
        bag.cubicTo(x + 0.52 * w, y + 0.6 * h, x + 0.5 * w, y + 0.22 * h, x + 0.06 * w, y + 0.12 * h)
        bag.close()
        c.save(); c.translate(SX * 0.7, SY * 0.7); c.drawPath(bag, paint(SHADOW, 0.22, blur=18)); c.restore()
        c.save(); c.clipPath(bag, True)
        lvl = y + 0.36 * h
        pw = skia.Path()
        pw.moveTo(x - w, lvl + 0.04 * h); pw.quadTo(x, lvl - 0.04 * h, x + w, lvl + 0.04 * h)
        pw.lineTo(x + w, y + h + 10); pw.lineTo(x - w, y + h + 10); pw.close()
        c.drawPath(pw, lin(x - 0.5 * w, 0, x + 0.5 * w, 0, [YELLOW_LO, shade(YELLOW, 1.05), YELLOW, YELLOW_LO]))
        c.drawRect(skia.Rect.MakeXYWH(x - w, y, 2 * w, h), paint((255, 255, 255), 0.18))
        c.drawRect(skia.Rect.MakeXYWH(x - 0.3 * w, y + 0.2 * h, 0.1 * w, 0.7 * h), paint((255, 255, 255), 0.55, blur=6))
        c.restore()
        c.drawPath(bag, paint((255, 255, 255), 0.55, stroke=5))
        neck = skia.Rect.MakeXYWH(x - 0.07 * w, y + 0.02 * h, 0.14 * w, 0.12 * h)
        c.drawRect(neck, paint((236, 236, 232), 0.9))
        c.drawRect(skia.Rect.MakeXYWH(x - 0.1 * w, y + 0.09 * h, 0.2 * w, 0.03 * h), paint(MADDER, 0.9))
        draw_peg(c, x, y + 4, 1.0, min(150.0, 0.5 * h))
        c.restore()
        c.restore()


class BikeShadow(It):
    """The shadow of a bicycle (carrier loaded with packets) cast on the plaster, wheeled in from the left and
    parked. (x, ground) = the point under its bottom bracket; r = wheel radius."""
    z = 25

    def __init__(self, x, ground, r, t_in, t_stop, travel=1700.0):
        super().__init__(t_in, None, None, True)
        self.x, self.g, self.r, self.t_stop, self.travel = x, ground, r, t_stop, travel

    def bounds(self, res):
        r = self.r
        return skia.Rect.MakeLTRB(self.x - self.travel - 4 * r, self.g - 4 * r, self.x + 4 * r, self.g + 300)

    def cues(self):
        return [("slide", self.t_in, 0.2, {})]

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        u = ease_out_cubic(ramp(t, self.t_in, self.t_stop - self.t_in))
        dx = -(1 - u) * self.travel
        a = ramp(t, self.t_in, 0.35)
        r = self.r
        x = self.x + dx
        cy = self.g - r
        wb = 2.15 * r                                         # wheel base / 2... axle distance
        xr, xf = x - wb * 0.5, x + wb * 0.5
        rot = dx / r * 180 / math.pi
        p = skia.Path()
        stroke = 0.075 * r
        pp = paint(SHADOW, 1.0, stroke=stroke)
        pp.setStrokeCap(skia.Paint.kRound_Cap); pp.setStrokeJoin(skia.Paint.kRound_Join)
        c.save()
        c.saveLayerAlpha(skia.Rect.MakeLTRB(x - 3 * r, self.g - 3.5 * r, x + 3 * r, self.g + 200), int(255 * 0.34 * a))
        for wx in (xr, xf):
            c.drawCircle(wx, cy, r, paint(SHADOW, 1.0, stroke=0.11 * r))
            c.drawCircle(wx, cy, 0.08 * r, paint(SHADOW, 1.0))
            for k in range(12):
                ang = math.radians(rot + k * 30)
                c.drawLine(wx, cy, wx + 0.96 * r * math.cos(ang), cy + 0.96 * r * math.sin(ang),
                           paint(SHADOW, 1.0, stroke=0.018 * r))
        bb = (x - 0.05 * r, cy + 0.08 * r)                    # bottom bracket
        seat = (x - 0.38 * r, cy - 1.05 * r)
        head = (xf - 0.22 * r, cy - 1.0 * r)
        p.moveTo(xr, cy); p.lineTo(*bb); p.lineTo(*seat); p.lineTo(xr, cy)
        p.moveTo(*bb); p.lineTo(*head); p.lineTo(*seat)
        p.moveTo(*head); p.lineTo(xf, cy)
        p.moveTo(head[0], head[1]); p.lineTo(head[0] - 0.05 * r, head[1] - 0.28 * r)
        p.moveTo(head[0] - 0.25 * r, head[1] - 0.3 * r); p.lineTo(head[0] + 0.2 * r, head[1] - 0.28 * r)
        p.moveTo(seat[0], seat[1]); p.lineTo(seat[0] - 0.03 * r, seat[1] - 0.16 * r)
        c.drawPath(p, pp)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(seat[0] - 0.24 * r, seat[1] - 0.24 * r, 0.42 * r, 0.1 * r),
                                          0.05 * r, 0.05 * r), paint(SHADOW, 1.0))
        c.drawCircle(bb[0], bb[1], 0.16 * r, paint(SHADOW, 1.0, stroke=0.05 * r))
        # rear carrier with a load of packets
        cr = skia.Rect.MakeLTRB(xr - 0.55 * r, seat[1] + 0.12 * r, seat[0] - 0.1 * r, seat[1] + 0.2 * r)
        c.drawRect(cr, paint(SHADOW, 1.0))
        c.drawLine(xr - 0.4 * r, cr.bottom(), xr, cy, pp)
        for i in range(3):
            for j in range(2):
                c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(xr - 0.58 * r + j * 0.34 * r, cr.top() - (i + 1) * 0.27 * r,
                                                                     0.32 * r, 0.25 * r), 0.05 * r, 0.05 * r), paint(SHADOW, 1.0))
        c.restore()
        c.restore()


class Radio(It):
    """A 1980s transistor radio on the ledge; on cue it sends block-printed music notes up into the air."""
    z = 50

    def __init__(self, x, base, w, h, t_in=-5.0, notes=()):
        super().__init__(t_in, None, None, True)
        self.x, self.base, self.w, self.h, self.notes = x, base, w, h, notes

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w - 400, self.base - self.h - 2200, self.x + self.w + 800, self.base + 300)

    def cues(self):
        return []

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.3)
        if a <= 0.01:
            return
        x, b, w, h = self.x, self.base, self.w, self.h
        r = skia.Rect.MakeLTRB(x - w / 2, b - h, x + w / 2, b)
        c.drawOval(skia.Rect.MakeLTRB(r.left() + SX * 0.3, b - 40, r.right() + SX * 0.7, b + 50), paint(SHADOW, 0.32 * a, blur=24))
        # strap
        c.drawArc(skia.Rect.MakeLTRB(r.left() + 0.16 * w, r.top() - 0.42 * h, r.right() - 0.16 * w, r.top() + 0.42 * h), 180, 180,
                  False, paint((70, 40, 30), a, stroke=0.05 * h))
        # antenna
        c.drawLine(r.right() - 0.12 * w, r.top(), r.right() + 0.25 * w, r.top() - 0.95 * h, paint((190, 192, 196), a, stroke=14))
        c.drawCircle(r.right() + 0.25 * w, r.top() - 0.95 * h, 16, paint((210, 212, 216), a))
        rr = skia.RRect.MakeRectXY(r, 0.1 * h, 0.1 * h)
        c.drawRRect(rr, lin(0, r.top(), 0, r.bottom(), [(150, 52, 44), (120, 38, 32), (96, 28, 24)]))
        fp = r.makeInset(0.05 * w, 0.12 * h)
        c.drawRRect(skia.RRect.MakeRectXY(fp, 0.05 * h, 0.05 * h), lin(0, fp.top(), 0, fp.bottom(), [(238, 228, 204), (214, 202, 176)]))
        # speaker grille
        gx0, gx1 = fp.left() + 0.05 * w, fp.left() + 0.55 * w
        for i in range(9):
            for j in range(6):
                cxg = gx0 + (i + 0.5) * (gx1 - gx0) / 9
                cyg = fp.top() + (j + 0.6) * fp.height() / 6.3
                c.drawCircle(cxg, cyg, 0.014 * w, paint((92, 80, 64), a))
        # dial window with ticks and a red needle
        dw = skia.Rect.MakeLTRB(fp.left() + 0.6 * w, fp.top() + 0.1 * fp.height(), fp.right() - 0.04 * w, fp.top() + 0.5 * fp.height())
        c.drawRect(dw, paint((250, 244, 224), a))
        for i in range(9):
            xx = dw.left() + (i + 0.5) * dw.width() / 9
            c.drawLine(xx, dw.top() + 0.15 * dw.height(), xx, dw.top() + (0.5 if i % 2 else 0.35) * dw.height(),
                       paint((60, 50, 40), a, stroke=5))
        c.drawLine(dw.left() + 0.62 * dw.width(), dw.top(), dw.left() + 0.62 * dw.width(), dw.bottom(), paint(MADDER, a, stroke=7))
        c.drawRect(dw, paint((100, 86, 70), a, stroke=5))
        kx, ky = fp.left() + 0.75 * w, fp.top() + 0.76 * fp.height()
        c.drawCircle(kx, ky, 0.07 * w, lin(kx - 50, ky - 50, kx + 50, ky + 50, [(120, 110, 100), (60, 54, 48)]))
        c.drawCircle(kx, ky, 0.07 * w, paint((40, 36, 32), a, stroke=4))
        # notes
        for i, nt in enumerate(self.notes):
            if t < nt:
                continue
            dt = t - nt
            if dt > 2.0:
                continue
            k = ramp(t, nt, 0.15) * (1 - ramp(t, nt + 1.4, 0.6))
            nx = gx0 + 0.3 * w + (i % 3 - 1) * 0.35 * w + 120 * math.sin(dt * 2.2 + i)
            ny = r.top() - 120 - dt * 330
            s = 170 + 40 * (i % 2)
            rgb = MADDER if i % 2 else INDIGO
            c.save(); c.translate(nx, ny); c.rotate(-18 + 10 * math.sin(dt * 3 + i))
            c.drawOval(skia.Rect.MakeXYWH(-0.36 * s, -0.24 * s, 0.72 * s, 0.48 * s), paint(rgb, 0.9 * k))
            c.drawLine(0.32 * s, -0.05 * s, 0.32 * s, -1.25 * s, paint(rgb, 0.9 * k, stroke=0.09 * s))
            if i % 3 != 2:
                fl = skia.Path(); fl.moveTo(0.32 * s, -1.25 * s); fl.quadTo(0.75 * s, -0.95 * s, 0.62 * s, -0.55 * s)
                c.drawPath(fl, paint(rgb, 0.9 * k, stroke=0.09 * s))
            c.restore()


# ------------------------------------------------------------------ the frame's own bands
def shade_layer(c, res, m, r, k):
    c.save(); c.clipRect(r); c.setMatrix(m)
    wall_base(c, res, res.view, res.t if hasattr(res, "t") else 0.0)
    c.restore()


class Band(Item):
    """Bottom: from y down, the plaster in the parapet's shade (opaque: nothing behind the captions). Top: the shade
    of the stair-tower's overhang (player icons)."""
    z = 95

    def __init__(self, y, top, soft=0.022):
        super().__init__(-5.0, None, None, False)
        self.y, self.top, self.soft = y, top, soft

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, Hh = size.width(), size.height()
        m = c.getTotalMatrix()
        c.save(); c.resetMatrix()
        if self.top:
            y0, y1 = Hh * (self.y + self.soft / 2), Hh * (self.y - self.soft / 2)
            r = skia.Rect.MakeLTRB(0, 0, W, y0)
        else:
            y0, y1 = Hh * (self.y - self.soft / 2), Hh * (self.y + self.soft / 2)
            r = skia.Rect.MakeLTRB(0, y0, W, Hh)
        c.saveLayer(r, None)
        if not self.top:
            c.drawRect(r, paint(BG, 1.0))
            c.save(); c.clipRect(r); c.setMatrix(m)
            wall_base(c, res, res.view, t)
            c.restore()
            pm = lin(0, y0, 0, Hh, [(158, 164, 190), (134, 140, 168), (110, 114, 142)], [0.0, 0.3, 1.0])
            pm.setBlendMode(skia.BlendMode.kMultiply)
            c.drawRect(r, pm)
            c.drawRect(r, lin(0, y0, 0, Hh, [(0, 0, 0, 30), (0, 0, 0, 55), (0, 0, 0, 90)], [0.0, 0.3, 1.0]))
        else:
            c.drawRect(r, lin(0, 0, 0, y0, [(40, 44, 66, 200), (60, 64, 90, 150)]))
        mk = lin(0, y0, 0, y1, [(0, 0, 0, 0), (0, 0, 0, 255)])
        mk.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(skia.Rect.MakeLTRB(0, min(y0, y1), W, max(y0, y1)), mk)
        c.restore()
        c.restore()


class Disclaimer(Item):
    """The fixed lines just under the scene, all film long."""
    z = 97

    def __init__(self, lines, frac_y=0.688, size_frac=0.0158, gap=0.024):
        super().__init__(-5.0, None, None, False)
        self.lines, self.fy, self.fs, self.gap = lines, frac_y, size_frac, gap

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, Hh = size.width(), size.height()
        c.save(); c.resetMatrix()
        fs = min([Hh * self.fs] + [fit(s, 0.78 * W, "note", 0.0) for s in self.lines])
        for i, s in enumerate(self.lines):
            x, y = 0.465 * W, Hh * (self.fy + i * self.gap)
            dtext(c, res, s, x, y, fs, "note", paint((0, 0, 0), 0.6, blur=fs * 0.25), 0.0, "center")
            dtext(c, res, s, x, y, fs, "note", paint((246, 244, 238), 0.95), 0.0, "center")
        c.restore()


# ------------------------------------------------------------------ the film
def build_film(doc):
    global LOOP, DUR
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    DUR = dur
    LOOP = math.floor(dur * 30) / 30
    BOARD.make()
    look = dict(board="charcoal.png", bg=BG, grade=(1.015, 1.0, 0.975), grain=0.016, glow=0.0, vignette=0.32,
                curve=0.08, dim=DIM)
    film = Film(dur, fps=30, look=look)
    kit.use_look("studio")
    film.fade_in, film.fade_out = 0.0, 0.0                       # the last frame IS the first frame
    film.room_tone = []
    add = film.add
    film._frames = []

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.26, zmax=1.15, radius=None):
        zw, zh = (RIGHT_F - LEFT_F) * FW / (x1 - x0), (BOT_F - TOP_F) * FH / (y1 - y0)
        z = min(zmax, zw, zh) * k
        film._frames.append((round(t, 2), round(zw, 3), round(zh, 3)))
        cx = (x0 + x1) / 2 + (0.5 - (LEFT_F + RIGHT_F) / 2) * FW / z
        cy = (y0 + y1) / 2 + (0.5 - (TOP_F + BOT_F) / 2) * FH / z
        film.cam(t, cx, cy, z, rot)
        lx, ly = light or ((x0 + x1) / 2, (y0 + y1) / 2)
        film.focus(t, lx, ly, radius or 0.75 * FH / z, strength)
        return z

    def sh(b, dx=0.0, dy=0.0):
        return (b[0] + dx, b[1] + dy, b[2] + dx, b[3] + dy)

    # ------------------------------------------------------------ word times
    t1_three, t1_kilo, t1_surf, t1_thirteen = W(1, "Three"), W(1, "kilo"), W(1, "Surf's"), W(1, "thirteen")
    t2_back, t2_took, t2_giant = W(2, "backyard"), W(2, "took"), W(2, "giant")
    t3_nine, t3_kar, t3_gov, t3_chem, t3_guj = W(3, "nineteen"), W(3, "Karsanbhai"), W(3, "government"), \
        W(3, "chemist"), W(3, "Gujarat")
    t4_home, t4_ahm, t4_mixed, t4_powder = W(4, "home"), W(4, "Ahmedabad"), W(4, "mixed"), W(4, "powder")
    t5_sold, t5_door, t5_door2, t5_bike = W(5, "sold"), W(5, "door"), W(5, "door", 1), W(5, "bicycle")
    t6_called, t6_nirma, t6_three, t6_kilo = W(6, "called"), W(6, "Nirma"), W(6, "three"), W(6, "kilo")
    t7_surf, t7_hind, t7_thirteen = W(7, "Surf"), W(7, "Hindustan"), W(7, "thirteen")
    t8_less, t8_third, t8_price = W(8, "Less"), W(8, "third"), W(8, "price")
    t9_wide, t9_dist, t9_jingle, t9_house = W(9, "Wide"), W(9, "distribution"), W(9, "jingle"), W(9, "household")
    t10_nine, t10_moved, t10_ahead, t10_surf = W(10, "nineteen"), W(10, "moved"), W(10, "ahead"), W(10, "Surf")
    t11_giant, t11_ans, t11_idea = W(11, "giant"), W(11, "answered"), W(11, "idea")
    t12_low, t12_det, t12_wheel = W(12, "low-price"), W(12, "detergent"), W(12, "Wheel")
    t13_lesson, t13_below, t13_prem, t13_huge, t13_market = W(13, "lesson"), W(13, "below"), W(13, "premium"), \
        W(13, "huge"), W(13, "market")
    t14_serve, t14_win, t14_even = W(14, "Serve"), W(14, "win"), W(14, "even")

    # ============================================================ the world
    board = Wall()
    film.items[film.items.index(film.board)] = board
    film.board = board

    BX = 5400.0                                                  # column B
    CW = 1700.0                                                  # half a cluster's width
    SW = 3300.0
    GAP = 1700.0
    RX0, RX1 = -2050.0, 2050.0                                   # rope ends, column A
    clusters = {}

    def rope(xc, y, t_in=-5.0, x0=None, x1=None):
        return add(Rope(xc + (x0 if x0 is not None else RX0), xc + (x1 if x1 is not None else RX1), y, t_in=t_in))

    # ============================================================ A1 HOOK (frame 0; line 1; the loop)
    QT = -3500.0
    rope(0.0, QT)
    HH = 1480.0
    hq = add(Cloth(0.0, QT, SW, HH, CLOTH, rows=[
        dict(text=F.Q_TOP, dy=300.0, size=210.0, font="lab", rgb=MADDER, track=0.16),
        dict(text=F.Q_TXT[0], dy=790.0, size=330.0, font="fig", max_w=3000.0),
        dict(text=F.Q_TXT[1], dy=1270.0, size=420.0, font="fig", rgb=MADDER, max_w=3000.0),
    ], border=(16.0, INDIGO), k=2, phase=0.3, seed=1))
    R2 = QT + HH + 230.0
    rope(0.0, R2)
    PW, PH = 1560.0, 980.0
    hn = add(Cloth(-860.0, R2, PW, PH, YELLOW, rows=[
        dict(text=F.TAG_N, dy=225.0, size=200.0, font="lab", track=0.12),
        dict(text=F.ABOUT, dy=390.0, size=140.0, font="lab", rgb=MADDER, track=0.12),
        dict(text=F.PRICE_N, dy=800.0, size=480.0, font="fig"),
        dict(text=F.PER_KG, dy=920.0, size=120.0, font="lab", track=0.12, rgb=MADDER),
    ], k=3, phase=1.1, seed=2))
    hs = add(Cloth(860.0, R2, PW, PH, BLUE, rows=[
        dict(text=F.TAG_S, dy=225.0, size=200.0, font="lab", track=0.12, rgb=WHITE_INK),
        dict(text=F.PRICE_S, dy=800.0, size=480.0, font="fig", rgb=WHITE_INK),
        dict(text=F.PER_KG, dy=920.0, size=120.0, font="lab", track=0.12, rgb=(250, 214, 96)),
    ], k=3, phase=2.3, seed=3))
    CR, CT_ = 250.0, 88.0
    LT = R2 + PH + 140.0 + F.COINS_SURF * CT_ + 80.0
    led1 = add(Ledge(-1850.0, 1850.0, LT))
    cb = led1.top_y()
    add(Coins(-860.0, cb, [-5.0] * F.COINS_NIRMA, CR, CT_, glints=(t1_three,), seed=3))
    add(Coins(860.0, cb, [-5.0] * F.COINS_SURF, CR, CT_, glints=(t1_thirteen,), seed=4))
    n1 = add(WallInk(F.COIN_NOTE, 0.0, LT + 80 + 170 + 230.0, 165.0, font="note", max_w=3200.0))
    n2 = add(WallInk(F.HOOK_SRC, 0.0, n1.y + 230.0, 165.0, font="note", max_w=3200.0))
    A1B = n2.y + 60.0
    bA = (-CW, QT - 80.0, CW, A1B)
    clusters["A1"] = bA

    # ============================================================ A2 DUEL (line 2)
    DT = A1B + GAP
    rope(0.0, DT)
    hk = add(Cloth(-1180.0, DT, 860.0, 760.0, YELLOW, rows=[
        dict(text=F.DUEL[0].rsplit(" ", 1)[0], dy=300.0, size=160.0, font="lab", max_w=700.0),
        dict(text=F.DUEL[0].rsplit(" ", 1)[1], dy=520.0, size=190.0, font="lab", max_w=700.0),
    ], t_in=L(2) - 0.35, k=4, phase=0.4, seed=4))
    giant = add(Cloth(560.0, DT, 2120.0, 2150.0, BLUE, rows=[
        dict(text=F.DUEL[2], dy=1050.0, size=470.0, font="fig", rgb=WHITE_INK, max_w=1800.0, t=t2_giant - 0.03, ph=True),
        dict(text=F.DUEL_SUB[1], dy=1420.0, size=220.0, font="lab", rgb=(250, 214, 96), track=0.08, max_w=1800.0,
             t=L(2) + 0.2),
    ], t_in=L(2) - 0.3, k=2, phase=1.7, seed=5))
    vs = add(WallInk(F.DUEL[1], -1180.0, DT + 760.0 + 420.0, 300.0, t_in=L(2) + 0.15, font="fig", rgb=MADDER))
    who = add(WallInk(F.DUEL_SUB[0].split(", ")[0] + ",", -1180.0, vs.y + 300.0, 165.0, t_in=t2_back, font="note"))
    who2 = add(WallInk(F.DUEL_SUB[0].split(", ")[1], -1180.0, who.y + 210.0, 165.0, t_in=t2_back, font="note"))
    A2B = DT + 2150.0 + 80.0
    bD = (-CW, DT - 120.0, CW, A2B)
    clusters["A2"] = bD

    # ============================================================ A3 1969 (line 3)
    YT = A2B + GAP
    rope(0.0, YT)
    coat = add(Hanger(-900.0, YT, 1450.0, 2100.0, t_in=L(3) - 0.4))
    towel = add(Cloth(820.0, YT, 1560.0, 1700.0, CLOTH, rows=[
        dict(text=F.YEAR_TXT, dy=720.0, size=520.0, font="fig", t=t3_nine - 0.03, ph=True, max_w=1300.0),
        dict(text=F.WHO.split()[0], dy=1040.0, size=200.0, font="lab", max_w=1300.0, t=t3_kar - 0.05),
        dict(text=F.WHO.split()[1], dy=1250.0, size=200.0, font="lab", max_w=1300.0, t=t3_kar + 0.1),
        dict(text=F.JOB[0], dy=1490.0, size=190.0, font="lab", rgb=MADDER, track=0.1, t=t3_chem - 0.05),
    ], stripes=[(0.05, 0.035, MADDER), (0.1, 0.012, MADDER), (0.9, 0.012, MADDER), (0.925, 0.035, MADDER)],
        t_in=L(3) - 0.25, k=3, phase=0.9, seed=6))
    jobn = add(WallInk(F.JOB[1], 0.0, YT + 2100.0 + 330.0, 170.0, t_in=t3_guj - 0.05, font="note", max_w=3200.0))
    A3B = jobn.y + 60.0
    bY = (-CW, YT - 200.0, CW, A3B)
    clusters["A3"] = bY

    # ============================================================ A4 HOME (line 4)
    HT = A3B + GAP
    rope(0.0, HT)
    hc = add(Cloth(0.0, HT, 3000.0, 1000.0, CLOTH, rows=[
        dict(text=F.HOME[0], dy=520.0, size=420.0, font="fig", max_w=2600.0, t=t4_ahm - 0.03),
        dict(text=F.HOME[1], dy=820.0, size=210.0, font="lab", rgb=MADDER, track=0.12, t=t4_home - 0.05),
    ], border=(14.0, MADDER), t_in=L(4) - 0.35, k=2, phase=2.0, seed=7))
    LH = HT + 1000.0 + 1250.0
    led2 = add(Ledge(-1850.0, 1850.0, LH, t_in=L(4) - 0.4))
    basin = add(Basin(-520.0, led2.top_y(), 1700.0, 640.0, [(-5.0, 0.12), (t4_mixed - 0.1, 0.12), (t4_powder + 0.2, 1.0)],
                      heap_h=520.0, t_in=L(4) - 0.3))
    add(Sack(1150.0, led2.top_y(), 860.0, 1050.0, F.SACK, t_in=L(4) - 0.2))
    pn = add(WallInk(F.POWDER, 0.0, LH + 80.0 + 170.0 + 260.0, 165.0, t_in=t4_powder - 0.05, font="note", max_w=3200.0))
    A4B = pn.y + 60.0
    bH = (-CW, HT - 150.0, CW, A4B)
    clusters["A4"] = bH

    # ============================================================ A5 CYCLE (line 5)
    CYT = A4B + GAP
    rope(0.0, CYT)
    pk_t = [t5_sold - 0.1, t5_door - 0.05, W(5, "to") - 0.05, t5_door2 - 0.05, W(5, "from") - 0.05]
    for i, tp in enumerate(pk_t):
        add(Packet(-1480.0 + i * 360.0, CYT + 4.0, 330.0, 540.0, t_in=tp, k=4 + i % 2, phase=i * 0.9))
    cc = add(Cloth(880.0, CYT, 1460.0, 1080.0, CLOTH, rows=[
        dict(text=F.CYCLE[0].rsplit(" ", 1)[0], dy=380.0, size=300.0, font="fig", max_w=1250.0),
        dict(text=F.CYCLE[0].rsplit(" ", 1)[1], dy=700.0, size=300.0, font="fig", max_w=1250.0),
        dict(text=F.CYCLE[1], dy=930.0, size=140.0, font="lab", rgb=MADDER, max_w=1250.0, track=0.06, t=t5_door2),
    ], t_in=L(5) - 0.35, k=3, phase=0.2, seed=8))
    GR = CYT + 1080.0 + 1500.0                                  # the plinth the bicycle stands on
    led3 = add(Ledge(-1850.0, 1850.0, GR, depth=60.0, face=150.0, t_in=L(5) - 0.4))
    add(BikeShadow(-250.0, led3.top_y() - 20.0, 520.0, L(5) - 0.2, t5_bike + 0.3))
    A5B = GR + 60.0 + 150.0 + 80.0
    bC = (-CW, CYT - 150.0, CW, A5B)
    clusters["A5"] = bC

    # ============================================================ B1 PRICE (lines 6-8)
    B1B = A5B
    PCR, PCT = 250.0, 92.0
    # height: header 520 + 220 + cloths 1080 + 140 + 13 coins + ledge + notes 1050
    B1H = 520.0 + 220.0 + 1080.0 + 140.0 + F.COINS_SURF * PCT + 80.0 + 1100.0
    PT = B1B - B1H
    rope(BX, PT)
    ph_ = add(Cloth(BX, PT, 1900.0, 520.0, CLOTH, rows=[
        dict(text=F.P_HEAD, dy=350.0, size=240.0, font="lab", track=0.1, max_w=1600.0, t=L(6) - 0.2)],
        border=(10.0, INDIGO), t_in=L(6) - 0.45, k=4, phase=0.5, seed=9, away=(L(8) - 0.35, None)))
    PR2 = PT + 520.0 + 220.0
    rope(BX, PR2)
    pn_ = add(Cloth(BX - 860.0, PR2, 1560.0, 1080.0, YELLOW, rows=[
        dict(text=F.P_N[0], dy=240.0, size=210.0, font="lab", track=0.12, t=t6_nirma - 0.05),
        dict(text=F.ABOUT, dy=420.0, size=140.0, font="lab", rgb=MADDER, track=0.12, t=t6_three - 0.03),
        dict(text=F.PRICE_N, dy=820.0, size=460.0, font="fig", t=t6_three - 0.03, ph=True),
        dict(text=F.P_N_NOTE, dy=990.0, size=130.0, font="lab", rgb=MADDER, max_w=1350.0, t=t6_kilo + 0.05),
    ], t_in=L(6) - 0.3, k=3, phase=1.4, seed=10))
    ps_ = add(Cloth(BX + 860.0, PR2, 1560.0, 1080.0, BLUE, rows=[
        dict(text=F.P_S[0], dy=240.0, size=210.0, font="lab", track=0.12, rgb=WHITE_INK, t=t7_surf - 0.05),
        dict(text=F.PRICE_S, dy=820.0, size=460.0, font="fig", rgb=WHITE_INK, t=t7_thirteen - 0.03, ph=True),
        dict(text=F.HLL, dy=990.0, size=130.0, font="lab", rgb=(250, 214, 96), track=0.06, max_w=1350.0,
             t=t7_hind),
    ], t_in=L(6) - 0.2, k=3, phase=2.6, seed=11))
    PLT = PR2 + 1080.0 + 140.0 + F.COINS_SURF * PCT + 80.0
    led4 = add(Ledge(BX - 1850.0, BX + 1850.0, PLT, t_in=L(6) - 0.4))
    pb = led4.top_y()
    dn = [t6_three - 0.02 + 0.13 * i for i in range(F.COINS_NIRMA)]
    span = max(0.6, (t8_third - 0.4) - t7_thirteen)              # 13 coins pour in until the third mark
    ds = [t7_thirteen - 0.02 + span * i / (F.COINS_SURF - 1) for i in range(F.COINS_SURF)]
    film._clinks = [(x_, 0.5) for x_ in dn + ds]
    add(Coins(BX - 860.0, pb, dn, PCR, PCT, seed=3))
    add(Coins(BX + 860.0, pb, ds, PCR, PCT, seed=4))
    y3 = pb - F.THIRD_COINS * PCT - PCT * 0.26 * 0.0
    third = add(ThirdMark(BX + 860.0 + PCR + 60.0, BX - 860.0 - PCR - 80.0, y3, t8_third - 0.2, F.THIRD_TXT,
                          BX, y3 - 110.0, 190.0))
    lv1 = add(WallInk(F.LESS[0], BX, PLT + 80 + 170 + 380.0, 300.0, t_in=t8_less, font="fig", rgb=MADDER, max_w=3200.0))
    lv2 = add(WallInk(F.LESS[1], BX, lv1.y + 330.0, 220.0, t_in=t8_price - 0.1, font="lab", max_w=3200.0, track=0.08))
    psrc = add(WallInk(F.P_SRC, BX, lv2.y + 230.0, 160.0, t_in=t8_price, font="note", max_w=3200.0))
    B1T_ = PT
    bP6 = (BX - CW, PT - 120.0, BX + CW, PLT + 300.0)
    bP8 = (BX - CW, PR2 - 120.0, BX + CW, psrc.y + 60.0)
    clusters["B1"] = (BX - CW, PT - 120.0, BX + CW, psrc.y + 60.0)

    # ============================================================ B2 RISE (line 9)
    B2B = B1T_ - GAP
    B2H = 2350.0
    RT = B2B - B2H
    rope(BX, RT)
    n_p = 10
    for i in range(n_p):
        tp = t9_dist - 0.25 + 0.06 * i
        add(Packet(BX - 1500.0 + i * 333.0, RT + 4.0, 290.0, 470.0, t_in=tp, k=4 + i % 3, phase=i * 0.7, sound=(i % 3 == 0)))
    RR2 = RT + 700.0
    rope(BX, RR2, x0=-200.0)
    lc = add(Cloth(BX + 780.0, RR2, 1700.0, 1250.0, CLOTH, rows=[
        dict(text=F.GROW[0], dy=360.0, size=190.0, font="lab", max_w=1180.0, dx=330.0, align="left", check=True, t=t9_dist),
        dict(text=F.GROW[1], dy=700.0, size=190.0, font="lab", max_w=1180.0, dx=330.0, align="left", check=True, t=t9_jingle),
        dict(text=F.GROW[2], dy=1040.0, size=190.0, font="lab", max_w=1180.0, dx=330.0, align="left", check=True,
             rgb=MADDER, t=t9_house),
    ], t_in=L(9) - 0.4, k=3, phase=0.7, seed=12))
    RLY = RR2 + 1250.0 + 40.0
    led5 = add(Ledge(BX - 1850.0, BX - 100.0, RLY, t_in=L(9) - 0.4))
    notes_t = [t9_jingle - 0.05 + 0.22 * i for i in range(6)]
    add(Radio(BX - 1000.0, led5.top_y(), 1150.0, 720.0, t_in=L(9) - 0.3, notes=notes_t))
    film._notes = notes_t
    bR = (BX - CW, RT - 150.0, BX + CW, RLY + 260.0)
    clusters["B2"] = bR

    # ============================================================ B3 AHEAD (line 10)
    B3B = RT - 150.0 - GAP
    B3H = 2950.0
    AT = B3B - B3H
    rope(BX, AT)
    dec = add(Cloth(BX, AT, 2000.0, 800.0, CLOTH, rows=[
        dict(text=F.DECADE_TXT, dy=560.0, size=420.0, font="fig", t=t10_nine - 0.03, ph=True, max_w=1700.0)],
        stripes=[(0.06, 0.04, INDIGO), (0.9, 0.04, INDIGO)], t_in=L(10) - 0.4, k=3, phase=1.9, seed=13))
    AR2 = AT + 800.0 + 260.0
    rope(BX, AR2, x0=-2150.0, x1=2150.0)
    ss_ = add(Cloth(BX + 820.0, AR2, 1300.0, 950.0, BLUE, rows=[
        dict(text=F.TAG_S, dy=560.0, size=340.0, font="fig", rgb=WHITE_INK, max_w=1100.0)],
        t_in=L(10) - 0.3, k=3, phase=0.4, seed=14, slide=[(-5.0, BX + 820.0), (t10_ahead - 0.2, BX + 820.0),
                                                           (t10_ahead + 0.6, BX - 720.0)]))
    nn_ = add(Cloth(BX - 820.0, AR2, 1300.0, 950.0, YELLOW, rows=[
        dict(text=F.TAG_N, dy=560.0, size=340.0, font="fig", max_w=1100.0)],
        t_in=L(10) - 0.2, k=3, phase=2.2, seed=15, z=43, slide=[(-5.0, BX - 820.0), (t10_ahead - 0.25, BX - 820.0),
                                                                (t10_ahead + 0.55, BX + 760.0)]))
    ah1 = add(WallInk(F.AHEAD[0], BX, AR2 + 950.0 + 380.0, 250.0, t_in=t10_ahead + 0.25, font="fig", rgb=MADDER, max_w=3200.0))
    ah2 = add(WallInk(F.AHEAD[1], BX, ah1.y + 290.0, 220.0, t_in=t10_ahead + 0.4, font="lab", max_w=3200.0, track=0.08))
    asrc = add(WallInk(F.AHEAD_SRC, BX, ah2.y + 230.0, 160.0, t_in=t10_ahead + 0.5, font="note", max_w=3200.0))
    bAh = (BX - CW, AT - 150.0, BX + CW, asrc.y + 60.0)
    clusters["B3"] = bAh

    # ============================================================ B4 WHEEL (lines 11-12)
    B4B = AT - 150.0 - GAP
    B4H = 3150.0
    WT = B4B - B4H
    rope(BX, WT)
    gs = add(Cloth(BX, WT, 2500.0, 1350.0, BLUE, rows=[
        dict(text=F.HLL, dy=380.0, size=200.0, font="lab", rgb=(250, 214, 96), track=0.12),
        dict(text=F.ANSWER[0].rsplit(" ", 1)[0], dy=760.0, size=330.0, font="fig",
             rgb=WHITE_INK, max_w=2200.0, t=t11_ans - 0.05),
        dict(text=F.ANSWER[0].rsplit(" ", 1)[1], dy=1150.0, size=330.0, font="fig", rgb=WHITE_INK, max_w=2200.0,
             t=t11_ans + 0.1),
    ], t_in=L(11) - 0.4, k=2, phase=1.2, seed=16))
    WR2 = WT + 1350.0 + 280.0
    rope(BX, WR2)
    wn = add(Cloth(BX - 820.0, WR2, 1250.0, 850.0, YELLOW, rows=[
        dict(text=F.TAG_N, dy=470.0, size=300.0, font="fig", max_w=1050.0),
        dict(text=F.WHEEL_SUB[0], dy=700.0, size=150.0, font="lab", rgb=MADDER, track=0.1)],
        t_in=L(11) + 0.3, k=3, phase=0.1, seed=17))
    ww = add(Cloth(BX + 820.0, WR2, 1250.0, 850.0, BLUE, rows=[
        dict(text=F.WHEEL, dy=470.0, size=300.0, font="fig", rgb=WHITE_INK, max_w=1050.0, t=t12_wheel - 0.03, ph=True),
        dict(text=F.WHEEL_SUB[0], dy=700.0, size=150.0, font="lab", rgb=(250, 214, 96), track=0.1, t=t12_low)],
        t_in=t12_low - 0.3, k=3, phase=1.6, seed=18))
    wl = add(WallInk(F.WHEEL_SUB[1], BX, WR2 + 850.0 + 330.0, 200.0, t_in=t12_wheel + 0.2, font="lab", max_w=3200.0, track=0.06))
    wsrc = add(WallInk(F.WHEEL_SRC, BX, wl.y + 230.0, 160.0, t_in=t12_wheel + 0.3, font="note", max_w=3200.0))
    bW11 = (BX - CW, WT - 150.0, BX + CW, WR2 + 900.0)
    bW12 = (BX - CW, WT - 150.0, BX + CW, wsrc.y + 60.0)
    clusters["B4"] = bW12

    # ============================================================ B5 LESSON (line 13)
    B5B = WT - 150.0 - GAP
    B5H = 2500.0
    ST = B5B - B5H
    rope(BX, ST)
    prem = add(Cloth(BX, ST, 2500.0, 850.0, BLUE, rows=[
        dict(text=F.LESSON[0], dy=520.0, size=300.0, font="fig", rgb=WHITE_INK, max_w=2200.0, t=t13_prem - 0.05)],
        t_in=L(13) - 0.4, k=2, phase=0.8, seed=19))
    SR2 = ST + 850.0 + 380.0
    rope(BX, SR2)
    palette = [YELLOW, CLOTH, (224, 120, 60), YELLOW, (150, 190, 120), CLOTH, YELLOW, (230, 170, 190), CLOTH, YELLOW]
    for i in range(9):
        hh = 520.0 + 90.0 * ((i * 7) % 3)
        add(Cloth(BX - 1460.0 + i * 365.0, SR2, 330.0, hh, palette[i], t_in=t13_below - 0.2 + 0.07 * i, k=4 + i % 2,
                  phase=i * 0.8, seed=30 + i, pegs=[0.0], sound=(i % 3 == 0),
                  stripes=([(0.8, 0.06, MADDER)] if i % 4 == 1 else [])))
    mk1 = add(WallInk(F.LESSON2[0], BX, SR2 + 700.0 + 400.0, 300.0, t_in=t13_huge, font="fig", rgb=MADDER, max_w=3200.0))
    bS = (BX - CW, ST - 150.0, BX + CW, mk1.y + 120.0)
    clusters["B5"] = bS

    # ============================================================ camera
    z0 = frame(0.0, *bA, rot=-0.12, light=(0.0, R2 + 200.0))
    frame(t1_three + 0.3, *sh(bA, 0.0, 30.0), rot=-0.08, k=1.01, light=(-400.0, LT - 300.0))
    frame(E(1) - 0.05, *sh(bA, 0.0, 60.0), rot=-0.03, k=1.02, light=(400.0, LT - 400.0))
    # A2 DUEL
    frame(L(2) + 0.3, *bD, rot=0.08, light=(0.0, DT + 900.0), zmax=0.98)
    frame(t2_giant + 0.2, *sh(bD, 0.0, 30.0), rot=0.05, k=1.02, light=(500.0, DT + 1100.0), zmax=0.98)
    frame(E(2) + 0.05, *sh(bD, 0.0, 50.0), rot=0.04, k=1.03, light=(300.0, DT + 1100.0), zmax=0.98)
    # A3 1969
    frame(L(3) + 0.35, *bY, rot=-0.06, light=(300.0, YT + 900.0), zmax=1.0)
    frame(t3_chem + 0.2, *sh(bY, 0.0, 40.0), rot=-0.04, k=1.02, light=(600.0, YT + 1200.0), zmax=1.0)
    frame(E(3) + 0.05, *sh(bY, 0.0, 60.0), rot=-0.02, k=1.03, light=(0.0, YT + 1500.0), zmax=1.0)
    # A4 HOME
    frame(L(4) + 0.3, *bH, rot=0.06, light=(0.0, HT + 800.0), zmax=1.0)
    frame(t4_powder + 0.2, *sh(bH, 0.0, 40.0), rot=0.04, k=1.02, light=(-400.0, LH - 300.0), zmax=1.0)
    frame(E(4) + 0.03, *sh(bH, 0.0, 50.0), rot=0.03, k=1.025, light=(-400.0, LH - 300.0), zmax=1.0)
    # A5 CYCLE
    frame(L(5) + 0.3, *bC, rot=-0.05, light=(-300.0, CYT + 900.0), zmax=1.0)
    frame(t5_bike + 0.2, *sh(bC, 0.0, 40.0), rot=-0.03, k=1.02, light=(-200.0, GR - 600.0), zmax=1.0)
    frame(E(5) + 0.05, *sh(bC, 0.0, 50.0), rot=-0.02, k=1.025, light=(-200.0, GR - 600.0), zmax=1.0)
    # B1 PRICE
    frame(L(6) + 0.35, *bP6, rot=0.05, light=(BX - 500.0, PR2 + 500.0))
    frame(t6_three + 0.3, *sh(bP6, 0.0, 30.0), rot=0.03, k=1.02, light=(BX - 600.0, PR2 + 900.0))
    frame(L(7) + 0.2, *sh(bP6, 0.0, 50.0), rot=0.0, k=1.025, light=(BX + 300.0, PR2 + 900.0))
    frame(t7_thirteen + 0.4, *sh(bP6, 0.0, 70.0), rot=-0.03, k=1.03, light=(BX + 600.0, PLT - 400.0))
    frame(L(8) + 0.25, *bP8, rot=-0.04, light=(BX, PLT - 300.0))
    frame(E(8) + 0.05, *sh(bP8, 0.0, 40.0), rot=-0.02, k=1.025, light=(BX, PLT))
    # B2 RISE
    frame(L(9) + 0.35, *bR, rot=0.05, light=(BX, RT + 700.0))
    frame(t9_jingle + 0.3, *sh(bR, 0.0, 30.0), rot=0.03, k=1.02, light=(BX - 400.0, RR2 + 500.0))
    frame(E(9) + 0.05, *sh(bR, 0.0, 50.0), rot=0.02, k=1.03, light=(BX + 300.0, RR2 + 700.0))
    # B3 AHEAD
    frame(L(10) + 0.3, *bAh, rot=-0.05, light=(BX, AT + 900.0))
    frame(t10_ahead + 0.5, *sh(bAh, 0.0, 40.0), rot=-0.03, k=1.02, light=(BX + 300.0, AR2 + 600.0))
    frame(E(10) + 0.05, *sh(bAh, 0.0, 60.0), rot=-0.02, k=1.03, light=(BX, AR2 + 900.0))
    # B4 WHEEL
    frame(L(11) + 0.3, *bW11, rot=0.05, light=(BX, WT + 700.0))
    frame(E(11) + 0.05, *sh(bW11, 0.0, 30.0), rot=0.03, k=1.02, light=(BX, WT + 900.0))
    frame(t12_wheel + 0.3, *bW12, rot=-0.03, light=(BX + 400.0, WR2 + 500.0))
    frame(E(12) + 0.05, *sh(bW12, 0.0, 40.0), rot=-0.02, k=1.02, light=(BX + 300.0, WR2 + 600.0))
    # B5 LESSON
    frame(L(13) + 0.3, *bS, rot=0.05, light=(BX, ST + 500.0))
    frame(t13_huge + 0.2, *sh(bS, 0.0, 30.0), rot=0.03, k=1.02, light=(BX, SR2 + 400.0))
    frame(L(14) + 0.05, *sh(bS, 0.0, 50.0), rot=0.02, k=1.03, light=(BX, SR2 + 500.0))
    frame(t14_win - 0.05, *sh(bS, 0.0, 60.0), rot=0.02, k=1.035, light=(BX, SR2 + 500.0))
    t_A = E(14) - 0.1
    frame(t_A, *bA, rot=-0.12, light=(0.0, R2 + 200.0))

    def wob(t):
        hx = 7 * math.sin(t * 0.83 + 1.3) + 4 * math.sin(t * 1.71 + 0.2) + 2.5 * math.sin(t * 3.3)
        hy = 6 * math.sin(t * 0.67 + 2.1) + 3.5 * math.sin(t * 1.93 + 1.1) + 2 * math.sin(t * 2.9 + 0.5)
        hr = 0.12 * math.sin(t * 0.51 + 0.4) + 0.05 * math.sin(t * 1.37)
        return hx, hy, hr
    k0 = [k for k in film.cam_keys if k[0] == 0.0][0]
    w0 = wob(0.0)
    n0 = int(math.ceil((dur - 0.6) * 30))
    hold = [n / 30 for n in range(n0, int(math.floor(dur * 30)) + 1)] + [dur]
    assert E(13) + 0.4 < t_A < hold[0] - 0.05, ("no room for the loop", E(13), t_A, hold[0])
    for th_ in hold:
        w1 = wob(th_)
        film.cam_keys.append((th_, k0[1] + (w0[0] - w1[0]) / k0[3], k0[2] + (w0[1] - w1[1]) / k0[3], k0[3],
                              k0[4] + w0[2] - w1[2]))
    f0 = [x for x in film.focus_keys if x[0] == 0.0][0]
    film.focus(t_A, *f0[1:])
    film.focus(dur - 0.6, *f0[1:])
    film.focus(dur, *f0[1:])
    film._cam = None
    for th_ in hold:
        c0_, c1_ = film.camera(0.0), film.camera(th_)
        assert max(abs(a - b) for a, b in zip(c0_, c1_)) < 1e-3, (th_, c0_, c1_)

    add(Band(0.655, False))
    add(Band(0.058, True, soft=0.016))
    add(Disclaimer([F.SOURCES_TXT, F.DISCLAIMER_TXT]))

    # ============================================================ sound
    film.cue("impact", t1_thirteen - 0.02, 0.08)
    film.cue("impact", t3_nine - 0.02, 0.06)
    film.cue("impact", t7_thirteen - 0.02, 0.06)
    film.cue("impact", t10_nine - 0.02, 0.06)
    film.cue("impact", t12_wheel - 0.02, 0.08)
    film.cue("riser", L(11) - 1.0, 0.04, dur=1.0)
    film.cue("boom", t13_lesson - 0.02, 0.1)
    auto = [x for x in film.all_cues() if x["type"] == "whoosh" and x["gain"] >= 0.3]
    film.auto_whoosh = False
    starts = [L(i) for i in sorted(doc.seg)]
    ends = [E(i) for i in sorted(doc.seg)]
    for x in auto:
        t_w, g_w = max(0.0, x["t"] - 0.08), round(min(0.4, 0.55 * x["gain"]), 2)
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
    import json as _json
    spans = []
    wj = doc.dir / "audio" / "words.json"
    if wj.exists():
        for ln in _json.loads(wj.read_text()).get("lines", {}).values():
            spans += [tuple(w_) for w_ in ln if w_[0] is not None]
    cues = film.all_cues()
    film.auto_cues = False
    film.sfx = []
    for x in cues:
        g = x["gain"]
        if x["type"] in ("slide", "tick", "pencil", "ticks", "marker", "click", "stamp"):
            g = min(g, 0.12)
        if x["type"] not in ("whoosh", "boom", "riser") and any(-0.15 <= x["t"] - s0 <= 0.3 for s0 in starts if s0 > 0.5):
            g = min(g, 0.06)
        if x["type"] in ("slide", "tick", "pencil", "click", "shimmer", "ticks", "marker", "pop", "drop", "snip", "stamp") and \
                any(a_ - 0.05 <= x["t"] <= b_ for a_, b_ in spans):
            g = min(g, 0.05)
        film.sfx.append(dict(x, gain=round(g, 3)))
    film._z0 = z0
    film._clusters = clusters
    film._hits = dict(t0=0.0, l1=E(1) - 0.05, l2=E(2), l3=E(3) + 0.05, l4=E(4) + 0.05, l5=E(5) + 0.05, l6=E(6) + 0.05,
                      l7=E(7) + 0.05, l8=E(8) + 0.05, l9=E(9) + 0.05, l10=E(10) + 0.05, l11=E(11) + 0.05,
                      l12=E(12) + 0.05, l13=E(13), l14=t_A, end=dur - 0.2)
    film._timing_report = T.report()
    return film
