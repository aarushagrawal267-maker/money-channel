"""186: ARE TIMESHARES WORTH IT? $24,740, THEN $1,550 EVERY YEAR.  Vertical Short (1080x1920) on this film's own
world, THE BEACH AT GOLDEN HOUR: one stretch of rippled golden sand seen from straight above, the sun low on the left,
long shadows to the lower right, the sea at the bottom of the beach. Big words are drawn deep into the sand (damp dark
grooves, a shadowed upper wall, a sunlit rim, heaped sand round them); small print is on white resort keycards and
paper cards held down by shells. Beach towels are the bars: turquoise for the price, coral for the fees. A holiday
snapshot (CC BY 2.0) lies on the sand like a print. No logo, no resort, no company. Every figure comes from facts.py
and lands whole on its spoken word (before it: a dashed box raked in the sand; never a rolling number).

  TRUE SCALE  The two towels share one scale: the turquoise price towel is $24,740 long; the coral fee towel grows one
              stripe per year, each stripe $1,550 long (line 2: one stripe; line 5: ten stripes = $15,500, 62.7% of
              the price towel). The five series towels (2021-2025) share a second scale from $0.
  Layout (x right, y down, world px): left column x -4400..-1000, right column x +1000..+4400.
      A  HOOK    left, top: ARE TIMESHARES WORTH IT? / the price towel $24,740 / the fee towel   1, 2, 5, 6, 13
      B  SOURCE  left, below: ARDA and its keycard; five series towels 2021..2025                  3, 4
      D  TWIST   right, top: 52 raked squares (one lit week), the snapshot, envelopes every year   7, 8
      E  EXIT    right, below: GETTING OUT?, a FOR SALE sign lying flat, the FTC's words on cards  9, 10, 11
      F  LESSON  left, near the sea: CHECK FIRST, two ticks, a purchase agreement (illustration)    12
Camera: A (frame 0) -> down to B -> back up to A (the towels grow) -> right to D -> down to E -> across to F by the sea
-> the long glide up the beach back to A; the last 0.5 s holds it frame by frame (handheld wobble cancelled), so the
last frame is the first. The sea's swash is periodic over the film's length.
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
BG = (40, 30, 20)
SAND = (224, 188, 138)
GROOVE_D = (88, 58, 34)            # the shadowed upper wall of a groove
GROOVE_F = (140, 102, 64)          # the damp floor of a groove
RIM = (255, 244, 214)              # the sunlit lower rim
RIDGE = (250, 228, 188)            # sand heaped round the writing
SHADOW = (92, 58, 26)              # shadows on sand are warm
INK = (30, 30, 40)
INK_M = (104, 100, 98)
WHITE = (252, 250, 244)
TURQ, TURQ_L, TURQ_D = (0, 158, 170), (70, 196, 200), (0, 104, 122)
CORAL, CORAL_L, CORAL_D = (234, 92, 68), (246, 146, 112), (178, 56, 40)
NAVY = (24, 42, 72)
RED = (204, 44, 36)
DIM = (30, 20, 12)
XL, XR = BOARD.XL, BOARD.XR
CW = 3400.0
X0L, X1L = XL - CW / 2, XL + CW / 2
X0R, X1R = XR - CW / 2, XR + CW / 2

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.085, 0.632
LEFT_F, RIGHT_F = 0.068, 0.865
DUR = 45.0
LX, LY = 0.62, 0.42                # the sun's direction on the ground (shadows fall this way, per unit of height)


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


def soft_shadow(c, res, r, a, height=40.0, grow=0.06):
    """A soft shadow of a flat thing lying height world px above the sand, cast down-right by the low sun."""
    p = skia.Paint(AntiAlias=True)
    p.setAlphaf(max(0.0, min(1.0, a)))
    p.setColorFilter(skia.ColorFilters.Blend(col(SHADOW), skia.BlendMode.kSrcIn))
    g = max(r.width(), r.height()) * grow + height * 0.5
    c.drawImageRect(tex(res, "rshadow", 256), r.makeOffset(height * LX, height * LY).makeOutset(g * 0.6, g),
                    SAMPLING, p)


def modulate(c, res, name, full, rect, tw_, a=1.0, ox=0.0, oy=0.0):
    """Multiply what is already in the current layer by a texture (alpha kept): terry on a towel, grain on paper.
    The tiles are laid in a layer of their own first (their overlaps would multiply twice and show the seams), and
    the layer is then multiplied in, clipped to rect. a = 1 only."""
    m = skia.Paint()
    m.setBlendMode(skia.BlendMode.kModulate)
    c.save()
    c.clipRect(rect)
    c.saveLayer(rect, m)
    tile_rect(c, tex(res, name, full), rect, tw_, None, ox=ox, oy=oy, pad=pad_px(res))
    c.restore()
    c.restore()


class It(Item):
    """Item with AWAY windows: away = [(t_leave, t_back), ...]: hidden from t_leave (a 0.3 s fade) until t_back (a
    0.35 s fade back in; None = for good). (-10, t) = hidden until t."""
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


# ------------------------------------------------------------------ the beach
WORLDR = skia.Rect.MakeLTRB(*BOARD.WORLD)
SAND_OX, SAND_OY = -173.0, -91.0


def ground(c, res, v):
    c.drawRect(v, paint(SAND, 1.0))
    r = skia.Rect(v.left(), v.top(), v.right(), v.bottom())
    if r.intersect(skia.Rect.MakeLTRB(WORLDR.left(), WORLDR.top(), WORLDR.right(), BOARD.WET_Y + 900)):
        c.save()
        c.clipRect(r)
        tile_rect(c, tex(res, "sand", 1536), r, BOARD.SAND_TILE, None, ox=SAND_OX, oy=SAND_OY, pad=pad_px(res))
        c.restore()
    if v.bottom() > BOARD.WET_Y - 600:                  # the wet sand, blending in
        wr = skia.Rect.MakeLTRB(v.left(), max(v.top(), BOARD.WET_Y - 600), v.right(), v.bottom())
        c.saveLayer(wr, None)
        tile_rect(c, tex(res, "wet", 1024), wr, 1600.0, None, ox=31.0, oy=17.0, pad=pad_px(res))
        mk = lin(0, BOARD.WET_Y - 600, 0, BOARD.WET_Y + 500, [(0, 0, 0, 0), (0, 0, 0, 255)])
        mk.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(wr, mk)
        c.restore()
    # the light: warm and bright toward the sun (upper left of the world), a touch deeper down the beach
    gp = lin(-9000, -9000, 9000, 26000, [(255, 236, 196, 40), (255, 220, 170, 0), (120, 70, 40, 46)], [0.0, 0.45, 1.0])
    c.drawRect(v, gp)


class Ground(Item):
    z = -100

    def __init__(self):
        super().__init__(-5.0, None, None, False)

    def draw(self, c, res, t):
        ground(c, res, res.view)


class Sea(Item):
    """The sea at the bottom of the beach: water (shallow turquoise to deep), a foam line that runs up and back
    (period = the film's length / n), the wet sheen it leaves, sun glints."""
    z = -90

    def __init__(self, period):
        super().__init__(-5.0, None, None, False)
        self.period = period

    def bounds(self, res):
        return skia.Rect.MakeLTRB(WORLDR.left(), BOARD.SEA_Y - 1400, WORLDR.right(), WORLDR.bottom())

    def edge(self, x, t, lift=0.0):
        ph = 2 * math.pi * t / self.period
        run = 260 * math.sin(ph) + lift
        return (BOARD.SEA_Y - run + 90 * math.sin(x / 900.0 + ph * 0.5) + 60 * math.sin(x / 370.0 + 1.7)
                + 35 * math.sin(x / 150.0 + ph))

    def draw(self, c, res, t):
        v = res.view
        if v.bottom() < BOARD.SEA_Y - 700:
            return
        x0, x1 = max(v.left(), WORLDR.left()) - 100, min(v.right(), WORLDR.right()) + 100
        n = 90
        xs = [x0 + (x1 - x0) * i / n for i in range(n + 1)]
        # the sheen the last wash left (darker, glossy sand above the foam)
        sh = skia.Path()
        sh.moveTo(xs[0], self.edge(xs[0], t, 380))
        for x in xs[1:]:
            sh.lineTo(x, self.edge(x, t, 380))
        for x in reversed(xs):
            sh.lineTo(x, self.edge(x, t) + 10)
        sh.close()
        c.drawPath(sh, paint((120, 92, 62), 0.28, blur=60))
        # water
        wp = skia.Path()
        wp.moveTo(xs[0], self.edge(xs[0], t))
        for x in xs[1:]:
            wp.lineTo(x, self.edge(x, t))
        wp.lineTo(x1, WORLDR.bottom())
        wp.lineTo(x0, WORLDR.bottom())
        wp.close()
        c.drawPath(wp, lin(0, BOARD.SEA_Y - 300, 0, BOARD.SEA_Y + 4500,
                           [(150, 214, 200), (70, 176, 184), (26, 120, 150), (14, 74, 112)], [0.0, 0.12, 0.45, 1.0]))
        c.save()
        c.clipPath(wp, doAntiAlias=True)
        # swell lines and glints
        for k in range(14):
            yk = BOARD.SEA_Y + 500 + k * 320 + 60 * math.sin(t * 0.7 + k)
            c.drawLine(x0, yk, x1, yk + 40 * math.sin(k), paint((220, 240, 236), 0.10, stroke=26, blur=20))
        for k in range(70):
            gx = x0 + (x1 - x0) * (0.5 + 0.5 * jit(3, k))
            gy = BOARD.SEA_Y + 300 + 4200 * (0.5 + 0.5 * jit(4, k))
            tw = 0.5 + 0.5 * math.sin(t * (2.0 + jit(5, k)) + k)
            c.drawCircle(gx, gy, 18 + 10 * tw, paint((255, 246, 214), 0.5 * tw, blur=8))
        c.restore()
        # the foam: a lacy band along the edge
        fp = skia.Path()
        fp.moveTo(xs[0], self.edge(xs[0], t) - 30)
        for x in xs[1:]:
            fp.lineTo(x, self.edge(x, t) - 30)
        for x in reversed(xs):
            fp.lineTo(x, self.edge(x, t) + 220 + 60 * math.sin(x / 500.0 + t))
        fp.close()
        fr = fp.computeTightBounds()
        c.saveLayer(fr.makeOutset(20, 20), None)
        c.drawPath(fp, paint((250, 250, 244), 0.92, blur=14))
        modulate(c, res, "foam", 512, fr, 900.0, 1.0, ox=17.0 + 80 * t, oy=11.0)
        c.restore()
        ep = skia.Path()
        ep.moveTo(xs[0], self.edge(xs[0], t) - 20)
        for x in xs[1:]:
            ep.lineTo(x, self.edge(x, t) - 20)
        c.drawPath(ep, paint((255, 255, 250), 0.85, stroke=22, blur=6))


# ------------------------------------------------------------------ type: sand, print, ink
INKS = {"ink": INK, "inkm": INK_M, "white": WHITE, "red": RED, "navy": NAVY, "coral": CORAL_D, "turq": TURQ_D}


def _text_rect(text, size, font, x, y, track, align):
    w = mw(text, size, font, track)
    x0 = x - w / 2 if align == "center" else x - w if align == "right" else x
    return skia.Rect.MakeLTRB(x0 - size * 0.3, y - size * 1.05, x0 + w + size * 0.3, y + size * 0.35), x0, w


def draw_sand(c, res, text, x, y, size, font, a, track=0.0, align="left", depth=1.0):
    """Writing drawn deep into the sand: heaped sand round it, the sunlit lower rim, the shadowed upper wall, the
    damp floor. depth < 1 for smaller, shallower writing (a darker floor keeps it legible)."""
    r, x0, w = _text_rect(text, size, font, x, y, track, align)
    o = max(3.0, size * 0.024)
    s = max(4.0, size * 0.05)
    dtext(c, res, text, x, y, size, font, paint(RIDGE, 0.45 * a, stroke=size * 0.09, blur=size * 0.045), track, align)
    dtext(c, res, text, x + o, y + o, size, font, paint(RIM, 0.85 * a), track, align)
    c.saveLayer(r.makeOutset(s, s), None)
    dtext(c, res, text, x, y, size, font, paint(GROOVE_D, a), track, align)
    fp = paint(mix(GROOVE_D, GROOVE_F, 0.55 + 0.45 * depth), a, blur=max(1.0, size * 0.012))
    fp.setBlendMode(skia.BlendMode.kSrcATop)
    dtext(c, res, text, x + s * 0.9, y + s * 1.15, size, font, fp, track, align)
    c.restore()


def sand_path(c, path, width, a, depth=1.0):
    """A stroke drawn into the sand with a finger (same layers as the writing)."""
    o, s = max(3.0, width * 0.24), max(4.0, width * 0.42)
    c.drawPath(path, paint(RIDGE, 0.45 * a, stroke=width * 1.9, blur=width * 0.45))
    p2 = skia.Path(path)
    p2.offset(o, o)
    c.drawPath(p2, paint(RIM, 0.85 * a, stroke=width))
    b = path.computeTightBounds().makeOutset(width * 2, width * 2)
    c.saveLayer(b, None)
    c.drawPath(path, paint(GROOVE_D, a, stroke=width))
    p3 = skia.Path(path)
    p3.offset(s * 0.9, s * 1.15)
    fp = paint(mix(GROOVE_D, GROOVE_F, 0.55 + 0.45 * depth), a, stroke=width)
    fp.setBlendMode(skia.BlendMode.kSrcATop)
    c.drawPath(p3, fp)
    c.restore()


def draw_type(c, res, text, x, y, size, font, kind, a, track=0.0, align="left", rgb=None):
    if kind == "sand":
        draw_sand(c, res, text, x, y, size, font, a, track, align)
    elif kind == "sands":
        draw_sand(c, res, text, x, y, size, font, a, track, align, depth=0.3)
    else:
        dtext(c, res, text, x, y, size, font, paint(rgb or INKS[kind], 0.95 * a), track, align)


def draw_row(c, res, row, x, y, a, t):
    """One row. t (lands): before it nothing (or ph: a dashed box raked in the sand where it will go); never a
    rolling number. wipe: drawn on from the left (figures whole words at a time); no wipe: lands whole, a hair large,
    settling. t_off fades a row out."""
    text, size = row["text"], row["size"]
    kind = row.get("kind", "sand")
    font = row.get("font", "sand")
    track = row.get("track", 0.0)
    align = row.get("align", "center")
    if row.get("max_w"):
        size = min(size, fit(text, row["max_w"], font, track))
    tl = row.get("t")
    back = row.get("back")
    if row.get("t_off") is not None and t >= row["t_off"] + 0.3 and (back is None or t < back):
        return
    r, x0, w = _text_rect(text, size, font, x, y, track, align)
    ch = cap(font) * size
    if tl is not None and t < tl:
        if row.get("ph") and (row.get("ph_t") is None or t >= row["ph_t"]):
            pa = ramp(t, row["ph_t"], 0.2) if row.get("ph_t") is not None else 1.0
            rr = skia.Rect.MakeLTRB(x0 - size * 0.08, y - ch - size * 0.1, x0 + w + size * 0.08, y + size * 0.1)
            pth = skia.Path()
            dash, gap = size * 0.16, size * 0.11
            per = 2 * (rr.width() + rr.height())
            n = max(4, int(per / (dash + gap)))
            step = per / n
            for k in range(n):
                s0, s1 = k * step, k * step + step * dash / (dash + gap)
                pts = [_perim(rr, s0), _perim(rr, (s0 + s1) / 2), _perim(rr, s1)]
                pth.moveTo(*pts[0])
                pth.lineTo(*pts[1])
                pth.lineTo(*pts[2])
            sand_path(c, pth, max(8.0, size * 0.035), a * pa * 0.8, depth=0.5)
        return
    u = 1.0 if tl is None else ease_out_cubic(ramp(t, tl, 0.12))
    if row.get("t_off") is not None:
        u *= 1 - ramp(t, row["t_off"], 0.25) if (back is None or t < back) else ramp(t, back, 0.35)
    aa = a * u * row.get("alpha", 1.0)
    if aa <= 0.01:
        return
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
    draw_type(c, res, text, x, y, size, font, kind, aa, track, align, row.get("rgb"))
    c.restore()


def _perim(r, s):
    """The point s along the perimeter of rect r (clockwise from the top-left corner)."""
    w, h = r.width(), r.height()
    s = s % (2 * (w + h))
    if s < w:
        return r.left() + s, r.top()
    s -= w
    if s < h:
        return r.right(), r.top() + s
    s -= h
    if s < w:
        return r.right() - s, r.bottom()
    s -= w
    return r.left(), r.bottom() - s


class Type(It):
    """Rows of type. (x, y) = the anchor; rows: dict(text, dy (baseline), size, kind, font, t, ph, ph_t, wipe, max_w,
    dx, align, t_off, track)."""
    z = 20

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


class PrintType(Type):
    """Rows printed on a towel or a card: drawn over them (z 40)."""
    z = 40


# ------------------------------------------------------------------ towels
def towel_body(c, res, r, a, base, bands=(), fringe=True, seed=1, height=30.0):
    """A beach towel lying flat: a soft shadow down-right, the cloth (base + bands (x0, x1, rgb) in world px from
    r.left()), terry texture, a few soft wrinkles, fringe on the short ends."""
    soft_shadow(c, res, r, 0.42 * a, height=height, grow=0.03)
    c.saveLayer(r.makeOutset(40, 40), None)
    rr = skia.RRect.MakeRectXY(r, 18, 18)
    c.drawRRect(rr, paint(base, a))
    c.save()
    c.clipRRect(rr, doAntiAlias=True)
    for (b0, b1, rgb) in bands:
        c.drawRect(skia.Rect.MakeLTRB(r.left() + b0, r.top(), r.left() + b1, r.bottom()), paint(rgb, a))
    # wrinkles: soft light and dark bands across the cloth
    for k in range(3):
        wx = r.left() + r.width() * (0.2 + 0.3 * k + 0.05 * jit(seed, k))
        c.drawLine(wx, r.top(), wx + 120 * jit(seed + 1, k), r.bottom(),
                   paint((0, 0, 0), 0.07 * a, stroke=90, blur=60))
        c.drawLine(wx + 70, r.top(), wx + 70 + 120 * jit(seed + 1, k), r.bottom(),
                   paint((255, 255, 255), 0.06 * a, stroke=50, blur=40))
    # the sun on the cloth: warm toward the upper left, a little shade toward the lower right
    c.drawRect(r, lin(r.left(), r.top(), r.right(), r.bottom(), [(255, 240, 210, 40), (0, 0, 0, 0), (60, 30, 10, 40)]))
    c.restore()
    modulate(c, res, "terry", 512, r.makeOutset(4, 4), 520.0, 1.0, ox=r.left(), oy=r.top())
    c.restore()
    c.drawRRect(rr, paint((0, 0, 0), 0.10 * a, stroke=8))
    if fringe:
        fp = paint(mix(base, WHITE, 0.55), 0.85 * a, stroke=7)
        for side in (r.left(), r.right()):
            d = -1 if side == r.left() else 1
            yy = r.top() + 30
            k = 0
            while yy < r.bottom() - 20:
                ln = 60 + 20 * jit(seed + 7, k)
                c.drawLine(side, yy, side + d * ln, yy + 8 * jit(seed + 9, k), fp)
                yy += 38
                k += 1


def towel_print(c, res, text, x, y, size, font, a, r, align="center", track=0.0, rgb=WHITE):
    """White print on the cloth (the terry shows through it)."""
    tr, x0, w = _text_rect(text, size, font, x, y, track, align)
    c.saveLayer(tr, None)
    dtext(c, res, text, x + size * 0.012, y + size * 0.02, size, font, paint((0, 0, 0), 0.18 * a, blur=size * 0.01),
          track, align)
    dtext(c, res, text, x, y, size, font, paint(rgb, 0.97 * a), track, align)
    modulate(c, res, "terry", 512, tr, 520.0, 1.0, ox=r.left(), oy=r.top())
    c.restore()


class PriceTowel(It):
    """The turquoise price towel, PRICE long on the film's one scale; the price printed across it."""
    z = 30

    def __init__(self, x0, y0, length, h, text, size, t_in=-5.0):
        super().__init__(t_in, None, None, False)
        self.r = skia.Rect.MakeLTRB(x0, y0, x0 + length, y0 + h)
        self.text, self.size = text, size

    def bounds(self, res):
        return self.r.makeOutset(400, 400)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.3)
        if a <= 0.01:
            return
        r = self.r
        L = r.width()
        bands = [(140, 260, WHITE), (300, 330, NAVY), (L - 330, L - 300, NAVY), (L - 260, L - 140, WHITE)]
        towel_body(c, res, r, a, TURQ, bands, seed=3)
        ty = r.centerY() + cap("sandb") * self.size / 2
        towel_print(c, res, self.text, r.centerX(), ty, self.size, "sandb", a, r)


