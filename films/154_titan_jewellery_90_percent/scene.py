"""154: HOW TITAN REALLY MAKES MONEY: 90% ISN'T WATCHES.  Vertical Short (1080x1920) on this film's own world,
THE JEWELLER'S SHOWCASE AT NIGHT, seen from above: a black-lacquer showcase with brass inlay; deep emerald crushed-velvet
trays (make_board.py velvet.png) under warm pin-spots; every heading and figure in cast gold (Playfair Display Black,
lining figures: a metallic face, a dark rim, a lit upper edge, a soft shadow on the velvet, a glint that runs across
it and a four-point sparkle when it lands); labels, dates and sources on ivory swing tags tied with red thread (Josefin
Sans Bold); generic drawn objects: a steel wristwatch, three carved gold bangles, an ivory annual-report page (a
recreation of Titan's segment table), two gold ingots, a jeweller's loupe.

  TRUE SCALE  one big watch dial = all of Titan's FY2025-26 segment revenue (Rs 88,136 crore): its 60 minutes are
              100 %, so the gold ring (jewellery) fills 54.2 minutes, the steel ring (watches) 3.6, the dark ring the
              rest 2.2 (facts.py asserts the arithmetic).
  FIGURES     every figure comes from facts.py; a figure appears whole on its spoken word (a dim placeholder before
              it), never rolling and never typed on part by part.
  Layout (x right, y down, world px; columns A x=0, B x=5400; rows every 6400; each cluster sits in its own tray):
      A1  1984: the steel watch; STARTED WITH WATCHES; TATA GROUP + TIDCO; 1987     3       (0, -6400..-2000)
      B1  1990s: the bangles; TANISHQ; 1994 / 1996                                    4       (5400, -6400..-1800)
      A2  the hook: question, 90.4%, the revenue dial, WATCHES 6.0%                   1,2,9,10,13  (0, 0..5450)
      B2  the annual-report page: total, jewellery, watches                           5-8     (5400, 0..4750)
      A3  GOLD PRICES + WEDDINGS > WRISTWATCHES; two ingots (gold y-o-y)              11      (0, 6400..10300)
      B3  A NAME IS NOT A BUSINESS; the loupe over FOLLOW THE MONEY, NOT THE NAME     12, 13  (5400, 6400..9900)
Camera: A2 (frame 0) -> A1 -> B1 -> B2 -> A2 -> A3 -> B3 -> the frame-0 key; the last 0.6 s hold it frame by frame
(handheld wobble cancelled, as in films 128-153). Every periodic motion (glints, the second hand, the lights) has a
whole number of cycles over the loop or is off camera at both ends, and every A2 item is back in its frame-0 state
before the camera returns, so the last frame is the first.
Resting frames keep lettering between 8 % and 64 % of the height and 6 % and 86.5 % of the width; Band redraws dark
velvet below 65.5 % and a dark fade above 6.1 % (captions, fixed lines, the player's icons).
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
from engine import SAMPLING, Film, Item, ease_in_out, ease_out_back, ease_out_cubic, paint, ramp  # noqa: E402

# ------------------------------------------------------------------ the look
BG = (6, 7, 8)                    # black lacquer
DIM = (2, 6, 5)
INK = (46, 32, 20)                # tag ink
INK2 = (112, 92, 66)              # tag second line
PAPER_INK = (34, 28, 22)
PAPER_MUTE = (128, 116, 98)
THREAD = (176, 26, 38)
BRASS = (198, 152, 66)
IVORY = (246, 240, 226)
WARM = (255, 214, 156)            # pin-spot light

METAL = {
    "gold": dict(grad=[(255, 244, 196), (250, 214, 120), (204, 142, 44), (238, 190, 92), (255, 234, 160), (178, 116, 30)],
                 pos=[0.0, 0.26, 0.5, 0.66, 0.84, 1.0], rim=(70, 42, 8), ph=(120, 98, 60)),
    "rose": dict(grad=[(255, 232, 210), (246, 184, 150), (190, 108, 84), (232, 164, 134), (255, 218, 196), (164, 92, 70)],
                 pos=[0.0, 0.26, 0.5, 0.66, 0.84, 1.0], rim=(70, 30, 20), ph=(120, 90, 80)),
    "steel": dict(grad=[(252, 253, 255), (216, 222, 230), (134, 142, 156), (204, 210, 220), (242, 245, 249), (112, 118, 130)],
                  pos=[0.0, 0.26, 0.5, 0.66, 0.84, 1.0], rim=(26, 30, 36), ph=(96, 100, 108)),
}

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.085, 0.64       # a framed box sits between 8.5 % and 64 % of the height
LEFT_F, RIGHT_F = 0.06, 0.865    # ... and between 6 % and 86.5 % of the width

AX, BX = 0.0, 5400.0
R1, R2, R3 = -6400.0, 0.0, 6400.0
LOOP = None                      # the delivered video's length (set in build_film)


def per(t, n, phase=0.0):
    """sin of n whole cycles over the loop (so the last frame matches the first)."""
    return math.sin(2 * math.pi * n * t / LOOP + phase)


# ------------------------------------------------------------------ helpers (as in films 120-153)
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


def sweep(x, y, cols, pos=None):
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeSweep(x, y, [col(c[:3], c[3] if len(c) == 4 else 255) for c in cols], pos))
    return p


def mix(a, b, k):
    return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))


def shade(rgb, k):
    return tuple(int(max(0, min(255, v * k))) for v in rgb)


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


def bump(t, t0, rise=0.06, decay=0.5):
    """0 -> 1 at t0 + rise -> back to 0 over decay."""
    if t < t0:
        return 0.0
    if t < t0 + rise:
        return (t - t0) / rise
    return max(0.0, 1 - (t - t0 - rise) / decay)


def star(c, x, y, r, a, rgb=(255, 250, 230)):
    """A four-point sparkle (a jeweller's glint): two thin crossed spikes and a soft core."""
    if a <= 0.01 or r <= 0:
        return
    p = skia.Path()
    w = r * 0.12
    p.moveTo(x, y - r); p.quadTo(x + w, y - w, x + r, y); p.quadTo(x + w, y + w, x, y + r)
    p.quadTo(x - w, y + w, x - r, y); p.quadTo(x - w, y - w, x, y - r); p.close()
    g = paint(rgb, 0.55 * a, blur=r * 0.25)
    g.setBlendMode(skia.BlendMode.kScreen)
    c.drawPath(p, g)
    c.drawPath(p, paint(rgb, a))
    add_glow(c, x, y, r * 0.6, rgb, 0.5 * a)


def keyed(keys, t):
    """Piecewise value: keys = [(t, v), ...] sorted; eased between neighbours."""
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, v0), (t1, v1) in zip(keys, keys[1:]):
        if t < t1:
            if t1 - t0 <= 1e-6:
                return v1
            return v0 + (v1 - v0) * ease_in_out((t - t0) / (t1 - t0))
    return keys[-1][1]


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


# ------------------------------------------------------------------ the showcase
class Showcase(Item):
    """The board: black lacquer between the trays, with long soft reflections of the shop's ceiling lights."""
    z = -100

    def __init__(self):
        super().__init__(-5.0, None, None, False)

    def draw(self, c, res, t, empty=False):
        v = res.view
        c.drawRect(v, paint(BG, 1.0))
        s = 9000.0                                            # reflection bands, fixed in the world
        i0, i1 = int(math.floor((v.left() + v.top()) / s)) - 1, int(math.ceil((v.right() + v.bottom()) / s)) + 1
        for i in range(i0, i1):
            d = i * s + 2000 * hsh(i, 3)
            w = 900 + 900 * hsh(i, 4)
            a = 10 + 10 * hsh(i, 5)
            # a band along x + y = d (diagonal), drawn as a rotated rectangle
            c.save()
            c.translate(d / 2, d / 2); c.rotate(-45)
            c.drawRect(skia.Rect.MakeLTRB(-w, -60000, w, 60000),
                       lin(-w, 0, w, 0, [(150, 160, 170, 0), (150, 160, 170, int(a)), (150, 160, 170, 0)]))
            c.restore()


class Tray(Item):
    """A velvet-lined tray set into the lacquer: a glossy black frame, a brass inlay line, the velvet sunk below it
    (inner shadow). (x0, y0, x1, y1) = the velvet."""
    z = -90
    RIM = 170.0

    def __init__(self, x0, y0, x1, y1):
        super().__init__(-5.0, None, None, False)
        self.r = (x0, y0, x1, y1)

    def bounds(self, res):
        x0, y0, x1, y1 = self.r
        m = self.RIM + 200
        return skia.Rect.MakeLTRB(x0 - m, y0 - m, x1 + m, y1 + m)

    def draw(self, c, res, t):
        x0, y0, x1, y1 = self.r
        m = self.RIM
        outer = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0 - m, y0 - m, x1 + m, y1 + m), 70, 70)
        c.drawRRect(outer, paint((0, 0, 0), 0.7, blur=90))                          # sits on the lacquer
        c.drawRRect(outer, lin(0, y0 - m, 0, y1 + m, [(34, 36, 40), (12, 13, 15), (20, 21, 24), (8, 8, 10)],
                               [0.0, 0.3, 0.7, 1.0]))
        c.drawRRect(outer, paint((120, 126, 134), 0.35, stroke=10))                # polished edge
        inl = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0 - m * 0.55, y0 - m * 0.55, x1 + m * 0.55, y1 + m * 0.55), 40, 40)
        c.drawRRect(inl, paint(BRASS, 0.95, stroke=16))
        c.drawRRect(inl, paint((255, 226, 150), 0.35, stroke=5))
        r = skia.Rect.MakeLTRB(x0, y0, x1, y1)
        c.save(); c.clipRect(r)
        tile_rect(c, tex(res, "velvet", 1024), r, BOARD.VELVET_W, ox=x0, oy=y0)
        sh = 300.0                                                                  # inner shadow: sunk velvet
        for (a0, b0, a1, b1, xx0, yy0, xx1, yy1) in ((x0, y0, x0 + sh, y0, x0, y0, x0 + sh, y1),
                                                    (x1, y0, x1 - sh, y0, x1 - sh, y0, x1, y1),
                                                    (x0, y0, x0, y0 + sh, x0, y0, x1, y0 + sh),
                                                    (x0, y1, x0, y1 - sh, x0, y1 - sh, x1, y1)):
            c.drawRect(skia.Rect.MakeLTRB(xx0, yy0, xx1, yy1), lin(a0, b0, a1, b1, [(0, 0, 0, 150), (0, 0, 0, 0)]))
        c.restore()


