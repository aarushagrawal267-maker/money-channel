"""106 HOW MUCH TO SAVE A MONTH FOR $1 MILLION BY 50, 60, 65?  Vertical Short (1080x1920) on this film's own board,
THE PANTRY WALL AT DUSK (make_board.py): the camera faces a plastered wall limewashed in deep ink navy, under a warm
lamp. On it: oak shelves on iron brackets, tall glass storage jars with an enamelled $1,000,000 line, chrome wall taps
that pour liquid gold into them (the stream is the monthly saving: its width is proportional to the dollars a month,
and the tap's lever stands higher the more it pours), embossed label-maker tapes stuck on the glass and the plaster,
a red price sticker, and lettering painted on the wall in a cream Didone.

One colour per meaning, kept the whole film: GOLD is money you put in (the stream, the monthly amounts, the gold in
the jars); GREEN is growth (what the assumed 7% adds: in the twist the age-65 jar refills to scale and everything
above your own deposits is green); RED is the catch (prices); CREAM is plain words.

Remake of 041_save_for_million: every figure comes from facts.py (the old spec's assumptions, monthly_needed() /
balance() and asserts, plus checks of every string shown); script.json fact_notes maps them line by line. Nothing
was researched again. It is an EXAMPLE with an assumed return: the note under the hook and the red tape in B say so.
Figures appear whole on their word (land=True), or as question marks until spoken (q_from): no frame ever shows a
passing number. The only running count is the age dial in D (25 -> 65), which is the clock of the replay: at every
frame the jar shows facts.bal65 / facts.dep65 at the age on the dial.

    left column (x = XL, going down)                  right column (x = XR; the camera goes UP it)
    A  HOOK (frame 0): $1,000,000 / BY 65?, the jar     F  START EARLY: the tap's lever rises a notch on each
       full to its $1M line, the thin $381 stream,         PAY RISE and the stream thickens (line 11)
       $381 A MONTH, the EXAMPLE note (lines 1-2, 12)   E  THE CATCH: PRICES, the +3% A YEAR sticker; AT 65
    B  the empty jar at AGE 25, 7%, YEARLY RETURN,         ($1,000,000) vs IN TODAY'S MONEY (sinks to ~$307K)
       ASSUMED, NOT A PROMISE (line 3)                     (lines 9-10)
    C  three jars BY 65 / BY 60 / BY 50: $381, $555,    D  the age-65 jar refills over its 40 years (AGE dial):
       $1,234 a month; 40 / 35 / 25 YEARS; -15 YEARS,      YOUR DEPOSITS $183K (gold), GROWTH $817K (green)
       OVER 3x (lines 4-6)  ---- whip right ---->          (lines 7-8)

Camera: A, down to B, down to C, whip right to D, up to E, up to F, and a level whip left onto the frame-0 key of A
(line 12): the last frame is the first frame, so the Short loops.

World units are 4K px at zoom 1; a vertical frame at zoom z shows 3840/z x 6827/z. kit.Cam keeps every hero in the top
70 % / left 88 %; kit.CaptionBand keeps the caption band clean (the limewash redrawn below 70 %). Every time comes
from the voice (kit.Timing).

Items written here: WallBoard (the limewash tile at full size), WallVeil (an old cluster sinks back into the wall),
Glow / Flash (from 101-105), Letter (painted lettering; land=True for figures; q_from), Shelf (oak plank, iron
brackets), Jar + JarFront (glass storage jar: back glass, liquid gold / green growth layers with a surface, bubbles,
glints and a splash; front glass, highlights, enamel graduations), Valve (a tap's flow over time), Tap (chrome wall tap
with a lever), Stream (liquid gold falling from the spout to the surface), Tape (embossed label-maker tape), Sticker
(round price sticker), AgeDial (the replay's age), Rule (a painted line / bracket / arrow).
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
from engine import (LOOKS, Board, Film, Item, clamp, ease_in_out, ease_out_cubic, paint,  # noqa: E402
                    partial_path, ramp, text_width, tile_image)

# ------------------------------------------------------------------ the look
CREAM = (244, 237, 221)          # plain words on the wall
CREAM_M = (170, 181, 202)        # small print on the wall
GOLD = (244, 199, 92)            # money you put in
GREEN = (104, 218, 146)          # growth
RED = (242, 94, 80)              # the catch
LIQ_G = ((255, 226, 136), (238, 176, 58), (168, 102, 16))     # liquid gold: surface, middle, bottom
LIQ_N = ((158, 242, 178), (64, 192, 116), (18, 108, 64))      # growth green
TAPE_BLACK = (24, 26, 31)
TAPE_RED = (172, 30, 32)
TAPE_GREEN = (18, 104, 64)
TAPE_AMBER = (146, 94, 16)
TAPE_INK = (240, 238, 230)
OAK = (166, 116, 66)
OAK_TOP = (206, 162, 108)
IRON = (30, 32, 37)
BG = (8, 12, 22)
DIM = (3, 5, 11)
WARM = (255, 222, 172)
GLASS = (214, 228, 248)

XL, XR = -2400.0, 2400.0         # the two columns of the wall
CW = 3400                        # cluster width
FH = kit.FORMATS["short"]["fh"]
K_STREAM = 0.14                  # stream width: world px per dollar a month ($381 -> 53, $1,234 -> 173)


def ws(m):
    return K_STREAM * m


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


def col(rgb, a=1.0):
    return skia.Color(int(rgb[0]), int(rgb[1]), int(rgb[2]), int(255 * clamp(a)))


def hash01(k):
    """A steady pseudo-random number in 0..1 for integer k."""
    return (math.sin(k * 12.9898 + 78.233) * 43758.5453) % 1.0


def keyed(keys):
    """value(t) from [(t, v), ...]: eased between neighbouring keys, held outside them."""
    keys = sorted(keys)

    def f(t):
        if t <= keys[0][0]:
            return keys[0][1]
        for (t0, v0), (t1, v1) in zip(keys, keys[1:]):
            if t < t1:
                return v0 + (v1 - v0) * ease_in_out((t - t0) / max(1e-6, t1 - t0))
        return keys[-1][1]
    return f


# ------------------------------------------------------------------ the board
class WallBoard(Board):
    """The limewashed wall: make_board.py's 2048 px tile drawn at full size (5120 world px per tile), so the brush
    marks stay soft but sharp. It fills res.imgs['limewash.png'], which kit.CaptionBand then reuses."""

    def __init__(self):
        super().__init__("limewash.png", tile=5120)

    def draw(self, c, res, t):
        if "limewash.png" not in res.imgs:
            im = Image.open(res.prep / "limewash.png").convert("RGBA")
            side = int(min(2048, max(512, 2048 * res.scale / 0.28)))
            if im.size[0] > side:
                im = im.resize((side, side), Image.LANCZOS)
            arr = np.ascontiguousarray(np.asarray(im))
            res.imgs["limewash.png"] = skia.Image.fromarray(arr, colorType=skia.ColorType.kRGBA_8888_ColorType).withDefaultMipmaps()
        tile_image(c, res.imgs["limewash.png"], res.view, self.tile, clip=False)


class WallVeil(Item):
    """An old cluster sinks back into the wall: the board drawn again over a world rectangle at `strength`, fading in
    over `dur` with feathered edges; t_out lifts it."""
    z = 90

    def __init__(self, film, x0, y0, x1, y1, t_in, t_out=None, strength=0.9, dur=0.5):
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
                                           [col(self.rgb, A), col(self.rgb, A * 0.35), col(self.rgb, 0)], [0.0, 0.45, 1.0])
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
        g = skia.GradientShader.MakeRadial(skia.Point(self.x, self.y), self.r, [col(self.rgb, A), col(self.rgb, 0)], [0.0, 1.0])
        p = skia.Paint(AntiAlias=True); p.setShader(g); p.setBlendMode(skia.BlendMode.kScreen)
        c.drawCircle(self.x, self.y, self.r, p)


# ------------------------------------------------------------------ lettering
class Letter(Item):
    """Lettering painted on the wall: flat colour with a soft shadow (gilt=True: a gentle gold-leaf gradient). It is
    laid on left to right (wipe = seconds), rises in, or for FIGURES appears whole at t_in with a small pop (land=True:
    never a partial or passing number). q_from shows question marks for the digits until t_in. pulses=(t, ...) swell
    it briefly. y is the baseline."""
    z = 60

    def __init__(self, text, x, y, size, t_in=-5.0, rgb=CREAM, font="deco", align="center", track=0.0, max_w=None,
                 wipe=0.0, land=False, hit=None, gilt=False, shadow=0.6, t_out=None, z=None, sound=None, rot=0.0,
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
            out.append((self.sound, self.t_land, 0.3, {}))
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
            rgb = lerp(shade(self.rgb, 0.5), self.rgb, 0.2 + 0.3 * b)
            a *= ramp(t, self.q_from, 0.25) if self.q_from > 0 else 1.0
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
            dtext(c, res, text, x0 + size * 0.02, y + size * 0.04, size, self.font,
                  paint((0, 0, 0), self.shadow * a, blur=size * 0.04), self.track, "left")
        if self.gilt:
            ch = cap_h(res, self.font, size)
            hi, lo = lighten(rgb, 0.35), shade(rgb, 0.72)
            g = skia.GradientShader.MakeLinear([skia.Point(0, y - ch * 1.05), skia.Point(0, y + size * 0.05)],
                                               [col(hi), col(rgb), col(lo), col(lighten(rgb, 0.1))], [0.0, 0.45, 0.85, 1.0])
            gp = skia.Paint(AntiAlias=True); gp.setShader(g); gp.setAlphaf(a)
            dtext(c, res, text, x0, y, size, self.font, gp, self.track, "left")
        else:
            dtext(c, res, text, x0, y, size, self.font, paint(rgb, a), self.track, "left")
        c.restore()


# ------------------------------------------------------------------ the shelf
class Shelf(Item):
    """An oak shelf seen straight on: a thin strip of its top (the jars stand on it, at y), the front edge with its
    grain, two black iron brackets and a soft shadow on the wall."""
    z = 20

    def __init__(self, x0, x1, y, t_in=-5.0, depth=50, edge=150, seed=1):
        super().__init__(t_in, None, None, False)
        self.x0, self.x1, self.y, self.depth, self.edge = x0, x1, y, depth, edge
        rng = np.random.default_rng(seed)
        self.grain = []
        for i in range(11):
            yy = y + edge * (0.08 + 0.84 * i / 10) + rng.uniform(-6, 6)
            p = skia.Path()
            n = 60
            ph, amp, fr = rng.uniform(0, 6.3), rng.uniform(2, 9), rng.uniform(0.6, 2.2)
            for j in range(n + 1):
                x = x0 + (x1 - x0) * j / n
                yv = yy + amp * math.sin(fr * 2 * math.pi * j / n + ph) + 3 * math.sin(j * 1.7 + ph)
                (p.moveTo if j == 0 else p.lineTo)(x, yv)
            self.grain.append((p, rng.uniform(0.10, 0.32), rng.uniform(2.5, 7)))
        self.knots = [(x0 + (x1 - x0) * rng.uniform(0.1, 0.9), y + edge * rng.uniform(0.3, 0.7), rng.uniform(16, 34))
                      for _ in range(2)]

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 100, self.y - self.depth - 100, self.x1 + 150, self.y + self.edge + 600)

    def draw(self, c, res, t):
        x0, x1, y, d, e = self.x0, self.x1, self.y, self.depth, self.edge
        c.drawRect(skia.Rect.MakeLTRB(x0 + 40, y + e - 20, x1 + 40, y + e + 150), paint((0, 0, 0), 0.5, blur=60))
        for i, bx in enumerate((x0 + 280, x1 - 280)):
            sgn = 1 if i == 0 else -1
            br = skia.Path(); br.moveTo(bx, y + e - 4); br.lineTo(bx, y + e + 220)
            br2 = skia.Path(); br2.moveTo(bx, y + e + 200); br2.lineTo(bx + sgn * 170, y + e - 4)
            for pth, wdt in ((br, 30), (br2, 22)):
                c.save(); c.translate(18, 26); c.drawPath(pth, paint((0, 0, 0), 0.5, stroke=wdt + 6, blur=10)); c.restore()
                c.drawPath(pth, paint(IRON, 1.0, stroke=wdt))
                c.drawPath(pth, paint((90, 94, 104), 0.5, stroke=wdt * 0.25))
            c.drawCircle(bx, y + e + 40, 9, paint((80, 84, 92), 1.0))
        top = skia.Rect.MakeLTRB(x0, y - d, x1, y)
        g = skia.GradientShader.MakeLinear([skia.Point(0, y - d), skia.Point(0, y)], [col(shade(OAK_TOP, 0.78)), col(OAK_TOP)])
        p = skia.Paint(AntiAlias=True); p.setShader(g); c.drawRect(top, p)
        front = skia.Rect.MakeLTRB(x0, y, x1, y + e)
        g = skia.GradientShader.MakeLinear([skia.Point(0, y), skia.Point(0, y + e)],
                                           [col(lighten(OAK, 0.12)), col(OAK), col(shade(OAK, 0.74))], [0.0, 0.4, 1.0])
        p = skia.Paint(AntiAlias=True); p.setShader(g); c.drawRect(front, p)
        c.save(); c.clipRect(front)
        for pth, a, wdt in self.grain:
            c.drawPath(pth, paint(shade(OAK, 0.62), a, stroke=wdt))
        for kx, ky, kr in self.knots:
            c.drawOval(skia.Rect.MakeLTRB(kx - kr * 2.2, ky - kr * 0.7, kx + kr * 2.2, ky + kr * 0.7), paint(shade(OAK, 0.55), 0.5))
        c.restore()
        c.drawLine(x0, y + 3, x1, y + 3, paint(lighten(OAK_TOP, 0.4), 0.55, stroke=5))
        c.drawLine(x0, y + e - 2, x1, y + e - 2, paint(shade(OAK, 0.45), 0.8, stroke=5))
        for ex in (x0, x1 - 16):
            c.drawRect(skia.Rect.MakeLTRB(ex, y - d, ex + 16, y + e), paint(shade(OAK, 0.7), 0.7))


# ------------------------------------------------------------------ the flow
class Valve:
    """A tap's flow over time: keys [(t, width in world px), ...]; the width eases to each new key over `ease` s.
    Keys before t = -1 count as already flowing at frame 0."""

    def __init__(self, keys, ease=0.3):
        self.keys, self.ease = sorted(keys), ease

    def width(self, t):
        prev, cur, tk = 0.0, None, None
        for tt, w in self.keys:
            if tt <= t:
                prev = cur if cur is not None else 0.0
                cur, tk = w, tt
            else:
                break
        if cur is None:
            return 0.0
        if tk <= -1:
            return cur
        return prev + (cur - prev) * ease_in_out(ramp(t, tk, self.ease))

    def t_on(self):
        return next((tt for tt, w in self.keys if w > 0), None)

    def changes(self):
        return [tt for tt, _ in self.keys if tt > 0]


# ------------------------------------------------------------------ the jar
class Jar(Item):
    """A tall glass storage jar seen straight on, standing on a shelf at base_y. level(t) -> (total, gold) as fractions
    of the goal line (1.0 = the enamelled $1,000,000 line); the part above `gold` is growth (green). This item draws
    what is behind the front glass: the wall shadow, the liquid's glow on the plaster, the back glass, the liquid with
    its surface, bubbles and glints, and the splash where a stream falls in. JarFront draws the front glass."""
    z = 30

    def __init__(self, cx, base_y, w, h, level, t_in=-5.0, stream=None, t_out=None, glow=0.12, seed=0):
        super().__init__(t_in, t_out, None, False)
        self.cx, self.base, self.w, self.h, self.level, self.stream, self.glow = cx, base_y, w, h, level, stream, glow
        self.seed = seed
        self.gt = max(14.0, w * 0.022)
        self.bt = w * 0.075
        self.top = base_y - h
        self.x0, self.x1 = cx - w / 2, cx + w / 2
        self.nw = w * 0.80
        self.y_sh = base_y - h * 0.86
        self.y_neck = base_y - h * 0.945
        self.rb = w * 0.11
        self.ix0, self.ix1 = self.x0 + self.gt, self.x1 - self.gt
        self.iy1 = base_y - self.bt
        self.goal_y = self.iy1 - (self.iy1 - self.y_sh) * 0.9
        self.outer = self._path(0.0)
        self.inner = self._path(self.gt, inner=True)

    def _path(self, ins, inner=False):
        x0, x1 = self.x0 + ins, self.x1 - ins
        yb = self.base - (self.bt if inner else 0.0)
        rb = max(10.0, self.rb - ins * 0.5)
        nx0, nx1 = self.cx - self.nw / 2 + ins, self.cx + self.nw / 2 - ins
        ytop = self.top + (60 if inner else 0)
        ysh, ynk = self.y_sh, self.y_neck
        p = skia.Path()
        p.moveTo(nx0, ytop)
        p.lineTo(nx0, ynk)
        p.cubicTo(nx0, ynk + (ysh - ynk) * 0.55, x0, ynk + (ysh - ynk) * 0.25, x0, ysh)
        p.lineTo(x0, yb - rb)
        p.quadTo(x0, yb, x0 + rb, yb)
        p.lineTo(x1 - rb, yb)
        p.quadTo(x1, yb, x1, yb - rb)
        p.lineTo(x1, ysh)
        p.cubicTo(x1, ynk + (ysh - ynk) * 0.25, nx1, ynk + (ysh - ynk) * 0.55, nx1, ynk)
        p.lineTo(nx1, ytop)
        p.close()
        return p

    def y_of(self, f):
        return self.iy1 - (self.iy1 - self.goal_y) * f

    def surface(self, t):
        tot, _ = self.level(t)
        return self.y_of(max(0.0, tot)) if tot > 0.002 else self.iy1

    def bounds(self, res):
        r = self.w * 1.6
        return skia.Rect.MakeLTRB(self.cx - r, self.top - 200, self.cx + r, self.base + 300)

    def _layer(self, c, y0, y1, cols, a):
        if y1 - y0 < 0.5:
            return
        g = skia.GradientShader.MakeLinear([skia.Point(0, y0), skia.Point(0, y1)],
                                           [col(cols[0], a), col(cols[1], a), col(cols[2], a)], [0.0, 0.35, 1.0])
        p = skia.Paint(AntiAlias=True); p.setShader(g)
        c.drawRect(skia.Rect.MakeLTRB(self.ix0 - 2, y0, self.ix1 + 2, y1), p)

    def _surf(self, c, y, cols, a, front=0.55):
        iw = self.ix1 - self.ix0
        eh = iw * 0.085
        r = skia.Rect.MakeLTRB(self.ix0, y - eh / 2, self.ix1, y + eh / 2)
        g = skia.GradientShader.MakeLinear([skia.Point(self.ix0, 0), skia.Point(self.ix1, 0)],
                                           [col(shade(cols[0], 0.82), a), col(lighten(cols[0], 0.25), a), col(cols[0], a),
                                            col(shade(cols[0], 0.7), a)], [0.0, 0.35, 0.6, 1.0])
        p = skia.Paint(AntiAlias=True); p.setShader(g)
        c.drawOval(r, p)
        arc = skia.Path(); arc.addArc(r, 10, 160)
        c.drawPath(arc, paint(lighten(cols[0], 0.55), front * a, stroke=max(5, iw * 0.008)))

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        tot, gold = self.level(t)
        tot = max(0.0, tot)
        gold = min(max(0.0, gold), tot)
        c.save(); c.translate(70, 46); c.drawPath(self.outer, paint((0, 0, 0), 0.42 * a, blur=55)); c.restore()
        if tot > 0.01 and self.glow:
            ys = self.y_of(tot)
            cy = (ys + self.iy1) / 2
            R = self.w * 0.9 + (self.iy1 - ys) * 0.55
            A = self.glow * a * min(1.0, tot * 3)
            rgbg = LIQ_G[1] if gold > 0.5 * tot else lerp(LIQ_G[1], LIQ_N[1], 0.7)
            g = skia.GradientShader.MakeRadial(skia.Point(self.cx, cy), R, [col(rgbg, A), col(rgbg, A * 0.3), col(rgbg, 0)],
                                               [0.0, 0.5, 1.0])
            p = skia.Paint(AntiAlias=True); p.setShader(g); p.setBlendMode(skia.BlendMode.kScreen)
            c.drawCircle(self.cx, cy, R, p)
        c.save(); c.clipPath(self.inner, skia.ClipOp.kIntersect, True)
        c.drawRect(skia.Rect.MakeLTRB(self.ix0, self.top, self.ix1, self.iy1 + 10), paint(GLASS, 0.05 * a))
        c.drawRect(skia.Rect.MakeLTRB(self.ix0, self.top, self.ix0 + self.w * 0.06, self.iy1), paint((0, 0, 0), 0.22 * a, blur=20))
        if tot > 0.002:
            ys, yg = self.y_of(tot), self.y_of(gold)
            if tot - gold > 0.002:
                self._layer(c, ys, yg + 2, LIQ_N, 0.97 * a)
            if gold > 0.002:
                self._layer(c, yg, self.iy1 + 30, LIQ_G, 0.97 * a)
            # the cylinder: darker at both walls, a soft light band left of centre
            g = skia.GradientShader.MakeLinear([skia.Point(self.ix0, 0), skia.Point(self.ix1, 0)],
                                               [col((0, 0, 0), 0.42 * a), col((0, 0, 0), 0.0), col((255, 255, 255), 0.13 * a),
                                                col((0, 0, 0), 0.0), col((0, 0, 0), 0.5 * a)], [0.0, 0.22, 0.34, 0.55, 1.0])
            p = skia.Paint(AntiAlias=True); p.setShader(g)
            c.drawRect(skia.Rect.MakeLTRB(self.ix0, ys - (self.ix1 - self.ix0) * 0.045, self.ix1, self.iy1 + 30), p)
            if tot - gold > 0.002 and gold > 0.002:            # the line where your deposits end and growth begins
                iw_ = self.ix1 - self.ix0
                r = skia.Rect.MakeLTRB(self.ix0, yg - iw_ * 0.0425, self.ix1, yg + iw_ * 0.0425)
                arc = skia.Path(); arc.addArc(r, 8, 164)
                c.drawPath(arc, paint(lighten(LIQ_G[0], 0.35), 0.8 * a, stroke=max(6, iw_ * 0.012)))
                c.drawPath(arc, paint(LIQ_G[0], 0.35 * a, stroke=max(14, iw_ * 0.03), blur=10))
            self._surf(c, ys, LIQ_N if tot - gold > 0.002 else LIQ_G, a)
            # bubbles rising, glints in the gold
            depth = self.iy1 - ys
            iw = self.ix1 - self.ix0
            for k in range(14):
                h1, h2, h3 = hash01(k + self.seed * 31), hash01(k * 7 + 3 + self.seed), hash01(k * 13 + 5 + self.seed)
                if depth < 60:
                    break
                bx = self.ix0 + iw * (0.12 + 0.76 * h1)
                by = self.iy1 - ((t * (180 + 160 * h2) + h3 * 3000) % depth)
                if by < ys + 30:
                    continue
                r = 7 + 12 * h3
                c.drawCircle(bx + 10 * math.sin(t * 3 + k), by, r, paint((255, 255, 255), 0.28 * a, stroke=3.5))
            for k in range(16):
                h1, h2, h3 = hash01(k * 3 + 101 + self.seed), hash01(k * 5 + 17 + self.seed), hash01(k * 11 + 29 + self.seed)
                gx = self.ix0 + iw * (0.1 + 0.8 * h1)
                gy = self.iy1 - depth * (0.05 + 0.9 * h2)
                tw = max(0.0, math.sin(t * (1.3 + 1.5 * h3) + 6.3 * h3)) ** 10
                if tw < 0.05 or gy < ys + 20:
                    continue
                s = 10 + 16 * h3
                c.drawCircle(gx, gy, s * 1.8, paint((255, 246, 210), 0.25 * tw * a, blur=s))
                c.drawLine(gx - s * 1.6, gy, gx + s * 1.6, gy, paint((255, 250, 230), 0.6 * tw * a, stroke=3))
                c.drawLine(gx, gy - s * 1.6, gx, gy + s * 1.6, paint((255, 250, 230), 0.6 * tw * a, stroke=3))
        # the splash where the stream falls in
        st = self.stream
        if st is not None:
            sw = st.valve.width(t)
            yb = st.bottom(t)
            ys = self.surface(t)
            if sw > 1 and yb is not None and yb >= ys - 2:
                cyc = (t * 3.2) % 1.0
                for k in range(3):
                    u = (cyc + k / 3) % 1.0
                    rw = sw * (1.2 + 3.2 * u)
                    rr = skia.Rect.MakeLTRB(st.x - rw, ys - rw * 0.14, st.x + rw, ys + rw * 0.14)
                    c.drawOval(rr, paint(lighten(LIQ_G[0], 0.6), 0.45 * (1 - u) * a, stroke=5))
                fr = skia.Rect.MakeLTRB(st.x - sw * 1.3, ys - sw * 0.28, st.x + sw * 1.3, ys + sw * 0.3)
                c.drawOval(fr, paint((255, 248, 222), 0.55 * a, blur=sw * 0.25))
                if tot > 0.05:
                    for k in range(8):
                        u = (t * 2.1 + hash01(k + 50)) % 1.0
                        bx = st.x + (hash01(k + 60) - 0.5) * sw * 2.4
                        by = ys + 40 + u * min(500, self.iy1 - ys - 40)
                        c.drawCircle(bx, by, 6 + 8 * hash01(k + 70), paint((255, 255, 255), 0.35 * (1 - u) * a, stroke=3))
        c.restore()


class JarFront(Item):
    """The front glass of a Jar: the outline catching the lamp, a soft and a sharp highlight on the left, a thin one on
    the right, the thick bottom, the rim, and the enamel graduations (a tick every tenth of the goal, the goal line
    labelled $1,000,000)."""
    z = 36

    def __init__(self, jar, res, ticks=True, goal_label=True, t_out=None):
        super().__init__(jar.t_in, t_out, None, False)
        self.jar, self.ticks, self.goal_label = jar, ticks, goal_label
        self.lsize = min(150.0, jar.w * 0.12)
        self.lx = jar.ix0 + 34 + jar.w * 0.2 + 30

    def bounds(self, res):
        return self.jar.bounds(res)

    def draw(self, c, res, t):
        j = self.jar
        a = self.fade(t)
        if a <= 0:
            return
        c.save(); c.clipPath(j.outer, skia.ClipOp.kIntersect, True)
        bot = skia.Rect.MakeLTRB(j.x0, j.iy1, j.x1, j.base)
        c.drawRect(bot, paint(GLASS, 0.10 * a))
        arc = skia.Path(); arc.moveTo(j.x0 + j.rb, j.iy1 + j.bt * 0.45)
        arc.quadTo(j.cx, j.iy1 + j.bt * 0.85, j.x1 - j.rb, j.iy1 + j.bt * 0.45)
        c.drawPath(arc, paint((255, 255, 255), 0.28 * a, stroke=8))
        hx = j.x0 + j.w * 0.15
        c.drawRect(skia.Rect.MakeLTRB(hx, j.y_sh + 60, hx + j.w * 0.075, j.iy1 - 40), paint((255, 255, 255), 0.12 * a, blur=22))
        c.drawLine(hx + j.w * 0.022, j.y_sh + 90, hx + j.w * 0.022, j.iy1 - 70, paint((255, 255, 255), 0.42 * a, stroke=9))
        c.drawLine(j.x1 - j.w * 0.065, j.y_sh + 120, j.x1 - j.w * 0.065, j.iy1 - 90, paint((255, 255, 255), 0.16 * a, stroke=12, blur=4))
        sh = skia.Path(); sh.moveTo(j.cx - j.nw * 0.3, j.y_neck + 30)
        sh.quadTo(j.x0 + j.w * 0.12, j.y_neck + (j.y_sh - j.y_neck) * 0.45, j.x0 + j.w * 0.1, j.y_sh + 40)
        c.drawPath(sh, paint((255, 255, 255), 0.30 * a, stroke=8))
        c.restore()
        c.drawPath(j.outer, paint(GLASS, 0.34 * a, stroke=10))
        c.drawPath(j.inner, paint(GLASS, 0.12 * a, stroke=6))
        nx0, nx1 = j.cx - j.nw / 2 - 16, j.cx + j.nw / 2 + 16
        rim = skia.Rect.MakeLTRB(nx0, j.top - 34, nx1, j.top + 34)
        c.drawOval(rim, paint(GLASS, 0.5 * a, stroke=14))
        rim2 = skia.Rect.MakeLTRB(nx0 + 30, j.top - 20, nx1 - 30, j.top + 22)
        c.drawOval(rim2, paint(GLASS, 0.2 * a, stroke=6))
        if self.ticks:
            x0 = j.ix0 + 34
            for k in range(1, 11):
                y = j.y_of(k / 10)
                L = j.w * (0.2 if k == 10 else 0.13 if k == 5 else 0.08)
                c.drawLine(x0, y, x0 + L, y, paint(CREAM, (0.85 if k == 10 else 0.55) * a, stroke=14 if k == 10 else 8))
            if self.goal_label:
                dtext(c, res, F.GOAL_TXT, self.lx, j.goal_y - 26, self.lsize, "tapeb", paint(CREAM, 0.9 * a), 0.04, "left")


# ------------------------------------------------------------------ the tap and its stream
def _chrome(c, rect, vertical, a, r):
    """A chrome bar: bands of light and dark across it."""
    if vertical:
        pts = [skia.Point(rect.left(), 0), skia.Point(rect.right(), 0)]
    else:
        pts = [skia.Point(0, rect.top()), skia.Point(0, rect.bottom())]
    g = skia.GradientShader.MakeLinear(pts, [col((84, 90, 102), a), col((236, 241, 248), a), col((150, 158, 172), a),
                                             col((58, 64, 76), a), col((196, 203, 214), a)], [0.0, 0.26, 0.52, 0.8, 1.0])
    p = skia.Paint(AntiAlias=True); p.setShader(g)
    c.drawRRect(skia.RRect.MakeRectXY(rect, r, r), p)


class Tap(Item):
    """A chrome wall tap seen straight on: the round wall flange on `side` (-1 = left of the spout), the body, the spout
    pointing down at (sx, sy) and a lever on top whose angle follows the valve (a wider stream = a lever raised
    further). s scales it."""
    z = 40

    def __init__(self, sx, sy, valve, side=-1, s=1.0, t_in=-5.0, t_out=None, notch_w=()):
        super().__init__(t_in, t_out, None, True)
        self.sx, self.sy, self.valve, self.side, self.s, self.notch_w = sx, sy, valve, side, s, tuple(notch_w)
        self.L, self.H, self.T = 400 * s, 230 * s, 104 * s
        self.fx, self.fy = sx + side * self.L, sy - self.H
        self.hx = self.fx + (sx - self.fx) * 0.42
        self.pivot = (self.hx, self.fy - self.T / 2 - 88 * s)

    def lever_deg(self, t):
        w = self.valve.width(t)
        return 0.0 if w <= 0.5 else min(62.0, 9.0 + 0.2 * w)

    def cues(self):
        return [("click", tt, 0.5, {}) for tt in self.valve.changes()]

    def bounds(self, res):
        s = self.s
        xs = (self.fx, self.sx)
        return skia.Rect.MakeLTRB(min(xs) - 600 * s, self.fy - 700 * s, max(xs) + 600 * s, self.sy + 200 * s)

    def _shape(self, c, a, t, shadow=False):
        s, T = self.s, self.T
        if shadow:
            p = paint((0, 0, 0), 0.45 * a, blur=26)
        x_a, x_b = min(self.fx, self.sx), max(self.fx, self.sx)
        body = skia.Rect.MakeLTRB(x_a - 10, self.fy - T / 2, x_b + T * 0.46, self.fy + T / 2)
        spout = skia.Rect.MakeLTRB(self.sx - T * 0.46, self.fy, self.sx + T * 0.46, self.sy - 30 * s)
        tip = skia.Rect.MakeLTRB(self.sx - T * 0.56, self.sy - 46 * s, self.sx + T * 0.56, self.sy)
        bon = skia.Rect.MakeLTRB(self.hx - 62 * s, self.pivot[1], self.hx + 62 * s, self.fy - T / 2 + 8)
        if shadow:
            for r in (body, spout, tip, bon):
                c.drawRect(r, p)
            c.drawCircle(self.fx, self.fy, 112 * s, p)
            return
        # flange
        g = skia.GradientShader.MakeRadial(skia.Point(self.fx - 30 * s, self.fy - 40 * s), 140 * s,
                                           [col((240, 244, 250), a), col((150, 158, 172), a), col((60, 66, 78), a)], [0.0, 0.55, 1.0])
        p = skia.Paint(AntiAlias=True); p.setShader(g)
        c.drawCircle(self.fx, self.fy, 112 * s, p)
        c.drawCircle(self.fx, self.fy, 112 * s, paint((30, 34, 40), 0.6 * a, stroke=5))
        _chrome(c, body, False, a, T / 2)
        _chrome(c, spout, True, a, T * 0.3)
        c.drawCircle(self.sx, self.fy, T * 0.5, paint((150, 158, 170), a))
        _chrome(c, skia.Rect.MakeLTRB(self.sx - T * 0.5, self.fy - T * 0.5, self.sx + T * 0.5, self.fy + T * 0.5), True, 0.6 * a, T * 0.5)
        _chrome(c, tip, True, a, 10 * s)
        c.drawRect(skia.Rect.MakeLTRB(tip.left(), tip.bottom() - 8 * s, tip.right(), tip.bottom()), paint((40, 44, 52), 0.8 * a))
        _chrome(c, bon, True, a, 18 * s)
        # the lever, raised by the flow
        deg = self.lever_deg(t)
        d = 1 if self.sx > self.fx else -1
        px, py = self.pivot
        c.save(); c.translate(px, py); c.rotate(-d * deg)
        lv = skia.Rect.MakeLTRB(min(0, d * 340 * s), -24 * s, max(0, d * 340 * s), 24 * s)
        c.save(); c.translate(10 * s, 18 * s); c.drawRRect(skia.RRect.MakeRectXY(lv, 24 * s, 24 * s), paint((0, 0, 0), 0.4 * a, blur=10)); c.restore()
        _chrome(c, lv, False, a, 24 * s)
        g = skia.GradientShader.MakeRadial(skia.Point(d * 340 * s - 10 * s, -14 * s), 52 * s,
                                           [col((245, 248, 252), a), col((140, 148, 162), a), col((54, 60, 72), a)], [0.0, 0.5, 1.0])
        p = skia.Paint(AntiAlias=True); p.setShader(g)
        c.drawCircle(d * 340 * s, 0, 44 * s, p)
        c.restore()
        g = skia.GradientShader.MakeRadial(skia.Point(px - 8 * s, py - 10 * s), 44 * s,
                                           [col((245, 248, 252), a), col((120, 128, 142), a)], [0.0, 1.0])
        p = skia.Paint(AntiAlias=True); p.setShader(g)
        c.drawCircle(px, py, 36 * s, p)

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        if self.notch_w:                                           # a painted scale behind the lever, one notch a step
            px, py = self.pivot
            d = 1 if self.sx > self.fx else -1
            R = 440 * self.s
            arc = skia.Path()
            arc.addArc(skia.Rect.MakeLTRB(px - R, py - R, px + R, py + R), -40.0 if d > 0 else 180.0, 40.0)
            c.drawPath(arc, paint(CREAM_M, 0.5 * a, stroke=8))
            for w in self.notch_w:
                ang = math.radians(min(62.0, 9.0 + 0.2 * w))
                ca, sa = math.cos(ang), math.sin(ang)
                c.drawLine(px + d * R * 0.9 * ca, py - R * 0.9 * sa, px + d * R * 1.1 * ca, py - R * 1.1 * sa,
                           paint(CREAM, 0.8 * a, stroke=12))
        c.save(); c.translate(30, 44); self._shape(c, a, t, shadow=True); c.restore()
        self._shape(c, a, t)


class Stream(Item):
    """Liquid gold falling from a tap's spout into a jar: its width follows the valve, its front falls under gravity
    when the tap opens (frame-0 streams are already running), and it ends at the jar's liquid surface."""
    z = 33
    G = 15000.0

    def __init__(self, x, y0, jar, valve, t_out=None):
        super().__init__(-5.0, t_out, None, True)
        self.x, self.y0, self.jar, self.valve = x, y0, jar, valve
        jar.stream = self

    def cues(self):
        t_on = self.valve.t_on()
        return [("slide", t_on, 0.22, {})] if t_on is not None and t_on > 0 else []

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 400, self.y0 - 60, self.x + 400, self.jar.base + 100)

    def bottom(self, t):
        t_on = self.valve.t_on()
        if t_on is None or t < t_on:
            return None
        yb = self.jar.surface(t)
        if t_on > -1:
            yb = min(yb, self.y0 + 0.5 * self.G * (t - t_on) ** 2)
        return yb

    def draw(self, c, res, t):
        w = self.valve.width(t)
        yb = self.bottom(t)
        a = self.fade(t)
        if w < 1 or yb is None or yb <= self.y0 + 4 or a <= 0:
            return
        L = yb - self.y0
        n = max(8, int(L / 40))
        left, right = [], []
        for i in range(n + 1):
            u = i / n
            y = self.y0 + L * u
            hw = w / 2 * (1 - 0.2 * min(1.0, (y - self.y0) / 900))
            wob = w * 0.07 * math.sin(y * 0.011 - t * 15) + w * 0.04 * math.sin(y * 0.027 + t * 9)
            left.append((self.x - hw + wob, y)); right.append((self.x + hw + wob * 0.6, y))
        p = skia.Path(); p.moveTo(*left[0])
        for q in left[1:]:
            p.lineTo(*q)
        for q in reversed(right):
            p.lineTo(*q)
        p.close()
        g = skia.GradientShader.MakeLinear([skia.Point(self.x - w / 2, 0), skia.Point(self.x + w / 2, 0)],
                                           [col(LIQ_G[2], a), col(LIQ_G[1], a), col(lighten(LIQ_G[0], 0.45), a), col(LIQ_G[1], a),
                                            col(shade(LIQ_G[2], 0.8), a)], [0.0, 0.25, 0.42, 0.7, 1.0])
        pp = skia.Paint(AntiAlias=True); pp.setShader(g)
        c.drawPath(p, paint(LIQ_G[1], 0.25 * a, blur=w * 0.6))
        c.drawPath(p, pp)
        hl = skia.Path(); hl.moveTo(left[0][0] + w * 0.3, self.y0)
        for (lx, ly), (rx, _) in zip(left[1:], right[1:]):
            hl.lineTo(lx + (rx - lx) * 0.32, ly)
        c.drawPath(hl, paint((255, 250, 228), 0.42 * a, stroke=max(4, w * 0.11)))
        span = max(200.0, L)
        for k in range(5):
            yk = self.y0 + ((t * 2400 + k * span / 5) % span)
            if yk > yb - 20:
                continue
            c.drawOval(skia.Rect.MakeLTRB(self.x - w * 0.18, yk - 26, self.x + w * 0.02, yk + 26), paint((255, 252, 236), 0.55 * a, blur=4))