class FeeTowel(It):
    """The coral fee towel, unrolling one stripe per year (each stripe = one year's fee on the film's one scale):
    stripes = [t_k]; a rolled end rides the edge while it grows; numbers 1..n on the stripes; print = (text, size, t)
    across it once grown."""
    z = 30

    def __init__(self, x0, y0, sw, h, stripes, prints=(), t_in=-5.0, nums_t=None):
        super().__init__(t_in, None, None, False)
        self.x0, self.y0, self.sw, self.h, self.stripes, self.prints = x0, y0, sw, h, list(stripes), list(prints)
        self.nums_t = nums_t

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 400, self.y0 - 400, self.x0 + self.sw * len(self.stripes) + 600,
                                  self.y0 + self.h + 400)

    def length(self, t):
        n = 0.0
        for tk in self.stripes:
            if t >= tk:
                n += ease_out_cubic(ramp(t, tk, 0.14))
        return n * self.sw

    def draw(self, c, res, t):
        a = self.fade(t)
        L = self.length(t)
        if a <= 0.01 or L < 2:
            return
        r = skia.Rect.MakeLTRB(self.x0, self.y0, self.x0 + L, self.y0 + self.h)
        n = len(self.stripes)
        bands = []
        for k in range(n):
            b0, b1 = k * self.sw, (k + 1) * self.sw
            bands.append((b0, b1, CORAL if k % 2 == 0 else CORAL_L))
            bands.append((b1 - 5, b1 + 5, WHITE))
        towel_body(c, res, r, a, CORAL, bands, fringe=False, seed=5)
        fp = paint(mix(CORAL, WHITE, 0.55), 0.85 * a, stroke=7)              # fringe on the fixed end
        yy, k = r.top() + 30, 0
        while yy < r.bottom() - 20:
            c.drawLine(r.left(), yy, r.left() - 60 - 20 * jit(12, k), yy + 8 * jit(13, k), fp)
            yy += 38
            k += 1
        if self.nums_t is not None and t >= self.nums_t:                     # the year numbers on the stripes
            na = a * ramp(t, self.nums_t, 0.2)
            for k in range(n):
                if t < self.stripes[k] + 0.08:
                    continue
                sx = self.x0 + (k + 0.5) * self.sw
                if sx > self.x0 + L - 20:
                    continue
                ns = 118.0
                towel_print(c, res, str(k + 1), sx, r.top() + 60 + cap("sandb") * ns, ns, "sandb", na * 0.9, r)
        for (text, size, tp) in self.prints:
            if t >= tp:
                pa = a * ease_out_cubic(ramp(t, tp, 0.14))
                kk = 1.0 + 0.05 * (1 - ramp(t, tp, 0.2))
                cx_, cy_ = self.x0 + n * self.sw / 2, r.centerY() + 40
                c.save()
                c.translate(cx_, cy_)
                c.scale(kk, kk)
                c.translate(-cx_, -cy_)
                towel_print(c, res, text, cx_, cy_ + cap("sandb") * size / 2, size, "sandb", pa, r)
                c.restore()
        growing = any(tk <= t < tk + 0.14 for tk in self.stripes) or L < self.sw * 0.99
        last = max([tk for tk in self.stripes if tk <= t] or [0.0])
        ra = 1.0 if growing else 1 - ramp(t, last + 0.14, 0.25)
        if ra > 0.01 and t < self.stripes[-1] + 0.5:                         # the rolled end
            xe = self.x0 + L
            rr = skia.Rect.MakeLTRB(xe - 40, self.y0 - 26, xe + 110, self.y0 + self.h + 26)
            c.drawRRect(skia.RRect.MakeRectXY(rr.makeOffset(50, 30), 70, 70), paint(SHADOW, 0.35 * a * ra, blur=30))
            c.drawRRect(skia.RRect.MakeRectXY(rr, 70, 70), lin(rr.left(), 0, rr.right(), 0,
                                                              [CORAL_L, CORAL, CORAL_D], [0.0, 0.5, 1.0]))
            c.drawRRect(skia.RRect.MakeRectXY(rr, 70, 70), paint((0, 0, 0), 0.15 * a * ra, stroke=6))


