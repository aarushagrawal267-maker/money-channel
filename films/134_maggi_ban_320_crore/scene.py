"""134: WHY WAS MAGGI BANNED? NESTLE BURNED RS 320 CRORE OF IT.  Vertical Short (1080x1920) on this film's own world,
A KIRANA LANE AT NIGHT (make_board.py textures): a row of corner shops after closing, each bay a corrugated steel rolling
shutter in faded enamel (maroon, blue, green, ochre, grey) under a buzzing tube light, on a lime-washed lane wall;
one bay open on a steel shelf of plain instant-noodle packs; and, at the end of the lane, the white-hot mouth of a
cement plant's furnace in firebrick. No Maggi or Nestle logo or packaging anywhere: every pack is a plain pillow pack.

  THE IDEA    the market is a shop shelf, 1 PACK = 1% OF THE MARKET: 77 turmeric-yellow packs of 100 (Jan 2015); they
              fall off when the regulator's order comes and the shutter rolls down; the order (FSSAI, 'unsafe and
              hazardous') and Nestle's statement ('completely safe') are pasted on the shutter side by side. The stock
              is a wall of recalled cartons, 1 CARTON = RS 10 CRORE (21 from the market + 11 from factories and
              depots = 32), that rides a chute into the furnace. The court's title page is pasted on the next shutter
              (its real words 'liable to be set aside'); three sample bags get their CLEARED ticks; then the same
              shutter rolls up on the same shelf, now full of rival packs, and 42, then 51 of the 100 turn yellow.
  THE TYPE    Rozha One (the figures, like a sign-painter's display serif), Saira Extra Condensed ExtraBold (headings
              painted on the shutters), Hind Bold (labels), Special Elite (the typed notices), Kalam Bold (the
              shopkeeper's ledger). Cream = type; turmeric = Maggi and its figures; red = the ban; green = cleared.
              Every figure from facts.py; a placeholder until the word is spoken, then the figure lands whole.
  Layout (x: XL / XR columns, y: tops of the rows, y down; each cluster is one shop bay):
      XL  A hook, the fire (R0)        1, 2, 14 | H a shut bay (R0)          (decor)
      XL  B the shop shelf (R1)        3-6, 11-12 | G the ledger (R1)        13, 14
      XL  C the cartons (R2)           7        | F the three labs (R2)      10
      XL  D the furnace (R3)           8        | E the court (R3)          9
Camera: A -> B (shelf, FSSAI, Nestle) -> C -> D -> E -> F -> B -> G -> wide over the top rows -> A = the frame-0 key;
the last 0.6 s hold it frame by frame (the handheld wobble cancelled, as in 128-133). World units are 4K px at zoom 1;
a vertical frame at zoom z shows 3840/z x 6827/z. Resting frames keep lettering between 8 % and 64 % of the height
and 6 % and 86.5 % of the width; Band redraws the lane wall below 65.5 % and a dark fade above 6.1 % (captions, the
fixed lines, the player's icons).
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
from engine import (SAMPLING, Board, Film, Item, ease_in_out, ease_out_back, ease_out_cubic, paint, ramp,  # noqa: E402
                    text_width)

# ------------------------------------------------------------------ the look
BG = (7, 8, 11)
DIM = (2, 2, 4)
CREAM = (246, 238, 220)
CREAM_L = (255, 252, 242)
TURM = (247, 192, 44)
TURM_L = (255, 230, 140)
RED = (236, 76, 58)
RED_L = (255, 160, 130)
GREEN = (96, 214, 128)
GREEN_L = (190, 255, 205)
MUTE = (200, 194, 182)
HOT = (255, 238, 205)
INK = (36, 31, 27)
INK_M = (122, 112, 100)
INK_RED = (172, 36, 30)
INK_BLUE = (28, 58, 120)
STAMP_RED = (196, 38, 34)
TUBE = (214, 244, 238)
STEEL = (120, 126, 130)
STEEL_D = (52, 56, 60)

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.08, 0.64        # a framed box sits between 8 % and 64 % of the height
LEFT_F, RIGHT_F = 0.06, 0.865    # ... and between 6 % and 86.5 % of the width

# ------------------------------------------------------------------ geography (world px, y down)
XL, XR = -2300.0, 2300.0
RP = 6300.0                                            # row pitch
R0, R1, R2, R3 = 0.0, RP, 2 * RP, 3 * RP
HW = 1750.0                                            # half width of a bay
HOUSE = 420.0                                          # the shutter's roll housing at the top of a bay
FLOOR = 5300.0                                         # the bay's floor (from the row top)
SLAT = BOARD.SLAT                                      # one shutter slat = 128 world px
PACK_W, PACK_H = 280.0, 198.0                          # a pack on the shelf
CART_W, CART_H = 360.0, 280.0                          # a recalled carton


# ------------------------------------------------------------------ helpers (as in films 120-133)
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


def slat_bands(c, x0, y0, x1, y1, a=1.0, phase=0.0):
    """The corrugation of a shutter laid over whatever was just drawn in this layer (SrcATop): a dark hinge groove, a
    lit lip and a soft shadow per slat. Slat lines sit at y = phase (mod SLAT)."""
    k0 = math.floor((y0 - phase) / SLAT)
    k1 = math.ceil((y1 - phase) / SLAT)
    for k in range(k0, k1 + 1):
        ys = phase + k * SLAT
        p = lin(0, ys, 0, ys + SLAT, [(0, 0, 0, int(150 * a)), (255, 255, 255, int(60 * a)), (0, 0, 0, 0),
                                      (0, 0, 0, 0), (0, 0, 0, int(80 * a))], [0.0, 0.08, 0.3, 0.8, 1.0])
        p.setBlendMode(skia.BlendMode.kSrcATop)
        c.drawRect(skia.Rect.MakeLTRB(x0, ys, x1, ys + SLAT), p)


LOOP = None                      # the film's length, set by build_film: every flicker repeats exactly over it (the loop)


def lw(w):
    """An angular frequency rounded to a whole number of cycles over the film, so the last frame's fire is the first's."""
    if not LOOP:
        return w
    return max(1, round(w * LOOP / (2 * math.pi))) * 2 * math.pi / LOOP


def lc(c):
    """A rate in cycles per second rounded to a whole number of cycles over the film."""
    if not LOOP:
        return c
    return max(1, round(c * LOOP)) / LOOP


def flicker(t, seed, base=0.85, amp=0.15):
    return base + amp * (0.55 * math.sin(t * lw(9.1) + seed) + 0.3 * math.sin(t * lw(17.3) + 2 * seed)
                         + 0.15 * math.sin(t * lw(31.7) + seed * 0.7))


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
    """Type. Light styles on the dark lane ('cream', 'turm', 'red', 'green', 'mute', 'hot': a dark halo), 'paint'
    variants painted on a shutter (pass slats=phase: the corrugation is laid over the letters), or ink on paper ('ink',
    'inkred', 'inkblue', 'inkmute'). Rises in at t_in. A figure may wait in a placeholder (a dashed box with three dots)
    from t_in until t_land, when it lands whole with a small pop and a flash; it never shows any other number.
    write=dur: handwriting, revealed left to right over dur seconds from t_in."""
    z = 70
    RGB = {"cream": CREAM, "turm": TURM, "red": RED_L, "green": GREEN, "mute": MUTE, "hot": HOT,
           "ink": INK, "inkred": INK_RED, "inkblue": INK_BLUE, "inkmute": INK_M}
    LIGHT = {"cream": CREAM_L, "turm": TURM_L, "red": (255, 214, 200), "green": GREEN_L, "mute": (226, 220, 208),
             "hot": (255, 255, 250)}

    def __init__(self, text, x, y, size, font="noteb", style="cream", rgb=None, t_in=-5.0, align="center", track=0.02,
                 t_land=None, max_w=None, sound=None, t_out=None, rise=True, glow=None, z=None, slats=None, write=None,
                 halo=1.0):
        super().__init__(t_in, t_out, z, True)
        self.text, self.x, self.y, self.size, self.font, self.style = text, x, y, size, font, style
        self.rgb = rgb or self.RGB[style]
        self.align, self.track, self.t_land, self.max_w, self.sound, self.rise = align, track, t_land, max_w, sound, rise
        self.glow, self.slats, self.write, self.halo = glow, slats, write, halo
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
        top = cap_h(res, self.font, s) * (1.12 if any(ch in self.text for ch in "?%\u201c\"'\u20b9\u00c9") else 1.0)
        return x0, self.y - top, x0 + w, self.y + s * desc

    def bounds(self, res):
        x0, y0, x1, y1 = self.box(res)
        return skia.Rect.MakeLTRB(x0 - 900, y0 - 900, x1 + 900, y1 + 1200)

    def cues(self):
        out = []
        if self.t_land is not None and self.t_land > 0:
            out.append((self.sound or "pop", self.t_land, 0.2, {}))
        elif self.write and self.t_in > 0:
            out.append(("pencil", self.t_in, 0.22, {"dur": max(0.4, self.write)}))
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
            g = self.glow if self.glow is not None else (0.3 if st in ("turm", "red", "green") else 0.0)
            if st == "hot":
                g = self.glow if self.glow is not None else 0.0
                dtext(c, res, self.text, x, y, s, f, paint((255, 150, 60), 0.45 * a, blur=s * 0.09), tr, al)
                ol = paint((46, 12, 2), 0.92 * a, stroke=max(4.0, s * 0.05))
                ol.setStrokeJoin(skia.Paint.kRound_Join)
                dtext(c, res, self.text, x, y, s, f, ol, tr, al)
            if g > 0:
                dtext(c, res, self.text, x, y, s, f, paint(self.rgb, g * a, blur=s * 0.1), tr, al)
            ch = cap_h(res, f, s)
            p = lin(0, y - ch, 0, y, [self.LIGHT[st], self.rgb, self.rgb], [0.0, 0.55, 1.0])
            p.setAlphaf(a)
            dtext(c, res, self.text, x, y, s, f, p, tr, al)
        else:
            dtext(c, res, self.text, x, y, s, f, paint(self.rgb, 0.16 * a, blur=s * 0.012), tr, al)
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
                mrgb = (206, 198, 184) if self.light() else (140, 126, 106)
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
            c.clipRect(skia.Rect.MakeLTRB(x0 - s, y0 - s, x0 + (x1 - x0 + s * 0.3) * u, y1 + s))
        y = self.y + dy
        if self.slats is not None:
            c.saveLayer(skia.Rect.MakeLTRB(x0 - s * 0.6, y0 - s * 0.6, x1 + s * 0.6, y1 + s * 0.6), None)
            self.ink(c, res, self.x, y, s, a)
            slat_bands(c, x0 - s * 0.6, y0 - s * 0.6, x1 + s * 0.6, y1 + s * 0.6, 0.9, self.slats)
            c.restore()
        else:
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


# ------------------------------------------------------------------ the lane
class Lane(Board):
    """The ground: the lime-washed lane wall (tiled), darkened so the shutters and the lights carry the picture."""
    z = -100

    def __init__(self):
        super().__init__("plaster.png", BOARD.PLASTER_W)

    def draw(self, c, res, t):
        v = res.view
        c.drawRect(v, paint(BG, 1.0))
        p = skia.Paint(AntiAlias=True)
        p.setAlphaf(0.30)
        tile_rect(c, tex(res, "plaster", 1024), v, BOARD.PLASTER_W, 0, 0, p)


class TubeLight(It):
    """A bare tube light on a bracket above a bay, its cool light falling down the shutter. on = (t, ...) switches
    it on with a stutter at t (always on if t <= 0)."""
    z = 34

    def __init__(self, x, y, w=1500.0, reach=3600.0, k=1.0, on=-5.0, seed=1.0, stutter=()):
        super().__init__(-5.0, None, None, True)
        self.x, self.y, self.w, self.reach, self.k, self.on, self.seed, self.stutter = x, y, w, reach, k, on, seed, list(stutter)

    def cues(self):
        return [("click", ts, 0.3, {}) for ts in self.stutter] + [("click", ts + 0.33, 0.22, {}) for ts in self.stutter]

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.reach, self.y - 900, self.x + self.reach, self.y + self.reach * 1.6)

    def level(self, t):
        if t < self.on:
            return 0.0
        u = t - self.on
        if u < 0.5 and self.on > 0:
            return 1.0 if (int(u * 23) % 3 != 1) else 0.25
        for ts in self.stutter:
            if ts <= t < ts + 0.7:
                v = int((t - ts) * 26)
                return (0.18, 0.9, 0.3, 0.12, 1.0, 0.95, 0.2, 1.0, 0.6, 1.0, 1.0, 0.4, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0)[min(v, 18)]
        return 0.96 + 0.04 * math.sin(t * lw(50) + self.seed)

    def draw(self, c, res, t):
        lv = self.level(t) * self.k
        x, y, w = self.x, self.y, self.w
        c.drawRect(skia.Rect.MakeLTRB(x - w / 2 - 40, y - 70, x + w / 2 + 40, y - 20), paint(STEEL_D, 1.0))
        c.drawRect(skia.Rect.MakeLTRB(x - w / 2 - 40, y - 70, x + w / 2 + 40, y - 56), paint((150, 156, 160), 0.6))
        if lv > 0.02:
            p = lin(0, y - 70, 0, y + self.reach * 1.5, [(TUBE[0], TUBE[1], TUBE[2], int(46 * lv)), (TUBE[0], TUBE[1], TUBE[2], 0)])
            p.setBlendMode(skia.BlendMode.kScreen)
            path = skia.Path()
            path.moveTo(x - w * 0.55, y); path.lineTo(x + w * 0.55, y)
            path.lineTo(x + self.reach, y + self.reach * 1.5); path.lineTo(x - self.reach, y + self.reach * 1.5); path.close()
            c.drawPath(path, p)
            add_glow(c, x, y, w * 0.9, TUBE, 0.28 * lv)
        tube = rrect(x - w / 2, y - 22, x + w / 2, y + 22, 22)
        c.drawRRect(tube, paint(mix((120, 126, 128), (250, 255, 252), lv), 1.0))
        if lv > 0.02:
            c.drawRRect(tube, paint((230, 255, 248), 0.9 * lv, blur=26))
        for ex in (x - w / 2 - 34, x + w / 2 - 4):
            c.drawRect(skia.Rect.MakeLTRB(ex, y - 34, ex + 38, y + 34), paint((70, 74, 78), 1.0))


class Bay(It):
    """A shop bay's fixed parts: the steel guide channels at the sides, the roll housing (a dented steel box) across
    the top, the dark interior behind the shutter and a worn concrete step at the floor."""
    z = 2

    def __init__(self, cx, top, interior=True, house=True):
        super().__init__(-5.0, None, None, False)
        self.cx, self.top, self.interior, self.house = cx, top, interior, house
        self.x0, self.x1 = cx - HW, cx + HW
        self.y0, self.y1 = top + HOUSE, top + FLOOR

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.top - 300, self.x1 + 300, self.y1 + 400)

    def draw(self, c, res, t):
        x0, x1, y0, y1, top = self.x0, self.x1, self.y0, self.y1, self.top
        c.drawRect(skia.Rect.MakeLTRB(x0 - 160, top - 60, x1 + 160, y1 + 60), paint((0, 0, 0), 0.6, blur=80))
        if self.interior:
            c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), paint((18, 17, 16), 1.0))
            p = skia.Paint(AntiAlias=True); p.setAlphaf(0.22)
            c.save(); c.clipRect(skia.Rect.MakeLTRB(x0, y0, x1, y1))
            tile_rect(c, tex(res, "plaster", 1024), skia.Rect.MakeLTRB(x0, y0, x1, y1), BOARD.PLASTER_W * 0.7, 300, 0, p)
            c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), lin(0, y0, 0, y1, [(0, 0, 0, 120), (0, 0, 0, 40), (0, 0, 0, 160)], [0, 0.4, 1]))
            c.restore()
        for gx in (x0 - 70, x1):                                   # guide channels
            c.drawRect(skia.Rect.MakeLTRB(gx, y0 - 20, gx + 70, y1), lin(gx, 0, gx + 70, 0, [(70, 74, 78), (150, 156, 160), (60, 64, 68)]))
        # step
        c.drawRect(skia.Rect.MakeLTRB(x0 - 200, y1, x1 + 200, y1 + 160), lin(0, y1, 0, y1 + 160, [(120, 116, 108), (70, 68, 64)]))
        if self.house:
            r = skia.Rect.MakeLTRB(x0 - 90, top, x1 + 90, y0)
            c.drawRect(r, lin(0, top, 0, y0, [(98, 104, 108), (150, 156, 160), (90, 96, 100), (54, 58, 62)], [0, 0.25, 0.7, 1]))
            for k in range(9):                                     # rivets
                rx = x0 - 40 + (x1 - x0 + 80) * k / 8
                c.drawCircle(rx, top + 60, 14, paint((60, 64, 68), 1.0))
                c.drawCircle(rx - 4, top + 56, 6, paint((190, 196, 200), 0.7))
            c.drawRect(skia.Rect.MakeLTRB(x0 - 90, y0 - 26, x1 + 90, y0), paint((30, 32, 34), 0.8))
            rust = lin(0, top, 0, y0, [(120, 60, 24, 0), (120, 60, 24, 60), (120, 60, 24, 0)], [0.3, 0.75, 1])
            c.drawRect(r, rust)


class Shutter(It):
    """A corrugated steel rolling shutter between the guides of a bay. moves = [(t, frac, dur)]: from t it rolls to
    frac (1 = closed, 0 = open) over dur s. kids = items pasted or painted on the shutter: drawn with it, clipped to
    it and carried up into the housing when it rolls up (their slat phase is 0). soot = a burnt blackening from the
    floor up. light = (x, y, r, k): a pool of tube light on it."""
    z = 30

    def __init__(self, bay, colour, start=1.0, moves=(), kids=(), soot=0.0, light=None, fire=None):
        super().__init__(-5.0, None, None, True)
        self.bay, self.colour, self.start, self.moves, self.kids = bay, colour, start, list(moves), list(kids)
        self.soot, self.light_, self.fire = soot, light, fire
        self.x0, self.x1, self.y0, self.y1 = bay.x0, bay.x1, bay.y0, bay.y1

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, self.y0 - 200, self.x1 + 200, self.y1 + 200)

    def frac(self, t):
        f = self.start
        for (t0, f1, dur) in self.moves:
            if t >= t0:
                u = min(1.0, (t - t0) / dur)
                f = f + (f1 - f) * (u * u if f1 > f else ease_in_out(u))      # falls with gravity, lifts smoothly
        return f

    def cues(self):
        out = []                                                   # the rattle and the clang are in make_score.py
        for k in self.kids:
            out += [x for x in k.cues()]
        return out

    def draw(self, c, res, t):
        f = self.frac(t)
        x0, x1, y0, y1 = self.x0, self.x1, self.y0, self.y1
        yb = y0 + f * (y1 - y0)
        off = yb - y1
        if f > 0.002:
            c.save()
            c.clipRect(skia.Rect.MakeLTRB(x0, y0, x1, yb))
            p = skia.Paint(AntiAlias=True)
            tile_rect(c, tex(res, f"shutter_{self.colour}", 512), skia.Rect.MakeLTRB(x0, y0, x1, yb), BOARD.SHUTTER_W, x0, off, p)
            if self.soot > 0:
                c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, yb),
                           lin(0, y1 - 3600 * self.soot, 0, y1, [(10, 6, 4, 0), (10, 6, 4, int(150 * self.soot)), (6, 3, 2, int(235 * self.soot))],
                               [0.0, 0.55, 1.0]))
            c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, yb), paint((0, 0, 0), 0.30))
            if self.light_:
                lx, ly, lr, lk = self.light_
                add_glow(c, lx, ly, lr, TUBE, 0.16 * lk)
            if self.fire:
                fx, fy, fr, fk = self.fire
                add_glow(c, fx, fy, fr, (255, 120, 40), fk * flicker(t, 3.0, 0.82, 0.18))
            c.translate(0, off)
            for k in self.kids:
                if k.visible(t):
                    k.draw(c, res, t)
            c.restore()
            # the bottom bar: an angle with two lock loops and a pull handle
            c.drawRect(skia.Rect.MakeLTRB(x0 - 10, yb - 70, x1 + 10, yb + 10), lin(0, yb - 70, 0, yb + 10, [(170, 176, 180), (96, 100, 104), (50, 54, 58)]))
            for lx in (x0 + 600, x1 - 600):
                c.drawRRect(rrect(lx - 60, yb - 40, lx + 60, yb + 70, 30), paint((40, 42, 46), 1.0, stroke=22))
            hp = paint((60, 64, 68), 1.0, stroke=26)
            c.drawLine((x0 + x1) / 2 - 160, yb + 30, (x0 + x1) / 2 + 160, yb + 30, hp)


class PaperSheet(It):
    """A sheet of paper pasted on a shutter (draw inside Shutter.kids or on its own): paper texture, glue wrinkles,
    the corrugation showing through, tape at two corners. rows = [(kind, text, size, align, colour)] typed in Special
    Elite ('mono') from the top, kind 'text' / 'grey' (a grey bar the width of a line: body copy) / 'gap'.
    hi = (row_from, row_to, t, rgb): a marker sweeps over those rows' words at t. Slaps on at t_in."""
    z = 40

    def __init__(self, x0, y0, x1, y1, rows, t_in=-5.0, rot=-1.5, pad=150.0, hi=None, tag=None, phase=0.0,
                 font="mono", line=1.45):
        super().__init__(t_in, None, None, True)
        self.r = (x0, y0, x1, y1)
        self.rows, self.rot, self.pad, self.hi, self.tag, self.phase, self.font, self.line = rows, rot, pad, hi, tag, phase, font, line

    def bounds(self, res):
        x0, y0, x1, y1 = self.r
        return skia.Rect.MakeLTRB(x0 - 400, y0 - 400, x1 + 400, y1 + 400)

    def cues(self):
        out = [("slide", self.t_in, 0.22, {})] if self.t_in > 0 else []
        if self.hi:
            out.append(("marker", self.hi[2], 0.3, {}))
        return out

    def layout(self, res):
        x0, y0, x1, y1 = self.r
        y = y0 + self.pad
        out = []
        for row in self.rows:
            kind, text, size = row[0], row[1], row[2]
            if kind == "gap":
                y += size
                continue
            y += size
            out.append((kind, text, size, row[3] if len(row) > 3 else "left", row[4] if len(row) > 4 else INK, y))
            y += size * (self.line - 1)
        return out

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or t < self.t_in - 0.01:
            return
        x0, y0, x1, y1 = self.r
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        sc = 1.0
        if self.t_in > 0:
            u = ramp(t, self.t_in, 0.25)
            sc = 1.08 - 0.08 * ease_out_cubic(u)
            a *= ramp(t, self.t_in, 0.08)
        c.save()
        c.translate(cx, cy); c.rotate(self.rot); c.scale(sc, sc); c.translate(-cx, -cy)
        c.drawRect(skia.Rect.MakeLTRB(x0 + 30, y0 + 40, x1 + 30, y1 + 50), paint((0, 0, 0), 0.5 * a, blur=40))
        rr = skia.Rect.MakeLTRB(x0, y0, x1, y1)
        c.saveLayer(skia.Rect.MakeLTRB(x0 - 10, y0 - 10, x1 + 10, y1 + 10), None)
        pp = skia.Paint(AntiAlias=True); pp.setAlphaf(a)
        tile_rect(c, tex(res, "paper", 512), rr, BOARD.PAPER_W, x0, y0, pp)
        c.drawRect(rr, lin(x0, y0, x1, y1, [(255, 250, 230, int(30 * a)), (120, 100, 60, int(50 * a))]))
        pad = self.pad
        lay = self.layout(res)
        if self.hi:
            r0, r1, th, hrgb = self.hi
            u = ramp(t, th, 0.55)
            if u > 0:
                for k in range(r0, r1 + 1):
                    kind, text, size, al, rgb, yb = lay[k]
                    w = tw(res, text, size, self.font)
                    tx0 = x0 + pad if al == "left" else (cx - w / 2 if al == "center" else x1 - pad - w)
                    sub = max(0.0, min(1.0, u * (r1 - r0 + 1) - (k - r0)))
                    if sub > 0:
                        hp = paint(hrgb, 0.55 * a)
                        c.drawRect(skia.Rect.MakeLTRB(tx0 - size * 0.15, yb - size * 0.85, tx0 - size * 0.15 + (w + size * 0.3) * sub, yb + size * 0.2), hp)
        for kind, text, size, al, rgb, yb in lay:
            if kind == "grey":
                frac = float(text)
                w = (x1 - x0 - 2 * pad) * frac
                gx0 = x0 + pad if al == "left" else cx - w / 2
                c.drawRRect(rrect(gx0, yb - size * 0.55, gx0 + w, yb - size * 0.15, size * 0.12), paint((150, 144, 132), 0.55 * a))
            else:
                tx = x0 + pad if al == "left" else (cx if al == "center" else x1 - pad)
                dtext(c, res, text, tx, yb, size, self.font, paint(rgb, 0.92 * a), 0.0, al)
        if self.tag:
            dtext(c, res, self.tag, cx, y1 - pad * 0.55, 62, "noteb", paint(INK_M, 0.85 * a), 0.06, "center")
        slat_bands(c, x0 - 10, y0 - 10, x1 + 10, y1 + 10, 0.55, self.phase)
        c.restore()
        # tape at two corners
        for (tx, ty, ang) in ((x0 + 40, y0 + 20, -35), (x1 - 40, y0 + 20, 35)):
            c.save(); c.translate(tx, ty); c.rotate(ang)
            c.drawRect(skia.Rect.MakeLTRB(-150, -45, 150, 45), paint((236, 226, 190), 0.75 * a))
            c.restore()
        c.restore()