# ------------------------------------------------------------------ label-maker tape, sticker, dial, rules
class Tape(Item):
    """An embossed label-maker tape: a strip of coloured plastic, cut at slightly uneven angles, with raised cream
    letters, pressed on at t_in (a small settle and a pop). (x, y) = the strip's centre (align 'center'), left end
    ('left') or right end ('right'); y is its vertical centre. rot in degrees."""
    z = 50

    def __init__(self, text, x, y, size, t_in=-5.0, rgb=TAPE_BLACK, ink=TAPE_INK, align="center", rot=0.0, t_out=None,
                 z=None, max_w=None, pulses=(), sound=True, seed=0):
        super().__init__(t_in, t_out, z, sound)
        self.text, self.x, self.y, self.size, self.rgb, self.ink = text, x, y, size, rgb, ink
        self.align, self.rot, self.max_w, self.pulses, self.seed = align, rot, max_w, tuple(pulses), seed

    def _size(self, res):
        if not self.max_w:
            return self.size
        return min(self.size, fit(res, self.text, self.max_w - 1.1 * self.size, "tape", 0.10))

    def geom(self, res):
        s = self._size(res)
        tw = text_width(res, self.text, s, "tape", 0.10)
        W, H = tw + 1.1 * s, 1.5 * s
        x0 = self.x - W / 2 if self.align == "center" else self.x - W if self.align == "right" else self.x
        return s, tw, x0, self.y - H / 2, W, H

    def box(self, res):
        s, tw, x0, y0, W, H = self.geom(res)
        return x0, y0, x0 + W, y0 + H

    def cues(self):
        return [("pop", self.t_in, 0.28, {})] if self.sfx and self.t_in > 0 else []

    def bounds(self, res):
        s, tw, x0, y0, W, H = self.geom(res)
        return skia.Rect.MakeLTRB(x0 - 200, y0 - 200, x0 + W + 200, y0 + H + 200)

    def draw(self, c, res, t):
        a = self.fade(t)
        k, rx = 1.0, 0.0
        if self.t_in > 0:
            u = ramp(t, self.t_in, 0.22)
            if u <= 0:
                return
            e = ease_out_cubic(u)
            k = 1 + 0.16 * (1 - e)
            rx = 5 * (1 - e)
            a *= min(1.0, u * 4)
        for tp in self.pulses:
            if tp <= t < tp + 0.8:
                k *= 1 + 0.08 * math.sin(math.pi * (t - tp) / 0.8)
        if a <= 0:
            return
        s, tw, x0, y0, W, H = self.geom(res)
        cx, cy = x0 + W / 2, y0 + H / 2
        c.save()
        c.translate(cx, cy); c.rotate(self.rot + rx); c.scale(k, k); c.translate(-cx, -cy)
        j1, j2 = (hash01(self.seed + 3) - 0.5) * H * 0.16, (hash01(self.seed + 7) - 0.5) * H * 0.16
        strip = skia.Path()
        strip.moveTo(x0 + max(0, j1), y0); strip.lineTo(x0 + W + min(0, j2), y0)
        strip.lineTo(x0 + W - max(0, -j2), y0 + H); strip.lineTo(x0 - min(0, j1), y0 + H); strip.close()
        c.save(); c.translate(s * 0.06, s * 0.1); c.drawPath(strip, paint((0, 0, 0), 0.55 * a, blur=s * 0.08)); c.restore()
        g = skia.GradientShader.MakeLinear([skia.Point(0, y0), skia.Point(0, y0 + H)],
                                           [col(lighten(self.rgb, 0.22), a), col(self.rgb, a), col(shade(self.rgb, 0.7), a)],
                                           [0.0, 0.3, 1.0])
        p = skia.Paint(AntiAlias=True); p.setShader(g)
        c.drawPath(strip, p)
        c.drawLine(x0 + s * 0.2, y0 + H * 0.12, x0 + W - s * 0.2, y0 + H * 0.12, paint((255, 255, 255), 0.16 * a, stroke=s * 0.03))
        f = res.font("tape", s)
        widths = f.getWidths(f.textToGlyphs(self.text))
        gap = 0.10 * s
        xx = cx - tw / 2
        base = cy + cap_h(res, "tape", s) / 2
        for i, ch in enumerate(self.text):
            jy = (hash01(i * 17 + self.seed) - 0.5) * s * 0.05
            c.drawString(ch, xx + s * 0.025, base + jy + s * 0.035, f, paint((0, 0, 0), 0.55 * a))
            c.drawString(ch, xx - s * 0.012, base + jy - s * 0.018, f, paint((255, 255, 255), 0.25 * a))
            c.drawString(ch, xx, base + jy, f, paint(self.ink, (0.9 + 0.1 * hash01(i + self.seed)) * a))
            xx += widths[i] + gap
        c.restore()


