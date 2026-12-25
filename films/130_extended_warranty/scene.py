"""130 ARE EXTENDED WARRANTIES WORTH IT? WHY STORES PUSH THEM.  Vertical Short (1080x1920) on this film's own world,
THE FORTUNE TELLER'S TABLE (make_board.py textures): a long table at a night fair, seen from above, under a plum
crushed-velvet cloth with gold-thread stars, lit by pillar candles and by a crystal ball.

  THE IDEA    the crystal ball is FEAR: the seller's look into your future. At frame 0 it glows violet over a hazy
              vision of a TV (the one real photo) with UP TO 73% inside it: who keeps the profit? A spread of 100
              little TV cards shows the risk at TRUE SCALE: 5 turn over cracked (real), 3 more are ringed (5-8 %);
              then the ball rolls across the table onto the spread and lights 8 more violet: FELT LIKE 13 %. Inside
              the ball the small crack becomes a huge one, and on "fear" the ball says FEAR. The rest of the table
              holds the money: the warranty's price ticket (most of it the store's), two manila price tags
              (Consumer Reports), two warranty cards that overlap (FTC), a tin REPAIR FUND, a plain card, the fair
              exception. Gold thread stitches the way from one cluster to the next, round the table, back to the ball,
              which rolls home for the loop.
  THE TYPE    Rye (sign-painter headings), Alfa Slab One (figures), Antonio Bold / SemiBold (labels, notes). Candle
              cream and gold = type and the profit, violet = fear, red = real breakage. Every figure from facts.py;
              a placeholder until the word is spoken, then the figure lands whole.
  Layout (x: XL / XR columns, y: rows R0..R4, y down). The clusters make one loop round the table:
      R0  FUND (10)   | FTC (9)
      R1  CARD (11)   | CR (8)
      R2  FAIR (12)   | M (7)
      R3  A (1, 13)   | G (4, 5, 6)      the ball rolls A -> G in line 5 and home again in line 13
      R4  S (2)       | Q (3)
Camera: A -> S -> Q -> G -> M -> CR -> FTC -> FUND -> CARD -> FAIR -> (pull back over the table as the ball rolls
home) -> A = the frame-0 key; the last 0.6 s hold it frame by frame. Everything that moves all film long (candles,
the mist in the ball) runs a whole number of cycles. World units are 4K px at zoom 1; a vertical frame at zoom z
shows 3840/z x 6827/z. Resting frames keep lettering between 8 % and 64 % of the height and 6 % and 86.5 % of the
width; Band redraws the velvet below 65.5 % and a dark fade above 6.1 % (captions, the fixed line, the player's icons).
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
BG = (16, 4, 14)
DIM = (8, 2, 8)
CREAM = (248, 236, 210)
CARD = (243, 232, 208)
CARD_D = (214, 198, 166)
INK = (40, 26, 34)
INK_M = (112, 92, 98)
GOLD = (240, 192, 88)
GOLD_L = (255, 236, 170)
GOLD_D = (168, 116, 36)
GOLD_INK = (140, 92, 16)
VIOLET = (176, 112, 255)
VIOLET_L = (222, 196, 255)
VIOLET_D = (84, 40, 150)
RED = (236, 72, 60)
RED_L = (255, 128, 110)
RED_INK = (184, 30, 30)
MUTE = (206, 180, 204)
NAVY = (30, 22, 52)
TEAL = (30, 64, 70)
WAX = (240, 226, 196)
FLAME = (255, 214, 140)

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.08, 0.64        # a framed box sits between 8 % and 64 % of the height
LEFT_F, RIGHT_F = 0.06, 0.865    # ... and between 6 % and 86.5 % of the width

# ------------------------------------------------------------------ geography (world px, y down)
XL, XR = -2300.0, 2300.0
R0, R1, R2, R3, R4 = 0.0, 7600.0, 15200.0, 22800.0, 30400.0
TA, TS, TQ, TG, TM, TC, TF, TU, TK, TR = R3, R4, R4, R3, R2, R1, R0, R0, R1, R2   # tops of the clusters
BR = 1000.0                                          # the crystal ball's radius
BALL_A = (XL, TA + 2100.0)                           # on its stand (A)
BALL_G = (XR, TG + 1250.0)                           # parked over the spread (G)
CW, CH, GX, GY = 262.0, 200.0, 36.0, 36.0           # the spread: card w / h, gaps
GRID_W, GRID_H = 10 * CW + 9 * GX, 10 * CH + 9 * GY
GRID_X0, GRID_Y0 = XR - GRID_W / 2, TG + 2350.0


# ------------------------------------------------------------------ helpers (as in films 120-129)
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


def mix(a, b, k):
    return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))


def tinted(rgb_mul, add=(0, 0, 0), a=1.0):
    p = skia.Paint(AntiAlias=True)
    r, g, b = (v / 255.0 for v in rgb_mul)
    p.setColorFilter(skia.ColorFilters.Matrix([r, 0, 0, 0, add[0] / 255, 0, g, 0, 0, add[1] / 255,
                                               0, 0, b, 0, add[2] / 255, 0, 0, 0, a, 0]))
    return p


def rrect(x0, y0, x1, y1, r):
    return skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y1), r, r)


def loop_sin(t, dur, cycles, ph=0.0):
    """A sine that runs a whole number of cycles over the film (so the last frame matches the first)."""
    return math.sin(2 * math.pi * cycles * t / dur + ph)


def add_glow(c, x, y, r, rgb, a):
    """Additive pool of light (candles, the ball)."""
    if a <= 0.005:
        return
    p = rad(x, y, r, [(rgb[0], rgb[1], rgb[2], int(255 * min(1.0, a))), (rgb[0], rgb[1], rgb[2], int(110 * min(1.0, a))),
                      (rgb[0], rgb[1], rgb[2], 0)], [0.0, 0.35, 1.0])
    p.setBlendMode(skia.BlendMode.kScreen)
    c.drawCircle(x, y, r, p)


def card_base(c, res, x0, y0, x1, y1, a=1.0, paper=CARD, border=GOLD_D, r=46, shadow=0.55, bw=14, inset=60):
    """A fortune card / ticket of cream card stock lying on the velvet: soft shadow, fibre, a gold inner border."""
    if a <= 0.01:
        return
    w = x1 - x0
    if shadow:
        c.drawRRect(rrect(x0 + 0.02 * w + 20, y0 + 50, x1 + 0.02 * w + 20, y1 + 50, r), paint((0, 0, 0), shadow * a, blur=48))
    c.drawRRect(rrect(x0, y0, x1, y1, r), paint(paper, a))
    c.save(); c.clipRRect(rrect(x0, y0, x1, y1, r), True)
    pp = skia.Paint(AntiAlias=True)
    pp.setAlphaf(0.6 * a)
    tile_rect(c, tex(res, "card", 512), skia.Rect.MakeLTRB(x0, y0, x1, y1), BOARD.CARD_W, x0, y0, pp)
    c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), lin(x0, y0, x1, y1, [(255, 255, 255, 26), (0, 0, 0, 0), (60, 30, 20, 30)]))
    c.restore()
    if border:
        c.drawRRect(rrect(x0 + inset, y0 + inset, x1 - inset, y1 - inset, max(4, r - inset * 0.6)), paint(border, 0.9 * a, stroke=bw))


def grey_rows(c, x0, x1, y0, n, pitch, a=1.0, rgb=(150, 132, 128), h=58, seed=1, ticks=False):
    """Body copy as grey rows (rule 3), optionally with a check box in front of each."""
    rng = np.random.default_rng(seed)
    for i in range(n):
        y = y0 + i * pitch
        xs = x0
        if ticks:
            c.drawRRect(rrect(x0, y - h * 0.9, x0 + h * 1.6, y + h * 0.7, 10), paint(rgb, 0.9 * a, stroke=10))
            pth = skia.Path()
            pth.moveTo(x0 + h * 0.3, y - h * 0.15); pth.lineTo(x0 + h * 0.7, y + h * 0.35); pth.lineTo(x0 + h * 1.4, y - h * 0.8)
            c.drawPath(pth, paint(rgb, a, stroke=16))
            xs = x0 + h * 2.4
        L = (x1 - xs) * float(rng.uniform(0.62, 0.98))
        c.drawRRect(rrect(xs, y - h / 2, xs + L, y + h / 2, h / 2), paint(rgb, 0.55 * a))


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
    """Type. Light styles on the velvet ('cream', 'gold', 'violet', 'red', 'mute': a dark halo and a little glow) or
    ink on card ('ink', 'inkred', 'inkgold', 'navy'). Rises in at t_in. A figure may wait in a placeholder (a dashed
    box with three dots) from t_in until t_land, when it lands whole with a small pop and a flash; it never shows any
    other number. parent: an item whose pose (dx, dy, alpha) the label follows."""
    z = 70
    RGB = {"cream": CREAM, "gold": GOLD, "violet": VIOLET_L, "red": RED_L, "mute": MUTE,
           "ink": INK, "inkred": RED_INK, "inkgold": GOLD_INK, "navy": NAVY, "inkmute": INK_M}
    LIGHT = {"gold": GOLD_L, "violet": (250, 240, 255), "red": (255, 210, 200), "cream": (255, 252, 240), "mute": MUTE}

    def __init__(self, text, x, y, size, font="noteb", style="cream", rgb=None, t_in=-5.0, align="center", track=0.02,
                 t_land=None, max_w=None, sound=None, t_out=None, rise=True, glow=None):
        super().__init__(t_in, t_out, None, True)
        self.text, self.x, self.y, self.size, self.font, self.style = text, x, y, size, font, style
        self.rgb = rgb or self.RGB[style]
        self.align, self.track, self.t_land, self.max_w, self.sound, self.rise = align, track, t_land, max_w, sound, rise
        self.glow = glow
        self.parent = None
        self.shine = None                                   # a time: a bright glint sweeps across the type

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
        desc = 0.22 if any(ch in self.text for ch in "gjpqy,()") else 0.04
        return x0, self.y - cap_h(res, self.font, s) * (1.1 if any(ch in self.text for ch in "$?\u201c\"'\u00bc") else 1.0), x0 + w, self.y + s * desc

    def bounds(self, res):
        x0, y0, x1, y1 = self.box(res)
        return skia.Rect.MakeLTRB(x0 - 900, y0 - 900, x1 + 900, y1 + 1200)

    def cues(self):
        out = []
        if self.t_land is not None and self.t_land > 0:
            out.append((self.sound or "pop", self.t_land, 0.2, {}))
        elif self.sound and self.t_in > 0:
            out.append((self.sound, self.t_in, 0.1, {}))
        return out

    def light(self):
        return self.style in ("cream", "gold", "violet", "red", "mute")

    def ink(self, c, res, x, y, s, a):
        st, f, tr, al = self.style, self.font, self.track, self.align
        if self.light():
            dtext(c, res, self.text, x, y, s, f, paint((8, 0, 8), 0.85 * a, blur=s * 0.16), tr, al)
            g = self.glow if self.glow is not None else (0.4 if st in ("gold", "violet", "red") else 0.0)
            if g > 0:
                dtext(c, res, self.text, x, y, s, f, paint(self.rgb, g * a, blur=s * 0.1), tr, al)
            ch = cap_h(res, f, s)
            p = lin(0, y - ch, 0, y, [self.LIGHT[st], self.rgb, self.rgb], [0.0, 0.55, 1.0])
            p.setAlphaf(a)
            dtext(c, res, self.text, x, y, s, f, p, tr, al)
        else:                                            # ink on card: a hint of soak, no halo
            dtext(c, res, self.text, x, y, s, f, paint(self.rgb, 0.16 * a, blur=s * 0.012), tr, al)
            dtext(c, res, self.text, x, y, s, f, paint(self.rgb, 0.96 * a), tr, al)

    def draw(self, c, res, t):
        a = self.fade(t)
        dx = dy0 = 0.0
        if self.parent is not None:
            pdx, pdy, pa = self.parent.pose(t)
            dx, dy0, a = pdx, pdy, a * pa
        if a <= 0.01:
            return
        s = self.sz(res)
        dy = 0.0
        if self.t_in > 0 and self.t_land is None:
            u = (t - self.t_in) / 0.3
            if u < 0:
                return
            if u < 1:
                a *= max(0.0, u)
                if self.rise:
                    dy = 0.08 * s * (1 - ease_out_cubic(max(0.0, u)))
        c.save()
        c.translate(dx, dy0)
        if self.t_land is not None and t < self.t_land:
            x0, y0, x1, y1 = self.box(res)
            if self.t_in > 0:
                a *= min(1.0, max(0.0, (t - self.t_in) / 0.3))
            if a > 0.01:
                ch = y1 - y0
                mrgb = (196, 170, 200) if self.light() else (150, 132, 124)
                p = paint(mrgb, 0.7 * a, stroke=max(8.0, s * 0.025))
                p.setPathEffect(skia.DashPathEffect.Make([s * 0.12, s * 0.08], 0))
                c.drawRRect(rrect(x0, y0 - ch * 0.08, x1, y1 + ch * 0.04, s * 0.1), p)
                cy = (y0 + y1) / 2
                for k in (-1, 0, 1):
                    c.drawCircle((x0 + x1) / 2 + k * s * 0.22, cy, s * 0.045, paint(mrgb, 0.85 * a))
            c.restore()
            return
        sc, flash = 1.0, 0.0
        if self.t_land is not None and t < self.t_land + 0.25:
            u = (t - self.t_land) / 0.25
            sc = 1.12 - 0.12 * ease_out_cubic(u)
            flash = 1 - u
        if sc != 1.0:
            x0, y0, x1, y1 = self.box(res)
            cx_, cy_ = (x0 + x1) / 2, (y0 + y1) / 2
            c.translate(cx_, cy_); c.scale(sc, sc); c.translate(-cx_, -cy_)
        y = self.y + dy
        self.ink(c, res, self.x, y, s, a)
        if self.shine is not None and self.shine <= t < self.shine + 0.7:
            u = (t - self.shine) / 0.7
            x0, y0, x1, y1 = self.box(res)
            xs = x0 - 600 + (x1 - x0 + 1200) * ease_in_out(u)
            sp = lin(xs - 420, y0, xs + 420, y1, [(255, 250, 230, 0), (255, 252, 240, int(230 * a)), (255, 250, 230, 0)])
            dtext(c, res, self.text, self.x, y, s, self.font, sp, self.track, self.align)
        if flash > 0:
            fr = (255, 255, 255) if self.light() else self.rgb
            dtext(c, res, self.text, self.x, y, s, self.font, paint(fr, 0.4 * flash * a, blur=s * 0.08), self.track, self.align)
        c.restore()


# ------------------------------------------------------------------ the table
class Velvet(Board):
    """The cloth: plum crushed velvet with sparse gold-thread stars (two tiles, drawImageRect)."""
    z = -100

    def __init__(self):
        super().__init__("velvet.png", BOARD.VELVET_W)

    def draw(self, c, res, t):
        c.drawRect(res.view, paint(BG, 1.0))
        tile_rect(c, tex(res, "velvet", 1024), res.view, BOARD.VELVET_W)
        p = skia.Paint(AntiAlias=True)
        p.setAlphaf(0.62)
        tile_rect(c, tex(res, "stars", 2048), res.view, BOARD.STARS_W, 900, 1300, p)


class Candle(It):
    """A pillar candle seen from above: a warm pool of light on the velvet, the wax top with its melt pool, the wick
    and a small flickering flame (whole cycles over the film)."""
    z = -60

    def __init__(self, x, y, r, dur, ph, pool=2300.0):
        super().__init__(-5.0, None, None, False)
        self.x, self.y, self.r, self.dur, self.ph, self.pool = x, y, r, dur, ph, pool

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.pool, self.y - self.pool, self.x + self.pool, self.y + self.pool)

    def flick(self, t):
        return 0.82 + 0.1 * loop_sin(t, self.dur, 23, self.ph) + 0.06 * loop_sin(t, self.dur, 61, 2 * self.ph) \
            + 0.04 * loop_sin(t, self.dur, 137, 3 * self.ph)

    def draw(self, c, res, t):
        """Seen from above and a little in front (like the ball's stand): a short pillar, its lit top, the flame."""
        x, y, r = self.x, self.y, self.r
        k = self.flick(t)
        add_glow(c, x, y, self.pool, (255, 160, 80), 0.3 * k)
        bh, er = r * 1.25, r * 0.36                                # body height, ellipse half-height
        c.drawOval(skia.Rect.MakeLTRB(x - r * 0.9, y + bh - er * 0.6, x + r * 1.5, y + bh + er * 1.6), paint((0, 0, 0), 0.6, blur=r * 0.3))
        body = skia.Path()
        body.moveTo(x - r, y); body.lineTo(x - r, y + bh)
        body.arcTo(skia.Rect.MakeLTRB(x - r, y + bh - er, x + r, y + bh + er), 180, -180, False)
        body.lineTo(x + r, y); body.close()
        c.drawPath(body, lin(x - r, 0, x + r, 0, [(150, 120, 90), (246, 228, 196), (255, 240, 214), (190, 160, 120), (110, 84, 60)],
                             [0.0, 0.3, 0.45, 0.75, 1.0]))
        c.drawPath(body, lin(0, y, 0, y + bh, [(255, 190, 110, 70), (0, 0, 0, 0), (0, 0, 0, 90)], [0.0, 0.4, 1.0]))
        for dx_, ln in ((-0.55, 0.5), (0.15, 0.35), (0.62, 0.6)):  # wax drips
            c.drawRRect(rrect(x + dx_ * r - r * 0.07, y, x + dx_ * r + r * 0.07, y + ln * bh, r * 0.07), paint((255, 244, 222), 0.55))
        top = skia.Rect.MakeLTRB(x - r, y - er, x + r, y + er)
        c.drawOval(top, rad(x, y, r, [(255, 222, 160), (250, 214, 160), (236, 210, 170)], [0.0, 0.6, 1.0]))
        c.drawOval(top, paint((255, 246, 226), 0.8, stroke=r * 0.06))
        c.drawCircle(x, y, r * 0.05, paint((40, 26, 20), 1.0))
        sway = 0.08 * loop_sin(t, self.dur, 31, self.ph)
        fl = r * 1.35 * (0.9 + 0.12 * k)
        fw = r * 0.26
        pth = skia.Path()
        pth.moveTo(x, y + fw * 0.4)
        pth.cubicTo(x + fw * 1.3, y - fl * 0.1, x + fw * (0.5 + sway * 4), y - fl * 0.65, x + fl * sway, y - fl)
        pth.cubicTo(x - fw * (0.5 - sway * 4), y - fl * 0.65, x - fw * 1.3, y - fl * 0.1, x, y + fw * 0.4)
        add_glow(c, x, y - fl * 0.45, r * 2.6, (255, 180, 100), 0.85 * k)
        c.drawPath(pth, paint((255, 140, 50), 0.7, blur=fw * 0.8))
        c.drawPath(pth, lin(x, y + fw * 0.4, x, y - fl, [(120, 160, 255, 200), (255, 255, 245), FLAME, (255, 130, 40, 160)], [0.0, 0.12, 0.5, 1.0]))
        c.drawOval(skia.Rect.MakeLTRB(x - fw * 0.35, y - fl * 0.55, x + fw * 0.35, y - fl * 0.1), paint((255, 255, 250), 0.9, blur=fw * 0.15))


class Thread(It):
    """Gold-thread embroidery stitched across the velvet between two clusters, drawn on over `dur` from t_in, with a
    small knot at each end."""
    z = -50

    def __init__(self, pts, t_in, dur=0.6):
        super().__init__(t_in, None, None, False)
        self.pts, self.dur = pts, dur
        p = skia.Path()
        p.moveTo(*pts[0])
        if len(pts) == 3:
            p.quadTo(*pts[1], *pts[2])
        else:
            for q in pts[1:]:
                p.lineTo(*q)
        self.path = p
        self.len = skia.PathMeasure(p, False).getLength()

    def bounds(self, res):
        r = self.path.computeTightBounds()
        return skia.Rect.MakeLTRB(r.left() - 200, r.top() - 200, r.right() + 200, r.bottom() + 200)

    def draw(self, c, res, t):
        u = 1.0 if self.t_in <= 0 else ease_in_out(ramp(t, self.t_in, self.dur))
        if u <= 0:
            return
        pm = skia.PathMeasure(self.path, False)
        seg = skia.Path()
        pm.getSegment(0, self.len * u, seg, True)
        for dxy, rgb, a, w in (((14, 18), (20, 6, 16), 0.8, 30), ((0, 0), GOLD_D, 1.0, 26), ((-3, -4), GOLD, 1.0, 14)):
            p = paint(rgb, a, stroke=w)
            p.setStrokeCap(skia.Paint.kRound_Cap)
            p.setPathEffect(skia.DashPathEffect.Make([95.0, 55.0], 0))
            c.save(); c.translate(*dxy); c.drawPath(seg, p); c.restore()
        for (x, y), show in ((self.pts[0], True), (self.pts[-1], u >= 0.999)):
            if show:
                c.drawCircle(x + 10, y + 14, 46, paint((0, 0, 0), 0.6, blur=12))
                c.drawCircle(x, y, 42, rad(x - 14, y - 14, 60, [GOLD_L, GOLD, GOLD_D]))


# ------------------------------------------------------------------ the crystal ball
def cracked_tv(c, x, y, w, a, rgb=VIOLET_L, crack=1.0, seed=3):
    """A TV front (screen + bezel) with a crack spreading from one point: the ball's vision of the future."""
    h = w * 0.62
    c.drawRRect(rrect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, w * 0.05), paint(rgb, 0.55 * a, stroke=w * 0.035))
    c.drawRRect(rrect(x - w * 0.44, y - h * 0.4, x + w * 0.44, y + h * 0.4, w * 0.02), paint((10, 4, 20), 0.55 * a))
    c.drawLine(x - w * 0.12, y + h / 2, x - w * 0.2, y + h * 0.66, paint(rgb, 0.5 * a, stroke=w * 0.03))
    c.drawLine(x + w * 0.12, y + h / 2, x + w * 0.2, y + h * 0.66, paint(rgb, 0.5 * a, stroke=w * 0.03))
    if crack <= 0:
        return
    rng = np.random.default_rng(seed)
    ox, oy = x + w * 0.12, y - h * 0.08
    for i in range(9):
        ang = i / 9 * 2 * math.pi + float(rng.uniform(-0.3, 0.3))
        L = w * float(rng.uniform(0.18, 0.42)) * crack
        pth = skia.Path()
        pth.moveTo(ox, oy)
        px, py = ox, oy
        for k in range(4):
            px += math.cos(ang + float(rng.uniform(-0.4, 0.4))) * L / 4
            py += math.sin(ang + float(rng.uniform(-0.4, 0.4))) * L / 4 * 0.8
            px = min(max(px, x - w * 0.44), x + w * 0.44)
            py = min(max(py, y - h * 0.4), y + h * 0.4)
            pth.lineTo(px, py)
        c.drawPath(pth, paint(rgb, 0.4 * a, stroke=w * 0.03, blur=w * 0.012))
        c.drawPath(pth, paint((255, 255, 255), 0.85 * a, stroke=w * 0.008))
    c.drawCircle(ox, oy, w * 0.03, paint((255, 255, 255), 0.8 * a))


