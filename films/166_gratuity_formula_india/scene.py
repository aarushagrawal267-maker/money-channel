"""166: GRATUITY CALCULATION: Rs 50,000 SALARY, 10 YEARS = Rs 2.88 LAKH.  Vertical Short (1080x1920) on this film's own
world, THE REGISTER IN GRILLE LIGHT: a sun-faded teak office table seen from above in late-afternoon sun that falls
through a wrought-iron window grille (its diamond-and-ring shadow lies slanted over everything, dust drifting in the
light). On the table: a tall cloth-bound register (maroon binding, cream pages ruled in blue with a red margin) open at
its GRATUITY page, filled in by hand in blue ballpoint with totals in red ink; a printed payslip; a white card with a
red rubber-stamp impression. Every figure comes from facts.py and lands whole on its spoken word (a dashed blank
before it, never a rolling number).

  TRUE SCALE  the grid on the register's lower page: 10 columns (years of service) x 26 squares (one month's wages =
              26 days). Each square is one day's wages (Rs 1,923.08). Gratuity inks 15 of the 26 squares in every
              column: 150 squares = Rs 2,88,462. The fraction 15/26 is the height of the ink in each column.
  Layout (x right, y down, world px):
      A   HOOK      register top page: GRATUITY, Rs 2,88,462, the question (x 0, y -3000..900)      1-2, 12 (loop)
      B   FORMULA   register lower page: the four ballpoint entries, the grid, the red total
                    (x 0, y 2450..9650); then the eligibility brackets over the grid              3-8
      C   PAYSLIP   shares of pay, the half mark, the 10% added back; the lesson chit (x 5600, y 2700..7000)  9, 11
      D   CAP       red stamp GRATUITY CAP Rs 20 LAKH, the bar to scale, TAX-FREE (x 5600, y 7550..11850)  10
Camera: A (frame 0) -> down to B -> pull back over the whole grid -> eligibility -> right to C -> down to D -> up to C
-> back to the frame-0 key; the last 0.5 s hold it frame by frame (handheld wobble cancelled), so the last frame is
the first. The light is still (the sun does not move in 45 s); the dust motes drift in whole cycles over the film.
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
from engine import (SAMPLING, Film, Item, ease_in_out, ease_out_cubic, paint, ramp)  # noqa: E402

# ------------------------------------------------------------------ the look
BG = (30, 18, 10)
DIM = (24, 14, 8)                 # the spotlight dims towards a warm dark (the room beyond the sun patch)
PAGE = (246, 238, 216)            # register paper
SLIP = (247, 247, 242)            # payslip
CARD = (240, 234, 222)
CHIT = (252, 236, 150)            # the lesson chit (pale yellow)
CLOTH = (112, 26, 34)             # maroon book cloth
BLUE = (22, 50, 150)              # ballpoint blue
BLUE_LT = (90, 130, 220)
RED = (178, 26, 34)               # red ink
PRINT = (40, 36, 52)              # printed type
GREY = (98, 94, 100)
RULE = (120, 150, 205)            # the page's ruled lines
MARGIN = (214, 96, 96)
SHADOW = (20, 10, 4)
SUN = (255, 248, 236)             # multiplied in the sun
SHADE = (156, 146, 166)           # multiplied in the grille's shadow

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.085, 0.635
LEFT_F, RIGHT_F = 0.068, 0.865
SX, SY = 38.0, 58.0               # the sun from the upper left: shadows fall down-right

DUR = 45.0

# ------------------------------------------------------------------ font metrics without a renderer
_TF = {}


def tf(font):
    if font not in _TF:
        _TF[font] = skia.Typeface.MakeFromFile(str(HERE / "fonts" / f"{font}.ttf"))
    return _TF[font]


def mw(text, size, font, track=0.0):
    f = skia.Font(tf(font), size)
    return sum(f.getWidths(f.textToGlyphs(text))) + track * size * max(0, len(text) - 1)


_CAP = {}


def mcap(font, size):
    if font not in _CAP:
        f = skia.Font(tf(font), 1000)
        _CAP[font] = -f.getPath(f.textToGlyphs("H")[0]).computeTightBounds().top() / 1000
    return _CAP[font] * size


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


def fit(text, width, font, track=0.0, cap=None):
    s = width / max(1e-6, mw(text, 1000, font, track)) * 1000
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


def shade(rgb, k):
    return tuple(max(0, min(255, int(v * k))) for v in rgb)


def mix(a, b, k):
    return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))


def bump(t, t0, rise=0.06, decay=0.5):
    if t < t0:
        return 0.0
    if t < t0 + rise:
        return (t - t0) / rise
    return max(0.0, 1 - (t - t0 - rise) / decay)


def soft_shadow(c, res, r, a, rgb=SHADOW, grow=0.12):
    p = skia.Paint(AntiAlias=True)
    p.setAlphaf(max(0.0, min(1.0, a)))
    p.setColorFilter(skia.ColorFilters.Blend(col(rgb), skia.BlendMode.kSrcIn))
    g = max(r.width(), r.height()) * grow
    c.drawImageRect(tex(res, "rshadow", 256), r.makeOutset(g * 0.6, g), SAMPLING, p)


def alpha_layer(a):
    p = skia.Paint()
    p.setAlphaf(max(0.0, min(1.0, a)))
    return p


def paper_fill(c, res, r, rgb, seed, k=1.0):
    c.drawRect(r, paint(shade(rgb, k), 1.0))
    lp_ = skia.Paint()
    lp_.setBlendMode(skia.BlendMode.kMultiply)
    c.save()
    c.clipRect(r)
    c.saveLayer(r, lp_)                                   # tiles overlap in the layer, then multiply once (no seams)
    tile_rect(c, tex(res, "paper", 512), r, BOARD.PAPER_W, None, ox=seed * 211.0, oy=seed * 137.0, pad=2.0)
    c.restore()
    c.restore()


class It(Item):
    """Item with an AWAY window: away = (t_leave, t_back) fades it out from t_leave and back in from t_back."""
    away = None

    def fade(self, t):
        k = 1.0 if self.t_out is None else 1 - ramp(t, self.t_out, 0.3)
        if self.away:
            t0, t1 = self.away
            if t >= t0:
                k *= ramp(t, t1, 0.3) if (t1 is not None and t >= t1) else 1 - ramp(t, t0, 0.3)
        return k

    def visible(self, t):
        return t >= self.t_in - 0.01 and (self.t_out is None or t < self.t_out + 0.35)

    def appear(self, t, dur=0.22):
        return 1.0 if self.t_in <= -1.0 else ramp(t, self.t_in, dur)


# ------------------------------------------------------------------ the table and the register
REG = dict(x0=-1950.0, x1=1950.0, top=-3500.0, gut=1900.0, bot=9900.0, cover=120.0)


def table_base(c, res, v):
    c.drawRect(v, paint(BG, 1.0))
    tile_rect(c, tex(res, "teak", 1024), v, BOARD.TEAK_W, None, pad=2.5 / max(1e-6, res.screen_scale))


class Table(Item):
    """The board: teak edge to edge."""
    z = -100

    def __init__(self):
        super().__init__(-5.0, None, None, False)

    def draw(self, c, res, t):
        table_base(c, res, res.view)


class Register(Item):
    """The open register: maroon cloth binding, the page block's edges, two cream pages ruled in blue with a red
    margin, the gutter's shade and a red ribbon bookmark trailing out onto the table."""
    z = -60

    def __init__(self, rules_top=(), rules_bot=()):
        super().__init__(-5.0, None, None, False)
        self.rules_top, self.rules_bot = rules_top, rules_bot

    def bounds(self, res):
        g = REG["cover"] + 400
        return skia.Rect.MakeLTRB(REG["x0"] - g, REG["top"] - g, REG["x1"] + g + 1800, REG["bot"] + g)

    def draw(self, c, res, t):
        x0, x1, top, gut, bot, cv = REG["x0"], REG["x1"], REG["top"], REG["gut"], REG["bot"], REG["cover"]
        outer = skia.Rect.MakeLTRB(x0 - cv, top - cv, x1 + cv, bot + cv)
        soft_shadow(c, res, outer.makeOffset(SX * 1.6, SY * 1.6), 0.9, grow=0.04)
        # the ribbon bookmark: out of the gutter, across the lower page's edge and onto the table
        path = skia.Path()
        path.moveTo(x1 - 520, gut)
        path.cubicTo(x1 - 150, gut + 250, x1 + 350, gut + 900, x1 + 1150, gut + 1700)
        c.save(); c.translate(SX * 0.5, SY * 0.5)
        c.drawPath(path, paint((0, 0, 0), 0.45, stroke=110.0, blur=10))
        c.restore()
        rr = skia.RRect.MakeRectXY(outer, 40, 40)
        c.save(); c.clipRRect(rr, True)
        c.drawRect(outer, paint(CLOTH, 1.0))
        lp_ = skia.Paint(); lp_.setBlendMode(skia.BlendMode.kMultiply)
        c.saveLayer(outer, lp_)
        tile_rect(c, tex(res, "cloth", 256), outer, BOARD.CLOTH_W, None, pad=2.0)
        c.restore()
        c.drawRect(outer, lin(0, top - cv, 0, bot + cv, [(255, 255, 255, 18), (0, 0, 0, 0), (0, 0, 0, 40)]))
        c.restore()
        c.drawRRect(rr, paint((40, 6, 10), 0.6, stroke=8.0))
        # the page block's edges (thin stacked lines) round both pages
        for k in range(7, 0, -1):
            o = k * 13.0
            pr = skia.Rect.MakeLTRB(x0 - o * 0.6, top - o * 0.5, x1 + o * 0.6, bot + o * 0.5)
            c.drawRect(pr, paint(shade(PAGE, 0.9 - 0.025 * k), 1.0))
            c.drawRect(pr, paint((120, 104, 80), 0.35, stroke=3.0))
        for (y0, y1, rules, seed) in ((top, gut - 30, self.rules_top, 3), (gut + 30, bot, self.rules_bot, 7)):
            r = skia.Rect.MakeLTRB(x0, y0, x1, y1)
            paper_fill(c, res, r, PAGE, seed)
            c.save(); c.clipRect(r)
            for yy in rules:                              # faint blue rules, each under a line of writing
                c.drawLine(x0 + 60, yy, x1 - 60, yy, paint(RULE, 0.30, stroke=4.0))
            for dx in (0.0, 26.0):                         # the red double margin line
                c.drawLine(x0 + 260 + dx, y0, x0 + 260 + dx, y1, paint(MARGIN, 0.55, stroke=4.0))
            c.restore()
        # the gutter: the pages curve down into the spine
        g = skia.Rect.MakeLTRB(x0, gut - 380, x1, gut)
        c.drawRect(g, lin(0, gut - 380, 0, gut, [(60, 40, 20, 0), (60, 40, 20, 70), (30, 16, 8, 160)], [0.0, 0.7, 1.0]))
        g = skia.Rect.MakeLTRB(x0, gut, x1, gut + 380)
        c.drawRect(g, lin(0, gut, 0, gut + 380, [(30, 16, 8, 170), (60, 40, 20, 60), (60, 40, 20, 0)], [0.0, 0.3, 1.0]))
        c.drawLine(x0, gut, x1, gut, paint((20, 8, 4), 0.8, stroke=10.0))
        # the ribbon itself (satin red), over the lower page
        p = paint((168, 20, 30), 1.0, stroke=90.0)
        p.setStrokeCap(skia.Paint.kButt_Cap)
        c.drawPath(path, p)
        c.drawPath(path, paint((255, 160, 150), 0.25, stroke=20.0))
        # the ribbon's cut end (a forked tail) on the table
        ex, ey = x1 + 1150, gut + 1700
        tail = skia.Path()
        tail.moveTo(ex - 50, ey - 40); tail.lineTo(ex + 60, ey + 50); tail.lineTo(ex + 10, ey + 30)
        tail.lineTo(ex + 40, ey + 110); tail.lineTo(ex - 40, ey + 40); tail.close()
        c.drawPath(tail, paint((150, 16, 26), 1.0))


