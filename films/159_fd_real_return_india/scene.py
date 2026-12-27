"""159: FD REAL RETURN: 6.5% INTEREST, -1.5% AFTER TAX & INFLATION.  Vertical Short (1080x1920) on this film's own
world, STEEL ON GRANITE: an Indian kitchen counter at night seen from above. Polished black galaxy granite with its
bronze flecks (make_board.py granite.png) under one warm bulb, steel katoris of rice, a steel thali and a tumbler at
the edges, a few spilled grains. The big words are cut into the stone (Teko, pale, with a dark cut edge); gains in
turmeric, losses in chilli red; small notes in Hind; kirana price stickers for keys.

  TRUE SCALE  one steel bowl of rice = what Rs 1,000 buys today. Rs 1 lakh = 100 bowls (10 x 10). The interest adds
              6.5 bowls of turmeric rice; tax empties 1.95 of them; a year on, prices up CPI% empty 6.08 bowls from
              the end: 98.47 of the first 100 stay full, and the 1.53 empty bowls ARE the -1.5% (facts.py asserts it).
  FIGURES     every figure comes from facts.py; a figure appears whole on its spoken word (a dim placeholder before
              it), never rolling, never typed on. Inflation figures all derive from facts.CPI (update_cpi.md).
  Layout (x right, y down, world px):
      HOOK     question, 6.5% -> -1.5% (x 0, y -3000..700)                                 1, 2, 12 (loop)
      RATE     SBI 6.50% (x 0, y 2000..4500)                                                3
      TODAY    100 + 6.5 bowls, the tally (x 0, y 5600..12100)                              4-6
      A YEAR ON the same bowls after inflation, -1.5%, +0.3% (x 5000, y 5400..12700)        7-9
      LESSON   CHECK ANY RETURN / SAFE != GROWING (x 5000, y 900..4300)                     10-11
Camera: HOOK (frame 0) -> RATE -> TODAY (whole, then down the tally) -> diagonal whip along the "a year on" trail ->
A YEAR ON (top, then down) -> up to LESSON -> left to the frame-0 key; the last 0.6 s hold it frame by frame
(handheld wobble cancelled, as in films 128-158). Everything in the frame-0 view is static, so the last frame is the
first. Resting frames keep lettering between 8.5 % and 64 % of the height and 6 % and 86.5 % of the width; Band
redraws the plain granite below 65.5 % and a dark fade above 6.1 % (captions, fixed lines, the player's icons).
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
from engine import (SAMPLING, Film, Item, ease_in_out, ease_out_back, ease_out_cubic, paint, partial_path,  # noqa: E402
                    ramp)

# ------------------------------------------------------------------ the look
BG = (6, 6, 8)                    # beyond the light
DIM = (2, 2, 3)
ETCH = (232, 228, 218)            # letters cut into the stone (pale, matte)
STEEL = (200, 208, 216)
HALDI = (255, 190, 38)            # turmeric: the gain
HALDI_T = (255, 204, 84)
CHILLI = (240, 74, 54)            # chilli red: the loss
MUTE = (178, 172, 162)            # small notes
GHOSTC = (118, 112, 104)          # placeholders
WARM = (255, 206, 150)            # the bulb
STICK = (244, 238, 222)           # price-sticker stock
INK = (34, 26, 22)

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.085, 0.64
LEFT_F, RIGHT_F = 0.06, 0.865

LOOP = None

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


def tile_rect(c, img, rect, tw_, ox=0.0, oy=0.0, p=None, th_=None):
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
            c.drawImageRect(img, skia.Rect.MakeXYWH(x, y, tw_ + 0.5, th_ + 0.5), SAMPLING, p)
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


def add_glow(c, x, y, r, rgb, a, sy=1.0, sx=1.0):
    if a <= 0.005:
        return
    p = rad(0, 0, r, [(rgb[0], rgb[1], rgb[2], int(255 * min(1.0, a))), (rgb[0], rgb[1], rgb[2], int(90 * min(1.0, a))),
                      (rgb[0], rgb[1], rgb[2], 0)], [0.0, 0.4, 1.0])
    p.setBlendMode(skia.BlendMode.kScreen)
    c.save(); c.translate(x, y); c.scale(sx, sy)
    c.drawCircle(0, 0, r, p)
    c.restore()


def hsh(i, salt=0):
    v = math.sin(i * 12.9898 + salt * 78.233) * 43758.5453
    return v - math.floor(v)


def pop_scale(t, t0, dur=0.24, k=0.12):
    if t < t0:
        return 1.0 + k
    u = min(1.0, (t - t0) / dur)
    return 1.0 + k * (1 - ease_out_back(u, 2.2))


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


def _mul(rgb):
    p = paint(rgb, 1.0)
    p.setBlendMode(skia.BlendMode.kMultiply)
    return p


def alpha_paint(a):
    p = skia.Paint(AntiAlias=True)
    p.setAlphaf(max(0.0, min(1.0, a)))
    return p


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


# ------------------------------------------------------------------ the counter
def granite_base(c, res, v):
    c.drawRect(v, paint(BG, 1.0))
    tile_rect(c, tex(res, "granite", 1024), v, BOARD.GRANITE_W)
    c.drawRect(v, _mul((196, 190, 182)))                         # night: the lights add back


class Granite(Item):
    """The board: polished black galaxy granite edge to edge, with a long soft sheen where the tube light's
    reflection lies along the polish."""
    z = -100

    def __init__(self, sheens):
        super().__init__(-5.0, None, None, False)
        self.sheens = sheens                                     # [(x, y, rx, ry, rot, a)]

    def draw(self, c, res, t):
        v = res.view
        granite_base(c, res, v)
        for (x, y, rx, ry, rot, a) in self.sheens:
            if not skia.Rect.Intersects(skia.Rect.MakeLTRB(x - rx * 1.5, y - rx * 1.5, x + rx * 1.5, y + rx * 1.5), v):
                continue
            c.save(); c.translate(x, y); c.rotate(rot)
            add_glow(c, 0, 0, rx, (210, 200, 186), a, sy=ry / rx)
            c.restore()


class Lights(Item):
    """Warm bulb pools on the stone (additive); keys per pool."""
    z = -90

    def __init__(self, pools):
        super().__init__(-5.0, None, None, False)
        self.pools = pools                    # [(x, y, r, rgb, amp, sy, keys)]

    def draw(self, c, res, t):
        for (x, y, r, rgb, amp, sy, keys) in self.pools:
            k = keyed(keys, t)
            if k > 0.01:
                add_glow(c, x, y, r, rgb, amp * k, sy)


class Props(Item):
    """Set dressing: steel thali / tumbler sprites with contact shadows, and spilled rice grains."""
    z = -70

    def __init__(self, things, grains):
        super().__init__(-5.0, None, None, False)
        self.things, self.grains = things, grains                # [(sprite, cx, cy, d, rot)], [(x, y, rot, k)]
        xs = [x for _, x, _, _, _ in things] + [g[0] for g in grains]
        ys = [y for _, _, y, _, _ in things] + [g[1] for g in grains]
        self.box = skia.Rect.MakeLTRB(min(xs) - 2000, min(ys) - 2000, max(xs) + 2000, max(ys) + 2000)

    def bounds(self, res):
        return self.box

    def draw(self, c, res, t):
        v = res.view
        sh = tex(res, "shadow", 128)
        for (name, x, y, d, rot) in self.things:
            r = skia.Rect.MakeXYWH(x - d / 2, y - d / 2, d, d)
            if not skia.Rect.Intersects(r.makeOutset(300, 300), v):
                continue
            c.drawImageRect(sh, r.makeOffset(d * 0.05, d * 0.07).makeOutset(d * 0.08, d * 0.08), SAMPLING, alpha_paint(0.9))
            c.save(); c.translate(x, y); c.rotate(rot); c.translate(-x, -y)
            c.drawImageRect(tex(res, name, 512 if name == "thali" else 256), r, SAMPLING, skia.Paint(AntiAlias=True))
            c.restore()
        gp, gs = paint((236, 230, 214), 0.9), paint((0, 0, 0), 0.55)
        for (x, y, rot, k) in self.grains:
            if not v.contains(x, y):
                continue
            c.save(); c.translate(x, y); c.rotate(rot)
            rr = skia.Rect.MakeLTRB(-23 * k, -7 * k, 23 * k, 7 * k)
            c.drawOval(rr.makeOffset(4, 6), gs)
            c.drawOval(rr, gp)
            c.restore()


# ------------------------------------------------------------------ the bowls (the true-scale field)
def wedge(cx, cy, r, f0, f1):
    """Pie path from fraction f0 to f1 of a turn, clockwise from 12 o'clock."""
    p = skia.Path()
    if f1 - f0 >= 0.9999:
        p.addCircle(cx, cy, r)
        return p
    p.moveTo(cx, cy)
    p.arcTo(skia.Rect.MakeLTRB(cx - r, cy - r, cx + r, cy + r), -90 + 360 * f0, 360 * (f1 - f0), False)
    p.close()
    return p


