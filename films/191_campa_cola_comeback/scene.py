"""191: CAMPA COLA COMEBACK: Rs 22 CRORE BUY, Rs 4,700 CRORE SALES.  Vertical Short (1080x1920) on this film's own
world, THE CARROM BOARD AT NIGHT: one huge carrom board seen from straight above under a single hanging bulb, on a
faded cotton dhurrie. Pale birch plywood under old lacquer dusted with boric powder (coins wipe clean trails through
it), a polished rosewood frame, four net pockets, the board's own markings (baselines with red base circles, corner
arrows, the centre circle and its star). The story is printed on the board like its markings, in carrom black and
carrom red; small print is graphite pencil on torn score-pad slips; red wax pencil for marks; one red rubber stamp.
The coins act the story: a black coin (COCA-COLA) slides into a pocket in 1977, the red queen (CAMPA) glides into the
gap, a black striker (COCA-COLA IS BACK) pockets three natural coins (THUMS UP, LIMCA, GOLD SPOT) in 1993, the queen
greys and then comes home to the centre. Brand names appear only in plain type; no logo, lettering style, bottle
mark or mascot is drawn. The only prop bottle (on the rug, seen in the pull-back) is a generic unmarked glass bottle.

  TRUE SCALE  one carrom coin = Rs 100 crore: FY26 gross sales of Rs 4,700+ crore = 47 coins (an 8-wide grid, 5 rows
              and 7); the REPORTED 2022 price of the name, Rs 22 crore, = a 22% wedge of one coin (79.2 degrees).
  Layout (x right, y down, world px; the playing surface is -S..S, S = 8000):
      A  the hook: the bottom field (below the centre circle) + the queen on the centre spot       frame 0, line 1
      B  1977: the top-left corner and pocket                                                       lines 2, 3
      C  1993: the top-right corner and pocket; the pull-back over the top half                    lines 4, 5
      D  the relaunch: the queen back on the centre spot, four red routes to the corners          line 6
      A' what Rs 22 crore bought (back on the hook)                                                  line 7
      E  FY26 to scale: the left field                                                               lines 8, 9
      F  Reliance's claim: the right field                                                           line 10
      G  the lesson over the whole board, then the glide home to A (the loop)                       line 11
Camera: A -> B -> C -> (wide) -> D -> A' -> E -> F -> (whole board) -> A; the last 0.5 s holds A's frame-0 key (the
handheld wobble cancelled), so the last frame is the first. Everything added after frame 0 fades during the glide home
(the board is reset for the next game).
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
BG = (24, 20, 18)
INK = (32, 27, 25)                 # carrom black print
RED = (184, 34, 30)                # carrom red print
PENCIL = (72, 70, 78)              # graphite
RPEN = (200, 38, 34)               # red wax pencil
SLIP = (246, 241, 226)             # score-pad paper
RULE = (150, 176, 208)             # its faint blue rules
BLACK_C = (38, 34, 33)
NAT_C = (224, 202, 160)
QUEEN_C = (176, 30, 36)
STRIKER_C = (238, 234, 222)
GREY_C = (150, 142, 134)
DIM = (10, 8, 7)
S = BOARD.S
FRAME = BOARD.FRAME
PK = S - 430.0                     # pocket centres at (+-PK, +-PK)
PR = 470.0                         # pocket radius
COIN_R = 280.0
STRIKER_R = 380.0

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.085, 0.632
LEFT_F, RIGHT_F = 0.068, 0.865

# ------------------------------------------------------------------ fonts and drawing helpers
_TF = {}


def tf(font):
    if font not in _TF:
        _TF[font] = skia.Typeface.MakeFromFile(str(HERE / "fonts" / f"{font}.ttf"))
    return _TF[font]


def mw(text, size, font, track=0.0):
    f = skia.Font(tf(font), size)
    return sum(f.getWidths(f.textToGlyphs(text))) + track * size * max(0, len(text) - 1)


CAPH = {}


def cap(font):
    if font not in CAPH:
        f = skia.Font(tf(font), 1000)
        CAPH[font] = abs(f.getMetrics().fCapHeight) / 1000 or 0.7
    return CAPH[font]


def capy(size, font):
    return cap(font) * size


def dtext(c, res, text, x, y, size, font, p, track=0.0, align="left"):
    total = mw(text, size, font, track)
    x0 = x - total / 2 if align == "center" else x - total if align == "right" else x
    f = skia.Font(tf(font), size)
    f.setSubpixel(True)
    f.setEdging(skia.Font.Edging.kAntiAlias)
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


def tile_rect(c, img, rect, tw_, p=None, ox=0.0, oy=0.0, pad=0.5, th_=None):
    """Cover rect with copies of img, each tw_ world px wide (drawImageRect tiles, never an image shader)."""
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
    p.setShader(skia.GradientShader.MakeRadial(skia.Point(x, y), max(1e-3, r),
                                               [col(c[:3], c[3] if len(c) == 4 else 255) for c in cols], pos))
    return p


def mix(a, b, k):
    return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))


def jit(seed, k):
    v = math.sin(seed * 12.9898 + k * 78.233) * 43758.5453
    return 2 * (v - math.floor(v)) - 1


def pad_px(res):
    return 2.5 / max(1e-6, res.screen_scale)


def soft_shadow(c, res, r, a, dx=18.0, dy=34.0, grow=0.05):
    p = skia.Paint(AntiAlias=True)
    p.setAlphaf(max(0.0, min(1.0, a)))
    p.setColorFilter(skia.ColorFilters.Blend(col((0, 0, 0)), skia.BlendMode.kSrcIn))
    g = max(r.width(), r.height()) * grow + 30
    c.drawImageRect(tex(res, "rshadow", 256), r.makeOffset(dx, dy).makeOutset(g * 0.6, g), SAMPLING, p)


def modulate(c, res, name, full, rect, tw_, ox=0.0, oy=0.0):
    """Multiply what is already in the current layer by a texture (alpha kept)."""
    m = skia.Paint()
    m.setBlendMode(skia.BlendMode.kModulate)
    c.save()
    c.clipRect(rect)
    c.saveLayer(rect, m)
    tile_rect(c, tex(res, name, full), rect, tw_, None, ox=ox, oy=oy, pad=pad_px(res))
    c.restore()
    c.restore()


def ink_paint(rgb, a):
    """Print ink on the board: multiplied into the wood so the grain shows through."""
    p = paint(rgb, a)
    p.setBlendMode(skia.BlendMode.kMultiply)
    return p


# ------------------------------------------------------------------ items
class It(Item):
    """Item with AWAY windows: away = [(t_leave, t_back), ...]: hidden from t_leave (a 0.35 s fade) until t_back."""
    away = None
    group = None
    FADE = 0.35

    def _wins(self):
        if not self.away:
            return []
        return [self.away] if isinstance(self.away, tuple) else list(self.away)

    def fade(self, t):
        k = 1.0 if self.t_out is None else 1 - ramp(t, self.t_out, self.FADE)
        for t0, t1 in self._wins():
            if t >= t0 and (t1 is None or t < t1):
                k *= 1 - ramp(t, t0, self.FADE)
            elif t1 is not None and t1 <= t < t1 + self.FADE:
                k *= ramp(t, t1, self.FADE)
        return k

    def visible(self, t):
        for t0, t1 in self._wins():
            if t0 + self.FADE + 0.02 <= t < (t1 if t1 is not None else 1e9):
                return False
        return t >= self.t_in - 0.01 and (self.t_out is None or t < self.t_out + self.FADE + 0.05)

    def text_rows(self, t):
        """[(text, corners in world px)] of the readable type on screen now (rule-5 and margin checks)."""
        return []


def _corners(x, y, rot, x0, y0, x1, y1):
    a = math.radians(rot)
    ca, sa = math.cos(a), math.sin(a)
    return [(x + px * ca - py * sa, y + px * sa + py * ca) for px, py in ((x0, y0), (x1, y0), (x0, y1), (x1, y1))]


# ------------------------------------------------------------------ the board
def pocket_centres():
    return [(-PK, -PK), (PK, -PK), (PK, PK), (-PK, PK)]


class Surface(Item):
    """The floor rug, the board's frame, the playing surface with its powder and markings, the four pockets."""
    z = -100

    def __init__(self):
        super().__init__(-5.0, None, None, False)

    def draw(self, c, res, t):
        v = res.view
        c.drawRect(v, paint(BG, 1.0))
        c.save()
        c.clipRect(v)
        # the dhurrie (stripes along y), a little askew under the board
        c.save()
        c.rotate(-3.0)
        vr = skia.Rect.MakeLTRB(v.left() - 6000, v.top() - 6000, v.right() + 6000, v.bottom() + 6000)
        tile_rect(c, tex(res, "dhurrie", 1024), vr, BOARD.RUG_TILE, None, ox=400, oy=0, pad=pad_px(res))
        c.restore()
        outer = skia.Rect.MakeLTRB(-S - FRAME, -S - FRAME, S + FRAME, S + FRAME)
        # the board's shadow on the rug
        c.drawRect(outer.makeOffset(260, 420).makeOutset(120, 120), paint((0, 0, 0), 0.55, blur=420))
        if skia.Rect.Intersects(v, outer):
            self.frame_(c, res, v)
            inner = skia.Rect.MakeLTRB(-S, -S, S, S)
            if skia.Rect.Intersects(v, inner):
                c.save()
                c.clipRect(inner)
                tile_rect(c, tex(res, "ply", BOARD.PLY_TEX), v, BOARD.PLY_TILE, None, ox=-BOARD.PLY_TILE / 2,
                          oy=0.0, pad=pad_px(res))
                self.markings(c, res)
                pp = skia.Paint()
                pp.setAlphaf(0.55)
                tile_rect(c, tex(res, "powder", 1024), v, BOARD.POWDER_TILE, pp, ox=130, oy=70, pad=pad_px(res))
                # the raised frame's shadow on the playing surface
                for (x0, y0, x1, y1) in ((-S, -S, S, -S + 160), (-S, S - 160, S, S), (-S, -S, -S + 160, S),
                                         (S - 160, -S, S, S)):
                    r = skia.Rect.MakeLTRB(x0, y0, x1, y1)
                    vert = x1 - x0 < y1 - y0
                    if vert:
                        a0, a1 = (x0, x1) if x0 < 0 else (x1, x0)
                        c.drawRect(r, lin(a0, 0, a1, 0, [(0, 0, 0, 90), (0, 0, 0, 0)]))
                    else:
                        a0, a1 = (y0, y1) if y0 < 0 else (y1, y0)
                        c.drawRect(r, lin(0, a0, 0, a1, [(0, 0, 0, 90), (0, 0, 0, 0)]))
                c.restore()
            for (px, py) in pocket_centres():
                self.pocket(c, px, py)
        c.restore()

    def frame_(self, c, res, v):
        wood = tex(res, "rosewood", 1024)
        rails = [  # (polygon, vertical grain?)
            ([(-S - FRAME, -S - FRAME), (S + FRAME, -S - FRAME), (S, -S), (-S, -S)], False),
            ([(-S, S), (S, S), (S + FRAME, S + FRAME), (-S - FRAME, S + FRAME)], False),
            ([(-S - FRAME, -S - FRAME), (-S, -S), (-S, S), (-S - FRAME, S + FRAME)], True),
            ([(S, -S), (S + FRAME, -S - FRAME), (S + FRAME, S + FRAME), (S, S)], True),
        ]
        for pts, vert in rails:
            pth = skia.Path()
            pth.moveTo(*pts[0])
            for p in pts[1:]:
                pth.lineTo(*p)
            pth.close()
            c.save()
            c.clipPath(pth, skia.ClipOp.kIntersect, True)
            b = pth.getBounds()
            if vert:
                c.save()
                c.translate(b.centerX(), b.centerY())
                c.rotate(90)
                rr = skia.Rect.MakeLTRB(-b.height() / 2, -b.width() / 2, b.height() / 2, b.width() / 2)
                tile_rect(c, wood, rr, BOARD.WOOD_TILE, None, ox=0, oy=0, pad=pad_px(res))
                c.restore()
            else:
                tile_rect(c, wood, b, BOARD.WOOD_TILE, None, ox=0, oy=0, pad=pad_px(res))
            c.restore()
        # polish: a highlight along the outer top edge of each rail, a dark inner lip
        o = S + FRAME
        c.drawRect(skia.Rect.MakeLTRB(-o, -o, o, o), paint((255, 236, 210), 0.10, stroke=90))
        c.drawRect(skia.Rect.MakeLTRB(-o + 120, -o + 120, o - 120, o - 120), paint((255, 230, 200), 0.08, stroke=60))
        c.drawRect(skia.Rect.MakeLTRB(-S - 20, -S - 20, S + 20, S + 20), paint((20, 8, 4), 0.85, stroke=44))
        # mitre seams
        for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
            c.drawLine(sx * S, sy * S, sx * o, sy * o, paint((20, 8, 4), 0.6, stroke=14))

    def markings(self, c, res):
        lw = 38.0
        ink = ink_paint(INK, 0.92, )
        ink.setStyle(skia.Paint.kStroke_Style)
        ink.setStrokeWidth(lw)
        red = ink_paint(RED, 0.9)
        # baselines: two lines, a red base circle at each end, on all four sides
        b_out, gap, half, br = S - 2000.0, 520.0, 4600.0, 260.0
        for rot in (0, 90, 180, 270):
            c.save()
            c.rotate(rot)
            y0, y1 = -b_out, -b_out + gap
            c.drawLine(-half, y0, half, y0, ink)
            c.drawLine(-half, y1, half, y1, ink)
            for sx in (-1, 1):
                cx, cy = sx * half, (y0 + y1) / 2
                c.drawCircle(cx, cy, br, red)
                c.drawCircle(cx, cy, br, ink)
            c.restore()
        # corner arrows: from near each pocket toward the centre, an arrowhead at the pocket end, an arc inside
        d0, d1 = 1250.0, 5400.0
        for (sx, sy) in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
            ux, uy = -sx / math.sqrt(2), -sy / math.sqrt(2)              # inward unit vector
            ax, ay = sx * S + ux * d0, sy * S + uy * d0
            bx, by = sx * S + ux * d1, sy * S + uy * d1
            c.drawLine(ax, ay, bx, by, ink)
            # arrowhead pointing to the pocket
            hx, hy = -ux, -uy
            px_, py_ = -hy, hx
            tip = (ax, ay)
            for s_ in (-1, 1):
                c.drawLine(tip[0], tip[1], tip[0] - hx * 300 + s_ * px_ * 170, tip[1] - hy * 300 + s_ * py_ * 170, ink)
            # the arc at the inner end (a crescent across the line)
            r = 330.0
            oval = skia.Rect.MakeLTRB(bx - r, by - r, bx + r, by + r)
            ang = math.degrees(math.atan2(uy, ux))
            c.drawArc(oval, ang - 90 + 180, 180, False, ink)
        # the centre: outer circle, a red star, the queen's ring
        c.drawCircle(0, 0, 1740, ink)
        c.drawCircle(0, 0, 1600, ink)
        star = skia.Path()
        n = 8
        for i in range(2 * n):
            rr = 1380 if i % 2 == 0 else 600
            a = math.pi * i / n - math.pi / 2
            x, y = rr * math.cos(a), rr * math.sin(a)
            (star.moveTo if i == 0 else star.lineTo)(x, y)
        star.close()
        sp = ink_paint(RED, 0.22)
        c.drawPath(star, sp)
        thin = ink_paint(RED, 0.75)
        thin.setStyle(skia.Paint.kStroke_Style)
        thin.setStrokeWidth(22)
        c.drawPath(star, thin)
        c.drawCircle(0, 0, 380, paint((236, 218, 182), 1.0))
        c.drawCircle(0, 0, 380, ink)
        c.drawCircle(0, 0, 330, red)

    def pocket(self, c, px, py):
        c.drawCircle(px, py, PR + 40, paint((30, 12, 6), 0.9))
        c.drawCircle(px, py, PR, rad(px, py, PR, [(10, 8, 8), (14, 11, 10), (40, 32, 28)], [0.0, 0.7, 1.0]))
        # the net below: a loose mesh of pale string
        c.save()
        clip = skia.Path()
        clip.addCircle(px, py, PR - 30)
        c.clipPath(clip, skia.ClipOp.kIntersect, True)
        net = paint((110, 96, 80), 0.35, stroke=9)
        for k in range(-5, 6):
            c.drawLine(px - PR + k * 95, py - PR, px + PR + k * 95, py + PR, net)
            c.drawLine(px + PR + k * 95, py - PR, px - PR + k * 95, py + PR, net)
        c.drawCircle(px, py, PR, rad(px, py, PR, [(0, 0, 0, 0), (0, 0, 0, 90), (0, 0, 0, 230)], [0.0, 0.6, 1.0]))
        c.restore()
        c.drawCircle(px, py, PR + 10, paint((255, 226, 190), 0.12, stroke=16))


