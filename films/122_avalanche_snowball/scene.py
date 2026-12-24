"""122 DEBT SNOWBALL VS AVALANCHE: WHICH ONE COSTS LESS?  Vertical Short (1080x1920) on this film's own world,
THE GOODS LINE AT DAWN (make_board.py textures): two railway lines seen side on, one above the other.

  UPPER LINE   AVALANCHE: runs along the top of a retaining wall of blue engineering brick, against a dawn sky (a
               parallax skyline and telegraph poles behind it)
  LOWER LINE   SNOWBALL: runs at the foot of the same wall
  TRAINS       a steam tank engine (blue AVALANCHE, orange SNOWBALL) hauling the SAME three open coal wagons, CARD
               24% / CAR 7% / LOAN 12%. A wagon's coal heap is its balance, to scale, month by month (facts.track(),
               one scale for every wagon: $9,000 = the full card heap). The train's ORDER is the method: the wagon
               right behind the engine gets the EXTRA (a gold board on the engine points back at it). On "highest
               rate" the avalanche re-orders its wagons (CARD hops to the front); the snowball's listed order
               (LOAN, CAR, CARD from the engine) already is smallest first.
  THE RACE     one milepost plate = one month. A paid-off wagon is stamped PAID OFF and lifted off the train, its
               month plate turns green, and the wagons behind roll up under the EXTRA board (its payment rolls into
               the next). Each train stops at its own buffer stop: DEBT-FREE, month 27 / month 28.
  INTEREST     two troughs of burning embers beyond the buffers, LENGTH to scale ($3,302 vs $4,303), aligned at one
               start so the snowball's extra ~$1,000 sticks out (bracket).
  TERMINUS     a red-brick terminus wall: the study notice, the two rule signs, the painted lesson.

Frame 0 is the END of the race (the cold open: two lone engines home, the two troughs, ABOUT $1,000 MORE). On line 2
the camera whips back down the line to the start (the trains reset there while off screen) and the race is replayed
in order. Line 14 ends on the terminus wall and the camera returns to the frame-0 key; the last 0.6 s hold it frame
by frame, so the Short loops on the same picture.

Every figure comes from facts.py (the old spec 070's simulate() and asserts, plus checks of every string shown).
World units are 4K px at zoom 1; a vertical frame at zoom z shows 3840/z x 6827/z. Every resting frame keeps its
lettering between 7 % and 65.5 % of the height and between 5 % and 88 % of the width; Band redraws a dark plain
surface below 65.5 % and above 6.6 % (captions, the fixed line and the player's icons sit on it).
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
CREAM = (244, 236, 216)          # enamel / signwriting cream
MUTE = (176, 186, 206)           # small notes (pale blue-grey)
GOLD = (248, 196, 64)            # money: the EXTRA, the budget
GOLD_INK = (44, 28, 6)           # dark lettering on gold
BLUE = (60, 124, 196)            # AVALANCHE
BLUE_D = (28, 62, 110)
ORANGE = (226, 120, 42)          # SNOWBALL
ORANGE_D = (120, 54, 14)
RED = (238, 86, 58)              # interest
GREEN = (72, 196, 116)           # paid off
GREEN_D = (22, 92, 50)
NAVY = (16, 28, 54)              # enamel sign ground
INK = (22, 26, 36)               # dark lettering on cream enamel
BAUX = (122, 54, 38)             # goods wagon bauxite
STEEL = (40, 42, 48)
BG = (6, 8, 14)
DIM = (4, 6, 12)

YU, DY = 0.0, 2700.0             # upper rail top; lower rail = YU + DY
YL = YU + DY
P = 470.0                        # world px per month (one milepost)
LOCO_L = 1700.0                  # engine length (buffer face to buffer face)
WB, WGAP = 920.0, 90.0           # wagon body length, gap between vehicles
WP = WB + WGAP                   # wagon pitch
WR = 105.0                       # wagon wheel radius
BODY_H = 600.0
BODY_B = 260.0                   # body bottom above the rail
HEAP_MAX = 560.0                 # heap height of the full card ($9,000)
HK = HEAP_MAX / 9000.0           # heap px per dollar (one scale for every wagon)
TK = 0.42                        # trough px per dollar of interest
XT0 = 13640.0                    # where both interest troughs start
XTERM = 16300.0                  # the terminus wall starts here
FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.085, 0.64       # a framed box sits between 8.5 % and 64 % of the height
LEFT_F, RIGHT_F = 0.06, 0.865    # ... and between 6 % and 86.5 % of the width
PAR = 0.62                       # skyline parallax (1 = fixed to the world, 0 = fixed to the camera)

NAMES = F.SHORT_TXT              # CARD, CAR, LOAN (index = facts DEBTS index)
RATES = F.RATE_TXT


def XM(m):
    return m * P


# ------------------------------------------------------------------ helpers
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
    """Cover rect with copies of img, each tw_ world px wide (drawImageRect tiles, never an image shader: an image
    shader is ~100x slower in this skia build)."""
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


def ca(rgb, a):
    return (int(rgb[0]), int(rgb[1]), int(rgb[2]), int(255 * max(0.0, min(1.0, a))))


def mix(a, b, k):
    return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))


def chips(c, res, rect, a, scale=600.0, ox=0.0, oy=0.0):
    """Knock enamel chips and scratches out of what was drawn in the current layer."""
    if a <= 0.01:
        return
    p = skia.Paint()
    p.setBlendMode(skia.BlendMode.kDstOut)
    p.setAlphaf(min(1.0, a))
    tile_rect(c, tex(res, "chips", 512), rect, scale, ox, oy, p)


def tinted(rgb_mul, add=(0, 0, 0), a=1.0):
    p = skia.Paint()
    r, g, b = (v / 255.0 for v in rgb_mul)
    p.setColorFilter(skia.ColorFilters.Matrix([r, 0, 0, 0, add[0] / 255, 0, g, 0, 0, add[1] / 255,
                                               0, 0, b, 0, add[2] / 255, 0, 0, 0, a, 0]))
    return p


def scale_at(c, sx, sy, px, py):
    c.translate(px, py); c.scale(sx, sy); c.translate(-px, -py)


def rrect(x0, y0, x1, y1, r):
    return skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y1), r, r)


def pchip(xs, ys):
    """Monotone cubic through (xs, ys), at rest at both ends: the race clock never runs backwards."""
    xs, ys = np.asarray(xs, float), np.asarray(ys, float)
    h = np.diff(xs); d = np.diff(ys) / h
    m = np.zeros(len(xs))
    for i in range(1, len(xs) - 1):
        if d[i - 1] * d[i] > 0:
            w1, w2 = 2 * h[i] + h[i - 1], h[i] + 2 * h[i - 1]
            m[i] = (w1 + w2) / (w1 / d[i - 1] + w2 / d[i])

    def f(x):
        if x <= xs[0]:
            return float(ys[0])
        if x >= xs[-1]:
            return float(ys[-1])
        i = int(np.searchsorted(xs, x) - 1)
        t = (x - xs[i]) / h[i]
        h00, h10, h01, h11 = 2 * t ** 3 - 3 * t ** 2 + 1, t ** 3 - 2 * t ** 2 + t, -2 * t ** 3 + 3 * t ** 2, t ** 3 - t ** 2
        return float(h00 * ys[i] + h10 * h[i] * m[i] + h01 * ys[i + 1] + h11 * h[i] * m[i + 1])
    return f


class It(Item):
    """Item with an AWAY window: away = (t_leave, t_back) dims it out from t_leave and brings it back from t_back."""
    away = None

    def fade(self, t):
        k = 1.0 if self.t_out is None else 1 - ramp(t, self.t_out, 0.4)
        if self.away:
            t0, t1 = self.away
            if t >= t0:
                k *= ramp(t, t1, 0.3) if (t1 is not None and t >= t1) else 1 - ramp(t, t0, 0.4)
        return k


# ------------------------------------------------------------------ the race clock
class Race:
    """One shared clock: M(t) = the month both trains are at (0..28). Before t_reset the film shows the END of the
    race (the cold open); from t_reset the trains wait at month 0; from t_go they run; each stops at its own last
    month (27 / 28). Wagon payoff times, lift-offs and close-ups are worked out once here."""

    def __init__(self, keys, t_reset, dur):
        self.t_reset, self.dur = t_reset, dur
        self.t_go = keys[0][0]
        self._m = pchip([k[0] for k in keys], [k[1] for k in keys])
        ts = np.arange(self.t_go, keys[-1][0] + 0.002, 0.002)
        self._tab = (ts, np.array([self._m(t) for t in ts]))
        self.t_end = keys[-1][0]

    def M(self, t):
        if t < self.t_reset:
            return 28.0
        if t < self.t_go:
            return 0.0
        return self._m(t)

    def t_at(self, m):
        """First time the clock reaches month m (on the run)."""
        ts, ms = self._tab
        i = int(np.searchsorted(ms, m - 1e-9))
        return float(ts[min(i, len(ts) - 1)])


# ------------------------------------------------------------------ the world (board)
class World(Board):
    """Sky, parallax skyline, telegraph poles, both trackbeds, the brick retaining wall with its coping and piers,
    the month plates, the buffer stops and the terminus wall: everything that never moves."""

    def __init__(self, race, film_dur):
        super().__init__("brick.png", tile=BOARD.BRICK_W)
        self.race, self.dur = race, film_dur
        rng = np.random.default_rng(1222)
        # skyline in "skyline space" (parallax): rectangles, roofs, chimneys, a gasholder, lit windows
        self.sky = []
        x = -30000.0
        while x < 48000:
            w = rng.uniform(500, 1500)
            h = rng.uniform(250, 1250) * (1.35 if rng.random() < 0.12 else 1.0)
            kind = rng.choice(["flat", "saw", "gable", "flat"])
            self.sky.append(("b", x, w, h, kind, rng.integers(0, 1 << 30)))
            if rng.random() < 0.22:
                self.sky.append(("ch", x + rng.uniform(0.2, 0.8) * w, rng.uniform(50, 90), h + rng.uniform(500, 1100), None, 0))
            if rng.random() < 0.05:
                self.sky.append(("gas", x + w * 0.5, rng.uniform(900, 1300), rng.uniform(700, 1000), None, 0))
            x += w + rng.uniform(-120, 160)

    # ---------------------------------------------------------------- pieces
    def _sky(self, c, res, v):
        top, bot = v.top(), min(v.bottom(), YU + 300)
        if bot <= top:
            return
        r = skia.Rect.MakeLTRB(v.left(), top, v.right(), bot)
        c.drawRect(r, lin(0, -7000, 0, YU + 100, [(6, 10, 26), (16, 24, 52), (44, 46, 86), (120, 78, 96), (214, 132, 92)],
                          [0.0, 0.35, 0.62, 0.86, 1.0]))
        # a warm glow low on the horizon, wandering a little along x
        g = skia.Paint(AntiAlias=True)
        g.setShader(skia.GradientShader.MakeRadial(skia.Point(6000, YU + 400), 9000,
                                                   [skia.Color(255, 176, 110, 70), skia.Color(255, 150, 100, 0)]))
        c.drawRect(r, g)

    def _skyline(self, c, res, v):
        cx = v.centerX()
        off = cx * (1 - PAR)                     # skyline x = world x - off
        base = YU + 60
        far = paint((30, 30, 56), 1.0)
        rim = paint((150, 96, 104), 0.55, stroke=14)
        win = paint((255, 196, 120), 0.75)
        for kind, x, w, h, sub, seed in self.sky:
            X = x + off
            if X + w < v.left() - 200 or X - 200 > v.right():
                continue
            if kind == "b":
                p = skia.Path()
                top = base - h
                p.moveTo(X, base)
                if sub == "saw":
                    n = max(2, int(w / 260))
                    p.lineTo(X, top)
                    for i in range(n):
                        xa = X + w * i / n
                        p.lineTo(xa + w / n * 0.7, top - 170)
                        p.lineTo(xa + w / n, top)
                elif sub == "gable":
                    p.lineTo(X, top); p.lineTo(X + w / 2, top - w * 0.22); p.lineTo(X + w, top)
                else:
                    p.lineTo(X, top); p.lineTo(X + w, top)
                p.lineTo(X + w, base); p.close()
                c.drawPath(p, far)
                c.drawLine(X, top, X + w, top, rim) if sub == "flat" else None
                r2 = np.random.default_rng(int(seed))
                for _ in range(int(w * h / 90000)):
                    if r2.random() < 0.16:
                        wx, wy = X + r2.uniform(60, w - 100), top + r2.uniform(80, h - 120)
                        c.drawRect(skia.Rect.MakeXYWH(wx, wy, 46, 60), win)
            elif kind == "ch":
                c.drawRect(skia.Rect.MakeLTRB(X - w / 2, base - h, X + w / 2, base), far)
                c.drawRect(skia.Rect.MakeLTRB(X - w / 2 - 12, base - h, X + w / 2 + 12, base - h + 40), far)
            elif kind == "gas":
                R = w / 2
                p = paint((36, 36, 64), 0.9, stroke=16)
                for k in range(7):
                    xx = X - R + 2 * R * k / 6
                    c.drawLine(xx, base, xx, base - h, p)
                for k in range(4):
                    yy = base - h * k / 3
                    c.drawLine(X - R, yy, X + R, yy, p)
                c.drawRect(skia.Rect.MakeLTRB(X - R * 0.92, base - h * 0.72, X + R * 0.92, base), paint((28, 28, 52), 0.95))

    def _poles(self, c, res, v):
        pitch = 1880.0
        k0, k1 = int(math.floor((v.left() - 400) / pitch)), int(math.ceil((v.right() + 400) / pitch))
        pole = paint((22, 20, 26), 1.0)
        wire = paint((26, 24, 32), 0.8, stroke=7)
        tops = []
        for k in range(k0, k1 + 1):
            x = k * pitch + 300
            if x > XTERM - 400 or x < -9000:
                continue
            c.drawRect(skia.Rect.MakeLTRB(x - 26, YU - 2350, x + 26, YU + 40), pole)
            for j, (yy, half) in enumerate(((YU - 2290, 300), (YU - 2110, 230))):
                c.drawRect(skia.Rect.MakeLTRB(x - half, yy, x + half, yy + 34), pole)
                for q in np.linspace(-half + 40, half - 40, 4 if j == 0 else 3):
                    c.drawCircle(x + q, yy - 18, 17, paint((70, 76, 92), 1.0))
            tops.append(x)
        for a, b in zip(tops, tops[1:]):
            for yy in (YU - 2308, YU - 2128):
                pth = skia.Path(); pth.moveTo(a, yy)
                pth.quadTo((a + b) / 2, yy + 120, b, yy)
                c.drawPath(pth, wire)

    def _trackbed(self, c, res, v, yr, x0, x1):
        """Ballast shoulder, sleeper ends and the rail seen side on, from x0 to x1."""
        L, R = max(v.left(), x0), min(v.right(), x1)
        if R <= L:
            return
        bal = tex(res, "ballast", 2048)
        c.save(); c.clipRect(skia.Rect.MakeLTRB(L, yr - 60, R, yr + 260))
        tile_rect(c, bal, skia.Rect.MakeLTRB(L, yr - 40, R, yr + 240), 2048.0, 0, yr - 40, th_=256.0)
        c.restore()
        sp = paint((34, 26, 22), 1.0)
        k0, k1 = int(math.floor(L / 190)), int(math.ceil(R / 190))
        for k in range(k0, k1 + 1):
            x = k * 190
            c.drawRect(skia.Rect.MakeLTRB(x - 44, yr + 6, x + 44, yr + 52), sp)
        c.drawRect(skia.Rect.MakeLTRB(L, yr - 4, R, yr + 16), paint((70, 64, 62), 1.0))      # chairs + web shadow
        c.drawRect(skia.Rect.MakeLTRB(L, yr - 34, R, yr - 4), paint((112, 112, 118), 1.0))    # rail head
        c.drawRect(skia.Rect.MakeLTRB(L, yr - 34, R, yr - 26), paint((214, 214, 222), 1.0))   # polished top

    def _wall(self, c, res, v, x0, x1, y0, y1, tint=None):
        L, R = max(v.left(), x0), min(v.right(), x1)
        T, B = max(v.top(), y0), min(v.bottom(), y1)
        if R <= L or B <= T:
            return
        img = tex(res, "brick", 2240)
        c.save(); c.clipRect(skia.Rect.MakeLTRB(L, T, R, B))
        tile_rect(c, img, skia.Rect.MakeLTRB(L, T, R, B), BOARD.BRICK_W, 0, 0, tint)
        c.restore()

    def _buffer(self, c, res, x, yr, lit):
        """A buffer stop: a timber beam on a steel frame, two buffers facing left, a lamp."""
        c.drawRect(skia.Rect.MakeLTRB(x + 30, yr - 520, x + 150, yr - 10), paint((44, 40, 40), 1.0))
        p = skia.Path(); p.moveTo(x + 150, yr - 480); p.lineTo(x + 420, yr - 10); p.lineTo(x + 360, yr - 10); p.lineTo(x + 120, yr - 430); p.close()
        c.drawPath(p, paint((40, 36, 36), 1.0))
        c.drawRect(skia.Rect.MakeLTRB(x - 10, yr - 520, x + 70, yr - 230), paint((170, 40, 34), 1.0))
        for yy in (yr - 470, yr - 290):
            pass
        c.drawRect(skia.Rect.MakeLTRB(x - 60, yr - 420, x, yr - 330), paint((30, 30, 34), 1.0))
        c.drawCircle(x + 90, yr - 590, 44, paint((255, 90, 60) if lit else (90, 40, 36), 1.0))
        if lit:
            c.drawCircle(x + 90, yr - 590, 120, paint((255, 90, 60), 0.25, blur=60))

    def _terminus(self, c, res, v):
        x0 = XTERM
        if v.right() < x0:
            return
        y0, y1 = YU - 5200, YL + 4200
        self._wall(c, res, v, x0, x0 + 9000, y0, y1, tint=tinted((330, 170, 140), (6, 0, 0)))
        # stone string courses and a cornice
        sc = tex(res, "stone", 2048)
        for yy in (YU - 4300, YU + 260, YL + 1500):
            tile_rect(c, sc, skia.Rect.MakeLTRB(max(v.left(), x0), yy, min(v.right(), x0 + 9000), yy + 200), 4096.0, 0, yy, th_=200.0)
        # the building's left corner: a stone quoin edge
        c.drawRect(skia.Rect.MakeLTRB(x0 - 40, y0, x0 + 160, y1), paint((0, 0, 0), 0.35, blur=40))
        for k in range(int((y1 - y0) / 300)):
            yy = y0 + k * 300
            wq = 360 if k % 2 == 0 else 240
            c.drawRect(skia.Rect.MakeLTRB(x0, yy + 6, x0 + wq, yy + 294), paint((132, 120, 104), 1.0))

    def draw(self, c, res, t):
        v = res.view
        c.drawRect(v, paint((8, 8, 12), 1.0))
        self._sky(c, res, v)
        if v.top() < YU + 100:
            self._skyline(c, res, v)
            self._poles(c, res, v)
        # retaining wall between the lines (behind the lower line), and below the lower line a dark cess
        self._wall(c, res, v, -9000, XTERM + 200, YU + 200, YL + 120)
        # piers: shallow brick piers every 2,350 px, lit on their left face
        pp = 2350.0
        for k in range(int(math.floor(v.left() / pp)) - 1, int(math.ceil(v.right() / pp)) + 1):
            x = k * pp + 900
            if x > XTERM - 300 or x < -9000:
                continue
            c.drawRect(skia.Rect.MakeLTRB(x, YU + 360, x + 260, YL - 40), paint((96, 100, 130), 0.10))
            c.drawRect(skia.Rect.MakeLTRB(x + 260, YU + 360, x + 330, YL - 40), paint((0, 0, 0), 0.35, blur=18))
            c.drawRect(skia.Rect.MakeLTRB(x - 8, YU + 360, x + 8, YL - 40), paint((150, 150, 170), 0.16))
        # the lower ground (cess) under the lower line
        g = skia.Rect.MakeLTRB(v.left(), YL + 120, v.right(), max(v.bottom(), YL + 200))
        c.drawRect(g, lin(0, YL + 120, 0, YL + 1400, [(34, 32, 34), (14, 14, 18)]))
        # coping on top of the wall (under the upper ballast)
        sc = tex(res, "stone", 2048)
        L, R = max(v.left(), -9000), min(v.right(), XTERM + 200)
        if R > L:
            tile_rect(c, sc, skia.Rect.MakeLTRB(L, YU + 200, R, YU + 380), 4096.0, 0, YU + 200, th_=180.0)
            c.drawRect(skia.Rect.MakeLTRB(L, YU + 380, R, YU + 440), lin(0, YU + 380, 0, YU + 440, [(0, 0, 0, 120), (0, 0, 0, 0)]))
        # upper trackbed sits on the wall; it ends a little past the avalanche's buffer stop
        self._trackbed(c, res, v, YU, -9000, XM(F.A["months"]) + 700)
        self._trackbed(c, res, v, YL, -9000, XM(F.S["months"]) + 700)
        for yr, xs in ((YU, XM(F.A["months"]) + 700), (YL, XM(F.S["months"]) + 700)):
            L_, R_ = max(v.left(), xs), min(v.right(), XTERM)
            if R_ > L_:
                c.save(); c.clipRect(skia.Rect.MakeLTRB(L_, yr - 60, R_, yr + 260))
                tile_rect(c, tex(res, "ballast", 2048), skia.Rect.MakeLTRB(L_, yr - 40, R_, yr + 240), 2048.0, 0, yr - 40, th_=256.0)
                c.restore()
        self._terminus(c, res, v)
        # one white tick post a month under each line (no numbers: the event months get green tags)
        for yr, last in ((YU + 420, F.A["months"]), (YL + 250, F.S["months"])):
            if v.top() > yr + 300 or v.bottom() < yr - 50:
                continue
            for m in range(0, last + 1):
                x = XM(m)
                if x < v.left() - 100 or x > v.right() + 100:
                    continue
                c.drawRect(skia.Rect.MakeLTRB(x - 18 + 8, yr + 12, x + 18 + 8, yr + 212), paint((0, 0, 0), 0.4, blur=8))
                c.drawRect(skia.Rect.MakeLTRB(x - 18, yr, x + 18, yr + 200), paint((214, 210, 198), 0.9))
                c.drawRect(skia.Rect.MakeLTRB(x - 18, yr, x + 18, yr + 40), paint((30, 30, 34), 0.9))
        # buffer stops at both ends of both lines
        for yr, xs, line in ((YU, F.A["months"], "A"), (YL, F.S["months"], "S")):
            self._buffer(c, res, XM(xs) + 18, yr, True)
        for yr in (YU, YL):
            c.save(); c.scale(-1, 1)
            self._buffer(c, res, -(-LOCO_L - 3 * WP - 140), yr, False)
            c.restore()


# ------------------------------------------------------------------ frame furniture
class Band(Item):
    """A dark plain band over the top (top=True: 0..y) or the bottom (y..1) of the frame, soft edge `soft`."""
    z = 95

    def __init__(self, y, soft, top, rgb):
        super().__init__(-5.0, None, None, False)
        self.y, self.soft, self.top, self.rgb = y, soft, top, rgb

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, H = size.width(), size.height()
        c.save(); c.resetMatrix()
        if self.top:
            y1, y2 = H * self.y, H * (self.y + self.soft)
            c.drawRect(skia.Rect.MakeLTRB(0, 0, W, y2), lin(0, y1, 0, y2, [ca(self.rgb, 1.0), ca(self.rgb, 0.0)]))
            c.drawRect(skia.Rect.MakeLTRB(0, 0, W, y1), paint(self.rgb, 1.0))
        else:
            y1, y2 = H * (self.y - self.soft), H * self.y
            c.drawRect(skia.Rect.MakeLTRB(0, y1, W, y2), lin(0, y1, 0, y2, [ca(self.rgb, 0.0), ca(self.rgb, 1.0)]))
            c.drawRect(skia.Rect.MakeLTRB(0, y2, W, H), paint(self.rgb, 1.0))
        c.restore()


class Disclaimer(Item):
    """The fixed line just above the caption band, all film long."""
    z = 97

    def __init__(self, text, frac_y=0.688, size_frac=0.0158):
        super().__init__(-5.0, None, None, False)
        self.text, self.fy, self.fs = text, frac_y, size_frac

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, H = size.width(), size.height()
        c.save(); c.resetMatrix()
        fs = min(H * self.fs, fit(res, self.text, 0.76 * W, "notes", 0.04))
        x, y = 0.465 * W, H * self.fy
        dtext(c, res, self.text, x, y, fs, "notes", paint((0, 0, 0), 0.85, blur=fs * 0.25), 0.04, "center")
        dtext(c, res, self.text, x, y, fs, "notes", paint((206, 214, 230), 0.92), 0.04, "center")
        c.restore()


# ------------------------------------------------------------------ enamel signs
class Enamel(It):
    """An enamel sign: rounded plate with a rim, rows of lettering; hangs on two chains from above (hang > 0) or is
    fixed to a wall. rows: [(text, size, font, rgb, t_land), ...]; a row with t_land > 0 shows an empty slot line
    until then (the placeholder) and then lands whole. The plate itself drops in at t_in (swinging) if t_in > 0."""
    z = 60

    def __init__(self, x, y, w, rows, t_in=-5.0, ground=NAVY, rim=CREAM, hang=0.0, pad=110.0, gap=90.0, t_out=None,
                 sound="click", gain=0.15, h=None, wear=0.45, glow=None, z=None):
        super().__init__(t_in, t_out, z, True)
        self.x, self.y, self.w, self.rows, self.ground, self.rim = x, y, w, rows, ground, rim
        self.hang, self.pad, self.gap, self.sound, self.gain, self.h_fixed, self.wear = hang, pad, gap, sound, gain, h, wear
        self.glow = glow
        self._lay = None

    def layout(self, res):
        if self._lay is None:
            ys, y = [], self.y + self.pad
            for text, size, font, rgb, tl in self.rows:
                s = min(size, fitsize(res, text, self.w - 2 * self.pad, font, 0.01))
                y += cap_h(res, font, s)
                ys.append((y, s))
                y += self.gap
            h = self.h_fixed or (y - self.gap + self.pad - self.y)
            self._lay = (ys, h)
        return self._lay

    def height(self, res):
        return self.layout(res)[1]

    def bounds(self, res):
        h = self.height(res)
        return skia.Rect.MakeLTRB(self.x - self.w / 2 - 200, self.y - self.hang - 300, self.x + self.w / 2 + 200, self.y + h + 300)

    def cues(self):
        out = []
        if self.sound and self.t_in > 0:
            out.append((self.sound, self.t_in + 0.12, self.gain, {}))
        for text, size, font, rgb, tl in self.rows:
            if tl > 0:
                out.append(("stamp", tl, 0.16, {}))
        return out

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        ys, h = self.layout(res)
        u = 1.0 if self.t_in <= 0 else ramp(t, self.t_in, 0.5)
        if u <= 0:
            return
        drop = (1 - ease_out_back(u, 1.2)) * -500 if self.t_in > 0 else 0.0
        sw = 0.0
        if self.t_in > 0:
            age = t - self.t_in
            sw = 1.6 * math.exp(-age * 2.4) * math.sin(age * 7.5) if age > 0 else 0.0
        x0, x1, y0 = self.x - self.w / 2, self.x + self.w / 2, self.y + drop
        c.save()
        c.rotate(sw, self.x, y0 - self.hang)
        if self.hang > 0:
            ch = paint((30, 30, 34), a, stroke=16)
            for xx in (x0 + self.w * 0.18, x1 - self.w * 0.18):
                c.drawLine(xx, y0 - self.hang, xx, y0 + 30, ch)
                for k in range(int(self.hang / 60)):
                    c.drawCircle(xx, y0 - k * 60 - 20, 14, paint((60, 60, 66), a, stroke=6))
        if self.glow:
            c.drawRRect(rrect(x0 - 80, y0 - 80, x1 + 80, y0 + h + 80, 120), paint(self.glow, 0.35 * a, blur=120))
        c.drawRRect(rrect(x0 + 18, y0 + 30, x1 + 18, y0 + h + 30, 70), paint((0, 0, 0), 0.5 * a, blur=26))
        box = skia.Rect.MakeLTRB(x0 - 20, y0 - 20, x1 + 20, y0 + h + 20)
        c.saveLayer(box, None)
        c.drawRRect(rrect(x0, y0, x1, y0 + h, 70), paint(self.ground, a))
        c.drawRRect(rrect(x0 + 34, y0 + 34, x1 - 34, y0 + h - 34, 46), paint(self.rim, a, stroke=16))
        for (text, size, font, rgb, tl), (yb, s) in zip(self.rows, ys):
            if tl > 0 and t < tl:
                wdt = tw(res, text, s, font, 0.01)
                c.drawRect(skia.Rect.MakeLTRB(self.x - wdt / 2, yb - 26, self.x + wdt / 2, yb - 8), paint(rgb, 0.28 * a))
                continue
            k = 1.0 if tl <= 0 else ramp(t, tl, 0.08)
            sc = 1.0 + (0.12 * (1 - ease_out_cubic(ramp(t, tl, 0.18))) if tl > 0 else 0.0)
            c.save(); scale_at(c, sc, sc, self.x, yb - s * 0.35)
            dtext(c, res, text, self.x, yb, s, font, paint(rgb, a * k), 0.01, "center")
            c.restore()
        chips(c, res, box, self.wear, scale=700.0, ox=self.x * 0.31, oy=self.y * 0.57)
        c.restore()
        c.restore()


class Painted(It):
    """Signwriting painted straight on the brick (a ghost sign): letters wiped on left to right from t_in."""
    z = 50

    def __init__(self, text, x, y, size, t_in=-5.0, rgb=CREAM, font="sign", dur=0.45, alpha=0.9, track=0.02, t_out=None):
        super().__init__(t_in, t_out, None, True)
        self.text, self.x, self.y, self.size, self.rgb, self.font, self.dur, self.alpha, self.track = text, x, y, size, rgb, font, dur, alpha, track

    def bounds(self, res):
        w = tw(res, self.text, self.size, self.font, self.track)
        return skia.Rect.MakeLTRB(self.x - w / 2 - 200, self.y - self.size - 200, self.x + w / 2 + 200, self.y + 300)

    def cues(self):
        return [("marker", self.t_in, 0.1, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        a = self.alpha * self.fade(t)
        u = 1.0 if self.t_in <= 0 else ramp(t, self.t_in, self.dur)
        if a <= 0 or u <= 0:
            return
        w = tw(res, self.text, self.size, self.font, self.track)
        x0 = self.x - w / 2
        box = skia.Rect.MakeLTRB(x0 - 100, self.y - self.size * 1.1, x0 + w + 100, self.y + self.size * 0.3)
        c.saveLayer(box, None)
        dtext(c, res, self.text, self.x, self.y, self.size, self.font, paint(self.rgb, a), self.track, "center")
        chips(c, res, box, 0.85, scale=520.0, ox=self.x * 0.21, oy=self.y * 0.43)
        if u < 1:
            soft = self.size * 0.6
            xe = x0 - soft + (w + 2 * soft) * ease_in_out(u)
            mp = lin(xe - soft, 0, xe, 0, [(0, 0, 0, 255), (0, 0, 0, 0)])
            mp.setBlendMode(skia.BlendMode.kDstIn)
            c.drawRect(box, mp)
        c.restore()


class Note(It):
    """Plain small lettering (with a soft shadow) on the scene: sources, captions on things."""
    z = 70

    def __init__(self, text, x, y, size, t_in=-5.0, rgb=MUTE, font="note", align="center", track=0.03, t_out=None, alpha=1.0):
        super().__init__(t_in, t_out, None, False)
        self.text, self.x, self.y, self.size, self.rgb, self.font, self.align, self.track, self.alpha = text, x, y, size, rgb, font, align, track, alpha

    def bounds(self, res):
        w = tw(res, self.text, self.size, self.font, self.track)
        return skia.Rect.MakeLTRB(self.x - w - 200, self.y - self.size - 200, self.x + w + 200, self.y + 300)

    def draw(self, c, res, t):
        a = self.alpha * self.fade(t) * (1.0 if self.t_in <= 0 else ramp(t, self.t_in, 0.3))
        if a <= 0:
            return
        dtext(c, res, self.text, self.x + 8, self.y + 12, self.size, self.font, paint((0, 0, 0), 0.7 * a, blur=self.size * 0.15), self.track, self.align)
        dtext(c, res, self.text, self.x, self.y, self.size, self.font, paint(self.rgb, a), self.track, self.align)


# ------------------------------------------------------------------ the trains
class Train(It):
    """A steam tank engine and its wagons on one line, driven by the shared Race clock.

    slots0: {debt k: slot} before the re-order (slot 0 = right behind the engine); slots1: after it (from t_sort,
    the hopping wagon rises over the others). A wagon's heap = its balance at the clock's month (rows). When a
    wagon's balance reaches zero it is stamped PAID OFF, lifted off, and the wagons behind roll up a slot."""
    z = 40

    def __init__(self, race, line, yr, name, color, color_d, rows, months, slots0, slots1, t_sort, t_extra, t_plac,
                 t_fold, hop, t_pick=None):
        super().__init__(-5.0, None, None, True)
        self.race, self.line, self.yr, self.name, self.col, self.col_d = race, line, yr, name, color, color_d
        self.rows, self.months = rows, months
        self.slots0, self.slots1, self.t_sort, self.t_extra = slots0, slots1, t_sort, t_extra
        self.t_plac, self.t_fold, self.hop, self.t_pick = t_plac, t_fold, hop, t_pick or {}
        pays = {k: next(m for m in range(len(rows)) if rows[m][k] <= 0) for k in range(3)}
        self.pay = pays
        self.t_paid = {k: race.t_at(pays[k]) for k in range(3)}
        self.puffs = []                       # (t_emit, x, y) along the run, filled by build()
        self.t_roll = None                    # (t0, t1): a gold arc from the first wagon to the next (line 7)

    # ---------------------------------------------------------------- state
    def M(self, t):
        return min(self.race.M(t), float(self.months))

    def front(self, t):
        return XM(self.M(t))

    def gone(self, k, t):
        """0..1: how far wagon k has lifted off (1 = gone). Before t_reset everything is gone (end state)."""
        if t < self.race.t_reset:
            return 1.0
        if t < self.race.t_go:
            return 0.0
        return ramp(t, self.t_paid[k] + 0.28, 0.55)

    def slot(self, k, t):
        """Fractional slot of wagon k (re-order animation + roll-up after lift-offs)."""
        s0 = self.slots0[k]
        s1 = self.slots1[k]
        if self.t_sort is None or t < self.t_sort or t < self.race.t_reset:
            base = s0 if (self.t_sort is None or t < self.t_sort) and t >= self.race.t_reset else s1
        else:
            u = ease_in_out(ramp(t, self.t_sort + (0.0 if k == self.hop else 0.12), 0.9 if k == self.hop else 0.7))
            base = s0 + (s1 - s0) * u
        if t < self.race.t_go:
            return base
        ahead = [j for j in range(3) if self.slots1[j] < s1]
        roll = sum(ease_in_out(ramp(t, self.t_paid[j] + 0.62, 0.5)) for j in ahead)
        return base - roll

    def lift_hop(self, k, t):
        """Vertical offset of the hopping wagon during the re-order (an arc over the others)."""
        if self.t_sort is None or k != self.hop or t < self.t_sort or t < self.race.t_reset:
            return 0.0
        u = ramp(t, self.t_sort, 0.9)
        return -980.0 * math.sin(math.pi * u) if 0 < u < 1 else 0.0

    def wagon_x(self, s, t):
        return self.front(t) - LOCO_L - WGAP / 2 - WB / 2 - s * WP

    def bounds(self, res):
        return None

    def cues(self):
        out = []
        for k in range(3):
            tp = self.t_paid[k]
            out.append(("stamp", tp + 0.05, 0.22, {}))
            out.append(("drop", tp + 0.3, 0.12, {}))
            if any(self.slots1[j] > self.slots1[k] and self.t_paid[j] > tp + 0.3 for j in range(3)):
                out.append(("slide", tp + 0.62, 0.08, {}))
        if self.t_sort is not None:
            out.append(("drop", self.t_sort, 0.16, {}))
            out.append(("stamp", self.t_sort + 0.86, 0.18, {}))
        out.append(("pop", self.t_extra, 0.22, {}))
        out.append(("shimmer", self.t_home(), 0.16, {}))
        for k, tp in self.t_plac.items():
            out.append(("click", tp, 0.16, {}))
        return out

    # ---------------------------------------------------------------- drawing
    def draw_wheel(self, c, x, y, r, ang, a, spokes=10, rim=(26, 26, 30)):
        c.drawCircle(x, y, r, paint(rim, a))
        c.drawCircle(x, y, r * 0.86, paint((52, 50, 52), a))
        sp = paint((22, 22, 26), a, stroke=r * 0.09)
        for i in range(spokes):
            th = ang + i * 2 * math.pi / spokes
            c.drawLine(x, y, x + math.cos(th) * r * 0.84, y + math.sin(th) * r * 0.84, sp)
        c.drawCircle(x, y, r * 0.86, paint((90, 88, 86), a * 0.6, stroke=r * 0.05))
        c.drawCircle(x, y, r * 0.2, paint((70, 68, 66), a))

    def draw_heap(self, c, res, x0, x1, ytop, h, a, seed):
        """A coal heap over the wagon's opening: area proportional to h (a fixed mound shape scaled vertically)."""
        if h <= 0.5:
            return
        n = 40
        rng = np.random.default_rng(seed)
        bumps = rng.uniform(-1, 1, n + 1)
        p = skia.Path()
        p.moveTo(x0, ytop + 2)
        for i in range(n + 1):
            u = i / n
            prof = (1 - abs(2 * u - 1) ** 1.8)
            y = ytop - h * (prof * 0.96 + 0.04) - min(h, 60) * 0.12 * bumps[i] * prof
            p.lineTo(x0 + (x1 - x0) * u, y)
        p.lineTo(x1, ytop + 2)
        p.close()
        c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True)
        r = p.computeTightBounds()
        tile_rect(c, tex(res, "coal", 1024), r, 520.0, x0 * 0.0, ytop, tinted((255, 255, 255), a=a))
        c.drawRect(r, lin(0, ytop - h, 0, ytop, [(255, 210, 170, int(36 * a)), (0, 0, 0, int(90 * a))]))
        c.restore()

    def draw_wagon(self, c, res, k, x, yr, t, a, ang):
        b0, b1 = x - WB / 2, x + WB / 2
        top = yr - BODY_B - BODY_H
        # wheels and chassis
        for wx in (b0 + 200, b1 - 200):
            self.draw_wheel(c, wx, yr - WR, WR, ang * (110 / WR), a, 8)
        c.drawRect(skia.Rect.MakeLTRB(b0 + 40, yr - BODY_B - 6, b1 - 40, yr - BODY_B + 54), paint((24, 24, 28), a))
        for bx, d in ((b0 - 40, 1), (b1 + 40, -1)):
            c.drawRect(skia.Rect.MakeLTRB(min(bx, bx + d * 40), yr - BODY_B + 2, max(bx, bx + d * 40), yr - BODY_B + 34), paint((40, 40, 44), a))
            c.drawRect(skia.Rect.MakeLTRB(min(bx, bx - d * 6), yr - BODY_B - 14, max(bx, bx - d * 6), yr - BODY_B + 50), paint((30, 30, 34), a))
        # heap (balance at the clock's month), drawn before the body so the body's rim covers its foot
        bal = F.bal_at(self.rows, k, self.M(t)) if t >= self.race.t_reset else 0.0
        self.draw_heap(c, res, b0 + 26, b1 - 26, top + 10, bal * HK, a, 17 + k * 5)
        # body: bauxite planks, steel strapping, a side door
        body = skia.Rect.MakeLTRB(b0, top, b1, yr - BODY_B)
        c.drawRect(body.makeOffset(16, 20), paint((0, 0, 0), 0.35 * a, blur=16))
        c.save(); c.clipRect(body)
        tile_rect(c, tex(res, "plank", 1024), body, 1024.0, 0, top, tinted((255, 255, 255), a=a))
        c.restore()
        strap = paint((26, 24, 24), a)
        for sx in (b0, b1 - 44, x - 22):
            c.drawRect(skia.Rect.MakeLTRB(sx, top, sx + 44, yr - BODY_B), strap)
        c.drawRect(skia.Rect.MakeLTRB(b0, top, b1, top + 34), paint((36, 32, 30), a))
        c.drawRect(skia.Rect.MakeLTRB(b0, top, b1, top + 8), paint((120, 110, 100), 0.6 * a))
        # stencils: name and rate
        s1, s2 = 200.0, 290.0
        cx = x
        y1 = top + 70 + cap_h(res, "sten", s1)
        y2 = y1 + 70 + cap_h(res, "sten", s2)
        ink = paint((236, 230, 214), 0.92 * a)
        dtext(c, res, NAMES[k], cx, y1, min(s1, fitsize(res, NAMES[k], WB - 160, "sten")), "sten", ink, 0.0, "center")
        dtext(c, res, RATES[k], cx, y2, min(s2, fitsize(res, RATES[k], WB - 160, "sten")), "sten", ink, 0.0, "center")

    def draw_paid(self, c, res, x, top, a, u):
        """The green PAID OFF stamp slammed on the body."""
        if u <= 0:
            return
        sc = 1.0 + 0.5 * (1 - ease_out_cubic(min(1.0, u * 3)))
        c.save(); c.translate(x, top + BODY_H * 0.5); c.rotate(-7); c.scale(sc, sc)
        w, h = 820.0, 300.0
        c.drawRRect(rrect(-w / 2, -h / 2, w / 2, h / 2, 40), paint((240, 250, 240), 0.96 * a))
        c.drawRRect(rrect(-w / 2 + 22, -h / 2 + 22, w / 2 - 22, h / 2 - 22, 26), paint(GREEN_D, a, stroke=14))
        s = 210
        dtext(c, res, "PAID OFF", 0, cap_h(res, "sign", s) / 2, s, "sign", paint(GREEN_D, a), 0.02, "center")
        c.restore()

    def draw_loco(self, c, res, xf, yr, a, ang, t):
        col, cd = self.col, self.col_d
        x0 = xf - LOCO_L
        tank0, tank1 = x0 + 330, xf - 250
        rp = yr - 330
        # wheels: three coupled drivers + a trailing pony
        drv = [x0 + 560, x0 + 960, x0 + 1360]
        for wx in drv:
            self.draw_wheel(c, wx, yr - 150, 150, ang * (110 / 150), a, 12, rim=(30, 28, 30))
        self.draw_wheel(c, x0 + 190, yr - 92, 92, ang * (110 / 92), a, 8)
        crank = ang * (110 / 150)
        ox, oy = math.cos(crank) * 62, math.sin(crank) * 62
        c.drawLine(drv[0] + ox, yr - 150 + oy, drv[2] + ox, yr - 150 + oy, paint((150, 150, 156), a, stroke=26))
        for wx in drv:
            c.drawCircle(wx + ox, yr - 150 + oy, 22, paint((180, 180, 186), a))
        # frames, running plate, cylinder
        c.drawRect(skia.Rect.MakeLTRB(x0 + 40, rp, xf - 40, rp + 70), paint((20, 20, 24), a))
        c.drawRect(skia.Rect.MakeLTRB(xf - 470, rp + 40, xf - 160, yr - 170), paint(cd, a))
        c.drawRect(skia.Rect.MakeLTRB(xf - 470, rp + 40, xf - 160, rp + 62), paint((255, 255, 255), 0.12 * a))
        # buffer beams and buffers
        for bx, d in ((x0, -1), (xf, 1)):
            c.drawRect(skia.Rect.MakeLTRB(min(bx, bx - d * 70), rp - 30, max(bx, bx - d * 70), rp + 120), paint((170, 40, 34), a))
            c.drawRect(skia.Rect.MakeLTRB(min(bx, bx + d * 10), rp + 10, max(bx, bx + d * 10), rp + 80), paint((40, 40, 44), a))
        # boiler (above the tank line), smokebox, chimney, dome, safety valves
        btop = yr - 1060
        c.drawRRect(rrect(tank0 - 60, btop, xf - 140, rp - 200, 140), paint(mix(col, (0, 0, 0), 0.25), a))
        c.drawRect(skia.Rect.MakeLTRB(xf - 360, btop - 10, xf - 110, rp), paint((26, 26, 30), a))
        c.drawRRect(rrect(xf - 380, btop - 20, xf - 340, rp, 10), paint((60, 60, 66), a))
        c.drawRect(skia.Rect.MakeLTRB(xf - 300, yr - 1390, xf - 170, btop + 10), paint((24, 24, 28), a))
        c.drawRect(skia.Rect.MakeLTRB(xf - 324, yr - 1410, xf - 146, yr - 1366), paint((34, 34, 38), a))
        c.drawRRect(rrect(x0 + 860, yr - 1190, x0 + 1060, btop + 20, 90), paint(mix(col, (0, 0, 0), 0.15), a))
        c.drawRRect(rrect(x0 + 880, yr - 1186, x0 + 1040, yr - 1150, 18), paint((255, 255, 255), 0.18 * a))
        c.drawRect(skia.Rect.MakeLTRB(x0 + 560, yr - 1150, x0 + 600, btop), paint((200, 170, 90), a))
        # side tank with the engine's name
        tank = skia.Rect.MakeLTRB(tank0, yr - 930, tank1, rp)
        c.drawRRect(rrect(tank0, yr - 930, tank1, rp, 30), paint(col, a))
        c.drawRect(skia.Rect.MakeLTRB(tank0, yr - 930, tank1, yr - 880), paint((255, 255, 255), 0.16 * a))
        c.drawRect(skia.Rect.MakeLTRB(tank0, rp - 60, tank1, rp), paint((0, 0, 0), 0.2 * a))
        c.drawRRect(rrect(tank0 + 40, yr - 890, tank1 - 40, rp - 40, 18), paint(CREAM, 0.75 * a, stroke=10))
        s = min(300.0, fitsize(res, self.name, tank1 - tank0 - 120, "sign", 0.01))
        ty = (yr - 890 + rp - 40) / 2 + cap_h(res, "sign", s) / 2
        dtext(c, res, self.name, (tank0 + tank1) / 2 + 6, ty + 10, s, "sign", paint((0, 0, 0), 0.35 * a, blur=10), 0.01, "center")
        dtext(c, res, self.name, (tank0 + tank1) / 2, ty, s, "sign", paint(CREAM, a), 0.01, "center")
        # cab with a window and roof; coal bunker behind
        c.drawRect(skia.Rect.MakeLTRB(x0 + 40, yr - 860, x0 + 330, rp), paint(mix(col, (0, 0, 0), 0.1), a))
        c.drawRect(skia.Rect.MakeLTRB(x0 + 40, yr - 1180, x0 + 330, yr - 860), paint(mix(col, (0, 0, 0), 0.1), a))
        c.drawRRect(rrect(x0 + 110, yr - 1110, x0 + 270, yr - 930, 50), paint((255, 206, 140), 0.85 * a))
        c.drawRRect(rrect(x0 + 10, yr - 1230, x0 + 380, yr - 1176, 20), paint((26, 26, 30), a))
        c.drawRect(skia.Rect.MakeLTRB(x0 + 40, yr - 900, x0 + 330, yr - 860), paint((0, 0, 0), 0.25 * a))

    def t_home(self):
        return max(self.t_paid.values()) + 0.3

    def draw_extra(self, c, res, xf, yr, t, a):
        """The board on the engine's bunker: gold EXTRA pointing back at the wagon right behind the engine (from
        t_extra), flipping to a green DEBT-FREE when the last wagon is lifted (and in the cold open)."""
        home = t < self.race.t_reset or t >= self.t_home()
        if not home and (self.t_extra is None or t < self.t_extra):
            return
        if home:
            u = 1.0 if t < self.race.t_reset else ramp(t, self.t_home(), 0.3)
            flip = abs(math.cos(math.pi * min(1.0, u)))
            if u < 0.5:
                kind, sx = "extra", flip
            else:
                kind, sx = "free", flip
        else:
            kind, sx = "extra", ease_out_back(ramp(t, self.t_extra, 0.35), 1.6)
        x0 = xf - LOCO_L
        h = 290.0
        by1 = yr - 1250
        by0 = by1 - h
        if kind == "extra":
            c.drawLine(x0 + 200, yr - 1220, x0 + 200, by1, paint((30, 30, 34), a, stroke=26))
        c.save()
        if kind == "extra":
            w = 760.0
            bx1 = x0 + 300
            bx0 = bx1 - w
            scale_at(c, sx, sx, bx1, by1)
            p = skia.Path()
            p.moveTo(bx0 - 150, (by0 + by1) / 2); p.lineTo(bx0 + 10, by0); p.lineTo(bx1, by0); p.lineTo(bx1, by1); p.lineTo(bx0 + 10, by1); p.close()
            c.drawRRect(rrect(bx0 + 14, by0 + 24, bx1 + 14, by1 + 24, 40), paint((0, 0, 0), 0.45 * a, blur=20))
            c.drawPath(p, paint(GOLD, a))
            c.drawPath(p, paint((255, 236, 170), 0.6 * a, stroke=12))
            s = 210
            dtext(c, res, "EXTRA", (bx0 + bx1) / 2 + 20, (by0 + by1) / 2 + cap_h(res, "sign", s) / 2, s, "sign", paint(GOLD_INK, a), 0.03, "center")
        else:
            bx0, bx1 = x0 + 200, x0 + 1400
            by0, by1 = yr - 1850, yr - 1540
            for px in (bx0 + 170, bx1 - 170):
                c.drawLine(px, by1, px, yr - 1050, paint((30, 30, 34), a, stroke=24))
            scale_at(c, 1.0, max(0.02, sx), (bx0 + bx1) / 2, (by0 + by1) / 2)
            c.drawRRect(rrect(bx0 + 14, by0 + 24, bx1 + 14, by1 + 24, 40), paint((0, 0, 0), 0.45 * a, blur=20))
            c.drawRRect(rrect(bx0, by0, bx1, by1, 40), paint(GREEN_D, a))
            c.drawRRect(rrect(bx0 + 20, by0 + 20, bx1 - 20, by1 - 20, 26), paint(CREAM, 0.85 * a, stroke=10))
            s = min(240.0, fitsize(res, "DEBT-FREE", bx1 - bx0 - 140, "sign", 0.02))
            dtext(c, res, "DEBT-FREE", (bx0 + bx1) / 2, (by0 + by1) / 2 + cap_h(res, "sign", s) / 2, s, "sign", paint(CREAM, a), 0.02, "center")
        c.restore()

    def draw_roll(self, c, res, t, a):
        """Line 7: a dashed gold arc drawn from the wagon behind the engine to the next one (its payment rolls on)."""
        if not self.t_roll or not (self.t_roll[0] <= t < self.t_roll[1] + 0.4):
            return
        u = ease_in_out(ramp(t, self.t_roll[0], 0.6))
        al = a * (1 - ramp(t, self.t_roll[1], 0.4))
        if u <= 0 or al <= 0:
            return
        xa, xb = self.wagon_x(0, t) - 120, self.wagon_x(1, t) + 120
        y0 = self.yr - BODY_B - BODY_H - 620
        p = skia.Path()
        p.moveTo(xa, y0); p.cubicTo(xa - 220, y0 - 380, xb + 220, y0 - 380, xb, y0)
        seg = skia.Path()
        pm = skia.PathMeasure(p, False)
        L_ = pm.getLength()
        pm.getSegment(0, L_ * u, seg, True)
        dash = skia.Paint(AntiAlias=True, Color=skia.Color(*ca(GOLD, al)), Style=skia.Paint.kStroke_Style, StrokeWidth=26,
                          StrokeCap=skia.Paint.kRound_Cap)
        dash.setPathEffect(skia.DashPathEffect.Make([70, 55], 0))
        c.drawPath(seg, dash)
        pos = pm.getPosTan(L_ * u)
        if pos:
            (px, py), (tx, ty) = (pos[0].x(), pos[0].y()), (pos[1].x(), pos[1].y())
            n = math.hypot(tx, ty) or 1
            tx, ty = tx / n, ty / n
            hd = skia.Path()
            hd.moveTo(px + tx * 70, py + ty * 70)
            hd.lineTo(px - tx * 40 - ty * 60, py - ty * 40 + tx * 60)
            hd.lineTo(px - tx * 40 + ty * 60, py - ty * 40 - tx * 60)
            hd.close()
            c.drawPath(hd, paint(GOLD, al))

    def draw_placard(self, c, res, k, x, yr, t, a):
        """Lines 2-4: a gold balance placard on a stake in each wagon's coal; folds down when the train starts."""
        tp = self.t_plac.get(k)
        if tp is None or t < self.race.t_reset or t < tp:
            return
        u = ease_out_back(ramp(t, tp, 0.35), 1.5)
        f = 1.0 - ease_in_out(ramp(t, self.t_fold, 0.35))
        if f <= 0:
            return
        top = yr - BODY_B - BODY_H
        sy = top - 1180
        w, h = 700.0, 300.0
        c.save(); scale_at(c, 1.0, u * f, x, top)
        c.drawLine(x, top - 40, x, sy + h, paint((40, 36, 32), a, stroke=22))
        c.drawRRect(rrect(x - w / 2 + 12, sy + 22, x + w / 2 + 12, sy + h + 22, 36), paint((0, 0, 0), 0.4 * a, blur=18))
        c.drawRRect(rrect(x - w / 2, sy, x + w / 2, sy + h, 36), paint(GOLD, a))
        c.drawRRect(rrect(x - w / 2 + 20, sy + 20, x + w / 2 - 20, sy + h - 20, 24), paint(GOLD_INK, 0.7 * a, stroke=8))
        txt = F.BAL_TXT[k]
        s = min(220.0, fitsize(res, txt, w - 120, "sign", 0.01))
        dtext(c, res, txt, x, sy + h / 2 + cap_h(res, "sign", s) / 2, s, "sign", paint(GOLD_INK, a), 0.01, "center")
        c.restore()

    def draw_puffs(self, c, res, t, a):
        img = tex(res, "smoke", 256)
        life = 1.7
        for te, x, y in self.puffs:
            age = t - te
            if age < 0 or age > life:
                continue
            k = age / life
            r = 110 + 330 * k ** 0.7
            al = 0.5 * (1 - k) ** 1.6 * min(1.0, age * 8) * a
            xx, yy = x - 160 * age, y - 330 * age + 60 * age * age
            c.drawImageRect(img, skia.Rect.MakeLTRB(xx - r, yy - r, xx + r, yy + r), SAMPLING, tinted((235, 222, 214), a=al))
        # idle wisps (periodic, so frame 0 and the last frame match)
        n = max(1, round(self.race.dur / 1.9))
        T = self.race.dur / n
        xf = self.front(t)
        cx, cy = xf - 235, self.yr - 1420
        for j in range(3):
            ph = ((t / T) + j / 3.0) % 1.0
            r = 70 + 220 * ph
            al = 0.28 * math.sin(math.pi * ph) * a
            c.drawImageRect(img, skia.Rect.MakeLTRB(cx - 60 * ph * 3 - r, cy - 520 * ph - r, cx - 60 * ph * 3 + r, cy - 520 * ph + r),
                            SAMPLING, tinted((228, 220, 214), a=al))

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        yr = self.yr
        xf = self.front(t)
        ang = (xf - XM(0)) / 110.0
        v = res.view
        if xf + 500 < v.left() or xf - LOCO_L - 3 * WP - 400 > v.right():
            self.draw_puffs(c, res, t, a)
            return
        order = sorted(range(3), key=lambda k: -self.slot(k, t))
        for k in order:
            g = self.gone(k, t)
            if g >= 1.0:
                continue
            s = self.slot(k, t)
            x = self.wagon_x(s, t)
            dy = -420 * ease_out_cubic(g) + self.lift_hop(k, t)
            al = a * (1 - g) ** 1.2
            c.save(); c.translate(0, dy)
            self.draw_wagon(c, res, k, x, yr, t, al, ang)
            top = yr - BODY_B - BODY_H
            if t >= self.race.t_go:
                us = ramp(t, self.t_paid[k] + 0.02, 0.18)
                self.draw_paid(c, res, x, top, al, us)
            self.draw_placard(c, res, k, x, yr, t, al)
            pk = self.t_pick.get(k)
            if pk and pk[0] <= t < pk[1]:
                q = math.sin(math.pi * ramp(t, pk[0], pk[1] - pk[0]))
                c.drawRect(skia.Rect.MakeLTRB(x - WB / 2 - 30, top - 30, x + WB / 2 + 30, yr - BODY_B + 30), paint(GOLD, 0.9 * q * al, stroke=24))
            c.restore()
        self.draw_loco(c, res, xf, yr, a, ang, t)
        self.draw_extra(c, res, xf, yr, t, a)
        self.draw_roll(c, res, t, a)
        self.draw_puffs(c, res, t, a)