class BarTowel(It):
    """One series towel: a coral bar from x0 (= $0) that rolls out to `length` at t (dur), its value printed in
    white at its right end once it lands (never a rolling number); hot = brighter, with a white edge."""
    z = 30

    def __init__(self, x0, y0, length, h, value, t, dur=0.28, hot=False, size=210.0, t_label=None):
        super().__init__(t - 0.05, None, None, False)
        self.x0, self.y0, self.L, self.h, self.value, self.t, self.dur, self.hot = x0, y0, length, h, value, t, dur, hot
        self.size = size
        self.t_label = max(t + dur, t_label if t_label is not None else t + dur)    # a spoken value waits for its word

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.y0 - 300, self.x0 + self.L + 400, self.y0 + self.h + 300)

    def draw(self, c, res, t):
        a = self.fade(t)
        k = ease_in_out(ramp(t, self.t, self.dur))
        if a <= 0.01 or k <= 0.001:
            return
        r = skia.Rect.MakeLTRB(self.x0, self.y0, self.x0 + self.L * k, self.y0 + self.h)
        base = CORAL if self.hot else mix(CORAL, SAND, 0.18)
        towel_body(c, res, r, a, base, [(90, 130, WHITE)] if self.L * k > 200 else [], fringe=False, seed=int(self.L),
                   height=24.0)
        if k >= 0.999 and t >= self.t_label:
            va = a * ease_out_cubic(ramp(t, self.t_label, 0.12))
            towel_print(c, res, self.value, r.right() - 60, r.centerY() + cap("sandb") * self.size / 2, self.size,
                        "sandb", va, r, align="right")


# ------------------------------------------------------------------ cards, keycards, envelopes, props
def shell(c, x, y, s, a, rot=0.0, rgb=(246, 228, 214)):
    """A small scallop shell (a weight on a card)."""
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.drawOval(skia.Rect.MakeLTRB(-s * 0.55 + s * 0.25, -s * 0.5 + s * 0.2, s * 0.55 + s * 0.25, s * 0.5 + s * 0.2),
               paint(SHADOW, 0.45 * a, blur=s * 0.15))
    p = skia.Path()
    p.moveTo(0, s * 0.45)
    for i in range(0, 11):
        ang = math.radians(200 + 14 * i)
        rr = s * (0.55 + 0.04 * (i % 2))
        p.lineTo(rr * math.cos(ang), rr * math.sin(ang) + s * 0.1)
    p.close()
    c.drawPath(p, rad(-s * 0.15, -s * 0.2, s, [(255, 246, 236), rgb, mix(rgb, (150, 110, 90), 0.5)]))
    for i in range(1, 10):
        ang = math.radians(200 + 14 * i)
        c.drawLine(0, s * 0.42, s * 0.5 * math.cos(ang), s * 0.5 * math.sin(ang) + s * 0.1,
                   paint((170, 130, 110), 0.5 * a, stroke=max(2.0, s * 0.03)))
    c.drawRect(skia.Rect.MakeLTRB(-s * 0.16, s * 0.38, s * 0.16, s * 0.52), paint(mix(rgb, (150, 110, 90), 0.3), a))
    c.restore()


class Keycard(It):
    """A white resort keycard (plastic, rounded, a coral band on the left) lying on the sand, with printed rows:
    (text, size, font, kind, t). (x, y) = centre; w from the text unless given."""
    z = 34

    def __init__(self, x, y, rows, t_in=-5.0, rot=0.0, w=None, pad=110.0, gap=70.0, band=True, align="left"):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.rows, self.rot, self.pad, self.gap, self.band, self.align = x, y, list(rows), rot, pad, gap, \
            band, align
        tw = max(mw(r[0], r[1], r[2], 0.02) for r in self.rows)
        self.bw = 150.0 if band else 0.0
        self.w = w or tw + 2 * pad + self.bw
        self.h = sum(cap(r[2]) * r[1] for r in self.rows) + gap * (len(self.rows) - 1) + 2 * pad * 0.85

    def bounds(self, res):
        r = max(self.w, self.h) * 0.6 + 300
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def cues(self):
        return [("slide", self.t_in + 0.02, 0.18, {})] if self.t_in > 0.2 else []

    def draw(self, c, res, t):
        a = self.fade(t)
        k = 1.0 if self.t_in <= -1 else ease_out_cubic(ramp(t, self.t_in, 0.25))
        if a * k <= 0.01:
            return
        c.save()
        c.translate(self.x + 40 * (1 - k), self.y - 80 * (1 - k))
        c.rotate(self.rot + 3 * (1 - k))
        r = skia.Rect.MakeLTRB(-self.w / 2, -self.h / 2, self.w / 2, self.h / 2)
        rr = skia.RRect.MakeRectXY(r, 70, 70)
        soft_shadow(c, res, r, 0.45 * a * k, height=22.0 + 80 * (1 - k), grow=0.02)
        c.drawRRect(rr, lin(r.left(), r.top(), r.right(), r.bottom(), [(255, 255, 252), (244, 242, 236)]))
        if self.band:
            c.save()
            c.clipRRect(rr, doAntiAlias=True)
            c.drawRect(skia.Rect.MakeLTRB(r.left(), r.top(), r.left() + self.bw * 0.62, r.bottom()), paint(CORAL, a * k))
            c.drawRect(skia.Rect.MakeLTRB(r.left() + self.bw * 0.62, r.top(), r.left() + self.bw * 0.72, r.bottom()),
                       paint(TURQ, a * k))
            c.restore()
        c.drawRRect(rr, paint((0, 0, 0), 0.10 * a * k, stroke=6))
        c.drawRect(skia.Rect.MakeLTRB(r.left() + 60, r.top() + 14, r.right() - 60, r.top() + 30),
                   paint((255, 255, 255), 0.6 * a * k))
        yy = r.top() + self.pad * 0.85
        x_ = r.left() + self.bw + self.pad if self.align == "left" else (r.left() + self.bw + r.right()) / 2
        for (text, size, font, kind, tr) in self.rows:
            yy += cap(font) * size
            if tr is None or t >= tr:
                u = 1.0 if tr is None else ease_out_cubic(ramp(t, tr, 0.15))
                dtext(c, res, text, x_, yy, size, font, paint(INKS[kind], 0.95 * a * k * u), 0.02, self.align)
            yy += self.gap
        c.restore()


class Card(It):
    """A white paper card lying on the sand (a shell on one corner), with printed rows: (text, dy, size, font, kind, t)
    from the card's top-left; footer = a small grey source line."""
    z = 32

    def __init__(self, x, y, w, h, rows, t_in=-5.0, rot=0.0, footer=None, shell_at=(0.93, 0.12), pad=150.0):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.w, self.h, self.rows, self.rot, self.footer, self.shell_at = x, y, w, h, list(rows), rot, \
            footer, shell_at
        self.pad = pad

    def bounds(self, res):
        r = max(self.w, self.h) * 0.6 + 400
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def cues(self):
        return [("slide", self.t_in + 0.03, 0.3, {})] if self.t_in > 0.2 else []

    def draw(self, c, res, t):
        a = self.fade(t)
        k = 1.0 if self.t_in <= -1 else ease_out_cubic(ramp(t, self.t_in, 0.32))
        if a * k <= 0.01:
            return
        lift = 1 - k
        c.save()
        c.translate(self.x + 60 * lift, self.y - 160 * lift)
        c.rotate(self.rot - 4 * lift)
        sc = 1 + 0.05 * lift
        c.scale(sc, sc)
        r = skia.Rect.MakeLTRB(-self.w / 2, -self.h / 2, self.w / 2, self.h / 2)
        soft_shadow(c, res, r, 0.5 * a * k, height=26.0 + 160 * lift, grow=0.02)
        c.saveLayer(r.makeOutset(4, 4), None)
        c.drawRect(r, paint((250, 248, 240), a * k))
        modulate(c, res, "paper", 512, r, 900.0, 1.0, ox=r.left(), oy=r.top())
        c.drawRect(r, lin(r.left(), r.top(), r.right(), r.bottom(), [(255, 244, 220, 30), (0, 0, 0, 0), (80, 50, 20, 26)]))
        c.restore()
        c.drawRect(r, paint((0, 0, 0), 0.08 * a * k, stroke=5))
        x0 = r.left() + self.pad
        for (text, dy, size, font, kind, tr) in self.rows:
            if tr is not None and t < tr:
                continue
            u = 1.0 if tr is None else ease_out_cubic(ramp(t, tr, 0.15))
            dtext(c, res, text, x0, r.top() + dy, size, font, paint(INKS[kind], 0.95 * a * k * u), 0.0, "left")
        if self.footer:
            fs = min(125.0, fit(self.footer, self.w - 2 * self.pad, "lab", 0.04))
            dtext(c, res, self.footer, x0, r.bottom() - self.pad * 0.6, fs, "lab", paint(INK_M, 0.95 * a * k), 0.04)
        if self.shell_at:
            shell(c, r.left() + self.w * self.shell_at[0], r.top() + self.h * self.shell_at[1], 190, a * k, 24.0)
        c.restore()


class Envelopes(It):
    """White bill envelopes dropping onto a fanned pile, one at each t in drops: (dx, dy, rot, t) from (x, y)."""
    z = 33

    def __init__(self, x, y, w, h, drops, rows):
        super().__init__(min(d[3] for d in drops) - 0.4, None, None, False)
        self.x, self.y, self.w, self.h, self.drops, self.rows = x, y, w, h, list(drops), rows

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w * 1.4, self.y - self.h * 2.5, self.x + self.w * 1.4,
                                  self.y + self.h * 1.6)

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        landed = [k for k, d in enumerate(self.drops) if t >= d[3] - 0.3]
        top = landed[-1] if landed else -1                                      # only the top envelope shows its print
        for k_, (dx, dy, rot, td) in enumerate(self.drops):
            if t < td - 0.3:
                continue
            u = ramp(t, td - 0.3, 0.3)
            lift = (1 - u) ** 2
            c.save()
            c.translate(self.x + dx + 120 * lift, self.y + dy - 600 * lift)
            c.rotate(rot + 10 * lift)
            sc = 1 + 0.12 * lift
            c.scale(sc, sc)
            r = skia.Rect.MakeLTRB(-self.w / 2, -self.h / 2, self.w / 2, self.h / 2)
            aa = a * min(1.0, u * 3)
            soft_shadow(c, res, r, 0.5 * aa, height=18.0 + 500 * lift, grow=0.02)
            c.saveLayer(r.makeOutset(4, 4), None)
            c.drawRect(r, paint((248, 246, 238), aa))
            modulate(c, res, "paper", 512, r, 700.0, 1.0, ox=r.left(), oy=r.top())
            c.restore()
            fl = skia.Path()                                                    # the flap's edges
            fl.moveTo(r.left() + 20, r.top() + 20)
            fl.lineTo(0, r.top() + self.h * 0.52)
            fl.lineTo(r.right() - 20, r.top() + 20)
            c.drawPath(fl, paint((150, 146, 136), 0.55 * aa, stroke=7))
            c.drawRect(r, paint((0, 0, 0), 0.10 * aa, stroke=5))
            win = skia.Rect.MakeLTRB(r.left() + self.w * 0.08, r.top() + self.h * 0.60, r.left() + self.w * 0.55,
                                     r.top() + self.h * 0.86)
            c.drawRRect(skia.RRect.MakeRectXY(win, 16, 16), paint((214, 220, 222), 0.75 * aa))
            for i, (text, size, font, kind) in enumerate(self.rows):
                if k_ != top and not (k_ == top - 1 and t < self.drops[top][3]):
                    break
                yy = r.top() + self.h * (0.14 + 0.15 * i) + cap(font) * size
                dtext(c, res, text, r.right() - self.w * 0.07, yy, size, font, paint(INKS[kind], 0.92 * aa), 0.03,
                      "right")
            c.restore()


