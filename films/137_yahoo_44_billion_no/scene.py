"""137: WHY DID YAHOO SAY NO TO $44.6 BILLION?  Vertical Short (1080x1920) on this film's own world, THE SALEROOM
AFTER HOURS (make_board.py textures): an auction house's saleroom at night, oxblood silk-damask walls, a gilt picture
rail with brass cords, every cluster a dark ebonised panel in a carved gilt frame under a brass picture light, a
black-glass bid board with gold-leaf figures, ivory bidder's paddles, a mahogany gavel and sound block, a brass plaque,
an ivory lot card and an estimate tag. Gold leaf is the unit of every sum: 1 LEAF = $100 MILLION.

  THE IDEA    frame 0: the bid board, WHY DID YAHOO SAY NO TO $44.6 BILLION?, and under it (line 2) a NO stamp and two
              gilt bars to scale (the 2008 offer for all of Yahoo, the 2017 sale of the core = 1/10). The bid: a paddle
              MICROSOFT $31 PER SHARE and two gilt columns in the ratio 1 : 1.62 (+62%). The reply: Yahoo's 11 Feb 2008
              release (a recreation: real headline and dateline) with SUBSTANTIALLY UNDERVALUES gilded; a second paddle
              $33, WITHDRAWN, both sides' own words. Where the ad money went: four gilt columns to one scale (Google ads
              $21.1B -> $79.4B, Yahoo $7.2B -> $5.2B). Verizon: a stack of gold leaf, 48.3 leaves laid as $4.83B lands,
              3.5 fly off with -$350M, the gavel falls, $4.48B, SOLD. The 2008 offer in gold leaf at TRUE SCALE: 446
              leaves, 401.2 drain away, 44.8 stay (about 1/10); a lot card: the Asian stakes were not in the price. The
              lesson on a brass plaque; an estimate tag "WORTH MORE" = A BET, not a fact.
  THE TYPE    Cinzel Black / Bold (figures, the question, headings: gilt sign-writing), Fira Sans Extra Condensed
              ExtraBold / Bold / SemiBold (labels, notes, the release), Pinyon Script (two flourishes). Gold = money and
              the offer; cream = type; coral red = what was lost; ink on ivory and brass. Every figure from facts.py; a
              placeholder until the word is spoken, then the figure lands whole.
  Layout (x: XL / XR columns, y: tops of the rows, y down; each cluster is one gilt frame):
      XL  A hook (R0)              1, 2, 13 | H estimate tag (R0)   12
      XL  B the bid (R1)           3        | G the lesson (R1)     11
      XL  C the reply (R2)         4, 5     | F 446 leaves (R2)     10
      XL  D the ad money (R3)      6        | E Verizon (R3)        7-9
Camera: A -> B -> C -> D -> E -> F -> G -> H -> wide over the top rows -> A = the frame-0 key; the last 0.6 s hold it
frame by frame (the handheld wobble cancelled, as in 128-136). World units are 4K px at zoom 1; a vertical frame at
zoom z shows 3840/z x 6827/z. Resting frames keep lettering between 8 % and 64 % of the height and 6 % and 86.5 % of the
width; Band redraws the wall below 65.5 % and a dark fade above 6.1 % (captions, fixed lines, player icons).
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
from engine import (SAMPLING, Board, Film, Item, ease_in_out, ease_out_back, ease_out_cubic, paint, partial_path,  # noqa: E402
                    ramp, text_width)

# ------------------------------------------------------------------ the look
BG = (16, 4, 6)
DIM = (6, 2, 3)
CREAM = (246, 236, 216)
CREAM_L = (255, 252, 242)
GOLD = (238, 192, 92)
GOLD_L = (255, 238, 176)
GOLD_D = (150, 102, 34)
PALE = (214, 200, 184)
MUTE = (200, 186, 170)
RED = (240, 112, 92)
RED_L = (255, 186, 166)
INK = (34, 24, 20)
INK_M = (104, 90, 78)
INK_RED = (150, 30, 30)
MAT = (17, 13, 13)
BRASS = (214, 170, 92)
LAMP = (255, 218, 160)

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.08, 0.64        # a framed box sits between 8 % and 64 % of the height
LEFT_F, RIGHT_F = 0.06, 0.865    # ... and between 6 % and 86.5 % of the width

# ------------------------------------------------------------------ geography (world px, y down)
XL, XR = -2300.0, 2300.0
RP = 6300.0                                            # row pitch
R0, R1, R2, R3 = 0.0, RP, 2 * RP, 3 * RP
HW = 1800.0                                            # half width of a gilt frame (outer edge of the mat)
MW = 125.0                                             # the gilt moulding's width
RAIL = 190.0                                           # picture rail: row + RAIL

LOOP = None

# ------------------------------------------------------------------ helpers (as in films 120-136)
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


def lw(w):
    """An angular frequency rounded to a whole number of cycles over the film, so the last frame is the first's."""
    if not LOOP:
        return w
    return max(1, round(w * LOOP / (2 * math.pi))) * 2 * math.pi / LOOP


GILT = [(92, 58, 18), (238, 196, 104), (255, 236, 168), (176, 124, 44), (110, 70, 22), (214, 166, 74), (120, 80, 26)]


def gilt_paint(x0, y0, x1, y1, a=1.0):
    p = lin(x0, y0, x1, y1, GILT, [0.0, 0.18, 0.3, 0.5, 0.66, 0.84, 1.0])
    p.setAlphaf(a)
    return p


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
    """Type. Light styles on the dark panels ('cream', 'gold', 'red', 'pale', 'mute': a dark halo) or ink on ivory and
    brass ('ink', 'inkred', 'inkmute'). Rises in at t_in. A figure may wait in a placeholder (a dashed box with three
    dots) from t_in until t_land, when it lands whole with a small pop and a flash; it never shows any other number.
    write=dur: revealed left to right over dur seconds from t_in."""
    z = 70
    RGB = {"cream": CREAM, "gold": GOLD, "red": RED, "pale": PALE, "mute": MUTE,
           "ink": INK, "inkred": INK_RED, "inkmute": INK_M}
    LIGHT = {"cream": CREAM_L, "gold": GOLD_L, "red": RED_L, "pale": (250, 244, 232), "mute": (236, 228, 218)}

    def __init__(self, text, x, y, size, font="noteb", style="cream", rgb=None, t_in=-5.0, align="center", track=0.02,
                 t_land=None, max_w=None, sound=None, t_out=None, rise=True, glow=None, z=None, write=None, halo=1.0):
        super().__init__(t_in, t_out, z, True)
        self.text, self.x, self.y, self.size, self.font, self.style = text, x, y, size, font, style
        self.rgb = rgb or self.RGB[style]
        self.align, self.track, self.t_land, self.max_w, self.sound, self.rise = align, track, t_land, max_w, sound, rise
        self.glow, self.write, self.halo = glow, write, halo
        self.shine = None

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
        desc = 0.22 if any(ch in self.text for ch in "gjpqy,()$") else 0.04
        top = cap_h(res, self.font, s) * (1.12 if any(ch in self.text for ch in "?%\u201c\"'\u00f7$\u00d7") else 1.0)
        return x0, self.y - top, x0 + w, self.y + s * desc

    def bounds(self, res):
        x0, y0, x1, y1 = self.box(res)
        return skia.Rect.MakeLTRB(x0 - 900, y0 - 900, x1 + 900, y1 + 1200)

    def cues(self):
        out = []
        if self.t_land is not None and self.t_land > 0:
            out.append((self.sound or "pop", self.t_land, 0.2, {}))
        elif self.write and self.t_in > 0:
            out.append(("marker", self.t_in, 0.16, {}))
        elif self.sound and self.t_in > 0:
            out.append((self.sound, self.t_in, 0.12, {}))
        return out

    def light(self):
        return self.style in self.LIGHT

    def ink(self, c, res, x, y, s, a):
        st, f, tr, al = self.style, self.font, self.track, self.align
        if self.light():
            if self.halo > 0:
                dtext(c, res, self.text, x, y, s, f, paint((0, 0, 0), 0.85 * a * self.halo, blur=s * 0.16), tr, al)
            g = self.glow if self.glow is not None else (0.26 if st == "gold" else 0.0)
            if g > 0:
                dtext(c, res, self.text, x, y, s, f, paint(self.rgb, g * a, blur=s * 0.1), tr, al)
            ch = cap_h(res, f, s)
            p = lin(0, y - ch, 0, y, [self.LIGHT[st], self.rgb, self.rgb], [0.0, 0.55, 1.0])
            p.setAlphaf(a)
            dtext(c, res, self.text, x, y, s, f, p, tr, al)
        else:
            dtext(c, res, self.text, x, y, s, f, paint(self.rgb, 0.93 * a), tr, al)

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        s = self.sz(res)
        dy = 0.0
        if self.t_in > 0 and self.t_land is None and not self.write:
            u = (t - self.t_in) / 0.3
            if u < 0:
                return
            if u < 1:
                a *= max(0.0, u)
                if self.rise:
                    dy = 0.08 * s * (1 - ease_out_cubic(max(0.0, u)))
        c.save()
        if self.t_land is not None and t < self.t_land:
            x0, y0, x1, y1 = self.box(res)
            if self.t_in > 0:
                a *= min(1.0, max(0.0, (t - self.t_in) / 0.3))
            if a > 0.01:
                ch = y1 - y0
                mrgb = (206, 196, 184) if self.light() else (96, 84, 74)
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
        x0, y0, x1, y1 = self.box(res)
        if sc != 1.0:
            cx_, cy_ = (x0 + x1) / 2, (y0 + y1) / 2
            c.translate(cx_, cy_); c.scale(sc, sc); c.translate(-cx_, -cy_)
        if self.write:
            if t < self.t_in:
                c.restore()
                return
            u = min(1.0, (t - self.t_in) / self.write)
            c.clipRect(skia.Rect.MakeLTRB(x0 - s, y0 - s, x0 + (x1 - x0 + s * 0.3) * ease_in_out(u), y1 + s))
        y = self.y + dy
        self.ink(c, res, self.x, y, s, a)
        if self.shine is not None and self.shine <= t < self.shine + 0.8:
            u = (t - self.shine) / 0.8
            xs = x0 - 600 + (x1 - x0 + 1200) * ease_in_out(u)
            sp = lin(xs - 420, y0, xs + 420, y1, [(255, 250, 230, 0), (255, 252, 240, int(220 * a)), (255, 250, 230, 0)])
            dtext(c, res, self.text, self.x, y, s, self.font, sp, self.track, self.align)
        if flash > 0:
            fr = (255, 255, 255) if self.light() else self.rgb
            dtext(c, res, self.text, self.x, y, s, self.font, paint(fr, 0.4 * flash * a, blur=s * 0.08), self.track, self.align)
        c.restore()