# ------------------------------------------------------------------ printed type
class Print(It):
    """Type printed on the board (multiplied into the wood). Wipes on from the left at t_in. q = placeholder text
    shown (lighter) until t_on. y = baseline."""
    z = 15

    def __init__(self, text, x, y, size, font="head", rgb=INK, align="center", t_in=-5.0, t_out=None, away=None,
                 q=None, t_on=None, rot=0.0, a=0.94, wipe=0.28, track=0.02, sound=True, group=None):
        super().__init__(t_in, t_out, None, True)
        self.text, self.x, self.y, self.size, self.font, self.rgb = text, x, y, size, font, rgb
        self.align, self.away, self.q, self.t_on, self.rot, self.a = align, away, q, t_on, rot, a
        self.wipe, self.track, self.sound, self.group = wipe, track, sound, group
        self.w = mw(text, size, font, track)
        self.wq = mw(q, size, font, track) if q else self.w

    def x0(self, w):
        return -w / 2 if self.align == "center" else -w if self.align == "right" else 0.0

    def bounds(self, res):
        w = max(self.w, self.wq)
        m = self.size * 0.5 + 200
        x0 = self.x + self.x0(w)
        return skia.Rect.MakeLTRB(x0 - m, self.y - self.size - m, x0 + w + m, self.y + self.size * 0.4 + m)

    def cues(self):
        out = []
        if self.sound and self.t_in > 0.2:
            out.append(("print", self.t_in, 0.1, {"size": self.size}))
        if self.sound and self.q and self.t_on is not None and self.t_on > 0.2:
            out.append(("land", self.t_on, 0.1, {"size": self.size}))
        return out

    def state(self, t):
        if self.q is not None and self.t_on is not None and t < self.t_on:
            return self.q, 0.5
        return self.text, 1.0

    def reveal(self, t):
        return 1.0 if self.t_in <= -1.0 or self.wipe <= 0 else ease_out_cubic(ramp(t, self.t_in, self.wipe))

    def draw(self, c, res, t):
        a = self.fade(t)
        u = self.reveal(t)
        if a <= 0.01 or u <= 0:
            return
        text, k = self.state(t)
        w = mw(text, self.size, self.font, self.track)
        x0 = self.x0(w)
        c.save()
        c.translate(self.x, self.y)
        c.rotate(self.rot)
        if u < 1.0:
            c.clipRect(skia.Rect.MakeLTRB(x0 - 50, -self.size * 1.5, x0 + (w + 100) * u, self.size))
        dtext(c, res, text, x0, 0, self.size, self.font, ink_paint(self.rgb, self.a * a * k), self.track, "left")
        if self.q is not None and self.t_on is not None and self.t_on <= t < self.t_on + 0.25:
            g = 1 - (t - self.t_on) / 0.25                       # a press flash as the figure lands
            dtext(c, res, text, x0, 0, self.size, self.font, paint((255, 246, 230), 0.25 * g * a, blur=self.size * 0.06),
                  self.track, "left")
        c.restore()

    def text_rows(self, t):
        if t < self.t_in or self.fade(t) <= 0.3 or self.reveal(t) < 1.0:
            return []
        text, _ = self.state(t)
        w = mw(text, self.size, self.font, self.track)
        x0 = self.x0(w)
        return [(text, _corners(self.x, self.y, self.rot, x0, -capy(self.size, self.font), x0 + w, 0))]

    def texts_for_check(self, res):
        return [(self.text, self.size, self.font, (self.x + self.x0(self.w) + self.w / 2, self.y - self.size * 0.35))]