# ------------------------------------------------------------------ type
KIND_RGB = {"print": PRINT, "grey": GREY, "blue": BLUE, "red": RED, "lblue": BLUE_LT}


def draw_row(c, res, row, x, y, a, t):
    """One line of ink on paper. kind: print / grey / blue / red. t (lands): before it, ph=True draws a dashed blank
    where the figure goes; never a rolling number. wipe: written left to right (a pen)."""
    text, size, font = row["text"], row["size"], row.get("font", "lab")
    if row.get("wipe") and any(ch.isdigit() for ch in text):
        row = dict(row, wipe=None)                         # a figure is never half-written: it lands whole
    track = row.get("track", 0.02)
    align = row.get("align", "left")
    if row.get("max_w"):
        size = min(size, fit(text, row["max_w"], font, track))
    rgb = row.get("rgb") or KIND_RGB.get(row.get("kind", "print"), PRINT)
    tl = row.get("t")
    w = mw(text, size, font, track)
    x0 = x - w / 2 if align == "center" else x - w if align == "right" else x
    capH = mcap(font, size)
    if tl is not None and t < tl:
        if row.get("ph"):
            gp = paint((70, 64, 70), 0.40 * a, stroke=max(4.0, size * 0.03))
            gp.setPathEffect(skia.DashPathEffect.Make([size * 0.16, size * 0.10], 0.0))
            c.drawLine(x0, y + size * 0.04, x0 + w, y + size * 0.04, gp)
        return
    u = 1.0 if tl is None else ease_out_cubic(ramp(t, tl, 0.13))
    if row.get("t_off") is not None:
        u *= 1 - ramp(t, row["t_off"], 0.3)
    aa = a * (1.0 if row.get("wipe") else u)
    if aa <= 0.01:
        return
    s = size if row.get("wipe") else size * (1 + 0.06 * (1 - u))
    yy = y + (s - size) * 0.2
    clipped = False
    if row.get("wipe") and tl is not None:                 # written left to right
        k = ease_in_out(ramp(t, tl, row["wipe"]))
        if k < 1.0:
            c.save()
            c.clipRect(skia.Rect.MakeLTRB(x0 - s * 0.2, yy - capH * 1.8, x0 - s * 0.1 + (w + s * 0.3) * k, yy + s * 0.6))
            clipped = True
    if row.get("glow"):
        gp = paint(rgb, 0.4 * aa * row["glow"], blur=max(4.0, s * 0.06))
        dtext(c, res, text, x, yy, s, font, gp, track, align)
    if font == "pen":                                      # ballpoint pressure: a touch heavier (commas stay commas)
        sp = paint(rgb, 0.96 * aa, stroke=max(2.0, s * 0.022))
        sp.setStrokeJoin(skia.Paint.kRound_Join)
        dtext(c, res, text, x, yy, s, font, sp, track, align)
    dtext(c, res, text, x, yy, s, font, paint(rgb, 0.96 * aa), track, align)
    if clipped:
        c.restore()


def row_span(row, x, sub):
    """x range of the substring `sub` inside a row drawn at x (for underlines and rings)."""
    text, size, font = row["text"], row["size"], row.get("font", "lab")
    track = row.get("track", 0.02)
    if row.get("max_w"):
        size = min(size, fit(text, row["max_w"], font, track))
    w = mw(text, size, font, track)
    align = row.get("align", "left")
    x0 = x - w / 2 if align == "center" else x - w if align == "right" else x
    i = text.index(sub)
    a = x0 + mw(text[:i], size, font, track) + (track * size if i else 0.0)
    return a, a + mw(sub, size, font, track), size


class Words(It):
    """Rows of ink on a page. (x, y) = the anchor; rows: dict(text, dy, size, font, kind, t, ph, max_w, dx, align,
    t_off, wipe, glow)."""
    z = 50

    def __init__(self, x, y, rows, t_in=-5.0, away=None, t_out=None, w=3400.0, h=1200.0):
        super().__init__(t_in, t_out, None, False)
        self.x, self.y, self.rows, self.away, self.w, self.h = x, y, list(rows), away, w, h

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w / 2 - 300, self.y - 700, self.w + 600, self.h + 1400)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.2)
        if a <= 0.01:
            return
        for row in self.rows:
            draw_row(c, res, row, self.x + row.get("dx", 0.0), self.y + row["dy"], a, t)