class Sticker(Item):
    """A round price sticker slapped on at t_in: glossy red, two lines of white type, a soft shadow."""
    z = 56

    def __init__(self, lines, x, y, r, t_in, rgb=(208, 34, 38), rot=-8.0):
        super().__init__(t_in, None, None, True)
        self.lines, self.x, self.y, self.r, self.rgb, self.rot = lines, x, y, r, rgb, rot

    def cues(self):
        return [("stamp", self.t_in, 0.5, {})] if self.t_in > 0 else []

    def bounds(self, res):
        R = self.r * 1.6
        return skia.Rect.MakeLTRB(self.x - R, self.y - R, self.x + R, self.y + R)

    def draw(self, c, res, t):
        u = ramp(t, self.t_in, 0.2) if self.t_in > 0 else 1.0
        if u <= 0:
            return
        e = ease_out_cubic(u)
        k = 1 + 0.35 * (1 - e)
        a = min(1.0, u * 3) * self.fade(t)
        if a <= 0:
            return
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot + 10 * (1 - e)); c.scale(k, k)
        r = self.r
        c.drawCircle(r * 0.06, r * 0.1, r, paint((0, 0, 0), 0.5 * a, blur=r * 0.08))
        g = skia.GradientShader.MakeRadial(skia.Point(-r * 0.3, -r * 0.35), r * 1.5,
                                           [col(lighten(self.rgb, 0.25), a), col(self.rgb, a), col(shade(self.rgb, 0.7), a)], [0.0, 0.5, 1.0])
        p = skia.Paint(AntiAlias=True); p.setShader(g)
        c.drawCircle(0, 0, r, p)
        c.drawCircle(0, 0, r * 0.9, paint((255, 255, 255), 0.5 * a, stroke=r * 0.02))
        (t1, s1), (t2, s2) = self.lines
        dtext(c, res, t1, 0, r * 0.12, r * s1, "tapeb", paint((255, 255, 255), a), 0.0, "center")
        dtext(c, res, t2, 0, r * 0.12 + r * s2 * 1.25, r * s2, "tapeb", paint((255, 255, 255), 0.92 * a), 0.08, "center")
        sh = skia.Path(); sh.addArc(skia.Rect.MakeLTRB(-r * 0.8, -r * 0.8, r * 0.8, r * 0.8), 200, 70)
        c.drawPath(sh, paint((255, 255, 255), 0.35 * a, stroke=r * 0.06, blur=r * 0.02))
        c.restore()


