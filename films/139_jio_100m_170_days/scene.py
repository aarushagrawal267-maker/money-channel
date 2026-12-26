"""139: HOW DID JIO GET 100 MILLION USERS IN 170 DAYS?  Vertical Short (1080x1920) on this film's own world,
THE TOWER IN THE MONSOON (make_board.py textures): a red-and-white banded steel lattice telecom tower at night in
monsoon rain, low clouds lit from below by a city's sodium glow, red aviation beacons blinking at every section, white
sector antennas sending out signal rings; every cluster is a white vitreous-enamel tower plate (red header band, navy
border, four stainless bolts, beaded rain) bolted to the lattice.

  THE IDEA    frame 0: the summit plate, RELIANCE JIO 2016-17, 100 MILLION USERS IN 170 DAYS, HOW?. TRUE SCALE IN TIME:
              a station-clock dial ticks real seconds while user dots light at Jio's average pace, 6.8 a second, ≈7
              lands on 'seven'. The camera dives down the tower to its foot (the bridge back in time): 5 SEP 2016, the
              signal bars light, 4G ON, the antennas send out rings; DATA / CALLS / APPS chips and ₹0 (the Welcome
              Offer). Climbing back up: THE 170 DAYS as 170 tiles in month rows lighting day by day (one tile = one
              real day), the offers' colours, and 100 SIM cards (1 SIM = 1 MILLION) lighting 16, 50, then all 100 on
              'a hundred million'. Next section: JIO PRIME, two red price tags swing in on strings (₹99 to join, ₹303 a
              month from 1 Apr 2017). Across: FREE, a red NOT A GIFT stamp, a tag PRICE PAID BY RELIANCE, Fortune's
              words. Down: the lesson, WHO IS PAYING? HOW WILL THEY EARN IT BACK?. Pull back over the tower; back to
              the summit plate (the loop).
  THE TYPE    Overpass Black / ExtraBold / Bold / SemiBold (signage), Overpass Mono (the arithmetic). Navy ink on white
              enamel, aviation red for the question and the prices, white on the red header bands and tags. Every
              figure from facts.py; a figure appears whole on its spoken word (a placeholder until then where it shows
              earlier); the SIM grid lights in three steps only (16, 50, 100), never in between.
  Layout (x: XL / XR columns, y: tops of the rows, y down; the tower's summit is row R0):
      XL  A summit / hook (R0)  1, 13   | B the pace (R0)        2
      XL  E Jio Prime (R1)      7, 8    | F the price (R1)       9, 10
      XL  D the 170 days (R2)   5, 6    | G the lesson (R2)      11, 12
      XL  C the launch (R3)     3, 4    | H antennas (R3, decor)
Camera: A -> B -> dive -> C -> D -> E -> F -> G -> wide over the top two sections -> A = the frame-0 key; the last 0.6 s
hold it frame by frame (the handheld wobble cancelled). World units are 4K px at zoom 1; a vertical frame at zoom z shows
3840/z x 6827/z. Resting frames keep lettering between 8 % and 64 % of the height and 6 % and 86.5 % of the width; Band
redraws the sky below 65.5 % and a dark fade above 6.1 % (captions, fixed lines, player icons).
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
BG = (4, 8, 18)
DIM = (2, 4, 10)
NAVY = (18, 34, 78)
NAVY_L = (52, 76, 132)
RED = (204, 32, 40)
RED_D = (142, 18, 26)
RED_L = (236, 92, 92)
GREY = (96, 104, 122)
ENAMEL = (238, 236, 228)
WHITE = (252, 251, 247)
SIGNAL = (150, 214, 255)
BEACON = (255, 46, 30)
STEEL_R = (170, 42, 36)
STEEL_W = (204, 202, 196)
BLUE = (34, 96, 196)
GOLD = (214, 170, 72)

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.08, 0.64        # a framed box sits between 8 % and 64 % of the height
LEFT_F, RIGHT_F = 0.06, 0.865    # ... and between 6 % and 86.5 % of the width

# ------------------------------------------------------------------ geography (world px, y down)
XL, XR = -2300.0, 2300.0
RP = 6300.0                                            # row pitch (one section of the tower)
R0, R1, R2, R3 = 0.0, RP, 2 * RP, 3 * RP
HW = 1700.0                                            # half width of a plate
HB = 400.0                                             # the red header band
Y_TOP, Y_FOOT = -2900.0, R3 + 6600.0                   # the tower's summit and its foot (the rooftop)
BANDH = 2100.0                                         # red / white aviation bands along the tower

LOOP = None

# ------------------------------------------------------------------ helpers (as in films 120-138)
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


def add_glow(c, x, y, r, rgb, a, sy=1.0):
    """Additive pool of light (sy squashes it vertically)."""
    if a <= 0.005:
        return
    p = rad(0, 0, r, [(rgb[0], rgb[1], rgb[2], int(255 * min(1.0, a))), (rgb[0], rgb[1], rgb[2], int(90 * min(1.0, a))),
                      (rgb[0], rgb[1], rgb[2], 0)], [0.0, 0.4, 1.0])
    p.setBlendMode(skia.BlendMode.kScreen)
    c.save(); c.translate(x, y); c.scale(1.0, sy)
    c.drawCircle(0, 0, r, p)
    c.restore()


def hsh(i, salt=0):
    """A steady pseudo-random 0..1 per index."""
    v = math.sin(i * 12.9898 + salt * 78.233) * 43758.5453
    return v - math.floor(v)


def lw(w):
    """An angular frequency rounded to a whole number of cycles over the film, so the last frame is the first's."""
    if not LOOP:
        return w
    return max(1, round(w * LOOP / (2 * math.pi))) * 2 * math.pi / LOOP


def leg_x(y):
    """Half width of the tower face at height y (it tapers towards the summit)."""
    u = (y - Y_TOP) / (Y_FOOT - Y_TOP)
    return 4250.0 + 950.0 * u


def band_rgb(y):
    return STEEL_R if int(math.floor((y - Y_TOP) / BANDH)) % 2 == 0 else STEEL_W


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
    """Signage type on the enamel ('navy', 'red', 'grey', 'blue') or on red ('white'). Rises in at t_in. A figure may wait
    in a placeholder (a dashed box with three dots) from t_in until t_land, when it lands whole with a small pop; it
    never shows any other number. write=dur: revealed left to right over dur seconds."""
    z = 70
    RGB = {"navy": NAVY, "red": RED, "grey": GREY, "white": WHITE, "blue": BLUE}

    def __init__(self, text, x, y, size, font="noteb", style="navy", rgb=None, t_in=-5.0, align="center", track=0.02,
                 t_land=None, max_w=None, sound=None, t_out=None, rise=True, z=None, write=None, ph_rgb=None):
        super().__init__(t_in, t_out, z, True)
        self.text, self.x, self.y, self.size, self.font, self.style = text, x, y, size, font, style
        self.rgb = rgb or self.RGB[style]
        self.align, self.track, self.t_land, self.max_w, self.sound, self.rise = align, track, t_land, max_w, sound, rise
        self.write, self.ph_rgb = write, ph_rgb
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
        desc = 0.22 if any(ch in self.text for ch in "gjpqy,()$\u201c\u201d") else 0.04
        top = cap_h(res, self.font, s) * (1.12 if any(ch in self.text for ch in "?%\u201c\"'\u00f7$\u20b9\u00d7") else 1.0)
        return x0, self.y - top, x0 + w, self.y + s * desc

    def bounds(self, res):
        x0, y0, x1, y1 = self.box(res)
        return skia.Rect.MakeLTRB(x0 - 900, y0 - 900, x1 + 900, y1 + 1200)

    def cues(self):
        out = []
        if self.t_land is not None and self.t_land > 0:
            out.append((self.sound or "pop", self.t_land, 0.2, {}))
        elif self.write and self.t_in > 0:
            out.append(("marker", self.t_in, 0.14, {}))
        elif self.sound and self.t_in > 0:
            out.append((self.sound, self.t_in, 0.12, {}))
        return out

    def ink(self, c, res, x, y, s, a):
        if self.style == "white":
            dtext(c, res, self.text, x, y + s * 0.035, s, self.font, paint((60, 0, 4), 0.45 * a, blur=s * 0.03), self.track,
                  self.align)
            dtext(c, res, self.text, x, y, s, self.font, paint(self.rgb, a), self.track, self.align)
            return
        # enamel signage: the ink sits a hair proud of the glaze (a faint lighter lip below, a soft sheen up top)
        dtext(c, res, self.text, x, y + s * 0.012, s, self.font, paint((255, 255, 255), 0.35 * a), self.track, self.align)
        ch = cap_h(res, self.font, s)
        p = lin(0, y - ch, 0, y, [mix(self.rgb, (255, 255, 255), 0.12), self.rgb, shade(self.rgb, 0.9)], [0.0, 0.45, 1.0])
        p.setAlphaf(a)
        dtext(c, res, self.text, x, y, s, self.font, p, self.track, self.align)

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
                mrgb = self.ph_rgb or (150, 156, 172)
                p = paint(mrgb, 0.8 * a, stroke=max(8.0, s * 0.025))
                p.setPathEffect(skia.DashPathEffect.Make([s * 0.12, s * 0.08], 0))
                c.drawRRect(rrect(x0, y0 - ch * 0.08, x1, y1 + ch * 0.04, s * 0.1), p)
                cy = (y0 + y1) / 2
                for k in (-1, 0, 1):
                    c.drawCircle((x0 + x1) / 2 + k * s * 0.22, cy, s * 0.045, paint(mrgb, 0.9 * a))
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
            sp = lin(xs - 420, y0, xs + 420, y1, [(255, 255, 255, 0), (255, 255, 255, int(150 * a)), (255, 255, 255, 0)])
            dtext(c, res, self.text, self.x, y, s, self.font, sp, self.track, self.align)
        if flash > 0:
            glow = (255, 255, 255) if self.style == "white" else self.rgb
            dtext(c, res, self.text, self.x, y, s, self.font, paint(glow, 0.3 * flash * a, blur=s * 0.08),
                  self.track, self.align)
        c.restore()


