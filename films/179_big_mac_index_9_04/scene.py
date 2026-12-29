"""179: BIG MAC INDEX: SAME BURGER, $9.04 VS $2.38. WHY?  Vertical Short (1080x1920) on this film's own world,
THE FLAT-TOP AFTER CLOSE: a burger joint's long black-steel griddle seen from above after closing, scraped clean,
under amber heat lamps; seasoned steel with brushed grain (the lamps streak along it), a chrome order rail with
guest-check tickets handwritten in pencil, white / amber / red / green grease-pencil words and figures on the steel
(wax streaks masked over the type), stylised burgers (no logo, no box, no wrapper art), patties seen from above, a
steel spatula. One real photo: a Big Mac (pointnshoot, CC BY 2.0, cropped to the burger) clipped to the rail as a
print in the hook. Type: Permanent Marker (figures), Barlow Condensed (labels), Kalam (pencil on tickets). Every
figure comes from facts.py and lands whole on its spoken word (before it: a dashed blank; never a rolling number).

  TRUE SCALE  1 patty = $1: four rows of patties dealt onto the steel, SWITZERLAND 9.04, US 6.22, INDIA 2.45 (golden
              chicken patties: the Maharaja Mac), INDONESIA 2.38 (the last patty of each row cut to its fraction by
              area, the rest a dashed outline). Line 10: one Swiss Big Mac ($9.04) = 3.8 Indonesian Big Macs, four
              burgers in a row, the fourth cut at 80%.
  Layout (x right, y down, world px; column 1 at X1, column 2 at X2):
      A   HOOK     the photo on the rail; SWITZERLAND $9.04 / INDONESIA $2.38; SAME BURGER. WHY?   (X1, top)  1, 2, 13
      B   INDEX    SINCE 1986 / THE ECONOMIST; two tickets CHF 7.30 -> $9.04, RP 43,000 -> $2.38   (X1)       3
      C   PATTIES  the four rows (true scale), +45% / -62% / cheapest / chicken, not beef            (X1, low)  4-7
      E8  LOGIC    a small burger; CHEAP BURGER = CURRENCY LOOKS UNDERVALUED?                         (X2, low)  8
      E9  COSTS    a burger lifts apart: RENT, POWER, WAGES, TRANSPORT, INGREDIENTS; wages, rent lower (X2)       9
      F   SWAP     one Swiss burger ($9.04) = 3.8 Indonesian Big Macs (true scale)                   (X2)       10
      G   LESSON   LOOK PAST THE RATE: ASK WHAT IT BUYS / SAME MONEY, DIFFERENT AMOUNTS              (X2, top)  11, 12
Camera: A (frame 0) -> B -> C (US row, Swiss row, then all four) -> whip right across the griddle to E8 -> up E9
-> up F -> up G -> a glide left into A; the last 0.5 s holds it frame by frame (handheld wobble cancelled), so the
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
from engine import SAMPLING, Film, Item, ease_in_out, ease_out_cubic, paint, partial_path, ramp  # noqa: E402

# ------------------------------------------------------------------ the look
BG = (16, 15, 14)                  # under everything
WAXW = (244, 240, 230)             # white grease pencil
WAXM = (186, 180, 168)             # quieter grease pencil
AMBER = (255, 186, 78)             # the accent: amber grease pencil (the heat lamps)
REDW = (246, 92, 70)               # red grease pencil (more expensive)
GRNW = (128, 220, 120)             # green grease pencil (cheaper)
GRAPH = (52, 58, 70)               # pencil on the tickets
REDP = (196, 44, 36)               # red pencil on the tickets
PRINTG = (34, 110, 70)             # the tickets' printed green
SHADOW = (6, 5, 4)
DIM = (8, 7, 6)                    # the spotlight's falloff

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.085, 0.632
LEFT_F, RIGHT_F = 0.068, 0.865
X1, X2 = 0.0, 5600.0
DUR = 43.0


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


def soft_shadow(c, res, r, a, rgb=SHADOW, grow=0.10, dx=0.0, dy=0.0):
    p = skia.Paint(AntiAlias=True)
    p.setAlphaf(max(0.0, min(1.0, a)))
    p.setColorFilter(skia.ColorFilters.Blend(col(rgb), skia.BlendMode.kSrcIn))
    g = max(r.width(), r.height()) * grow
    c.drawImageRect(tex(res, "rshadow", 256), r.makeOffset(dx, dy).makeOutset(g * 0.6, g), SAMPLING, p)


def round_shadow(c, res, x, y, rx, ry, a):
    p = skia.Paint(AntiAlias=True)
    p.setAlphaf(max(0.0, min(1.0, a)))
    p.setColorFilter(skia.ColorFilters.Blend(col(SHADOW), skia.BlendMode.kSrcIn))
    c.drawImageRect(tex(res, "shadow", 128), skia.Rect.MakeLTRB(x - rx, y - ry, x + rx, y + ry), SAMPLING, p)


def wax_mask(c, res, r, size):
    """Inside a saveLayer: wax streaks (alpha) over what was drawn in rect r (kDstIn)."""
    mp = skia.Paint()
    mp.setBlendMode(skia.BlendMode.kDstIn)
    tile_rect(c, tex(res, "wax", 512), r, max(260.0, size * 1.7), mp, ox=137.0, oy=59.0, pad=pad_px(res))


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


# ------------------------------------------------------------------ the griddle
def ground(c, res, v):
    c.drawRect(v, paint(BG, 1.0))
    tile_rect(c, tex(res, "steel", 1024), v, BOARD.STEEL_TILE, None, ox=-410.0, oy=-260.0, pad=pad_px(res))


class Griddle(Item):
    """The flat-top: seasoned steel everywhere; under each heat lamp the light streaks sideways along the brushed
    grain (an anisotropic highlight), and a plate seam runs across between the rows of clusters."""
    z = -100

    def __init__(self, glints, seams):
        super().__init__(-5.0, None, None, False)
        self.glints, self.seams = glints, seams

    def draw(self, c, res, t):
        v = res.view
        ground(c, res, v)
        for y in self.seams:
            if v.top() - 60 < y < v.bottom() + 60:
                c.drawRect(skia.Rect.MakeLTRB(v.left(), y - 7, v.right(), y + 7), paint((6, 5, 5), 0.85))
                c.drawRect(skia.Rect.MakeLTRB(v.left(), y + 7, v.right(), y + 12), paint((120, 112, 104), 0.25))
        for (x, y, rx, ry, a) in self.glints:
            if x + rx * 2.6 < v.left() or x - rx * 2.6 > v.right() or y + ry * 1.2 < v.top() or y - ry * 1.2 > v.bottom():
                continue
            c.save()
            c.translate(x, y)
            c.scale(2.6, 0.38)
            p = rad(0, 0, rx, [(255, 196, 120, int(70 * a)), (255, 170, 90, int(26 * a)), (255, 150, 70, 0)],
                    [0.0, 0.45, 1.0])
            p.setBlendMode(skia.BlendMode.kScreen)
            c.drawRect(skia.Rect.MakeLTRB(-rx, -rx, rx, rx), p)
            c.restore()


# ------------------------------------------------------------------ type
KIND = {"wax": WAXW, "waxm": WAXM, "waxa": AMBER, "waxr": REDW, "waxg": GRNW, "pencil": GRAPH, "pencilr": REDP,
        "print": PRINTG}
FONT = {"wax": "lab", "waxm": "labs", "waxa": "lab", "waxr": "lab", "waxg": "lab", "pencil": "tick",
        "pencilr": "tick", "print": "labx"}
ON_STEEL = ("wax", "waxm", "waxa", "waxr", "waxg")


def draw_row(c, res, row, x, y, a, t):
    """One line of type. t (lands): before it nothing (or ph: a dashed blank); never a rolling number. wipe: words
    are written on from the left (grease pencil, pencil); figures (no wipe) land whole, a hair large, settling.
    t_off fades a row out; t_back brings the placeholder back (the loop); glint=t: the lamp catches it."""
    text, size = row["text"], row["size"]
    kind = row.get("kind", "wax")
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
        if row.get("ph"):
            gp = paint(WAXM if kind in ON_STEEL else GRAPH, 0.45 * a, stroke=max(8.0, size * 0.04))
            gp.setPathEffect(skia.DashPathEffect.Make([size * 0.17, size * 0.12], 0.0))
            c.drawLine(x0, y + size * 0.04, x0 + w, y + size * 0.04, gp)
        return
    u = 1.0 if tl is None else ease_out_cubic(ramp(t, tl, 0.12))
    if row.get("t_off") is not None:
        u *= 1 - ramp(t, row["t_off"], 0.25)
    aa = a * u
    if aa <= 0.01:
        return
    rgb = row.get("rgb") or KIND[kind]
    r = skia.Rect.MakeLTRB(x0 - size * 0.25, y - size * 1.15, x0 + w + size * 0.25, y + size * 0.4)
    c.save()
    wipe = row.get("wipe") and tl is not None and t < tl + row.get("wdur", 0.32)
    if wipe:                                               # written on, left to right, a soft leading edge
        k = ease_in_out(ramp(t, tl, row.get("wdur", 0.32)))
        xe = x0 - size * 0.2 + (w + size * 0.6) * k
        c.clipRect(skia.Rect.MakeLTRB(r.left(), r.top(), xe, r.bottom()))
        aa = a
    elif tl is not None and t < tl + 0.2:                  # landed: a hair large, settling
        k = 1.0 + 0.07 * (1 - ramp(t, tl, 0.2))
        cy_ = y - size * 0.36
        cx_ = x0 + w / 2
        c.translate(cx_, cy_)
        c.scale(k, k)
        c.translate(-cx_, -cy_)
    if kind in ON_STEEL:
        c.saveLayer(r, None)
        if kind in ("waxa", "waxr", "waxg") and size > 300:            # the lamp's warmth bleeds round bright wax
            dtext(c, res, text, x, y, size, font, paint(rgb, 0.22 * aa, blur=size * 0.05), track, align)
        dtext(c, res, text, x, y, size, font, paint(rgb, 0.97 * aa), track, align)
        wax_mask(c, res, r, size)
        c.restore()
        g_t = row.get("glint")
        if g_t is not None and g_t <= t < g_t + 0.9:       # the heat lamp catches the wax
            g = ramp(t, g_t, 0.9)
            gx = x0 - w * 0.2 + (w * 1.4) * g
            gp = lin(gx - size * 0.9, y - size, gx + size * 0.9, y, [(255, 255, 255, 0), (255, 250, 230, int(200 * aa)),
                                                                     (255, 255, 255, 0)])
            c.saveLayer(r, None)
            dtext(c, res, text, x, y, size, font, paint((255, 255, 255), 1.0), track, align)
            gp.setBlendMode(skia.BlendMode.kSrcIn)
            c.drawRect(r, gp)
            c.restore()
    else:                                                  # pencil / print on paper
        dtext(c, res, text, x, y, size, font, paint(rgb, 0.93 * aa), track, align)
    c.restore()


class Type(It):
    """Rows of type. (x, y) = the anchor; rows: dict(text, dy, size, kind, t, ph, wipe, max_w, dx, align, t_off,
    t_back, glint)."""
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


# ------------------------------------------------------------------ the order rail, tickets, the photo
class Rail(It):
    """A chrome order rail screwed above the griddle: a round bar in a channel, end brackets, its shadow."""
    z = 60

    def __init__(self, x0, x1, y, t_in=-5.0, h=110.0):
        super().__init__(t_in, None, None, False)
        self.x0, self.x1, self.y, self.h = x0, x1, y, h

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 400, self.y - 400, self.x1 + 400, self.y + 400)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.2)
        if a <= 0.01:
            return
        h = self.h
        r = skia.Rect.MakeLTRB(self.x0, self.y - h / 2, self.x1, self.y + h / 2)
        soft_shadow(c, res, r, 0.8 * a, grow=0.02, dx=20, dy=60)
        c.drawRect(r, lin(0, r.top(), 0, r.bottom(), [(70, 72, 76, int(255 * a)), (236, 238, 242, int(255 * a)),
                                                      (150, 152, 158, int(255 * a)), (206, 208, 214, int(255 * a)),
                                                      (56, 58, 62, int(255 * a))], [0.0, 0.28, 0.55, 0.72, 1.0]))
        c.drawRect(skia.Rect.MakeLTRB(self.x0, self.y - h * 0.30, self.x1, self.y - h * 0.20),
                   paint((255, 255, 255), 0.55 * a))
        for xe in (self.x0, self.x1):                      # end brackets with a screw
            b = skia.Rect.MakeLTRB(xe - 70, self.y - h * 0.85, xe + 70, self.y + h * 0.85)
            c.drawRoundRect(b, 18, 18, lin(xe - 70, 0, xe + 70, 0, [(90, 92, 96, int(255 * a)), (210, 212, 216, int(255 * a)),
                                                                    (80, 82, 86, int(255 * a))]))
            c.drawCircle(xe, self.y, 22, paint((40, 40, 42), 0.9 * a))
            c.drawLine(xe - 14, self.y - 14, xe + 14, self.y + 14, paint((170, 170, 176), 0.8 * a, stroke=5))


class Ticket(It):
    """A guest-check order ticket hanging from the rail (its top tucked under the bar): green-white paper, a printed
    ORDER band, faint green rules, handwritten rows in pencil. slide: it slides in along the rail from dx."""
    z = 40

    def __init__(self, cx, top, w, h, rows, t_in=-5.0, rot=0.0, slide=700.0, seed=1):
        super().__init__(t_in, None, None, True)
        self.cx, self.top, self.w, self.h, self.rows, self.rot, self.slide, self.seed = cx, top, w, h, rows, rot, slide, seed

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.cx - self.w / 2 - abs(self.slide) - 400, self.top - 400,
                                  self.cx + self.w / 2 + 400, self.top + self.h + 500)

    def cues(self):
        return [("slide", self.t_in, 0.35, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        a = self.fade(t)
        if self.t_in > -1:
            u = ease_out_cubic(ramp(t, self.t_in, 0.35))
            a *= min(1.0, u * 2.5)
        else:
            u = 1.0
        if a <= 0.01:
            return
        dx = self.slide * (1 - u)
        w, h = self.w, self.h
        c.save()
        c.translate(self.cx + dx, self.top)
        c.rotate(self.rot * (0.4 + 0.6 * u))
        r = skia.Rect.MakeLTRB(-w / 2, 0, w / 2, h)
        soft_shadow(c, res, r, 0.75 * a, grow=0.03, dx=40, dy=60)
        c.save()
        c.clipRect(r)
        tp = skia.Paint()
        tp.setAlphaf(a)
        tile_rect(c, tex(res, "check", 512), r, BOARD.PAPER_TILE, tp, ox=211.0 * self.seed, oy=97.0 * self.seed,
                  pad=pad_px(res))
        c.drawRect(r, lin(0, 0, 0, h, [(0, 0, 0, int(30 * a)), (0, 0, 0, 0), (0, 0, 0, int(22 * a))], [0.0, 0.2, 1.0]))
        band = skia.Rect.MakeLTRB(-w / 2, 150, w / 2, 330)
        c.drawRect(band, paint(PRINTG, 0.88 * a))
        dtext(c, res, "ORDER", 0, 290, 150, "labx", paint((236, 242, 228), 0.95 * a), 0.18, "center")
        rp = paint(PRINTG, 0.30 * a, stroke=5)
        y = 520.0
        while y < h - 80:
            c.drawLine(-w / 2 + 60, y, w / 2 - 60, y, rp)
            y += 250
        c.drawLine(-w / 2 + 230, 360, -w / 2 + 230, h - 40, paint((200, 60, 60), 0.25 * a, stroke=4))
        c.restore()
        for row in self.rows:
            draw_row(c, res, row, row.get("dx", 0.0), row["dy"], a, t)
        c.restore()


class Photo(It):
    """A photo print clipped to the rail: a white border with a deeper bottom margin (its credit in pencil)."""
    z = 38

    def __init__(self, key, cx, top, w, aspect, credit, t_in=-5.0, rot=0.0):
        super().__init__(t_in, None, None, False)
        self.key, self.cx, self.top, self.w, self.aspect, self.credit, self.rot = key, cx, top, w, aspect, credit, rot
        self.b, self.bb = 60.0, 230.0

    def outer(self):
        return self.w + 2 * self.b, self.w / self.aspect + self.b + self.bb

    def bounds(self, res):
        W, H = self.outer()
        return skia.Rect.MakeLTRB(self.cx - W / 2 - 400, self.top - 400, self.cx + W / 2 + 400, self.top + H + 400)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.2)
        if a <= 0.01:
            return
        W, H = self.outer()
        c.save()
        c.translate(self.cx, self.top)
        c.rotate(self.rot)
        r = skia.Rect.MakeLTRB(-W / 2, 0, W / 2, H)
        soft_shadow(c, res, r, 0.85 * a, grow=0.03, dx=46, dy=70)
        c.drawRect(r, paint((246, 243, 236), a))
        img = tex(res, f"photo_{self.key}", 1400, path=res.prep / "photos" / f"{self.key}.jpg")
        ir = skia.Rect.MakeLTRB(-self.w / 2, self.b, self.w / 2, self.b + self.w / self.aspect)
        p = skia.Paint(AntiAlias=True)
        p.setAlphaf(a)
        c.drawImageRect(img, ir, SAMPLING, p)
        c.drawRect(ir, paint((0, 0, 0), 0.25 * a, stroke=3))
        dtext(c, res, self.credit, W / 2 - self.b - 10, H - 75, 150, "tick", paint(GRAPH, 0.85 * a), 0.0, "right")
        c.restore()


class Img(It):
    """A prepared image (spatula) lying on the steel with a soft shadow."""
    z = 35

    def __init__(self, name, cx, cy, w, aspect, t_in=-5.0, rot=0.0, z=None, shadow=0.8):
        super().__init__(t_in, None, z, False)
        self.name, self.cx, self.cy, self.w, self.aspect, self.rot, self.sh = name, cx, cy, w, aspect, rot, shadow

    def bounds(self, res):
        r = max(self.w, self.w / self.aspect) * 0.8 + 600
        return skia.Rect.MakeLTRB(self.cx - r, self.cy - r, self.cx + r, self.cy + r)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.25)
        if a <= 0.01:
            return
        w, h = self.w, self.w / self.aspect
        c.save()
        c.translate(self.cx, self.cy)
        c.rotate(self.rot)
        r = skia.Rect.MakeLTRB(-w / 2, -h / 2, w / 2, h / 2)
        soft_shadow(c, res, r, self.sh * a, grow=0.05, dx=40, dy=55)
        p = skia.Paint(AntiAlias=True)
        p.setAlphaf(a)
        c.drawImageRect(tex(res, self.name, 1700), r, SAMPLING, p)
        c.restore()


# ------------------------------------------------------------------ burgers and patties
# the layers of the stylised double burger, top down: (image, its width in image px, its height, its top in the
# stacked burger, in image px of a 1400-px-wide burger)
LAYERS = [("bun_top", 1400, 600, 0), ("lettuce", 1480, 190, 520), ("cheese", 1440, 170, 600),
          ("patty_s", 1380, 250, 610), ("bun_mid", 1360, 170, 800), ("lettuce", 1480, 190, 900),
          ("patty_s", 1380, 250, 960), ("bun_bot", 1390, 300, 1130)]
STACK_H = 1400.0                   # image px from the bun's top to the bottom bun's bottom (a 1400-px-wide burger)


class Burger(It):
    """A stylised double burger seen from the side (no logo). (cx, top) = the top of its bun, w = its width.
    pop=True: it drops in at t_in. explode=(t0, dur, gap): the layers lift apart (the bottom bun stays). cut=(f,
    t): from t only the left f of it is there (a clean knife line), the rest a dashed outline."""
    z = 34

    def __init__(self, cx, top, w, t_in=-5.0, pop=True, explode=None, cut=None, shadow=0.8, z=None, ghost=None):
        super().__init__(min(t_in, ghost) if ghost is not None else t_in, None, z, False)
        self.cx, self.top, self.w, self.pop, self.explode, self.cut, self.sh = cx, top, w, pop, explode, cut, shadow
        self.k = w / 1400.0
        self.t_pop, self.ghost = t_in, ghost

    def outline(self):
        """The burger's silhouette: a domed bun on a straight stack with rounded feet."""
        k, H = self.k, self.height()
        x0, x1, y0 = self.cx - self.w / 2 + 20 * k, self.cx + self.w / 2 - 20 * k, self.top + 30 * k
        p = skia.Path()
        p.moveTo(x0, y0 + 520 * k)
        p.cubicTo(x0, y0 + 120 * k, self.cx - 370 * k, y0, self.cx, y0)
        p.cubicTo(self.cx + 370 * k, y0, x1, y0 + 120 * k, x1, y0 + 520 * k)
        p.lineTo(x1, self.top + H - 160 * k)
        p.quadTo(x1, self.top + H - 20 * k, x1 - 160 * k, self.top + H - 20 * k)
        p.lineTo(x0 + 160 * k, self.top + H - 20 * k)
        p.quadTo(x0, self.top + H - 20 * k, x0, self.top + H - 160 * k)
        p.close()
        return p

    def height(self):
        return STACK_H * self.k

    def lift(self, i, t):
        """World px layer i (0 = the top bun) is lifted at time t."""
        if not self.explode:
            return 0.0
        t0, d, gap = self.explode
        u = ease_in_out(ramp(t, t0, d))
        return u * gap * (len(LAYERS) - 1 - i)

    def layer_mid(self, i, t):
        name, iw, ih, top = LAYERS[i]
        mids = {"bun_top": 0.55, "lettuce": 0.45, "cheese": 0.4, "patty_s": 0.5, "bun_mid": 0.5, "bun_bot": 0.5}
        return self.top + (top + ih * mids[name]) * self.k - self.lift(i, t)

    def bounds(self, res):
        g = self.explode[2] * len(LAYERS) if self.explode else 0
        return skia.Rect.MakeLTRB(self.cx - self.w - 500, self.top - g - 600, self.cx + self.w + 500,
                                  self.top + self.height() + 600)

    def draw(self, c, res, t):
        a = self.fade(t)
        if self.ghost is not None and t < self.t_pop:      # an empty slot: a dashed grease-pencil outline
            g = a * ramp(t, self.ghost, 0.3) * 0.5
            if g > 0.01:
                gp = paint(WAXM, g, stroke=14 * self.k)
                gp.setPathEffect(skia.DashPathEffect.Make([50 * self.k, 36 * self.k], 0.0))
                c.drawPath(self.outline(), gp)
            return
        if self.pop and self.t_pop > -1:
            u = ease_out_cubic(ramp(t, self.t_pop, 0.3))
            a *= min(1.0, u * 2.0)
            drop = (1 - u) * 260 * self.k
        else:
            drop = 0.0
        if a <= 0.01:
            return
        k = self.k
        H = self.height()
        cut_f = None
        if self.cut and t >= self.cut[1]:
            cut_f = self.cut[0]
        c.save()
        c.translate(0, -drop)
        # the contact shadow on the steel
        round_shadow(c, res, self.cx + 30 * k, self.top + H - 10 * k + drop, self.w * 0.62, 140 * k, 0.85 * self.sh * a)
        x_cut = self.cx - self.w / 2 + self.w * cut_f if cut_f is not None else None
        if x_cut is not None:
            c.save()
            c.clipRect(skia.Rect.MakeLTRB(self.cx - self.w, self.top - 4000, x_cut, self.top + H + 400))
        p = skia.Paint(AntiAlias=True)
        p.setAlphaf(a)
        for i in range(len(LAYERS) - 1, -1, -1):                        # bottom up: each layer over the one below
            name, iw, ih, top = LAYERS[i]
            y = self.top + top * k - self.lift(i, t)
            ww = iw * k
            r = skia.Rect.MakeLTRB(self.cx - ww / 2, y, self.cx + ww / 2, y + ih * k)
            if self.explode and self.lift(i, t) > 1:
                round_shadow(c, res, self.cx + 40 * k, y + ih * k + 60 * k, ww * 0.5, 60 * k,
                             0.35 * a * min(1, self.lift(i, t) / 200))
            c.drawImageRect(tex(res, name, 1480), r, SAMPLING, p)
        if x_cut is not None:
            c.restore()
            # the knife line, and a dashed outline of the part that is not there
            c.drawLine(x_cut, self.top + 40 * k, x_cut, self.top + H - 20 * k, paint((250, 236, 210), 0.9 * a, stroke=10 * k))
            gp = paint(WAXM, 0.55 * a, stroke=12 * k)
            gp.setPathEffect(skia.DashPathEffect.Make([46 * k, 34 * k], 0.0))
            pth = skia.Path()
            x1 = self.cx + self.w / 2
            pth.moveTo(x_cut, self.top + 30 * k)
            pth.lineTo(x1 - 120 * k, self.top + 60 * k)
            pth.quadTo(x1, self.top + 140 * k, x1, self.top + 420 * k)
            pth.lineTo(x1, H * 0.92 + self.top)
            pth.quadTo(x1, self.top + H, x1 - 160 * k, self.top + H)
            pth.lineTo(x_cut, self.top + H)
            c.drawPath(pth, gp)
        c.restore()


