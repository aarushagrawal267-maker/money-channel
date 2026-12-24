"""124 WHY DID TOYS R US GO BANKRUPT? DEBT FROM A BUYOUT.  Vertical Short (1080x1920) on this film's own world,
THE STOCKROOM AFTER CLOSING (make_board.py textures): the back stockroom of a big toy store at night.

  THE ROOM     a painted concrete-block wall under caged lamps, a sealed concrete floor, steel pallet racking with
               blue uprights and orange beams, hanging aisle signs on chains, photos taped to the wall.
  BAY A        the year's money as kraft toy cartons, 1 CARTON = $10M: fiscal 2016 OPERATING PROFIT, 46 cartons, on
               the upper shelf; INTEREST, 45.7 cartons strapped red for the lenders, on the shelf below (a part carton
               is drawn narrower). A hanging sign over it asks WHAT REALLY KILLED TOYS "R" US? (frame 0 and the loop)
  WALL         between bays A and B: the store-front photo (P01) taped up and a manila SOLD tag on a string (JULY
               2005, the three buyers, the price in marker); high above it the lesson sign (line 11).
  BAY B        the company's own racking (header TOYS "R" US / DEBT): charcoal DEBT crates, 1 CRATE = $100M,
               rounded to the nearest crate. 23 before the buyout (Jan 2005); 36 more land on line 4 (59, Jan 2006);
               11 lift away on line 7 (48, Jan 2017). Every loaded orange beam bows with its load; on line 8 they give
               (a red rack-inspection tag: CHAPTER 11). The two rival signs hang above it on line 10.
  BAY C        fiscal 2004 / 2005 interest (13 / 39.4 red-strapped cartons) and, on the top shelf, 735 store parcels,
               one per U.S. store, that take a wave of red CLOSED stamps (line 9); the closing-store photo (P02)
               taped above.

Frame 0 is fiscal 2016 (the cold open). Line 3 bridges back to 2005; story time only moves forward after it. Line 12
pulls back over the whole stockroom and returns to the frame-0 key; the last 0.6 s hold it frame by frame, so the
Short loops on the same picture. Every figure comes from facts.py (the old spec 066's constants and asserts).
World units are 4K px at zoom 1; a vertical frame at zoom z shows 3840/z x 6827/z. Resting frames keep lettering
between 8 % and 64 % of the height and 6 % and 86.5 % of the width; Band redraws a dark panel below 65.5 % and above
6.1 % (captions, the fixed line and the player's icons sit on it).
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
BLUE = (34, 78, 160)             # racking uprights (enamel)
BLUE_HI = (88, 132, 212)
BLUE_D = (14, 34, 78)
ORANGE = (238, 112, 30)          # racking beams
ORANGE_HI = (255, 170, 90)
ORANGE_D = (140, 56, 10)
ENAMEL = (238, 234, 222)         # sign plates
INK = (24, 22, 20)               # type on the plates
MUTE = (92, 86, 78)              # small notes on the plates
RED = (214, 40, 36)              # interest, debt
RED_D = (150, 22, 20)
REDTAG = (200, 30, 30)
YELLOW = (250, 204, 40)          # safety yellow (highlights, the buyout plate)
GREEN_D = (24, 120, 64)
KRAFT_INKS = [(32, 52, 110), (170, 36, 30), (26, 110, 70), (40, 36, 34), (24, 96, 150)]
CREAM = (246, 238, 220)
BG = (6, 6, 7)
DIM = (5, 5, 6)

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.08, 0.64        # a framed box sits between 8 % and 64 % of the height
LEFT_F, RIGHT_F = 0.06, 0.865    # ... and between 6 % and 86.5 % of the width

# ------------------------------------------------------------------ geometry (world px, y down; floor = 0)
POST = 130.0                     # upright (front post) width
BH = 150.0                       # beam height
XA = (-1850.0, 1850.0)           # bay A posts
XB = (7000.0, 10700.0)           # bay B posts
XC = (12300.0, 16000.0)          # bay C posts (a bare wall between B and C)
P_MONEY = 1660.0                 # level pitch for carton rows with a sign
A1, A2, A3 = -1600.0, -1600.0 - P_MONEY, -1600.0 - 2 * P_MONEY          # bay A beam tops
B1, B2, B3, B4 = -1350.0, -2630.0, -3910.0, -5190.0                     # bay B beam tops
C1, C2, C3, C4 = -1600.0, -1600.0 - P_MONEY, -1600.0 - 2 * P_MONEY, -7320.0   # bay C beam tops
CW, CH, CGX, CGY = 270.0, 200.0, 18.0, 6.0      # carton
PER_ROW = 12
KW, KH, KGX, KGY = 400.0, 320.0, 28.0, 10.0     # crate
K_PER_ROW, K_ROWS = 8, 3
SIGN_H = 560.0
G1X = 4400.0                     # centre of the bare wall between bays A and B
SAG_MAX = 46.0                   # beam sag at a full level of crates (24)


def interior(xs):
    return xs[0] + POST / 2, xs[1] - POST / 2


# ------------------------------------------------------------------ helpers (as in films 120-123)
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


def fitsize(res, text, width, font, track=0.0, cap=None):
    s = width / max(1e-6, tw(res, text, 1000, font, track)) * 1000
    return min(s, cap) if cap else s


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


def sample_rect(c, img, src_world, tile_world, dst, p=None):
    """Draw a piece of a tile texture (src in tile world px, wrapped) into dst."""
    k = img.width() / tile_world
    sx, sy = src_world[0] % tile_world, src_world[1] % tile_world
    sw, sh = min(dst.width(), tile_world - sx), min(dst.height(), tile_world - sy)
    src = skia.Rect.MakeXYWH(sx * k, sy * k, sw * k, sh * k)
    c.drawImageRect(img, src, dst, SAMPLING, p, skia.Canvas.kFast_SrcRectConstraint)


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


def ca(rgb, a):
    return (int(rgb[0]), int(rgb[1]), int(rgb[2]), int(255 * max(0.0, min(1.0, a))))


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


def swing(t, t_in, amp=4.0, k=3.2, w=9.0):
    """Damped swing angle (degrees) of something that was just hung at t_in."""
    if t < t_in:
        return 0.0
    u = t - t_in
    return amp * math.exp(-k * u) * math.sin(w * u + 0.6)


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


# ------------------------------------------------------------------ pictograms printed on the cartons
def picto(c, kind, cx, cy, s, rgb, a=1.0):
    p = paint(rgb, a, stroke=s * 0.085)
    p.setStrokeCap(skia.Paint.kRound_Cap)
    p.setStrokeJoin(skia.Paint.kRound_Join)
    f = paint(rgb, a)
    h = s / 2
    if kind == "ball":
        c.drawCircle(cx, cy, h, p)
        q = skia.Path(); q.moveTo(cx - h, cy); q.quadTo(cx, cy - h * 0.55, cx + h, cy); c.drawPath(q, p)
        q = skia.Path(); q.moveTo(cx, cy - h); q.quadTo(cx - h * 0.55, cy, cx, cy + h); c.drawPath(q, p)
    elif kind == "kite":
        q = skia.Path(); q.moveTo(cx, cy - h); q.lineTo(cx + h * 0.62, cy - h * 0.2); q.lineTo(cx, cy + h * 0.55)
        q.lineTo(cx - h * 0.62, cy - h * 0.2); q.close(); c.drawPath(q, p)
        c.drawLine(cx, cy - h, cx, cy + h * 0.55, p)
        c.drawLine(cx - h * 0.62, cy - h * 0.2, cx + h * 0.62, cy - h * 0.2, p)
        q = skia.Path(); q.moveTo(cx, cy + h * 0.55)
        for i in range(3):
            q.lineTo(cx + (h * 0.22 if i % 2 == 0 else -h * 0.1), cy + h * (0.7 + 0.12 * i))
        c.drawPath(q, p)
    elif kind == "bear":
        c.drawCircle(cx, cy + h * 0.12, h * 0.62, p)
        c.drawCircle(cx - h * 0.52, cy - h * 0.42, h * 0.24, p)
        c.drawCircle(cx + h * 0.52, cy - h * 0.42, h * 0.24, p)
        c.drawCircle(cx - h * 0.22, cy, h * 0.07, f)
        c.drawCircle(cx + h * 0.22, cy, h * 0.07, f)
        c.drawOval(skia.Rect.MakeLTRB(cx - h * 0.16, cy + h * 0.18, cx + h * 0.16, cy + h * 0.38), f)
    elif kind == "rocket":
        q = skia.Path(); q.moveTo(cx, cy - h); q.quadTo(cx + h * 0.42, cy - h * 0.3, cx + h * 0.28, cy + h * 0.5)
        q.lineTo(cx - h * 0.28, cy + h * 0.5); q.quadTo(cx - h * 0.42, cy - h * 0.3, cx, cy - h); q.close(); c.drawPath(q, p)
        c.drawCircle(cx, cy - h * 0.25, h * 0.14, p)
        c.drawLine(cx - h * 0.28, cy + h * 0.25, cx - h * 0.55, cy + h * 0.62, p)
        c.drawLine(cx + h * 0.28, cy + h * 0.25, cx + h * 0.55, cy + h * 0.62, p)
        c.drawLine(cx, cy + h * 0.6, cx, cy + h * 0.95, p)
    elif kind == "boat":
        q = skia.Path(); q.moveTo(cx - h * 0.85, cy + h * 0.35); q.lineTo(cx + h * 0.85, cy + h * 0.35)
        q.lineTo(cx + h * 0.55, cy + h * 0.75); q.lineTo(cx - h * 0.55, cy + h * 0.75); q.close(); c.drawPath(q, p)
        c.drawLine(cx, cy + h * 0.35, cx, cy - h, p)
        q = skia.Path(); q.moveTo(cx + h * 0.08, cy - h * 0.9); q.lineTo(cx + h * 0.7, cy + h * 0.2); q.lineTo(cx + h * 0.08, cy + h * 0.2)
        q.close(); c.drawPath(q, p)
    elif kind == "drum":
        r = skia.Rect.MakeLTRB(cx - h * 0.75, cy - h * 0.62, cx + h * 0.75, cy - h * 0.22)
        c.drawOval(r, p)
        c.drawLine(cx - h * 0.75, cy - h * 0.42, cx - h * 0.75, cy + h * 0.55, p)
        c.drawLine(cx + h * 0.75, cy - h * 0.42, cx + h * 0.75, cy + h * 0.55, p)
        q = skia.Path(); q.moveTo(cx - h * 0.75, cy + h * 0.55); q.quadTo(cx, cy + h * 0.85, cx + h * 0.75, cy + h * 0.55); c.drawPath(q, p)
        q = skia.Path(); q.moveTo(cx - h * 0.75, cy - h * 0.3)
        for i in range(1, 6):
            q.lineTo(cx - h * 0.75 + i * h * 0.3, cy + (h * 0.55 if i % 2 else -h * 0.25))
        c.drawPath(q, p)
    elif kind == "top":
        q = skia.Path(); q.moveTo(cx - h * 0.75, cy - h * 0.15); q.lineTo(cx + h * 0.75, cy - h * 0.15); q.lineTo(cx, cy + h * 0.9)
        q.close(); c.drawPath(q, p)
        c.drawLine(cx, cy - h * 0.15, cx, cy - h, p)
        c.drawLine(cx - h * 0.5, cy + h * 0.1, cx + h * 0.5, cy + h * 0.1, p)
    elif kind == "car":
        q = skia.Path(); q.moveTo(cx - h, cy + h * 0.3); q.lineTo(cx - h, cy - h * 0.05); q.lineTo(cx - h * 0.5, cy - h * 0.1)
        q.lineTo(cx - h * 0.25, cy - h * 0.55); q.lineTo(cx + h * 0.4, cy - h * 0.55); q.lineTo(cx + h * 0.65, cy - h * 0.1)
        q.lineTo(cx + h, cy - h * 0.02); q.lineTo(cx + h, cy + h * 0.3); q.close(); c.drawPath(q, p)
        c.drawCircle(cx - h * 0.5, cy + h * 0.38, h * 0.2, f)
        c.drawCircle(cx + h * 0.5, cy + h * 0.38, h * 0.2, f)
    elif kind == "duck":
        c.drawOval(skia.Rect.MakeLTRB(cx - h * 0.8, cy, cx + h * 0.6, cy + h * 0.8), p)
        c.drawCircle(cx + h * 0.28, cy - h * 0.35, h * 0.34, p)
        q = skia.Path(); q.moveTo(cx + h * 0.6, cy - h * 0.38); q.lineTo(cx + h * 0.95, cy - h * 0.28); q.lineTo(cx + h * 0.6, cy - h * 0.18)
        q.close(); c.drawPath(q, f)
        c.drawCircle(cx + h * 0.36, cy - h * 0.44, h * 0.06, f)
    else:   # blocks
        for (dx, dy) in ((-0.48, 0.25), (0.48, 0.25), (0.0, -0.55)):
            r = skia.Rect.MakeXYWH(cx + dx * h - h * 0.4, cy + dy * h - h * 0.4, h * 0.8, h * 0.8)
            c.drawRect(r, p)


PICTOS = ["ball", "kite", "bear", "rocket", "boat", "drum", "top", "car", "duck", "blocks"]


# ------------------------------------------------------------------ the room (board)
class World(Board):
    """Wall, floor, ceiling shadow and the lamps' light pools: everything that never moves."""

    LAMPS = [(0.0, -7600.0, 5200.0), (G1X, -9900.0, 5200.0), (8850.0, -8900.0, 5600.0), (14150.0, -10200.0, 5600.0)]

    def __init__(self):
        super().__init__("wall.png", tile=BOARD.WALL_W)

    def draw(self, c, res, t):
        v = res.view
        wall = skia.Rect.MakeLTRB(v.left(), v.top(), v.right(), min(v.bottom(), 0.0))
        if wall.height() > 0:
            tile_rect(c, tex(res, "wall", 1040), wall, BOARD.WALL_W, 0, 0, tinted((128, 122, 112)))
            # night: the wall falls off into the dark above and away from the lamps
            c.drawRect(wall, lin(0, -11500, 0, -6000, [(0, 0, 0, 235), (0, 0, 0, 60)]))
            for (lx, ly, r) in self.LAMPS:
                pl = rad(lx, ly + 1800, r, [(255, 214, 150, 70), (255, 200, 130, 26), (255, 190, 120, 0)], [0.0, 0.45, 1.0])
                pl.setBlendMode(skia.BlendMode.kScreen)
                c.drawRect(wall, pl)
        floor = skia.Rect.MakeLTRB(v.left(), max(v.top(), 0.0), v.right(), v.bottom())
        if floor.height() > 0:
            tile_rect(c, tex(res, "floor", 1024), floor, BOARD.FLOOR_W, 0, 0, tinted((92, 90, 86)))
            c.drawRect(floor, lin(0, 0, 0, 1600, [(0, 0, 0, 40), (0, 0, 0, 200)]))
            c.drawRect(skia.Rect.MakeLTRB(v.left(), 0, v.right(), 26), paint((20, 18, 16), 0.9))      # wall base shadow
            c.drawRect(skia.Rect.MakeLTRB(v.left(), 420, v.right(), 520), paint((200, 160, 30), 0.55))  # aisle line


