"""125 HOW DOES 10-MINUTE DELIVERY MAKE MONEY? (INDIA).  Vertical Short (1080x1920) on this film's own world,
THE TEN-MINUTE CITY (make_board.py textures): an invented Indian city at night, seen from straight above and mapped
in light.

  THE CITY     dense flat roofs with black water tanks, sodium-lit main streets every ~1,024 world px, a dark bay to
               the west with a necklace of promenade lamps and a few fishing-boat lights, a lake to the east, parks,
               a little traffic. Dark stores are cool-white roofs that switch on; each throws a dashed cyan
               ten-minute ring; riders are warm headlight trails that run along the main streets.
  THE TYPE     neon-tube words (Tilt Neon) and lit map figures (Archivo Extra Condensed), every figure from facts.py.
  A  (bay)     frame 0 and the loop: DOES 10-MINUTE DELIVERY MAKE MONEY?, the ₹506 basket ring with the red 13.6 %
               arc eaten out of it, –₹69 LOST PER ORDER · OUR CALC (lines 1-2).
  B  (city)    one dark store lights, its 10 MIN ring sweeps out, a rider runs to a home (line 3).
  C  (bay)     the store tally: two columns of lights, 1 DOT = 1 STORE, Blinkit 2,751 / Instamart 1,240 (line 4).
  D  (city)    the rider from B reaches a home: the neon basket and its price tag ₹506 (line 5).
  E  (city)    pull back: more stores and rings, trails everywhere, 130.3 MILLION ORDERS (line 6).
  F  (city)    one route, three neon signs: RENT, PACKING, RIDER (line 7).
  G/H (bay)    THE CATCH –₹895 CRORE; 1 CRORE = 10 MILLION; ₹895 CR ÷ 130.3M ORDERS = –₹69, OUR CALC (lines 8-9).
  I/J (lake)   BLINKIT ADJUSTED PROFIT ₹184 CRORE (line 10); the camera slides down the same cluster to a 10 x 10
               grid of ₹1 cells, 0.88 of one lit: 0.9 % OF ORDER VALUE (line 11).
  K  (city)    THE BET: one store's light split into wedges, one per home (3, 6, 12, 24), each thinner; NOT CERTAIN.
Line 13 pulls back over the whole lit city, then returns to the frame-0 key; the last 0.6 s hold it frame by frame,
so the Short loops on the same picture. Everything that moves for the whole film (traffic, boats, ring dashes,
looping trails) runs a whole number of cycles over the film, so the last frame matches the first.
World units are 4K px at zoom 1; a vertical frame at zoom z shows 3840/z x 6827/z. Resting frames keep lettering
between 8 % and 64 % of the height and 6 % and 86.5 % of the width; Band redraws a dark panel below 65.5 % and above
6.1 % (captions, the fixed lines and the player's icons sit on it).
"""
import json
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
BG = (4, 6, 12)
DIM = (2, 3, 7)
INK = (240, 244, 252)
MUTE = (150, 168, 198)
CYAN = (86, 228, 255)
CYAN_D = (26, 120, 160)
RED = (255, 80, 94)
GREEN = (92, 240, 158)
WARM = (255, 224, 172)          # headlights
TAIL = (255, 60, 50)            # tail lights
SODIUM = (255, 170, 76)
COOL = (214, 240, 255)          # a lit dark-store roof

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.08, 0.64        # a framed box sits between 8 % and 64 % of the height
LEFT_F, RIGHT_F = 0.06, 0.865    # ... and between 6 % and 86.5 % of the width

# ------------------------------------------------------------------ geography (world px, y down)
XS, XM, XP = -1500.0, 4600.0, 10900.0           # column centres: the bay, the city, the lake side
LAKE = (10900.0, -3600.0, 2800.0, 5200.0)        # centre x, y, radius x, y
PARKS = [(7650.0, -8300.0, 1500.0, 1100.0), (2300.0, -1200.0, 1300.0, 900.0), (14600.0, -16400.0, 1800.0, 1300.0),
         (6400.0, -22300.0, 1600.0, 1000.0)]
GRID = json.loads((HERE / "assets" / "prep" / "city_grid.json").read_text()) if (HERE / "assets" / "prep" / "city_grid.json").exists() else None


def coast_x(y):
    return 400.0 + 110.0 * math.sin(y / 3100.0 + 0.7) + 60.0 * math.sin(y / 1270.0 + 2.1)


def in_lake(x, y, m=0.0):
    cx, cy, rx, ry = LAKE
    return ((x - cx) / (rx - m)) ** 2 + ((y - cy) / (ry - m)) ** 2 < 1.0


def main_lines(axis):
    g = GRID or {"tile": 4096.0, "xs": [0, 1024, 2048, 3072], "ys": [0, 1024, 2048, 3072]}
    return g["tile"], g["xs" if axis == "x" else "ys"]


def main_near(v, axis):
    T, ls = main_lines(axis)
    base = math.floor(v / T) * T
    return min((base + k * T + g for k in (-1, 0, 1) for g in ls), key=lambda c: abs(c - v))


def route(a, b):
    """A rider's path from a (store) to b (home): out to the nearest main street running north-south, along it to the
    main street running east-west nearest the home, along that, then in to the door."""
    ax, ay = a
    bx, by = b
    vx = main_near(ax, "x")
    hy = main_near(by, "y")
    pts = [(ax, ay), (vx, ay), (vx, hy), (bx, hy), (bx, by)]
    out = [pts[0]]
    for p in pts[1:]:
        if math.hypot(p[0] - out[-1][0], p[1] - out[-1][1]) > 1:
            out.append(p)
    return out


# ------------------------------------------------------------------ helpers (as in films 120-124)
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
    side = int(min(full, max(256, full * res.scale / 0.28)))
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


def lin(x0, y0, x1, y1, cols, pos=None):
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(x0, y0), skia.Point(x1, y1)],
                                               [skia.Color(*c) if len(c) == 4 else skia.Color(*c, 255) for c in cols], pos))
    return p


def rad(x, y, r, cols, pos=None):
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeRadial(skia.Point(x, y), max(1.0, r),
                                               [skia.Color(*c) if len(c) == 4 else skia.Color(*c, 255) for c in cols], pos))
    return p


def mix(a, b, k):
    return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))


def tinted(rgb_mul, add=(0, 0, 0), a=1.0):
    p = skia.Paint()
    r, g, b = (v / 255.0 for v in rgb_mul)
    p.setColorFilter(skia.ColorFilters.Matrix([r, 0, 0, 0, add[0] / 255, 0, g, 0, 0, add[1] / 255,
                                               0, 0, b, 0, add[2] / 255, 0, 0, 0, a, 0]))
    return p


def rrect(x0, y0, x1, y1, r):
    return skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y1), r, r)


def flick(t, t_on, dur=0.22, seed=0):
    """Neon switching on: 0 before t_on, then lit at once with a short stutter of brightness (never fully dark
    again, so the word is readable from the moment it is said), then steady."""
    if t < t_on:
        return 0.0
    u = t - t_on
    if u >= dur:
        return 1.0
    pattern = [[1, 0.35, 1, 0.6, 1, 1], [1, 0.55, 0.9, 0.4, 1, 1], [1, 0.4, 1, 0.75, 1, 1]][seed % 3]
    return float(pattern[min(len(pattern) - 1, int(u / dur * 6))])