class WeekGrid(It):
    """A year raked into the sand: rows x cols squares; one lit (a turquoise swatch) at lit=(row, col) from t_lit;
    cross = t: a finger-drawn X over it (and the swatch dims)."""
    z = 18

    def __init__(self, x0, y0, cols, rows, pitch, sq, t_in, lit, t_lit, cross=None, dur=0.5):
        super().__init__(t_in, None, None, False)
        self.x0, self.y0, self.cols, self.rows, self.pitch, self.sq = x0, y0, cols, rows, pitch, sq
        self.lit, self.t_lit, self.cross, self.dur = lit, t_lit, cross, dur

    def cell(self, r_, c_):
        x = self.x0 + c_ * self.pitch + (self.pitch - self.sq) / 2
        y = self.y0 + r_ * self.pitch + (self.pitch - self.sq) / 2
        return skia.Rect.MakeXYWH(x, y, self.sq, self.sq)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.y0 - 300, self.x0 + self.cols * self.pitch + 300,
                                  self.y0 + self.rows * self.pitch + 300)

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        n = self.cols * self.rows
        for i in range(n):
            r_, c_ = divmod(i, self.cols)
            ti = self.t_in + self.dur * i / n
            if t < ti:
                continue
            ca = a * ramp(t, ti, 0.08)
            rr = self.cell(r_, c_)
            p = skia.Path()
            p.addRRect(skia.RRect.MakeRectXY(rr, 26, 26))
            sand_path(c, p, 20.0, ca, depth=0.6)
        if t >= self.t_lit:
            la = a * ease_out_cubic(ramp(t, self.t_lit, 0.2))
            rr = self.cell(*self.lit).makeInset(26, 26)
            if self.cross is not None:
                la *= 1 - 0.55 * ramp(t, self.cross, 0.3)
            c.drawRRect(skia.RRect.MakeRectXY(rr.makeOffset(14, 10), 12, 12), paint(SHADOW, 0.35 * la, blur=12))
            c.saveLayer(rr.makeOutset(6, 6), None)
            c.drawRRect(skia.RRect.MakeRectXY(rr, 12, 12), paint(TURQ, la))
            c.drawRect(skia.Rect.MakeLTRB(rr.left() + 30, rr.top(), rr.left() + 58, rr.bottom()), paint(WHITE, 0.9 * la))
            modulate(c, res, "terry", 512, rr, 400.0, 1.0, ox=rr.left(), oy=rr.top())
            c.restore()
        if self.cross is not None and t >= self.cross:
            u = ease_out_cubic(ramp(t, self.cross, 0.3))
            rr = self.cell(*self.lit).makeOutset(40, 40)
            for (xa, ya, xb, yb, t0) in ((rr.left(), rr.top(), rr.right(), rr.bottom(), 0.0),
                                         (rr.right(), rr.top(), rr.left(), rr.bottom(), 0.5)):
                v = max(0.0, min(1.0, (u - t0) * 2))
                if v <= 0:
                    continue
                p = skia.Path()
                p.moveTo(xa, ya)
                p.lineTo(xa + (xb - xa) * v, ya + (yb - ya) * v)
                sand_path(c, p, 30.0, a, depth=0.4)


class PhotoPrint(It):
    """A photograph laid on the sand: a white border, a soft shadow; the credit printed on the border; a caption."""
    z = 31

    def __init__(self, key, x, y, w, rot=-2.0, t_in=-5.0, aspect=1.5, credit=None):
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
        bw = w * 0.04
        c.save()
        c.translate(self.x + 80 * lift, self.y - 150 * lift)
        c.rotate(self.rot)
        c.scale(sc, sc)
        outer = skia.Rect.MakeLTRB(-w / 2 - bw, -h / 2 - bw, w / 2 + bw, h / 2 + bw * 2.8)
        soft_shadow(c, res, outer, 0.5 * a, height=24.0 + 200 * lift, grow=0.02)
        c.saveLayer(outer.makeOutset(4, 4), None)
        c.drawRect(outer, paint((250, 248, 242), a))
        modulate(c, res, "paper", 512, outer, 900.0, 1.0, ox=outer.left(), oy=outer.top())
        c.restore()
        img = load_img(res, f"photo_{self.key}_{int(res.scale * 100)}", self.src, int(max(600, 2400 * res.scale / 0.28)))
        p = skia.Paint(AntiAlias=True)
        p.setAlphaf(a)
        c.drawImageRect(img, skia.Rect.MakeLTRB(-w / 2, -h / 2, w / 2, h / 2), SAMPLING, p)
        c.drawRect(skia.Rect.MakeLTRB(-w / 2, -h / 2, w / 2, h / 2), paint((0, 0, 0), 0.2 * a, stroke=5))
        if self.credit:
            cs_ = min(bw * 1.0, fit(self.credit, w * 0.96, "labs", 0.03))
            dtext(c, res, self.credit, -w / 2, h / 2 + bw * 1.6 + cap("labs") * cs_ / 2, cs_, "labs",
                  paint((96, 90, 82), 0.95 * a), 0.03, "left")
        c.restore()


class SaleSign(It):
    """A small FOR SALE sign lying flat on the sand where it fell: a white board with a red border and red letters,
    its wooden stake."""
    z = 31

    def __init__(self, x, y, w, h, text, t_in, rot=-8.0):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.w, self.h, self.text, self.rot = x, y, w, h, text, rot

    def bounds(self, res):
        r = max(self.w, self.h) + 900
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def cues(self):
        return [("slide", self.t_in + 0.05, 0.25, {})] if self.t_in > 0.2 else []

    def draw(self, c, res, t):
        a = self.fade(t)
        k = 1.0 if self.t_in <= -1 else ease_out_cubic(ramp(t, self.t_in, 0.35))
        if a * k <= 0.01:
            return
        c.save()
        c.translate(self.x, self.y - 100 * (1 - k))
        c.rotate(self.rot + 6 * (1 - k))
        st = skia.Rect.MakeLTRB(-50, self.h / 2 - 20, 50, self.h / 2 + 820)              # the stake
        soft_shadow(c, res, st, 0.45 * a * k, height=40.0)
        c.drawRect(st, lin(-50, 0, 50, 0, [(170, 124, 80), (136, 94, 56), (104, 70, 40)]))
        c.drawPath(skia.Path.Polygon([skia.Point(-50, self.h / 2 + 820), skia.Point(0, self.h / 2 + 960),
                                      skia.Point(50, self.h / 2 + 820)], True), paint((104, 70, 40), a * k))
        r = skia.Rect.MakeLTRB(-self.w / 2, -self.h / 2, self.w / 2, self.h / 2)
        soft_shadow(c, res, r, 0.5 * a * k, height=50.0)
        c.drawRect(r, paint((248, 246, 240), a * k))
        c.drawRect(r.makeInset(40, 40), paint(RED, a * k, stroke=36))
        s = min(self.h * 0.42, fit(self.text, self.w - 240, "labb", 0.04))
        dtext(c, res, self.text, 0, cap("labb") * s / 2, s, "labb", paint(RED, 0.97 * a * k), 0.04, "center")
        for (sx, sy) in ((-self.w / 2 + 90, 0), (self.w / 2 - 90, 0)):
            c.drawCircle(sx, sy, 16, paint((120, 120, 120), a * k))
        c.restore()


class Clipboard(It):
    """A generic purchase agreement on a clipboard (an illustration, labelled so): grey rows for the terms, an
    ILLUSTRATION box, an empty signature line, a pen lying across; tick = t: nothing signed."""
    z = 31

    def __init__(self, x, y, w, h, t_in, head, note, rot=1.5):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.w, self.h, self.head, self.note, self.rot = x, y, w, h, head, note, rot

    def bounds(self, res):
        r = max(self.w, self.h) * 0.75 + 500
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def cues(self):
        return [("slide", self.t_in + 0.05, 0.3, {})] if self.t_in > 0.2 else []

    def draw(self, c, res, t):
        a = self.fade(t)
        k = 1.0 if self.t_in <= -1 else ease_out_cubic(ramp(t, self.t_in, 0.35))
        if a * k <= 0.01:
            return
        c.save()
        c.translate(self.x + 60 * (1 - k), self.y - 140 * (1 - k))
        c.rotate(self.rot)
        board = skia.Rect.MakeLTRB(-self.w / 2, -self.h / 2, self.w / 2, self.h / 2)
        soft_shadow(c, res, board, 0.55 * a * k, height=40.0 + 150 * (1 - k), grow=0.02)
        c.drawRRect(skia.RRect.MakeRectXY(board, 50, 50), lin(0, board.top(), 0, board.bottom(),
                                                             [(150, 106, 66), (126, 88, 52), (110, 76, 44)]))
        pr = board.makeInset(110, 150)
        pr = skia.Rect.MakeLTRB(pr.left(), pr.top() + 60, pr.right(), pr.bottom())
        c.drawRect(pr.makeOffset(12, 14), paint((60, 40, 20), 0.3 * a * k, blur=10))
        c.saveLayer(pr.makeOutset(4, 4), None)
        c.drawRect(pr, paint((250, 249, 244), a * k))
        modulate(c, res, "paper", 512, pr, 900.0, 1.0, ox=pr.left(), oy=pr.top())
        c.restore()
        x0 = pr.left() + 140
        hs = min(180.0, fit(self.head, pr.width() - 280 - 900, "labb", 0.05))
        dtext(c, res, self.head, x0, pr.top() + 170 + cap("labb") * hs, hs, "labb", paint(INK, 0.95 * a * k), 0.05)
        nw = mw(self.note, 110, "lab", 0.12)
        nr = skia.Rect.MakeLTRB(pr.right() - 140 - nw - 60, pr.top() + 150, pr.right() - 140, pr.top() + 320)
        c.drawRect(nr, paint(RED, 0.9 * a * k, stroke=10))
        dtext(c, res, self.note, nr.left() + 30, nr.bottom() - 52, 110, "lab", paint(RED, 0.95 * a * k), 0.12)
        yy = pr.top() + 480
        k_ = 0
        while yy < pr.bottom() - 420:
            wl = (pr.width() - 280) * (0.92 - 0.25 * (k_ % 3 == 2) + 0.05 * jit(21, k_))
            c.drawRect(skia.Rect.MakeLTRB(x0, yy, x0 + wl, yy + 46), paint((176, 172, 164), 0.9 * a * k))
            yy += 110
            k_ += 1
        sy = pr.bottom() - 220
        dtext(c, res, "X", x0, sy, 150, "labb", paint(INK_M, 0.9 * a * k), 0.0)
        c.drawRect(skia.Rect.MakeLTRB(x0 + 130, sy + 8, x0 + 1500, sy + 18), paint(INK_M, 0.9 * a * k))
        # the clip
        cl = skia.Rect.MakeLTRB(-420, board.top() - 40, 420, board.top() + 190)
        c.drawRRect(skia.RRect.MakeRectXY(cl.makeOffset(24, 20), 50, 50), paint(SHADOW, 0.45 * a * k, blur=20))
        c.drawRRect(skia.RRect.MakeRectXY(cl, 50, 50), lin(0, cl.top(), 0, cl.bottom(),
                                                          [(236, 236, 232), (170, 172, 174), (120, 122, 126)]))
        c.drawCircle(0, board.top() + 20, 44, paint((90, 92, 96), a * k))
        # the pen, lying across the lower right of the sheet (cap off, unsigned)
        c.save()
        c.translate(pr.right() - 560, pr.bottom() - 420)
        c.rotate(-32)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-640 + 40, -40 + 50, 640 + 40, 40 + 50), 40, 40),
                    paint(SHADOW, 0.4 * a * k, blur=22))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-600, -42, 560, 42), 40, 40),
                    lin(0, -42, 0, 42, [(70, 90, 130), (26, 40, 70), (14, 22, 40)]))
        tip = skia.Path.Polygon([skia.Point(560, -34), skia.Point(680, 0), skia.Point(560, 34)], True)
        c.drawPath(tip, paint((200, 200, 196), a * k))
        c.drawCircle(676, 0, 8, paint((20, 20, 20), a * k))
        c.drawRect(skia.Rect.MakeLTRB(-520, -60, -120, -42), paint((200, 200, 204), a * k))
        c.restore()
        c.restore()