# ------------------------------------------------------------------ paper slips with pencil
class Slip(It):
    """A torn score-pad slip lying on the board, with rows of graphite handwriting. x, y = centre."""
    z = 45

    def __init__(self, rows, x, y, t_in=-5.0, rot=0.0, size=230.0, padx=150.0, pady=120.0, gap=None, t_out=None,
                 away=None, ink=PENCIL, align="left", group=None):
        super().__init__(t_in, t_out, None, True)
        self.rows, self.x, self.y, self.rot, self.size, self.ink = rows, x, y, rot, size, ink
        self.away, self.align, self.group = away, align, group
        self.gap = gap if gap is not None else size * 0.55
        self.tw = max(mw(s, size, "pen") for s in rows)
        self.w = self.tw + 2 * padx
        self.lh = capy(size, "pen") + self.gap
        self.h = len(rows) * self.lh - self.gap + 2 * pady + size * 0.25
        self.padx, self.pady = padx, pady
        self.seed = int(abs(x * 0.37 + y * 0.11)) % 997

    def bounds(self, res):
        m = max(self.w, self.h) * 0.1 + 150
        return skia.Rect.MakeXYWH(self.x - self.w / 2 - m, self.y - self.h / 2 - m, self.w + 2 * m, self.h + 2 * m)

    def cues(self):
        return [("slip", self.t_in, 0.1, {})] if self.t_in > 0.2 else []

    def _layout(self):
        out = []
        y = -self.h / 2 + self.pady
        for s in self.rows:
            y += capy(self.size, "pen")
            w = mw(s, self.size, "pen")
            x0 = -w / 2 if self.align == "center" else -self.tw / 2
            out.append((s, x0, y, w))
            y += self.gap
        return out

    def outline(self):
        w, h = self.w, self.h
        p = skia.Path()
        p.moveTo(-w / 2, -h / 2 + 10)
        n = 14
        for i in range(1, n + 1):                                # torn top edge (off the pad)
            p.lineTo(-w / 2 + w * i / n, -h / 2 + 14 * jit(self.seed, i))
        p.lineTo(w / 2, h / 2)
        p.lineTo(-w / 2, h / 2)
        p.close()
        return p

    def draw(self, c, res, t):
        a = self.fade(t)
        u = 1.0 if self.t_in <= -1 else ease_out_cubic(ramp(t, self.t_in, 0.3))
        if a <= 0.01 or u <= 0:
            return
        c.save()
        c.translate(self.x + (1 - u) * 160, self.y - (1 - u) * 240)
        c.rotate(self.rot + (1 - u) * 6)
        pth = self.outline()
        r = pth.getBounds()
        soft_shadow(c, res, r, 0.45 * a, dx=26, dy=44, grow=0.04)
        lay = skia.Paint()
        lay.setAlphaf(a)
        c.saveLayer(r.makeOutset(30, 30), lay)
        c.drawPath(pth, paint(SLIP, 1.0))
        modulate(c, res, "paper", 512, r.makeOutset(30, 30), 900.0, ox=self.x * 0.3, oy=self.y * 0.3)
        rl = paint(RULE, 0.5, stroke=7)
        yy = -self.h / 2 + self.pady + capy(self.size, "pen") + 26
        while yy < self.h / 2 - 30:
            c.drawLine(-self.w / 2 + 20, yy, self.w / 2 - 20, yy, rl)
            yy += self.lh
        c.drawLine(-self.w / 2 + self.padx * 0.55, -self.h / 2 + 30, -self.w / 2 + self.padx * 0.55, self.h / 2,
                   paint((220, 120, 120), 0.5, stroke=7))
        mk = skia.Paint()
        mk.setBlendMode(skia.BlendMode.kDstIn)
        c.drawPath(pth, mk)
        for s, x0, y, w in self._layout():
            dtext(c, res, s, x0, y, self.size, "pen", paint(self.ink, 0.92), 0.0, "left")
        c.restore()
        c.restore()

    def text_rows(self, t):
        if t < self.t_in + 0.3 or self.fade(t) <= 0.3:
            return []
        return [(s, _corners(self.x, self.y, self.rot, x0, y - capy(self.size, "pen"), x0 + w, y))
                for s, x0, y, w in self._layout()]

    def texts_for_check(self, res):
        out = []
        for s, x0, y, w in self._layout():
            out.append((s, self.size, "pen", (self.x + x0 + w / 2, self.y + y)))
        return out


# ------------------------------------------------------------------ coins
def draw_coin(c, res, x, y, r, rgb, a=1.0, s=1.0, lift=0.0, grey=0.0, seed=1, kind="coin"):
    """A carrom coin seen from above: contact shadow, bevelled rim, turned ring grooves, lacquer highlight."""
    if a <= 0.01:
        return
    r = r * s
    rgb = mix(rgb, GREY_C, grey * 0.9)
    sh = 0.42 * a * (1 - 0.5 * grey)
    off = 0.16 * r + lift * 0.5
    c.drawCircle(x + off * 0.6, y + off, r * (1.02 + lift / 1200), paint((20, 10, 4), sh, blur=r * 0.16 + lift * 0.2))
    lay = skia.Paint()
    lay.setAlphaf(a)
    c.saveLayer(skia.Rect.MakeLTRB(x - r - 20, y - r - 20, x + r + 20, y + r + 20), lay)
    dark = mix(rgb, (0, 0, 0), 0.35)
    lite = mix(rgb, (255, 250, 240), 0.28)
    c.drawCircle(x, y, r, rad(x - r * 0.25, y - r * 0.3, r * 1.35, [lite, rgb, dark], [0.0, 0.55, 1.0]))
    gro = paint(mix(rgb, (0, 0, 0), 0.45), 0.5, stroke=max(4.0, r * 0.03))
    gro2 = paint(mix(rgb, (255, 255, 255), 0.35), 0.35, stroke=max(3.0, r * 0.02))
    rings = (0.82, 0.58, 0.34) if kind != "striker" else (0.86, 0.5)
    for k in rings:
        c.drawCircle(x, y, r * k, gro)
        c.drawCircle(x - r * 0.012, y - r * 0.018, r * k - r * 0.03, gro2)
    c.drawCircle(x, y, r * 0.97, paint(mix(rgb, (0, 0, 0), 0.5), 0.6, stroke=r * 0.06))
    c.drawCircle(x - r * 0.02, y - r * 0.03, r * 0.93, paint((255, 250, 240), 0.18 + 0.1 * (kind == "queen"),
                                                            stroke=r * 0.025))
    # the bulb's reflection on the lacquer
    c.drawOval(skia.Rect.MakeLTRB(x - r * 0.52, y - r * 0.62, x - r * 0.06, y - r * 0.36),
               paint((255, 252, 246), (0.22 if kind != "natural" else 0.14) * (1 - 0.7 * grey), blur=r * 0.07))
    if grey > 0:                                                  # a film of powder over a forgotten coin
        c.drawCircle(x, y, r, paint((236, 230, 220), 0.35 * grey, blur=r * 0.05))
    c.restore()