class Bowls(It):
    """A field of steel katoris on the stone, cols to a row; bowl i (0-based) sits in row i // cols (bowls 100+ in a
    row of their own, a little lower). fill(t) = how many bowls hold rice (a fraction fills a wedge clockwise from
    12 o'clock); rice of bowls under `split` is white, from `split` on turmeric. appear: bowl i pops in at
    t_app(i). marks: (lo, hi, rgb, t0, a) ranges drawn as a tint over those bowl fractions from t0 (the tax that
    left, a ghost of what could have been)."""
    z = -40

    def __init__(self, x0, y0, pitch, n, fill_keys, t_sweep, sweep_dur, t_extra, cols=10, split=100, extra_gap=90.0,
                 marks=(), sound=True, linear=True, rim=None, t_bowls=None, bowls_dur=0.5):
        super().__init__(min(t_sweep, t_extra, t_bowls if t_bowls is not None else 1e9), None, None, sound)
        self.t_bowls, self.bowls_dur = t_bowls, bowls_dur
        self.x0, self.y0, self.p, self.n, self.cols, self.split = x0, y0, pitch, n, cols, split
        self.keys, self.t_sweep, self.sweep_dur, self.t_extra = fill_keys, t_sweep, sweep_dur, t_extra
        self.extra_gap, self.marks, self.linear, self.rim = extra_gap, list(marks), linear, rim
        self.d = pitch * 0.9

    def center(self, i):
        if i >= self.split:
            j = i - self.split
            return (self.x0 + (j % self.cols + 0.5) * self.p,
                    self.y0 + (self.split // self.cols + j // self.cols + 0.5) * self.p + self.extra_gap)
        return self.x0 + (i % self.cols + 0.5) * self.p, self.y0 + (i // self.cols + 0.5) * self.p

    def bottom(self):
        return self.center(self.n - 1)[1] + self.p / 2

    def rect(self):
        return self.x0, self.y0, self.x0 + self.cols * self.p, self.bottom()

    def bounds(self, res):
        x0, y0, x1, y1 = self.rect()
        return skia.Rect.MakeLTRB(x0 - 400, y0 - 400, x1 + 400, y1 + 400)

    def t_bowl(self, i):
        """When bowl i's empty steel bowl arrives (before its rice, if t_bowls is set)."""
        if self.t_bowls is None or i >= self.split:
            return self.t_app(i)
        return self.t_bowls + self.bowls_dur * (i // self.cols) / max(1, self.split // self.cols) + 0.01 * (i % self.cols)

    def t_app(self, i):
        if i < self.split:
            return self.t_sweep + self.sweep_dur * (i // self.cols) / max(1, self.split // self.cols) + 0.012 * (i % self.cols)
        return self.t_extra + 0.075 * (i - self.split)

    def cues(self):
        out = []
        if self.t_bowls is not None and self.t_bowls > 0:
            out.append(("ticks", self.t_bowls, 0.05, {}))
        if self.t_sweep > 0:
            out.append(("ticks", self.t_sweep, 0.06, {}))
        if self.t_extra > 0 and self.n > self.split:
            for k in range(min(self.n - self.split, 7)):
                out.append(("drop", self.t_extra + 0.075 * k, 0.035, {}))
        return out

    def fill(self, t):
        return keyed(self.keys, t, ease=not self.linear)

    def draw(self, c, res, t):
        a_all = self.fade(t)
        if a_all <= 0.01:
            return
        v = res.view
        bowl = tex(res, "bowl", 256)
        rice = tex(res, "rice", 256)
        riceY = tex(res, "riceY", 256)
        sh = tex(res, "shadow", 128)
        F_ = self.fill(t)
        d, rr = self.d, self.d * 0.40
        for i in range(self.n):
            cx, cy = self.center(i)
            if cx + d < v.left() or cx - d > v.right() or cy + d < v.top() or cy - d > v.bottom():
                continue
            ta = self.t_app(i)
            tb = self.t_bowl(i)
            if tb > 0 and t < tb:
                continue
            u = ramp(t, tb, 0.16) if tb > 0 else 1.0
            s = 0.55 + 0.45 * ease_out_back(u, 2.0) if u < 1 else 1.0
            a = a_all * min(1.0, u * 1.6)
            r_ = skia.Rect.MakeXYWH(cx - d / 2 * s, cy - d / 2 * s, d * s, d * s)
            c.drawImageRect(sh, r_.makeOffset(d * 0.06, d * 0.09).makeOutset(d * 0.10, d * 0.10), SAMPLING,
                            alpha_paint(0.85 * a))
            c.drawImageRect(bowl, r_, SAMPLING, alpha_paint(a))
            f = max(0.0, min(1.0, F_ - i))
            if ta > 0 and tb < ta:                              # the rice arrives after its bowl: a quick clockwise fill
                f = min(f, ease_out_cubic(ramp(t, ta, 0.18)))
            img = rice if i < self.split else riceY
            if f >= 0.999:
                c.drawImageRect(img, r_, SAMPLING, alpha_paint(a))
            elif f > 0.001:
                c.save()
                c.clipPath(wedge(cx, cy, d * 0.5 * s, 0.0, f), skia.ClipOp.kIntersect, True)
                c.drawImageRect(img, r_, SAMPLING, alpha_paint(a))
                c.restore()
            for (lo, hi, rgb, t0, am, kind) in self.marks:
                if t < t0:
                    continue
                f0, f1 = max(0.0, min(1.0, lo - i)), max(0.0, min(1.0, hi - i))
                if f1 - f0 <= 0.001:
                    continue
                k = ramp(t, t0, 0.35) * a
                if kind == "ghost":
                    c.save()
                    c.clipPath(wedge(cx, cy, d * 0.5 * s, f0, f1), skia.ClipOp.kIntersect, True)
                    c.drawImageRect(riceY, r_, SAMPLING, alpha_paint(am * k))
                    c.restore()
                    c.drawPath(wedge(cx, cy, rr * 1.02 * s, f0, f1), paint(rgb, 0.9 * k, stroke=14))
                else:                                           # the tax: a chilli stain where the rice was
                    c.drawPath(wedge(cx, cy, rr * s, f0, f1), paint(rgb, am * k))
                    c.drawCircle(cx, cy, d * 0.47 * s, paint(rgb, 0.85 * k, stroke=16))
            if self.rim and i < self.n:
                pass


# ------------------------------------------------------------------ type
class Etch(It):
    """Letters cut into the granite (Teko): pale matte fill with a dark cut edge up-left and a faint lit edge
    down-right; figures in turmeric or chilli get a soft glow. (x, y) = anchor (align) and BASELINE. land = t: from
    t_in a dim placeholder ph (if given) until t, then the text with a flash and a press-in; appear: 'wipe' (digit-free
    text only), 'rise', or 'type' (digit-free text only). pulses: flash times (no size change)."""
    z = 70

    def __init__(self, text, x, y, size, t_in=-5.0, rgb=ETCH, font="cut", align="center", track=0.02, land=None,
                 ph=None, appear="wipe", dur=0.35, max_w=None, t_out=None, away=None, sound=True, gain=0.08, z=None,
                 alpha=1.0, pulses=(), glow=None, dim=None):
        super().__init__(t_in, t_out, z, sound)
        self.text, self.x, self.y, self.size, self.rgb, self.font = text, x, y, size, rgb, font
        self.align, self.track, self.land, self.ph, self.appear, self.dur = align, track, land, ph, appear, dur
        self.max_w, self.away, self.gain, self.alpha, self.pulses, self.glow, self.dim = \
            max_w, away, gain, alpha, pulses, glow, dim
        if appear in ("wipe", "type") and t_in > 0 and land is None:
            assert not any(ch.isdigit() for ch in text), "figures land whole, never wiped or typed on"

    def sz(self):
        s = self.size
        if self.max_w:
            s = min(s, min(fit(x, self.max_w, self.font, self.track) for x in [self.text] + ([self.ph] if self.ph else [])))
        return s

    def width(self):
        return mw(self.text, self.sz(), self.font, self.track)

    def wbox(self):
        s = self.sz()
        w = max(mw(x, s, self.font, self.track) for x in [self.text] + ([self.ph] if self.ph else []))
        x0 = self.x - (w / 2 if self.align == "center" else w if self.align == "right" else 0)
        return x0, self.y - mcap(self.font, s) * 1.05, x0 + w, self.y + s * 0.22

    def bounds(self, res):
        x0, y0, x1, y1 = self.wbox()
        m = self.size * 0.5 + 150
        return skia.Rect.MakeLTRB(x0 - m, y0 - m, x1 + m, y1 + m)

    def cues(self):
        if self.land is not None and self.land > 0:
            return [("pop", self.land, self.gain + 0.04, {})]
        if self.t_in > 0:
            return [("slide" if self.appear == "wipe" else "click" if self.appear == "type" else "pop", self.t_in,
                     self.gain, {})]
        return []

    def draw(self, c, res, t):
        a = self.fade(t) * self.alpha
        if self.dim:
            a *= 1 - (1 - self.dim[2]) * ramp(t, self.dim[0], 0.35) * (1 - ramp(t, self.dim[1], 0.35))
        if a <= 0.01 or (self.t_in > 0 and t < self.t_in):
            return
        text, is_ph, t_land = self.text, False, None
        if self.land is not None:
            if t < self.land:
                if not self.ph:
                    return
                text, is_ph = self.ph, True
            else:
                t_land = self.land
        s = self.sz()
        cap = mcap(self.font, s)
        w_full = mw(text, s, self.font, self.track)
        x0 = self.x - (w_full / 2 if self.align == "center" else w_full if self.align == "right" else 0)
        y = self.y
        clip = None
        if self.t_in > 0 and t_land is None and not is_ph:
            if self.appear == "type":
                n = int(len(text) * ramp(t, self.t_in, self.dur) + 0.999)
                text = text[:n]
                if not text:
                    return
            elif self.appear == "wipe":
                u = ease_out_cubic(ramp(t, self.t_in, self.dur))
                if u < 1.0:
                    clip = skia.Rect.MakeLTRB(x0 - 60, y - cap * 1.4, x0 - 60 + (w_full + 120) * u, y + s * 0.4)
            else:
                a *= ramp(t, self.t_in, 0.2)
                y += (1 - ease_out_cubic(ramp(t, self.t_in, 0.3))) * s * 0.2
        elif is_ph and self.t_in > 0:
            a *= ramp(t, self.t_in, 0.2)
        sc, flash = 1.0, 0.0
        if t_land is not None and t < t_land + 0.5:
            sc = pop_scale(t, t_land, 0.24, 0.09)
            flash = bump(t, t_land, 0.03, 0.35)
            a *= ramp(t, t_land, 0.04)
        for tp in self.pulses:
            flash = max(flash, 0.8 * bump(t, tp, 0.05, 0.6))
        c.save()
        if clip is not None:
            c.clipRect(clip)
        if sc != 1.0:
            cx_, cy_ = x0 + w_full / 2, y - cap / 2
            c.translate(cx_, cy_); c.scale(sc, sc); c.translate(-cx_, -cy_)
        e = max(3.0, s * 0.022)
        if is_ph:
            dtext(c, res, text, x0 - e, y - e, s, self.font, paint((0, 0, 0), 0.5 * a), self.track)
            dtext(c, res, text, x0, y, s, self.font, paint(GHOSTC, 0.55 * a), self.track)
        else:
            if self.glow:
                gp = paint(self.glow, 0.42 * a, blur=s * 0.10)
                gp.setBlendMode(skia.BlendMode.kScreen)
                dtext(c, res, text, x0, y, s, self.font, gp, self.track)
            dtext(c, res, text, x0 + s * 0.015, y + s * 0.03, s, self.font, paint((0, 0, 0), 0.6 * a, blur=s * 0.03), self.track)
            dtext(c, res, text, x0 - e, y - e, s, self.font, paint((0, 0, 0), 0.85 * a), self.track)     # the cut edge
            dtext(c, res, text, x0, y, s, self.font, paint(self.rgb, 0.97 * a), self.track)
            hp = paint((255, 255, 255), 0.10 * a)
            hp.setBlendMode(skia.BlendMode.kScreen)
            c.save(); c.clipRect(skia.Rect.MakeLTRB(x0 - 200, y - cap * 0.45, x0 + w_full + 200, y + s * 0.4))
            dtext(c, res, text, x0, y, s, self.font, hp, self.track)                                    # lit lower half
            c.restore()
            if flash > 0.01:
                fp = paint((255, 255, 255), 0.6 * flash * a)
                fp.setBlendMode(skia.BlendMode.kScreen)
                dtext(c, res, text, x0, y, s, self.font, fp, self.track)
        c.restore()


class Note(It):
    """Small clean type (sources, notes): Hind, fades in."""
    z = 70

    def __init__(self, text, x, y, size, t_in=-5.0, rgb=MUTE, font="ui", align="center", track=0.02, max_w=None,
                 t_out=None, away=None, z=None):
        super().__init__(t_in, t_out, z, False)
        self.text, self.x, self.y, self.size, self.rgb, self.font = text, x, y, size, rgb, font
        self.align, self.track, self.max_w, self.away = align, track, max_w, away

    def sz(self):
        return min(self.size, fit(self.text, self.max_w, self.font, self.track)) if self.max_w else self.size

    def width(self):
        return mw(self.text, self.sz(), self.font, self.track)

    def bounds(self, res):
        w = self.width()
        x0 = self.x - (w / 2 if self.align == "center" else w if self.align == "right" else 0)
        return skia.Rect.MakeLTRB(x0 - 300, self.y - self.size * 1.5, x0 + w + 300, self.y + self.size)

    def draw(self, c, res, t):
        a = self.fade(t) * (ramp(t, self.t_in, 0.25) if self.t_in > 0 else 1.0)
        if a <= 0.01 or (self.t_in > 0 and t < self.t_in):
            return
        s = self.sz()
        dtext(c, res, self.text, self.x, self.y, s, self.font, paint((0, 0, 0), 0.7 * a, blur=s * 0.12), self.track,
              self.align)
        dtext(c, res, self.text, self.x, self.y, s, self.font, paint(self.rgb, a), self.track, self.align)


class Sticker(It):
    """A kirana price sticker: cream paper, a chilli border, dark Hind Bold. (x, y) = anchor (align) and TOP. It
    slaps on at t_in (a small rotate-in); text with figures shows once it has landed."""
    z = 72

    def __init__(self, text, x, y, size, t_in=-5.0, align="center", rot=0.0, rgb=STICK, ink=INK, edge=CHILLI,
                 font="uib", t_out=None, away=None, sound=True, z=None, max_w=None):
        super().__init__(t_in, t_out, z, sound)
        self.text, self.x, self.y, self.size, self.align, self.rot = text, x, y, size, align, rot
        self.rgb, self.ink, self.edge, self.font, self.away, self.max_w = rgb, ink, edge, font, away, max_w

    def sz(self):
        if self.max_w:
            return min(self.size, fit(self.text, self.max_w - 1.2 * self.size, self.font, 0.02))
        return self.size

    def rect(self):
        s = self.sz()
        w = mw(self.text, s, self.font, 0.02) + 1.2 * s
        h = s * 1.75
        x0 = self.x - (w / 2 if self.align == "center" else w if self.align == "right" else 0)
        return x0, self.y, x0 + w, self.y + h

    def bounds(self, res):
        x0, y0, x1, y1 = self.rect()
        return skia.Rect.MakeLTRB(x0 - 300, y0 - 300, x1 + 300, y1 + 300)

    def cues(self):
        return [("click", self.t_in, 0.07, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or (self.t_in > 0 and t < self.t_in):
            return
        x0, y0, x1, y1 = self.rect()
        u = ease_out_back(ramp(t, self.t_in, 0.2), 1.6) if self.t_in > 0 else 1.0
        a *= min(1.0, ramp(t, self.t_in, 0.08) if self.t_in > 0 else 1.0)
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        s = self.sz()
        c.save()
        c.translate(cx, cy); c.rotate(self.rot + (1 - u) * 6); sc = 0.85 + 0.15 * u; c.scale(sc, sc); c.translate(-cx, -cy)
        rr = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y1), s * 0.16, s * 0.16)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0 + 10, y0 + 16, x1 + 10, y1 + 16), s * 0.16, s * 0.16),
                    paint((0, 0, 0), 0.55 * a, blur=14))
        c.drawRRect(rr, paint(self.rgb, a))
        inner = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0 + s * 0.14, y0 + s * 0.14, x1 - s * 0.14, y1 - s * 0.14),
                                      s * 0.10, s * 0.10)
        c.drawRRect(inner, paint(self.edge, 0.9 * a, stroke=s * 0.06))
        has_digit = any(ch.isdigit() for ch in self.text)
        ta = a * (ramp(t, self.t_in + 0.16, 0.06) if (has_digit and self.t_in > 0) else 1.0)
        if ta > 0.01:
            dtext(c, res, self.text, cx, cy + mcap(self.font, s) / 2, s, self.font, paint(self.ink, 0.94 * ta), 0.02,
                  "center")
        c.restore()