class Tick(It):
    """A tick box raked in the sand at (x, y) (size s): the box from t_in, the tick drawn at t."""
    z = 21

    def __init__(self, x, y, s, t_in, t):
        super().__init__(t_in, None, None, False)
        self.x, self.y, self.s, self.t = x, y, s, t

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.s, self.y - self.s, self.x + self.s * 2, self.y + self.s * 2)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.2)
        if a <= 0.01:
            return
        s = self.s
        p = skia.Path()
        p.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(self.x, self.y, s, s), 30, 30))
        sand_path(c, p, 26.0, a, depth=0.6)
        if t >= self.t:
            u = ease_out_cubic(ramp(t, self.t, 0.25))
            pts = [(self.x + s * 0.18, self.y + s * 0.52), (self.x + s * 0.42, self.y + s * 0.80),
                   (self.x + s * 1.05, self.y + s * 0.02)]
            seg1 = 0.35
            q = skia.Path()
            q.moveTo(*pts[0])
            if u < seg1:
                v = u / seg1
                q.lineTo(pts[0][0] + (pts[1][0] - pts[0][0]) * v, pts[0][1] + (pts[1][1] - pts[0][1]) * v)
            else:
                v = (u - seg1) / (1 - seg1)
                q.lineTo(*pts[1])
                q.lineTo(pts[1][0] + (pts[2][0] - pts[1][0]) * v, pts[1][1] + (pts[2][1] - pts[1][1]) * v)
            sand_path(c, q, 48.0, a, depth=0.5)


class Underline(It):
    """A finger-drawn line in the sand from (x0, y) to (x1, y), drawn at t."""
    z = 21

    def __init__(self, x0, x1, y, t, width=34.0, wob=14.0):
        super().__init__(t, None, None, False)
        self.x0, self.x1, self.y, self.width, self.wob = x0, x1, y, width, wob

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.y - 300, self.x1 + 300, self.y + 300)

    def draw(self, c, res, t):
        a = self.fade(t)
        u = ease_out_cubic(ramp(t, self.t_in, 0.3))
        if a * u <= 0.01:
            return
        p = skia.Path()
        n = 16
        p.moveTo(self.x0, self.y)
        for i in range(1, int(n * u) + 1):
            f = i / n
            p.lineTo(self.x0 + (self.x1 - self.x0) * f, self.y + self.wob * math.sin(f * 3.1) - 10 * f)
        sand_path(c, p, self.width, a, depth=0.5)


class Footprints(It):
    """Bare footprints pressed into the sand along a path: steps = [(x, y, heading_deg, side, t)]."""
    z = -80

    def __init__(self, steps):
        super().__init__(-5.0, None, None, False)
        self.steps = steps

    def bounds(self, res):
        xs = [s[0] for s in self.steps]
        ys = [s[1] for s in self.steps]
        return skia.Rect.MakeLTRB(min(xs) - 400, min(ys) - 400, max(xs) + 400, max(ys) + 400)

    def draw(self, c, res, t):
        v = res.view
        for (x, y, hd, side, ts) in self.steps:
            if t < ts or not (v.left() - 300 < x < v.right() + 300 and v.top() - 300 < y < v.bottom() + 300):
                continue
            a = 0.75 * ramp(t, ts, 0.15)
            c.save()
            c.translate(x, y)
            c.rotate(hd + 90)
            sole = skia.Path()
            sole.addOval(skia.Rect.MakeLTRB(-52, -60, 52, 130))
            sole.addOval(skia.Rect.MakeLTRB(-62, -150, 58, 10))
            for k, (tx, ty, tr) in enumerate(((-52, -200, 22), (-18, -214, 20), (14, -208, 18), (40, -194, 16),
                                              (60, -172, 14))):
                sole.addCircle(tx * side, ty, tr)
            c.drawPath(sole, paint(RIDGE, 0.35 * a, blur=22))
            q = skia.Path(sole)
            q.offset(8, 8)
            c.drawPath(q, paint(RIM, 0.5 * a, blur=4))
            c.drawPath(sole, paint(GROOVE_F, 0.5 * a, blur=6))
            q2 = skia.Path(sole)
            q2.offset(14, 16)
            fp = paint(mix(GROOVE_F, SAND, 0.45), 0.55 * a, blur=8)
            c.drawPath(q2, fp)
            c.restore()


class Decor(Item):
    """Things on the beach that are always there: a beach umbrella (top view) with its long shadow, a bucket and
    spade, flip-flops, shells, a starfish."""
    z = -70

    def __init__(self, umbrellas, buckets, flops, shells, stars):
        super().__init__(-5.0, None, None, False)
        self.umbrellas, self.buckets, self.flops, self.shells, self.stars = umbrellas, buckets, flops, shells, stars

    def draw(self, c, res, t):
        v = res.view.makeOutset(1500, 1500)
        for (x, y, r, rot) in self.umbrellas:
            if not v.contains(x, y):
                continue
            c.drawOval(skia.Rect.MakeLTRB(x - r + r * 0.9, y - r * 0.95 + r * 0.6, x + r + r * 1.5, y + r * 0.95 + r * 0.6),
                       paint(SHADOW, 0.32, blur=r * 0.12))
            c.save()
            c.translate(x, y)
            c.rotate(rot + 1.5 * math.sin(t * 0.6))
            n = 8
            for k in range(n):
                a0 = 360.0 / n * k
                p = skia.Path()
                p.moveTo(0, 0)
                p.arcTo(skia.Rect.MakeLTRB(-r, -r, r, r), a0, 360.0 / n, False)
                p.close()
                c.drawPath(p, paint(TURQ if k % 2 == 0 else WHITE, 1.0))
                p2 = skia.Path()
                p2.moveTo(0, 0)
                p2.arcTo(skia.Rect.MakeLTRB(-r, -r, r, r), a0 + 360.0 / n * 0.5, 360.0 / n * 0.5, False)
                p2.close()
                c.drawPath(p2, paint((0, 0, 0), 0.08))
                ang = math.radians(a0)
                c.drawLine(0, 0, r * math.cos(ang), r * math.sin(ang), paint((0, 0, 0), 0.12, stroke=10))
            for k in range(n):                                               # scallops on the rim
                ang = math.radians(360.0 / n * (k + 0.5))
                c.drawCircle(r * 0.97 * math.cos(ang), r * 0.97 * math.sin(ang), r * 0.2,
                             paint(TURQ if k % 2 == 0 else WHITE, 1.0))
            c.drawCircle(0, 0, r, rad(-r * 0.3, -r * 0.35, r * 1.5, [(255, 250, 230, 60), (0, 0, 0, 0), (40, 20, 0, 60)]))
            c.drawCircle(0, 0, 60, rad(-15, -15, 80, [(250, 240, 220), (170, 150, 120)]))
            c.restore()
        for (x, y, s, rot) in self.buckets:
            if not v.contains(x, y):
                continue
            c.drawOval(skia.Rect.MakeLTRB(x - s + s * 0.6, y - s + s * 0.4, x + s + s * 1.3, y + s + s * 0.5),
                       paint(SHADOW, 0.35, blur=s * 0.15))
            c.drawCircle(x, y, s, rad(x - s * 0.3, y - s * 0.3, s * 1.6, [(255, 150, 120), CORAL, CORAL_D]))
            c.drawCircle(x, y, s * 0.82, rad(x + s * 0.1, y + s * 0.1, s, [(200, 160, 110), (160, 120, 80)]))
            c.drawCircle(x, y, s * 0.82, paint(CORAL_D, 0.6, stroke=14))
            c.save()
            c.translate(x + s * 0.9, y + s * 0.6)
            c.rotate(rot)
            c.drawRect(skia.Rect.MakeLTRB(-20 + 30, 0 + 20, 20 + 30, s * 1.4 + 20), paint(SHADOW, 0.3, blur=12))
            c.drawRect(skia.Rect.MakeLTRB(-20, 0, 20, s * 1.4), paint((250, 210, 60), 1.0))
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-s * 0.35, s * 1.35, s * 0.35, s * 2.1), 40, 40),
                        paint((250, 210, 60), 1.0))
            c.restore()
        for (x, y, s, rot) in self.flops:
            if not v.contains(x, y):
                continue
            for (dx, dy, dr) in ((-s * 0.32, 0, -6.0), (s * 0.32, s * 0.12, 8.0)):
                c.save()
                c.translate(x + dx, y + dy)
                c.rotate(rot + dr)
                r_ = skia.Rect.MakeLTRB(-s * 0.2, -s * 0.5, s * 0.2, s * 0.5)
                c.drawRRect(skia.RRect.MakeRectXY(r_.makeOffset(s * 0.06, s * 0.04), s * 0.2, s * 0.2),
                            paint(SHADOW, 0.35, blur=s * 0.04))
                c.drawRRect(skia.RRect.MakeRectXY(r_, s * 0.2, s * 0.2), paint(TURQ_D, 1.0))
                c.drawRRect(skia.RRect.MakeRectXY(r_.makeInset(s * 0.03, s * 0.03), s * 0.18, s * 0.18), paint(TURQ, 1.0))
                sp = skia.Path()
                sp.moveTo(-s * 0.17, -s * 0.05)
                sp.quadTo(0, -s * 0.28, 0, -s * 0.36)
                sp.quadTo(0, -s * 0.28, s * 0.17, -s * 0.05)
                c.drawPath(sp, paint(WHITE, 1.0, stroke=s * 0.05))
                c.restore()
        for (x, y, s, rot) in self.shells:
            if v.contains(x, y):
                shell(c, x, y, s, 1.0, rot)
        for (x, y, s, rot) in self.stars:
            if not v.contains(x, y):
                continue
            p = skia.Path()
            for i in range(10):
                ang = math.radians(rot + 36 * i - 90)
                rr = s if i % 2 == 0 else s * 0.42
                (p.moveTo if i == 0 else p.lineTo)(x + rr * math.cos(ang), y + rr * math.sin(ang))
            p.close()
            sp = skia.Path(p)
            sp.offset(s * 0.18, s * 0.12)
            c.drawPath(sp, paint(SHADOW, 0.35, blur=s * 0.08))
            c.drawPath(p, rad(x - s * 0.2, y - s * 0.2, s * 1.3, [(255, 180, 120), (226, 120, 70), (170, 80, 40)]))