class Pen(It):
    """A ballpoint (or red-ink) stroke drawn on along a path: underline, ring, bracket, arrow. pts: list of path
    builders (('m', x, y), ('l', x, y), ('c', x1, y1, x2, y2, x, y), ('o', cx, cy, rx, ry) ring)."""
    z = 55

    def __init__(self, segs, t_in, dur=0.35, rgb=BLUE, width=22.0, t_out=None, away=None, sound=True, alpha=0.9):
        super().__init__(t_in, t_out, None, sound)
        self.dur, self.rgb, self.width, self.away, self.alpha = dur, rgb, width, away, alpha
        self.path = skia.Path()
        for s in segs:
            if s[0] == "m":
                self.path.moveTo(s[1], s[2])
            elif s[0] == "l":
                self.path.lineTo(s[1], s[2])
            elif s[0] == "c":
                self.path.cubicTo(*s[1:])
            elif s[0] == "o":                             # a hand-drawn ring: a little over one turn, slightly tilted
                cx, cy, rx, ry = s[1:]
                n = 48
                for i in range(n + 7):
                    a_ = -2.6 + 2 * math.pi * i / n
                    wob = 1 + 0.03 * math.sin(3 * a_ + 0.7) + 0.02 * i / n
                    px, py = cx + rx * wob * math.cos(a_), cy + ry * wob * math.sin(a_) - 0.04 * ry * math.cos(a_)
                    (self.path.moveTo if i == 0 else self.path.lineTo)(px, py)
        self.L = skia.PathMeasure(self.path, False).getLength()

    def bounds(self, res):
        return self.path.computeTightBounds().makeOutset(200, 200)

    def cues(self):
        return [("pencil", self.t_in, 0.12, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        a = self.fade(t) * (1.0 if self.t_in <= -1 else (1.0 if t >= self.t_in else 0.0))
        k = 1.0 if self.t_in <= -1 else ease_in_out(ramp(t, self.t_in, self.dur))
        if a <= 0.01 or k <= 0:
            return
        seg = skia.Path()
        pm = skia.PathMeasure(self.path, False)
        pm.getSegment(0, self.L * k, seg, True)
        p = paint(self.rgb, self.alpha * a, stroke=self.width)
        p.setStrokeCap(skia.Paint.kRound_Cap)
        p.setStrokeJoin(skia.Paint.kRound_Join)
        c.drawPath(seg, p)


# ------------------------------------------------------------------ the grid (the true-scale hero)
class Grid(It):
    """The register's printed grid: 10 columns (years) x 26 squares (days). month: (t, t_off) a pale wash over column 1
    ("one month"); ring1: (t) one square ringed; ink: per (col, row) landing times of the blue ink (rows from the
    bottom); tint: list of (c0, c1, rgb, t_in, t_out) column tints (eligibility)."""
    z = 30

    def __init__(self, x0, y0, cw, ch, gx, gy, ncol, nrow, ink, month=None, tint=()):
        super().__init__(-5.0, None, None, True)
        self.x0, self.y0, self.cw, self.ch, self.gx, self.gy = x0, y0, cw, ch, gx, gy
        self.ncol, self.nrow, self.ink, self.month, self.tint = ncol, nrow, ink, month, list(tint)
        self.rng = np.random.default_rng(166)
        self.jit = {(i, j): (self.rng.uniform(-0.6, 0.6), self.rng.uniform(0.85, 1.0)) for i in range(ncol)
                    for j in range(nrow)}

    def cell(self, i, j):
        """Rect of column i, row j counted from the BOTTOM (j = 0 is day 1)."""
        x = self.x0 + i * (self.cw + self.gx)
        y = self.y0 + (self.nrow - 1 - j) * (self.ch + self.gy)
        return skia.Rect.MakeXYWH(x, y, self.cw, self.ch)

    def col_x(self, i):
        return self.x0 + i * (self.cw + self.gx) + self.cw / 2

    def width(self):
        return self.ncol * self.cw + (self.ncol - 1) * self.gx

    def height(self):
        return self.nrow * self.ch + (self.nrow - 1) * self.gy

    def row_top(self, j):
        return self.cell(0, j).top()

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x0 - 400, self.y0 - 400, self.width() + 800, self.height() + 800)

    def cues(self):
        ts = sorted(self.ink.values())
        return [("tick", tk, 0.06, {}) for k, tk in enumerate(ts) if k % 6 == 0]

    def draw(self, c, res, t):
        W_, H_ = self.width(), self.height()
        # column tints (eligibility)
        for (c0, c1, rgb, t0, t1) in self.tint:
            a = ramp(t, t0, 0.3) * (1 - (ramp(t, t1, 0.3) if t1 else 0.0))
            if a > 0.01:
                r = skia.Rect.MakeLTRB(self.cell(c0, 0).left() - 18, self.y0 - 18, self.cell(c1, 0).right() + 18,
                                       self.y0 + H_ + 18)
                c.drawRect(r, paint(rgb, 0.16 * a))
        # month: a pale wash over column 1
        if self.month:
            t0, t1 = self.month
            a = ramp(t, t0, 0.35) * (1 - ramp(t, t1, 0.4))
            if a > 0.01:
                r = skia.Rect.MakeLTRB(self.cell(0, 0).left() - 10, self.y0 - 10, self.cell(0, 0).right() + 10,
                                       self.y0 + H_ + 10)
                c.drawRect(r, paint(BLUE_LT, 0.30 * a))
                c.drawRect(r, paint(BLUE, 0.65 * a, stroke=10.0))
        # the ink: ballpoint hatching + a blue wash, square by square
        hp = paint(BLUE, 0.85, stroke=9.0)
        hp.setStrokeCap(skia.Paint.kRound_Cap)
        for (i, j), tk in self.ink.items():
            if t < tk:
                continue
            u = ease_out_cubic(ramp(t, tk, 0.14))
            r = self.cell(i, j).makeInset(6, 6)
            jr, js = self.jit[(i, j)]
            c.drawRect(r, paint((70, 110, 210), 0.42 * u))
            c.save(); c.clipRect(r)
            n = 5
            for q in range(n):                            # diagonal strokes, slightly uneven
                xa = r.left() + (q + 0.2) * r.width() / (n - 0.6) * js
                c.drawLine(xa - r.height() * 0.6, r.bottom(), xa + r.height() * 0.6 + jr * 20, r.top(),
                           paint(BLUE, 0.75 * u, stroke=9.0))
            c.restore()
            if u < 1:
                c.drawRect(r, paint((255, 255, 255), 0.5 * (1 - u)))
        # the printed grid (on top of the ink: the ruling shows through)
        gp = paint(RULE, 0.75, stroke=4.0)
        for i in range(self.ncol):
            for j in range(self.nrow):
                c.drawRect(self.cell(i, j), gp)
        c.drawRect(skia.Rect.MakeLTRB(self.x0 - 14, self.y0 - 14, self.x0 + W_ + 14, self.y0 + H_ + 14),
                   paint((70, 96, 160), 0.8, stroke=6.0))


class Count(It):
    """1..26 counted up column 1 on 'twenty-six': small blue numbers flick in square by square (from the bottom) and
    fade; the last, 26, stays a moment."""
    z = 56

    def __init__(self, grid, t0, dur, t_out):
        super().__init__(t0, t_out, None, False)
        self.g, self.t0, self.dur = grid, t0, dur

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.g.x0 - 300, self.g.y0 - 300, self.g.cw + 600, self.g.height() + 600)

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        n = self.g.nrow
        for j in range(n):
            tj = self.t0 + self.dur * j / (n - 1)
            if t < tj:
                break
            k = 1 - ramp(t, tj + 0.25, 0.35) if j < n - 1 else 1.0
            if k <= 0.01:
                continue
            r = self.g.cell(0, j)
            s = r.height() * 0.78
            dtext(c, res, str(j + 1), r.centerX(), r.bottom() - r.height() * 0.18, s, "pen", paint(BLUE, 0.9 * a * k),
                  0.0, "center")