class Shelf(It):
    """A steel shelf unit inside the shop: two slotted uprights and 10 boards; on it 100 packs in rows of ten (1 pack
    = 1% of the market). plan = per slot a list of (t, colour or None): from t the slot holds that pack (None =
    empty); a change pops (or, for None, the pack falls off). pulse = (t, colour): packs of that colour light up."""
    z = 10

    def __init__(self, x0, y0, plan, pitch_x=312.0, pitch_y=260.0, pulse=(), shiver=None):
        super().__init__(-5.0, None, None, True)
        self.x0, self.y0, self.plan, self.px, self.py, self.pulse = x0, y0, plan, pitch_x, pitch_y, list(pulse)
        self.shiver = shiver
        self.x1, self.y1 = x0 + 10 * pitch_x, y0 + 10 * pitch_y

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.y0 - 400, self.x1 + 300, self.y1 + 1600)

    def slot_xy(self, i):
        r, k = divmod(i, 10)
        return self.x0 + k * self.px + self.px / 2, self.y0 + (r + 1) * self.py - 46

    def state(self, i, t):
        cur, t_ch, prev = None, -99.0, None
        for (tc, cc) in self.plan[i]:
            if t >= tc:
                prev, cur, t_ch = cur, cc, tc
        return cur, t_ch, prev

    def cues(self):
        out, seen = [], []
        for i in range(100):
            for (tc, cc) in self.plan[i]:
                if tc > 0 and all(abs(tc - s) > 0.25 for s in seen):
                    seen.append(tc)
                    # packs falling: the sound is them landing (and stays off the spelled-out "F S S A I")
                    out.append(("tick", tc, 0.18, {}) if cc is not None else ("drop", tc + 0.65, 0.22, {}))
        return out

    def draw(self, c, res, t):
        x0, y0, x1, y1 = self.x0, self.y0, self.x1, self.y1
        for ux in (x0 - 50, x1 + 10):                              # uprights
            c.drawRect(skia.Rect.MakeLTRB(ux, y0 - 120, ux + 40, y1 + 60), lin(ux, 0, ux + 40, 0, [(90, 100, 96), (160, 170, 164), (70, 80, 76)]))
            for k in range(int((y1 - y0 + 180) / 60)):
                c.drawRect(skia.Rect.MakeLTRB(ux + 12, y0 - 100 + k * 60, ux + 28, y0 - 76 + k * 60), paint((30, 34, 32), 0.9))
        pulse = 0.0
        for (tp, pc) in self.pulse:
            if tp <= t < tp + 1.2:
                pulse = max(pulse, math.sin((t - tp) / 1.2 * math.pi))
        pp = skia.Paint(AntiAlias=True)
        for i in range(100):
            cur, t_ch, prev = self.state(i, t)
            x, y = self.slot_xy(i)
            img_name = None
            dy, rot, a, sx = 0.0, 0.0, 1.0, 1.0
            if cur is None and prev is not None and t - t_ch < 0.9:          # falling off
                u = t - t_ch
                img_name, dy, rot, a = prev, 2600 * u * u + 120 * u, (i % 3 - 1) * 40 * u, max(0.0, 1 - u / 0.9)
            elif cur is not None:
                img_name = cur
                if t_ch > 0 and t - t_ch < 0.22:
                    u = (t - t_ch) / 0.22
                    if prev is not None:
                        if u < 0.5:
                            img_name, sx = prev, 1 - 2 * u
                        else:
                            sx = 2 * u - 1
                    else:
                        sx = 0.4 + 0.6 * ease_out_back(u)
                        a = min(1.0, u * 2)
            if img_name is None:
                continue
            img = tex(res, f"pack_{img_name}", 192)
            if self.shiver and cur == "yellow" and self.shiver[0] <= t < self.shiver[1]:
                k_ = min(1.0, (t - self.shiver[0]) / 0.4)
                rot += k_ * 2.2 * math.sin(t * 47 + i * 1.7)
                dy += k_ * 6 * math.sin(t * 61 + i * 2.3)
            c.save()
            c.translate(x, y - PACK_H / 2 + dy); c.rotate(rot); c.scale(max(0.02, sx), 1.0)
            c.drawRect(skia.Rect.MakeLTRB(-PACK_W / 2 + 14, -PACK_H / 2 + 26, PACK_W / 2 + 10, PACK_H / 2 + 14), paint((0, 0, 0), 0.4 * a, blur=16))
            pp.setAlphaf(a)
            c.drawImageRect(img, skia.Rect.MakeLTRB(-PACK_W / 2, -PACK_H / 2, PACK_W / 2, PACK_H / 2), SAMPLING, pp)
            if pulse > 0 and img_name == "yellow" and cur == "yellow":
                g = paint((255, 236, 150), 0.5 * pulse * a, blur=30)
                g.setBlendMode(skia.BlendMode.kScreen)
                c.drawRect(skia.Rect.MakeLTRB(-PACK_W / 2, -PACK_H / 2, PACK_W / 2, PACK_H / 2), g)
            c.restore()
        for r in range(10):                                        # boards (in front of the packs' feet)
            by = y0 + (r + 1) * self.py - 46
            c.drawRect(skia.Rect.MakeLTRB(x0 - 60, by, x1 + 60, by + 36), lin(0, by, 0, by + 36, [(190, 198, 194), (110, 118, 114), (60, 66, 62)]))


