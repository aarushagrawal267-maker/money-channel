"""171: INVESTMENT SCAMS: AMERICANS LOST $8.6 BILLION IN 2025.  Vertical Short (1080x1920) on this film's own world,
THE WHARF AT NIGHT: a lobster wharf after the boats are in, seen from straight above. Wet, weathered dock planks laid
across the frame with black water in the gaps, iron nail pairs over the joists, one warm sodium lamp pool per working
spot and cold night between them. On the planks: green vinyl-coated wire traps (each a funnel "head" that lets you in
and a parlour you cannot leave), gold coins inside, a yellow polypropylene rope that ties the whole board together,
a spare panel of trap wire, a phone and the FBI's report page in clear dry bags, three high-flyer marker buoys with red
flags, and the lesson in white deck paint. Type in Anybody (figures), Mohave (labels), Stardos Stencil (deck paint,
tags), Figtree (the drawn app). Every figure comes from facts.py and lands whole on its spoken word (never a rolling
number); before its word a figure shows a dashed blank.

  TRUE SCALE  a panel of trap wire, 1 square = $1 million: 20,877 squares (116 x 180, the last row 3 short) = every
              loss reported to the FBI in 2025 ($20.877 billion); 8,649 painted buoy red = investment fraud
              ($8,648.6 million, 41%); 7,228 of those hatched gold = crypto investment fraud ($7.228 billion).
  Layout (x right, y down, world px):
      A   HOOK     HOW DOES THE TRAP WORK?, $8.6 BILLION, the hook trap with coins            (x 0,    top)      1-2, 14
      B1  REPORT   the FBI report's p.8 in a dry bag, the Investment row highlighted, #1           (x 0,    middle)   3
      B2  MESH     the true-scale panel: $20.9B, 41%, $7.2B                                       (x 0,    bottom)   4-6
      C   PATTERN  phone in a dry bag (chat, app, fee, taxes, black) beside a second trap         (x X2,   bottom)   7-10
      D   FLAGS    three marker buoys, their red flags snapping up                                (x X2,   middle)   11-12
      E   LESSON   CAN'T CASH OUT? IT'S NOT YOUR MONEY. in deck paint                             (x X2,   top)      13
Camera: A (frame 0) -> down the rope to B1 -> B2 (a push onto one square, then the whole panel) -> whip right to C ->
up to D -> up to E -> a pull-back over the whole wharf and back into A; the last 0.5 s hold it frame by frame
(handheld wobble cancelled), so the last frame is the first.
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
from engine import (SAMPLING, Film, Item, ease_in_out, ease_out_back, ease_out_cubic, paint, ramp)  # noqa: E402

# ------------------------------------------------------------------ the look
BG = (22, 23, 25)
DIM = (3, 5, 8)
BONE = (242, 237, 226)             # type
MUTE = (172, 174, 176)
ROPE = (250, 200, 50)              # polypropylene rope yellow: the film's one accent
RED = (240, 82, 62)                # buoy red: losses
GOLD = (238, 188, 76)              # coins, the crypto hatch
GOLD_D = (150, 104, 30)
WIRE = (58, 112, 80)               # vinyl-coated trap wire
WIRE_HI = (122, 182, 140)
TWINE = (200, 182, 140)            # the netting of the funnel heads
UI_GREEN = (70, 214, 124)
SHADOW = (2, 3, 5)
WATER = (6, 10, 15)

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.085, 0.632
LEFT_F, RIGHT_F = 0.068, 0.865
X1, X2 = 0.0, 6800.0
HW = 1750.0                        # half width of a cluster
DUR = 45.0


# ------------------------------------------------------------------ font metrics and drawing helpers
_TF = {}


def tf(font):
    if font not in _TF:
        _TF[font] = skia.Typeface.MakeFromFile(str(HERE / "fonts" / f"{font}.ttf"))
    return _TF[font]


def mw(text, size, font, track=0.0):
    f = skia.Font(tf(font), size)
    return sum(f.getWidths(f.textToGlyphs(text))) + track * size * max(0, len(text) - 1)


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


def bump(t, t0, rise=0.06, decay=0.5):
    if t < t0:
        return 0.0
    if t < t0 + rise:
        return (t - t0) / rise
    return max(0.0, 1 - (t - t0 - rise) / decay)


def poly(pts, close=True):
    p = skia.Path()
    p.moveTo(*pts[0])
    for q in pts[1:]:
        p.lineTo(*q)
    if close:
        p.close()
    return p


def rrect(x0, y0, x1, y1, r):
    return skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y1), r, r)


def soft_shadow(c, res, r, a, rgb=SHADOW, grow=0.12, dx=0.0, dy=0.0):
    p = skia.Paint(AntiAlias=True)
    p.setAlphaf(max(0.0, min(1.0, a)))
    p.setColorFilter(skia.ColorFilters.Blend(col(rgb), skia.BlendMode.kSrcIn))
    g = max(r.width(), r.height()) * grow
    c.drawImageRect(tex(res, "rshadow", 256), r.makeOffset(dx, dy).makeOutset(g * 0.6, g), SAMPLING, p)


def round_shadow(c, res, x, y, rx, ry, a):
    p = skia.Paint(AntiAlias=True)
    p.setAlphaf(max(0.0, min(1.0, a)))
    c.drawImageRect(tex(res, "shadow", 128), skia.Rect.MakeLTRB(x - rx, y - ry, x + rx, y + ry), SAMPLING, p)


def gap_lines(c, x0, x1, y0, y1, a=1.0):
    """The black water between planks, redrawn over deck paint (paint stops at the gaps)."""
    k0 = math.floor((y0 - BOARD.GAP) / BOARD.PITCH)
    k1 = math.ceil((y1 + BOARD.GAP) / BOARD.PITCH)
    p = paint(WATER, 0.96 * a)
    for k in range(k0, k1 + 1):
        gy = k * BOARD.PITCH
        c.drawRect(skia.Rect.MakeLTRB(x0, gy - BOARD.GAP / 2, x1, gy + BOARD.GAP / 2), p)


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


# ------------------------------------------------------------------ the deck, the lamps, the grade
def deck_base(c, res, v):
    c.drawRect(v, paint(BG, 1.0))
    tile_rect(c, tex(res, "planks", 2048), v, BOARD.PLANK_TILE, None, pad=2.5 / max(1e-6, res.screen_scale))


class Deck(Item):
    """The wharf: weathered planks across the frame, black water in the gaps (make_board.py)."""
    z = -100

    def __init__(self):
        super().__init__(-5.0, None, None, False)

    def draw(self, c, res, t):
        deck_base(c, res, res.view)


class Pools(Item):
    """Warm sodium lamp pools on the planks (added light), one per working spot."""
    z = -90

    def __init__(self, pools):
        super().__init__(-5.0, None, None, False)
        self.pools = pools

    def draw(self, c, res, t):
        v = res.view
        for (x, y, r) in self.pools:
            if x + r < v.left() or x - r > v.right() or y + r < v.top() or y - r > v.bottom():
                continue
            p = rad(x, y, r, [(255, 190, 110, 40), (255, 170, 90, 16), (255, 160, 80, 0)], [0.0, 0.55, 1.0])
            p.setBlendMode(skia.BlendMode.kPlus)
            c.drawCircle(x, y, r, p)


class Grade(Item):
    """A grade over everything: inside the pools the light, between them a cold night (multiply)."""
    z = 88

    def __init__(self, pools):
        super().__init__(-5.0, None, None, False)
        self.pools = pools

    def draw(self, c, res, t):
        v = res.view
        lp_ = skia.Paint()
        lp_.setBlendMode(skia.BlendMode.kMultiply)
        c.saveLayer(v, lp_)
        base = (118, 132, 158)                           # the night between the lamps: dark and blue
        c.drawRect(v, paint(base, 1.0))
        for (x, y, r) in self.pools:
            if x + r < v.left() or x - r > v.right() or y + r < v.top() or y - r > v.bottom():
                continue
            p = rad(x, y, r, [(255, 250, 240), (255, 246, 232), base], [0.0, 0.6, 1.0])
            p.setBlendMode(skia.BlendMode.kLighten)
            c.drawCircle(x, y, r, p)
        c.restore()


# ------------------------------------------------------------------ type
KIND = {
    "bone": dict(fill=BONE, halo=0.8),
    "mute": dict(fill=MUTE, halo=0.8),
    "rope": dict(fill=ROPE, halo=0.8),
    "red": dict(fill=RED, halo=0.8),
    "gold": dict(fill=GOLD, halo=0.8),
    "green": dict(fill=UI_GREEN, halo=0.8),
    "paint": dict(fill=(236, 233, 224), halo=0.0),        # white deck paint on the planks
}


def draw_row(c, res, row, x, y, a, t):
    """One line of type: fill and a soft dark halo under it. t (lands): before it, ph=True draws a dashed blank where
    the figure goes; never a rolling number. Rows land whole; t_off fades a row out."""
    text, size, font = row["text"], row["size"], row.get("font", "lab")
    track = row.get("track", 0.02)
    align = row.get("align", "left")
    if row.get("max_w"):
        size = min(size, fit(text, row["max_w"], font, track))
    st = KIND[row.get("kind", "bone")]
    rgb = row.get("rgb") or st["fill"]
    tl = row.get("t")
    w = mw(text, size, font, track)
    x0 = x - w / 2 if align == "center" else x - w if align == "right" else x
    if row.get("t_off") is not None and t >= row["t_off"] + 0.3:
        return
    if tl is not None and t < tl:
        if row.get("ph") and t >= row.get("ph_from", -99.0):
            gp = paint(MUTE, 0.55 * a, stroke=max(5.0, size * 0.035))
            gp.setPathEffect(skia.DashPathEffect.Make([size * 0.16, size * 0.10], 0.0))
            c.drawLine(x0, y + size * 0.04, x0 + w, y + size * 0.04, gp)
        return
    u = 1.0 if tl is None else ease_out_cubic(ramp(t, tl, 0.13))
    if row.get("t_off") is not None:
        u *= 1 - ramp(t, row["t_off"], 0.25)
    aa = a * u
    if aa <= 0.01:
        return
    s = size * (1 + 0.06 * (1 - u))
    yy = y + (s - size) * 0.2
    if row.get("kind") == "paint":
        # deck paint: slightly translucent, a darker dry-brush edge, cut by the plank gaps
        dtext(c, res, text, x + s * 0.01, yy + s * 0.012, s, font, paint((20, 20, 22), 0.35 * aa, blur=s * 0.02),
              track, align)
        dtext(c, res, text, x, yy, s, font, paint(rgb, 0.9 * aa), track, align)
        gap_lines(c, x0 - 20, x0 + w + 20, yy - s * 0.8, yy + s * 0.1, aa)
        return
    if st["halo"]:
        dtext(c, res, text, x, yy + s * 0.03, s, font, paint((2, 3, 5), st["halo"] * aa, blur=max(3.0, s * 0.08)),
              track, align)
    if row.get("glow"):
        gp = paint(rgb, 0.45 * aa * row["glow"], blur=max(4.0, s * 0.07))
        dtext(c, res, text, x, yy, s, font, gp, track, align)
    dtext(c, res, text, x, yy, s, font, paint(rgb, 0.98 * aa), track, align)


class Words(It):
    """Rows of type. (x, y) = the anchor; rows: dict(text, dy, size, font, kind, t, ph, max_w, dx, align, t_off, glow)."""
    z = 70

    def __init__(self, x, y, rows, t_in=-5.0, away=None, t_out=None, w=3400.0, z=None):
        super().__init__(t_in, t_out, z, False)
        self.x, self.y, self.rows, self.away, self.w = x, y, list(rows), away, w

    def bounds(self, res):
        dys = [r["dy"] for r in self.rows] or [0.0]
        dxs = [r.get("dx", 0.0) for r in self.rows] or [0.0]
        return skia.Rect.MakeLTRB(self.x + min(dxs) - self.w - 600, self.y + min(dys) - 1400,
                                  self.x + max(dxs) + self.w + 600, self.y + max(dys) + 500)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.2)
        if a <= 0.01:
            return
        for row in self.rows:
            draw_row(c, res, dict(row, align=row.get("align", "left")), self.x + row.get("dx", 0.0), self.y + row["dy"],
                     a, t)


class Flash(It):
    """A brief bright flare over a figure already on screen."""
    z = 72

    def __init__(self, x, y, text, size, times, rgb=(255, 214, 190), font="fig", track=0.0, align="left"):
        super().__init__(-5.0, None, None, False)
        self.x, self.y, self.text, self.size, self.times, self.rgb, self.font, self.track = x, y, text, size, times, \
            rgb, font, track
        self.align = align

    def bounds(self, res):
        w = mw(self.text, self.size, self.font, self.track)
        return skia.Rect.MakeLTRB(self.x - w - 300, self.y - self.size, self.x + w + 300, self.y + 300)

    def draw(self, c, res, t):
        k = max([bump(t, tt, 0.06, 0.7) for tt in self.times] + [0.0])
        if k <= 0.01:
            return
        p = paint(self.rgb, 0.5 * k, blur=self.size * 0.07)
        p.setBlendMode(skia.BlendMode.kPlus)
        dtext(c, res, self.text, self.x, self.y, self.size, self.font, p, self.track, self.align)


class Label(It):
    """A red tag bar (tape on the bag) with white type; lands with a small slap at t_in."""
    z = 74

    def __init__(self, text, x, y, size, t_in, rgb=RED, text_rgb=BONE, rot=-2.0, font="labb", t_out=None):
        super().__init__(t_in, t_out, None, True)
        self.text, self.x, self.y, self.size, self.rgb, self.trgb, self.rot, self.font = text, x, y, size, rgb, \
            text_rgb, rot, font

    def width(self):
        return mw(self.text, self.size, self.font, 0.04) + self.size * 0.9

    def bounds(self, res):
        w = self.width()
        return skia.Rect.MakeLTRB(self.x - w, self.y - self.size * 2, self.x + w, self.y + self.size * 2)

    def cues(self):
        return [("stamp", self.t_in, 0.5, {})]

    def draw(self, c, res, t):
        a = self.fade(t)
        u = ramp(t, self.t_in, 0.16)
        if a * u <= 0.01:
            return
        s = 1.0 + 0.25 * (1 - ease_out_cubic(u))
        w, h = self.width(), self.size * 1.3
        c.save()
        c.translate(self.x, self.y)
        c.rotate(self.rot)
        c.scale(s, s)
        r = skia.Rect.MakeLTRB(-w / 2, -h / 2, w / 2, h / 2)
        soft_shadow(c, res, r, 0.55 * a * u, dy=h * 0.12)
        c.drawRect(r, paint(self.rgb, 0.97 * a * u))
        c.drawRect(r.makeInset(h * 0.06, h * 0.06), paint((255, 255, 255), 0.10 * a * u, stroke=h * 0.03))
        dtext(c, res, self.text, 0, self.size * 0.36, self.size, self.font, paint(self.trgb, a * u), 0.04, "center")
        c.restore()


# ------------------------------------------------------------------ coins and traps
def coin(c, x, y, r, a=1.0, tilt=0.86):
    """A gold coin seen from above and a little in front: rim, face, a soft highlight."""
    if a <= 0.01:
        return
    c.drawOval(skia.Rect.MakeLTRB(x - r * 1.04, y - r * tilt + r * 0.16, x + r * 1.04, y + r * tilt + r * 0.22),
               paint(SHADOW, 0.55 * a, blur=r * 0.18))
    c.drawOval(skia.Rect.MakeLTRB(x - r, y - r * tilt + r * 0.1, x + r, y + r * tilt + r * 0.1), paint(GOLD_D, a))
    c.drawOval(skia.Rect.MakeLTRB(x - r, y - r * tilt, x + r, y + r * tilt),
               rad(x - r * 0.3, y - r * 0.35, r * 1.5, [(255, 232, 150), GOLD, (176, 124, 40)], [0.0, 0.5, 1.0]))
    p = paint((120, 80, 20), 0.55 * a, stroke=r * 0.08)
    c.drawOval(skia.Rect.MakeLTRB(x - r * 0.74, y - r * tilt * 0.74, x + r * 0.74, y + r * tilt * 0.74), p)
    if a < 0.999:
        c.drawOval(skia.Rect.MakeLTRB(x - r, y - r * tilt, x + r, y + r * tilt), paint(BG, 1 - a))


class Trap(It):
    """A wire lobster trap, top face (w x d) centred on (x, y), its front face (h) below it: green vinyl-coated mesh,
    a twine funnel 'head' on the left that lets money in, a net wall, a parlour on the right with a door on top.
    coins: [(fx, fy, t_appear)] on the floor (fx, fy 0..1 over the floor); gone = time the coins fade away;
    tags: [(text, t, rgb)] clip onto the door latch."""
    z = 30

    def __init__(self, x, y, w, d, h, t_in=-5.0, coins=(), gone=None, tags=(), cell=118.0, t_out=None,
                 coin_r=78.0, sparkle=(), door_open=None):
        super().__init__(t_in, t_out, None, False)
        self.x, self.y, self.w, self.d, self.h, self.cell = x, y, w, d, h, cell
        self.door_open = door_open
        self.coins, self.gone, self.tags, self.coin_r, self.sparkle = list(coins), gone, list(tags), coin_r, sparkle

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w / 2 - 700, self.y - self.d / 2 - 500, self.x + self.w / 2 + 700,
                                  self.y + self.d / 2 + self.h + 900)

    def funnel(self):
        """The ring at the funnel's narrow end (where money goes in), on the floor of the kitchen."""
        return self.x - self.w * 0.18, self.y + self.h * 0.55

    def floor_xy(self, fx, fy):
        x0, y0 = self.x - self.w / 2, self.y - self.d / 2 + self.h
        return x0 + fx * self.w, y0 + fy * self.d

    def latch(self):
        return self.x + self.w * 0.30, self.y + self.d / 2 - 40

    def cues(self):
        return [("stamp", tt, 0.45, {}) for (_, tt, _) in self.tags]

    def mesh(self, c, rect, a, rgb=WIRE, width=12.0, cell=None):
        cell = cell or self.cell
        p = paint(rgb, a, stroke=width)
        x = rect.left() + cell / 2
        while x < rect.right():
            c.drawLine(x, rect.top(), x, rect.bottom(), p)
            x += cell
        y = rect.top() + cell / 2
        while y < rect.bottom():
            c.drawLine(rect.left(), y, rect.right(), y, p)
            y += cell

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.3)
        if a <= 0.01:
            return
        x, y, w, d, h = self.x, self.y, self.w, self.d, self.h
        top = skia.Rect.MakeLTRB(x - w / 2, y - d / 2, x + w / 2, y + d / 2)
        front = skia.Rect.MakeLTRB(x - w / 2, y + d / 2, x + w / 2, y + d / 2 + h)
        floor = skia.Rect.MakeLTRB(x - w / 2, y - d / 2 + h, x + w / 2, y + d / 2 + h)
        whole = skia.Rect.MakeLTRB(x - w / 2, y - d / 2, x + w / 2, y + d / 2 + h)
        soft_shadow(c, res, whole, 0.8 * a, grow=0.10, dx=60.0, dy=90.0)
        # inside: the planks seen through the floor mesh, darker
        c.drawRect(whole, paint((8, 10, 12), 0.42 * a))
        self.mesh(c, floor, 0.35 * a, rgb=(34, 70, 50), width=9.0)
        # the net wall between kitchen and parlour, and the funnel head (twine) in the kitchen
        nx = x + w * 0.08
        tw = paint(TWINE, 0.55 * a, stroke=7.0)
        for k in range(7):
            yy = y - d / 2 + (k + 0.5) / 7 * (d + h)
            c.drawLine(nx - 20, yy, nx + 20, yy + (d + h) / 14, tw)
        c.drawLine(nx, y - d / 2, nx, y + d / 2 + h, paint(TWINE, 0.7 * a, stroke=10.0))
        fx, fy = self.funnel()
        ring_r = d * 0.20
        mouth = [(x - w / 2 + 10, y - d * 0.30), (x - w / 2 + 10, y + d / 2 + h * 0.85)]
        for k in range(9):
            u = k / 8
            mx = mouth[0][0]
            my = mouth[0][1] + (mouth[1][1] - mouth[0][1]) * u
            ang = math.pi * (0.5 + u) * 1.0
            rx, ry = fx + ring_r * math.cos(ang + math.pi / 2) * 0.6, fy + ring_r * math.sin(ang + math.pi / 2)
            c.drawLine(mx, my, rx, ry, tw)
        for k in range(1, 4):
            u = k / 4
            p_ = skia.Path()
            p_.moveTo(mouth[0][0] + (fx - mouth[0][0]) * u, mouth[0][1] + (fy - ring_r - mouth[0][1]) * u)
            p_.quadTo(mouth[0][0] + (fx - mouth[0][0]) * u - 120 * (1 - u), fy,
                      mouth[1][0] + (fx - mouth[1][0]) * u, mouth[1][1] + (fy + ring_r - mouth[1][1]) * u)
            c.drawPath(p_, tw)
        c.drawOval(skia.Rect.MakeLTRB(fx - ring_r * 0.6, fy - ring_r, fx + ring_r * 0.6, fy + ring_r),
                   paint((210, 200, 170), 0.9 * a, stroke=16.0))
        # coins on the parlour floor
        ga = 1.0 if self.gone is None else 1 - ramp(t, self.gone, 0.45)
        for cn in self.coins:
            cfx, cfy, ct = cn[:3]
            if t < ct or (len(cn) > 3 and t >= cn[3] + 0.3):
                continue
            u = ramp(t, ct, 0.12) * (1 - ramp(t, cn[3], 0.3) if len(cn) > 3 else 1.0)
            cx_, cy_ = self.floor_xy(cfx, cfy)
            sink = 0.0 if self.gone is None else 60.0 * ramp(t, self.gone, 0.45)
            coin(c, cx_, cy_ - 50 * (1 - u) + sink, self.coin_r, a * u * ga)
        for st in self.sparkle:
            k = bump(t, st, 0.05, 0.5)
            if k > 0.01 and self.coins:
                cx_, cy_ = self.floor_xy(*self.coins[len(self.coins) // 2][:2])
                pp = rad(cx_, cy_, 700, [(255, 220, 140, int(90 * k)), (255, 200, 120, 0)])
                pp.setBlendMode(skia.BlendMode.kPlus)
                c.drawCircle(cx_, cy_, 700, pp)
        # the front face: a green-tinted mesh, then the top face over everything
        c.drawRect(front, paint(WIRE, 0.10 * a))
        self.mesh(c, front, 0.80 * a, rgb=(44, 92, 64), width=11.0)
        self.mesh(c, top, 0.92 * a, rgb=WIRE, width=12.0)
        self.mesh(c, top, 0.25 * a, rgb=WIRE_HI, width=4.0)
        # the frame: thick coated rods on every edge
        rod = paint((36, 78, 54), a, stroke=34.0)
        rod_hi = paint(WIRE_HI, 0.5 * a, stroke=10.0)
        for (p0, p1) in (((x - w / 2, y - d / 2), (x + w / 2, y - d / 2)),
                         ((x - w / 2, y + d / 2), (x + w / 2, y + d / 2)),
                         ((x - w / 2, y + d / 2 + h), (x + w / 2, y + d / 2 + h)),
                         ((x - w / 2, y - d / 2), (x - w / 2, y + d / 2 + h)),
                         ((x + w / 2, y - d / 2), (x + w / 2, y + d / 2 + h))):
            c.drawLine(p0[0], p0[1], p1[0], p1[1], rod)
            c.drawLine(p0[0], p0[1] - 8, p1[0], p1[1] - 8, rod_hi)
        # the parlour door on the top face, with its latch
        dx0, dx1 = x + w * 0.14, x + w * 0.46
        door = skia.Rect.MakeLTRB(dx0, y - d / 2 + 70, dx1, y + d / 2 - 70)
        if self.door_open is not None and t >= self.door_open:
            # the door swung open on its far hinge: a flap standing up behind the trap, the hole left dark
            c.drawRect(door, paint((6, 8, 10), 0.55 * a))
            lift = door.height() * 0.85
            flap = poly([(dx0, door.top()), (dx1, door.top()), (dx1 + 40, door.top() - lift), (dx0 - 40, door.top() - lift)])
            c.drawPath(flap, paint(SHADOW, 0.5 * a, blur=40.0))
            c.save()
            c.clipPath(flap, skia.ClipOp.kIntersect, True)
            self.mesh(c, skia.Rect.MakeLTRB(dx0 - 60, door.top() - lift, dx1 + 60, door.top()), 0.9 * a, rgb=WIRE,
                      width=11.0, cell=self.cell * 0.9)
            c.restore()
            c.drawPath(flap, paint((30, 66, 46), a, stroke=26.0))
            c.drawRect(door, paint((30, 66, 46), a, stroke=18.0))
        else:
            c.drawRect(door, paint((30, 66, 46), a, stroke=26.0))
            c.drawRect(door, paint(WIRE_HI, 0.35 * a, stroke=7.0))
        lx, ly = self.latch()
        c.drawCircle(lx, ly, 38, paint((150, 150, 146), a))
        c.drawCircle(lx, ly, 38, paint((40, 40, 40), a, stroke=8.0))
        # tags clipped on the latch, hanging down the front
        for k, (text, tt, rgb) in enumerate(self.tags):
            if t < tt:
                continue
            u = ramp(t, tt, 0.18)
            sw = math.sin((t - tt) * 9.0) * 6.0 * math.exp(-(t - tt) * 2.5)
            tw_, th_ = 500.0, 280.0
            c.save()
            c.translate(lx - 300 + k * 600, ly + 10)
            c.rotate(-8 + 16 * k + sw)
            c.scale(0.7 + 0.3 * ease_out_back(u), 0.7 + 0.3 * ease_out_back(u))
            r = skia.Rect.MakeLTRB(-tw_ / 2, 60, tw_ / 2, 60 + th_)
            soft_shadow(c, res, r, 0.6 * a * u, dy=30)
            c.drawLine(0, 0, 0, 60, paint((30, 30, 30), a * u, stroke=12))
            c.drawRRect(skia.RRect.MakeRectXY(r, 40, 40), paint(rgb, a * u))
            c.drawCircle(0, 110, 22, paint((20, 20, 20), a * u))
            dtext(c, res, text, 0, 60 + th_ * 0.80, th_ * 0.46, "sten", paint((26, 22, 20), a * u), 0.02, "center")
            c.restore()


class CoinRun(It):
    """Coins that slide into a trap: each travels from p0 along an arc to the trap's funnel ring at its time, then the
    trap's own coin list shows it on the parlour floor."""
    z = 31

    def __init__(self, p0, p1, times, r=78.0, lift=500.0, dur=0.45):
        super().__init__(min(times) - 0.05, None, None, True)
        self.p0, self.p1, self.times, self.r, self.lift, self.dur = p0, p1, list(times), r, lift, dur

    def bounds(self, res):
        xs, ys = (self.p0[0], self.p1[0]), (self.p0[1], self.p1[1])
        return skia.Rect.MakeLTRB(min(xs) - 600, min(ys) - self.lift - 600, max(xs) + 600, max(ys) + 600)

    def cues(self):
        return [("drop", tt + self.dur, 0.35, {}) for tt in self.times]

    def visible(self, t):
        return any(tt - 0.01 <= t <= tt + self.dur + 0.02 for tt in self.times)

    def draw(self, c, res, t):
        for tt in self.times:
            if not (tt <= t <= tt + self.dur):
                continue
            u = ease_in_out((t - tt) / self.dur)
            x = self.p0[0] + (self.p1[0] - self.p0[0]) * u
            y = self.p0[1] + (self.p1[1] - self.p0[1]) * u - self.lift * 4 * u * (1 - u)
            s = 1.0 - 0.35 * u
            coin(c, x, y, self.r * s, 1.0)


# ------------------------------------------------------------------ the rope
class Rope(Item):
    """Yellow polypropylene rope lying on the planks: a smooth path through points, a shadow, three twisted strands."""
    z = 20

    def __init__(self, pts, width=70.0):
        super().__init__(-5.0, None, None, False)
        self.pts, self.width = pts, width
        p = skia.Path()
        p.moveTo(*pts[0])
        for i in range(1, len(pts) - 1):
            mx, my = (pts[i][0] + pts[i + 1][0]) / 2, (pts[i][1] + pts[i + 1][1]) / 2
            p.quadTo(pts[i][0], pts[i][1], mx, my)
        p.lineTo(*pts[-1])
        self.path = p
        xs, ys = [q[0] for q in pts], [q[1] for q in pts]
        self.box = skia.Rect.MakeLTRB(min(xs) - 400, min(ys) - 400, max(xs) + 400, max(ys) + 400)

    def bounds(self, res):
        return self.box

    def draw(self, c, res, t):
        w = self.width
        sh = paint(SHADOW, 0.7, stroke=w * 1.15, blur=w * 0.35)
        sh.setStrokeCap(skia.Paint.kRound_Cap)
        c.save()
        c.translate(w * 0.35, w * 0.55)
        c.drawPath(self.path, sh)
        c.restore()
        base = paint((206, 150, 24), 1.0, stroke=w)
        base.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawPath(self.path, base)
        mid = paint(ROPE, 1.0, stroke=w * 0.72)
        mid.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawPath(self.path, mid)
        lay = paint((150, 100, 10), 0.85, stroke=w * 0.9)
        lay.setPathEffect(skia.DashPathEffect.Make([w * 0.16, w * 0.62], 0.0))
        c.drawPath(self.path, lay)
        hi = paint((255, 236, 150), 0.6, stroke=w * 0.22)
        hi.setPathEffect(skia.DashPathEffect.Make([w * 0.42, w * 0.36], w * 0.2))
        c.save()
        c.translate(-w * 0.12, -w * 0.16)
        c.drawPath(self.path, hi)
        c.restore()


# ------------------------------------------------------------------ the mesh panel (the true-scale chart)
class MeshPanel(It):
    """A spare panel of trap wire lying on the planks: cols x rows squares of `cell` world px, n squares in all (the
    last row short). fills: [dict(n, rgb, t0, t1, hatch)] paint the first n squares, row by row, from t0 to t1 (a
    later fill paints over an earlier one). key=(i, j, t) outlines one square."""
    z = 25

    def __init__(self, x0, y0, cols, rows, n, cell, fills, t_in=-5.0, key=None):
        super().__init__(t_in, None, None, True)
        self.x0, self.y0, self.cols, self.rows, self.n, self.cell = x0, y0, cols, rows, n, cell
        self.fills, self.key = fills, key

    @property
    def w(self):
        return self.cols * self.cell

    @property
    def h(self):
        return self.rows * self.cell

    def row_y(self, r):
        return self.y0 + r * self.cell

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.y0 - 300, self.x0 + self.w + 300, self.y0 + self.h + 300)

    def cues(self):
        return [("ticks", f["t0"], 0.4, {}) for f in self.fills]

    def region(self, k):
        """The path covering the first k squares (row-major)."""
        full, part = divmod(int(k), self.cols)
        p = skia.Path()
        if full:
            p.addRect(skia.Rect.MakeXYWH(self.x0, self.y0, self.w, full * self.cell))
        if part:
            p.addRect(skia.Rect.MakeXYWH(self.x0, self.y0 + full * self.cell, part * self.cell, self.cell))
        return p

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.3)
        if a <= 0.01:
            return
        x0, y0, w, h, cs = self.x0, self.y0, self.w, self.h, self.cell
        outline = self.region(self.n)
        soft_shadow(c, res, skia.Rect.MakeXYWH(x0, y0, w, h), 0.45 * a, grow=0.05, dx=40.0, dy=60.0)
        c.drawPath(outline, paint((10, 12, 14), 0.30 * a))
        for f in self.fills:
            if t < f["t0"]:
                continue
            u = ramp(t, f["t0"], max(0.01, f["t1"] - f["t0"]))
            k = round(f["n"] * u)
            if k <= 0:
                continue
            reg = self.region(k)
            c.drawPath(reg, paint(f["rgb"], f.get("alpha", 0.92) * a))
            if f.get("hatch"):
                c.save()
                c.clipPath(reg, skia.ClipOp.kIntersect, True)
                hp = paint(f["hatch"], 0.95 * a, stroke=cs * 0.9)
                step = cs * 2.6
                xx = x0 - h
                while xx < x0 + w:
                    c.drawLine(xx, y0 + h, xx + h, y0, hp)
                    xx += step
                c.restore()
            # the leading edge of the fill glows for a moment
            if u < 1.0:
                full, part = divmod(k, self.cols)
                ey = y0 + full * cs
                gp = paint((255, 240, 210), 0.5 * a, blur=cs * 1.2)
                c.drawRect(skia.Rect.MakeXYWH(x0, ey - cs * 0.5, max(cs, part * cs), cs * 1.5), gp)
        # the wire over everything (minor every square, a thicker line every 10)
        ss = max(1e-6, res.screen_scale)
        px = cs * ss                                     # one square in output px: thin the wire when it is tiny
        sw = max(cs * 0.10, 0.8 / ss)
        minor_a = max(0.0, min(1.0, (px - 2.5) / 5.0))
        pm = paint((40, 84, 58), 0.75 * a * (0.35 + 0.65 * minor_a), stroke=sw)
        pM = paint((70, 132, 92), 0.85 * a, stroke=max(sw * 1.5, cs * 0.18))
        c.save()
        c.clipPath(outline, skia.ClipOp.kIntersect, True)
        for i in range(self.cols + 1):
            xx = x0 + i * cs
            c.drawLine(xx, y0, xx, y0 + h, pM if i % 10 == 0 else pm)
        for j in range(self.rows + 1):
            yy = y0 + j * cs
            c.drawLine(x0, yy, x0 + w, yy, pM if j % 10 == 0 else pm)
        c.restore()
        c.drawPath(outline, paint((40, 86, 60), a, stroke=cs * 0.9))
        if self.key and t >= self.key[2]:
            i, j, tk = self.key
            u = ease_out_cubic(ramp(t, tk, 0.25))
            r = skia.Rect.MakeXYWH(x0 + i * cs, y0 + j * cs, cs, cs).makeOutset(cs * 0.08, cs * 0.08)
            c.drawRect(r, paint(ROPE, 0.95 * a * u))
            c.drawRect(r.makeOutset(cs * 0.25, cs * 0.25), paint((2, 3, 5), 0.8 * a * u, stroke=cs * 0.18))
            k2 = bump(t, tk, 0.08, 0.8)
            if k2 > 0.01:
                c.drawRect(r.makeOutset(cs * 6 * (1 - k2), cs * 6 * (1 - k2)), paint(ROPE, 0.9 * k2 * a,
                                                                                     stroke=cs * 0.3))


