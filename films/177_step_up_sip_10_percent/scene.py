"""177: STEP-UP SIP: RS 10,000 A MONTH, RS 99 LAKH VS RS 1.97 CRORE.  Vertical Short (1080x1920) on this film's own
world, THE STEPWELL AT SUNRISE: a sandstone stepwell wall seen straight on, honey ashlar courses crossed by zig-zag
flights of steps, the low sun from the upper left (warm on the upper wall, cool shade on the floor), polished black
granite plaques set into the stone with gold-leaf and ivory incised letters, red-ochre (geru) paint for the masons'
notes, a sliver of dawn sky over the rim and a strip of green water under the floor. Type: Halant (incised figures),
Martel Sans (labels), Amita (none on screen yet). Every figure comes from facts.py and lands whole on its spoken word
(before it: dashes; never a rolling number).

  TRUE SCALE  The stair: 20 sandstone steps, one per year, a step's height = that year's monthly SIP (320 world px =
              Rs 10,000): flat, all 20 at Rs 10,000; step-up, Rs 10,000 x 1.1^k up to Rs 61,159 (6.12 x). The two
              pillars: 1 block = Rs 1 lakh, 6 blocks a course (running bond): FLAT 24 plain + 74.93 gilded = 98.93
              blocks; STEP-UP 68.73 plain + 128.19 gilded = 196.92 blocks. The ghost on the flat pillar rises to the
              step-up pillar's height (what a flat SIP at about 17% a year would reach).
  Layout (x right, y down, world px; the stepwell floor at y = 0):
      A   HOOK     plaque: SAME SIP ..., Rs 1.97 CRORE / OR / Rs 99 LAKH, WHAT CHANGED?   (x X1, top)     1, 2, 13
      B   MATHS    plaque: 20 YEARS, 12% YEARLY RETURN (ASSUMED)                         (x X1)          3
      S   STAIR    the 20 steps on the floor, header plaque, the year-20 tablet          (x X1, floor)   4, 6, 7
      P   PILLARS  a deep niche: the FLAT and STEP-UP pillars, the ghost                  (x X2, floor)   5, 8, 9, 10
      F   LESSON   plaque: THE HABIT, PAY RISE -> SIP RISE, the disclaimer               (x X2, top)     11, 12
Camera: A (frame 0) -> B -> S -> whip right to P -> back to S (push in, pull back up the stair) -> P (ride up the
step-up pillar, then both) -> up to F -> a glide left into A; the last 0.5 s holds it frame by frame (handheld wobble
cancelled), so the last frame is the first.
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
BG = (104, 80, 62)                 # under everything
SANDL = (222, 178, 130)            # the floor and the plaques' frames (a little lighter than the wall)
CREAM = (240, 226, 198)            # the true-scale blocks: a paler stone than the wall
CARVE = (64, 40, 26)               # incised letters in sandstone
GERU = (128, 38, 22)               # red-ochre paint on sandstone
OCHRE = (238, 124, 80)             # red ochre on the dark niche / granite
IVORY = (238, 230, 212)            # ivory incised letters in granite
IMUTE = (168, 160, 148)            # quieter ivory
GOLD1, GOLD2, GOLD3 = (255, 230, 150), (220, 166, 66), (250, 210, 116)
SHADOW = (38, 22, 12)
DIM = (40, 28, 24)                 # the spotlight's falloff
WATER = (24, 58, 50)

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.085, 0.632
LEFT_F, RIGHT_F = 0.068, 0.865
X1, X2 = 0.0, 5200.0
HW = 1700.0                        # half width of a cluster
RIM_Y = -12730.0                   # the stepwell's rim (sky above)
DUR = 45.0


# ------------------------------------------------------------------ font metrics and drawing helpers
_TF = {}


def tf(font):
    if font not in _TF:
        _TF[font] = skia.Typeface.MakeFromFile(str(HERE / "fonts" / f"{font}.ttf"))
    return _TF[font]


def mw(text, size, font, track=0.0):
    f = skia.Font(tf(font), size)
    return sum(f.getWidths(f.textToGlyphs(text))) + track * size * max(0, len(text) - 1)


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


def rrect(x0, y0, x1, y1, r):
    return skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y1), r, r)


def mix(a, b, k):
    return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))


def jit(seed, k):
    """A steady pseudo-random number in -1..1 for (seed, k)."""
    v = math.sin(seed * 12.9898 + k * 78.233) * 43758.5453
    return 2 * (v - math.floor(v)) - 1


def soft_shadow(c, res, r, a, rgb=SHADOW, grow=0.10, dx=0.0, dy=0.0):
    p = skia.Paint(AntiAlias=True)
    p.setAlphaf(max(0.0, min(1.0, a)))
    p.setColorFilter(skia.ColorFilters.Blend(col(rgb), skia.BlendMode.kSrcIn))
    g = max(r.width(), r.height()) * grow
    c.drawImageRect(tex(res, "rshadow", 256), r.makeOffset(dx, dy).makeOutset(g * 0.6, g), SAMPLING, p)


def mult_paint(a=1.0):
    p = skia.Paint()
    p.setBlendMode(skia.BlendMode.kMultiply)
    p.setAlphaf(max(0.0, min(1.0, a)))
    return p


class It(Item):
    """Item with AWAY windows: away = [(t_leave, t_back), ...]: hidden from t_leave (a 0.3 s fade) until t_back (a
    0.35 s fade back in; None = for good). (-10, t) = hidden until the camera arrives at t."""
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


# ------------------------------------------------------------------ the wall, the rim, the floor, the sun
def ground(c, res, v):
    c.drawRect(v, paint(BG, 1.0))
    tile_rect(c, tex(res, "wall", 1024), v, BOARD.WALL_TILE, None, ox=-700.0, oy=-300.0,
              pad=2.5 / max(1e-6, res.screen_scale))


class Wall(Item):
    """The stepwell wall: ashlar and flights everywhere (make_board.py); above the rim, the dawn sky."""
    z = -100

    def __init__(self):
        super().__init__(-5.0, None, None, False)

    def draw(self, c, res, t):
        v = res.view
        ground(c, res, v)
        if v.top() < RIM_Y + 400:
            top = min(v.top(), RIM_Y - 4000)
            sky = skia.Rect.MakeLTRB(v.left(), top, v.right(), RIM_Y)
            c.drawRect(sky, lin(0, RIM_Y - 700, 0, RIM_Y - 150, [(150, 182, 220), (206, 214, 222), (255, 224, 184)],
                                [0.0, 0.55, 1.0]))
            c.drawRect(sky, rad(-3200, RIM_Y - 200, 5200, [(255, 236, 196, 170), (255, 214, 160, 60),
                                                           (255, 214, 160, 0)], [0.0, 0.45, 1.0]))
            # the parapet: a coping stone with a sunlit top edge, then a course in shade
            c.drawRect(skia.Rect.MakeLTRB(v.left(), RIM_Y - 150, v.right(), RIM_Y + 90), paint((196, 150, 104)))
            c.drawRect(skia.Rect.MakeLTRB(v.left(), RIM_Y - 150, v.right(), RIM_Y - 112), paint((255, 230, 190)))
            c.drawRect(skia.Rect.MakeLTRB(v.left(), RIM_Y + 90, v.right(), RIM_Y + 260),
                       lin(0, RIM_Y + 90, 0, RIM_Y + 260, [(60, 36, 22, 150), (60, 36, 22, 0)]))
            x = math.floor(v.left() / 900) * 900
            while x < v.right():
                c.drawLine(x, RIM_Y - 112, x, RIM_Y + 90, paint((120, 86, 58), 0.8, stroke=8))
                x += 900


class Floor(It):
    """The stepwell floor: a sandstone ledge (sunlit top edge, a face for carved words) over green water."""
    z = -40

    def __init__(self, x0, x1, y, face=560.0):
        super().__init__(-5.0, None, None, False)
        self.x0, self.x1, self.y, self.face = x0, x1, y, face

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 100, self.y - 200, self.x1 + 100, self.y + self.face + 2600)

    def draw(self, c, res, t):
        y, f = self.y, self.face
        r = skia.Rect.MakeLTRB(self.x0, y, self.x1, y + f)
        c.drawRect(skia.Rect.MakeLTRB(self.x0, y + f, self.x1, y + f + 2600),
                   lin(0, y + f, 0, y + f + 1400, [(46, 84, 70), WATER, (12, 30, 26)], [0.0, 0.35, 1.0]))
        for k in range(26):                                  # sun glints on the water
            gx = self.x0 + (self.x1 - self.x0) * (0.5 + 0.5 * jit(7, k))
            gy = y + f + 80 + 600 * (0.5 + 0.5 * jit(9, k))
            c.drawOval(skia.Rect.MakeXYWH(gx, gy, 140 + 120 * abs(jit(3, k)), 10), paint((210, 236, 200), 0.22))
        c.drawRect(r, paint(SANDL))
        p = mult_paint(1.0)
        c.save()
        c.clipRect(r)
        tile_rect(c, tex(res, "grain", 512), r, BOARD.GRAIN_TILE, p, pad=2.5 / max(1e-6, res.screen_scale))
        x = self.x0
        while x < self.x1:                                   # the slab joints
            c.drawLine(x, y, x, y + f, paint((120, 86, 58), 0.7, stroke=8))
            x += 1300
        c.restore()
        c.drawRect(skia.Rect.MakeLTRB(self.x0, y - 34, self.x1, y + 6), paint((255, 236, 198)))       # the lit edge
        c.drawRect(skia.Rect.MakeLTRB(self.x0, y + 6, self.x1, y + 40), lin(0, y + 6, 0, y + 40,
                                                                          [(90, 60, 40, 120), (90, 60, 40, 0)]))
        c.drawRect(skia.Rect.MakeLTRB(self.x0, y + f - 40, self.x1, y + f), paint((70, 46, 30), 0.6))


SUN_BASE_TOP = (246, 232, 214)     # the upper wall: in the sun
SUN_BASE_BOT = (150, 146, 170)     # the floor of the well: cool shade


class Sun(Item):
    """Everything multiplied down to the light at its height (warm sun high on the wall, cool shade on the floor),
    lifted back in a soft warm pool over each cluster."""
    z = 88

    def __init__(self, pools):
        super().__init__(-5.0, None, None, False)
        self.pools = pools

    def draw(self, c, res, t):
        v = res.view
        lp_ = skia.Paint()
        lp_.setBlendMode(skia.BlendMode.kMultiply)
        c.saveLayer(v, lp_)
        c.drawRect(v, lin(0, -11000, 0, -2500, [SUN_BASE_TOP, (214, 200, 196), SUN_BASE_BOT], [0.0, 0.45, 1.0]))
        if v.top() < RIM_Y - 150:                            # the sky is not in the well's light
            c.drawRect(skia.Rect.MakeLTRB(v.left(), v.top(), v.right(), RIM_Y - 150), paint((255, 255, 255)))
        for (x, y, rx, ry, warm) in self.pools:
            if x + rx * 1.4 < v.left() or x - rx * 1.4 > v.right() or y + ry * 1.4 < v.top() or y - ry * 1.4 > v.bottom():
                continue
            c.save()
            c.translate(x, y)
            c.scale(rx / ry, 1.0)
            p = rad(-ry * 0.10, -ry * 0.12, ry * 1.35, [warm, mix(warm, (238, 226, 214), 0.4), (200, 190, 196, 0)],
                    [0.0, 0.55, 1.0])
            p.setBlendMode(skia.BlendMode.kLighten)
            c.drawRect(skia.Rect.MakeLTRB(-ry * 1.4, -ry * 1.4, ry * 1.4, ry * 1.4), p)
            c.restore()
        c.restore()


# ------------------------------------------------------------------ type
KIND = {"gold": GOLD2, "ivory": IVORY, "imute": IMUTE, "ochre": OCHRE, "carve": CARVE, "geru": GERU,
        "lime": (246, 242, 230)}
INCISED = ("gold", "ivory", "imute", "ochre")       # cut into black granite
FONT = {"gold": "fig", "ivory": "lab", "imute": "labs", "ochre": "lab", "carve": "lab", "geru": "lab", "lime": "lab"}


def gold_paint(y, size, a):
    return lin(0, y - size * 0.75, 0, y + size * 0.05, [GOLD1 + (int(255 * a),), GOLD2 + (int(255 * a),),
                                                       GOLD3 + (int(255 * a),)], [0.0, 0.55, 1.0])


def draw_row(c, res, row, x, y, a, t):
    """One line of type. t (lands): before it nothing (or ph: a placeholder text / a dashed blank); never a rolling
    number. t_off fades a row out; t_back brings the placeholder back (the loop)."""
    text, size = row["text"], row["size"]
    kind = row.get("kind", "ivory")
    font = row.get("font", FONT[kind])
    track = row.get("track", 0.0)
    align = row.get("align", "center")
    if row.get("max_w"):
        size = min(size, fit(text, row["max_w"], font, track))
    tl = row.get("t")
    back = row.get("t_back")
    if back is not None and tl is not None and t >= back:
        tl = 1e9                                           # the loop: the row is unset again
    if row.get("t_off") is not None and t >= row["t_off"] + 0.3:
        return
    w = mw(text, size, font, track)
    x0 = x - w / 2 if align == "center" else x - w if align == "right" else x
    if tl is not None and t < tl:
        ph = row.get("ph")
        if isinstance(ph, str):
            dtext(c, res, ph, x, y, size, font, paint(IMUTE if kind in INCISED else CARVE, 0.55 * a), track, align)
        elif ph:
            gp = paint(IMUTE if kind in INCISED else CARVE, 0.55 * a, stroke=max(6.0, size * 0.035))
            gp.setPathEffect(skia.DashPathEffect.Make([size * 0.16, size * 0.11], 0.0))
            c.drawLine(x0, y + size * 0.04, x0 + w, y + size * 0.04, gp)
        return
    u = 1.0 if tl is None else ease_out_cubic(ramp(t, tl, 0.12))
    if row.get("t_off") is not None:
        u *= 1 - ramp(t, row["t_off"], 0.25)
    aa = a * u
    if aa <= 0.01:
        return
    c.save()
    if tl is not None and t < tl + 0.2:                    # cut in: a hair large, settling
        k = 1.0 + 0.05 * (1 - ramp(t, tl, 0.2))
        cy_ = y - size * 0.36
        cx_ = x0 + w / 2
        c.translate(cx_, cy_)
        c.scale(k, k)
        c.translate(-cx_, -cy_)
    d = max(2.0, size * 0.028)
    if kind in INCISED:                                    # a groove in polished granite: lit lower rim, dark upper
        dtext(c, res, text, x + d * 0.7, y + d * 0.8, size, font, paint((150, 140, 128), 0.55 * aa), track, align)
        dtext(c, res, text, x - d * 0.6, y - d * 0.7, size, font, paint((0, 0, 0), 0.9 * aa), track, align)
        p = gold_paint(y, size, aa) if kind == "gold" else paint(row.get("rgb") or KIND[kind], 0.97 * aa)
        dtext(c, res, text, x, y, size, font, p, track, align)
        if kind == "gold" and tl is not None and tl < t < tl + 0.9:          # the sun catches the new gold
            g = ramp(t, tl, 0.9)
            gx = x0 - w * 0.2 + (w * 1.4) * g
            gp = lin(gx - size * 0.9, y - size, gx + size * 0.9, y, [(255, 255, 240, 0), (255, 252, 230, int(200 * aa)),
                                                                     (255, 255, 240, 0)])
            gp.setBlendMode(skia.BlendMode.kPlus)
            c.saveLayer(skia.Rect.MakeLTRB(x0 - 40, y - size * 1.1, x0 + w + 40, y + size * 0.3), None)
            dtext(c, res, text, x, y, size, font, paint((255, 255, 255), 1.0), track, align)
            gp.setBlendMode(skia.BlendMode.kSrcIn)
            c.drawRect(skia.Rect.MakeLTRB(x0 - 40, y - size * 1.1, x0 + w + 40, y + size * 0.3), gp)
            c.restore()
    elif kind == "carve":                                  # incised in sandstone
        dtext(c, res, text, x + d * 0.7, y + d * 0.8, size, font, paint((255, 236, 200), 0.7 * aa), track, align)
        dtext(c, res, text, x - d * 0.5, y - d * 0.6, size, font, paint((24, 14, 8), 0.45 * aa), track, align)
        dtext(c, res, text, x, y, size, font, paint(row.get("rgb") or CARVE, 0.97 * aa), track, align)
    else:                                                  # paint on stone
        dtext(c, res, text, x, y + size * 0.02, size, font, paint((40, 20, 10), 0.25 * aa, blur=max(2.0, size * 0.05)),
              track, align)
        dtext(c, res, text, x, y, size, font, paint(row.get("rgb") or KIND[kind], 0.94 * aa), track, align)
    c.restore()


class Type(It):
    """Rows of type. (x, y) = the anchor; rows: dict(text, dy, size, kind, t, ph, max_w, dx, align, t_off)."""
    z = 70

    def __init__(self, x, y, rows, t_in=-5.0, t_out=None, w=3400.0, z=None, rot=0.0):
        super().__init__(t_in, t_out, z, False)
        self.x, self.y, self.rows, self.w, self.rot = x, y, list(rows), w, rot

    def bounds(self, res):
        dys = [r["dy"] for r in self.rows] or [0.0]
        dxs = [r.get("dx", 0.0) for r in self.rows] or [0.0]
        return skia.Rect.MakeLTRB(self.x + min(dxs) - self.w - 600, self.y + min(dys) - 1400,
                                  self.x + max(dxs) + self.w + 600, self.y + max(dys) + 500)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.2)
        if a <= 0.01:
            return
        if self.rot:
            c.save()
            c.translate(self.x, self.y)
            c.rotate(self.rot)
            c.translate(-self.x, -self.y)
        for row in self.rows:
            draw_row(c, res, row, self.x + row.get("dx", 0.0), self.y + row["dy"], a, t)
        if self.rot:
            c.restore()


# ------------------------------------------------------------------ plaques, the niche
class Plaque(It):
    """A polished black granite slab set into the wall in a moulded sandstone frame, with a gilded fillet."""
    z = 10

    def __init__(self, x0, y0, x1, y1, t_in=-5.0, frame=96.0, fillet=True):
        super().__init__(t_in, None, None, False)
        self.b, self.fr, self.fillet = (x0, y0, x1, y1), frame, fillet

    def bounds(self, res):
        x0, y0, x1, y1 = self.b
        return skia.Rect.MakeLTRB(x0 - 300, y0 - 300, x1 + 400, y1 + 500)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t)
        if a <= 0.01:
            return
        x0, y0, x1, y1 = self.b
        f = self.fr
        soft_shadow(c, res, skia.Rect.MakeLTRB(x0, y0, x1, y1), 0.75 * a, grow=0.05, dx=70, dy=90)
        outer = skia.Rect.MakeLTRB(x0 - f, y0 - f, x1 + f, y1 + f)
        c.drawRect(outer, paint(SANDL, a))
        c.save()
        c.clipRect(outer)
        tile_rect(c, tex(res, "grain", 512), outer, BOARD.GRAIN_TILE, mult_paint(a),
                  pad=2.5 / max(1e-6, res.screen_scale))
        c.restore()
        # the moulding: a lit top and left, a shaded bottom and right, a step in
        c.drawRect(skia.Rect.MakeLTRB(x0 - f, y0 - f, x1 + f, y0 - f + 18), paint((255, 238, 204), 0.85 * a))
        c.drawRect(skia.Rect.MakeLTRB(x0 - f, y0 - f, x0 - f + 18, y1 + f), paint((255, 238, 204), 0.6 * a))
        c.drawRect(skia.Rect.MakeLTRB(x0 - f, y1 + f - 20, x1 + f, y1 + f), paint((88, 58, 38), 0.8 * a))
        c.drawRect(skia.Rect.MakeLTRB(x1 + f - 20, y0 - f, x1 + f, y1 + f), paint((88, 58, 38), 0.7 * a))
        c.drawRect(skia.Rect.MakeLTRB(x0 - f * 0.45, y0 - f * 0.45, x1 + f * 0.45, y1 + f * 0.45),
                   paint((120, 84, 56), 0.55 * a, stroke=8))
        inner = skia.Rect.MakeLTRB(x0, y0, x1, y1)
        c.drawRect(inner, paint((20, 20, 23), a))
        c.save()
        c.clipRect(inner)
        tp = skia.Paint()
        tp.setAlphaf(a)
        tile_rect(c, tex(res, "granite", 1024), inner, BOARD.GRANITE_TILE, tp, ox=x0 * 0.37, oy=y0 * 0.21,
                  pad=2.5 / max(1e-6, res.screen_scale))
        # polish: the dawn sky in the stone (a soft diagonal sheen) and the recess's own shadow on the top and left
        c.drawRect(inner, lin(x0, y0, x1, y1, [(255, 236, 214, int(26 * a)), (255, 236, 214, 0),
                                               (255, 236, 214, int(10 * a)), (255, 236, 214, 0)], [0.0, 0.35, 0.62, 1.0]))
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y0 + 70), lin(0, y0, 0, y0 + 70, [(0, 0, 0, int(170 * a)),
                                                                                  (0, 0, 0, 0)]))
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x0 + 60, y1), lin(x0, 0, x0 + 60, 0, [(0, 0, 0, int(140 * a)),
                                                                                  (0, 0, 0, 0)]))
        c.restore()
        if self.fillet:
            ins = 52.0
            c.drawRect(skia.Rect.MakeLTRB(x0 + ins, y0 + ins, x1 - ins, y1 - ins),
                       paint((206, 160, 72), 0.85 * a, stroke=9))


class Niche(It):
    """A deep recess in the wall with a pointed arch: darker stone in shade, the recess's edges cast in."""
    z = -20

    def __init__(self, x0, x1, y_top, y_bot, arch=900.0):
        super().__init__(-5.0, None, None, False)
        self.x0, self.x1, self.yt, self.yb, self.arch = x0, x1, y_top, y_bot, arch

    def path(self, grow=0.0):
        x0, x1, yt, yb, ar = self.x0 - grow, self.x1 + grow, self.yt, self.yb, self.arch + grow
        cx = (x0 + x1) / 2
        p = skia.Path()
        p.moveTo(x0, yb)
        p.lineTo(x0, yt)
        p.quadTo(x0, yt - ar * 0.75, cx, yt - ar)              # a pointed (two-centred) arch
        p.quadTo(x1, yt - ar * 0.75, x1, yt)
        p.lineTo(x1, yb)
        p.close()
        return p

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 400, self.yt - self.arch - 400, self.x1 + 400, self.yb + 200)

    def draw(self, c, res, t):
        a = self.fade(t)
        outer = self.path(70.0)
        c.drawPath(outer, paint((236, 196, 150), 0.9 * a, stroke=40))             # the arris, catching the sun
        p = self.path()
        c.save()
        c.clipPath(p, skia.ClipOp.kIntersect, True)
        b = p.computeTightBounds()
        c.drawRect(b, mult_paint(0.85 * a)) if False else None
        mp = paint((118, 96, 92), a)
        mp.setBlendMode(skia.BlendMode.kMultiply)
        c.drawRect(b, mp)
        # the recess's edges: shadow cast in from the top-left lip
        c.drawRect(skia.Rect.MakeLTRB(b.left(), b.top(), b.right(), b.top() + 900),
                   lin(0, b.top(), 0, b.top() + 900, [(30, 18, 12, int(150 * a)), (30, 18, 12, 0)]))
        c.drawRect(skia.Rect.MakeLTRB(b.left(), b.top(), b.left() + 260, b.bottom()),
                   lin(b.left(), 0, b.left() + 260, 0, [(30, 18, 12, int(160 * a)), (30, 18, 12, 0)]))
        c.drawRect(skia.Rect.MakeLTRB(b.right() - 40, b.top(), b.right(), b.bottom()), paint((255, 220, 170), 0.25 * a))
        c.restore()


