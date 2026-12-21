"""114 PAYDAY LOAN APR: WHY A $15 FEE IS 391%.  Vertical Short (1080x1920) on this film's own board, THE TIME-CLOCK
WALL (make_board.py): the steel wall of a factory's clocking-in station, blue-grey hammertone enamel under a cold tube
light, one panel seam with screws down the gap between the columns. On it:

  TIME CARDS     manila card stock; one card = one two-week round of the loan. Printed in sepia (Oswald); the time
                 clock's dot-matrix IMPRINTS on them (Doto, round dots): VIOLET = amounts and days, RED = fees
  RACK POCKETS   black steel card pockets; the fees stack in them one $60 card at a time (to scale: one pocket = $60)
  THE CLOCK      a cream time recorder that punches each new fee
  DYMO TAPE      embossed plastic labels: black (labels), red (rolled over), green (credit union)
  WALL PAINT     stencilled straight on the steel (Saira Stencil One): cream, and red for the APR
  STAMPS         rubber stamps: STILL OWED (red), NO ROLLOVERS (green)

Remake of 069_payday_loans: every figure comes from facts.py (the old spec's constants and asserts, plus checks of every
string shown); script.json fact_notes maps them line by line. Nothing was researched again. Figures appear whole on
their word, or as question marks until spoken; the running fee total steps $60 at a time, one card per beat.

    left column (x = XL, going down)            right column (x = XR, going down)
    A  HOOK (frame 0; lines 1-2, end of 12):    H  THE CHECK (line 12): APR = FEE PER $100 x 365 / DAYS
       the PAYDAY LOAN card (FEE $15) and the   G  CREDIT UNION (lines 10-11): the PALs card, the ROLLOVER
       stencil 391% APR                            pocket stamped NO ROLLOVERS
    C  ONE YEAR (line 3): 26 cards of 15% and   F  PER $100 BORROWED (line 9): 1 loan + 6 renewals = $105
       a sliver, = 391%                         E  THE EXAMPLE (lines 5-8): the clock punches a new fee;
    D  4 OUT OF 5 (line 4): five cards, four       $400 x 15% = $60; seven $60 cards stack past the $400
       taped ROLLED OVER                           loan card; STILL OWED

Camera: A (line 2: light on the card) -> down to C -> D -> right to E (clock, then the stack) -> up to F -> G -> H -> left onto the
frame-0 key of A: the last 0.6 s hold the frame-0 key frame by frame, so the Short loops on the same picture.

World units are 4K px at zoom 1; a vertical frame at zoom z shows 3840/z x 6827/z. Every cluster is framed between
8.5 % and 64.5 % of the height (clear of the player's top icons, the fixed source line at 68.7 % and the caption band)
and between 6 % and 86 % of the width; Band redraws the wall below 65.5 % and above 6.6 %.

Items written here: SteelBoard, Band, Disclaimer, Card (stock, header, rules; drops into place), Letter (stencil /
imprint / print / small / label type: land, punch, fade, question marks, swaps, pulses), Pocket, Dymo, RubberStamp,
TimeClock, DashLine.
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
from engine import (SAMPLING, Board, Film, Item, PenMark, clamp, ease_in_out, ease_out_cubic, paint,  # noqa: E402
                    partial_path, ramp, text_width, tile_image)

# ------------------------------------------------------------------ the look
CREAM = (236, 230, 214)          # stencil paint on the steel
CREAM_M = (168, 178, 186)        # small print on the steel
REDP = (232, 74, 58)             # red stencil paint
SEPIA = (84, 60, 38)             # printed type on the cards
SEPIA_L = (146, 118, 84)         # printed rules
VIOLET = (70, 46, 146)           # time-clock ribbon: amounts, days
REDI = (184, 26, 34)             # time-clock ribbon: fees
GREENI = (18, 98, 56)            # credit-union green ink
TAPES = {"black": (30, 30, 33), "red": (176, 28, 32), "green": (22, 108, 64)}
BG = (14, 17, 20)
DIM = (2, 3, 5)
FONT = {"stencil": "stencil", "imprint": "dotr", "print": "print", "printm": "printm", "small": "small",
        "label": "smallb"}

XL, XR = -2300.0, 2300.0         # column centres
BW = 3400.0                      # cluster width
PAD = 150.0
CW = BW - 2 * PAD                # content width (3100)
GAP = 1150.0                     # between clusters in a column
FH = kit.FORMATS["short"]["fh"]
FW = kit.FW
TOP_F, BOT_F = 0.085, 0.645      # a framed cluster sits between 8.5 % and 64.5 % of the height
LEFT_F, RIGHT_F = 0.06, 0.86     # ... and between 6 % and 86 % of the width


# ------------------------------------------------------------------ helpers
def col(rgb, a=1.0):
    return skia.Color(int(rgb[0]), int(rgb[1]), int(rgb[2]), int(255 * clamp(a)))


def lerp(a, b, u):
    return tuple(int(x + (y - x) * u) for x, y in zip(a, b))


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
    cx = x0
    for i, ch in enumerate(text):
        c.drawString(ch, cx, y, f, p)
        cx += widths[i] + gap
    return total


def pulse_k(pulses, t, dur=0.6, amp=0.07):
    k = 1.0
    for tp in pulses:
        if tp <= t < tp + dur:
            k *= 1 + amp * math.sin(math.pi * (t - tp) / dur)
    return k


def pulse_u(pulses, t, dur=0.6):
    u = 0.0
    for tp in pulses:
        if tp <= t < tp + dur:
            u = max(u, math.sin(math.pi * (t - tp) / dur))
    return u


def load_img(res, key, path, side):
    if key not in res.imgs:
        im = Image.open(path).convert("RGBA")
        if max(im.size) > side:
            im.thumbnail((side, side), Image.LANCZOS)
        arr = np.ascontiguousarray(np.asarray(im))
        res.imgs[key] = skia.Image.fromarray(arr, colorType=skia.ColorType.kRGBA_8888_ColorType).withDefaultMipmaps()
    return res.imgs[key]


def steel_img(res):
    return load_img(res, "steel", res.prep / "steel.png", int(min(2048, max(512, 2048 * res.scale / 0.28))))


def stock_img(res, name):
    return load_img(res, "s_" + name, res.prep / f"{name}.png", int(min(1024, max(384, 1024 * res.scale / 0.28))))


def line_path(pts):
    p = skia.Path()
    p.moveTo(*pts[0])
    for q in pts[1:]:
        p.lineTo(*q)
    return p


# ------------------------------------------------------------------ the board and the frame furniture
class SteelBoard(Board):
    """The hammertone wall: make_board.py's 2048 px tile drawn 4096 world px wide (sharp at 1080 x 1920)."""

    def __init__(self):
        super().__init__("steel.png", tile=4096)

    def draw(self, c, res, t):
        tile_image(c, steel_img(res), res.view, self.tile, clip=False)


class Band(Item):
    """Keeps a band of the frame clean: the plain wall redrawn over the top (top=True: 0..y) or the bottom (y..1)
    of the frame, with a soft edge `soft` (fractions of the height)."""
    z = 95

    def __init__(self, film, y, soft, top):
        super().__init__(-5.0, None, None, False)
        self.board, self.y, self.soft, self.top = film.board, y, soft, top

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, H = size.width(), size.height()
        if self.top:
            y1, y2 = H * self.y, H * (self.y + self.soft)
            band, g0, g1 = skia.Rect.MakeLTRB(0, 0, W, y2), (0, y1), (0, y2)
            cols = [skia.Color(0, 0, 0, 255), skia.Color(0, 0, 0, 0)]
        else:
            y1, y2 = H * (self.y - self.soft), H * self.y
            band, g0, g1 = skia.Rect.MakeLTRB(0, y1, W, H), (0, y1), (0, y2)
            cols = [skia.Color(0, 0, 0, 0), skia.Color(0, 0, 0, 255)]
        m = c.getTotalMatrix()
        c.save(); c.resetMatrix()
        c.saveLayer(band, None)
        c.setMatrix(m)
        tile_image(c, steel_img(res), res.view, self.board.tile, clip=False)
        c.resetMatrix()
        g = skia.GradientShader.MakeLinear([skia.Point(*g0), skia.Point(*g1)], cols)
        mp = skia.Paint(); mp.setShader(g); mp.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(band, mp)
        c.restore(); c.restore()


class Disclaimer(Item):
    """The source and not-advice line, fixed to the frame just above the caption band, all film long."""
    z = 97

    def __init__(self, text, frac_y=0.687, size_frac=0.0165):
        super().__init__(-5.0, None, None, False)
        self.text, self.fy, self.fs = text, frac_y, size_frac

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, H = size.width(), size.height()
        c.save(); c.resetMatrix()
        fs = min(H * self.fs, fit(res, self.text, 0.78 * W, "smallb", 0.05))
        x, y = 0.46 * W, H * self.fy
        dtext(c, res, self.text, x + fs * 0.05, y + fs * 0.07, fs, "smallb", paint((0, 0, 0), 0.85, blur=fs * 0.08), 0.05,
              "center")
        dtext(c, res, self.text, x, y, fs, "smallb", paint(CREAM_M, 0.95), 0.05, "center")
        c.restore()