class Spots(Item):
    """Warm pin-spot pools on the trays: each tray brightens while the story is on it (keys = [(t, k)] per tray)."""
    z = -85

    def __init__(self, pools):
        super().__init__(-5.0, None, None, False)
        self.pools = pools                     # [(x, y, r, keys)]

    def draw(self, c, res, t):
        for (x, y, r, keys) in self.pools:
            k = keyed(keys, t)
            if k > 0.01:
                add_glow(c, x, y, r, WARM, 0.11 * k, sy=1.15)


class Loose(Item):
    """Loose beads on the lacquer between the trays: small gold beads and seed pearls, each catching the light (a slow
    twinkle with a whole number of cycles over the loop). pts = [(x, y, r, kind)]."""
    z = -88

    def __init__(self, pts):
        super().__init__(-5.0, None, None, False)
        self.pts = pts
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        self.box = skia.Rect.MakeLTRB(min(xs) - 400, min(ys) - 400, max(xs) + 400, max(ys) + 400)

    def bounds(self, res):
        return self.box

    def draw(self, c, res, t):
        v = res.view
        for i, (x, y, r, kind) in enumerate(self.pts):
            if not (v.left() - r < x < v.right() + r and v.top() - r < y < v.bottom() + r):
                continue
            c.drawCircle(x + r * 0.25, y + r * 0.35, r * 1.05, paint((0, 0, 0), 0.7, blur=r * 0.35))
            if kind == "gold":
                c.drawCircle(x, y, r, rad(x - r * 0.35, y - r * 0.4, r * 1.5, [(255, 244, 190), (232, 176, 70), (120, 70, 10)]))
            else:
                c.drawCircle(x, y, r, rad(x - r * 0.35, y - r * 0.4, r * 1.5, [(255, 255, 252), (232, 222, 214), (150, 136, 140)]))
                c.drawCircle(x, y, r * 0.8, paint((255, 200, 210), 0.10, stroke=r * 0.2))
            c.drawCircle(x - r * 0.35, y - r * 0.4, r * 0.18, paint((255, 255, 255), 0.85))
            k = 0.5 + 0.5 * per(t, 1 + i % 3, hsh(i, 9) * 6.283)
            if k > 0.93:
                star(c, x - r * 0.35, y - r * 0.4, r * 1.6 * (k - 0.93) / 0.07, (k - 0.93) / 0.07 * 0.8)


# ------------------------------------------------------------------ cast-gold type, print and tags
class Type(It):
    """Lettering. (x, y) = anchor (align) and BASELINE. font: 'gold' (Playfair Display Black) or 'tag' / 'tagm'
    (Josefin Sans). metal: 'gold' | 'rose' | 'steel' (cast metal on velvet) or an (r, g, b) ink (print on paper).
    land = t: from t_in a dim placeholder ph (if given) until t, then the text with a flash, a press-in and a
    sparkle; appear: 'rise' (fades up) or 'type' (char by char, digit-free text only). glint: times a light runs
    across the letters."""
    z = 70

    def __init__(self, text, x, y, size, t_in=-5.0, font="gold", metal="gold", align="center", track=0.02, land=None,
                 ph=None, glint=(), appear="rise", type_s=0.4, max_w=None, t_out=None, away=None, dim=None,
                 sparkle=True, sound=True, gain=0.08, z=None, shadow=True):
        super().__init__(t_in, t_out, z, sound)
        self.text, self.x, self.y, self.size, self.font, self.metal = text, x, y, size, font, metal
        self.align, self.track, self.land, self.ph, self.glint, self.appear = align, track, land, ph, glint, appear
        self.type_s, self.max_w, self.away, self.dim, self.sparkle, self.gain = type_s, max_w, away, dim, sparkle, gain
        self.shadow = shadow
        if appear == "type":
            assert not any(ch.isdigit() for ch in text), "figures land whole, never typed on"

    def sz(self, res, text=None):
        s = self.size
        if self.max_w:
            s = min(s, fit(res, text or self.text, self.max_w, self.font, self.track))
        return s

    def wbox(self, res):
        s = self.sz(res)
        texts = [self.text] + ([self.ph] if self.ph else [])
        w = max(tw(res, x, s, self.font, self.track) for x in texts)
        x0 = self.x - (w / 2 if self.align == "center" else w if self.align == "right" else 0)
        return x0, self.y - cap_h(res, self.font, s) * 1.05, x0 + w, self.y + s * 0.22

    def bounds(self, res):
        x0, y0, x1, y1 = self.wbox(res)
        m = self.size * 0.8 + 200
        return skia.Rect.MakeLTRB(x0 - m, y0 - m, x1 + m, y1 + m)

    def cues(self):
        if self.land is not None and self.land > 0:
            return [("pop", self.land, self.gain + 0.04, {})]
        if self.t_in > 0:
            return [("click" if self.appear == "type" else "pop", self.t_in, self.gain, {})]
        return []

    def _metal(self, c, res, text, x0, y, s, a, t, cap):
        m = METAL[self.metal]
        f = res.font(self.font, s)
        tr = self.track
        if self.shadow:
            dtext(c, res, text, x0 + s * 0.035, y + s * 0.055, s, self.font, paint((0, 0, 0), 0.62 * a, blur=s * 0.05), tr)
        dtext(c, res, text, x0, y, s, self.font, paint(m["rim"], a, stroke=s * 0.05), tr)
        fp = lin(0, y - cap * 1.02, 0, y + s * 0.04, m["grad"], m["pos"])
        fp.setAlphaf(a)
        dtext(c, res, text, x0, y, s, self.font, fp, tr)
        w = tw(res, text, s, self.font, tr)
        bx = skia.Rect.MakeLTRB(x0 - s, y - cap - s, x0 + w + s, y + s)
        c.saveLayer(bx, None)                                        # the lit upper-left edge (a bevel)
        dtext(c, res, text, x0, y, s, self.font, paint((255, 255, 240), 0.55 * a), tr)
        cut = paint((0, 0, 0), 1.0)
        cut.setBlendMode(skia.BlendMode.kDstOut)
        dtext(c, res, text, x0 + s * 0.011, y + s * 0.018, s, self.font, cut, tr)
        c.restore()
        for tg in self.glint:
            if tg <= t < tg + 0.8:
                u = (t - tg) / 0.8
                bxc = x0 - 0.3 * w + u * 1.6 * w
                gp = lin(bxc - 0.12 * w - cap * 0.5, y, bxc + 0.12 * w + cap * 0.5, y - cap,
                         [(255, 255, 240, 0), (255, 255, 240, int(200 * a)), (255, 255, 240, 0)])
                gp.setBlendMode(skia.BlendMode.kScreen)
                dtext(c, res, text, x0, y, s, self.font, gp, tr)
        return w

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or (self.t_in > 0 and t < self.t_in):
            return
        text, is_ph, t_land = self.text, False, None
        if self.land is not None:
            if t < self.land:
                if not self.ph:
                    return
                text, is_ph = self.ph, True
            else:
                t_land = self.land
        s = self.sz(res)
        cap = cap_h(res, self.font, s)
        w_full = tw(res, text, s, self.font, self.track)
        x0 = self.x - (w_full / 2 if self.align == "center" else w_full if self.align == "right" else 0)
        y = self.y
        if self.t_in > 0 and t_land is None and not is_ph:
            if self.appear == "type":
                n = int(len(text) * ramp(t, self.t_in, self.type_s) + 0.999)
                text = text[:n]
                if not text:
                    return
            else:
                a *= ramp(t, self.t_in, 0.2)
                y += (1 - ease_out_cubic(ramp(t, self.t_in, 0.3))) * s * 0.2
        elif is_ph and self.t_in > 0:
            a *= ramp(t, self.t_in, 0.2)
        sc, flash = 1.0, 0.0
        if t_land is not None and t < t_land + 0.5:
            sc = pop_scale(t, t_land, 0.24, 0.10)
            flash = bump(t, t_land, 0.03, 0.35)
            a *= ramp(t, t_land, 0.04)
        c.save()
        if sc != 1.0:
            cx_, cy_ = x0 + w_full / 2, y - cap / 2
            c.translate(cx_, cy_); c.scale(sc, sc); c.translate(-cx_, -cy_)
        if is_ph:
            rgb = METAL[self.metal]["ph"] if isinstance(self.metal, str) else mix(self.metal, (236, 228, 210), 0.65)
            dtext(c, res, text, x0, y, s, self.font, paint(rgb, 0.7 * a), self.track)
        elif isinstance(self.metal, str):
            self._metal(c, res, text, x0, y, s, a, t, cap)
        else:
            dtext(c, res, text, x0, y, s, self.font, paint(self.metal, a), self.track)
        if flash > 0.01 and not is_ph:
            fp = paint((255, 250, 225), 0.8 * flash * a)
            fp.setBlendMode(skia.BlendMode.kScreen)
            dtext(c, res, text, x0, y, s, self.font, fp, self.track)
        c.restore()
        if t_land is not None and self.sparkle and isinstance(self.metal, str):
            k = bump(t, t_land + 0.05, 0.08, 0.6)
            if k > 0.01:
                star(c, x0 + w_full * 0.86, y - cap * 0.92, s * 0.55 * k, a * k)
                star(c, x0 + w_full * 0.12, y - cap * 0.15, s * 0.3 * k, a * k * 0.8)


def tag_path(x0, y0, x1, y1, ch):
    """A swing tag: a rectangle with its two hole-end corners cut off, softly rounded."""
    p = skia.Path()
    p.moveTo(x0 + ch, y0); p.lineTo(x1, y0); p.lineTo(x1, y1); p.lineTo(x0 + ch, y1); p.lineTo(x0, y1 - ch)
    p.lineTo(x0, y0 + ch); p.close()
    return p