class Sky(Board):
    """The monsoon sky (tiled), darker up the tower and warmer at its foot (world-anchored gradients)."""
    z = -100

    def __init__(self):
        super().__init__("sky.png", BOARD.SKY_W)

    def draw(self, c, res, t):
        v = res.view
        tile_rect(c, tex(res, "sky", 1024), v, BOARD.SKY_W, 0, 0)
        c.drawRect(v, lin(0, Y_TOP - 2000, 0, Y_FOOT + 1500, [(0, 2, 10, 110), (0, 2, 10, 40), (0, 0, 0, 0), (0, 0, 0, 0)],
                          [0.0, 0.35, 0.8, 1.0]))
        g = lin(0, R2, 0, Y_FOOT + 1200, [(120, 70, 30, 0), (130, 76, 34, 40), (150, 88, 40, 90)], [0.0, 0.6, 1.0])
        g.setBlendMode(skia.BlendMode.kScreen)
        c.drawRect(v, g)


class Rain(Item):
    """Two layers of falling rain (tiled streaks), each scrolling down a whole number of tiles per loop."""
    z = -62

    def __init__(self, layers=((1900.0, 0.30, 4200.0), (3300.0, 0.40, 7600.0))):
        super().__init__(-5.0, None, None, False)
        self.layers = layers

    def draw(self, c, res, t):
        img = tex(res, "rain", 1024)
        v = res.view
        for i, (tile, a, speed) in enumerate(self.layers):
            if LOOP:
                k = max(1, round(speed * LOOP / tile))
                speed = k * tile / LOOP
            oy = (t * speed) % tile
            p = skia.Paint(AntiAlias=True)
            p.setAlphaf(a)
            tile_rect(c, img, v, tile, 700.0 * i, oy, p)


class Tower(Item):
    """The lattice tower face: two tapering legs, girts between the sections, X-bracing in every bay, a centre mast
    (two chords and a zigzag lacing), gusset plates at the joints, red / white aviation bands, wet highlights; the
    summit platform, the lightning rod, and the rooftop at its foot. Beacons are their own item."""
    z = -70

    def __init__(self):
        super().__init__(-5.0, None, None, False)
        girts = [Y_TOP + 300] + [R + RP - 350 for R in (R0 - RP, R0, R1, R2, R3)]
        self.girts = sorted(set(round(g) for g in girts if Y_TOP < g < Y_FOOT))
        self.members = []                                   # (x0, y0, x1, y1, width)
        ys = [Y_TOP + 300] + [g for g in self.girts if g > Y_TOP + 400] + [Y_FOOT - 80]
        for s in (-1, 1):
            self.members.append((s * leg_x(Y_TOP), Y_TOP, s * leg_x(Y_FOOT), Y_FOOT, 150))
            self.members.append((s * 260, Y_TOP + 300, s * 260, Y_FOOT, 70))
        for g in ys[:-1]:
            self.members.append((-leg_x(g), g, leg_x(g), g, 95))
        for ya, yb in zip(ys[:-1], ys[1:]):
            for s in (-1, 1):
                self.members.append((s * leg_x(ya), ya, s * 260, yb, 62))
                self.members.append((s * 260, ya, s * leg_x(yb), yb, 62))
        # the mast lacing
        y, k = Y_TOP + 300, 0
        while y < Y_FOOT - 300:
            self.members.append((-260 if k % 2 == 0 else 260, y, 260 if k % 2 == 0 else -260, y + 520, 30))
            y += 520
            k += 1
        self.joints = [(s * leg_x(g), g) for g in ys for s in (-1, 1)] + [(s * 260, g) for g in ys for s in (-1, 1)]

    def bounds(self, res):
        return skia.Rect.MakeLTRB(-6000, Y_TOP - 3000, 6000, Y_FOOT + 4000)

    def member(self, c, x0, y0, x1, y1, w, v):
        if max(x0, x1) + w < v.left() or min(x0, x1) - w > v.right() or max(y0, y1) + w < v.top() or min(y0, y1) - w > v.bottom():
            return
        # split at the aviation band boundaries
        ya, yb = min(y0, y1), max(y0, y1)
        cuts = [0.0, 1.0]
        if yb - ya > 1:
            b = math.ceil((ya - Y_TOP) / BANDH) * BANDH + Y_TOP
            while b < yb:
                cuts.append((b - y0) / (y1 - y0))
                b += BANDH
        cuts = sorted(set(min(1.0, max(0.0, u)) for u in cuts))
        dx, dy = x1 - x0, y1 - y0
        ln = math.hypot(dx, dy) or 1.0
        nx, ny = -dy / ln, dx / ln
        for u0, u1 in zip(cuts[:-1], cuts[1:]):
            if u1 - u0 < 1e-4:
                continue
            ax, ay = x0 + dx * u0, y0 + dy * u0
            bx, by = x0 + dx * u1, y0 + dy * u1
            rgb = band_rgb((ay + by) / 2)
            # shadow side, body, wet highlight (an angle iron lit from the upper left)
            c.drawLine(ax + nx * w * 0.22, ay + ny * w * 0.22, bx + nx * w * 0.22, by + ny * w * 0.22,
                       paint(shade(rgb, 0.35), 0.95, stroke=w))
            c.drawLine(ax - nx * w * 0.08, ay - ny * w * 0.08, bx - nx * w * 0.08, by - ny * w * 0.08,
                       paint(shade(rgb, 0.78), 1.0, stroke=w * 0.72))
            c.drawLine(ax - nx * w * 0.3, ay - ny * w * 0.3, bx - nx * w * 0.3, by - ny * w * 0.3,
                       paint(mix(rgb, (255, 255, 255), 0.45), 0.55, stroke=max(4.0, w * 0.12)))

    def draw(self, c, res, t):
        v = res.view
        # the rooftop at the foot: wet concrete with the city's glow in the puddles
        if v.bottom() > Y_FOOT - 200:
            c.drawRect(skia.Rect.MakeLTRB(v.left(), Y_FOOT - 60, v.right(), v.bottom() + 10),
                       lin(0, Y_FOOT - 60, 0, Y_FOOT + 2600, [(30, 32, 40), (14, 15, 20), (6, 6, 9)]))
            c.drawRect(skia.Rect.MakeLTRB(v.left(), Y_FOOT - 60, v.right(), Y_FOOT + 30), paint((120, 110, 100), 0.55))
            for i in range(-8, 9):
                px = i * 1300 + 400 * hsh(i, 3)
                add_glow(c, px, Y_FOOT + 500 + 500 * hsh(i, 4), 700 + 500 * hsh(i, 5), (150, 96, 46), 0.18, 0.12)
            for s in (-1, 1):
                x = s * leg_x(Y_FOOT)
                c.drawRect(skia.Rect.MakeLTRB(x - 420, Y_FOOT - 260, x + 420, Y_FOOT + 60), paint((96, 94, 92)))
                c.drawRect(skia.Rect.MakeLTRB(x - 420, Y_FOOT - 260, x + 420, Y_FOOT - 200), paint((150, 146, 140)))
        for (x0, y0, x1, y1, w) in self.members:
            self.member(c, x0, y0, x1, y1, w, v)
        gp = paint((58, 60, 66), 1.0)
        bolt = paint((170, 172, 176), 0.9)
        for (x, y) in self.joints:
            if v.left() - 300 < x < v.right() + 300 and v.top() - 300 < y < v.bottom() + 300:
                c.drawRect(skia.Rect.MakeLTRB(x - 120, y - 90, x + 120, y + 90), gp)
                for (bx, by) in ((-70, -45), (70, -45), (-70, 45), (70, 45)):
                    c.drawCircle(x + bx, y + by, 16, bolt)
        # the summit: a platform, a lightning rod
        if v.top() < Y_TOP + 1500:
            x0, x1 = -leg_x(Y_TOP) - 300, leg_x(Y_TOP) + 300
            c.drawRect(skia.Rect.MakeLTRB(x0, Y_TOP - 80, x1, Y_TOP + 60), paint((40, 42, 48)))
            for k in range(int((x1 - x0) / 260) + 1):
                xx = x0 + k * 260
                c.drawLine(xx, Y_TOP - 80, xx, Y_TOP - 420, paint((150, 150, 150), 0.8, stroke=18))
            c.drawLine(x0, Y_TOP - 420, x1, Y_TOP - 420, paint((180, 180, 180), 0.85, stroke=26))
            c.drawLine(0, Y_TOP - 80, 0, Y_TOP - 2300, paint((150, 150, 156), 1.0, stroke=40))


class Beacons(Item):
    """Red aviation obstruction lights on both legs at every girt and at the summit, blinking (loop-safe)."""
    z = -58

    def __init__(self, girts):
        super().__init__(-5.0, None, None, False)
        self.pts = [(0.0, Y_TOP - 2330, 0)] + [(s * (leg_x(g) + 90), g - 140, i) for i, g in enumerate(girts) for s in (-1, 1)]

    def bounds(self, res):
        return skia.Rect.MakeLTRB(-6500, Y_TOP - 3500, 6500, Y_FOOT + 1000)

    def draw(self, c, res, t):
        v = res.view
        w = lw(2 * math.pi * 0.75)
        for (x, y, i) in self.pts:
            if not (v.left() - 1500 < x < v.right() + 1500 and v.top() - 1500 < y < v.bottom() + 1500):
                continue
            ph = 0.6 * (i % 2)
            b = max(0.0, math.sin(w * t + ph)) ** 0.6
            c.drawRRect(rrect(x - 70, y - 40, x + 70, y + 130, 20), paint((30, 30, 34)))
            core = rad(x, y - 10, 95, [mix((110, 20, 16), (255, 210, 200), b), mix((90, 10, 8), BEACON, b), (40, 6, 6)],
                       [0.0, 0.45, 1.0])
            c.drawCircle(x, y - 10, 90, core)
            if b > 0.02:
                add_glow(c, x, y - 10, 1300, BEACON, 0.55 * b)
                add_glow(c, x, y - 10, 380, (255, 150, 130), 0.6 * b)