class Poly:
    """A polyline with arc-length lookup (for trails)."""

    def __init__(self, pts):
        self.pts = pts
        self.cum = [0.0]
        for a, b in zip(pts, pts[1:]):
            self.cum.append(self.cum[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
        self.L = self.cum[-1]

    def at(self, s):
        s = max(0.0, min(self.L, s))
        for i in range(len(self.pts) - 1):
            if s <= self.cum[i + 1] or i == len(self.pts) - 2:
                a, b = self.pts[i], self.pts[i + 1]
                seg = max(1e-9, self.cum[i + 1] - self.cum[i])
                u = (s - self.cum[i]) / seg
                return a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u
        return self.pts[-1]

    def piece(self, s0, s1, step=70.0):
        s0, s1 = max(0.0, s0), min(self.L, s1)
        if s1 <= s0:
            return []
        out = [self.at(s0)]
        for i in range(len(self.pts)):
            if s0 < self.cum[i] < s1:
                out.append(self.pts[i])
        out.append(self.at(s1))
        # resample evenly (for tapering)
        P = Poly(out)
        n = max(2, int(P.L / step) + 1)
        return [P.at(P.L * k / (n - 1)) for k in range(n)]

    def bounds(self, pad):
        xs = [p[0] for p in self.pts]
        ys = [p[1] for p in self.pts]
        return skia.Rect.MakeLTRB(min(xs) - pad, min(ys) - pad, max(xs) + pad, max(ys) + pad)


class It(Item):
    """Item with an AWAY window: away = (t_leave, t_back) dims it out from t_leave and brings it back from t_back."""
    away = None

    def fade(self, t):
        k = 1.0 if self.t_out is None else 1 - ramp(t, self.t_out, 0.4)
        if self.away:
            t0, t1 = self.away
            if t >= t0:
                k *= ramp(t, t1, 0.4) if (t1 is not None and t >= t1) else 1 - ramp(t, t0, 0.4)
        return k


# ------------------------------------------------------------------ the city (board)
class City(Board):
    """Roofs, the bay, the lake, parks, the promenade necklace, boats and traffic: everything under the story."""

    def __init__(self, dur, boost=None):
        super().__init__("city.png", tile=BOARD.CITY_W)
        self.dur = dur
        self.boost = boost              # (t_up, t_down): the whole city a little brighter for the finale
        ys = np.arange(-60000.0, 60000.0, 220.0)
        self.coast = [(coast_x(y), y) for y in ys]
        sea = skia.Path()
        sea.moveTo(-90000, -60000)
        for (x, y) in self.coast:
            sea.lineTo(x, y)
        sea.lineTo(-90000, 60000)
        sea.close()
        self.sea = sea
        cx, cy, rx, ry = LAKE
        lake = skia.Path()
        for k in range(181):
            a = k / 180 * 2 * math.pi
            w = 1 + 0.035 * math.sin(3 * a + 0.4) + 0.025 * math.sin(7 * a + 1.3)
            px, py = cx + rx * w * math.cos(a), cy + ry * w * math.sin(a)
            (lake.moveTo if k == 0 else lake.lineTo)(px, py)
        lake.close()
        self.lake = lake
        self.parks = []
        for (px, py, hw, hh) in PARKS:
            p = skia.Path()
            p.addRRect(rrect(px - hw, py - hh, px + hw, py + hh, 260))
            self.parks.append(p)
        # promenade lamps: along the coast, 60 px inland, every 130 px; and around the lake
        self.lamps = []
        s = 0.0
        for (a, b) in zip(self.coast, self.coast[1:]):
            d = math.hypot(b[0] - a[0], b[1] - a[1])
            while s < d:
                u = s / d
                self.lamps.append((a[0] + (b[0] - a[0]) * u + 70, a[1] + (b[1] - a[1]) * u))
                s += 105.0
            s -= d
        for k in range(150):
            a = k / 150 * 2 * math.pi
            w = 1 + 0.035 * math.sin(3 * a + 0.4) + 0.025 * math.sin(7 * a + 1.3)
            self.lamps.append((cx + (rx * w + 70) * math.cos(a), cy + (ry * w + 70) * math.sin(a)))
        rng = np.random.default_rng(5)
        self.boats = [(float(rng.uniform(-9000, -500)), float(rng.uniform(-30000, 12000)), float(rng.uniform(0, 6.28)),
                       float(rng.uniform(120, 380))) for _ in range(160)]
        self.boats = [b for b in self.boats if b[0] < coast_x(b[1]) - 250 and not (-3150 < b[0] < 250)]
        # traffic: cars per lane repeat every P world px and run a whole number of P over the film (loops)
        self.P = 1500.0
        self.v = round(420.0 * dur / self.P) * self.P / dur

    def draw(self, c, res, t):
        v = res.view
        z = res.screen_scale / max(1e-6, res.scale)          # camera zoom
        b = 1.0
        if self.boost:
            b += 0.45 * ramp(t, self.boost[0], 0.6) * (1 - ramp(t, self.boost[1], 0.5))
        tile_rect(c, tex(res, "city", 2048), v, BOARD.CITY_W, 0, 0, tinted((228 * b, 226 * b, 236 * b)))
        # parks
        for p in self.parks:
            if skia.Rect.Intersects(p.getBounds(), v):
                c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True)
                tile_rect(c, tex(res, "trees", 1024), v, BOARD.TREES_W, 0, 0, tinted((330, 360, 340)))
                c.restore()
                c.drawPath(p, paint((255, 170, 80), 0.10, stroke=40))
        # traffic on the main streets (only when it can be seen)
        if z > 0.3:
            self.draw_traffic(c, res, t, v)
        # the bay and the lake
        for path in (self.sea, self.lake):
            if not skia.Rect.Intersects(path.getBounds(), v):
                continue
            c.save(); c.clipPath(path, skia.ClipOp.kIntersect, True)
            tile_rect(c, tex(res, "sea", 1024), v, BOARD.SEA_W, 0, 0, tinted((235, 240, 255)))
            c.restore()
            c.drawPath(path, paint((40, 60, 90), 0.55, stroke=36))
            c.drawPath(path, paint((10, 16, 28), 0.9, stroke=12))
        # boats on the bay (drift a little, a whole number of cycles)
        for (bx, by, ph, amp) in self.boats:
            if not v.contains(bx, by):
                continue
            x = bx + amp * math.sin(2 * math.pi * t / self.dur * 2 + ph)
            c.drawCircle(x, by, 60, paint(WARM, 0.12))
            c.drawCircle(x, by, 14, paint(WARM, 0.9))
            c.drawCircle(x + 40, by + 18, 9, paint((120, 255, 160), 0.7))
        # promenade necklace
        lo, hi = v.top() - 200, v.bottom() + 200
        gl, core = paint((255, 200, 120), 0.14), paint((255, 236, 200), 0.95)
        rc = max(9.0, 1.1 / max(1e-6, res.screen_scale))
        for (x, y) in self.lamps:
            if lo < y < hi and v.left() - 200 < x < v.right() + 200:
                c.drawCircle(x, y, rc * 4.0, gl)
                c.drawCircle(x, y, rc, core)

    def draw_traffic(self, c, res, t, v):
        T, xs = main_lines("x")
        _, ys = main_lines("y")
        P = self.P
        head, tail = paint(WARM, 0.85), paint(TAIL, 0.8)
        hg, tg = paint(WARM, 0.12), paint(TAIL, 0.12)
        x0, x1, y0, y1 = v.left(), v.right(), v.top(), v.bottom()
        off = self.v * t
        kx0, kx1 = int(math.floor(x0 / T)) - 1, int(math.ceil(x1 / T)) + 1
        ky0, ky1 = int(math.floor(y0 / T)) - 1, int(math.ceil(y1 / T)) + 1
        for k in range(kx0, kx1):
            for i, g in enumerate(xs):
                x = k * T + g
                if not (x0 < x < x1):
                    continue
                for lane, (dx, sign, p1, p2) in enumerate(((-9, 1, head, hg), (9, -1, tail, tg))):
                    base = (i * 331 + k * 97 + lane * 613) % P
                    y = math.floor((y0 - base - sign * off) / P) * P + base + sign * off
                    while y < y1:
                        if not self.wet(x, y):
                            c.drawCircle(x + dx, y, 30, p2)
                            c.drawCircle(x + dx, y, 8, p1)
                        y += P
        for k in range(ky0, ky1):
            for i, g in enumerate(ys):
                y = k * T + g
                if not (y0 < y < y1):
                    continue
                for lane, (dy, sign, p1, p2) in enumerate(((9, 1, head, hg), (-9, -1, tail, tg))):
                    base = (i * 457 + k * 131 + lane * 389) % P
                    x = math.floor((x0 - base - sign * off) / P) * P + base + sign * off
                    while x < x1:
                        if not self.wet(x, y):
                            c.drawCircle(x, y + dy, 30, p2)
                            c.drawCircle(x, y + dy, 8, p1)
                        x += P

    def wet(self, x, y):
        return x < coast_x(y) + 60 or in_lake(x, y, -60)


# ------------------------------------------------------------------ dark stores, rings, homes, trails
class Store(It):
    """A dark store: a warehouse roof that is just another dark roof until t_on, then switches on cool white
    (roll-shutter ribs, a cyan halo)."""
    z = 10

    def __init__(self, x, y, w=520.0, h=360.0, t_on=-5.0, seed=0, halo=1.0):
        super().__init__(-5.0, None, None, True)
        self.x, self.y, self.w, self.h, self.t_on, self.seed, self.halo = x, y, w, h, t_on, seed, halo

    def bounds(self, res):
        r = max(self.w, self.h) * 1.6
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def cues(self):
        return [("click", self.t_on, 0.10, {})] if self.t_on > 0 else []

    def draw(self, c, res, t):
        x0, y0, x1, y1 = self.x - self.w / 2, self.y - self.h / 2, self.x + self.w / 2, self.y + self.h / 2
        c.drawRect(skia.Rect.MakeLTRB(x0 + 8, y0 + 10, x1 + 12, y1 + 14), paint((0, 0, 0), 0.45, blur=10))
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), paint((40, 44, 56)))                      # just another roof
        c.drawRect(skia.Rect.MakeLTRB(x1 - 10, y0, x1, y1), paint((22, 24, 32)))
        k = flick(t, self.t_on, seed=self.seed) * self.fade(t) if self.t_on <= t else (1.0 if self.t_on < -1 else 0.0)
        if self.t_on < -1:
            k = self.fade(t)
        if k > 0.01:
            c.drawCircle(self.x, self.y, max(self.w, self.h) * 1.5, rad(self.x, self.y, max(self.w, self.h) * 1.5,
                         [(*CYAN, int(70 * k * self.halo)), (*CYAN, int(18 * k * self.halo)), (*CYAN, 0)], [0, 0.45, 1]))
            c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), paint(COOL, 0.92 * k))
            rib = paint((120, 160, 190), 0.55 * k, stroke=7)
            yy = y0 + 34
            while yy < y1 - 20:
                c.drawLine(x0 + 26, yy, x1 - 26, yy, rib)
                yy += 34
            c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), paint(CYAN, 0.9 * k, stroke=14))
            # the loading bay on the south side: a lit apron and riders' scooters waiting, headlights on
            c.drawRect(skia.Rect.MakeLTRB(x0 + 40, y1 + 10, x1 - 40, y1 + 120), paint((120, 170, 200), 0.35 * k))
            for i in range(5):
                sx = x0 + 80 + i * (self.w - 160) / 4
                c.drawRoundRect(skia.Rect.MakeLTRB(sx - 16, y1 + 30, sx + 16, y1 + 100), 10, 10, paint((40, 44, 52), k))
                c.drawCircle(sx, y1 + 104, 9, paint(WARM, 0.9 * k))
                c.drawCircle(sx, y1 + 104, 34, paint(WARM, 0.18 * k))
        else:
            c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), paint((60, 66, 80), 0.35, stroke=4))


class Ring(It):
    """The ten-minute ring: a dashed cyan circle that sweeps out from the top at t_in (with a pulse), dashes creeping
    round (a whole number of turns over the film)."""
    z = 12

    def __init__(self, x, y, r, t_in, dur_film, label=None, label_ang=-38.0, label_size=250, width=22.0, sweep=0.55,
                 alpha=1.0, sound="shimmer"):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.r, self.dur, self.label, self.ang = x, y, r, dur_film, label, label_ang
        self.ls, self.width, self.sweep, self.alpha, self.sound = label_size, width, sweep, alpha, sound

    def bounds(self, res):
        r = self.r + 900
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def cues(self):
        return [(self.sound, self.t_in, 0.10, {})] if (self.t_in > 0 and self.sound) else []

    def label_box(self, res):
        a = math.radians(self.ang)
        lx, ly = self.x + (self.r + 90) * math.cos(a), self.y + (self.r + 90) * math.sin(a)
        w = tw(res, self.label, self.ls, "neon", 0.04)
        return lx, ly - cap_h(res, "neon", self.ls), lx + w, ly

    def draw(self, c, res, t):
        a = self.fade(t) * self.alpha
        if a <= 0.01:
            return
        u = 1.0 if self.t_in < 0 else min(1.0, (t - self.t_in) / self.sweep)
        e = ease_in_out(u)
        rect = skia.Rect.MakeLTRB(self.x - self.r, self.y - self.r, self.x + self.r, self.y + self.r)
        circ = 2 * math.pi * self.r
        wd0 = max(self.width, 2.4 / max(1e-6, res.screen_scale))
        dash = circ / round(circ / 150.0)
        phase = (t / self.dur * 3.0) % 1.0 * dash
        for (wd, al, bl) in ((wd0 * 4, 0.22, wd0 * 1.6), (wd0, 0.95, None)):
            p = paint(CYAN, al * a, stroke=wd, blur=bl)
            p.setStrokeCap(skia.Paint.kButt_Cap)
            p.setPathEffect(skia.DashPathEffect.Make([dash * 0.62, dash * 0.38], phase))
            path = skia.Path()
            path.addArc(rect, -90, 360 * e)
            c.drawPath(path, p)
        if self.t_in > 0 and self.t_in <= t < self.t_in + 0.9:            # pulse
            v = (t - self.t_in) / 0.9
            c.drawCircle(self.x, self.y, self.r * (0.25 + 0.85 * ease_out_cubic(v)), paint(CYAN, 0.45 * (1 - v) * a, stroke=40))
        if self.label and e >= 1.0:
            k = flick(t, (self.t_in if self.t_in > 0 else -5) + self.sweep, 0.25) if self.t_in > 0 else 1.0
            lx, ly, _, ly2 = self.label_box(res)
            neon_text(c, res, self.label, lx, ly2, self.ls, CYAN, a * k, track=0.04)