# ------------------------------------------------------------------ the true-scale stair
class Stair(It):
    """20 sandstone steps standing on the floor, one per year; step k's top at h0 x factor_k (true scale). Before
    its rise time a step stands at h0 (the flat SIP); it rises (ease) over dur to its own height."""
    z = 20

    def __init__(self, x0, floor_y, tw, h0, factors, rises, course=None, glow=None):
        super().__init__(-5.0, None, None, True)
        self.glow = glow                             # (t0, t1): the treads catch the light one by one
        self.x0, self.fy, self.tw, self.h0 = x0, floor_y, tw, h0
        self.f = list(factors)
        self.rises = list(rises)                     # [(t, dur)] per step
        self.course = course or h0 / 3.0

    def n(self):
        return len(self.f)

    def x(self, k):
        return self.x0 + k * self.tw

    def h(self, k, t):
        t0, d = self.rises[k]
        return self.h0 * (1 + (self.f[k] - 1) * ease_in_out(ramp(t, t0, d)))

    def top(self, k, t=1e9):
        return self.fy - self.h(k, t)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.fy - self.h0 * max(self.f) - 500,
                                  self.x0 + self.n() * self.tw + 400, self.fy + 200)

    def cues(self):
        return []                                    # make_score.py: a grind for steps 2 and 3, a pluck per step

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        n, tw, fy = self.n(), self.tw, self.fy
        tops = [self.top(k, t) for k in range(n)]
        path = skia.Path()
        path.moveTo(self.x0, fy)
        for k in range(n):
            path.lineTo(self.x(k), tops[k])
            path.lineTo(self.x(k + 1), tops[k])
        path.lineTo(self.x(n), fy)
        path.close()
        sp = paint(SHADOW, 0.6 * a, blur=36)
        c.save()
        c.translate(110, 46)
        c.drawPath(path, sp)                                 # cast on the wall, down-right
        c.restore()
        c.drawPath(path, paint(CREAM, a))
        c.save()
        c.clipPath(path, skia.ClipOp.kIntersect, True)
        b = path.computeTightBounds()
        tile_rect(c, tex(res, "grain", 512), b, BOARD.GRAIN_TILE, mult_paint(a), ox=113.0,
                  pad=2.5 / max(1e-6, res.screen_scale))
        jp = paint((126, 90, 60), 0.75 * a, stroke=7)
        y = fy - self.course
        while y > b.top():                                   # the courses, fixed to the floor: blocks stack as it rises
            c.drawLine(b.left(), y, b.right(), y, jp)
            y -= self.course
        for k in range(1, n):                                # the steps' own joints
            c.drawLine(self.x(k), fy, self.x(k), min(tops[k - 1], tops[k]) + 4, jp)
        # stagger: a head joint mid-step on every other course
        y = fy - self.course
        row = 0
        while y > b.top():
            for k in range(n):
                if (k + row) % 2 == 0 and tops[k] < y - self.course * 0.5:
                    xm = self.x(k) + tw / 2
                    c.drawLine(xm, y, xm, max(y - self.course, tops[k]), jp)
            y -= self.course
            row += 1
        c.restore()
        # treads: a projecting nosing with a sunlit top; risers: a lit left arris
        for k in range(n):
            x0, x1, ty = self.x(k) - 8, self.x(k + 1) + 8, tops[k]
            c.drawRect(skia.Rect.MakeLTRB(x0, ty - 6, x1, ty + 26), paint((246, 232, 204), a))
            c.drawRect(skia.Rect.MakeLTRB(x0, ty - 8, x1, ty + 4), paint((255, 240, 206), a))
            if self.glow:
                tg = self.glow[0] + (self.glow[1] - self.glow[0]) * k / max(1, n - 1)
                g = ramp(t, tg, 0.08) * (1 - 0.6 * ramp(t, tg + 0.1, 0.6))
                if g > 0.01:
                    c.drawRect(skia.Rect.MakeLTRB(x0, ty - 10, x1, ty + 28), paint((255, 206, 96), 0.9 * g * a))
            c.drawRect(skia.Rect.MakeLTRB(x0, ty + 26, x1, ty + 40), paint((110, 76, 50), 0.45 * a))
            if k + 1 < n and tops[k + 1] < ty - 10:
                c.drawRect(skia.Rect.MakeLTRB(self.x(k + 1), tops[k + 1] + 26, self.x(k + 1) + 10, ty - 6),
                           paint((255, 232, 196), 0.55 * a))


