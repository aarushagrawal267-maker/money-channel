"""135: HOW FERRARI MAKES MONEY: EUR 117,000 PROFIT PER CAR.  Vertical Short (1080x1920) on this film's own world,
THE ROSSO ATELIER AT NIGHT (make_board.py textures): a supercar maker's finishing atelier after hours, its walls
panelled in 2x2 twill carbon fibre between brushed-aluminium rails, a cool LED light bar over every bay, red lacquer,
engraved aluminium plaques. No Ferrari logo anywhere: the cars are generic silhouettes with no badge.

  THE IDEA    frame 0: a red supercar on a black plinth under a light bar, EUR 117,000 in gold Bodoni over it and
              the question. The year's cars at TRUE SCALE: a board of 13,752 tiny red car icons (1 ICON = 1 CAR), the
              last 112 go hollow (2025 vs 2024). The dashboard: two rev-counter dials, REVENUE +7% and NET PROFIT +5%.
              The division: EUR 1.6 billion / 13,640 cars, and a board of 117 red paint chips (1 CHIP = EUR 1,000 of
              net profit) at true scale. A lacquered revenue bar (sponsorship, F1 and brand lights up). A velvet rope
              in front of a covered car ("carefully-managed volume strategy", the CEO). The order book as a wall
              planner, booked into late 2027; a paint fan deck and leather swatches (personalization). The lesson
              engraved on an aluminium plaque.
  THE TYPE    Bodoni Moda (the figures: an Italian luxury serif), Titillium Web Black / Bold (headings, labels),
              Michroma (dial numerals and readouts). Cream = type; gold = the per-car figure; rosso = the cars and
              the brand; giallo = what lifts; red-pink = what falls. Every figure from facts.py; a placeholder until
              the word is spoken, then the figure lands whole.
  Layout (x: XL / XR columns, y: tops of the rows, y down; each cluster is one bay of the atelier):
      XL  A hook, the car (R0)          1, 2, 13 | H the lesson (R0)           12, 13
      XL  B the year's cars (R1)        3, 4     | G order book + fan (R1)     10, 11
      XL  C the dashboard (R2)          5, 6     | F the velvet rope (R2)      9
      XL  D the division (R3)           7        | E the revenue bar (R3)      8
Camera: A -> B -> C -> D -> E -> F -> G -> H -> wide over the top rows -> A = the frame-0 key; the last 0.6 s hold it
frame by frame (the handheld wobble cancelled, as in 128-134). World units are 4K px at zoom 1; a vertical frame at
zoom z shows 3840/z x 6827/z. Resting frames keep lettering between 8 % and 64 % of the height and 6 % and 86.5 % of
the width; Band redraws the carbon wall below 65.5 % and a dark fade above 6.1 % (captions, fixed lines, player icons).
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
from engine import (SAMPLING, Board, Film, Item, ease_in_out, ease_out_back, ease_out_cubic, paint, partial_path,  # noqa: E402
                    ramp, text_width)

# ------------------------------------------------------------------ the look
BG = (6, 7, 9)
DIM = (2, 2, 3)
CREAM = (244, 240, 230)
CREAM_L = (255, 253, 246)
GOLD = (236, 190, 84)
GOLD_L = (255, 236, 170)
ROSSO = (206, 20, 30)
ROSSO_L = (255, 120, 110)
GIALLO = (255, 206, 30)
GIALLO_L = (255, 240, 150)
PINK = (255, 112, 104)
MUTE = (190, 194, 200)
INK = (30, 32, 36)
INK_M = (92, 96, 102)
INK_RED = (150, 18, 24)
LED = (226, 238, 255)
ALU = (178, 182, 188)

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.08, 0.64        # a framed box sits between 8 % and 64 % of the height
LEFT_F, RIGHT_F = 0.06, 0.865    # ... and between 6 % and 86.5 % of the width

# ------------------------------------------------------------------ geography (world px, y down)
XL, XR = -2300.0, 2300.0
RP = 6300.0                                            # row pitch
R0, R1, R2, R3 = 0.0, RP, 2 * RP, 3 * RP
HW = 1800.0                                            # half width of a bay (to its rail)
BAY_T, BAY_B = 150.0, 5750.0                           # a bay's frame, from the row top

# ------------------------------------------------------------------ helpers (as in films 120-134)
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
    if track == 0.0:
        c.drawString(text, x0, y, f, p)
        return total
    cx_ = x0
    for i, ch in enumerate(text):
        c.drawString(ch, cx_, y, f, p)
        cx_ += widths[i] + gap
    return total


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
    side = int(min(full, max(64, full * res.scale / 0.28)))
    return load_img(res, f"{name}_{side}", res.prep / f"{name}.png", side)


def tile_rect(c, img, rect, tw_, ox=0.0, oy=0.0, p=None, th_=None):
    """Cover rect with copies of img, each tw_ world px wide (drawImageRect tiles, never an image shader)."""
    th_ = th_ or tw_ * img.height() / img.width()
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


def lin(x0, y0, x1, y1, cols, pos=None, mode=skia.TileMode.kClamp):
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(x0, y0), skia.Point(x1, y1)],
                                               [col(c[:3], c[3] if len(c) == 4 else 255) for c in cols], pos, mode))
    return p


def rad(x, y, r, cols, pos=None):
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeRadial(skia.Point(x, y), max(1.0, r),
                                               [col(c[:3], c[3] if len(c) == 4 else 255) for c in cols], pos))
    return p


def mix(a, b, k):
    return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))


def shade(rgb, k):
    return tuple(int(max(0, min(255, v * k))) for v in rgb)


def rrect(x0, y0, x1, y1, r):
    return skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y1), r, r)


def add_glow(c, x, y, r, rgb, a):
    """Additive pool of light."""
    if a <= 0.005:
        return
    p = rad(x, y, r, [(rgb[0], rgb[1], rgb[2], int(255 * min(1.0, a))), (rgb[0], rgb[1], rgb[2], int(90 * min(1.0, a))),
                      (rgb[0], rgb[1], rgb[2], 0)], [0.0, 0.4, 1.0])
    p.setBlendMode(skia.BlendMode.kScreen)
    c.drawCircle(x, y, r, p)


def alu_fill(c, res, rect_or_rrect, a=1.0, tint=None, dark=1.0):
    """Brushed aluminium inside a rect / rrect (clip), lit from the top."""
    r = rect_or_rrect.rect() if isinstance(rect_or_rrect, skia.RRect) else rect_or_rrect
    c.save()
    if isinstance(rect_or_rrect, skia.RRect):
        c.clipRRect(rect_or_rrect, True)
    else:
        c.clipRect(r, True)
    p = skia.Paint(AntiAlias=True)
    p.setAlphaf(a)
    if dark != 1.0:
        p.setColorFilter(skia.ColorFilters.Blend(col((0, 0, 0), int(255 * (1 - dark))), skia.BlendMode.kSrcOver))
    tile_rect(c, tex(res, "alu", 512), r, BOARD.ALU_W, 0, 0, p)
    c.drawRect(r, lin(0, r.top(), 0, r.bottom(), [(255, 255, 255, int(60 * a)), (0, 0, 0, 0), (0, 0, 0, int(70 * a))],
                      [0.0, 0.45, 1.0]))
    if tint:
        tp = paint(tint, 0.18 * a)
        tp.setBlendMode(skia.BlendMode.kMultiply)
        c.drawRect(r, tp)
    c.restore()


LOOP = None                      # the film's length, set by build_film: every periodic motion repeats exactly over it


def lw(w):
    """An angular frequency rounded to a whole number of cycles over the film, so the last frame is the first's."""
    if not LOOP:
        return w
    return max(1, round(w * LOOP / (2 * math.pi))) * 2 * math.pi / LOOP


# ------------------------------------------------------------------ the car path
def car_path(x0, y0, length, pts=None, n=6):
    p = skia.Path()
    sm = BOARD.smooth(pts or BOARD.CAR_BODY, n)
    p.moveTo(x0 + sm[0][0] * length, y0 + sm[0][1] * length)
    for px, py in sm[1:]:
        p.lineTo(x0 + px * length, y0 + py * length)
    p.close()
    return p


def poly_path(x0, y0, length, pts):
    p = skia.Path()
    p.moveTo(x0 + pts[0][0] * length, y0 + pts[0][1] * length)
    for px, py in pts[1:]:
        p.lineTo(x0 + px * length, y0 + py * length)
    p.close()
    return p


# ------------------------------------------------------------------ items
class It(Item):
    """Item with an AWAY window: away = (t_leave, t_back) fades it out from t_leave and brings it back from t_back."""
    away = None

    def fade(self, t):
        k = 1.0 if self.t_out is None else 1 - ramp(t, self.t_out, 0.3)
        if self.away:
            t0, t1 = self.away
            if t >= t0:
                k *= ramp(t, t1, 0.3) if (t1 is not None and t >= t1) else 1 - ramp(t, t0, 0.3)
        return k

    def appear(self, t, dur=0.3):
        return 1.0 if self.t_in <= 0 else min(1.0, max(0.0, (t - self.t_in) / dur))