# ------------------------------------------------------------------ cards, pockets, tape, stamps, the clock
class Card(Item):
    """A card (manila or mint stock) on the wall. t_in > 0: it drops `drop` world px into place, landing at t_in (or,
    drop=0, fades in at t_in). rot = degrees about its centre. rules: [((x0, y0), (x1, y1), width)] printed lines in
    world coordinates of the unrotated card. Letters attached with card=... move and fade with it."""
    z = 20

    def __init__(self, x0, y0, w, h, t_in=-5.0, stock="manila", rot=0.0, drop=0.0, drop_dur=0.24, t_out=None, z=None,
                 rules=(), band=None, band_h=0.0, sound="click", gain=0.3, shadow=0.6, pulses=(), pulse_rgb=REDP):
        super().__init__(-5.0, t_out, z, sound is not None)
        self.x0, self.y0, self.w, self.h = x0, y0, w, h
        self.r = skia.Rect.MakeXYWH(x0, y0, w, h)
        self.t_land, self.stock, self.rot, self.drop, self.drop_dur = t_in, stock, rot, drop, drop_dur
        self.rules, self.band, self.band_h, self.sound, self.gain = list(rules), band, band_h, sound, gain
        self.shadow, self.pulses, self.pulse_rgb = shadow, tuple(pulses), pulse_rgb

    def cx(self):
        return self.x0 + self.w / 2

    def cy(self):
        return self.y0 + self.h / 2

    def alpha(self, t):
        a = self.fade(t)
        if self.t_land > 0:
            if self.drop:
                a *= ramp(t, self.t_land - self.drop_dur - 0.05, 0.06)
            else:
                a *= ramp(t, self.t_land, 0.14)
        return a

    def offset(self, t):
        if self.t_land <= 0 or not self.drop:
            return 0.0
        if t < self.t_land:
            u = clamp((t - (self.t_land - self.drop_dur)) / self.drop_dur)
            return -self.drop * (1 - u * u)                 # falls, accelerating, onto its beat
        u = (t - self.t_land) / 0.16
        return -min(60.0, self.drop * 0.08) * math.sin(math.pi * u) if u < 1 else 0.0   # a small bounce

    def apply(self, c, t):
        dy = self.offset(t)
        if dy:
            c.translate(0, dy)
        if self.rot:
            c.translate(self.cx(), self.cy()); c.rotate(self.rot); c.translate(-self.cx(), -self.cy())

    def cues(self):
        return [(self.sound, self.t_land, self.gain, {})] if (self.t_land > 0 and self.sound) else []

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.y0 - 300 - self.drop, self.x0 + self.w + 300, self.y0 + self.h + 300)

    def draw(self, c, res, t):
        a = self.alpha(t)
        if a <= 0:
            return
        c.save()
        self.apply(c, t)
        r = self.r
        if self.shadow:
            c.drawRect(r.makeOffset(26, 44), paint((0, 0, 0), self.shadow * a, blur=46))
        c.save(); c.clipRect(r, skia.ClipOp.kIntersect, True)
        p = skia.Paint(AntiAlias=True); p.setAlphaf(a)
        tile_image(c, stock_img(res, self.stock), r, 1500, p, clip=False)
        if self.band:
            c.drawRect(skia.Rect.MakeXYWH(r.left(), r.top(), r.width(), self.band_h), paint(self.band, 0.96 * a))
        c.drawRect(r, paint((70, 50, 30), 0.20 * a, stroke=70, blur=40))
        c.restore()
        c.drawRect(r, paint((118, 94, 62), 0.55 * a, stroke=4))
        u = pulse_u(self.pulses, t, 0.7)
        if u > 0:
            c.drawRect(r.makeOutset(10, 10), paint(self.pulse_rgb, 0.85 * u * a, stroke=26, blur=10))
        for (p0, p1, wd) in self.rules:
            c.drawLine(p0[0], p0[1], p1[0], p1[1], paint(SEPIA_L, 0.75 * a, stroke=wd))
        c.restore()


class Letter(Item):
    """Type. style "stencil": paint sprayed through a stencil on the steel (soft overspray); "imprint": the time
    clock's dot-matrix ribbon ink on a card; "print" / "printm": printed type on a card; "small" / "label": small
    print / labels on the steel. mode "land": whole at t_in with a small pop (never a partial or passing number);
    "punch": an imprint struck at t_in; "fade": rises in; "write": revealed left to right over dur. q_from: question
    marks for the digits from q_from until t_in. swap=[(t, text)]: the text is exchanged at t (a blink and a pop,
    no rolling). pulses: a brief swell (and glow, for paint). card: a Card it is printed on (moves, fades with it).
    y is the baseline."""
    z = 60

    def __init__(self, text, x, y, size, t_in=-5.0, style="stencil", rgb=None, font=None, align="left", track=0.0,
                 max_w=None, mode="land", dur=0.4, t_out=None, q_from=None, swap=(), pulses=(), hit=None, sound=None,
                 gain=0.3, alpha=1.0, z=None, card=None):
        if z is None and card is not None:
            z = card.z + 3
        super().__init__(t_in if q_from is None else q_from, t_out, z, True)
        self.text, self.x, self.y, self.size, self.style, self.align = text, x, y, size, style, align
        self.font = font or FONT[style]
        self.rgb = rgb or {"stencil": CREAM, "imprint": VIOLET, "print": SEPIA, "printm": SEPIA, "small": CREAM_M,
                           "label": CREAM}[style]
        self.track, self.max_w, self.mode, self.dur = track, max_w, mode, dur
        self.q_from, self.swap, self.pulses = q_from, sorted(swap), tuple(pulses)
        self.hit, self.sound, self.gain, self.alpha, self.t_land, self.card = hit, sound, gain, alpha, t_in, card

    def cues(self):
        out = []
        if self.t_land > 0:
            if self.hit:
                out.append(("impact", self.t_land, self.hit, {}))
            if self.sound:
                out.append((self.sound, self.t_land, self.gain, {}))
        for ts, _ in self.swap:
            out.append(("tick", ts, 0.3, {}))
        return out

    def text_at(self, t):
        s = self.text
        for ts, txt in self.swap:
            if t >= ts:
                s = txt
        return s

    def _size(self, res, text=None):
        text = text or self.text
        if self.max_w:
            return min(self.size, self.max_w / max(1e-6, tw(res, text, 1000, self.font, self.track)) * 1000)
        return self.size

    def width(self, res, text=None):
        text = text or self.text
        return tw(res, text, self._size(res, text), self.font, self.track)

    def left(self, res, text=None):
        w = self.width(res, text)
        return self.x - w / 2 if self.align == "center" else self.x - w if self.align == "right" else self.x

    def bounds(self, res):
        s = self._size(res)
        w = max(self.width(res, txt) for txt in [self.text] + [x[1] for x in self.swap])
        drop = self.card.drop if self.card is not None else 0
        return skia.Rect.MakeLTRB(self.x - w - 400, self.y - s * 1.4 - 400 - drop, self.x + w + 400, self.y + s * 0.5 + 400)

    def draw(self, c, res, t):
        a = self.alpha * self.fade(t)
        if self.card is not None:
            a *= self.card.alpha(t)
        if a <= 0:
            return
        text = self.text_at(t)
        size = self._size(res, text)
        rgb, k, dy, clipu = self.rgb, 1.0, 0.0, None
        if self.q_from is not None and t < self.t_land:
            text = "".join("?" if ch.isdigit() else ch for ch in text)
            a *= (ramp(t, self.q_from, 0.25) if self.q_from > 0 else 1.0) * 0.55
        elif self.t_land > 0:
            if self.mode in ("land", "punch"):
                if t < self.t_land:
                    return
                a *= ramp(t, self.t_land, 0.04 if self.mode == "punch" else 0.06)
                k = 1 + (0.07 if self.mode == "punch" else 0.10) * (1 - ease_out_cubic(ramp(t, self.t_land, 0.25)))
            elif self.mode == "write":
                u = ramp(t, self.t_land, self.dur)
                if u <= 0:
                    return
                clipu = ease_in_out(u)
            else:
                u = ramp(t, self.t_land, 0.35)
                if u <= 0:
                    return
                a *= u
                dy = (1 - ease_out_cubic(u)) * size * 0.12
        for ts, _ in self.swap:
            if ts - 0.06 <= t < ts:
                a *= 0.25
            elif ts <= t < ts + 0.3:
                k *= 1 + 0.10 * (1 - ease_out_cubic(ramp(t, ts, 0.3)))
        k *= pulse_k(self.pulses, t)
        glow = pulse_u(self.pulses, t)
        w = tw(res, text, size, self.font, self.track)
        x0 = self.x - w / 2 if self.align == "center" else self.x - w if self.align == "right" else self.x
        ch = cap_h(res, self.font, size)
        y = self.y + dy
        c.save()
        if self.card is not None:
            self.card.apply(c, t)
        if k != 1.0:
            cx_, cy_ = x0 + w / 2, y - ch * 0.5
            c.translate(cx_, cy_); c.scale(k, k); c.translate(-cx_, -cy_)
        if clipu is not None:
            c.clipRect(skia.Rect.MakeLTRB(x0 - size * 0.3, y - size * 1.6, x0 - size * 0.1 + (w + size * 0.5) * clipu,
                                          y + size * 0.7))
        f, tr = self.font, self.track
        if self.style == "stencil":
            if glow > 0:
                dtext(c, res, text, x0, y, size, f, paint(rgb, 0.55 * glow * a, blur=size * 0.08), tr)
            dtext(c, res, text, x0 + size * 0.012, y + size * 0.02, size, f, paint((0, 0, 0), 0.55 * a, blur=size * 0.03), tr)
            dtext(c, res, text, x0, y, size, f, paint(rgb, 0.30 * a, blur=size * 0.022), tr)       # overspray
            dtext(c, res, text, x0, y, size, f, paint(rgb, 0.96 * a), tr)
        elif self.style == "imprint":
            if glow > 0:
                dtext(c, res, text, x0, y, size, f, paint(rgb, 0.35 * glow * a, blur=size * 0.06), tr)
            dtext(c, res, text, x0, y, size, f, paint(rgb, 0.30 * a, blur=size * 0.018), tr)      # ink bleed
            dtext(c, res, text, x0, y, size, f, paint(rgb, 0.92 * a), tr)
        elif self.style in ("print", "printm"):
            dtext(c, res, text, x0, y, size, f, paint(rgb, 0.93 * a), tr)
        else:
            dtext(c, res, text, x0 + size * 0.04, y + size * 0.06, size, f, paint((0, 0, 0), 0.8 * a, blur=size * 0.05), tr)
            dtext(c, res, text, x0, y, size, f, paint(rgb, a), tr)
        c.restore()


