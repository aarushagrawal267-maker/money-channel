"""188: JOBS WITHOUT A DEGREE? ELEVATOR INSTALLERS' $109,910 MEDIAN.  Vertical Short (1080x1920) on this film's own
world, THE HOISTWAY AT NIGHT: a two-car lift shaft in a tower going up, seen straight on at night. Board-formed
concrete (form-board grain, tie-hole cones, a pour line at every floor), oiled steel guide rails on brackets at every
floor, plumb wires, stencilled floor numbers on the pillar between the lanes, caged work lamps clamped to the rails
throwing warm pools into cool dark. Big words are sprayed in white marking paint on the concrete (the pores and joints
show through); the elevator installers' figures are hi-vis lime, the electricians' signal blue; small print is
engraved in brushed-steel plates screwed to the wall. Two generic cars ride the rails (no maker, no logo).

  TRUE SCALE  one floor of the shaft = $10,000 a year. The right-hand car's roof is parked at floor 10.99
              ($109,910); the 10-90 range is painted up the pillar from floor 5.93 ($59,270) to 15.89 ($158,890); in
              the chart the left-hand car rides up to floor 6.32 ($63,190) while both lanes' rails light up from the
              ground to the cars. The jobs bars share one scale (24,700 is 3.0% of 821,000).
  Layout (x right, y down, world px; floor k at y = -800 k):
      right lane x 500..4000:  B the way in (floors 0-3.8), D apprenticeship (3.9-9.8), the car (10-11),
                               A the hook (11-15.3), E the catch (17.8-22.8)
      pillar     x -500..500:  floor numbers, the $ scale, C's range bar
      left lane  x -4000..-500: C's range labels (5-17, line 4 only), G the electricians' car and label (chart),
                               H the lesson (9.5-12), F jobs (14.6-19.9)
Camera: A (frame 0) -> drop to B -> pull back to C -> D (down the lane) -> ride up to E -> across to F -> pull back
to the chart G -> H -> glide home to A; the last 0.5 s holds A's frame-0 key (handheld wobble cancelled), so the last
frame is the first.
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
BG = (8, 10, 12)
WHITE = (238, 236, 228)            # marking paint
LIME = (190, 238, 40)              # hi-vis lime: the elevator installers
BLUE = (70, 160, 238)              # signal blue: the electricians
STEEL = (186, 190, 194)            # brushed stainless plates
ENGR = (26, 28, 32)                # engraved, black-filled
RAIL = (52, 56, 60)                # oiled rail steel
RAIL_L = (120, 126, 132)
DIM = (3, 5, 8)
FLOOR = BOARD.FLOOR_PX             # 800 world px = one floor = $10,000 a year
XL, XR = BOARD.XL, BOARD.XR
HALF = BOARD.LANE_W / 2            # 1750
CW = 2900.0                        # the text column inside a lane (between the rails, with room to breathe)
RAILS = [XL - HALF + 130, XL + HALF - 130, XR - HALF + 130, XR + HALF - 130]   # -3870, -630, 630, 3870
RAIL_W = 110.0
CAR_W, CAR_H = 3000.0, 760.0
PIT = 1250.0                       # the pit floor (y)
TOP_Y = -26000.0                   # the shaft goes up past the top of the board
PAD = 0.0
NUM_X = -250.0                     # the floor numbers' column on the pillar

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.085, 0.632
LEFT_F, RIGHT_F = 0.068, 0.865


def fy(k):
    """World y of floor height k (k floors = k x $10,000 a year)."""
    return -k * FLOOR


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


def pad_px(res):
    return 2.5 / max(1e-6, res.screen_scale)


def round_shadow(c, res, x, y, rx, ry, a):
    p = skia.Paint(AntiAlias=True)
    p.setAlphaf(max(0.0, min(1.0, a)))
    p.setColorFilter(skia.ColorFilters.Blend(col((0, 0, 0)), skia.BlendMode.kSrcIn))
    c.drawImageRect(tex(res, "shadow", 128), skia.Rect.MakeLTRB(x - rx, y - ry, x + rx, y + ry), SAMPLING, p)


def soft_shadow(c, res, r, a, dx=18.0, dy=34.0, grow=0.05):
    p = skia.Paint(AntiAlias=True)
    p.setAlphaf(max(0.0, min(1.0, a)))
    p.setColorFilter(skia.ColorFilters.Blend(col((0, 0, 0)), skia.BlendMode.kSrcIn))
    g = max(r.width(), r.height()) * grow + 30
    c.drawImageRect(tex(res, "rshadow", 256), r.makeOffset(dx, dy).makeOutset(g * 0.6, g), SAMPLING, p)


def modulate(c, res, name, full, rect, tw_, ox=0.0, oy=0.0):
    """Multiply what is already in the current layer by a texture (alpha kept). The tiles go into a layer of their
    own first (overlaps would multiply twice and show the seams)."""
    m = skia.Paint()
    m.setBlendMode(skia.BlendMode.kModulate)
    c.save()
    c.clipRect(rect)
    c.saveLayer(rect, m)
    tile_rect(c, tex(res, name, full), rect, tw_, None, ox=ox, oy=oy, pad=pad_px(res))
    c.restore()
    c.restore()


def concrete_relief(c, res, rect):
    """Multiply the current layer by the concrete's relief (pores, joints, tie holes show through paint)."""
    modulate(c, res, "crelief", BOARD.CON_TEX_W, rect, BOARD.CON_TILE_W, ox=-4000.0, oy=0.0)


def screw(c, x, y, r, a):
    c.drawCircle(x + r * 0.12, y + r * 0.18, r * 1.05, paint((0, 0, 0), 0.35 * a, blur=r * 0.3))
    c.drawCircle(x, y, r, rad(x - r * 0.4, y - r * 0.4, r * 1.6, [(236, 238, 240), (150, 154, 160), (70, 74, 80)],
                              [0.0, 0.5, 1.0]))
    p = paint((40, 42, 46), 0.85 * a, stroke=max(2.0, r * 0.22))
    c.drawLine(x - r * 0.55, y, x + r * 0.55, y, p)
    c.drawLine(x, y - r * 0.55, x, y + r * 0.55, p)


def hexbolt(c, x, y, r, a, rgb=(150, 154, 158)):
    pth = skia.Path()
    for i in range(6):
        ang = math.pi / 6 + i * math.pi / 3
        (pth.moveTo if i == 0 else pth.lineTo)(x + r * math.cos(ang), y + r * math.sin(ang))
    pth.close()
    c.save()
    c.translate(r * 0.15, r * 0.25)
    c.drawPath(pth, paint((0, 0, 0), 0.4 * a, blur=r * 0.25))
    c.restore()
    p = rad(x - r * 0.4, y - r * 0.5, r * 1.8, [mix(rgb, (255, 255, 255), 0.4), rgb, mix(rgb, (0, 0, 0), 0.5)],
            [0.0, 0.5, 1.0])
    p.setAlphaf(a)
    c.drawPath(pth, p)
    c.drawCircle(x, y, r * 0.45, paint(mix(rgb, (0, 0, 0), 0.35), 0.8 * a))


class It(Item):
    """Item with AWAY windows: away = [(t_leave, t_back), ...]: hidden from t_leave (a 0.3 s fade) until t_back (a
    0.35 s fade back in; None = for good)."""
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

    def appear(self, t, dur=0.25):
        return 1.0 if self.t_in <= -1.0 else ramp(t, self.t_in, dur)


# ------------------------------------------------------------------ the shaft: concrete, pit, rails, floors
class Wall(Item):
    z = -100

    def __init__(self):
        super().__init__(-5.0, None, None, False)

    def draw(self, c, res, t):
        draw_wall(c, res, res.view)


def draw_wall(c, res, v):
    c.drawRect(v, paint(BG, 1.0))
    c.save()
    c.clipRect(v)
    tile_rect(c, tex(res, "concrete", BOARD.CON_TEX_W), v, BOARD.CON_TILE_W, None, ox=-4000.0, oy=0.0,
              pad=pad_px(res))
    # side walls beyond the shaft: the returns, in shadow
    for x0, x1, gx in ((-9e4, -4000.0, -4000.0), (4000.0, 9e4, 4000.0)):
        r = skia.Rect.MakeLTRB(max(v.left(), x0), v.top(), min(v.right(), x1), v.bottom())
        if r.width() > 0:
            c.drawRect(r, paint((0, 0, 0), 0.58))
            sgn = -1 if gx < 0 else 1
            c.drawRect(skia.Rect.MakeLTRB(min(gx, gx + sgn * 260), v.top(), max(gx, gx + sgn * 260), v.bottom()),
                       lin(gx, 0, gx + sgn * 260, 0, [(0, 0, 0, 120), (0, 0, 0, 0)]))
    # the pillar between the lanes stands proud: a soft shadow on each side into the lanes
    for gx, sgn in ((-500.0, -1), (500.0, 1)):
        c.drawRect(skia.Rect.MakeLTRB(min(gx, gx + sgn * 220), v.top(), max(gx, gx + sgn * 220), v.bottom()),
                   lin(gx, 0, gx + sgn * 220, 0, [(0, 0, 0, 90), (0, 0, 0, 0)]))
        c.drawRect(skia.Rect.MakeLTRB(gx - 6, v.top(), gx + 6, v.bottom()), paint((0, 0, 0), 0.35))
    # the pit below the ground landing: darker, the pit floor with its oil stains
    if v.bottom() > 0:
        r = skia.Rect.MakeLTRB(v.left(), 0, v.right(), v.bottom())
        c.drawRect(r, lin(0, 0, 0, PIT, [(0, 0, 0, 40), (0, 0, 0, 150)]))
        if v.bottom() > PIT:
            pf = skia.Rect.MakeLTRB(v.left(), PIT, v.right(), v.bottom())
            c.drawRect(pf, paint((24, 24, 24), 1.0))
            c.drawRect(skia.Rect.MakeLTRB(v.left(), PIT, v.right(), PIT + 26), paint((70, 70, 66), 0.9))
            for i in range(-6, 7):
                x = i * 700 + 130 * jit(3, i)
                c.drawOval(skia.Rect.MakeXYWH(x - 240, PIT + 60 + 40 * jit(4, i), 480 + 200 * jit(5, i), 90),
                           paint((8, 8, 8), 0.5, blur=30))
    c.restore()


