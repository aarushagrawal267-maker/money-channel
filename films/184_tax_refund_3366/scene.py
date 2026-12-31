"""184: IS A BIG TAX REFUND GOOD? THE AVERAGE WAS $3,366.  Vertical Short (1080x1920) on this film's own world,
THE CLOCK ROOM AT NIGHT: inside a brick clock tower, straight on, behind the lit opal-glass dial. The dial's glazing
bars, hour bars and hands are outside the glass, so from in here they are soft shadows through the opal; the iron ring
and the motion-works hub are on our side, sharp. Soot-dark brick in English bond, an iron beam, caged bulbs on conduit,
the clock movement (brass wheels in a green iron frame) with its pendulum. Type: black enamel signwriting on the lit
glass; cream sign paint on the brick (the joints show through it); cast-brass figures standing off the wall; brass
and green enamel plates; red grease pencil and a red enamel sign. No photo, no logo, no agency seal. Every figure
comes from facts.py and lands whole on its spoken word (before it: a dashed chalk box; never a rolling number).

  TRUE SCALE  The dial IS the average 2026 refund, $3,366: its 12 panes are 12 months of over-withheld pay, $280.50
              each (30 degrees). On line 6 they fill amber one by one, JAN to DEC.
  Layout (x right, y down, world px; the dial's centre (0, -5000), glass radius 1600):
      A  HOOK    the dial: AVERAGE TAX REFUND / $3,366 / IS A BIG REFUND GOOD NEWS?; the season under it  1, 12
      B  SEASON  left wall (x -6300..-2900): 110.8 MILLION REFUNDS; brass rods 2025 $3,052 / 2026 $3,366   2, 3
      C  REFRAME right wall (x 2900..6300): a BONUS gift tag struck through; a pay stub (illustration)    4, 5
      D  DIAL    the dial: the panes fill amber JAN..DEC; $3,366 / 12 = $280.50 A MONTH; the red enamel
                 sign under it: 0% INTEREST                                                            6, 7
      E  CHOICE  the movement (centre, low): FORCED SAVING / UPDATE YOUR W-4 plates; the IRS's words on
                 the right wall                                                                         8, 9
      F  LESSON  left wall, low: $280.50 A MONTH, twelve brass tokens into DEBT / SAVINGS; the lesson   10, 11
Camera: A (frame 0) -> left to B -> across the dial to C -> back to D -> down to the sign -> down to E -> right to the
IRS's words -> left to F -> the long rise back to A; the last 0.5 s holds it frame by frame (handheld wobble
cancelled), so the last frame is the first. Pendulum, wheels and ticks are periodic over the film's length.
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
BG = (5, 4, 3)
CREAM = (240, 228, 200)            # sign paint
CREAM_M = (206, 194, 170)          # quiet paint (notes)
GREEN = (98, 210, 124)             # signal-green paint (the bigger paycheck)
RED = (228, 66, 50)                # red paint / grease pencil
INK = (20, 15, 12)                 # black enamel on the lit glass
INK_R = (150, 32, 22)              # deep red enamel on glass
AMBER = (238, 150, 44)             # a month of withheld pay, held in a pane
GLASS_C = (255, 247, 226)
GLASS_E = (238, 212, 166)
BRASS_HI, BRASS, BRASS_LO = (255, 228, 150), (214, 164, 70), (132, 88, 34)
SHADOW = (3, 2, 2)
DIM = (3, 2, 2)
DX, DY, RG, RI = BOARD.DX, BOARD.DY, BOARD.RG, BOARD.RI
BOX, BOY = -137.0, -61.0           # the brick tile's offset (paint masks use the same)

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.085, 0.632
LEFT_F, RIGHT_F = 0.068, 0.865
DUR = 44.0
XB, XC = -4600.0, 4600.0           # the left and right walls' centres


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


def modulate(c, res, name, full, rect, tw_, a=1.0, ox=0.0, oy=0.0):
    """Multiply what is already in the current layer by a texture (alpha kept): paint on brick, grain on paper."""
    m = skia.Paint()
    m.setBlendMode(skia.BlendMode.kModulate)
    m.setAlphaf(a)
    tile_rect(c, tex(res, name, full), rect, tw_, m, ox=ox, oy=oy, pad=pad_px(res))


def multiply(c, res, name, full, rect, tw_, a=1.0, ox=0.0, oy=0.0):
    m = skia.Paint()
    m.setBlendMode(skia.BlendMode.kMultiply)
    m.setAlphaf(a)
    tile_rect(c, tex(res, name, full), rect, tw_, m, ox=ox, oy=oy, pad=pad_px(res))


def screw(c, x, y, r, a, rot=0.0):
    c.drawCircle(x + r * 0.15, y + r * 0.25, r * 1.05, paint(SHADOW, 0.5 * a, blur=r * 0.3))
    c.drawCircle(x, y, r, rad(x - r * 0.3, y - r * 0.3, r * 1.6, [(238, 214, 150), (150, 110, 50)]))
    sp = paint((70, 48, 20), 0.85 * a, stroke=r * 0.22)
    dx_, dy_ = math.cos(math.radians(rot)) * r * 0.7, math.sin(math.radians(rot)) * r * 0.7
    c.drawLine(x - dx_, y - dy_, x + dx_, y + dy_, sp)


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


# ------------------------------------------------------------------ the room
WALLR = skia.Rect.MakeLTRB(*BOARD.WALL)
BEAM_Y = -9400.0


def ground(c, res, v):
    c.drawRect(v, paint(BG, 1.0))
    r = skia.Rect(v.left(), v.top(), v.right(), v.bottom())
    if r.intersect(skia.Rect.MakeLTRB(WALLR.left(), BEAM_Y, WALLR.right(), BOARD.FLOOR_Y)):
        c.save()
        c.clipRect(r)
        tile_rect(c, tex(res, "brick", 1536), r, BOARD.BRICK_TILE, None, ox=BOX, oy=BOY, pad=pad_px(res))
        c.restore()
    if v.top() < BEAM_Y + 400:                       # the iron beam the bell frame sits on, in the dark above
        br = skia.Rect.MakeLTRB(WALLR.left(), BEAM_Y - 380, WALLR.right(), BEAM_Y + 40)
        c.save()
        c.clipRect(br)
        tile_rect(c, tex(res, "iron", 512), br, 900.0, None, ox=11.0, oy=7.0, pad=pad_px(res))
        c.restore()
        c.drawRect(skia.Rect.MakeLTRB(br.left(), br.top(), br.right(), br.top() + 50), paint((120, 112, 100), 0.35))
        c.drawRect(skia.Rect.MakeLTRB(br.left(), br.bottom() - 30, br.right(), br.bottom() + 60),
                   paint((0, 0, 0), 0.55, blur=30))
        x = math.floor(v.left() / 300) * 300
        while x < v.right():
            c.drawCircle(x, BEAM_Y - 300, 22, paint((90, 84, 76), 0.9))
            c.drawCircle(x, BEAM_Y - 40, 22, paint((90, 84, 76), 0.9))
            x += 300
    if v.bottom() > BOARD.FLOOR_Y:                   # the timber floor
        fr = skia.Rect.MakeLTRB(WALLR.left(), BOARD.FLOOR_Y, WALLR.right(), BOARD.WALL[3])
        c.drawRect(fr, paint((40, 28, 20), 1.0))
        y = BOARD.FLOOR_Y + 120
        k = 0
        while y < BOARD.WALL[3]:
            c.drawRect(skia.Rect.MakeLTRB(fr.left(), y, fr.right(), y + 14), paint((16, 11, 8), 0.9))
            y += 150 + 30 * jit(3, k)
            k += 1
        c.drawRect(skia.Rect.MakeLTRB(fr.left(), BOARD.FLOOR_Y - 60, fr.right(), BOARD.FLOOR_Y + 20),
                   paint((58, 42, 30), 1.0))
    # conduit: one run along the top, drops to the caged bulbs
    cp = paint((96, 92, 86), 0.95, stroke=34)
    c.drawLine(WALLR.left(), BEAM_Y + 260, WALLR.right(), BEAM_Y + 260, cp)
    for (bx, by) in BULBS:
        c.drawLine(bx, BEAM_Y + 260, bx, by - 150, cp)
        c.drawRect(skia.Rect.MakeLTRB(bx - 60, by - 190, bx + 60, by - 120), paint((70, 66, 60), 1.0))


BULBS = [(-2650.0, -6950.0), (2650.0, -6950.0), (-7000.0, -2350.0), (7000.0, -2350.0)]


class Ground(Item):
    z = -100

    def __init__(self):
        super().__init__(-5.0, None, None, False)

    def draw(self, c, res, t):
        ground(c, res, res.view)


class Lights(Item):
    """The room at night: everything multiplied down, lifted back in warm pools (the dial's glow, the bulbs). Over the
    wall, the paint, the brass and the plates (z 50); under the dial and the bulbs (they shine)."""
    z = 50

    def __init__(self, pools, base=(58, 50, 44)):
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
            p = rad(0, 0, ry * 1.3, [warm, mix(warm, self.base, 0.45), self.base + (0,)], [0.0, 0.6, 1.0])
            p.setBlendMode(skia.BlendMode.kLighten)
            c.drawRect(skia.Rect.MakeLTRB(-ry * 1.35, -ry * 1.35, ry * 1.35, ry * 1.35), p)
            c.restore()
        c.restore()


class Bulbs(Item):
    """Caged bulbs on the conduit: warm filaments, a wire cage, a halo."""
    z = 62

    def __init__(self):
        super().__init__(-5.0, None, None, False)

    def draw(self, c, res, t):
        for (bx, by) in BULBS:
            if not (res.view.left() - 600 < bx < res.view.right() + 600 and res.view.top() - 600 < by < res.view.bottom() + 600):
                continue
            g = rad(bx, by, 700, [(255, 214, 150, 90), (255, 190, 120, 30), (255, 180, 110, 0)], [0.0, 0.4, 1.0])
            g.setBlendMode(skia.BlendMode.kScreen)
            c.drawCircle(bx, by, 700, g)
            c.drawOval(skia.Rect.MakeLTRB(bx - 75, by - 120, bx + 75, by + 95), rad(bx, by - 10, 120, [(255, 250, 230),
                                                                                                    (255, 200, 120)]))
            wp = paint((40, 36, 30), 0.9, stroke=12)
            c.drawOval(skia.Rect.MakeLTRB(bx - 105, by - 140, bx + 105, by + 120), wp)
            for k in (-1, 0, 1):
                c.drawLine(bx + k * 70, by - 135, bx + k * 70, by + 115, wp)
            c.drawLine(bx - 100, by - 10, bx + 100, by - 10, wp)


# ------------------------------------------------------------------ type: paint, brass, enamel
KIND = {"paint": CREAM, "mute": CREAM_M, "green": GREEN, "red": RED, "ink": INK, "inkr": INK_R, "brass": BRASS}


def _text_rect(text, size, font, x, y, track, align):
    w = mw(text, size, font, track)
    x0 = x - w / 2 if align == "center" else x - w if align == "right" else x
    return skia.Rect.MakeLTRB(x0 - size * 0.3, y - size * 1.05, x0 + w + size * 0.3, y + size * 0.35), x0, w


def draw_type(c, res, text, x, y, size, font, kind, a, track=0.0, align="left", rgb=None):
    """One line of type in its material, no animation."""
    r, x0, w = _text_rect(text, size, font, x, y, track, align)
    if kind in ("paint", "mute", "green", "red"):            # sign paint: flat, the brick's joints show through
        c.saveLayer(r, None)
        dtext(c, res, text, x, y, size, font, paint(rgb or KIND[kind], a), track, align)
        modulate(c, res, "mortar", 1536, r, BOARD.BRICK_TILE, 1.0, ox=BOX, oy=BOY)
        c.restore()
    elif kind == "brass":                                    # cast brass figures, standing off the wall
        dtext(c, res, text, x + size * 0.035, y + size * 0.06, size, font, paint(SHADOW, 0.75 * a, blur=size * 0.03),
              track, align)
        ch = cap(font) * size
        p = lin(0, y - ch, 0, y, [BRASS_HI, BRASS, BRASS_LO, (190, 140, 62)], [0.0, 0.45, 0.8, 1.0])
        p.setAlphaf(a)
        dtext(c, res, text, x, y, size, font, p, track, align)
        op = paint((92, 60, 22), 0.8 * a, stroke=max(2.0, size * 0.012))
        dtext(c, res, text, x, y, size, font, op, track, align)
    else:                                                    # enamel on the lit glass
        dtext(c, res, text, x, y, size, font, paint(rgb or KIND[kind], 0.94 * a), track, align)


def draw_row(c, res, row, x, y, a, t):
    """One row. t (lands): before it nothing (or ph: a dashed chalk box where it will go); never a rolling number.
    wipe: brushed on from the left (figures whole words at a time); no wipe: lands whole, a hair large, settling.
    t_off fades a row out."""
    text, size = row["text"], row["size"]
    kind = row.get("kind", "paint")
    font = row.get("font", "sign")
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
            on_glass = kind in ("ink", "inkr")
            gp = paint(INK if on_glass else (226, 220, 206), (0.34 if on_glass else 0.42) * a,
                       stroke=max(9.0, size * 0.02))
            gp.setPathEffect(skia.DashPathEffect.Make([size * 0.09, size * 0.07], 0.0))
            c.drawRect(skia.Rect.MakeLTRB(x0 - size * 0.06, y - ch - size * 0.06, x0 + w + size * 0.06,
                                          y + size * 0.06), gp)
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


class Type(It):
    """Rows of type. (x, y) = the anchor; rows: dict(text, dy (baseline), size, kind, font, t, ph, ph_t, wipe, max_w,
    dx, align, t_off, track)."""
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


class GlassType(Type):
    """Black enamel rows on the lit glass: drawn over the dial (z 66)."""
    z = 66


def text_box(text, size, font, x, y, align="center", track=0.0):
    w = mw(text, size, font, track)
    x0 = x - w / 2 if align == "center" else x - w if align == "right" else x
    return (x0, y - cap(font) * size, x0 + w, y)


# ------------------------------------------------------------------ the dial
MONTH_R, MONTH_S = RG - 118.0, 128.0          # the month initials, in each pane's outer band


def pane_path(k, r0, r1):
    """Pane k (0 = JAN, at the top; clockwise as we see it) between radii r0 and r1."""
    a0 = -90.0 + 30.0 * k - 15.0
    p = skia.Path()
    o1 = skia.Rect.MakeLTRB(DX - r1, DY - r1, DX + r1, DY + r1)
    o0 = skia.Rect.MakeLTRB(DX - r0, DY - r0, DX + r0, DY + r0)
    p.arcTo(o1, a0, 30.0, True)
    p.arcTo(o0, a0 + 30.0, -30.0, False)
    p.close()
    return p


def pane_center(k, r):
    a = math.radians(-90.0 + 30.0 * k)
    return DX + r * math.cos(a), DY + r * math.sin(a)


class Dial(It):
    """The lit dial seen from inside the tower: opal glass (emissive: drawn over the Lights), the outside glazing bars,
    hour bars and hands as soft shadows, the amber months (fills = [(t_fill, t_drain)] x 12), the iron ring, the
    hub. chase = (t0, t1): a bright wedge runs once round the panes. pulses = [t]: the glass brightens."""
    z = 60

    def __init__(self, fills, chase=None, pulses=(), labels=None):
        super().__init__(-5.0, None, None, False)
        self.fills, self.chase, self.pulses = fills, chase, list(pulses)
        self.labels = labels or []                       # [(text, t_on, t_off)] x 12, black enamel in each pane

    def bounds(self, res):
        return skia.Rect.MakeLTRB(DX - RI - 1600, DY - RI - 1600, DX + RI + 1600, DY + RI + 1600)

    def fill(self, k, t):
        t0, t1 = self.fills[k]
        if t0 is None or t < t0:
            return 0.0
        f = ease_out_cubic(ramp(t, t0, 0.22))
        if t1 is not None:
            f *= 1 - ramp(t, t1, 0.3)
        return f

    def draw(self, c, res, t):
        disc = skia.Path()
        disc.addCircle(DX, DY, RG)
        bright = 1.0
        for tp in self.pulses:
            if tp <= t < tp + 0.7:
                bright += 0.10 * math.sin(math.pi * ramp(t, tp, 0.7))
        # the outer halo on the brick (screen), then the glass
        g = rad(DX, DY, RI + 1500, [(255, 226, 170, 0), (255, 226, 170, 0), (255, 214, 150, 70), (255, 200, 130, 0)],
                [0.0, RG / (RI + 1500), (RI + 40) / (RI + 1500), 1.0])
        g.setBlendMode(skia.BlendMode.kScreen)
        c.drawCircle(DX, DY, RI + 1500, g)
        c.save()
        c.clipPath(disc, doAntiAlias=True)
        gc = tuple(min(255, int(v * bright)) for v in GLASS_C)
        c.drawCircle(DX, DY, RG, rad(DX, DY - 300, RG * 1.15, [gc, (250, 236, 204), GLASS_E], [0.0, 0.55, 1.0]))
        multiply(c, res, "glass", 512, skia.Rect.MakeLTRB(DX - RG, DY - RG, DX + RG, DY + RG), 1100.0, 0.9, ox=33, oy=17)
        # the months: amber glass, one pane per month
        for k in range(12):
            f = self.fill(k, t)
            if f > 0.002:
                pp = pane_path(k, 0.0, RG + 2)
                mp = paint(AMBER, (0.60 + 0.07 * jit(17, k)) * f)
                mp.setBlendMode(skia.BlendMode.kMultiply)
                c.drawPath(pp, mp)
                c.drawPath(pp, paint((255, 190, 90), 0.10 * f))
        if self.chase and self.chase[0] <= t < self.chase[1] + 0.4:
            u = (t - self.chase[0]) / (self.chase[1] - self.chase[0])
            for k in range(12):
                d = u * 12 - k
                w_ = max(0.0, 1 - abs(d - 0.5) / 1.2) if -0.7 < d < 1.7 else 0.0
                if w_ > 0:
                    c.drawPath(pane_path(k, 0.0, RG + 2), paint((255, 250, 235), 0.30 * w_))
        # the outside: glazing bars (between the hours), hour bars, minute dots and the hands, soft through the opal
        sp = paint((92, 66, 40), 0.30 + 0.16 * max(self.fill(k_, t) for k_ in range(12)), stroke=34, blur=22)
        for k in range(12):
            a = math.radians(-90.0 + 30.0 * k + 15.0)
            c.drawLine(DX + 200 * math.cos(a), DY + 200 * math.sin(a), DX + RG * math.cos(a), DY + RG * math.sin(a), sp)
        c.drawCircle(DX, DY, RG - 170, paint((92, 72, 52), 0.22, stroke=26, blur=20))
        hp = paint((80, 60, 42), 0.30, stroke=70, blur=26)
        for k in range(12):
            a = math.radians(-90.0 + 30.0 * k)
            c.drawLine(DX + (RG - 150) * math.cos(a), DY + (RG - 150) * math.sin(a),
                       DX + (RG - 40) * math.cos(a), DY + (RG - 40) * math.sin(a), hp)
        dp = paint((80, 60, 42), 0.22, blur=10)
        for k in range(60):
            if k % 5:
                a = math.radians(-90.0 + 6.0 * k)
                c.drawCircle(DX + (RG - 95) * math.cos(a), DY + (RG - 95) * math.sin(a), 16, dp)
        for (ang, ln, wd) in ((60.0, 900.0, 120.0), (-60.0, 1300.0, 80.0)):     # 10:10 outside = 1:50 from in here
            a = math.radians(-90.0 + ang)
            hp2 = paint((70, 52, 36), 0.24, stroke=wd, blur=30)
            hp2.setStrokeCap(skia.Paint.kRound_Cap)
            c.drawLine(DX - 160 * math.cos(a), DY - 160 * math.sin(a), DX + ln * math.cos(a), DY + ln * math.sin(a), hp2)
        # the rim darkens a little toward the iron (the glass is thicker in the frame)
        c.drawCircle(DX, DY, RG, rad(DX, DY, RG, [(0, 0, 0, 0), (0, 0, 0, 0), (60, 36, 10, 70)], [0.0, 0.8, 1.0]))
        # month labels (black enamel)
        for k, (txt, t_on, t_off) in enumerate(self.labels):
            if t_on is None or t < t_on:
                continue
            la = ease_out_cubic(ramp(t, t_on, 0.15)) * (1 - (ramp(t, t_off, 0.3) if t_off is not None else 0.0))
            if la <= 0.01:
                continue
            x, y = pane_center(k, MONTH_R)
            dtext(c, res, txt, x, y + cap("lab") * MONTH_S / 2, MONTH_S, "lab", paint(INK, 0.9 * la), 0.0, "center")
        c.restore()
        # the iron ring, on our side
        ring = skia.Path()
        ring.addCircle(DX, DY, RI)
        ring.addCircle(DX, DY, RG)
        ring.setFillType(skia.PathFillType.kEvenOdd)
        c.drawPath(ring, paint(SHADOW, 0.0))
        c.save()
        c.clipPath(ring, doAntiAlias=True)
        tile_rect(c, tex(res, "iron", 512), skia.Rect.MakeLTRB(DX - RI, DY - RI, DX + RI, DY + RI), 700.0, None,
                  ox=5.0, oy=3.0, pad=pad_px(res))
        c.drawCircle(DX, DY, RI, rad(DX - 600, DY - 900, RI * 2.0, [(255, 236, 200, 60), (0, 0, 0, 0), (0, 0, 0, 90)],
                                     [0.0, 0.5, 1.0]))
        c.restore()
        c.drawCircle(DX, DY, RG + 6, paint((255, 230, 180), 0.35, stroke=10))          # the lit inner lip
        c.drawCircle(DX, DY, RI, paint((20, 18, 16), 0.9, stroke=12))
        for k in range(36):                                                          # rivets
            a = math.radians(k * 10.0 + 5.0)
            x, y = DX + (RG + 60) * math.cos(a), DY + (RG + 60) * math.sin(a)
            c.drawCircle(x + 6, y + 9, 22, paint(SHADOW, 0.6))
            c.drawCircle(x, y, 20, rad(x - 7, y - 7, 30, [(150, 140, 126), (50, 46, 42)]))
        # the motion-works hub
        c.drawCircle(DX + 30, DY + 50, 205, paint(SHADOW, 0.55, blur=40))
        c.drawCircle(DX, DY, 190, rad(DX - 60, DY - 70, 300, [(90, 84, 76), (34, 32, 30)]))
        c.drawCircle(DX, DY, 190, paint((14, 12, 10), 0.9, stroke=10))
        c.drawCircle(DX, DY, 120, rad(DX - 40, DY - 40, 180, [BRASS_HI, BRASS, BRASS_LO]))
        c.drawCircle(DX, DY, 46, rad(DX - 15, DY - 15, 70, [(110, 104, 96), (30, 28, 26)]))
        for k in range(6):
            a = math.radians(k * 60.0)
            screw(c, DX + 155 * math.cos(a), DY + 155 * math.sin(a), 18, 1.0, k * 37.0)


# ------------------------------------------------------------------ props
class Rod(It):
    """A polished brass rod on two brackets, from x0, length L (to scale), y = its centre; it slides out at t_in.
    extra = (share, rgb, t): the last share of the rod lights up (the year's increase)."""
    z = 44

    def __init__(self, x0, y, length, t_in, h=96.0, dur=0.45, extra=None):
        super().__init__(t_in, None, None, True)
        self.x0, self.y, self.L, self.h, self.dur, self.extra = x0, y, length, h, dur, extra

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.y - 300, self.x0 + self.L + 300, self.y + 300)

    def cues(self):
        return []

    def draw(self, c, res, t):
        a = self.fade(t)
        k = 1.0 if self.t_in <= -1.0 else ease_in_out(ramp(t, self.t_in, self.dur))
        if a * k <= 0.01:
            return
        h = self.h
        x1 = self.x0 + self.L * k
        for bx in (self.x0 + 140, self.x0 + self.L - 160):                      # the brackets
            if bx > x1:
                continue
            c.drawRect(skia.Rect.MakeLTRB(bx - 40 + 18, self.y - h + 30, bx + 40 + 18, self.y + h + 30),
                       paint(SHADOW, 0.5 * a, blur=16))
            c.drawRect(skia.Rect.MakeLTRB(bx - 40, self.y - h, bx + 40, self.y + h),
                       lin(bx - 40, 0, bx + 40, 0, [(70, 66, 60), (120, 112, 100), (40, 38, 34)]))
        r = skia.Rect.MakeLTRB(self.x0, self.y - h / 2, x1, self.y + h / 2)
        c.drawRRect(skia.RRect.MakeRectXY(r.makeOffset(16, 40), h / 2, h / 2), paint(SHADOW, 0.6 * a, blur=h * 0.35))
        p = lin(0, r.top(), 0, r.bottom(), [(255, 240, 190), BRASS, BRASS_LO, (180, 130, 56)], [0.0, 0.35, 0.8, 1.0])
        p.setAlphaf(a)
        c.drawRRect(skia.RRect.MakeRectXY(r, h / 2, h / 2), p)
        if self.extra and t >= self.extra[2]:
            share, rgb, te = self.extra
            e = ease_out_cubic(ramp(t, te, 0.3))
            er = skia.Rect.MakeLTRB(self.x0 + self.L * (1 - share), r.top() - 4, x1, r.bottom() + 4)
            c.drawRRect(skia.RRect.MakeRectXY(er, h / 2, h / 2), paint(rgb, 0.85 * a * e))
            c.drawRect(skia.Rect.MakeLTRB(er.left(), er.top() + 8, er.right() - h / 2, er.top() + 24),
                       paint((255, 255, 255), 0.35 * a * e))
        c.drawCircle(x1 - h * 0.1, self.y, h * 0.55, rad(x1 - h * 0.3, self.y - h * 0.3, h, [BRASS_HI, BRASS_LO]))


class GiftTag(It):
    """A kraft gift tag on a red string from a nail, with BONUS stamped on it; strike = t: a red grease-pencil stroke
    cuts through the word."""
    z = 46

    def __init__(self, x, y, w, h, text, size, t_in=-5.0, rot=-5.0, strike=None, nail=None):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.w, self.h, self.text, self.size, self.rot = x, y, w, h, text, size, rot
        self.strike, self.nail = strike, nail

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w, self.y - self.h - 900, self.x + self.w, self.y + self.h + 300)

    def cues(self):
        return []

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.25)
        if a <= 0.01:
            return
        sw = 1.2 * math.sin(t * 1.3 + 0.4) if self.t_in <= -1 else 1.2 * math.sin((t - self.t_in) * 1.3)
        x0, y0 = self.x - self.w / 2, self.y - self.h / 2
        hx, hy = x0 + 150, self.y                                            # the hole
        if self.nail:
            nx, ny = self.nail
            c.drawCircle(nx + 10, ny + 16, 30, paint(SHADOW, 0.6 * a, blur=10))
        c.save()
        c.translate(hx, hy)
        c.rotate(self.rot + sw)
        c.translate(-hx, -hy)
        p = skia.Path()
        cut = self.h * 0.32
        p.moveTo(x0 + cut, y0)
        p.lineTo(x0 + self.w, y0)
        p.lineTo(x0 + self.w, y0 + self.h)
        p.lineTo(x0 + cut, y0 + self.h)
        p.lineTo(x0, y0 + self.h - cut)
        p.lineTo(x0, y0 + cut)
        p.close()
        sp = skia.Path(p)
        sp.offset(40, 70)
        c.drawPath(sp, paint(SHADOW, 0.6 * a, blur=40))
        b = p.computeTightBounds()
        c.saveLayer(b.makeOutset(10, 10), None)
        c.drawPath(p, paint((196, 160, 112), a))
        modulate(c, res, "kraft", 256, b, 600.0, 1.0, ox=x0, oy=y0)
        c.restore()
        c.drawPath(p, paint((120, 90, 56), 0.5 * a, stroke=8))
        c.drawCircle(hx, hy, 70, paint((200, 190, 170), a))                       # the eyelet
        c.drawCircle(hx, hy, 70, paint((120, 110, 96), a, stroke=16))
        c.drawCircle(hx, hy, 42, paint((40, 26, 20), a))
        tx = (hx + 120 + x0 + self.w) / 2
        ty = self.y + cap("sign") * self.size / 2
        dtext(c, res, self.text, tx, ty, self.size, "sign", paint((36, 24, 18), 0.88 * a), 0.02, "center")
        if self.strike is not None and t >= self.strike:
            u = ease_out_cubic(ramp(t, self.strike, 0.28))
            tw_ = mw(self.text, self.size, "sign", 0.02)
            xa, xb = tx - tw_ / 2 - 120, tx + tw_ / 2 + 120
            ya, yb = ty - cap("sign") * self.size * 0.15, ty - cap("sign") * self.size * 0.75
            pp = skia.Path()
            pp.moveTo(xa, ya)
            n = 14
            for i in range(1, n + 1):
                f = i / n * u
                pp.lineTo(xa + (xb - xa) * f, ya + (yb - ya) * f + 14 * jit(7, i))
            st = paint(RED, 0.95 * a, stroke=58)
            st.setStrokeCap(skia.Paint.kRound_Cap)
            st.setStrokeJoin(skia.Paint.kRound_Join)
            c.drawPath(pp, st)
            c.drawPath(pp, paint((255, 150, 130), 0.25 * a, stroke=16))
        c.restore()
        if self.nail:                                                         # the string, from the hole to the nail
            hx2 = hx + (0 if not self.rot else 0)
            sp_ = skia.Path()
            sp_.moveTo(hx2, hy - 40)
            sp_.quadTo((hx2 + nx) / 2 - 40, (hy + ny) / 2, nx, ny)
            c.drawPath(sp_, paint(SHADOW, 0.45 * a, stroke=16, blur=8))
            c.drawPath(sp_, paint((190, 36, 30), a, stroke=14))
            c.drawCircle(nx, ny, 26, rad(nx - 8, ny - 8, 40, [(170, 164, 150), (60, 56, 50)]))