class Stand(It):
    """The ball's brass stand on the velvet (A): a ring on three claw feet. Empty while the ball is away."""
    z = 38

    def __init__(self, x, y):
        super().__init__(-5.0, None, None, False)
        self.x, self.y = x, y

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 1500, self.y - 1500, self.x + 1500, self.y + 2000)

    def draw(self, c, res, t):
        """Seen from above and a little in front: a round base and a collar peeking out under the ball."""
        x, y = self.x, self.y + BR * 0.62
        bw, bh = BR * 1.05, BR * 0.42
        c.drawOval(skia.Rect.MakeLTRB(x - bw + 60, y - bh + 120, x + bw + 110, y + bh + 170), paint((0, 0, 0), 0.65, blur=50))
        for k in (-1, 0, 1):                                      # three claw feet
            fx, fy = x + k * bw * 0.82, y + bh * (0.55 if k == 0 else 0.25)
            c.drawOval(skia.Rect.MakeLTRB(fx - 150, fy - 70, fx + 150, fy + 110), paint((0, 0, 0), 0.5, blur=20))
            c.drawOval(skia.Rect.MakeLTRB(fx - 130, fy - 90, fx + 130, fy + 80), rad(fx - 40, fy - 50, 170, [GOLD_L, GOLD, GOLD_D, (90, 58, 18)], [0.0, 0.3, 0.7, 1.0]))
        c.drawOval(skia.Rect.MakeLTRB(x - bw, y - bh, x + bw, y + bh),
                   lin(x - bw, 0, x + bw, 0, [(110, 72, 22), GOLD, GOLD_L, GOLD, (90, 58, 18)], [0.0, 0.3, 0.45, 0.7, 1.0]))
        c.drawOval(skia.Rect.MakeLTRB(x - bw, y - bh, x + bw, y + bh), paint((255, 236, 180), 0.6, stroke=14))
        cw_, chh = BR * 0.72, BR * 0.28                          # the collar the ball sits in
        c.drawOval(skia.Rect.MakeLTRB(x - cw_, y - chh - 120, x + cw_, y + chh - 120), paint((30, 14, 6), 0.95))
        c.drawOval(skia.Rect.MakeLTRB(x - cw_, y - chh - 120, x + cw_, y + chh - 120), paint(GOLD_L, 0.85, stroke=40))
        c.drawOval(skia.Rect.MakeLTRB(x - cw_ * 0.86, y - chh * 0.8 - 120, x + cw_ * 0.86, y + chh * 0.8 - 120), paint((12, 4, 10), 0.95))