# ------------------------------------------------------------------ the true-scale pillars
class Pillar(It):
    """A pillar of sandstone blocks laid in running bond, 1 block = one unit (Rs 1 lakh), `per` units a course.
    Plain blocks for the money put in (units 0 .. n_in), gilded blocks for the growth (n_in .. n_tot). Blocks are
    laid one by one: plain from t_a over d_a, gilded from t_b over d_b; the newest drops into place."""
    z = 20

    def __init__(self, cx, floor_y, per, bw, bh, n_in, n_tot, t_a, d_a, t_b, d_b):
        super().__init__(-5.0, None, None, True)
        self.cx, self.fy, self.per, self.bw, self.bh = cx, floor_y, per, bw, bh
        self.n_in, self.n_tot = float(n_in), float(n_tot)
        self.t_a, self.d_a, self.t_b, self.d_b = t_a, d_a, t_b, d_b
        self.w = per * bw
        self.blocks = []                              # (u0, u1, x0, x1, y0, y1) in laying order
        u = 0.0
        c_ = 0
        while u < self.n_tot - 1e-9:
            y1 = floor_y - c_ * bh
            y0 = y1 - bh
            edges = [0.0] + ([0.5] if c_ % 2 else []) + [e + (0.5 if c_ % 2 else 0.0) for e in range(1, per)] + \
                    [float(per)]
            edges = sorted(set(e for e in edges if 0 <= e <= per))
            for e0, e1 in zip(edges[:-1], edges[1:]):
                if u >= self.n_tot - 1e-9:
                    break
                self.blocks.append((u, u + (e1 - e0), cx - self.w / 2 + e0 * bw, cx - self.w / 2 + e1 * bw, y0, y1))
                u += e1 - e0
            c_ += 1

    def units(self, t):
        u = self.n_in * ease_in_out(ramp(t, self.t_a, self.d_a)) if self.d_a > 0 else (self.n_in if t >= self.t_a else 0)
        return u + (self.n_tot - self.n_in) * ramp(t, self.t_b, self.d_b)

    def top_y(self, u=None):
        u = self.n_tot if u is None else u
        return self.fy - math.ceil(u / self.per - 1e-9) * self.bh

    def y_of(self, u):
        """The world y of the top of the course that holds unit u (for labels)."""
        return self.fy - (u / self.per) * self.bh

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.cx - self.w / 2 - 400, self.top_y() - 900, self.cx + self.w / 2 + 500,
                                  self.fy + 200)

    def cues(self):
        return []

    def draw(self, c, res, t):
        a = self.fade(t)
        u = self.units(t)
        if a <= 0.01 or u <= 0.0:
            return
        done = u >= self.n_tot - 1e-6
        plain, gold = skia.Path(), skia.Path()
        joints = []
        front = None
        for (u0, u1, x0, x1, y0, y1) in self.blocks:
            if u0 >= u - 1e-9:
                break
            cut = min(1.0, (self.n_tot - u0) / (u1 - u0))
            if u < u1 - 1e-9 and not done:
                front = (u0, u1, x0, x1, y0, y1, (u - u0) / (u1 - u0))
                break
            xr = x0 + (x1 - x0) * cut
            r = skia.Rect.MakeLTRB(x0, y0, xr, y1)
            if u1 <= self.n_in + 1e-9:
                plain.addRect(r)
            elif u0 >= self.n_in - 1e-9:
                gold.addRect(r)
            else:                                             # the block that straddles: part plain, part gold
                xs = x0 + (x1 - x0) * (self.n_in - u0) / (u1 - u0)
                plain.addRect(skia.Rect.MakeLTRB(x0, y0, xs, y1))
                gold.addRect(skia.Rect.MakeLTRB(xs, y0, xr, y1))
            joints.append(r)
        # cast shadow of the stack (down-right, on the niche's back wall)
        tb = plain.computeTightBounds()
        tb.join(gold.computeTightBounds())
        if not tb.isEmpty():
            c.drawRect(tb.makeOffset(80, 50), paint(SHADOW, 0.45 * a, blur=50))
        if not plain.isEmpty():
            c.drawPath(plain, paint(CREAM, a))
            c.save()
            c.clipPath(plain, skia.ClipOp.kIntersect, True)
            tile_rect(c, tex(res, "grain", 512), plain.computeTightBounds(), BOARD.GRAIN_TILE, mult_paint(a), ox=57.0,
                      pad=2.5 / max(1e-6, res.screen_scale))
            c.restore()
        if not gold.isEmpty():
            c.drawPath(gold, paint(GOLD2, a))
            c.save()
            c.clipPath(gold, skia.ClipOp.kIntersect, True)
            gb = gold.computeTightBounds()
            tp = skia.Paint()
            tp.setAlphaf(a)
            tile_rect(c, tex(res, "gilt", 256), gb, BOARD.GILT_TILE, tp, pad=2.5 / max(1e-6, res.screen_scale))
            c.drawRect(gb, lin(gb.left(), gb.top(), gb.right(), gb.bottom(),
                               [(255, 250, 220, int(70 * a)), (255, 250, 220, 0), (120, 70, 20, int(50 * a))],
                               [0.0, 0.45, 1.0]))
            c.restore()
        for i_, r in enumerate(joints):                      # each gilded block its own leaf: a touch lighter or darker
            if r.top() < self.fy and gold.contains(r.centerX(), r.centerY()):
                v_ = jit(int(self.cx), i_)
                c.drawRect(r, paint((255, 248, 220) if v_ > 0 else (90, 50, 10), 0.10 * abs(v_) * a))
        for r in joints:                                     # each block: a lit top/left arris, a dark joint
            c.drawLine(r.left(), r.top() + 5, r.right(), r.top() + 5, paint((255, 238, 200), 0.42 * a, stroke=6))
            c.drawRect(r, paint((96, 64, 40), 0.85 * a, stroke=7))
        if front is not None:                                # the newest block drops into place
            u0, u1, x0, x1, y0, y1, p = front
            gold_ = u0 >= self.n_in - 1e-9
            e = ease_out_cubic(p)
            dy = -(1 - e) * self.bh * 1.4
            r = skia.Rect.MakeLTRB(x0, y0 + dy, x1, y1 + dy)
            c.drawRect(r, paint(GOLD2 if gold_ else CREAM, a * e))
            c.drawRect(r, paint((96, 64, 40), 0.85 * a * e, stroke=7))