def chord_x(f, r):
    """x (from the centre) of a vertical cut that keeps the left share f of a circle's AREA."""
    lo, hi = -r, r
    for _ in range(60):
        m = (lo + hi) / 2
        seg = r * r * math.acos(max(-1.0, min(1.0, m / r))) - m * math.sqrt(max(0.0, r * r - m * m))
        left = math.pi * r * r - seg
        if left / (math.pi * r * r) < f:
            lo = m
        else:
            hi = m
    return (lo + hi) / 2


class PattyRow(It):
    """TRUE SCALE, 1 patty = $1: value patties dealt onto the steel from the left between t0 and t1 (each drops, a
    ring of fat sizzles round it); the last one cut to its fraction by area, the rest a dashed outline."""
    z = 32

    def __init__(self, x0, cy, value, t0, t1, d=380.0, pitch=395.0, kind="patty", seed=1):
        super().__init__(t0 - 0.05, None, None, False)
        self.x0, self.cy, self.v, self.t0, self.t1, self.d, self.pitch, self.kind, self.seed = \
            x0, cy, float(value), t0, t1, d, pitch, kind, seed
        self.n_full = int(math.floor(self.v + 1e-9))
        self.frac = self.v - self.n_full
        self.n = self.n_full + (1 if self.frac > 1e-6 else 0)

    def cx(self, i):
        return self.x0 + self.d / 2 + i * self.pitch

    def land(self, i):
        return self.t0 + (self.t1 - self.t0) * i / max(1, self.n - 1)

    def right(self):
        i = self.n - 1
        if self.frac > 1e-6:
            return self.cx(i) + chord_x(self.frac, self.d / 2)
        return self.cx(i) + self.d / 2

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 500, self.cy - self.d - 500, self.x0 + self.n * self.pitch + 500,
                                  self.cy + self.d + 500)

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        img = tex(res, self.kind, 512)
        r0 = self.d / 2
        for i in range(self.n):
            tl = self.land(i)
            u = ramp(t, tl, 0.16)
            if u <= 0:
                continue
            e = ease_out_cubic(u)
            s = 1.22 - 0.22 * e
            aa = a * min(1.0, u * 3)
            x, y = self.cx(i) + jit(self.seed, i) * 10, self.cy + jit(self.seed + 3, i) * 10
            rot = jit(self.seed + 7, i) * 40
            round_shadow(c, res, x + 22 + 30 * (1 - e), y + 30 + 40 * (1 - e), r0 * 1.18 * s, r0 * 1.12 * s, 0.9 * aa)
            last = (i == self.n - 1 and self.frac > 1e-6)
            c.save()
            if last:
                xc = self.cx(i) + chord_x(self.frac, r0)
                c.clipRect(skia.Rect.MakeLTRB(x - r0 * 2, y - r0 * 2, xc, y + r0 * 2))
            c.translate(x, y)
            c.rotate(rot)
            c.scale(s, s)
            p = skia.Paint(AntiAlias=True)
            p.setAlphaf(aa)
            c.drawImageRect(img, skia.Rect.MakeLTRB(-r0 * 1.163, -r0 * 1.163, r0 * 1.163, r0 * 1.163), SAMPLING, p)
            c.restore()
            if last:
                xc = self.cx(i) + chord_x(self.frac, r0)
                hh = math.sqrt(max(0.0, r0 * r0 - (xc - x) ** 2))
                cut_rgb = (160, 96, 78) if self.kind == "patty" else (246, 232, 200)
                c.drawLine(xc, y - hh * 0.96, xc, y + hh * 0.96, paint(cut_rgb, 0.95 * aa, stroke=12))
                gp = paint(WAXM, 0.5 * aa, stroke=8)
                gp.setPathEffect(skia.DashPathEffect.Make([30.0, 24.0], 0.0))
                ang = math.degrees(math.acos(max(-1.0, min(1.0, (xc - x) / r0))))
                pth = skia.Path()
                pth.addArc(skia.Rect.MakeLTRB(x - r0, y - r0, x + r0, y + r0), -ang, 2 * ang)
                c.drawPath(pth, gp)
            if t < tl + 0.7:                                 # the fat sizzles round it
                g = ramp(t, tl + 0.05, 0.65)
                if g > 0:
                    for k in range(14):
                        ang = 2 * math.pi * (k + 0.3 * jit(self.seed + i, k)) / 14
                        rr = r0 * (1.04 + 0.10 * g + 0.04 * jit(self.seed + 11, k + i))
                        c.drawCircle(x + rr * math.cos(ang), y + rr * math.sin(ang), 9 + 6 * (1 - g),
                                     paint((255, 236, 200), 0.6 * aa * (1 - g)))