class Label(It):
    """Type. Light styles on the dark carbon ('cream', 'gold', 'rosso', 'giallo', 'pink', 'mute': a dark halo) or
    engraved ink on aluminium ('ink', 'inkred', 'inkmute'). Rises in at t_in. A figure may wait in a placeholder (a
    dashed box with three dots) from t_in until t_land, when it lands whole with a small pop and a flash; it never
    shows any other number. write=dur: revealed left to right over dur seconds from t_in."""
    z = 70
    RGB = {"cream": CREAM, "gold": GOLD, "rosso": ROSSO_L, "giallo": GIALLO, "pink": PINK, "mute": MUTE,
           "ink": INK, "inkred": INK_RED, "inkmute": INK_M}
    LIGHT = {"cream": CREAM_L, "gold": GOLD_L, "rosso": (255, 200, 190), "giallo": GIALLO_L, "pink": (255, 214, 206),
             "mute": (226, 228, 232)}

    def __init__(self, text, x, y, size, font="noteb", style="cream", rgb=None, t_in=-5.0, align="center", track=0.02,
                 t_land=None, max_w=None, sound=None, t_out=None, rise=True, glow=None, z=None, write=None, halo=1.0):
        super().__init__(t_in, t_out, z, True)
        self.text, self.x, self.y, self.size, self.font, self.style = text, x, y, size, font, style
        self.rgb = rgb or self.RGB[style]
        self.align, self.track, self.t_land, self.max_w, self.sound, self.rise = align, track, t_land, max_w, sound, rise
        self.glow, self.write, self.halo = glow, write, halo
        self.shine = None

    def sz(self, res):
        if self.max_w:
            return min(self.size, self.max_w / max(1e-6, tw(res, self.text, 1000, self.font, self.track)) * 1000)
        return self.size

    def width(self, res):
        return tw(res, self.text, self.sz(res), self.font, self.track)

    def box(self, res):
        s = self.sz(res)
        w = tw(res, self.text, s, self.font, self.track)
        x0 = self.x - (w / 2 if self.align == "center" else w if self.align == "right" else 0)
        desc = 0.22 if any(ch in self.text for ch in "gjpqy,()$") else 0.04
        top = cap_h(res, self.font, s) * (1.12 if any(ch in self.text for ch in "?%\u201c\"'\u20ac\u00f7") else 1.0)
        return x0, self.y - top, x0 + w, self.y + s * desc

    def bounds(self, res):
        x0, y0, x1, y1 = self.box(res)
        return skia.Rect.MakeLTRB(x0 - 900, y0 - 900, x1 + 900, y1 + 1200)

    def cues(self):
        out = []
        if self.t_land is not None and self.t_land > 0:
            out.append((self.sound or "pop", self.t_land, 0.2, {}))
        elif self.write and self.t_in > 0:
            out.append(("marker", self.t_in, 0.16, {}))
        elif self.sound and self.t_in > 0:
            out.append((self.sound, self.t_in, 0.12, {}))
        return out

    def light(self):
        return self.style in self.LIGHT

    def ink(self, c, res, x, y, s, a):
        st, f, tr, al = self.style, self.font, self.track, self.align
        if self.light():
            if self.halo > 0:
                dtext(c, res, self.text, x, y, s, f, paint((0, 0, 0), 0.85 * a * self.halo, blur=s * 0.16), tr, al)
            g = self.glow if self.glow is not None else (0.3 if st in ("gold", "rosso", "giallo", "pink") else 0.0)
            if g > 0:
                dtext(c, res, self.text, x, y, s, f, paint(self.rgb, g * a, blur=s * 0.1), tr, al)
            ch = cap_h(res, f, s)
            p = lin(0, y - ch, 0, y, [self.LIGHT[st], self.rgb, self.rgb], [0.0, 0.55, 1.0])
            p.setAlphaf(a)
            dtext(c, res, self.text, x, y, s, f, p, tr, al)
        else:
            # engraved: a light lip under the cut, then the ink
            dtext(c, res, self.text, x, y + s * 0.012, s, f, paint((255, 255, 255), 0.45 * a), tr, al)
            dtext(c, res, self.text, x, y, s, f, paint(self.rgb, 0.95 * a), tr, al)

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        s = self.sz(res)
        dy = 0.0
        if self.t_in > 0 and self.t_land is None and not self.write:
            u = (t - self.t_in) / 0.3
            if u < 0:
                return
            if u < 1:
                a *= max(0.0, u)
                if self.rise:
                    dy = 0.08 * s * (1 - ease_out_cubic(max(0.0, u)))
        c.save()
        if self.t_land is not None and t < self.t_land:
            x0, y0, x1, y1 = self.box(res)
            if self.t_in > 0:
                a *= min(1.0, max(0.0, (t - self.t_in) / 0.3))
            if a > 0.01:
                ch = y1 - y0
                mrgb = (200, 204, 210) if self.light() else (110, 114, 120)
                p = paint(mrgb, 0.7 * a, stroke=max(8.0, s * 0.025))
                p.setPathEffect(skia.DashPathEffect.Make([s * 0.12, s * 0.08], 0))
                c.drawRRect(rrect(x0, y0 - ch * 0.08, x1, y1 + ch * 0.04, s * 0.1), p)
                cy = (y0 + y1) / 2
                for k in (-1, 0, 1):
                    c.drawCircle((x0 + x1) / 2 + k * s * 0.22, cy, s * 0.045, paint(mrgb, 0.85 * a))
            c.restore()
            return
        sc, flash = 1.0, 0.0
        if self.t_land is not None and t < self.t_land + 0.25:
            u = (t - self.t_land) / 0.25
            sc = 1.12 - 0.12 * ease_out_cubic(u)
            flash = 1 - u
        x0, y0, x1, y1 = self.box(res)
        if sc != 1.0:
            cx_, cy_ = (x0 + x1) / 2, (y0 + y1) / 2
            c.translate(cx_, cy_); c.scale(sc, sc); c.translate(-cx_, -cy_)
        if self.write:
            if t < self.t_in:
                c.restore()
                return
            u = min(1.0, (t - self.t_in) / self.write)
            c.clipRect(skia.Rect.MakeLTRB(x0 - s, y0 - s, x0 + (x1 - x0 + s * 0.3) * ease_in_out(u), y1 + s))
        y = self.y + dy
        self.ink(c, res, self.x, y, s, a)
        if self.shine is not None and self.shine <= t < self.shine + 0.8:
            u = (t - self.shine) / 0.8
            xs = x0 - 600 + (x1 - x0 + 1200) * ease_in_out(u)
            sp = lin(xs - 420, y0, xs + 420, y1, [(255, 250, 230, 0), (255, 252, 240, int(220 * a)), (255, 250, 230, 0)])
            dtext(c, res, self.text, self.x, y, s, self.font, sp, self.track, self.align)
        if flash > 0:
            fr = (255, 255, 255) if self.light() else self.rgb
            dtext(c, res, self.text, self.x, y, s, self.font, paint(fr, 0.4 * flash * a, blur=s * 0.08), self.track, self.align)
        c.restore()


class Atelier(Board):
    """The carbon-fibre wall (tiled), darker toward the seams between the column bays, a brushed-aluminium pillar
    down the middle."""
    z = -100

    def __init__(self):
        super().__init__("carbon.png", BOARD.CARBON_W)

    def draw(self, c, res, t):
        v = res.view
        tile_rect(c, tex(res, "carbon", 512), v, BOARD.CARBON_W, 0, 0)
        # the centre pillar (between the two columns)
        if v.left() < 420 and v.right() > -420:
            r = skia.Rect.MakeLTRB(-250, v.top(), 250, v.bottom())
            c.drawRect(skia.Rect.MakeLTRB(-330, v.top(), 330, v.bottom()), paint((0, 0, 0), 0.55, blur=60))
            alu_fill(c, res, r, 1.0, dark=0.42)
            for xx in (-250, 250):
                c.drawRect(skia.Rect.MakeLTRB(xx - 6, v.top(), xx + 6, v.bottom()), paint((0, 0, 0), 0.6))


class Bay(It):
    """A bay of the atelier: a recessed carbon panel framed by a brushed-aluminium rail (the frame's corners carry
    hex bolts), darker inside so the bay's objects carry the light."""
    z = -60

    def __init__(self, cx, top):
        super().__init__(-5.0, None, None, False)
        self.cx, self.top = cx, top
        self.r = (cx - HW, top + BAY_T, cx + HW, top + BAY_B)

    def bounds(self, res):
        x0, y0, x1, y1 = self.r
        return skia.Rect.MakeLTRB(x0 - 200, y0 - 200, x1 + 200, y1 + 200)

    def draw(self, c, res, t):
        x0, y0, x1, y1 = self.r
        rail = 70.0
        inner = skia.Rect.MakeLTRB(x0 + rail, y0 + rail, x1 - rail, y1 - rail)
        c.drawRect(inner, paint((0, 0, 0), 0.32))
        # inner shadow under the top rail and beside the side rails
        c.drawRect(skia.Rect.MakeLTRB(inner.left(), inner.top(), inner.right(), inner.top() + 260),
                   lin(0, inner.top(), 0, inner.top() + 260, [(0, 0, 0, 150), (0, 0, 0, 0)]))
        for (a_, b_) in ((inner.left(), inner.left() + 160), (inner.right(), inner.right() - 160)):
            c.drawRect(skia.Rect.MakeLTRB(min(a_, b_), inner.top(), max(a_, b_), inner.bottom()),
                       lin(a_, 0, b_, 0, [(0, 0, 0, 120), (0, 0, 0, 0)]))
        # the rail: four bars of brushed aluminium
        for r in (skia.Rect.MakeLTRB(x0, y0, x1, y0 + rail), skia.Rect.MakeLTRB(x0, y1 - rail, x1, y1),
                  skia.Rect.MakeLTRB(x0, y0, x0 + rail, y1), skia.Rect.MakeLTRB(x1 - rail, y0, x1, y1)):
            alu_fill(c, res, r, 1.0, dark=0.72)
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), paint((0, 0, 0), 0.5, stroke=6))
        c.drawRect(inner, paint((255, 255, 255), 0.18, stroke=4))
        for (bx, by) in ((x0 + rail / 2, y0 + rail / 2), (x1 - rail / 2, y0 + rail / 2), (x0 + rail / 2, y1 - rail / 2),
                         (x1 - rail / 2, y1 - rail / 2)):
            c.drawCircle(bx, by, 22, paint((40, 42, 46), 1.0))
            c.drawCircle(bx - 5, by - 5, 9, paint((220, 224, 230), 0.8))


class LightBar(It):
    """A cool LED light bar across the top of a bay, its light falling down the carbon (screen blend). sweep=[t...]:
    a bright pulse runs along the bar."""
    z = 34

    def __init__(self, x, y, w=2700.0, reach=2600.0, k=1.0, warm=False):
        super().__init__(-5.0, None, None, False)
        self.x, self.y, self.w, self.reach, self.k = x, y, w, reach, k
        self.rgb = (255, 236, 210) if warm else LED

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.reach - 600, self.y - 600, self.x + self.reach + 600, self.y + self.reach * 1.8)

    def draw(self, c, res, t):
        lv = self.k
        x, y, w, L = self.x, self.y, self.w, self.rgb
        p = lin(0, y, 0, y + self.reach * 1.6, [(L[0], L[1], L[2], int(40 * lv)), (L[0], L[1], L[2], int(10 * lv)), (L[0], L[1], L[2], 0)],
                [0.0, 0.45, 1.0])
        p.setBlendMode(skia.BlendMode.kScreen)
        path = skia.Path()
        path.moveTo(x - w * 0.5, y); path.lineTo(x + w * 0.5, y)
        path.lineTo(x + self.reach * 0.75, y + self.reach * 1.6); path.lineTo(x - self.reach * 0.75, y + self.reach * 1.6); path.close()
        c.drawPath(path, p)
        add_glow(c, x, y + 120, w * 0.65, L, 0.22 * lv)
        # housing + diffuser
        c.drawRRect(rrect(x - w / 2 - 30, y - 60, x + w / 2 + 30, y + 26, 20), paint((26, 28, 32), 1.0))
        c.drawRRect(rrect(x - w / 2, y - 6, x + w / 2, y + 30, 18), paint(mix((150, 156, 164), (252, 254, 255), lv), 1.0))
        c.drawRRect(rrect(x - w / 2, y - 6, x + w / 2, y + 30, 18), paint(L, 0.85 * lv, blur=30))