class Lamp(It):
    """A caged pendant lamp on its cord, with a glow; flick = [(t0, t1)] windows where it stutters."""
    z = 60

    def __init__(self, x, y, flick=(), dim_after=None):
        super().__init__(-5.0, None, None, False)
        self.x, self.y, self.flick, self.dim_after = x, y, flick, dim_after

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 1400, self.y - 6000, self.x + 1400, self.y + 1400)

    def level(self, t):
        k = 1.0
        for (t0, t1) in self.flick:
            if t0 <= t < t1:
                u = (t - t0) * 30
                k = 0.25 + 0.75 * (0.5 + 0.5 * math.sin(u * 2.3) * math.sin(u * 0.7 + 1.0)) ** 2
        if self.dim_after and t >= self.dim_after[0]:
            k *= 1 - (1 - self.dim_after[1]) * ramp(t, self.dim_after[0], 0.3)
        return k

    def draw(self, c, res, t):
        x, y = self.x, self.y
        k = self.level(t)
        c.drawLine(x, y - 6000, x, y - 260, paint((20, 20, 22), 1.0, stroke=22))
        g = rad(x, y + 40, 1100, [(255, 220, 160, int(120 * k)), (255, 200, 130, int(30 * k)), (255, 190, 120, 0)], [0, 0.35, 1])
        g.setBlendMode(skia.BlendMode.kScreen)
        c.drawCircle(x, y + 40, 1100, g)
        c.drawRect(skia.Rect.MakeLTRB(x - 90, y - 280, x + 90, y - 150), paint((28, 28, 30)))
        sh = skia.Path(); sh.moveTo(x - 110, y - 160); sh.lineTo(x + 110, y - 160); sh.lineTo(x + 300, y + 60); sh.lineTo(x - 300, y + 60)
        sh.close()
        c.drawPath(sh, lin(x - 300, 0, x + 300, 0, [(40, 42, 44), (86, 90, 94), (30, 32, 34)]))
        c.drawOval(skia.Rect.MakeLTRB(x - 170, y - 30, x + 170, y + 230), paint(mix((90, 70, 40), (255, 236, 190), k)))
        c.drawCircle(x, y + 110, 160, paint((255, 240, 200), 0.55 * k, blur=90))
        cage = paint((24, 24, 26), 1.0, stroke=16)
        for dx in (-120, 0, 120):
            c.drawLine(x + dx * 1.4, y + 60, x + dx, y + 250, cage)
        c.drawOval(skia.Rect.MakeLTRB(x - 175, y + 40, x + 175, y + 100), paint((24, 24, 26), 1.0, stroke=14))


# ------------------------------------------------------------------ racking
class Rack(It):
    """Steel pallet racking: blue front posts (teardrop slots, base plates) and orange box beams that bow with
    their load. beams = [(x0_post, x1_post, y_top, sag_fn or None)]; posts = [(x, y_top)]. A dark recess sits behind
    every level (the depth of the shelf)."""
    z = 8

    def __init__(self, posts, beams, recesses):
        super().__init__(-5.0, None, None, False)
        self.posts, self.beams, self.recesses = posts, beams, recesses

    def bounds(self, res):
        xs = [p[0] for p in self.posts]
        ys = [p[1] for p in self.posts]
        return skia.Rect.MakeLTRB(min(xs) - 400, min(ys) - 400, max(xs) + 400, 400)

    def draw_back(self, c, res, t):
        for (x0, x1, y0, y1) in self.recesses:
            r = skia.Rect.MakeLTRB(x0, y0, x1, y1)
            c.drawRect(r, paint((10, 9, 8), 0.58))
            c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y0 + 180), lin(0, y0, 0, y0 + 180, [(0, 0, 0, 120), (0, 0, 0, 0)]))

    def beam_path(self, x0, x1, y, sag, h=BH):
        p = skia.Path()
        n = 16
        top = [(x0 + (x1 - x0) * i / n, y + sag * math.sin(math.pi * i / n)) for i in range(n + 1)]
        p.moveTo(*top[0])
        for pt in top[1:]:
            p.lineTo(*pt)
        for pt in reversed(top):
            p.lineTo(pt[0], pt[1] + h)
        p.close()
        return p

    def draw(self, c, res, t):
        # beams
        for (xp0, xp1, y, sag_fn) in self.beams:
            sag = sag_fn(t) if sag_fn else 0.0
            x0, x1 = xp0 + POST / 2 - 10, xp1 - POST / 2 + 10
            path = self.beam_path(x0, x1, y, sag)
            c.drawPath(path, lin(0, y, 0, y + BH, [ORANGE_HI, ORANGE, ORANGE, ORANGE_D], [0.0, 0.12, 0.7, 1.0]))
            c.drawPath(self.beam_path(x0, x1, y + BH - 16, sag, 16), paint((0, 0, 0), 0.35))
            hl = self.beam_path(x0, x1, y + 8, sag, 10)
            c.drawPath(hl, paint((255, 214, 160), 0.35))
            for xe in (x0, x1 - 70):
                c.drawRect(skia.Rect.MakeXYWH(xe, y - 12, 70, BH + 24), paint((70, 72, 78)))
                for yy in (y + 20, y + BH - 34):
                    c.drawCircle(xe + 35, yy, 12, paint((150, 152, 160)))
            c.drawPath(path, paint((60, 24, 4), 0.6, stroke=4))
        # posts
        for (x, ytop) in self.posts:
            r = skia.Rect.MakeLTRB(x - POST / 2, ytop, x + POST / 2, 0)
            c.drawRect(r, lin(x - POST / 2, 0, x + POST / 2, 0, [BLUE_HI, BLUE, BLUE, BLUE_D], [0.0, 0.25, 0.7, 1.0]))
            hole = paint((6, 10, 22), 0.95)
            yy = ytop + 90
            while yy < -140:
                for dx in (-26, 26):
                    q = skia.Path()
                    q.addRRect(rrect(x + dx - 11, yy, x + dx + 11, yy + 40, 10))
                    c.drawPath(q, hole)
                yy += 100
            c.drawRect(skia.Rect.MakeLTRB(x - POST / 2 - 40, -40, x + POST / 2 + 40, 0), paint((54, 56, 62)))
            c.drawCircle(x - POST / 2 - 14, -20, 10, paint((130, 132, 140)))
            c.drawCircle(x + POST / 2 + 14, -20, 10, paint((130, 132, 140)))
            c.drawRect(skia.Rect.MakeLTRB(x - POST / 2, ytop - 20, x + POST / 2, ytop), paint((20, 40, 90)))
            c.drawRect(skia.Rect.MakeLTRB(x + POST / 2 - 6, ytop, x + POST / 2, 0), paint((0, 0, 0), 0.35))


class Recess(It):
    """The dark depth behind each racking level (drawn under the goods)."""
    z = 1

    def __init__(self, rack):
        super().__init__(-5.0, None, None, False)
        self.rack = rack

    def bounds(self, res):
        return self.rack.bounds(res)

    def draw(self, c, res, t):
        self.rack.draw_back(c, res, t)