class AgeDial(Item):
    """The replay's clock: the age shown as a whole number in painted type, age_fn(t) from 25 to 65 (each frame shows the
    age whose balance the jar holds), with a small swell when it arrives."""
    z = 60

    def __init__(self, x, y, size, age_fn, t0, t1, rgb=CREAM, t_in=-5.0, t_out=None):
        super().__init__(t_in, t_out, None, True)
        self.x, self.y, self.size, self.age_fn, self.t0, self.t1, self.rgb = x, y, size, age_fn, t0, t1, rgb

    def cues(self):
        return [("ticks", self.t0, 0.3, {})]

    def bounds(self, res):
        s = self.size
        return skia.Rect.MakeLTRB(self.x - 2 * s, self.y - 1.5 * s, self.x + 2 * s, self.y + s)

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        txt = f"{int(round(self.age_fn(t)))}"
        k = 1 + 0.1 * math.sin(math.pi * ramp(t, self.t1, 0.5)) if self.t1 <= t < self.t1 + 0.5 else 1.0
        s = self.size
        c.save(); c.translate(self.x, self.y - s * 0.36); c.scale(k, k); c.translate(-self.x, -(self.y - s * 0.36))
        dtext(c, res, txt, self.x + s * 0.02, self.y + s * 0.04, s, "deco", paint((0, 0, 0), 0.6 * a, blur=s * 0.04), 0.0, "center")
        dtext(c, res, txt, self.x, self.y, s, "deco", paint(self.rgb, a), 0.0, "center")
        c.restore()