class Home(It):
    """A home's roof that lights warm when its order is coming (a porch light)."""
    z = 11

    def __init__(self, x, y, t_on, w=240.0, h=170.0):
        super().__init__(t_on, None, None, False)
        self.x, self.y, self.w, self.h = x, y, w, h

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 600, self.y - 600, self.x + 600, self.y + 600)

    def draw(self, c, res, t):
        k = min(1.0, (t - self.t_in) / 0.25) * self.fade(t)
        if k <= 0:
            return
        c.drawCircle(self.x, self.y, 520, rad(self.x, self.y, 520, [(255, 200, 130, int(90 * k)), (255, 190, 120, 0)]))
        r = skia.Rect.MakeLTRB(self.x - self.w / 2, self.y - self.h / 2, self.x + self.w / 2, self.y + self.h / 2)
        c.drawRect(r, paint((255, 214, 160), 0.85 * k))
        c.drawRect(r, paint((255, 240, 210), 0.9 * k, stroke=8))


class Trail(It):
    """A rider's headlight trail along a path. once: the head runs the path from t0 over `run` s, then the tail
    pulls into the door. loop: `laps` whole runs over the film (phase 0..1), so it loops with the Short."""
    z = 14

    def __init__(self, pts, t0, run=1.0, mode="once", laps=1, phase=0.0, dur_film=None, tail=1100.0, width=24.0,
                 rgb=WARM, t_end=None, alpha=1.0, sound=None):
        super().__init__(t0 if mode == "once" else -5.0, None, None, sound is not None)
        self.P = Poly(pts)
        self.t0, self.run, self.mode, self.laps, self.phase, self.dur = t0, run, mode, laps, phase, dur_film
        self.tail, self.width, self.rgb, self.t_end, self.alpha, self.sound = tail, width, rgb, t_end, alpha, sound
        self.t_start = t0                   # loop: trails only show from t0 (but keep their phase)

    def bounds(self, res):
        return self.P.bounds(400)

    def cues(self):
        return [(self.sound, self.t0, 0.08, {})] if self.sound else []

    def head(self, t):
        """(s of the head, tail length) or None."""
        L = self.P.L
        if self.mode == "once":
            if t < self.t0:
                return None
            u = (t - self.t0) / self.run
            if u <= 1:
                return L * ease_in_out(u), self.tail
            v = (t - self.t0 - self.run) / 0.5
            if v >= 1:
                return None
            return L, self.tail * (1 - v)
        cyc = (t / self.dur * self.laps + self.phase) % 1.0
        span = L + self.tail
        return cyc * span, self.tail

    def draw(self, c, res, t):
        if self.mode == "loop" and (t < self.t_start or (self.t_end is not None and t >= self.t_end + 0.4)):
            return
        a = self.fade(t) * self.alpha
        if self.mode == "loop":
            a *= min(1.0, (t - self.t_start) / 0.4)
            if self.t_end is not None and t >= self.t_end:
                a *= 1 - (t - self.t_end) / 0.4
        h = self.head(t)
        if h is None or a <= 0.01:
            return
        s, tl = h
        wd = max(self.width, 3.0 / max(1e-6, res.screen_scale))
        pts = self.P.piece(s - tl, s)
        n = len(pts)
        if n >= 2:
            for i in range(n - 1):
                f = (i + 1) / (n - 1)
                p = paint(self.rgb, a * 0.10 * f, stroke=wd * 5.0)
                c.drawLine(*pts[i], *pts[i + 1], p)
            for i in range(n - 1):
                f = (i + 1) / (n - 1)
                p = paint(mix(self.rgb, (255, 255, 255), 0.3 * f), a * (0.15 + 0.85 * f ** 1.6), stroke=wd * (0.35 + 0.65 * f))
                c.drawLine(*pts[i], *pts[i + 1], p)
        if s <= self.P.L + 1:
            hx, hy = self.P.at(s)
            c.drawCircle(hx, hy, wd * 3.2, paint(self.rgb, 0.25 * a))
            c.drawCircle(hx, hy, wd * 0.9, paint((255, 250, 235), a))


# ------------------------------------------------------------------ type
def neon_text(c, res, text, x, y, size, rgb, a, track=0.04, align="left", font="neon"):
    """Neon tubes: a wide soft glow, a tighter glow, and a pale core."""
    if a <= 0.01:
        return
    dtext(c, res, text, x, y, size, font, paint(rgb, 0.42 * a, blur=size * 0.13), track, align)
    dtext(c, res, text, x, y, size, font, paint(rgb, 0.75 * a, blur=size * 0.035), track, align)
    dtext(c, res, text, x, y, size, font, paint(mix(rgb, (255, 255, 255), 0.45), a), track, align)


class Neon(It):
    """A neon word that switches on at t_on (a stutter, then steady with a faint hum). dim = letter indices that
    stay half-dark and stutter now and then (a sign that is not quite working: NOT CERTAIN)."""
    z = 70

    def __init__(self, text, x, y, size, rgb=CYAN, t_on=-5.0, align="left", track=0.04, dim=(), seed=0, sound="click",
                 dur_film=None):
        super().__init__(t_on, None, None, True)
        self.text, self.x, self.y, self.size, self.rgb, self.t_on = text, x, y, size, rgb, t_on
        self.align, self.track, self.dim, self.seed, self.sound, self.dur = align, track, set(dim), seed, sound, dur_film

    def width(self, res):
        return tw(res, self.text, self.size, "neon", self.track)

    def box(self, res):
        w = self.width(res)
        x0 = self.x - (w / 2 if self.align == "center" else w if self.align == "right" else 0)
        return x0, self.y - cap_h(res, "neon", self.size), x0 + w, self.y + self.size * 0.05

    def bounds(self, res):
        x0, y0, x1, y1 = self.box(res)
        return skia.Rect.MakeLTRB(x0 - 600, y0 - 600, x1 + 600, y1 + 600)

    def cues(self):
        return [(self.sound, self.t_on, 0.12, {})] if (self.t_on > 0 and self.sound) else []

    def draw(self, c, res, t):
        a = self.fade(t) * (flick(t, self.t_on, seed=self.seed) if self.t_on > 0 else 1.0)
        if a <= 0.01:
            return
        if not self.dim:
            neon_text(c, res, self.text, self.x, self.y, self.size, self.rgb, a, self.track, self.align)
            return
        f = res.font("neon", self.size)
        widths = f.getWidths(f.textToGlyphs(self.text))
        gap = self.track * self.size
        total = sum(widths) + gap * (len(self.text) - 1)
        x = self.x - (total / 2 if self.align == "center" else total if self.align == "right" else 0)
        for i, ch in enumerate(self.text):
            k = a
            if i in self.dim:
                u = (t - self.t_on) * 7.0 + i * 1.7
                k *= 0.5 + 0.5 * max(0.0, math.sin(u) * math.sin(u * 0.37 + 1.0)) ** 6
            neon_text(c, res, ch, x, self.y, self.size, self.rgb, k, 0.0, "left")
            x += widths[i] + gap


class Label(It):
    """Map type: Archivo / IBM Plex, a dark halo behind it (legible over the lit city). Rises in at t_in. A figure
    may wait in a placeholder slot (a dim dashed box with three dots) from t_in until t_land, when it lands whole
    with a small pop and a flash; it never shows any other number."""
    z = 70

    def __init__(self, text, x, y, size, font="head", rgb=INK, t_in=-5.0, align="left", track=0.02, glow=0.0,
                 t_land=None, halo=0.8, max_w=None, sound=None, rise=True):
        super().__init__(t_in, None, None, True)
        self.text, self.x, self.y, self.size, self.font, self.rgb = text, x, y, size, font, rgb
        self.align, self.track, self.glow, self.t_land, self.halo, self.sound, self.rise = align, track, glow, t_land, halo, sound, rise
        self.max_w = max_w

    def sz(self, res):
        if self.max_w:
            return min(self.size, self.max_w / max(1e-6, tw(res, self.text, 1000, self.font, self.track)) * 1000)
        return self.size

    def box(self, res):
        s = self.sz(res)
        w = tw(res, self.text, s, self.font, self.track)
        x0 = self.x - (w / 2 if self.align == "center" else w if self.align == "right" else 0)
        return x0, self.y - cap_h(res, self.font, s), x0 + w, self.y + s * 0.04

    def bounds(self, res):
        x0, y0, x1, y1 = self.box(res)
        return skia.Rect.MakeLTRB(x0 - 700, y0 - 700, x1 + 700, y1 + 700)

    def cues(self):
        out = []
        if self.t_land is not None and self.t_land > 0:
            out.append((self.sound or "pop", self.t_land, 0.16, {}))
        elif self.sound and self.t_in > 0:
            out.append((self.sound, self.t_in, 0.08, {}))
        return out

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        s = self.sz(res)
        dy = 0.0
        if self.t_in > 0 and self.t_land is None:
            u = (t - self.t_in) / 0.3
            if u < 1:
                a *= max(0.0, u)
                dy = 50 * (1 - ease_out_cubic(max(0.0, u))) if self.rise else 0.0
        if self.t_land is not None and t < self.t_land:
            x0, y0, x1, y1 = self.box(res)
            if self.t_in > 0:
                a *= min(1.0, max(0.0, (t - self.t_in) / 0.3))
            if a <= 0.01:
                return
            ch = y1 - y0
            p = paint(MUTE, 0.45 * a, stroke=max(8.0, s * 0.03))
            p.setPathEffect(skia.DashPathEffect.Make([s * 0.12, s * 0.08], 0))
            c.drawRRect(rrect(x0, y0 - ch * 0.08, x1, y1 + ch * 0.06, s * 0.1), p)
            cy = (y0 + y1) / 2
            for k in (-1, 0, 1):
                c.drawCircle((x0 + x1) / 2 + k * s * 0.22, cy, s * 0.045, paint(MUTE, 0.6 * a))
            return
        sc = 1.0
        flash = 0.0
        if self.t_land is not None and t < self.t_land + 0.25:
            u = (t - self.t_land) / 0.25
            sc = 1.12 - 0.12 * ease_out_cubic(u)
            flash = 1 - u
        x0, y0, x1, y1 = self.box(res)
        c.save()
        if sc != 1.0:
            cx_, cy_ = (x0 + x1) / 2, (y0 + y1) / 2
            c.translate(cx_, cy_); c.scale(sc, sc); c.translate(-cx_, -cy_)
        y = self.y + dy
        if self.halo > 0:
            dtext(c, res, self.text, self.x, y, s, self.font, paint((0, 0, 0), self.halo * a, blur=s * 0.22), self.track, self.align)
        if self.glow > 0:
            dtext(c, res, self.text, self.x, y, s, self.font, paint(self.rgb, self.glow * 0.5 * a, blur=s * 0.12), self.track, self.align)
        dtext(c, res, self.text, self.x, y, s, self.font, paint(self.rgb, a), self.track, self.align)
        if flash > 0:
            dtext(c, res, self.text, self.x, y, s, self.font, paint((255, 255, 255), 0.6 * flash * a, blur=s * 0.08), self.track, self.align)
        c.restore()


