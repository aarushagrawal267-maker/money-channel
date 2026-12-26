"""143: JAPAN'S STOCK MARKET TOOK 34 YEARS TO RECOVER. WHY?  Vertical Short (1080x1920) on this film's own world,
THE HANGING SCROLL (make_board.py textures): a dark clay-plastered alcove at night, warm light from a paper lantern
below, and three hanging scrolls on a dark wooden rail, mounted in moss-green brocade with gold shippo circles, washi
paper, black lacquer rollers. Everything is painted in sumi ink, with vermilion seals and gold leaf.

  THE CHART   the centre scroll is a chart of the Nikkei 225's daily closes, from the record close of 29 Dec 1989 to
              the first close above it, 22 Feb 2024. TIME RUNS DOWN THE SCROLL (TRUE SCALE: 1 year = 400 world px, so
              the 34 years are 13,660 px of paper the camera travels down) and points run across (0 to 40,000). The
              1989 record is a strip of gold leaf laid straight down the scroll; a vermilion seal stamps every year as
              the brush line passes it; a grey ink wash fills the gap between the line and the gold strip.
  FRAME 0     the top of that scroll: JAPAN'S NIKKEI 225, a giant brush 34, YEARS, TO BEAT ITS 1989 RECORD, WHY?.
  THE STORY   down to the chart top: DEC 29, 1989 stamped, gold leaf glitters around the peak (the bubble); RECORD
              CLOSE, the gold strip is laid on 'record', 38,915.87 lands on 'thirty-nine'. 'Bursts': the gold flakes
              fall, the camera falls with the brush line through the years to the 2009 low: MAR 10, 2009, 7,054.98,
              -82% on 'eighty'. On down: the line climbs back and touches the gold strip: a vermilion circle, FEB 22,
              2024, 39,098.68 on 'twenty-four'. Pull back over the whole scroll: 34 YEARS brushed into the wash.
              Whip left: a second scroll unrolls: COMPANIES: STILL EARNING, THE PRICE (underlined on 'high'), IN YEARS
              OF PROFIT; TRUE SCALE ink squares, 1 square = 1 year's profit: 60 (1989) and 16 (2024). Whip right: the
              third scroll unrolls: THE LESSON, WATCH THE PRICE (a circle round PRICE), a grid of ink dots (MANY
              COUNTRIES x MANY YEARS), ALL AT ONE PEAK? with one big ink blot on a brush peak; on 'wait' back to the
              top of the centre scroll = the frame-0 key (the last 0.6 s held frame by frame, as 128-142).
  THE TYPE    Potta One (brush: 34, WHY?, -82%, the headings), Zen Old Mincho Black (data, dates, labels, the seals),
              Barlow Condensed Bold (sources, notes, the fixed lines). Every figure from facts.py; a figure appears
              whole on its spoken word, never rolling (a placeholder waits until then).
World units are 4K px at zoom 1; a vertical frame at zoom z shows 3840/z x 6827/z. Resting frames keep lettering between
7 % and 64 % of the height and 5 % and 88 % of the width; Band redraws the wall below 65.5 % and a dark fade above 6.1 %.
"""
import math
import pathlib
import sys
from datetime import date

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
from engine import (SAMPLING, Board, Film, Item, ease_in_out, ease_out_back, ease_out_cubic, paint,  # noqa: E402
                    partial_path, ramp, text_width)

# ------------------------------------------------------------------ the look
BG = (14, 11, 9)
DIM = (6, 5, 4)
SUMI = (22, 19, 17)              # sumi ink
SUMI_G = (112, 104, 96)          # thinned ink (notes)
WASH = (92, 94, 104)             # usuzumi wash
RED = (196, 48, 30)              # vermilion (seals, the brush circle)
RED_D = (168, 36, 24)            # vermilion as type on washi
GOLD = (214, 172, 82)
GOLD_L = (255, 226, 150)
PAPER = (236, 228, 208)
WOOD = (40, 26, 18)
LACQ = (14, 10, 9)
WHITE = (250, 244, 232)
LAMP = (255, 196, 128)

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.08, 0.64        # a framed box sits between 8 % and 64 % of the height
LEFT_F, RIGHT_F = 0.06, 0.865    # ... and between 6 % and 86.5 % of the width

# ------------------------------------------------------------------ geography (world px, y down)
PAPER_W = 3400.0                 # the centre scroll's paper
MOUNT = 260.0                    # brocade each side
HPW = PAPER_W / 2
CT = 7000.0                      # the chart's top row: 29 Dec 1989
X0, CW = -1140.0, 2640.0         # value 0 at X0, F.AXIS_MAX at X0 + CW
SIDE_W = 3000.0                  # the side scrolls' paper
SIDE_M = 220.0
SIDE_H = 6400.0
XLS, XRS = -5400.0, 5400.0       # side scroll centres
RAIL_Y = -1700.0

LOOP = None
PEAK = F.RECORD_1989_DATE


def X(v):
    return X0 + v / F.AXIS_MAX * CW


def Y(d):
    """Row of a date (or of days after the peak)."""
    days = d if isinstance(d, (int, float)) else (d - PEAK).days
    return CT + days / 365.25 * F.YEAR_PX


XR = X(F.RECORD_1989)            # the gold strip
RA = XR - 95.0                   # right edge of the labels beside it
D_LOW = (F.LOW_2009_DATE - PEAK).days
D_END = (F.RECORD_2024_DATE - PEAK).days
Y_LOW, Y_END = Y(D_LOW), Y(D_END)
PB = Y_END + 1350.0              # the centre scroll's paper bottom

# ------------------------------------------------------------------ helpers (as in films 120-142)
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
    side = int(min(full, max(64, full * res.scale / 0.28)))
    return load_img(res, f"{name}_{side}", res.prep / f"{name}.png", side)


def tile_rect(c, img, rect, tw_, ox=0.0, oy=0.0, p=None, th_=None):
    """Cover rect with copies of img, each tw_ world px wide (drawImageRect tiles, never an image shader)."""
    th_ = th_ or tw_ * img.height() / img.width()
    c.save()
    c.clipRect(rect, skia.ClipOp.kIntersect, True)
    x0 = math.floor((rect.left() - ox) / tw_) * tw_ + ox
    y0 = math.floor((rect.top() - oy) / th_) * th_ + oy
    y = y0
    while y < rect.bottom():
        x = x0
        while x < rect.right():
            c.drawImageRect(img, skia.Rect.MakeXYWH(x, y, tw_ + 0.5, th_ + 0.5), SAMPLING, p)
            x += tw_
        y += th_
    c.restore()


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


def pop_scale(t, t_in, dur=0.3, s0=0.55):
    if t_in <= 0:
        return 1.0
    u = ramp(t, t_in, dur)
    return s0 + (1 - s0) * ease_out_back(u, 2.2)


def brush(path, c, w, rgb, a, bleed=0.22):
    """A sumi stroke: a soft bleed into the paper under a solid core."""
    if a <= 0.01:
        return
    if bleed:
        c.drawPath(path, paint(rgb, bleed * a, stroke=w * 2.1, blur=w * 0.55))
    p = paint(rgb, 0.95 * a, stroke=w)
    p.setStrokeCap(skia.Paint.kRound_Cap)
    p.setStrokeJoin(skia.Paint.kRound_Join)
    c.drawPath(path, p)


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