# ------------------------------------------------------------------ interest troughs
class Trough(It):
    """A brick trough of burning embers, its LENGTH proportional to the interest paid (one scale for both)."""
    z = 30
    WALL, MOUND = 330.0, 420.0

    def __init__(self, x0, yr, dollars, label, label_rgb, race=None, t_label=None):
        super().__init__(-5.0, None, None, False)
        self.x0, self.yr, self.len, self.label, self.lrgb = x0, yr, dollars * TK, label, label_rgb
        self.race, self.t_label = race, t_label

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 400, self.yr - 1300, self.x0 + self.len + 400, self.yr + 300)

    def draw(self, c, res, t):
        a = self.fade(t)
        x0, x1, yr = self.x0, self.x0 + self.len, self.yr
        top = yr - self.WALL
        p = skia.Path()
        n = 60
        rng = np.random.default_rng(int(self.len))
        p.moveTo(x0 + 30, top + 4)
        for i in range(n + 1):
            u = i / n
            edge = min(1.0, min(u, 1 - u) * self.len / 260)
            p.lineTo(x0 + 30 + (x1 - x0 - 60) * u, top - self.MOUND * edge ** 0.55 - 22 * rng.uniform(-1, 1) * edge)
        p.lineTo(x1 - 30, top + 4); p.close()
        flick = 0.88 + 0.12 * math.sin(t * 9.0) * math.sin(t * 3.3 + 1)
        c.drawPath(p, paint((255, 96, 40), 0.55 * a * flick, blur=140))
        c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True)
        r = p.computeTightBounds()
        tile_rect(c, tex(res, "embers", 1024), r, 480.0, 0, top - 400, tinted((330, 300, 300), (10, 0, 0), a=a))
        c.drawRect(r, lin(0, top - self.MOUND, 0, top, [(255, 150, 60, int(70 * a * flick)), (255, 80, 30, int(20 * a))]))
        c.restore()
        face = skia.Rect.MakeLTRB(x0, top, x1, yr)
        c.save(); c.clipRect(face)
        tile_rect(c, tex(res, "brick", 2240), face, BOARD.BRICK_W, 0, 0, tinted((300, 230, 220)))
        c.drawRect(face, lin(0, top, 0, top + 120, [(255, 110, 40, int(90 * a * flick)), (255, 110, 40, 0)]))
        c.restore()
        c.drawRect(skia.Rect.MakeLTRB(x0 - 20, top - 20, x1 + 20, top + 40), paint((120, 110, 96), a))
        c.drawRect(skia.Rect.MakeLTRB(x0 - 20, top - 20, x1 + 20, top - 8), paint((210, 196, 170), 0.7 * a))
        k = 1.0
        if self.race is not None and t >= self.race.t_reset:
            k = ramp(t, self.t_label, 0.3)
        if k > 0:
            s = 200
            yb = top + (self.WALL + cap_h(res, "note", s)) / 2
            dtext(c, res, self.label, x1 - 150 + 6, yb + 8, s, "note", paint((0, 0, 0), 0.6 * a * k, blur=10), 0.06, "right")
            dtext(c, res, self.label, x1 - 150, yb, s, "note", paint(self.lrgb, a * k), 0.06, "right")