# ------------------------------------------------------------------ cartons
def carton_slots(x0, y_floor, n, per_row=PER_ROW):
    """(x, y_bottom, width) of n cartons (n may end in a part carton), filled left to right, bottom row first."""
    out = []
    full = int(math.floor(n + 1e-9))
    part = n - full
    k = 0
    for i in range(full + (1 if part > 1e-6 else 0)):
        r, col = divmod(i, per_row)
        w = CW if i < full else CW * part
        out.append((x0 + col * (CW + CGX), y_floor - r * (CH + CGY), w))
        k += 1
    return out


class Cartons(It):
    """A block of kraft toy cartons on a shelf. times[i] = when carton i lands (it drops in); strap = time the red
    lender straps go on (None: kraft only); gone = [(i, t)] cartons pushed back off the shelf (crate replaces them)."""
    z = 5

    def __init__(self, x0, y_floor, n, times=None, strap=None, seed=1, gone=None, glint=None, sag=None):
        super().__init__(-5.0, None, None, False)
        self.slots = carton_slots(x0, y_floor, n)
        self.times = times or [-5.0] * len(self.slots)
        self.strap = strap
        self.gone = dict(gone or {})
        self.glint = glint
        self.sag = sag
        rng = np.random.default_rng(seed)
        self.var = [dict(picto=PICTOS[int(rng.integers(0, len(PICTOS)))], ink=KRAFT_INKS[int(rng.integers(0, len(KRAFT_INKS)))],
                         ox=float(rng.uniform(0, 2048)), oy=float(rng.uniform(0, 2048)), dh=float(rng.uniform(-8, 0)),
                         tone=float(rng.uniform(0.86, 1.06)), tape=bool(rng.random() < 0.7), side=float(rng.uniform(0.3, 0.7)))
                    for _ in self.slots]
        xs = [s[0] for s in self.slots] + [s[0] + s[2] for s in self.slots]
        ys = [s[1] for s in self.slots]
        self.box = (min(xs), min(ys) - CH, max(xs), max(ys))

    def bounds(self, res):
        x0, y0, x1, y1 = self.box
        return skia.Rect.MakeLTRB(x0 - 60, y0 - 300, x1 + 60, y1 + 80)

    def cues(self):
        return []

    def draw_one(self, c, res, x, yb, w, v, a, strap_k):
        h = CH + v["dh"]
        r = skia.Rect.MakeLTRB(x, yb - h, x + w, yb)
        c.drawRect(skia.Rect.MakeLTRB(x + 8, yb - h + 10, x + w + 14, yb + 4), paint((0, 0, 0), 0.35 * a, blur=10))
        kp = tinted((int(255 * v["tone"]), int(250 * v["tone"]), int(240 * v["tone"])), a=a)
        sample_rect(c, tex(res, "kraft", 1024), (v["ox"], v["oy"]), BOARD.KRAFT_W, r, kp)
        c.drawRect(skia.Rect.MakeLTRB(x, yb - h, x + w, yb - h + 10), paint((222, 186, 136), 0.55 * a))   # lit top edge
        c.drawRect(skia.Rect.MakeLTRB(x, yb - 8, x + w, yb), paint((60, 40, 20), 0.35 * a))
        c.drawRect(r, paint((70, 46, 22), 0.6 * a, stroke=3))
        seam = yb - h + h * 0.24
        c.drawLine(x + 4, seam, x + w - 4, seam, paint((96, 66, 34), 0.55 * a, stroke=3))
        if v["tape"] and w > CW * 0.6:
            tx = x + w / 2
            c.drawRect(skia.Rect.MakeLTRB(tx - 22, yb - h, tx + 22, seam + 26), paint((206, 170, 110), 0.65 * a))
            c.drawRect(skia.Rect.MakeLTRB(tx - 22, yb - h, tx - 18, seam + 26), paint((255, 236, 200), 0.4 * a))
        if w > CW * 0.55:
            picto(c, v["picto"], x + w * v["side"] + (w * 0.5 - w * v["side"]) * 0.4, yb - h * 0.38, h * 0.42, v["ink"], 0.82 * a)
            ar = paint((30, 26, 22), 0.6 * a, stroke=4)
            for dx in (14, 34):
                c.drawLine(x + dx, yb - h + 26, x + dx, yb - h + 58, ar)
                c.drawLine(x + dx - 7, yb - h + 34, x + dx, yb - h + 26, ar)
                c.drawLine(x + dx + 7, yb - h + 34, x + dx, yb - h + 26, ar)
        if strap_k > 0:
            sp = paint(RED, 0.95 * a)
            hh = h * strap_k
            for fx in (0.26, 0.74):
                sx = x + w * fx
                if sx < x + w - 6:
                    c.drawRect(skia.Rect.MakeLTRB(sx - 13, yb - h, sx + 13, yb - h + hh), sp)
                    c.drawRect(skia.Rect.MakeLTRB(sx - 13, yb - h, sx - 7, yb - h + hh), paint((255, 120, 110), 0.5 * a))
            if strap_k >= 1 and w > 90:
                lw = min(w - 30, 110)
                lx = x + w / 2 - lw / 2
                c.drawRect(skia.Rect.MakeLTRB(lx, yb - h * 0.66, lx + lw, yb - h * 0.32), paint(RED_D, a))
                c.drawRect(skia.Rect.MakeLTRB(lx + 10, yb - h * 0.56, lx + lw - 10, yb - h * 0.52), paint(CREAM, 0.9 * a))
                c.drawRect(skia.Rect.MakeLTRB(lx + 10, yb - h * 0.47, lx + lw - 24, yb - h * 0.43), paint(CREAM, 0.7 * a))

    def draw(self, c, res, t):
        fa = self.fade(t)
        if fa <= 0.01:
            return
        for i, ((x, yb, w), v) in enumerate(zip(self.slots, self.var)):
            ti = self.times[i]
            if t < ti:
                continue
            a = fa
            dy = 0.0
            sc = 1.0
            if t < ti + 0.25:
                u = (t - ti) / 0.25
                dy = -120 * (1 - ease_out_cubic(u))
                a *= min(1.0, u * 2.5)
            if i in self.gone:
                tg = self.gone[i]
                if t >= tg + 0.18:
                    continue
                if t >= tg:
                    u = (t - tg) / 0.18
                    a *= 1 - u
                    sc = 1 - 0.12 * u
            ys = self.sag(t, x + w / 2) if self.sag else 0.0
            sk = 1.0 if self.strap is None else (0.0 if t < self.strap[i] else min(1.0, (t - self.strap[i]) / 0.2)) \
                if isinstance(self.strap, list) else (0.0 if self.strap is None or t < self.strap else min(1.0, (t - self.strap) / 0.25))
            if self.strap is None:
                sk = 0.0
            if sc != 1.0:
                c.save(); c.translate(x + w / 2, yb + ys); c.scale(sc, sc); c.translate(-(x + w / 2), -(yb + ys))
            self.draw_one(c, res, x, yb + dy + ys, w, v, a, sk)
            if sc != 1.0:
                c.restore()
        if self.glint:
            t0, dur = self.glint
            if t0 <= t < t0 + dur:
                u = (t - t0) / dur
                x0, y0, x1, y1 = self.box
                gx = x0 - 600 + (x1 - x0 + 1200) * ease_in_out(u)
                c.save(); c.clipRect(skia.Rect.MakeLTRB(x0, y0 - 20, x1, y1))
                g = lin(gx - 380, 0, gx + 380, 0, [(255, 250, 235, 0), (255, 250, 235, int(120 * math.sin(math.pi * u))), (255, 250, 235, 0)])
                g.setBlendMode(skia.BlendMode.kScreen)
                c.drawRect(skia.Rect.MakeLTRB(x0, y0 - 20, x1, y1), g)
                c.restore()


# ------------------------------------------------------------------ debt crates
class Crates(It):
    """Charcoal DEBT crates on bay B. slots = [(x, y_bottom, t_in, t_out)]; sag(t, x, y_bottom) = how far the beam
    under that crate has bowed."""
    z = 6

    def __init__(self, slots, sag, seed=3):
        super().__init__(-5.0, None, None, True)
        self.slots, self.sag = slots, sag
        rng = np.random.default_rng(seed)
        self.var = [dict(ox=float(rng.uniform(0, 2048)), oy=float(rng.uniform(0, 2048)), tone=float(rng.uniform(0.88, 1.1)),
                         rot=float(rng.uniform(-0.6, 0.6)), worn=float(rng.uniform(0.6, 1.0))) for _ in slots]
        xs = [s[0] for s in slots]
        ys = [s[1] for s in slots]
        self.box = (min(xs), min(ys) - KH, max(xs) + KW, max(ys))

    def bounds(self, res):
        x0, y0, x1, y1 = self.box
        return skia.Rect.MakeLTRB(x0 - 100, y0 - 900, x1 + 100, y1 + 200)

    def cues(self):
        out = []
        seen = set()
        for (x, yb, ti, to) in self.slots:
            if ti > 0 and round(ti, 2) not in seen:
                seen.add(round(ti, 2))
                out.append(("drop", ti + 0.16, 0.16, {}))
        return out

    def draw_crate(self, c, res, x, yb, v, a):
        r = skia.Rect.MakeLTRB(x, yb - KH, x + KW, yb)
        c.drawRect(skia.Rect.MakeLTRB(x + 10, yb - KH + 14, x + KW + 18, yb + 6), paint((0, 0, 0), 0.45 * a, blur=12))
        kp = tinted((int(255 * v["tone"]),) * 3, a=a)
        sample_rect(c, tex(res, "crate", 1024), (v["ox"], v["oy"]), BOARD.CRATE_W, r, kp)
        fr = paint((92, 94, 98), 0.55 * a, stroke=30)
        c.drawRect(skia.Rect.MakeLTRB(x + 15, yb - KH + 15, x + KW - 15, yb - 15), fr)
        c.drawRect(r, paint((14, 14, 16), 0.9 * a, stroke=4))
        st = paint((26, 26, 28), a)
        for (cx_, cy_, sx, sy) in ((x, yb - KH, 1, 1), (x + KW, yb - KH, -1, 1), (x, yb, 1, -1), (x + KW, yb, -1, -1)):
            q = skia.Path(); q.moveTo(cx_, cy_); q.lineTo(cx_ + sx * 70, cy_); q.lineTo(cx_ + sx * 70, cy_ + sy * 22)
            q.lineTo(cx_ + sx * 22, cy_ + sy * 22); q.lineTo(cx_ + sx * 22, cy_ + sy * 70); q.lineTo(cx_, cy_ + sy * 70); q.close()
            c.drawPath(q, st)
            c.drawCircle(cx_ + sx * 12, cy_ + sy * 12, 6, paint((120, 120, 126), a))
        f = res.font("sten", 118)
        wd = tw(res, "DEBT", 118, "sten", 0.06)
        dtext(c, res, "DEBT", x + KW / 2, yb - KH / 2 + 44, 118, "sten", paint((214, 72, 44), 0.92 * a * v["worn"]), 0.06, "center")
        _ = f, wd

    def draw(self, c, res, t):
        fa = self.fade(t)
        for (x, yb, ti, to), v in zip(self.slots, self.var):
            if t < ti:
                continue
            a = fa
            lift = 0.0
            sc = 1.0
            if t < ti + 0.3:
                u = (t - ti) / 0.3
                lift = -520 * (1 - ease_out_cubic(min(1.0, u * 1.15)))
                sc = 1.0 + 0.10 * (1 - u)
                a *= min(1.0, u * 3)
            if to is not None and t >= to:
                u = (t - to) / 0.45
                if u >= 1:
                    continue
                lift = -700 * ease_in_out(u)
                sc = 1.0 + 0.12 * u
                a *= 1 - u
            ys = self.sag(t, x + KW / 2, yb)
            cx_, cy_ = x + KW / 2, yb + ys + lift - KH / 2
            c.save()
            c.translate(cx_, cy_); c.rotate(v["rot"] * 0.3); c.scale(sc, sc); c.translate(-cx_, -cy_)
            self.draw_crate(c, res, x, yb + ys + lift, v, a)
            c.restore()
            if ti > 0 and ti + 0.26 <= t < ti + 0.9:       # dust puff on landing
                u = (t - ti - 0.26) / 0.64
                for k in range(5):
                    px = x + KW * (0.1 + 0.2 * k)
                    c.drawCircle(px + (k - 2) * 60 * u, yb + ys - 20 - 60 * u, 50 + 90 * u, paint((180, 170, 150), 0.22 * (1 - u) * fa, blur=40))