class Tag(It):
    """An ivory jeweller's swing tag tied with red thread. sides = [(t_from, lines, sizes)]: what is printed (the tag
    flips over to show the next side at t_from: an edge-on turn of 0.3 s centred on t_from). (x, y) = the centre of
    the tag; rot in degrees, pivoting on the hole. thread = (dx, dy) world offset of the thread's far end from the
    hole (or to = a world point). Swings in at t_in (> 0); swings = times it is nudged and swings again."""
    z = 72
    swings = ()

    def __init__(self, sides, x, y, t_in=-5.0, rot=-2.0, thread=(-700, -260), to=None, t_out=None, away=None,
                 dim=None, ink=INK, ink2=INK2, sound=True, z=None, hole_left=True, colours=None):
        super().__init__(t_in, t_out, z, sound)
        if isinstance(sides[0], str):
            raise ValueError("sides = [(t_from, lines, sizes)]")
        self.sides = sides
        self.x, self.y, self.rot, self.thread, self.to = x, y, rot, thread, to
        self.away, self.dim, self.ink, self.ink2, self.hole_left = away, dim, ink, ink2, hole_left
        self.colours = colours                # per-line ink colours (None: first INK, rest INK2)
        for _t, ls, _s in sides:
            assert len(ls) <= 3

    def geom(self, res, side):
        _t, ls, ss = side
        s0 = ss[0]
        hole = s0 * 1.15
        w = max(tw(res, l, s, "tag", 0.04) for l, s in zip(ls, ss)) + hole + s0 * 0.7
        h = sum(s * 1.28 for s in ss) + s0 * 0.62
        return w, h, hole

    def bounds(self, res):
        w = max(self.geom(res, sd)[0] for sd in self.sides)
        h = max(self.geom(res, sd)[1] for sd in self.sides)
        m = 900 + max(abs(self.thread[0]), abs(self.thread[1]))
        return skia.Rect.MakeLTRB(self.x - w / 2 - m, self.y - h / 2 - m, self.x + w / 2 + m, self.y + h / 2 + m)

    def cues(self):
        out = []
        if self.t_in > 0:
            out.append(("tick", self.t_in, 0.06, {}))
        for (tf, _l, _s) in self.sides[1:]:
            if tf > 0:
                out.append(("slide", tf - 0.1, 0.05, {}))
        return out

    def side_at(self, t):
        cur = self.sides[0]
        for sd in self.sides[1:]:
            if t >= sd[0]:
                cur = sd
        return cur

    def flip_k(self, t):
        """1 = flat; near 0 = edge-on (the turn)."""
        k = 1.0
        for (tf, _l, _s) in self.sides[1:]:
            if tf - 0.15 <= t < tf + 0.15:
                k = min(k, abs(math.cos(math.pi * (t - (tf - 0.15)) / 0.3)))
        return max(0.02, k)

    def hole_xy(self, res, t=None):
        side = self.sides[0]
        w, h, hole = self.geom(res, side)
        return (self.x - w / 2 + hole * 0.48) if self.hole_left else (self.x + w / 2 - hole * 0.48), self.y

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or (self.t_in > 0 and t < self.t_in):
            return
        side = self.side_at(t)
        w, h, hole = self.geom(res, side)
        _t, ls, ss = side
        rot = self.rot
        for ts in self.swings:                         # a nudge: the tag swings on its thread again
            if t >= ts:
                u = t - ts
                rot += 6.0 * math.exp(-u * 4.0) * math.sin(u * 11.0)
        dy = 0.0
        if self.t_in > 0:
            u = t - self.t_in
            a *= ramp(t, self.t_in, 0.12)
            rot += 9.0 * math.exp(-u * 4.5) * math.cos(u * 11.0)
            dy = -(1 - ease_out_cubic(ramp(t, self.t_in, 0.25))) * ss[0] * 0.8
        x0, y0, x1, y1 = self.x - w / 2, self.y - h / 2 + dy, self.x + w / 2, self.y + h / 2 + dy
        hx = x0 + hole * 0.48 if self.hole_left else x1 - hole * 0.48
        hy = (y0 + y1) / 2
        hr = ss[0] * 0.17
        # the thread (drawn first: it runs under the tag to the hole)
        tx, ty = self.to if self.to else (hx + self.thread[0], hy + self.thread[1])
        p = skia.Path()
        p.moveTo(hx, hy)
        mx_, my_ = (hx + tx) / 2, (hy + ty) / 2 + 0.18 * math.hypot(tx - hx, ty - hy)
        p.quadTo(mx_, my_, tx, ty)
        c.drawPath(p, paint((0, 0, 0), 0.5 * a, stroke=ss[0] * 0.05, blur=ss[0] * 0.05))
        c.drawPath(p, paint(THREAD, a, stroke=ss[0] * 0.042))
        c.drawPath(p, paint((240, 110, 110), 0.35 * a, stroke=ss[0] * 0.012))
        fk = self.flip_k(t)
        layer = a < 0.999
        if layer:                                       # (the tag's gradient fill has no alpha: fade as a layer)
            c.saveLayerAlpha(None, int(255 * a))
            a = 1.0
        c.save()
        c.translate(hx, hy); c.rotate(rot); c.translate(-hx, -hy)
        if fk < 0.999:
            c.translate(self.x, 0); c.scale(fk, 1.0); c.translate(-self.x, 0)
        ch = h * 0.3
        path = tag_path(x0, y0, x1, y1, ch) if self.hole_left else tag_path(x1, y0, x0, y1, -ch)
        c.save(); c.translate(ss[0] * 0.05, ss[0] * 0.09)
        c.drawPath(path, paint((0, 0, 0), 0.55 * a, blur=ss[0] * 0.12))
        c.restore()
        c.drawPath(path, lin(0, y0, 0, y1, [(250, 246, 234), (238, 230, 210), (228, 218, 196)], [0.0, 0.6, 1.0]))
        c.drawPath(path, paint((150, 132, 100), 0.6 * a, stroke=ss[0] * 0.025))
        c.drawCircle(hx, hy, hr * 1.55, paint(BRASS, a))
        c.drawCircle(hx, hy, hr * 1.55, paint((255, 230, 160), 0.5 * a, stroke=hr * 0.25))
        c.drawCircle(hx, hy, hr, paint((20, 14, 10), a))
        tx0 = x0 + hole if self.hole_left else x0 + ss[0] * 0.35
        tx1 = x1 - ss[0] * 0.35 if self.hole_left else x1 - hole
        y = y0 + ss[0] * 0.31
        for i, (l, s) in enumerate(zip(ls, ss)):
            y += s * 1.28
            rgb = (self.colours[i] if self.colours else (self.ink if i == 0 else self.ink2))
            dtext(c, res, l, (tx0 + tx1) / 2, y - s * 0.30, s, "tag", paint(rgb, a), 0.04, "center")
        c.restore()
        if layer:
            c.restore()


# ------------------------------------------------------------------ the revenue dial (TRUE SCALE)
def wedge(cx, cy, r0, r1, a0, a1):
    """Annulus sector from a0 to a1 (fractions of a turn, clockwise from 12 o'clock)."""
    p = skia.Path()
    if a1 - a0 <= 1e-5:
        return p
    st, sw = a0 * 360 - 90, (a1 - a0) * 360
    p.arcTo(skia.Rect.MakeLTRB(cx - r1, cy - r1, cx + r1, cy + r1), st, sw, True)
    p.arcTo(skia.Rect.MakeLTRB(cx - r0, cy - r0, cx + r0, cy + r0), st + sw, -sw, False)
    p.close()
    return p


def rays(cx, cy, light, dark, n=48, phase=0.0):
    """Sunburst: a sweep gradient of n soft rays."""
    cols, pos = [], []
    for i in range(n + 1):
        u = i / n
        k = 0.5 + 0.5 * math.cos(2 * math.pi * (u * n / 2 + phase))
        cols.append(mix(dark, light, 0.3 + 0.7 * k))
        pos.append(u)
    return sweep(cx, cy, cols, pos)


def polar(cx, cy, r, f):
    a = 2 * math.pi * f
    return cx + r * math.sin(a), cy - r * math.cos(a)


class Strap(It):
    """A leather strap piece (rect x0..x1, y0..y1) with stitching."""
    z = 30

    def __init__(self, x0, y0, x1, y1, rgb=(70, 40, 22), t_in=-5.0, stitch=True):
        super().__init__(t_in, None, None, False)
        self.r, self.rgb, self.stitch = (x0, y0, x1, y1), rgb, stitch

    def bounds(self, res):
        x0, y0, x1, y1 = self.r
        return skia.Rect.MakeLTRB(x0 - 300, y0 - 300, x1 + 300, y1 + 300)

    def draw(self, c, res, t):
        x0, y0, x1, y1 = self.r
        a = self.fade(t)
        rr = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y1), 40, 40)
        c.save(); c.translate(30, 50)
        c.drawRRect(rr, paint((0, 0, 0), 0.6 * a, blur=60))
        c.restore()
        c.drawRRect(rr, lin(x0, 0, x1, 0, [shade(self.rgb, 0.55), self.rgb, shade(self.rgb, 1.3), self.rgb,
                                           shade(self.rgb, 0.55)], [0.0, 0.2, 0.5, 0.8, 1.0]))
        if self.stitch:
            inset = (x1 - x0) * 0.09
            p = paint((214, 188, 150), 0.7 * a, stroke=9)
            p.setPathEffect(skia.DashPathEffect.Make([34, 26], 0))
            for xx in (x0 + inset, x1 - inset):
                c.drawLine(xx, y0 + 40, xx, y1 - 40, p)