class Pool(It):
    """A soft dark pool behind a block of type on the lit city (like the halo of a map label)."""
    z = 50

    def __init__(self, x0, y0, x1, y1, t_in=-5.0, strength=0.72):
        super().__init__(t_in, None, None, False)
        self.r = (x0, y0, x1, y1)
        self.strength = strength

    def bounds(self, res):
        x0, y0, x1, y1 = self.r
        return skia.Rect.MakeLTRB(x0 - 900, y0 - 900, x1 + 900, y1 + 900)

    def draw(self, c, res, t):
        a = self.fade(t)
        if self.t_in > 0:
            a *= min(1.0, max(0.0, (t - self.t_in) / 0.35))
        if a <= 0.01:
            return
        x0, y0, x1, y1 = self.r
        c.drawRRect(rrect(x0 - 200, y0 - 200, x1 + 200, y1 + 200, 400), paint(BG, self.strength * a, blur=320))


# ------------------------------------------------------------------ charts and signs
class BasketRing(It):
    """The average basket as a ring (₹506 all round); the red arc is the loss on it (13.6 %), eaten out from the top."""
    z = 60

    def __init__(self, x, y, r, share, width=130.0, t_in=-5.0, t_arc=-5.0, dur_film=None):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.r, self.share, self.width, self.t_arc, self.dur = x, y, r, share, width, t_arc, dur_film

    def bounds(self, res):
        r = self.r + 700
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def cues(self):
        return [("shimmer", self.t_arc, 0.1, {})] if self.t_arc > 0 else []

    def draw(self, c, res, t):
        a = self.fade(t)
        if self.t_in > 0:
            a *= min(1.0, max(0.0, (t - self.t_in) / 0.35))
        if a <= 0.01:
            return
        rect = skia.Rect.MakeLTRB(self.x - self.r, self.y - self.r, self.x + self.r, self.y + self.r)
        c.drawCircle(self.x, self.y, self.r - self.width * 0.5, paint(BG, 0.8 * a, blur=60))
        c.drawCircle(self.x, self.y, self.r, paint(INK, 0.18 * a, stroke=self.width * 2.2, blur=self.width * 0.6))
        u = 1.0 if self.t_arc < 0 else min(1.0, max(0.0, (t - self.t_arc) / 0.5))
        sweep = 360 * self.share * ease_in_out(u)
        gap = 2.2
        p = paint(INK, 0.95 * a, stroke=self.width)
        p.setStrokeCap(skia.Paint.kButt_Cap)
        path = skia.Path(); path.addArc(rect, -90 + sweep + gap, 360 - sweep - 2 * gap); c.drawPath(path, p)
        if sweep > 0.5:
            for (wd, al, bl) in ((self.width * 2.2, 0.45, self.width * 0.6), (self.width * 1.12, 1.0, None)):
                q = paint(RED, al * a, stroke=wd, blur=bl)
                q.setStrokeCap(skia.Paint.kButt_Cap)
                path = skia.Path(); path.addArc(rect, -90, sweep); c.drawPath(path, q)


class DotTally(It):
    """Columns of store lights, 1 dot = 1 store, `cols` across; each column fills from the bottom over its window
    (a bright front rides the top while it rises). The images are drawn once per render size."""
    z = 40

    def __init__(self, base_y, columns, pitch=30.0, cols=25, rgb=CYAN):
        super().__init__(-5.0, None, None, True)
        self.by, self.columns, self.p, self.cols, self.rgb = base_y, columns, pitch, cols, rgb

    def col_h(self, n):
        return math.ceil(n / self.cols) * self.p

    def col_top(self, i):
        return self.by - self.col_h(self.columns[i]["n"])

    def bounds(self, res):
        x0 = min(c_["x"] for c_ in self.columns) - 300
        x1 = max(c_["x"] + self.cols * self.p for c_ in self.columns) + 300
        top = min(self.col_top(i) for i in range(len(self.columns))) - 300
        return skia.Rect.MakeLTRB(x0, top, x1, self.by + 300)

    def cues(self):
        return [("ticks", c_["t0"], 0.12, {}) for c_ in self.columns if c_["t0"] > 0]

    def image(self, res, i):
        key = f"tally_{i}_{res.scale:.3f}"
        if key not in res.imgs:
            n = self.columns[i]["n"]
            k = max(0.2, min(1.0, res.scale / 0.28)) * 0.5            # image px per world px
            w, h = int(self.cols * self.p * k) + 2, int(self.col_h(n) * k) + 2
            surf = skia.Surface(w, h)
            with surf as cv:
                cv.clear(skia.Color(0, 0, 0, 0))
                cv.scale(k, k)
                rows = math.ceil(n / self.cols)
                for j in range(n):
                    r, cc = divmod(j, self.cols)
                    x = cc * self.p + self.p / 2
                    y = (rows - 1 - r) * self.p + self.p / 2               # first dots at the bottom
                    cv.drawCircle(x, y, self.p * 0.42, paint(self.rgb, 0.22))
                    cv.drawCircle(x, y, self.p * 0.27, paint(mix(self.rgb, (255, 255, 255), 0.4), 1.0))
            res.imgs[key] = surf.makeImageSnapshot()
        return res.imgs[key]

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        for i, col in enumerate(self.columns):
            if t < col["t0"]:
                continue
            u = min(1.0, (t - col["t0"]) / max(1e-6, col["t1"] - col["t0"]))
            H = self.col_h(col["n"])
            hshow = H * ease_in_out(u)
            img = self.image(res, i)
            x0 = col["x"]
            dst = skia.Rect.MakeLTRB(x0, self.by - H, x0 + self.cols * self.p, self.by)
            c.save()
            c.clipRect(skia.Rect.MakeLTRB(x0 - 10, self.by - hshow, x0 + self.cols * self.p + 10, self.by + 10))
            p = skia.Paint(AntiAlias=True); p.setAlphaf(a)
            c.drawImageRect(img, dst, SAMPLING, p)
            c.restore()
            if 0 < u < 1:
                yf = self.by - hshow
                c.drawRect(skia.Rect.MakeLTRB(x0 - 30, yf - 14, x0 + self.cols * self.p + 30, yf + 14), paint(self.rgb, 0.8 * a, blur=26))
        # the waterline
        x0 = min(c_["x"] for c_ in self.columns) - 120
        x1 = max(c_["x"] + self.cols * self.p for c_ in self.columns) + 120
        c.drawLine(x0, self.by + 40, x1, self.by + 40, paint(MUTE, 0.6 * a, stroke=8))


def icon_path(kind, x, y, s):
    """Neon line icons, centred on (x, y), about s wide."""
    p = skia.Path()
    h = s / 2
    if kind == "store":            # a shop front with a roll shutter
        p.moveTo(x - h, y - h * 0.35); p.lineTo(x - h * 0.8, y - h * 0.8); p.lineTo(x + h * 0.8, y - h * 0.8)
        p.lineTo(x + h, y - h * 0.35); p.close()
        p.addRect(skia.Rect.MakeLTRB(x - h * 0.85, y - h * 0.35, x + h * 0.85, y + h * 0.75))
        for k in range(4):
            yy = y - h * 0.15 + k * h * 0.22
            p.moveTo(x - h * 0.6, yy); p.lineTo(x + h * 0.6, yy)
    elif kind == "bag":            # a paper bag with handles
        p.moveTo(x - h * 0.7, y - h * 0.35); p.lineTo(x + h * 0.7, y - h * 0.35); p.lineTo(x + h * 0.82, y + h * 0.8)
        p.lineTo(x - h * 0.82, y + h * 0.8); p.close()
        p.moveTo(x - h * 0.35, y - h * 0.35); p.cubicTo(x - h * 0.35, y - h * 0.95, x + h * 0.35, y - h * 0.95, x + h * 0.35, y - h * 0.35)
        p.moveTo(x - h * 0.7, y + h * 0.05); p.lineTo(x + h * 0.73, y + h * 0.05)
    elif kind == "scooter":        # side view: wheels, deck, seat, handlebar, the delivery box
        p.addCircle(x - h * 0.62, y + h * 0.5, h * 0.27)
        p.addCircle(x + h * 0.62, y + h * 0.5, h * 0.27)
        p.moveTo(x - h * 0.62, y + h * 0.5); p.lineTo(x - h * 0.3, y + h * 0.05); p.lineTo(x + h * 0.25, y + h * 0.05)
        p.lineTo(x + h * 0.5, y - h * 0.55); p.lineTo(x + h * 0.72, y - h * 0.55)
        p.moveTo(x + h * 0.5, y - h * 0.55); p.lineTo(x + h * 0.62, y + h * 0.5)
        p.moveTo(x - h * 0.4, y - h * 0.12); p.lineTo(x, y - h * 0.12)
        p.addRect(skia.Rect.MakeLTRB(x - h * 0.95, y - h * 0.75, x - h * 0.3, y - h * 0.15))
    elif kind == "basket":         # a hand basket with a few groceries
        p.moveTo(x - h, y - h * 0.15); p.lineTo(x + h, y - h * 0.15); p.lineTo(x + h * 0.78, y + h * 0.75)
        p.lineTo(x - h * 0.78, y + h * 0.75); p.close()
        for k in (-2, -1, 0, 1, 2):
            p.moveTo(x + k * h * 0.34, y - h * 0.15); p.lineTo(x + k * h * 0.28, y + h * 0.75)
        p.moveTo(x - h * 0.9, y + h * 0.3); p.lineTo(x + h * 0.9, y + h * 0.3)
        p.moveTo(x - h * 0.75, y - h * 0.15); p.cubicTo(x - h * 0.75, y - h * 1.25, x + h * 0.75, y - h * 1.25, x + h * 0.75, y - h * 0.15)
        p.addRect(skia.Rect.MakeLTRB(x - h * 0.62, y - h * 0.62, x - h * 0.3, y - h * 0.15))      # milk carton
        p.moveTo(x - h * 0.62, y - h * 0.62); p.lineTo(x - h * 0.46, y - h * 0.78); p.lineTo(x - h * 0.3, y - h * 0.62)
        p.addOval(skia.Rect.MakeLTRB(x - h * 0.18, y - h * 0.5, x + h * 0.42, y - h * 0.15))      # a loaf
        p.moveTo(x + h * 0.5, y - h * 0.15); p.quadTo(x + h * 0.55, y - h * 0.75, x + h * 0.85, y - h * 0.62)   # greens
        p.moveTo(x + h * 0.6, y - h * 0.15); p.quadTo(x + h * 0.75, y - h * 0.5, x + h * 1.0, y - h * 0.42)
    return p


class NeonIcon(It):
    """A neon line icon (store, bag, scooter, basket) that switches on at t_on."""
    z = 65

    def __init__(self, kind, x, y, s, rgb=CYAN, t_on=-5.0, width=None, seed=0, sound="click"):
        super().__init__(t_on, None, None, True)
        self.kind, self.x, self.y, self.s, self.rgb, self.t_on = kind, x, y, s, rgb, t_on
        self.wd = width or s * 0.035
        self.seed, self.sound = seed, sound

    def bounds(self, res):
        r = self.s
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def cues(self):
        return [(self.sound, self.t_on, 0.1, {})] if (self.t_on > 0 and self.sound) else []

    def draw(self, c, res, t):
        a = self.fade(t) * (flick(t, self.t_on, seed=self.seed) if self.t_on > 0 else 1.0)
        if a <= 0.01:
            return
        path = icon_path(self.kind, self.x, self.y, self.s)
        c.drawPath(path, paint(self.rgb, 0.35 * a, stroke=self.wd * 3.2, blur=self.wd * 1.8))
        c.drawPath(path, paint(self.rgb, 0.85 * a, stroke=self.wd * 1.3, blur=self.wd * 0.4))
        c.drawPath(path, paint(mix(self.rgb, (255, 255, 255), 0.5), a, stroke=self.wd * 0.7))