class Lane(It):
    """An empty lane on the steel where a row of patties will go: a faint dashed grease-pencil line, gone once the
    row has been dealt (until = its PattyRow)."""
    z = 31

    def __init__(self, x0, x1, y, t_in, until=None):
        super().__init__(t_in, None, None, False)
        self.x0, self.x1, self.y, self.until = x0, x1, y, until

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.y - 300, self.x1 + 300, self.y + 300)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3) * 0.32
        if self.until is not None:
            a *= 1 - ramp(t, self.until.t1, 0.3)
        if a <= 0.01:
            return
        gp = paint(WAXM, a, stroke=12)
        gp.setPathEffect(skia.DashPathEffect.Make([60.0, 46.0], 0.0))
        c.drawLine(self.x0, self.y, self.x1, self.y, gp)
        for x in (self.x0, self.x1):
            c.drawLine(x, self.y - 70, x, self.y + 70, paint(WAXM, a, stroke=12))


class Mark(It):
    """A grease-pencil mark drawn over dur: 'underline', 'ring', 'box', 'arrow' (to x+w, y+h), 'down' (a short arrow
    pointing down), 'leader' (a thin line from (x, y) to (x+w, y+h)). t_back: gone again (the loop)."""
    z = 75

    def __init__(self, kind, x, y, w, h, t_in, dur=0.35, width=22.0, rgb=WAXW, seed=1, t_out=None, t_back=None,
                 alpha=0.95):
        super().__init__(t_in, t_out, None, True)
        self.kind, self.x, self.y, self.w, self.h, self.dur, self.width, self.rgb = kind, x, y, w, h, dur, width, rgb
        self.seed, self.t_back, self.alpha = seed, t_back, alpha

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - abs(self.w) - 400, self.y - abs(self.h) - 400, self.x + abs(self.w) + 400,
                                  self.y + abs(self.h) + 400)

    def cues(self):
        return []                                          # make_score.py: grease-pencil squeaks

    def paths(self):
        x, y, w, h = self.x, self.y, self.w, self.h
        out = []
        p = skia.Path()
        if self.kind == "underline":
            p.moveTo(x - w / 2, y + 8)
            p.cubicTo(x - w / 6, y - 10, x + w / 6, y + 16, x + w / 2, y - 6)
            out.append(p)
        elif self.kind == "ring":
            N = 48
            for k in range(N + 7):
                ang = 2 * math.pi * k / N - 2.2
                rx, ry = w / 2 * (1 + 0.03 * math.sin(k * 0.7)), h / 2 * (1 + 0.04 * math.cos(k * 0.5))
                rr = 1 + 0.04 * k / N
                px_, py_ = x + rx * rr * math.cos(ang), y + ry * rr * math.sin(ang)
                p.moveTo(px_, py_) if k == 0 else p.lineTo(px_, py_)
            out.append(p)
        elif self.kind == "box":
            pts = [(x - w / 2 - 20, y - h / 2 + 10), (x + w / 2 + 10, y - h / 2 - 12), (x + w / 2 - 6, y + h / 2 + 14),
                   (x - w / 2 + 8, y + h / 2 - 6), (x - w / 2 - 12, y - h / 2 - 30)]
            p.moveTo(*pts[0])
            for q in pts[1:]:
                p.lineTo(*q)
            out.append(p)
        elif self.kind in ("arrow", "down"):
            if self.kind == "down":
                x1, y1 = x, y + h
            else:
                x1, y1 = x + w, y + h
            p.moveTo(x, y)
            p.quadTo((x + x1) / 2 + (y1 - y) * 0.06, (y + y1) / 2, x1, y1)
            out.append(p)
            ang = math.atan2(y1 - y, x1 - x)
            hl = max(90.0, self.width * 5.5)
            for s in (-1, 1):
                q = skia.Path()
                q.moveTo(x1, y1)
                q.lineTo(x1 - hl * math.cos(ang + s * 0.5), y1 - hl * math.sin(ang + s * 0.5))
                out.append(q)
        else:                                              # leader
            p.moveTo(x, y)
            p.lineTo(x + w, y + h)
            out.append(p)
        return out

    def draw(self, c, res, t):
        if self.t_back is not None and t >= self.t_back:
            return
        a = self.fade(t) * self.alpha
        u = ramp(t, self.t_in, self.dur)
        if u <= 0 or a <= 0.01:
            return
        paths = self.paths()
        b = self.bounds(res)
        c.saveLayer(b, None)
        for j, p in enumerate(paths):
            k = u if j == 0 else ramp(u, 0.75, 0.25)
            if k <= 0:
                continue
            pp = paint(self.rgb, a, stroke=self.width)
            pp.setStrokeCap(skia.Paint.kRound_Cap)
            pp.setStrokeJoin(skia.Paint.kRound_Join)
            c.drawPath(partial_path(p, k) if k < 1 else p, pp)
        wax_mask(c, res, b, self.width * 14)
        c.restore()