class Ghost(It):
    """A dashed red-ochre outline drawn on side by side, with a faint wash inside: what is not there."""
    z = 25

    def __init__(self, x0, y0, x1, y1, t_in, dur=0.7, rgb=OCHRE, t_out=None):
        super().__init__(t_in, t_out, None, True)
        self.b, self.dur, self.rgb = (x0, y0, x1, y1), dur, rgb

    def bounds(self, res):
        x0, y0, x1, y1 = self.b
        return skia.Rect.MakeLTRB(x0 - 200, y0 - 200, x1 + 200, y1 + 200)

    def cues(self):
        return [("marker", self.t_in, 0.12, {})]

    def draw(self, c, res, t):
        a = self.fade(t)
        u = ramp(t, self.t_in, self.dur)
        if u <= 0 or a <= 0.01:
            return
        x0, y0, x1, y1 = self.b
        c.drawRect(skia.Rect.MakeLTRB(x0, y0 + (y1 - y0) * (1 - u), x1, y1), paint(self.rgb, 0.10 * a))
        p = paint(self.rgb, 0.95 * a, stroke=20)
        p.setPathEffect(skia.DashPathEffect.Make([90.0, 60.0], 0.0))
        h = (y1 - y0) * ease_out_cubic(u)
        c.drawLine(x0, y1, x0, y1 - h, p)
        c.drawLine(x1, y1, x1, y1 - h, p)
        if u > 0.75:
            k = ramp(u, 0.75, 0.25)
            c.drawLine(x0, y0, x0 + (x1 - x0) * k, y0, p)


