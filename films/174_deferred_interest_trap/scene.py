"""174: NO INTEREST IF PAID IN FULL? THE DEFERRED INTEREST TRAP.  Vertical Short (1080x1920) on this film's own world,
THE BEAD RUG: a wide oatmeal wool work rug in soft morning light, seen from above, laid out like a maths lesson. On
it: golden glass beads on brass wire in squares of 10 x 10 (1 bead = $1), red glass beads for the interest, birch
trays, white cardstock cards in dark ink, a yellow promo card, a plain store card, red pencil marks, a frosted glass
lid. Type: Lexend (figures, headings, labels), Andika (notes, sources), Gochi Hand (the red pencil). Every figure comes
from facts.py and lands whole on its spoken word (before it, a dashed blank; never a rolling number).

  TRUE SCALE  the TV = 400 gold beads (4 squares); 25 leave each month for 12 months ($300), one full square of 100
              stays; under a frosted lid 65 red beads gather month by month and are uncovered at the deadline:
              100 gold + 65 red = $165. The lesson's rule: 400 small beads gone in 11 handfuls.
  Layout (x right, y down, world px):
      A  HOOK      card: $65 / OF INTEREST / ON A $100 BALANCE?; a tray of 100 gold + 65 red beads   (x X1, top)  1
      B  PROMO     the yellow promo card: NO INTEREST / if PAID IN FULL / IN 12 MONTHS*               (x X1)       2
      C  EXAMPLE   CFPB EXAMPLE, the TV card, the store card, the 25% APR sticker, the month strip,
                   the tray of 400 gold beads, the lidded tray of red beads, $165                      (x X1)       3-8
      F  BANKRATE  card: AVERAGE RETAIL CARD APR / 30.14%, bars to scale                              (x X2, low)  9
      G1 THE TELL  a big 'if' cut from the promo card, circled in red pencil                          (x X2)       10
      G2 THE RULE  $400 / 11 = $36.37 A MONTH, a small tray of 400 beads emptying in 11 handfuls      (x X2)       11
      G3 TRUE 0%   0% INTRO APR FOR 12 MONTHS / OWE $100, NOT $165                                     (x X2, top)  12
Camera: A (frame 0) -> down column 1 through B and C -> whip right to F -> up column 2 through G1, G2, G3 -> a
crane glide back over the rug into A; the last 0.5 s hold it frame by frame (handheld wobble cancelled), so the last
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
BG = (214, 202, 180)               # the rug, under everything
CARDW = (250, 248, 242)
INK = (34, 30, 28)                 # dark ink on cards
MUTE = (112, 102, 90)              # grey notes
RED = (196, 32, 30)                # the interest: red type
PEN = (206, 44, 40)                # red pencil
GREEN = (26, 116, 66)              # the way out
GOLDT = (158, 98, 12)              # deep gold type (the gold beads' labels)
YEL = (252, 212, 58)               # the promo card
YEL_INK = (40, 32, 20)
YEL_MUTE = (150, 116, 40)          # the small 'if' on the promo card
NAVYC = (30, 44, 96)               # the store card
BRASS = (186, 146, 72)
SHADOW = (60, 44, 26)              # warm shadows on the wool
DIM = (96, 78, 58)                 # the spotlight's falloff: warm, not black

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.085, 0.632
LEFT_F, RIGHT_F = 0.068, 0.865
X1, X2 = 0.0, 4900.0
HW = 1700.0                        # half width of a cluster
PITCH = 88.0                       # bead pitch in the big trays (a square of 10 x 10 = 880)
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


# ------------------------------------------------------------------ the ground, the light
def ground(c, res, v):
    c.drawRect(v, paint(BG, 1.0))
    tile_rect(c, tex(res, "rug", 1024), v, BOARD.RUG_TILE, None, pad=2.5 / max(1e-6, res.screen_scale))


class Rug(Item):
    """The floor of the room: one wide hand-woven wool rug (make_board.py)."""
    z = -100

    def __init__(self):
        super().__init__(-5.0, None, None, False)

    def draw(self, c, res, t):
        ground(c, res, res.view)


class Daylight(Item):
    """Morning light from a tall window up and to the left: everything multiplied down a little, lifted back to full
    daylight in a soft wide pool over each cluster (the spotlight then follows the camera)."""
    z = 88

    def __init__(self, pools):
        super().__init__(-5.0, None, None, False)
        self.pools = pools

    def draw(self, c, res, t):
        v = res.view
        lp_ = skia.Paint()
        lp_.setBlendMode(skia.BlendMode.kMultiply)
        c.saveLayer(v, lp_)
        base = (232, 226, 216)
        c.drawRect(v, paint(base, 1.0))
        for (x, y, rx, ry) in self.pools:
            if x + rx * 1.3 < v.left() or x - rx * 1.3 > v.right() or y + ry * 1.3 < v.top() or y - ry * 1.3 > v.bottom():
                continue
            c.save()
            c.translate(x, y)
            c.scale(rx / ry, 1.0)
            p = rad(-ry * 0.12, -ry * 0.16, ry * 1.3, [(255, 253, 248), (253, 250, 244), base], [0.0, 0.55, 1.0])
            p.setBlendMode(skia.BlendMode.kLighten)
            c.drawRect(skia.Rect.MakeLTRB(-ry * 1.4, -ry * 1.4, ry * 1.4, ry * 1.4), p)
            c.restore()
        c.restore()


# ------------------------------------------------------------------ surfaces
def card_fill(c, res, rr, rgb, a):
    r = rr.rect()
    c.drawRRect(rr, paint(rgb, a))
    c.save()
    c.clipRRect(rr, True)
    p = skia.Paint()
    p.setBlendMode(skia.BlendMode.kMultiply)
    p.setAlphaf(a)
    tile_rect(c, tex(res, "card", 1024), r, BOARD.CARD_TILE, p, ox=r.left(), oy=r.top(),
              pad=1.5 / max(1e-6, res.screen_scale))
    e = min(r.width(), r.height())
    c.drawRRect(rr, paint((90, 70, 40), 0.10 * a, stroke=e * 0.025, blur=e * 0.02))
    c.restore()
    c.drawRRect(rr, paint((120, 104, 84), 0.25 * a, stroke=3.0))


def birch_fill(c, res, rr, a, k=1.0):
    r = rr.rect()
    c.drawRRect(rr, paint((226, 204, 166), a))
    c.save()
    c.clipRRect(rr, True)
    p = skia.Paint()
    p.setAlphaf(a)
    if k != 1.0:
        p.setColorFilter(skia.ColorFilters.Blend(col((int(255 * k),) * 3), skia.BlendMode.kModulate))
    tile_rect(c, tex(res, "birch", 1024), r, BOARD.BIRCH_TILE, p, ox=r.left(), oy=r.top(),
              pad=1.5 / max(1e-6, res.screen_scale))
    c.restore()


class Card(It):
    """A card lying on the rug: 'card' (white cardstock), 'yellow' (the promo card), 'plastic' (the store card),
    'scrap' (a torn piece of the promo card). Drops onto the rug at t_in (a short fall: scale and shadow settle).
    edge = a coloured band down the left edge."""
    z = 20

    def __init__(self, x0, y0, x1, y1, kind="card", t_in=-5.0, rot=0.0, r=30.0, edge=None, t_out=None, z=None,
                 sfx=True, sound="pop"):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.y0, self.x1, self.y1 = x0, y0, x1, y1
        self.kind, self.rot, self.r, self.edge, self.sound = kind, rot, r, edge, sound

    def bounds(self, res):
        g = 0.2 * max(self.x1 - self.x0, self.y1 - self.y0)
        return skia.Rect.MakeLTRB(self.x0 - g, self.y0 - g, self.x1 + g, self.y1 + g)

    def cues(self):
        return [(self.sound, self.t_in, 0.12, {})] if self.t_in > 0 else []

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
        rr = rrect(self.x0, self.y0, self.x1, self.y1, self.r)
        lift = (1 - u) * 80
        soft_shadow(c, res, rr.rect(), 0.42 * a, grow=0.05, dx=22 + lift, dy=30 + lift)
        if self.kind == "plastic":
            r = rr.rect()
            c.drawRRect(rr, lin(r.left(), r.top(), r.right(), r.bottom(),
                                [(*shade(NAVYC, 1.25), int(255 * a)), (*NAVYC, int(255 * a)),
                                 (*shade(NAVYC, 0.7), int(255 * a))]))
            c.save()
            c.clipRRect(rr, True)
            sp = lin(r.left(), r.top(), r.right(), r.bottom(), [(255, 255, 255, 0), (255, 255, 255, int(40 * a)),
                                                                (255, 255, 255, 0)], [0.25, 0.42, 0.6])
            c.drawRect(r, sp)
            c.restore()
            c.drawRRect(rr, paint((255, 255, 255), 0.18 * a, stroke=4.0))
        elif self.kind == "yellow":
            card_fill(c, res, rr, YEL, a)
        else:
            card_fill(c, res, rr, CARDW, a)
        if self.edge:
            c.save()
            c.clipRRect(rr, True)
            c.drawRect(skia.Rect.MakeLTRB(self.x0, self.y0, self.x0 + 70, self.y1), paint(self.edge, 0.95 * a))
            c.restore()
        c.restore()


class Tray(It):
    """A birch tray with a raised lip, lit from the upper left (the lip throws a soft shadow inside)."""
    z = 12

    def __init__(self, x0, y0, x1, y1, t_in=-5.0, lip=70.0, t_out=None):
        super().__init__(t_in, t_out, None, True)
        self.x0, self.y0, self.x1, self.y1, self.lip = x0, y0, x1, y1, lip

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.y0 - 300, self.x1 + 300, self.y1 + 300)

    def cues(self):
        return [("drop", self.t_in, 0.14, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.2)
        if a <= 0.01:
            return
        u = 1.0 if self.t_in <= -1.0 else ease_out_cubic(ramp(t, self.t_in, 0.28))
        cx, cy = (self.x0 + self.x1) / 2, (self.y0 + self.y1) / 2
        c.save()
        c.translate(cx, cy)
        s = 1.05 - 0.05 * u
        c.scale(s, s)
        c.translate(-cx, -cy)
        outer = rrect(self.x0, self.y0, self.x1, self.y1, 60)
        soft_shadow(c, res, outer.rect(), 0.55 * a, grow=0.05, dx=34, dy=44)
        birch_fill(c, res, outer, a)
        L = self.lip
        inner = rrect(self.x0 + L, self.y0 + L, self.x1 - L, self.y1 - L, 34)
        birch_fill(c, res, inner, a, 0.93)
        c.save()
        c.clipRRect(inner, True)
        ir = inner.rect()
        c.drawRect(skia.Rect.MakeLTRB(ir.left(), ir.top(), ir.right(), ir.top() + 90),
                   lin(0, ir.top(), 0, ir.top() + 90, [(70, 46, 20, int(90 * a)), (70, 46, 20, 0)]))
        c.drawRect(skia.Rect.MakeLTRB(ir.left(), ir.top(), ir.left() + 90, ir.bottom()),
                   lin(ir.left(), 0, ir.left() + 90, 0, [(70, 46, 20, int(80 * a)), (70, 46, 20, 0)]))
        c.restore()
        c.drawRRect(outer, paint((255, 250, 236), 0.35 * a, stroke=6.0))
        c.drawRRect(inner, paint((120, 86, 44), 0.35 * a, stroke=5.0))
        c.restore()


# ------------------------------------------------------------------ type
KIND = {"ink": INK, "red": RED, "mute": MUTE, "green": GREEN, "gold": GOLDT, "yink": YEL_INK, "ymute": YEL_MUTE,
        "white": (246, 244, 238), "pencil": PEN}


def draw_row(c, res, row, x, y, a, t):
    """One line of type, printed on a card (or written in red pencil: kind 'pencil'). t (lands): before it nothing
    (or ph=True: a dashed blank where the figure goes); never a rolling number. t_off fades a row out."""
    text, size, font = row["text"], row["size"], row.get("font", "lab")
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
    if tl is not None and t < tl + 0.18 and kind != "pencil":           # pressed in: a hair large, settling
        k = 1.0 + 0.05 * (1 - ramp(t, tl, 0.18))
        cy_ = y - size * 0.36
        cx_ = x0 + w / 2
        c.translate(cx_, cy_)
        c.scale(k, k)
        c.translate(-cx_, -cy_)
    rgb = row.get("rgb") or KIND[kind]
    if kind == "pencil" and tl is not None and t < tl + 0.45:           # written left to right
        c.clipRect(skia.Rect.MakeLTRB(x0 - size, y - size * 1.4, x0 + (w + size) * ramp(t, tl, 0.45), y + size))
    if kind == "white":
        dtext(c, res, text, x, y + size * 0.03, size, font, paint((0, 0, 0), 0.35 * aa, blur=max(2.0, size * 0.04)),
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


# ------------------------------------------------------------------ beads
class Beads(It):
    """Glass beads on brass wire, seen from above. beads: rows of (x, y, colour 'gold'|'red', t_in, t_out); a bead
    drops in at t_in (a little large, settling) and lifts off at t_out (rising toward the light, fading). wires:
    (x0, x1, y, t_in) brass wires under each row; frames: (x0, y0, x1, y1, t_in) the thin brass square frames."""
    z = 40

    def __init__(self, beads, d, wires=(), frames=(), t_in=-5.0, sfx=False):
        super().__init__(t_in, None, None, sfx)
        self.b = list(beads)
        self.d = d
        self.wires, self.frames = list(wires), list(frames)
        xs = [b[0] for b in self.b] + [w[0] for w in self.wires] + [w[1] for w in self.wires] + \
            [f[0] for f in self.frames] + [f[2] for f in self.frames]
        ys = [b[1] for b in self.b] + [w[2] for w in self.wires] + [f[1] for f in self.frames] + \
            [f[3] for f in self.frames]
        self.box = (min(xs) - 400, min(ys) - 400, max(xs) + 400, max(ys) + 400)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(*self.box)

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        d = self.d
        for (x0, y0, x1, y1, ti) in self.frames:
            k = a * (1.0 if ti <= -1 else ramp(t, ti, 0.2))
            if k <= 0.01:
                continue
            fr = rrect(x0, y0, x1, y1, 26)
            c.drawRRect(fr.makeOffset(10, 14), paint(SHADOW, 0.25 * k, stroke=10.0, blur=6))
            c.drawRRect(fr, paint(shade(BRASS, 0.8), 0.95 * k, stroke=11.0))
            c.drawRRect(fr, paint(shade(BRASS, 1.3), 0.6 * k, stroke=3.5))
        for (x0, x1, y, ti) in self.wires:
            k = a * (1.0 if ti <= -1 else ramp(t, ti, 0.2))
            if k <= 0.01:
                continue
            c.drawLine(x0 + 6, y + 9, x1 + 6, y + 9, paint(SHADOW, 0.25 * k, stroke=6.0, blur=3))
            c.drawLine(x0, y, x1, y, paint(shade(BRASS, 0.9), 0.95 * k, stroke=6.0))
        sh = tex(res, "shadow", 128)
        gold = tex(res, "bead_gold", 192)
        red = tex(res, "bead_red", 192)
        sp = skia.Paint()
        sp.setColorFilter(skia.ColorFilters.Blend(col(SHADOW), skia.BlendMode.kSrcIn))
        bp = skia.Paint()
        draws = []
        for (x, y, kind, ti, to) in self.b:
            if t < ti:
                continue
            k = a
            s = 1.0
            ox = oy = 0.0
            if ti > -1 and t < ti + 0.14:
                u = ease_out_cubic(ramp(t, ti, 0.14))
                k *= min(1.0, u * 1.6)
                s = 1.35 - 0.35 * u
            if to is not None and t >= to:
                u = ramp(t, to, 0.22)
                if u >= 1:
                    continue
                k *= 1 - u
                s = 1.0 + 0.45 * u
                ox, oy = -60 * u, -110 * u
            if k <= 0.01:
                continue
            draws.append((x + ox, y + oy, s, k, kind))
        for (x, y, s, k, kind) in draws:
            r = d * 0.62 * s
            sp.setAlphaf(0.55 * k)
            c.drawImageRect(sh, skia.Rect.MakeLTRB(x - r + 14 * s, y - r * 0.85 + 20 * s, x + r + 14 * s,
                                                   y + r * 0.85 + 20 * s), SAMPLING, sp)
        for (x, y, s, k, kind) in draws:
            r = d * 0.5 * s
            bp.setAlphaf(k)
            c.drawImageRect(gold if kind == "gold" else red, skia.Rect.MakeLTRB(x - r, y - r, x + r, y + r),
                            SAMPLING, bp)


def square_beads(x0, y0, n, kind, pitch, t_of=None, out_of=None):
    """n beads in reading order in a 10-wide square whose top-left bead centre is (x0, y0). t_of(i) / out_of(i):
    the bead's arrival / departure time (None = always there / stays)."""
    out = []
    for i in range(n):
        r, cc = divmod(i, 10)
        out.append((x0 + cc * pitch, y0 + r * pitch, kind, t_of(i) if t_of else -5.0,
                    out_of(i) if out_of else None))
    return out