# ------------------------------------------------------------------ the bands and the fixed lines
class Band(Item):
    """Bottom: from y down, the beach in deep shade (opaque: nothing behind the captions). Top: a faint shade."""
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
        if self.top:                                   # whole pixels: a fractional layer edge left a 1-px line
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
            ground(c, res, res.view)
            c.restore()
            mp = paint((62, 46, 32), 1.0)
            mp.setBlendMode(skia.BlendMode.kMultiply)
            c.drawRect(r, mp)
            c.drawRect(r, lin(0, y0, 0, Hh, [(0, 0, 0, 40), (0, 0, 0, 90), (0, 0, 0, 140)], [0.0, 0.4, 1.0]))
        else:
            c.drawRect(r, lin(0, 0, 0, y0, [(40, 20, 0, 60), (40, 20, 0, 0)]))
        mk = lin(0, y0, 0, y1, [(0, 0, 0, 0), (0, 0, 0, 255)])
        mk.setBlendMode(skia.BlendMode.kDstIn)
        mk.setAntiAlias(False)
        c.drawRect(skia.Rect.MakeLTRB(0, min(y0, y1) - 2, W, max(y0, y1)), mk)
        c.restore()
        c.restore()


class Disclaimer(Item):
    """The fixed lines just under the scene, all film long, in light type on the shaded sand."""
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
            dtext(c, res, s, x, y, fs, "labs", paint((250, 240, 222), 0.96), 0.02, "center")
        c.restore()