class Leader(It):
    """A thin rope-yellow pointer from a label to a spot (the one square)."""
    z = 71

    def __init__(self, p0, p1, t_in, t_out=None, width=12.0):
        super().__init__(t_in, t_out, None, False)
        self.p0, self.p1, self.width = p0, p1, width

    def bounds(self, res):
        return skia.Rect.MakeLTRB(min(self.p0[0], self.p1[0]) - 200, min(self.p0[1], self.p1[1]) - 200,
                                  max(self.p0[0], self.p1[0]) + 200, max(self.p0[1], self.p1[1]) + 200)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0.01:
            return
        (x0, y0), (x1, y1) = self.p0, self.p1
        u = ease_out_cubic(ramp(t, self.t_in, 0.35))
        xe, ye = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
        c.drawLine(x0, y0, xe, ye, paint((2, 3, 5), 0.6 * a, stroke=self.width * 2.2, blur=self.width))
        c.drawLine(x0, y0, xe, ye, paint(ROPE, a, stroke=self.width))
        c.drawCircle(x0, y0, self.width * 1.6, paint(ROPE, a))


# ------------------------------------------------------------------ clear dry bags: the report page and the phone
def dry_bag(c, res, r, a, seed=0):
    """A clear PVC dry bag around r: a faint film, wrinkles, bright edges, a roll-top band and buckle at the top."""
    rr = skia.RRect.MakeRectXY(r, r.width() * 0.05, r.width() * 0.05)
    c.drawRRect(rr, paint((220, 230, 240), 0.07 * a))
    rng = np.random.default_rng(seed)
    for _ in range(5):
        x0 = r.left() + rng.uniform(0.0, 0.7) * r.width()
        y0 = r.top() + rng.uniform(0.15, 0.85) * r.height()
        L_ = rng.uniform(0.3, 0.6) * r.width()
        p_ = paint((255, 255, 255), rng.uniform(0.05, 0.11) * a, stroke=rng.uniform(14, 40), blur=10.0)
        c.drawLine(x0, y0, x0 + L_, y0 - L_ * 0.55, p_)
    c.drawRRect(rr, paint((255, 255, 255), 0.30 * a, stroke=14.0))
    c.drawRRect(skia.RRect.MakeRectXY(r.makeInset(22, 22), r.width() * 0.045, r.width() * 0.045),
                paint((255, 255, 255), 0.10 * a, stroke=8.0))
    band = skia.Rect.MakeLTRB(r.left(), r.top(), r.right(), r.top() + r.height() * 0.075)
    c.drawRect(band, paint((30, 34, 40), 0.55 * a))
    c.drawRect(skia.Rect.MakeLTRB(band.left(), band.bottom() - 26, band.right(), band.bottom()),
               paint(ROPE, 0.85 * a))
    bx = r.centerX()
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(bx - 150, band.top() - 40, bx + 150, band.bottom() + 10),
                                      40, 40), paint((24, 24, 26), 0.95 * a))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(bx - 110, band.top() - 10, bx + 110, band.bottom() - 20),
                                      26, 26), paint((90, 90, 94), 0.9 * a, stroke=10.0))