class Ball(It):
    """The crystal ball (seen from above): its shadow and the caustic it focuses on the velvet, dark violet glass,
    the slow mist inside, the vision (the TV photo at A; a cracked TV at G), the fear glow and the highlights.
    pos(t) rolls it from A to G (line 5) and home again (line 13)."""
    z = 40

    def __init__(self, dur, t_go, t_go1, t_home, t_home1, glow_fn, vision_fn):
        super().__init__(-5.0, None, None, False)
        self.dur, self.t_go, self.t_go1, self.t_home, self.t_home1 = dur, t_go, t_go1, t_home, t_home1
        self.glow_fn, self.vision_fn = glow_fn, vision_fn

    def pos(self, t):
        if t < self.t_go:
            return BALL_A
        if t < self.t_home:
            u = ease_in_out(ramp(t, self.t_go, self.t_go1 - self.t_go))
            return BALL_A[0] + (BALL_G[0] - BALL_A[0]) * u, BALL_A[1] + (BALL_G[1] - BALL_A[1]) * u
        u = ease_in_out(ramp(t, self.t_home, self.t_home1 - self.t_home))
        return BALL_G[0] + (BALL_A[0] - BALL_G[0]) * u, BALL_G[1] + (BALL_A[1] - BALL_G[1]) * u

    def roll(self, t):
        """Rolled distance (world px) for the mist's spin while it rolls."""
        x, y = self.pos(t)
        return x - BALL_A[0]

    def bounds(self, res):
        return None

    def cues(self):
        return [("slide", self.t_go - 0.05, 0.3, {}), ("shimmer", self.t_go1 - 0.1, 0.3, {}),
                ("slide", self.t_home - 0.05, 0.25, {}), ("shimmer", self.t_home1 - 0.1, 0.25, {})]

    def draw(self, c, res, t):
        x, y = self.pos(t)
        if not skia.Rect.Intersects(skia.Rect.MakeLTRB(x - 2600, y - 2600, x + 2600, y + 2600), res.view):
            return
        R = BR
        g = self.glow_fn(t)
        # shadow + caustic on the velvet (light from the upper left)
        c.drawOval(skia.Rect.MakeLTRB(x - R * 0.85 + R * 0.3, y - R * 0.8 + R * 0.38, x + R * 0.85 + R * 0.42, y + R * 0.8 + R * 0.5),
                   paint((0, 0, 0), 0.7, blur=R * 0.22))
        add_glow(c, x + R * 0.5, y + R * 0.6, R * 0.55, (255, 220, 255), 0.35 + 0.25 * g)
        add_glow(c, x, y, R * 2.6, VIOLET, 0.16 + 0.22 * g)
        # the glass
        c.drawCircle(x, y, R, rad(x - R * 0.2, y - R * 0.25, R * 1.25,
                                  [(96, 54, 150), (44, 18, 82), (16, 6, 34), (6, 2, 14)], [0.0, 0.45, 0.8, 1.0]))
        c.save()
        clip = skia.Path(); clip.addCircle(x, y, R * 0.985)
        c.clipPath(clip, skia.ClipOp.kIntersect, True)
        # the vision
        vis = self.vision_fn(t)
        if vis[0] > 0.01:                                     # the TV photo (A)
            img = res.image("P01")
            h = R * 1.75
            w = h * img.width() / img.height()
            dst = skia.Rect.MakeXYWH(x - w * 0.42, y - h * 0.5, w, h)
            p = tinted((210, 170, 255), (36, 10, 70), 0.9 * vis[0])
            c.drawImageRect(img, dst, SAMPLING, p)
            c.drawCircle(x, y, R, rad(x, y, R, [(30, 10, 60, 0), (30, 10, 60, 20), (12, 4, 26, 220)], [0.0, 0.6, 1.0]))
            c.drawCircle(x, y + R * 0.1, R * 0.5, rad(x, y + R * 0.1, R * 0.5, [(10, 2, 24, 120), (10, 2, 24, 0)]))
        if vis[1] > 0.01:                                     # the cracked TV (G): the small crack made huge
            cracked_tv(c, x, y + R * 0.12, R * 1.35, vis[1], crack=vis[2])
        # mist: soft blobs turning slowly (whole cycles), spun a little more while it rolls
        spin = self.roll(t) / R * 0.5
        for k in range(4):
            ang = 2 * math.pi * (2 * t / self.dur + k / 4) + spin
            mx, my = x + math.cos(ang) * R * 0.42, y + math.sin(ang * 1.0) * R * 0.3
            c.drawCircle(mx, my, R * 0.55, rad(mx, my, R * 0.55, [(200, 160, 255, int(46 + 40 * g)), (160, 110, 240, 0)]))
        c.drawCircle(x, y, R * 0.8, rad(x, y, R * 0.8, [(220, 180, 255, int(90 * g)), (170, 110, 255, int(40 * g)), (120, 60, 220, 0)]))
        c.restore()
        # rim light (fresnel), highlights
        c.drawCircle(x, y, R * 0.97, paint((190, 150, 255), 0.45, stroke=R * 0.05, blur=R * 0.03))
        c.drawCircle(x, y, R, paint((24, 10, 40), 0.9, stroke=R * 0.02))
        hp = skia.Path()
        hp.addArc(skia.Rect.MakeLTRB(x - R * 0.86, y - R * 0.86, x + R * 0.86, y + R * 0.86), 195, 70)
        c.drawPath(hp, paint((255, 255, 255), 0.35, stroke=R * 0.1, blur=R * 0.05))
        c.drawOval(skia.Rect.MakeLTRB(x - R * 0.58, y - R * 0.66, x - R * 0.24, y - R * 0.44), paint((255, 255, 255), 0.75, blur=R * 0.03))
        c.drawCircle(x - R * 0.5, y - R * 0.5, R * 0.05, paint((255, 255, 255), 0.95))


class BallLabel(Label):
    """A label that rides inside the ball (follows Ball.pos) and shows only while the ball is at `home`."""

    def __init__(self, ball, home, *a, **kw):
        super().__init__(*a, **kw)
        self.ball, self.home = ball, home
        self.ox, self.oy = self.x - home[0], self.y - home[1]

    def draw(self, c, res, t):
        bx, by = self.ball.pos(t)
        d = math.hypot(bx - self.home[0], by - self.home[1])
        if d > 600:
            return
        k = 1 - d / 600
        sx, sy = self.x, self.y
        self.x, self.y = bx + self.ox, by + self.oy
        a0 = self.fade
        self.fade = lambda tt: a0(tt) * k
        Label.draw(self, c, res, t)
        self.fade = a0
        self.x, self.y = sx, sy


# ------------------------------------------------------------------ S: the ticket roll
class TicketRoll(It):
    """The fortune teller's roll of red tickets and the strip it pays out along a path (each ticket SALE): an
    illustration of the sales the study tracked, not a count."""
    z = 20

    def __init__(self, roll_xy, pts, t_in, t_full, n):
        super().__init__(t_in, None, None, True)
        self.rx, self.ry = roll_xy
        p = skia.Path()
        p.moveTo(*pts[0])
        for i in range(1, len(pts) - 1, 2):
            p.quadTo(*pts[i], *pts[i + 1])
        self.path, self.t_full, self.n = p, t_full, n
        self.len = skia.PathMeasure(p, False).getLength()

    def bounds(self, res):
        r = self.path.computeTightBounds()
        return skia.Rect.MakeLTRB(min(r.left(), self.rx - 800) - 400, r.top() - 900, r.right() + 600, r.bottom() + 900)

    def cues(self):
        return [("ticks", self.t_in, 0.22, {})]

    def draw(self, c, res, t):
        u = 1.0 if self.t_in <= 0 else ease_out_cubic(ramp(t, self.t_in, self.t_full - self.t_in))
        tl, th = 420.0, 440.0
        pm = skia.PathMeasure(self.path, False)
        shown = self.len * u
        f = res.font("noteb", 150)
        for i in range(self.n):
            d = shown - (i + 0.5) * tl
            if d < 0:
                break
            try:
                pt, tg = pm.getPosTan(min(d, self.len))
            except Exception:
                continue
            ang = math.degrees(math.atan2(tg.y(), tg.x()))
            c.save()
            c.translate(pt.x(), pt.y()); c.rotate(ang)
            c.drawRect(skia.Rect.MakeLTRB(-tl / 2 + 16, -th / 2 + 30, tl / 2 + 16, th / 2 + 30), paint((0, 0, 0), 0.5, blur=26))
            c.drawRect(skia.Rect.MakeLTRB(-tl / 2, -th / 2, tl / 2, th / 2), paint((206, 62, 50), 1.0))
            c.drawRect(skia.Rect.MakeLTRB(-tl / 2 + 26, -th / 2 + 26, tl / 2 - 26, th / 2 - 26), paint((255, 214, 190), 0.75, stroke=8))
            pp = paint((120, 20, 16), 0.9, stroke=8)
            pp.setPathEffect(skia.DashPathEffect.Make([14.0, 14.0], 0))
            c.drawLine(tl / 2, -th / 2, tl / 2, th / 2, pp)
            c.rotate(-90)
            c.drawString("SALE", -tw(res, "SALE", 150, "noteb", 0.08) / 2, cap_h(res, "noteb", 150) / 2, f, paint((255, 236, 220), 0.95))
            c.restore()
        # the roll: a cylinder of red paper on its side, axis down the table
        x, y = self.rx, self.ry
        w, h = 560.0, th + 140
        c.drawRRect(rrect(x - w / 2 + 40, y - h / 2 + 60, x + w / 2 + 40, y + h / 2 + 60, 60), paint((0, 0, 0), 0.6, blur=40))
        c.drawRRect(rrect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 50),
                    lin(x - w / 2, 0, x + w / 2, 0, [(110, 20, 16), (230, 90, 70), (196, 52, 42), (90, 14, 12)], [0.0, 0.35, 0.7, 1.0]))
        for k in range(1, 9):
            xx = x - w / 2 + k * w / 9
            c.drawLine(xx, y - h / 2 + 20, xx, y + h / 2 - 20, paint((90, 14, 12), 0.35, stroke=5))
        c.drawOval(skia.Rect.MakeLTRB(x - w / 2, y - h / 2 - 50, x + w / 2, y - h / 2 + 50), paint((240, 200, 180), 1.0))
        c.drawOval(skia.Rect.MakeLTRB(x - 90, y - h / 2 - 22, x + 90, y - h / 2 + 22), paint((60, 30, 20), 1.0))


# ------------------------------------------------------------------ Q: the two price tickets
class PriceTickets(It):
    """Two admission-style tickets on one scale: the product's price (100 %) and the warranty clipped on after it
    (24 % of that length), with a dotted quarter ruler under the product ticket."""
    z = 20

    def __init__(self, x0, y0, w100, h, share, t_in, t_war):
        super().__init__(t_in, None, None, True)
        self.x0, self.y0, self.w100, self.h, self.share, self.t_war = x0, y0, w100, h, share, t_war

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 600, self.y0 - 600, self.x0 + self.w100 * 1.3 + 1600, self.y0 + self.h + 900)

    def cues(self):
        return [("slide", self.t_in, 0.2, {}), ("snip", self.t_war + 0.25, 0.3, {})]

    def ticket(self, c, x0, y0, x1, y1, rgb, a, edge):
        r = 70.0
        pth = skia.Path()
        pth.addRRect(rrect(x0, y0, x1, y1, 30))
        for cx_ in (x0, x1):                                 # notched ends
            for cy_ in (y0, y1):
                pth.addCircle(cx_, cy_, r)
        pth.setFillType(skia.PathFillType.kEvenOdd)
        c.save(); c.translate(24, 44); c.drawPath(pth, paint((0, 0, 0), 0.55 * a, blur=36)); c.restore()
        hole = skia.Path()
        for cx_ in (x0, x1):
            for cy_ in (y0, y1):
                hole.addCircle(cx_, cy_, r)
        c.save()
        c.clipPath(hole, skia.ClipOp.kDifference, True)
        c.drawRRect(rrect(x0, y0, x1, y1, 30), paint(rgb, a))
        c.drawRRect(rrect(x0 + 50, y0 + 50, x1 - 50, y1 - 50, 18), paint(edge, 0.85 * a, stroke=10))
        c.restore()

    def draw(self, c, res, t):
        a = self.appear(t)
        if a <= 0.01:
            return
        x0, y0, w, h = self.x0, self.y0, self.w100, self.h
        self.ticket(c, x0, y0, x0 + w, y0 + h, CARD, a, GOLD_D)
        # quarter ruler
        q = w / 4
        for k in range(4):
            pp = paint(MUTE, 0.85 * a, stroke=14)
            c.drawLine(x0 + k * q + 30, y0 + h + 140, x0 + (k + 1) * q - 30, y0 + h + 140, pp)
            c.drawLine(x0 + k * q + 30, y0 + h + 100, x0 + k * q + 30, y0 + h + 180, pp)
            c.drawLine(x0 + (k + 1) * q - 30, y0 + h + 100, x0 + (k + 1) * q - 30, y0 + h + 180, pp)
        u = ease_out_cubic(ramp(t, self.t_war, 0.35))
        if u > 0:
            ww = w * self.share / 100
            dx = (1 - u) * 1400
            self.ticket(c, x0 + w + dx, y0, x0 + w + ww + dx, y0 + h, (150, 60, 200), u * a, (230, 200, 255))
            pp = paint((236, 200, 255), 0.9 * u * a, stroke=12)
            c.drawLine(x0 + w + dx + 30, y0 + h + 140, x0 + w + ww + dx - 30, y0 + h + 140, pp)
            c.drawLine(x0 + w + dx + 30, y0 + h + 100, x0 + w + dx + 30, y0 + h + 180, pp)
            c.drawLine(x0 + w + ww + dx - 30, y0 + h + 100, x0 + w + ww + dx - 30, y0 + h + 180, pp)


# ------------------------------------------------------------------ G: the spread of 100 TV cards
def cell_index(k):
    """Card k (0..99) in snake order: row 0 left to right, row 1 right to left, ..."""
    r = k // 10
    cc = k % 10 if r % 2 == 0 else 9 - k % 10
    return r, cc