class Leader(It):
    """A thin painted leader line drawn on from a label to its step, with a dot at the end."""
    z = 30

    def __init__(self, x0, y0, x1, y1, t_in, dur=0.25, rgb=GERU, width=10.0, t_off=None):
        super().__init__(t_in, None, None, False)
        self.p0, self.p1, self.dur, self.rgb, self.wd, self.t_off = (x0, y0), (x1, y1), dur, rgb, width, t_off

    def bounds(self, res):
        (x0, y0), (x1, y1) = self.p0, self.p1
        return skia.Rect.MakeLTRB(min(x0, x1) - 100, min(y0, y1) - 100, max(x0, x1) + 100, max(y0, y1) + 100)

    def draw(self, c, res, t):
        a = self.fade(t)
        if self.t_off is not None:
            a *= 1 - ramp(t, self.t_off, 0.25)
        u = ease_out_cubic(ramp(t, self.t_in, self.dur))
        if u <= 0 or a <= 0.01:
            return
        (x0, y0), (x1, y1) = self.p0, self.p1
        xe, ye = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
        c.drawLine(x0, y0, xe, ye, paint(self.rgb, 0.85 * a, stroke=self.wd))
        if u > 0.95:
            c.drawCircle(x1, y1, self.wd * 2.2, paint(self.rgb, 0.9 * a))


class Mark(It):
    """A red-ochre brush mark drawn on in dur: 'underline', 'arrow' (down), 'ellipse'."""
    z = 75

    def __init__(self, kind, x, y, w, h, t_in, dur=0.4, width=26.0, rgb=OCHRE, seed=1, sfx=True, t_out=None):
        super().__init__(t_in, t_out, None, sfx)
        self.kind, self.x, self.y, self.w, self.h, self.dur, self.width, self.rgb = kind, x, y, w, h, dur, width, rgb
        rng = np.random.default_rng(seed)
        n = 48
        ts = np.linspace(0, 1, n)
        if kind == "ellipse":
            a0 = rng.uniform(-2.4, -2.0)
            ang = a0 + ts * (2 * math.pi + 0.55)
            rr_ = 1 + 0.04 * np.sin(ts * 9 + rng.uniform(0, 6)) + 0.05 * ts
            self.pts = [(x + w / 2 * rr_[k] * math.cos(ang[k]), y + h / 2 * rr_[k] * math.sin(ang[k])) for k in range(n)]
        elif kind == "arrow":
            self.pts = [(x + 6 * math.sin(f_ * 5.0), y - h / 2 + h * f_) for f_ in ts]
        else:
            self.pts = [(x - w / 2 + w * f_, y + 8 * math.sin(f_ * 6.3 + 0.4)) for f_ in ts]

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - abs(self.w) - 300, self.y - abs(self.h) - 300, self.x + abs(self.w) + 300,
                                  self.y + abs(self.h) + 300)

    def cues(self):
        return [("marker", self.t_in, 0.12, {})]

    def draw(self, c, res, t):
        a = self.fade(t)
        u = ramp(t, self.t_in, self.dur)
        if u <= 0 or a <= 0.01:
            return
        pts = self.pts
        n = len(pts) - 1
        m = u * n
        path = skia.Path()
        path.moveTo(*pts[0])
        for k in range(1, int(m) + 1):
            path.lineTo(*pts[k])
        if int(m) < n:
            f_ = m - int(m)
            p0, p1 = pts[int(m)], pts[int(m) + 1]
            path.lineTo(p0[0] + (p1[0] - p0[0]) * f_, p0[1] + (p1[1] - p0[1]) * f_)
        p = paint(self.rgb, 0.92 * a, stroke=self.width)
        c.drawPath(path, p)
        if self.kind == "arrow" and u >= 1.0:
            ex, ey = pts[-1]
            hd = skia.Path()
            hd.moveTo(ex - self.width * 3.2, ey - self.width * 3.4)
            hd.lineTo(ex, ey + self.width * 0.6)
            hd.lineTo(ex + self.width * 3.2, ey - self.width * 3.4)
            c.drawPath(hd, p)


class StepIcon(It):
    """A small gilded stair glyph (4 steps, each 10% taller than the last ... drawn steeper to read)."""
    z = 72

    def __init__(self, x, y, w, h, t_in):
        super().__init__(t_in, None, None, False)
        self.x, self.y, self.w, self.h = x, y, w, h

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 100, self.y - self.h - 100, self.x + self.w + 100, self.y + 100)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0.01:
            return
        n = 5
        p = skia.Path()
        p.moveTo(self.x, self.y)
        for k in range(n):
            hk = self.h * (0.25 + 0.75 * (k + 1) / n)
            p.lineTo(self.x + self.w * k / n, self.y - hk)
            p.lineTo(self.x + self.w * (k + 1) / n, self.y - hk)
        p.lineTo(self.x + self.w, self.y)
        p.close()
        c.save()
        c.translate(-8, -9)
        c.drawPath(p, paint((0, 0, 0), 0.8 * a))
        c.restore()
        c.drawPath(p, gold_paint(self.y, self.h, a))