STUB_ROWS = [("GROSS PAY", 0.86), ("FEDERAL INCOME TAX WITHHELD", 0.30), ("SOCIAL SECURITY TAX", 0.24),
             ("MEDICARE TAX", 0.14), ("STATE INCOME TAX", 0.18), ("NET PAY", 0.62)]


class Stub(It):
    """A generic pay stub (an illustration, labelled so), pinned to the brick. Amounts are grey bars, never numbers.
    ring = t: the federal-withholding row is circled in red grease pencil."""
    z = 42

    def __init__(self, x, y, w, h, t_in, rot=1.2, ring=None, head="PAY STUB", note=F.C_ILLU):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.w, self.h, self.rot, self.ring, self.head, self.note = x, y, w, h, rot, ring, head, note

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w, self.y - self.h, self.x + self.w, self.y + self.h)

    def cues(self):
        return []

    def row_y(self, i):
        return self.y - self.h / 2 + 540 + i * 215

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.25)
        if a <= 0.01:
            return
        k = 1.0 if self.t_in <= -1 else ease_out_cubic(ramp(t, self.t_in, 0.35))
        c.save()
        c.translate(self.x, self.y + 120 * (1 - k))
        c.rotate(self.rot)
        c.translate(-self.x, -self.y)
        r = skia.Rect.MakeLTRB(self.x - self.w / 2, self.y - self.h / 2, self.x + self.w / 2, self.y + self.h / 2)
        soft_shadow(c, res, r, 0.7 * a, grow=0.04, dx=40, dy=60)
        c.saveLayer(r, None)
        c.drawRect(r, paint((236, 232, 220), a))
        modulate(c, res, "paper", 512, r, 900.0, 1.0, ox=r.left(), oy=r.top())
        c.restore()
        ink = (40, 38, 36)
        mute = (120, 116, 108)
        x0 = r.left() + 150
        dtext(c, res, self.head, x0, r.top() + 260, 175, "lab", paint(ink, 0.92 * a), 0.05)
        nw = mw(self.note, 120, "lab", 0.12)
        nr = skia.Rect.MakeLTRB(r.right() - 150 - nw - 50, r.top() + 130, r.right() - 150, r.top() + 300)
        c.drawRect(nr, paint(INK_R, 0.85 * a, stroke=10))
        dtext(c, res, self.note, nr.left() + 25, nr.bottom() - 48, 120, "lab", paint(INK_R, 0.9 * a), 0.12)
        c.drawRect(skia.Rect.MakeLTRB(x0, r.top() + 340, r.right() - 150, r.top() + 352), paint(ink, 0.7 * a))
        for i, (lbl, v) in enumerate(STUB_ROWS):
            y = self.row_y(i)
            hot = i == 1
            dtext(c, res, lbl, x0, y, 142 if hot else 150, "lab" if hot else "labs", paint(ink if hot else mute, 0.92 * a),
                  0.03)
            bw = 900 * (v if not hot else 0.2)
            c.drawRect(skia.Rect.MakeLTRB(r.right() - 150 - bw, y - 100, r.right() - 150, y - 10),
                       paint((150, 146, 138) if not hot else (90, 86, 80), 0.8 * a))
            if i < len(STUB_ROWS) - 1:
                c.drawRect(skia.Rect.MakeLTRB(x0, y + 70, r.right() - 150, y + 74), paint(mute, 0.4 * a))
        for (px, py) in ((r.left() + 90, r.top() + 90), (r.right() - 90, r.top() + 90)):   # push pins
            c.drawCircle(px + 14, py + 24, 46, paint(SHADOW, 0.6 * a, blur=12))
            c.drawCircle(px, py, 44, rad(px - 14, py - 14, 70, [(250, 120, 100), (150, 24, 20)]))
        if self.ring is not None and t >= self.ring:                        # the red ring round the withheld row
            u = ease_out_cubic(ramp(t, self.ring, 0.45))
            y = self.row_y(1) - 52
            cx_, rx, ry = self.x, self.w / 2 - 40, 112
            pp = skia.Path()
            n = 72
            for i in range(int(n * 1.06 * u) + 1):                      # a squarish loop round the whole row
                ang = -math.pi * 0.95 + 2 * math.pi * i / n
                ca, sa = math.cos(ang), math.sin(ang)
                rr = 1 + 0.02 * jit(11, i)
                px = cx_ + rx * rr * math.copysign(abs(ca) ** 0.5, ca)
                py = y + ry * rr * math.copysign(abs(sa) ** 0.5, sa) + 10 * i / n
                if i == 0:
                    pp.moveTo(px, py)
                else:
                    pp.lineTo(px, py)
            st = paint(RED, 0.92 * a, stroke=30)
            st.setStrokeCap(skia.Paint.kRound_Cap)
            st.setStrokeJoin(skia.Paint.kRound_Join)
            c.drawPath(pp, st)
        c.restore()