class Pocket(Item):
    """A black steel card pocket on the wall (drawn in front of the card that sits in it)."""
    z = 30

    def __init__(self, x0, y0, x1, y1, t_in=-5.0, t_out=None, z=None, alpha=1.0, flashes=(), flash_rgb=REDP):
        super().__init__(t_in, t_out, z, False)
        self.r = skia.Rect.MakeLTRB(x0, y0, x1, y1)
        self.alpha, self.flashes, self.flash_rgb = alpha, tuple(flashes), flash_rgb

    def bounds(self, res):
        return self.r.makeOutset(200, 200)

    def draw(self, c, res, t):
        a = self.alpha * self.fade(t) * (ramp(t, self.t_in, 0.2) if self.t_in > 0 else 1.0)
        if a <= 0:
            return
        r = self.r
        c.drawRect(r.makeOffset(10, 34), paint((0, 0, 0), 0.6 * a, blur=34))
        g = skia.GradientShader.MakeLinear([skia.Point(0, r.top()), skia.Point(0, r.bottom())],
                                           [col((58, 64, 70), a), col((30, 34, 38), a), col((20, 22, 25), a)],
                                           [0.0, 0.25, 1.0])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g)
        rr = skia.RRect.MakeRectXY(r, 18, 18)
        c.drawRRect(rr, gp)
        c.drawLine(r.left() + 16, r.top() + 9, r.right() - 16, r.top() + 9, paint((168, 176, 182), 0.85 * a, stroke=10))
        c.drawLine(r.left() + 16, r.top() + 24, r.right() - 16, r.top() + 24, paint((6, 7, 8), 0.6 * a, stroke=8))
        for xx in (r.left() + 56, r.right() - 56):
            yy = r.top() + r.height() * 0.58
            c.drawCircle(xx, yy, 17, paint((120, 126, 130), a))
            c.drawCircle(xx - 5, yy - 5, 6, paint((210, 214, 216), 0.8 * a))
        c.drawRRect(rr, paint((8, 9, 10), 0.7 * a, stroke=6))
        u = pulse_u(self.flashes, t, 0.6)
        if u > 0:
            c.drawRRect(rr, paint(self.flash_rgb, 0.7 * u * a, stroke=22, blur=14))


class Dymo(Item):
    """An embossed plastic label strip (Dymo tape): raised white letters on coloured tape. Slaps on at t_in."""
    z = 50

    def __init__(self, text, x, y, size, t_in=-5.0, tape="black", rot=0.0, align="center", t_out=None, sound="pop",
                 z=None, card=None, track=0.12, gain=0.5):
        if z is None and card is not None:
            z = card.z + 6
        super().__init__(t_in, t_out, z, sound is not None)
        self.text, self.x, self.y, self.size, self.tape, self.rot, self.align = text, x, y, size, tape, rot, align
        self.sound, self.card, self.track, self.t_land, self.gain = sound, card, track, t_in, gain

    def geom(self, res):
        w = tw(res, self.text, self.size, "smallb", self.track)
        pad = 0.5 * self.size
        x0 = self.x - w / 2 if self.align == "center" else self.x - w if self.align == "right" else self.x
        th = 1.5 * self.size
        return x0, w, pad, th

    def cues(self):
        return [(self.sound, self.t_land, self.gain, {})] if (self.t_land > 0 and self.sound) else []

    def bounds(self, res):
        x0, w, pad, th = self.geom(res)
        return skia.Rect.MakeLTRB(x0 - pad - 300, self.y - th - 300, x0 + w + pad + 300, self.y + th + 300)

    def draw(self, c, res, t):
        a = self.fade(t)
        if self.card is not None:
            a *= self.card.alpha(t)
        s = 1.0
        if self.t_land > 0:
            u = ramp(t, self.t_land, 0.16)
            if u <= 0:
                return
            a *= min(1.0, u * 4)
            s = 1.14 - 0.14 * ease_out_cubic(u)
        if a <= 0:
            return
        x0, w, pad, th = self.geom(res)
        sz = self.size
        tape = TAPES[self.tape]
        c.save()
        if self.card is not None:
            self.card.apply(c, t)
        cx_, cy_ = x0 + w / 2, self.y
        c.translate(cx_, cy_); c.rotate(self.rot); c.scale(s, s); c.translate(-cx_, -cy_)
        r = skia.Rect.MakeLTRB(x0 - pad, self.y - th / 2, x0 + w + pad, self.y + th / 2)
        c.drawRect(r.makeOffset(sz * 0.05, sz * 0.09), paint((0, 0, 0), 0.6 * a, blur=sz * 0.08))
        g = skia.GradientShader.MakeLinear([skia.Point(0, r.top()), skia.Point(0, r.bottom())],
                                           [col(lerp(tape, (255, 255, 255), 0.16), a), col(tape, a),
                                            col(lerp(tape, (0, 0, 0), 0.30), a)], [0.0, 0.45, 1.0])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g)
        rr = skia.RRect.MakeRectXY(r, sz * 0.08, sz * 0.08)
        c.drawRRect(rr, gp)
        c.drawRect(skia.Rect.MakeLTRB(r.left() + sz * 0.1, r.top() + th * 0.08, r.right() - sz * 0.1, r.top() + th * 0.2),
                   paint((255, 255, 255), 0.10 * a))
        yb = self.y + cap_h(res, "smallb", sz) / 2
        dtext(c, res, self.text, x0 + sz * 0.03, yb + sz * 0.045, sz, "smallb",
              paint(lerp(tape, (0, 0, 0), 0.55), 0.85 * a, blur=sz * 0.012), self.track)
        dtext(c, res, self.text, x0 - sz * 0.014, yb - sz * 0.02, sz, "smallb", paint((255, 255, 255), 0.55 * a), self.track)
        dtext(c, res, self.text, x0, yb, sz, "smallb", paint(lerp(tape, (250, 250, 246), 0.86), a), self.track)
        c.restore()


class RubberStamp(Item):
    """A rubber stamp: slams down with overshoot, ink with worn edges, a small camera shake."""
    z = 66

    def __init__(self, text, x, y, size, t_in, rot=-7.0, rgb=REDI, t_out=None, card=None, shake=True):
        super().__init__(t_in, t_out, None, True)
        self.text, self.x, self.y, self.size, self.rot, self.rgb, self.card, self.shake_ = text, x, y, size, rot, rgb, card, shake

    def bounds(self, res):
        r = tw(res, self.text, self.size, "smallb", 0.06) + 600
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def cues(self):
        return [("stamp", self.t_in, 0.9, {})]

    def shakes(self):
        return [(self.t_in + 0.08, 9, 0.28)] if self.shake_ else []

    def draw(self, c, res, t):
        u = ramp(t, self.t_in, 0.13)
        if u <= 0:
            return
        a = self.fade(t) * min(1, u * 3)
        if self.card is not None:
            a *= self.card.alpha(t)
        s = 1.6 - 0.6 * ease_out_cubic(u)
        w_ = tw(res, self.text, self.size, "smallb", 0.06)
        pad = self.size * 0.42
        W, H = w_ + 2 * pad, self.size * 1.6
        c.save()
        if self.card is not None:
            self.card.apply(c, t)
        c.translate(self.x, self.y); c.rotate(self.rot); c.scale(s, s)
        c.saveLayerAlpha(None, int(235 * a))
        r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), self.size * 0.14, self.size * 0.14)
        c.drawRRect(r, paint(self.rgb, 1, stroke=self.size * 0.10))
        dtext(c, res, self.text, 0, cap_h(res, "smallb", self.size) / 2, self.size, "smallb", paint(self.rgb, 1), 0.06,
              "center")
        wp = skia.Paint(); wp.setBlendMode(skia.BlendMode.kDstOut)
        c.drawImageRect(res.wear(), skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), SAMPLING, wp)
        c.restore(); c.restore()