class Shaft(Item):
    """The steel: four guide rails on brackets (one bracket per rail per floor), fishplates every four floors, plumb
    wires by the pillar, the stencilled floor numbers on the pillar, the pit's spring buffers."""
    z = -60

    def __init__(self):
        super().__init__(-5.0, None, None, False)

    def draw(self, c, res, t):
        v = res.view
        y0, y1 = max(v.top(), TOP_Y), min(v.bottom(), PIT)
        if y1 <= y0:
            return
        k0, k1 = int(math.floor(-y1 / FLOOR)) - 1, int(math.ceil(-y0 / FLOOR)) + 1
        # plumb wires (thin, taut, catching the light)
        for x in (-455.0, 455.0):
            if v.left() - 50 < x < v.right() + 50:
                c.drawLine(x, y0, x, min(y1, PIT - 380), paint((205, 200, 190), 0.55, stroke=7))
        # brackets first (behind the rails)
        for k in range(max(0, k0), k1 + 1):
            yb = fy(k) - FLOOR * 0.5
            if not (y0 - 300 < yb < y1 + 300):
                continue
            for rx in RAILS:
                if not (v.left() - 400 < rx < v.right() + 400):
                    continue
                side = -1 if rx in (RAILS[0], RAILS[2]) else 1          # bracket arm points to the nearer wall side
                r = skia.Rect.MakeXYWH(rx - 150, yb - 80, 300, 160)
                c.drawRect(r.makeOffset(12, 18), paint((0, 0, 0), 0.35, blur=14))
                c.drawRect(r, lin(0, r.top(), 0, r.bottom(), [(92, 96, 100), (60, 64, 68), (40, 42, 46)]))
                c.drawRect(r, paint((20, 22, 24), 0.8, stroke=5))
                for bx in (rx - 105 * 1, rx + 105):
                    hexbolt(c, bx, yb, 24, 1.0, (130, 134, 138))
                _ = side
        # rails
        for rx in RAILS:
            if not (v.left() - 200 < rx < v.right() + 200):
                continue
            r = skia.Rect.MakeLTRB(rx - RAIL_W / 2, y0, rx + RAIL_W / 2, y1)
            c.drawRect(r.makeOffset(16, 0), paint((0, 0, 0), 0.4, blur=16))
            c.drawRect(r, lin(rx - RAIL_W / 2, 0, rx + RAIL_W / 2, 0,
                              [(30, 32, 34), (96, 100, 104), (150, 154, 158), (70, 74, 78), (24, 26, 28)],
                              [0.0, 0.25, 0.42, 0.7, 1.0]))
            for k in range(max(0, k0 - 4), k1 + 4):
                if k % 4:
                    continue
                yj = fy(k) - FLOOR * 0.15
                if not (y0 - 400 < yj < y1 + 400):
                    continue
                fp = skia.Rect.MakeXYWH(rx - 85, yj - 190, 170, 380)
                c.drawRect(fp.makeOffset(10, 14), paint((0, 0, 0), 0.35, blur=10))
                c.drawRect(fp, lin(fp.left(), 0, fp.right(), 0, [(54, 58, 62), (104, 108, 112), (46, 48, 52)]))
                for by in (yj - 130, yj - 45, yj + 45, yj + 130):
                    hexbolt(c, rx, by, 20, 1.0, (120, 124, 128))
        # floor numbers, stencilled in white on the pillar
        fs = 280.0
        for k in range(max(0, k0), k1 + 1):
            yb = fy(k) - 90
            if not (y0 - 400 < yb < y1 + 400) or not (v.left() - 600 < NUM_X < v.right() + 600):
                continue
            s = "G" if k == 0 else str(k)
            c.save()
            dtext(c, res, s, NUM_X, yb, fs, "stencil", paint(WHITE, 0.18, blur=10), 0.02, "center")
            dtext(c, res, s, NUM_X, yb, fs, "stencil", paint(WHITE, 0.84), 0.02, "center")
            c.restore()
            c.drawLine(-450, fy(k), -60, fy(k), paint(WHITE, 0.5, stroke=10))
        # the pit's spring buffers
        if y1 > PIT - 600:
            for lx in (XL, XR):
                for dx in (-900, 900):
                    bx = lx + dx
                    if not (v.left() - 300 < bx < v.right() + 300):
                        continue
                    c.drawRect(skia.Rect.MakeXYWH(bx - 150, PIT - 60, 300, 60), paint((60, 62, 64), 1.0))
                    pth = skia.Path()
                    n = 7
                    for i in range(n + 1):
                        yy = PIT - 60 - i * 62
                        xx = bx + (110 if i % 2 else -110)
                        (pth.moveTo if i == 0 else pth.lineTo)(xx, yy)
                    c.drawPath(pth, paint((150, 120, 40), 1.0, stroke=34))
                    c.drawRect(skia.Rect.MakeXYWH(bx - 160, PIT - 60 - n * 62 - 50, 320, 50), paint((70, 72, 74), 1.0))


# ------------------------------------------------------------------ marking paint on the concrete
def _text_rect(text, size, font, x, y, track, align):
    w = mw(text, size, font, track)
    x0 = x - w / 2 if align == "center" else x - w if align == "right" else x
    return skia.Rect.MakeLTRB(x0 - size * 0.1, y - cap(font) * size - size * 0.16, x0 + w + size * 0.1,
                              y + size * 0.2), x0, w


def _perim(r, s):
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


def dashed_box(c, rr, width, rgb, a, dash, gap):
    pth = skia.Path()
    per = 2 * (rr.width() + rr.height())
    n = max(4, int(per / (dash + gap)))
    step = per / n
    for k in range(n):
        s0, s1 = k * step, k * step + step * dash / (dash + gap)
        pts = [_perim(rr, s0), _perim(rr, (s0 + s1) / 2), _perim(rr, s1)]
        pth.moveTo(*pts[0])
        pth.lineTo(*pts[1])
        pth.lineTo(*pts[2])
    c.drawPath(pth, paint(rgb, a, stroke=width))


def draw_row(c, res, row, a, t):
    """One sprayed row. t (lands): before it nothing, or q: question marks in place of the digits (the land rule:
    a figure never shows before it is spoken and never rolls). wipe: sprayed on from the left (figures whole words at
    a time); no wipe: lands whole, a hair large, settling. t_off fades a row out (back: fades it back in)."""
    text, size = row["text"], row["size"]
    font = row.get("font", "paint")
    track = row.get("track", 0.02)
    align = row.get("align", "center")
    x, y = row["x"], row["y"]
    rgb = row.get("rgb", WHITE)
    tl = row.get("t")
    back = row.get("back")
    if row.get("t_off") is not None and t >= row["t_off"] + 0.3 and (back is None or t < back):
        return
    u_off = 1.0
    if row.get("t_off") is not None:
        u_off = 1 - ramp(t, row["t_off"], 0.25) if (back is None or t < back) else ramp(t, back, 0.35)
    if tl is not None and t < tl:
        if row.get("q") and (row.get("q_t") is None or t >= row["q_t"]):
            qa = ramp(t, row["q_t"], 0.2) if row.get("q_t") is not None else 1.0
            dtext(c, res, row["q"], x, y, size, font, paint(row.get("q_rgb", WHITE), a * qa * 0.55 * u_off), track,
                  align)
        return
    r, x0, w = _text_rect(text, size, font, x, y, track, align)
    ch = cap(font) * size
    u = 1.0 if tl is None else ease_out_cubic(ramp(t, tl, 0.12))
    u *= u_off
    aa = a * u * row.get("alpha", 1.0)
    if aa <= 0.01:
        return
    c.save()
    wipe = row.get("wipe") and tl is not None and t < tl + row.get("wdur", 0.3)
    if wipe:
        k = ease_in_out(ramp(t, tl, row.get("wdur", 0.3)))
        if any(chh.isdigit() for chh in text):            # figures: whole words at a time, never part of a number
            words = text.split(" ")
            ends, acc = [], ""
            for i_, wd in enumerate(words):
                acc = wd if i_ == 0 else acc + " " + wd
                ends.append(mw(acc, size, font, track))
            nshow = min(len(words), int(k * len(words)) + 1)
            xe = x0 + ends[nshow - 1] + size * 0.2
        else:
            xe = x0 - size * 0.2 + (w + size * 0.6) * k
        c.clipRect(skia.Rect.MakeLTRB(r.left() - size, r.top() - size, xe, r.bottom() + size))
        aa = a * row.get("alpha", 1.0) * u_off
    elif tl is not None and t < tl + 0.2:                  # landed: a hair large, settling
        k = 1.0 + 0.05 * (1 - ramp(t, tl, 0.2))
        cy_ = y - ch / 2
        cx_ = x0 + w / 2
        c.translate(cx_, cy_)
        c.scale(k, k)
        c.translate(-cx_, -cy_)
    # overspray halo, then the paint
    dtext(c, res, text, x, y, size, font, paint(rgb, aa * 0.16, blur=size * 0.035), track, align)
    dtext(c, res, text, x, y, size, font, paint(rgb, aa), track, align)
    c.restore()


class Sign(It):
    """Rows of marking paint on the concrete (x, y absolute per row; y = baseline): the pores show through."""
    z = 30

    def __init__(self, rows, t_in=-5.0, t_out=None, z=None, relief=True):
        super().__init__(t_in, t_out, z, False)
        self.rows, self.relief = list(rows), relief
        rs = [_text_rect(r["text"], r["size"], r.get("font", "paint"), r["x"], r["y"], r.get("track", 0.02),
                         r.get("align", "center"))[0] for r in self.rows]
        self.rect = skia.Rect.MakeLTRB(min(q.left() for q in rs) - 120, min(q.top() for q in rs) - 120,
                                       max(q.right() for q in rs) + 120, max(q.bottom() for q in rs) + 120)

    def bounds(self, res):
        return self.rect.makeOutset(100, 100)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.2)
        if a <= 0.01:
            return
        c.saveLayer(self.rect, None)
        for row in self.rows:
            draw_row(c, res, row, a, t)
        if self.relief:
            concrete_relief(c, res, self.rect)
        c.restore()


# ------------------------------------------------------------------ engraved steel plates
class Plate(It):
    """A brushed-steel plate screwed to the concrete; rows = [(text, dy, size, font)] engraved and black-filled (dy =
    baseline from the plate's top). It lands at t_in: a hair large, its shadow settling, the screws going home."""
    z = 45

    def __init__(self, x, y, w, h, rows, t_in=-5.0, rot=0.0, t_out=None, away=None, align="center", fill=STEEL):
        super().__init__(t_in, t_out, None, True)
        self.x, self.y, self.w, self.h, self.rows, self.rot = x, y, w, h, rows, rot
        self.away, self.align, self.fill = away, align, fill

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w / 2 - 200, self.y - self.h / 2 - 200, self.w + 400, self.h + 400)

    def cues(self):
        return [("pop", self.t_in + 0.02, 0.16, {})] if self.t_in > 0.2 else []

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.12)
        if a <= 0.01:
            return
        k = 1.0 + 0.035 * (1 - ease_out_cubic(ramp(t, self.t_in, 0.22))) if self.t_in > -1 else 1.0
        c.save()
        c.translate(self.x, self.y)
        c.rotate(self.rot)
        c.scale(k, k)
        r = skia.Rect.MakeLTRB(-self.w / 2, -self.h / 2, self.w / 2, self.h / 2)
        rr = skia.RRect.MakeRectXY(r, 26, 26)
        soft_shadow(c, res, r, 0.6 * a, dx=14 * k, dy=26 * k, grow=0.03)
        c.saveLayer(r.makeOutset(4, 4), None)
        c.drawRRect(rr, paint(self.fill, a))
        modulate(c, res, "steel", 512, r, 700.0, ox=self.x, oy=self.y)
        c.drawRRect(rr, lin(0, -self.h / 2, 0, self.h / 2, [(255, 255, 255, 40), (255, 255, 255, 0),
                                                            (0, 0, 0, 30)], [0.0, 0.45, 1.0]))
        c.restore()
        c.drawRRect(rr, paint((255, 255, 255), 0.35 * a, stroke=5))
        c.drawRRect(skia.RRect.MakeRectXY(r.makeInset(-3, -3), 28, 28), paint((30, 32, 36), 0.6 * a, stroke=5))
        for (text, dy, size, font) in self.rows:
            xx = 0 if self.align == "center" else -self.w / 2 + 120
            yy = -self.h / 2 + dy
            dtext(c, res, text, xx, yy + max(2.0, size * 0.03), size, font, paint((255, 255, 255), 0.45 * a), 0.02,
                  self.align)
            dtext(c, res, text, xx, yy, size, font, paint(ENGR, 0.94 * a), 0.02, self.align)
        sr = min(34.0, self.h * 0.07)
        for sx in (-self.w / 2 + 55, self.w / 2 - 55):
            for sy in (-self.h / 2 + 55, self.h / 2 - 55):
                screw(c, sx, sy, sr, a)
        c.restore()


