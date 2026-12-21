"""116 HOW MUCH TAX DO YOU PAY ON A SIDE HUSTLE? (US).  Vertical Short (1080x1920) on this film's own board, THE
BAKER'S BENCH AT NIGHT (make_board.py): a home baker's maple butcher-block bench seen from above under one warm pendant
lamp, flour dusted over it. The side profit is a PIE: a cherry lattice pie in its tin. The slices that belong to
others are cut out of it TO SCALE (facts.py FR_*: SE tax 50.9 deg, income tax 32.1 deg, together 83.0 deg; a quarter
90 deg; the 22% bracket 109.8 deg).

  COCOA          lettering dusted through a stencil (Bricolage Grotesque condensed; big single numbers in Fraunces
                 Black soft): cocoa brown for words, raspberry for tax figures; it settles speck by speck
  KRAFT TAGS     on red-and-white baker's twine: labels, sources, notes
  RECIPE CARD    an index card (Courier Prime) for the method: $10,000 x 92.35% = $9,235
  PASTRY STRIP   raw pastry rolled to scale (15.3 units), cut by a fluted pastry wheel at 12.4 (Social Security) and
                 2.9 (Medicare)
  PIES           the hook pie (a piped icing outline marks the 23% to be cut) and the working pie (the knife cuts the
                 self-employment slice, then the income-tax slice; they slide out; a quarter is marked; the 22%
                 bracket's 30% is piped round past it); a quarter of a pie boxed for TAX at the end
  SCHEDULE SE    a DRAWING of the top of the form (Libre Franklin), labelled as a drawing; a red pencil ring
  BAKERY BOXES   four white boxes tied with twine = the four estimated payments, dated on kraft labels

Remake of 074_side_hustle_tax: every figure comes from facts.py (the old spec's constants and asserts, plus checks of
every string shown); script.json fact_notes maps them line by line. Nothing was researched again. Figures appear
whole on their word (or are on screen from frame 0, the hook), never rolling through other values.

    left column (x = XL, going down)              right column (x = XR, going down)
    A  HOOK (frame 0; line 1 and the loop)         G  THE HABIT (line 12): a quarter of a pie boxed for TAX, 25%+
    B  SE TAX 15.3% (2) + pastry strip (3)         F  ESTIMATED TAX (10-11): $1,000+, four dated boxes
    C  THE RECIPE CARD (4): x 92.35% = $9,235      E  $400+ (9): the drawing of Schedule SE
    D  THE PIE (5-8): slices out, 23%, a quarter, 30%

Camera: A -> B -> C -> D -> up-right to E -> F -> G -> left onto the frame-0 key of A: the last 0.6 s hold the frame-0
key frame by frame, so the Short loops on the same picture.

World units are 4K px at zoom 1; a vertical frame at zoom z shows 3840/z x 6827/z. Every cluster is framed between
8.5 % and 64.5 % of the height (clear of the player's top icons, the fixed source line at 68.7 % and the caption band)
and between 6 % and 86 % of the width; Band redraws the bench below 65.5 % and above 6.6 %.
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
from kit import Timing, fit                                                      # noqa: E402
from engine import (SAMPLING, Board, Film, Item, clamp, ease_in_out, ease_out_cubic, paint,  # noqa: E402
                    ramp, text_width, tile_image)

# ------------------------------------------------------------------ the look
COCOA = (72, 42, 24)             # cocoa powder: words
COCOA_M = (112, 78, 54)          # small print in cocoa
RASP = (178, 30, 58)             # raspberry powder / ink: tax figures
INK = (40, 28, 22)               # rubber-stamp ink on kraft
REDINK = (170, 26, 40)
ICING = (252, 248, 240)
TW_R, TW_W = (192, 40, 50), (246, 240, 230)       # baker's twine
BRASS = (204, 166, 86)
BG = (34, 24, 15)
DIM = (44, 28, 14)

XL, XR = -2300.0, 2300.0         # column centres
BW = 3400.0                      # cluster width
PAD = 150.0
CW = BW - 2 * PAD                # content width (3100)
GAP = 1150.0                     # between clusters in a column
FH = kit.FORMATS["short"]["fh"]
FW = kit.FW
TOP_F, BOT_F = 0.085, 0.645      # a framed cluster sits between 8.5 % and 64.5 % of the height
LEFT_F, RIGHT_F = 0.06, 0.86     # ... and between 6 % and 86 % of the width
POWDER_TILE = 2600.0             # world px one powder.png tile spans


# ------------------------------------------------------------------ helpers
def col(rgb, a=1.0):
    return skia.Color(int(rgb[0]), int(rgb[1]), int(rgb[2]), int(255 * clamp(a)))


def lerp(a, b, u):
    return tuple(int(x + (y - x) * u) for x, y in zip(a, b))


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
    cx = x0
    for i, ch in enumerate(text):
        c.drawString(ch, cx, y, f, p)
        cx += widths[i] + gap
    return total


def pulse_k(pulses, t, dur=0.6, amp=0.07):
    k = 1.0
    for tp in pulses:
        if tp <= t < tp + dur:
            k *= 1 + amp * math.sin(math.pi * (t - tp) / dur)
    return k


def pulse_u(pulses, t, dur=0.6):
    u = 0.0
    for tp in pulses:
        if tp <= t < tp + dur:
            u = max(u, math.sin(math.pi * (t - tp) / dur))
    return u


def qmarks(text):
    return "".join("?" if ch.isdigit() else ch for ch in text)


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
    """Cover rect with copies of img, each tw_ world px wide (height by the image's aspect), on a grid offset by
    (ox, oy). drawImageRect tiles: an image shader is ~100x slower in this skia build."""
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


def tex_fill(c, res, name, full, world, shape, a=1.0):
    """Fill a shape (skia.Path, Rect or RRect) with a prep texture tiled `world` px wide."""
    img = tex(res, name, full)
    c.save()
    if isinstance(shape, skia.Path):
        c.clipPath(shape, skia.ClipOp.kIntersect, True)
        r = shape.getBounds()
    elif isinstance(shape, skia.RRect):
        c.clipRRect(shape, skia.ClipOp.kIntersect, True)
        r = shape.rect()
    else:
        c.clipRect(shape, skia.ClipOp.kIntersect, True)
        r = shape
    p = None
    if a < 1:
        p = skia.Paint(); p.setAlphaf(a)
    tile_rect(c, img, r, world, p=p)
    c.restore()


def moved(p, dx, dy):
    q = skia.Path(p)
    q.offset(dx, dy)
    return q


def twine(c, a, b, alpha, sag=0.06, width=13.0):
    """Red-and-white baker's twine from a to b, sagging a little."""
    (x0, y0), (x1, y1) = a, b
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2 + sag * math.hypot(x1 - x0, y1 - y0)
    p = skia.Path()
    p.moveTo(x0, y0); p.quadTo(mx, my, x1, y1)
    c.drawPath(moved(p, 4, 7), paint((40, 24, 10), 0.25 * alpha, stroke=width, blur=5))
    c.drawPath(p, paint(TW_W, alpha, stroke=width))
    dp = paint(TW_R, alpha, stroke=width * 0.95)
    dp.setPathEffect(skia.DashPathEffect.Make([width * 1.6, width * 1.6], 0))
    c.drawPath(p, dp)


# ------------------------------------------------------------------ the board and the frame furniture
class BenchBoard(Board):
    """The bench: make_board.py's 2048 px tile drawn 4096 world px wide (sharp at 1080 x 1920)."""

    def __init__(self):
        super().__init__("bench.png", tile=BOARD.TILE)

    def draw(self, c, res, t):
        tile_image(c, tex(res, "bench", 2048), res.view, self.tile, clip=False)


class Band(Item):
    """Keeps a band of the frame clean: the plain bench redrawn over the top (top=True: 0..y) or the bottom (y..1)
    of the frame, with a soft edge `soft` (fractions of the height)."""
    z = 95

    def __init__(self, film, y, soft, top):
        super().__init__(-5.0, None, None, False)
        self.board, self.y, self.soft, self.top = film.board, y, soft, top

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
        tile_image(c, tex(res, "bench", 2048), res.view, self.board.tile, clip=False)
        c.resetMatrix()
        g = skia.GradientShader.MakeLinear([skia.Point(*g0), skia.Point(*g1)], cols)
        mp = skia.Paint(); mp.setShader(g); mp.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(band, mp)
        c.restore(); c.restore()


class Disclaimer(Item):
    """The source and not-advice line, fixed to the frame just above the caption band, all film long."""
    z = 97

    def __init__(self, text, frac_y=0.687, size_frac=0.0165):
        super().__init__(-5.0, None, None, False)
        self.text, self.fy, self.fs = text, frac_y, size_frac

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, H = size.width(), size.height()
        c.save(); c.resetMatrix()
        fs = min(H * self.fs, fit(res, self.text, 0.78 * W, "dustm", 0.06))
        x, y = 0.46 * W, H * self.fy
        dtext(c, res, self.text, x, y, fs, "dustm", paint((255, 246, 228), 0.55, blur=fs * 0.25), 0.06, "center")
        dtext(c, res, self.text, x, y, fs, "dustm", paint(COCOA, 0.92), 0.06, "center")
        c.restore()


# ------------------------------------------------------------------ cocoa lettering
class Dust(Item):
    """Lettering dusted through a stencil onto the bench: cocoa (or raspberry) powder. mode "sift": the powder
    settles speck by speck over dur from t_in (whole and right at the end; no wrong value is ever shown); "fade":
    rises in. q_from: question marks for the digits from q_from until t_in. swap=[(t, text)]. pulses: a brief
    swell. y is the baseline."""
    z = 60

    def __init__(self, text, x, y, size, t_in=-5.0, rgb=COCOA, font="dust", align="left", track=0.0, max_w=None,
                 mode="sift", dur=0.45, t_out=None, q_from=None, swap=(), pulses=(), sound="slide", gain=0.12,
                 alpha=1.0, z=None, hit=None):
        super().__init__(t_in if q_from is None else q_from, t_out, z, True)
        self.text, self.x, self.y, self.size, self.rgb, self.font, self.align = text, x, y, size, rgb, font, align
        self.track, self.max_w, self.mode, self.dur, self.q_from = track, max_w, mode, dur, q_from
        self.swap, self.pulses, self.sound, self.gain, self.hit = sorted(swap), tuple(pulses), sound, gain, hit
        self.alpha, self.t_land = alpha, t_in

    def cues(self):
        out = []
        if self.t_land > 0:
            if self.sound:
                out.append((self.sound, self.t_land, self.gain, {}))
            if self.hit:
                out.append(("pop", self.t_land + self.dur * 0.6, self.hit, {}))
        for ts, _ in self.swap:
            out.append(("tick", ts, 0.25, {}))
        return out

    def text_at(self, t):
        s = self.text
        for ts, txt in self.swap:
            if t >= ts:
                s = txt
        return s

    def _size(self, res, text=None):
        text = text or self.text
        if self.max_w:
            return min(self.size, self.max_w / max(1e-6, tw(res, text, 1000, self.font, self.track)) * 1000)
        return self.size

    def width(self, res, text=None):
        text = text or self.text
        return tw(res, text, self._size(res, text), self.font, self.track)

    def left(self, res, text=None):
        w = self.width(res, text)
        return self.x - w / 2 if self.align == "center" else self.x - w if self.align == "right" else self.x

    def cap(self, res):
        return cap_h(res, self.font, self._size(res))

    def bounds(self, res):
        s = self._size(res)
        w = max(self.width(res, txt) for txt in [self.text] + [x[1] for x in self.swap])
        return skia.Rect.MakeLTRB(self.x - w - 400, self.y - s * 1.4 - 400, self.x + w + 400, self.y + s * 0.5 + 400)

    def draw(self, c, res, t):
        a = self.alpha * self.fade(t)
        if a <= 0:
            return
        text = self.text_at(t)
        size = self._size(res, text)
        u, dy, k = 1.0, 0.0, 1.0
        if self.q_from is not None and t < self.t_land:
            text = qmarks(text)
            a *= (ramp(t, self.q_from, 0.25) if self.q_from > 0 else 1.0) * 0.42
        elif self.t_land > 0:
            if t < self.t_land:
                return
            if self.mode == "sift":
                u = ramp(t, self.t_land, self.dur)
            else:
                v = ramp(t, self.t_land, 0.35)
                a *= v
                dy = (1 - ease_out_cubic(v)) * size * 0.1
        for ts, _ in self.swap:
            if ts - 0.06 <= t < ts:
                a *= 0.25
        k *= pulse_k(self.pulses, t)
        f, tr = self.font, self.track
        w = tw(res, text, size, f, tr)
        x0 = self.x - w / 2 if self.align == "center" else self.x - w if self.align == "right" else self.x
        ch = cap_h(res, f, size)
        y = self.y + dy
        box = skia.Rect.MakeLTRB(x0 - size * 0.3, y - ch * 1.3 - size * 0.25, x0 + w + size * 0.3, y + size * 0.35)
        c.save()
        if k != 1.0:
            cx_, cy_ = x0 + w / 2, y - ch * 0.5
            c.translate(cx_, cy_); c.scale(k, k); c.translate(-cx_, -cy_)
        # the powder that missed the stencil: a faint soft spill round the letters
        if u > 0.05:
            dtext(c, res, text, x0, y, size, f, paint(self.rgb, 0.13 * a * min(1.0, u * 1.5), blur=size * 0.05), tr)
        c.saveLayer(box, None)
        dtext(c, res, text, x0, y, size, f, paint(self.rgb, a), tr)
        img = tex(res, "powder", 512)
        if u < 1.0:
            # specks settle in the order of the powder map (low alpha first)
            p = skia.Paint()
            p.setColorFilter(skia.ColorFilters.Matrix([0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1,
                                                        0, 0, 0, -6.0, 7.0 * ease_in_out(u)]))
            p.setBlendMode(skia.BlendMode.kDstIn)
            c.save(); c.clipRect(box); tile_rect(c, img, box, POWDER_TILE, p=p); c.restore()
        # the settled powder stays a little mottled
        p2 = skia.Paint()
        p2.setColorFilter(skia.ColorFilters.Matrix([0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1,
                                                    0, 0, 0, 0.42, 0.72]))
        p2.setBlendMode(skia.BlendMode.kDstIn)
        c.save(); c.clipRect(box); tile_rect(c, img, box, POWDER_TILE * 0.83, 377, 911, p=p2); c.restore()
        c.restore()
        c.restore()


# ------------------------------------------------------------------ kraft tags on twine
class KTag(Item):
    """A kraft shipping tag lying on the bench, its hole at the left end with a reinforcing ring; lines =
    [(text, size, rgb)] (rgb optional), rubber-stamped. (x, y) = top-left (align "left"), top-centre or top-right.
    string_to: the twine runs from the hole to that point. q: {line index: t} shows ? for that line's digits until t.
    Lands at t_in with a small drop."""
    z = 66

    def __init__(self, lines, x, y, t_in=-5.0, align="center", rot=0.0, string_to=None, face="kraft", w=None,
                 t_out=None, pulses=(), sound="pop", gain=0.18, q=None, font="dustm", gap=0.36, alpha=1.0, z=None):
        super().__init__(t_in, t_out, z, sound is not None)
        self.lines = [(ln[0], ln[1], ln[2] if len(ln) > 2 else None) for ln in lines]
        self.x, self.y, self.align, self.rot, self.string_to, self.face, self.w = x, y, align, rot, string_to, face, w
        self.pulses, self.sound, self.gain, self.q, self.font, self.gap = tuple(pulses), sound, gain, dict(q or {}), font, gap
        self.alpha = alpha

    def geom(self, res):
        s0 = min(max(z for _, z, _ in self.lines), 1.1 * self.lines[0][1])
        hole = 0.95 * s0
        padx, pady = 0.45 * s0, 0.42 * s0
        widths = [tw(res, s, z, self.font, 0.03) for s, z, _ in self.lines]
        w = self.w or (max(widths) + hole + 2 * padx)
        caps = [cap_h(res, self.font, z) for _, z, _ in self.lines]
        h = 2 * pady + sum(caps) + sum(self.gap * z for _, z, _ in self.lines[1:])
        x0 = self.x - w / 2 if self.align == "center" else self.x - w if self.align == "right" else self.x
        return x0, w, h, hole, padx, pady, caps

    def rect(self, res):
        x0, w, h, *_ = self.geom(res)
        return skia.Rect.MakeXYWH(x0, self.y, w, h)

    def hole_xy(self, res):
        x0, w, h, hole, *_ = self.geom(res)
        return x0 + hole * 0.5, self.y + h / 2

    def cues(self):
        return [(self.sound, self.t_in, self.gain, {})] if (self.t_in > 0 and self.sound) else []

    def bounds(self, res):
        r = self.rect(res).makeOutset(300, 300)
        if self.string_to:
            r.join(skia.Rect.MakeXYWH(self.string_to[0] - 100, self.string_to[1] - 100, 200, 200))
        return r

    def draw(self, c, res, t):
        a = self.alpha * self.fade(t)
        s = 1.0
        if self.t_in > 0:
            u = ramp(t, self.t_in, 0.2)
            if u <= 0:
                return
            a *= min(1.0, u * 3)
            s = 1.08 - 0.08 * ease_out_cubic(u)
        if a <= 0:
            return
        s *= pulse_k(self.pulses, t, 0.6, 0.06)
        x0, w, h, hole, padx, pady, caps = self.geom(res)
        cx_, cy_ = x0 + w / 2, self.y + h / 2
        hx, hy = x0 + hole * 0.5, cy_
        if self.string_to:
            twine(c, self.string_to, (hx, hy), a)
        c.save()
        c.translate(cx_, cy_); c.rotate(self.rot); c.scale(s, s); c.translate(-cx_, -cy_)
        r = skia.Rect.MakeXYWH(x0, self.y, w, h)
        ch_ = min(h * 0.24, hole * 0.5)
        path = skia.Path()
        path.moveTo(x0 + ch_, self.y); path.lineTo(r.right() - 10, self.y)
        path.quadTo(r.right(), self.y, r.right(), self.y + 10); path.lineTo(r.right(), r.bottom() - 10)
        path.quadTo(r.right(), r.bottom(), r.right() - 10, r.bottom()); path.lineTo(x0 + ch_, r.bottom())
        path.lineTo(x0, r.bottom() - ch_); path.lineTo(x0, self.y + ch_); path.close()
        c.drawPath(moved(path, 10, 18), paint((50, 30, 12), 0.32 * a, blur=16))
        if self.face == "kraft":
            tex_fill(c, res, "kraft", 512, 1400, path, a)
            edge = (150, 110, 70)
        else:
            c.drawPath(path, paint((250, 247, 240), a))
            edge = (200, 192, 180)
        c.drawPath(path, paint(edge, 0.7 * a, stroke=4))
        # reinforcing ring and the hole
        rr = hole * 0.28
        c.drawCircle(hx, hy, rr * 1.7, paint((214, 176, 120) if self.face == "kraft" else (236, 230, 220), a))
        c.drawCircle(hx, hy, rr * 1.7, paint(edge, 0.6 * a, stroke=3))
        c.drawCircle(hx, hy, rr, paint((96, 70, 44), a))
        # stamped lines
        y = self.y + pady
        tx = x0 + hole + (w - hole) / 2
        for k, ((text, size, rgb), chh) in enumerate(zip(self.lines, caps)):
            y += chh
            if k in self.q and t < self.q[k]:
                txt, aa = qmarks(text), 0.45
            else:
                txt, aa = text, 1.0
                if k in self.q and self.q[k] > 0:
                    aa = ramp(t, self.q[k], 0.12)
                    if aa < 1:
                        dtext(c, res, qmarks(text), tx, y, size, self.font, paint(rgb or INK, 0.45 * a * (1 - aa)), 0.03, "center")
            dtext(c, res, txt, tx, y, size, self.font, paint(rgb or INK, 0.95 * a * aa), 0.03, "center")
            y += self.gap * size
        c.restore()


# ------------------------------------------------------------------ the pies
def wedge_path(cx, cy, r, a0, a1):
    """Wedge from a0 to a1 degrees, clockwise from 12 o'clock."""
    p = skia.Path()
    p.moveTo(cx, cy)
    p.arcTo(skia.Rect.MakeLTRB(cx - r, cy - r, cx + r, cy + r), a0 - 90, a1 - a0, False)
    p.close()
    return p


def polar(cx, cy, r, a):
    t = math.radians(a - 90)
    return cx + r * math.cos(t), cy + r * math.sin(t)


class Pie(Item):
    """A cherry lattice pie in its tin (make_board.py pie.png over tin.png), centre (cx, cy), the tin's radius R.
    wedges = [dict(a0, a1, t_cut, t_move, move, dur, scores=[deg], outline_t)] (degrees clockwise from 12 o'clock):
    the knife scores the two cut lines from t_cut, the slice slides out along its middle from t_move by `move`
    world px; the tin shows in the gap. rot turns the pie in its tin."""
    z = 40

    def __init__(self, cx, cy, R, rot=0.0, wedges=(), t_in=-5.0, t_out=None, alpha=1.0):
        super().__init__(t_in, t_out, None, True)
        self.cx, self.cy, self.R, self.rot, self.alpha = cx, cy, R, rot, alpha
        self.wedges = [dict(w) for w in wedges]
        self.rc = R * BOARD.CRUST_R * 1.01

    def cues(self):
        out = []
        for w in self.wedges:
            if w.get("t_cut", -1) > 0:
                out.append(("snip", w["t_cut"], 0.2, {}))
            if w.get("t_move", -1) > 0:
                out.append(("slide", w["t_move"], 0.3, {}))
        return out

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.cx - 2 * self.R, self.cy - 2 * self.R, self.cx + 2 * self.R, self.cy + 2 * self.R)

    def offset(self, w, t):
        if w.get("t_move") is None or t < w["t_move"]:
            return 0.0, 0.0, 0.0
        u = ease_out_cubic(ramp(t, w["t_move"], w.get("dur", 0.45)))
        mid = math.radians((w["a0"] + w["a1"]) / 2 - 90)
        d = w.get("move", 0.18 * self.R) * u
        return d * math.cos(mid), d * math.sin(mid), u

    def mid_xy(self, w, frac=0.62):
        """A point inside the slice (after it moved), frac of the radius out along its middle."""
        dx, dy, _ = self.offset(w, 1e9)
        return polar(self.cx + dx, self.cy + dy, self.rc * frac, (w["a0"] + w["a1"]) / 2)

    def _pie(self, c, img, dst, a):
        p = skia.Paint(AntiAlias=True)
        p.setAlphaf(a)
        c.save()
        c.translate(self.cx, self.cy); c.rotate(self.rot); c.translate(-self.cx, -self.cy)
        c.drawImageRect(img, dst, SAMPLING, p)
        c.restore()

    def draw(self, c, res, t):
        a = self.alpha * self.fade(t)
        if a <= 0:
            return
        R, cx, cy = self.R, self.cx, self.cy
        pie, tin = tex(res, "pie", 2048), tex(res, "tin", 2048)
        dst = skia.Rect.MakeLTRB(cx - R, cy - R, cx + R, cy + R)
        c.drawOval(dst.makeOffset(0.03 * R, 0.045 * R), paint((60, 34, 12), 0.42 * a, blur=0.045 * R))
        tp = skia.Paint(AntiAlias=True); tp.setAlphaf(a)
        c.drawImageRect(tin, dst, SAMPLING, tp)
        moving = [w for w in self.wedges if w.get("t_move") is not None and t >= w["t_move"]]
        c.save()
        for w in moving:
            c.clipPath(wedge_path(cx, cy, self.rc * 1.04, w["a0"], w["a1"]), skia.ClipOp.kDifference, True)
        self._pie(c, pie, dst, a)
        c.restore()
        # knife scores before a slice leaves
        for w in self.wedges:
            if w.get("t_cut") is None or t < w["t_cut"] or w in moving:
                continue
            u = ease_in_out(ramp(t, w["t_cut"], w.get("dur_cut", 0.3)))
            for ang in (w["a0"], w["a1"]):
                x1, y1 = polar(cx, cy, self.rc * u, ang)
                c.drawLine(cx, cy, x1, y1, paint((50, 10, 14), 0.85 * a, stroke=0.011 * R))
                c.drawLine(cx + 6, cy + 6, x1 + 6, y1 + 6, paint((255, 230, 200), 0.25 * a, stroke=0.004 * R))
        # the slices that left
        for w in moving:
            dx, dy, u = self.offset(w, t)
            lift = math.sin(math.pi * min(1.0, u)) * 0.5 + (1.0 if u >= 1 else u)
            sh = wedge_path(cx + dx + 0.02 * R * (1 + lift), cy + dy + 0.03 * R * (1 + lift), self.rc, w["a0"], w["a1"])
            c.drawPath(sh, paint((60, 30, 10), 0.45 * a, blur=0.03 * R))
            wp = wedge_path(cx + dx, cy + dy, self.rc, w["a0"], w["a1"])
            c.save()
            c.clipPath(wp, skia.ClipOp.kIntersect, True)
            c.translate(dx, dy)
            self._pie(c, pie, dst, a)
            c.restore()
            # the cut faces catch the light: a thin glossy filling edge on both cut sides
            for ang in (w["a0"], w["a1"]):
                x1, y1 = polar(cx + dx, cy + dy, self.rc * 0.97, ang)
                c.drawLine(cx + dx, cy + dy, x1, y1, paint((120, 14, 26), 0.9 * a, stroke=0.012 * R))
            for ang in w.get("scores", ()):
                x1, y1 = polar(cx + dx, cy + dy, self.rc * 0.97, ang)
                c.drawLine(cx + dx, cy + dy, x1, y1, paint((60, 10, 16), 0.9 * a, stroke=0.009 * R))
            if w.get("outline_t") is not None and t >= w["outline_t"]:
                v = ramp(t, w["outline_t"], 0.3)
                if w.get("outline_out") is not None:
                    v *= 1 - ramp(t, w["outline_out"], 0.3)
                if v > 0:
                    c.drawPath(wp, paint(RASP, 0.95 * a * v, stroke=0.018 * R))