class Cartons(It):
    """Recalled cartons stacked at true scale (1 carton = Rs 10 crore): boxes = [(x, y_bottom, t, kind)], each drops
    into place at t. kind 'm' = from the market (white tape), 'f' = from factories and depots (red tape). charred = k:
    the boxes are blackened and glowing at the edges (the burning heap)."""
    z = 20

    def __init__(self, boxes, charred=0.0, t_in=-5.0, w=CART_W, h=CART_H, z=None):
        super().__init__(t_in, None, z, True)
        self.boxes, self.charred, self.w, self.h = boxes, charred, w, h
        xs = [b[0] for b in boxes]; ys = [b[1] for b in boxes]
        self.rect = skia.Rect.MakeLTRB(min(xs) - w, min(ys) - h * 3, max(xs) + w, max(ys) + 300)

    def bounds(self, res):
        return self.rect

    def cues(self):
        out, last = [], -9.0
        for b in sorted(self.boxes, key=lambda b: b[2]):
            if b[2] > 0 and b[2] - last > 0.3:
                out.append(("drop", b[2] + 0.12, 0.2, {}))
                last = b[2]
        return out

    def draw(self, c, res, t):
        w, h = self.w, self.h
        kr = tex(res, "kraft", 512)
        pp = skia.Paint(AntiAlias=True)
        for (x, yb, tb, kind) in self.boxes:
            if t < tb - 0.01:
                continue
            u = ramp(t, tb, 0.22)
            dy = -500 * (1 - u * u) if u < 1 else 0.0
            a = min(1.0, (t - tb) / 0.06 + 0.2) if tb > 0 else 1.0
            r = skia.Rect.MakeLTRB(x - w / 2 + 9, yb - h + dy + 9, x + w / 2 - 9, yb + dy)
            c.drawRect(skia.Rect.MakeLTRB(r.left() + 16, r.top() + 20, r.right() + 16, r.bottom() + 12), paint((0, 0, 0), 0.45 * a, blur=18))
            c.save(); c.clipRect(r)
            pp.setAlphaf(a)
            tile_rect(c, kr, r, BOARD.KRAFT_W, x * 0.37, yb * 0.21, pp)
            c.drawRect(r, lin(0, r.top(), 0, r.bottom(), [(255, 230, 190, int(40 * a)), (0, 0, 0, int(70 * a))]))
            tape = (232, 228, 214) if kind == "m" else (196, 52, 44)
            c.drawRect(skia.Rect.MakeLTRB(x - 36, r.top(), x + 36, r.bottom()), paint(tape, 0.85 * a))
            c.drawLine(r.left(), r.top() + h * 0.18, r.right(), r.top() + h * 0.18, paint((90, 62, 30), 0.6 * a, stroke=5))
            if self.charred > 0:
                c.drawRect(r, paint((14, 8, 4), 0.72 * self.charred * a))
                c.drawRect(r, lin(0, r.top(), 0, r.bottom(), [(255, 120, 30, int(120 * self.charred * flicker(t, x * 0.01, 0.8, 0.2))), (0, 0, 0, 0)], [0, 0.35]))
            c.restore()
            c.drawRect(r, paint((70, 46, 20), 0.8 * a, stroke=6))