# ------------------------------------------------------------------ the cars
class Car(It):
    """A generic lift car seen from the shaft: brushed-steel panels on a dark steel sling, the crosshead above the
    roof, a guardrail with a hazard-striped toe board, a car-top lamp and inspection box, guide shoes on the rails.
    roof(t) = world y of the roof (the value line). plate = (rows, t) engraved on the car's panel."""
    z = 20

    def __init__(self, x, roof, plate=None, t_in=-5.0, lamp=1.0, plate_off=None):
        super().__init__(t_in, None, None, False)
        self.x, self.roof, self.plate, self.lamp, self.plate_off = x, roof, plate, lamp, plate_off

    def bounds(self, res):
        return None

    def draw(self, c, res, t):
        yr = self.roof(t)
        x = self.x
        v = res.view
        if not skia.Rect.Intersects(v, skia.Rect.MakeLTRB(x - 1800, yr - 700, x + 1800, yr + CAR_H + 300)):
            return
        L, R = x - CAR_W / 2, x + CAR_W / 2
        body = skia.Rect.MakeLTRB(L, yr, R, yr + CAR_H)
        c.drawRect(body.makeOffset(30, 40).makeOutset(30, 30), paint((0, 0, 0), 0.55, blur=60))
        # guide shoes reaching the rails, top and bottom
        for rx, sgn in ((x - HALF + 130, -1), (x + HALF - 130, 1)):
            for yy in (yr + 40, yr + CAR_H - 120):
                sh = skia.Rect.MakeLTRB(min(rx, (L if sgn < 0 else R)), yy, max(rx, (L if sgn < 0 else R)), yy + 80)
                c.drawRect(sh, paint((40, 42, 46), 1.0))
                c.drawRect(skia.Rect.MakeXYWH(rx - 70, yy - 20, 140, 120), paint((28, 30, 32), 1.0))
        # the body: brushed steel, three panels
        c.saveLayer(body, None)
        c.drawRect(body, paint((150, 156, 162), 1.0))
        modulate(c, res, "steel", 512, body, 800.0, ox=x, oy=yr)
        c.drawRect(body, lin(0, yr, 0, yr + CAR_H, [(255, 255, 255, 36), (0, 0, 0, 0), (0, 0, 0, 70)],
                             [0.0, 0.4, 1.0]))
        c.restore()
        for i in (1, 2):
            sx = L + CAR_W * i / 3
            c.drawLine(sx, yr + 10, sx, yr + CAR_H - 70, paint((40, 44, 48), 0.8, stroke=8))
            c.drawLine(sx + 7, yr + 10, sx + 7, yr + CAR_H - 70, paint((230, 234, 238), 0.35, stroke=4))
        c.drawRect(skia.Rect.MakeLTRB(L, yr + CAR_H - 70, R, yr + CAR_H), paint((36, 38, 42), 1.0))   # platform
        c.drawRect(body, paint((24, 26, 28), 0.9, stroke=10))
        # sling stiles and the crosshead above the roof
        for sx in (L + 40, R - 40):
            c.drawRect(skia.Rect.MakeLTRB(sx - 45, yr - 250, sx + 45, yr + CAR_H), paint((48, 52, 56), 1.0))
            c.drawRect(skia.Rect.MakeLTRB(sx - 45, yr - 250, sx - 25, yr + CAR_H), paint((110, 114, 118), 0.6))
        ch = skia.Rect.MakeLTRB(L, yr - 250, R, yr - 160)
        c.drawRect(ch.makeOffset(10, 16), paint((0, 0, 0), 0.4, blur=14))
        c.drawRect(ch, lin(0, ch.top(), 0, ch.bottom(), [(110, 114, 118), (56, 60, 64), (36, 38, 42)]))
        c.drawRect(skia.Rect.MakeXYWH(x - 160, yr - 330, 320, 170), paint((60, 64, 68), 1.0))        # rope hitch
        for i in range(5):
            hexbolt(c, x - 110 + 55 * i, yr - 290, 16, 1.0, (140, 144, 148))
        # guardrail (thin galvanised posts and rails) with a hazard-striped toe board on the roof edge
        gp = paint((132, 136, 140), 1.0, stroke=22)
        for px_ in (L + 140, L + 900, R - 900, R - 140):
            c.drawLine(px_, yr, px_, yr - 140, gp)
        c.drawLine(L + 140, yr - 140, L + 900, yr - 140, gp)
        c.drawLine(R - 900, yr - 140, R - 140, yr - 140, gp)
        tb = skia.Rect.MakeLTRB(L + 100, yr - 56, R - 100, yr)
        c.save()
        c.clipRect(tb)
        c.drawRect(tb, paint((226, 190, 40), 1.0))
        stripe = paint((22, 22, 24), 1.0, stroke=60)
        xx = tb.left() - 200
        while xx < tb.right() + 100:
            c.drawLine(xx, tb.bottom() + 20, xx + 80, tb.top() - 20, stripe)
            xx += 170
        c.restore()
        c.drawRect(tb, paint((0, 0, 0), 0.5, stroke=6))
        # inspection box with its red stop button, and the car-top lamp
        ib = skia.Rect.MakeXYWH(L + 1050, yr - 150, 280, 150)
        c.drawRect(ib, paint((70, 74, 78), 1.0))
        c.drawRect(ib, paint((20, 20, 22), 1.0, stroke=6))
        c.drawCircle(ib.centerX() + 60, ib.centerY(), 38, paint((200, 30, 26), 1.0))
        c.drawCircle(ib.centerX() - 60, ib.centerY(), 24, paint((30, 30, 32), 1.0))
        lx, ly = R - 1100, yr - 190
        c.drawRect(skia.Rect.MakeXYWH(lx - 60, ly - 20, 120, 100), paint((50, 52, 56), 1.0))
        if self.lamp > 0:
            c.drawCircle(lx, ly - 40, 60, paint((255, 226, 160), 0.95 * self.lamp))
            gl = rad(lx, ly - 40, 700, [(255, 214, 140, int(70 * self.lamp)), (255, 200, 120, 0)])
            gl.setBlendMode(skia.BlendMode.kPlus)
            c.drawRect(skia.Rect.MakeLTRB(lx - 700, ly - 740, lx + 700, ly + 660), gl)
        # the engraved name plate on the panel
        if self.plate:
            rows, tp = self.plate
            if t >= tp and (self.plate_off is None or t < self.plate_off + 0.3):
                a = ease_out_cubic(ramp(t, tp, 0.3))
                if self.plate_off is not None:
                    a *= 1 - ramp(t, self.plate_off, 0.3)
                pr = skia.Rect.MakeLTRB(x - 1330, yr + 110, x + 1330, yr + CAR_H - 150)
                c.drawRect(pr.makeOffset(6, 10), paint((0, 0, 0), 0.35 * a, blur=10))
                c.saveLayer(pr, None)
                c.drawRect(pr, paint(STEEL, a))
                modulate(c, res, "steel", 512, pr, 700.0, ox=x, oy=yr)
                c.restore()
                c.drawRect(pr, paint((28, 30, 34), 0.6 * a, stroke=5))
                for (text, dy, size, font) in rows:
                    dtext(c, res, text, x, pr.top() + dy + 3, size, font, paint((255, 255, 255), 0.45 * a), 0.02,
                          "center")
                    dtext(c, res, text, x, pr.top() + dy, size, font, paint(ENGR, 0.94 * a), 0.02, "center")
                for sx in (pr.left() + 40, pr.right() - 40):
                    for sy in (pr.top() + 40, pr.bottom() - 40):
                        screw(c, sx, sy, 20, a)


class Travel(It):
    """A lane's travel, painted from the ground landing up to the car (the bar of the chart): both rails painted in
    the lane's colour and a thin wash of the same colour on the concrete between them. top(t) = the car's bottom."""
    z = 8

    def __init__(self, x, top, rgb, t_in, dur=0.6, t_out=None):
        super().__init__(t_in, t_out, None, False)
        self.x, self.top, self.rgb, self.dur = x, top, rgb, dur

    def bounds(self, res):
        return None

    def draw(self, c, res, t):
        a = self.fade(t)
        k = ease_in_out(ramp(t, self.t_in, self.dur))
        if a <= 0.01 or k <= 0:
            return
        y_top = self.top(t)
        yk = k * y_top                                           # paints up from the ground (y = 0)
        x0, x1 = self.x - HALF + 130, self.x + HALF - 130
        r = skia.Rect.MakeLTRB(x0 + RAIL_W / 2, yk, x1 - RAIL_W / 2, 0)
        c.saveLayer(r.makeOutset(200, 10), None)
        c.drawRect(r, paint(self.rgb, 0.22 * a))
        c.drawLine(x0 + 160, yk, x1 - 160, yk, paint(self.rgb, 0.85 * a, stroke=30))
        concrete_relief(c, res, r.makeOutset(200, 10))
        c.restore()
        for rx in (x0, x1):
            rr = skia.Rect.MakeLTRB(rx - RAIL_W / 2 - 4, yk, rx + RAIL_W / 2 + 4, 0)
            c.drawRect(rr, lin(rr.left(), 0, rr.right(), 0,
                               [mix(self.rgb, (0, 0, 0), 0.55), self.rgb, mix(self.rgb, (255, 255, 255), 0.35),
                                mix(self.rgb, (0, 0, 0), 0.5)], [0.0, 0.35, 0.5, 1.0]))
            rr_p = paint(self.rgb, 0.25 * a, blur=40)
            c.drawRect(rr.makeOutset(30, 0), rr_p)


