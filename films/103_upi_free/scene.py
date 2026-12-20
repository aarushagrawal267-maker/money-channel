"""103 INDIA'S UPI IS FREE. SO WHO PAYS FOR IT?  Vertical Short (1080x1920) on this film's own board, THE SHOP COUNTER
(make_board.py): the camera hangs straight above the wooden counter of a small Indian shop at night, planks painted a
deep peacock teal and rubbed through to the timber at the edges. Everything on it belongs on that counter: a
hand-painted tin sign (marigold enamel, black and vermilion letters with a painted shadow), lettering painted straight
onto the wood like a signwriter's, a laminated QR card held down with clear tape, a card machine that prints its slip,
a phone, two rolls of till paper whose strips are the bar chart, bill-book chits written in blue ballpoint, a payment
speaker that lights up and chimes, a printed card and a marigold price sticker. One colour per meaning, kept the whole
film: MARIGOLD = free / UPI / the help it gets; VERMILION = a cost or a fee; cream = everything else.

Remake of 017_upi_free: every figure comes from facts.py (the old spec's constants, source comments and asserts,
re-run, plus a check of every string shown); script.json fact_notes maps them line by line. Nothing was researched
again. Figures appear whole on their word (land=True) or are printed whole by the card machine: no frame ever shows
a passing number. The time-sensitive facts carry their dates on screen (OCTOBER 2026; AS OF 20 NOV 2026).

    column L (x = XL)                                   column R (x = XR)
    A  HOOK (frame 0): the tin sign UPI IS FREE. /      F  THE PRINTED CARD: 0.4% FEE, ON PAYMENTS TO SHOPS
       SO WHO PAYS?; 25.47 BILLION; FEE TO USE ₹0           ABOVE ₹2,000, THE SHOP PAYS; the ON HOLD sticker
       (lines 1, 2, 13)                                     (lines 10-12)
    B  HOW IT WORKS: the QR card, YOUR BANK ->          E  PAYMENT APPS MAKE MONEY FROM: LOANS, INSURANCE, the
       SHOP'S BANK, a rupee coin (line 3)                   payment speaker (lines 8-9)
    C  A SHOP'S FEE ON A ₹1,000 SALE: the card machine  D  WHO COVERS THE BILL?: two till rolls, ₹200 BILLION vs
       prints 0.9% = ₹9; the phone shows ₹0 (lines 4-5)     ₹15 BILLION, to scale (lines 6-7)

Camera: A, down to B, down to C, whip right to D, up to E, a rise over the whole counter (line 10), down onto F, and a
level whip left onto the frame-0 key of A (line 13): the last frame is the first frame, so the Short loops.

World units are 4K px at zoom 1; a vertical frame at zoom z shows 3840/z x 6827/z. kit.Cam keeps every hero in the top
70 % / left 88 %; kit.CaptionBand keeps the caption band clean. Every time comes from the voice (kit.Timing).

Items written here: Paint (signwriter's lettering / printed ink, figures land whole), TinSign, Tape, QRCard, Chit,
Coin, InkArrow, CardMachine, Slip (thermal slip that feeds out line by line), Phone, TillRoll, Strip, Soundbox, Card
(paper card), Sticker; Glow, Flash and Veil come from 101/102.
"""
import math
import pathlib
import sys

import numpy as np
import skia

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "_kit"))                                    # films/_kit
sys.path.insert(0, str(HERE))                                                    # facts.py, make_board.py
import kit                                                                       # noqa: E402
import facts as F                                                                # noqa: E402
import make_board as BOARD                                                       # noqa: E402
from kit import Cam, CaptionBand, Timing, fit                                    # noqa: E402
from engine import (LOOKS, PenMark, Film, Item, clamp, ease_in_out, ease_out_back, ease_out_cubic,  # noqa: E402
                    paint, partial_path, ramp, text_width, tile_image)

# ------------------------------------------------------------------ the look
CREAM = (246, 236, 214)          # signwriter's cream on the teal
MUTE = (170, 196, 188)           # small painted print (a thinned cream)
MARI = (255, 180, 40)            # marigold: free, UPI, help
VERM = (238, 82, 52)             # vermilion: a cost, a fee
SIGN = (242, 174, 34)            # tin-sign enamel
SIGN_INK = (30, 22, 22)
SIGN_RED = (196, 36, 24)
PAPER = (245, 240, 228)          # chits and cards
PAPER_EDGE = (214, 204, 184)
BALL = (26, 44, 120)             # blue ballpoint
INK = (36, 32, 32)               # printed ink
INK_M = (92, 84, 78)             # printed small print
INK_RED = (196, 40, 30)          # vermilion that reads on paper
THERM = (240, 240, 236)          # thermal paper
THERM_INK = (46, 46, 54)
NAVY = (10, 22, 40)
BG = (6, 22, 24)
DIM = (2, 7, 8)
WARM = (255, 206, 150)           # the bulb

XL, XR = -2600, 2600             # column centres
CW = 3400                        # cluster width
FH = kit.FORMATS["short"]["fh"]


# ------------------------------------------------------------------ helpers
def rrect(x0, y0, x1, y1, r):
    return skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y1), r, r)


def dtext(c, res, text, x, y, size, font, p, track=0.0, align="center"):
    """draw_text with any paint (blur, blend), letter tracking as the engine does it."""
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


def cap_h(res, font, size):
    return res.font(font, size).getMetrics().fCapHeight


def lerp(a, b, u):
    return tuple(int(x + (y - x) * u) for x, y in zip(a, b))


def drop(t, t_in, dur=0.35):
    """A thing slapped down on the counter: (scale, alpha, lift 0..1)."""
    if t_in <= 0:
        return 1.0, 1.0, 0.0
    u = ramp(t, t_in, dur)
    return 1 + 0.14 * (1 - ease_out_cubic(u)), ramp(t, t_in, 0.08), 1 - ease_out_cubic(u)


def mult(a):
    p = skia.Paint(); p.setAlphaf(clamp(a)); p.setBlendMode(skia.BlendMode.kMultiply)
    return p


def shadow_rr(c, rr, a, lift=0.0, dx=40, dy=60, blur=45):
    c.save(); c.translate(dx * (1 + 2 * lift), dy * (1 + 2 * lift))
    c.drawRRect(rr, paint((0, 0, 0), a, blur=blur * (1 + lift)))
    c.restore()


# ------------------------------------------------------------------ atmosphere (from 101/102)
class Glow(Item):
    """A soft pool of light (screen blend): the bulb over the counter."""
    z = -90

    def __init__(self, x, y, r, a=0.06, rgb=WARM, t_in=-3.0, t_out=None, z=None):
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
    """A glow that swells and fades once (a pulse on a word)."""
    z = 75

    def __init__(self, x, y, r, t, a=0.3, rgb=MARI, dur=0.7):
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


class Veil(Item):
    """(from 080/097/100/101/102) An old cluster sinks back into the counter: the board's own texture drawn over a world
    rectangle (same world-anchored tiles, so no patch shows). t_out lifts it."""
    z = 90

    def __init__(self, film, x0, y0, x1, y1, t_in, t_out=None, strength=1.0, dur=0.5):
        super().__init__(t_in, t_out, None, False)
        self.board, self.strength, self.dur = film.board, strength, dur
        self.rect = skia.Rect.MakeLTRB(min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1))

    def bounds(self, res):
        return self.rect

    def draw(self, c, res, t):
        a = ease_in_out(ramp(t, self.t_in, self.dur)) * self.fade(t) * self.strength
        r = skia.Rect.MakeLTRB(max(self.rect.left(), res.view.left()), max(self.rect.top(), res.view.top()),
                               min(self.rect.right(), res.view.right()), min(self.rect.bottom(), res.view.bottom()))
        if a <= 0 or r.width() <= 0 or r.height() <= 0:
            return
        c.saveLayerAlpha(r, int(255 * clamp(a)))
        tile_image(c, res.image(self.board.texture, 1024), r, self.board.tile)
        c.restore()


# ------------------------------------------------------------------ type
class Paint(Item):
    """Lettering on the counter or on paper. On the wood (shadow > 0) it is signwriter's enamel: crisp letters with a
    faint shadow where the paint sits on the timber; it brushes on left to right (wipe = seconds) or rises in. On paper
    (shadow=0, dark ink) it is print. land=True is for FIGURES: the text appears whole at t_in with a small pop (never a
    partial or passing number). q_from=t shows the figure's digits as breathing question marks from t until t_in.
    pulses=(t, ...) swell it briefly. rot / pivot turn it with the paper it sits on. y is the baseline."""
    z = 60

    def __init__(self, text, x, y, size, t_in=-3.0, rgb=CREAM, font="khandb", align="center", track=0.02, max_w=None,
                 wipe=0.0, land=False, hit=None, q_from=None, shadow=0.55, t_out=None, z=None, sound=None, rot=0.0,
                 pivot=None, pulses=(), alpha=1.0, q_rgb=None):
        super().__init__(t_in if q_from is None else q_from, t_out, z, sound is not None or bool(hit))
        self.text, self.x, self.y, self.size, self.rgb, self.font, self.align = text, x, y, size, rgb, font, align
        self.track, self.max_w, self.wipe, self.land, self.hit, self.q_from = track, max_w, wipe, land, hit, q_from
        self.shadow, self.sound, self.rot, self.pivot, self.pulses, self.alpha = shadow, sound, rot, pivot, tuple(pulses), alpha
        self.t_land = t_in
        self.q_rgb = q_rgb or lerp(rgb, (120, 140, 140), 0.5)

    def cues(self):
        out = []
        if self.hit and self.t_land > 0:
            out.append(("impact", self.t_land, self.hit, {}))
        if self.sound and self.t_land > 0:
            out.append((self.sound, self.t_land, 0.35, {}))
        return out

    def _size(self, res):
        return fit(res, self.text, self.max_w, self.font, self.track, cap=self.size) if self.max_w else self.size

    def width(self, res):
        return text_width(res, self.text, self._size(res), self.font, self.track)

    def left(self, res):
        w = self.width(res)
        return self.x - w / 2 if self.align == "center" else self.x - w if self.align == "right" else self.x

    def bounds(self, res):
        x0, s = self.left(res), self._size(res)
        pad = 300 + abs(self.rot) * 60
        return skia.Rect.MakeLTRB(x0 - pad, self.y - s * 1.4 - pad, x0 + self.width(res) + pad, self.y + s * 0.5 + pad)

    def draw(self, c, res, t):
        a = self.alpha * self.fade(t)
        if a <= 0:
            return
        size = self._size(res)
        text, rgb, k, dy, clipw = self.text, self.rgb, 1.0, 0.0, None
        x0 = self.left(res)
        w = text_width(res, text, size, self.font, self.track)
        if self.q_from is not None and t < self.t_land:
            text = "".join("?" if ch.isdigit() else ch for ch in self.text)
            b = 0.5 + 0.5 * math.sin(t * 5.0)
            rgb = lerp(self.q_rgb, self.rgb, 0.25 + 0.35 * b)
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
                k *= 1 + 0.07 * math.sin(math.pi * (t - tp) / 0.8)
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
            dtext(c, res, text, x0 + size * 0.018, y + size * 0.035, size, self.font,
                  paint((0, 0, 0), self.shadow * a, blur=size * 0.03), self.track, "left")
        dtext(c, res, text, x0, y, size, self.font, paint(rgb, a), self.track, "left")
        c.restore()