class Saleroom(Board):
    """The oxblood silk-damask wall (tiled), darkened for the night, with a gilt picture rail across every row."""
    z = -100

    def __init__(self):
        super().__init__("wall.png", BOARD.WALL_W)

    def draw(self, c, res, t):
        v = res.view
        tile_rect(c, tex(res, "wall", 1024), v, BOARD.WALL_W, 0, 0)
        c.drawRect(v, paint((8, 2, 3), 0.30))
        for r in (R0, R1, R2, R3):
            y = r + RAIL
            if y + 200 < v.top() or y - 200 > v.bottom():
                continue
            x0, x1 = v.left() - 50, v.right() + 50
            c.drawRect(skia.Rect.MakeLTRB(x0, y + 30, x1, y + 120), paint((0, 0, 0), 0.5, blur=40))
            c.drawRect(skia.Rect.MakeLTRB(x0, y - 45, x1, y + 45), gilt_paint(0, y - 45, 0, y + 45, 0.95))
            c.drawRect(skia.Rect.MakeLTRB(x0, y - 8, x1, y + 6), paint((255, 238, 180), 0.35))
            c.drawRect(skia.Rect.MakeLTRB(x0, y + 38, x1, y + 45), paint((60, 34, 8), 0.8))


class GiltFrame(It):
    """A carved gilt frame (moulding MW wide, beads on the inner lip, rosettes at the corners) round an ebonised panel,
    hung from the picture rail on two brass cords; a soft drop shadow on the silk."""
    z = -60

    def __init__(self, cx, y0, y1, row_y, hw=HW, glass=False):
        super().__init__(-5.0, None, None, False)
        self.cx, self.y0, self.y1, self.row_y, self.hw, self.glass = cx, y0, y1, row_y, hw, glass

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.cx - self.hw - 400, self.row_y, self.cx + self.hw + 400, self.y1 + 500)

    def draw(self, c, res, t):
        x0, x1, y0, y1 = self.cx - self.hw, self.cx + self.hw, self.y0, self.y1
        ry = self.row_y + RAIL
        # cords and hooks
        for hx, fx in ((self.cx - 900, x0 + 260), (self.cx + 900, x1 - 260)):
            c.drawLine(hx + 20, ry + 50, fx + 30, y0 - MW + 30, paint((0, 0, 0), 0.5, stroke=26, blur=14))
            c.drawLine(hx, ry + 30, fx, y0 - MW + 10, paint((176, 136, 70), 0.95, stroke=16))
            c.drawLine(hx - 4, ry + 30, fx - 4, y0 - MW + 10, paint((255, 226, 160), 0.5, stroke=5))
            c.drawCircle(hx, ry + 10, 40, paint((0, 0, 0), 0.5, blur=10))
            c.drawCircle(hx, ry, 36, lin(hx - 36, ry - 36, hx + 36, ry + 36, [(255, 232, 160), (190, 140, 60), (110, 72, 20)]))
        # shadow
        c.drawRect(skia.Rect.MakeLTRB(x0 - MW + 60, y0 - MW + 90, x1 + MW + 90, y1 + MW + 150), paint((0, 0, 0), 0.72, blur=110))
        # the moulding: four mitred sides, each with its own light
        o0 = skia.Rect.MakeLTRB(x0 - MW, y0 - MW, x1 + MW, y1 + MW)
        sides = [((x0 - MW, y0 - MW), (x1 + MW, y0 - MW), (x1, y0), (x0, y0), (0, y0 - MW, 0, y0), 1.0),
                 ((x0 - MW, y1 + MW), (x1 + MW, y1 + MW), (x1, y1), (x0, y1), (0, y1 + MW, 0, y1), 0.62),
                 ((x0 - MW, y0 - MW), (x0, y0), (x0, y1), (x0 - MW, y1 + MW), (x0 - MW, 0, x0, 0), 0.85),
                 ((x1 + MW, y0 - MW), (x1, y0), (x1, y1), (x1 + MW, y1 + MW), (x1 + MW, 0, x1, 0), 0.7)]
        for a_, b_, c_, d_, g, k in sides:
            p = skia.Path()
            p.moveTo(*a_); p.lineTo(*b_); p.lineTo(*c_); p.lineTo(*d_); p.close()
            gp = lin(*g, [shade(GILT[i], k) for i in range(len(GILT))], [0.0, 0.18, 0.3, 0.5, 0.66, 0.84, 1.0])
            c.drawPath(p, gp)
        c.drawRect(o0, paint((50, 30, 6), 0.9, stroke=10))
        c.drawRect(skia.Rect.MakeLTRB(x0 - MW * 0.62, y0 - MW * 0.62, x1 + MW * 0.62, y1 + MW * 0.62), paint((255, 236, 170), 0.4, stroke=8))
        c.drawRect(skia.Rect.MakeLTRB(x0 - MW * 0.32, y0 - MW * 0.32, x1 + MW * 0.32, y1 + MW * 0.32), paint((70, 42, 10), 0.6, stroke=10))
        # beads on the inner lip
        step = 70.0
        bp_d, bp_l = paint((96, 60, 16), 0.9), paint((255, 230, 160), 0.85)
        for (ax, ay, bx, by) in ((x0, y0 - 24, x1, y0 - 24), (x0, y1 + 24, x1, y1 + 24),
                                 (x0 - 24, y0, x0 - 24, y1), (x1 + 24, y0, x1 + 24, y1)):
            n = int(max(abs(bx - ax), abs(by - ay)) / step)
            for i in range(n + 1):
                bx_, by_ = ax + (bx - ax) * i / max(1, n), ay + (by - ay) * i / max(1, n)
                c.drawCircle(bx_ + 4, by_ + 5, 15, bp_d)
                c.drawCircle(bx_ - 3, by_ - 3, 7, bp_l)
        # corner rosettes
        for (qx, qy) in ((x0 - MW / 2, y0 - MW / 2), (x1 + MW / 2, y0 - MW / 2), (x0 - MW / 2, y1 + MW / 2), (x1 + MW / 2, y1 + MW / 2)):
            c.drawCircle(qx, qy, 78, paint((0, 0, 0), 0.4, blur=10))
            c.drawCircle(qx, qy, 72, lin(qx - 72, qy - 72, qx + 72, qy + 72, [(255, 238, 170), (200, 150, 64), (96, 60, 16)]))
            for k in range(8):
                ang = k * math.pi / 4
                c.drawCircle(qx + 44 * math.cos(ang), qy + 44 * math.sin(ang), 16, paint((120, 80, 24), 0.8))
            c.drawCircle(qx, qy, 22, paint((255, 240, 190), 0.9))
        # the ebonised panel
        r = skia.Rect.MakeLTRB(x0, y0, x1, y1)
        c.drawRect(r, lin(0, y0, 0, y1, [(24, 19, 18), MAT, (12, 9, 9)], [0.0, 0.4, 1.0]))
        c.save(); c.clipRect(r)
        ip = paint((0, 0, 0), 0.75, stroke=90, blur=60)
        c.drawRect(r, ip)
        c.restore()


class PictureLight(It):
    """A brass picture light over a frame: a curved arm from the top moulding, a long hood, a warm pool on the panel."""
    z = -40

    def __init__(self, cx, y_top, width=1500.0, reach=2600.0, k=1.0):
        super().__init__(-5.0, None, None, False)
        self.cx, self.y, self.w, self.reach, self.k = cx, y_top, width, reach, k

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.cx - 2200, self.y - 500, self.cx + 2200, self.y + self.reach * 1.6)

    def draw(self, c, res, t):
        x, y, w, R, k = self.cx, self.y, self.w, self.reach, self.k
        add_glow(c, x, y + R * 0.55, R * 1.05, (120, 76, 44), 0.30 * k, sy=0.85)
        add_glow(c, x, y + R * 0.22, R * 0.62, (170, 120, 70), 0.20 * k, sy=0.6)
        # arm
        p = skia.Path()
        p.moveTo(x - 20, y - MW - 10); p.cubicTo(x - 20, y - MW - 260, x - 20, y - MW - 260, x - 20, y - MW - 330)
        c.drawPath(p, paint((0, 0, 0), 0.5, stroke=46, blur=16))
        c.drawRect(skia.Rect.MakeLTRB(x - 30, y - MW - 330, x + 30, y - MW - 10), lin(x - 30, 0, x + 30, 0,
                   [(110, 74, 24), (255, 226, 150), (150, 104, 40)]))
        # hood
        hy = y - MW - 420
        c.drawRRect(rrect(x - w / 2 + 30, hy + 40, x + w / 2 + 50, hy + 230, 90), paint((0, 0, 0), 0.6, blur=36))
        c.drawRRect(rrect(x - w / 2, hy, x + w / 2, hy + 190, 90), lin(0, hy, 0, hy + 190,
                    [(255, 236, 170), (214, 166, 80), (140, 94, 30), (90, 56, 14)], [0.0, 0.3, 0.7, 1.0]))
        c.drawRRect(rrect(x - w / 2 + 40, hy + 140, x + w / 2 - 40, hy + 190, 26), paint((255, 244, 214), 0.95))
        add_glow(c, x, hy + 175, w * 0.55, LAMP, 0.55, sy=0.22)
        for ex in (x - w / 2, x + w / 2):
            c.drawCircle(ex, hy + 95, 60, lin(ex - 60, hy + 35, ex + 60, hy + 155, [(255, 236, 170), (150, 104, 40)]))


class Glass(It):
    """The black-glass bid board inside a frame: a deep black pane, a thin gilt fillet, one soft diagonal reflection."""
    z = -30

    def __init__(self, x0, y0, x1, y1):
        super().__init__(-5.0, None, None, False)
        self.r = (x0, y0, x1, y1)

    def bounds(self, res):
        x0, y0, x1, y1 = self.r
        return skia.Rect.MakeLTRB(x0 - 100, y0 - 100, x1 + 100, y1 + 100)

    def draw(self, c, res, t):
        x0, y0, x1, y1 = self.r
        r = skia.Rect.MakeLTRB(x0, y0, x1, y1)
        c.drawRect(r, lin(0, y0, 0, y1, [(10, 9, 10), (4, 4, 5), (9, 8, 8)]))
        c.save(); c.clipRect(r)
        p = skia.Path()
        p.moveTo(x0 + 400, y0); p.lineTo(x0 + 1150, y0); p.lineTo(x0 + 300, y1); p.lineTo(x0 - 450, y1); p.close()
        c.drawPath(p, paint((255, 250, 240), 0.035, blur=60))
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y0 + 260), lin(0, y0, 0, y0 + 260, [(255, 240, 210, 18), (0, 0, 0, 0)]))
        c.restore()
        c.drawRect(r, paint((214, 168, 80), 0.9, stroke=16))
        c.drawRect(skia.Rect.MakeLTRB(x0 + 40, y0 + 40, x1 - 40, y1 - 40), paint((214, 168, 80), 0.35, stroke=5))