class Label(It):
    """A line of lettering painted on the paper. style: 'ink' (sumi), 'red' (vermilion), 'grey' (thinned ink),
    'gold'. anim: 'pop' (lands with a little overshoot), 'fade', 'wipe' (written left to right). A figure may wait as
    a placeholder `ph` from t_in until t_land, when it lands whole with a jolt; it never shows any other number."""
    z = 70
    RGB = {"ink": SUMI, "red": RED_D, "grey": SUMI_G, "gold": (176, 128, 40), "white": WHITE}

    def __init__(self, text, x, y, size, font="minb", style="ink", rgb=None, t_in=-5.0, align="center", track=0.0,
                 t_land=None, ph=None, max_w=None, sound=None, t_out=None, z=None, anim="pop", pulse=(),
                 ph_rgb=None, dur=None, bleed=0.0):
        super().__init__(t_in, t_out, z, True)
        self.text, self.x, self.y, self.size, self.font, self.style = text, x, y, size, font, style
        self.rgb = rgb or self.RGB.get(style, SUMI)
        self.align, self.track, self.t_land, self.max_w, self.sound = align, track, t_land, max_w, sound
        self.ph, self.anim, self.pulse = ph, anim, pulse
        self.ph_rgb = ph_rgb or (176, 166, 150)
        self.bleed = bleed
        self.dur = dur or (0.3 if anim == "pop" else 0.3 if anim == "wipe" else 0.22)

    def sz(self, res):
        if self.max_w:
            w = max(tw(res, s, 1000, self.font, self.track) for s in ([self.text] + ([self.ph] if self.ph else [])))
            return min(self.size, self.max_w / max(1e-6, w) * 1000)
        return self.size

    def box(self, res, text=None):
        text = text or self.text
        s = self.sz(res)
        w = tw(res, text, s, self.font, self.track)
        x0 = self.x - (w / 2 if self.align == "center" else w if self.align == "right" else 0)
        desc = 0.26 if any(ch in text for ch in "gjpqy,()$\u2019") else 0.05
        top = cap_h(res, self.font, s) * (1.1 if any(ch in text for ch in "?%\"'$#*+\u2212") else 1.0)
        return x0, self.y - top, x0 + w, self.y + s * desc

    def bounds(self, res):
        x0, y0, x1, y1 = self.box(res)
        return skia.Rect.MakeLTRB(x0 - 900, y0 - 900, x1 + 900, y1 + 1200)

    def cues(self):
        out = []
        if self.t_land is not None and self.t_land > 0:
            out.append((self.sound or "impact", self.t_land, 0.2, {}))
            if self.ph and self.t_in > 0:
                out.append(("click", self.t_in, 0.08, {}))
        elif self.t_in > 0 and self.sound != "none":
            out.append((self.sound or ("marker" if self.anim == "wipe" else "pop" if self.anim == "pop" else "click"),
                        self.t_in, 0.1, {}))
        return out

    def ink(self, c, res, text, x, y, s, a, rgb):
        if a <= 0.01:
            return
        if self.bleed:
            dtext(c, res, text, x, y, s, self.font, paint(rgb, self.bleed * a, blur=s * 0.03), self.track, self.align)
        dtext(c, res, text, x, y, s, self.font, paint(rgb, 0.96 * a), self.track, self.align)

    def state(self, t):
        if self.t_land is None:
            return self.text, self.rgb, None
        if t < self.t_land:
            return (self.ph, self.ph_rgb, None) if self.ph else None
        return self.text, self.rgb, self.t_land

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        st = self.state(t)
        if st is None:
            return
        text, rgb, jolt = st
        if self.t_in > 0 and t < self.t_in:
            return
        s = self.sz(res)
        c.save()
        x0, y0, x1, y1 = self.box(res, text)
        cx_, cy_ = (x0 + x1) / 2, (y0 + y1) / 2
        sc = 1.0
        if self.t_in > 0 and t < self.t_in + self.dur and (jolt is None or self.ph is None):
            if self.anim == "pop":
                sc = pop_scale(t, self.t_in, self.dur)
                a *= min(1.0, (t - self.t_in) / 0.07)
            elif self.anim == "wipe":
                u = (t - self.t_in) / self.dur
                c.clipRect(skia.Rect.MakeLTRB(x0 - s, y0 - s, x0 + (x1 - x0 + s * 0.3) * ease_in_out(u), y1 + s))
            else:
                a *= ease_in_out((t - self.t_in) / self.dur)
        if jolt is not None and t < jolt + 0.24:
            u = (t - jolt) / 0.24
            sc *= 1.14 - 0.14 * ease_out_cubic(u)
        for tp in self.pulse:
            if tp <= t < tp + 0.34:
                u = (t - tp) / 0.34
                sc *= 1 + 0.06 * math.sin(math.pi * u)
        if sc != 1.0:
            c.translate(cx_, cy_); c.scale(sc, sc); c.translate(-cx_, -cy_)
        self.ink(c, res, text, self.x, self.y, s, a, rgb)
        c.restore()


class Wall(Board):
    """The alcove wall: tiled clay plaster, a warm pool of lantern light from below left, darker towards the top."""
    z = -100

    def __init__(self):
        super().__init__("clay.png", BOARD.CLAY_W)

    def draw(self, c, res, t):
        v = res.view
        tile_rect(c, tex(res, "clay", 1024), v, BOARD.CLAY_W, 0, 0)
        g = rad(-2600, 16000, 19000, [(255, 176, 104, 70), (255, 160, 90, 26), (0, 0, 0, 0)], [0.0, 0.5, 1.0])
        g.setBlendMode(skia.BlendMode.kScreen)
        c.drawRect(v, g)
        c.drawRect(v, lin(0, -3000, 0, PB + 3000, [(0, 0, 0, 120), (0, 0, 0, 40), (0, 0, 0, 60)], [0.0, 0.5, 1.0]))


class Rail(It):
    """The dark wooden rail the scrolls hang from, with a brass hook over each scroll."""
    z = -60

    def __init__(self, xs):
        super().__init__(-5.0, None, None, False)
        self.xs = xs

    def bounds(self, res):
        return skia.Rect.MakeLTRB(-12000, RAIL_Y - 600, 12000, RAIL_Y + 900)

    def draw(self, c, res, t):
        r = skia.Rect.MakeLTRB(-12000, RAIL_Y, 12000, RAIL_Y + 230)
        c.drawRect(r.makeOffset(0, 60), paint((0, 0, 0), 0.6, blur=60))
        c.drawRect(r, lin(0, RAIL_Y, 0, RAIL_Y + 230, [(70, 48, 32), (44, 29, 20), (26, 17, 12)]))
        c.drawLine(-12000, RAIL_Y + 12, 12000, RAIL_Y + 12, paint((120, 86, 58), 0.5, stroke=6))
        for x in self.xs:
            p = skia.Path()
            p.moveTo(x, RAIL_Y + 200); p.lineTo(x, RAIL_Y + 330)
            p.quadTo(x, RAIL_Y + 420, x + 70, RAIL_Y + 400)
            c.drawPath(p, paint((176, 136, 70), 1.0, stroke=22))


class Scroll(It):
    """A hanging scroll on the rail: the cord to the hook, the top stick and two hanging strips (futai), the brocade
    mount (tiled silk) with thin gold strips above and below the paper (ichimonji), the washi paper, the lower mount
    and the roller with black lacquer ends. t_unroll > 0: rolled up at first (a fat roll under the top silk), it
    unrolls down over dur."""
    z = -40

    def __init__(self, cx, pw, ph, mount, t_unroll=-5.0, dur=0.9, seed=0, top_silk=900.0, bot_silk=1000.0):
        super().__init__(-5.0, None, None, t_unroll > 0)
        self.cx, self.pw, self.ph, self.mount, self.t_unroll, self.dur, self.seed = cx, pw, ph, mount, t_unroll, dur, seed
        self.top_silk, self.bot_silk = top_silk, bot_silk

    def unrolled(self, t):
        if self.t_unroll <= 0:
            return 1.0
        return ease_out_cubic(ramp(t, self.t_unroll, self.dur))

    def bounds(self, res):
        w = self.pw / 2 + self.mount + 600
        return skia.Rect.MakeLTRB(self.cx - w, RAIL_Y - 200, self.cx + w, self.ph + self.bot_silk + 800)

    def cues(self):
        return [("slide", self.t_unroll, 0.22, {})] if self.t_unroll > 0 else []

    def draw(self, c, res, t):
        cx, hw, M = self.cx, self.pw / 2, self.mount
        x0, x1 = cx - hw - M, cx + hw + M
        y_top = -self.top_silk
        u = self.unrolled(t)
        # hanging cord: hook -> both ends of the top stick
        cord = skia.Path()
        cord.moveTo(x0 + 260, y_top - 40); cord.lineTo(cx, RAIL_Y + 400); cord.lineTo(x1 - 260, y_top - 40)
        c.drawPath(cord, paint((150, 120, 70), 0.9, stroke=14))
        bottom = self.ph * u                                         # paper bottom so far
        y1 = bottom + self.bot_silk * (0.25 + 0.75 * u)
        mount = skia.Rect.MakeLTRB(x0, y_top, x1, y1)
        c.drawRect(mount.makeOffset(50, 80), paint((0, 0, 0), 0.6, blur=90))
        tile_rect(c, tex(res, "silk", 512), mount, BOARD.SILK_W, x0 + 97 * self.seed, y_top)
        c.drawRect(mount, lin(x0, 0, x1, 0, [(0, 0, 0, 70), (255, 230, 190, 14), (0, 0, 0, 90)], [0.0, 0.45, 1.0]))
        # gold strips (ichimonji) above and below the paper
        gp = skia.Paint(AntiAlias=True); gp.setAlphaf(0.8)
        for yy in (-150.0, bottom + 30):
            r = skia.Rect.MakeLTRB(cx - hw - 40, yy, cx + hw + 40, yy + 120)
            tile_rect(c, tex(res, "gold", 512), r, BOARD.GOLD_W * 0.6, cx, yy, gp)
            c.drawRect(r, paint((60, 40, 10), 0.25))
        # the paper
        if bottom > 1:
            r = skia.Rect.MakeLTRB(cx - hw, 0, cx + hw, bottom)
            c.drawRect(r.makeOffset(0, 14), paint((0, 0, 0), 0.35, blur=18))
            tile_rect(c, tex(res, "washi", 1024), r, BOARD.WASHI_W, cx - hw + 311 * self.seed, 173 * self.seed)
            c.drawRect(r, lin(cx - hw, 0, cx + hw, 0, [(70, 50, 30, 46), (0, 0, 0, 0), (0, 0, 0, 0), (60, 40, 24, 54)],
                              [0.0, 0.12, 0.88, 1.0]))
        # top stick and hanging strips
        c.drawRect(skia.Rect.MakeLTRB(x0 - 30, y_top - 70, x1 + 30, y_top + 10), paint(WOOD))
        c.drawLine(x0 - 30, y_top - 60, x1 + 30, y_top - 60, paint((90, 64, 44), 0.6, stroke=8))
        for fx in (-0.42, 0.42):
            fxp = cx + fx * (hw + M) * 0.62
            r = skia.Rect.MakeLTRB(fxp - 70, y_top + 10, fxp + 70, -170)
            c.drawRect(r.makeOffset(16, 24), paint((0, 0, 0), 0.45, blur=20))
            tile_rect(c, tex(res, "silk", 512), r, BOARD.SILK_W * 0.6, fxp, y_top)
            for yy in (r.top() + 40, r.bottom() - 60):
                c.drawRect(skia.Rect.MakeLTRB(r.left(), yy, r.right(), yy + 22), paint(GOLD, 0.7))
        # the roller (or the roll, while rolled up)
        ry = y1
        rr = 85 + 120 * (1 - u)                                     # the roll is fat while the paper is wound on it
        c.drawRect(skia.Rect.MakeLTRB(x0 - 10, ry - rr, x1 + 10, ry + rr).makeOffset(30, 50), paint((0, 0, 0), 0.5, blur=50))
        c.drawRect(skia.Rect.MakeLTRB(x0 - 10, ry - rr, x1 + 10, ry + rr),
                   lin(0, ry - rr, 0, ry + rr, [(60, 44, 30), (120, 92, 64), (46, 32, 22)], [0.0, 0.35, 1.0]))
        if u < 0.999:                                               # wound washi showing on the roll
            c.drawRect(skia.Rect.MakeLTRB(cx - hw, ry - rr * 0.9, cx + hw, ry + rr * 0.9),
                       lin(0, ry - rr, 0, ry + rr, [(190, 182, 164), (240, 233, 214), (170, 160, 142)], [0.0, 0.4, 1.0]))
        for sx in (x0 - 150, x1 + 10):
            k = skia.Rect.MakeLTRB(sx, ry - 115, sx + 140, ry + 115)
            c.drawRoundRect(k, 40, 40, lin(0, ry - 115, 0, ry + 115, [(40, 30, 28), (16, 12, 11), (4, 3, 3)]))
            c.drawRoundRect(skia.Rect.MakeLTRB(sx + 20, ry - 95, sx + 120, ry - 50), 20, 20, paint((255, 240, 220), 0.12))