# ------------------------------------------------------------------ the tin sign
class TinSign(Item):
    """A hand-painted tin sign lying on the counter: marigold enamel on a sheet with a folded rim, a painted border
    line, nail heads in the corners, chips where the paint came off the metal, and the letters in a signwriter's
    face (Rozha One) with a block shadow. lines = [(text, size, rgb, shadow_rgb or None)], top to bottom; the sign is
    sized round them. Present at frame 0 (t_in <= 0)."""
    z = 30

    def __init__(self, res, cx, top, w, lines, rot=-0.7, pad=260, gap=150, t_in=-3.0, seed=3):
        super().__init__(t_in, None, None, False)
        self.cx, self.top, self.w, self.rot = cx, top, w, rot
        self.lines = []
        y = top + pad
        for i, (text, size, rgb, srgb) in enumerate(lines):
            size = min(size, fit(res, text, w - 2 * pad, "sign", 0.01))
            y += cap_h(res, "sign", size) + (gap if i else 0)
            self.lines.append((text, size, rgb, srgb, y))
        self.h = y - top + pad * 0.95
        self.rect = skia.Rect.MakeLTRB(cx - w / 2, top, cx + w / 2, top + self.h)
        rng = np.random.default_rng(seed)
        self.chips = []                                    # (x, y, r) along the edges: bare grey metal
        for _ in range(34):
            side = rng.integers(4)
            u = rng.uniform(0.03, 0.97)
            d = rng.uniform(10, 70)
            x = self.rect.left() + u * w if side < 2 else (self.rect.left() + d if side == 2 else self.rect.right() - d)
            y = (self.rect.top() + d if side == 0 else self.rect.bottom() - d) if side < 2 else self.rect.top() + u * self.h
            self.chips.append((x, y, rng.uniform(6, 26)))
        self.streaks = [(rng.uniform(0, 1), rng.uniform(0.02, 0.06), rng.uniform(-1, 1)) for _ in range(9)]

    def line_box(self, i, res):
        text, size, rgb, srgb, y = self.lines[i]
        w = text_width(res, text, size, "sign", 0.01)
        return self.cx - w / 2, y - cap_h(res, "sign", size), self.cx + w / 2, y

    def bounds(self, res):
        return self.rect.makeOutset(400, 400)

    def draw(self, c, res, t):
        r0 = self.rect
        c.save(); c.rotate(self.rot, self.cx, r0.centerY())
        rr = skia.RRect.MakeRectXY(r0, 34, 34)
        shadow_rr(c, rr, 0.6, dx=50, dy=80, blur=60)
        c.drawRRect(rr, paint(shade(SIGN, 0.80)))                                   # the folded rim
        inner = skia.RRect.MakeRectXY(r0.makeInset(26, 26), 22, 22)
        g = skia.GradientShader.MakeRadial(skia.Point(r0.centerX() - r0.width() * 0.15, r0.top() + r0.height() * 0.3),
                                           r0.width() * 0.85, [skia.Color(*lighten(SIGN, 0.10)), skia.Color(*SIGN),
                                                                skia.Color(*shade(SIGN, 0.86))], [0.0, 0.55, 1.0])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g)
        c.drawRRect(inner, gp)
        c.save(); c.clipRRect(inner, skia.ClipOp.kIntersect, True)
        for u, hh, s in self.streaks:                                               # brush marks in the enamel
            y = r0.top() + u * r0.height()
            c.drawRect(skia.Rect.MakeLTRB(r0.left(), y, r0.right(), y + hh * r0.height()),
                       paint((255, 255, 255) if s > 0 else (120, 70, 0), 0.035 * abs(s) + 0.01, blur=18))
        c.restore()
        c.drawRRect(skia.RRect.MakeRectXY(r0.makeInset(95, 95), 14, 14), paint(SIGN_RED, 0.9, stroke=16))   # border line
        for x, y, r in self.chips:
            c.drawCircle(x, y, r * 1.25, paint(shade(SIGN, 0.55), 0.5))
            c.drawCircle(x, y, r, paint((150, 150, 146), 0.95))
            c.drawCircle(x - r * 0.25, y - r * 0.25, r * 0.4, paint((205, 205, 200), 0.6))
        for nx, ny in ((r0.left() + 60, r0.top() + 60), (r0.right() - 60, r0.top() + 60),
                       (r0.left() + 60, r0.bottom() - 60), (r0.right() - 60, r0.bottom() - 60)):
            c.drawCircle(nx + 6, ny + 9, 30, paint((0, 0, 0), 0.5, blur=6))
            c.drawCircle(nx, ny, 28, paint((120, 118, 112)))
            c.drawCircle(nx - 8, ny - 8, 11, paint((220, 218, 210), 0.8))
        for text, size, rgb, srgb, y in self.lines:
            if srgb is not None:
                dtext(c, res, text, self.cx + size * 0.045, y + size * 0.055, size, "sign", paint(srgb, 0.95), 0.01)
            dtext(c, res, text, self.cx, y, size, "sign", paint(rgb), 0.01)
        c.restore()


def shade(rgb, k):
    return tuple(int(clamp(v * k, 0, 255)) for v in rgb)


def lighten(rgb, k):
    return tuple(int(v + (255 - v) * k) for v in rgb)


# ------------------------------------------------------------------ paper, tape, chits, cards
class Tape(Item):
    """A strip of clear tape holding a card to the counter: a faint sheen, brighter edges, torn ends."""
    z = 48

    def __init__(self, x, y, w, h, rot, t_in=-3.0, t_out=None):
        super().__init__(t_in, t_out, None, False)
        self.x, self.y, self.w, self.h, self.rot = x, y, w, h, rot

    def bounds(self, res):
        r = max(self.w, self.h)
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def draw(self, c, res, t):
        a = (ramp(t, self.t_in, 0.2) if self.t_in > 0 else 1.0) * self.fade(t)
        if a <= 0:
            return
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        w, h = self.w, self.h
        p = skia.Path(); p.moveTo(-w / 2, -h / 2)
        n = 7
        for i in range(n + 1):                                   # torn right end
            p.lineTo(w / 2 + (18 if i % 2 else -6), -h / 2 + h * i / n)
        for i in range(n, -1, -1):                               # torn left end
            p.lineTo(-w / 2 + (-18 if i % 2 else 6), -h / 2 + h * i / n)
        p.close()
        c.drawPath(p, paint((235, 240, 236), 0.16 * a))
        c.drawPath(p, paint((255, 255, 255), 0.22 * a, stroke=5))
        c.drawRect(skia.Rect.MakeLTRB(-w / 2, -h / 2 + 10, w / 2, -h / 2 + 40), paint((255, 255, 255), 0.10 * a, blur=10))
        c.restore()