class Outline(It):
    """A safety-yellow glowing outline around a block of crates (the bracket of line 5)."""
    z = 12

    def __init__(self, box, t_in, t_out):
        super().__init__(t_in, t_out, None, True)
        self.box = box

    def bounds(self, res):
        x0, y0, x1, y1 = self.box
        return skia.Rect.MakeLTRB(x0 - 200, y0 - 200, x1 + 200, y1 + 200)

    def cues(self):
        return [("pop", self.t_in, 0.12, {})]

    def draw(self, c, res, t):
        a = self.fade(t) * min(1.0, (t - self.t_in) / 0.15)
        x0, y0, x1, y1 = self.box
        e = ease_out_back(min(1.0, (t - self.t_in) / 0.3))
        g = 40 * (1 - e)
        r = rrect(x0 - g, y0 - g, x1 + g, y1 + g, 50)
        c.drawRRect(r, paint(YELLOW, 0.35 * a, stroke=70, blur=40))
        c.drawRRect(r, paint(YELLOW, 0.95 * a, stroke=26))


# ------------------------------------------------------------------ hanging signs, tags, photos
class Sign(It):
    """A hanging enamel aisle sign on two chains. cells = [dict(text, x, y (baseline, from the plate's top-left), size,
    font, rgb, align, t (when it lands; None = always), slot (w, h) for an empty recess until then, out (t it flips
    away))]. kind: 'white' | 'red' | 'yellow' | 'green'. t_in: when it is hung (drops in and swings)."""
    z = 20

    def __init__(self, x, y, w, h, cells, kind="white", t_in=-5.0, t_out=None, anchor=None, chains=True, sound="slide",
                 glow=None, rot=0.0):
        super().__init__(t_in, t_out, None, True)
        self.x, self.y, self.w, self.h = x, y, w, h
        self.cells, self.kind, self.anchor, self.chains = cells, kind, anchor, chains
        self.sound, self.glow, self.rot = sound, glow, rot

    def bounds(self, res):
        top = self.anchor if self.anchor is not None else self.y - 4000
        return skia.Rect.MakeLTRB(self.x - self.w / 2 - 300, top - 100, self.x + self.w / 2 + 300, self.y + self.h + 300)

    def cues(self):
        out = []
        if self.t_in > 0 and self.sound:
            out.append((self.sound, self.t_in, 0.14, {}))
        for cl in self.cells:
            if cl.get("t") is not None and cl["t"] > 0 and cl.get("sound", "click"):
                out.append((cl.get("sound", "click"), cl["t"], cl.get("gain", 0.16), {}))
        return out

    def plate_cols(self):
        return {"white": (ENAMEL, (200, 196, 186), INK), "red": ((196, 32, 30), (150, 20, 18), CREAM),
                "yellow": (YELLOW, (210, 170, 20), INK), "green": ((30, 110, 64), (18, 80, 44), CREAM),
                "dark": ((30, 30, 32), (16, 16, 18), CREAM)}[self.kind]

    def cell_box(self, res, cl):
        """World box of a cell's lettering (no swing), for the edge check."""
        w = tw(res, cl["text"], cl["size"], cl.get("font", "fig"), cl.get("track", 0.0))
        al = cl.get("align", "left")
        x0 = self.x - self.w / 2 + cl["x"] - (w / 2 if al == "center" else w if al == "right" else 0)
        yb = self.y + cl["y"]
        return x0, yb - cap_h(res, cl.get("font", "fig"), cl["size"]), x0 + w, yb + cl["size"] * 0.08

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        drop = 0.0
        if self.t_in > 0 and t < self.t_in + 0.35:
            u = (t - self.t_in) / 0.35
            drop = -700 * (1 - ease_out_cubic(u))
            a *= min(1.0, u * 3)
        ang = swing(t, self.t_in, 3.2) if self.t_in > 0 else 0.0
        x0, y0 = self.x - self.w / 2, self.y + drop
        c.save()
        c.translate(self.x, y0); c.rotate(ang + self.rot); c.translate(-self.x, -y0)
        if self.chains and self.anchor is not None:
            for cx_ in (x0 + 160, x0 + self.w - 160):
                ch = paint((60, 60, 64), a, stroke=14)
                ch.setPathEffect(skia.DashPathEffect.Make([34, 12], 0))
                c.drawLine(cx_, self.anchor, cx_, y0 + 40, ch)
        face, edge, ink = self.plate_cols()
        c.drawRRect(rrect(x0 + 24, y0 + 34, x0 + self.w + 30, y0 + self.h + 44, 40), paint((0, 0, 0), 0.5 * a, blur=30))
        c.drawRRect(rrect(x0, y0, x0 + self.w, y0 + self.h, 40), paint(edge, a))
        c.drawRRect(rrect(x0 + 12, y0 + 12, x0 + self.w - 12, y0 + self.h - 12, 32), lin(0, y0, 0, y0 + self.h, [mix(face, (255, 255, 255), 0.12), face, mix(face, (0, 0, 0), 0.08)]))
        c.drawRRect(rrect(x0 + 40, y0 + 40, x0 + self.w - 40, y0 + self.h - 40, 22), paint(mix(face, ink, 0.25), 0.5 * a, stroke=5))
        if self.chains:
            for cx_ in (x0 + 160, x0 + self.w - 160):
                c.drawCircle(cx_, y0 + 40, 22, paint((90, 90, 94), a))
                c.drawCircle(cx_, y0 + 40, 10, paint((30, 30, 32), a))
        for cl in self.cells:
            tl = cl.get("t")
            to = cl.get("out")
            if to is not None and t >= to + 0.12:
                continue
            font = cl.get("font", "fig")
            al = cl.get("align", "left")
            cx_, cy_ = x0 + cl["x"], y0 + cl["y"]
            rgb = cl.get("rgb", ink)
            if tl is not None and t < tl:
                if cl.get("slot"):
                    sw, sh = cl["slot"]
                    sx0 = cx_ - (sw / 2 if al == "center" else sw if al == "right" else 0)
                    c.drawRRect(rrect(sx0, cy_ - sh, sx0 + sw, cy_ + sh * 0.12, 24), paint(mix(face, (0, 0, 0), 0.22), a))
                    c.drawRRect(rrect(sx0, cy_ - sh, sx0 + sw, cy_ + sh * 0.12, 24), paint((0, 0, 0), 0.25 * a, stroke=6))
                continue
            k = 1.0
            sy = 1.0
            if tl is not None and t < tl + 0.16:
                u = (t - tl) / 0.16
                sy = 0.3 + 0.7 * ease_out_back(u)
                k = min(1.0, u * 2.5)
            if to is not None and t >= to:
                sy = 1 - (t - to) / 0.12
            c.save()
            c.translate(cx_, cy_ - cl["size"] * 0.35); c.scale(1.0, max(0.02, sy)); c.translate(-cx_, -(cy_ - cl["size"] * 0.35))
            dtext(c, res, cl["text"], cx_, cy_, cl["size"], font, paint(rgb, a * k), cl.get("track", 0.0), al)
            c.restore()
            if tl is not None and tl <= t < tl + 0.35 and cl.get("flash", True):
                u = (t - tl) / 0.35
                bx = self.cell_box(res, cl)
                dx = x0 - (self.x - self.w / 2)
                c.drawRect(skia.Rect.MakeLTRB(bx[0] - 40, bx[1] - 40 + (y0 - self.y), bx[2] + 40, bx[3] + 30 + (y0 - self.y)),
                           paint((255, 255, 240), 0.35 * (1 - u) * a, blur=30))
                _ = dx
        if self.glow:
            g0, g1 = self.glow
            if g0 <= t:
                k = min(1.0, (t - g0) / 0.25) * (1 - ramp(t, g1, 0.4) if g1 else 1.0)
                if k > 0:
                    c.drawRRect(rrect(x0 - 20, y0 - 20, x0 + self.w + 20, y0 + self.h + 20, 50), paint(YELLOW, 0.5 * k * a, stroke=50, blur=36))
                    c.drawRRect(rrect(x0 - 10, y0 - 10, x0 + self.w + 10, y0 + self.h + 10, 46), paint(YELLOW, 0.9 * k * a, stroke=16))
        c.restore()


