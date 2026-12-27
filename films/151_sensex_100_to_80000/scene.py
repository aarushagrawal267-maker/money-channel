"""151: SENSEX EXPLAINED: FROM 100 TO 80,000 IN 45 YEARS.  Vertical Short (1080x1920) on this film's own world,
THE MARIGOLD STALL AT NIGHT (make_board.py textures): the lime-washed blue wall of a flower-market stall under one bare
bulb; a bottle-green painted signboard hanging on a swivel hook (it turns over); a dry bamboo pole with garland
threads; kraft price tags on cotton thread, written in marker; a round coiled-wicker tray of red roses on a nail.

  TRUE SCALE  one marigold = 100 index points. The first thread carries ONE marigold: the base of 100 (1978-79). The
              curtain beside it is 32 strands x 25 marigolds = 800 marigolds = 80,000 (crossed on 3 Jul 2024). Line 3:
              time runs back, the curtain empties. Line 4: it fills to 212 (the Jan 2008 peak, 21,207), then 107 wilt
              and drop (10,528 on 10 Oct 2008, -50%). Line 5: it fills to 800 on 'eighty'. Line 7: three past dips
              below 80,000, one per beat: 10, 47, 44 marigolds wilt and freshen again (monthly averages 79,011 Nov
              2024, 75,318 Mar 2025, 75,604 Jun 2026); nothing about today's level. The tray: one rose = one of the 30 companies; line 9: 27 wilt,
              3 never left (RELIANCE, HUL, ITC); line 10: the 27 are swapped for fresh ones (the basket renews itself).
  THE TYPE    Eczar ExtraBold (signboard paint, hero figures), Sarpanch Black (the sign's small header), Permanent
              Marker (kraft tags), Pragati Narrow Bold (printed lines, sources), Barlow Condensed (fixed lines). Every
              figure comes from facts.py; a figure appears whole on its spoken word, never rolling.
  Layout (x right, y down, world px):
      S   the signboard (hook; back = the math, then the lesson)     1, 6, 11, 12   (0, 30..1730)
      G   the pole, the lone thread, the curtain                     1, 3-7, 11     (-1900..1900, 2000..4650)
      R   the wicker tray of 30 roses + its tags                     2, 8-10        (0, 5000..8700)
Camera: S+G (frame 0) -> R -> lone thread (close) -> first strands -> G -> S+G -> last strands -> R -> R (close) ->
R -> S+G -> the frame-0 key; the last 0.6 s hold it frame by frame (handheld wobble cancelled, as in films 128-150).
Resting frames keep lettering between 7 % and 64 % of the height and 5 % and 88 % of the width; Band redraws the empty
wall below 65.5 % and a dark fade above 6.1 % (captions, fixed lines, icons).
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
BG = (5, 8, 13)                   # the wall far from the bulb
DIM = (2, 3, 6)
CREAM = (246, 236, 210)           # sign paint
YELLOW = (252, 196, 44)           # marigold-yellow paint
ORANGE = (240, 122, 22)
SIGN_G = (22, 78, 56)
PIN = (214, 56, 40)               # the sign's red pinstripe
KRAFT = (196, 156, 104)
INK = (26, 22, 20)                # black marker
RED_M = (196, 34, 30)             # red marker
GREY_P = (88, 72, 52)             # printed grey on kraft
SLIP = (240, 238, 230)            # white paper slips
THREAD = (232, 226, 210)
WARM = (255, 192, 120)
GLOW_RGB = (255, 222, 160)
WALL_T = (178, 196, 214)          # light type on the wall
RING = (250, 236, 200)

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.08, 0.64        # a framed box sits between 8 % and 64 % of the height
LEFT_F, RIGHT_F = 0.06, 0.865    # ... and between 6 % and 86.5 % of the width

# ------------------------------------------------------------------ geography (world px, y down)
SX, SY, SW, SH = 0.0, 880.0, 3400.0, 1700.0          # the signboard: centre, size
POLE_Y = 2000.0
POLE_X0, POLE_X1 = -2140.0, 2140.0
STRAND_P = 104.0                                      # strand to strand
LONE_X = -1840.0                                      # the first thread: one marigold
CUR_X0 = -1390.0                                      # the curtain's first strand
STRAND_X = [CUR_X0 + j * STRAND_P for j in range(F.STRANDS)]
FL_P = 100.0                                          # marigold to marigold down a strand
FL_Y0 = POLE_Y + 112.0                                # the first marigold's centre (just clear of the pole)
FL_D = 118.0                                          # a marigold's diameter
THREAD_END = FL_Y0 + (F.PER_STRAND - 1) * FL_P + 95.0
TX_, TY_, TD = 120.0, 6750.0, 2600.0                  # the wicker tray: centre, diameter
ROSE_D = 292.0
ROSE_P = 312.0


def fl_xy(g):
    """Centre of marigold g of the curtain (fill order: strand by strand, top down)."""
    j, i = divmod(g, F.PER_STRAND)
    return STRAND_X[j], FL_Y0 + i * FL_P


def rose_xy():
    out = []
    rows = F.TRAY_COLS
    for r, n in enumerate(rows):
        y = TY_ + (r - (len(rows) - 1) / 2) * ROSE_P * 0.93
        for k in range(n):
            x = TX_ + (k - (n - 1) / 2) * ROSE_P
            out.append((x + (hsh(len(out), 3) - 0.5) * 26, y + (hsh(len(out), 5) - 0.5) * 26))
    return out


LOOP = None

# ------------------------------------------------------------------ helpers (as in films 120-150)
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


def paint_style(c, res, text, x, y, s, font, rgb, a, align="left", track=0.0):
    """Sign-painter's enamel on the board: a soft dark under-edge, the paint a little worn."""
    if a <= 0.01:
        return
    dtext(c, res, text, x + s * 0.018, y + s * 0.03, s, font, paint((0, 0, 0), 0.45 * a, blur=s * 0.02), track, align)
    _worn(c, res, text, x, y, s, font, rgb, 0.97 * a, align, track, 0.22, max(0.5, s / 800), 211.0, 57.0,
          max(0.4, s * 0.0015))


def marker_style(c, res, text, x, y, s, font, rgb, a, align="left", track=0.0):
    """Felt marker on kraft card: matt, the ink thinner in places."""
    if a <= 0.01:
        return
    _worn(c, res, text, x, y, s, font, rgb, 0.94 * a, align, track, 0.26, max(0.25, s / 1400), 41.0, 87.0,
          max(0.5, s * 0.003))


def print_style(c, res, text, x, y, s, font, rgb, a, align="left", track=0.0):
    """Printed (rubber-stamped) small lines on a tag."""
    if a <= 0.01:
        return
    _worn(c, res, text, x, y, s, font, rgb, 0.95 * a, align, track, 0.25, max(0.3, s / 900), 133.0, 19.0,
          max(0.4, s * 0.002))


def stamp_style(c, res, text, x, y, s, font, rgb, a, align="left", track=0.0):
    """Rubber stamp: the ink uneven and broken where it did not take."""
    if a <= 0.01:
        return
    _worn(c, res, text, x, y, s, font, rgb, 0.88 * a, align, track, 0.75, max(0.35, s / 700), 133.0, 71.0,
          max(0.8, s * 0.008))


def light_style(c, res, text, x, y, s, font, rgb, a, align="left", track=0.0):
    """Clean light type on the wall (sources, notes): a soft shadow under it."""
    if a <= 0.01:
        return
    dtext(c, res, text, x + s * 0.03, y + s * 0.05, s, font, paint((0, 0, 0), 0.75 * a, blur=s * 0.08), track, align)
    dtext(c, res, text, x, y, s, font, paint(rgb, 0.95 * a), track, align)