class Grid(It):
    """The chart's frame on the centre scroll: the value axis (a thin ink rule at 0 with a tick per year), faint
    vertical guides at 10,000 / 20,000 / 30,000, their labels along the top (and repeated where the line is clear)."""
    z = 20

    def __init__(self, repeat_rows):
        super().__init__(-5.0, None, None, False)
        self.rows = repeat_rows

    def bounds(self, res):
        return skia.Rect.MakeLTRB(X0 - 900, CT - 1600, XR + 600, Y_END + 600)

    def draw(self, c, res, t):
        guide = paint((150, 140, 128), 0.55, stroke=7)
        for v in (10_000, 20_000, 30_000):
            c.drawLine(X(v), CT + 140, X(v), Y_END + 300, guide)
        c.drawLine(X0, CT - 1000, X0, Y_END + 300, paint(SUMI, 0.6, stroke=9))
        tick = paint(SUMI, 0.55, stroke=8)
        for yr in range(1990, F.RECORD_2024_DATE.year + 1):
            yy = Y(date(yr, 1, 1))
            c.drawLine(X0 - 60, yy, X0, yy, tick)
        for v, s in zip((10_000, 20_000, 30_000), F.AXIS_TXT):
            c.drawLine(X(v), CT - 990, X(v), CT - 900, tick)
        f = paint(SUMI_G, 0.95)
        dtext(c, res, "0", X0, CT - 1060, 150, "minb", f, 0.0, "center")
        for v, s in zip((10_000, 20_000, 30_000), F.AXIS_TXT):
            dtext(c, res, s, X(v), CT - 1060, 150, "minb", f, 0.0, "center")
        for yy, v in self.rows:
            s = F.AXIS_TXT[[10_000, 20_000, 30_000].index(v)]
            dtext(c, res, s, X(v) + 30, yy, 120, "minb", paint(SUMI_G, 0.75), 0.0, "left")


class Line(It):
    """The brush line of daily closes from the peak, drawn to the head date hd(t) (days after the peak), with a
    small wet brush tip at the head while it moves. Also the wash between the line and the gold strip."""
    z = 40

    def __init__(self, pts, head, wash_a, width, t_in=-5.0):
        super().__init__(t_in, None, None, False)
        self.days = [d for d, _, _ in pts]
        self.pts = [skia.Point(x, y) for _, x, y in pts]
        self.head, self.wash_a, self.width = head, wash_a, width
        self.full = skia.Path.Polygon(self.pts, False)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(X0 - 200, CT - 300, XR + 300, Y_END + 300)

    def upto(self, d):
        k = int(np.searchsorted(self.days, d, side="right"))
        return max(1, k)

    def draw(self, c, res, t):
        d = self.head(t)
        k = self.upto(d)
        pts = self.pts[:k]
        wa = self.wash_a(t)
        if wa > 0.005 and k > 2:
            poly = list(pts) + [skia.Point(XR, pts[-1].y()), skia.Point(XR, pts[0].y())]
            c.drawPath(skia.Path.Polygon(poly, True), paint(WASH, wa))
        path = self.full if k >= len(self.pts) else skia.Path.Polygon(pts, False)
        brush(path, c, self.width(t), SUMI, 1.0, bleed=0.16)
        if 0 < d < self.days[-1] and k < len(self.pts):
            hx, hy = pts[-1].x(), pts[-1].y()
            c.drawCircle(hx, hy, 40, paint(SUMI, 0.35, blur=14))
            c.drawCircle(hx, hy, 26, paint(SUMI, 1.0))


