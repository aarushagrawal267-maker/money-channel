"""149: IS COLLEGE WORTH IT? DEGREE HOLDERS EARN $774 MORE A WEEK.  Vertical Short (1080x1920) on this film's own
world, THE CARD CATALOGUE AFTER HOURS (make_board.py textures): a dark walnut reading-room table seen from straight
above, lit by green banker's lamps, with catalogue drawers pulled out and laid on it, cream catalogue cards typed on a
typewriter (red top rule, faint blue lines, the rod hole), a library date-due slip, brass label frames, violet
rubber-stamp ink and a red pencil.

  TRUE SCALE  one catalogue card per dollar of median weekly pay (2025): a drawer of 966 cards (high school, no
              college) beside a drawer of 1,740 (bachelor's or higher), at one spacing; the 774 extra cards light up
              as the gap. In line 8 two red-pencil flags on the same scale: $1,374 (top quarter of high-school grads)
              sits further along than $1,166 (bottom quarter of college grads). In line 6, 52 violet stamps of $774 on
              a date-due slip, one per week.
  THE TYPE    Zilla Slab Bold (printed labels, the question, figures), Special Elite (typewriter), Space Mono Bold
              (rubber stamps and tab figures), Caveat Bold (red pencil), Barlow Condensed (fixed lines). Every figure
              comes from facts.py; a figure appears whole on its spoken word, never rolling or typed digit by digit.
  Layout (x: column centres XL / XR; y down):
      A  hook card + stamped slip      1, 2, 13      (XL, 300..4650)
      B  the two drawers               3, 4, 5, 8    (XL, 5900..13700; gap slip and flag labels in the left lane)
      C  the date-due slip, 52 stamps  6             (XR, 6300..11650)
      D  the median card               7             (XR, 12300..14900)
      E  two loan cards + 3 fronts     9, 10         (XR, 15600..19100)
      F  the search card               11, 12        (XL, 14700..17700)
Camera: A -> B (HS) -> B wide -> B close-up (single cards) -> B wide -> C -> D -> B flags -> E -> E fronts -> F ->
wide over the whole table -> A = the frame-0 key; the last 0.6 s hold it frame by frame (the handheld wobble cancelled,
as in films 128-148). Resting frames keep lettering between 7 % and 64 % of the height and 5 % and 88 % of the width;
Band redraws the empty table below 65.5 % and a dark fade above 6.1 % (captions, fixed lines, icons).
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
BG = (9, 6, 4)                    # the table far from any lamp
DIM = (5, 3, 2)
CREAM = (240, 231, 207)           # catalogue card stock
CREAM2 = (232, 219, 188)          # the older slips
BUFF = (205, 176, 118)            # guide cards and their tabs
CARD_EDGE = (226, 214, 186)       # a card's top edge in the drawer
CARD_GAP = (58, 44, 30)           # the dark between cards
INK = (34, 30, 34)                # typewriter ribbon
INK2 = (112, 104, 98)             # faint typing, notes
PRINT = (40, 30, 26)              # printed labels
RULE = (196, 56, 50)              # the red rule on a card
BLUE = (128, 156, 196)            # the faint lines
VIOLET = (92, 52, 166)            # rubber-stamp ink
RED_P = (206, 44, 40)             # red pencil
RED_INK = (186, 30, 34)           # a red stamp
BRASS = (204, 158, 70)
BRASS_D = (104, 72, 26)
BRASS_L = (252, 224, 150)
HILITE = (255, 214, 120)          # the gap cards, lit
WARM = (255, 204, 140)            # lamp light
GLASS = (22, 118, 66)             # banker's lamp shade

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.08, 0.64        # a framed box sits between 8 % and 64 % of the height
LEFT_F, RIGHT_F = 0.06, 0.865    # ... and between 6 % and 86.5 % of the width

# ------------------------------------------------------------------ geography (world px, y down)
XL, XR = 0.0, 5800.0
CARD_P = 3.5                      # world px per card in a drawer (one card = $1 a week)
INNER_W = 1500.0                  # inside width of a drawer
WALL = 90.0
BA_CX, HS_CX = -160.0, 1970.0     # drawer centres (bachelor's or higher on the left, high school on the right)
LANE = (-2760.0, -1060.0)         # the free lane left of the drawers (the gap slip, then the flag label)
YB = 5900.0                       # top of the drawer label cards
FRONT_Y = YB + 1330.0             # the oak drawer fronts
CARDS_Y0 = FRONT_Y + 290.0        # the first card


def card_y(n):
    """y of the n-th card's position in a drawer (n cards fill up to here)."""
    return CARDS_Y0 + n * CARD_P


LOOP = None

# ------------------------------------------------------------------ helpers (as in films 120-148)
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


def ellipse_path(cx, cy, rx, ry, start=-100.0, sweep=380.0):
    p = skia.Path()
    p.addArc(skia.Rect.MakeLTRB(cx - rx, cy - ry, cx + rx, cy + ry), start, min(359.9, sweep))
    if sweep > 360:
        p.arcTo(skia.Rect.MakeLTRB(cx - rx * 1.03, cy - ry * 1.05, cx + rx * 1.03, cy + ry * 1.05), start + 359.9,
                sweep - 360, False)
    return p


# ------------------------------------------------------------------ lettering styles
def type_style(c, res, text, x, y, s, font, rgb, a, align="left", track=0.0):
    """Typewriter ribbon on card stock: a hair soft, a faint second strike."""
    if a <= 0.01:
        return
    dtext(c, res, text, x + s * 0.008, y + s * 0.006, s, font, paint(rgb, 0.25 * a, blur=max(0.8, s * 0.012)), track, align)
    dtext(c, res, text, x, y, s, font, paint(rgb, 0.92 * a, blur=max(0.5, s * 0.004)), track, align)


def print_style(c, res, text, x, y, s, font, rgb, a, align="left", track=0.0):
    """Letterpress-printed label: crisp ink."""
    if a <= 0.01:
        return
    dtext(c, res, text, x, y, s, font, paint(rgb, 0.96 * a, blur=max(0.4, s * 0.0025)), track, align)


def stamp_style(c, res, text, x, y, s, font, rgb, a, align="left", track=0.0):
    """Rubber stamp: the ink a little uneven and broken where it did not take (ink.png knocked out)."""
    if a <= 0.01:
        return
    w = tw(res, text, s, font, track)
    x0 = x - w / 2 if align == "center" else x - w if align == "right" else x
    r = skia.Rect.MakeLTRB(x0 - s * 0.15, y - s * 1.05, x0 + w + s * 0.15, y + s * 0.35)
    c.saveLayer(r, None)
    dtext(c, res, text, x, y, s, font, paint(rgb, 0.86 * a, blur=max(0.8, s * 0.008)), track, align)
    p = skia.Paint(AntiAlias=True)
    p.setBlendMode(skia.BlendMode.kDstOut)
    p.setAlphaf(0.85)
    tile_rect(c, tex(res, "ink", 1024), r, BOARD.INK_W * max(0.35, s / 700), 133.0, 71.0, p)
    c.restore()


def pencil_style(c, res, text, x, y, s, font, rgb, a, align="left", track=0.0):
    """Red pencil on card: waxy, grainy."""
    if a <= 0.01:
        return
    w = tw(res, text, s, font, track)
    x0 = x - w / 2 if align == "center" else x - w if align == "right" else x
    r = skia.Rect.MakeLTRB(x0 - s * 0.1, y - s * 1.0, x0 + w + s * 0.1, y + s * 0.4)
    c.saveLayer(r, None)
    dtext(c, res, text, x, y, s, font, paint(rgb, 0.95 * a), track, align)
    p = skia.Paint(AntiAlias=True)
    p.setBlendMode(skia.BlendMode.kDstOut)
    p.setAlphaf(0.45)
    tile_rect(c, tex(res, "ink", 1024), r, BOARD.INK_W * max(0.25, s / 1400), 41.0, 87.0, p)
    c.restore()


STYLES = {"type": type_style, "print": print_style, "stamp": stamp_style, "pencil": pencil_style}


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