class Rule(Item):
    """A painted line along pts (a polyline, or a curve through 3 points with curve=True) that draws on from t_in over
    dur, with an arrowhead at the end (arrow=True), at both ends (arrow='both') or end ticks (ticks=True)."""
    z = 45

    def __init__(self, pts, t_in, dur=0.45, rgb=CREAM, width=16, arrow=True, curve=False, ticks=False, t_out=None, sound=True):
        super().__init__(t_in, t_out, None, sound)
        self.pts, self.dur, self.rgb, self.width, self.arrow, self.ticks = pts, dur, rgb, width, arrow, ticks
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
        return [("slide", self.t_in, 0.2, {})] if self.t_in > 0 and self.sfx else []

    def _head(self, c, tip, prev, a):
        (x1, y1), (x0, y0) = tip, prev
        ang = math.atan2(y1 - y0, x1 - x0)
        s = self.width * 4.4
        tri = skia.Path()
        tri.moveTo(x1 + math.cos(ang) * s * 0.4, y1 + math.sin(ang) * s * 0.4)
        tri.lineTo(x1 + math.cos(ang + 2.5) * s, y1 + math.sin(ang + 2.5) * s)
        tri.lineTo(x1 + math.cos(ang - 2.5) * s, y1 + math.sin(ang - 2.5) * s)
        tri.close()
        c.drawPath(tri, paint(self.rgb, a))

    def draw(self, c, res, t):
        u = ease_in_out(ramp(t, self.t_in, self.dur)) if self.t_in > 0 else 1.0
        a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        p = partial_path(self.path, u)
        c.save(); c.translate(10, 16); c.drawPath(p, paint((0, 0, 0), 0.5 * a, stroke=self.width + 6, blur=8)); c.restore()
        c.drawPath(p, paint(self.rgb, a, stroke=self.width))
        if u >= 0.98:
            if self.arrow:
                self._head(c, self.pts[-1], self.pts[-2], a)
                if self.arrow == "both":
                    self._head(c, self.pts[0], self.pts[1], a)
            if self.ticks:
                for (x, y) in (self.pts[0], self.pts[-1]):
                    c.drawLine(x, y - self.width * 5, x, y + self.width * 1.5, paint(self.rgb, a, stroke=self.width))