class Strip(It):
    """The 1989 record: a strip of gold leaf laid straight down the scroll from the peak (t_in, over dur), with a
    slow shimmer moving down it."""
    z = 35

    def __init__(self, x, y0, y1, w, t_in, dur=0.7, width=None):
        super().__init__(t_in, None, None, True)
        self.x, self.y0, self.y1, self.w, self.dur = x, y0, y1, w, dur
        self.width = width or (lambda t: w)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 600, self.y0 - 600, self.x + 600, self.y1 + 600)

    def cues(self):
        return [("shimmer", self.t_in, 0.2, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        u = ease_in_out(ramp(t, self.t_in, self.dur))
        yb = self.y0 + (self.y1 - self.y0) * u
        w = self.width(t)
        r = skia.Rect.MakeLTRB(self.x - w / 2, self.y0, self.x + w / 2, yb)
        c.drawRect(r.makeOffset(6, 10), paint((60, 40, 10), 0.35, blur=10))
        tile_rect(c, tex(res, "gold", 512), r, BOARD.GOLD_W * 0.5, self.x - w / 2, self.y0)
        c.drawRect(r, lin(self.x - w / 2, 0, self.x + w / 2, 0,
                          [(255, 240, 200, 60), (0, 0, 0, 0), (80, 50, 10, 70)], [0.0, 0.45, 1.0]))
        ys = self.y0 + ((t * 2600.0) % (self.y1 - self.y0 + 3000)) - 1500
        if self.y0 < ys < yb:
            sp = lin(0, ys - 700, 0, ys + 700, [(255, 250, 220, 0), (255, 250, 220, 120), (255, 250, 220, 0)])
            sp.setBlendMode(skia.BlendMode.kScreen)
            c.drawRect(skia.Rect.MakeLTRB(r.left(), max(self.y0, ys - 700), r.right(), min(yb, ys + 700)), sp)


class Flakes(It):
    """Gold-leaf flakes scattered over the paper round the peak (the bubble): they settle in at t_in and fall off the
    scroll at t_fall (sliding down, turning, fading)."""
    z = 30

    def __init__(self, x0, y0, x1, y1, n, t_in, t_fall, avoid=(), seed=5):
        super().__init__(t_in, None, None, True)
        self.t_fall = t_fall
        rng = np.random.default_rng(seed)
        fl = []
        while len(fl) < n:
            x, y = rng.uniform(x0, x1), rng.uniform(y0, y1)
            if any(a[0] < x < a[2] and a[1] < y < a[3] for a in avoid):
                continue
            s = rng.uniform(40, 120)
            fl.append((x, y, s, rng.uniform(0, 90), rng.uniform(0.4, 1.0), rng.uniform(0, 0.25), rng.uniform(0.8, 1.6)))
        self.fl = fl
        self.r = (x0, y0, x1, y1)

    def bounds(self, res):
        x0, y0, x1, y1 = self.r
        return skia.Rect.MakeLTRB(x0 - 300, y0 - 300, x1 + 300, y1 + 3000)

    def cues(self):
        return [("shimmer", self.t_in, 0.14, {}), ("drop", self.t_fall, 0.12, {})]

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        gold = tex(res, "gold", 512)
        for i, (x, y, s, rot, k, lag, sp) in enumerate(self.fl):
            ti = self.t_in + lag
            if t < ti:
                continue
            a = ease_in_out(ramp(t, ti, 0.25))
            dy, dr = 0.0, 0.0
            tf = self.t_fall + lag * 0.6
            if t > tf:
                u = t - tf
                dy = 2200 * sp * u * u + 300 * u
                dr = 220 * u * (1 if i % 2 else -1)
                a *= 1 - ramp(t, tf + 0.35, 0.5)
            if a <= 0.01:
                continue
            c.save()
            c.translate(x, y + dy); c.rotate(rot + dr)
            pp = skia.Paint(AntiAlias=True); pp.setAlphaf(a * (0.75 + 0.25 * k))
            r = skia.Rect.MakeXYWH(-s / 2, -s * 0.4, s, s * 0.8)
            c.drawImageRect(gold, skia.Rect.MakeXYWH((i * 37) % 300, (i * 53) % 300, 120, 100), r, SAMPLING, pp)
            c.restore()


class Bubble(It):
    """The bubble: a soap bubble drawn in thin grey ink over the paper (a rim, a darker crescent below, two white
    highlights), gold flakes caught inside it. It swells in at t_in and bursts at t_pop: the rim splits into arcs that
    fly outwards and fade, with a spray of ink droplets."""
    z = 33

    def __init__(self, cx, cy, r, t_in, t_pop, seed=8):
        super().__init__(t_in, None, None, True)
        self.cx, self.cy, self.r, self.t_pop = cx, cy, r, t_pop
        rng = np.random.default_rng(seed)
        self.arcs = [(a, rng.uniform(18, 34), rng.uniform(0.8, 1.4)) for a in np.arange(0, 360, 30) + rng.uniform(-6, 6, 12)]
        self.drops = [(rng.uniform(0, 2 * math.pi), rng.uniform(0.9, 1.6), rng.uniform(10, 26)) for _ in range(26)]

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.cx - self.r * 2.2, self.cy - self.r * 2.2, self.cx + self.r * 2.2,
                                  self.cy + self.r * 2.2)

    def cues(self):
        return [("pop", self.t_pop, 0.3, {})]

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        cx, cy, r = self.cx, self.cy, self.r
        if t < self.t_pop:
            u = ease_out_back(ramp(t, self.t_in, 0.6), 1.6)
            rr = r * (0.3 + 0.7 * u) * (1 + 0.012 * math.sin(t * 5.0))
            a = min(1.0, ramp(t, self.t_in, 0.3))
            c.drawCircle(cx, cy, rr, paint((200, 196, 186), 0.18 * a))
            c.drawCircle(cx, cy, rr, paint((70, 66, 62), 0.55 * a, stroke=14))
            cres = skia.Path()
            cres.addArc(skia.Rect.MakeLTRB(cx - rr * 0.9, cy - rr * 0.9, cx + rr * 0.9, cy + rr * 0.9), 25, 130)
            c.drawPath(cres, paint((90, 86, 80), 0.35 * a, stroke=26, blur=8))
            c.drawOval(skia.Rect.MakeLTRB(cx - rr * 0.62, cy - rr * 0.7, cx - rr * 0.22, cy - rr * 0.48),
                       paint((255, 255, 250), 0.85 * a))
            c.drawCircle(cx - rr * 0.5, cy - rr * 0.32, rr * 0.06, paint((255, 255, 250), 0.8 * a))
            return
        u = t - self.t_pop
        a = 1 - ramp(t, self.t_pop + 0.1, 0.4)
        if a <= 0.01:
            return
        for ang, span, sp in self.arcs:
            d = r * (1 + 0.9 * sp * ease_out_cubic(min(1.0, u / 0.4)))
            p = skia.Path()
            p.addArc(skia.Rect.MakeLTRB(cx - d, cy - d, cx + d, cy + d), ang, span * (1 - 0.5 * min(1.0, u / 0.4)))
            c.drawPath(p, paint((70, 66, 62), 0.7 * a, stroke=14))
        for ang, dd, s_ in self.drops:
            d = r * dd * (1 + 0.6 * ease_out_cubic(min(1.0, u / 0.35)))
            c.drawCircle(cx + math.cos(ang) * d, cy + math.sin(ang) * d + 400 * u * u, s_, paint(SUMI, 0.8 * a))


class Seal(It):
    """A vermilion seal (hanko) stamped on the paper: a slightly irregular square or rectangle, worn ink, the text in
    white. Stamps in at t_in (drops a little large and settles)."""
    z = 60

    def __init__(self, text, cx, cy, w, h, size, t_in=-5.0, font="minb", sound="tick", gain=0.08, t_out=None,
                 lines=None, seed=0, pulse=None):
        super().__init__(t_in, t_out, None, True)
        self.pulse = pulse
        self.text, self.cx, self.cy, self.w, self.h, self.size, self.font = text, cx, cy, w, h, size, font
        self.sound, self.gain, self.lines, self.seed = sound, gain, lines, seed
        p = skia.Path()
        n = 5
        x0, y0, x1, y1 = cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2
        j = min(w, h) * 0.03
        p.moveTo(x0, y0)
        for i in range(1, n + 1):
            p.lineTo(x0 + w * i / n, y0 + (hsh(seed * 9 + i, 1) - 0.5) * j)
        for i in range(1, n + 1):
            p.lineTo(x1 + (hsh(seed * 9 + i, 2) - 0.5) * j, y0 + h * i / n)
        for i in range(n - 1, -1, -1):
            p.lineTo(x0 + w * i / n, y1 + (hsh(seed * 9 + i, 3) - 0.5) * j)
        for i in range(n - 1, 0, -1):
            p.lineTo(x0 + (hsh(seed * 9 + i, 4) - 0.5) * j, y0 + h * i / n)
        p.close()
        self.path = p

    def box(self, res):
        return self.cx - self.w / 2, self.cy - self.h / 2, self.cx + self.w / 2, self.cy + self.h / 2

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.cx - self.w, self.cy - self.h, self.cx + self.w, self.cy + self.h)

    def cues(self):
        return [(self.sound, self.t_in, self.gain, {})] if (self.t_in > 0 and self.sound) else []

    def draw(self, c, res, t):
        if self.t_in > 0 and t < self.t_in:
            return
        a = self.fade(t)
        if a <= 0.01:
            return
        u = 1.0 if self.t_in <= 0 else ramp(t, self.t_in, 0.14)
        sc = 1.25 - 0.25 * ease_out_cubic(u)
        a *= min(1.0, u * 2.5)
        if self.pulse is not None and self.pulse <= t < self.pulse + 0.35:
            sc *= 1 + 0.22 * math.sin(math.pi * (t - self.pulse) / 0.35)
        c.save()
        c.translate(self.cx, self.cy); c.scale(sc, sc); c.translate(-self.cx, -self.cy)
        pp = paint(RED, 0.92 * a)
        pp.setBlendMode(skia.BlendMode.kMultiply)
        c.drawPath(self.path, pp)
        c.drawPath(self.path, paint(RED, 0.25 * a, stroke=10))
        lines = self.lines or [self.text]
        s = self.size
        ch = cap_h(res, self.font, s)
        gap = s * 0.32
        tot = len(lines) * ch + (len(lines) - 1) * gap
        y = self.cy - tot / 2 + ch
        for ln in lines:
            ss = min(s, (self.w * 0.84) / max(1e-6, tw(res, ln, 1000, self.font)) * 1000)
            dtext(c, res, ln, self.cx, y - (ch - cap_h(res, self.font, ss)) / 2, ss, self.font,
                  paint((252, 240, 228), 0.95 * a), 0.0, "center")
            y += ch + gap
        # worn spots where the paper shows through
        for i in range(10):
            fx, fy = hsh(self.seed * 17 + i, 5), hsh(self.seed * 17 + i, 6)
            c.drawCircle(self.cx - self.w / 2 + fx * self.w, self.cy - self.h / 2 + fy * self.h,
                         min(self.w, self.h) * (0.015 + 0.02 * hsh(i, 7)), paint(PAPER, 0.5 * a))
        c.restore()


class Enso(It):
    """A brush circle (enso) drawn on in one stroke, thick at the start and thinning out, with a small gap."""
    z = 65

    def __init__(self, cx, cy, r, t_in, rgb=RED, w=46, dur=0.45, start=-70.0, sweep=330.0, sound="marker", ry=None):
        super().__init__(t_in, None, None, True)
        self.cx, self.cy, self.r, self.rgb, self.w, self.dur, self.start, self.sweep = cx, cy, r, rgb, w, dur, start, sweep
        self.sound, self.ry = sound, ry or r

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.cx - self.r - 400, self.cy - self.ry - 400, self.cx + self.r + 400,
                                  self.cy + self.ry + 400)

    def cues(self):
        return [(self.sound, self.t_in, 0.14, {})] if (self.t_in > 0 and self.sound) else []

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        a = self.fade(t)
        u = ease_out_cubic(ramp(t, self.t_in, self.dur))
        n = max(2, int(48 * u))
        for i in range(n):
            a0 = self.start + self.sweep * u * i / n
            a1 = self.start + self.sweep * u * (i + 1) / n
            k = i / 48
            w = self.w * (1.15 - 0.75 * k)
            p = skia.Path()
            rect = skia.Rect.MakeLTRB(self.cx - self.r, self.cy - self.ry, self.cx + self.r, self.cy + self.ry)
            p.addArc(rect, a0, a1 - a0 + 0.6)
            pp = paint(self.rgb, 0.92 * a, stroke=w)
            pp.setStrokeCap(skia.Paint.kRound_Cap)
            c.drawPath(p, pp)