class Antenna(Item):
    """A white sector antenna (radome) on a pipe mount, or a microwave dish ('dish')."""
    z = -66

    def __init__(self, x, y, kind="panel", w=300, h=1500, side=1):
        super().__init__(-5.0, None, None, False)
        self.x, self.y, self.kind, self.w, self.h, self.side = x, y, kind, w, h, side

    def bounds(self, res):
        r = max(self.w, self.h)
        return skia.Rect.MakeLTRB(self.x - r - 400, self.y - r - 400, self.x + r + 400, self.y + r + 400)

    def draw(self, c, res, t):
        x, y = self.x, self.y
        if self.kind == "dish":
            r = self.w
            c.drawLine(x, y, x - self.side * r * 0.9, y, paint((60, 62, 68), 1.0, stroke=60))
            c.drawCircle(x + 30, y + 50, r * 1.02, paint((0, 0, 0), 0.5, blur=60))
            c.drawCircle(x, y, r, lin(x - r, y - r, x + r, y + r, [(232, 232, 228), (196, 198, 200), (140, 144, 150)]))
            c.drawCircle(x, y, r * 0.93, paint((120, 124, 130), 0.6, stroke=r * 0.04))
            c.drawCircle(x - r * 0.25, y - r * 0.3, r * 0.4, paint((255, 255, 255), 0.18, blur=r * 0.2))
            return
        w, h = self.w, self.h
        # the pipe and two clamps
        c.drawLine(x - self.side * w * 1.2, y - h * 0.32, x, y - h * 0.32, paint((70, 72, 78), 1.0, stroke=36))
        c.drawLine(x - self.side * w * 1.2, y + h * 0.32, x, y + h * 0.32, paint((70, 72, 78), 1.0, stroke=36))
        c.drawRRect(rrect(x - w / 2 + 30, y - h / 2 + 50, x + w / 2 + 30, y + h / 2 + 50, w * 0.35), paint((0, 0, 0), 0.5, blur=40))
        c.drawRRect(rrect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, w * 0.35),
                    lin(x - w / 2, 0, x + w / 2, 0, [(150, 154, 160), (236, 236, 232), (206, 208, 210), (128, 132, 140)],
                        [0.0, 0.3, 0.7, 1.0]))
        c.drawRRect(rrect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, w * 0.35), paint((90, 94, 100), 0.6, stroke=8))
        for k in (-1, 1):
            c.drawRect(skia.Rect.MakeLTRB(x - w / 2 - 14, y + k * h * 0.32 - 30, x + w / 2 + 14, y + k * h * 0.32 + 30),
                       paint((84, 86, 92)))


class Rings(Item):
    """Signal rings: arcs that grow out of an antenna and fade. bursts = [(t, n, strength)]; ambient = every `period` s
    (loop-safe), faint."""
    z = -63

    def __init__(self, x, y, side=1, bursts=(), ambient=None, spread=70.0, rmax=3400.0, life=1.7, amb_a=0.16, phase=0.0):
        super().__init__(-5.0, None, None, True)
        self.x, self.y, self.side, self.bursts, self.ambient = x, y, side, list(bursts), ambient
        self.spread, self.rmax, self.life, self.amb_a, self.phase = spread, rmax, life, amb_a, phase

    def bounds(self, res):
        r = self.rmax + 300
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def cues(self):
        return [("shimmer", tb, 0.12 * s, {}) for (tb, n, s) in self.bursts]

    def ring(self, c, u, a):
        if u <= 0 or u >= 1 or a <= 0.003:
            return
        r = 120 + (self.rmax - 120) * ease_out_cubic(u)
        al = a * (1 - u) ** 1.4
        start = (0.0 if self.side > 0 else 180.0) - self.spread / 2
        oval = skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)
        pth = skia.Path()
        pth.addArc(oval, start, self.spread)
        wd = 26 + 40 * (1 - u)
        c.drawPath(pth, paint(SIGNAL, 0.45 * al, stroke=wd * 3, blur=wd * 1.2))
        c.drawPath(pth, paint((225, 245, 255), al, stroke=wd))

    def draw(self, c, res, t):
        for (tb, n, s) in self.bursts:
            for k in range(n):
                self.ring(c, (t - tb - 0.2 * k) / self.life, s)
        if self.ambient:
            per = self.ambient
            if LOOP:
                per = LOOP / max(1, round(LOOP / per))
            for k in range(3):
                tt = (t + self.phase * per) % per - k * per
                self.ring(c, tt / (self.life * 1.3), self.amb_a)


class Plate(It):
    """A white vitreous-enamel tower plate: red header band, navy border line, four stainless bolts with rust tears,
    beaded rain, a wet sheen, the light of a work lamp; two steel brackets clamp it to the lattice."""
    z = -60

    def __init__(self, cx, y0, y1, hw=HW, header=True, seed=0):
        super().__init__(-5.0, None, None, False)
        self.cx, self.y0, self.y1, self.hw, self.header, self.seed = cx, y0, y1, hw, header, seed

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.cx - self.hw - 900, self.y0 - 900, self.cx + self.hw + 900, self.y1 + 900)

    def draw(self, c, res, t):
        x0, x1, y0, y1 = self.cx - self.hw, self.cx + self.hw, self.y0, self.y1
        # brackets to the lattice (behind the plate)
        for yy in (y0 + 320, y1 - 320):
            c.drawRect(skia.Rect.MakeLTRB(x0 - 520, yy - 55, x1 + 520, yy + 55), paint((44, 46, 52), 1.0))
            c.drawRect(skia.Rect.MakeLTRB(x0 - 520, yy - 55, x1 + 520, yy - 30), paint((110, 112, 118), 0.8))
        # the lamp's spill on the lattice around it, and the plate's shadow
        add_glow(c, self.cx, (y0 + y1) / 2, (y1 - y0) * 0.75, (255, 214, 160), 0.10, 1.0)
        c.drawRRect(rrect(x0 + 50, y0 + 90, x1 + 70, y1 + 130, 80), paint((0, 0, 0), 0.7, blur=110))
        r = rrect(x0, y0, x1, y1, 70)
        # the steel edge, then the glaze
        c.drawRRect(r, paint((58, 62, 72)))
        ri = rrect(x0 + 16, y0 + 16, x1 - 16, y1 - 16, 58)
        c.drawRRect(ri, paint(ENAMEL))
        c.save(); c.clipRRect(ri, True)
        tile_rect(c, tex(res, "enamel", 512), skia.Rect.MakeLTRB(x0, y0, x1, y1), BOARD.ENAMEL_W, x0, y0)
        if self.header:
            c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y0 + HB), lin(0, y0, 0, y0 + HB, [mix(RED, (255, 255, 255), 0.1), RED,
                                                                                    shade(RED, 0.86)]))
        # the work lamp: bright in the upper middle, falling off to the edges
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1),
                   rad(self.cx, y0 + (y1 - y0) * 0.35, (y1 - y0) * 0.95, [(0, 0, 0, 0), (0, 0, 0, 0), (10, 16, 34, 70)],
                       [0.0, 0.55, 1.0]))
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), lin(0, y0, 0, y1, [(0, 0, 0, 0), (0, 0, 0, 0), (20, 26, 44, 40)],
                                                             [0.0, 0.6, 1.0]))
        # beaded rain and a wet sheen
        pd = skia.Paint(AntiAlias=True)
        pd.setAlphaf(0.55)
        tile_rect(c, tex(res, "drops", 512), skia.Rect.MakeLTRB(x0, y0, x1, y1), BOARD.DROPS_W, x0 + 300 * self.seed,
                  y0 + 170 * self.seed, pd)
        sp = lin(x0, y0, x1, y1, [(255, 255, 255, 0), (255, 255, 255, 0), (255, 255, 255, 34), (255, 255, 255, 0)],
                 [0.0, 0.26, 0.31, 0.4])
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), sp)
        c.restore()
        # the navy border line (below the header band), chips at the corners
        ib = 70
        top = y0 + (HB + 50 if self.header else ib)
        c.drawRRect(rrect(x0 + ib, top, x1 - ib, y1 - ib, 26), paint(NAVY, 0.85, stroke=16))
        for (bx, by) in ((x0 + 120, y0 + 120), (x1 - 120, y0 + 120), (x0 + 120, y1 - 120), (x1 - 120, y1 - 120)):
            c.drawCircle(bx, by + 70, 55, paint((120, 66, 30), 0.16, blur=30))
            c.drawRect(skia.Rect.MakeLTRB(bx - 10, by + 30, bx + 10, by + 190), paint((130, 70, 34), 0.10, blur=14))
            c.drawCircle(bx, by, 44, lin(bx - 44, by - 44, bx + 44, by + 44, [(236, 238, 240), (140, 144, 150), (90, 94, 100)]))
            c.drawCircle(bx, by, 44, paint((50, 52, 58), 0.8, stroke=6))
            c.drawLine(bx - 26, by, bx + 26, by, paint((70, 72, 78), 0.9, stroke=9))


class Rule(It):
    """A navy rule across a plate (draws on from the centre)."""
    z = 60

    def __init__(self, x0, x1, y, t_in=-5.0, t_out=None, rgb=NAVY, w=14):
        super().__init__(t_in, t_out, None, False)
        self.x0, self.x1, self.y, self.rgb, self.w = x0, x1, y, rgb, w

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 50, self.y - 50, self.x1 + 50, self.y + 50)

    def draw(self, c, res, t):
        a = self.fade(t)
        u = 1.0 if self.t_in <= 0 else ease_in_out(ramp(t, self.t_in, 0.4))
        if a <= 0.01 or u <= 0:
            return
        cx, hw = (self.x0 + self.x1) / 2, (self.x1 - self.x0) / 2 * u
        c.drawRect(skia.Rect.MakeLTRB(cx - hw, self.y - self.w / 2, cx + hw, self.y + self.w / 2), paint(self.rgb, 0.85 * a))