# ------------------------------------------------------------------ the props
class Diploma(It):
    """A generic diploma taped to the concrete: cream card, a double rule border, DIPLOMA, grey rows for the body
    (no school, no name, no seal text), a lime rosette with ribbon tails. An illustration, not a real document."""
    z = 44

    def __init__(self, x, y, w, h, t_in, rot=-1.2, t_out=None):
        super().__init__(t_in, t_out, None, True)
        self.x, self.y, self.w, self.h, self.rot = x, y, w, h, rot

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w / 2 - 300, self.y - self.h / 2 - 300, self.w + 600, self.h + 600)

    def cues(self):
        return [("pop", self.t_in + 0.02, 0.2, {})] if self.t_in > 0.2 else []

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.1)
        if a <= 0.01:
            return
        u = ease_out_cubic(ramp(t, self.t_in, 0.28))
        k = 1.0 + 0.05 * (1 - u)
        c.save()
        c.translate(self.x, self.y + 60 * (1 - u))
        c.rotate(self.rot + 2.0 * (1 - u))
        c.scale(k, k)
        w, h = self.w, self.h
        r = skia.Rect.MakeLTRB(-w / 2, -h / 2, w / 2, h / 2)
        soft_shadow(c, res, r, 0.6 * a, dx=20, dy=36, grow=0.04)
        c.saveLayer(r, None)
        c.drawRect(r, paint((244, 238, 222), a))
        modulate(c, res, "paper", 512, r, 900.0, ox=self.x, oy=self.y)
        c.restore()
        c.drawRect(r.makeInset(70, 70), paint((90, 80, 60), 0.75 * a, stroke=10))
        c.drawRect(r.makeInset(100, 100), paint((90, 80, 60), 0.55 * a, stroke=5))
        ts = min(300.0, fit(F.B_DIP, w * 0.5, "paintl", 0.12))
        dtext(c, res, F.B_DIP, 0, -h / 2 + 200 + cap("paintl") * ts, ts, "paintl", paint((46, 40, 30), 0.92 * a), 0.12,
              "center")
        gy = -h / 2 + 200 + cap("paintl") * ts + 150
        for i, ww in enumerate((0.62, 0.78, 0.7, 0.5)):
            c.drawRoundRect(skia.Rect.MakeXYWH(-w * ww / 2, gy + i * 110, w * ww, 46), 20, 20,
                            paint((150, 142, 126), 0.7 * a))
        sy = h / 2 - 190
        for sx in (-w * 0.27, w * 0.05):
            c.drawLine(sx - w * 0.14, sy, sx + w * 0.14, sy, paint((70, 62, 48), 0.7 * a, stroke=6))
        # the rosette, bottom right
        rx_, ry_ = w / 2 - 330, h / 2 - 300
        for dx, ang in ((-70, 12), (70, -12)):
            c.save()
            c.translate(rx_ + dx * 0.6, ry_ + 120)
            c.rotate(ang)
            pth = skia.Path()
            pth.moveTo(-60, 0)
            pth.lineTo(60, 0)
            pth.lineTo(60, 330)
            pth.lineTo(0, 270)
            pth.lineTo(-60, 330)
            pth.close()
            c.drawPath(pth, paint(mix(LIME, (0, 0, 0), 0.15), a))
            c.restore()
        pth = skia.Path()
        for i in range(48):
            ang = i * math.pi / 24
            rr_ = 190 if i % 2 == 0 else 160
            (pth.moveTo if i == 0 else pth.lineTo)(rx_ + rr_ * math.cos(ang), ry_ + rr_ * math.sin(ang))
        pth.close()
        c.drawPath(pth, paint(LIME, a))
        c.drawCircle(rx_, ry_, 120, paint(mix(LIME, (255, 255, 255), 0.25), a))
        c.drawCircle(rx_, ry_, 120, paint(mix(LIME, (0, 0, 0), 0.35), 0.8 * a, stroke=8))
        # grey tape at the top corners
        for tx, ang in ((-w / 2 + 40, -38), (w / 2 - 40, 38)):
            c.save()
            c.translate(tx, -h / 2 + 30)
            c.rotate(ang)
            tr = skia.Rect.MakeXYWH(-180, -55, 360, 110)
            c.drawRect(tr, paint((176, 178, 176), 0.9 * a))
            c.drawRect(tr, lin(0, -55, 0, 55, [(255, 255, 255, 40), (0, 0, 0, 30)]))
            c.restore()
        c.restore()


class RailSections(It):
    """Four lengths of guide rail bolted on end to end, one per year of the apprenticeship: each slides in from the
    right and its fishplate bolts on. segs = [(x0, x1, t)], y = the rail's top, h = its height (seen from the side)."""
    z = 32

    def __init__(self, segs, y, h, t_out=None):
        super().__init__(min(s[2] for s in segs) - 0.02, t_out, None, False)
        self.segs, self.y, self.h = segs, y, h

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.segs[0][0] - 300, self.y - 200, self.segs[-1][1] + 900, self.y + self.h + 200)

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        y, h = self.y, self.h
        for i, (x0, x1, t0) in enumerate(self.segs):
            if t < t0 - 0.2:
                continue
            u = ease_out_cubic(ramp(t, t0 - 0.2, 0.2))
            dx = 700 * (1 - u)
            aa = a * min(1.0, ramp(t, t0 - 0.2, 0.08))
            r = skia.Rect.MakeLTRB(x0 + dx, y, x1 + dx, y + h)
            c.drawRect(r.makeOffset(14, 26), paint((0, 0, 0), 0.45 * aa, blur=18))
            blade = skia.Rect.MakeLTRB(r.left(), y, r.right(), y + h * 0.45)
            foot = skia.Rect.MakeLTRB(r.left(), y + h * 0.45, r.right(), y + h)
            c.drawRect(blade, lin(0, blade.top(), 0, blade.bottom(), [(170, 174, 178), (110, 114, 118),
                                                                      (64, 68, 72)]))
            c.drawRect(foot, lin(0, foot.top(), 0, foot.bottom(), [(84, 88, 92), (50, 54, 58), (30, 32, 34)]))
            c.drawLine(r.left(), y + h * 0.45, r.right(), y + h * 0.45, paint((20, 22, 24), aa, stroke=6))
            c.drawRect(r, paint((18, 20, 22), aa, stroke=5))
            if i > 0 and t >= t0:                                  # the fishplate over the joint
                ua = ease_out_cubic(ramp(t, t0, 0.15))
                fp = skia.Rect.MakeXYWH(x0 - 190, y + h * 0.3, 380, h * 0.6)
                c.drawRect(fp.makeOffset(8, 12), paint((0, 0, 0), 0.4 * ua * a, blur=8))
                c.drawRect(fp, lin(0, fp.top(), 0, fp.bottom(), [(120, 124, 128), (70, 74, 78)]))
                for bx in (fp.left() + 70, fp.left() + 160, fp.right() - 160, fp.right() - 70):
                    hexbolt(c, bx, fp.centerY(), 22, ua * a, (170, 174, 178))


class PaintBar(It):
    """A bar rolled on in paint from the left: x0, y (top), full length, h, value 0..1; dashed outline (q) before it
    lands when q_t is given."""
    z = 26

    def __init__(self, x0, y, length, h, frac, rgb, t, dur=0.45, q_t=None, t_out=None, label=None):
        super().__init__(min(t, q_t if q_t is not None else t) - 0.02, t_out, None, False)
        self.x0, self.y, self.length, self.h, self.frac, self.rgb, self.t, self.dur = x0, y, length, h, frac, rgb, t, dur
        self.q_t, self.label = q_t, label

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, self.y - 200, self.x0 + self.length + 200, self.y + self.h + 200)

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        full = skia.Rect.MakeXYWH(self.x0, self.y, self.length * self.frac, self.h)
        if self.q_t is not None and t < self.t + self.dur:
            qa = a * ramp(t, self.q_t, 0.2) * (1 - ramp(t, self.t, self.dur))
            if qa > 0.01:
                dashed_box(c, full.makeInset(-10, -10), 18.0, self.rgb, 0.75 * qa, 80.0, 50.0)
        if t < self.t:
            return
        k = ease_in_out(ramp(t, self.t, self.dur))
        r = skia.Rect.MakeXYWH(self.x0, self.y, max(1.0, self.length * self.frac * k), self.h)
        c.saveLayer(full.makeOutset(80, 80), None)
        c.drawRect(r, paint(self.rgb, a * 0.16, blur=30))
        c.drawRect(r, paint(self.rgb, a))
        concrete_relief(c, res, full.makeOutset(80, 80))
        c.restore()
        if self.label and t >= self.t + self.dur * 0.9:
            text, size, rgb_t = self.label
            aa = a * ease_out_cubic(ramp(t, self.t + self.dur * 0.9, 0.12))
            dtext(c, res, text, r.right() - 90, self.y + self.h / 2 + cap("paint") * size / 2, size, "paint",
                  paint(rgb_t, aa), 0.02, "right")


class Marker(It):
    """A painted tick on the pillar and a thin line across: the range's ends and middle, the cars' roofs."""
    z = 28

    def __init__(self, x0, x1, y, rgb, t_in, t_out=None, width=22.0, arrow=None):
        super().__init__(t_in, t_out, None, False)
        self.x0, self.x1, self.y, self.rgb, self.w, self.arrow = x0, x1, y, rgb, width, arrow

    def bounds(self, res):
        return skia.Rect.MakeLTRB(min(self.x0, self.x1) - 200, self.y - 300, max(self.x0, self.x1) + 200,
                                  self.y + 300)

    def draw(self, c, res, t):
        a = self.fade(t)
        k = ease_in_out(ramp(t, self.t_in, 0.25))
        if a <= 0.01 or k <= 0:
            return
        xe = self.x0 + (self.x1 - self.x0) * k
        c.drawLine(self.x0, self.y, xe, self.y, paint(self.rgb, 0.2 * a, blur=16, stroke=self.w * 2))
        c.drawLine(self.x0, self.y, xe, self.y, paint(self.rgb, 0.95 * a, stroke=self.w))
        if self.arrow and k >= 1:
            x, d = self.arrow
            pth = skia.Path()
            pth.moveTo(x, self.y)
            pth.lineTo(x - d * 90, self.y - 70)
            pth.lineTo(x - d * 90, self.y + 70)
            pth.close()
            c.drawPath(pth, paint(self.rgb, a))


class RangeBar(It):
    """The 10-90 range painted up the pillar: y_lo..y_hi (world), painted from the middle (the median) outwards."""
    z = 27

    def __init__(self, x0, x1, y_lo, y_hi, y_mid, t_in, dur=0.6, t_out=None):
        super().__init__(t_in, t_out, None, False)
        self.x0, self.x1, self.y_lo, self.y_hi, self.y_mid, self.dur = x0, x1, y_lo, y_hi, y_mid, dur

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, self.y_hi - 200, self.x1 + 200, self.y_lo + 200)

    def draw(self, c, res, t):
        a = self.fade(t)
        k = ease_in_out(ramp(t, self.t_in, self.dur))
        if a <= 0.01 or k <= 0:
            return
        top = self.y_mid + (self.y_hi - self.y_mid) * k
        bot = self.y_mid + (self.y_lo - self.y_mid) * k
        r = skia.Rect.MakeLTRB(self.x0, top, self.x1, bot)
        c.saveLayer(r.makeOutset(80, 80), None)
        c.drawRect(r, paint(LIME, 0.18 * a, blur=30))
        c.drawRect(r, paint(LIME, a))
        concrete_relief(c, res, r.makeOutset(80, 80))
        c.restore()


class Arrow(It):
    """A painted arrow, up or down, beside the range's labels."""
    z = 29

    def __init__(self, x, y0, y1, rgb, t_in, t_out=None, width=36.0):
        super().__init__(t_in, t_out, None, False)
        self.x, self.y0, self.y1, self.rgb, self.w = x, y0, y1, rgb, width

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 300, min(self.y0, self.y1) - 300, self.x + 300, max(self.y0, self.y1) + 300)

    def draw(self, c, res, t):
        a = self.fade(t)
        k = ease_out_cubic(ramp(t, self.t_in, 0.3))
        if a <= 0.01 or k <= 0:
            return
        ye = self.y0 + (self.y1 - self.y0) * k
        p = paint(self.rgb, a, stroke=self.w)
        c.drawLine(self.x, self.y0, self.x, ye, p)
        d = 1 if self.y1 > self.y0 else -1
        pth = skia.Path()
        pth.moveTo(self.x, ye + d * 40)
        pth.lineTo(self.x - 100, ye - d * 90)
        pth.lineTo(self.x + 100, ye - d * 90)
        pth.close()
        c.drawPath(pth, paint(self.rgb, a))