class Dial(It):
    """The big watch: polished steel case, crown, lugs, an ivory enamel face with a guilloche centre, a minute track,
    and a ring of wedges that IS the revenue split (fronts: [(t, f)] = how far round the wedges are filled; segs =
    [(frac, 'gold' | 'steel' | 'dark')] from 12 o'clock); one blued minute hand (hand: [(t, f)]); pulse_steel = times
    the steel wedge flashes."""
    z = 35
    pulse_steel = ()

    def __init__(self, cx, cy, R, segs, fronts, hand, t_in=-5.0, glint=()):
        super().__init__(t_in, None, None, True)
        self.cx, self.cy, self.R, self.segs, self.fronts, self.hand, self.glint = cx, cy, R, segs, fronts, hand, glint

    def bounds(self, res):
        R = self.R * 1.5
        return skia.Rect.MakeLTRB(self.cx - R, self.cy - R, self.cx + R, self.cy + R)

    def front(self, t):
        return keyed(self.fronts, t)

    def draw(self, c, res, t):
        cx, cy, R = self.cx, self.cy, self.R
        a = self.fade(t)
        if a <= 0.01:
            return
        # lugs
        for sy in (-1, 1):
            for sx in (-1, 1):
                p = skia.Path()
                x_in, x_out = cx + sx * R * 0.48, cx + sx * R * 0.78
                ya, yb = cy + sy * R * 0.95, cy + sy * R * 1.32
                p.moveTo(x_in, ya); p.lineTo(x_out, ya); p.lineTo(x_out - sx * R * 0.04, yb); p.lineTo(x_in + sx * R * 0.03, yb)
                p.close()
                c.drawPath(p, lin(x_in, 0, x_out, 0, [(120, 126, 136), (236, 240, 246), (150, 156, 166)]))
        # crown at 3 o'clock
        cr = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(cx + R * 1.10, cy - R * 0.11, cx + R * 1.25, cy + R * 0.11), 18, 18)
        c.drawRRect(cr, lin(0, cy - R * 0.11, 0, cy + R * 0.11, [(110, 116, 126), (238, 242, 248), (120, 126, 136)]))
        for i in range(7):
            yy = cy - R * 0.09 + i * R * 0.03
            c.drawLine(cx + R * 1.15, yy, cx + R * 1.25, yy, paint((60, 64, 72), 0.8, stroke=5))
        # case
        c.drawCircle(cx + R * 0.04, cy + R * 0.07, R * 1.16, paint((0, 0, 0), 0.65, blur=R * 0.08))
        c.drawCircle(cx, cy, R * 1.15, rays(cx, cy, (246, 248, 252), (120, 126, 138), n=8, phase=0.1))
        c.drawCircle(cx, cy, R * 1.15, paint((40, 44, 50), 1.0, stroke=10))
        c.drawCircle(cx, cy, R * 1.04, paint((70, 74, 82), 1.0, stroke=14))
        # face
        c.drawCircle(cx, cy, R * 1.0, rad(cx - R * 0.2, cy - R * 0.25, R * 1.3, [(250, 246, 234), (236, 228, 208), (214, 204, 182)]))
        # guilloche centre
        gp = paint((196, 184, 156), 0.55, stroke=5)
        r = R * 0.06
        while r < R * 0.36:
            c.drawCircle(cx, cy, r, gp)
            r += R * 0.03
        # the revenue ring
        f = self.front(t)
        r0, r1 = R * 0.40, R * 0.84
        c.drawPath(wedge(cx, cy, r0, r1, 0.0, 0.99999), paint((222, 212, 190), 1.0))
        acc = 0.0
        for frac, kind in self.segs:
            a0, a1 = acc, min(acc + frac, f)
            acc += frac
            if a1 <= a0:
                continue
            wp = wedge(cx, cy, r0, r1, a0, a1)
            if kind == "gold":
                c.drawPath(wp, rays(cx, cy, (255, 230, 140), (196, 132, 40), n=60))
            elif kind == "steel":
                c.drawPath(wp, rays(cx, cy, (244, 248, 252), (140, 148, 160), n=60, phase=0.25))
                kp = max([bump(t, tp, 0.08, 0.7) for tp in self.pulse_steel] or [0.0])
                if kp > 0.01:
                    pp = paint((255, 255, 255), 0.55 * kp)
                    pp.setBlendMode(skia.BlendMode.kScreen)
                    c.drawPath(wp, pp)
            else:
                c.drawPath(wp, rays(cx, cy, (88, 92, 98), (40, 42, 46), n=60))
            c.drawPath(wp, rad(cx, cy, r1, [(0, 0, 0, 0), (0, 0, 0, 0), (0, 0, 0, 70)], [0.0, 0.62, 1.0]))
            c.drawPath(wp, paint((60, 40, 14), 0.8, stroke=7))
        for tg in self.glint:                                          # a slow light running round the gold
            if tg <= t < tg + 1.2:
                u = (t - tg) / 1.2
                ga = min(f, self.segs[0][0])
                if ga > 0.02:
                    a0 = max(0.0, u * ga - 0.06)
                    gpth = wedge(cx, cy, r0, r1, a0, min(ga, a0 + 0.06))
                    gpp = paint((255, 250, 220), 0.45 * math.sin(math.pi * u))
                    gpp.setBlendMode(skia.BlendMode.kScreen)
                    c.drawPath(gpth, gpp)
        moving = abs(self.front(t + 0.03) - self.front(t - 0.03)) > 1e-4
        if moving and 0.003 < f < 0.997:                               # the bright leading edge
            x0_, y0_ = polar(cx, cy, r0, f)
            x1_, y1_ = polar(cx, cy, r1, f)
            gp2 = paint((255, 246, 200), 0.9, stroke=R * 0.035, blur=R * 0.03)
            gp2.setBlendMode(skia.BlendMode.kScreen)
            c.drawLine(x0_, y0_, x1_, y1_, gp2)
            c.drawLine(x0_, y0_, x1_, y1_, paint((255, 255, 240), 1.0, stroke=R * 0.01))
        c.drawCircle(cx, cy, r0, paint((150, 120, 70), 0.9, stroke=6))
        c.drawCircle(cx, cy, r1, paint((150, 120, 70), 0.9, stroke=6))
        # minute track
        for m in range(60):
            big = m % 5 == 0
            x0_, y0_ = polar(cx, cy, R * (0.865 if big else 0.90), m / 60)
            x1_, y1_ = polar(cx, cy, R * 0.965, m / 60)
            c.drawLine(x0_, y0_, x1_, y1_, paint((34, 28, 22), 1.0, stroke=R * (0.022 if big else 0.008)))
            if big:
                c.drawLine(x0_, y0_, x1_, y1_, paint((214, 168, 70), 1.0, stroke=R * 0.009))
        # the minute hand
        hf = keyed(self.hand, t)
        ang = 2 * math.pi * hf
        dx, dy = math.sin(ang), -math.cos(ang)
        nx, ny = -dy, dx
        tip, tail, wb = R * 0.93, R * 0.16, R * 0.045
        hp = skia.Path()
        hp.moveTo(cx + dx * tip, cy + dy * tip)
        hp.lineTo(cx + nx * wb, cy + ny * wb)
        hp.lineTo(cx - dx * tail + nx * wb * 0.7, cy - dy * tail + ny * wb * 0.7)
        hp.lineTo(cx - dx * tail - nx * wb * 0.7, cy - dy * tail - ny * wb * 0.7)
        hp.lineTo(cx - nx * wb, cy - ny * wb)
        hp.close()
        c.save(); c.translate(R * 0.03, R * 0.05)
        c.drawPath(hp, paint((0, 0, 0), 0.45, blur=R * 0.02))
        c.restore()
        c.drawPath(hp, lin(cx + nx * wb, cy + ny * wb, cx - nx * wb, cy - ny * wb, [(60, 90, 170), (24, 40, 96), (12, 20, 60)]))
        c.drawCircle(cx, cy, R * 0.06, rad(cx - R * 0.02, cy - R * 0.02, R * 0.07, [(250, 252, 255), (140, 146, 158)]))
        # crystal
        c.save()
        cp = skia.Path(); cp.addCircle(cx, cy, R * 1.0)
        c.clipPath(cp, doAntiAlias=True)
        hp2 = paint((255, 255, 255), 0.09)
        c.drawOval(skia.Rect.MakeLTRB(cx - R * 1.3, cy - R * 1.35, cx + R * 0.5, cy - R * 0.1), hp2)
        c.restore()


class Wristwatch(It):
    """A generic 1980s steel quartz watch, lying on the velvet at a slight angle: white dial, baton indices, hands at
    ten past ten, a red seconds hand that ticks (whole seconds; off camera at the loop)."""
    z = 35

    def __init__(self, cx, cy, R, t_in=-5.0, rot=-6.0, strap=1900.0):
        super().__init__(t_in, None, None, True)
        self.cx, self.cy, self.R, self.rot, self.strap = cx, cy, R, rot, strap

    def bounds(self, res):
        m = self.strap + self.R * 1.5
        return skia.Rect.MakeLTRB(self.cx - m, self.cy - m, self.cx + m, self.cy + m)

    def cues(self):
        return [("pop", self.t_in, 0.08, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or (self.t_in > 0 and t < self.t_in):
            return
        cx, cy, R = self.cx, self.cy, self.R
        sc = 1.0
        if self.t_in > 0:
            a *= ramp(t, self.t_in, 0.15)
            sc = 1.0 + 0.06 * (1 - ease_out_cubic(ramp(t, self.t_in, 0.35)))
        c.save()
        c.translate(cx, cy); c.rotate(self.rot); c.scale(sc, sc); c.translate(-cx, -cy)
        if a < 0.999:
            c.saveLayerAlpha(None, int(255 * a))
        sw = R * 0.98
        for sy in (-1, 1):                                              # the strap, both ends
            y0, y1 = (cy - self.strap, cy - R * 0.9) if sy < 0 else (cy + R * 0.9, cy + self.strap)
            rr = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(cx - sw / 2, y0, cx + sw / 2, y1), 50, 50)
            c.save(); c.translate(30, 50); c.drawRRect(rr, paint((0, 0, 0), 0.6, blur=60)); c.restore()
            c.drawRRect(rr, lin(cx - sw / 2, 0, cx + sw / 2, 0, [(46, 28, 18), (96, 58, 34), (120, 76, 44), (96, 58, 34),
                                                                (46, 28, 18)], [0.0, 0.2, 0.5, 0.8, 1.0]))
            p = paint((220, 196, 160), 0.75, stroke=8)
            p.setPathEffect(skia.DashPathEffect.Make([30, 24], 0))
            for xx in (cx - sw * 0.40, cx + sw * 0.40):
                c.drawLine(xx, y0 + 40, xx, y1 - 40, p)
        for i in range(4):                                              # strap holes
            yy = cy + R * 1.6 + i * R * 0.32
            c.drawCircle(cx, yy, R * 0.045, paint((24, 14, 8), 1.0))
        # case + lugs
        c.drawCircle(cx + R * 0.05, cy + R * 0.08, R * 1.12, paint((0, 0, 0), 0.6, blur=R * 0.08))
        for sy in (-1, 1):
            for sx in (-1, 1):
                r_ = skia.Rect.MakeLTRB(cx + sx * R * 0.52 - R * 0.08, cy + sy * R * 0.80 - R * 0.14,
                                        cx + sx * R * 0.52 + R * 0.08, cy + sy * R * 0.80 + R * 0.30 * sy + R * 0.14)
                r_.sort()
                c.drawRect(r_, lin(r_.left(), 0, r_.right(), 0, [(120, 126, 136), (236, 240, 246), (140, 146, 156)]))
        c.drawCircle(cx, cy, R * 1.1, rays(cx, cy, (246, 248, 252), (118, 124, 136), n=10))
        c.drawCircle(cx, cy, R * 1.1, paint((40, 44, 50), 1.0, stroke=9))
        cr = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(cx + R * 1.06, cy - R * 0.12, cx + R * 1.24, cy + R * 0.12), 16, 16)
        c.drawRRect(cr, lin(0, cy - R * 0.12, 0, cy + R * 0.12, [(110, 116, 126), (238, 242, 248), (120, 126, 136)]))
        c.drawCircle(cx, cy, R * 0.97, rad(cx - R * 0.2, cy - R * 0.3, R * 1.3, [(252, 252, 250), (236, 236, 232), (210, 210, 206)]))
        for h in range(12):                                             # baton indices
            x0_, y0_ = polar(cx, cy, R * 0.70, h / 12)
            x1_, y1_ = polar(cx, cy, R * 0.88, h / 12)
            c.drawLine(x0_, y0_, x1_, y1_, paint((30, 30, 34), 1.0, stroke=R * (0.06 if h % 3 == 0 else 0.035)))
        for m in range(60):
            if m % 5:
                x0_, y0_ = polar(cx, cy, R * 0.90, m / 60)
                x1_, y1_ = polar(cx, cy, R * 0.94, m / 60)
                c.drawLine(x0_, y0_, x1_, y1_, paint((60, 60, 66), 1.0, stroke=R * 0.01))

        def hand(f, length, width, rgb, tail=0.12):
            ang = 2 * math.pi * f
            dx, dy = math.sin(ang), -math.cos(ang)
            nx, ny = -dy, dx
            p = skia.Path()
            p.moveTo(cx + dx * length, cy + dy * length)
            p.lineTo(cx + nx * width, cy + ny * width)
            p.lineTo(cx - dx * R * tail, cy - dy * R * tail)
            p.lineTo(cx - nx * width, cy - ny * width)
            p.close()
            c.save(); c.translate(R * 0.025, R * 0.04)
            c.drawPath(p, paint((0, 0, 0), 0.35, blur=R * 0.02))
            c.restore()
            c.drawPath(p, paint(rgb, 1.0))

        hand((10 + 10 / 60) / 12, R * 0.52, R * 0.06, (30, 30, 34))
        hand(10 / 60, R * 0.80, R * 0.045, (30, 30, 34))
        hand(math.floor(t) / 60, R * 0.88, R * 0.014, (200, 30, 30), tail=0.2)
        c.drawCircle(cx, cy, R * 0.05, paint((200, 30, 30), 1.0))
        cp = skia.Path(); cp.addCircle(cx, cy, R * 0.97)
        c.save(); c.clipPath(cp, doAntiAlias=True)
        c.drawOval(skia.Rect.MakeLTRB(cx - R * 1.3, cy - R * 1.35, cx + R * 0.5, cy - R * 0.1), paint((255, 255, 255), 0.10))
        c.restore()
        if a < 0.999:
            c.restore()
        c.restore()