class Stroke(It):
    """A brush stroke along a polyline (underlines, the little peak), drawn on over dur."""
    z = 62

    def __init__(self, pts, t_in, w=34, rgb=SUMI, dur=0.3, sound="marker", bleed=0.18):
        super().__init__(t_in, None, None, True)
        p = skia.Path()
        p.moveTo(*pts[0])
        if len(pts) == 3:
            p.quadTo(*pts[1], *pts[2])
        else:
            for q in pts[1:]:
                p.lineTo(*q)
        self.path, self.w, self.rgb, self.dur, self.sound, self.bleed = p, w, rgb, dur, sound, bleed
        self.b = p.computeTightBounds()

    def bounds(self, res):
        b = self.b
        return skia.Rect.MakeLTRB(b.left() - 500, b.top() - 500, b.right() + 500, b.bottom() + 500)

    def cues(self):
        return [(self.sound, self.t_in, 0.12, {})] if (self.t_in > 0 and self.sound) else []

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        u = 1.0 if self.t_in <= 0 else ease_in_out(ramp(t, self.t_in, self.dur))
        brush(partial_path(self.path, u), c, self.w, self.rgb, self.fade(t), self.bleed)


class Squares(It):
    """TRUE SCALE ink squares, 1 square = 1 year's profit: n squares in `cols` columns, stacked from the bottom row
    up (like a bar), stamped in one after another between t0 and t1."""
    z = 55

    def __init__(self, cx, y_base, n, cols, size, pitch, t0, t1, seed=0):
        super().__init__(t0, None, None, True)
        self.cx, self.yb, self.n, self.cols, self.size, self.pitch, self.t0, self.t1 = cx, y_base, n, cols, size, pitch, t0, t1
        self.seed = seed
        self.rows = math.ceil(n / cols)

    def top(self):
        return self.yb - self.rows * self.pitch

    def bounds(self, res):
        w = self.cols * self.pitch
        return skia.Rect.MakeLTRB(self.cx - w, self.top() - 500, self.cx + w, self.yb + 500)

    def cues(self):
        return [("ticks", self.t0, 0.16, {})] if self.t0 > 0 else []

    def draw(self, c, res, t):
        if t < self.t0:
            return
        u = ramp(t, self.t0, max(0.05, self.t1 - self.t0))
        k = self.n if u >= 1 else int(self.n * u) + 1
        w = self.cols * self.pitch
        for i in range(min(k, self.n)):
            r, cc = divmod(i, self.cols)
            x = self.cx - w / 2 + cc * self.pitch + (self.pitch - self.size) / 2
            y = self.yb - (r + 1) * self.pitch + (self.pitch - self.size) / 2
            ti = self.t0 + (self.t1 - self.t0) * i / self.n
            a = min(1.0, (t - ti) / 0.06) if t >= ti else 0.0
            if a <= 0:
                continue
            j = (hsh(self.seed * 100 + i, 1) - 0.5) * 8
            rect = skia.Rect.MakeXYWH(x + j, y - j, self.size, self.size)
            c.drawRect(rect.makeOffset(0, 0), paint(SUMI, 0.22 * a, blur=10))
            c.drawRect(rect, paint(SUMI, 0.9 * a))
            c.drawRect(skia.Rect.MakeXYWH(x + j + self.size * 0.12, y - j + self.size * 0.12, self.size * 0.2,
                                          self.size * 0.76), paint((60, 56, 52), 0.35 * a))


class Dots(It):
    """A grid of ink dots, rows x cols: the first column appears top to bottom from t_col, then the dots spread to
    the right, column by column, from t_spread."""
    z = 55

    def __init__(self, x0, y0, rows, cols, pitch, r, t_col, t_spread, dur=0.9):
        super().__init__(t_col, None, None, True)
        self.x0, self.y0, self.rows, self.cols, self.pitch, self.r = x0, y0, rows, cols, pitch, r
        self.t_col, self.t_spread, self.dur = t_col, t_spread, dur

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 500, self.y0 - 500, self.x0 + self.cols * self.pitch + 500,
                                  self.y0 + self.rows * self.pitch + 500)

    def cues(self):
        return [("pop", self.t_col, 0.12, {}), ("ticks", self.t_spread, 0.12, {})]

    def draw(self, c, res, t):
        fa = self.fade(t)
        if fa <= 0.01:
            return
        for j in range(self.cols):
            for i in range(self.rows):
                if j == 0:
                    ti = self.t_col + 0.08 * i
                else:
                    ti = self.t_spread + self.dur * ((j - 1) / max(1, self.cols - 1) + 0.03 * i)
                if t < ti:
                    continue
                u = ramp(t, ti, 0.16)
                rr = self.r * (0.6 + 0.4 * ease_out_back(u, 2.0))
                x, y = self.x0 + j * self.pitch, self.y0 + i * self.pitch
                c.drawCircle(x, y, rr * 1.25, paint(SUMI, 0.15 * u * fa, blur=12))
                c.drawCircle(x, y, rr, paint(SUMI, 0.92 * u * fa))


class Blot(It):
    """One big ink blot dropped at t_in: a lobed splash with a few droplets thrown round it."""
    z = 64

    def __init__(self, cx, cy, r, t_in, seed=3):
        super().__init__(t_in, None, None, True)
        self.cx, self.cy, self.r = cx, cy, r
        rng = np.random.default_rng(seed)
        p = skia.Path()
        n = 28
        for i in range(n + 1):
            a = 2 * math.pi * i / n
            rr = r * (0.86 + 0.22 * rng.random() + (0.25 if i % 7 == 3 else 0.0))
            x, y = cx + rr * math.cos(a), cy + rr * math.sin(a) * 0.92
            p.moveTo(x, y) if i == 0 else p.lineTo(x, y)
        p.close()
        self.path = p
        self.drops = [(cx + math.cos(a) * r * d, cy + math.sin(a) * r * d * 0.9, r * s)
                      for a, d, s in zip(rng.uniform(0, 2 * math.pi, 9), rng.uniform(1.25, 1.9, 9), rng.uniform(0.05, 0.14, 9))]

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.cx - self.r * 3, self.cy - self.r * 3, self.cx + self.r * 3, self.cy + self.r * 3)

    def cues(self):
        return [("drop", self.t_in, 0.3, {})]

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        u = ease_out_cubic(ramp(t, self.t_in, 0.18))
        a = self.fade(t)
        c.save()
        c.translate(self.cx, self.cy); c.scale(0.4 + 0.6 * u, 0.4 + 0.6 * u); c.translate(-self.cx, -self.cy)
        c.drawPath(self.path, paint(SUMI, 0.3 * a, blur=self.r * 0.12))
        c.drawPath(self.path, paint(SUMI, 0.95 * a))
        c.restore()
        if u > 0.5:
            for x, y, s in self.drops:
                c.drawCircle(x, y, s * ease_out_cubic(ramp(t, self.t_in + 0.06, 0.15)), paint(SUMI, 0.9 * a))


class Band(Item):
    """Bottom (top=False): from y down, the wall again (world-anchored), darkened, so the captions and the fixed lines
    sit on the dark clay and nothing of the story shows through. Top (top=True): a dark fade (player icons)."""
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
        pp = skia.Paint(AntiAlias=True)
        pp.setAlphaf(0.6)
        tile_rect(c, tex(res, "clay", 1024), res.view, BOARD.CLAY_W, 0, 0, pp)
        c.restore()
        if not self.top:
            c.drawRect(r, lin(0, y0, 0, H, [(0, 0, 0, 80), (0, 0, 0, 60), (0, 0, 0, 160)], [0.0, 0.3, 1.0]))
        else:
            c.drawRect(r, paint((0, 0, 0), 0.5))
        mk = lin(0, y0, 0, y1, [(0, 0, 0, 0), (0, 0, 0, 255)])
        mk.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(skia.Rect.MakeLTRB(0, min(y0, y1), W, max(y0, y1)), mk)
        c.restore()
        c.restore()