class DocBag(It):
    """The report page (a real document, public domain) in a clear dry bag, with a highlighter sweep over one row."""
    z = 40

    def __init__(self, path, x, y, w, t_in=-5.0, hl=None, t_out=None, rot=-1.2):
        super().__init__(t_in, t_out, None, True)
        self.path, self.x, self.y, self.w, self.hl, self.rot = path, x, y, w, hl, rot
        im = Image.open(path)
        self.h = w * im.height / im.width

    def rect(self):
        return skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)

    def at(self, fx, fy):
        """World point at fractions (fx, fy) of the page (rotation included)."""
        dx, dy = (fx - 0.5) * self.w, (fy - 0.5) * self.h
        r = math.radians(self.rot)
        return self.x + dx * math.cos(r) - dy * math.sin(r), self.y + dx * math.sin(r) + dy * math.cos(r)

    def bounds(self, res):
        return self.rect().makeOutset(600, 600)

    def cues(self):
        out = [("slide", self.t_in, 0.4, {})] if self.t_in > 0 else []
        if self.hl:
            out.append(("marker", self.hl[3], 0.5, {}))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.3)
        if a <= 0.01:
            return
        c.save()
        c.translate(self.x, self.y)
        c.rotate(self.rot)
        c.translate(-self.x, -self.y)
        r = self.rect()
        bag = skia.Rect.MakeLTRB(r.left() - 110, r.top() - 300, r.right() + 110, r.bottom() + 120)
        soft_shadow(c, res, bag, 0.85 * a, grow=0.07, dx=50.0, dy=80.0)
        img = load_img(res, "p01_" + str(int(min(2600, max(400, self.w * res.scale * 1.6)))), self.path,
                       int(min(2600, max(400, self.w * res.scale * 1.6))))
        p = skia.Paint(AntiAlias=True)
        p.setAlphaf(a)
        c.drawImageRect(img, r, SAMPLING, p)
        if self.hl:
            fx0, fx1, fy, t_hl, hh = self.hl
            u = ease_in_out(ramp(t, t_hl, 0.45))
            if u > 0:
                hr = skia.Rect.MakeLTRB(r.left() + fx0 * self.w, r.top() + (fy - hh / 2) * self.h,
                                        r.left() + (fx0 + (fx1 - fx0) * u) * self.w, r.top() + (fy + hh / 2) * self.h)
                hp = paint((255, 222, 40), 0.78 * a)
                hp.setBlendMode(skia.BlendMode.kMultiply)
                c.drawRect(hr, hp)
        # the page is a little damp and cool under the night grade: a slight darkening at its edges
        c.drawRect(r, paint((0, 0, 0), 0.10 * a, stroke=60.0, blur=40.0))
        dry_bag(c, res, bag, a, seed=3)
        c.restore()