class Sheet(It):
    """A piece of card or paper lying on the table: a catalogue card (red rule, faint blue lines, the rod hole), a
    slip, a label. (x, y) = centre. Slides into place over 0.35 s from `slide` (an offset) when t_in > 0. Text and
    marks placed ON it (Txt, Stroke, ... with on=sheet) share its position, rotation and slide."""
    z = 40

    def __init__(self, x, y, w, h, t_in=-5.0, rot=0.0, kind="card", rule=None, lines=True, hole=True, rgb=CREAM,
                 slide=(0.0, 700.0), t_out=None, z=None, away=None, dim=None, sound=True, gain=0.12, grid=None,
                 corner=40.0, rule2=False, rule_rgb=RULE):
        super().__init__(t_in, t_out, z, sound)
        self.x, self.y, self.w, self.h, self.rot, self.kind = x, y, w, h, rot, kind
        self.rule, self.lines, self.hole, self.rgb, self.slide = rule, lines, hole, rgb, slide
        self.away, self.dim, self.gain, self.grid, self.corner = away, dim, gain, grid, corner
        self.rule2, self.rule_rgb = rule2, rule_rgb

    def offset(self, t):
        if self.t_in <= 0:
            return 0.0, 0.0, 1.0
        u = ease_out_cubic(ramp(t, self.t_in, 0.35))
        return self.slide[0] * (1 - u), self.slide[1] * (1 - u), ramp(t, self.t_in, 0.12)

    def apply(self, c, t):
        dx, dy, _ = self.offset(t)
        c.translate(self.x + dx, self.y + dy)
        if self.rot:
            c.rotate(self.rot)

    def xy(self, lx, ly):
        """World point of a local point (at rest)."""
        r = math.radians(self.rot)
        return (self.x + lx * math.cos(r) - ly * math.sin(r), self.y + lx * math.sin(r) + ly * math.cos(r))

    def box(self):
        hw, hh = self.w / 2, self.h / 2
        pts = [self.xy(sx * hw, sy * hh) for sx in (-1, 1) for sy in (-1, 1)]
        return (min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts))

    def bounds(self, res):
        x0, y0, x1, y1 = self.box()
        m = 300 + abs(self.slide[0]) + abs(self.slide[1])
        return skia.Rect.MakeLTRB(x0 - m, y0 - m, x1 + m, y1 + m)

    def cues(self):
        return [("slide", self.t_in, self.gain, {})] if self.t_in > 0 else []

    def alpha(self, t):
        return self.fade(t) * self.offset(t)[2]

    def draw(self, c, res, t):
        a = self.alpha(t)
        if a <= 0.01 or (self.t_in > 0 and t < self.t_in):
            return
        hw, hh = self.w / 2, self.h / 2
        c.save()
        self.apply(c, t)
        rr = rrect(-hw, -hh, hw, hh, self.corner)
        c.drawRRect(rr.makeOffset(30, 55) if hasattr(rr, "makeOffset") else rr, paint((0, 0, 0), 0.62 * a, blur=70))
        c.saveLayer(skia.Rect.MakeLTRB(-hw - 10, -hh - 10, hw + 10, hh + 10), paint((255, 255, 255), a))
        c.clipRRect(rr, skia.ClipOp.kIntersect, True)
        c.drawRect(skia.Rect.MakeLTRB(-hw, -hh, hw, hh), lin(-hw, -hh, hw, hh, [mix(self.rgb, (255, 255, 255), 0.06),
                                                                               self.rgb, shade(self.rgb, 0.93)]))
        tile_rect(c, tex(res, "fibre", 1024), skia.Rect.MakeLTRB(-hw, -hh, hw, hh), BOARD.FIBRE_W,
                  (self.x * 0.37) % BOARD.FIBRE_W, (self.y * 0.29) % BOARD.FIBRE_W)
        if self.lines and self.rule is not None:
            step = 210.0
            y = self.rule + step
            while y < hh - 120:
                c.drawLine(-hw + 60, y, hw - 60, y, paint(BLUE, 0.28, stroke=7))
                y += step
        if self.rule is not None:
            c.drawLine(-hw + 50, self.rule, hw - 50, self.rule, paint(self.rule_rgb, 0.85, stroke=12))
            if self.rule2:
                c.drawLine(-hw + 50, self.rule + 34, hw - 50, self.rule + 34, paint(self.rule_rgb, 0.85, stroke=7))
        if self.grid:
            gx0, gy0, gx1, gy1, ncol, nrow = self.grid
            for i in range(nrow + 1):
                yy = gy0 + (gy1 - gy0) * i / nrow
                c.drawLine(gx0, yy, gx1, yy, paint(BLUE, 0.45, stroke=8))
            for j in range(ncol + 1):
                xx = gx0 + (gx1 - gx0) * j / ncol
                c.drawLine(xx, gy0, xx, gy1, paint(BLUE, 0.45, stroke=8))
        # handled edges: a soft darkening at the border
        c.drawRRect(rr, paint((120, 96, 60), 0.22, stroke=40, blur=30))
        c.restore()
        if self.hole:
            hy = hh - 150
            c.drawCircle(0, hy, 62, paint((18, 12, 8), 0.95 * a))
            c.drawCircle(0, hy + 8, 62, paint((0, 0, 0), 0.35 * a, blur=10))
        c.restore()


class Txt(It):
    """Lettering. With on=sheet, (x, y) are local to the sheet's centre (y = baseline) and the text moves with it.
    style type (typed on letter by letter over `write` s), print (rises in), stamp (thumped in whole), pencil (written
    on left to right). A figure is never typed or written on part by part: any text with a digit lands whole (pressed
    in). A figure may wait as a placeholder `ph` from t_in until t_land, when it is knocked out and the figure pressed
    in. pulse: emphasis bumps; lit: moments it glows."""
    z = 70

    def __init__(self, text, x, y, size, font="type", rgb=INK, t_in=-5.0, align="left", style="type", on=None,
                 t_land=None, ph=None, max_w=None, t_out=None, track=0.0, write=None, pulse=(), lit=(),
                 lit_rgb=None, sound=True, gain=0.1, rot=0.0, z=None, away=None, dim=None, border=None, ph_rgb=None):
        super().__init__(t_in, t_out, z, sound)
        self.text, self.x, self.y, self.size, self.font, self.rgb = text, x, y, size, font, rgb
        self.align, self.style, self.on, self.t_land, self.ph = align, style, on, t_land, ph
        self.max_w, self.track, self.pulse, self.lit, self.gain, self.rot = max_w, track, pulse, lit, gain, rot
        self.lit_rgb = lit_rgb or BRASS_L
        self.away, self.dim, self.border, self.ph_rgb = away, dim, border, ph_rgb or rgb
        if write is None:
            write = min(0.9, 0.032 * len(text)) if style == "type" else (0.35 if style == "pencil" else 0.0)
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
        m = 700 + (abs(self.on.slide[0]) + abs(self.on.slide[1]) if self.on is not None else 0)
        return skia.Rect.MakeLTRB(x0 - m, y0 - m, x1 + m, y1 + m)

    def cues(self):
        if self.t_land is not None and self.t_land > 0:
            return [("stamp" if self.style == "stamp" else "pop", self.t_land, self.gain + 0.08, {})]
        if self.t_in <= 0:
            return []
        if self.style == "stamp":
            return [("stamp", self.t_in, self.gain + 0.06, {})]
        if self.style == "type":
            n = max(1, int(self.write / 0.09))
            return [("tick", self.t_in + j * self.write / n, self.gain * 0.8, {}) for j in range(n)]
        if self.style == "pencil":
            return [("pencil", self.t_in, self.gain, {"dur": max(0.25, self.write)})]
        return [("pop", self.t_in, self.gain, {})]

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
        return self.fade(t) > 0.01 and self.state(t) is not None

    def draw(self, c, res, t):
        a = self.fade(t)
        if self.on is not None:
            a *= self.on.alpha(t)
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
        if g > 0:
            add_glow(c, cx_, cy_, max(x1 - x0, y1 - y0) * 0.7, WARM, 0.22 * g)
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
            elif self.style == "print":
                k = ramp(t, t0, 0.2)
                dy = (1 - ease_out_cubic(ramp(t, t0, 0.3))) * s * 0.2
            else:                                                    # typed / written on, left to right
                u = ramp(t, t0, self.write)
                if u < 1:
                    if self.style == "type":
                        n = len(text)
                        shown = int(math.ceil(u * n))
                        xw = x0 + tw(res, text[:shown], s, self.font, self.track)
                    else:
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


class Stroke(It):
    """A pencil or ink mark along a path, drawn on over dur (on=sheet: local coordinates)."""
    z = 66

    def __init__(self, pts, t_in, dur=0.3, rgb=RED_P, w=26, t_out=None, sound=True, z=None, alpha=0.92, gain=0.08,
                 path=None, on=None, wob=6.0, seed=1.0, away=None, dim=None, dash=None, arrow=0.0):
        super().__init__(t_in, t_out, z, sound)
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
        if a <= 0.01 or (self.t_in > 0 and t < self.t_in):
            return
        u = 1.0 if self.t_in <= 0 or self.dur <= 0 else ease_in_out(ramp(t, self.t_in, self.dur))
        pth = partial_path(self.path, u)
        c.save()
        if self.on is not None:
            self.on.apply(c, t)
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