class Stroke(It):
    """A hand-drawn stroke (turmeric or chilli paste on the stone) that draws on along a path: rings, ticks,
    arrows, the not-equal bars, the year-on trail (dash)."""
    z = 74

    def __init__(self, path, t_in, dur=0.35, w=40.0, rgb=CHILLI, head=None, dash=None, t_out=None, away=None,
                 sound="marker", gain=0.07):
        super().__init__(t_in, t_out, None, bool(sound))
        self.path, self.dur, self.w, self.rgb, self.head, self.dash, self.away = path, dur, w, rgb, head, dash, away
        self.snd, self.gain = sound, gain
        b = path.computeTightBounds()
        self.box = b.makeOutset(400, 400)

    def bounds(self, res):
        return self.box

    def cues(self):
        return [(self.snd, self.t_in, self.gain, {})] if (self.snd and self.t_in > 0) else []

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or (self.t_in > 0 and t < self.t_in):
            return
        u = ease_in_out(ramp(t, self.t_in, self.dur)) if self.t_in > 0 else 1.0
        if u <= 0.002:
            return
        q = partial_path(self.path, u)
        sp = paint((0, 0, 0), 0.55 * a, stroke=self.w * 1.1, blur=10)
        p = paint(self.rgb, 0.95 * a, stroke=self.w)
        if self.dash:
            for pp in (sp, p):
                pp.setPathEffect(skia.DashPathEffect.Make(list(self.dash), 0))
        sh = skia.Path(q); sh.offset(8, 12)
        c.drawPath(sh, sp)
        c.drawPath(q, p)
        c.drawPath(q, paint((255, 255, 255), 0.18 * a, stroke=self.w * 0.3))
        if self.head and u > 0.97:
            pm = skia.PathMeasure(self.path, False)
            L_ = pm.getLength()
            pos, tan = pm.getPosTan(L_)
            ang = math.degrees(math.atan2(tan.y(), tan.x()))
            k = ramp(u, 0.97, 0.03)
            hl = self.head
            c.save(); c.translate(pos.x(), pos.y()); c.rotate(ang)
            hp = skia.Path()
            hp.moveTo(-hl * k, -hl * 0.62 * k); hp.lineTo(0, 0); hp.lineTo(-hl * k, hl * 0.62 * k)
            c.drawPath(hp, paint((0, 0, 0), 0.5 * a, stroke=self.w * 1.1, blur=10))
            c.drawPath(hp, paint(self.rgb, 0.95 * a, stroke=self.w))
            c.restore()