class WedgeLine(Item):
    """Piped icing on a pie: the outline of a wedge (radius at a0, the arc, radius at a1) growing round from t_in over
    dur; a translucent raspberry glaze fills it once it closes (fill > 0). arc=False: just the radius at a1."""
    z = 46

    def __init__(self, cx, cy, r, a0, a1, t_in=-5.0, dur=0.6, rgb=ICING, width=30.0, fill=0.0, arc=True, t_out=None,
                 dash=(80.0, 50.0), sound="pencil", alpha=1.0):
        super().__init__(t_in, t_out, None, sound is not None)
        self.cx, self.cy, self.r, self.a0, self.a1, self.dur = cx, cy, r, a0, a1, dur
        self.rgb, self.width, self.fill, self.arc, self.dash, self.sound, self.alpha = rgb, width, fill, arc, dash, sound, alpha

    def cues(self):
        return [(self.sound, self.t_in, 0.2, {"dur": self.dur})] if (self.t_in > 0 and self.sound) else []

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.cx - self.r - 300, self.cy - self.r - 300, self.cx + self.r + 300, self.cy + self.r + 300)

    def draw(self, c, res, t):
        a = self.alpha * self.fade(t)
        u = 1.0 if self.t_in <= 0 else ease_in_out(ramp(t, self.t_in, self.dur))
        if u <= 0 or a <= 0:
            return
        cx, cy, r = self.cx, self.cy, self.r
        p = skia.Path()
        if self.arc:
            p.moveTo(cx, cy)
            p.lineTo(*polar(cx, cy, r, self.a0))
            p.arcTo(skia.Rect.MakeLTRB(cx - r, cy - r, cx + r, cy + r), self.a0 - 90, (self.a1 - self.a0) * u, False)
            if u >= 1:
                p.lineTo(cx, cy)
        else:
            p.moveTo(cx, cy)
            p.lineTo(*polar(cx, cy, r * u, self.a1))
        if self.fill > 0 and u >= 1:
            v = ramp(t, self.t_in + self.dur, 0.25) if self.t_in > 0 else 1.0
            c.drawPath(wedge_path(cx, cy, r, self.a0, self.a1), paint(RASP, self.fill * a * v))
        c.drawPath(p, paint((70, 30, 10), 0.35 * a, stroke=self.width * 1.2, blur=8))
        dp = paint(self.rgb, a, stroke=self.width)
        dp.setStrokeCap(skia.Paint.kRound_Cap)
        dp.setPathEffect(skia.DashPathEffect.Make(list(self.dash), 0))
        c.drawPath(p, dp)