def square_wires(x0, y0, pitch, rows=10, t_in=-5.0):
    return [(x0 - pitch * 0.62, x0 + 9 * pitch + pitch * 0.62, y0 + r * pitch, t_in) for r in range(rows)]


def square_frame(x0, y0, pitch, t_in=-5.0):
    m = pitch * 0.72
    return (x0 - m, y0 - m, x0 + 9 * pitch + m, y0 + 9 * pitch + m, t_in)


class Lid(It):
    """A frosted glass lid with a turned wooden knob over a small tray: what is under it shows only as soft colour.
    It lifts off at t_lift (up and away to the upper left, fading)."""
    z = 46

    def __init__(self, x0, y0, x1, y1, t_lift, t_in=-5.0):
        super().__init__(t_in, None, None, True)
        self.x0, self.y0, self.x1, self.y1, self.t_lift = x0, y0, x1, y1, t_lift

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 1600, self.y0 - 1600, self.x1 + 600, self.y1 + 600)

    def visible(self, t):
        return t < self.t_lift + 0.6 and super().visible(t)

    def cues(self):
        return [("slide", self.t_lift - 0.02, 0.22, {})]

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.2)
        u = ease_in_out(ramp(t, self.t_lift, 0.5))
        a *= 1 - ramp(t, self.t_lift + 0.15, 0.4)
        if a <= 0.01:
            return
        dx, dy = -900 * u, -1100 * u
        s = 1.0 + 0.12 * u
        cx, cy = (self.x0 + self.x1) / 2, (self.y0 + self.y1) / 2
        c.save()
        c.translate(cx + dx, cy + dy)
        c.rotate(-8 * u)
        c.scale(s, s)
        c.translate(-cx, -cy)
        rr = rrect(self.x0, self.y0, self.x1, self.y1, 48)
        soft_shadow(c, res, rr.rect(), 0.25 * a * (1 - u), grow=0.04, dx=26 + 300 * u, dy=34 + 360 * u)
        try:
            flt = skia.ImageFilters.Blur(26.0 * res.screen_scale * 4, 26.0 * res.screen_scale * 4)
            lp = skia.Paint()
            rec = skia.Canvas.SaveLayerRec(rr.rect(), lp, flt, 0)
            c.save()
            c.clipRRect(rr, True)
            c.saveLayer(rec)
            c.restore()
            c.restore()
        except Exception:                                              # no backdrop filter: frost alone
            pass
        c.drawRRect(rr, paint((246, 244, 240), 0.62 * a))
        c.save()
        c.clipRRect(rr, True)
        p = skia.Paint()
        p.setAlphaf(0.55 * a)
        r = rr.rect()
        tile_rect(c, tex(res, "frost", 512), r, BOARD.FROST_TILE, p, ox=r.left(), oy=r.top(),
                  pad=1.5 / max(1e-6, res.screen_scale))
        c.drawRect(r, lin(r.left(), r.top(), r.right(), r.bottom(), [(255, 255, 255, int(70 * a)),
                                                                     (255, 255, 255, 0), (255, 255, 255, int(30 * a))],
                          [0.0, 0.5, 1.0]))
        c.restore()
        c.drawRRect(rr, paint((255, 255, 255), 0.85 * a, stroke=10.0))
        c.drawRRect(rr.makeOffset(0, 0), paint((150, 150, 150), 0.35 * a, stroke=3.0))
        # the knob
        kx, ky = cx, cy
        c.drawCircle(kx + 26, ky + 36, 150, paint(SHADOW, 0.35 * a, blur=26))
        c.drawCircle(kx, ky, 140, rad(kx - 50, ky - 60, 200, [(236, 210, 166, int(255 * a)), (168, 122, 66, int(255 * a))]))
        c.drawCircle(kx, ky, 140, paint((110, 74, 34), 0.5 * a, stroke=6.0))
        c.drawCircle(kx - 40, ky - 46, 34, paint((255, 248, 230), 0.6 * a, blur=10))
        c.restore()