class TapedPhoto(It):
    """A print taped to the wall: white border, packing-tape strips at the corners, a little tilt and a shadow."""
    z = 10

    def __init__(self, key, x, y, w, rot=0.0, t_in=-5.0, crop=None):
        super().__init__(t_in, None, None, True)
        self.key, self.x, self.y, self.w, self.rot, self.crop = key, x, y, w, rot, crop

    def img(self, res):
        return load_img(res, f"photo_{self.key}", res.prep / "photos" / f"{self.key}.jpg", 1400)

    def size(self, res):
        im = self.img(res)
        ar = im.height() / im.width()
        if self.crop:
            l, t_, r, b = self.crop
            ar = (b - t_) * im.height() / ((r - l) * im.width())
        return self.w, self.w * ar

    def bounds(self, res):
        w, h = self.size(res)
        return skia.Rect.MakeLTRB(self.x - w / 2 - 300, self.y - h / 2 - 300, self.x + w / 2 + 300, self.y + h / 2 + 300)

    def cues(self):
        return [("slide", self.t_in, 0.1, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        a = self.fade(t)
        w, h = self.size(res)
        sc = 1.0
        if self.t_in > 0 and t < self.t_in + 0.3:
            u = (t - self.t_in) / 0.3
            sc = 1.08 - 0.08 * ease_out_cubic(u)
            a *= min(1.0, u * 3)
        c.save()
        c.translate(self.x, self.y); c.rotate(self.rot); c.scale(sc, sc); c.translate(-self.x, -self.y)
        b = 60
        r = skia.Rect.MakeLTRB(self.x - w / 2 - b, self.y - h / 2 - b, self.x + w / 2 + b, self.y + h / 2 + b * 1.2)
        c.drawRect(r.makeOffset(26, 34), paint((0, 0, 0), 0.5 * a, blur=34))
        c.drawRect(r, paint((236, 232, 222), a))
        im = self.img(res)
        if self.crop:
            l, t_, rr, bb = self.crop
            src = skia.Rect.MakeLTRB(l * im.width(), t_ * im.height(), rr * im.width(), bb * im.height())
        else:
            src = skia.Rect.MakeWH(im.width(), im.height())
        p = skia.Paint(AntiAlias=True); p.setAlphaf(a)
        c.drawImageRect(im, src, skia.Rect.MakeLTRB(self.x - w / 2, self.y - h / 2, self.x + w / 2, self.y + h / 2), SAMPLING, p)
        tp = paint((240, 226, 190), 0.32 * a)
        for (cx_, cy_, ang) in ((r.left(), r.top(), -40), (r.right(), r.top(), 40), (r.left(), r.bottom(), 40), (r.right(), r.bottom(), -40)):
            c.save(); c.translate(cx_, cy_); c.rotate(ang)
            c.drawRect(skia.Rect.MakeLTRB(-260, -60, 260, 60), tp)
            c.drawRect(skia.Rect.MakeLTRB(-260, -60, 260, -48), paint((255, 255, 255), 0.25 * a))
            c.restore()
        c.restore()


class SoldTag(It):
    """A big manila swing tag on a string from a nail: SOLD stamped in red, the date, the three buyers stamped in
    as they are named, PRICE with the figure written on in marker when it is said."""
    z = 22

    def __init__(self, x, y_nail, w, h, rows, price, t_in=-5.0):
        super().__init__(t_in, None, None, True)
        self.x, self.yn, self.w, self.h, self.rows, self.price = x, y_nail, w, h, rows, price
        self.top = y_nail + 380

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w / 2 - 400, self.yn - 200, self.x + self.w / 2 + 400, self.top + self.h + 400)

    def cues(self):
        out = [("stamp", r["t"], 0.22 if r.get("big") else 0.13, {}) for r in self.rows if r.get("t", -1) > 0]
        out.append(("marker", self.price["t"], 0.3, {}))
        if self.t_in > 0:
            out.append(("slide", self.t_in, 0.12, {}))
        return out

    def row_box(self, res, r):
        w = tw(res, r["text"], r["size"], r.get("font", "fig"), r.get("track", 0.0))
        yb = self.top + r["y"]
        return self.x - w / 2, yb - cap_h(res, r.get("font", "fig"), r["size"]), self.x + w / 2, yb + r["size"] * 0.1

    def draw(self, c, res, t):
        a = self.fade(t)
        ang = swing(t, self.t_in, 2.6) if self.t_in > 0 else 0.6 * math.sin(t * 0.9)
        x, top, w, h = self.x, self.top, self.w, self.h
        # nail and string
        c.drawCircle(x, self.yn, 26, paint((70, 70, 74), a))
        c.drawCircle(x - 6, self.yn - 6, 9, paint((170, 170, 176), a))
        c.save()
        c.translate(x, self.yn); c.rotate(ang); c.translate(-x, -self.yn)
        sp = paint((236, 228, 206), a, stroke=9)
        c.drawLine(x, self.yn, x - 120, top + 150, sp)
        c.drawLine(x, self.yn, x + 120, top + 150, sp)
        q = skia.Path()
        cut = 260
        q.moveTo(x - w / 2 + cut, top); q.lineTo(x + w / 2 - cut, top); q.lineTo(x + w / 2, top + cut)
        q.lineTo(x + w / 2, top + h); q.lineTo(x - w / 2, top + h); q.lineTo(x - w / 2, top + cut); q.close()
        sh = skia.Path(q); sh.offset(30, 40)
        c.drawPath(sh, paint((0, 0, 0), 0.45 * a, blur=30))
        c.save(); c.clipPath(q, skia.ClipOp.kIntersect, True)
        tile_rect(c, tex(res, "manila", 512), skia.Rect.MakeLTRB(x - w / 2, top, x + w / 2, top + h), BOARD.MANILA_W, x, top,
                  tinted((255, 255, 255), a=a))
        c.drawRect(skia.Rect.MakeLTRB(x - w / 2, top, x + w / 2, top + h), lin(0, top, 0, top + h, [(255, 255, 255, 30), (0, 0, 0, 0), (60, 30, 0, 40)]))
        c.restore()
        c.drawPath(q, paint((150, 112, 52), 0.8 * a, stroke=6))
        c.drawCircle(x, top + 150, 70, paint((196, 166, 104), a))
        c.drawCircle(x, top + 150, 70, paint((120, 88, 40), a, stroke=10))
        c.drawCircle(x, top + 150, 34, paint((14, 12, 10), a))
        for r in self.rows:
            if r.get("t", -1) > 0 and t < r["t"]:
                continue
            k, sc = 1.0, 1.0
            if r.get("t", -1) > 0 and t < r["t"] + 0.14:
                u = (t - r["t"]) / 0.14
                sc = 1.35 - 0.35 * u
                k = min(1.0, u * 2)
            yb = top + r["y"]
            rot = r.get("rot", 0.0)
            c.save()
            c.translate(x, yb - r["size"] * 0.35); c.rotate(rot); c.scale(sc, sc); c.translate(-x, -(yb - r["size"] * 0.35))
            dtext(c, res, r["text"], x, yb, r["size"], r.get("font", "fig"), paint(r.get("rgb", INK), 0.95 * a * k), r.get("track", 0.0), "center")
            if r.get("box"):
                bw_ = tw(res, r["text"], r["size"], r.get("font", "fig"), r.get("track", 0.0))
                ch_ = cap_h(res, r.get("font", "fig"), r["size"])
                c.drawRRect(rrect(x - bw_ / 2 - 70, yb - ch_ - 70, x + bw_ / 2 + 70, yb + 70, 30), paint(r.get("rgb", INK), 0.9 * a * k, stroke=26))
            c.restore()
        # the price, written on in marker
        pr = self.price
        yb = top + pr["y"]
        lab_w = tw(res, pr["label"], pr["lsize"], "fig", 0.04)
        lx = x - w / 2 + 150
        dtext(c, res, pr["label"], lx, yb, pr["lsize"], "fig", paint(MUTE, 0.9 * a), 0.04, "left")
        ux0 = lx + lab_w + 60
        c.drawLine(ux0, yb + 40, x + w / 2 - 150, yb + 40, paint(MUTE, 0.7 * a, stroke=8))
        if t >= pr["t"]:
            u = min(1.0, (t - pr["t"]) / 0.45)
            pw = tw(res, pr["text"], pr["size"], "mark")
            px0 = (ux0 + x + w / 2 - 150) / 2 - pw / 2
            c.save()
            c.clipRect(skia.Rect.MakeLTRB(px0 - 60, yb - pr["size"] * 1.2, px0 - 60 + (pw + 120) * ease_in_out(u), yb + pr["size"] * 0.5))
            dtext(c, res, pr["text"], px0, yb, pr["size"], "mark", paint((20, 26, 70), 0.95 * a), 0.0, "left")
            c.restore()
        c.restore()


class RackTag(It):
    """A red rack-inspection tag hung from an upright by a zip tie (the Chapter 11 of line 8)."""
    z = 24

    def __init__(self, x_post, y_tie, w, h, rows, t_in):
        super().__init__(t_in, None, None, True)
        self.xp, self.yt, self.w, self.h, self.rows = x_post, y_tie, w, h, rows

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.xp - 200, self.yt - 300, self.xp + self.w + 600, self.yt + self.h + 600)

    def cues(self):
        out = [("slide", self.t_in, 0.14, {})]
        out += [("stamp", r["t"], 0.2, {}) for r in self.rows if r.get("t", -1) > self.t_in + 0.05]
        return out

    def geom(self):
        x0 = self.xp + 120
        return x0, self.yt + 120

    def row_box(self, res, r):
        x0, y0 = self.geom()
        w = tw(res, r["text"], r["size"], r.get("font", "fig"), 0.0)
        cx_ = x0 + self.w / 2
        yb = y0 + r["y"]
        return cx_ - w / 2, yb - cap_h(res, r.get("font", "fig"), r["size"]), cx_ + w / 2, yb + 20

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        a = self.fade(t)
        u = min(1.0, (t - self.t_in) / 0.3)
        ang = -14 * (1 - ease_out_back(u)) + swing(t, self.t_in, 3.0)
        x0, y0 = self.geom()
        c.save()
        c.translate(self.xp, self.yt); c.rotate(ang); c.translate(-self.xp, -self.yt)
        c.drawLine(self.xp - 20, self.yt, x0 + 40, y0 + 60, paint((236, 236, 230), a, stroke=16))
        c.drawRRect(rrect(x0 + 24, y0 + 34, x0 + self.w + 24, y0 + self.h + 34, 40), paint((0, 0, 0), 0.5 * a, blur=26))
        c.drawRRect(rrect(x0, y0, x0 + self.w, y0 + self.h, 40), paint(REDTAG, a))
        c.drawRRect(rrect(x0 + 30, y0 + 30, x0 + self.w - 30, y0 + self.h - 30, 26), paint(CREAM, 0.85 * a, stroke=10))
        c.drawCircle(x0 + 80, y0 + 80, 28, paint((60, 10, 10), a))
        for r in self.rows:
            if r.get("t", -1) > 0 and t < r["t"]:
                continue
            k = 1.0
            sc = 1.0
            if r.get("t", -1) > self.t_in + 0.05 and t < r["t"] + 0.14:
                v = (t - r["t"]) / 0.14
                sc, k = 1.3 - 0.3 * v, min(1.0, v * 2)
            cx_ = x0 + self.w / 2
            yb = y0 + r["y"]
            c.save(); c.translate(cx_, yb - r["size"] * 0.35); c.scale(sc, sc); c.translate(-cx_, -(yb - r["size"] * 0.35))
            dtext(c, res, r["text"], cx_, yb, r["size"], r.get("font", "fig"), paint(r.get("rgb", CREAM), a * k), 0.0, "center")
            c.restore()
        c.restore()