# ------------------------------------------------------------------ the light, the bands, the fixed lines
class Lamp(Item):
    """Heat lamps after closing: everything multiplied down to a warm dark, lifted back in a soft amber pool under
    each lamp."""
    z = 88

    def __init__(self, pools):
        super().__init__(-5.0, None, None, False)
        self.pools = pools

    def draw(self, c, res, t):
        v = res.view
        lp_ = skia.Paint()
        lp_.setBlendMode(skia.BlendMode.kMultiply)
        c.saveLayer(v, lp_)
        base = (118, 100, 90)
        c.drawRect(v, paint(base))
        for (x, y, rx, ry, warm) in self.pools:
            if x + rx * 1.4 < v.left() or x - rx * 1.4 > v.right() or y + ry * 1.4 < v.top() or y - ry * 1.4 > v.bottom():
                continue
            c.save()
            c.translate(x, y)
            c.scale(rx / ry, 1.0)
            p = rad(-ry * 0.06, -ry * 0.12, ry * 1.35, [warm, mix(warm, (240, 214, 190), 0.45), base + (0,)],
                    [0.0, 0.58, 1.0])
            p.setBlendMode(skia.BlendMode.kLighten)
            c.drawRect(skia.Rect.MakeLTRB(-ry * 1.4, -ry * 1.4, ry * 1.4, ry * 1.4), p)
            c.restore()
        c.restore()