def ring_path(cx, cy, rx, ry, rot=-4.0, turn=1.12):
    p = skia.Path()
    n = 64
    for k in range(n + 1):
        th = -math.pi * 0.62 + 2 * math.pi * turn * k / n
        wob = 1.0 + 0.035 * math.sin(k * 0.7 + 1.0)
        x = rx * wob * math.cos(th); y = ry * wob * math.sin(th)
        cr, sr = math.cos(math.radians(rot)), math.sin(math.radians(rot))
        X, Y = cx + x * cr - y * sr, cy + x * sr + y * cr
        (p.moveTo if k == 0 else p.lineTo)(X, Y)
    return p


def tick_path(x, y, s):
    p = skia.Path()
    p.moveTo(x - 0.45 * s, y - 0.05 * s); p.lineTo(x - 0.12 * s, y + 0.3 * s); p.lineTo(x + 0.55 * s, y - 0.5 * s)
    return p


def line_path(pts, bend=0.0):
    p = skia.Path()
    p.moveTo(*pts[0])
    if len(pts) == 2 and bend:
        (x0, y0), (x1, y1) = pts
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        nx, ny = -(y1 - y0), (x1 - x0)
        p.quadTo(mx + nx * bend, my + ny * bend, x1, y1)
    else:
        for q in pts[1:]:
            p.lineTo(*q)
    return p