class Phone(It):
    """A phone in a clear dry bag, its screen drawn here (no real app, no brand). Screen times: chat (bubbles at
    t_bub), app (t_app; the line draws to t_line), tap (t_tap), pop-ups (t_fee, t_tax), black (t_gone)."""
    z = 40

    def __init__(self, x, y, w, times, words, t_in=-5.0, t_out=None):
        super().__init__(t_in, t_out, None, True)
        self.x, self.y, self.w, self.h = x, y, w, w * 2.05
        self.T, self.words = times, words

    def rect(self):
        return skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)

    def screen(self):
        r = self.rect()
        m = self.w * 0.055
        return skia.Rect.MakeLTRB(r.left() + m, r.top() + m * 1.4, r.right() - m, r.bottom() - m * 1.4)

    def button(self):
        s = self.screen()
        return skia.Rect.MakeLTRB(s.left() + s.width() * 0.1, s.bottom() - s.height() * 0.13,
                                  s.right() - s.width() * 0.1, s.bottom() - s.height() * 0.05)

    def bounds(self, res):
        return self.rect().makeOutset(700, 700)

    def cues(self):
        T = self.T
        out = [("pop", tb, 0.35, {}) for tb in T["bub"]]
        out += [("slide", T["app"], 0.4, {}), ("click", T["tap"], 0.5, {}), ("pop", T["fee"], 0.45, {}),
                ("pop", T["tax"], 0.45, {})]
        return out

    def rows(self, c, x0, y, w, n, a, rgb=(150, 156, 166), hh=None, frac=(0.92, 0.78, 0.55)):
        hh = hh or self.w * 0.026
        for k in range(n):
            ww = w * frac[k % len(frac)]
            c.drawRRect(rrect(x0, y + k * hh * 2.0, x0 + ww, y + k * hh * 2.0 + hh, hh / 2), paint(rgb, a))

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.3)
        if a <= 0.01:
            return
        T = self.T
        r = self.rect()
        bag = r.makeOutset(self.w * 0.09, self.w * 0.09)
        bag = skia.Rect.MakeLTRB(bag.left(), bag.top() - self.w * 0.18, bag.right(), bag.bottom())
        soft_shadow(c, res, bag, 0.85 * a, grow=0.07, dx=50.0, dy=80.0)
        body = skia.RRect.MakeRectXY(r, self.w * 0.13, self.w * 0.13)
        c.drawRRect(body, paint((26, 28, 32), a))
        c.drawRRect(body, lin(r.left(), r.top(), r.right(), r.bottom(), [(90, 94, 100, int(140 * a)),
                                                                          (30, 32, 36, 0), (70, 74, 80, int(90 * a))]))
        c.drawRRect(body, paint((120, 124, 130), 0.7 * a, stroke=10.0))
        s = self.screen()
        sr = skia.RRect.MakeRectXY(s, self.w * 0.08, self.w * 0.08)
        c.save()
        c.clipRRect(sr, skia.ClipOp.kIntersect, True)
        c.drawRect(s, paint((12, 15, 20), a))
        gone = ramp(t, T["gone"], 0.35)
        app_u = ramp(t, T["app"], 0.25)
        sw, sh = s.width(), s.height()
        fs = sw * 0.075
        if app_u < 1.0:                                  # the chat
            ca = a * (1 - app_u)
            c.drawRect(skia.Rect.MakeLTRB(s.left(), s.top(), s.right(), s.top() + sh * 0.12), paint((26, 30, 38), ca))
            ax, ay = s.left() + sw * 0.13, s.top() + sh * 0.065
            c.drawCircle(ax, ay, sw * 0.075, paint((232, 150, 110), ca))
            c.drawCircle(ax - sw * 0.025, ay - sw * 0.015, sw * 0.009, paint((40, 26, 20), ca))
            c.drawCircle(ax + sw * 0.025, ay - sw * 0.015, sw * 0.009, paint((40, 26, 20), ca))
            sm = skia.Path()
            sm.addArc(skia.Rect.MakeLTRB(ax - sw * 0.04, ay - sw * 0.035, ax + sw * 0.04, ay + sw * 0.035), 20, 140)
            c.drawPath(sm, paint((40, 26, 20), ca, stroke=sw * 0.01))
            self.rows(c, ax + sw * 0.12, ay - sw * 0.03, sw * 0.5, 1, ca, rgb=(200, 204, 212), hh=sw * 0.035)
            c.drawCircle(ax + sw * 0.13, ay + sw * 0.04, sw * 0.014, paint(UI_GREEN, ca))
            self.rows(c, ax + sw * 0.165, ay + sw * 0.03, sw * 0.18, 1, ca, rgb=(110, 116, 126), hh=sw * 0.02)
            by = s.top() + sh * 0.17
            for k, tb in enumerate(T["bub"]):
                if t < tb:
                    continue
                u = ease_out_back(ramp(t, tb, 0.22))
                mine = k == 2
                bw = sw * (0.62 if k != 1 else 0.48)
                nrows = 2 if k != 1 else 1
                bh = sw * 0.06 + nrows * sw * 0.07
                bx0 = s.right() - sw * 0.05 - bw if mine else s.left() + sw * 0.05
                rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(bx0, by, bw, bh), sw * 0.05, sw * 0.05)
                c.save()
                ox = bx0 + (bw if mine else 0)
                c.translate(ox, by)
                c.scale(u, u)
                c.translate(-ox, -by)
                c.drawRRect(rr, paint((44, 118, 220) if mine else (52, 57, 66), ca))
                self.rows(c, bx0 + sw * 0.05, by + sw * 0.045, bw - sw * 0.1, nrows, ca,
                          rgb=(200, 220, 250) if mine else (150, 156, 166), hh=sw * 0.032)
                if k == 1:                               # a smiling face at the end of the short bubble
                    ex, ey = bx0 + bw - sw * 0.09, by + bh / 2
                    c.drawCircle(ex, ey, sw * 0.04, paint((250, 204, 60), ca))
                    sm2 = skia.Path()
                    sm2.addArc(skia.Rect.MakeLTRB(ex - sw * 0.022, ey - sw * 0.02, ex + sw * 0.022, ey + sw * 0.022),
                               20, 140)
                    c.drawPath(sm2, paint((90, 60, 10), ca, stroke=sw * 0.007))
                c.restore()
                by += bh + sw * 0.05
        if app_u > 0.0:                                  # the app
            pa = a * app_u
            c.drawRect(s, paint((14, 18, 24), pa))
            dtext(c, res, self.words["title"], s.left() + sw * 0.08, s.top() + sh * 0.09, fs * 1.25, "uib",
                  paint((236, 240, 246), pa))
            self.rows(c, s.left() + sw * 0.08, s.top() + sh * 0.115, sw * 0.4, 1, pa, rgb=(80, 88, 100), hh=sw * 0.025)
            # the chart: a line that climbs (drawn on), grid, a soft fill under it
            cx0, cx1 = s.left() + sw * 0.08, s.right() - sw * 0.08
            cy0, cy1 = s.top() + sh * 0.18, s.top() + sh * 0.52
            gp = paint((40, 46, 56), pa, stroke=4.0)
            for k in range(5):
                yy = cy0 + (cy1 - cy0) * k / 4
                c.drawLine(cx0, yy, cx1, yy, gp)
            vals = [0.06, 0.10, 0.08, 0.16, 0.14, 0.24, 0.22, 0.34, 0.31, 0.45, 0.43, 0.58, 0.55, 0.70, 0.68, 0.83, 0.95]
            u = ease_in_out(ramp(t, T["app"] + 0.1, max(0.2, T["line"] - T["app"] - 0.1)))
            n = len(vals)
            m = max(1, int(round(1 + (n - 1) * u)))
            pts = [(cx0 + (cx1 - cx0) * i / (n - 1), cy1 - (cy1 - cy0) * vals[i]) for i in range(m)]
            if len(pts) >= 2:
                fp = skia.Path()
                fp.moveTo(pts[0][0], cy1)
                for q in pts:
                    fp.lineTo(*q)
                fp.lineTo(pts[-1][0], cy1)
                fp.close()
                c.drawPath(fp, lin(0, cy0, 0, cy1, [(70, 214, 124, int(110 * pa)), (70, 214, 124, 0)]))
                lp = poly(pts, close=False)
                c.drawPath(lp, paint(UI_GREEN, 0.5 * pa, stroke=sw * 0.03, blur=sw * 0.02))
                c.drawPath(lp, paint(UI_GREEN, pa, stroke=sw * 0.018))
                c.drawCircle(pts[-1][0], pts[-1][1], sw * 0.022, paint((220, 255, 230), pa))
            # 'Profit' and bars that rise
            dtext(c, res, self.words["profit"], s.left() + sw * 0.08, s.top() + sh * 0.61, fs, "uib",
                  paint((236, 240, 246), pa))
            c.drawPath(poly([(s.right() - sw * 0.14, s.top() + sh * 0.605), (s.right() - sw * 0.08, s.top() + sh * 0.605),
                             (s.right() - sw * 0.11, s.top() + sh * 0.575)]), paint(UI_GREEN, pa))
            for k in range(6):
                bu = ease_out_cubic(ramp(t, T["app"] + 0.3 + 0.08 * k, 0.3))
                hk = (0.25 + 0.13 * k) * sh * 0.17 * bu
                bx = s.left() + sw * (0.1 + 0.13 * k)
                c.drawRect(skia.Rect.MakeLTRB(bx, s.top() + sh * 0.82 - hk, bx + sw * 0.08, s.top() + sh * 0.82),
                           paint(UI_GREEN, 0.85 * pa))
            b = self.button()
            press = bump(t, T["tap"], 0.05, 0.4)
            c.drawRRect(skia.RRect.MakeRectXY(b, b.height() / 2, b.height() / 2),
                        paint(tuple(int(v * (1 - 0.35 * press)) for v in UI_GREEN), pa))
            dtext(c, res, self.words["withdraw"], b.centerX(), b.centerY() + fs * 0.36, fs, "uib", paint((8, 30, 16), pa),
                  0.0, "center")
            if t >= T["tap"]:
                k2 = ramp(t, T["tap"], 0.5)
                c.drawCircle(b.centerX(), b.centerY(), sw * (0.05 + 0.4 * k2), paint((255, 255, 255), 0.35 * (1 - k2) * pa))
            # the pop-ups: a fee, then taxes
            for k, (key, tk) in enumerate((("fee", T["fee"]), ("tax", T["tax"]))):
                if t < tk:
                    continue
                if k == 0:
                    c.drawRect(s, paint((0, 0, 0), 0.5 * pa * ramp(t, tk, 0.2)))
                u = ease_out_back(ramp(t, tk, 0.25))
                cy = s.top() + sh * (0.34 + 0.12 * k)
                cw, ch = sw * 0.86, sh * 0.26
                cr = skia.Rect.MakeXYWH(s.centerX() - cw / 2, cy, cw, ch)
                c.save()
                c.translate(cr.centerX(), cr.centerY())
                c.scale(u, u)
                c.translate(-cr.centerX(), -cr.centerY())
                soft_shadow(c, res, cr, 0.7 * pa, dy=sw * 0.02)
                c.drawRRect(skia.RRect.MakeRectXY(cr, sw * 0.05, sw * 0.05), paint((246, 246, 248), pa))
                c.drawCircle(cr.left() + sw * 0.1, cr.top() + ch * 0.25, sw * 0.04, paint(RED, pa))
                dtext(c, res, "!", cr.left() + sw * 0.1, cr.top() + ch * 0.25 + fs * 0.3, fs * 0.9, "uib",
                      paint((255, 255, 255), pa), 0.0, "center")
                tx = self.words[key]
                tsz = min(fs * 0.95, fit(tx, cw * 0.72, "uib"))
                dtext(c, res, tx, cr.left() + sw * 0.18, cr.top() + ch * 0.25 + tsz * 0.36, tsz, "uib",
                      paint((30, 30, 34), pa))
                self.rows(c, cr.left() + sw * 0.08, cr.top() + ch * 0.45, cw * 0.84, 2, pa, rgb=(196, 198, 204),
                          hh=sw * 0.025)
                c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(cr.left() + sw * 0.08, cr.bottom() - ch * 0.26,
                                                                     cr.right() - sw * 0.08, cr.bottom() - ch * 0.08),
                                                  ch * 0.09, ch * 0.09), paint(RED, pa))
                c.restore()
        if gone > 0:
            c.drawRect(s, paint((2, 2, 3), gone * a))
        c.restore()
        # glass and the bag
        c.drawRRect(sr, lin(s.left(), s.top(), s.right(), s.bottom(), [(255, 255, 255, int(26 * a)),
                                                                        (255, 255, 255, 0), (255, 255, 255, int(10 * a))]))
        if gone < 1.0:
            glow = paint((150, 220, 180), 0.10 * a * (1 - gone), blur=self.w * 0.15)
            glow.setBlendMode(skia.BlendMode.kPlus)
            c.drawRRect(sr, glow)
        dry_bag(c, res, bag, a, seed=5)