def cell_rect(k):
    r, cc = cell_index(k)
    x0 = GRID_X0 + cc * (CW + GX)
    y0 = GRID_Y0 + r * (CH + GY)
    return x0, y0, x0 + CW, y0 + CH


class Spread(It):
    """100 small fortune cards, each with a little TV. real: cards that turn over cracked (red) at t_real[k]; ring:
    cards ringed in dashed red from t_ring to t_ring_out; felt: cards lit violet by the ball at t_felt[k]."""
    z = 22

    def __init__(self, t_in, t_real, t_ring, t_ring_out, t_felt):
        super().__init__(t_in, None, None, True)
        self.t_real, self.t_ring, self.t_ring_out, self.t_felt = t_real, t_ring, t_ring_out, t_felt

    def bounds(self, res):
        return skia.Rect.MakeLTRB(GRID_X0 - 500, GRID_Y0 - 500, GRID_X0 + GRID_W + 500, GRID_Y0 + GRID_H + 500)

    def cues(self):
        out = [("ticks", self.t_in, 0.18, {})]
        if self.t_real:
            out.append(("snip", min(self.t_real.values()), 0.35, {}))
        if self.t_felt:
            out.append(("shimmer", min(self.t_felt.values()), 0.35, {}))
        return out

    def draw(self, c, res, t):
        if t < self.t_in - 0.01:
            return
        for k in range(100):
            x0, y0, x1, y1 = cell_rect(k)
            r, cc = cell_index(k)
            u = ease_out_cubic(ramp(t, self.t_in + 0.012 * (r * 10 + cc), 0.25)) if self.t_in > 0 else 1.0
            if u <= 0:
                continue
            cx_, cy_ = (x0 + x1) / 2, (y0 + y1) / 2
            flip, cracked = 1.0, False
            if k in self.t_real:
                v = ramp(t, self.t_real[k], 0.26)
                flip = abs(math.cos(v * math.pi))
                cracked = v >= 0.5
            felt = ramp(t, self.t_felt[k], 0.3) if k in self.t_felt else 0.0
            c.save()
            c.translate(cx_, cy_ - (1 - u) * 160)
            c.scale(max(0.02, flip), 1.0)
            w2, h2 = CW / 2, CH / 2
            if felt > 0:
                add_glow(c, 0, 0, CW * 1.1, VIOLET, 0.55 * felt)
            c.drawRRect(rrect(-w2 + 10, -h2 + 16, w2 + 10, h2 + 16, 18), paint((0, 0, 0), 0.5 * u, blur=14))
            paper = mix(CARD, (226, 206, 255), 0.7 * felt) if not cracked else (250, 226, 214)
            c.drawRRect(rrect(-w2, -h2, w2, h2, 18), paint(paper, u))
            c.drawRRect(rrect(-w2 + 12, -h2 + 12, w2 - 12, h2 - 12, 10), paint(GOLD_D if not cracked else RED_INK, 0.7 * u, stroke=5))
            # the little TV
            sw, sh = CW * 0.56, CH * 0.42
            sy = -CH * 0.08
            scr = RED_INK if cracked else mix((52, 56, 66), (110, 60, 190), felt)
            c.drawRRect(rrect(-sw / 2 - 8, sy - sh / 2 - 8, sw / 2 + 8, sy + sh / 2 + 8, 8), paint((30, 26, 30), u))
            c.drawRect(skia.Rect.MakeLTRB(-sw / 2, sy - sh / 2, sw / 2, sy + sh / 2), paint(scr, u))
            c.drawLine(-sw * 0.25, sy + sh / 2 + 8, -sw * 0.34, sy + sh / 2 + 30, paint((30, 26, 30), u, stroke=7))
            c.drawLine(sw * 0.25, sy + sh / 2 + 8, sw * 0.34, sy + sh / 2 + 30, paint((30, 26, 30), u, stroke=7))
            if cracked or felt > 0:
                crgb = (255, 240, 230) if cracked else (250, 236, 255)
                ca = u * (1.0 if cracked else felt)
                for ang, L in ((0.3, 0.5), (2.2, 0.45), (3.6, 0.4), (5.0, 0.48), (1.2, 0.3)):
                    c.drawLine(sw * 0.08, sy - sh * 0.05, sw * 0.08 + math.cos(ang) * sw * L, sy - sh * 0.05 + math.sin(ang) * sh * L,
                               paint(crgb, 0.95 * ca, stroke=5))
            c.restore()
            if k in (self.t_ring or {}):
                ra = ramp(t, self.t_ring[k], 0.2) * (1 - ramp(t, self.t_ring_out, 0.3))
                if ra > 0.01:
                    p = paint(RED_L, ra, stroke=14)
                    p.setPathEffect(skia.DashPathEffect.Make([34.0, 22.0], 0))
                    c.drawRRect(rrect(x0 - 26, y0 - 26, x1 + 26, y1 + 26, 30), p)


class Hull(It):
    """An outline drawn round a group of cards (line 6): red round the real ones, violet round the felt ones."""
    z = 26

    def __init__(self, ks, rgb, t_in, pad=30.0):
        super().__init__(t_in, None, None, False)
        self.rgb = rgb
        rects = [cell_rect(k) for k in ks]
        rows = {}
        for x0, y0, x1, y1 in rects:
            rows.setdefault(y0, []).append((x0, x1, y1))
        p = None
        for y0, xs in rows.items():
            r = skia.Path()
            r.addRect(skia.Rect.MakeLTRB(min(a for a, _, _ in xs) - pad, y0 - pad, max(b for _, b, _ in xs) + pad, xs[0][2] + pad))
            p = r if p is None else skia.Op(p, r, skia.PathOp.kUnion_PathOp)
        self.path = p
        self.box = self.path.computeTightBounds()

    def bounds(self, res):
        b = self.box
        return skia.Rect.MakeLTRB(b.left() - 300, b.top() - 300, b.right() + 300, b.bottom() + 300)

    def draw(self, c, res, t):
        u = ease_in_out(ramp(t, self.t_in, 0.4))
        if u <= 0:
            return
        a = self.fade(t)
        pm = skia.PathMeasure(self.path, True)
        seg = skia.Path()
        pm.getSegment(0, pm.getLength() * u, seg, True)
        c.drawPath(seg, paint(self.rgb, 0.5 * a, stroke=40, blur=16))
        c.drawPath(seg, paint(self.rgb, a, stroke=18))


class Beam(It):
    """Violet light falling from the parked ball onto the felt cards (lines 5-6)."""
    z = 21

    def __init__(self, ks, t_in, t_out):
        super().__init__(t_in, t_out, None, False)
        rects = [cell_rect(k) for k in ks]
        self.x0 = min(r[0] for r in rects); self.x1 = max(r[2] for r in rects)
        self.y1 = max(r[3] for r in rects)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(BALL_G[0] - 1600, BALL_G[1] - 200, BALL_G[0] + 1800, self.y1 + 300)

    def draw(self, c, res, t):
        a = ease_in_out(ramp(t, self.t_in, 0.4)) * self.fade(t)
        if a <= 0.01:
            return
        bx, by = BALL_G
        p = skia.Path()
        p.moveTo(bx - BR * 0.35, by + BR * 0.6)
        p.lineTo(bx + BR * 0.75, by + BR * 0.45)
        p.lineTo(self.x1 + 60, self.y1 + 40)
        p.lineTo(self.x0 - 60, self.y1 + 40)
        p.close()
        g = lin(0, by + BR * 0.5, 0, self.y1 + 40, [(190, 130, 255, int(110 * a)), (170, 110, 255, int(60 * a)), (150, 90, 255, 0)], [0.0, 0.6, 1.0])
        g.setBlendMode(skia.BlendMode.kScreen)
        g.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 60))
        c.drawPath(p, g)


class Tag(It):
    """A small card tag laid on the spread (line 6: REPAIRS), dark with a coloured border."""
    z = 72

    def __init__(self, text, x, y, size, rgb, t_in, rot=-3.0):
        super().__init__(t_in, None, None, True)
        self.text, self.x, self.y, self.size, self.rgb, self.rot = text, x, y, size, rgb, rot

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 1500, self.y - 800, self.x + 1500, self.y + 800)

    def cues(self):
        return [("stamp", self.t_in, 0.25, {})]

    def draw(self, c, res, t):
        u = ramp(t, self.t_in, 0.18)
        if u <= 0:
            return
        s = self.size
        w = tw(res, self.text, s, "noteb", 0.06) + s * 0.9
        h = s * 1.5
        sc = 1.3 - 0.3 * ease_out_cubic(u)
        c.save()
        c.translate(self.x, self.y); c.rotate(self.rot); c.scale(sc, sc)
        c.drawRRect(rrect(-w / 2 + 20, -h / 2 + 30, w / 2 + 20, h / 2 + 30, 24), paint((0, 0, 0), 0.6 * u, blur=24))
        c.drawRRect(rrect(-w / 2, -h / 2, w / 2, h / 2, 24), paint((34, 10, 26), 0.96 * u))
        c.drawRRect(rrect(-w / 2 + 16, -h / 2 + 16, w / 2 - 16, h / 2 - 16, 16), paint(self.rgb, u, stroke=12))
        dtext(c, res, self.text, 0, cap_h(res, "noteb", s) / 2, s, "noteb", paint(self.rgb, u), 0.06, "center")
        c.restore()


# ------------------------------------------------------------------ M: the warranty's price ticket
class MarginBar(It):
    """The warranty's price as one long ticket: REPAIRS & COSTS (plain) and the estimated profit in gold, solid to
    62 % and hatched from 62 % to 73 % (the study's range), filling from the left at t_gold."""
    z = 20

    def __init__(self, x0, y0, w, h, lo, hi, t_in, t_gold, t_gold1, t_ticks, t_range=None):
        super().__init__(t_in, None, None, True)
        self.x0, self.y0, self.w, self.h, self.lo, self.hi = x0, y0, w, h, lo, hi
        self.t_gold, self.t_gold1, self.t_ticks = t_gold, t_gold1, t_ticks
        self.t_range = t_range if t_range is not None else t_gold1 - 0.05

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 500, self.y0 - 700, self.x0 + self.w + 500, self.y0 + self.h + 700)

    def cues(self):
        return [("slide", self.t_in, 0.2, {}), ("shimmer", self.t_gold + 0.1, 0.25, {})]

    def draw(self, c, res, t):
        a = self.appear(t)
        if a <= 0.01:
            return
        x0, y0, w, h = self.x0, self.y0, self.w, self.h
        c.drawRRect(rrect(x0 + 24, y0 + 44, x0 + w + 24, y0 + h + 44, 40), paint((0, 0, 0), 0.55 * a, blur=36))
        c.drawRRect(rrect(x0, y0, x0 + w, y0 + h, 40), paint((92, 70, 96), a))
        c.save(); c.clipRRect(rrect(x0, y0, x0 + w, y0 + h, 40), True)
        pp = skia.Paint(AntiAlias=True); pp.setAlphaf(0.35 * a)
        tile_rect(c, tex(res, "card", 512), skia.Rect.MakeLTRB(x0, y0, x0 + w, y0 + h), BOARD.CARD_W, x0, y0, pp)
        u = ease_in_out(ramp(t, self.t_gold, self.t_gold1 - self.t_gold))
        if u > 0:
            xl = x0 + w * self.lo * u
            c.drawRect(skia.Rect.MakeLTRB(x0, y0, xl, y0 + h), lin(0, y0, 0, y0 + h, [GOLD_L, GOLD, GOLD_D], [0.0, 0.45, 1.0]))
            v = ramp(t, self.t_range, 0.35)
            if v > 0:
                xh = x0 + w * (self.lo + (self.hi - self.lo) * v)
                c.save(); c.clipRect(skia.Rect.MakeLTRB(xl, y0, xh, y0 + h), True)
                c.drawRect(skia.Rect.MakeLTRB(xl, y0, xh, y0 + h), paint(mix(GOLD_D, (92, 70, 96), 0.35), a))
                k = -h
                while k < (xh - xl) + h:
                    pth = skia.Path()
                    pth.moveTo(xl + k, y0 + h); pth.lineTo(xl + k + 60, y0 + h); pth.lineTo(xl + k + 60 + h, y0); pth.lineTo(xl + k + h, y0); pth.close()
                    c.drawPath(pth, paint(GOLD, 0.95 * a))
                    k += 140
                c.restore()
        c.restore()
        c.drawRRect(rrect(x0, y0, x0 + w, y0 + h, 40), paint(CREAM, 0.9 * a, stroke=14))
        tt = ramp(t, self.t_ticks, 0.25)
        if tt > 0:
            for f in (self.lo, self.hi):
                xx = x0 + w * f
                c.drawLine(xx, y0 - 120, xx, y0 + h + 40, paint(CREAM, 0.95 * tt, stroke=12))