# ------------------------------------------------------------------ paper on the table
class Sheet(It):
    """A sheet of paper lying on the table: (x, y) = centre. Drops in (a little high, then flat). rows as Words,
    drawn on the paper (dy from the sheet's top, dx from its centre; align left/right count from the edges)."""
    z = 40

    def __init__(self, x, y, w, h, rgb, rows=(), t_in=-5.0, rot=0.0, seed=1, away=None, t_out=None, sound=True,
                 perf=False, clip=None):
        super().__init__(t_in, t_out, None, sound)
        self.x, self.y, self.w, self.h, self.rgb, self.rows, self.rot = x, y, w, h, rgb, list(rows), rot
        self.seed, self.away, self.perf, self.clip = seed, away, perf, clip

    def bounds(self, res):
        r = max(self.w, self.h) / 2 + 400
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def cues(self):
        return [("pop", self.t_in, 0.2, {})] if self.t_in > 0 else []

    def to_world(self, dx, dy):
        """Paper coords (dx from centre, dy from top) -> world."""
        a = math.radians(self.rot)
        px, py = dx, dy - self.h / 2
        return self.x + px * math.cos(a) - py * math.sin(a), self.y + px * math.sin(a) + py * math.cos(a)

    def extra(self, c, res, t):
        pass

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.12)
        if a <= 0.01:
            return
        e = 1.0 if self.t_in <= -1.0 else ease_out_cubic(ramp(t, self.t_in, 0.26))
        sc = 1.0 + 0.08 * (1 - e)
        w, h = self.w, self.h
        c.save()
        c.translate(self.x, self.y - 60 * (1 - e))
        c.rotate(self.rot + 2.5 * (1 - e))
        c.scale(sc, sc)
        r = skia.Rect.MakeLTRB(-w / 2, -h / 2, w / 2, h / 2)
        off = 1 + 1.6 * (1 - e)
        soft_shadow(c, res, r.makeOffset(SX * off, SY * off), 0.85 * a)
        c.saveLayer(r.makeOutset(8, 8), alpha_layer(a))
        paper_fill(c, res, r, self.rgb, self.seed)
        c.drawRect(r, lin(-w / 2, -h / 2, w / 2, h / 2, [(255, 255, 255, 22), (0, 0, 0, 0), (0, 0, 0, 26)], [0.0, 0.5, 1.0]))
        c.drawRect(r, paint((0, 0, 0), 0.18, stroke=4.0))
        if self.perf:                                      # a printer's tear-off edge along the top
            for k in range(int(w // 60)):
                c.drawCircle(-w / 2 + 30 + k * 60, -h / 2 + 50, 9, paint((150, 150, 150), 0.5))
        if self.clip:                                      # a steel gem clip over the top edge
            cx_ = self.clip
            p = paint((150, 156, 164), 0.95, stroke=16.0)
            c.drawRoundRect(skia.Rect.MakeLTRB(cx_ - 90, -h / 2 - 130, cx_ + 90, -h / 2 + 330), 80, 80, p)
            c.drawRoundRect(skia.Rect.MakeLTRB(cx_ - 55, -h / 2 - 60, cx_ + 55, -h / 2 + 250), 50, 50, p)
        self.extra(c, res, t)
        for row in self.rows:
            x = row.get("dx", 0.0)
            if row.get("align") == "left":
                x = -w / 2 + row.get("dx", 220.0)
            elif row.get("align") == "right":
                x = w / 2 - row.get("dx", 220.0)
            draw_row(c, res, dict(row, align=row.get("align", "center")), x, -h / 2 + row["dy"], 1.0, t)
        c.restore()
        c.restore()


class PayBar(It):
    """The pay bar on the payslip: 100% of pay, basic + DA (blue) then the other allowances (grey); a red dashed mark
    at half; on t_over the slice from basic to half fills blue (added back to wages). (x0, y) = left, top."""
    z = 46

    def __init__(self, x0, y, w, h, basic, half, t_in, t_half, t_over):
        super().__init__(t_in, None, None, True)
        self.x0, self.y, self.w, self.h, self.basic, self.half = x0, y, w, h, basic, half
        self.t_half, self.t_over = t_half, t_over

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.y - 600, self.x0 + self.w + 300, self.y + self.h + 600)

    def cues(self):
        return [("slide", self.t_in, 0.12, {}), ("marker", self.t_half, 0.12, {}), ("click", self.t_over, 0.14, {})]

    def xb(self, f):
        return self.x0 + self.w * f

    def draw(self, c, res, t):
        k = ease_in_out(ramp(t, self.t_in, 0.5))
        if k <= 0:
            return
        x0, y, w, h = self.x0, self.y, self.w, self.h
        r = skia.Rect.MakeXYWH(x0, y, w * k, h)
        c.drawRect(skia.Rect.MakeXYWH(x0, y, w, h), paint((0, 0, 0), 0.05))
        xb = self.xb(self.basic)
        c.save(); c.clipRect(r)
        c.drawRect(skia.Rect.MakeLTRB(x0, y, xb, y + h), paint((60, 100, 205), 0.92))
        c.drawRect(skia.Rect.MakeLTRB(xb, y, x0 + w, y + h), paint((170, 166, 160), 0.9))
        # hatched allowances
        for q in range(int(w // 70)):
            xx = x0 + q * 70
            if xx > xb:
                c.drawLine(xx, y + h, xx + h * 0.5, y, paint((120, 116, 112), 0.5, stroke=6.0))
        u = ease_out_cubic(ramp(t, self.t_over, 0.45))
        if u > 0:
            xh = self.xb(self.half)
            c.drawRect(skia.Rect.MakeLTRB(xb, y, xb + (xh - xb) * u, y + h), paint((60, 100, 205), 0.92))
            c.drawRect(skia.Rect.MakeLTRB(xb, y, xb + (xh - xb) * u, y + h),
                       paint((255, 255, 255), 0.45 * bump(t, self.t_over + 0.3, 0.06, 0.5)))
        c.restore()
        c.drawRect(skia.Rect.MakeXYWH(x0, y, w, h), paint(PRINT, 0.75, stroke=6.0))
        # the half mark (red dashes), drawn down on t_half
        kh = ease_in_out(ramp(t, self.t_half, 0.3))
        if kh > 0:
            xh = self.xb(self.half)
            p = paint(RED, 0.95, stroke=14.0)
            p.setPathEffect(skia.DashPathEffect.Make([42.0, 26.0], 0.0))
            c.drawLine(xh, y - 150, xh, y - 150 + (h + 300) * kh, p)


class Stamp(It):
    """A round rubber-stamp impression in red ink (double ring), thumped down at t_in: GRATUITY CAP / Rs 20 LAKH / MAX.
    Ink is uneven (speckled) and the impression slightly rotated."""
    z = 47

    def __init__(self, x, y, r, top, mid, bot, t_in, rot=-8.0):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.r, self.top, self.mid, self.bot, self.rot = x, y, r, top, mid, bot, rot
        rng = np.random.default_rng(20)
        self.specks = [(rng.uniform(-1, 1) * r, rng.uniform(-1, 1) * r, rng.uniform(8, 30)) for _ in range(260)]

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.r - 300, self.y - self.r - 300, 2 * self.r + 600, 2 * self.r + 600)

    def cues(self):
        return [("stamp", self.t_in, 0.35, {})]

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        u = ease_out_cubic(ramp(t, self.t_in, 0.12))
        c.save()
        c.translate(self.x, self.y)
        c.rotate(self.rot)
        s = 1.0 + 0.10 * (1 - u)
        c.scale(s, s)
        r = self.r
        lay = skia.Paint()
        lay.setAlphaf(0.88 * u)
        c.saveLayer(skia.Rect.MakeXYWH(-r - 60, -r - 60, 2 * r + 120, 2 * r + 120), lay)
        ink = paint(RED, 1.0, stroke=44.0)
        c.drawCircle(0, 0, r, ink)
        c.drawCircle(0, 0, r - 90, paint(RED, 1.0, stroke=16.0))
        dtext(c, res, self.top, 0, -r * 0.30, r * 0.21, "lab", paint(RED, 1.0), 0.08, "center")
        size = min(r * 0.50, fit(self.mid, r * 1.45, "fig"))
        dtext(c, res, self.mid, 0, r * 0.20, size, "fig", paint(RED, 1.0), 0.0, "center")
        dtext(c, res, self.bot, 0, r * 0.55, r * 0.17, "lab", paint(RED, 1.0), 0.2, "center")
        er = skia.Paint(AntiAlias=True)                    # the uneven ink: knock out specks
        er.setBlendMode(skia.BlendMode.kDstOut)
        er.setColor(col((0, 0, 0), 150))
        for (sx_, sy_, sr) in self.specks:
            c.drawCircle(sx_, sy_, sr, er)
        c.restore()
        c.restore()
        if u < 1:                                          # the thump's flash of ink
            c.drawCircle(self.x, self.y, self.r * 1.1, paint(RED, 0.12 * (1 - u), blur=60))


class CapBar(It):
    """A thin bar to scale under the stamp: 0 .. Rs 20 lakh (outline), the example's Rs 2.88 lakh filled at its start."""
    z = 46

    def __init__(self, x0, y, w, h, frac, t_in, t_fill):
        super().__init__(t_in, None, None, True)
        self.x0, self.y, self.w, self.h, self.frac, self.t_fill = x0, y, w, h, frac, t_fill

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, self.y - 400, self.x0 + self.w + 200, self.y + self.h + 400)

    def cues(self):
        return [("slide", self.t_fill, 0.1, {})]

    def draw(self, c, res, t):
        k = ease_in_out(ramp(t, self.t_in, 0.45))
        if k <= 0:
            return
        r = skia.Rect.MakeXYWH(self.x0, self.y, self.w * k, self.h)
        c.drawRect(r, paint((0, 0, 0), 0.05))
        c.drawRect(r, paint(PRINT, 0.8, stroke=6.0))
        for q in range(1, 20):                             # a tick per Rs 1 lakh
            xx = self.x0 + self.w * q / 20
            if xx < self.x0 + self.w * k:
                c.drawLine(xx, self.y + self.h - 40, xx, self.y + self.h, paint(PRINT, 0.5, stroke=4.0))
        u = ease_out_cubic(ramp(t, self.t_fill, 0.4))
        if u > 0:
            c.drawRect(skia.Rect.MakeXYWH(self.x0, self.y, self.w * self.frac * u, self.h), paint((60, 100, 205), 0.95))


class Highlight(It):
    """A yellow highlighter swipe behind a printed line (drawn under the words: z 45)."""
    z = 45

    def __init__(self, x0, y0, x1, y1, t_in, rot=0.0):
        super().__init__(t_in, None, None, True)
        self.r, self.rot = skia.Rect.MakeLTRB(x0, y0, x1, y1), rot

    def bounds(self, res):
        return self.r.makeOutset(300, 300)

    def cues(self):
        return [("marker", self.t_in, 0.1, {})]

    def draw(self, c, res, t):
        k = ease_in_out(ramp(t, self.t_in, 0.35))
        if k <= 0:
            return
        r = self.r
        p = paint((255, 226, 60), 0.62)
        p.setBlendMode(skia.BlendMode.kMultiply)
        c.save()
        c.rotate(self.rot, r.centerX(), r.centerY())
        c.drawRoundRect(skia.Rect.MakeLTRB(r.left(), r.top(), r.left() + r.width() * k, r.bottom()), 40, 40, p)
        c.restore()


class Flash(It):
    """A brief warm flare over a figure already on screen (the hook number on 'Two lakh')."""
    z = 57

    def __init__(self, x, y, text, size, times, rgb=(255, 140, 110)):
        super().__init__(-5.0, None, None, False)
        self.x, self.y, self.text, self.size, self.times, self.rgb = x, y, text, size, times, rgb

    def bounds(self, res):
        w = mw(self.text, self.size, "fig")
        return skia.Rect.MakeLTRB(self.x - w / 2 - 300, self.y - self.size, self.x + w / 2 + 300, self.y + 300)

    def draw(self, c, res, t):
        k = max([bump(t, tt, 0.06, 0.7) for tt in self.times] + [0.0])
        if k <= 0.01:
            return
        p = paint(self.rgb, 0.5 * k, blur=self.size * 0.07)
        p.setBlendMode(skia.BlendMode.kPlus)
        dtext(c, res, self.text, self.x, self.y, self.size, "fig", p, 0.0, "center")


# ------------------------------------------------------------------ the light
SKEW = skia.Matrix.MakeAll(1.0, 0.30, 0.0, -0.08, 0.96, 0.0, 0.0, 0.0, 1.0)     # the sun's slant on the table


class Light(Item):
    """The sun through the grille: the grille's soft shadow multiplied over everything (one layer, so tile seams never
    double up), a warm pool brightest at the upper left, and dust motes drifting in the light (whole cycles)."""
    z = 88

    def __init__(self, motes, k=1.0, z=88, pool=True):
        super().__init__(-5.0, None, None, False)
        self.motes, self.z, self.pool = motes, z, pool
        shd = tuple(SUN[i] - k * (SUN[i] - SHADE[i]) for i in range(3))
        cm = []
        for i, (s_, h_) in enumerate(zip(SUN, shd)):
            row = [0.0] * 5
            row[i] = (s_ - h_) / 255.0
            row[4] = h_ / 255.0
            cm += row
        cm += [0, 0, 0, 1, 0]
        self.cf = skia.ColorFilters.Matrix(cm)

    def draw(self, c, res, t):
        v = res.view
        lp_ = skia.Paint()
        lp_.setBlendMode(skia.BlendMode.kMultiply)
        c.saveLayer(v, lp_)
        c.drawRect(v, paint((255, 255, 255), 1.0))
        c.save()
        c.concat(SKEW)
        inv = skia.Matrix()
        SKEW.invert(inv)
        pv = inv.mapRect(v)
        p = skia.Paint()
        p.setColorFilter(self.cf)
        tile_rect(c, tex(res, "grille", 1024), pv, BOARD.GRILLE_W, p, ox=600.0, oy=-300.0,
                  pad=2.0 / max(1e-6, res.screen_scale))
        c.restore()
        if self.pool:
            g = rad(-3000.0, -6000.0, 26000.0, [(255, 252, 244), (246, 230, 206), (214, 190, 162)], [0.0, 0.55, 1.0])
            g.setBlendMode(skia.BlendMode.kMultiply)
            c.drawRect(v, g)
        c.restore()
        # dust motes in the sunbeam
        mp = skia.Paint(AntiAlias=True)
        mp.setBlendMode(skia.BlendMode.kPlus)
        mp.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 5.0))
        for (x0, y0, ax, ay, kx, ky, ph, r_, a_) in self.motes:
            x = x0 + ax * math.sin(2 * math.pi * kx * t / DUR + ph)
            y = y0 + ay * math.sin(2 * math.pi * ky * t / DUR + ph * 1.7)
            if not v.contains(x, y):
                continue
            tw = 0.6 + 0.4 * math.sin(2 * math.pi * (kx + ky) * t / DUR + ph * 3.1)
            mp.setColor(col((255, 236, 200), int(255 * a_ * tw)))
            c.drawCircle(x, y, r_, mp)