class Clock(It):
    """A station-clock dial: off-white face, navy minute ticks, navy hands, a red seconds needle that ticks once a second
    (real time) with a little overshoot. t_tick: the needle's first tick (it rests before that)."""
    z = 64

    def __init__(self, x, y, r, t_tick, t_stop=None):
        super().__init__(-5.0, None, None, True)
        self.x, self.y, self.r, self.t_tick, self.t_stop = x, y, r, t_tick, t_stop

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.r - 400, self.y - self.r - 400, self.x + self.r + 400, self.y + self.r + 400)

    def cues(self):
        out = []
        t = self.t_tick
        while t < (self.t_stop or self.t_tick + 4):
            out.append(("tick", t, 0.22, {}))
            t += 1.0
        return out

    def angle(self, t):
        if t < self.t_tick:
            return 0.0
        tt = (min(t, self.t_stop) if self.t_stop else t) - self.t_tick
        n = math.floor(tt)
        f = tt - n
        over = 1.0 + 0.12 * math.exp(-f * 18) * math.sin(f * 40) if f < 0.25 else 1.0
        step = min(1.0, f / 0.06)
        return 6.0 * (n + step * over if f < 0.25 else n + 1)

    def draw(self, c, res, t):
        x, y, r = self.x, self.y, self.r
        c.drawCircle(x + 30, y + 60, r * 1.04, paint((0, 0, 0), 0.35, blur=60))
        c.drawCircle(x, y, r, lin(x - r, y - r, x + r, y + r, [(70, 76, 92), (28, 34, 52), (60, 66, 80)]))
        c.drawCircle(x, y, r * 0.92, rad(x, y - r * 0.2, r, [(255, 255, 252), (246, 245, 240), (226, 226, 222)]))
        for k in range(60):
            a = math.radians(k * 6)
            big = k % 5 == 0
            r0, r1 = r * (0.70 if big else 0.79), r * 0.86
            c.drawLine(x + math.sin(a) * r0, y - math.cos(a) * r0, x + math.sin(a) * r1, y - math.cos(a) * r1,
                       paint(NAVY, 1.0, stroke=r * (0.05 if big else 0.016)))
        # hour and minute hands (still, 6:48 - just a clock face)
        for (deg, ln, wd) in ((204.0, 0.48, 0.07), (288.0, 0.72, 0.05)):
            a = math.radians(deg)
            c.drawLine(x - math.sin(a) * r * 0.1, y + math.cos(a) * r * 0.1, x + math.sin(a) * r * ln, y - math.cos(a) * r * ln,
                       paint(NAVY, 1.0, stroke=r * wd))
        a = math.radians(self.angle(t))
        c.drawLine(x - math.sin(a) * r * 0.22 + 10, y + math.cos(a) * r * 0.22 + 18, x + math.sin(a) * r * 0.8 + 10,
                   y - math.cos(a) * r * 0.8 + 18, paint((0, 0, 0), 0.25, stroke=r * 0.025, blur=10))
        c.drawLine(x - math.sin(a) * r * 0.22, y + math.cos(a) * r * 0.22, x + math.sin(a) * r * 0.8, y - math.cos(a) * r * 0.8,
                   paint(RED, 1.0, stroke=r * 0.022))
        c.drawCircle(x, y, r * 0.045, paint(RED))
        c.drawCircle(x - r * 0.3, y - r * 0.35, r * 0.5, paint((255, 255, 255), 0.25, blur=r * 0.25))


class Pips(It):
    """User dots in a tray (rows of `cols`), each lighting at t0 + k / rate: real time at Jio's average pace."""
    z = 64

    def __init__(self, x0, y0, cols, rows, pitch_x, pitch_y, t0, rate, size=60):
        super().__init__(-5.0, None, None, True)
        self.x0, self.y0, self.cols, self.rows, self.px, self.py = x0, y0, cols, rows, pitch_x, pitch_y
        self.t0, self.rate, self.s = t0, rate, size

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 500, self.y0 - 500, self.x0 + self.cols * self.px + 500,
                                  self.y0 + self.rows * self.py + 500)

    def cues(self):
        return [("pop", self.t0 + k / self.rate, 0.05, {}) for k in range(0, 21, 3)]

    def person(self, c, x, y, rgb, a, sc=1.0):
        s = self.s * sc
        c.drawCircle(x, y - s * 0.95, s * 0.5, paint(rgb, a))
        pth = skia.Path()
        pth.addRRect(rrect(x - s * 0.95, y - s * 0.28, x + s * 0.95, y + s * 1.6, s * 0.85))
        c.save(); c.clipRect(skia.Rect.MakeLTRB(x - s * 2, y - s * 2, x + s * 2, y + s * 0.95))
        c.drawPath(pth, paint(rgb, a))
        c.restore()

    def draw(self, c, res, t):
        n = self.cols * self.rows
        for k in range(n):
            i, j = k % self.cols, k // self.cols
            x = self.x0 + (i + 0.5) * self.px
            y = self.y0 + (j + 0.5) * self.py
            tk = self.t0 + k / self.rate
            if t < tk:
                self.person(c, x, y, (188, 192, 202), 0.55)
                continue
            u = min(1.0, (t - tk) / 0.22)
            sc = 0.6 + 0.4 * ease_out_back(u)
            rgb = mix(RED, NAVY, min(1.0, (t - tk) / 0.5))
            self.person(c, x, y, rgb, 1.0, sc)


class Signal(It):
    """Four signal bars that light one by one from t_on (a navy outline before)."""
    z = 64

    def __init__(self, x0, base, w=130, pitch=180, h0=160, h1=600, t_on=0.0):
        super().__init__(-5.0, None, None, True)
        self.x0, self.base, self.w, self.p, self.h0, self.h1, self.t_on = x0, base, w, pitch, h0, h1, t_on

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.base - self.h1 - 300, self.x0 + 4 * self.p + 300, self.base + 300)

    def cues(self):
        return [("click", self.t_on + 0.09 * k, 0.15, {}) for k in range(4)]

    def draw(self, c, res, t):
        for k in range(4):
            h = self.h0 + (self.h1 - self.h0) * k / 3
            x = self.x0 + k * self.p
            r = rrect(x, self.base - h, x + self.w, self.base, 22)
            u = ramp(t, self.t_on + 0.09 * k, 0.12) if self.t_on > 0 else 1.0
            c.drawRRect(r, paint(NAVY, 0.85, stroke=14))
            if u > 0:
                c.drawRRect(r, paint(mix((200, 204, 214), NAVY, u), u))


class Chip(It):
    """A navy enamel chip with white type (DATA / CALLS / APPS), clicks on at t_in."""
    z = 66

    def __init__(self, text, cx, y0, w, h, t_in, size=210):
        super().__init__(t_in, None, None, True)
        self.text, self.cx, self.y0, self.w, self.h, self.size = text, cx, y0, w, h, size

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.cx - self.w, self.y0 - 400, self.cx + self.w, self.y0 + self.h + 400)

    def cues(self):
        return [("click", self.t_in, 0.25, {})]

    def draw(self, c, res, t):
        u = ramp(t, self.t_in, 0.18)
        if u <= 0:
            r = rrect(self.cx - self.w / 2, self.y0, self.cx + self.w / 2, self.y0 + self.h, self.h * 0.22)
            p = paint((150, 156, 172), 0.7, stroke=10)
            p.setPathEffect(skia.DashPathEffect.Make([40, 28], 0))
            c.drawRRect(r, p)
            return
        sc = 1.15 - 0.15 * ease_out_cubic(u)
        c.save()
        cy = self.y0 + self.h / 2
        c.translate(self.cx, cy); c.scale(sc, sc); c.translate(-self.cx, -cy)
        r = rrect(self.cx - self.w / 2, self.y0, self.cx + self.w / 2, self.y0 + self.h, self.h * 0.22)
        c.drawRRect(r, lin(0, self.y0, 0, self.y0 + self.h, [NAVY_L, NAVY, shade(NAVY, 0.8)]))
        f = res.font("label", self.size)
        dtext(c, res, self.text, self.cx, cy + cap_h(res, "label", self.size) / 2, self.size, "label", paint(WHITE, u),
              0.06, "center")
        c.restore()


class Calendar(It):
    """THE 170 DAYS: month rows of day tiles (a tile = one real day), lit one by one between t0 and t1 (linear in days).
    The tiles of the first offer are navy, the second offer's blue; the leading tile glows. Days outside the 170 are
    faint outlines."""
    z = 64

    def __init__(self, x_lab, x_tiles, y0, months, t0, t1, tile_w=70, pitch=86, row_h=120, row_p=166, split_day=118,
                 lab_size=150):
        super().__init__(-5.0, None, None, True)
        self.xl, self.xt, self.y0, self.months, self.t0, self.t1 = x_lab, x_tiles, y0, months, t0, t1
        self.tw, self.p, self.rh, self.rp, self.split, self.ls = tile_w, pitch, row_h, row_p, split_day, lab_size
        self.cells = []                                    # (x, y, day index 1..170 or 0)
        n = 0
        for r, (name, a, b) in enumerate(months):
            last = 30 if name in ("SEP", "NOV") else 28 if name == "FEB" else 31
            for d in range(1, last + 1):
                x = x_tiles + (d - 1) * pitch
                y = y0 + r * row_p
                if a <= d <= b:
                    n += 1
                    self.cells.append((x, y, n))
                else:
                    self.cells.append((x, y, 0))
        self.n = n

    def t_of(self, k):
        return self.t0 + (self.t1 - self.t0) * (k - 1) / (self.n - 1)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.xl - 400, self.y0 - 400, self.xt + 31 * self.p + 400,
                                  self.y0 + len(self.months) * self.rp + 400)

    def cues(self):
        return [("ticks", self.t0, 0.12, {})]

    def draw(self, c, res, t):
        for r, (name, a, b) in enumerate(self.months):
            y = self.y0 + r * self.rp
            dtext(c, res, name, self.xl, y + self.rh / 2 + cap_h(res, "label", self.ls) / 2, self.ls, "label",
                  paint(NAVY, 0.95), 0.04, "left")
        for (x, y, k) in self.cells:
            r = skia.Rect.MakeLTRB(x, y, x + self.tw, y + self.rh)
            if k == 0:
                c.drawRect(r, paint((176, 182, 196), 0.45, stroke=6))
                continue
            tk = self.t_of(k)
            if t < tk:
                c.drawRect(r, paint((206, 210, 220), 0.9))
                continue
            rgb = NAVY if k <= self.split else BLUE
            u = min(1.0, (t - tk) / 0.25)
            c.drawRect(r, paint(mix(RED, rgb, u), 1.0))
            if t - tk < 0.35:
                c.drawRect(r.makeOutset(14, 14), paint(RED, 0.5 * (1 - (t - tk) / 0.35), stroke=10))