class Car(It):
    """The hero: a generic mid-engine coupe in side profile (nose left), red lacquer under a softbox, gloss sweeps,
    dark glass, five-spoke rims with yellow calipers. No badge, no logo. cover=True: under a satin car cover.
    sweeps=[t, ...]: a bright reflection runs across the body. reflect=True: its mirror image in the plinth."""
    z = 40

    def __init__(self, x0, ground, length, t_in=-5.0, cover=False, sweeps=(), reflect=True, body=ROSSO, z=None,
                 idle=0.0):
        super().__init__(t_in, None, z, False)
        self.x0, self.g, self.L, self.cover, self.sweeps, self.reflect, self.body, self.idle = \
            x0, ground, length, cover, list(sweeps), reflect, body, idle

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 400, self.g - self.L * 0.4, self.x0 + self.L + 400, self.g + self.L * 0.25)

    def sweep_u(self, t):
        for ts in self.sweeps:
            if ts <= t < ts + 1.1:
                return (t - ts) / 1.1
        return None

    def wheels(self, c, x0, g, L, a):
        for wx, wy in BOARD.CAR_WHEELS:
            X, Y = x0 + wx * L, g + wy * L
            rt, rr = BOARD.TYRE_R * L, BOARD.RIM_R * L
            c.drawCircle(X, Y, rt, paint((12, 12, 13), a))
            c.drawCircle(X, Y, rt, lin(X, Y - rt, X, Y + rt, [(70, 70, 74, int(120 * a)), (0, 0, 0, 0), (40, 40, 44, int(90 * a))]))
            c.drawCircle(X, Y, rr, rad(X - rr * 0.2, Y - rr * 0.3, rr * 1.2, [(214, 218, 224, int(255 * a)), (120, 124, 130, int(255 * a)),
                                                                               (60, 62, 66, int(255 * a))], [0.0, 0.6, 1.0]))
            # five spokes: dark gaps between them
            for k in range(5):
                ang = math.radians(90 + 72 * k + 36)
                gp = skia.Path()
                gp.moveTo(X + math.cos(ang - 0.30) * rr * 0.30, Y + math.sin(ang - 0.30) * rr * 0.30)
                gp.lineTo(X + math.cos(ang - 0.42) * rr * 0.92, Y + math.sin(ang - 0.42) * rr * 0.92)
                gp.lineTo(X + math.cos(ang + 0.42) * rr * 0.92, Y + math.sin(ang + 0.42) * rr * 0.92)
                gp.lineTo(X + math.cos(ang + 0.30) * rr * 0.30, Y + math.sin(ang + 0.30) * rr * 0.30)
                gp.close()
                c.drawPath(gp, paint((22, 22, 24), a))
            # the caliper (yellow) seen through the spokes at the top-front
            cal = skia.Path()
            cal.addArc(skia.Rect.MakeLTRB(X - rr * 0.78, Y - rr * 0.78, X + rr * 0.78, Y + rr * 0.78), 200, 70)
            pc = paint(GIALLO, 0.9 * a, stroke=rr * 0.22)
            pc.setStrokeCap(skia.Paint.kButt_Cap)
            c.drawPath(cal, pc)
            c.drawCircle(X, Y, rr * 0.22, paint((190, 194, 200), a))
            c.drawCircle(X, Y, rr * 0.92, paint((240, 242, 246), 0.35 * a, stroke=rr * 0.05))

    def body_layer(self, c, res, t, x0, g, L, a):
        body = car_path(x0, g, L)
        top, bot = g - BOARD.CAR_H * L, g - 0.04 * L
        b = self.body
        if self.cover:
            # a satin cover: puffed outline, silver-grey, soft folds
            cp = car_path(x0 - 0.01 * L, g + 0.004 * L, L * 1.02)
            c.drawPath(cp, lin(0, top, 0, g, [(120, 124, 132, int(255 * a)), (78, 82, 90, int(255 * a)), (40, 42, 48, int(255 * a))],
                               [0.0, 0.5, 1.0]))
            c.save(); c.clipPath(cp, skia.ClipOp.kIntersect, True)
            for k, fx in enumerate((0.12, 0.27, 0.41, 0.55, 0.69, 0.84)):
                X = x0 + fx * L
                fp = lin(X - 0.05 * L, 0, X + 0.05 * L, 0, [(0, 0, 0, 0), (0, 0, 0, int(80 * a)), (255, 255, 255, int(40 * a)), (0, 0, 0, 0)],
                         [0.0, 0.45, 0.55, 1.0])
                pth = skia.Path()
                pth.moveTo(X - 0.06 * L, top); pth.lineTo(X + 0.03 * L, top); pth.lineTo(X + 0.07 * L, g); pth.lineTo(X - 0.02 * L, g); pth.close()
                c.drawPath(pth, fp)
            c.drawRect(skia.Rect.MakeLTRB(x0 - L, top, x0 + 2 * L, top + 0.06 * L),
                       lin(0, top, 0, top + 0.06 * L, [(255, 255, 255, int(70 * a)), (255, 255, 255, 0)]))
            c.restore()
            # the hem and the tyres peeking out under it
            for wx, wy in BOARD.CAR_WHEELS:
                X = x0 + wx * L
                c.drawRect(skia.Rect.MakeLTRB(X - 0.06 * L, g - 0.03 * L, X + 0.06 * L, g), paint((12, 12, 13), a))
            c.drawPath(cp, paint((0, 0, 0), 0.4 * a, stroke=6))
            return
        c.drawPath(body, lin(0, top, 0, bot, [mix(b, (255, 255, 255), 0.18) + (int(255 * a),), b + (int(255 * a),),
                                              shade(b, 0.55) + (int(255 * a),), shade(b, 0.28) + (int(255 * a),)],
                             [0.0, 0.32, 0.7, 1.0]))
        c.save(); c.clipPath(body, skia.ClipOp.kIntersect, True)
        # softbox reflection along the shoulder, the floor's dark reflection low down, a crisp crease line
        c.drawRect(skia.Rect.MakeLTRB(x0 - L, g - 0.178 * L, x0 + 2 * L, g - 0.150 * L), paint((255, 236, 230), 0.55 * a, blur=0.006 * L))
        c.drawRect(skia.Rect.MakeLTRB(x0 - L, g - 0.115 * L, x0 + 2 * L, g - 0.108 * L), paint((255, 180, 170), 0.35 * a, blur=0.003 * L))
        c.drawRect(skia.Rect.MakeLTRB(x0 - L, g - 0.07 * L, x0 + 2 * L, g), lin(0, g - 0.07 * L, 0, g, [(0, 0, 0, 0), (0, 0, 0, int(140 * a))]))
        u = self.sweep_u(t)
        if u is not None:
            X = x0 - 0.3 * L + 1.6 * L * ease_in_out(u)
            sp = skia.Path()
            sp.moveTo(X, top - 50); sp.lineTo(X + 0.08 * L, top - 50); sp.lineTo(X - 0.06 * L, g); sp.lineTo(X - 0.14 * L, g); sp.close()
            pp = paint((255, 250, 245), 0.55 * a * math.sin(u * math.pi), blur=0.01 * L)
            c.drawPath(sp, pp)
        # wheel wells (dark), the side intake, the door line
        for wx, wy in BOARD.CAR_WHEELS:
            c.drawCircle(x0 + wx * L, g + wy * L, BOARD.WELL_R * L, paint((8, 6, 7), a))
        ip = poly_path(x0, g, L, BOARD.CAR_INTAKE)
        c.drawPath(ip, lin(x0 + 0.62 * L, 0, x0 + 0.71 * L, 0, [shade(b, 0.35) + (int(235 * a),), (10, 6, 7, int(240 * a))]))
        c.drawPath(ip, paint(mix(b, (255, 255, 255), 0.3), 0.35 * a, stroke=0.002 * L))
        dl = skia.Path()
        dl.moveTo(x0 + 0.36 * L, g - 0.17 * L); dl.cubicTo(x0 + 0.34 * L, g - 0.12 * L, x0 + 0.37 * L, g - 0.07 * L, x0 + 0.42 * L, g - 0.05 * L)
        c.drawPath(dl, paint((60, 4, 8), 0.7 * a, stroke=0.0025 * L))
        c.restore()
        # glass
        gl = poly_path(x0, g, L, BOARD.CAR_GLASS)
        c.drawPath(gl, lin(0, g - 0.26 * L, 0, g - 0.18 * L, [(54, 60, 72, int(255 * a)), (14, 16, 20, int(255 * a))]))
        c.save(); c.clipPath(gl, skia.ClipOp.kIntersect, True)
        st = skia.Path()
        st.moveTo(x0 + 0.44 * L, g - 0.27 * L); st.lineTo(x0 + 0.50 * L, g - 0.27 * L); st.lineTo(x0 + 0.44 * L, g - 0.17 * L); st.lineTo(x0 + 0.40 * L, g - 0.17 * L); st.close()
        c.drawPath(st, paint((200, 214, 230), 0.22 * a))
        c.restore()
        c.drawLine(x0 + 0.55 * L, g - 0.254 * L, x0 + 0.548 * L, g - 0.187 * L, paint((10, 10, 12), a, stroke=0.006 * L))
        # lights
        hl = skia.Path()
        hl.moveTo(x0 + 0.02 * L, g - 0.112 * L); hl.lineTo(x0 + 0.11 * L, g - 0.131 * L); hl.lineTo(x0 + 0.105 * L, g - 0.122 * L); hl.lineTo(x0 + 0.025 * L, g - 0.104 * L); hl.close()
        c.drawPath(hl, paint((240, 246, 255), 0.95 * a))
        c.drawPath(hl, paint((200, 226, 255), 0.6 * a, blur=0.01 * L))
        tl = skia.Rect.MakeLTRB(x0 + 0.972 * L, g - 0.158 * L, x0 + 0.999 * L, g - 0.146 * L)
        c.drawRect(tl, paint((255, 40, 30), a))
        c.drawRect(tl, paint((255, 60, 40), 0.7 * a, blur=0.012 * L))
        self.wheels(c, x0, g, L, a)
        c.drawPath(body, paint((0, 0, 0), 0.35 * a, stroke=0.002 * L))

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.4)
        if a <= 0.01:
            return
        x0, g, L = self.x0, self.g, self.L
        # ground shadow
        c.drawOval(skia.Rect.MakeLTRB(x0 + 0.02 * L, g - 0.03 * L, x0 + 0.98 * L, g + 0.03 * L), paint((0, 0, 0), 0.85 * a, blur=0.02 * L))
        if self.reflect:
            c.save()
            c.clipRect(skia.Rect.MakeLTRB(x0 - L, g, x0 + 2 * L, g + 0.3 * L), True)
            c.translate(0, 2 * g); c.scale(1, -1)
            c.saveLayer(skia.Rect.MakeLTRB(x0 - 300, g - 0.3 * L, x0 + L + 300, g + 10), paint((0, 0, 0), 0.22 * a))
            self.body_layer(c, res, t, x0, g, L, 1.0)
            c.restore()
            c.restore()
            c.drawRect(skia.Rect.MakeLTRB(x0 - 400, g, x0 + L + 400, g + 0.3 * L),
                       lin(0, g, 0, g + 0.3 * L, [(6, 7, 9, 120), (6, 7, 9, 250)]))
        self.body_layer(c, res, t, x0, g, L, a)


class Plinth(It):
    """A black gloss plinth (the car stands on its top edge), a thin aluminium lip, the light bar's line across it."""
    z = 30

    def __init__(self, x0, y0, x1, y1, plate=None, t_plate=None):
        super().__init__(-5.0, None, None, False)
        self.r = (x0, y0, x1, y1)
        self.plate, self.t_plate = plate, t_plate

    def bounds(self, res):
        x0, y0, x1, y1 = self.r
        return skia.Rect.MakeLTRB(x0 - 300, y0 - 300, x1 + 300, y1 + 400)

    def draw(self, c, res, t):
        x0, y0, x1, y1 = self.r
        c.drawRect(skia.Rect.MakeLTRB(x0 - 40, y1 - 20, x1 + 40, y1 + 140), paint((0, 0, 0), 0.7, blur=60))
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), lin(0, y0, 0, y1, [(30, 32, 36), (10, 11, 13), (4, 4, 5)], [0.0, 0.2, 1.0]))
        alu_fill(c, res, skia.Rect.MakeLTRB(x0, y0, x1, y0 + 26), 1.0)
        c.drawRect(skia.Rect.MakeLTRB(x0, y0 + 26, x1, y0 + 34), paint((0, 0, 0), 0.6))