# ------------------------------------------------------------------ CR: the two price tags
class PriceTag(It):
    """A manila price tag lying on the velvet, its string looping off the top; grows from its foot to height h
    between t_in and t_full (a bar on one scale)."""
    z = 20

    def __init__(self, x, base, w, h, t_in, t_full, rgb=(226, 196, 132), side=False):
        super().__init__(t_in, None, None, True)
        self.x, self.base, self.w, self.h, self.t_full, self.rgb, self.side = x, base, w, h, t_full, rgb, side

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w, self.base - self.h - 900, self.x + self.w, self.base + 300)

    def cues(self):
        return [("slide", self.t_in, 0.18, {})]

    def top(self, t):
        u = ease_out_cubic(ramp(t, self.t_in, max(0.05, self.t_full - self.t_in)))
        return self.base - self.h * u

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        x, w, base = self.x, self.w, self.base
        top = self.top(t)
        ch = min(160.0, (base - top) * 0.45)
        pth = skia.Path()
        pth.moveTo(x - w / 2, base); pth.lineTo(x - w / 2, top + ch); pth.lineTo(x - w / 2 + ch, top)
        pth.lineTo(x + w / 2 - ch, top); pth.lineTo(x + w / 2, top + ch); pth.lineTo(x + w / 2, base); pth.close()
        c.save(); c.translate(26, 44); c.drawPath(pth, paint((0, 0, 0), 0.55, blur=34)); c.restore()
        c.drawPath(pth, lin(x - w / 2, 0, x + w / 2, 0, [mix(self.rgb, (255, 255, 255), 0.2), self.rgb, mix(self.rgb, (0, 0, 0), 0.12)]))
        c.save(); c.clipPath(pth, skia.ClipOp.kIntersect, True)
        pp = skia.Paint(AntiAlias=True); pp.setAlphaf(0.7)
        tile_rect(c, tex(res, "card", 512), skia.Rect.MakeLTRB(x - w / 2, top, x + w / 2, base), BOARD.CARD_W, x, base, pp)
        c.restore()
        c.drawPath(pth, paint(mix(self.rgb, (90, 60, 20), 0.5), 0.8, stroke=10))
        hy = top + min(170.0, (base - top) * 0.5)
        c.drawCircle(x, hy, 52, paint((30, 8, 24), 1.0))
        c.drawCircle(x, hy, 66, paint((250, 240, 220), 0.9, stroke=16))
        # the string, looping off over the velvet
        s = skia.Path()
        s.moveTo(x, hy)
        if self.side:                                       # the string runs off sideways, under its price
            k = 1 if self.side == "right" else -1
            s.cubicTo(x + k * 300, hy - 120, x + k * 520, hy + 140, x + k * 860, hy + 60)
        else:
            s.cubicTo(x + 120, hy - 380, x - 260, hy - 560, x - 60, hy - 820)
        c.drawPath(s, paint((0, 0, 0), 0.5, stroke=20, blur=8))
        c.drawPath(s, paint((236, 226, 206), 1.0, stroke=12))


# ------------------------------------------------------------------ FTC: two warranty cards
class WarrantyCard(It):
    """A fortune card (the maker's warranty or the extended one) with the same check rows. slide: (t0, t1, dx0, dy0)
    slides it in from (dx0, dy0) off its place. glass: card alpha (the extended card is a little see-through, so the
    rows of the card under it show and line up). t_hi: the shared rows light gold."""
    z = 30

    def __init__(self, rect, title, sub, t_in, rows_y, rows_x, slide=None, glass=1.0, title_at="top", t_hi=None, z=None):
        super().__init__(t_in, None, z, True)
        self.rect, self.title, self.sub, self.rows_y, self.rows_x = rect, title, sub, rows_y, rows_x
        self.slide, self.glass, self.title_at, self.t_hi = slide, glass, title_at, t_hi

    def bounds(self, res):
        x0, y0, x1, y1 = self.rect
        return skia.Rect.MakeLTRB(x0 - 3000, y0 - 600, x1 + 3000, y1 + 600)

    def cues(self):
        return [("slide", (self.slide or (self.t_in,))[0], 0.25, {})]

    def pose(self, t):
        a = self.appear(t)
        if not self.slide:
            return 0.0, 0.0, a
        t0, t1, dx0, dy0 = self.slide
        u = ease_out_cubic(ramp(t, t0, t1 - t0))
        return dx0 * (1 - u), dy0 * (1 - u), a if t >= t0 else 0.0

    def draw(self, c, res, t):
        dx, dy, a = self.pose(t)
        if a <= 0.01:
            return
        x0, y0, x1, y1 = self.rect
        c.save(); c.translate(dx, dy)
        card_base(c, res, x0, y0, x1, y1, a * self.glass, shadow=0.55 if self.glass > 0.95 else 0.3)
        hi = ramp(t, self.t_hi, 0.3) if self.t_hi is not None else 0.0
        for i, ry in enumerate(self.rows_y):
            if hi > 0:
                c.drawRRect(rrect(self.rows_x[0] - 40, ry - 70, self.rows_x[1] + 40, ry + 70, 30), paint(GOLD, 0.55 * hi * a))
            grey_rows(c, self.rows_x[0], self.rows_x[1], ry, 1, 0, a, seed=7 + i, ticks=True)
        c.restore()


# ------------------------------------------------------------------ FUND: stamp, coins, tin
class Stamp(It):
    """A red rubber stamp slammed onto a card (SKIP)."""
    z = 74

    def __init__(self, text, x, y, size, t_in, rot=-9.0):
        super().__init__(t_in, None, None, True)
        self.text, self.x, self.y, self.size, self.rot = text, x, y, size, rot

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 1800, self.y - 900, self.x + 1800, self.y + 900)

    def cues(self):
        return [("stamp", self.t_in, 0.5, {})]

    def shakes(self):
        return [(self.t_in, 10.0, 0.25)]

    def draw(self, c, res, t):
        u = ramp(t, self.t_in, 0.12)
        if u <= 0:
            return
        s = self.size
        sc = 1.6 - 0.6 * ease_out_cubic(u)
        w = tw(res, self.text, s, "sign", 0.04) + s * 0.7
        h = s * 1.25
        c.save()
        c.translate(self.x, self.y); c.rotate(self.rot); c.scale(sc, sc)
        c.saveLayer(skia.Rect.MakeLTRB(-w, -h, w, h), paint((0, 0, 0), min(1.0, u * 1.3)))
        c.drawRRect(rrect(-w / 2, -h / 2, w / 2, h / 2, 40), paint(RED_INK, 0.92, stroke=34))
        dtext(c, res, self.text, 0, cap_h(res, "sign", s) / 2, s, "sign", paint(RED_INK, 0.92), 0.04, "center")
        wear = res.wear()
        pw = skia.Paint(); pw.setBlendMode(skia.BlendMode.kDstOut)
        c.drawImageRect(wear, skia.Rect.MakeLTRB(-w / 2, -h / 2, w / 2, h / 2), SAMPLING, pw)
        c.restore()
        c.restore()


class Coins(It):
    """Gold coins: they appear on the card (t_in) and slide one by one into the tin's slot (t_go ..)."""
    z = 60

    def __init__(self, starts, slot, t_in, t_go, step=0.09):
        super().__init__(t_in, None, None, True)
        self.starts, self.slot, self.t_go, self.step = starts, slot, t_go, step

    def bounds(self, res):
        xs = [p[0] for p in self.starts] + [self.slot[0]]
        ys = [p[1] for p in self.starts] + [self.slot[1]]
        return skia.Rect.MakeLTRB(min(xs) - 400, min(ys) - 400, max(xs) + 400, max(ys) + 400)

    def cues(self):
        return [("pop", self.t_in, 0.2, {})] + [("click", self.t_go + i * self.step + 0.32, 0.18, {}) for i in range(len(self.starts))]

    def draw(self, c, res, t):
        a = self.appear(t, 0.2)
        if a <= 0.01:
            return
        for i, (x, y) in enumerate(self.starts):
            u = ease_in_out(ramp(t, self.t_go + i * self.step, 0.35))
            if u >= 1:
                continue
            px = x + (self.slot[0] - x) * u
            py = y + (self.slot[1] - y) * u - math.sin(u * math.pi) * 300
            r = 150 * (1 - 0.5 * u * u)
            aa = a * (1 - ramp(u, 0.85, 0.15))
            c.drawCircle(px + 26, py + 36, r, paint((0, 0, 0), 0.5 * aa, blur=16))
            c.drawCircle(px, py, r, rad(px - r * 0.4, py - r * 0.4, r * 1.6, [GOLD_L, GOLD, GOLD_D], [0.0, 0.4, 1.0]))
            c.drawCircle(px, py, r * 0.78, paint((150, 100, 26), 0.8 * aa, stroke=r * 0.07))
            dtext(c, res, "$", px, py + r * 0.36, r * 1.0, "fig", paint((140, 92, 20), 0.85 * aa), 0, "center")


class Tin(It):
    """A small tin cash box, closed, seen from above: brass lid with a raised rim, a coin slot, a paper label (the
    label's words are Labels on top)."""
    z = 20

    def __init__(self, rect, slot_y, label_rect, t_in, t_label):
        super().__init__(t_in, None, None, True)
        self.rect, self.slot_y, self.label_rect, self.t_label = rect, slot_y, label_rect, t_label

    def bounds(self, res):
        x0, y0, x1, y1 = self.rect
        return skia.Rect.MakeLTRB(x0 - 400, y0 - 400, x1 + 400, y1 + 400)

    def cues(self):
        return [("slide", self.t_in, 0.2, {}), ("slide", self.t_label, 0.2, {})]

    def draw(self, c, res, t):
        a = self.appear(t)
        if a <= 0.01:
            return
        x0, y0, x1, y1 = self.rect
        c.drawRRect(rrect(x0 + 40, y0 + 60, x1 + 40, y1 + 60, 120), paint((0, 0, 0), 0.65 * a, blur=50))
        c.drawRRect(rrect(x0, y0, x1, y1, 120), paint((120, 84, 30), a))
        c.save(); c.clipRRect(rrect(x0, y0, x1, y1, 120), True)
        tile_rect(c, tex(res, "brass", 512), skia.Rect.MakeLTRB(x0, y0, x1, y1), BOARD.BRASS_W, x0, y0, tinted((255, 200, 120), a=0.95 * a))
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), lin(x0, y0, x1, y1, [(255, 240, 200, 70), (0, 0, 0, 0), (40, 20, 0, 90)]))
        c.restore()
        c.drawRRect(rrect(x0 + 90, y0 + 90, x1 - 90, y1 - 90, 70), paint((255, 230, 170), 0.5 * a, stroke=16))
        c.drawRRect(rrect(x0 + 110, y0 + 110, x1 - 110, y1 - 110, 60), paint((70, 44, 10), 0.5 * a, stroke=10))
        cx_ = (x0 + x1) / 2
        c.drawRRect(rrect(cx_ - 520, self.slot_y - 55, cx_ + 520, self.slot_y + 55, 50), paint((20, 10, 4), a))
        c.drawRRect(rrect(cx_ - 540, self.slot_y - 75, cx_ + 540, self.slot_y + 75, 60), paint((255, 226, 160), 0.6 * a, stroke=10))
        u = ease_out_cubic(ramp(t, self.t_label, 0.3))
        if u > 0:
            lx0, ly0, lx1, ly1 = self.label_rect
            card_base(c, res, lx0, ly0 + (1 - u) * 200, lx1, ly1 + (1 - u) * 200, u, paper=(246, 238, 220), border=RED_INK, r=20, bw=10, inset=40, shadow=0.4)


# ------------------------------------------------------------------ CARD: the gift and the plain card
class Gift(It):
    """A small wrapped present seen from above (the holiday buys): a box, a ribbon cross and a bow."""
    z = 18

    def __init__(self, x, y, s, rot, t_in):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.s, self.rot = x, y, s, rot

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.s * 1.5, self.y - self.s * 1.5, self.x + self.s * 1.5, self.y + self.s * 1.5)

    def cues(self):
        return [("pop", self.t_in, 0.2, {})]

    def draw(self, c, res, t):
        u = ease_out_back(ramp(t, self.t_in, 0.35)) if self.t_in > 0 else 1.0
        if u <= 0.01:
            return
        s = self.s / 2
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot); c.scale(u, u)
        c.drawRRect(rrect(-s + 40, -s + 60, s + 40, s + 60, 30), paint((0, 0, 0), 0.6, blur=40))
        c.drawRRect(rrect(-s, -s, s, s, 30), lin(-s, -s, s, s, [(40, 110, 96), (22, 74, 66)]))
        for k in range(-3, 4):
            c.drawCircle(k * s * 0.3, -s * 0.6, 14, paint(GOLD_L, 0.5))
            c.drawCircle(k * s * 0.3 + s * 0.15, s * 0.55, 14, paint(GOLD_L, 0.5))
        c.drawRect(skia.Rect.MakeLTRB(-s * 0.1, -s, s * 0.1, s), lin(-s * 0.1, 0, s * 0.1, 0, [GOLD_D, GOLD_L, GOLD_D]))
        c.drawRect(skia.Rect.MakeLTRB(-s, -s * 0.1, s, s * 0.1), lin(0, -s * 0.1, 0, s * 0.1, [GOLD_D, GOLD_L, GOLD_D]))
        for sx in (-1, 1):
            p = skia.Path()
            p.moveTo(0, 0); p.cubicTo(sx * s * 0.5, -s * 0.5, sx * s * 0.75, s * 0.05, 0, 0)
            c.drawPath(p, paint(GOLD, 1.0)); c.drawPath(p, paint(GOLD_D, 1.0, stroke=10))
        c.drawCircle(0, 0, s * 0.12, rad(-10, -10, s * 0.14, [GOLD_L, GOLD_D]))
        c.restore()