class SimGrid(It):
    """100 SIM cards in a 10 x 10 grid (1 SIM = 1 million customers). steps = [(t, n)]: at t the first n SIMs are lit
    (a quick ripple in index order); never any count other than the steps."""
    z = 64

    def __init__(self, x0, y0, sw, sh, px, py, steps, cols=10, rows=10):
        super().__init__(-5.0, None, None, True)
        self.x0, self.y0, self.sw, self.sh, self.px, self.py, self.steps = x0, y0, sw, sh, px, py, steps
        self.cols, self.rows = cols, rows

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 400, self.y0 - 400, self.x0 + self.cols * self.px + 400,
                                  self.y0 + self.rows * self.py + 400)

    def sim(self, c, x, y, lit, a=1.0, glow=0.0):
        w, h = self.sw, self.sh
        cut = h * 0.28
        pth = skia.Path()
        pth.moveTo(x + cut, y); pth.lineTo(x + w, y); pth.lineTo(x + w, y + h); pth.lineTo(x, y + h); pth.lineTo(x, y + cut)
        pth.close()
        if not lit:
            c.drawPath(pth, paint((206, 210, 220), 0.9))
            c.drawPath(pth, paint((160, 166, 182), 0.8, stroke=6))
            return
        c.drawPath(pth, lin(0, y, 0, y + h, [NAVY_L, NAVY]))
        cx_, cy_ = x + w * 0.36, y + h * 0.5
        c.drawRRect(rrect(cx_ - w * 0.16, cy_ - h * 0.26, cx_ + w * 0.16, cy_ + h * 0.26, 10),
                    lin(cx_ - w * 0.16, cy_ - h * 0.26, cx_ + w * 0.16, cy_ + h * 0.26, [(240, 210, 130), GOLD, (150, 112, 40)]))
        c.drawLine(cx_ - w * 0.16, cy_, cx_ + w * 0.16, cy_, paint((120, 86, 30), 0.8, stroke=5))
        c.drawLine(cx_, cy_ - h * 0.26, cx_, cy_ + h * 0.26, paint((120, 86, 30), 0.8, stroke=5))
        if glow > 0:
            c.drawPath(pth, paint(RED, 0.8 * glow, stroke=16))

    def draw(self, c, res, t):
        n_lit, t_step, prev = 0, None, 0
        for (ts, n) in self.steps:
            if t >= ts:
                prev, n_lit, t_step = n_lit, n, ts
        for k in range(self.cols * self.rows):
            i, j = k % self.cols, k // self.cols
            x, y = self.x0 + i * self.px, self.y0 + j * self.py
            lit = k < n_lit
            glow = 0.0
            if lit and k >= prev and t_step is not None:
                tk = t_step + 0.25 * (k - prev) / max(1, n_lit - prev)
                if t < tk:
                    lit = False
                else:
                    glow = max(0.0, 1 - (t - tk) / 0.4)
            self.sim(c, x, y, lit, 1.0, glow)


class Tag(It):
    """A red enamel price tag hanging on a string from (ax, ay), swinging in at t_in from `swing` degrees and settling.
    lines = [(text, font, size, dy, rgb_style)], dy = baseline below the tag's top. The hole is at the top centre."""
    z = 68

    def __init__(self, ax, ay, string, w, h, lines, t_in, swing=-38.0, rgb=RED, t_out=None, damp=3.2):
        super().__init__(t_in, t_out, None, True)
        self.damp = damp
        self.ax, self.ay, self.string, self.w, self.h, self.lines, self.swing, self.rgb = ax, ay, string, w, h, lines, swing, rgb

    def bounds(self, res):
        r = self.string + self.h + 600
        return skia.Rect.MakeLTRB(self.ax - r, self.ay - 600, self.ax + r, self.ay + r)

    def cues(self):
        out = [("slide", self.t_in, 0.3, {}), ("click", self.t_in + 0.45, 0.2, {})]
        out += [("pop", ln[5], 0.2, {}) for ln in self.lines if len(ln) > 5]
        return out

    def angle(self, t):
        u = t - self.t_in
        return self.swing * math.exp(-u * self.damp) * math.cos(u * 7.5)

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        a = self.fade(t) * min(1.0, (t - self.t_in) / 0.12)
        ang = self.angle(t)
        c.save()
        c.translate(self.ax, self.ay); c.rotate(ang)
        # the string, the hook
        c.drawLine(0, 0, 0, self.string + 110, paint((40, 36, 34), 0.9 * a, stroke=14))
        c.drawCircle(0, 0, 34, paint((80, 82, 88), a))
        w, h, top = self.w, self.h, self.string
        ch = w * 0.16
        pth = skia.Path()
        pth.moveTo(-w / 2 + ch, top); pth.lineTo(w / 2 - ch, top); pth.lineTo(w / 2, top + ch); pth.lineTo(w / 2, top + h)
        pth.lineTo(-w / 2, top + h); pth.lineTo(-w / 2, top + ch); pth.close()
        c.save(); c.translate(40, 70)
        c.drawPath(pth, paint((0, 0, 0), 0.45 * a, blur=50))
        c.restore()
        c.drawPath(pth, lin(0, top, 0, top + h, [mix(self.rgb, (255, 255, 255), 0.12), self.rgb, shade(self.rgb, 0.82)]))
        c.drawPath(pth, paint(shade(self.rgb, 0.6), 0.8 * a, stroke=10))
        inset = 44
        pi = skia.Path()
        pi.moveTo(-w / 2 + ch + inset * 0.6, top + inset); pi.lineTo(w / 2 - ch - inset * 0.6, top + inset)
        pi.lineTo(w / 2 - inset, top + ch + inset * 0.4); pi.lineTo(w / 2 - inset, top + h - inset)
        pi.lineTo(-w / 2 + inset, top + h - inset); pi.lineTo(-w / 2 + inset, top + ch + inset * 0.4); pi.close()
        c.drawPath(pi, paint((255, 236, 230), 0.55 * a, stroke=8))
        # grommet
        c.drawCircle(0, top + 110, 46, paint((214, 206, 196), a))
        c.drawCircle(0, top + 110, 26, paint((40, 20, 20), a))
        c.drawCircle(-6, top + 102, 12, paint((255, 255, 255), 0.5 * a))
        for ln in self.lines:
            text, font, size, dy, style = ln[:5]
            t_land = ln[5] if len(ln) > 5 else None
            s = min(size, (w - 2 * inset - 60) / max(1e-6, tw(res, text, 1000, font, 0.02)) * 1000)
            if t_land is not None and t < t_land:           # the figure waits in a placeholder until it is spoken
                tw_ = tw(res, text, s, font, 0.02)
                chh = cap_h(res, font, s)
                pp = paint((255, 214, 208), 0.85 * a, stroke=max(8.0, s * 0.03))
                pp.setPathEffect(skia.DashPathEffect.Make([s * 0.12, s * 0.08], 0))
                c.drawRRect(rrect(-tw_ / 2, top + dy - chh * 1.08, tw_ / 2, top + dy + chh * 0.06, s * 0.1), pp)
                for k in (-1, 0, 1):
                    c.drawCircle(k * s * 0.22, top + dy - chh * 0.5, s * 0.045, paint((255, 214, 208), 0.9 * a))
                continue
            if t_land is not None and t < t_land + 0.25:
                u = (t - t_land) / 0.25
                c.save()
                sc = 1.12 - 0.12 * ease_out_cubic(u)
                c.translate(0, top + dy - s * 0.35); c.scale(sc, sc); c.translate(0, -(top + dy - s * 0.35))
                dtext(c, res, text, 0, top + dy, s, font, paint(WHITE, a), 0.02, "center")
                dtext(c, res, text, 0, top + dy, s, font, paint((255, 255, 255), 0.35 * (1 - u) * a, blur=s * 0.08), 0.02,
                      "center")
                c.restore()
                continue
            dtext(c, res, text, 0, top + dy + s * 0.035, s, font, paint((70, 0, 6), 0.4 * a, blur=s * 0.03), 0.02, "center")
            dtext(c, res, text, 0, top + dy, s, font, paint(WHITE if style == "white" else (255, 220, 214), a), 0.02, "center")
        c.restore()