class Card(Item):
    """A sheet of paper or card on the counter (cream, a fine fibre tone, a soft shadow): it slaps down at t_in
    (t_in <= 0: already there). Text on it is drawn by Paint items with shadow=0 and the same rot / pivot."""
    z = 35

    def __init__(self, x0, y0, x1, y1, t_in=-3.0, rot=0.0, rgb=PAPER, r=18, t_out=None, z=None, sfx=True, rule=None):
        super().__init__(t_in, t_out, z, sfx)
        self.r0, self.rot, self.rgb, self.rad, self.rule = skia.Rect.MakeLTRB(x0, y0, x1, y1), rot, rgb, r, rule

    def bounds(self, res):
        return self.r0.makeOutset(500, 500)

    def cues(self):
        return [("pop", self.t_in, 0.4, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        s, a, lift = drop(t, self.t_in)
        a *= self.fade(t)
        if a <= 0:
            return
        r0 = self.r0
        c.save(); c.rotate(self.rot, r0.centerX(), r0.centerY())
        c.translate(r0.centerX(), r0.centerY()); c.scale(s, s); c.translate(-r0.centerX(), -r0.centerY())
        rr = skia.RRect.MakeRectXY(r0, self.rad, self.rad)
        shadow_rr(c, rr, 0.55 * a, lift)
        c.drawRRect(rr, paint(self.rgb, a))
        g = skia.GradientShader.MakeLinear([skia.Point(r0.left(), r0.top()), skia.Point(r0.right(), r0.bottom())],
                                           [skia.Color(255, 255, 255, 30), skia.Color(0, 0, 0, 0), skia.Color(60, 40, 10, 28)],
                                           [0.0, 0.5, 1.0])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g); gp.setAlphaf(a)
        c.drawRRect(rr, gp)
        c.save(); c.clipRRect(rr, skia.ClipOp.kIntersect, True)
        tile_image(c, res.image("paper.png", 1024), r0, 1400, mult(0.25 * a))
        c.restore()
        c.drawRRect(rr, paint(PAPER_EDGE, 0.8 * a, stroke=4))
        if self.rule:                                                     # a printed rule across the card
            y, rgb, wd = self.rule
            c.drawLine(r0.left() + 90, y, r0.right() - 90, y, paint(rgb, 0.9 * a, stroke=wd))
        c.restore()


class Chit(Item):
    """A slip torn from a shop's bill book: cream paper with a perforated top edge, a printed red rule and pale blue
    lines, written on in blue ballpoint (Kalam). It slaps down on the counter at t_in. lines = [(text, size, rgb or
    None)] stacked from the middle; they are written into the slip (rotated with it)."""
    z = 40

    def __init__(self, res, cx, cy, w, h, t_in, lines, rot=0.0, t_out=None, font="kalam", sound="pop", lift_at=None):
        super().__init__(t_in, t_out, None, True)
        self.cx, self.cy, self.w, self.h, self.rot, self.font, self.sound = cx, cy, w, h, rot, font, sound
        self.lift_at = lift_at
        self.rows = []
        sizes = [min(s, fit(res, tx, w - 160, font, 0.0)) for tx, s, _ in lines]
        tot = sum(sz * 1.08 for sz in sizes) + 40 * (len(lines) - 1)
        y = cy - tot / 2 + h * 0.06
        for (tx, s, rgb), sz in zip(lines, sizes):
            y += sz * 0.86
            self.rows.append((tx, sz, rgb or BALL, y))
            y += sz * 0.22 + 40

    def bounds(self, res):
        r = max(self.w, self.h)
        return skia.Rect.MakeLTRB(self.cx - r, self.cy - r, self.cx + r, self.cy + r)

    def cues(self):
        out = [(self.sound, self.t_in, 0.45, {})] if (self.sound and self.t_in > 0) else []
        if self.lift_at:
            out.append(("slide", self.lift_at, 0.25, {}))
        return out

    def draw(self, c, res, t):
        s, a, lift = drop(t, self.t_in)
        if self.lift_at is not None:                     # peeled off again: rises and fades
            u = ease_in_out(ramp(t, self.lift_at, 0.5))
            s *= 1 + 0.12 * u; lift = max(lift, u); a *= 1 - u
        a *= self.fade(t)
        if a <= 0:
            return
        w, h = self.w, self.h
        c.save(); c.translate(self.cx, self.cy); c.rotate(self.rot); c.scale(s, s)
        x0, y0, x1, y1 = -w / 2, -h / 2, w / 2, h / 2
        p = skia.Path(); p.moveTo(x0, y0 + 14)
        n = int(w / 46)
        for i in range(n + 1):                                         # perforated top edge
            x = x0 + w * i / n
            p.lineTo(x, y0 + (0 if i % 2 else 14))
        p.lineTo(x1, y1); p.lineTo(x0, y1); p.close()
        c.save(); c.translate(36 * (1 + 2 * lift), 56 * (1 + 2 * lift))
        c.drawPath(p, paint((0, 0, 0), 0.55 * a, blur=40 * (1 + lift)))
        c.restore()
        c.drawPath(p, paint(PAPER, a))
        c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True)
        rect = skia.Rect.MakeLTRB(x0, y0, x1, y1)
        tile_image(c, res.image("paper.png", 1024), rect, 1200, mult(0.3 * a))
        c.drawLine(x0, y0 + h * 0.16, x1, y0 + h * 0.16, paint((206, 70, 60), 0.75 * a, stroke=7))
        yy = y0 + h * 0.16 + 150
        while yy < y1 - 40:
            c.drawLine(x0 + 40, yy, x1 - 40, yy, paint((120, 160, 210), 0.35 * a, stroke=4))
            yy += 150
        c.restore()
        c.drawPath(p, paint(PAPER_EDGE, 0.7 * a, stroke=3))
        for tx, sz, rgb, y in self.rows:
            dtext(c, res, tx, 0, y - self.cy, sz, self.font, paint(rgb, 0.95 * a), 0.0)
        c.restore()


class Sticker(Item):
    """A marigold price sticker slapped onto a card: die-cut rounded label, a glossy highlight, navy print. lines =
    [(text, size, font)] stacked; rotated with the sticker."""
    z = 66

    def __init__(self, res, cx, cy, w, h, t_in, lines, rot=-7.0, rgb=SIGN, ink=NAVY):
        super().__init__(t_in, None, None, True)
        self.cx, self.cy, self.w, self.h, self.rot, self.rgb, self.ink = cx, cy, w, h, rot, rgb, ink
        self.rows = []
        sizes = [min(s, fit(res, tx, w - 180, fn, 0.03)) for tx, s, fn in lines]
        caps = [cap_h(res, fn, sz) for (tx, s, fn), sz in zip(lines, sizes)]
        tot = sum(caps) + 70 * (len(lines) - 1)
        y = cy - tot / 2
        for (tx, s, fn), sz, ch in zip(lines, sizes, caps):
            y += ch
            self.rows.append((tx, sz, fn, y))
            y += 70

    def bounds(self, res):
        r = max(self.w, self.h)
        return skia.Rect.MakeLTRB(self.cx - r, self.cy - r, self.cx + r, self.cy + r)

    def cues(self):
        return [("stamp", self.t_in, 0.45, {})]

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        u = ramp(t, self.t_in, 0.22)
        s = 1 + 0.22 * (1 - ease_out_cubic(u))
        a = ramp(t, self.t_in, 0.05)
        c.save(); c.translate(self.cx, self.cy); c.rotate(self.rot); c.scale(s, s); c.translate(-self.cx, -self.cy)
        rr = rrect(self.cx - self.w / 2, self.cy - self.h / 2, self.cx + self.w / 2, self.cy + self.h / 2, 90)
        shadow_rr(c, rr, 0.5 * a, 1 - u, dx=18, dy=30, blur=26)
        c.drawRRect(rr, paint(self.rgb, a))
        c.drawRRect(skia.RRect.MakeRectXY(rr.rect().makeInset(40, 40), 60, 60), paint(NAVY, 0.55 * a, stroke=8))
        g = skia.GradientShader.MakeLinear([skia.Point(0, rr.rect().top()), skia.Point(0, rr.rect().bottom())],
                                           [skia.Color(255, 255, 255, 70), skia.Color(255, 255, 255, 0)], [0.0, 0.5])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g); gp.setAlphaf(a)
        c.drawRRect(rr, gp)
        for tx, sz, fn, y in self.rows:
            dtext(c, res, tx, self.cx, y, sz, fn, paint(self.ink, a), 0.03)
        c.restore()


# ------------------------------------------------------------------ cluster B: the QR card, the coin
class QRCard(Item):
    """A laminated QR card taped to the counter: clear lamination margin, a marigold header (SCAN & PAY), a QR
    pattern (decorative: three finder squares and random modules, it encodes nothing) and UPI under it. At t_scan a
    scan line sweeps the code and the card blinks once (read)."""
    z = 32

    def __init__(self, res, cx, top, w, t_scan, t_in=-3.0, seed=17):
        super().__init__(t_in, None, None, True)
        self.cx, self.top, self.w, self.t_scan = cx, top, w, t_scan
        self.head = w * 0.20
        self.q = w * 0.80                                     # the QR's side
        self.h = self.head + 90 + self.q + 330
        self.rect = skia.Rect.MakeLTRB(cx - w / 2, top, cx + w / 2, top + self.h)
        self.qr = skia.Rect.MakeXYWH(cx - self.q / 2, top + self.head + 90, self.q, self.q)
        n = 29
        rng = np.random.default_rng(seed)
        m = rng.random((n, n)) < 0.5
        for (r0, c0) in ((0, 0), (0, n - 7), (n - 7, 0)):     # finder patterns (+ white separators)
            m[max(0, r0 - 1):r0 + 8, max(0, c0 - 1):c0 + 8] = False
            for i in range(7):
                for j in range(7):
                    edge = i in (0, 6) or j in (0, 6)
                    core = 2 <= i <= 4 and 2 <= j <= 4
                    m[r0 + i, c0 + j] = edge or core
        for i in range(8, n - 8):                             # timing patterns
            m[6, i] = m[i, 6] = (i % 2 == 0)
        self.m, self.n = m, n
        self.s_head = min(self.head * 0.62, fit(res, "SCAN & PAY", w * 0.8, "khandb", 0.06))

    def bounds(self, res):
        return self.rect.makeOutset(500, 500)

    def cues(self):
        return [("tick", self.t_scan, 0.5, {}), ("click", self.t_scan + 0.62, 0.6, {})]

    def draw(self, c, res, t):
        r0, w = self.rect, self.w
        lam = skia.RRect.MakeRectXY(r0.makeOutset(55, 55), 70, 70)
        shadow_rr(c, lam, 0.5, dx=34, dy=52, blur=40)
        c.drawRRect(lam, paint((230, 240, 238), 0.16))                       # the lamination margin
        c.drawRRect(lam, paint((255, 255, 255), 0.30, stroke=5))
        card = skia.RRect.MakeRectXY(r0, 30, 30)
        c.drawRRect(card, paint((250, 250, 247)))
        hr = skia.Rect.MakeLTRB(r0.left(), r0.top(), r0.right(), r0.top() + self.head)
        c.save(); c.clipRRect(card, skia.ClipOp.kIntersect, True)
        c.drawRect(hr, paint(SIGN))
        c.restore()
        dtext(c, res, "SCAN & PAY", self.cx, r0.top() + self.head / 2 + cap_h(res, "khandb", self.s_head) / 2, self.s_head,
              "khandb", paint(NAVY), 0.06)
        q, n = self.qr, self.n
        cell = q.width() / n
        ink = (18, 20, 26)
        pth = skia.Path()
        for i in range(n):
            for j in range(n):
                if self.m[i, j]:
                    pth.addRect(skia.Rect.MakeXYWH(q.left() + j * cell, q.top() + i * cell, cell + 0.6, cell + 0.6))
        c.drawPath(pth, paint(ink))
        s_u = self.head * 0.55
        dtext(c, res, "UPI", self.cx, q.bottom() + 90 + cap_h(res, "khandb", s_u), s_u, "khandb", paint((120, 124, 132)), 0.12)
        # the scan line
        if self.t_scan > 0 and self.t_scan <= t < self.t_scan + 0.65:
            u = ease_in_out(ramp(t, self.t_scan, 0.6))
            y = q.top() - 30 + (q.height() + 60) * u
            c.drawRect(skia.Rect.MakeLTRB(q.left() - 60, y - 70, q.right() + 60, y + 70), paint((255, 60, 40), 0.20, blur=40))
            c.drawLine(q.left() - 60, y, q.right() + 60, y, paint((255, 70, 50), 0.95, stroke=12))
        # read: a green check badge pops on the corner
        if self.t_scan > 0 and t >= self.t_scan + 0.6:
            u = ramp(t, self.t_scan + 0.6, 0.25)
            k = 1 + 0.3 * (1 - ease_out_cubic(u))
            bx, by, br = q.right() - 20, q.top() + 20, self.q * 0.12 * k
            c.drawCircle(bx + 10, by + 16, br, paint((0, 0, 0), 0.4 * u, blur=14))
            c.drawCircle(bx, by, br, paint((36, 160, 84), u))
            c.drawCircle(bx, by, br, paint((255, 255, 255), u, stroke=br * 0.12))
            tk = skia.Path(); tk.moveTo(bx - br * 0.42, by + br * 0.02); tk.lineTo(bx - br * 0.1, by + br * 0.34)
            tk.lineTo(bx + br * 0.46, by - br * 0.32)
            c.drawPath(tk, paint((255, 255, 255), u, stroke=br * 0.2))
        # a soft glint across the lamination
        g = skia.GradientShader.MakeLinear([skia.Point(r0.left(), r0.top()), skia.Point(r0.right(), r0.bottom())],
                                           [skia.Color(255, 255, 255, 0), skia.Color(255, 255, 255, 34), skia.Color(255, 255, 255, 0)],
                                           [0.25, 0.38, 0.5])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g)
        c.drawRRect(lam, gp)