class Bracket(It):
    """The snowball's extra interest marked on its trough: a dashed drop line from where the avalanche's trough ends,
    a bracket over the extra part and the label above it (on the wall, with a leader). Shown in the cold open and
    again from t_show (hidden while the race is replayed)."""
    z = 66

    def __init__(self, xa, xs, y_upper, y_lower, y_label, text, race, t_show):
        super().__init__(-5.0, None, None, True)
        self.xa, self.xs, self.yu, self.yl, self.ylab, self.text, self.race, self.t_show = xa, xs, y_upper, y_lower, y_label, text, race, t_show

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.xa - 2500, self.yu - 400, self.xs + 2500, self.yl + 400)

    def cues(self):
        return [("marker", self.t_show, 0.12, {})]

    def draw(self, c, res, t):
        k = 1.0 if t < self.race.t_reset else ease_out_cubic(ramp(t, self.t_show, 0.35))
        a = self.fade(t) * k
        if a <= 0:
            return
        dash = skia.Paint(AntiAlias=True, Color=skia.Color(*ca(CREAM, 0.75 * a)), Style=skia.Paint.kStroke_Style, StrokeWidth=14)
        dash.setPathEffect(skia.DashPathEffect.Make([60, 50], 0))
        c.drawCircle(self.xa, self.yu, 26, paint(CREAM, 0.8 * a))
        cap = cap_h(res, "sign", 320)
        c.drawLine(self.xa, self.yu, self.xa, self.ylab - cap - 70, dash)
        c.drawLine(self.xa, self.ylab + 70, self.xa, self.yl, dash)
        yb = self.yl
        pth = skia.Path()
        pth.moveTo(self.xa, yb + 90); pth.lineTo(self.xa, yb); pth.lineTo(self.xs, yb); pth.lineTo(self.xs, yb + 90)
        c.drawPath(pth, paint(RED, a, stroke=22))
        s = 320
        w = tw(res, self.text, s, "sign", 0.01)
        xm = (self.xa + self.xs) / 2
        xt = self.xs + 360 - w / 2
        c.drawLine(xm, yb - 10, xm, self.ylab + 60, paint(RED, a, stroke=14))
        dtext(c, res, self.text, xt + 8, self.ylab + 12, s, "sign", paint((0, 0, 0), 0.6 * a, blur=16), 0.01, "center")
        dtext(c, res, self.text, xt, self.ylab, s, "sign", paint(RED, a), 0.01, "center")