class Seal(It):
    """A rubber-stamp impression slammed on at t_in: a double-ruled box, rotated, with one or two lines of caps."""
    z = 78

    def __init__(self, lines, x, y, size, t_in, rot=-7.0, rgb=CREAM, font="head", sub=None, t_out=None):
        super().__init__(t_in, t_out, None, True)
        self.lines, self.x, self.y, self.size, self.rot, self.rgb, self.font, self.sub = lines, x, y, size, rot, rgb, font, sub

    def bounds(self, res):
        s = self.size
        return skia.Rect.MakeLTRB(self.x - 9 * s, self.y - 4 * s, self.x + 9 * s, self.y + 4 * s)

    def cues(self):
        return [("stamp", self.t_in, 0.32, {})]

    def shakes(self):
        return [(self.t_in, 9.0, 0.25)]

    def draw(self, c, res, t):
        u = (t - self.t_in) / 0.16
        if u <= 0:
            return
        a = self.fade(t) * min(1.0, u * 1.4)
        sc = 1.0 + 0.5 * (1 - ease_out_cubic(min(1.0, u)))
        s = self.size
        w = max(tw(res, ln, s, self.font, 0.06) for ln in self.lines)
        if self.sub:
            w = max(w, tw(res, self.sub, s * 0.42, "noteb", 0.08))
        hh = s * (1.05 * len(self.lines) + (0.55 if self.sub else 0.0)) + s * 0.5
        c.save()
        c.translate(self.x, self.y); c.rotate(self.rot); c.scale(sc, sc)
        x0, y0, x1, y1 = -w / 2 - s * 0.38, -hh / 2, w / 2 + s * 0.38, hh / 2
        c.saveLayer(skia.Rect.MakeLTRB(x0 - 60, y0 - 60, x1 + 60, y1 + 60), paint((0, 0, 0), a))
        c.drawRRect(rrect(x0, y0, x1, y1, s * 0.12), paint(self.rgb, 0.92, stroke=s * 0.085))
        c.drawRRect(rrect(x0 + s * 0.16, y0 + s * 0.16, x1 - s * 0.16, y1 - s * 0.16, s * 0.07), paint(self.rgb, 0.92, stroke=s * 0.035))
        yb = y0 + s * 0.25 + cap_h(res, self.font, s) + s * 0.13
        for ln in self.lines:
            dtext(c, res, ln, 0, yb, s, self.font, paint(self.rgb, 0.95), 0.06, "center")
            yb += s * 1.05
        if self.sub:
            dtext(c, res, self.sub, 0, yb - s * 0.35, s * 0.42, "noteb", paint(self.rgb, 0.95), 0.08, "center")
        # worn ink: speckles knocked out of the impression
        ko = paint((0, 0, 0), 1.0)
        ko.setBlendMode(skia.BlendMode.kDstOut)
        for i in range(70):
            px = x0 + (x1 - x0) * hsh(i, 3)
            py = y0 + (y1 - y0) * hsh(i, 7)
            c.drawCircle(px, py, s * (0.012 + 0.03 * hsh(i, 11)), ko)
        c.restore()
        c.restore()


class Paddle(It):
    """An auction bidder's paddle: an ivory oval disc with a gilt rim on a turned mahogany handle; rises in at t_in."""
    z = 20

    def __init__(self, cx, cy, w, h, handle, t_in, rot=-3.0, t_out=None):
        super().__init__(t_in, t_out, None, True)
        self.cx, self.cy, self.w, self.h, self.handle, self.rot = cx, cy, w, h, handle, rot

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.cx - self.w, self.cy - self.h, self.cx + self.w, self.cy + self.h / 2 + self.handle + 600)

    def cues(self):
        return [("slide", self.t_in, 0.16, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        a = self.appear(t, 0.25) * self.fade(t)
        if a <= 0.01:
            return
        u = 1.0 if self.t_in <= 0 else min(1.0, (t - self.t_in) / 0.35)
        dy = 260 * (1 - ease_out_cubic(u))
        cx, cy, w, h = self.cx, self.cy + dy, self.w, self.h
        c.save()
        c.rotate(self.rot, cx, cy + h / 2)
        c.saveLayer(None, paint((0, 0, 0), a))
        hb = cy + h / 2 - 40
        # handle
        c.drawRRect(rrect(cx - 70 + 40, hb + 60, cx + 70 + 60, hb + self.handle + 80, 60), paint((0, 0, 0), 0.55, blur=40))
        hr = skia.Rect.MakeLTRB(cx - 70, hb, cx + 70, hb + self.handle)
        c.save(); c.clipRRect(rrect(cx - 70, hb, cx + 70, hb + self.handle, 60), True)
        tile_rect(c, tex(res, "wood", 512), hr, BOARD.WOOD_W * 0.4, cx - 70, hb)
        c.drawRect(hr, lin(cx - 70, 0, cx + 70, 0, [(0, 0, 0, 120), (255, 220, 190, 50), (0, 0, 0, 0), (0, 0, 0, 140)], [0, 0.3, 0.6, 1]))
        c.restore()
        c.drawRRect(rrect(cx - 95, hb - 10, cx + 95, hb + 90, 30), gilt_paint(cx - 95, hb - 10, cx + 95, hb + 90))
        # disc
        oval = skia.Rect.MakeLTRB(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2)
        c.drawOval(oval.makeOffset(50, 80), paint((0, 0, 0), 0.6, blur=60))
        c.drawOval(skia.Rect.MakeLTRB(cx - w / 2 - 34, cy - h / 2 - 34, cx + w / 2 + 34, cy + h / 2 + 34),
                   gilt_paint(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2))
        c.save(); c.clipPath(skia.Path().addOval(oval), True)
        tile_rect(c, tex(res, "paper", 512), oval, BOARD.PAPER_W, cx - w / 2, cy - h / 2)
        c.drawRect(oval, rad(cx - w * 0.2, cy - h * 0.25, max(w, h) * 0.8, [(255, 250, 235, 40), (0, 0, 0, 0), (60, 40, 20, 70)], [0, 0.6, 1]))
        c.restore()
        c.drawOval(skia.Rect.MakeLTRB(cx - w / 2 + 60, cy - h / 2 + 60, cx + w / 2 - 60, cy + h / 2 - 60), paint((176, 130, 56), 0.7, stroke=10))
        c.restore()
        c.restore()


class Column(It):
    """A gilt column on a moulded base, rising from base_y to its height over dur from t_rise (gold-leaf seams across it).
    t_shrink / h_to: it sinks to a lower height later."""
    z = 20

    def __init__(self, x, base_y, w, h, t_rise, dur=0.6, rgb=None, t_in=-5.0, seam=160.0):
        super().__init__(t_in, None, None, True)
        self.x, self.base, self.w, self.h, self.t_rise, self.dur, self.seam = x, base_y, w, h, t_rise, dur, seam
        self.rgb = rgb

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w, self.base - self.h - 400, self.x + self.w, self.base + 300)

    def cues(self):
        return [("slide", self.t_rise, 0.12 + 0.1 * min(1.0, self.h / 2000), {})] if self.t_rise > 0 else []

    def top(self):
        return self.base - self.h

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or t < self.t_in:
            return
        u = 1.0 if t >= self.t_rise + self.dur else max(0.0, (t - self.t_rise) / self.dur)
        h = self.h * ease_out_cubic(u)
        x0, x1 = self.x - self.w / 2, self.x + self.w / 2
        # plinth
        c.drawRect(skia.Rect.MakeLTRB(x0 - 70, self.base, x1 + 70, self.base + 70), gilt_paint(0, self.base, 0, self.base + 70, 0.9 * a))
        if h < 2:
            return
        y0 = self.base - h
        c.drawRect(skia.Rect.MakeLTRB(x0 + 40, y0 + 40, x1 + 70, self.base), paint((0, 0, 0), 0.55 * a, blur=40))
        r = skia.Rect.MakeLTRB(x0, y0, x1, self.base)
        if self.rgb is None:
            p = lin(x0, 0, x1, 0, [(110, 70, 22), (240, 198, 108), (255, 238, 172), (204, 156, 66), (120, 80, 24)],
                    [0.0, 0.25, 0.4, 0.7, 1.0])
        else:
            rgb = self.rgb
            p = lin(x0, 0, x1, 0, [shade(rgb, 0.5), shade(rgb, 1.0), mix(rgb, (255, 255, 255), 0.4), shade(rgb, 0.85), shade(rgb, 0.5)],
                    [0.0, 0.25, 0.4, 0.7, 1.0])
        p.setAlphaf(a)
        c.drawRect(r, p)
        sp = paint((90, 56, 14), 0.35 * a, stroke=5)
        y = self.base - self.seam
        while y > y0 + 10:
            c.drawLine(x0, y, x1, y, sp)
            y -= self.seam
        c.drawRect(skia.Rect.MakeLTRB(x0 - 26, y0 - 34, x1 + 26, y0 + 6), gilt_paint(0, y0 - 34, 0, y0 + 6, a))


class HBar(It):
    """A horizontal gilt bar, drawn on left to right over dur from t_in."""
    z = 20

    def __init__(self, x0, y, w, h, t_in, dur=0.6, rgb=None, t_out=None):
        super().__init__(t_in, t_out, None, True)
        self.x0, self.y, self.w, self.h, self.dur, self.rgb = x0, y, w, h, dur, rgb

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, self.y - 300, self.x0 + self.w + 300, self.y + self.h + 300)

    def cues(self):
        return [("slide", self.t_in, 0.14, {})]

    def draw(self, c, res, t):
        a = self.fade(t)
        u = (t - self.t_in) / self.dur
        if u <= 0 or a <= 0.01:
            return
        w = self.w * ease_out_cubic(min(1.0, u))
        x0, y0, y1 = self.x0, self.y, self.y + self.h
        c.drawRect(skia.Rect.MakeLTRB(x0 + 30, y0 + 40, x0 + w + 40, y1 + 50), paint((0, 0, 0), 0.55 * a, blur=30))
        rgb = self.rgb
        if rgb is None:
            p = lin(0, y0, 0, y1, [(255, 238, 172), (238, 192, 100), (176, 124, 44), (110, 70, 22)], [0.0, 0.3, 0.7, 1.0])
        else:
            p = lin(0, y0, 0, y1, [mix(rgb, (255, 255, 255), 0.4), rgb, shade(rgb, 0.6)], [0.0, 0.35, 1.0])
        p.setAlphaf(a)
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x0 + w, y1), p)