class Bangles(It):
    """Three carved gold bangles lying on the velvet, overlapping (generic: no brand, no product)."""
    z = 36

    def __init__(self, cx, cy, r, t_in=-5.0, sparkle=()):
        super().__init__(t_in, None, None, True)
        self.cx, self.cy, self.r, self.spark = cx, cy, r, sparkle
        d = r * 0.86
        self.rings = [(cx - d * 0.62, cy + d * 0.36, 0.00), (cx + d * 0.62, cy + d * 0.36, 0.07), (cx, cy - d * 0.55, 0.13)]

    def bounds(self, res):
        m = self.r * 2.6
        return skia.Rect.MakeLTRB(self.cx - m, self.cy - m, self.cx + m, self.cy + m)

    def cues(self):
        return [("drop", self.t_in + 0.1 * i, 0.06, {}) for i in range(3)] if self.t_in > 0 else []

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or (self.t_in > 0 and t < self.t_in):
            return
        r = self.r
        th = r * 0.19
        for i, (x, y, ph) in enumerate(self.rings):
            ti = self.t_in + 0.1 * i
            if self.t_in > 0 and t < ti:
                continue
            k = ramp(t, ti, 0.12) if self.t_in > 0 else 1.0
            dy = -(1 - ease_out_back(ramp(t, ti, 0.4), 1.6)) * r * 0.25 if self.t_in > 0 else 0.0
            yy = y + dy
            ring = skia.Path()
            ring.addCircle(x, yy, r)
            ring.addCircle(x, yy, r - th)
            ring.setFillType(skia.PathFillType.kEvenOdd)
            c.save(); c.translate(r * 0.05, r * 0.09)
            c.drawPath(ring, paint((0, 0, 0), 0.65 * a * k, blur=r * 0.06))
            c.restore()
            gp = rays(x, yy, (255, 236, 150), (170, 110, 26), n=14, phase=ph)
            gp.setAlphaf(a * k)
            c.drawPath(ring, gp)
            c.drawPath(ring, rad(x, yy, r, [(0, 0, 0, 0), (0, 0, 0, 0), (60, 30, 0, 90), (0, 0, 0, 0)],
                                 [0.0, 0.80, 0.9, 1.0]))
            cp = paint((110, 66, 10), 0.75 * a * k, stroke=r * 0.012)               # carving: notches round the band
            for j in range(72):
                x0_, y0_ = polar(x, yy, r - th * 0.22, j / 72 + ph)
                x1_, y1_ = polar(x, yy, r - th * 0.78, j / 72 + ph)
                c.drawLine(x0_, y0_, x1_, y1_, cp)
            c.drawCircle(x, yy, r - th * 0.5, paint((255, 244, 200), 0.35 * a * k, stroke=r * 0.008))
            c.drawCircle(x, yy, r, paint((90, 54, 6), 0.9 * a * k, stroke=r * 0.012))
            c.drawCircle(x, yy, r - th, paint((90, 54, 6), 0.9 * a * k, stroke=r * 0.012))
        for ts in self.spark:
            kk = bump(t, ts, 0.08, 0.6)
            if kk > 0.01:
                for j, (x, y, ph) in enumerate(self.rings):
                    sx_, sy_ = polar(x, y, r - th * 0.5, 0.86 + 0.1 * j)
                    star(c, sx_, sy_, r * 0.34 * kk, kk * a)


class Page(It):
    """The ivory annual-report page (a recreation): paper, a thin gold rule inside the edge, a soft shadow; rises in."""
    z = 40

    def __init__(self, x0, y0, x1, y1, t_in):
        super().__init__(t_in, None, None, True)
        self.r = (x0, y0, x1, y1)

    def bounds(self, res):
        x0, y0, x1, y1 = self.r
        return skia.Rect.MakeLTRB(x0 - 500, y0 - 500, x1 + 500, y1 + 900)

    def cues(self):
        return [("slide", self.t_in, 0.06, {})]

    def dy(self, t):
        return (1 - ease_out_cubic(ramp(t, self.t_in, 0.45))) * 700

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        a = self.fade(t) * ramp(t, self.t_in, 0.2)
        x0, y0, x1, y1 = self.r
        d = self.dy(t)
        r = skia.Rect.MakeLTRB(x0, y0 + d, x1, y1 + d)
        c.save(); c.translate(50, 90)
        c.drawRect(r, paint((0, 0, 0), 0.6 * a, blur=110))
        c.restore()
        c.saveLayerAlpha(None, int(255 * a))
        c.save(); c.clipRect(r)
        tile_rect(c, tex(res, "paper", 1024), r, BOARD.PAPER_W, ox=x0, oy=y0 + d)
        c.restore()
        c.drawRect(skia.Rect.MakeLTRB(x0 + 90, y0 + d + 90, x1 - 90, y1 + d - 90), paint((186, 140, 52), 0.9, stroke=10))
        c.drawRect(skia.Rect.MakeLTRB(x0 + 120, y0 + d + 120, x1 - 120, y1 + d - 120), paint((186, 140, 52), 0.5, stroke=4))
        c.restore()


class OnPage(It):
    """Wraps an item that is printed on the Page, so it rises with it."""
    def __init__(self, page, item):
        super().__init__(item.t_in, item.t_out, item.z, item.sfx)
        self.page, self.item = page, item

    def bounds(self, res):
        return self.item.bounds(res)

    def cues(self):
        return self.item.cues()

    def draw(self, c, res, t):
        if t < self.page.t_in:
            return
        d = self.page.dy(t)
        a = ramp(t, self.page.t_in, 0.2)
        c.save(); c.translate(0, d)
        if a < 0.999:
            c.saveLayerAlpha(None, int(255 * a))
        self.item.draw(c, res, t)
        if a < 0.999:
            c.restore()
        c.restore()


class Rule(It):
    """A printed rule on the page."""
    z = 60

    def __init__(self, x0, x1, y, w=8.0, rgb=PAPER_INK, double=False):
        super().__init__(-5.0, None, None, False)
        self.x0, self.x1, self.y, self.w, self.rgb, self.double = x0, x1, y, w, rgb, double

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 100, self.y - 100, self.x1 + 100, self.y + 100)

    def draw(self, c, res, t):
        c.drawLine(self.x0, self.y, self.x1, self.y, paint(self.rgb, 0.85, stroke=self.w))
        if self.double:
            c.drawLine(self.x0, self.y + self.w * 3, self.x1, self.y + self.w * 3, paint(self.rgb, 0.85, stroke=self.w))


class Hilite(It):
    """A highlighter stroke sweeping across a printed row (multiply, so the ink stays dark)."""
    z = 55

    def __init__(self, x0, x1, y, h, t_in, rgb=(250, 204, 70), dur=0.35, t_out=None):
        super().__init__(t_in, t_out, None, True)
        self.x0, self.x1, self.y, self.h, self.rgb, self.dur = x0, x1, y, h, rgb, dur

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, self.y - self.h, self.x1 + 200, self.y + self.h)

    def cues(self):
        return [("marker", self.t_in, 0.07, {})]

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        a = self.fade(t)
        u = ease_out_cubic(ramp(t, self.t_in, self.dur))
        x1 = self.x0 + (self.x1 - self.x0) * u
        p = paint(self.rgb, 0.62 * a)
        p.setBlendMode(skia.BlendMode.kMultiply)
        rr = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(self.x0, self.y - self.h / 2, x1, self.y + self.h / 2), 30, 30)
        c.drawRRect(rr, p)