class InkArrow(Item):
    """An arrow painted on the counter in one brush stroke (draws on from p0 to p1, then its head)."""
    z = 34

    def __init__(self, p0, p1, t_in, dur=0.5, bend=0.0, rgb=MARI, width=34, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        (x0, y0), (x1, y1) = p0, p1
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        L = math.hypot(x1 - x0, y1 - y0) or 1
        nx, ny = -(y1 - y0) / L, (x1 - x0) / L
        self.cp = (mx + nx * bend, my + ny * bend)
        self.p0, self.p1, self.dur, self.rgb, self.wd = p0, p1, dur, rgb, width
        self.path = skia.Path(); self.path.moveTo(*p0); self.path.quadTo(*self.cp, *p1)

    def point(self, u):
        (x0, y0), (cx, cy), (x1, y1) = self.p0, self.cp, self.p1
        return ((1 - u) ** 2 * x0 + 2 * (1 - u) * u * cx + u * u * x1, (1 - u) ** 2 * y0 + 2 * (1 - u) * u * cy + u * u * y1)

    def bounds(self, res):
        xs = [self.p0[0], self.p1[0], self.cp[0]]; ys = [self.p0[1], self.p1[1], self.cp[1]]
        return skia.Rect.MakeLTRB(min(xs) - 300, min(ys) - 300, max(xs) + 300, max(ys) + 300)

    def cues(self):
        return [("marker", self.t_in, 0.4, {})]

    def draw(self, c, res, t):
        a = self.fade(t)
        u = ease_in_out(ramp(t, self.t_in, self.dur))
        if u <= 0 or a <= 0:
            return
        c.save(); c.translate(8, 14)
        c.drawPath(partial_path(self.path, u), paint((0, 0, 0), 0.35 * a, stroke=self.wd, blur=6))
        c.restore()
        c.drawPath(partial_path(self.path, u), paint(self.rgb, a, stroke=self.wd))
        if u >= 0.98:
            x1, y1 = self.p1
            tx, ty = self.point(0.9)
            ang = math.atan2(y1 - ty, x1 - tx)
            hl = self.wd * 4.2
            hp = skia.Path()
            hp.moveTo(x1 - hl * math.cos(ang - 0.5), y1 - hl * math.sin(ang - 0.5)); hp.lineTo(x1, y1)
            hp.lineTo(x1 - hl * math.cos(ang + 0.5), y1 - hl * math.sin(ang + 0.5))
            c.drawPath(hp, paint(self.rgb, a * ramp(t, self.t_in + self.dur * 0.98, 0.1), stroke=self.wd))


class Coin(Item):
    """A steel rupee coin that slides along an InkArrow at t_move (sitting at its start before, at its end after)."""
    z = 46

    def __init__(self, arrow, t_move, dur=0.7, r=190, t_in=-3.0):
        super().__init__(t_in, None, None, True)
        self.arrow, self.t_move, self.dur, self.r = arrow, t_move, dur, r

    def bounds(self, res):
        return self.arrow.bounds(res).makeOutset(self.r, self.r)

    def cues(self):
        return [("slide", self.t_move - 0.05, 0.3, {}), ("pop", self.t_move + self.dur, 0.35, {})]

    def draw(self, c, res, t):
        a = (ramp(t, self.t_in, 0.2) if self.t_in > 0 else 1.0)
        if a <= 0:
            return
        u = ease_in_out(ramp(t, self.t_move, self.dur))
        x, y = self.arrow.point(u)
        lift = math.sin(math.pi * u)
        r = self.r * (1 + 0.12 * lift)
        c.drawCircle(x + 20 + 40 * lift, y + 34 + 60 * lift, r, paint((0, 0, 0), 0.5 * a, blur=22 + 20 * lift))
        g = skia.GradientShader.MakeLinear([skia.Point(x - r, y - r), skia.Point(x + r, y + r)],
                                           [skia.Color(236, 236, 230), skia.Color(150, 152, 150), skia.Color(206, 206, 200)],
                                           [0.0, 0.6, 1.0])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g); gp.setAlphaf(a)
        c.drawCircle(x, y, r, gp)
        c.drawCircle(x, y, r * 0.84, paint((110, 112, 112), 0.6 * a, stroke=7))
        dtext(c, res, "₹", x, y + cap_h(res, "khandb", r * 1.1) / 2, r * 1.1, "khandb", paint((96, 98, 98), a), 0.0)


# ------------------------------------------------------------------ cluster C: the card machine and the phone
class CardMachine(Item):
    """A card machine lying on the counter, seen from above: dark plastic body, a small display, a keypad (1-9, *, 0,
    #, and the red / yellow / green keys), a card slot at the bottom, and the printer mouth at the top edge."""
    z = 30

    def __init__(self, cx, top, w, h, t_on, t_in=-3.0):
        super().__init__(t_in, None, None, False)
        self.cx, self.top, self.w, self.h, self.t_on = cx, top, w, h, t_on
        self.rect = skia.Rect.MakeLTRB(cx - w / 2, top, cx + w / 2, top + h)

    def mouth(self):
        return self.top + 60

    def bounds(self, res):
        return self.rect.makeOutset(400, 400)

    def draw(self, c, res, t):
        r0, w = self.rect, self.w
        body = skia.RRect.MakeRectXY(r0, 150, 150)
        shadow_rr(c, body, 0.65, dx=44, dy=70, blur=55)
        g = skia.GradientShader.MakeLinear([skia.Point(r0.left(), r0.top()), skia.Point(r0.right(), r0.bottom())],
                                           [skia.Color(70, 72, 80), skia.Color(40, 42, 48), skia.Color(30, 31, 36)], [0.0, 0.5, 1.0])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g)
        c.drawRRect(body, gp)
        c.drawRRect(body, paint((110, 112, 120), 0.6, stroke=6))
        # printer mouth (a dark slot across the top) and the paper cover
        c.drawRRect(rrect(r0.left() + 110, r0.top() + 40, r0.right() - 110, r0.top() + 90, 20), paint((8, 8, 10)))
        c.drawRRect(rrect(r0.left() + 90, r0.top() + 120, r0.right() - 90, r0.top() + 420, 50), paint((54, 56, 64)))
        # display
        on = ramp(t, self.t_on, 0.25) if self.t_on > 0 else 1.0
        sr = skia.Rect.MakeLTRB(r0.left() + 150, r0.top() + 490, r0.right() - 150, r0.top() + 490 + w * 0.42)
        c.drawRRect(skia.RRect.MakeRectXY(sr, 24, 24), paint(lerp((22, 30, 30), (150, 196, 170), on)))
        if on > 0:
            s1 = min(sr.height() * 0.34, fit(res, "SALE " + F.SALE_TXT, sr.width() * 0.86, "dot", 0.02))
            dtext(c, res, "SALE " + F.SALE_TXT, sr.centerX(), sr.centerY() + cap_h(res, "dot", s1) * 0.5, s1, "dot",
                  paint((22, 40, 32), on), 0.02)
        # keypad
        kt = sr.bottom() + 110
        kw = (w - 300 - 2 * 60) / 3
        kh = kw * 0.62
        labels = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "*", "0", "#"]
        for i, lab in enumerate(labels):
            row, col = divmod(i, 3)
            x0 = r0.left() + 150 + col * (kw + 60); y0 = kt + row * (kh + 55)
            kr = rrect(x0, y0, x0 + kw, y0 + kh, 28)
            c.drawRRect(rrect(x0 + 6, y0 + 12, x0 + kw + 6, y0 + kh + 12, 28), paint((0, 0, 0), 0.5, blur=6))
            c.drawRRect(kr, paint((200, 202, 206)))
            dtext(c, res, lab, x0 + kw / 2, y0 + kh / 2 + cap_h(res, "khandb", kh * 0.5) / 2, kh * 0.5, "khandb",
                  paint((40, 42, 48)), 0.0)
        y0 = kt + 4 * (kh + 55)
        for col, rgb in enumerate(((206, 52, 44), (236, 190, 40), (46, 160, 90))):
            x0 = r0.left() + 150 + col * (kw + 60)
            c.drawRRect(rrect(x0 + 6, y0 + 12, x0 + kw + 6, y0 + kh + 12, 28), paint((0, 0, 0), 0.5, blur=6))
            c.drawRRect(rrect(x0, y0, x0 + kw, y0 + kh, 28), paint(rgb))
        # card slot along the bottom edge
        c.drawRRect(rrect(r0.left() + 200, r0.bottom() - 110, r0.right() - 200, r0.bottom() - 70, 16), paint((8, 8, 10)))