# ------------------------------------------------------------------ the frame's own bands
class Band(Item):
    """Bottom: from y down, the table in deep shade (opaque: nothing behind the captions). Top: a soft shade (the
    player's icons)."""
    z = 95

    def __init__(self, y, top, soft=0.022):
        super().__init__(-5.0, None, None, False)
        self.y, self.top, self.soft = y, top, soft

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, Hh = size.width(), size.height()
        m = c.getTotalMatrix()
        c.save(); c.resetMatrix()
        if self.top:
            y0, y1 = Hh * (self.y + self.soft / 2), Hh * (self.y - self.soft / 2)
            r = skia.Rect.MakeLTRB(0, 0, W, y0)
        else:
            y0, y1 = Hh * (self.y - self.soft / 2), Hh * (self.y + self.soft / 2)
            r = skia.Rect.MakeLTRB(0, y0, W, Hh)
        c.saveLayer(r, None)
        if not self.top:
            c.drawRect(r, paint(BG, 1.0))
            c.save(); c.clipRect(r); c.setMatrix(m)
            table_base(c, res, res.view)
            c.restore()
            c.drawRect(r, lin(0, y0, 0, Hh, [(16, 8, 4, 196), (14, 7, 3, 222), (8, 4, 2, 238)], [0.0, 0.3, 1.0]))
        else:
            c.drawRect(r, lin(0, 0, 0, y0, [(10, 5, 2, 190), (16, 8, 4, 100)]))
        mk = lin(0, y0, 0, y1, [(0, 0, 0, 0), (0, 0, 0, 255)])
        mk.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(skia.Rect.MakeLTRB(0, min(y0, y1), W, max(y0, y1)), mk)
        c.restore()
        c.restore()


class Disclaimer(Item):
    """The fixed lines just under the scene, all film long."""
    z = 97

    def __init__(self, lines, frac_y=0.688, size_frac=0.0158, gap=0.024):
        super().__init__(-5.0, None, None, False)
        self.lines, self.fy, self.fs, self.gap = lines, frac_y, size_frac, gap

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, Hh = size.width(), size.height()
        c.save(); c.resetMatrix()
        fs = min([Hh * self.fs] + [fit(s, 0.78 * W, "note", 0.0) for s in self.lines])
        for i, s in enumerate(self.lines):
            x, y = 0.465 * W, Hh * (self.fy + i * self.gap)
            dtext(c, res, s, x, y, fs, "note", paint((0, 0, 0), 0.6, blur=fs * 0.25), 0.0, "center")
            dtext(c, res, s, x, y, fs, "note", paint((240, 232, 220), 0.95), 0.0, "center")
        c.restore()