STYLES = {"paint": paint_style, "marker": marker_style, "print": print_style, "stamp": stamp_style,
          "light": light_style}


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
    """A flat thing on the wall: kind "kraft" (a kraft price tag: rounded card, a brass eyelet near the top, a cotton
    thread from it up to `hang` = (x, y) in world px), "slip" (a white paper slip), "sign" (the bottle-green painted
    signboard: planks, a cream pinstripe and a red inner line, hung on a swivel hook from `hang`). (x, y) = centre.
    Drops into place over 0.35 s from `slide` (an offset) when t_in > 0, with a little swing; exit = (t, dx, dy) takes
    it away. flips = [(t0, dur)] turns it over about its vertical axis. Text and marks placed ON it (Txt, Stroke with
    on=card) share its position, rotation, slide and side."""
    z = 40

    def __init__(self, x, y, w, h, t_in=-5.0, rot=0.0, kind="kraft", slide=(0.0, -500.0), t_out=None, z=None, away=None,
                 dim=None, sound=True, gain=0.12, corner=None, hang=None, exit=None, lit=None, flips=(), swing=1.6,
                 eyelet=None):
        super().__init__(t_in, t_out, z, sound)
        self.flips = flips
        self.x, self.y, self.w, self.h, self.rot, self.kind = x, y, w, h, rot, kind
        self.slide, self.away, self.dim, self.gain, self.hang = slide, away, dim, gain, hang
        self.exit, self.lit, self.swing = exit, lit, swing
        self.corner = corner if corner is not None else {"kraft": 40, "slip": 10, "sign": 34}[kind]
        self.eyelet = eyelet if eyelet is not None else (0.0, -h / 2 + 110)

    def offset(self, t):
        dx = dy = 0.0
        ka = 1.0
        dr = 0.0
        if self.t_in > 0:
            u = ease_out_cubic(ramp(t, self.t_in, 0.35))
            dx, dy, ka = self.slide[0] * (1 - u), self.slide[1] * (1 - u), ramp(t, self.t_in, 0.12)
            if t >= self.t_in:
                tt = t - self.t_in
                dr = self.swing * math.exp(-tt / 0.45) * math.sin(tt * 9.0)
        if self.exit:
            te, ex, ey = self.exit
            u = ease_in_out(ramp(t, te, 0.45))
            dx, dy, ka = dx + ex * u, dy + ey * u, ka * (1 - ramp(t, te + 0.25, 0.2))
        return dx, dy, ka, dr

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
        dx, dy, _, dr = self.offset(t)
        c.translate(self.x + dx, self.y + dy)
        if self.rot or dr:
            if self.hang is not None and dr:                       # swings about its eyelet
                ex, ey = self.eyelet
                c.translate(ex, ey); c.rotate(self.rot + dr); c.translate(-ex, -ey)
            else:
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
        hw, hh = self.w / 2, self.h / 2
        pts = [self.xy(sx * hw, sy * hh) for sx in (-1, 1) for sy in (-1, 1)]
        return (min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts))

    def bounds(self, res):
        x0, y0, x1, y1 = self.box()
        m = 300 + abs(self.slide[0]) + abs(self.slide[1]) + (abs(self.exit[1]) + abs(self.exit[2]) if self.exit else 0)
        if self.hang is not None:
            x0, y0 = min(x0, self.hang[0]), min(y0, self.hang[1])
            x1, y1 = max(x1, self.hang[0]), max(y1, self.hang[1])
        return skia.Rect.MakeLTRB(x0 - m, y0 - m, x1 + m, y1 + m)

    def cues(self):
        out = [("slide", self.t_in, self.gain, {})] if self.t_in > 0 else []
        if self.exit:
            out.append(("slide", self.exit[0], self.gain * 0.7, {}))
        for (t0, d) in self.flips:
            out.append(("whoosh", t0 + d * 0.3, 0.07, {}))
            out.append(("click", t0 + d * 0.95, 0.1, {}))
        return out

    def alpha(self, t):
        return self.fade(t) * self.offset(t)[2]

    def draw_hang(self, c, t, a):
        """The thread (or the sign's hook and chain) from the hang point to the card, in world space."""
        if self.hang is None:
            return
        dx, dy, _, dr = self.offset(t)
        hx, hy = self.hang
        if self.kind == "sign":
            tx_, ty_ = self.x + dx, self.y + dy - self.h / 2
            c.drawLine(hx + 10, hy + 14, tx_ + 10, ty_ + 14, paint((0, 0, 0), 0.45 * a, stroke=22, blur=8))
            for k in range(int((ty_ - hy) / 46)):                          # a short iron chain
                yy = hy + 23 + k * 46
                c.drawRRect(rrect(hx - 13, yy - 21, hx + 13, yy + 21, 12), paint((40, 40, 42), a, stroke=8))
                c.drawRRect(rrect(hx - 13, yy - 21, hx + 13, yy + 21, 12), paint((120, 120, 118), 0.5 * a, stroke=3))
            c.drawCircle(hx, hy, 26, paint((30, 30, 30), a))
            c.drawCircle(hx - 6, hy - 6, 9, paint((160, 160, 150), 0.6 * a))
            return
        r = math.radians(self.rot + dr)
        ex, ey = self.eyelet
        wx = self.x + dx + ex * math.cos(r) - ey * math.sin(r)
        wy = self.y + dy + ex * math.sin(r) + ey * math.cos(r)
        c.drawLine(hx + 8, hy + 12, wx + 8, wy + 12, paint((0, 0, 0), 0.4 * a, stroke=9, blur=6))
        c.drawLine(hx, hy, wx, wy, paint(THREAD, 0.9 * a, stroke=6))

    def draw(self, c, res, t):
        a = self.alpha(t)
        if a <= 0.01 or (self.t_in > 0 and t < self.t_in):
            return
        self.draw_hang(c, t, a)
        hw, hh = self.w / 2, self.h / 2
        c.save()
        self.apply(c, t)
        shp = skia.Path()
        shp.addRRect(rrect(-hw, -hh, hw, hh, self.corner))
        c.save(); c.translate(24, 44)
        c.drawPath(shp, paint((0, 0, 0), 0.62 * a, blur=50))
        c.restore()
        b = shp.computeTightBounds()
        c.saveLayer(b.makeOutset(10, 10), paint((255, 255, 255), a))
        c.clipPath(shp, skia.ClipOp.kIntersect, True)
        if self.kind == "kraft":
            tile_rect(c, tex(res, "kraft", 1024), b, BOARD.KRAFT_W, (self.x * 0.37) % BOARD.KRAFT_W,
                      (self.y * 0.29) % BOARD.KRAFT_W)
            c.drawRect(b, lin(0, -hh, 0, hh, [(255, 240, 210, 30), (0, 0, 0, 0), (60, 30, 0, 46)]))
            c.drawRRect(rrect(-hw, -hh, hw, hh, self.corner), paint((90, 60, 25), 0.35, stroke=30, blur=20))
            ex, ey = self.eyelet
            c.drawCircle(ex, ey, 40, paint((150, 120, 60), 1.0))
            c.drawCircle(ex, ey, 40, paint((220, 190, 110), 0.8, stroke=9))
            c.drawCircle(ex, ey, 20, paint((14, 12, 10), 1.0))
        elif self.kind == "slip":
            c.drawRect(b, lin(-hw, -hh, hw, hh, [mix(SLIP, (255, 255, 255), 0.4), SLIP, shade(SLIP, 0.9)]))
            c.drawPath(shp, paint((150, 150, 150), 0.3, stroke=12, blur=8))
        elif self.kind == "sign":
            tile_rect(c, tex(res, "enamel", 1024), b, BOARD.ENAMEL_W, 0.0, 0.0)
            c.drawRect(b, lin(0, -hh, 0, hh, [(255, 255, 255, 18), (0, 0, 0, 0), (0, 0, 0, 60)]))
            c.drawRRect(rrect(-hw + 70, -hh + 70, hw - 70, hh - 70, 22), paint(CREAM, 0.85, stroke=16))
            c.drawRRect(rrect(-hw + 110, -hh + 110, hw - 110, hh - 110, 16), paint(PIN, 0.8, stroke=7))
            c.drawRRect(rrect(-hw, -hh, hw, hh, self.corner), paint((0, 0, 0), 0.4, stroke=40, blur=24))
            c.drawRRect(rrect(-hw + 4, -hh + 4, hw - 4, hh - 4, self.corner), paint((120, 150, 130), 0.25, stroke=6))
        c.restore()
        if self.lit:
            g = glow_at(t, self.lit)
            if g > 0.01:
                add_glow(c, 0, 0, max(hw, hh) * 1.2, WARM, 0.12 * g)
        c.restore()