# ------------------------------------------------------------------ the film
def build_film(doc):
    # word_times.py put "sixty" / "fifty" after "By ...?" on the next run of speech (0.7 s late) and a few words
    # 0.1-0.3 s off; checked against Whisper medium word times of audio/narration.m4a
    T = Timing(doc, adj={(4, "sixty"): -0.72, (4, "five"): -0.1, (5, "fifty"): -0.74, (5, "twelve"): -0.12,
                         (2, "three"): 0.1, (3, "seven"): 0.12, (9, "say"): 0.3, (10, "buys"): 0.12})
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    BOARD.make()                                                   # assets/prep/limewash.png (once)
    look = dict(LOOKS["night"], board="limewash.png", bg=BG, grade=(1.03, 1.0, 0.97), dim=DIM, glow=0.24, vignette=0.6,
                grain=0.02, curve=0.22)
    film = Film(dur, fps=30, look=look)
    wb = WallBoard()
    film.items[film.items.index(film.board)] = wb
    film.board = wb
    kit.use_look("night")
    kit._cur.update(ink=CREAM, mute=CREAM_M, accent=GOLD, good=GREEN, bad=RED, on_accent=TAPE_BLACK, dim=DIM)
    film.fade_in, film.fade_out = 0.0, 0.0                         # the last frame IS the first frame: no dip to black
    film.room_tone = [[0, dur]]
    add, cue = film.add, film.cue
    cam = Cam(film, "short")
    res = doc.res()
    SAFE_W, SAFE_H = cam.F["safe_w"], cam.F["safe_h"]
    veils = []
    geo = {}

    TOP_F, BOT_F = 0.075, 0.665          # a framed block sits between 7.5 % (clear of the Shorts player's top icons)
                                         # and 66.5 % of the height (clear of the caption band's soft edge at 67.5 %)

    def blk(t, x, y0, y1, k=1.0, rot=0.0, strength=0.3, light=None, w=CW + 300, zmax=0.95, radius=None, ax=None):
        """Frame the block y0..y1 (width w, centred on x) between TOP_F and BOT_F of the frame height and inside the
        left 88 % (zoom capped at zmax, times k)."""
        z = min(zmax, cam.fit(w, y1 - y0, 0.95), (BOT_F - TOP_F) * FH / (y1 - y0)) * k
        cy = (y0 + y1) / 2
        cam(t, x, cy, z, rot, radius=radius or 0.45 * FH / z, strength=strength, light=light or (x, cy),
            at=(TOP_F + BOT_F) / 2, ax=SAFE_W / 2 if ax is None else ax)
        return z

    def lt(text, x, y, size, t=-5.0, rgb=CREAM, **k):
        return add(Letter(text, x, y, size, t, rgb=rgb, **k))

    def small(text, x, y, t=-5.0, size=190, rgb=CREAM_M, **k):
        return add(Letter(text, x, y, size, t, rgb=rgb, font=k.pop("font", "tape"), track=k.pop("track", 0.06),
                          max_w=k.pop("max_w", CW), shadow=k.pop("shadow", 0.5), **k))

    def tape(text, x, y, size, t=-5.0, **k):
        return add(Tape(text, x, y, size, t, **k))

    def veil(x, y0, y1, t_in):
        v = add(WallVeil(film, x - 2500, y0 - 500, x + 2500, y1 + 500, t_in))
        veils.append(v)
        return v

    def jar_set(cx, base, w, h, level, valve=None, sy=None, side=-1, s=1.0, seed=0, t_tap=-5.0, glow=0.12, ticks=True,
                notch_w=()):
        """A jar (+ its front glass), and when a valve is given its tap and stream: the spout at (cx, sy)."""
        j = add(Jar(cx, base, w, h, level, seed=seed, glow=glow))
        add(JarFront(j, res, ticks=ticks))
        tp = None
        if valve is not None:
            add(Stream(cx, sy, j, valve))
            tp = add(Tap(cx, sy, valve, side=side, s=s, t_in=t_tap, notch_w=notch_w))
        return j, tp

    full = lambda t: (1.0, 1.0)                                    # noqa: E731
    w65, w60, w50 = ws(F.need[65]), ws(F.need[60]), ws(F.need[50])
    assert abs(w50 / w65 - F.ratio_50_65) < 1e-9                   # the streams are to scale: more than triple
    TAP_UP = 540                                                   # from the spout tip up to the top of a raised lever

    # ============================================================ A  HOOK (frame 0): lines 1-2 (and the loop, 12)
    A0 = -2700
    q1, q2 = F.GOAL_TXT, f"BY {F.TARGET_AGES[2]}?"
    qs = min(660, fit(res, q1, 3300, "deco", 0.0))
    t_mil, t_65 = W(1, "million") - 0.05, W(1, "sixty") - 0.05
    t_381 = W(2, "three") - 0.05
    yq1 = A0 + cap_h(res, "deco", qs)
    lt(q1, XL, yq1, qs, -5.0, rgb=CREAM, pulses=(t_mil,))
    yq2 = yq1 + qs * 0.3 + cap_h(res, "deco", qs)
    lt(q2, XL, yq2, qs, -5.0, rgb=GOLD, gilt=True, pulses=(t_65,))
    jwA, jhA = 1300, 2350
    jxA = XL - 980
    spA = yq2 + 260 + TAP_UP
    topA = spA + 190
    baseA = topA + jhA
    vA = Valve([(-5.0, w65)])
    jarA, tapA = jar_set(jxA, baseA, jwA, jhA, full, vA, spA, seed=1)
    tape(f"BY {F.TARGET_AGES[2]}", jxA, jarA.y_of(0.3), 240, -5.0, rot=-2.0, seed=1)
    # the payoff, right of the jar
    x_amt = XL + 760
    as_ = min(760, fit(res, F.M65_TXT, 1750, "deco", 0.0))
    y_a1 = topA + 380 + cap_h(res, "deco", as_)
    amtA = lt(F.M65_TXT, x_amt, y_a1, as_, -5.0, rgb=GOLD, gilt=True, pulses=(t_381, W(12, "small") - 0.05))
    y_a2 = y_a1 + 200 + cap_h(res, "deco", 330)
    lt("A MONTH", x_amt, y_a2, 330, -5.0, rgb=CREAM)
    y_a3 = y_a2 + 170 + 190 * 0.75
    tape("FROM AGE " + F.START_TXT, x_amt, y_a3, 190, -5.0, seed=2)
    add(Shelf(XL - 1750, XL + 1750, baseA, seed=1))
    y_note = baseA + 150 + 220 + 60 + 170 * 0.75
    tape(F.NOTE_TXT, XL, y_note, 170, -5.0, max_w=3300, seed=3)
    A1 = y_note + 170 * 0.75 + 60
    add(Flash(XL, yq1 - qs * 0.35, 1800, t_mil, a=0.14, rgb=CREAM))
    add(Flash(jxA, jarA.goal_y, 1000, t_mil + 0.1, a=0.2))
    add(Flash(x_amt, y_a1 - as_ * 0.35, 1300, t_381, a=0.24))
    add(Flash(x_amt, y_a1 - as_ * 0.35, 1300, W(12, "small") - 0.05, a=0.28))
    add(Glow(XL, (A0 + A1) / 2, 4300, a=0.07))
    add(Glow(XL - 300, A0 + 900, 2600, a=0.05))
    geo["A"] = (A0, A1)

    def a_key(t, k=1.0, rot=-0.3, strength=0.24):
        return blk(t, XL, A0 - 150, A1 + 80, k=k, rot=rot, zmax=0.95, strength=strength, light=(XL, (A0 + A1) / 2), w=3700)

    zA = a_key(0.0)
    a_key(t_mil + 0.25, k=1.01, rot=-0.2)
    blk(t_381 + 0.15, XL, A0 - 150, A1 + 80, k=1.025, rot=0.0, light=(x_amt - 200, y_a1), zmax=0.95, strength=0.3, w=3700)
    blk(E(2) + 0.1, XL, A0 - 150, A1 + 80, k=1.035, rot=0.15, light=(x_amt - 200, y_a1), zmax=0.95, strength=0.3, w=3700)

    # ============================================================ B  THE EXAMPLE (line 3)
    B0 = A1 + 1150
    t3 = L(3)
    t_start, t_25 = W(3, "Starting") - 0.05, W(3, "twenty") - 0.05
    t_ass, t_7 = W(3, "assumed") - 0.05, W(3, "seven") - 0.05
    jwB, jhB = 1050, 1700
    jxB = XL - 1000
    spB = B0 + TAP_UP
    topB = spB + 170
    baseB = topB + jhB
    vB = Valve([(t_start, w65)])
    lvB = keyed([(-5.0, 0.0), (t_start + 0.35, 0.0), (t_start + 2.4, 0.05)])
    jarB, _ = jar_set(jxB, baseB, jwB, jhB, lambda t: (lvB(t), lvB(t)), vB, spB, seed=2)
    tape("AGE " + F.START_TXT, jxB, jarB.y_of(0.32), 260, t_25, rot=1.5, seed=4, pulses=())
    xr7 = XL + 800
    s7 = 1150
    y7 = B0 + 200 + cap_h(res, "deco", s7)
    lt(F.RATE_TXT, xr7, y7, s7, t_7, rgb=GOLD, gilt=True, land=True, hit=0.35)
    y_yr = y7 + 200 + 220 * 0.75
    tape("YEARLY RETURN", xr7, y_yr, 220, t_7 + 0.25, seed=5)
    y_as = y_yr + 220 * 0.75 + 140 + 220 * 0.75
    tape("ASSUMED, NOT A PROMISE", xr7, y_as, 220, t_ass, rgb=TAPE_RED, rot=-3.0, max_w=1850, seed=6)
    add(Shelf(XL - 1750, XL + 1750, baseB, seed=2))
    fy = baseB + 150 + 220 + 60 + 165 * 0.75
    notes = ("COMPOUNDED MONTHLY", "SAVED AT EACH MONTH-END", "NO FEES OR TAXES")
    tape(notes[0], XL - 1690, fy, 165, t3 + 0.9, align="left", seed=7, sound=False)
    tape(notes[2], XL + 1690, fy, 165, t3 + 1.05, align="right", seed=9, sound=False)
    tape(notes[1], XL, fy + 330, 165, t3 + 1.2, seed=8, sound=False)
    B1 = fy + 330 + 165 * 0.75 + 60
    add(Flash(xr7, y7 - s7 * 0.35, 1400, t_7, a=0.22))
    add(Glow(XL, (B0 + B1) / 2, 4000, a=0.06))
    geo["B"] = (B0, B1)
    blk(t3 + 0.25, XL, B0 - 200, B1 + 100, k=0.98, rot=0.3, light=(XL, (B0 + B1) / 2), zmax=0.95)
    blk(t_7 + 0.15, XL, B0 - 200, B1 + 100, k=1.0, rot=0.15, light=(xr7 - 200, y7), zmax=0.95, strength=0.36)
    blk(E(3) + 0.15, XL, B0 - 200, B1 + 100, k=1.01, rot=0.0, light=(xr7 - 400, y7 + 300), zmax=0.95, strength=0.36)
    veil(XL, A0, A1, t3 + 0.05)

    # ============================================================ C  BY 65 / BY 60 / BY 50 (lines 4-6)
    C0 = B1 + 1150
    t4, t5, t6 = L(4), L(5), L(6)
    t_60, t_555 = W(4, "sixty") - 0.08, W(4, "five") - 0.05
    t_50, t_1234 = W(5, "fifty") - 0.08, W(5, "twelve") - 0.05
    t_15, t_tri = W(6, "Fifteen") - 0.05, W(6, "triple") - 0.05
    t_rev = t4 - 0.6                                               # the shelf is set out before the camera arrives
    pitch = 1160
    xs = [XL - pitch, XL, XL + pitch]
    ages = [65, 60, 50]
    so = 470
    y_over = C0 + cap_h(res, "deco", so)
    over = lt(F.OVER3_TXT, XL, y_over, so, t_tri, rgb=GOLD, gilt=True, land=True, hit=0.35)
    sz_amt = min(360, fit(res, F.M50_TXT, 1060, "deco", 0.0))
    y_amt = y_over + 430 + cap_h(res, "deco", sz_amt)
    arc_y = y_amt - cap_h(res, "deco", sz_amt) - 80
    add(Rule([(xs[0], arc_y), (XL, y_over + 120), (xs[2], arc_y)], t_tri - 0.25, dur=0.4, rgb=GOLD, width=16, curve=True))
    amts = [F.M65_TXT, F.M60_TXT, F.M50_TXT]
    lands = [t_rev, t_555, t_1234]
    amt_items = []
    for i, x in enumerate(xs):
        if i == 0:
            amt_items.append(lt(amts[i], x, y_amt, sz_amt, t_rev, rgb=GOLD, gilt=True, pulses=(t_tri,)))
        else:
            amt_items.append(lt(amts[i], x, y_amt, sz_amt, lands[i], rgb=GOLD, gilt=True, land=True, hit=0.3, q_from=t_rev,
                                pulses=((t_tri,) if i == 2 else ())))
        small("A MONTH", x, y_amt + 130 + cap_h(res, "tape", 170), t_rev, size=170, rgb=CREAM_M, max_w=1000)
    jwC, jhC = 880, 1900
    spC = y_amt + 130 + cap_h(res, "tape", 170) + 170 + TAP_UP
    topC = spC + 170
    baseC = topC + jhC
    lv60 = keyed([(-5.0, 0.0), (t_60 + 0.3, 0.0), (t_60 + 1.7, 1.0)])
    lv50 = keyed([(-5.0, 0.0), (t_50 + 0.2, 0.0), (t_50 + 1.2, 1.0)])
    vC = [Valve([(-5.0, w65)]), Valve([(t_60, w60)]), Valve([(t_50, w50)])]
    lvls = [full, lambda t: (lv60(t), lv60(t)), lambda t: (lv50(t), lv50(t))]
    jarsC = []
    for i, x in enumerate(xs):
        j, _ = jar_set(x, baseC, jwC, jhC, lvls[i], vC[i], spC, seed=10 + i, s=0.9)
        jarsC.append(j)
        tape(f"BY {ages[i]}", x, j.y_of(0.3), 210, t_rev, rot=(-2.0, 1.5, -1.0)[i], seed=11 + i)
    add(Shelf(XL - 1750, XL + 1750, baseC, seed=3))
    y_yrs = baseC + 150 + 220 + 60 + 190 * 0.75
    yrs_t = [t_rev, t_60 + 0.25, t_50 + 0.25]
    for i, x in enumerate(xs):
        tape(F.YEARS_TXT[ages[i]], x, y_yrs, 190, yrs_t[i], seed=21 + i)
    y_br = y_yrs + 190 * 0.75 + 190
    add(Rule([(xs[0], y_br), (xs[2], y_br)], t_15, dur=0.4, rgb=CREAM, width=14, arrow=False, ticks=True))
    s15 = 380
    y15 = y_br + 140 + cap_h(res, "deco", s15)
    lt(F.SOONER_TXT, XL, y15, s15, t_15 + 0.1, rgb=CREAM, land=True, hit=0.25)
    C1 = y15 + 100
    add(Flash(xs[1], y_amt - sz_amt * 0.35, 900, t_555, a=0.22))
    add(Flash(xs[2], y_amt - sz_amt * 0.35, 900, t_1234, a=0.22))
    add(Flash(XL, y_over - so * 0.35, 1500, t_tri, a=0.22))
    add(Flash(xs[0], spC + 400, 600, t_tri + 0.05, a=0.25))
    add(Flash(xs[2], spC + 400, 900, t_tri + 0.05, a=0.25))
    add(Glow(XL, (C0 + C1) / 2, 4400, a=0.07))
    geo["C"] = (C0, C1)
    top_c = y_amt - cap_h(res, "deco", sz_amt) - 150
    blk(t4 + 0.3, XL, top_c, baseC + 200, k=1.0, rot=-0.3, light=(xs[1], (spC + baseC) / 2), zmax=0.95, strength=0.32)
    blk(t_555 + 0.15, XL, top_c, baseC + 200, k=1.01, rot=-0.2, light=(xs[1], y_amt + 300), zmax=0.95, strength=0.36)
    blk(t5 + 0.15, XL, top_c, baseC + 200, k=1.01, rot=0.1, light=(xs[2], (spC + baseC) / 2), zmax=0.95, strength=0.34)
    blk(t_1234 + 0.15, XL, top_c, baseC + 200, k=1.02, rot=0.2, light=(xs[2], y_amt + 300), zmax=0.95, strength=0.36)
    blk(t6 + 0.2, XL, C0 - 150, C1 + 100, k=0.99, rot=0.3, light=(XL, (C0 + C1) / 2), zmax=0.95, strength=0.26)
    blk(t_tri + 0.3, XL, C0 - 150, C1 + 100, k=1.0, rot=0.2, light=(XL, (C0 + C1) / 2 - 300), zmax=0.95, strength=0.26)
    blk(E(6) + 0.1, XL, C0 - 150, C1 + 100, k=1.005, rot=0.1, light=(XL, (C0 + C1) / 2 - 300), zmax=0.95, strength=0.26)
    veil(XL, B0, B1, t4 - 0.1)

    # ============================================================ right column, top-down from A's top: F, E, D
    # F  START EARLY (line 11)
    t11 = L(11)
    t_se, t_raise, t_pay = W(11, "Start") - 0.05, W(11, "raise") - 0.06, W(11, "pay") - 0.02
    F0 = A0
    sse = min(700, fit(res, "START EARLY", 3300, "deco", 0.0))
    y_se = F0 + cap_h(res, "deco", sse)
    lt("START EARLY", XR, y_se, sse, t_se, rgb=GOLD, gilt=True, wipe=0.45, hit=0.3)
    jwF, jhF = 1200, 1800
    jxF = XR - 700
    sF = 1.3
    spF = y_se + 300 + TAP_UP * sF + 120
    topF = spF + 190
    baseF = topF + jhF
    wf = [w65, w65 * 1.5, w65 * 2.1]                               # "raise it": wider each pay rise (illustration)
    vF = Valve([(-5.0, wf[0]), (t_raise, wf[1]), (t_pay + 0.1, wf[2])])
    lvF = keyed([(-5.0, 0.18), (t11, 0.2), (E(11) + 1.5, 0.42)])
    jarF, tapF = jar_set(jxF, baseF, jwF, jhF, lambda t: (lvF(t), lvF(t)), vF, spF, s=sF, seed=30)
    xpr = XR + 850
    tape("PAY RISE", xpr, spF + 250 + 470, 250, t_raise, rgb=TAPE_AMBER, rot=1.5, seed=31)
    tape("PAY RISE", xpr, spF + 250, 250, t_pay + 0.1, rgb=TAPE_AMBER, rot=-2.0, seed=32)
    add(Shelf(XR - 1750, XR + 1750, baseF, seed=4))
    F1 = baseF + 150 + 80
    add(Flash(XR, y_se - sse * 0.35, 1700, t_se + 0.2, a=0.2))
    add(Glow(XR, (F0 + F1) / 2, 4300, a=0.07))
    geo["F"] = (F0, F1)

    # E  THE CATCH (lines 9-10)
    t9, t10 = L(9), L(10)
    t_catch, t_prices, t_rise = W(9, "catch") - 0.05, W(9, "prices") - 0.05, W(9, "rise") - 0.05
    t_3, t_say = W(9, "three") - 0.05, W(9, "say") - 0.05
    t_40, t_buys, t_307 = W(10, "forty") - 0.05, W(10, "buys") - 0.05, W(10, "three") - 0.05
    E0 = F1 + 1150
    sc = 600
    y_c = E0 + cap_h(res, "deco", sc)
    n_head = len(film.items)
    lt("THE CATCH", XR, y_c, sc, t_catch, rgb=RED, land=True, hit=0.3)
    sp_ = 470
    y_p = y_c + 330 + cap_h(res, "deco", sp_)
    xp = XR - 900
    pr = lt("PRICES", xp, y_p, sp_, t_prices, rgb=CREAM, land=True)
    px0, py0, px1, py1 = pr.box(res)
    add(Rule([(px1 + 200, py1 + 20), (px1 + 200, py0 - 160)], t_rise, dur=0.3, rgb=RED, width=36))
    st_r = 500
    add(Sticker([(F.INFL_STICKER_TXT[0], 0.6), (F.INFL_STICKER_TXT[1], 0.27)], XR + 1120, (py0 + py1) / 2 - 40, st_r, t_3))
    y_inf = y_p + 330 + 200 * 0.75
    tape("INFLATION, ASSUMED", xp + 200, y_inf, 200, t_say, seed=41)
    head_items = film.items[n_head:]                               # THE CATCH .. INFLATION, ASSUMED
    jwE, jhE = 1100, 1750
    xj = [XR - 870, XR + 870]
    y_lab = y_inf + 200 * 0.75 + 420 + 200 * 0.75
    tape("AT " + str(F.TARGET_AGES[2]), xj[0], y_lab, 200, t10 + 0.05, seed=42)
    tape("IN TODAY'S MONEY", xj[1], y_lab, 200, t10 + 0.25, max_w=1650, seed=43)
    topE = y_lab + 200 * 0.75 + 200
    baseE = topE + jhE
    lvE = keyed([(-5.0, 1.0), (t_buys, 1.0), (t_buys + 1.0, F.REAL_FRAC)])
    jarE0, _ = jar_set(xj[0], baseE, jwE, jhE, full, seed=44)
    jarE1, _ = jar_set(xj[1], baseE, jwE, jhE, lambda t: (lvE(t), lvE(t)), seed=45)
    add(Shelf(XR - 1750, XR + 1750, baseE, seed=5))
    y_e1 = baseE + 150 + 220 + 80 + cap_h(res, "deco", 300)
    lt(F.GOAL_TXT, xj[0], y_e1, 300, t10 + 0.05, rgb=GOLD, gilt=True, max_w=1600)
    s307 = 420
    y_e2 = baseE + 150 + 220 + 80 + cap_h(res, "deco", s307)
    lt("≈ " + F.REAL_TXT, xj[1], y_e2, s307, t_307, rgb=GOLD, gilt=True, land=True, hit=0.35)
    E1 = y_e2 + 100
    add(Flash(XR, y_c - sc * 0.35, 1600, t_catch, a=0.16, rgb=RED))
    add(Flash(xj[1], baseE + 300, 1100, t_307, a=0.24))
    add(Glow(XR, (E0 + E1) / 2, 4400, a=0.07))
    geo["E"] = (E0, E1)

    # D  THE TWIST: the age-65 jar refills over its 40 years (lines 7-8)
    t7, t8 = L(7), L(8)
    t_twist, t_sixty5 = W(7, "twist") - 0.05, W(7, "sixty") - 0.05
    t_183 = W(7, "hundred") - 0.15
    t_growth, t_817 = W(8, "Growth") - 0.05, W(8, "eight") - 0.05
    D0 = E1 + 1150
    jwD, jhD = 1450, 3000
    jxD = XR - 900
    spD = D0 + TAP_UP
    topD = spD + 190
    baseD = topD + jhD
    tf0, tf1 = t7 + 0.3, W(7, "just")
    ages_ = F.ages

    def age_at(t):
        return F.START_AGE + 40.0 * ease_in_out(ramp(t, tf0, tf1 - tf0))

    def interp(series, age):
        i = min(len(ages_) - 2, max(0, int(age) - F.START_AGE))
        u = age - ages_[i]
        return series[i] + (series[i + 1] - series[i]) * u

    def lvD(t):
        a_ = age_at(t)
        return interp(F.bal65, a_) / F.GOAL, interp(F.dep65, a_) / F.GOAL

    vD = Valve([(-5.0, w65)])
    jarD, _ = jar_set(jxD, baseD, jwD, jhD, lvD, vD, spD, seed=50, glow=0.13)
    tape(f"BY {F.TARGET_AGES[2]}", jxD, jarD.y_of(0.5), 250, -5.0, rot=-1.5, seed=51)
    xlab = XR + 860
    sD = 360
    y_d1 = spD - 170                                               # $381 A MONTH, level with the tap
    lt(F.M65_TXT, xlab - 30, y_d1, sD, -5.0, rgb=GOLD, gilt=True, align="right")
    small("A MONTH", xlab + 60, y_d1, -5.0, size=230, rgb=CREAM, max_w=900, align="left")
    s_age = 560
    y_age = spD + 90 + cap_h(res, "deco", s_age)                    # AGE [25 -> 65], the replay's clock
    add(AgeDial(xlab + 330, y_age, s_age, age_at, tf0, tf1, rgb=CREAM))
    tape("AGE", xlab - 420, y_age - cap_h(res, "deco", s_age) / 2, 210, -5.0, seed=52)
    # GROWTH (green) beside the green layer, YOUR DEPOSITS (gold) beside the gold layer
    y_gr = jarD.y_of(0.62)
    y_gt = y_age + 230 + 230 * 0.75
    tape("GROWTH", xlab, y_gt, 230, t_growth, rgb=TAPE_GREEN, seed=53)
    s8 = 560
    y_817 = y_gt + 230 * 0.75 + 140 + cap_h(res, "deco", s8)
    lt(F.GROWTH_TXT, xlab, y_817, s8, t_817, rgb=GREEN, land=True, hit=0.35)
    add(Rule([(xlab - 900, y_817 - cap_h(res, "deco", s8) / 2), (jarD.x1 + 40, y_gr)], t_growth + 0.05, dur=0.3, rgb=GREEN,
             width=12))
    y_m = baseD - 60 - 170 * 0.3
    small(F.DEPOSITS_MATH_TXT, xlab, y_m, t_183 + 0.3, size=170, rgb=CREAM_M, max_w=1600)
    s183 = 560
    y_183 = y_m - cap_h(res, "tape", 170) - 130
    lt(F.PUT_IN_TXT, xlab, y_183, s183, t_183, rgb=GOLD, gilt=True, land=True, hit=0.35)
    y_dt = y_183 - cap_h(res, "deco", s183) - 140 - 230 * 0.75
    tape("YOUR DEPOSITS", xlab, y_dt, 230, t_183 - 0.25, rgb=TAPE_AMBER, seed=54)
    y_gl = jarD.y_of(F.DEPOSIT_FRAC / 2)
    add(Rule([(xlab - 900, y_183 - cap_h(res, "deco", s183) / 2), (jarD.x1 + 40, y_gl)], t_183, dur=0.3, rgb=GOLD, width=12))
    add(Shelf(XR - 1750, XR + 1750, baseD, seed=6))
    D1 = baseD + 150 + 80
    add(Flash(xlab, y_183 - s183 * 0.35, 1200, t_183, a=0.24))
    add(Flash(xlab, y_817 - s8 * 0.35, 1200, t_817, a=0.22, rgb=GREEN))
    add(Flash(jxD, jarD.goal_y, 1100, tf1, a=0.18))
    add(Glow(XR, (D0 + D1) / 2, 4400, a=0.07))
    geo["D"] = (D0, D1)
    assert y_gt - 230 * 0.75 > y_age + 100, (y_gt, y_age)
    assert y_817 < y_dt - 230 * 0.75 - 150, (y_817, y_dt)          # the two label blocks do not touch

    # ============================================================ camera: C -> D (whip right), up to E, up to F, -> A
    zD = blk(t7 + 0.2, XR, D0 - 150, D1 + 80, k=0.98, rot=0.3, light=(XR - 300, (topD + baseD) / 2), zmax=0.95, strength=0.28)
    blk(tf1 + 0.1, XR, D0 - 150, D1 + 80, k=0.99, rot=0.2, light=(XR, (topD + baseD) / 2 + 400), zmax=0.95, strength=0.3)
    blk(t_183 + 0.35, XR, D0 - 150, D1 + 80, k=1.0, rot=0.1, light=(XR + 200, baseD - 700), zmax=0.95, strength=0.34)
    blk(t_817 + 0.2, XR, D0 - 150, D1 + 80, k=1.01, rot=-0.1, light=(XR + 200, y_817 - 300), zmax=0.95, strength=0.34)
    blk(E(8) + 0.15, XR, D0 - 150, D1 + 80, k=1.015, rot=-0.2, light=(XR + 100, (topD + baseD) / 2), zmax=0.95, strength=0.32)
    veil(XL, C0, C1, t7 + 0.1)
    blk(t9 + 0.25, XR, E0 - 250, E1 + 80, k=0.99, rot=-0.3, light=(XR, (E0 + y_inf) / 2), zmax=0.95, strength=0.32)
    blk(t_3 + 0.2, XR, E0 - 250, E1 + 80, k=1.0, rot=-0.2, light=(XR + 300, y_p - 200), zmax=0.95, strength=0.36)
    blk(E(9) + 0.05, XR, E0 - 250, E1 + 80, k=1.005, rot=-0.15, light=(XR + 200, y_p), zmax=0.95, strength=0.36)
    blk(t10 + 0.35, XR, y_lab - 300, E1 + 80, k=0.98, rot=0.2, light=(XR, (topE + baseE) / 2), zmax=0.95, strength=0.3)
    blk(t_buys + 0.6, XR, y_lab - 300, E1 + 80, k=0.99, rot=0.25, light=(xj[1] - 200, (topE + baseE) / 2 + 300), zmax=0.95,
        strength=0.32)
    blk(E(10) + 0.1, XR, y_lab - 300, E1 + 80, k=1.0, rot=0.3, light=(XR + 300, baseE), zmax=0.95, strength=0.32)
    veil(XR, D0, D1, t9 + 0.05)
    for it in head_items:                                          # the header fades before the camera lands on the
        it.t_out = E(9) - 0.05                                     # jars (no veil edge across the jars' glow)
    blk(t11 + 0.2, XR, F0 - 150, F1 + 80, k=0.98, rot=-0.2, light=(XR, (F0 + F1) / 2), zmax=0.95, strength=0.28)
    blk(t_raise + 0.2, XR, F0 - 150, F1 + 80, k=0.99, rot=-0.1, light=(XR - 200, spF + 300), zmax=0.95, strength=0.32)
    blk(E(11) + 0.05, XR, F0 - 150, F1 + 80, k=1.0, rot=0.0, light=(XR - 200, spF + 300), zmax=0.95, strength=0.32)
    veil(XR, E0, E1, t11 + 0.05)

    # ============================================================ the loop: a level whip back to the frame-0 key
    t_back = L(12) + 0.1
    for v in veils:
        v.t_out = t_back - 0.25
    a_key(t_back + 0.75, k=1.012, rot=-0.25)
    a_key(dur - 0.45, k=1.003, rot=-0.3)
    a_key(dur, k=1.0, rot=-0.3)                                    # == the frame-0 key: the Short loops
    film.add(kit.CaptionBand(film))
    cue("boom", t_twist, 0.35)                                     # the re-hook: what the million is made of
    cue("shimmer", t_381 + 0.05, 0.18)
    cue("shimmer", tf1 - 0.1, 0.16)
    cue("riser", t11 - 0.9, 0.18, dur=0.8)
    film._zA = zA
    film._layout = geo
    film._timing_report = T.report()
    return film
