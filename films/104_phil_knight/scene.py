"""104 HOW DID NIKE START? A $50 LOAN AND SOMEONE ELSE'S BRAND.  Vertical Short (1080x1920) on this film's own board,
THE CINDER TRACK (make_board.py): the camera hangs straight above a 1960s running track at dusk, brick-red cinder with
lime lane lines, a concrete kerb and the infield grass, the floodlights pooling on it. The story is one lap. It runs
DOWN the back straight (the start: the loan, the car, the first year's sales, the day job), round the bottom bend
(the catch: the brand was the supplier's), UP the home straight (1972, his own brand, the finish: $46.4 billion, the
lessons), and the last line follows the top bend back to the start line, so the Short loops the way a lap does.

Everything on the track belongs at a track meet: paper race bibs held by safety pins, plain shoe boxes with typed
labels, a photo print, an official's clipboard, a chrome stopwatch, a blue prize ribbon, a finish tape, and lettering
painted in lime like the track's own markings. No logo or trademarked artwork anywhere: names are set in plain type.
One colour per meaning, kept the whole film: GOLD = money and what is his own; LIME = the track's paint (words);
RED = the catch (a stamp, a strike); navy bands on the bibs.

Remake of 062_phil_knight: every figure comes from facts.py (the old spec's constants, source comments and asserts,
plus checks of every string shown); script.json fact_notes maps them line by line. Nothing was researched again.
Figures appear whole on their word (land=True): no frame ever shows a passing number.

    back straight (x = XL, going down)            home straight (x = XR, going up)
    A  HOOK (frame 0): HOW DID / NIKE START?,     H  THE LESSONS, painted with lane numbers 1, 2 (lines 13-14)
       start line, bibs $50 and $46.4 BILLION     G  THE FINISH: the tape snaps, $46.4 BILLION (line 12)
       (lines 1-2, 15)                            F  1972: THE TIGER DEAL struck, ENDED; NIKE, his company's own brand
    B  SHOE DOG: shoe boxes, the Valiant print       (lines 10-11)
       (lines 3-4)
    C  the clipboard: ABOUT $8,000 (line 5)
    D  the stopwatch, BY DAY: CPA; FULL-TIME BY
       1969, the ribbon BLUE RIBBON SPORTS (6-7)
                       E  THE CATCH, on the bottom bend: the Tiger shoe box, NOT HIS, OWNED BY ONITSUKA (8-9)

World units are 4K px at zoom 1; a vertical frame at zoom z shows 3840/z x 6827/z. kit.Cam keeps every hero in the top
70 % / left 88 %; TrackBand (this film's CaptionBand) keeps the caption band clean. Every time comes from the voice
(kit.Timing).

Items written here: Track (cinder ring, kerb, lime lines, start / finish lines), TrackBand (the caption band for this
board), TrackVeil (a feathered veil that redraws grass + track), Paint (worn lane paint / print, land=True, q_from), Bib
(paper race bib with safety pins), ShoeBox (closed, or open with a pair of plain shoes), PaperLabel, Clipboard, Pencil,
Stopwatch, Ribbon (prize ribbon), FinishTape (snaps on its word); Glow and Flash come from 101-103.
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
from kit import Cam, Timing, fit                                                 # noqa: E402
from engine import (LOOKS, SAMPLING, Film, Item, PenMark, Print, Stamp, clamp, ease_in_out,  # noqa: E402
                    ease_out_cubic, paint, partial_path, ramp, text_width, tile_image)

# ------------------------------------------------------------------ the look
LIME = (240, 236, 222)           # lime paint on the cinder
LIME_M = (206, 194, 180)         # small painted print (thinner coat)
GOLD = (246, 196, 64)            # money, his own
RED = (226, 66, 44)              # the catch (paint on cinder)
STAMP = (184, 30, 24)            # red ink on paper
PAPER = (244, 240, 230)
PAPER_EDGE = (210, 202, 186)
INK = (28, 26, 28)               # print on paper
INK_M = (84, 78, 74)
NAVY = (14, 30, 58)
RIBBON = (30, 74, 172)
CHROME = (196, 200, 206)
BG = (14, 22, 14)
DIM = (6, 5, 4)
WARM = (255, 214, 160)           # floodlight

IN, LW = 2400.0, 4000.0 / 3      # infield half-width (the kerb), lane width (three lanes)
OUT = IN + 3 * LW                # 6400: the outer edge
XL, XR = -(IN + 1.5 * LW), IN + 1.5 * LW    # the straights' centre lines (-4400, 4400)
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


_CAP = {}


def cap_h(res, font, size):
    """Cap height measured on the H glyph (some fonts, e.g. Special Elite, report a wrong fCapHeight)."""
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
    """A thing dropped onto the track: (scale, alpha, lift 0..1)."""
    if t_in <= 0:
        return 1.0, 1.0, 0.0
    u = ramp(t, t_in, dur)
    return 1 + 0.14 * (1 - ease_out_cubic(u)), ramp(t, t_in, 0.08), 1 - ease_out_cubic(u)


def mult(a):
    p = skia.Paint(); p.setAlphaf(clamp(a)); p.setBlendMode(skia.BlendMode.kMultiply)
    return p


def shadow_rr(c, rr, a, lift=0.0, dx=36, dy=56, blur=40):
    c.save(); c.translate(dx * (1 + 2 * lift), dy * (1 + 2 * lift))
    c.drawRRect(rr, paint((0, 0, 0), a, blur=blur * (1 + lift)))
    c.restore()


def stadium(r, y1):
    """The lane at distance r from the centre line: a stadium, bends centred on (0, 0) and (0, y1)."""
    return rrect(-r, -r, r, y1 + r, r)


# ------------------------------------------------------------------ the track
class Track(Item):
    """The running track over the grass board: a stadium ring of cinder (the cinder tile, clipped), a concrete kerb
    on the infield side, lime lane lines with a powdery edge, a start line across the back straight and a finish line
    across the home straight. Static; drawn every frame (tiles + a few strokes)."""
    z = -95

    def __init__(self, y1, start_y, finish_y):
        super().__init__(-5.0, None, None, False)
        self.y1, self.start_y, self.finish_y = y1, start_y, finish_y
        self.outer, self.inner = stadium(OUT + 60, y1), stadium(IN, y1)
        self.lines = [IN + LW * k for k in (1, 2, 3)]

    def bounds(self, res):
        return self.outer.rect().makeOutset(400, 400)

    def draw(self, c, res, t, marks=True):
        view = res.view
        r = skia.Rect.MakeLTRB(max(view.left(), self.outer.rect().left()), max(view.top(), self.outer.rect().top()),
                               min(view.right(), self.outer.rect().right()), min(view.bottom(), self.outer.rect().bottom()))
        if r.width() <= 0 or r.height() <= 0:
            return
        # the cinder ring
        c.save()
        c.clipRRect(self.outer, skia.ClipOp.kIntersect, True)
        c.clipRRect(self.inner, skia.ClipOp.kDifference, True)
        tile_image(c, res.image("cinder.png", 1024), r, 2458, clip=False)
        # damp, darker cinder along the outer edge and against the kerb
        for rr_, w_, a_ in ((self.outer, 260, 0.35), (self.inner, 160, 0.3)):
            c.drawRRect(rr_, paint((20, 8, 4), a_, stroke=w_, blur=90))
        c.restore()
        # the grass edge outside the track: a thin dark line where the turf starts
        c.drawRRect(self.outer, paint((10, 14, 8), 0.5, stroke=30, blur=10))
        # the kerb: concrete, its lane-side face catching the light, a shadow on the grass
        kerb = stadium(IN - 55, self.y1)
        c.drawRRect(stadium(IN - 95, self.y1), paint((0, 0, 0), 0.5, stroke=70, blur=24))
        c.drawRRect(kerb, paint((176, 172, 160), 1.0, stroke=110))
        c.drawRRect(stadium(IN - 18, self.y1), paint((222, 218, 206), 0.8, stroke=28))
        # lime lane lines (the outer edge line too): a powder halo, then the line, thin enough to show the grit
        for rr_ in [stadium(x, self.y1) for x in self.lines]:
            c.drawRRect(rr_, paint(LIME, 0.10, stroke=150, blur=40))
            c.drawRRect(rr_, paint(LIME, 0.62, stroke=52))
        # the start line (back straight) and the finish line (home straight)
        for y, x0, x1 in (() if not marks else ((self.start_y, -OUT, -IN), (self.finish_y, IN, OUT))):
            rect = skia.Rect.MakeLTRB(x0, y - 45, x1, y + 45)
            c.drawRect(rect.makeOutset(30, 40), paint(LIME, 0.10, blur=40))
            c.drawRect(rect, paint(LIME, 0.66))


class TrackBand(Item):
    """kit.CaptionBand for this board: everything below `top` of the frame is covered with the grass board AND the
    track again (both world-anchored, so it is the ground itself, not a patch). Nothing can sit behind the captions."""
    z = 95

    def __init__(self, film, track, top=0.70, soft=0.025):
        super().__init__(-5.0, None, None, False)
        self.board, self.track, self.top, self.soft = film.board, track, top, soft

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, H = size.width(), size.height()
        y0, y1 = H * (self.top - self.soft), H * self.top
        m = c.getTotalMatrix()
        c.save(); c.resetMatrix()
        band = skia.Rect.MakeLTRB(0, y0, W, H)
        c.saveLayer(band, skia.Paint())
        c.setMatrix(m)
        tile_image(c, res.image(self.board.texture, 1024), res.view, self.board.tile, clip=False)
        self.track.draw(c, res, t, marks=False)
        c.resetMatrix()
        g = skia.GradientShader.MakeLinear([skia.Point(0, y0), skia.Point(0, y1)], [skia.Color(0, 0, 0, 0), skia.Color(0, 0, 0, 255)])
        mp = skia.Paint(); mp.setShader(g); mp.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(band, mp)
        c.restore(); c.restore()


class TrackVeil(Item):
    """An old cluster sinks back into the track: the ground (grass + track) drawn again over a world rectangle at
    `strength`, fading in over `dur`; t_out lifts it."""
    z = 90

    def __init__(self, film, track, x0, y0, x1, y1, t_in, t_out=None, strength=1.0, dur=0.5):
        super().__init__(t_in, t_out, None, False)
        self.board, self.track, self.strength, self.dur = film.board, track, strength, dur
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
        tile_image(c, res.image(self.board.texture, 1024), r, self.board.tile)
        self.track.draw(c, res, t)
        fp = skia.Paint(AntiAlias=True, Color=skia.Color(255, 255, 255, 255))       # feathered edges: no seam
        fp.setBlendMode(skia.BlendMode.kDstIn)
        fp.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 200))
        c.drawRect(self.rect.makeInset(320, 320), fp)
        c.restore()


# ------------------------------------------------------------------ atmosphere (from 101-103)
class Glow(Item):
    """A soft pool of light (screen blend): a floodlight on the track."""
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


# ------------------------------------------------------------------ type
class Paint(Item):
    """Lettering. On the track (worn=True) it is lime line paint: flat, slightly worn (specks of cinder show through),
    a faint dark halo so it reads over the lane lines; it is painted on left to right (wipe = seconds) or rises in.
    On paper (worn=False, halo=0) it is print or typewriter ink. land=True is for FIGURES: the text appears whole at
    t_in with a small pop (never a partial or passing number). pulses=(t, ...) swell it briefly. rot / pivot turn it
    with the paper it sits on. y is the baseline."""
    z = 60

    def __init__(self, text, x, y, size, t_in=-5.0, rgb=LIME, font="paint", align="center", track=0.02, max_w=None,
                 wipe=0.0, land=False, hit=None, worn=True, halo=0.45, t_out=None, z=None, sound=None, rot=0.0,
                 pivot=None, pulses=(), alpha=1.0, q_from=None):
        super().__init__(t_in if q_from is None else q_from, t_out, z, sound is not None or bool(hit))
        self.q_from = q_from
        self.text, self.x, self.y, self.size, self.rgb, self.font, self.align = text, x, y, size, rgb, font, align
        self.track, self.max_w, self.wipe, self.land, self.hit = track, max_w, wipe, land, hit
        self.worn, self.halo, self.sound, self.rot, self.pivot, self.pulses, self.alpha = (worn, halo, sound, rot, pivot,
                                                                                         tuple(pulses), alpha)
        self.t_land = t_in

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
        if self.halo > 0:
            dtext(c, res, text, x0, y + size * 0.02, size, self.font, paint((0, 0, 0), self.halo * a, blur=size * 0.06),
                  self.track, "left")
        if self.worn:
            rect = skia.Rect.MakeLTRB(x0 - 40, y - size * 1.1, x0 + w + 40, y + size * 0.3)
            c.saveLayerAlpha(rect, int(255 * clamp(a)))
            dtext(c, res, text, x0, y, size, self.font, paint(rgb), self.track, "left")
            wp = skia.Paint(); wp.setBlendMode(skia.BlendMode.kDstOut); wp.setAlphaf(0.75)
            c.drawImageRect(res.wear(), rect, SAMPLING, wp)
            c.restore()
        else:
            dtext(c, res, text, x0, y, size, self.font, paint(rgb, a), self.track, "left")
        c.restore()


# ------------------------------------------------------------------ paper race bibs
def safety_pin(c, x, y, ang, L=250, a=1.0):
    """A steel safety pin lying flat: a coil at one end, the clasp head at the other."""
    c.save(); c.translate(x, y); c.rotate(ang)
    c.drawLine(-L / 2 + 6, 14, L / 2 + 6, 14, paint((0, 0, 0), 0.45 * a, stroke=16, blur=6))
    steel = (206, 208, 212)
    c.drawLine(-L / 2 + 30, -9, L / 2 - 40, -9, paint(steel, a, stroke=11))
    c.drawLine(-L / 2 + 30, 9, L / 2 - 30, 9, paint(steel, a, stroke=11))
    c.drawCircle(-L / 2 + 26, 0, 20, paint(steel, a, stroke=10))                       # the coil
    c.drawRRect(rrect(L / 2 - 58, -24, L / 2 + 4, 24, 14), paint((176, 178, 184), a))  # the clasp head
    c.drawLine(-L / 2 + 30, -12, L / 2 - 60, -12, paint((255, 255, 255), 0.55 * a, stroke=3))
    c.restore()


class Bib(Item):
    """A paper race bib lying on the track, held by four safety pins at its corners: a navy band across the top with
    its line of print, the big number in black, an optional word under it and a small foot line. It is there at frame
    0 when t_in <= 0, else it drops in. glints=(t, ...) lift it a little and run a sheen across it (on its word)."""
    z = 40

    def __init__(self, res, cx, top, w, h, head, number, sub=None, foot=None, t_in=-5.0, rot=0.0, band=NAVY,
                 num_size=1000, sub_size=330, head_size=170, foot_size=150, glints=(), t_out=None):
        super().__init__(t_in, t_out, None, True)
        self.cx, self.top, self.w, self.h, self.rot, self.band = cx, top, w, h, rot, band
        self.head, self.number, self.sub, self.foot, self.glints = head, number, sub, foot, tuple(glints)
        self.band_h = h * 0.17
        inner = w * 0.84
        self.hs = min(head_size, fit(res, head, w * 0.66, "paintm", 0.08))       # clear of the safety pins
        self.ns = min(num_size, fit(res, number, inner, "paint", 0.0))
        self.ss = min(sub_size, fit(res, sub, inner, "paint", 0.06)) if sub else 0
        self.fs = min(foot_size, fit(res, foot, inner, "paintm", 0.04)) if foot else 0
        # stack number (+ sub) in the space between the band and the foot line
        top_y = top + self.band_h
        bot_y = top + h - (self.fs * 1.9 if foot else h * 0.08)
        nh = cap_h(res, "paint", self.ns)
        sh = cap_h(res, "paint", self.ss) if sub else 0
        gap = self.ns * 0.16 if sub else 0
        room = (bot_y - top_y) * 0.86
        if nh + gap + sh > room:                            # too tall for the bib: scale number and word together
            k = room / (nh + gap + sh)
            self.ns, self.ss, nh, sh, gap = self.ns * k, self.ss * k, nh * k, sh * k, gap * k
        blk = nh + gap + sh
        y0 = top_y + (bot_y - top_y - blk) / 2
        self.num_y = y0 + nh
        self.sub_y = self.num_y + gap + sh
        self.foot_y = top + h - self.fs * 0.95
        self.rect = skia.Rect.MakeLTRB(cx - w / 2, top, cx + w / 2, top + h)

    def num_center(self):
        return self.cx, self.num_y - self.ns * 0.35

    def bounds(self, res):
        return self.rect.makeOutset(500, 500)

    def cues(self):
        return ([("pop", self.t_in, 0.45, {})] if self.t_in > 0 else []) + [("slide", g, 0.22, {}) for g in self.glints]

    def draw(self, c, res, t):
        s, a, lift = drop(t, self.t_in)
        a *= self.fade(t)
        if a <= 0:
            return
        sheen = None
        for g in self.glints:
            if g <= t < g + 0.75:
                u = (t - g) / 0.75
                lift = max(lift, 0.35 * math.sin(math.pi * u))
                s *= 1 + 0.035 * math.sin(math.pi * u)
                sheen = u
        r0 = self.rect
        cx, cy = r0.centerX(), r0.centerY()
        c.save(); c.rotate(self.rot, cx, cy)
        c.translate(cx, cy); c.scale(s, s); c.translate(-cx, -cy)
        rr = skia.RRect.MakeRectXY(r0, 36, 36)
        shadow_rr(c, rr, 0.55 * a, lift)
        c.drawRRect(rr, paint(PAPER, a))
        c.save(); c.clipRRect(rr, skia.ClipOp.kIntersect, True)
        tile_image(c, res.image("paper.png", 1024), r0, 1300, mult(0.22 * a))
        # two soft creases where the bib was folded
        for fy, sgn in ((0.52, 1), (0.30, -1)):
            y = r0.top() + r0.height() * fy
            g = skia.GradientShader.MakeLinear([skia.Point(0, y - 90), skia.Point(0, y + 90)],
                                               [skia.Color(0, 0, 0, 0), skia.Color(0, 0, 0, 22 if sgn > 0 else 14),
                                                skia.Color(255, 255, 255, 18), skia.Color(0, 0, 0, 0)], [0.0, 0.48, 0.52, 1.0])
            gp = skia.Paint(AntiAlias=True); gp.setShader(g); gp.setAlphaf(a)
            c.drawRect(skia.Rect.MakeLTRB(r0.left(), y - 90, r0.right(), y + 90), gp)
        c.drawRect(skia.Rect.MakeLTRB(r0.left(), r0.top(), r0.right(), r0.top() + self.band_h), paint(self.band, a))
        c.restore()
        c.drawRRect(rr, paint(PAPER_EDGE, 0.8 * a, stroke=4))
        dtext(c, res, self.head, cx, r0.top() + self.band_h / 2 + cap_h(res, "paintm", self.hs) / 2, self.hs, "paintm",
              paint(PAPER, a), 0.08)
        dtext(c, res, self.number, cx, self.num_y, self.ns, "paint", paint(INK, a), 0.0)
        if self.sub:
            dtext(c, res, self.sub, cx, self.sub_y, self.ss, "paint", paint(INK, a), 0.06)
        if self.foot:
            dtext(c, res, self.foot, cx, self.foot_y, self.fs, "paintm", paint(INK_M, a), 0.04)
        if sheen is not None:
            x = r0.left() - 400 + (r0.width() + 800) * ease_in_out(sheen)
            g = skia.GradientShader.MakeLinear([skia.Point(x - 300, r0.top()), skia.Point(x + 300, r0.bottom())],
                                               [skia.Color(255, 255, 255, 0), skia.Color(255, 250, 230, 70), skia.Color(255, 255, 255, 0)],
                                               [0.0, 0.5, 1.0])
            gp = skia.Paint(AntiAlias=True); gp.setShader(g)
            c.save(); c.clipRRect(rr, skia.ClipOp.kIntersect, True); c.drawRect(r0, gp); c.restore()
        m = 95
        for (px, py), ang in (((r0.left() + m, r0.top() + m), -38), ((r0.right() - m, r0.top() + m), 38),
                              ((r0.left() + m, r0.bottom() - m), 38), ((r0.right() - m, r0.bottom() - m), -38)):
            safety_pin(c, px, py, ang, L=230, a=a)
        c.restore()


# ------------------------------------------------------------------ shoe boxes and shoes
def shoe_path(L, W):
    """Outline of a left running shoe seen from above, toe up, centred on (0, 0): length L, width W at the ball."""
    p = skia.Path()
    pts = [(0.03, -0.50), (0.17, -0.46), (0.25, -0.30), (0.24, -0.16), (0.17, 0.00), (0.15, 0.16), (0.17, 0.33),
           (0.12, 0.47), (0.00, 0.50), (-0.13, 0.46), (-0.18, 0.30), (-0.19, 0.10), (-0.24, -0.12), (-0.24, -0.30),
           (-0.15, -0.46)]
    pts = [(x * W / 0.5, y * L) for x, y in pts]
    n = len(pts)
    p.moveTo(*pts[0])
    for i in range(n):                                   # Catmull-Rom through the points, closed
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        p.cubicTo(c1[0], c1[1], c2[0], c2[1], p2[0], p2[1])
    p.close()
    return p


def draw_shoe(c, x, y, L, ang, mirror=False, a=1.0):
    """A plain running shoe (no stripes, no marks): white leather upper, gum sole edge, laces, a padded collar."""
    W = L * 0.36
    c.save(); c.translate(x, y); c.rotate(ang)
    if mirror:
        c.scale(-1, 1)
    sole = shoe_path(L * 1.03, W * 1.08)
    c.save(); c.translate(26, 40); c.drawPath(sole, paint((0, 0, 0), 0.5 * a, blur=26)); c.restore()
    c.drawPath(sole, paint((150, 104, 66), a))                                     # gum sole edge
    up = shoe_path(L * 0.985, W * 0.98)
    g = skia.GradientShader.MakeLinear([skia.Point(-W, -L / 2), skia.Point(W, L / 2)],
                                       [skia.Color(246, 243, 236), skia.Color(214, 210, 200)])
    gp = skia.Paint(AntiAlias=True); gp.setShader(g); gp.setAlphaf(a)
    c.drawPath(up, gp)
    c.drawPath(up, paint((150, 146, 138), 0.8 * a, stroke=6))
    # toe-cap stitching and the heel counter
    tc = skia.Path(); tc.moveTo(-W * 0.44, -L * 0.30); tc.quadTo(0, -L * 0.40, W * 0.46, -L * 0.29)
    pe = paint((140, 136, 128), 0.8 * a, stroke=5); pe.setPathEffect(skia.DashPathEffect.Make([14, 10], 0))
    c.drawPath(tc, pe)
    hc = skia.Path(); hc.moveTo(-W * 0.33, L * 0.36); hc.quadTo(0, L * 0.30, W * 0.33, L * 0.37)
    c.drawPath(hc, pe)
    # tongue, eyelets and laces
    c.drawRRect(rrect(-W * 0.15, -L * 0.20, W * 0.15, L * 0.16, W * 0.1), paint((228, 224, 214), a))
    ys = [-L * 0.16 + i * L * 0.065 for i in range(6)]
    for yy in ys:
        for sx in (-1, 1):
            c.drawCircle(sx * W * 0.19, yy, W * 0.035, paint((120, 116, 110), a))
    for i in range(len(ys) - 1):
        c.drawLine(-W * 0.19, ys[i], W * 0.19, ys[i + 1], paint((250, 250, 248), a, stroke=W * 0.05))
        c.drawLine(W * 0.19, ys[i], -W * 0.19, ys[i + 1], paint((236, 236, 232), a, stroke=W * 0.05))
    c.drawLine(-W * 0.19, ys[0], W * 0.19, ys[0], paint((250, 250, 248), a, stroke=W * 0.05))
    # the collar: the opening for the foot, a dark lining and a padded rim
    col = skia.Rect.MakeLTRB(-W * 0.17, L * 0.22, W * 0.17, L * 0.43)
    c.drawOval(col.makeOutset(W * 0.07, W * 0.06), paint((214, 208, 196), a))
    c.drawOval(col.makeOutset(W * 0.07, W * 0.06), paint((150, 144, 134), 0.6 * a, stroke=4))
    g = skia.GradientShader.MakeLinear([skia.Point(0, L * 0.22), skia.Point(0, L * 0.43)],
                                       [skia.Color(70, 62, 58), skia.Color(132, 120, 108)])
    cp = skia.Paint(AntiAlias=True); cp.setShader(g); cp.setAlphaf(a)
    c.drawOval(col, cp)
    c.restore()


class ShoeBox(Item):
    """A plain card shoe box on the track, seen from above. Closed: the lid with its rim and a typed paper label
    (rows = [(text, size, font, rgb)]). Open (shoes=True): the box without its lid, tissue paper and a pair of plain
    running shoes inside. Drops in at t_in."""
    z = 34

    def __init__(self, res, cx, cy, w, h, t_in, rot=0.0, rows=(), shoes=False, card=(150, 166, 176), label_w=0.62,
                 t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.cx, self.cy, self.w, self.h, self.rot, self.shoes, self.card = cx, cy, w, h, rot, shoes, card
        self.lw, self.lh = w * label_w, 0.0
        self.rows = []
        if rows:
            sizes = [min(s, fit(res, tx, self.lw - 120, fn, 0.02)) for tx, s, fn, _ in rows]
            caps = [cap_h(res, fn, sz) for (_, _, fn, _), sz in zip(rows, sizes)]
            gaps = [sz * 0.42 for sz in sizes]
            self.lh = sum(caps) + sum(gaps[1:]) + 180
            y = -self.lh / 2 + 90
            for (tx, s, fn, rgb), sz, ch, gp in zip(rows, sizes, caps, gaps):
                y += ch
                self.rows.append((tx, sz, fn, rgb, y))
                y += gp

    def bounds(self, res):
        r = max(self.w, self.h) * 0.75 + 300
        return skia.Rect.MakeLTRB(self.cx - r, self.cy - r, self.cx + r, self.cy + r)

    def label_rect(self):
        """The label's rect in world units (unrotated), for marks placed on it."""
        return skia.Rect.MakeLTRB(self.cx - self.lw / 2, self.cy - self.lh / 2, self.cx + self.lw / 2, self.cy + self.lh / 2)

    def cues(self):
        return [("pop", self.t_in, 0.4, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        s, a, lift = drop(t, self.t_in)
        a *= self.fade(t)
        if a <= 0:
            return
        w, h = self.w, self.h
        c.save(); c.translate(self.cx, self.cy); c.rotate(self.rot); c.scale(s, s)
        box = rrect(-w / 2, -h / 2, w / 2, h / 2, 14)
        shadow_rr(c, box, 0.6 * a, lift, dx=40, dy=64, blur=44)
        if self.shoes:
            # the open box: card walls, a darker floor, white tissue, two shoes heel to toe
            c.drawRRect(box, paint(shade(self.card, 0.92), a))
            inner = rrect(-w / 2 + 50, -h / 2 + 50, w / 2 - 50, h / 2 - 50, 8)
            c.drawRRect(inner, paint(shade(self.card, 0.55), a))
            c.save(); c.clipRRect(inner, skia.ClipOp.kIntersect, True)
            rng = np.random.default_rng(7)
            for _ in range(9):                                            # crumpled tissue sheets
                px, py = rng.uniform(-w * 0.45, w * 0.45), rng.uniform(-h * 0.45, h * 0.45)
                pth = skia.Path(); n = 7
                for k in range(n):
                    ang_ = 2 * math.pi * k / n
                    rr_ = rng.uniform(0.18, 0.32) * w
                    (pth.moveTo if k == 0 else pth.lineTo)(px + rr_ * math.cos(ang_), py + rr_ * 0.6 * math.sin(ang_))
                pth.close()
                c.drawPath(pth, paint((244, 242, 238), 0.55 * a))
                c.drawPath(pth, paint((200, 196, 190), 0.4 * a, stroke=4))
            c.drawRect(skia.Rect.MakeLTRB(-w / 2, -h / 2, w / 2, -h / 2 + 90), paint((0, 0, 0), 0.35 * a, blur=40))
            c.restore()
            L = min(w * 0.70, h * 1.22)
            draw_shoe(c, -w * 0.04, -h * 0.215, L, 90, False, a)
            draw_shoe(c, w * 0.04, h * 0.215, L, -90, True, a)
        else:
            g = skia.GradientShader.MakeLinear([skia.Point(-w / 2, -h / 2), skia.Point(w / 2, h / 2)],
                                               [skia.Color(*lighten(self.card, 0.08)), skia.Color(*shade(self.card, 0.9))])
            gp = skia.Paint(AntiAlias=True); gp.setShader(g); gp.setAlphaf(a)
            c.drawRRect(box, gp)
            c.save(); c.clipRRect(box, skia.ClipOp.kIntersect, True)
            tile_image(c, res.image("paper.png", 1024), box.rect(), 900, mult(0.35 * a))
            c.restore()
            c.drawRRect(rrect(-w / 2 + 40, -h / 2 + 40, w / 2 - 40, h / 2 - 40, 10), paint(shade(self.card, 0.78), 0.8 * a, stroke=8))
            c.drawRRect(box, paint(shade(self.card, 0.6), a, stroke=6))
            if self.rows:
                lr = rrect(-self.lw / 2, -self.lh / 2, self.lw / 2, self.lh / 2, 10)
                c.drawRRect(lr, paint(PAPER, a))
                c.save(); c.clipRRect(lr, skia.ClipOp.kIntersect, True)
                tile_image(c, res.image("paper.png", 1024), lr.rect(), 900, mult(0.25 * a))
                c.restore()
                c.drawRRect(lr, paint(PAPER_EDGE, a, stroke=4))
                for tx, sz, fn, rgb, y in self.rows:
                    dtext(c, res, tx, 0, y, sz, fn, paint(rgb, a), 0.02)
        c.restore()


class PaperLabel(Item):
    """A typed paper label slapped onto a box: white paper, a faint fibre, typewriter rows [(text, size, font, rgb)]."""
    z = 48

    def __init__(self, res, cx, cy, w, rows, t_in, rot=0.0):
        super().__init__(t_in, None, None, True)
        self.cx, self.cy, self.w, self.rot = cx, cy, w, rot
        sizes = [min(sz, fit(res, tx, w - 160, fn, 0.03)) for tx, sz, fn, _ in rows]
        caps = [cap_h(res, fn, sz) for (_, _, fn, _), sz in zip(rows, sizes)]
        self.h = sum(caps) + 0.5 * sum(sizes[1:]) + 200
        y = cy - self.h / 2 + 100
        self.rows = []
        for (tx, _, fn, rgb), sz, ch in zip(rows, sizes, caps):
            y += ch
            self.rows.append((tx, sz, fn, rgb, y))
            y += sz * 0.5

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.cx - self.w, self.cy - self.w, self.cx + self.w, self.cy + self.w)

    def cues(self):
        return [("pop", self.t_in, 0.35, {})]

    def draw(self, c, res, t):
        s, a, lift = drop(t, self.t_in, 0.25)
        if a <= 0:
            return
        c.save(); c.translate(self.cx, self.cy); c.rotate(self.rot); c.scale(s, s); c.translate(-self.cx, -self.cy)
        r = skia.Rect.MakeLTRB(self.cx - self.w / 2, self.cy - self.h / 2, self.cx + self.w / 2, self.cy + self.h / 2)
        c.drawRect(r.makeOffset(16 * (1 + 2 * lift), 26 * (1 + 2 * lift)), paint((0, 0, 0), 0.45 * a, blur=16))
        c.drawRect(r, paint((250, 248, 242), a))
        c.save(); c.clipRect(r); tile_image(c, res.image("paper.png", 1024), r, 900, mult(0.2 * a)); c.restore()
        c.drawRect(r, paint(PAPER_EDGE, a, stroke=4))
        for tx, sz, fn, rgb, y in self.rows:
            dtext(c, res, tx, self.cx, y, sz, fn, paint(rgb, a), 0.03)
        c.restore()


# ------------------------------------------------------------------ the official's clipboard
class Clipboard(Item):
    """An official's clipboard on the track: a brown hardboard back, a cream card under a chrome clip, a pencil lying
    across. Text on the card is drawn by Paint items (worn=False, halo=0)."""
    z = 32

    def __init__(self, cx, top, w, h, t_in=-5.0, rot=0.0):
        super().__init__(t_in, None, None, True)
        self.cx, self.top, self.w, self.h, self.rot = cx, top, w, h, rot
        self.rect = skia.Rect.MakeLTRB(cx - w / 2, top, cx + w / 2, top + h)
        self.card = skia.Rect.MakeLTRB(cx - w / 2 + 130, top + 260, cx + w / 2 - 130, top + h - 130)

    def bounds(self, res):
        return self.rect.makeOutset(600, 600)

    def cues(self):
        return [("pop", self.t_in, 0.45, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        s, a, lift = drop(t, self.t_in)
        if a <= 0:
            return
        r0 = self.rect
        cx, cy = r0.centerX(), r0.centerY()
        c.save(); c.rotate(self.rot, cx, cy); c.translate(cx, cy); c.scale(s, s); c.translate(-cx, -cy)
        board = skia.RRect.MakeRectXY(r0, 70, 70)
        shadow_rr(c, board, 0.6 * a, lift, dx=44, dy=70, blur=50)
        g = skia.GradientShader.MakeLinear([skia.Point(r0.left(), r0.top()), skia.Point(r0.right(), r0.bottom())],
                                           [skia.Color(134, 96, 62), skia.Color(104, 72, 44)])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g); gp.setAlphaf(a)
        c.drawRRect(board, gp)
        c.drawRRect(board, paint((70, 46, 28), a, stroke=8))
        cr = self.card
        c.drawRect(cr.makeOffset(10, 16), paint((0, 0, 0), 0.35 * a, blur=10))
        c.drawRect(cr, paint(PAPER, a))
        c.save(); c.clipRect(cr); tile_image(c, res.image("paper.png", 1024), cr, 1100, mult(0.22 * a)); c.restore()
        # faint printed rules on the card
        y = cr.top() + 380
        while y < cr.bottom() - 60:
            c.drawLine(cr.left() + 70, y, cr.right() - 70, y, paint((150, 170, 196), 0.28 * a, stroke=4))
            y += 210
        # the chrome clip
        cw = self.w * 0.46
        clip = rrect(cx - cw / 2, r0.top() + 70, cx + cw / 2, r0.top() + 330, 50)
        shadow_rr(c, clip, 0.5 * a, 0, dx=14, dy=24, blur=16)
        g2 = skia.GradientShader.MakeLinear([skia.Point(0, r0.top() + 70), skia.Point(0, r0.top() + 330)],
                                            [skia.Color(236, 238, 242), skia.Color(150, 154, 162), skia.Color(210, 212, 218)],
                                            [0.0, 0.6, 1.0])
        gp2 = skia.Paint(AntiAlias=True); gp2.setShader(g2); gp2.setAlphaf(a)
        c.drawRRect(clip, gp2)
        c.drawRRect(clip, paint((110, 112, 120), a, stroke=5))
        c.drawCircle(cx - cw * 0.32, r0.top() + 200, 26, paint((120, 122, 130), a))
        c.drawCircle(cx + cw * 0.32, r0.top() + 200, 26, paint((120, 122, 130), a))
        c.restore()


class Pencil(Item):
    """A yellow pencil lying on the card: painted hexagonal body, a metal ferrule and pink eraser, a sharpened tip."""
    z = 66

    def __init__(self, x, y, L, ang, t_in=-5.0):
        super().__init__(t_in, None, None, False)
        self.x, self.y, self.L, self.ang = x, y, L, ang

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.L, self.y - self.L, self.x + self.L, self.y + self.L)

    def draw(self, c, res, t):
        s, a, lift = drop(t, self.t_in)
        if a <= 0:
            return
        L, W = self.L, self.L * 0.075
        c.save(); c.translate(self.x, self.y); c.rotate(self.ang)
        c.drawRRect(rrect(-L / 2 + 30, -W / 2 + 40, L / 2 + 30, W / 2 + 40, 10), paint((0, 0, 0), 0.45 * a, blur=16))
        c.drawRect(skia.Rect.MakeLTRB(-L / 2 + W * 1.6, -W / 2, L / 2 - W * 2.2, W / 2), paint((236, 180, 40), a))
        c.drawRect(skia.Rect.MakeLTRB(-L / 2 + W * 1.6, -W / 2, L / 2 - W * 2.2, -W / 6), paint((250, 214, 96), a))
        c.drawRect(skia.Rect.MakeLTRB(-L / 2 + W * 1.6, W / 6, L / 2 - W * 2.2, W / 2), paint((196, 140, 20), a))
        c.drawRect(skia.Rect.MakeLTRB(-L / 2 + W * 0.7, -W / 2, -L / 2 + W * 1.6, W / 2), paint((190, 192, 196), a))
        c.drawRRect(rrect(-L / 2, -W / 2, -L / 2 + W * 0.8, W / 2, W * 0.3), paint((222, 120, 120), a))
        tip = skia.Path(); tip.moveTo(L / 2 - W * 2.2, -W / 2); tip.lineTo(L / 2, 0); tip.lineTo(L / 2 - W * 2.2, W / 2); tip.close()
        c.drawPath(tip, paint((222, 190, 140), a))
        lead = skia.Path(); lead.moveTo(L / 2 - W * 0.7, -W * 0.16); lead.lineTo(L / 2, 0); lead.lineTo(L / 2 - W * 0.7, W * 0.16)
        lead.close()
        c.drawPath(lead, paint((50, 50, 54), a))
        c.restore()


# ------------------------------------------------------------------ the stopwatch
class Stopwatch(Item):
    """A chrome stopwatch lying on the track: the bow ring and crown at the top, a pusher, a white dial with sixty
    ticks (no figures), a small register, a red sweep hand and a glare on the crystal. The hand runs `revs` turns
    from t_run to t_stop (eased), then stands at the top with a click."""
    z = 36

    def __init__(self, cx, cy, R, t_run, t_stop, revs=2.0, t_in=-5.0):
        super().__init__(t_in, None, None, True)
        self.cx, self.cy, self.R, self.t_run, self.t_stop, self.revs = cx, cy, R, t_run, t_stop, revs

    def bounds(self, res):
        R = self.R * 1.7
        return skia.Rect.MakeLTRB(self.cx - R, self.cy - R, self.cx + R, self.cy + R)

    def cues(self):
        out = [("click", self.t_run, 0.5, {}), ("click", self.t_stop, 0.6, {})]
        k = 0
        t = self.t_run + 0.5
        while t < self.t_stop - 0.2 and k < 8:
            out.append(("tick", t, 0.18, {})); t += 0.5; k += 1
        return out

    def angle(self, t):
        u = ramp(t, self.t_run, self.t_stop - self.t_run)
        if u <= 0:
            return 0.0
        e = u * u * (3 - 2 * u) if u < 1 else 1.0
        return 360.0 * self.revs * e

    def draw(self, c, res, t):
        x, y, R = self.cx, self.cy, self.R
        # bow ring and crown
        c.drawCircle(x + 30, y - R * 1.32 + 50, R * 0.21, paint((0, 0, 0), 0.45, stroke=R * 0.07, blur=14))
        c.drawCircle(x, y - R * 1.32, R * 0.21, paint(CHROME, 1.0, stroke=R * 0.07))
        c.drawCircle(x, y - R * 1.32, R * 0.21, paint((255, 255, 255), 0.5, stroke=R * 0.015))
        c.drawRRect(rrect(x - R * 0.13, y - R * 1.14, x + R * 0.13, y - R * 0.92, R * 0.04), paint((170, 174, 180)))
        # pusher at two o'clock
        c.save(); c.rotate(42, x, y)
        c.drawRRect(rrect(x - R * 0.08, y - R * 1.12, x + R * 0.08, y - R * 0.94, R * 0.03), paint((176, 180, 186)))
        c.restore()
        # case
        c.drawCircle(x + 40, y + 64, R * 1.02, paint((0, 0, 0), 0.55, blur=46))
        g = skia.GradientShader.MakeLinear([skia.Point(x - R, y - R), skia.Point(x + R, y + R)],
                                           [skia.Color(246, 248, 250), skia.Color(150, 154, 160), skia.Color(220, 222, 226),
                                            skia.Color(120, 124, 130)], [0.0, 0.45, 0.7, 1.0])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g)
        c.drawCircle(x, y, R, gp)
        c.drawCircle(x, y, R * 0.93, paint((90, 94, 100), 0.8, stroke=R * 0.02))
        # dial
        Rd = R * 0.88
        c.drawCircle(x, y, Rd, paint((240, 238, 230)))
        for k in range(60):
            a = math.radians(k * 6)
            big = k % 5 == 0
            r1, r2 = Rd * (0.80 if big else 0.88), Rd * 0.96
            c.drawLine(x + r1 * math.sin(a), y - r1 * math.cos(a), x + r2 * math.sin(a), y - r2 * math.cos(a),
                       paint((30, 30, 34), 1.0, stroke=R * (0.028 if big else 0.012)))
        # the small register (minutes), at six o'clock
        sx, sy, sr = x, y + Rd * 0.42, Rd * 0.22
        c.drawCircle(sx, sy, sr, paint((30, 30, 34), 0.8, stroke=R * 0.01))
        for k in range(15):
            a = math.radians(k * 24)
            c.drawLine(sx + sr * 0.8 * math.sin(a), sy - sr * 0.8 * math.cos(a), sx + sr * math.sin(a), sy - sr * math.cos(a),
                       paint((30, 30, 34), 0.8, stroke=R * 0.008))
        ang = self.angle(t)
        ma = math.radians(ang / 30.0 * 6)                   # the register turns a step per sweep
        c.drawLine(sx, sy, sx + sr * 0.75 * math.sin(ma), sy - sr * 0.75 * math.cos(ma), paint((30, 30, 34), 1.0, stroke=R * 0.02))
        # the sweep hand
        a = math.radians(ang)
        hx, hy = math.sin(a), -math.cos(a)
        c.drawLine(x - hx * Rd * 0.2 + 14, y - hy * Rd * 0.2 + 22, x + hx * Rd * 0.92 + 14, y + hy * Rd * 0.92 + 22,
                   paint((0, 0, 0), 0.3, stroke=R * 0.025, blur=6))
        c.drawLine(x - hx * Rd * 0.2, y - hy * Rd * 0.2, x + hx * Rd * 0.92, y + hy * Rd * 0.92, paint((198, 36, 28), 1.0, stroke=R * 0.022))
        c.drawCircle(x, y, R * 0.05, paint((198, 36, 28)))
        c.drawCircle(x, y, R * 0.02, paint((240, 200, 190)))
        # crystal glare
        g2 = skia.GradientShader.MakeLinear([skia.Point(x - Rd, y - Rd), skia.Point(x + Rd, y + Rd)],
                                            [skia.Color(255, 255, 255, 0), skia.Color(255, 255, 255, 60), skia.Color(255, 255, 255, 0)],
                                            [0.22, 0.34, 0.48])
        gp2 = skia.Paint(AntiAlias=True); gp2.setShader(g2)
        c.drawCircle(x, y, Rd, gp2)
        c.drawCircle(x, y, Rd, paint((255, 255, 255), 0.35, stroke=R * 0.01))


