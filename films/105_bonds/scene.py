"""105 WHY DO BOND PRICES FALL WHEN INTEREST RATES RISE?  Vertical Short (1080x1920) on this film's own board, THE BANK
COUNTER AT NIGHT (make_board.py): the camera hangs straight above a slab of black Portoro marble, near-black stone with
a loose network of warm gold veins, under a few pools of lamp light. Everything on it belongs at the counter where a
bond is bought and sold: lettering gilded straight onto the stone (gold leaf, the way old banks lettered their marble),
an index card with an IOU in blue ballpoint, engraved certificates (cream paper, guilloche borders, a sheet of coupons
to tear off), manila price tags tied on with twine, a brass rate board with a flip number, rubber stamps, a brass
seesaw on a marble pivot and a price curve gilded under it.

One colour per meaning, kept the whole film: GOLD is your bond and its money (the coupon, the $1,000, its price);
GREEN is the new bonds and the rate they pay; RED is the loss; CREAM is plain words; navy is the engraving ink of
your certificate (the new bond's certificate is engraved in green).

Remake of 046_bonds_friend: every figure comes from facts.py (the old spec's example, price() / irr() and asserts, plus
checks of every string shown); script.json fact_notes maps them line by line. Nothing was researched again. It is an
ILLUSTRATION: the certificates say so, and so does the note under the hook. Figures appear whole on their word
(land=True): no frame ever shows a passing number.

The board is a loop, like the Short:
    left column (x = XL, going down)              right column (x = XR, going up)
    A  HOOK (frame 0): WHY DID THIS / BOND        J  YOUR CHOICE: HOLD ($1,000 back, still 4%) or SELL NOW
       LOSE $77?, your certificate, its price        (about $923, -$77: REAL)  (lines 12-14) -> back to A
       tag ($1,000 struck, $923), -$77 (1-2)      I  the SEESAW (RATES / PRICES) and the gilded price curve (10-11)
    B  A BOND = A LOAN: the IOU card (3)          H  what a buyer earns: $923 -> 5%, a new bond $1,000 -> 5% (9)
    C  the certificate, its coupon sheet, the     F  your bond vs a new bond, both tagged $1,000; your tag drops to
       $40 coupon torn off (4); MATURITY (5)         about $923 (7-8)
    E  THE TWIST: the rate board flips 4% -> 5% (6)  --->  (whip right)

World units are 4K px at zoom 1; a vertical frame at zoom z shows 3840/z x 6827/z. kit.Cam keeps every hero in the top
70 % / left 88 %; kit.CaptionBand keeps the caption band clean (the marble board redrawn below 70 %). Every time comes
from the voice (kit.Timing).

Items written here: MarbleBoard (the marble tile at full size), MarbleVeil (an old cluster sinks back into the stone),
Glow / Flash (from 101-104), Letter (gilt / flat / ink lettering; land=True for figures), Certificate (engraved bond:
guilloche border, corner rosettes, medallion), CouponSheet (perforated coupons that tear off and light up), IndexCard,
PriceTag (manila tag with a brass eyelet, tied with twine), RateBoard (brass frame, split-flap figure), Seesaw (brass
beam on a marble pivot, springs to each side), PriceCurve (the gilded curve, its points and a bead), Rule (an engraved
gilt line with an arrowhead).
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
from kit import Cam, Timing, fit                                                 # noqa: E402
from engine import (LOOKS, SAMPLING, Board, Film, Item, PenMark, Stamp, clamp, ease_in_out,  # noqa: E402
                    ease_out_cubic, paint, partial_path, ramp, text_width, tile_image)

# ------------------------------------------------------------------ the look
CREAM = (240, 232, 214)          # plain words on the stone
CREAM_M = (176, 168, 152)        # small print on the stone
GOLD = (238, 194, 92)            # your bond, its money
GREEN = (88, 210, 150)           # new bonds, the rate
RED = (238, 86, 66)              # the loss
INK = (22, 36, 78)               # navy engraving ink (your certificate)
INK_G = (16, 96, 64)             # green engraving ink (the new bond)
INK_M = (96, 92, 98)             # grey print on paper
INK_R = (150, 40, 32)            # red print on paper
PAPER = (243, 237, 222)
PAPER_EDGE = (206, 196, 176)
MANILA = (232, 214, 170)
STAMP_RED = (182, 34, 28)
STAMP_GREEN = (24, 122, 72)
PEN = (32, 58, 156)              # blue ballpoint
BG = (8, 8, 9)
DIM = (3, 3, 4)
WARM = (255, 222, 172)           # lamp light

XL, XR = -2400.0, 2400.0         # the two columns of the counter
CW = 3400                        # cluster width
FH = kit.FORMATS["short"]["fh"]


# ------------------------------------------------------------------ helpers
def rrect(x0, y0, x1, y1, r):
    return skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y1), r, r)


def dtext(c, res, text, x, y, size, font, p, track=0.0, align="center"):
    """draw_text with any paint (shader, blur, blend), letter tracking as the engine does it. Returns the width."""
    f = res.font(font, size)
    widths = f.getWidths(f.textToGlyphs(text))
    gap = track * size
    total = sum(widths) + gap * (len(text) - 1)
    x0 = x - total / 2 if align == "center" else x - total if align == "right" else x
    cx = x0
    for i, ch in enumerate(text):
        c.drawString(ch, cx, y, f, p)
        cx += widths[i] + gap
    return total


_CAP = {}


def cap_h(res, font, size):
    """Cap height measured on the H glyph."""
    if font not in _CAP:
        f = res.font(font, 1000)
        _CAP[font] = -f.getPath(f.textToGlyphs("H")[0]).computeTightBounds().top() / 1000
    return _CAP[font] * size


def lerp(a, b, u):
    return tuple(int(x + (y - x) * u) for x, y in zip(a, b))


def shade(rgb, k):
    return tuple(int(clamp(v * k, 0, 255)) for v in rgb)


def lighten(rgb, k):
    return tuple(int(v + (255 - v) * k) for v in rgb)


def drop(t, t_in, dur=0.35):
    """A thing laid down on the counter: (scale, alpha, lift 0..1)."""
    if t_in <= 0:
        return 1.0, 1.0, 0.0
    u = ramp(t, t_in, dur)
    return 1 + 0.12 * (1 - ease_out_cubic(u)), ramp(t, t_in, 0.08), 1 - ease_out_cubic(u)


def mult(a):
    p = skia.Paint(); p.setAlphaf(clamp(a)); p.setBlendMode(skia.BlendMode.kMultiply)
    return p


def shadow_rr(c, rr, a, lift=0.0, dx=30, dy=50, blur=40):
    c.save(); c.translate(dx * (1 + 2 * lift), dy * (1 + 2 * lift))
    c.drawRRect(rr, paint((0, 0, 0), a, blur=blur * (1 + lift)))
    c.restore()


def rot_pt(px, py, x, y, deg):
    """(x, y) turned by deg about (px, py)."""
    r = math.radians(deg)
    dx, dy = x - px, y - py
    return px + dx * math.cos(r) - dy * math.sin(r), py + dx * math.sin(r) + dy * math.cos(r)


def wavy_ring(R, amp, lobes, phase, n=540):
    p = skia.Path()
    for i in range(n + 1):
        th = 2 * math.pi * i / n
        r = R * (1 + amp * math.sin(lobes * th + phase))
        (p.moveTo if i == 0 else p.lineTo)(r * math.cos(th), r * math.sin(th))
    p.close()
    return p


def rosette(R, rings=9, lobes=18, amp=0.16, n=540):
    """Interlaced wavy rings: the engraved rosette of a certificate."""
    return [wavy_ring(R * (0.62 + 0.38 * k / max(1, rings - 1)), amp * (1 - 0.4 * k / rings), lobes,
                      2 * math.pi * k / rings, n) for k in range(rings)]


def spring(u):
    """0 -> 1 with one soft overshoot (a seesaw settling)."""
    if u <= 0:
        return 0.0
    if u >= 1:
        return 1.0
    return 1 - math.exp(-5 * u) * math.cos(7.5 * u)


# ------------------------------------------------------------------ the board
class MarbleBoard(Board):
    """The marble slab: make_board.py's 2048 px tile drawn at full size (4916 world px per tile), so the veins stay
    sharp. It fills res.imgs['marble.png'], which kit.CaptionBand then reuses."""

    def __init__(self):
        super().__init__("marble.png", tile=4916)

    def draw(self, c, res, t):
        if "marble.png" not in res.imgs:
            im = Image.open(res.prep / "marble.png").convert("RGBA")
            side = int(min(2048, max(512, 2048 * res.scale / 0.28)))
            if im.size[0] > side:
                im = im.resize((side, side), Image.LANCZOS)
            arr = np.ascontiguousarray(np.asarray(im))
            res.imgs["marble.png"] = skia.Image.fromarray(arr, colorType=skia.ColorType.kRGBA_8888_ColorType).withDefaultMipmaps()
        tile_image(c, res.imgs["marble.png"], res.view, self.tile, clip=False)


class MarbleVeil(Item):
    """An old cluster sinks back into the stone: the board drawn again over a world rectangle at `strength`, fading
    in over `dur` with feathered edges; t_out lifts it."""
    z = 90

    def __init__(self, film, x0, y0, x1, y1, t_in, t_out=None, strength=0.92, dur=0.5):
        super().__init__(t_in, t_out, None, False)
        self.board, self.strength, self.dur = film.board, strength, dur
        self.rect = skia.Rect.MakeLTRB(min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1))

    def bounds(self, res):
        return self.rect

    def draw(self, c, res, t):
        a = ease_in_out(ramp(t, self.t_in, self.dur)) * self.fade(t) * self.strength
        v = res.view
        r = skia.Rect.MakeLTRB(max(self.rect.left(), v.left()), max(self.rect.top(), v.top()),
                               min(self.rect.right(), v.right()), min(self.rect.bottom(), v.bottom()))
        if a <= 0 or r.width() <= 0 or r.height() <= 0:
            return
        c.saveLayerAlpha(r, int(255 * clamp(a)))
        c.clipRect(r)
        self.board.draw(c, res, t)
        fp = skia.Paint(AntiAlias=True, Color=skia.Color(255, 255, 255, 255))       # feathered edges: no seam
        fp.setBlendMode(skia.BlendMode.kDstIn)
        fp.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 200))
        c.drawRect(self.rect.makeInset(320, 320), fp)
        c.restore()


class Glow(Item):
    """A soft pool of lamp light (screen blend)."""
    z = -80

    def __init__(self, x, y, r, a=0.06, rgb=WARM, t_in=-5.0, t_out=None, z=None):
        super().__init__(t_in, t_out, z, False)
        self.x, self.y, self.r, self.a, self.rgb = x, y, r, a, rgb

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.r, self.y - self.r, self.x + self.r, self.y + self.r)

    def draw(self, c, res, t):
        k = (ramp(t, self.t_in, 0.5) if self.t_in > 0 else 1.0) * self.fade(t)
        if k <= 0:
            return
        A = self.a * k
        g = skia.GradientShader.MakeRadial(skia.Point(self.x, self.y), self.r,
                                           [skia.Color(*self.rgb, int(255 * A)), skia.Color(*self.rgb, int(255 * A * 0.35)),
                                            skia.Color(*self.rgb, 0)], [0.0, 0.45, 1.0])
        p = skia.Paint(AntiAlias=True); p.setShader(g); p.setBlendMode(skia.BlendMode.kScreen)
        c.drawCircle(self.x, self.y, self.r, p)


class Flash(Glow):
    """A glow that swells and fades once (a glint on a word)."""
    z = 75

    def __init__(self, x, y, r, t, a=0.3, rgb=GOLD, dur=0.7):
        super().__init__(x, y, r, a, rgb, t)
        self.dur = dur

    def visible(self, t):
        return self.t_in - 0.01 <= t <= self.t_in + self.dur + 0.05

    def draw(self, c, res, t):
        u = ramp(t, self.t_in, self.dur)
        if u <= 0 or u >= 1:
            return
        A = self.a * math.sin(math.pi * u) ** 1.5
        g = skia.GradientShader.MakeRadial(skia.Point(self.x, self.y), self.r,
                                           [skia.Color(*self.rgb, int(255 * A)), skia.Color(*self.rgb, 0)], [0.0, 1.0])
        p = skia.Paint(AntiAlias=True); p.setShader(g); p.setBlendMode(skia.BlendMode.kScreen)
        c.drawCircle(self.x, self.y, self.r, p)


# ------------------------------------------------------------------ lettering
class Letter(Item):
    """Lettering. gilt=True: gold leaf laid into the stone (a vertical gradient of `rgb`, a dark bed under it, a thin
    bright edge). gilt=False: flat colour (with a soft shadow on the stone, or none on paper: shadow=0). It is laid on
    left to right (wipe = seconds), rises in, or for FIGURES appears whole at t_in with a small pop (land=True: never
    a partial or passing number). q_from shows question marks for the digits until t_in. pulses=(t, ...) swell it
    briefly. rot / pivot turn it with the paper it sits on. y is the baseline."""
    z = 60

    def __init__(self, text, x, y, size, t_in=-5.0, rgb=CREAM, font="gilt", align="center", track=0.02, max_w=None,
                 wipe=0.0, land=False, hit=None, gilt=False, shadow=0.55, t_out=None, z=None, sound=None, rot=0.0,
                 pivot=None, pulses=(), alpha=1.0, q_from=None):
        super().__init__(t_in if q_from is None else q_from, t_out, z, sound is not None or bool(hit))
        self.q_from = q_from
        self.text, self.x, self.y, self.size, self.rgb, self.font, self.align = text, x, y, size, rgb, font, align
        self.track, self.max_w, self.wipe, self.land, self.hit, self.gilt = track, max_w, wipe, land, hit, gilt
        self.shadow, self.sound, self.rot, self.pivot, self.pulses, self.alpha = (shadow, sound, rot, pivot,
                                                                                   tuple(pulses), alpha)
        self.t_land = t_in

    def cues(self):
        out = []
        if self.hit and self.t_land > 0:
            out.append(("impact", self.t_land, self.hit, {}))
        if self.sound and self.t_land > 0:
            out.append((self.sound, self.t_land, 0.35, {"dur": self.wipe + 0.15} if self.sound == "pencil" else {}))
        return out

    def _size(self, res):
        return fit(res, self.text, self.max_w, self.font, self.track, cap=self.size) if self.max_w else self.size

    def width(self, res):
        return text_width(res, self.text, self._size(res), self.font, self.track)

    def left(self, res):
        w = self.width(res)
        return self.x - w / 2 if self.align == "center" else self.x - w if self.align == "right" else self.x

    def box(self, res):
        s = self._size(res)
        x0 = self.left(res)
        return x0, self.y - cap_h(res, self.font, s), x0 + self.width(res), self.y

    def bounds(self, res):
        x0, s = self.left(res), self._size(res)
        pad = 300 + abs(self.rot) * 60
        return skia.Rect.MakeLTRB(x0 - pad, self.y - s * 1.4 - pad, x0 + self.width(res) + pad, self.y + s * 0.5 + pad)

    def draw(self, c, res, t):
        a = self.alpha * self.fade(t)
        if a <= 0:
            return
        size = self._size(res)
        k, dy, clipw = 1.0, 0.0, None
        x0 = self.left(res)
        text, rgb = self.text, self.rgb
        w = text_width(res, text, size, self.font, self.track)
        if self.q_from is not None and t < self.t_land:
            text = "".join("?" if ch.isdigit() else ch for ch in self.text)
            b = 0.5 + 0.5 * math.sin(t * 5.0)
            rgb = lerp(shade(self.rgb, 0.55), self.rgb, 0.25 + 0.35 * b)
            a *= ramp(t, self.q_from, 0.25)
            w = text_width(res, text, size, self.font, self.track)
            x0 = self.x - w / 2 if self.align == "center" else self.x - w if self.align == "right" else self.x
        elif self.land and self.t_land > 0:
            if t < self.t_land:
                return
            a *= ramp(t, self.t_land, 0.05)
            k = 1 + 0.10 * (1 - ease_out_cubic(ramp(t, self.t_land, 0.3)))
        elif self.t_land > 0 and self.wipe > 0:
            u = ease_in_out(ramp(t, self.t_land, self.wipe))
            if u <= 0:
                return
            clipw = (w + size * 0.3) * u
        elif self.t_land > 0:
            u = ramp(t, self.t_land, 0.3)
            a *= u
            dy = (1 - ease_out_cubic(u)) * size * 0.12
        if a <= 0:
            return
        for tp in self.pulses:
            if tp <= t < tp + 0.8:
                k *= 1 + 0.08 * math.sin(math.pi * (t - tp) / 0.8)
        c.save()
        if self.rot:
            px, py = self.pivot or (self.x, self.y)
            c.rotate(self.rot, px, py)
        if k != 1.0:
            cx_, cy_ = x0 + w / 2, self.y - size * 0.36
            c.translate(cx_, cy_); c.scale(k, k); c.translate(-cx_, -cy_)
        if clipw is not None:
            c.clipRect(skia.Rect.MakeLTRB(x0 - size * 0.15, self.y - size * 1.5, x0 - size * 0.15 + clipw, self.y + size * 0.6))
        y = self.y + dy
        if self.shadow > 0:
            dtext(c, res, text, x0 + size * 0.015, y + size * 0.035, size, self.font,
                  paint((0, 0, 0), self.shadow * a, blur=size * 0.035), self.track, "left")
        if self.gilt:
            ch = cap_h(res, self.font, size)
            hi, lo = lighten(rgb, 0.42), shade(rgb, 0.62)
            g = skia.GradientShader.MakeLinear([skia.Point(0, y - ch * 1.05), skia.Point(0, y + size * 0.05)],
                                               [skia.Color(*hi), skia.Color(*rgb), skia.Color(*lo), skia.Color(*lighten(rgb, 0.12))],
                                               [0.0, 0.42, 0.82, 1.0])
            dtext(c, res, text, x0 - size * 0.006, y - size * 0.008, size, self.font,
                  paint(lighten(rgb, 0.6), 0.45 * a), self.track, "left")          # the bright upper edge of the leaf
            gp = skia.Paint(AntiAlias=True); gp.setShader(g); gp.setAlphaf(a)
            dtext(c, res, text, x0, y, size, self.font, gp, self.track, "left")
        else:
            dtext(c, res, text, x0, y, size, self.font, paint(rgb, a), self.track, "left")
        c.restore()


# ------------------------------------------------------------------ the engraved certificate
class Certificate(Item):
    """An engraved bond certificate (a drawing, labelled ILLUSTRATION): cream paper, a guilloche band inside a double
    rule, corner rosettes, a faint medallion behind the figures, rows of engraved type. rows = [(text, size, font,
    rgb or None for the ink, baseline as a fraction of the height)]. on(fx, fy) gives the world point at a fraction
    of the sheet (rotation included), for stamps, tags and letters placed on it."""
    z = 30

    def __init__(self, res, cx, cy, w, h, rows, t_in=-5.0, rot=0.0, ink=INK, t_out=None, sfx=True, lift_t=()):
        super().__init__(t_in, t_out, None, sfx)
        self.cx, self.cy, self.w, self.h, self.rot, self.ink, self.lift_t = cx, cy, w, h, rot, ink, tuple(lift_t)
        s = min(w, h)
        self.m0, self.bw = s * 0.045, s * 0.085
        m0, bw = self.m0, self.bw
        lam = bw * 1.7
        self.waves = []
        n_w = 9
        for k in range(n_w):
            ph = 2 * math.pi * k / n_w
            for yc in (-h / 2 + m0 + bw / 2, h / 2 - m0 - bw / 2):
                p = skia.Path()
                xs = np.arange(-w / 2, w / 2 + lam / 14, lam / 14)
                for i, x in enumerate(xs):
                    (p.moveTo if i == 0 else p.lineTo)(x, yc + bw * 0.46 * math.sin(2 * math.pi * x / lam + ph))
                self.waves.append(p)
            for xc in (-w / 2 + m0 + bw / 2, w / 2 - m0 - bw / 2):
                p = skia.Path()
                ys = np.arange(-h / 2, h / 2 + lam / 14, lam / 14)
                for i, y in enumerate(ys):
                    (p.moveTo if i == 0 else p.lineTo)(xc + bw * 0.46 * math.sin(2 * math.pi * y / lam + ph), y)
                self.waves.append(p)
        self.corner = rosette(bw * 1.15, rings=6, lobes=14, amp=0.14, n=320)
        self.medal = rosette(s * 0.34, rings=12, lobes=24, amp=0.10, n=720)
        inner_w = w - 2 * (m0 + bw) - s * 0.1
        self.rows = [(tx, min(sz, fit(res, tx, inner_w, fn, 0.05)), fn, rgb or ink, -h / 2 + h * yf)
                     for tx, sz, fn, rgb, yf in rows]

    def on(self, fx, fy):
        return rot_pt(self.cx, self.cy, self.cx + (fx - 0.5) * self.w, self.cy + (fy - 0.5) * self.h, self.rot)

    def bounds(self, res):
        r = max(self.w, self.h) * 0.75 + 300
        return skia.Rect.MakeLTRB(self.cx - r, self.cy - r, self.cx + r, self.cy + r)

    def cues(self):
        return [("pop", self.t_in, 0.4, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        s_, a, lift = drop(t, self.t_in)
        a *= self.fade(t)
        if a <= 0:
            return
        for tl in self.lift_t:
            if tl <= t < tl + 0.8:
                u = (t - tl) / 0.8
                lift = max(lift, 0.4 * math.sin(math.pi * u))
                s_ *= 1 + 0.025 * math.sin(math.pi * u)
        w, h, m0, bw, ink = self.w, self.h, self.m0, self.bw, self.ink
        c.save(); c.translate(self.cx, self.cy); c.rotate(self.rot); c.scale(s_, s_)
        if a < 0.999:
            c.saveLayerAlpha(skia.Rect.MakeLTRB(-w, -h, w, h), int(255 * a))
        rr = rrect(-w / 2, -h / 2, w / 2, h / 2, 10)
        shadow_rr(c, rr, 0.65, lift, dx=34, dy=56, blur=44)
        c.drawRRect(rr, paint(PAPER))
        c.save(); c.clipRRect(rr, skia.ClipOp.kIntersect, True)
        tile_image(c, res.image("paper.png", 1024), rr.rect(), 1100, mult(0.3))
        # a warm ageing towards the edges
        g = skia.GradientShader.MakeRadial(skia.Point(0, 0), max(w, h) * 0.62,
                                           [skia.Color(0, 0, 0, 0), skia.Color(120, 90, 40, 38)], [0.55, 1.0])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g)
        c.drawRect(rr.rect(), gp)
        c.restore()
        # the guilloche band
        outer = skia.Rect.MakeLTRB(-w / 2 + m0, -h / 2 + m0, w / 2 - m0, h / 2 - m0)
        inner = outer.makeInset(bw, bw)
        c.save()
        c.clipRect(outer, skia.ClipOp.kIntersect, True)
        c.clipRect(inner, skia.ClipOp.kDifference, True)
        c.drawRect(outer, paint(lerp(PAPER, ink, 0.06)))
        wp = paint(ink, 0.62, stroke=max(2.0, bw * 0.022))
        for p in self.waves:
            c.drawPath(p, wp)
        c.restore()
        c.drawRect(outer, paint(ink, 0.9, stroke=max(3.0, s_ * bw * 0.04)))
        c.drawRect(inner, paint(ink, 0.9, stroke=max(3.0, bw * 0.05)))
        c.drawRect(inner.makeInset(bw * 0.16, bw * 0.16), paint(ink, 0.7, stroke=max(2.0, bw * 0.02)))
        c.drawRect(outer.makeOutset(m0 * 0.45, m0 * 0.45), paint(ink, 0.5, stroke=max(2.0, bw * 0.018)))
        # the medallion behind the figures
        c.save(); c.translate(0, h * 0.04)
        mp = paint(ink, 0.11, stroke=max(2.0, bw * 0.02))
        for p in self.medal:
            c.drawPath(p, mp)
        c.restore()
        # corner rosettes
        for sx in (-1, 1):
            for sy in (-1, 1):
                c.save(); c.translate(sx * (w / 2 - m0 - bw / 2), sy * (h / 2 - m0 - bw / 2))
                c.drawCircle(0, 0, bw * 1.25, paint(lerp(PAPER, ink, 0.04)))
                cp = paint(ink, 0.75, stroke=max(2.0, bw * 0.022))
                for p in self.corner:
                    c.drawPath(p, cp)
                c.drawCircle(0, 0, bw * 1.3, paint(ink, 0.85, stroke=max(2.0, bw * 0.03)))
                c.restore()
        for tx, sz, fn, rgb, y in self.rows:
            dtext(c, res, tx, 0, y, sz, fn, paint(rgb), 0.05)
        if a < 0.999:
            c.restore()
        c.restore()


class CouponSheet(Item):
    """The sheet of coupons under a certificate: cols x rows perforated coupons, each with its amount and year.
    tears = {i: (t, (x, y) world centre to fly to, rot, scale)}: coupon i tears off along its perforation at t and
    flies there. lits = {i: t}: coupon i lights up in gold at t (counted, paid)."""
    z = 31

    def __init__(self, res, cx, top, w, cols, rows, ch, labels, t_in=-5.0, ink=INK, tears=None, lits=None):
        super().__init__(t_in, None, None, True)
        self.cx, self.top, self.w, self.cols, self.rows, self.ch, self.ink = cx, top, w, cols, rows, ch, ink
        self.cw = w / cols
        self.labels = labels
        self.tears = dict(tears or {})
        self.lits = dict(lits or {})
        self.vs = min(ch * 0.36, fit(res, labels[0][0], self.cw * 0.62, "gilt", 0.02))
        self.ys = min(ch * 0.15, fit(res, "YEAR 10", self.cw * 0.7, "engr", 0.08))

    def slot(self, i):
        r, k = divmod(i, self.cols)
        x0 = self.cx - self.w / 2 + k * self.cw
        y0 = self.top + r * self.ch
        return skia.Rect.MakeLTRB(x0, y0, x0 + self.cw, y0 + self.ch)

    def bounds(self, res):
        out = skia.Rect.MakeLTRB(self.cx - self.w / 2, self.top, self.cx + self.w / 2, self.top + self.rows * self.ch)
        for _, (tx, ty), _, sc in self.tears.values():
            out.join(skia.Rect.MakeLTRB(tx - self.cw * sc, ty - self.ch * sc, tx + self.cw * sc, ty + self.ch * sc))
        return out.makeOutset(300, 300)

    def cues(self):
        out = []
        for t, *_ in self.tears.values():
            out += [("snip", t, 0.6, {}), ("slide", t + 0.06, 0.3, {})]
        for t in self.lits.values():
            out.append(("tick", t, 0.22, {}))
        return out

    def _coupon(self, c, res, rect, i, a, lit):
        ink = self.ink
        c.drawRect(rect, paint(PAPER, a))
        c.save(); c.clipRect(rect); tile_image(c, res.image("paper.png", 1024), rect, 1100, mult(0.3 * a)); c.restore()
        m = self.ch * 0.06
        fr = rect.makeInset(m, m)
        c.drawRect(fr, paint(ink, 0.85 * a, stroke=max(2.0, self.ch * 0.012)))
        c.drawRect(fr.makeInset(m * 0.35, m * 0.35), paint(ink, 0.45 * a, stroke=max(2.0, self.ch * 0.006)))
        # a strip of engraving across the top of the coupon
        lam = self.ch * 0.16
        c.save(); c.clipRect(skia.Rect.MakeLTRB(fr.left(), fr.top(), fr.right(), fr.top() + self.ch * 0.13))
        for k in range(4):
            p = skia.Path()
            xs = np.arange(fr.left(), fr.right() + lam / 10, lam / 10)
            yc = fr.top() + self.ch * 0.065
            for j, x in enumerate(xs):
                (p.moveTo if j == 0 else p.lineTo)(x, yc + self.ch * 0.05 * math.sin(2 * math.pi * x / lam + k * 1.57))
            c.drawPath(p, paint(ink, 0.5 * a, stroke=max(2.0, self.ch * 0.006)))
        c.restore()
        val, yr = self.labels[i]
        cx = rect.centerX()
        if lit > 0:
            c.drawRect(fr, paint(GOLD, 0.30 * lit * a))
        dtext(c, res, val, cx, rect.top() + self.ch * 0.58, self.vs, "gilt", paint(lerp(ink, shade(GOLD, 0.62), lit), a), 0.02)
        dtext(c, res, yr, cx, rect.top() + self.ch * 0.83, self.ys, "engr", paint(lerp(INK_M, ink, 0.5), a), 0.08)
        if lit > 0:
            c.drawRect(fr, paint(GOLD, lit * a, stroke=self.ch * 0.035))

    def draw(self, c, res, t):
        s, a, lift = drop(t, self.t_in)
        if a <= 0:
            return
        sheet = skia.Rect.MakeLTRB(self.cx - self.w / 2, self.top, self.cx + self.w / 2, self.top + self.rows * self.ch)
        torn = {i for i, (tt, *_) in self.tears.items() if t >= tt}
        # the sheet's shadow (without the torn coupons)
        for i in range(self.cols * self.rows):
            if i not in torn:
                c.drawRect(self.slot(i).makeOffset(30, 50), paint((0, 0, 0), 0.55 * a, blur=40))
        for i in range(self.cols * self.rows):
            if i in torn:
                continue
            tl = self.lits.get(i)
            lit = ease_out_cubic(ramp(t, tl, 0.25)) if tl is not None else 0.0
            r = self.slot(i)
            if tl is not None and tl <= t < tl + 0.35:
                k = 1 + 0.06 * math.sin(math.pi * (t - tl) / 0.35)
                c.save(); c.translate(r.centerX(), r.centerY()); c.scale(k, k); c.translate(-r.centerX(), -r.centerY())
                self._coupon(c, res, r, i, a, lit)
                c.restore()
            else:
                self._coupon(c, res, r, i, a, lit)
        # perforations: rows of small holes along the joins
        hole = paint((40, 36, 32), 0.55 * a)
        step = self.ch * 0.07
        for k in range(1, self.cols):
            x = sheet.left() + k * self.cw
            y = sheet.top() + step / 2
            while y < sheet.bottom():
                c.drawCircle(x, y, self.ch * 0.011, hole); y += step
        for r_ in range(0, self.rows):
            y = sheet.top() + r_ * self.ch
            x = sheet.left() + step / 2
            while x < sheet.right():
                c.drawCircle(x, y, self.ch * 0.011, hole); x += step
        # torn coupons in flight (or landed)
        for i, (tt, (tx, ty), rot, sc) in self.tears.items():
            if t < tt:
                continue
            u = ease_in_out(ramp(t, tt, 0.65))
            r = self.slot(i)
            x = r.centerX() + (tx - r.centerX()) * u
            y = r.centerY() + (ty - r.centerY()) * u - math.sin(math.pi * u) * self.ch * 0.4
            k = 1 + (sc - 1) * u
            lf = math.sin(math.pi * u)
            c.save(); c.translate(x, y); c.rotate(rot * u); c.scale(k, k)
            rr_ = skia.Rect.MakeLTRB(-self.cw / 2, -self.ch / 2, self.cw / 2, self.ch / 2)
            c.drawRect(rr_.makeOffset(30 * (1 + 2 * lf), 50 * (1 + 2 * lf)), paint((0, 0, 0), 0.55 * a, blur=40 * (1 + lf)))
            tl = self.lits.get(i)
            lit = ease_out_cubic(ramp(t, tl, 0.25)) if tl is not None else 0.0
            self._coupon(c, res, rr_, i, a, lit)
            # the torn edge: a ragged line of half-holes along its top
            for xx in np.arange(-self.cw / 2 + step / 2, self.cw / 2, step):
                c.drawCircle(xx, -self.ch / 2, self.ch * 0.012, paint((30, 28, 26), 0.6 * a))
            c.restore()


# ------------------------------------------------------------------ the IOU card
class IndexCard(Item):
    """A ruled index card (white, blue rules, one red rule under the heading), laid on the counter at t_in."""
    z = 30

    def __init__(self, cx, cy, w, h, t_in, rot=0.0):
        super().__init__(t_in, None, None, True)
        self.cx, self.cy, self.w, self.h, self.rot = cx, cy, w, h, rot

    def bounds(self, res):
        r = max(self.w, self.h) * 0.75 + 300
        return skia.Rect.MakeLTRB(self.cx - r, self.cy - r, self.cx + r, self.cy + r)

    def cues(self):
        return [("pop", self.t_in, 0.4, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        s, a, lift = drop(t, self.t_in)
        if a <= 0:
            return
        w, h = self.w, self.h
        c.save(); c.translate(self.cx, self.cy); c.rotate(self.rot); c.scale(s, s)
        rr = rrect(-w / 2, -h / 2, w / 2, h / 2, 16)
        shadow_rr(c, rr, 0.6 * a, lift)
        c.drawRRect(rr, paint((250, 248, 241), a))
        c.save(); c.clipRRect(rr, skia.ClipOp.kIntersect, True)
        tile_image(c, res.image("paper.png", 1024), rr.rect(), 900, mult(0.22 * a))
        y = -h / 2 + h * 0.22
        c.drawLine(-w / 2, y, w / 2, y, paint((214, 92, 98), 0.8 * a, stroke=7))
        y += h * 0.105
        while y < h / 2 - h * 0.04:
            c.drawLine(-w / 2, y, w / 2, y, paint((120, 160, 214), 0.55 * a, stroke=5))
            y += h * 0.105
        c.restore()
        c.drawRRect(rr, paint(PAPER_EDGE, 0.8 * a, stroke=4))
        c.restore()


# ------------------------------------------------------------------ the price tag
class PriceTag(Item):
    """A manila shipping tag with a brass eyelet, tied with twine to `anchor` (a world point, e.g. a hole punched
    in the certificate's corner). (cx, top) is the top centre; it hangs turned by rot about its eyelet. pt(fx, fy)
    is the world point at a fraction of the tag; pivot is the eyelet (for Letters placed on it)."""
    z = 40

    def __init__(self, cx, top, w, h, t_in=-5.0, rot=0.0, anchor=None, card=MANILA, pulses=(), sfx=True):
        super().__init__(t_in, None, None, sfx)
        self.cx, self.top, self.w, self.h, self.rot, self.anchor, self.card = cx, top, w, h, rot, anchor, card
        self.pulses = tuple(pulses)
        self.ey = top + w * 0.17
        self.pivot = (cx, self.ey)

    def pt(self, fx, fy):
        return rot_pt(self.cx, self.ey, self.cx + (fx - 0.5) * self.w, self.top + fy * self.h, self.rot)

    def bounds(self, res):
        r = max(self.w, self.h) + 400
        out = skia.Rect.MakeLTRB(self.cx - r, self.top - 400, self.cx + r, self.top + r)
        if self.anchor:
            out.join(skia.Rect.MakeLTRB(self.anchor[0] - 200, self.anchor[1] - 200, self.anchor[0] + 200, self.anchor[1] + 200))
        return out

    def cues(self):
        return [("pop", self.t_in, 0.35, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        s, a, lift = drop(t, self.t_in)
        a *= self.fade(t)
        if a <= 0:
            return
        w, h = self.w, self.h
        k = s
        for tp in self.pulses:
            if tp <= t < tp + 0.7:
                k *= 1 + 0.04 * math.sin(math.pi * (t - tp) / 0.7)
        # the twine, from the eyelet to its anchor
        if self.anchor:
            ax, ay = self.anchor
            ex, ey = self.pivot
            p = skia.Path(); p.moveTo(ax, ay)
            p.quadTo((ax + ex) / 2 + 60, max(ay, ey) + 160, ex, ey)
            c.save(); c.translate(14, 26); c.drawPath(p, paint((0, 0, 0), 0.45 * a, stroke=16, blur=8)); c.restore()
            c.drawPath(p, paint((214, 198, 160), a, stroke=13))
            c.drawPath(p, paint((240, 228, 196), 0.5 * a, stroke=4))
            c.drawCircle(ax, ay, 26, paint((40, 34, 26), a))
        c.save()
        c.rotate(self.rot, *self.pivot)
        c.translate(self.cx, self.ey); c.scale(k, k); c.translate(-self.cx, -self.ey)
        cut = w * 0.2
        x0, x1, y0, y1 = self.cx - w / 2, self.cx + w / 2, self.top, self.top + h
        p = skia.Path()
        p.moveTo(x0 + cut, y0); p.lineTo(x1 - cut, y0); p.lineTo(x1, y0 + cut); p.lineTo(x1, y1 - 20)
        p.quadTo(x1, y1, x1 - 20, y1); p.lineTo(x0 + 20, y1); p.quadTo(x0, y1, x0, y1 - 20); p.lineTo(x0, y0 + cut); p.close()
        c.save(); c.translate(30 * (1 + 2 * lift), 50 * (1 + 2 * lift)); c.drawPath(p, paint((0, 0, 0), 0.55 * a, blur=36)); c.restore()
        c.drawPath(p, paint(self.card, a))
        c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True)
        tile_image(c, res.image("paper.png", 1024), skia.Rect.MakeLTRB(x0, y0, x1, y1), 900, mult(0.45 * a))
        c.restore()
        c.drawPath(p, paint(shade(self.card, 0.75), a, stroke=5))
        # the reinforcing patch and the brass eyelet
        ex, ey = self.cx, self.ey
        c.drawCircle(ex, ey, w * 0.11, paint(shade(self.card, 0.9), a))
        g = skia.GradientShader.MakeLinear([skia.Point(ex - w * 0.07, ey - w * 0.07), skia.Point(ex + w * 0.07, ey + w * 0.07)],
                                           [skia.Color(250, 222, 150), skia.Color(170, 120, 40), skia.Color(232, 196, 110)])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g); gp.setAlphaf(a)
        c.drawCircle(ex, ey, w * 0.068, gp)
        c.drawCircle(ex, ey, w * 0.036, paint((16, 14, 14), a))
        c.restore()


# ------------------------------------------------------------------ the rate board
class RateBoard(Item):
    """A brass-framed board of the kind a bank puts on its counter: a black enamel face, engraved head lines, and a
    split-flap figure that reads `old` and flips to `new` at t_flip (top flap falls, then the bottom one)."""
    z = 30

    def __init__(self, res, cx, top, w, h, heads, old, new, t_flip, t_in=-5.0, rot=0.0, new_rgb=GREEN):
        super().__init__(t_in, None, None, True)
        self.cx, self.top, self.w, self.h, self.rot = cx, top, w, h, rot
        self.old, self.new, self.t_flip, self.new_rgb = old, new, t_flip, new_rgb
        fw = w * 0.07
        inner_w = w - 2 * fw - w * 0.08
        self.heads = []
        y = top + fw + h * 0.06
        for tx, sz in heads:
            sz = min(sz, fit(res, tx, inner_w, "engr", 0.08))
            y += cap_h(res, "engr", sz)
            self.heads.append((tx, sz, y))
            y += sz * 0.45
        self.tw, self.th = w * 0.5, (top + h - fw - h * 0.07) - (y + h * 0.04)
        self.tile = skia.Rect.MakeXYWH(cx - self.tw / 2, y + h * 0.04, self.tw, self.th)
        self.ds = min(self.th * 0.78, fit(res, max(old, new, key=len), self.tw * 0.82, "gilt", 0.0))

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.cx - self.w, self.top - 300, self.cx + self.w, self.top + self.h + 400)

    def cues(self):
        return [("click", self.t_flip, 0.7, {}), ("click", self.t_flip + 0.17, 0.45, {})]

    def _face(self, c, res, text, rgb, half, a):
        """One half ('top' / 'bottom') of a flap showing `text`."""
        r = self.tile
        mid = r.centerY()
        hr = skia.Rect.MakeLTRB(r.left(), r.top(), r.right(), mid - 6) if half == "top" else \
            skia.Rect.MakeLTRB(r.left(), mid + 6, r.right(), r.bottom())
        c.save(); c.clipRect(hr, skia.ClipOp.kIntersect, True)
        g = skia.GradientShader.MakeLinear([skia.Point(0, r.top()), skia.Point(0, r.bottom())],
                                           [skia.Color(46, 46, 50), skia.Color(30, 30, 33), skia.Color(40, 40, 44)])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g); gp.setAlphaf(a)
        c.drawRRect(skia.RRect.MakeRectXY(r, 24, 24), gp)
        base = mid + cap_h(res, "gilt", self.ds) / 2
        dtext(c, res, text, r.centerX(), base, self.ds, "gilt", paint(rgb, a), 0.0)
        c.restore()

    def draw(self, c, res, t):
        s, a, lift = drop(t, self.t_in)
        if a <= 0:
            return
        x0, y0, w, h = self.cx - self.w / 2, self.top, self.w, self.h
        fw = w * 0.07
        c.save(); c.rotate(self.rot, self.cx, y0 + h / 2)
        frame = rrect(x0, y0, x0 + w, y0 + h, 40)
        shadow_rr(c, frame, 0.7 * a, lift, dx=40, dy=64, blur=50)
        g = skia.GradientShader.MakeLinear([skia.Point(x0, y0), skia.Point(x0 + w, y0 + h)],
                                           [skia.Color(250, 220, 140), skia.Color(176, 128, 50), skia.Color(236, 200, 120),
                                            skia.Color(150, 104, 36)], [0.0, 0.4, 0.7, 1.0])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g); gp.setAlphaf(a)
        c.drawRRect(frame, gp)
        face = rrect(x0 + fw, y0 + fw, x0 + w - fw, y0 + h - fw, 18)
        c.drawRRect(face.makeOutset(8, 8) if hasattr(face, "makeOutset") else face, paint((90, 64, 24), a, stroke=10))
        c.drawRRect(face, paint((14, 14, 16), a))
        for sx in (x0 + fw * 0.5, x0 + w - fw * 0.5):                       # screws
            for sy in (y0 + fw * 0.5, y0 + h - fw * 0.5):
                c.drawCircle(sx, sy, fw * 0.18, paint((120, 86, 30), a))
                c.drawLine(sx - fw * 0.12, sy, sx + fw * 0.12, sy, paint((70, 48, 16), a, stroke=6))
        for tx, sz, y in self.heads:
            dtext(c, res, tx, self.cx, y, sz, "engr", paint(CREAM, a), 0.08)
        # the split-flap figure
        u = ramp(t, self.t_flip, 0.34)
        old_rgb, new_rgb = CREAM, self.new_rgb
        r = self.tile
        mid = r.centerY()
        if u <= 0:
            self._face(c, res, self.old, old_rgb, "top", a); self._face(c, res, self.old, old_rgb, "bottom", a)
        elif u >= 1:
            self._face(c, res, self.new, new_rgb, "top", a); self._face(c, res, self.new, new_rgb, "bottom", a)
        else:
            self._face(c, res, self.new, new_rgb, "top", a)                   # behind: the new top
            self._face(c, res, self.old, old_rgb, "bottom", a)                # below: the old bottom, until covered
            if u < 0.5:                                                      # the old top flap falls to the hinge
                k = math.cos(math.pi * u)
                c.save(); c.translate(0, mid); c.scale(1, max(0.02, k)); c.translate(0, -mid)
                self._face(c, res, self.old, old_rgb, "top", a)
                c.restore()
                c.drawRect(skia.Rect.MakeLTRB(r.left(), mid - 6 - (mid - r.top()) * k, r.right(), mid - 6),
                           paint((0, 0, 0), 0.25 * (1 - k) * a))
            else:                                                            # the new bottom flap unfolds over it
                k = -math.cos(math.pi * u)
                c.save(); c.translate(0, mid); c.scale(1, max(0.02, k)); c.translate(0, -mid)
                self._face(c, res, self.new, new_rgb, "bottom", a)
                c.restore()
        c.drawLine(r.left(), mid, r.right(), mid, paint((0, 0, 0), 0.9 * a, stroke=12))
        for sx in (r.left() - 30, r.right() + 30):                            # the hinge pins
            c.drawCircle(sx, mid, 26, paint((170, 126, 52), a))
        c.restore()


# ------------------------------------------------------------------ the seesaw
class Seesaw(Item):
    """A brass seesaw on a marble pivot. The beam (length L, pivot at (cx, py)) carries two enamel blocks, `left` and
    `right` = (label, colour). keys = [(t, degrees)]: at each t it springs to that tilt (positive = clockwise: the
    left end up, the right end down), with one soft overshoot. Chevrons beside each block show which way it went."""
    z = 40

    def __init__(self, res, cx, py, L, keys, left=("RATES", GREEN), right=("PRICES", GOLD), bw=960, bh=440):
        super().__init__(-5.0, None, None, True)
        self.cx, self.py, self.L, self.keys, self.left, self.right, self.bw, self.bh = cx, py, L, list(keys), left, right, bw, bh
        self.ls = min(260, fit(res, max(left[0], right[0], key=len), bw * 0.78, "cond", 0.08))

    def angle(self, t):
        cur = self.keys[0][1]
        for (t0, a0), (t1, a1) in zip(self.keys, self.keys[1:]):
            if t < t1:
                break
            cur = a0 + (a1 - a0) * spring(ramp(t, t1, 0.9))
        return cur

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.cx - self.L, self.py - self.L * 0.5, self.cx + self.L, self.py + 1200)

    def cues(self):
        return [c for (t, _) in self.keys[1:] for c in (("slide", t, 0.55, {}), ("impact", t + 0.32, 0.22, {}))]

    def draw(self, c, res, t):
        cx, py, L = self.cx, self.py, self.L
        ang = self.angle(t)
        # the pivot: a marble wedge on a plinth, brass-edged
        base_y = py + 780
        wedge = skia.Path(); wedge.moveTo(cx, py - 20); wedge.lineTo(cx + 470, base_y); wedge.lineTo(cx - 470, base_y); wedge.close()
        c.save(); c.translate(40, 60); c.drawPath(wedge, paint((0, 0, 0), 0.6, blur=40)); c.restore()
        g = skia.GradientShader.MakeLinear([skia.Point(cx - 470, py), skia.Point(cx + 470, base_y)],
                                           [skia.Color(214, 210, 202), skia.Color(150, 146, 140), skia.Color(188, 184, 176)])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g)
        c.drawPath(wedge, gp)
        c.drawPath(wedge, paint((196, 154, 76), 0.9, stroke=14))
        plinth = rrect(cx - 720, base_y, cx + 720, base_y + 150, 20)
        shadow_rr(c, plinth, 0.6)
        g2 = skia.GradientShader.MakeLinear([skia.Point(0, base_y), skia.Point(0, base_y + 150)],
                                            [skia.Color(230, 192, 110), skia.Color(150, 104, 40)])
        gp2 = skia.Paint(AntiAlias=True); gp2.setShader(g2)
        c.drawRRect(plinth, gp2)
        # the beam and its blocks, turned
        c.save(); c.rotate(ang, cx, py)
        beam = rrect(cx - L / 2, py - 60, cx + L / 2, py + 60, 30)
        c.save(); c.translate(36, 70); c.drawRRect(beam, paint((0, 0, 0), 0.55, blur=30)); c.restore()
        g3 = skia.GradientShader.MakeLinear([skia.Point(0, py - 60), skia.Point(0, py + 60)],
                                            [skia.Color(252, 226, 150), skia.Color(206, 160, 70), skia.Color(140, 96, 34)])
        gp3 = skia.Paint(AntiAlias=True); gp3.setShader(g3)
        c.drawRRect(beam, gp3)
        c.drawLine(cx - L / 2 + 40, py - 34, cx + L / 2 - 40, py - 34, paint((255, 244, 210), 0.5, stroke=8))
        for side, (label, rgb) in ((-1, self.left), (1, self.right)):
            bx = cx + side * (L / 2 - self.bw / 2 - 30)
            blk = rrect(bx - self.bw / 2, py - 60 - self.bh, bx + self.bw / 2, py - 60, 36)
            c.save(); c.translate(30, 50); c.drawRRect(blk, paint((0, 0, 0), 0.5, blur=30)); c.restore()
            c.drawRRect(blk, paint(shade(rgb, 0.26)))
            c.drawRRect(blk, paint(rgb, 1.0, stroke=16))
            ch = cap_h(res, "cond", self.ls)
            dtext(c, res, label, bx, py - 60 - self.bh / 2 + ch / 2, self.ls, "cond", paint(rgb), 0.08)
        c.drawCircle(cx, py, 80, paint((120, 84, 30)))
        c.drawCircle(cx, py, 58, paint((236, 202, 120)))
        c.drawCircle(cx - 16, py - 16, 18, paint((255, 246, 220), 0.8))
        c.restore()
        # chevrons: which way each end went
        k = clamp(abs(ang) / 9.0)
        if k > 0.02:
            for side, (label, rgb) in ((-1, self.left), (1, self.right)):
                up = (ang > 0) == (side < 0)
                bx = cx + side * (L / 2 - self.bw / 2 - 30)
                ex, ey = rot_pt(cx, py, bx, py - 60 - self.bh / 2, ang)
                ax = ex + side * (self.bw / 2 + 170)
                s = 190
                tri = skia.Path()
                if up:
                    tri.moveTo(ax, ey - s * 0.75); tri.lineTo(ax + s * 0.7, ey + s * 0.45); tri.lineTo(ax - s * 0.7, ey + s * 0.45)
                else:
                    tri.moveTo(ax, ey + s * 0.75); tri.lineTo(ax + s * 0.7, ey - s * 0.45); tri.lineTo(ax - s * 0.7, ey - s * 0.45)
                tri.close()
                c.drawPath(tri, paint(rgb, k))


# ------------------------------------------------------------------ the price curve
class PriceCurve(Item):
    """Your bond's price against the rate new bonds pay, gilded on the stone: an axis with the rates 2%..7%, the curve
    (the true price() at every rate, drawn on at t_draw), a point and its price at each whole rate (facts.CURVE), and
    a gold bead that rides the curve: bead = [(t, rate)], easing from one rate to the next."""
    z = 36

    def __init__(self, res, x0, x1, y0, y1, t_draw, bead, lo=740.0, hi=1250.0, hot=(4, 5)):
        super().__init__(-5.0, None, None, True)
        self.x0, self.x1, self.y0, self.y1, self.t_draw, self.bead, self.lo, self.hi = x0, x1, y0, y1, t_draw, list(bead), lo, hi
        self.hot = hot
        self.path = skia.Path()
        rs = np.arange(2.0, 7.0001, 0.05)
        for i, r in enumerate(rs):
            (self.path.moveTo if i == 0 else self.path.lineTo)(self.xr(r), self.yp(F.price(r / 100)))

    def xr(self, r):
        return self.x0 + (r - 2) / 5 * (self.x1 - self.x0)

    def yp(self, p):
        return self.y1 - (p - self.lo) / (self.hi - self.lo) * (self.y1 - self.y0)

    def rate(self, t):
        cur = self.bead[0][1]
        for (t0, r0), (t1, r1) in zip(self.bead, self.bead[1:]):
            if t < t1:
                break
            cur = r0 + (r1 - r0) * ease_in_out(ramp(t, t1, 0.75))
        return cur

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 600, self.y0 - 600, self.x1 + 800, self.y1 + 700)

    def cues(self):
        return [("pencil", self.t_draw, 0.25, {"dur": 0.8})]

    def draw(self, c, res, t):
        ax_y = self.y1 + 120
        c.drawLine(self.x0 - 100, ax_y, self.x1 + 120, ax_y, paint(CREAM_M, 0.6, stroke=10))
        ts = 210
        for (rt, pt_), r in zip(F.CURVE_TXT, F.rates_axis):
            x = self.xr(r)
            c.drawLine(x, ax_y - 30, x, ax_y + 30, paint(CREAM_M, 0.7, stroke=8))
            col = GREEN if r == self.hot[1] else CREAM_M
            dtext(c, res, rt, x, ax_y + 60 + cap_h(res, "cond", ts), ts, "cond", paint(col, 0.95), 0.04)
        u = clamp(ramp(t, self.t_draw, 0.85))
        if u <= 0:
            return
        p = partial_path(self.path, ease_in_out(u))
        c.save(); c.translate(12, 22); c.drawPath(p, paint((0, 0, 0), 0.6, stroke=34, blur=10)); c.restore()
        c.drawPath(p, paint(shade(GOLD, 0.55), 1.0, stroke=34))
        c.drawPath(p, paint(GOLD, 1.0, stroke=22))
        c.drawPath(p, paint(lighten(GOLD, 0.5), 0.6, stroke=6))
        br = self.rate(t) if t >= self.bead[0][0] else None
        ls = 220
        for (rt, pt_), r in zip(F.CURVE_TXT, F.rates_axis):
            frac = (r - 2) / 5
            if ease_in_out(u) < frac - 0.001:
                continue
            x, y = self.xr(r), self.yp(F.CURVE[r])
            near = math.exp(-((br - r) / 0.45) ** 2) if br is not None else 0.0
            col = GOLD if r == self.hot[1] else CREAM
            c.drawCircle(x, y, 44 + 14 * near, paint(shade(col, 0.5)))
            c.drawCircle(x, y, 32 + 10 * near, paint(col))
            a = 0.72 + 0.28 * max(near, 1.0 if r in self.hot else 0.0)
            dtext(c, res, pt_, x + 70, y - 90, ls * (1 + 0.12 * near), "cond", paint((0, 0, 0), 0.6 * a, blur=6), 0.04, "left")
            dtext(c, res, pt_, x + 64, y - 96, ls * (1 + 0.12 * near), "cond", paint(col, a), 0.04, "left")
        if br is not None:
            x, y = self.xr(br), self.yp(F.price(br / 100))
            g = skia.GradientShader.MakeRadial(skia.Point(x, y), 260, [skia.Color(*GOLD, 120), skia.Color(*GOLD, 0)], [0.0, 1.0])
            gp = skia.Paint(AntiAlias=True); gp.setShader(g); gp.setBlendMode(skia.BlendMode.kScreen)
            c.drawCircle(x, y, 260, gp)
            c.drawCircle(x + 10, y + 18, 72, paint((0, 0, 0), 0.5, blur=10))
            c.drawCircle(x, y, 70, paint((255, 236, 170)))
            c.drawCircle(x, y, 70, paint(shade(GOLD, 0.6), 1.0, stroke=10))


class Rule(Item):
    """An engraved gilt line along pts (a polyline, or a smooth curve when curve=True) that draws on from t_in over
    dur, with an arrowhead at the end."""
    z = 35

    def __init__(self, pts, t_in, dur=0.5, rgb=GOLD, width=22, arrow=True, curve=False, t_out=None):
        super().__init__(t_in, t_out, None, True)
        self.pts, self.dur, self.rgb, self.width, self.arrow = pts, dur, rgb, width, arrow
        p = skia.Path(); p.moveTo(*pts[0])
        if curve and len(pts) == 3:
            p.quadTo(*pts[1], *pts[2])
        else:
            for q in pts[1:]:
                p.lineTo(*q)
        self.path = p

    def bounds(self, res):
        xs, ys = [q[0] for q in self.pts], [q[1] for q in self.pts]
        return skia.Rect.MakeLTRB(min(xs) - 300, min(ys) - 300, max(xs) + 300, max(ys) + 300)

    def cues(self):
        return [("slide", self.t_in, 0.3, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        u = ease_in_out(ramp(t, self.t_in, self.dur)) if self.t_in > 0 else 1.0
        a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        p = partial_path(self.path, u)
        c.save(); c.translate(10, 18); c.drawPath(p, paint((0, 0, 0), 0.55 * a, stroke=self.width + 8, blur=8)); c.restore()
        c.drawPath(p, paint(self.rgb, a, stroke=self.width))
        if self.arrow and u >= 0.98:
            (x1, y1), (x0, y0) = self.pts[-1], self.pts[-2]
            ang = math.atan2(y1 - y0, x1 - x0)
            s = self.width * 4.2
            tri = skia.Path()
            tri.moveTo(x1 + math.cos(ang) * s * 0.4, y1 + math.sin(ang) * s * 0.4)
            tri.lineTo(x1 + math.cos(ang + 2.5) * s, y1 + math.sin(ang + 2.5) * s)
            tri.lineTo(x1 + math.cos(ang - 2.5) * s, y1 + math.sin(ang - 2.5) * s)
            tri.close()
            c.drawPath(tri, paint(self.rgb, a))


# ------------------------------------------------------------------ the film
def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    BOARD.make()                                                   # assets/prep/marble.png (once)
    look = dict(LOOKS["charcoal"], board="marble.png", bg=BG, grade=(1.03, 1.0, 0.96), dim=DIM, glow=0.22, vignette=0.62,
                grain=0.022, curve=0.24)
    film = Film(dur, fps=30, look=look)
    mb = MarbleBoard()
    film.items[film.items.index(film.board)] = mb
    film.board = mb
    kit.use_look("charcoal")
    kit._cur.update(ink=CREAM, mute=CREAM_M, accent=GOLD, good=GREEN, bad=RED, on_accent=INK, dim=DIM)
    film.fade_in, film.fade_out = 0.0, 0.0                         # the last frame IS the first frame: no dip to black
    film.room_tone = [[0, dur]]
    add, cue = film.add, film.cue
    cam = Cam(film, "short")
    res = doc.res()
    SAFE_W, SAFE_H = cam.F["safe_w"], cam.F["safe_h"]
    veils = []

    def blk(t, x, y0, y1, k=1.0, rot=0.0, strength=0.32, light=None, w=CW + 400, zmax=0.95, radius=None, ax=None):
        """Frame the block y0..y1 (width w, centred on x) in the safe box (zoom capped at zmax, times k)."""
        z = min(zmax, cam.fit(w, y1 - y0, 0.95)) * k
        cy = (y0 + y1) / 2
        cam(t, x, cy, z, rot, radius=radius or 0.45 * FH / z, strength=strength, light=light or (x, cy),
            at=SAFE_H / 2, ax=SAFE_W / 2 if ax is None else ax)
        return z

    def lt(text, x, y, size, t=-5.0, rgb=CREAM, **k):
        return add(Letter(text, x, y, size, t, rgb=rgb, **k))

    def gilt(text, x, y, size, t=-5.0, rgb=GOLD, **k):
        return add(Letter(text, x, y, size, t, rgb=rgb, gilt=True, font=k.pop("font", "gilt"), **k))

    def small(text, x, y, t=-5.0, size=190, rgb=CREAM_M, **k):
        return add(Letter(text, x, y, size, t, rgb=rgb, font=k.pop("font", "cond"), track=k.pop("track", 0.06),
                          max_w=k.pop("max_w", CW), shadow=k.pop("shadow", 0.5), **k))

    def ink(text, x, y, size, t=-5.0, rgb=INK, font="gilt", **k):
        return add(Letter(text, x, y, size, t, rgb=rgb, font=font, shadow=0, track=k.pop("track", 0.02), **k))

    def veil(x, y0, y1, t_in):
        v = add(MarbleVeil(film, x - 2500, y0 - 500, x + 2500, y1 + 500, t_in))
        veils.append(v)
        return v

    # ============================================================ A  HOOK (frame 0): lines 1-2 (and the loop)
    A0 = -2700
    q1, q2, q3 = "WHY DID", "THIS BOND", "LOSE " + F.DROP_Q_TXT + "?"
    qs = min(700, *(fit(res, q, 3150, "gilt", 0.01) for q in (q1, q2, q3)))
    yq1 = A0 + cap_h(res, "gilt", qs)
    yq2 = yq1 + qs * 0.28 + cap_h(res, "gilt", qs)
    yq3 = yq2 + qs * 0.28 + cap_h(res, "gilt", qs)
    t_77, t_missed, t_why = W(1, "seventy") - 0.05, W(2, "missed") - 0.08, W(2, "Why") - 0.05
    lt(q1, XL, yq1, qs, -5.0, rgb=CREAM, track=0.01)
    lt(q2, XL, yq2, qs, -5.0, rgb=CREAM, track=0.01)
    qline = gilt(q3, XL, yq3, qs, -5.0, track=0.01, pulses=(t_77,))
    yq2 = yq3
    # your certificate and its price tag
    cw_, chh = 2050, 1400
    c_cx, c_cy = XL - 560, yq2 + 400 + chh / 2
    certA = add(Certificate(res, c_cx, c_cy, cw_, chh, [
        ("BOND", 330, "gilt", None, 0.30),
        (F.FACE_TXT, 440, "gilt", None, 0.56),
        ("ILLUSTRATION", 110, "engr", INK_R, 0.87)], rot=-2.5))
    hx, hy = certA.on(0.90, 0.13)
    tag_w, tag_h = 1300, 1980
    tagA = add(PriceTag(XL + 890, c_cy - chh / 2 + 110, tag_w, tag_h, rot=4.0, anchor=(hx, hy), pulses=(t_77,)))
    piv = tagA.pivot
    ty_ = tagA.top + tag_w * 0.17 + tag_w * 0.11 + 140
    ty_ += cap_h(res, "engr", 150)
    ink("PRICE TODAY", tagA.cx, ty_, 150, font="engr", rgb=INK_M, rot=4.0, pivot=piv, track=0.08)
    ty_ += 130 + cap_h(res, "gilt", 330)
    old_a = ink(F.FACE_TXT, tagA.cx, ty_, 330, rot=4.0, pivot=piv)
    ox0, oy0, ox1, oy1 = old_a.box(res)
    sx, sy = rot_pt(piv[0], piv[1], tagA.cx, (oy0 + oy1) / 2, 4.0)
    add(PenMark("strike", sx, sy, (ox1 - ox0) * 1.1, 60, t_in=-5.0, dur=0.25, width=30, rgb=STAMP_RED, rot=4.0, z=62, seed=3))
    ty_ += 150 + cap_h(res, "engr", 150)
    ink("ABOUT", tagA.cx, ty_, 150, font="engr", rgb=INK_M, rot=4.0, pivot=piv, track=0.08)
    ty_ += 110 + cap_h(res, "gilt", 600)
    p923 = ink(F.PRICE_TXT, tagA.cx, ty_, 600, rot=4.0, pivot=piv, max_w=tag_w * 0.8, pulses=(t_77,))
    tag_bot = tagA.top + tag_h
    # the loss, in red gilt on the stone under the certificate
    y_drop = max(c_cy + chh / 2 + 140, tag_bot - 380) + cap_h(res, "gilt", 700)
    y_drop = c_cy + chh / 2 + 200 + cap_h(res, "gilt", 700)
    lossA = gilt(F.DROP_TXT, c_cx - 150, y_drop, 700, -5.0, rgb=RED, pulses=(t_77,))
    A1 = max(y_drop, tag_bot) + 120
    y_note = A1 + 60 + cap_h(res, "cond", 170)
    small(F.NOTE_TXT, XL, y_note, -5.0, size=170, max_w=3150)
    A1 = y_note + 80
    stampA = add(Stamp("NO PAYMENT MISSED", *certA.on(0.43, 0.715), size=150, rot=-5.0, t_in=t_missed, rgb=STAMP_GREEN))
    stampA.t_out = L(7)                                            # gone (unseen) long before the loop comes back
    add(Flash(*certA.on(0.43, 0.715), 1200, t_missed, a=0.12, rgb=GREEN))
    add(Flash(c_cx, y_drop - 300, 1300, t_77, a=0.22, rgb=RED))
    add(Glow(XL, (A0 + A1) / 2, 4300, a=0.07))

    def a_key(t, k=1.0, rot=-0.3, strength=0.26):
        return blk(t, XL, A0 - 150, A1 + 80, k=k, rot=rot, zmax=0.95, strength=strength, light=(XL, (A0 + A1) / 2), w=3700)

    zA = a_key(0.0)
    a_key(t_77 + 0.2, k=1.01, rot=-0.2)
    a_key(t_missed + 0.15, k=1.02, rot=-0.1)
    qx0, qy0, qx1, qy1 = qline.box(res)
    zq = min(0.94, zA * 1.07)
    cam(t_why + 0.05, XL, (A0 + qy1) / 2 + 300, zq, 0.1, radius=2100, strength=0.4, light=(XL, (A0 + qy1) / 2), at=0.26, ax=0.44)
    cam(E(2) + 0.15, XL, (A0 + qy1) / 2 + 300, zq * 1.01, 0.2, radius=2100, strength=0.4, light=(XL, (A0 + qy1) / 2), at=0.26,
        ax=0.44)

    # ============================================================ B  A BOND = A LOAN: the IOU (line 3)
    B0 = A1 + 1200
    t3 = L(3)
    t_loan, t_lend, t_k, t_ten = W(3, "loan") - 0.1, W(3, "lend") - 0.08, W(3, "thousand") - 0.08, W(3, "ten") - 0.08
    yb = B0 + cap_h(res, "gilt", 520)
    gilt("A BOND = A LOAN", XL, yb, 520, t3 - 0.1, wipe=0.5, max_w=3300)
    card_w, card_h = 3000, 1900
    card_cy = yb + 330 + card_h / 2
    card = add(IndexCard(XL, card_cy, card_w, card_h, t3 + 0.15, rot=1.2))
    cpiv = (XL, card_cy)
    lx = XL - card_w / 2 + 260
    y_ = card_cy - card_h / 2 + card_h * 0.22 - 40
    add(Letter("I.O.U.", lx, y_, 380, t3 + 0.35, rgb=PEN, font="pen", align="left", shadow=0, wipe=0.4, rot=1.2, pivot=cpiv,
               sound="pencil"))
    y_ = card_cy - card_h / 2 + card_h * (0.22 + 0.105 * 3) - 30
    k1000 = add(Letter(F.FACE_TXT, lx + 40, y_, 640, t_k, rgb=PEN, font="pen", align="left", shadow=0, land=True, rot=1.2,
                       pivot=cpiv, hit=0.35))
    y_ = card_cy - card_h / 2 + card_h * (0.22 + 0.105 * 5) - 30
    bk = add(Letter("back in ", lx + 40, y_, 330, t_ten - 0.4, rgb=PEN, font="pen", align="left", shadow=0, wipe=0.35, rot=1.2,
                    pivot=cpiv, sound="pencil"))
    add(Letter(F.YEARS_TXT.lower(), lx + 40 + bk.width(res), y_, 330, t_ten, rgb=PEN, font="pen", align="left", shadow=0,
               land=True, rot=1.2, pivot=cpiv))
    y_ = card_cy - card_h / 2 + card_h * (0.22 + 0.105 * 7) - 30
    add(Letter("– your friend", XL + card_w / 2 - 260, y_, 280, t_ten + 0.35, rgb=PEN, font="pen", align="right", shadow=0,
               wipe=0.4, rot=1.2, pivot=cpiv))
    y_you = card_cy + card_h / 2 + 250 + cap_h(res, "cond", 250)
    you = small("YOU LEND", XL - 1650, y_you, t_lend, size=250, rgb=GOLD, align="left", track=0.06, max_w=None)
    fr_ = small("YOUR FRIEND BORROWS", XL + 1650, y_you, t_lend + 0.25, size=250, rgb=CREAM, align="right", track=0.06,
                max_w=None)
    ya = y_you - cap_h(res, "cond", 250) / 2
    add(Rule([(you.box(res)[2] + 90, ya), (fr_.box(res)[0] - 150, ya)], t_lend + 0.1, dur=0.3, rgb=GOLD, width=18))
    B1 = y_you + 100
    add(Glow(XL, (B0 + B1) / 2, 4200, a=0.06))
    blk(t3 + 0.3, XL, B0 - 200, B1 + 120, k=0.97, rot=0.3, light=(XL, card_cy), zmax=0.95)
    blk(t_k + 0.2, XL, B0 - 200, B1 + 120, k=0.99, rot=0.15, light=(XL, card_cy - 200), zmax=0.95, strength=0.36)
    blk(E(3) + 0.05, XL, B0 - 200, B1 + 120, k=1.0, rot=0.0, light=(XL, card_cy), zmax=0.95, strength=0.36)
    veil(XL, A0, A1, t3 + 0.05)

    # ============================================================ C  THE COUPON (line 4) and MATURITY (line 5)
    C0 = B1 + 1550
    t4, t5 = L(4), L(5)
    t_40, t_coupon, t_4pc = W(4, "forty") - 0.08, W(4, "coupon") - 0.1, W(4, "four") - 0.06
    cert_w, cert_h = 3300, 1900
    cert_cy = C0 + cert_h / 2
    certC = add(Certificate(res, XL, cert_cy, cert_w, cert_h, [
        ("BOND", 380, "gilt", None, 0.27),
        (F.FACE_TXT, 560, "gilt", None, 0.54),
        (F.RATE_TXT + " A YEAR  ·  " + F.YEARS_TXT, 190, "engr", None, 0.70),
        ("BORROWER: YOUR FRIEND  ·  LENDER: YOU", 130, "engr", None, 0.80),
        ("ILLUSTRATION  ·  NOT A REAL BOND", 105, "engr", INK_R, 0.885)], rot=0.0, lift_t=(t4 + 0.05,)))
    ch_ = 600
    sheet_top = C0 + cert_h + 6
    t_y10 = W(5, "ten") - 0.05
    lits = {i: t5 + 0.05 + (t_y10 - t5 - 0.05) * (i - 1) / 8 for i in range(1, 10)}
    lits[0] = t_40 + 0.1
    # the torn coupon lands below the sheet, left; the coupon maths sits to its right
    row_top = sheet_top + 2 * ch_ + 330
    big = 1.55
    cx_big = XL - 1700 + (cert_w / 5) * big / 2 + 40
    cy_big = row_top + ch_ * big / 2
    sheet = add(CouponSheet(res, XL, sheet_top, cert_w, 5, 2, ch_,
                            [(F.COUPON_TXT, f"YEAR {k + 1}") for k in range(10)],
                            tears={0: (t_40 - 0.1, (cx_big, cy_big), -4.0, big)}, lits=lits))
    add(Flash(cx_big, cy_big, 1100, t_40 + 0.45, a=0.2))
    xr_ = cx_big + (cert_w / 5) * big / 2 + 230
    yrow = row_top + 40 + cap_h(res, "gilt", 470)
    gilt("THE COUPON", xr_, yrow, 470, t_coupon, align="left", land=True, max_w=XL + 1700 - xr_, hit=0.25)
    yrow2 = yrow + 170 + cap_h(res, "cond", 270)
    lt(F.FACE_TXT + " × " + F.RATE_TXT, xr_, yrow2, 270, t_4pc, rgb=CREAM, font="cond", align="left", land=True, track=0.04,
       max_w=XL + 1700 - xr_)
    yrow3 = yrow2 + 120 + cap_h(res, "cond", 300)
    lt("= " + F.COUPON_TXT + " A YEAR", xr_, yrow3, 300, t_4pc + 0.25, rgb=GOLD, font="cond", align="left", land=True,
       track=0.04, max_w=XL + 1700 - xr_)
    row_bot = max(cy_big + ch_ * big / 2, yrow3) + 80
    # maturity
    t_k5, t_mat = W(5, "thousand") - 0.08, W(5, "maturity") - 0.08
    D0 = row_bot + 380
    yd = D0 + cap_h(res, "cond", 300)
    lt(F.YEAR_END_TXT + ":", XL, yd, 300, t_y10, rgb=CREAM, font="cond", land=True, track=0.06)
    yd += 150 + cap_h(res, "gilt", 600)
    gilt(F.FACE_TXT + " BACK", XL, yd, 600, t_k5, land=True, hit=0.35, max_w=3300)
    yd += 200 + cap_h(res, "gilt", 700)
    gilt("MATURITY", XL, yd, 700, t_mat, rgb=GOLD, land=True, hit=0.3, track=0.04, max_w=3300)
    add(Flash(XL, yd - 300, 1500, t_mat, a=0.2))
    yd += 150 + cap_h(res, "cond", 200)
    small(f"10 × {F.COUPON_TXT} = {F.TOTAL_COUPONS_TXT} OF COUPONS, PLUS YOUR {F.FACE_TXT} BACK", XL, yd, E(5) - 0.4,
          size=200, max_w=3300)
    D1 = yd + 100
    add(Glow(XL, (C0 + row_bot) / 2, 4300, a=0.06))
    add(Glow(XL, (D0 + D1) / 2, 3800, a=0.06))
    blk(t4 + 0.3, XL, C0 - 200, row_bot + 100, k=0.97, rot=-0.3, light=(XL, sheet_top), zmax=0.95)
    blk(t_40 + 0.55, XL, sheet_top - 100, row_bot + 150, k=0.97, rot=-0.1, light=(XL, cy_big - 300), zmax=1.0, strength=0.38)
    blk(E(4) + 0.05, XL, sheet_top - 100, row_bot + 150, k=0.99, rot=0.0, light=(XL, cy_big - 200), zmax=1.0, strength=0.38)
    blk(t5 + 0.25, XL, sheet_top - 150, D1 + 100, k=0.97, rot=0.2, light=(XL, sheet_top + ch_), zmax=0.95)
    blk(t_k5 + 0.15, XL, sheet_top - 150, D1 + 100, k=0.985, rot=0.3, light=(XL, D0 + 600), zmax=0.95, strength=0.36)
    blk(E(5) + 0.1, XL, sheet_top - 150, D1 + 100, k=1.0, rot=0.35, light=(XL, D0 + 900), zmax=0.95, strength=0.36)
    veil(XL, B0, B1, t4 + 0.05)

    # ============================================================ E  THE TWIST (line 6)
    E0 = D1 + 1200
    t6 = L(6)
    t_twist, t_rise, t_five = W(6, "twist") - 0.1, W(6, "rise") - 0.08, W(6, "five") - 0.06
    ye = E0 + cap_h(res, "gilt", 560)
    gilt("THE TWIST", XL, ye, 560, t_twist, rgb=RED, land=True, track=0.04)
    ye += 190 + cap_h(res, "cond", 400)
    rr_ = lt("RATES RISE", XL - 260, ye, 400, t_rise, rgb=CREAM, font="cond", land=True, track=0.06)
    rx0, ry0, rx1, ry1 = rr_.box(res)
    add(Rule([(rx1 + 220, ry1 + 40), (rx1 + 220, ry0 - 120)], t_rise + 0.05, dur=0.3, rgb=GREEN, width=34))
    board_top = ye + 300
    rb_w, rb_h = 3200, 2200
    add(RateBoard(res, XL, board_top, rb_w, rb_h, [("NEW 10-YEAR BONDS", 230), ("PAY", 230)], F.RATE_TXT, F.NEW_RATE_TXT,
                  t_five, rot=0.8))
    add(Flash(XL, board_top + rb_h * 0.62, 1500, t_five + 0.2, a=0.22, rgb=GREEN))
    E1 = board_top + rb_h + 120
    add(Glow(XL, (E0 + E1) / 2, 4200, a=0.07))
    blk(t6 + 0.3, XL, E0 - 200, E1 + 100, k=0.96, rot=-0.4, light=(XL, E0 + 800), zmax=0.95)
    blk(t_rise + 0.1, XL, E0 - 200, E1 + 100, k=0.975, rot=-0.3, light=(XL, board_top), zmax=0.95, strength=0.36)
    blk(t_five + 0.2, XL, E0 - 200, E1 + 100, k=0.995, rot=-0.2, light=(XL, board_top + rb_h * 0.6), zmax=0.95, strength=0.36)
    blk(E(6) + 0.05, XL, E0 - 200, E1 + 100, k=1.005, rot=-0.1, light=(XL, board_top + rb_h * 0.6), zmax=0.95, strength=0.36)
    veil(XL, C0, D1, t6 + 0.05)

    # ============================================================ right column, laid out bottom-up from E's foot
    # F  YOUR BOND vs A NEW BOND (lines 7-8)
    t7, t8 = L(7), L(8)
    t_who, t_your40, t_fifty = W(7, "Who") - 0.05, W(7, "forty") - 0.08, W(7, "fifty") - 0.06
    t_nobody, t_drops, t_923 = W(8, "Nobody") - 0.05, W(8, "drops") - 0.08, W(8, "nine") - 0.06
    F1 = E1
    x_y, x_n = XR - 860, XR + 860                                  # your bond (left), a new bond (right)
    sc_w, sc_h = 1600, 1050
    # bottom up: -$77 under your tag; the two tags; the two certificates; the two headings
    y_loss = F1 - 120
    lossF = gilt(F.DROP_TXT, x_y, y_loss, 560, t_923 + 0.45, rgb=RED, land=True, hit=0.3)
    ftag_w, ftag_h = 1300, 1980
    ftag_top = y_loss - cap_h(res, "gilt", 560) - 200 - ftag_h
    cert_y_cy = ftag_top - 160 - sc_h / 2
    cy_ = add(Certificate(res, x_y, cert_y_cy, sc_w, sc_h, [
        ("BOND", 230, "gilt", None, 0.36),
        (F.RATE_TXT + " A YEAR", 300, "gilt", None, 0.66),
        ("ILLUSTRATION", 80, "engr", INK_R, 0.84)], rot=-1.5, lift_t=(t_your40,)))
    cn_ = add(Certificate(res, x_n, cert_y_cy, sc_w, sc_h, [
        ("BOND", 230, "gilt", None, 0.36),
        (F.NEW_RATE_TXT + " A YEAR", 300, "gilt", None, 0.66),
        ("ILLUSTRATION", 80, "engr", INK_R, 0.84)], rot=1.5, ink=INK_G, lift_t=(t_fifty,)))
    tags = []
    for (xx, rot_, crt) in ((x_y, 3.0, cy_), (x_n, -3.0, cn_)):
        tg = add(PriceTag(xx, ftag_top, ftag_w, ftag_h, rot=rot_, anchor=crt.on(0.5, 0.97),
                          pulses=(W(7, "thousand") - 0.05,)))
        tags.append(tg)
    # tag rows: the coupon a year, then the price
    gone = [cn_, tags[1]]                                         # the new bond: it leaves the counter on "Nobody"
    for tg, cpn, col, t_c in ((tags[0], F.COUPON_TXT, INK, t_your40), (tags[1], F.NEW_COUPON_TXT, INK_G, t_fifty)):
        pv = tg.pivot
        n0 = len(film.items)
        yy = tg.top + ftag_w * 0.17 + ftag_w * 0.11 + 110 + cap_h(res, "engr", 125)
        ink("PAYS A YEAR", tg.cx, yy, 125, font="engr", rgb=INK_M, rot=tg.rot, pivot=pv, track=0.08)
        yy += 90 + cap_h(res, "gilt", 380)
        ink(cpn, tg.cx, yy, 380, t_c, rgb=col, rot=tg.rot, pivot=pv, land=True, hit=0.25)
        yy += 140 + cap_h(res, "engr", 125)
        ink("PRICE", tg.cx, yy, 125, font="engr", rgb=INK_M, rot=tg.rot, pivot=pv, track=0.08)
        yy += 90 + cap_h(res, "gilt", 380)
        pr = ink(F.FACE_TXT, tg.cx, yy, 380, rot=tg.rot, pivot=pv)
        tg._price_y, tg._price = yy, pr
        if tg is tags[1]:
            gone += film.items[n0:]
    # your tag: $1,000 struck on "drops", ABOUT $923 lands on "nine"
    tg = tags[0]
    px0, py0, px1, py1 = tg._price.box(res)
    sx, sy = rot_pt(tg.pivot[0], tg.pivot[1], tg.cx, (py0 + py1) / 2, tg.rot)
    add(PenMark("strike", sx, sy, (px1 - px0) * 1.12, 60, t_in=t_drops, dur=0.25, width=30, rgb=STAMP_RED, rot=tg.rot, z=62,
                seed=7))
    yy = tg._price_y + 120 + cap_h(res, "gilt", 400)
    ink("≈ " + F.PRICE_TXT, tg.cx, yy, 400, t_923, rgb=INK, rot=tg.rot, pivot=tg.pivot, land=True, hit=0.45,
        max_w=ftag_w * 0.82)
    assert yy < ftag_top + ftag_h - 80, (yy, ftag_top + ftag_h)
    # the headings and the question
    y_head = cert_y_cy - sc_h / 2 - 170
    small("YOUR BOND", x_y, y_head, t7 + 0.05, size=290, rgb=GOLD, max_w=1500)
    gone.append(small("A NEW BOND", x_n, y_head, t7 + 0.2, size=290, rgb=GREEN, max_w=1500))
    for it in gone:
        it.t_out = t_nobody + 0.1
    F0 = y_head - cap_h(res, "cond", 290) - 120
    add(Flash(*tags[1].pt(0.5, 0.5), 1100, t_fifty + 0.05, a=0.2, rgb=GREEN))
    add(Flash(x_y, tg._price_y + 300, 1100, t_923, a=0.24))
    add(Glow(XR, (F0 + F1) / 2, 4300, a=0.07))
    blk(t7 + 0.3, XR, F0 - 150, F1 + 100, k=0.97, rot=0.3, light=(XR, (F0 + F1) / 2 - 300), zmax=0.95)
    blk(t_fifty + 0.1, XR, F0 - 150, F1 + 100, k=0.985, rot=0.2, light=(XR, ftag_top + 600), zmax=0.95, strength=0.34)
    # "Nobody": the new bond sinks back into the stone; the camera leans onto your tag
    cam(t_drops + 0.1, x_y + 420, tg._price_y - 250, 1.08, -0.2, radius=2000, strength=0.42, light=(x_y, tg._price_y + 150))
    cam(t_923 + 0.35, x_y + 430, tg._price_y - 180, 1.1, -0.1, radius=2000, strength=0.42, light=(x_y, tg._price_y + 300))
    cam(E(8) + 0.05, x_y + 440, tg._price_y - 150, 1.11, 0.0, radius=2000, strength=0.42, light=(x_y, tg._price_y + 350))
    veil(XL, E0, E1, t7 + 0.05)

    # H  WHAT A BUYER EARNS (line 9)
    t9 = L(9)
    t_5a, t_newb = W(9, "five") - 0.06, W(9, "new") - 0.06
    H1 = F0 - 1150
    # bottom up: the new bond's line, the equals sign, your bond's line, the heading
    y_nb = H1 - 60
    gilt(F.NEW_RATE_TXT + " A YEAR", XR, y_nb, 600, t_newb, rgb=GREEN, land=True, hit=0.3, max_w=3300)
    y_ns = y_nb - cap_h(res, "gilt", 600) - 150
    small(f"{F.NEW_COUPON_TXT} A YEAR + {F.FACE_TXT} IN {F.YEAR_END_TXT}", XR, y_ns, t_newb - 0.1, size=200, max_w=3300)
    y_nl = y_ns - cap_h(res, "cond", 200) - 120
    lt("A NEW BOND AT " + F.FACE_TXT, XR, y_nl, 300, t_newb - 0.2, rgb=GREEN, font="cond", track=0.06, land=True, max_w=3300)
    y_eq = y_nl - cap_h(res, "cond", 300) - 230
    lt("THE SAME AS", XR, y_eq, 260, t_newb - 0.25, rgb=CREAM_M, font="cond", track=0.12, land=True)
    add(Rule([(XR - 1500, y_eq - 95), (XR - 520, y_eq - 95)], t_newb - 0.2, dur=0.3, rgb=CREAM_M, width=8, arrow=False))
    add(Rule([(XR + 520, y_eq - 95), (XR + 1500, y_eq - 95)], t_newb - 0.2, dur=0.3, rgb=CREAM_M, width=8, arrow=False))
    y_yb = y_eq - cap_h(res, "cond", 260) - 260
    g5 = gilt(F.NEW_RATE_TXT + " A YEAR", XR, y_yb, 600, t_5a, rgb=GOLD, land=True, hit=0.4, max_w=3300)
    y_ys = y_yb - cap_h(res, "gilt", 600) - 150
    small(f"{F.COUPON_TXT} A YEAR + {F.FACE_TXT} IN {F.YEAR_END_TXT} (A {F.DROP_Q_TXT} GAIN)", XR, y_ys, t9 + 0.45, size=200,
          max_w=3300)
    y_yl = y_ys - cap_h(res, "cond", 200) - 120
    lt("YOUR BOND AT ABOUT " + F.PRICE_TXT, XR, y_yl, 300, t9 + 0.15, rgb=GOLD, font="cond", track=0.06, max_w=3300)
    y_hh = y_yl - cap_h(res, "cond", 300) - 260
    gilt("WHAT A BUYER EARNS", XR, y_hh, 480, t9 - 0.1, rgb=CREAM, wipe=0.45, max_w=3300)
    H0 = y_hh - cap_h(res, "gilt", 480) - 100
    add(Flash(XR, y_yb - 220, 1300, t_5a, a=0.22))
    add(Glow(XR, (H0 + H1) / 2, 4200, a=0.07))
    blk(t9 + 0.3, XR, H0 - 150, H1 + 120, k=0.97, rot=-0.3, light=(XR, y_yl), zmax=0.95)
    blk(t_5a + 0.15, XR, H0 - 150, H1 + 120, k=0.985, rot=-0.2, light=(XR, y_yb - 200), zmax=0.95, strength=0.34)
    blk(E(9) - 0.05, XR, H0 - 150, H1 + 120, k=1.0, rot=-0.1, light=(XR, y_eq), zmax=0.95, strength=0.34)
    veil(XR, F0, F1, t9 + 0.05)

    # I  THE SEESAW and THE CURVE (lines 10-11)
    t10, t11 = L(10), L(11)
    t_up, t_down = W(10, "up") - 0.12, W(11, "down") - 0.12
    I1 = H0 - 1150
    # bottom up: the curve (axis labels at the bottom), its title, the seesaw
    cv_y1 = I1 - 420                                               # the curve's lowest price sits here
    cv_y0 = cv_y1 - 1900
    curve = add(PriceCurve(res, XR - 1450, XR + 1100, cv_y0, cv_y1, t10 - 0.6,
                           [(t10 - 0.6, 4.0), (t_up, 7.0), (t_down, 2.0)]))
    y_ct = cv_y0 - 330
    small("YOUR 4% BOND'S PRICE, BY THE RATE NEW BONDS PAY", XR, y_ct, t10 - 0.6, size=210, rgb=GOLD, max_w=3300)
    py_ = y_ct - cap_h(res, "cond", 210) - 380 - 780 - 150          # the pivot: its plinth sits above the title
    see = add(Seesaw(res, XR, py_, 2980, [(0.0, 0.0), (t_up, 9.0), (t_down, -9.0)], bw=950, bh=460))
    I0 = py_ - 60 - 440 - 420
    add(Glow(XR, (I0 + I1) / 2, 4400, a=0.07))
    cue("riser", t10 - 0.9, 0.22, dur=0.8)
    blk(t10 + 0.05, XR, I0 - 150, I1 + 80, k=0.97, rot=0.3, light=(XR, (I0 + I1) / 2), zmax=0.95, strength=0.3)
    blk(t_up + 0.4, XR, I0 - 150, I1 + 80, k=0.98, rot=0.5, light=(XR, (I0 + I1) / 2 + 300), zmax=0.95, strength=0.3)
    blk(t_down + 0.4, XR, I0 - 150, I1 + 80, k=0.99, rot=-0.4, light=(XR, (I0 + I1) / 2), zmax=0.95, strength=0.3)
    blk(E(11) + 0.1, XR, I0 - 150, I1 + 80, k=1.0, rot=-0.3, light=(XR, (I0 + I1) / 2), zmax=0.95, strength=0.3)
    veil(XR, H0, H1, t10 + 0.05)

    # J  YOUR CHOICE (lines 12-14)
    t12, t13, t14 = L(12), L(13), L(14)
    t_hold, t_k12 = W(12, "Hold") - 0.08, W(12, "thousand") - 0.08
    t_4j, t_sell, t_real = W(13, "four") - 0.06, W(14, "Sell") - 0.08, W(14, "real") - 0.08
    J1 = I0 - 1150
    xh, xs_ = XR - 880, XR + 880                                   # HOLD (left), SELL NOW (right)
    colw = 1600
    # bottom up in each column
    yj = J1 - 80
    small("NEW BONDS: " + F.NEW_RATE_TXT, xh, yj, t_4j + 0.3, size=200, rgb=GREEN, max_w=colw)
    yj4 = yj - cap_h(res, "cond", 200) - 140
    g4 = gilt(F.RATE_TXT + " A YEAR", xh, yj4, 520, t_4j, rgb=GOLD, land=True, hit=0.3, max_w=colw, font="cond", track=0.04)
    yj_s = yj4 - cap_h(res, "cond", 520) - 110
    lt("STILL JUST", xh, yj_s, 250, t_4j - 0.15, rgb=CREAM, font="cond", track=0.06, land=True)
    yj_r = yj_s - cap_h(res, "cond", 250) - 260
    small("IF REPAID", xh, yj_r, t_k12 + 0.2, size=210, rgb=CREAM_M, max_w=colw)
    yj_k = yj_r - cap_h(res, "cond", 210) - 130
    gilt(F.FACE_TXT + " BACK", xh, yj_k, 420, t_k12, land=True, hit=0.3, max_w=colw, font="cond", track=0.04)
    yj_y = yj_k - cap_h(res, "cond", 420) - 120
    lt(F.YEAR_END_TXT + ":", xh, yj_y, 250, t_k12 - 0.25, rgb=CREAM, font="cond", track=0.06, land=True)
    # SELL NOW column: a manila tag with the price, -$77 and the REAL stamp
    stag_w, stag_h = 1350, 2150
    stag_top = yj_y - cap_h(res, "cond", 250) + 40
    stag = add(PriceTag(xs_, stag_top, stag_w, stag_h, t_in=t_sell + 0.1, rot=-3.0, anchor=None))
    yy = stag.top + stag_w * 0.17 + stag_w * 0.11 + 130 + cap_h(res, "engr", 150)
    ink("SOLD FOR ABOUT", stag.cx, yy, 150, t_sell + 0.1, font="engr", rgb=INK_M, rot=-3.0, pivot=stag.pivot, track=0.08,
        max_w=stag_w * 0.8)
    yy += 120 + cap_h(res, "gilt", 460)
    ink(F.PRICE_TXT, stag.cx, yy, 460, t_sell + 0.1, rot=-3.0, pivot=stag.pivot, land=True)
    yy += 170 + cap_h(res, "gilt", 400)
    ink(F.DROP_TXT, stag.cx, yy, 400, t_sell + 0.35, rgb=INK_R, rot=-3.0, pivot=stag.pivot, land=True, hit=0.25)
    add(Stamp("REAL", *stag.pt(0.5, 0.895), size=270, rot=-10.0, t_in=t_real, rgb=STAMP_RED))
    # the headings: HOLD / SELL NOW, the two engraved paths from your bond
    y_hd = stag_top - 250
    gilt("HOLD", xh, y_hd, 460, t_hold, rgb=GOLD, land=True, hit=0.25, font="cond", track=0.05)
    gilt("SELL NOW", xs_, y_hd, 460, t_sell, rgb=RED, land=True, hit=0.25, max_w=colw, font="cond", track=0.05)
    y_path = y_hd - cap_h(res, "cond", 460) - 140
    jc_w, jc_h = 2000, 1150
    jc_cy = y_path - 420 - jc_h / 2
    add(Rule([(XR - 200, y_path - 420), (xh, y_path)], t_hold - 0.05, dur=0.35, rgb=GOLD, width=22))
    add(Rule([(XR + 200, y_path - 420), (xs_, y_path)], t_sell - 0.05, dur=0.35, rgb=RED, width=22))
    certJ = add(Certificate(res, XR, jc_cy, jc_w, jc_h, [
        ("YOUR BOND", 230, "gilt", None, 0.36),
        (F.FACE_TXT + "  ·  " + F.RATE_TXT + "  ·  " + F.YEARS_TXT, 170, "engr", None, 0.62),
        ("ILLUSTRATION", 85, "engr", INK_R, 0.82)], rot=0.5))
    y_jh = jc_cy - jc_h / 2 - 220
    gilt("YOUR CHOICE", XR, y_jh, 520, t12 - 0.1, rgb=CREAM, wipe=0.45, max_w=3300)
    J0 = y_jh - cap_h(res, "gilt", 520) - 100
    add(Flash(xh, yj4 - 250, 1100, t_4j, a=0.2))
    add(Glow(XR, (J0 + J1) / 2, 4400, a=0.07))
    blk(t12 + 0.3, XR, J0 - 150, J1 + 100, k=0.97, rot=0.3, light=(xh + 300, y_hd), zmax=0.95)
    blk(t_k12 + 0.15, XR, J0 - 150, J1 + 100, k=0.985, rot=0.2, light=(xh, yj_k), zmax=0.95, strength=0.36)
    blk(t_4j + 0.15, XR, J0 - 150, J1 + 100, k=0.995, rot=0.1, light=(xh, yj4), zmax=0.95, strength=0.36)
    blk(t_sell + 0.25, XR, J0 - 150, J1 + 100, k=1.0, rot=-0.1, light=(xs_, stag_top + 700), zmax=0.95, strength=0.36)
    blk(t_real + 0.2, XR, J0 - 150, J1 + 100, k=1.01, rot=-0.2, light=(xs_, stag_top + 900), zmax=0.95, strength=0.36)
    veil(XR, I0, I1, t12 + 0.05)

    # ============================================================ the loop: back across the counter to the frame-0 key
    t_back = E(14) + 0.12
    for v in veils:
        v.t_out = t_back - 0.2
    ck = max(film.cam_keys, key=lambda k_: k_[0]); film.cam(t_back, *ck[1:])
    fk = max(film.focus_keys, key=lambda k_: k_[0]); film.focus(t_back, *fk[1:])
    a_key(dur - 0.42, k=0.995, rot=-0.3)
    a_key(dur, k=1.0, rot=-0.3)                                    # == the frame-0 key: the Short loops
    film.add(kit.CaptionBand(film))
    cue("boom", t_twist, 0.35)                                     # the re-hook: rates rise
    cue("impact", t_five + 0.05, 0.25)
    cue("whoosh", t_back + 0.05, 0.55)
    film._zA = zA
    film._layout = dict(A=(A0, A1), B=(B0, B1), C=(C0, row_bot), D=(D0, D1), E=(E0, E1), F=(F0, F1), H=(H0, H1),
                        I=(I0, I1), J=(J0, J1))
    film._timing_report = T.report()
    return film