class Ring(It):
    """A chalk-white ring drawn round a point on its word (marks a rose)."""
    z = 46

    def __init__(self, x, y, r, t_in, rgb=RING, t_out=None, w=16):
        super().__init__(t_in, t_out, None, True)
        self.x, self.y, self.r, self.rgb, self.w = x, y, r, rgb, w

    def bounds(self, res):
        m = self.r + 200
        return skia.Rect.MakeLTRB(self.x - m, self.y - m, self.x + m, self.y + m)

    def cues(self):
        return [("marker", self.t_in, 0.05, {})]

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or t < self.t_in:
            return
        u = ease_in_out(ramp(t, self.t_in, 0.3))
        path = skia.Path()
        path.addArc(skia.Rect.MakeLTRB(self.x - self.r, self.y - self.r, self.x + self.r, self.y + self.r), -100,
                    350 * u)
        c.drawPath(path, paint((0, 0, 0), 0.5 * a, stroke=self.w * 1.2, blur=6))
        c.drawPath(path, paint(self.rgb, 0.95 * a, stroke=self.w))


class Wall(Item):
    """The stall's wall: old blue limewash, a warm pool from the bulb over the sign and the garlands, a cooler pool over
    the tray, nails. (The spotlight of film.focus dims what the camera is not on.)"""
    z = -100
    POOLS = []

    def __init__(self):
        super().__init__(-5.0, None, None, False)

    def draw(self, c, res, t, empty=False):
        v = res.view
        c.drawRect(v, paint(BG, 1.0))
        tile_rect(c, tex(res, "wall", 1024), v, BOARD.WALL_W, 0.0, 0.0)
        c.drawRect(v, paint((4, 8, 16), 0.58))
        for (x, y, r, a, rgb, sy) in self.POOLS:
            if v.left() - r < x < v.right() + r and v.top() - r * sy < y < v.bottom() + r * sy:
                add_glow(c, x, y, r, rgb, a, sy)
        if empty:
            return


class Bulb(Item):
    """A bare bulb on its flex, top left of the sign: the warm light of the stall (it flickers once, faintly)."""
    z = 60

    def __init__(self, x, y, top):
        super().__init__(-5.0, None, None, False)
        self.x, self.y, self.top = x, y, top

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 1400, self.top - 200, self.x + 1400, self.y + 1400)

    def draw(self, c, res, t):
        x, y = self.x, self.y
        c.drawLine(x + 14, self.top, x + 14, y - 70, paint((0, 0, 0), 0.4, stroke=16, blur=6))
        c.drawLine(x, self.top, x, y - 70, paint((24, 22, 22), 1.0, stroke=14))
        c.drawRect(skia.Rect.MakeLTRB(x - 34, y - 110, x + 34, y - 40), paint((60, 52, 40), 1.0))
        c.drawRect(skia.Rect.MakeLTRB(x - 34, y - 110, x + 34, y - 40), paint((150, 130, 90), 0.5, stroke=4))
        add_glow(c, x, y + 40, 900, WARM, 0.22)
        c.drawOval(skia.Rect.MakeLTRB(x - 62, y - 50, x + 62, y + 110), rad(x - 15, y + 15, 95,
                   [(255, 250, 230), (255, 226, 160), (240, 170, 90, 220)]))
        add_glow(c, x, y + 30, 260, (255, 236, 190), 0.55)


class Pole(Item):
    """The dry bamboo pole across the stall, lashed with coir to two iron brackets."""
    z = 34

    def __init__(self, x0, x1, y, d=118.0):
        super().__init__(-5.0, None, None, False)
        self.x0, self.x1, self.y, self.d = x0, x1, y, d

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.y - 400, self.x1 + 300, self.y + 400)

    def draw(self, c, res, t):
        d = self.d
        for bx in (self.x0 + 150, self.x1 - 150):                         # brackets
            c.drawRect(skia.Rect.MakeLTRB(bx - 26 + 20, self.y - 260 + 30, bx + 26 + 20, self.y + 70 + 30),
                       paint((0, 0, 0), 0.5, blur=14))
            c.drawRect(skia.Rect.MakeLTRB(bx - 26, self.y - 260, bx + 26, self.y + 70), paint((34, 32, 32), 1.0))
            c.drawRect(skia.Rect.MakeLTRB(bx - 26, self.y - 260, bx - 14, self.y + 70), paint((110, 110, 104), 0.5))
            c.drawCircle(bx, self.y - 220, 12, paint((140, 140, 130), 0.8))
        r = skia.Rect.MakeLTRB(self.x0, self.y - d / 2, self.x1, self.y + d / 2)
        c.drawRect(r.makeOffset(16, 34), paint((0, 0, 0), 0.55, blur=22))
        img = tex(res, "bamboo", BOARD.BAMBOO_PX)
        c.save(); c.clipRect(r)
        tile_rect(c, img, r, 1500.0, self.x0 + 640.0, r.top(), th_=d)
        c.restore()
        for bx in (self.x0 + 150, self.x1 - 150):                         # coir lashing
            for k in range(6):
                xx = bx - 60 + k * 24
                c.drawLine(xx, self.y - d / 2 - 6, xx + 20, self.y + d / 2 + 6, paint((120, 86, 46), 0.95, stroke=13))
                c.drawLine(xx, self.y - d / 2 - 6, xx + 20, self.y + d / 2 + 6, paint((190, 150, 90), 0.4, stroke=4))