class PressRelease(It):
    """A recreation of Yahoo's 11 Feb 2008 release on ivory paper: the real headline (4 lines) and dateline, grey rows
    for the body; hl = index of the headline line to gild at t_hi (a gold marker swipe behind it)."""
    z = 15

    def __init__(self, cx, cy, w, h, t_in, head, dateline, size, hl, t_hi, rot=-1.0):
        super().__init__(t_in, None, None, True)
        self.cx, self.cy, self.w, self.h, self.head, self.dateline, self.size = cx, cy, w, h, head, dateline, size
        self.hl, self.t_hi, self.rot = hl, t_hi, rot

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.cx - self.w, self.cy - self.h, self.cx + self.w, self.cy + self.h)

    def cues(self):
        return [("slide", self.t_in, 0.18, {}), ("marker", self.t_hi, 0.22, {})]

    def draw(self, c, res, t):
        a = self.appear(t, 0.3) * self.fade(t)
        if a <= 0.01:
            return
        u = 1.0 if self.t_in <= 0 else min(1.0, (t - self.t_in) / 0.4)
        dx = -320 * (1 - ease_out_cubic(u))
        cx, cy, w, h, s = self.cx + dx, self.cy, self.w, self.h, self.size
        c.save()
        c.rotate(self.rot, cx, cy)
        c.saveLayer(None, paint((0, 0, 0), a))
        r = skia.Rect.MakeLTRB(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2)
        c.drawRect(r.makeOffset(50, 70), paint((0, 0, 0), 0.6, blur=60))
        c.save(); c.clipRect(r, True)
        tile_rect(c, tex(res, "paper", 512), r, BOARD.PAPER_W, cx - w / 2, cy - h / 2)
        c.drawRect(r, lin(0, r.top(), 0, r.bottom(), [(255, 250, 235, 30), (0, 0, 0, 0), (60, 40, 10, 45)]))
        c.restore()
        y = cy - h / 2 + 170 + cap_h(res, "label", s)
        for i, ln in enumerate(self.head):
            if i == self.hl and t >= self.t_hi:
                v = min(1.0, (t - self.t_hi) / 0.45)
                ww = tw(res, ln, s, "label", 0.02)
                hx0 = cx - ww / 2 - 40
                hr = skia.Rect.MakeLTRB(hx0, y - cap_h(res, "label", s) - 40, hx0 + (ww + 80) * ease_in_out(v), y + 40)
                hp = lin(0, hr.top(), 0, hr.bottom(), [(255, 222, 120), (236, 186, 70), (214, 160, 50)])
                hp.setAlphaf(0.85)
                c.drawRect(hr, hp)
            dtext(c, res, ln, cx, y, s, "label", paint(INK, 0.95), 0.02, "center")
            y += s * 1.16
        y += s * 0.25
        dl = self.dateline
        ds = s * 0.56
        wdl = dtext(c, res, dl, cx - w / 2 + 170, y, ds, "note", paint(INK_M, 0.95), 0.01, "left")
        gp = paint((150, 140, 128), 0.55)
        c.drawRRect(rrect(cx - w / 2 + 170 + wdl + 50, y - ds * 0.55, cx + w / 2 - 170, y - ds * 0.12, ds * 0.15), gp)
        y += ds * 1.25
        k = 0
        while y < cy + h / 2 - 140:
            x1 = cx + w / 2 - 170 - (420 if k % 3 == 2 else 0) * hsh(k, 5)
            c.drawRRect(rrect(cx - w / 2 + 170, y - ds * 0.55, x1, y - ds * 0.12, ds * 0.15), gp)
            y += ds * 1.1
            k += 1
        c.restore()
        c.restore()


class Leaves(It):
    """Sheets of gold leaf in a grid: n_slots places, `cols` a row, `pitch` apart, each leaf `size` wide. order 'up' fills
    rows from base_y upward, 'down' from top_y down. Leaf i shows the part min(1, n - i) of itself (a fraction is cut).
      lay=(t0, dur, n): leaves are laid one after another from t0 over dur up to n (else n0 from the start).
      rm=(t, n_after): the part above n_after lifts off and falls, fading.
      drain=(t, dur, n_keep): every leaf beyond n_keep fades to its empty place, from the far end back.
    Empty places show as faint gilt outlines when slots=True."""
    z = 25

    def __init__(self, x0, y_ref, cols, pitch, size, n_slots, order="down", n0=0.0, lay=None, rm=None, drain=None,
                 slots=True, t_in=-5.0, slot_a=0.25):
        super().__init__(t_in, None, None, True)
        self.x0, self.y_ref, self.cols, self.pitch, self.size, self.n_slots = x0, y_ref, cols, pitch, size, n_slots
        self.order, self.n0, self.lay, self.rm, self.drain, self.slots, self.slot_a = order, n0, lay, rm, drain, slots, slot_a
        rows = math.ceil(n_slots / cols)
        self.rows = rows

    def pos(self, i):
        cc, rr = i % self.cols, i // self.cols
        x = self.x0 + cc * self.pitch
        if self.order == "up":
            y = self.y_ref - (rr + 1) * self.pitch
        else:
            y = self.y_ref + rr * self.pitch
        g = (self.pitch - self.size) / 2
        return x + g, y + g

    def extent(self):
        w = self.cols * self.pitch
        hgt = self.rows * self.pitch
        if self.order == "up":
            return self.x0, self.y_ref - hgt, self.x0 + w, self.y_ref
        return self.x0, self.y_ref, self.x0 + w, self.y_ref + hgt

    def bounds(self, res):
        x0, y0, x1, y1 = self.extent()
        return skia.Rect.MakeLTRB(x0 - 600, y0 - 1200, x1 + 600, y1 + 600)

    def cues(self):
        out = []
        if self.lay and self.lay[0] > 0:
            out.append(("ticks", self.lay[0], 0.2, {}))
        if self.rm:
            out.append(("slide", self.rm[0], 0.2, {}))
        if self.drain:
            out.append(("drop", self.drain[0], 0.22, {}))
        return out

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or t < self.t_in:
            return
        img = tex(res, "leaf", 256)
        s = self.size
        if self.slots:
            sp = paint((214, 170, 90), self.slot_a * a, stroke=max(4.0, s * 0.035))
            fp = paint((0, 0, 0), 0.35 * a)
            for i in range(self.n_slots):
                x, y = self.pos(i)
                c.drawRect(skia.Rect.MakeXYWH(x, y, s, s), fp)
                c.drawRect(skia.Rect.MakeXYWH(x, y, s, s), sp)
        # how much of each leaf is there now
        if self.lay:
            t0, dur, n = self.lay
            N = math.ceil(n)
        else:
            n = self.n0
            N = math.ceil(n)
        shadow = paint((0, 0, 0), 0.5 * a, blur=s * 0.12)
        for i in range(N):
            f = min(1.0, n - i)
            if f <= 0:
                continue
            dy, rot, la = 0.0, 0.0, 1.0
            if self.lay:
                ti = t0 + dur * i / max(1, N)
                if t < ti:
                    continue
                v = min(1.0, (t - ti) / 0.2)
                dy = -s * 0.5 * (1 - ease_out_cubic(v))
                rot = 9 * (1 - v) * (1 if i % 2 else -1)
                la = min(1.0, v * 2)
            keep = f
            if self.rm and t >= self.rm[0]:
                keep = max(0.0, min(f, self.rm[1] - i))
            if self.drain and t >= self.drain[0]:
                td, ddur, nk = self.drain
                if i >= math.floor(nk):
                    span = max(1.0, N - nk)
                    ti2 = td + ddur * (N - 1 - i) / span
                    v2 = min(1.0, max(0.0, (t - ti2) / 0.25))
                    target = max(0.0, min(1.0, nk - i))
                    keep = keep + (target - keep) * v2 if target < keep else keep
            x, y = self.pos(i)
            if keep > 0.003:
                c.save()
                if rot:
                    c.rotate(rot, x + s / 2, y + s / 2)
                c.clipRect(skia.Rect.MakeXYWH(x - 2, y - s * 0.6, s * keep + 2, s * 1.8))
                c.drawRect(skia.Rect.MakeXYWH(x + s * 0.06, y + s * 0.1 + dy, s, s), shadow)
                pp = skia.Paint(AntiAlias=True)
                pp.setAlphaf(a * la)
                c.drawImageRect(img, skia.Rect.MakeXYWH(x, y + dy, s, s), SAMPLING, pp)
                c.restore()
            # the part that comes off (rm): lifts, tilts and falls away
            if self.rm and t >= self.rm[0] and keep < f - 0.003:
                tr, n_after = self.rm
                j = i - math.floor(n_after)
                v = (t - tr - 0.06 * max(0, j)) / 0.9
                if 0 < v < 1:
                    c.save()
                    ox = s * (0.8 + 0.5 * hsh(i, 2)) * v * (1 if i % 2 else -1) + s * 0.6 * v
                    oy = -s * 1.2 * math.sin(v * math.pi * 0.6) + s * 3.0 * v * v
                    c.translate(ox, oy)
                    c.rotate(70 * v * (1 if i % 2 else -1), x + s / 2, y + s / 2)
                    c.clipRect(skia.Rect.MakeXYWH(x + s * keep, y - s * 0.6, s * (f - keep) + 2, s * 1.8))
                    pp = skia.Paint(AntiAlias=True)
                    pp.setAlphaf(a * (1 - v))
                    c.drawImageRect(img, skia.Rect.MakeXYWH(x, y, s, s), SAMPLING, pp)
                    c.restore()
            elif keep < f - 0.003 and self.drain and t >= self.drain[0]:
                # drained: the leaf's ghost fades in place
                pass