class Fire(It):
    """Flames over a base line (x0..x1 at y), tips up to `height`, flickering tongues in four heat layers, embers
    rising and a thin smoke. Additive (screen), so type in front stays readable with its own halo."""
    z = 50

    def __init__(self, x0, x1, y, height, n=16, seed=3, embers=46, t_in=-5.0, k=1.0, smoke=True, z=None, flares=()):
        super().__init__(t_in, None, z, True)
        self.x0, self.x1, self.y, self.h, self.k, self.smoke, self.flares = x0, x1, y, height, k, smoke, list(flares)
        self.sparks = [(np.random.default_rng(seed + 50 + j).uniform(-1, 1, 3)) for j in range(28)]
        rng = np.random.default_rng(seed)
        wid = (x1 - x0) / n
        self.tongues = []
        for i in range(n):
            cx = x0 + wid * (i + 0.5 + rng.uniform(-0.4, 0.4))
            edge = max(0.0, 1 - abs((cx - (x0 + x1) / 2) / ((x1 - x0) / 2)) ** 2)
            self.tongues.append((cx, height * (0.30 + 0.70 * edge) * rng.uniform(0.55, 1.0), wid * rng.uniform(1.3, 2.1),
                                 rng.uniform(0, 6.28), rng.uniform(2.2, 4.2)))
        self.tongues.sort(key=lambda g: -g[1])                  # tall ones behind
        self.embers = [(rng.uniform(x0, x1), rng.uniform(0, 1), rng.uniform(0.5, 1.4), rng.uniform(0, 6.28),
                        rng.uniform(10, 22)) for _ in range(embers)]
        self.puffs = [(rng.uniform(x0 + wid, x1 - wid), rng.uniform(0, 1), rng.uniform(0.18, 0.3), rng.uniform(500, 900))
                      for _ in range(7)]

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 1200, self.y - self.h * 2.2, self.x1 + 1200, self.y + 800)

    def flare(self, t):
        f = 0.0
        for tf in self.flares:
            if tf <= t < tf + 0.9:
                u = (t - tf) / 0.9
                f = max(f, math.sin(min(1.0, u * 3) * math.pi / 2) * (1 - u) ** 1.5)
        return f

    def cues(self):
        return [("impact", tf, 0.14, {}) for tf in self.flares]

    def tongue(self, cx, base, h, w, ph, sp, t, s):
        hh = h * s * (0.78 + 0.22 * math.sin(t * lw(sp) + ph) * math.sin(t * lw(sp * 0.61) + ph * 2.3)) * (1 + 0.35 * self.flare(t))
        ww = w * s
        sway = 0.32 * ww * math.sin(t * lw(sp * 1.3) + ph * 1.7)
        tipx, tipy = cx + sway * 1.7, base - hh
        p = skia.Path()
        p.moveTo(cx - ww / 2, base)
        p.cubicTo(cx - ww * 0.62, base - hh * 0.38, cx - ww * 0.14 + sway, base - hh * 0.72, tipx, tipy)
        p.cubicTo(cx + ww * 0.14 + sway, base - hh * 0.72, cx + ww * 0.62, base - hh * 0.38, cx + ww / 2, base)
        p.close()
        return p

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.4) * self.k
        if a <= 0.01:
            return
        y = self.y
        cx_all = (self.x0 + self.x1) / 2
        if self.smoke:
            for (sx, ph, sp, r) in self.puffs:
                u = (t * lc(sp) + ph) % 1.0
                py = y - self.h * (0.6 + 1.6 * u)
                c.drawCircle(sx + 200 * math.sin(t * lw(0.7) + ph * 6), py, r * (0.6 + 0.9 * u), paint((20, 16, 14), 0.22 * a * math.sin(u * math.pi), blur=r * 0.5))
        add_glow(c, cx_all, y - self.h * 0.25, (self.x1 - self.x0) * 0.85, (255, 100, 25), 0.32 * a * flicker(t, 1.0, 0.85, 0.15))
        # each tongue: an outer flame (orange to a dark-red tip, fading out) and a hot core (white-yellow at the
        # base), each with its own gradient from base to tip, so the tips stay separate and the base is hottest
        layers = ((1.0, [(255, 120, 26, 235), (236, 66, 14, 190), (150, 24, 6, 0)], [0.0, 0.55, 1.0], 0.035, skia.BlendMode.kScreen),
                  (0.62, [(255, 250, 220, 255), (255, 204, 80, 220), (255, 120, 30, 0)], [0.0, 0.5, 1.0], 0.02, skia.BlendMode.kScreen),
                  (0.30, [(255, 255, 246, 255), (255, 240, 180, 160), (255, 220, 130, 0)], [0.0, 0.6, 1.0], 0.012, skia.BlendMode.kScreen))
        base = y + 30
        for s_, cols, pos, bl, mode in layers:
            for (cx, h, w, ph, sp) in self.tongues:
                path = self.tongue(cx, base, h, w, ph, sp, t, s_)
                top = path.computeTightBounds().top()
                p = lin(0, base, 0, top, [(c_[0], c_[1], c_[2], int(c_[3] * a)) for c_ in cols], pos)
                p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, max(3.0, h * bl)))
                p.setBlendMode(mode)
                c.drawPath(path, p)
        for tf in self.flares:                                   # a burst of sparks
            u = (t - tf) / 1.1
            if 0 <= u < 1:
                for (vx, vy, ph) in self.sparks:
                    sx_ = cx_all + vx * (self.x1 - self.x0) * 0.35 + vx * 900 * u
                    sy_ = y - 200 - (0.6 + 0.4 * abs(vy)) * self.h * 1.3 * u + 900 * u * u
                    ea = a * (1 - u) * (0.7 + 0.3 * math.sin(t * 30 + ph * 9))
                    c.drawCircle(sx_, sy_, 22, paint((255, 150, 40), 0.5 * ea, blur=18))
                    c.drawCircle(sx_, sy_, 10, paint((255, 236, 180), ea))
        # a bright bed of embers along the base
        bed = lin(0, base - 120, 0, base + 60, [(255, 200, 90, 0), (255, 170, 60, int(200 * a)), (255, 90, 20, 0)])
        bed.setBlendMode(skia.BlendMode.kScreen)
        c.drawRect(skia.Rect.MakeLTRB(self.x0 + 60, base - 120, self.x1 - 60, base + 60), bed)
        for (ex, ph, sp, eph, r) in self.embers:
            u = (t * lc(sp * 0.5) + ph) % 1.0
            ey = y - self.h * 0.2 - u * self.h * 1.9
            exx = ex + 140 * math.sin(t * lw(2.2) + eph) * u + 60 * math.sin(t * lw(7) + eph)
            ea = a * (1 - u) * (0.6 + 0.4 * math.sin(t * lw(13) + eph))
            if ea > 0.03:
                c.drawCircle(exx, ey, r * 2.4, paint((255, 120, 30), 0.35 * ea, blur=r * 1.6))
                c.drawCircle(exx, ey, r, paint((255, 214, 140), ea))