# ------------------------------------------------------------------ the film
def build_film(doc):
    global DUR
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    DUR = dur
    BOARD.make()
    look = dict(board="charcoal.png", bg=BG, grade=(1.03, 1.0, 0.95), grain=0.014, glow=0.12, vignette=0.30,
                curve=0.10, dim=DIM)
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

    def sh(b, dx=0.0, dy=0.0):
        return (b[0] + dx, b[1] + dy, b[2] + dx, b[3] + dy)

    def mid(b):
        return ((b[0] + b[2]) / 2, (b[1] + b[3]) / 2)

    # ------------------------------------------------------------ word times
    t1_doll, t1_avg, t1_sale, t1_us = W(1, "dollars:"), W(1, "average"), W(1, "sale"), W(1, "US.")
    t2_then, t2_fif, t2_fees, t2_every, t2_year = W(2, "Then"), W(2, "fifteen"), W(2, "fees,"), W(2, "every"), W(2, "year.")
    t3_ind, t3_own, t3_trade = W(3, "industry's"), W(3, "own"), W(3, "trade")
    t4_tw, t4_fee, t4_el = W(4, "twenty"), W(4, "fee"), W(4, "eleven")
    t5_ten, t5_years, t5_level, t5_fif, t5_more = W(5, "Ten"), W(5, "years"), W(5, "fee:"), W(5, "fifteen"), W(5, "more.")
    t6_before, t6_inc = W(6, "Before"), W(6, "increase.")
    t7_not, t7_week, t7_vac = W(7, "not"), W(7, "week"), W(7, "vacation.")
    t8_bill, t8_every, t8_even, t8_dont, t8_go = W(8, "bill"), W(8, "every"), W(8, "even"), W(8, "don't"), W(8, "go.")
    t9_get, t9_ftc, t9_sell, t9_hard, t9_imp = (W(9, "Getting"), W(9, "FTC"), W(9, "selling"), W(9, "hard,"),
                                                W(9, "impossible."))
    t10_dont, t10_back, t10_paid = W(10, "Don't"), W(10, "back"), W(10, "paid.")
    t11_start, t11_comp, t11_beware, t11_scams = W(11, "Start"), W(11, "company,"), W(11, "beware"), W(11, "scams.")
    t12_sign, t12_count, t12_fees, t12_know, t12_out = (W(12, "sign,"), W(12, "count"), W(12, "fees,"), W(12, "know"),
                                                        W(12, "out."))
    t13_price = W(13, "price")
    T_BACK = E(12) + 0.08 + 0.05                                # = t_go + 0.05: the beach comes back for the pull-back

    owners = {}

    def own_since(key, mark):
        done = {id(i) for v in owners.values() for i in v}
        for it in film.items[mark:]:
            if isinstance(it, It) and id(it) not in done:
                owners.setdefault(key, []).append(it)

    # ============================================================ A HOOK: the towels (frame 0; lines 1, 2, 13)
    mark = len(film.items)
    yA0 = -3300.0
    q1_s = min(520.0, fit(F.A_Q1, CW, "sandb", 0.01))
    q2_s = min(760.0, fit(F.A_Q2, CW, "sandb", 0.01))
    y_q1 = yA0 + cap("sandb") * q1_s
    y_q2 = y_q1 + 150 + cap("sandb") * q2_s
    hook_q = add(Type(XL, 0.0, [
        dict(text=F.A_Q1, dy=y_q1, size=q1_s, font="sandb", track=0.01),
        dict(text=F.A_Q2, dy=y_q2, size=q2_s, font="sandb", track=0.01),
    ]))
    TH = 800.0
    PL = CW - 100.0                                            # the price towel's length = PRICE on the one scale
    KPX = PL / F.PRICE                                         # world px per dollar
    SW = F.FEE * KPX                                           # one year's fee = one stripe
    assert abs(SW * F.YEARS / PL - F.TEN_SHARE) < 1e-9
    PT_Y0 = y_q2 + 300
    PT_Y1 = PT_Y0 + TH
    price_s = min(760.0, fit(F.A_BIG, PL - 500, "sandb"))
    ptowel = add(PriceTowel(X0L, PT_Y0, PL, TH, F.A_BIG, price_s))
    kick_s = min(250.0, fit(F.A_KICK, CW, "sandc", 0.02))
    y_kick = PT_Y1 + 170 + cap("sandc") * kick_s
    hook_kick = add(Type(XL, 0.0, [dict(text=F.A_KICK, dy=y_kick, size=kick_s, font="sandc", track=0.02)]))
    kc1 = add(Keycard(XL, y_kick + 120 + 130, [(F.A_NOTE, 150.0, "lab", "navy", None)], pad=80.0, rot=-0.6))
    y_kc1b = y_kick + 120 + 130 + kc1.h / 2
    FT_Y0 = y_kc1b + 220
    FT_Y1 = FT_Y0 + TH
    # line 2: the first stripe; THEN $1,550 EVERY YEAR written beside it
    t_st = [t2_fif - 0.05] + [t5_ten + (t5_level - t5_ten + 0.15) * k / 8 for k in range(9)]
    assert len(t_st) == F.YEARS                                 # ten stripes = ten years of fees
    ftowel = add(FeeTowel(X0L + 0.0, FT_Y0, SW, TH, t_st, prints=[(F.C_BIG, min(430.0, fit(F.C_BIG, SW * 10 - 260,
                                                                                            "sandb")), t5_fif - 0.03)],
                          nums_t=t5_ten + 0.1))
    xt = X0L + SW + 230
    tw_ = X1L - xt
    then_s = 230.0
    fee_s = min(640.0, fit(F.A_FEE, tw_ - 60, "sandb"))
    every_s = min(300.0, fit(F.A_EVERY, tw_ - 60, "sandb", 0.02))
    y_then = FT_Y0 + 40 + cap("sandb") * then_s
    y_fee = y_then + 110 + cap("sandb") * fee_s
    y_every = y_fee + 110 + cap("sandb") * every_s
    t_then_off = L(5) - 0.25
    then_rows = add(Type(xt, 0.0, [
        dict(text=F.A_THEN, dy=y_then, size=then_s, font="sandb", align="left", track=0.04),
        dict(text=F.A_EVERY, dy=y_every, size=every_s, font="sandb", align="left", track=0.02),
    ], w=tw_))
    fee_row = add(Type(xt, 0.0, [dict(text=F.A_FEE, dy=y_fee, size=fee_s, font="sandb", align="left", t=t2_fif - 0.03,
                                      ph=True)], w=tw_))
    kc2 = add(Keycard(XL, max(FT_Y1, y_every) + 150 + 130, [(F.A_FEE_NOTE, 150.0, "lab", "navy", None)], pad=80.0,
                      rot=0.5, t_in=t2_fees - 0.1))
    kc2.t_out = L(5) - 0.2
    y_kc2b = kc2.y + kc2.h / 2
    bA1 = (X0L - 60, yA0 - 90, X1L + 60, y_kc2b + 90)
    bA0 = (X0L - 60, yA0 - 90, X1L + 60, max(FT_Y1, y_every) + 160)

    # lines 5, 6: ten years, at 2025's level (the fee towel grows beside the price towel)
    c1_s = min(270.0, fit(F.C_HEAD, CW, "sandc", 0.02))
    y_c1 = FT_Y1 + 170 + cap("sandc") * c1_s
    c2_s = min(270.0, fit(F.C_SUM, CW, "sandc", 0.02))
    y_c2 = y_c1 + 120 + cap("sandc") * c2_s
    add(Type(XL, 0.0, [
        dict(text=F.C_HEAD, dy=y_c1, size=c1_s, font="sandc", track=0.02, t=t5_ten - 0.05, wipe=True, wdur=0.35),
        dict(text=F.C_SUM, dy=y_c2, size=c2_s, font="sandc", track=0.02, t=t5_fif + 0.3, wipe=True, wdur=0.3),
    ]))
    kc3 = add(Keycard(XL, y_c2 + 130 + 110, [(F.C_KEY, 150.0, "lab", "navy", None)], pad=75.0, rot=-0.5,
                      t_in=t5_level + 0.1))
    y_kc3b = kc3.y + kc3.h / 2
    c4_s = min(360.0, fit(F.C_NOTE, CW - 200, "sandb", 0.02))
    y_c4 = y_kc3b + 200 + cap("sandb") * c4_s
    add(Type(XL, 0.0, [dict(text=F.C_NOTE, dy=y_c4, size=c4_s, font="sandb", track=0.02, t=t6_before - 0.05,
                            wipe=True, wdur=0.4)]))
    c4_w = mw(F.C_NOTE, c4_s, "sandb", 0.02)
    add(Underline(XL - c4_w / 2, XL + c4_w / 2, y_c4 + 110, t6_inc - 0.1))
    ftc_s = 165.0
    ftc_w = max(mw(F.C_FTC1, ftc_s, "serif"), mw(F.C_FTC2, ftc_s, "serif")) + 300
    ftc_h = 2 * cap("serif") * ftc_s + 95 + 240 + 150
    cardC = add(Card(XL, y_c4 + 230 + ftc_h / 2, ftc_w, ftc_h, [
        (F.C_FTC1, 120 + cap("serif") * ftc_s, ftc_s, "serif", "ink", None),
        (F.C_FTC2, 120 + 2 * cap("serif") * ftc_s + 95, ftc_s, "serif", "ink", None),
    ], t_in=t6_inc - 0.05, rot=0.8, footer=F.E_SRC, shell_at=(0.965, 0.86), pad=150.0))
    y_cCb = cardC.y + ftc_h / 2
    bA5 = (X0L - 60, PT_Y0 - 90, X1L + 60, y_kc3b + 120)
    bA6 = (X0L - 60, PT_Y0 - 90, X1L + 60, y_cCb + 100)
    own_since("A", mark)
    end_ph = add(Type(xt, 0.0, [dict(text=F.A_FEE, dy=y_fee, size=fee_s, font="sandb", align="left", t=1e9,
                                     ph=True)], w=tw_))
    a_late = [it for it in owners["A"] if it not in (hook_q, ptowel, hook_kick, kc1, then_rows, fee_row)]

    # ============================================================ B THE SOURCE, THE FEES YEAR BY YEAR (lines 3, 4)
    mark = len(film.items)
    yB0 = y_cCb + 1500.0
    arda_s = min(980.0, fit(F.B_HEAD, CW * 0.7, "sandb", 0.04))
    y_b1 = yB0 + cap("sandb") * arda_s
    add(Type(XL, 0.0, [dict(text=F.B_HEAD, dy=y_b1, size=arda_s, font="sandb", track=0.04, t=L(3) - 0.3, wipe=True,
                            wdur=0.35, t_off=L(4) + 0.0, back=T_BACK)]))
    kcB = add(Keycard(XL, 0.0, [(F.B_SUB, 190.0, "labb", "navy", t3_ind - 0.2),
                                (F.B_SUB2, 140.0, "lab", "inkm", t3_ind + 0.15),
                                (F.B_SRC, 128.0, "labs", "ink", t3_trade),
                                (F.B_SRC2, 128.0, "labs", "ink", t3_trade + 0.15)], t_in=t3_ind - 0.4, pad=90.0,
                      gap=60.0, rot=0.6))
    kcB.y = y_b1 + 170 + kcB.h / 2
    y_kBb = kcB.y + kcB.h / 2
    bh_s = min(260.0, fit(F.B_KEY, CW, "sandc", 0.02))
    y_bh = y_kBb + 330 + cap("sandc") * bh_s
    add(Type(XL, 0.0, [dict(text=F.B_KEY, dy=y_bh, size=bh_s, font="sandc", track=0.02, t=L(3) + 0.5, wipe=True,
                            wdur=0.4)]))
    BAR_H, BAR_P = 330.0, 480.0
    yr_w = 560.0
    bx0 = X0L + yr_w
    BMAX = X1L - bx0 - 40
    kb = BMAX / F.FEES[2025]
    yb_top = y_bh + 200
    yr_s = 230.0
    t_bars = [L(4) + 0.15 + 0.15 * i for i in range(5)]           # all five roll out early in line 4 and hold
    bar_rows = []
    for i, (yr, val) in enumerate(F.B_ROWS):
        y0 = yb_top + i * BAR_P
        add(BarTowel(bx0, y0, F.FEES[int(yr)] * kb, BAR_H, val, t_bars[i], hot=(i == 0), size=200.0,
                     t_label=t4_el - 0.03 if i == 0 else None))                # $1,120 lands on "eleven"
        bar_rows.append(dict(text=yr, dy=y0 + BAR_H / 2 + cap("sandc") * yr_s / 2, size=yr_s, font="sandc",
                             align="right", t=L(4) - 0.15 + 0.05 * i, track=0.02))
    add(Type(bx0 - 70, 0.0, bar_rows, w=600))
    zero_p = skia.Path()
    zero_p.moveTo(bx0 - 14, yb_top - 120)
    zero_p.lineTo(bx0 - 14, yb_top + 4 * BAR_P + BAR_H + 60)

    class Axis(It):
        z = 19

        def bounds(self_, res):
            return zero_p.computeTightBounds().makeOutset(400, 400)

        def draw(self_, c, res, t):
            a = self_.fade(t) * self_.appear(t, 0.25)
            if a > 0.01:
                sand_path(c, zero_p, 22.0, a, depth=0.5)

    add(Axis(L(4) - 0.2, None, None, False))
    add(Type(bx0 - 14, 0.0, [dict(text="$0", dy=yb_top + 4 * BAR_P + BAR_H + 80 + cap("sandc") * 160, size=160.0,
                                  font="sandc", t=L(4) - 0.1)], w=300))
    y_bars_b = yb_top + 4 * BAR_P + BAR_H
    kcB2 = add(Keycard(XL, y_bars_b + 330 + 100, [(F.B_NOTE, 140.0, "lab", "navy", None)], pad=70.0, rot=-0.4,
                       t_in=L(4) + 1.1))
    y_kB2b = kcB2.y + kcB2.h / 2
    bB3 = (X0L - 60, yB0 - 90, X1L + 60, y_bh + 120)
    bB4 = (X0L - 60, y_kBb - kcB.h - 380, X1L + 60, y_kB2b + 90)
    own_since("B", mark)

    # ============================================================ D A WEEK, A BILL EVERY YEAR (lines 7, 8)
    mark = len(film.items)
    yD0 = -3300.0
    dh_s = min(380.0, fit(F.D_HEAD, CW, "sandb", 0.02))
    y_d1 = yD0 + cap("sandb") * dh_s
    add(Type(XR, 0.0, [dict(text=F.D_HEAD, dy=y_d1, size=dh_s, font="sandb", track=0.02, t=L(7) - 0.3, wipe=True,
                            wdur=0.35, t_off=L(8) + 0.05, back=T_BACK)]))
    GP = CW / 13
    assert 13 * 4 == F.WEEKS                                    # the raked year: 13 x 4 = 52 weeks
    gy0 = y_d1 + 200
    lit = (3, 10)
    grid = add(WeekGrid(X0R, gy0, 13, 4, GP, GP - 44, L(7) - 0.2, lit, t7_week - 0.03, cross=t8_dont - 0.02, dur=0.55))
    gy1 = gy0 + 4 * GP
    g_s = min(270.0, fit(F.D_GRID, CW * 0.52, "sandc", 0.02))
    y_d2 = gy1 + 120 + cap("sandc") * g_s
    lit_x = X0R + (lit[1] + 0.5) * GP
    add(Type(X0R, 0.0, [dict(text=F.D_GRID, dy=y_d2, size=g_s, font="sandc", align="left", track=0.02,
                             t=t7_week + 0.2, wipe=True)], w=CW))
    yw_s = 200.0
    add(Type(lit_x, 0.0, [dict(text=F.D_YOURS, dy=y_d2 - 40, size=yw_s, font="sandc", track=0.03, t=t7_week + 0.05,
                               wipe=True, wdur=0.25)], w=1200))
    ph_w = 1600.0
    ph_y = y_d2 + 260 + ph_w / 1.5 / 2
    photo = add(PhotoPrint("P01", X0R + ph_w / 2 + 40, ph_y, ph_w, rot=-2.5, t_in=L(7) + 0.35, aspect=1024 / 683,
                           credit="PHOTO: WEEKEND WAYFARERS / CC BY 2.0"))
    add(Type(X0R + ph_w / 2 + 40, 0.0, [dict(text=F.D_PHOTO, dy=ph_y + ph_w / 1.5 / 2 + 390, size=190.0, font="sandc",
                                             track=0.03, t=t7_vac - 0.1, wipe=True)], w=ph_w))
    ev_w, ev_h = 1350.0, 850.0
    ev_x = X1R - ev_w / 2 - 60
    ev_y = ph_y - 60
    tdrops = [t8_bill - 0.05, t8_every - 0.05, t8_every + 0.35, t8_even - 0.05, t8_go - 0.1]
    env = add(Envelopes(ev_x, ev_y, ev_w, ev_h, [(-40 + 30 * k, -200 + 95 * k, -8 + 5 * k + 3 * jit(2, k), tdrops[k])
                                                 for k in range(5)],
                        [(F.D_ENV, 150.0, "labb", "coral"), (F.D_ENV2, 125.0, "lab", "inkm")]))
    y_ph_b = ph_y + ph_w / 1.5 / 2 + 390
    b_s = min(360.0, fit(F.D_BILL, CW, "sandb", 0.02))
    y_d3 = y_ph_b + 200 + cap("sandb") * b_s
    e_s = min(320.0, fit(F.D_EVEN, CW, "sandb", 0.02))
    y_d4 = y_d3 + 130 + cap("sandb") * e_s
    add(Type(XR, 0.0, [
        dict(text=F.D_BILL, dy=y_d3, size=b_s, font="sandb", track=0.02, t=t8_bill - 0.08, wipe=True, wdur=0.4),
        dict(text=F.D_EVEN, dy=y_d4, size=e_s, font="sandb", track=0.02, t=t8_even - 0.05, wipe=True, wdur=0.45),
    ]))
    d_fs = 122.0
    dq = F.D_FTC
    dq1, dq2 = dq[:dq.index("TAXES,") + 6], dq[dq.index("TAXES,") + 7:]
    d_w = max(mw(dq1, d_fs, "serif"), mw(dq2, d_fs, "serif")) + 260
    d_h = 2 * cap("serif") * d_fs + 80 + 210 + 130
    cardD = add(Card(XR, y_d4 + 200 + d_h / 2, d_w, d_h, [
        (dq1, 110 + cap("serif") * d_fs, d_fs, "serif", "ink", None),
        (dq2, 110 + 2 * cap("serif") * d_fs + 80, d_fs, "serif", "ink", None),
    ], t_in=t8_go - 0.2, rot=-0.6, footer=F.E_SRC, shell_at=(0.965, 0.84), pad=130.0))
    y_cDb = cardD.y + d_h / 2
    bD7 = (X0R - 60, yD0 - 90, X1R + 60, y_ph_b + 60)
    bD8 = (X0R - 60, gy0 - 260, X1R + 60, y_cDb + 90)
    own_since("D", mark)

    # ============================================================ E GETTING OUT: THE FTC'S WORDS (lines 9, 10, 11)
    mark = len(film.items)
    yE0 = y_cDb + 1500.0
    eh_s = min(560.0, fit(F.E_HEAD, CW, "sandb", 0.02))
    y_e1 = yE0 + cap("sandb") * eh_s
    add(Type(XR, 0.0, [dict(text=F.E_HEAD, dy=y_e1, size=eh_s, font="sandb", track=0.02, t=L(9) - 0.3, wipe=True,
                            wdur=0.4, t_off=L(11) + 0.05, back=T_BACK)]))
    sign = add(SaleSign(X0R + 900, y_e1 + 520, 1400, 640, F.E_SALE, t_in=t9_sell - 0.25, rot=-7.0))
    q_s = 178.0
    q_lh = cap("serif") * q_s + 92
    qw = CW

    def qcard(lines, y_top, t_in, rot, shell_at, ts=None):
        h = len(lines) * q_lh + 180 + 190
        rows = [(s, 150 + cap("serif") * q_s + i * q_lh, q_s, "serif", "ink", None if ts is None else ts[i])
                for i, s in enumerate(lines)]
        return add(Card(XR, y_top + h / 2, qw, h, rows, t_in=t_in, rot=rot, footer=F.E_SRC, shell_at=shell_at,
                        pad=160.0)), h

    for q in (F.E_Q1, F.E_Q2, F.E_Q3):
        for s in q:
            assert mw(s, q_s, "serif") < qw - 330, (s, mw(s, q_s, "serif"))
    c1y = y_e1 + 1150
    card1, h1 = qcard(F.E_Q1, c1y, t9_ftc - 0.15, -0.8, (0.93, 0.1))
    c2y = c1y + h1 + 170
    card2, h2 = qcard(F.E_Q2, c2y, t10_dont - 0.15, 0.7, (0.955, 0.6))
    c3y = c2y + h2 + 170
    card3, h3 = qcard(F.E_Q3, c3y, t11_start - 0.15, -0.5, (0.94, 0.8))
    sc_s = min(330.0, fit(F.E_SCAM, CW, "sandb", 0.02))
    y_e5 = c3y + h3 + 220 + cap("sandb") * sc_s
    add(Type(XR, 0.0, [dict(text=F.E_SCAM, dy=y_e5, size=sc_s, font="sandb", track=0.02, t=t11_beware - 0.08,
                            wipe=True, wdur=0.45)]))
    bE9 = (X0R - 60, yE0 - 90, X1R + 60, c1y + h1 + 80)
    bE10 = (X0R - 60, yE0 - 90, X1R + 60, c2y + h2 + 90)
    bE11 = (X0R - 60, c1y - 120, X1R + 60, y_e5 + 120)
    own_since("E", mark)

    # ============================================================ F THE LESSON, BY THE SEA (line 12)
    mark = len(film.items)
    yF0 = y_kB2b + 1700.0
    fh_s = min(560.0, fit(F.F_HEAD, CW, "sandb", 0.02))
    y_f1 = yF0 + cap("sandb") * fh_s
    add(Type(XL, 0.0, [dict(text=F.F_HEAD, dy=y_f1, size=fh_s, font="sandb", track=0.02, t=L(12) - 0.3, wipe=True,
                            wdur=0.4)]))
    TB = 300.0
    ck_s = min(280.0, fit(F.F_C1, CW - TB - 150, "sandc", 0.02))
    y_f2 = y_f1 + 330 + cap("sandc") * ck_s
    y_f3 = y_f2 + 200 + cap("sandc") * ck_s
    add(Tick(X0L, y_f2 - cap("sandc") * ck_s / 2 - TB / 2, TB, L(12) - 0.1, t12_count - 0.02))
    add(Tick(X0L, y_f3 - cap("sandc") * ck_s / 2 - TB / 2, TB, L(12) + 0.05, t12_know - 0.02))
    add(Type(X0L + TB + 150, 0.0, [
        dict(text=F.F_C1, dy=y_f2, size=ck_s, font="sandc", align="left", track=0.02, t=t12_count - 0.05, wipe=True,
             wdur=0.45),
        dict(text=F.F_C2, dy=y_f3, size=ck_s, font="sandc", align="left", track=0.02, t=t12_know - 0.05, wipe=True,
             wdur=0.35),
    ], w=CW))
    cb_w, cb_h = 3100.0, 2100.0
    cb_y = y_f3 + 330 + cb_h / 2
    add(Clipboard(XL, cb_y, cb_w, cb_h, L(12) - 0.2, F.F_DOC, F.F_ILLU, rot=1.2))
    kcF = add(Keycard(XL, cb_y + cb_h / 2 + 240, [(F.F_NOTE, 170.0, "labb", "navy", None)], pad=80.0, rot=-0.5,
                      t_in=t12_fees))
    y_kFb = kcF.y + kcF.h / 2
    bF12 = (X0L - 60, yF0 - 90, X1L + 60, y_kFb + 90)
    own_since("F", mark)

    # ------------------------------------------------------------ the beach, the sea and the props
    board = Ground()
    film.items[film.items.index(film.board)] = board
    film.board = board
    BOARD.WET_Y = y_kFb + 900.0
    BOARD.SEA_Y = BOARD.WET_Y + 1100.0
    sea = add(Sea(period=dur / max(1, round(dur / 7.0))))
    add(Decor(umbrellas=[(XR, y_e5 + 3000, 1050.0, 12.0)],
              buckets=[(1500.0, y_kFb - 400, 260.0, 20.0)],
              flops=[(-5700.0, (y_cCb + yB0) / 2, 620.0, -20.0)],
              shells=[(250.0, -1800.0, 130.0, 30.0), (320.0, 2500.0, 110.0, -50.0), (-6000.0, y_kBb, 140.0, 80.0),
                      (6000.0, c2y, 130.0, 10.0), (230.0, y_f2, 110.0, 140.0)],
              stars=[(6300.0, -1500.0, 260.0, 12.0), (-6300.0, y_f3 + 900, 240.0, 40.0)]))

    # footprints: a walk down the left column, across the top, down the right, across to the sea
    steps = []

    def walk(pts, t0, t1, stride=420.0):
        tot = sum(math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]) for i in range(len(pts) - 1))
        d, side = 0.0, 1
        for i in range(len(pts) - 1):
            (xa, ya), (xb, yb) = pts[i], pts[i + 1]
            seg = math.hypot(xb - xa, yb - ya)
            hd = math.degrees(math.atan2(yb - ya, xb - xa))
            s = 0.0
            while s < seg:
                f = s / seg
                nx, ny = -(yb - ya) / seg, (xb - xa) / seg
                steps.append((xa + (xb - xa) * f + nx * 110 * side, ya + (yb - ya) * f + ny * 110 * side, hd, side,
                              t0 + (t1 - t0) * (d + s) / tot))
                s += stride
                side = -side
            d += seg

    walk([(150.0, PT_Y0 - 400), (200.0, yB0 - 300)], L(2) + 1.0, L(3) + 0.2)
    walk([(200.0, FT_Y0 - 1400), (300.0, yD0 + 300)], L(7) - 0.6, L(7) + 0.1)
    walk([(300.0, gy1 + 900), (250.0, yE0 - 200)], L(9) - 0.7, L(9) + 0.1)
    walk([(250.0, c3y + h3 + 900), (150.0, yF0 - 200)], L(12) - 0.7, L(12) + 0.1)
    add(Footprints(steps))

    # ============================================================ camera
    lightA = mid(bA1)
    frame(0.0, *bA0, rot=-0.06, light=lightA)
    frame(t1_doll + 0.3, *sh(bA0, 0.0, 20.0), rot=-0.04, k=1.012, light=lightA)
    frame(E(1) + 0.05, *bA1, rot=-0.02, k=1.0, light=lightA)
    frame(E(2) + 0.02, *sh(bA1, 0.0, 110.0), rot=0.02, k=1.03, light=lightA)
    frame(L(3) + 0.35, *bB3, rot=0.05, light=mid(bB3))
    frame(E(3) + 0.02, *sh(bB3, 0.0, 30.0), rot=0.03, k=1.012, light=mid(bB3))
    frame(L(4) + 0.3, *bB4, rot=-0.04, light=mid(bB4))
    frame(E(4) + 0.12, *sh(bB4, 0.0, 30.0), rot=-0.03, k=1.012, light=mid(bB4))   # the finished chart holds
    frame(L(5) + 0.3, *bA5, rot=0.05, light=mid(bA5))
    frame(E(5) + 0.02, *sh(bA5, 0.0, 30.0), rot=0.03, k=1.012, light=mid(bA5))
    frame(L(6) + 0.25, *bA6, rot=-0.04, light=mid(bA6))
    frame(E(6) + 0.2, *sh(bA6, 0.0, 30.0), rot=-0.03, k=1.012, light=mid(bA6))
    frame(L(7) + 0.35, *bD7, rot=0.05, light=mid(bD7))
    frame(E(7) + 0.02, *sh(bD7, 0.0, 30.0), rot=0.03, k=1.012, light=mid(bD7))
    frame(L(8) + 0.3, *bD8, rot=-0.04, light=mid(bD8))
    frame(E(8) + 0.02, *sh(bD8, 0.0, 30.0), rot=-0.03, k=1.012, light=mid(bD8))
    frame(L(9) + 0.35, *bE9, rot=0.05, light=mid(bE9))
    frame(E(9) + 0.02, *sh(bE9, 0.0, 30.0), rot=0.03, k=1.012, light=mid(bE9))
    frame(L(10) + 0.3, *bE10, rot=-0.04, light=mid(bE10))
    frame(E(10) + 0.02, *sh(bE10, 0.0, 30.0), rot=-0.03, k=1.012, light=mid(bE10))
    frame(L(11) + 0.3, *bE11, rot=0.04, light=mid(bE11))
    frame(E(11) + 0.02, *sh(bE11, 0.0, 30.0), rot=0.03, k=1.012, light=mid(bE11))
    frame(L(12) + 0.35, *bF12, rot=-0.04, light=mid(bF12))
    t_go = E(12) + 0.08
    frame(t_go, *sh(bF12, 0.0, -20.0), rot=-0.02, k=1.01, light=mid(bF12))
    t_A = E(13) + 0.15
    bG = (X0L - 700, yA0 - 600, X1R + 700, y_kFb + 1800)         # the glide: the whole beach, the story laid out
    t_g = (t_go + t_A) / 2 + 0.05
    frame(t_g, *bG, rot=0.03, light=(XL, (PT_Y0 + y_kFb) / 2), strength=0.08)
    frame(t_A, *bA0, rot=-0.06, light=lightA)
    # away windows: a cluster is hidden until the camera comes, and fades once it has gone
    t_back = t_go + 0.05                                       # everything on the beach is back for the pull-back
    leave = dict(A=[(L(3) + 0.1, L(5) - 0.45), (L(7) + 0.15, t_back)],
                 B=[(-10.0, L(3) - 0.45), (L(5) + 0.15, t_back)],
                 D=[(-10.0, L(7) - 0.5), (L(9) + 0.2, t_back)],
                 E=[(-10.0, L(9) - 0.5), (L(12) + 0.2, t_back)],
                 F=[(-10.0, L(12) - 0.5)])
    for key, items in owners.items():
        for it in items:
            it.away = leave[key]
    for it in a_late:                                          # what lines 2, 5 and 6 added to A never comes back
        it.away = [(L(3) + 0.1, L(5) - 0.45), (L(7) + 0.15, None)]
    hook_q.away = [(L(3) + 0.1, t_back)]                       # the question stays out of A's second framing
    then_rows.away = [(L(3) + 0.1, L(5) - 0.45), (t_then_off, t_back)]
    fee_row.away = [(L(3) + 0.1, L(5) - 0.45), (t_then_off, None)]
    end_ph.away = [(-10.0, t_back)]
    ptowel.away = [(L(3) + 0.1, L(5) - 0.45), (L(7) + 0.15, t_back)]
    sign.away = [(-10.0, L(9) - 0.5), (L(11) + 0.05, t_back)]
    assert abs(T_BACK - t_back) < 1e-9

    def wob(t):
        hx = 7 * math.sin(t * 0.83 + 1.3) + 4 * math.sin(t * 1.71 + 0.2) + 2.5 * math.sin(t * 3.3)
        hy = 6 * math.sin(t * 0.67 + 2.1) + 3.5 * math.sin(t * 1.93 + 1.1) + 2 * math.sin(t * 2.9 + 0.5)
        hr = 0.12 * math.sin(t * 0.51 + 0.4) + 0.05 * math.sin(t * 1.37)
        return hx, hy, hr
    k0 = [k for k in film.cam_keys if k[0] == 0.0][0]
    w0 = wob(0.0)
    n0 = int(math.ceil((dur - 0.5) * 30))
    hold = [m / 30 for m in range(n0, int(math.floor(dur * 30)) + 1)] + [dur]
    assert E(13) - 0.4 < t_A < hold[0] - 0.1, ("no room for the loop", E(13), t_A, hold[0])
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
    assert abs(sea.period * round(dur / sea.period) - dur) < 1e-6

    add(Band(0.652, False))
    add(Band(0.058, True, soft=0.016))
    add(Disclaimer([F.SOURCES_TXT, F.DISCLAIMER_TXT]))

    # ============================================================ sound (make_score.py reads film._sound)
    film.cue("impact", t2_fif + 0.02, 0.07)
    film.cue("impact", t5_fif + 0.02, 0.09)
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
    writes, cards, drops_ = [], [], []
    for it in film.items:
        if isinstance(it, Type) and not isinstance(it, PrintType):
            for r in it.rows:
                if r.get("t") is not None and r["t"] > 0.2:
                    writes.append((r["t"], r.get("wdur", 0.3) if r.get("wipe") else 0.12, r["size"], bool(r.get("wipe"))))
        if isinstance(it, (Card, Keycard, PhotoPrint, SaleSign, Clipboard)) and it.t_in > 0.2:
            cards.append(it.t_in + 0.2)
    film._sound = dict(sections=(L(3), L(5), L(7), L(9), L(12)), t_A=t_A, t_g=t_g, writes=writes, cards=cards,
                       stripes=t_st, bars=t_bars, envelopes=tdrops, grid=(L(7) - 0.2, L(7) + 0.35), lit=t7_week - 0.03,
                       cross=t8_dont - 0.02, ticks=(t12_count - 0.02, t12_know - 0.02),
                       steps=[s[4] for s in steps], period=sea.period, subs=(t2_fif + 0.02, t5_fif + 0.02),
                       lesson=L(12), tense=(L(8), L(9) + 1.5), twist=L(7))
    film._hits = dict(t0=0.0, **{f"l{i}": E(i) - 0.05 for i in range(1, 13)}, glide=t_g, loop=t_A, end=dur - 0.03)
    film._timing_report = T.report()
    return film