class PlainCard(It):
    """A plain payment card: no issuer, no logo, no digits (YOUR CARD is a Label on it). A ring of gold light runs
    round its edge at t_ring."""
    z = 24

    def __init__(self, x, y, w, rot, t_in, t_ring):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.w, self.rot, self.t_ring = x, y, w, rot, t_ring
        self.h = w * 54 / 85.6

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w, self.y - self.w, self.x + self.w, self.y + self.w)

    def cues(self):
        return [("slide", self.t_in, 0.22, {}), ("shimmer", self.t_ring, 0.3, {})]

    def pose(self, t):
        u = ease_out_cubic(ramp(t, self.t_in, 0.4)) if self.t_in > 0 else 1.0
        return 0.0, (1 - u) * 500, u

    def draw(self, c, res, t):
        dx, dy, a = self.pose(t)
        if a <= 0.01:
            return
        w, h = self.w, self.h
        c.save(); c.translate(self.x + dx, self.y + dy); c.rotate(self.rot)
        c.drawRRect(rrect(-w / 2 + 40, -h / 2 + 70, w / 2 + 40, h / 2 + 70, 120), paint((0, 0, 0), 0.65 * a, blur=50))
        c.drawRRect(rrect(-w / 2, -h / 2, w / 2, h / 2, 120), lin(-w / 2, -h / 2, w / 2, h / 2, [(54, 92, 100), TEAL, (16, 30, 36)], [0.0, 0.5, 1.0]))
        c.drawRRect(rrect(-w / 2, -h / 2, w / 2, h / 2, 120), lin(-w / 2, -h / 2, w / 2, -h / 2 + h * 0.6, [(255, 255, 255, 40), (255, 255, 255, 0)]))
        # chip
        cx_, cy_ = -w * 0.3, -h * 0.05
        c.drawRRect(rrect(cx_ - 190, cy_ - 140, cx_ + 190, cy_ + 140, 40), lin(cx_ - 190, cy_ - 140, cx_ + 190, cy_ + 140, [GOLD_L, GOLD, GOLD_D]))
        for yy in (-70, 0, 70):
            c.drawLine(cx_ - 190, cy_ + yy, cx_ - 60, cy_ + yy, paint(GOLD_D, 0.9, stroke=8))
            c.drawLine(cx_ + 60, cy_ + yy, cx_ + 190, cy_ + yy, paint(GOLD_D, 0.9, stroke=8))
        c.drawRRect(rrect(cx_ - 60, cy_ - 100, cx_ + 60, cy_ + 100, 20), paint(GOLD_D, 0.9, stroke=8))
        # blank embossed dots where the number would be
        for g in range(4):
            for k in range(4):
                c.drawCircle(-w * 0.38 + g * w * 0.2 + k * 60, h * 0.2, 16, paint((200, 220, 222), 0.55))
        rr = ramp(t, self.t_ring, 0.9)
        if 0 < rr < 1:
            pth = skia.Path(); pth.addRRect(rrect(-w / 2 - 30, -h / 2 - 30, w / 2 + 30, h / 2 + 30, 140))
            pm = skia.PathMeasure(pth, True)
            L = pm.getLength()
            seg = skia.Path()
            s0 = L * rr
            pm.getSegment(s0, min(L, s0 + L * 0.3), seg, True)
            c.drawPath(seg, paint(GOLD_L, 0.6, stroke=60, blur=30))
            c.drawPath(seg, paint(GOLD_L, 0.95, stroke=18))
        if rr >= 1:
            c.drawRRect(rrect(-w / 2 - 30, -h / 2 - 30, w / 2 + 30, h / 2 + 30, 140), paint(GOLD, 0.85, stroke=16))
        c.restore()


# ------------------------------------------------------------------ FAIR: the card turned over, the phone
class FlipCard(It):
    """A fortune card face down (indigo back, gold stars) that turns over at t_flip; its face words are Labels with
    this card as parent (they show once it has turned)."""
    z = 30

    def __init__(self, rect, t_in, t_flip):
        super().__init__(t_in, None, None, True)
        self.rect, self.t_flip = rect, t_flip

    def bounds(self, res):
        x0, y0, x1, y1 = self.rect
        return skia.Rect.MakeLTRB(x0 - 500, y0 - 500, x1 + 500, y1 + 500)

    def cues(self):
        return [("slide", self.t_in, 0.2, {}), ("snip", self.t_flip + 0.1, 0.3, {})]

    def pose(self, t):
        v = ramp(t, self.t_flip, 0.4)
        return 0.0, 0.0, 1.0 if v >= 0.5 else 0.0

    def draw(self, c, res, t):
        a = self.appear(t)
        if a <= 0.01:
            return
        x0, y0, x1, y1 = self.rect
        cx_ = (x0 + x1) / 2
        v = ramp(t, self.t_flip, 0.4)
        sx = max(0.02, abs(math.cos(v * math.pi)))
        c.save(); c.translate(cx_, 0); c.scale(sx, 1.0); c.translate(-cx_, 0)
        if v < 0.5:
            card_base(c, res, x0, y0, x1, y1, a, paper=(40, 26, 76), border=GOLD, r=60)
            for i in range(5):
                for j in range(6):
                    px = x0 + (i + 0.5) * (x1 - x0) / 5
                    py = y0 + (j + 0.5) * (y1 - y0) / 6
                    pth = skia.Path()
                    for k in range(8):
                        ang = k * math.pi / 4
                        rr = 110 if k % 2 == 0 else 40
                        pth.lineTo(px + rr * math.sin(ang), py - rr * math.cos(ang)) if k else pth.moveTo(px, py - rr)
                    pth.close()
                    c.drawPath(pth, paint(GOLD, 0.6 * a))
            c.drawCircle(cx_, (y0 + y1) / 2, 420, paint(GOLD, 0.8 * a, stroke=16))
        else:
            card_base(c, res, x0, y0, x1, y1, a, r=60)
        c.restore()


def phone_glyph(c, x, y, h, a, rgb=MUTE):
    """A plain smartphone outline (no brand)."""
    w = h * 0.5
    c.drawRRect(rrect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, w * 0.16), paint(rgb, a, stroke=h * 0.06))
    c.drawLine(x - w * 0.15, y - h * 0.4, x + w * 0.15, y - h * 0.4, paint(rgb, a, stroke=h * 0.04))


class Glyph(It):
    z = 70

    def __init__(self, fn, bx, t_in):
        super().__init__(t_in, None, None, False)
        self.fn, self.bx = fn, bx

    def bounds(self, res):
        return self.bx

    def draw(self, c, res, t):
        a = self.appear(t) * self.fade(t)
        if a > 0.01:
            self.fn(c, a)


# ------------------------------------------------------------------ frame furniture
class Band(Item):
    """Bottom (top=False): from y down, the velvet again (world-anchored), darkened, so the captions and the fixed line
    sit on the cloth and nothing of the story shows through. Top (top=True): a dark fade (the player's icons)."""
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
        tile_rect(c, tex(res, "velvet", 1024), res.view, BOARD.VELVET_W, 0, 0, tinted((150, 140, 150), a=0.75))
        c.restore()
        if not self.top:
            c.drawRect(r, lin(0, y0, 0, H, [(0, 0, 0, 40), (0, 0, 0, 20), (0, 0, 0, 150)], [0.0, 0.3, 1.0]))
        else:
            c.drawRect(r, paint((0, 0, 0), 0.35))
        mk = lin(0, y0, 0, y1, [(0, 0, 0, 0), (0, 0, 0, 255)])
        mk.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(skia.Rect.MakeLTRB(0, min(y0, y1), W, max(y0, y1)), mk)
        c.restore()
        c.restore()


class Disclaimer(Item):
    """The fixed line just under the scene, all film long."""
    z = 97

    def __init__(self, lines, frac_y=0.684, size_frac=0.0135, gap=0.022):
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
            dtext(c, res, s, x, y, fs, "note", paint((226, 212, 224), 0.92), 0.03, "center")
        c.restore()


