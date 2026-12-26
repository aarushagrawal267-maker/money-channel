"""150: BUFFETT'S COCA-COLA DIVIDEND: $1.3B IN, $704M A YEAR.  Vertical Short (1080x1920) on this film's own world,
THE PROPAGATION HOUSE AT NIGHT (make_board.py textures): a glasshouse seen from straight above, galvanised expanded-
metal benches over a dark damp concrete floor, black plug trays of peat, seedlings coming up, white plastic plant labels
written in grease pencil, a kraft seed packet printed in green and terracotta, and grow lights (a white-pink pool on
the main bench, a magenta haze over the rest of the house).

  TRUE SCALE  one tray cell = $1 million. The main bed of 25 x 52 = 1,300 cells is the $1.3 billion Berkshire paid for
              its Coca-Cola shares; one seedling = $1 million of dividend a year: 75 in 1994, 704 in 2022 (more than
              half the bed, past a grease-pencil line at 650). Line 9: the lights come on over 19 beds and a part bed
              of 300 cells, 25,000 cells = the $25 billion the shares were worth at year-end 2022. Lines 10-11: a
              galvanised tray of the same 1,300 cells with Buffett's flat bond: 80 pale seedlings that never multiply.
  THE TYPE    Fraunces Black (the packet's printing, hero figures), Fraunces Bold (printed lines), Archivo Narrow Bold
              (labels, legends, stamps), Gochi Hand (grease pencil on the plant labels), Barlow Condensed (fixed
              lines). Every figure comes from facts.py; a figure appears whole on its spoken word, never rolling.
  Layout (x right, y down, world px):
      P   the seed packet (hook)           1, 2         (0, 0..3000)
      MB  the main bed + its bench margins 3-9, 12, 13  (0, 3300..7780; labels in x -3050..-1150 and 1150..2550)
      Q   Buffett's photo + his words      6            (-9000..-4450, 200..2900)
      G   19 more beds (dark until line 9) 9            (x -14200..0, y 3300..22800), the value sign above them
      BD  the bond tray + its card         10, 11, 12   (3700, 300..7780)
Camera: P+MB (frame 0) -> P -> MB top -> MB -> MB top rows (close) -> MB -> Q -> MB -> MB -> the whole house ->
BD card -> BD tray -> MB+BD -> wide -> the frame-0 key; the last 0.6 s hold it frame by frame (handheld wobble
cancelled, as in films 128-149). Resting frames keep lettering between 7 % and 64 % of the height and 5 % and 88 % of
the width; Band redraws the empty bench below 65.5 % and a dark fade above 6.1 % (captions, fixed lines, icons).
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
from engine import (SAMPLING, Film, Item, ease_in_out, ease_out_back, ease_out_cubic, paint, partial_path,  # noqa: E402
                    ramp)

# ------------------------------------------------------------------ the look
BG = (5, 7, 8)                    # the house far from any lamp
DIM = (2, 3, 4)
KRAFT = (190, 150, 100)
INK = (30, 26, 22)                # packet black
GREEN_INK = (30, 98, 48)          # printed green on kraft
TERRA = (172, 68, 36)             # printed terracotta
CREAM = (246, 238, 216)
PLASTIC = (236, 236, 230)         # plant labels
GREASE = (24, 24, 26)             # grease pencil
GREASE_R = (196, 36, 32)
LEAF = (112, 214, 86)
LEAF_L = (176, 244, 124)
SAGE = (150, 168, 140)            # the bond's seedlings
STEEL = (168, 174, 180)
STEEL_D = (92, 98, 104)
GROW = (255, 222, 238)            # white-pink grow light
MAGENTA = (255, 70, 190)
WARM = (255, 196, 130)
GREY_T = (196, 200, 204)          # light type on the dark bench

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.08, 0.64        # a framed box sits between 8 % and 64 % of the height
LEFT_F, RIGHT_F = 0.06, 0.865    # ... and between 6 % and 86.5 % of the width

# ------------------------------------------------------------------ geography (world px, y down)
PC = 76.0                         # cell pitch
RIM = 55.0
TRAY_W = F.COLS * PC + 2 * RIM    # 3910
TRAY_H = F.ROWS * PC + 2 * RIM    # 2086
TY0 = 4000.0                      # top of the main bed's tray
MB_X = 0.0
ROW_P = TRAY_H + 500.0            # 2586: bed to bed, down a bench
BD_Y = TY0 + TRAY_H + 900.0       # the bond tray sits under the main bed (a wider gap: a frame can start in it)
COLS_X = [-11210.0, -6700.0]      # the two benches of the value beds, left of the main bench
PACK_Y, PACK_W, PACK_H = 1850.0, 4700.0, 3700.0
BENCH_TOP = -400.0
BENCH_BOT = BD_Y + 5 * ROW_P + TRAY_H + 300


def cell_xy(tx, ty0, i, cols=F.COLS):
    """Centre of cell i (reading order) of a tray centred at tx with its top at ty0."""
    r, c_ = divmod(i, cols)
    x0 = tx - cols * PC / 2
    return x0 + (c_ + 0.5) * PC, ty0 + RIM + (r + 0.5) * PC


def row_y(ty0, r):
    """y of the top of row r of a tray (r = rows: the bottom of the cells)."""
    return ty0 + RIM + r * PC


LOOP = None

# ------------------------------------------------------------------ helpers (as in films 120-149)
_CAP = {}


def cap_h(res, font, size):
    if font not in _CAP:
        f = res.font(font, 1000)
        _CAP[font] = -f.getPath(f.textToGlyphs("H")[0]).computeTightBounds().top() / 1000
    return _CAP[font] * size


def tw(res, text, size, font, track=0.0):
    f = res.font(font, size)
    return sum(f.getWidths(f.textToGlyphs(text))) + track * size * max(0, len(text) - 1)


def dtext(c, res, text, x, y, size, font, p, track=0.0, align="left"):
    total = tw(res, text, size, font, track)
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


def fit(res, text, width, font, track=0.0, cap=None):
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
    side = int(min(full, max(64, full * res.scale / 0.28)))
    return load_img(res, f"{name}_{side}", res.prep / f"{name}.png", side)


def tile_rect(c, img, rect, tw_, ox=0.0, oy=0.0, p=None, th_=None):
    """Cover rect with copies of img, each tw_ world px wide (drawImageRect tiles, never an image shader), edge to
    edge with antialiasing off (an overlap would draw a seam line on alpha textures)."""
    th_ = th_ or tw_ * img.height() / img.width()
    if p is None:
        p = skia.Paint()
    p.setAntiAlias(False)
    x0 = math.floor((rect.left() - ox) / tw_) * tw_ + ox
    y0 = math.floor((rect.top() - oy) / th_) * th_ + oy
    y = y0
    while y < rect.bottom():
        x = x0
        while x < rect.right():
            c.drawImageRect(img, skia.Rect.MakeXYWH(x, y, tw_, th_), SAMPLING, p)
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


def pop_scale(t, t0, dur=0.24, k=0.12):
    """A press-in: 1+k -> 1 with a small overshoot."""
    if t < t0:
        return 1.0 + k
    u = min(1.0, (t - t0) / dur)
    return 1.0 + k * (1 - ease_out_back(u, 2.2))


def bump(t, t0, rise=0.08, decay=0.7):
    """0 -> 1 at t0 + rise -> back to 0 over decay."""
    if t < t0:
        return 0.0
    if t < t0 + rise:
        return (t - t0) / rise
    return max(0.0, 1 - (t - t0 - rise) / decay)


def glow_at(t, lit, decay=0.9):
    """Light level from a lit list: a time = a flash (bump); a (t_on, t_off) pair = lit and held, then let go."""
    g = 0.0
    for e in lit:
        if isinstance(e, tuple):
            g = max(g, ramp(t, e[0], 0.12) * (1 - ramp(t, e[1], 0.4)))
        else:
            g = max(g, bump(t, e, 0.08, decay))
    return g


def level(t, windows, up=0.25, down=0.35):
    """0..1 from on/off windows [(t_on, t_off or None)]; a window with t_on <= -5 is on from the start."""
    k = 0.0
    for (a, b) in windows:
        on = 1.0 if a <= -5 else ramp(t, a, up)
        off = 0.0 if b is None else ramp(t, b, down)
        k = max(k, on * (1 - off))
    return k


def wobble_path(pts, amp, seed, step=60.0):
    """A hand-drawn polyline: points every `step` px along the segments, nudged sideways by a smooth wobble."""
    path = skia.Path()
    first = True
    k = 0
    for (xa, ya), (xb, yb) in zip(pts[:-1], pts[1:]):
        ln = math.hypot(xb - xa, yb - ya)
        n = max(2, int(ln / step))
        nx, ny = -(yb - ya) / max(1e-6, ln), (xb - xa) / max(1e-6, ln)
        for j in range(n + 1):
            u = j / n
            w = amp * (math.sin(k * 0.7 + seed) * 0.6 + math.sin(k * 1.9 + seed * 2.3) * 0.4)
            x, y = xa + (xb - xa) * u + nx * w, ya + (yb - ya) * u + ny * w
            if first:
                path.moveTo(x, y); first = False
            else:
                path.lineTo(x, y)
            k += 1
    return path


# ------------------------------------------------------------------ lettering styles
def _worn(c, res, text, x, y, s, font, rgb, a, align, track, wear, tex_scale, ox, oy, blur):
    w = tw(res, text, s, font, track)
    x0 = x - w / 2 if align == "center" else x - w if align == "right" else x
    r = skia.Rect.MakeLTRB(x0 - s * 0.15, y - s * 1.1, x0 + w + s * 0.15, y + s * 0.4)
    c.saveLayer(r, None)
    dtext(c, res, text, x, y, s, font, paint(rgb, a, blur=blur), track, align)
    p = skia.Paint(AntiAlias=True)
    p.setBlendMode(skia.BlendMode.kDstOut)
    p.setAlphaf(wear)
    tile_rect(c, tex(res, "ink", 1024), r, BOARD.INK_W * tex_scale, ox, oy, p)
    c.restore()


def print_style(c, res, text, x, y, s, font, rgb, a, align="left", track=0.0):
    """Printed on the packet or a card: crisp ink, a little worn."""
    if a <= 0.01:
        return
    _worn(c, res, text, x, y, s, font, rgb, 0.95 * a, align, track, 0.32, max(0.4, s / 900), 211.0, 57.0,
          max(0.4, s * 0.002))


def grease_style(c, res, text, x, y, s, font, rgb, a, align="left", track=0.0):
    """Grease pencil on white plastic: waxy, matt, grainy."""
    if a <= 0.01:
        return
    _worn(c, res, text, x, y, s, font, rgb, 0.93 * a, align, track, 0.42, max(0.22, s / 1600), 41.0, 87.0,
          max(0.5, s * 0.004))


def stamp_style(c, res, text, x, y, s, font, rgb, a, align="left", track=0.0):
    """Rubber stamp: the ink uneven and broken where it did not take."""
    if a <= 0.01:
        return
    _worn(c, res, text, x, y, s, font, rgb, 0.86 * a, align, track, 0.8, max(0.35, s / 700), 133.0, 71.0,
          max(0.8, s * 0.008))


def light_style(c, res, text, x, y, s, font, rgb, a, align="left", track=0.0):
    """Clean light type on the dark bench (sources, notes): a soft shadow under it."""
    if a <= 0.01:
        return
    dtext(c, res, text, x + s * 0.03, y + s * 0.05, s, font, paint((0, 0, 0), 0.7 * a, blur=s * 0.08), track, align)
    dtext(c, res, text, x, y, s, font, paint(rgb, 0.95 * a), track, align)


STYLES = {"print": print_style, "grease": grease_style, "stamp": stamp_style, "light": light_style}


# ------------------------------------------------------------------ items
class It(Item):
    """Item with an AWAY window: away = (t_leave, t_back) fades it out from t_leave and brings it back from t_back;
    dim = (t, k) multiplies it by k from t on."""
    away = None
    dim = None

    def fade(self, t):
        k = 1.0 if self.t_out is None else 1 - ramp(t, self.t_out, 0.3)
        if self.away:
            t0, t1 = self.away
            if t >= t0:
                k *= ramp(t, t1, 0.3) if (t1 is not None and t >= t1) else 1 - ramp(t, t0, 0.3)
        if self.dim:
            k *= 1 - (1 - self.dim[1]) * ramp(t, self.dim[0], 0.5)
        return k


class Card(It):
    """A flat thing lying on the bench: kind "kraft" (the seed packet: kraft paper, a glued flap, a printed double
    border, a terracotta header band), "white" (a white plastic plant label or bench sign; stake = "left" / "right"
    gives it a pointed end), "cream" (a printed card), "photo" (a print with a white border; img = prep path).
    (x, y) = centre. Slides into place over 0.35 s from `slide` (an offset) when t_in > 0; exit = (t, dx, dy) slides
    it away. Text and marks placed ON it (Txt, Stroke with on=card) share its position, rotation and slide."""
    z = 40

    def __init__(self, x, y, w, h, t_in=-5.0, rot=0.0, kind="white", slide=(0.0, 600.0), t_out=None, z=None, away=None,
                 dim=None, sound=True, gain=0.12, corner=None, stake=None, img=None, exit=None, band=None,
                 border=True, lit=None, flips=()):
        super().__init__(t_in, t_out, z, sound)
        self.flips = flips                                       # [(t0, dur)]: turns over (front <-> back)
        self.x, self.y, self.w, self.h, self.rot, self.kind = x, y, w, h, rot, kind
        self.slide, self.away, self.dim, self.gain, self.stake, self.img = slide, away, dim, gain, stake, img
        self.exit, self.band, self.border, self.lit = exit, band, border, lit
        self.corner = corner if corner is not None else {"kraft": 26, "white": 70, "cream": 30, "photo": 10}[kind]

    def offset(self, t):
        dx = dy = 0.0
        ka = 1.0
        if self.t_in > 0:
            u = ease_out_cubic(ramp(t, self.t_in, 0.35))
            dx, dy, ka = self.slide[0] * (1 - u), self.slide[1] * (1 - u), ramp(t, self.t_in, 0.12)
        if self.exit:
            te, ex, ey = self.exit
            u = ease_in_out(ramp(t, te, 0.45))
            dx, dy, ka = dx + ex * u, dy + ey * u, ka * (1 - ramp(t, te + 0.25, 0.2))
        return dx, dy, ka

    def side(self, t):
        """('front' | 'back', x scale) at t: each flip squeezes the card to an edge and opens it on the other side."""
        sd, sx = 0, 1.0
        for (t0, d) in self.flips:
            u = ramp(t, t0, d)
            if u >= 0.5:
                sd ^= 1
            if 0 < u < 1:
                sx = abs(math.cos(math.pi * ease_in_out(u)))
        return ("front", "back")[sd], max(0.015, sx)

    def apply(self, c, t):
        dx, dy, _ = self.offset(t)
        c.translate(self.x + dx, self.y + dy)
        if self.rot:
            c.rotate(self.rot)
        if self.flips:
            sx = self.side(t)[1]
            if sx < 0.999:
                c.scale(sx, 1.0)

    def xy(self, lx, ly):
        """World point of a local point (at rest)."""
        r = math.radians(self.rot)
        return (self.x + lx * math.cos(r) - ly * math.sin(r), self.y + lx * math.sin(r) + ly * math.cos(r))

    def box(self):
        hw, hh = self.w / 2 + (180 if self.stake else 0), self.h / 2
        pts = [self.xy(sx * hw, sy * hh) for sx in (-1, 1) for sy in (-1, 1)]
        return (min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts))

    def bounds(self, res):
        x0, y0, x1, y1 = self.box()
        m = 300 + abs(self.slide[0]) + abs(self.slide[1]) + (abs(self.exit[1]) + abs(self.exit[2]) if self.exit else 0)
        return skia.Rect.MakeLTRB(x0 - m, y0 - m, x1 + m, y1 + m)

    def cues(self):
        out = [("slide", self.t_in, self.gain, {})] if self.t_in > 0 else []
        if self.exit:
            out.append(("slide", self.exit[0], self.gain * 0.7, {}))
        for (t0, d) in self.flips:
            out.append(("whoosh", t0 + d * 0.3, 0.06, {}))
            out.append(("slide", t0 + d * 0.45, 0.1, {}))
        return out

    def alpha(self, t):
        return self.fade(t) * self.offset(t)[2]

    def shape(self):
        hw, hh = self.w / 2, self.h / 2
        if not self.stake:
            p = skia.Path()
            p.addRRect(rrect(-hw, -hh, hw, hh, self.corner))
            return p
        p = skia.Path()
        r = min(self.corner, hh)
        tip = min(hh * 1.3, 240.0)
        if self.stake == "left":
            p.moveTo(-hw - tip, 0); p.lineTo(-hw, -hh); p.lineTo(hw - r, -hh)
            p.quadTo(hw, -hh, hw, -hh + r); p.lineTo(hw, hh - r); p.quadTo(hw, hh, hw - r, hh); p.lineTo(-hw, hh)
        else:
            p.moveTo(hw + tip, 0); p.lineTo(hw, hh); p.lineTo(-hw + r, hh)
            p.quadTo(-hw, hh, -hw, hh - r); p.lineTo(-hw, -hh + r); p.quadTo(-hw, -hh, -hw + r, -hh); p.lineTo(hw, -hh)
        p.close()
        return p

    def draw(self, c, res, t):
        a = self.alpha(t)
        if a <= 0.01 or (self.t_in > 0 and t < self.t_in):
            return
        hw, hh = self.w / 2, self.h / 2
        c.save()
        self.apply(c, t)
        shp = self.shape()
        c.save(); c.translate(26, 48)
        c.drawPath(shp, paint((0, 0, 0), 0.7 * a, blur=60))
        c.restore()
        b = shp.computeTightBounds()
        c.saveLayer(b.makeOutset(10, 10), paint((255, 255, 255), a))
        c.clipPath(shp, skia.ClipOp.kIntersect, True)
        if self.kind == "kraft":
            tile_rect(c, tex(res, "kraft", 1024), b, BOARD.KRAFT_W, (self.x * 0.37) % BOARD.KRAFT_W,
                      (self.y * 0.29) % BOARD.KRAFT_W)
            c.drawRect(b, lin(0, -hh, 0, hh, [(255, 240, 210, 34), (0, 0, 0, 0), (60, 30, 0, 40)]))
            fl = -hh + 230                                       # the glued flap
            c.drawRect(skia.Rect.MakeLTRB(-hw, -hh, hw, fl), paint((120, 84, 44), 0.22))
            c.drawLine(-hw, fl, hw, fl, paint((70, 46, 20), 0.55, stroke=10))
            c.drawLine(-hw, fl + 12, hw, fl + 12, paint((255, 236, 200), 0.25, stroke=6))
            if self.border:
                for ins, st in ((95, 16), (130, 6)):
                    c.drawRRect(rrect(-hw + ins, fl + ins - 40, hw - ins, hh - ins, 14), paint(TERRA, 0.85, stroke=st))
            if self.band:
                y0b, y1b = self.band
                c.drawRRect(rrect(-hw + 170, y0b, hw - 170, y1b, 10), paint(TERRA, 0.93))
            c.drawRRect(rrect(-hw, -hh, hw, hh, self.corner), paint((90, 60, 25), 0.35, stroke=36, blur=24))
        elif self.kind == "white":
            c.drawRect(b, lin(-hw, -hh, hw, hh, [mix(PLASTIC, (255, 255, 255), 0.4), PLASTIC, shade(PLASTIC, 0.9)]))
            tile_rect(c, tex(res, "ink", 1024), b, 700.0, 37.0, 91.0, paint((120, 120, 120), 0.05))
            c.drawPath(shp, paint((150, 150, 150), 0.3, stroke=18, blur=10))
        elif self.kind == "cream":
            c.drawRect(b, lin(-hw, -hh, hw, hh, [mix(CREAM, (255, 255, 255), 0.3), CREAM, shade(CREAM, 0.92)]))
            tile_rect(c, tex(res, "kraft", 1024), b, BOARD.KRAFT_W, 113.0, 41.0, paint((255, 255, 255), 0.18))
            if self.border:
                c.drawRRect(rrect(-hw + 70, -hh + 70, hw - 70, hh - 70, 8), paint(GREEN_INK, 0.7, stroke=10))
            c.drawRRect(rrect(-hw, -hh, hw, hh, self.corner), paint((120, 100, 70), 0.25, stroke=30, blur=20))
        elif self.kind == "photo":
            c.drawRect(b, paint((244, 242, 236), 1.0))
            if self.img:
                im = load_img(res, "photo_" + self.img, res.prep / "photos" / self.img, 1400)
                bw = 70
                ir = skia.Rect.MakeLTRB(-hw + bw, -hh + bw, hw - bw, hh - bw * 3.2)
                iw, ih = im.width(), im.height()
                s = max(ir.width() / iw, ir.height() / ih)
                sw, sh = ir.width() / s, ir.height() / s
                src = skia.Rect.MakeXYWH((iw - sw) / 2, (ih - sh) * 0.2, sw, sh)
                c.drawImageRect(im, src, ir, SAMPLING, None, skia.Canvas.kStrict_SrcRectConstraint)
                c.drawRect(ir, paint((0, 0, 0), 0.25, stroke=6))
        c.restore()
        if self.lit:
            g = glow_at(t, self.lit)
            if g > 0.01:
                add_glow(c, 0, 0, max(hw, hh) * 1.2, WARM, 0.12 * g)
        c.restore()


class Txt(It):
    """Lettering. With on=card, (x, y) are local to the card's centre (y = baseline) and the text moves with it.
    style print (rises in), stamp (thumped in whole), grease (written on left to right), light (rises in). A figure is
    never written on part by part: any text with a digit lands whole (pressed in). A figure may wait as a placeholder
    `ph` from t_in until t_land, when it is knocked out and the figure pressed in. pulse: emphasis bumps."""
    z = 70

    def __init__(self, text, x, y, size, font="label", rgb=INK, t_in=-5.0, align="left", style="print", on=None,
                 t_land=None, ph=None, max_w=None, t_out=None, track=0.0, write=None, pulse=(), lit=(),
                 lit_rgb=None, sound=True, gain=0.1, rot=0.0, z=None, away=None, dim=None, border=None, ph_rgb=None,
                 side="front"):
        super().__init__(t_in, t_out, z, sound)
        self.side = side
        self.text, self.x, self.y, self.size, self.font, self.rgb = text, x, y, size, font, rgb
        self.align, self.style, self.on, self.t_land, self.ph = align, style, on, t_land, ph
        self.max_w, self.track, self.pulse, self.lit, self.gain, self.rot = max_w, track, pulse, lit, gain, rot
        self.lit_rgb = lit_rgb or LEAF_L
        self.away, self.dim, self.border, self.ph_rgb = away, dim, border, ph_rgb or rgb
        if write is None:
            write = 0.4 if style == "grease" else 0.0
        self.write = write

    def has_fig(self, s):
        return any(ch.isdigit() for ch in s)

    def sz(self, res):
        if self.max_w:
            w = max(tw(res, s, 1000, self.font, self.track) for s in ([self.text] + ([self.ph] if self.ph else [])))
            return min(self.size, self.max_w / max(1e-6, w) * 1000)
        return self.size

    def lbox(self, res, text=None):
        """Local box (x0, y0, x1, y1) of the text (no rotation)."""
        text = text or self.text
        s = self.sz(res)
        w = tw(res, text, s, self.font, self.track)
        x0 = self.x - (w / 2 if self.align == "center" else w if self.align == "right" else 0)
        top = cap_h(res, self.font, s) * 1.08
        desc = 0.24 if any(ch in text for ch in "gjpqy,()$") else 0.06
        return x0, self.y - top, x0 + w, self.y + s * desc

    def wbox(self, res, text=None):
        """World box (axis aligned) at rest."""
        x0, y0, x1, y1 = self.lbox(res, text)
        pts = [(x0, y0), (x1, y0), (x0, y1), (x1, y1)]
        if self.rot:
            cx_, cy_ = self.x, self.y
            r = math.radians(self.rot)
            pts = [(cx_ + (px - cx_) * math.cos(r) - (py - cy_) * math.sin(r),
                    cy_ + (px - cx_) * math.sin(r) + (py - cy_) * math.cos(r)) for px, py in pts]
        if self.on is not None:
            pts = [self.on.xy(px, py) for px, py in pts]
        return (min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts))

    def bounds(self, res):
        x0, y0, x1, y1 = self.wbox(res)
        m = 700
        if self.on is not None:
            m += abs(self.on.slide[0]) + abs(self.on.slide[1])
            if self.on.exit:
                m += abs(self.on.exit[1]) + abs(self.on.exit[2])
        return skia.Rect.MakeLTRB(x0 - m, y0 - m, x1 + m, y1 + m)

    def cues(self):
        if self.t_land is not None and self.t_land > 0:
            return [("stamp" if self.style == "stamp" else "pop", self.t_land, self.gain + 0.08, {})]
        if self.t_in <= 0:
            return []
        if self.style == "stamp":
            return [("stamp", self.t_in, self.gain + 0.06, {})]
        if self.style == "grease":
            return [("marker", self.t_in, self.gain, {})]
        return [("pop", self.t_in, self.gain * 0.7, {})]

    def state(self, t):
        """(text, rgb, t_swap) shown at t, or None."""
        if self.t_land is None:
            return self.text, self.rgb, None
        if t < self.t_land:
            return (self.ph, self.ph_rgb, None) if self.ph else None
        return self.text, self.rgb, self.t_land

    def visible_at(self, t):
        if self.t_in > 0 and t < self.t_in:
            return False
        if self.on is not None and self.on.alpha(t) <= 0.01:
            return False
        if self.on is not None and self.on.flips and self.on.side(t)[0] != self.side:
            return False
        return self.fade(t) > 0.01 and self.state(t) is not None

    def draw(self, c, res, t):
        a = self.fade(t)
        if self.on is not None:
            a *= self.on.alpha(t)
            if self.on.flips and self.on.side(t)[0] != self.side:
                return
        if a <= 0.01 or (self.t_in > 0 and t < self.t_in):
            return
        st = self.state(t)
        if st is None:
            return
        text, rgb, swap = st
        g = glow_at(t, self.lit)
        s = self.sz(res)
        x0, y0, x1, y1 = self.lbox(res, text)
        cx_, cy_ = (x0 + x1) / 2, (y0 + y1) / 2
        c.save()
        if self.on is not None:
            self.on.apply(c, t)
        if self.rot:
            c.translate(self.x, self.y); c.rotate(self.rot); c.translate(-self.x, -self.y)
        sc, k, dy = 1.0, 1.0, 0.0
        t0 = swap if swap is not None else (self.t_in if self.t_in > 0 else None)
        clip = None
        if t0 is not None and t < t0 + max(0.45, self.write):
            if swap is not None or self.has_fig(text) or self.style == "stamp":     # lands whole
                old = (self.ph if text == self.text else self.text) if swap is not None else None
                if old and t < t0 + 0.09:
                    k_old = 1 - ramp(t, t0, 0.09)
                    STYLES[self.style](c, res, old, self.x, self.y, s, self.font, self.ph_rgb, a * k_old, self.align,
                                       self.track)
                sc = pop_scale(t, t0, 0.22, 0.22 if self.style == "stamp" else 0.12)
                k = ramp(t, t0, 0.05)
            elif self.style in ("print", "light"):
                k = ramp(t, t0, 0.2)
                dy = (1 - ease_out_cubic(ramp(t, t0, 0.3))) * s * 0.2
            else:                                                    # written on, left to right
                u = ramp(t, t0, self.write)
                if u < 1:
                    xw = x0 + (x1 - x0 + s * 0.1) * ease_in_out(u)
                    clip = skia.Rect.MakeLTRB(x0 - s, y0 - s, xw, y1 + s)
        for tp in self.pulse:
            if tp <= t < tp + 0.34:
                sc *= 1 + 0.06 * math.sin(math.pi * (t - tp) / 0.34)
        if sc != 1.0:
            c.translate(cx_, cy_); c.scale(sc, sc); c.translate(-cx_, -cy_)
        if clip is not None:
            c.clipRect(clip)
        rgb_d = mix(rgb, self.lit_rgb, 0.5 * g) if g > 0 else rgb
        if self.border:
            pad = s * self.border
            c.drawRRect(rrect(x0 - pad, y0 - pad * 0.9, x1 + pad, y1 + pad * 0.6, s * 0.12),
                        paint(rgb_d, 0.8 * a * k, stroke=s * 0.07))
        STYLES[self.style](c, res, text, self.x, self.y + dy, s, self.font, rgb_d, a * k, self.align, self.track)
        c.restore()


class Seal(It):
    """A round rubber-stamp seal (ring, a small word over a big one) thumped onto a card on its word."""
    z = 74

    def __init__(self, on, x, y, r, big, small, t_in, rgb=TERRA, rot=-12.0, t_out=None, side="front"):
        super().__init__(t_in, t_out, None, True)
        self.side = side
        self.on, self.x, self.y, self.r, self.big, self.small, self.rgb, self.rot = on, x, y, r, big, small, rgb, rot

    def bounds(self, res):
        x0, y0, x1, y1 = self.on.box()
        return skia.Rect.MakeLTRB(x0 - 900, y0 - 900, x1 + 900, y1 + 900)

    def cues(self):
        return [("stamp", self.t_in, 0.16, {})]

    def draw(self, c, res, t):
        a = self.fade(t) * self.on.alpha(t)
        if a <= 0.01 or t < self.t_in or (self.on.flips and self.on.side(t)[0] != self.side):
            return
        k = ramp(t, self.t_in, 0.05)
        sc = pop_scale(t, self.t_in, 0.22, 0.25)
        c.save()
        self.on.apply(c, t)
        c.translate(self.x, self.y); c.rotate(self.rot); c.scale(sc, sc)
        r = self.r
        rect = skia.Rect.MakeLTRB(-r * 1.1, -r * 1.1, r * 1.1, r * 1.1)
        c.saveLayer(rect, None)
        c.drawCircle(0, 0, r, paint(self.rgb, 0.85 * a * k, stroke=r * 0.07))
        c.drawCircle(0, 0, r * 0.84, paint(self.rgb, 0.85 * a * k, stroke=r * 0.025))
        s_small = min(r * 0.24, fit(res, self.small, r * 1.25, "label"))
        dtext(c, res, self.small, 0, -r * 0.3, s_small, "label", paint(self.rgb, 0.9 * a * k), 0.06, "center")
        s_big = min(r * 0.62, fit(res, self.big, r * 1.45, "pack"))
        dtext(c, res, self.big, 0, r * 0.38, s_big, "pack", paint(self.rgb, 0.9 * a * k), 0.0, "center")
        p = skia.Paint(AntiAlias=True)
        p.setBlendMode(skia.BlendMode.kDstOut)
        p.setAlphaf(0.75)
        tile_rect(c, tex(res, "ink", 1024), rect, BOARD.INK_W * 0.5, 17.0, 33.0, p)
        c.restore()
        c.restore()


class Stroke(It):
    """A grease-pencil mark along a path, drawn on over dur (on=card: local coordinates)."""
    z = 66

    def __init__(self, pts, t_in, dur=0.3, rgb=GREASE_R, w=26, t_out=None, sound=True, z=None, alpha=0.92, gain=0.08,
                 path=None, on=None, wob=6.0, seed=1.0, away=None, dim=None, dash=None, arrow=0.0, side="front"):
        super().__init__(t_in, t_out, z, sound)
        self.side = side
        if path is None:
            path = wobble_path(pts, wob, seed)
        self.path, self.pts, self.dur, self.rgb, self.w, self.alpha = path, pts, dur, rgb, w, alpha
        self.gain, self.on, self.away, self.dim, self.dash, self.arrow = gain, on, away, dim, dash, arrow
        b = path.computeTightBounds()
        self.lb = (b.left() - w - arrow, b.top() - w - arrow, b.right() + w + arrow, b.bottom() + w + arrow)

    def bounds(self, res):
        x0, y0, x1, y1 = self.lb
        if self.on is not None:
            pts = [self.on.xy(x, y) for x in (x0, x1) for y in (y0, y1)]
            x0, y0 = min(p[0] for p in pts), min(p[1] for p in pts)
            x1, y1 = max(p[0] for p in pts), max(p[1] for p in pts)
        return skia.Rect.MakeLTRB(x0 - 900, y0 - 900, x1 + 900, y1 + 900)

    def cues(self):
        return [("pencil", self.t_in, self.gain, {"dur": max(0.2, self.dur)})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        a = self.fade(t) * self.alpha
        if self.on is not None:
            a *= self.on.alpha(t)
            if self.on.flips and self.on.side(t)[0] != self.side:
                return
        if a <= 0.01 or (self.t_in > 0 and t < self.t_in):
            return
        u = 1.0 if self.t_in <= 0 or self.dur <= 0 else ease_in_out(ramp(t, self.t_in, self.dur))
        pth = partial_path(self.path, u)
        c.save()
        if self.on is not None:
            self.on.apply(c, t)
        c.save(); c.translate(8, 14)
        c.drawPath(pth, paint((0, 0, 0), 0.35 * a, stroke=self.w * 1.1, blur=8))
        c.restore()
        p = paint(self.rgb, a, stroke=self.w)
        if self.dash:
            p.setPathEffect(skia.DashPathEffect.Make(self.dash, 0))
        c.drawPath(pth, p)
        if self.arrow and u >= 0.98 and self.pts:
            (xa, ya), (xb, yb) = self.pts[-2], self.pts[-1]
            ang = math.atan2(yb - ya, xb - xa)
            for sgn in (-1, 1):
                c.drawLine(xb, yb, xb - self.arrow * math.cos(ang + sgn * 0.5), yb - self.arrow * math.sin(ang + sgn * 0.5),
                           paint(self.rgb, a, stroke=self.w))
        c.restore()


class Tray(It):
    """A plug tray seen from above: rows x cols cells (one cell = $1 million), a black plastic (or galvanised steel)
    rim. lit = [(t_on, t_off)] windows; unlit, it sits in the dark (a deep shade over it). sweep = (t0, t1): a band of
    warm light runs down the rows once (counting the cells without a figure)."""
    z = 20

    def __init__(self, cx, ty0, rows=F.ROWS, cols=F.COLS, kind="black", lit=((-9, None),), sweep=None, dark=0.9,
                 haze=MAGENTA):
        super().__init__(-5.0, None, None, False)
        self.cx, self.ty0, self.rows, self.cols, self.kind, self.lit = cx, ty0, rows, cols, kind, lit
        self.sweep, self.dark, self.haze = sweep, dark, haze
        self.w = cols * PC + 2 * RIM
        self.h = rows * PC + 2 * RIM
        self.x0, self.x1 = cx - self.w / 2, cx + self.w / 2
        self.y1 = ty0 + self.h

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.ty0 - 300, self.x1 + 300, self.y1 + 300)

    def lit_k(self, t):
        return level(t, self.lit, 0.18, 0.5)

    def draw(self, c, res, t):
        body = skia.Rect.MakeLTRB(self.x0, self.ty0, self.x1, self.y1)
        c.drawRect(body.makeOffset(40, 70), paint((0, 0, 0), 0.7, blur=60))
        if self.kind == "galv":
            c.save(); c.clipRect(body)
            tile_rect(c, tex(res, "galv", 1024), body, BOARD.GALV_W, 71.0, 13.0)
            c.restore()
            c.drawRect(body.makeInset(8, 8), paint((230, 236, 240), 0.35, stroke=14))
        else:
            c.drawRRect(skia.RRect.MakeRectXY(body, 30, 30), paint((18, 18, 20), 1.0))
            c.drawRRect(skia.RRect.MakeRectXY(body.makeInset(10, 10), 24, 24), paint((70, 70, 76), 0.6, stroke=10))
        cells = skia.Rect.MakeLTRB(self.cx - self.cols * PC / 2, self.ty0 + RIM, self.cx + self.cols * PC / 2,
                                   self.ty0 + RIM + self.rows * PC)
        c.save(); c.clipRect(cells)
        tile_rect(c, tex(res, "cells", 1280), cells, BOARD.CELL_TX * PC, cells.left(), cells.top(),
                  th_=BOARD.CELL_TY * PC)
        c.restore()
        if self.kind == "galv":
            c.drawRect(cells, paint((120, 130, 140), 0.12))
        if self.sweep:
            t0, t1 = self.sweep
            if t0 - 0.1 <= t <= t1 + 0.5:
                u = (t - t0) / max(0.01, t1 - t0)
                yb = cells.top() + cells.height() * min(1.0, max(0.0, u))
                k = 1 - ramp(t, t1, 0.5)
                band = 520.0
                p = lin(0, yb - band, 0, yb, [(*WARM, 0), (*WARM, int(150 * k)), (*WARM, 0)], [0.0, 0.85, 1.0])
                p.setBlendMode(skia.BlendMode.kScreen)
                c.save(); c.clipRect(cells)
                c.drawRect(skia.Rect.MakeLTRB(cells.left(), yb - band, cells.right(), yb + 40), p)
                c.restore()

    def draw_dark(self, c, res, t):
        k = self.lit_k(t)
        d = self.dark * (1 - k)
        if d > 0.01:
            body = skia.Rect.MakeLTRB(self.x0 - 4, self.ty0 - 4, self.x1 + 4, self.y1 + 4)
            c.drawRect(body, paint(DIM, d))


class Dark(Item):
    """The shade over every unlit tray (and its seedlings): above the seedlings, below the labels."""
    z = 30

    def __init__(self, trays):
        super().__init__(-5.0, None, None, False)
        self.trays = trays

    def bounds(self, res):
        rs = [tr.bounds(res) for tr in self.trays]
        return skia.Rect.MakeLTRB(min(r.left() for r in rs), min(r.top() for r in rs), max(r.right() for r in rs),
                                  max(r.bottom() for r in rs))

    def draw(self, c, res, t):
        v = res.view
        for tr in self.trays:
            if tr.x1 < v.left() or tr.x0 > v.right() or tr.y1 < v.top() or tr.ty0 > v.bottom():
                continue
            tr.draw_dark(c, res, t)


class Seedlings(It):
    """The seedlings of one tray, one per cell in reading order. Each seedling i is up during its windows
    [(t_up, t_down)]: it grows in over `grow` s from t_up and sinks back over `sink` s from t_down. rgb tints it
    (pale for the bond). glow = [(i0, i1, t_on, t_off)]: those seedlings glow (warm) while lit."""
    z = 25

    def __init__(self, tray, ups, downs, rgb=None, grow=0.24, sink=0.2, glow=(), size=1.0):
        super().__init__(-5.0, None, None, True)
        self.tray, self.rgb, self.grow, self.sink, self.glow, self.size = tray, rgb, grow, sink, glow, size
        self.ups = [np.asarray(u, np.float64) for u in ups]          # windows: arrays of t_up / t_down per seedling
        self.downs = [np.asarray(d, np.float64) for d in downs]
        self.n = len(self.ups[0])
        xy = [cell_xy(tray.cx, tray.ty0, i, tray.cols) for i in range(self.n)]
        self.xs = np.array([p[0] for p in xy]) + np.array([(hsh(i, 3) - 0.5) * PC * 0.12 for i in range(self.n)])
        self.ys = np.array([p[1] for p in xy]) + np.array([(hsh(i, 5) - 0.5) * PC * 0.12 for i in range(self.n)])
        self.var = [int(hsh(i, 7) * BOARD.N_SEED) % BOARD.N_SEED for i in range(self.n)]
        self.sz0 = np.array([0.86 + 0.22 * hsh(i, 11) for i in range(self.n)])

    def bounds(self, res):
        return self.tray.bounds(res)

    def cues(self):
        out = []
        for u in self.ups:
            fin = u[np.isfinite(u) & (u > 0)]
            if len(fin):
                fin = np.sort(fin)
                for j in range(0, len(fin), max(1, len(fin) // 6)):
                    out.append(("pop", float(fin[j]), 0.035, {}))
        return out

    def scales(self, t):
        s = np.zeros(self.n)
        for u, d in zip(self.ups, self.downs):
            g = np.clip((t - u) / self.grow, 0, 1)
            g = 1 - (1 - g) ** 3
            k = np.clip((t - d) / self.sink, 0, 1)
            s = np.maximum(s, g * (1 - k))
        return s

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        s = self.scales(t)
        idx = np.nonzero(s > 0.02)[0]
        if len(idx) == 0:
            return
        atlas = tex(res, "seed", BOARD.SEED_PX * BOARD.N_SEED)
        ps = atlas.height()
        v = res.view
        p = skia.Paint(AntiAlias=True)
        if self.rgb is not None:
            p.setColorFilter(skia.ColorFilters.Blend(col(self.rgb), skia.BlendMode.kModulate))
        if a < 0.99:
            p.setAlphaf(a)
        glow = np.zeros(self.n)
        for (i0, i1, t0, t1) in self.glow:
            gk = ramp(t, t0, 0.15) * (1 - ramp(t, t1, 0.5)) if t1 else ramp(t, t0, 0.15)
            if gk > 0:
                glow[i0:i1] = np.maximum(glow[i0:i1], gk)
        for i in idx:
            x, y = self.xs[i], self.ys[i]
            half = PC * 0.62 * self.size * self.sz0[i] * s[i]
            if x + half < v.left() or x - half > v.right() or y + half < v.top() or y - half > v.bottom():
                continue
            vi = self.var[i]
            src = skia.Rect.MakeXYWH(vi * ps, 0, ps, ps)
            c.drawImageRect(atlas, src, skia.Rect.MakeLTRB(x - half, y - half, x + half, y + half), SAMPLING, p,
                            skia.Canvas.kFast_SrcRectConstraint)
            if glow[i] > 0.01:
                add_glow(c, x, y, PC * 0.9, WARM, 0.35 * glow[i])


class Board(Item):
    """The static house: the damp concrete floor, the galvanised mesh benches with their rails, the light pools."""
    z = -100
    BENCHES = []
    POOLS = []

    def __init__(self):
        super().__init__(-5.0, None, None, False)

    def draw(self, c, res, t, empty=False):
        v = res.view
        c.drawRect(v, paint(BG, 1.0))
        tile_rect(c, tex(res, "floor", 1024), v, BOARD.FLOOR_W, 0.0, 0.0)
        c.drawRect(v, paint((0, 0, 0), 0.35))
        mesh = tex(res, "mesh", 1024)
        for (x0, y0, x1, y1) in self.BENCHES:
            if x1 < v.left() or x0 > v.right() or y1 < v.top() or y0 > v.bottom():
                continue
            r = skia.Rect.MakeLTRB(x0, y0, x1, y1)
            c.drawRect(r.makeOffset(60, 90), paint((0, 0, 0), 0.55, blur=80))
            c.drawRect(r, paint((10, 11, 12), 0.92))                  # the dark under the mesh
            c.save(); c.clipRect(r)
            rv = skia.Rect.MakeLTRB(max(x0, v.left()), max(y0, v.top()), min(x1, v.right()), min(y1, v.bottom()))
            tile_rect(c, mesh, rv, BOARD.MESH_W, x0, y0, paint((255, 255, 255), 0.62))
            c.restore()
            for xx in (x0, x1):                                       # the rails
                rr = skia.Rect.MakeLTRB(xx - 45, y0, xx + 45, y1)
                c.drawRect(rr, lin(xx - 45, 0, xx + 45, 0, [STEEL_D, STEEL, STEEL_D]))
            for yy in (y0, y1):
                rr = skia.Rect.MakeLTRB(x0 - 45, yy - 45, x1 + 45, yy + 45)
                c.drawRect(rr, lin(0, yy - 45, 0, yy + 45, [STEEL_D, STEEL, STEEL_D]))
        for (x, y, r, a, rgb) in self.POOLS:
            if v.left() - r < x < v.right() + r and v.top() - r < y < v.bottom() + r:
                add_glow(c, x, y, r, rgb, a, 1.0)


class Lights(Item):
    """Grow-light pools that switch on and off: [(x, y, r, a, rgb, windows)]; drawn over the benches, under the
    trays (they light the mesh and floor; the trays are lit through Dark)."""
    z = -50

    def __init__(self, pools):
        super().__init__(-5.0, None, None, False)
        self.pools = pools

    def draw(self, c, res, t):
        v = res.view
        for (x, y, r, a, rgb, win) in self.pools:
            k = level(t, win, 0.15, 0.5)
            if k <= 0.01:
                continue
            if v.left() - r < x < v.right() + r and v.top() - r < y < v.bottom() + r:
                add_glow(c, x, y, r, rgb, a * k, 1.3)


class TopLight(Item):
    """A soft light over the lit trays, ABOVE them (screen blend): the grow light falling on the peat and leaves."""
    z = 28

    def __init__(self, pools):
        super().__init__(-5.0, None, None, False)
        self.pools = pools

    def draw(self, c, res, t):
        v = res.view
        for (x, y, r, a, rgb, win) in self.pools:
            k = level(t, win, 0.15, 0.5)
            if k <= 0.01:
                continue
            if v.left() - r < x < v.right() + r and v.top() - r < y < v.bottom() + r:
                add_glow(c, x, y, r, rgb, a * k, 1.6)


class Band(Item):
    """Bottom (top=False): from y down, the bench again, empty and darkened, so the captions and the fixed lines sit
    on a plain surface and nothing of the story shows through. Top (top=True): a dark fade (the player's icons)."""
    z = 95

    def __init__(self, board, y, top, soft=0.022):
        super().__init__(-5.0, None, None, False)
        self.board, self.y, self.top, self.soft = board, y, top, soft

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
        if not self.top:
            c.save(); c.clipRect(r); c.setMatrix(m)
            self.board.draw(c, res, t, empty=True)
            c.restore()
            c.drawRect(r, lin(0, y0, 0, H, [(0, 0, 0, 130), (0, 0, 0, 165), (0, 0, 0, 210)], [0.0, 0.3, 1.0]))
        else:
            c.drawRect(r, paint((0, 0, 0), 0.55))
        mk = lin(0, y0, 0, y1, [(0, 0, 0, 0), (0, 0, 0, 255)])
        mk.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(skia.Rect.MakeLTRB(0, min(y0, y1), W, max(y0, y1)), mk)
        c.restore()
        c.restore()


class Disclaimer(Item):
    """The fixed lines just under the scene, all film long."""
    z = 97

    def __init__(self, lines, frac_y=0.684, size_frac=0.0145, gap=0.023):
        super().__init__(-5.0, None, None, False)
        self.lines, self.fy, self.fs, self.gap = lines, frac_y, size_frac, gap

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, H = size.width(), size.height()
        c.save(); c.resetMatrix()
        fs = min([H * self.fs] + [fit(res, s, 0.78 * W, "fixed", 0.02) for s in self.lines])
        for i, s in enumerate(self.lines):
            x, y = 0.465 * W, H * (self.fy + i * self.gap)
            dtext(c, res, s, x, y, fs, "fixed", paint((0, 0, 0), 0.85, blur=fs * 0.25), 0.02, "center")
            dtext(c, res, s, x, y, fs, "fixed", paint((232, 228, 220), 0.92), 0.02, "center")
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
    look = dict(board="floor.png", bg=BG, grade=(1.0, 1.0, 1.02), grain=0.018, glow=0.16, vignette=0.55, curve=0.14,
                dim=DIM)
    film = Film(dur, fps=30, look=look)
    kit.use_look("night")
    film.fade_in, film.fade_out = 0.0, 0.0                       # the last frame IS the first frame
    film.room_tone = [[0, dur]]
    add = film.add
    film._frames = []
    film._labels = []
    res = doc.res()

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.22, zmax=1.6, radius=None, edge=None):
        """Camera key that frames the world box x0..x1, y0..y1 between LEFT_F..RIGHT_F and TOP_F..BOT_F; with
        edge, the frame's top edge sits at world y = edge instead (it cuts only where nothing is written)."""
        zw, zh = (RIGHT_F - LEFT_F) * FW / (x1 - x0), (BOT_F - TOP_F) * FH / (y1 - y0)
        z = min(zmax, zw, zh) * k
        film._frames.append((round(t, 2), round(zw, 3), round(zh, 3)))
        cx = (x0 + x1) / 2 + (0.5 - (LEFT_F + RIGHT_F) / 2) * FW / z
        cy = (y0 + y1) / 2 + (0.5 - (TOP_F + BOT_F) / 2) * FH / z
        if edge is not None:
            cy = edge + 0.5 * FH / z
        film.cam(t, cx, cy, z, rot)
        lx, ly = light or ((x0 + x1) / 2, (y0 + y1) / 2)
        film.focus(t, lx, ly, radius or 0.66 * FH / z, strength)
        return z

    def tx(*a, **kw):
        it = add(Txt(*a, **kw))
        film._labels.append(it)
        return it

    hold0 = math.ceil((dur - 0.6) * 30) / 30                     # the last 0.6 s hold the frame-0 key

    # ------------------------------------------------------------ word times
    t1_seven, t1_one, t1_buy = W(1, "Seven"), W(1, "one"), W(1, "buy")
    t2_coke, t2_div, t2_berk, t2_twenty = W(2, "Coca-Cola's"), W(2, "dividend"), W(2, "Berkshire"), W(2, "twenty")
    t3_aug, t3_berk, t3_shares = W(3, "August"), W(3, "Berkshire"), W(3, "shares")
    t4_seven, t4_and, t4_one = W(4, "seven"), W(4, "and"), W(4, "one")
    t5_div, t5_sev = W(5, "dividend"), W(5, "seventy-five")
    t6_grew, t6_as, t6_buffett = W(6, "grew"), W(6, "As"), W(6, "Buffett")
    t7_twenty, t7_seven = W(7, "twenty"), W(7, "seven")
    t8_over, t8_half, t8_whole = W(8, "over"), W(8, "half"), W(8, "whole")
    t9_shares, t9_worth, t9_twenty = W(9, "shares"), W(9, "worth"), W(9, "twenty-five")
    t10_same, t10_high, t10_bond = W(10, "same"), W(10, "high-grade"), W(10, "bond")
    t11_still, t11_eighty, t11_year = W(11, "still"), W(11, "eighty"), W(11, "year")
    t12_grows, t12_comp, t12_see = W(12, "grows"), W(12, "compounding"), W(12, "see")
    t13_past, t13_one, t13_grow = W(13, "past"), W(13, "one"), W(13, "grow")

    # ============================================================ the world
    board = Board()
    film.items[film.items.index(film.board)] = board
    film.board = board
    hw_t = TRAY_W / 2
    B1 = (-2550.0, BENCH_TOP, 2550.0, BD_Y + TRAY_H + 320)            # the main bench: packet, main bed, bond tray
    Board.BENCHES = [B1, (MB_X - hw_t - 150, B1[3] + 220, MB_X + hw_t + 150, BENCH_BOT)] + \
        [(x - hw_t - 150, BENCH_TOP, x + hw_t + 150, BENCH_BOT) for x in COLS_X]
    Board.POOLS = [(-9000, 9000, 9000, 0.06, MAGENTA), (-9000, 18000, 9000, 0.06, MAGENTA),
                   (0, 15000, 6000, 0.05, MAGENTA), (3600, 2500, 3200, 0.09, MAGENTA), (-3700, 4500, 3200, 0.09, MAGENTA),
                   (3400, 7600, 3000, 0.08, MAGENTA), (-3300, 9500, 3000, 0.07, MAGENTA)]

    t_flip = L(3) - 0.12                                          # the packet turns over (to its back) ...
    t_flip_back = t13_one - 0.25                                  # ... and back to the hook (loop)
    t_lights = [t9_worth - 0.25 + 0.045 * j for j in range(19)]  # the house lights come on, bed after bed
    t_lights_off = L(10) + 0.2
    t_bd_on, t_bd_off = L(10) - 0.15, t13_one - 0.1

    # ------------------------------------------------------------ the beds
    mb = add(Tray(MB_X, TY0, sweep=(L(4) + 0.05, t4_and)))
    beds = []
    slots = [(MB_X, BD_Y + ROW_P * r) for r in range(1, 6)] + \
        [(x, TY0 + ROW_P * r) for x in COLS_X[::-1] for r in range(7)]
    part_slot = (COLS_X[0], TY0 + ROW_P * 6)
    for j, (x, y) in enumerate(slots):
        rows = F.PART_CELLS // F.COLS if (x, y) == part_slot else F.ROWS
        beds.append(add(Tray(x, y, rows=rows, lit=((t_lights[j], t_lights_off),), dark=0.8)))
    assert len(beds) == F.FULL_BEDS and sum(b.rows * b.cols for b in beds) + F.CELLS == F.VALUE_M
    bd = add(Tray(MB_X, BD_Y, kind="galv", lit=((t_bd_on, t_bd_off),), dark=0.5))
    add(Dark([mb, bd] + beds))
    lights = [(MB_X, TY0 + TRAY_H / 2, 3800, 0.17, GROW, ((-9, None),)),
              (MB_X, BD_Y + TRAY_H / 2, 3300, 0.12, GROW, ((t_bd_on, t_bd_off),))]
    for b_, tl in zip(beds, t_lights):
        lights.append((b_.cx, b_.ty0 + b_.h / 2, 3300, 0.15, MAGENTA, ((tl, t_lights_off),)))
    add(Lights(lights))
    add(TopLight([(MB_X, TY0 + TRAY_H * 0.45, 2600, 0.11, GROW, ((-9, None),)),
                  (MB_X, BD_Y + TRAY_H * 0.45, 2300, 0.06, GROW, ((t_bd_on, t_bd_off),))] +
                 [(b_.cx, b_.ty0 + b_.h / 2, 2600, 0.17, MAGENTA, ((tl, t_lights_off),)) for b_, tl in zip(beds, t_lights)]))

    # the main bed's seedlings: 704 up at frame 0; time runs back on line 3 (they sink, last first); 75 come up on
    # 'seventy-five'; the rest come up row by row through lines 6-7, the 704th fully up on 'seven' (line 7)
    n_b = F.SPROUT_B
    t_rw = L(3) + 0.05
    first = np.full(n_b, -10.0)
    sink = np.array([t_rw + (n_b - 1 - i) / (n_b - 1) * 0.55 for i in range(n_b)])
    t5a = t5_sev - 0.05
    tg0, tg1 = L(6) + 0.1, t7_seven - 0.24
    again = np.array([t5a + 0.42 * i / (F.SPROUT_A - 1) if i < F.SPROUT_A else
                      tg0 + (tg1 - tg0) * ((i - F.SPROUT_A) / (n_b - 1 - F.SPROUT_A)) ** 0.85 for i in range(n_b)])
    assert abs(again[-1] - tg1) < 1e-9 and again[F.SPROUT_A - 1] < tg0
    add(Seedlings(mb, [first, again], [sink, np.full(n_b, np.inf)],
                  glow=[(F.HALF_CELLS, F.SPROUT_B, t8_over - 0.05, L(9) + 0.3)]))
    # the bond's 80 pale seedlings: up on 'eighty', gone (in the dark) as its light goes off
    n_bd = F.SPROUT_BOND
    add(Seedlings(bd, [np.array([t11_eighty - 0.05 + 0.35 * i / (n_bd - 1) for i in range(n_bd)])],
                  [np.full(n_bd, t_bd_off + 0.3)], rgb=SAGE, size=0.92))

    # ============================================================ P: the seed packet, front (frame 0, lines 1, 2, 13)
    hp, wp = PACK_H / 2, PACK_W / 2
    pk = add(Card(MB_X, PACK_Y, PACK_W, PACK_H, kind="kraft", rot=-0.4, band=(-hp + 290, -hp + 540),
                  flips=((t_flip, 0.5), (t_flip_back, 0.5))))
    tx(F.SOURCE_TAG_TXT, 0, -hp + 160, 150, font="label", rgb=INK, on=pk, align="center", max_w=3900, track=0.05)
    tx("BUFFETT'S COCA-COLA DIVIDEND", 0, -hp + 485, 205, font="label", rgb=CREAM, on=pk, align="center", max_w=3900,
       track=0.06)
    s704 = min(1250, fit(res, F.DIV_B_TXT, 4100, "pack"))
    tx(F.DIV_B_TXT, 0, -330, s704, font="pack", rgb=GREEN_INK, on=pk, align="center", pulse=(t1_seven - 0.03,))
    tx("A YEAR", 0, 215, 400, font="pack", rgb=GREEN_INK, on=pk, align="center")
    s_q = min(500, fit(res, "FROM A " + F.COST_TXT, 4100, "pack"), fit(res, "PURCHASE?", 4100, "pack"))
    tx("FROM A " + F.COST_TXT, 0, 760, s_q, font="pack", rgb=TERRA, on=pk, align="center", pulse=(t1_one - 0.03,))
    tx("PURCHASE?", 0, 760 + s_q * 1.04, s_q, font="pack", rgb=TERRA, on=pk, align="center")
    # line 2: who paid whom, and the year
    tx("PAID TO BERKSHIRE HATHAWAY", -wp + 230, hp - 210, 230, font="label", rgb=INK, on=pk, t_in=t2_div - 0.05,
       t_out=t_flip + 0.3, max_w=3000, track=0.03)
    add(Seal(pk, wp - 560, hp - 330, 250, F.YEAR_B_TXT, "DIVIDEND YEAR", t2_twenty - 0.02, rgb=TERRA, rot=-10,
             t_out=t_flip + 0.3))

    # ============================================================ P: the packet's back (lines 3, 4, 8, 13)
    # (nothing is written below local y +1350: a frame whose top edge cuts the packet's bottom cuts only kraft)
    tx("BERKSHIRE'S COCA-COLA SHARES", 0, -hp + 485, 205, font="label", rgb=CREAM, on=pk, align="center", max_w=3900,
       track=0.06, side="back")
    xl, xr = -wp + 260, wp - 260
    back = [(F.DONE_TXT, "DONE BUYING", INK, t3_aug - 0.05, None, -1030),
            (f"{F.BUY_YEARS} YEARS", "BOUGHT OVER", INK, t4_seven - 0.05, None, -320),
            (F.COST_TXT, "TOTAL COST", TERRA, t4_one - 0.3, (t4_one - 0.02, "$?.?B"), 110)]
    for (val, lab, rgb_, t_, land, y_) in back:
        tx(lab, xl, y_, 260, font="label", rgb=INK, on=pk, side="back", track=0.04, max_w=2000)
        tx(val, xr, y_ + 20, 480, font="pack", rgb=rgb_, on=pk, side="back", align="right", t_in=t_,
           t_land=land[0] if land else None, ph=land[1] if land else None, ph_rgb=(150, 125, 95), max_w=1950)
        add(Stroke([(xl + 1450, y_ - 30), (xr - 2000, y_ - 30)], -5.0, rgb=(120, 90, 50), w=7, on=pk, wob=0.0,
                   sound=False, alpha=0.55, dash=[8, 40], side="back"))
    tx(F.SHARES_TXT + " " + F.MID + " " + F.SHARES_NOTE_TXT, xl, -790, 200, font="label", rgb=(90, 70, 45),
       on=pk, side="back", t_in=t3_shares - 0.1, track=0.04, max_w=xr - xl)
    tx(F.CELL_TXT + "   " + F.MID + "   " + F.CELLS_TXT, 0, 420, 200, font="label", rgb=TERRA, on=pk,
       side="back", align="center", t_in=t4_one + 0.3, track=0.04, max_w=4000)
    add(Stroke([(xl, 580), (xr, 580)], -5.0, rgb=TERRA, w=10, on=pk, wob=0.0, sound=False, alpha=0.75, side="back"))
    # line 8: one year's dividend against the whole cost
    tx(F.SHARE_TXT, 0, 1010, 400, font="label", rgb=INK, on=pk, side="back", align="center", t_in=t8_half - 0.15,
       t_out=L(13) - 0.1, track=0.02, max_w=4000)
    tx(F.HALF_LINE_TXT + "  " + F.MID + "  ONE YEAR'S DIVIDEND, " + F.YEAR_B_TXT, 0, 1290, 190, font="label",
       rgb=(90, 70, 45), on=pk, side="back", align="center", t_in=t8_whole - 0.1, t_out=L(13) - 0.1, track=0.04,
       max_w=4000)
    # line 13: PAST EXAMPLE stamped across the back just before it turns over to the hook again
    tx("PAST EXAMPLE", 0, 1150, 560, font="label", rgb=GREASE_R, style="stamp", on=pk, side="back", align="center",
       t_in=t13_past - 0.05, border=0.22, rot=-6, track=0.04)

    # ============================================================ MB: on the bed (lines 5, 7, 8, 12)
    # two white cards on the empty lower half of the bed: 1994 (line 5) and 2022 (line 7)
    yc = row_y(TY0, 21.0)
    cards = {}
    for key, xc, yr, val, t_, land, ph_ in (("a", MB_X - 720, F.YEAR_A_TXT, F.DIV_A_TXT, t5_div - 0.2, t5_sev, "$??M"),
                                           ("b", MB_X + 720, F.YEAR_B_TXT, F.DIV_B_TXT, t7_twenty - 0.25, t7_seven,
                                            "$???M")):
        cd = add(Card(xc, yc, 1200, 700, t_in=t_, kind="white", slide=(0, 500), rot=(-0.8 if key == "a" else 0.7)))
        tx(yr, -510, -95, 205, font="grease", rgb=GREASE, style="grease", on=cd, t_in=t_ + 0.1)
        tx("DIVIDEND", 510, -100, 108, font="label", rgb=(100, 100, 100), on=cd, align="right", t_in=t_ + 0.15,
           track=0.06)
        tx(val, 0, 250, 400, font="pack", rgb=GREEN_INK, on=cd, align="center", t_in=t_ + 0.1, t_land=land - 0.02,
           ph=ph_, ph_rgb=(160, 160, 160), max_w=1040)
        cards[key] = cd
    # line 5: what a seedling is worth, written on the empty bed (gone as the seedlings come up on line 6)
    t5tag = add(Card(MB_X, row_y(TY0, 8.4), 2500, 440, t_in=t5_sev + 0.2, kind="white", slide=(0, 500), rot=0.5,
                     t_out=L(6) + 0.05))
    tx(F.SPROUT_SHORT_TXT, 0, 85, 240, font="label", rgb=INK, on=t5tag, align="center", t_in=t5_sev + 0.25,
       max_w=2250, track=0.03)
    yh = row_y(TY0, F.HALF_CELLS / F.COLS)
    add(Stroke([(MB_X - hw_t - 40, yh), (MB_X + hw_t + 40, yh + 6)], t8_half - 0.2, dur=0.35, rgb=GREASE_R, w=30,
               wob=5.0, t_out=t13_one - 0.1))
    tx("HALF", MB_X + F.COLS * PC / 2 - 60, row_y(TY0, 14.95), 190, font="grease", rgb=GREASE_R, style="grease",
       align="right", t_in=t8_half - 0.05, t_out=t13_one - 0.1)
    for cd in cards.values():
        cd.exit = (t13_one - 0.1, 0, 700)

    # ============================================================ Q: Buffett's photo and words (line 6)
    qx = COLS_X[1]
    ph = add(Card(qx - 1150, PACK_Y, 1400, 1950, t_in=t6_as - 0.45, kind="photo", img="P01.jpg", slide=(-700, 0),
                  rot=-2.0, t_out=E(8) - 0.1))
    tx("WARREN BUFFETT", 0, 845, 150, font="label", rgb=INK, on=ph, align="center", t_in=t6_as - 0.45, track=0.06)
    tx("PHOTO: AARON FRIEDMAN / CC BY 2.0", 0, 950, 64, font="label", rgb=(110, 110, 110), on=ph, align="center",
       t_in=t6_as - 0.45)
    qc = add(Card(qx + 1180, PACK_Y, 2700, 2400, t_in=t6_as - 0.35, kind="cream", slide=(700, 0), rot=1.0,
                  t_out=E(8) - 0.1))
    q_lines = ["\u201cJUST AS", "CERTAIN AS", "BIRTHDAYS.\u201d"]
    q_s = min(360, min(fit(res, s_, 2250, "pack") for s_ in q_lines))
    for k_, s_ in enumerate(q_lines):
        tx(s_, -1130, -560 + k_ * q_s * 1.1, q_s, font="pack", rgb=GREEN_INK, on=qc, t_in=t6_as - 0.05 + 0.12 * k_)
    tx("WARREN BUFFETT " + F.MID + " " + F.YEAR_B_TXT + " LETTER", -1130, 840, 150, font="label", rgb=INK, on=qc,
       t_in=t6_buffett - 0.1, max_w=2250, track=0.05)

    # ============================================================ G: the value sign over the two benches (line 9)
    sx_ = (COLS_X[0] + COLS_X[1]) / 2
    sw_ = COLS_X[1] - COLS_X[0] + TRAY_W + 200
    sgn = add(Card(sx_, 1000, sw_, 4000, t_in=t9_shares - 0.2, kind="white", slide=(0, -900), t_out=L(11), corner=120))
    tx(F.VALUE_TXT, 0, -330, 1900, font="pack", rgb=TERRA, on=sgn, align="center", t_in=t9_worth - 0.1,
       t_land=t9_twenty - 0.02, ph="$??B", ph_rgb=(160, 160, 160), max_w=sw_ * 0.8)
    tx(F.VALUE_CELLS_TXT, 0, 930, 1150, font="label", rgb=INK, on=sgn, align="center", t_in=t9_twenty + 0.2,
       max_w=sw_ * 0.86)
    tx(F.YEAR_END_TXT + "   " + F.MID + f"   {F.FULL_BEDS} BEDS + {F.PART_CELLS} CELLS", 0, 1640, 520, font="label",
       rgb=(100, 100, 100), on=sgn, align="center", t_in=t9_twenty + 0.35, track=0.04, max_w=sw_ * 0.86)

    # ============================================================ BD: the bond (lines 10-12), two cards on its tray
    yb_c = row_y(BD_Y, 14.6)
    bc = add(Card(MB_X - 690, yb_c, 1250, 1480, t_in=L(10) + 0.1, kind="cream", slide=(-600, 0), rot=-0.6,
                  border=False, t_out=t13_one - 0.1))
    tx("BOND", 0, -400, 400, font="pack", rgb=STEEL_D, on=bc, align="center", t_in=L(10) + 0.1, max_w=1050)
    tx("HIGH GRADE", -520, -80, 200, font="label", rgb=INK, on=bc, t_in=t10_high - 0.1, max_w=1040)
    tx(f"{F.BOND_YEARS} YEARS", -520, 170, 200, font="label", rgb=INK, on=bc, t_in=t10_high + 0.15, max_w=1040)
    tx(F.BOND_SAME_TXT, -520, 440, 200, font="label", rgb=INK, on=bc, t_in=t10_same, max_w=1040)
    tx("BUFFETT'S EXAMPLE", -520, 640, 115, font="label", rgb=(110, 110, 110), on=bc, t_in=t10_bond, max_w=1040,
       track=0.05)
    card11 = add(Card(MB_X + 690, yb_c, 1250, 1480, t_in=t11_still - 0.2, kind="white", slide=(600, 0), rot=0.7,
                      t_out=t13_one - 0.1))
    tx(F.BOND_TXT, 0, -250, 420, font="pack", rgb=STEEL_D, on=card11, align="center", t_in=t11_still - 0.15,
       t_land=t11_eighty - 0.02, ph="\u2248$??M", ph_rgb=(170, 170, 170), max_w=1060)
    tx("A YEAR", 0, 60, 200, font="label", rgb=INK, on=card11, align="center", t_in=t11_eighty + 0.1)
    tx("UNCHANGED", 0, 420, 210, font="label", rgb=GREASE_R, style="stamp", on=card11, align="center",
       t_in=t11_year - 0.05, border=0.25, rot=-4, max_w=960)

    # ============================================================ line 12: two tags between the beds
    yg, yf = TY0 + TRAY_H + 150, BD_Y - 160
    tg = add(Card(MB_X - 1000, yg, 1450, 440, t_in=t12_grows - 0.2, kind="white", slide=(-600, 0), rot=-1.0,
                  t_out=t13_one - 0.1))
    tx("GROWS", -620, 105, 300, font="grease", rgb=GREASE_R, style="grease", on=tg, t_in=t12_grows - 0.1)
    add(Stroke([(470, 150), (470, -150)], t12_grows + 0.25, dur=0.2, rgb=GREASE_R, w=30, wob=1.5, arrow=95.0, on=tg))
    tf = add(Card(MB_X + 1000, yf, 1450, 440, t_in=t12_comp - 0.2, kind="white", slide=(600, 0), rot=0.8,
                  t_out=t13_one - 0.1))
    tx("FLAT", -620, 105, 300, font="grease", rgb=STEEL_D, style="grease", on=tf, t_in=t12_comp - 0.1)
    add(Stroke([(170, 10), (600, 10)], t12_comp + 0.25, dur=0.2, rgb=STEEL_D, w=30, wob=1.0, on=tf))

    # ============================================================ camera
    bA = (-2450.0, -60.0, 2450.0, TY0 + TRAY_H + 60)
    bP2 = (-2450.0, -60.0, 2450.0, PACK_H + 260)
    bBed = (-1450.0, TY0 - 200, 1450.0, TY0 + TRAY_H + 100)          # with edge: frame top through the packet's foot
    e_bed = PACK_Y + 1600                                              # world y of that cut (local +1600: no text)
    e57 = PACK_Y + 1000                    # lines 5-7: the cut under the legend line (the line-8 rows are not there yet)
    bQ = (qx - 1950, 450.0, qx + 2600, PACK_Y * 2 - 450)
    bG = (COLS_X[0] - hw_t - 300, -1250.0, MB_X + hw_t + 300, BD_Y + ROW_P * 5 + TRAY_H + 150)
    e_bd = TY0 + TRAY_H - 50                                           # frame top just under the bed's cards
    bBoth = (-2200.0, TY0 - 200, 2200.0, BD_Y + TRAY_H + 100)
    bEnd = (-2550.0, -100.0, 2550.0, BD_Y + TRAY_H + 120)
    z0 = frame(0.0, *bA, rot=-0.1, strength=0.14)
    frame(t1_seven + 0.1, *bA, rot=-0.07, k=1.01, strength=0.16, light=(0, 1300))
    frame(t1_buy + 0.1, *bA, rot=-0.05, k=1.018, strength=0.16, light=(0, 2700))
    frame(L(2) + 0.35, *bP2, rot=0.1, strength=0.2, light=(0, 2600))
    frame(t2_twenty + 0.1, *bP2, rot=0.08, k=1.02, strength=0.2, light=(1500, 3300))
    frame(E(2) + 0.12, *bP2, rot=0.07, k=1.025, strength=0.2, light=(1000, 3200))
    frame(L(3) + 0.4, *bA, rot=-0.08, strength=0.16, light=(0, 3200))
    frame(t3_shares + 0.1, *bA, rot=-0.06, k=1.015, strength=0.16, light=(0, 1200))
    frame(L(4) + 0.35, *bA, rot=0.07, strength=0.16, light=(0, 3800))
    frame(t4_one + 0.15, *bA, rot=0.06, k=1.018, strength=0.16, light=(0, 2600))
    frame(E(4) + 0.08, *bA, rot=0.05, k=1.02, strength=0.16, light=(0, 2800))
    frame(L(5) + 0.3, *bBed, rot=-0.1, strength=0.18, edge=e57, light=(0, TY0 + 700))
    frame(t5_sev + 0.25, *bBed, rot=-0.08, k=1.01, strength=0.18, edge=e57, light=(0, TY0 + 900))
    frame(E(5) + 0.05, *bBed, rot=-0.07, k=1.015, strength=0.18, edge=e57, light=(0, TY0 + 900))
    frame(L(6) + 0.4, *bBed, rot=0.06, k=0.9, strength=0.16, edge=e57 - 100)
    frame(t6_as - 0.15, *bBed, rot=0.05, k=0.89, strength=0.16, edge=e57 - 100)
    frame(t6_as + 0.55, *bQ, rot=-0.1, strength=0.2)
    frame(E(6) + 0.05, *bQ, rot=-0.08, k=1.02, strength=0.2)
    frame(L(7) + 0.4, *bBed, rot=0.07, strength=0.18, edge=e57, light=(600, TY0 + 1300))
    frame(t7_seven + 0.2, *bBed, rot=0.06, k=1.01, strength=0.18, edge=e57, light=(600, TY0 + 1300))
    frame(E(7) + 0.05, *bBed, rot=0.05, k=1.015, strength=0.18, edge=e57, light=(600, TY0 + 1300))
    frame(L(8) + 0.3, *bA, rot=-0.05, strength=0.16, light=(0, 3600))
    frame(E(8) + 0.1, *bA, rot=-0.04, k=1.012, strength=0.16, light=(0, 3600))
    frame(L(9) + 0.85, *bG, rot=0.04, strength=0.08, radius=0.9 * FH / 0.17)
    frame(E(9) + 0.15, *bG, rot=0.03, k=1.015, strength=0.08, radius=0.9 * FH / 0.17)
    frame(L(10) + 0.45, *bBed, rot=-0.08, strength=0.2, edge=e_bd, light=(0, BD_Y + 1000))
    frame(E(10) + 0.1, *bBed, rot=-0.06, k=1.01, strength=0.2, edge=e_bd, light=(-800, BD_Y + 1100))
    frame(L(11) + 0.3, *bBed, rot=0.06, k=1.02, strength=0.2, edge=e_bd, light=(800, BD_Y + 1100))
    frame(E(11) + 0.1, *bBed, rot=0.05, k=1.03, strength=0.2, edge=e_bd, light=(800, BD_Y + 1100))
    frame(L(12) + 0.4, *bBoth, rot=-0.05, strength=0.16, edge=e_bed - 150, light=(0, BD_Y - 200))
    frame(E(12) + 0.1, *bBoth, rot=-0.04, k=1.01, strength=0.16, edge=e_bed - 150, light=(0, BD_Y - 200))
    frame(L(13) + 0.35, *bEnd, rot=0.04, strength=0.14)
    frame(t13_one - 0.15, *bEnd, rot=0.03, k=1.008, strength=0.14)    # rests until the cards have gone
    t_A = hold0 - 0.06
    frame(t_A, *bA, rot=-0.1, strength=0.14)
    def wob(t):
        hx = 7 * math.sin(t * 0.83 + 1.3) + 4 * math.sin(t * 1.71 + 0.2) + 2.5 * math.sin(t * 3.3)
        hy = 6 * math.sin(t * 0.67 + 2.1) + 3.5 * math.sin(t * 1.93 + 1.1) + 2 * math.sin(t * 2.9 + 0.5)
        hr = 0.12 * math.sin(t * 0.51 + 0.4) + 0.05 * math.sin(t * 1.37)
        return hx, hy, hr
    k0 = [k for k in film.cam_keys if k[0] == 0.0][0]
    w0 = wob(0.0)
    n0 = int(math.ceil((dur - 0.6) * 30))
    hold = [n / 30 for n in range(n0, int(math.floor(dur * 30)) + 1)] + [dur]
    assert L(13) + 0.75 < t_A < hold[0] - 0.05, ("no room for the loop", t_A, hold[0])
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

    add(Band(board, 0.655, False))
    add(Band(board, 0.061, True, soft=0.014))
    add(Disclaimer([F.SOURCES_TXT, F.DISCLAIMER_TXT]))

    film.cue("click", t_rw, 0.08)
    film.cue("impact", t4_one + 0.0, 0.1)
    film.cue("impact", t5_sev + 0.0, 0.1)
    film.cue("impact", t7_seven + 0.0, 0.12)
    for j_, tl in enumerate(t_lights[::3]):
        film.cue("click", tl, 0.12 if j_ == 0 else 0.06)
    film.cue("boom", t9_twenty + 0.02, 0.1)
    film.cue("impact", t11_eighty + 0.0, 0.08)
    film.cue("riser", L(10) - 0.55, 0.05, dur=0.55)
    auto = [x for x in film.all_cues() if x["type"] == "whoosh" and x["gain"] >= 0.3]
    film.auto_whoosh = False
    starts = [L(i) for i in sorted(doc.seg)]
    ends = [E(i) for i in sorted(doc.seg)]
    for x in auto:
        t_w, g_w = max(0.0, x["t"] - 0.08), round(min(0.4, 0.55 * x["gain"]), 2)
        for s in starts:                                  # keep the whoosh off the first word of a line
            if t_w + 0.15 <= s <= t_w + 0.65:
                t_w, g_w = max(0.0, s - 0.68), min(g_w, 0.2)
            elif t_w - 0.4 <= s < t_w + 0.15:
                g_w = min(g_w, 0.14)
        for e in ends:                                    # ... and off the last word: after it
            if e - 0.4 <= t_w < e:
                t_w, g_w = e + 0.02, min(g_w, 0.25)
        for s in starts:                                  # a whoosh (0.55 s, peak at 0.25 s) peaks in the gap
            if s - 0.9 <= t_w <= s + 0.1:
                e_prev = max([e for e in ends if e <= s] or [s - 0.64])
                t_w = max(e_prev - 0.08, s - 0.64)
                g_w = min(g_w, 0.14 if s - t_w >= 0.6 else 0.05)
        film.cue("whoosh", t_w, g_w)
    # every cue (the items' own and the scene's): kept soft on a line's first word, so its consonant cuts through, and
    # the small texture sounds (ticks, pencil, slides, clicks, markers) kept under any spoken word (heard words)
    import json as _json
    spans = []
    wj = doc.dir / "audio" / "words.json"
    if wj.exists():
        for ln in _json.loads(wj.read_text()).get("lines", {}).values():
            spans += [tuple(w_) for w_ in ln]
    cues = film.all_cues()
    film.auto_cues = False
    film.sfx = []
    for x in cues:
        g = x["gain"]
        if x["type"] in ("slide", "tick", "pencil", "ticks", "marker"):
            g = min(g, 0.1)
        if x["type"] != "whoosh" and any(-0.15 <= x["t"] - s0 <= 0.3 for s0 in starts if s0 > 0.5):
            g = min(g, 0.05)
        if x["type"] in ("slide", "tick", "pencil", "click", "shimmer", "ticks", "marker", "pop") and \
                any(a_ - 0.05 <= x["t"] <= b_ for a_, b_ in spans):
            g = min(g, 0.035)
        film.sfx.append(dict(x, gain=round(g, 3)))
    film._z0 = z0
    film._hits = dict(t0=0.0, l1=E(1) - 0.1, l2=E(2), l3=E(3) + 0.1, l4=t4_one + 0.45, l5=E(5) + 0.1, l6a=t6_as - 0.2,
                      l6=E(6) + 0.1, l7=E(7) + 0.1, l8=E(8) + 0.1, l9=E(9) + 0.1, l10=E(10) + 0.1, l11=E(11) + 0.1,
                      l12=E(12) + 0.1, l13=t13_one, end=dur - 0.2)
    film._timing_report = T.report()
    return film