class TimeClock(Item):
    """A cream time recorder: an enamel housing with a card throat in its top edge (the card in it is a Card drawn
    behind the housing), a round dial with a red sweep hand. Each punch time jolts it, flashes the throat and the
    pilot light."""
    z = 22

    def __init__(self, x0, y0, w, h, punches=(), t_out=None):
        super().__init__(-5.0, t_out, None, True)
        self.x0, self.y0, self.w, self.h = x0, y0, w, h
        self.punches = tuple(punches)

    def cues(self):
        out = []
        for tp in self.punches:
            out.append(("stamp", tp, 0.75, {}))
            out.append(("click", tp + 0.09, 0.5, {}))
        return out

    def shakes(self):
        return [(tp + 0.02, 7, 0.22) for tp in self.punches]

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.y0 - 300, self.x0 + self.w + 300, self.y0 + self.h + 300)

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        jolt, flash = 0.0, 0.0
        for tp in self.punches:
            if tp <= t < tp + 0.22:
                u = (t - tp) / 0.22
                jolt = 18 * math.sin(u * math.pi * 3) * (1 - u)
            if tp <= t < tp + 0.45:
                flash = max(flash, 1 - (t - tp) / 0.45)
        x0, y0, w, h = self.x0, self.y0 + jolt, self.w, self.h
        r = skia.Rect.MakeXYWH(x0, y0, w, h)
        rr = skia.RRect.MakeRectXY(r, 120, 120)
        c.drawRRect(skia.RRect.MakeRectXY(r.makeOffset(30, 60), 120, 120), paint((0, 0, 0), 0.65 * a, blur=60))
        g = skia.GradientShader.MakeLinear([skia.Point(0, y0), skia.Point(0, y0 + h)],
                                           [col((222, 216, 198), a), col((200, 194, 174), a), col((160, 154, 136), a)],
                                           [0.0, 0.55, 1.0])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g)
        c.drawRRect(rr, gp)
        c.drawRRect(rr, paint((96, 92, 80), 0.9 * a, stroke=14))
        inner = skia.RRect.MakeRectXY(r.makeInset(46, 46), 84, 84)
        c.drawRRect(inner, paint((255, 252, 240), 0.35 * a, stroke=6))
        # the throat: a dark slot along the top edge, where the card goes in
        slot = skia.Rect.MakeLTRB(x0 + w * 0.08, y0 - 6, x0 + w * 0.92, y0 + 70)
        c.drawRRect(skia.RRect.MakeRectXY(slot, 20, 20), paint((20, 18, 16), a))
        c.drawLine(slot.left() + 20, slot.bottom() + 8, slot.right() - 20, slot.bottom() + 8,
                   paint((255, 250, 236), 0.4 * a, stroke=6))
        if flash > 0:
            c.drawRRect(skia.RRect.MakeRectXY(slot.makeOutset(20, 10), 30, 30), paint((255, 214, 140), 0.55 * flash * a,
                                                                                      blur=40))
        # the dial
        R = min(w * 0.36, h * 0.30)
        cx, cy = x0 + w / 2, y0 + h * 0.52
        ring = skia.GradientShader.MakeLinear([skia.Point(cx - R, cy - R), skia.Point(cx + R, cy + R)],
                                              [col((236, 238, 240), a), col((140, 144, 148), a), col((214, 216, 218), a),
                                               col((96, 100, 104), a)], [0.0, 0.4, 0.6, 1.0])
        rp = skia.Paint(AntiAlias=True); rp.setShader(ring)
        c.drawCircle(cx, cy, R + 64, rp)
        c.drawCircle(cx, cy, R + 6, paint((40, 40, 40), 0.7 * a, stroke=10))
        c.drawCircle(cx, cy, R, paint((244, 240, 226), a))
        c.drawCircle(cx, cy, R, paint((90, 84, 70), 0.35 * a, stroke=40, blur=24))
        for m in range(60):
            ang = math.radians(m * 6 - 90)
            r0 = R * (0.86 if m % 5 == 0 else 0.91)
            c.drawLine(cx + r0 * math.cos(ang), cy + r0 * math.sin(ang), cx + R * 0.95 * math.cos(ang),
                       cy + R * 0.95 * math.sin(ang), paint((30, 28, 26), a, stroke=(16 if m % 5 == 0 else 6)))
        ns = R * 0.19
        for hnum in range(1, 13):
            ang = math.radians(hnum * 30 - 90)
            tx, ty = cx + R * 0.70 * math.cos(ang), cy + R * 0.70 * math.sin(ang)
            dtext(c, res, str(hnum), tx, ty + cap_h(res, "print", ns) / 2, ns, "print", paint((30, 28, 26), a), 0.0, "center")
        minutes = 9 * 60 + 41 + t / 6.0
        for frac, ln, wd in ((minutes / 720.0, 0.50, 34), ((minutes % 60) / 60.0, 0.78, 22)):
            ang = math.radians(frac * 360 - 90)
            c.drawLine(cx - 0.12 * R * math.cos(ang), cy - 0.12 * R * math.sin(ang), cx + ln * R * math.cos(ang),
                       cy + ln * R * math.sin(ang), paint((24, 22, 20), a, stroke=wd))
        ang = math.radians((t % 60) * 6 - 90)
        c.drawLine(cx - 0.18 * R * math.cos(ang), cy - 0.18 * R * math.sin(ang), cx + 0.88 * R * math.cos(ang),
                   cy + 0.88 * R * math.sin(ang), paint((196, 30, 36), a, stroke=9))
        c.drawCircle(cx, cy, 30, paint((196, 30, 36), a))
        c.drawCircle(cx, cy, 12, paint((240, 230, 220), a))
        glare = skia.GradientShader.MakeLinear([skia.Point(cx - R, cy - R), skia.Point(cx, cy)],
                                               [col((255, 255, 255), 0.22 * a), col((255, 255, 255), 0.0)])
        gl = skia.Paint(AntiAlias=True); gl.setShader(glare)
        c.drawCircle(cx, cy, R, gl)
        # the pilot light
        px, py = x0 + w * 0.82, y0 + h * 0.90
        c.drawCircle(px, py, 34, paint((70, 10, 10), a))
        c.drawCircle(px, py, 26, paint(lerp((150, 20, 24), (255, 90, 80), flash), a))
        if flash > 0:
            c.drawCircle(px, py, 90, paint((255, 70, 60), 0.5 * flash * a, blur=40))


class Slot(Item):
    """An empty place on the wall: a dashed outline (the year's 27th to 30th card)."""
    z = 12

    def __init__(self, x0, y0, w, h):
        super().__init__(-5.0, None, None, False)
        self.r = skia.Rect.MakeXYWH(x0, y0, w, h)

    def bounds(self, res):
        return self.r.makeOutset(100, 100)

    def draw(self, c, res, t):
        p = paint(CREAM_M, 0.35, stroke=10)
        p.setPathEffect(skia.DashPathEffect.Make([40.0, 30.0], 0))
        c.drawRect(self.r, p)


class DashLine(Item):
    """A painted dashed line across the wall (draws on at t_in), brighter for a moment at each flash time. It sits
    behind the cards (z 16): a card that rises past it covers it."""
    z = 16

    def __init__(self, x0, x1, y, t_in, dur=0.4, rgb=REDP, width=22, dash=(70.0, 46.0), flashes=(), t_out=None):
        super().__init__(t_in, t_out, None, True)
        self.x0, self.x1, self.y, self.dur, self.rgb, self.width, self.dash = x0, x1, y, dur, rgb, width, dash
        self.flashes = tuple(flashes)

    def cues(self):
        return [("snip", self.t_in, 0.2, {})]

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, self.y - 300, self.x1 + 200, self.y + 300)

    def draw(self, c, res, t):
        u = ease_in_out(ramp(t, self.t_in, self.dur))
        a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        f = pulse_u(self.flashes, t, 0.7)
        xe = self.x0 + (self.x1 - self.x0) * u
        p = paint(self.rgb, 0.95 * a, stroke=self.width * (1 + 0.6 * f))
        p.setPathEffect(skia.DashPathEffect.Make(list(self.dash), 0))
        if f > 0:
            c.drawLine(self.x0, self.y, xe, self.y, paint(self.rgb, 0.6 * f * a, stroke=self.width * 3, blur=30))
        c.drawLine(self.x0, self.y, xe, self.y, p)