class StoreBar(It):
    """A to-scale bar of store count (both companies the same cyan): grows from the left at t_in."""
    z = 60

    def __init__(self, x0, y0, w, h, t_in):
        super().__init__(t_in, None, None, True)
        self.x0, self.y0, self.w, self.h = x0, y0, w, h

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.y0 - 300, self.x0 + self.w + 300, self.y0 + self.h + 300)

    def cues(self):
        return [("slide", self.t_in, 0.08, {})]

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or t < self.t_in:
            return
        u = ease_out_cubic(min(1.0, (t - self.t_in) / 0.4))
        x1 = self.x0 + self.w * u
        r = rrect(self.x0, self.y0, x1, self.y0 + self.h, self.h * 0.3)
        c.drawRRect(r, paint(CYAN, 0.35 * a, blur=self.h * 0.45))
        c.drawRRect(r, paint(mix(CYAN, (255, 255, 255), 0.25), 0.95 * a))


class PriceTag(It):
    """A swing tag hung on a string from (ax, ay): empty until t_land, then the price lands on it."""
    z = 66

    def __init__(self, ax, ay, x, y, w, h, text, size, t_in, t_land):
        super().__init__(t_in, None, None, True)
        self.ax, self.ay, self.x, self.y, self.w, self.h, self.text, self.size, self.t_land = ax, ay, x, y, w, h, text, size, t_land

    def bounds(self, res):
        return skia.Rect.MakeLTRB(min(self.ax, self.x - self.w) - 300, min(self.ay, self.y - self.h) - 300,
                                  max(self.ax, self.x + self.w) + 300, self.y + self.h + 300)

    def cues(self):
        return [("pop", self.t_land, 0.18, {})]

    def text_box(self, res):
        wv = tw(res, self.text, self.size, "fig")
        return self.x - wv / 2 + 60, self.y + self.size * 0.36 - cap_h(res, "fig", self.size), self.x + wv / 2 + 60, self.y + self.size * 0.36

    def draw(self, c, res, t):
        a = self.fade(t) * (min(1.0, (t - self.t_in) / 0.3) if self.t_in > 0 else 1.0)
        if a <= 0.01:
            return
        ang = 3.0 * math.exp(-3 * max(0.0, t - self.t_in)) * math.sin(8 * max(0.0, t - self.t_in))
        c.save()
        c.translate(self.ax, self.ay); c.rotate(ang); c.translate(-self.ax, -self.ay)
        x0, y0, x1, y1 = self.x - self.w / 2, self.y - self.h / 2, self.x + self.w / 2, self.y + self.h / 2
        c.drawLine(self.ax, self.ay, x0 + 120, self.y, paint(CYAN, 0.8 * a, stroke=10))
        q = skia.Path()
        q.moveTo(x0, self.y); q.lineTo(x0 + 220, y0); q.lineTo(x1, y0); q.lineTo(x1, y1); q.lineTo(x0 + 220, y1); q.close()
        c.drawPath(q, paint(BG, 0.9 * a))
        c.drawPath(q, paint(CYAN, 0.35 * a, stroke=46, blur=24))
        c.drawPath(q, paint(mix(CYAN, (255, 255, 255), 0.4), a, stroke=14))
        c.drawCircle(x0 + 120, self.y, 30, paint(mix(CYAN, (255, 255, 255), 0.4), a, stroke=10))
        tx = self.x + 60
        ty = self.y + self.size * 0.36
        if t < self.t_land:
            for k in (-1, 0, 1):
                c.drawCircle(tx + k * self.size * 0.24, self.y, self.size * 0.05, paint(MUTE, 0.7 * a))
        else:
            u = min(1.0, (t - self.t_land) / 0.25)
            sc = 1.12 - 0.12 * ease_out_cubic(u)
            c.save(); c.translate(tx, self.y); c.scale(sc, sc); c.translate(-tx, -self.y)
            dtext(c, res, self.text, tx, ty, self.size, "fig", paint(INK, 0.5 * a, blur=self.size * 0.1), 0.0, "center")
            dtext(c, res, self.text, tx, ty, self.size, "fig", paint(INK, a), 0.0, "center")
            if u < 1:
                dtext(c, res, self.text, tx, ty, self.size, "fig", paint((255, 255, 255), 0.6 * (1 - u) * a, blur=self.size * 0.08), 0.0, "center")
            c.restore()
        c.restore()


class Grid100(It):
    """₹100 of orders as a 10 x 10 grid of ₹1 cells (cascading in at t_in); at t_fill the first cell fills green
    to `share` of one cell (0.88 % of ₹100 = ₹0.88)."""
    z = 60

    def __init__(self, x0, y0, cell, gap, share, t_in, t_fill):
        super().__init__(t_in, None, None, True)
        self.x0, self.y0, self.cell, self.gap, self.share, self.t_fill = x0, y0, cell, gap, share, t_fill

    def size(self):
        return 10 * self.cell + 9 * self.gap

    def bounds(self, res):
        s = self.size()
        return skia.Rect.MakeLTRB(self.x0 - 400, self.y0 - 400, self.x0 + s + 400, self.y0 + s + 400)

    def cues(self):
        return [("ticks", self.t_in, 0.1, {}), ("shimmer", self.t_fill, 0.14, {})]

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        pc = self.cell + self.gap
        for r in range(10):
            for k in range(10):
                ti = self.t_in + 0.025 * (r + k)
                if t < ti:
                    continue
                u = min(1.0, (t - ti) / 0.2)
                x, y = self.x0 + k * pc, self.y0 + r * pc
                c.drawRRect(rrect(x, y, x + self.cell, y + self.cell, 22), paint((24, 34, 52), 0.85 * a * u))
                c.drawRRect(rrect(x, y, x + self.cell, y + self.cell, 22), paint(MUTE, 0.55 * a * u, stroke=7))
        if t >= self.t_fill:
            u = ease_in_out(min(1.0, (t - self.t_fill) / 0.45))
            x, y = self.x0, self.y0 + 9 * pc                               # the first cell: bottom-left
            hh = self.cell * self.share * u
            c.drawRect(skia.Rect.MakeLTRB(x - 30, y + self.cell - hh - 30, x + self.cell + 30, y + self.cell + 30), paint(GREEN, 0.35 * a, blur=40))
            c.save(); c.clipRRect(rrect(x, y, x + self.cell, y + self.cell, 22), skia.ClipOp.kIntersect, True)
            c.drawRect(skia.Rect.MakeLTRB(x, y + self.cell - hh, x + self.cell, y + self.cell), paint(GREEN, 0.95 * a))
            c.restore()
            c.drawRRect(rrect(x, y, x + self.cell, y + self.cell, 22), paint(GREEN, a, stroke=10))