class Plate(It):
    """A screwed-on plate: brass (engraved black) or enamel (green / red, cream letters). rows: (text, size, font,
    dy (baseline from the top), t). (x, y) = the centre top. It is set on the wall at t_in (a small drop)."""
    z = 46

    def __init__(self, x, y, w, h, rows, t_in=-5.0, kind="brass"):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.w, self.h, self.rows, self.kind = x, y, w, h, list(rows), kind

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w / 2 - 300, self.y - 300, self.x + self.w / 2 + 300,
                                  self.y + self.h + 300)

    def cues(self):
        return []

    def draw(self, c, res, t):
        a = self.fade(t)
        k = 1.0 if self.t_in <= -1 else ease_out_cubic(ramp(t, self.t_in, 0.22))
        if a * k <= 0.01:
            return
        dy = -60 * (1 - k)
        r = skia.Rect.MakeLTRB(self.x - self.w / 2, self.y + dy, self.x + self.w / 2, self.y + self.h + dy)
        rr = skia.RRect.MakeRectXY(r, 40, 40)
        c.drawRRect(skia.RRect.MakeRectXY(r.makeOffset(30, 50), 40, 40), paint(SHADOW, 0.7 * a * k, blur=40))
        if self.kind == "brass":
            p = lin(r.left(), r.top(), r.right(), r.bottom(), [(240, 206, 120), (196, 148, 62), (226, 186, 100),
                                                               (150, 104, 40)], [0.0, 0.4, 0.7, 1.0])
            ink, sub = (34, 22, 10), (70, 48, 20)
        elif self.kind == "green":
            p = lin(r.left(), r.top(), r.right(), r.bottom(), [(40, 132, 76), (24, 102, 56), (34, 120, 68)])
            ink, sub = (246, 240, 220), (214, 236, 214)
        else:
            p = lin(r.left(), r.top(), r.right(), r.bottom(), [(206, 50, 36), (170, 30, 22), (192, 42, 30)])
            ink, sub = (250, 244, 230), (250, 228, 216)
        p.setAlphaf(a * k)
        c.drawRRect(rr, p)
        c.drawRRect(skia.RRect.MakeRectXY(r.makeInset(40, 40), 24, 24),
                    paint(ink if self.kind != "brass" else (110, 76, 30), 0.55 * a * k, stroke=10))
        c.drawRect(skia.Rect.MakeLTRB(r.left() + 30, r.top() + 14, r.right() - 30, r.top() + 34),
                   paint((255, 255, 255), 0.25 * a * k))
        for (sx, sy) in ((r.left() + 80, r.top() + 80), (r.right() - 80, r.top() + 80), (r.left() + 80, r.bottom() - 80),
                         (r.right() - 80, r.bottom() - 80)):
            screw(c, sx, sy, 26, a * k, sx * 0.3)
        for i, row in enumerate(self.rows):
            text, size, font, ry, tr = row[:5]
            if tr is not None and t < tr:
                continue
            u = 1.0 if tr is None else ease_out_cubic(ramp(t, tr, 0.15))
            dtext(c, res, text, self.x, r.top() + ry, size, font, paint(ink if i == 0 else sub, 0.95 * a * k * u),
                  0.04 if font != "sign" else 0.01, "center")