class Kiln(It):
    """The end of the lane: a cement plant's kiln front in soot-dark firebrick with an arched mouth, white-hot inside
    with its own flames, and a steel chute coming down into it from the upper left; carts = [t]: a carton slides down
    the chute from t and drops into the fire (a flare as it goes in)."""
    z = 8

    def __init__(self, cx, top, mouth, carts=(), t_in=-5.0):
        super().__init__(t_in, None, None, True)
        self.cx, self.top, self.mouth, self.carts = cx, top, mouth, list(carts)
        self.x0, self.x1, self.y0, self.y1 = cx - HW - 90, cx + HW + 90, top - 200, top + FLOOR + 160
        mx, my, mw, mh = mouth
        self.chute = ((self.x0 + 60, my - mh * 0.95), (mx - mw * 0.42, my + mh * 0.18))
        self.fire = Fire(mx - mw * 0.42, mx + mw * 0.42, my + mh * 0.42, mh * 0.75, n=12, seed=9, embers=30, smoke=False)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 400, self.y0 - 400, self.x1 + 400, self.y1 + 400)

    def cues(self):
        return [("slide", tc, 0.22, {}) for tc in self.carts] + [("impact", tc + 0.75, 0.16, {}) for tc in self.carts]

    def arch(self, grow=0.0):
        mx, my, mw, mh = self.mouth
        w, h = mw / 2 + grow, mh / 2 + grow
        p = skia.Path()
        p.moveTo(mx - w, my + h)
        p.lineTo(mx - w, my - h + w * 0.55)
        p.cubicTo(mx - w, my - h - w * 0.1, mx + w, my - h - w * 0.1, mx + w, my - h + w * 0.55)
        p.lineTo(mx + w, my + h)
        p.close()
        return p

    def draw(self, c, res, t):
        x0, x1, y0, y1 = self.x0, self.x1, self.y0, self.y1
        mx, my, mw, mh = self.mouth
        r = skia.Rect.MakeLTRB(x0, y0, x1, y1)
        c.drawRect(skia.Rect.MakeLTRB(x0 - 120, y0 - 80, x1 + 120, y1 + 80), paint((0, 0, 0), 0.7, blur=90))
        c.save(); c.clipRect(r)
        pp = skia.Paint(AntiAlias=True); pp.setAlphaf(0.95)
        tile_rect(c, tex(res, "firebrick", 576), r, BOARD.FIREBRICK_W, x0, y0, pp)
        c.drawRect(r, paint((0, 0, 0), 0.45))
        fl = flicker(t, 5.0, 0.86, 0.14)
        add_glow(c, mx, my + mh * 0.1, mw * 1.25, (255, 120, 30), 0.85 * fl)
        add_glow(c, mx, my + mh * 0.2, mw * 0.75, (255, 180, 80), 0.55 * fl)
        c.restore()
        # the arch: a ring of stretcher bricks, then the white-hot inside
        c.drawPath(self.arch(150), paint((50, 30, 20), 1.0))
        c.drawPath(self.arch(150), paint((255, 150, 60), 0.35 * fl, stroke=20))
        inside = self.arch(0)
        c.save(); c.clipPath(inside, skia.ClipOp.kIntersect, True)
        c.drawRect(skia.Rect.MakeLTRB(mx - mw, my - mh, mx + mw, my + mh),
                   rad(mx, my + mh * 0.45, mw * 0.9, [(255, 200, 110), (226, 110, 30), (140, 40, 10), (60, 14, 4)], [0, 0.3, 0.65, 1]))
        self.fire.draw(c, res, t)
        for tc in self.carts:
            u = (t - tc - 0.75) / 0.5
            if 0 <= u < 1:
                c.drawRect(skia.Rect.MakeLTRB(mx - mw, my - mh, mx + mw, my + mh), paint((255, 250, 220), 0.35 * (1 - u)))
        c.restore()
        # chute and the cartons riding it
        (ax, ay), (bx, by) = self.chute
        ang = math.degrees(math.atan2(by - ay, bx - ax))
        ln = math.hypot(bx - ax, by - ay)
        c.save(); c.translate(ax, ay); c.rotate(ang)
        c.drawRect(skia.Rect.MakeLTRB(0, 30, ln + 60, 150), paint((0, 0, 0), 0.5, blur=30))
        c.drawRect(skia.Rect.MakeLTRB(0, -20, ln + 40, 110), lin(0, -20, 0, 110, [(190, 196, 200), (110, 116, 120), (40, 44, 48)]))
        c.drawRect(skia.Rect.MakeLTRB(0, -60, ln + 40, -20), paint((70, 74, 78), 1.0))
        kr = tex(res, "kraft", 512)
        pp = skia.Paint(AntiAlias=True)
        for tc in self.carts:
            u = (t - tc) / 0.85
            if 0 <= u < 1:
                d = ln * (u ** 1.6) * 1.08
                a = 1.0 if u < 0.85 else (1 - u) / 0.15
                cw, chh = CART_W * 1.35, CART_H * 1.35
                cr = skia.Rect.MakeLTRB(d - cw / 2, -60 - chh, d + cw / 2, -60)
                c.drawRect(cr.makeOffset(12, 14), paint((0, 0, 0), 0.4 * a, blur=16))
                c.save(); c.clipRect(cr)
                pp.setAlphaf(a)
                tile_rect(c, kr, cr, BOARD.KRAFT_W, 0, 0, pp)
                c.drawRect(skia.Rect.MakeLTRB(d - 36, cr.top(), d + 36, cr.bottom()), paint((232, 228, 214), 0.85 * a))
                c.drawRect(cr, paint((255, 120, 40), 0.25 * u * a))
                c.restore()
        c.restore()


class Highlight(It):
    """A marker stripe swept over a span of type at t (world coords of the span)."""
    z = 65

    def __init__(self, x0, x1, y, h, t_in, rgb=(255, 214, 60), dur=0.5, a=0.5):
        super().__init__(t_in, None, None, True)
        self.x0, self.x1, self.y, self.h, self.rgb, self.dur, self.a = x0, x1, y, h, rgb, dur, a

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, self.y - self.h, self.x1 + 200, self.y + self.h)

    def cues(self):
        return [("marker", self.t_in, 0.3, {})]

    def draw(self, c, res, t):
        u = ramp(t, self.t_in, self.dur)
        if u <= 0:
            return
        p = paint(self.rgb, self.a * self.fade(t))
        p.setBlendMode(skia.BlendMode.kMultiply)
        c.drawRect(skia.Rect.MakeLTRB(self.x0, self.y - self.h / 2, self.x0 + (self.x1 - self.x0) * ease_in_out(u), self.y + self.h / 2), p)


class SampleBag(It):
    """A clear sample bag on a bulldog clip with a yellow pack inside and a paper tag with a lab's city; a green
    CLEARED tick stamps on it at t_ok."""
    z = 40

    def __init__(self, x, y, w, h, city, t_ok, t_in=-5.0, rot=0.0):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.w, self.h, self.city, self.t_ok, self.rot = x, y, w, h, city, t_ok, rot

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w, self.y - self.h, self.x + self.w, self.y + self.h)

    def cues(self):
        return [("stamp", self.t_ok, 0.28, {})]

    def shakes(self):
        return [(self.t_ok, 5.0, 0.2)]

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t)
        if a <= 0.01:
            return
        x, y, w, h = self.x, self.y, self.w, self.h
        c.save(); c.translate(x, y); c.rotate(self.rot)
        c.drawRect(skia.Rect.MakeLTRB(-w / 2 + 30, -h / 2 + 40, w / 2 + 30, h / 2 + 50), paint((0, 0, 0), 0.4 * a, blur=40))
        img = tex(res, "pack_yellow", 192)
        pp = skia.Paint(AntiAlias=True); pp.setAlphaf(a)
        pw = w * 0.78
        c.drawImageRect(img, skia.Rect.MakeLTRB(-pw / 2, -h * 0.05, pw / 2, -h * 0.05 + pw * 0.71), SAMPLING, pp)
        bag = rrect(-w / 2, -h / 2 + 120, w / 2, h / 2, 40)
        c.drawRRect(bag, paint((220, 236, 240), 0.16 * a))
        c.drawRRect(bag, paint((235, 245, 248), 0.55 * a, stroke=10))
        c.drawRect(skia.Rect.MakeLTRB(-w / 2 + 50, -h / 2 + 120, -w / 2 + 90, h / 2 - 60), paint((255, 255, 255), 0.18 * a))
        # zip seal + clip
        c.drawRect(skia.Rect.MakeLTRB(-w / 2, -h / 2 + 120, w / 2, -h / 2 + 170), paint((210, 60, 50), 0.8 * a))
        c.drawRRect(rrect(-150, -h / 2 - 30, 150, -h / 2 + 150, 30), paint((40, 42, 46), a))
        c.drawRect(skia.Rect.MakeLTRB(-110, -h / 2 + 10, 110, -h / 2 + 40), paint((170, 176, 180), 0.8 * a))
        # paper tag with the city
        tg = skia.Rect.MakeLTRB(-w / 2 + 40, -h / 2 + 220, w / 2 - 40, -h / 2 + 470)
        c.drawRect(tg, paint((246, 240, 222), 0.97 * a))
        s = min(150.0, (w - 140) / max(1e-6, tw(res, self.city, 1000, "noteb", 0.04)) * 1000)
        dtext(c, res, self.city, 0, -h / 2 + 400, s, "noteb", paint(INK, a), 0.04, "center")
        # the tick
        if t >= self.t_ok:
            u = ramp(t, self.t_ok, 0.18)
            sc = 1.5 - 0.5 * ease_out_cubic(u)
            ty = h * 0.18
            c.save(); c.translate(0, ty); c.scale(sc, sc); c.rotate(-8)
            r_ = w * 0.36
            c.drawCircle(0, 0, r_, paint((20, 120, 60), 0.85 * a * min(1, u * 3), stroke=26))
            p = skia.Path()
            p.moveTo(-r_ * 0.5, 0); p.lineTo(-r_ * 0.12, r_ * 0.38); p.lineTo(r_ * 0.55, -r_ * 0.42)
            c.drawPath(p, paint((30, 160, 80), 0.95 * a * min(1, u * 3), stroke=48))
            s2 = 120
            ka = a * min(1, u * 3)
            dtext(c, res, "CLEARED", 0, r_ + 160, s2, "head", paint((0, 0, 0), 0.85 * ka, blur=s2 * 0.18), 0.08, "center")
            dtext(c, res, "CLEARED", 0, r_ + 160, s2, "head", paint((130, 255, 160), 0.98 * ka), 0.08, "center")
            c.restore()
        c.restore()


class Ledger(It):
    """The shopkeeper's red cloth ledger (bahi-khata) lying open on the counter: a red cloth cover, two cream pages
    with ruled lines and the red fold lines of an Indian account book."""
    z = 20

    def __init__(self, x0, y0, x1, y1, t_in=-5.0):
        super().__init__(t_in, None, None, True)
        self.r = (x0, y0, x1, y1)

    def bounds(self, res):
        x0, y0, x1, y1 = self.r
        return skia.Rect.MakeLTRB(x0 - 400, y0 - 400, x1 + 400, y1 + 400)

    def draw(self, c, res, t):
        a = self.fade(t)
        x0, y0, x1, y1 = self.r
        c.drawRect(skia.Rect.MakeLTRB(x0 + 40, y0 + 60, x1 + 40, y1 + 70), paint((0, 0, 0), 0.55 * a, blur=50))
        cov = skia.Rect.MakeLTRB(x0, y0, x1, y1)
        c.save(); c.clipRRect(rrect(x0, y0, x1, y1, 30), True)
        pp = skia.Paint(AntiAlias=True); pp.setAlphaf(a)
        tile_rect(c, tex(res, "cloth", 256), cov, BOARD.CLOTH_W, x0, y0, pp)
        c.restore()
        m = 70
        mid = (x0 + x1) / 2
        for (px0, px1) in ((x0 + m, mid - 10), (mid + 10, x1 - m)):
            pr = skia.Rect.MakeLTRB(px0, y0 + m, px1, y1 - m)
            c.save(); c.clipRect(pr)
            tile_rect(c, tex(res, "paper", 512), pr, BOARD.PAPER_W, px0, y0, pp)
            c.drawRect(pr, lin(px0, 0, px1, 0, [(0, 0, 0, 40), (0, 0, 0, 0), (0, 0, 0, 0), (0, 0, 0, 50)], [0, 0.08, 0.9, 1]))
            for k in range(1, 12):
                ly = y0 + m + k * (y1 - y0 - 2 * m) / 12
                c.drawLine(px0, ly, px1, ly, paint((120, 140, 170), 0.35 * a, stroke=4))
            for fx in (0.16, 0.84):
                lx = px0 + (px1 - px0) * fx
                c.drawLine(lx, y0 + m, lx, y1 - m, paint((200, 60, 50), 0.55 * a, stroke=6))
            c.restore()
        c.drawLine(mid, y0 + m, mid, y1 - m, paint((0, 0, 0), 0.4 * a, stroke=24, blur=10))