# ------------------------------------------------------------------ small things on the rug
class TVPic(It):
    """A plain TV drawn on the picture card: a dark screen with a soft reflection, a thin bezel, a low stand."""
    z = 30

    def __init__(self, x, y, w, t_in=-5.0):
        super().__init__(t_in, None, None, False)
        self.x, self.y, self.w = x, y, w

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.w, self.w * 2, self.w * 2)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.2)
        if a <= 0.01:
            return
        w = self.w
        h = w * 0.58
        x0, y0 = self.x - w / 2, self.y - h / 2
        scr = rrect(x0, y0, x0 + w, y0 + h, 22)
        c.drawRRect(scr.makeOffset(10, 16), paint(SHADOW, 0.25 * a, blur=16))
        c.drawRRect(scr, paint((28, 28, 32), a))
        inner = rrect(x0 + 26, y0 + 26, x0 + w - 26, y0 + h - 26, 10)
        r = inner.rect()
        c.drawRRect(inner, lin(r.left(), r.top(), r.right(), r.bottom(), [(70, 78, 92, int(255 * a)),
                                                                          (36, 40, 50, int(255 * a))]))
        c.save()
        c.clipRRect(inner, True)
        path = skia.Path()
        path.moveTo(r.left() + r.width() * 0.52, r.top())
        path.lineTo(r.left() + r.width() * 0.78, r.top())
        path.lineTo(r.left() + r.width() * 0.40, r.bottom())
        path.lineTo(r.left() + r.width() * 0.14, r.bottom())
        path.close()
        c.drawPath(path, paint((255, 255, 255), 0.09 * a))
        c.restore()
        sx = self.x
        c.drawRect(skia.Rect.MakeLTRB(sx - 26, y0 + h, sx + 26, y0 + h + 70), paint((44, 44, 48), a))
        c.drawRRect(rrect(sx - w * 0.22, y0 + h + 62, sx + w * 0.22, y0 + h + 92, 14), paint((44, 44, 48), a))


class Chip(It):
    """The store card's chip and the grey rows where a card number would be (no digits, no logo)."""
    z = 31

    def __init__(self, x0, y0, w, h, rot, t_in=-5.0):
        super().__init__(t_in, None, None, False)
        self.x0, self.y0, self.w, self.h, self.rot = x0, y0, w, h, rot

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x0 - 300, self.y0 - 300, self.w + 600, self.h + 600)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.18)
        if a <= 0.01:
            return
        u = 1.0 if self.t_in <= -1.0 else ease_out_cubic(ramp(t, self.t_in, 0.26))
        cx, cy = self.x0 + self.w / 2, self.y0 + self.h / 2
        c.save()
        c.translate(cx, cy)
        c.rotate(self.rot)
        s = 1.06 - 0.06 * u
        c.scale(s, s)
        c.translate(-cx, -cy)
        w, h = self.w, self.h
        chx, chy = self.x0 + w * 0.10, self.y0 + h * 0.36
        cw, chh = w * 0.15, h * 0.22
        chip = rrect(chx, chy, chx + cw, chy + chh, 16)
        c.drawRRect(chip, lin(chx, chy, chx + cw, chy + chh, [(240, 214, 140, int(255 * a)), (180, 140, 70, int(255 * a))]))
        lp = paint((120, 90, 40), 0.7 * a, stroke=3.0)
        c.drawLine(chx + cw * 0.5, chy, chx + cw * 0.5, chy + chh, lp)
        c.drawLine(chx, chy + chh * 0.5, chx + cw, chy + chh * 0.5, lp)
        for k in range(4):
            gx = self.x0 + w * 0.10 + k * w * 0.2
            c.drawRRect(rrect(gx, self.y0 + h * 0.70, gx + w * 0.15, self.y0 + h * 0.76, 10),
                        paint((210, 214, 230), 0.45 * a))
        c.restore()


class Sticker(It):
    """A round price-gun style sticker, red ring on white, that slaps onto the card at t (lands a little large)."""
    z = 60

    def __init__(self, x, y, r, t, rot=-8.0):
        super().__init__(t, None, None, True)
        self.x, self.y, self.r, self.rot = x, y, r, rot

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.r * 2, self.y - self.r * 2, self.r * 4, self.r * 4)

    def cues(self):
        return [("stamp", self.t_in - 0.01, 0.12, {})]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.05)
        if a <= 0.01:
            return
        u = ease_out_cubic(ramp(t, self.t_in, 0.16))
        s = 1.35 - 0.35 * u
        c.save()
        c.translate(self.x, self.y)
        c.rotate(self.rot)
        c.scale(s, s)
        r = self.r
        c.drawCircle(14, 20, r, paint(SHADOW, 0.35 * a, blur=18))
        c.drawCircle(0, 0, r, paint((252, 250, 246), a))
        c.drawCircle(0, 0, r * 0.93, paint(RED, a, stroke=r * 0.09))
        c.drawCircle(0, 0, r, paint((150, 140, 130), 0.3 * a, stroke=3.0))
        c.restore()


class Pencil(It):
    """A red pencil mark drawn on in dur: 'ellipse' (around a word), 'underline', 'tick' (a check mark), 'line'.
    A little uneven, with the soft grain of a coloured pencil."""
    z = 75

    def __init__(self, kind, x, y, w, h, t_in, dur=0.4, width=22.0, rgb=PEN, seed=1, sfx=True):
        super().__init__(t_in, None, None, sfx)
        self.kind, self.x, self.y, self.w, self.h, self.dur, self.width, self.rgb = kind, x, y, w, h, dur, width, rgb
        rng = np.random.default_rng(seed)
        n = 48
        if kind == "ellipse":
            a0 = rng.uniform(-2.4, -2.0)
            ts = np.linspace(0, 1, n)
            ang = a0 + ts * (2 * math.pi + 0.55)
            rr_ = 1 + 0.04 * np.sin(ts * 9 + rng.uniform(0, 6)) + 0.05 * ts
            self.pts = [(x + w / 2 * rr_[k] * math.cos(ang[k]), y + h / 2 * rr_[k] * math.sin(ang[k])) for k in range(n)]
        elif kind == "tick":
            self.pts = [(x - w * 0.5, y - h * 0.05), (x - w * 0.2, y + h * 0.4), (x + w * 0.5, y - h * 0.5)]
        else:
            ts = np.linspace(0, 1, n)
            self.pts = [(x - w / 2 + w * f_, y + 10 * math.sin(f_ * 6.3 + 0.4) - 14 * f_ + (h * f_ if kind == "line" else 0))
                        for f_ in ts]

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h - 300, self.w * 2, self.h * 2 + 600)

    def cues(self):
        return [("pencil", self.t_in, 0.22, {"dur": self.dur})]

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
        p = paint(self.rgb, 0.88 * a, stroke=self.width)
        p.setStrokeCap(skia.Paint.kRound_Cap)
        p.setStrokeJoin(skia.Paint.kRound_Join)
        c.drawPath(path, p)
        p2 = paint((255, 255, 255), 0.18 * a, stroke=self.width * 0.35)
        p2.setPathEffect(skia.DashPathEffect.Make([self.width * 0.6, self.width * 0.9], 0.0))
        c.drawPath(path, p2)


class Stamp(It):
    """A red rubber stamp: text in a rounded box, pressed at t (lands a little large), slightly uneven ink."""
    z = 74

    def __init__(self, x, y, text, size, t, rot=-6.0, rgb=RED):
        super().__init__(t, None, None, True)
        self.x, self.y, self.text, self.size, self.rot, self.rgb = x, y, text, size, rot, rgb

    def bounds(self, res):
        w = mw(self.text, self.size, "fig", 0.06) + self.size * 2
        return skia.Rect.MakeXYWH(self.x - w, self.y - self.size * 2, w * 2, self.size * 4)

    def cues(self):
        return [("stamp", self.t_in - 0.01, 0.18, {})]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.04)
        if a <= 0.01:
            return
        u = ease_out_cubic(ramp(t, self.t_in, 0.14))
        s = 1.25 - 0.25 * u
        sz = self.size
        w = mw(self.text, sz, "fig", 0.06)
        c.save()
        c.translate(self.x, self.y)
        c.rotate(self.rot)
        c.scale(s, s)
        box = rrect(-w / 2 - sz * 0.4, -sz * 0.95, w / 2 + sz * 0.4, sz * 0.45, sz * 0.18)
        c.drawRRect(box, paint(self.rgb, 0.86 * a, stroke=sz * 0.10))
        dtext(c, res, self.text, 0, sz * 0.10, sz, "fig", paint(self.rgb, 0.88 * a), 0.06, "center")
        c.restore()