class Ingots(It):
    """Two gold ingots standing as bars (true ratio): heights = values / vmax * H; grow on cue (graphic only:
    their figures are separate Type items that land when the bar is up)."""
    z = 40

    def __init__(self, x, base_y, vals, H, bw, gap, times, dur=0.45):
        super().__init__(min(times) - 0.1, None, None, True)
        self.x, self.base_y, self.vals, self.H, self.bw, self.gap, self.times, self.dur = x, base_y, vals, H, bw, gap, times, dur

    def bar_x(self, i):
        n = len(self.vals)
        return self.x + (i - (n - 1) / 2) * (self.bw + self.gap)

    def top(self, i):
        return self.base_y - self.vals[i] / max(self.vals) * self.H

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 2400, self.base_y - self.H - 600, self.x + 2400, self.base_y + 600)

    def cues(self):
        return [("slide", tt, 0.07, {}) for tt in self.times]

    def draw(self, c, res, t):
        for i, v in enumerate(self.vals):
            ti = self.times[i]
            if t < ti:
                continue
            u = ease_out_cubic(ramp(t, ti, self.dur))
            h = v / max(self.vals) * self.H * u
            x = self.bar_x(i)
            x0, x1 = x - self.bw / 2, x + self.bw / 2
            y1 = self.base_y
            y0 = y1 - h
            if h < 2:
                continue
            bev = min(self.bw * 0.14, h * 0.3)
            body = skia.Path()
            body.moveTo(x0 + bev, y0); body.lineTo(x1 - bev, y0); body.lineTo(x1, y0 + bev); body.lineTo(x1, y1)
            body.lineTo(x0, y1); body.lineTo(x0, y0 + bev); body.close()
            c.save(); c.translate(40, 60)
            c.drawPath(body, paint((0, 0, 0), 0.6, blur=60))
            c.restore()
            c.drawPath(body, lin(x0, 0, x1, 0, [(170, 108, 24), (255, 226, 130), (236, 182, 70), (196, 132, 36),
                                                 (150, 92, 18)], [0.0, 0.25, 0.5, 0.78, 1.0]))
            top = skia.Path()
            top.moveTo(x0 + bev, y0); top.lineTo(x1 - bev, y0); top.lineTo(x1 - bev * 1.6, y0 + bev); top.lineTo(x0 + bev * 1.6, y0 + bev)
            top.close()
            c.drawPath(top, paint((255, 246, 200), 0.85))
            c.drawPath(body, paint((90, 54, 6), 0.9, stroke=8))


class Loupe(It):
    """A jeweller's folding loupe that slides over a tag and magnifies it: keys = [(t, x, y)] for the lens centre."""
    z = 80

    def __init__(self, target, keys, r, mag=1.55, t_in=0.0):
        super().__init__(t_in, None, None, True)
        self.target, self.keys, self.r, self.mag = target, keys, r, mag

    def pos(self, t):
        return keyed([(k[0], k[1]) for k in self.keys], t), keyed([(k[0], k[2]) for k in self.keys], t)

    def bounds(self, res):
        xs = [k[1] for k in self.keys]
        ys = [k[2] for k in self.keys]
        m = self.r * 2.2
        return skia.Rect.MakeLTRB(min(xs) - m, min(ys) - m, max(xs) + m, max(ys) + m)

    def cues(self):
        return [("slide", self.t_in, 0.08, {})]

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        a = ramp(t, self.t_in, 0.2)
        x, y = self.pos(t)
        r = self.r
        # hinge tab + case arm (black)
        arm = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x + r * 0.7, y + r * 0.55, x + r * 1.9, y + r * 1.05), r * 0.2, r * 0.2)
        c.save(); c.translate(x, y); c.rotate(28); c.translate(-x, -y)
        c.drawRRect(arm, paint((0, 0, 0), 0.5 * a, blur=40))
        c.drawRRect(arm, lin(0, y + r * 0.55, 0, y + r * 1.05, [(60, 62, 66), (16, 16, 18)]))
        c.restore()
        c.drawCircle(x + r * 0.08, y + r * 0.16, r * 1.12, paint((0, 0, 0), 0.55 * a, blur=r * 0.15))
        c.save()
        cp = skia.Path(); cp.addCircle(x, y, r)
        c.clipPath(cp, doAntiAlias=True)
        c.drawCircle(x, y, r, paint((10, 40, 30), a))
        c.translate(x, y); c.scale(self.mag, self.mag); c.translate(-x, -y)
        self.target.draw(c, res, t)
        c.restore()
        c.drawCircle(x, y, r, rad(x, y, r, [(255, 255, 255, 0), (255, 255, 255, 0), (0, 0, 0, 70)], [0.0, 0.75, 1.0]))
        c.drawOval(skia.Rect.MakeLTRB(x - r * 0.75, y - r * 0.85, x + r * 0.2, y - r * 0.3), paint((255, 255, 255), 0.16 * a))
        rim = lin(x - r, y - r, x + r, y + r, [(110, 114, 122), (22, 22, 24), (70, 72, 78)])
        rim.setStyle(skia.Paint.kStroke_Style); rim.setStrokeWidth(r * 0.14); rim.setAlphaf(a)
        c.drawCircle(x, y, r * 1.06, rim)
        c.drawCircle(x, y, r * 1.0, paint((200, 204, 212), 0.8 * a, stroke=r * 0.02))


# ------------------------------------------------------------------ frame furniture (screen space)
class Band(Item):
    """Bottom (top=False): from y down, dark velvet, so the captions and the fixed lines sit on a plain surface and
    nothing of the story shows through. Top (top=True): a dark fade (the player's icons)."""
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
        if not self.top:
            c.save(); c.clipRect(r); c.setMatrix(m)
            v = res.view
            tile_rect(c, tex(res, "velvet", 1024), v, BOARD.VELVET_W, ox=0.0, oy=0.0)
            c.restore()
            c.drawRect(r, lin(0, y0, 0, H, [(0, 0, 0, 150), (0, 0, 0, 185), (0, 0, 0, 205)], [0.0, 0.3, 1.0]))
        else:
            c.drawRect(r, paint((0, 0, 0), 0.6))
        mk = lin(0, y0, 0, y1, [(0, 0, 0, 0), (0, 0, 0, 255)])
        mk.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(skia.Rect.MakeLTRB(0, min(y0, y1), W, max(y0, y1)), mk)
        c.restore()
        c.restore()


class Disclaimer(Item):
    """The fixed lines just under the scene, all film long."""
    z = 97

    def __init__(self, lines, frac_y=0.684, size_frac=0.0165, gap=0.024):
        super().__init__(-5.0, None, None, False)
        self.lines, self.fy, self.fs, self.gap = lines, frac_y, size_frac, gap

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, H = size.width(), size.height()
        c.save(); c.resetMatrix()
        fs = min([H * self.fs] + [fit(res, s, 0.78 * W, "fixed", 0.0) for s in self.lines])
        for i, s in enumerate(self.lines):
            x, y = 0.465 * W, H * (self.fy + i * self.gap)
            dtext(c, res, s, x, y, fs, "fixed", paint((0, 0, 0), 0.85, blur=fs * 0.25), 0.0, "center")
            dtext(c, res, s, x, y, fs, "fixed", paint((232, 226, 210), 0.92), 0.0, "center")
        c.restore()