class Coin(It):
    """One coin that moves along keys [(t, x, y)] (eased between keys), wiping a clean trail through the powder.
    pocket=(px, py): the last key sinks into that pocket. label: printed type that travels beside the coin.
    grey=[(t0, t1, k)]: turns grey (k) from t0, back to colour at t1."""
    z = 40

    def __init__(self, keys, kind="black", r=COIN_R, t_in=-5.0, t_out=None, away=None, pocket=None, label=None,
                 label_size=300.0, label_side="right", label_t=None, label_font="lab", grey=None, trail=True,
                 drop_in=0.0, seed=1, group=None, sound=True, label_move_fade=False, label_stay=False):
        super().__init__(t_in, t_out, None, True)
        self.keys = sorted(keys)
        self.label_move_fade, self.label_stay = label_move_fade, label_stay
        mv = [t0 for (t0, x0, y0), (t1, x1, y1) in zip(self.keys, self.keys[1:]) if (x0, y0) != (x1, y1)]
        self.t_move = mv[0] if mv else 1e9
        self.kind, self.r, self.away, self.pocket = kind, r, away, pocket
        self.label, self.label_size, self.label_side, self.label_font = label, label_size, label_side, label_font
        self.label_t = t_in if label_t is None else label_t
        self.grey, self.trail, self.drop_in, self.seed, self.group, self.sound = grey or [], trail, drop_in, seed, \
            group, sound
        self.rgb = dict(black=BLACK_C, natural=NAT_C, queen=QUEEN_C, striker=STRIKER_C)[kind]
        xs = [k[1] for k in self.keys]
        ys = [k[2] for k in self.keys]
        lw = mw(label or "", label_size, label_font) + 600 if label else 0
        self.box = skia.Rect.MakeLTRB(min(xs) - r - 400 - lw, min(ys) - r - 400, max(xs) + r + 400 + lw, max(ys) + r + 400)

    def bounds(self, res):
        return self.box

    def pos(self, t):
        k = self.keys
        if t <= k[0][0]:
            return k[0][1], k[0][2]
        for (t0, x0, y0), (t1, x1, y1) in zip(k, k[1:]):
            if t < t1:
                u = (t - t0) / max(1e-6, t1 - t0)
                e = ease_out_cubic(u) if (x0, y0) != (x1, y1) else 0.0
                return x0 + (x1 - x0) * e, y0 + (y1 - y0) * e
        return k[-1][1], k[-1][2]

    def moving(self):
        return [(t0, t1) for (t0, x0, y0), (t1, x1, y1) in zip(self.keys, self.keys[1:]) if (x0, y0) != (x1, y1)]

    def cues(self):
        if not self.sound:
            return []
        out = []
        for t0, t1 in self.moving():
            out.append(("coin_slide", t0, 0.1, {"dur": t1 - t0, "size": self.r}))
        if self.pocket:
            out.append(("pocket", self.keys[-1][0] - 0.02, 0.1, {}))
        if self.drop_in > 0 and self.t_in > 0.2:
            out.append(("coin_drop", self.t_in + self.drop_in * 0.8, 0.1, {"size": self.r}))
        return out

    def grey_k(self, t):
        g = 0.0
        for t0, t1, k in self.grey:
            if t >= t0 and (t1 is None or t < t1):
                g = max(g, k * ease_in_out(ramp(t, t0, 0.9)))
            elif t1 is not None and t1 <= t < t1 + 0.5:
                g = max(g, k * (1 - ease_in_out(ramp(t, t1, 0.5))))
        return g

    def sink(self, t):
        """0..1 as the coin drops into its pocket (after the last key)."""
        if not self.pocket:
            return 0.0
        return ramp(t, self.keys[-1][0] - 0.06, 0.22)

    def draw_trail(self, c, res, t, a):
        if not self.trail:
            return
        p = skia.Path()
        started = False
        for (t0, x0, y0), (t1, x1, y1) in zip(self.keys, self.keys[1:]):
            if (x0, y0) == (x1, y1) or t < t0:
                continue
            xe, ye = (x1, y1) if t >= t1 else self.pos(t)
            if not started:
                p.moveTo(x0, y0)
                started = True
            else:
                p.lineTo(x0, y0)
            p.lineTo(xe, ye)
        if started:
            q = paint((150, 118, 74), 0.16 * a, stroke=self.r * 1.5)
            q.setBlendMode(skia.BlendMode.kMultiply)
            c.drawPath(p, q)

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        x, y = self.pos(t)
        sk = self.sink(t)
        self.draw_trail(c, res, t, a)
        if sk >= 1.0 and not (self.label_stay and self.label):
            return
        s = 1.0 - 0.45 * sk
        lift = 0.0
        ca = a * (1 - sk)
        if self.drop_in > 0 and self.t_in > -1:
            u = ramp(t, self.t_in, self.drop_in)
            lift = (1 - ease_out_cubic(u)) * 900
            s *= 1 + 0.25 * (1 - ease_out_cubic(u))
            ca *= min(1.0, u * 3)
        if sk < 1.0:
            draw_coin(c, res, x, y, self.r, self.rgb, ca, s, lift, self.grey_k(t), self.seed, self.kind)
        if self.label and t >= self.label_t:
            la = a * (1 - min(1.0, sk * 2)) * ease_out_cubic(ramp(t, self.label_t, 0.25))
            if self.label_move_fade:
                la *= 1 - ramp(t, self.t_move, 0.15)
            if self.label_stay:                                  # the label stays where the coin was, then fades
                la = a * ease_out_cubic(ramp(t, self.label_t, 0.25)) * (1 - ramp(t, self.t_move + 0.45, 0.3))
                x, y = self.keys[0][1], self.keys[0][2]
            lx, ly, al = self.label_xy(x, y)
            dtext(c, res, self.label, lx, ly, self.label_size, self.label_font, ink_paint(INK, 0.95 * la), 0.02, al)

    def label_xy(self, x, y):
        cy = y + capy(self.label_size, self.label_font) / 2
        g = self.r + 120
        if self.label_side == "right":
            return x + g, cy, "left"
        if self.label_side == "left":
            return x - g, cy, "right"
        if self.label_side == "below":
            return x, y + g + capy(self.label_size, self.label_font), "center"
        return x, y - g, "center"

    def text_rows(self, t):
        if not self.label or t < self.label_t + 0.25 or self.fade(t) <= 0.3:
            return []
        if self.label_stay:
            if t > self.t_move + 0.6:
                return []
            x, y = self.keys[0][1], self.keys[0][2]
        else:
            if self.sink(t) > 0.3 or (self.label_move_fade and t > self.t_move + 0.08):
                return []
            x, y = self.pos(t)
        lx, ly, al = self.label_xy(x, y)
        w = mw(self.label, self.label_size, self.label_font, 0.02)
        x0 = lx - w / 2 if al == "center" else lx - w if al == "right" else lx
        return [(self.label, [(x0, ly - capy(self.label_size, self.label_font)), (x0 + w, ly - capy(self.label_size, self.label_font)),
                              (x0, ly), (x0 + w, ly)])]

    def texts_for_check(self, res):
        if not self.label:
            return []
        x, y = self.keys[0][1], self.keys[0][2]
        lx, ly, al = self.label_xy(x, y)
        return [(self.label, self.label_size, self.label_font, (lx, ly))]


class CoinGrid(It):
    """The 47 coins of FY26's gross sales (1 coin = Rs 100 crore), dropped onto the board together at t_in."""
    z = 40

    def __init__(self, pts, r, t_in, rgb=QUEEN_C, t_out=None, away=None, spread=0.22):
        super().__init__(t_in, t_out, None, True)
        self.pts, self.r, self.rgb, self.away, self.spread = pts, r, rgb, away, spread
        xs = [p[0] for p in pts]
        ys = [p[1] for p in pts]
        self.box = skia.Rect.MakeLTRB(min(xs) - r - 600, min(ys) - r - 600, max(xs) + r + 600, max(ys) + r + 600)

    def bounds(self, res):
        return self.box

    def cues(self):
        return [("coins", self.t_in + 0.12, 0.1, {"n": len(self.pts)})]

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or t < self.t_in:
            return
        for i, (x, y) in enumerate(self.pts):
            d = self.spread * ((i * 7) % len(self.pts)) / len(self.pts)
            u = ramp(t, self.t_in + d, 0.28)
            if u <= 0:
                continue
            e = ease_out_cubic(u)
            draw_coin(c, res, x, y, self.r, self.rgb, a * min(1.0, u * 3), 1 + 0.25 * (1 - e), (1 - e) * 700, 0.0, i,
                      "queen")


class Wedge(It):
    """A 22% wedge of one coin (the reported 2022 price of the name), with the rest of the coin as a dashed ghost."""
    z = 40

    def __init__(self, x, y, r, frac, t_in, t_out=None, away=None):
        super().__init__(t_in, t_out, None, True)
        self.x, self.y, self.r, self.frac, self.away = x, y, r, frac, away

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.r - 400, self.y - self.r - 400, self.x + self.r + 400, self.y + self.r + 400)

    def draw(self, c, res, t):
        a = self.fade(t) * ease_out_cubic(ramp(t, self.t_in, 0.3))
        if a <= 0.01:
            return
        x, y, r = self.x, self.y, self.r
        ghost = ink_paint(INK, 0.55 * a)
        ghost.setStyle(skia.Paint.kStroke_Style)
        ghost.setStrokeWidth(16)
        ghost.setPathEffect(skia.DashPathEffect.Make([48.0, 36.0], 0.0))
        c.drawCircle(x, y, r, ghost)
        wp = skia.Path()
        wp.moveTo(x, y)
        wp.arcTo(skia.Rect.MakeLTRB(x - r, y - r, x + r, y + r), -90, 360 * self.frac, False)
        wp.close()
        c.drawPath(wp.makeOffset(r * 0.1, r * 0.16) if hasattr(wp, "makeOffset") else wp, paint((20, 10, 4), 0.3 * a, blur=r * 0.12))
        c.save()
        c.clipPath(wp, skia.ClipOp.kIntersect, True)
        draw_coin(c, res, x, y, r, QUEEN_C, a, 1.0, 0.0, 0.0, 3, "queen")
        c.restore()
        c.drawPath(wp, paint(mix(QUEEN_C, (0, 0, 0), 0.4), 0.8 * a, stroke=10))


# ------------------------------------------------------------------ marks
class Pen(It):
    """Red wax pencil: 'box' (x, y = centre; w, h), 'ring' (ellipse), 'under' (line from x-w/2 to x+w/2 at y),
    'arrow' (pts = [(x, y), ...]); drawn on over dur."""
    z = 48

    def __init__(self, kind, x=0.0, y=0.0, w=0.0, h=0.0, t_in=0.0, dur=0.45, width=34.0, rgb=RPEN, pts=None,
                 t_out=None, away=None, rot=0.0, seed=3):
        super().__init__(t_in, t_out, None, True)
        self.kind, self.x, self.y, self.w, self.h, self.dur, self.width, self.rgb = kind, x, y, w, h, dur, width, rgb
        self.pts, self.away, self.rot, self.seed = pts, away, rot, seed
        self.path = self._path()
        self.box = self.path.getBounds().makeOutset(300, 300)

    def _path(self):
        p = skia.Path()
        k, x, y, w, h = self.kind, self.x, self.y, self.w, self.h
        if k == "box":
            pts = [(x - w / 2, y - h / 2), (x + w / 2 + 30, y - h / 2 - 10), (x + w / 2, y + h / 2 + 20),
                   (x - w / 2 - 20, y + h / 2), (x - w / 2 + 10, y - h / 2 - 40), (x - w / 2 + 160, y - h / 2 - 30)]
            p.moveTo(*pts[0])
            for q in pts[1:]:
                p.lineTo(*q)
        elif k == "ring":
            n = 48
            for i in range(n + 6):
                a = 2 * math.pi * i / n - 2.2
                rr = 1 + 0.03 * jit(self.seed, i) + 0.04 * (i / n)
                q = (x + w / 2 * rr * math.cos(a), y + h / 2 * rr * math.sin(a))
                (p.moveTo if i == 0 else p.lineTo)(*q)
        elif k == "under":
            p.moveTo(x - w / 2, y + 10)
            p.quadTo(x, y - 25, x + w / 2, y + 5)
        elif k == "arrow":
            pts = self.pts
            p.moveTo(*pts[0])
            for q in pts[1:]:
                p.lineTo(*q)
            (x1, y1), (x0, y0) = pts[-1], pts[-2]
            d = math.hypot(x1 - x0, y1 - y0)
            ux, uy = (x1 - x0) / d, (y1 - y0) / d
            for s_ in (-1, 1):
                p.moveTo(x1, y1)
                p.lineTo(x1 - ux * 220 + s_ * uy * 140, y1 - uy * 220 - s_ * ux * 140)
        return p

    def bounds(self, res):
        return self.box

    def cues(self):
        return [("pencil", self.t_in, 0.1, {"dur": self.dur})] if self.t_in > 0.2 else []

    def draw(self, c, res, t):
        a = self.fade(t)
        u = ease_in_out(ramp(t, self.t_in, self.dur))
        if a <= 0.01 or u <= 0:
            return
        from engine import partial_path
        seg = partial_path(self.path, u)
        p = paint(self.rgb, 0.85 * a, stroke=self.width)
        p.setBlendMode(skia.BlendMode.kMultiply)
        c.drawPath(seg, p)
        p2 = paint(mix(self.rgb, (255, 255, 255), 0.2), 0.45 * a, stroke=self.width * 0.45)
        c.save()
        c.translate(6, -5)
        c.drawPath(seg, p2)
        c.restore()