class Flag(Item):
    """A cocktail-pick flag stuck into a pie: the pick from (x, y) up and to the right, a kraft pennant with text."""
    z = 68

    def __init__(self, text, x, y, size, t_in=-5.0, rgb=RASP, length=900.0, ang=-62.0, pulses=()):
        super().__init__(t_in, None, None, False)
        self.text, self.x, self.y, self.size, self.rgb, self.length, self.ang, self.pulses = text, x, y, size, rgb, length, ang, tuple(pulses)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 300, self.y - self.length - 800, self.x + self.length + 2000, self.y + 300)

    def draw(self, c, res, t):
        a = self.fade(t)
        k = pulse_k(self.pulses, t, 0.6, 0.07)
        th = math.radians(self.ang)
        x1, y1 = self.x + self.length * math.cos(th), self.y + self.length * math.sin(th)
        c.drawLine(self.x + 40, self.y + 60, x1 + 70, y1 + 100, paint((60, 30, 10), 0.3 * a, stroke=26, blur=10))
        c.drawLine(self.x, self.y, x1, y1, paint((214, 184, 132), a, stroke=24))
        c.drawLine(self.x, self.y, x1, y1, paint((160, 120, 70), 0.6 * a, stroke=6))
        w = tw(res, self.text, self.size, "dust", 0.02) + self.size * 0.9
        h = self.size * 1.45
        c.save()
        c.translate(x1, y1); c.scale(k, k)
        r = skia.Rect.MakeXYWH(0, 0, w, h)
        path = skia.Path(); path.moveTo(0, 0); path.lineTo(w, 0); path.lineTo(w - h * 0.28, h / 2); path.lineTo(w, h)
        path.lineTo(0, h); path.close()
        c.drawPath(moved(path, 12, 22), paint((60, 30, 10), 0.3 * a, blur=14))
        tex_fill(c, res, "kraft", 512, 1400, path, a)
        c.drawPath(path, paint((150, 110, 70), 0.7 * a, stroke=4))
        dtext(c, res, self.text, self.size * 0.4, h / 2 + cap_h(res, "dust", self.size) / 2, self.size, "dust",
              paint(self.rgb, a), 0.02)
        c.restore()