class Tray(It):
    """A dark oak tray on the wall shelf: (x, y) = the centre of its top edge; tokens drop into it."""
    z = 43

    def __init__(self, x, y, w, h, t_in):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.w, self.h = x, y, w, h

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w / 2 - 200, self.y - 600, self.x + self.w / 2 + 200, self.y + self.h + 300)

    def cues(self):
        return []

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.25)
        if a <= 0.01:
            return
        r = skia.Rect.MakeLTRB(self.x - self.w / 2, self.y, self.x + self.w / 2, self.y + self.h)
        c.drawRect(r.makeOffset(30, 60), paint(SHADOW, 0.7 * a, blur=40))
        c.drawRect(r, lin(0, r.top(), 0, r.bottom(), [(92, 60, 36), (64, 40, 24), (44, 28, 18)]))
        for k in range(5):
            yy = r.top() + (k + 0.5) * self.h / 5 + 10 * jit(2, k)
            c.drawLine(r.left(), yy, r.right(), yy, paint((30, 18, 10), 0.35 * a, stroke=6))
        c.drawRect(skia.Rect.MakeLTRB(r.left(), r.top(), r.right(), r.top() + 22), paint((150, 110, 70), 0.6 * a))
        c.drawRect(r, paint((20, 12, 8), 0.8 * a, stroke=10))