class Counter(It):
    """A worn teak counter top across the lower part of a bay (the ledger lies on it)."""
    z = 12

    def __init__(self, x0, y0, x1, y1):
        super().__init__(-5.0, None, None, False)
        self.r = (x0, y0, x1, y1)

    def bounds(self, res):
        x0, y0, x1, y1 = self.r
        return skia.Rect.MakeLTRB(x0 - 200, y0 - 200, x1 + 200, y1 + 200)

    def draw(self, c, res, t):
        x0, y0, x1, y1 = self.r
        r = skia.Rect.MakeLTRB(x0, y0, x1, y1)
        c.drawRect(skia.Rect.MakeLTRB(x0, y0 - 60, x1, y0 + 40), paint((0, 0, 0), 0.6, blur=40))
        c.save(); c.clipRect(r)
        pp = skia.Paint(AntiAlias=True); pp.setAlphaf(0.95)
        tile_rect(c, tex(res, "wood", 1024), r, BOARD.WOOD_W, x0, y0, pp)
        c.drawRect(r, lin(0, y0, 0, y1, [(0, 0, 0, 40), (0, 0, 0, 90), (0, 0, 0, 170)], [0, 0.5, 1]))
        c.restore()
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y0 + 30), paint((200, 150, 100), 0.35))


class Garland(It):
    """A string of marigolds sagging across a housing (decor)."""
    z = 36

    def __init__(self, x0, x1, y, sag=260.0, n=26):
        super().__init__(-5.0, None, None, False)
        self.x0, self.x1, self.y, self.sag, self.n = x0, x1, y, sag, n

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, self.y - 200, self.x1 + 200, self.y + self.sag + 300)

    def draw(self, c, res, t):
        for i in range(self.n + 1):
            u = i / self.n
            x = self.x0 + (self.x1 - self.x0) * u
            y = self.y + self.sag * 4 * u * (1 - u)
            rgb = (240, 150, 20) if i % 2 == 0 else (250, 196, 40)
            c.drawCircle(x + 6, y + 10, 52, paint((0, 0, 0), 0.4, blur=10))
            c.drawCircle(x, y, 50, rad(x - 14, y - 14, 70, [shade(rgb, 1.15), rgb, shade(rgb, 0.6)], [0, 0.5, 1]))