class HardHat(It):
    """A plain white hard hat hanging by its strap from a bolt (no logo), and a steel snap hook on a lanyard."""
    z = 40

    def __init__(self, x, y, s, hook_x, t_in, t_out=None):
        super().__init__(t_in, t_out, None, True)
        self.x, self.y, self.s, self.hx = x, y, s, hook_x

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 1.4 * self.s, self.y - 400, self.hx + 900, self.y + 1.6 * self.s)

    def cues(self):
        return [("pop", self.t_in + 0.02, 0.14, {})] if self.t_in > 0.2 else []

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.12)
        if a <= 0.01:
            return
        sw = 3.0 * math.exp(-max(0.0, t - self.t_in) * 1.5) * math.sin((t - self.t_in) * 6)
        s = self.s
        # the bolt
        hexbolt(c, self.x, self.y, 44, a, (150, 154, 158))
        c.save()
        c.translate(self.x, self.y)
        c.rotate(sw)
        # the strap
        c.drawLine(0, 0, -s * 0.35, s * 0.55, paint((40, 40, 42), a, stroke=26))
        c.drawLine(0, 0, s * 0.35, s * 0.55, paint((40, 40, 42), a, stroke=26))
        # the shell: a dome with a ridge and a brim
        cy_ = s * 0.95
        shell = skia.Path()
        shell.moveTo(-s * 0.78, cy_)
        shell.cubicTo(-s * 0.78, cy_ - s * 0.62, -s * 0.36, cy_ - s * 0.86, 0, cy_ - s * 0.86)
        shell.cubicTo(s * 0.36, cy_ - s * 0.86, s * 0.78, cy_ - s * 0.62, s * 0.78, cy_)
        shell.close()
        c.save()
        c.translate(30, 50)
        c.drawPath(shell, paint((0, 0, 0), 0.45 * a, blur=40))
        c.restore()
        p = rad(-s * 0.3, cy_ - s * 0.6, s * 1.3, [(255, 255, 252), (226, 226, 222), (150, 152, 150)],
                [0.0, 0.55, 1.0])
        p.setAlphaf(a)
        c.drawPath(shell, p)
        ridge = skia.Path()
        ridge.moveTo(-s * 0.12, cy_ - s * 0.02)
        ridge.cubicTo(-s * 0.12, cy_ - s * 0.6, -s * 0.06, cy_ - s * 0.86, 0, cy_ - s * 0.86)
        ridge.cubicTo(s * 0.06, cy_ - s * 0.86, s * 0.12, cy_ - s * 0.6, s * 0.12, cy_ - s * 0.02)
        c.drawPath(ridge, paint((255, 255, 255), 0.35 * a))
        c.drawPath(ridge, paint((160, 160, 156), 0.6 * a, stroke=8))
        brim = skia.Rect.MakeLTRB(-s * 1.0, cy_ - s * 0.05, s * 1.0, cy_ + s * 0.13)
        c.drawRoundRect(brim, s * 0.08, s * 0.08, lin(0, brim.top(), 0, brim.bottom(),
                                                         [(240, 240, 236), (170, 170, 166)]))
        c.restore()
        # the snap hook on a short webbing lanyard, from its own bolt
        hx, hy = self.hx, self.y
        hexbolt(c, hx, hy, 44, a, (150, 154, 158))
        c.save()
        c.translate(hx, hy)
        c.rotate(-sw * 0.7)
        web = skia.Rect.MakeLTRB(-45, 0, 45, s * 0.6)
        c.drawRect(web.makeOffset(12, 20), paint((0, 0, 0), 0.4 * a, blur=12))
        c.drawRect(web, paint((236, 110, 36), a))
        for yy in range(40, int(s * 0.6), 60):
            c.drawLine(-45, yy, 45, yy + 18, paint((180, 70, 20), 0.6 * a, stroke=6))
        hk = skia.Path()
        hy0 = s * 0.6
        hk.moveTo(-70, hy0)
        hk.cubicTo(-190, hy0 + 120, -190, hy0 + 520, 0, hy0 + 560)
        hk.cubicTo(190, hy0 + 520, 190, hy0 + 160, 70, hy0 + 80)
        c.save()
        c.translate(14, 24)
        c.drawPath(hk, paint((0, 0, 0), 0.45 * a, stroke=70, blur=14))
        c.restore()
        c.drawPath(hk, paint((120, 124, 128), a, stroke=64))
        c.drawPath(hk, paint((220, 224, 228), 0.6 * a, stroke=18))
        c.drawLine(-70, hy0, 60, hy0 + 90, paint((96, 100, 104), a, stroke=40))          # the gate
        c.restore()


class Pager(It):
    """A plain black pager hooked to the wall; its screen lights up at t_on (no brand): ON CALL."""
    z = 41

    def __init__(self, x, y, w, h, t_in, t_on, t_out=None):
        super().__init__(t_in, t_out, None, True)
        self.x, self.y, self.w, self.h, self.t_on = x, y, w, h, t_on

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, 2 * self.w, 2 * self.h)

    def cues(self):
        return []                                                # its beeps are synthesised in make_score.py

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.12)
        if a <= 0.01:
            return
        w, h = self.w, self.h
        r = skia.Rect.MakeXYWH(self.x - w / 2, self.y - h / 2, w, h)
        rr = skia.RRect.MakeRectXY(r, h * 0.18, h * 0.18)
        buzz = 6 * math.sin((t - self.t_on) * 60) * math.exp(-max(0.0, t - self.t_on) * 4) if t > self.t_on else 0
        c.save()
        c.translate(buzz, 0)
        soft_shadow(c, res, r, 0.6 * a, dx=16, dy=28, grow=0.04)
        c.drawRRect(rr, lin(0, r.top(), 0, r.bottom(), [(58, 60, 64), (24, 26, 28), (12, 12, 14)]))
        c.drawRRect(rr, paint((110, 114, 118), 0.5 * a, stroke=6))
        scr = skia.Rect.MakeLTRB(r.left() + w * 0.1, r.top() + h * 0.16, r.right() - w * 0.1, r.top() + h * 0.62)
        on = ramp(t, self.t_on, 0.08)
        c.drawRect(scr, paint(mix((40, 52, 30), (170, 226, 60), on), a))
        if on > 0:
            for i in range(4):                                   # signal bars, no words
                bh = scr.height() * (0.25 + 0.17 * i)
                bx = scr.left() + scr.width() * (0.3 + 0.12 * i)
                c.drawRect(skia.Rect.MakeLTRB(bx, scr.bottom() - scr.height() * 0.15 - bh, bx + scr.width() * 0.07,
                                              scr.bottom() - scr.height() * 0.15), paint((20, 30, 10), a * on))
            g = rad(scr.centerX(), scr.centerY(), w * 0.9, [(180, 240, 80, int(80 * on)), (180, 240, 80, 0)])
            g.setBlendMode(skia.BlendMode.kPlus)
            c.drawRect(scr.makeOutset(w * 0.6, w * 0.6), g)
        for i in range(3):
            bx = r.left() + w * (0.28 + 0.22 * i)
            c.drawCircle(bx, r.top() + h * 0.8, h * 0.06, paint((70, 74, 78), a))
        c.restore()


# ------------------------------------------------------------------ the light
class Light(Item):
    """The caged work lamps clamped to the rails: warm pools over the clusters, cool dark between (multiplied over
    everything on the wall), a warm bloom at each lamp, and the lamps themselves."""
    z = 80

    def __init__(self, pools, lamps):
        super().__init__(-5.0, None, None, False)
        self.pools, self.lamps = pools, lamps                  # pools: (x, y, rx, ry, k); lamps: (x, y)

    def draw(self, c, res, t):
        v = res.view
        mp = skia.Paint()
        mp.setBlendMode(skia.BlendMode.kMultiply)
        c.saveLayer(v, mp)
        c.drawRect(v, paint((34, 42, 56), 1.0))
        for (x, y, rx, ry, k) in self.pools:
            if not skia.Rect.Intersects(v, skia.Rect.MakeLTRB(x - rx, y - ry, x + rx, y + ry)):
                continue
            m = skia.Matrix()
            m.setScaleTranslate(rx, ry, x, y)
            g = skia.GradientShader.MakeRadial(skia.Point(0, 0), 1.0,
                                               [col((255, 240, 216), int(255 * k)), col((252, 234, 206), int(232 * k)),
                                                col((224, 220, 216), int(120 * k)), col((200, 206, 216), 0)],
                                               [0.0, 0.45, 0.76, 1.0], skia.TileMode.kClamp, 0, m)
            p = skia.Paint(AntiAlias=True)
            p.setShader(g)
            c.drawRect(skia.Rect.MakeLTRB(x - rx, y - ry, x + rx, y + ry), p)
        c.restore()
        for (lx, ly) in self.lamps:
            if not skia.Rect.Intersects(v, skia.Rect.MakeLTRB(lx - 1500, ly - 1500, lx + 1500, ly + 1500)):
                continue
            p = rad(lx, ly, 1300, [(255, 200, 130, 40), (255, 190, 120, 0)])
            p.setBlendMode(skia.BlendMode.kPlus)
            c.drawRect(skia.Rect.MakeLTRB(lx - 1300, ly - 1300, lx + 1300, ly + 1300), p)
            # the lamp: a clamp on the rail, a caged bulb
            c.drawRect(skia.Rect.MakeXYWH(lx - 60, ly - 140, 120, 70), paint((40, 42, 44), 1.0))
            c.drawCircle(lx, ly, 70, rad(lx - 20, ly - 20, 90, [(255, 255, 240), (255, 214, 150)]))
            cage = paint((34, 34, 36), 1.0, stroke=11)
            c.drawCircle(lx, ly, 86, cage)
            for dx in (-42, 0, 42):
                c.drawLine(lx + dx, ly - 84, lx + dx, ly + 84, cage)


# ------------------------------------------------------------------ the bands and the fixed lines
class Band(Item):
    """Bottom: from y down, the concrete in deep shade (opaque: nothing behind the captions). Top: a faint shade."""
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
            draw_wall(c, res, res.view)
            c.restore()
            mp = paint((34, 40, 48), 1.0)
            mp.setBlendMode(skia.BlendMode.kMultiply)
            c.drawRect(r, mp)
            c.drawRect(r, lin(0, y0, 0, Hh, [(0, 0, 0, 30), (0, 0, 0, 80), (0, 0, 0, 130)], [0.0, 0.4, 1.0]))
        else:
            c.drawRect(r, lin(0, 0, 0, y0, [(0, 4, 8, 90), (0, 4, 8, 0)]))
        mk = lin(0, y0, 0, y1, [(0, 0, 0, 0), (0, 0, 0, 255)])
        mk.setBlendMode(skia.BlendMode.kDstIn)
        mk.setAntiAlias(False)
        c.drawRect(skia.Rect.MakeLTRB(0, min(y0, y1) - 2, W, max(y0, y1)), mk)
        c.restore()
        c.restore()


class Disclaimer(Item):
    """The fixed lines just under the scene, all film long, in light type on the shaded concrete."""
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
            dtext(c, res, s, x, y, fs, "labs", paint((236, 234, 226), 0.96), 0.02, "center")
        c.restore()