class NumPlate(It):
    """A figure on an enamel plate that hangs on a hook: an empty slot line until t_land, then the figure lands
    whole (never a passing value); lifted off again at t_off (so the loop's last frame matches frame 0)."""
    z = 64

    def __init__(self, text, x, y, w, h, t_land, t_off, ground=NAVY, ink=CREAM, size=250, head=None, t_show=None):
        super().__init__(-5.0, None, None, True)
        self.text, self.x, self.y, self.w, self.h, self.t_land, self.t_off = text, x, y, w, h, t_land, t_off
        self.ground, self.ink, self.size, self.head = ground, ink, size, head
        self.t_show = t_show if t_show is not None else t_land - 1.6

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w, self.y - 800, self.x + self.w, self.y + self.h + 300)

    def cues(self):
        return [("stamp", self.t_land, 0.26, {})]

    def draw(self, c, res, t):
        if t < self.t_show or t > self.t_off + 0.45:
            return
        a = self.fade(t) * min(ramp(t, self.t_show, 0.2), 1 - ramp(t, self.t_off, 0.4))
        if a <= 0:
            return
        lift = -500 * ease_in_out(ramp(t, self.t_off, 0.4))
        x0, x1, y0, y1 = self.x - self.w / 2, self.x + self.w / 2, self.y + lift, self.y + self.h + lift
        c.drawRRect(rrect(x0 + 14, y0 + 24, x1 + 14, y1 + 24, 40), paint((0, 0, 0), 0.5 * a, blur=20))
        c.drawRRect(rrect(x0, y0, x1, y1, 40), paint(self.ground, a))
        c.drawRRect(rrect(x0 + 22, y0 + 22, x1 - 22, y1 - 22, 26), paint(self.ink, 0.8 * a, stroke=10))
        if t < self.t_land:
            c.drawRect(skia.Rect.MakeLTRB(x0 + 120, (y0 + y1) / 2 + 40, x1 - 120, (y0 + y1) / 2 + 60), paint(self.ink, 0.3 * a))
            return
        k = ramp(t, self.t_land, 0.08)
        sc = 1 + 0.15 * (1 - ease_out_cubic(ramp(t, self.t_land, 0.2)))
        s = min(self.size, fitsize(res, self.text, self.w - 120, "sign", 0.01))
        c.save(); scale_at(c, sc, sc, self.x,  (y0 + y1) / 2)
        dtext(c, res, self.text, self.x, (y0 + y1) / 2 + cap_h(res, "sign", s) / 2, s, "sign", paint(self.ink, a * k), 0.01, "center")
        c.restore()