class StampMark(It):
    """A red rubber-stamp mark (double frame, distressed) that slams on at t_in."""
    z = 74

    def __init__(self, text, cx, cy, size, rot, t_in, rgb=RED):
        super().__init__(t_in, None, None, True)
        self.text, self.cx, self.cy, self.size, self.rot, self.rgb = text, cx, cy, size, rot, rgb

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.cx - 2500, self.cy - 1200, self.cx + 2500, self.cy + 1200)

    def cues(self):
        return [("stamp", self.t_in, 0.5, {})]

    def shakes(self):
        return [(self.t_in, 18.0, 0.3)]

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        u = min(1.0, (t - self.t_in) / 0.12)
        sc = 1.6 - 0.6 * ease_out_cubic(u)
        a = min(1.0, u * 1.5)
        s = self.size
        w = tw(res, self.text, s, "fig", 0.06)
        h = cap_h(res, "fig", s)
        c.save()
        c.translate(self.cx, self.cy); c.rotate(self.rot); c.scale(sc, sc)
        pad = s * 0.35
        c.drawRRect(rrect(-w / 2 - pad + 20, -h / 2 - pad + 40, w / 2 + pad + 20, h / 2 + pad + 40, s * 0.12),
                    paint((0, 0, 0), 0.25 * a, blur=40))
        c.drawRRect(rrect(-w / 2 - pad, -h / 2 - pad, w / 2 + pad, h / 2 + pad, s * 0.12), paint(ENAMEL, 0.94 * a))
        c.saveLayer(None, None)
        c.drawRRect(rrect(-w / 2 - pad, -h / 2 - pad, w / 2 + pad, h / 2 + pad, s * 0.12), paint(self.rgb, 0.92 * a, stroke=s * 0.09))
        c.drawRRect(rrect(-w / 2 - pad * 0.62, -h / 2 - pad * 0.62, w / 2 + pad * 0.62, h / 2 + pad * 0.62, s * 0.08),
                    paint(self.rgb, 0.92 * a, stroke=s * 0.03))
        dtext(c, res, self.text, 0, h / 2, s, "fig", paint(self.rgb, 0.92 * a), 0.06, "center")
        # distress: knock out specks
        er = paint((0, 0, 0), 1.0)
        er.setBlendMode(skia.BlendMode.kDstOut)
        for k in range(90):
            px = (hsh(k, 1) - 0.5) * (w + 2 * pad)
            py = (hsh(k, 2) - 0.5) * (h + 2 * pad)
            c.drawCircle(px, py, s * (0.012 + 0.03 * hsh(k, 3) ** 3), er)
        c.restore()
        c.restore()