# ------------------------------------------------------------------ the film
def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    BOARD.make()
    look = dict(board="charcoal.png", bg=BG, grade=(1.0, 1.0, 1.02), grain=0.014, glow=0.12, vignette=0.32,
                curve=0.10, dim=DIM)
    film = Film(dur, fps=30, look=look)
    kit.use_look("night")
    film.fade_in, film.fade_out = 0.0, 0.0                       # the last frame IS the first frame
    film.room_tone = []
    add = film.add
    film._frames = []

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.16, zmax=1.6, radius=None, xmin=None):
        zw, zh = (RIGHT_F - LEFT_F) * FW / (x1 - x0), (BOT_F - TOP_F) * FH / (y1 - y0)
        z = min(zmax, zw, zh) * k
        film._frames.append((round(t, 2), round(zw, 3), round(zh, 3)))
        cx = (x0 + x1) / 2 + (0.5 - (LEFT_F + RIGHT_F) / 2) * FW / z
        if xmin is not None and cx - 0.5 * FW / z < xmin:        # keep the pillar's floor numbers wholly out of frame
            cx = xmin + 0.5 * FW / z
        cy = (y0 + y1) / 2 + (0.5 - (TOP_F + BOT_F) / 2) * FH / z
        film.cam(t, cx, cy, z, rot)
        lx, ly = light or ((x0 + x1) / 2, (y0 + y1) / 2)
        film.focus(t, lx, ly, radius or 0.9 * FH / z, strength)
        return z

    def frame_top(t, x0, x1, y_top, rot=0.0, strength=0.16):
        """Width-limited zoom on x0..x1, the frame's TOP edge at y_top (a clean gap: nothing readable cut)."""
        z = (RIGHT_F - LEFT_F) * FW / (x1 - x0)
        cx = (x0 + x1) / 2 + (0.5 - (LEFT_F + RIGHT_F) / 2) * FW / z
        cy = y_top + 0.5 * FH / z
        film.cam(t, cx, cy, z, rot)
        film.focus(t, (x0 + x1) / 2, y_top + (TOP_F + BOT_F) / 2 * FH / z, 0.9 * FH / z, strength)
        film._frames.append((round(t, 2), round(z, 3), "top"))
        return z

    def S(text, x, y, size, t=None, rgb=WHITE, align="center", **kw):
        return dict(text=text, x=x, y=y, size=size, t=t, rgb=rgb, align=align, **kw)

    def crow(y_top, size, font="paint"):
        return y_top + cap(font) * size

    add(Wall())
    add(Shaft())

    # ------------------------------------------------------------ word times
    w1 = dict(one=W(1, "One"), year=W(1, "year."))
    w2 = dict(median=W(2, "median"), elev=W(2, "elevator"), inst=W(2, "installers"), tw=W(2, "twenty"))
    w3 = dict(typ=W(3, "typical"), way=W(3, "way"), high=W(3, "high"), dip=W(3, "diploma."))
    w4 = dict(median=W(4, "Median"), middle=W(4, "middle"), worker=W(4, "worker,"), start=W(4, "starting"),
              sal=W(4, "salary."))
    w5 = dict(train=W(5, "Training"), begins=W(5, "begins"), four=W(5, "four-year"), paid=W(5, "paid"),
              app=W(5, "apprenticeship."))
    w6 = dict(app=W(6, "Apprentices"), start=W(6, "start"), half=W(6, "half"), trained=W(6, "trained"),
              pay=W(6, "pay."))
    w7 = dict(most=W(7, "Most"), req=W(7, "require"), lic=W(7, "license."))
    w8 = dict(work=W(8, "work"), phys=W(8, "physically"), dem=W(8, "demanding;"), some=W(8, "some"), call=W(8, "call", 1),
              clock=W(8, "clock."))
    w9 = dict(elev=W(9, "Elevator"), small=W(9, "small"), trade=W(9, "trade:"), tf=W(9, "twenty-four"),
              jobs=W(9, "jobs."))
    w10 = dict(elec=W(10, "Electricians"), sim=W(10, "similar"), eight=W(10, "eight"), jobs=W(10, "jobs,"),
               with_=W(10, "with"), median=W(10, "median"), sixty=W(10, "sixty-three"), ninety=W(10, "ninety."))
    w11 = dict(pay=W(11, "Pay"), skills=W(11, "skills"), scarce=W(11, "scarce"), hard=W(11, "hard"),
               learn=W(11, "learn."))
    w12 = dict(some=W(12, "Some"), learn=W(12, "learn"), paid=W(12, "paid."))

    x0R, x1R = XR - CW / 2, XR + CW / 2                          # 700 .. 3800
    x0L, x1L = XL - CW / 2, XL + CW / 2                          # -3800 .. -700
    t_glide = w12["paid"] + 0.12                                  # the glide home starts
    t_A = dur - 0.62                                             # ... and lands on frame 0

    # ============================================================ A  THE HOOK (frame 0; lines 1, 2) - right lane
    RY = fy(F.FL_ELEV)                                           # the car's roof: $109,910 = 10.991 floors
    car_rows = [(F.A_CAR[0], 200.0, 180.0, "plateb"), (F.A_CAR[1], 420.0, 180.0, "plateb")]
    assert max(mw(r[0], r[2], r[3], 0.02) for r in car_rows) < 2660 - 160
    sub_s = min(300.0, fit(F.A_SUB, CW, "paint", 0.02))
    y_sub = RY - 300 - 170
    job_s = min(460.0, fit(F.A_JOB, CW, "paint", 0.02))
    y_job = y_sub - cap("paint") * sub_s - 150
    big_s = min(1000.0, fit(F.A_BIG, CW, "paint", 0.01))
    plate_off = L(3) + 0.3                                       # the car's name plate: line 2 only
    y_big = y_job - cap("paint") * job_s - 190
    q_s = min(700.0, fit(F.A_Q1, CW, "paint", 0.02), fit(F.A_Q2, CW, "paint", 0.02))
    y_q2 = y_big - cap("paint") * big_s - 230
    y_q1 = y_q2 - cap("paint") * q_s - 140
    yA_top = y_q1 - cap("paint") * q_s
    t_qoff = L(4) - 0.35                                          # the question steps aside from the range view
    t_rows_off = t_glide - 0.1                                    # line 2's rows leave for the loop
    add(Sign([S(F.A_Q1, XR, y_q1, q_s, t_off=t_qoff, back=t_glide),
              S(F.A_Q2, XR, y_q2, q_s, t_off=t_qoff, back=t_glide),
              S(F.A_BIG, XR, y_big, big_s, rgb=LIME, track=0.01)]))
    add(Sign([S(F.A_JOB, XR, y_job, job_s, t=w2["elev"] - 0.03, wipe=True, wdur=0.35, t_off=t_rows_off),
              S(F.A_SUB, XR, y_sub, sub_s, t=w2["median"] - 0.05, wipe=True, wdur=0.35, t_off=t_rows_off)]))
    add(Car(XR, lambda t: RY, plate=(car_rows, w2["elev"] + 0.15), plate_off=plate_off))
    bA0 = (XR - 1650, yA_top - 120, XR + 1650, RY + CAR_H + 80)

    # ============================================================ B  THE WAY IN (line 3) - right lane, ground
    yB0 = -3060.0
    bh_s = min(430.0, fit("TYPICAL ENTRY-LEVEL", CW, "paint", 0.02))
    y_bh1 = crow(yB0, bh_s)
    y_bh2 = y_bh1 + 110 + cap("paint") * bh_s
    t_Boff = L(4) - 0.1
    add(Sign([S("TYPICAL ENTRY-LEVEL", XR, y_bh1, bh_s, t=L(3) - 0.25, wipe=True, wdur=0.35),
              S("EDUCATION", XR, y_bh2, bh_s, t=L(3) - 0.05, wipe=True, wdur=0.3)], t_out=t_Boff))
    assert "TYPICAL ENTRY-LEVEL EDUCATION" == F.B_HEAD
    dip_w, dip_h = 2500.0, 1480.0
    dip_y = y_bh2 + 170 + dip_h / 2
    dip = add(Diploma(XR - 40, dip_y, dip_w, dip_h, w3["high"] - 0.05, rot=-1.3, t_out=t_Boff))
    bn_rows = [(F.B_NOTE[0], 190.0, 170.0, "plateb"), (F.B_NOTE[1], 370.0, 130.0, "plate")]
    bn_w = max(mw(r[0], r[2], r[3], 0.02) for r in bn_rows) + 320
    bn_h = 470.0
    bnote = add(Plate(XR + 60, dip_y + dip_h / 2 + 110 + bn_h / 2, bn_w, bn_h, bn_rows, t_in=w3["dip"] + 0.2,
                      rot=0.5, t_out=t_Boff))
    yB_end = bnote.y + bn_h / 2
    bB = (x0R - 100, yB0 - 120, x1R + 100, yB_end + 60)

    # ============================================================ C  THE MEDIAN, TO SCALE (line 4)
    y_hi, y_lo, y_md = fy(F.FL_P90), fy(F.FL_P10), RY
    t_C = L(4) - 0.1
    t_Coff = L(5) - 0.05
    add(RangeBar(230.0, 430.0, y_lo, y_hi, y_md, w4["median"] + 0.05, dur=0.7, t_out=t_Coff))
    lab_x = x1L - 40                                             # right edge of the labels (left lane)
    add(Marker(lab_x + 60, 470.0, y_md, LIME, w4["median"], t_out=t_Coff, width=24.0))
    add(Marker(lab_x + 60, 470.0, y_hi, WHITE, w4["median"] + 0.55, t_out=t_Coff, width=18.0))
    add(Marker(lab_x + 60, 470.0, y_lo, WHITE, w4["median"] + 0.55, t_out=t_Coff, width=18.0))
    ct_s, cv_s = 460.0, min(600.0, fit(F.C_TOP[1], CW, "paint", 0.02), fit(F.C_BOT[1], CW, "paint", 0.02))
    md_s = 700.0
    hm_s = min(440.0, fit(F.C_UP, 2600, "paint", 0.02), fit(F.C_DN, 2600, "paint", 0.02))
    t_rng = w4["median"] + 0.6                                    # the range ends land once the bar is painted
    add(Sign([S(F.C_TOP[0], lab_x, y_hi - 110, ct_s, t=t_rng, align="right"),
              S(F.C_TOP[1], lab_x, y_hi + 110 + cap("paint") * cv_s, cv_s, t=t_rng + 0.08, align="right"),
              S(F.C_BOT[0], lab_x, y_lo - 110, ct_s, t=t_rng + 0.16, align="right"),
              S(F.C_BOT[1], lab_x, y_lo + 110 + cap("paint") * cv_s, cv_s, t=t_rng + 0.24, align="right"),
              S(F.C_MID[0], lab_x, y_md + cap("paint") * md_s / 2, md_s, t=w4["median"] - 0.02, rgb=LIME,
                align="right"),
              S(F.C_UP, lab_x, y_md - 700, hm_s, t=w4["middle"] + 0.05, align="right", wipe=True, wdur=0.3),
              S(F.C_DN, lab_x, y_md + 700 + cap("paint") * hm_s, hm_s, t=w4["middle"] + 0.2, align="right", wipe=True,
                wdur=0.3)], t_out=t_Coff))
    ar_x = lab_x - mw(F.C_UP, hm_s, "paint", 0.02) - 180
    add(Arrow(ar_x, y_md - 700 - cap("paint") * hm_s * 0.2, y_md - 700 - 900, WHITE, w4["middle"] + 0.05,
              t_out=t_Coff))
    add(Arrow(ar_x, y_md + 700 + cap("paint") * hm_s * 0.8, y_md + 700 + 900, WHITE, w4["middle"] + 0.2,
              t_out=t_Coff))
    k_s = 330.0
    y_k1 = y_lo + 110 + cap("paint") * cv_s + 330 + cap("paint") * 260
    y_k2 = y_k1 + 100 + cap("paint") * k_s
    add(Sign([S(F.C_KEY[0], lab_x, y_k1, 260.0, t=t_C + 0.2, align="right", rgb=LIME, track=0.08),
              S(F.C_KEY[1], lab_x, y_k2, k_s, t=t_C + 0.3, align="right", wipe=True, wdur=0.35)], t_out=t_Coff))
    # the $ scale on the pillar (stays from here to the end)
    sc_rows = [S(txt, NUM_X, fy(kf) + 110 + cap("paint") * 230, 230.0, t=t_C + 0.25, rgb=LIME) for kf, txt in F.G_TICKS]
    sc_rows.append(S("$150K", NUM_X, fy(15) + 110 + cap("paint") * 230, 230.0, t=t_C + 0.25, rgb=LIME))
    add(Sign(sc_rows, t_out=t_glide - 0.2))
    bC = (x0L - 150, y_hi - 110 - cap("paint") * ct_s - 150, x1R + 100, y_k2 + 120)

    # ============================================================ D  THE APPRENTICESHIP (lines 5, 6, 7) - right lane
    yD0 = -7860.0
    dh_s = min(540.0, fit(F.D_HEAD, CW, "paint", 0.03))
    y_dh = crow(yD0, dh_s)
    t_Doff = None
    t_D5off = L(6) + 0.1                                         # line 5's rows leave for line 6 (top margin)
    add(Sign([S(F.D_HEAD, XR, y_dh, dh_s, t=L(5) - 0.05, wipe=True, wdur=0.4, track=0.03)], t_out=t_D5off))
    r_y, r_h = y_dh + 190, 180.0
    seg_l, gap_ = 650.0, 100.0
    assert abs(4 * seg_l + 3 * gap_ - CW) < 1e-6
    t_seg = [w5["begins"] - 0.05, w5["begins"] + 0.2, w5["four"] - 0.2, w5["four"] + 0.02]
    segs = [(x0R + i * (seg_l + gap_), x0R + i * (seg_l + gap_) + seg_l + (gap_ if i < 3 else 0), t_seg[i])
            for i in range(4)]
    assert len(segs) == F.APPR_YEARS
    add(RailSections(segs, r_y, r_h, t_out=t_D5off))
    yr_s = 220.0
    y_yr = r_y + r_h + 80 + cap("paint") * yr_s
    add(Sign([S(F.D_YEARS[i], x0R + i * (seg_l + gap_) + seg_l / 2, y_yr, yr_s, t=t_seg[i] + 0.05, rgb=LIME, track=0.05)
              for i in range(4)], t_out=t_D5off))
    ds_rows = [(F.D_SUB[0], 200.0, 170.0, "plateb"), (F.D_SUB[1], 400.0, 170.0, "plateb")]
    ds_w = max(mw(r[0], r[2], r[3], 0.02) for r in ds_rows) + 320
    ds_h = 500.0
    dsub = add(Plate(XR, y_yr + 140 + ds_h / 2, ds_w, ds_h, ds_rows, t_in=w5["paid"] - 0.05, rot=-0.4, t_out=t_D5off))
    y_D5b = dsub.y + ds_h / 2
    ph_s = 380.0
    y_ph = y_D5b + 230 + cap("paint") * ph_s
    add(Sign([S(F.D_PAY_HEAD, x0R, y_ph, ph_s, t=L(6) - 0.2, align="left", wipe=True, wdur=0.35, track=0.03)]))
    bl_s, bv_s = 250.0, 300.0
    bar_len, bar_h = 2300.0, 250.0
    rows_y, yy = [], y_ph
    for i in range(2):
        yl = yy + 140 + cap("paint") * bl_s
        yb = yl + 70
        rows_y.append((yl, yb))
        yy = yb + bar_h
    t_full, t_half = L(6) + 0.1, w6["half"] - 0.05
    add(Sign([S(F.D_ROWS[1][0], x0R, rows_y[0][0], bl_s, t=t_full - 0.1, align="left", track=0.03),
              S(F.D_ROWS[0][0], x0R, rows_y[1][0], bl_s, t=t_full + 0.05, align="left", track=0.03)]))
    add(PaintBar(x0R, rows_y[0][1], bar_len, bar_h, 1.0, WHITE, t_full, dur=0.45))
    add(PaintBar(x0R, rows_y[1][1], bar_len, bar_h, F.D_ROWS[0][2], LIME, t_half, dur=0.4, q_t=t_full + 0.1))
    assert F.D_ROWS[0][2] == 0.5 and F.D_ROWS[1][2] == 1.0                  # to one scale: half the length
    add(Sign([S(F.D_ROWS[1][1], x0R + bar_len + 60, rows_y[0][1] + bar_h / 2 + cap("paint") * bv_s / 2, bv_s,
                t=t_full + 0.45, align="left"),
              S(F.D_ROWS[0][1], x0R + bar_len * 0.5 + 60, rows_y[1][1] + bar_h / 2 + cap("paint") * bv_s / 2, bv_s,
                t=t_half + 0.4, align="left", rgb=LIME)]))
    assert x0R + bar_len + 60 + mw(F.D_ROWS[1][1], bv_s, "paint", 0.02) < x1R + 100
    y_D6b = rows_y[1][1] + bar_h
    lic_rows = [(F.D_LIC[0], 330.0, 300.0, "plateb"), (F.D_LIC[1], 560.0, 190.0, "plate"),
                (F.D_NOTE[0], 740.0, 120.0, "plate")]
    lic_w = max(mw(r[0], r[2], r[3], 0.02) for r in lic_rows) + 360
    lic_h = 860.0
    lic = add(Plate(XR, y_D6b + 240 + lic_h / 2, lic_w, lic_h, lic_rows, t_in=w7["req"] - 0.05, rot=0.6))
    yD_end = lic.y + lic_h / 2
    assert yD_end < yB0 - 150, (yD_end, yB0)
    assert yD0 > RY + CAR_H + 100, (yD0, RY + CAR_H)
    bD5 = (x0R - 100, yD0 - 120, x1R + 100, y_D5b + 80)
    bD6 = (x0R - 100, y_D5b - 200, x1R + 100, y_D6b + 100)
    bD7 = (x0R - 100, y_ph - cap("paint") * ph_s - 150, x1R + 100, yD_end + 80)

    # ============================================================ E  THE CATCH (line 8) - right lane, top
    yE0 = -18300.0
    eh_s = min(700.0, fit(F.E_HEAD[0], CW, "paint", 0.02), fit(F.E_HEAD[1], CW, "paint", 0.02))
    y_eh1 = crow(yE0, eh_s)
    y_eh2 = y_eh1 + 130 + cap("paint") * eh_s
    add(Sign([S(F.E_HEAD[0], XR, y_eh1, eh_s, t=w8["phys"] - 0.05, wipe=True, wdur=0.3),
              S(F.E_HEAD[1], XR, y_eh2, eh_s, t=w8["dem"] - 0.05, wipe=True, wdur=0.3)]))
    hat_s = 560.0
    hat_y = y_eh2 + 260
    add(HardHat(XR - 700, hat_y, hat_s, XR + 900, w8["dem"] + 0.2))
    eht_s = min(420.0, fit(F.E_HEIGHT, CW, "paint", 0.02))
    y_eht = hat_y + max(hat_s * 1.1, hat_s * 0.6 + 600) + 190 + cap("paint") * eht_s     # clear of the snap hook
    add(Sign([S(F.E_HEIGHT, XR, y_eht, eht_s, t=w8["dem"] + 0.35, wipe=True, wdur=0.35)]))
    pg_w, pg_h = 900.0, 520.0
    pg_y = y_eht + 220 + pg_h / 2
    add(Pager(XR, pg_y, pg_w, pg_h, w8["some"] - 0.2, w8["call"] - 0.05))
    ec_s1 = 420.0
    ec_s2 = min(560.0, fit(F.E_CALL[1], CW, "paint", 0.02))
    y_ec1 = pg_y + pg_h / 2 + 160 + cap("paint") * ec_s1
    y_ec2 = y_ec1 + 120 + cap("paint") * ec_s2
    add(Sign([S(F.E_CALL[0], XR, y_ec1, ec_s1, t=w8["call"] + 0.05, track=0.03),
              S(F.E_CALL[1], XR, y_ec2, ec_s2, t=w8["call"] + 0.2, rgb=LIME, wipe=True, wdur=0.35)]))
    en_rows = [(F.E_NOTE[0], 165.0, 140.0, "plateb")]
    en_w = mw(F.E_NOTE[0], 140.0, "plateb", 0.02) + 320
    en = add(Plate(XR + 700, y_ec2 + 150 + 130, en_w, 260.0, en_rows, t_in=w8["clock"] - 0.2, rot=-0.5))
    yE_end = en.y + 130
    assert yE_end < yA_top - 900, (yE_end, yA_top)
    bE = (x0R - 100, yE0 - 120, x1R + 100, yE_end + 80)

    # ============================================================ F  A SMALL TRADE (lines 9, 10) - left lane, top
    yF0 = -15950.0
    fh_s = min(620.0, fit(F.F_HEAD, CW, "paint", 0.03))
    y_fh = crow(yF0, fh_s)
    t_Foff = None
    fl_s = 330.0
    fbar_len, fbar_h = CW, 300.0
    y_fl1 = y_fh + 230 + cap("paint") * fl_s
    y_fb1 = y_fl1 + 70
    y_fl2 = y_fb1 + fbar_h + 200 + cap("paint") * fl_s
    y_fb2 = y_fl2 + 70
    fv_s = 560.0
    t_fj = w9["tf"] - 0.02
    t_fe = w10["eight"] - 0.05
    # (the chart's pull-back starts after the jobs bars have held >= 0.8 s)
    fbars = [add(PaintBar(x0L, y_fb1, fbar_len, fbar_h, F.JOBS_SHARE, LIME, t_fj - 0.35, dur=0.35)),
             add(PaintBar(x0L, y_fb2, fbar_len, fbar_h, 1.0, BLUE, t_fe, dur=0.35, q_t=L(9) + 0.3,
                          label=(F.F_ELEC_V, 300.0, (10, 20, 34))))]
    f_sl = F.JOBS_SHARE * fbar_len                               # the lime sliver: 3.0% of the rail
    assert abs(f_sl / fbar_len - 0.0301) < 0.0001
    frows = [S(F.F_HEAD, XL, y_fh, fh_s, t=L(9) - 0.25, wipe=True, wdur=0.35, track=0.03),
             S(F.F_ELEV, x0L, y_fl1, fl_s, t=w9["elev"] - 0.05, align="left", wipe=True, wdur=0.3, track=0.03),
             S(F.F_ELEV_V, x0L + f_sl + 110, y_fb1 + fbar_h / 2 + cap("paint") * fv_s / 2, fv_s, t=t_fj, rgb=LIME,
               align="left", q=F.qmarks(F.F_ELEV_V), q_t=w9["elev"]),
             S(F.F_ELEC, x0L, y_fl2, fl_s, t=L(9) + 0.3, align="left", wipe=True, wdur=0.3, track=0.03),
             S(F.F_ELEC_V_Q, x1L - 90 - 60, y_fb2 + fbar_h / 2 + cap("paint") * 300 / 2, 300.0, t=L(9) + 0.3,
               rgb=BLUE, align="right", t_off=t_fe, alpha=0.8)]
    pt_s = min(330.0, fit(F.F_PATH.split(": ")[1], CW, "paint", 0.02))
    y_pt1 = y_fb2 + fbar_h + 220 + cap("paint") * pt_s
    y_pt2 = y_pt1 + 100 + cap("paint") * pt_s
    frows += [S(F.F_PATH.split(": ")[0] + ":", XL, y_pt1, pt_s, t=w10["sim"] - 0.05, wipe=True, wdur=0.3),
              S(F.F_PATH.split(": ")[1], XL, y_pt2, pt_s, t=w10["sim"] + 0.15, wipe=True, wdur=0.35)]
    t_chart = max(t_fe + 0.35 + 0.9, w10["with_"] - 0.05)          # the jobs bars hold >= 0.8 s, then the pull-back
    add(Sign(frows, t_out=t_chart + 0.1))
    fn_rows = [(F.F_NOTE[0] + F.DOT + F.F_NOTE[1], 165.0, 140.0, "plateb")]
    fn_w = mw(fn_rows[0][0], 140.0, "plateb", 0.02) + 320
    fnote = add(Plate(XL - 500, y_pt2 + 140 + 130, fn_w, 260.0, fn_rows, t_in=w9["jobs"] - 0.1, rot=0.5,
                      t_out=t_chart + 0.1))
    yF_end = fnote.y + 130
    for it in fbars:
        it.t_out = t_chart + 0.1
    bF = (x0L - 200, yF0 - 120, -520.0, yF_end + 80)

    # ============================================================ G  THE CHART, TO SCALE (line 10)
    LY0, LY1 = fy(0.95), fy(F.FL_ELEC)                           # the left car parks at the ground landing, rides up
    t_r0, t_r1 = t_chart + 0.15, w10["sixty"] - 0.05

    def l_roof(t):
        return LY0 + (LY1 - LY0) * ease_in_out(ramp(t, t_r0, t_r1 - t_r0))
    add(Car(XL, l_roof, lamp=0.8))
    t_trav = t_chart + 0.05
    t_trav_off = t_glide - 0.15
    add(Travel(XR, lambda t: RY + CAR_H, LIME, t_trav, dur=0.7, t_out=t_trav_off))
    add(Travel(XL, lambda t: l_roof(t) + CAR_H, BLUE, t_r0, dur=0.01))
    gs_s = 300.0
    gv_s = min(1000.0, fit(F.G_ELEC_V, CW, "paint", 0.01))
    gn_s = min(520.0, fit(F.G_ELEC, CW, "paint", 0.03))
    y_gs = LY1 - 300 - 170
    y_gv = y_gs - cap("paint") * gs_s - 180
    y_gn = y_gv - cap("paint") * gv_s - 170
    add(Sign([S(F.G_ELEC, XL, y_gn, gn_s, t=t_chart + 0.2, wipe=True, wdur=0.35, track=0.03),
              S(F.G_ELEC_V, XL, y_gv, gv_s, t=w10["sixty"] - 0.02, rgb=BLUE, q=F.G_ELEC_V_Q, q_t=t_chart + 0.35),
              S(F.G_SUB, XL, y_gs, gs_s, t=w10["sixty"] + 0.3, wipe=True, wdur=0.3, track=0.03)]))
    yG_label_top = y_gn - cap("paint") * gn_s
    # the chart's scale key, low in the left lane
    gk_s = min(500.0, fit(F.C_KEY[1], CW, "paint", 0.02))
    add(Sign([S(F.C_KEY[0], XL, fy(2.9), 380.0, t=t_chart + 0.35, rgb=LIME, track=0.08),
              S(F.C_KEY[1], XL, fy(2.9) + 130 + cap("paint") * gk_s, gk_s, t=t_chart + 0.45, wipe=True, wdur=0.35)],
             t_out=t_glide - 0.2))
    add(Marker(-470.0, -80.0, LY1, BLUE, w10["sixty"] - 0.02, t_out=t_glide - 0.2, width=22.0))
    add(Marker(80.0, 470.0, RY, LIME, t_trav + 0.5, t_out=t_glide - 0.2, width=22.0))
    bG = (x0L - 150, y_big - cap("paint") * big_s - 150, x1R + 100, 420.0)

    # ============================================================ H  THE LESSON (lines 11, 12) - left lane
    h_s = min(560.0, fit(F.H_1[0], CW, "paint", 0.02), fit(F.H_1[1], CW, "paint", 0.02))
    h2_s = min(460.0, fit(F.H_2, CW, "paint", 0.02))
    y_h3 = yG_label_top - 380
    y_h2 = y_h3 - cap("paint") * h2_s - 260
    y_h1 = y_h2 - cap("paint") * h_s - 130
    add(Sign([S(F.H_1[0], XL, y_h1, h_s, t=w11["skills"] - 0.05, wipe=True, wdur=0.35),
              S(F.H_1[1], XL, y_h2, h_s, t=w11["hard"] - 0.05, wipe=True, wdur=0.35),
              S(F.H_2, XL, y_h3, h2_s, t=w12["some"] + 0.05, rgb=LIME, wipe=True, wdur=0.45)], t_out=t_A - 0.3))
    yH_top = y_h1 - cap("paint") * h_s
    bH = (x0L - 150, yH_top - 150, -520.0, LY1 + CAR_H + 80)

    # clusters that the chart's pull-back would show leave as it starts
    for it in film.items:
        if isinstance(it, (Sign, Plate, Diploma, RailSections, PaintBar)) and it.t_out is None:
            b = getattr(it, "rect", None)
            yc = None
            if isinstance(it, Sign):
                yc = it.rect.centerY()
                xc = it.rect.centerX()
            elif isinstance(it, (Plate, Diploma)):
                yc, xc = it.y, it.x
            elif isinstance(it, RailSections):
                yc, xc = it.y, it.segs[0][0]
            elif isinstance(it, PaintBar):
                yc, xc = it.y, it.x0
            _ = b
            if yc is not None and xc > 500 and RY + CAR_H < yc < 1000:          # right lane below the car: B and D
                it.t_out = t_chart + 0.05

    # ============================================================ the light
    pools = []
    for (x0, y0, x1, y1) in [bA0, bB, (x0R, yD0, x1R, y_D5b), (x0R, y_D5b, x1R, yD_end), bE, bF,
                             (x0L, yH_top, x1L, LY1 + CAR_H), (x0L, fy(6), x1L, fy(0))]:
        pools.append(((x0 + x1) / 2, (y0 + y1) / 2 - 0.08 * (y1 - y0), (x1 - x0) * 0.62 + 900,
                      (y1 - y0) * 0.66 + 1000, 1.0))
    pools.append((0.0, (y_hi + y_lo) / 2, 1400.0, (y_lo - y_hi) * 0.62, 0.7))       # the pillar, line 4
    pools.append((XL, (y_hi + y_lo) / 2, 2600.0, (y_lo - y_hi) * 0.6 + 600, 0.85))     # line 4's labels
    lo = RAILS[3] + 125                                          # the lamps clamp to the outer rails, outside them
    lamps = [(lo, yA_top + 300), (lo, yB0 + 200), (lo, yD0 + 400), (lo, yE0 + 300), (-lo, yF0 + 300),
             (-lo, yH_top + 300), (-lo, (y_hi + y_lo) / 2)]
    add(Light(pools, lamps))

    # ============================================================ camera
    fr = frame
    fr(0.0, *bA0)
    fr(L(2), *bA0, k=1.035, rot=0.05)
    fr(E(2) - 0.1, *bA0, k=1.05, rot=0.1)
    fr(L(3) + 0.45, *bB, rot=-0.2)
    fr(E(3) + 0.05, *bB, k=1.02, rot=-0.1)
    fr(L(4) + 0.5, *bC, rot=0.1)
    fr(E(4) + 0.15, *bC, rot=0.1)                                # the range chart holds still
    y_gap = RY - 320 - 30                                        # between line 2's sub row and the car's hitch
    assert y_sub + 40 < y_gap - 0 and y_gap < RY - 300
    frame_top(L(5) + 0.4, bD5[0], bD5[2], y_gap, rot=-0.15)
    frame_top(E(5) + 0.05, bD5[0], bD5[2], y_gap + 40)
    y6 = y_ph - cap("paint") * ph_s - 0.095 * FH / ((RIGHT_F - LEFT_F) * FW / (bD5[2] - bD5[0]))
    assert yD_end < y6 + (BOT_F - 0.01) * FH / ((RIGHT_F - LEFT_F) * FW / (bD5[2] - bD5[0]))   # the plate fits too
    frame_top(L(6) + 0.45, bD5[0], bD5[2], y6 - 450, rot=0.1)
    frame_top(E(6) + 0.05, bD5[0], bD5[2], y6 - 450, rot=0.1)   # the pay bars hold still
    frame_top(L(7) + 0.35, bD5[0], bD5[2], y6 - 560, rot=-0.1)
    frame_top(E(7) + 0.1, bD5[0], bD5[2], y6 - 600, rot=-0.1)
    fr(L(8) + 0.55, *bE, rot=0.2, xmin=-40.0)
    fr(E(8) + 0.05, *bE, k=1.015, rot=0.1, xmin=-40.0)
    fr(L(9) + 0.45, *bF, rot=-0.15)
    fr(t_fe - 0.2, *bF, k=1.015)
    fr(t_chart, *bF, k=1.015)                                    # the jobs bars hold still
    z_g = fr(t_chart + 1.0, *bG, rot=0.0)
    fr(w10["sixty"] + 0.35, *bG, k=1.0)
    fr(E(10) + 0.2, *bG, k=1.0)
    fr(L(11) + 0.5, *bH, rot=-0.1)
    fr(E(11) + 0.1, *bH, k=1.01)
    fr(t_glide, *bH, k=1.02, rot=0.05)
    fr(t_A, *bA0)

    def wob(t):
        hx = 7 * math.sin(t * 0.83 + 1.3) + 4 * math.sin(t * 1.71 + 0.2) + 2.5 * math.sin(t * 3.3)
        hy = 6 * math.sin(t * 0.67 + 2.1) + 3.5 * math.sin(t * 1.93 + 1.1) + 2 * math.sin(t * 2.9 + 0.5)
        hr = 0.12 * math.sin(t * 0.51 + 0.4) + 0.05 * math.sin(t * 1.37)
        return hx, hy, hr
    k0 = [k for k in film.cam_keys if k[0] == 0.0][0]
    w0 = wob(0.0)
    n0 = int(math.ceil((dur - 0.5) * 30))
    hold = [m / 30 for m in range(n0, int(math.floor(dur * 30)) + 1)] + [dur]
    assert E(12) - 0.7 < t_glide < t_A < hold[0] - 0.05, ("no room for the loop", E(12), t_glide, t_A, hold[0])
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
    for x in cues:
        g = x["gain"]
        if x["type"] not in ("whoosh", "boom", "riser", "impact"):
            g = min(g, 0.1)
        film.sfx.append(dict(x, gain=round(g, 3)))
    sprays, plates, rails, bars = [], [], [], []
    for it in film.items:
        if isinstance(it, Sign):
            for r in it.rows:
                if r.get("t") is not None and r["t"] > 0.2:
                    sprays.append((r["t"], r.get("wdur", 0.3) if r.get("wipe") else 0.12, r["size"]))
        if isinstance(it, Plate) and it.t_in > 0.2:
            plates.append(it.t_in)
        if isinstance(it, RailSections):
            rails += [s[2] for s in it.segs]
        if isinstance(it, PaintBar):
            bars.append((it.t, it.dur))
    film._sound = dict(sections=(L(3), L(5), L(8), L(9), L(11)), t_A=t_A, t_g=t_glide, sprays=sprays, plates=plates,
                       rails=rails, bars=bars, diploma=w3["high"] - 0.05, hat=w8["dem"] + 0.2, pager=w8["call"] - 0.05,
                       ride=(t_r0, t_r1), travel=(t_trav, t_trav + 0.7), range=(w4["median"] + 0.05, 0.7),
                       dings=(t_r1, t_A),
                       subs=(w1["one"], w4["median"], w9["tf"], t_fe, w10["sixty"]), lesson=L(11),
                       tense=(L(8), E(8)))
    film._hits = dict(t0=0.0, **{f"l{i}": E(i) - 0.05 for i in range(1, 13)}, chart=t_chart, glide=t_glide,
                      loop=t_A, end=dur - 0.03)
    film._boxes = dict(A=bA0, B=bB, C=bC, D5=bD5, D6=bD6, D7=bD7, E=bE, F=bF, G=bG, H=bH)
    film._timing_report = T.report()
    _ = (z_g, t_Boff, t_Doff, t_Foff, dip, PAD)
    return film