# ------------------------------------------------------------------ buoys
class Buoy(It):
    """A high-flyer marker buoy lying on the planks: a banded foam float, a pole, a red flag that snaps open at
    t_flag. (x, y) = the float's centre; ang = the pole's direction (degrees, 0 = right)."""
    z = 35

    def __init__(self, x, y, ang, bands, t_flag, L=1500.0, R=175.0, t_in=-5.0, t_out=None):
        super().__init__(t_in, t_out, None, True)
        self.x, self.y, self.ang, self.bands, self.t_flag, self.L, self.R = x, y, ang, bands, t_flag, L, R

    def tip(self):
        r = math.radians(self.ang)
        return self.x + math.cos(r) * self.L, self.y + math.sin(r) * self.L

    def bounds(self, res):
        tx, ty = self.tip()
        return skia.Rect.MakeLTRB(min(self.x, tx) - 1200, min(self.y, ty) - 1200, max(self.x, tx) + 1200,
                                  max(self.y, ty) + 1200)

    def cues(self):
        return [("slide", self.t_flag, 0.55, {})]

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.3)
        if a <= 0.01:
            return
        R, L = self.R, self.L
        c.save()
        c.translate(self.x, self.y)
        c.rotate(self.ang)
        body = skia.Path()                               # a spindle float: fat in the middle, tapered ends
        body.moveTo(-R * 2.9, 0)
        body.cubicTo(-R * 2.4, -R * 1.25, R * 2.4, -R * 1.25, R * 2.9, 0)
        body.cubicTo(R * 2.4, R * 1.25, -R * 2.4, R * 1.25, -R * 2.9, 0)
        body.close()
        # shadow
        c.save()
        c.translate(40, 70)
        c.drawPath(body, paint(SHADOW, 0.6 * a, blur=R * 0.4))
        c.drawLine(R * 2.4, 0, L, 0, paint(SHADOW, 0.5 * a, stroke=34, blur=14))
        c.restore()
        # the pole (a fibreglass rod), out through both ends of the float
        c.drawLine(-R * 3.9, 0, L, 0, paint((44, 44, 46), a, stroke=34.0))
        c.drawLine(-R * 3.9, -7, L, -7, paint((150, 150, 150), 0.4 * a, stroke=8.0))
        c.save()
        c.clipPath(body, skia.ClipOp.kIntersect, True)
        n = len(self.bands)
        for k, rgb in enumerate(self.bands):
            c.drawRect(skia.Rect.MakeLTRB(-R * 2.9 + k * R * 5.8 / n, -R * 1.2, -R * 2.9 + (k + 1) * R * 5.8 / n, R * 1.2),
                       paint(rgb, a))
        c.drawRect(skia.Rect.MakeLTRB(-R * 2.9, -R * 1.2, R * 2.9, R * 1.2),
                   lin(0, -R * 0.95, 0, R * 0.95, [(255, 255, 255, int(80 * a)), (0, 0, 0, 0), (0, 0, 0, int(140 * a))],
                       [0.0, 0.42, 1.0]))
        for k in range(1, n):                            # the paint lines between bands, a little worn
            xx = -R * 2.9 + k * R * 5.8 / n
            c.drawLine(xx, -R * 1.2, xx, R * 1.2, paint((20, 20, 20), 0.35 * a, stroke=8.0))
        c.restore()
        c.drawPath(body, paint((20, 20, 20), 0.5 * a, stroke=10.0))
        # the flag at the tip
        u = ease_out_back(ramp(t, self.t_flag, 0.35)) if t >= self.t_flag else 0.0
        fw, fh = 640.0 * max(0.12, u), 430.0
        ph = t * 7.0
        p = skia.Path()
        p.moveTo(L, 0)
        nseg = 10
        for i in range(nseg + 1):
            xx = L - fw * i / nseg
            p.lineTo(xx, -fh * 0.02 + math.sin(ph + i * 0.7) * 22 * (i / nseg) * u)
        for i in range(nseg, -1, -1):
            xx = L - fw * i / nseg
            p.lineTo(xx, -fh + math.sin(ph + i * 0.7 + 0.4) * 22 * (i / nseg) * u)
        p.close()
        c.save()
        c.translate(0, 0)
        c.drawPath(p, paint(SHADOW, 0.5 * a, blur=20.0))
        c.restore()
        c.drawPath(p, paint(RED if u > 0 else (150, 40, 30), a))
        c.drawPath(p, lin(L - fw, 0, L, 0, [(0, 0, 0, int(60 * a)), (255, 255, 255, int(30 * a)), (0, 0, 0, int(50 * a))]))
        if u > 0:
            k = bump(t, self.t_flag, 0.05, 0.6)
            if k > 0.01:
                gp = paint((255, 120, 90), 0.5 * k * a, blur=120.0)
                gp.setBlendMode(skia.BlendMode.kPlus)
                c.drawPath(p, gp)
        c.restore()


# ------------------------------------------------------------------ the frame's own bands
class Band(Item):
    """Bottom: from y down, the deck in deep shade (opaque: nothing behind the captions). Top: a soft shade (the
    player's icons)."""
    z = 95

    def __init__(self, y, top, soft=0.022):
        super().__init__(-5.0, None, None, False)
        self.y, self.top, self.soft = y, top, soft

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, Hh = size.width(), size.height()
        m = c.getTotalMatrix()
        c.save()
        c.resetMatrix()
        if self.top:
            y0, y1 = Hh * (self.y + self.soft / 2), Hh * (self.y - self.soft / 2)
            r = skia.Rect.MakeLTRB(0, 0, W, y0)
        else:
            y0, y1 = Hh * (self.y - self.soft / 2), Hh * (self.y + self.soft / 2)
            r = skia.Rect.MakeLTRB(0, y0, W, Hh)
        c.saveLayer(r, None)
        if not self.top:
            c.drawRect(r, paint(BG, 1.0))
            c.save()
            c.clipRect(r)
            c.setMatrix(m)
            deck_base(c, res, res.view)
            c.restore()
            c.drawRect(r, lin(0, y0, 0, Hh, [(3, 5, 8, 214), (3, 5, 8, 234), (2, 3, 5, 246)], [0.0, 0.3, 1.0]))
        else:
            c.drawRect(r, lin(0, 0, 0, y0, [(2, 4, 7, 190), (3, 5, 8, 100)]))
        mk = lin(0, y0, 0, y1, [(0, 0, 0, 0), (0, 0, 0, 255)])
        mk.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(skia.Rect.MakeLTRB(0, min(y0, y1), W, max(y0, y1)), mk)
        c.restore()
        c.restore()


class Disclaimer(Item):
    """The fixed lines just under the scene, all film long."""
    z = 97

    def __init__(self, lines, frac_y=0.684, size_frac=0.0150, gap=0.022):
        super().__init__(-5.0, None, None, False)
        self.lines, self.fy, self.fs, self.gap = lines, frac_y, size_frac, gap

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, Hh = size.width(), size.height()
        c.save()
        c.resetMatrix()
        fs = min([Hh * self.fs] + [fit(s, 0.76 * W, "note", 0.04) for s in self.lines])
        for i, s in enumerate(self.lines):
            x, y = 0.465 * W, Hh * (self.fy + i * self.gap)
            dtext(c, res, s, x, y, fs, "note", paint((0, 0, 0), 0.6, blur=fs * 0.25), 0.04, "center")
            dtext(c, res, s, x, y, fs, "note", paint((226, 226, 222), 0.95), 0.04, "center")
        c.restore()