class Garland(It):
    """The threads hanging from the pole and their marigolds. Thread -1 is the lone thread (x = LONE_X) with ONE
    marigold, always there; threads 0..31 are the curtain, 25 marigolds each, filled strand by strand (g = j * 25 + i).
    Each curtain marigold g is up during its windows (ups[k][g], downs[k][g]): it pops in over `grow` s and shrinks off
    over `sink` s. wilts = [(t_w[g], t_u[g])]: browns over 0.3 s from t_w, fresh again (a new flower pops) at t_u.
    drops[g]: it comes off and falls (wilted) from that time. glows = [(g0, g1, t_on, t_off)]; lone_glow = [times]."""
    z = 30

    def __init__(self, ups, downs, wilts=(), drops=None, regrow=None, glows=(), lone_glow=(), grow=0.22, sink=0.22):
        super().__init__(-5.0, None, None, True)
        self.n = F.STRANDS * F.PER_STRAND
        self.ups = [np.asarray(u, np.float64) for u in ups]
        self.downs = [np.asarray(d, np.float64) for d in downs]
        self.wilts = [(np.asarray(a, np.float64), np.asarray(b, np.float64)) for a, b in wilts]
        self.drops = np.full(self.n, np.inf) if drops is None else np.asarray(drops, np.float64)
        self.regrow = np.full(self.n, np.inf) if regrow is None else np.asarray(regrow, np.float64)
        self.glows, self.lone_glow, self.grow, self.sink = glows, lone_glow, grow, sink
        xy = [fl_xy(g) for g in range(self.n)]
        self.xs = np.array([p[0] for p in xy]) + np.array([(hsh(g, 3) - 0.5) * 10 for g in range(self.n)])
        self.ys = np.array([p[1] for p in xy]) + np.array([(hsh(g, 5) - 0.5) * 8 for g in range(self.n)])
        nf = BOARD.N_ORANGE + BOARD.N_YELLOW
        self.var = []
        for g in range(self.n):
            j = g // F.PER_STRAND
            if j % 2 == 0:
                self.var.append(int(hsh(g, 7) * BOARD.N_ORANGE) % BOARD.N_ORANGE)
            else:
                self.var.append(BOARD.N_ORANGE + int(hsh(g, 7) * BOARD.N_YELLOW) % BOARD.N_YELLOW)
        self.wvar = [nf + int(hsh(g, 9) * BOARD.N_WILT) % BOARD.N_WILT for g in range(self.n)]
        self.sz0 = np.array([0.94 + 0.12 * hsh(g, 11) for g in range(self.n)])
        self.rot0 = np.array([(hsh(g, 13) - 0.5) * 60 for g in range(self.n)])

    def bounds(self, res):
        return skia.Rect.MakeLTRB(LONE_X - 400, POLE_Y - 200, STRAND_X[-1] + 400, THREAD_END + 3000)

    def cues(self):
        out = []
        for u in self.ups:
            fin = u[np.isfinite(u) & (u > 0)]
            if len(fin):
                fin = np.sort(fin)
                for j in range(0, len(fin), max(1, len(fin) // 8)):
                    out.append(("pop", float(fin[j]), 0.03, {}))
        fd = self.drops[np.isfinite(self.drops)]
        if len(fd):
            fd = np.sort(fd)
            for j in range(0, len(fd), max(1, len(fd) // 4)):
                out.append(("drop", float(fd[j]) + 0.25, 0.05, {}))
        return out

    def scales(self, t):
        s = np.zeros(self.n)
        for u, d in zip(self.ups, self.downs):
            g = np.clip((t - u) / self.grow, 0, 1)
            g = 1 - (1 - g) ** 3
            k = np.clip((t - d) / self.sink, 0, 1)
            s = np.maximum(s, g * (1 - k))
        return s

    def wilt(self, t):
        w = np.zeros(self.n)
        for a, b in self.wilts:
            w = np.maximum(w, np.clip((t - a) / 0.3, 0, 1) * (t < b))
        return w

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        v = res.view
        # threads
        for x in [LONE_X] + STRAND_X:
            if x < v.left() - 100 or x > v.right() + 100:
                continue
            c.drawLine(x + 7, POLE_Y + 10, x + 7, THREAD_END + 12, paint((0, 0, 0), 0.35 * a, stroke=7, blur=4))
            c.drawLine(x, POLE_Y, x, THREAD_END, paint(THREAD, 0.85 * a, stroke=5))
            c.drawCircle(x, THREAD_END, 11, paint(THREAD, 0.9 * a))
            for k in (-1, 0, 1):
                c.drawLine(x, THREAD_END, x + k * 16, THREAD_END + 70, paint(THREAD, 0.7 * a, stroke=4))
            c.drawCircle(x, POLE_Y + 4, 16, paint((236, 230, 214), 0.9 * a, stroke=6))     # the knot on the pole
        atlas = tex(res, "mari", BOARD.MARI_PX * BOARD.N_MARI)
        ps = atlas.height()
        half0 = FL_D / 0.72 / 2
        p = skia.Paint(AntiAlias=True)
        # the lone marigold
        lg = max([bump(t, tg, 0.08, 1.1) for tg in self.lone_glow] + [0.0])
        if v.left() - 200 < LONE_X < v.right() + 200:
            x, y = LONE_X, FL_Y0
            if lg > 0.01:
                add_glow(c, x, y, FL_D * 2.6, GLOW_RGB, 0.5 * lg)
            sc = 1.0 + 0.12 * lg
            c.drawImageRect(atlas, skia.Rect.MakeXYWH(0, 0, ps, ps),
                            skia.Rect.MakeLTRB(x - half0 * sc, y - half0 * sc, x + half0 * sc, y + half0 * sc),
                            SAMPLING, p, skia.Canvas.kFast_SrcRectConstraint)
        s = self.scales(t)
        w = self.wilt(t)
        glow = np.zeros(self.n)
        for (g0, g1, t0, t1) in self.glows:
            gk = ramp(t, t0, 0.15) * (1 - ramp(t, t1, 0.5)) if t1 else ramp(t, t0, 0.15)
            if gk > 0:
                glow[g0:g1] = np.maximum(glow[g0:g1], gk)
        dropped = (t >= self.drops) & (t < self.regrow)
        idx = np.nonzero((s > 0.02) & ~dropped)[0]
        for g in idx:
            x, y = self.xs[g], self.ys[g]
            half = half0 * self.sz0[g] * s[g] * (1 - 0.12 * w[g])
            if x + half < v.left() or x - half > v.right() or y + half < v.top() or y - half > v.bottom():
                continue
            dst = skia.Rect.MakeLTRB(x - half, y - half + 6 * w[g], x + half, y + half + 6 * w[g])
            if glow[g] > 0.01:
                add_glow(c, x, y, FL_D * 1.3, GLOW_RGB, 0.32 * glow[g])
            if w[g] < 0.99:
                p.setAlphaf(a * (1 - w[g]) if w[g] > 0.01 else a)
                vi = self.var[g]
                c.drawImageRect(atlas, skia.Rect.MakeXYWH(vi * ps, 0, ps, ps), dst, SAMPLING, p,
                                skia.Canvas.kFast_SrcRectConstraint)
            if w[g] > 0.01:
                p.setAlphaf(a * w[g])
                vi = self.wvar[g]
                c.drawImageRect(atlas, skia.Rect.MakeXYWH(vi * ps, 0, ps, ps), dst, SAMPLING, p,
                                skia.Canvas.kFast_SrcRectConstraint)
        # falling marigolds (wilted): off the thread, down and away in 0.7 s
        fall = np.nonzero(dropped & (t < self.drops + 0.7))[0]
        for g in fall:
            dt = t - self.drops[g]
            x = self.xs[g] + (hsh(g, 17) - 0.5) * 260 * dt
            y = self.ys[g] + 0.5 * 5200 * dt * dt
            half = half0 * self.sz0[g] * 0.88
            k = 1 - ramp(t, self.drops[g] + 0.35, 0.35)
            if k <= 0.01 or y - half > v.bottom() or x + half < v.left() or x - half > v.right():
                continue
            c.save(); c.translate(x, y); c.rotate(self.rot0[g] * dt * 4)
            p.setAlphaf(a * k)
            vi = self.wvar[g]
            c.drawImageRect(atlas, skia.Rect.MakeXYWH(vi * ps, 0, ps, ps), skia.Rect.MakeLTRB(-half, -half, half, half),
                            SAMPLING, p, skia.Canvas.kFast_SrcRectConstraint)
            c.restore()


class Tray(It):
    """The round coiled-wicker tray on its nail, and its 30 roses (one per company). wilts = [(t_w[r], t_s[r])]: rose
    r browns over 0.35 s from t_w; at t_s it is lifted out (shrinks away) and a fresh rose is dropped in."""
    z = 32

    def __init__(self, wilts=(), glow=()):
        super().__init__(-5.0, None, None, True)
        self.pos = rose_xy()
        self.n = len(self.pos)
        assert self.n == F.ROSES
        self.wilts = [(np.asarray(a, np.float64), np.asarray(b, np.float64)) for a, b in wilts]
        self.glow = glow
        self.var = [int(hsh(r, 21) * BOARD.N_ROSE) % BOARD.N_ROSE for r in range(self.n)]
        self.rot = [(hsh(r, 23) - 0.5) * 140 for r in range(self.n)]

    def bounds(self, res):
        return skia.Rect.MakeLTRB(TX_ - TD / 2 - 300, TY_ - TD / 2 - 500, TX_ + TD / 2 + 300, TY_ + TD / 2 + 300)

    def cues(self):
        out = []
        for a, b in self.wilts:
            fb = np.sort(b[np.isfinite(b)])
            for j in range(0, len(fb), max(1, len(fb) // 6)):
                out.append(("pop", float(fb[j]) + 0.1, 0.04, {}))
        return out

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        r_ = TD / 2
        c.drawCircle(TX_ + 40, TY_ + 70, r_, paint((0, 0, 0), 0.6, blur=70))
        img = tex(res, "tray", BOARD.TRAY_PX)
        c.drawImageRect(img, skia.Rect.MakeLTRB(TX_ - r_, TY_ - r_, TX_ + r_, TY_ + r_), SAMPLING, None)
        # the nail and the loop it hangs from
        c.drawLine(TX_, TY_ - r_ + 30, TX_, TY_ - r_ - 120, paint((60, 50, 40), 0.9, stroke=10))
        c.drawCircle(TX_, TY_ - r_ - 130, 18, paint((40, 40, 40), 1.0))
        atlas = tex(res, "rose", BOARD.ROSE_PX * (BOARD.N_ROSE + BOARD.N_ROSE_W))
        ps = atlas.height()
        half0 = ROSE_D / 0.8 / 2
        p = skia.Paint(AntiAlias=True)
        gk = 0.0
        for (t0, t1) in self.glow:
            gk = max(gk, ramp(t, t0, 0.15) * (1 - ramp(t, t1, 0.5)))
        for r in range(self.n):
            x, y = self.pos[r]
            wk, swap = 0.0, None
            n_sw = 0
            for wa, wb in self.wilts:
                if t >= wb[r]:
                    n_sw += 1
                if wa[r] <= t < wb[r] + 0.2:
                    wk = max(wk, np.clip((t - wa[r]) / 0.35, 0, 1))
                    if t >= wb[r]:
                        swap = t - wb[r]
            fresh_v = (self.var[r] + 2 * n_sw) % BOARD.N_ROSE
            wv = BOARD.N_ROSE + r % BOARD.N_ROSE_W
            if gk > 0.01:
                add_glow(c, x, y, ROSE_D * 0.9, GLOW_RGB, 0.25 * gk)
            c.save(); c.translate(x, y); c.rotate(self.rot[r])
            if swap is not None:                                          # lifted out, a fresh one dropped in
                k_out = 1 - ramp(swap, 0.0, 0.16)
                if k_out > 0.01:
                    hs = half0 * (0.92 - 0.4 * (1 - k_out))
                    p.setAlphaf(a * k_out)
                    c.drawImageRect(atlas, skia.Rect.MakeXYWH(wv * ps, 0, ps, ps), skia.Rect.MakeLTRB(-hs, -hs, hs, hs),
                                    SAMPLING, p, skia.Canvas.kFast_SrcRectConstraint)
                if swap >= 0.1:
                    u = ramp(swap, 0.1, 0.22)
                    hs = half0 * (1.18 - 0.18 * ease_out_back(u, 2.0))
                    p.setAlphaf(a * ramp(swap, 0.1, 0.06))
                    c.drawImageRect(atlas, skia.Rect.MakeXYWH(fresh_v * ps, 0, ps, ps),
                                    skia.Rect.MakeLTRB(-hs, -hs, hs, hs), SAMPLING, p,
                                    skia.Canvas.kFast_SrcRectConstraint)
            else:
                hs = half0 * (1 - 0.08 * wk)
                if wk < 0.99:
                    p.setAlphaf(a * (1 - wk))
                    c.drawImageRect(atlas, skia.Rect.MakeXYWH(fresh_v * ps, 0, ps, ps),
                                    skia.Rect.MakeLTRB(-hs, -hs, hs, hs), SAMPLING, p,
                                    skia.Canvas.kFast_SrcRectConstraint)
                if wk > 0.01:
                    p.setAlphaf(a * wk)
                    c.drawImageRect(atlas, skia.Rect.MakeXYWH(wv * ps, 0, ps, ps), skia.Rect.MakeLTRB(-hs, -hs, hs, hs),
                                    SAMPLING, p, skia.Canvas.kFast_SrcRectConstraint)
            c.restore()


class Txt(It):
    """Lettering. With on=card, (x, y) are local to the card's centre (y = baseline) and the text moves with it.
    style print (rises in), stamp (thumped in whole), marker (written on left to right), light (rises in). A figure is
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
        self.lit_rgb = lit_rgb or GLOW_RGB
        self.away, self.dim, self.border, self.ph_rgb = away, dim, border, ph_rgb or rgb
        if write is None:
            write = 0.35 if style == "marker" else 0.0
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
        if self.style == "marker":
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




class Stroke(It):
    """A marker or paint mark along a path, drawn on over dur (on=card: local coordinates)."""
    z = 66

    def __init__(self, pts, t_in, dur=0.3, rgb=RED_M, w=26, t_out=None, sound=True, z=None, alpha=0.92, gain=0.08,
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




class Band(Item):
    """Bottom (top=False): from y down, the wall again, empty and darkened, so the captions and the fixed lines sit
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
    look = dict(board="wall.png", bg=BG, grade=(1.02, 1.0, 0.98), grain=0.018, glow=0.18, vignette=0.55, curve=0.14,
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
    t1_hund, t1_eighty = W(1, "hundred"), W(1, "eighty")
    t2_sensex, t2_thirty, t2_bombay = W(2, "Sensex:"), W(2, "thirty"), W(2, "Bombay")
    t3_base, t3_hund, t3_nine = W(3, "base:"), W(3, "hundred,"), W(3, "nineteen")
    t4_two, t4_eight, t4_lost, t4_half = W(4, "two"), W(4, "eight,"), W(4, "lost"), W(4, "half.")
    t5_july, t5_crossed, t5_eighty, t5_first = W(5, "July"), W(5, "crossed"), W(5, "eighty"), W(5, "first")
    t6_eight, t6_sixteen, t6_before, t6_infl = W(6, "Eight"), W(6, "sixteen"), W(6, "before"), W(6, "inflation.")
    t7_dipped, t7_eighty, t7_once = W(7, "dipped"), W(7, "eighty"), W(7, "once")
    t8_catch, t8_thirty, t8_changing = W(8, "catch:"), W(8, "thirty"), W(8, "changing.")
    t9_orig, t9_only, t9_three, t9_never = W(9, "original"), W(9, "only"), W(9, "three"), W(9, "never")
    t10_fading, t10_swapped, t10_basket, t10_renews = W(10, "Fading"), W(10, "swapped"), W(10, "basket"), W(10, "renews")
    t11_time, t11_beats, t11_past, t11_promise = W(11, "time"), W(11, "beats"), W(11, "past"), W(11, "promise.")
    t12_stock, t12_basket, t12_went = W(12, "stock"), W(12, "basket"), W(12, "went")

    # ============================================================ the world
    board = Wall()
    film.items[film.items.index(film.board)] = board
    film.board = board
    Wall.POOLS = [(-700.0, 1300.0, 4200.0, 0.17, WARM, 1.15), (300.0, 3600.0, 3300.0, 0.08, WARM, 1.0),
                  (TX_, TY_, 2700.0, 0.07, (190, 200, 230), 1.0), (TX_, TY_ + 1900, 2200.0, 0.04, (190, 200, 230), 1.0)]
    add(Bulb(-2160.0, 260.0, -2600.0))
    add(Pole(POLE_X0, POLE_X1, POLE_Y))

    # ------------------------------------------------------------ the curtain: 800 marigolds (1 = 100 points)
    N = F.STRANDS * F.PER_STRAND
    gi = np.arange(N)
    up0 = np.full(N, -10.0)                                       # all 800 at frame 0 (3 Jul 2024)
    t_rw = L(3) - 0.15                                            # line 3: time runs back, last first
    down0 = t_rw + (N - 1 - gi) / (N - 1) * 0.6
    t4a, t4b = t4_two - 0.15, t4_eight + 0.05                    # line 4: 212 up (the Jan 2008 peak)
    up1 = np.where(gi < F.F_PEAK, t4a + (t4b - t4a) * (gi / (F.F_PEAK - 1)) ** 0.9, np.inf)
    t_w4 = t4_lost - 0.05                                         # 107 wilt (last first) and drop
    lost = (gi >= F.F_LOW) & (gi < F.F_PEAK)
    wilt1 = np.where(lost, t_w4 + 0.3 * (F.F_PEAK - 1 - gi) / (F.F_PEAK - 1 - F.F_LOW), np.inf)
    drops = np.where(lost, wilt1 + 0.45, np.inf)
    down1 = np.where(lost, drops, np.inf)
    t5a, t5b = t5_july - 0.1, t5_eighty - 0.18                   # line 5: 105 -> 800, the last on 'eighty'
    up2 = np.where(gi >= F.F_LOW, t5a + (t5b - t5a) * np.clip((gi - F.F_LOW) / (N - 1 - F.F_LOW), 0, 1) ** 0.85,
                   np.inf)
    assert abs(up2[-1] - t5b) < 1e-9 and up1[F.F_PEAK - 1] <= t4b + 1e-9
    # line 7: three past dips below 80,000, one per beat: the last 10, 47, 44 marigolds wilt (790, 753, 756 left) and
    # freshen again before the next; the last group freshens once the camera has gone (nothing about today's level)
    t_dips = [t7_dipped - 0.05, t7_eighty - 0.05, t7_once - 0.12]
    t_ends = [t_dips[1] - 0.12, t_dips[2] - 0.12, L(8) + 0.6]
    dip_wilts = []
    for f_k, a_k, b_k in zip(F.F_DIPS, t_dips, t_ends):
        grp_k = gi >= f_k
        dip_wilts.append((np.where(grp_k, a_k + 0.12 * (gi - f_k) / max(1, N - 1 - f_k), np.inf),
                          np.where(grp_k, b_k, np.inf)))
    assert t_dips[0] < t_ends[0] < t_dips[1] < t_ends[1] < t_dips[2] < E(7) < t_ends[2]
    gar = add(Garland([up0, up1, up2], [down0, down1, np.full(N, np.inf)],
                      wilts=[(wilt1, np.where(lost, up2, np.inf))] + dip_wilts, drops=drops,
                      regrow=np.where(lost, up2, np.inf),
                      glows=[(0, N, t1_eighty - 0.05, t1_eighty + 0.7), (0, N, t5b + 0.02, t5b + 0.8),
                             (0, N, t6_eight - 0.05, t6_eight + 0.9)],
                      lone_glow=[t1_hund - 0.05, t3_hund - 0.05, t6_eight + 0.3]))
    assert np.all(np.isinf(up1[F.F_PEAK:])) and np.all(drops[lost] < up2[lost])

    # ============================================================ S: the signboard (front: hook; back: math, lesson)
    t_flip1 = L(6) - 0.25
    t_flip2 = t12_basket - 0.2
    hs, ws = SH / 2, SW / 2
    sg = add(Card(SX, SY, SW, SH, kind="sign", hang=(SX, SY - hs - 300), flips=((t_flip1, 0.5), (t_flip2, 0.5)),
                  corner=34))
    # front
    tx(F.SENSEX_HEAD_TXT, 0, -560, 150, font="sign", rgb=YELLOW, on=sg, align="center", style="paint", track=0.08,
       max_w=2900)
    s_main = min(470, fit(res, F.BASE_TXT, 900, "paint"), fit(res, F.LEVEL_TXT, 1750, "paint"))
    tx(F.BASE_TXT, -1380, -60, s_main, font="paint", rgb=CREAM, on=sg, style="paint", pulse=(t1_hund - 0.03,))
    tx(F.LEVEL_TXT, 1380, -60, s_main, font="paint", rgb=YELLOW, on=sg, align="right", style="paint",
       pulse=(t1_eighty - 0.03,))
    w100 = tw(res, F.BASE_TXT, s_main, "paint")
    w80 = tw(res, F.LEVEL_TXT, s_main, "paint")
    ax0, ax1, ay = -1380 + w100 + 110, 1380 - w80 - 110, -60 - s_main * 0.34
    add(Stroke([(ax0, ay), (ax1, ay)], -5.0, rgb=CREAM, w=34, on=sg, wob=0.0, sound=False, alpha=0.95, arrow=90.0))
    tx(F.BASE_YEAR_TXT, -1380 + w100 / 2, 175, 150, font="label", rgb=CREAM, on=sg, align="center", style="paint",
       track=0.04)
    tx("~" + str(F.YEARS) + " YEARS", (ax0 + ax1) / 2, 175, 150, font="label", rgb=YELLOW, on=sg, align="center",
       style="paint", track=0.04)
    tx(F.LEVEL_TAG_TXT, 1380 - w80 / 2, 175, 150, font="label", rgb=CREAM, on=sg, align="center", style="paint",
       track=0.04)
    tx("HOW?", 0, 650, 500, font="paint", rgb=YELLOW, on=sg, align="center", style="paint")
    # back, line 6: the math (gone as line 11 begins: the camera is on the tray)
    t_m_out = L(11) - 0.2
    tx("THE MATH", 0, -580, 150, font="sign", rgb=YELLOW, on=sg, align="center", style="paint", track=0.08,
       side="back", t_out=t_m_out)
    tx(F.MULT_TXT, 0, -110, 620, font="paint", rgb=YELLOW, on=sg, align="center", style="paint", side="back",
       t_in=t_flip1, t_land=t6_eight - 0.03, ph="???" + F.TIMES, ph_rgb=(120, 150, 130), t_out=t_m_out)
    tx(F.CAGR_TXT, 0, 250, 300, font="paint", rgb=CREAM, on=sg, align="center", style="paint", side="back",
       t_in=t_flip1, t_land=t6_sixteen - 0.03, ph=F.APPROX + "??% A YEAR", ph_rgb=(120, 150, 130), t_out=t_m_out,
       max_w=3000)
    tx(F.MULT_MATH_TXT + "  " + F.MID + "  " + F.CAGR_MATH_TXT, 0, 470, 160, font="label", rgb=CREAM, on=sg,
       align="center", style="paint", side="back", t_in=t6_sixteen + 0.2, t_out=t_m_out, track=0.03, max_w=3000)
    tx(F.PRICE_NOTE_TXT, 0, 650, 160, font="label", rgb=YELLOW, on=sg, align="center", style="paint", side="back",
       t_in=t6_before - 0.05, t_out=t_m_out, track=0.03, max_w=3000)
    # back, line 11: the lesson; line 12: the stamp
    tx("THE LESSON", 0, -580, 150, font="sign", rgb=YELLOW, on=sg, align="center", style="paint", track=0.08,
       side="back", t_in=L(11) - 0.15)
    tx(F.LESSON1_TXT, 0, -90, 560, font="paint", rgb=CREAM, on=sg, align="center", style="paint", side="back",
       t_in=t11_time - 0.05, t_out=t12_stock - 0.5)
    tx(F.LESSON2_TXT, 0, 380, 560, font="paint", rgb=YELLOW, on=sg, align="center", style="paint", side="back",
       t_in=t11_beats - 0.05, t_out=t12_stock - 0.5)
    tx(F.PROMISE_TXT, 0, 640, 190, font="label", rgb=CREAM, on=sg, align="center", style="paint", side="back",
       t_in=t11_past - 0.05, track=0.06, t_out=t12_stock - 0.5)
    tx(F.NOTIP_TXT, 0, 260, 400, font="label", rgb=(255, 104, 84), on=sg, align="center", style="stamp", side="back",
       t_in=t12_stock - 0.05, border=0.2, rot=-6, track=0.05, max_w=2700)

    # ============================================================ G: tags on the garlands
    # line 3: the base, under the lone marigold
    add(Ring(LONE_X, FL_Y0 + 4, FL_D * 0.95, t3_hund - 0.05, t_out=L(4) + 0.2, w=12))
    # the lone marigold ringed in the wide shots: frame 0 (and the loop's end), and on 'Eight hundred times'
    add(Ring(LONE_X, FL_Y0 + 4, 150.0, -5.0, t_out=L(2) + 0.3, w=20))
    add(Ring(LONE_X, FL_Y0 + 4, 150.0, t6_eight - 0.05, t_out=t6_sixteen - 0.35, w=20))
    add(Ring(LONE_X, FL_Y0 + 4, 150.0, hold0 - 0.5, w=20))
    for (a_, b_) in ((-5.0, L(2) + 0.3), (t6_eight - 0.05, t6_sixteen - 0.35), (hold0 - 0.5, None)):
        tx(F.BASE_TXT, LONE_X, FL_Y0 + 330, 180, font="label", rgb=CREAM, align="center", style="light", t_in=a_,
           t_out=b_, track=0.04)
    tb = add(Card(LONE_X - 150, FL_Y0 + 900, 1000, 1180, t_in=t3_base - 0.2, kind="kraft",
                  hang=(LONE_X - 150, POLE_Y + 40), rot=-1.2, exit=(L(4) + 0.1, 0, 300)))
    tx(F.BASE_TAG_TXT, 0, -260, 140, font="marker", rgb=INK, on=tb, align="center", style="marker", max_w=880)
    tx(F.BASE_TXT, 0, 160, 380, font="marker", rgb=RED_M, on=tb, align="center", style="marker",
       t_in=t3_base - 0.15, t_land=t3_hund - 0.03, ph="???", ph_rgb=(150, 120, 90))
    tx(F.FLOWER_TXT, 0, 330, 92, font="label", rgb=INK, on=tb, align="center", style="print", t_in=t3_hund + 0.25,
       max_w=880, track=0.02)
    tx("RBI HANDBOOK, TABLE 182", 0, 445, 80, font="label", rgb=GREY_P, on=tb, align="center", style="print",
       max_w=880, track=0.03)
    tx("AUG 29, 2025", 0, 535, 80, font="label", rgb=GREY_P, on=tb, align="center", style="print", max_w=880,
       track=0.03)
    # line 4: the 2008 peak and the fall
    xp = 0.0
    tp = add(Card(xp, 2720, 950, 760, t_in=t4_eight - 0.2, kind="kraft", hang=(xp, POLE_Y + 40), rot=1.0,
                  exit=(L(5) - 0.05, 0, -1400)))
    tx(F.PEAK_TAG_TXT, 0, -110, 120, font="marker", rgb=INK, on=tp, align="center", style="marker", max_w=840)
    tx(F.PEAK_TXT, 0, 200, 270, font="marker", rgb=INK, on=tp, align="center", style="marker", max_w=840)
    tl_ = add(Card(xp, 3700, 950, 1000, t_in=t4_lost + 0.1, kind="kraft", hang=(xp - 300, 3340), rot=-1.5,
                   eyelet=(-300, -390), exit=(L(5) - 0.05, 0, -1400)))
    tx(F.LOW_TAG_TXT, 0, -200, 120, font="marker", rgb=INK, on=tl_, align="center", style="marker", max_w=840)
    tx(F.LOW_TXT, 0, 70, 250, font="marker", rgb=INK, on=tl_, align="center", style="marker", max_w=840)
    tx(F.FALL_TXT, 0, 330, 220, font="marker", rgb=RED_M, on=tl_, align="center", style="marker",
       t_in=t4_half - 0.03, max_w=840)
    tx("BUSINESS STANDARD " + F.MID + " OCT 10, 2008", 0, 452, 82, font="label", rgb=GREY_P, on=tl_, align="center",
       style="print", max_w=860, track=0.03)
    # line 5: the milestone, hung under the curtain's right half
    x80 = STRAND_X[25]
    t80 = add(Card(x80, THREAD_END + 610, 1500, 980, t_in=t5_eighty - 0.25, kind="kraft",
                   hang=(x80, THREAD_END + 60), rot=0.8, t_out=L(6) + 0.25))
    tx(F.LEVEL_TAG_TXT, 0, -190, 130, font="marker", rgb=INK, on=t80, align="center", style="marker", max_w=1350)
    tx(F.LEVEL_TXT, 0, 120, 300, font="marker", rgb=RED_M, on=t80, align="center", style="marker",
       t_in=t5_eighty - 0.2, t_land=t5_eighty - 0.03, ph="??,???", ph_rgb=(150, 120, 90), max_w=1350)
    tx(F.FIRST_TXT + "  " + F.MID + "  " + F.HIGH_TXT, 0, 290, 96, font="label", rgb=INK, on=t80, align="center",
       style="print", t_in=t5_first - 0.05, max_w=1360, track=0.02)
    tx(F.SRC_80K_TXT, 0, 400, 72, font="label", rgb=GREY_P, on=t80, align="center", style="print", max_w=1360,
       track=0.03)
    # line 7: the dips below 80,000 since Jul 2024 (dated monthly averages, past only)
    x7 = STRAND_X[22]
    t7 = add(Card(x7, 3440, 1260, 1560, t_in=t7_dipped - 0.3, kind="kraft", hang=(x7, POLE_Y + 40), rot=-1.0,
                  eyelet=(0, -650), exit=(L(8) + 0.3, 0, -1500)))
    tx(F.DIPS_HEAD_TXT, 0, -470, 130, font="marker", rgb=INK, on=t7, align="center", style="marker", max_w=1120)
    tx(F.DIPS_HEAD2_TXT, 0, -320, 130, font="marker", rgb=INK, on=t7, align="center", style="marker", max_w=1120)
    for k, ((mon, val), t_k) in enumerate(zip(F.DIP_ROWS_TXT, t_dips)):
        yk = -110 + k * 215
        tx(mon, -540, yk, 120, font="label", rgb=INK, on=t7, style="print", t_in=t_k - 0.02, track=0.03)
        tx(val, 540, yk + 12, 200, font="marker", rgb=RED_M, on=t7, align="right", style="marker", t_in=t_k - 0.02)
    tx(F.DIPS_NOTE_TXT, 0, 470, 84, font="label", rgb=INK, on=t7, align="center", style="print",
       t_in=t7_dipped - 0.25, max_w=1120, track=0.02)
    tx(F.DIPS_BACK_TXT, 0, 570, 76, font="label", rgb=GREY_P, on=t7, align="center", style="print",
       t_in=t_dips[1] + 0.1, max_w=1120, track=0.02)
    tx(F.SRC_JUN26_TXT, 0, 670, 72, font="label", rgb=GREY_P, on=t7, align="center", style="print", max_w=1120,
       track=0.02)

    # ============================================================ R: the tray of roses (lines 2, 8-10)
    pos = rose_xy()
    keep = [5, 13, 22]                                            # the three that never left
    others = [r for r in range(F.ROSES) if r not in keep]
    assert len(others) == F.LEFT_ONCE
    tease = 17
    wa1 = np.full(F.ROSES, np.inf); wb1 = np.full(F.ROSES, np.inf)
    wa1[tease], wb1[tease] = t8_thirty - 0.1, t8_changing + 0.15  # line 8: one rose wilts, swapped on 'changing'
    wa2 = np.full(F.ROSES, np.inf); wb2 = np.full(F.ROSES, np.inf)
    order = sorted(others, key=lambda r: (pos[r][0] - TX_) * 0.6 + (pos[r][1] - TY_))
    for k, r in enumerate(order):                                 # line 9: 27 wilt; line 10: swapped, a wave
        wa2[r] = t9_only - 0.15 + 0.4 * k / (len(order) - 1)
        wb2[r] = t10_swapped - 0.1 + 0.75 * k / (len(order) - 1)
    add(Tray(wilts=[(wa1, wb1), (wa2, wb2)], glow=[(t2_thirty - 0.05, t2_thirty + 0.8)]))
    for r in keep:
        add(Ring(pos[r][0], pos[r][1], ROSE_D * 0.62, t9_three - 0.05 + 0.08 * keep.index(r), t_out=L(11) + 0.3))
    # line 2 (and again on line 8): what the tray is
    for (t_a, t_b, land) in ((t2_sensex - 0.15, L(3) + 0.1, t2_thirty), (L(8) - 0.25, L(9) - 0.05, None)):
        tc = add(Card(-1060, 5120, 1500, 1250, t_in=t_a, kind="kraft", hang=(-1060, 4560), rot=-2.0, t_out=t_b))
        tx("THE SENSEX", 0, -290, 150, font="marker", rgb=INK, on=tc, align="center", style="marker", max_w=1350)
        tx(str(F.N_COS), 0, 110, 360, font="marker", rgb=RED_M, on=tc, align="center", style="marker",
           t_in=t_a + 0.05, t_land=(land - 0.03) if land else None, ph="??" if land else None, ph_rgb=(150, 120, 90))
        tx(F.COS_TXT, 0, 330, 140, font="label", rgb=INK, on=tc, align="center", style="print",
           t_in=(t2_thirty + 0.2) if land else t_a + 0.1, max_w=1360, track=0.02)
        tx(F.BSE_TXT, 0, 480, 118, font="label", rgb=GREY_P, on=tc, align="center", style="print",
           t_in=(t2_bombay - 0.05) if land else t_a + 0.1, max_w=1360, track=0.03)
    # line 9: the original 30 (under the tray; it leaves as line 10 begins)
    t9 = add(Card(TX_ - 60, TY_ + TD / 2 + 600, 2500, 1080, t_in=t9_orig - 0.2, kind="kraft",
                  hang=(TX_ - 60, TY_ + TD / 2 + 20), rot=0.6, exit=(L(10) - 0.1, 0, 700)))
    tx(F.ORIG_TXT, 0, -280, 150, font="label", rgb=INK, on=t9, align="center", style="print", max_w=2300, track=0.03)
    tx(F.NEVER_TXT, 0, 50, 280, font="marker", rgb=RED_M, on=t9, align="center", style="marker",
       t_in=t9_orig - 0.15, t_land=t9_three - 0.03, ph="ONLY ? NEVER LEFT", ph_rgb=(150, 120, 90), max_w=2300)
    tx(("  " + F.MID + "  ").join(F.NEVER_LEFT_NAMES), 0, 270, 170, font="marker", rgb=INK, on=t9, align="center",
       style="marker", t_in=t9_never + 0.1, max_w=2300)
    tx(F.SRC_30_TXT, 0, 425, 116, font="label", rgb=GREY_P, on=t9, align="center", style="print", max_w=2300,
       track=0.03)
    # line 10: reviewed twice a year (top left of the tray, where the line-8 tag was)
    t10 = add(Card(-1060, 5330, 1300, 820, t_in=t10_swapped - 0.2, kind="kraft", hang=(-1060, 4850), rot=-1.6,
                   eyelet=(0, -300), t_out=L(11) + 0.1))
    tx(F.REVIEW_TXT.split(" ", 1)[0], 0, -60, 190, font="marker", rgb=INK, on=t10, align="center", style="marker", max_w=1180)
    tx(F.REVIEW_TXT.split(" ", 1)[1], 0, 170, 190, font="marker", rgb=RED_M, on=t10, align="center", style="marker", max_w=1180)
    tx(F.SRC_30_TXT, 0, 320, 106, font="label", rgb=GREY_P, on=t10, align="center", style="print", max_w=1180,
       track=0.03)

    # ============================================================ camera
    bHub = (-1960.0, -60.0, 1960.0, THREAD_END + 130)
    bTray = (-1800.0, 4560.0, 1800.0, TY_ + TD / 2 + 80)
    bLone = (-2540.0, 1940.0, -1160.0, FL_Y0 + 1500)
    b4 = (-1470.0, 1960.0, 560.0, THREAD_END + 80)
    b5 = (-1960.0, 1960.0, 1960.0, THREAD_END + 1150)
    e5 = SY + hs + 50                                                  # frame top just under the sign
    b5t = (-200.0, 3300.0, 1960.0, THREAD_END + 1150)
    bSign = (-1760.0, -20.0, 1760.0, SY + hs + 60)
    b7 = (260.0, 1960.0, 1960.0, THREAD_END + 100)
    b9 = (-1700.0, 5300.0, 1800.0, TY_ + TD / 2 + 1110)
    b10 = (-1720.0, 4980.0, 1500.0, TY_ + TD / 2 + 60)
    z0 = frame(0.0, *bHub, rot=-0.1, strength=0.14)
    frame(t1_hund + 0.1, *bHub, rot=-0.08, k=1.008, strength=0.15, light=(-900, 1700))
    frame(t1_eighty + 0.1, *bHub, rot=-0.06, k=1.016, strength=0.15, light=(300, 2600))
    frame(L(2) + 0.45, *bTray, rot=0.1, strength=0.2, light=(TX_ - 300, TY_ - 400))
    frame(t2_thirty + 0.2, *bTray, rot=0.08, k=1.015, strength=0.2, light=(TX_ - 300, TY_ - 400))
    frame(E(2) + 0.08, *bTray, rot=0.07, k=1.025, strength=0.2, light=(TX_ - 300, TY_ - 400))
    frame(L(3) + 0.35, *bLone, rot=-0.15, strength=0.24, zmax=1.95)
    frame(t3_hund + 0.2, *bLone, rot=-0.12, k=1.012, strength=0.24, zmax=1.95)
    frame(E(3) + 0.08, *bLone, rot=-0.1, k=1.02, strength=0.24, zmax=1.95)
    frame(L(4) + 0.3, *b4, rot=0.1, strength=0.2)
    frame(t4_lost + 0.1, *b4, rot=0.08, k=1.01, strength=0.2)
    frame(E(4) + 0.08, *b4, rot=0.07, k=1.02, strength=0.2)
    frame(L(5) + 0.35, *b5, rot=-0.06, strength=0.14, edge=e5)
    frame(t5_eighty + 0.1, *b5, rot=-0.05, k=1.01, strength=0.14, edge=e5)
    frame(t5_first + 0.15, *b5t, rot=0.06, strength=0.2)
    frame(E(5) + 0.08, *b5t, rot=0.05, k=1.015, strength=0.2)
    frame(L(6) + 0.3, *bHub, rot=-0.08, strength=0.14, light=(0, 1800))
    frame(t6_eight + 0.7, *bHub, rot=-0.06, k=1.01, strength=0.14, light=(0, 1800))
    frame(t6_sixteen - 0.1, *bSign, rot=0.08, strength=0.2)
    frame(E(6) + 0.08, *bSign, rot=0.07, k=1.02, strength=0.2)
    frame(L(7) + 0.3, *b7, rot=-0.1, strength=0.2)
    frame(t7_eighty + 0.1, *b7, rot=-0.08, k=1.01, strength=0.2)
    frame(E(7) + 0.08, *b7, rot=-0.07, k=1.02, strength=0.2)
    frame(L(8) + 0.35, *bTray, rot=0.08, strength=0.2, light=(TX_, TY_ - 200))
    frame(t8_changing + 0.1, *bTray, rot=0.06, k=1.012, strength=0.2, light=(TX_, TY_ - 200))
    frame(L(9) + 0.3, *b9, rot=-0.06, strength=0.2, light=(TX_, TY_ + 400))
    frame(t9_three + 0.15, *b9, rot=-0.05, k=1.01, strength=0.2, light=(TX_, TY_ + 400))
    frame(E(9) + 0.08, *b9, rot=-0.04, k=1.02, strength=0.2, light=(TX_, TY_ + 400))
    frame(L(10) + 0.3, *b10, rot=0.08, strength=0.2)
    frame(t10_basket + 0.1, *b10, rot=0.06, k=1.015, strength=0.2)
    frame(E(10) + 0.08, *b10, rot=0.05, k=1.025, strength=0.2)
    frame(L(11) + 0.45, *bHub, rot=-0.07, strength=0.14, light=(0, 1500))
    frame(t11_past + 0.1, *bHub, rot=-0.05, k=1.012, strength=0.14, light=(0, 1500))
    frame(L(12) + 0.3, *bSign, rot=0.07, strength=0.2)
    frame(t12_stock + 0.35, *bSign, rot=0.06, k=1.015, strength=0.2)
    t_A = hold0 - 0.06
    frame(t_A, *bHub, rot=-0.1, strength=0.14)

    def wob(t):
        hx = 7 * math.sin(t * 0.83 + 1.3) + 4 * math.sin(t * 1.71 + 0.2) + 2.5 * math.sin(t * 3.3)
        hy = 6 * math.sin(t * 0.67 + 2.1) + 3.5 * math.sin(t * 1.93 + 1.1) + 2 * math.sin(t * 2.9 + 0.5)
        hr = 0.12 * math.sin(t * 0.51 + 0.4) + 0.05 * math.sin(t * 1.37)
        return hx, hy, hr
    k0 = [k for k in film.cam_keys if k[0] == 0.0][0]
    w0 = wob(0.0)
    n0 = int(math.ceil((dur - 0.6) * 30))
    hold = [n / 30 for n in range(n0, int(math.floor(dur * 30)) + 1)] + [dur]
    assert t12_stock + 0.75 < t_A < hold[0] - 0.05, ("no room for the loop", t_A, hold[0])
    assert t_flip2 + 0.5 < t_A
    for th_ in hold:
        w1 = wob(th_)
        film.cam_keys.append((th_, k0[1] + (w0[0] - w1[0]) / k0[3], k0[2] + (w0[1] - w1[1]) / k0[3], k0[3],
                              k0[4] + w0[2] - w1[2]))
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

    film.cue("whoosh", t_rw - 0.1, 0.06)
    film.cue("riser", t5a - 0.5, 0.05, dur=0.6)
    film.cue("impact", t5_eighty + 0.0, 0.12)
    film.cue("boom", t6_eight + 0.02, 0.08)
    film.cue("impact", t4_half + 0.0, 0.07)
    film.cue("shimmer", t1_eighty + 0.05, 0.05)
    film.cue("impact", t9_three + 0.0, 0.08)
    film.cue("shimmer", t10_renews - 0.1, 0.05)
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
    # the small texture sounds (ticks, slides, clicks, markers, pops) kept under any spoken word (heard words)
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
        if x["type"] in ("slide", "tick", "pencil", "click", "shimmer", "ticks", "marker", "pop", "drop") and \
                any(a_ - 0.05 <= x["t"] <= b_ for a_, b_ in spans):
            g = min(g, 0.035)
        film.sfx.append(dict(x, gain=round(g, 3)))
    film._z0 = z0
    film._hits = dict(t0=0.0, l1=E(1) - 0.1, l2=E(2), l3=E(3) + 0.1, l4a=t4_eight + 0.3, l4=E(4) + 0.1,
                      l5a=t5_eighty + 0.3, l5=E(5) + 0.1, l6a=t6_eight + 0.5, l6=E(6) + 0.1, l7=E(7) + 0.1,
                      l8=E(8) + 0.1, l9=E(9) + 0.1, l10=E(10) + 0.1, l11=E(11) + 0.1, l12=t12_stock + 0.5,
                      end=dur - 0.2)
    film._timing_report = T.report()
    return film