class Gavel(It):
    """A mahogany gavel over a round sound block; it falls at t_hit (with a small rebound) and strikes."""
    z = 30

    def __init__(self, bx, by, t_in, t_hit, s=1.0, t_out=None):
        super().__init__(t_in, t_out, None, True)
        self.bx, self.by, self.t_hit, self.s = bx, by, t_hit, s

    def bounds(self, res):
        s = self.s
        return skia.Rect.MakeLTRB(self.bx - 1300 * s, self.by - 1300 * s, self.bx + 1300 * s, self.by + 500 * s)

    def cues(self):
        return [("impact", self.t_hit, 0.34, {}), ("stamp", self.t_hit, 0.22, {})]

    def shakes(self):
        return [(self.t_hit, 12.0, 0.3)]

    def wood(self, c, res, r, rr, ox, oy, a):
        c.save(); c.clipRRect(rrect(r.left(), r.top(), r.right(), r.bottom(), rr), True)
        pp = skia.Paint(AntiAlias=True); pp.setAlphaf(a)
        tile_rect(c, tex(res, "wood", 512), r, BOARD.WOOD_W * 0.5, ox, oy, pp)
        c.restore()

    def draw(self, c, res, t):
        a = self.appear(t, 0.25) * self.fade(t)
        if a <= 0.01:
            return
        s, bx, by = self.s, self.bx, self.by
        # the angle of the gavel: raised -32 deg, falls over 0.16 s, rebounds to -5 and settles
        if t < self.t_hit - 0.16:
            ang = -32.0
        elif t < self.t_hit:
            ang = -32.0 * (1 - ease_in_out((t - self.t_hit + 0.16) / 0.16) ** 1.0)
        elif t < self.t_hit + 0.3:
            v = (t - self.t_hit) / 0.3
            ang = -5.0 * math.sin(v * math.pi)
        else:
            ang = 0.0
        c.save()
        c.saveLayer(None, paint((0, 0, 0), a))
        # sound block: a short mahogany cylinder seen a little from above
        bw, bh = 820 * s, 230 * s
        c.drawOval(skia.Rect.MakeLTRB(bx - bw / 2 + 40, by + 60, bx + bw / 2 + 80, by + bh + 120), paint((0, 0, 0), 0.6, blur=50))
        side = skia.Rect.MakeLTRB(bx - bw / 2, by, bx + bw / 2, by + bh)
        self.wood(c, res, side, 30, bx - bw / 2, by, 1.0)
        c.drawRect(side, lin(side.left(), 0, side.right(), 0, [(0, 0, 0, 150), (255, 220, 190, 40), (0, 0, 0, 0), (0, 0, 0, 170)], [0, 0.3, 0.6, 1]))
        c.drawRect(skia.Rect.MakeLTRB(bx - bw / 2, by + bh * 0.42, bx + bw / 2, by + bh * 0.58), gilt_paint(0, by + bh * 0.42, 0, by + bh * 0.58))
        top = skia.Rect.MakeLTRB(bx - bw / 2, by - 110 * s, bx + bw / 2, by + 110 * s)
        c.save(); c.clipPath(skia.Path().addOval(top), True)
        tile_rect(c, tex(res, "wood", 512), top, BOARD.WOOD_W * 0.5, bx, by)
        c.drawRect(top, rad(bx - bw * 0.15, by - 40 * s, bw * 0.6, [(255, 220, 180, 60), (0, 0, 0, 0), (0, 0, 0, 90)], [0, 0.6, 1]))
        c.restore()
        c.drawOval(top, paint((60, 26, 12), 0.8, stroke=8))
        # flash on the block at the strike
        if self.t_hit <= t < self.t_hit + 0.3:
            add_glow(c, bx - 120 * s, by - 60 * s, 520 * s, (255, 230, 170), 0.5 * (1 - (t - self.t_hit) / 0.3), sy=0.5)
        # the gavel: pivot at the handle's end (right), head over the block's left half
        px, py = bx + 1050 * s, by - 250 * s
        c.save()
        c.rotate(ang, px, py)
        hl, hw = 1000 * s, 70 * s
        c.drawRRect(rrect(px - hl + 40, py - hw / 2 + 60, px + 40, py + hw / 2 + 70, hw / 2), paint((0, 0, 0), 0.5, blur=30))
        hr = skia.Rect.MakeLTRB(px - hl, py - hw / 2, px, py + hw / 2)
        self.wood(c, res, hr, hw / 2, px - hl, py, 1.0)
        c.drawRect(hr, lin(0, hr.top(), 0, hr.bottom(), [(255, 220, 180, 60), (0, 0, 0, 0), (0, 0, 0, 150)]))
        c.drawCircle(px - 20 * s, py, 50 * s, lin(px - 70 * s, py - 50 * s, px + 30 * s, py + 50 * s, [(150, 70, 40), (60, 24, 12)]))
        # head: a mahogany cylinder across the handle, brass bands
        hx = px - hl - 20 * s
        head = skia.Rect.MakeLTRB(hx - 150 * s, py - 260 * s, hx + 150 * s, py + 250 * s)
        c.drawRRect(rrect(head.left() + 40, head.top() + 60, head.right() + 50, head.bottom() + 70, 60 * s), paint((0, 0, 0), 0.55, blur=40))
        self.wood(c, res, head, 60 * s, head.left(), head.top(), 1.0)
        c.drawRect(head, lin(head.left(), 0, head.right(), 0, [(0, 0, 0, 160), (255, 220, 190, 60), (0, 0, 0, 0), (0, 0, 0, 170)], [0, 0.35, 0.6, 1]))
        for yy in (py - 170 * s, py + 150 * s):
            c.drawRect(skia.Rect.MakeLTRB(head.left(), yy - 22 * s, head.right(), yy + 22 * s), gilt_paint(head.left(), 0, head.right(), 0))
        c.restore()
        c.restore()
        c.restore()


class Strike(It):
    """A line drawn across (strike-through, a rule) over dur from t_in."""
    z = 76

    def __init__(self, x0, x1, y, t_in, rgb=RED, width=30.0, dur=0.22, sound="snip", t_out=None, rot=0.0):
        super().__init__(t_in, t_out, None, True)
        self.x0, self.x1, self.y, self.rgb, self.width, self.dur, self.sound, self.rot = x0, x1, y, rgb, width, dur, sound, rot

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.y - 400, self.x1 + 300, self.y + 400)

    def cues(self):
        return [(self.sound, self.t_in, 0.16, {})] if self.sound else []

    def draw(self, c, res, t):
        u = (t - self.t_in) / self.dur
        a = self.fade(t)
        if u <= 0 or a <= 0.01:
            return
        x = self.x0 + (self.x1 - self.x0) * ease_out_cubic(min(1.0, u))
        c.save()
        if self.rot:
            c.rotate(self.rot, (self.x0 + self.x1) / 2, self.y)
        p = paint((0, 0, 0), 0.55 * a, stroke=self.width * 1.3, blur=10)
        c.drawLine(self.x0, self.y + 8, x, self.y + 8, p)
        p = paint(self.rgb, 0.95 * a, stroke=self.width)
        p.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawLine(self.x0, self.y, x, self.y, p)
        c.restore()


class Tick(It):
    """A check mark in gold, drawn on over 0.25 s."""
    z = 75

    def __init__(self, x, y, s, t_in, rgb=GOLD, width=60.0):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.s, self.rgb, self.width = x, y, s, rgb, width

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.s - 200, self.y - self.s - 200, self.x + self.s + 200, self.y + self.s + 200)

    def cues(self):
        return [("marker", self.t_in, 0.2, {})]

    def draw(self, c, res, t):
        u = (t - self.t_in) / 0.25
        if u <= 0:
            return
        a = self.fade(t)
        x, y, s = self.x, self.y, self.s
        p = skia.Path()
        p.moveTo(x - 0.45 * s, y - 0.02 * s)
        p.lineTo(x - 0.12 * s, y + 0.32 * s)
        p.lineTo(x + 0.55 * s, y - 0.55 * s)
        pp = partial_path(p, min(1.0, u))
        st = paint((0, 0, 0), 0.4 * a, stroke=self.width * 1.2, blur=12)
        st.setStrokeCap(skia.Paint.kRound_Cap); st.setStrokeJoin(skia.Paint.kRound_Join)
        c.save(); c.translate(10, 14); c.drawPath(pp, st); c.restore()
        st = paint(self.rgb, 0.96 * a, stroke=self.width)
        st.setStrokeCap(skia.Paint.kRound_Cap); st.setStrokeJoin(skia.Paint.kRound_Join)
        c.drawPath(pp, st)