class Plaque(It):
    """A brushed-aluminium plaque with a bevel and four screws. Rises in at t_in (if > 0)."""
    z = 50

    def __init__(self, x0, y0, x1, y1, t_in=-5.0, rot=0.0, dark=1.0, t_out=None):
        super().__init__(t_in, t_out, None, True)
        self.r, self.rot, self.dark = (x0, y0, x1, y1), rot, dark

    def bounds(self, res):
        x0, y0, x1, y1 = self.r
        return skia.Rect.MakeLTRB(x0 - 300, y0 - 300, x1 + 300, y1 + 300)

    def cues(self):
        return [("slide", self.t_in, 0.14, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.35)
        if a <= 0.01:
            return
        x0, y0, x1, y1 = self.r
        dy = 60 * (1 - ease_out_cubic(self.appear(t, 0.35)))
        c.save()
        c.translate(0, dy)
        c.rotate(self.rot, (x0 + x1) / 2, (y0 + y1) / 2)
        c.drawRRect(rrect(x0 + 20, y0 + 40, x1 + 20, y1 + 60, 40), paint((0, 0, 0), 0.7 * a, blur=50))
        rr_ = rrect(x0, y0, x1, y1, 36)
        alu_fill(c, res, rr_, a, dark=self.dark)
        c.drawRRect(rr_, paint((255, 255, 255), 0.5 * a, stroke=8))
        c.drawRRect(rrect(x0 + 10, y0 + 10, x1 - 10, y1 - 10, 28), paint((0, 0, 0), 0.35 * a, stroke=5))
        for (bx, by) in ((x0 + 70, y0 + 70), (x1 - 70, y0 + 70), (x0 + 70, y1 - 70), (x1 - 70, y1 - 70)):
            c.drawCircle(bx, by, 26, rad(bx - 8, by - 8, 30, [(240, 242, 246, int(255 * a)), (96, 100, 106, int(255 * a))]))
            c.drawLine(bx - 16, by, bx + 16, by, paint((40, 42, 46), 0.8 * a, stroke=5))
        c.restore()


class CarGrid(It):
    """THE YEAR'S CARS at true scale: cars.png (13,640 tiny red cars + 112 empty slots) drawn at scale sc from (x0, y0);
    the 112 last cells are drawn here, red until t_gap, then they go hollow one after another (0.6 s)."""
    z = 36

    def __init__(self, x0, y0, sc, t_in=-5.0, t_gap=None, t_sheen=None):
        super().__init__(t_in, None, None, True)
        self.x0, self.y0, self.sc, self.t_gap, self.t_sheen = x0, y0, sc, t_gap, t_sheen
        self.w = BOARD.GRID_COLS * BOARD.CELL_W * sc
        self.h = BOARD.GRID_ROWS * BOARD.CELL_H * sc

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, self.y0 - 200, self.x0 + self.w + 200, self.y0 + self.h + 200)

    def cues(self):
        return [("ticks", self.t_gap, 0.18, {})] if self.t_gap else []

    def cell_xy(self, k):
        r, cc = divmod(k, BOARD.GRID_COLS)
        return (self.x0 + (cc + 0.5) * BOARD.CELL_W * self.sc, self.y0 + (r + 0.5) * BOARD.CELL_H * self.sc)

    def unit(self, L):
        """The icon's body, glass and wheels as paths with the nose at (0, 0) = ground level (cached per length)."""
        key = round(L, 3)
        if getattr(self, "_unit", None) is None or self._unit[0] != key:
            ub = car_path(0.0, 0.0, L, n=2)
            ug = poly_path(0.0, 0.0, L, BOARD.CAR_GLASS)
            uw = skia.Path()
            for wx, wy in BOARD.CAR_WHEELS:
                uw.addCircle(wx * L, wy * L, BOARD.TYRE_R * L)
            self._unit = (key, ub, ug, uw)
        return self._unit[1:]

    def gap_box(self):
        cw, ch = BOARD.CELL_W * self.sc, BOARD.CELL_H * self.sc
        return (self.x0 + (BOARD.GRID_COLS - BOARD.GAP_COLS) * cw, self.y0 + (BOARD.GRID_ROWS - BOARD.GAP_ROWS) * ch,
                self.x0 + self.w, self.y0 + self.h)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.4)
        if a <= 0.01:
            return
        r = skia.Rect.MakeXYWH(self.x0, self.y0, self.w, self.h)
        br = rrect(r.left() - 70, r.top() - 70, r.right() + 70, r.bottom() + 70, 30)
        c.drawRRect(rrect(r.left() - 50, r.top() - 30, r.right() + 90, r.bottom() + 110, 30), paint((0, 0, 0), 0.7 * a, blur=50))
        alu_fill(c, res, br, a, dark=0.30)
        c.drawRRect(br, paint((255, 255, 255), 0.25 * a, stroke=5))
        img = tex(res, "cars", 2880)
        p = skia.Paint(AntiAlias=True)
        p.setAlphaf(a)
        c.drawImageRect(img, r, SAMPLING, p)
        pb_ = skia.Paint(AntiAlias=True)
        pb_.setAlphaf(0.35 * a)
        pb_.setBlendMode(skia.BlendMode.kPlus)
        c.drawImageRect(img, r, SAMPLING, pb_)
        if self.t_sheen is not None and self.t_sheen <= t < self.t_sheen + 1.0:
            u = ease_in_out((t - self.t_sheen) / 1.0)
            X = r.left() - 900 + (r.width() + 1800) * u
            c.save(); c.clipRect(r, True)
            sp = skia.Path()
            sp.moveTo(X - 300, r.top()); sp.lineTo(X + 300, r.top()); sp.lineTo(X - 300, r.bottom()); sp.lineTo(X - 900, r.bottom()); sp.close()
            shp = paint((255, 210, 200), 0.35 * a * math.sin(u * math.pi), blur=160)
            shp.setBlendMode(skia.BlendMode.kScreen)
            c.drawPath(sp, shp)
            c.restore()
        L = BOARD.CELL_W * BOARD.ICON_K * self.sc
        # close up, the cars in view are drawn as vectors (the texture would go soft)
        kv = ramp(res.screen_scale, 0.5, 0.25)
        if kv > 0:
            cw_, ch_ = BOARD.CELL_W * self.sc, BOARD.CELL_H * self.sc
            v = res.view
            c0 = max(0, int((v.left() - self.x0) / cw_) - 1)
            c1 = min(BOARD.GRID_COLS, int((v.right() - self.x0) / cw_) + 2)
            r0 = max(0, int((v.top() - self.y0) / ch_) - 1)
            r1 = min(BOARD.GRID_ROWS, int((v.bottom() - self.y0) / ch_) + 2)
            if c1 > c0 and r1 > r0:
                ub, ug, uw = self.unit(L)
                pb, pg, pw = skia.Path(), skia.Path(), skia.Path()
                for rr_ in range(r0, r1):
                    for cc_ in range(c0, c1):
                        if (rr_, cc_) in BOARD.GAP:
                            continue
                        cx, cy = self.x0 + (cc_ + 0.5) * cw_, self.y0 + (rr_ + 0.5) * ch_
                        ox, oy = cx - L / 2, cy + BOARD.CAR_H * L / 2
                        pb.addPath(ub, ox, oy); pg.addPath(ug, ox, oy); pw.addPath(uw, ox, oy)
                c.drawPath(pb, paint((236, 36, 38), a * kv))
                c.drawPath(pb, lin(0, 0, 0, ch_, [(255, 255, 255, int(70 * a * kv)), (0, 0, 0, 0)], mode=skia.TileMode.kRepeat))
                c.drawPath(pg, paint((60, 26, 30), a * kv))
                c.drawPath(pw, paint((10, 9, 9), a * kv))
        gap = sorted(BOARD.GAP)
        n_gap = len(gap)
        for j, (gr, gc) in enumerate(gap):
            cx, cy = self.cell_xy(gr * BOARD.GRID_COLS + gc)
            x0, g = cx - L / 2, cy + BOARD.CAR_H * L / 2
            u = 0.0 if self.t_gap is None else ramp(t, self.t_gap + 0.6 * j / n_gap, 0.12)
            body = car_path(x0, g, L, n=2)
            if u < 1:
                c.drawPath(body, paint((236, 34, 36), a * (1 - u)))
            if u > 0:
                c.drawPath(body, paint((255, 255, 255), 0.10 * a * u))
                c.drawPath(body, paint(PINK, 0.95 * a * u, stroke=2.6 * self.sc))


class Ring(It):
    """A hand-drawn red ring that draws on at t_in around (x, y, rx, ry)."""
    z = 66

    def __init__(self, x, y, rx, ry, t_in, rgb=PINK, width=26.0, dur=0.45, t_out=None):
        super().__init__(t_in, t_out, None, True)
        self.x, self.y, self.rx, self.ry, self.rgb, self.width, self.dur = x, y, rx, ry, rgb, width, dur

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.rx - 300, self.y - self.ry - 300, self.x + self.rx + 300, self.y + self.ry + 300)

    def cues(self):
        return [("marker", self.t_in, 0.22, {})]

    def draw(self, c, res, t):
        u = ramp(t, self.t_in, self.dur)
        if u <= 0:
            return
        a = self.fade(t)
        p = skia.Path()
        n = 60
        for i in range(n + 6):
            ang = -2.4 + 2 * math.pi * i / n
            wob = 1 + 0.025 * math.sin(i * 0.7)
            X, Y = self.x + self.rx * wob * math.cos(ang), self.y + self.ry * wob * math.sin(ang)
            (p.moveTo if i == 0 else p.lineTo)(X, Y)
        pp = partial_path(p, ease_in_out(u))
        c.drawPath(pp, paint(self.rgb, 0.35 * a, stroke=self.width * 2.2, blur=self.width))
        c.drawPath(pp, paint(self.rgb, 0.95 * a, stroke=self.width))


class Dial(It):
    """A rev-counter: brushed bezel, carbon face, 0..10 (% change) over 270 degrees, a red zone at 8-10, a needle that
    swings to `value` at t_swing (0.8 s, a small overshoot). The readout is a Label laid over it."""
    z = 46

    def __init__(self, x, y, r, value, t_swing, title, t_in=-5.0):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.r, self.value, self.t_swing, self.title = x, y, r, value, t_swing, title

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.r - 400, self.y - self.r - 400, self.x + self.r + 400, self.y + self.r + 400)

    def cues(self):
        return [("riser", self.t_swing - 0.05, 0.12, {"dur": 0.7})]

    @staticmethod
    def ang(v):
        return math.radians(135 + 27 * v)                  # 0 at lower left (135 deg), 10 at lower right (405 deg)

    def needle_v(self, t):
        if t < self.t_swing:
            return 0.0
        u = min(1.0, (t - self.t_swing) / 0.8)
        return self.value * ease_out_back(u)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.35)
        if a <= 0.01:
            return
        x, y, r = self.x, self.y, self.r
        c.drawCircle(x + 30, y + 50, r * 1.06, paint((0, 0, 0), 0.75 * a, blur=60))
        # bezel
        c.drawCircle(x, y, r * 1.06, lin(x - r, y - r, x + r, y + r, [(236, 238, 242, int(255 * a)), (110, 114, 120, int(255 * a)),
                                                                     (200, 204, 210, int(255 * a)), (60, 62, 66, int(255 * a))],
                                         [0.0, 0.4, 0.6, 1.0]))
        # face: carbon, vignetted
        c.save()
        face = skia.Path()
        face.addCircle(x, y, r * 0.98)
        c.clipPath(face, skia.ClipOp.kIntersect, True)
        pp = skia.Paint(AntiAlias=True)
        pp.setAlphaf(a)
        tile_rect(c, tex(res, "carbon", 512), skia.Rect.MakeLTRB(x - r, y - r, x + r, y + r), BOARD.CARBON_W * 0.6, 0, 0, pp)
        c.drawCircle(x, y, r, rad(x, y - r * 0.3, r * 1.2, [(255, 255, 255, int(26 * a)), (0, 0, 0, int(60 * a)), (0, 0, 0, int(170 * a))],
                                  [0.0, 0.6, 1.0]))
        c.restore()
        # red zone
        rz = skia.Path()
        rz.addArc(skia.Rect.MakeLTRB(x - r * 0.86, y - r * 0.86, x + r * 0.86, y + r * 0.86), 135 + 27 * 8, 27 * 2)
        p = paint((226, 30, 36), 0.9 * a, stroke=r * 0.07)
        p.setStrokeCap(skia.Paint.kButt_Cap)
        c.drawPath(rz, p)
        # ticks + numerals
        for i in range(21):
            v = i * 0.5
            an = self.ang(v)
            major = i % 2 == 0
            r0, r1 = r * (0.76 if major else 0.81), r * 0.90
            c.drawLine(x + math.cos(an) * r0, y + math.sin(an) * r0, x + math.cos(an) * r1, y + math.sin(an) * r1,
                       paint((236, 238, 242), 0.95 * a, stroke=r * (0.022 if major else 0.012)))
            if major and i % 4 == 0 and 0 < v < 10:
                rn = r * 0.62
                f = res.font("dial", r * 0.12)
                s = str(int(v))
                wdt = sum(f.getWidths(f.textToGlyphs(s)))
                c.drawString(s, x + math.cos(an) * rn - wdt / 2, y + math.sin(an) * rn + r * 0.045, f, paint((226, 228, 232), 0.9 * a))
        # needle
        an = self.ang(self.needle_v(t))
        tip = (x + math.cos(an) * r * 0.86, y + math.sin(an) * r * 0.86)
        tail = (x - math.cos(an) * r * 0.16, y - math.sin(an) * r * 0.16)
        c.drawLine(tail[0], tail[1], tip[0], tip[1], paint((255, 70, 40), 0.45 * a, stroke=r * 0.05, blur=r * 0.04))
        c.drawLine(tail[0], tail[1], tip[0], tip[1], paint((255, 90, 50), a, stroke=r * 0.026))
        c.drawCircle(x, y, r * 0.08, rad(x - r * 0.02, y - r * 0.02, r * 0.09, [(90, 94, 100, int(255 * a)), (20, 20, 22, int(255 * a))]))
        # glass glint
        gp = skia.Path()
        gp.addArc(skia.Rect.MakeLTRB(x - r * 0.9, y - r * 0.9, x + r * 0.9, y + r * 0.9), 200, 70)
        c.drawPath(gp, paint((255, 255, 255), 0.16 * a, stroke=r * 0.05, blur=r * 0.02))