class MonthStrip(It):
    """A strip of n month boxes with their numbers; box k gets a pencil tick at ticks[k] (sounded by make_score)."""
    z = 32

    def __init__(self, x0, y0, x1, h, n, ticks, t_in=-5.0, rgb=PEN, size=None):
        super().__init__(t_in, None, None, True)
        self.x0, self.y0, self.x1, self.h, self.n, self.ticks, self.rgb = x0, y0, x1, h, n, ticks, rgb
        self.size = size or h * 0.42

    def box(self, k):
        bw = (self.x1 - self.x0) / self.n
        return self.x0 + k * bw, self.y0, self.x0 + (k + 1) * bw, self.y0 + self.h

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, self.y0 - 300, self.x1 + 200, self.y0 + self.h + 300)

    def cues(self):
        return [("pop", self.t_in, 0.1, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.2)
        if a <= 0.01:
            return
        for k in range(self.n):
            x0, y0, x1, y1 = self.box(k)
            ta = self.t_in + 0.03 * k if self.t_in > -1 else -5.0
            kk = a * (1.0 if ta <= -1 else ramp(t, ta, 0.12))
            if kk <= 0.01:
                continue
            rr = rrect(x0 + 10, y0, x1 - 10, y1, 18)
            c.drawRRect(rr.makeOffset(8, 12), paint(SHADOW, 0.22 * kk, blur=8))
            card_fill(c, res, rr, CARDW, kk)
            dtext(c, res, str(k + 1), (x0 + x1) / 2, y0 + self.h * 0.5 + self.size * 0.36, self.size, "note",
                  paint(MUTE, kk), 0.0, "center")
            tk = self.ticks[k] if k < len(self.ticks) else None
            if tk is not None and t >= tk:
                u = ramp(t, tk, 0.12)
                bw = x1 - x0
                pts = [(x0 + bw * 0.22, y0 + self.h * 0.52), (x0 + bw * 0.42, y0 + self.h * 0.78),
                       (x0 + bw * 0.80, y0 + self.h * 0.20)]
                path = skia.Path()
                path.moveTo(*pts[0])
                if u < 0.4:
                    f_ = u / 0.4
                    path.lineTo(pts[0][0] + (pts[1][0] - pts[0][0]) * f_, pts[0][1] + (pts[1][1] - pts[0][1]) * f_)
                else:
                    path.lineTo(*pts[1])
                    f_ = (u - 0.4) / 0.6
                    path.lineTo(pts[1][0] + (pts[2][0] - pts[1][0]) * f_, pts[1][1] + (pts[2][1] - pts[1][1]) * f_)
                p = paint(self.rgb, 0.9 * kk, stroke=self.h * 0.07)
                p.setStrokeCap(skia.Paint.kRound_Cap)
                p.setStrokeJoin(skia.Paint.kRound_Join)
                c.drawPath(path, p)


class RateBars(It):
    """Bars to one scale (0 to vmax %): each grows from the left at its t; its value appears at the bar's end only
    when it has landed (never a rolling figure). bars: dict(label, value, t, rgb, text)."""
    z = 35

    def __init__(self, x0, y0, w, bars, vmax, bar_h=230.0, gap=330.0, label_size=150.0, value_size=230.0, t_in=-5.0):
        super().__init__(t_in, None, None, False)
        self.x0, self.y0, self.w, self.bars, self.vmax = x0, y0, w, bars, vmax
        self.bar_h, self.gap, self.ls, self.vs = bar_h, gap, label_size, value_size

    def row_y(self, i):
        return self.y0 + i * (self.bar_h + self.gap + self.ls * 1.2) + self.ls * 1.2

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.y0 - 300, self.x0 + self.w + 1400,
                                  self.row_y(len(self.bars)) + 300)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.2)
        if a <= 0.01:
            return
        for i, b in enumerate(self.bars):
            y = self.row_y(i)
            dtext(c, res, b["label"], self.x0, y - self.ls * 0.35, self.ls, "note", paint(MUTE, a), 0.02)
            track = rrect(self.x0, y, self.x0 + self.w, y + self.bar_h, self.bar_h / 2)
            c.drawRRect(track, paint((230, 224, 212), 0.9 * a))
            c.drawRRect(track, paint((170, 156, 136), 0.4 * a, stroke=3.0))
            u = ease_out_cubic(ramp(t, b["t"] - 0.45, 0.45))
            if u <= 0:
                continue
            ww = self.w * float(b["value"]) / self.vmax * u
            bar = rrect(self.x0, y, self.x0 + max(self.bar_h, ww), y + self.bar_h, self.bar_h / 2)
            c.drawRRect(bar.makeOffset(8, 12), paint(SHADOW, 0.25 * a, blur=10))
            c.drawRRect(bar, lin(0, y, 0, y + self.bar_h, [(*shade(b["rgb"], 1.15), int(255 * a)),
                                                           (*shade(b["rgb"], 0.85), int(255 * a))]))
            if t >= b["t"]:
                k = ease_out_cubic(ramp(t, b["t"], 0.1))
                dtext(c, res, b["text"], self.x0 + ww + 60, y + self.bar_h * 0.5 + self.vs * 0.36, self.vs, "fig",
                      paint(b.get("vrgb", b["rgb"]), a * k), 0.0)


class PencilProp(It):
    """A red coloured pencil lying on the rug: a hexagonal lacquered body (facets as light bands), a sharpened cone of
    bare cedar, the red lead; a gold-foil stripe near the end."""
    z = 26

    def __init__(self, x, y, length, ang, t_in=-5.0, rgb=PEN):
        super().__init__(t_in, None, None, False)
        self.x, self.y, self.L, self.ang, self.rgb = x, y, length, ang, rgb

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.L, self.y - self.L, self.L * 2, self.L * 2)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.2)
        if a <= 0.01:
            return
        L, w = self.L, self.L * 0.075
        c.save()
        c.translate(self.x, self.y)
        c.rotate(self.ang)
        c.drawRRect(rrect(-L / 2 + 30, -w / 2 + 40, L / 2 + 30, w / 2 + 40, w / 2), paint(SHADOW, 0.30 * a, blur=w * 0.5))
        body = skia.Rect.MakeLTRB(-L / 2, -w / 2, L / 2 - L * 0.16, w / 2)
        c.drawRect(body, lin(0, -w / 2, 0, w / 2, [(*shade(self.rgb, 1.25), int(255 * a)), (*self.rgb, int(255 * a)),
                                                  (*shade(self.rgb, 0.75), int(255 * a)), (*shade(self.rgb, 0.55), int(255 * a))],
                             [0.0, 0.35, 0.66, 1.0]))
        for fy in (-w / 6, w / 6):
            c.drawLine(-L / 2, fy, L / 2 - L * 0.16, fy, paint((0, 0, 0), 0.12 * a, stroke=3.0))
        c.drawRect(skia.Rect.MakeLTRB(-L / 2 + L * 0.05, -w / 2, -L / 2 + L * 0.075, w / 2),
                   lin(0, -w / 2, 0, w / 2, [(250, 226, 150, int(255 * a)), (176, 132, 56, int(255 * a))]))
        cone = skia.Path()
        x0 = L / 2 - L * 0.16
        cone.moveTo(x0, -w / 2)
        cone.lineTo(L / 2 - L * 0.035, -w * 0.12)
        cone.lineTo(L / 2 - L * 0.035, w * 0.12)
        cone.lineTo(x0, w / 2)
        cone.close()
        c.drawPath(cone, lin(0, -w / 2, 0, w / 2, [(236, 204, 160, int(255 * a)), (196, 150, 100, int(255 * a))]))
        tip = skia.Path()
        tip.moveTo(L / 2 - L * 0.035, -w * 0.12)
        tip.lineTo(L / 2, 0)
        tip.lineTo(L / 2 - L * 0.035, w * 0.12)
        tip.close()
        c.drawPath(tip, paint(shade(self.rgb, 0.85), a))
        c.restore()


# ------------------------------------------------------------------ the frame's own bands
class Band(Item):
    """Bottom: from y down, the plain rug (opaque: nothing behind the captions), a little shaded. Top: a faint shade
    (the player's icons)."""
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
            c.drawRect(r, lin(0, y0, 0, Hh, [(150, 132, 108, 40), (120, 104, 84, 80), (90, 76, 60, 120)],
                              [0.0, 0.4, 1.0]))
        else:
            c.drawRect(r, lin(0, 0, 0, y0, [(60, 48, 34, 70), (60, 48, 34, 20)]))
        mk = lin(0, y0, 0, y1, [(0, 0, 0, 0), (0, 0, 0, 255)])
        mk.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(skia.Rect.MakeLTRB(0, min(y0, y1), W, max(y0, y1)), mk)
        c.restore()
        c.restore()


class Disclaimer(Item):
    """The fixed lines just under the scene, all film long, in dark ink on the rug."""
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
            dtext(c, res, s, x, y, fs, "note", paint((255, 250, 240), 0.55, blur=fs * 0.2), 0.03, "center")
            dtext(c, res, s, x, y, fs, "note", paint((52, 44, 36), 0.96), 0.03, "center")
        c.restore()