# ------------------------------------------------------------------ frame furniture
class Band(Item):
    """Bottom: from y down, the plain granite, darkened (captions and fixed lines). Top: a dark fade (player icons)."""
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
        c.drawRect(r, paint(BG, 1.0))
        if not self.top:
            c.save(); c.clipRect(r); c.setMatrix(m)
            granite_base(c, res, res.view)
            c.restore()
            c.drawRect(r, lin(0, y0, 0, Hh, [(0, 0, 0, 120), (0, 0, 0, 160), (0, 0, 0, 195)], [0.0, 0.3, 1.0]))
        else:
            c.drawRect(r, paint((0, 0, 0), 0.6))
        mk = lin(0, y0, 0, y1, [(0, 0, 0, 0), (0, 0, 0, 255)])
        mk.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(skia.Rect.MakeLTRB(0, min(y0, y1), W, max(y0, y1)), mk)
        c.restore()
        c.restore()


class Disclaimer(Item):
    """The fixed lines just under the scene, all film long."""
    z = 97

    def __init__(self, lines, frac_y=0.684, size_frac=0.0158, gap=0.024):
        super().__init__(-5.0, None, None, False)
        self.lines, self.fy, self.fs, self.gap = lines, frac_y, size_frac, gap

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, Hh = size.width(), size.height()
        c.save(); c.resetMatrix()
        fs = min([Hh * self.fs] + [fit(s, 0.78 * W, "ui", 0.0) for s in self.lines])
        for i, s in enumerate(self.lines):
            x, y = 0.465 * W, Hh * (self.fy + i * self.gap)
            dtext(c, res, s, x, y, fs, "ui", paint((0, 0, 0), 0.85, blur=fs * 0.25), 0.0, "center")
            dtext(c, res, s, x, y, fs, "ui", paint((236, 232, 226), 0.92), 0.0, "center")
        c.restore()