# ------------------------------------------------------------------ the prize ribbon
class Ribbon(Item):
    """A blue satin prize ribbon lying across the lanes: a pleated rosette at the left end, a band with notched ends,
    the name in gold foil (two lines). It drops in at t_in."""
    z = 42

    def __init__(self, res, x0, cy, L, H, lines, t_in, rot=-2.0):
        super().__init__(t_in, None, None, True)
        self.x0, self.cy, self.L, self.H, self.rot = x0, cy, L, H, rot
        self.R = H * 0.62                                  # rosette radius
        tx0 = x0 + self.R * 1.05
        self.tx = (tx0 + x0 + L - 160) / 2
        self.tw = x0 + L - 220 - tx0
        self.lines = []
        sizes = [min(s, fit(res, tx, self.tw, fn, 0.04)) for tx, s, fn in lines]
        caps = [cap_h(res, fn, sz) for (tx, s, fn), sz in zip(lines, sizes)]
        tot = sum(caps) + 0.28 * sizes[0] * (len(lines) - 1)
        y = cy - tot / 2
        for (tx, s, fn), sz, ch in zip(lines, sizes, caps):
            y += ch
            self.lines.append((tx, sz, fn, y))
            y += 0.28 * sizes[0]

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - self.R - 400, self.cy - self.R - 400, self.x0 + self.L + 400, self.cy + self.R + 400)

    def cues(self):
        return [("slide", self.t_in, 0.5, {})]

    def draw(self, c, res, t):
        s, a, lift = drop(t, self.t_in, 0.4)
        if a <= 0:
            return
        x0, cy, L, H = self.x0, self.cy, self.L, self.H
        c.save(); c.rotate(self.rot, x0 + L / 2, cy)
        c.translate(x0 + L / 2, cy); c.scale(s, s); c.translate(-(x0 + L / 2), -cy)
        band = skia.Path()
        nx = 150
        band.moveTo(x0, cy - H / 2); band.lineTo(x0 + L, cy - H / 2); band.lineTo(x0 + L - nx, cy); band.lineTo(x0 + L, cy + H / 2)
        band.lineTo(x0, cy + H / 2); band.close()
        c.save(); c.translate(36 * (1 + 2 * lift), 56 * (1 + 2 * lift)); c.drawPath(band, paint((0, 0, 0), 0.5 * a, blur=36)); c.restore()
        g = skia.GradientShader.MakeLinear([skia.Point(0, cy - H / 2), skia.Point(0, cy + H / 2)],
                                           [skia.Color(*lighten(RIBBON, 0.18)), skia.Color(*RIBBON), skia.Color(*shade(RIBBON, 0.7)),
                                            skia.Color(*lighten(RIBBON, 0.08))], [0.0, 0.35, 0.8, 1.0])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g); gp.setAlphaf(a)
        c.drawPath(band, gp)
        # satin sheen bands along the ribbon and a gold edge line
        for fy, aa in ((0.22, 0.10), (0.62, 0.06)):
            c.drawRect(skia.Rect.MakeLTRB(x0, cy - H / 2 + H * fy, x0 + L - nx, cy - H / 2 + H * (fy + 0.08)),
                       paint((255, 255, 255), aa * a, blur=16))
        c.drawLine(x0, cy - H / 2 + 46, x0 + L - nx * 0.7, cy - H / 2 + 46, paint(GOLD, 0.85 * a, stroke=10))
        c.drawLine(x0, cy + H / 2 - 46, x0 + L - nx * 0.7, cy + H / 2 - 46, paint(GOLD, 0.85 * a, stroke=10))
        for tx, sz, fn, y in self.lines:
            dtext(c, res, tx, self.tx + 6, y + 10, sz, fn, paint((0, 0, 0), 0.4 * a, blur=6), 0.04)
            dtext(c, res, tx, self.tx, y, sz, fn, paint(GOLD, a), 0.04)
        # the rosette: pleated satin ring, a gold-edged button
        R = self.R
        rx, ry = x0, cy
        c.drawCircle(rx + 36, ry + 56, R, paint((0, 0, 0), 0.5 * a, blur=36))
        n = 28
        for k in range(n):
            a0 = 2 * math.pi * k / n
            a1 = 2 * math.pi * (k + 1) / n
            p = skia.Path(); p.moveTo(rx, ry)
            p.lineTo(rx + R * math.cos(a0), ry + R * math.sin(a0))
            p.quadTo(rx + R * 1.06 * math.cos((a0 + a1) / 2), ry + R * 1.06 * math.sin((a0 + a1) / 2),
                     rx + R * math.cos(a1), ry + R * math.sin(a1))
            p.close()
            c.drawPath(p, paint(lighten(RIBBON, 0.14) if k % 2 else shade(RIBBON, 0.82), a))
        c.drawCircle(rx, ry, R * 0.55, paint(shade(RIBBON, 0.9), a))
        c.drawCircle(rx, ry, R * 0.55, paint(GOLD, a, stroke=R * 0.05))
        c.drawCircle(rx, ry, R * 0.40, paint(GOLD, 0.8 * a, stroke=R * 0.015))
        c.restore()