# ------------------------------------------------------------------ the film
def build_film(doc):
    global LOOP
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    # the delivered video has floor(dur * fps) frames (measured: 1217 for 40.592 s), so periodic motion repeats on that
    LOOP = math.floor(dur * 30) / 30
    BOARD.make()
    look = dict(board="charcoal.png", bg=BG, grade=(1.02, 1.0, 0.97), grain=0.016, glow=0.26, vignette=0.6, curve=0.14,
                dim=DIM)
    film = Film(dur, fps=30, look=look)
    kit.use_look("charcoal")
    film.fade_in, film.fade_out = 0.0, 0.0                       # the last frame IS the first frame
    film.room_tone = []                                         # the room is in make_score.py (a showroom hush)
    add = film.add
    film._frames = []
    film._labels = []
    res = doc.res()

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.16, zmax=1.6, radius=None):
        """Camera key that frames the world box x0..x1, y0..y1 between LEFT_F..RIGHT_F and TOP_F..BOT_F."""
        zw, zh = (RIGHT_F - LEFT_F) * FW / (x1 - x0), (BOT_F - TOP_F) * FH / (y1 - y0)
        z = min(zmax, zw, zh) * k
        film._frames.append((round(t, 2), round(zw, 3), round(zh, 3)))
        cx = (x0 + x1) / 2 + (0.5 - (LEFT_F + RIGHT_F) / 2) * FW / z
        cy = (y0 + y1) / 2 + (0.5 - (TOP_F + BOT_F) / 2) * FH / z
        film.cam(t, cx, cy, z, rot)
        lx, ly = light or ((x0 + x1) / 2, (y0 + y1) / 2)
        film.focus(t, lx, ly, radius or 0.7 * FH / z, strength)
        return z

    def typ(*a, **kw):
        it = add(Type(*a, **kw))
        film._labels.append(it)
        return it

    def tag(*a, **kw):
        it = add(Tag(*a, **kw))
        film._labels.append(it)
        return it

    hold0 = math.ceil((dur - 0.6) * 30) / 30                     # the last 0.6 s hold the frame-0 key

    # ------------------------------------------------------------ word times
    t1_ninety, t1_rev, t1_jew = W(1, "ninety"), W(1, "revenue"), W(1, "jewelry")
    t2_watches, t2_started = W(2, "watches"), W(2, "started")
    t3_nineteen, t3_watch, t3_tata, t3_venture = W(3, "nineteen"), W(3, "watch"), W(3, "Tata"), W(3, "venture")
    t4_nineties, t4_tanishq, t4_jew = W(4, "nineties"), W(4, "Tanishq"), W(4, "jewelry")
    t5_open, t5_annual = W(5, "open"), W(5, "annual")
    t6_eighty, t6_crore = W(6, "eighty"), W(6, "crore")
    t7_seventy, t7_crore = W(7, "seventy"), W(7, "crore")
    t8_five, t8_about = W(8, "Five"), W(8, "About")
    t9_watch, t9_fills, t9_fifty, t9_hour = W(9, "watch"), W(9, "fills"), W(9, "fifty"), W(9, "hour")
    t10_watches, t10_four = W(10, "watches"), W(10, "four")
    t11_gold, t11_wed, t11_move, t11_wrist = W(11, "gold"), W(11, "weddings"), W(11, "move"), W(11, "wrist")
    t12_name, t12_business = W(12, "name"), W(12, "business")
    t13_read, t13_money, t13_comes, t13_because = W(13, "Read"), W(13, "money"), W(13, "comes"), W(13, "because")
    t_reset = L(11) + 0.6                                         # A2 back to its frame-0 state (off camera)

    # ============================================================ the world
    sc = Showcase()
    film.items[film.items.index(film.board)] = sc
    film.board = sc
    TW = 1720.0                                                   # half the width of a cluster's content
    TR = 2050.0                                                   # half the width of a tray's velvet

    # ============================================================ A2: the hook and the dial, lines 1, 2, 9, 10, 13
    y = R2
    qS = 380.0
    q_base = [y + 330, y + 790, y + 1250]
    for i, s in enumerate(F.Q_TXT):                             # (away while the camera frames the dial, lines 9-10)
        typ(s, AX, q_base[i], qS, metal="rose" if i == 2 else "gold", max_w=3300, glint=(0.45 + 0.12 * i,) if i < 2 else (),
            away=(L(9) - 0.25, t_reset))
    num_base = y + 2050
    typ(F.SHARE_TXT, AX, num_base, 860.0, glint=(t1_ninety + 0.05, t1_jew + 0.1))
    tag_y = y + 2650
    J, WF = F.JEWEL_SHARE, F.WATCH_SHARE
    DR = 900.0
    dcx, dcy = AX, y + 4190
    hook_tag = tag([(-5.0, F.HOOK_TAG_A, [200, 260]), (t9_fifty - 0.03, F.HOOK_TAG_B, [200, 260]),
                    (t_reset, F.HOOK_TAG_A, [200, 260])], AX + 760, tag_y, rot=1.5,
                   to=polar(dcx, dcy, DR * 0.62, 0.11), hole_left=True)
    watch_mid = J + WF / 2
    watch_tag = tag([(-5.0, F.WATCH_TAG_A, [220, 300]), (t10_four - 0.03, F.WATCH_TAG_B, [220, 300]),
                     (t_reset, F.WATCH_TAG_A, [220, 300])], AX - 1000, tag_y, rot=-1.2,
                    to=polar(dcx, dcy, DR * 0.62, watch_mid), hole_left=False)
    watch_tag.swings = (t2_watches - 0.05,)
    t_drain0, t_drain1 = L(9) + 0.12, L(9) + 0.42
    t_sweep0 = max(t_drain1 + 0.1, t9_fills - 0.15)
    fronts = [(-5.0, 1.0), (t_drain0, 1.0), (t_drain1, 0.0), (t_sweep0, 0.0), (t9_fifty, J), (t10_watches - 0.05, J),
              (t10_four, J + WF), (E(10) + 0.12, J + WF), (E(10) + 0.6, 1.0)]
    hand = [(-5.0, J), (t_drain0, J), (t_drain1, 0.0), (t_sweep0, 0.0), (t9_fifty, J), (t10_watches - 0.05, J),
            (t10_four, J + WF), (t_reset, J + WF), (t_reset + 0.4, J)]
    add(Strap(dcx - DR * 0.47, y + 2600, dcx + DR * 0.47, dcy - DR * 1.25))
    add(Strap(dcx - DR * 0.47, dcy + DR * 1.25, dcx + DR * 0.47, y + 5800))
    dial = add(Dial(dcx, dcy, DR, [(J, "gold"), (WF, "steel"), (1 - J - WF, "dark")], fronts, hand,
                    glint=(t1_jew - 0.1,)))
    dial.pulse_steel = (t2_watches - 0.05,)
    under_y = dcy + DR * 1.15 + 110 + 157
    under_tag = tag([(-5.0, F.UNDER_TAG_A, [165]), (L(9) + 0.55, F.UNDER_TAG_B, [165]), (t_reset, F.UNDER_TAG_A, [165])],
                    AX, under_y, rot=-0.8, to=(AX - 1300, under_y - 420))
    a2_bot = under_y + 170
    bA2 = (AX - TW, y - 10, AX + TW, a2_bot + 20)
    bA2d = (AX - TW, num_base - 700, AX + TW, a2_bot + 20)
    add(Tray(AX - TR, y - 320, AX + TR, a2_bot + 380))

    # ============================================================ A1: 1984, the watch, line 3
    y = R1
    typ(F.Y1984_TXT, AX, y + 720, 1000.0, land=t3_nineteen - 0.03, ph="\u2013\u2013\u2013\u2013", t_in=L(3) - 0.3,
        glint=(t3_nineteen + 0.35,))
    wcx, wcy = AX + 60, y + 2700
    add(Wristwatch(wcx, wcy, 620.0, t_in=L(3) - 0.25, rot=-6.0, strap=1550.0))
    tag([(-5.0, F.WATCHCO_TAG, [250])], AX - 80, y + 1180, t_in=t3_watch - 0.05, rot=-1.5, thread=(-650, 220))
    tag([(-5.0, F.JV_TAG, [240])], AX - 520, y + 3950, t_in=t3_tata - 0.05, rot=2.0, thread=(-560, -380))
    tag([(-5.0, F.WATCHPROD_TAG, [185, 155])], AX + 330, y + 4520, t_in=t3_venture - 0.1, rot=-1.2, thread=(-760, -120))
    bA1 = (AX - TW, y - 10, AX + TW, y + 4850)
    add(Tray(AX - TR, y - 320, AX + TR, y + 5150))

    # ============================================================ B1: the 1990s, Tanishq, line 4
    y = R1
    typ(F.Y1990_TXT, BX, y + 720, 1000.0, land=t4_nineties - 0.03, ph="\u2013\u2013\u2013\u2013", t_in=L(4) - 0.3,
        glint=(t4_nineties + 0.35,))
    add(Bangles(BX, y + 2250, 600.0, t_in=L(4) - 0.2, sparkle=(t4_tanishq + 0.05,)))
    typ(F.TANISHQ_TXT, BX, y + 3780, 620.0, t_in=t4_tanishq - 0.05, glint=(t4_tanishq + 0.3,))
    tag([(-5.0, F.TANISHQ_TAG, [190, 190, 150])], BX + 120, y + 4400, t_in=t4_jew + 0.1, rot=1.2, thread=(-700, -300))
    bB1 = (BX - TW, y - 10, BX + TW, y + 4850)
    add(Tray(BX - TR, y - 320, BX + TR, y + 5150))

    # ============================================================ B2: the annual-report page, lines 5-8
    y = R2
    px0, px1, py0, py1 = BX - 1700, BX + 1700, y + 120, y + 4760
    page = add(Page(px0, py0, px1, py1, L(5) - 0.3))
    lx, rx = px0 + 260, px1 - 260

    def on(it):
        w = add(OnPage(page, it))
        film._labels.append(it)
        return it

    on(Type(F.PAGE_HEAD_TXT, BX, y + 470, 150.0, font="tag", metal=PAPER_MUTE, track=0.04, max_w=2850))
    on(Type(F.SEG_HEAD_TXT, BX, y + 880, 270.0, metal=PAPER_INK, max_w=2850))
    on(Type(F.SEG_SUB_TXT, BX, y + 1120, 150.0, font="tag", metal=PAPER_MUTE, track=0.04, max_w=2850))
    on(Type(F.CRORE_TXT, rx, y + 1380, 150.0, font="tag", metal=PAPER_MUTE, align="right", track=0.04))
    add(OnPage(page, Rule(lx, rx, y + 1250, 7)))
    rows_y = {"JEWELLERY": y + 1760, "WATCHES": y + 2520, "EYECARE": y + 3080, "OTHERS": y + 3360, "CORPORATE": y + 3640}
    land_t = {"JEWELLERY": t7_seventy - 0.03, "WATCHES": t8_five - 0.03}
    for name, val in F.ROWS:
        ry = rows_y[name]
        big = name in land_t
        on(Type(name, lx, ry, 250.0 if big else 185.0, font="tag", metal=PAPER_INK if big else PAPER_MUTE, align="left",
                track=0.04))
        if big:
            on(Type(val, rx, ry + 20, 380.0, metal=PAPER_INK, align="right", land=land_t[name], ph=F.NUM_PH))
        else:
            on(Type(val, rx, ry, 230.0, metal=PAPER_MUTE, align="right"))
    GOLD_INK = (150, 98, 18)
    STEEL_INK = (70, 84, 104)
    on(Type(F.JEWEL_OF_TXT, lx, rows_y["JEWELLERY"] + 250, 170.0, font="tag", metal=GOLD_INK, align="left",
            t_in=E(7) - 0.25, track=0.04))
    on(Type(F.WATCH_OF_TXT, lx, rows_y["WATCHES"] + 250, 170.0, font="tag", metal=STEEL_INK, align="left",
            t_in=t8_about + 0.15, track=0.04))
    add(OnPage(page, Rule(lx, rx, y + 3830, 6, double=True)))
    tot_y = y + 4280
    on(Type(F.TOTAL_ROW[0], lx, tot_y, 260.0, font="tag", metal=PAPER_INK, align="left", track=0.06))
    on(Type(F.TOTAL_ROW[1], rx, tot_y + 20, 400.0, metal=PAPER_INK, align="right", land=t6_eighty - 0.03, ph=F.NUM_PH))
    on(Type(F.REC_TXT, BX, y + 4560, 120.0, font="tag", metal=PAPER_MUTE, track=0.04, max_w=2850))
    add(OnPage(page, Hilite(lx - 60, rx + 60, tot_y - 110, 330, t6_eighty + 0.05)))
    add(OnPage(page, Hilite(lx - 60, rx + 60, rows_y["JEWELLERY"] - 100, 330, t7_seventy + 0.05)))
    add(OnPage(page, Hilite(lx - 60, rx + 60, rows_y["WATCHES"] - 100, 330, t8_five + 0.05, rgb=(176, 198, 226))))
    bB2 = (BX - TW, y + 100, BX + TW, py1 + 40)
    add(Tray(BX - TR, y - 320, BX + TR, max(py1 + 380, a2_bot + 380)))

    # ============================================================ A3: gold prices and weddings, line 11
    y = R3
    typ(F.GOLD_TXT, AX, y + 340, 440.0, t_in=t11_gold - 0.05, glint=(t11_gold + 0.4,), max_w=3300)
    base = y + 1650
    ing = add(Ingots(AX, base, [F.GOLD_YOY_Q1, F.GOLD_YOY_Q4], 900.0, 520.0, 900.0,
                     [t11_gold + 0.1, t11_gold + 0.3]))
    typ(F.GOLD_Q1_TXT, ing.bar_x(0), ing.top(0) - 60, 230.0, t_in=t11_gold + 0.5, sparkle=False)
    typ(F.GOLD_Q4_TXT, ing.bar_x(1), ing.top(1) - 60, 300.0, t_in=t11_gold + 0.7)
    typ("Q1", ing.bar_x(0), base + 250, 190.0, font="tag", metal=IVORY, t_in=t11_gold + 0.1, track=0.06, shadow=False)
    typ("Q4", ing.bar_x(1), base + 250, 190.0, font="tag", metal=IVORY, t_in=t11_gold + 0.3, track=0.06, shadow=False)
    tag([(-5.0, F.GOLD_TAG, [190, 160])], AX + 80, y + 2290, t_in=t11_gold + 0.6, rot=-1.0, thread=(-700, -200))
    typ(F.WED_TXT, AX, y + 3000, 440.0, t_in=t11_wed - 0.05, glint=(t11_wed + 0.35,), max_w=3300)
    tag([(-5.0, F.MORE_TAG, [230])], AX - 60, y + 3330, t_in=t11_move - 0.05, rot=1.2, thread=(-650, 160))
    typ(F.WRIST_TXT, AX, y + 3950, 330.0, metal="steel", t_in=t11_wrist - 0.05, max_w=3200)
    bA3 = (AX - TW, y - 10, AX + TW, y + 4060)
    add(Tray(AX - TR, y - 320, AX + TR, y + 4360))

    # ============================================================ B3: the lesson, lines 12-13
    y = R3
    typ(F.LESSON_TXT[0], BX, y + 330, 400.0, t_in=L(12) - 0.2, max_w=3300, sound=False)   # (silent: 'A' must cut through)
    typ(F.LESSON_TXT[1], BX, y + 840, 400.0, metal="rose", t_in=t12_business - 0.05, max_w=3300,
        glint=(t12_business + 0.3,))
    les_tag = tag([(-5.0, F.LESSON_TAG, [290, 290])], BX + 60, y + 1760, t_in=t12_business + 0.15, rot=-1.0,
                  thread=(-600, -420))
    les_tag.swings = (t13_read,)
    tag([(-5.0, F.NFA_TAG, [210])], BX - 120, y + 2720, t_in=E(12) - 0.05, rot=1.5, thread=(-600, 140))
    add(Loupe(les_tag, [(t13_read + 0.05, BX - 2300, y + 1900), (t13_read + 0.45, BX - 900, y + 1640),
                        (t13_money + 0.1, BX + 250, y + 1700), (t13_because, BX + 900, y + 1880)], 430.0, mag=1.15,
              t_in=t13_read + 0.05))
    bB3 = (BX - TW, y - 10, BX + TW, y + 2960)
    add(Tray(BX - TR, y - 320, BX + TR, y + 4360))

    # ============================================================ loose beads in the gaps between the trays
    pts = []
    for i in range(70):
        u, v_ = hsh(i, 21), hsh(i, 22)
        if i % 2 == 0:                                            # the gap between the columns
            x = (AX + BX) / 2 + (u - 0.5) * 900
            y = R1 - 600 + v_ * (R3 + 5000 - R1)
        else:                                                     # the gaps between the rows
            gy = [R2 - 650, R3 - 650][i % 4 // 2]
            x = AX - 2400 + u * (BX - AX + 4800)
            y = gy + (v_ - 0.5) * 500
            if not (AX + TR + 250 < x < BX - TR - 250) and abs(y - gy) > 160:
                continue
        r = 45 + 55 * hsh(i, 23)
        pts.append((x, y, r, "gold" if hsh(i, 24) > 0.45 else "pearl"))
    add(Loose(pts))

    # ============================================================ lights
    def win(a, b):
        return [(-5.0, 0.25), (a - 0.4, 0.25), (a, 1.0), (b, 1.0), (b + 0.5, 0.25)]
    add(Spots([
        (AX, R2 + 2700, 3200, [(-5.0, 1.0), (E(2) + 0.2, 1.0), (L(3) + 0.3, 0.25), (L(9) - 0.2, 0.25), (L(9) + 0.3, 1.0),
                               (E(10) + 0.3, 1.0), (L(11) + 0.5, 0.25), (t13_comes, 0.25), (hold0 - 0.1, 1.0)]),
        (AX, R1 + 2400, 3000, win(L(3), E(3) + 0.2)),
        (BX, R1 + 2400, 3000, win(L(4), E(4) + 0.2)),
        (BX, R2 + 2400, 3000, win(L(5), E(8) + 0.2)),
        (AX, R3 + 2000, 3000, win(L(11), E(11) + 0.2)),
        (BX, R3 + 1500, 2800, win(L(12), t13_comes)),
    ]))

    # ============================================================ camera
    z0 = frame(0.0, *bA2, rot=-0.1)
    frame(t1_jew, *bA2, rot=-0.08, k=1.012)
    frame(E(1) + 0.1, *bA2, rot=-0.06, k=1.02, light=(dcx, dcy))
    frame(t2_watches + 0.25, *bA2, rot=-0.04, k=1.025, light=(AX - 700, tag_y + 400))
    frame(E(2) + 0.2, *bA2, rot=-0.03, k=1.03, light=(AX - 400, tag_y + 600))
    frame(L(3) + 0.35, *bA1, rot=0.1)
    frame(t3_tata, *bA1, rot=0.08, k=1.015)
    frame(E(3) + 0.15, *bA1, rot=0.06, k=1.025)
    frame(L(4) + 0.35, *bB1, rot=-0.08)
    frame(t4_tanishq + 0.15, *bB1, rot=-0.06, k=1.015)
    frame(E(4) + 0.2, *bB1, rot=-0.05, k=1.025)
    frame(L(5) + 0.45, *bB2, rot=0.08)
    frame(t6_eighty + 0.25, *bB2, rot=0.07, k=1.012, light=(BX, tot_y - 300))
    frame(t7_seventy + 0.25, *bB2, rot=0.06, k=1.02, light=(BX, rows_y["JEWELLERY"]))
    frame(t8_five + 0.25, *bB2, rot=0.05, k=1.026, light=(BX, rows_y["WATCHES"]))
    frame(E(8) + 0.1, *bB2, rot=0.05, k=1.03, light=(BX, rows_y["WATCHES"] + 300))
    frame(L(9) + 0.35, *bA2d, rot=-0.08, light=(dcx, dcy - 300))
    frame(t9_fifty + 0.2, *bA2d, rot=-0.06, k=1.015, light=(dcx, dcy - 300))
    frame(t10_four + 0.2, *bA2d, rot=-0.05, k=1.025, light=(dcx - 300, dcy - 600))
    frame(E(10) + 0.25, *bA2d, rot=-0.04, k=1.03, light=(dcx, dcy - 300))
    frame(L(11) + 0.35, *bA3, rot=0.08)
    frame(t11_wrist, *bA3, rot=0.06, k=1.015)
    frame(E(11) + 0.1, *bA3, rot=0.05, k=1.025)
    frame(L(12) + 0.3, *bB3, rot=-0.06)
    frame(t13_money, *bB3, rot=-0.05, k=1.015)
    frame(t13_comes, *bB3, rot=-0.04, k=1.02)
    t_A = hold0 - 0.06
    frame(t_A, *bA2, rot=-0.1)

    def wob(t):
        hx = 7 * math.sin(t * 0.83 + 1.3) + 4 * math.sin(t * 1.71 + 0.2) + 2.5 * math.sin(t * 3.3)
        hy = 6 * math.sin(t * 0.67 + 2.1) + 3.5 * math.sin(t * 1.93 + 1.1) + 2 * math.sin(t * 2.9 + 0.5)
        hr = 0.12 * math.sin(t * 0.51 + 0.4) + 0.05 * math.sin(t * 1.37)
        return hx, hy, hr
    k0 = [k for k in film.cam_keys if k[0] == 0.0][0]
    w0 = wob(0.0)
    n0 = int(math.ceil((dur - 0.6) * 30))
    hold = [n / 30 for n in range(n0, int(math.floor(dur * 30)) + 1)] + [dur]
    assert t13_comes + 0.35 < t_A < hold[0] - 0.05, ("no room for the loop", t13_comes, t_A, hold[0])
    assert t_reset + 0.6 < t13_comes, "the dial and its tags must be back in their frame-0 state before the camera returns"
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

    # ============================================================ sound
    film.cue("impact", t1_ninety - 0.02, 0.06)
    film.cue("shimmer", t1_jew + 0.05, 0.06)
    film.cue("impact", t3_nineteen - 0.02, 0.08)
    film.cue("impact", t4_nineties - 0.02, 0.07)
    film.cue("shimmer", t4_tanishq + 0.05, 0.07)
    film.cue("impact", t6_eighty - 0.02, 0.08)
    film.cue("impact", t7_seventy - 0.02, 0.09)
    film.cue("shimmer", t7_seventy + 0.1, 0.05)
    film.cue("impact", t8_five - 0.02, 0.07)
    film.cue("clock", t_sweep0, 0.05, dur=max(0.5, t9_fifty - t_sweep0))
    film.cue("impact", t9_fifty - 0.02, 0.09)
    film.cue("impact", t10_four - 0.02, 0.08)
    film.cue("shimmer", t11_gold + 0.4, 0.06)
    film.cue("shimmer", t12_business + 0.3, 0.05)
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
        if any(-0.2 <= s - t_w <= 0.9 for s in starts):   # a whoosh that rings into a line's first words stays soft
            g_w = min(g_w, 0.12)
        if any(s - 0.1 <= t_w <= e for s, e in zip(starts, ends)):    # ... and one under speech
            g_w = min(g_w, 0.16)
        if any(L(i) - 0.7 <= t_w <= L(i) + 0.1 for i in (12,)):     # line 12 opens on a soft 'A': a whoosh tail
            continue                                                  # made Whisper hear 'The company's'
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
        if x["type"] in ("slide", "tick", "pencil", "ticks", "marker", "click"):
            g = min(g, 0.1)
        if x["type"] != "whoosh" and any(-0.15 <= x["t"] - s0 <= 0.3 for s0 in starts if s0 > 0.5):
            g = min(g, 0.05)
        if x["type"] in ("slide", "tick", "pencil", "click", "shimmer", "ticks", "marker", "pop", "drop") and \
                any(a_ - 0.05 <= x["t"] <= b_ for a_, b_ in spans):
            g = min(g, 0.04)
        film.sfx.append(dict(x, gain=round(g, 3)))
    film._z0 = z0
    film._hits = dict(t0=0.0, l1=E(1) - 0.1, l2=E(2), l3=E(3) + 0.1, l4=E(4) + 0.1, l5=E(5), l6=E(6) + 0.1,
                      l7=E(7) + 0.1, l8=E(8) + 0.1, l9=t9_fifty + 0.4, l10=E(10) + 0.2, l11=E(11) + 0.1,
                      l12=E(12) + 0.05, l13=t13_money + 0.3, end=dur - 0.2)
    film._timing_report = T.report()
    return film