class Drawer(It):
    """A catalogue drawer pulled out and laid on the table, seen from above: oak sides, an oak front with a brass cup
    pull, and `n` catalogue cards standing in it at CARD_P apart (one card = $1 a week), a tabbed buff guide card
    every 100. The cards run in from the front between fill = (t0, t1) (no figure rolls with them). hi = (n0, n1,
    t_on, t_off): those cards light up in sweep order. ghost = (n1, t_on, t_off): a dashed outline and faint ghost
    cards from n to n1 (beyond the drawer's end). marks: [(n, t_on, t_off, label)] red-pencil lines across."""
    z = 30

    def __init__(self, cx, n, t_in, fill, hi=None, ghost=None, marks=(), slide=-900.0, t_out=None, away=None):
        super().__init__(t_in, t_out, None, True)
        self.cx, self.n, self.fill, self.hi, self.ghost, self.marks, self.slide = cx, n, fill, hi, ghost, marks, slide
        self.away = away
        self.x0, self.x1 = cx - INNER_W / 2, cx + INNER_W / 2
        self.y_end = card_y(n)

    def offset(self, t):
        if self.t_in <= 0:
            return 0.0, 1.0
        u = ease_out_cubic(ramp(t, self.t_in, 0.45))
        return self.slide * (1 - u), ramp(t, self.t_in, 0.15)

    def bounds(self, res):
        y1 = card_y(max(self.n, self.ghost[0] if self.ghost else 0)) + 400
        xs = [self.x0 - WALL - 300, self.x1 + WALL + 300] + [v for mk in self.marks if len(mk) >= 6 for v in mk[4:6]]
        return skia.Rect.MakeLTRB(min(xs) - 100, FRONT_Y - 400 + min(0, self.slide), max(xs) + 100, y1)

    def cues(self):
        out = [("slide", self.t_in, 0.22, {})] if self.t_in > 0 else []
        if self.fill and self.fill[0] > 0:
            out.append(("ticks", self.fill[0], 0.07, {}))
        if self.hi:
            out.append(("shimmer", self.hi[2], 0.09, {}))
        if self.ghost:
            out.append(("pencil", self.ghost[1], 0.06, {"dur": 0.4}))
        return out

    def count(self, t):
        if not self.fill or self.fill[0] <= 0:
            return self.n
        t0, t1 = self.fill
        return int(round(self.n * ease_in_out(ramp(t, t0, t1 - t0))))

    def draw(self, c, res, t):
        a = self.fade(t)
        dy, ka = self.offset(t)
        a *= ka
        if a <= 0.01 or (self.t_in > 0 and t < self.t_in):
            return
        c.save()
        c.translate(0, dy)
        x0, x1 = self.x0, self.x1
        yb = self.y_end + 40                                   # inside of the back wall
        body = skia.Rect.MakeLTRB(x0 - WALL, FRONT_Y, x1 + WALL, yb + WALL)
        c.drawRect(body.makeOffset(40, 70), paint((0, 0, 0), 0.65 * a, blur=80))
        c.saveLayer(body, paint((255, 255, 255), a))
        c.clipRect(body)
        tile_rect(c, tex(res, "oak", 1024), body, BOARD.OAK_W, (self.cx * 0.3) % BOARD.OAK_W, 0.0)
        c.drawRect(body, paint((40, 22, 8), 0.18))
        c.drawRect(skia.Rect.MakeLTRB(x0, CARDS_Y0 - 30, x1, yb), paint(CARD_GAP, 1.0))
        k = res.screen_scale
        sp = CARD_P * k                                         # screen px per card
        nshow = self.count(t)
        v = res.view
        i0 = max(0, int((v.top() - dy - CARDS_Y0) / CARD_P) - 2)
        i1 = min(nshow, int((v.bottom() - dy - CARDS_Y0) / CARD_P) + 2)
        hi_n = self.hi_count(t)
        hi_k = self.hi_level(t)
        lines_k = max(0.0, min(1.0, (sp - 1.4) / 1.6))          # single cards show once they are > 1.4 px apart
        avg = mix(CARD_EDGE, CARD_GAP, 0.27)
        if nshow > 0 and i1 > i0:
            if lines_k < 1:                                     # the packed cards as one block, from far away ...
                c.drawRect(skia.Rect.MakeLTRB(x0 + 8, card_y(i0), x1 - 8, card_y(i1)), paint(shade(avg, 0.96), 1 - lines_k))
                if self.hi and hi_n > self.hi[0]:
                    h0, h1 = max(i0, self.hi[0]), min(i1, hi_n)
                    if h1 > h0:
                        c.drawRect(skia.Rect.MakeLTRB(x0 + 8, card_y(h0), x1 - 8, card_y(h1)),
                                   paint(mix(avg, HILITE, 0.75 * hi_k), 1 - lines_k))
            if lines_k > 0:                                     # ... and card by card up close
                for i in range(i0, i1):
                    y = card_y(i)
                    jit = (hsh(i, 3) - 0.5) * 18
                    cc = shade(CARD_EDGE, 0.86 + 0.14 * hsh(i, 5))
                    if self.hi and self.hi[0] <= i < hi_n:
                        cc = mix(cc, HILITE, 0.7 * hi_k)
                    c.drawRect(skia.Rect.MakeLTRB(x0 + 10 + jit, y, x1 - 10 + jit, y + CARD_P * 0.62), paint(cc, lines_k))
                    if sp > 3.5:                                 # the top edge catching the lamp
                        c.drawRect(skia.Rect.MakeLTRB(x0 + 10 + jit, y, x1 - 10 + jit, y + CARD_P * 0.18),
                                   paint((255, 248, 228), 0.5 * lines_k))
            for g in range(F.GUIDE_EVERY, nshow + 1, F.GUIDE_EVERY):       # a tabbed guide card every 100
                y = card_y(g)
                if y < v.top() - dy - 400 or y > v.bottom() - dy + 400:
                    continue
                c.drawRect(skia.Rect.MakeLTRB(x0 + 6, y - CARD_P * 0.8, x1 - 6, y + CARD_P * 0.9), paint(BUFF, 0.95))
                pos = (0.22, 0.5, 0.78)[((g // F.GUIDE_EVERY) + 2) % 3]
                tx_ = x0 + INNER_W * pos
                tr = rrect(tx_ - 240, y - 6, tx_ + 240, y + 200, 26)
                c.drawRRect(tr.makeOffset(10, 18), paint((0, 0, 0), 0.4, blur=14))
                c.drawRRect(tr, paint(BUFF, 1.0))
                c.drawRRect(tr, paint(shade(BUFF, 0.75), 1.0, stroke=6))
                dtext(c, res, f"${g:,}", tx_, y + 148, 118, "stamp", paint(shade(BRASS_D, 0.7), 0.92), 0.0, "center")
        c.restore()
        if self.ghost:                                          # where the drawer WOULD reach: dashed, faint
            n1, tg0, tg1 = self.ghost
            kg = ramp(t, tg0, 0.3) * (1 - ramp(t, tg1, 0.3)) if tg1 else ramp(t, tg0, 0.3)
            if kg > 0.01:
                gy0, gy1 = yb + WALL, card_y(n1)
                gyu = gy0 + (gy1 - gy0) * ease_in_out(ramp(t, tg0, 0.5))
                rr = skia.Rect.MakeLTRB(x0 - WALL * 0.5, gy0 - 20, x1 + WALL * 0.5, gyu)
                c.drawRect(rr, paint(CARD_EDGE, 0.08 * kg * a))
                yy = gy0 + 10 * CARD_P
                while yy < gyu - 4:                              # faint ghost cards, one line per ten
                    c.drawLine(x0 + 30, yy, x1 - 30, yy, paint(CARD_EDGE, 0.16 * kg * a, stroke=5))
                    yy += 10 * CARD_P
                p = paint(CARD_EDGE, 0.75 * kg * a, stroke=14)
                p.setPathEffect(skia.DashPathEffect.Make([60, 40], 0))
                pth = skia.Path()
                pth.moveTo(rr.left(), rr.top()); pth.lineTo(rr.left(), rr.bottom()); pth.lineTo(rr.right(), rr.bottom())
                pth.lineTo(rr.right(), rr.top())
                c.drawPath(pth, p)
        # the oak front with its brass cup pull
        fr = skia.Rect.MakeLTRB(x0 - WALL - 30, FRONT_Y, x1 + WALL + 30, FRONT_Y + 250)
        c.drawRect(fr.makeOffset(0, 26), paint((0, 0, 0), 0.5 * a, blur=26))
        c.save(); c.clipRect(fr)
        tile_rect(c, tex(res, "oak", 1024), fr, BOARD.OAK_W, 211.0, 77.0, paint((255, 255, 255), a))
        c.drawRect(fr, lin(0, fr.top(), 0, fr.bottom(), [(255, 230, 190, int(60 * a)), (0, 0, 0, 0), (0, 0, 0, int(90 * a))]))
        c.restore()
        px0, px1 = self.cx - 230, self.cx + 230
        c.drawRRect(rrect(px0, FRONT_Y + 60, px1, FRONT_Y + 200, 60), lin(0, FRONT_Y + 60, 0, FRONT_Y + 200,
                    [(*BRASS_L, int(255 * a)), (*BRASS, int(255 * a)), (*BRASS_D, int(255 * a))]))
        c.drawRRect(rrect(px0 + 40, FRONT_Y + 90, px1 - 40, FRONT_Y + 150, 30), paint(BRASS_D, 0.55 * a))
        c.restore()

    def _marks(self, c, res, t, a):
        for mk in self.marks:
            n, tm0, tm1, rgb = mk[:4]
            km = ramp(t, tm0, 0.05) * (1 - ramp(t, tm1, 0.3)) if tm1 else ramp(t, tm0, 0.05)
            if km <= 0.01:
                continue
            u = ease_in_out(ramp(t, tm0, 0.35))
            y = card_y(n)
            x0, x1 = mk[4:6] if len(mk) >= 6 else (self.x0 - WALL - 90, self.x1 + WALL + 90)
            pth = wobble_path([(x0, y), (x0 + (x1 - x0) * u, y + 6)], 5, n * 0.1)
            c.drawPath(pth, paint((0, 0, 0), 0.35 * a * km, stroke=34, blur=10))
            c.drawPath(pth, paint(rgb, 0.95 * a * km, stroke=30))

    def draw_marks(self, c, res, t):
        a = self.fade(t)
        dy, ka = self.offset(t)
        a *= ka
        if a <= 0.01 or (self.t_in > 0 and t < self.t_in):
            return
        c.save(); c.translate(0, dy)
        self._marks(c, res, t, a)
        c.restore()

    def hi_count(self, t):
        if not self.hi:
            return 0
        n0, n1, t0, _ = self.hi
        return int(n0 + (n1 - n0) * ease_in_out(ramp(t, t0, 0.7)))

    def hi_level(self, t):
        if not self.hi:
            return 0.0
        _, _, t0, t1 = self.hi
        return ramp(t, t0, 0.1) * (1 - 0.65 * ramp(t, t1, 0.5)) if t1 else ramp(t, t0, 0.1)


class Marks(Item):
    """The red-pencil lines of the drawers, drawn above both drawers (a line may cross the other drawer)."""
    z = 35

    def __init__(self, drawers):
        super().__init__(-5.0, None, None, False)
        self.drawers = drawers

    def bounds(self, res):
        rs = [d.bounds(res) for d in self.drawers]
        return skia.Rect.MakeLTRB(min(r.left() for r in rs), min(r.top() for r in rs), max(r.right() for r in rs),
                                  max(r.bottom() for r in rs))

    def draw(self, c, res, t):
        for d in self.drawers:
            d.draw_marks(c, res, t)


class StampGrid(It):
    """The date-due slip's 52 stamps, one per cell, thumped in one after another between t0 and t1 (reading order:
    down the first column, then the next). Each stamp shows the same figure, whole."""
    z = 60

    def __init__(self, on, text, cells, t0, t1, size, rgb=VIOLET):
        super().__init__(t0, None, None, True)
        self.on, self.text, self.cells, self.t0, self.t1, self.size, self.rgb = on, text, cells, t0, t1, size, rgb

    def bounds(self, res):
        x0, y0, x1, y1 = self.on.box()
        return skia.Rect.MakeLTRB(x0 - 900, y0 - 900, x1 + 900, y1 + 900)

    def cues(self):
        n = len(self.cells)
        out = []
        for j in range(0, n, 6):
            tj = self.t0 + (self.t1 - self.t0) * j / max(1, n - 1)
            out.append(("stamp", tj, 0.05, {}))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * self.on.alpha(t)
        if a <= 0.01 or t < self.t0:
            return
        n = len(self.cells)
        c.save()
        self.on.apply(c, t)
        for j, (x, y) in enumerate(self.cells):
            tj = self.t0 + (self.t1 - self.t0) * j / max(1, n - 1)
            if t < tj:
                break
            sc = pop_scale(t, tj, 0.16, 0.3)
            rot = (hsh(j, 9) - 0.5) * 7
            c.save()
            c.translate(x + (hsh(j, 2) - 0.5) * 40, y + (hsh(j, 4) - 0.5) * 30)
            c.rotate(rot); c.scale(sc, sc)
            stamp_style(c, res, self.text, 0, self.size * 0.36, self.size, "stamp", self.rgb,
                        a * (0.78 + 0.22 * hsh(j, 7)) * ramp(t, tj, 0.04), "center")
            c.restore()
        c.restore()


class Front(It):
    """A catalogue drawer front standing in the table's light: oak, a brass label frame with a typed card, a brass cup
    pull. lit = [(t_on, t_off)]: it glows and slides out a little on its word."""
    z = 45

    def __init__(self, x, y, w, h, label, t_in, lit=(), size=230):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.w, self.h, self.label, self.lit, self.size = x, y, w, h, label, lit, size

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w, self.y - self.h, self.x + self.w, self.y + self.h)

    def cues(self):
        out = [("slide", self.t_in, 0.12, {})] if self.t_in > 0 else []
        for e in self.lit:
            out.append(("click", e[0] if isinstance(e, tuple) else e, 0.18, {}))
        return out

    def box(self, res):
        return (self.x - self.w / 2, self.y - self.h / 2, self.x + self.w / 2, self.y + self.h / 2)

    def draw(self, c, res, t):
        a = self.fade(t)
        if self.t_in > 0:
            a *= ramp(t, self.t_in, 0.2)
        if a <= 0.01:
            return
        g = glow_at(t, self.lit)
        out = 70 * g
        hw, hh = self.w / 2, self.h / 2
        c.save()
        c.translate(self.x, self.y + out + (1 - ease_out_cubic(ramp(t, self.t_in, 0.3))) * 300 * (self.t_in > 0))
        r = skia.Rect.MakeLTRB(-hw, -hh, hw, hh)
        c.drawRect(r.makeOffset(30, 60 + out * 0.5), paint((0, 0, 0), 0.6 * a, blur=60))
        c.save(); c.clipRect(r)
        tile_rect(c, tex(res, "oak", 1024), r, BOARD.OAK_W, (self.x * 0.21) % BOARD.OAK_W, 0.0, paint((255, 255, 255), a))
        c.drawRect(r, lin(0, -hh, 0, hh, [(255, 230, 190, int(50 * a)), (0, 0, 0, 0), (0, 0, 0, int(80 * a))]))
        c.restore()
        c.drawRect(r.makeInset(30, 30), paint((60, 34, 12), 0.5 * a, stroke=14))
        # brass label frame + card
        fw, fh = hw - 70, self.size * 0.95
        fy = -hh + 120 + fh
        fr = skia.Rect.MakeLTRB(-fw, fy - fh, fw, fy + fh * 0.55)
        c.drawRect(fr.makeOffset(8, 14), paint((0, 0, 0), 0.5 * a, blur=10))
        c.drawRect(fr.makeOutset(26, 26), lin(0, fr.top(), 0, fr.bottom(), [(*BRASS_L, int(255 * a)), (*BRASS, int(255 * a)),
                                                                             (*BRASS_D, int(255 * a))]))
        c.drawRect(fr, paint(mix(CREAM, BRASS_L, 0.6 * g), a))
        for sx in (-1, 1):
            c.drawCircle(sx * (fw + 13), fy - fh * 0.22, 9, paint(BRASS_D, a))
        sz = min(self.size, fit(res, self.label, 2 * fw - 80, "head"))
        print_style(c, res, self.label, 0, fy - fh * 0.22 + cap_h(res, "head", sz) / 2, sz, "head", PRINT, a, "center")
        # pull
        py = hh - 230
        c.drawRRect(rrect(-200, py - 70, 200, py + 70, 60), lin(0, py - 70, 0, py + 70, [(*BRASS_L, int(255 * a)),
                                                                                       (*BRASS, int(255 * a)),
                                                                                       (*BRASS_D, int(255 * a))]))
        c.drawRRect(rrect(-160, py - 30, 160, py + 25, 30), paint(BRASS_D, 0.55 * a))
        if g > 0.01:
            add_glow(c, 0, 0, max(hw, hh) * 1.4, WARM, 0.18 * g)
        c.restore()


class Bars(It):
    """The median, shown: nine earners as pencil bars, shortest to tallest; the middle one in violet."""
    z = 62

    def __init__(self, on, x, base, w, hmax, t_in, t_mid, n=9):
        super().__init__(t_in, None, None, True)
        self.on, self.x, self.base, self.w, self.hmax, self.t_mid, self.n = on, x, base, w, hmax, t_mid, n

    def bounds(self, res):
        x0, y0, x1, y1 = self.on.box()
        return skia.Rect.MakeLTRB(x0 - 900, y0 - 900, x1 + 900, y1 + 900)

    def cues(self):
        return [("pencil", self.t_in, 0.06, {"dur": 0.5})]

    def bar(self, i):
        pitch = self.w / self.n
        bx = self.x - self.w / 2 + pitch * (i + 0.5)
        h = self.hmax * (0.28 + 0.72 * i / (self.n - 1))
        return bx, h, pitch

    def draw(self, c, res, t):
        a = self.fade(t) * self.on.alpha(t)
        if a <= 0.01 or t < self.t_in:
            return
        c.save()
        self.on.apply(c, t)
        mid = self.n // 2
        for i in range(self.n):
            bx, h, pitch = self.bar(i)
            u = ease_out_cubic(ramp(t, self.t_in + 0.04 * i, 0.25))
            if u <= 0:
                continue
            rgbb = VIOLET if (i == mid and t >= self.t_mid) else (80, 74, 72)
            bw = pitch * 0.5
            r = skia.Rect.MakeLTRB(bx - bw / 2, self.base - h * u, bx + bw / 2, self.base)
            c.drawRect(r, paint(rgbb, 0.85 * a))
        c.drawLine(self.x - self.w / 2 - 40, self.base + 14, self.x + self.w / 2 + 40, self.base + 14, paint(INK, 0.8 * a, stroke=14))
        c.restore()


class Dressing(It):
    """Table dressing, seen from above: a banker's lamp (green glass shade, brass), a pencil, a stamp pad."""
    z = 20

    def __init__(self, kind, x, y, s, rot=0.0):
        super().__init__(-5.0, None, None, False)
        self.kind, self.x, self.y, self.s, self.rot = kind, x, y, s, rot

    def bounds(self, res):
        r = self.s * 2.2
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def draw(self, c, res, t):
        s = self.s
        c.save()
        c.translate(self.x, self.y); c.rotate(self.rot)
        if self.kind == "lamp":
            add_glow(c, 0, s * 0.9, s * 3.2, WARM, 0.10, 0.8)
            add_glow(c, 0, 0, s * 1.6, (60, 200, 120), 0.05)
            c.drawCircle(0, s * 1.1, s * 0.62, paint((0, 0, 0), 0.6, blur=s * 0.12))        # base shadow
            c.drawCircle(0, s * 1.05, s * 0.55, rad(-s * 0.15, s * 0.9, s * 0.7, [BRASS_L, BRASS, BRASS_D]))
            c.drawRect(skia.Rect.MakeLTRB(-s * 0.06, -s * 0.1, s * 0.06, s * 1.0), lin(-s * 0.06, 0, s * 0.06, 0,
                       [BRASS_D, BRASS_L, BRASS_D]))
            sh = rrect(-s * 1.15, -s * 0.38, s * 1.15, s * 0.38, s * 0.36)
            c.drawRRect(sh.makeOffset(s * 0.08, s * 0.16), paint((0, 0, 0), 0.65, blur=s * 0.12))
            c.drawRRect(sh, lin(0, -s * 0.38, 0, s * 0.38, [(70, 190, 120), GLASS, (8, 52, 28)], [0.0, 0.45, 1.0]))
            c.drawRRect(rrect(-s * 1.0, -s * 0.3, s * 1.0, -s * 0.18, s * 0.06), paint((220, 255, 230), 0.35, blur=s * 0.03))
            for sx in (-1, 1):
                c.drawRRect(rrect(sx * s * 1.15 - s * 0.07, -s * 0.4, sx * s * 1.15 + s * 0.07, s * 0.4, s * 0.05),
                            lin(0, -s * 0.4, 0, s * 0.4, [BRASS_L, BRASS, BRASS_D]))
        elif self.kind == "pencil":
            L_ = s * 3.0
            c.drawRect(skia.Rect.MakeLTRB(-L_ / 2 + 20, -s * 0.1 + 30, L_ / 2 + 20, s * 0.1 + 30), paint((0, 0, 0), 0.5, blur=30))
            c.drawRect(skia.Rect.MakeLTRB(-L_ / 2, -s * 0.1, L_ / 2 - s * 0.45, s * 0.1),
                       lin(0, -s * 0.1, 0, s * 0.1, [(150, 30, 26), (214, 60, 50), (120, 20, 18)]))
            p = skia.Path()
            p.moveTo(L_ / 2 - s * 0.45, -s * 0.1); p.lineTo(L_ / 2, 0); p.lineTo(L_ / 2 - s * 0.45, s * 0.1); p.close()
            c.drawPath(p, paint((214, 180, 130), 1.0))
            p2 = skia.Path()
            p2.moveTo(L_ / 2 - s * 0.12, -s * 0.027); p2.lineTo(L_ / 2, 0); p2.lineTo(L_ / 2 - s * 0.12, s * 0.027); p2.close()
            c.drawPath(p2, paint(RED_P, 1.0))
            c.drawRect(skia.Rect.MakeLTRB(-L_ / 2 - s * 0.05, -s * 0.105, -L_ / 2 + s * 0.12, s * 0.105),
                       lin(0, -s * 0.1, 0, s * 0.1, [BRASS_L, BRASS, BRASS_D]))
        elif self.kind == "pad":
            r = rrect(-s, -s * 0.62, s, s * 0.62, s * 0.08)
            c.drawRRect(r.makeOffset(s * 0.06, s * 0.1), paint((0, 0, 0), 0.6, blur=s * 0.08))
            c.drawRRect(r, lin(-s, -s, s, s, [(70, 70, 74), (30, 30, 34), (90, 90, 96)]))
            c.drawRRect(rrect(-s * 0.86, -s * 0.48, s * 0.86, s * 0.48, s * 0.05), paint((58, 34, 104), 1.0))
            c.drawRRect(rrect(-s * 0.86, -s * 0.48, s * 0.86, s * 0.48, s * 0.05), paint((20, 10, 40), 0.5, stroke=s * 0.03))
            # the stamp's handle beside it (a turned wooden knob)
            c.drawCircle(s * 1.7, s * 0.1, s * 0.46, paint((0, 0, 0), 0.55, blur=s * 0.08))
            c.drawCircle(s * 1.65, 0, s * 0.42, rad(s * 1.55, -s * 0.12, s * 0.5, [(196, 140, 84), (130, 80, 40), (60, 34, 14)]))
        c.restore()


class Shade(Item):
    """Dims a part of the table (a cluster the camera has left but can still see) during windows [(t_on, t_off)]."""
    z = 90

    def __init__(self, x0, y0, x1, y1, windows, strength=0.7):
        super().__init__(-5.0, None, None, False)
        self.r = skia.Rect.MakeLTRB(x0, y0, x1, y1)
        self.windows, self.strength = windows, strength

    def bounds(self, res):
        return self.r.makeOutset(400, 400)

    def draw(self, c, res, t):
        k = 0.0
        for (t0, t1) in self.windows:
            k = max(k, ramp(t, t0, 0.4) * (1 - ramp(t, t1, 0.4)))
        if k <= 0.01:
            return
        c.drawRRect(skia.RRect.MakeRectXY(self.r, 300, 300), paint(DIM, self.strength * k, blur=200))


class Board(Item):
    """The static world: the walnut table under the lamps (pools of warm light at the clusters)."""
    z = -100
    POOLS = []

    def __init__(self):
        super().__init__(-5.0, None, None, False)

    def draw(self, c, res, t, empty=False):
        v = res.view
        c.drawRect(v, paint(BG, 1.0))
        wal = tex(res, "walnut", 1024)
        tile_rect(c, wal, v, BOARD.WALNUT_W, 0.0, 0.0)
        c.drawRect(v, paint((0, 0, 0), 0.42))
        for (x, y, r, a) in self.POOLS:
            if v.left() - r < x < v.right() + r and v.top() - r < y < v.bottom() + r:
                add_glow(c, x, y, r, WARM, a, 0.9)


class Band(Item):
    """Bottom (top=False): from y down, the table again, empty and darkened, so the captions and the fixed lines sit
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
            c.drawRect(r, lin(0, y0, 0, H, [(0, 0, 0, 120), (0, 0, 0, 150), (0, 0, 0, 200)], [0.0, 0.3, 1.0]))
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
            dtext(c, res, s, x, y, fs, "fixed", paint((232, 226, 214), 0.92), 0.02, "center")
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
    look = dict(board="walnut.png", bg=BG, grade=(1.02, 1.0, 0.95), grain=0.018, glow=0.14, vignette=0.55, curve=0.14,
                dim=DIM)
    film = Film(dur, fps=30, look=look)
    kit.use_look("night")
    film.fade_in, film.fade_out = 0.0, 0.0                       # the last frame IS the first frame
    film.room_tone = [[0, dur]]
    add = film.add
    film._frames = []
    film._labels = []
    res = doc.res()

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.22, zmax=1.6, radius=None, anchor="center"):
        """Camera key that frames the world box x0..x1, y0..y1 between LEFT_F..RIGHT_F and TOP_F..BOT_F."""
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

    def tx(*a, **kw):
        it = add(Txt(*a, **kw))
        film._labels.append(it)
        return it

    hold0 = math.ceil((dur - 0.6) * 30) / 30                     # the last 0.6 s hold the frame-0 key
    t_wide = L(13) + 0.25                                        # the pull-back over the whole table

    # ------------------------------------------------------------ word times
    t1_seven, t1_week, t1_college, t1_high = W(1, "Seven"), W(1, "week"), W(1, "college"), W(1, "high-school")
    t2_median, t2_full, t2_twenty = W(2, "median"), W(2, "full-time"), W(2, "twenty")
    t3_high, t3_no, t3_nine, t3_week = W(3, "High-school"), W(3, "no"), W(3, "nine"), W(3, "week")
    t4_bach, t4_higher, t4_one, t4_forty = W(4, "bachelor's"), W(4, "higher"), W(4, "one"), W(4, "forty")
    t5_card, t5_every, t5_dollar, t5_this, t5_gap = W(5, "card"), W(5, "every"), W(5, "dollar"), W(5, "This"), W(5, "gap")
    t6_year, t6_about, t6_forty = W(6, "year"), W(6, "about"), W(6, "forty")
    t7_but, t7_median = W(7, "But"), W(7, "median")
    t8_top, t8_high, t8_out, t8_bottom, t8_college = W(8, "top"), W(8, "high-school"), W(8, "more"), \
        W(8, "bottom"), W(8, "college")
    t9_fast, t9_some2, t9_barely = W(9, "fast"), W(9, "Some", 1), W(9, "barely")
    t10_major, t10_school, t10_debt = W(10, "major"), W(10, "school"), W(10, "debt")
    t11_borrow, t11_earn, t11_field, t11_school = W(11, "borrow"), W(11, "earnings"), W(11, "field"), W(11, "school")
    t12_college, t12_lists = W(12, "College"), W(12, "lists")
    t13_so, t13_worth = W(13, "So"), W(13, "worth")

    # ============================================================ the world
    board = Board()
    film.items[film.items.index(film.board)] = board
    film.board = board
    Board.POOLS = [(XL, 2300, 4200, 0.13), (XL + 300, 9500, 5200, 0.12), (XR, 8800, 4200, 0.12),
                   (XR, 13600, 3600, 0.11), (XR, 17300, 3800, 0.12), (XL, 16200, 3800, 0.12)]
    add(Dressing("lamp", 3950, 1500, 900, rot=-8))
    add(Dressing("lamp", -4500, 18300, 800, rot=12))
    add(Dressing("pad", 9700, 9200, 420, rot=6))
    add(Dressing("pencil", -4100, 4600, 520, rot=74))
    add(Dressing("pencil", 8900, 17600, 480, rot=-20))

    # ============================================================ A: the hook (frame 0, lines 1, 2 and 13)
    hook = add(Sheet(XL, 1350, 3500, 2100, rot=-0.6, rule=-540, hole=True))
    q_s = min(580, fit(res, "IS COLLEGE", 3150, "head"))
    tx("IS COLLEGE", 0, -540 + 150 + cap_h(res, "head", q_s), q_s, font="head", rgb=PRINT, style="print", on=hook,
       align="center")
    tx("WORTH IT?", 0, -540 + 150 + cap_h(res, "head", q_s) + q_s * 1.0, q_s, font="head", rgb=VIOLET, style="print",
       on=hook, align="center")
    tx("PAY BY EDUCATION, US", -1600, -840, 160, font="type", rgb=INK2, on=hook)
    t_l12_out = L(3) + 0.55                                       # the line 1-2 notes leave once the camera has gone
    tx(F.WORKERS_TXT, -1600, -640, 160, font="type", rgb=INK, on=hook,
       t_in=t2_median - 0.05, t_out=t_l12_out, write=0.55, max_w=2450)
    seal = tx(F.YEAR_LABEL_TXT, 1300, -660, 230, font="stamp", rgb=VIOLET, style="stamp", on=hook, align="center",
              t_in=t2_twenty, t_out=t_l12_out, border=0.32, rot=-6)
    slip = add(Sheet(XL + 40, 3600, 3300, 2100, rot=1.1, kind="slip", rule=None, lines=False, hole=False, rgb=CREAM2,
                     corner=24))
    gap_s = min(860, fit(res, "+" + F.GAP_TXT, 2700, "stamp"))
    hero = tx("+" + F.GAP_TXT, 0, -140, gap_s, font="stamp", rgb=VIOLET, style="stamp", on=slip, align="center",
              pulse=(t1_seven - 0.03,), rot=-1.5)
    tx("MORE EVERY WEEK", 0, 270, 240, font="stamp", rgb=VIOLET, style="stamp", on=slip, align="center", rot=-1.5)
    tx("BACHELOR'S DEGREE OR HIGHER", -1480, 545, 175, font="type", rgb=INK, on=slip, t_in=t1_college - 0.05,
       t_out=t_l12_out, write=0.5, max_w=2900)
    tx("vs HIGH SCHOOL, NO COLLEGE", -1480, 760, 175, font="type", rgb=INK, on=slip, t_in=t1_high - 0.05,
       t_out=t_l12_out, write=0.5, max_w=2900)
    tx(F.SOURCE_TAG_TXT, 1480, 975, 150, font="type", rgb=INK2, on=slip, align="right", t_in=t2_full,
       t_out=t_l12_out, write=0.4)

    # ============================================================ B: the drawers (lines 3, 4, 5, 8)
    # label cards above the drawers, figures land whole on their words
    lab_hs = add(Sheet(HS_CX, YB + 650, 2000, 1300, t_in=L(3) - 0.15, rule=None, lines=False, hole=False,
                       slide=(0, -500)))
    lab_ba = add(Sheet(BA_CX, YB + 650, 2000, 1300, t_in=L(4) - 0.2, rule=None, lines=False, hole=False,
                       slide=(0, -500)))
    nm_s = 0.0
    for s_ in ("HIGH SCHOOL,", "NO COLLEGE", "BACHELOR'S OR", "HIGHER"):
        nm_s = max(nm_s, tw(res, s_, 1000, "head"))
    nm_s = min(320, 1820 / nm_s * 1000)
    tx("HIGH SCHOOL,", 0, -360, nm_s, font="head", rgb=PRINT, style="print", on=lab_hs, align="center",
       t_in=t3_high - 0.1)
    tx("NO COLLEGE", 0, -360 + nm_s * 1.05, nm_s, font="head", rgb=PRINT, style="print", on=lab_hs, align="center",
       t_in=t3_no - 0.05)
    v_s = 560
    v_hs = tx(F.HS_TXT, 0, 345, v_s, font="head", rgb=PRINT, style="print", on=lab_hs, align="center",
              t_in=L(3) - 0.15, t_land=t3_nine - 0.02, ph="$???", ph_rgb=INK2)
    tx(F.WEEK_YEAR_TXT, 0, 615, 165, font="type", rgb=INK2, on=lab_hs, align="center", t_in=t3_week - 0.05)
    tx("BACHELOR'S OR", 0, -360, nm_s, font="head", rgb=PRINT, style="print", on=lab_ba, align="center",
       t_in=t4_bach - 0.1)
    tx("HIGHER", 0, -360 + nm_s * 1.05, nm_s, font="head", rgb=PRINT, style="print", on=lab_ba, align="center",
       t_in=t4_higher - 0.05)
    v_ba = tx(F.BA_TXT, 0, 345, v_s, font="head", rgb=VIOLET, style="print", on=lab_ba, align="center",
              t_in=L(4) - 0.2, t_land=t4_one - 0.02, ph="$?,???", ph_rgb=INK2)
    tx(F.WEEK_YEAR_TXT, 0, 615, 165, font="type", rgb=INK2, on=lab_ba, align="center", t_in=t4_forty)
    # the drawers themselves (high school first, then bachelor's or higher)
    t_ghost = t8_top - 0.05
    t_ba_flag = t8_bottom - 0.05
    hs = add(Drawer(HS_CX, F.CARDS_HS, L(3) - 0.1, (L(3) + 0.25, t3_nine - 0.02),
                    ghost=(F.HS_Q3, t_ghost, None),
                    marks=[(F.HS_Q3, t_ghost + 0.45, None, RED_P, BA_CX - INNER_W / 2 - WALL - 60,
                            HS_CX + INNER_W / 2 + WALL + 60)]))
    t_hi = t5_gap - 0.25
    ba = add(Drawer(BA_CX, F.CARDS_BA, L(4) - 0.15, (L(4) + 0.2, t4_one - 0.02),
                    hi=(F.CARDS_HS, F.CARDS_BA, t_hi, t7_but), marks=[(F.CARDS_HS, t5_dollar, L(8) - 0.3, VIOLET),
                                                                   (F.BA_Q1, t_ba_flag + 0.1, None, RED_P,
                                                                    LANE[1] - 60, HS_CX + INNER_W / 2 + WALL + 60)]))
    add(Marks([hs, ba]))
    # the close-up note lying on the cards (line 5), gone before the camera pulls out
    note = add(Sheet(BA_CX - 410, card_y(905) + 30, 330, 180, t_in=t5_card - 0.25, kind="slip", rule=None,
                     lines=False, hole=False, rgb=CREAM, slide=(0, -100), corner=8, t_out=t5_gap + 0.1, gain=0.05,
                     rot=-1.5, z=48))
    tx("1 CARD =", 0, -14, 54, font="type", rgb=INK, on=note, align="center", t_in=t5_card - 0.1,
       t_out=t5_gap + 0.1, max_w=290)
    tx("$1 A WEEK", 0, 58, 54, font="type", rgb=INK, on=note, align="center", t_in=t5_card - 0.1,
       t_out=t5_gap + 0.1, max_w=290)
    # the gap: a call slip in the lane with a violet bracket along the college drawer (lines 5-6)
    gy0, gy1 = card_y(F.CARDS_HS), card_y(F.CARDS_BA)
    gslip = add(Sheet((LANE[0] + LANE[1]) / 2 - 30, (gy0 + gy1) / 2, 1620, 1700, t_in=t5_gap - 0.05, kind="slip",
                      rule=-430, lines=False, hole=False, slide=(-700, 0), t_out=L(8) - 0.6, rot=-1.2))
    tx("THE GAP", 0, -520, 300, font="head", rgb=PRINT, style="print", on=gslip, align="center", t_in=t5_gap - 0.05)
    gs = min(600, fit(res, "+" + F.GAP_TXT, 1460, "stamp"))
    tx("+" + F.GAP_TXT, 0, 230, gs, font="stamp", rgb=VIOLET, style="stamp", on=gslip, align="center",
       t_in=t5_gap + 0.05, rot=-2)
    tx(f"{F.CARDS_GAP} MORE CARDS", 0, 640, 220, font="type", rgb=INK2, on=gslip, align="center", t_in=t5_gap + 0.25,
       max_w=1420)
    bx = BA_CX - INNER_W / 2 - WALL - 70
    add(Stroke([(bx + 70, gy0), (bx, gy0 + 60), (bx, gy1 - 60), (bx + 70, gy1)], t5_gap - 0.15, dur=0.45, rgb=VIOLET,
               w=30, t_out=L(8) - 0.6, wob=4))
    # line 8: the quartiles, flags on the same one-card-per-dollar scale
    fl_ba = add(Sheet((LANE[0] + LANE[1]) / 2 - 30, card_y(F.BA_Q1) - 400, 1620, 1000, t_in=t_ba_flag, kind="slip",
                      rule=None, lines=False, hole=False, slide=(-600, 0), rot=0.8))
    tx("COLLEGE BOTTOM 1/4", -700, -170, 270, font="pencil", rgb=RED_P, style="pencil", on=fl_ba, t_in=t_ba_flag + 0.05,
       max_w=1420)
    tx("UNDER " + F.BA_Q1_TXT, -700, 190, 310, font="pencil", rgb=RED_P, style="pencil", on=fl_ba,
       t_in=t_ba_flag + 0.25, max_w=1400)
    tx(F.YEAR_BLS_TXT, 700, 410, 140, font="type", rgb=INK2, on=fl_ba, align="right", t_in=t_ba_flag + 0.3)
    add(Stroke([(LANE[1] - 80, card_y(F.BA_Q1)), (BA_CX - INNER_W / 2 - WALL - 90, card_y(F.BA_Q1))],
               t_ba_flag + 0.1, dur=0.15, rgb=RED_P, w=30, sound=False))
    fl_hs2 = add(Sheet((LANE[0] + LANE[1]) / 2 - 30, card_y(F.HS_Q3) + 470, 1620, 780, t_in=t_ba_flag + 0.45,
                       kind="slip", rule=None, lines=False, hole=False, slide=(-600, 0), rot=-0.6))
    tx("HIGH SCHOOL TOP 1/4", -700, -90, 270, font="pencil", rgb=RED_P, style="pencil", on=fl_hs2,
       t_in=t_ba_flag + 0.5, max_w=1420)
    tx("OVER " + F.HS_Q3_TXT, -700, 250, 300, font="pencil", rgb=RED_P, style="pencil", on=fl_hs2,
       t_in=t_ba_flag + 0.6, max_w=1400)
    fl_hs = add(Sheet(HS_CX + 230, card_y(F.HS_Q3) + 640, 1560, 1000, t_in=t_ghost + 0.3, kind="slip", rule=None,
                      lines=False, hole=False, slide=(0, 500), rot=-0.8))
    tx("TOP 1/4", -660, -170, 270, font="pencil", rgb=RED_P, style="pencil", on=fl_hs, t_in=t_ghost + 0.35)
    tx("OVER " + F.HS_Q3_TXT, -660, 190, 310, font="pencil", rgb=RED_P, style="pencil", on=fl_hs,
       t_in=t_ghost + 0.55, max_w=1320)
    tx(F.YEAR_BLS_TXT, 660, 410, 140, font="type", rgb=INK2, on=fl_hs, align="right", t_in=t_ghost + 0.6)

    # ============================================================ C: the date-due slip (line 6)
    cy0 = 6300.0
    due = add(Sheet(XR, cy0 + 2700, 3300, 5400, t_in=L(6) + 0.0, kind="slip", rule=-2700 + 520, rule2=True,
                    lines=False, hole=False, rgb=CREAM2, slide=(900, 0), corner=20, away=(L(7) - 0.25, t_wide - 0.2),
                    grid=(-1500, -2700 + 640, 1500, -2700 + 640 + 13 * 260, 4, 13)))
    tx("DATE DUE", -1500, -2700 + 400, 270, font="head", rgb=RULE, style="print", on=due, t_in=L(6) + 0.0)
    tx("1 STAMP = 1 WEEK", 1500, -2700 + 400, 190, font="type", rgb=INK2, on=due, align="right", t_in=L(6) + 0.2)
    cells = []
    for j in range(4):
        for i in range(13):
            cells.append((-1500 + 375 + 750 * j, -2700 + 640 + 130 + 260 * i))
    assert len(cells) == F.WEEKS
    add(StampGrid(due, F.GAP_TXT, cells, L(6) + 0.38, t6_forty - 0.1, 190))
    ty_tot = -2700 + 640 + 13 * 260 + 520
    tx(f"{F.WEEKS} \u00d7 {F.GAP_TXT} =", -1500, ty_tot - 40, 210, font="type", rgb=INK, on=due, t_in=t6_year)
    tot_s = min(600, fit(res, F.YEAR_TXT, 2000, "stamp"))
    tx(F.YEAR_TXT, -1500, ty_tot + 520, tot_s, font="stamp", rgb=VIOLET, style="stamp", on=due,
       t_in=t6_about - 0.1, t_land=t6_forty - 0.02, ph="$??,???", ph_rgb=(150, 130, 180), rot=-2)
    tx("A YEAR", 1500, ty_tot + 520, 230, font="stamp", rgb=VIOLET, style="stamp", on=due, align="right",
       t_in=t6_forty + 0.15, rot=-2)

    # ============================================================ D: the median card (line 7)
    med = add(Sheet(XR, 14250, 3400, 2500, t_in=L(7) - 0.4, rule=-850, hole=True, slide=(0, 700), rot=0.7,
                    away=(L(9) - 0.3, t_wide - 0.2)))
    tx("MEDIAN", -1530, -900, 330, font="stamp", rgb=VIOLET, style="stamp", on=med, t_in=t7_median - 0.02,
       border=0.25, rot=-3)
    tx("= THE MIDDLE EARNER", -1550, -420, 230, font="type", rgb=INK, on=med, t_in=t7_median - 0.05, write=0.35,
       max_w=3100)
    add(Bars(med, 0, 650, 2700, 900, L(7) - 0.1, t7_median))
    tx("HALF EARN LESS", -1450, 900, 160, font="type", rgb=INK2, on=med, t_in=t7_median + 0.2, write=0.25)
    tx("HALF EARN MORE", 1450, 900, 160, font="type", rgb=INK2, on=med, align="right", t_in=t7_median + 0.3,
       write=0.25)
    mx, mh, _ = Bars(med, 0, 650, 2700, 900, 0, 0).bar(4)
    add(Stroke(None, t7_median + 0.05, dur=0.35, rgb=VIOLET, w=24, on=med,
               path=ellipse_path(mx, 650 - mh / 2 - 20, 230, mh / 2 + 160)))

    # ============================================================ E: loan cards (line 9) and drawer fronts (line 10)
    ey = 17600.0
    loan_a = add(Sheet(XR - 860, ey, 1560, 2150, t_in=L(9) - 0.35, rule=-760, hole=True, slide=(0, 700), rot=-1.2))
    loan_b = add(Sheet(XR + 860, ey, 1560, 2150, t_in=L(9) - 0.2, rule=-760, hole=True, slide=(0, 700), rot=1.0))
    for sh_, nm_ in ((loan_a, "DEGREE A"), (loan_b, "DEGREE B")):
        tx("LOAN CARD", -680, -840, 150, font="head", rgb=RULE, style="print", on=sh_)
        tx(nm_, -680, -520, 230, font="type", rgb=INK, on=sh_, write=0.3)
    s_paid = min(260, fit(res, "PAID BACK", 1300, "stamp"))
    tx("PAID BACK", 0, 120, s_paid, font="stamp", rgb=VIOLET, style="stamp", on=loan_a, align="center",
       t_in=t9_fast - 0.02, rot=-14, border=0.22)
    tx("STILL DUE", 0, 120, s_paid, font="stamp", rgb=RED_INK, style="stamp", on=loan_b, align="center",
       t_in=t9_barely - 0.02, rot=11, border=0.22)
    tx("ILLUSTRATION", XR, ey + 1330, 130, font="type", rgb=(206, 192, 164), align="center", t_in=L(9) - 0.1,
       style="type", write=0.3)
    fy_ = ey + 2550
    fronts = []
    for j, (lab_, tw_) in enumerate((("MAJOR", t10_major), ("SCHOOL", t10_school), ("DEBT", t10_debt))):
        fronts.append(add(Front(XR - 1150 + 1150 * j, fy_, 1060, 1000, lab_, L(10) + 0.05 + 0.08 * j,
                                lit=((tw_ - 0.05, L(11) - 0.2),), size=230)))

    # ============================================================ F: the search card (lines 11, 12)
    fy0 = 16900.0
    srch = add(Sheet(XL, fy0, 3500, 3000, t_in=L(11) - 0.4, rule=-1050, hole=True, slide=(0, 800), rot=-0.8))
    tx("CHECK BEFORE A LOAN", -1600, -1170, 220, font="head", rgb=PRINT, style="print", on=srch, t_in=t11_borrow - 0.1,
       max_w=3200)
    rows = (("SEARCH:", "EARNINGS", t11_earn), ("FIELD:", "YOURS", t11_field), ("SCHOOL:", "YOURS", t11_school),
            ("NOT:", "THE AVERAGE DEGREE", t11_school + 0.25))
    for j, (k_, v_, t_) in enumerate(rows):
        yy = -760 + 330 * j
        tx(k_, -1600, yy, 170, font="type", rgb=INK2, on=srch, t_in=t_ - 0.1, write=0.2)
        tx(v_, -620, yy, 240, font="type", rgb=INK if j < 3 else RED_INK, on=srch, t_in=t_, write=0.35, max_w=2200)
    s_sc = min(270, fit(res, "COLLEGE SCORECARD", 2900, "stamp"))
    tx("COLLEGE SCORECARD", 0, 690, s_sc, font="stamp", rgb=VIOLET, style="stamp", on=srch, align="center",
       t_in=t12_college - 0.02, border=0.25, rot=-3)
    tx("collegescorecard.ed.gov", 0, 1010, 170, font="type", rgb=INK, on=srch, align="center", t_in=t12_college + 0.35,
       write=0.45)
    tx("US DEPT. OF EDUCATION", 0, 1200, 165, font="type", rgb=INK2, on=srch, align="center", t_in=t12_lists - 0.05,
       write=0.3)

    # ============================================================ camera
    bA = (XL - 1850, 200.0, XL + 1850, 4700.0)
    bHSl = (HS_CX - 1080, YB - 120, HS_CX + 1080, YB + 2600)
    bHS = (HS_CX - 1150, YB - 60, HS_CX + 1150, card_y(F.CARDS_HS) + 260)
    bBAl = (BA_CX - 1080, YB - 120, HS_CX + 1080, YB + 3800)
    bHS8 = (HS_CX - 1150, card_y(960), HS_CX + 1150, card_y(F.HS_Q3) + 1100)
    bBA8 = (LANE[0] - 40, card_y(F.BA_Q1) - 900, BA_CX + INNER_W / 2 + WALL + 60, card_y(F.BA_Q1) + 700)
    bB = (LANE[0] - 40, YB - 60, HS_CX + INNER_W / 2 + WALL + 40, card_y(F.CARDS_BA) + 220)
    bCU = (BA_CX - INNER_W / 2 - WALL - 10, card_y(870), BA_CX - 160, card_y(1066))
    bC = (XR - 1750, cy0 - 100, XR + 1750, cy0 + 5500)
    bD = (XR - 1800, 12900.0, XR + 1800, 15600.0)
    bB8 = (LANE[0] - 40, card_y(F.CARDS_HS) - 200, HS_CX + INNER_W / 2 + WALL + 40, card_y(F.HS_Q3) + 1150)
    bE9 = (XR - 1750, ey - 1200, XR + 1750, ey + 1450)
    bE10 = (XR - 1750, ey - 1200, XR + 1750, fy_ + 560)
    bF = (XL - 1850, fy0 - 1600, XL + 1850, fy0 + 1600)
    bWide = (-4900.0, 0.0, 10000.0, 20600.0)
    z0 = frame(0.0, *bA, rot=-0.1, strength=0.16)
    frame(t1_seven + 0.1, *bA, rot=-0.07, k=1.012, strength=0.18, light=(XL, 3300))
    frame(t1_high + 0.1, *bA, rot=-0.05, k=1.02, strength=0.2, light=(XL, 3600))
    frame(t2_twenty + 0.1, *bA, rot=-0.04, k=1.03, strength=0.2, light=(XL, 1500))
    frame(E(2) + 0.1, *bA, rot=-0.035, k=1.033, strength=0.2, light=(XL, 2400))
    frame(L(3) + 0.35, *bHSl, rot=0.1, strength=0.2, light=(HS_CX, YB + 900))
    frame(t3_no + 0.05, *bHSl, rot=0.08, k=0.96, strength=0.2, light=(HS_CX, YB + 1300))
    frame(t3_nine + 0.12, *bHS, rot=0.06, strength=0.2, light=(HS_CX, YB + 2000))
    frame(E(3) + 0.1, *bHS, rot=0.05, k=1.015, strength=0.2, light=(HS_CX, YB + 2000))
    frame(L(4) + 0.35, *bBAl, rot=-0.1, strength=0.2, light=(BA_CX, YB + 900))
    frame(t4_higher + 0.05, *bBAl, rot=-0.08, k=0.96, strength=0.2, light=(BA_CX, YB + 1300))
    frame(t4_one + 0.15, *bB, rot=-0.05, strength=0.16, light=(0, YB + 3600))
    frame(E(4) + 0.05, *bB, rot=-0.04, k=1.015, strength=0.16, light=(0, YB + 3600))
    frame(t5_every + 0.05, *bCU, rot=0.25, strength=0.12, zmax=6.0)
    frame(t5_this - 0.05, *bCU, rot=0.2, k=1.03, strength=0.12, zmax=6.0)
    frame(E(5) - 0.1, *bB, rot=-0.05, strength=0.16, light=(0, (gy0 + gy1) / 2))
    frame(L(6) + 0.0, *bB, rot=-0.04, k=1.012, strength=0.16, light=(0, (gy0 + gy1) / 2))
    frame(L(6) + 0.5, *bC, rot=0.06, strength=0.18, light=(XR, cy0 + 2500))
    frame(t6_forty + 0.15, *bC, rot=0.05, k=1.02, strength=0.18, light=(XR, cy0 + 4600))
    frame(L(7) + 0.3, *bD, rot=-0.06, strength=0.2)
    frame(E(7) + 0.1, *bD, rot=-0.05, k=1.02, strength=0.2)
    frame(L(8) + 0.4, *bHS8, rot=0.08, k=0.9, strength=0.2)
    frame(t8_out + 0.05, *bHS8, rot=0.06, k=0.92, strength=0.2)
    frame(t8_bottom + 0.3, *bBA8, rot=-0.06, strength=0.2)
    frame(E(8) + 0.1, *bBA8, rot=-0.05, k=1.015, strength=0.2)
    frame(L(9) + 0.3, *bE9, rot=-0.06, strength=0.2)
    frame(E(9) + 0.05, *bE9, rot=-0.05, k=1.02, strength=0.2)
    frame(L(10) + 0.35, *bE10, rot=0.05, strength=0.2, light=(XR, fy_ - 300))
    frame(E(10) + 0.1, *bE10, rot=0.04, k=1.02, strength=0.2, light=(XR, fy_ - 300))
    frame(L(11) + 0.35, *bF, rot=-0.06, strength=0.2)
    frame(E(11) + 0.1, *bF, rot=-0.05, k=1.015, strength=0.2)
    frame(t12_lists + 0.1, *bF, rot=-0.04, k=1.03, strength=0.2, light=(XL, fy0 + 700))
    frame(t_wide, *bWide, rot=0.05, strength=0.1, light=(2600, 10000), radius=0.8 * FH / 0.19)
    t_A = hold0 - 0.06
    frame(t_A, *bA, rot=-0.1, strength=0.16)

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

    add(Band(board, 0.655, False))
    add(Band(board, 0.061, True, soft=0.014))
    add(Disclaimer([F.SOURCES_TXT, F.DISCLAIMER_TXT]))

    film.cue("impact", t3_nine + 0.0, 0.1)
    film.cue("impact", t4_one + 0.0, 0.12)
    film.cue("boom", t5_gap + 0.02, 0.1)
    film.cue("impact", t6_forty + 0.0, 0.12)
    film.cue("riser", L(8) - 0.55, 0.05, dur=0.55)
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
    # the small texture sounds (ticks, pencil, slides, clicks) kept under any spoken word (heard words: words.json)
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
        if x["type"] in ("slide", "tick", "pencil", "ticks"):
            g = min(g, 0.1)
        if x["type"] != "whoosh" and any(-0.15 <= x["t"] - s0 <= 0.3 for s0 in starts if s0 > 0.5):
            g = min(g, 0.05)
        if x["type"] in ("slide", "tick", "pencil", "click", "shimmer", "ticks") and \
                any(a_ - 0.05 <= x["t"] <= b_ for a_, b_ in spans):
            g = min(g, 0.035)
        film.sfx.append(dict(x, gain=round(g, 3)))
    film._z0 = z0
    film._hits = dict(t0=0.0, l1=E(1) - 0.1, l2=E(2), l3a=t3_no + 0.1, l3=E(3) + 0.1, l4a=t4_higher + 0.1,
                      l4=E(4) + 0.05, l5cu=t5_this - 0.1, l5=E(5) + 0.2, l6=t6_forty + 0.3, l7=E(7) + 0.1,
                      l8a=t8_out + 0.1, l8b=t8_college + 0.1, l8=E(8) + 0.1, l9=E(9) + 0.05, l10=E(10) + 0.1, l11=E(11) + 0.1, l12=t12_lists + 0.3,
                      wide=t_wide + 0.1, end=dur - 0.2)
    film._timing_report = T.report()
    return film