class Band(Item):
    """Bottom (top=False): from y down, the sky again (world-anchored), darkened, so the captions and the fixed lines sit
    on the sky and nothing of the story shows through. Top (top=True): a dark fade (the player's icons)."""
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
        pp.setAlphaf(0.6)
        tile_rect(c, tex(res, "sky", 1024), res.view, BOARD.SKY_W, 0, 0, pp)
        c.restore()
        if not self.top:
            c.drawRect(r, lin(0, y0, 0, H, [(0, 0, 0, 70), (0, 0, 0, 50), (0, 0, 0, 170)], [0.0, 0.3, 1.0]))
        else:
            c.drawRect(r, paint((0, 0, 0), 0.45))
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
            dtext(c, res, s, x, y, fs, "noteb", paint((222, 228, 240), 0.92), 0.03, "center")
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
    look = dict(board="sky.png", bg=BG, grade=(0.98, 1.0, 1.04), grain=0.02, glow=0.30, vignette=0.55, curve=0.2, dim=DIM)
    film = Film(dur, fps=30, look=look)
    kit.use_look("night")
    film.fade_in, film.fade_out = 0.0, 0.0                       # the last frame IS the first frame
    film.room_tone = [[0, dur]]
    add = film.add
    film._frames = []
    film._labels = []
    res = doc.res()

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.24, zmax=1.6, radius=None, anchor="center"):
        """Camera key that frames the world box x0..x1, y0..y1 between LEFT_F..RIGHT_F and TOP_F..BOT_F (anchor 'top' /
        'bottom': when the box is width-limited its top edge sits at TOP_F / its bottom edge at BOT_F)."""
        zw, zh = (RIGHT_F - LEFT_F) * FW / (x1 - x0), (BOT_F - TOP_F) * FH / (y1 - y0)
        z = min(zmax, zw, zh) * k
        film._frames.append((round(t, 2), round(zw, 3), round(zh, 3)))
        cx = (x0 + x1) / 2 + (0.5 - (LEFT_F + RIGHT_F) / 2) * FW / z
        cy = (y0 + y1) / 2 + (0.5 - (TOP_F + BOT_F) / 2) * FH / z
        if anchor == "top":
            cy = y0 + (0.5 - TOP_F) * FH / z
        elif anchor == "bottom":
            cy = y1 - (BOT_F - 0.5) * FH / z
        film.cam(t, cx, cy, z, rot)
        lx, ly = light or ((x0 + x1) / 2, (y0 + y1) / 2)
        film.focus(t, lx, ly, radius or 0.66 * FH / z, strength)
        return z

    def lab(*a, **kw):
        it = add(Label(*a, **kw))
        film._labels.append(it)
        return it

    hold0 = math.ceil((dur - 0.6) * 30) / 30                     # the last 0.6 s hold the frame-0 key

    # ------------------------------------------------------------ word times
    t1_mill, t1_users, t1_sev, t1_days = W(1, "million"), W(1, "users"), W(1, "seventy"), W(1, "days")
    t2_rel, t2_signed, t2_seven, t2_users, t2_sec = (W(2, "Reliance"), W(2, "signed"), W(2, "seven"), W(2, "users"),
                                                     W(2, "second"))
    t3_sep, t3_fifth, t3_twenty, t3_switch, t3_four, t3_net = (W(3, "September"), W(3, "fifth"), W(3, "twenty"),
                                                               W(3, "switched"), W(3, "four"), W(3, "network"))
    t4_data, t4_calls, t4_apps, t4_free, t4_wel = W(4, "Data"), W(4, "calls"), W(4, "apps"), W(4, "free"), W(4, "Welcome")
    t5_dec, t5_free, t5_str, t5_march = W(5, "December"), W(5, "free"), W(5, "stretched"), W(5, "March")
    t6_feb, t6_rel, t6_passed, t6_hund, t6_mill = (W(6, "February"), W(6, "Reliance"), W(6, "passed"), W(6, "hundred"),
                                                   W(6, "million"))
    t7_same, t7_bill, t7_prime, t7_nine, t7_join = (W(7, "same"), W(7, "bill"), W(7, "Prime"), W(7, "ninety"),
                                                    W(7, "join"))
    t8_three, t8_month, t8_april = W(8, "three"), W(8, "month"), W(8, "April")
    t9_free, t9_gift = W(9, "Free"), W(9, "gift")
    t10_price, t10_rel, t10_paid, t10_market, t10_over = (W(10, "price"), W(10, "Reliance"), W(10, "paid"),
                                                          W(10, "market"), W(10, "overnight"))
    t11_free, t11_who, t11_paying = W(11, "free"), W(11, "who"), W(11, "paying")
    t12_how, t12_earn, t12_back = W(12, "how"), W(12, "earn"), W(12, "back")
    t13_bec, t13_get = W(13, "Because"), W(13, "get")
    t_wide = L(13) + 0.15

    # ============================================================ the world
    sky = Sky()
    film.items[film.items.index(film.board)] = sky
    film.board = sky
    tower = add(Tower())
    add(Beacons(tower.girts))
    add(Rain())
    plates = {
        "A": (XL, R0 + 600, R0 + 4900), "B": (XR, R0 + 600, R0 + 4900),
        "E": (XL, R1 + 600, R1 + 4900), "F": (XR, R1 + 600, R1 + 4900),
        "D": (XL, R2 + 400, R2 + 5100), "G": (XR, R2 + 600, R2 + 4900),
        "C": (XL, R3 + 600, R3 + 4900),
    }
    for i, (key, (cx, y0, y1)) in enumerate(plates.items()):
        add(Plate(cx, y0, y1, seed=i))
    lamps = {}                                                   # each plate's work lamp switches on as the story reaches it

    def box(key, pad=90):
        cx, y0, y1 = plates[key]
        return (cx - HW - pad, y0 - pad, cx + HW + pad, y1 + pad)

    # antennas on the centre mast, between the plates; their rings (ambient, and bursts on cue)
    for R in (R0, R1, R2, R3):
        for s in (-1, 1):
            add(Antenna(s * 420, R + 2650, "panel", 260, 1450, side=s))
    for s in (-1, 1):                                            # the summit's own antennas
        add(Antenna(s * (leg_x(Y_TOP) - 500), Y_TOP - 1100, "panel", 300, 1500, side=-s))
    # H: the antenna cluster at the foot (decor)
    add(Antenna(XR, R3 + 2400, "panel", 360, 2100, side=-1))
    add(Antenna(XR - 1300, R3 + 2500, "panel", 320, 1900, side=1))
    add(Antenna(XR + 1300, R3 + 2500, "panel", 320, 1900, side=-1))
    add(Rings(-560, R3 + 2650, -1, bursts=[(t3_switch - 0.05, 3, 0.9)], ambient=3.1, phase=0.3))
    add(Rings(560, R3 + 2650, 1, bursts=[(t3_switch - 0.05, 3, 0.9)], ambient=3.1, phase=0.8))
    add(Rings(-560, R0 + 2650, -1, bursts=[], ambient=2.9, phase=0.1))
    add(Rings(560, R0 + 2650, 1, bursts=[(t2_seven, 2, 0.6)], ambient=2.9, phase=0.6))
    add(Rings(-560, R2 + 2650, -1, bursts=[(t6_hund - 0.05, 3, 0.9)], ambient=3.3, phase=0.4))
    add(Rings(560, R2 + 2650, 1, bursts=[(t6_hund - 0.05, 3, 0.9)], ambient=3.3, phase=0.9))
    add(Rings(-560, R1 + 2650, -1, bursts=[], ambient=3.0, phase=0.2))
    add(Rings(560, R1 + 2650, 1, bursts=[], ambient=3.0, phase=0.7))
    add(Rings(XR + 1300, R3 + 2500, 1, bursts=[(t3_switch, 2, 0.6)], ambient=3.6, phase=0.5, rmax=2600))
    add(Rings(XR - 1300, R3 + 2500, -1, bursts=[(t3_switch, 2, 0.6)], ambient=3.6, phase=0.1, rmax=2600))

    def head(key, text, t_in=-5.0, size=230):
        cx, y0, _ = plates[key]
        return lab(text, cx, y0 + HB / 2 + cap_h(res, "label", size) / 2, size, "label", "white", t_in=t_in, track=0.1,
                   max_w=2 * HW - 300, rise=False)

    # ============================================================ A: the summit / hook (frame 0, lines 1, 13)
    xa, ya, _ = plates["A"]
    head("A", "RELIANCE JIO  \u00b7  2016" + F.DASH + "17")
    big = lab(str(F.CUSTOMERS_M), xa, ya + 1730, 1500, "fig", "navy", track=0.0, max_w=2900)
    big.shine = t1_mill - 0.1
    lab("MILLION USERS", xa, ya + 2150, 380, "label", "navy", track=0.04, max_w=2900)
    lab("IN " + F.DAYS_TXT, xa, ya + 2700, 520, "fig", "navy", track=0.02, max_w=2900)
    add(Rule(xa - 1350, xa + 1350, ya + 2930))
    lab("HOW?", xa, ya + 3800, 820, "fig", "red", track=0.02, max_w=2900)
    lab("RIL  \u00b7  " + F.MILESTONE_TXT, xa, ya + 4080, 165, "noteb", "grey", track=0.08, max_w=2900)

    # ============================================================ B: the pace (line 2)
    xb, yb, _ = plates["B"]
    head("B", "EVERY SECOND  \u00b7  IN REAL TIME")
    t_tick = L(2) + 0.05
    add(Clock(xb - 820, yb + 1480, 720, t_tick, t_stop=E(2) + 0.1))
    lab(F.PER_SEC_TXT, xb + 760, yb + 1800, 1100, "fig", "red", t_in=L(2) - 0.4, t_land=t2_seven - 0.03, track=0.0,
        max_w=1500, sound="impact")
    lab("NEW USERS", xb + 760, yb + 2160, 250, "label", "navy", t_in=t2_users - 0.1, track=0.06, max_w=1550)
    add(Pips(xb - 1400, yb + 2400, 7, 5, 400, 228, t2_rel - 0.05, F.PER_SECOND, size=70))
    lab("1 DOT = 1 NEW USER, AT THE AVERAGE PACE", xb, yb + 3640, 150, "noteb", "grey", t_in=t2_sec - 0.1, track=0.05,
        max_w=2950)
    lab(F.PER_SEC_MATH_TXT, xb, yb + 3890, 150, "mono", "navy", t_in=t2_sec, track=0.0, max_w=2950)
    lab("AVERAGE, 5 SEP 2016 " + F.DASH + " 21 FEB 2017  \u00b7  RIL", xb, yb + 4120, 150, "noteb", "grey", t_in=t2_sec + 0.1,
        track=0.05, max_w=2950)

    # ============================================================ C: the launch (lines 3, 4)
    xc, yc, _ = plates["C"]
    head("C", "LAUNCH  \u00b7  RIL, 2 SEP 2016")
    lab(F.LAUNCH_DAY_TXT + " " + F.LAUNCH_MON_TXT, xc, yc + 1260, 700, "fig", "navy", t_in=L(3) - 0.6,
        t_land=t3_fifth - 0.05, track=0.02, max_w=2900, sound="impact")
    add(Signal(xc - 1450, yc + 2080, 130, 175, 170, 560, t_on=t3_switch - 0.02))
    lab("4G ON", xc - 640, yc + 2080, 560, "fig", "navy", t_in=t3_switch - 0.02, align="left", track=0.02, max_w=2050)
    lab("ALL " + str(F.SERVICE_AREAS) + " SERVICE AREAS", xc, yc + 2380, 175, "noteb", "grey", t_in=t3_four, track=0.06,
        max_w=2900)
    add(Rule(xc - 1350, xc + 1350, yc + 2560, t_in=L(4) - 0.3))
    lab("JIO WELCOME OFFER", xc, yc + 2860, 230, "label", "red", t_in=L(4) - 0.2, track=0.1, max_w=2900)
    for i, (txt, tt) in enumerate((("DATA", t4_data), ("CALLS", t4_calls), ("APPS", t4_apps))):
        add(Chip(txt, xc - 1000 + i * 1000, yc + 3000, 900, 320, tt - 0.04, size=200))
    lab(F.RS + "0", xc - 800, yc + 4020, 640, "fig", "red", t_in=t4_apps, t_land=t4_free - 0.03, track=0.0, max_w=1200,
        sound="impact")
    lab("FREE TO", xc + 50, yc + 3720, 210, "label", "navy", t_in=t4_free, align="left", track=0.06, max_w=1450)
    lab("31 DEC 2016", xc + 50, yc + 4000, 260, "label", "navy", t_in=t4_wel - 0.1, align="left", track=0.04, max_w=1450)
    lab("RIL, 1 SEP 2016", xc + 50, yc + 4190, 140, "noteb", "grey", t_in=t4_wel, align="left", track=0.06, max_w=1450)

    # ============================================================ D: the 170 days (lines 5, 6)
    xd, yd, yd1 = plates["D"]
    head("D", "THE " + F.DAYS_TXT + "  \u00b7  1 TILE = 1 DAY")
    t_sw0, t_sw1 = L(5) - 0.15, t6_hund - 0.02
    cal = add(Calendar(xd - 1530, xd - 1150, yd + 560, F.MONTHS, t_sw0, t_sw1, row_h=128, row_p=176,
                       split_day=F.FREE_DAYS_WELCOME, lab_size=140))
    assert cal.n == F.DAYS
    t_d26, t_d83 = cal.t_of(F.M1_DAY), cal.t_of(F.M2_DAY)
    ly = yd + 1780
    for i, (txt, rgb, tt) in enumerate((("WELCOME OFFER  \u00b7  " + F.WELCOME_TXT, NAVY, L(5) - 0.1),
                                        ("HAPPY NEW YEAR OFFER  \u00b7  " + F.HNY_TXT, BLUE, t5_march - 0.08))):
        yy = ly + i * 215
        add(Swatch(xd - 1530, yy - 120, 130, 130, rgb, tt))
        lab(txt, xd - 1340, yy, 155, "noteb", "navy", t_in=tt, align="left", track=0.04, max_w=2850)
    lab("1 SIM = 1 MILLION CUSTOMERS", xd, yd + 2270, 165, "label", "red", t_in=L(5) - 0.1, track=0.08, max_w=2900)
    sim_x0, sim_y0 = xd - 1300, yd + 2370
    add(SimGrid(sim_x0, sim_y0, 215, 130, 262, 163, [(t_d26, F.M1_CUSTOMERS_M), (t_d83, F.M2_CUSTOMERS_M),
                                                     (t_sw1, F.CUSTOMERS_M)]))
    for i, (num, sub, tt) in enumerate(((F.M1_TXT, F.M1_SUB, t_d26), (F.M2_TXT, F.M2_SUB, t_d83),
                                        (F.M3_TXT, F.M3_SUB, t_sw1))):
        x = xd - 1050 + i * 1050
        lab(num, x, yd + 4320, 320, "fig", "red" if i == 2 else "navy", t_in=L(5) - 0.1, t_land=tt, track=0.0,
            max_w=900, sound="pop")
        lab(sub, x, yd + 4520, 145, "noteb", "grey", t_in=tt, track=0.05, max_w=950)

    # ============================================================ E: Jio Prime (lines 7, 8)
    xe, ye, _ = plates["E"]
    head("E", "SAME DAY  \u00b7  " + F.MILESTONE_TXT)
    lab("JIO PRIME", xe, ye + 1180, 640, "fig", "navy", t_in=t7_bill - 0.1, track=0.03, max_w=2900, write=0.35)
    add(RailBar(xe - 1500, xe + 1500, ye + 1420))
    add(Tag(xe - 780, ye + 1440, 230, 1320, 1560,
            [(F.PRIME_FEE_TXT, "fig", 560, 820, "white", t7_nine - 0.03), ("TO JOIN", "label", 230, 1130, "white"),
             ("ONE-TIME FEE", "noteb", 165, 1370, "pale")], t7_prime - 0.15, swing=-34))
    add(Tag(xe + 780, ye + 1440, 430, 1320, 1560,
            [(F.PRIME_MONTH_TXT, "fig", 520, 820, "white"), ("A MONTH", "label", 230, 1130, "white"),
             (F.TARIFF_TXT, "noteb", 165, 1370, "pale")], t8_three - 0.28, swing=-30, damp=4.6))
    lab("INTRODUCTORY PRICE, AS ANNOUNCED", xe, ye + 3880, 160, "noteb", "grey", t_in=t8_april, track=0.06, max_w=2900)
    lab("RIL, " + F.MILESTONE_TXT, xe, ye + 4110, 150, "noteb", "grey", t_in=t8_april + 0.1, track=0.06, max_w=2900)

    # ============================================================ F: the price (lines 9, 10)
    xf, yf, _ = plates["F"]
    head("F", "THE PRICE")
    lab("FREE", xf, yf + 1750, 1250, "fig", "navy", t_in=E(8) - 0.2, track=0.02, max_w=2950)
    add(StampMark("NOT A GIFT", xf + 560, yf + 1860, 250, -7.0, t9_gift - 0.03))
    add(Tag(xf - 330, yf + 2200, 140, 2300, 1120,
            [("PRICE PAID BY", "label", 220, 500, "white"), ("RELIANCE", "fig", 450, 950, "white")], L(10) - 0.05,
            swing=-26))
    lab("BUYING A MARKET", xf, yf + 3730, 300, "fig", "navy", t_in=t10_market - 0.1, track=0.03, max_w=2900)
    lab("\u201cBY GIVING AWAY FREE WIRELESS SERVICE\u201d", xf, yf + 3990, 165, "noteb", "navy", t_in=t10_over - 0.2,
        track=0.02, max_w=2950)
    lab("FORTUNE, 28 FEB 2017", xf, yf + 4190, 145, "noteb", "grey", t_in=t10_over - 0.1, track=0.06, max_w=2900)

    # ============================================================ G: the lesson (lines 11, 12)
    xg, yg, _ = plates["G"]
    head("G", "LESSON")
    lab("WHEN IT'S FREE,", xg, yg + 1000, 360, "label", "navy", t_in=t11_free - 0.15, track=0.04, max_w=2900)
    lab("WHO IS PAYING?", xg, yg + 1720, 560, "fig", "red", t_in=t11_who - 0.1, track=0.02, max_w=2900, sound="impact")
    add(Rule(xg - 1350, xg + 1350, yg + 2050, t_in=E(11)))
    lab("HOW WILL THEY", xg, yg + 2560, 340, "label", "navy", t_in=t12_how - 0.1, track=0.04, max_w=2900)
    lab("EARN IT BACK?", xg, yg + 3250, 560, "fig", "red", t_in=t12_earn - 0.1, track=0.02, max_w=2900, sound="impact")
    lab("EDUCATION, NOT FINANCIAL ADVICE", xg, yg + 3950, 155, "noteb", "grey", t_in=t12_back, track=0.08, max_w=2900)

    for key, t_on in (("B", L(2) + 0.05), ("C", L(3) + 0.3), ("D", L(5) + 0.05), ("E", L(7) + 0.05), ("F", L(9) + 0.0),
                      ("G", L(11) + 0.05)):
        cx, y0, y1 = plates[key]
        lamps[key] = add(Lamp(cx, y0, y1, t_on))

    # ============================================================ camera
    a_box, b_box, c_box, d_box = box("A"), box("B"), box("C"), box("D")
    e_box, f_box, g_box = box("E"), box("F"), box("G")
    boxWide = (-leg_x(R1) - 400, Y_TOP - 2500, leg_x(R1) + 400, R1 + 5200)
    z0 = frame(0.0, *a_box, rot=-0.1, strength=0.16)
    frame(t1_days, *a_box, rot=-0.06, k=1.03, strength=0.18, light=(XL, R0 + 3000))
    frame(E(1) + 0.02, *a_box, rot=-0.04, k=1.04, strength=0.18, light=(XL, R0 + 3200))
    frame(L(2) + 0.32, *b_box, rot=0.08, strength=0.2)
    frame(t2_users, *b_box, rot=0.05, k=1.02, strength=0.2, light=(XR, R0 + 2600))
    frame(E(2) + 0.02, *b_box, rot=0.03, k=1.035, strength=0.2, light=(XR, R0 + 3000))
    # the dive: pull out over the tower, down to its foot
    zdive = 0.30
    film.cam((E(2) + L(3)) / 2 + 0.08, 0.0, (R1 + R2) / 2 + 2600, zdive, -0.6)
    film.focus((E(2) + L(3)) / 2 + 0.08, 0.0, (R1 + R2) / 2 + 2600, 0.9 * FH / zdive, 0.1)
    frame(L(3) + 0.42, *c_box, rot=-0.08, strength=0.2, light=(XL, R3 + 1800))
    frame(t3_switch + 0.1, *c_box, rot=-0.05, k=1.02, strength=0.2, light=(XL, R3 + 2300))
    frame(L(4) + 0.3, *c_box, rot=-0.03, k=1.03, strength=0.2, light=(XL, R3 + 3400))
    frame(E(4) + 0.02, *c_box, rot=-0.01, k=1.045, strength=0.2, light=(XL, R3 + 3700))
    frame(L(5) + 0.3, *d_box, rot=0.07, strength=0.2, light=(XL, R2 + 1700))
    frame(E(5) + 0.05, *d_box, rot=0.05, k=1.015, strength=0.2, light=(XL, R2 + 2600))
    frame(t6_hund + 0.25, *d_box, rot=0.03, k=1.03, strength=0.2, light=(XL, R2 + 3600))
    frame(E(6) + 0.02, *d_box, rot=0.02, k=1.04, strength=0.2, light=(XL, R2 + 3600))
    frame(L(7) + 0.32, *e_box, rot=-0.07, strength=0.2, light=(XL, R1 + 2000))
    frame(t7_nine + 0.3, *e_box, rot=-0.05, k=1.02, strength=0.2, light=(XL, R1 + 2600))
    frame(E(7) + 0.05, *e_box, rot=-0.03, k=1.03, strength=0.2, light=(XL, R1 + 2900))
    frame(E(8) + 0.02, *e_box, rot=-0.02, k=1.045, strength=0.2, light=(XL, R1 + 3000))
    frame(L(9) + 0.25, *f_box, rot=0.07, strength=0.2, light=(XR, R1 + 2000))
    frame(E(9) + 0.05, *f_box, rot=0.05, k=1.02, strength=0.2, light=(XR, R1 + 2200))
    frame(t10_market + 0.2, *f_box, rot=0.03, k=1.03, strength=0.2, light=(XR, R1 + 3000))
    frame(E(10) + 0.02, *f_box, rot=0.02, k=1.04, strength=0.2, light=(XR, R1 + 3200))
    frame(L(11) + 0.3, *g_box, rot=-0.06, strength=0.2, light=(XR, R2 + 2000))
    frame(E(11) + 0.05, *g_box, rot=-0.04, k=1.02, strength=0.2, light=(XR, R2 + 2400))
    frame(E(12) + 0.02, *g_box, rot=-0.02, k=1.035, strength=0.2, light=(XR, R2 + 3000))
    frame(t_wide + 0.35, *boxWide, rot=-0.06, strength=0.12, radius=0.7 * FH / 0.25, light=(0, R0 + 3000))
    frame(t_wide + 0.55, *boxWide, rot=-0.08, k=1.02, strength=0.12, radius=0.7 * FH / 0.25, light=(0, R0 + 3000))
    t_A = hold0 - 0.06
    frame(t_A, *a_box, rot=-0.1, strength=0.16)

    def wob(t):
        hx = 7 * math.sin(t * 0.83 + 1.3) + 4 * math.sin(t * 1.71 + 0.2) + 2.5 * math.sin(t * 3.3)
        hy = 6 * math.sin(t * 0.67 + 2.1) + 3.5 * math.sin(t * 1.93 + 1.1) + 2 * math.sin(t * 2.9 + 0.5)
        hr = 0.12 * math.sin(t * 0.51 + 0.4) + 0.05 * math.sin(t * 1.37)
        return hx, hy, hr
    k0 = [k for k in film.cam_keys if k[0] == 0.0][0]
    w0 = wob(0.0)
    n0 = int(math.ceil((dur - 0.6) * 30))
    hold = [n / 30 for n in range(n0, int(math.floor(dur * 30)) + 1)] + [dur]
    assert t_wide + 0.6 < t_A < hold[0] - 0.05, ("no room for the loop", t_wide, t_A, hold[0])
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

    film.cue("impact", t1_mill + 0.02, 0.1)
    film.cue("boom", t6_hund + 0.02, 0.1)
    film.cue("riser", t6_feb - 0.6, 0.12, dur=0.9)
    film.cue("boom", t9_gift + 0.02, 0.07)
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
    film._hits = dict(t0=0.0, l1=E(1) - 0.2, l2=t2_sec + 0.3, l3=t3_net + 0.2, l4=E(4) - 0.1, l5=t5_march + 0.3,
                      l6=t6_mill + 0.4, l7=t7_join + 0.2, l8=t8_april + 0.4, l9=t9_gift + 0.4, l10=t10_over + 0.3,
                      l11=t11_paying + 0.4, l12=t12_back + 0.3, l13=t13_get, wide=t_wide + 0.5, end=dur - 0.2)
    film._timing_report = T.report()
    film._boxes = dict(A=a_box, B=b_box, C=c_box, D=d_box, E=e_box, F=f_box, G=g_box, WIDE=boxWide)
    return film