class Plaque(It):
    """An engraved brass plaque: brushed brass (tiled, tinted), a bevelled edge, an engraved rule, four screws."""
    z = 10

    def __init__(self, x0, y0, x1, y1, t_in=-5.0):
        super().__init__(t_in, None, None, True)
        self.r = (x0, y0, x1, y1)
        self._cf = skia.ColorFilters.Blend(col((226, 180, 96)), skia.BlendMode.kModulate)

    def bounds(self, res):
        x0, y0, x1, y1 = self.r
        return skia.Rect.MakeLTRB(x0 - 300, y0 - 300, x1 + 300, y1 + 400)

    def cues(self):
        return [("pop", self.t_in, 0.14, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        a = self.appear(t) * self.fade(t)
        if a <= 0.01:
            return
        x0, y0, x1, y1 = self.r
        r = skia.Rect.MakeLTRB(x0, y0, x1, y1)
        c.drawRect(r.makeOffset(40, 60), paint((0, 0, 0), 0.6 * a, blur=50))
        c.drawRect(skia.Rect.MakeLTRB(x0 - 30, y0 - 30, x1 + 30, y1 + 30), gilt_paint(x0, y0, x1, y1, a))
        c.save(); c.clipRect(r)
        pp = skia.Paint(AntiAlias=True); pp.setColorFilter(self._cf); pp.setAlphaf(a)
        tile_rect(c, tex(res, "brushed", 512), r, BOARD.BRUSH_W, x0, y0, pp)
        c.drawRect(r, lin(x0, y0, x1, y1, [(255, 240, 200, int(50 * a)), (0, 0, 0, 0), (60, 30, 0, int(80 * a))]))
        c.restore()
        c.drawRect(skia.Rect.MakeLTRB(x0 + 70, y0 + 70, x1 - 70, y1 - 70), paint((90, 60, 20), 0.7 * a, stroke=8))
        c.drawRect(skia.Rect.MakeLTRB(x0 + 78, y0 + 78, x1 - 62, y1 - 62), paint((255, 236, 180), 0.35 * a, stroke=4))
        for (sx, sy) in ((x0 + 40, y0 + 40), (x1 - 40, y0 + 40), (x0 + 40, y1 - 40), (x1 - 40, y1 - 40)):
            c.drawCircle(sx, sy, 22, paint((96, 64, 20), a))
            c.drawLine(sx - 14, sy - 6, sx + 14, sy + 6, paint((60, 36, 10), a, stroke=5))
            c.drawCircle(sx - 6, sy - 6, 7, paint((255, 236, 190), 0.7 * a))


class LotCard(It):
    """An ivory lot card or estimate tag (rotated), a thin gilt edge; tag=True adds a punched hole with a brass
    eyelet and a string up to the frame. Pops in at t_in."""
    z = 12

    def __init__(self, x0, y0, x1, y1, t_in=-5.0, rot=0.0, tag=False, t_out=None):
        super().__init__(t_in, t_out, None, True)
        self.r, self.rot, self.tag = (x0, y0, x1, y1), rot, tag

    def bounds(self, res):
        x0, y0, x1, y1 = self.r
        return skia.Rect.MakeLTRB(x0 - 400, y0 - 1200, x1 + 400, y1 + 400)

    def cues(self):
        return [("pop", self.t_in, 0.16, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        a = self.appear(t, 0.25) * self.fade(t)
        if a <= 0.01:
            return
        u = 1.0 if self.t_in <= 0 else min(1.0, (t - self.t_in) / 0.3)
        sc = 1.06 - 0.06 * ease_out_back(u)
        x0, y0, x1, y1 = self.r
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        c.save()
        c.translate(cx, cy); c.rotate(self.rot); c.scale(sc, sc); c.translate(-cx, -cy)
        c.saveLayer(None, paint((0, 0, 0), a))
        if self.tag:
            hx, hy = x0 + 200, cy
            c.drawLine(hx, hy, hx - 160, y0 - 900, paint((0, 0, 0), 0.4, stroke=22, blur=10))
            c.drawLine(hx, hy, hx - 180, y0 - 900, paint((222, 206, 176), 0.95, stroke=14))
        r = skia.Rect.MakeLTRB(x0, y0, x1, y1)
        c.drawRect(r.makeOffset(40, 60), paint((0, 0, 0), 0.6, blur=50))
        path = skia.Path()
        if self.tag:
            cut = (y1 - y0) * 0.28
            path.moveTo(x0 + cut, y0); path.lineTo(x1, y0); path.lineTo(x1, y1); path.lineTo(x0 + cut, y1)
            path.lineTo(x0, y1 - cut); path.lineTo(x0, y0 + cut); path.close()
        else:
            path.addRect(r)
        c.save(); c.clipPath(path, True)
        tile_rect(c, tex(res, "paper", 512), r, BOARD.PAPER_W, x0, y0)
        c.drawRect(r, lin(0, y0, 0, y1, [(255, 250, 235, 30), (0, 0, 0, 0), (60, 40, 10, 50)]))
        c.restore()
        c.drawPath(path, paint((176, 130, 56), 0.9, stroke=14))
        if self.tag:
            hx, hy = x0 + 200, cy
            c.drawCircle(hx, hy, 70, gilt_paint(hx - 70, hy - 70, hx + 70, hy + 70))
            c.drawCircle(hx, hy, 40, paint((20, 14, 12)))
        c.restore()
        c.restore()


class Band(Item):
    """Bottom (top=False): from y down, the wall again (world-anchored), darkened, so the captions and the fixed lines sit
    on the wall and nothing of the story shows through. Top (top=True): a dark fade (the player's icons)."""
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
        pp.setAlphaf(0.40)
        tile_rect(c, tex(res, "wall", 1024), res.view, BOARD.WALL_W, 0, 0, pp)
        c.restore()
        if not self.top:
            c.drawRect(r, lin(0, y0, 0, H, [(0, 0, 0, 70), (0, 0, 0, 50), (0, 0, 0, 170)], [0.0, 0.3, 1.0]))
        else:
            c.drawRect(r, paint((0, 0, 0), 0.45))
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
        fs = min([H * self.fs] + [fit(res, s, 0.78 * W, "noteb", 0.03) for s in self.lines])
        for i, s in enumerate(self.lines):
            x, y = 0.465 * W, H * (self.fy + i * self.gap)
            dtext(c, res, s, x, y, fs, "noteb", paint((0, 0, 0), 0.85, blur=fs * 0.25), 0.03, "center")
            dtext(c, res, s, x, y, fs, "noteb", paint((226, 220, 212), 0.92), 0.03, "center")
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
    look = dict(board="wall.png", bg=BG, grade=(1.03, 0.99, 0.95), grain=0.022, glow=0.30, vignette=0.6, curve=0.2, dim=DIM)
    film = Film(dur, fps=30, look=look)
    kit.use_look("night")
    film.fade_in, film.fade_out = 0.0, 0.0                       # the last frame IS the first frame
    film.room_tone = [[0, dur]]
    add = film.add
    film._frames = []
    film._labels = []
    res = doc.res()

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.24, zmax=1.6, radius=None, anchor="center"):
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

    world = Saleroom()
    film.items[film.items.index(film.board)] = world
    film.board = world
    hold0 = math.ceil((dur - 0.6) * 30) / 30                     # the last 0.6 s hold the frame-0 key

    # ------------------------------------------------------------ word times
    t1_forty, t1_ms, t1_yahoo = W(1, "Forty"), W(1, "Microsoft"), W(1, "Yahoo")
    t2_said, t2_no, t2_nine, t2_core, t2_sold, t2_tenth = (W(2, "said"), W(2, " no"), W(2, "Nine"), W(2, "core"),
                                                            W(2, "sold"), W(2, "tenth"))
    t3_feb, t3_thirty, t3_share, t3_sixty, t3_prem = (W(3, "February"), W(3, "thirty"), W(3, "share"), W(3, "sixty"),
                                                      W(3, "premium"))
    t4_board, t4_subst, t4_under = W(4, "board"), W(4, "substantially"), W(4, "undervalued")
    t5_even, t5_thirty, t5_enough = W(5, "Even"), W(5, "thirty"), W(5, "enough")
    t6_ad, t6_google, t6_rev, t6_fell = W(6, "ad m"), W(6, "Google"), W(6, "revenue"), W(6, "fell")
    t7_twenty, t7_verizon, t7_agreed, t7_four, t7_bill = (W(7, "twenty"), W(7, "Verizon"), W(7, "agreed"), W(7, "four"),
                                                          W(7, "billion"))
    t8_two, t8_breach, t8_three, t8_off = W(8, "Two"), W(8, "breaches"), W(8, "Three"), W(8, "off")
    t9_june, t9_sold, t9_four, t9_bill = W(9, "June"), W(9, "sold"), W(9, "four"), W(9, "billion")
    t10_price, t10_left, t10_asian, t10_stakes = W(10, "price"), W(10, "left"), W(10, "Asian"), W(10, "stakes")
    t11_lesson, t11_bus, t11_future, t11_cash, t11_past, t11_head = (W(11, "Lesson"), W(11, "business"), W(11, "future"),
                                                                     W(11, "cash"), W(11, "past"), W(11, "headlines"))
    t12_think, t12_worth, t12_bet, t12_fact = W(12, "Thinking"), W(12, "worth"), W(12, "bet"), W(12, "fact")
    t13_and, t13_bet, t13_against = W(13, "And"), W(13, "bet"), W(13, "against")

    # ============================================================ the frames and lights
    frames = {
        "A": (XL, R0 + 520, R0 + 5150), "B": (XL, R1 + 520, R1 + 5150), "C": (XL, R2 + 520, R2 + 5150),
        "D": (XL, R3 + 520, R3 + 5150), "E": (XR, R3 + 520, R3 + 5150), "F": (XR, R2 + 520, R2 + 5150),
        "G": (XR, R1 + 520, R1 + 4300), "H": (XR, R0 + 520, R0 + 4300),
    }
    rows = {"A": R0, "B": R1, "C": R2, "D": R3, "E": R3, "F": R2, "G": R1, "H": R0}
    for key, (cx, y0, y1) in frames.items():
        add(GiltFrame(cx, y0, y1, rows[key]))
        add(PictureLight(cx, y0, 1500, (y1 - y0) * 0.62, 1.0))

    # ============================================================ A: the hook (frame 0, lines 1, 2, 13)
    xa = XL
    add(Glass(xa - 1680, R0 + 640, xa + 1680, R0 + 3330))
    lab("WHY DID YAHOO", xa, R0 + 1080, 300, "fig", "cream", track=0.03, max_w=3150, z=72)
    lab("SAY NO TO", xa, R0 + 1450, 300, "fig", "cream", track=0.03, max_w=3150, z=72)
    n446 = lab(F.OFFER_NUM_TXT, xa, R0 + 2400, 1000, "fig", "gold", track=0.0, max_w=3150, z=74,
               halo=0.6, glow=0.32)
    n446.shine = t1_forty - 0.05
    nb = lab("BILLION?", xa, R0 + 2960, 520, "fig", "gold", track=0.02, max_w=3150, z=74, halo=0.6)
    nb.shine = t1_forty + 0.3
    lab("MICROSOFT'S OFFER  \u00b7  FEB 1, 2008", xa, R0 + 3200, 175, "noteb", "mute", track=0.06, max_w=3000, z=74)
    # line 2 (they leave during the final wide shot: the loop's last frame must equal frame 0)
    t_wide = L(13) + 0.55
    t_l2 = t_wide - 0.1
    add(Seal(["NO"], xa - 1130, R0 + 3800, 270, t2_no - 0.03, rot=-8.0, rgb=CREAM, t_out=t_l2))
    lab("YAHOO'S BOARD, UNANIMOUSLY", xa - 600, R0 + 3770, 200, "label", "cream", t_in=t2_said - 0.1, align="left",
        track=0.04, z=74, t_out=t_l2, max_w=2150)
    lab("FEB 11, 2008", xa - 600, R0 + 3980, 160, "noteb", "mute", t_in=t2_said, align="left", track=0.06, z=74, t_out=t_l2)
    bx0, bw_full = xa - 1560, 3120.0
    lab("2008  \u00b7  MICROSOFT'S OFFER FOR ALL OF YAHOO", bx0, R0 + 4290, 165, "noteb", "cream", t_in=t2_nine - 0.1,
        align="left", track=0.04, max_w=3100, z=74, t_out=t_l2)
    add(HBar(bx0, R0 + 4340, bw_full, 190, t2_nine, dur=0.55, t_out=t_l2))
    lab("2017  \u00b7  THE CORE BUSINESS SOLD FOR", bx0, R0 + 4720, 165, "noteb", "cream", t_in=t2_core - 0.1, align="left",
        track=0.04, max_w=3100, z=74, t_out=t_l2)
    add(HBar(bx0, R0 + 4770, bw_full * F.RATIO, 190, t2_sold, dur=0.3, t_out=t_l2))
    lab(F.TENTH_TXT, bx0 + bw_full * F.RATIO + 120, R0 + 4975, 330, "fig", "gold", t_in=t2_sold, t_land=t2_tenth, align="left",
        track=0.0, z=74, t_out=t_l2, sound="impact")
    lab("BARS TO SCALE", xa + 1560, R0 + 4975, 140, "noteb", "mute", t_in=t2_sold + 0.2, align="right", track=0.08, z=74,
        t_out=t_l2)
    a_box0 = (XL - 1700, R0 + 620, XL + 1700, R0 + 3360)
    a_box2 = (XL - 1700, R0 + 620, XL + 1700, R0 + 5040)

    # ============================================================ B: the bid (line 3)
    xb = XL
    lab("THE BID", xb - 1560, R1 + 1000, 300, "fig", "cream", t_in=L(3) - 0.3, align="left", track=0.05, z=74)
    lab("FEB 1, 2008", xb + 1560, R1 + 990, 210, "label", "gold", t_in=t3_feb - 0.05, align="right", track=0.05, z=74)
    pcx, pcy = xb - 830, R1 + 2500
    add(Paddle(pcx, pcy, 1450, 1600, 1250, L(3) - 0.15, rot=-3.0))
    lab("MICROSOFT", pcx, R1 + 2060, 205, "label", "ink", t_in=L(3) + 0.1, track=0.06, max_w=1150, z=74)
    lab(F.PER_SHARE_TXT, pcx + 10, R1 + 2800, 720, "fig", "ink", t_in=L(3) + 0.1, t_land=t3_thirty, track=0.0, z=74,
        sound="impact")
    lab("PER SHARE", pcx, R1 + 3060, 190, "label", "inkmute", t_in=L(3) + 0.15, track=0.06, z=74)
    cbase = R1 + 4180
    ch1 = 1300.0
    c1 = add(Column(xb + 330, cbase, 520, ch1, t3_share - 0.25, dur=0.45))
    c2 = add(Column(xb + 1100, cbase, 520, ch1 * F.BAR_RATIO, t3_sixty - 0.3, dur=0.55))
    lab("JAN 31", xb + 330, cbase + 290, 185, "label", "cream", t_in=t3_share - 0.2, track=0.05, z=74)
    lab("CLOSE", xb + 330, cbase + 500, 185, "label", "cream", t_in=t3_share - 0.2, track=0.05, z=74)
    lab("OFFER", xb + 1100, cbase + 290, 185, "label", "gold", t_in=t3_sixty - 0.2, track=0.05, z=74)
    lab(F.PER_SHARE_TXT, xb + 1100, cbase + 500, 185, "label", "gold", t_in=t3_sixty - 0.2, track=0.05, z=74)
    lab(F.PREMIUM_TXT, xb + 1100, c2.top() - 120, 380, "fig", "gold", t_in=t3_sixty - 0.3, t_land=t3_sixty, track=0.0, z=74,
        sound="impact")
    lab("HALF CASH, HALF STOCK  \u00b7  \u2248 " + F.OFFER_TXT + " IN ALL", xb, R1 + 4930, 160, "noteb", "mute",
        t_in=t3_prem, track=0.05, max_w=3150, z=74)
    b_box = (XL - 1700, R1 + 640, XL + 1700, R1 + 5000)

    # ============================================================ C: the reply (lines 4, 5)
    xc = XL
    head = ["YAHOO! BOARD OF DIRECTORS SAYS", "MICROSOFT'S PROPOSAL", "SUBSTANTIALLY UNDERVALUES", "YAHOO!"]
    assert " ".join(head) == F.REJECT_HEADLINE
    add(PressRelease(xc, R2 + 1900, 2950, 2300, L(4) - 0.35, head, "Sunnyvale, Calif., February 11, 2008 \u2014", 205, 2,
                     t4_subst - 0.05, rot=-1.0))
    lab("YAHOO RELEASE, FEB 11, 2008  \u00b7  RECREATION, HEADLINE AS PUBLISHED", xc, R2 + 3290, 150, "noteb", "mute",
        t_in=L(4) - 0.1, track=0.05, max_w=3150, z=74)
    p2x, p2y = xc - 1000, R2 + 4150
    add(Paddle(p2x, p2y, 1080, 1150, 700, L(5) - 0.2, rot=-4.0))
    lab("MICROSOFT", p2x, R2 + 3850, 150, "label", "ink", t_in=L(5), track=0.06, max_w=820, z=74)
    lab(F.RAISED_TXT, p2x + 10, R2 + 4400, 560, "fig", "ink", t_in=L(5), t_land=t5_thirty, track=0.0, z=74, sound="impact")
    lab("PER SHARE", p2x, R2 + 4590, 140, "label", "inkmute", t_in=L(5) + 0.05, track=0.06, z=74)
    add(Seal(["WITHDRAWN"], xc + 680, R2 + 3800, 210, t5_enough + 0.05, rot=-6.0, rgb=RED, sub="MAY 3, 2008"))
    qx = xc - 300
    lab("MICROSOFT'S LETTER:", qx, R2 + 4290, 165, "label", "gold", t_in=L(5) + 0.3, align="left", track=0.04, z=74,
        max_w=1900)
    lab("\u201c" + F.MS_QUOTE + "\u201d", qx, R2 + 4480, 160, "noteb", "cream", t_in=L(5) + 0.35, align="left",
        track=0.03, z=74, max_w=1950)
    lab("YAHOO, SAME DAY:", qx, R2 + 4710, 165, "label", "gold", t_in=L(5) + 0.5, align="left", track=0.04, z=74,
        max_w=1900)
    lab("OFFER \u201c" + F.YH_QUOTE + "\u201d", qx, R2 + 4900, 160, "noteb", "cream", t_in=L(5) + 0.55, align="left",
        track=0.03, z=74, max_w=1950)
    c_box4 = (XL - 1700, R2 + 640, XL + 1700, R2 + 3380)
    c_box5 = (XL - 1700, R2 + 640, XL + 1700, R2 + 5020)

    # ============================================================ D: where the ad money went (line 6)
    xd = XL
    lab("WHERE THE AD MONEY WENT", xd, R3 + 980, 255, "fig", "cream", t_in=L(6) - 0.3, track=0.03, max_w=3150, z=74)
    dbase = R3 + 4330
    kpx = 2750.0 / F.GOOG_16_B                                   # world px per $1 billion, one scale for all
    cols_d = [(xd - 1250, F.GOOG_08_B, F.GOOG_08_TXT, t6_ad, "cream", None),
              (xd - 450, F.GOOG_16_B, F.GOOG_16_TXT, t6_google - 0.15, "gold", None),
              (xd + 480, F.YH_REV_08_B, F.YH_08_TXT, t6_rev - 0.1, "cream", (196, 186, 176)),
              (xd + 1250, F.YH_REV_16_B, F.YH_16_TXT, t6_fell - 0.15, "red", (226, 120, 100))]
    for x_, v_, txt_, tt_, st_, rgb_ in cols_d:
        cc = add(Column(x_, dbase, 520, v_ * kpx, tt_, dur=0.45 if v_ < 30 else 0.7, rgb=rgb_, seam=200.0))
        lab(txt_, x_, cc.top() - 110, 300 if v_ > 50 else 230, "fig", st_, t_in=tt_, t_land=tt_ + (0.65 if v_ > 50 else 0.4),
            track=0.0, z=74, max_w=760)
    for x_ in (xd - 1250, xd + 480):
        lab("2008", x_, dbase + 300, 200, "label", "cream", t_in=L(6) - 0.2, track=0.05, z=74)
    for x_ in (xd - 450, xd + 1250):
        lab("2016", x_, dbase + 300, 200, "label", "cream", t_in=L(6) - 0.2, track=0.05, z=74)
    lab("GOOGLE AD REVENUE", xd - 850, dbase + 560, 200, "label", "gold", t_in=t6_google - 0.2, track=0.04, z=74, max_w=1550)
    lab("YAHOO REVENUE", xd + 865, dbase + 560, 200, "label", "cream", t_in=t6_rev - 0.2, track=0.04, z=74, max_w=1550)
    lab("ONE SCALE  \u00b7  YEARLY  \u00b7  10-K FILINGS", xd, dbase + 760, 145, "noteb", "mute", t_in=t6_fell, track=0.06,
        max_w=3100, z=74)
    d_box = (XL - 1700, R3 + 640, XL + 1700, dbase + 800)

    # ============================================================ E: Verizon (lines 7-9)
    xe = XR
    lab("VERIZON BUYS THE CORE", xe, R3 + 980, 250, "fig", "cream", t_in=L(7) - 0.3, track=0.03, max_w=3150, z=74)
    lab("YAHOO'S OPERATING BUSINESS  \u00b7  " + F.LEAF_KEY, xe, R3 + 1200, 150, "noteb", "mute", t_in=L(7) - 0.2,
        track=0.05, max_w=3150, z=74)
    rx = xe + 420                                                 # the sum's right edge
    lab("JUL 2016", xe - 1600, R3 + 1560, 165, "label", "gold", t_in=t7_twenty - 0.1, align="left", track=0.06, z=74)
    lab(F.VZ_ORIG_SHORT, rx, R3 + 2130, 520, "fig", "cream", t_in=t7_twenty, t_land=t7_four, align="right",
        track=0.0, z=74, sound="impact", max_w=2000)
    lab("FEB 2017", xe - 1600, R3 + 2330, 165, "label", "red", t_in=t8_two - 0.1, align="left", track=0.06, z=74)
    lab(F.VZ_CUT_SHORT, rx, R3 + 2760, 430, "fig", "red", t_in=t8_two, t_land=t8_three,
        align="right", track=0.0, z=74, max_w=2000)
    lab(f"{F.BREACHES} DATA BREACHES, DISCLOSED {F.BREACH_YEAR}", rx, R3 + 3000, 165, "label", "red", t_in=t8_breach - 0.1,
        align="right", track=0.04, z=74, max_w=2000)
    add(Strike(xe - 1600, rx, R3 + 3110, L(9) - 0.05, rgb=GOLD, width=18, dur=0.3, sound="pencil"))
    lab(F.VZ_FINAL_SHORT, rx, R3 + 3670, 520, "fig", "gold", t_in=L(9), t_land=t9_four, align="right",
        track=0.0, z=74, sound="impact", max_w=2000)
    lab("SOLD", xe - 1600, R3 + 4000, 250, "fig", "gold", t_in=t9_sold, align="left", track=0.08, z=74)
    lab("JUN 13, 2017", rx, R3 + 3990, 180, "label", "gold", t_in=t9_sold + 0.1, align="right", track=0.06, z=74)
    add(Gavel(xe - 820, R3 + 4500, L(9) - 0.6, t9_sold, s=0.8))
    # the stack of gold leaf: 4 a row, from the base up
    sx0, sbase, spitch, ssize = xe + 720, R3 + 4580, 230.0, 200.0
    stack = add(Leaves(sx0, sbase, 4, spitch, ssize, math.ceil(F.ORIG_LEAVES), order="up",
                       lay=(t7_verizon, max(0.6, t7_four - t7_verizon + 0.2), F.ORIG_LEAVES),
                       rm=(t8_three - 0.05, F.FINAL_LEAVES), slots=True, t_in=L(7) - 0.3, slot_a=0.22))
    lab(F.ORIG_LEAVES_TXT, sx0 + 2 * spitch, sbase + 230, 150, "noteb", "cream", t_in=t7_four + 0.2, track=0.05, z=74,
        t_out=t8_three - 0.1)
    lab(F.FINAL_LEAVES_TXT, sx0 + 2 * spitch, sbase + 230, 150, "noteb", "gold", t_in=t8_three + 0.4, track=0.05, z=74)
    e_box = (XR - 1700, R3 + 640, XR + 1700, R3 + 4880)
    e_low = (XR - 1650, R3 + 1450, XR + 1650, R3 + 4900)

    # ============================================================ F: the 2008 offer in gold leaf (line 10)
    xf = XR
    fpitch, fsize = 130.0, 114.0
    fx0 = xf - F.LEAF_COLS * fpitch / 2
    fy0 = R2 + 1250
    lab("THE 2008 OFFER  \u00b7  " + F.OFFER_LEAVES_TXT, xf, R2 + 920, 230, "fig", "cream", t_in=E(9) - 0.2, track=0.03,
        max_w=3150, z=74)
    lab(F.LEAF_KEY + "  \u00b7  FEB 2008", xf, R2 + 1130, 140, "noteb", "mute", t_in=E(9) - 0.2, track=0.06, max_w=3100, z=74)
    t_drain = L(10) - 0.05
    d_drain = max(0.7, t10_left - t_drain)
    t_fl = t_drain + d_drain + 0.2                                # the labels wait until their leaves have drained
    add(Leaves(fx0, fy0, F.LEAF_COLS, fpitch, fsize, int(F.OFFER_LEAVES), order="down", n0=F.OFFER_LEAVES,
               drain=(t_drain, d_drain, F.FINAL_LEAVES), slots=True, slot_a=0.3))
    lab("2017 PRICE: " + F.FINAL_LEAVES_TXT, fx0, fy0 + 3 * fpitch + 250, 210, "label", "gold", t_in=t_fl, align="left",
        track=0.04, z=74, max_w=2900)
    lab(F.APPROX + " " + F.TENTH_TXT, xf, fy0 + 9 * fpitch + 200, 620, "fig", "gold", t_in=t_fl + 0.05, track=0.0, z=74,
        sound="impact", halo=1.0)
    lab("OF THE OFFER", xf, fy0 + 11 * fpitch + 220, 230, "fig", "cream", t_in=t_fl + 0.15, track=0.04, z=74, max_w=3000)
    add(LotCard(xf - 1560, R2 + 4060, xf + 1560, R2 + 4990, t_in=t10_asian - 0.35, rot=0.6))
    lab("NOT IN THE 2017 PRICE:", xf, R2 + 4310, 190, "label", "inkred", t_in=t10_asian - 0.25, track=0.05, z=74, max_w=2900)
    lab("YAHOO'S STAKES IN ALIBABA AND YAHOO JAPAN", xf, R2 + 4575, 200, "label", "ink", t_in=t10_asian - 0.15, track=0.03,
        z=74, max_w=2850)
    lab("KEPT BY THE REST OF YAHOO, RENAMED ALTABA  \u00b7  JUN 2017", xf, R2 + 4815, 150, "noteb", "inkmute",
        t_in=t10_stakes, track=0.04, z=74, max_w=2850)
    f_box = (XR - 1700, R2 + 640, XR + 1700, R2 + 5020)

    # ============================================================ G: the lesson (line 11)
    xg = XR
    lab("The Lesson", xg, R1 + 1200, 440, "script", "gold", t_in=L(11) - 0.3, track=0.0, z=74, halo=0.8)
    add(Plaque(xg - 1560, R1 + 1500, xg + 1560, R1 + 3850, t_in=L(11) - 0.2))
    lab("VALUE =", xg, R1 + 1990, 240, "head", "ink", t_in=t11_bus - 0.1, track=0.06, z=74, max_w=2800)
    lab("CASH TO COME", xg - 200, R1 + 2540, 330, "fig", "ink", t_in=t11_future - 0.1, track=0.02, z=74, max_w=2300)
    add(Tick(xg + 1200, R1 + 2420, 280, t11_cash + 0.05, rgb=(120, 70, 10), width=55))
    lab("NOT OLD HEADLINES", xg, R1 + 3290, 250, "head", "ink", t_in=t11_past - 0.1, track=0.04, z=74, max_w=2700)
    add(Strike(xg - 1300, xg + 1300, R1 + 3200, t11_head + 0.1, rgb=INK_RED, width=26, dur=0.3, sound="pencil"))
    g_box = (XR - 1700, R1 + 640, XR + 1700, R1 + 4140)

    # ============================================================ H: the estimate tag (line 12)
    xh = XR
    add(LotCard(xh - 1350, R0 + 1000, xh + 1500, R0 + 2450, t_in=L(12) - 0.3, rot=2.0, tag=True))
    lab("ESTIMATE", xh + 150, R0 + 1400, 170, "label", "inkmute", t_in=L(12) - 0.2, track=0.12, z=74)
    lab("\u201cWORTH MORE\u201d", xh + 150, R0 + 2010, 360, "fig", "ink", t_in=t12_worth - 0.15, track=0.02, z=74, max_w=2450)
    lab("= A BET", xh, R0 + 3150, 560, "fig", "gold", t_in=t12_bet - 0.08, track=0.03, z=74, max_w=3100, sound="impact")
    lab("NOT A FACT", xh, R0 + 3700, 300, "fig", "pale", t_in=t12_fact - 0.2, track=0.04, z=74, max_w=3000)
    add(Strike(xh - 1080, xh + 1080, R0 + 3600, t12_fact + 0.12, rgb=RED, width=30, dur=0.25))
    lab("EDUCATION, NOT ADVICE", xh, R0 + 4000, 140, "noteb", "mute", t_in=t12_fact + 0.2, track=0.08, z=74)
    h_box = (XR - 1700, R0 + 640, XR + 1700, R0 + 4100)

    # ============================================================ camera
    boxWide = (XL - HW - 250, R0 + 150, XR + HW + 250, R1 + 5320)
    z0 = frame(0.0, *a_box0, rot=-0.1, strength=0.18, light=(XL, R0 + 2100))
    frame(t1_ms, *a_box0, rot=-0.06, k=1.03, strength=0.18, light=(XL, R0 + 2100))
    frame(t2_no + 0.15, *a_box2, rot=0.04, strength=0.2, light=(XL, R0 + 3300))
    frame(E(2) + 0.05, *a_box2, rot=0.02, k=1.025, strength=0.2, light=(XL, R0 + 3600))
    frame(L(3) + 0.35, *b_box, rot=0.08, strength=0.22, light=(XL, R1 + 2600))
    frame(E(3) + 0.05, *b_box, rot=0.05, k=1.03, strength=0.22, light=(XL, R1 + 2600))
    frame(L(4) + 0.3, *c_box4, rot=-0.06, strength=0.22, light=(XL, R2 + 1900))
    frame(E(4) + 0.0, *c_box4, rot=-0.03, k=1.03, strength=0.22, light=(XL, R2 + 1900))
    frame(L(5) + 0.25, *c_box5, rot=0.05, strength=0.22, light=(XL, R2 + 3600))
    frame(L(6) - 0.02, *c_box5, rot=0.03, k=1.015, strength=0.22, light=(XL, R2 + 3600))
    frame(L(6) + 0.45, *d_box, rot=-0.08, strength=0.22, light=(XL, R3 + 2800))
    frame(E(6) + 0.05, *d_box, rot=-0.05, k=1.025, strength=0.22, light=(XL, R3 + 2800))
    frame(L(7) + 0.35, *e_box, rot=0.07, strength=0.22, light=(XR, R3 + 2600))
    frame(t7_four + 0.1, *e_box, rot=0.06, k=1.012, strength=0.22, light=(XR, R3 + 2400))
    frame(E(7) + 0.05, *e_box, rot=0.05, k=1.02, strength=0.22, light=(XR, R3 + 2600))
    frame(t8_three + 0.15, *e_box, rot=0.03, k=1.015, strength=0.22, light=(XR, R3 + 2800))
    frame(E(8) + 0.05, *e_box, rot=0.0, k=1.02, strength=0.22, light=(XR, R3 + 3000))
    frame(L(9) + 0.45, *e_low, rot=-0.06, strength=0.22, light=(XR, R3 + 3500), anchor="bottom")
    frame(E(9) + 0.05, *e_low, rot=-0.04, k=1.01, strength=0.22, light=(XR, R3 + 3500), anchor="bottom")
    frame(L(10) + 0.25, *f_box, rot=0.06, strength=0.22, light=(XR, R2 + 2800))
    frame(L(11) - 0.08, *f_box, rot=0.04, k=1.02, strength=0.22, light=(XR, R2 + 2800))
    frame(L(11) + 0.42, *g_box, rot=-0.07, strength=0.22)
    frame(t11_cash + 0.1, *g_box, rot=-0.05, k=1.02, strength=0.22, light=(XR, R1 + 2500))
    frame(E(11) + 0.05, *g_box, rot=-0.03, k=1.03, strength=0.22, light=(XR, R1 + 2800))
    frame(L(12) + 0.3, *h_box, rot=0.07, strength=0.22)
    frame(E(12) + 0.1, *h_box, rot=0.05, k=1.025, strength=0.22)
    frame(t_wide, *boxWide, rot=-0.06, strength=0.3, radius=0.62 * FH / 0.3, light=(0, R1))
    frame(t_wide + 0.2, *boxWide, rot=-0.08, k=1.02, strength=0.3, radius=0.62 * FH / 0.3, light=(0, R1))
    t_A = hold0 - 0.06
    frame(t_A, *a_box0, rot=-0.1, strength=0.18, light=(XL, R0 + 2100))

    def wob(t):
        hx = 7 * math.sin(t * 0.83 + 1.3) + 4 * math.sin(t * 1.71 + 0.2) + 2.5 * math.sin(t * 3.3)
        hy = 6 * math.sin(t * 0.67 + 2.1) + 3.5 * math.sin(t * 1.93 + 1.1) + 2 * math.sin(t * 2.9 + 0.5)
        hr = 0.12 * math.sin(t * 0.51 + 0.4) + 0.05 * math.sin(t * 1.37)
        return hx, hy, hr
    k0 = [k for k in film.cam_keys if k[0] == 0.0][0]
    w0 = wob(0.0)
    n0 = int(math.ceil((dur - 0.6) * 30))
    hold = [n / 30 for n in range(n0, int(math.floor(dur * 30)) + 1)] + [dur]
    assert t_wide + 0.3 < t_A < hold[0] - 0.05, ("no room for the loop", t_wide, t_A, hold[0])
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

    add(Band(0.655, False))
    add(Band(0.061, True, soft=0.014))
    add(Disclaimer([F.SOURCES_TXT, F.DISCLAIMER_TXT]))

    film.cue("impact", t1_forty + 0.02, 0.12)
    film.cue("shimmer", t1_forty - 0.05, 0.1)
    film.cue("boom", t9_sold + 0.02, 0.08)
    film.cue("shimmer", t10_left + 0.05, 0.1)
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
    film._hits = dict(t0=0.0, l1=E(1) - 0.2, l2=t2_tenth + 0.4, l3=t3_prem + 0.3, l4=t4_under + 0.4, l5=t5_enough + 0.5,
                      l6=t6_fell + 0.5, l7=t7_bill + 0.3, l8=t8_off + 0.3, l9=t9_bill + 0.4, l10=t10_stakes + 0.3,
                      l11=t11_head + 0.5, l12=t12_fact + 0.4, l13=t13_against, wide=t_wide + 0.3, end=dur - 0.2)
    film._timing_report = T.report()
    film._boxes = dict(A0=a_box0, A2=a_box2, B=b_box, C4=c_box4, C5=c_box5, D=d_box, E=e_box, EL=e_low, F=f_box, G=g_box,
                       H=h_box, WIDE=boxWide)
    return film