# ------------------------------------------------------------------ the recipe card
class Recipe(Item):
    """A ruled index card: title on the red line, rows typed on at their times (rows = [(text, t, rgb)]), a foot
    line. (x, y) = top-left. Each row sits on a blue rule."""
    z = 50

    def __init__(self, x, y, w, title, rows, foot=None, t_in=-5.0, rot=0.0, size=250, title_size=230, foot_size=150):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.w, self.title, self.rows, self.foot, self.rot = x, y, w, title, list(rows), foot, rot
        self.size, self.title_size, self.foot_size = size, title_size, foot_size
        self.lh = size * 1.55
        self.top_h = title_size * 2.0
        self.h = self.top_h + self.lh * (len(self.rows) + 0.6) + (foot_size * 2.2 if foot else 0)

    def row_base(self, i):
        return self.y + self.top_h + self.lh * (i + 1) - self.size * 0.28

    def cues(self):
        return [("ticks", r[1], 0.18, {}) for r in self.rows if r[1] > 0]

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 300, self.y - 300, self.w + 600, self.h + 600)

    def draw(self, c, res, t):
        a = self.fade(t)
        x, y, w, h = self.x, self.y, self.w, self.h
        c.save()
        c.translate(x + w / 2, y + h / 2); c.rotate(self.rot); c.translate(-x - w / 2, -y - h / 2)
        r = skia.Rect.MakeXYWH(x, y, w, h)
        rr = skia.RRect.MakeRectXY(r, 18, 18)
        c.drawRRect(skia.RRect.MakeRectXY(r.makeOffset(16, 30), 18, 18), paint((60, 34, 12), 0.35 * a, blur=26))
        tex_fill(c, res, "card", 512, 1800, rr, a)
        c.drawRRect(rr, paint((190, 176, 150), 0.6 * a, stroke=4))
        # rules: red under the title, blue under every row
        yr = y + self.top_h
        c.drawLine(x + 20, yr, x + w - 20, yr, paint((214, 90, 96), 0.85 * a, stroke=7))
        for i in range(len(self.rows) + 1):
            yb = y + self.top_h + self.lh * (i + 1)
            if yb < y + h - 40:
                c.drawLine(x + 20, yb, x + w - 20, yb, paint((130, 170, 214), 0.6 * a, stroke=4))
        c.drawLine(x + w * 0.1, y + 20, x + w * 0.1, y + h - 20, paint((214, 90, 96), 0.35 * a, stroke=3))
        dtext(c, res, self.title, x + w * 0.13, yr - self.title_size * 0.55, self.title_size, "type", paint(INK, a), 0.0)
        for i, (text, tt, rgb) in enumerate(self.rows):
            if tt > 0 and t < tt:
                continue
            n = len(text) if tt <= 0 else int(math.ceil(len(text) * ramp(t, tt, min(0.45, 0.035 * len(text)))))
            if n <= 0:
                continue
            dtext(c, res, text[:n], x + w * 0.13, self.row_base(i), self.size, "type", paint(rgb or INK, 0.95 * a), 0.0)
        if self.foot:
            dtext(c, res, self.foot, x + w * 0.13, y + h - self.foot_size * 0.9, self.foot_size, "typer",
                  paint((70, 90, 120), 0.9 * a), 0.0)
        c.restore()


# ------------------------------------------------------------------ the pastry strip and its wheel
def fluted_strip(x0, x1, y0, y1, period=70.0, depth=16.0, left_cut=True, right_cut=True):
    """A strip of pastry with scalloped long edges (cut by a fluted wheel) and straight ends."""
    p = skia.Path()
    n = max(2, int((x1 - x0) / period))
    step = (x1 - x0) / n
    p.moveTo(x0, y0 + depth)
    for i in range(n):
        xa = x0 + i * step
        p.quadTo(xa + step / 2, y0 - depth, xa + step, y0 + depth)
    p.lineTo(x1, y1 - depth)
    for i in range(n):
        xa = x1 - i * step
        p.quadTo(xa - step / 2, y1 + depth, xa - step, y1 - depth)
    p.close()
    return p


class Strip(Item):
    """Pastry rolled into a strip TO SCALE (length L = the whole rate), cut across at frac of its length by a
    fluted pastry wheel that rolls down the cut line from t_cut over dur_cut; the right piece then slides right."""
    z = 45

    def __init__(self, x0, y0, L, h, frac, t_cut, dur_cut=0.45, sep=110.0, t_in=-5.0):
        super().__init__(t_in, None, None, True)
        self.x0, self.y0, self.L, self.h, self.frac, self.t_cut, self.dur_cut, self.sep = x0, y0, L, h, frac, t_cut, dur_cut, sep

    def cut_x(self):
        return self.x0 + self.L * self.frac

    def sep_now(self, t):
        return self.sep * ease_out_cubic(ramp(t, self.t_cut + self.dur_cut * 0.8, 0.35))

    def cues(self):
        return [("slide", self.t_cut, 0.25, {}), ("tick", self.t_cut + self.dur_cut * 0.9, 0.2, {})]

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 600, self.y0 - 1400, self.x0 + self.L + 1400, self.y0 + self.h + 1400)

    def draw(self, c, res, t):
        a = self.fade(t)
        x0, y0, L, h = self.x0, self.y0, self.L, self.h
        xc = self.cut_x()
        s = self.sep_now(t)
        pieces = [(x0, x0 + L, 0.0)] if s <= 0.5 else [(x0, xc, 0.0), (xc, x0 + L, s)]
        for (xa, xb, dx) in pieces:
            p = fluted_strip(xa + dx, xb + dx, y0, y0 + h)
            c.drawPath(moved(p, 16, 30), paint((70, 40, 14), 0.5 * a, blur=22))
            tex_fill(c, res, "crust", 1024, 2400, p, a)
            c.drawPath(p, paint((130, 74, 30), 0.7 * a, stroke=6))
            # a soft rolled-edge shade along the bottom
            g = skia.GradientShader.MakeLinear([skia.Point(0, y0), skia.Point(0, y0 + h)],
                                               [col((255, 250, 240), 0.10 * a), col((0, 0, 0), 0.0), col((80, 50, 20), 0.18 * a)],
                                               [0.0, 0.55, 1.0])
            gp = skia.Paint(AntiAlias=True); gp.setShader(g)
            c.drawPath(p, gp)
        # the cut, and the wheel rolling down it
        u = ramp(t, self.t_cut, self.dur_cut)
        if 0 < u and s <= 0.5:
            yc = y0 - 60 + (h + 120) * ease_in_out(u)
            c.drawLine(xc, y0 - 10, xc, min(yc, y0 + h + 10), paint((150, 112, 66), 0.9 * a, stroke=10))
        if 0 < u < 1.0 or (u >= 1.0 and t < self.t_cut + self.dur_cut + 0.35):
            v = ramp(t, self.t_cut + self.dur_cut, 0.35)
            yc = y0 - 60 + (h + 120) * ease_in_out(u) + 500 * ease_in_out(v)
            self.wheel(c, xc + 600 * ease_in_out(v), yc, a * (1 - v))

    def wheel(self, c, x, y, a):
        """A fluted pastry wheel seen from above and a little in front: a brass disc on edge (an ellipse with a
        scalloped rim) and a wooden handle going up to the right."""
        if a <= 0:
            return
        hx, hy = x + 900, y - 620
        c.drawLine(x + 60, y + 90, hx + 60, hy + 90, paint((60, 30, 10), 0.3 * a, stroke=120, blur=20))
        hp = paint((150, 98, 52), a, stroke=110); hp.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawLine(x + 160, y - 110, hx, hy, hp)
        c.drawLine(x + 160, y - 140, hx - 10, hy - 30, paint((206, 150, 92), 0.6 * a, stroke=26))
        c.drawLine(x, y, x + 200, y - 135, paint((180, 180, 186), a, stroke=40))
        rx, ry, n = 230.0, 120.0, 22
        p = skia.Path()
        for i in range(n * 2 + 1):
            ang = 2 * math.pi * i / (n * 2)
            rr = 1.0 if i % 2 == 0 else 0.9
            px_, py_ = x + rx * rr * math.cos(ang), y + ry * rr * math.sin(ang)
            (p.moveTo if i == 0 else p.lineTo)(px_, py_)
        p.close()
        c.drawPath(moved(p, 16, 30), paint((60, 30, 10), 0.35 * a, blur=14))
        g = skia.GradientShader.MakeLinear([skia.Point(x - rx, y - ry), skia.Point(x + rx, y + ry)],
                                           [col((246, 220, 150), a), col(BRASS, a), col((120, 90, 40), a)], [0.0, 0.45, 1.0])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g)
        c.drawPath(p, gp)
        c.drawPath(p, paint((110, 80, 30), 0.8 * a, stroke=5))
        c.drawCircle(x, y, 40, paint((150, 150, 156), a))
        c.drawCircle(x, y, 40, paint((80, 80, 86), a, stroke=5))