class Swatch(It):
    """A colour key square (fades in at t_in)."""
    z = 64

    def __init__(self, x, y, w, h, rgb, t_in):
        super().__init__(t_in, None, None, False)
        self.x, self.y, self.w, self.h, self.rgb = x, y, w, h, rgb

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 300, self.y - 300, self.x + self.w + 300, self.y + self.h + 300)

    def draw(self, c, res, t):
        a = self.appear(t)
        if a <= 0:
            return
        c.drawRect(skia.Rect.MakeLTRB(self.x, self.y, self.x + self.w, self.y + self.h), paint(self.rgb, a))


class RailBar(It):
    """A short steel rail across a plate, with two hooks for the tags."""
    z = 62

    def __init__(self, x0, x1, y):
        super().__init__(-5.0, None, None, False)
        self.x0, self.x1, self.y = x0, x1, y

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.y - 300, self.x1 + 300, self.y + 300)

    def draw(self, c, res, t):
        c.drawRRect(rrect(self.x0, self.y - 40, self.x1, self.y + 40, 30),
                    lin(0, self.y - 40, 0, self.y + 40, [(220, 222, 226), (120, 124, 132), (70, 72, 80)]))
        c.drawRRect(rrect(self.x0 + 20, self.y - 20, self.x1 + 20, self.y + 60, 30), paint((0, 0, 0), 0.25, blur=20))
        for x in (self.x0, self.x1):
            c.drawCircle(x, self.y, 50, lin(x - 50, self.y - 50, x + 50, self.y + 50, [(236, 238, 240), (100, 104, 110)]))


class Lamp(It):
    """A plate's work lamp: until t_on the plate sits unlit in the night (a dark blue sheet over it and everything on
    it); at t_on the lamp flickers on (with a click) and the sheet lifts."""
    z = 80

    def __init__(self, cx, y0, y1, t_on, hw=HW):
        super().__init__(-5.0, None, None, True)
        self.cx, self.y0, self.y1, self.t_on, self.hw = cx, y0, y1, t_on, hw

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.cx - self.hw - 200, self.y0 - 200, self.cx + self.hw + 200, self.y1 + 200)

    def cues(self):
        return [("tick", self.t_on, 0.35, {}), ("click", self.t_on + 0.12, 0.2, {})]

    def dark(self, t):
        u = t - self.t_on
        if u < 0:
            return 0.84
        for (a, b, v) in ((0.0, 0.05, 0.25), (0.05, 0.10, 0.70), (0.10, 0.16, 0.12), (0.16, 0.21, 0.45)):
            if a <= u < b:
                return v
        return max(0.0, 0.45 * (1 - (u - 0.21) / 0.15))

    def draw(self, c, res, t):
        k = self.dark(t)
        if k <= 0.003:
            return
        r = rrect(self.cx - self.hw - 8, self.y0 - 8, self.cx + self.hw + 8, self.y1 + 8, 74)
        c.drawRRect(r, paint((5, 9, 22), k))