CHIP_REDS = [(168, 10, 20), (196, 18, 30), (214, 34, 34), (182, 22, 46), (226, 54, 40), (150, 14, 24), (204, 40, 52),
             (232, 70, 46), (176, 30, 30)]


class ChipBoard(It):
    """117 lacquered paint chips (13 x 9) on an aluminium board, each EUR 1,000 of net profit: empty slots until each
    chip flips in, row by row, from t_fill over dur seconds."""
    z = 44

    def __init__(self, x0, y0, cols, rows, cw, ch, gap, t_fill, dur, t_in=-5.0):
        super().__init__(t_in, None, None, True)
        self.x0, self.y0, self.cols, self.rows, self.cw, self.ch, self.gap = x0, y0, cols, rows, cw, ch, gap
        self.t_fill, self.dur = t_fill, dur
        self.w = cols * cw + (cols - 1) * gap
        self.h = rows * ch + (rows - 1) * gap

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.y0 - 300, self.x0 + self.w + 300, self.y0 + self.h + 300)

    def cues(self):
        return [("ticks", self.t_fill, 0.2, {})]

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.35)
        if a <= 0.01:
            return
        pad = 90
        br = rrect(self.x0 - pad, self.y0 - pad, self.x0 + self.w + pad, self.y0 + self.h + pad, 40)
        c.drawRRect(rrect(self.x0 - pad + 20, self.y0 - pad + 40, self.x0 + self.w + pad + 20, self.y0 + self.h + pad + 60, 40),
                    paint((0, 0, 0), 0.7 * a, blur=50))
        alu_fill(c, res, br, a, dark=0.55)
        n = self.cols * self.rows
        for k in range(n):
            r_, cc = divmod(k, self.cols)
            X = self.x0 + cc * (self.cw + self.gap)
            Y = self.y0 + r_ * (self.ch + self.gap)
            u = ramp(t, self.t_fill + self.dur * k / n, 0.16)
            slot = rrect(X, Y, X + self.cw, Y + self.ch, 16)
            c.drawRRect(slot, paint((20, 21, 24), 0.75 * a))
            c.drawRRect(slot, paint((255, 255, 255), 0.12 * a, stroke=3))
            if u <= 0:
                continue
            sx = max(0.02, abs(math.cos((1 - u) * math.pi / 2)))
            c.save()
            c.translate(X + self.cw / 2, Y + self.ch / 2); c.scale(sx, 1.0); c.translate(-(X + self.cw / 2), -(Y + self.ch / 2))
            rgb = CHIP_REDS[(k * 5 + r_) % len(CHIP_REDS)]
            body = rrect(X, Y, X + self.cw, Y + self.ch, 16)
            c.drawRRect(body, lin(X, Y, X + self.cw, Y + self.ch, [mix(rgb, (255, 255, 255), 0.25) + (int(255 * a),),
                                                                   rgb + (int(255 * a),), shade(rgb, 0.6) + (int(255 * a),)],
                                  [0.0, 0.45, 1.0]))
            c.drawRect(skia.Rect.MakeLTRB(X + 10, Y + self.ch * 0.74, X + self.cw - 10, Y + self.ch - 10), paint((240, 236, 228), 0.92 * a))
            c.drawRect(skia.Rect.MakeLTRB(X + 26, Y + self.ch * 0.80, X + self.cw * 0.7, Y + self.ch * 0.84), paint((120, 120, 124), 0.8 * a))
            c.drawRRect(rrect(X + 10, Y + 10, X + self.cw - 10, Y + self.ch * 0.3, 10), paint((255, 255, 255), 0.13 * a))
            c.restore()


class StackBar(It):
    """FY2025 revenue as one lacquered column (bottom up: cars & spare parts, sponsorship/commercial/brand, other),
    filling from the bottom at t_in; the sponsorship segment turns giallo and slides out at t_hi."""
    z = 46

    def __init__(self, x0, y0, x1, y1, shares, t_in, t_hi):
        super().__init__(t_in, None, None, True)
        self.r, self.shares, self.t_hi = (x0, y0, x1, y1), shares, t_hi

    def bounds(self, res):
        x0, y0, x1, y1 = self.r
        return skia.Rect.MakeLTRB(x0 - 400, y0 - 400, x1 + 600, y1 + 400)

    def cues(self):
        return [("slide", self.t_in, 0.16, {}), ("shimmer", self.t_hi, 0.16, {})]

    def seg(self, i):
        x0, y0, x1, y1 = self.r
        h = y1 - y0
        lo = sum(self.shares[:i])
        return y1 - h * (lo + self.shares[i]), y1 - h * lo

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.3)
        if a <= 0.01:
            return
        x0, y0, x1, y1 = self.r
        grow = ease_in_out(ramp(t, self.t_in, 0.8))
        c.drawRRect(rrect(x0 - 40, y0 - 40, x1 + 40, y1 + 40, 30), paint((0, 0, 0), 0.6 * a, blur=40))
        c.drawRRect(rrect(x0 - 30, y0 - 30, x1 + 30, y1 + 30, 26), paint((24, 26, 30), a))
        c.drawRRect(rrect(x0 - 30, y0 - 30, x1 + 30, y1 + 30, 26), paint((255, 255, 255), 0.22 * a, stroke=5))
        cols = [ROSSO, GIALLO, (120, 124, 132)]
        hi = ease_out_cubic(ramp(t, self.t_hi, 0.35))
        top_fill = y1 - (y1 - y0) * grow
        for i in range(3):
            sa, sb = self.seg(i)
            sa = max(sa, top_fill)
            if sa >= sb:
                continue
            rgb = cols[i]
            dx = 0.0
            if i == 1:
                rgb = mix((150, 120, 40), GIALLO, hi)
                dx = 140 * hi
            if i == 0:
                rgb = mix(ROSSO, shade(ROSSO, 0.7), hi)
            r_ = skia.Rect.MakeLTRB(x0 + dx, sa + 6, x1 + dx, sb - 6)
            c.drawRect(r_, lin(x0 + dx, 0, x1 + dx, 0, [mix(rgb, (255, 255, 255), 0.25), rgb, shade(rgb, 0.55)], [0.0, 0.35, 1.0]))
            c.drawRect(skia.Rect.MakeLTRB(x0 + dx + 40, sa + 6, x0 + dx + 90, sb - 6), paint((255, 255, 255), 0.18 * a))
            if i == 1 and hi > 0:
                c.drawRect(r_, paint(GIALLO, 0.4 * hi * a, blur=60))


class Rope(It):
    """Brass stanchions and a red velvet rope (catenary) between them."""
    z = 60

    def __init__(self, xs, base, height, sag, t_in=-5.0):
        super().__init__(t_in, None, None, True)
        self.xs, self.base, self.hgt, self.sag = xs, base, height, sag

    def bounds(self, res):
        return skia.Rect.MakeLTRB(min(self.xs) - 400, self.base - self.hgt - 400, max(self.xs) + 400, self.base + 300)

    def cues(self):
        return [("click", self.t_in + 0.25, 0.25, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.35)
        if a <= 0.01:
            return
        top = self.base - self.hgt
        drop = 220 * (1 - ease_out_cubic(self.appear(t, 0.45)))
        for i in range(len(self.xs) - 1):
            xa, xb = self.xs[i], self.xs[i + 1]
            ya = top + 90 - drop
            p = skia.Path()
            p.moveTo(xa, ya)
            p.quadTo((xa + xb) / 2, ya + self.sag * 2, xb, ya)
            c.drawPath(p, paint((0, 0, 0), 0.6 * a, stroke=120, blur=40))
            c.drawPath(p, paint((120, 8, 20), a, stroke=96))
            c.drawPath(p, paint((200, 30, 46), a, stroke=60))
            q = skia.Path()
            q.moveTo(xa, ya - 18)
            q.quadTo((xa + xb) / 2, ya - 18 + self.sag * 2, xb, ya - 18)
            c.drawPath(q, paint((255, 120, 130), 0.5 * a, stroke=16, blur=6))
        for x in self.xs:
            c.drawOval(skia.Rect.MakeLTRB(x - 190, self.base - 40, x + 190, self.base + 40), paint((0, 0, 0), 0.6 * a, blur=30))
            c.drawOval(skia.Rect.MakeLTRB(x - 170, self.base - 60, x + 170, self.base + 20),
                       lin(x - 170, 0, x + 170, 0, [(120, 84, 30, int(255 * a)), (250, 214, 130, int(255 * a)), (90, 60, 20, int(255 * a))],
                           [0.0, 0.4, 1.0]))
            c.drawRect(skia.Rect.MakeLTRB(x - 34, top + 40 - drop * 0, x + 34, self.base - 40),
                       lin(x - 34, 0, x + 34, 0, [(110, 76, 26, int(255 * a)), (255, 222, 140, int(255 * a)), (100, 66, 20, int(255 * a))],
                           [0.0, 0.4, 1.0]))
            c.drawCircle(x, top + 20, 70, rad(x - 20, top, 80, [(255, 236, 170, int(255 * a)), (180, 130, 50, int(255 * a)),
                                                                 (90, 60, 20, int(255 * a))], [0.0, 0.5, 1.0]))


class Planner(It):
    """The order book as a wall planner: 24 month tiles (Jan 2026 .. Dec 2027) in 4 rows of 6, year labels above
    each year; tiles fill red (booked, with a tick) at their times; alpha per tile for 'towards the end'."""
    z = 46
    MONTHS = "JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC".split()

    def __init__(self, x0, y0, tw_, th_, gx, gy, fills, t_in=-5.0, year_gap=260.0):
        super().__init__(t_in, None, None, True)
        self.x0, self.y0, self.tw, self.th, self.gx, self.gy, self.fills, self.yg = x0, y0, tw_, th_, gx, gy, fills, year_gap
        self.w = 6 * tw_ + 5 * gx

    def tile_xy(self, i):
        yr, m = divmod(i, 12)
        row, cc = divmod(m, 6)
        X = self.x0 + cc * (self.tw + self.gx)
        Y = self.y0 + yr * (2 * self.th + self.gy + self.yg) + self.yg + row * (self.th + self.gy)
        return X, Y

    def height(self):
        return 2 * (2 * self.th + self.gy + self.yg)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.y0 - 300, self.x0 + self.w + 300, self.y0 + self.height() + 300)

    def cues(self):
        ts = sorted(t for t, _ in self.fills.values() if t is not None)
        return [("ticks", ts[0], 0.18, {})] if ts else []

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.35)
        if a <= 0.01:
            return
        for yr in range(2):
            Y = self.y0 + yr * (2 * self.th + self.gy + self.yg)
            dtext(c, res, str(2026 + yr), self.x0, Y + self.yg * 0.62, self.yg * 0.62, "dial", paint((214, 218, 224), 0.95 * a), 0.08, "left")
            c.drawLine(self.x0 + 700, Y + self.yg * 0.42, self.x0 + self.w, Y + self.yg * 0.42, paint((200, 204, 210), 0.35 * a, stroke=6))
        for i in range(24):
            X, Y = self.tile_xy(i)
            tf, alpha = self.fills.get(i, (None, 1.0))
            r_ = rrect(X, Y, X + self.tw, Y + self.th, 22)
            past = tf is None
            c.drawRRect(r_, paint((40, 42, 46) if not past else (26, 27, 30), a))
            c.drawRRect(r_, paint((255, 255, 255), (0.16 if not past else 0.07) * a, stroke=4))
            u = 0.0 if past else ease_out_cubic(ramp(t, tf, 0.2))
            if u > 0:
                k = u * alpha
                c.save()
                c.clipRRect(r_, True)
                c.drawRect(skia.Rect.MakeLTRB(X, Y + self.th * (1 - u), X + self.tw, Y + self.th),
                           lin(X, Y, X + self.tw, Y + self.th, [mix(ROSSO, (255, 255, 255), 0.2) + (int(255 * k * a),),
                                                                ROSSO + (int(255 * k * a),), shade(ROSSO, 0.6) + (int(255 * k * a),)]))
                c.restore()
                tp = skia.Path()
                tx, ty = X + self.tw - 95, Y + self.th * 0.5
                tp.moveTo(tx - 34, ty); tp.lineTo(tx - 8, ty + 28); tp.lineTo(tx + 40, ty - 30)
                c.drawPath(tp, paint((255, 248, 240), 0.95 * k * a, stroke=16))
            m = self.MONTHS[i % 12]
            dtext(c, res, m, X + 44, Y + self.th * 0.5 + self.th * 0.15, self.th * 0.36, "head",
                  paint((236, 238, 242) if not past else (110, 114, 120), 0.95 * a), 0.04, "left")


