"""182: HOW DO SPORTSBOOKS MAKE MONEY? $10.16 OF EVERY $100.  Vertical Short (1080x1920) on this film's own world,
THE FIELD UNDER THE LIGHTS: an empty American-football field at night seen from straight above (a skycam): striped
grass under floodlights, white field paint for the markings and for every word of the story (grass showing through
the paint), an oxblood end zone at the top, a rubber running track round the field. The accent is BROADCAST YELLOW,
the "virtual" graphics a TV broadcast lays over a field: the house's band, its line and the tags; losses in pylon
orange. Props on the grass: two paper bet slips (no brand), clay chips, a plain coin. No photo, no logo. Type: Big
Shoulders Display (Black / ExtraBold), Barlow Condensed for notes, Graduate for the yard numbers. Every figure comes
from facts.py and lands whole on its spoken word (before it: a dashed layout outline; never a rolling number).

  TRUE SCALE  100 yards = every $100 bet (1 yard = $1) = the year's $166.94 billion: the house's band runs from the
              goal line 10.16 yards down the field (the 2024 hold, 9.18 yards, as a ghost line a yard higher).
  Layout (x right, y down, world px; 1 yard = 110 px; top goal line y = 0, bottom goal line y = 11000):
      A   HOOK      end zone: HOW DO SPORTSBOOKS MAKE MONEY?; the yellow band 0-10.16 yd; $10.16 KEPT PER $100 BET   1, 12
      B   FIELD     the whole field: $166.94 BILLION BET at midfield                                               2
      C   KEPT      the band flashes; $16.96 BILLION KEPT, A RECORD (under the band)                                3
      D   HOLD      close on the line: THE HOLD, 2025 10.16% / ghost line 2024 9.18%                                4
      E   PRICE     THE PRICE, -110, BET $110 / PROFIT $100 (yards 30-55)                                           5
      F   BETTORS   two slips, 22 chips to a pile, a coin, 21 chips to the winner, 1 chip up the field (55-85)    6-8
      I   TWIST     50% WINS / STILL A LOSS; a 10 x 10 grid of results, +$5,000 / -$5,500 = -$500 (80-110)        9, 10
      J   LESSON    a painted chart: 40 simulated bettors narrowing onto the house's edge (midfield)                11
Camera: A (frame 0) -> up to the whole field -> back to the top (C, D) -> down the field (E, F, I) -> up to midfield
(J) -> the flight up the field into A; the last 0.5 s holds it frame by frame (handheld wobble cancelled), so the
last frame is the first.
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
BG = (8, 10, 9)                    # beyond the stadium lights
PW = (242, 244, 236)               # white field paint
PM = (214, 222, 208)               # quiet paint (notes)
YEL = (255, 212, 0)                # broadcast yellow (the house)
ORG = (255, 124, 38)               # pylon orange (losses)
INK = (34, 34, 38)                 # thermal print on the slips
SHADOW = (6, 10, 6)
DIM = (3, 8, 5)                    # the spotlight's falloff: night over the grass
YD = BOARD.YD
HW = BOARD.HALF_W

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.085, 0.632
LEFT_F, RIGHT_F = 0.068, 0.865
DUR = 40.0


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


def soft_shadow(c, res, r, a, grow=0.10, dx=0.0, dy=0.0):
    p = skia.Paint(AntiAlias=True)
    p.setAlphaf(max(0.0, min(1.0, a)))
    p.setColorFilter(skia.ColorFilters.Blend(col(SHADOW), skia.BlendMode.kSrcIn))
    g = max(r.width(), r.height()) * grow
    c.drawImageRect(tex(res, "rshadow", 256), r.makeOffset(dx, dy).makeOutset(g * 0.6, g), SAMPLING, p)


def round_shadow(c, res, x, y, rx, ry, a):
    p = skia.Paint(AntiAlias=True)
    p.setAlphaf(max(0.0, min(1.0, a)))
    p.setColorFilter(skia.ColorFilters.Blend(col(SHADOW), skia.BlendMode.kSrcIn))
    c.drawImageRect(tex(res, "shadow", 128), skia.Rect.MakeLTRB(x - rx, y - ry, x + rx, y + ry), SAMPLING, p)


FLOOD = ((0.55, 0.72), (-0.62, 0.66), (0.66, -0.58), (-0.57, -0.64))   # the four floodlight towers' shadow directions


def flood_shadows(c, res, x, y, rx, ry, a, d=0.16):
    """A prop under four floodlights: four faint shadows, one per tower."""
    for k, (ux, uy) in enumerate(FLOOD):
        round_shadow(c, res, x + ux * rx * d * 2, y + uy * ry * d * 2, rx * 1.06, ry * 1.06, a * (0.34 if k else 0.5))


def paint_mask(c, res, r, ox=137.0, oy=59.0):
    """Inside a saveLayer: field-paint coverage (alpha) over what was drawn in rect r (kDstIn)."""
    mp = skia.Paint()
    mp.setBlendMode(skia.BlendMode.kDstIn)
    tile_rect(c, tex(res, "paint", 512), r, BOARD.PAINT_TILE, mp, ox=ox, oy=oy, pad=pad_px(res))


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


# ------------------------------------------------------------------ the stadium: grass, paint, track, light
TURF_RECT = skia.Rect.MakeLTRB(-BOARD.TRACK0, -(BOARD.EZ + 9 * YD), BOARD.TRACK0, 100 * YD + BOARD.EZ + 9 * YD)
MARKS = skia.Rect.MakeLTRB(*BOARD.MARKS_RECT)


def ground(c, res, v, marks=True):
    c.drawRect(v, paint(BG, 1.0))
    r = skia.Rect(v.left(), v.top(), v.right(), v.bottom())
    if not r.intersect(TURF_RECT):
        return
    c.save()
    c.clipRect(r)
    tile_rect(c, tex(res, "turf", 1024), r, BOARD.TURF_TILE, None, ox=-310.0, oy=-170.0, pad=pad_px(res))
    # mowing stripes: 5-yard bands, alternately lighter and darker, across the field and end zones
    for k in range(-2, 22):
        y0, y1 = k * 5 * YD, (k + 1) * 5 * YD
        if y1 < v.top() or y0 > v.bottom():
            continue
        p = paint((255, 255, 240) if k % 2 == 0 else (0, 12, 0), 0.055 if k % 2 == 0 else 0.07)
        c.drawRect(skia.Rect.MakeLTRB(-HW, y0, HW, y1), p)
    c.restore()
    if marks:
        c.drawImageRect(tex(res, "marks", 4600), MARKS, SAMPLING, paint((255, 255, 255), 0.96))


class Ground(Item):
    z = -100

    def __init__(self):
        super().__init__(-5.0, None, None, False)

    def draw(self, c, res, t):
        ground(c, res, res.view)


class Lights(Item):
    """The floodlights: everything multiplied down to the night, lifted back in big cool-white pools over the field.
    It sits over the grass, the paint and the props (z 50), under the broadcast graphics (z 60+), which glow."""
    z = 50

    def __init__(self, pools, base=(118, 128, 132)):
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
            p = rad(0, 0, ry * 1.3, [warm, mix(warm, self.base, 0.4), self.base + (0,)], [0.0, 0.62, 1.0])
            p.setBlendMode(skia.BlendMode.kLighten)
            c.drawRect(skia.Rect.MakeLTRB(-ry * 1.35, -ry * 1.35, ry * 1.35, ry * 1.35), p)
            c.restore()
        c.restore()


# ------------------------------------------------------------------ type: field paint, and the broadcast graphics
FONT = {"pw": "lab", "pm": "labs", "po": "lab", "py": "lab", "v": "lab", "vi": "lab", "ink": "lab"}
KIND = {"pw": PW, "pm": PM, "po": ORG, "py": YEL, "v": YEL, "vi": (250, 250, 246), "ink": INK}


def puff(c, cx, cy, w, h, g, a, seed):
    """A little paint mist round a figure that has just landed: g = 0..1 (time since it landed)."""
    for k in range(16):
        ang = 2 * math.pi * (k + 0.4 * jit(seed, k)) / 16
        rr = 0.5 + 0.06 * jit(seed + 5, k) + 0.18 * ease_out_cubic(g)
        x = cx + math.cos(ang) * w * rr
        y = cy + math.sin(ang) * h * rr
        s = h * (0.05 + 0.03 * (1 + jit(seed + 9, k)))
        c.drawOval(skia.Rect.MakeLTRB(x - s * 1.5, y - s, x + s * 1.5, y + s), paint(PW, 0.10 * a * (1 - g), blur=s * 0.6))


def draw_row(c, res, row, x, y, a, t):
    """One line of type. kind: pw (white paint), pm (quiet paint), po (orange paint), py (yellow paint), v / vi
    (broadcast graphics: crisp yellow / white with a soft shadow, no paint texture), ink (printed on a slip).
    t (lands): before it nothing (or ph: a dashed layout outline); never a rolling number. wipe: sprayed on from the
    left (figures: whole words at a time); no wipe: lands whole, a hair large, settling, with a puff of mist.
    t_off fades a row out; t_back brings the placeholder back (the loop)."""
    text, size = row["text"], row["size"]
    kind = row.get("kind", "pw")
    font = row.get("font", FONT[kind])
    track = row.get("track", 0.0)
    align = row.get("align", "center")
    if row.get("max_w"):
        size = min(size, fit(text, row["max_w"], font, track))
    tl = row.get("t")
    back = row.get("t_back")
    if back is not None and tl is not None and t >= back:
        tl = 1e9
    if row.get("t_off") is not None and t >= row["t_off"] + 0.3:
        return
    w = mw(text, size, font, track)
    x0 = x - w / 2 if align == "center" else x - w if align == "right" else x
    ch = cap(font) * size
    if tl is not None and t < tl:
        if row.get("ph") and (row.get("ph_t") is None or t >= row["ph_t"]):
            gp = paint(PM, 0.42 * a, stroke=max(10.0, size * 0.022))
            gp.setPathEffect(skia.DashPathEffect.Make([size * 0.09, size * 0.07], 0.0))
            c.drawRect(skia.Rect.MakeLTRB(x0 - size * 0.06, y - ch - size * 0.06, x0 + w + size * 0.06, y + size * 0.06),
                       gp)
        return
    u = 1.0 if tl is None else ease_out_cubic(ramp(t, tl, 0.12))
    if row.get("t_off") is not None:
        u *= 1 - ramp(t, row["t_off"], 0.25)
    aa = a * u * row.get("alpha", 1.0)
    if aa <= 0.01:
        return
    rgb = row.get("rgb") or KIND[kind]
    r = skia.Rect.MakeLTRB(x0 - size * 0.3, y - size * 1.1, x0 + w + size * 0.3, y + size * 0.4)
    c.save()
    wipe = row.get("wipe") and tl is not None and t < tl + row.get("wdur", 0.32)
    if wipe:
        k = ease_in_out(ramp(t, tl, row.get("wdur", 0.32)))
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
        k = 1.0 + 0.06 * (1 - ramp(t, tl, 0.2))
        cy_ = y - ch / 2
        cx_ = x0 + w / 2
        c.translate(cx_, cy_)
        c.scale(k, k)
        c.translate(-cx_, -cy_)
    if kind in ("v", "vi"):                                # broadcast graphics: crisp, a soft shadow, a faint glow
        dtext(c, res, text, x + size * 0.02, y + size * 0.035, size, font, paint((0, 0, 0), 0.55 * aa, blur=size * 0.05),
              track, align)
        dtext(c, res, text, x, y, size, font, paint(rgb, 0.35 * aa, blur=size * 0.08), track, align)
        dtext(c, res, text, x, y, size, font, paint(rgb, aa), track, align)
    elif kind == "ink":
        dtext(c, res, text, x, y, size, font, paint(rgb, 0.92 * aa), track, align)
    else:                                                  # field paint: a faint overspray, then the paint itself
        c.saveLayer(r, None)
        dtext(c, res, text, x, y, size, font, paint(rgb, 0.22 * aa, blur=size * 0.025), track, align)
        dtext(c, res, text, x, y, size, font, paint(rgb, aa), track, align)
        paint_mask(c, res, r, ox=53.0 + size * 0.3, oy=211.0)
        c.restore()
    c.restore()
    if tl is not None and not row.get("wipe") and tl <= t < tl + 0.5 and size >= 300 and kind not in ("v", "vi", "ink"):
        puff(c, x0 + w / 2, y - ch / 2, w * 0.55 + size * 0.2, ch * 0.9, ramp(t, tl, 0.5), a, int(size + len(text)))


class Type(It):
    """Rows of type. (x, y) = the anchor; rows: dict(text, dy (baseline), size, kind, t, ph, wipe, max_w, dx, align,
    t_off, t_back)."""
    z = 45

    def __init__(self, x, y, rows, t_in=-5.0, t_out=None, w=3400.0, z=None, rot=0.0):
        super().__init__(t_in, t_out, z, False)
        self.x, self.y, self.rows, self.w, self.rot = x, y, list(rows), w, rot
        if z is None and any(r.get("kind") in ("v", "vi") for r in self.rows):
            self.z = 72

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
        if self.rot:
            c.save()
            c.translate(self.x, self.y)
            c.rotate(self.rot)
            c.translate(-self.x, -self.y)
        for row in self.rows:
            draw_row(c, res, row, self.x + row.get("dx", 0.0), self.y + row["dy"], a, t)
        if self.rot:
            c.restore()


class VBand(It):
    """The house's band: broadcast yellow laid over the field from y0 to y1 (full width), with a soft sheen moving
    across it; flashes = [(t, strength)]: it brightens for a moment."""
    z = 60

    def __init__(self, y0, y1, t_in=-5.0, alpha=0.30, flashes=(), grow=None):
        super().__init__(t_in, None, None, False)
        self.y0, self.y1, self.alpha, self.flashes, self.grow = y0, y1, alpha, list(flashes), grow

    def bounds(self, res):
        return skia.Rect.MakeLTRB(-HW - 200, self.y0 - 400, HW + 200, self.y1 + 400)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.35)
        if a <= 0.01:
            return
        fl = 0.0
        for (tf_, s) in self.flashes:
            if tf_ - 0.1 <= t < tf_ + 1.2:
                fl = max(fl, s * (ramp(t, tf_ - 0.1, 0.12) * (1 - ramp(t, tf_ + 0.2, 1.0))))
        y1 = self.y1
        if self.grow:                                      # (t0, dur): the band runs down from the goal line
            y1 = self.y0 + (self.y1 - self.y0) * ease_out_cubic(ramp(t, *self.grow))
        r = skia.Rect.MakeLTRB(-HW, self.y0, HW, y1)
        c.drawRect(r, paint(YEL, a * (self.alpha + 0.25 * fl)))
        c.save()
        c.clipRect(r)
        hp = paint((255, 236, 120), 0.10 * a, stroke=46)
        hp.setStrokeCap(skia.Paint.kButt_Cap)
        x = -HW - 1200.0
        while x < HW + 200:                                 # broadcast hatching
            c.drawLine(x, y1 + 20, x + (y1 - self.y0) + 40, self.y0 - 20, hp)
            x += 170.0
        c.restore()
        sx = -HW + (2 * HW + 2400) * ((t / DUR * 4) % 1.0) - 1200       # a slow sheen sweeping across (loops)
        p = lin(sx - 900, 0, sx + 900, 0, [(255, 255, 230, 0), (255, 255, 230, int(40 * a)), (255, 255, 230, 0)])
        c.save()
        c.clipRect(r)
        c.drawRect(r, p)
        c.restore()


class VLine(It):
    """A broadcast line across the field at yard yd: crisp, glowing (yellow) or a dashed ghost (white). Draws on from
    the left over 0.35 s at t_in."""
    z = 62

    def __init__(self, yd, t_in=-5.0, rgb=YEL, width=26.0, ghost=False, draw_dur=0.35, pulses=()):
        super().__init__(t_in, None, None, False)
        self.y, self.rgb, self.width, self.ghost, self.dd = yd * YD, rgb, width, ghost, draw_dur
        self.pulses = list(pulses)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(-HW - 200, self.y - 300, HW + 200, self.y + 300)

    def draw(self, c, res, t):
        a = self.fade(t)
        k = 1.0 if self.t_in <= -1.0 else ease_in_out(ramp(t, self.t_in, self.dd))
        if a * k <= 0.01:
            return
        x0, x1 = -HW, -HW + 2 * HW * k
        w = max(self.width, 2.2 / max(1e-6, res.screen_scale))
        if self.ghost:
            p = paint(self.rgb, 0.75 * a, stroke=w * 0.7)
            p.setStrokeCap(skia.Paint.kButt_Cap)
            p.setPathEffect(skia.DashPathEffect.Make([w * 3.2, w * 2.2], 0.0))
            c.drawLine(x0, self.y, x1, self.y, p)
            return
        pu = max([math.sin(math.pi * ramp(t, tp, 0.5)) for tp in self.pulses] + [0.0])
        c.drawLine(x0, self.y, x1, self.y, paint(self.rgb, (0.35 + 0.4 * pu) * a, stroke=w * (4.0 + 4.0 * pu),
                                                 blur=w * (1.6 + 1.6 * pu)))
        c.drawLine(x0, self.y + w * 0.3, x1, self.y + w * 0.3, paint((0, 0, 0), 0.4 * a, stroke=w, blur=w * 0.5))
        p = paint(self.rgb, a, stroke=w)
        p.setStrokeCap(skia.Paint.kButt_Cap)
        c.drawLine(x0, self.y, x1, self.y, p)


class VTag(It):
    """A broadcast tag: a yellow (or white) block with dark type. (x, y) = the block's centre; it wipes open from the
    left at t_in."""
    z = 74

    def __init__(self, text, x, y, size, t_in=-5.0, rgb=YEL, text_rgb=(18, 18, 22), font="lab", align="center",
                 pulses=()):
        super().__init__(t_in, None, None, False)
        self.pulses = list(pulses)
        self.text, self.x, self.y, self.size, self.rgb, self.trgb, self.font = text, x, y, size, rgb, text_rgb, font
        self.align = align

    def box(self):
        w = mw(self.text, self.size, self.font, 0.03) + self.size * 0.7
        h = self.size * 1.22
        x0 = self.x - w / 2 if self.align == "center" else self.x if self.align == "left" else self.x - w
        return skia.Rect.MakeLTRB(x0, self.y - h / 2, x0 + w, self.y + h / 2)

    def bounds(self, res):
        return self.box().makeOutset(300, 300)

    def draw(self, c, res, t):
        a = self.fade(t)
        k = 1.0 if self.t_in <= -1.0 else ease_out_cubic(ramp(t, self.t_in, 0.25))
        if a * k <= 0.01:
            return
        b = self.box()
        pu = max([math.sin(math.pi * ramp(t, tp, 0.4)) for tp in self.pulses] + [0.0])
        if pu > 0:
            c.save()
            c.translate(b.centerX(), b.centerY())
            c.scale(1 + 0.12 * pu, 1 + 0.12 * pu)
            c.translate(-b.centerX(), -b.centerY())
        c.drawRoundRect(b.makeOffset(self.size * 0.04, self.size * 0.07), self.size * 0.12, self.size * 0.12,
                        paint((0, 0, 0), 0.45 * a, blur=self.size * 0.12))
        c.save()
        c.clipRect(skia.Rect.MakeLTRB(b.left() - 10, b.top() - 10, b.left() + (b.width() + 20) * k, b.bottom() + 10))
        c.drawRoundRect(b, self.size * 0.12, self.size * 0.12, paint(self.rgb, 0.96 * a))
        dtext(c, res, self.text, b.left() + self.size * 0.35, self.y + cap(self.font) * self.size / 2, self.size,
              self.font, paint(self.trgb, a), 0.03)
        c.restore()
        if pu > 0:
            c.restore()


class Mark(It):
    """A painted rule from (x0, y0) to (x1, y1), sprayed on between t0 and t1."""
    z = 45

    def __init__(self, x0, y0, x1, y1, t_in, t1, width=26.0, rgb=PW):
        super().__init__(t_in, None, None, False)
        self.p, self.t1, self.width, self.rgb = (x0, y0, x1, y1), t1, width, rgb

    def bounds(self, res):
        x0, y0, x1, y1 = self.p
        return skia.Rect.MakeLTRB(min(x0, x1) - 300, min(y0, y1) - 300, max(x0, x1) + 300, max(y0, y1) + 300)

    def draw(self, c, res, t):
        a = self.fade(t)
        k = ease_in_out(ramp(t, self.t_in, max(0.05, self.t1 - self.t_in)))
        if a * k <= 0.01:
            return
        x0, y0, x1, y1 = self.p
        r = self.bounds(res)
        c.saveLayer(r, None)
        p = paint(self.rgb, a, stroke=self.width)
        p.setStrokeCap(skia.Paint.kButt_Cap)
        c.drawLine(x0, y0, x0 + (x1 - x0) * k, y0 + (y1 - y0) * k, p)
        paint_mask(c, res, r)
        c.restore()


# ------------------------------------------------------------------ props
class Slip(It):
    """A paper bet slip (no brand) dropped on the grass: rows = [(text, dy, size, font)] typed in thermal print;
    rows of grey bars stand for the small print. win_t: a yellow WINNER band across it; lose_t: it dims."""
    z = 30

    def __init__(self, x, y, w, t_in, rows, rot=0.0, win_t=None, lose_t=None):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.w, self.rot, self.rows = x, y, w, rot, rows
        self.h = w * 900 / 640
        self.win_t, self.lose_t = win_t, lose_t

    def bounds(self, res):
        r = max(self.w, self.h)
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def cues(self):
        return []

    def draw(self, c, res, t):
        a = self.fade(t)
        u = 1.0 if self.t_in <= -1.0 else ramp(t, self.t_in, 0.32)
        if u <= 0 or a <= 0.01:
            return
        e = ease_out_cubic(u)
        sc = 1.0 + 0.12 * (1 - e)
        dark = 0.0 if self.lose_t is None else 0.45 * ramp(t, self.lose_t, 0.3)
        c.save()
        c.translate(self.x, self.y - 260 * (1 - e))
        c.rotate(self.rot + 6 * (1 - e))
        c.scale(sc, sc)
        w, h = self.w, self.h
        flood_shadows(c, res, 0, 0, w * 0.55, h * 0.55, 0.5 * a * e, d=0.05 + 0.1 * (1 - e))
        p = skia.Paint(AntiAlias=True)
        p.setAlphaf(a * min(1.0, e * 1.4))
        c.drawImageRect(tex(res, "slip", 900), skia.Rect.MakeLTRB(-w / 2, -h / 2, w / 2, h / 2), SAMPLING, p)
        for k in range(5):                                  # the small print: grey bars
            yy = h * (0.18 + 0.045 * k)
            ww = w * (0.62 - 0.08 * (k % 3))
            c.drawRect(skia.Rect.MakeLTRB(-w * 0.36, yy, -w * 0.36 + ww, yy + h * 0.016), paint((150, 148, 140), 0.55 * a * e))
        for x_ in range(18):                                # a barcode
            bw = w * (0.012 if x_ % 3 else 0.022)
            c.drawRect(skia.Rect.MakeLTRB(-w * 0.32 + x_ * w * 0.036, h * 0.42, -w * 0.32 + x_ * w * 0.036 + bw, h * 0.47),
                       paint(INK, 0.8 * a * e))
        for (text, dy, size, font) in self.rows:
            dtext(c, res, text, 0, dy * h, size, font, paint(INK, 0.92 * a * e), 0.02, "center")
        if dark > 0:
            c.drawRect(skia.Rect.MakeLTRB(-w / 2, -h / 2, w / 2, h / 2), paint((10, 14, 10), dark * a))
        if self.win_t is not None and t >= self.win_t:
            k = ease_out_cubic(ramp(t, self.win_t, 0.25))
            bh = h * 0.16
            rr = skia.Rect.MakeLTRB(-w * 0.58, -h * 0.5 - bh * 1.05, -w * 0.58 + w * 1.16 * k, -h * 0.5 - bh * 0.05)
            c.drawRect(rr.makeOffset(0, bh * 0.12), paint((0, 0, 0), 0.4 * a, blur=bh * 0.2))
            c.drawRect(rr, paint(YEL, 0.97 * a))
            c.save()
            c.clipRect(rr)
            dtext(c, res, "WINNER", 0, -h * 0.5 - bh * 0.55 + cap("lab") * bh * 0.62 / 2, bh * 0.62, "lab",
                  paint((18, 18, 22), a), 0.04, "center")
            c.restore()
        c.restore()


def ease_s(u):
    return ease_in_out(max(0.0, min(1.0, u)))


class Chips(It):
    """22 clay chips of $10. Each chip: keys [(t, x, y)] (it glides between them, with a little hop). Before its
    first key it is not there; it drops in at its first key."""
    z = 34

    def __init__(self, keys, r, t_in, label="$10", trail=None):
        super().__init__(t_in, None, None, True)
        self.keys, self.r, self.label, self.trail = keys, r, label, trail or {}

    def bounds(self, res):
        xs = [k[1] for ks in self.keys for k in ks]
        ys = [k[2] for ks in self.keys for k in ks]
        return skia.Rect.MakeLTRB(min(xs) - 600, min(ys) - 600, max(xs) + 600, max(ys) + 600)

    def pos(self, ks, t, dur=0.42):
        if t < ks[0][0]:
            return None
        x, y = ks[0][1], ks[0][2]
        hop = 0.0
        for (t0, x0, y0), (t1, x1, y1) in zip(ks, ks[1:]):
            if t >= t1:
                x, y = x1, y1
                continue
            if t >= t1 - dur:
                u = ease_s((t - (t1 - dur)) / dur)
                x, y = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
                hop = math.sin(math.pi * u) * 0.12
            break
        return x, y, hop

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        img = tex(res, "chip", 512)
        f = res.font("labb", self.r * 0.62)
        pts = []
        for i, ks in enumerate(self.keys):
            q = self.pos(ks, t)
            if q is None:
                continue
            u = ramp(t, ks[0][0], 0.18)
            pts.append((i, q, u))
        for i, (x, y, hop), u in pts:                        # shadows first
            s = self.r * (1 + hop)
            flood_shadows(c, res, x, y, s, s, 0.55 * a * u, d=0.14 + hop * 1.5)
        for i, (x, y, hop), u in pts:
            tr = self.trail.get(i)
            if tr and tr[0] <= t < tr[1] + 0.4:              # a yellow broadcast trail behind a chip on the move
                k = 1 - ramp(t, tr[1], 0.4)
                x0, y0 = tr[2], tr[3]
                p = lin(x0, y0, x, y, [YEL + (0,), YEL + (int(170 * k * a),)])
                p.setStyle(skia.Paint.kStroke_Style)
                p.setStrokeWidth(self.r * 0.55)
                p.setStrokeCap(skia.Paint.kRound_Cap)
                c.drawLine(x0, y0, x, y, p)
            s = self.r * (1 + hop) * (1.15 - 0.15 * ease_out_cubic(u))
            p = skia.Paint(AntiAlias=True)
            p.setAlphaf(a * min(1.0, u * 2))
            c.drawImageRect(img, skia.Rect.MakeLTRB(x - s, y - s, x + s, y + s), SAMPLING, p)
            tw = sum(f.getWidths(f.textToGlyphs(self.label)))
            c.save()
            c.translate(x, y)
            c.scale(s / self.r, s / self.r)
            c.drawString(self.label, -tw / 2, self.r * 0.62 * 0.36, f, paint((30, 62, 150), 0.95 * a * min(1.0, u * 2)))
            c.restore()


class Coin(It):
    """A plain coin tossed onto the pile: it spins (the face narrows and widens), then settles flat."""
    z = 38

    def __init__(self, x, y, r, t_in, t_land, t_hide=None):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.r, self.t_land = x, y, r, t_land

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.r * 3, self.y - self.r * 4, self.x + self.r * 3, self.y + self.r * 3)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.12)
        if a <= 0.01:
            return
        spin = t < self.t_land
        u = ramp(t, self.t_in, max(0.1, self.t_land - self.t_in))
        lift = math.sin(math.pi * u) * self.r * 1.6 if spin else 0.0
        sx = abs(math.cos((t - self.t_in) * 18.0)) if spin else 1.0
        sx = max(0.08, sx)
        round_shadow(c, res, self.x + self.r * 0.2, self.y + self.r * 0.3, self.r * (1.1 - 0.3 * lift / (self.r * 1.6 + 1)),
                     self.r * 1.0, 0.6 * a)
        p = skia.Paint(AntiAlias=True)
        p.setAlphaf(a)
        c.save()
        c.translate(self.x, self.y - lift)
        c.scale(sx, 1.0)
        c.drawImageRect(tex(res, "coin", 512), skia.Rect.MakeLTRB(-self.r, -self.r, self.r, self.r), SAMPLING, p)
        if spin:
            c.drawOval(skia.Rect.MakeLTRB(-self.r, -self.r, self.r, self.r), paint((255, 255, 255), 0.25 * (1 - sx) * a))
        c.restore()


class Grid(It):
    """A 10 x 10 grid of painted results: W (white) and L (orange) squares, the letter left in grass. cells fill in
    order between t0 and t1; then the W cells (t_w) and the L cells (t_l) brighten in turn."""
    z = 46

    def __init__(self, x, y, cell, pattern, t_in, t0, t1, t_w=None, t_l=None):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.cell, self.pattern, self.t0, self.t1 = x, y, cell, pattern, t0, t1
        self.t_w, self.t_l = t_w, t_l

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 300, self.y - 300, self.x + self.cell * 10 + 300, self.y + self.cell * 10 + 300)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.25)
        if a <= 0.01:
            return
        g = self.cell
        r = skia.Rect.MakeLTRB(self.x - 40, self.y - 40, self.x + g * 10 + 40, self.y + g * 10 + 40)
        c.saveLayer(r, None)
        lp = paint(PM, 0.55 * a, stroke=g * 0.035)
        lp.setStrokeCap(skia.Paint.kButt_Cap)
        for k in range(11):                                 # the layout grid (thin paint)
            c.drawLine(self.x + k * g, self.y, self.x + k * g, self.y + 10 * g, lp)
            c.drawLine(self.x, self.y + k * g, self.x + 10 * g, self.y + k * g, lp)
        f = res.font("fig", g * 0.62)
        for i, win in enumerate(self.pattern):
            ti = self.t0 + (self.t1 - self.t0) * i / 100
            u = ramp(t, ti, 0.08)
            if u <= 0:
                continue
            cx, cy = self.x + (i % 10) * g, self.y + (i // 10) * g
            rgb = PW if win else ORG
            hi = 1.0
            if self.t_w is not None and t >= self.t_w:
                hi = (1.0 if win else 0.55) if t < (self.t_l or 1e9) else (0.55 if win else 1.0)
            cr = skia.Rect.MakeLTRB(cx + g * 0.1, cy + g * 0.1, cx + g * 0.9, cy + g * 0.9)
            c.drawRect(cr, paint(rgb, 0.95 * a * u * hi))
            letter = "W" if win else "L"
            tw = sum(f.getWidths(f.textToGlyphs(letter)))
            cp = paint((0, 0, 0), a * u)
            cp.setBlendMode(skia.BlendMode.kDstOut)
            c.drawString(letter, cx + g / 2 - tw / 2, cy + g / 2 + cap("fig") * g * 0.62 / 2, f, cp)
        paint_mask(c, res, r, ox=91.0, oy=17.0)
        c.restore()


class Chart(It):
    """The lesson's chart painted on the grass: x = number of bets (log scale, 1 .. 10,000), y = result per $ bet
    (-50% .. +50%); 40 simulated bettors (facts.sim_paths) drawn on left to right over (t0, t1), then the house's edge
    as a dashed broadcast-yellow line at t_edge. An ILLUSTRATION (labelled under it)."""
    z = 46

    def __init__(self, x0, y0, w, h, t_in, t0, t1, t_edge, ymax=20.0):
        super().__init__(t_in, None, None, True)
        self.x0, self.y0, self.w, self.h, self.t0, self.t1, self.te, self.ymax = x0, y0, w, h, t0, t1, t_edge, ymax
        ks, paths = F.sim_paths()
        self.ks, self.paths = ks, paths
        lk = math.log(ks[-1])
        self.xs = [x0 + w * math.log(k) / lk for k in ks]

    def Y(self, v):
        return self.y0 + self.h / 2 - v / self.ymax * self.h / 2

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 800, self.y0 - 500, self.x0 + self.w + 800, self.y0 + self.h + 700)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.25)
        if a <= 0.01:
            return
        x0, y0, w, h = self.x0, self.y0, self.w, self.h
        box = skia.Rect.MakeLTRB(x0 - 60, y0 - 60, x0 + w + 60, y0 + h + 60)
        c.saveLayer(box.makeOutset(600, 400), None)
        ax = paint(PW, 0.92 * a, stroke=22)
        ax.setStrokeCap(skia.Paint.kButt_Cap)
        c.drawLine(x0, y0, x0, y0 + h, ax)                                        # y axis
        c.drawLine(x0, self.Y(0), x0 + w, self.Y(0), paint(PW, 0.6 * a, stroke=14))   # 0% line
        tick = paint(PM, 0.8 * a, stroke=10)
        for v in (self.ymax, self.ymax / 2, -self.ymax / 2, -self.ymax):
            c.drawLine(x0 - 40, self.Y(v), x0, self.Y(v), tick)
        k = ease_in_out(ramp(t, self.t0, self.t1 - self.t0))
        if k > 0:
            xe = x0 + w * k
            c.save()
            c.clipRect(skia.Rect.MakeLTRB(x0, y0, xe + 2, y0 + h))
            for j, pth in enumerate(self.paths):
                p = skia.Path()
                for i, (xx, v) in enumerate(zip(self.xs, pth)):
                    yy = self.Y(max(-self.ymax * 1.6, min(self.ymax * 1.6, v)))
                    p.moveTo(xx, yy) if i == 0 else p.lineTo(xx, yy)
                pp = paint(PW, 0.42 * a, stroke=9)
                c.drawPath(p, pp)
            c.restore()
        c.restore()
        # labels (painted)
        for v, s in ((self.ymax, f"+{self.ymax:.0f}%"), (0, "0%"), (-self.ymax, f"{F.MINUS}{self.ymax:.0f}%")):
            dtext(c, res, s, x0 - 70, self.Y(v) + 60, 170, "labs", paint(PM, 0.95 * a), 0.0, "right")
        if t >= self.te:                                                          # the house's edge
            u = ease_in_out(ramp(t, self.te, 0.4))
            ye = self.Y(-F.EDGE_PCT)
            p = paint(YEL, a, stroke=20)
            p.setStrokeCap(skia.Paint.kButt_Cap)
            p.setPathEffect(skia.DashPathEffect.Make([70, 45], 0.0))
            c.drawLine(x0, ye, x0 + w * u, ye, paint(YEL, 0.35 * a, stroke=70, blur=26))
            c.drawLine(x0, ye, x0 + w * u, ye, p)


# ------------------------------------------------------------------ the bands and the fixed lines
class Band(Item):
    """Bottom: from y down, the grass in deep night (opaque: nothing behind the captions). Top: a faint shade."""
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
            ground(c, res, res.view, marks=False)
            c.restore()
            mp = paint((52, 60, 60), 1.0)
            mp.setBlendMode(skia.BlendMode.kMultiply)
            c.drawRect(r, mp)
            c.drawRect(r, lin(0, y0, 0, Hh, [(0, 0, 0, 60), (0, 0, 0, 110), (0, 0, 0, 150)], [0.0, 0.4, 1.0]))
        else:
            c.drawRect(r, lin(0, 0, 0, y0, [(0, 0, 0, 90), (0, 0, 0, 20)]))
        mk = lin(0, y0, 0, y1, [(0, 0, 0, 0), (0, 0, 0, 255)])
        mk.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(skia.Rect.MakeLTRB(0, min(y0, y1), W, max(y0, y1)), mk)
        c.restore()
        c.restore()


class Disclaimer(Item):
    """The fixed lines just under the scene, all film long, in light type on the shaded grass."""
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
            dtext(c, res, s, x, y, fs, "labs", paint((236, 238, 230), 0.95), 0.02, "center")
        c.restore()


# ------------------------------------------------------------------ the film
def build_film(doc):
    global DUR
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    DUR = dur
    BOARD.make()
    look = dict(board="charcoal.png", bg=BG, grade=(1.0, 1.01, 1.0), grain=0.016, glow=0.14, vignette=0.36,
                curve=0.12, dim=DIM)
    film = Film(dur, fps=30, look=look)
    kit.use_look("night")
    film.fade_in, film.fade_out = 0.0, 0.0                       # the last frame IS the first frame
    film.room_tone = []
    add = film.add
    film._frames = []

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.24, zmax=1.6, radius=None):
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
    t1_ten, t1_sixteen, t1_hund, t1_amer, t1_twenty = (W(1, "Ten"), W(1, "sixteen"), W(1, "hundred"), W(1, "American"),
                                                       W(1, "twenty"))
    t2_legal, t2_hund, t2_bill, t2_sports = W(2, "legally"), W(2, "hundred"), W(2, "billion"), W(2, "sports.")
    t3_kept, t3_record, t3_six, t3_bill = W(3, "kept"), W(3, "record"), W(3, "sixteen"), W(3, "billion.")
    t4_cut, t4_hold, t4_nine, t4_year = W(4, "cut,"), W(4, "hold,"), W(4, "nine"), W(4, "year")
    t5_trick, t5_price, t5_typ, t5_hund, t5_win, t5_hund2 = (W(5, "trick"), W(5, "price:"), W(5, "typical"),
                                                             W(5, "hundred"), W(5, "win"), W(5, "hundred", nth=1))
    t6_two, t6_opp, t6_two2, t6_in = W(6, "Two"), W(6, "opposite"), W(6, "two", nth=1), W(6, "in.")
    t7_win, t7_two, t7_back = W(7, "winner"), W(7, "two"), W(7, "back.")
    t8_house, t8_ten, t8_which = W(8, "house"), W(8, "ten,"), W(8, "whichever")
    t9_win, t9_half, t9_still, t9_lose = W(9, "win"), W(9, "half"), W(9, "still"), W(9, "lose.")
    t10_hund, t10_fifty, t10_down, t10_five = W(10, "hundred"), W(10, "fifty"), W(10, "down"), W(10, "five")
    t11_more, t11_closer, t11_drift, t11_edge = W(11, "more"), W(11, "closer"), W(11, "drift"), W(11, "edge.")
    t12_all, t12_house, t12_kept = W(12, "All"), W(12, "house"), W(12, "kept...")

    pools = []
    owners = {}

    def own_since(key, mark):
        done = {id(i) for v in owners.values() for i in v}
        for it in film.items[mark:]:
            if isinstance(it, It) and id(it) not in done:
                owners.setdefault(key, []).append(it)

    Y_HOUSE = F.HOUSE_YD * YD                               # 1117.6
    Y_OLD = F.HOUSE24_YD * YD                               # 1009.8

    # ============================================================ A HOOK (frame 0; lines 1, 12)
    mark = len(film.items)
    q1s = min(470.0, fit(F.A_Q1, 3150, "fig", 0.01))
    q2s = min(700.0, fit(F.A_Q2, 3150, "fig", 0.01))
    ez_top = -BOARD.EZ
    add(Type(0.0, 0.0, [
        dict(text=F.A_Q1, dy=ez_top + 110 + cap("fig") * q1s, size=q1s, kind="pw", font="fig", track=0.01),
        dict(text=F.A_Q2, dy=-90, size=q2s, kind="pw", font="fig", track=0.01),
    ]))
    big_s = min(1350.0, fit(F.A_BIG, 3000, "fig"))
    yb = Y_HOUSE + 170 + cap("fig") * big_s
    add(Type(0.0, 0.0, [
        dict(text=F.A_BIG, dy=yb, size=big_s, kind="pw", font="fig"),
        dict(text=F.A_SUB, dy=yb + 150 + cap("fig") * 400, size=400, kind="pw", font="fig", track=0.02, max_w=3100),
        dict(text=F.A_NOTE, dy=yb + 150 + cap("fig") * 400 + 290, size=200, kind="pm", track=0.06, max_w=3100),
    ]))
    add(VTag(F.A_LINE, 1150, Y_HOUSE + 10, 150, rgb=YEL, pulses=[t1_ten + 0.05]))
    add(VTag(F.A_KEY, -1150, Y_HOUSE + 10, 150, rgb=(250, 250, 246), pulses=[t1_hund]))
    bA = (-1850, ez_top - 60, 1850, yb + 150 + cap("fig") * 400 + 360)
    own_since("A", mark)
    house = add(Type(0.0, 0.0, [dict(text=F.A_HOUSE, dy=Y_HOUSE / 2 + cap("fig") * 430 / 2, size=430, kind="vi",
                                     font="fig", track=0.06)]))

    # the house's band and its line: there from frame 0 to the end (the true-scale key)
    t12_fl = min(t12_kept, dur - 1.8)                       # the last flash is over before the loop's hold
    band = add(VBand(0.0, Y_HOUSE, alpha=0.30, flashes=[(t1_sixteen, 0.6), (t3_kept, 1.0), (t12_fl, 0.6)]))
    hline = add(VLine(F.HOUSE_YD, width=28, pulses=[t1_amer + 0.1, t3_kept, t4_hold]))

    # ============================================================ B THE WHOLE FIELD (line 2)
    mark = len(film.items)
    Bc = 50 * YD
    bs = min(1450.0, fit(F.B_BIG, 3200, "fig"))
    add(Type(0.0, Bc, [
        dict(text=F.B_BIG, dy=0.0, size=bs, kind="pw", font="fig", t=t2_hund - 0.03, ph=True, ph_t=L(2) + 0.2),
        dict(text=F.B_BIG2, dy=150 + cap("fig") * 640, size=640, kind="pw", font="fig", t=t2_bill - 0.05, wipe=True,
             track=0.03, max_w=3200),
        dict(text=F.B_NOTE, dy=150 + cap("fig") * 640 + 640, size=560, kind="pm", t=t2_sports - 0.1, wipe=True,
             track=0.05, max_w=2850),
        dict(text=F.B_NOTE2, dy=150 + cap("fig") * 640 + 640 + 520, size=560, kind="pm", t=t2_sports + 0.15,
             wipe=True, track=0.05, max_w=2850),
    ]))
    add(VTag(F.B_KEY, 0.0, 82 * YD, 380, t_in=t2_sports + 0.15, rgb=(250, 250, 246)))
    bB = (-HW - 400, -BOARD.EZ - 120, HW + 400, 100 * YD + BOARD.EZ + 120)
    own_since("B", mark)

    # ============================================================ C KEPT (line 3)
    mark = len(film.items)
    cs = min(1150.0, fit(F.C_BIG, 2900, "fig"))
    yc = Y_HOUSE + 230 + cap("fig") * cs
    add(Type(0.0, 0.0, [
        dict(text=F.C_BIG, dy=yc, size=cs, kind="pw", font="fig", t=t3_six - 0.03, ph=True, ph_t=L(3) - 0.1),
        dict(text=F.C_BIG2, dy=yc + 140 + cap("fig") * 520, size=520, kind="pw", font="fig", t=t3_bill - 0.05,
             wipe=True, track=0.03, max_w=3100),
        dict(text=F.C_NOTE, dy=yc + 140 + cap("fig") * 520 + 300, size=210, kind="pm", t=t3_bill + 0.2, wipe=True,
             track=0.05, max_w=3100),
    ]))
    add(VTag(F.C_TAG, 1150, Y_HOUSE + 10, 160, t_in=t3_record - 0.05))
    bC = (-1700, -380, 1700, yc + 140 + cap("fig") * 520 + 380)
    own_since("C", mark)

    # ============================================================ D THE HOLD (line 4)
    mark = len(film.items)
    hs_ = min(820.0, fit(F.D_HEAD, 2700, "fig", 0.08))
    add(Type(0.0, 0.0, [dict(text=F.D_HEAD, dy=-BOARD.EZ / 2 + cap("fig") * hs_ / 2, size=hs_, kind="pw", font="fig",
                             track=0.08, t=t4_hold - 0.08, wipe=True)]))
    ghost = add(VLine(F.HOUSE24_YD, t_in=t4_nine - 0.1, rgb=(250, 250, 246), width=22, ghost=True))
    add(VTag(f"{F.D_NEW_Y}  {F.D_NEW}", 640, Y_HOUSE + 175, 165, t_in=t4_hold + 0.05))
    add(VTag(f"{F.D_OLD_Y}  {F.D_OLD}", -640, Y_OLD - 170, 150, t_in=t4_nine - 0.05, rgb=(250, 250, 246)))
    add(Type(0.0, 0.0, [dict(text=F.D_NOTE, dy=Y_HOUSE + 560, size=190, kind="pm", track=0.06, t=t4_year,
                             wipe=True)]))
    bD = (-1450, -BOARD.EZ + 40, 1450, Y_HOUSE + 650)
    own_since("D", mark)

    # ============================================================ E THE PRICE (line 5)
    mark = len(film.items)
    E0 = 31 * YD
    os_ = 1500.0
    ye = E0 + 380 + 160 + cap("fig") * os_
    add(Type(0.0, E0, [
        dict(text=F.E_HEAD, dy=380, size=380, kind="pw", font="fig", track=0.08, t=t5_trick - 0.1, wipe=True),
        dict(text=F.E_ODDS, dy=ye - E0, size=os_, kind="pw", font="fig", t=t5_price - 0.04, ph=True, ph_t=L(5) - 0.1),
        dict(text=F.E_NOTE, dy=ye - E0 + 270, size=190, kind="pm", t=t5_typ - 0.05, wipe=True, track=0.05, max_w=3100),
    ]))
    add(Type(-820, E0, [dict(text=F.E_RISK, dy=ye - E0 + 270 + 200 + cap("fig") * 470, size=470, kind="pw", font="fig",
                             t=t5_hund - 0.04, ph=True, ph_t=t5_price, max_w=1500)], w=1600))
    add(Type(820, E0, [dict(text=F.E_WIN, dy=ye - E0 + 270 + 200 + cap("fig") * 470, size=470, kind="pw", font="fig",
                            t=t5_hund2 - 0.04, ph=True, ph_t=t5_price, max_w=1500)], w=1600))
    bE = (-1700, E0 - 40, 1700, ye + 270 + 200 + cap("fig") * 470 + 120)
    own_since("E", mark)

    # ============================================================ F TWO BETTORS (lines 6-8)
    mark = len(film.items)
    F0 = 57 * YD
    SW = 900.0
    SH_ = SW * 900 / 640
    sy = F0 + SH_ / 2 + 60
    slipA = add(Slip(-1000, sy, SW, t6_two - 0.05, [(F.F_SIDE_A, -0.30, 170, "lab"), (F.F_STAKE, 0.02, 300, "fig"),
                                                    (F.E_ODDS, 0.13, 120, "labb")], rot=-3.0, win_t=t7_win))
    slipB = add(Slip(1000, sy, SW, t6_opp - 0.05, [(F.F_SIDE_B, -0.30, 170, "lab"), (F.F_STAKE, 0.02, 300, "fig"),
                                                   (F.E_ODDS, 0.13, 120, "labb")], rot=2.5, lose_t=t7_win))
    R = 104.0
    py = sy + SH_ / 2 + 560                                  # the pile
    pile = []
    rows_ = [5, 6, 5, 6]                                     # 22 chips, a loose hex pack
    for ri, n in enumerate(rows_):
        for k in range(n):
            pile.append(((k - (n - 1) / 2) * R * 2.2 + jit(7, len(pile)) * 12, py + (ri - 1.5) * R * 1.95 + jit(8, len(pile)) * 12))
    keys = []
    t_pile = t6_two2 - 0.12
    win_to = []
    wrows = [6, 5, 5, 5]                                     # where the winner's 21 chips go: beside the pile, A's side
    for ri, n in enumerate(wrows):
        for k in range(n):
            win_to.append((-960 + (k - (n - 1) / 2) * R * 2.05, py + (ri - 1.5) * R * 1.95))
    pile = [(x + (240 if x > -60 else 0) * 0, y) for x, y in pile]
    order = sorted(range(22), key=lambda i: (pile[i][1], pile[i][0]))
    house_chip = min(range(22), key=lambda i: abs(pile[i][0]) + abs(pile[i][1] - py) * 0.6)
    trail = {}
    for i in range(22):
        side = -1 if i % 2 == 0 else 1
        k_ = i // 2
        sx_, sy_ = side * 1000 + (k_ % 4 - 1.5) * R * 1.4, sy + SH_ * 0.27 + (k_ // 4 - 1) * R * 0.9
        t_drop = (slipA.t_in if side < 0 else slipB.t_in) + 0.25 + 0.03 * k_
        ks = [(t_drop, sx_, sy_), (t_pile + 0.02 * k_ + 0.42, pile[i][0], pile[i][1])]
        if i == house_chip:
            ks.append((t8_house + 0.55, 0.0, py - 6400))
            trail[i] = (t8_house + 0.13, t8_house + 0.55, pile[i][0], pile[i][1])
        else:
            j = len([q for q in range(i) if q != house_chip])
            ks.append((t7_win + 0.42 + 0.015 * j, *win_to[j]))
        keys.append(ks)
    add(Chips(keys, R, slipA.t_in, trail=trail))
    add(Coin(300.0, py + R * 1.1, 150, t7_win - 0.45, t7_win - 0.02))
    yl = py + R * 4 + 60
    add(Type(0.0, 0.0, [
        dict(text=F.F_POT, dy=yl + cap("fig") * 470, size=470, kind="pw", font="fig", t=t6_two2 + 0.05, ph=True,
             ph_t=t6_two, t_off=t7_win - 0.1),
        dict(text=F.G_WIN, dy=yl + cap("fig") * 400, size=400, kind="pw", font="fig", t=t7_two - 0.04, ph=True,
             ph_t=t7_win, t_off=t8_house - 0.1, max_w=3100),
        dict(text=F.H_KEEP, dy=yl + cap("fig") * 470, size=470, kind="py", font="fig", t=t8_ten - 0.04, ph=True,
             ph_t=t8_house - 0.05),
        dict(text=F.H_EITHER, dy=yl + cap("fig") * 470 + 140 + cap("lab") * 250, size=250, kind="pw", track=0.04,
             t=t8_which - 0.05, wipe=True),
        dict(text=F.H_NOTE, dy=yl + cap("fig") * 470 + 140 + cap("lab") * 250 + 250, size=180, kind="pm", track=0.05,
             t=t8_which + 0.3, wipe=True),
    ]))
    bF6 = (-1650, F0 - 60, 1650, yl + cap("fig") * 470 + 140)
    bF8 = (-1650, F0 - 60, 1650, yl + cap("fig") * 470 + 140 + cap("lab") * 250 + 340)
    own_since("F", mark)

    # ============================================================ I THE TWIST (lines 9, 10)
    mark = len(film.items)
    I0 = 78 * YD
    h1 = min(640.0, fit(F.I_HEAD1, 3100, "fig", 0.02))
    h2 = min(700.0, fit(F.I_HEAD2, 3100, "fig", 0.02))
    add(Type(0.0, I0, [
        dict(text=F.I_HEAD1, dy=cap("fig") * h1, size=h1, kind="pw", font="fig", track=0.02, t=t9_half - 0.1, ph=True,
             ph_t=L(9) - 0.1, t_off=L(10) - 0.12),
        dict(text=F.I_HEAD2, dy=cap("fig") * h1 + 160 + cap("fig") * h2, size=h2, kind="po", font="fig", track=0.02,
             t=t9_still - 0.08, wipe=True, wdur=0.3, t_off=L(10) - 0.12),
    ]))
    rng = np.random.default_rng(182)
    pattern = [True] * F.N_WINS + [False] * F.N_LOSS
    rng.shuffle(pattern)
    assert sum(pattern) == 50
    G0 = I0 + 300
    cell = 172.0
    gx = -1660.0
    add(Type(gx + 5 * cell, G0 - 110, [dict(text=F.I_GRID, dy=0.0, size=170, kind="pm", track=0.05, t=L(10) - 0.15,
                                            wipe=True, max_w=1500)], w=1600))
    add(Grid(gx, G0, cell, pattern, L(10) - 0.15, t10_hund, t10_fifty + 0.35, t_w=t10_fifty, t_l=t10_down - 0.05))
    tx = 960.0
    add(Type(tx, G0 + 30, [
        dict(text=f"{F.N_WINS} WINS", dy=cap("lab") * 190, size=190, kind="pw", track=0.05, t=t10_fifty - 0.05, wipe=True),
        dict(text=f"+${F.WON:,}", dy=cap("lab") * 190 + 80 + cap("fig") * 300, size=300, kind="pw", font="fig",
             t=t10_fifty + 0.05, ph=True, ph_t=L(10)),
        dict(text=f"{F.N_LOSS} LOSSES", dy=cap("lab") * 190 + 80 + cap("fig") * 300 + 140 + cap("lab") * 190, size=190,
             kind="po", track=0.05, t=t10_down - 0.1, wipe=True),
        dict(text=f"{F.MINUS}${F.LOST:,}", dy=cap("lab") * 190 + 80 + cap("fig") * 300 + 140 + cap("lab") * 190 + 80
             + cap("fig") * 300, size=300, kind="po", font="fig", t=t10_down, ph=True, ph_t=L(10)),
    ], w=1300))
    y4 = G0 + 30 + cap("lab") * 190 + 80 + cap("fig") * 300 + 140 + cap("lab") * 190 + 80 + cap("fig") * 300
    add(Mark(tx - 560, y4 + 95, tx + 560, y4 + 95, L(10), t10_down + 0.2))
    yn = y4 + 170 + cap("fig") * 470
    add(Type(tx, 0.0, [
        dict(text=F.I_NET, dy=yn, size=470, kind="po", font="fig", t=t10_five - 0.04, ph=True, ph_t=L(10),
             max_w=1300),
    ], w=1300))
    add(Type(0.0, 0.0, [
        dict(text=F.I_NET_SUB + F.DOT + F.I_BE, dy=G0 + 10 * cell + 260, size=180, kind="pm", track=0.05,
             t=t10_five + 0.25, wipe=True, max_w=3100),
    ]))
    bI9 = (-1650, I0 - 80, 1650, I0 + cap("fig") * h1 + 160 + cap("fig") * h2 + 140)
    bI10 = (-1700, G0 - 300, 1700, G0 + 10 * cell + 340)
    own_since("I", mark)

    # ============================================================ J THE LESSON (line 11)
    mark = len(film.items)
    J0 = 34 * YD
    add(Type(0.0, J0, [dict(text=F.J_HEAD, dy=cap("lab") * 290, size=290, kind="pw", track=0.06, t=L(11) - 0.2,
                            wipe=True, max_w=3100)]))
    cw_, ch_ = 2600.0, 1850.0
    cx0 = -1000.0
    cy0 = J0 + cap("lab") * 290 + 260
    add(Chart(cx0, cy0, cw_, ch_, L(11) - 0.2, t11_more - 0.05, t11_drift + 0.2, t11_edge - 0.25))
    ye_ = cy0 + ch_ / 2 + F.EDGE_PCT / 20 * ch_ / 2
    add(VTag(F.J_EDGE, cx0 + cw_ - 40, ye_ + 150, 120, t_in=t11_edge - 0.15, align="right"))
    add(Type(0.0, 0.0, [
        dict(text=F.J_X0, dy=cy0 + ch_ + 190, size=160, kind="pm", align="left", dx=cx0 - 40, t=L(11)),
        dict(text=F.J_X1, dy=cy0 + ch_ + 190, size=160, kind="pm", align="right", dx=cx0 + cw_ + 40, t=L(11)),
        dict(text=F.J_SIM, dy=cy0 + ch_ + 400, size=165, kind="pm", track=0.04, t=L(11) + 0.1, max_w=3000),
    ]))
    yj = cy0 + ch_ + 400 + 220
    add(Type(0.0, 0.0, [
        dict(text=F.J_T1 + " " + F.J_T2, dy=yj + cap("fig") * 430, size=430, kind="pw", font="fig", track=0.02,
             t=t11_closer - 0.1, wipe=True, max_w=3100),
        dict(text=F.J_T3, dy=yj + cap("fig") * 430 + 130 + cap("fig") * 520, size=520, kind="py", font="fig",
             track=0.02, t=t11_edge - 0.1, wipe=True, max_w=3100),
        dict(text=F.J_HOLD, dy=yj + cap("fig") * 430 + 130 + cap("fig") * 520 + 240, size=170, kind="pm", track=0.04,
             t=t11_edge + 0.2, max_w=3100),
        dict(text=F.J_HELP, dy=yj + cap("fig") * 430 + 130 + cap("fig") * 520 + 460, size=190, kind="pw", track=0.04,
             t=t11_edge + 0.3, max_w=3100),
    ]))
    bJ = (-1700, J0 - 60, 1700, yj + cap("fig") * 430 + 130 + cap("fig") * 520 + 540)
    own_since("J", mark)

    # ------------------------------------------------------------ the ground and the light
    board = Ground()
    film.items[film.items.index(film.board)] = board
    film.board = board
    for k in range(5):                                       # floodlight pools down the field
        pools.append((0.0, -800 + k * 3150, 4600, 3300, (250, 252, 246)))
    add(Lights(pools))

    # ============================================================ camera
    lightA = mid(bA)
    frame(0.0, *bA, rot=-0.10, light=lightA)
    frame(t1_hund, *sh(bA, 0.0, 15.0), rot=-0.07, k=1.008, light=lightA)
    frame(E(1) + 0.05, *sh(bA, 0.0, 35.0), rot=-0.04, k=1.016, light=lightA)
    frame(L(2) + 0.55, *bB, rot=0.05, light=mid(bB), strength=0.12)
    frame(E(2) + 0.02, *sh(bB, 0.0, 60.0), rot=0.03, k=1.01, light=mid(bB), strength=0.12)
    frame(L(3) + 0.4, *bC, rot=-0.05, light=mid(bC))
    frame(E(3) + 0.02, *sh(bC, 0.0, 20.0), rot=-0.03, k=1.01, light=mid(bC))
    frame(L(4) + 0.35, *bD, rot=0.04, light=mid(bD))
    frame(E(4) + 0.02, *sh(bD, 0.0, 10.0), rot=0.02, k=1.015, light=mid(bD))
    frame(L(5) + 0.4, *bE, rot=-0.04, light=mid(bE))
    frame(E(5) + 0.02, *sh(bE, 0.0, 20.0), rot=-0.02, k=1.01, light=mid(bE))
    frame(L(6) + 0.35, *bF6, rot=0.04, light=mid(bF6))
    frame(E(7) + 0.02, *sh(bF6, 0.0, 30.0), rot=0.03, k=1.01, light=mid(bF6))
    frame(L(8) + 0.35, *bF8, rot=-0.03, light=mid(bF8))
    frame(E(8) + 0.02, *sh(bF8, 0.0, 15.0), rot=-0.02, k=1.008, light=mid(bF8))
    frame(L(9) + 0.3, *bI9, rot=0.04, light=mid(bI9))
    frame(E(9) + 0.02, *sh(bI9, 0.0, 15.0), rot=0.03, k=1.01, light=mid(bI9))
    frame(L(10) + 0.3, *bI10, rot=-0.04, light=mid(bI10))
    frame(E(10) + 0.02, *sh(bI10, 0.0, 20.0), rot=-0.02, k=1.008, light=mid(bI10))
    frame(L(11) + 0.4, *bJ, rot=0.04, light=mid(bJ))
    t_go = E(11) + 0.08
    frame(t_go, *sh(bJ, 0.0, -20.0), rot=0.02, k=1.008, light=mid(bJ))
    t_A = E(12) + 0.15
    bG = (-2500, -700, 2500, 6400)
    frame((t_go + t_A) / 2, *bG, rot=-0.04, light=mid(bG), strength=0.14)
    frame(t_A, *bA, rot=-0.10, light=lightA)
    # away windows: a cluster is hidden until the camera comes, and fades once it has gone
    leave = dict(A=[(L(2) + 0.1, t_A - 0.6)],
                 B=[(-10.0, L(2) - 0.2), (L(3) + 0.1, None)],
                 C=[(-10.0, L(3) - 0.35), (L(4) + 0.1, None)],
                 D=[(-10.0, L(4) - 0.35), (L(5) + 0.15, None)],
                 E=[(-10.0, L(5) - 0.35), (L(6) + 0.15, None)],
                 F=[(-10.0, L(6) - 0.4), (L(9) + 0.1, None)],
                 I=[(-10.0, L(9) - 0.35), (L(11) - 0.1, None)],
                 J=[(-10.0, L(11) - 0.5), (t_go + 0.12, None)])
    for key, items in owners.items():
        for it in items:
            it.away = leave[key]
    ghost.away = [(-10.0, L(4) - 0.35), (L(5) + 0.15, None)]
    house.away = [(L(4) - 0.3, L(5) + 0.2)]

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
    film.cue("impact", t2_hund + 0.02, 0.08)
    film.cue("stamp", t3_six + 0.02, 0.16)
    film.cue("stamp", t5_price + 0.02, 0.14)
    film.cue("impact", t10_five + 0.02, 0.08)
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
    sprays = []
    for it in film.items:
        if isinstance(it, Type):
            for r in it.rows:
                if r.get("t") is not None and r["t"] > 0.2 and r.get("kind", "pw") not in ("v", "vi"):
                    sprays.append((r["t"], r.get("wdur", 0.32) if r.get("wipe") else 0.18, r["size"], bool(r.get("wipe"))))
    tags = [it.t_in for it in film.items if isinstance(it, (VTag, VLine)) and it.t_in > 0.2]
    for it in film.items:
        if isinstance(it, Type):
            for r in it.rows:
                if r.get("kind") in ("v", "vi") and r.get("t") is not None and r["t"] > 0.2:
                    tags.append(r["t"])
    chip_moves = []
    for ks in keys:
        for (t0_, x0_, y0_), (t1_, x1_, y1_) in zip(ks, ks[1:]):
            chip_moves.append(t1_ - 0.42)
    film._sound = dict(sections=(L(2), L(5), L(9), L(11)), t_A=t_A, sprays=sprays, tags=tags,
                       drops=[slipA.t_in, slipB.t_in], chip_drops=[ks[0][0] for ks in keys], chip_moves=chip_moves,
                       coin=(t7_win - 0.45, t7_win - 0.02), house_chip=(t8_house + 0.13, t8_house + 0.55),
                       grid=(t10_hund, t10_fifty + 0.35), chart=(t11_more - 0.05, t11_drift + 0.2),
                       subs=(t2_hund + 0.02, t3_six + 0.02, t5_price + 0.02, t10_five + 0.02),
                       chime=[t3_record + 0.02, t8_ten + 0.02], flashes=[t1_sixteen, t3_kept, t12_fl])
    film._hits = dict(t0=0.0, l1=E(1) - 0.05, l2=E(2) - 0.05, l3=E(3) - 0.05, l4=E(4) - 0.05, l5=E(5) - 0.05,
                      l6=E(6) - 0.05, l7=E(7) - 0.05, l8=E(8) - 0.05, l9=E(9) - 0.05, l10=E(10) - 0.05,
                      l11=E(11) - 0.05, glide=(t_go + t_A) / 2, loop=t_A, end=dur - 0.03)
    film._timing_report = T.report()
    return film