class StampMark(It):
    """A red rubber stamp slammed onto the board: a bordered box of distressed type."""
    z = 55

    def __init__(self, text, x, y, size, t_in, rot=-8.0, t_out=None, away=None, rgb=INK):
        super().__init__(t_in, t_out, None, True)
        self.text, self.x, self.y, self.size, self.rot, self.away, self.rgb = text, x, y, size, rot, away, rgb
        self.w = mw(text, size, "head", 0.06) + size * 0.9
        self.h = capy(size, "head") + size * 0.75

    def bounds(self, res):
        m = max(self.w, self.h)
        return skia.Rect.MakeLTRB(self.x - m, self.y - m, self.x + m, self.y + m)

    def cues(self):
        return [("stamp", self.t_in, 0.9, {})]

    def shakes(self):
        return [(self.t_in, 12.0, 0.3)]

    def draw(self, c, res, t):
        a = self.fade(t)
        u = ramp(t, self.t_in, 0.12)
        if a <= 0.01 or u <= 0:
            return
        s = 1.35 - 0.35 * ease_out_cubic(u)
        c.save()
        c.translate(self.x, self.y)
        c.rotate(self.rot)
        c.scale(s, s)
        r = skia.Rect.MakeLTRB(-self.w / 2, -self.h / 2, self.w / 2, self.h / 2)
        lay = skia.Paint()
        lay.setAlphaf(a * min(1.0, u * 2))
        c.saveLayer(r.makeOutset(80, 80), lay)
        c.drawRoundRect(r.makeOffset(30, 50), 40, 40, paint((0, 0, 0), 0.35, blur=40))
        c.drawRoundRect(r, 40, 40, paint(SLIP, 0.96))
        c.drawRoundRect(r, 40, 40, paint(self.rgb, 0.95, stroke=self.size * 0.09))
        dtext(c, res, self.text, 0, capy(self.size, "head") / 2, self.size, "head", paint(self.rgb, 0.97), 0.06, "center")
        wear = res.wear()
        wp = skia.Paint()
        wp.setBlendMode(skia.BlendMode.kDstOut)
        c.drawImageRect(wear, r.makeOutset(40, 40), SAMPLING, wp)
        c.restore()
        c.restore()

    def text_rows(self, t):
        if t < self.t_in + 0.12 or self.fade(t) <= 0.3:
            return []
        w = mw(self.text, self.size, "head", 0.06)
        return [(self.text, _corners(self.x, self.y, self.rot, -w / 2, -capy(self.size, "head") / 2, w / 2,
                                     capy(self.size, "head") / 2))]

    def texts_for_check(self, res):
        return [(self.text, self.size, "head", (self.x, self.y))]


class Routes(It):
    """Red dashed routes drawn on from the centre to the four corners (the distribution network)."""
    z = 18

    def __init__(self, r0, r1, t_in, dur=0.6, t_out=None, away=None, stagger=0.1):
        super().__init__(t_in, t_out, None, True)
        self.r0, self.r1, self.dur, self.away, self.stagger = r0, r1, dur, away, stagger

    def bounds(self, res):
        return skia.Rect.MakeLTRB(-self.r1 - 800, -self.r1 - 800, self.r1 + 800, self.r1 + 800)

    def cues(self):
        return [("route", self.t_in, 0.1, {"dur": self.dur})]

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        for i, ang in enumerate((-135, -45, 45, 135)):
            u = ease_out_cubic(ramp(t, self.t_in + i * self.stagger, self.dur))
            if u <= 0:
                continue
            ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
            r_end = self.r0 + (self.r1 - self.r0) * u
            p = ink_paint(RED, 0.9 * a)
            p.setStyle(skia.Paint.kStroke_Style)
            p.setStrokeWidth(70)
            p.setStrokeCap(skia.Paint.kRound_Cap)
            p.setPathEffect(skia.DashPathEffect.Make([220.0, 160.0], 0.0))
            c.drawLine(self.r0 * ca, self.r0 * sa, r_end * ca, r_end * sa, p)
            hx, hy = r_end * ca, r_end * sa
            h = skia.Path()
            h.moveTo(hx + ca * 260, hy + sa * 260)
            h.lineTo(hx - sa * 200, hy + ca * 200)
            h.lineTo(hx + sa * 200, hy - ca * 200)
            h.close()
            c.drawPath(h, ink_paint(RED, 0.92 * a))


class Plants(It):
    """Twelve little printed factory marks (greenfield plants in 12 states), appearing one after another."""
    z = 16

    def __init__(self, x, y, n, t_in, size=300.0, gap=90.0, per_row=6, t_out=None, away=None, step=0.05):
        super().__init__(t_in, t_out, None, True)
        self.x, self.y, self.n, self.size, self.gap, self.per_row, self.away, self.step = x, y, n, size, gap, per_row, \
            away, step
        self.wtot = per_row * size + (per_row - 1) * gap

    def bounds(self, res):
        rows = math.ceil(self.n / self.per_row)
        return skia.Rect.MakeLTRB(self.x - self.wtot / 2 - 300, self.y - 300,
                                  self.x + self.wtot / 2 + 300, self.y + rows * (self.size + self.gap) + 300)

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        s = self.size
        for i in range(self.n):
            u = ramp(t, self.t_in + i * self.step, 0.15)
            if u <= 0:
                continue
            r_, k = divmod(i, self.per_row)
            x0 = self.x - self.wtot / 2 + k * (s + self.gap)
            y1 = self.y + r_ * (s + self.gap) + s
            p = skia.Path()                                       # a saw-tooth roof, a chimney
            p.moveTo(x0, y1)
            p.lineTo(x0, y1 - s * 0.55)
            for j in range(3):
                xa = x0 + s * 0.2 * j
                p.lineTo(xa + s * 0.2, y1 - s * 0.78)
                p.lineTo(xa + s * 0.2, y1 - s * 0.55)
            p.lineTo(x0 + s * 0.74, y1 - s * 0.55)
            p.lineTo(x0 + s * 0.74, y1 - s)
            p.lineTo(x0 + s * 0.92, y1 - s)
            p.lineTo(x0 + s * 0.92, y1 - s * 0.55)
            p.lineTo(x0 + s, y1 - s * 0.55)
            p.lineTo(x0 + s, y1)
            p.close()
            c.save()
            sc = 0.6 + 0.4 * ease_out_cubic(u)
            c.translate(x0 + s / 2, y1)
            c.scale(sc, sc)
            c.translate(-(x0 + s / 2), -y1)
            c.drawPath(p, ink_paint(INK, 0.9 * a * min(1.0, u * 2)))
            c.restore()


class Bottle(Item):
    """A generic glass soda bottle lying on the rug beside the board (no label, no mark), and a loose crown cap."""
    z = -90

    def __init__(self, x, y, rot, L=3600.0):
        super().__init__(-5.0, None, None, False)
        self.x, self.y, self.rot, self.L = x, y, rot, L

    def bounds(self, res):
        m = self.L
        return skia.Rect.MakeLTRB(self.x - m, self.y - m, self.x + m + 900, self.y + m + 900)

    def draw(self, c, res, t):
        L = self.L
        R = L * 0.17
        c.save()
        c.translate(self.x, self.y)
        c.rotate(self.rot)
        p = skia.Path()                                           # body along +x: base at 0, lip at L
        p.moveTo(0, -R)
        p.lineTo(L * 0.5, -R)
        p.cubicTo(L * 0.62, -R, L * 0.66, -R * 0.4, L * 0.8, -R * 0.34)
        p.lineTo(L * 0.97, -R * 0.34)
        p.lineTo(L * 0.97, R * 0.34)
        p.lineTo(L * 0.8, R * 0.34)
        p.cubicTo(L * 0.66, R * 0.4, L * 0.62, R, L * 0.5, R)
        p.lineTo(0, R)
        p.close()
        c.drawPath(p.makeOffset(R * 0.35, R * 0.55) if hasattr(p, "makeOffset") else p, paint((0, 0, 0), 0.45, blur=R * 0.4))
        c.drawPath(p, lin(0, -R, 0, R, [(52, 30, 18), (86, 50, 30), (40, 22, 14)], [0.0, 0.45, 1.0]))
        c.drawPath(p, paint((255, 240, 220), 0.18, stroke=20))
        c.drawRect(skia.Rect.MakeLTRB(L * 0.04, -R * 0.62, L * 0.55, -R * 0.42), paint((255, 250, 240), 0.22, blur=30))
        c.drawRect(skia.Rect.MakeLTRB(L * 0.66, -R * 0.24, L * 0.93, -R * 0.14), paint((255, 250, 240), 0.2, blur=16))
        # the crown cap (plain red, fluted edge) on the lip
        cap_ = skia.Path()
        cx = L * 0.99
        cap_.addRect(skia.Rect.MakeLTRB(cx - 40, -R * 0.42, cx + 70, R * 0.42))
        c.drawPath(cap_, paint((176, 30, 28), 1.0))
        c.drawPath(cap_, paint((90, 10, 8), 0.8, stroke=10))
        c.restore()
        # a loose cap on the rug
        x, y, r = self.x + L * 0.6, self.y + L * 0.5, 190.0
        c.drawCircle(x + 30, y + 50, r, paint((0, 0, 0), 0.4, blur=40))
        fl = skia.Path()
        for i in range(43):
            a = 2 * math.pi * i / 42
            rr = r * (1.0 if i % 2 == 0 else 0.9)
            (fl.moveTo if i == 0 else fl.lineTo)(x + rr * math.cos(a), y + rr * math.sin(a))
        fl.close()
        c.drawPath(fl, paint((170, 28, 26), 1.0))
        c.drawCircle(x, y, r * 0.72, paint((206, 60, 52), 1.0))
        c.drawCircle(x - r * 0.2, y - r * 0.25, r * 0.3, paint((255, 240, 230), 0.25, blur=20))