class Ripple(It):
    """Sunlight thrown up off the water onto the lowest stones: soft bright flecks that drift and breathe."""
    z = 26

    def __init__(self, x0, x1, y_floor, height=1100.0, n=34, seed=3, strength=1.0):
        super().__init__(-5.0, None, None, False)
        self.x0, self.x1, self.fy, self.hh, self.k = x0, x1, y_floor, height, strength
        rng = np.random.default_rng(seed)
        self.b = [(rng.uniform(x0, x1), rng.uniform(0.05, 1.0), rng.uniform(90, 200), rng.uniform(0, 6.3),
                   rng.uniform(0, 6.3), rng.uniform(0, 6.3), rng.uniform(0.6, 1.3)) for _ in range(n)]

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 400, self.fy - self.hh - 300, self.x1 + 400, self.fy + 100)

    def draw(self, c, res, t):
        a = self.fade(t) * self.k
        if a <= 0.01:
            return
        for (bx, fy_, sz, p1, p2, p3, sp) in self.b:
            x = bx + 70 * math.sin(0.7 * sp * t + p1)
            y = self.fy - fy_ * self.hh + 30 * math.sin(0.9 * sp * t + p2)
            g = (0.5 + 0.5 * math.sin(1.4 * sp * t + p3)) ** 2 * (1 - 0.75 * fy_)
            if g < 0.02:
                continue
            c.save()
            c.translate(x, y)
            c.scale(2.4, 0.42)
            p = rad(0, 0, sz, [(255, 244, 210, int(80 * g * a)), (255, 244, 210, 0)])
            p.setBlendMode(skia.BlendMode.kPlus)
            c.drawCircle(0, 0, sz, p)
            c.restore()


# ------------------------------------------------------------------ the frame's own bands
class Band(Item):
    """Bottom: from y down, the plain wall in deep shade (opaque: nothing behind the captions).
    Top: a faint shade (the player's icons)."""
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
            mp = paint((112, 104, 124), 1.0)
            mp.setBlendMode(skia.BlendMode.kMultiply)
            c.drawRect(r, mp)
            c.drawRect(r, lin(0, y0, 0, Hh, [(0, 0, 0, 70), (0, 0, 0, 120), (0, 0, 0, 160)], [0.0, 0.4, 1.0]))
        else:
            c.drawRect(r, lin(0, 0, 0, y0, [(0, 0, 0, 70), (0, 0, 0, 18)]))
        mk = lin(0, y0, 0, y1, [(0, 0, 0, 0), (0, 0, 0, 255)])
        mk.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(skia.Rect.MakeLTRB(0, min(y0, y1), W, max(y0, y1)), mk)
        c.restore()
        c.restore()


class Disclaimer(Item):
    """The fixed lines just under the scene, all film long, in light type on the shaded wall."""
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
            dtext(c, res, s, x, y, fs, "labs", paint((240, 232, 216), 0.95), 0.02, "center")
        c.restore()