class Band(Item):
    """Bottom (top=False): from y down, the lane wall again (world-anchored), darkened, so the captions and the fixed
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
        pp.setAlphaf(0.22)
        tile_rect(c, tex(res, "plaster", 1024), res.view, BOARD.PLASTER_W, 0, 0, pp)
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
            dtext(c, res, s, x, y, fs, "noteb", paint((226, 220, 208), 0.92), 0.03, "center")
        c.restore()


# ------------------------------------------------------------------ build
def build_film(doc):
    global LOOP
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    # the delivered video has round(dur * fps) - 3 = 1261 frames (the AAC mux's -shortest drops the last three), so the
    # flames repeat over 1261 / 30 s: the frame after the last one is the first
    LOOP = (round(dur * 30) - 3) / 30
    BOARD.make()
    res0 = doc.res()
    look = dict(board="plaster.png", bg=BG, grade=(1.02, 1.0, 0.97), grain=0.024, glow=0.32, vignette=0.62, curve=0.22, dim=DIM)
    film = Film(dur, fps=30, look=look)
    kit.use_look("night")
    film.fade_in, film.fade_out = 0.0, 0.0                       # the last frame IS the first frame
    film.room_tone = [[0, dur]]
    add = film.add
    film._frames = []
    film._labels = []

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.24, zmax=1.6, radius=None):
        """Camera key that frames the world box x0..x1, y0..y1 between LEFT_F..RIGHT_F and TOP_F..BOT_F."""
        zw, zh = (RIGHT_F - LEFT_F) * FW / (x1 - x0), (BOT_F - TOP_F) * FH / (y1 - y0)
        z = min(zmax, zw, zh) * k
        film._frames.append((round(t, 2), round(zw, 3), round(zh, 3)))
        cx = (x0 + x1) / 2 + (0.5 - (LEFT_F + RIGHT_F) / 2) * FW / z
        cy = (y0 + y1) / 2 + (0.5 - (TOP_F + BOT_F) / 2) * FH / z
        film.cam(t, cx, cy, z, rot)
        lx, ly = light or ((x0 + x1) / 2, (y0 + y1) / 2)
        film.focus(t, lx, ly, radius or 0.66 * FH / z, strength)
        return z

    def lab(*a, **kw):
        it = add(Label(*a, **kw))
        film._labels.append(it)
        return it

    world = Lane()
    film.items[film.items.index(film.board)] = world
    film.board = world
    hold0 = math.ceil((dur - 0.6) * 30) / 30                     # the last 0.6 s hold the frame-0 key

    # ------------------------------------------------------------ word times
    t1_three, t1_maggie, t1_burned = W(1, "Three"), W(1, "Maggie"), W(1, "burned")
    t2_why, t2_how, t2_half, t2_market = W(2, "Why"), W(2, "how"), W(2, "half"), W(2, "market")
    t3_held, t3_seventy, t3_market = W(3, "held"), W(3, "seventy-seven"), W(3, "market")
    t4_june, t4_fssai, t4_ordered, t4_off, t4_shelves = W(4, "June"), W(4, "F S S"), W(4, "ordered"), W(4, "off"), W(4, "shelves")
    t5_lab, t5_lead = W(5, "lab"), W(5, "lead")
    t6_said, t6_safe = W(6, "said"), W(6, "safe")
    t7_destroyed, t7_three, t7_stock = W(7, "destroyed"), W(7, "three"), W(7, "stock")
    t8_burned, t8_fuel, t8_cement = W(8, "burned"), W(8, "fuel"), W(8, "cement")
    t9_aug, t9_court, t9_aside, t9_arb = W(9, "August"), W(9, "Court"), W(9, "aside"), W(9, "arbitrary")
    t10_fresh, t10_three, t10_cleared = W(10, "Fresh"), W(10, "three"), W(10, "cleared")
    t11_ret, t11_nov = W(11, "returned"), W(11, "November")
    t12_jan, t12_42, t12_march, t12_51 = W(12, "January"), W(12, "forty-two"), W(12, "March"), W(12, "fifty-one")
    t13_lesson, t13_trust, t13_habit, t13_sheet = W(13, "lesson"), W(13, "trust"), W(13, "habit"), W(13, "sheet")
    t14_protect, t14_before, t14_crisis, t14_nestle, t14_after = W(14, "Protect"), W(14, "before"), W(14, "crisis"), W(14, "Nestl"), W(14, "after")

    # ============================================================ the lane: bays, lights, shutters
    def bay(cx, top, **kw):
        return add(Bay(cx, top, **kw))

    bA, bB, bC = bay(XL, R0), bay(XL, R1), bay(XL, R2)
    bE, bF, bG, bH = bay(XR, R3), bay(XR, R2), bay(XR, R1), bay(XR, R0)
    for (x, r, k, s) in ((XL, R0, 0.55, 1.0), (XL, R1, 1.0, 2.0), (XL, R2, 1.0, 3.0), (XR, R0, 0.8, 4.0),
                         (XR, R1, 1.0, 5.0), (XR, R2, 1.0, 6.0), (XR, R3, 1.0, 7.0)):
        add(TubeLight(x, r - 260, 1500, 3000, k, seed=s))
    add(Garland(XR - HW - 60, XR + HW + 60, R0 + 60))
    add(Garland(XL - HW - 60, XL + HW + 60, R1 + 60, sag=200))

    # ============================================================ A: the hook (frame 0, lines 1, 2, 14)
    xa = XL
    q1 = lab("WHY WAS MAGGI", xa, R0 + 1050, 600, "head", "cream", track=0.02, max_w=3250, z=72)
    q2 = lab("BANNED?", xa, R0 + 1650, 600, "head", "turm", track=0.02, max_w=3250, z=72)
    lab("MAGGI NOODLES, RECALLED AND BURNED", xa, R0 + 2040, 210, "noteb", "cream", track=0.03, max_w=3150, z=74)
    lab(F.STOCK_DATE_TXT, xa, R0 + 2250, 150, "noteb", "mute", track=0.05, max_w=3000, z=74)
    n1 = lab(F.RUPEE + str(F.STOCK_CR), xa, R0 + 3270, 1250, "fig", "hot", track=0.0, max_w=3200, z=74, halo=0.5)
    n1.shine = t1_three - 0.05
    lab("CRORE", xa, R0 + 3830, 620, "fig", "hot", track=0.04, max_w=3000, z=74, halo=0.5)
    heap = []
    for (k, (dx, row)) in enumerate([(-1180, 0), (-790, 0), (-400, 0), (-10, 0), (380, 0), (770, 0), (1160, 0),
                                     (-980, 1), (-590, 1), (-200, 1), (190, 1), (580, 1), (970, 1),
                                     (-590, 2), (-200, 2), (190, 2), (580, 2), (-200, 3)]):
        heap.append((xa + dx + (k % 3) * 20 - 20, R0 + 4720 - row * 250, -5.0, "m"))
    add(Cartons(heap, charred=1.0, w=380, h=250, z=56))
    add(Fire(xa - 1450, xa + 1450, R0 + 4330, 2200, n=22, seed=3, embers=60, z=52, flares=(t2_why - 0.05, t2_half - 0.1)))
    add(Fire(xa - 1100, xa + 1100, R0 + 4560, 900, n=12, seed=5, embers=0, smoke=False, z=58))
    shA = add(Shutter(bA, "maroon", soot=0.9, fire=(xa, R0 + 4100, 3200, 0.6)))
    a_box = (XL - 1700, R0 + 500, XL + 1700, R0 + 4600)

    # ============================================================ H: a shut bay (decor)
    add(Shutter(bH, "grey", light=(XR, R0 + 600, 2600, 0.8)))
    lab("NO PARKING", XR, R0 + 2900, 620, "head", "red", track=0.06, max_w=3000, slats=0.0, glow=0.0, z=72)

    # ============================================================ B: the shop shelf (lines 3-6, 11-12)
    xb = XL
    sh_x0, sh_y0 = xb - 1560, R1 + 820
    jan_n, mar_n = F.SHARE_JAN16, F.SHARE_MAR16
    others = ["green", "blue", "rose"]
    plan = []
    t_fall0 = t4_ordered - 0.6
    t_roll_dn = t4_ordered + 0.22                                   # shutter starts down
    t_roll_up = t11_ret - 0.2
    for i in range(100):
        oth = others[(i * 7 + i // 10) % 3]
        if i < F.SHARE_JAN15:
            seq = [(-5.0, "yellow"), (t_fall0 + 0.004 * i, None)]
        else:
            seq = [(-5.0, oth)]
        # during the ban the rivals fill the shelf (shown when the shutter rolls up again)
        if i < F.SHARE_JAN15:
            seq.append((t_roll_dn + 1.2, oth))
        if i < jan_n:
            seq.append((t12_42 - 0.55 + 0.012 * i, "yellow"))
        elif i < mar_n:
            seq.append((t12_51 - 0.35 + 0.03 * (i - jan_n), "yellow"))
        plan.append(seq)
    shelf = add(Shelf(sh_x0, sh_y0, plan, pulse=[(t3_seventy - 0.1, "yellow")], shiver=(t4_fssai - 0.1, t_fall0 + 0.5)))
    add(TubeLight(xb, R1 + 600, 1300, 2600, 1.0, seed=8.0, stutter=[t4_june + 0.05]))
    # inside labels (hidden by the shutter while it is down)
    t_hidden = t_roll_dn + 0.8
    lab(F.PACK_KEY_TXT, xb, R1 + 3640, 190, "noteb", "cream", t_in=-5.0, track=0.03, max_w=3150, t_out=t_hidden, z=14)
    lab("YELLOW = MAGGI  \u00b7  " + F.NIELSEN15_TXT, xb, R1 + 3850, 160, "noteb", "mute", t_in=-5.0, track=0.04, max_w=3150,
        t_out=t_hidden, z=14)
    lab(F.SHARE77_TXT, xb, R1 + 4560, 820, "fig", "turm", t_in=L(3) - 0.2, t_land=t3_seventy, track=0.0, t_out=t_hidden, z=14)
    # the ban: the shutter comes down, the two papers are pasted on it
    fssai_rows = [("text", "FOOD SAFETY AND STANDARDS", 74, "center"), ("text", "AUTHORITY OF INDIA", 74, "center"), ("gap", "", 40),
                  ("text", "ORDER", 150, "center"), ("text", F.BAN_DATE_TXT, 96, "center"), ("gap", "", 30),
                  ("grey", "1.0", 60), ("grey", "0.92", 60), ("grey", "0.97", 60), ("gap", "", 20),
                  ("text", "\u201cUNSAFE AND", 176, "left"), ("text", "HAZARDOUS\u201d", 176, "left"), ("gap", "", 20),
                  ("grey", "0.95", 60), ("grey", "0.7", 60)]
    t_paste1 = max(t4_shelves + 0.05, t_roll_dn + 0.6)
    fs_x0, fs_y0, fs_x1, fs_y1 = xb - 1590, R1 + 980, xb - 90, R1 + 3060
    pap1 = PaperSheet(fs_x0, fs_y0, fs_x1, fs_y1, fssai_rows, t_in=t_paste1, rot=-1.6, pad=130,
                      hi=(7, 8, t5_lab - 0.05, (255, 206, 40)), tag="RECREATION \u00b7 FSSAI'S WORDS, AS REPORTED")
    nes_rows = [("text", "NESTL\u00c9 INDIA", 108, "center"), ("text", "STATEMENT \u00b7 " + F.BAN_DATE_TXT, 70, "center"), ("gap", "", 40),
                ("grey", "1.0", 56), ("grey", "0.9", 56), ("gap", "", 30),
                ("text", "\u201cMAGGI NOODLES", 140, "left"), ("text", "ARE COMPLETELY", 140, "left"), ("text", "SAFE\u201d", 140, "left"),
                ("gap", "", 30), ("grey", "0.96", 56), ("grey", "0.6", 56)]
    t_paste2 = L(6) - 0.05
    ns_x0, ns_y0, ns_x1, ns_y1 = xb + 110, R1 + 1240, xb + 1590, R1 + 3020
    pap2 = PaperSheet(ns_x0, ns_y0, ns_x1, ns_y1, nes_rows, t_in=t_paste2, rot=1.7, pad=120,
                      hi=(4, 6, t6_safe - 0.2, (140, 220, 255)), tag="RECREATION \u00b7 NESTL\u00c9'S WORDS, AS REPORTED")
    shB = add(Shutter(bB, "blue", start=0.0, moves=[(t_roll_dn, 1.0, 0.55), (t_roll_up, 0.0, 0.8)], kids=[pap1, pap2],
                      light=(xb, R1 + 700, 2600, 1.0)))
    # labels on the shutter, outside the papers (they leave before it rolls up)
    t_away = t_roll_up - 0.2
    lab("FSSAI  \u00b7  INDIA'S FOOD REGULATOR", fs_x0 + 20, R1 + 860, 175, "noteb", "cream", t_in=t_paste1 + 0.1, align="left",
        track=0.04, max_w=1700, t_out=t_away, z=76)
    lab("FSSAI SAID:", fs_x0 + 30, R1 + 3420, 250, "head", "red", t_in=t5_lead - 0.45, align="left", track=0.03, t_out=t_away, z=76)
    lab(F.LEAD_TXT, fs_x0 + 30, R1 + 3680, 190, "noteb", "cream", t_in=t5_lead - 0.3, align="left", track=0.03,
        max_w=2380, t_out=t_away, z=76)
    lab("NESTL\u00c9'S POSITION", ns_x0 + 60, R1 + 1100, 240, "head", "turm", t_in=t6_said - 0.1, align="left", track=0.03,
        max_w=1500, t_out=t_away, z=76)
    # the return (line 11-12): inside labels again
    lab(F.RELAUNCH_TXT, xb, R1 + 3700, 250, "head", "cream", t_in=t11_nov - 0.1, track=0.04, max_w=3100, z=14)
    lab(F.SHARE42_TXT, xb - 820, R1 + 4500, 720, "fig", "turm", t_in=t12_jan - 0.3, t_land=t12_42, track=0.0, z=14)
    lab(F.NIELSEN_J16_TXT, xb - 820, R1 + 4760, 165, "noteb", "mute", t_in=t12_jan - 0.1, track=0.05, z=14)
    lab(F.SHARE51_TXT, xb + 820, R1 + 4500, 720, "fig", "turm", t_in=t12_jan - 0.3, t_land=t12_51, track=0.0, z=14)
    lab(F.NIELSEN_M16_TXT + "  \u00b7  NIELSEN", xb + 820, R1 + 4760, 165, "noteb", "mute", t_in=t12_march - 0.1, track=0.05, z=14)
    b_box = (XL - 1700, R1 + 400, XL + 1700, R1 + 4720)
    b_box_l = (XL - 1720, R1 + 640, XL + 920, R1 + 3780)
    b_box_r = (XL - 820, R1 + 760, XL + 1720, R1 + 3780)
    b_box2 = (XL - 1700, R1 + 400, XL + 1700, R1 + 4880)

    # ============================================================ C: the cartons (line 7)
    xc = XL
    base = R2 + 3300
    boxes = []
    tm0 = t7_destroyed - 0.45
    k = 0
    for row in range(4):
        for cc in range(5):
            boxes.append((xc - 1650 + CART_W / 2 + cc * CART_W, base - row * CART_H, tm0 + 0.035 * k, "m"))
            k += 1
    boxes.append((xc - 1650 + CART_W / 2 + 2 * CART_W, base - 4 * CART_H, tm0 + 0.035 * k, "m")); k += 1
    assert len(boxes) == F.CARTONS_MARKET
    tf0 = tm0 + 0.035 * k + 0.1
    fb = []
    for cc, n in enumerate((4, 4, 3)):
        for row in range(n):
            fb.append((xc + 370 + CART_W / 2 + cc * CART_W, base - row * CART_H, 0.0, "f"))
    fb.sort(key=lambda b: (-b[1], b[0]))
    fb = [(x, y, tf0 + 0.035 * j, kd) for j, (x, y, _, kd) in enumerate(fb)]
    assert len(fb) == F.CARTONS_FACTORY
    add(Cartons(boxes + fb, z=42))
    t_stacks = tf0 + 0.035 * len(fb) + 0.25
    add(Shutter(bC, "grey", light=(xc, R2 + 700, 2600, 1.0)))
    lab(F.CARTON_KEY_TXT, xc, R2 + 900, 200, "noteb", "cream", t_in=tm0 - 0.1, track=0.03, max_w=3150)
    lab("IN THE MARKET", xc - 1650 + 2.5 * CART_W, R2 + 1330, 185, "noteb", "mute", t_in=tm0 + 0.5, track=0.04, max_w=1800)
    lab(F.MARKET_TXT, xc - 1650 + 2.5 * CART_W, R2 + 1760, 420, "fig", "cream", t_in=tf0 - 0.05, track=0.0)
    lab("FACTORIES", xc + 370 + 1.5 * CART_W, R2 + 1420, 175, "noteb", "mute", t_in=tf0 + 0.2, track=0.04, max_w=1150)
    lab("& DEPOTS", xc + 370 + 1.5 * CART_W, R2 + 1620, 175, "noteb", "mute", t_in=tf0 + 0.2, track=0.04, max_w=1150)
    lab(F.FACTORY_TXT, xc + 370 + 1.5 * CART_W, R2 + 2040, 420, "fig", "cream", t_in=t_stacks - 0.1, track=0.0, max_w=1150)
    lab("\u2248 " + F.STOCK_TXT, xc, R2 + 4150, 700, "fig", "turm", t_in=t7_destroyed - 0.2, t_land=t7_three, track=0.0, max_w=3200)
    lab(F.STOCK_DATE_TXT, xc, R2 + 4400, 155, "noteb", "mute", t_in=t7_three + 0.2, track=0.05, max_w=3000)
    c_box = (XL - 1700, R2 + 700, XL + 1700, R2 + 4480)

    # ============================================================ D: the furnace (line 8)
    xd = XL
    mouth = (xd + 250, R3 + 2550, 2000, 1500)
    carts = [t8_burned - 0.6, t8_burned - 0.15, t8_fuel - 0.05, t8_cement + 0.1]
    add(Kiln(xd, R3, mouth, carts=carts))
    lab("FED TO CEMENT FURNACES", xd, R3 + 900, 420, "head", "cream", t_in=L(8) - 0.15, track=0.03, max_w=3200, z=74)
    lab(F.TONNES_TXT + "  \u00b7  " + F.PLANTS_TXT, xd, R3 + 3950, 240, "noteb", "cream", t_in=t8_cement - 0.2, track=0.03,
        max_w=3200, z=74)
    lab(F.PLAN_DATE_TXT, xd, R3 + 4190, 155, "noteb", "mute", t_in=t8_cement, track=0.05, max_w=3000, z=74)
    d_box = (XL - 1700, R3 + 520, XL + 1700, R3 + 4300)

    # ============================================================ E: the court (line 9)
    xe = XR
    court_rows = [("text", "IN THE HIGH COURT OF JUDICATURE", 96, "center"), ("text", "AT BOMBAY", 96, "center"), ("gap", "", 50),
                  ("text", "NESTLE INDIA LTD.", 100, "left"), ("text", "... PETITIONER", 70, "right"),
                  ("text", "VERSUS", 80, "center"),
                  ("text", "FOOD SAFETY AND STANDARDS", 100, "left"), ("text", "AUTHORITY OF INDIA & ORS.", 100, "left"),
                  ("text", "... RESPONDENTS", 70, "right"), ("gap", "", 30),
                  ("text", "CORAM: V. M. KANADE &", 70, "left"), ("text", "B. P. COLABAWALLA, JJ.", 70, "left"),
                  ("text", "DATE: " + F.COURT_DATE_TXT, 110, "left"), ("gap", "", 30),
                  ("grey", "1.0", 58),
                  ("text", "\u201c...THE IMPUGNED ORDERS", 150, "left"), ("text", "ARE LIABLE TO BE", 150, "left"), ("text", "SET ASIDE...\u201d", 150, "left"),
                  ("grey", "0.6", 58)]
    pap3 = PaperSheet(xe - 1520, R3 + 640, xe + 1300, R3 + 3640, court_rows, t_in=L(9) - 0.35, rot=-1.1, pad=150,
                      hi=(12, 14, t9_aside - 0.45, (255, 206, 40)), tag="RECREATION \u00b7 THE JUDGMENT'S WORDS, AS REPORTED")
    add(Shutter(bE, "blue", kids=[pap3], light=(xe, R3 + 700, 2600, 1.0)))
    lab("\u201cARBITRARY\u201d", xe, R3 + 4250, 560, "head", "red", t_in=t9_arb - 0.05, track=0.04, max_w=3200, sound="impact", z=76)
    lab("THE COURT'S WORD FOR THE BAN, AS REPORTED", xe, R3 + 4490, 160, "noteb", "mute", t_in=t9_arb + 0.15, track=0.04,
        max_w=3100, z=76)
    e_box = (XR - 1700, R3 + 560, XR + 1700, R3 + 4560)
    e_box_q = (XR - 1700, R3 + 2150, XR + 1500, R3 + 4560)

    # ============================================================ F: the three labs (line 10)
    xf = XR
    add(Shutter(bF, "green", light=(xf, R2 + 700, 2600, 1.0)))
    lab(F.LABS_TXT, xf, R2 + 1150, 460, "head", "cream", t_in=t10_three - 0.08, track=0.03, max_w=3200, z=76)
    for k_, city in enumerate(F.LAB_CITIES):
        add(SampleBag(xf - 1100 + 1100 * k_, R2 + 2300, 880, 1500, city, t10_cleared + 0.12 * k_, t_in=L(10) - 0.3 + 0.08 * k_,
                      rot=(-2, 1, -1)[k_]))
    lab(F.SAMPLES_TXT, xf, R2 + 3560, 250, "noteb", "green", t_in=t10_cleared + 0.45, track=0.04, max_w=3200, z=76)
    lab(F.CLEARED_DATE_TXT, xf, R2 + 3800, 155, "noteb", "mute", t_in=t10_cleared + 0.55, track=0.05, z=76)
    f_box = (XR - 1700, R2 + 680, XR + 1700, R2 + 3900)

    # ============================================================ G: the ledger (lines 13, 14)
    xg = XR
    add(Shutter(bG, "ochre", start=(1500 - HOUSE) / (FLOOR - HOUSE), light=(xg, R1 + 600, 2400, 1.0)))
    add(Counter(xg - HW, R1 + 2250, xg + HW, R1 + FLOOR))
    add(Ledger(xg - 1660, R1 + 2420, xg + 1660, R1 + 4260))
    lab("THE LESSON", xg, R1 + 1250, 440, "head", "cream", t_in=t13_lesson - 0.15, track=0.05, max_w=3000, slats=0.0, z=72)
    lp, rp = xg - 830, xg + 830
    lab("BALANCE SHEET", lp, R1 + 2780, 190, "ink", "ink", t_in=t13_lesson, write=0.45, track=0.02, max_w=1350)
    lab("ASSETS:", lp - 520, R1 + 3080, 150, "ink", "inkmute", t_in=t13_lesson + 0.35, write=0.3, track=0.02, align="left")
    lab("TRUST", lp, R1 + 3500, 330, "ink", "inkblue", t_in=t13_trust - 0.05, write=0.4, track=0.03, max_w=1350)
    lab("HABIT", lp, R1 + 3960, 330, "ink", "inkblue", t_in=t13_habit - 0.05, write=0.4, track=0.03, max_w=1350)
    lab("BEFORE THE CRISIS,", rp, R1 + 3180, 175, "ink", "ink", t_in=t14_before - 0.1, write=0.55, track=0.02, max_w=1380)
    lab("NOT AFTER", rp, R1 + 3620, 290, "ink", "inkred", t_in=t14_crisis - 0.05, write=0.45, track=0.03, max_w=1380)
    add(Highlight(rp - 640, rp + 640, R1 + 3700, 40, t14_crisis + 0.45, rgb=(200, 40, 30), dur=0.35, a=0.7))
    lab("EDUCATION, NOT ADVICE", xg, R1 + 4520, 150, "noteb", "mute", t_in=t14_protect, track=0.06, z=76)
    g_box = (XR - 1700, R1 + 700, XR + 1700, R1 + 4600)
    g_box_l = (XR - 1720, R1 + 2300, XR + 300, R1 + 4300)

    # ============================================================ camera
    boxWide = (XL - HW - 300, R0 - 400, XR + HW + 300, R1 + 5000)
    z0 = frame(0.0, *a_box, rot=-0.1, strength=0.18, light=(XL, R0 + 2700))
    frame(t1_burned, *a_box, rot=-0.06, k=1.025, strength=0.18, light=(XL, R0 + 2700))
    frame(t2_how, *a_box, rot=-0.03, k=1.05, strength=0.18, light=(XL, R0 + 2400))
    frame(E(2) + 0.02, *a_box, rot=0.0, k=1.06, strength=0.18, light=(XL, R0 + 2400))
    frame(L(3) + 0.3, *b_box, rot=0.08, strength=0.2)
    frame(E(3) + 0.05, *b_box, rot=0.05, k=1.015, strength=0.2)
    frame(t4_fssai, *b_box, rot=0.02, k=1.03, strength=0.24, light=(XL, R1 + 1500))
    frame(t4_off + 0.6, *b_box, rot=0.03, k=1.04, strength=0.2)
    frame(L(5) + 0.35, *b_box_l, rot=-0.06, strength=0.22)
    frame(E(5) + 0.05, *b_box_l, rot=-0.04, k=1.02, strength=0.22)
    frame(L(6) + 0.3, *b_box, rot=0.06, strength=0.22, light=(XL + 850, R1 + 2100))
    frame(E(6) + 0.05, *b_box, rot=0.04, k=1.02, strength=0.22, light=(XL + 850, R1 + 2100))
    frame(L(7) + 0.3, *c_box, rot=-0.08, strength=0.22)
    frame(E(7) + 0.05, *c_box, rot=-0.05, k=1.025, strength=0.22)
    frame(L(8) + 0.3, *d_box, rot=0.08, strength=0.2)
    frame(E(8) + 0.05, *d_box, rot=0.05, k=1.03, strength=0.2)
    frame(L(9) + 0.3, *e_box, rot=-0.08, strength=0.22)
    frame(t9_aside - 0.15, *e_box, rot=-0.05, k=1.01, strength=0.22, light=(XR - 200, R3 + 3100))
    frame(E(9) + 0.05, *e_box, rot=-0.03, k=1.02, strength=0.22, light=(XR, R3 + 3600))
    frame(L(10) + 0.3, *f_box, rot=0.08, strength=0.22)
    frame(E(10) + 0.05, *f_box, rot=0.05, k=1.025, strength=0.22)
    frame(L(11) + 0.35, *b_box2, rot=-0.06, strength=0.2)
    frame(E(11) + 0.1, *b_box2, rot=-0.04, k=1.01, strength=0.2)
    frame(E(12) + 0.05, *b_box2, rot=-0.02, k=1.03, strength=0.2)
    frame(L(13) + 0.3, *g_box, rot=0.08, strength=0.22)
    frame(E(13) + 0.05, *g_box, rot=0.05, k=1.025, strength=0.22)
    frame(t14_crisis + 0.5, *g_box, rot=0.03, k=1.04, strength=0.22)
    t_wide = max(t14_crisis + 1.1, t14_nestle + 0.2)
    frame(t_wide, *boxWide, rot=-0.06, strength=0.3, radius=0.62 * FH / 0.3, light=(0, R1))
    frame(t_wide + 0.4, *boxWide, rot=-0.08, k=1.03, strength=0.3, radius=0.62 * FH / 0.3, light=(0, R1))
    t_A = hold0 - 0.06
    frame(t_A, *a_box, rot=-0.1, strength=0.18, light=(XL, R0 + 2700))

    def wob(t):
        hx = 7 * math.sin(t * 0.83 + 1.3) + 4 * math.sin(t * 1.71 + 0.2) + 2.5 * math.sin(t * 3.3)
        hy = 6 * math.sin(t * 0.67 + 2.1) + 3.5 * math.sin(t * 1.93 + 1.1) + 2 * math.sin(t * 2.9 + 0.5)
        hr = 0.12 * math.sin(t * 0.51 + 0.4) + 0.05 * math.sin(t * 1.37)
        return hx, hy, hr
    k0 = [k for k in film.cam_keys if k[0] == 0.0][0]
    w0 = wob(0.0)
    n0 = int(math.ceil((dur - 0.6) * 30))
    hold = [n / 30 for n in range(n0, int(math.floor(dur * 30)) + 1)] + [dur]
    assert t_wide + 0.45 < t_A < hold[0] - 0.05, ("no room for the loop", t_wide, t_A, hold[0])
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

    film.cue("impact", t3_seventy + 0.02, 0.12)
    film.cue("shimmer", t3_seventy - 0.05, 0.12)
    film.cue("impact", t7_three + 0.02, 0.15)
    film.cue("boom", t8_burned + 0.1, 0.14)
    film.cue("riser", L(9) - 1.2, 0.3, dur=1.1)
    film.cue("shimmer", t10_cleared + 0.3, 0.14)
    film.cue("shimmer", t11_ret + 0.3, 0.12)
    film.cue("impact", t12_42 + 0.02, 0.12)
    film.cue("impact", t12_51 + 0.02, 0.14)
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
    film._roll = dict(down=t_roll_dn, up=t_roll_up)
    film._stutter = t4_june + 0.05
    film._fires = [(0.0, dur)]
    film._hits = dict(t0=0.0, l1=E(1) - 0.2, l2=t2_market + 0.3, l3=t3_seventy + 0.6, l4=t4_shelves + 0.6, l5=t5_lead + 0.4,
                      l6=t6_safe + 0.4, l7=t7_three + 0.6, l8=t8_cement + 0.5, l9=t9_arb + 0.6, l10=t10_cleared + 0.7,
                      l11=t11_nov + 0.4, l12=t12_51 + 0.5, l13=t13_habit + 0.6, l14=t14_crisis + 0.6, wide=t_wide + 0.3,
                      end=dur - 0.2)
    film._timing_report = T.report()
    film._boxes = dict(A=a_box, B=b_box, BL=b_box_l, BR=b_box_r, B2=b_box2, C=c_box, D=d_box, E=e_box, F=f_box, G=g_box,
                       WIDE=boxWide)
    return film