class PaidTag(It):
    """A green tag left in the world where a wagon (or two) was lifted off: MONTH n / <names> PAID OFF (stays a while
    once the debt is gone; before t_reset, the cold open, it is not drawn: frame 0 never shows it)."""
    z = 35

    def __init__(self, x, y, t_on, race, month, names, t_out=None):
        super().__init__(-5.0, t_out, None, False)
        self.x, self.y, self.t_on, self.race, self.month, self.names = x, y, t_on, race, month, names
        self.l1, self.l2 = f"MONTH {month}", f"{names} PAID OFF"

    def size(self, res):
        s1, s2 = 230, 150
        w = max(tw(res, self.l1, s1, "sign", 0.02), tw(res, self.l2, s2, "note", 0.05)) + 150
        return w, 470.0, s1, s2

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 900, self.y - 100, self.x + 900, self.y + 700)

    def draw(self, c, res, t):
        if t < self.race.t_reset or t < self.t_on:
            return
        u = ease_out_back(ramp(t, self.t_on, 0.3), 1.3)
        a = self.fade(t) * min(1.0, ramp(t, self.t_on, 0.12))
        w, h, s1, s2 = self.size(res)
        x0, x1, y0, y1 = self.x - w / 2, self.x + w / 2, self.y, self.y + h
        c.save(); scale_at(c, u, u, self.x, self.y)
        c.drawLine(self.x, self.y - 60, self.x, y0 + 10, paint((180, 180, 170), a, stroke=10))
        c.drawRRect(rrect(x0 + 12, y0 + 20, x1 + 12, y1 + 20, 34), paint((0, 0, 0), 0.45 * a, blur=18))
        c.drawRRect(rrect(x0, y0, x1, y1, 34), paint(GREEN, a))
        c.drawRRect(rrect(x0 + 18, y0 + 18, x1 - 18, y1 - 18, 22), paint((236, 255, 240), 0.8 * a, stroke=9))
        dtext(c, res, self.l1, self.x, y0 + 50 + cap_h(res, "sign", s1), s1, "sign", paint((6, 36, 18), a), 0.02, "center")
        dtext(c, res, self.l2, self.x, y1 - 62, s2, "note", paint((6, 36, 18), a), 0.05, "center")
        c.restore()