# ------------------------------------------------------------------ the finish tape
class FinishTape(Item):
    """A white finish tape stretched across the lanes between two small posts. At t_break it snaps in the middle and
    the two halves swing forward (up the straight) round their posts, fluttering."""
    z = 46

    def __init__(self, x0, x1, y, t_break, t_in=-5.0):
        super().__init__(t_in, None, None, True)
        self.x0, self.x1, self.y, self.t_break = x0, x1, y, t_break

    def bounds(self, res):
        L = self.x1 - self.x0
        return skia.Rect.MakeLTRB(self.x0 - 500, self.y - L * 0.6, self.x1 + 500, self.y + 500)

    def cues(self):
        return [("snip", self.t_break, 0.8, {}), ("whoosh", self.t_break + 0.02, 0.3, {})]

    def draw(self, c, res, t):
        x0, x1, y = self.x0, self.x1, self.y
        L = (x1 - x0) / 2
        fa = self.fade(t)
        if fa <= 0:
            return
        if fa < 1:
            c.saveLayerAlpha(None, int(255 * fa))
        self._draw(c, x0, x1, y, L, t)
        if fa < 1:
            c.restore()

    def _draw(self, c, x0, x1, y, L, t):
        for px in (x0, x1):
            c.drawCircle(px + 24, y + 36, 70, paint((0, 0, 0), 0.5, blur=16))
            c.drawCircle(px, y, 70, paint((236, 234, 228)))
            c.drawCircle(px, y, 70, paint((150, 150, 146), 1.0, stroke=10))
        u = ramp(t, self.t_break, 0.6)
        if u <= 0:
            p = skia.Path(); p.moveTo(x0, y)
            p.quadTo((x0 + x1) / 2, y + 40, x1, y)
            c.save(); c.translate(16, 34); c.drawPath(p, paint((0, 0, 0), 0.4, stroke=46, blur=10)); c.restore()
            c.drawPath(p, paint((250, 250, 246), 1.0, stroke=42))
            return
        e = ease_out_cubic(u)
        for sgn, px in ((1, x0), (-1, x1)):
            ang = math.radians(-34 * e + 5 * math.sin(t * 9 + sgn) * (1 - 0.6 * e))
            Lh = L * (1 - 0.05 * e)
            ex, ey = px + sgn * Lh * math.cos(ang), y + Lh * math.sin(ang)
            mx, my = (px + ex) / 2, (y + ey) / 2
            cx_, cy_ = mx + 160 * e * math.sin(t * 7 + sgn), my + 120 * e
            p = skia.Path(); p.moveTo(px, y); p.quadTo(cx_, cy_, ex, ey)
            c.save(); c.translate(16, 34); c.drawPath(p, paint((0, 0, 0), 0.4, stroke=46, blur=10)); c.restore()
            c.drawPath(p, paint((250, 250, 246), 1.0, stroke=42))