class Light(Item):
    """One bulb above the board's centre: everything multiplied down towards the edges (warm at the centre)."""
    z = 80

    def __init__(self, r=17000.0):
        super().__init__(-5.0, None, None, False)
        self.r = r

    def draw(self, c, res, t):
        v = res.view
        mp = skia.Paint()
        mp.setBlendMode(skia.BlendMode.kMultiply)
        c.saveLayer(v, mp)
        c.drawRect(v, paint((118, 104, 96), 1.0))
        c.drawRect(v, rad(0, 0, self.r, [(255, 250, 238), (252, 242, 226), (226, 212, 198), (170, 154, 146),
                                         (118, 104, 96)], [0.0, 0.35, 0.6, 0.85, 1.0]))
        c.restore()


class Band(Item):
    """Bottom: from y down, the board in deep shade (opaque: nothing behind the captions). Top: a faint shade."""
    z = 95

    def __init__(self, y, top, soft=0.022):
        super().__init__(-5.0, None, None, False)
        self.y, self.top, self.soft = y, top, soft

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, Hh = size.width(), size.height()
        c.save()
        c.resetMatrix()
        if self.top:
            y0, y1 = math.ceil(Hh * (self.y + self.soft / 2)), math.floor(Hh * (self.y - self.soft / 2))
            r = skia.Rect.MakeLTRB(0, 0, W, y0)
            c.saveLayer(r, None)
            c.drawRect(r, lin(0, 0, 0, y0, [(0, 0, 0, 110), (0, 0, 0, 0)]))
        else:
            y0, y1 = math.floor(Hh * (self.y - self.soft / 2)), math.ceil(Hh * (self.y + self.soft / 2))
            r = skia.Rect.MakeLTRB(0, y0, W, Hh)
            c.saveLayer(r, None)
            c.drawRect(r, paint((18, 14, 12), 1.0))
            c.drawRect(r, lin(0, y0, 0, Hh, [(40, 30, 24, 255), (14, 11, 10, 255), (6, 5, 5, 255)], [0.0, 0.4, 1.0]))
        mk = lin(0, y0, 0, y1, [(0, 0, 0, 0), (0, 0, 0, 255)])
        mk.setBlendMode(skia.BlendMode.kDstIn)
        mk.setAntiAlias(False)
        c.drawRect(skia.Rect.MakeLTRB(0, min(y0, y1) - 2, W, max(y0, y1)), mk)
        c.restore()
        c.restore()


class Disclaimer(Item):
    """The fixed lines just under the scene, all film long, in light type on the shaded band."""
    z = 97

    def __init__(self, lines, frac_y=0.684, size_frac=0.0152, gap=0.022):
        super().__init__(-5.0, None, None, False)
        self.lines, self.fy, self.fs, self.gap = lines, frac_y, size_frac, gap

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, Hh = size.width(), size.height()
        c.save()
        c.resetMatrix()
        fs = min([Hh * self.fs] + [fit(s, 0.76 * W, "labm", 0.03) for s in self.lines])
        for i, s in enumerate(self.lines):
            x, y = 0.465 * W, Hh * (self.fy + i * self.gap)
            dtext(c, res, s, x, y, fs, "labm", paint((0, 0, 0), 0.6, blur=fs * 0.2), 0.03, "center")
            dtext(c, res, s, x, y, fs, "labm", paint((238, 232, 222), 0.96), 0.03, "center")
        c.restore()