class Slip(Item):
    """The thermal slip the card machine prints: it feeds out of the mouth (y_mouth) upward in steps, each step
    bringing out the next printed lines, so a line is first seen whole as it leaves the printer. steps = [(t, length
    after it)]; rows = [(text, size, font, rgb, y_from_top, step)]. The top is torn in a zigzag."""
    z = 28

    def __init__(self, cx, y_mouth, w, steps, rows, feed=0.32):
        super().__init__(steps[0][0], None, None, True)
        self.cx, self.y_mouth, self.w, self.steps, self.rows, self.feed = cx, y_mouth, w, steps, rows, feed

    def length(self, t):
        L = 0.0
        prev = 0.0
        for ts, ln in self.steps:
            u = ease_out_cubic(ramp(t, ts, self.feed))
            L = prev + (ln - prev) * u
            if t < ts + self.feed:
                return L
            prev = ln
        return prev

    def bounds(self, res):
        Lm = self.steps[-1][1]
        return skia.Rect.MakeLTRB(self.cx - self.w, self.y_mouth - Lm - 300, self.cx + self.w, self.y_mouth + 300)

    def cues(self):
        out = []
        for ts, _ in self.steps:
            for k in range(4):
                out.append(("tick", ts + k * 0.07, 0.22, {}))
        return out

    def draw(self, c, res, t):
        Lc = self.length(t)
        if Lc <= 2:
            return
        w = self.w
        x0, x1 = self.cx - w / 2, self.cx + w / 2
        top = self.y_mouth - Lc
        p = skia.Path(); p.moveTo(x0, self.y_mouth)
        p.lineTo(x0, top + 16)
        n = int(w / 40)
        for i in range(n + 1):
            p.lineTo(x0 + w * i / n, top + (0 if i % 2 else 22))
        p.lineTo(x1, self.y_mouth); p.close()
        c.save(); c.translate(26, 40)
        c.drawPath(p, paint((0, 0, 0), 0.45, blur=30))
        c.restore()
        c.drawPath(p, paint(THERM))
        c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True)
        g = skia.GradientShader.MakeLinear([skia.Point(0, self.y_mouth - 260), skia.Point(0, self.y_mouth)],
                                           [skia.Color(0, 0, 0, 0), skia.Color(0, 0, 0, 60)])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g)
        c.drawRect(skia.Rect.MakeLTRB(x0, self.y_mouth - 260, x1, self.y_mouth), gp)
        Lfinal = self.steps[-1][1]
        off = top                                        # the content scrolls with the paper (it is printed on it)
        for text, size, font, rgb, yrel, st in self.rows:
            if t < self.steps[st][0]:
                continue
            yb = off + yrel
            if yb > self.y_mouth + size * 0.2:
                continue
            if text == "---":
                pe = paint(rgb, 0.85, stroke=6); pe.setPathEffect(skia.DashPathEffect.Make([24, 18], 0))
                c.drawLine(x0 + 60, yb, x1 - 60, yb, pe)
            else:
                dtext(c, res, text, self.cx, yb, size, font, paint(rgb, 0.92), 0.02)
        c.restore()


class Phone(Item):
    """A phone lying on the counter, screen up: black glass, a thin metal edge, a punch-hole camera, the screen dark
    until t_on (a faint reflection), then a deep blue payment screen. Its content is drawn by Paint items (z 64)."""
    z = 30

    def __init__(self, cx, top, w, h, t_on, rot=0.0, t_in=-3.0):
        super().__init__(t_in, None, None, True)
        self.cx, self.top, self.w, self.h, self.t_on, self.rot = cx, top, w, h, t_on, rot
        self.rect = skia.Rect.MakeLTRB(cx - w / 2, top, cx + w / 2, top + h)
        self.screen = self.rect.makeInset(w * 0.05, w * 0.05)

    def bounds(self, res):
        return self.rect.makeOutset(400, 400)

    def cues(self):
        return [("click", self.t_on, 0.4, {})] if self.t_on > 0 else []

    def draw(self, c, res, t):
        r0, w = self.rect, self.w
        R = w * 0.14
        body = skia.RRect.MakeRectXY(r0, R, R)
        shadow_rr(c, body, 0.6, dx=40, dy=64, blur=50)
        c.drawRRect(body, paint((20, 22, 26)))
        c.drawRRect(body, paint((150, 154, 162), 0.9, stroke=10))
        sc = skia.RRect.MakeRectXY(self.screen, R * 0.8, R * 0.8)
        on = ramp(t, self.t_on, 0.3) if self.t_on > 0 else 1.0
        g = skia.GradientShader.MakeLinear([skia.Point(0, self.screen.top()), skia.Point(0, self.screen.bottom())],
                                           [skia.Color(*lerp((6, 8, 10), (20, 34, 64), on)), skia.Color(*lerp((4, 5, 7), (10, 18, 38), on))])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g)
        c.drawRRect(sc, gp)
        c.drawCircle(r0.centerX(), self.screen.top() + w * 0.07, w * 0.022, paint((2, 2, 3)))
        # the glass reflection
        g2 = skia.GradientShader.MakeLinear([skia.Point(r0.left(), r0.top()), skia.Point(r0.right(), r0.bottom())],
                                            [skia.Color(255, 255, 255, 0), skia.Color(255, 255, 255, 26), skia.Color(255, 255, 255, 0)],
                                            [0.30, 0.42, 0.55])
        gp2 = skia.Paint(AntiAlias=True); gp2.setShader(g2)
        c.drawRRect(sc, gp2)


# ------------------------------------------------------------------ cluster D: till paper
class TillRoll(Item):
    """A roll of till paper lying on its side on the counter (seen from above: a disc of paper, faint winding rings,
    a cardboard core)."""
    z = 31

    def __init__(self, cx, cy, r, t_in=-3.0):
        super().__init__(t_in, None, None, False)
        self.cx, self.cy, self.r = cx, cy, r

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.cx - self.r - 300, self.cy - self.r - 300, self.cx + self.r + 300, self.cy + self.r + 300)

    def draw(self, c, res, t):
        a = (ramp(t, self.t_in, 0.25) if self.t_in > 0 else 1.0) * self.fade(t)
        if a <= 0:
            return
        x, y, r = self.cx, self.cy, self.r
        c.drawCircle(x + 34, y + 54, r, paint((0, 0, 0), 0.55 * a, blur=36))
        c.drawCircle(x, y, r, paint(THERM, a))
        for k in range(1, 9):
            c.drawCircle(x, y, r * (0.38 + 0.6 * k / 9), paint((190, 188, 180), 0.35 * a, stroke=3))
        c.drawCircle(x, y, r * 0.36, paint((176, 136, 90), a))
        c.drawCircle(x, y, r * 0.24, paint((30, 24, 20), a))
        c.drawCircle(x, y, r, paint((200, 198, 190), 0.8 * a, stroke=5))


class Strip(Item):
    """Till paper pulled off a roll across the counter: a strip from x0 (under the roll) that unrolls to `length` at
    t_in over dur. It is a bar of the chart: its length is the amount. Faint printed rows on it (dashes only, no
    figures), a torn end, a slight curl shadow along the edges."""
    z = 29

    def __init__(self, x0, yc, length, h, t_in, dur=0.9, sound=True):
        super().__init__(t_in, None, None, sound)
        self.x0, self.yc, self.length, self.h, self.dur = x0, yc, length, h, dur

    def end_x(self, t=1e9):
        return self.x0 + self.length * ease_in_out(ramp(t, self.t_in, self.dur))

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, self.yc - self.h, self.x0 + self.length + 300, self.yc + self.h)

    def cues(self):
        return [("slide", self.t_in, 0.4, {})] if self.dur > 0.3 else [("tick", self.t_in, 0.5, {})]

    def draw(self, c, res, t):
        u = ease_in_out(ramp(t, self.t_in, self.dur))
        if u <= 0:
            return
        x1 = self.x0 + self.length * u
        y0, y1 = self.yc - self.h / 2, self.yc + self.h / 2
        p = skia.Path(); p.moveTo(self.x0, y0); p.lineTo(x1, y0)
        n = 8
        for i in range(n + 1):
            p.lineTo(x1 + (16 if i % 2 else 0), y0 + self.h * i / n)
        p.lineTo(self.x0, y1); p.close()
        c.save(); c.translate(24, 40)
        c.drawPath(p, paint((0, 0, 0), 0.5, blur=26))
        c.restore()
        c.drawPath(p, paint(THERM))
        c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True)
        g = skia.GradientShader.MakeLinear([skia.Point(0, y0), skia.Point(0, y1)],
                                           [skia.Color(0, 0, 0, 40), skia.Color(0, 0, 0, 0), skia.Color(0, 0, 0, 0), skia.Color(0, 0, 0, 46)],
                                           [0.0, 0.18, 0.8, 1.0])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g)
        c.drawRect(skia.Rect.MakeLTRB(self.x0, y0, x1 + 20, y1), gp)
        pe = paint((150, 150, 156), 0.55, stroke=8); pe.setPathEffect(skia.DashPathEffect.Make([30, 26], 0))
        for fy in (0.32, 0.5, 0.68):
            c.drawLine(self.x0 + 120, y0 + self.h * fy, x1 - 60, y0 + self.h * fy, pe)
        c.restore()


# ------------------------------------------------------------------ cluster E: the payment speaker
class Soundbox(Item):
    """A payment speaker on the counter, seen from above: a dark rounded box, a round grille of holes, a status
    light and a small display. At t_on it powers up: the display lights (₹ ✓), the light turns green, and three sound
    rings spread from the grille (it chimes)."""
    z = 32

    def __init__(self, res, cx, cy, s, t_on):
        super().__init__(-3.0, None, None, True)
        self.cx, self.cy, self.s, self.t_on = cx, cy, s, t_on
        self.rect = skia.Rect.MakeLTRB(cx - s / 2, cy - s / 2, cx + s / 2, cy + s / 2)
        self.holes = []
        R = s * 0.30
        gy = cy - s * 0.10
        for ring in range(7):
            rr = R * ring / 6.5
            n = 1 if ring == 0 else 6 * ring
            for k in range(n):
                ang = 2 * math.pi * k / n + ring * 0.3
                self.holes.append((cx + rr * math.cos(ang), gy + rr * math.sin(ang)))
        self.gy, self.R = gy, R

    def bounds(self, res):
        return self.rect.makeOutset(1200, 1200)

    def cues(self):
        return [("shimmer", self.t_on, 0.55, {}), ("click", self.t_on - 0.05, 0.4, {})]

    def draw(self, c, res, t):
        r0, s = self.rect, self.s
        body = skia.RRect.MakeRectXY(r0, s * 0.16, s * 0.16)
        shadow_rr(c, body, 0.65, dx=44, dy=70, blur=55)
        g = skia.GradientShader.MakeRadial(skia.Point(r0.centerX() - s * 0.2, r0.top() + s * 0.2), s * 1.1,
                                           [skia.Color(66, 68, 76), skia.Color(30, 31, 36)], [0.0, 1.0])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g)
        c.drawRRect(body, gp)
        c.drawRRect(body, paint((96, 98, 106), 0.7, stroke=6))
        c.drawCircle(self.cx, self.gy, self.R * 1.12, paint((18, 18, 22)))
        c.drawCircle(self.cx, self.gy, self.R * 1.12, paint((90, 92, 100), 0.6, stroke=5))
        for hx, hy in self.holes:
            c.drawCircle(hx, hy, s * 0.014, paint((4, 4, 6)))
        on = ramp(t, self.t_on, 0.15)
        # status light
        c.drawCircle(r0.right() - s * 0.13, r0.top() + s * 0.12, s * 0.03, paint(lerp((60, 30, 30), (90, 255, 140), on)))
        if on > 0:
            c.drawCircle(r0.right() - s * 0.13, r0.top() + s * 0.12, s * 0.08, paint((90, 255, 140), 0.35 * on, blur=20))
        # display
        dr = skia.Rect.MakeLTRB(r0.left() + s * 0.18, r0.bottom() - s * 0.25, r0.right() - s * 0.18, r0.bottom() - s * 0.08)
        c.drawRRect(skia.RRect.MakeRectXY(dr, 18, 18), paint(lerp((14, 18, 16), (160, 220, 120), on)))
        if on > 0:
            c.drawRRect(skia.RRect.MakeRectXY(dr.makeOutset(20, 20), 30, 30), paint((160, 220, 120), 0.25 * on, blur=30))
            ds = dr.height() * 0.62
            dtext(c, res, "₹  PAID", dr.centerX(), dr.centerY() + cap_h(res, "dot", ds) / 2, ds, "dot", paint((24, 44, 20), on), 0.05)
        # sound rings
        for k in range(3):
            tk = self.t_on + 0.1 + k * 0.25
            if tk <= t < tk + 1.1:
                u = (t - tk) / 1.1
                rad = self.R * 1.2 + s * 0.9 * ease_out_cubic(u)
                c.drawCircle(self.cx, self.gy, rad, paint(CREAM, 0.55 * (1 - u), stroke=18))