class FanDeck(It):
    """A paint fan deck (strips of four shades each, pinned at one end) that opens at t_open, and three leather swatches
    with contrast stitching that slide in at t_leather."""
    z = 46
    HUES = [(200, 16, 28), (150, 10, 22), (255, 204, 24), (232, 110, 30), (40, 80, 170), (24, 110, 70), (226, 228, 232),
            (130, 134, 140), (22, 22, 24)]

    def __init__(self, px, py, length, width, a0, a1, t_open, sw_box, t_leather, t_in=-5.0):
        super().__init__(t_in, None, None, True)
        self.px, self.py, self.len, self.wid, self.a0, self.a1, self.t_open = px, py, length, width, a0, a1, t_open
        self.sw_box, self.t_leather = sw_box, t_leather

    def bounds(self, res):
        x0, y0, x1, y1 = self.sw_box
        return skia.Rect.MakeLTRB(min(self.px - 400, x0 - 300), self.py - self.len - 400, max(self.px + self.len + 400, x1 + 300), self.py + 400)

    def cues(self):
        return [("slide", self.t_open, 0.2, {}), ("slide", self.t_leather, 0.14, {})]

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.35)
        if a <= 0.01:
            return
        # leather swatches
        x0, y0, x1, y1 = self.sw_box
        lu = ease_out_cubic(ramp(t, self.t_leather, 0.45))
        if lu > 0:
            sw = (x1 - x0) * 0.62
            for k, (rgb, stitch) in enumerate((((26, 24, 24), GIALLO), ((150, 98, 52), CREAM), ((156, 14, 24), (250, 246, 236)))):
                X = x0 + k * (x1 - x0 - sw) / 2
                Y = y0 + k * (y1 - y0 - sw) / 2 + 200 * (1 - lu)
                r_ = rrect(X, Y, X + sw, Y + sw, 30)
                c.drawRRect(rrect(X + 20, Y + 40, X + sw + 20, Y + sw + 40, 30), paint((0, 0, 0), 0.6 * a * lu, blur=40))
                c.save(); c.clipRRect(r_, True)
                pp = skia.Paint(AntiAlias=True)
                pp.setAlphaf(a * lu)
                pp.setColorFilter(skia.ColorFilters.Blend(col(rgb, 255), skia.BlendMode.kMultiply))
                tile_rect(c, tex(res, "leather", 256), r_.rect(), BOARD.LEATHER_W, 0, 0, pp)
                c.drawRect(r_.rect(), lin(X, Y, X + sw, Y + sw, [(255, 255, 255, int(40 * a * lu)), (0, 0, 0, 0), (0, 0, 0, int(90 * a * lu))]))
                c.restore()
                sp = paint(stitch, 0.9 * a * lu, stroke=10)
                sp.setPathEffect(skia.DashPathEffect.Make([34, 22], 0))
                c.drawRRect(rrect(X + 50, Y + 50, X + sw - 50, Y + sw - 50, 18), sp)
        # the fan
        u = ease_out_back(min(1.0, max(0.0, (t - self.t_open) / 0.7))) if t >= self.t_open else 0.0
        n = len(self.HUES)
        for i in range(n):
            ang = self.a0 + (self.a1 - self.a0) * (i / (n - 1)) * u
            c.save()
            c.translate(self.px, self.py); c.rotate(ang)
            L, Wd = self.len, self.wid
            c.drawRRect(rrect(10, -Wd / 2 + 20, L + 10, Wd / 2 + 20, 24), paint((0, 0, 0), 0.45 * a, blur=26))
            c.drawRRect(rrect(-Wd * 0.3, -Wd / 2, L, Wd / 2, 24), paint((246, 244, 238), a))
            base = self.HUES[i]
            for j in range(4):
                k = 0.55 + 0.17 * j
                rgb = shade(base, k) if sum(base) > 120 else mix(base, (90, 90, 96), j * 0.15)
                cx0 = L * (0.18 + 0.205 * j)
                c.drawRect(skia.Rect.MakeLTRB(cx0, -Wd / 2 + 22, cx0 + L * 0.19, Wd / 2 - 22), paint(rgb, a))
            c.drawRRect(rrect(-Wd * 0.3, -Wd / 2, L, Wd / 2, 24), paint((0, 0, 0), 0.25 * a, stroke=4))
            c.restore()
        c.drawCircle(self.px, self.py, 56, rad(self.px - 14, self.py - 14, 64, [(255, 230, 160, int(255 * a)), (150, 110, 40, int(255 * a))]))


class Band(Item):
    """Bottom (top=False): from y down, the carbon wall again (world-anchored), darkened, so the captions and the fixed
    lines sit on the wall and nothing of the story shows through. Top (top=True): a dark fade (the player's icons)."""
    z = 95

    def __init__(self, y, top, soft=0.022):
        super().__init__(-5.0, None, None, False)
        self.y, self.top, self.soft = y, top, soft

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, H = size.width(), size.height()
        m = c.getTotalMatrix()
        c.save(); c.resetMatrix()
        if self.top:
            y0, y1 = H * (self.y + self.soft / 2), H * (self.y - self.soft / 2)
            r = skia.Rect.MakeLTRB(0, 0, W, y0)
        else:
            y0, y1 = H * (self.y - self.soft / 2), H * (self.y + self.soft / 2)
            r = skia.Rect.MakeLTRB(0, y0, W, H)
        c.saveLayer(r, None)
        c.drawRect(r, paint(BG, 1.0))
        c.save(); c.clipRect(r); c.setMatrix(m)
        pp = skia.Paint(AntiAlias=True)
        pp.setAlphaf(0.55)
        tile_rect(c, tex(res, "carbon", 512), res.view, BOARD.CARBON_W, 0, 0, pp)
        c.restore()
        if not self.top:
            c.drawRect(r, lin(0, y0, 0, H, [(0, 0, 0, 60), (0, 0, 0, 40), (0, 0, 0, 160)], [0.0, 0.3, 1.0]))
        else:
            c.drawRect(r, paint((0, 0, 0), 0.4))
        mk = lin(0, y0, 0, y1, [(0, 0, 0, 0), (0, 0, 0, 255)])
        mk.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(skia.Rect.MakeLTRB(0, min(y0, y1), W, max(y0, y1)), mk)
        c.restore()
        c.restore()


class Disclaimer(Item):
    """The fixed lines just under the scene, all film long."""
    z = 97

    def __init__(self, lines, frac_y=0.684, size_frac=0.0135, gap=0.022):
        super().__init__(-5.0, None, None, False)
        self.lines, self.fy, self.fs, self.gap = lines, frac_y, size_frac, gap

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, H = size.width(), size.height()
        c.save(); c.resetMatrix()
        fs = min([H * self.fs] + [fit(res, s, 0.78 * W, "noteb", 0.03) for s in self.lines])
        for i, s in enumerate(self.lines):
            x, y = 0.465 * W, H * (self.fy + i * self.gap)
            dtext(c, res, s, x, y, fs, "noteb", paint((0, 0, 0), 0.85, blur=fs * 0.25), 0.03, "center")
            dtext(c, res, s, x, y, fs, "noteb", paint((226, 228, 232), 0.92), 0.03, "center")
        c.restore()