# ------------------------------------------------------------------ the film
def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    BOARD.make()                                                   # assets/prep/cinder.png, grass.png (once)
    look = dict(LOOKS["charcoal"], board="grass.png", bg=BG, grade=(1.03, 1.0, 0.95), dim=DIM, glow=0.2, vignette=0.6,
                grain=0.024, curve=0.22)
    film = Film(dur, fps=30, look=look)
    kit.use_look("charcoal")
    kit._cur.update(ink=LIME, mute=LIME_M, accent=GOLD, good=GOLD, bad=RED, on_accent=NAVY, dim=DIM)
    film.fade_in, film.fade_out = 0.0, 0.0                         # the last frame IS the first frame: no dip to black
    film.room_tone = [[0, dur]]
    add, cue = film.add, film.cue
    cam = Cam(film, "short")
    res = doc.res()
    SAFE_W, SAFE_H = cam.F["safe_w"], cam.F["safe_h"]

    def tw(text, size, font="paint", track=0.02):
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

    def pt(text, x, y, size, t=-5.0, rgb=LIME, **k):
        return add(Paint(text, x, y, size, t, rgb=rgb, **k))

    def small(text, x, y, t=-5.0, size=185, rgb=LIME_M, **k):
        return add(Paint(text, x, y, size, t, rgb=rgb, font=k.pop("font", "paintm"), track=k.pop("track", 0.06),
                         max_w=k.pop("max_w", CW), halo=k.pop("halo", 0.4), **k))

    def ink(text, x, y, size, t=-5.0, rgb=INK, font="type", **k):
        return add(Paint(text, x, y, size, t, rgb=rgb, font=font, worn=False, halo=0, track=k.pop("track", 0.0), **k))

    # ============================================================ A  HOOK (frame 0): lines 1-2 (and 15)
    A0 = -2250
    q1, q2 = "HOW DID", "NIKE START?"
    qs = min(900, fit(res, q2, 3250, "paint", 0.02))
    yq1 = A0 + cap_h(res, "paint", qs)
    yq2 = yq1 + qs * 0.22 + cap_h(res, "paint", qs)
    pt(q1, XL, yq1, qs, -5.0)
    qline = pt(q2, XL, yq2, qs, -5.0)
    YS = yq2 + 420                                                 # the start line
    t_fifty, t_46 = W(1, "fifty") - 0.05, W(2, "forty") - 0.05
    t_how = W(2, "How") - 0.05
    b_top = YS + 330
    b1w, b2w, bh = 1380, 1900, 1700
    gap = 3400 - b1w - b2w
    b1x = XL - 1700 + b1w / 2
    b2x = XL + 1700 - b2w / 2
    bib1 = add(Bib(res, b1x, b_top + 40, b1w, bh - 80, "FROM HIS FATHER", F.LOAN_TXT, "LOAN", F.SRC_BOOK_SHORT,
                   rot=-2.2, num_size=1000, sub_size=380, head_size=190, foot_size=175, glints=(t_fifty,)))
    bib2 = add(Bib(res, b2x, b_top, b2w, bh, "NIKE REVENUE, A YEAR", F.REV_TXT, "BILLION", F.YEAR_TO_TXT, rot=1.6,
                   num_size=1000, sub_size=380, head_size=190, foot_size=175, glints=(t_46,)))
    A1 = b_top + bh + 120
    add(Flash(*bib1.num_center(), 1100, t_fifty, a=0.24))
    add(Flash(*bib2.num_center(), 1300, t_46, a=0.24))
    small("SOURCES: SHOE DOG, PHIL KNIGHT (2016)  ·  " + F.SRC_8K_TXT, XL, A1 + 230, -5.0, size=165, max_w=3300)
    A1 += 300
    add(Glow(XL, (A0 + A1) / 2, 4200, a=0.07))
    assert gap > 60, gap

    def a_key(t, k=1.0, rot=-0.3, strength=0.28):
        return blk(t, XL, A0 - 120, A1 + 60, k=k, rot=rot, zmax=0.95, strength=strength, light=(XL, (A0 + A1) / 2), w=3650)

    zA = a_key(0.0)
    a_key(t_fifty + 0.1, k=1.008, rot=-0.25)
    a_key(t_46 + 0.1, k=1.016, rot=-0.15)
    # "How?": a push onto the painted question
    qx0, qy0, qx1, qy1 = qline.box(res)
    cam(t_how + 0.05, XL, (A0 + qy1) / 2 + 200, 0.97, 0.1, radius=2000, strength=0.4, light=(XL, (A0 + qy1) / 2), at=0.24,
        ax=0.46)
    cam(E(2) + 0.12, XL, (A0 + qy1) / 2 + 200, 0.98, 0.2, radius=2000, strength=0.4, light=(XL, (A0 + qy1) / 2), at=0.24,
        ax=0.46)

    # ============================================================ B  SHOE DOG: lines 3-4
    B0 = A1 + 1000
    t3, t4 = L(3), L(4)
    t_memoir, t_shoes = W(3, "memoir") - 0.1, W(3, "shoes") - 0.12
    t_japanese = W(3, "Japanese") - 0.1
    t_car, t_meets = W(4, "car") - 0.1, W(4, "track") - 0.08
    yb = B0 + cap_h(res, "paint", 330)
    pt("HIS MEMOIR: SHOE DOG (2016)", XL, yb, 330, t3 - 0.15, wipe=0.45, max_w=3300, track=0.04)
    # the stock: two closed boxes behind, the open box with a pair of plain running shoes on top
    ob_w, ob_h = 2900, 1650
    ob_cy = yb + 520 + ob_h / 2
    add(ShoeBox(res, XL - 820, ob_cy - 650, 1500, 880, t3 + 0.12, rot=-6.0, card=(132, 148, 162)))
    add(ShoeBox(res, XL + 860, ob_cy - 600, 1500, 880, t3 + 0.26, rot=5.0, card=(146, 160, 172)))
    add(ShoeBox(res, XL, ob_cy, ob_w, ob_h, t3 + 0.4, rot=-1.5, shoes=True, card=(150, 164, 176)))
    add(PaperLabel(res, XL + 420, ob_cy + ob_h / 2 - 40, 1900, [("MADE IN JAPAN", 230, "type", INK)], t_japanese - 0.05,
                   rot=2.5))
    add(Flash(XL, ob_cy, 1700, t_shoes, a=0.16, rgb=LIME))
    y_box_bot = ob_cy + ob_h / 2 + 260
    # the car: a photo print lying on the cinder, with a typed caption strip
    pw = 3000
    ph = pw * 545 / 1008
    p_top = y_box_bot + 300
    pr = add(Print("P01", XL, p_top + ph / 2, pw, rot=-1.2, t_in=t_car, pin=False, border=0.04))
    p_bot = p_top + ph + pw * 0.045
    ink_y = p_bot + 120
    cap_w = 2900
    cap_strip = skia.Rect.MakeLTRB(XL - cap_w / 2, ink_y - 10, XL + cap_w / 2, ink_y + 420)

    class _Strip(Item):
        z = 44

        def bounds(self, res_):
            return cap_strip.makeOutset(400, 400)

        def draw(self, c, res_, t):
            s, a, lift = drop(t, self.t_in, 0.3)
            if a <= 0:
                return
            c.save(); c.rotate(-1.0, cap_strip.centerX(), cap_strip.centerY())
            c.drawRect(cap_strip.makeOffset(20, 30), paint((0, 0, 0), 0.45 * a, blur=16))
            c.drawRect(cap_strip, paint(PAPER, a))
            c.restore()
    add(_Strip(t_car + 0.3, None, None, False))
    ink("PLYMOUTH VALIANT: SAME MODEL", XL, ink_y + 70 + cap_h(res, "type", 175), 175, t_car + 0.35, rot=-1.0,
        pivot=(cap_strip.centerX(), cap_strip.centerY()), max_w=cap_w - 160, z=46, track=0.02)
    ink("NOT HIS OWN CAR  ·  PHOTO: HUGO-90, CC BY 2.0", XL, ink_y + 70 + cap_h(res, "type", 175) + 90 + cap_h(res, "type", 130),
        130, t_car + 0.35, rgb=INK_M, rot=-1.0, pivot=(cap_strip.centerX(), cap_strip.centerY()), max_w=cap_w - 160, z=46)
    y_meets = ink_y + 420 + 180 + cap_h(res, "paint", 380)
    pt("SOLD OUT OF THE TRUNK", XL, y_meets, 380, t_meets, rgb=GOLD, wipe=0.45, max_w=3300, track=0.04)
    B1 = y_meets + 120
    add(Glow(XL, (B0 + B1) / 2, 4200, a=0.06))
    # camera: tilt down to the boxes, then down to the car
    yb_mid = (B0 + y_box_bot) / 2
    blk(t3 + 0.3, XL, B0 - 200, y_box_bot + 100, k=0.98, rot=0.3, light=(XL, yb_mid), zmax=1.0, w=3500)
    blk(t_shoes + 0.15, XL, B0 - 200, y_box_bot + 100, k=1.0, rot=0.2, light=(XL, ob_cy), zmax=1.0, w=3500)
    blk(t_car + 0.25, XL, p_top - 300, B1 + 80, k=0.97, rot=-0.2, light=(XL, p_top + ph / 2), zmax=1.0, w=3450)
    blk(E(4) + 0.1, XL, p_top - 300, B1 + 80, k=0.99, rot=-0.3, light=(XL, p_top + ph * 0.7), zmax=1.0, w=3450)
    add(TrackVeil(film, None, XL - 2500, A0 - 900, XL + 2500, A1 + 600, t3 + 0.05, t_out=None))   # track set below

    # ============================================================ C  THE CLIPBOARD: line 5
    C0 = B1 + 1000
    t5 = L(5)
    t_8k = W(5, "eight") - 0.06
    cb_w, cb_h = 2900, 3150
    cb = add(Clipboard(XL - 60, C0, cb_w, cb_h, t_in=t5 - 0.15, rot=-1.5))
    piv = (XL - 60, C0 + cb_h / 2)
    cx_ = XL - 60
    yc = cb.card.top() + 120 + cap_h(res, "type", 210)
    ink("SALES, YEAR ONE", cx_, yc, 210, t5 + 0.05, rot=-1.5, pivot=piv, z=64, track=0.04)
    yc += 260 + cap_h(res, "type", 200)
    ink("ABOUT", cx_, yc, 200, W(5, "about") - 0.1, rot=-1.5, pivot=piv, z=64, track=0.08, rgb=INK_M)
    yc += 170 + cap_h(res, "paint", 1050)
    y8k = yc
    eight = add(Paint(F.SALES_TXT, cx_, yc, 1050, t_8k, rgb=INK, font="paint", worn=False, halo=0, land=True, hit=0.4,
                      rot=-1.5, pivot=piv, z=64, track=0.0))
    yc += 230 + cap_h(res, "type", 130)
    ink("PER SHOE DOG  ·  NO YEAR GIVEN: SOURCES DIFFER", cx_, yc, 130, t_8k + 0.3, rot=-1.5, pivot=piv, z=64,
        rgb=INK_M, max_w=cb_w - 400)
    add(Pencil(cx_ + 760, cb.card.bottom() - 260, 1500, -16, t_in=t5 - 0.05))
    C1 = C0 + cb_h
    add(Glow(XL, (C0 + C1) / 2, 4000, a=0.06))
    blk(t5 + 0.3, XL, C0 - 200, C1 + 100, k=0.98, rot=0.3, light=(cx_, y8k - 400), zmax=0.95)
    cam(t_8k + 0.25, cx_ + 160, y8k - 520, 1.04, 0.1, radius=1800, strength=0.42, light=(cx_, y8k - 400))
    cam(E(5) + 0.1, cx_ + 160, y8k - 520, 1.055, 0.0, radius=1800, strength=0.42, light=(cx_, y8k - 400))
    add(TrackVeil(film, None, XL - 2500, B0 - 600, XL + 2500, B1 + 600, t5 + 0.05, t_out=None))

    # ============================================================ D  THE DAY JOB: lines 6-7
    D0 = C1 + 900
    t6, t7 = L(6), L(7)
    t_day, t_acct = W(6, "day") - 0.1, W(6, "accountant") - 0.1
    t_1969, t_company, t_full = W(7, "nineteen") - 0.06, W(7, "company") - 0.1, W(7, "full") - 0.1
    yd = D0 + cap_h(res, "paint", 420)
    pt("BY DAY: CPA (ACCOUNTANT)", XL, yd, 420, t6 - 0.2, wipe=0.5, max_w=3300, track=0.03)
    yd += 150 + cap_h(res, "paintm", 190)
    small("COOPERS & LYBRAND, THEN PRICE WATERHOUSE", XL, yd, t_day, size=190, max_w=3300)
    sw_R = 820
    sw_x, sw_y = XL - 830, yd + 360 + sw_R * 1.55
    add(Stopwatch(sw_x, sw_y, sw_R, t6 + 0.15, t_1969, revs=2.0))
    rx = XL + 880
    y_side = sw_y - sw_R * 0.9 + cap_h(res, "paint", 300)
    pt("SHOES", rx, y_side, 300, t_day + 0.1, rgb=LIME_M, track=0.04)
    pt("ON THE SIDE", rx, y_side + 80 + cap_h(res, "paint", 300), 300, t_day + 0.2, rgb=LIME_M, track=0.04)
    y_ft = y_side + 80 + cap_h(res, "paint", 300) + 330 + cap_h(res, "paint", 380)
    pt("FULL-TIME", rx, y_ft, 380, t_1969, rgb=GOLD, land=True, track=0.03)
    y_69 = y_ft + 110 + cap_h(res, "paint", 560)
    pt(F.FULL_TIME_TXT, rx, y_69, 560, t_1969, rgb=GOLD, land=True, hit=0.35, track=0.02)
    add(Flash(rx, y_69 - 300, 1000, t_1969, a=0.2))
    rib_y = sw_y + sw_R + 520
    rib_y += 100
    add(Ribbon(res, XL - 1150, rib_y, 2800, 800, [("BLUE RIBBON", 300, "foil"), ("SPORTS", 300, "foil")], t_company,
               rot=-1.5))
    y_hc = rib_y + 400 + 200 + cap_h(res, "paint", 260)
    pt("HIS COMPANY", XL, y_hc, 260, t_company + 0.3, rgb=LIME, font="paintm", track=0.1)
    D1 = y_hc + 120
    add(Glow(XL, (D0 + D1) / 2, 4200, a=0.06))
    blk(t6 + 0.3, XL, D0 - 200, sw_y + sw_R + 150, k=0.95, rot=-0.3, light=(XL, sw_y - 300), zmax=0.95)
    blk(t_acct + 0.2, XL, D0 - 200, sw_y + sw_R + 150, k=0.965, rot=-0.2, light=(XL, sw_y - 200), zmax=0.95)
    blk(t7 + 0.2, XL, D0 - 150, D1 + 80, k=0.97, rot=0.1, light=(XL, sw_y), zmax=0.95)
    blk(t_1969 + 0.2, XL, D0 - 150, D1 + 80, k=0.985, rot=0.2, light=(rx, y_69 - 400), zmax=0.95, strength=0.34)
    blk(E(7) - 0.05, XL, D0 - 150, D1 + 80, k=1.0, rot=0.3, light=(XL, rib_y), zmax=0.95, strength=0.34)
    add(TrackVeil(film, None, XL - 2500, C0 - 600, XL + 2500, C1 + 600, t6 + 0.05, t_out=None))

    # ============================================================ the track itself (its length follows the clusters)
    Y1 = D1 + 900
    # ============================================================ E  THE CATCH, on the bottom bend: lines 8-9
    t8, t9 = L(8), L(9)
    t_catch, t_not = W(8, "catch") - 0.1, W(8, "wasn't") - 0.08
    t_oni, t_supp = W(9, "Onitsuka") - 0.08, W(9, "supplier") - 0.1
    E0 = Y1 + 1750
    ye = E0 + cap_h(res, "paint", 520)
    pt("THE CATCH", 0, ye, 520, t8 - 0.1, rgb=RED, wipe=0.4, track=0.06)
    lid_w, lid_h = 3000, 1450
    lid_cy = ye + 260 + lid_h / 2
    lid = add(ShoeBox(res, 0, lid_cy, lid_w, lid_h, -5.0, rot=-1.0,
                      rows=[("BRAND", 160, "type", INK_M), ("TIGER", 440, "type", INK), ("RUNNING SHOES", 160, "type", INK_M)],
                      card=(128, 146, 160), label_w=0.6))
    lr = lid.label_rect()
    add(Stamp("NOT HIS", lr.right() + 170, lr.bottom() + 20, size=300, rot=-9.0, t_in=t_not, rgb=STAMP))
    yo = lid_cy + lid_h / 2 + 300 + cap_h(res, "paint", 330)
    pt("OWNED BY ONITSUKA CO., KOBE, JAPAN", 0, yo, 330, t_oni, rgb=LIME, land=True, max_w=3300, track=0.03, hit=0.25)
    yo2 = yo + 150 + cap_h(res, "paintm", 185)
    small("HIS DEAL, SINCE " + F.TIGER_TXT + ": SELL THEM IN THE WESTERN US", 0, yo2, t_oni + 0.3, size=185, max_w=3300)
    E1 = yo2 + 120
    add(Glow(0, (E0 + E1) / 2, 4200, a=0.07))
    # camera: round the bottom of the back straight onto the bend, then the label
    cam(t8 + 0.15, XL * 0.5, Y1 + 400, 0.62, 1.5, radius=4000, strength=0.2, light=(XL * 0.5, Y1 + 400))
    blk(t_catch + 0.05, 0, E0 - 200, E1 + 100, k=0.97, rot=0.6, light=(0, lid_cy), zmax=0.95)
    blk(t_not + 0.25, 0, E0 - 200, E1 + 100, k=0.99, rot=0.4, light=(lr.centerX() + 200, lid_cy), zmax=0.95, strength=0.36)
    blk(t9 + 0.3, 0, E0 - 200, E1 + 100, k=1.0, rot=0.3, light=(0, yo - 400), zmax=0.95, strength=0.36)
    blk(E(9) - 0.05, 0, E0 - 200, E1 + 100, k=1.01, rot=0.2, light=(0, yo - 300), zmax=0.95, strength=0.36)

    # ============================================================ F  1972, HIS OWN BRAND (home straight): lines 10-11
    t10, t11 = L(10), L(11)
    t_72, t_ended = W(10, "nineteen") - 0.06, W(10, "ended") - 0.08
    t_took, t_nike = W(11, "took") - 0.1, W(11, "Nike") - 0.06
    s_nike = 1300
    F1 = D1 - 300                                                  # bottom of the cluster
    # bottom up: the 1972 block (1972 / THE TIGER DEAL: ENDED), then NIKE over it
    y_end = F1 - 100
    pt("ENDED", XR, y_end, 480, t_ended, rgb=RED, land=True, hit=0.3, track=0.08)
    y_td = y_end - cap_h(res, "paint", 480) - 180
    td = pt("THE TIGER DEAL", XR, y_td, 400, t10 + 0.1, rgb=LIME, track=0.04, max_w=3300)
    tx0, ty0, tx1, ty1 = td.box(res)
    add(PenMark("strike", XR, (ty0 + ty1) / 2, (tx1 - tx0) * 1.08, 60, t_in=t_ended - 0.05, dur=0.25, width=34, rgb=RED,
                z=62, seed=5))
    y_72 = y_td - cap_h(res, "paint", 400) - 260
    pt(F.SPLIT_TXT, XR, y_72, 1150, t_72, rgb=LIME, land=True, hit=0.4, track=0.02)
    y_sub = y_72 - cap_h(res, "paint", 1150) - 520
    pt("HIS COMPANY'S OWN BRAND", XR, y_sub, 260, t_nike + 0.25, rgb=GOLD, font="paintm", track=0.08, max_w=3300)
    y_nike = y_sub - cap_h(res, "paintm", 260) - 170
    nike = pt("NIKE", XR, y_nike, s_nike, t_nike, rgb=GOLD, land=True, hit=0.45, track=0.06)
    F0 = y_nike - cap_h(res, "paint", s_nike) - 100
    add(Flash(XR, y_nike - s_nike * 0.35, 1600, t_nike, a=0.22))
    add(Glow(XR, (F0 + F1) / 2, 4200, a=0.07))
    blk(t10 + 0.3, XR, y_72 - cap_h(res, "paint", 1150) - 250, F1 + 150, k=0.96, rot=-0.5, light=(XR, y_72 - 300), zmax=0.95)
    blk(t_ended + 0.25, XR, y_72 - cap_h(res, "paint", 1150) - 250, F1 + 150, k=0.98, rot=-0.4, light=(XR, y_end - 300),
        zmax=0.95, strength=0.36)
    blk(t_took, XR, F0 - 150, F1 + 150, k=0.98, rot=-0.2, light=(XR, (F0 + F1) / 2), zmax=0.95)
    blk(t_nike + 0.25, XR, F0 - 150, F1 + 150, k=1.0, rot=-0.1, light=(XR, y_nike - 400), zmax=0.95, strength=0.36)
    blk(E(11) - 0.02, XR, F0 - 150, F1 + 150, k=1.01, rot=0.0, light=(XR, y_nike - 400), zmax=0.95, strength=0.36)

    # ============================================================ G  THE FINISH: line 12
    t12 = L(12)
    t_rev = W(12, "forty") - 0.06
    G1 = F0 - 1100
    s_rev, s_bn = 1250, 520
    y_src = G1 - 100
    small(F.SRC_8K_TXT + "  ·  " + F.REV_M_TXT, XR, y_src, t_rev + 0.35, size=175, max_w=3300)
    y_fy = y_src - cap_h(res, "paintm", 175) - 140
    pt("NIKE REVENUE, " + F.FY_TXT, XR, y_fy, 270, t12 + 0.1, rgb=LIME, font="paintm", track=0.05, max_w=3300)
    s_rev = min(1700, fit(res, F.REV_TXT, 3200, "paint", 0.0))
    y_bn = y_fy - cap_h(res, "paintm", 270) - 200
    pt("BILLION", XR, y_bn, 600, t12 + 0.15, rgb=GOLD, track=0.12)
    y_rev = y_bn - cap_h(res, "paint", 600) - 170
    pt(F.REV_TXT, XR, y_rev, s_rev, t_rev, rgb=GOLD, land=True, hit=0.5, track=0.0, q_from=t12 + 0.05)
    add(Flash(XR, y_rev - s_rev * 0.35, 2000, t_rev, a=0.26))
    YF = y_rev - cap_h(res, "paint", s_rev) - 420                  # the finish line, just beyond the figure
    add(FinishTape(IN + 120, OUT - 120, YF, t_rev - 0.05)).t_out = E(12) + 0.2
    G0 = YF - 300
    add(Glow(XR, (G0 + G1) / 2, 4200, a=0.08))
    blk(t12 + 0.35, XR, G0 - 150, G1 + 150, k=0.97, rot=0.3, light=(XR, YF + 400), zmax=0.95)
    blk(t_rev + 0.3, XR, G0 - 150, G1 + 150, k=1.0, rot=0.2, light=(XR, y_rev - 400), zmax=0.95, strength=0.36)
    blk(E(12) - 0.02, XR, G0 - 150, G1 + 150, k=1.015, rot=0.1, light=(XR, y_rev - 400), zmax=0.95, strength=0.36)
    add(TrackVeil(film, None, XR - 2500, F0 - 500, XR + 2500, F1 + 600, t12 - 0.1, t_out=None))

    # ============================================================ H  THE LESSONS (painted, with lane numbers): 13-14
    t13, t14 = L(13), L(14)
    t_pay, t_prove = W(13, "paycheck") - 0.1, W(13, "prove") - 0.1
    t_own, t_away = W(14, "own") - 0.1, W(14, "supplier") - 0.1
    H1 = G0 - 900
    n_s = 1150
    x_num = XR - 1300
    x_txt = XR - 640
    s_l1, s_l2 = 470, 330

    def lesson(y_base, num, a, b, t_a, t_b, t_num):
        pt(num, x_num, y_base, n_s, t_num, rgb=LIME, land=True, track=0.0)
        ya = y_base - cap_h(res, "paint", n_s) + cap_h(res, "paint", s_l1) + 40
        pt(a, x_txt, ya, s_l1, t_a, align="left", wipe=0.45, max_w=2300, track=0.03)
        yb_ = ya + 140 + cap_h(res, "paint", s_l2)
        pt(b, x_txt, yb_, s_l2, t_b, rgb=GOLD, align="left", wipe=0.45, max_w=2300, track=0.03)
        return y_base
    y_l2 = H1 - 150
    lesson(y_l2, "2", "OWN THE BRAND", "A SUPPLIER CAN WALK AWAY", t_own, t_away, t_own - 0.2)
    y_l1 = y_l2 - cap_h(res, "paint", n_s) - 650
    lesson(y_l1, "1", "KEEP THE PAYCHECK", "TILL THE IDEA WORKS", t_pay, t_prove, t13 + 0.2)
    y_head = y_l1 - cap_h(res, "paint", n_s) - 330
    pt("THE LESSON", XR, y_head, 360, t13 - 0.1, rgb=GOLD, wipe=0.4, track=0.08)
    H0 = y_head - cap_h(res, "paint", 360) - 120
    add(Glow(XR, (H0 + H1) / 2, 4200, a=0.07))
    blk(t13 + 0.3, XR, H0 - 150, y_l1 + 250, k=0.97, rot=-0.3, light=(XR, y_l1 - 500), zmax=0.95)
    blk(t_prove + 0.2, XR, H0 - 150, y_l1 + 250, k=0.99, rot=-0.2, light=(XR, y_l1 - 300), zmax=0.95)
    blk(t14 + 0.25, XR, H0 - 150, H1 + 150, k=0.97, rot=0.1, light=(XR, y_l2 - 500), zmax=0.95)
    blk(E(14) + 0.05, XR, H0 - 150, H1 + 150, k=0.99, rot=0.2, light=(XR, y_l2 - 400), zmax=0.95, strength=0.34)
    add(TrackVeil(film, None, XR - 2500, G0 - 500, XR + 2500, G1 + 600, t13 - 0.1, t_out=None))

    # ============================================================ the track (now that its length is known)
    track = add(Track(Y1, YS, YF))
    film.add(TrackBand(film, track))
    for it in film.items:
        if isinstance(it, TrackVeil):
            it.track = it.track or track

    # ============================================================ line 15: one lap, then back to the start (the loop)
    t15 = L(15)
    t_small, t_started = W(15, "small") - 0.1, W(15, "started") - 0.1
    vx0, vx1 = -OUT - 500, OUT + 500
    vy0, vy1 = -OUT - 500, Y1 + OUT + 500
    zw = 0.95 * min(SAFE_W * kit.FW / (vx1 - vx0), SAFE_H * FH / (vy1 - vy0))
    for v in [it for it in film.items if isinstance(it, TrackVeil)]:
        v.t_out = t15 + 0.1                                        # lifted once the pull-back is moving
    cam(t15 + 0.55, 0, (vy0 + vy1) / 2, zw, 0.0, radius=(vy1 - vy0) * 0.6, strength=0.12, light=(0, (vy0 + vy1) / 2),
        at=SAFE_H / 2, ax=SAFE_W / 2)
    cam(t_small + 0.2, 0, (vy0 + vy1) / 2 - 200, zw * 1.02, 0.0, radius=(vy1 - vy0) * 0.6, strength=0.12,
        light=(0, (vy0 + vy1) / 2), at=SAFE_H / 2, ax=SAFE_W / 2)
    a_key(t_started + 0.15, k=0.985, rot=-0.3)
    a_key(dur - 0.6, k=0.997, rot=-0.3)
    a_key(dur, k=1.0, rot=-0.3)                                    # == the frame-0 key: the Short loops
    cue("boom", t_catch, 0.35)                                     # the re-hook: the brand was not his
    cue("marker", t_pay, 0.25)
    cue("marker", t_own, 0.25)
    cue("riser", t15 - 0.2, 0.2, dur=0.7)
    cue("impact", t_started + 0.1, 0.2)
    film._zA = zA
    film._timing_report = T.report()
    return film