class Band(Item):
    """Bottom: from y down, the plain steel in deep shade (opaque: nothing behind the captions).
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
            mp = paint((84, 72, 66), 1.0)
            mp.setBlendMode(skia.BlendMode.kMultiply)
            c.drawRect(r, mp)
            c.drawRect(r, lin(0, y0, 0, Hh, [(0, 0, 0, 70), (0, 0, 0, 120), (0, 0, 0, 160)], [0.0, 0.4, 1.0]))
        else:
            c.drawRect(r, lin(0, 0, 0, y0, [(0, 0, 0, 80), (0, 0, 0, 20)]))
        mk = lin(0, y0, 0, y1, [(0, 0, 0, 0), (0, 0, 0, 255)])
        mk.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(skia.Rect.MakeLTRB(0, min(y0, y1), W, max(y0, y1)), mk)
        c.restore()
        c.restore()


class Disclaimer(Item):
    """The fixed lines just under the scene, all film long, in light type on the shaded steel."""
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
            dtext(c, res, s, x, y, fs, "labs", paint((236, 230, 218), 0.95), 0.02, "center")
        c.restore()


ASPECT = {"spatula": 560 / 1700}


# ------------------------------------------------------------------ the film
def build_film(doc):
    global DUR
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    DUR = dur
    BOARD.make()
    look = dict(board="charcoal.png", bg=BG, grade=(1.03, 1.0, 0.96), grain=0.016, glow=0.14, vignette=0.32,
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
    t1_nine, t1_swiss = W(1, "Nine"), W(1, "Switzerland")
    t2_two, t2_indo, t2_same, t2_mac = W(2, "Two"), W(2, "Indonesia"), W(2, "same"), W(2, "Mac")
    t3_since, t3_nineteen, t3_econ, t3_priced = W(3, "Since"), W(3, "nineteen"), W(3, "Economist"), W(3, "priced")
    t3_world, t3_exch, t3_rates = W(3, "worldwide"), W(3, "exchange"), W(3, "rates")
    t4_july, t4_cost, t4_six, t4_us = W(4, "July"), W(4, "cost"), W(4, "six", 1), W(4, "US")
    t5_swiss, t5_forty, t5_more = W(5, "Switzerland"), W(5, "forty-five"), W(5, "more")
    t6_indo, t6_cheap, t6_sixty, t6_less = W(6, "Indonesia"), W(6, "cheapest"), W(6, "sixty-two"), W(6, "less")
    t7_india, t7_chicken, t7_maha, t7_two = W(7, "India's"), W(7, "chicken"), W(7, "Maharaja"), W(7, "two")
    t8_cheap, t8_burger, t8_curr, t8_under = W(8, "cheap"), W(8, "burger"), W(8, "currency"), W(8, "undervalued")
    t9_wages, t9_rents, t9_lower, t9_keeps = W(9, "wages"), W(9, "rents"), W(9, "lower"), W(9, "keeps")
    t10_swap, t10_nine, t10_rup, t10_buys = W(10, "Swap"), W(10, "nine"), W(10, "rupiah"), W(10, "buys")
    t10_almost, t10_four = W(10, "almost"), W(10, "four", 1)
    t11_exch, t11_not, t11_story = W(11, "exchange"), W(11, "not"), W(11, "story")
    t12_same, t12_money, t12_diff, t12_amounts = W(12, "same"), W(12, "money"), W(12, "different"), W(12, "amounts")

    pools, glints = [], []
    owners = {}

    def own_since(key, mark):
        done = {id(i) for v in owners.values() for i in v}
        for it in film.items[mark:]:
            if isinstance(it, It) and id(it) not in done:
                owners.setdefault(key, []).append(it)

    # ============================================================ A HOOK (frame 0; lines 1-2; the loop)
    mark = len(film.items)
    A = 0.0
    t_resetA = L(5)                                          # A is away: its line-2 mark quietly resets
    add(Rail(X1 - 1900, X1 + 1900, A + 380))
    ph_w = 2600.0
    add(Photo("P01", X1, A + 330, ph_w, 727 / 512, F.A_PHOTO, rot=-1.0))
    XL_, XR_ = X1 - 960, X1 + 960
    add(Type(X1, A, [
        dict(text=F.A_KICK, dy=200, size=200, kind="waxm", track=0.08, max_w=3600),
        dict(text=F.A_CH_NAME, dx=XL_ - X1, dy=2860, size=240, kind="wax", track=0.05, max_w=1500),
        dict(text="VS", dy=2860, size=190, kind="waxm", track=0.1),
        dict(text=F.A_ID_NAME, dx=XR_ - X1, dy=2860, size=240, kind="wax", track=0.05, max_w=1500),
        dict(text=F.A_CH, dx=XL_ - X1, dy=3520, size=640, kind="waxa", font="fig", max_w=1650, glint=t1_nine),
        dict(text=F.A_ID, dx=XR_ - X1, dy=3520, size=640, kind="waxa", font="fig", max_w=1650, glint=t2_two),
        dict(text=F.A_SAME, dy=4110, size=500, kind="wax", track=0.02, max_w=3700),
        dict(text=F.A_Q, dy=4740, size=640, kind="waxa", track=0.02),
        dict(text=F.A_SRC, dy=5000, size=165, kind="waxm", track=0.06, max_w=3600),
    ]))
    wsame = mw(F.A_SAME, 500, "lab", 0.02)
    add(Mark("ring", X1, A + 3940, wsame + 260, 560, t2_same - 0.1, dur=0.45, width=26, rgb=AMBER, t_back=t_resetA))
    bA = (X1 - 1980, A - 40, X1 + 1980, A + 5080)
    pools.append((X1, A + 1500, 2600, 2300, (255, 236, 212)))
    pools.append((X1, A + 4000, 2600, 1900, (255, 232, 204)))
    glints += [(X1 - 300, A + 2900, 1500, 1500, 1.0), (X1 + 500, A + 4300, 1300, 1300, 0.8)]
    own_since("A", mark)

    # ============================================================ B THE INDEX (line 3)
    mark = len(film.items)
    B = 6900.0
    add(Type(X1, B, [
        dict(text=F.B_HEAD, dy=430, size=470, kind="wax", t=L(3) - 0.05, wipe=True, wdur=0.4, track=0.02, max_w=3700),
        dict(text=f"SINCE {F.YEAR0}", dy=900, size=420, kind="waxa", t=t3_nineteen, dx=-1880, align="left", ph=True),
        dict(text="THE ECONOMIST", dy=900, size=300, kind="wax", t=t3_econ, dx=1880, align="right", wipe=True,
             track=0.03),
    ]))
    RB = B + 1300
    add(Rail(X1 - 1900, X1 + 1900, RB))
    TW_, TH_ = 1700.0, 1880.0
    add(Ticket(X1 - 930, RB - 40, TW_, TH_, [
        dict(text=F.B_T1[0], dy=650, size=230, kind="pencil", t=t3_econ - 0.15, wipe=True),
        dict(text=F.B_T1[1], dy=1100, size=360, kind="pencil", t=t3_priced, wipe=True, max_w=1400),
        dict(text=F.B_T1[2], dy=1600, size=400, kind="pencilr", t=t3_exch, ph=True),
    ], t_in=L(3) + 0.15, rot=-1.5, slide=-700, seed=1))
    add(Ticket(X1 + 930, RB - 40, TW_, TH_, [
        dict(text=F.B_T2[0], dy=650, size=230, kind="pencil", t=t3_econ + 0.15, wipe=True),
        dict(text=F.B_T2[1], dy=1100, size=360, kind="pencil", t=t3_world, wipe=True, max_w=1400),
        dict(text=F.B_T2[2], dy=1600, size=400, kind="pencilr", t=t3_rates, ph=True),
    ], t_in=L(3) + 0.4, rot=1.2, slide=700, seed=2))
    add(Type(X1, B, [
        dict(text=F.B_EX, dy=3480, size=190, kind="waxm", t=t3_exch + 0.1, track=0.04, max_w=3700),
        dict(text=F.B_NOTE, dy=3800, size=240, kind="wax", t=t3_world, track=0.06),
    ]))
    bB = (X1 - 1950, B - 60, X1 + 1950, B + 3900)
    pools.append((X1, B + 2000, 2600, 2600, (255, 234, 208)))
    glints += [(X1 + 400, B + 900, 1400, 1400, 0.8)]
    own_since("B", mark)

    # ============================================================ C THE PATTIES (true scale; lines 4-7)
    mark = len(film.items)
    C = 12200.0
    PX0 = X1 - 1860
    D, PITCH = 360.0, 372.0
    ROW = {"CH": C + 1250, "US": C + 2250, "IN": C + 3250, "ID": C + 4250}    # label baselines; patties 260 below
    add(Type(X1, C, [
        dict(text=F.C_HEAD, dy=330, size=330, kind="wax", t=L(4) - 0.05, wipe=True, track=0.03, max_w=3700),
        dict(text=F.C_KEY, dy=720, size=300, kind="waxa", t=L(4) + 0.3, track=0.04),
    ]))
    rows_ = {}
    rows_["US"] = add(PattyRow(PX0, ROW["US"] + 260, F.US_PRICE, t4_july, t4_six - 0.08, D, PITCH, seed=2))
    rows_["CH"] = add(PattyRow(PX0, ROW["CH"] + 260, F.CH, L(5) - 0.15, t5_forty - 0.15, D, PITCH, seed=1))
    rows_["ID"] = add(PattyRow(PX0, ROW["ID"] + 260, F.ID, L(6) - 0.1, t6_cheap - 0.05, D, PITCH, seed=4))
    rows_["IN"] = add(PattyRow(PX0, ROW["IN"] + 260, F.IN, t7_india - 0.05, t7_maha - 0.05, D, PITCH, kind="chicken",
                               seed=3))

    NAMES = {"CH": "SWITZERLAND", "US": "US", "IN": "INDIA", "ID": "INDONESIA"}
    t_names = L(4) + 0.15
    add(Type(PX0, C, [dict(text=NAMES[k], dy=ROW[k] - C, size=280, kind="wax", t=t_names + 0.12 * j, wipe=True,
                           align="left", track=0.05) for j, k in enumerate(("CH", "US", "IN", "ID"))]))
    for j, k in enumerate(("CH", "US", "IN", "ID")):
        add(Lane(PX0 + 20, X1 + 1860, ROW[k] + 260, t_names + 0.12 * j + 0.15, until=rows_[k]))

    def label(key, price, t_price, t_in, pct=None, t_pct=None, kind_pct="waxr"):
        wn = mw(NAMES[key], 280, "lab", 0.05)
        wp = mw(price, 400, "fig")
        rows = [dict(text=price, dx=wn + 90, dy=10, size=400, kind="waxa", font="fig", t=t_price, align="left", ph=True)]
        if pct:
            rows.append(dict(text=pct, dx=wn + 90 + wp + 120, dy=10, size=330, kind=kind_pct, t=t_pct, align="left",
                             ph=True, track=0.02))
            assert PX0 + wn + 90 + wp + 120 + mw(pct, 330, "lab", 0.02) < X1 + 1880, (key, pct)
        return add(Type(PX0, ROW[key], rows, t_in=t_in))

    label("US", F.usd(F.US_PRICE), t4_six, t4_july - 0.1)
    add(Type(X1 + 1880, ROW["US"], [dict(text=F.C_US_SUB, dy=0, size=230, kind="waxm", t=t4_us, align="right",
                                         wipe=True, track=0.06)], t_in=t4_us - 0.1))
    label("CH", F.A_CH, t5_swiss + 0.25, L(5) - 0.15, F.C_CH_PCT, t5_forty, "waxr")
    label("ID", F.A_ID, t6_indo + 0.3, L(6) - 0.1, F.C_ID_PCT, t6_sixty, "waxg")
    xr_id = rows_["ID"].cx(rows_["ID"].n - 1) + D / 2 + 120          # clear of the dashed outline
    add(Type(xr_id, ROW["ID"] + 260, [
        dict(text=F.C_ID_SUB, dy=95, size=270, kind="wax", t=t6_cheap, align="left", wipe=True, track=0.05),
    ], t_in=t6_cheap - 0.1))
    label("IN", F.usd(F.IN), t7_two, t7_india - 0.1)
    xr_in = rows_["IN"].cx(rows_["IN"].n - 1) + D / 2 + 120
    sub1, sub2 = F.C_IN_SUB.split(": ")
    add(Type(xr_in, ROW["IN"] + 260, [
        dict(text=sub1 + ":", dy=50, size=250, kind="wax", t=t7_maha, align="left", wipe=True, track=0.04),
        dict(text=sub2.upper(), dy=320, size=230, kind="waxm", t=t7_maha + 0.3, align="left", wipe=True, track=0.04),
    ], t_in=t7_maha - 0.1))
    add(Type(X1, C, [dict(text=F.C_SRC, dy=5000, size=180, kind="waxm", t=t4_six + 0.3, track=0.06, max_w=3700)]))
    wn_ch, wp_ch = mw("SWITZERLAND", 280, "lab", 0.05), mw(F.A_CH, 400, "fig")
    wpct = mw(F.C_CH_PCT, 330, "lab", 0.02)
    add(Mark("underline", PX0 + wn_ch + 90 + wp_ch + 120 + wpct / 2, ROW["CH"] + 75, wpct + 40, 0, t5_more - 0.05,
             dur=0.3, width=22, rgb=REDW))
    bC4 = (X1 - 1950, C - 60, X1 + 1950, C + 3900)
    bC = (X1 - 1950, C - 60, X1 + 1950, C + 5080)
    pools.append((X1, C + 1600, 2600, 2400, (255, 236, 210)))
    pools.append((X1, C + 3900, 2600, 2200, (255, 232, 204)))
    glints += [(X1 + 300, C + 2100, 1500, 1500, 0.9), (X1 - 400, C + 4300, 1400, 1400, 0.7)]
    own_since("C", mark)

    # ============================================================ E8 THE LOGIC (line 8)
    mark = len(film.items)
    E8 = 16700.0
    add(Burger(X2, E8 + 120, 1150, t_in=L(8) - 0.25))
    add(Type(X2, E8, [
        dict(text=F.E_HEAD, dy=1780, size=470, kind="wax", t=t8_cheap - 0.05, wipe=True, track=0.02, max_w=3700),
        dict(text=F.E_HEAD2, dy=2330, size=470, kind="wax", t=t8_curr - 0.05, wipe=True, track=0.02, max_w=3700),
        dict(text=F.E_STAMP, dy=3080, size=560, kind="waxr", t=t8_under, ph=True, track=0.02, max_w=3500),
    ]))
    wst = min(mw(F.E_STAMP, 560, "lab", 0.02), 3500)
    add(Mark("box", X2, E8 + 2880, wst + 220, 620, t8_under + 0.1, dur=0.4, width=26, rgb=REDW))
    bE8 = (X2 - 1950, E8 - 60, X2 + 1950, E8 + 3300)
    pools.append((X2, E8 + 1700, 2600, 2400, (255, 234, 208)))
    glints += [(X2 - 300, E8 + 2400, 1500, 1500, 0.8)]
    own_since("E8", mark)

    # ============================================================ E9 THE COSTS (line 9)
    mark = len(film.items)
    E9 = 10900.0
    BW9 = 1900.0
    bx9 = X2 - 830
    gap9 = 290.0
    b9 = add(Burger(bx9, E9 + 300 + 7 * gap9, BW9, t_in=L(9) - 0.3, explode=(L(9) - 0.05, 0.6, gap9)))
    LX = X2 + 420                                        # labels, left-aligned
    lab_rows = []
    tl_lab = [L(9) + 0.2, L(9) + 0.35, t9_wages, L(9) + 0.5, L(9) + 0.65]
    li = {"RENT": 0, "POWER": 2, "WAGES": 3, "TRANSPORT": 4, "INGREDIENTS": 7}
    t_done = L(9) + 0.7
    for j, name in enumerate(F.E_LAYERS):
        yy = b9.layer_mid(li[name], t_done) + 95
        lab_rows.append(dict(text=name, dy=yy - E9, size=270, kind="wax" if name in F.E_LOW else "waxm",
                             t=tl_lab[j], wipe=True, align="left", track=0.05))
        add(Mark("leader", bx9 + BW9 / 2 + 60, yy - 95, LX - 80 - (bx9 + BW9 / 2 + 60), 0, tl_lab[j] - 0.05, dur=0.2,
                 width=10, rgb=WAXM, alpha=0.7))
    add(Type(LX, E9, lab_rows))
    for name, tt in (("WAGES", t9_wages), ("RENT", t9_rents)):
        yy = b9.layer_mid(li[name], t_done)
        xa = LX + mw(name, 270, "lab", 0.05) + 170
        add(Mark("down", xa, yy - 170, 0, 260, tt + 0.05, dur=0.3, width=24, rgb=AMBER))
    add(Type(X2, E9, [
        dict(text=F.E_LOWER, dy=4640, size=340, kind="waxa", t=t9_lower, wipe=True, track=0.03, max_w=3700),
        dict(text=F.E_SRC, dy=4940, size=175, kind="waxm", t=t9_lower + 0.3, track=0.06),
    ]))
    bE9 = (X2 - 1950, E9 + 200, X2 + 1950, E9 + 5040)
    pools.append((X2, E9 + 2500, 2600, 2700, (255, 234, 208)))
    glints += [(X2 - 600, E9 + 3300, 1500, 1500, 0.8)]
    own_since("E9", mark)

    # ============================================================ F THE SWAP (line 10; true scale)
    mark = len(film.items)
    Fy = 5400.0
    add(Burger(X2 - 1050, Fy + 120, 1250, t_in=L(10) - 0.25))
    add(Type(X2 + 700, Fy, [
        dict(text=F.F_FROM, dy=820, size=640, kind="waxa", font="fig", t=t10_nine, ph=True),
        dict(text=F.F_FROM_SUB, dy=1180, size=230, kind="wax", t=t10_nine + 0.25, wipe=True, track=0.05, max_w=2000),
    ]))
    add(Mark("arrow", X2, Fy + 1480, 0, 420, t10_rup - 0.1, dur=0.3, width=24, rgb=WAXW))
    add(Type(X2 + 180, Fy, [dict(text="INTO RUPIAH", dy=1760, size=240, kind="waxm", t=t10_rup, align="left",
                                 wipe=True, track=0.06)]))
    BW4, P4 = 820.0, 880.0
    tb4 = [t10_buys - 0.1 + 0.16 * i for i in range(4)]
    for i in range(4):
        add(Burger(X2 + (i - 1.5) * P4, Fy + 2050, BW4, t_in=tb4[i], ghost=L(10) + 0.1 + 0.08 * i,
                   cut=(0.8, tb4[3] + 0.05) if i == 3 else None))
    add(Type(X2, Fy, [
        dict(text=F.F_N, dx=-1000, dy=4080, size=1000, kind="waxa", font="fig", t=t10_four, ph=True),
        dict(text="BIG MACS", dx=-180, dy=3600, size=330, kind="wax", t=t10_four + 0.1, align="left", track=0.04),
        dict(text="IN INDONESIA", dx=-180, dy=3950, size=330, kind="wax", t=t10_four + 0.2, align="left", track=0.04),
        dict(text=F.F_EACH, dx=-180, dy=4250, size=230, kind="waxm", t=t10_four + 0.35, align="left", track=0.06),
        dict(text=F.F_SRC, dy=4560, size=175, kind="waxm", t=t10_four + 0.5, track=0.06, max_w=3700),
    ]))
    bF = (X2 - 1950, Fy + 20, X2 + 1950, Fy + 4660)
    pools.append((X2, Fy + 2300, 2600, 2700, (255, 236, 210)))
    glints += [(X2 + 300, Fy + 1300, 1500, 1500, 0.8)]
    own_since("F", mark)

    # ============================================================ G THE LESSON (lines 11, 12)
    mark = len(film.items)
    G = 0.0
    add(Type(X2, G, [
        dict(text=F.G_RATE, dy=640, size=520, kind="wax", font="fig", t=t11_exch - 0.05, max_w=3500),
        dict(text=F.G_RATE_SUB, dy=930, size=200, kind="waxm", t=t11_exch + 0.25, wipe=True, track=0.06),
        dict(text=F.G_T1, dy=1600, size=470, kind="wax", t=t11_not - 0.05, wipe=True, track=0.02, max_w=3700),
        dict(text=F.G_T2, dy=2230, size=560, kind="waxa", t=t11_story - 0.15, wipe=True, wdur=0.4, track=0.02,
             max_w=3700),
        dict(text=F.G_T3, dy=3100, size=470, kind="wax", t=t12_same - 0.05, wipe=True, track=0.02, max_w=3700),
        dict(text=F.G_T4, dy=3700, size=470, kind="wax", t=t12_diff - 0.05, wipe=True, track=0.02, max_w=3700),
        dict(text=F.G_NOTE, dy=4320, size=200, kind="waxm", t=t12_amounts, track=0.08),
    ]))
    wg2 = min(mw(F.G_T2, 560, "lab", 0.02), 3700)
    add(Mark("underline", X2, G + 2340, wg2 + 120, 0, t11_story + 0.2, dur=0.35, width=26, rgb=AMBER))
    add(Img("spatula", X2 - 1490, G + 4250, 240, ASPECT["spatula"], rot=-96.0, t_in=L(12) - 0.2))
    bG = (X2 - 1950, G - 40, X2 + 1950, G + 4440)
    pools.append((X2, G + 2100, 2600, 2900, (255, 236, 210)))
    glints += [(X2 - 200, G + 2500, 1500, 1500, 0.8)]
    own_since("G", mark)

    board = Griddle(glints, seams=[])
    film.items[film.items.index(film.board)] = board
    film.board = board
    add(Lamp(pools))

    # ============================================================ camera
    lightA = mid(bA)
    frame(0.0, *bA, rot=-0.10, light=lightA)
    frame(t1_swiss, *sh(bA, 0.0, 20.0), rot=-0.06, k=1.01, light=lightA)
    frame(E(2) + 0.15, *sh(bA, 0.0, 50.0), rot=-0.02, k=1.025, light=lightA)
    frame(L(3) + 0.45, *bB, rot=0.06, light=mid(bB))
    frame(E(3) + 0.05, *sh(bB, 0.0, 25.0), rot=0.03, k=1.012, light=mid(bB))
    frame(L(4) + 0.45, *bC4, rot=-0.05, light=(X1, ROW["US"] + 100))
    frame(E(4) + 0.05, *sh(bC4, 0.0, 15.0), rot=-0.03, k=1.008, light=(X1, ROW["CH"] + 300))
    frame(E(5) + 0.05, *sh(bC4, 0.0, 30.0), rot=-0.01, k=1.015, light=(X1, ROW["CH"] + 300))
    frame(L(6) + 0.45, *bC, rot=0.04, light=(X1, ROW["ID"] - 400), strength=0.2)
    frame(E(6) + 0.05, *sh(bC, 0.0, 15.0), rot=0.02, k=1.006, light=(X1, ROW["IN"]), strength=0.2)
    frame(E(7) + 0.05, *sh(bC, 0.0, 30.0), rot=0.0, k=1.012, light=mid(bC), strength=0.2)
    frame(L(8) + 0.4, *bE8, rot=-0.05, light=mid(bE8))
    frame(E(8) + 0.05, *sh(bE8, 0.0, 20.0), rot=-0.03, k=1.01, light=mid(bE8))
    frame(L(9) + 0.45, *bE9, rot=0.05, light=mid(bE9))
    frame(E(9) + 0.05, *sh(bE9, 0.0, 20.0), rot=0.03, k=1.01, light=mid(bE9))
    frame(L(10) + 0.4, *bF, rot=-0.04, light=mid(bF))
    frame(E(10) + 0.05, *sh(bF, 0.0, 20.0), rot=-0.02, k=1.01, light=mid(bF))
    bG11 = (X2 - 1950, G - 40, X2 + 1950, G + 2500)
    frame(L(11) + 0.4, *bG11, rot=0.04, light=mid(bG11))
    frame(L(12) + 0.35, *bG, rot=0.03, light=mid(bG))
    t_go = E(12) + 0.1
    frame(t_go, *sh(bG, 0.0, 25.0), rot=0.02, k=1.01, light=mid(bG))
    t_A = E(13) + 0.15
    frame(t_A, *bA, rot=-0.10, light=lightA)
    # away windows: a cluster is hidden until the camera comes, and fades once it has gone
    leave = dict(A=[(L(3) + 0.1, L(13) + 0.25)],
                 B=[(-10.0, L(3) - 0.35), (L(4) + 0.15, None)],
                 C=[(-10.0, L(4) - 0.35), (L(8) + 0.2, None)],
                 E8=[(-10.0, L(8) - 0.35), (L(9) + 0.15, None)],
                 E9=[(-10.0, L(9) - 0.35), (L(10) + 0.15, None)],
                 F=[(-10.0, L(10) - 0.35), (L(11) + 0.15, None)],
                 G=[(-10.0, L(11) - 0.45), (t_A - 0.5, None)])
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
    film.cue("stamp", t4_six + 0.02, 0.22)
    film.cue("stamp", t5_forty + 0.02, 0.24)
    film.cue("stamp", t6_sixty + 0.02, 0.24)
    film.cue("stamp", t7_two + 0.02, 0.18)
    film.cue("stamp", t8_under + 0.02, 0.26)
    film.cue("impact", t10_four + 0.02, 0.08)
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
    marks = [it for it in film.items if isinstance(it, Mark)]
    burgers = [it for it in film.items if isinstance(it, Burger) and it.t_pop > 0]
    film._sound = dict(sections=(L(3), L(4), L(8), L(11)), t_A=t_A, rows=[rows_[k] for k in ("US", "CH", "ID", "IN")],
                       marks=[(m.t_in, m.dur, getattr(m, "t_back", None), m.kind) for m in marks],
                       burgers=[b.t_pop for b in burgers], explode=L(9) - 0.05,
                       pencil=[t3_econ - 0.15, t3_priced, t3_exch, t3_econ + 0.15, t3_world, t3_rates],
                       bells=[t10_four + 0.05], subs=(t4_six + 0.02, t5_forty + 0.02, t6_sixty + 0.02,
                                                      t10_four + 0.02))
    film._hits = dict(t0=0.0, l1=E(1) - 0.05, l2=E(2) - 0.05, l3=E(3) - 0.05, l4=E(4) - 0.05, l5=E(5) - 0.05,
                      l6=E(6) - 0.05, l7=E(7) - 0.05, l8=E(8) - 0.05, l9=E(9) - 0.05, l10=E(10) - 0.05,
                      l11=E(11) - 0.05, l12=t_go, glide=(t_go + t_A) / 2, loop=t_A, end=dur - 0.03)
    film._timing_report = T.report()
    return film