class Parcels(It):
    """735 small store parcels on bay C's top shelf, one per U.S. store; a wave of red CLOSED stamps from t0."""
    z = 5

    def __init__(self, x0, y_floor, n, cols, t0, wave=0.9, seed=9):
        super().__init__(-5.0, None, None, True)
        self.x0, self.yf, self.n, self.cols, self.t0, self.wave = x0, y_floor, n, cols, t0, wave
        self.rows = int(math.ceil(n / cols))
        self.pw, self.ph, self.gx, self.gy = 92.0, 66.0, 10.0, 8.0
        rng = np.random.default_rng(seed)
        self.tone = rng.uniform(0.82, 1.08, n)
        self.lab = rng.uniform(0.25, 0.6, n)
        self.order = []
        for i in range(n):
            r, col = divmod(i, cols)
            self.order.append(t0 + wave * ((col / cols) * 0.7 + ((self.rows - 1 - r) / self.rows) * 0.3) + rng.uniform(0, 0.06))
        self._pic = None

    def rect(self, i):
        r, col = divmod(i, self.cols)
        x = self.x0 + col * (self.pw + self.gx)
        yb = self.yf - r * (self.ph + self.gy)
        return x, yb - self.ph, x + self.pw, yb

    def box(self):
        x0, _, _, y1 = self.rect(0)
        _, y0, x1, _ = self.rect(self.n - 1)
        top = self.yf - self.rows * (self.ph + self.gy)
        return x0, top, self.x0 + self.cols * (self.pw + self.gx), y1

    def bounds(self, res):
        x0, y0, x1, y1 = self.box()
        return skia.Rect.MakeLTRB(x0 - 50, y0 - 50, x1 + 50, y1 + 50)

    def cues(self):
        return [("ticks", self.t0, 0.14, {}), ("stamp", self.t0 + self.wave * 0.5, 0.18, {})]

    def base(self):
        if self._pic is None:
            rec = skia.PictureRecorder()
            x0, y0, x1, y1 = self.box()
            c = rec.beginRecording(skia.Rect.MakeLTRB(x0 - 60, y0 - 60, x1 + 60, y1 + 60))
            for i in range(self.n):
                l, tp, r, b = self.rect(i)
                k = self.tone[i]
                c.drawRect(skia.Rect.MakeLTRB(l + 5, tp + 6, r + 7, b + 3), paint((0, 0, 0), 0.35))
                c.drawRect(skia.Rect.MakeLTRB(l, tp, r, b), paint((int(176 * k), int(136 * k), int(90 * k))))
                c.drawRect(skia.Rect.MakeLTRB(l, tp, r, tp + 6), paint((226, 190, 140), 0.5))
                c.drawRect(skia.Rect.MakeLTRB(l + 12, tp + 14, l + 12 + (r - l) * self.lab[i], tp + 34), paint((236, 232, 222), 0.85))
                c.drawLine(l + (r - l) * 0.5, tp, l + (r - l) * 0.5, b, paint((120, 86, 50), 0.5, stroke=3))
                c.drawRect(skia.Rect.MakeLTRB(l, tp, r, b), paint((70, 46, 22), 0.6, stroke=2))
            self._pic = rec.finishRecordingAsPicture()
        return self._pic

    def draw(self, c, res, t):
        c.drawPicture(self.base())
        if t < self.t0:
            return
        sp = paint(RED, 0.9)
        sp2 = paint((255, 255, 255), 0.85)
        for i in range(self.n):
            ti = self.order[i]
            if t < ti:
                continue
            u = min(1.0, (t - ti) / 0.12)
            l, tp, r, b = self.rect(i)
            cx_, cy_ = (l + r) / 2, (tp + b) / 2
            s = 1.4 - 0.4 * u
            hw, hh = (r - l) * 0.34 * s, (b - tp) * 0.3 * s
            c.drawRect(skia.Rect.MakeLTRB(cx_ - hw, cy_ - hh, cx_ + hw, cy_ + hh), paint(RED, 0.9 * u))
            c.drawRect(skia.Rect.MakeLTRB(cx_ - hw * 0.7, cy_ - 5, cx_ + hw * 0.7, cy_ + 5), paint((255, 255, 255), 0.85 * u))
        _ = sp, sp2


# ------------------------------------------------------------------ frame furniture
class Band(Item):
    """Frame furniture. Bottom (top=False): from y down, the stockroom wall in deep shadow (world-anchored block
    texture with a soft upper edge), so the captions and the fixed line sit on the same room and nothing of the scene
    shows through. Top (top=True): a dark fade from the top edge to y (the player's icons)."""
    z = 95

    def __init__(self, y, top, rgb=(9, 8, 8), soft=0.022, tint=44):
        super().__init__(-5.0, None, None, False)
        self.y, self.top, self.rgb, self.soft, self.tint = y, top, rgb, soft, tint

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
        c.drawRect(r, paint(self.rgb, 1.0))
        c.save(); c.clipRect(r); c.setMatrix(m)
        tile_rect(c, tex(res, "wall", 1040), res.view, BOARD.WALL_W, 0, 0, tinted((self.tint, self.tint * 0.96, self.tint * 0.9)))
        c.restore()
        if not self.top:
            c.drawRect(r, lin(0, y0, 0, H, [(0, 0, 0, 30), (0, 0, 0, 0), (0, 0, 0, 140)], [0.0, 0.3, 1.0]))
        mk = lin(0, y0, 0, y1, [(0, 0, 0, 0), (0, 0, 0, 255)])
        mk.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(skia.Rect.MakeLTRB(0, min(y0, y1), W, max(y0, y1)), mk)
        c.restore()
        c.restore()


class Disclaimer(Item):
    """The fixed line just under the scene, all film long."""
    z = 97

    def __init__(self, text, frac_y=0.692, size_frac=0.0158):
        super().__init__(-5.0, None, None, False)
        self.text, self.fy, self.fs = text, frac_y, size_frac

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, H = size.width(), size.height()
        c.save(); c.resetMatrix()
        fs = min(H * self.fs, fit(res, self.text, 0.78 * W, "note", 0.03))
        x, y = 0.465 * W, H * self.fy
        dtext(c, res, self.text, x, y, fs, "note", paint((0, 0, 0), 0.85, blur=fs * 0.25), 0.03, "center")
        dtext(c, res, self.text, x, y, fs, "note", paint((222, 214, 198), 0.92), 0.03, "center")
        c.restore()