# ------------------------------------------------------------------ build
def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    BOARD.make()
    look = dict(board="brick.png", bg=BG, grade=(1.02, 1.0, 1.0), grain=0.018, glow=0.28, vignette=0.55, curve=0.16, dim=DIM)
    film = Film(dur, fps=30, look=look)
    kit.use_look("night")
    film.fade_in, film.fade_out = 0.0, 0.0                       # the last frame IS the first frame
    film.room_tone = [[0, dur]]
    add = film.add
    res = doc.res()
    film._frames = []

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.3, zmax=1.6, radius=None, anchor="center"):
        """Camera key that frames the world box x0..x1, y0..y1 between LEFT_F..RIGHT_F and TOP_F..BOT_F of the frame."""
        zw, zh = (RIGHT_F - LEFT_F) * FW / (x1 - x0), (BOT_F - TOP_F) * FH / (y1 - y0)
        z = min(zmax, zw, zh) * k
        film._frames.append((round(t, 2), round(zw, 3), round(zh, 3)))
        cx = (x0 + x1) / 2 + (0.5 - (LEFT_F + RIGHT_F) / 2) * FW / z
        cy = (y0 + y1) / 2 + (0.5 - (TOP_F + BOT_F) / 2) * FH / z
        if anchor == "top":
            cy = y0 + (0.5 - TOP_F) * FH / z
        film.cam(t, cx, cy, z, rot)
        lx, ly = light or ((x0 + x1) / 2, (y0 + y1) / 2)
        film.focus(t, lx, ly, radius or 0.6 * FH / z, strength)
        return z

    # ============================================================ the race clock
    t_go = L(7) - 0.12
    t7 = W(8, "seven") - 0.02
    t24 = W(9, "twenty-four") + 0.12
    t27 = W(10, "twenty-seven") + 0.1
    t28 = W(10, "twenty-eight") + 0.12
    keys = [(t_go, 0.0), (t7, 7.0), (t7 + 0.6, 7.3), (t24, 24.0), (t27, 27.0), (t28, 28.0)]
    # the cold open ends while the camera whips back down the line (both ends off screen): see t_reset below
    t_whip0 = L(2) - 0.22
    t_whip1 = W(2, "credit") - 0.1
    t_reset = (t_whip0 + t_whip1) / 2
    race = Race(keys, t_reset, dur)

    # avalanche: listed order (LOAN, CAR, CARD from the engine) -> highest rate first (CARD, LOAN, CAR)
    listed = {F.PERS: 0, F.CAR: 1, F.CARD: 2}
    aval = {k: F.AVAL.index(k) for k in range(3)}
    snow = {k: F.SNOW.index(k) for k in range(3)}
    assert snow == listed                                            # smallest first = the listed order already
    t_plac = {F.CARD: W(2, "credit") - 0.05, F.CAR: W(3, "car") - 0.05, F.PERS: W(3, "personal") - 0.05}
    t_fold = t_go - 0.05
    t_sortA = W(5, "extra") - 0.05
    t_extraA = W(5, "highest") - 0.1
    t_pickA = (W(5, "highest") - 0.05, W(5, "highest") + 0.9)
    t_extraS = W(6, "Snowball") + 0.05
    t_pickS = (W(6, "smallest") - 0.05, W(6, "smallest") + 0.9)
    trA = add(Train(race, "A", YU, "AVALANCHE", BLUE, BLUE_D, F.BAL_A, F.A["months"], listed, aval, t_sortA, t_extraA,
                    t_plac, t_fold, hop=F.CARD, t_pick={F.CARD: t_pickA}))
    trS = add(Train(race, "S", YL, "SNOWBALL", ORANGE, ORANGE_D, F.BAL_S, F.S["months"], listed, snow, None, t_extraS,
                    t_plac, t_fold, hop=None, t_pick={F.PERS: t_pickS}))
    for tr in (trA, trS):
        tr.t_roll = (W(7, "rolls") - 0.15, L(8) + 0.1)
    # the order of payoffs the film shows is the model's
    assert [trA.pay[k] for k in range(3)] == F.PAY_A and [trS.pay[k] for k in range(3)] == F.PAY_S
    assert min(trS.pay.values()) == 7 and min(trA.pay.values()) == 24

    # smoke puffs along the run (emitted every 190 px of travel)
    for tr in (trA, trS):
        ts = np.arange(t_go, race.t_end + 0.01, 1 / 60)
        last = -1e9
        for t_ in ts:
            xf = tr.front(t_)
            if xf - last >= 190 and t_ < race.t_at(tr.months) + 0.02:
                tr.puffs.append((float(t_), xf - 235, tr.yr - 1420))
                last = xf

    world = World(race, dur)
    film.items[film.items.index(film.board)] = world
    film.board = world

    # PAID OFF tags where each wagon was lifted (not the last one: the buffer stop's plate says it)
    for tr, y in ((trA, YU + 440), (trS, YL + 280)):
        for m in sorted(set(tr.pay.values())):
            if m == tr.months:
                continue
            ks = sorted([k for k in range(3) if tr.pay[k] == m], key=lambda k: tr.slots1[k])
            tp = min(tr.t_paid[k] for k in ks)
            xs_ = [tr.wagon_x(tr.slot(k, tp), tp) for k in ks]
            names = " + ".join(NAMES[k] for k in ks)
            add(PaidTag(sum(xs_) / len(xs_), y, tp + 0.1, race, m, names, t_out=tp + (2.0 if m == 7 else 1.5)))

    # ============================================================ the terminus: DEBT-FREE boards, troughs
    t_off = E(14) + 0.12
    for tr, word in ((trA, "twenty-seven"), (trS, "twenty-eight")):
        x0e = XM(tr.months) - LOCO_L
        t_arr = race.t_at(tr.months)
        add(NumPlate(f"MONTH {tr.months}", XM(tr.months) + 560, tr.yr - 1180, 960, 320, max(W(10, word) - 0.04, t_arr - 0.05),
                     L(11) + 0.05, ground=(14, 22, 30), size=240, t_show=t_arr - 0.15))
    tA = add(Trough(XT0, YU, F.A["interest"], "INTEREST", (200, 220, 255), race, L(11) - 0.05))
    tS = add(Trough(XT0, YL, F.S["interest"], "INTEREST", (255, 214, 180), race, L(11) - 0.05))
    br = add(Bracket(XT0 + tA.len, XT0 + tS.len, YU - 150, YL - Trough.WALL - Trough.MOUND - 90, YU + 1380, F.GAP_TXT,
                     race, W(11, "forty-three") + 0.25))
    t_int3, t_int4 = W(11, "thirty-three") - 0.04, W(11, "forty-three") - 0.04
    pA = add(NumPlate(F.INT_A_TXT, XT0 + tA.len / 2, YU + 470, 1060, 380, t_int3, t_off, ground=BLUE_D, size=270,
                      t_show=L(11) + 0.1))
    pS = add(NumPlate(F.INT_S_TXT, XT0 + tS.len / 2, YL + 330, 1060, 380, t_int4, t_off, ground=ORANGE_D, size=270,
                      t_show=L(11) + 0.2))

    # ============================================================ hook header (frame 0)
    Y_HDR = YU - 2950
    hdr = add(Enamel(XT0 - 200, Y_HDR, 3700, [("SAME DEBTS", 420, "sign", CREAM, -1.0),
                                              ("SAME $800 A MONTH", 420, "sign", GOLD, -1.0)],
                     hang=900, pad=120, gap=110, sound=None))
    hdr.away = (t_reset - 0.45, E(14) + 0.05)                      # the cold open's sign: back for the loop

    # ============================================================ the start: budget sign
    X_BUD, Y_BUD = -2500.0, YU - 4500
    bud = add(Enamel(X_BUD, Y_BUD, 3300, [("$800 EVERY MONTH", 400, "sign", GOLD, W(4, "Eight") - 0.05),
                                              ("SAME FOR BOTH TRAINS", 190, "note", MUTE, -1.0),
                                              (f"MONTH 1: {F.MINS_TXT} MINIMUMS", 260, "sign", CREAM, W(4, "every") - 0.05),
                                              (f"+ {F.EXTRA1_TXT} EXTRA", 300, "sign", GOLD, W(4, "two") - 0.05)],
                     hang=1200, pad=120, gap=95, sound=None))

    # ============================================================ terminus wall: study, rules, lesson
    xw = XTERM + 2500
    Y_NOTE, Y_SA, Y_SS = YU - 2650, YU + 1150, YU + 2500
    note = add(Enamel(xw, Y_NOTE, 3200, [("NORTHWESTERN UNIVERSITY", 200, "note", NAVY, -1.0),
                                         ("CLOSING ACCOUNTS,", 330, "sign", INK, -1.0),
                                         ("BIG OR SMALL,", 330, "sign", INK, -1.0),
                                         ("WAS LINKED TO", 230, "note", (60, 66, 84), -1.0),
                                         ("PAYING OFF ALL DEBT", 330, "sign", GREEN_D, -1.0),
                                         ("A LINK, NOT PROOF", 220, "note", (176, 40, 30), -1.0),
                                         (f"{F.STUDY_TXT} · KELLOGG", 160, "notes", (70, 76, 96), -1.0),
                                         (F.STUDY_REF_TXT, 140, "notes", (70, 76, 96), -1.0)],
                     ground=(238, 232, 214), rim=NAVY, pad=130, gap=80, t_in=L(12) + 0.05, sound="click", wear=0.35))
    sgA = add(Enamel(xw, Y_SA, 3300, [("LOWEST COST?", 270, "note", (210, 226, 255), -1.0), ("AVALANCHE", 480, "sign", CREAM, -1.0)],
                     ground=BLUE_D, rim=CREAM, pad=120, gap=90, t_in=W(13, "Lowest") - 0.05, glow=BLUE))
    sgS = add(Enamel(xw, Y_SS, 3300, [("QUICK WINS?", 270, "note", (255, 222, 196), -1.0), ("SNOWBALL", 480, "sign", CREAM, -1.0)],
                     ground=ORANGE_D, rim=CREAM, pad=120, gap=90, t_in=W(13, "Quick") - 0.05, glow=ORANGE))
    les1 = add(Painted("BEST PLAN?", xw, YU - 3780, 540, W(14, "best") - 0.1, rgb=CREAM))
    les2 = add(Painted("ONE YOU'LL FINISH", xw, YU - 3080, 420, W(14, "one") - 0.15, rgb=GOLD))

    # ============================================================ camera
    trainH = (YU - 1620, YL + 880)                       # both trains with their plates and tags
    # frame 0: the cold open at the terminus (both engines home, the troughs, the header)
    xA_rear = XM(F.A["months"]) - LOCO_L
    box0 = (xA_rear - 60, Y_HDR - 60, XT0 + tS.len + 430, YL + 60)
    box10 = (XM(F.A["months"]) - LOCO_L - WGAP - WB - 60, YU - 1920, XM(F.S["months"]) + 1080, YL + 120)
    z0 = frame(0.0, *box0, rot=-0.25, strength=0.2, light=((box0[0] + box0[2]) / 2, YU + 600))
    frame(W(1, "thousand") - 0.2, *box0, rot=-0.15, k=1.02, strength=0.22, light=(XT0 + tS.len * 0.7, YL - 600))
    frame(E(1) + 0.05, *box0, rot=-0.1, k=1.03, strength=0.24, light=(XT0 + tS.len * 0.7, YL - 600))
    # line 2-3: whip back down the line; the upper train's three wagons. Framed by hand so the right edge falls
    # between the LOAN wagon's stencils and the engine's name (both stay whole), the left edge before CARD's.
    xwag = [trA.wagon_x(s_, t_reset + 0.01) for s_ in range(3)]       # slot 0, 1, 2 at the start
    film.cam(t_reset, 5000.0, YU + 600, 0.42, 0.0)
    film.focus(t_reset, 5000.0, YU + 600, 9000, 0.0)

    def cam_edge(t, x88, fw, y0, y1, rot=0.0, light=None, strength=0.36):
        """Camera key with the frame fw world px wide and its 88 % line at x88; the box y0..y1 centred in the
        8.5-64 % band."""
        z = FW / fw
        cx = x88 - 0.38 * fw
        cy = (y0 + y1) / 2 + (0.5 - (TOP_F + BOT_F) / 2) * FH / z
        film.cam(t, cx, cy, z, rot)
        lx, ly = light or (cx, (y0 + y1) / 2)
        film.focus(t, lx, ly, 0.6 * FH / z, strength)
        return z
    x88 = xwag[0] + 365                            # just past LOAN's stencils and its placard
    fw23 = 3700.0
    assert x88 + 0.12 * fw23 < XM(0) - LOCO_L + 330 + 100      # right edge before the engine's name
    assert x88 - 0.83 * fw23 < xwag[2] - 300                   # 5 % line before CARD's stencils
    cam_edge(t_whip1 + 0.1, x88, fw23, YU - 2000, YU + 500, rot=0.15, light=(xwag[2], YU - 700))
    cam_edge(W(2, "twenty-four") + 0.1, x88, fw23 * 0.995, YU - 2000, YU + 500, rot=0.1, light=(xwag[2], YU - 700))
    cam_edge(W(3, "car") + 0.15, x88, fw23 * 0.99, YU - 2000, YU + 500, rot=0.05, light=(xwag[1], YU - 700))
    cam_edge(W(3, "personal") + 0.15, x88, fw23 * 0.985, YU - 2000, YU + 500, rot=0.0, light=(xwag[0], YU - 700))
    cam_edge(E(3) + 0.02, x88, fw23 * 0.982, YU - 2000, YU + 500, rot=-0.02, light=(xwag[0], YU - 700))
    # lines 4-5: the budget sign above the whole avalanche train; then CARD hops to the front
    bh = bud.height(res)
    tr_x0, tr_x1 = XM(0) - LOCO_L - 3 * WP - 60, XM(0) - 150
    box4 = (tr_x0, Y_BUD - 60, tr_x1, YU + 700)
    frame(L(4) + 0.25, *box4, rot=-0.15, strength=0.3, light=(X_BUD, Y_BUD + bh / 2), anchor="top")
    frame(W(4, "every") + 0.1, *box4, rot=-0.1, k=1.005, strength=0.3, light=(X_BUD, Y_BUD + bh / 2), anchor="top")
    frame(E(4) + 0.05, *box4, rot=-0.06, k=1.01, strength=0.3, light=(X_BUD, Y_BUD + bh / 2), anchor="top")
    frame(L(5) + 0.2, *box4, rot=-0.02, k=1.012, strength=0.3, light=((tr_x0 + tr_x1) / 2, YU - 700), anchor="top")
    frame(t_sortA + 0.5, *box4, rot=0.02, k=1.015, strength=0.3, light=((tr_x0 + tr_x1) / 2 + 800, YU - 700), anchor="top")
    frame(E(5) + 0.02, *box4, rot=0.04, k=1.02, strength=0.3, light=(XM(0) - LOCO_L - WP / 2, YU - 700), anchor="top")
    # line 6: down to the snowball train
    # line 6: down to the snowball's front end (CAR, LOAN, engine): the left edge falls between CARD's stencils
    # and CAR's, the top band under the upper wagons' bodies
    fw6 = 4100.0
    x_left6 = xwag[2] + 300 + 95                     # just right of CARD's stencils (and its placard)
    assert x_left6 + 0.05 * fw6 < xwag[1] - 350 and x_left6 + 0.88 * fw6 > XM(0) - 250 - 40

    def cam_left(t, xl, fw, y0, y1, rot=0.0, light=None, strength=0.32):
        z = FW / fw
        cx = xl + 0.5 * fw
        cy = (y0 + y1) / 2 + (0.5 - (TOP_F + BOT_F) / 2) * FH / z
        film.cam(t, cx, cy, z, rot)
        lx, ly = light or (cx, (y0 + y1) / 2)
        film.focus(t, lx, ly, 0.6 * FH / z, strength)
    cam_left(L(6) + 0.2, x_left6, fw6, YL - 1800, YL + 500, rot=-0.1, light=(xwag[1] + 500, YL - 700))
    cam_left(W(6, "smallest") + 0.1, x_left6, fw6 * 0.995, YL - 1800, YL + 500, rot=-0.06, light=(xwag[0], YL - 700))
    cam_left(E(6) + 0.02, x_left6, fw6 * 0.99, YL - 1800, YL + 500, rot=-0.03, light=(xwag[0], YL - 700))

    # lines 7-10: follow both trains (dense keys from the race clock)
    def race_box(t):
        fa, fs = trA.front(t), trS.front(t)
        n_a = sum(1 for k in range(3) if trA.gone(k, t) < 1)
        n_s = sum(1 for k in range(3) if trS.gone(k, t) < 1)
        n = max(n_a, n_s, 1)
        right = max(fa, fs) - 150
        left = min(fa, fs) - LOCO_L - n * WP - 60
        return left, right
    tt = t_go + 0.3
    first = True
    while tt <= t27 - 0.75:
        x0, x1 = race_box(tt)
        lt = (x0 + x1) / 2
        ly = YL - 700 if W(8, "Month") - 0.2 < tt < E(8) else (YU - 700 if L(9) < tt < E(9) else (YU + YL) / 2 - 600)
        frame(tt, x0, trainH[0], x1, trainH[1], rot=0.0, strength=0.28 if not first else 0.25, light=(lt, ly),
              radius=0.75 * FH / 0.66)
        first = False
        tt += 0.25
    frame(t27 - 0.12, *box10, rot=0.0, strength=0.25, light=(XT0 - 1300, (YU + YL) / 2 - 400))
    frame(E(10) - 0.1, *box10, rot=0.04, k=1.01, strength=0.25, light=(XT0 - 300, (YU + YL) / 2 - 400))
    # line 11: the troughs and their plates
    box11 = (XT0 - 40, YU - 900, XTERM + 140, YL + 760)
    frame(L(11) + 0.15, *box11, rot=0.1, strength=0.3, light=(XT0 + tS.len / 2, (YU + YL) / 2))
    frame(t_int4 + 0.2, *box11, rot=0.05, k=1.015, strength=0.3, light=(XT0 + tS.len / 2, (YU + YL) / 2))
    frame(E(11) + 0.1, *box11, rot=0.02, k=1.02, strength=0.3, light=(XT0 + tS.len / 2, (YU + YL) / 2))
    # line 12: the notice
    nh = note.height(res)
    box12 = (xw - 1700, Y_NOTE - 80, xw + 1700, Y_NOTE + nh + 120)
    frame(L(12) + 0.3, *box12, rot=-0.1, strength=0.3)
    frame(W(12, "whatever") + 0.1, *box12, rot=-0.05, k=1.012, strength=0.3)
    frame(E(12) + 0.05, *box12, rot=-0.02, k=1.02, strength=0.3)
    # line 13: the two rule signs (framed from the top so the notice stays above the top band)
    hA, hS = sgA.height(res), sgS.height(res)
    box13 = (xw - 1750, Y_SA - 80, xw + 1750, Y_SS + hS + 100)
    frame(L(13) + 0.25, *box13, rot=0.1, strength=0.3, light=(xw, Y_SA + hA / 2), anchor="top")
    frame(W(13, "Quick") + 0.1, *box13, rot=0.05, k=1.01, strength=0.3, light=(xw, Y_SS + hS / 2), anchor="top")
    frame(E(13) + 0.05, *box13, rot=0.02, k=1.02, strength=0.3, light=(xw, (Y_SA + Y_SS + hS) / 2), anchor="top")
    # line 14: the painted lesson, with the notice whole below it
    box14 = (xw - 2000, YU - 3780 - 560, xw + 2000, Y_NOTE + nh + 100)
    frame(L(14) + 0.2, *box14, rot=-0.08, strength=0.3, light=(xw, YU - 3500), anchor="top")
    frame(W(14, "finish") + 0.1, *box14, rot=-0.04, k=1.01, strength=0.3, light=(xw, YU - 3500), anchor="top")

    # ============================================================ the loop: back onto the frame-0 key
    hold0 = math.ceil((dur - 0.6) * 30) / 30
    t_A = hold0 - 0.06
    frame(t_A, *box0, rot=-0.25, strength=0.2, light=((box0[0] + box0[2]) / 2, YU + 600))

    def wob(t):
        hx = 7 * math.sin(t * 0.83 + 1.3) + 4 * math.sin(t * 1.71 + 0.2) + 2.5 * math.sin(t * 3.3)
        hy = 6 * math.sin(t * 0.67 + 2.1) + 3.5 * math.sin(t * 1.93 + 1.1) + 2 * math.sin(t * 2.9 + 0.5)
        hr = 0.12 * math.sin(t * 0.51 + 0.4) + 0.05 * math.sin(t * 1.37)
        return hx, hy, hr
    k0 = [k for k in film.cam_keys if k[0] == 0.0][0]
    w0 = wob(0.0)
    n0 = int(math.ceil((dur - 0.6) * 30))
    hold = [n / 30 for n in range(n0, int(math.floor(dur * 30)) + 1)] + [dur]
    assert t_A < hold[0] - 0.05 and W(14, "finish") + 0.6 < t_A, ("no room for the loop", t_A, hold[0])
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

    add(Band(0.655, 0.012, False, (8, 8, 12)))
    add(Band(0.066, 0.016, True, (6, 9, 22)))
    add(Disclaimer(F.DISCLAIMER_TXT))

    # sound: rail joints under both trains (a soft click every 2 months of travel), departure steam
    film.cue("slide", t_go - 0.1, 0.12)
    m_prev = 0.0
    tt = t_go
    while tt < t28:
        m = race.M(tt)
        if int(m / 2) > int(m_prev / 2):
            film.cue("click", tt, 0.07)
        m_prev = m
        tt += 1 / 60
    film.cue("impact", t27 + 0.05, 0.22)
    film.cue("impact", t28 + 0.05, 0.22)
    film.cue("shimmer", t7 + 0.15, 0.14)
    film.cue("riser", L(11) - 0.8, 0.14, dur=0.8)
    auto = [c for c in film.all_cues() if c["type"] == "whoosh"]
    film.auto_whoosh = False
    for c in auto:
        film.cue("whoosh", max(0.0, c["t"] - 0.08), round(min(0.4, 0.55 * c["gain"]), 2))
    film._z0 = z0
    film._race = race
    film._trains = (trA, trS)
    film._timing_report = T.report()
    _ = (hdr, br, pA, pS, les1, les2, ease_out_back)
    return film
