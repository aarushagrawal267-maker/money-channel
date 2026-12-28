"""175: GOOGLE BOUGHT YOUTUBE FOR $1.65B. NOW IT MAKES $60B A YEAR.  Vertical Short (1080x1920) on this film's own
world, THE BOX OFFICE AFTER THE LAST SHOW: a cinema box-office counter at night, seen from above. Black terrazzo
flecked with marble and brass under warm booth lamps; two backlit white letterboards with black (and red) changeable
letters for the hook and the lesson; rolls of admission tickets; cream programme cards with a red double rule; red
rubber stamps; white and red china-marker marks; a brass call bell, a stub spike, spare rolls. Type: League Gothic
(the letterboards), Arvo (tickets, cards), Sofia Sans Condensed (notes, sources), Caveat Brush (china marker). Every
figure comes from facts.py and lands whole on its spoken word (before it, a placeholder; never a rolling number).

  TRUE SCALE  1 ticket = $1 billion. The 2006 price = 1.65 yellow tickets (one whole, one torn at 65%); 2025 revenue
              (ads + subscriptions, more than $60 billion) = 60 red tickets pulled from 6 rolls in strips of 10, right
              under the yellow ones. The first 1.65 red tickets = about 10 of 2025's 365 days; the 60 split into lots
              of 1.65: 36 whole lots and a little left over.
  Layout (x right, y down, world px):
      A   HOOK     letterboard 1: GOOGLE PAID / $1.65B / FOR YOUTUBE . OCT 2006 / 2025: $??B   (x X1, top)    1, 13
      S   SCALE    the yellow 1.65 tickets; the six red strips; cards for lines 8-9; the ADMIT ONE ticket   2, 8-10
      B   AGE      card: FOUNDED FEB 2005 / SOLD TO GOOGLE OCT 2006; UNDER 2 YEARS OLD            (x X1)         3
      C   VIEWS    card: 100 MILLION+ / VIDEO VIEWS EVERY DAY                                      (x X1)         4
      D   DOUBTS   two slips: NO PROFITS (Fortune) / COPYRIGHT WORRIES (CBC)                       (x X1, low)    5
      E   STOCK    card: $1.65B IN GOOGLE STOCK + STOCK-FOR-STOCK stamp; GOOGLE'S LARGEST DEAL     (x X2, low)    6
      F   CRITICS  small letterboard OVERPAID?; two quote cards (Cuban, CBC)                       (x X2)         7
      J   LESSON   letterboard 2: GOOGLE BOUGHT / A HABIT, / NOT A BUSINESS; card PROFIT NONE / HABIT  (x X2, top) 11-12
Camera: A (frame 0) -> down to S -> down column 1 through B, C, D -> whip right to E -> up to F -> whip back to S ->
up-right to J -> a glide left along the counter into A; the last 0.5 s hold it frame by frame (handheld wobble
cancelled), so the last frame is the first.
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
BG = (38, 36, 35)                  # the terrazzo, under everything
CREAM = (244, 235, 214)            # programme card stock
INK = (34, 28, 26)                 # dark ink on cards
MUTE = (124, 108, 90)              # grey-brown notes on cards
RED = (188, 26, 32)                # red letters, stamps, red type on cream
TRED = (204, 50, 48)               # red ticket stock (2025)
TRED_INK = (120, 18, 22)
TYEL = (244, 194, 52)              # yellow ticket stock (the 2006 price)
TYEL_INK = (138, 88, 10)
TCREAM = (240, 228, 200)           # the ADMIT ONE ticket
LIGHT = (246, 240, 228)            # light type on the terrazzo
LMUTE = (186, 174, 156)
GOLD = (244, 196, 76)              # gold type on the terrazzo
MARK = (246, 242, 234)             # white china marker
PEN = (196, 34, 34)                # red china marker
BLACKL = (20, 20, 22)              # the changeable letters
SHADOW = (6, 4, 3)
DIM = (8, 6, 6)                    # the spotlight's falloff

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.085, 0.632
LEFT_F, RIGHT_F = 0.068, 0.865
X1, X2 = 0.0, 4900.0
HW = 1700.0                        # half width of a cluster
TW, TH = 300.0, 150.0              # one ticket (= $1 billion), seen from above
TPITCH = 250.0                     # strip pitch in the block of six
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


def cap(font):
    return skia.Font(tf(font), 1000).getMetrics().fCapHeight / 1000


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


def fit(text, width, font, track=0.0, cap_=None):
    s = width / max(1e-6, mw(text, 1000, font, track)) * 1000
    return min(s, cap_) if cap_ else s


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


def rrect(x0, y0, x1, y1, r):
    return skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y1), r, r)


def shade(rgb, k):
    return tuple(max(0, min(255, int(v * k))) for v in rgb)


def jit(seed, k):
    """A steady pseudo-random number in -1..1 for (seed, k)."""
    v = math.sin(seed * 12.9898 + k * 78.233) * 43758.5453
    return 2 * (v - math.floor(v)) - 1


def soft_shadow(c, res, r, a, rgb=SHADOW, grow=0.10, dx=0.0, dy=0.0):
    p = skia.Paint(AntiAlias=True)
    p.setAlphaf(max(0.0, min(1.0, a)))
    p.setColorFilter(skia.ColorFilters.Blend(col(rgb), skia.BlendMode.kSrcIn))
    g = max(r.width(), r.height()) * grow
    c.drawImageRect(tex(res, "rshadow", 256), r.makeOffset(dx, dy).makeOutset(g * 0.6, g), SAMPLING, p)


def round_shadow(c, res, x, y, r, a, dx=0.0, dy=0.0):
    p = skia.Paint(AntiAlias=True)
    p.setAlphaf(max(0.0, min(1.0, a)))
    c.drawImageRect(tex(res, "shadow", 128), skia.Rect.MakeLTRB(x - r + dx, y - r + dy, x + r + dx, y + r + dy),
                    SAMPLING, p)


def paper_over(c, res, r, a, ox=0.0, oy=0.0):
    p = skia.Paint()
    p.setBlendMode(skia.BlendMode.kMultiply)
    p.setAlphaf(a)
    tile_rect(c, tex(res, "paper", 1024), r, BOARD.PAPER_TILE, p, ox=ox, oy=oy, pad=1.5 / max(1e-6, res.screen_scale))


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


# ------------------------------------------------------------------ the counter, the lamps
def ground(c, res, v):
    c.drawRect(v, paint(BG, 1.0))
    tile_rect(c, tex(res, "terrazzo", 1024), v, BOARD.TERRAZZO_TILE, None, pad=2.5 / max(1e-6, res.screen_scale))


class Counter(Item):
    """The box-office counter: one wide slab of polished black terrazzo (make_board.py)."""
    z = -100

    def __init__(self):
        super().__init__(-5.0, None, None, False)

    def draw(self, c, res, t):
        ground(c, res, res.view)


LAMP_BASE = (120, 112, 104)


class Lamps(Item):
    """Warm booth lamps hanging over the counter: everything multiplied down, lifted back to full lamp light in a
    soft pool over each cluster (the spotlight then follows the camera)."""
    z = 88

    def __init__(self, pools):
        super().__init__(-5.0, None, None, False)
        self.pools = pools

    def draw(self, c, res, t):
        v = res.view
        lp_ = skia.Paint()
        lp_.setBlendMode(skia.BlendMode.kMultiply)
        c.saveLayer(v, lp_)
        c.drawRect(v, paint(LAMP_BASE, 1.0))
        for (x, y, rx, ry) in self.pools:
            if x + rx * 1.3 < v.left() or x - rx * 1.3 > v.right() or y + ry * 1.3 < v.top() or y - ry * 1.3 > v.bottom():
                continue
            c.save()
            c.translate(x, y)
            c.scale(rx / ry, 1.0)
            p = rad(-ry * 0.10, -ry * 0.14, ry * 1.3, [(255, 246, 228), (250, 238, 218), LAMP_BASE], [0.0, 0.55, 1.0])
            p.setBlendMode(skia.BlendMode.kLighten)
            c.drawRect(skia.Rect.MakeLTRB(-ry * 1.4, -ry * 1.4, ry * 1.4, ry * 1.4), p)
            c.restore()
        c.restore()


# ------------------------------------------------------------------ type
KIND = {"ink": INK, "red": RED, "mute": MUTE, "light": LIGHT, "lmute": LMUTE, "gold": GOLD, "mark": MARK,
        "pen": PEN, "white": (246, 244, 238)}


def draw_row(c, res, row, x, y, a, t):
    """One line of type (on a card, or straight on the terrazzo: kinds 'light', 'lmute', 'gold', 'mark').
    t (lands): before it nothing (or ph=True: a dashed blank where the figure goes); never a rolling number.
    write=True: written left to right (china marker). t_off fades a row out."""
    text, size, font = row["text"], row["size"], row.get("font", "slab")
    track = row.get("track", 0.0)
    align = row.get("align", "left")
    if row.get("max_w"):
        size = min(size, fit(text, row["max_w"], font, track))
    kind = row.get("kind", "ink")
    tl = row.get("t")
    w = mw(text, size, font, track)
    x0 = x - w / 2 if align == "center" else x - w if align == "right" else x
    if row.get("t_off") is not None and t >= row["t_off"] + 0.3:
        return
    if tl is not None and t < tl:
        if row.get("ph") and t >= row.get("ph_from", -99.0):
            gp = paint(row.get("ph_rgb", (150, 136, 118)), 0.8 * a, stroke=max(5.0, size * 0.03))
            gp.setPathEffect(skia.DashPathEffect.Make([size * 0.14, size * 0.10], 0.0))
            pw = row.get("ph_w", w)
            px0 = x - pw / 2 if align == "center" else x - pw if align == "right" else x
            c.drawLine(px0, y + size * 0.05, px0 + pw, y + size * 0.05, gp)
        return
    u = 1.0 if tl is None else ease_out_cubic(ramp(t, tl, 0.10))
    if row.get("t_off") is not None:
        u *= 1 - ramp(t, row["t_off"], 0.25)
    aa = a * u
    if aa <= 0.01:
        return
    c.save()
    write = row.get("write", False)
    if tl is not None and t < tl + 0.18 and not write:                  # pressed in: a hair large, settling
        k = 1.0 + 0.05 * (1 - ramp(t, tl, 0.18))
        cy_ = y - size * 0.36
        cx_ = x0 + w / 2
        c.translate(cx_, cy_)
        c.scale(k, k)
        c.translate(-cx_, -cy_)
    rgb = row.get("rgb") or KIND[kind]
    if write and tl is not None and t < tl + row.get("wdur", 0.45):     # written left to right
        c.clipRect(skia.Rect.MakeLTRB(x0 - size, y - size * 1.4, x0 + (w + size) * ramp(t, tl, row.get("wdur", 0.45)),
                                      y + size))
    if kind in ("light", "lmute", "gold", "mark", "white"):              # on the dark terrazzo: a soft dark halo
        dtext(c, res, text, x, y + size * 0.03, size, font, paint((0, 0, 0), 0.55 * aa, blur=max(2.0, size * 0.06)),
              track, align)
    dtext(c, res, text, x, y, size, font, paint(rgb, 0.97 * aa), track, align)
    c.restore()


class Type(It):
    """Rows of type. (x, y) = the anchor; rows: dict(text, dy, size, font, kind, t, ph, max_w, dx, align, t_off)."""
    z = 70

    def __init__(self, x, y, rows, t_in=-5.0, t_out=None, w=3400.0, z=None, rot=0.0):
        super().__init__(t_in, t_out, z, False)
        self.x, self.y, self.rows, self.w, self.rot = x, y, list(rows), w, rot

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
            c.translate(self.x, self.y + (self.rows[0]["dy"] if self.rows else 0))
            c.rotate(self.rot)
            c.translate(-self.x, -(self.y + (self.rows[0]["dy"] if self.rows else 0)))
        for row in self.rows:
            draw_row(c, res, row, self.x + row.get("dx", 0.0), self.y + row["dy"], a, t)
        if self.rot:
            c.restore()


# ------------------------------------------------------------------ the letterboard
class LetterBoard(It):
    """A backlit white letterboard in a black aluminium frame, lying on the counter: a glowing grooved panel with
    black (and red) changeable plastic letters, each a hair off straight. rows: dict(text, y (baseline), size,
    red=(i0, i1) char range in red (or 'all'), t (pressed in, letter by letter), ph (shown before t; ph_red),
    t_back (from then ph again: the loop)). The panel spills light on the terrazzo around it."""
    z = 30

    def __init__(self, x0, y0, x1, y1, rows, t_in=-5.0, fr=80.0, groove=96.0, seed=3, glow=1.0):
        super().__init__(t_in, None, None, False)
        self.x0, self.y0, self.x1, self.y1, self.rows = x0, y0, x1, y1, rows
        self.fr, self.groove, self.seed, self.glow = fr, groove, seed, glow

    def bounds(self, res):
        g = 0.5 * max(self.x1 - self.x0, self.y1 - self.y0)
        return skia.Rect.MakeLTRB(self.x0 - g, self.y0 - g, self.x1 + g, self.y1 + g)

    def letters(self, c, res, text, red, cx, y, size, a, t0, t, seed, press=True):
        f = res.font("board", size)
        track = 0.07 * size
        widths = list(f.getWidths(f.textToGlyphs(text)))
        total = sum(widths) + track * (len(text) - 1)
        x = cx - total / 2
        if red == "all":
            red = (0, len(text))
        for k, ch in enumerate(text):
            wk = widths[k]
            if ch != " ":
                u = 1.0 if (t0 is None or not press) else ramp(t, t0 + 0.018 * k, 0.09)
                if u > 0:
                    rgb = RED if (red and red[0] <= k < red[1]) else BLACKL
                    s = 1.0 + 0.16 * (1 - u)
                    ang = 0.7 * jit(seed, k)
                    dy = 0.010 * size * jit(seed + 7, k)
                    gx, gy = x + wk / 2, y - size * 0.36
                    c.save()
                    c.translate(gx, gy + dy)
                    c.rotate(ang)
                    c.scale(s, s)
                    c.translate(-gx, -gy)
                    sp = paint((0, 0, 0), 0.30 * a * u, blur=max(2.0, size * 0.018))
                    c.drawString(ch, x + size * 0.014, y + size * 0.022, f, sp)
                    c.drawString(ch, x, y, f, paint(rgb, 0.98 * a * u))
                    c.restore()
            x += wk + track

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t)
        if a <= 0.01:
            return
        x0, y0, x1, y1, fr = self.x0, self.y0, self.x1, self.y1, self.fr
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        w, h = x1 - x0, y1 - y0
        # light spilling onto the terrazzo
        if self.glow:
            gp = rad(cx, cy, max(w, h) * 0.85, [(255, 244, 222, int(70 * a * self.glow)),
                                               (255, 236, 206, int(30 * a * self.glow)), (255, 236, 206, 0)],
                     [0.0, 0.55, 1.0])
            gp.setBlendMode(skia.BlendMode.kScreen)
            c.drawRect(skia.Rect.MakeLTRB(cx - w, cy - h, cx + w, cy + h), gp)
        outer = rrect(x0, y0, x1, y1, 64)
        soft_shadow(c, res, outer.rect(), 0.75 * a, grow=0.05, dx=40, dy=56)
        c.drawRRect(outer, lin(x0, y0, x1, y1, [(58, 58, 62, int(255 * a)), (26, 26, 29, int(255 * a)),
                                                (14, 14, 16, int(255 * a))], [0.0, 0.5, 1.0]))
        c.drawRRect(outer.makeOffset(0, 0), paint((255, 255, 255), 0.10 * a, stroke=5.0))
        inner = rrect(x0 + fr, y0 + fr, x1 - fr, y1 - fr, 22)
        ir = inner.rect()
        c.drawRRect(inner, rad(cx, cy - h * 0.05, max(w, h) * 0.75,
                               [(255, 255, 252, int(255 * a)), (248, 248, 242, int(255 * a)),
                                (226, 226, 218, int(255 * a))], [0.0, 0.6, 1.0]))
        c.save()
        c.clipRRect(inner, True)
        y = ir.top() + self.groove * 0.5
        gl = paint((60, 60, 58), 0.13 * a, stroke=7.0)
        hl = paint((255, 255, 255), 0.55 * a, stroke=3.0)
        while y < ir.bottom():
            c.drawLine(ir.left(), y, ir.right(), y, gl)
            c.drawLine(ir.left(), y + 6, ir.right(), y + 6, hl)
            y += self.groove
        c.drawRRect(inner, paint((0, 0, 0), 0.28 * a, stroke=36.0, blur=26.0))
        for i, row in enumerate(self.rows):
            tl = row.get("t")
            tb = row.get("t_back")
            ph = row.get("ph")
            pf = row.get("ph_from")
            show_ph = ph is not None and ((tl is not None and t < tl and (pf is None or t >= pf))
                                          or (tb is not None and t >= tb))
            if show_ph:
                t0 = tb if (tb is not None and t >= tb) else pf
                self.letters(c, res, ph, row.get("ph_red"), cx, row["y"], row["size"], a, t0, t, self.seed + 31 * i,
                             press=t0 is not None)
            elif tl is None or t >= tl:
                self.letters(c, res, row["text"], row.get("red"), cx, row["y"], row["size"], a, tl, t,
                             self.seed + 31 * i, press=tl is not None)
        c.restore()


# ------------------------------------------------------------------ tickets
def strip_path(x0, y0, n, tw, th, seed):
    """The outline of a strip of n tickets (n may be fractional: the last one torn across, a ragged edge)."""
    L = n * tw
    p = skia.Path()
    p.moveTo(x0, y0)
    p.lineTo(x0 + L, y0)
    if abs(n - round(n)) > 1e-6:
        k = 9
        for j in range(1, k):
            p.lineTo(x0 + L + th * 0.05 * jit(seed, j), y0 + th * j / k)
        p.lineTo(x0 + L, y0 + th)
    else:
        p.lineTo(x0 + L, y0 + th)
    p.lineTo(x0, y0 + th)
    p.close()
    return p


def draw_strip(c, res, x0, y0, n, tw, th, rgb, ink, a, seed=1, label="ADMIT ONE", shadow=True):
    L = n * tw
    path = strip_path(x0, y0, n, tw, th, seed)
    r = skia.Rect.MakeLTRB(x0, y0, x0 + L, y0 + th)
    if shadow:
        soft_shadow(c, res, r, 0.55 * a, grow=0.10, dx=14, dy=20)
    c.drawPath(path, paint(rgb, a))
    c.save()
    c.clipPath(path, True)
    paper_over(c, res, r, a, ox=x0, oy=y0)
    f = res.font("slab", th * 0.25)
    for k in range(int(math.ceil(n - 1e-6))):
        tx = x0 + k * tw
        c.drawRect(skia.Rect.MakeXYWH(tx, y0, tw, th),
                   lin(tx, y0, tx + tw, y0 + th, [(255, 255, 255, int(26 * a)), (255, 255, 255, 0),
                                                  (0, 0, 0, int(22 * a))], [0.0, 0.5, 1.0]))
        ins = th * 0.13
        c.drawRRect(rrect(tx + ins, y0 + ins, tx + tw - ins, y0 + th - ins, th * 0.06),
                    paint(ink, 0.50 * a, stroke=th * 0.028))
        if label:
            lw = mw(label, th * 0.25, "slab", 0.04)
            dtext(c, res, label, tx + tw / 2, y0 + th * 0.60, th * 0.25, "slab", paint(ink, 0.62 * a), 0.04,
                  "center")
            for sx in (-1, 1):
                c.drawCircle(tx + tw / 2 + sx * (lw / 2 + th * 0.16), y0 + th * 0.51, th * 0.035, paint(ink, 0.55 * a))
        if k > 0:
            dp = paint((0, 0, 0), 0.30 * a)
            yy = y0 + th * 0.06
            while yy < y0 + th:
                c.drawCircle(tx, yy, th * 0.020, dp)
                yy += th * 0.085
    c.restore()
    c.drawPath(path, paint(shade(rgb, 0.6), 0.35 * a, stroke=2.5))
    del f


def draw_roll(c, res, x, y, r, rgb, a, used=0.0):
    """A roll of tickets standing on its end, seen from above: wound stock in fine rings, a cardboard core."""
    rr = r * (1 - 0.18 * used)
    round_shadow(c, res, x, y, rr * 1.25, 0.65 * a, dx=rr * 0.10, dy=rr * 0.16)
    c.drawCircle(x, y, rr, paint(shade(rgb, 0.92), a))
    ring = paint(shade(rgb, 0.62), 0.22 * a, stroke=max(1.5, rr * 0.012))
    k = 0
    rc = r * 0.42
    q = rc + (rr - rc) * 0.08
    while q < rr * 0.995:
        c.drawCircle(x, y, q, ring)
        q += (rr - rc) / 11.0 * (0.8 + 0.4 * (0.5 + 0.5 * jit(7, k)))
        k += 1
    c.drawCircle(x, y, rr, rad(x - rr * 0.35, y - rr * 0.4, rr * 1.4,
                               [(255, 255, 255, int(70 * a)), (255, 255, 255, 0), (0, 0, 0, int(60 * a))],
                               [0.0, 0.5, 1.0]))
    c.drawCircle(x, y, rr, paint(shade(rgb, 0.5), 0.45 * a, stroke=3.0))
    c.drawCircle(x, y, rc, paint((176, 140, 96), a))
    c.drawCircle(x, y, rc, paint((120, 90, 56), 0.6 * a, stroke=rc * 0.06))
    c.drawCircle(x, y, rc * 0.74, paint((24, 20, 18), a))
    c.drawCircle(x, y, rc * 0.74, rad(x - rc * 0.3, y - rc * 0.3, rc, [(70, 60, 50, int(160 * a)), (0, 0, 0, 0)]))


class TicketStrip(It):
    """A strip of n admission tickets (n may be fractional: torn). With a roll: pulled out of it at t_pull (the strip
    slides out from under the roll in dur), wound back in from t_back. Without: lying on the counter."""
    z = 24

    def __init__(self, x0, y0, n, rgb, ink, t_pull=-5.0, dur=0.45, t_back=None, roll=False, seed=1, t_in=-5.0):
        super().__init__(min(t_in, t_pull), None, None, True)
        self.x0, self.y0, self.n, self.rgb, self.ink = x0, y0, n, rgb, ink
        self.t_pull, self.dur, self.t_back, self.roll, self.seed = t_pull, dur, t_back, roll, seed
        self.rr = TH * 0.80

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 2 * self.rr - 200, self.y0 - 300, self.x0 + self.n * TW + 300,
                                  self.y0 + TH + 300)

    def cues(self):
        out = []
        if self.t_pull > 0:
            out.append(("slide", self.t_pull, 0.10, {}))
        return out

    def u(self, t):
        u = 1.0 if self.t_pull <= -1.0 else ease_out_cubic(ramp(t, self.t_pull, self.dur))
        if self.t_back is not None and t >= self.t_back:
            u *= 1 - ease_in_out(ramp(t, self.t_back, 0.6))
        return u

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        u = self.u(t)
        L = self.n * TW
        if u > 0.002:
            c.save()
            if self.roll:
                c.clipRect(skia.Rect.MakeLTRB(self.x0 - 20, self.y0 - 300, self.x0 + L + 500, self.y0 + TH + 300))
            c.translate(-(1 - u) * L, 0)
            draw_strip(c, res, self.x0, self.y0, self.n, TW, TH, self.rgb, self.ink, a, self.seed)
            c.restore()
        if self.roll:
            draw_roll(c, res, self.x0 - self.rr * 0.55, self.y0 + TH / 2, self.rr, self.rgb, a, used=u)


class LotBands(It):
    """The 60 red tickets marked off in lots of `lot` tickets (reading order: strip by strip, left to right): every
    other lot washed gold, a white china-marker tick at each boundary; the lots appear one after another."""
    z = 27

    def __init__(self, x0, ys, per, lot, n_total, t_in, dur=0.9, t_out=None):
        super().__init__(t_in, t_out, None, True)
        self.x0, self.ys, self.per, self.lot, self.n = x0, ys, per, lot, n_total
        self.dur = dur
        self.k_full = int(n_total / lot)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, min(self.ys) - 200, self.x0 + self.per * TW + 200,
                                  max(self.ys) + TH + 200)

    def cues(self):
        return [("pencil", self.t_in, 0.14, {"dur": self.dur})]

    def spans(self, a0, a1):
        """(x0, x1, y) pieces of the reading-order span [a0, a1) across the strips."""
        out = []
        s = int(a0 // self.per)
        while s < len(self.ys) and s * self.per < a1:
            lo, hi = max(a0, s * self.per), min(a1, (s + 1) * self.per)
            if hi > lo:
                out.append((self.x0 + (lo - s * self.per) * TW, self.x0 + (hi - s * self.per) * TW, self.ys[s]))
            s += 1
        return out

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        step = self.dur / (self.k_full + 1)
        for k in range(self.k_full + 1):
            ak = a * ramp(t, self.t_in + k * step, 0.12)
            if ak <= 0.01:
                continue
            lo, hi = k * self.lot, min(self.n, (k + 1) * self.lot)
            if k % 2 == 0 and k < self.k_full:
                for (sx0, sx1, sy) in self.spans(lo, hi):
                    c.drawRect(skia.Rect.MakeLTRB(sx0, sy, sx1, sy + TH), paint(GOLD, 0.62 * ak))
            if k > 0:
                for (sx0, sx1, sy) in self.spans(lo, lo + 1e-6):
                    mp = paint(MARK, 0.92 * ak, stroke=16.0)
                    mp.setStrokeCap(skia.Paint.kRound_Cap)
                    c.drawLine(sx0 + 4 * jit(k, 1), sy - 34, sx0 - 4 * jit(k, 2), sy + TH + 34, mp)


class AdmitTicket(It):
    """A cream cinema ticket with a perforated stub, printed in red: ADMIT ONE / THIS SHORT. Drops onto the counter."""
    z = 60

    def __init__(self, x, y, w, h, lines, t_in, rot=-7.0):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.w, self.h, self.lines, self.rot = x, y, w, h, lines, rot

    def bounds(self, res):
        g = max(self.w, self.h)
        return skia.Rect.MakeXYWH(self.x - g, self.y - g, 2 * g, 2 * g)

    def cues(self):
        return [("pop", self.t_in, 0.12, {})]

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.15)
        if a <= 0.01:
            return
        u = ease_out_cubic(ramp(t, self.t_in, 0.3))
        w, h = self.w, self.h
        c.save()
        c.translate(self.x, self.y)
        c.rotate(self.rot + 6 * (1 - u))
        s = 1.12 - 0.12 * u
        c.scale(s, s)
        r = skia.Rect.MakeLTRB(-w / 2, -h / 2, w / 2, h / 2)
        soft_shadow(c, res, r, 0.7 * a, grow=0.06, dx=30 + 90 * (1 - u), dy=40 + 90 * (1 - u))
        rr = skia.RRect.MakeRectXY(r, h * 0.05, h * 0.05)
        c.drawRRect(rr, paint(TCREAM, a))
        c.save()
        c.clipRRect(rr, True)
        paper_over(c, res, r, a)
        sx = w / 2 - w * 0.26                                            # the stub's perforation
        dp = paint((0, 0, 0), 0.32 * a)
        yy = -h / 2 + h * 0.05
        while yy < h / 2:
            c.drawCircle(sx, yy, h * 0.014, dp)
            yy += h * 0.06
        ins = h * 0.08
        c.drawRRect(rrect(-w / 2 + ins, -h / 2 + ins, sx - ins * 0.6, h / 2 - ins, h * 0.04),
                    paint(RED, 0.85 * a, stroke=h * 0.014))
        c.drawRRect(rrect(-w / 2 + ins * 1.6, -h / 2 + ins * 1.6, sx - ins * 1.2, h / 2 - ins * 1.6, h * 0.03),
                    paint(RED, 0.55 * a, stroke=h * 0.007))
        mid = (-w / 2 + sx) / 2
        l1, l2 = self.lines
        s1 = min(h * 0.17, fit(l1, (sx + w / 2) * 0.7, "slab", 0.12))
        s2 = min(h * 0.27, fit(l2, (sx + w / 2) * 0.78, "slab", 0.03))
        dtext(c, res, l1, mid, -h * 0.10, s1, "slab", paint(RED, 0.95 * a), 0.12, "center")
        dtext(c, res, l2, mid, h * 0.24, s2, "slab", paint(INK, 0.95 * a), 0.03, "center")
        stx = (sx + w / 2) / 2
        c.save()
        c.translate(stx, 0)
        c.rotate(-90)
        dtext(c, res, l1, 0, h * 0.045, min(h * 0.10, fit(l1, h * 0.8, "slab", 0.1)), "slab", paint(RED, 0.8 * a),
              0.1, "center")
        c.restore()
        c.restore()
        c.drawRRect(rr, paint((120, 100, 70), 0.4 * a, stroke=3.0))
        c.restore()


class MonthBar(It):
    """A calendar strip: one cream band per year, 12 month cells with their initials, the year in light type on the
    left; the months from (row, month) a to b fill red one after another from t (dur)."""
    z = 22
    INITIALS = "JFMAMJJASOND"

    def __init__(self, x0, y0, x1, years, a, b, t, dur=0.6, row_h=230.0, gap=70.0, label_w=520.0, t_in=-5.0):
        super().__init__(t_in, None, None, True)
        self.x0, self.y0, self.x1, self.years, self.a, self.b, self.t, self.dur = x0, y0, x1, years, a, b, t, dur
        self.row_h, self.gap, self.label_w = row_h, gap, label_w

    def height(self):
        return len(self.years) * self.row_h + (len(self.years) - 1) * self.gap

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.y0 - 300, self.x1 + 300, self.y0 + self.height() + 300)

    def cues(self):
        return [("tick", self.t + k * self.dur / 20, 0.05, {}) for k in range(0, 21, 4)] if self.t > 0 else []

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.2)
        if a <= 0.01:
            return
        cx0 = self.x0 + self.label_w
        cw = (self.x1 - cx0) / 12
        n_fill = (self.b[0] * 12 + self.b[1]) - (self.a[0] * 12 + self.a[1]) + 1
        for r, year in enumerate(self.years):
            y = self.y0 + r * (self.row_h + self.gap)
            band = skia.Rect.MakeLTRB(cx0, y, self.x1, y + self.row_h)
            soft_shadow(c, res, band, 0.45 * a, grow=0.06, dx=14, dy=20)
            c.drawRect(band, paint(CREAM, a))
            c.save()
            c.clipRect(band)
            paper_over(c, res, band, a, ox=cx0, oy=y)
            c.restore()
            ys = self.row_h * 0.74
            dtext(c, res, year, self.x0 + self.label_w - 110, y + self.row_h / 2 + ys * 0.37, ys, "slab",
                  paint((0, 0, 0), 0.5 * a, blur=10.0), 0.02, "right")
            dtext(c, res, year, self.x0 + self.label_w - 110, y + self.row_h / 2 + ys * 0.37, ys, "slab",
                  paint(LMUTE, 0.95 * a), 0.02, "right")
            for m in range(12):
                x = cx0 + m * cw
                g = (r * 12 + m) - (self.a[0] * 12 + self.a[1])
                on = 0 <= g < n_fill
                u = ramp(t, self.t + self.dur * g / max(1, n_fill), 0.08) if on else 0.0
                if u > 0:
                    c.drawRect(skia.Rect.MakeLTRB(x + 6, y + 6, x + cw - 6, y + self.row_h - 6), paint(TRED, 0.95 * a * u))
                if m > 0:
                    c.drawLine(x, y + 10, x, y + self.row_h - 10, paint(MUTE, 0.45 * a, stroke=3.0))
                ls = self.row_h * 0.42
                rgb = shade(CREAM, 1.0) if u > 0.5 else MUTE
                dtext(c, res, self.INITIALS[m], x + cw / 2, y + self.row_h / 2 + ls * 0.37, ls, "slab",
                      paint(rgb, 0.95 * a), 0.0, "center")
            c.drawRect(band, paint((150, 128, 96), 0.4 * a, stroke=3.0))


# ------------------------------------------------------------------ cards, stamps, marks
class Card(It):
    """A cream programme card with a red double rule, dropped on the counter (a short fall: scale and shadow
    settle)."""
    z = 20

    def __init__(self, x0, y0, x1, y1, t_in=-5.0, rot=0.0, t_out=None, z=None, sfx=True, rule=RED):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.y0, self.x1, self.y1, self.rot, self.rule = x0, y0, x1, y1, rot, rule

    def bounds(self, res):
        g = 0.2 * max(self.x1 - self.x0, self.y1 - self.y0)
        return skia.Rect.MakeLTRB(self.x0 - g, self.y0 - g, self.x1 + g, self.y1 + g)

    def cues(self):
        return [("pop", self.t_in, 0.10, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.18)
        if a <= 0.01:
            return
        u = 1.0 if self.t_in <= -1.0 else ease_out_cubic(ramp(t, self.t_in, 0.26))
        cx, cy = (self.x0 + self.x1) / 2, (self.y0 + self.y1) / 2
        c.save()
        c.translate(cx, cy)
        c.rotate(self.rot)
        s = 1.06 - 0.06 * u
        c.scale(s, s)
        c.translate(-cx, -cy)
        rr = rrect(self.x0, self.y0, self.x1, self.y1, 26)
        lift = (1 - u) * 80
        soft_shadow(c, res, rr.rect(), 0.70 * a, grow=0.05, dx=26 + lift, dy=36 + lift)
        c.drawRRect(rr, paint(CREAM, a))
        c.save()
        c.clipRRect(rr, True)
        paper_over(c, res, rr.rect(), a, ox=self.x0, oy=self.y0)
        e = min(self.x1 - self.x0, self.y1 - self.y0)
        c.drawRRect(rr, paint((90, 70, 40), 0.12 * a, stroke=e * 0.03, blur=e * 0.02))
        c.restore()
        if self.rule:
            c.drawRRect(rrect(self.x0 + 44, self.y0 + 44, self.x1 - 44, self.y1 - 44, 14),
                        paint(self.rule, 0.85 * a, stroke=11.0))
            c.drawRRect(rrect(self.x0 + 74, self.y0 + 74, self.x1 - 74, self.y1 - 74, 8),
                        paint(self.rule, 0.70 * a, stroke=4.0))
        c.drawRRect(rr, paint((150, 128, 96), 0.35 * a, stroke=3.0))
        c.restore()


class Stamp(It):
    """A red rubber stamp: text in a rounded box, pressed at t (lands a little large), slightly uneven ink."""
    z = 74

    def __init__(self, x, y, text, size, t, rot=-6.0, rgb=RED):
        super().__init__(t, None, None, True)
        self.x, self.y, self.text, self.size, self.rot, self.rgb = x, y, text, size, rot, rgb

    def bounds(self, res):
        w = mw(self.text, self.size, "slab", 0.06) + self.size * 2
        return skia.Rect.MakeXYWH(self.x - w, self.y - self.size * 2, w * 2, self.size * 4)

    def cues(self):
        return [("stamp", self.t_in - 0.01, 0.16, {})]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.04)
        if a <= 0.01:
            return
        u = ease_out_cubic(ramp(t, self.t_in, 0.14))
        s = 1.25 - 0.25 * u
        sz = self.size
        w = mw(self.text, sz, "slab", 0.06)
        c.save()
        c.translate(self.x, self.y)
        c.rotate(self.rot)
        c.scale(s, s)
        box = rrect(-w / 2 - sz * 0.4, -sz * 0.95, w / 2 + sz * 0.4, sz * 0.45, sz * 0.16)
        c.drawRRect(box, paint(self.rgb, 0.86 * a, stroke=sz * 0.10))
        dtext(c, res, self.text, 0, sz * 0.12, sz, "slab", paint(self.rgb, 0.88 * a), 0.06, "center")
        # uneven ink: a few pale specks knocked out
        for k in range(14):
            px = (w / 2 + sz * 0.3) * jit(11, k)
            py = -sz * 0.25 + sz * 0.6 * jit(13, k)
            c.drawCircle(px, py, sz * (0.02 + 0.02 * abs(jit(17, k))), paint(CREAM, 0.55 * a))
        c.restore()


class Mark(It):
    """A china-marker mark drawn on in dur: 'ellipse', 'underline', 'strike', 'bracket' (an open-topped square
    bracket under / over a span: h > 0 ticks up, h < 0 ticks down), 'arrow'. Waxy, a little uneven."""
    z = 75

    def __init__(self, kind, x, y, w, h, t_in, dur=0.4, width=22.0, rgb=MARK, seed=1, sfx=True, t_out=None):
        super().__init__(t_in, t_out, None, sfx)
        self.kind, self.x, self.y, self.w, self.h, self.dur, self.width, self.rgb = kind, x, y, w, h, dur, width, rgb
        rng = np.random.default_rng(seed)
        n = 48
        if kind == "ellipse":
            a0 = rng.uniform(-2.4, -2.0)
            ts = np.linspace(0, 1, n)
            ang = a0 + ts * (2 * math.pi + 0.55)
            rr_ = 1 + 0.04 * np.sin(ts * 9 + rng.uniform(0, 6)) + 0.05 * ts
            self.pts = [(x + w / 2 * rr_[k] * math.cos(ang[k]), y + h / 2 * rr_[k] * math.sin(ang[k])) for k in range(n)]
        elif kind == "bracket":
            corners = [(x - w / 2, y - h), (x - w / 2, y), (x + w / 2, y), (x + w / 2, y - h)]
            self.pts = []
            for j in range(3):
                (ax, ay), (bx, by) = corners[j], corners[j + 1]
                m = 16 if j == 1 else 6
                for q in range(m):
                    f_ = q / m
                    self.pts.append((ax + (bx - ax) * f_ + 3 * math.sin(q * 1.7 + j), ay + (by - ay) * f_
                                     + 3 * math.sin(q * 2.3 + j)))
            self.pts.append(corners[-1])
        elif kind == "arrow":
            ts = np.linspace(0, 1, n)
            self.pts = [(x + w * f_, y + h * f_ + 40 * math.sin(f_ * math.pi)) for f_ in ts]
            ex, ey = self.pts[-1]
            px, py = self.pts[-4]
            ang = math.atan2(ey - py, ex - px)
            hl = max(90.0, 0.12 * math.hypot(w, h))
            self.head = [(ex + hl * math.cos(ang + math.pi + s_ * 0.5), ey + hl * math.sin(ang + math.pi + s_ * 0.5))
                         for s_ in (-1, 1)]
        else:
            ts = np.linspace(0, 1, n)
            slope = -h if kind == "strike" else 0.0
            self.pts = [(x - w / 2 + w * f_, y + 8 * math.sin(f_ * 6.3 + 0.4) + slope * (f_ - 0.5)) for f_ in ts]

    def bounds(self, res):
        return skia.Rect.MakeLTRB(min(self.x - abs(self.w), self.x + self.w) - 300,
                                  min(self.y - abs(self.h), self.y + self.h) - 300,
                                  max(self.x + abs(self.w), self.x) + 300, max(self.y + abs(self.h), self.y) + 300)

    def cues(self):
        return [("pencil", self.t_in, 0.18, {"dur": self.dur})]

    def draw(self, c, res, t):
        a = self.fade(t)
        u = ramp(t, self.t_in, self.dur)
        if u <= 0 or a <= 0.01:
            return
        pts = self.pts
        n = len(pts) - 1
        m = u * n
        path = skia.Path()
        path.moveTo(*pts[0])
        for k in range(1, int(m) + 1):
            path.lineTo(*pts[k])
        if int(m) < n:
            f_ = m - int(m)
            p0, p1 = pts[int(m)], pts[int(m) + 1]
            path.lineTo(p0[0] + (p1[0] - p0[0]) * f_, p0[1] + (p1[1] - p0[1]) * f_)
        if self.kind == "arrow" and u >= 0.98:
            ex, ey = pts[-1]
            for hx, hy in self.head:
                path.moveTo(ex, ey)
                path.lineTo(hx, hy)
        sh = paint((0, 0, 0), 0.35 * a, stroke=self.width * 1.2, blur=self.width * 0.4)
        sh.setStrokeCap(skia.Paint.kRound_Cap)
        if self.rgb == MARK:
            c.save()
            c.translate(4, 6)
            c.drawPath(path, sh)
            c.restore()
        p = paint(self.rgb, 0.92 * a, stroke=self.width)
        p.setStrokeCap(skia.Paint.kRound_Cap)
        p.setStrokeJoin(skia.Paint.kRound_Join)
        c.drawPath(path, p)
        p2 = paint((0, 0, 0) if self.rgb == MARK else (255, 255, 255), 0.14 * a, stroke=self.width * 0.35)
        p2.setPathEffect(skia.DashPathEffect.Make([self.width * 0.6, self.width * 0.9], 0.0))
        c.drawPath(path, p2)


# ------------------------------------------------------------------ props (no meaning)
class Bell(It):
    """A brass call bell, seen from above: a domed bell on a black base, a plunger, highlights."""
    z = 14

    def __init__(self, x, y, r):
        super().__init__(-5.0, None, None, False)
        self.x, self.y, self.r = x, y, r

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 2 * self.r, self.y - 2 * self.r, 4 * self.r, 4 * self.r)

    def draw(self, c, res, t):
        a = self.fade(t)
        x, y, r = self.x, self.y, self.r
        round_shadow(c, res, x, y, r * 1.5, 0.8 * a, dx=r * 0.15, dy=r * 0.22)
        c.drawCircle(x, y, r * 1.12, paint((22, 20, 20), a))
        c.drawCircle(x, y, r * 1.12, paint((90, 90, 90), 0.4 * a, stroke=4.0))
        c.drawCircle(x, y, r, rad(x - r * 0.35, y - r * 0.4, r * 1.5,
                                  [(255, 236, 176, int(255 * a)), (206, 156, 70, int(255 * a)),
                                   (120, 80, 30, int(255 * a))], [0.0, 0.45, 1.0]))
        c.drawCircle(x - r * 0.38, y - r * 0.42, r * 0.16, paint((255, 250, 230), 0.75 * a, blur=r * 0.06))
        c.drawCircle(x, y, r * 0.16, rad(x - r * 0.05, y - r * 0.05, r * 0.2,
                                         [(240, 220, 170, int(255 * a)), (110, 80, 40, int(255 * a))]))


class Spike(It):
    """A stub spike: a round brass base with a pile of torn ticket stubs speared on it."""
    z = 14

    def __init__(self, x, y, r, seed=5):
        super().__init__(-5.0, None, None, False)
        self.x, self.y, self.r, self.seed = x, y, r, seed

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 2 * self.r, self.y - 2 * self.r, 4 * self.r, 4 * self.r)

    def draw(self, c, res, t):
        a = self.fade(t)
        x, y, r = self.x, self.y, self.r
        round_shadow(c, res, x, y, r * 1.4, 0.7 * a, dx=r * 0.12, dy=r * 0.18)
        c.drawCircle(x, y, r, rad(x - r * 0.3, y - r * 0.3, r * 1.3, [(236, 200, 120, int(255 * a)),
                                                                      (150, 110, 50, int(255 * a))]))
        for k in range(9):
            ang = 37 * k + 20 * jit(self.seed, k)
            rgb = (TRED, TYEL, TCREAM)[k % 3]
            c.save()
            c.translate(x + 14 * jit(self.seed + 1, k), y + 14 * jit(self.seed + 2, k))
            c.rotate(ang)
            w, h = TW * 0.42, TH * 0.95
            rr = rrect(-w / 2, -h / 2, w / 2, h / 2, 8)
            soft_shadow(c, res, rr.rect(), 0.35 * a, grow=0.1, dx=6, dy=8)
            c.drawRRect(rr, paint(rgb, a))
            c.drawRRect(rr, paint(shade(rgb, 0.6), 0.4 * a, stroke=2.0))
            c.restore()
        c.drawCircle(x, y, r * 0.09, paint((60, 50, 40), a))
        c.drawCircle(x - r * 0.02, y - r * 0.02, r * 0.04, paint((220, 210, 190), 0.8 * a))


class Popcorn(It):
    """A few pieces of popcorn left on the counter."""
    z = 13

    def __init__(self, pts, s=46.0):
        super().__init__(-5.0, None, None, False)
        self.pts, self.s = pts, s

    def bounds(self, res):
        xs = [p[0] for p in self.pts]
        ys = [p[1] for p in self.pts]
        return skia.Rect.MakeLTRB(min(xs) - 300, min(ys) - 300, max(xs) + 300, max(ys) + 300)

    def draw(self, c, res, t):
        a = self.fade(t)
        for i, (x, y) in enumerate(self.pts):
            s = self.s * (0.8 + 0.35 * abs(jit(3, i)))
            round_shadow(c, res, x, y, s * 1.6, 0.6 * a, dx=s * 0.2, dy=s * 0.3)
            for j in range(5):
                ang = j * 1.256 + jit(i, j)
                px, py = x + s * 0.55 * math.cos(ang), y + s * 0.55 * math.sin(ang)
                c.drawCircle(px, py, s * (0.45 + 0.15 * jit(i + 9, j)),
                             rad(px - s * 0.15, py - s * 0.2, s * 0.7, [(255, 250, 232, int(255 * a)),
                                                                        (228, 206, 150, int(255 * a))]))
            c.drawCircle(x, y, s * 0.25, paint((210, 160, 70), 0.7 * a))


class MarkerProp(It):
    """A china marker (paper-wrapped wax pencil) lying on the counter."""
    z = 15

    def __init__(self, x, y, length, ang, rgb=MARK):
        super().__init__(-5.0, None, None, False)
        self.x, self.y, self.length, self.ang, self.rgb = x, y, length, ang, rgb

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.length, self.y - self.length, 2 * self.length, 2 * self.length)

    def draw(self, c, res, t):
        a = self.fade(t)
        L, w = self.length, self.length * 0.085
        c.save()
        c.translate(self.x, self.y)
        c.rotate(self.ang)
        soft_shadow(c, res, skia.Rect.MakeLTRB(-L / 2, -w / 2, L / 2, w / 2), 0.6 * a, grow=0.04, dx=16, dy=22)
        c.drawRRect(rrect(-L / 2, -w / 2, L / 2 - w * 1.2, w / 2, w * 0.3),
                    lin(0, -w / 2, 0, w / 2, [(250, 246, 236, int(255 * a)), (206, 198, 182, int(255 * a))]))
        k = -L / 2 + w * 0.8
        while k < L / 2 - w * 2:
            c.drawLine(k, -w / 2, k + w * 0.9, w / 2, paint((150, 140, 124), 0.5 * a, stroke=3.0))
            k += w * 1.4
        c.drawRect(skia.Rect.MakeLTRB(-L / 2 + w * 2, -w / 2, -L / 2 + w * 3.2, w / 2), paint(RED, 0.9 * a))
        tip = skia.Path()
        tip.moveTo(L / 2 - w * 1.2, -w / 2)
        tip.lineTo(L / 2, 0)
        tip.lineTo(L / 2 - w * 1.2, w / 2)
        tip.close()
        c.drawPath(tip, paint(self.rgb if self.rgb != MARK else (236, 232, 222), a))
        c.restore()


# ------------------------------------------------------------------ the frame's own bands
class Band(Item):
    """Bottom: from y down, the plain unlit terrazzo (opaque: nothing behind the captions), shaded darker. Top: a
    faint shade (the player's icons)."""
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
            mp = paint(LAMP_BASE, 1.0)
            mp.setBlendMode(skia.BlendMode.kMultiply)
            c.drawRect(r, mp)
            c.drawRect(r, lin(0, y0, 0, Hh, [(0, 0, 0, 30), (0, 0, 0, 70), (0, 0, 0, 110)], [0.0, 0.4, 1.0]))
        else:
            c.drawRect(r, lin(0, 0, 0, y0, [(0, 0, 0, 90), (0, 0, 0, 25)]))
        mk = lin(0, y0, 0, y1, [(0, 0, 0, 0), (0, 0, 0, 255)])
        mk.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(skia.Rect.MakeLTRB(0, min(y0, y1), W, max(y0, y1)), mk)
        c.restore()
        c.restore()


class Disclaimer(Item):
    """The fixed lines just under the scene, all film long, in light type on the terrazzo."""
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
            dtext(c, res, s, x, y, fs, "note", paint((0, 0, 0), 0.6, blur=fs * 0.2), 0.03, "center")
            dtext(c, res, s, x, y, fs, "note", paint((226, 218, 204), 0.95), 0.03, "center")
        c.restore()


# ------------------------------------------------------------------ the film
def build_film(doc):
    global DUR
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    DUR = dur
    BOARD.make()
    look = dict(board="charcoal.png", bg=BG, grade=(1.03, 1.0, 0.96), grain=0.016, glow=0.10, vignette=0.30,
                curve=0.12, dim=DIM)
    film = Film(dur, fps=30, look=look)
    kit.use_look("charcoal")
    film.fade_in, film.fade_out = 0.0, 0.0                       # the last frame IS the first frame
    film.room_tone = []
    add = film.add
    film._frames = []

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.30, zmax=1.6, radius=None, anchor="center"):
        zw, zh = (RIGHT_F - LEFT_F) * FW / (x1 - x0), (BOT_F - TOP_F) * FH / (y1 - y0)
        z = min(zmax, zw, zh) * k
        if anchor == "top":                                  # the box's top on the top margin
            y1 = y0 + (BOT_F - TOP_F) * FH / z
        film._frames.append((round(t, 2), round(zw, 3), round(zh, 3)))
        cx = (x0 + x1) / 2 + (0.5 - (LEFT_F + RIGHT_F) / 2) * FW / z
        cy = (y0 + y1) / 2 + (0.5 - (TOP_F + BOT_F) / 2) * FH / z
        film.cam(t, cx, cy, z, rot)
        lx, ly = light or ((x0 + x1) / 2, (y0 + y1) / 2)
        film.focus(t, lx, ly, radius or 0.85 * FH / z, strength)
        return z

    def sh(b, dx=0.0, dy=0.0):
        return (b[0] + dx, b[1] + dy, b[2] + dx, b[3] + dy)

    def mid(b):
        return ((b[0] + b[2]) / 2, (b[1] + b[3]) / 2)

    # ------------------------------------------------------------ word times
    t1_one, t1_paid, t1_tube = W(1, "One"), W(1, "paid"), W(1, "YouTube")
    t2_in, t2_tube, t2_sixty, t2_dollars = W(2, "In"), W(2, "YouTube"), W(2, "sixty"), W(2, "dollars")
    t3_back, t3_two, t3_old = W(3, "Back"), W(3, "two"), W(3, "old")
    t4_hundred, t4_views = W(4, "hundred"), W(4, "views")
    t5_profits, t5_copy = W(5, "profits"), W(5, "copyright")
    t6_stock, t6_biggest = W(6, "stock"), W(6, "biggest")
    t7_critics, t7_asked, t7_over = W(7, "Critics"), W(7, "asked"), W(7, "overpaid")
    t8_brings, t8_much, t8_ten = W(8, "brings"), W(8, "much"), W(8, "ten")
    t9_thirty, t9_price, t9_year = W(9, "thirty"), W(9, "price"), W(9, "year")
    t10_short, t10_part = W(10, "Short"), W(10, "part")
    t11_profits, t11_habit = W(11, "profits"), W(11, "habit")
    t12_habit, t12_profit = W(12, "habit"), W(12, "profit")
    t13_habit = W(13, "habit")

    board = Counter()
    film.items[film.items.index(film.board)] = board
    film.board = board
    clusters = {}
    owners = {}

    def own_since(key, mark):
        done = {id(i) for v in owners.values() for i in v}
        for it in film.items[mark:]:
            if isinstance(it, It) and id(it) not in done:
                owners.setdefault(key, []).append(it)

    t_reset = L(11) + 0.7                       # the camera is on letterboard 2: column 1 quietly returns to frame 0

    # ============================================================ A HOOK: letterboard 1 (frame 0; line 1; the loop)
    mark = len(film.items)
    A_TOP = -6200.0
    BX0, BX1 = X1 - HW, X1 + HW
    FR = 80.0
    PADY = 230.0
    cb = cap("board")
    r1s = 430.0
    r2s = min(1320.0, fit(F.A_NUM, 2 * HW - 2 * FR - 360, "board", 0.07))
    r3s = min(430.0, fit(F.A_ROW3, 2 * HW - 2 * FR - 300, "board", 0.07))
    R1Y = A_TOP + FR + PADY + r1s * cb
    R2Y = R1Y + 170 + r2s * cb
    R3Y = R2Y + 190 + r3s * cb
    M_BOT = R3Y + PADY + FR
    add(LetterBoard(BX0, A_TOP, BX1, M_BOT, [
        dict(text=F.A_ROW1, y=R1Y, size=r1s),
        dict(text=F.A_NUM, y=R2Y, size=r2s, red="all"),
        dict(text=F.A_ROW3, y=R3Y, size=r3s),
    ], seed=3))
    # the question on its own small board, far enough below that a frame starting at it shows no cut letters above
    FR2 = 60.0
    r4s = min(620.0, fit(F.A_ANS, 2 * 1450 - 2 * FR2 - 420, "board", 0.07))
    Q_TOP = M_BOT + 600.0
    R4Y = Q_TOP + FR2 + 175 + r4s * cb
    A_BOT = R4Y + 175 + FR2
    i_d = F.A_ANS.index("$")
    i_q = F.A_Q.index("$")
    add(LetterBoard(X1 - 1450, Q_TOP, X1 + 1450, A_BOT, [
        dict(text=F.A_ANS, y=R4Y, size=r4s, red=(i_d, len(F.A_ANS)), t=t2_sixty, ph=F.A_Q,
             ph_red=(i_q, len(F.A_Q)), t_back=t_reset),
    ], fr=FR2, groove=88.0, seed=5, glow=0.8))
    bA = (BX0, A_TOP, BX1, A_BOT)
    own_since("A", mark)
    mark = len(film.items)

    # ============================================================ S THE SCALE: 1.65 yellow tickets, 60 red ones
    SX0 = X1 - 1400.0                            # where every strip starts (reading order: left to right)
    PY = A_BOT + 330.0                           # the yellow strip (the price)
    add(TicketStrip(SX0, PY, float(F.DEAL_TICKETS), TYEL, TYEL_INK, seed=4))
    pl_size = 250.0
    PLX = SX0 + float(F.DEAL_TICKETS) * TW + 170
    add(Type(0.0, 0.0, [
        dict(text=F.A_DEAL, dx=PLX, dy=PY + TH / 2 + pl_size * 0.36, size=pl_size, font="slab", kind="gold",
             max_w=X1 + HW - PLX - 60),
    ]))
    SY0 = PY + TH + 420.0                        # the first red strip
    ys = [SY0 + k * TPITCH for k in range(F.STRIPS)]
    strips = []
    for k in range(F.STRIPS):
        strips.append(add(TicketStrip(SX0, ys[k], F.PER_STRIP, TRED, TRED_INK, t_pull=t2_sixty - 0.04 + 0.05 * k,
                                      dur=0.42, t_back=t_reset + 0.05 * k, roll=True, seed=10 + k)))
    S_BOT = ys[-1] + TH
    # line 2 labels under the block
    k_size = 250.0
    KY = S_BOT + 140 + k_size * 0.74
    src_size = 175.0
    add(Type(0.0, 0.0, [
        dict(text=F.A_REV, dx=X1, dy=KY, size=k_size, font="slab", kind="light", align="center", t=t2_sixty + 0.15,
             max_w=2 * HW - 200, t_off=L(8) - 0.05),
        dict(text=F.A_KEY, dx=X1, dy=KY + 110 + src_size * 1.2, size=src_size * 1.25, font="noteb", kind="gold",
             align="center", t=t2_sixty + 0.3, max_w=2 * HW - 200, t_off=L(8) - 0.05),
        dict(text=f"{F.A_ANS_SUB}{F.DOT}{F.A_SRC}", dx=X1, dy=KY + 220 + src_size * 2.6, size=src_size,
             font="note", kind="lmute", align="center", t=t2_sixty + 0.45, max_w=2 * HW - 200, t_off=L(8) - 0.05),
    ]))
    # line 8: the first 1.65 red tickets = about 10 days of 2025
    lot_w = float(F.DEAL_TICKETS) * TW
    BRY = SY0 - 70.0
    add(Mark("bracket", SX0 + lot_w / 2, BRY, lot_w - 10, -110.0, t8_much - 0.1, dur=0.35, width=20.0, seed=3,
             t_out=t_reset))
    dsz = 330.0
    add(Type(0.0, 0.0, [
        dict(text=F.G_DAYS, dx=SX0 + lot_w + 120, dy=SY0 - 80, size=dsz, font="pencil", kind="mark", t=t8_ten - 0.05,
             write=True, wdur=0.35, t_off=t_reset),
    ]))
    CY0 = S_BOT + 260.0
    CH = 1560.0
    add(Card(X1 - HW, CY0, X1 + HW, CY0 + CH, t_in=t8_brings, rot=0.5, t_out=L(9) + 0.05))
    g1s = min(270.0, fit(F.G_YEAR, 2 * HW - 420, "slab", 0.02))
    g2s = min(230.0, fit(F.G_DAY, 2 * HW - 420, "slab", 0.02))
    add(Type(X1, 0.0, [
        dict(text=F.G_YEAR, dy=CY0 + 300 + g1s * 0.74, size=g1s, font="slab", align="center", track=0.02,
             t=t8_brings + 0.1),
        dict(text=F.G_DAY, dy=CY0 + 300 + g1s * 0.74 + 200 + g2s, size=g2s, font="slab", kind="red", align="center",
             track=0.02, t=t8_ten + 0.15),
        dict(text=f"ALPHABET{F.DOT}{F.AB_PUB.upper()}", dy=CY0 + CH - 190, size=150.0, font="note", kind="mute",
             align="center", track=0.04, t=t8_ten + 0.25),
    ], rot=0.5, t_out=L(9) + 0.05))
    # line 9: 36 lots of 1.65 tickets
    add(LotBands(SX0, ys, F.PER_STRIP, float(F.DEAL_TICKETS), F.REV_TICKETS, t9_thirty - 0.35, dur=0.9,
                 t_out=t_reset))
    add(Card(X1 - HW, CY0, X1 + HW, CY0 + CH, t_in=L(9) + 0.12, rot=-0.4, t_out=L(10) + 0.05))
    h1s = min(560.0, fit(F.H_NUM, 2 * HW - 500, "slab", 0.02))
    h2s = min(250.0, fit(F.H_TXT, 2 * HW - 420, "slab", 0.02))
    h3s = min(210.0, fit(F.H_CALC, 2 * HW - 420, "slab", 0.02))
    h4s = min(150.0, fit(F.H_NOTE, 2 * HW - 420, "note", 0.04))
    HY1 = CY0 + 170 + h1s * 0.74
    HY2 = HY1 + 120 + h2s * 0.74
    HY3 = HY2 + 120 + h3s * 0.74
    add(Type(X1, 0.0, [
        dict(text=F.H_NUM, dy=HY1, size=h1s, font="slab", kind="red", align="center", t=t9_thirty, ph=True,
             ph_from=L(9) + 0.2),
        dict(text=F.H_TXT, dy=HY2, size=h2s, font="slab", align="center", track=0.02, t=t9_price),
        dict(text=F.H_CALC, dy=HY3, size=h3s, font="slab", kind="mute", align="center", track=0.02, t=t9_price + 0.15),
        dict(text=F.H_NOTE, dy=CY0 + CH - 170, size=h4s, font="note", kind="mute", align="center", track=0.04,
             t=t9_price + 0.25),
    ], rot=-0.4, t_out=L(10) + 0.05))
    # line 10: your ticket
    ATX, ATY = X1 + 250.0, CY0 + 560.0
    adm = add(AdmitTicket(ATX, ATY, 1900.0, 820.0, F.I_TICKET, t10_short - 0.1, rot=-6.0))
    adm.t_out = t_reset
    add(Mark("arrow", ATX - 1150, ATY - 120, -150, -(ATY - 120 - (ys[-1] + TH * 0.6)), t10_part - 0.15, dur=0.3,
             width=20.0, seed=5, t_out=t_reset))
    add(Type(0.0, 0.0, [
        dict(text=F.I_TXT, dx=X1, dy=ATY + 410 + 300, size=300.0, font="pencil", kind="mark", align="center",
             t=t10_part - 0.05, write=True, wdur=0.4, t_off=t_reset),
    ]))
    bS = (X1 - HW, Q_TOP - 40, X1 + HW, CY0 + CH + 60)
    bS2 = (X1 - HW, Q_TOP - 40, X1 + HW, KY + 220 + src_size * 2.6 + 80)
    own_since("S", mark)
    mark = len(film.items)
    clusters["S"] = (X1 - HW, A_TOP, X1 + HW, CY0 + CH)

    # ============================================================ B UNDER TWO YEARS OLD (line 3)
    B_TOP = CY0 + CH + 1150.0
    bl = 240.0
    bd = 520.0
    RB1L = B_TOP + 190 + bl * 0.74
    RB1 = RB1L + 110 + bd * 0.74
    RB2L = RB1 + 260 + bl * 0.74
    RB2 = RB2L + 110 + bd * 0.74
    BH = RB2 + 200 - B_TOP
    add(Card(X1 - HW, B_TOP, X1 + HW, B_TOP + BH, t_in=t3_back - 0.15, rot=-0.5))
    add(Type(X1, 0.0, [
        dict(text=F.B_FOUNDED, dy=RB1L, size=bl, font="slab", kind="mute", align="center", track=0.06,
             t=t3_back - 0.05),
        dict(text=F.B_FOUNDED_D, dy=RB1, size=bd, font="slab", kind="ink", align="center", t=t3_back - 0.05),
        dict(text=F.B_SOLD, dy=RB2L, size=bl, font="slab", kind="mute", align="center", track=0.06,
             t=t3_back + 0.2),
        dict(text=F.B_SOLD_D, dy=RB2, size=bd, font="slab", kind="red", align="center", t=t3_back + 0.2),
    ], rot=-0.5))
    add(Mark("underline", X1, (RB1 + RB2L) / 2 - bl * 0.30, 2 * HW - 600, 0.0, t3_back + 0.15, dur=0.25, width=6.0,
             rgb=(170, 140, 110), seed=7, sfx=False))
    MB_TOP = B_TOP + BH + 260.0
    mbar = add(MonthBar(X1 - HW + 60, MB_TOP, X1 + HW - 60, [str(F.Y_FOUNDED), str(F.Y_DEAL)], (0, 1), (1, 9),
                        t3_back + 0.35, dur=0.55, t_in=t3_back + 0.05))
    age_s = 400.0
    AGY = MB_TOP + mbar.height() + 200 + age_s * 0.74
    add(Type(X1, 0.0, [
        dict(text=F.B_AGE, dy=AGY, size=age_s, font="slab", kind="gold", align="center", track=0.02, t=t3_two,
             max_w=2 * HW - 200),
    ]))
    bB = (X1 - HW, B_TOP, X1 + HW, AGY + 90)
    own_since("B", mark)
    mark = len(film.items)
    clusters["B"] = bB

    # ============================================================ C VIEWS (line 4)
    C_TOP = bB[3] + 1150.0
    c0s = 1150.0
    c1s = min(470.0, fit(F.C_NUM_B, 2 * HW - 460, "slab", 0.04))
    c2s = min(270.0, fit(F.C_TXT, 2 * HW - 460, "slab", 0.03))
    CY0_ = C_TOP + 200 + c0s * 0.74
    CY1 = CY0_ + 140 + c1s * 0.74
    CY2 = CY1 + 200 + c2s * 0.74
    CH2 = CY2 + 160 + 330 - C_TOP
    add(Card(X1 - HW, C_TOP, X1 + HW, C_TOP + CH2, t_in=L(4) - 0.1, rot=0.4))
    add(Type(X1, 0.0, [
        dict(text=F.C_NUM_A, dy=CY0_, size=c0s, font="slab", kind="red", align="center", t=t4_hundred - 0.05,
             ph=True, ph_from=L(4)),
        dict(text=F.C_NUM_B, dy=CY1, size=c1s, font="slab", kind="red", align="center", track=0.04,
             t=t4_hundred - 0.05),
        dict(text=F.C_TXT, dy=CY2, size=c2s, font="slab", align="center", track=0.03, t=t4_views),
        dict(text=F.C_SRC, dy=C_TOP + CH2 - 180, size=165.0, font="note", kind="mute", align="center", track=0.04,
             t=t4_views + 0.1),
    ], rot=0.4))
    add(Mark("underline", X1, CY2 + 90, mw(F.C_TXT, c2s, "slab", 0.03) + 60, 0.0, t4_views + 0.25, dur=0.3,
             width=18.0, rgb=PEN, seed=9))
    bC = (X1 - HW, C_TOP, X1 + HW, C_TOP + CH2)
    own_since("C", mark)
    mark = len(film.items)
    clusters["C"] = bC

    # ============================================================ D DOUBTS (line 5)
    D_TOP = bC[3] + 1050.0
    DH = 1180.0
    DG = 200.0
    d_rows = [(F.D_PROFIT, F.D_PROFIT_Q, F.D_PROFIT_SRC, t5_profits, 0.6),
              (F.D_COPY, F.D_COPY_Q, F.D_COPY_SRC, t5_copy, -0.5)]
    for j, (head, q, src, tt, rot) in enumerate(d_rows):
        y0 = D_TOP + j * (DH + DG)
        add(Card(X1 - HW, y0, X1 + HW, y0 + DH, t_in=tt - 0.25, rot=rot))
        hs = min(400.0, fit(head, 2 * HW - 460, "slab", 0.02))
        qs = min(250.0, fit(q, 2 * HW - 460, "note", 0.01))
        add(Type(X1, 0.0, [
            dict(text=head, dy=y0 + 170 + hs * 0.74, size=hs, font="slab", kind="red", align="center", track=0.02,
                 t=tt - 0.05),
            dict(text=q, dy=y0 + 170 + hs * 0.74 + 150 + qs * 0.74, size=qs, font="noteb", align="center", track=0.01,
                 t=tt + 0.1),
            dict(text=src, dy=y0 + DH - 175, size=150.0, font="note", kind="mute", align="center", track=0.04,
                 max_w=2 * HW - 400, t=tt + 0.2),
        ], rot=rot))
    bD = (X1 - HW, D_TOP, X1 + HW, D_TOP + 2 * DH + DG)
    own_since("D", mark)
    mark = len(film.items)
    clusters["D"] = bD

    # ============================================================ E STOCK, THE BIGGEST DEAL (line 6)
    E_TOP = D_TOP
    EH1 = 1700.0
    add(Card(X2 - HW, E_TOP, X2 + HW, E_TOP + EH1, t_in=L(6) - 0.2, rot=-0.5))
    e1s = 720.0
    e2s = 280.0
    EY1 = E_TOP + 170 + e1s * 0.74
    EY2 = EY1 + 140 + e2s * 0.74
    add(Type(X2, 0.0, [
        dict(text=F.E_NUM, dy=EY1, size=e1s, font="slab", kind="red", align="center", t=L(6) - 0.1),
        dict(text=F.E_TXT, dy=EY2, size=e2s, font="slab", align="center", track=0.03, t=t6_stock - 0.05),
    ], rot=-0.5))
    add(Stamp(X2 + 520, E_TOP + EH1 - 230, F.E_STAMP, 175.0, t6_stock, rot=-7.0))
    E2_TOP = E_TOP + EH1 + DG
    EH2 = 1100.0
    add(Card(X2 - HW, E2_TOP, X2 + HW, E2_TOP + EH2, t_in=t6_biggest - 0.25, rot=0.5))
    e3s = min(290.0, fit(F.E_BIG, 2 * HW - 420, "slab", 0.01))
    e4s = min(250.0, fit(F.E_BIG_SUB, 2 * HW - 420, "noteb", 0.03))
    add(Type(X2, 0.0, [
        dict(text=F.E_BIG, dy=E2_TOP + 190 + e3s * 0.74, size=e3s, font="slab", kind="ink", align="center",
             track=0.01, t=t6_biggest - 0.05),
        dict(text=F.E_BIG_SUB, dy=E2_TOP + 190 + e3s * 0.74 + 130 + e4s * 0.74, size=e4s, font="noteb", kind="red",
             align="center", track=0.03, t=t6_biggest + 0.15),
        dict(text=F.E_SRC, dy=E2_TOP + EH2 - 170, size=150.0, font="note", kind="mute", align="center", track=0.04,
             t=t6_biggest + 0.25),
    ], rot=0.5))
    bE = (X2 - HW, E_TOP, X2 + HW, E2_TOP + EH2)
    own_since("E", mark)
    mark = len(film.items)
    clusters["E"] = bE

    # ============================================================ F CRITICS (line 7)
    QH = 1380.0
    F_BOT = E_TOP - 1100.0
    Q2_TOP = F_BOT - QH
    Q1_TOP = Q2_TOP - DG - QH
    LB_H = 760.0
    LB_TOP = Q1_TOP - 200 - LB_H
    ofs = min(520.0, fit(F.F_HEAD, 2000, "board", 0.07))
    add(LetterBoard(X2 - 1150, LB_TOP, X2 + 1150, LB_TOP + LB_H, [
        dict(text=F.F_HEAD, y=LB_TOP + LB_H / 2 + ofs * cb / 2, size=ofs, t=t7_critics - 0.1, red=(len(F.F_HEAD) - 1,
                                                                                                    len(F.F_HEAD))),
    ], fr=60.0, groove=80.0, seed=8, glow=0.7))
    for j, (qlines, src, tt, rot) in enumerate([(F.F_Q1, F.F_Q1_SRC, t7_critics + 0.05, 0.5),
                                                (F.F_Q2, F.F_Q2_SRC, t7_asked + 0.25, -0.6)]):
        y0 = Q1_TOP + j * (QH + DG)
        add(Card(X2 - HW, y0, X2 + HW, y0 + QH, t_in=tt - 0.2, rot=rot))
        qs = min(250.0, min(fit(s, 2 * HW - 460, "slab", 0.01) for s in qlines))
        rows = []
        for i, s in enumerate(qlines):
            rows.append(dict(text=s, dy=y0 + 160 + qs * 0.74 + i * qs * 1.22, size=qs, font="slab", align="center",
                             track=0.01, t=tt))
        rows.append(dict(text=src, dy=y0 + QH - 165, size=150.0, font="note", kind="mute", align="center",
                         track=0.04, max_w=2 * HW - 400, t=tt + 0.1))
        add(Type(X2, 0.0, rows, rot=rot))
    bF = (X2 - HW, LB_TOP, X2 + HW, F_BOT)
    own_since("F", mark)
    mark = len(film.items)
    clusters["F"] = bF

    # ============================================================ J THE LESSON: letterboard 2 (lines 11-12)
    j1s = 520.0
    j2s = min(1000.0, fit(F.J_ROWS[1], 2 * HW - 2 * FR - 500, "board", 0.07))
    j3s = min(520.0, fit(F.J_ROWS[2], 2 * HW - 2 * FR - 360, "board", 0.07))
    JY1 = A_TOP + FR + PADY + 60 + j1s * cb
    JY2 = JY1 + 200 + j2s * cb
    JY3 = JY2 + 220 + j3s * cb
    J_BOT = JY3 + PADY + 60 + FR
    add(LetterBoard(X2 - HW, A_TOP, X2 + HW, J_BOT, [
        dict(text=F.J_ROWS[0], y=JY1, size=j1s, t=L(11) + 0.1),
        dict(text=F.J_ROWS[1], y=JY2, size=j2s, red="all", t=t11_habit - 0.05, ph=F.J_ROWS_PH, ph_red="all",
             ph_from=L(11) + 0.35),
        dict(text=F.J_ROWS[2], y=JY3, size=j3s, t=t11_profits - 0.05),
    ], seed=21))
    K_TOP = J_BOT + 330.0
    kws = min(200.0, fit(F.J_WHEN, 2 * HW - 400, "note", 0.08))
    kls = 215.0
    kps = 400.0
    kvs = min(380.0, fit(F.J_HABIT[1], 2 * HW - 700, "slab", 0.01))
    KYW = K_TOP + 170 + kws * 0.74
    KYPL = KYW + 150 + kls * 0.74
    KYP = KYPL + 110 + kps * 0.74
    KYHL = KYP + 280 + kls * 0.74
    KYH = KYHL + 150 + kvs * 0.74
    KYN = KYH + 230 + 150 * 0.74
    KH = KYN + 170 - K_TOP
    add(Card(X2 - HW, K_TOP, X2 + HW, K_TOP + KH, t_in=L(12) - 0.15, rot=0.4))
    add(Type(X2, 0.0, [
        dict(text=F.J_WHEN, dy=KYW, size=kws, font="noteb", kind="mute", align="center", track=0.08, t=L(12) - 0.05),
        dict(text=F.J_PROFIT[0], dy=KYPL, size=kls, font="slab", kind="mute", align="center", track=0.08, t=L(12)),
        dict(text=F.J_PROFIT[1], dy=KYP, size=kps, font="slab", kind="ink", align="center", track=0.02, t=L(12)),
        dict(text=F.J_HABIT[0], dy=KYHL, size=kls, font="slab", kind="mute", align="center", track=0.08,
             t=L(12) + 0.05),
        dict(text=F.J_HABIT[1], dy=KYH, size=kvs, font="slab", kind="red", align="center", track=0.01,
             t=L(12) + 0.05),
        dict(text=F.J_NOTE, dy=KYN, size=150.0, font="note", kind="mute", align="center", track=0.04,
             max_w=2 * HW - 400, t=t12_profit + 0.1),
    ], rot=0.4))
    hw_ = mw(F.J_HABIT[1], kvs, "slab", 0.01)
    add(Mark("ellipse", X2, KYH - kvs * 0.36, hw_ + 240, kvs * 1.32, t12_habit - 0.05, dur=0.4, width=22.0,
             rgb=PEN, seed=12))
    pw_ = mw(F.J_PROFIT[1], kps, "slab", 0.02)
    add(Mark("strike", X2, KYP - kps * 0.36, pw_ + 160, 50.0, t12_profit - 0.1, dur=0.25, width=26.0, rgb=PEN,
             seed=11))
    bJ = (X2 - HW, A_TOP, X2 + HW, J_BOT)
    bK = (X2 - HW, JY1 - j1s * cb - 150, X2 + HW, K_TOP + KH)
    own_since("J", mark)
    clusters["J"] = (X2 - HW, A_TOP, X2 + HW, K_TOP + KH)

    # ============================================================ props on the counter (no meaning)
    add(Bell(X2 + 900, LB_TOP - 1500, 300.0))
    add(Spike(X2 - 1050, LB_TOP - 1350, 230.0))
    add(Popcorn([(X2 + 300, LB_TOP - 1900), (X2 - 200, LB_TOP - 2250), (X2 + 1200, LB_TOP - 2600),
                 (X1 + HW + 650, B_TOP + 600), (X1 - HW - 300, C_TOP + 900)]))
    add(MarkerProp(X2 - 300, LB_TOP - 2700, 1100.0, 18.0))
    add(MarkerProp(X2 + 1150, LB_TOP - 2900, 1000.0, -38.0, rgb=PEN))
    for k, (rx, ry, rgbk) in enumerate([(X1 + HW + 1500, A_TOP + 900, TRED), (X1 + HW + 1050, A_TOP + 2300, TYEL),
                                        (X2 + HW + 700, C_TOP, TRED)]):
        add(TicketStrip(rx + 400, ry, 2.0, rgbk, TRED_INK if rgbk == TRED else TYEL_INK, roll=True, seed=40 + k))

    # ============================================================ light
    pools = [((b[0] + b[2]) / 2, (b[1] + b[3]) / 2, 2600.0, (b[3] - b[1]) / 2 + 1300.0) for b in clusters.values()]
    pools.append(((X1 + X2) / 2, A_TOP + 1500, 1800.0, 1800.0))
    add(Lamps(pools))

    # ============================================================ camera
    bA0 = (BX0, A_TOP - 60.0, BX1, PY + TH + 140.0)
    lightA = (X1, (A_TOP + A_BOT) / 2)
    frame(0.0, *bA0, rot=-0.10, light=lightA)
    frame(E(1) + 0.05, *sh(bA0, 0.0, 25.0), rot=-0.06, k=1.012, light=lightA)
    frame(max(E(1) + 0.6, t2_sixty - 1.25), *sh(bA0, 0.0, 45.0), rot=-0.04, k=1.02, light=lightA)
    # line 2: down: the last row, the yellow price and the red strips pulled out on 'sixty'
    frame(t2_sixty - 0.15, *sh(bS2, 0.0, -40.0), rot=0.04, light=mid(bS2))
    frame(t2_sixty + 0.7, *bS2, rot=0.06, light=mid(bS2))
    frame(E(2) + 0.2, *sh(bS2, 0.0, 25.0), rot=0.05, k=1.012, light=mid(bS2))
    # line 3-5: down column 1
    frame(L(3) + 0.35, *bB, rot=-0.05, light=mid(bB))
    frame(E(3) + 0.05, *sh(bB, 0.0, 20.0), rot=-0.03, k=1.012, light=mid(bB))
    frame(L(4) + 0.35, *bC, rot=0.04, light=mid(bC))
    frame(E(4) + 0.05, *sh(bC, 0.0, 20.0), rot=0.02, k=1.012, light=mid(bC))
    frame(L(5) + 0.35, *bD, rot=-0.04, light=mid(bD))
    frame(E(5) + 0.1, *sh(bD, 0.0, 20.0), rot=-0.02, k=1.012, light=mid(bD))
    # line 6: whip right; line 7: up
    frame(L(6) + 0.45, *bE, rot=0.05, light=mid(bE))
    frame(E(6) + 0.05, *sh(bE, 0.0, 20.0), rot=0.03, k=1.012, light=mid(bE))
    frame(L(7) + 0.35, *bF, rot=-0.04, light=mid(bF))
    frame(E(7) + 0.6, *sh(bF, 0.0, 20.0), rot=-0.02, k=1.012, light=mid(bF))
    # line 8-10: whip back to the tickets
    frame(L(8) + 0.5, *bS, rot=0.04, light=mid(bS), anchor="top")
    frame(t8_ten + 0.2, *sh(bS, 0.0, 15.0), rot=0.03, k=1.02, light=(SX0 + lot_w, SY0), anchor="top")
    frame(E(8) + 0.1, *sh(bS, 0.0, 25.0), rot=0.02, k=1.02, light=(SX0 + lot_w, SY0), anchor="top")
    frame(L(9) + 0.3, *bS, rot=-0.03, light=mid(bS), anchor="top")
    frame(E(9) + 0.2, *sh(bS, 0.0, 20.0), rot=-0.02, k=1.012, light=mid(bS), anchor="top")
    frame(L(10) + 0.3, *sh(bS, 0.0, 60.0), rot=0.03, light=(ATX, (ys[3] + ATY) / 2), anchor="top")
    frame(E(10) + 0.5, *sh(bS, 0.0, 80.0), rot=0.02, k=1.012, light=(ATX, (ys[3] + ATY) / 2), anchor="top")
    # line 11-12: up-right to letterboard 2 and its card
    frame(L(11) + 0.5, *bJ, rot=-0.05, light=mid(bJ))
    frame(E(11) + 0.1, *sh(bJ, 0.0, 20.0), rot=-0.03, k=1.012, light=mid(bJ))
    frame(L(12) + 0.3, *bK, rot=0.04, light=mid(bK))
    t_go = max(t12_profit + 0.45, E(12) + 0.05)
    frame(t_go, *sh(bK, 0.0, 20.0), rot=0.02, k=1.01, light=mid(bK))
    # line 13: the glide left along the counter, back into frame 0
    t_A = E(13) + 0.25
    wide = (X1 - HW - 300, A_TOP - 400, X2 + HW + 300, PY + TH + 900)
    t_mid = (t_go + t_A) / 2
    frame(t_mid, *wide, rot=0.0, light=mid(wide), strength=0.14, radius=30000.0)
    frame(t_A, *bA0, rot=-0.10, light=lightA)
    # away windows: a cluster fades while the camera is elsewhere
    leave = dict(B=L(4) + 0.1, C=L(5) + 0.1, D=L(6) + 0.15, E=L(7) + 0.1, F=L(8) + 0.15)
    for key, items in owners.items():
        if key in leave:
            for it in items:
                it.away = (leave[key], None)

    def wob(t):
        hx = 7 * math.sin(t * 0.83 + 1.3) + 4 * math.sin(t * 1.71 + 0.2) + 2.5 * math.sin(t * 3.3)
        hy = 6 * math.sin(t * 0.67 + 2.1) + 3.5 * math.sin(t * 1.93 + 1.1) + 2 * math.sin(t * 2.9 + 0.5)
        hr = 0.12 * math.sin(t * 0.51 + 0.4) + 0.05 * math.sin(t * 1.37)
        return hx, hy, hr
    k0 = [k for k in film.cam_keys if k[0] == 0.0][0]
    w0 = wob(0.0)
    n0 = int(math.ceil((dur - 0.5) * 30))
    hold = [m / 30 for m in range(n0, int(math.floor(dur * 30)) + 1)] + [dur]
    assert E(13) - 0.4 < t_A < hold[0] - 0.1, ("no room for the loop", E(13), t_A, hold[0])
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
    film.cue("impact", t2_sixty - 0.02, 0.07)
    film.cue("impact", t9_thirty - 0.02, 0.05)
    auto = [x for x in film.all_cues() if x["type"] == "whoosh" and x["gain"] >= 0.3]
    film.auto_whoosh = False
    starts = [L(i) for i in sorted(doc.seg)]
    ends = [E(i) for i in sorted(doc.seg)]
    for x in auto:
        t_w, g_w = max(0.0, x["t"] - 0.08), round(min(0.34, 0.5 * x["gain"]), 2)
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
    film._sound = dict(pull=[s.t_pull for s in strips], back=[s.t_back for s in strips], sixty=t2_sixty,
                       letters1=(L(11) + 0.15, t11_habit - 0.05, t11_habit + 0.45, t7_critics - 0.1, t2_sixty),
                       reset=t_reset, lots=t9_thirty - 0.35, ten=t8_ten, short=t10_short, t_A=t_A,
                       sections=(L(3), L(6), L(8), L(11)))
    film._clusters = clusters
    film._hits = dict(t0=0.0, l1=E(1) - 0.1, l2=E(2) - 0.05, l3=E(3) - 0.05, l4=E(4) - 0.05, l5=E(5) - 0.05,
                      l6=E(6) - 0.05, l7=E(7) + 0.3, l8=E(8) - 0.05, l9=E(9) - 0.05, l10=E(10) - 0.05,
                      l11=E(11) - 0.05, l12=t_go, glide=t_mid, loop=t_A, end=dur - 0.03)
    film._timing_report = T.report()
    return film