# ------------------------------------------------------------------ the film
def build_film(doc):
    global LOOP
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    LOOP = math.floor(dur * 30) / 30
    BOARD.make()
    look = dict(board="charcoal.png", bg=BG, grade=(1.03, 1.0, 0.96), grain=0.022, glow=0.24, vignette=0.62,
                curve=0.14, dim=DIM)
    film = Film(dur, fps=30, look=look)
    kit.use_look("night")
    film.fade_in, film.fade_out = 0.0, 0.0                       # the last frame IS the first frame
    film.room_tone = []
    add = film.add
    film._frames = []

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.16, zmax=1.6, radius=None, va="center"):
        zw, zh = (RIGHT_F - LEFT_F) * FW / (x1 - x0), (BOT_F - TOP_F) * FH / (y1 - y0)
        z = min(zmax, zw, zh) * k
        film._frames.append((round(t, 2), round(zw, 3), round(zh, 3)))
        cx = (x0 + x1) / 2 + (0.5 - (LEFT_F + RIGHT_F) / 2) * FW / z
        cy = (y0 + y1) / 2 + (0.5 - (TOP_F + BOT_F) / 2) * FH / z
        if va == "bottom":
            cy = y1 + (0.5 - BOT_F) * FH / z
        elif va == "top":
            cy = y0 + (0.5 - TOP_F) * FH / z
        film.cam(t, cx, cy, z, rot)
        lx, ly = light or ((x0 + x1) / 2, (y0 + y1) / 2)
        film.focus(t, lx, ly, radius or 0.7 * FH / z, strength)
        return z

    hold0 = math.ceil((dur - 0.6) * 30) / 30

    # ------------------------------------------------------------ word times
    t1_six, t1_fixed = W(1, "six"), W(1, "fixed")
    t2_tax, t2_inf, t2_minus = W(2, "tax"), W(2, "inflation"), W(2, "minus")
    t3_state, t3_pays, t3_six, t3_dep = W(3, "State"), W(3, "pays"), W(3, "six"), W(3, "deposit")
    t4_year, t4_one, t4_rup, t4_six = W(4, "year"), W(4, "one"), W(4, "rupees"), W(4, "six")
    t5_thirty, t5_slab, t5_tax, t5_one = W(5, "thirty"), W(5, "slab"), W(5, "tax"), W(5, "one")
    t6_keep, t6_four, t6_just, t6_four2 = W(6, "keep"), W(6, "four"), W(6, "Just"), W(6, "four", 1)
    t7_ret, t7_inf, t7_num, t7_nov = W(7, "retail"), W(7, "inflation"), W(7, F.SAY_CPI.split()[0]), W(7, "November")
    t8_pace, t8_real, t8_minus = W(8, "pace"), W(8, "real"), W(8, "minus")
    t9_tax, t9_gain, t9_num = W(9, "tax"), W(9, "gain"), W(9, F.SAY_TAXFREE.split()[0])
    t10_judge, t10_tax, t10_inf = W(10, "judge"), W(10, "tax"), W(10, "inflation")
    t11_safe, t11_isnt, t11_grow = W(11, "Safe"), W(11, "isn't"), W(11, "growing")
    t12_bec, t12_paper = W(12, "Because"), W(12, "paper")
    assert F.SAY_REAL.startswith("minus")

    # ============================================================ the world
    sheens = [(-900.0, -1700.0, 4200.0, 520.0, -28.0, 0.075), (600.0, 8200.0, 4600.0, 560.0, -28.0, 0.06),
              (5600.0, 8200.0, 4600.0, 560.0, -28.0, 0.06), (5400.0, 2300.0, 4200.0, 520.0, -28.0, 0.065),
              (400.0, 3100.0, 3800.0, 480.0, -28.0, 0.06)]
    board = Granite(sheens)
    film.items[film.items.index(film.board)] = board
    film.board = board

    # ============================================================ HOOK (frame 0; lines 1-2; the loop)
    QW = 3150.0
    q_size = min(560.0, fit(F.Q_TXT[0], QW, "cut", 0.02), fit(F.Q_TXT[1], QW, "cut", 0.02))
    QY = -2250.0
    add(Etch(F.Q_TXT[0], 0.0, QY, q_size, max_w=QW))
    add(Etch(F.Q_TXT[1], 0.0, QY + q_size * 0.98, q_size, max_w=QW))
    HX = 900.0
    NW = 1240.0
    n_size = min(fit(F.HOOK_PAPER, NW, "cut", 0.01), fit(F.HOOK_REAL, NW, "cut", 0.01), 900.0)
    NY = -40.0
    add(Etch(F.HOOK_PAPER, -HX, NY, n_size, track=0.01, pulses=(t1_six - 0.02, t12_paper - 0.02)))
    real_hook = add(Etch(F.HOOK_REAL, HX, NY, n_size, track=0.01, rgb=CHILLI, glow=CHILLI, pulses=(t2_minus - 0.02,)))
    lab_s = 190.0
    add(Etch(F.HOOK_PAPER_LAB, -HX, NY + 330.0, lab_s, font="cutm", max_w=1400, track=0.05))
    add(Etch("AFTER TAX +", HX, NY + 330.0, lab_s, font="cutm", max_w=1400, track=0.05, rgb=(250, 196, 186)))
    add(Etch("INFLATION", HX, NY + 330.0 + lab_s * 1.0, lab_s, font="cutm", max_w=1400, track=0.05, rgb=(250, 196, 186)))
    assert F.HOOK_REAL_LAB == "AFTER TAX + INFLATION"
    cap_n = mcap("cut", n_size)
    ax0 = -HX + mw(F.HOOK_PAPER, n_size, "cut", 0.01) / 2 + 90.0
    ax1 = HX - real_hook.width() / 2 - 110.0
    add(Stroke(line_path([(ax0, NY - cap_n * 0.5), (ax1, NY - cap_n * 0.5)]), -5.0, w=34.0, rgb=CHILLI,
               head=110.0, sound=None))
    note_y = NY + 330.0 + lab_s * 1.0 + 330.0
    add(Note(F.HOOK_NOTE, 0.0, note_y, 118.0, max_w=3150))
    bA = (-1720.0, QY - mcap("cut", q_size) - 90.0, 1720.0, note_y + 90.0)

    # ============================================================ RATE (line 3)
    RY = 2950.0
    add(Etch(F.RATE_BANK, 0.0, RY, 640.0, t_in=t3_state - 0.08, appear="rise", gain=0.07))
    add(Note(F.RATE_SUB, 0.0, RY + 230.0, 150.0, t_in=t3_pays, rgb=(214, 208, 198), font="uis", max_w=3100))
    rate = add(Etch(F.RATE_TXT, 0.0, RY + 1500.0, 1050.0, rgb=HALDI, glow=HALDI, land=t3_six - 0.03, ph=F.RATE_PH,
                    t_in=t3_state, max_w=3000, gain=0.1, track=0.01))
    add(Note(F.RATE_SRC, 0.0, RY + 1500.0 + 260.0, 128.0, t_in=t3_six + 0.15, max_w=3100))
    bR = (-1720.0, RY - mcap("cut", 640.0) - 100.0, 1720.0, RY + 1500.0 + 340.0)

    # ============================================================ TODAY: 100 + 6.5 bowls (lines 4-6)
    P_ = 270.0
    gx0 = -5 * P_
    GH_Y = 6150.0
    g_head = add(Etch(F.GRID_HEAD, 0.0, GH_Y, 600.0, land=t4_one - 0.03, ph=F.GRID_PH, t_in=L(4) - 0.15, max_w=3000,
                      gain=0.1, track=0.01))
    add(Note(F.GRID_HEAD_LAB, 0.0, GH_Y + 215.0, 160.0, t_in=t4_year, font="uis", rgb=(214, 208, 198), max_w=3000))
    add(Sticker(F.GRID_KEY, 0.0, GH_Y + 300.0, 120.0, t_in=t4_rup, rot=-1.2, max_w=3000))
    gy0 = GH_Y + 700.0
    t_sw = t4_one - 0.05
    tax_t0 = t5_tax - 0.05
    g1 = add(Bowls(gx0, gy0, P_, 107, [(-5.0, F.BOWLS0 + F.BOWLS_INT), (tax_t0, F.BOWLS0 + F.BOWLS_INT),
                                       (tax_t0 + 0.6, F.BOWLS0 + F.BOWLS_KEEP)],
                   t_sweep=t_sw, sweep_dur=max(0.6, t4_rup - t_sw + 0.25), t_extra=t4_six - 0.05,
                   t_bowls=L(4) - 0.3, bowls_dur=0.55,
                   marks=[(F.BOWLS0 + F.BOWLS_KEEP, F.BOWLS0 + F.BOWLS_INT, CHILLI, tax_t0 + 0.05, 0.42, "tax")]))
    assert g1.n == 100 + math.ceil(F.BOWLS_INT)
    gbot = g1.bottom()
    # the tally, a hisaab under the bowls
    TX0, TX1 = gx0, gx0 + 10 * P_
    T1 = gbot + 560.0
    add(Etch(F.INT_TXT, TX0, T1, 400.0, rgb=HALDI, glow=HALDI, land=t4_six - 0.03, ph=F.INT_PH, t_in=t4_rup,
             align="left", gain=0.1, track=0.01))
    add(Etch(F.INT_LAB, TX1, T1 - 170.0, 175.0, font="cutm", t_in=t4_six + 0.1, appear="rise", align="right", track=0.05,
             max_w=1250))
    add(Note(F.INT_NOTE, TX1, T1 + 5.0, 112.0, t_in=t4_six + 0.25, align="right", max_w=1250))
    T2 = T1 + 560.0
    add(Etch(F.TAX_TXT, TX0, T2, 400.0, rgb=CHILLI, glow=CHILLI, land=t5_one - 0.03, ph=F.TAX_PH, t_in=t5_thirty,
             align="left", gain=0.1, track=0.01))
    add(Etch(F.TAX_LAB, TX1, T2 - 170.0, 175.0, font="cutm", t_in=t5_slab, appear="rise", align="right", track=0.05,
             rgb=(250, 196, 186), max_w=1250))
    add(Note(F.TAX_NOTE, TX1, T2 + 5.0, 112.0, t_in=t5_slab + 0.2, align="right", max_w=1250))
    for fig in (F.INT_TXT, F.TAX_TXT):
        assert TX0 + mw(fig, 400.0, "cut", 0.01) + 80.0 < TX1 - 1250.0, fig     # figures left, labels right: no overlap
    RULE_Y = T2 + 170.0
    add(Stroke(line_path([(TX0, RULE_Y), (TX1, RULE_Y)]), t6_keep - 0.3, dur=0.3, w=14.0, rgb=(190, 184, 174),
               sound="pencil", gain=0.05))
    T3 = RULE_Y + 560.0
    add(Etch(F.KEEP_LAB, TX0, RULE_Y + 190.0, 150.0, font="cutm", t_in=t6_keep - 0.05, appear="rise", align="left",
             track=0.06))
    add(Etch(F.KEEP_TXT, TX0, T3, 440.0, rgb=HALDI, glow=HALDI, land=t6_four - 0.03, ph=F.KEEP_PH, t_in=t6_keep,
             align="left", gain=0.1, track=0.01))
    add(Etch(F.KEEP_PCT_TXT, TX1, T3, 440.0, rgb=HALDI, glow=HALDI, land=t6_four2 - 0.03, ph=F.KEEP_PCT_PH,
             t_in=t6_four + 0.2, align="right", gain=0.12, track=0.01))
    bG4 = (-1720.0, GH_Y - mcap("cut", 600.0) - 90.0, 1720.0, gbot + 60.0)
    bG4b = (-1720.0, gy0 + 2.0 * P_, 1720.0, T1 + 120.0)
    bG5 = (-1720.0, gy0 + 4.5 * P_, 1720.0, T2 + 140.0)
    bG6 = (-1720.0, gy0 + 6.0 * P_, 1720.0, T3 + 110.0)

    # ============================================================ A YEAR ON (lines 7-9)
    BX = 5000.0
    hx0 = BX - 5 * P_
    YR_Y = 5420.0
    add(Sticker("A YEAR ON", BX, YR_Y, 150.0, t_in=L(7) - 0.45, rot=1.0))
    PR_Y = YR_Y + 890.0
    add(Etch(F.CPI_TXT, BX, PR_Y, 560.0, rgb=CHILLI, glow=CHILLI, land=t7_num - 0.03, ph=F.CPI_PH, t_in=t7_ret - 0.1,
             max_w=3100, gain=0.12, track=0.01))
    add(Etch(F.CPI_LAB, BX, PR_Y + 220.0, 165.0, font="cutm", t_in=t7_inf, appear="rise", max_w=3100, track=0.05))
    add(Note(F.CPI_SRC, BX, PR_Y + 370.0, 112.0, t_in=t7_num + 0.2, max_w=3100))
    add(Note(F.PRICE_TXT, BX, PR_Y + 520.0, 132.0, t_in=t7_nov, font="uis", rgb=(244, 200, 188), max_w=3100))
    hy0 = PR_Y + 720.0
    t_e0 = t7_nov + 0.1
    t_e1 = t_e0 + 1.35
    g2 = add(Bowls(hx0, hy0, P_, 107, [(-5.0, F.BOWLS0 + F.BOWLS_KEEP), (t_e0, F.BOWLS0 + F.BOWLS_KEEP),
                                       (t_e1, F.BOWLS_REAL)],
                   t_sweep=-5.0, sweep_dur=0.0, t_extra=-5.0,
                   marks=[(F.BOWLS0 + F.BOWLS_KEEP, F.BOWLS0 + F.BOWLS_INT, CHILLI, -5.0, 0.30, "tax"),
                          (F.BOWLS_REAL, F.BOWLS_TAXFREE, HALDI, t9_tax, 0.55, "ghost")]))
    film.cue("slide", t_e0, 0.06)
    film.cue("riser", t_e0 - 0.1, 0.035, dur=1.4)
    hbot = g2.bottom()
    # the gap: a chilli ring round the empty bowls inside the first hundred (for CPI 6.17%: bowls 99 and 100)
    i_gap = int(math.floor(F.BOWLS_REAL))
    assert 90 <= i_gap <= 99, "the empty bowls must sit in the last row of the first hundred (update_cpi.md)"
    ca, cb = g2.center(i_gap), g2.center(99)
    gcx, gcy = (ca[0] + cb[0]) / 2, ca[1]
    n_gap = 100 - i_gap
    add(Stroke(ring_path(gcx, gcy, P_ * (n_gap / 2 + 0.28), P_ * 0.78), t8_real - 0.1, dur=0.45, w=30.0, rgb=CHILLI,
               gain=0.08))
    R1 = hbot + 330.0
    add(Etch(F.REAL_LAB, BX, R1, 210.0, font="cutm", t_in=t8_real - 0.05, appear="rise", track=0.06, rgb=(250, 196, 186)))
    R2 = R1 + 900.0
    add(Etch(F.REAL_TXT, BX, R2, 900.0, rgb=CHILLI, glow=CHILLI, land=t8_minus - 0.03, ph=F.REAL_PH, t_in=t8_pace,
             max_w=3000, gain=0.16, track=0.01))
    add(Note(F.REAL_SUB, BX, R2 + 220.0, 140.0, t_in=t8_minus + 0.25, font="uis", rgb=(232, 226, 214), max_w=3100))
    add(Note(F.REAL_F, BX, R2 + 380.0, 116.0, t_in=t8_minus + 0.45, max_w=3100))
    Z1 = R2 + 620.0
    zx = BX - 1350.0
    add(Etch(F.TAXFREE_LAB, BX + 1350.0, Z1 + 200.0, 175.0, font="cutm", t_in=t9_tax - 0.05, appear="rise",
             align="right", track=0.05))
    add(Etch(F.TAXFREE_TXT, zx, Z1 + 480.0, 520.0, rgb=HALDI, glow=HALDI, land=t9_num - 0.03, ph=F.TAXFREE_PH,
             t_in=t9_tax, align="left", gain=0.12, track=0.01))
    add(Note(F.TAXFREE_F, BX, Z1 + 720.0, 116.0, t_in=t9_num + 0.2, max_w=3100))
    bY7 = (BX - 1720.0, YR_Y - 200.0, BX + 1720.0, hbot + 40.0)
    bY8 = (BX - 1720.0, hy0 + 4.0 * P_, BX + 1720.0, R2 + 430.0)
    bY9 = (BX - 1720.0, hy0 + 6.5 * P_, BX + 1720.0, Z1 + 780.0)

    # the trail: today's tally -> a year on (turmeric dashes, drawn as the camera whips)
    add(Stroke(line_path([(TX1 + 200.0, T3 - 300.0), (hx0 - 260.0, hy0 + 1.5 * P_)], bend=-0.18), E(6) - 0.15,
               dur=0.55, w=30.0, rgb=HALDI, head=120.0, dash=(90.0, 70.0), sound="slide", gain=0.06))

    # ============================================================ LESSON (lines 10-11)
    LX = BX
    LH_Y = 1450.0
    add(Etch(F.LESSON_HEAD, LX, LH_Y, 430.0, t_in=t10_judge - 0.1, max_w=3100))
    la = add(Etch(F.LESSON_A, LX + 160.0, LH_Y + 650.0, 360.0, t_in=t10_judge + 0.15, appear="rise", max_w=2700))
    lb = add(Etch(F.LESSON_B, LX + 160.0, LH_Y + 1150.0, 360.0, t_in=t10_judge + 0.3, appear="rise", max_w=2700))
    for item, tt in ((la, t10_tax), (lb, t10_inf)):
        x0 = item.x - item.width() / 2 - 300.0
        add(Stroke(tick_path(x0, item.y - mcap("cut", item.sz()) * 0.5, 300.0), tt - 0.02, dur=0.25, w=44.0,
                   rgb=HALDI, gain=0.08))
    SY = LH_Y + 2200.0
    s_size = min(720.0, 3100.0 / ((mw(F.SAFE_A, 1000, "cut", 0.03) + mw(F.SAFE_B, 1000, "cut", 0.03)) / 1000 + 1.0))
    wa = mw(F.SAFE_A, s_size, "cut", 0.03)
    wb = mw(F.SAFE_B, s_size, "cut", 0.03)
    gapw = s_size * 1.0
    xs = LX - (wa + gapw + wb) / 2
    add(Etch(F.SAFE_A, xs, SY, s_size, t_in=t11_safe - 0.05, appear="rise", align="left", track=0.03, rgb=STEEL))
    add(Etch(F.SAFE_B, xs + wa + gapw, SY, s_size, t_in=t11_grow - 0.05, appear="rise", align="left", track=0.03,
             rgb=HALDI, glow=HALDI))
    nx0, nx1 = xs + wa + gapw * 0.18, xs + wa + gapw * 0.82
    ncy = SY - mcap("cut", s_size) * 0.5
    eq = s_size * 0.14
    add(Stroke(line_path([(nx0, ncy - eq), (nx1, ncy - eq)]), t11_isnt - 0.05, dur=0.12, w=40.0, rgb=CHILLI, gain=0.06))
    add(Stroke(line_path([(nx0, ncy + eq), (nx1, ncy + eq)]), t11_isnt + 0.05, dur=0.12, w=40.0, rgb=CHILLI, sound=None))
    nmid = (nx0 + nx1) / 2
    add(Stroke(line_path([(nmid - gapw * 0.16, ncy + s_size * 0.33), (nmid + gapw * 0.16, ncy - s_size * 0.33)]),
               t11_isnt + 0.16, dur=0.14, w=40.0, rgb=CHILLI, sound="snip"))
    bL = (LX - 1720.0, LH_Y - mcap("cut", 430.0) - 90.0, LX + 1720.0, SY + 140.0)

    # ============================================================ set dressing
    things = [("thali", -2650.0, -3300.0, 2300.0, 0.0), ("tumbler", -1550.0, 2500.0, 620.0, 0.0),
              ("tumbler", 7050.0, 1200.0, 640.0, 0.0), ("thali", 7900.0, 4600.0, 2200.0, 0.0),
              ("tumbler", 2500.0, 13200.0, 640.0, 0.0), ("tumbler", -2700.0, 9000.0, 640.0, 0.0)]
    grains = []
    rngp = np.random.default_rng(7)
    for (cx_, cy_, n_, sp_) in ((-2300.0, -900.0, 26, 500.0), (2350.0, 3600.0, 14, 380.0), (2600.0, 8200.0, 22, 420.0),
                                (-2200.0, 7200.0, 16, 380.0), (7300.0, 9800.0, 20, 420.0), (7200.0, -400.0, 14, 380.0)):
        for k in range(n_):
            grains.append((cx_ + rngp.normal(0, sp_), cy_ + rngp.normal(0, sp_ * 0.8), rngp.uniform(0, 180),
                           rngp.uniform(0.9, 1.15)))
    add(Props(things, grains))

    # ============================================================ lights
    def win(a, b, lo=0.5):
        return [(-5.0, lo), (a - 0.4, lo), (a, 1.0), (b, 1.0), (b + 0.5, lo)]
    add(Lights([
        (0.0, -1100.0, 4200.0, WARM, 0.12, 1.15, [(-5.0, 1.0)]),
        (0.0, 3400.0, 3000.0, WARM, 0.11, 1.0, win(L(3), E(3) + 0.3)),
        (0.0, 8900.0, 4300.0, WARM, 0.11, 1.25, win(L(4), E(6) + 0.2)),
        (BX, 8800.0, 4300.0, WARM, 0.11, 1.3, win(L(7), E(9) + 0.3)),
        (BX, 2500.0, 3600.0, WARM, 0.11, 1.05, win(L(10), hold0 - 1.0)),
        (-HX, -250.0, 1500.0, (255, 255, 255), 0.05, 1.0, [(-5.0, 1.0)]),
        (HX, -250.0, 1700.0, CHILLI, 0.08, 1.0, [(-5.0, 1.0)]),
    ]))

    # ============================================================ camera
    z0 = frame(0.0, *bA, rot=-0.1)
    sh = lambda b, dx: (b[0] + dx, b[1], b[2] + dx, b[3])
    frame(t1_six + 0.25, *sh(bA, -80.0), rot=-0.22, k=1.03, light=(-HX, NY - 300))
    frame(t2_minus + 0.2, *sh(bA, 80.0), rot=0.1, k=1.04, light=(HX, NY - 300))
    frame(E(2) + 0.05, *sh(bA, 60.0), rot=0.12, k=1.05, light=(HX, NY - 200))
    # RATE
    frame(t3_state + 0.3, *bR, rot=0.05, light=(0, RY + 600))
    frame(t3_six + 0.2, *bR, rot=0.04, k=1.02, light=(0, RY + 1100))
    frame(E(3) + 0.1, *bR, rot=0.035, k=1.03, light=(0, RY + 1100))
    # TODAY
    frame(L(4) + 0.3, *bG4, rot=-0.06, light=(0, gy0 + 1300))
    frame(t4_rup + 0.2, *bG4, rot=-0.05, k=1.01, light=(0, gy0 + 1500))
    frame(t4_six + 0.25, *bG4b, rot=-0.04, light=(0, gbot - 200))
    frame(E(4) + 0.1, *bG4b, rot=-0.035, k=1.01, light=(0, gbot))
    frame(t5_tax + 0.15, *bG5, rot=0.03, light=(0, gbot + 300))
    frame(E(5) + 0.1, *bG5, rot=0.028, k=1.012, light=(0, gbot + 500))
    frame(t6_four + 0.2, *bG6, rot=0.03, light=(0, T2))
    frame(E(6) + 0.0, *bG6, rot=0.03, k=1.015, light=(0, T3 - 300))
    # A YEAR ON
    frame(L(7) + 0.35, *bY7, rot=-0.05, light=(BX, PR_Y + 600))
    frame(t7_num + 0.2, *bY7, rot=-0.045, k=1.01, light=(BX, PR_Y + 900))
    frame(t_e1, *bY7, rot=-0.04, k=1.02, light=(BX, hy0 + 2000))
    frame(t8_real + 0.25, *bY8, rot=0.04, light=(BX, hbot - 300))
    frame(t8_minus + 0.25, *bY8, rot=0.035, k=1.01, light=(BX, R2 - 300))
    frame(E(8) + 0.1, *bY8, rot=0.03, k=1.02, light=(BX, R2 - 200))
    frame(t9_tax + 0.3, *bY9, rot=-0.03, light=(BX, hbot))
    frame(t9_num + 0.25, *bY9, rot=-0.028, k=1.01, light=(BX, Z1))
    frame(E(9) + 0.1, *bY9, rot=-0.026, k=1.02, light=(BX, Z1))
    # LESSON
    frame(L(10) + 0.25, *bL, rot=0.05, light=(LX, LH_Y + 800))
    frame(t10_inf + 0.2, *bL, rot=0.045, k=1.01, light=(LX, LH_Y + 1100))
    frame(t11_isnt + 0.2, *bL, rot=0.04, k=1.02, light=(LX, SY - 500))
    frame(E(11) + 0.05, *bL, rot=0.038, k=1.025, light=(LX, SY - 400))
    t_A = hold0 - 0.06
    frame(t_A, *bA, rot=-0.1)

    def wob(t):
        hx = 7 * math.sin(t * 0.83 + 1.3) + 4 * math.sin(t * 1.71 + 0.2) + 2.5 * math.sin(t * 3.3)
        hy = 6 * math.sin(t * 0.67 + 2.1) + 3.5 * math.sin(t * 1.93 + 1.1) + 2 * math.sin(t * 2.9 + 0.5)
        hr = 0.12 * math.sin(t * 0.51 + 0.4) + 0.05 * math.sin(t * 1.37)
        return hx, hy, hr
    k0 = [k for k in film.cam_keys if k[0] == 0.0][0]
    w0 = wob(0.0)
    n0 = int(math.ceil((dur - 0.6) * 30))
    hold = [n / 30 for n in range(n0, int(math.floor(dur * 30)) + 1)] + [dur]
    assert E(11) + 0.4 < t_A < hold[0] - 0.05, ("no room for the loop", E(11), t_A, hold[0])
    for th_ in hold:
        w1 = wob(th_)
        film.cam_keys.append((th_, k0[1] + (w0[0] - w1[0]) / k0[3], k0[2] + (w0[1] - w1[1]) / k0[3], k0[3],
                              k0[4] + w0[2] - w1[2]))
    f0 = [x for x in film.focus_keys if x[0] == 0.0][0]
    film.focus(dur - 0.6, *f0[1:])
    film.focus(dur, *f0[1:])
    film._cam = None
    for th_ in hold:
        c0_, c1_ = film.camera(0.0), film.camera(th_)
        assert max(abs(a - b) for a, b in zip(c0_, c1_)) < 1e-3, (th_, c0_, c1_)

    add(Band(0.655, False))
    add(Band(0.061, True, soft=0.014))
    add(Disclaimer([F.SOURCES_TXT, F.DISCLAIMER_TXT]))

    # ============================================================ sound
    film.cue("impact", t3_six - 0.02, 0.06)
    film.cue("impact", t4_one - 0.02, 0.06)
    film.cue("impact", t4_six - 0.02, 0.05)
    film.cue("impact", t5_one - 0.02, 0.06)
    film.cue("impact", t6_four2 - 0.02, 0.06)
    film.cue("impact", t7_num - 0.02, 0.07)
    film.cue("boom", t8_minus - 0.02, 0.2)
    film.cue("impact", t9_num - 0.02, 0.06)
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
        if x["type"] in ("slide", "tick", "pencil", "ticks", "marker", "click"):
            g = min(g, 0.1)
        if x["type"] not in ("whoosh", "boom", "riser") and any(-0.15 <= x["t"] - s0 <= 0.3 for s0 in starts if s0 > 0.5):
            g = min(g, 0.05)
        if x["type"] in ("slide", "tick", "pencil", "click", "shimmer", "ticks", "marker", "pop", "drop", "snip") and \
                any(a_ - 0.05 <= x["t"] <= b_ for a_, b_ in spans):
            g = min(g, 0.04)
        film.sfx.append(dict(x, gain=round(g, 3)))
    film._z0 = z0
    film._hits = dict(t0=0.0, l1=E(1) - 0.05, l2=E(2), l3=E(3) + 0.05, l4=E(4) + 0.05, l5=E(5) + 0.05, l6=E(6) - 0.1,
                      l7=t_e1 + 0.1, l8=E(8) + 0.05, l9=E(9) + 0.05, l10=E(10) + 0.05, l11=E(11) + 0.05,
                      l12=t12_paper, end=dur - 0.2)
    film._timing_report = T.report()
    return film