# ------------------------------------------------------------------ build
def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    BOARD.make()
    res0 = doc.res()
    look = dict(board="velvet.png", bg=BG, grade=(1.02, 0.99, 1.02), grain=0.022, glow=0.3, vignette=0.62, curve=0.22, dim=DIM)
    film = Film(dur, fps=30, look=look)
    kit.use_look("night")
    film.fade_in, film.fade_out = 0.0, 0.0                       # the last frame IS the first frame
    film.room_tone = [[0, dur]]
    add = film.add
    film._frames = []
    film._labels = []

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.26, zmax=1.6, radius=None):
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

    world = Velvet()
    film.items[film.items.index(film.board)] = world
    film.board = world
    hold0 = math.ceil((dur - 0.6) * 30) / 30                     # the last 0.6 s hold the frame-0 key

    # ------------------------------------------------------------ word times
    t1_seventy, t1_who = W(1, "seventy"), W(1, "Who")
    t2_res, t2_forty, t2_elec = W(2, "Researchers"), W(2, "forty"), W(2, "electronics")
    t3_added, t3_quarter = W(3, "added"), W(3, "quarter")
    t4_broke, t4_five, t4_eight = W(4, "broke"), W(4, "five"), W(4, "eight")
    t5_real, t5_five, t5_buyers, t5_thirteen = W(5, "Real"), W(5, "five"), W(5, "Buyers"), W(5, "thirteen")
    t6_catch, t6_fear, t6_repairs = W(6, "catch"), W(6, "fear"), W(6, "repairs")
    t7_store, t7_study, t7_seventy = W(7, "store"), W(7, "study"), W(7, "seventy")
    t8_cons, t8_avg, t8_twenty = W(8, "Consumer"), W(8, "average"), W(8, "twenty")
    t9_maker, t9_same = W(9, "maker"), W(9, "same")
    t10_skip, t10_money, t10_repair = W(10, "skip"), W(10, "money"), W(10, "repair")
    t11_hol, t11_check, t11_credit, t11_some = W(11, "Holiday"), W(11, "Check"), W(11, "credit"), W(11, "some")
    t12_sav, t12_then = W(12, "savings"), W(12, "Then")
    t13_keep, t13_pocket = W(13, "keep"), W(13, "pocket")

    t_go = t5_buyers - 0.55                                      # the ball rolls A -> G
    t_go1 = t_go + 0.9
    t_home = L(13) + 0.25                                        # ... and home again
    t_home1 = hold0 - 0.45

    # ============================================================ candles and thread (the table)
    for i, (x, y, r) in enumerate([(0, 6100, 300), (0, 13700, 280), (60, 23350, 280), (0, 29000, 290), (-4520, 24900, 290),
                                   (-4750, 3300, 300), (4750, 11200, 290), (-4750, 19500, 300), (4750, 27300, 290),
                                   (-4750, 33600, 290), (4750, -900, 280), (-200, 36000, 300), (0, -1600, 290)]):
        add(Candle(x, y, r, dur, 0.7 * i + 0.3))

    def gold_thread(a, b, t0, bend=0.0, dur_=0.6):
        mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        nx, ny = -(b[1] - a[1]), (b[0] - a[0])
        n = math.hypot(nx, ny) or 1
        add(Thread([a, (mx + nx / n * bend, my + ny / n * bend), b], t0, dur_))

    # ============================================================ A: the ball and the hook (frame 0, lines 1 and 13)
    def glow(t):
        g = 0.55 + 0.08 * loop_sin(t, dur, 7, 0.4)
        g += 0.5 * math.sin(math.pi * min(1.0, max(0.0, (t - t1_seventy + 0.1) / 0.7)))
        g += 0.45 * ease_in_out(ramp(t, t_go1 - 0.2, 0.5)) * (1 - ease_in_out(ramp(t, L(7) - 0.2, 0.6)))
        return g

    def vision(t):
        """(photo alpha, cracked-TV alpha, crack size)"""
        d_photo = 1 - ease_in_out(ramp(t, t_go, 0.5)) + ease_in_out(ramp(t, t_home1 - 0.5, 0.5))
        d_tv = ease_in_out(ramp(t, t_go1 - 0.3, 0.4)) * (1 - ease_in_out(ramp(t, t_home - 0.2, 0.4)))
        d_tv *= 1 - 0.7 * ease_in_out(ramp(t, t6_catch - 0.3, 0.4))
        crack = ease_out_cubic(ramp(t, t5_thirteen - 0.35, 0.6))
        return min(1.0, d_photo), d_tv, crack

    add(Stand(*BALL_A))
    ball = add(Ball(dur, t_go, t_go1, t_home, t_home1, glow, vision))
    ax, ay = BALL_A
    a_labels = [lab(F.A_HEAD_TXT, XL, TA + 430, 400, "sign", "cream", track=0.03, max_w=3300)]
    for txt, y, s, font, st in ((F.A_UPTO_TXT, ay - 330, 210, "noteb", "cream"), (F.MARGIN_TXT, ay + 330, 700, "fig", "gold")):
        it = add(BallLabel(ball, BALL_A, txt, XL, y, s, font, st, track=0.04 if font == "noteb" else 0.0))
        film._labels.append(it)
        if font == "fig":
            it.shine = t1_seventy - 0.1
    a_labels += [lab(F.A_LABEL_TXT, XL, TA + 3560, 250, "noteb", "cream", track=0.05, max_w=3300),
                 lab(F.A_SRC_TXT, XL, TA + 3830, 175, "note", "mute", track=0.05, max_w=3300),
                 lab(F.A_Q_TXT[0], XL, TA + 4330, 440, "sign", "cream", track=0.02, max_w=3400),
                 lab(F.A_Q_TXT[1], XL, TA + 4840, 440, "sign", "gold", track=0.02, max_w=3400)]
    for it in a_labels:
        it.away = (L(3), L(13) + 0.2)                            # not peeking into the wide shot of the spread
    a_labels[3].shine, a_labels[4].shine = t1_who - 0.05, t1_who + 0.15

    # ============================================================ S: the study (line 2)
    sx = XL
    lab(F.S_HEAD_TXT, sx, TS + 430, 300, "sign", "cream", track=0.03, max_w=3300, t_in=L(2) - 0.05)
    roll = (sx - 1450, TS + 1150)
    add(TicketRoll(roll, [(sx - 1170, TS + 1150), (sx, TS + 1150), (sx + 1050, TS + 1150),
                          (sx + 1620, TS + 1150), (sx + 1600, TS + 1700), (sx + 1580, TS + 2250), (sx + 1250, TS + 2550)],
                   L(2) + 0.05, t2_elec + 0.2, 14))
    lab(F.S_PRE_TXT, sx, TS + 2050, 240, "noteb", "cream", track=0.08, t_in=L(2) + 0.1)
    lab(F.SALES_TXT, sx, TS + 2950, 820, "fig", "gold", t_in=L(2) + 0.1, t_land=t2_forty)
    lab(F.S_UNIT_TXT, sx, TS + 3450, 380, "sign", "cream", track=0.06, t_in=t2_forty + 0.1)
    lab(F.S_SUB_TXT, sx, TS + 3850, 230, "noteb", "cream", track=0.04, max_w=3300, t_in=t2_elec - 0.1)
    lab(F.YEARS_TXT, sx, TS + 4270, 300, "fig", "gold", t_in=t2_elec + 0.1)
    lab(F.S_SRC_TXT, sx, TS + 4580, 175, "note", "mute", track=0.04, max_w=3300, t_in=t2_elec + 0.2)
    lab(F.S_NOTE_TXT, sx, TS + 4820, 150, "note", "mute", track=0.05, max_w=3300, t_in=t2_elec + 0.3)

    # ============================================================ Q: a quarter of the price (line 3)
    qx = XR
    w100 = 2580.0
    qx0 = qx - 1750 + 120
    lab(F.Q_HEAD_TXT, qx, TQ + 450, 290, "sign", "cream", track=0.03, max_w=3300, t_in=L(3) - 0.05)
    pt = add(PriceTickets(qx0, TQ + 1150, w100, 720, F.WARRANTY_PRICE_SHARE, L(3) - 0.05, t3_added - 0.05))
    lab(F.Q_PROD_TXT, qx0 + w100 / 2, TQ + 1150 + 360 + cap_h(res0, "noteb", 250) / 2, 250, "noteb", "ink", track=0.05,
        t_in=L(3) + 0.05, max_w=w100 - 300)
    lab(F.Q_WAR_TXT, qx0 + w100 + w100 * F.WARRANTY_PRICE_SHARE / 100, TQ + 1000, 230, "noteb", "violet", align="right",
        track=0.05, t_in=t3_added + 0.15)
    lab(F.SHARE_TXT, qx - 560, TQ + 3250, 900, "fig", "violet", t_in=L(3) + 0.1, t_land=t3_quarter)
    lab(F.QUARTER_TXT, qx + 1180, TQ + 3250, 560, "fig", "cream", t_in=t3_quarter + 0.15)
    lab(F.Q_SUB_TXT, qx, TQ + 3720, 180, "note", "mute", track=0.05, max_w=3300, t_in=t3_quarter + 0.25)

    # ============================================================ G: the spread (lines 4-6)
    real = list(range(F.REAL_RISK))                              # cards 0..4 (5 in 100)
    ring = list(range(F.FAIL_LOW, F.FAIL_HIGH))                  # cards 5..7 (to 8 in 100)
    felt = list(range(F.REAL_RISK, F.FELT_RISK))                 # cards 5..12 (13 in 100)
    assert len(real) == 5 and len(ring) == 3 and len(felt) == F.FEAR_EXTRA == 8
    t_real = {k: t4_five - 0.05 + 0.07 * i for i, k in enumerate(real)}
    t_ring = {k: t4_eight - 0.05 + 0.07 * i for i, k in enumerate(ring)}
    t_felt = {k: t5_thirteen - 0.5 + 0.055 * i for i, k in enumerate(felt)}
    add(Spread(L(4) - 0.1, t_real, t_ring, t5_real - 0.1, t_felt))
    gx = XR
    head = lab(F.G_HEAD_TXT, gx, GRID_Y0 - 200, 290, "sign", "cream", track=0.03, max_w=3300, t_in=L(4) - 0.05, t_out=t_go1 - 0.55)
    lab(F.G_NOTE_TXT, gx, TG + 6600, 190, "note", "mute", track=0.05, t_in=L(4) + 0.3, t_out=L(6) + 0.1)
    # line 4: 5-8 %
    lab(F.FAIL_TXT, gx, TG + 5450, 640, "fig", "red", t_in=L(4) + 0.05, t_land=t4_eight, t_out=t5_real - 0.15)
    lab(F.G_FAIL_SUB_TXT, gx, TG + 5850, 250, "noteb", "cream", track=0.05, max_w=3300, t_in=t4_broke, t_out=t5_real - 0.15)
    lab(F.G_FAIL_SRC_TXT, gx, TG + 6150, 190, "note", "mute", track=0.05, max_w=3300, t_in=t4_broke + 0.2, t_out=t5_real - 0.15)
    # line 5: real vs felt
    lx_, rx_ = gx - 860, gx + 860
    lab(F.G_REAL_TXT, lx_, TG + 5200, 330, "noteb", "red", track=0.05, t_in=t5_real + 0.05, t_out=L(6) + 0.1)
    lab(F.REAL_TXT, lx_, TG + 6000, 720, "fig", "red", t_in=t5_real + 0.05, t_land=t5_five, t_out=L(6) + 0.1)
    lab(F.REAL_N_TXT, lx_, TG + 6330, 240, "note", "mute", track=0.06, t_in=t5_five + 0.2, t_out=L(6) + 0.1)
    lab(F.G_FELT_TXT, rx_, TG + 5200, 330, "noteb", "violet", track=0.05, t_in=t5_buyers, t_out=L(6) + 0.1)
    lab(F.FELT_TXT, rx_, TG + 6000, 720, "fig", "violet", t_in=t5_buyers, t_land=t5_thirteen, t_out=L(6) + 0.1)
    lab(F.FELT_N_TXT, rx_, TG + 6330, 240, "note", "mute", track=0.06, t_in=t5_thirteen + 0.2, t_out=L(6) + 0.1)
    add(Beam(felt, t5_thirteen - 0.55, L(7) - 0.3))
    # line 6: the catch
    add(Hull(real, RED_L, t6_catch - 0.1))
    add(Hull(felt, VIOLET, t6_fear - 0.25))
    r0 = cell_rect(real[0]); r4 = cell_rect(real[-1])
    add(Tag(F.G_REPAIR_TXT, (r0[0] + r4[2]) / 2, r0[3] + 330, 250, RED_L, t6_repairs - 0.1, rot=-2.0))
    for txt, oy, s, font, st, t_ in ((F.G_CATCH_TXT, -330, 230, "sign", "cream", t6_catch - 0.05),
                                    (F.G_FEAR_TXT, 260, 520, "sign", "violet", t6_fear - 0.05)):
        it = add(BallLabel(ball, BALL_G, txt, BALL_G[0], BALL_G[1] + oy, s, font, st, track=0.04, t_in=t_, glow=0.7))
        film._labels.append(it)

    # ============================================================ M: who keeps it (line 7)
    mx = XR
    bar_x0, bar_w = mx - 1650, 3300.0
    lab(F.M_HEAD_TXT, mx, TM + 440, 290, "sign", "cream", track=0.03, max_w=3300, t_in=L(7) - 0.05)
    add(MarginBar(bar_x0, TM + 1200, bar_w, 700, F.PROFIT_MIN_SHARE, F.PROFIT_MAX_SHARE, L(7) - 0.05, t7_store - 0.15,
                  t7_store + 0.35, t7_seventy, t_range=t7_seventy - 0.15))
    lab(F.M_STORE_TXT, bar_x0 + bar_w * F.PROFIT_MIN_SHARE / 2, TM + 1550 + cap_h(res0, "noteb", 300) / 2, 300, "noteb", "navy",
        track=0.06, t_in=t7_store + 0.3)
    lab(F.LOW_TXT, bar_x0 + bar_w * F.PROFIT_MIN_SHARE - 60, TM + 1020, 210, "noteb", "cream", align="right", t_in=t7_seventy)
    lab(F.HIGH_TXT, bar_x0 + bar_w * F.PROFIT_MAX_SHARE + 60, TM + 1020, 210, "noteb", "cream", align="left", t_in=t7_seventy)
    lab(F.M_PROFIT_TXT, bar_x0, TM + 2230, 230, "noteb", "gold", align="left", track=0.05, t_in=t7_store + 0.25)
    lab(F.M_REST_TXT, bar_x0 + bar_w, TM + 2230, 230, "noteb", "mute", align="right", track=0.05, t_in=L(7) + 0.1)
    lab(F.RANGE_TXT, mx, TM + 3450, 760, "fig", "gold", t_in=L(7) + 0.1, t_land=t7_seventy, max_w=3300)
    lab(F.M_LABEL_TXT, mx, TM + 3870, 240, "noteb", "cream", track=0.05, max_w=3300, t_in=t7_seventy + 0.15)
    lab(F.M_NOTE_TXT, mx, TM + 4190, 175, "note", "mute", track=0.04, max_w=3300, t_in=t7_seventy + 0.3)

    # ============================================================ CR: what they cost (line 8)
    cx = XR
    base = TC + 3450
    h126 = 2200.0
    h21 = h126 * F.CR_SMALL / F.CR_LARGE
    lab(F.CR_HEAD_TXT, cx, TC + 430, 300, "noteb", "cream", track=0.05, max_w=3300, t_in=L(8) - 0.05)
    add(PriceTag(cx - 760, base, 1150, h126, L(8) + 0.1, t8_twenty - 0.05, side="left"))
    add(PriceTag(cx + 760, base, 1150, h21, t8_twenty - 0.05, t8_twenty + 0.2, side="right"))
    lab(F.LARGE_TXT, cx - 760, base - h126 - 110, 560, "fig", "gold", t_in=L(8) + 0.1, t_land=t8_twenty)
    lab(F.SMALL_TXT, cx + 760, base - h21 - 110, 440, "fig", "cream", t_in=t8_twenty + 0.2)
    for x_, txt, st, t_ in ((cx - 760, F.CR_LARGE_LAB_TXT, "cream", L(8) + 0.35), (cx + 760, F.CR_SMALL_LAB_TXT, "mute", t8_twenty + 0.25)):
        w1, w2 = txt.split(" ")
        lab(w1, x_, base + 350, 230, "noteb", st, track=0.06, t_in=t_)
        lab(w2, x_, base + 630, 230, "noteb", st, track=0.06, t_in=t_)
    lab(F.CR_SRC_TXT, cx, TC + 4480, 185, "note", "mute", track=0.05, t_in=t8_cons + 0.1)

    # ============================================================ FTC: the warranty you already have (line 9)
    fx = XR
    A_rect = (fx - 1375, TF + 150, fx + 1075, TF + 2850)
    off = (300.0, 650.0)
    B_rect = (A_rect[0] + off[0], A_rect[1] + off[1], A_rect[2] + off[0], A_rect[3] + off[1])
    rows_y = [TF + 1150 + 290 * i for i in range(5)]
    rows_xA = (A_rect[0] + 520, A_rect[2] - 180)
    rows_xB = (rows_xA[0], rows_xA[1])                           # same world place once B has slid home
    cardA = add(WarrantyCard(A_rect, F.FTC_MAKER_TXT, F.FTC_MAKER_SUB_TXT, L(9) - 0.05, rows_y, rows_xA, t_hi=t9_same - 0.1))
    cardB = add(WarrantyCard(B_rect, F.FTC_EXT_TXT, F.FTC_EXT_SUB_TXT, L(9) - 0.05, rows_y, rows_xB,
                             slide=(t9_maker - 0.05, t9_same - 0.25, 2600.0, 0.0), glass=0.9, title_at="bottom",
                             t_hi=t9_same - 0.1, z=32))
    tA = lab(F.FTC_MAKER_TXT, (A_rect[0] + A_rect[2]) / 2, TF + 470, 250, "noteb", "ink", track=0.04, t_in=L(9) - 0.05, max_w=2200)
    sA = lab(F.FTC_MAKER_SUB_TXT, (A_rect[0] + A_rect[2]) / 2, TF + 720, 190, "note", "inkmute", track=0.06, t_in=L(9))
    t_bh = (t9_maker - 0.05) + 0.6 * ((t9_same - 0.25) - (t9_maker - 0.05))      # card B is ~94 % home
    tB = lab(F.FTC_EXT_TXT, (B_rect[0] + B_rect[2]) / 2, B_rect[3] - 440, 250, "noteb", "ink", track=0.04, t_in=t_bh, max_w=2200)
    sB = lab(F.FTC_EXT_SUB_TXT, (B_rect[0] + B_rect[2]) / 2, B_rect[3] - 190, 190, "noteb", "inkred", track=0.06, t_in=t_bh + 0.05)
    for it in (tB, sB):
        it.parent = cardB
        it.z = 75
    for it in (tA, sA):
        it.z = 31
    lab(F.FTC_QUOTE_TXT[0], fx, TF + 3950, 215, "note", "cream", track=0.03, max_w=3300, t_in=t9_same - 0.1)
    lab(F.FTC_QUOTE_TXT[1], fx, TF + 4250, 215, "note", "cream", track=0.03, max_w=3300, t_in=t9_same)
    lab(F.FTC_SRC_TXT, fx, TF + 4530, 175, "note", "mute", track=0.05, t_in=t9_same + 0.1)

    # ============================================================ FUND: skip it, fund your own repairs (line 10)
    ux = XL
    W_rect = (ux - 1350, TU + 250, ux + 1350, TU + 1550)
    wc = add(WarrantyCard(W_rect, F.FTC_EXT_TXT, "", L(10) - 0.1, [TU + 950 + 240 * i for i in range(3)],
                          (W_rect[0] + 380, W_rect[2] - 200)))
    wt = lab(F.FTC_EXT_TXT, ux, TU + 640, 240, "noteb", "ink", track=0.04, t_in=L(10) - 0.1)
    wt.z = 35
    lab(F.USUALLY_TXT, ux + 420, TU + 1880, 240, "noteb", "red", track=0.1, t_in=L(10) + 0.02)
    add(Stamp(F.SKIP_TXT, ux + 420, TU + 1060, 500, t10_skip - 0.05, rot=-9.0))
    slot_y = TU + 2470
    add(Tin((ux - 1450, TU + 2150, ux + 1450, TU + 4250), slot_y, (ux - 1180, TU + 2860, ux + 1180, TU + 3990), L(10) - 0.1,
            t10_repair - 0.15))
    heap = [(-950, 1000), (-760, 1060), (-1110, 1130), (-900, 1230), (-700, 1260), (-1030, 1330), (-820, 1400)]
    add(Coins([(ux + dx_, TU + dy_) for dx_, dy_ in heap], (ux, slot_y), t10_money - 0.35, t10_money - 0.05))
    lab(F.FUND_TXT, ux, TU + 3480, 330, "sign", "ink", track=0.03, max_w=2200, t_in=t10_repair + 0.05)
    lab(F.FUND_SUB_TXT, ux, TU + 3810, 220, "noteb", "inkred", track=0.1, t_in=t10_repair + 0.2)

    # ============================================================ CARD: check your card (line 11)
    kx = XL
    add(Gift(kx - 1120, TK + 880, 900, -8.0, t11_hol - 0.05))
    pc = add(PlainCard(kx + 250, TK + 1950, 2700, 3.0, t11_check - 0.2, t11_some - 0.1))
    face = lab(F.CARD_FACE_TXT, kx + 250 - 1000, TK + 1950 + 620, 170, "noteb", "mute", align="left", track=0.12, t_in=t11_check)
    face.parent = pc
    lab(F.CARD_HEAD_TXT, kx, TK + 3420, 290, "noteb", "gold", track=0.04, max_w=3300, t_in=t11_credit)
    lab(F.CARD_SUB_TXT, kx, TK + 3800, 240, "noteb", "cream", track=0.04, max_w=3300, t_in=t11_some)
    lab(F.CARD_TERMS_TXT, kx, TK + 4120, 180, "note", "mute", track=0.05, t_in=t11_some + 0.2)

    # ============================================================ FAIR: the exception (line 12)
    rx = XL
    F_rect = (rx - 1400, TR + 250, rx + 1400, TR + 3550)
    fc = add(FlipCard(F_rect, L(12) - 0.2, L(12) + 0.05))
    for txt, y, s, font, st, t_ in ((F.FAIR_HEAD_TXT, TR + 820, 300, "sign", "ink", L(12)),
                                    (F.FAIR_L1_TXT, TR + 1650, 330, "noteb", "ink", L(12)),
                                    (F.FAIR_L2_TXT, TR + 2050, 330, "noteb", "ink", L(12)),
                                    (F.FAIR_L3_TXT, TR + 2800, 300, "noteb", "inkgold", t12_then)):
        it = lab(txt, rx, y, s, font, st, track=0.04, max_w=2400, t_in=t_)
        it.parent = fc
        it.z = 72
    add(Glyph(lambda c, a: c.drawLine(rx - 1000, TR + 1050, rx + 1000, TR + 1050, paint(GOLD_D, a, stroke=12)),
              skia.Rect.MakeLTRB(rx - 1200, TR + 900, rx + 1200, TR + 1200), L(12) + 0.3))
    add(Glyph(lambda c, a: phone_glyph(c, rx - 1500, TR + 3950, 300, a), skia.Rect.MakeLTRB(rx - 1800, TR + 3600, rx - 1200, TR + 4300),
              t12_then + 0.25))
    lab(F.FAIR_PHONE_TXT, rx + 150, TR + 4020, 200, "note", "mute", track=0.04, max_w=3000, t_in=t12_then + 0.25)

    # ============================================================ the gold thread round the table
    gold_thread((XL, TA + 5150), (XL, TS + 40), L(2) - 0.55, bend=220)                 # A -> S
    gold_thread((XL + 1780, TS + 2700), (XR - 1780, TQ + 2700), L(3) - 0.6, bend=-160)  # S -> Q
    gold_thread((XR, TQ + 40), (XR, TG + 6800), L(4) - 0.55, bend=120)                  # Q -> G
    gold_thread((XR - 1400, TG + 80), (XR - 1400, TM + 4400), L(7) - 0.6, bend=-200)    # G -> M
    gold_thread((XR, TM + 40), (XR, TC + 4650), L(8) - 0.6, bend=200)                   # M -> CR
    gold_thread((XR, TC + 40), (XR, TF + 4700), L(9) - 0.6, bend=-200)                  # CR -> FTC
    gold_thread((XR - 1780, TF + 2200), (XL + 1780, TU + 2200), L(10) - 0.6, bend=180)  # FTC -> FUND
    gold_thread((XL, TU + 4500), (XL, TK + 150), L(11) - 0.6, bend=-200)                # FUND -> CARD
    gold_thread((XL, TK + 4300), (XL, TR + 120), L(12) - 0.6, bend=200)                 # CARD -> FAIR
    gold_thread((XL + 1500, TR + 4250), (XL + 1500, TA + 120), L(13) + 0.1, bend=-200, dur_=0.9)   # FAIR -> A

    # ============================================================ camera
    boxA = (XL - 1750, TA + 0, XL + 1750, TA + 4950)
    boxS = (XL - 1750, TS + 0, XL + 1750, TS + 4900)
    boxQ = (XR - 1750, TQ + 0, XR + 1750, TQ + 3850)
    boxG4 = (XR - 1750, TG + 1800, XR + 1750, TG + 6700)
    boxG5 = (XR - 1750, TG + 150, XR + 1750, TG + 6700)
    boxG6 = (XR - 1750, TG + 150, XR + 1750, TG + 4800)
    boxM = (XR - 1750, TM + 0, XR + 1750, TM + 4300)
    boxC = (XR - 1750, TC + 0, XR + 1750, TC + 4550)
    boxF = (XR - 1750, TF + 0, XR + 1750, TF + 4600)
    boxU = (XL - 1750, TU + 0, XL + 1750, TU + 4350)
    boxK = (XL - 1750, TK + 200, XL + 1750, TK + 4200)
    boxR = (XL - 1750, TR + 150, XL + 1750, TR + 4200)
    boxWide = (XL - 2100, TR - 400, XR + 2100, TA + 5400)
    z0 = frame(0.0, *boxA, rot=-0.1, strength=0.22, light=(XL, TA + 2600))
    frame(t1_seventy + 0.1, *boxA, rot=-0.06, k=1.015, strength=0.22, light=(XL, TA + 2300))
    frame(E(1) + 0.02, *boxA, rot=-0.02, k=1.03, strength=0.22, light=(XL, TA + 4300))
    frame(L(2) + 0.35, *boxS, rot=0.08, strength=0.22)
    frame(E(2) + 0.05, *boxS, rot=0.05, k=1.025, strength=0.22, light=(XL, TS + 3000))
    frame(L(3) + 0.35, *boxQ, rot=-0.08, strength=0.22)
    frame(E(3) + 0.05, *boxQ, rot=-0.05, k=1.025, strength=0.22, light=(XR, TQ + 2600))
    frame(L(4) + 0.35, *boxG4, rot=0.08, strength=0.22)
    frame(t4_eight + 0.2, *boxG4, rot=0.05, k=1.015, strength=0.22)
    frame(t5_real + 0.1, *boxG4, rot=0.03, k=1.025, strength=0.22, light=(XR, TG + 4800))
    frame(t_go + 0.35, *boxG5, rot=-0.02, strength=0.16, light=(XR, TG + 3500))
    frame(E(5) + 0.02, *boxG5, rot=-0.05, k=1.02, strength=0.16, light=(XR, TG + 3500))
    frame(L(6) + 0.4, *boxG6, rot=-0.06, strength=0.2, light=(XR, TG + 2200))
    frame(E(6) + 0.02, *boxG6, rot=-0.03, k=1.025, strength=0.2, light=(XR, TG + 2200))
    frame(L(7) + 0.35, *boxM, rot=0.08, strength=0.22)
    frame(E(7) + 0.05, *boxM, rot=0.05, k=1.025, strength=0.22, light=(XR, TM + 3000))
    frame(L(8) + 0.35, *boxC, rot=-0.08, strength=0.22)
    frame(E(8) + 0.05, *boxC, rot=-0.05, k=1.025, strength=0.22)
    frame(L(9) + 0.35, *boxF, rot=0.08, strength=0.22)
    frame(E(9) + 0.05, *boxF, rot=0.05, k=1.025, strength=0.22)
    frame(L(10) + 0.35, *boxU, rot=-0.08, strength=0.22)
    frame(E(10) + 0.05, *boxU, rot=-0.05, k=1.025, strength=0.22, light=(XL, TU + 3000))
    frame(L(11) + 0.35, *boxK, rot=0.08, strength=0.22)
    frame(E(11) + 0.05, *boxK, rot=0.05, k=1.025, strength=0.22)
    frame(L(12) + 0.35, *boxR, rot=-0.08, strength=0.22)
    frame(E(12) + 0.02, *boxR, rot=-0.05, k=1.02, strength=0.22)
    frame(L(13) + 0.75, *boxWide, rot=-0.06, strength=0.08, radius=1.4 * FH / 0.3, light=(0, TA))
    frame(L(13) + 1.25, *boxWide, rot=-0.08, k=1.03, strength=0.08, radius=1.4 * FH / 0.3, light=(0, TA))
    t_A = hold0 - 0.06
    frame(t_A, *boxA, rot=-0.1, strength=0.22, light=(XL, TA + 2600))

    def wob(t):
        hx = 7 * math.sin(t * 0.83 + 1.3) + 4 * math.sin(t * 1.71 + 0.2) + 2.5 * math.sin(t * 3.3)
        hy = 6 * math.sin(t * 0.67 + 2.1) + 3.5 * math.sin(t * 1.93 + 1.1) + 2 * math.sin(t * 2.9 + 0.5)
        hr = 0.12 * math.sin(t * 0.51 + 0.4) + 0.05 * math.sin(t * 1.37)
        return hx, hy, hr
    k0 = [k for k in film.cam_keys if k[0] == 0.0][0]
    w0 = wob(0.0)
    n0 = int(math.ceil((dur - 0.6) * 30))
    hold = [n / 30 for n in range(n0, int(math.floor(dur * 30)) + 1)] + [dur]
    assert L(13) + 1.4 < t_A < hold[0] - 0.05, ("no room for the loop", L(13), t_A, hold[0])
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
    assert t_home1 + 0.3 < hold0 and ball.pos(hold0) == BALL_A, ("the ball is not home before the loop", t_home1, hold0)

    add(Band(0.655, False))
    add(Band(0.061, True, soft=0.014))
    add(Disclaimer([F.DISCLAIMER_TXT]))

    film.cue("boom", t5_thirteen + 0.02, 0.12)
    film.cue("riser", t_go - 0.6, 0.1, dur=0.9)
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
    film._hits = dict(t0=0.0, l1=E(1) - 0.2, l2=t2_elec + 0.6, l3=t3_quarter + 0.5, l4=t4_eight + 0.5, l5a=t_go1,
                      l5=t5_thirteen + 0.4, l6=t6_repairs + 0.3, l7=t7_seventy + 0.5, l8=min(t8_twenty + 0.8, E(8) - 0.05), l9=t9_same + 0.4,
                      l10=t10_repair + 0.5, l11=t11_some + 0.6, l12=t12_then + 0.5, l13=L(13) + 1.0, end=dur - 0.2)
    film._timing_report = T.report()
    film._boxes = dict(A=boxA, S=boxS, Q=boxQ, G4=boxG4, G5=boxG5, G6=boxG6, M=boxM, C=boxC, F=boxF, U=boxU, K=boxK,
                       R=boxR, WIDE=boxWide)
    return film
