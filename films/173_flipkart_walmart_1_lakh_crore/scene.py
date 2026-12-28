"""173: WHY WALMART PAID ₹1.05 LAKH CRORE FOR FLIPKART.  Vertical Short (1080x1920) on this film's own world,
THE BINDERY: a bookbinder's bench at night, seen from above. The whole ground is one huge sheet of indigo marbled
endpaper (swirled bands, thin cream veins, threads of saffron, teal and oxblood) lit by a warm lamp pool per beat.
On it: book-cloth boards (teal, oxblood, plum, bottle green, navy) whose words and figures are hot-stamped in gold
foil by a brass die, cream laid-paper slips in black type, books and a binder's swatch card. Type: Fraunces (the
foil), Alegreya Sans SC (slips, labels, notes). Every figure comes from facts.py and lands whole on its spoken word:
the die comes down and lifts off the finished foil (never a rolling number); before its word a figure's place is
blank cloth.

  TRUE SCALE  stacks of cloth books, 1 book = $1 billion: 20.8 books = all of Flipkart in May 2018 (the top one a
              0.8 sliver), the bottom 16 turning gold = Walmart's ~77% (~$16 billion); a 35-book stack = Jul 2023.
              A 10 x 10 swatch card, 1 square = 1% of UPI transactions: 45 saffron = PhonePe (Nov 2026).
  Layout (x right, y down, world px):
      A  HOOK      teal board: WHY DID WALMART PAY / ₹1.05 / LAKH CRORE / FOR FLIPKART?; the 77% label   (x X1, top)
      B  BOOKS     a small navy book (BOOKS, ONLINE BOOKSTORE, 2007), two name slips              (x X1)       3-4
      C  PHONEPE   a thin plum pamphlet and its slip (2016)                                        (x X1)       5
      D  CATALOGUE a fat oxblood catalogue with category tabs: 80 MILLION+ PRODUCTS                (x X1, low)  6
      E  STACKS    the two book stacks, to scale                                                    (x X2, low)  7-8
      F  SWATCH    the swatch card: ABOUT 45% OF ALL UPI TRANSACTIONS                               (x X2)       9
      G  LESSON    a bottle-green board: WHAT BUYERS PAY FOR / CUSTOMERS / & HABITS, TODAY'S PRODUCTS (x X2, top) 10-11
Camera: A (frame 0) -> down column 1 through B, C, D -> whip right to E -> up column 2 to F, G -> a pull-back over
the whole bench and back into A; the last 0.5 s hold it frame by frame (handheld wobble cancelled), so the last
frame is the first.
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
from engine import SAMPLING, Film, Item, ease_in_out, ease_out_cubic, paint, ramp  # noqa: E402

# ------------------------------------------------------------------ the look
BG = (11, 13, 30)
DIM = (4, 5, 12)
CREAM = (238, 228, 204)            # slips
INK = (26, 23, 20)                 # black type on the slips
MUTE = (102, 92, 78)               # grey type on the slips
PALE = (226, 216, 192)             # light type on cloth (small notes)
TEAL = (16, 66, 72)
OXB = (96, 26, 32)
PLUM = (72, 32, 70)
BGREEN = (22, 60, 42)
NAVY = (26, 36, 76)
OCHRE = (140, 96, 38)
SAFF = (236, 150, 30)              # saffron: the film's one accent (swatches, band, ribbon)
SW_OFF = (50, 54, 70)              # an unlit swatch
CARD = (24, 24, 28)                # the swatch card
RED = (206, 46, 40)                # red pencil
BRASS = (196, 150, 70)
SHADOW = (2, 2, 6)
GOLDS = [(255, 240, 182), (238, 196, 102), (178, 126, 46), (232, 188, 98), (255, 230, 160)]
GPOS = [0.0, 0.34, 0.6, 0.84, 1.0]

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.085, 0.632
LEFT_F, RIGHT_F = 0.068, 0.865
X1, X2 = 0.0, 4900.0
HW = 1700.0                        # half width of a cluster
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


def rrect(x0, y0, x1, y1, r):
    return skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y1), r, r)


def shade(rgb, k):
    return tuple(max(0, min(255, int(v * k))) for v in rgb)


def soft_shadow(c, res, r, a, rgb=SHADOW, grow=0.10, dx=0.0, dy=0.0):
    p = skia.Paint(AntiAlias=True)
    p.setAlphaf(max(0.0, min(1.0, a)))
    p.setColorFilter(skia.ColorFilters.Blend(col(rgb), skia.BlendMode.kSrcIn))
    g = max(r.width(), r.height()) * grow
    c.drawImageRect(tex(res, "rshadow", 256), r.makeOffset(dx, dy).makeOutset(g * 0.6, g), SAMPLING, p)


def gold_paint(y_top, y_bot, a=1.0):
    p = lin(0, y_top, 0, y_bot, GOLDS, GPOS)
    p.setAlphaf(max(0.0, min(1.0, a)))
    return p


class It(Item):
    """Item with an AWAY window: away = (t_leave, t_back) fades it out from t_leave and back in from t_back."""
    away = None

    def fade(self, t):
        k = 1.0 if self.t_out is None else 1 - ramp(t, self.t_out, 0.3)
        if self.away:
            t0, t1 = self.away
            if t >= t0:
                k *= ramp(t, t1, 0.35) if (t1 is not None and t >= t1) else 1 - ramp(t, t0, 0.3)
        return k

    def visible(self, t):
        if self.away and self.away[0] + 0.32 <= t < (self.away[1] if self.away[1] is not None else 1e9):
            return False
        return t >= self.t_in - 0.01 and (self.t_out is None or t < self.t_out + 0.35)

    def appear(self, t, dur=0.25):
        return 1.0 if self.t_in <= -1.0 else ramp(t, self.t_in, dur)


# ------------------------------------------------------------------ the ground, the lamps
def ground(c, res, v):
    c.drawRect(v, paint(BG, 1.0))
    tile_rect(c, tex(res, "marble", 2048), v, BOARD.MARBLE_TILE, None, pad=2.5 / max(1e-6, res.screen_scale))


class Marble(Item):
    """The bench: one huge sheet of marbled endpaper (make_board.py)."""
    z = -100

    def __init__(self):
        super().__init__(-5.0, None, None, False)

    def draw(self, c, res, t):
        ground(c, res, res.view)


class Lamps(Item):
    """The night of the bindery: everything multiplied down to a cool dark, lifted to warm lamplight in a soft pool
    over each cluster (the spotlight then follows the camera)."""
    z = 88

    def __init__(self, pools):
        super().__init__(-5.0, None, None, False)
        self.pools = pools                                # (x, y, rx, ry)

    def draw(self, c, res, t):
        v = res.view
        lp_ = skia.Paint()
        lp_.setBlendMode(skia.BlendMode.kMultiply)
        c.saveLayer(v, lp_)
        base = (96, 100, 130)
        c.drawRect(v, paint(base, 1.0))
        for (x, y, rx, ry) in self.pools:
            if x + rx * 1.3 < v.left() or x - rx * 1.3 > v.right() or y + ry * 1.3 < v.top() or y - ry * 1.3 > v.bottom():
                continue
            c.save()
            c.translate(x, y)
            c.scale(rx / ry, 1.0)
            p = rad(0, 0, ry * 1.25, [(255, 246, 228), (252, 240, 218), base], [0.0, 0.55, 1.0])
            p.setBlendMode(skia.BlendMode.kLighten)
            c.drawRect(skia.Rect.MakeLTRB(-ry * 1.3, -ry * 1.3, ry * 1.3, ry * 1.3), p)
            c.restore()
        c.restore()


# ------------------------------------------------------------------ surfaces: cloth, paper, books
def cloth_fill(c, res, rr, rgb, a, tex_k=1.0):
    """A book-cloth surface: the colour, the linen weave multiplied in, soft darker edges, a faint top sheen."""
    r = rr.rect()
    c.drawRRect(rr, paint(rgb, a))
    c.save()
    c.clipRRect(rr, True)
    p = skia.Paint()
    p.setBlendMode(skia.BlendMode.kMultiply)
    p.setAlphaf(a * tex_k)
    tile_rect(c, tex(res, "cloth", 512), r, BOARD.CLOTH_TILE, p, ox=r.left(), oy=r.top(),
              pad=1.5 / max(1e-6, res.screen_scale))
    e = min(r.width(), r.height())
    ep = paint((0, 0, 0), 0.35 * a, stroke=e * 0.05, blur=e * 0.03)
    c.drawRRect(rr, ep)
    c.drawRect(r, lin(0, r.top(), 0, r.top() + e * 0.25, [(255, 255, 255, int(16 * a)), (255, 255, 255, 0)]))
    c.restore()


def paper_fill(c, res, rr, a):
    r = rr.rect()
    c.drawRRect(rr, paint(CREAM, a))
    c.save()
    c.clipRRect(rr, True)
    p = skia.Paint()
    p.setAlphaf(a)
    tile_rect(c, tex(res, "paper", 1024), r, BOARD.PAPER_TILE, p, ox=r.left(), oy=r.top(),
              pad=1.5 / max(1e-6, res.screen_scale))
    e = min(r.width(), r.height())
    c.drawRRect(rr, paint((60, 44, 20), 0.20 * a, stroke=e * 0.04, blur=e * 0.03))
    c.restore()


class Panel(It):
    """A flat thing on the bench: kind 'cloth' (a book-cloth board), 'paper' (a slip), 'card' (the swatch card).
    Drops onto the bench at t_in (a short fall: scale and shadow settle)."""
    z = 20

    def __init__(self, x0, y0, x1, y1, kind="cloth", rgb=TEAL, t_in=-5.0, rot=0.0, r=14.0, t_out=None, z=None,
                 sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.y0, self.x1, self.y1 = x0, y0, x1, y1
        self.kind, self.rgb, self.rot, self.r = kind, rgb, rot, r

    def bounds(self, res):
        g = 0.2 * max(self.x1 - self.x0, self.y1 - self.y0)
        return skia.Rect.MakeLTRB(self.x0 - g, self.y0 - g, self.x1 + g, self.y1 + g)

    def cues(self):
        return [("pop", self.t_in, 0.12, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.22)
        if a <= 0.01:
            return
        u = 1.0 if self.t_in <= -1.0 else ease_out_cubic(ramp(t, self.t_in, 0.28))
        cx, cy = (self.x0 + self.x1) / 2, (self.y0 + self.y1) / 2
        c.save()
        c.translate(cx, cy)
        c.rotate(self.rot)
        s = 1.06 - 0.06 * u
        c.scale(s, s)
        c.translate(-cx, -cy)
        rr = rrect(self.x0, self.y0, self.x1, self.y1, self.r)
        lift = (1 - u) * 90
        soft_shadow(c, res, rr.rect(), 0.75 * a, grow=0.06, dx=18 + lift, dy=26 + lift)
        if self.kind == "paper":
            paper_fill(c, res, rr, a)
        elif self.kind == "card":
            c.drawRRect(rr, paint(CARD, a))
            inset = rrect(self.x0 + 40, self.y0 + 40, self.x1 - 40, self.y1 - 40, self.r * 0.6)
            c.drawRRect(inset, paint((150, 132, 96), 0.55 * a, stroke=6))
            c.drawRect(rr.rect(), lin(0, self.y0, 0, self.y1, [(255, 255, 255, int(10 * a)), (0, 0, 0, int(30 * a))]))
        else:
            cloth_fill(c, res, rr, self.rgb, a)
        c.restore()


class Book(It):
    """A book lying on the bench, seen from above: the cover in cloth, the spine (with raised bands) on the left,
    the page block showing along the right and bottom edges (thick for a catalogue, thin for a pamphlet)."""
    z = 18

    def __init__(self, x0, y0, x1, y1, rgb, t_in=-5.0, rot=0.0, spine=230.0, pages=70.0, worn=0.0, t_out=None,
                 rules=2):
        super().__init__(t_in, t_out, None, True)
        self.x0, self.y0, self.x1, self.y1 = x0, y0, x1, y1
        self.rgb, self.rot, self.spine, self.pages, self.worn, self.rules = rgb, rot, spine, pages, worn, rules

    def bounds(self, res):
        g = 0.2 * max(self.x1 - self.x0, self.y1 - self.y0)
        return skia.Rect.MakeLTRB(self.x0 - g, self.y0 - g, self.x1 + g, self.y1 + g)

    def cues(self):
        return [("drop", self.t_in, 0.10, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.22)
        if a <= 0.01:
            return
        u = 1.0 if self.t_in <= -1.0 else ease_out_cubic(ramp(t, self.t_in, 0.3))
        cx, cy = (self.x0 + self.x1) / 2, (self.y0 + self.y1) / 2
        c.save()
        c.translate(cx, cy)
        c.rotate(self.rot)
        s = 1.07 - 0.07 * u
        c.scale(s, s)
        c.translate(-cx, -cy)
        pg = self.pages
        body = skia.Rect.MakeLTRB(self.x0, self.y0, self.x1 + pg, self.y1 + pg)
        lift = (1 - u) * 110
        soft_shadow(c, res, body, 0.85 * a, grow=0.07, dx=24 + lift, dy=34 + lift)
        # the page block (right and bottom edges), fine lines of the leaves
        pb = rrect(self.x0 + pg * 0.6, self.y0 + pg * 0.6, self.x1 + pg, self.y1 + pg, 10)
        c.drawRRect(pb, paint((214, 202, 176), a))
        if pg > 20:
            lp = paint((150, 136, 108), 0.55 * a, stroke=2.2)
            n = int(pg / 9)
            for k in range(1, n):
                d = pg * k / n
                c.drawLine(self.x1 + d * 0.98, self.y0 + pg, self.x1 + d * 0.98, self.y1 + d, lp)
                c.drawLine(self.x0 + pg, self.y1 + d * 0.98, self.x1 + d, self.y1 + d * 0.98, lp)
        # the boards: cover in cloth, a little overhang ('squares') over the pages
        rr = rrect(self.x0, self.y0, self.x1, self.y1, 16)
        cloth_fill(c, res, rr, self.rgb, a)
        # the spine: a darker band with raised bands and a hinge groove
        if self.spine > 0:
            sx1 = self.x0 + self.spine
            sp = rrect(self.x0, self.y0, sx1, self.y1, 16)
            c.save()
            c.clipRRect(sp, True)
            c.drawRect(sp.rect(), paint(shade(self.rgb, 0.62), 0.9 * a))
            h = self.y1 - self.y0
            for k in range(1, 6):
                yb = self.y0 + h * k / 6
                c.drawRect(skia.Rect.MakeLTRB(self.x0, yb - 16, sx1, yb + 16), lin(0, yb - 16, 0, yb + 16, [
                    (*shade(self.rgb, 0.9), int(200 * a)), (*shade(self.rgb, 0.45), int(200 * a))]))
            c.restore()
            c.drawLine(sx1 + 18, self.y0 + 10, sx1 + 18, self.y1 - 10, paint((0, 0, 0), 0.45 * a, stroke=14, blur=6))
            c.drawLine(sx1 + 32, self.y0 + 10, sx1 + 32, self.y1 - 10, paint((255, 255, 255), 0.06 * a, stroke=6))
        # the cover's tooled frame: gold-foil rules inset from the edges, small corner dots
        cx0 = self.x0 + self.spine + 90
        for k in range(self.rules):
            ins = 90 + k * 46
            r_ = skia.Rect.MakeLTRB(cx0 + k * 46, self.y0 + ins, self.x1 - ins, self.y1 - ins)
            c.drawRect(r_.makeOffset(-4, -4), paint((0, 0, 0), 0.45 * a, stroke=12 - 4 * k, blur=2))
            gp = gold_paint(self.y0, self.y1, 0.85 * a)
            gp.setStyle(skia.Paint.kStroke_Style)
            gp.setStrokeWidth(12 - 4 * k)
            c.drawRect(r_, gp)
        if self.rules:
            for (qx, qy) in ((cx0 + 24, self.y0 + 114), (self.x1 - 114, self.y0 + 114), (cx0 + 24, self.y1 - 114),
                             (self.x1 - 114, self.y1 - 114)):
                c.drawCircle(qx, qy, 16, gold_paint(qy - 16, qy + 16, 0.85 * a))
        # wear: rubbed corners and edges
        if self.worn > 0:
            for (wx, wy) in ((self.x1, self.y0), (self.x1, self.y1), (self.x0, self.y1)):
                c.drawCircle(wx, wy, 160, rad(wx, wy, 160, [(200, 190, 170, int(70 * self.worn * a)), (200, 190, 170, 0)]))
        c.restore()


# ------------------------------------------------------------------ type
KIND = {
    "foil": dict(halo=0.0),
    "ink": dict(fill=INK),
    "mute": dict(fill=MUTE),
    "pale": dict(fill=PALE),
    "red": dict(fill=RED),
    "blind": dict(fill=None),
}


def draw_row(c, res, row, x, y, a, t):
    """One line of type. kind 'foil': hot-stamped gold leaf (debossed edge, gradient leaf, a sheen that sweeps once
    when it lands); 'blind': stamped without foil (a darker impression); 'ink'/'mute': printed on a slip; 'pale': light
    type on cloth. t (lands): before it nothing (or ph=True: a dashed blank where the figure goes); never a rolling
    number. t_off fades a row out."""
    text, size, font = row["text"], row["size"], row.get("font", "labb")
    track = row.get("track", 0.0)
    align = row.get("align", "left")
    if row.get("max_w"):
        size = min(size, fit(text, row["max_w"], font, track))
    kind = row.get("kind", "foil")
    tl = row.get("t")
    w = mw(text, size, font, track)
    x0 = x - w / 2 if align == "center" else x - w if align == "right" else x
    if row.get("t_off") is not None and t >= row["t_off"] + 0.3:
        return
    if tl is not None and t < tl:
        if row.get("ph") and t >= row.get("ph_from", -99.0):
            gp = paint(row.get("ph_rgb", (0, 0, 0)), 0.45 * a, stroke=max(5.0, size * 0.035))
            gp.setPathEffect(skia.DashPathEffect.Make([size * 0.14, size * 0.10], 0.0))
            c.drawLine(x0, y + size * 0.05, x0 + w, y + size * 0.05, gp)
        return
    u = 1.0 if tl is None else ease_out_cubic(ramp(t, tl, 0.10))
    if row.get("t_off") is not None:
        u *= 1 - ramp(t, row["t_off"], 0.25)
    aa = a * u
    if aa <= 0.01:
        return
    c.save()
    if tl is not None and t < tl + 0.18:                       # pressed in: a hair large, settling
        k = 1.0 + 0.035 * (1 - ramp(t, tl, 0.18))
        cy_ = y - size * 0.36
        cx_ = x0 + w / 2
        c.translate(cx_, cy_)
        c.scale(k, k)
        c.translate(-cx_, -cy_)
    if kind in ("foil", "blind"):
        d = max(2.0, size * 0.022)
        dtext(c, res, text, x - d, y - d, size, font, paint((0, 0, 0), 0.55 * aa, blur=max(1.5, size * 0.012)),
              track, align)                                     # the impression's shadowed upper edge
        dtext(c, res, text, x + d * 0.7, y + d * 0.7, size, font, paint((255, 255, 255), 0.10 * aa), track, align)
        if kind == "foil":
            dtext(c, res, text, x, y, size, font, gold_paint(y - size * 0.80, y + size * 0.10, 0.98 * aa), track, align)
            if tl is not None and tl <= t < tl + 0.9:          # the sheen sweeps across once
                s = ramp(t, tl + 0.05, 0.75)
                sx = x0 - w * 0.3 + (w * 1.6) * s
                sp = lin(sx - size * 0.9, 0, sx + size * 0.9, 0, [(255, 250, 230, 0), (255, 250, 230, int(150 * aa)),
                                                                   (255, 250, 230, 0)])
                sp.setBlendMode(skia.BlendMode.kPlus)
                dtext(c, res, text, x, y, size, font, sp, track, align)
        else:
            dtext(c, res, text, x, y, size, font, paint(row.get("rgb", (200, 200, 190)), 0.88 * aa), track, align)
    else:
        rgb = row.get("rgb") or KIND[kind]["fill"]
        if kind == "pale":
            dtext(c, res, text, x, y + size * 0.03, size, font, paint((0, 0, 0), 0.6 * aa, blur=max(2.0, size * 0.06)),
                  track, align)
        dtext(c, res, text, x, y, size, font, paint(rgb, 0.96 * aa), track, align)
    c.restore()


class Type(It):
    """Rows of type. (x, y) = the anchor; rows: dict(text, dy, size, font, kind, t, ph, max_w, dx, align, t_off)."""
    z = 70

    def __init__(self, x, y, rows, t_in=-5.0, away=None, t_out=None, w=3400.0, z=None, rot=0.0):
        super().__init__(t_in, t_out, z, False)
        self.x, self.y, self.rows, self.away, self.w, self.rot = x, y, list(rows), away, w, rot

    def bounds(self, res):
        dys = [r["dy"] for r in self.rows] or [0.0]
        dxs = [r.get("dx", 0.0) for r in self.rows] or [0.0]
        return skia.Rect.MakeLTRB(self.x + min(dxs) - self.w - 600, self.y + min(dys) - 1400,
                                  self.x + max(dxs) + self.w + 600, self.y + max(dys) + 500)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.2)
        if a <= 0.01:
            return
        if self.rot:
            c.save()
            c.rotate(self.rot)
        for row in self.rows:
            draw_row(c, res, row, self.x + row.get("dx", 0.0), self.y + row["dy"], a, t)
        if self.rot:
            c.restore()


class Die(It):
    """The brass foil die, seen from above: it comes down onto (x, y), presses for a beat and lifts off the fresh foil
    (the type under it lands at t). A knurled brass cap on a square block."""
    z = 80

    def __init__(self, x, y, w, h, t, hover=False, t_back=None):
        super().__init__(-5.0 if hover else t - 0.22, None, None, True)
        self.x, self.y, self.w, self.h, self.t = x, y, w, h, t
        self.hover, self.t_back = hover, t_back

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w * 1.2, self.y - self.h * 1.2, self.w * 2.4, self.h * 2.4)

    def visible(self, t):
        if self.hover and (t <= self.t + 0.5 or (self.t_back is not None and t >= self.t_back)):
            return super().visible(t)
        return self.t - 0.22 <= t <= self.t + 0.5 and super().visible(t)

    def cues(self):
        return [("stamp", self.t - 0.01, 0.15, {})]

    def shakes(self):
        return [(self.t, 6.0, 0.18)]

    def draw(self, c, res, t):
        a = self.fade(t)
        if self.hover and self.t_back is not None and t >= self.t_back:   # poised again for the loop (fades in)
            a *= ramp(t, self.t_back, 0.3)
            t = self.t - 0.3
        if t < self.t:                                       # coming down (or poised above, when hovering)
            u = ease_in_out(ramp(t, self.t - 0.22, 0.22))
            if self.hover:
                s, al, off = 1.20 - 0.20 * u, 1.0, 150 * (1 - u) + 12
            else:
                s, al, off = 1.45 - 0.45 * u, u, 170 * (1 - u) + 12
        elif t < self.t + 0.07:                              # pressing
            s, al, off = 0.985, 1.0, 8
        else:                                                # lifting away
            u = ease_out_cubic(ramp(t, self.t + 0.07, 0.42))
            s, al, off = 1.0 + 0.5 * u, 1 - u, 12 + 220 * u
        al *= a
        if al <= 0.01:
            return
        w, h = self.w * s, self.h * s
        r = skia.Rect.MakeXYWH(self.x - w / 2, self.y - h / 2, w, h)
        soft_shadow(c, res, r, 0.7 * al, grow=0.12, dx=off * 0.8, dy=off)
        c.drawRRect(skia.RRect.MakeRectXY(r, w * 0.06, w * 0.06), lin(r.left(), r.top(), r.right(), r.bottom(), [
            (*shade(BRASS, 1.25), int(255 * al)), (*BRASS, int(255 * al)), (*shade(BRASS, 0.62), int(255 * al))]))
        c.drawRRect(skia.RRect.MakeRectXY(r.makeInset(w * 0.06, h * 0.06), w * 0.04, w * 0.04),
                    paint(shade(BRASS, 0.5), 0.5 * al, stroke=max(3.0, w * 0.012)))
        cr = min(w, h) * 0.26
        c.drawCircle(self.x, self.y, cr, rad(self.x - cr * 0.3, self.y - cr * 0.3, cr * 1.3, [
            (*shade(BRASS, 1.35), int(255 * al)), (*shade(BRASS, 0.7), int(255 * al))]))
        kp = paint(shade(BRASS, 0.45), 0.55 * al, stroke=max(2.0, cr * 0.03))
        for k in range(28):
            ang = 2 * math.pi * k / 28
            c.drawLine(self.x + math.cos(ang) * cr * 0.82, self.y + math.sin(ang) * cr * 0.82,
                       self.x + math.cos(ang) * cr * 0.98, self.y + math.sin(ang) * cr * 0.98, kp)


class Flash(It):
    """A brief warm flare over a figure (foil catching the lamp)."""
    z = 72

    def __init__(self, x, y, w, h, times, rgb=(255, 222, 150)):
        super().__init__(-5.0, None, None, False)
        self.x, self.y, self.w, self.h, self.times, self.rgb = x, y, w, h, times, rgb

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def draw(self, c, res, t):
        k = max([bump(t, t0, 0.05, 0.6) for t0 in self.times] + [0.0]) * self.fade(t)
        if k <= 0.01:
            return
        p = rad(self.x, self.y, self.w * 0.6, [(*self.rgb, int(60 * k)), (*self.rgb, 0)])
        p.setBlendMode(skia.BlendMode.kPlus)
        c.save()
        c.translate(self.x, self.y)
        c.scale(1.0, self.h / self.w)
        c.translate(-self.x, -self.y)
        c.drawCircle(self.x, self.y, self.w * 0.6, p)
        c.restore()


class Strike(It):
    """A red-pencil strike drawn across a line of type, a little uneven."""
    z = 74

    def __init__(self, x0, x1, y, t_in, dur=0.45, width=34.0, rgb=RED):
        super().__init__(t_in, None, None, True)
        self.x0, self.x1, self.y, self.dur, self.width, self.rgb = x0, x1, y, dur, width, rgb

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 100, self.y - 200, self.x1 + 100, self.y + 200)

    def cues(self):
        return [("pencil", self.t_in, 0.35, {"dur": self.dur})]

    def draw(self, c, res, t):
        a = self.fade(t)
        u = ramp(t, self.t_in, self.dur)
        if u <= 0 or a <= 0.01:
            return
        path = skia.Path()
        n = 24
        pts = []
        for k in range(n + 1):
            f_ = k / n
            pts.append((self.x0 + (self.x1 - self.x0) * f_, self.y + 18 * math.sin(f_ * 7.1 + 0.5) - 26 * f_))
        m = max(1, int(round(u * n)))
        path.moveTo(*pts[0])
        for p_ in pts[1:m + 1]:
            path.lineTo(*p_)
        c.drawPath(path, paint((0, 0, 0), 0.35 * a, stroke=self.width * 1.1, blur=6))
        c.drawPath(path, paint(self.rgb, 0.92 * a, stroke=self.width))


# ------------------------------------------------------------------ the true-scale things
class Stack(It):
    """A stack of cloth books seen from the side (spines to the camera), 1 book = $1 billion. n may be fractional
    (the top book is that thin). Books drop onto the stack one by one from t_build (stagger); gold = (count, t, stagger)
    turns the bottom `count` spines to gold foil from t."""
    z = 30

    def __init__(self, x, base, n, book_h, spine_w, t_build, stagger, gold=None, seed=1, palette=None):
        super().__init__(t_build - 0.05, None, None, True)
        self.x, self.base, self.n, self.bh, self.sw = x, base, float(n), book_h, spine_w
        self.t_build, self.stagger, self.gold = t_build, stagger, gold
        rng = np.random.default_rng(seed)
        pal = palette or [NAVY, OXB, TEAL, PLUM, BGREEN, OCHRE, (60, 44, 34), (34, 50, 60)]
        self.k = int(math.ceil(self.n - 1e-9))
        self.books = []
        y = base
        for i in range(self.k):
            th = book_h * (1.0 if i < int(self.n) else (self.n - int(self.n)))
            self.books.append(dict(y1=y, y0=y - th, rgb=pal[int(rng.integers(len(pal)))],
                                   w=spine_w * rng.uniform(0.93, 1.0), dx=rng.uniform(-28, 28),
                                   lab=rng.uniform(0.22, 0.5), band=rng.uniform(0.08, 0.14)))
            y -= th
        self.top = y

    def t_book(self, i):
        return self.t_build + i * self.stagger

    def t_done(self):
        return self.t_book(self.k - 1) + 0.18

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.sw, self.top - 600, self.x + self.sw, self.base + 200)

    def cues(self):
        return []                                               # make_score.py sounds every book (film._books)

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        for i, b in enumerate(self.books):
            tb = self.t_book(i)
            if t < tb:
                break
            u = ease_out_cubic(ramp(t, tb, 0.16))
            dy = -260 * (1 - u)
            al = a * min(1.0, ramp(t, tb, 0.06))
            x0, x1 = self.x + b["dx"] - b["w"] / 2, self.x + b["dx"] + b["w"] / 2
            y0, y1 = b["y0"] + dy, b["y1"] + dy
            th = y1 - y0
            g = 0.0
            if self.gold and i < self.gold[0]:
                g = ease_out_cubic(ramp(t, self.gold[1] + i * self.gold[2], 0.14))
            r = skia.Rect.MakeLTRB(x0, y0 + 2, x1, y1 - 2)
            rr = skia.RRect.MakeRectXY(r, min(22, th * 0.3), min(22, th * 0.3))
            c.drawRect(skia.Rect.MakeLTRB(x0 + 10, y1 - 4, x1 + 12, y1 + 10), paint((0, 0, 0), 0.5 * al, blur=8))
            if g < 1.0:
                cloth_fill(c, res, rr, b["rgb"], al * (1 - g) if g > 0 else al, tex_k=0.8)
            if g > 0:
                c.drawRRect(rr, gold_paint(y0, y1, al * g))
                c.drawRRect(rr, paint((120, 80, 20), 0.35 * al * g, stroke=3))
            # spine details: two rules near each end, a title block, rounded-spine shading
            ink = shade(b["rgb"], 0.45) if g < 0.5 else (140, 96, 30)
            rule = (226, 184, 96) if g < 0.5 else (120, 80, 22)
            if th > 40:
                for fx in (b["band"], 1 - b["band"]):
                    xx = x0 + (x1 - x0) * fx
                    c.drawLine(xx, y0 + th * 0.18, xx, y1 - th * 0.18, paint(rule, 0.8 * al, stroke=6))
                lx0 = x0 + (x1 - x0) * (0.5 - b["lab"] / 2)
                lx1 = x0 + (x1 - x0) * (0.5 + b["lab"] / 2)
                c.drawRect(skia.Rect.MakeLTRB(lx0, y0 + th * 0.32, lx1, y1 - th * 0.32), paint(ink, 0.7 * al))
            c.drawRect(r, lin(0, y0, 0, y1, [(255, 255, 255, int(24 * al)), (0, 0, 0, 0), (0, 0, 0, int(60 * al))],
                              [0.0, 0.45, 1.0]))


class Swatches(It):
    """A binder's swatch card's grid: cols x rows squares of book cloth; the first n_on (reading order) turn saffron
    from t_on, one after another (stagger)."""
    z = 30

    def __init__(self, x0, y0, cell, gap, cols, rows, n_on, t_on, stagger, t_in=-5.0):
        super().__init__(t_in, None, None, True)
        self.x0, self.y0, self.cell, self.gap, self.cols, self.rows = x0, y0, cell, gap, cols, rows
        self.n_on, self.t_on, self.stagger = n_on, t_on, stagger

    @property
    def w(self):
        return self.cols * self.cell + (self.cols - 1) * self.gap

    @property
    def h(self):
        return self.rows * self.cell + (self.rows - 1) * self.gap

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 100, self.y0 - 100, self.x0 + self.w + 100, self.y0 + self.h + 100)

    def cues(self):
        return []                                               # make_score.py clicks every swatch (film._swatches)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.25)
        if a <= 0.01:
            return
        p = self.cell + self.gap
        for k in range(self.cols * self.rows):
            i, j = k % self.cols, k // self.cols
            x, y = self.x0 + i * p, self.y0 + j * p
            u = 0.0
            if k < self.n_on:
                u = ease_out_cubic(ramp(t, self.t_on + k * self.stagger, 0.12))
            rgb = tuple(int(SW_OFF[m] + (SAFF[m] - SW_OFF[m]) * u) for m in range(3))
            rr = rrect(x, y, x + self.cell, y + self.cell, 10)
            c.drawRect(skia.Rect.MakeLTRB(x + 8, y + 10, x + self.cell + 8, y + self.cell + 12),
                       paint((0, 0, 0), 0.45 * a, blur=6))
            cloth_fill(c, res, rr, rgb, a, tex_k=0.9)
            if 0 < u < 1:
                c.drawRRect(rr, paint((255, 230, 170), 0.5 * (1 - u) * a))


# ------------------------------------------------------------------ props
class Folder(It):
    """A bone folder lying on the bench."""
    z = 10

    def __init__(self, x, y, length, rot):
        super().__init__(-5.0, None, None, False)
        self.x, self.y, self.L, self.rot = x, y, length, rot

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.L, self.y - self.L, self.L * 2, self.L * 2)

    def draw(self, c, res, t):
        a = self.fade(t)
        c.save()
        c.translate(self.x, self.y)
        c.rotate(self.rot)
        w = self.L * 0.14
        r = skia.Rect.MakeXYWH(-self.L / 2, -w / 2, self.L, w)
        soft_shadow(c, res, r, 0.7 * a, grow=0.2, dx=26, dy=34)
        path = skia.Path()
        path.addRRect(skia.RRect.MakeRectXY(r, w / 2, w / 2))
        c.drawPath(path, lin(0, -w / 2, 0, w / 2, [(238, 230, 210, int(255 * a)), (206, 196, 170, int(255 * a)),
                                                    (160, 148, 120, int(255 * a))], [0.0, 0.55, 1.0]))
        c.drawLine(-self.L * 0.42, -w * 0.18, self.L * 0.42, -w * 0.18, paint((255, 255, 255), 0.25 * a, stroke=w * 0.1,
                                                                             blur=w * 0.05))
        c.restore()


class Spool(It):
    """A spool of waxed linen thread with a needle."""
    z = 10

    def __init__(self, x, y, r):
        super().__init__(-5.0, None, None, False)
        self.x, self.y, self.r = x, y, r

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.r * 3, self.y - self.r * 2, self.r * 6, self.r * 4)

    def draw(self, c, res, t):
        a = self.fade(t)
        x, y, r = self.x, self.y, self.r
        soft_shadow(c, res, skia.Rect.MakeXYWH(x - r, y - r, 2 * r, 2 * r), 0.7 * a, grow=0.25, dx=24, dy=30)
        c.drawCircle(x, y, r, rad(x - r * 0.3, y - r * 0.3, r * 1.4, [(236, 224, 196, int(255 * a)),
                                                                       (170, 156, 124, int(255 * a))]))
        tp = paint((150, 136, 104), 0.5 * a, stroke=3)
        for k in range(1, 9):
            c.drawCircle(x, y, r * (0.35 + 0.08 * k), tp)
        c.drawCircle(x, y, r * 0.3, paint((90, 62, 38), a))
        c.drawCircle(x, y, r * 0.1, paint((30, 22, 16), a))
        th = skia.Path()
        th.moveTo(x + r * 0.95, y + r * 0.2)
        th.cubicTo(x + r * 1.8, y + r * 0.9, x + r * 2.2, y - r * 0.4, x + r * 2.9, y + r * 0.3)
        c.drawPath(th, paint((226, 214, 186), 0.85 * a, stroke=7))
        c.drawLine(x + r * 2.9, y + r * 0.3, x + r * 3.6, y + r * 0.75, paint((200, 204, 212), 0.9 * a, stroke=9))


class Leaf(It):
    """A few torn flakes of gold leaf."""
    z = 12

    def __init__(self, pts, seed=3):
        super().__init__(-5.0, None, None, False)
        rng = np.random.default_rng(seed)
        self.flakes = []
        for (x, y, s) in pts:
            n = int(rng.integers(5, 8))
            ang = np.sort(rng.uniform(0, 2 * np.pi, n))
            rr_ = s * rng.uniform(0.55, 1.0, n)
            self.flakes.append([(x + math.cos(t_) * r_, y + math.sin(t_) * r_ * 0.8) for t_, r_ in zip(ang, rr_)])
        xs = [p[0] for f in self.flakes for p in f]
        ys = [p[1] for f in self.flakes for p in f]
        self.b = skia.Rect.MakeLTRB(min(xs) - 100, min(ys) - 100, max(xs) + 100, max(ys) + 100)

    def bounds(self, res):
        return self.b

    def draw(self, c, res, t):
        a = self.fade(t)
        for f in self.flakes:
            path = skia.Path()
            path.moveTo(*f[0])
            for p_ in f[1:]:
                path.lineTo(*p_)
            path.close()
            ys = [p_[1] for p_ in f]
            c.drawPath(path, gold_paint(min(ys), max(ys), 0.85 * a))


# ------------------------------------------------------------------ the frame's own bands
class Band(Item):
    """Bottom: from y down, the bench in deep shade (opaque: nothing behind the captions). Top: a soft shade (the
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
            ground(c, res, res.view)
            c.restore()
            c.drawRect(r, lin(0, y0, 0, Hh, [(5, 6, 14, 226), (5, 6, 14, 240), (3, 3, 8, 250)], [0.0, 0.3, 1.0]))
        else:
            c.drawRect(r, lin(0, 0, 0, y0, [(4, 4, 10, 190), (5, 5, 12, 100)]))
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
        fs = min([Hh * self.fs] + [fit(s, 0.76 * W, "note", 0.03) for s in self.lines])
        for i, s in enumerate(self.lines):
            x, y = 0.465 * W, Hh * (self.fy + i * self.gap)
            dtext(c, res, s, x, y, fs, "note", paint((0, 0, 0), 0.6, blur=fs * 0.25), 0.03, "center")
            dtext(c, res, s, x, y, fs, "note", paint((232, 224, 204), 0.95), 0.03, "center")
        c.restore()


# ------------------------------------------------------------------ the film
def build_film(doc):
    global DUR
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    DUR = dur
    BOARD.make()
    look = dict(board="charcoal.png", bg=BG, grade=(1.03, 1.0, 0.97), grain=0.020, glow=0.18, vignette=0.46,
                curve=0.14, dim=DIM)
    film = Film(dur, fps=30, look=look)
    kit.use_look("charcoal")
    film.fade_in, film.fade_out = 0.0, 0.0                       # the last frame IS the first frame
    film.room_tone = []
    add = film.add
    film._frames = []

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.42, zmax=1.6, radius=None, anchor="center"):
        zw, zh = (RIGHT_F - LEFT_F) * FW / (x1 - x0), (BOT_F - TOP_F) * FH / (y1 - y0)
        z = min(zmax, zw, zh) * k
        if anchor == "top":                                  # the box's top on the top margin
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
    t1_one = W(1, "One")
    t2_wal, t2_20, t2_77, t2_flip = W(2, "Walmart"), W(2, "twenty"), W(2, "seventy"), W(2, "Flipkart")
    t3_books = W(3, "books")
    t4_amazon, t4_sachin, t4_binny, t4_bansal, t4_2007 = W(4, "Amazon"), W(4, "Sachin"), W(4, "Binny"), \
        W(4, "Bansal"), W(4, "two", 1)
    t5_2016, t5_pay, t5_phone = W(5, "twenty"), W(5, "payments"), W(5, "Phone")
    t6_2018, t6_80, t6_million = W(6, "twenty"), W(6, "eighty"), W(6, "million")
    t7_wal, t7_all, t7_20 = W(7, "Walmart"), W(7, "all"), W(7, "twenty")
    t8_2023, t8_stake, t8_35 = W(8, "twenty"), W(8, "stake"), W(8, "thirty")
    t9_start, t9_phone, t9_about, t9_45, t9_upi = W(9, "start"), W(9, "Phone"), W(9, "about"), W(9, "forty"), \
        W(9, "UPI")
    t10_lesson, t10_cust, t10_habits = W(10, "lesson"), W(10, "customers"), W(10, "habits")
    t11_not, t11_sells, t11_today = W(11, "not"), W(11, "sells"), W(11, "today")
    t12_price = W(12, "price")

    board = Marble()
    film.items[film.items.index(film.board)] = board
    film.board = board
    clusters = {}
    owners = {}                                                 # cluster -> its items (for the away windows)

    def own(key, *items):
        owners.setdefault(key, []).extend(items)
        return items[0] if len(items) == 1 else items

    # ============================================================ A HOOK (frame 0; lines 1-2; the loop)
    AX0, AX1 = X1 - HW, X1 + HW
    PAD = 170.0
    q_size = min(300.0, fit(F.Q_TOP, 2 * HW - 2 * PAD, "foil"))
    num_size = min(1080.0, fit(F.HOOK_NUM, 2 * HW - 2 * PAD - 100, "foilb"))
    unit_size = min(440.0, fit(F.HOOK_UNIT, 2 * HW - 2 * PAD, "foilb"))
    qb_size = min(330.0, fit(F.Q_BOT, 2 * HW - 2 * PAD, "foil"))
    A_TOP = -4600.0
    QY = A_TOP + PAD + q_size * 0.74
    NY = QY + 150.0 + num_size * 0.73
    UY = NY + 150.0 + unit_size * 0.73
    BY_ = UY + 160.0 + qb_size * 0.73
    A_BRD_BOT = BY_ + PAD + 30.0
    own("A", add(Panel(AX0, A_TOP, AX1, A_BRD_BOT, "cloth", TEAL)))
    own("A", add(Type(X1, 0.0, [
        dict(text=F.Q_TOP, dy=QY, size=q_size, font="foil", align="center", track=0.02),
        dict(text=F.HOOK_NUM, dy=NY, size=num_size, font="foilb", align="center"),
        dict(text=F.HOOK_UNIT, dy=UY, size=unit_size, font="foilb", align="center", track=0.02),
        dict(text=F.Q_BOT, dy=BY_, size=qb_size, font="foil", align="center", track=0.02),
    ], w=3400.0)))
    own("A", add(Flash(X1, NY - num_size * 0.36, 2600.0, num_size * 0.9, (t1_one - 0.03,))))
    SLIP_A0 = A_BRD_BOT + 70.0
    sub_size = min(150.0, fit(F.HOOK_SUB, 2 * HW - 240, "labb", 0.02))
    SLIP_A1 = SLIP_A0 + sub_size * 1.9
    own("A", add(Panel(AX0 + 40, SLIP_A0, AX1 - 40, SLIP_A1, "paper", rot=-0.3, r=6)))
    own("A", add(Type(X1, 0.0, [dict(text=F.HOOK_SUB, dy=SLIP_A0 + sub_size * 1.25, size=sub_size, font="labb",
                                     kind="ink", align="center", track=0.02)], z=71, rot=0.0)))
    # the 77% label (oxblood cloth) and its slip; blank until the die stamps it on 'seventy-seven'
    LAB_Y0 = SLIP_A1 + 150.0
    LAB_Y1 = LAB_Y0 + 1100.0
    LAB_X1 = X1 + 120.0
    own("A", add(Panel(AX0, LAB_Y0, LAB_X1, LAB_Y1, "cloth", OXB)))
    st_size = min(800.0, fit(F.HOOK_STAMP, LAB_X1 - AX0 - 260, "foilb"))
    st_cx = (AX0 + LAB_X1) / 2
    st_y = (LAB_Y0 + LAB_Y1) / 2 + st_size * 0.36
    t_lab_off = None                                            # set with the camera (the 77% lifts before the loop)
    row77 = dict(text=F.HOOK_STAMP, dy=st_y, size=st_size, font="foilb", align="center", t=t2_77)
    own("A", add(Type(st_cx, 0.0, [row77], w=2000.0)))
    die77 = own("A", add(Die(st_cx, (LAB_Y0 + LAB_Y1) / 2, 1050.0, 700.0, t2_77, hover=True)))
    SL_X0 = LAB_X1 + 90.0
    sl_rows_w = AX1 - SL_X0 - 120
    s77a = min(230.0, fit("OF THE", sl_rows_w, "labb"))
    s77b = min(230.0, fit("COMPANY", sl_rows_w, "labb"))
    s77n = min(120.0, fit("WALMART RELEASE", sl_rows_w, "labb", 0.02), fit("MAY 9, 2018", sl_rows_w, "labb", 0.02))
    SL_Y0 = LAB_Y0 + 60.0
    SL_Y1 = LAB_Y1 - 60.0
    slip77 = own("A", add(Panel(SL_X0, SL_Y0, AX1, SL_Y1, "paper", t_in=t2_77 + 0.05, rot=0.6, r=6)))
    sx_ = SL_X0 + 70.0
    row77b = [dict(text="OF THE", dy=SL_Y0 + 120 + s77a * 0.74, size=s77a, font="labb", kind="ink", t=t2_77 + 0.12),
              dict(text="COMPANY", dy=SL_Y0 + 120 + s77a * 0.74 + s77b * 1.05, size=s77b, font="labb", kind="ink",
                   t=t2_77 + 0.12),
              dict(text="WALMART RELEASE", dy=SL_Y1 - 90 - s77n * 1.25, size=s77n, font="labb", kind="mute",
                   track=0.02, t=t2_77 + 0.12),
              dict(text=F.WMT_PUB.upper(), dy=SL_Y1 - 90, size=s77n, font="labb", kind="mute", track=0.02,
                   t=t2_77 + 0.12)]
    own("A", add(Type(sx_, 0.0, row77b, w=1600.0, z=71)))
    A_BOT = LAB_Y1
    bA = (AX0, A_TOP, AX1, A_BOT)
    clusters["A"] = bA

    # ============================================================ B BOOKS (lines 3-4)
    B_TOP = A_BOT + 1700.0
    BKX0, BKX1 = X1 - HW, X1 + 260.0
    BK_Y1 = B_TOP + 2650.0
    tB = L(3) - 0.15
    own("B", add(Book(BKX0, B_TOP, BKX1, BK_Y1, NAVY, t_in=tB, rot=-0.8, spine=240.0, pages=60.0, worn=0.8)))
    NSX0 = BKX1 - 200.0                                         # the name slips start here (over the book's edge)
    bcx = (BKX0 + 240 + NSX0 - 40) / 2                          # the cover's free area, left of the slips
    bfree = NSX0 - 40 - (BKX0 + 240)
    bk_size = min(460.0, fit(F.B_BOOK, bfree - 240, "foilb"))
    BKY = B_TOP + 260 + bk_size * 0.74
    yr_size = min(600.0, fit(F.B_YEAR, bfree - 260, "foilb"))
    YRY = BK_Y1 - 560.0
    ff_size = min(170.0, fit(F.B_YEAR_TXT, bfree - 200, "foil", 0.03))
    own("B", add(Type(bcx, 0.0, [
        dict(text=F.B_BOOK, dy=BKY, size=bk_size, font="foilb", align="center", t=tB + 0.15),
        dict(text=F.B_YEAR, dy=YRY, size=yr_size, font="foilb", align="center", t=t4_2007),
        dict(text=F.B_YEAR_TXT, dy=YRY + 90 + ff_size, size=ff_size, font="foil", align="center", track=0.03,
             t=t4_2007 + 0.15),
    ], w=1800.0, rot=0.0)))
    own("B", add(Die(bcx, YRY - yr_size * 0.36, 1050.0, 700.0, t4_2007)))
    # the spine label: ONLINE BOOKSTORE on a cream label pasted on the cover
    lb_size = min(170.0, fit(F.B_BOOK_SUB, bfree - 260, "labb", 0.03))
    LBY0 = BKY + 150.0
    LBY1 = LBY0 + lb_size * 1.9
    own("B", add(Panel(bcx - bfree / 2 + 60, LBY0, bcx + bfree / 2 - 60, LBY1, "paper", t_in=tB + 0.15, rot=-0.8, r=6,
                       z=21, sfx=False)))
    own("B", add(Type(bcx, 0.0, [dict(text=F.B_BOOK_SUB, dy=LBY0 + lb_size * 1.28, size=lb_size, font="labb",
                                      kind="ink", align="center", track=0.03, t=tB + 0.25)], w=1800.0, z=71)))
    # the two name slips tucked into the book, sticking out to the right
    NSX1 = X1 + HW
    nx = BKX1 + 150.0                                           # the names start right of the book's page edge
    nm_size = min(220.0, min(fit(n, NSX1 - nx - 90, "labb", 0.02) for n in F.B_NAMES))
    ex_size = 140.0
    NS1Y0 = B_TOP + 560.0
    NS_H = nm_size * 1.25 + ex_size * 1.25 + 230
    NS2Y0 = NS1Y0 + NS_H + 120.0
    own("B", add(Panel(NSX0, NS1Y0, NSX1, NS1Y0 + NS_H, "paper", t_in=L(4) - 0.05, rot=1.2, r=6, z=22)))
    own("B", add(Panel(NSX0, NS2Y0, NSX1, NS2Y0 + NS_H, "paper", t_in=L(4) + 0.08, rot=-0.9, r=6, z=22)))
    own("B", add(Type(nx, 0.0, [
        dict(text=F.B_NAMES[0], dy=NS1Y0 + 110 + nm_size * 0.74, size=nm_size, font="labb", kind="ink", track=0.02,
             t=t4_sachin),
        dict(text=F.B_NAME_SUB, dy=NS1Y0 + 110 + nm_size * 0.74 + ex_size * 1.45, size=ex_size, font="labb",
             kind="mute", track=0.04, t=t4_amazon),
        dict(text=F.B_NAMES[1], dy=NS2Y0 + 110 + nm_size * 0.74, size=nm_size, font="labb", kind="ink", track=0.02,
             t=t4_binny),
        dict(text=F.B_NAME_SUB, dy=NS2Y0 + 110 + nm_size * 0.74 + ex_size * 1.45, size=ex_size, font="labb",
             kind="mute", track=0.04, t=t4_amazon),
    ], w=1800.0, z=73)))
    NR_Y0 = NS2Y0 + NS_H + 110.0
    nr_size = 150.0
    src_b = min(115.0, fit(F.B_SRC, NSX1 - nx - 90, "labb", 0.03))
    NR_Y1 = NR_Y0 + 90 + nr_size * 0.74 + src_b * 1.6 + 100
    own("B", add(Panel(NSX0 + 60, NR_Y0, NSX1, NR_Y1, "paper", t_in=t4_bansal + 0.15, rot=0.8, r=6, z=22)))
    own("B", add(Type(nx, 0.0, [
        dict(text=F.B_NOTE, dy=NR_Y0 + 90 + nr_size * 0.74, size=nr_size, font="labb", kind="red", track=0.05,
             t=t4_bansal + 0.25),
        dict(text=F.B_SRC, dy=NR_Y0 + 90 + nr_size * 0.74 + src_b * 1.6, size=src_b, font="labb", kind="mute",
             track=0.03, t=t4_bansal + 0.25),
    ], w=1800.0, z=73)))
    B_BOT = max(BK_Y1 + 90.0, NR_Y1 + 40.0)
    bB = (X1 - HW, B_TOP - 40.0, X1 + HW, B_BOT)
    clusters["B"] = bB

    # ============================================================ C PHONEPE (line 5)
    C_TOP = B_BOT + 1500.0
    tC = L(5) - 0.2
    PX0, PX1 = X1 - HW + 120, X1 + HW - 120
    P_Y1 = C_TOP + 1250.0
    own("C", add(Book(PX0, C_TOP, PX1, P_Y1, PLUM, t_in=tC, rot=0.7, spine=150.0, pages=22.0)))
    pp_size = min(520.0, fit(F.C_NAME, PX1 - PX0 - 520, "foilb", 0.02))
    ppy = (C_TOP + P_Y1) / 2 + pp_size * 0.36
    pcx = (PX0 + 150 + PX1) / 2
    own("C", add(Type(pcx, 0.0, [dict(text=F.C_NAME, dy=ppy, size=pp_size, font="foilb", align="center", track=0.02,
                                      t=t5_phone)], w=2000.0)))
    own("C", add(Die(pcx, (C_TOP + P_Y1) / 2, 1250.0, 800.0, t5_phone)))
    CS_Y0 = P_Y1 + 150.0
    cy_size = min(230.0, fit(F.C_YEAR, 2 * HW - 500, "labb", 0.02))
    cs_size = min(230.0, fit(F.C_SUB, 2 * HW - 500, "labb", 0.02))
    csrc = min(120.0, fit(F.C_SRC, 2 * HW - 500, "labb", 0.03))
    CS_Y1 = CS_Y0 + 140 + cy_size * 0.74 + cs_size * 1.25 + csrc * 1.9 + 140
    own("C", add(Panel(X1 - HW + 60, CS_Y0, X1 + HW - 60, CS_Y1, "paper", t_in=tC + 0.1, rot=-0.5, r=6)))
    cyy = CS_Y0 + 140 + cy_size * 0.74
    own("C", add(Type(X1 - HW + 220, 0.0, [
        dict(text=F.C_YEAR, dy=cyy, size=cy_size, font="labb", kind="ink", track=0.02, t=t5_2016),
        dict(text=F.C_SUB, dy=cyy + cs_size * 1.25, size=cs_size, font="labb", kind="ink", track=0.02, t=t5_pay),
        dict(text=F.C_SRC, dy=cyy + cs_size * 1.25 + csrc * 1.9, size=csrc, font="labb", kind="mute", track=0.03,
             t=t5_pay),
    ], w=3000.0, z=71)))
    C_BOT = CS_Y1
    bC = (X1 - HW, C_TOP - 60.0, X1 + HW, C_BOT + 40.0)
    clusters["C"] = bC

    # ============================================================ D CATALOGUE (line 6)
    D_TOP = C_BOT + 1500.0
    tD = L(6) - 0.2
    DX0, DX1 = X1 - HW, X1 + 600.0
    D_Y1 = D_TOP + 3000.0
    own("D", add(Book(DX0, D_TOP, DX1, D_Y1, OXB, t_in=tD, rot=-0.5, spine=260.0, pages=130.0)))
    # the tabs on the right edge (behind the cover, sticking out)
    tab_rgbs = [TEAL, OCHRE, PLUM, BGREEN, NAVY]
    TAB_X1 = X1 + HW
    tab_h = (D_Y1 - D_TOP - 300) / len(F.D_CATS)
    tab_size = min(170.0, min(fit(s, TAB_X1 - DX1 - 260, "labb", 0.02) for s in F.D_CATS))
    tab_rows = []
    for k, (s, rgb) in enumerate(zip(F.D_CATS, tab_rgbs)):
        ty0 = D_TOP + 150 + k * tab_h + 30
        tt = tD + 0.25 + 0.10 * k
        own("D", add(Panel(DX1 - 60, ty0, TAB_X1, ty0 + tab_h - 60, "cloth", rgb, t_in=tt, r=30, z=17, sfx=False)))
        tab_rows.append(dict(text=s, dy=ty0 + (tab_h - 60) / 2 + tab_size * 0.36, size=tab_size, font="labb",
                             kind="pale", track=0.02, t=tt + 0.05, align="center"))
    own("D", add(Type((DX1 + TAB_X1) / 2 + 30, 0.0, tab_rows, w=1200.0, z=71)))
    dcx = (DX0 + 260 + DX1) / 2
    dfree = DX1 - DX0 - 260 - 520                                 # inside the cover's tooled frame, with air
    dh_size = min(240.0, fit(F.D_HEAD, dfree, "foil", 0.03))
    dn_size = min(820.0, fit(F.D_NUM_A, dfree, "foilb"))
    dm_size = min(360.0, fit(F.D_NUM_B, dfree, "foilb", 0.02))
    dp_size = min(250.0, fit(F.D_NUM_TXT, dfree, "foil", 0.04))
    DHY = D_TOP + 440.0
    DNY = DHY + 220 + dn_size * 0.73
    DMY = DNY + 130 + dm_size * 0.73
    DPY = DMY + 120 + dp_size * 0.73
    d_off = (D_TOP + D_Y1) / 2 - ((DHY - dh_size * 0.74) + DPY) / 2         # centre the block on the cover
    DHY, DNY, DMY, DPY = DHY + d_off, DNY + d_off, DMY + d_off, DPY + d_off
    own("D", add(Type(dcx, 0.0, [
        dict(text=F.D_HEAD, dy=DHY, size=dh_size, font="foil", align="center", track=0.03, t=t6_2018),
        dict(text=F.D_NUM_A, dy=DNY, size=dn_size, font="foilb", align="center", t=t6_80),
        dict(text=F.D_NUM_B, dy=DMY, size=dm_size, font="foilb", align="center", track=0.02, t=t6_million),
        dict(text=F.D_NUM_TXT, dy=DPY, size=dp_size, font="foil", align="center", track=0.04, t=t6_million + 0.12),
    ], w=2000.0)))
    assert DPY + 200 < D_Y1 - 150, ("the catalogue's type runs into its frame", DPY, D_Y1)
    own("D", add(Die(dcx, DNY - dn_size * 0.36, 1200.0, 900.0, t6_80)))
    DS_Y0 = D_Y1 + 230.0
    ds_size = min(140.0, fit(F.D_SUB, 2 * HW - 300, "labb", 0.03))
    DS_Y1 = DS_Y0 + ds_size * 1.9
    own("D", add(Panel(X1 - HW + 40, DS_Y0, X1 + HW - 40, DS_Y1, "paper", t_in=tD + 0.15, rot=0.4, r=6)))
    own("D", add(Type(X1, 0.0, [dict(text=F.D_SUB, dy=DS_Y0 + ds_size * 1.28, size=ds_size, font="labb", kind="ink",
                                     align="center", track=0.03, t=t6_80 + 0.25)], w=3400.0, z=71)))
    D_BOT = DS_Y1
    bD = (X1 - HW, D_TOP - 60.0, X1 + HW, D_BOT + 40.0)
    clusters["D"] = bD

    # ============================================================ E STACKS, to scale (lines 7-8)
    BH, SW = 100.0, 1220.0
    E_BOT = D_BOT + 40.0
    yr_e = 240.0
    src_e = 120.0
    E_BASE = E_BOT - (yr_e * 1.25 + src_e * 1.9 * 2 + 140)
    XL, XR = X2 - 840.0, X2 + 840.0
    st18 = Stack(XL, E_BASE, float(F.STACK_2018), BH, SW, t_build=L(7) - 0.25, stagger=0.028,
                 gold=(int(F.STACK_WMT), t7_wal + 0.05, 0.025), seed=18)
    own("E", add(st18))
    st23 = Stack(XR, E_BASE, float(F.STACK_2023), BH, SW, t_build=t8_2023 - 0.05, stagger=0.030, seed=23)
    assert st23.t_done() < t8_35 + 0.1, ("the 2023 stack is still building after 'thirty-five'", st23.t_done(), t8_35)
    own("E", add(st23))
    # the base: a long board under both stacks
    own("E", add(Panel(X2 - HW, E_BASE, X2 + HW, E_BASE + 70, "cloth", (40, 30, 24), t_in=L(7) - 0.3, r=8, z=29,
                       sfx=False)))
    # the belly band around Walmart's 16 gold books
    BAND_Y1 = E_BASE - 6.5 * BH
    BAND_Y0 = E_BASE - 12.0 * BH
    t_band = t7_wal + 0.05 + 16 * 0.025 + 0.1
    own("E", add(Panel(XL - SW / 2 - 70, BAND_Y0, XL + SW / 2 + 70, BAND_Y1, "paper", t_in=t_band, r=4, z=40,
                       sfx=False)))
    bw_size = min(170.0, fit(F.E_WMT, SW - 120, "labb", 0.02))
    bn_size = min(260.0, fit(F.E_WMT_NUM, SW - 160, "foilb"))
    own("E", add(Type(XL, 0.0, [
        dict(text=F.E_WMT, dy=BAND_Y0 + 60 + bw_size * 0.74, size=bw_size, font="labb", kind="ink", align="center",
             track=0.02, t=t_band + 0.05),
        dict(text=F.E_WMT_NUM, dy=BAND_Y1 - 70, size=bn_size, font="foilb", kind="ink", align="center",
             t=t_band + 0.05),
    ], w=1400.0, z=71)))
    # figures over the stacks (land on their words), years and sources under them
    num_e = 430.0
    sub_e = 150.0
    top18, top23 = st18.top, st23.top
    own("E", add(Type(XL, 0.0, [
        dict(text=F.E_18_NUM, dy=top18 - 170, size=min(num_e, fit(F.E_18_NUM, SW, "foilb")), font="foilb",
             align="center", t=t7_20),
        dict(text=F.E_18_TXT, dy=top18 - 170 - num_e * 0.74 - 90, size=min(sub_e, fit(F.E_18_TXT, SW, "labb", 0.03)),
             font="labb", kind="pale", align="center", track=0.03, t=t7_all),
        dict(text=F.E_18_YEAR, dy=E_BASE + 100 + yr_e * 0.74 + 70, size=yr_e, font="labb", kind="pale",
             align="center", track=0.03, t=L(7) - 0.2),
        dict(text=F.E_18_SRC, dy=E_BASE + 100 + yr_e * 0.74 + 70 + src_e * 1.7, size=min(src_e, fit(F.E_18_SRC, SW,
             "labb", 0.03)), font="labb", kind="pale", align="center", track=0.03, t=t7_20),
    ], w=1500.0, z=71)))
    own("E", add(Type(XR, 0.0, [
        dict(text=F.E_23_NUM, dy=top23 - 170, size=min(num_e, fit(F.E_23_NUM, SW, "foilb")), font="foilb",
             align="center", t=t8_35),
        dict(text=F.E_23_TXT, dy=top23 - 170 - num_e * 0.74 - 90, size=min(sub_e, fit(F.E_23_TXT, SW, "labb", 0.03)),
             font="labb", kind="pale", align="center", track=0.03, t=t8_stake),
        dict(text=F.E_23_YEAR, dy=E_BASE + 100 + yr_e * 0.74 + 70, size=yr_e, font="labb", kind="pale",
             align="center", track=0.03, t=t8_2023),
        dict(text=F.E_23_SRC, dy=E_BASE + 100 + yr_e * 0.74 + 70 + src_e * 1.7, size=min(src_e, fit(F.E_23_SRC, SW,
             "labb", 0.03)), font="labb", kind="pale", align="center", track=0.03, t=t8_35),
    ], w=1500.0, z=71)))
    e23s = min(src_e, fit(F.E_23_SRC2, 2 * HW - 200, "labb", 0.03))
    own("E", add(Type(X2, 0.0, [
        dict(text=F.E_23_SRC2, dy=E_BASE + 100 + yr_e * 0.74 + 70 + src_e * 1.7 + e23s * 1.8, size=e23s,
             font="labb", kind="pale", align="center", track=0.03, t=t8_35 + 0.2),
    ], w=3400.0, z=71)))
    # the key, in the empty space over the short stack
    key_size = min(210.0, fit(F.E_KEY, SW + 200, "labb", 0.03))
    KEY_Y = top18 - 170 - num_e * 0.74 - 90 - sub_e - 230 - key_size
    own("E", add(Type(XL, 0.0, [dict(text=F.E_KEY, dy=KEY_Y + key_size * 0.74, size=key_size, font="labb",
                                     kind="pale", align="center", track=0.03, t=L(7) - 0.2)], w=1500.0, z=71)))
    E_TOP = top23 - 170 - num_e * 0.74 - 90 - sub_e - 80
    bE = (X2 - HW, E_TOP, X2 + HW, E_BOT)
    clusters["E"] = bE

    # ============================================================ F SWATCH CARD (line 9)
    F_BOT = E_TOP - 1500.0
    cell, gap = 250.0, 32.0
    grid_w = 10 * cell + 9 * gap
    fa_size = 220.0
    fn_size = 640.0
    ft_size = min(200.0, fit(F.F_TXT, 2 * HW - 400, "foil", 0.02))
    fk_size = min(120.0, fit(F.F_KEY, grid_w, "labb", 0.03))
    fs_size = min(120.0, fit(F.F_SRC, grid_w, "labb", 0.03))
    card_h = 150 + fa_size * 0.74 + 90 + fn_size * 0.74 + 110 + ft_size * 0.74 + 140 + grid_w + 110 + fk_size * 1.9 + \
        fs_size * 1.9 + 60
    CARD_Y1 = F_BOT
    CARD_Y0 = CARD_Y1 - card_h
    tF = L(9) - 0.25
    own("F", add(Panel(X2 - HW + 60, CARD_Y0, X2 + HW - 60, CARD_Y1, "card", t_in=tF, r=18)))
    # the plum tab above the card, with PHONEPE
    tab_w = 1900.0
    TABY0 = CARD_Y0 - 420.0
    own("F", add(Panel(X2 - tab_w / 2, TABY0, X2 + tab_w / 2, CARD_Y0 + 60, "cloth", PLUM, t_in=tF + 0.05, r=24, z=19,
                       sfx=False)))
    fp_size = min(300.0, fit(F.F_NAME, tab_w - 300, "foilb", 0.02))
    yA = CARD_Y0 + 150 + fa_size * 0.74
    yN = yA + 90 + fn_size * 0.74
    yT = yN + 110 + ft_size * 0.74
    GY0 = yT + 140
    own("F", add(Type(X2, 0.0, [
        dict(text=F.F_NAME, dy=TABY0 + 210 + fp_size * 0.36, size=fp_size, font="foilb", align="center", track=0.02,
             t=t9_start),
        dict(text=F.F_PRE, dy=yA, size=fa_size, font="foil", align="center", track=0.05, t=t9_about),
        dict(text=F.F_NUM, dy=yN, size=fn_size, font="foilb", align="center", t=t9_45),
        dict(text=F.F_TXT, dy=yT, size=ft_size, font="foil", align="center", track=0.02, t=t9_upi),
        dict(text=F.F_KEY, dy=GY0 + grid_w + 110 + fk_size, size=fk_size, font="labb", kind="pale", align="center",
             track=0.03, t=tF + 0.2),
        dict(text=F.F_SRC, dy=GY0 + grid_w + 110 + fk_size + fs_size * 1.9, size=fs_size, font="labb", kind="pale",
             align="center", track=0.03, t=t9_upi),
    ], w=3400.0, z=71)))
    own("F", add(Die(X2, yN - fn_size * 0.36, 1300.0, 760.0, t9_45)))
    sw = Swatches(X2 - grid_w / 2, GY0, cell, gap, 10, 10, F.SWATCH_ON, t9_45 - 0.02, 0.012, t_in=tF + 0.1)
    own("F", add(sw))
    F_TOP = TABY0
    bF = (X2 - HW, F_TOP - 40.0, X2 + HW, F_BOT + 40.0)
    clusters["F"] = bF

    # ============================================================ G LESSON (lines 10-11)
    G_BOT = F_TOP - 1500.0
    gh_size = min(230.0, fit(F.G_HEAD, 2 * HW - 400, "foil", 0.03))
    gb_size = min(560.0, min(fit(s, 2 * HW - 400, "foilb", 0.01) for s in F.G_BIG))
    gs_size = min(300.0, fit(F.G_STRIKE, 2 * HW - 500, "foilb", 0.03))
    gn_size = 140.0
    g_h = 190 + gh_size * 0.74 + 150 + gb_size * 0.74 + 120 + gb_size * 0.74 + 200 + gs_size * 0.74 + 200
    GB_Y1 = G_BOT - gn_size * 1.9 - 150
    GB_Y0 = GB_Y1 - g_h
    tG = L(10) - 0.25
    own("G", add(Panel(X2 - HW, GB_Y0, X2 + HW, GB_Y1, "cloth", BGREEN, t_in=tG, r=16)))
    yH = GB_Y0 + 190 + gh_size * 0.74
    yB1 = yH + 150 + gb_size * 0.74
    yB2 = yB1 + 120 + gb_size * 0.74
    yS = yB2 + 200 + gs_size * 0.74
    own("G", add(Type(X2, 0.0, [
        dict(text=F.G_HEAD, dy=yH, size=gh_size, font="foil", align="center", track=0.03, t=t10_lesson),
        dict(text=F.G_BIG[0], dy=yB1, size=gb_size, font="foilb", align="center", track=0.01, t=t10_cust),
        dict(text=F.G_BIG[1], dy=yB2, size=gb_size, font="foilb", align="center", track=0.01, t=t10_habits),
        dict(text=F.G_STRIKE, dy=yS, size=gs_size, font="foilb", kind="blind", rgb=(196, 214, 196), align="center",
             track=0.03, t=t11_not),
    ], w=3400.0)))
    own("G", add(Die(X2, yB1 - gb_size * 0.36, 1700.0, 720.0, t10_cust)))
    gsw = mw(F.G_STRIKE, gs_size, "foilb", 0.03)
    own("G", add(Strike(X2 - gsw / 2 - 60, X2 + gsw / 2 + 60, yS - gs_size * 0.33, t11_sells - 0.05, dur=0.42)))
    GN_Y0 = GB_Y1 + 110
    own("G", add(Panel(X2 - 1150, GN_Y0, X2 + 1150, GN_Y0 + gn_size * 1.9, "paper", t_in=t11_today, rot=-0.6, r=6)))
    own("G", add(Type(X2, 0.0, [dict(text=F.G_NOTE, dy=GN_Y0 + gn_size * 1.3, size=gn_size, font="labb", kind="ink",
                                     align="center", track=0.03, t=t11_today + 0.05)], w=2400.0, z=71)))
    G_TOP = GB_Y0
    bG = (X2 - HW, G_TOP - 40.0, X2 + HW, G_BOT + 40.0)
    clusters["G"] = bG

    # ============================================================ props and lamps
    add(Folder(X1 + 2500.0, A_TOP - 700.0, 2100.0, 64.0))
    add(Spool(X2 + 200.0, G_TOP - 2500.0, 240.0))              # above the lesson: seen only in the pull-back
    add(Leaf([(X2 - 700.0, G_TOP - 2300.0, 90.0), (X2 - 450.0, G_TOP - 2050.0, 60.0), (X1 + 1200.0, A_TOP - 1500.0, 70.0),
              (X1 - 2400.0, B_TOP + 1200, 70.0)]))
    pools = [((b[0] + b[2]) / 2, (b[1] + b[3]) / 2, 2600.0, (b[3] - b[1]) / 2 + 1500.0) for b in clusters.values()]
    add(Lamps(pools))

    # ============================================================ camera
    def mid(b):
        return ((b[0] + b[2]) / 2, (b[1] + b[3]) / 2)

    bA0 = (bA[0], bA[1] - 40.0, bA[2], bA[3] + 40.0)
    lightA = (X1, (bA[1] + bA[3]) / 2)
    frame(0.0, *bA0, rot=-0.10, light=lightA, anchor="top")
    frame(E(1) + 0.05, *sh(bA0, 0.0, 25.0), rot=-0.06, k=1.012, light=lightA, anchor="top")
    bA2 = (bA[0], NY - num_size * 0.9, bA[2], bA[3] + 60.0)
    frame(t2_77 - 0.25, *bA2, rot=0.05, light=(X1, (LAB_Y0 + LAB_Y1) / 2 - 600))
    frame(E(2) + 0.05, *sh(bA2, 0.0, 25.0), rot=0.03, k=1.012, light=(X1, (LAB_Y0 + LAB_Y1) / 2 - 600))
    # line 3: down to the book
    bB3 = (BKX0 - 120, B_TOP - 80, BKX1 + 380, BK_Y1 + 140)      # push in on the book alone
    frame(L(3) + 0.4, *bB3, rot=-0.06, light=mid(bB3))
    frame(E(3) + 0.05, *sh(bB3, 0.0, 25.0), rot=-0.03, k=1.012, light=mid(bB3))
    frame(t4_sachin - 0.1, *bB, rot=0.04, light=mid(bB))
    frame(E(4) + 0.05, *sh(bB, 0.0, 30.0), rot=0.02, k=1.018, light=mid(bB))
    # line 5: the pamphlet
    frame(L(5) + 0.4, *bC, rot=-0.04, light=mid(bC))
    frame(E(5) + 0.05, *sh(bC, 0.0, 25.0), rot=-0.02, k=1.015, light=mid(bC))
    # line 6: the catalogue
    frame(L(6) + 0.4, *bD, rot=0.05, light=mid(bD))
    frame(E(6) + 0.05, *sh(bD, 0.0, 25.0), rot=0.03, k=1.012, light=mid(bD))
    # lines 7-8: whip right to the stacks
    bE7 = (X2 - HW - 60.0, KEY_Y - 120.0, X2 + 260.0, E_BOT)
    frame(L(7) + 0.45, *bE7, rot=-0.05, light=(XL, (E_BASE + top18) / 2))
    frame(E(7) + 0.05, *sh(bE7, 0.0, 20.0), rot=-0.03, k=1.012, light=(XL, (E_BASE + top18) / 2))
    frame(t8_2023 + 0.25, *bE, rot=-0.01, light=(X2, (E_BASE + top23) / 2))
    frame(t8_35 + 0.1, *sh(bE, 0.0, 30.0), rot=0.0, k=1.02, light=(XR, (E_BASE + top23) / 2))
    frame(E(8) + 0.05, *sh(bE, 0.0, 40.0), rot=0.02, k=1.025, light=(XR, (E_BASE + top23) / 2))
    # line 9: up to the swatch card
    frame(L(9) + 0.4, *bF, rot=0.04, light=mid(bF))
    frame(E(9) + 0.05, *sh(bF, 0.0, 25.0), rot=0.02, k=1.015, light=mid(bF))
    # lines 10-11: up to the lesson
    frame(L(10) + 0.4, *bG, rot=-0.04, light=mid(bG))
    frame(E(11) + 0.05, *sh(bG, 0.0, 35.0), rot=-0.01, k=1.02, light=mid(bG))
    # the pull-back over the whole bench, then back into A as '... like' ends
    wide = (X1 - HW - 300.0, min(bA[1], bG[1]) - 300.0, X2 + HW + 300.0, max(bD[3], bE[3]) + 300.0)
    t_wide = L(12) + 0.55
    frame(t_wide, *wide, rot=0.0, light=mid(wide), strength=0.10, radius=40000.0)
    t_A = max(E(12) + 0.12, t_wide + 0.9)
    row77["t_off"] = t_wide - 0.3                               # the 77% lifts off while A is far away
    slip77.t_out = t_wide - 0.3
    die77.t_back = t_wide - 0.3                                 # and the die is poised over the label again
    for r_ in row77b:
        r_["t_off"] = t_wide - 0.3
    frame(t_A, *bA0, rot=-0.10, light=lightA, anchor="top")

    # away windows: a cluster fades while the camera is elsewhere, and is back for the pull-back
    leave = dict(A=L(3) + 0.1, B=L(5) + 0.1, C=L(6) + 0.1, D=L(7) + 0.15, E=L(9) + 0.1, F=L(10) + 0.1,
                 G=t_wide - 0.6)
    for key, items in owners.items():
        for it in items:
            if key == "G":
                continue                                        # the last cluster stays for the pull-back
            it.away = (leave[key], t_wide - 0.5)

    def wob(t):
        hx = 7 * math.sin(t * 0.83 + 1.3) + 4 * math.sin(t * 1.71 + 0.2) + 2.5 * math.sin(t * 3.3)
        hy = 6 * math.sin(t * 0.67 + 2.1) + 3.5 * math.sin(t * 1.93 + 1.1) + 2 * math.sin(t * 2.9 + 0.5)
        hr = 0.12 * math.sin(t * 0.51 + 0.4) + 0.05 * math.sin(t * 1.37)
        return hx, hy, hr
    k0 = [k for k in film.cam_keys if k[0] == 0.0][0]
    w0 = wob(0.0)
    n0 = int(math.ceil((dur - 0.5) * 30))
    hold = [m / 30 for m in range(n0, int(math.floor(dur * 30)) + 1)] + [dur]
    assert E(12) - 0.4 < t_A < hold[0] - 0.1, ("no room for the loop", E(12), t_A, hold[0])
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

    add(Band(0.652, False))
    add(Band(0.058, True, soft=0.016))
    add(Disclaimer([F.SOURCES_TXT, F.DISCLAIMER_TXT]))

    # ============================================================ sound
    film.cue("impact", t1_one - 0.02, 0.08)
    film.cue("impact", t7_20 - 0.02, 0.05)
    film.cue("impact", t9_45 - 0.02, 0.06)
    auto = [x for x in film.all_cues() if x["type"] == "whoosh" and x["gain"] >= 0.3]
    film.auto_whoosh = False
    starts = [L(i) for i in sorted(doc.seg)]
    ends = [E(i) for i in sorted(doc.seg)]
    for x in auto:
        t_w, g_w = max(0.0, x["t"] - 0.08), round(min(0.36, 0.5 * x["gain"]), 2)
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
    cues = film.all_cues()
    film.auto_cues = False
    film.sfx = []
    for x in cues:
        g = x["gain"]
        if x["type"] not in ("whoosh", "boom", "riser", "stamp") and \
                any(-0.15 <= x["t"] - s0 <= 0.3 for s0 in starts if s0 > 0.5):
            g = min(g, 0.05)
        film.sfx.append(dict(x, gain=round(g, 3)))
    # what make_score.py needs
    film._books = sorted([st18.t_book(i) for i in range(st18.k)] + [st23.t_book(i) for i in range(st23.k)])
    film._gold = [t7_wal + 0.05 + i * 0.025 for i in range(int(F.STACK_WMT))]
    film._swatches = [t9_45 - 0.02 + k * 0.012 for k in range(F.SWATCH_ON)]
    film._hits_sound = dict(hook=t1_one, s77=t2_77, y2007=t4_2007, phone=t5_phone, p80=t6_80, v208=t7_20, v35=t8_35,
                            p45=t9_45, cust=t10_cust, strike=t11_sells, wide=t_wide, t_A=t_A,
                            sections=(L(4), L(7), L(9), L(10)))
    film._clusters = clusters
    film._hits = dict(t0=0.0, l1=E(1) - 0.1, l2=E(2) - 0.05, l3=E(3) - 0.05, l4=E(4) - 0.05, l5=E(5) - 0.05,
                      l6=E(6) - 0.05, l7=E(7) - 0.05, l8=E(8) - 0.05, l9=E(9) - 0.05, l10=E(10) - 0.05,
                      l11=E(11) - 0.05, wide=t_wide, loop=t_A, end=dur - 0.03)
    film._timing_report = T.report()
    return film