# ------------------------------------------------------------------ build
def build_film(doc):
    global LOOP
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    # the delivered video has round(dur * fps) - 3 frames (the AAC mux's -shortest drops the last three)
    LOOP = (round(dur * 30) - 3) / 30
    BOARD.make()
    look = dict(board="carbon.png", bg=BG, grade=(1.0, 1.0, 1.02), grain=0.022, glow=0.30, vignette=0.6, curve=0.22, dim=DIM)
    film = Film(dur, fps=30, look=look)
    kit.use_look("night")
    film.fade_in, film.fade_out = 0.0, 0.0                       # the last frame IS the first frame
    film.room_tone = [[0, dur]]
    add = film.add
    film._frames = []
    film._labels = []

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.24, zmax=1.6, radius=None, anchor="center"):
        """Camera key that frames the world box x0..x1, y0..y1 between LEFT_F..RIGHT_F and TOP_F..BOT_F (anchor 'top':
        when the box is width-limited its top edge sits at TOP_F instead of the box being centred)."""
        zw, zh = (RIGHT_F - LEFT_F) * FW / (x1 - x0), (BOT_F - TOP_F) * FH / (y1 - y0)
        z = min(zmax, zw, zh) * k
        film._frames.append((round(t, 2), round(zw, 3), round(zh, 3)))
        cx = (x0 + x1) / 2 + (0.5 - (LEFT_F + RIGHT_F) / 2) * FW / z
        cy = (y0 + y1) / 2 + (0.5 - (TOP_F + BOT_F) / 2) * FH / z
        if anchor == "top":
            cy = y0 + (0.5 - TOP_F) * FH / z
        film.cam(t, cx, cy, z, rot)
        lx, ly = light or ((x0 + x1) / 2, (y0 + y1) / 2)
        film.focus(t, lx, ly, radius or 0.66 * FH / z, strength)
        return z

    def lab(*a, **kw):
        it = add(Label(*a, **kw))
        film._labels.append(it)
        return it

    world = Atelier()
    film.items[film.items.index(film.board)] = world
    film.board = world
    hold0 = math.ceil((dur - 0.6) * 30) / 30                     # the last 0.6 s hold the frame-0 key

    # ------------------------------------------------------------ word times
    t1_one, t1_euros, t1_car = W(1, "One"), W(1, "euros"), W(1, "car")
    t2_ferrari, t2_twenty, t2_fewer, t2_how = W(2, "Ferrari"), W(2, "twenty"), W(2, "fewer"), W(2, "How")
    t3_shipped, t3_thirteen, t3_cars = W(3, "shipped"), W(3, "thirteen"), W(3, "cars")
    t4_one, t4_fewer, t4_year = W(4, "one"), W(4, "fewer"), W(4, "year")
    t5_revenue, t5_seven, t5_point = W(5, "revenue"), W(5, "seven"), W(5, "point")
    t5_seven2 = W(5, "seven", 1)
    t6_net, t6_five, t6_one = W(6, "Net"), W(6, "five"), W(6, "one")
    t7_divide, t7_cars, t7_one, t7_each = W(7, "Divided"), W(7, "cars"), W(7, "one"), W(7, "each")
    t8_counts, t8_spons, t8_formula, t8_brand = W(8, "counts"), W(8, "sponsorship"), W(8, "Formula"), W(8, "brand")
    t9_trick, t9_builds, t9_fewer, t9_want, t9_purpose = W(9, "trick"), W(9, "builds"), W(9, "fewer"), W(9, "want"), W(9, "purpose")
    t10_order, t10_end, t10_twenty = W(10, "order"), W(10, "end"), W(10, "twenty")
    t11_wait, t11_pricier, t11_pers = W(11, "wait"), W(11, "pricier"), W(11, "personalization")
    t12_lesson, t12_scarcity, t12_pricing = W(12, "lesson"), W(12, "scarcity"), W(12, "pricing")
    t13_selling, t13_less, t13_ferrari, t13_makes = W(13, "Selling"), W(13, "less"), W(13, "Ferrari"), W(13, "makes")

    # ============================================================ the atelier: bays and light bars
    for (x, r) in ((XL, R0), (XL, R1), (XL, R2), (XL, R3), (XR, R0), (XR, R1), (XR, R2), (XR, R3)):
        add(Bay(x, r))
        add(LightBar(x, r + 330, 2700, 2700, 1.0))

    # ============================================================ A: the hook (frame 0, lines 1, 2, 13)
    xa = XL
    lab("HOW DOES FERRARI MAKE", xa, R0 + 1060, 400, "head", "cream", track=0.03, max_w=3150, z=72)
    n1 = lab(F.PER_CAR_TXT, xa, R0 + 2230, 1150, "fig", "gold", track=0.0, max_w=3200, z=74, halo=0.6)
    n1.shine = t1_one - 0.05
    q2 = lab("PER CAR?", xa, R0 + 2830, 500, "head", "cream", track=0.05, max_w=3000, z=72)
    q2.shine = t2_how - 0.1
    sub = lab(F.PER_CAR_SUB_TXT + "  \u00b7  " + F.FY_TXT, xa, R0 + 3120, 180, "noteb", "mute", track=0.05, max_w=3100, z=74)
    sub.shine = t2_twenty - 0.1
    car_len = 3100.0
    ga = R0 + 4560
    add(Plinth(xa - 1720, ga, xa + 1720, R0 + 5640))
    add(Car(xa - car_len / 2, ga, car_len, sweeps=[0.05, t2_ferrari - 0.1, t2_fewer - 0.3], reflect=True))
    lab("FEWER CARS SOLD IN " + str(F.FY), xa, R0 + 5180, 190, "head", "pink", t_in=t2_fewer - 0.1, track=0.08, max_w=3000, z=74,
        t_out=L(3) + 0.6)
    a_box = (XL - 1700, R0 + 640, XL + 1700, R0 + 4980)
    a_box2 = (XL - 1700, R0 + 640, XL + 1700, R0 + 5300)

    # ============================================================ B: the year's cars (lines 3, 4)
    xb = XL
    sc = 0.98
    gw = BOARD.GRID_COLS * BOARD.CELL_W * sc
    gh = BOARD.GRID_ROWS * BOARD.CELL_H * sc
    gx0, gy0 = xb - gw / 2, R1 + 1900
    grid = add(CarGrid(gx0, gy0, sc, t_gap=t4_one - 0.05, t_sheen=t3_thirteen + 0.6))
    lab(F.SHIP25_TXT, xb, R1 + 1250, 720, "fig", "cream", t_in=L(3) - 0.3, t_land=t3_thirteen + 0.45, track=0.0, max_w=3100, z=74)
    lab("CARS SHIPPED  \u00b7  " + F.FY_TXT, xb, R1 + 1540, 220, "head", "cream", t_in=L(3) - 0.2, track=0.06, max_w=3100, z=74)
    lab(F.ICON_KEY_TXT, xb, R1 + 1745, 170, "noteb", "mute", t_in=L(3) - 0.2, track=0.06, max_w=3000, z=74)
    gb = grid.gap_box()
    ly = gy0 + gh + 640
    lab(F.SHIP_DIFF_TXT, xb - 900, ly, 540, "fig", "pink", t_in=E(3) + 0.1, t_land=t4_one + 0.1, track=0.0, z=74)
    lab("VS " + F.SHIP24_TXT + " IN 2024", xb - 230, ly - 250, 220, "head", "cream", t_in=t4_fewer - 0.1, track=0.05, align="left",
        max_w=1700, z=74)
    lab(F.SHIP_PCT_TXT + "  \u00b7  1 CAR IN " + str(F.ONE_IN), xb - 230, ly - 10, 180, "noteb", "mute", t_in=t4_fewer + 0.1, track=0.05,
        align="left", max_w=1700, z=74)
    add(Ring((gb[0] + gb[2]) / 2, (gb[1] + gb[3]) / 2, (gb[2] - gb[0]) * 0.72, (gb[3] - gb[1]) * 1.5 + 90, t4_fewer + 0.05, width=22))
    b_box = (XL - 1700, R1 + 650, XL + 1700, gy0 + gh + 90)
    b_box_low = (XL - 1700, gy0 + gh - 1300, XL + 1700, ly + 120)
    b_close = (gx0 + 300, gy0 + 700, gx0 + 815, gy0 + 900)

    # ============================================================ C: the dashboard (lines 5, 6)
    xc = XL
    lab("2025 VS 2024", xc, R2 + 820, 300, "head", "cream", t_in=L(5) - 0.3, track=0.08, max_w=3000, z=74)
    lab("CARS SHIPPED " + F.SHIP_PCT_TXT, xc, R2 + 1100, 200, "head", "pink", t_in=L(5) - 0.2, track=0.06, max_w=3000, z=74)
    dr = 720.0
    dcy = R2 + 2320
    lab("REVENUE", xc - 820, dcy - dr - 130, 190, "head", "cream", t_in=L(5) - 0.3, track=0.08, max_w=1500, z=74)
    lab("NET PROFIT", xc + 820, dcy - dr - 130, 190, "head", "cream", t_in=L(5) - 0.15, track=0.08, max_w=1500, z=74)
    add(Dial(xc - 820, dcy, dr, F.REV_CHG_PCT, t5_seven - 0.05, "REVENUE", t_in=L(5) - 0.3))
    add(Dial(xc + 820, dcy, dr, F.NP_CHG_PCT, t6_five - 0.05, "NET PROFIT", t_in=L(5) - 0.15))
    lab(F.REV_PCT_TXT, xc - 820, dcy + dr * 0.58, 330, "head", "giallo", t_in=L(5) - 0.25, t_land=t5_seven, track=0.0, z=74, halo=0.5)
    lab(F.NP_PCT_TXT, xc + 820, dcy + dr * 0.58, 330, "head", "giallo", t_in=L(5) - 0.1, t_land=t6_five, track=0.0, z=74, halo=0.5)
    vy = dcy + dr + 640
    lab(F.EUR + f"{F.REV_BN_TXT_VAL}", xc - 820, vy, 520, "fig", "cream", t_in=t5_revenue, t_land=t5_seven2, track=0.0, z=74)
    lab(F.EUR + f"{F.NP_2025_M / 1000:.1f}", xc + 820, vy, 520, "fig", "cream", t_in=t6_net, t_land=t6_one, track=0.0, z=74)
    lab("BILLION", xc - 820, vy + 250, 200, "head", "cream", t_in=t5_point, track=0.1, z=74)
    lab("BILLION", xc + 820, vy + 250, 200, "head", "cream", t_in=t6_one, track=0.1, z=74)
    lab(F.REV_EXACT_TXT, xc - 820, vy + 470, 150, "noteb", "mute", t_in=t5_point + 0.2, track=0.03, max_w=1500, z=74)
    lab(F.NP_EXACT_TXT, xc + 820, vy + 470, 150, "noteb", "mute", t_in=t6_one + 0.2, track=0.03, max_w=1500, z=74)
    c_box = (XL - 1700, R2 + 520, XL + 1700, vy + 560)
    c_box_l = (XL - 1700, R2 + 600, XL + 600, vy + 560)

    # ============================================================ D: the division (line 7)
    xd = XL
    lab(F.DIVIDE_TXT, xd, R3 + 900, 300, "head", "cream", t_in=L(7) - 0.3, track=0.03, max_w=3150, z=74)
    lab(F.APPROX + " " + F.PER_CAR_TXT, xd, R3 + 1900, 760, "fig", "gold", t_in=L(7) - 0.2, t_land=t7_one, track=0.0, max_w=3150, z=74)
    lab("EACH", xd, R3 + 2200, 220, "head", "cream", t_in=t7_each - 0.05, track=0.2, z=74)
    cw, chh, cg = 196.0, 236.0, 30.0
    bw = 13 * cw + 12 * cg
    chips = add(ChipBoard(xd - bw / 2, R3 + 2520, 13, 9, cw, chh, cg, t7_one - 0.75, 0.7, t_in=L(7) - 0.2))
    lab(F.CHIP_KEY_TXT, xd, chips.y0 + chips.h + 330, 190, "noteb", "cream", t_in=t7_one + 0.2, track=0.05, max_w=3100, z=74)
    lab(F.ARITH_TXT + "  \u00b7  " + F.FY_TXT, xd, chips.y0 + chips.h + 560, 160, "noteb", "mute", t_in=t7_each, track=0.03, max_w=3100,
        z=74)
    d_box = (XL - 1700, R3 + 560, XL + 1700, chips.y0 + chips.h + 620)

    # ============================================================ E: the revenue bar (line 8)
    xe = XR
    lab("NOT ALL FROM CARS", xe, R3 + 950, 400, "head", "cream", t_in=L(8) - 0.3, track=0.04, max_w=3150, z=74)
    lab("FY2025 REVENUE  \u00b7  " + F.EUR + f"{F.REV_2025_M:,}M", xe, R3 + 1220, 180, "noteb", "mute", t_in=L(8) - 0.2, track=0.05,
        max_w=3100, z=74)
    bx0, bx1, by0, by1 = xe - 1500, xe - 760, R3 + 1500, R3 + 5000
    sb = add(StackBar(bx0, by0, bx1, by1, [F.SHARE_CARS, F.SHARE_SPONSOR, F.SHARE_OTHER], L(8) - 0.25, t8_spons - 0.05))
    lx = xe - 560
    ca, cb = sb.seg(0)
    lab("CARS &", lx, (ca + cb) / 2 - 330, 240, "head", "cream", t_in=L(8) - 0.1, track=0.04, align="left", z=74)
    lab("SPARE PARTS", lx, (ca + cb) / 2 - 80, 240, "head", "cream", t_in=L(8) - 0.1, track=0.04, align="left", max_w=1950, z=74)
    lab(F.CARS_PARTS_TXT, lx, (ca + cb) / 2 + 300, 330, "fig", "cream", t_in=L(8), track=0.0, align="left", z=74)
    sa_, sb_ = sb.seg(1)
    lab("SPONSORSHIP,", lx, sa_ + 120, 230, "head", "giallo", t_in=t8_spons - 0.05, track=0.04, align="left", max_w=1950, z=74)
    lab("F1 & BRAND", lx, sa_ + 370, 230, "head", "giallo", t_in=t8_formula - 0.05, track=0.04, align="left", max_w=1950, z=74)
    lab(F.SPONSOR_TXT + "  " + F.SPONSOR_PCT_TXT, lx, sa_ + 720, 330, "fig", "giallo", t_in=t8_brand - 0.05, track=0.0, align="left",
        max_w=1950, z=74)
    lab("THE " + F.PER_CAR_TXT + " A CAR", lx, by1 - 330, 190, "noteb", "mute", t_in=t8_brand + 0.2, track=0.04, align="left",
        max_w=1950, z=74)
    lab("COUNTS ALL THREE", lx, by1 - 110, 190, "noteb", "mute", t_in=t8_brand + 0.2, track=0.04, align="left", max_w=1950, z=74)
    oa, ob = sb.seg(2)
    lab("OTHER " + F.OTHER_TXT, lx, oa - 40, 160, "noteb", "mute", t_in=L(8), track=0.05, align="left", z=74)
    e_box = (XR - 1700, R3 + 600, XR + 1700, by1 + 150)

    # ============================================================ F: the velvet rope (line 9)
    xf = XR
    lab("SUPPLY BELOW DEMAND", xf, R2 + 1000, 380, "head", "cream", t_in=t9_trick - 0.05, track=0.04, max_w=3150, z=74)
    lab("ON PURPOSE", xf, R2 + 1600, 480, "fig", "gold", t_in=t9_purpose - 0.05, track=0.04, max_w=3100, z=74, sound="impact")
    fcar = 2900.0
    add(Plinth(xf - 1650, R2 + 3500, xf + 1650, R2 + 3990))
    add(Car(xf - fcar / 2, R2 + 3500, fcar, reflect=True, body=(236, 178, 10), sweeps=[t9_want - 0.2]))
    add(Rope([xf - 1450, xf, xf + 1450], R2 + 3800, 900, 140, t_in=L(9) - 0.2))
    add(Plaque(xf - 1560, R2 + 4100, xf + 1560, R2 + 5150, t_in=t9_fewer))
    lab("\u201cCAREFULLY-MANAGED", xf, R2 + 4520, 230, "serif", "ink", t_in=t9_fewer + 0.2, track=0.01, max_w=2800, z=74)
    lab("VOLUME STRATEGY\u201d", xf, R2 + 4800, 230, "serif", "ink", t_in=t9_fewer + 0.2, track=0.01, max_w=2800, z=74)
    lab(F.CEO_TXT, xf, R2 + 5000, 150, "noteb", "ink", t_in=t9_fewer + 0.3, track=0.05, max_w=2700, z=74)
    f_box = (XR - 1700, R2 + 640, XR + 1700, R2 + 5200)

    # ============================================================ G: the order book (line 10) + the fan (line 11)
    xg = XR
    lab("ORDER BOOK", xg, R1 + 880, 380, "head", "cream", t_in=L(10) - 0.3, track=0.06, max_w=3150, z=74)
    tw_, th_, gxp, gyp = 440.0, 260.0, 36.0, 30.0
    pw = 6 * tw_ + 5 * gxp
    fills = {0: (None, 1.0)}
    t_f0, t_f1 = L(10) + 0.15, t10_twenty + 0.05
    for i in range(1, 24):
        tf = t_f0 + (t_f1 - t_f0) * (i - 1) / 22
        alpha = {21: 0.75, 22: 0.5, 23: 0.28}.get(i, 1.0)
        fills[i] = (tf, alpha)
    plan = add(Planner(xg - pw / 2, R1 + 1000, tw_, th_, gxp, gyp, fills, t_in=L(10) - 0.25, year_gap=220.0))
    py1 = plan.y0 + plan.height()
    lab("BOOKED INTO LATE " + str(F.ORDER_BOOK_YEAR), xg, py1 + 300, 280, "head", "rosso", t_in=t10_twenty - 0.1, track=0.05,
        max_w=3150, z=74)
    lab(F.ORDER_SRC_TXT, xg, py1 + 500, 150, "noteb", "mute", t_in=t10_twenty + 0.1, track=0.05, max_w=3100, z=74)
    g_box = (XR - 1700, R1 + 600, XR + 1700, py1 + 560)
    fy0 = py1 + 700
    lab("RICHER MIX  \u00b7  PERSONALIZATIONS", xg, fy0 + 150, 220, "head", "cream", t_in=t11_wait - 0.05, track=0.04, max_w=3150, z=74)
    add(FanDeck(xg - 1380, fy0 + 1560, 1350, 190, -8.0, -70.0, t11_wait + 0.05,
                (xg + 150, fy0 + 380, xg + 1550, fy0 + 1560), t11_pricier - 0.05, t_in=L(11) - 0.3))
    lab("CARS & SPARE PARTS REVENUE " + F.CARS_PARTS_PCT_TXT, xg, fy0 + 1900, 200, "noteb", "giallo", t_in=t11_pers + 0.1, track=0.04,
        max_w=3150, z=74)
    lab("WITH " + F.SHIP_PCT_TXT + " CARS  \u00b7  FY2025", xg, fy0 + 2110, 160, "noteb", "mute", t_in=t11_pers + 0.2,
        track=0.05, max_w=3100, z=74)
    g_full = (XR - 1700, R1 + 500, XR + 1700, fy0 + 2190)

    # ============================================================ H: the lesson (lines 12, 13)
    xh = XR
    lab("THE LESSON", xh, R0 + 1050, 420, "head", "cream", t_in=t12_lesson - 0.15, track=0.08, max_w=3000, z=74)
    add(Plaque(xh - 1600, R0 + 1400, xh + 1600, R0 + 3300, t_in=t12_lesson))
    lab("SCARCITY", xh, R0 + 2320, 560, "fig", "ink", t_in=t12_scarcity - 0.05, track=0.04, max_w=2900, z=74)
    lab("= PRICING POWER", xh, R0 + 2900, 330, "head", "inkred", t_in=t12_pricing - 0.1, track=0.05, max_w=2900, z=74)
    lab("SELL LESS THAN PEOPLE WANT", xh, R0 + 3800, 250, "head", "cream", t_in=L(13) - 0.25, write=0.5, track=0.05, max_w=3100, z=74)
    lab("EDUCATION, NOT ADVICE", xh, R0 + 4080, 150, "noteb", "mute", t_in=L(13), track=0.06, z=74)
    add(Plinth(xh - 1150, R0 + 4780, xh + 1150, R0 + 5300))
    add(Car(xh - 950, R0 + 4780, 1900, reflect=True, sweeps=[t12_scarcity]))
    h_box = (XR - 1700, R0 + 640, XR + 1700, R0 + 5000)

    # ============================================================ camera
    boxWide = (XL - HW - 250, R0 - 300, XR + HW + 250, R1 + 5900)
    z0 = frame(0.0, *a_box, rot=-0.1, strength=0.18, light=(XL, R0 + 2600))
    frame(t1_car, *a_box, rot=-0.06, k=1.02, strength=0.18, light=(XL, R0 + 2600))
    frame(t2_ferrari + 0.2, *a_box2, rot=0.05, k=1.0, strength=0.18, light=(XL, R0 + 4000))
    frame(t2_fewer + 0.1, *a_box2, rot=0.02, k=1.04, strength=0.18, light=(XL, R0 + 4300))
    frame(t2_how - 0.05, *a_box2, rot=-0.02, k=1.03, strength=0.18, light=(XL, R0 + 2800))
    frame(E(2) + 0.3, *b_close, rot=0.3, zmax=6.0, strength=0.2, light=(gx0 + 560, gy0 + 800))
    frame(t3_thirteen - 0.05, *b_close, rot=0.25, zmax=6.0, k=0.85, strength=0.2, light=(gx0 + 560, gy0 + 800))
    frame(t3_thirteen + 0.75, *b_box, rot=0.06, strength=0.2)
    frame(E(3) + 0.05, *b_box, rot=0.04, k=1.01, strength=0.2)
    frame(t4_fewer + 0.1, *b_box_low, rot=-0.04, strength=0.22, light=(XL, gy0 + gh))
    frame(E(4) + 0.05, *b_box_low, rot=-0.02, k=1.02, strength=0.22, light=(XL, gy0 + gh))
    frame(L(5) + 0.3, *c_box, rot=0.08, strength=0.22)
    frame(t5_point + 0.3, *c_box, rot=0.05, k=1.02, strength=0.22, light=(XL - 820, dcy + 300))
    frame(L(6) + 0.3, *c_box, rot=0.03, k=1.02, strength=0.22, light=(XL + 820, dcy + 300))
    frame(E(6) + 0.05, *c_box, rot=0.0, k=1.035, strength=0.22, light=(XL + 820, dcy + 300))
    frame(L(7) + 0.3, *d_box, rot=-0.08, strength=0.22)
    frame(E(7) + 0.05, *d_box, rot=-0.05, k=1.025, strength=0.22)
    frame(L(8) + 0.3, *e_box, rot=0.08, strength=0.22)
    frame(E(8) + 0.05, *e_box, rot=0.05, k=1.025, strength=0.22, light=(XR, sa_ + 300))
    frame(L(9) + 0.3, *f_box, rot=-0.08, strength=0.22)
    frame(E(9) + 0.05, *f_box, rot=-0.05, k=1.025, strength=0.22)
    frame(L(10) + 0.3, *g_box, rot=0.08, strength=0.22)
    frame(E(10) + 0.05, *g_box, rot=0.05, k=1.02, strength=0.22)
    frame(L(11) + 0.3, *g_full, rot=-0.06, strength=0.22, light=(XR, fy0 + 1100))
    frame(E(11) + 0.05, *g_full, rot=-0.04, k=1.02, strength=0.22, light=(XR, fy0 + 1100))
    frame(L(12) + 0.3, *h_box, rot=0.08, strength=0.22)
    frame(E(12) + 0.05, *h_box, rot=0.05, k=1.025, strength=0.22)
    frame(t13_less + 0.25, *h_box, rot=0.03, k=1.04, strength=0.22)
    t_wide = max(t13_less + 0.8, t13_ferrari)
    frame(t_wide, *boxWide, rot=-0.06, strength=0.3, radius=0.62 * FH / 0.3, light=(0, R1))
    frame(t_wide + 0.35, *boxWide, rot=-0.08, k=1.03, strength=0.3, radius=0.62 * FH / 0.3, light=(0, R1))
    t_A = hold0 - 0.06
    frame(t_A, *a_box, rot=-0.1, strength=0.18, light=(XL, R0 + 2600))

    def wob(t):
        hx = 7 * math.sin(t * 0.83 + 1.3) + 4 * math.sin(t * 1.71 + 0.2) + 2.5 * math.sin(t * 3.3)
        hy = 6 * math.sin(t * 0.67 + 2.1) + 3.5 * math.sin(t * 1.93 + 1.1) + 2 * math.sin(t * 2.9 + 0.5)
        hr = 0.12 * math.sin(t * 0.51 + 0.4) + 0.05 * math.sin(t * 1.37)
        return hx, hy, hr
    k0 = [k for k in film.cam_keys if k[0] == 0.0][0]
    w0 = wob(0.0)
    n0 = int(math.ceil((dur - 0.6) * 30))
    hold = [n / 30 for n in range(n0, int(math.floor(dur * 30)) + 1)] + [dur]
    assert t_wide + 0.4 < t_A < hold[0] - 0.05, ("no room for the loop", t_wide, t_A, hold[0])
    for th_ in hold:
        w1 = wob(th_)
        film.cam_keys.append((th_, k0[1] + (w0[0] - w1[0]) / k0[3], k0[2] + (w0[1] - w1[1]) / k0[3], k0[3], k0[4] + w0[2] - w1[2]))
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

    film.cue("impact", t1_one + 0.02, 0.12)
    film.cue("impact", t3_thirteen + 0.02, 0.12)
    film.cue("impact", t7_one + 0.02, 0.15)
    film.cue("shimmer", t7_one - 0.05, 0.12)
    film.cue("boom", t9_purpose + 0.05, 0.1)
    film.cue("shimmer", t12_scarcity, 0.12)
    auto = [x for x in film.all_cues() if x["type"] == "whoosh" and x["gain"] >= 0.3]
    film.auto_whoosh = False
    starts = [L(i) for i in sorted(doc.seg)]
    for x in auto:
        t_w, g_w = max(0.0, x["t"] - 0.08), round(min(0.4, 0.55 * x["gain"]), 2)
        for s in starts:                                  # keep the whoosh off the first word of a line
            if t_w + 0.15 <= s <= t_w + 0.55:
                t_w, g_w = max(0.0, s - 0.5), min(g_w, 0.3)
            elif t_w - 0.4 <= s < t_w + 0.15:
                g_w = min(g_w, 0.18)
        film.cue("whoosh", t_w, g_w)
    film._z0 = z0
    film._hits = dict(t0=0.0, l1=E(1) - 0.2, l2=t2_how + 0.2, l3=t3_cars + 0.5, l4=t4_year + 0.3, l5=t5_point + 0.6,
                      l6=t6_one + 0.6, l7=t7_each + 0.4, l8=t8_brand + 0.5, l9=t9_purpose + 0.5, l10=t10_twenty + 0.6,
                      l11=t11_pers + 0.6, l12=t12_pricing + 0.5, l13=t13_less + 0.5, wide=t_wide + 0.3, end=dur - 0.2)
    film._timing_report = T.report()
    film._boxes = dict(A=a_box, A2=a_box2, B=b_box, BL=b_box_low, C=c_box, D=d_box, E=e_box, F=f_box, G=g_box, G2=g_full,
                       H=h_box, WIDE=boxWide, B_LOW=b_box_low)
    return film