# ------------------------------------------------------------------ the film
def build_film(doc):
    global DUR
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    DUR = dur
    BOARD.make()
    look = dict(board="charcoal.png", bg=BG, grade=(1.02, 1.0, 0.97), grain=0.016, glow=0.14, vignette=0.28,
                curve=0.10, dim=DIM)
    film = Film(dur, fps=30, look=look)
    kit.use_look("charcoal")
    film.fade_in, film.fade_out = 0.0, 0.0                       # the last frame IS the first frame
    film.room_tone = []
    add = film.add
    film._frames = []

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.26, zmax=1.6, radius=None):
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
    t1_one, t1_ninety, t1_same = W(1, "One"), W(1, "ninety-nine"), W(1, "Same")
    t2_raises, t2_every = W(2, "raises"), W(2, "every")
    t3_twenty, t3_twelve, t3_assumed = W(3, "Twenty"), W(3, "twelve"), W(3, "assumed")
    t4_flat, t4_ten, t4_month, t4_twenty = W(4, "Flat"), W(4, "ten"), W(4, "month"), W(4, "twenty-four")
    t5_grows, t5_ninety = W(5, "grows"), W(5, "ninety-eight")
    t6_step, t6_eleven, t6_twelve = W(6, "Step"), W(6, "eleven"), W(6, "twelve")
    t7_twenty, t7_sixty = W(7, "twenty"), W(7, "sixty-one")
    t8_put, t8_sixty = W(8, "put"), W(8, "sixty-eight")
    t9_grows, t9_one = W(9, "grows"), W(9, "one")
    t10_flat, t10_seventeen = W(10, "flat"), W(10, "seventeen")
    t11_tie, t11_salary, t11_pay, t11_raise = W(11, "tie"), W(11, "salary"), W(11, "pay"), W(11, "raise")
    t12_returns = W(12, "returns")

    board = Wall()
    film.items[film.items.index(film.board)] = board
    film.board = board
    owners = {}

    def own_since(key, mark):
        done = {id(i) for v in owners.values() for i in v}
        for it in film.items[mark:]:
            if isinstance(it, It) and id(it) not in done:
                owners.setdefault(key, []).append(it)

    pools = []
    add(Floor(X1 - 2800, X2 + 2800, 0.0))

    # ============================================================ A HOOK (frame 0; lines 1-2; the loop)
    mark = len(film.items)
    A_TOP, A_BOT = -12350.0, -8250.0
    add(Plaque(X1 - HW, A_TOP, X1 + HW, A_BOT))
    t_resetA = L(5)                                          # A is away (hidden): its line-2 words quietly reset
    add(Type(X1, A_TOP, [
        dict(text=F.A_HEAD, dy=360, size=215, kind="ivory", max_w=2950, track=0.02),
        dict(text=F.A_BIG1, dy=1110, size=600, kind="gold", max_w=3000),
        dict(text=F.A_TAG1, dy=1470, size=250, kind="ochre", t=t2_raises, t_back=t_resetA, track=0.03),
        dict(text=F.A_OR, dy=1830, size=220, kind="imute", track=0.1),
        dict(text=F.A_BIG2, dy=2520, size=600, kind="ivory", font="fig", max_w=3000),
        dict(text=F.A_TAG2, dy=2880, size=240, kind="imute", t=t2_every, t_back=t_resetA, track=0.03),
        dict(text=F.A_Q, dy=3530, size=420, kind="ochre", max_w=2950, track=0.02),
        dict(text=F.A_SRC, dy=3870, size=150, kind="imute", max_w=2900, track=0.04),
    ]))
    bA = (X1 - HW - 100, A_TOP - 100, X1 + HW + 100, A_BOT + 100)
    pools.append((X1, A_TOP + 1800, 2700, 3200, (255, 246, 228)))
    own_since("A", mark)

    # ============================================================ B THE MATHS
    mark = len(film.items)
    B_TOP, B_BOT = -7150.0, -4500.0
    add(Plaque(X1 - HW, B_TOP, X1 + HW, B_BOT))
    xl, xr = X1 - 820, X1 + 820
    add(Type(X1, B_TOP, [
        dict(text=F.B_HEAD, dy=340, size=210, kind="imute", track=0.12),
        dict(text=str(F.YEARS), dx=xl - X1, dy=1330, size=860, kind="gold", t=t3_twenty, ph=True),
        dict(text="YEARS", dx=xl - X1, dy=1640, size=250, kind="ivory", track=0.06, t=t3_twenty + 0.1),
        dict(text=f"{F.RATE_YR_PCT}%", dx=xr - X1, dy=1330, size=860, kind="gold", t=t3_twelve, ph=True,
             max_w=1450),
        dict(text="YEARLY RETURN", dx=xr - X1, dy=1640, size=250, kind="ivory", track=0.04, max_w=1450,
             t=t3_twelve + 0.1),
        dict(text=F.B_ASSUMED, dx=xr - X1, dy=1960, size=230, kind="ochre", track=0.12, t=t3_assumed),
        dict(text=F.B_NOTE1, dy=2280, size=165, kind="imute", max_w=3000, track=0.03),
        dict(text=F.B_NOTE2, dy=2490, size=165, kind="imute", max_w=3000, track=0.03),
    ]))
    bB = (X1 - HW - 100, B_TOP - 100, X1 + HW + 100, B_BOT + 100)
    pools.append((X1, B_TOP + 1300, 2500, 2100, (255, 240, 220)))
    own_since("B", mark)

    # ============================================================ S THE STAIR (true scale)
    mark = len(film.items)
    TW = 2 * HW / F.YEARS                                    # 170 per year
    H0 = 320.0                                               # Rs 10,000
    factors = [float(s / F.SIP0) for s in F.SIP_BY_YEAR]
    t_sweep0, t_sweep1 = t6_twelve + 0.35, t7_sixty - 0.15  # years 4 .. 20 climb in turn
    rises = [(-5.0, 0.0), (t6_eleven - 0.12, 0.35), (t6_twelve - 0.12, 0.35)]
    for k in range(3, F.YEARS):
        u = (k - 3) / (F.YEARS - 4)
        rises.append((t_sweep0 + (t_sweep1 - t_sweep0) * u ** 0.9, 0.42))
    add(Niche(X1 - 2250, X1 + 2250, -2600.0, 0.0, arch=700.0))
    st = add(Stair(X1 - HW, 0.0, TW, H0, factors, rises, glow=(t4_month - 0.45, t4_twenty - 0.1)))
    add(Ripple(X1 - 2200, X1 + 2200, 0.0, seed=3))
    S_HEAD_TOP, S_HEAD_BOT = -4200.0, -3550.0
    add(Plaque(X1 - HW, S_HEAD_TOP, X1 + HW, S_HEAD_BOT, frame=80))
    add(Type(X1, S_HEAD_TOP, [
        dict(text=F.S_HEAD, dy=330, size=250, kind="ivory", max_w=3000, track=0.03),
        dict(text=F.S_KEY, dy=545, size=160, kind="imute", max_w=3000, track=0.04),
    ]))
    # floor face: years
    add(Type(X1, 0.0, [
        dict(text=F.S_Y[0], dx=st.x(0) + TW / 2 - X1, dy=250, size=190, kind="carve"),
        dict(text=F.S_Y[9], dx=st.x(9) + TW / 2 - X1, dy=250, size=190, kind="carve"),
        dict(text=F.S_Y[-1], dx=st.x(20) - 30 - X1, dy=250, size=190, kind="carve", align="right"),
    ]))
    # the flat level: carved in the stair's base course (stays), a red-ochre line along it
    add(Type(X1 - HW + 60, -92.0, [dict(text=F.S_FLAT_BASE, dy=0, size=175, kind="carve", align="left",
                                        track=0.03)]))
    add(Leader(X1 - HW, -H0 + 34, X1 + HW, -H0 + 34, t4_flat - 0.2, 0.5, rgb=GERU, width=10.0))
    # line 4: the money put in, painted in lime on the niche's back wall (gone before the steps rise)
    add(Type(X1, -1500, [
        dict(text=F.S_FLAT_IN, dy=0, size=250, kind="lime", t=t4_ten, t_off=L(6) - 0.15, max_w=3300),
        dict(text=F.S_FLAT_IN2, dy=470, size=360, kind="lime", t=t4_twenty, ph=True, t_off=L(6) - 0.15,
             max_w=3300),
    ]))
    # line 6: step-up; years 2 and 3 (labels stacked up the left, leader lines down to the steps)
    add(Type(X1 - HW + 50, -1910, [
        dict(text=F.S_STEPUP.split(" ")[0], dy=0, size=230, kind="lime", align="left", t=t6_step, track=0.03),
        dict(text=F.S_STEPUP.split(" ", 1)[1], dy=270, size=230, kind="lime", align="left", t=t6_step + 0.1,
             max_w=1700, track=0.02),
    ]))
    lab_y = {1: -880.0, 2: -1220.0}
    for k, tk in ((1, t6_eleven), (2, t6_twelve)):
        lx = st.x(k) + TW / 2
        add(Type(lx - 20, lab_y[k], [dict(text=f"{F.S_Y[k]}: {F.S_AMT[k]}", dy=0, size=210, kind="lime",
                                         align="left", t=tk + 0.02, track=0.02, max_w=1400)]))
        add(Leader(lx, lab_y[k] + 50, lx, st.top(k) - 50, tk + 0.05, 0.25, rgb=(246, 242, 230)))
    # line 7: the top step, year 20, on a granite tablet
    TT_X0, TT_X1, TT_Y0, TT_Y1 = X1 + 150, X1 + HW - 50, -2950.0, -2300.0
    t_tt = L(7) - 0.3
    add(Plaque(TT_X0, TT_Y0, TT_X1, TT_Y1, t_in=t_tt, frame=60, fillet=False))
    add(Type((TT_X0 + TT_X1) / 2, TT_Y0, [
        dict(text=F.S_AMT[-1], dy=430, size=390, kind="gold", t=t7_sixty, ph=True, max_w=1350),
        dict(text=F.S_TOP_SUB, dy=580, size=140, kind="ivory", max_w=1350, track=0.04),
    ], t_in=t_tt))
    add(Leader(st.x(19) + TW / 2, TT_Y1 + 90, st.x(19) + TW / 2, st.top(19) - 60, t7_sixty + 0.05, 0.2,
               rgb=(246, 242, 230)))
    bS4 = (X1 - HW - 120, S_HEAD_TOP - 100, X1 + HW + 120, 420)
    bS6 = (X1 - HW - 120, -2150.0, X1 + 170, 420)
    bS7 = bS4
    pools.append((X1, -1500, 2600, 2600, (250, 236, 216)))
    own_since("S", mark)

    # ============================================================ P THE PILLARS (true scale)
    mark = len(film.items)
    add(Niche(X2 - 2150, X2 + 2150, -5000.0, 0.0, arch=1000.0))
    PER, BW, BH = F.PER_COURSE, 260.0, 130.0               # 1 block = Rs 1 lakh, 6 a course
    XP1, XP2 = X2 - 950, X2 + 950
    t_a1 = L(5) - 0.15
    pF = add(Pillar(XP1, 0.0, PER, BW, BH, float(F.BLK_FLAT_IN), float(F.BLK_FLAT), t_a1, 0.35,
                    t5_grows - 0.05, max(0.5, t5_ninety - 0.1 - t5_grows)))
    pS = add(Pillar(XP2, 0.0, PER, BW, BH, float(F.BLK_STEP_IN), float(F.BLK_STEP), t8_put - 0.1,
                    max(0.5, t8_sixty - 0.1 - t8_put), t9_grows - 0.05, max(0.6, t9_one - 0.1 - t9_grows)))
    PWID = PER * BW
    add(Ripple(X2 - 2100, X2 + 2100, 0.0, seed=5))
    # floor face: names and the key
    add(Type(X2, 0.0, [
        dict(text=F.P_FLAT, dx=XP1 - X2, dy=250, size=230, kind="carve", track=0.03),
        dict(text=F.P_STEP, dx=XP2 - X2, dy=250, size=230, kind="carve", track=0.03, t=L(8) - 0.3),
        dict(text=F.P_KEY, dx=XP1 - X2, dy=470, size=165, kind="carve", track=0.05),
    ]))
    # PUT IN labels on the plain blocks
    yF_in = pF.y_of(float(F.BLK_FLAT_IN))
    add(Type(XP1, yF_in, [
        dict(text=F.P_IN, dy=210, size=150, kind="geru", track=0.1, t=t_a1 + 0.35),
        dict(text=F.P_FLAT_IN, dy=440, size=230, kind="geru", t=t_a1 + 0.4, max_w=PWID - 160),
    ]))
    yS_in = pS.y_of(float(F.BLK_STEP_IN))
    add(Type(XP2, yS_in, [
        dict(text=F.P_IN, dy=560, size=200, kind="geru", track=0.1, t=t8_put + 0.2),
        dict(text=F.P_STEP_IN, dy=900, size=310, kind="geru", t=t8_sixty, ph=True, max_w=PWID - 160),
    ]))
    # result tablets on the gilded part (they come in as the blocks pass them)

    def tablet(cx, y_lo, y_hi, big, unit, t_land, t_show):
        ym = (y_lo + y_hi) / 2
        x0, x1, y0, y1 = cx - 640, cx + 640, ym - 400, ym + 400
        pl = add(Plaque(x0, y0, x1, y1, t_in=t_show, frame=50, fillet=False))
        pl.z = 24                                            # in front of the pillar
        ty = add(Type(cx, y0, [
            dict(text=big, dy=470, size=470, kind="gold", t=t_land, ph=True, max_w=1160),
            dict(text=unit, dy=700, size=210, kind="gold", t=t_land, max_w=1160, track=0.08),
        ], t_in=t_show))
        return pl, ty, (x0, y0, x1, y1)

    fv_f = F.P_FLAT_FV.split(" ")
    fv_s = F.P_STEP_FV.split(" ")
    yF_top = pF.top_y()
    _, _, tbF = tablet(XP1, yF_in, yF_top, fv_f[0], fv_f[1], t5_ninety, t5_grows + 0.45)
    yS_top = pS.top_y()
    _, _, tbS = tablet(XP2, yS_in, yS_top, fv_s[0], fv_s[1], t9_one, t9_grows + 0.75)
    # line 10: the ghost on the flat pillar, up to the step-up pillar's height
    gx0, gx1 = XP1 - PWID / 2, XP1 + PWID / 2
    add(Ghost(gx0, yS_top, gx1, yF_top - 20, t10_flat - 0.1, 0.8))
    gy = yS_top
    add(Type(XP1, gy, [
        dict(text=F.P_MATCH_SUB, dy=420, size=170, kind="ivory", max_w=PWID - 180, track=0.03, t=t10_flat + 0.3),
        dict(text=F.P_MATCH.split(" ")[0], dy=1060, size=560, kind="gold", font="lab", t=t10_seventeen,
             max_w=PWID - 200),
        dict(text="A YEAR", dy=1330, size=230, kind="ivory", track=0.08, t=t10_seventeen + 0.05),
        dict(text=f"NOT {F.RATE_YR_PCT}%", dy=1640, size=220, kind="ochre", track=0.06, t=t10_seventeen + 0.35),
    ]))
    bP5 = (XP1 - PWID / 2 - 280, yF_top - 180, X2 + 400, 620)
    bP8 = (X2 - 1900, yF_top - 300, X2 + 1900, 620)
    bP9 = (X2 - 1900, yS_top - 150, X2 + 1900, 620)
    bP10 = (X2 - 1900, yS_top - 150, X2 + 1900, 620)
    pools.append((X2, -2300, 2700, 3300, (246, 232, 214)))
    own_since("P", mark)

    # ============================================================ F THE LESSON
    mark = len(film.items)
    F_TOP, F_BOT = -12350.0, -8650.0
    add(Plaque(X2 - HW, F_TOP, X2 + HW, F_BOT))
    add(Type(X2, F_TOP, [
        dict(text="THE HABIT", dy=340, size=210, kind="imute", track=0.12),
        dict(text=F.F_RULE, dy=700, size=230, kind="ivory", max_w=3000, track=0.02, t=t11_tie),
        dict(text=F.F_T1, dy=1400, size=540, kind="gold", t=t11_salary, ph=True, max_w=2900),
        dict(text=F.F_T2, dx=-210, dy=2400, size=540, kind="gold", t=t11_raise, ph=True, max_w=2900),
        dict(text=F.F_NOTE, dy=2930, size=200, kind="ivory", max_w=3000, track=0.03, t=t12_returns - 0.1),
        dict(text=F.F_NOTE2, dy=3190, size=175, kind="imute", max_w=3000, track=0.05, t=t12_returns),
    ]))
    add(Mark("arrow", X2, F_TOP + 1720, 0, 420, t11_pay, dur=0.4, width=28))
    w_t2 = mw(F.F_T2, 540, "fig")
    add(StepIcon(X2 - 210 + w_t2 / 2 + 90, F_TOP + 2380, 360, 440, t11_raise + 0.1))
    bF = (X2 - HW - 100, F_TOP - 100, X2 + HW + 100, F_BOT + 100)
    pools.append((X2, F_TOP + 1700, 2700, 3000, (255, 246, 228)))
    own_since("F", mark)

    add(Sun(pools))

    # ============================================================ camera
    lightA = mid(bA)
    frame(0.0, *bA, rot=-0.10, light=lightA)
    frame(t1_same - 0.2, *sh(bA, 0.0, 25.0), rot=-0.06, k=1.012, light=lightA)
    frame(E(2) + 0.15, *sh(bA, 0.0, 60.0), rot=-0.02, k=1.03, light=lightA)
    frame(L(3) + 0.4, *bB, rot=0.06, light=mid(bB))
    frame(E(3) + 0.1, *sh(bB, 0.0, 25.0), rot=0.04, k=1.015, light=mid(bB))
    frame(L(4) + 0.4, *bS4, rot=-0.05, light=mid(bS4))
    frame(E(4) + 0.05, *sh(bS4, 0.0, 20.0), rot=-0.03, k=1.012, light=mid(bS4))
    frame(L(5) + 0.35, *bP5, rot=0.05, light=mid(bP5), zmax=1.2)
    frame(E(5) + 0.15, *sh(bP5, 0.0, 15.0), rot=0.03, k=1.01, light=mid(bP5), zmax=1.2)
    frame(L(6) + 0.45, *bS6, rot=-0.04, light=mid(bS6), zmax=1.45)
    frame(t6_twelve + 0.3, *sh(bS6, 0.0, 15.0), rot=-0.02, k=1.01, light=mid(bS6), zmax=1.45)
    frame(t7_twenty + 0.1, *bS7, rot=0.03, light=mid(bS7))
    frame(E(7) + 0.1, *sh(bS7, 0.0, 15.0), rot=0.02, k=1.01, light=mid(bS7))
    frame(L(8) + 0.45, *bP8, rot=-0.04, light=mid(bP8))
    frame(E(8) + 0.05, *sh(bP8, 0.0, 15.0), rot=-0.02, k=1.008, light=mid(bP8))
    frame(t9_one + 0.1, *bP9, rot=0.03, light=mid(bP9), strength=0.22)
    frame(E(9) + 0.2, *sh(bP9, 0.0, 10.0), rot=0.02, k=1.006, light=mid(bP9), strength=0.22)
    frame(t10_seventeen + 0.2, *sh(bP10, 0.0, 15.0), rot=-0.02, k=1.012, light=(XP1, (yS_top + yF_top) / 2 + 300),
          strength=0.24)
    frame(E(10) + 0.1, *sh(bP10, 0.0, 25.0), rot=-0.01, k=1.018, light=(XP1, (yS_top + yF_top) / 2 + 300),
          strength=0.24)
    frame(L(11) + 0.5, *bF, rot=0.04, light=mid(bF))
    frame(E(11) + 0.05, *sh(bF, 0.0, 15.0), rot=0.03, k=1.008, light=mid(bF))
    t_go = E(12) + 0.02
    frame(t_go, *sh(bF, 0.0, 35.0), rot=0.02, k=1.012, light=mid(bF))
    t_A = E(13) + 0.25
    frame(t_A, *bA, rot=-0.10, light=lightA)
    # away windows: a cluster is hidden until the camera comes, and fades once it has gone
    leave = dict(A=[(L(3) - 0.05, L(11) + 0.4)],
                 B=[(-10.0, L(3) - 0.3), (L(4) + 0.15, None)],
                 S=[(-10.0, L(4) - 0.3), (L(8) + 0.2, None)],
                 P=[(-10.0, L(5) - 0.3), (L(11) + 0.3, None)],
                 F=[(-10.0, L(11) - 0.25), (t_A - 0.6, None)])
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

    add(Band(0.652, False))
    add(Band(0.058, True, soft=0.016))
    add(Disclaimer([F.SOURCES_TXT, F.DISCLAIMER_TXT]))

    # ============================================================ sound
    film.cue("impact", t5_ninety + 0.02, 0.05)
    film.cue("impact", t9_one + 0.02, 0.06)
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
        if x["type"] not in ("whoosh", "boom", "riser", "stamp") and \
                any(-0.15 <= x["t"] - s0 <= 0.3 for s0 in starts if s0 > 0.5):
            g = min(g, 0.05)
        film.sfx.append(dict(x, gain=round(g, 3)))
    film._sound = dict(sections=(L(3), L(6), L(10), L(11)), t_A=t_A,
                       subs=(t5_ninety + 0.02, t9_one + 0.02),
                       hits=[t1_one, t3_twenty, t3_twelve, t4_twenty, t5_ninety, t6_eleven, t6_twelve, t7_sixty,
                             t8_sixty, t9_one, t10_seventeen, t11_pay, t11_raise],
                       stair=st, pillars=(pF, pS))
    film._hits = dict(t0=0.0, l1=E(1) - 0.05, l2=E(2) - 0.05, l3=E(3) - 0.05, l4=E(4) - 0.05, l5=E(5) - 0.05,
                      l6=E(6) - 0.05, l7=E(7) - 0.05, l8=E(8) - 0.05, l9=E(9) - 0.05, l10=E(10) - 0.05,
                      l11=E(11) - 0.05, l12=t_go, glide=(t_go + t_A) / 2, loop=t_A, end=dur - 0.03)
    film._timing_report = T.report()
    return film
