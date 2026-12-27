"""152: UNDERWATER ON YOUR CAR LOAN? 29.1% OF TRADE-INS ARE.  Vertical Short (1080x1920) on this film's own world,
THE POOL AFTER CLOSING (make_board.py textures): an indoor public pool at night seen from straight above, lit from
below: aqua water with moving caustics over a white floor mosaic, cream anti-slip deck tiles, a white grate along the
edge, red deck paint, black and red floor-mosaic lettering, foam kickboards and mats floating with their shadows on
the floor, a blue-and-white lane rope, toy cars on the floor, a white enamel rules sign on the deck.

  TRUE SCALE  the floor grid has 40 x 25 = 1,000 tiles, 1 tile = 1 trade-in toward a new car; 291 are red (29.1%,
              Edmunds, Q3 2026). The lane rope has 72 floats, 1 float = 1 month: a 72-month (six-year) loan.
  THE TYPE    Anton rasterised into floor tiles (hero figures: whole tiles, black or red); Titan One (red
              deck paint: the hook question); Gochi Hand (marker on the foam boards); Archivo Black (the sign's
              header); Archivo Narrow Bold (sign rules, printed lines, sources) and SemiBold (fixed lines). Every
              figure comes from facts.py; a figure appears whole on its spoken word (placeholder tiles before),
              never rolling.
  Layout (x right, y down, world px):
      A1  deck: the question; floor: 29.1%, its mat, the 1,000-tile grid      1, 12      (0, 300..5900)
      A2  floor: $7,107, the old red car; its kickboard                       2          (0, 6300..9100)
      A3  floor: the chart (loan owed vs car's value), the underwater gap     3          (0, 9600..12700)
      B3  the old debt drifts over; the new white car floats, then sinks      4-6        (5000, 9600..12900)
      B2  floor: $952 a month, $16,610 interest; their boards                 7-8        (5000, 5200..8800)
      B1  floor: 91.2%; the lane rope's 72 floats (x 2500, the whole pool)    9          (5000, 2600..4900)
      S   deck: the enamel TRADE-IN RULES sign                                10-11      (5000, 350..2050)
Camera: A1 (frame 0) -> A2 -> A3 -> B3 -> B2 -> B1 -> the whole pool -> S -> the frame-0 key; the last 0.6 s hold it
frame by frame (handheld wobble cancelled, as in films 128-151). Every periodic motion (caustics, bobbing, the rope)
has a whole number of cycles over the loop, so the last frame is the first.
Resting frames keep lettering between 7 % and 64 % of the height and 5 % and 88 % of the width; Band redraws the empty
pool below 65.5 % and a dark fade above 6.1 % (captions, fixed lines, icons).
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
BG = (10, 12, 14)                 # the hall beyond the lamps
DIM = (2, 8, 12)
PAINT_R = (218, 40, 34)           # red deck paint
INK = (20, 22, 26)                # black marker / floor tiles
RED_M = (200, 34, 30)             # red marker
GREY_P = (70, 72, 78)             # printed grey on the boards
NAVY = (18, 36, 70)               # sign type
TILE_K = (22, 26, 34)             # black floor tiles
TILE_R = (226, 52, 40)            # red floor tiles
TILE_Q = (92, 100, 110)          # placeholder tiles (grey)
YEL = (250, 200, 40)              # foam colours
BLU = (40, 112, 214)
RED_F = (226, 58, 46)
WHT = (238, 238, 232)
GLOW_RGB = (255, 236, 170)
AQUA_T = (118, 206, 220)          # multiply tint of the water, shallow end
AQUA_D = (54, 132, 168)           # ... deep end
LIGHT_T = (226, 244, 246)         # light type on the floor (chart notes)
ROPE_B = (34, 92, 200)
ROPE_W = (236, 240, 240)
ROPE_LIT = (255, 206, 60)

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.08, 0.64        # a framed box sits between 8 % and 64 % of the height
LEFT_F, RIGHT_F = 0.06, 0.865    # ... and between 6 % and 86.5 % of the width

# ------------------------------------------------------------------ geography (world px, y down)
WX0, WY0, WX1, WY1 = -2240.0, 2304.0, 7240.0, 15400.0     # the water
GRATE = 120.0                                             # the white overflow grate around it
LANE_X = 2500.0                                           # the lane rope
AX, BX = 0.0, 5000.0                                      # the two lanes' centres
ROPE_Y0, ROPE_Y1 = WY0 + 70.0, WY1 - 70.0
GRID_P = 64.0                                             # grid tile = one floor tile
GRID_X0, GRID_Y0 = -20 * GRID_P, 63 * GRID_P              # the 1,000-tile grid: 2560 x 1600
MOS_P = 32.0                                              # lettering tile = a quarter floor tile

LOOP = None                                               # the delivered video's length (set in build_film)


def per(t, n, phase=0.0):
    """sin of n whole cycles over the loop (so the last frame matches the first)."""
    return math.sin(2 * math.pi * n * t / LOOP + phase)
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
            c.drawRect(r, lin(0, y0, 0, H, [(0, 0, 0, 150), (0, 0, 0, 190), (0, 0, 0, 215)], [0.0, 0.3, 1.0]))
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




# ------------------------------------------------------------------ the pool
WATER = skia.Rect.MakeLTRB(WX0, WY0, WX1, WY1)
LAMPS = [(WX0 + 40, y) for y in (3700, 7000, 10300, 13600)] + [(WX1 - 40, y) for y in (3700, 7000, 10300, 13600)]


def water_tint(y):
    k = min(1.0, max(0.0, (y - WY0) / (WY1 - WY0)))
    return mix(AQUA_T, AQUA_D, k ** 0.8)


class Pool(Item):
    """The deck, the grate and the pool floor (z -100). With empty=True it also lays the water over the floor (for
    Band, which redraws the empty pool under the captions)."""
    z = -100

    def __init__(self):
        super().__init__(-5.0, None, None, False)

    def draw(self, c, res, t, empty=False):
        v = res.view
        c.drawRect(v, paint(BG, 1.0))
        dw = BOARD.DECK_W
        tile_rect(c, tex(res, "deck", 1024), v, dw, (WX0 - GRATE) % (dw / 8), (WY0 - GRATE) % (dw / 8))
        c.drawRect(v, paint((6, 8, 10), 0.40))
        # the pool's glow on the deck near the edge
        g = paint((70, 190, 210), 0.30, blur=420)
        g.setBlendMode(skia.BlendMode.kScreen)
        c.drawRect(WATER.makeOutset(60, 60), g)
        # the grate
        ro = WATER.makeOutset(GRATE, GRATE)
        if skia.Rect.Intersects(ro, v):
            pth = skia.Path()
            pth.addRect(ro)
            pth.addRect(WATER)
            pth.setFillType(skia.PathFillType.kEvenOdd)
            c.drawPath(pth, paint((186, 192, 190), 1.0))
            c.save(); c.clipPath(pth, skia.ClipOp.kIntersect, True)
            sl = paint((70, 82, 86), 0.85, stroke=9)
            x0 = max(ro.left(), v.left()); x1 = min(ro.right(), v.right())
            y0 = max(ro.top(), v.top()); y1 = min(ro.bottom(), v.bottom())
            x = math.floor(x0 / 30) * 30
            while x < x1:                                        # slats across the top and bottom runs
                c.drawLine(x, ro.top(), x, WY0, sl); c.drawLine(x, WY1, x, ro.bottom(), sl)
                x += 30
            y = math.floor(y0 / 30) * 30
            while y < y1:                                        # ... and the side runs
                c.drawLine(ro.left(), y, WX0, y, sl); c.drawLine(WX1, y, ro.right(), y, sl)
                y += 30
            c.restore()
            c.drawRect(ro, paint((40, 44, 46), 0.6, stroke=10))
        # the floor
        if skia.Rect.Intersects(WATER, v):
            c.save(); c.clipRect(WATER)
            tile_rect(c, tex(res, "floor", 1024), WATER, BOARD.FLOOR_W, WX0, WY0)
            # the walls' shade along the edges
            for (a, b, x0_, y0_, x1_, y1_) in ((WX0, 0, WX0, 0, WX0 + 260, 0), (WX1, 0, WX1, 0, WX1 - 260, 0)):
                c.drawRect(skia.Rect.MakeLTRB(min(x0_, x1_), WY0, max(x0_, x1_), WY1),
                           lin(x0_, 0, x1_, 0, [(10, 40, 60, 120), (10, 40, 60, 0)]))
            c.drawRect(skia.Rect.MakeLTRB(WX0, WY0, WX1, WY0 + 260), lin(0, WY0, 0, WY0 + 260,
                                                                         [(10, 40, 60, 120), (10, 40, 60, 0)]))
            c.restore()
        if empty:
            WATER_LAYER.layer(c, res, t)


class Water(Item):
    """The water over the floor (z 34): a multiply tint (pale aqua in the shallows, deeper teal at the deep end),
    two layers of caustics drifting in whole cycles over the loop, the wall lamps."""
    z = 34

    def __init__(self):
        super().__init__(-5.0, None, None, False)

    def layer(self, c, res, t):
        v = res.view
        r = skia.Rect.MakeLTRB(max(WX0, v.left()), max(WY0, v.top()), min(WX1, v.right()), min(WY1, v.bottom()))
        if r.isEmpty():
            return
        c.save(); c.clipRect(WATER)
        p = lin(0, WY0, 0, WY1, [AQUA_T, mix(AQUA_T, AQUA_D, 0.55), AQUA_D], [0.0, 0.45, 1.0])
        p.setBlendMode(skia.BlendMode.kMultiply)
        c.drawRect(r, p)
        # caustics: whole tile widths per loop (seamless loop)
        img = tex(res, "caustic", 1024)
        cw = BOARD.CAUSTIC_W
        c.saveLayer(r, None)
        u = t / LOOP
        pa = skia.Paint(); pa.setAlphaf(0.30)
        tile_rect(c, img, r, cw, WX0 + 2 * cw * u, WY0 + 1 * cw * u, pa)
        cw2 = cw * 1.37
        pb = skia.Paint(); pb.setAlphaf(0.22)
        tile_rect(c, img, r, cw2, WX0 - 1 * cw2 * u + 300, WY0 + 2 * cw2 * u + 170, pb)
        mk = lin(0, WY0, 0, WY1, [(0, 0, 0, 255), (0, 0, 0, 200), (0, 0, 0, 120)], [0.0, 0.5, 1.0])
        mk.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(r, mk)
        c.restore()
        for (lx, ly) in LAMPS:
            if v.left() - 900 < lx < v.right() + 900 and v.top() - 900 < ly < v.bottom() + 900:
                add_glow(c, lx, ly, 700, (170, 240, 250), 0.22, 1.3)
                c.drawCircle(lx, ly, 46, paint((235, 252, 255), 0.9))
        c.restore()

    def draw(self, c, res, t):
        self.layer(c, res, t)


WATER_LAYER = Water()


# ------------------------------------------------------------------ floor mosaic lettering
class Mosaic(It):
    """Lettering laid in floor tiles (pitch MOS_P): the text is rasterised to the tile grid, a tile is laid where the
    glyph covers most of it. A figure lands whole: from t_in a placeholder `ph` (grey tiles) waits, and at t_land the
    figure's tiles are pressed in at once. Words (no digits, t_in > 0) are laid left to right. z 20: under the water,
    so the tint and the caustics play over it; emit > 0 adds a lit pass (for z 36 copies)."""
    z = 20
    on = None

    def __init__(self, text, x, y, size, t_in=-5.0, rgb=TILE_K, font="tile", align="center", pitch=MOS_P,
                 t_land=None, ph=None, ph_rgb=TILE_Q, t_out=None, max_w=None, pulse=(), sound=True, gain=0.12,
                 z=None, emit=0.0, away=None, dim=None):
        super().__init__(t_in, t_out, z, sound)
        self.text, self.x, self.y, self.size, self.rgb, self.font = text, x, y, size, rgb, font
        self.align, self.p, self.t_land, self.ph, self.ph_rgb = align, pitch, t_land, ph, ph_rgb
        self.max_w, self.pulse, self.gain, self.emit, self.away, self.dim = max_w, pulse, gain, emit, away, dim
        self._cache = {}

    def sz(self, res):
        if self.max_w:
            w = max(tw(res, s, 1000, self.font) for s in [self.text] + ([self.ph] if self.ph else []))
            return min(self.size, self.max_w / w * 1000)
        return self.size

    def cells(self, res, text):
        """[(x, y)] world top-left corners of the tiles for text, snapped to the tile grid."""
        if text in self._cache:
            return self._cache[text]
        s = self.sz(res)
        p = self.p
        w = tw(res, text, s, self.font)
        x0 = self.x - (w / 2 if self.align == "center" else w if self.align == "right" else 0)
        capt = cap_h(res, self.font, s)
        gx0 = math.floor(x0 / p) * p - p
        gy0 = math.floor((self.y - capt * 1.02) / p) * p - p
        nx = int(math.ceil((w + 2 * p) / p)) + 2
        ny = int(math.ceil((capt * 1.02 + s * 0.08 + 2 * p) / p)) + 2
        ss = 6
        surf = skia.Surface(nx * ss, ny * ss)
        k = ss / p
        with surf as cv:
            cv.clear(skia.Color(0, 0, 0, 0))
            cv.scale(k, k); cv.translate(-gx0, -gy0)
            dtext(cv, res, text, x0, self.y, s, self.font, paint((255, 255, 255), 1.0))
        a = surf.makeImageSnapshot().toarray()[..., 3].astype(np.float32) / 255.0
        cov = a.reshape(ny, ss, nx, ss).mean(axis=(1, 3))
        out = [(gx0 + i * p, gy0 + j * p) for j in range(ny) for i in range(nx) if cov[j, i] > 0.42]
        self._cache[text] = out
        return out

    def wbox(self, res, text=None):
        cs = self.cells(res, text or self.text)
        p = self.p
        return (min(x for x, _ in cs), min(y for _, y in cs), max(x for x, _ in cs) + p, max(y for _, y in cs) + p)

    def box(self, res):
        cs = self.cells(res, self.text)
        if not cs:
            return (self.x, self.y, self.x, self.y)
        return (min(x for x, _ in cs), min(y for _, y in cs), max(x for x, _ in cs) + self.p,
                max(y for _, y in cs) + self.p)

    def bounds(self, res):
        x0, y0, x1, y1 = self.box(res)
        return skia.Rect.MakeLTRB(x0 - 400, y0 - 400, x1 + 400, y1 + 400)

    def cues(self):
        if self.emit or not self.sfx:
            return []
        if self.t_land is not None and self.t_land > 0:
            return [("pop", self.t_land, self.gain + 0.06, {})]
        return [("ticks", self.t_in, self.gain, {})] if self.t_in > 0 else []

    def state(self, t):
        if self.t_land is None:
            return self.text, self.rgb, None
        if t < self.t_land:
            return (self.ph, self.ph_rgb, None) if self.ph else None
        return self.text, self.rgb, self.t_land

    def visible_at(self, t):
        return (self.t_in <= 0 or t >= self.t_in) and self.fade(t) > 0.01 and self.state(t) is not None

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or (self.t_in > 0 and t < self.t_in):
            return
        st = self.state(t)
        if st is None:
            return
        text, rgb, swap = st
        cs = self.cells(res, text)
        p = self.p
        x0, y0, x1, y1 = self.box(res)
        cx_, cy_ = (x0 + x1) / 2, (y0 + y1) / 2
        sc, k, xw = 1.0, 1.0, None
        if swap is not None and t < swap + 0.3:
            if t < swap + 0.08 and self.ph:                                   # the placeholder knocked out
                old = self.cells(res, self.ph)
                self._tiles(c, old, self.ph_rgb, a * (1 - ramp(t, swap, 0.08)), p)
            sc = pop_scale(t, swap, 0.24, 0.08)
            k = ramp(t, swap, 0.06)
        elif self.t_in > 0 and swap is None and t < self.t_in + 0.45 and not any(ch.isdigit() for ch in text):
            xw = x0 + (x1 - x0 + p) * ease_in_out(ramp(t, self.t_in, 0.4))     # laid left to right
        elif self.t_in > 0 and swap is None and t < self.t_in + 0.3:
            sc = pop_scale(t, self.t_in, 0.24, 0.08)
            k = ramp(t, self.t_in, 0.06)
        for tp in self.pulse:
            if tp <= t < tp + 0.4:
                sc *= 1 + 0.05 * math.sin(math.pi * (t - tp) / 0.4)
        c.save()
        if sc != 1.0:
            c.translate(cx_, cy_); c.scale(sc, sc); c.translate(-cx_, -cy_)
        if xw is not None:
            cs = [q for q in cs if q[0] < xw]
        self._tiles(c, cs, rgb, a * k, p)
        c.restore()

    def _tiles(self, c, cs, rgb, a, p):
        if a <= 0.01 or not cs:
            return
        g = p * 0.09
        paths = [skia.Path() for _ in range(3)]
        for (x, y) in cs:
            b = int(hsh(int(x / p) * 7919 + int(y / p) * 104729, 3) * 3) % 3
            paths[b].addRect(skia.Rect.MakeLTRB(x + g, y + g, x + p - g, y + p - g))
        for b, pth in enumerate(paths):
            col_ = shade(rgb, (0.92, 1.0, 1.08)[b])
            if self.emit:
                pe = paint(col_, a * self.emit)
                pe.setBlendMode(skia.BlendMode.kPlus)
                c.drawPath(pth, pe)
            else:
                c.drawPath(pth, paint(col_, a))


class Grid(It):
    """The 1,000-tile panel: COLS x ROWS floor tiles (GRID_P) inside a border of black lettering tiles; the red ones
    (n_red) fill from the bottom row up, left to right. A copy at z 36 with emit lights the red tiles above the water
    (lit glass tiles); waves = times when a brightening runs through the red tiles."""
    z = 20

    def __init__(self, x0, y0, n_red, emit=0.0, waves=(), z=None):
        super().__init__(-5.0, None, z, False)
        self.x0, self.y0, self.n_red, self.emit, self.waves = x0, y0, n_red, emit, waves
        cols, rows = F.COLS, F.ROWS
        self.red = []
        for k in range(n_red):
            r, cc = divmod(k, cols)
            self.red.append((x0 + cc * GRID_P, y0 + (rows - 1 - r) * GRID_P))
        self.w, self.h = cols * GRID_P, rows * GRID_P

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.y0 - 300, self.x0 + self.w + 300, self.y0 + self.h + 300)

    def draw(self, c, res, t):
        p = GRID_P
        g = p * 0.08
        if not self.emit:
            # the border: one ring of black lettering tiles
            q = MOS_P
            bp = skia.Path()
            x0, y0, x1, y1 = self.x0 - q, self.y0 - q, self.x0 + self.w, self.y0 + self.h
            n = int(round((x1 - x0) / q)) + 1
            for i in range(n):
                for yy in (y0, y1):
                    bp.addRect(skia.Rect.MakeXYWH(x0 + i * q + 3, yy + 3, q - 6, q - 6))
            m = int(round((y1 - y0) / q))
            for j in range(1, m):
                for xx in (x0, x1):
                    bp.addRect(skia.Rect.MakeXYWH(xx + 3, y0 + j * q + 3, q - 6, q - 6))
            c.drawPath(bp, paint(TILE_K, 0.95))
            rp = [skia.Path() for _ in range(3)]
            for k, (x, y) in enumerate(self.red):
                rp[int(hsh(k, 7) * 3) % 3].addRect(skia.Rect.MakeLTRB(x + g, y + g, x + p - g, y + p - g))
            for b, pth in enumerate(rp):
                c.drawPath(pth, paint(shade(TILE_R, (0.9, 1.0, 1.07)[b]), 1.0))
            return
        n = len(self.red)
        base = paint(TILE_R, self.emit)
        base.setBlendMode(skia.BlendMode.kPlus)
        pth = skia.Path()
        for (x, y) in self.red:
            pth.addRect(skia.Rect.MakeLTRB(x + g, y + g, x + p - g, y + p - g))
        c.drawPath(pth, base)
        for tw_ in self.waves:
            if tw_ - 0.05 <= t < tw_ + 1.2:
                for k, (x, y) in enumerate(self.red):
                    b = bump(t, tw_ + 0.45 * k / max(1, n - 1), 0.06, 0.45)
                    if b > 0.01:
                        pe = paint((255, 200, 150), 0.55 * b)
                        pe.setBlendMode(skia.BlendMode.kPlus)
                        c.drawRect(skia.Rect.MakeLTRB(x + g, y + g, x + p - g, y + p - g), pe)


# ------------------------------------------------------------------ floating things
class Foam(It):
    """A floating foam board: kind "kick" (a kickboard: round nose up, two hand slots), "mat" (a rounded mat), or
    "sign" (the enamel sign on the deck: no water, screws, a red header band of header_h). (x, y) = centre. Bobs in
    whole cycles over the loop; drops in at t_in (a press and a ring on the water); moves = [(t0, dur, dx, dy)]
    carries it over the water. Text (Txt with on=board) moves with it."""
    z = 45

    def __init__(self, x, y, w, h, t_in=-5.0, kind="kick", rgb=YEL, rot=0.0, t_out=None, moves=(), bob=1.0, seed=0,
                 ring=True, sound=True, gain=0.14, z=None, away=None, dim=None, header_h=0.0, header_rgb=PAINT_R):
        super().__init__(t_in, t_out, z, sound)
        self.x, self.y, self.w, self.h, self.kind, self.rgb, self.rot = x, y, w, h, kind, rgb, rot
        self.moves, self.bob, self.seed, self.ring, self.gain = moves, bob, seed, ring, gain
        self.away, self.dim, self.header_h, self.header_rgb = away, dim, header_h, header_rgb
        self.exit, self.flips = None, ()
        self.slide = (sum(abs(m[2]) for m in moves), sum(abs(m[3]) for m in moves))   # Txt.bounds: how far it travels
        self.n1, self.n2 = 5 + seed % 3, 7 + seed % 4
        self.ph1, self.ph2 = hsh(seed, 1) * 6.28, hsh(seed, 2) * 6.28

    def shape(self):
        hw, hh = self.w / 2, self.h / 2
        pth = skia.Path()
        if self.kind == "kick":
            rn, rb = min(hw, hh) * 0.95, min(hw, hh) * 0.28
            rr = skia.RRect()
            rr.setRectRadii(skia.Rect.MakeLTRB(-hw, -hh, hw, hh),
                            [skia.Point(rn, rn * 0.8), skia.Point(rn, rn * 0.8), skia.Point(rb, rb), skia.Point(rb, rb)])
            pth.addRRect(rr)
        elif self.kind == "sign":
            pth.addRRect(rrect(-hw, -hh, hw, hh, 46))
        else:
            pth.addRRect(rrect(-hw, -hh, hw, hh, min(hw, hh) * 0.32))
        return pth

    def offset(self, t):
        dx = dy = 0.0
        ka, sc = 1.0, 1.0
        for (t0, d, mx, my) in self.moves:
            u = ease_in_out(ramp(t, t0, d))
            dx += mx * u; dy += my * u
        if self.t_in > 0:
            ka = ramp(t, self.t_in, 0.1)
            sc = 1 + 0.10 * (1 - ease_out_back(ramp(t, self.t_in, 0.32), 1.6))
        dr = 0.0
        if self.kind != "sign" and self.bob:
            dy += 9 * self.bob * per(t, self.n1, self.ph1)
            dx += 6 * self.bob * per(t, self.n2, self.ph2)
            dr = 0.45 * self.bob * per(t, self.n2, self.ph1)
        return dx, dy, ka, dr, sc

    def side(self, t):
        return "front", 1.0

    def apply(self, c, t):
        dx, dy, _, dr, sc = self.offset(t)
        c.translate(self.x + dx, self.y + dy)
        if self.rot or dr:
            c.rotate(self.rot + dr)
        if sc != 1.0:
            c.scale(sc, sc)

    def xy(self, lx, ly):
        r = math.radians(self.rot)
        return (self.x + lx * math.cos(r) - ly * math.sin(r), self.y + lx * math.sin(r) + ly * math.cos(r))

    def box(self):
        hw, hh = self.w / 2, self.h / 2
        pts = [self.xy(sx * hw, sy * hh) for sx in (-1, 1) for sy in (-1, 1)]
        return (min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts))

    def bounds(self, res):
        x0, y0, x1, y1 = self.box()
        mx = sum(abs(m[2]) for m in self.moves); my = sum(abs(m[3]) for m in self.moves)
        m = 500 + max(self.w, self.h) * 0.4
        return skia.Rect.MakeLTRB(x0 - m - mx, y0 - m - my, x1 + m + mx, y1 + m + my)

    def cues(self):
        out = [("drop", self.t_in, self.gain, {})] if self.t_in > 0 else []
        for (t0, d, mx, my) in self.moves:
            out.append(("slide", t0 + 0.05, self.gain * 0.8, {}))
        return out

    def alpha(self, t):
        return self.fade(t) * self.offset(t)[2]

    def draw(self, c, res, t):
        a = self.alpha(t)
        if a <= 0.01 or (self.t_in > 0 and t < self.t_in):
            return
        hw, hh = self.w / 2, self.h / 2
        dx, dy, _, dr, sc = self.offset(t)
        shp = self.shape()
        if self.kind != "sign":
            # the ring it pushes out on landing
            if self.ring and self.t_in > 0 and self.t_in <= t < self.t_in + 1.4:
                u = (t - self.t_in) / 1.4
                for k_, lag in ((1.0, 0.0), (0.6, 0.18)):
                    uu = max(0.0, u - lag)
                    if uu <= 0:
                        continue
                    grow = 60 + 520 * ease_out_cubic(uu)
                    c.drawRRect(rrect(self.x + dx - hw - grow, self.y + dy - hh - grow, self.x + dx + hw + grow,
                                      self.y + dy + hh + grow, min(hw, hh) * 0.5 + grow),
                                paint((235, 252, 255), 0.45 * a * k_ * (1 - uu), stroke=22 * (1 - uu) + 4))
            # its shadow on the pool floor, offset by the depth
            c.save(); c.translate(self.x + dx + 70, self.y + dy + 130); c.rotate(self.rot + dr)
            c.drawPath(shp, paint((0, 30, 40), 0.30 * a, blur=40))
            c.restore()
        else:
            c.save(); c.translate(self.x + 26, self.y + 48); c.rotate(self.rot)
            c.drawPath(shp, paint((0, 0, 0), 0.6 * a, blur=40))
            c.restore()
        c.save()
        self.apply(c, t)
        b = shp.computeTightBounds()
        c.saveLayer(b.makeOutset(12, 12), paint((255, 255, 255), a))
        c.clipPath(shp, skia.ClipOp.kIntersect, True)
        if self.kind == "sign":
            tile_rect(c, tex(res, "enamel", 1024), b, BOARD.ENAMEL_W, (self.x * 0.31) % BOARD.ENAMEL_W, 0.0)
            if self.header_h:
                c.drawRect(skia.Rect.MakeLTRB(-hw, -hh, hw, -hh + self.header_h), paint(self.header_rgb, 1.0))
            c.drawRRect(rrect(-hw + 40, -hh + 40, hw - 40, hh - 40, 26), paint(NAVY, 0.9, stroke=10))
            c.drawRect(b, lin(0, -hh, 0, hh, [(255, 255, 255, 30), (0, 0, 0, 0), (0, 0, 0, 40)]))
        else:
            c.drawRect(b, paint(self.rgb, 1.0))
            pm = skia.Paint(); pm.setBlendMode(skia.BlendMode.kMultiply)
            tile_rect(c, tex(res, "foam", 1024), b, BOARD.FOAM_W, (self.x * 0.37) % BOARD.FOAM_W,
                      (self.y * 0.29) % BOARD.FOAM_W, pm)
            pl = paint((255, 255, 255), 0.22)
            pl.setBlendMode(skia.BlendMode.kScreen)
            c.drawRect(b, pl)
            # the moulded rim: lighter inner edge, darker outer
            c.drawPath(shp, paint(shade(self.rgb, 0.62), 0.55, stroke=46, blur=16))
            c.drawPath(shp, paint(mix(self.rgb, (255, 255, 255), 0.45), 0.35, stroke=10))
        c.restore()
        if self.kind == "sign":
            for sx in (-1, 1):
                for sy in (-1, 1):
                    xx, yy = sx * (hw - 80), sy * (hh - 80)
                    c.drawCircle(xx, yy, 24, paint((150, 150, 146), 1.0))
                    c.drawLine(xx - 14, yy - 6, xx + 14, yy + 6, paint((60, 60, 60), 0.9, stroke=5))
        c.restore()


class Rope(It):
    """The lane rope: n floats from (x, y0) to (x, y1) on a cable, blue and white, a slow wave down its length
    (whole cycles per loop). lit = (t0, dur, t_off): the floats light one by one, a month each, and go out at t_off."""
    z = 46

    def __init__(self, x, y0, y1, n, lit=None):
        super().__init__(-5.0, None, None, True)
        self.x, self.y0, self.y1, self.n, self.lit = x, y0, y1, n, lit
        self.pitch = (y1 - y0) / n

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 600, self.y0 - 300, self.x + 600, self.y1 + 300)

    def cues(self):
        if not self.lit:
            return []
        t0, d, _ = self.lit
        return [("ticks", t0, 0.08, {})]

    def fx(self, i, t):
        return self.x + 9 * per(t, 3, i * 0.31)

    def level(self, i, t):
        if not self.lit:
            return 0.0
        t0, d, toff = self.lit
        return ramp(t, t0 + d * i / (self.n - 1), 0.08) * (1 - ramp(t, toff, 0.5))

    def draw(self, c, res, t):
        p = self.pitch
        L_, W_ = p * 0.84, 128.0
        v = res.view
        i0 = max(0, int((v.top() - self.y0) / p) - 1)
        i1 = min(self.n, int((v.bottom() - self.y0) / p) + 2)
        if i1 <= i0:
            return
        # shadow on the floor, the cable, then the floats
        sh = skia.Path()
        for i in range(i0, i1):
            cy_ = self.y0 + (i + 0.5) * p
            sh.addRRect(rrect(self.fx(i, t) - W_ / 2 + 60, cy_ - L_ / 2 + 110, self.fx(i, t) + W_ / 2 + 60,
                              cy_ + L_ / 2 + 110, W_ * 0.4))
        c.drawPath(sh, paint((0, 30, 40), 0.28, blur=22))
        c.drawLine(self.x, self.y0 - 40, self.x, self.y1 + 40, paint((40, 46, 52), 0.9, stroke=12))
        for i in range(i0, i1):
            cy_ = self.y0 + (i + 0.5) * p
            x = self.fx(i, t)
            base = ROPE_B if i % 2 == 0 else ROPE_W
            lv = self.level(i, t)
            col_ = mix(base, ROPE_LIT, lv)
            r = skia.Rect.MakeLTRB(x - W_ / 2, cy_ - L_ / 2, x + W_ / 2, cy_ + L_ / 2)
            c.drawRRect(skia.RRect.MakeRectXY(r, W_ * 0.4, W_ * 0.4), paint(shade(col_, 0.72), 1.0))
            c.drawRRect(skia.RRect.MakeRectXY(r.makeInset(14, 8), W_ * 0.3, W_ * 0.3), paint(col_, 1.0))
            c.drawRect(skia.Rect.MakeLTRB(x - 16, cy_ - L_ / 2 + 10, x + 10, cy_ + L_ / 2 - 10),
                       paint(mix(col_, (255, 255, 255), 0.5), 0.6))
            for k in (-0.22, 0.22):
                c.drawLine(x - W_ / 2 + 8, cy_ + k * L_, x + W_ / 2 - 8, cy_ + k * L_, paint(shade(col_, 0.6), 0.7,
                                                                                         stroke=6))
            if lv > 0.02:
                add_glow(c, x, cy_, 190, (255, 210, 90), 0.35 * lv)
        for yy in (self.y0 - 60, self.y1 + 60):                   # the anchor plates on the grate
            c.drawRRect(rrect(self.x - 70, yy - 40, self.x + 70, yy + 40, 14), paint((196, 200, 204), 1.0))
            c.drawCircle(self.x, yy, 18, paint((60, 64, 70), 1.0))


class ToyCar(It):
    """A toy car seen from above, nose up: body, glass, roof, wheels, lights. mode "floor" (z 22: under the water)
    or "float" (z 48: on the surface, its shadow on the floor). ghost=True: only a dashed white outline."""
    z = 22

    def __init__(self, x, y, w, l, rgb, t_in=-5.0, rot=0.0, t_out=None, mode="floor", ghost=False, sink=None,
                 away=None, sound=False, z=None, bob=0.0, seed=3):
        super().__init__(t_in, t_out, z if z is not None else (48 if mode == "float" or ghost else 22), sound)
        self.x, self.y, self.w, self.l, self.rgb, self.rot = x, y, w, l, rgb, rot
        self.mode, self.ghost, self.sink, self.away, self.bob, self.seed = mode, ghost, sink, away, bob, seed

    def bounds(self, res):
        r = max(self.w, self.l) * 0.75 + 400
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def k(self, t):
        """How much of this copy shows: the float copy goes as the floor copy comes (sink = (t0, dur))."""
        a = self.fade(t) * (ramp(t, self.t_in, 0.3) if self.t_in > 0 else 1.0)
        if self.sink:
            t0, d = self.sink
            u = ramp(t, t0, d)
            a *= (1 - u) if self.mode == "float" else u
        return a

    def body(self):
        w, l = self.w, self.l
        pth = skia.Path()
        pth.addRRect(rrect(-w / 2, -l / 2, w / 2, l / 2, w * 0.3))
        return pth

    def draw(self, c, res, t):
        a = self.k(t)
        if a <= 0.01:
            return
        w, l = self.w, self.l
        dy = 8 * self.bob * per(t, 6, self.seed)
        c.save(); c.translate(self.x, self.y + dy); c.rotate(self.rot)
        if self.ghost:
            pe = paint((235, 250, 252), 0.85 * a, stroke=16)
            pe.setPathEffect(skia.DashPathEffect.Make([60, 40], 0))
            c.drawPath(self.body(), pe)
            for (y0, y1) in ((-0.2, -0.06), (0.2, 0.3)):
                c.drawRRect(rrect(-w * 0.36, y0 * l, w * 0.36, y1 * l, w * 0.1), pe)
            c.restore()
            return
        if self.mode == "float":
            sh = 1.0
            if self.sink:
                sh = 1 - ease_in_out(ramp(t, self.sink[0], self.sink[1]))
            c.save(); c.translate(80 * sh + 20, 150 * sh + 30)
            c.drawPath(self.body(), paint((0, 30, 40), 0.36 * a, blur=36))
            c.restore()
        else:
            c.save(); c.translate(18, 30)
            c.drawPath(self.body(), paint((0, 20, 30), 0.35 * a, blur=24))
            c.restore()
        c.saveLayer(skia.Rect.MakeLTRB(-w, -l, w, l), paint((255, 255, 255), a))
        for sx in (-1, 1):                                    # wheels peeking out
            for sy in (-0.3, 0.3):
                c.drawRRect(rrect(sx * w / 2 - w * 0.09, sy * l - l * 0.09, sx * w / 2 + w * 0.09, sy * l + l * 0.09,
                                  w * 0.05), paint((18, 18, 20), 1.0))
        c.drawPath(self.body(), paint(self.rgb, 1.0))
        c.drawPath(self.body(), lin(-w / 2, 0, w / 2, 0, [(0, 0, 0, 70), (255, 255, 255, 50), (255, 255, 255, 60),
                                                           (0, 0, 0, 80)], [0.0, 0.42, 0.58, 1.0]))
        glass = (30, 44, 56)
        ws = skia.Path()
        ws.moveTo(-w * 0.36, -0.06 * l); ws.lineTo(w * 0.36, -0.06 * l)
        ws.lineTo(w * 0.30, -0.21 * l); ws.lineTo(-w * 0.30, -0.21 * l); ws.close()
        c.drawPath(ws, paint(glass, 1.0))
        c.drawRRect(rrect(-w * 0.38, -0.06 * l, w * 0.38, 0.21 * l, w * 0.12), paint(shade(self.rgb, 1.08), 1.0))
        c.drawRRect(rrect(-w * 0.38, -0.06 * l, w * 0.38, 0.21 * l, w * 0.12), paint(shade(self.rgb, 0.7), 0.6,
                                                                                    stroke=8))
        rw = skia.Path()
        rw.moveTo(-w * 0.34, 0.21 * l); rw.lineTo(w * 0.34, 0.21 * l)
        rw.lineTo(w * 0.28, 0.31 * l); rw.lineTo(-w * 0.28, 0.31 * l); rw.close()
        c.drawPath(rw, paint(glass, 1.0))
        c.drawLine(-w * 0.2, -0.27 * l, -w * 0.12, -0.45 * l, paint(shade(self.rgb, 0.75), 0.5, stroke=6))
        c.drawLine(w * 0.2, -0.27 * l, w * 0.12, -0.45 * l, paint(shade(self.rgb, 0.75), 0.5, stroke=6))
        for sx in (-1, 1):
            c.drawOval(skia.Rect.MakeLTRB(sx * w * 0.33 - w * 0.08, -l / 2 + l * 0.02, sx * w * 0.33 + w * 0.08,
                                          -l / 2 + l * 0.07), paint((255, 244, 200), 1.0))
            c.drawRect(skia.Rect.MakeLTRB(sx * w * 0.33 - w * 0.09, l / 2 - l * 0.05, sx * w * 0.33 + w * 0.09,
                                          l / 2 - l * 0.02), paint((200, 30, 30), 1.0))
            c.drawRRect(rrect(sx * w / 2 - (w * 0.1 if sx > 0 else -w * 0.02) - w * 0.04, -0.1 * l,
                              sx * w / 2 + (w * 0.02 if sx > 0 else -w * 0.1) + w * 0.04, -0.06 * l, 8),
                        paint(shade(self.rgb, 0.8), 1.0))
        c.restore()
        c.restore()


class Ripple(It):
    """Rings spreading on the water from (x, y) at t_in."""
    z = 44

    def __init__(self, x, y, r0, r1, t_in, dur=1.4, n=3):
        super().__init__(t_in, t_in + dur + 0.4, None, False)
        self.x, self.y, self.r0, self.r1, self.dur, self.n = x, y, r0, r1, dur, n

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.r1 - 100, self.y - self.r1 - 100, self.x + self.r1 + 100,
                                  self.y + self.r1 + 100)

    def draw(self, c, res, t):
        for k in range(self.n):
            u = (t - self.t_in - k * 0.22) / self.dur
            if 0 < u < 1:
                r = self.r0 + (self.r1 - self.r0) * ease_out_cubic(u)
                c.drawCircle(self.x, self.y, r, paint((235, 252, 255), 0.5 * (1 - u), stroke=26 * (1 - u) + 4))


class Bubbles(It):
    """Bubbles rising from something under water: small bright rings that wobble and pop."""
    z = 47

    def __init__(self, x, y, r, t_in, span=1.6, n=26, seed=5):
        super().__init__(t_in, t_in + span + 1.2, None, False)
        rng = np.random.default_rng(seed)
        self.b = [(x + rng.uniform(-r, r), y + rng.uniform(-r, r) * 1.6, t_in + rng.uniform(0, span),
                   rng.uniform(14, 38)) for _ in range(n)]
        self.x, self.y, self.r = x, y, r

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.r * 2, self.y - self.r * 2.5, self.x + self.r * 2,
                                  self.y + self.r * 2.5)

    def draw(self, c, res, t):
        for (bx, by, t0, s) in self.b:
            u = (t - t0) / 0.9
            if 0 < u < 1:
                a = math.sin(math.pi * u)
                xx = bx + 10 * math.sin(u * 9 + s)
                c.drawCircle(xx, by, s * (0.6 + 0.6 * u), paint((235, 252, 255), 0.75 * a, stroke=6))
                c.drawCircle(xx - s * 0.25, by - s * 0.25, s * 0.18, paint((255, 255, 255), 0.9 * a))


class TowLine(It):
    """A rope from a point on a floating board (local coordinates) to a world point, drawn on over dur."""
    z = 46

    def __init__(self, board, lpt, wpt, t_in, dur=0.4, t_out=None, end_fn=None):
        super().__init__(t_in, t_out, None, True)
        self.board, self.lpt, self.wpt, self.dur, self.end_fn = board, lpt, wpt, dur, end_fn

    def bounds(self, res):
        x0, y0, x1, y1 = self.board.box()
        return skia.Rect.MakeLTRB(min(x0, self.wpt[0]) - 900, min(y0, self.wpt[1]) - 900, max(x1, self.wpt[0]) + 900,
                                  max(y1, self.wpt[1]) + 900)

    def cues(self):
        return [("slide", self.t_in, 0.08, {})]

    def draw(self, c, res, t):
        a = self.fade(t) * self.board.alpha(t)
        if a <= 0.01 or t < self.t_in:
            return
        dx, dy, _, dr, sc = self.board.offset(t)
        lx, ly = self.lpt
        r = math.radians(self.board.rot + dr)
        ax_ = self.board.x + dx + lx * math.cos(r) - ly * math.sin(r)
        ay_ = self.board.y + dy + lx * math.sin(r) + ly * math.cos(r)
        bx_, by_ = self.end_fn(t) if self.end_fn else self.wpt
        pth = skia.Path()
        pth.moveTo(ax_, ay_)
        mx, my = (ax_ + bx_) / 2, (ay_ + by_) / 2 + 160
        pth.quadTo(mx, my, bx_, by_)
        u = ease_in_out(ramp(t, self.t_in, self.dur))
        pp = partial_path(pth, u)
        c.save(); c.translate(40, 80)
        c.drawPath(pp, paint((0, 30, 40), 0.3 * a, stroke=16, blur=10))
        c.restore()
        c.drawPath(pp, paint((236, 226, 196), a, stroke=16))
        pd = paint((150, 120, 80), 0.6 * a, stroke=16)
        pd.setPathEffect(skia.DashPathEffect.Make([12, 22], 0))
        c.drawPath(pp, pd)


class Chart(It):
    """Two lines laid in black and red floor paint, drawn on: the loan owed (falls slowly) and the car's value (falls
    fast); between them, where the loan is higher, dark paint fills in behind the value line: underwater.
    An ILLUSTRATION (no figures). (x0, y_top) .. (x1, y_base); loan(u), value(u) in 0..1 of the height."""
    z = 21

    def __init__(self, x0, x1, ytop, ybase, loan, value, t_axis, t_loan, t_val, d_loan=0.9, d_val=0.9, n=60,
                 t_out=None, away=None, dim=None, z=None):
        super().__init__(t_axis, t_out, z, True)
        self.x0, self.x1, self.yt, self.yb = x0, x1, ytop, ybase
        self.t_loan, self.t_val, self.d_loan, self.d_val = t_loan, t_val, d_loan, d_val
        self.away, self.dim = away, dim
        self.us = [i / n for i in range(n + 1)]
        self.lp = [self.pt(u, loan(u)) for u in self.us]
        self.vp = [self.pt(u, value(u)) for u in self.us]
        self.loan, self.value = loan, value

    def pt(self, u, v):
        return (self.x0 + (self.x1 - self.x0) * u, self.yb - (self.yb - self.yt) * v)

    def path(self, pts):
        p = skia.Path()
        p.moveTo(*pts[0])
        for q in pts[1:]:
            p.lineTo(*q)
        return p

    def gap_end(self):
        """u where the value line climbs back above the loan."""
        for u in self.us[1:]:
            if self.value(u) >= self.loan(u):
                return u
        return 1.0

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 600, self.yt - 600, self.x1 + 600, self.yb + 600)

    def cues(self):
        return [("pencil", self.t_loan, 0.08, {"dur": self.d_loan}), ("pencil", self.t_val, 0.08, {"dur": self.d_val})]

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or t < self.t_in:
            return
        ua = ease_in_out(ramp(t, self.t_in, 0.4))
        c.drawLine(self.x0 - 60, self.yb, self.x0 - 60 + (self.x1 - self.x0 + 220) * ua, self.yb,
                   paint(TILE_K, 0.9 * a, stroke=30))
        if ua >= 1:
            xe = self.x1 + 160
            for sg in (-1, 1):
                c.drawLine(xe, self.yb, xe - 70, self.yb + sg * 55, paint(TILE_K, 0.9 * a, stroke=30))
        uv = ease_in_out(ramp(t, self.t_val, self.d_val)) if t >= self.t_val else 0.0
        if uv > 0:                                            # the gap fills behind the value line
            ge = self.gap_end()
            um = min(uv, ge)
            n = max(2, int(um * 60))
            top = [self.pt(um * i / n, self.loan(um * i / n)) for i in range(n + 1)]
            bot = [self.pt(um * i / n, self.value(um * i / n)) for i in range(n + 1)]
            gp = skia.Path()
            gp.moveTo(*top[0])
            for q in top[1:]:
                gp.lineTo(*q)
            for q in reversed(bot):
                gp.lineTo(*q)
            gp.close()
            c.drawPath(gp, paint((14, 30, 62), 0.85 * a))
            hp = paint((80, 140, 190), 0.35 * a, stroke=10)
            c.save(); c.clipPath(gp, skia.ClipOp.kIntersect, True)
            for k in range(-40, 80):
                xx = self.x0 + k * 70
                c.drawLine(xx, self.yt, xx + (self.yb - self.yt), self.yb, hp)
            c.restore()
        ul = ease_in_out(ramp(t, self.t_loan, self.d_loan)) if t >= self.t_loan else 0.0
        if ul > 0:
            c.drawPath(partial_path(self.path(self.lp), ul), paint(TILE_K, 0.95 * a, stroke=40))
        if uv > 0:
            c.drawPath(partial_path(self.path(self.vp), uv), paint(TILE_R, 0.95 * a, stroke=40))


class Dot(It):
    """A numbered red disc on the sign (local coordinates), pressed in at t_in."""
    z = 71

    def __init__(self, on, x, y, r, text, t_in):
        super().__init__(t_in, None, None, False)
        self.on, self.x, self.y, self.r, self.text = on, x, y, r, text

    def bounds(self, res):
        x, y = self.on.xy(self.x, self.y)
        return skia.Rect.MakeLTRB(x - 800, y - 800, x + 800, y + 800)

    def draw(self, c, res, t):
        a = self.fade(t) * self.on.alpha(t)
        if a <= 0.01 or t < self.t_in:
            return
        sc = pop_scale(t, self.t_in, 0.22, 0.2)
        k = ramp(t, self.t_in, 0.06)
        c.save()
        self.on.apply(c, t)
        c.translate(self.x, self.y); c.scale(sc, sc)
        c.drawCircle(0, 0, self.r, paint(PAINT_R, a * k))
        s = self.r * 1.25
        dtext(c, res, self.text, 0, cap_h(res, "sign", s) / 2, s, "sign", paint((250, 250, 244), a * k), 0.0, "center")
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
    look = dict(board="night.png", bg=BG, grade=(0.99, 1.0, 1.01), grain=0.016, glow=0.20, vignette=0.5, curve=0.12,
                dim=DIM)
    film = Film(dur, fps=30, look=look)
    kit.use_look("night")
    film.fade_in, film.fade_out = 0.0, 0.0                       # the last frame IS the first frame
    film.room_tone = [[0, dur]]
    add = film.add
    film._frames = []
    film._labels = []
    res = doc.res()

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.18, zmax=1.6, radius=None, edge=None):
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

    def mos(*a, **kw):
        it = add(Mosaic(*a, **kw))
        film._labels.append(it)
        return it

    def board(text_lines, x, y, w, h, t_in, rgb=YEL, kind="kick", rot=0.0, seed=0, ink=INK, **kw):
        """A floating board with lines [(text, local_y, size, font, rgb or None)]."""
        b = add(Foam(x, y, w, h, t_in=t_in, kind=kind, rgb=rgb, rot=rot, seed=seed, **kw))
        for (s, ly, sz, font, col_) in text_lines:
            style = "marker" if font == "marker" else "print"
            tx(s, 0, ly, sz, font=font, rgb=col_ or ink, on=b, align="center", style=style, write=0.0,
               max_w=w * 0.86, track=0.02 if font == "label" else 0.0, t_in=t_in, sound=False)
        return b

    hold0 = math.ceil((dur - 0.6) * 30) / 30                     # the last 0.6 s hold the frame-0 key

    # ------------------------------------------------------------ word times
    t1_twenty, t1_under = W(1, "Twenty-nine"), W(1, "underwater")
    t2_owed, t2_seven, t2_more, t2_worth = W(2, "owed"), W(2, "seven"), W(2, "more"), W(2, "worth")
    t3_loans, t3_slowly, t3_cars, t3_fast = W(3, "loans"), W(3, "slowly"), W(3, "cars"), W(3, "fast")
    t4_trade, t4_gap, t4_rolls, t4_next = W(4, "Trade"), W(4, "gap"), W(4, "rolls"), W(4, "next")
    t5_pay, t5_car, t5_own = W(5, "pay"), W(5, "car"), W(5, "own")
    t6_new, t6_under = W(6, "new"), W(6, "underwater")
    t7_buyers, t7_nine, t7_month = W(7, "buyers"), W(7, "nine"), W(7, "month")
    t8_sixteen, t8_dollars, t8_interest = W(8, "sixteen"), W(8, "dollars"), W(8, "interest")
    t9_nine, t9_took, t9_six, t9_longer = W(9, "nine"), W(9, "took"), W(9, "six-year"), W(9, "longer")
    t10_trade, t10_compare, t10_value = W(10, "trade"), W(10, "compare"), W(10, "value")
    t11_keep, t11_pay = W(11, "keep"), W(11, "pay")
    t12_join = W(12, "join")

    # ============================================================ the world
    pool = Pool()
    film.items[film.items.index(film.board)] = pool
    film.board = pool
    add(WATER_LAYER)
    rope_off = L(10) + 0.25
    add(Rope(LANE_X, ROPE_Y0, ROPE_Y1, F.FLOATS, lit=(t9_six - 0.02, 0.95, rope_off)))

    # ============================================================ A1: the hook (deck + floor), lines 1 and 12
    sq = min(560, fit(res, F.Q_TXT[1], 3560, "paint"), fit(res, F.Q_TXT[0], 3560, "paint"))
    tx(F.Q_TXT[0], AX, 1000, sq, font="paint", rgb=PAINT_R, align="center", style="paint")
    tx(F.Q_TXT[1], AX, 1000 + sq * 1.12, sq, font="paint", rgb=PAINT_R, align="center", style="paint",
       pulse=(t1_under - 0.03,))
    mos(F.SHARE_TXT, AX, 3440, 1000, max_w=3240, rgb=TILE_K, pulse=(t1_twenty + 0.02,))
    board([(F.SHARE_SUB_TXT + "  " + F.MID + "  " + F.WHEN_TXT, 62, 195, "marker", None)], AX, 3720, 3420, 340,
          -5.0, kind="mat", rgb=YEL, seed=1)
    add(Grid(GRID_X0, GRID_Y0, F.RED_TILES))
    add(Grid(GRID_X0, GRID_Y0, F.RED_TILES, emit=0.42, waves=(t1_twenty + 0.05, t1_under + 0.02), z=36))
    board([(F.GRID_TXT, -30, 155, "marker", None), (F.SRC_Q3_TXT, 140, 90, "label", GREY_P)], AX, 5950, 2560, 420,
          -5.0, kind="mat", rgb=WHT, seed=2, rot=-0.6)

    # ============================================================ A2: $7,107 and the old car, line 2
    T2 = 7600.0
    t_a2 = L(2) - 0.15
    mos(F.NEG_TXT, AX, T2 + 950, 1100, max_w=3200, rgb=TILE_K, t_in=t_a2, t_land=t2_seven - 0.03, ph="$?,???")
    add(ToyCar(1020, T2 + 1950, 640, 1300, RED_F, rot=9.0))
    board([(F.NEG_HEAD_TXT, -250, 175, "marker", None), (F.NEG_HEAD2_TXT, -25, 175, "marker", None),
           (F.NEG_SUB_TXT, 195, 115, "label", None), (F.SRC_Q3_TXT, 355, 94, "label", GREY_P)],
          -720, T2 + 1700, 2000, 1080, t2_more - 0.05, rot=-2.5, seed=3)

    # ============================================================ A3: the chart, line 3
    cx0, cx1, cyt, cyb = -1650.0, 1650.0, 11950.0, 14250.0

    def loan(u):
        return 1.0 - u ** 1.25

    def value(u):
        return 0.9 * 0.72 ** (6 * u)

    t3_long = W(3, "Long")
    ch = add(Chart(cx0, cx1, cyt, cyb, loan, value, L(3) - 0.35, t3_long - 0.08, t3_cars - 0.05, d_loan=1.25,
                   d_val=0.75, z=36))
    ug = 0.33                                                      # the underwater label, painted along the gap
    gx, gy = ch.pt(ug, (loan(ug) + value(ug)) / 2)
    xa, ya = ch.pt(ug - 0.08, (loan(ug - 0.08) + value(ug - 0.08)) / 2)
    xb, yb = ch.pt(ug + 0.08, (loan(ug + 0.08) + value(ug + 0.08)) / 2)
    ang = math.degrees(math.atan2(yb - ya, xb - xa))
    tx(F.CHART_GAP_TXT, gx, gy + 45, 125, font="sign", rgb=LIGHT_T, align="center", style="light", rot=ang,
       t_in=t3_fast + 0.1, track=0.04)
    board([(F.CHART_LOAN_TXT, 50, 175, "marker", None)], -1000, cyt - 390, 1300, 400, t3_long - 0.1, kind="kick",
          rgb=WHT, rot=-3.0, seed=4)
    board([(F.CHART_CAR_TXT, 50, 175, "marker", RED_M)], 700, cyb - 400, 1420, 400, t3_cars + 0.05, kind="kick",
          rgb=WHT, rot=2.0, seed=5)
    tx(F.CHART_X_TXT + "  \u2192", cx1 - 40, cyb + 210, 115, font="label", rgb=LIGHT_T, align="right",
       style="light", t_in=L(3) + 0.1, track=0.04)
    tx(F.CHART_NOTE_TXT, cx0 - 60, cyb + 420, 100, font="label", rgb=LIGHT_T, align="left", style="light",
       t_in=L(3) + 0.1, track=0.05)

    # ============================================================ B3: the old debt rolls over; the new car, lines 4-6
    ug2 = 0.55
    ox, oy = ch.pt(ug2, (loan(ug2) + value(ug2)) / 2)              # where the old debt lifts off the gap
    ox += 150.0
    dock_x = 3960.0
    t_mv = t4_rolls - 0.05
    ob = board([(F.ROLL_TXT, -250, 175, "marker", WHT), (F.NEG_TXT, 90, 270, "marker", WHT),
                (F.CASH_TXT, 345, 94, "label", WHT)], ox, oy, 1560, 1060, t4_gap - 0.12, rgb=RED_F, rot=-2.0,
               seed=6, moves=[(t_mv, 0.95, dock_x - ox, 0.0)], z=47)
    ncx, ncy = 5660.0, oy - 60.0
    t_car = t4_next - 0.12
    t_sink = t6_under - 0.08
    add(ToyCar(ncx, ncy, 620, 1240, WHT, rot=-5.0, mode="float", t_in=t_car, sink=(t_sink, 0.7), bob=1.0))
    add(ToyCar(ncx, ncy, 620, 1240, WHT, rot=-5.0, mode="floor", t_in=t_car, sink=(t_sink, 0.7)))
    add(Ripple(ncx, ncy, 500, 1250, t_car, n=2))
    add(Ripple(ncx, ncy, 450, 1300, t_sink + 0.1, n=3))
    add(Bubbles(ncx, ncy, 330, t_sink + 0.05, span=1.4, n=30, seed=8))
    board([(F.NEW_CAR_TXT, 50, 190, "marker", WHT)], ncx, ncy - 1140, 1320, 440, t4_next + 0.02, rgb=BLU, rot=2.5,
          seed=7)
    add(TowLine(ob, (780.0, 120.0), (ncx - 330, ncy + 120), t_mv + 0.95, dur=0.35))
    # line 5: the car you no longer own
    gcx, gcy = dock_x + 60, oy + 1080
    add(ToyCar(gcx, gcy, 520, 1040, WHT, rot=90.0, ghost=True, t_in=t5_car - 0.08))
    add(Bubbles(gcx, gcy, 300, t5_car, span=1.2, n=16, seed=9))
    tx(F.OLD_CAR_TXT, gcx, gcy - 345, 110, font="label", rgb=LIGHT_T, align="center", style="light",
       t_in=t5_car + 0.05, track=0.06)
    board([(F.GHOST_TXT, 50, 165, "marker", None)], gcx, gcy + 530, 1480, 380, t5_pay - 0.05, rot=-1.5, seed=10)
    # line 6: the new loan starts underwater
    board([(F.DAY1_TXT.split(" FROM ")[0], -60, 190, "marker", WHT), ("FROM DAY ONE", 160, 150, "marker", WHT)],
          ncx, ncy + 1360, 1840, 560, t_sink + 0.3, rgb=RED_F, rot=1.5, seed=11)
    b3_top, b3_bot = ncy - 1140 - 230, gcy + 530 + 200

    # ============================================================ B2: the cost, lines 7-8
    T2b = 6800.0
    aw = (L(9) - 0.25, t9_six + 0.4)                               # out of the way of the B1 shot, back for the wide
    board([(F.WHO_TXT, 45, 140, "marker", None)], BX, T2b + 150, 3100, 300, t7_buyers - 0.1, kind="mat", rgb=WHT,
          seed=12, away=aw)
    mos(F.PAYMENT_TXT, BX, T2b + 1345, 1100, max_w=2600, rgb=TILE_K, t_in=L(7) - 0.2, t_land=t7_nine - 0.03,
        ph="$???", away=aw)
    board([(F.PAY_SUB_TXT, 55, 170, "marker", None)], BX, T2b + 1700, 2500, 380, t7_month - 0.05, seed=13, rot=-1.0, away=aw)
    mos(F.INTEREST_TXT, BX, T2b + 2953, 1050, max_w=3200, rgb=TILE_K, t_in=L(8) - 0.2, t_land=t8_sixteen - 0.03,
        ph="$??,???", away=aw)
    board([(F.INT_SUB_TXT, -30, 165, "marker", None), (F.SRC_Q3_TXT, 150, 90, "label", GREY_P)], BX, T2b + 3330,
          3000, 470, t8_dollars - 0.05, seed=14, rot=1.0, away=aw)

    # ============================================================ B1: 91.2%, line 9 (gone before the sign)
    T1b = 3850.0
    t_b1_out = L(10) + 0.2
    mos(F.LONG_TXT, BX, T1b + 950, 1100, max_w=3240, rgb=TILE_K, t_in=L(9) - 0.45, t_land=t9_nine - 0.03,
        ph="??.?%", t_out=t_b1_out)
    board([(F.LONG_SUB_TXT, -10, 185, "marker", None), (F.SRC_Q3Q_TXT, 165, 90, "label", GREY_P)], BX, T1b + 1330,
          2800, 500, t9_took - 0.05, seed=15, rot=-1.2, t_out=t_b1_out)
    board([(F.ROPE_TXT, 45, 140, "marker", None)], BX, T1b + 1800, 3000, 300, t9_six - 0.05, kind="mat", rgb=WHT,
          seed=16, t_out=t_b1_out)

    # ============================================================ S: the rules sign, lines 10-11
    SXc, SYc, SWd, SHt = BX, 1210.0, 3300.0, 1720.0
    sg = add(Foam(SXc, SYc, SWd, SHt, kind="sign", header_h=330.0, header_rgb=PAINT_R))
    hh = SHt / 2
    tx(F.RULES_HEAD_TXT, 0, -hh + 235, 190, font="sign", rgb=(250, 250, 244), on=sg, align="center", style="light",
       track=0.06, max_w=2900)
    rules = [(F.RULE1_TXT, t10_compare - 0.05), (F.RULE2_TXT, t11_keep - 0.05), (F.RULE3_TXT, t11_pay - 0.05)]
    for i, (s, t_r) in enumerate(rules):
        ry = -330 + i * 330
        add(Dot(sg, -1330, ry - 62, 100, str(i + 1), t_r))
        tx(s, -1170, ry, 190, font="label", rgb=NAVY, on=sg, align="left", style="print", t_in=t_r, max_w=2500,
           track=0.02)
    tx(F.SRC_ADVICE_TXT, -1450, hh - 150, 80, font="label", rgb=GREY_P, on=sg, align="left", style="print",
       t_in=t10_compare + 0.3, track=0.04)
    tx(F.NFA_TXT, 820, hh - 220, 112, font="sign", rgb=RED_M, on=sg, align="center", style="stamp",
       t_in=t11_pay + 0.45, border=0.22, rot=-6, track=0.04)

    # ============================================================ camera
    bHub = (-1900.0, 330.0, 1900.0, 6170.0)
    bA2 = (-1700.0, T2 + 20, 1700.0, T2 + 2650)
    bA3 = (-1700.0, cyt - 600, 1700.0, cyb + 470)
    bB3 = (3300.0, b3_top, 6700.0, b3_bot)
    bB2a = (3300.0, T2b, 6700.0, T2b + 1900)
    bB2 = (3300.0, T2b, 6700.0, T2b + 3570)
    bB1 = (3300.0, T1b + 80, 6700.0, T1b + 1960)
    bAll = (WX0 - 160.0, 300.0, WX1 + 160.0, WY1 + 140.0)
    bS = (3300.0, 330.0, 6700.0, 2100.0)
    z0 = frame(0.0, *bHub, rot=-0.1, strength=0.10, light=(0, 3200))
    frame(t1_twenty + 0.5, *bHub, rot=-0.08, k=1.01, strength=0.10, light=(0, 3200))
    frame(E(1) - 0.05, *bHub, rot=-0.06, k=1.02, strength=0.11, light=(0, 3400))
    frame(L(2) + 0.45, *bA2, rot=0.1, strength=0.18)
    frame(t2_more + 0.1, *bA2, rot=0.08, k=1.012, strength=0.18)
    frame(E(2) + 0.1, *bA2, rot=0.07, k=1.022, strength=0.18)
    frame(L(3) + 0.35, *bA3, rot=-0.1, strength=0.18)
    frame(t3_fast + 0.1, *bA3, rot=-0.08, k=1.012, strength=0.18)
    frame(t4_gap + 0.05, *bA3, rot=-0.06, k=1.012, strength=0.18, light=(ox, oy))
    frame(t_mv + 0.95, *bB3, rot=0.08, strength=0.18)
    frame(L(5) + 0.4, *bB3, rot=0.07, k=1.01, strength=0.18)
    frame(E(5) + 0.05, *bB3, rot=0.06, k=1.02, strength=0.18)
    frame(t_sink + 0.25, *bB3, rot=0.05, k=1.03, strength=0.18, light=(ncx - 300, ncy + 300))
    frame(E(6) + 0.1, *bB3, rot=0.04, k=1.04, strength=0.18, light=(ncx - 300, ncy + 300))
    frame(L(7) + 0.4, *bB2a, rot=-0.08, strength=0.18)
    frame(t7_month + 0.1, *bB2a, rot=-0.06, k=1.01, strength=0.18)
    frame(L(8) + 0.45, *bB2, rot=0.06, strength=0.18)
    frame(E(8) - 0.2, *bB2, rot=0.05, k=1.016, strength=0.18)
    frame(t9_nine - 0.04, *bB1, rot=-0.06, strength=0.18)
    frame(t9_six - 0.1, *bB1, rot=-0.05, k=1.008, strength=0.18)
    frame(t9_longer + 0.1, *bAll, rot=0.0, strength=0.16, light=(LANE_X, 8800), radius=10000)
    frame(E(9) + 0.25, *bAll, rot=0.02, k=1.012, strength=0.16, light=(LANE_X, 8800), radius=10000)
    frame(L(10) + 0.45, *bS, rot=0.08, strength=0.2)
    frame(t10_value + 0.1, *bS, rot=0.06, k=1.012, strength=0.2)
    frame(L(11) + 0.2, *bS, rot=0.05, k=1.02, strength=0.2)
    frame(E(11) + 0.15, *bS, rot=0.04, k=1.028, strength=0.2)
    t_A = hold0 - 0.06
    frame(t_A, *bHub, rot=-0.1, strength=0.10, light=(0, 3200))

    def wob(t):
        hx = 7 * math.sin(t * 0.83 + 1.3) + 4 * math.sin(t * 1.71 + 0.2) + 2.5 * math.sin(t * 3.3)
        hy = 6 * math.sin(t * 0.67 + 2.1) + 3.5 * math.sin(t * 1.93 + 1.1) + 2 * math.sin(t * 2.9 + 0.5)
        hr = 0.12 * math.sin(t * 0.51 + 0.4) + 0.05 * math.sin(t * 1.37)
        return hx, hy, hr
    k0 = [k for k in film.cam_keys if k[0] == 0.0][0]
    w0 = wob(0.0)
    n0 = int(math.ceil((dur - 0.6) * 30))
    hold = [n / 30 for n in range(n0, int(math.floor(dur * 30)) + 1)] + [dur]
    assert E(11) + 0.6 < t_A < hold[0] - 0.05, ("no room for the loop", t_A, hold[0])
    assert rope_off + 0.6 < t_A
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

    add(Band(pool, 0.655, False))
    add(Band(pool, 0.061, True, soft=0.014))
    add(Disclaimer([F.SOURCES_TXT, F.DISCLAIMER_TXT]))

    film.cue("shimmer", t1_twenty + 0.05, 0.05)
    film.cue("impact", t2_seven + 0.0, 0.10)
    film.cue("drop", t_car + 0.0, 0.12)
    film.cue("boom", t_sink + 0.05, 0.08)
    film.cue("impact", t8_sixteen + 0.0, 0.08)
    film.cue("riser", t9_six - 0.6, 0.05, dur=0.7)
    film.cue("shimmer", t9_six + 0.1, 0.06)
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
    # the small texture sounds kept under any spoken word (heard words)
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
        if x["type"] in ("slide", "tick", "pencil", "ticks", "marker"):
            g = min(g, 0.1)
        if x["type"] != "whoosh" and any(-0.15 <= x["t"] - s0 <= 0.3 for s0 in starts if s0 > 0.5):
            g = min(g, 0.05)
        if x["type"] in ("slide", "tick", "pencil", "click", "shimmer", "ticks", "marker", "pop", "drop") and \
                any(a_ - 0.05 <= x["t"] <= b_ for a_, b_ in spans):
            g = min(g, 0.04)
        film.sfx.append(dict(x, gain=round(g, 3)))
    film._z0 = z0
    film._hits = dict(t0=0.0, l1=E(1) - 0.1, l2a=t2_seven + 0.4, l2=E(2), l3=E(3) + 0.1, l4a=t4_gap + 0.4,
                      l4=E(4) + 0.1, l5=E(5) + 0.05, l6=E(6) + 0.1, l7=E(7) + 0.1, l8=E(8) + 0.1, l9a=t9_six,
                      l9=E(9) + 0.1, l10=E(10) + 0.1, l11=E(11) + 0.1, l12=L(12) + 0.7, end=dur - 0.2)
    film._timing_report = T.report()
    return film