class BetHub(It):
    """THE BET: one dark store and the homes it serves, as wedges of the store's light. n(t) homes are served (3, 6,
    12, 24, each step a superset of the last); each gets a wedge whose width is the store's fixed cost shared by n
    (a wide slice with 3, a sliver with 24) and a rider looping out along it. An illustration: no figures."""
    z = 30

    def __init__(self, store, R, steps, dur_film, r0=340.0):
        super().__init__(-5.0, None, None, True)
        self.sx, self.sy = store
        self.R, self.r0, self.steps, self.dur = R, r0, steps, dur_film
        self.ang = [-90.0 + k * 15.0 for k in range(24)]
        self.rad = [R * (0.8 + 0.2 * ((k * 7) % 5) / 4) for k in range(24)]

    def bounds(self, res):
        r = self.R + 600
        return skia.Rect.MakeLTRB(self.sx - r, self.sy - r, self.sx + r, self.sy + r)

    def cues(self):
        return [("pop", t_, 0.08, {}) for (t_, n) in self.steps[1:]]

    def home(self, k):
        a = math.radians(self.ang[k])
        return self.sx + self.rad[k] * math.cos(a), self.sy + self.rad[k] * math.sin(a)

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or t < self.steps[0][0]:
            return
        n, prev, t_last = self.steps[0][1], 0, self.steps[0][0]
        for (t_, k) in self.steps:
            if t >= t_:
                prev, n, t_last = (n if t_ > self.steps[0][0] else 0), k, t_
        u = ease_in_out(min(1.0, (t - t_last) / 0.4))
        n_eff = (prev + (n - prev) * u) if prev else n
        wdeg = 360.0 / max(3.0, n_eff) * 0.74
        for k in range(24):
            if k % (24 // n):
                continue
            new = prev and (k % (24 // prev) != 0)
            kk = u if new else (min(1.0, (t - self.steps[0][0]) / 0.4) if not prev else 1.0)
            if kk <= 0.01:
                continue
            ang, r1 = self.ang[k], self.rad[k] * (0.6 + 0.4 * kk)
            rect1 = skia.Rect.MakeLTRB(self.sx - r1, self.sy - r1, self.sx + r1, self.sy + r1)
            rect0 = skia.Rect.MakeLTRB(self.sx - self.r0, self.sy - self.r0, self.sx + self.r0, self.sy + self.r0)
            p = skia.Path()
            p.arcTo(rect0, ang - wdeg / 2, wdeg, True)
            p.arcTo(rect1, ang + wdeg / 2, -wdeg, False)
            p.close()
            g = rad(self.sx, self.sy, r1, [(*CYAN, int(150 * a * kk)), (*CYAN, int(70 * a * kk)), (*CYAN, int(25 * a * kk))], [0.0, 0.5, 1.0])
            c.drawPath(p, g)
            c.drawPath(p, paint(CYAN, 0.8 * a * kk, stroke=max(8.0, 1.6 / max(1e-6, res.screen_scale))))
            hx, hy = self.home(k)
            hx, hy = self.sx + (hx - self.sx) * r1 / self.rad[k], self.sy + (hy - self.sy) * r1 / self.rad[k]
            c.drawCircle(hx, hy, 230, paint((255, 200, 130), 0.18 * a * kk))
            c.drawRect(skia.Rect.MakeLTRB(hx - 95, hy - 70, hx + 95, hy + 70), paint((255, 214, 160), 0.9 * a * kk))
            # a rider running out along the wedge, a whole number of runs over the film
            cyc = (t / self.dur * round(self.dur / 1.6) + k * 0.37) % 1.0
            rr = self.r0 + (r1 - self.r0) * cyc
            ra = math.radians(ang)
            for j in range(6):
                q = max(self.r0, rr - j * 70)
                c.drawCircle(self.sx + q * math.cos(ra), self.sy + q * math.sin(ra), 22 * (1 - j / 7), paint(WARM, a * kk * (1 - j / 6)))
            c.drawCircle(self.sx + rr * math.cos(ra), self.sy + rr * math.sin(ra), 60, paint(WARM, 0.25 * a * kk))


# ------------------------------------------------------------------ frame furniture
class Band(Item):
    """Frame furniture. Bottom (top=False): from y down, the night city in deep shadow (world-anchored roofs, very
    dark), so the captions and the fixed lines sit on the same world and nothing of the story shows through.
    Top (top=True): a dark fade from the top edge to y (the player's icons)."""
    z = 95

    def __init__(self, y, top, soft=0.022, tint=26):
        super().__init__(-5.0, None, None, False)
        self.y, self.top, self.soft, self.tint = y, top, soft, tint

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
        tile_rect(c, tex(res, "city", 2048), res.view, BOARD.CITY_W, 0, 0, tinted((self.tint, self.tint, self.tint * 1.15)))
        c.restore()
        if not self.top:
            c.drawRect(r, lin(0, y0, 0, H, [(0, 0, 0, 40), (0, 0, 0, 0), (0, 0, 0, 150)], [0.0, 0.3, 1.0]))
        mk = lin(0, y0, 0, y1, [(0, 0, 0, 0), (0, 0, 0, 255)])
        mk.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(skia.Rect.MakeLTRB(0, min(y0, y1), W, max(y0, y1)), mk)
        c.restore()
        c.restore()


class Disclaimer(Item):
    """The fixed lines just under the scene, all film long."""
    z = 97

    def __init__(self, lines, frac_y=0.678, size_frac=0.0135, gap=0.022):
        super().__init__(-5.0, None, None, False)
        self.lines, self.fy, self.fs, self.gap = lines, frac_y, size_frac, gap

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, H = size.width(), size.height()
        c.save(); c.resetMatrix()
        fs = min([H * self.fs] + [fit(res, s, 0.78 * W, "note", 0.03) for s in self.lines])
        for i, s in enumerate(self.lines):
            x, y = 0.465 * W, H * (self.fy + i * self.gap)
            dtext(c, res, s, x, y, fs, "note", paint((0, 0, 0), 0.85, blur=fs * 0.25), 0.03, "center")
            dtext(c, res, s, x, y, fs, "note", paint((200, 210, 228), 0.92), 0.03, "center")
        c.restore()


# ------------------------------------------------------------------ build
def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    BOARD.make()
    global GRID
    GRID = json.loads((HERE / "assets" / "prep" / "city_grid.json").read_text())
    look = dict(board="city.png", bg=BG, grade=(0.99, 1.0, 1.04), grain=0.018, glow=0.30, vignette=0.55, curve=0.18, dim=DIM)
    film = Film(dur, fps=30, look=look)
    kit.use_look("night")
    film.fade_in, film.fade_out = 0.0, 0.0                       # the last frame IS the first frame
    film.room_tone = [[0, dur]]
    add = film.add
    res = doc.res()
    film._frames = []
    film._labels = []

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.28, zmax=1.6, radius=None):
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

    def neon(*a, **kw):
        kw.setdefault("dur_film", dur)
        it = add(Neon(*a, **kw))
        film._labels.append(it)
        return it

    def away(items, t0, t1=None):
        for it in items:
            it.away = (t0, t1)

    city = City(dur, boost=(W(13, "Until") - 0.1, math.ceil((dur - 0.6) * 30) / 30 - 1.1))
    film.items[film.items.index(film.board)] = city
    film.board = city

    # ============================================================ A (the bay): frame 0 and the loop
    AX0, AX1 = -3200.0, 200.0
    a_items = []
    a_items.append(lab(F.IM_NAME_TXT + " · " + F.QUARTER_TXT, AX0 + 40, -20790, 190, "note", MUTE, track=0.06, max_w=3050))
    q1 = lab(F.HOOK1_TXT, AX0 + 30, -20190, 520, "head", INK, track=0.0, max_w=3340)
    q2 = lab(F.HOOK2_TXT, AX0 + 30, -19690, 520, "head", CYAN, track=0.0, max_w=3340, glow=0.5)
    a_items += [q1, q2]
    ring_x, ring_y, ring_r = -2330.0, -17880.0, 800.0
    ringA = add(BasketRing(ring_x, ring_y, ring_r, F.LOSS_SHARE, width=125, dur_film=dur))
    a_items.append(ringA)
    a_items.append(lab(F.AOV_TXT, ring_x, ring_y + 120, 400, "fig", INK, align="center", track=0.0))
    a_items.append(lab("AVG ORDER", ring_x, ring_y + 370, 150, "noteb", MUTE, align="center", track=0.08))
    a_items.append(lab(F.LOSS_ORDER_TXT, -1290, -17900, 660, "fig", RED, track=0.0, glow=0.6))
    a_items.append(lab("LOST PER ORDER", -1270, -17560, 210, "head", INK, track=0.02, max_w=1440))
    a_items.append(lab("OUR CALC", -1270, -17330, 170, "noteb", MUTE, track=0.08))
    boxA = (AX0, -21000.0, AX1, -16900.0)

    # ============================================================ B (the city): the dark store, its ring, a rider
    BX0, BX1 = 2900.0, 6300.0
    t3_dark, t3_small = W(3, "dark"), W(3, "small")
    t3_min, t3_door = W(3, "minutes"), W(3, "door")
    sB = (4150.0, -18450.0)
    storeB = add(Store(*sB, t_on=t3_dark - 0.05, seed=1))
    nB1 = neon("DARK STORE", BX0 + 40, -20520, 420, CYAN, t_on=t3_dark - 0.02, seed=2)
    lB2 = lab("SMALL WAREHOUSE", BX0 + 50, -20190, 210, "noteb", MUTE, t_in=t3_small - 0.05, track=0.08)
    ringB = add(Ring(*sB, 1300.0, t3_min - 0.1, dur, label=F.TEN_MIN_TXT, label_ang=-36.0, label_size=250))
    homeB = (5150.0, -17650.0)
    hB = add(Home(*homeB, t_on=t3_door - 0.15))
    trB = add(Trail(route(sB, homeB), t3_door - 0.75, run=0.75, mode="once", sound="whoosh"))
    boxB = (BX0, -20900.0, BX1, -16950.0)

    # ============================================================ C (the bay): the store tally
    CX0, CX1 = -3200.0, 200.0
    t4_bl, t4_two = L(4), W(4, "two")
    t4_im, t4_twelve = W(4, "Instamart"), W(4, "twelve")
    tally_by = -10150.0
    colB_x, colI_x = CX0 + 250, CX0 + 2100
    tally = add(DotTally(tally_by, [dict(x=colB_x, n=F.BL_STORES, t0=t4_bl - 0.05, t1=t4_two - 0.05),
                                    dict(x=colI_x, n=F.IM_STORES, t0=t4_im - 0.15, t1=t4_twelve - 0.05)], pitch=30.0, cols=F.TALLY_COLS))
    cB = colB_x + F.TALLY_COLS * 30 / 2
    cI = colI_x + F.TALLY_COLS * 30 / 2
    topB, topI = tally.col_top(0), tally.col_top(1)
    c_items = [tally]
    c_items.append(lab(F.BL_NAME_TXT, cB, topB - 650, 270, "head", INK, t_in=t4_bl - 0.25, align="center"))
    c_items.append(lab(F.BL_STORES_TXT, cB, topB - 110, 560, "fig", INK, t_in=t4_bl - 0.25, align="center", t_land=t4_two, glow=0.4))
    c_items.append(lab(F.IM_SHORT_TXT, cI, topI - 870, 270, "head", INK, t_in=t4_im - 0.2, align="center"))
    c_items.append(lab(F.IM_CITIES_TXT, cI, topI - 640, 170, "noteb", MUTE, t_in=t4_twelve + 0.25, align="center", track=0.06))
    c_items.append(lab(F.IM_STORES_TXT, cI, topI - 110, 560, "fig", INK, t_in=t4_im - 0.2, align="center", t_land=t4_twelve, glow=0.4))
    c_items.append(lab("DARK STORES · " + F.STORES_ASOF_TXT, CX0 + 40, tally_by + 330, 190, "noteb", MUTE, t_in=L(4) - 0.45, track=0.06))
    c_items.append(lab(F.DOT_TXT, CX0 + 40, tally_by + 570, 190, "noteb", CYAN, t_in=L(4) - 0.45, track=0.06))
    boxC = (CX0, topB - 900, CX1, tally_by + 640)

    # ============================================================ D (the city): the rider reaches a home: the basket
    DX0, DX1 = 2900.0, 6300.0
    t5_avg, t5_five = W(5, "average"), W(5, "five")
    homeD = (4450.0, -10650.0)
    hD = add(Home(*homeD, t_on=L(5) + 0.25))
    trD = add(Trail(route(sB, homeD), L(5) - 1.6, run=1.85, mode="once", tail=1600, sound=None))
    d_lab1 = lab("AVERAGE ORDER", DX0 + 40, -13980, 300, "head", INK, t_in=t5_avg - 0.1)
    d_lab2 = lab(F.IM_SHORT_TXT + " · " + F.QUARTER_TXT, DX0 + 50, -13680, 190, "noteb", MUTE, t_in=t5_avg + 0.1, track=0.06)
    basket = add(NeonIcon("basket", 4100.0, -11850.0, 1700.0, CYAN, t_on=L(5) - 0.05, seed=3))
    tag = add(PriceTag(4100.0 + 640, -11850.0 - 1060, 5350.0, -12250.0, 1150.0, 560.0, F.AOV_TXT, 470.0, L(5) + 0.05, t5_five))
    poolD = add(Pool(DX0, -14300, DX1, -13550, t_in=t5_avg - 0.2))
    d_items = [d_lab1, d_lab2, basket, tag, poolD]
    boxD = (DX0, -14250.0, DX1, -10250.0)

    # ============================================================ E (the city, pulled back): many stores, many trips
    t6_many, t6_trips, t6_hund = W(6, "many"), W(6, "trips"), W(6, "hundred")
    rng = np.random.default_rng(66)
    e_stores = [(3150.0, -12550.0), (7150.0, -12750.0), (7550.0, -10050.0), (3350.0, -9300.0), (5650.0, -11250.0)]
    e_items = []
    trails_E = []
    for i, (sx, sy) in enumerate(e_stores):
        ton = t6_many - 0.25 + 0.1 * i
        add(Store(sx, sy, t_on=ton, seed=i + 4))
        add(Ring(sx, sy, 1050.0, ton + 0.05, dur, width=18.0, sweep=0.45, alpha=0.8, sound=None))
        for j in range(5):
            ang = rng.uniform(0, 2 * math.pi)
            rr = rng.uniform(500, 1050)
            hx, hy = sx + rr * math.cos(ang), sy + rr * math.sin(ang)
            tr = add(Trail(route((sx, sy), (hx, hy)), t6_trips - 0.3 + 0.05 * (i + j), mode="loop",
                           laps=int(round(dur / rng.uniform(2.2, 3.2))), phase=float(rng.uniform(0, 1)), dur_film=dur,
                           tail=900, width=30.0))
            tr.t_start = t6_trips - 0.3 + 0.05 * (i + j)
            trails_E.append(tr)
    # B's store also starts sending riders
    for j in range(4):
        ang = 0.9 + j * 1.6
        hx, hy = sB[0] + 900 * math.cos(ang), sB[1] + 900 * math.sin(ang)
        tr = add(Trail(route(sB, (hx, hy)), t6_trips, mode="loop", laps=int(round(dur / 2.7)), phase=0.3 * j, dur_film=dur,
                       tail=900, width=30.0))
        tr.t_start = t6_trips
        trails_E.append(tr)
    EX0, EX1 = 2350.0, 8750.0
    poolE = add(Pool(EX0, -15950, EX1, -13550, t_in=L(6) - 0.2, strength=0.8))
    nE = neon("SMALL BASKETS · MANY TRIPS", EX0 + 60, -15350, 440, CYAN, t_on=L(6) + 0.05, seed=5, track=0.02)
    lE1 = lab(F.ORDERS_TXT, EX0 + 60, -14330, 900, "fig", INK, t_in=L(6) + 0.05, t_land=t6_hund, glow=0.45)
    lE2 = lab("ORDERS · " + F.IM_SHORT_TXT + " · " + F.QUARTER_TXT, EX0 + 70, -13850, 270, "noteb", MUTE, t_in=t6_hund + 0.2, track=0.05)
    e_items += [poolE, nE, lE1, lE2]
    boxE = (EX0, -16000.0, EX1, -8650.0)

    # ============================================================ F (the city): rent, packing, a rider
    FX0, FX1 = 2900.0, 6300.0
    t7_rent, t7_pack, t7_rider = W(7, "rent"), W(7, "packing"), W(7, "rider")
    poolF = add(Pool(FX0, -7650, FX1, -3250, t_in=L(7) - 0.4, strength=0.62))
    lF = lab("EVERY ORDER PAYS FOR", FX0 + 40, -7300, 300, "head", INK, t_in=L(7) - 0.05, max_w=3300)
    ix = FX0 + 620
    icons = [("store", -6150.0, t7_rent, "RENT"), ("bag", -4950.0, t7_pack, "PACKING"), ("scooter", -3750.0, t7_rider, "RIDER")]
    f_items = [poolF, lF]
    for k, (kind, iy, tt, word) in enumerate(icons):
        f_items.append(add(NeonIcon(kind, ix, iy, 820.0, CYAN, t_on=tt - 0.06, seed=6 + k, sound=None)))
        f_items.append(neon(word, ix + 700, iy + 170, 440, INK if k else INK, t_on=tt - 0.04, seed=7 + k))
    routeF = add(Trail([(ix, -6150.0 + 420), (ix, -4950.0 - 420)], t7_rent + 0.1, run=0.45, tail=900, width=22.0))
    routeF2 = add(Trail([(ix, -4950.0 + 420), (ix, -3750.0 - 420)], t7_pack + 0.1, run=0.45, tail=900, width=22.0))
    f_items += [routeF, routeF2]
    boxF = (FX0, -7700.0, FX1, -3200.0)

    # ============================================================ G / H (the bay): the catch, the crore, our calc
    GX0, GX1 = -3200.0, 200.0
    t8_catch, t8_adj, t8_eight = W(8, "catch"), W(8, "adjusted"), W(8, "eight")
    nG = neon("THE CATCH", GX0 + 40, -7350, 470, RED, t_on=max(t8_catch - 0.05, L(8) + 0.45), seed=8)
    s895 = 1000.0
    w895 = tw(res, F.LOSS_CR_TXT, s895, "fig")
    lG1 = lab(F.LOSS_CR_TXT, GX0 + 30, -6100, s895, "fig", RED, t_in=L(8) - 0.1, t_land=t8_eight, glow=0.6, sound="impact")
    lG2 = lab("CRORE", GX0 + 30 + w895 + 90, -6100, 380, "head", RED, t_in=t8_eight, rise=False)
    lG3 = lab(F.IM_SHORT_TXT + " · ADJUSTED LOSS", GX0 + 40, -5600, 250, "head", INK, t_in=t8_adj - 0.1, max_w=3300)
    lG4 = lab(F.QUARTER_TXT, GX0 + 50, -5300, 190, "noteb", MUTE, t_in=t8_eight + 0.3, track=0.06)
    lG5 = lab(F.LOSS_PCT_TXT, GX0 + 50, -5050, 190, "noteb", MUTE, t_in=t8_eight + 0.3, track=0.06)
    g_items = [nG, lG1, lG2, lG3, lG4, lG5]
    boxG = (GX0, -7850.0, GX1, -4900.0)
    t9_ten, t9_about, t9_sixty = W(9, "ten"), W(9, "about"), W(9, "sixty")
    lH1 = lab(F.CRORE_TXT, GX0 + 40, -3830, 330, "head", INK, t_in=L(9) - 0.05, t_land=t9_ten, glow=0.3)
    lH2 = lab(F.LOSS_BN_TXT, GX0 + 50, -3500, 210, "noteb", MUTE, t_in=t9_ten + 0.2, track=0.05)
    lH3 = lab(F.CALC_TXT, GX0 + 50, -2900, 220, "noteb", INK, t_in=L(9) + 0.3, track=0.04)
    lH4 = lab(F.LOSS_ORDER_TXT, GX0 + 30, -2030, 820, "fig", RED, t_in=L(9) + 0.3, t_land=t9_sixty, glow=0.6)
    lH5 = lab("PER ORDER · OUR CALC", GX0 + 40, -1640, 250, "head", INK, t_in=t9_sixty + 0.15, max_w=2500)
    lH6 = lab(F.LOSS_SHARE_TXT, GX0 + 50, -1330, 190, "noteb", MUTE, t_in=t9_sixty + 0.45, track=0.05)
    ringH = add(BasketRing(-560.0, -2350.0, 430.0, F.LOSS_SHARE, width=80, t_in=L(9) + 0.3, t_arc=t9_sixty, dur_film=dur))
    h_items = [lH1, lH2, lH3, lH4, lH5, lH6, ringH]
    boxH = (GX0, -4200.0, GX1, -1150.0)

    # ============================================================ I / J (the lake): Blinkit's thin profit
    IX0, IX1 = 9200.0, 12600.0
    t10_twice, t10_adj, t10_profit = W(10, "twice"), W(10, "adjusted"), W(10, "profit")
    lI1 = lab(F.BL_NAME_TXT, IX0 + 30, -7350, 440, "head", INK, t_in=L(10) + 0.3)
    lI2 = lab("DARK STORES · " + F.STORES_ASOF_TXT, IX0 + 40, -7000, 210, "noteb", MUTE, t_in=L(10) + 0.4, track=0.06)
    t10_with = W(10, "with")
    bx0, bfull = IX0 + 60, 3150.0
    barB = add(StoreBar(bx0, -6480, bfull, 170, t10_with - 0.05))
    barI = add(StoreBar(bx0, -5880, bfull / F.STORES_RATIO, 170, t10_with + 0.1))
    lB1 = lab(F.BL_NAME_TXT + " · " + F.BL_STORES_TXT, bx0, -6560, 210, "noteb", INK, t_in=t10_with - 0.05, track=0.05)
    lB2 = lab(F.IM_SHORT_TXT + " · " + F.IM_STORES_TXT, bx0, -5960, 210, "noteb", INK, t_in=t10_with + 0.1, track=0.05)
    lB3 = lab(F.TWICE_TXT, bx0 + bfull / F.STORES_RATIO + 200, -5650, 400, "head", CYAN, t_in=t10_twice - 0.05, glow=0.5, sound="pop")
    lI3 = lab("ADJUSTED PROFIT", IX0 + 40, -5200, 270, "head", INK, t_in=t10_adj - 0.05)
    s184 = 1000.0
    w184 = tw(res, F.BL_PROFIT_TXT, s184, "fig")
    lI4 = lab(F.BL_PROFIT_TXT, IX0 + 30, -4080, s184, "fig", GREEN, t_in=t10_adj - 0.05, t_land=t10_profit, glow=0.6)
    lI5 = lab("CRORE", IX0 + 30 + w184 + 90, -4080, 380, "head", GREEN, t_in=t10_profit, rise=False)
    lI6 = lab(F.BL_NOV_TXT, IX0 + 40, -3610, 210, "noteb", MUTE, t_in=t10_profit + 0.2, track=0.05, max_w=3100)
    lI7 = lab(F.QUARTER_TXT + " · ETERNAL RESULTS", IX0 + 40, -3350, 210, "noteb", MUTE, t_in=t10_profit + 0.2, track=0.05, max_w=3100)
    i_items = [lI1, lI2, barB, barI, lB1, lB2, lB3]
    boxI = (IX0, -7800.0, IX1, -3150.0)
    t11_one, t11_hund = W(11, "one"), W(11, "hundred")
    gx0, gy0, gcell, ggap = IX0 + 60, -2980.0, 150.0, 16.0
    grid = add(Grid100(gx0, gy0, gcell, ggap, F.BL_MARGIN * 100, L(11) - 0.3, t11_one - 0.05))
    gsz = grid.size()
    rx = gx0 + gsz + 160
    lJ1 = lab(F.HUNDRED_TXT, rx, gy0 + 230, 250, "head", INK, t_in=t11_hund - 0.05)
    lJ2 = lab(F.BL_MARGIN_TXT, rx - 10, gy0 + gsz - 300, 640, "fig", GREEN, t_in=L(11) - 0.3, t_land=t11_one, glow=0.6)
    lJ3 = lab("OF ORDER VALUE", rx, gy0 + gsz - 40, 180, "noteb", MUTE, t_in=t11_one + 0.15, track=0.05)
    lJ4 = lab(F.UNDER1_TXT, gx0, gy0 + gsz + 420, 250, "head", INK, t_in=t11_hund + 0.05, max_w=3300)
    j_items = [lI3, lI4, lI5, lI6, lI7, grid, lJ1, lJ2, lJ3, lJ4]
    boxJ = (IX0, -5550.0, IX1, gy0 + gsz + 520)

    # ============================================================ K (the city): the bet
    KX0, KX1 = 9200.0, 12600.0
    t12_bet, t12_more, t12_orders, t12_cheaper = W(12, "bet"), W(12, "more"), W(12, "orders"), W(12, "cheaper")
    sK = (10850.0, -11750.0)
    storeK = add(Store(*sK, t_on=L(12) - 0.3, seed=9))
    hub = add(BetHub(sK, 1250.0, [(L(12) - 0.1, 3), (t12_more - 0.05, 6), (t12_orders - 0.05, 12), (t12_cheaper - 0.3, 24)], dur))
    poolK = add(Pool(KX0, -14600, KX1, -13350, t_in=L(12) - 0.3, strength=0.85))
    poolK2 = add(Pool(KX0, -10450, KX1, -9700, t_in=L(12) + 0.1, strength=0.85))
    nK = neon("THE BET", KX0 + 40, -13950, 470, CYAN, t_on=max(t12_bet - 0.05, L(12) + 0.45), seed=10)
    lK1 = lab("SAME STORE · MORE ORDERS", KX0 + 50, -13580, 250, "head", INK, t_in=t12_more - 0.05, max_w=3300)
    lK2 = lab("= CHEAPER PER ORDER", KX0 + 40, -10050, 330, "head", CYAN, t_in=t12_cheaper - 0.05, glow=0.4, max_w=3300)
    lK3 = lab("ILLUSTRATION · SLICE = STORE COST PER ORDER", KX0 + 50, -9780, 180, "noteb", MUTE, t_in=L(12) + 0.3, track=0.04, max_w=3300)
    nK2 = neon("NOT CERTAIN", KX0 + 40, -14700, 400, RED, t_on=L(13) - 0.02, seed=11, dim=(2, 7))
    poolK3 = add(Pool(KX0, -15200, KX1, -14450, t_in=L(13) - 0.2, strength=0.85))
    k_items = [hub, poolK, poolK2, nK, lK1, lK2, lK3, nK2, poolK3]
    boxK = (KX0, -14250.0, KX1, -9700.0)
    boxK13 = (KX0, -15100.0, KX1, -9650.0)

    # ============================================================ the finale: every store lights, the whole city
    t13_until, t13_someone = W(13, "Until"), W(13, "someone")
    fin = [(7300.0, -19700.0), (3300.0, -5600.0), (7100.0, -6200.0), (7600.0, -1700.0), (3700.0, -1900.0),
           (14700.0, -12300.0), (14600.0, -6300.0), (11600.0, -17900.0), (8800.0, -16200.0), (14300.0, -1200.0),
           (6200.0, -15300.0), (14800.0, -19600.0), (10200.0, 2400.0), (6000.0, 2000.0)]
    rngF = np.random.default_rng(77)
    for i, (sx, sy) in enumerate(fin):
        ton = t13_until + 0.06 * i
        add(Store(sx, sy, t_on=ton, seed=20 + i, halo=1.3))
        add(Ring(sx, sy, 1050.0, ton + 0.05, dur, width=26.0, sweep=0.4, alpha=0.9, sound=None))
        for j in range(3):
            ang = rngF.uniform(0, 2 * math.pi)
            rr = rngF.uniform(450, 950)
            tr = add(Trail(route((sx, sy), (sx + rr * math.cos(ang), sy + rr * math.sin(ang))), ton, mode="loop",
                           laps=int(round(dur / rngF.uniform(2.0, 3.0))), phase=float(rngF.uniform(0, 1)), dur_film=dur,
                           tail=800, width=30.0))
            tr.t_start = ton
    add(Ring(*sK, 1050.0, t13_until, dur, width=26.0, sweep=0.4, alpha=0.9, sound=None))
    film.cue("riser", t13_until - 0.1, 0.12, dur=1.4)

    # ============================================================ clusters dim when the camera leaves
    away([nB1, lB2], L(4) - 0.12)
    away(c_items, L(5) - 0.12)
    away(d_items, L(6) - 0.12)
    away(e_items, L(7) - 0.12)
    away(f_items, L(8) + 0.08)
    away(g_items, L(9) - 0.12)
    away(h_items, L(10) - 0.12)
    away(i_items, L(11) - 0.15)
    away(j_items, L(12) + 0.08)
    away([lK3], L(13) - 0.05)
    away([nK, lK1, poolK, lK2, poolK2], t13_until - 0.05)
    away([nK2, poolK3, hub], t13_until + 0.3)
    hold0 = math.ceil((dur - 0.6) * 30) / 30
    away(a_items, L(3) - 0.12, hold0 - 0.9)           # A comes back for the loop (whole before the hold)

    # ============================================================ camera
    z0 = frame(0.0, *boxA, rot=-0.15, strength=0.22)
    frame(E(1) - 0.05, *boxA, rot=-0.1, k=1.02, strength=0.24)
    frame(L(2) + 0.3, *boxA, rot=-0.05, k=1.03, strength=0.3, light=(-1500, -17800))
    frame(L(3) - 0.1, *boxA, rot=0.0, k=1.04, strength=0.3, light=(-1500, -17800))
    frame(L(3) + 0.4, *boxB, rot=0.15, strength=0.28)
    frame(t3_door + 0.1, *boxB, rot=0.1, k=1.012, strength=0.28)
    frame(L(4) - 0.1, *boxB, rot=0.06, k=1.02, strength=0.28)
    lightC = ((CX0 + CX1) / 2, topB - 200)
    frame(L(4) + 0.4, *boxC, rot=-0.12, strength=0.14, light=lightC)
    frame(t4_twelve + 0.1, *boxC, rot=-0.08, k=1.01, strength=0.14, light=lightC)
    frame(L(5) - 0.1, *boxC, rot=-0.05, k=1.02, strength=0.14, light=lightC)
    frame(L(5) + 0.4, *boxD, rot=0.12, strength=0.28)
    frame(t5_five + 0.1, *boxD, rot=0.08, k=1.012, strength=0.28)
    frame(L(6) - 0.1, *boxD, rot=0.05, k=1.02, strength=0.28)
    frame(L(6) + 0.45, *boxE, rot=-0.1, strength=0.2)
    frame(t6_hund + 0.1, *boxE, rot=-0.06, k=1.01, strength=0.2)
    frame(L(7) - 0.1, *boxE, rot=-0.03, k=1.02, strength=0.2)
    frame(L(7) + 0.4, *boxF, rot=0.1, strength=0.28)
    frame(t7_rider + 0.1, *boxF, rot=0.06, k=1.012, strength=0.28)
    frame(L(8) + 0.1, *boxF, rot=0.04, k=1.02, strength=0.28)
    frame(L(8) + 0.6, *boxG, rot=-0.12, strength=0.28)
    frame(t8_eight + 0.1, *boxG, rot=-0.08, k=1.012, strength=0.28)
    frame(L(9) - 0.1, *boxG, rot=-0.05, k=1.02, strength=0.28)
    frame(L(9) + 0.35, *boxH, rot=0.1, strength=0.28)
    frame(t9_sixty + 0.1, *boxH, rot=0.06, k=1.012, strength=0.28)
    frame(L(10) - 0.1, *boxH, rot=0.04, k=1.02, strength=0.28)
    frame(L(10) + 0.5, *boxI, rot=-0.1, strength=0.28)
    frame(t10_profit + 0.1, *boxI, rot=-0.06, k=1.012, strength=0.28)
    frame(L(11) - 0.1, *boxI, rot=-0.04, k=1.02, strength=0.28)
    frame(L(11) + 0.35, *boxJ, rot=0.1, strength=0.28)
    frame(max(t11_one + 0.1, L(11) + 0.55), *boxJ, rot=0.06, k=1.012, strength=0.28)
    frame(L(12) + 0.1, *boxJ, rot=0.04, k=1.02, strength=0.28)
    frame(L(12) + 0.6, *boxK, rot=-0.1, strength=0.26)
    frame(t12_cheaper + 0.1, *boxK, rot=-0.06, k=1.012, strength=0.26)
    frame(E(12) + 0.05, *boxK, rot=-0.04, k=1.02, strength=0.26)
    frame(L(13) + 0.25, *boxK13, rot=0.06, strength=0.26)
    boxAll = (-3400.0, -21400.0, 15500.0, 2900.0)
    t_wide = t13_someone + 0.25
    frame(t_wide, *boxAll, rot=0.0, strength=0.08, radius=1.2 * FH / 0.17)
    t_A = hold0 - 0.06
    frame(t_A, *boxA, rot=-0.15, strength=0.22)

    def wob(t):
        hx = 7 * math.sin(t * 0.83 + 1.3) + 4 * math.sin(t * 1.71 + 0.2) + 2.5 * math.sin(t * 3.3)
        hy = 6 * math.sin(t * 0.67 + 2.1) + 3.5 * math.sin(t * 1.93 + 1.1) + 2 * math.sin(t * 2.9 + 0.5)
        hr = 0.12 * math.sin(t * 0.51 + 0.4) + 0.05 * math.sin(t * 1.37)
        return hx, hy, hr
    k0 = [k for k in film.cam_keys if k[0] == 0.0][0]
    w0 = wob(0.0)
    n0 = int(math.ceil((dur - 0.6) * 30))
    hold = [n / 30 for n in range(n0, int(math.floor(dur * 30)) + 1)] + [dur]
    assert t_A < hold[0] - 0.05 and t_wide + 0.6 < t_A, ("no room for the loop", t_wide, t_A, hold[0])
    for th_ in hold:
        w1 = wob(th_)
        film.cam_keys.append((th_, k0[1] + (w0[0] - w1[0]) / k0[3], k0[2] + (w0[1] - w1[1]) / k0[3], k0[3], k0[4] + w0[2] - w1[2]))
    f0 = [f for f in film.focus_keys if f[0] == 0.0][0]
    film.focus(dur - 0.6, *f0[1:])
    film.focus(dur, *f0[1:])
    film._cam = None
    for th_ in hold:
        c0_, c1_ = film.camera(0.0), film.camera(th_)
        assert max(abs(a - b) for a, b in zip(c0_, c1_)) < 1e-3, (th_, c0_, c1_)

    add(Band(0.655, False))
    add(Band(0.061, True, soft=0.014))
    add(Disclaimer([F.DISCLAIMER1_TXT, F.DISCLAIMER2_TXT]))

    film.cue("shimmer", t3_min, 0.1)
    film.cue("boom", t8_eight + 0.02, 0.14)
    auto = [c for c in film.all_cues() if c["type"] == "whoosh"]
    film.auto_whoosh = False
    starts = [L(i) for i in sorted(doc.seg)]
    for c in auto:
        t_w, g_w = max(0.0, c["t"] - 0.08), round(min(0.4, 0.55 * c["gain"]), 2)
        # keep the whoosh (0.55 s, 1.8-6 kHz) off the first word of a line: it masked the B of "Blinkit"
        for s in starts:
            if t_w + 0.15 <= s <= t_w + 0.55:          # the move leads the line: let the whoosh lead a little more
                t_w, g_w = max(0.0, s - 0.5), min(g_w, 0.3)
            elif t_w - 0.4 <= s < t_w + 0.15:          # the move starts with the line: keep it, quieter
                g_w = min(g_w, 0.18)
        film.cue("whoosh", t_w, g_w)
    film._z0 = z0
    film._hits = dict(t0=0.0, l1=E(1) - 0.3, l2=E(2) - 0.1, l3=t3_door + 0.5, l4a=t4_two + 0.3, l4b=t4_twelve + 0.5,
                      l5=t5_five + 0.5, l6=t6_hund + 0.6, l7=t7_rider + 0.5, l8=t8_eight + 0.5, l9=t9_sixty + 0.6,
                      l10=t10_profit + 0.5, l11=t11_one + 0.6, l12=t12_cheaper + 0.5, l13=L(13) + 0.6,
                      wide=t_wide + 0.1, end=dur - 0.2)
    film._timing_report = T.report()
    film._boxes = dict(A=boxA, B=boxB, C=boxC, D=boxD, E=boxE, F=boxF, G=boxG, H=boxH, I=boxI, J=boxJ, K=boxK)
    return film