# ------------------------------------------------------------------ the film
def build_film(doc):
    global DUR
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    DUR = dur
    BOARD.make()
    look = dict(board="studio.png", bg=BG, grade=(1.02, 1.0, 0.975), grain=0.012, glow=0.04, vignette=0.24,
                curve=0.10, dim=DIM)
    film = Film(dur, fps=30, look=look)
    kit.use_look("studio")
    film.fade_in, film.fade_out = 0.0, 0.0                       # the last frame IS the first frame
    film.room_tone = []
    add = film.add
    film._frames = []

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.22, zmax=1.6, radius=None, anchor="center"):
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
    t1_sixty, t1_bal = W(1, "Sixty"), W(1, "balance")
    t2_catch, t2_if, t2_full = W(2, "catch"), W(2, "if"), W(2, "full")
    t3_cfpb, t3_four, t3_tv, t3_store = W(3, "CFPB"), W(3, "four"), W(3, "TV"), W(3, "store")
    t4_twelve, t4_25 = W(4, "twelve"), W(4, "twenty")
    t5_25, t5_month, t5_300 = W(5, "twenty"), W(5, "month"), W(5, "three")
    t6_dead, t6_100 = W(6, "deadline"), W(6, "one")
    t7_adds, t7_tracked, t7_since = W(7, "adds"), W(7, "tracked"), W(7, "since")
    t8_65, t8_owe, t8_165 = W(8, "sixty"), W(8, "owe"), W(8, "one")
    t9_br, t9_retail, t9_avg, t9_30 = W(9, "Bankrate"), W(9, "retail"), W(9, "averaged"), W(9, "thirty")
    t10_tell, t10_if = W(10, "tell"), W(10, "if")
    t11_div, t11_month, t11_pay = W(11, "Divide"), W(11, "month"), W(11, "pay")
    t12_true, t12_zero, t12_offer, t12_costs = W(12, "true"), W(12, "zero"), W(12, "offer"), W(12, "costs")

    board = Rug()
    film.items[film.items.index(film.board)] = board
    film.board = board
    clusters = {}
    owners = {}

    def own(key, item):
        owners.setdefault(key, []).append(item)
        return item

    def own_since(key, mark):
        done = {id(i) for v in owners.values() for i in v}
        for it in film.items[mark:]:
            if isinstance(it, It) and id(it) not in done:
                owners.setdefault(key, []).append(it)
    film._beads_in, film._beads_out, film._red_in = [], [], []          # bead sounds for make_score.py

    # ============================================================ A HOOK (frame 0; line 1; the loop)
    mark = len(film.items)
    A_TOP = -4700.0
    AX0, AX1 = X1 - HW, X1 + HW
    PAD = 190.0
    num_size = min(1300.0, fit(F.A_NUM, 2300, "figx"))
    txt_size = min(400.0, fit(F.A_TXT, 2 * HW - 2 * PAD, "fig", 0.02))
    on_size = min(290.0, fit(F.A_ON, 2 * HW - 2 * PAD, "fig", 0.01))
    NY = A_TOP + PAD + num_size * 0.70
    TY = NY + 150.0 + txt_size * 0.70
    OY = TY + 130.0 + on_size * 0.70
    A_CARD_BOT = OY + PAD
    add(Card(AX0, A_TOP, AX1, A_CARD_BOT, "card", rot=-0.4))
    add(Type(X1, 0.0, [
        dict(text=F.A_NUM, dy=NY, size=num_size, font="figx", kind="red", align="center"),
        dict(text=F.A_TXT, dy=TY, size=txt_size, font="fig", align="center", track=0.02),
        dict(text=F.A_ON, dy=OY, size=on_size, font="fig", align="center", track=0.01),
    ], w=3400.0, rot=-0.4))
    # the tray of 100 gold + 65 red beads, true scale
    AT0 = A_CARD_BOT + 170.0
    ap = 92.0
    a_gx = AX0 + 330.0
    a_rx = a_gx + 10 * ap + 420.0
    a_by = AT0 + 300.0
    AT1 = a_by + 9 * ap + 300.0
    add(Tray(AX0 + 40, AT0, AX1 - 40, AT1, lip=60.0))
    a_beads = square_beads(a_gx, a_by, F.LEFT_BEADS, "gold", ap) + square_beads(a_rx, a_by, F.RED_BEADS, "red", ap)
    add(Beads(a_beads, ap * 0.9, square_wires(a_gx, a_by, ap) + square_wires(a_rx, a_by, ap, rows=7),
              [square_frame(a_gx, a_by, ap), square_frame(a_rx, a_by, ap)]))
    al_size = min(240.0, fit(F.A_RED, 1280.0, "lab", 0.02))
    ALY = AT1 + 80.0 + al_size * 0.72
    add(Type(0.0, 0.0, [
        dict(text=F.A_GOLD, dx=a_gx + 4.5 * ap, dy=ALY, size=al_size, font="lab", kind="gold", align="center",
             track=0.02),
        dict(text=F.A_RED, dx=a_rx + 4.5 * ap, dy=ALY, size=al_size, font="lab", kind="red", align="center",
             track=0.02),
    ], w=3400.0))
    ak_size = 150.0
    AKY = ALY + 90.0 + ak_size * 0.72
    add(Type(X1, 0.0, [dict(text=f"{F.A_KEY}{F.DOT}{F.A_SRC}", dy=AKY, size=ak_size, font="note", kind="mute",
                            align="center", track=0.04)], w=3400.0))
    A_BOT = AKY + 40.0
    bA = (AX0, A_TOP, AX1, A_BOT)
    own_since("A", mark)
    mark = len(film.items)
    clusters["A"] = bA

    # ============================================================ B PROMO (line 2)
    B_TOP = A_BOT + 1250.0
    BX0, BX1 = X1 - 1550.0, X1 + 1550.0
    BPAD = 200.0
    ni_size = min(560.0, fit(F.B_PROMO[0], BX1 - BX0 - 2 * BPAD, "figx", 0.01))
    pf_size = min(330.0, fit(F.B_PROMO[2], (BX1 - BX0 - 2 * BPAD) * 0.74, "fig", 0.02))
    if_size = pf_size * 0.62
    mo_size = pf_size
    NIY = B_TOP + BPAD + ni_size * 0.70
    PFY = NIY + 170.0 + pf_size * 0.70
    MOY = PFY + 120.0 + mo_size * 0.70
    w_if = mw(F.B_PROMO[1], if_size, "noter")
    w_pf = mw(F.B_PROMO[2], pf_size, "fig", 0.02)
    gap_if = if_size * 0.45
    line_w = w_if + gap_if + w_pf
    lx0 = X1 - line_w / 2
    FINE_Y = MOY + 170.0
    B_CARD_BOT = FINE_Y + 3 * 70.0 + BPAD - 40.0
    add(Card(BX0, B_TOP, BX1, B_CARD_BOT, "yellow", rot=0.6))
    add(Type(X1, 0.0, [
        dict(text=F.B_PROMO[0], dy=NIY, size=ni_size, font="figx", kind="yink", align="center", track=0.01),
        dict(text=F.B_PROMO[1], dx=lx0 - X1, dy=PFY, size=if_size, font="noter", kind="ymute", align="left"),
        dict(text=F.B_PROMO[2], dx=lx0 + w_if + gap_if - X1, dy=PFY, size=pf_size, font="fig", kind="yink",
             align="left", track=0.02),
        dict(text=F.B_PROMO_SUB, dy=MOY, size=mo_size, font="fig", kind="yink", align="center", track=0.02),
    ], w=3400.0, rot=0.6))

    class Fine(It):
        """The promo card's fine print: an asterisk and grey rows (never filler words)."""
        z = 69

        def bounds(self, res):
            return skia.Rect.MakeLTRB(BX0, FINE_Y - 200, BX1, FINE_Y + 400)

        def draw(self, c, res, t):
            a = self.fade(t)
            if a <= 0.01:
                return
            c.save()
            c.translate(X1, FINE_Y)
            c.rotate(0.6)
            c.translate(-X1, -FINE_Y)
            x0 = BX0 + BPAD
            dtext(c, res, "*", x0, FINE_Y + 70, 120, "fig", paint(YEL_MUTE, 0.9 * a), 0.0)
            for k, frac in enumerate((0.92, 0.97, 0.58)):
                y = FINE_Y + k * 70.0
                c.drawRRect(rrect(x0 + 90, y, x0 + 90 + (BX1 - BX0 - 2 * BPAD - 90) * frac, y + 26, 13),
                            paint(YEL_MUTE, 0.55 * a))
            c.restore()
    add(Fine(-5.0, None, None, False))
    if_cx = lx0 + w_if / 2
    add(Pencil("underline", if_cx, PFY + 50.0, w_if + 80.0, 0.0, t2_if - 0.02, dur=0.28, width=18.0, seed=3))
    B_BOT = B_CARD_BOT
    bB = (BX0 - 150, B_TOP - 60, BX1 + 150, B_BOT + 60)
    own_since("B", mark)
    mark = len(film.items)
    clusters["B"] = bB

    # ============================================================ C EXAMPLE + THE TRAY (lines 3-8)
    C_TOP = B_BOT + 1300.0
    CX0, CX1 = X1 - HW, X1 + HW
    ch_size = min(300.0, fit(F.C_HEAD, 2 * HW, "fig", 0.04))
    cs_size = min(120.0, fit(F.C_SRC, 2 * HW, "note", 0.03))
    CHY = C_TOP + ch_size * 0.70
    CSY = CHY + 60.0 + cs_size * 0.9
    own("C1", add(Type(X1, 0.0, [
        dict(text=F.C_HEAD, dy=CHY, size=ch_size, font="fig", align="center", track=0.04, t=t3_cfpb - 0.05),
        dict(text=F.C_SRC, dy=CSY, size=cs_size, font="note", kind="mute", align="center", track=0.03,
             t=t3_cfpb + 0.1),
    ], w=3400.0)))
    # the TV picture card (left) and the store card (right)
    CR0 = CSY + 200.0
    TVX0, TVX1 = CX0, CX0 + 1850.0
    TV_H = 1500.0
    own("C1", add(Card(TVX0, CR0, TVX1, CR0 + TV_H, "card", t_in=L(3) + 0.12, rot=-1.0)))
    tvw = 1300.0
    tv_cx = (TVX0 + TVX1) / 2
    own("C1", add(TVPic(tv_cx, CR0 + 140 + tvw * 0.29, tvw, t_in=L(3) + 0.12)))
    tvl_size = min(330.0, fit(F.C_TV, TVX1 - TVX0 - 300, "fig", 0.02))
    TVLY = CR0 + TV_H - 170.0
    own("C1", add(Type(tv_cx, 0.0, [dict(text=F.C_TV, dy=TVLY, size=tvl_size, font="fig", align="center",
                                         track=0.02, t=t3_four, ph=True)], w=1800.0, rot=-1.0)))
    SCX0, SCX1 = TVX1 + 200.0, CX1
    SC_W = SCX1 - SCX0
    SC_H = SC_W / 1.586
    SCY0 = CR0 + 160.0
    own("C1", add(Card(SCX0, SCY0, SCX1, SCY0 + SC_H, "plastic", t_in=t3_store - 0.1, rot=3.0, r=46.0)))
    own("C1", add(Chip(SCX0, SCY0, SC_W, SC_H, 3.0, t_in=t3_store - 0.1)))
    sc_size = min(150.0, fit(F.C_CARD, SC_W * 0.8, "lab", 0.06))
    own("C1", add(Type((SCX0 + SCX1) / 2, 0.0, [dict(text=F.C_CARD, dx=-SC_W * 0.40, dy=SCY0 + SC_H * 0.24, size=sc_size,
                                           font="lab", kind="white", track=0.06, t=t3_store)], w=1600.0, rot=3.0,
                                      t_in=t3_store - 0.1)))
    stk_r = 330.0
    stk_x, stk_y = SCX0 + SC_W * 0.58, SCY0 + SC_H + 240.0
    own("C1", add(Sticker(stk_x, stk_y, stk_r, t4_25 - 0.03)))
    apr_size = min(330.0, fit(F.C_APR, stk_r * 1.35, "figx"))
    own("C1", add(Type(stk_x, 0.0, [
        dict(text=F.C_APR, dy=stk_y + apr_size * 0.20, size=apr_size, font="figx", kind="red", align="center",
             t=t4_25),
        dict(text=F.C_APR_TXT, dy=stk_y + apr_size * 0.20 + 150, size=120, font="lab", kind="red", align="center",
             track=0.08, t=t4_25),
    ], w=900.0, z=62)))
    # the month strip: 12 boxes; a pencil tick each month
    MS0 = CR0 + TV_H + 380.0
    MS_H = 330.0
    pay_t0 = t5_25 + 0.25
    pay_t1 = t5_300 - 0.08
    month_t = [pay_t0 + (pay_t1 - pay_t0) * k / (F.PROMO_MONTHS - 1) for k in range(F.PROMO_MONTHS)]
    own("C2", add(MonthStrip(CX0, MS0, CX1, MS_H, F.PROMO_MONTHS, month_t, t_in=t4_twelve - 0.05)))
    dp_size = 210.0
    own("C2", add(Type(CX0 + 20, 0.0, [dict(text=F.D_PAY, dy=MS0 - 90.0, size=dp_size, font="pencil",
                                            kind="pencil", t=t5_25)], w=3000.0)))
    # the big tray: 4 squares of 100 gold beads (2 x 2); 25 leave each month, in reading order across squares 1-3
    TR0 = MS0 + MS_H + 230.0
    P = PITCH
    SQ = 9 * P                                                  # first to last bead centre in a square
    FM = P * 0.72                                               # frame margin
    SGAP = 170.0
    TRX0 = CX0
    TPAD = 150.0
    sq_x = [TRX0 + TPAD + FM, TRX0 + TPAD + FM + SQ + 2 * FM + SGAP]
    sq_y = [TR0 + TPAD + FM, TR0 + TPAD + FM + SQ + 2 * FM + SGAP]
    SQPOS = [(sq_x[0], sq_y[0]), (sq_x[1], sq_y[0]), (sq_x[0], sq_y[1]), (sq_x[1], sq_y[1])]
    TRX1 = sq_x[1] + SQ + FM + TPAD
    TR1 = sq_y[1] + SQ + FM + TPAD
    add(Tray(TRX0, TR0, TRX1, TR1, t_in=L(3) + 0.25))
    fill_t0 = t3_four - 0.05
    beads, wires, frames = [], [], []
    for s_, (sx, sy) in enumerate(SQPOS):
        def t_in_of(i, s_=s_):
            return fill_t0 + s_ * 0.11 + (i // 10) * 0.012 + (i % 10) * 0.002

        def out_of(i, s_=s_):
            g = s_ * 100 + i                                     # global bead number, 0..399
            if g >= F.PAID:
                return None
            return month_t[g // F.PAY_BEADS] + (g % F.PAY_BEADS) * 0.003
        beads += square_beads(sx, sy, F.SQUARE, "gold", P, t_in_of, out_of)
        wires += square_wires(sx, sy, P, t_in=fill_t0 + s_ * 0.11 - 0.05)
        frames.append(square_frame(sx, sy, P, t_in=L(3) + 0.3))
    add(Beads(beads, P * 0.9, wires, frames))
    film._beads_in += [fill_t0 + s_ * 0.11 + r * 0.012 for s_ in range(4) for r in range(10)]
    film._beads_out += list(month_t)
    # the lidded tray under square 4: the red beads gather month by month (interest recorded, not charged)
    LT0 = TR1 + 170.0
    lx = sq_x[1]
    LTX0, LTX1 = lx - FM - TPAD, lx + SQ + FM + TPAD
    ly = LT0 + TPAD + FM
    LT1 = ly + SQ + FM + TPAD
    add(Tray(LTX0, LT0, LTX1, LT1, t_in=t3_four - 0.2))
    red_t = []
    prev = 0
    for k, n_ in enumerate(F.RED_BY_MONTH):
        for j in range(prev, n_):
            red_t.append(month_t[k] + 0.02 + (j - prev) * 0.006)
        prev = n_
    assert len(red_t) == F.RED_BEADS
    rbeads = square_beads(lx, ly, F.RED_BEADS, "red", P, lambda i: red_t[i])
    add(Beads(rbeads, P * 0.9, square_wires(lx, ly, P, rows=7, t_in=t3_four - 0.2),
              [square_frame(lx, ly, P, t_in=t3_four - 0.2)]))
    film._red_in += list(month_t)
    t_lift = t7_adds - 0.05
    add(Lid(LTX0 + 40, LT0 + 40, LTX1 - 40, LT1 - 40, t_lift, t_in=t3_four - 0.2))
    # labels on the tray
    paid_size = min(300.0, fit(F.D_PAID, (sq_x[1] + SQ + FM) - (sq_x[0] - FM) - 300, "fig", 0.02))
    PAID_Y0 = sq_y[0] + SQ / 2 - paid_size * 0.9
    paid_card = own("C2", add(Card(sq_x[0] + 120, PAID_Y0, sq_x[1] + SQ - 120, PAID_Y0 + paid_size * 1.8, "card",
                         t_in=t5_300 - 0.04, rot=-2.0, r=20.0)))
    own("C2", add(Type((sq_x[0] + sq_x[1] + SQ) / 2, 0.0, [dict(text=F.D_PAID, dy=PAID_Y0 + paid_size * 1.2, size=paid_size,
                                                     font="fig", align="center", track=0.02, t=t5_300)],
             w=2400.0, rot=-2.0, t_in=t5_300 - 0.04, z=71)))
    RX0 = TRX1 + 110.0                                          # the label column right of the tray
    RW = CX1 - 40.0 - RX0
    l100_size = min(420.0, fit(usd := F.usd(F.LEFT), RW, "figx"))
    left_cy = sq_y[1] + SQ / 2
    add(Type(RX0, 0.0, [
        dict(text=usd, dy=left_cy - 40.0, size=l100_size, font="figx", kind="gold", t=t6_100),
        dict(text="LEFT", dy=left_cy - 40.0 + 70 + 230 * 0.72, size=230.0, font="lab", kind="gold", track=0.06,
             t=t6_100 + 0.05),
    ], w=1200.0))
    bx0, by0, bx1, by1 = MonthStrip(CX0, MS0, CX1, MS_H, 12, []).box(11)
    dl_size = 175.0
    own("C2", add(Stamp(bx1 - mw(F.D_DEAD, dl_size, "fig", 0.06) / 2 - 110, by0 - 150.0, F.D_DEAD, dl_size, t6_dead,
                        rot=-5.0)))
    # the reveal
    red_cy = ly + 3 * P
    e_size = min(420.0, fit(F.E_NUM, RW, "figx"))
    di_size = min(200.0, fit("DEFERRED", RW, "lab", 0.04))
    add(Type(RX0, 0.0, [
        dict(text=F.E_NUM, dy=red_cy + e_size * 0.1, size=e_size, font="figx", kind="red", t=t8_65, ph=True,
             ph_from=t_lift + 0.3),
        dict(text="DEFERRED", dy=red_cy + e_size * 0.1 + 80 + di_size * 0.72, size=di_size, font="lab", kind="red",
             track=0.04, t=t8_65 + 0.05),
        dict(text="INTEREST", dy=red_cy + e_size * 0.1 + 80 + di_size * 0.72 + di_size * 1.15, size=di_size, font="lab",
             kind="red",
             track=0.04, t=t8_65 + 0.05),
    ], w=1200.0))
    # left of the lidded tray (under the empty square 3): what the lid hid
    lid_w = LTX0 - 140.0 - CX0
    pen_rows = ["interest", "since", "day one"]
    assert " ".join(pen_rows).upper() == F.E_LID
    ll_size = min(300.0, min(fit(r_, lid_w, "pencil") for r_ in pen_rows))
    LLY = LT0 + 60.0 + ll_size * 0.75
    sub_rows = ["25% A YEAR,", "RECORDED,", "NOT CHARGED"]
    assert " ".join(sub_rows) == F.E_LID_SUB
    ls_size = min(150.0, min(fit(s_, lid_w, "note", 0.03) for s_ in sub_rows))
    SUBY = LLY + 2 * ll_size * 0.95 + 90 + ls_size * 0.9
    add(Type(CX0 + 20, 0.0, [
        *[dict(text=r_, dy=LLY + k * ll_size * 0.95, size=ll_size, font="pencil", kind="pencil",
               t=(t7_tracked - 0.25 if k < 2 else t7_since)) for k, r_ in enumerate(pen_rows)],
        *[dict(text=s_, dy=SUBY + ls_size * 1.25 * k, size=ls_size, font="note", kind="mute",
               track=0.03, t=t7_tracked + 0.1) for k, s_ in enumerate(sub_rows)],
    ], w=2000.0))
    assert "INTEREST SINCE DAY ONE" == F.E_LID
    # YOU OWE $165, under it all
    OW_Y0 = LT1 + 200.0
    ow_size = 230.0
    o165_size = min(620.0, fit(F.E_OWE_NUM, 1700, "figx"))
    ow_w = mw(F.E_OWE, ow_size, "fig", 0.04) + 80 + mw(F.E_OWE_NUM, o165_size, "figx")
    owx0 = X1 - ow_w / 2
    OWY = OW_Y0 + o165_size * 0.72
    add(Type(0.0, 0.0, [
        dict(text=F.E_OWE, dx=owx0, dy=OWY, size=ow_size, font="fig", track=0.04, t=t8_owe),
        dict(text=F.E_OWE_NUM, dx=owx0 + mw(F.E_OWE, ow_size, "fig", 0.04) + 80, dy=OWY, size=o165_size,
             font="figx", kind="red", t=t8_165, ph=True, ph_from=t8_owe, ph_w=mw(F.E_OWE_NUM, o165_size, "figx")),
        dict(text=F"{F.E_OWE_SUB}{F.DOT}{F.E_SRC}", dx=X1, dy=OWY + 110 + 130 * 0.9, size=130.0, font="note",
             kind="mute", align="center", track=0.03, t=t8_165 + 0.1),
    ], w=3400.0))
    add(Pencil("underline", X1 + ow_w / 2 - mw(F.E_OWE_NUM, o165_size, "figx") / 2, OWY + 60.0,
               mw(F.E_OWE_NUM, o165_size, "figx") + 60, 0.0, t8_165 + 0.12, dur=0.3, width=20.0, seed=7))
    C_BOT = OWY + 110 + 130 * 0.9 + 60.0
    bC = (CX0, C_TOP, CX1, C_BOT)
    own_since("C3", mark)
    mark = len(film.items)
    clusters["C"] = bC

    # ============================================================ column 2, bottom up: F, G1, G2, G3
    # F BANKRATE (line 9)
    F_TOP = TR0 - 700.0
    FX0, FX1 = X2 - HW, X2 + HW
    fh_size = min(250.0, fit(F.F_HEAD, 2 * HW - 300, "fig", 0.03))
    fn_size = min(860.0, fit(F.F_NUM, 2 * HW - 400, "figx"))
    FHY = F_TOP + 220.0 + fh_size * 0.72
    FNY = FHY + 170.0 + fn_size * 0.72
    BARS_Y = FNY + 230.0
    rb = RateBars(FX0 + 200.0, BARS_Y, 2200.0, [
        dict(label=F.F_EX, value=F.APR, t=t9_br + 0.15, rgb=(214, 160, 50), vrgb=GOLDT, text=F.pct(F.APR)),
        dict(label="BANKRATE AVERAGE", value=F.RETAIL_APR, t=t9_30, rgb=(200, 50, 44), vrgb=RED,
             text=F.F_NUM),
    ], vmax=34.0, bar_h=200.0, gap=150.0, label_size=150.0, value_size=210.0, t_in=t9_br - 0.1)
    add(rb)
    F_BARS_BOT = rb.row_y(1) + 200.0
    fs_size = min(150.0, fit(F.F_STORE, 2 * HW - 400, "note", 0.03))
    fsrc_size = min(120.0, fit(F.F_SRC, 2 * HW - 400, "note", 0.04))
    FSY = F_BARS_BOT + 150.0 + fs_size * 0.72
    FSRY = FSY + 70.0 + fsrc_size * 1.0
    F_CARD_BOT = FSRY + 200.0
    add(Card(FX0, F_TOP, FX1, F_CARD_BOT, "card", t_in=-5.0, rot=0.5))
    add(Type(X2, 0.0, [
        dict(text=F.F_HEAD, dy=FHY, size=fh_size, font="fig", align="center", track=0.03, t=t9_retail - 0.05),
        dict(text=F.F_NUM, dy=FNY, size=fn_size, font="figx", kind="red", align="center", t=t9_30, ph=True,
             ph_from=t9_br - 0.3),
        dict(text=F.F_STORE, dy=FSY, size=fs_size, font="note", align="center", track=0.03, t=t9_30 + 0.5),
        dict(text=F.F_SRC, dy=FSRY, size=fsrc_size, font="note", kind="mute", align="center", track=0.04,
             t=t9_retail),
    ], w=3400.0, rot=0.5))
    F_BOT = F_CARD_BOT
    bF = (FX0, F_TOP, FX1, F_BOT)
    own_since("F", mark)
    mark = len(film.items)
    clusters["F"] = bF

    # G1 THE TELL (line 10)
    G1_BOT = F_TOP - 1100.0
    gt_size = 280.0
    gif_size = 1500.0
    gn_size = min(200.0, fit(F.B_FINE, 2 * HW - 300, "fig", 0.03))
    G1_TOP = G1_BOT - (gt_size + 250 + gif_size * 0.95 + 160 + gn_size + 120)
    GTY = G1_TOP + gt_size * 0.72
    SCR_Y0 = GTY + 230.0
    SCR_Y1 = SCR_Y0 + gif_size * 0.95
    scr_w = mw(F.B_IF, gif_size, "noter") + 700
    add(Card(X2 - scr_w / 2, SCR_Y0, X2 + scr_w / 2, SCR_Y1, "yellow", t_in=t10_tell - 0.25, rot=-3.0, r=18.0))
    GIFY = SCR_Y0 + gif_size * 0.62
    GNY = SCR_Y1 + 160.0 + gn_size * 0.72
    add(Type(X2, 0.0, [
        dict(text=F.B_TELL, dy=GTY, size=gt_size, font="fig", align="center", track=0.06, t=t10_tell - 0.05),
        dict(text=F.B_IF, dy=GIFY, size=gif_size * 0.8, font="noter", kind="yink", align="center",
             t=t10_tell - 0.2),
        dict(text=F.B_FINE, dy=GNY, size=gn_size, font="fig", kind="red", align="center", track=0.03,
             t=t10_if + 0.1),
    ], w=3400.0))
    add(Pencil("ellipse", X2, SCR_Y0 + (SCR_Y1 - SCR_Y0) * 0.5, scr_w - 160, (SCR_Y1 - SCR_Y0) * 1.05, t10_if - 0.02,
               dur=0.45, width=30.0, seed=11))
    add(PencilProp(X2 + scr_w / 2 + 520, SCR_Y0 + (SCR_Y1 - SCR_Y0) * 0.55, 1500.0, -62.0))
    bG1 = (X2 - HW, G1_TOP - 40.0, X2 + HW, G1_BOT)
    own_since("G1", mark)
    mark = len(film.items)
    clusters["G1"] = bG1

    # G2 THE RULE (line 11)
    G2_BOT = G1_TOP - 1700.0
    gr_size = min(240.0, fit(F.G_RULE, 2 * HW - 400, "fig", 0.03))
    gc_size = min(420.0, fit(F.G_CALC, 2 * HW - 400, "figx"))
    gp_size = min(700.0, fit("= " + F.G_PAY, 2 * HW - 400, "figx"))
    gpt_size = 230.0
    mp = 44.0                                                   # small bead pitch: a square of 10 x 10 = 396
    mini_h = 2 * (9 * mp) + 2 * 2 * mp * 0.72 + 120 + 2 * 90
    gd_size = min(190.0, fit(F.G_DONE, 2 * HW - 400, "fig", 0.03))
    G2_H = 200 + gr_size + 120 + gc_size + 140 + gp_size + 90 + gpt_size + 150 + mini_h + 100 + gd_size + 200
    G2_TOP = G2_BOT - G2_H
    add(Card(X2 - HW, G2_TOP, X2 + HW, G2_BOT, "card", t_in=-5.0, rot=-0.5, edge=GREEN))
    GRY = G2_TOP + 200 + gr_size * 0.72
    GCY = GRY + 120 + gc_size * 0.72
    GPY = GCY + 140 + gp_size * 0.72
    GPTY = GPY + 90 + gpt_size * 0.72
    MINI_Y0 = GPTY + 150
    GDY = MINI_Y0 + mini_h + 100 + gd_size * 0.72
    add(Type(X2, 0.0, [
        dict(text=F.G_RULE, dy=GRY, size=gr_size, font="fig", kind="mute", align="center", track=0.03,
             t=t11_month - 0.05),
        dict(text=F.G_CALC, dy=GCY, size=gc_size, font="figx", align="center", t=t11_div - 0.05),
        dict(text="= " + F.G_PAY, dy=GPY, size=gp_size, font="figx", kind="green", align="center", t=t11_pay,
             ph=True, ph_from=t11_div),
        dict(text=F.G_PAY_TXT, dy=GPTY, size=gpt_size, font="fig", kind="green", align="center", track=0.06,
             t=t11_pay + 0.05),
        dict(text=F.G_DONE, dy=GDY, size=gd_size, font="fig", kind="green", align="center", track=0.03,
             t=E(11) - 0.15),
    ], w=3400.0, rot=-0.5))
    # the small tray: 400 beads gone in 11 handfuls, the last one a month early
    mini_w = 4 * (9 * mp + 2 * mp * 0.72) + 3 * 90
    mx0 = X2 - mini_w / 2 + mp * 0.72
    my0 = MINI_Y0 + 90 + mp * 0.72
    add(Tray(X2 - mini_w / 2 - 90, MINI_Y0, X2 + mini_w / 2 + 90, MINI_Y0 + mini_h - 40, lip=40.0))
    tip_t0 = t11_pay + 0.25
    tip_t1 = E(11) - 0.5
    tip_t = [tip_t0 + (tip_t1 - tip_t0) * k / (F.TIP_MONTHS - 1) for k in range(F.TIP_MONTHS)]
    mbeads, mwires, mframes = [], [], []
    for s_ in range(F.N_SQUARES):
        sx = mx0 + s_ * (9 * mp + 2 * mp * 0.72 + 90)
        sy = my0

        def out_m(i, s_=s_):
            g = s_ * 100 + i
            k = next(j for j, cum in enumerate(F.TIP_BY_MONTH) if g < cum)
            return tip_t[k] + (g % 37) * 0.002
        mbeads += square_beads(sx, sy, F.SQUARE, "gold", mp, None, out_m)
        mwires += square_wires(sx, sy, mp)
        mframes.append(square_frame(sx, sy, mp))
    add(Beads(mbeads, mp * 0.9, mwires, mframes))
    film._beads_out += list(tip_t)
    bG2 = (X2 - HW, G2_TOP, X2 + HW, G2_BOT)
    own_since("G2", mark)
    mark = len(film.items)
    clusters["G2"] = bG2

    # G3 TRUE 0% (line 12): the card, and a small tray: 100 gold beads (what you owe) and the 65 red ones struck out
    G3_BOT = G2_TOP - 1100.0
    gz_size = min(230.0, fit(F.G_ZERO, 2 * HW - 400, "fig", 0.02))
    gzs_size = 300.0
    go_size = min(330.0, fit(F.G_ZERO_OWE, 2 * HW - 400, "figx"))
    gnt_size = min(120.0, fit(F.G_NOTE, 2 * HW - 400, "note", 0.04))
    mp3 = 56.0
    m3_side = 9 * mp3 + 2 * mp3 * 0.72
    m3_h = m3_side + 2 * 110
    G3_H = 200 + gzs_size + 120 + gz_size + 170 + go_size + 130 + m3_h + 110 + gnt_size + 170
    G3_TOP = G3_BOT - G3_H
    add(Card(X2 - HW, G3_TOP, X2 + HW, G3_BOT, "card", t_in=-5.0, rot=0.6, edge=GREEN))
    GZSY = G3_TOP + 200 + gzs_size * 0.72
    GZY = GZSY + 120 + gz_size * 0.72
    GOY = GZY + 170 + go_size * 0.72
    M3_Y0 = GOY + 130
    GNTY = M3_Y0 + m3_h + 110 + gnt_size * 0.72
    add(Type(X2, 0.0, [
        dict(text=F.G_ZERO_SUB, dy=GZSY, size=gzs_size, font="figx", kind="green", align="center", track=0.03,
             t=t12_true),
        dict(text=F.G_ZERO, dy=GZY, size=gz_size, font="fig", align="center", track=0.02, t=t12_zero),
        dict(text=F.G_ZERO_OWE, dy=GOY, size=go_size, font="figx", kind="green", align="center", t=t12_offer,
             ph=True, ph_from=t12_true),
        dict(text=F.G_NOTE, dy=GNTY, size=gnt_size, font="note", kind="mute", align="center", track=0.04,
             t=t12_offer + 0.1),
    ], w=3400.0, rot=0.6))
    m3_w = 2 * m3_side + 240
    add(Tray(X2 - m3_w / 2 - 110, M3_Y0, X2 + m3_w / 2 + 110, M3_Y0 + m3_h, lip=40.0))
    g3x = X2 - m3_w / 2 + mp3 * 0.72
    r3x = g3x + m3_side + 240
    g3y = M3_Y0 + 110 + mp3 * 0.72
    add(Beads(square_beads(g3x, g3y, F.OWE_ZERO, "gold", mp3) + square_beads(r3x, g3y, F.RED_BEADS, "red", mp3),
              mp3 * 0.9, square_wires(g3x, g3y, mp3) + square_wires(r3x, g3y, mp3, rows=7),
              [square_frame(g3x, g3y, mp3), square_frame(r3x, g3y, mp3)]))
    add(Pencil("line", r3x + 4.5 * mp3, g3y + 4.5 * mp3 - 250, m3_side + 120, 500.0, t12_offer + 0.05, dur=0.3,
               width=34.0, rgb=GREEN, seed=13))
    bG3 = (X2 - HW, G3_TOP, X2 + HW, G3_BOT)
    own_since("G3", mark)
    clusters["G3"] = bG3

    # ============================================================ a few loose beads on the rug (props, no meaning)
    loose = [(BX1 + 160, B_TOP + 300, "gold"), (BX1 + 300, B_TOP + 420, "gold"), (BX0 - 220, B_CARD_BOT - 200, "red"),
             (X2 + HW + 200, F_TOP + 500, "gold"), (X2 - HW - 240, G2_TOP + 400, "gold"),
             (X2 - HW - 160, G2_TOP + 520, "red"), (CX1 + 240, TR0 + 400, "gold")]
    add(Beads([(x, y, k, -5.0, None) for (x, y, k) in loose], PITCH * 0.9))

    # ============================================================ light
    pools = [((b[0] + b[2]) / 2, (b[1] + b[3]) / 2, 2700.0, (b[3] - b[1]) / 2 + 1400.0) for b in clusters.values()]
    add(Daylight(pools))

    # ============================================================ camera
    bA0 = (bA[0], bA[1] - 40.0, bA[2], bA[3] + 40.0)
    lightA = mid(bA)
    frame(0.0, *bA0, rot=-0.10, light=lightA, anchor="top")
    frame(E(1) + 0.05, *sh(bA0, 0.0, 25.0), rot=-0.06, k=1.012, light=lightA, anchor="top")
    # line 2: down to the promo card, then lean in on the small 'if'
    frame(L(2) + 0.45, *bB, rot=0.05, light=mid(bB))
    frame(t2_if + 0.2, *sh(bB, 0.0, 30.0), rot=0.07, k=1.035, light=(if_cx, PFY), strength=0.28)
    frame(E(2) + 0.1, *sh(bB, 0.0, 45.0), rot=0.06, k=1.045, light=(if_cx, PFY), strength=0.28)
    # line 3: the example: header and cards, the tray filling below them
    bC3 = (CX0 - 60, C_TOP - 80, CX1 + 60, CR0 + TV_H + 100)
    frame(L(3) + 0.4, *bC3, rot=-0.05, light=mid(bC3), anchor="top")
    frame(t3_four + 0.35, *sh(bC3, 0.0, 45.0), rot=-0.03, light=(X1, CR0 + TV_H), anchor="top")
    frame(E(3) + 0.05, *sh(bC3, 0.0, 70.0), rot=-0.02, k=1.01, light=(X1, CR0 + TV_H), anchor="top")
    # line 4: the store card and its sticker, the month strip
    bC4 = (CX0 - 60, CR0 - 150, CX1 + 60, MS0 + MS_H + 120)
    frame(t4_twelve - 0.3, *bC4, rot=0.04, light=(stk_x - 600, stk_y))
    frame(E(4) + 0.05, *sh(bC4, 0.0, 25.0), rot=0.02, k=1.012, light=(stk_x - 600, stk_y))
    # lines 5-6: the months and the tray; $100 LEFT and the deadline stamp
    bC5 = (CX0 - 60, MS0 - 330, CX1 + 60, TR1 + 60)
    frame(L(5) + 0.3, *bC5, rot=-0.04, light=mid(bC5))
    frame(E(5) + 0.05, *sh(bC5, 0.0, 25.0), rot=-0.02, k=1.012, light=mid(bC5))
    frame(E(6) + 0.05, *sh(bC5, 0.0, 50.0), rot=0.01, k=1.02, light=(sq_x[1] + SQ / 2, sq_y[1]))
    # lines 7-8: the lid lifts; +$65; YOU OWE $165
    bC7 = (CX0 - 60, sq_y[1] - FM - 120, CX1 + 60, C_BOT + 40)
    frame(L(7) + 0.35, *bC7, rot=-0.03, light=(lx + SQ / 2, LT0 + 600))
    frame(E(7) + 0.05, *sh(bC7, 0.0, 20.0), rot=-0.02, k=1.01, light=(lx + SQ / 2, LT0 + 600))
    frame(t8_owe + 0.1, *sh(bC7, 0.0, 40.0), rot=0.0, k=1.02, light=(X1, LT1))
    frame(E(8) + 0.05, *sh(bC7, 0.0, 55.0), rot=0.02, k=1.025, light=(X1, LT1))
    # line 9: whip right to Bankrate
    frame(L(9) + 0.45, *bF, rot=0.05, light=mid(bF))
    frame(E(9) + 0.05, *sh(bF, 0.0, 25.0), rot=0.03, k=1.015, light=mid(bF))
    # line 10: up to the tell
    frame(L(10) + 0.35, *bG1, rot=-0.05, light=mid(bG1))
    frame(E(10) + 0.25, *sh(bG1, 0.0, 20.0), rot=-0.03, k=1.02, light=mid(bG1))
    # line 11: up to the rule
    frame(L(11) + 0.6, *bG2, rot=0.04, light=mid(bG2))
    frame(E(11) + 0.05, *sh(bG2, 0.0, 25.0), rot=0.02, k=1.012, light=mid(bG2))
    # line 12: up to true 0%, then the crane glide back over the rug into A as '... costs you' ends
    frame(L(12) + 0.4, *bG3, rot=-0.04, light=mid(bG3))
    t_go = max(t12_offer + 0.6, E(12) - 0.95)
    frame(t_go, *sh(bG3, 0.0, 20.0), rot=-0.02, k=1.01, light=mid(bG3))
    t_A = E(12) + 0.25
    wide = (X1 - HW - 400, min(A_TOP, G3_TOP) - 500, X2 + HW + 400, max(A_BOT, G3_BOT) + 2500)
    t_mid = (t_go + t_A) / 2
    frame(t_mid, *wide, rot=0.0, light=mid(wide), strength=0.12, radius=30000.0)
    frame(t_A, *bA0, rot=-0.10, light=lightA, anchor="top")
    # away windows: a cluster fades while the camera is elsewhere, and is back for the glide
    leave = dict(A=L(2) + 0.1, B=L(3) + 0.1, C1=L(5) + 0.05, C2=L(7) + 0.05, C3=L(9) + 0.1, F=L(10) + 0.1,
                 G1=L(11) + 0.1, G2=L(12) + 0.1)
    for key, items in owners.items():
        if key in leave:
            for it in items:
                it.away = (leave[key], t_go - 0.1)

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
    film.cue("impact", t8_65 - 0.02, 0.07)
    film.cue("impact", t9_30 - 0.02, 0.05)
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
    film._hits_sound = dict(hook=t1_sixty, tv=t3_four, apr=t4_25, paid=t5_300, left=t6_100, lift=t_lift, i65=t8_65,
                            o165=t8_165, r30=t9_30, tell=t10_if, pay=t11_pay, zero=t12_zero, t_A=t_A,
                            sections=(L(3), L(7), L(9), L(10)))
    film._clusters = clusters
    film._hits = dict(t0=0.0, l1=E(1) - 0.1, l2=E(2) - 0.05, l3=E(3) - 0.05, l4=E(4) - 0.05, l5=E(5) - 0.05,
                      l6=E(6) - 0.05, l7=E(7) - 0.05, l8=E(8) - 0.05, l9=E(9) - 0.05, l10=E(10) - 0.05,
                      l11=E(11) - 0.05, l12=t_go, glide=t_mid, loop=t_A, end=dur - 0.03)
    film._timing_report = T.report()
    return film