# ------------------------------------------------------------------ the film
def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    BOARD.make()
    look = dict(board="charcoal.png", bg=BG, grade=(1.0, 0.995, 0.985), grain=0.014, glow=0.08, vignette=0.36,
                curve=0.1, dim=DIM)
    film = Film(dur, fps=30, look=look)
    kit.use_look("night")
    film.fade_in, film.fade_out = 0.0, 0.0                       # the last frame IS the first frame
    film.room_tone = []
    add = film.add
    film._frames = []

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.12, zmax=1.6, radius=None):
        zw, zh = (RIGHT_F - LEFT_F) * FW / (x1 - x0), (BOT_F - TOP_F) * FH / (y1 - y0)
        z = min(zmax, zw, zh) * k
        film._frames.append((round(t, 2), round(zw, 3), round(zh, 3)))
        cx = (x0 + x1) / 2 + (0.5 - (LEFT_F + RIGHT_F) / 2) * FW / z
        cy = (y0 + y1) / 2 + (0.5 - (TOP_F + BOT_F) / 2) * FH / z
        film.cam(t, cx, cy, z, rot)
        lx, ly = light or ((x0 + x1) / 2, (y0 + y1) / 2)
        film.focus(t, lx, ly, radius or 1.0 * FH / z, strength)
        return z

    add(Surface())
    add(Bottle(-S - FRAME - 2600, S - 1800, 118.0))

    # ------------------------------------------------------------ word times
    w1 = dict(tt=W(1, "twenty-two crore"), rel=W(1, "Reliance"), old=W(1, "old"), campa=W(1, "Campa."))
    w2 = dict(began=W(2, "began"), nine=W(2, "nineteen"), coca=W(2, "Coca-Cola"), quit=W(2, "quit"),
              india=W(2, "India"), share=W(2, "share"), formula=W(2, "formula."))
    w3 = dict(campa=W(3, "Campa,"), bottler=W(3, "bottler,"), filled=W(3, "filled"), gap=W(3, "gap."))
    w4 = dict(nine=W(4, "nineteen"), coke=W(4, "Coke"), ret=W(4, "returned"), bought=W(4, "bought"),
              thumbs=W(4, "Thumbs"), sister=W(4, "sister"), brands=W(4, "brands."))
    w5 = dict(campa=W(5, "Campa"), faded=W(5, "faded"), away=W(5, "away."))
    w6 = dict(tt=W(6, "twenty-three"), rel=W(6, "relaunched"), low=W(6, "low"), huge=W(6, "huge"),
              dist=W(6, "distribution"), net=W(6, "network."))
    w7 = dict(rep=W(7, "reported"), tt=W(7, "twenty-two"), only=W(7, "only"), name=W(7, "name;"), new=W(7, "new"),
              plants=W(7, "plants"), far=W(7, "far"), more=W(7, "more."))
    w8 = dict(year=W(8, "year"), March=W(8, "March"), gross=W(8, "gross"), campa=W(8, "Campa"), four=W(8, "four"),
              crore=W(8, "crore"))
    w9 = dict(sales=W(9, "sales,"), not_=W(9, "not"), profit=W(9, "profit."))
    w10 = dict(rel=W(10, "Reliance"), india=W(10, "India's"), fourth=W(10, "fourth-largest"), brand=W(10, "brand."))
    w11 = dict(old=W(11, "Old"), memory=W(11, "memory."), price=W(11, "Price"), reach=W(11, "reach"),
               wake=W(11, "wake"))

    t_A = dur - 0.62                                             # the glide home lands on frame 0
    t_reset = t_A - 0.9                                          # everything added after frame 0 fades from here

    # ============================================================ A  THE HOOK (frame 0; line 1): bottom field
    awayA = [(L(2) + 0.35, L(7) - 0.1), (W(8, "gross") - 0.4, L(11) + 0.2)]
    CWA = 4600.0
    k_s = 300.0
    yA0 = 2250.0
    y_k = yA0 + capy(k_s, "head")
    add(Print(F.A_KICK, 0, y_k, k_s, "heads", INK, group="A_k", away=awayA, track=0.06))
    n_s = min(1300.0, fit(F.BUY_TXT, CWA, "head", 0.02))
    y_n = y_k + 200 + capy(n_s, "head")
    add(Print(F.BUY_TXT, 0, y_n, n_s, "head", RED, group="A_n", away=awayA))
    tg_s = 340.0
    y_tg = y_n + 150 + capy(tg_s, "lab")
    add(Print(F.A_TAG, 0, y_tg, tg_s, "heads", INK, group="A_t", away=awayA, track=0.06))
    q_s = min(700.0, fit(F.A_Q[1], CWA, "head"), fit(F.A_Q[0], CWA, "head"))
    y_q1 = y_tg + 330 + capy(q_s, "head")
    y_q2 = y_q1 + q_s * 1.0
    awayQ = [(L(2) + 0.35, None)]
    awayQ = [(L(2) + 0.35, L(11) + 0.2)]
    add(Print(F.A_Q[0], 0, y_q1, q_s, "head", INK, group="A_q", away=awayQ))
    add(Print(F.A_Q[1], 0, y_q2, q_s, "head", INK, group="A_q", away=awayQ))
    bA = (-CWA / 2 - 150, -900, CWA / 2 + 150, y_q2 + 150)
    assert y_q2 < S - 2000 - 80, y_q2                             # above the bottom baselines

    # ============================================================ the queen (Campa): centre -> B -> centre
    qB = (-5000.0, -5000.0)                                       # the gap the black coin leaves (B)
    t_q_go = w3["campa"] - 0.55
    t_q_in = w3["campa"] + 0.35
    t_q_home0 = w6["rel"] - 0.25
    t_q_home1 = w6["rel"] + 0.75
    queen = Coin([(-5, 0.0, 0.0), (t_q_go, 0.0, 0.0), (t_q_in, *qB), (t_q_home0, *qB), (t_q_home1, 0.0, 0.0)],
                 "queen", COIN_R, seed=7, grey=[(w5["faded"] - 0.15, t_q_home0 + 0.1, 1.0)])
    add(queen)

    # ============================================================ B  1977 AND 1993 (lines 2-5): the top-left corner
    # line 2: the black coin (COCA-COLA) slides into the pocket; 1977; the terms
    tB = L(2) - 0.3
    coke0 = qB
    t_quit = w2["quit"] - 0.05
    t_sink = t_quit + 0.75
    lab_s = 420.0
    coke = Coin([(-5, *coke0), (t_quit, *coke0), (t_sink, -PK, -PK)], "black", COIN_R, t_in=tB - 0.6, pocket=(-PK, -PK),
                label=F.B_COKE, label_size=lab_s, label_side="right", label_t=L(2) + 0.35, label_font="head",
                seed=2, t_out=L(4), label_stay=True)
    add(coke)
    xB = -3500.0                                                  # the column of type under the corner
    yr_s = 1400.0
    y_yr = -2850.0                                                # under the corner arrow's crescent
    add(Print(F.B_YEAR, xB, y_yr, yr_s, "head", RED, t_in=w2["nine"] - 0.05, t_out=L(4) - 0.05))
    add(Print(F.B_LEFT, -6950, -7350, 400.0, "head", INK, align="left", t_in=t_sink - 0.05, t_out=L(3) - 0.1))
    add(Slip([F.B_TERMS[0], F.B_TERMS[1], F.B_TERMS_SRC], xB, -1850, t_in=w2["share"] - 0.2, rot=-1.0, size=270.0,
             t_out=L(3) - 0.1))
    # line 3: the queen glides into the gap; CAMPA and who made it
    q_lab_y = qB[1] + capy(440, "head") / 2
    add(Print(F.B_CAMPA, qB[0] + COIN_R + 120, q_lab_y, 440.0, "head", RED, align="left", t_in=w3["campa"] + 0.1,
              t_out=w6["rel"] - 0.3))
    add(Print(F.B_PURE[0], xB, -2330, 430.0, "heads", INK, t_in=w3["bottler"] - 0.25, t_out=L(4) - 0.05, track=0.03))
    add(Print(F.B_PURE[1], xB, -1890, 380.0, "heads", INK, t_in=w3["bottler"] - 0.1, t_out=L(4) - 0.05, track=0.03))
    add(Slip([F.B_PURE_SRC], xB, -1330, t_in=w3["filled"] - 0.1, rot=0.8, size=260.0, t_out=L(4) - 0.05))
    # line 4: 1993: the striker (COCA-COLA IS BACK) pockets THUMS UP, LIMCA, GOLD SPOT along the top rail
    tC = L(4) - 0.3
    tCout = L(5) - 0.2
    y_rail = -7050.0
    t_shot0 = w4["ret"] - 0.05
    t_hit = t_shot0 + 0.3
    t_b = w4["bought"] - 0.05
    ppts = [(-5950.0, y_rail), (-4400.0, y_rail), (-2850.0, y_rail)]
    for i, (name, (px, py)) in enumerate(zip(F.PARLE, ppts)):
        t0 = max(t_hit + 0.05, t_b) + 0.22 * i
        t1 = t0 + 0.42 + 0.12 * i
        add(Coin([(-5, px, py), (t0, px, py), (t1, -PK, -PK)], "natural", COIN_R, t_in=L(4) - 0.1 + 0.08 * i,
                 pocket=(-PK, -PK), label=name, label_size=360.0, label_side="above", label_t=L(4) + 0.15 + 0.12 * i,
                 label_font="head", seed=10 + i, drop_in=0.25, label_move_fade=True))
    striker0 = (-1500.0, y_rail)
    add(Coin([(-5, *striker0), (t_shot0, *striker0), (t_hit, -2250.0, y_rail), (t_hit + 0.45, -1900.0, y_rail)],
             "striker", STRIKER_R, t_in=tC - 0.1, seed=20, t_out=tCout, drop_in=0.25))
    add(Print(F.C_STRIKER[0], striker0[0], y_rail + STRIKER_R + 130 + capy(360, "head"), 360.0, "head", INK,
              t_in=w4["coke"] - 0.15, t_out=tCout))
    add(Print(F.C_STRIKER[1], striker0[0], y_rail + STRIKER_R + 130 + capy(360, "head") + 430, 360.0, "head", INK,
              t_in=w4["coke"] - 0.05, t_out=tCout))
    add(Print(F.C_YEAR, xB, y_yr, yr_s, "head", RED, t_in=w4["nine"] - 0.05, t_out=tCout))
    add(Print(F.C_BOUGHT, xB, -2330, 430.0, "head", INK, t_in=w4["sister"] - 0.2, t_out=tCout))
    add(Slip([F.C_SRC], xB, -1750, t_in=w4["brands"] - 0.15, rot=-0.8, size=260.0, t_out=tCout))
    # line 5: the queen greys (Campa faded)
    t_fade = w5["faded"] - 0.1
    add(Print(F.C_FADE.split(F.DOT)[0], xB, -3300, 500.0, "head", INK, t_in=t_fade, t_out=L(6) - 0.1))
    add(Print(F.PLANT_SHUT, xB, -3300 + 620, 500.0, "head", INK, t_in=t_fade + 0.08, t_out=L(6) - 0.1))
    add(Slip([F.C_FADE_SRC], xB, -2000, t_in=t_fade + 0.2, rot=1.0, size=260.0, t_out=L(6) - 0.1))
    bB = (-7900, -7900, -700, -1050)
    bB5 = (-6500, -6400, -1500, -1500)

    # ============================================================ D  the relaunch (line 6): the centre
    tDout = E(6) - 0.05
    add(Print(F.D_YEAR, 0, -2800, 500.0, "head", INK, t_in=w6["tt"] - 0.1, t_out=tDout))
    add(Print(F.D_FLAV, 0, -2220, 420.0, "heads", INK, t_in=w6["rel"] + 0.2, t_out=tDout, track=0.06))
    add(Slip([F.D_PRICE[0] + "  " + F.D_PRICE[1], F.D_PRICE_SRC], 1450, 2350, t_in=w6["low"] - 0.1, rot=2.0,
             size=300.0, t_out=tDout))
    add(Routes(1900.0, 5600.0, w6["dist"] - 0.1, dur=0.55, t_out=tDout))
    bD = (-3200, -3300, 4600, 2200)

    # ============================================================ A' what Rs 22 crore bought (line 7)
    t_A7out = w8["gross"] - 0.4
    bw = mw(F.BUY_TXT, n_s, "head", 0.02)
    t_box = w7["only"] - 0.1
    add(Pen("box", 0, y_n - capy(n_s, "head") / 2 - 20, bw + 300, capy(n_s, "head") + 150, t_in=t_box, dur=0.4,
            t_out=t_A7out))
    y_nm = y_q1
    add(Print(F.D_NAME, 0, y_tg + 250 + capy(360, "head"), 360.0, "head", RED, t_in=w7["name"] - 0.15,
              t_out=t_A7out))
    y_pl = y_tg + 250 + capy(360, "head") + 250
    t_pl = w7["plants"] - 0.15
    add(Plants(0, y_pl, F.PLANT_STATES, t_pl, size=300.0, gap=110.0, per_row=12, t_out=t_A7out))
    add(Print(F.D_PLANTS[0] + " " + F.D_PLANTS[1], 0, y_pl + 300 + 180 + capy(330, "head"), 330.0, "head", INK,
              t_in=t_pl + 0.1, t_out=t_A7out))
    add(Slip([F.D_PLANTS_SRC], 0, y_pl + 300 + 180 + capy(330, "head") + 420, t_in=t_pl + 0.3, size=200.0, rot=-1.0,
             align="center", t_out=t_A7out))
    bA7 = (-CWA / 2 - 150, y_k - 500, CWA / 2 + 150, y_pl + 1500)

    # ============================================================ E  FY26 TO SCALE (lines 8, 9): the left field
    GC = F.GRID_COLS
    GR = math.ceil(F.SALES_COINS / GC)
    pitch, cr = 440.0, 200.0
    gx0 = -5100.0                                                # centre of column 0
    gy0 = -600.0                                                 # centre of row 0
    pts = [(gx0 + (i % GC) * pitch, gy0 + (i // GC) * pitch) for i in range(F.SALES_COINS)]
    assert len(pts) == 47 and F.SALES_COINS * F.COIN_CR == F.SALES_CR
    assert gx0 + (GC - 1) * pitch + cr < -1740 - 60              # the grid stays clear of the centre circle
    t_sales = w8["four"] - 0.04
    tEout = t_reset
    x_e0 = gx0 - cr
    x_e1 = gx0 + (GC - 1) * pitch + cr                           # the column's right edge
    CWE = x_e1 - x_e0
    n8 = min(1000.0, fit(F.SALES_NUM + " ", CWE * 0.74, "head", 0.02))
    y_n8 = gy0 - cr - 360
    add(Print(F.SALES_NUM, x_e0, y_n8, n8, "head", RED, align="left", t_in=w8["gross"] - 0.2, q=F.SALES_Q,
              t_on=t_sales, t_out=tEout))
    wnum = mw(F.SALES_NUM + " ", n8, "head", 0.02)
    cr_s = min(470.0, fit("CRORE", CWE - wnum - 40, "head", 0.02))
    add(Print("CRORE", x_e0 + wnum, y_n8, cr_s, "head", RED, align="left", t_in=w8["gross"] - 0.2, t_out=tEout))
    gl_s = min(380.0, fit(F.E_LABEL, CWE, "heads", 0.04))
    y_gl = y_n8 - capy(n8, "head") - 190
    add(Print(F.E_LABEL, x_e0, y_gl, gl_s, "heads", INK, align="left", t_in=w8["gross"] - 0.1, t_out=tEout, track=0.04))
    add(CoinGrid(pts, cr, t_sales, t_out=tEout))
    y_gb = gy0 + (GR - 1) * pitch + cr
    # the key (printed before the figure lands, so the frame is never empty): one coin = Rs 100 crore, to scale
    t_key = w8["gross"] + 0.1
    y_key = y_gb + 190 + cr
    tx = gx0 + cr + 130
    k_s = min(420.0, fit(F.E_KEY, x_e1 - tx, "head", 0.02))
    add(Coin([(-5, gx0, y_key)], "queen", cr, t_in=t_key, t_out=tEout, seed=31, trail=False, drop_in=0.25, sound=False))
    add(Print(F.E_KEY, tx, y_key + capy(k_s, "head") / 2, k_s, "head", INK, align="left",
              t_in=t_key + 0.1, t_out=tEout))
    # the reported 2022 price of the name, on the same scale: a 22% wedge of one coin
    y_wd = y_key + 2 * cr + 170
    add(Wedge(gx0, y_wd, cr, F.BUY_FRAC, t_sales + 0.9, t_out=tEout))
    w_s = min(420.0, fit(F.E_SLIVER[0], x_e1 - tx, "head", 0.02))
    add(Print(F.E_SLIVER[0], tx, y_wd + capy(w_s, "head") / 2, w_s, "head", RED, align="left", t_in=t_sales + 0.95,
              t_out=tEout))
    s_s = min(340.0, fit(F.E_SLIVER[1], CWE, "heads", 0.03))
    y_sl = y_wd + cr + 120 + capy(s_s, "heads")
    add(Print(F.E_SLIVER[1], x_e0, y_sl, s_s, "heads", INK, align="left", t_in=t_sales + 1.0, t_out=tEout, track=0.03))
    fy_s = min(360.0, fit(F.E_FY, CWE, "heads", 0.03))
    y_fy = y_sl + 150 + capy(fy_s, "heads")
    add(Print(F.E_FY, x_e0, y_fy, fy_s, "heads", INK, align="left", t_in=w8["gross"] + 0.3, t_out=tEout, track=0.03))
    add(Slip([F.E_SRC, F.E_SCALE], x_e0 + 1350, y_fy + 600, t_in=t_sales + 0.5, size=240.0, rot=-1.0, t_out=tEout))
    add(StampMark(F.E_STAMP, gx0 + (GC - 1) * pitch / 2, gy0 + (GR - 1) * pitch / 2, 560.0, w9["not_"] - 0.05,
                  rot=-9.0, t_out=tEout, rgb=RED))
    bE = (x_e0 - 250, y_gl - capy(gl_s, "heads") - 300, x_e1 + 250, y_fy + 1050)

    # ============================================================ F  RELIANCE'S CLAIM (line 10): the right field
    tF = w10["rel"] - 0.1
    xF = 3600.0
    add(Print(F.F_SRC, xF, -1900, 330.0, "heads", INK, t_in=tF, t_out=t_reset, track=0.06))
    add(Print(F.F_RANK, xF, 0, 1800.0, "head", RED, t_in=tF, q="?" + F.F_RANK[len(str(F.RANK)):], t_on=w10["fourth"] - 0.04,
              t_out=t_reset))
    c1 = min(360.0, fit(F.F_CLAIM[1], 3150, "head"))
    add(Print(F.F_CLAIM[0], xF, 600, c1, "head", INK, t_in=w10["fourth"] + 0.2, t_out=t_reset))
    add(Print(F.F_CLAIM[1], xF, 600 + c1 * 1.15, c1, "head", INK, t_in=w10["fourth"] + 0.3, t_out=t_reset))
    bF = (1800, -2400, 5500, 600 + c1 * 1.15 + 250)

    # ============================================================ G  THE LESSON (line 11): the top field
    g1 = min(2000.0, fit(F.G_LESSON[0], 8800, "head"))
    g2 = min(1500.0, fit(F.G_LESSON[1] + " " + F.G_LESSON[2], 9200, "head"))
    add(Print(F.G_LESSON[0], 0, -3650, g1, "head", INK, t_in=w11["memory"] - 0.35, t_out=t_reset))
    add(Print(F.G_LESSON[1] + " " + F.G_LESSON[2], 0, -3650 + 300 + capy(g2, "head"), g2, "head", RED,
              t_in=w11["price"] - 0.05, t_out=t_reset))
    bAll = (-S - FRAME - 300, -S - FRAME - 300, S + FRAME + 300, S + FRAME + 300)

    # ============================================================ the light
    add(Light())

    # ============================================================ camera
    fr = frame
    fr(0.0, *bA)
    fr(w1["tt"] + 0.2, *bA, k=1.02, rot=0.08)
    fr(E(1) - 0.1, *bA, k=1.04, rot=0.12)
    fr(L(2) + 0.45, *bB, rot=-0.2)
    fr(t_sink + 0.2, *bB, k=1.02, rot=-0.15)
    fr(L(3) + 0.2, *bB, k=1.03, rot=-0.1)
    fr(E(3) + 0.05, *bB, k=1.05, rot=-0.05)
    fr(L(4) + 0.3, *bB, k=1.0, rot=0.1)
    fr(w4["brands"], *bB, k=1.03, rot=0.12)
    fr(L(5) + 0.3, *bB5, rot=0.0)
    fr(E(5) + 0.2, *bB5, k=1.02)
    fr(w6["rel"] + 0.9, *bD, rot=-0.1)
    fr(E(6) - 0.1, *bD, k=1.03, rot=-0.05)
    fr(L(7) + 0.4, *bA7, rot=0.1)
    fr(E(7) + 0.05, *bA7, k=1.03, rot=0.12)
    fr(w8["gross"] - 0.45, *bA7, k=1.05, rot=0.12)
    fr(w8["gross"] + 0.45, *bE, rot=-0.1, strength=0.3)
    fr(t_sales + 1.2, *bE, k=1.02, rot=-0.08, strength=0.3)
    fr(E(9) + 0.05, *bE, k=1.04, rot=-0.05, strength=0.3)
    fr(L(10) + 0.45, *bF, rot=0.1, strength=0.3)
    fr(E(10) + 0.05, *bF, k=1.03, rot=0.12, strength=0.3)
    fr(L(11) + 0.7, *bAll)
    t_glide = t_reset
    fr(t_glide, *bAll, k=1.02)
    fr(t_A, *bA)

    def wob(t):
        hx = 7 * math.sin(t * 0.83 + 1.3) + 4 * math.sin(t * 1.71 + 0.2) + 2.5 * math.sin(t * 3.3)
        hy = 6 * math.sin(t * 0.67 + 2.1) + 3.5 * math.sin(t * 1.93 + 1.1) + 2 * math.sin(t * 2.9 + 0.5)
        hr = 0.12 * math.sin(t * 0.51 + 0.4) + 0.05 * math.sin(t * 1.37)
        return hx, hy, hr
    k0 = [k for k in film.cam_keys if k[0] == 0.0][0]
    w0 = wob(0.0)
    n0 = int(math.ceil((dur - 0.5) * 30))
    hold = [m / 30 for m in range(n0, int(math.floor(dur * 30)) + 1)] + [dur]
    assert t_glide < t_A < hold[0] - 0.05, ("no room for the loop", t_glide, t_A, hold[0])
    for th_ in hold:
        w1_ = wob(th_)
        film.cam_keys.append((th_, k0[1] + (w0[0] - w1_[0]) / k0[3], k0[2] + (w0[1] - w1_[1]) / k0[3], k0[3],
                              k0[4] + w0[2] - w1_[2]))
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

    # ============================================================ sound (make_score.py reads film._sound)
    auto = [x for x in film.all_cues() if x["type"] == "whoosh" and x["gain"] >= 0.3]
    film.auto_whoosh = False
    starts = [L(i) for i in sorted(doc.seg)]
    ends = [E(i) for i in sorted(doc.seg)]
    for x in auto:
        t_w, g_w = max(0.0, x["t"] - 0.08), round(min(0.3, 0.5 * x["gain"]), 2)
        if any(s - 0.1 <= t_w <= e for s, e in zip(starts, ends)):
            g_w = min(g_w, 0.14)
        film.cue("whoosh", t_w, g_w)
    cues = film.all_cues()
    film.auto_cues = False
    film.sfx = []
    snd = dict(prints=[], lands=[], slides=[], pockets=[], drops=[], slips=[], pencils=[], routes=[], coins=[])
    for x in cues:
        k = x["type"]
        if k in ("whoosh", "boom", "riser", "impact", "stamp"):
            film.sfx.append(dict(x, gain=round(x["gain"], 3)))
        elif k == "print":
            snd["prints"].append((x["t"], x.get("size", 300)))
        elif k == "land":
            snd["lands"].append((x["t"], x.get("size", 300)))
        elif k == "coin_slide":
            snd["slides"].append((x["t"], x.get("dur", 0.5), x.get("size", COIN_R)))
        elif k == "pocket":
            snd["pockets"].append(x["t"])
        elif k == "coin_drop":
            snd["drops"].append(x["t"])
        elif k == "slip":
            snd["slips"].append(x["t"])
        elif k == "pencil":
            snd["pencils"].append((x["t"], x.get("dur", 0.4)))
        elif k == "route":
            snd["routes"].append((x["t"], x.get("dur", 0.6)))
        elif k == "coins":
            snd["coins"].append((x["t"], x.get("n", 47)))
    film._sound = dict(snd, lesson=L(11), t_A=t_A, glide=t_glide, reset=t_reset, hit=t_hit,
                       subs=(w1["tt"], w2["nine"], w4["nine"], t_sales, w10["fourth"]),
                       sections=(L(2), L(4), L(6), L(8), L(11)), fade=(w5["faded"], t_q_home0))
    film._hits = dict(t0=0.0, **{f"l{i}": E(i) - 0.05 for i in range(1, 12)}, glide=t_glide, loop=t_A, end=dur - 0.03)
    film._boxes = dict(A=bA, B=bB, B5=bB5, D=bD, A7=bA7, E=bE, F=bF, All=bAll)
    film._timing_report = T.report()
    return film