# ------------------------------------------------------------------ the drawing of Schedule SE
class FormSE(Item):
    """A DRAWING of the top of Schedule SE (Form 1040) on white paper, labelled as a drawing on the bench: SCHEDULE SE
    / (Form 1040), the title Self-Employment Tax, the tax year, then grey rows. It slides onto the bench at t_in; a
    red pencil ring goes round SCHEDULE SE at t_ring."""
    z = 50

    def __init__(self, x, y, w, h, t_in, t_ring=None, rot=-1.5, year="2026"):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.w, self.h, self.t_ring, self.rot, self.year = x, y, w, h, t_ring, rot, year

    def cues(self):
        out = [("slide", self.t_in, 0.35, {})]
        if self.t_ring:
            out.append(("pencil", self.t_ring, 0.35, {"dur": 0.5}))
        return out

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 1500, self.y - 600, self.w + 3000, self.h + 1200)

    def head(self, res):
        """Sizes and places of the header: SCHEDULE SE / (Form 1040) in the left box, the title in the middle, the
        year at the right (offsets from the paper's top-left)."""
        w, h = self.w, self.h
        s1 = min(h * 0.11, fit(res, "SCHEDULE SE", w * 0.31, "form", 0.0))
        y1 = h * 0.075 + cap_h(res, "form", s1)
        s2 = h * 0.05
        s3 = min(h * 0.075, fit(res, "Self-Employment Tax", w * 0.42, "form", 0.0))
        s4 = min(h * 0.11, fit(res, self.year, w * 0.12, "form", 0.0))
        return s1, y1, s2, s3, s4

    def ring_box(self, res):
        s1, y1, *_ = self.head(res)
        w1 = tw(res, "SCHEDULE SE", s1, "form", 0.0)
        x1 = self.x + self.w * 0.035
        return skia.Rect.MakeLTRB(x1 - 60, self.y + y1 - cap_h(res, "form", s1) - 55, x1 + w1 + 60, self.y + y1 + 55)

    def draw(self, c, res, t):
        a = self.fade(t)
        u = 1.0 if self.t_in <= 0 else ease_out_cubic(ramp(t, self.t_in, 0.45))
        if u <= 0:
            return
        a *= min(1.0, u * 2.5)
        x, y, w, h = self.x + 900 * (1 - u), self.y + 150 * (1 - u), self.w, self.h
        c.save()
        c.translate(x + w / 2, y + h / 2); c.rotate(self.rot + 5 * (1 - u)); c.translate(-x - w / 2, -y - h / 2)
        r = skia.Rect.MakeXYWH(x, y, w, h)
        c.drawRect(r.makeOffset(18, 34), paint((60, 34, 12), 0.35 * a, blur=28))
        tex_fill(c, res, "carton", 512, 1600, r, a)
        c.drawRect(r, paint((200, 196, 188), 0.7 * a, stroke=3))
        ink = paint((20, 20, 22), a)
        s1, y1, s2, s3, s4 = self.head(res)
        y1 += y
        dtext(c, res, "SCHEDULE SE", x + w * 0.035, y1, s1, "form", ink, 0.0)
        dtext(c, res, "(Form 1040)", x + w * 0.035, y1 + s2 * 1.7, s2, "formr", ink, 0.0)
        dtext(c, res, "Self-Employment Tax", x + w * 0.6, y1 - s1 * 0.12, s3, "form", ink, 0.0, "center")
        dtext(c, res, self.year, x + w * 0.965, y1, s4, "form", ink, 0.0, "right")
        yb = y1 + s2 * 2.7
        c.drawRect(skia.Rect.MakeLTRB(x + w * 0.02, yb, x + w * 0.98, yb + 10), ink)
        c.drawLine(x + w * 0.37, y + h * 0.04, x + w * 0.37, yb, paint((20, 20, 22), a, stroke=4))
        c.drawLine(x + w * 0.83, y + h * 0.04, x + w * 0.83, yb, paint((20, 20, 22), a, stroke=4))
        # the body of the form as grey rows (not real text)
        yy = yb + h * 0.07
        k = 0
        while yy < y + h - h * 0.06:
            c.drawLine(x + w * 0.03, yy, x + w * 0.97, yy, paint((150, 150, 150), 0.6 * a, stroke=3))
            ln = (0.35, 0.55, 0.42, 0.6, 0.3, 0.5)[k % 6]
            c.drawRect(skia.Rect.MakeXYWH(x + w * 0.07, yy - h * 0.045, w * ln, h * 0.022), paint((178, 178, 178), 0.75 * a))
            c.drawRect(skia.Rect.MakeXYWH(x + w * 0.78, yy - h * 0.06, w * 0.17, h * 0.06), paint((150, 150, 150), 0.55 * a, stroke=3))
            yy += h * 0.105
            k += 1
        if self.t_ring and t >= self.t_ring:
            v = ramp(t, self.t_ring, 0.5)
            b = self.ring_box(res)
            b = skia.Rect.MakeLTRB(b.left() + 900 * (1 - u), b.top() + 150 * (1 - u), b.right() + 900 * (1 - u), b.bottom() + 150 * (1 - u))
            p = skia.Path()
            n = 60
            cx_, cy_, rx, ry = b.centerX(), b.centerY(), b.width() / 2, b.height() / 2
            for i in range(int(n * 1.12 * v) + 1):
                th = -2.6 + 2 * math.pi * 1.12 * i / n
                wob = 1 + 0.035 * math.sin(i * 0.7)
                px_, py_ = cx_ + rx * wob * math.cos(th), cy_ + ry * wob * math.sin(th) + 8 * (i / n)
                (p.moveTo if i == 0 else p.lineTo)(px_, py_)
            rp = paint(REDINK, 0.9 * a, stroke=22); rp.setStrokeCap(skia.Paint.kRound_Cap); rp.setStrokeJoin(skia.Paint.kRound_Join)
            c.drawPath(p, rp)
        c.restore()


# ------------------------------------------------------------------ bakery boxes
def box_body(c, res, r, a):
    c.drawRect(r.makeOffset(18, 34), paint((60, 34, 12), 0.36 * a, blur=26))
    tex_fill(c, res, "carton", 512, 1600, r, a)
    c.drawRect(r, paint((196, 188, 176), 0.8 * a, stroke=5))


class Box(Item):
    """A closed white bakery box from above, tied with baker's twine crossing at its upper third and a bow; a kraft
    label on the lid with the date (lines = [(text, size)]). Lands at t_in with a small drop. veil_t: dims it (the
    bench's own colour laid over); seal_t: a raspberry seal sticker with seal text lands on it."""
    z = 48

    def __init__(self, x, y, w, h, lines, t_in=-5.0, veil_t=None, seal_t=None, seal=None, pulses=()):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.w, self.h, self.lines = x, y, w, h, list(lines)
        self.veil_t, self.seal_t, self.seal, self.pulses = veil_t, seal_t, seal, tuple(pulses)

    def cues(self):
        out = [("drop", self.t_in, 0.3, {})] if self.t_in > 0 else []
        if self.seal_t:
            out.append(("stamp", self.seal_t, 0.4, {}))
        return out

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 400, self.y - 400, self.w + 800, self.h + 800)

    def label_rect(self, res):
        x, y, w, h = self.x, self.y, self.w, self.h
        lw = w * 0.78
        lh = h * 0.36
        return skia.Rect.MakeXYWH(x + (w - lw) / 2, y + h * 0.52, lw, lh)

    def draw(self, c, res, t):
        a = self.fade(t)
        s = 1.0
        if self.t_in > 0:
            u = ramp(t, self.t_in, 0.25)
            if u <= 0:
                return
            a *= min(1.0, u * 3)
            s = 1.12 - 0.12 * ease_out_cubic(u)
        x, y, w, h = self.x, self.y, self.w, self.h
        c.save()
        c.translate(x + w / 2, y + h / 2); c.scale(s, s); c.translate(-x - w / 2, -y - h / 2)
        r = skia.Rect.MakeXYWH(x, y, w, h)
        box_body(c, res, r, a)
        # the lid's front tuck seam and two side creases
        c.drawLine(x + 30, y + h * 0.9, x + w - 30, y + h * 0.9, paint((170, 160, 146), 0.7 * a, stroke=5))
        c.drawLine(x + w * 0.06, y + 30, x + w * 0.06, y + h * 0.9, paint((210, 202, 190), 0.6 * a, stroke=4))
        c.drawLine(x + w * 0.94, y + 30, x + w * 0.94, y + h * 0.9, paint((210, 202, 190), 0.6 * a, stroke=4))
        # twine: across and down, crossing at the upper third, and a bow
        bx, by = x + w * 0.5, y + h * 0.3
        twine(c, (x - 10, by), (x + w + 10, by), a, sag=0.0)
        twine(c, (bx, y - 10), (bx, y + h + 10), a, sag=0.0)
        for sgn in (-1, 1):
            loop = skia.Path()
            loop.moveTo(bx, by)
            loop.cubicTo(bx + sgn * 260, by - 220, bx + sgn * 340, by + 40, bx, by)
            c.drawPath(loop, paint(TW_W, a, stroke=13))
            lp = paint(TW_R, a, stroke=12.5); lp.setPathEffect(skia.DashPathEffect.Make([20, 20], 0))
            c.drawPath(loop, lp)
            tail = skia.Path(); tail.moveTo(bx, by); tail.quadTo(bx + sgn * 80, by + 160, bx + sgn * 200, by + 260)
            c.drawPath(tail, paint(TW_W, a, stroke=13)); c.drawPath(tail, lp)
        c.drawCircle(bx, by, 26, paint(TW_R, a))
        # kraft date label
        lr = self.label_rect(res)
        k = pulse_k(self.pulses, t, 0.6, 0.06)
        c.save()
        c.translate(lr.centerX(), lr.centerY()); c.scale(k, k); c.translate(-lr.centerX(), -lr.centerY())
        rr = skia.RRect.MakeRectXY(lr, 24, 24)
        tex_fill(c, res, "kraft", 512, 1400, rr, a)
        c.drawRRect(rr, paint((150, 110, 70), 0.7 * a, stroke=4))
        caps = [cap_h(res, "dust", z) for _, z in self.lines]
        tot = sum(caps) + sum(0.32 * z for _, z in self.lines[1:])
        yy = lr.centerY() - tot / 2
        for (text, z), chh in zip(self.lines, caps):
            yy += chh
            dtext(c, res, text, lr.centerX(), yy, z, "dust", paint(INK, 0.95 * a), 0.02, "center")
            yy += 0.32 * z
        c.restore()
        if self.veil_t is not None and t >= self.veil_t:
            v = ramp(t, self.veil_t, 0.35)
            c.drawRect(r.makeOutset(60, 60), paint((222, 200, 166), 0.95 * v * a))
        if self.seal_t is not None and t >= self.seal_t and self.seal:
            v = ramp(t, self.seal_t, 0.18)
            ks = 1.25 - 0.25 * ease_out_cubic(v)
            sx, sy, sr = x + w * 0.80, y + h * 0.14, w * 0.2
            c.save(); c.translate(sx, sy); c.rotate(-12); c.scale(ks, ks)
            c.drawCircle(10, 18, sr, paint((60, 20, 10), 0.35 * v * a, blur=14))
            c.drawCircle(0, 0, sr, paint(RASP, v * a))
            c.drawCircle(0, 0, sr * 0.86, paint((255, 230, 230), 0.7 * v * a, stroke=5))
            caps = [cap_h(res, "dust", z) for _, z in self.seal]
            tot = sum(caps) + sum(0.3 * z for _, z in self.seal[1:])
            yy = -tot / 2
            for (text, z), chh in zip(self.seal, caps):
                yy += chh
                dtext(c, res, text, 0, yy, z, "dust", paint((255, 246, 240), v * a), 0.02, "center")
                yy += 0.3 * z
            c.restore()
        c.restore()