class Tokens(It):
    """Brass tokens, one per month, dropping into the trays: drops = [(x, y_rest, t, label)]."""
    z = 44

    def __init__(self, drops, r=112.0, fall=900.0):
        super().__init__(min(d[2] for d in drops) - 0.5, None, None, True)
        self.drops, self.r, self.fall = drops, r, fall

    def bounds(self, res):
        xs = [d[0] for d in self.drops]
        ys = [d[1] for d in self.drops]
        return skia.Rect.MakeLTRB(min(xs) - 300, min(ys) - self.fall - 300, max(xs) + 300, max(ys) + 300)

    def cues(self):
        return []

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        r = self.r
        for (x, y1, td, lbl) in self.drops:
            if t < td - 0.32:
                continue
            u = ramp(t, td - 0.32, 0.32)
            y = y1 - self.fall * (1 - u * u)
            if u >= 1.0:
                b = ramp(t, td, 0.25)
                y = y1 - 60 * math.sin(math.pi * b) * (1 - b)
            g = min(1.0, u * 3)
            c.drawOval(skia.Rect.MakeLTRB(x - r + 20, y - r * 0.6 + 50, x + r + 30, y + r * 0.6 + 70),
                       paint(SHADOW, 0.55 * a * g, blur=20))
            c.drawCircle(x, y, r, rad(x - r * 0.35, y - r * 0.4, r * 1.8, [BRASS_HI, BRASS, BRASS_LO]))
            c.drawCircle(x, y, r * 0.8, paint((120, 80, 30), 0.6 * a * g, stroke=8))
            dtext(c, res, lbl, x, y + cap("lab") * 64 / 2, 64, "lab", paint((70, 46, 16), 0.9 * a * g), 0.04,
                  "center")


class Movement(It):
    """The clock movement: a green-painted iron frame on an iron bed, brass wheels turning (periodic over the film:
    each wheel turns a whole number of teeth), the escapement ticking with the pendulum, the pendulum swinging below
    (period = the film's length / n)."""
    z = 38

    def __init__(self, x, y, w, period, amp=4.2):
        super().__init__(-5.0, None, None, False)
        self.x, self.y, self.w, self.period, self.amp = x, y, w, period, amp

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w, self.y - 1400, self.x + self.w, self.y + 3400)

    def swing(self, t):
        return self.amp * math.sin(2 * math.pi * t / self.period)

    def beats(self, t):
        """Whole pendulum beats so far (one at each extreme) -> the escape wheel's tooth count."""
        return math.floor(2 * t / self.period + 0.5)

    @staticmethod
    def gear(c, x, y, r, teeth, ang, a, rgb=BRASS, spokes=4, hub=0.18):
        p = skia.Path()
        n = teeth * 2
        for i in range(n + 1):
            th = math.radians(ang) + 2 * math.pi * i / n
            rr = r if i % 2 == 0 else r * (1 - 0.06 - 2.2 / teeth)
            px, py = x + rr * math.cos(th), y + rr * math.sin(th)
            if i == 0:
                p.moveTo(px, py)
            else:
                p.lineTo(px, py)
        p.close()
        sp = skia.Path(p)
        sp.offset(r * 0.05, r * 0.08)
        c.drawPath(sp, paint(SHADOW, 0.55 * a, blur=r * 0.05))
        g = rad(x - r * 0.4, y - r * 0.45, r * 1.9, [BRASS_HI, rgb, BRASS_LO])
        g.setAlphaf(a)
        c.drawPath(p, g)
        if spokes:                                                          # crossings: cut-outs between spokes
            c.save()
            c.translate(x, y)
            c.rotate(ang)
            inner = r * 0.78
            for k in range(spokes):
                a0 = 360.0 / spokes * k + 12
                hole = skia.Path()
                hole.arcTo(skia.Rect.MakeLTRB(-inner, -inner, inner, inner), a0, 360.0 / spokes - 24, True)
                hole.arcTo(skia.Rect.MakeLTRB(-r * 0.3, -r * 0.3, r * 0.3, r * 0.3), a0 + 360.0 / spokes - 24,
                           -(360.0 / spokes - 24), False)
                hole.close()
                c.drawPath(hole, paint((26, 30, 24), 0.92 * a))
            c.restore()
        c.drawCircle(x, y, r * hub, rad(x - r * 0.05, y - r * 0.05, r * hub * 2, [(230, 200, 130), (120, 80, 30)]))
        c.drawCircle(x, y, r * hub * 0.35, paint((40, 36, 30), a))

    def draw(self, c, res, t):
        x, y, w = self.x, self.y, self.w
        a = 1.0
        # the pendulum, behind the frame: rod down through the floor slot, a bob
        th = math.radians(self.swing(t))
        px, py = x + 380, y + 380
        L = 2600.0
        bx, by = px + L * math.sin(th), py + L * math.cos(th)
        c.drawLine(px + 20, py + 30, bx + 20, by + 30, paint(SHADOW, 0.5, stroke=40, blur=16))
        c.drawLine(px, py, bx, by, lin(px - 20, 0, px + 20, 0, [(120, 116, 108), (200, 196, 186), (90, 86, 80)]))
        c.drawLine(px, py, bx, by, paint((150, 146, 136), 1.0, stroke=30))
        c.drawCircle(bx + 30, by + 50, 330, paint(SHADOW, 0.55, blur=40))
        c.drawCircle(bx, by, 320, rad(bx - 110, by - 120, 560, [(110, 104, 96), (48, 46, 42), (24, 22, 20)]))
        c.drawCircle(bx, by, 320, paint((10, 10, 10), 0.8, stroke=12))
        # the bed and the frame (green-painted iron)
        bed = skia.Rect.MakeLTRB(x - w / 2, y + 520, x + w / 2, y + 700)
        c.drawRect(bed.makeOffset(30, 60), paint(SHADOW, 0.7, blur=40))
        c.drawRect(bed, lin(0, bed.top(), 0, bed.bottom(), [(70, 66, 60), (40, 38, 34), (26, 24, 22)]))
        for fx in (bed.left() + 200, bed.right() - 200):                        # feet
            c.drawRect(skia.Rect.MakeLTRB(fx - 120, bed.bottom(), fx + 120, BOARD.FLOOR_Y), paint((30, 28, 26), 1.0))
        fr = skia.Path()
        fr.addRect(skia.Rect.MakeLTRB(x - w / 2 + 120, y - 760, x + w / 2 - 120, y + 520))
        fr.addRect(skia.Rect.MakeLTRB(x - w / 2 + 230, y - 650, x + w / 2 - 230, y + 410))
        fr.setFillType(skia.PathFillType.kEvenOdd)
        sh = skia.Path(fr)
        sh.offset(30, 50)
        c.drawPath(sh, paint(SHADOW, 0.6, blur=30))
        c.drawPath(fr, paint((40, 84, 58), 1.0))
        c.drawPath(fr, paint((16, 34, 24), 0.8, stroke=10))
        c.drawRect(skia.Rect.MakeLTRB(x - w / 2 + 120, y - 760, x + w / 2 - 120, y - 735), paint((150, 200, 160), 0.25))
        for (sx, sy) in ((x - w / 2 + 175, y - 705), (x + w / 2 - 175, y - 705), (x - w / 2 + 175, y + 465),
                         (x + w / 2 - 175, y + 465)):
            c.drawCircle(sx, sy, 24, rad(sx - 8, sy - 8, 36, [(150, 170, 150), (30, 50, 36)]))
        # the wheels (rotation: whole teeth over the film)
        D = DUR
        nb = self.beats(t)
        esc = nb * 360.0 / 30                                             # escape wheel: 30 teeth, one per beat
        great = 360.0 / 96 * 2 * t / D                                    # 2 teeth in the film
        second = -360.0 / 64 * 6 * t / D
        third = 360.0 / 48 * 12 * t / D
        self.gear(c, x - 520, y - 40, 560, 96, great, a, spokes=4)
        self.gear(c, x - 520, y - 40, 150, 12, -great * 8, a, spokes=0, hub=0.3)
        self.gear(c, x + 180, y - 260, 340, 64, second, a, spokes=4)
        self.gear(c, x + 520, y + 140, 230, 48, third, a, spokes=4)
        self.gear(c, x + 380, y - 520, 200, 30, esc, a, rgb=(220, 170, 80), spokes=3)
        # the anchor of the escapement, rocking with the pendulum
        c.save()
        c.translate(x + 380, y - 300)
        c.rotate(self.swing(t) * 2.2)
        ap = skia.Path()
        ap.moveTo(-230, -150)
        ap.quadTo(0, -40, 230, -150)
        c.drawPath(ap, paint((70, 68, 64), 1.0, stroke=36))
        c.drawLine(0, -80, 0, 680, paint((90, 88, 82), 1.0, stroke=26))
        c.restore()