# ------------------------------------------------------------------ the film
def build_film(doc):
    global DUR
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    DUR = dur
    BOARD.make()
    look = dict(board="charcoal.png", bg=BG, grade=(1.03, 1.0, 0.95), grain=0.02, glow=0.12, vignette=0.42,
                curve=0.10, dim=DIM)
    film = Film(dur, fps=30, look=look)
    kit.use_look("paper")
    film.fade_in, film.fade_out = 0.0, 0.0                       # the last frame IS the first frame
    film.room_tone = []
    add = film.add
    film._frames = []

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.42, zmax=1.0, radius=None):
        zw, zh = (RIGHT_F - LEFT_F) * FW / (x1 - x0), (BOT_F - TOP_F) * FH / (y1 - y0)
        z = min(zmax, zw, zh) * k
        film._frames.append((round(t, 2), round(zw, 3), round(zh, 3)))
        cx = (x0 + x1) / 2 + (0.5 - (LEFT_F + RIGHT_F) / 2) * FW / z
        cy = (y0 + y1) / 2 + (0.5 - (TOP_F + BOT_F) / 2) * FH / z
        film.cam(t, cx, cy, z, rot)
        lx, ly = light or ((x0 + x1) / 2, (y0 + y1) / 2)
        film.focus(t, lx, ly, radius or 0.80 * FH / z, strength)
        return z

    def sh(b, dx=0.0, dy=0.0):
        return (b[0] + dx, b[1] + dy, b[2] + dx, b[3] + dy)

    # ------------------------------------------------------------ word times
    t1_two, t1_lakh = W(1, "Two"), W(1, "lakh")
    t2_fifty, t2_ten = W(2, "fifty"), W(2, "ten")
    t3_take, t3_wages, t3_basic = W(3, "Take"), W(3, "wages"), W(3, "basic")
    t4_div, t4_26, t4_one, t4_pay = W(4, "Divide"), W(4, "twenty-six"), W(4, "one"), W(4, "pay")
    t5_each, t5_fif = W(5, "Each"), W(5, "fifteen")
    t6_ten, t6_hun, t6_pay, t6_two = W(6, "Ten"), W(6, "hundred"), W(6, "pay"), W(6, "two")
    t7_perm, t7_five = W(7, "Permanent"), W(7, "five")
    t8_nov, t8_fixed, t8_one, t8_pro = W(8, "November"), W(8, "fixed-term"), W(8, "one"), W(8, "pro")
    t9_allow, t9_half, t9_excess, t9_wages, t9_raise = W(9, "allowances"), W(9, "half"), W(9, "excess"), \
        W(9, "wages"), W(9, "raising")
    t10_cap, t10_twenty, t10_tax = W(10, "capped"), W(10, "twenty"), W(10, "tax-free")
    t11_know, t11_basic, t11_grat = W(11, "know"), W(11, "basic"), W(11, "gratuity")
    t12_ten = W(12, "Ten")

    # ============================================================ the world
    board = Table()
    film.items[film.items.index(film.board)] = board
    film.board = board
    CX = 5600.0
    clusters = {}
    GX0, GY0, CW, CH, GXP, GYP = -1620.0, 4600.0, 270.0, 92.0, 60.0, 20.0
    add(Register(rules_top=[-3060.0, -775.0, -395.0, 345.0, 805.0, 1225.0, 1645.0],
                 rules_bot=[2645.0, 3305.0, 3705.0, 4105.0]))

    # ============================================================ A HOOK (frame 0; lines 1-2; the loop)
    big = min(820.0, fit(F.HOOK_BIG, 3300.0, "fig"))
    hook_rows = [
        dict(text=F.REG_TITLE, dy=-2700.0, size=300.0, font="fig", kind="print", track=0.22, align="center"),
        dict(text=F.HOOK_BIG, dy=-1430.0, size=big, font="fig", kind="red", track=0.0, align="center"),
        dict(text=F.HOOK_SUB[0], dy=-820.0, size=300.0, font="lab", kind="print", track=0.03, align="center",
             max_w=3300.0),
        dict(text=F.HOOK_SUB[1], dy=-440.0, size=300.0, font="lab", kind="print", track=0.03, align="center"),
        dict(text=F.HOOK_Q, dy=300.0, size=430.0, font="pen", kind="blue", track=0.0, align="center", max_w=3300.0),
        dict(text=F.HOOK_SRC, dy=760.0, size=150.0, font="note", kind="grey", track=0.01, align="center", max_w=3300.0),
    ]
    add(Words(0.0, 0.0, hook_rows, w=3400.0, h=1000.0))
    add(Pen([("m", -1500.0, -2570.0), ("l", 1500.0, -2570.0)], -5.0, rgb=PRINT, width=10.0, sound=False, alpha=0.8))
    add(Pen([("m", -1500.0, -2535.0), ("l", 1500.0, -2535.0)], -5.0, rgb=PRINT, width=5.0, sound=False, alpha=0.8))
    add(Flash(0.0, -1430.0, F.HOOK_BIG, big, (t1_two - 0.03,)))
    a50, b50, s50 = row_span(hook_rows[2], 0.0, F.inr(F.WAGES))
    a10, b10, s10 = row_span(hook_rows[3], 0.0, f"{F.YEARS} YEARS")
    t_leaveA = L(3) + 0.2
    add(Pen([("m", a50 - 20, -820.0 + 60), ("c", a50 + 300, -820.0 + 80, b50 - 300, -820.0 + 50, b50 + 30, -820.0 + 70)],
            t2_fifty - 0.05, dur=0.3, width=20.0, t_out=t_leaveA))
    add(Pen([("m", a10 - 20, -440.0 + 60), ("c", a10 + 300, -440.0 + 75, b10 - 300, -440.0 + 50, b10 + 30, -440.0 + 66)],
            t2_ten - 0.05, dur=0.3, width=20.0, t_out=t_leaveA))
    bA = (-1720.0, -2980.0, 1720.0, 900.0)
    clusters["A"] = bA

    # ============================================================ B FORMULA + GRID (lines 3-8)
    t_elig = L(7) - 0.05
    xl, xr = GX0, -GX0
    rows_f = [
        dict(text=F.F1[0], dy=2600.0, size=275.0, font="pen", kind="blue", t=t3_take - 0.05, wipe=0.35, max_w=1250.0),
        dict(text=F.F1[1], dy=2600.0, size=275.0, font="pen", kind="blue", t=t3_wages + 0.1, wipe=0.45, max_w=1720.0,
             align="right", dx=xr),
        dict(text=F.F1[2], dy=2840.0, size=160.0, font="note", kind="grey", t=t3_basic - 0.05, max_w=3200.0),
        dict(text=F.F2[0], dy=3260.0, size=275.0, font="pen", kind="blue", t=t4_26 - 0.08, wipe=0.3, max_w=1250.0),
        dict(text=F.F2[1], dy=3260.0, size=275.0, font="pen", kind="blue", t=t4_one - 0.05, wipe=0.4, max_w=1720.0,
             align="right", dx=xr),
        dict(text=F.F3[0], dy=3660.0, size=275.0, font="pen", kind="blue", t=t5_fif - 0.08, wipe=0.3, max_w=1250.0),
        dict(text=F.F3[1], dy=3660.0, size=275.0, font="pen", kind="blue", t=t5_fif + 0.25, wipe=0.4, max_w=1720.0,
             align="right", dx=xr),
        dict(text=F.F4[0], dy=4060.0, size=275.0, font="pen", kind="blue", t=t6_ten - 0.08, wipe=0.3, max_w=1250.0),
        dict(text=F.F4[1], dy=4060.0, size=275.0, font="pen", kind="blue", t=t6_hun - 0.05, wipe=0.4, max_w=1720.0,
             align="right", dx=xr),
    ]
    for r_ in rows_f:
        r_.setdefault("dx", xl)
    add(Words(0.0, 0.0, rows_f, away=(t_elig, None), w=3400.0, h=4200.0))
    # the grid's print: years along the top, days down the side
    grid_rows = [dict(text=F.GRID_COL[i], dy=GY0 - 60.0, size=175.0, font="lab", kind="print", align="center",
                      dx=GX0 + i * (CW + GXP) + CW / 2, track=0.0) for i in range(F.YEARS)]
    grid_rows += [dict(text=F.GRID_HEAD, dy=GY0 - 270.0, size=140.0, font="labm", kind="grey", align="center",
                       dx=0.0, track=0.14)]
    add(Words(0.0, 0.0, grid_rows, w=3400.0, h=GY0 + 3000.0))
    # the ink: column 1 on 'fifteen' (bottom up), then columns 2-10 in a sweep from 'Ten'
    ink = {}
    a5, b5 = t5_fif - 0.05, t5_fif + 0.55
    for j in range(F.DAYS_PER_YEAR):
        ink[(0, j)] = a5 + (b5 - a5) * j / (F.DAYS_PER_YEAR - 1)
    a6, b6 = t6_ten + 0.05, t6_hun + 0.1
    for i in range(1, F.YEARS):
        for j in range(F.DAYS_PER_YEAR):
            ink[(i, j)] = a6 + (b6 - a6) * ((i - 1) + j / F.DAYS_PER_YEAR) / (F.YEARS - 1)
    assert len(ink) == F.DAYS_TOTAL
    grid = add(Grid(GX0, GY0, CW, CH, GXP, GYP, F.YEARS, F.MONTH_DAYS, ink, month=(t3_take + 0.15, t5_fif + 0.3),
                    tint=[(0, F.PERM_YEARS - 1, (220, 70, 70), t7_perm, None), (0, 0, (60, 100, 220), t8_fixed, None)]))
    add(Count(grid, t4_26 - 0.05, 0.75, t4_pay + 0.35))
    # 26 days = one month: a blue bracket down the left side, its label written up the margin
    gy1 = GY0 + grid.height()
    bx = GX0 - 150.0
    add(Pen([("m", bx + 50, GY0), ("l", bx, GY0 + 40), ("l", bx, gy1 - 40), ("l", bx + 50, gy1)], t4_26 + 0.1,
            dur=0.4, width=18.0, sound=False))
    # one day ringed: the bottom square of column 1
    c00 = grid.cell(0, 0)
    add(Pen([("o", c00.centerX(), c00.centerY(), CW * 0.68, CH * 1.15)], t4_one - 0.1, dur=0.35, width=16.0,
            t_out=t5_fif - 0.1))
    # 15 days: a red line across the grid at the top of the 15th square, "15 / DAYS" in the right margin
    y15 = grid.row_top(F.DAYS_PER_YEAR - 1) - GYP / 2
    add(Pen([("m", GX0 - 40, y15), ("l", -GX0 + 60, y15)], t5_fif + 0.05, dur=0.5, rgb=RED, width=16.0))
    add(Words(0.0, 0.0, [
        dict(text=str(F.DAYS_PER_YEAR), dy=y15 + 210.0, size=230.0, font="pen", kind="red", align="center", dx=1790.0,
             t=t5_fif + 0.05),
        dict(text="DAYS", dy=y15 + 340.0, size=120.0, font="lab", kind="red", align="center", dx=1790.0, track=0.05,
             t=t5_fif + 0.05),
        dict(text=str(F.MONTH_DAYS), dy=GY0 + 190.0, size=200.0, font="pen", kind="blue", align="center", dx=1790.0,
             t=t4_26 + 0.1),
        dict(text="DAYS", dy=GY0 + 310.0, size=110.0, font="lab", kind="blue", align="center", dx=1790.0, track=0.05,
             t=t4_26 + 0.1),
    ], w=3600.0, h=GY0 + 3000.0))
    # key, total
    add(Words(0.0, 0.0, [dict(text=F.GRID_KEY, dy=gy1 + 230.0, size=130.0, font="note", kind="grey", align="center",
                              max_w=3300.0, t=t4_one)], away=(t_elig, None), w=3400.0, h=gy1 + 300.0))
    big2 = min(760.0, fit(F.TOTAL_BIG, 3000.0, "fig"))
    add(Words(0.0, 0.0, [
        dict(text=F.TOTAL_EQ, dy=gy1 + 650.0, size=230.0, font="lab", kind="print", align="center", track=0.03,
             max_w=3300.0, t=t6_ten - 0.05),
        dict(text=F.TOTAL_BIG, dy=gy1 + 1400.0, size=big2, font="fig", kind="red", align="center", ph=True,
             t=t6_two - 0.03),
        dict(text=F.TOTAL_LAKH, dy=gy1 + 1760.0, size=260.0, font="lab", kind="red", align="center", track=0.04,
             t=t6_two - 0.03),
        dict(text=F.TOTAL_NOTE, dy=gy1 + 2010.0, size=130.0, font="note", kind="grey", align="center", max_w=3200.0,
             t=t6_two + 0.2),
    ], t_in=t6_ten - 0.3, away=(t_elig, None), w=3400.0, h=gy1 + 2100.0))
    add(Flash(0.0, gy1 + 1400.0, F.TOTAL_BIG, big2, (t6_two - 0.03,), rgb=(255, 120, 90)))
    add(Pen([("m", -1500.0, gy1 + 820.0), ("l", 1500.0, gy1 + 820.0)], t6_ten + 0.1, dur=0.35, rgb=RED, width=12.0,
            sound=False, away=(t_elig, None)))
    # eligibility (lines 7-8): over the formula's place, brackets onto the year columns
    x_c4 = grid.cell(F.PERM_YEARS - 1, 0).right()
    sp_ = min(300.0, fit(" ".join(F.PERM_TXT), 3100.0, "pen", 0.02))
    sf_ = min(300.0, fit(" ".join(F.FTE_TXT[:2]), 3100.0, "pen", 0.02))
    add(Words(0.0, 0.0, [
        dict(text=F.PERM_TXT[0], dy=2600.0, size=sp_, font="pen", kind="red", dx=xl, t=t7_perm - 0.05, wipe=0.4),
        dict(text=F.PERM_TXT[1], dy=2600.0, size=sp_, font="pen", kind="red", dx=xl + mw(F.PERM_TXT[0], sp_, "pen", 0.02) + 0.42 * sp_,
             t=t7_five - 0.05, wipe=0.25),
        dict(text=F.COVER_TXT, dy=2840.0, size=140.0, font="note", kind="grey", dx=xl, max_w=3240.0, t=t7_five),
        dict(text=F.FTE_DATE, dy=3260.0, size=190.0, font="lab", kind="blue", dx=xl, track=0.04, max_w=3240.0,
             t=t8_nov - 0.05),
        dict(text=F.FTE_TXT[0], dy=3660.0, size=sf_, font="pen", kind="blue", dx=xl, t=t8_fixed - 0.05, wipe=0.4),
        dict(text=F.FTE_TXT[1], dy=3660.0, size=sf_, font="pen", kind="blue", dx=xl + mw(F.FTE_TXT[0], sf_, "pen", 0.02) + 0.42 * sf_,
             t=t8_one - 0.05, wipe=0.25),
        dict(text=F.FTE_TXT[2], dy=4060.0, size=190.0, font="lab", kind="blue", dx=xl, track=0.04, max_w=3240.0,
             t=t8_pro - 0.05),
    ], t_in=t_elig, w=3400.0, h=4000.0))
    x_c0 = grid.cell(0, 0).right()
    o1, o2 = 30.0, 14.0
    add(Pen([("m", GX0 - o1, GY0 - o1), ("l", x_c4 + o1, GY0 - o1), ("l", x_c4 + o1, gy1 + o1), ("l", GX0 - o1, gy1 + o1),
             ("l", GX0 - o1, GY0 - o1)], t7_five - 0.1, dur=0.55, rgb=RED, width=18.0))
    add(Pen([("m", GX0 - o2, GY0 - o2), ("l", x_c0 + o2, GY0 - o2), ("l", x_c0 + o2, gy1 + o2), ("l", GX0 - o2, gy1 + o2),
             ("l", GX0 - o2, GY0 - o2)], t8_one - 0.1, dur=0.45, rgb=BLUE, width=18.0))
    add(Words(0.0, 0.0, [dict(text=F.ELIG_SRC, dy=gy1 + 230.0, size=130.0, font="note", kind="grey", align="center",
                              max_w=3300.0, t=t_elig + 0.1)], t_in=t_elig, w=3400.0, h=gy1 + 300.0))
    bB = (-1720.0, 2380.0, 1720.0, gy1 + 2100.0)
    clusters["B"] = bB

    # ============================================================ C PAYSLIP (lines 9, 11)
    PY = 4850.0
    slip = add(Sheet(CX, PY, 3300.0, 4300.0, SLIP, rows=[
        dict(text=F.SLIP_HEAD, dy=360.0, size=200.0, font="lab", kind="grey", track=0.12),
        dict(text=F.SLIP_ROWS[0][0], dy=900.0, size=260.0, font="lab", kind="print", align="left", max_w=2050.0),
        dict(text=F.SLIP_ROWS[0][1], dy=900.0, size=280.0, font="fig", kind="print", align="right"),
        dict(text=F.SLIP_ROWS[1][0], dy=1320.0, size=260.0, font="lab", kind="print", align="left", max_w=2050.0),
        dict(text=F.SLIP_ROWS[1][1], dy=1320.0, size=280.0, font="fig", kind="print", align="right"),
        dict(text=F.SLIP_TOTAL[0], dy=1800.0, size=260.0, font="lab", kind="print", align="left"),
        dict(text=F.SLIP_TOTAL[1], dy=1800.0, size=280.0, font="fig", kind="print", align="right"),
        dict(text=F.HALF_TXT, dy=2130.0, size=170.0, font="pen", kind="red", t=t9_half - 0.02),
        dict(text=F.OVER_TXT, dy=3080.0, size=300.0, font="pen", kind="blue", t=t9_excess - 0.05, wipe=0.4,
             t_off=t11_know - 0.3),
        dict(text=F.OVER_SUB, dy=3360.0, size=210.0, font="lab", kind="blue", track=0.04, t=t9_wages - 0.05,
             t_off=t11_know - 0.3),
        dict(text=F.WAGES_TXT, dy=3800.0, size=270.0, font="lab", kind="print", track=0.03, t=t9_raise - 0.05,
             max_w=3000.0, t_off=t11_know - 0.3),
        dict(text=F.RULE_SRC, dy=4130.0, size=130.0, font="note", kind="grey", max_w=3000.0, t=t9_allow,
             t_off=t11_know - 0.3),
    ], t_in=L(9) - 0.25, rot=1.2, seed=31, perf=True, clip=-900.0))
    # rules across the slip (printed)
    sx0, sy0 = slip.to_world(-1430.0, 1450.0)
    sx1, sy1 = slip.to_world(1430.0, 1450.0)
    add(Pen([("m", sx0, sy0), ("l", sx1, sy1)], L(9) - 0.2, dur=0.01, rgb=PRINT, width=6.0, sound=False, alpha=0.7))
    sx0, sy0 = slip.to_world(-1430.0, 470.0)
    sx1, sy1 = slip.to_world(1430.0, 470.0)
    add(Pen([("m", sx0, sy0), ("l", sx1, sy1)], L(9) - 0.2, dur=0.01, rgb=PRINT, width=4.0, sound=False, alpha=0.5))

    class SlipBar(PayBar):
        def draw(self, c, res, t):
            c.save()
            c.translate(slip.x, slip.y)
            c.rotate(slip.rot)
            c.translate(-slip.x, -slip.y)
            PayBar.draw(self, c, res, t)
            c.restore()
    bar_w = 2800.0
    bx0, by0 = slip.x - bar_w / 2, slip.y - slip.h / 2 + 2350.0
    add(SlipBar(bx0, by0, bar_w, 300.0, F.PS_BASIC / 100, F.HALF_PCT / 100, t9_allow - 0.05, t9_half - 0.05,
                t9_excess))
    # the lesson (line 11): the basic + DA row ringed; a chit over the slip's lower half
    rx, ry = slip.to_world(0.0, 820.0)
    add(Pen([("o", rx, ry, 1500.0, 215.0)], t11_basic - 0.1, dur=0.45, width=20.0))
    add(Sheet(CX - 10.0, PY + 1360.0, 3250.0, 1600.0, CHIT, rows=[
        dict(text=F.LESSON[0], dy=380.0, size=290.0, font="pen", kind="blue"),
        dict(text=F.LESSON[1], dy=780.0, size=400.0, font="pen", kind="blue", max_w=2700.0),
        dict(text=F.LESSON_SUB, dy=1110.0, size=170.0, font="lab", kind="print", track=0.02, max_w=2700.0,
             t=t11_grat - 0.05),
        dict(text=F.LESSON_SRC, dy=1380.0, size=110.0, font="note", kind="grey", max_w=2700.0, t=t11_grat),
    ], t_in=t11_know - 0.12, rot=-1.4, seed=41))
    bC = (CX - 1720.0, 2650.0, CX + 1720.0, 7050.0)
    clusters["C"] = bC

    # ============================================================ D CAP (line 10)
    DY = 9700.0
    card = add(Sheet(CX, DY, 3300.0, 4300.0, CARD, rows=[
        dict(text=F.CARD_HEAD, dy=300.0, size=180.0, font="lab", kind="grey", track=0.16),
        dict(text=F.CAP_SRC, dy=2470.0, size=140.0, font="note", kind="grey", max_w=3000.0),
        dict(text=F.BAR_YOU, dy=3200.0, size=170.0, font="pen", kind="blue", align="left", dx=250.0,
             t=t10_twenty + 0.45),
        dict(text=F.BAR_CAP, dy=2740.0, size=170.0, font="lab", kind="print", align="right", dx=250.0,
             t=t10_twenty + 0.3),
        dict(text=F.TAX_TXT[0], dy=3620.0, size=300.0, font="lab", kind="print", track=0.02, max_w=3000.0,
             t=t10_tax - 0.05),
        dict(text=F.TAX_TXT[1], dy=3900.0, size=210.0, font="lab", kind="grey", track=0.08, t=t10_tax + 0.05),
        dict(text=F.TAX_SRC, dy=4160.0, size=120.0, font="note", kind="grey", max_w=3000.0, t=t10_tax + 0.1),
    ], t_in=L(10) - 0.3, rot=-0.8, seed=51))
    sxw, syw = card.to_world(0.0, 1360.0)
    add(Stamp(sxw, syw, 880.0, F.CAP_TXT, F.CAP_BIG, "MAX", t10_twenty - 0.06))
    cbx, cby = card.to_world(-1400.0, 2830.0)
    add(CapBar(cbx, cby, 2800.0, 150.0, F.CAP_SHARE, t10_cap - 0.05, t10_twenty + 0.45))
    hx0, hy0 = card.to_world(-1450.0, 3370.0)
    add(Highlight(hx0, hy0, hx0 + 2900.0, hy0 + 320.0, t10_tax - 0.1, rot=-0.8))
    bD = (CX - 1720.0, 7550.0, CX + 1720.0, 11850.0)
    clusters["D"] = bD

    # ============================================================ camera
    z0 = frame(0.0, *bA, rot=-0.15, light=(0.0, -1100.0), k=0.97)
    frame(t1_lakh + 0.2, *sh(bA, 0.0, 20.0), rot=-0.1, k=0.985, light=(0.0, -1000.0))
    frame(t2_fifty + 0.1, *sh(bA, 0.0, 60.0), rot=-0.05, k=1.02, light=(0.0, -800.0))
    frame(E(2) + 0.1, *sh(bA, 0.0, 80.0), rot=0.0, k=1.04, light=(0.0, -700.0))
    b3 = (-1720.0, 2330.0, 1720.0, gy1 + 300.0)
    frame(L(3) + 0.4, *b3, rot=0.1, light=(-900.0, 4600.0))
    frame(E(3) + 0.05, *sh(b3, 0.0, 10.0), rot=0.06, k=1.01, light=(-1000.0, 4800.0))
    frame(t4_one + 0.1, *sh(b3, -60.0, 15.0), rot=0.03, k=1.02, light=(-1100.0, 5600.0))
    frame(E(4) + 0.05, *sh(b3, -60.0, 15.0), rot=0.0, k=1.025, light=(-1100.0, 5800.0))
    frame(E(5) + 0.05, *sh(b3, -40.0, 20.0), rot=-0.05, k=1.03, light=(-800.0, 5600.0))
    b6 = (-1720.0, 2380.0, 1720.0, gy1 + 2120.0)
    frame(t6_hun + 0.2, *b6, rot=-0.08, light=(0.0, 6400.0), strength=0.34)
    frame(E(6) + 0.1, *sh(b6, 0.0, 40.0), rot=-0.04, k=1.02, light=(0.0, 6800.0), strength=0.34)
    b7 = (-1720.0, 2380.0, 1720.0, gy1 + 300.0)
    frame(L(7) + 0.35, *b7, rot=0.08, light=(-600.0, 4400.0))
    frame(t8_fixed + 0.1, *sh(b7, 0.0, 10.0), rot=0.05, k=1.015, light=(-900.0, 4500.0))
    frame(E(8) + 0.05, *sh(b7, 0.0, 15.0), rot=0.03, k=1.025, light=(-900.0, 4600.0))
    frame(L(9) + 0.4, *bC, rot=-0.1, light=(CX, 4800.0))
    frame(t9_excess + 0.2, *sh(bC, 0.0, 40.0), rot=-0.06, k=1.02, light=(CX, 5300.0))
    frame(E(9) + 0.05, *sh(bC, 0.0, 60.0), rot=-0.03, k=1.03, light=(CX, 5500.0))
    frame(L(10) + 0.35, *bD, rot=0.1, light=(CX, 9400.0))
    frame(t10_tax + 0.1, *sh(bD, 0.0, 40.0), rot=0.06, k=1.02, light=(CX, 9800.0))
    frame(E(10) + 0.05, *sh(bD, 0.0, 60.0), rot=0.03, k=1.03, light=(CX, 9900.0))
    frame(L(11) + 0.35, *bC, rot=-0.08, light=(CX, 5000.0))
    frame(E(11) + 0.05, *sh(bC, 0.0, 50.0), rot=-0.04, k=1.03, light=(CX, 5300.0))
    frame(L(12) + 0.15, *sh(bC, 0.0, 60.0), rot=-0.03, k=1.035, light=(CX, 5300.0))
    t_A = W(12, "fifty") + 0.2                             # back on the hook page as '... fifty thousand a month' is said
    frame(t_A, *bA, rot=-0.15, light=(0.0, -1100.0), k=0.97)

    def wob(t):
        hx = 7 * math.sin(t * 0.83 + 1.3) + 4 * math.sin(t * 1.71 + 0.2) + 2.5 * math.sin(t * 3.3)
        hy = 6 * math.sin(t * 0.67 + 2.1) + 3.5 * math.sin(t * 1.93 + 1.1) + 2 * math.sin(t * 2.9 + 0.5)
        hr = 0.12 * math.sin(t * 0.51 + 0.4) + 0.05 * math.sin(t * 1.37)
        return hx, hy, hr
    k0 = [k for k in film.cam_keys if k[0] == 0.0][0]
    w0 = wob(0.0)
    n0 = int(math.ceil((dur - 0.5) * 30))
    hold = [n / 30 for n in range(n0, int(math.floor(dur * 30)) + 1)] + [dur]
    assert L(12) + 0.6 < t_A < hold[0] - 0.5, ("no room for the loop", L(12), t_A, hold[0])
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

    # the light: grille shadow + dust motes (whole cycles over the film, so they loop)
    rng = np.random.default_rng(1660)
    motes = []
    for _ in range(420):
        motes.append((rng.uniform(-3500, 9500), rng.uniform(-5000, 13500), rng.uniform(60, 260), rng.uniform(80, 320),
                      int(rng.integers(1, 4)), int(rng.integers(1, 4)), rng.uniform(0, 6.28), rng.uniform(5, 13),
                      rng.uniform(0.12, 0.42)))
    add(Light([], k=1.0, z=-80, pool=False))              # the grille's full shadow on the table
    add(Light(motes, k=0.45, z=88))                        # and softly over the paper (legible ink)
    add(Band(0.655, False))
    add(Band(0.058, True, soft=0.016))
    add(Disclaimer([F.SOURCES_TXT, F.DISCLAIMER_TXT]))

    # ============================================================ sound
    film.cue("impact", t1_two - 0.02, 0.08)
    film.cue("impact", t4_26 - 0.02, 0.05)
    film.cue("impact", t5_fif - 0.02, 0.06)
    film.cue("boom", t6_two - 0.03, 0.12)
    film.cue("impact", t7_five - 0.02, 0.05)
    film.cue("impact", t9_excess - 0.02, 0.05)
    film.cue("shimmer", t11_basic - 0.02, 0.08)
    film._ink = sorted(ink.values())
    writes = []
    for it in film.items:                                  # the ballpoint: every written row and pen stroke
        if isinstance(it, Words):
            writes += [(r_["t"], r_["wipe"]) for r_ in it.rows if r_.get("wipe") and r_.get("t") is not None
                       and not any(ch.isdigit() for ch in r_["text"])]
        elif isinstance(it, Pen) and it.t_in > 0 and it.dur >= 0.1:
            writes.append((it.t_in, it.dur))
    film._writes = sorted(writes)
    film._swell = t6_two - 0.7
    auto = [x for x in film.all_cues() if x["type"] == "whoosh" and x["gain"] >= 0.3]
    film.auto_whoosh = False
    starts = [L(i) for i in sorted(doc.seg)]
    ends = [E(i) for i in sorted(doc.seg)]
    for x in auto:
        t_w, g_w = max(0.0, x["t"] - 0.08), round(min(0.4, 0.55 * x["gain"]), 2)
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
    import json as _json
    spans = []
    wj = doc.dir / "audio" / "words.json"
    if wj.exists():
        for ln in _json.loads(wj.read_text()).get("lines", {}).values():
            spans += [tuple(w_) for w_ in ln if w_[0] is not None]
    cues = film.all_cues()
    film.auto_cues = False
    film.sfx = []
    for x in cues:
        g = x["gain"]
        if x["type"] in ("slide", "tick", "pencil", "ticks", "marker", "click", "stamp"):
            g = min(g, 0.12)
        if x["type"] not in ("whoosh", "boom", "riser") and any(-0.15 <= x["t"] - s0 <= 0.3 for s0 in starts if s0 > 0.5):
            g = min(g, 0.06)
        if x["type"] in ("slide", "tick", "pencil", "click", "shimmer", "ticks", "marker", "pop", "drop", "snip", "stamp") and \
                any(a_ - 0.05 <= x["t"] <= b_ for a_, b_ in spans):
            g = min(g, 0.05)
        film.sfx.append(dict(x, gain=round(g, 3)))
    film._z0 = z0
    film._clusters = clusters
    film._hits = dict(t0=0.0, l1=t1_lakh + 0.3, l2=E(2) - 0.1, l3=E(3) - 0.1, l4=E(4) - 0.1, l5=E(5) - 0.05,
                      l6=E(6) + 0.1, l7=E(7) - 0.05, l8=E(8) - 0.1, l9=E(9) - 0.1, l10=E(10) - 0.1, l11=E(11) - 0.1,
                      l12=E(12) - 0.1, loop=t_A, end=dur - 0.03)
    film._timing_report = T.report()
    return film