# ------------------------------------------------------------------ the film
def build_film(doc):
    T = Timing(doc, adj={(9, "insurance"): 0.35})              # Whisper heard it 0.35 s early (comma pause before it)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    BOARD.make()                                                   # assets/prep/counter.png (once)
    look = dict(LOOKS["charcoal"], board="counter.png", bg=BG, grade=(1.03, 1.0, 0.96), dim=DIM, glow=0.22, vignette=0.62,
                grain=0.022, curve=0.22)
    film = Film(dur, fps=30, look=look)
    kit.use_look("charcoal")
    kit._cur.update(ink=CREAM, mute=MUTE, accent=MARI, good=MARI, bad=VERM, on_accent=NAVY, dim=DIM)
    film.fade_in, film.fade_out = 0.0, 0.0                         # the last frame IS the first frame: no dip to black
    film.room_tone = [[0, dur]]
    add, cue = film.add, film.cue
    cam = Cam(film, "short")
    res = doc.res()
    add(CaptionBand(film))
    SAFE_W, SAFE_H = cam.F["safe_w"], cam.F["safe_h"]

    def tw(text, size, font="khandb", track=0.02):
        return text_width(res, text, size, font, track)

    def blk(t, x, y0, y1, k=1.0, rot=0.0, strength=0.3, light=None, w=CW + 400, zmax=0.95, radius=None, ax=None):
        """Frame the block y0..y1 (width w, centred on x) in the safe box (zoom capped at zmax, times k)."""
        z = min(zmax, cam.fit(w, y1 - y0, 0.95)) * k
        cy = (y0 + y1) / 2
        cam(t, x, cy, z, rot, radius=radius or 0.45 * FH / z, strength=strength, light=light or (x, cy),
            at=SAFE_H / 2, ax=SAFE_W / 2 if ax is None else ax)
        return z

    def hold(t):
        """Repeat the latest camera and spotlight key at t (a dead hold before a move)."""
        ck = max(film.cam_keys, key=lambda k: k[0]); film.cam(t, *ck[1:])
        fk = max(film.focus_keys, key=lambda k: k[0]); film.focus(t, *fk[1:])

    def pt(text, x, y, size, t=-3.0, rgb=CREAM, **k):
        return add(Paint(text, x, y, size, t, rgb=rgb, **k))

    def small(text, x, y, t=-3.0, size=185, rgb=MUTE, **k):
        return add(Paint(text, x, y, size, t, rgb=rgb, font=k.pop("font", "khandm"), track=k.pop("track", 0.06),
                         max_w=k.pop("max_w", CW), shadow=k.pop("shadow", 0.4), **k))

    # ============================================================ A  HOOK (frame 0): lines 1-2 (and 13)
    A0 = -2900
    sign = add(TinSign(res, XL, A0, 3500, [("UPI IS FREE.", 600, SIGN_INK, None), ("SO WHO PAYS?", 700, SIGN_RED, SIGN_INK)],
                       rot=-0.8))
    A_sign_bot = A0 + sign.h
    # 25.47 BILLION, painted on the wood
    s_num = 1250
    s_bil = 470
    w_num, w_bil = tw(F.TXNS_TXT, s_num, "khandb", 0.0), tw("BILLION", s_bil, "khandb", 0.04)
    k = min(1.0, 3350 / (w_num + 90 + w_bil))
    s_num, s_bil = s_num * k, s_bil * k
    w_num, w_bil = w_num * k, w_bil * k
    y_num = A_sign_bot + 330 + cap_h(res, "khandb", s_num)
    x_num0 = XL - (w_num + 90 + w_bil) / 2
    t_free = W(1, "free") - 0.05
    t_use = W(13, "use") - 0.05
    pt(F.TXNS_TXT, x_num0, y_num, s_num, -3.0, align="left", track=0.0, shadow=0.6)
    pt("BILLION", x_num0 + w_num + 90, y_num, s_bil, -3.0, align="left", track=0.04, shadow=0.6)
    y_l2 = y_num + 170 + cap_h(res, "khand", 270)
    pt("PAYMENTS ON UPI IN " + F.VOLUME_DATE_TXT, XL, y_l2, 270, -3.0, font="khand", track=0.05, max_w=3350, shadow=0.5)
    # FEE TO USE ₹0
    s_fee, s_zero = 360, 760
    w_fee, w_zero = tw("FEE TO USE", s_fee, "khandb", 0.05), tw(F.UPI_FEE_TXT, s_zero, "khandb", 0.0)
    y_fee = y_l2 + 300 + cap_h(res, "khandb", s_zero)
    x_fee0 = XL - (w_fee + 120 + w_zero) / 2
    pt("FEE TO USE", x_fee0, y_fee, s_fee, -3.0, align="left", track=0.05, shadow=0.55)
    pt(F.UPI_FEE_TXT, x_fee0 + w_fee + 120, y_fee, s_zero, -3.0, rgb=MARI, align="left", track=0.0, shadow=0.6,
       pulses=(t_free, t_use))
    add(Flash(x_fee0 + w_fee + 120 + w_zero / 2, y_fee - s_zero * 0.35, 900, t_free, a=0.22))
    add(Flash(x_fee0 + w_fee + 120 + w_zero / 2, y_fee - s_zero * 0.35, 900, t_use, a=0.22))
    y_src = y_fee + 230 + cap_h(res, "khandm", 180)
    small("SOURCE: NPCI MONTHLY UPI DATA, " + F.VOLUME_DATE_TXT, XL, y_src, -3.0, size=180)
    A1 = y_src + 420                                               # room under the source line for line 13's chit
    add(Glow(XL, (A0 + A1) / 2, 3800, a=0.07))

    def a_key(t, k=1.0, rot=-0.3, strength=0.3):
        return blk(t, XL, A0 - 120, A1 + 60, k=k, rot=rot, zmax=0.95, strength=strength, light=(XL, (A0 + A1) / 2 - 300),
                   w=3620)

    zA = a_key(0.0)
    a_key(W(1, "billion"), k=1.012, rot=-0.2)
    a_key(t_free, k=1.025, rot=-0.1)
    # line 2: push in on SO WHO PAYS? and ring it
    x0b, y0b, x1b, y1b = sign.line_box(1, res)
    t_who = W(2, "who") - 0.1
    s_cy = A0 + sign.h / 2
    cam(L(2) + 0.3, XL, s_cy, 0.9, 0.2, radius=1800, strength=0.42, light=(XL, (y0b + y1b) / 2), at=0.2)
    cam(E(2) + 0.05, XL, s_cy, 0.912, 0.35, radius=1800, strength=0.42, light=(XL, (y0b + y1b) / 2), at=0.2)
    add(PenMark("ellipse", XL, (y0b + y1b) / 2 + 20, (x1b - x0b) * 1.05, (y1b - y0b) * 1.7, t_in=t_who, dur=0.55, width=26,
                rgb=SIGN_INK, z=40, seed=4, t_out=L(4)))              # gone long before the loop returns here
    hold(E(2) + 0.15)

    # ============================================================ B  HOW IT WORKS: line 3
    B0 = A1 + 1100
    yb = B0 + cap_h(res, "khandb", 300)
    t3 = L(3)
    pt("UPI  ·  INDIA'S INSTANT PAYMENT SYSTEM", XL, yb, 300, t3 - 0.25, wipe=0.5, max_w=3300, track=0.04)
    qr_w = 1900
    q_top = yb + 330
    qr = add(QRCard(res, XL, q_top, qr_w, W(3, "Scan") - 0.05))
    add(Tape(XL - qr_w / 2 + 50, q_top + 20, 560, 180, -38))
    add(Tape(XL + qr_w / 2 - 50, q_top + 20, 560, 180, 38))
    qr_bot = qr.rect.bottom()
    t_moves = W(3, "moves") - 0.1
    ch_w, ch_h = 1150, 600
    y_row = qr_bot + 260 + ch_h / 2
    add(Chit(res, XL - 1150, y_row, ch_w, ch_h, t_moves - 0.45, [("YOUR BANK", 300, None)], rot=-2.5))
    add(Chit(res, XL + 1150, y_row, ch_w, ch_h, W(3, "bank", 1) - 0.15, [("SHOP'S BANK", 300, None)], rot=2.0))
    arr = add(InkArrow((XL - 430, y_row - 40), (XL + 370, y_row - 40), t_moves - 0.05, dur=0.45, bend=-260, rgb=MARI,
                       width=34))
    add(Coin(arr, t_moves + 0.05, dur=0.75, r=140, t_in=t_moves - 0.35))
    y_sec = y_row + ch_h / 2 + 200 + cap_h(res, "khandb", 270)
    pt("IN SECONDS", XL, y_sec, 270, W(3, "bank", 1) + 0.05, rgb=MARI, wipe=0.4, track=0.06)
    B1 = y_sec + 150
    add(Glow(XL, (B0 + B1) / 2, 3600, a=0.06))
    # camera: tilt down to the card; scan; follow the coin to the shop's bank
    blk(L(3) + 0.3, XL, B0 - 150, B1 + 80, k=0.99, rot=0.3, light=(XL, q_top + 1200))
    blk(W(3, "money"), XL, B0 - 150, B1 + 80, k=1.015, rot=0.2, light=(XL, y_row - 600))
    blk(E(3) + 0.1, XL, B0 - 150, B1 + 80, k=1.03, rot=0.1, light=(XL + 300, y_row - 300))
    add(Veil(film, XL - 2300, A0 - 600, XL + 2300, A1 + 300, L(3) + 0.05, t_out=None))   # lifted for line 10 below

    # ============================================================ C  A SHOP'S FEE ON A ₹1,000 SALE: lines 4-5
    C0 = B1 + 1100
    yc = C0 + cap_h(res, "khandb", 320)
    t4 = L(4)
    pt("A SHOP'S FEE ON A " + F.SALE_TXT + " SALE", XL, yc, 320, t4 - 0.3, wipe=0.5, max_w=3150, track=0.04)
    t_pct = W(4, "zero") - 0.12
    t_nine = W(4, "percent") + 0.15
    mx = XL - 880
    m_w, m_h = 1350, 1950
    slip_w = 1100
    s_row = fit(res, "SALE " + F.SALE_TXT, slip_w - 200, "dot", 0.02)
    s_big = fit(res, "MAX " + F.DEBIT_PCT_TXT, slip_w - 160, "dot", 0.02)
    rows, yr = [], 120
    def row(text, size, step, rgb=THERM_INK, gap=70):
        nonlocal yr
        yr += cap_h(res, "dot", size) if text != "---" else 30
        rows.append((text, size, "dot", rgb, yr, step))
        yr += gap
    row("DEBIT CARD", s_row, 0, gap=90)
    row("SALE " + F.SALE_TXT, s_row, 0, gap=90)
    row("---", 0, 0, gap=110)
    L0 = yr + 60
    row("SHOP'S FEE", s_row * 0.9, 1, gap=150)
    row("MAX " + F.DEBIT_PCT_TXT, s_big, 1, rgb=(20, 20, 26), gap=150)
    L1 = yr + 60
    row("= " + F.DEBIT_FEE_TXT, s_big, 2, rgb=(20, 20, 26), gap=100)
    L2 = yr + 170
    slip_top_final = yc + 330
    y_mouth = slip_top_final + L2
    machine = add(CardMachine(mx, y_mouth - 60, m_w, m_h, t4 + 0.05))
    add(Slip(mx, y_mouth, slip_w, [(t4 + 0.25, L0), (t_pct, L1), (t_nine, L2)], rows))
    # the vermilion pen ring round MAX 0.9% (on the slip after the last feed)
    y_pct = slip_top_final + rows[4][4]
    add(PenMark("ellipse", mx, y_pct - cap_h(res, "dot", s_big) * 0.5, slip_w * 0.88, s_big * 1.2, t_in=t_nine + 0.4, dur=0.5,
                width=22,
                rgb=VERM, z=40, seed=7))
    # the phone (line 5)
    t5 = L(5)
    t_zero = W(5, "zero") - 0.08
    t_2020 = W(5, "twenty") - 0.08
    px, pw_, ph_ = XL + 930, 1300, 2650
    p_top = yc + 330
    phone = add(Phone(px, p_top, pw_, ph_, t5 + 0.05))
    scr = phone.screen
    sx = scr.centerX()
    y = scr.top() + 330
    pt("UPI PAYMENT", sx, y, 190, t5 + 0.15, rgb=MUTE, font="khandm", track=0.12, shadow=0, z=64)
    y += 110 + cap_h(res, "khandb", 330)
    pt(F.SALE_TXT, sx, y, 330, t5 + 0.2, rgb=CREAM, shadow=0, z=64, land=True)
    y += 60 + cap_h(res, "khandm", 170)
    pt("PAID TO THE SHOP", sx, y, 170, t5 + 0.25, rgb=MUTE, font="khandm", track=0.08, shadow=0, z=64)
    y += 200
    add_line = y
    y += 140 + cap_h(res, "khandm", 200)
    pt("SHOP'S FEE", sx, y, 200, t5 + 0.3, rgb=MUTE, font="khandm", track=0.1, shadow=0, z=64)
    y += 120 + cap_h(res, "khandb", 900)
    y_zero = y
    pt(F.UPI_FEE_TXT, sx, y, 900, t_zero, rgb=MARI, shadow=0, z=64, land=True, hit=0.35)
    add(Flash(sx, y - 320, 900, t_zero, a=0.25))
    y += 220 + cap_h(res, "khandb", 230)
    pt("ZERO FEE BY LAW", sx, y, 230, W(5, "law") - 0.1, rgb=CREAM, shadow=0, z=64, track=0.05, max_w=pw_ - 200)
    y += 90 + cap_h(res, "khandb", 280)
    pt(F.SINCE_TXT, sx, y, 280, t_2020, rgb=MARI, shadow=0, z=64, land=True, track=0.05, max_w=pw_ - 200)

    class _Rule(Item):
        z = 63

        def draw(self, c, res_, t):
            a = ramp(t, t5 + 0.28, 0.3)
            if a > 0:
                c.drawLine(scr.left() + 120, add_line, scr.right() - 120, add_line, paint((70, 90, 130), a, stroke=5))

        def bounds(self, res_):
            return scr.makeOutset(200, 200)
    add(_Rule(t5, None, None, False))
    C1 = max(y_mouth - 60 + m_h, p_top + ph_) + 120
    add(Glow(XL, (C0 + C1) / 2, 3600, a=0.06))
    # camera: down to the slip, push on 0.9%, across to the phone
    blk(L(4) + 0.3, XL, C0 - 150, y_mouth + 500, k=0.97, rot=-0.3, light=(mx, slip_top_final + 600))
    cam(t_pct + 0.3, mx + 120, slip_top_final + 40, 1.3, -0.2, radius=1500, strength=0.45, light=(mx, y_pct), at=0.03)
    cam(E(4) + 0.05, mx + 120, slip_top_final + 50, 1.33, -0.1, radius=1500, strength=0.45, light=(mx, y_pct), at=0.03)
    blk(L(5) + 0.35, XL, p_top - 60, C1, k=0.99, rot=0.2, light=(px, p_top + ph_ * 0.5), strength=0.34)
    blk(t_zero + 0.25, XL, p_top - 60, C1, k=1.01, rot=0.3, light=(px, y_zero - 300), strength=0.42, radius=2000)
    blk(E(5) + 0.05, XL, p_top - 60, C1, k=1.02, rot=0.4, light=(px, y_zero), strength=0.42, radius=2000)
    hold(E(5) + 0.12)
    add(Veil(film, XL - 2300, B0 - 400, XL + 2300, B1 + 300, L(4) + 0.05, t_out=None))

    # ============================================================ D  WHO COVERS THE BILL?: lines 6-7
    D0 = C0 - 300
    yd = D0 + cap_h(res, "khandb", 420)
    t6 = L(6)
    pt("WHO COVERS THE BILL?", XR, yd, 420, t6 - 0.1, wipe=0.5, max_w=3300, track=0.04)
    roll_r = 290
    xl_ = XR - 1700                                                # the cluster's left edge (labels, figures)
    rx = xl_ + roll_r
    VIS1 = 2950                                                    # visible strip past the roll's edge = the amount
    VIS2 = VIS1 / F.RATIO                                          # the same scale: 13.3 times shorter
    strip_h = 420
    s_big, s_b1, s_b2 = 1150, 430, 320

    def amount_row(y_label, label, t_label, t_strip, strip_dur, vis, num_txt, rgb, t_num, q_from, right1, right2, t_r2,
                   r2_font="khandb", r2_rgb=CREAM):
        """label, a till roll with its strip (vis = the amount), then the figure with two words beside it."""
        pt(label, xl_, y_label, 260, t_label, font="khand", align="left", track=0.05, max_w=3350)
        ys = y_label + 150 + roll_r
        add(Strip(rx, ys, vis + roll_r, strip_h, t_strip, dur=strip_dur))
        add(TillRoll(rx, ys, roll_r, t_label))
        yv = ys + roll_r + 170 + cap_h(res, "khandb", s_big)
        pt(num_txt, xl_, yv, s_big, t_num, rgb=rgb, align="left", land=True, hit=0.4, q_from=q_from, track=0.0)
        xr_ = xl_ + tw(num_txt, s_big, "khandb", 0.0) + 110
        y_top = yv - cap_h(res, "khandb", s_big)
        pt(right1, xr_, y_top + cap_h(res, "khandb", s_b1), s_b1, q_from, rgb=rgb, align="left", track=0.04)
        pt(right2, xr_, yv, s_b2, t_r2, rgb=r2_rgb, font=r2_font, align="left", track=0.05)
        return ys, yv

    # row 1: the cost
    t200 = W(6, "two hundred") - 0.06
    y1l = yd + 360 + cap_h(res, "khand", 260)
    ys1, yv1 = amount_row(y1l, "COST TO RUN UPI, A YEAR (EST.)", t6 + 0.1, W(6, "estimated") - 0.3,
                          t200 - (W(6, "estimated") - 0.3), VIS1, "₹200", VERM, t200, t6 + 0.35, "BILLION", "A YEAR",
                          W(6, "year") - 0.1)
    yv1s = yv1 + 130 + cap_h(res, "khandm", 180)
    small("= " + F.COST_CR_TXT + "  ·  INDUSTRY ESTIMATE CITED BY NPCI, " + F.FAQ_DATE_TXT, xl_, yv1s, t200 + 0.25,
          size=180, align="left", max_w=3400)
    # row 2: the government's incentive (same scale)
    t7 = L(7)
    t15 = W(7, "Fifteen") - 0.06
    y2l = yv1s + 400 + cap_h(res, "khand", 260)
    ys2, yv2 = amount_row(y2l, "GOVT INCENTIVE TO BANKS, " + F.FY_TXT, t7 + 0.1, t15 - 0.25, 0.25, VIS2, "₹15", MARI, t15,
                          t7 + 0.4, "BILLION", "= " + F.INC_CR_TXT, t15 + 0.2, r2_font="khand", r2_rgb=MUTE)
    yv2s = yv2 + 130 + cap_h(res, "khandm", 180)
    small("PIB, " + F.PIB_DATE_TXT + "  ·  THE TWO STRIPS ARE TO SCALE", xl_, yv2s, t15 + 0.3, size=180, align="left",
          max_w=3400)
    D1 = yv2s + 150
    add(Glow(XR, (D0 + D1) / 2, 3800, a=0.06))
    # camera: whip right to the rolls, ride the long strip out, then the whole bill
    blk(L(6) + 0.45, XR, D0 - 150, yv1s + 250, k=0.97, rot=0.4, light=(XR, ys1))
    blk(t200 + 0.25, XR, D0 - 150, yv1s + 250, k=1.0, rot=0.2, light=(XR - 300, yv1 - 300))
    blk(E(6) + 0.05, XR, D0 - 150, yv1s + 250, k=1.01, rot=0.1, light=(XR - 300, yv1 - 300))
    blk(L(7) + 0.35, XR, D0 - 150, D1 + 60, k=0.98, rot=-0.2, light=(XR, (ys1 + ys2) / 2), strength=0.28)
    blk(t15 + 0.3, XR, D0 - 150, D1 + 60, k=1.0, rot=-0.3, light=(XR - 500, ys2 + 300), strength=0.36)
    blk(E(7) + 0.05, XR, D0 - 150, D1 + 60, k=1.01, rot=-0.4, light=(XR - 500, ys2 + 300), strength=0.36)
    hold(E(7) + 0.12)

    # ============================================================ E  THE APPS: lines 8-9
    t8 = L(8)
    s_t1, s_t2, s_t3 = 600, 270, 330
    chit_w, chit_h, sb_s = 1700, 760, 1450
    e_h = (cap_h(res, "khandb", s_t1) + 130 + cap_h(res, "khand", s_t2) + 170 + cap_h(res, "khand", s_t3) + 300
           + max(chit_h * 2 + 180, sb_s + 160 + 620) + 220 + cap_h(res, "khandm", 160) + 100)
    E1 = D0 - 1500
    E0 = E1 - e_h
    y = E0 + cap_h(res, "khandb", s_t1)
    pt("PAYMENT APPS", XR, y, s_t1, t8 - 0.2, wipe=0.45, max_w=3300, track=0.04)
    y += 130 + cap_h(res, "khand", s_t2)
    pt("E.G. PHONEPE, PAYTM", XR, y, s_t2, t8 + 0.15, rgb=MUTE, font="khand", track=0.08)
    y += 170 + cap_h(res, "khand", s_t3)
    pt("MAKE MONEY FROM:", XR, y, s_t3, W(8, "earn") - 0.1, font="khand", track=0.06, wipe=0.4)
    c_top = y + 300
    t_loans, t_ins, t_spk = W(9, "loans") - 0.12, W(9, "insurance") - 0.12, W(9, "speakers") - 0.12
    lx_ = XR - 840
    add(Chit(res, lx_, c_top + chit_h / 2, chit_w, chit_h, t_loans, [("LOANS", 470, None)], rot=-3.0))
    add(Chit(res, lx_, c_top + chit_h * 1.5 + 180, chit_w, chit_h, t_ins, [("INSURANCE", 470, None)], rot=2.2))
    sbx = XR + 930
    sb_cy = c_top + sb_s / 2
    add(Soundbox(res, sbx, sb_cy, sb_s, t_spk))
    add(Chit(res, sbx - 40, sb_cy + sb_s / 2 + 160 + 310, 1550, 620, W(9, "rented") - 0.1,
             [("SPEAKER RENT,", 240, None), ("PAID BY SHOPS", 240, None)], rot=-2.0))
    y_esrc = E1 - 100
    small("SOURCES: PHONEPE DRHP (MAR 2026)  ·  PAYTM Q2 FY27 RESULTS (27 OCT 2026)", XR, y_esrc, t8 + 0.4, size=165,
          max_w=3400)
    add(Glow(XR, (E0 + E1) / 2, 3800, a=0.06))
    add(Veil(film, XR - 2300, D0 - 300, XR + 2300, D1 + 300, L(8) + 0.05, t_out=None))
    blk(L(8) + 0.3, XR, E0 - 150, E1 + 80, k=0.98, rot=0.3, light=(XR, E0 + 900), strength=0.3)
    blk(t_loans + 0.2, XR, E0 - 150, E1 + 80, k=0.995, rot=0.2, light=(XR - 300, c_top + 500), strength=0.3)
    blk(t_spk + 0.15, XR, E0 - 150, E1 + 80, k=1.005, rot=0.1, light=(sbx - 200, sb_cy), strength=0.3)
    blk(E(9) + 0.05, XR, E0 - 150, E1 + 80, k=1.015, rot=0.0, light=(sbx - 200, sb_cy + 200), strength=0.3)

    # ============================================================ F  THE PRINTED CARD: lines 10-12
    F0 = A0 + 150
    fw = 3300
    fx0, fx1 = XR - fw / 2, XR + fw / 2
    t10 = L(10)
    t_04 = W(11, "zero") - 0.1
    t_2k = W(11, "two thousand") - 0.1
    t_shop = W(12, "shop") - 0.1
    t_hold = W(12, "hold") - 0.1
    yf = F0 + 280 + cap_h(res, "khandm", 210)
    y_rule = yf + 150
    y_fee4 = y_rule + 220 + cap_h(res, "khandb", 1150)
    y_above = y_fee4 + 230 + cap_h(res, "khandb", 290)
    y_shop = y_above + 330 + cap_h(res, "khandb", 400)
    y_cap = y_shop + 260 + cap_h(res, "khandm", 185)
    y_cap2 = y_cap + 80 + cap_h(res, "khandm", 185)
    F1 = y_cap2 + 560
    card_in = t10 + 0.3
    add(Card(fx0, F0, fx1, F1, card_in, rot=0.0, rule=(y_rule, INK, 6)))
    add(Tape(fx0 + 60, F0 + 40, 560, 170, -36, t_in=card_in + 0.15))
    add(Tape(fx1 - 60, F0 + 40, 560, 170, 36, t_in=card_in + 0.15))
    pt("ANNOUNCED BY NPCI, " + F.FAQ_DATE_TXT, XR, yf, 210, card_in + 0.1, rgb=INK_M, font="khandm", track=0.1, shadow=0,
       z=62, max_w=fw - 300)
    pt(F.NEW_MDR_TXT + " FEE", XR, y_fee4, 1150, t_04, rgb=INK_RED, shadow=0, z=62, land=True, hit=0.4, max_w=fw - 300)
    pt("ON PAYMENTS TO SHOPS ABOVE " + F.FLOOR_TXT, XR, y_above, 290, t_2k, rgb=INK, shadow=0, z=62, land=True,
       max_w=fw - 300, track=0.04)
    pt("THE SHOP PAYS  ·  YOU DON'T", XR, y_shop, 400, t_shop, rgb=INK, shadow=0, z=62, land=True, max_w=fw - 300,
       track=0.04)
    pt("CAPPED AT " + F.CAP_TXT + " A PAYMENT", XR, y_cap, 185, t_shop + 0.35, rgb=INK_M, font="khandm", shadow=0, z=62,
       track=0.08, max_w=fw - 300)
    pt("UP TO " + F.FLOOR_TXT + " (OVER " + F.SMALL_TXT + " OF SHOP PAYMENTS): NO FEE", XR, y_cap2, 185, t_shop + 0.45,
       rgb=INK_M, font="khandm", shadow=0, z=62, track=0.06, max_w=fw - 300)
    st_cy = F1 + 120
    add(Sticker(res, XR + 120, st_cy, 2600, 800, t_hold, [("ON HOLD", 470, "khandb"),
                                                           ("AS OF " + F.STATUS_DATE_TXT + "  ·  START DEFERRED, NO NEW DATE", 185, "khand")],
                rot=-4.0))
    F2 = st_cy + 520                                               # the sticker hangs over the card's bottom edge
    add(Glow(XR, (F0 + F2) / 2, 3800, a=0.06))
    # line 10: rise over the whole counter, then drop onto the card
    for v in [it for it in film.items if isinstance(it, Veil)]:
        v.t_out = t10 - 0.35
    bx0, bx1 = XL - 1950, XR + 1950
    by0, by1 = A0 - 300, max(C1, D1) + 200
    zw = 0.93 * min(SAFE_W * kit.FW / (bx1 - bx0), SAFE_H * FH / (by1 - by0))
    cam(t10 + 0.35, 0, (by0 + by1) / 2, zw, 0.0, radius=(by1 - by0) * 0.6, strength=0.15, light=(0, (by0 + by1) / 2),
        at=SAFE_H / 2, ax=SAFE_W / 2)
    cam(t10 + 0.8, 200, (by0 + by1) / 2 - 300, zw * 1.03, 0.0, radius=(by1 - by0) * 0.6, strength=0.15,
        light=(XR, F0 + 1500), at=SAFE_H / 2, ax=SAFE_W / 2)
    blk(L(11) + 0.2, XR, F0 - 150, F2 + 60, k=0.97, rot=0.3, light=(XR, y_fee4 - 300), strength=0.32)
    blk(t_04 + 0.3, XR, F0 - 150, F2 + 60, k=0.99, rot=0.2, light=(XR, y_fee4 - 300), strength=0.4)
    blk(t_2k + 0.25, XR, F0 - 150, F2 + 60, k=1.0, rot=0.1, light=(XR, y_above - 200), strength=0.4)
    blk(t_shop + 0.2, XR, F0 - 150, F2 + 60, k=1.01, rot=-0.1, light=(XR, y_shop - 200), strength=0.4)
    blk(t_hold + 0.2, XR, F0 - 150, F2 + 60, k=1.02, rot=-0.3, light=(XR + 100, st_cy - 300), strength=0.34)
    blk(E(12) + 0.05, XR, F0 - 150, F2 + 60, k=1.025, rot=-0.35, light=(XR + 100, st_cy - 300), strength=0.34)
    hold(E(12) + 0.1)
    add(Veil(film, XR - 2300, E0 - 400, XR + 2300, E1 + 300, L(11) + 0.05, t_out=None))

    # ============================================================ back to A: line 13 (the loop)
    t_run = W(13, "run") - 0.08
    a_key(L(13) + 0.55, k=1.0, rot=-0.3)
    a_key(t_run + 0.2, k=1.008, rot=-0.3)
    lift = dur - 0.75
    end_chit = add(Chit(res, XL - 10, y_src + 110, 3480, 600, t_run,
                        [("COST TO RUN: " + F.COST_TXT + " A YEAR (EST.)", 300, INK_RED)], rot=-2.0, lift_at=lift, font="khandb"))
    end_chit.z = 72                                                # over the painted source line, not under it
    a_key(lift, k=1.004, rot=-0.3)
    a_key(dur, k=1.0, rot=-0.3)                                    # == the frame-0 key: the Short loops
    cue("impact", W(1, "billion") - 0.05, 0.3)
    cue("riser", L(10) - 0.4, 0.22, dur=0.8)
    film._zA = zA
    film._timing_report = T.report()
    return film