# ------------------------------------------------------------------ the bands and the fixed lines
class Band(Item):
    """Bottom: from y down, the brick in deep night (opaque: nothing behind the captions). Top: a faint shade."""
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
            mp = paint((40, 34, 30), 1.0)
            mp.setBlendMode(skia.BlendMode.kMultiply)
            c.drawRect(r, mp)
            c.drawRect(r, lin(0, y0, 0, Hh, [(0, 0, 0, 70), (0, 0, 0, 120), (0, 0, 0, 160)], [0.0, 0.4, 1.0]))
        else:
            c.drawRect(r, lin(0, 0, 0, y0, [(0, 0, 0, 90), (0, 0, 0, 20)]))
        mk = lin(0, y0, 0, y1, [(0, 0, 0, 0), (0, 0, 0, 255)])
        mk.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(skia.Rect.MakeLTRB(0, min(y0, y1), W, max(y0, y1)), mk)
        c.restore()
        c.restore()


class Disclaimer(Item):
    """The fixed lines just under the scene, all film long, in light type on the shaded brick."""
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
            dtext(c, res, s, x, y, fs, "labs", paint((238, 230, 214), 0.95), 0.02, "center")
        c.restore()


# ------------------------------------------------------------------ the film
def build_film(doc):
    global DUR
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    DUR = dur
    BOARD.make()
    look = dict(board="charcoal.png", bg=BG, grade=(1.02, 1.0, 0.97), grain=0.016, glow=0.16, vignette=0.36,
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
    t1_doll, t1_avg, t1_good = W(1, "dollars:"), W(1, "average"), W(1, "Good")
    t2_avg, t2_hund, t2_mill, t2_ref = W(2, "Averaged"), W(2, "hundred"), W(2, "million"), W(2, "refunds.")
    t3_up, t3_three, t3_tw, t3_tf = W(3, "Up"), W(3, "three"), W(3, "twenty"), W(3, "twenty-five.")
    t4_ref, t4_isnt, t4_bonus = W(4, "refund"), W(4, "isn't"), W(4, "bonus.")
    t5_own, t5_pay, t5_with, t5_high, t5_year = W(5, "own"), W(5, "pay,"), W(5, "withheld"), W(5, "high"), W(5, "year.")
    t6_two, t6_doll, t6_month = W(6, "two"), W(6, "dollars"), W(6, "month.")
    t7_held, t7_months, t7_paid, t7_no, t7_int = (W(7, "held"), W(7, "months,"), W(7, "paid"), W(7, "no"),
                                                  W(7, "interest."))
    t8_forced, t8_others, t8_update, t8_four = W(8, "forced"), W(8, "Others"), W(8, "update"), W(8, "four.")
    t9_words, t9_bigger, t9_pay, t9_now, t9_smaller, t9_refund, t9_later = (
        W(9, "words:"), W(9, "bigger"), W(9, "paycheck"), W(9, "now,"), W(9, "smaller"), W(9, "refund"), W(9, "later."))
    t10_two, t10_debt, t10_save, t10_every, t10_month = (W(10, "two"), W(10, "debt"), W(10, "savings"), W(10, "every"),
                                                         W(10, "month."))
    t11_smaller, t11_bigger, t11_wins, t11_if, t11_well = (W(11, "smaller"), W(11, "bigger"), W(11, "wins,"),
                                                           W(11, "if"), W(11, "well."))
    t12_cheer = W(12, "cheer")

    owners = {}

    def own_since(key, mark):
        done = {id(i) for v in owners.values() for i in v}
        for it in film.items[mark:]:
            if isinstance(it, It) and id(it) not in done:
                owners.setdefault(key, []).append(it)

    # ============================================================ A HOOK: the dial (frame 0; lines 1, 12)
    mark = len(film.items)
    num_s = min(760.0, fit(F.A_BIG, 2280, "sign"))
    y_num = DY - 330                                             # the number's baseline (above the hub)
    kick_s = 175.0
    y_kick = y_num - cap("sign") * num_s - 150
    q1_s = min(250.0, fit(F.A_Q1, 2700, "sign", 0.01))
    q2_s = min(380.0, fit(F.A_Q2, 2450, "sign", 0.01))
    y_q1 = DY + 330 + cap("sign") * q1_s
    y_q2 = y_q1 + 120 + cap("sign") * q2_s
    hook_num = add(GlassType(DX, 0.0, [
        dict(text=F.A_KICK, dy=y_kick, size=kick_s, kind="ink", font="lab", track=0.08),
        dict(text=F.A_BIG, dy=y_num, size=num_s, kind="ink"),
    ]))
    hook_q = add(GlassType(DX, 0.0, [
        dict(text=F.A_Q1, dy=y_q1, size=q1_s, kind="ink", track=0.01),
        dict(text=F.A_Q2, dy=y_q2, size=q2_s, kind="inkr", track=0.01),
    ]))
    n_s = 185.0
    y_n1 = DY + RI + 120 + cap("lab") * n_s
    y_n2 = y_n1 + 90 + cap("lab") * n_s
    hook_note = add(Type(DX, 0.0, [
        dict(text="2026 FILING SEASON", dy=y_n1, size=n_s, kind="mute", font="lab", track=0.06),
        dict(text=F.AS_OF + F.DOT + "IRS", dy=y_n2, size=n_s, kind="mute", font="lab", track=0.06),
    ]))
    bA = (-RI - 40, DY - RI - 60, RI + 40, y_n2 + 90)
    own_since("A", mark)

    # ============================================================ B THE SEASON (lines 2, 3)
    mark = len(film.items)
    xb0, xb1 = XB - 1700, XB + 1700
    yB0 = -6650.0
    hb_s = min(250.0, fit(F.B_HEAD, 3300, "lab", 0.04))
    yb1 = yB0 + cap("lab") * hb_s
    big_s = min(1000.0, fit("110.8", 3000, "sign"))
    yb2 = yb1 + 200 + cap("sign") * big_s
    yb3 = yb2 + 150 + cap("lab") * 250
    add(Type(XB, 0.0, [
        dict(text=F.B_HEAD, dy=yb1, size=hb_s, kind="paint", font="lab", track=0.04, t=L(2) - 0.35, wipe=True),
        dict(text=F.B_REF.split(" ")[0], dy=yb2, size=big_s, kind="brass", t=t2_hund - 0.03, ph=True, ph_t=L(2) - 0.3),
        dict(text=F.B_REF.split(" ")[1] + " " + F.B_REF2, dy=yb3, size=250, kind="paint", font="lab", track=0.05,
             t=t2_mill - 0.05, wipe=True),
    ]))
    yb4 = yb3 + 330 + cap("lab") * 210
    add(Type(xb0, 0.0, [dict(text=F.B_KEY, dy=yb4, size=210, kind="mute", font="lab", align="left", track=0.08,
                             t=L(3) - 0.3)], w=2000))
    ROD_L = 3300.0
    kpx = ROD_L / F.AVG_2026
    rows_y = []
    rods = []
    for i, (yr, val, _) in enumerate(F.B_ROWS):
        yv = yb4 + 230 + i * 720 + cap("sign") * 330
        yr_ = yv + 150
        rows_y.append(yr_)
        tv = t3_three - 0.03 if i == 0 else L(3) - 0.25
        add(Type(xb0, 0.0, [
            dict(text=yr, dy=yv, size=250, kind="paint", font="lab", align="left", track=0.05, t=tv - 0.1),
            dict(text=val, dy=yv, size=330, kind="paint", align="right", dx=F.AVG_2026 * kpx if i else F.AVG_2025 * kpx,
                 t=tv, ph=(i == 0), ph_t=L(3) - 0.3),
        ], w=3400))
        extra = (1 - F.AVG_2025 / F.AVG_2026, GREEN, t3_tf - 0.1) if i == 1 else None
        rods.append(add(Rod(xb0, yr_, (F.AVG_2025 if i == 0 else F.AVG_2026) * kpx, tv - 0.05, extra=extra)))
    yb5 = rows_y[1] + 150 + cap("sign") * 330
    add(Type(xb1, 0.0, [dict(text=F.B_PCT, dy=yb5, size=330, kind="green", align="right", t=t3_tf - 0.05, ph=True,
                             ph_t=t3_three + 0.2)], w=1500))
    yb6 = yb5 + 120 + cap("labs") * 160
    add(Type(xb0, 0.0, [dict(text="IRS" + F.DOT + "THROUGH OCT 17, 2025 / OCT 16, 2026", dy=yb6, size=160,
                             kind="mute", font="labs", align="left", track=0.05, t=t3_tw)], w=2000))
    bB2 = (xb0 - 60, yB0 - 60, xb1 + 60, yb3 + 120)
    bB3 = (xb0 - 60, yB0 - 60, xb1 + 60, yb6 + 120)
    own_since("B", mark)

    # ============================================================ C THE REFRAME (lines 4, 5)
    mark = len(film.items)
    xc0, xc1 = XC - 1700, XC + 1700
    tag = add(GiftTag(XC + 120, -5850.0, 2300, 1000, F.C_BONUS, 420, t_in=L(4) - 0.45, rot=-5.0, strike=t4_isnt + 0.05,
                      nail=(XC - 700, -6700.0)))
    ync = -5050.0 + cap("sign") * 330
    add(Type(XC, 0.0, [dict(text=F.C_NOT, dy=ync, size=330, kind="red", t=t4_bonus - 0.05, wipe=True)]))
    own_since("C4", mark)
    mark = len(film.items)
    stub = add(Stub(XC, -3650.0, 3150, 1700, t_in=L(5) - 0.25, rot=1.0, ring=t5_with - 0.05))
    ys1 = -2560.0 + cap("sign") * 300
    ys2 = ys1 + 110 + cap("sign") * 300
    add(Type(XC, 0.0, [
        dict(text=F.C_OWN, dy=ys1, size=300, kind="paint", t=t5_own - 0.05, wipe=True),
        dict(text=F.C_OWN2, dy=ys2, size=min(300.0, fit(F.C_OWN2, 3300, "sign")), kind="red", t=t5_high - 0.05,
             wipe=True),
    ], w=3400))
    bC4 = (xc0 - 60, -6760.0, xc1 + 60, ync + 140)
    bC5 = (xc0 - 60, -4560.0, xc1 + 60, ys2 + 140)
    own_since("C", mark)

    # ============================================================ D THE DIAL: months, no interest (lines 6, 7)
    mark = len(film.items)
    t_f0 = L(6) - 0.15
    t_f1 = t6_two - 0.05
    t_drain0 = L(10) + 0.2                                      # off camera: the panes empty as the tokens drop
    fills = [(t_f0 + (t_f1 - t_f0) * k / 11, t_drain0 + 0.12 * k) for k in range(12)]
    labels = [(m[0], fills[k][0] + 0.03, t_drain0 + 0.12 * k) for k, m in enumerate(F.D_MONTHS)]
    dial = add(Dial(fills, chase=(t7_held - 0.1, t7_months + 0.3), pulses=[t1_doll - 0.05, t1_good, t12_cheer + 0.3],
                    labels=labels))
    dv_s = min(420.0, fit(F.D_PANE, 2000, "sign"))
    y_d1 = DY + 300 + cap("lab") * 210
    y_d2 = y_d1 + 110 + cap("sign") * dv_s
    y_d3 = y_d2 + 70 + cap("lab") * 190
    d_rows = add(GlassType(DX, 0.0, [
        dict(text=F.DIV + " 12 MONTHS =", dy=y_d1, size=210, kind="ink", font="lab", track=0.06, t=L(6) - 0.1),
        dict(text=F.D_PANE, dy=y_d2, size=dv_s, kind="inkr", t=t6_two - 0.03, ph=True, ph_t=L(6) - 0.1),
        dict(text=F.D_A_MONTH, dy=y_d3, size=190, kind="ink", font="lab", track=0.1, t=t6_doll),
    ]))
    add(Type(DX, 0.0, [dict(text=F.D_KEY, dy=y_n1, size=n_s, kind="paint", font="lab", track=0.06, t=t6_two + 0.25,
                            wipe=True, t_off=L(7) - 0.2)]))
    # the red enamel sign under the dial (line 7)
    sgn_y = DY + RI + 230
    sign = add(Plate(DX, sgn_y, 2700, 1060, [
        (F.D_INT.split(" ")[0], 560, "sign", 120 + cap("sign") * 560, t7_no - 0.03),
        (F.D_INT.split(" ")[1], 230, "lab", 120 + cap("sign") * 560 + 150 + cap("lab") * 230, L(7) + 0.2),
    ], t_in=L(7) - 0.3, kind="red"))
    y_d4 = sgn_y + 1060 + 120 + cap("lab") * 175
    add(Type(DX, 0.0, [dict(text=F.D_INT2, dy=y_d4, size=175, kind="mute", font="lab", track=0.05, t=t7_int,
                            wipe=True, max_w=3300)]))
    bD6 = bA
    bD7 = (-RI - 40, DY - RI - 50, RI + 40, y_d4 + 110)     # pull back: the whole dial and the sign
    own_since("D", mark)

    # ============================================================ E THE CHOICE (lines 8, 9)
    mark = len(film.items)
    mv = add(Movement(0.0, -150.0, 2400, period=dur / max(1, round(dur / 2.4))))
    p1y = -1820.0
    add(Plate(DX, p1y, 3300, 640, [
        (F.E_L, 280, "sign", 110 + cap("sign") * 280, None),
        (F.E_L2, 170, "lab", 110 + cap("sign") * 280 + 110 + cap("lab") * 170, t8_forced + 0.25),
    ], t_in=t8_forced - 0.12, kind="brass"))
    p2y = p1y + 740
    add(Plate(DX, p2y, 3300, 640, [
        (F.E_R, 280, "sign", 110 + cap("sign") * 280, None),
        (F.E_R2, 170, "lab", 110 + cap("sign") * 280 + 110 + cap("lab") * 170, t8_update + 0.3),
    ], t_in=t8_update - 0.12, kind="green"))
    bE8 = (-1760.0, p1y - 60, 1760.0, 1000.0)            # deep enough that the dial's rim stays out of the frame
    q_lines = F.E_Q.split("|")
    q_parts = [q_lines[0].split(" ")[0] + " " + q_lines[0].split(" ")[1], " ".join(q_lines[0].split(" ")[2:]),
               " ".join(q_lines[1].split(" ")[:3]), " ".join(q_lines[1].split(" ")[3:])]
    assert " ".join(q_parts) == F.E_Q.replace("|", " "), q_parts
    q_s = min(330.0, min(fit(s, 3250, "sign", 0.01) for s in q_parts))
    yq = -1700.0
    q_rows = []
    q_t = [t9_bigger - 0.06, t9_pay - 0.06, t9_smaller - 0.12, t9_refund - 0.06]
    for i, s in enumerate(q_parts):
        yq_i = yq + cap("sign") * q_s + i * (cap("sign") * q_s + 120)
        q_rows.append(dict(text=s, dy=yq_i, size=q_s, kind="green" if i < 2 else "paint", align="left", track=0.01,
                           t=q_t[i], wipe=True, wdur=0.25))
    add(Type(xc0, 0.0, q_rows, w=3400))
    yq_src = q_rows[-1]["dy"] + 140 + cap("lab") * 175
    add(Type(xc0, 0.0, [dict(text=F.E_SRC, dy=yq_src, size=175, kind="mute", font="lab", align="left", track=0.06,
                             t=t9_words)], w=3000))
    q_w = max([mw(r["text"], r["size"], "sign", 0.01) for r in q_rows] + [mw(F.E_SRC, 175, "lab", 0.06)])
    bE9 = (xc0 - 80, yq - 80, xc0 + q_w + 80, yq_src + 120)
    own_since("E", mark)

    # ============================================================ F THE LESSON (lines 10, 11)
    mark = len(film.items)
    xf0, xf1 = XB - 1700, XB + 1700
    yF0 = -1750.0
    fv_s = min(800.0, fit(F.D_PANE, 3400 - mw(F.D_A_MONTH, 250, "lab", 0.06) - 160, "sign"))
    yf1 = yF0 + cap("sign") * fv_s
    add(Type(xf0, 0.0, [
        dict(text=F.D_PANE, dy=yf1, size=fv_s, kind="brass", align="left", t=t10_two - 0.03, ph=True, ph_t=L(10) - 0.3),
        dict(text=F.D_A_MONTH, dy=yf1, size=250, kind="paint", font="lab", align="right", dx=3400, track=0.06,
             t=t10_two + 0.2, wipe=True),
    ], w=3400))
    tray_y = yf1 + 520
    trays = []
    for i, (lbl, tt) in enumerate(zip(F.F_TO, (t10_debt - 0.06, t10_save - 0.06))):
        tx = xf0 + 800 + i * 1800
        trays.append(add(Tray(tx, tray_y, 1600, 300, L(10) + 0.1 + 0.15 * i)))
        add(Type(tx, 0.0, [dict(text=lbl, dy=tray_y + 300 + 110 + cap("sign") * 250, size=250, kind="paint",
                                t=tt, wipe=True)], w=1600))
    t_tok0, t_tok1 = t10_debt - 0.1, t10_month + 0.1
    drops = []
    for k in range(12):
        side = k % 2
        slot = k // 2
        tx = xf0 + 800 + side * 1800 - 625 + slot * 250
        drops.append((tx, tray_y + 30, t_tok0 + (t_tok1 - t_tok0) * k / 11, F.D_MONTHS[k]))
    add(Tokens(drops))
    yl0 = tray_y + 300 + 110 + cap("sign") * 250 + 330
    ls = min(380.0, fit(F.F_LESSON2, 3300, "sign", 0.01), fit(F.F_LESSON1, 3300, "sign", 0.01))
    yl1 = yl0 + cap("sign") * ls
    yl2 = yl1 + 110 + cap("sign") * ls
    yl3 = yl2 + 120 + cap("lab") * 260
    jan_s = min(165.0, fit(F.F_JAN, 3350, "labs", 0.04))
    yl4 = yl3 + 150 + cap("labs") * jan_s
    add(Type(XB, 0.0, [
        dict(text=F.F_LESSON1, dy=yl1, size=ls, kind="paint", track=0.01, t=t11_smaller - 0.06, wipe=True),
        dict(text=F.F_LESSON2, dy=yl2, size=ls, kind="green", track=0.01, t=t11_bigger - 0.06, wipe=True),
        dict(text=F.F_IF, dy=yl3, size=260, kind="paint", font="lab", track=0.08, t=t11_if - 0.05, wipe=True),
        dict(text=F.F_JAN, dy=yl4, size=jan_s, kind="mute", font="labs", track=0.04, t=t11_wins + 0.05),
    ]))
    bF10 = (xf0 - 60, yF0 - 80, xf1 + 60, tray_y + 300 + 110 + cap("sign") * 250 + 130)
    bF11 = (xf0 - 60, yF0 - 80, xf1 + 60, yl4 + 130)
    own_since("F", mark)

    # ------------------------------------------------------------ the room and the light
    board = Ground()
    film.items[film.items.index(film.board)] = board
    film.board = board
    W_ = (255, 236, 204)
    pools = [(DX, DY, 3300, 3300, (255, 222, 168)), (DX, DY + RI + 900, 2300, 1500, (255, 226, 180)),
             (XB, -5600, 2600, 2300, W_), (XB, -3300, 2600, 2300, W_), (XC, -5600, 2600, 2300, W_),
             (XC, -3300, 2600, 2300, W_), (DX, -900, 2600, 2400, W_), (XC, -900, 2600, 2200, W_),
             (XB, -1000, 2600, 2300, W_), (XB, 1100, 2600, 2000, W_)]
    add(Lights(pools))
    add(Bulbs())

    # ============================================================ camera
    lightA = mid(bA)
    frame(0.0, *bA, rot=-0.06, light=lightA, strength=0.18)
    frame(t1_doll + 0.3, *sh(bA, 0.0, 20.0), rot=-0.04, k=1.012, light=lightA, strength=0.18)
    frame(E(1) + 0.05, *sh(bA, 0.0, -60.0), rot=-0.02, k=1.03, light=lightA, strength=0.18)
    frame(L(2) + 0.35, *bB2, rot=0.05, light=mid(bB2))
    frame(E(2) + 0.02, *sh(bB2, 0.0, 30.0), rot=0.03, k=1.012, light=mid(bB2))
    frame(L(3) + 0.35, *bB3, rot=-0.04, light=mid(bB3))
    frame(E(3) + 0.02, *sh(bB3, 0.0, 30.0), rot=-0.03, k=1.012, light=mid(bB3))
    frame(L(4) + 0.45, *bC4, rot=0.05, light=mid(bC4))
    frame(E(4) + 0.02, *sh(bC4, 0.0, 25.0), rot=0.03, k=1.01, light=mid(bC4))
    frame(L(5) + 0.3, *bC5, rot=-0.04, light=mid(bC5))
    frame(E(5) + 0.02, *sh(bC5, 0.0, 30.0), rot=-0.03, k=1.012, light=mid(bC5))
    frame(L(6) + 0.35, *bD6, rot=0.04, light=lightA, strength=0.18)
    frame(E(6) + 0.02, *sh(bD6, 0.0, 30.0), rot=0.03, k=1.01, light=lightA, strength=0.18)
    frame(L(7) + 0.35, *bD7, rot=-0.04, light=mid(bD7))
    frame(E(7) + 0.02, *sh(bD7, 0.0, 30.0), rot=-0.03, k=1.012, light=mid(bD7))
    frame(L(8) + 0.4, *bE8, rot=0.04, light=mid(bE8))
    frame(E(8) + 0.02, *sh(bE8, 0.0, 30.0), rot=0.03, k=1.012, light=mid(bE8))
    frame(L(9) + 0.35, *bE9, rot=-0.04, light=mid(bE9))
    frame(E(9) + 0.02, *sh(bE9, 0.0, 30.0), rot=-0.03, k=1.012, light=mid(bE9))
    frame(L(10) + 0.4, *bF10, rot=0.04, light=mid(bF10))
    frame(E(10) + 0.02, *sh(bF10, 0.0, 30.0), rot=0.03, k=1.012, light=mid(bF10))
    frame(L(11) + 0.3, *bF11, rot=-0.04, light=mid(bF11))
    t_go = E(11) + 0.08
    frame(t_go, *sh(bF11, 0.0, -20.0), rot=-0.02, k=1.01, light=mid(bF11))
    t_A = E(12) + 0.15
    bG = (-4300.0, -6900.0, 2500.0, 1500.0)                    # the glide: the dial comes into view early
    t_g = (t_go + t_A) / 2 + 0.1
    frame(t_g, *bG, rot=0.03, light=(-2200.0, -3600.0), strength=0.15)
    frame(t_A, *bA, rot=-0.06, light=lightA, strength=0.18)
    # away windows: a cluster is hidden until the camera comes, and fades once it has gone
    leave = dict(A=[(L(2) + 0.1, t_A - 0.7)],
                 B=[(-10.0, L(2) - 0.45), (L(4) + 0.2, None)],
                 C4=[(-10.0, L(4) - 0.5), (L(5) + 0.1, None)],
                 C=[(-10.0, L(4) - 0.5), (L(6) + 0.2, None)],
                 D=[(-10.0, L(6) - 0.3), (L(8) + 0.25, None)],
                 E=[(-10.0, L(8) - 0.5), (L(10) + 0.25, None)],
                 F=[(-10.0, L(10) - 0.45), (t_go + 0.12, None)])
    for key, items in owners.items():
        for it in items:
            it.away = leave[key]
    hook_num.away = None                                       # the dial's value stays all film
    dial.away = None
    mv.away = None
    for it in (hook_q, hook_note):
        it.away = [(L(2) + 0.1, t_A - 0.7)]
    d_rows.away = [(-10.0, L(6) - 0.3), (L(9) + 0.2, None)]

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
    film.cue("impact", t3_tf + 0.02, 0.08)
    film.cue("impact", t7_no + 0.02, 0.10)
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
    brush, brass = [], []
    for it in film.items:
        if isinstance(it, Type) and not isinstance(it, GlassType):
            for r in it.rows:
                if r.get("t") is not None and r["t"] > 0.2:
                    if r.get("kind") == "brass":
                        brass.append(r["t"])
                    else:
                        brush.append((r["t"], r.get("wdur", 0.3) if r.get("wipe") else 0.12, r["size"],
                                      bool(r.get("wipe"))))
        if isinstance(it, Plate) and it.t_in > 0.2:
            brass.append(it.t_in + 0.2)
        if isinstance(it, Rod) and it.t_in > 0.2:
            brass.append(it.t_in + it.dur)
    enamel = [r["t"] for it in film.items if isinstance(it, GlassType) for r in it.rows
              if r.get("t") is not None and r["t"] > 0.2]
    film._sound = dict(sections=(L(2), L(4), L(6), L(8), L(10)), t_A=t_A, brush=brush, brass=brass, enamel=enamel,
                       panes=[f[0] for f in fills], tokens=[d[2] for d in drops], strike=t4_isnt + 0.05,
                       ring=t5_with - 0.05, tag=L(4) - 0.45, stub=L(5) - 0.45, chase=(t7_held - 0.1, t7_months + 0.3),
                       period=mv.period, subs=(t3_tf + 0.02, t7_no + 0.02), chime=[t6_two + 0.05],
                       lesson=L(10), tense=(L(4), L(5) + 1.5))
    film._hits = dict(t0=0.0, l1=E(1) - 0.05, l2=E(2) - 0.05, l3=E(3) - 0.05, l4=E(4) - 0.05, l5=E(5) - 0.05,
                      l6=E(6) - 0.05, l7=E(7) - 0.05, l8=E(8) - 0.05, l9=E(9) - 0.05, l10=E(10) - 0.05,
                      l11=E(11) - 0.05, glide=t_g, loop=t_A, end=dur - 0.03)
    film._timing_report = T.report()
    return film