# ------------------------------------------------------------------ the film
def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    BOARD.make()
    look = dict(board="steel.png", bg=BG, grade=(0.99, 1.0, 1.02), grain=0.018, glow=0.22, vignette=0.55, curve=0.2,
                dim=DIM)
    film = Film(dur, fps=30, look=look)
    sb = SteelBoard()
    film.items[film.items.index(film.board)] = sb
    film.board = sb
    kit.use_look("night")
    film.fade_in, film.fade_out = 0.0, 0.0                         # the last frame IS the first frame
    film.room_tone = [[0, dur]]
    add, cue = film.add, film.cue
    res = doc.res()
    film._frames = []
    geo = {}

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.3, zmax=1.2, radius=None):
        """Camera key that frames the world box x0..x1, y0..y1 between LEFT_F..RIGHT_F and TOP_F..BOT_F of the frame
        (zoom capped at zmax, times k: k > 1 pushes in on the box's centre)."""
        zw, zh = (RIGHT_F - LEFT_F) * FW / (x1 - x0), (BOT_F - TOP_F) * FH / (y1 - y0)
        z = min(zmax, zw, zh) * k
        film._frames.append((round(t, 2), round(zw, 3), round(zh, 3)))
        cx = (x0 + x1) / 2 + (0.5 - (LEFT_F + RIGHT_F) / 2) * FW / z
        cy = (y0 + y1) / 2 + (0.5 - (TOP_F + BOT_F) / 2) * FH / z
        film.cam(t, cx, cy, z, rot)
        lx, ly = light or ((x0 + x1) / 2, (y0 + y1) / 2)
        film.focus(t, lx, ly, radius or 0.5 * FH / z, strength)
        return z

    def txt(text, x, y, size, t=-5.0, style="stencil", **k):
        t = k.pop("t_in", t)
        return add(Letter(text, x, y, size, t, style=style, **k))

    def ch(font, size):
        return cap_h(res, font, size)

    def card_rows(card, x_lab, x_imp, y_top, rows, lab_size, lab_font="printm"):
        """Printed row labels on a card, one per row: rows = [(label, height)]; returns the rows' (y0, y1) and puts
        a rule under each row and a column rule before the imprints."""
        spans, y = [], y_top
        for lab, hgt in rows:
            spans.append((y, y + hgt))
            if lab:
                txt(lab, x_lab, y + hgt / 2 + ch(lab_font, lab_size) / 2, lab_size, style="print", font=lab_font,
                    card=card, track=0.03)
            card.rules.append(((card.x0 + 70, y + hgt), (card.x0 + card.w - 70, y + hgt), 5))
            y += hgt
        card.rules.append(((x_imp - 60, y_top + 30), (x_imp - 60, y - 30), 5))
        return spans

    ax0, ax1 = XL - CW / 2, XL + CW / 2
    bx0, bx1 = XR - CW / 2, XR + CW / 2

    # ============================================================ A  HOOK (frame 0): lines 1-2 (and 12's landing)
    A0 = 0.0
    t1_15, t1_three, t1_apr = W(1, "fifteen") - 0.05, W(1, "three") - 0.05, W(1, "APR") - 0.05
    t2_cfpb, t2_15 = W(2, "CFPB") - 0.05, W(2, "fifteen") - 0.05
    t2_hun, t2_two = W(2, "hundred") - 0.05, W(2, "two") - 0.05
    cwA = 3000.0
    s_hdA, s_labA, s_impA, s_feeA = 340, 195, 400, 540
    rowsA = [("BORROWED", 480), ("FEE", 600), ("DUE IN", 480)]
    chA = 150 + ch("print", s_hdA) + 150 + sum(h for _, h in rowsA) + 110
    cA = add(Card(XL - cwA / 2, A0 + PAD, cwA, chA, rot=-0.8, sound=None))
    y_hd = cA.y0 + 150 + ch("print", s_hdA)
    txt("PAYDAY LOAN", cA.x0 + 150, y_hd, s_hdA, style="print", card=cA, track=0.04)
    cA.rules += [((cA.x0 + 70, y_hd + 70), (cA.x0 + cwA - 70, y_hd + 70), 9),
                 ((cA.x0 + 70, y_hd + 95), (cA.x0 + cwA - 70, y_hd + 95), 4)]
    xA_imp = cA.x0 + 1250
    spA = card_rows(cA, cA.x0 + 150, xA_imp, y_hd + 150, rowsA, s_labA)
    impA = {}
    for name, (y0_, y1_), txt_, size, rgb, tt, pul in (
            ("bor", spA[0], F.PER100_TXT, s_impA, VIOLET, t2_hun, ()),
            ("fee", spA[1], F.FEE15_TXT, s_feeA, REDI, -5.0, (t1_15, t2_15)),
            ("due", spA[2], F.DAYS_TXT, s_impA, VIOLET, t2_two, ())):
        sz = min(size, fit(res, txt_, cA.x0 + cwA - 150 - xA_imp, "dotr", 0.0))
        impA[name] = txt(txt_, xA_imp, (y0_ + y1_) / 2 + ch("dotr", sz) / 2, sz, tt, style="imprint", rgb=rgb, card=cA,
                         mode="punch", pulses=pul, sound=("click" if tt > 0 else None), gain=0.45)
    cdy = add(Dymo("CFPB MEDIAN LOAN", cA.x0 + cwA - 120, cA.y0 - 10, 150, t2_cfpb, tape="black", rot=2.5,
                   align="right", card=cA))
    s_391 = fit(res, F.APR_TXT, CW * 0.98, "stencil", 0.0, cap=1250)
    y_391 = cA.y0 + chA + 330 + ch("stencil", s_391)
    apr_big = txt(F.APR_TXT, XL, y_391, s_391, style="stencil", rgb=REDP, align="center", pulses=(t1_three,))
    s_apr = 520
    y_apr = y_391 + 230 + ch("stencil", s_apr)
    txt("APR", XL, y_apr, s_apr, style="stencil", align="center", track=0.06, pulses=(t1_apr,))
    y_srcA = y_apr + 200 + ch("small", 160)
    txt("“AN ANNUAL PERCENTAGE RATE OF 391 PERCENT” · CFPB", XL, y_srcA, 160, style="small", align="center", track=0.04,
        max_w=CW)
    A1 = y_srcA + PAD
    boxA = (XL - BW / 2 - 40, A0 - 60, XL + BW / 2 + 40, A1 + 60)
    geo["A"] = (A0, A1)

    def a_key(t, k=1.0, rot=-0.3, strength=0.26):
        return frame(t, *boxA, rot=rot, k=k, strength=strength, light=(XL, (A0 + A1) / 2 - 300))

    zA = a_key(0.0)
    a_key(t1_three + 0.1, k=1.012, rot=-0.2)
    a_key(E(1) + 0.1, k=1.02, rot=-0.12, strength=0.28)
    lightCard = (XL, cA.y0 + chA / 2)                     # line 2: the whole of A stays in frame (a push onto the
    frame(L(2) + 0.35, *boxA, rot=0.0, k=1.01, strength=0.34, light=lightCard)     # card alone would cut the 391%
    frame(t2_two + 0.2, *boxA, rot=0.12, k=1.02, strength=0.36, light=lightCard)   # at the caption band)
    frame(E(2) + 0.02, *boxA, rot=0.2, k=1.025, strength=0.36, light=lightCard)

    # ============================================================ C  ONE YEAR (left, below A): line 3
    t3 = L(3)
    t_three3 = W(3, "three") - 0.05
    C0 = A1 + GAP
    s_oy = 430
    y_oy = C0 + PAD + ch("stencil", s_oy)
    txt("ONE YEAR", XL, y_oy, s_oy, style="stencil", align="center", track=0.04)
    s_sub = 200
    y_sub = y_oy + 160 + ch("label", s_sub)
    txt("365 DAYS · " + F.PCT_TXT + " EVERY " + F.DAYS_TXT, XL, y_sub, s_sub, style="label", align="center",
        track=0.05, max_w=CW)
    cols_, rows_ = 6, 5
    mw, mh, mgx, mgy = 470.0, 330.0, 56.0, 64.0
    gx0 = XL - (cols_ * mw + (cols_ - 1) * mgx) / 2
    gy0 = y_sub + 230
    n_full = int(F.TERMS_PER_YEAR)                                  # 26 whole fourteen-day terms
    sliver = F.TERMS_PER_YEAR - n_full                              # and 0.07 of one
    t_f0, t_f1 = t3 + 0.12, t_three3 - 0.22
    s_m = min(fit(res, F.PCT_TXT, mw - 110, "dotr", 0.0), 230)
    for k in range(cols_ * rows_):
        i, j = k % cols_, k // cols_
        x0_, y0_ = gx0 + i * (mw + mgx), gy0 + j * (mh + mgy)
        if k < n_full:
            tk = t_f0 + (t_f1 - t_f0) * k / (n_full - 1)
            mc = add(Card(x0_, y0_, mw, mh, t_in=tk, drop=70, drop_dur=0.1, sound=("tick" if k % 4 == 0 else None),
                          gain=0.18, shadow=0.5))
            txt(F.PCT_TXT, x0_ + mw / 2, y0_ + mh / 2 + ch("dotr", s_m) / 2, s_m, style="imprint", rgb=REDI,
                align="center", card=mc)
        elif k == n_full:
            add(Card(x0_, y0_, mw * sliver, mh, t_in=t_f1 + 0.08, drop=70, drop_dur=0.1, sound=None, shadow=0.5))
        if k >= n_full:
            add(Slot(x0_, y0_, mw, mh))
    gy1 = gy0 + rows_ * mh + (rows_ - 1) * mgy
    s_eq = fit(res, F.APR_EQ_TXT + " =", CW * 0.78, "stencil", 0.0, cap=360)
    y_eq = gy1 + 260 + ch("stencil", s_eq)
    txt(F.APR_EQ_TXT + " =", XL, y_eq, s_eq, style="stencil", align="center", t_in=t_f1 + 0.1, mode="fade")
    s_391c = fit(res, F.APR_TXT, CW * 0.70, "stencil", 0.0, cap=1000)
    y_391c = y_eq + 230 + ch("stencil", s_391c)
    txt(F.APR_TXT, XL, y_391c, s_391c, t_three3, style="stencil", rgb=REDP, align="center", q_from=-5.0, hit=0.35,
        pulses=(t_three3 + 0.05,))
    y_srcC = y_391c + 190 + ch("small", 160)
    txt(f"365 ÷ {F.TERM_DAYS} = {F.TERMS_PER_YEAR:.2f} TERMS × {F.PCT_TXT} = {F.APR_EXACT_TXT} · OUR MATH", XL, y_srcC, 160,
        t_three3 + 0.15, style="small", align="center", track=0.04, max_w=CW, mode="fade")
    C1 = y_srcC + PAD
    boxC = (XL - BW / 2 - 40, C0 - 60, XL + BW / 2 + 40, C1 + 60)
    geo["C"] = (C0, C1)
    frame(t3 + 0.12, *boxC, rot=-0.25, strength=0.3, light=(XL, (gy0 + gy1) / 2))
    frame(t_three3 + 0.3, *boxC, rot=-0.15, k=1.012, strength=0.32, light=(XL, (gy1 + y_391c) / 2))
    frame(E(3) + 0.05, *boxC, rot=-0.1, k=1.02, strength=0.32, light=(XL, (gy1 + y_391c) / 2))

    # ============================================================ D  4 OUT OF 5 (left, below C): line 4
    t4 = L(4)
    t_four, t_five, t_roll, t_ren = (W(4, "four") - 0.05, W(4, "five") - 0.05, W(4, "rolled") - 0.05,
                                     W(4, "renewed") - 0.05)
    D0 = C1 + GAP
    s_45 = fit(res, "4 OUT OF 5", CW * 0.92, "stencil", 0.02, cap=720)
    y_45 = D0 + PAD + ch("stencil", s_45)
    w4 = tw(res, "4 ", s_45, "stencil", 0.02)
    wrest = tw(res, "OUT OF 5", s_45, "stencil", 0.02)
    x45 = XL - (w4 + wrest) / 2
    txt("4", x45, y_45, s_45, t_four, style="stencil", rgb=REDP, q_from=-5.0, track=0.02, hit=0.3)
    txt("OUT OF 5", x45 + w4, y_45, s_45, t_five, style="stencil", q_from=-5.0, track=0.02)
    ncard, dcw, dch, dgap = 5, 540.0, 1380.0, 100.0
    dx0 = XL - (ncard * dcw + (ncard - 1) * dgap) / 2
    dy0 = y_45 + 300
    pk_top = dy0 + dch * 0.55
    dcards = []
    for k in range(ncard):
        x0_ = dx0 + k * (dcw + dgap)
        dc = add(Card(x0_, dy0, dcw, dch, t_in=t4 + 0.05 + 0.06 * k, drop=160, drop_dur=0.16,
                      sound=("click" if k in (0, 4) else None), gain=0.25,
                      pulses=((t_ren,) if k < 4 else ())))
        s_ln = 150
        txt("LOAN", x0_ + 70, dy0 + 70 + ch("print", s_ln), s_ln, style="print", card=dc, track=0.06)
        for rr in range(4):
            yy = dy0 + 330 + rr * 120
            dc.rules.append(((x0_ + 60, yy), (x0_ + dcw - 60, yy), 4))
        dcards.append(dc)
        add(Pocket(x0_ - 30, pk_top, x0_ + dcw + 30, dy0 + dch + 40))
    s_ro = 250
    w_ro = 4 * dcw + 3 * dgap
    add(Dymo("ROLLED OVER", dx0 + w_ro / 2, dy0 + 470, s_ro, t_roll, tape="red", rot=-2.0, z=40, gain=0.6))
    s_wd = 250
    y_wd = dy0 + dch + 40 + 170 + ch("label", s_wd)
    txt("WITHIN " + F.DAYS_TXT, XL, y_wd, s_wd, t_ren + 0.1, style="label", align="center", track=0.06, mode="fade")
    y_srcD = y_wd + 150 + ch("small", 160)
    txt(F.STUDY_TXT, XL, y_srcD, 160, t_ren + 0.2, style="small", align="center", track=0.04, max_w=CW, mode="fade")
    D1 = y_srcD + PAD
    boxD = (XL - BW / 2 - 40, D0 - 60, XL + BW / 2 + 40, D1 + 60)
    geo["D"] = (D0, D1)
    frame(t4 + 0.2, *boxD, rot=0.25, strength=0.3)
    frame(t_roll + 0.3, *boxD, rot=0.15, k=1.012, strength=0.32, light=(XL, dy0 + 470))
    frame(E(4) + 0.05, *boxD, rot=0.1, k=1.02, strength=0.32, light=(XL, dy0 + 600))

    # ============================================================ right column, top down: H, G, F, E
    # ------------------------------------------------ H  THE CHECK (line 12)
    t12 = L(12)
    t_state, t_fee12, t_apr12 = W(12, "state") - 0.05, W(12, "fee", 1) - 0.05, W(12, "APR") - 0.05
    H0 = 0.0
    s_ck = 420
    y_ck = H0 + PAD + ch("stencil", s_ck)
    txt("THE CHECK", XR, y_ck, s_ck, style="stencil", align="center", track=0.05)
    cwH = 3000.0
    s_fm = fit(res, "APR = FEE PER $100 × 365 ÷ DAYS", cwH - 300, "printm", 0.02, cap=230)
    s_h1 = fit(res, F.APR_EQ_TXT, cwH - 300, "dotr", 0.0, cap=360)
    s_h2 = 640
    chH = 150 + ch("printm", s_fm) + 150 + 120 + ch("dotr", s_h1) + 170 + ch("dotr", s_h2) + 170
    cH = add(Card(XR - cwH / 2, y_ck + 230, cwH, chH, rot=0.6, sound=None))
    y_fm = cH.y0 + 150 + ch("printm", s_fm)
    txt("APR = FEE PER $100 × 365 ÷ DAYS", XR, y_fm, s_fm, style="print", font="printm", align="center", card=cH,
        track=0.02)
    cH.rules += [((cH.x0 + 70, y_fm + 75), (cH.x0 + cwH - 70, y_fm + 75), 8)]
    y_h1 = y_fm + 150 + 120 + ch("dotr", s_h1)
    txt(F.APR_EQ_TXT, XR, y_h1, s_h1, t_fee12, style="imprint", rgb=VIOLET, align="center", card=cH, mode="punch",
        sound="stamp", gain=0.45)
    y_h2 = y_h1 + 170 + ch("dotr", s_h2)
    txt("= " + F.APR_TXT, XR, y_h2, s_h2, t_apr12, style="imprint", rgb=REDI, align="center", card=cH, mode="punch",
        sound="stamp", gain=0.6)
    s_st = 230
    y_dyH = cH.y0 + chH + 230
    add(Dymo("FEES DIFFER BY STATE", XR, y_dyH, s_st, t_state, tape="red", rot=-1.5, gain=0.6))
    H1 = y_dyH + 1.5 * s_st / 2 + PAD
    boxH = (XR - BW / 2 - 40, H0 - 60, XR + BW / 2 + 40, H1 + 60)
    geo["H"] = (H0, H1)

    # ------------------------------------------------ G  CREDIT UNION (lines 10-11)
    t10, t11 = L(10), L(11)
    t_cu, t_alt, t_loan10 = W(10, "credit") - 0.05, W(10, "alternative") - 0.05, W(10, "loan") - 0.05
    t_fed, t_roll11 = W(11, "federal") - 0.05, W(11, "roll") - 0.05
    G0 = H1 + GAP
    s_cu = 340
    y_cu = G0 + PAD + 1.5 * s_cu / 2
    add(Dymo("CREDIT UNION", XR, y_cu, s_cu, t_cu, tape="green", rot=-1.0, gain=0.6))
    cwG = 3000.0
    s_pal, s_pr, s_pv = 380, 250, 300
    bandG = 150 + ch("print", s_pal) + 130
    chG = bandG + 2 * 470 + 90
    cG = add(Card(XR - cwG / 2, y_cu + 1.5 * s_cu / 2 + 200, cwG, chG, t_in=t10 + 0.1, stock="mint", band=GREENI,
                  band_h=bandG, sound="click"))
    txt("PALs", cG.x0 + 150, cG.y0 + 150 + ch("print", s_pal), s_pal, style="print", rgb=(236, 244, 236), card=cG,
        track=0.04)
    xG_imp = cG.x0 + 980
    spG = card_rows(cG, cG.x0 + 150, xG_imp, cG.y0 + bandG + 45, [("PALs I", 470), ("PALs II", 470)], s_pr)
    for (y0_, y1_), txt_, tt in ((spG[0], F.PAL1_TXT, t_alt), (spG[1], F.PAL2_TXT, t_loan10)):
        sz = min(s_pv, fit(res, txt_, cG.x0 + cwG - 150 - xG_imp, "dotr", 0.0))
        txt(txt_, xG_imp, (y0_ + y1_) / 2 + ch("dotr", sz) / 2, sz, tt, style="imprint", rgb=GREENI, card=cG,
            mode="punch", sound="click", gain=0.35)
    # line 11: the ROLLOVER pocket, stamped shut
    y_rl = cG.y0 + chG + 250
    s_rl = 220
    add(Dymo("ROLLOVER", bx0 + 160, y_rl + 1.5 * s_rl / 2, s_rl, t11 + 0.05, tape="black", align="left", gain=0.4))
    pk = (bx0 + 160, y_rl + 1.5 * s_rl + 90, bx1 - 160, y_rl + 1.5 * s_rl + 90 + 640)
    add(Pocket(*pk, t_in=t11, flashes=(t_roll11,), flash_rgb=(60, 200, 120)))
    add(RubberStamp("NO ROLLOVERS", (pk[0] + pk[2]) / 2, (pk[1] + pk[3]) / 2, 270, t_roll11, rot=-5.0,
                    rgb=(40, 170, 96)))
    y_ru = pk[3] + 200 + ch("small", 165)
    txt("FEDERAL CREDIT UNIONS · " + F.NCUA_TXT, XR, y_ru, 165, t_fed, style="small", align="center", track=0.04,
        max_w=CW, mode="fade")
    G1 = y_ru + PAD
    boxG = (XR - BW / 2 - 40, G0 - 60, XR + BW / 2 + 40, G1 + 60)
    geo["G"] = (G0, G1)

    # ------------------------------------------------ F  PER $100 BORROWED (line 9)
    t9 = L(9)
    t_one9, t_six9, t_ren9 = W(9, "one") - 0.05, W(9, "six") - 0.05, W(9, "renewals") - 0.05
    t_more9, t_loan9 = W(9, "more") - 0.05, W(9, "loan", 1) - 0.05
    F0 = G1 + GAP
    s_ph = fit(res, "PER $100 BORROWED", CW * 0.9, "stencil", 0.03, cap=360)
    y_ph = F0 + PAD + ch("stencil", s_ph)
    txt("PER " + F.PER100_TXT + " BORROWED", XR, y_ph, s_ph, style="stencil", align="center", track=0.03)
    cwF = 2700.0
    s_fh, s_fl, s_fi = 250, 205, 250
    rowsF = [("LOAN", 300)] + [(f"RENEWAL {k}", 300) for k in range(1, F.ROUNDS_TO_EXCEED)]
    s_tot = 420
    tot_h = 560
    chF = 140 + ch("print", s_fh) + 130 + sum(h for _, h in rowsF) + 40 + tot_h + 380 + 80
    cF = add(Card(XR - cwF / 2, y_ph + 230, cwF, chF, rot=-0.5, sound=None))
    y_fh = cF.y0 + 140 + ch("print", s_fh)
    txt(F.CFPB7_TXT, cF.x0 + 140, y_fh, s_fh, style="print", card=cF, track=0.03)
    cF.rules += [((cF.x0 + 70, y_fh + 60), (cF.x0 + cwF - 70, y_fh + 60), 9),
                 ((cF.x0 + 70, y_fh + 84), (cF.x0 + cwF - 70, y_fh + 84), 4)]
    xF_imp = cF.x0 + cwF - 150
    spF = card_rows(cF, cF.x0 + 140, cF.x0 + 1500, y_fh + 130, rowsF, s_fl)
    times9 = [t_one9] + [t_six9 + (t_ren9 + 0.25 - t_six9) * k / (F.ROUNDS_TO_EXCEED - 2) for k in range(F.ROUNDS_TO_EXCEED - 1)]
    for (y0_, y1_), tt in zip(spF, times9):
        txt(F.FEE15_TXT, xF_imp, (y0_ + y1_) / 2 + ch("dotr", s_fi) / 2, s_fi, tt, style="imprint", rgb=REDI, card=cF,
            align="right", mode="punch", sound="click", gain=0.3)
    y_tl = spF[-1][1] + 40
    cF.rules += [((cF.x0 + 70, y_tl), (cF.x0 + cwF - 70, y_tl), 9)]
    y_tot = y_tl + tot_h / 2 + ch("dotr", s_tot) / 2
    txt("7 FEES", cF.x0 + 140, y_tl + tot_h / 2 + ch("print", 260) / 2, 260, style="print", card=cF, track=0.04)
    tot105 = txt(F.CFPB_EQ_TXT.split(" = ")[1], xF_imp, y_tot, s_tot, t_more9, style="imprint", rgb=REDI, card=cF,
                 align="right", mode="punch", q_from=-5.0, sound="stamp", gain=0.6)
    y_bw = y_tl + tot_h + 190 + ch("dotr", 300) / 2
    txt("BORROWED", cF.x0 + 140, y_tl + tot_h + 190 + ch("printm", 215) / 2, 215, style="print", font="printm", card=cF,
        track=0.03)
    txt(F.PER100_TXT, xF_imp, y_bw, 300, style="imprint", rgb=VIOLET, card=cF, align="right", pulses=(t_loan9,))
    w105 = tw(res, "$105", s_tot, "dotr", 0.0)
    add(PenMark("ellipse", xF_imp - w105 / 2, y_tot - ch("dotr", s_tot) / 2, w105 + 190, ch("dotr", s_tot) + 270,
                t_in=t_more9 + 0.25, dur=0.45, width=26, rgb=REDP, z=cF.z + 8))
    y_srcF = cF.y0 + chF + 200 + ch("small", 160)
    txt(F.CFPB_EQ_TXT + " > " + F.PER100_TXT + " · CFPB DATA POINT · MAR 2014", XR, y_srcF, 160, t_more9 + 0.3,
        style="small", align="center", track=0.04, max_w=CW, mode="fade")
    F1 = y_srcF + PAD
    boxF = (XR - BW / 2 - 40, F0 - 60, XR + BW / 2 + 40, F1 + 60)
    geo["F"] = (F0, F1)

    # ------------------------------------------------ E  THE EXAMPLE (lines 5-8)
    t5, t6, t7, t8 = L(5), L(6), L(7), L(8)
    t_new5 = W(5, "new") - 0.05
    t_four6, t_sixty6, t_two6 = W(6, "four") - 0.05, W(6, "sixty") - 0.05, W(6, "two") - 0.05
    t_seven7, t_four7, t_fees7 = W(7, "seven") - 0.05, W(7, "four") - 0.05, W(7, "fees") - 0.05
    t_owe8, t_four8 = W(8, "owe") - 0.05, W(8, "four") - 0.05
    E0 = F1 + GAP
    # row 1: the clock (left) with the card in its throat; the example (right)
    clw, clh = 1500.0, 1600.0
    cl_x0, cl_y0 = bx0 + 20, E0 + PAD + 830
    tcw, tch = 1180.0, 1150.0
    tcard = add(Card(cl_x0 + (clw - tcw) / 2, cl_y0 - 830, tcw, tch, t_in=t5 + 0.08, drop=380, drop_dur=0.22, z=15,
                     sound="click", gain=0.4))
    s_r2 = 300
    txt("ROUND 2", tcard.cx(), tcard.y0 + 110 + ch("print", s_r2), s_r2, style="print", align="center", card=tcard,
        track=0.05)
    tcard.rules += [((tcard.x0 + 60, tcard.y0 + 110 + ch("print", s_r2) + 60),
                     (tcard.x0 + tcw - 60, tcard.y0 + 110 + ch("print", s_r2) + 60), 7)]
    s_nf = fit(res, "+ FEE", tcw - 200, "dotr", 0.0, cap=330)
    txt("+ FEE", tcard.cx(), tcard.y0 + 110 + ch("print", s_r2) + 110 + ch("dotr", s_nf), s_nf, t_new5,
        style="imprint", rgb=REDI, align="center", card=tcard, mode="punch")
    add(TimeClock(cl_x0, cl_y0, clw, clh, punches=(t_new5,)))
    ex_x = bx0 + clw + 200
    ex_w = bx1 - ex_x
    s_ex = 230
    y_ex = E0 + PAD + 1.5 * s_ex / 2 + 20
    add(Dymo("EXAMPLE", ex_x, y_ex, s_ex, t6 + 0.05, tape="black", align="left", rot=-1.5, gain=0.5))
    s_e1 = min(fit(res, F.LOAN_TXT, ex_w, "stencil", 0.02), 600)
    y_e0 = y_ex + 1.5 * s_ex / 2 + 150 + ch("label", 220)
    txt("BORROW", ex_x, y_e0, 220, t6 + 0.1, style="label", track=0.08, mode="fade")
    y_e1 = y_e0 + 140 + ch("stencil", s_e1)
    txt(F.LOAN_TXT, ex_x, y_e1, s_e1, t_four6, style="stencil", q_from=t6 + 0.1, track=0.02)
    s_e2 = min(fit(res, "× " + F.PCT_TXT, ex_w, "stencil", 0.02), 470)
    y_e2 = y_e1 + 190 + ch("stencil", s_e2)
    txt("× " + F.PCT_TXT, ex_x, y_e2, s_e2, t_four6 + 0.25, style="stencil", track=0.02, mode="fade")
    s_e3 = min(fit(res, "= " + F.FEE60_TXT, ex_w, "stencil", 0.02), 600)
    y_e3 = y_e2 + 190 + ch("stencil", s_e3)
    txt("= " + F.FEE60_TXT, ex_x, y_e3, s_e3, t_sixty6, style="stencil", rgb=REDP, q_from=t6 + 0.1, track=0.02,
        hit=0.3)
    y_e4 = y_e3 + 150 + ch("label", 220)
    txt("EVERY 2 WEEKS", ex_x, y_e4, 220, t_two6, style="label", track=0.06, mode="fade")
    r1_bot = max(cl_y0 + clh, y_e4) + 40
    # row 2: the stack. Loan card (left) and the rack of fee pockets (right), one pocket = one $60 card
    P = 440.0
    lx0, lx1 = bx0 + 60, bx0 + 1150
    fx0, fx1 = bx0 + 1430, bx1 - 40
    s_tot = 400
    yb = r1_bot + 420 + 160 + ch("stencil", s_tot) + 120 + F.ROUNDS_TO_EXCEED * P
    loan_h = F.LOAN_POCKETS * P
    loan = add(Card(lx0, yb - loan_h, lx1 - lx0, loan_h, t_in=t_four6 + 0.05, sound="click", gain=0.35,
                    pulses=(t_four8,), pulse_rgb=(150, 120, 255)))
    s_ln = 230
    txt("THE LOAN", (lx0 + lx1) / 2, loan.y0 + 120 + ch("print", s_ln), s_ln, style="print", align="center", card=loan,
        track=0.05)
    loan.rules += [((lx0 + 60, loan.y0 + 120 + ch("print", s_ln) + 70), (lx1 - 60, loan.y0 + 120 + ch("print", s_ln) + 70), 7)]
    s_l4 = min(fit(res, F.LOAN_TXT, lx1 - lx0 - 160, "dotr", 0.0), 420)
    y_l4 = loan.y0 + 120 + ch("print", s_ln) + 150 + ch("dotr", s_l4)
    txt(F.LOAN_TXT, (lx0 + lx1) / 2, y_l4, s_l4, style="imprint", rgb=VIOLET, align="center", card=loan,
        pulses=(t_four8,))
    for rr in range(7):
        yy = y_l4 + 200 + rr * 260
        if yy < loan.y0 + loan_h - 120:
            loan.rules.append(((lx0 + 60, yy), (lx1 - 60, yy), 4))
    add(RubberStamp("STILL OWED", (lx0 + lx1) / 2, loan.y0 + loan_h * 0.60, 205, t_owe8, rot=-11.0, rgb=REDI,
                    card=loan))
    # the fee rack: cards land on beats, from the bottom pocket up; the running total rides on top of the stack
    tc = [t_two6 + 0.12]
    n_rest = F.ROUNDS_TO_EXCEED - 1
    t_r0 = t7 + 0.05
    for k in range(1, n_rest):
        tc.append(t_r0 + (t_four7 - t_r0) * (k - 1) / (n_rest - 1))
    tc.append(t_four7)
    assert len(tc) == F.ROUNDS_TO_EXCEED and all(b > a + 0.18 for a, b in zip(tc, tc[1:])), tc
    s_60 = 230
    pocket_h = P * 0.46
    for k in range(F.ROUNDS_TO_EXCEED):
        py1 = yb - k * P
        py0 = py1 - P
        fc = add(Card(fx0 + 40, py0 + 30, fx1 - fx0 - 80, P - 10, t_in=tc[k], drop=420, drop_dur=0.2,
                      sound="stamp", gain=0.45, shadow=0.45))
        txt(F.FEE60_TXT, fx1 - 120, py0 + 30 + 40 + ch("dotr", s_60), s_60, style="imprint", rgb=REDI, align="right",
            card=fc)
        txt(f"ROUND {k + 1}", fx0 + 130, py0 + 30 + 40 + ch("printm", 165), 165, style="print", font="printm", card=fc,
            track=0.05)
        add(Pocket(fx0, py1 - pocket_h, fx1, py1 - 6, flashes=((tc[-1] + 0.05,) if k == F.ROUNDS_TO_EXCEED - 1 else ())))
    # the running total, above the rack: swapped in place (never rolled) as each card lands, one whole $60 step
    y_t = yb - F.ROUNDS_TO_EXCEED * P - 130
    t_hide = tc[-1] - 0.22                                      # the 7th card falls through here: the total steps
    run = txt(F.CUM_TXT[0], (fx0 + fx1) / 2, y_t, s_tot, tc[0], style="stencil", align="center", track=0.02,   # aside
              swap=[(tc[k], F.CUM_TXT[k]) for k in range(1, F.ROUNDS_TO_EXCEED - 1)])
    run.t_out = t_hide - 0.6
    run.fade = (lambda tt, _th=t_hide: 1.0 if tt < _th else 0.0)
    txt(F.TOTAL_TXT, (fx0 + fx1) / 2, y_t, s_tot, tc[-1], style="stencil", rgb=REDP, align="center", track=0.02,
        hit=0.4)
    y_line = yb - loan_h
    add(DashLine(lx0 - 110, fx1 + 30, y_line, t_four6 + 0.3, dur=0.5, flashes=(tc[-1] + 0.05, t_owe8)))
    s_tag = 165
    y_lab = yb + 140 + ch("label", 220)
    txt("THE LOAN", (lx0 + lx1) / 2, y_lab, 220, t_four6 + 0.05, style="label", align="center", track=0.06, mode="fade")
    txt("FEES PAID", (fx0 + fx1) / 2, y_lab, 220, t_two6, style="label", align="center", track=0.06, mode="fade")
    s_wk = fit(res, F.WEEKS_TXT, CW * 0.86, "stencil", 0.02, cap=330)
    y_wk = y_lab + 200 + ch("stencil", s_wk)
    txt(F.WEEKS_TXT, XR, y_wk, s_wk, t_fees7, style="stencil", align="center", track=0.02, mode="fade")
    E1 = y_wk + PAD
    geo["E"] = (E0, E1)
    boxE1 = (XR - BW / 2 - 40, E0 - 60, XR + BW / 2 + 40, r1_bot + 80)
    boxE2 = (XR - BW / 2 - 40, r1_bot + 200, XR + BW / 2 + 40, E1 + 60)
    boxClock = (cl_x0 - 260, tcard.y0 - 200, cl_x0 + clw + 260, cl_y0 + clh + 160)
    frame(t5 + 0.2, *boxClock, rot=0.2, strength=0.34, zmax=1.15, light=(cl_x0 + clw / 2, cl_y0 + 100))
    frame(t_new5 + 0.25, *boxClock, rot=0.1, k=1.02, strength=0.36, zmax=1.15, light=(cl_x0 + clw / 2, cl_y0))
    frame(t6 + 0.3, *boxE1, rot=0.0, k=1.02, strength=0.3, light=(ex_x + ex_w / 2, y_e2))
    frame(t_sixty6 + 0.3, *boxE1, rot=-0.05, k=1.025, strength=0.3, light=(ex_x + ex_w / 2, y_e3))
    frame(t_two6 - 0.05, *boxE2, rot=-0.15, strength=0.3, light=(XR, yb - 2 * P))
    frame(t_seven7 + 0.2, *boxE2, rot=-0.1, k=1.008, strength=0.32, light=(XR, yb - 3 * P))
    frame(t_four7 + 0.3, *boxE2, rot=0.0, k=1.016, strength=0.32, light=(XR, yb - 5 * P))
    frame(t8 + 0.15, *boxE2, rot=0.1, k=1.022, strength=0.32, light=((lx0 + fx1) / 2, yb - 4 * P))
    frame(max(E(8) + 0.05, t_owe8 + 0.45), *boxE2, rot=0.15, k=1.028, strength=0.32, light=((lx0 + fx1) / 2, yb - 4 * P))

    # ------------------------------------------------ camera: F, G, H
    frame(t9 + 0.3, *boxF, rot=-0.2, strength=0.3, light=(XR, (F0 + F1) / 2))
    frame(t_six9 + 0.3, *boxF, rot=-0.12, k=1.01, strength=0.32, light=(XR, (spF[2][0] + spF[-1][1]) / 2))
    frame(t_more9 + 0.3, *boxF, rot=-0.05, k=1.02, strength=0.32, light=(XR, y_tot))
    frame(E(9) + 0.05, *boxF, rot=0.0, k=1.026, strength=0.32, light=(XR, y_tot))
    boxG10 = (XR - BW / 2 - 40, G0 - 60, XR + BW / 2 + 40, cG.y0 + chG + 220)
    frame(t10 + 0.3, *boxG10, rot=0.2, strength=0.3, light=(XR, cG.y0 + chG / 2))
    frame(t_alt + 0.3, *boxG10, rot=0.12, k=1.015, strength=0.32, light=(XR, cG.y0 + chG / 2))
    frame(t11 + 0.2, *boxG, rot=0.05, k=1.016, strength=0.32, light=(XR, (pk[1] + pk[3]) / 2 - 300))
    frame(max(E(11) + 0.05, t_roll11 + 0.45), *boxG, rot=0.0, k=1.022, strength=0.32, light=(XR, (pk[1] + pk[3]) / 2 - 300))
    frame(t12 + 0.3, *boxH, rot=-0.2, strength=0.3, light=(XR, (H0 + H1) / 2))
    frame(t_fee12 + 0.25, *boxH, rot=-0.1, k=1.012, strength=0.32, light=(XR, y_h1))
    frame(t_apr12 + 0.3, *boxH, rot=0.0, k=1.02, strength=0.32, light=(XR, y_h2))

    # ============================================================ the loop: left onto the frame-0 key of A
    hold0 = math.ceil((dur - 0.6) * 30) / 30
    t_A = hold0 - 0.06
    t_back = t_A - 0.6
    frame(t_back, *boxH, rot=0.05, k=1.024, strength=0.32, light=(XR, y_h2))
    a_key(t_A, k=1.0, rot=-0.3)
    for it in (impA["bor"], impA["due"], cdy):                   # line 2's imprints leave during the whip
        it.t_out = t_back + 0.05

    def wob(t):
        hx = 7 * math.sin(t * 0.83 + 1.3) + 4 * math.sin(t * 1.71 + 0.2) + 2.5 * math.sin(t * 3.3)
        hy = 6 * math.sin(t * 0.67 + 2.1) + 3.5 * math.sin(t * 1.93 + 1.1) + 2 * math.sin(t * 2.9 + 0.5)
        hr = 0.12 * math.sin(t * 0.51 + 0.4) + 0.05 * math.sin(t * 1.37)
        return hx, hy, hr
    k0 = [k for k in film.cam_keys if k[0] == 0.0][0]
    w0 = wob(0.0)
    n0 = int(math.ceil((dur - 0.6) * 30))
    hold = [n / 30 for n in range(n0, int(math.floor(dur * 30)) + 1)] + [dur]
    assert t_A < hold[0] - 0.05 and t_back > t_apr12 + 0.5, ("no room for the loop hold", t_back, t_A, hold[0])
    assert t_back + 0.05 + 0.6 < hold[0], "line-2 imprints must be gone before the hold"
    for th in hold:
        w1 = wob(th)
        film.cam_keys.append((th, k0[1] + (w0[0] - w1[0]) / k0[3], k0[2] + (w0[1] - w1[1]) / k0[3], k0[3], k0[4] + w0[2] - w1[2]))
    f0 = [f for f in film.focus_keys if f[0] == 0.0][0]
    film.focus(dur - 0.6, *f0[1:])
    film.focus(dur, *f0[1:])
    film._cam = None
    for th in hold:
        c0_, c1_ = film.camera(0.0), film.camera(th)
        assert max(abs(a - b) for a, b in zip(c0_, c1_)) < 1e-3, (th, c0_, c1_)
    add(Band(film, 0.655, 0.012, top=False))                       # clean from 65.5 % down: the source line and
    add(Band(film, 0.066, 0.016, top=True))                        # the captions sit on the plain wall
    add(Disclaimer(F.DISCLAIMER_TXT))
    cue("whoosh", t_back + 0.2, 0.3)
    cue("clock", W(2, "for") - 0.1, 0.35, dur=2.0)
    cue("ticks", t_f0, 0.35)
    cue("riser", t7 - 0.5, 0.12, dur=max(0.6, t_four7 - t7 + 0.5))
    film._zA = zA
    film._layout = geo
    film._timing_report = T.report()
    return film