class Disclaimer(Item):
    """The fixed lines just under the scene, all film long."""
    z = 97

    def __init__(self, lines, frac_y=0.684, size_frac=0.0135, gap=0.022):
        super().__init__(-5.0, None, None, False)
        self.lines, self.fy, self.fs, self.gap = lines, frac_y, size_frac, gap

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, H = size.width(), size.height()
        c.save(); c.resetMatrix()
        fs = min([H * self.fs] + [fit(res, s, 0.78 * W, "noteb", 0.02) for s in self.lines])
        for i, s in enumerate(self.lines):
            x, y = 0.465 * W, H * (self.fy + i * self.gap)
            dtext(c, res, s, x, y, fs, "noteb", paint((0, 0, 0), 0.85, blur=fs * 0.25), 0.02, "center")
            dtext(c, res, s, x, y, fs, "noteb", paint((232, 224, 210), 0.94), 0.02, "center")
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
    look = dict(board="clay.png", bg=BG, grade=(1.03, 1.0, 0.95), grain=0.016, glow=0.05, vignette=0.45, curve=0.1,
                dim=DIM)
    film = Film(dur, fps=30, look=look)
    kit.use_look("paper")
    film.fade_in, film.fade_out = 0.0, 0.0                       # the last frame IS the first frame
    film.room_tone = [[0, dur]]
    add = film.add
    film._frames = []
    film._labels = []
    res = doc.res()

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.2, zmax=1.6, radius=None, anchor="center"):
        """Camera key that frames the world box x0..x1, y0..y1 between LEFT_F..RIGHT_F and TOP_F..BOT_F (anchor 'top' /
        'bottom': when the box is width-limited its top edge sits at TOP_F / its bottom edge at BOT_F)."""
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

    def lab(*a, **kw):
        it = add(Label(*a, **kw))
        film._labels.append(it)
        return it

    def note(text, x, y, t_in=-5.0, size=170, align="center", style="grey", font="noteb", max_w=None, **kw):
        return lab(text, x, y, size, font, style, t_in=t_in, align=align, track=0.03, max_w=max_w, anim="fade", **kw)

    hold0 = math.ceil((dur - 0.6) * 30) / 30                     # the last 0.6 s hold the frame-0 key

    # ------------------------------------------------------------ word times
    t1_thirty, t1_record = W(1, "Thirty"), W(1, "record")
    t2_dec, t2_29, t2_19, t2_bubble, t2_height = (W(2, "December"), W(2, "twenty-ninth"), W(2, "nineteen"),
                                                  W(2, "bubble"), W(2, "height"))
    t3_nik, t3_record, t3_39 = W(3, "Nikkay"), W(3, "record"), W(3, "thirty-nine")
    t4_burst, t4_by, t4_lost, t4_80 = W(4, "bursts"), W(4, "By"), W(4, "lost"), W(4, "eighty")
    t5_close, t5_record, t5_feb, t5_2024 = W(5, "close"), W(5, "record"), W(5, "February"), W(5, "twenty-four")
    t5_twenty = W(5, "twenty", 1)
    t6_34, t6_below, t6_peak = W(6, "Thirty"), W(6, "below"), W(6, "peak")
    t7_comp, t7_earn, t7_price, t7_high = W(7, "companies"), W(7, "earning"), W(7, "price"), W(7, "high")
    t8_peak, t8_shares, t8_60, t8_profit = W(8, "peak"), W(8, "shares"), W(8, "sixty"), W(8, "profit")
    t9_2024, t9_same, t9_16 = W(9, "twenty"), W(9, "same"), W(9, "sixteen")
    t10_lesson, t10_price, t10_matters = W(10, "Lesson"), W(10, "price"), W(10, "matters")
    t11_spread, t11_countries, t11_over, t11_time = W(11, "Spread"), W(11, "countries"), W(11, "over"), W(11, "time")
    t12_all, t12_peak, t12_wait = W(12, "all"), W(12, "peak"), W(12, "waiting")

    # ============================================================ the world
    wall = Wall()
    film.items[film.items.index(film.board)] = wall
    film.board = wall
    add(Rail([0.0, XLS, XRS]))
    add(Scroll(0.0, PAPER_W, PB, MOUNT, seed=1))
    t_unL, t_unR = L(7) - 0.4, L(10) - 0.4
    add(Scroll(XLS, SIDE_W, SIDE_H, SIDE_M, t_unroll=t_unL, dur=0.9, seed=2))
    add(Scroll(XRS, SIDE_W, SIDE_H, SIDE_M, t_unroll=t_unR, dur=0.9, seed=3))

    # ============================================================ the hook (frame 0, lines 1, 12)
    lab("JAPAN'S NIKKEI 225", 0, 600, 230, "minb", "ink", track=0.06)
    lab(F.YEARS_N_TXT, -40, 2330, 1900, "brush", "ink", pulse=(t1_thirty - 0.02,), bleed=0.25)
    lab("YEARS", 0, 3020, 640, "brush", "ink", track=0.02, bleed=0.2)
    lab(f"TO BEAT ITS {F.RECORD_1989_DATE.year} RECORD.", 0, 3480, 215, "minb", "ink", track=0.03, max_w=PAPER_W - 380)
    lab("WHY?", 0, 4330, 760, "brush", "red", pulse=(t1_record + 0.1,), bleed=0.2)

    # ============================================================ the chart (lines 2-6)
    rows = [(d, v) for d, v in F.DAILY if d >= PEAK]
    keep = {PEAK, F.LOW_2009_DATE, F.RECORD_2024_DATE}
    rows = [r for i, r in enumerate(rows) if i % 5 == 0 or r[0] in keep]    # weekly, plus the three labelled closes
    pts = [((d - PEAK).days, X(v), Y(d)) for d, v in rows]
    assert min(pts, key=lambda q: q[1])[1] == X(F.LOW_2009) and pts[-1][0] == D_END

    def line_x(y0, y1):
        """The line's x range between rows y0 and y1 (or None)."""
        xs = [x for _, x, y in pts if y0 <= y <= y1]
        return (min(xs), max(xs)) if xs else None
    # repeated value labels where the line is far from the guide
    rep = []
    for yr in (1996, 2006, 2016):
        yy = Y(date(yr, 1, 1))
        xs = [x for dd, x, y in pts if abs(y - yy) < 300]
        for v in (10_000, 20_000, 30_000):
            if xs and min(abs(x - X(v)) for x in xs) > 500 and min(abs(x - (X(v) + 450)) for x in xs) > 500:
                rep.append((yy - 30, v))
    add(Grid(rep))
    note("NIKKEI 225 \u00b7 DAILY CLOSE, IN POINTS", X0 - 60, CT - 1340, size=165, align="left", t_in=L(2) - 0.2,
         t_out=L(7))

    def head(t):
        if t < t4_burst - 0.05:
            return 0.0
        if t < t4_80 - 0.05:
            u = ramp(t, t4_burst - 0.05, (t4_80 - 0.05) - (t4_burst - 0.05))
            return D_LOW * (0.5 - 0.5 * math.cos(math.pi * u)) ** 1.0
        if t < L(5) + 0.05:
            return float(D_LOW)
        if t < t5_2024 - 0.05:
            u = ramp(t, L(5) + 0.05, (t5_2024 - 0.05) - (L(5) + 0.05))
            return D_LOW + (D_END - D_LOW) * (0.5 - 0.5 * math.cos(math.pi * u))
        return float(D_END)

    def wash_a(t):
        return 0.1 + 0.16 * ease_in_out(ramp(t, t6_34 - 0.1, 0.5))

    def line_w(t):
        return 30 + 36 * ease_in_out(ramp(t, L(6) + 0.1, 0.5)) * (1 - ramp(t, L(7), 0.5))

    add(Line(pts, head, wash_a, line_w))
    add(Strip(XR, CT, Y_END, 96, t3_record - 0.05, dur=0.8,
              width=lambda t: 96 + 64 * ease_in_out(ramp(t, L(6) + 0.1, 0.5)) * (1 - ramp(t, L(7), 0.5))))
    add(Seal("", XR, CT, 70, 70, 10, -5.0, sound=None))          # a vermilion dot on the peak
    # the bubble: gold leaf round the peak
    lab_box = (-1000, CT - 1250, RA + 60, CT - 20)
    BCX, BCY, BR = 250.0, CT + 950.0, 760.0
    add(Bubble(BCX, BCY, BR, t2_bubble - 0.15, t4_burst + 0.02))
    add(Flakes(-1050, CT - 1500, 1660, CT + 300, 22, t2_dec + 0.1, t4_burst, avoid=(lab_box,)))
    add(Flakes(BCX - BR * 0.62, BCY - BR * 0.62, BCX + BR * 0.62, BCY + BR * 0.62, 26, t2_bubble, t4_burst, seed=9))
    lab(F.DATE_1989_TXT, RA, CT - 820, 240, "minb", "red", t_in=t2_29 - 0.05, align="right", sound="stamp")
    lab("RECORD CLOSE", RA, CT - 500, 200, "minb", "ink", t_in=t3_record - 0.1, align="right", anim="fade",
        track=0.05)
    lab(F.RECORD_1989_TXT, RA, CT - 70, 440, "minb", "ink", t_in=t3_nik, t_land=t3_39 - 0.03, ph="??,???.??",
        align="right")
    # one vermilion seal per year as the brush passes it (TRUE SCALE: 400 px a year)
    SX = X0 - 330
    add(Seal(str(F.RECORD_1989_DATE.year), SX, CT - 200, 300, 300, 120, t2_19 - 0.05, sound="stamp", gain=0.14, seed=1989))

    def t_at(days):
        """When the brush passes `days` after the peak (inverse of head())."""
        if days <= 0:
            return t4_burst - 0.05
        lo, hi = t4_burst - 0.05, t5_2024
        for _ in range(40):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if head(mid) < days else (lo, mid)
        return hi

    for yr in range(1990, F.RECORD_2024_DATE.year + 1):
        d0 = (date(yr, 1, 1) - PEAK).days
        cy = Y(date(yr, 7, 1)) if yr < F.RECORD_2024_DATE.year else Y_END
        t_s = t_at(d0)
        quiet = t4_burst - 0.05 <= t_s <= t4_by                     # keep the clicks off the word 'bursts'
        add(Seal(str(yr), SX, cy, 260, 260, 110, t_s, sound=None if quiet else "tick", gain=0.06, seed=yr,
                 pulse=t6_34 + 0.05 + 1.1 * (yr - 1990) / 34))
    # the low (line 4)
    xl = X(F.LOW_2009)
    add(Enso(xl, Y_LOW, 190, t4_80 - 0.08, w=34, dur=0.35))
    t_low_out = L(5) + 0.5                              # gone before the pull-back (34 YEARS takes the gap)
    low_labs = [
        lab(F.LOW_2009_TXT, 0, Y_LOW + 300, 360, "minb", "ink", t_in=t4_lost, t_land=t4_80 - 0.03, ph="?,???.??"),
        lab(F.DATE_2009_TXT, 0, Y_LOW + 600, 200, "minb", "red", t_in=t4_80 - 0.05, anim="fade", track=0.04),
        lab(F.DROP_TXT, 0, Y_LOW + 1240, 500, "brush", "red", t_in=t4_lost, t_land=t4_80 - 0.03, ph="\u2212??%",
            bleed=0.2),
        note(f"BELOW THE {F.RECORD_1989_DATE.year} RECORD", 0, Y_LOW + 1480, t_in=t4_80 + 0.15, size=165)]
    for it in low_labs:                                   # centred in the gap, clear of the line by 150 px
        x0_, y0_, x1_, y1_ = it.box(res)
        lx = line_x(y0_ - 60, y1_ + 60)[1]
        w_ = x1_ - x0_
        it.x = max(lx + 150 + w_ / 2, min(XR - 120 - w_ / 2, (lx + XR) / 2))
        assert it.x - w_ / 2 >= lx + 150 and it.x + w_ / 2 <= XR - 100, (it.text, lx, w_)
        it.t_out = t_low_out
    # back above it (line 5)
    xe = X(F.RECORD_2024)
    add(Enso(xe - 20, Y_END, 230, t5_2024 - 0.06, w=40, dur=0.4))
    lab(F.DATE_2024_TXT, RA, Y_END + 480, 230, "minb", "red", t_in=t5_feb, align="right", anim="fade", track=0.04)
    lab(F.RECORD_2024_TXT, RA, Y_END + 930, 420, "minb", "ink", t_in=t5_feb, t_land=t5_2024 - 0.03,
        ph="??,???.??", align="right")
    note(f"FIRST CLOSE ABOVE THE {F.RECORD_1989_DATE.year} RECORD", RA, Y_END + 1170, t_in=t5_2024 + 0.15, size=165, align="right")
    # 34 years (line 6): brushed into the wash
    l34 = lab(F.YEARS_N_TXT, 0, 0, 1180, "brush", "ink", t_in=t6_34 - 0.05, bleed=0.25, sound="impact")
    lyr = lab("YEARS", 0, 0, 410, "brush", "ink", t_in=t6_34 + 0.08, sound="none", bleed=0.2)
    best = None
    for yy in np.arange(Y(date(1994, 1, 1)), Y(date(2016, 1, 1)), 40.0):      # the clearest place in the gap
        l34.y, lyr.y = yy, yy + 570
        b1, b2 = l34.box(res), lyr.box(res)
        w_ = max(b1[2] - b1[0], b2[2] - b2[0])
        lx = line_x(b1[1] - 80, b2[3] + 80)[1]
        room = (XR - 100) - lx - w_
        mid = abs(yy - (CT + Y_END) / 2)
        if room > 160 and (best is None or mid < best[1]):
            best = (yy, mid, lx, w_)
    assert best, "no room for 34 YEARS"
    y34, _, lx34, w34 = best
    l34.y, lyr.y = y34, y34 + 570
    l34.x = lyr.x = (lx34 + XR - 100) / 2

    # ============================================================ the price (lines 7-9), left scroll
    xs_ = XLS
    lab("COMPANIES: STILL EARNING", xs_, 520, 200, "minb", "grey", t_in=t7_earn - 0.05, anim="wipe", track=0.03,
        max_w=SIDE_W - 300)
    lab("THE PRICE", xs_, 1150, 520, "brush", "ink", t_in=L(7) + 0.45, bleed=0.2)    # the scroll's heading
    add(Stroke([(xs_ - 1100, 1330), (xs_, 1275), (xs_ + 1100, 1310)], t7_high - 0.05, w=38, rgb=RED, dur=0.25))
    lab("IN YEARS OF PROFIT", xs_, 1720, 230, "minb", "ink", t_in=t7_high + 0.2, anim="fade", track=0.03)
    note("1 SQUARE = 1 YEAR'S PROFIT", xs_, 1990, t_in=L(8) - 0.05, size=170)
    bx1, bx2, yb = xs_ - 700, xs_ + 700, 5380.0
    sq1 = add(Squares(bx1, yb, F.SQUARES_1989, 4, 140, 170, t8_shares, t8_60 - 0.1, seed=1))
    sq2 = add(Squares(bx2, yb, F.SQUARES_2024, 4, 140, 170, t9_same - 0.2, t9_16 - 0.1, seed=2))
    lab("ABOUT", bx1, sq1.top() - 520, 180, "minb", "grey", t_in=t8_shares, anim="fade", track=0.05)
    lab(F.PE_1989_TXT.split()[1], bx1, sq1.top() - 90, 500, "brush", "ink", t_in=t8_shares, t_land=t8_60 - 0.03, ph="??\u00d7",
        bleed=0.2)
    lab("ABOUT", bx2, sq2.top() - 520, 180, "minb", "grey", t_in=t9_same - 0.2, anim="fade", track=0.05)
    lab(F.PE_2024_TXT.split()[1], bx2, sq2.top() - 90, 500, "brush", "ink", t_in=t9_same - 0.2, t_land=t9_16 - 0.03, ph="??\u00d7",
        bleed=0.2)
    add(Seal(str(F.RECORD_1989_DATE.year), bx1, yb + 220, 320, 220, 120, t8_peak - 0.1, sound="stamp", gain=0.12, seed=31))
    add(Seal(str(F.RECORD_2024_DATE.year), bx2, yb + 220, 320, 220, 120, t9_2024 - 0.05, sound="stamp", gain=0.12, seed=32))
    note("NIKKEI COMPANIES' P/E \u00b7 REUTERS, FEB 2024", xs_, yb + 640, t_in=t9_16 + 0.15, size=165)

    # ============================================================ the lesson (lines 10-12), right scroll
    xr_ = XRS
    lab("THE LESSON", xr_, 560, 250, "minb", "ink", t_in=t10_lesson - 0.05, anim="fade", track=0.08)
    lab("WATCH", xr_, 1250, 470, "brush", "ink", t_in=t10_price - 0.15, bleed=0.2)
    lp = lab("THE PRICE", xr_, 1850, 470, "brush", "ink", t_in=t10_price - 0.1, bleed=0.2)
    bx_ = lp.box(res)
    w_the = tw(res, "THE ", 470, "brush")
    px0, px1 = bx_[0] + w_the, bx_[2]                     # the word PRICE
    add(Enso((px0 + px1) / 2, (bx_[1] + bx_[3]) / 2 - 10, (px1 - px0) / 2 + 150, t10_matters - 0.05, w=38, dur=0.45,
             ry=(bx_[3] - bx_[1]) / 2 + 150))
    gx0, pitch = xr_ - 120, 280.0
    t_grid_out = L(12) - 0.1                             # the grid makes way for the peak below it
    lab("MANY YEARS \u2192", gx0 + 2.5 * pitch, 2700, 200, "minb", "ink", t_in=t11_time - 0.15, anim="wipe",
        track=0.03, t_out=t_grid_out)
    lab("MANY", xr_ - 1380, 3220, 185, "minb", "ink", t_in=t11_countries - 0.1, anim="fade", align="left",
        t_out=t_grid_out)
    lab("COUNTRIES", xr_ - 1380, 3460, 185, "minb", "ink", t_in=t11_countries - 0.1, anim="fade", align="left",
        t_out=t_grid_out)
    dg = add(Dots(gx0, 2980, 4, 6, pitch, 66, t11_countries - 0.05, t11_over - 0.05, dur=0.45))
    dg.t_out = t_grid_out
    lab("ALL AT ONE PEAK?", xr_, 4380, 240, "minb", "ink", t_in=t12_all - 0.1, anim="wipe", track=0.03)
    add(Stroke([(xr_ - 1150, 5850), (xr_ - 300, 5600), (xr_, 4900), (xr_ + 300, 5600), (xr_ + 1150, 5850)],
               t12_all + 0.05, w=30, dur=0.3, sound="pencil"))
    add(Blot(xr_, 4900, 280, t12_peak - 0.04))
    note("EDUCATION ONLY \u00b7 NOT FINANCIAL ADVICE", xr_, 6150, t_in=t12_peak + 0.1, size=165)

    # ============================================================ camera
    def text_rows(x0, x1):
        """(top, bottom) of every seal and label between x0 and x1 (world)."""
        out = []
        for it in film.items:
            if isinstance(it, (Label, Seal)) and x0 - 200 < it.box(res)[0] < x1 + 200:
                b = it.box(res)
                out.append((b[1], b[3]))
            elif isinstance(it, Stroke) and x0 - 200 < it.b.left() < x1 + 200:
                out.append((it.b.top() - it.w, it.b.bottom() + it.w))
        return out

    def band_safe(cy, z0, z1, rows):
        """Shift (world px) for a held camera so no lettering straddles the top band's edge (5.6-7.2 % of the height)
        or the bottom band's (64-66.5 %), at both ends of the hold's zoom drift."""
        for dy in sorted(np.arange(-260, 261, 10), key=abs):
            ok = True
            for z in (z0, z1):
                for y0, y1 in rows:
                    f0, f1 = (y0 - cy - dy) * z / FH + 0.5, (y1 - cy - dy) * z / FH + 0.5
                    if (f0 < 0.0715 and f1 > 0.059) or (f0 < 0.657 and f1 > 0.643):
                        ok = False
                        break
                if not ok:
                    break
            if ok:
                return dy
        return 0.0

    def beat(t0, t1, bx, anchor="center", light=None, rot0=0.0, rot1=None, k1=1.012, strength=0.16, radius=None,
             safe=True):
        """Arrive on box bx at t0, then HOLD the same camera point to t1 while the zoom drifts by k1."""
        z = frame(t0, *bx, rot=rot0, light=light, strength=strength, radius=radius, anchor=anchor)
        k = [kk for kk in film.cam_keys if kk[0] == t0][-1]
        if safe:
            dy = band_safe(k[2], z, z * k1, text_rows(bx[0], bx[2]))
            film.cam_keys.remove(k)
            k = (k[0], k[1], k[2] + dy, k[3], k[4])
            film.cam_keys.append(k)
        film.cam(t1, k[1], k[2], z * k1, rot0 if rot1 is None else rot1)
        lx, ly = light or ((bx[0] + bx[2]) / 2, (bx[1] + bx[3]) / 2)
        film.focus(t1, lx, ly, radius or 0.66 * FH / z, strength)
        return z

    hook_box = (-HPW, 150, HPW, 4480)
    z0 = beat(0.0, E(1) - 0.05, hook_box, rot0=-0.15, rot1=-0.08, k1=1.02, strength=0.12)
    top_box = (-HPW, CT - 1500, HPW, CT + 1750)
    beat(L(2) + 0.3, E(3) + 0.05, top_box, rot0=0.1, rot1=0.04, k1=1.03, strength=0.14)
    # the fall: one smooth glide down the scroll per line (zooming out a little on the way), from the hold to the
    # landing; the brush tip stays in the upper half of the frame all the way
    ZD = 0.70

    def key_at(t):
        return [kk for kk in film.cam_keys if abs(kk[0] - t) < 1e-6][-1]

    def glide(ts, te, n=24):
        a_, b_ = key_at(ts), key_at(te)
        la, lb, ld = math.log(a_[3]), math.log(b_[3]), math.log(ZD)
        for i in range(1, n):
            u = i / n
            sm = u * u * (3 - 2 * u)
            lz = la + (lb - la) * sm + (ld - (la + lb) / 2) * math.sin(math.pi * u)
            z = math.exp(lz)
            cy = a_[2] + (b_[2] - a_[2]) * sm
            film.cam(ts + (te - ts) * u, a_[1] + (b_[1] - a_[1]) * sm, cy, z, a_[4] + (b_[4] - a_[4]) * sm)
            film.focus(ts + (te - ts) * u, 0, cy, 0.66 * FH / z, 0.1)
    k_top = key_at(E(3) + 0.05)
    t_g1 = t4_burst - 0.1
    film.cam(t_g1, k_top[1], k_top[2], k_top[3] * 1.003, k_top[4])
    low_box = (-HPW, Y_LOW - 1100, HPW, Y_LOW + 1650)
    beat(t4_80 + 0.3, L(5) + 0.15, low_box, rot0=-0.1, rot1=-0.07, k1=1.005, strength=0.14)
    glide(t_g1, t4_80 + 0.3)
    end_box = (-HPW, Y_END - 1700, HPW, Y_END + 1250)
    beat(t5_2024 + 0.3, E(5) + 0.1, end_box, rot0=0.1, rot1=0.08, k1=1.005, strength=0.14)
    glide(L(5) + 0.15, t5_2024 + 0.3)
    film._tip = []
    for t in np.arange(t_g1, t5_2024 + 0.3, 0.05):          # where the brush tip sits on screen during the glides
        cx_, cy_, z_, _ = film.camera(t)
        film._tip.append((round(t, 2), round((Y(head(t)) - cy_) * z_ / FH + 0.5, 3)))
    whole = (-HPW - 250, CT - 1450, HPW + 250, PB + 200)
    zw_ = beat(L(6) + 0.45, E(6) + 0.15, whole, rot0=-0.05, rot1=-0.02, k1=1.02, strength=0.05,
               radius=0.9 * FH / 0.25)
    film._zwhole = zw_
    # the price scroll
    beat(L(7) + 0.5, E(7) + 0.05, (XLS - SIDE_W / 2 - 100, 250, XLS + SIDE_W / 2 + 100, 2100), rot0=0.15, rot1=0.08)
    lbox = (XLS - SIDE_W / 2 - 100, 1500, XLS + SIDE_W / 2 + 100, SIDE_H - 150)
    beat(L(8) + 0.3, E(9) + 0.1, lbox, rot0=-0.1, rot1=-0.04, k1=1.02)
    # the lesson scroll
    beat(L(10) + 0.5, E(10) + 0.05, (XRS - SIDE_W / 2 - 100, 250, XRS + SIDE_W / 2 + 100, 2300), rot0=0.1, rot1=0.05)
    beat(L(11) + 0.3, E(11) + 0.15, (XRS - SIDE_W / 2 - 100, 380, XRS + SIDE_W / 2 + 100, 4000), rot0=-0.1, rot1=-0.05)
    beat(L(12) + 0.25, t12_wait + 0.05, (XRS - SIDE_W / 2 - 100, 3950, XRS + SIDE_W / 2 + 100, SIDE_H - 100), rot0=0.1,
         rot1=0.06)
    t_A = hold0 - 0.06
    frame(t_A, *hook_box, rot=-0.15, strength=0.12)

    def wob(t):
        hx = 7 * math.sin(t * 0.83 + 1.3) + 4 * math.sin(t * 1.71 + 0.2) + 2.5 * math.sin(t * 3.3)
        hy = 6 * math.sin(t * 0.67 + 2.1) + 3.5 * math.sin(t * 1.93 + 1.1) + 2 * math.sin(t * 2.9 + 0.5)
        hr = 0.12 * math.sin(t * 0.51 + 0.4) + 0.05 * math.sin(t * 1.37)
        return hx, hy, hr
    k0 = [k for k in film.cam_keys if k[0] == 0.0][0]
    w0 = wob(0.0)
    n0 = int(math.ceil((dur - 0.6) * 30))
    hold = [n / 30 for n in range(n0, int(math.floor(dur * 30)) + 1)] + [dur]
    assert t12_wait + 0.5 < t_A < hold[0] - 0.05, ("no room for the loop", t12_wait, t_A, hold[0])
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

    add(Band(0.655, False))
    add(Band(0.061, True, soft=0.014))
    add(Disclaimer([F.SOURCES_TXT, F.DISCLAIMER_TXT]))

    film.cue("impact", t1_thirty + 0.02, 0.12)
    film.cue("boom", t4_burst, 0.22)
    film.cue("riser", L(5) - 0.6, 0.06, dur=0.7)
    film.cue("ticks", t6_34 + 0.05, 0.1)
    auto = [x for x in film.all_cues() if x["type"] == "whoosh" and x["gain"] >= 0.3]
    film.auto_whoosh = False
    starts = [L(i) for i in sorted(doc.seg)]
    ends = [E(i) for i in sorted(doc.seg)]
    for x in auto:
        t_w, g_w = max(0.0, x["t"] - 0.08), round(min(0.4, 0.55 * x["gain"]), 2)
        if t4_burst - 0.3 <= t_w <= t4_by:                # the fall's whoosh masked 'bursts' in the mix: after it
            t_w, g_w = t4_by + 0.25, min(g_w, 0.18)
        for e in ends:                                    # keep the whoosh off the last word of a line
            if t_w < e < t_w + 0.45:
                t_w = e - 0.02
        for s in starts:                                  # ... and off the first word
            if t_w + 0.15 <= s <= t_w + 0.55:
                cand = max(0.0, s - 0.5)
                if any(cand < e < cand + 0.45 for e in ends):
                    g_w = min(g_w, 0.15)
                else:
                    t_w, g_w = cand, min(g_w, 0.3)
            elif t_w - 0.4 <= s < t_w + 0.15:
                g_w = min(g_w, 0.18)
        film.cue("whoosh", t_w, g_w)
    film._z0 = z0
    film._hits = dict(t0=0.0, l1=E(1) - 0.15, l2=E(2) - 0.05, l3=E(3), l4a=(t4_burst + t4_80) / 2, l4=E(4),
                      l5a=(L(5) + t5_2024) / 2, l5=E(5), l6=E(6), l7=E(7), l8=E(8), l9=E(9), l10=E(10), l11=E(11),
                      l12=t12_wait - 0.05, wait=t12_wait + 0.35, end=dur - 0.2)
    film._timing_report = T.report()
    film._boxes = dict(HOOK=hook_box, WHOLE=whole)
    return film