class OpenBox(Item):
    """An open white bakery box from above with its lid folded back behind it (the lid carries a kraft label), and a
    quarter of the pie dropped into it on parchment at t_drop (the wedge cut from pie.png: 90 degrees)."""
    z = 48

    def __init__(self, x, y, w, h, lid_h, label, label_size, t_drop, R, t_in=-5.0, wedge=(0.0, 90.0), rot=20.0):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.w, self.h, self.lid_h, self.label, self.label_size = x, y, w, h, lid_h, label, label_size
        self.t_drop, self.R, self.wedge, self.rot = t_drop, R, wedge, rot

    def cues(self):
        return [("drop", self.t_drop, 0.4, {})]

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 500, self.y - self.lid_h - 500, self.w + 1000, self.h + self.lid_h + 1000)

    def lid_rect(self):
        return skia.Rect.MakeXYWH(self.x + self.w * 0.02, self.y - self.lid_h, self.w * 0.96, self.lid_h)

    def draw(self, c, res, t):
        a = self.fade(t)
        x, y, w, h = self.x, self.y, self.w, self.h
        # the lid, folded back and lying flat behind the box, a kraft label on it
        lr = self.lid_rect()
        box_body(c, res, lr, a)
        c.drawLine(lr.left() + 20, lr.bottom() - 8, lr.right() - 20, lr.bottom() - 8, paint((170, 160, 146), 0.8 * a, stroke=6))
        s = self.label_size
        lw = tw(res, self.label, s, "dust", 0.04) + s * 1.4
        lab = skia.Rect.MakeXYWH(lr.centerX() - lw / 2, lr.centerY() - s * 0.78, lw, s * 1.5)
        tex_fill(c, res, "kraft", 512, 1400, skia.RRect.MakeRectXY(lab, 28, 28), a)
        c.drawRRect(skia.RRect.MakeRectXY(lab, 28, 28), paint((150, 110, 70), 0.7 * a, stroke=5))
        dtext(c, res, self.label, lab.centerX(), lab.centerY() + cap_h(res, "dust", s) / 2, s, "dust", paint(INK, a), 0.04, "center")
        # the box: outer rim, inner floor in its own shade
        r = skia.Rect.MakeXYWH(x, y, w, h)
        box_body(c, res, r, a)
        wall = w * 0.05
        inner = r.makeInset(wall, wall)
        c.drawRect(inner, paint((214, 206, 192), a))
        g = skia.GradientShader.MakeRadial(skia.Point(inner.centerX(), inner.centerY()), max(inner.width(), inner.height()) * 0.72,
                                           [col((0, 0, 0), 0.0), col((90, 70, 40), 0.32 * a)], [0.55, 1.0])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g)
        c.drawRect(inner, gp)
        c.drawRect(inner, paint((150, 140, 124), 0.8 * a, stroke=5))
        # parchment and the quarter
        if t >= self.t_drop:
            u = ramp(t, self.t_drop, 0.3)
            k = 1.15 - 0.15 * ease_out_cubic(u)
            aa = a * min(1.0, u * 2.5)
            R = self.R
            rc = R * BOARD.CRUST_R * 1.01
            # wedge apex near the inner floor's lower-left so the quarter (90 deg) fits
            a0, a1 = self.wedge
            ax, ay = inner.left() + inner.width() * 0.17, inner.bottom() - inner.height() * 0.16
            mid = math.radians((a0 + a1) / 2 - 90)
            c.save()
            c.translate(ax + rc * 0.45 * math.cos(mid), ay + rc * 0.45 * math.sin(mid)); c.scale(k, k)
            c.translate(-(ax + rc * 0.45 * math.cos(mid)), -(ay + rc * 0.45 * math.sin(mid)))
            parch = skia.Rect.MakeLTRB(ax - 120, ay - rc - 90, ax + rc + 110, ay + 120)
            c.drawRect(parch.makeOffset(10, 18), paint((60, 34, 12), 0.2 * aa, blur=16))
            c.drawRect(parch, paint((246, 236, 214), 0.92 * aa))
            wp = wedge_path(ax, ay, rc, a0, a1)
            c.drawPath(moved(wp, 0.025 * R, 0.04 * R), paint((60, 30, 10), 0.45 * aa, blur=0.03 * R))
            c.save()
            c.clipPath(wp, skia.ClipOp.kIntersect, True)
            pie = tex(res, "pie", 2048)
            p = skia.Paint(AntiAlias=True); p.setAlphaf(aa)
            c.translate(ax, ay); c.rotate(self.rot); c.translate(-ax, -ay)
            c.drawImageRect(pie, skia.Rect.MakeLTRB(ax - R, ay - R, ax + R, ay + R), SAMPLING, p)
            c.restore()
            for ang in (a0, a1):
                x1, y1 = polar(ax, ay, rc * 0.97, ang)
                c.drawLine(ax, ay, x1, y1, paint((120, 14, 26), 0.9 * aa, stroke=0.012 * R))
            c.restore()