# ------------------------------------------------------------------ the film
def build_film(doc):
    global DUR
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    DUR = dur
    BOARD.make()
    look = dict(board="charcoal.png", bg=BG, grade=(1.0, 1.0, 1.02), grain=0.02, glow=0.18, vignette=0.45,
                curve=0.14, dim=DIM)
    film = Film(dur, fps=30, look=look)
    kit.use_look("charcoal")
    film.fade_in, film.fade_out = 0.0, 0.0                       # the last frame IS the first frame
    film.room_tone = []
    add = film.add
    film._frames = []

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.40, zmax=1.6, radius=None, anchor="center"):
        zw, zh = (RIGHT_F - LEFT_F) * FW / (x1 - x0), (BOT_F - TOP_F) * FH / (y1 - y0)
        z = min(zmax, zw, zh) * k
        if anchor == "top":                                  # the box's top on the top margin (nothing above peeks in)
            y1 = y0 + (BOT_F - TOP_F) * FH / z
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
    t1_8 = W(1, "Eight")
    t2_am, t2_rep, t2_los, t2_inv, t2_20 = W(2, "Americans"), W(2, "reported"), W(2, "losing"), W(2, "investment"), \
        W(2, "twenty")
    t3_crime, t3_fbi, t3_rep, t3_cost, t3_more = W(3, "crime"), W(3, "FBI's"), W(3, "report"), W(3, "cost"), \
        W(3, "more")
    t4_log, t4_mil, t4_comp, t4_20, t4_loss = W(4, "logged"), W(4, "million"), W(4, "complaints"), W(4, "twenty"), \
        W(4, "losses")
    t5_inv, t5_fraud, t5_41 = W(5, "Investment"), W(5, "fraud"), W(5, "forty-one")
    t_whole = t4_comp + 0.15                                   # B2: the whole panel in frame (see the camera)
    t6_most, t6_7, t6_inv, t6_cry = W(6, "Most"), W(6, "seven"), W(6, "involved"), W(6, "crypto")
    t7_starts, t7_friend, t7_str, t7_on = W(7, "starts"), W(7, "friendly"), W(7, "stranger"), W(7, "online")
    t8_app, t8_shows, t8_big, t8_prof = W(8, "app"), W(8, "shows"), W(8, "big"), W(8, "profits")
    t9_wd, t9_ch, t9_fee, t9_then, t9_tax = W(9, "withdraw"), W(9, "charged"), W(9, "fee"), W(9, "Then"), \
        W(9, "taxes")
    t10_money, t10_gone = W(10, "money"), W(10, "gone")
    t11_red, t11_guar, t11_press = W(11, "Red"), W(11, "guaranteed"), W(11, "pressure")
    t12_pay, t12_gift = W(12, "payment"), W(12, "gift")
    t13_wd, t13_never, t13_yours = W(13, "withdraw"), W(13, "never"), W(13, "yours")
    t14_year, t14_trap, t14_took = W(14, "year"), W(14, "trap"), W(14, "took")

    board = Deck()
    film.items[film.items.index(film.board)] = board
    film.board = board
    clusters = {}

    # ============================================================ A HOOK (frame 0; lines 1-2; the loop)
    AX = X1 - HW + 60.0                                        # left edge of the type
    q_size = min(640.0, min(fit(s, 3380.0, "fig") for s in F.Q_TXT))
    QY = -3500.0
    QL = q_size * 1.0
    q_rows = [dict(text=s, dy=QY + k * QL, size=q_size, font="fig", kind="rope" if k == 1 else "bone", track=0.0)
              for k, s in enumerate(F.Q_TXT)]
    # $8.6 + BILLION on one baseline, scaled to the cluster's width
    k_unit, k_gap = 0.40, 0.07
    s_num = min(1250.0, 3380.0 / ((mw(F.HOOK_BIG, 1000, "fig") + k_unit * mw(F.HOOK_UNIT, 1000, "fig")) / 1000 + k_gap))
    s_unit = k_unit * s_num
    NUM_Y = QY + QL + 0.18 * q_size + s_num * 0.74 + 120.0
    w_num = mw(F.HOOK_BIG, s_num, "fig")
    KICK_Y = NUM_Y + 400.0
    kick_size = min(330.0, fit(F.HOOK_KICK, 3380.0, "labb", 0.03))
    DATE_Y = KICK_Y + 300.0
    add(Words(AX, 0.0, q_rows + [
        dict(text=F.HOOK_BIG, dy=NUM_Y, size=s_num, font="fig", kind="red", track=0.0, glow=0.5),
        dict(text=F.HOOK_UNIT, dy=NUM_Y, size=s_unit, font="fig", kind="bone", track=0.02, dx=w_num + k_gap * s_num),
        dict(text=F.HOOK_KICK, dy=KICK_Y, size=kick_size, font="labb", kind="bone", track=0.03),
        dict(text=F.HOOK_DATE, dy=DATE_Y, size=200.0, font="note", kind="mute", track=0.06, max_w=3380.0),
    ], w=3400.0))
    add(Flash(AX, NUM_Y, F.HOOK_BIG, s_num, (t1_8 - 0.03,)))
    # the hook trap, under the type
    TA_W, TA_D, TA_H = 2700.0, 820.0, 430.0
    TA_X, TA_Y = X1 - 120.0, DATE_Y + 300.0 + TA_D / 2
    rng = np.random.default_rng(17)
    pile = []
    for k in range(22):
        fx = 0.60 + 0.33 * rng.uniform(0, 1)
        fy = 0.22 + 0.62 * rng.uniform(0, 1)
        pile.append((fx, fy))
    pile.sort(key=lambda q: q[1])
    coin_times = [-5.0] * 16
    run_times = [t2_los - 0.1 + 0.11 * k for k in range(6)]
    trapA = Trap(TA_X, TA_Y, TA_W, TA_D, TA_H, coins=[(fx, fy, tt) for (fx, fy), tt in zip(pile, coin_times)] +
                 [(fx, fy, rt + 0.5, 1e9) for (fx, fy), rt in zip(pile[len(coin_times):], run_times)],
                 sparkle=(t1_8,))
    add(trapA)
    fxA, fyA = trapA.funnel()
    add(CoinRun((TA_X - TA_W / 2 - 1500.0, TA_Y - 150.0), (fxA, fyA), run_times, lift=420.0, dur=0.5))
    # the trap tag (2025) on the trap's right end
    tagA = Label(str(F.YEAR), TA_X + TA_W / 2 - 260.0, TA_Y + TA_D / 2 + TA_H + 170.0, 190.0, t2_20 - 0.05,
                 rgb=ROPE, text_rgb=(30, 24, 10), rot=4.0, font="sten")
    add(tagA)
    A_BOT = TA_Y + TA_D / 2 + TA_H + 330.0
    bA = (X1 - HW, QY - q_size * 0.78 - 60.0, X1 + HW, A_BOT)
    clusters["A"] = bA

    # ============================================================ B1 THE REPORT PAGE (line 3)
    B1_TOP = A_BOT + 1500.0
    h1 = min(260.0, fit(F.B1_HEAD, 3380.0, "labb", 0.04))
    B1_HEAD_Y = B1_TOP + h1 * 0.74
    PG_W = 2150.0
    pg_path = HERE / "assets" / "photos" / "P01_fbi_ic3_2025_report_p8_losses.jpg"
    pg_h = PG_W * Image.open(pg_path).height / Image.open(pg_path).width
    PG_X = X1 - HW + 110.0 + PG_W / 2
    PG_Y = B1_HEAD_Y + 420.0 + pg_h / 2
    ROW_FY = 462.0 / 1212.0                                     # the Investment row on the crop (read off the image)
    page = DocBag(pg_path, PG_X, PG_Y, PG_W, t_in=L(3) - 0.35, hl=(0.03, 0.965, ROW_FY, t3_cost - 0.05, 0.085))
    add(page)
    add(Words(AX, 0.0, [dict(text=F.B1_HEAD, dy=B1_HEAD_Y, size=h1, font="labb", kind="bone", track=0.04,
                             t=L(3) - 0.2)], w=3400.0))
    # right of the page: #1 / CRIME TYPE / BY LOSSES
    RX = PG_X + PG_W / 2 + 230.0
    r_w = X1 + HW - RX
    one_size = min(900.0, fit("#1", r_w, "fig"))
    rx_, ry_ = page.at(0.97, ROW_FY)
    ONE_Y = ry_ + one_size * 0.36
    tag_rows = F.B1_TAG.replace("#1 ", "").split(" BY ")
    tag_rows = [tag_rows[0], "BY " + tag_rows[1]]
    ts = min(260.0, min(fit(s, r_w, "labb", 0.03) for s in tag_rows))
    add(Words(RX, 0.0, [
        dict(text="#1", dy=ONE_Y, size=one_size, font="fig", kind="rope", track=0.0, t=t3_more - 0.1, ph=True,
             glow=0.4),
        dict(text=tag_rows[0], dy=ONE_Y + 120.0 + ts, size=ts, font="labb", kind="bone", track=0.03, t=t3_more - 0.05),
        dict(text=tag_rows[1], dy=ONE_Y + 120.0 + ts * 2.1, size=ts, font="labb", kind="bone", track=0.03,
             t=t3_more - 0.05),
    ], w=1500.0))
    add(Leader((RX - 60.0, ry_ - 40.0), (rx_ + 10.0, ry_ - 10.0), t3_more - 0.05))
    PG_BOT = PG_Y + pg_h / 2 + 130.0
    SRC1_Y = PG_BOT + 230.0
    add(Words(AX, 0.0, [
        dict(text=F.B1_SRC[0], dy=SRC1_Y, size=150.0, font="note", kind="mute", track=0.05, max_w=3380.0,
             t=L(3) - 0.2),
        dict(text=F.B1_SRC[1], dy=SRC1_Y + 190.0, size=150.0, font="note", kind="mute", track=0.05, max_w=3380.0,
             t=L(3) - 0.2),
    ], w=3400.0))
    bB1 = (X1 - HW, B1_TOP - 120.0, X1 + HW, SRC1_Y + 190.0 + 100.0)
    clusters["B1"] = bB1

    # ============================================================ B2 THE MESH (lines 4-6)
    # the panel stands at the right of the cluster; the three figures sit left of it, each beside a dimension line
    # that spans its share of the squares (crypto inside investment inside all losses)
    B2_TOP = bB1[3] + 1500.0
    h2 = min(250.0, fit(F.B2_HEAD, 3380.0, "labb", 0.04))
    B2_HEAD_Y = B2_TOP + h2 * 0.74
    CELL = 15.0
    PW_, PH_ = F.MESH_COLS * CELL, F.MESH_ROWS * CELL
    PX0 = X1 + HW - 60.0 - PW_
    key_rows = F.B2_KEY.split(" = ")
    key_rows = [key_rows[0], "= " + key_rows[1]]
    k_size = 210.0
    KEY_Y = B2_HEAD_Y + 400.0                                   # baseline of the key's first row
    PY0 = KEY_Y + k_size * 1.05 + 200.0
    t_fill0 = t4_20 - 0.15
    fills = [dict(n=F.SQ_TOTAL, rgb=(214, 208, 190), t0=t_fill0, t1=t_fill0 + 1.0, alpha=0.80),
             dict(n=F.SQ_INV, rgb=(214, 64, 48), t0=t5_inv - 0.05, t1=t5_41 - 0.05),
             dict(n=F.SQ_CRYPTO, rgb=(214, 64, 48), t0=t6_most - 0.05, t1=t6_7 - 0.05, hatch=GOLD)]
    panel = MeshPanel(PX0, PY0, F.MESH_COLS, F.MESH_ROWS, F.SQ_TOTAL, CELL, fills, t_in=L(4) - 0.4,
                      key=(1, 1, L(4) + 0.05))
    add(panel)
    rows_of = lambda n: n / F.MESH_COLS * CELL                                   # noqa: E731
    LAB_R = PX0 - 420.0                                        # the label column: AX .. LAB_R
    lab_w = LAB_R - AX
    n1 = min(500.0, min(fit(s_, lab_w, "fig") for s_ in (F.B2_TOTAL + "B", F.B2_CRYPTO)))
    n2 = min(580.0, fit(F.B2_PCT, lab_w, "fig"))
    l1 = min(240.0, min(fit(s_, lab_w, "labb", 0.03) for s_ in ("ALL LOSSES", F.B2_PCT_TXT, F.B2_CRYPTO_TXT)))
    sub_size = min(200.0, fit(F.B2_TOTAL_SUB, lab_w, "lab", 0.04))
    yc = PY0 + n1 * 0.74 + 20.0                                  # crypto: at the top, beside its band
    yi = PY0 + rows_of(F.SQ_INV) + 0.32 * n2                     # investment: its arm at the foot of its band
    yt = PY0 + PH_ - 90.0 - l1                                   # all losses: 'ALL LOSSES' on the panel's foot
    assert yc + 90.0 + l1 + 60.0 < yi - n2 * 0.74, ("crypto and investment labels collide", yc, yi)
    assert yi + 90.0 + l1 + 60.0 < yt - n1 * 0.74 - 170.0 - sub_size * 0.74, ("investment and total collide", yi, yt)
    assert PY0 < yc - n1 * 0.32 < PY0 + rows_of(F.SQ_CRYPTO)
    add(Words(AX, 0.0, [
        dict(text=F.B2_HEAD, dy=B2_HEAD_Y, size=h2, font="labb", kind="bone", track=0.04, t=t_whole + 0.05),
        dict(text=F.B2_CRYPTO, dy=yc, size=n1, font="fig", kind="gold", track=0.0, t=t6_7 - 0.03, ph=True, glow=0.35,
             ph_from=t6_most - 0.05),
        dict(text=F.B2_CRYPTO_TXT, dy=yc + 90.0 + l1, size=l1, font="labb", kind="bone", track=0.03,
             t=t6_inv - 0.05),
        dict(text=F.B2_PCT, dy=yi, size=n2, font="fig", kind="red", track=0.0, t=t5_41 - 0.03, ph=True, glow=0.4,
             ph_from=t5_inv - 0.05),
        dict(text=F.B2_PCT_TXT, dy=yi + 90.0 + l1, size=l1, font="labb", kind="bone", track=0.03, t=t5_inv - 0.03),
        dict(text=F.B2_TOTAL_SUB, dy=yt - n1 * 0.74 - 170.0, size=sub_size, font="lab", kind="bone", track=0.04,
             t=t4_comp + 0.17, ph=True, ph_from=t4_comp - 0.4),
        dict(text=F.B2_TOTAL + "B", dy=yt, size=n1, font="fig", kind="bone", track=0.0, t=t4_20 - 0.03, ph=True,
             glow=0.3, ph_from=t4_comp - 0.4),
        dict(text="ALL LOSSES", dy=yt + 90.0 + l1, size=l1, font="labb", kind="bone", track=0.03, t=t4_20 + 0.05),
    ], w=2000.0))

    class Dim(It):
        """A dimension line beside the panel: from y0 to y1 at x, ticks at both ends, an arm out to its label."""
        z = 70

        def __init__(self, x, y0, y1, arm_y, rgb, t_in, arm_to):
            super().__init__(t_in, None, None, False)
            self.x, self.y0, self.y1, self.arm_y, self.rgb, self.arm_to = x, y0, y1, arm_y, rgb, arm_to

        def bounds(self, res):
            return skia.Rect.MakeLTRB(self.arm_to - 200, self.y0 - 200, self.x + 300, self.y1 + 200)

        def draw(self, c, res, t):
            u = ease_out_cubic(ramp(t, self.t_in, 0.45))
            if u <= 0.01:
                return
            ye = self.y0 + (self.y1 - self.y0) * u
            p = paint(self.rgb, 0.95, stroke=16.0)
            sh_ = paint((2, 3, 5), 0.6, stroke=34.0, blur=12.0)
            for pp in (sh_, p):
                c.drawLine(self.x, self.y0, self.x, ye, pp)
                c.drawLine(self.x - 50, self.y0, self.x + 50, self.y0, pp)
                if u > 0.98:
                    c.drawLine(self.x - 50, self.y1, self.x + 50, self.y1, pp)
                if ye >= self.arm_y:
                    c.drawLine(self.x, self.arm_y, self.arm_to, self.arm_y, pp)

    add(Dim(PX0 - 90.0, PY0, PY0 + rows_of(F.SQ_CRYPTO), yc - n1 * 0.32, GOLD, t6_7 - 0.1, LAB_R + 60.0))
    add(Dim(PX0 - 200.0, PY0, PY0 + rows_of(F.SQ_INV), yi - n2 * 0.32, (236, 96, 78), t5_41 - 0.1, LAB_R + 60.0))
    add(Dim(PX0 - 310.0, PY0, PY0 + PH_, yt - n1 * 0.32, (226, 220, 204), t4_20 - 0.1, LAB_R + 60.0))
    # the key: one square outlined, its label above the panel
    KX = PX0 + 260.0
    add(Words(KX, 0.0, [dict(text=key_rows[0], dy=KEY_Y, size=k_size, font="labb", kind="rope", track=0.04,
                             t=L(4) + 0.05),
                        dict(text=key_rows[1], dy=KEY_Y + k_size * 1.05, size=k_size, font="labb", kind="rope",
                             track=0.04, t=L(4) + 0.05)], w=1600.0))
    add(Leader((KX - 70.0, KEY_Y + k_size * 0.6), (PX0 + 1.5 * CELL, PY0 + 1.5 * CELL - 30.0), L(4) + 0.1,
               width=7.0))
    SRC2_Y = PY0 + PH_ + 230.0
    add(Words(AX, 0.0, [dict(text=F.B2_SRC, dy=SRC2_Y, size=150.0, font="note", kind="mute",
                             track=0.05, max_w=3380.0, t=L(4) - 0.3)], w=3400.0))
    bB2 = (X1 - HW, B2_TOP - 120.0, X1 + HW, SRC2_Y + 100.0)
    clusters["B2"] = bB2

    # ============================================================ C THE PATTERN (lines 7-10), column 2, bottom
    CX = X2 - HW + 60.0
    C_TOP = bB2[1] - 200.0
    st_size = min(560.0, min(fit(s, 3380.0, "fig") for s in F.C_STRANGER + F.C_FEE_TXT + F.C_GONE + [F.C_PROFITS]))
    ST1, ST2 = C_TOP + st_size * 0.76, C_TOP + st_size * 0.76 + st_size * 1.02
    t7off, t8off, t9off = t8_big - 0.4, t9_fee - 0.4, L(10) - 0.05
    add(Words(CX, 0.0, [
        dict(text=F.C_STRANGER[0], dy=ST1, size=st_size, font="fig", kind="bone", track=0.0, t=t7_friend - 0.1,
             t_off=t7off),
        dict(text=F.C_STRANGER[1], dy=ST2, size=st_size, font="fig", kind="rope", track=0.0, t=t7_str - 0.08,
             t_off=t7off),
        dict(text=F.C_PROFITS, dy=ST1 + st_size * 0.5, size=st_size, font="fig", kind="green", track=0.0,
             t=t8_big - 0.08, t_off=t8off),
        dict(text=F.C_FEE_TXT[0], dy=ST1, size=st_size, font="fig", kind="bone", track=0.0, t=t9_fee - 0.08,
             t_off=t9off),
        dict(text=F.C_FEE_TXT[1], dy=ST2, size=st_size, font="fig", kind="rope", track=0.0, t=t9_tax - 0.1,
             t_off=t9off),
        dict(text=F.C_GONE[0], dy=ST1, size=st_size, font="fig", kind="bone", track=0.0, t=t10_money - 0.1),
        dict(text=F.C_GONE[1], dy=ST2, size=st_size, font="fig", kind="red", track=0.0, t=t10_gone - 0.08, glow=0.5),
    ], w=3400.0))
    SUBC_Y = ST2 + 330.0
    add(Words(CX, 0.0, [dict(text=F.C_STRANGER_SUB, dy=SUBC_Y, size=190.0, font="lab", kind="mute", track=0.05,
                             t=t7_on - 0.05, t_off=t7off, max_w=3380.0)], w=3400.0))
    PH_W = 1400.0
    PH_X = X2 + HW - 160.0 - PH_W / 2
    PH_Y = SUBC_Y + 380.0 + PH_W * 0.18 + PH_W * 2.05 / 2
    phone = Phone(PH_X, PH_Y, PH_W, dict(bub=[t7_starts - 0.05, t7_friend + 0.15, t7_on - 0.05], app=t8_app - 0.12,
                                         line=t8_prof + 0.1, tap=t9_wd - 0.02, fee=t9_fee - 0.05, tax=t9_tax - 0.05,
                                         gone=t10_gone - 0.1),
                  dict(title=F.C_APP_TITLE, profit=F.C_APP_PROFIT, withdraw=F.C_APP_WITHDRAW, fee=F.C_FEE_POP,
                       tax=F.C_TAX_POP), t_in=L(7) - 0.6)
    add(phone)
    # the second trap, left of the phone: coins hop from the phone into its funnel; FEE / TAXES clip onto its door
    TC_W, TC_D, TC_H = 1750.0, 900.0, 420.0
    TC_X = X2 - HW + 40.0 + TC_W / 2
    TC_Y = PH_Y - 300.0
    hop = [t8_shows - 0.05 + 0.16 * k for k in range(5)]
    rngc = np.random.default_rng(29)
    cpile = sorted([(0.64 + 0.28 * rngc.uniform(), 0.25 + 0.55 * rngc.uniform()) for _ in range(5)], key=lambda q: q[1])
    trapC = Trap(TC_X, TC_Y, TC_W, TC_D, TC_H, coins=[(fx, fy, ht + 0.45) for (fx, fy), ht in zip(cpile, hop)],
                 gone=t10_gone - 0.1, tags=[(F.C_FEE, t9_fee - 0.03, ROPE), (F.C_TAX, t9_tax - 0.03, ROPE)],
                 cell=110.0, t_in=L(7) - 0.6, coin_r=72.0)
    add(trapC)
    fxC, fyC = trapC.funnel()
    add(CoinRun((PH_X - PH_W * 0.2, PH_Y - PH_W * 0.3), (fxC, fyC), hop, r=72.0, lift=600.0))
    PH_BOT = PH_Y + PH_W * 2.05 / 2 + PH_W * 0.09
    CSRC_Y = PH_BOT + 260.0
    add(Words(CX, 0.0, [
        dict(text=F.C_ILLU, dy=CSRC_Y, size=150.0, font="note", kind="mute", track=0.05, max_w=3380.0, t=L(7) - 0.3),
        dict(text=F.C_SRC, dy=CSRC_Y + 190.0, size=150.0, font="note", kind="mute", track=0.05, max_w=3380.0,
             t=L(7) - 0.3),
    ], w=3400.0))
    bC = (X2 - HW, C_TOP - 120.0, X2 + HW, CSRC_Y + 190.0 + 100.0)
    clusters["C"] = bC

    # ============================================================ D RED FLAGS (lines 11-12), column 2, middle
    D_BOT = bC[1] - 1500.0
    d_head = 560.0
    rows_h = 1250.0
    D_TOP = D_BOT - (d_head + 250.0 + 3 * rows_h + 320.0)
    D_HEAD_Y = D_TOP + d_head * 0.76
    add(Words(CX, 0.0, [dict(text=F.D_HEAD, dy=D_HEAD_Y, size=d_head, font="sten", kind="red", track=0.04,
                             t=t11_red - 0.1, glow=0.3)], w=3400.0))
    flag_t = [t11_guar - 0.05, t11_press - 0.05, t12_pay - 0.05]
    bands = [[(250, 200, 50), (240, 82, 62), (250, 200, 50)], [(236, 236, 230), (40, 90, 190), (236, 236, 230)],
             [(244, 120, 40), (24, 24, 26), (244, 120, 40)]]
    fl_size = min(340.0, min(fit(s, 1900.0, "labb", 0.03) for pair in F.D_FLAGS for s in pair))
    for k in range(3):
        ry = D_HEAD_Y + 250.0 + k * rows_h + rows_h * 0.5
        bx = X2 - HW + 420.0
        add(Buoy(bx, ry + 220.0, -38.0, bands[k], flag_t[k], L=1000.0, R=150.0))
        lx = X2 - HW + 1500.0
        add(Words(lx, 0.0, [
            dict(text=F.D_FLAGS[k][0], dy=ry - 10.0, size=fl_size, font="labb", kind="bone", track=0.03, t=flag_t[k]),
            dict(text=F.D_FLAGS[k][1], dy=ry - 10.0 + fl_size * 1.05, size=fl_size, font="labb", kind="bone",
                 track=0.03, t=flag_t[k] + 0.05),
        ], w=2000.0))
    DSRC_Y = D_HEAD_Y + 250.0 + 3 * rows_h + 150.0
    add(Words(CX, 0.0, [dict(text=F.D_SRC, dy=DSRC_Y, size=150.0, font="note", kind="mute", track=0.05, max_w=3380.0,
                             t=L(11) - 0.3)], w=3400.0))
    bD = (X2 - HW, D_TOP - 120.0, X2 + HW, DSRC_Y + 100.0)
    clusters["D"] = bD

    # ============================================================ E THE LESSON (line 13), column 2, top
    e_size = min(760.0, min(fit(s, 3300.0, "sten", 0.02) for s in F.E_TXT))
    E_BOT0 = bD[1] - 1500.0
    E_TOP = E_BOT0 - (260.0 + 160.0 + e_size * 1.05 * 4) - (900.0 + 760.0 + 400.0 + 250.0)
    EH_Y = E_TOP + 200.0
    e_rows = [dict(text=F.E_HEAD, dy=EH_Y, size=200.0, font="labb", kind="rope", track=0.08, t=L(13) - 0.2)]
    e_t = [L(13) - 0.05, t13_wd - 0.1, t13_never - 0.15, t13_yours - 0.1]
    for k, s in enumerate(F.E_TXT):
        e_rows.append(dict(text=s, dy=EH_Y + 160.0 + e_size * 0.80 + k * e_size * 1.05, size=e_size, font="sten",
                           kind="paint", track=0.02, t=e_t[k]))
    add(Words(CX, 0.0, e_rows, w=3400.0))
    E_TXT_BOT = EH_Y + 160.0 + e_size * 0.80 + 3 * e_size * 1.05
    TE_W, TE_D, TE_H = 2300.0, 760.0, 400.0
    TE_X, TE_Y = X2 + 200.0, E_TXT_BOT + 900.0 + TE_D / 2
    add(Trap(TE_X, TE_Y, TE_W, TE_D, TE_H, cell=112.0, door_open=-5.0))
    E_BOT = TE_Y + TE_D / 2 + TE_H + 250.0
    bE = (X2 - HW, E_TOP - 120.0, X2 + HW, E_BOT)
    clusters["E"] = bE

    # ============================================================ the rope that ties the wharf together
    gx = (X1 + X2) / 2
    rope = [(TA_X + TA_W / 2 - 30.0, TA_Y + 120.0), (TA_X + TA_W / 2 + 500.0, TA_Y + 260.0),
            (gx - 200.0, TA_Y + 900.0), (gx + 150.0, bB1[1] + 1500.0), (gx - 250.0, bB1[3]),
            (gx + 200.0, bB2[1] + 1800.0), (gx - 100.0, TC_Y + 300.0), (TC_X - TC_W / 2 + 10.0, TC_Y + 100.0)]
    add(Rope(rope))
    rope2 = [(TC_X - TC_W / 2 + 40.0, TC_Y - TC_D / 2 + 20.0), (X2 - HW - 300.0, TC_Y - TC_D / 2 - 600.0),
             (X2 - HW - 380.0, bC[1] - 300.0), (X2 - HW - 250.0, bD[3] - 200.0)]
    for k in (2, 1, 0):
        ry = D_HEAD_Y + 250.0 + k * rows_h + rows_h * 0.5 + 220.0
        rope2 += [(X2 - HW - 160.0, ry + 260.0), (X2 - HW + 420.0 - 2.6 * 150.0 * 0.8, ry + 2.6 * 150.0 * 0.6)]
        if k:
            rope2 += [(X2 - HW - 200.0, ry - 200.0)]
    add(Rope(rope2, width=56.0))

    # the lamp pools: one per cluster, sized to it
    pools = [((b[0] + b[2]) / 2, (b[1] + b[3]) / 2, 0.60 * math.hypot(b[2] - b[0], b[3] - b[1]))
             for b in clusters.values()]
    add(Pools(pools))

    # ============================================================ camera
    frame(0.0, *bA, rot=-0.12, light=(X1, (bA[1] + bA[3]) / 2))
    frame(E(1) + 0.05, *sh(bA, 0.0, 25.0), rot=-0.08, k=1.01, light=(X1, (bA[1] + bA[3]) / 2))
    # line 2: down onto the trap and its tag
    frame(t2_rep, *sh(bA, 0.0, 60.0), rot=0.05, k=1.03, light=(TA_X, TA_Y))
    frame(E(2) + 0.05, *sh(bA, 0.0, 90.0), rot=0.03, k=1.045, light=(TA_X, TA_Y))
    # line 3: down the rope to the page, then in on the highlighted row
    frame(L(3) + 0.25, *bB1, rot=-0.06, light=(PG_X, PG_Y))
    rr = page.at(0.5, ROW_FY)
    bB1z = (X1 - HW, rr[1] - 1500.0, X1 + HW, rr[1] + 1400.0)
    frame(t3_cost + 0.1, *bB1z, rot=0.04, light=(X1, rr[1]))
    frame(E(3) + 0.1, *sh(bB1z, 0.0, 25.0), rot=0.02, k=1.02, light=(X1, rr[1]))
    # line 4: onto one square, then the whole panel as it fills; lines 5-6: up to the top of the panel
    sq = (PX0 - 330.0, KEY_Y - k_size * 0.74 - 140.0, KX + mw(key_rows[1], k_size, "labb", 0.04) + 200.0,
          PY0 + 520.0)
    assert t_whole < t4_20 - 0.3, (t_whole, t4_20)
    frame(L(4) + 0.2, *sq, rot=-0.05, light=(PX0 + 400.0, PY0), zmax=2.4)
    frame(max(L(4) + 0.45, t_whole - 0.6), *sh(sq, 15.0, 10.0), rot=-0.03, k=1.02, light=(PX0 + 400.0, PY0), zmax=2.4)
    frame(t_whole, *bB2, rot=0.04, light=(X1, (bB2[1] + bB2[3]) / 2))
    frame(E(4) + 0.1, *sh(bB2, 0.0, 25.0), rot=0.02, k=1.01, light=(X1, (bB2[1] + bB2[3]) / 2))
    bB2t = bB2
    frame(L(5) + 0.3, *bB2t, rot=-0.04, light=(X1, (bB2t[1] + bB2t[3]) / 2))
    frame(E(5) + 0.1, *sh(bB2t, 0.0, 25.0), rot=-0.02, k=1.015, light=(X1, (bB2t[1] + bB2t[3]) / 2))
    frame(E(6) + 0.05, *sh(bB2t, 0.0, 45.0), rot=0.03, k=1.03, light=(X1, (bB2t[1] + bB2t[3]) / 2))
    # C: whip right to the phone and its trap
    frame(L(7) + 0.3, *bC, rot=0.05, light=(X2, (bC[1] + bC[3]) / 2))
    frame(E(7) + 0.05, *sh(bC, 0.0, 25.0), rot=0.03, k=1.02, light=(X2, (bC[1] + bC[3]) / 2))
    frame(E(8) + 0.05, *sh(bC, 0.0, 40.0), rot=-0.02, k=1.03, light=(X2, (bC[1] + bC[3]) / 2))
    bC9 = (X2 - HW, C_TOP - 120.0, X2 + HW, PH_Y + PH_W * 0.75)
    frame(t9_fee + 0.1, *bC9, rot=-0.04, light=(PH_X - 400.0, PH_Y - 400.0))
    frame(E(9) + 0.05, *sh(bC9, 0.0, 25.0), rot=-0.02, k=1.02, light=(PH_X - 400.0, PH_Y - 400.0))
    frame(E(10) + 0.05, *sh(bC, 0.0, 30.0), rot=0.02, k=1.0, light=(X2, (bC[1] + bC[3]) / 2))
    # D, E
    frame(L(11) + 0.35, *bD, rot=0.05, light=(X2, (bD[1] + bD[3]) / 2))
    frame(E(12) + 0.05, *sh(bD, 0.0, 40.0), rot=0.02, k=1.03, light=(X2, (bD[1] + bD[3]) / 2))
    frame(L(13) + 0.3, *bE, rot=-0.05, light=(X2, (bE[1] + bE[3]) / 2))
    frame(E(13) + 0.05, *sh(bE, 0.0, 25.0), rot=-0.03, k=1.02, light=(X2, (bE[1] + bE[3]) / 2))
    # the pull-back over the whole wharf, then back into A as '... that trap took' ends
    wide = (X1 - HW - 300.0, min(bA[1], bE[1]) - 300.0, X2 + HW + 300.0, max(bB2[3], bC[3]) + 300.0)
    t_wide = L(14) + 0.55
    frame(t_wide, *wide, rot=0.0, light=((wide[0] + wide[2]) / 2, (wide[1] + wide[3]) / 2), strength=0.10,
          radius=20000.0)
    t_A = max(E(14) + 0.15, t_wide + 0.9)
    frame(t_A, *bA, rot=-0.12, light=(X1, (bA[1] + bA[3]) / 2))
    t_reset = t_wide - 0.25                                     # frame 0 again: the line-2 coins and the tag go
    trapA.coins = [cn if len(cn) == 3 else (cn[0], cn[1], cn[2], t_reset) for cn in trapA.coins]
    tagA.t_out = t_reset

    def wob(t):
        hx = 7 * math.sin(t * 0.83 + 1.3) + 4 * math.sin(t * 1.71 + 0.2) + 2.5 * math.sin(t * 3.3)
        hy = 6 * math.sin(t * 0.67 + 2.1) + 3.5 * math.sin(t * 1.93 + 1.1) + 2 * math.sin(t * 2.9 + 0.5)
        hr = 0.12 * math.sin(t * 0.51 + 0.4) + 0.05 * math.sin(t * 1.37)
        return hx, hy, hr
    k0 = [k for k in film.cam_keys if k[0] == 0.0][0]
    w0 = wob(0.0)
    n0 = int(math.ceil((dur - 0.5) * 30))
    hold = [m / 30 for m in range(n0, int(math.floor(dur * 30)) + 1)] + [dur]
    assert L(14) + 0.3 < t_A < hold[0] - 0.15, ("no room for the loop", L(14), t_A, hold[0])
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

    add(Grade(pools))
    add(Band(0.652, False))
    add(Band(0.058, True, soft=0.016))
    add(Disclaimer([F.SOURCES_TXT, F.DISCLAIMER_TXT]))

    # ============================================================ sound
    film.cue("impact", t1_8 - 0.02, 0.08)
    film.cue("impact", t4_20 - 0.02, 0.05)
    film.cue("impact", t5_41 - 0.02, 0.06)
    film.cue("shimmer", t6_7 - 0.05, 0.06)
    film.cue("boom", t10_gone - 0.1, 0.10)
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
        if x["type"] in ("slide", "tick", "pencil", "ticks", "marker", "click", "stamp", "drop", "pop"):
            g = min(g, 0.12)
        if x["type"] not in ("whoosh", "boom", "riser") and any(-0.15 <= x["t"] - s0 <= 0.3 for s0 in starts if s0 > 0.5):
            g = min(g, 0.06)
        if x["type"] in ("slide", "tick", "pencil", "click", "shimmer", "ticks", "marker", "pop", "drop", "snip") and \
                any(a_ - 0.05 <= x["t"] <= b_ for a_, b_ in spans):
            g = min(g, 0.05)
        film.sfx.append(dict(x, gain=round(g, 3)))
    film._hits_sound = dict(hook=t1_8, coins_a=[rt + 0.5 for rt in run_times], tag=t2_20, page=L(3) - 0.35,
                            hl=t3_cost, one=t3_more, fill=(t_fill0, t_fill0 + 1.0), inv=(t5_inv, t5_41),
                            crypto=(t6_most, t6_7), bubbles=phone.T["bub"], app=t8_app, coins_c=[h + 0.45 for h in hop],
                            tap=t9_wd, fee=t9_fee, tax=t9_tax, gone=t10_gone, flags=flag_t, lesson=e_t,
                            wide=t_wide, t_A=t_A)
    film._clusters = clusters
    film._hits = dict(t0=0.0, l1=E(1) - 0.1, l2=E(2) - 0.05, l3=E(3) - 0.05, l4=E(4) - 0.05, l5=E(5) - 0.05,
                      l6=E(6) - 0.05, l7=E(7) - 0.05, l8=E(8) - 0.05, l9=E(9) - 0.05, l10=E(10) - 0.05,
                      l11=E(11) - 0.05, l12=E(12) - 0.05, l13=E(13) - 0.05, wide=t_wide, loop=t_A, end=dur - 0.03)
    film._timing_report = T.report()
    return film