# ------------------------------------------------------------------ build
def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    BOARD.make()
    look = dict(board="wall.png", bg=BG, grade=(1.03, 1.0, 0.96), grain=0.02, glow=0.26, vignette=0.6, curve=0.18, dim=DIM)
    film = Film(dur, fps=30, look=look)
    kit.use_look("night")
    film.fade_in, film.fade_out = 0.0, 0.0                       # the last frame IS the first frame
    film.room_tone = [[0, dur]]
    add = film.add
    res = doc.res()
    film._frames = []

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.3, zmax=1.6, radius=None, anchor="center", left=None):
        """Camera key that frames the world box x0..x1, y0..y1 between LEFT_F..RIGHT_F and TOP_F..BOT_F."""
        zw, zh = (RIGHT_F - LEFT_F) * FW / (x1 - x0), (BOT_F - TOP_F) * FH / (y1 - y0)
        z = min(zmax, zw, zh) * k
        film._frames.append((round(t, 2), round(zw, 3), round(zh, 3)))
        cx = (x0 + x1) / 2 + (0.5 - (LEFT_F + RIGHT_F) / 2) * FW / z
        cy = (y0 + y1) / 2 + (0.5 - (TOP_F + BOT_F) / 2) * FH / z
        if left is not None:
            cx = left + 0.5 * FW / z
        if anchor == "bottom":
            cy = y1 + (0.5 - BOT_F) * FH / z
        elif anchor == "top":
            cy = y0 + (0.5 - TOP_F) * FH / z
        film.cam(t, cx, cy, z, rot)
        lx, ly = light or ((x0 + x1) / 2, (y0 + y1) / 2)
        film.focus(t, lx, ly, radius or 0.62 * FH / z, strength)
        return z

    world = World()
    film.items[film.items.index(film.board)] = world
    film.board = world

    # ============================================================ racking
    aL, aR = interior(XA)
    bL, bR = interior(XB)
    cL, cR = interior(XC)

    def crate_x(col):
        return bL + (bR - bL - (K_PER_ROW * KW + (K_PER_ROW - 1) * KGX)) / 2 + col * (KW + KGX)

    # crate timeline: B1 holds the 23 crates from before; B2 (24) and B3 (8 + 4) land on line 4; 11 of B3's lift on line 7
    t_land0 = W(4, "borrowed") - 0.25
    t_land1 = W(4, "itself") + 0.15
    rows_new = [(B2, 0, 8), (B2, 1, 8), (B2, 2, 8), (B3, 0, 8), (B3, 1, 4)]
    land_t = [t_land0 + (t_land1 - t_land0) * i / (len(rows_new) - 1) for i in range(len(rows_new))]
    t_lift = W(7, "twenty") - 0.05
    slots = []
    for r in range(K_ROWS):
        for col in range(K_PER_ROW):
            if r * K_PER_ROW + col >= F.CRATES_BEFORE:
                continue
            slots.append((crate_x(col), B1 - r * (KH + KGY), -5.0, None))
    lifted = 0
    for (yb, r, n), tl in zip(rows_new, land_t):
        for col in range(n):
            to = None
            if yb == B3 and not (r == 0 and col == 0):
                to = t_lift + 0.05 * lifted
                lifted += 1
            slots.append((crate_x(col), yb - r * (KH + KGY), tl + 0.012 * col, to))
    n_after = len(slots)
    n_fy16 = n_after - lifted
    assert n_after == F.CRATES_AFTER and n_fy16 == F.CRATES_FY16 and lifted == 11, (n_after, n_fy16, lifted)

    t_jolt = W(8, "Chapter") - 0.02

    def load_on(level_y, t):
        n = 0
        for (x, yb, ti, to) in slots:
            if abs(yb - level_y) < 1 or (level_y - KH * 3 < yb <= level_y and abs((level_y - yb) % (KH + KGY)) < 1):
                if t >= ti + 0.25 and (to is None or t < to + 0.2):
                    n += 1
        return n

    def level_of(yb):
        for ly in (B1, B2, B3):
            if ly - 3 * (KH + KGY) < yb <= ly + 1:
                return ly
        return B1

    def sag_amount(level_y, t):
        n = load_on(level_y, t)
        s = SAG_MAX * n / 24.0
        if t >= t_jolt and n > 0:
            u = t - t_jolt
            s += 36 * min(1.0, u / 0.12) + 14 * math.exp(-5 * u) * math.sin(u * 30)
        return s

    def crate_sag(t, xc, yb):
        ly = level_of(yb)
        return sag_amount(ly, t) * math.sin(math.pi * (xc - bL) / (bR - bL))

    def beam_sag_fn(level_y):
        return lambda t: sag_amount(level_y, t)

    posts = [(XA[0], A3 - 40), (XA[1], A3 - 40), (XB[0], B4 - 40), (XB[1], B4 - 40), (XC[0], C4 - 40), (XC[1], C4 - 40)]
    beams = [(XA[0], XA[1], A1, None), (XA[0], XA[1], A2, None), (XA[0], XA[1], A3, None),
             (XB[0], XB[1], B1, beam_sag_fn(B1)), (XB[0], XB[1], B2, beam_sag_fn(B2)), (XB[0], XB[1], B3, beam_sag_fn(B3)),
             (XB[0], XB[1], B4, None),
             (XC[0], XC[1], C1, None), (XC[0], XC[1], C2, None), (XC[0], XC[1], C3, None), (XC[0], XC[1], C4, None)]
    rec = [(aL, A3 + BH, aR, A2), (aL, A2 + BH, aR, A1), (aL, A1 + BH, aR, 0),
           (bL, B4 + BH, bR, B3), (bL, B3 + BH, bR, B2), (bL, B2 + BH, bR, B1), (bL, B1 + BH, bR, 0),
           (cL, C4 + BH, cR, C3), (cL, C3 + BH, cR, C2), (cL, C2 + BH, cR, C1), (cL, C1 + BH, cR, 0)]
    rack = add(Rack(posts, beams, rec))
    add(Recess(rack))

    def crow_x0(xl, xr):
        return xl + (xr - xl - (PER_ROW * CW + (PER_ROW - 1) * CGX)) / 2

    # ============================================================ bay A: the year's money (fiscal 2016)
    xa0 = crow_x0(aL, aR)
    t_glint = W(2, "four") - 0.08
    prof = add(Cartons(xa0, A2, F.OP_CARTONS, seed=11, glint=(W(1, "four") - 0.1, 0.7)))
    intr = add(Cartons(xa0, A1, F.INT16_CARTONS, strap=-5.0, seed=12, glint=(t_glint, 0.7)))
    add(Cartons(xa0, 0.0, 36, seed=13))                                     # floor stock (under the band)
    sw = aR - aL - 60
    sA2 = add(Sign(0.0, A3 + BH + 30, sw, SIGN_H, [
        dict(text="OPERATING PROFIT", x=150, y=250, size=230, font="fig", rgb=INK),
        dict(text=F.FY16_TXT, x=150, y=470, size=170, font="note", rgb=MUTE),
        dict(text=F.OP_TXT, x=sw - 150, y=440, size=400, font="fig", rgb=INK, align="right")],
        kind="white", anchor=A3 + BH * 0.55, chains=True))
    sA1 = add(Sign(0.0, A2 + BH + 30, sw, SIGN_H, [
        dict(text="INTEREST", x=150, y=250, size=230, font="fig", rgb=RED),
        dict(text="TO THE LENDERS", x=150, y=470, size=170, font="note", rgb=MUTE),
        dict(text=F.INT16_TXT, x=sw - 150, y=440, size=400, font="fig", rgb=RED, align="right")],
        kind="white", anchor=A2 + BH * 0.55, chains=True))
    head_h = 1260.0
    head_y = A3 - 140 - head_h
    sHead = add(Sign(0.0, head_y, sw, head_h, [
        dict(text=F.HEAD1_TXT, x=sw / 2, y=420, size=330, font="fig", rgb=INK, align="center", track=0.02),
        dict(text=F.HEAD2_TXT, x=sw / 2, y=900, size=520, font="fig", rgb=RED, align="center", track=0.01),
        dict(text=F.CARTON_TXT, x=sw / 2, y=1135, size=172, font="note", rgb=MUTE, align="center", track=0.04)],
        kind="white", anchor=head_y - 2000, chains=True))
    add(Lamp(0.0, head_y - 1200))

    # ============================================================ the wall between A and B: photo, SOLD tag
    t_sold = L(3) + 0.12
    ph1 = add(TapedPhoto("P01", G1X + 60, -5650, 2700, rot=-1.2, crop=(0.33, 0.0, 1.0, 0.86)))
    tag = add(SoldTag(G1X + 20, -4650, 1900, 2350, [
        dict(text="SOLD", y=640, size=440, font="fig", rgb=RED, t=t_sold, rot=-5, box=True, big=True),
        dict(text=F.DEAL_DATE_TXT, y=1000, size=200, font="note", rgb=INK, t=W(3, "twenty") - 0.03),
        dict(text=F.BUYERS[0], y=1290, size=230, font="fig", rgb=INK, t=W(3, "Bain") - 0.03),
        dict(text=F.BUYERS[1], y=1560, size=230, font="fig", rgb=INK, t=W(3, "KKR") - 0.03),
        dict(text=F.BUYERS[2], y=1830, size=230, font="fig", rgb=INK, t=W(3, "Vornado") - 0.03)],
        dict(label="PRICE", lsize=190, text=F.DEAL_TXT, size=330, y=2190, t=W(3, "six") - 0.05)))

    # ============================================================ bay B: the company's own racking, its debt
    t_bay = L(4) - 0.45
    old_box = (crate_x(0) - 30, B1 - 3 * KH - 2 * KGY - 30, crate_x(7) + KW + 30, B1 + 20)
    all_box = (crate_x(0) - 30, B3 - 2 * KH - KGY - 30, crate_x(7) + KW + 30, B1 + 20)
    t23, t59 = W(5, "two") - 0.04, W(5, "nearly") + 0.05
    t48 = W(7, "four") - 0.04
    add(Outline(old_box, t23, t59 - 0.05))
    add(Outline(all_box, t59, E(5) + 0.2))
    # toy stock on B2 / B3 before the crates: pushed back as each crate lands
    gone2, gone3 = {}, {}
    xb0 = crow_x0(bL, bR)
    for (x, yb, ti, to) in slots:
        if ti <= 0:
            continue
        for (gd, ly, nrows) in ((gone2, B2, 4), (gone3, B3, 4)):
            if level_of(yb) != ly:
                continue
            for i, (cx_, cyb, cw_) in enumerate(carton_slots(xb0, ly, PER_ROW * nrows)):
                if cx_ < x + KW and cx_ + cw_ > x and cyb - CH < yb and cyb > yb - KH:
                    gd[i] = min(gd.get(i, 99.0), ti - 0.05)
    t_clear = land_t[-1] + 0.3
    for i in range(PER_ROW * 4):
        gone2.setdefault(i, t_clear)
        gone3.setdefault(i, t_clear)
    add(Cartons(xb0, B2, PER_ROW * 4, seed=21, gone=gone2, sag=lambda t, x: crate_sag(t, x, B2)))
    add(Cartons(xb0, B3, PER_ROW * 4, seed=22, gone=gone3, sag=lambda t, x: crate_sag(t, x, B3)))
    add(Cartons(xb0, 0.0, 36, seed=23))
    crates = add(Crates(slots, crate_sag))
    bw_ = bR - bL - 60
    hb_h = 1380.0
    hb_y = B4 - 170 - hb_h
    sB = add(Sign((bL + bR) / 2, hb_y, bw_, hb_h, [
        dict(text=F.NAME_TXT, x=bw_ / 2, y=330, size=260, font="fig", rgb=INK, align="center", track=0.03),
        dict(text="DEBT", x=150, y=980, size=520, font="fig", rgb=RED),
        dict(text=F.DEBT_BEFORE_DATE_TXT, x=bw_ - 150, y=610, size=200, font="note", rgb=MUTE, align="right", t=t23, out=t59 - 0.12, flash=False, sound=None),
        dict(text=F.DEBT_AFTER_DATE_TXT, x=bw_ - 150, y=610, size=200, font="note", rgb=MUTE, align="right", t=t59, out=t48 - 0.12, flash=False, sound=None),
        dict(text=F.DEBT16_DATE_TXT + " · STILL OWED", x=bw_ - 150, y=610, size=200, font="note", rgb=MUTE, align="right", t=t48, flash=False, sound=None),
        dict(text=F.DEBT_BEFORE_TXT, x=bw_ - 150, y=1000, size=440, font="fig", rgb=INK, align="right", t=t23, out=t59 - 0.12, slot=(1100, 360)),
        dict(text=F.DEBT_AFTER_TXT, x=bw_ - 150, y=1000, size=440, font="fig", rgb=RED, align="right", t=t59, out=t48 - 0.12),
        dict(text=F.DEBT16_TXT, x=bw_ - 150, y=1000, size=440, font="fig", rgb=RED, align="right", t=t48),
        dict(text=F.CRATE_TXT, x=bw_ / 2, y=1262, size=172, font="note", rgb=MUTE, align="center", track=0.04)],
        kind="white", t_in=t_bay, anchor=hb_y - 2600, glow=(W(10, "debt") - 0.05, E(11) - 0.3)))
    lbo = add(Sign((bL + bR) / 2, B4 + BH + 40, 2400, 330, [
        dict(text="LEVERAGED BUYOUT", x=1200, y=245, size=210, font="fig", rgb=INK, align="center", track=0.04)],
        kind="yellow", t_in=L(4) + 0.05, anchor=None, chains=False, t_out=E(5) + 0.1))
    add(Lamp((bL + bR) / 2, hb_y - 1150, flick=[(t_jolt + 0.02, t_jolt + 0.55)], dim_after=(t_jolt + 0.55, 0.7)))

    # ============================================================ bay C: interest 2004 / 2005, the 735 stores
    xc0 = crow_x0(cL, cR)
    t_tri = W(6, "tripled") - 0.05
    t394 = W(6, "three") - 0.04
    n05 = len(carton_slots(xc0, C1, F.INT05_CARTONS))
    fill = [t_tri + 0.04 + (t394 - 0.1 - t_tri) * (i / max(1, n05 - 1)) ** 0.9 for i in range(n05)]
    c04 = add(Cartons(xc0, C2, F.INT04_CARTONS, strap=-5.0, seed=31))
    c05 = add(Cartons(xc0, C1, F.INT05_CARTONS, strap=-5.0, seed=32, times=fill))
    film.cue("ticks", t_tri + 0.05, 0.12)
    add(Cartons(xc0, 0.0, 36, seed=33))
    sC2 = add(Sign((cL + cR) / 2, C3 + BH + 30, cR - cL - 60, SIGN_H, [
        dict(text="INTEREST", x=150, y=250, size=230, font="fig", rgb=RED),
        dict(text=F.FY04_TXT, x=150, y=470, size=170, font="note", rgb=MUTE),
        dict(text=F.INT04_TXT, x=cR - cL - 60 - 150, y=440, size=400, font="fig", rgb=RED, align="right")],
        kind="white", t_in=L(6) - 0.5, anchor=C3 + BH * 0.55, sound=None))
    sC1 = add(Sign((cL + cR) / 2, C2 + BH + 30, cR - cL - 60, SIGN_H, [
        dict(text="INTEREST", x=150, y=250, size=230, font="fig", rgb=RED),
        dict(text=F.FY05_TXT, x=150, y=470, size=170, font="note", rgb=MUTE),
        dict(text=F.TRIPLE_TXT, x=1500, y=430, size=330, font="fig", rgb=RED_D, t=t_tri + 0.08, sound="stamp", gain=0.2),
        dict(text=F.INT05_TXT, x=cR - cL - 60 - 150, y=440, size=400, font="fig", rgb=RED, align="right", t=t394, slot=(1000, 320))],
        kind="white", t_in=L(6) - 0.4, anchor=C2 + BH * 0.55, sound=None))
    t735 = W(9, "seven") - 0.04
    parc = add(Parcels(cL + (cR - cL - 35 * 102 + 10) / 2, C3, F.US_STORES_CLOSED, 35, t735))
    sC3 = add(Sign((cL + cR) / 2, C4 + BH + 30, cR - cL - 60, SIGN_H, [
        dict(text=F.STORES_TXT, x=150, y=440, size=420, font="fig", rgb=RED, t=t735, slot=(760, 330)),
        dict(text="U.S. STORES TO CLOSE", x=cR - cL - 60 - 150, y=250, size=210, font="fig", rgb=INK, align="right"),
        dict(text=F.STORES_DATE_TXT, x=cR - cL - 60 - 150, y=465, size=170, font="note", rgb=MUTE, align="right")],
        kind="white", t_in=L(9) - 0.45, anchor=C4 + BH * 0.55, sound=None))
    ph2 = add(TapedPhoto("P02", (cL + cR) / 2 + 40, -8520, 2500, rot=1.3, t_in=L(9) - 0.4))
    add(Lamp((cL + cR) / 2, -10300))

    # ============================================================ line 8: Chapter 11
    rtag = add(RackTag(XB[0], -3600, 1500, 1080, [
        dict(text=F.YEARS_TXT, y=260, size=170, font="note", rgb=CREAM, t=W(8, "Twelve") - 0.05),
        dict(text=F.CH11_TXT, y=620, size=330, font="fig", rgb=CREAM, t=t_jolt),
        dict(text=F.CH11_DATE_TXT, y=900, size=210, font="fig", rgb=CREAM, t=t_jolt)], t_in=L(8) - 0.05))
    film.shake(t_jolt, 22, 0.45)
    film.cue("impact", t_jolt, 0.3)
    film.cue("boom", t_jolt + 0.02, 0.16)

    # ============================================================ line 10: the rivals; line 11: the lesson
    rv_y = hb_y - 300 - 820
    sR1 = add(Sign(bL + 820, rv_y, 1600, 820, [
        dict(text="BIG-BOX", x=800, y=360, size=270, font="fig", rgb=INK, align="center"),
        dict(text="RIVALS", x=800, y=680, size=270, font="fig", rgb=INK, align="center")],
        kind="white", t_in=W(10, "Big") - 0.12, anchor=rv_y - 2000))
    sR2 = add(Sign(bR - 820, rv_y, 1600, 820, [
        dict(text="ONLINE", x=800, y=360, size=270, font="fig", rgb=INK, align="center"),
        dict(text="RIVALS", x=800, y=680, size=270, font="fig", rgb=INK, align="center")],
        kind="white", t_in=W(10, "online") - 0.12, anchor=rv_y - 2000))
    les_w, les_h = 3000.0, 1380.0
    les_y = -9150.0
    sL = add(Sign(G1X, les_y, les_w, les_h, [
        dict(text="GOOD YEAR", x=180, y=360, size=300, font="fig", rgb=GREEN_D, t=L(11) + 0.05, flash=False, sound=None),
        dict(text="DEBT FEELS EASY", x=les_w - 180, y=350, size=200, font="note", rgb=MUTE, align="right", t=L(11) + 0.05, flash=False, sound=None),
        dict(text="BAD YEAR", x=180, y=960, size=380, font="fig", rgb=RED, t=W(11, "bad") - 0.05, slot=(1280, 330)),
        dict(text="CAN YOU", x=les_w - 180, y=800, size=240, font="fig", rgb=INK, align="right", t=W(11, "bad") + 0.05, flash=False, sound=None, slot=(1000, 200)),
        dict(text="STILL PAY?", x=les_w - 180, y=1060, size=240, font="fig", rgb=INK, align="right", t=W(11, "bad") + 0.05, flash=False, sound=None, slot=(1000, 200))],
        kind="white", t_in=L(11) - 0.35, anchor=les_y - 2000))
    add(Lamp(G1X, les_y - 900))

    # ============================================================ camera
    BXM, CXM = (bL + bR) / 2, (cL + cR) / 2
    boxH = (-1915.0, head_y - 80, 1915.0, A1 + 80)
    z0 = frame(0.0, *boxH, rot=-0.15, strength=0.2, light=(0.0, -3600), radius=0.72 * FH / 0.75)
    frame(W(1, "four") + 0.2, *boxH, rot=-0.1, k=1.012, strength=0.22, light=(0.0, -3900), radius=0.7 * FH / 0.75)
    frame(L(2) + 0.25, *boxH, rot=-0.05, k=1.025, strength=0.24, light=(0.0, -2400), radius=0.68 * FH / 0.75)
    frame(E(2) + 0.05, *boxH, rot=0.0, k=1.035, strength=0.24, light=(0.0, -2300), radius=0.68 * FH / 0.75)
    # line 3: the wall, the photo and the SOLD tag
    boxG = (G1X - 1500, -6600, G1X + 1500, tag.top + tag.h + 120)
    frame(L(3) + 0.35, *boxG, rot=0.15, strength=0.3, light=(G1X, -4600))
    frame(W(3, "Bain") + 0.1, *boxG, rot=0.1, k=1.01, strength=0.3, light=(G1X, tag.top + 1400))
    frame(W(3, "six") + 0.1, *boxG, rot=0.05, k=1.02, strength=0.3, light=(G1X, tag.top + 1900))
    frame(E(3) + 0.05, *boxG, rot=0.03, k=1.025, strength=0.3, light=(G1X, tag.top + 1800))
    # lines 4-5: bay B, the crates land; the brackets
    boxB = (XB[0] - 65, hb_y - 80, XB[1] + 65, B1 + 60)
    frame(L(4) + 0.35, *boxB, rot=-0.12, strength=0.28, light=(BXM, -3200))
    frame(land_t[-1] + 0.2, *boxB, rot=-0.08, k=1.01, strength=0.28, light=(BXM, -3400))
    frame(E(4) + 0.05, *boxB, rot=-0.05, k=1.015, strength=0.28, light=(BXM, -3000))
    frame(t23 + 0.1, *boxB, rot=-0.03, k=1.02, strength=0.28, light=(BXM, -2200))
    frame(t59 + 0.1, *boxB, rot=0.0, k=1.025, strength=0.26, light=(BXM, -3000))
    frame(E(5) + 0.02, *boxB, rot=0.02, k=1.028, strength=0.26, light=(BXM, -3200))
    # line 6: bay C, 2004 / 2005
    boxC = (XC[0] - 65, C3 + BH - 20, XC[1] + 65, C1 + 60)
    frame(L(6) + 0.3, *boxC, rot=0.12, strength=0.28, light=(CXM, -3400))
    frame(t394 + 0.1, *boxC, rot=0.08, k=1.012, strength=0.28, light=(CXM, -2400))
    frame(E(6) + 0.05, *boxC, rot=0.05, k=1.02, strength=0.28, light=(CXM, -2300))
    # line 7: back to bay B, the top row lifts away, 48 remain
    frame(L(7) + 0.3, *boxB, rot=-0.1, strength=0.28, light=(BXM, -3600))
    frame(t48 + 0.1, *boxB, rot=-0.06, k=1.012, strength=0.28, light=(BXM, -5600))
    frame(E(7) + 0.05, *boxB, rot=-0.04, k=1.02, strength=0.28, light=(BXM, -4000))
    # line 8: the tag and the beams giving
    box8 = (XB[0] - 65, -4500.0, XB[1] + 65, B1 + 60)
    frame(L(8) + 0.25, *box8, rot=0.1, strength=0.3, light=(BXM - 700, -3000))
    frame(t_jolt + 0.15, *box8, rot=0.05, k=1.02, strength=0.32, light=(BXM - 700, -2900))
    frame(E(8) + 0.05, *box8, rot=0.03, k=1.03, strength=0.32, light=(BXM - 700, -2900))
    # line 9: bay C's top shelf, the parcels and the photo
    boxC9 = (XC[0] - 65, ph2.y - 1080, XC[1] + 65, C3 + 60)
    frame(L(9) + 0.35, *boxC9, rot=-0.1, strength=0.28, light=(CXM, -6200))
    frame(t735 + 0.15, *boxC9, rot=-0.06, k=1.012, strength=0.28, light=(CXM, -5800))
    frame(E(9) + 0.05, *boxC9, rot=-0.04, k=1.02, strength=0.28, light=(CXM, -6000))
    # line 10: the rival signs over bay B, the DEBT sign lights
    boxR = (XB[0] - 65, rv_y - 80, XB[1] + 65, hb_y + hb_h + 80)
    frame(L(10) + 0.3, *boxR, rot=0.1, strength=0.28, light=(BXM, rv_y + 400))
    frame(W(10, "debt") + 0.1, *boxR, rot=0.06, k=1.012, strength=0.28, light=(BXM, hb_y + 700))
    frame(E(10) + 0.05, *boxR, rot=0.04, k=1.02, strength=0.28, light=(BXM, hb_y + 600))
    # line 11: the lesson sign
    boxL = (G1X - les_w / 2 - 120, les_y - 100, G1X + les_w / 2 + 120, les_y + les_h + 120)
    frame(L(11) + 0.3, *boxL, rot=-0.1, strength=0.28, light=(G1X, les_y + 500), zmax=0.95, anchor="bottom")
    frame(W(11, "bad") + 0.1, *boxL, rot=-0.06, k=1.012, strength=0.28, light=(G1X, les_y + 1100), zmax=0.95, anchor="bottom")
    frame(E(11) + 0.02, *boxL, rot=-0.04, k=1.02, strength=0.28, light=(G1X, les_y + 1000), zmax=0.95, anchor="bottom")
    # line 12: the whole stockroom, then back onto the frame-0 key
    boxAll = (-2100.0, -10600.0, XC[1] + 200, 200.0)
    t_wide = W(12, "year") + 0.15
    frame(t_wide, *boxAll, rot=0.0, strength=0.1, light=(5600, -4500), radius=1.0 * FH / 0.17)

    hold0 = math.ceil((dur - 0.6) * 30) / 30
    t_A = hold0 - 0.06
    frame(t_A, *boxH, rot=-0.15, strength=0.2, light=(0.0, -3600), radius=0.72 * FH / 0.75)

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
    add(Disclaimer(F.DISCLAIMER_TXT))

    film.cue("shimmer", t_glint + 0.05, 0.12)
    film.cue("shimmer", W(1, "four") - 0.05, 0.1)
    film.cue("shimmer", t59 + 0.05, 0.1)
    film.cue("slide", t_lift, 0.14)
    film.cue("shimmer", W(10, "debt"), 0.12)
    auto = [c for c in film.all_cues() if c["type"] == "whoosh"]
    film.auto_whoosh = False
    for c in auto:
        film.cue("whoosh", max(0.0, c["t"] - 0.08), round(min(0.4, 0.55 * c["gain"]), 2))
    film._z0 = z0
    film._hits = dict(t0=0.0, l1=W(1, "four") + 0.6, l2=t_glint + 0.6, l3=W(3, "six") + 0.7, l4=land_t[-1] + 0.5,
                      l5a=t23 + 0.35, l5b=t59 + 0.4, l6=t394 + 0.4, l7=t48 + 0.45, l8=t_jolt + 0.6, l9=t735 + 1.1,
                      l10=W(10, "debt") + 0.4, l11=W(11, "bad") + 0.5, l12=t_wide + 0.1, end=dur - 0.2)
    film._timing_report = T.report()
    film._items = dict(prof=prof, intr=intr, sA2=sA2, sA1=sA1, sHead=sHead, ph1=ph1, tag=tag, sB=sB, lbo=lbo, crates=crates,
                       c04=c04, c05=c05, sC2=sC2, sC1=sC1, parc=parc, sC3=sC3, ph2=ph2, rtag=rtag, sR1=sR1, sR2=sR2, sL=sL)
    return film