# ------------------------------------------------------------------ the film
def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    BOARD.make()
    look = dict(board="bench.png", bg=BG, grade=(1.035, 1.0, 0.94), grain=0.016, glow=0.05, vignette=0.62, curve=0.16,
                dim=DIM)
    film = Film(dur, fps=30, look=look)
    bb = BenchBoard()
    film.items[film.items.index(film.board)] = bb
    film.board = bb
    kit.use_look("paper")
    film.fade_in, film.fade_out = 0.0, 0.0                         # the last frame IS the first frame
    film.room_tone = [[0, dur]]
    add, cue = film.add, film.cue
    res = doc.res()
    film._frames = []
    geo = {}

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.3, zmax=1.2, radius=None):
        """Camera key that frames the world box x0..x1, y0..y1 between LEFT_F..RIGHT_F and TOP_F..BOT_F of the frame
        (zoom capped at zmax, times k: k > 1 pushes in on the box's centre)."""
        zw, zh = (RIGHT_F - LEFT_F) * FW / (x1 - x0), (BOT_F - TOP_F) * FH / (y1 - y0)
        z = min(zmax, zw, zh) * k
        film._frames.append((round(t, 2), round(zw, 3), round(zh, 3)))
        cx = (x0 + x1) / 2 + (0.5 - (LEFT_F + RIGHT_F) / 2) * FW / z
        cy = (y0 + y1) / 2 + (0.5 - (TOP_F + BOT_F) / 2) * FH / z
        film.cam(t, cx, cy, z, rot)
        lx, ly = light or ((x0 + x1) / 2, (y0 + y1) / 2)
        film.focus(t, lx, ly, radius or 0.55 * FH / z, strength)
        return z

    def dust(text, x, y, size, t=-5.0, **k):
        t = k.pop("t_in", t)
        return add(Dust(text, x, y, size, t, **k))

    def ch(font, size):
        return cap_h(res, font, size)

    def tag(lines, x, y, t=-5.0, **k):
        return add(KTag(lines, x, y, t, **k))

    def tag_h(lines, gap=0.36, font="dustm"):
        s0 = min(max(z for _, z, *_ in lines), 1.1 * lines[0][1])
        return 2 * 0.42 * s0 + sum(ch(font, z) for _, z, *_ in lines) + sum(gap * z for _, z, *_ in lines[1:])

    def tag_w(lines, font="dustm"):
        return KTag(lines, 0, 0, font=font).geom(res)[1]

    def box_of(x, y0, y1):
        return (x - BW / 2 - 40, y0 - 140, x + BW / 2 + 40, y1 + 80)

    # pie geometry shared by all pies: the tax slices start at a_s (the SE slice), then income tax
    a_s = -F.FR_SE * 360.0                                         # SE slice: a_s .. 0 (left of 12 o'clock)
    a_inc = F.FR_INC * 360.0                                       # income-tax slice: 0 .. a_inc
    a_q = a_s + F.FR_QUARTER * 360.0                               # a quarter from the start of the tax
    a_22 = a_s + F.FR_22 * 360.0                                   # the 22% bracket's share
    a_ss = a_s + F.FR_SS * 360.0                                   # the score between Social Security and Medicare

    # ============================================================ A  HOOK (frame 0): line 1, and the loop
    A0 = 0.0
    t1_twenty = W(1, "twenty") - 0.05
    t1_ten = W(1, "Ten") - 0.05
    s_q = fit(res, "HOW MUCH TAX ON", CW, "dust", 0.0, cap=640)
    y_q1 = A0 + PAD + ch("dust", s_q)
    y_q2 = y_q1 + 0.28 * s_q + ch("dust", s_q)
    dust("HOW MUCH TAX ON", XL, y_q1, s_q, align="center")
    dust("A SIDE HUSTLE?", XL, y_q2, s_q, align="center")
    RA = 1000.0
    cyA = y_q2 + 230 + RA
    pieA = add(Pie(XL, cyA, RA, rot=8.0))
    add(WedgeLine(XL, cyA, pieA.rc * 0.985, a_s, a_inc, fill=0.30, width=30))
    fx, fy = polar(XL, cyA, pieA.rc * 0.55, (a_s + a_inc) / 2)
    add(Flag("TAX?", fx, fy, 240, length=640, ang=-58.0, pulses=(t1_twenty,)))
    # two rows: a dusted label on the left, the figure right-aligned
    labs = [(("SIDE", 300, COCOA), ("PROFIT", 300, COCOA)), (("FEDERAL TAX", 290, RASP), (F.BRACKET_TXT + " BRACKET", 240, COCOA_M))]
    w_lab = max(tw(res, tx, z, "dust", 0.0) for row in labs for tx, z, _ in row)
    s_n = min(fit(res, F.PROFIT_TXT, CW - w_lab - 170, "num", 0.0, cap=640), fit(res, F.TOTAL_TXT, CW - w_lab - 170, "num", 0.0, cap=640))
    y_n1 = cyA + RA + 210 + ch("num", s_n)
    y_n2 = y_n1 + 230 + ch("num", s_n)
    for row, yn in zip(labs, (y_n1, y_n2)):
        h_l = ch("dust", row[0][1]) + 0.3 * row[1][1] + ch("dust", row[1][1])
        y_l = yn - ch("num", s_n) / 2 - h_l / 2 + ch("dust", row[0][1])
        dust(row[0][0], XL - CW / 2, y_l, row[0][1], rgb=row[0][2], align="left")
        dust(row[1][0], XL - CW / 2, y_l + 0.3 * row[1][1] + ch("dust", row[1][1]), row[1][1], rgb=row[1][2], align="left")
    dust(F.PROFIT_TXT, XL + CW / 2, y_n1, s_n, font="num", align="right", pulses=(t1_ten,))
    dust(F.TOTAL_TXT, XL + CW / 2, y_n2, s_n, font="num", rgb=RASP, align="right", pulses=(t1_twenty,))
    A1 = y_n2 + PAD
    boxA = box_of(XL, A0, A1)
    geo["A"] = (A0, A1)

    def a_key(t, k=1.0, rot=-0.3, strength=0.26):
        return frame(t, *boxA, rot=rot, k=k, strength=strength, light=(XL, (A0 + A1) / 2 - 200))

    zA = a_key(0.0)
    a_key(t1_twenty + 0.1, k=1.012, rot=-0.2)
    a_key(E(1) + 0.02, k=1.02, rot=-0.12, strength=0.28)

    # ============================================================ B  SE TAX 15.3% (line 2) + the strip (line 3)
    t2, t3 = L(2), L(3)
    t_self, t_fif = W(2, "self") - 0.05, W(2, "fifteen") - 0.05
    t_twelve, t_soc, t_two3, t_med = W(3, "Twelve") - 0.05, W(3, "Social") - 0.05, W(3, "two") - 0.05, W(3, "Medicare") - 0.05
    B0 = A1 + GAP
    s_b1 = fit(res, "SELF-EMPLOYMENT TAX", CW, "dust", 0.0, cap=470)
    y_b1 = B0 + PAD + ch("dust", s_b1)
    dust("SELF-EMPLOYMENT TAX", XL, y_b1, s_b1, t_self, align="center")
    l_irs = [("IRS", 230)]
    s_b2 = fit(res, F.SE_RATE_TXT, CW - tag_w(l_irs) - 200, "num", 0.0, cap=900)
    y_b2 = y_b1 + 230 + ch("num", s_b2)
    dust(F.SE_RATE_TXT, XL - CW / 2, y_b2, s_b2, t_fif, font="num", align="left", hit=0.25)
    tag(l_irs, XL + CW / 2, y_b2 - ch("num", s_b2) * 0.5 - tag_h(l_irs) / 2, t_fif + 0.3, align="right", rot=3.0)
    y_st = y_b2 + 300
    st_h = 430.0
    strip = add(Strip(XL - CW / 2, y_st, CW, st_h, F.SS_RATE / F.SE_RATE, t_twelve - 0.25, dur_cut=0.42))
    xc = strip.cut_x()
    y_t1 = y_st + st_h + 190
    l_ss = [(F.SS_TXT, 300), ("SOCIAL SECURITY", 230)]
    tag(l_ss, XL - CW / 2 + 40, y_t1, t_twelve + 0.2, align="left", rot=-1.5,
        string_to=((XL - CW / 2 + xc) / 2, y_st + st_h - 40), q={0: t_twelve + 0.2})
    l_md = [(F.MED_TXT, 300), ("MEDICARE", 230)]
    y_t2 = y_t1 + tag_h(l_ss) + 60
    tag(l_md, XL + CW / 2, y_t2, t_two3, align="right", rot=2.0,
        string_to=(xc + strip.sep + (XL + CW / 2 - xc) / 2, y_st + st_h - 40))
    B1 = max(y_t1 + tag_h(l_ss), y_t2 + tag_h(l_md)) + PAD
    boxB = box_of(XL, B0, B1)
    geo["B"] = (B0, B1)
    boxBtop = (XL - BW / 2 - 40, B0 - 140, XL + BW / 2 + 40, y_st + st_h + 160)
    frame(t2 + 0.12, *boxBtop, rot=0.25, strength=0.32, zmax=1.0)
    frame(t_fif + 0.3, *boxBtop, rot=0.15, k=1.012, strength=0.34, zmax=1.0, light=(XL, y_b2 - 300))
    frame(E(2) + 0.05, *boxBtop, rot=0.12, k=1.018, strength=0.34, zmax=1.0, light=(XL, y_b2 - 300))
    frame(t3 + 0.05, *boxB, rot=0.1, k=1.0, strength=0.32, light=(XL, y_st + 300))
    frame(E(3) + 0.08, *boxB, rot=0.05, k=1.01, strength=0.32, light=(XL, y_t1 + 300))

    # ============================================================ C  THE RECIPE CARD (line 4)
    t4 = L(4)
    t_charged, t_nin, t_prof4 = W(4, "charged") - 0.05, W(4, "ninety") - 0.05, W(4, "profit") - 0.05
    C0 = B1 + GAP
    cw_ = CW + 40
    card = add(Recipe(XL - cw_ / 2, C0 + PAD, cw_, "SE TAX: THE METHOD",
                      [("NET PROFIT  " + F.PROFIT_TXT, t_charged, None),
                       ("× " + F.BASE_TXT, t_nin, RASP),
                       ("= " + F.SE_BASE_TXT, t_prof4, None)],
                      foot="IRS SCHEDULE SE, LINE 4a", rot=-0.8, size=235, title_size=220, foot_size=160))
    C1 = C0 + PAD + card.h + PAD
    boxC = box_of(XL, C0, C1)
    geo["C"] = (C0, C1)
    frame(t4 + 0.1, *boxC, rot=-0.2, strength=0.3, zmax=1.0)
    frame(t_prof4 + 0.2, *boxC, rot=-0.1, k=1.03, strength=0.3, zmax=1.0)
    frame(E(4) + 0.08, *boxC, rot=-0.05, k=1.035, strength=0.3, zmax=1.0)

    # ============================================================ D  THE PIE (lines 5-8)
    t5, t6, t7, t8 = L(5), L(6), L(7), L(8)
    t_ten5, t_four5 = W(5, "ten") - 0.05, W(5, "fourteen") - 0.05
    t_inc, t_twelve6, t_nine6 = W(6, "income") - 0.05, W(6, "twelve") - 0.05, W(6, "nine") - 0.05
    t_tog, t_tw7 = W(7, "Together") - 0.05, W(7, "twenty") - 0.05
    t_br8, t_thirty, t_state = W(8, "bracket") - 0.05, W(8, "thirty") - 0.05, W(8, "state") - 0.05
    D0 = C1 + GAP
    # tags above the pie: SE (left), income (right); the pie; then the totals under it
    l_se = [("SE TAX", 230), (F.SE_TAX_TXT, 340, RASP), (F.F_SE_TXT.replace(" " + F.SE_TAX_TXT, ""), 180)]
    l_in = [("INCOME TAX", 230), (F.INCOME_TXT, 340, RASP), (F.BRACKET_TXT + " BRACKET", 200),
            ("AFTER ½ SE TAX", 165), ("AND " + F.QBI_TXT + " QBI", 165), ("DEDUCTIONS", 165)]
    assert tag_w(l_se) + tag_w(l_in) + 120 <= CW, (tag_w(l_se), tag_w(l_in))
    h_tags = max(tag_h(l_se), tag_h(l_in))
    y_tags = D0 + PAD
    RD = 1250.0
    cyD = y_tags + h_tags + 380 + RD
    wSE = dict(a0=a_s, a1=0.0, t_cut=t_ten5 + 0.1, dur_cut=0.35, t_move=t_four5, move=0.2 * RD, dur=0.5,
               scores=(a_ss,), outline_t=t_tog, outline_out=t_br8 - 0.3)
    wIN = dict(a0=0.0, a1=a_inc, t_cut=t_inc, dur_cut=0.35, t_move=t_nine6, move=0.2 * RD, dur=0.5, outline_t=t_tog, outline_out=t_br8 - 0.3)
    pieD = add(Pie(XL, cyD, RD, rot=-14.0, wedges=(wSE, wIN)))
    se_xy = pieD.mid_xy(wSE, 0.6)
    in_xy = pieD.mid_xy(wIN, 0.6)
    tag(l_se, XL - CW / 2, y_tags, t5 + 0.2, align="left", rot=-1.5, string_to=se_xy, q={1: t_four5 + 0.05},
        t_out=t8 + 0.05)
    tag(l_in, XL + CW / 2, y_tags, t_inc + 0.05, align="right", rot=1.5, string_to=in_xy, q={1: t_nine6 + 0.05},
        t_out=t8 + 0.05)
    tag([(F.PROFIT_TXT + " = THE PIE", 210)], XL - CW / 2, cyD + RD * 0.62, t5 + 0.15, align="left", rot=-4.0,
        pulses=(t_ten5,))
    # the quarter mark and the 22% bracket's share (piped icing), from the start of the tax slices
    add(WedgeLine(XL, cyD, pieD.rc * 1.2, a_s, a_q, t_in=t_br8 - 0.35, dur=0.3, arc=False, rgb=COCOA, width=34,
                  dash=(70, 40), sound=None))
    qx, qy = polar(XL, cyD, pieD.rc * 1.2, a_q)
    tag([("¼", 320)], qx + 40, qy - 190, t_br8 - 0.1, align="left", rot=4.0, font="dust")
    add(WedgeLine(XL, cyD, pieD.rc * 1.0, a_s, a_22, t_in=t_thirty - 0.3, dur=0.45, fill=0.26, width=30, rgb=RASP,
                  dash=(70, 45)))
    # totals under the pie: ≈$2,305 and ≈23% on one row, then the 22% bracket and state tax
    s_t = min(fit(res, F.TOTAL_TXT, CW * 0.56, "num", 0.0, cap=600), fit(res, F.SHARE_TXT, CW * 0.36, "num", 0.0, cap=600))
    y_tot = cyD + RD + 250 + ch("num", s_t)
    dust(F.TOTAL_TXT, XL - CW / 2, y_tot, s_t, t_tog, font="num", rgb=RASP, align="left", hit=0.2)
    dust(F.SHARE_TXT, XL + CW / 2, y_tot, s_t, t_tw7, font="num", rgb=RASP, align="right", hit=0.25)
    y_tot2 = y_tot + 130
    tag([("TOGETHER", 210)], XL - CW / 2, y_tot2, t_tog + 0.15, align="left", rot=-1.0)
    tag([("OF THE PROFIT", 210)], XL + CW / 2, y_tot2, t_tw7 + 0.2, align="right", rot=1.0)
    y_22 = y_tot2 + tag_h([("X", 210)]) + 190
    l_22 = [(F.BRACKET22_TXT + " BRACKET", 280), (F.SHARE22_TXT, 400, RASP)]
    tag(l_22, XL - CW / 2, y_22, t_br8, align="left", rot=-1.0, q={1: t_thirty + 0.05})
    s_st = 400
    y_st8 = y_22 + tag_h(l_22) + 170 + ch("dust", s_st)
    dust("+ STATE TAX", XL - CW / 2, y_st8, s_st, t_state, align="left")
    D1 = y_st8 + PAD
    geo["D"] = (D0, D1)
    boxD = box_of(XL, D0, D1)
    boxDtop = (XL - BW / 2 - 40, D0 - 60, XL + BW / 2 + 40, cyD + RD + 120)
    boxDbot = (XL - BW / 2 - 40, cyD - RD - 0.2 * RD - 260, XL + BW / 2 + 40, D1 + 80)
    frame(t5 + 0.15, *boxDtop, rot=0.2, strength=0.3, light=(XL, cyD))
    frame(t_four5 + 0.35, *boxDtop, rot=0.1, k=1.015, strength=0.32, light=(XL - 600, cyD - 500))
    frame(t6 + 0.1, *boxDtop, rot=0.0, k=1.02, strength=0.32, light=(XL + 300, cyD - 500))
    frame(t_nine6 + 0.3, *boxDtop, rot=-0.1, k=1.03, strength=0.32, light=(XL + 500, cyD - 500))
    frame(E(6) + 0.08, *boxDtop, rot=-0.12, k=1.032, strength=0.32, light=(XL + 300, cyD - 500))
    frame(t7 + 0.15, *boxD, rot=-0.2, strength=0.3, light=(XL, cyD))
    frame(t_tw7 + 0.3, *boxD, rot=-0.1, k=1.01, strength=0.3, light=(XL, cyD + 400))
    frame(E(7) + 0.05, *boxD, rot=-0.1, k=1.015, strength=0.3, light=(XL, cyD + 400))
    frame(t8 + 0.1, *boxDbot, rot=0.1, strength=0.3, light=(XL, cyD + 300))
    frame(t_state + 0.3, *boxDbot, rot=0.15, k=1.015, strength=0.3, light=(XL, cyD + 600))
    frame(E(8) + 0.1, *boxDbot, rot=0.15, k=1.02, strength=0.3, light=(XL, cyD + 600))

    # ============================================================ right column, top down: G, F, E
    # ------------------------------------------------ G  THE HABIT (line 12)
    t12 = L(12)
    t_adv, t_set, t_quart, t_pay = W(12, "advice") - 0.05, W(12, "Set") - 0.05, W(12, "quarter") - 0.05, W(12, "payment") - 0.05
    G0 = 0.0
    s_g1 = 520
    y_g1 = G0 + PAD + ch("num", 700)
    w_g1 = tw(res, "SET ASIDE", s_g1, "dust", 0.0)
    s_g2 = fit(res, F.QUARTER_TXT, CW - w_g1 - 160, "num", 0.0, cap=760)
    y_g1 = G0 + PAD + ch("num", s_g2)
    dust("SET ASIDE", XR - CW / 2, y_g1, s_g1, t_set, align="left")
    dust(F.QUARTER_TXT, XR + CW / 2, y_g1, s_g2, t_quart, font="num", rgb=RASP, align="right", hit=0.3)
    s_g3 = 300
    y_g3 = y_g1 + 210 + ch("dust", s_g3)
    dust("OF EVERY PAYMENT", XR - CW / 2, y_g3, s_g3, t_pay, align="left", rgb=COCOA_M)
    lid_h = 820.0
    bw_, bh_ = 2700.0, 1850.0
    y_box = y_g3 + 230 + lid_h
    inner_ = min(bw_, bh_) * 0.9
    R_q = inner_ * 0.86 / (BOARD.CRUST_R * 1.01)
    obox = add(OpenBox(XR - bw_ / 2, y_box, bw_, bh_, lid_h, "TAX", 480, t_quart - 0.15, R=R_q, rot=40.0))
    l_chk = [("NOT TAX ADVICE: CHECK IRS.GOV OR A TAX PRO", 190)]
    y_chk = y_box + bh_ + 130
    tag(l_chk, XR, y_chk, t_adv, align="center", rot=-0.8)
    G1 = y_chk + tag_h(l_chk) + PAD
    geo["G"] = (G0, G1)
    boxG = box_of(XR, G0, G1)

    # ------------------------------------------------ F  ESTIMATED TAX (lines 10-11)
    t10, t11 = L(10), L(11)
    t_thou, t_est, t_four10, t_times, t_year = (W(10, "thousand") - 0.05, W(10, "estimated") - 0.05, W(10, "four") - 0.05,
                                                W(10, "times") - 0.05, W(10, "year") - 0.05)
    t_last, t_jan, t_27 = W(11, "last") - 0.05, W(11, "January") - 0.05, W(11, "twenty", 2) - 0.05
    F0 = G1 + GAP
    l_owe = [("IF YOU EXPECT TO OWE", 220)]
    tag(l_owe, XR - CW / 2, F0 + PAD, t10 + 0.1, align="left", rot=-1.5, t_out=t11 - 0.25)
    s_f1 = fit(res, F.EST_TXT + "+", CW * 0.86, "num", 0.0, cap=760)
    y_f1 = F0 + PAD + tag_h(l_owe) + 170 + ch("num", s_f1)
    dust(F.EST_TXT + "+", XR - CW / 2, y_f1, s_f1, t_thou, font="num", align="left", hit=0.25, t_out=t11 - 0.25,
         q_from=t10 + 0.05)
    s_f2 = fit(res, "ESTIMATED TAX", CW * 0.9, "dust", 0.0, cap=500)
    y_f2 = y_f1 + 230 + ch("dust", s_f2)
    dust("ESTIMATED TAX", XR - CW / 2, y_f2, s_f2, t_est, align="left", t_out=t11 - 0.25)
    bw2, bh2, bgap = 1500.0, 1180.0, 100.0
    y_bx = y_f2 + 300
    bxs = []
    tb = [t_four10, t_four10 + 0.2, t_times, t_year]
    for k, (d, yr) in enumerate(F.DUE_DATES_2026):
        bx = XR - CW / 2 + (k % 2) * (bw2 + bgap)
        by = y_bx + (k // 2) * (bh2 + bgap)
        last = k == 3
        bxs.append(add(Box(bx, by, bw2, bh2, [(d, 330), (str(yr), 230)], t_in=tb[k] + (0.0 if k != 1 else 0.0),
                           veil_t=None if last else t11 + 0.1,
                           seal_t=t_last if last else None, seal=[("LAST", 150), ("FOR 2026", 110)] if last else None,
                           pulses=(t_jan, t_27) if last else ())))
    y_fb = y_bx + 2 * bh2 + bgap + 160
    l_4 = [("4 PAYMENTS · FORM 1040-ES", 210)]
    tag(l_4, XR - CW / 2, y_fb, t_year + 0.15, align="left", rot=0.5, t_out=t11 - 0.25)
    F1 = y_fb + tag_h(l_4) + PAD
    geo["F"] = (F0, F1)
    boxF = box_of(XR, F0, F1)
    b4 = bxs[3]
    b2 = bxs[1]
    boxF4 = (b2.x - 420, b2.y - 160, b4.x + b4.w + 200, b4.y + b4.h + 200)

    # ------------------------------------------------ E  $400+ (line 9)
    t9 = L(9)
    t_four9, t_sched = W(9, "four") - 0.05, W(9, "Schedule") - 0.05
    E0 = F1 + GAP
    s_e1 = fit(res, F.THRESH_TXT + "+", CW * 0.8, "num", 0.0, cap=900)
    y_e1 = E0 + PAD + ch("num", s_e1)
    dust(F.THRESH_TXT + "+", XR, y_e1, s_e1, t_four9, font="num", align="center", hit=0.25, q_from=t9 + 0.05)
    l_net = [("NET EARNINGS FROM SELF-EMPLOYMENT", 200), ("IN A YEAR", 200)]
    tag(l_net, XR, y_e1 + 170, t9 + 0.1, align="center", rot=1.0)
    y_e2 = y_e1 + 170 + tag_h(l_net)
    fw_, fh_ = CW, 1700.0
    y_form = y_e2 + 260
    form = add(FormSE(XR - fw_ / 2, y_form, fw_, fh_, t_sched - 0.1, t_ring=t_sched + 0.35, rot=-1.2))
    l_dr = [("DRAWING, NOT THE REAL FORM", 170)]
    tag(l_dr, XR + CW / 2, y_form + fh_ + 120, t_sched + 0.2, align="right", rot=-1.0)
    E1 = y_form + fh_ + 120 + tag_h(l_dr) + PAD
    geo["E"] = (E0, E1)
    boxE = box_of(XR, E0, E1)

    # ------------------------------------------------ camera: E, F, G
    frame(t9 + 0.2, *boxE, rot=-0.2, strength=0.3)
    frame(t_sched + 0.4, *boxE, rot=-0.1, k=1.015, strength=0.32, light=(XR, y_form + fh_ * 0.3))
    frame(E(9) + 0.08, *boxE, rot=-0.05, k=1.025, strength=0.32, light=(XR, y_form + fh_ * 0.3))
    boxFtop = (XR - BW / 2 - 40, F0 - 140, XR + BW / 2 + 40, y_f2 + 260)
    frame(t10 + 0.2, *boxFtop, rot=0.2, strength=0.3, zmax=1.0, light=(XR, y_f1))
    frame(t_est + 0.1, *boxFtop, rot=0.12, k=1.012, strength=0.3, zmax=1.0, light=(XR, y_f2))
    frame(t_four10 + 0.35, *boxF, rot=0.15, strength=0.28)
    frame(t_year + 0.3, *boxF, rot=0.1, k=1.012, strength=0.3, light=(XR, y_bx + bh2))
    frame(E(10) + 0.08, *boxF, rot=0.08, k=1.016, strength=0.3, light=(XR, y_bx + bh2))
    frame(t11 + 0.35, *boxF4, rot=-0.15, strength=0.4, zmax=1.15, light=(b4.x + b4.w / 2, b4.y + b4.h / 2))
    frame(E(11) + 0.05, *boxF4, rot=-0.05, k=1.03, strength=0.44, zmax=1.15, light=(b4.x + b4.w / 2, b4.y + b4.h / 2))
    frame(t12 + 0.15, *boxG, rot=0.2, strength=0.28)
    frame(t_quart + 0.35, *boxG, rot=0.1, k=1.012, strength=0.3)

    # ============================================================ the loop: left onto the frame-0 key of A
    hold0 = math.ceil((dur - 0.6) * 30) / 30
    t_A = hold0 - 0.06
    t_back = t_A - 0.62
    frame(t_back, *boxG, rot=0.05, k=1.02, strength=0.3)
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
    assert t_A < hold[0] - 0.05 and t_back > t_pay + 0.15, ("no room for the loop hold", t_back, t_A, hold[0], t_pay)
    for th in hold:
        w1 = wob(th)
        film.cam_keys.append((th, k0[1] + (w0[0] - w1[0]) / k0[3], k0[2] + (w0[1] - w1[1]) / k0[3], k0[3], k0[4] + w0[2] - w1[2]))
    f0 = [f for f in film.focus_keys if f[0] == 0.0][0]
    film.focus(dur - 0.6, *f0[1:])
    film.focus(dur, *f0[1:])
    film._cam = None
    for th in hold:
        c0_, c1_ = film.camera(0.0), film.camera(th)
        assert max(abs(a - b) for a, b in zip(c0_, c1_)) < 1e-3, (th, c0_, c1_)
    add(Band(film, 0.655, 0.012, top=False))                       # clean from 65.5 % down: the source line and
    add(Band(film, 0.066, 0.016, top=True))                        # the captions sit on the plain bench
    add(Disclaimer(F.DISCLAIMER_TXT))
    cue("whoosh", t_back + 0.2, 0.3)
    cue("whoosh", t9 - 0.2, 0.25)
    film._zA = zA
    film._layout = geo
    film._timing_report = T.report()
    return film
