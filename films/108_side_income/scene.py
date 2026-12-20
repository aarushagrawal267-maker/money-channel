"""108 $500 A MONTH FROM A SIDE GIG: SPENT VS INVESTED FOR 10 YEARS.  Vertical Short (1080x1920) on this film's own
board, THE HONEY HOUSE WALL (make_board.py): the camera faces a wall of upright cedar boards charred black (yakisugi,
the crust cracked into small glossy scales) under a warm lamp. Pine hive frames hang on it from brass hooks, every one
full of dark, empty honeycomb. The film's one unit: ONE CELL = $500, one month of the side gig. One column of a frame
is one year. Your own $500s fill cells with IVORY wax caps; growth fills cells with glowing AMBER honey, to scale
(facts.GROW_CELLS: 0.38 of a cell in year 1, 10.76 cells in year 10), so the comb itself is the chart and growth that
arrives late is a staircase of amber climbing to the right. Words are stencil-painted on the boards in cream (headings,
figures), written in wax crayon (notes, years, arrows; RED crayon = spent / the catch), or stamped on kraft tags hung
on twine from nails. One photo print, pinned with a brass tack.

Remake of 043_side_income: every figure comes from facts.py (the old spec's grow() and asserts, plus checks of every
string shown); script.json fact_notes maps them line by line. Nothing was researched again. Figures appear whole on
their word (land=True) or as question marks until spoken (q_from): no frame shows a passing number. The only running
thing is the comb filling (each cell is a month, each column a year), which is the clock of the example.

    left column (x = XL, going down)                    right column (x = XR)
    A  HOOK (frame 0; lines 1, 12): $500/MONTH,          E  NO SHORTCUT: a crayon tally of 120 strokes (ten rows of
       SIDE GIG · 10 YEARS, two deep frames: SPENT          twelve) and a 10 YEARS arrow (line 11)
       (empty) $60,000 / INVESTED (full) ≈ $85,500,     D  the INVESTED frame builds year by year (lines 4-5):
       the tag 1 CELL = $500                               7%, ASSUMED, NOT GUARANTEED, ≈ $85,500; THE CATCH, YEAR 1
    B  THE GIG (line 2): photo, one big cell = $500         +$190 (left), YEAR 10 +$5,380, GROWTH +$25,500, YOURS
       A MONTH, the AFTER TAX tag                           $60,000 (right) (lines 6-10)
    C  SPENT (line 3): 120 cells fill and drain one
       month at a time; $60,000, $0 LEFT    ---- whip right ---->

Camera: A, down to B, down to C, whip right to D (pushes to year 1, whips up to year 10, pulls back), up to E, and a
whip back onto the frame-0 key of A (line 12): the last frame is the first frame, so the Short loops.

World units are 4K px at zoom 1; a vertical frame at zoom z shows 3840/z x 6827/z. Every block is framed between 7.5 %
and 64.5 % of the height (clear of the player's top icons, the disclaimer line at 68.7 % and the caption band), inside
the left 88 % and 5 % in from the left; kit.CaptionBand redraws the board below 70 %. Every time comes from the voice
(kit.Timing + audio/words.json).

Items written here: CharBoard (the char tile at full size), Veil (an old cluster sinks back into the wall), Glow /
Flash (lamp pools, glints), Sten (stencil-painted lettering; land=True for figures; q_from), Crayon (wax-crayon
writing that writes itself on), CrayonPath (crayon strokes: arrows, underlines, brackets), Tally (a crayon tally that
counts itself), KraftTag (a kraft tag on twine from a nail, swings in), Tack (brass tack), HiveFrame (a pine frame of
honeycomb: cached dark comb, live ivory and amber cells, pine bars, brass hooks), Disclaimer (the fixed line under
the picture).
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
from engine import (LOOKS, SAMPLING, Board, Cached, Film, Item, Print, clamp, ease_in_out,  # noqa: E402
                    ease_out_back, ease_out_cubic, paint, partial_path, ramp, text_width, tile_image)

# ------------------------------------------------------------------ the look
CREAM = (240, 230, 206)          # stencil paint: plain words, your money's figures
CREAM_M = (186, 174, 152)        # small print
AMBER = (247, 170, 46)           # honey: growth, the payoff
AMBER_T = (255, 196, 92)         # amber type (a touch lighter so it reads as paint, not glow)
IVORY = (240, 228, 196)          # wax caps: your own $500s
RED = (232, 78, 62)              # red crayon: spent, the catch
GRAPHITE = (150, 138, 124)       # grease pencil on the wall, unlit
KRAFT = (188, 150, 102)
KRAFT_D = (150, 114, 72)
TAG_INK = (44, 28, 16)
TAG_RED = (164, 36, 26)
PINE = (204, 166, 112)
PINE_L = (232, 204, 156)
PINE_D = (150, 112, 66)
BRASS = (196, 156, 72)
BG = (8, 6, 5)
DIM = (3, 2, 2)
WARM = (255, 214, 160)
SQ3 = math.sqrt(3.0)

XL, XR = -2600.0, 2600.0         # the two columns of the wall
CW = 3400                        # cluster width
FH = kit.FORMATS["short"]["fh"]
R_A, R_D = 52.0, 90.0            # cell radius: the two small hook frames, the big working frames
ROWS = 23.4                      # rows of comb in a deep frame: the tallest year (22.76 cells) + headroom


# ------------------------------------------------------------------ helpers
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


def hex_path(x, y, r):
    """A flat-topped hexagon (the cells of a comb in a frame stand in vertical columns)."""
    p = skia.Path()
    for k in range(6):
        a = math.radians(60 * k)
        (p.moveTo if k == 0 else p.lineTo)(x + r * math.cos(a), y + r * math.sin(a))
    p.close()
    return p


def wax_knockout(c, res, rect, k=1.0, seed=0):
    """Knock speckles out of what was drawn in the current layer (crayon on rough wood, worn stencil paint)."""
    wp = skia.Paint()
    wp.setBlendMode(skia.BlendMode.kDstOut)
    wp.setAlphaf(clamp(k))
    w = res.wear()
    ox = (seed * 137) % 400
    c.drawImageRect(w, skia.Rect.MakeXYWH(ox, 0, 520, 256), rect, SAMPLING, wp)


# ------------------------------------------------------------------ the board
class CharBoard(Board):
    """The charred boards: make_board.py's 2048 px tile drawn at full size (5120 world px per tile). It fills
    res.imgs['charwood.png'], which kit.CaptionBand and Veil then reuse."""

    def __init__(self):
        super().__init__("charwood.png", tile=5120)

    def draw(self, c, res, t):
        if "charwood.png" not in res.imgs:
            im = Image.open(res.prep / "charwood.png").convert("RGBA")
            side = int(min(2048, max(512, 2048 * res.scale / 0.28)))
            if im.size[0] > side:
                im = im.resize((side, side), Image.LANCZOS)
            arr = np.ascontiguousarray(np.asarray(im))
            res.imgs["charwood.png"] = skia.Image.fromarray(arr, colorType=skia.ColorType.kRGBA_8888_ColorType).withDefaultMipmaps()
        tile_image(c, res.imgs["charwood.png"], res.view, self.tile, clip=False)


class Veil(Item):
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

    def __init__(self, x, y, r, t, a=0.3, rgb=AMBER, dur=0.7):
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
class Sten(Item):
    """Stencil-painted lettering on the boards: flat paint with a little overspray and wear. Appears whole at t_in
    with a small pop (land=True: never a partial or passing number), is sprayed on left to right (spray = seconds),
    or rises in. q_from shows question marks for the digits until t_in. pulses=(t, ...) swell it. y is the baseline."""
    z = 60

    def __init__(self, text, x, y, size, t_in=-5.0, rgb=CREAM, align="center", track=0.0, max_w=None, spray=0.0,
                 land=False, hit=None, t_out=None, rot=0.0, pulses=(), alpha=1.0, q_from=None, font="sten", sound=None):
        super().__init__(t_in if q_from is None else q_from, t_out, None, bool(hit) or sound is not None)
        self.text, self.x, self.y, self.size, self.rgb, self.align = text, x, y, size, rgb, align
        self.track, self.max_w, self.spray, self.land, self.hit, self.rot = track, max_w, spray, land, hit, rot
        self.pulses, self.alpha, self.q_from, self.font, self.sound = tuple(pulses), alpha, q_from, font, sound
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

    def width(self, res, text=None):
        return text_width(res, text or self.text, self._size(res), self.font, self.track)

    def left(self, res, text=None):
        w = self.width(res, text)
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
        text, rgb, k, dy, clipw = self.text, self.rgb, 1.0, 0.0, None
        if self.q_from is not None and t < self.t_land:
            text = "".join("?" if ch.isdigit() else ch for ch in self.text)
            b = 0.5 + 0.5 * math.sin(t * 5.0)
            rgb = lerp(shade(self.rgb, 0.45), self.rgb, 0.15 + 0.25 * b)
            a *= ramp(t, self.q_from, 0.25) if self.q_from > 0 else 1.0
        elif self.land and self.t_land > 0:
            if t < self.t_land:
                return
            a *= ramp(t, self.t_land, 0.05)
            k = 1 + 0.10 * (1 - ease_out_cubic(ramp(t, self.t_land, 0.3)))
        elif self.t_land > 0 and self.spray > 0:
            u = ease_in_out(ramp(t, self.t_land, self.spray))
            if u <= 0:
                return
            clipw = u
        elif self.t_land > 0:
            u = ramp(t, self.t_land, 0.3)
            a *= u
            dy = (1 - ease_out_cubic(u)) * size * 0.12
        if a <= 0:
            return
        for tp in self.pulses:
            if tp <= t < tp + 0.8:
                k *= 1 + 0.08 * math.sin(math.pi * (t - tp) / 0.8)
        w = text_width(res, text, size, self.font, self.track)
        x0 = self.x - w / 2 if self.align == "center" else self.x - w if self.align == "right" else self.x
        ch = cap_h(res, self.font, size)
        y = self.y + dy
        c.save()
        if self.rot:
            c.rotate(self.rot, self.x, self.y)
        if k != 1.0:
            cx_, cy_ = x0 + w / 2, y - ch * 0.5
            c.translate(cx_, cy_); c.scale(k, k); c.translate(-cx_, -cy_)
        if clipw is not None:
            c.clipRect(skia.Rect.MakeLTRB(x0 - size * 0.2, y - size * 1.5, x0 - size * 0.2 + (w + size * 0.4) * clipw, y + size * 0.6))
        box = skia.Rect.MakeLTRB(x0 - size * 0.3, y - ch - size * 0.3, x0 + w + size * 0.3, y + size * 0.3)
        dtext(c, res, text, x0 + size * 0.015, y + size * 0.03, size, self.font, paint((0, 0, 0), 0.55 * a, blur=size * 0.03),
              self.track, "left")                                                    # paint sits in the char
        c.saveLayer(box, None)
        dtext(c, res, text, x0, y, size, self.font, paint(rgb, 0.22 * a, blur=size * 0.045), self.track, "left")  # overspray
        dtext(c, res, text, x0, y, size, self.font, paint(rgb, a), self.track, "left")
        wax_knockout(c, res, box, 0.55, seed=len(self.text))
        c.restore()
        c.restore()


class Crayon(Item):
    """Wax-crayon / grease-pencil writing on the boards (or on a frame): written on left to right over `write`
    seconds, or landing whole (land=True, for figures). y is the baseline."""
    z = 62

    def __init__(self, text, x, y, size, t_in=-5.0, rgb=AMBER_T, align="center", write=0.35, land=False, rot=0.0,
                 t_out=None, alpha=1.0, max_w=None, sound=True, pulses=(), track=0.0):
        super().__init__(t_in, t_out, None, sound)
        self.text, self.x, self.y, self.size, self.rgb, self.align = text, x, y, size, rgb, align
        self.write, self.land, self.rot, self.alpha, self.max_w, self.pulses, self.track = (write, land, rot, alpha, max_w,
                                                                                           tuple(pulses), track)

    def cues(self):
        if self.t_in <= 0:
            return []
        return [("marker", self.t_in, 0.22, {})] if not self.land else [("impact", self.t_in, 0.25, {})]

    def _size(self, res):
        return fit(res, self.text, self.max_w, "crayon", self.track, cap=self.size) if self.max_w else self.size

    def width(self, res):
        return text_width(res, self.text, self._size(res), "crayon", self.track)

    def left(self, res):
        w = self.width(res)
        return self.x - w / 2 if self.align == "center" else self.x - w if self.align == "right" else self.x

    def bounds(self, res):
        x0, s = self.left(res), self._size(res)
        return skia.Rect.MakeLTRB(x0 - 400, self.y - s * 1.3 - 400, x0 + self.width(res) + 400, self.y + s * 0.6 + 400)

    def draw(self, c, res, t):
        a = self.alpha * self.fade(t)
        if a <= 0:
            return
        size = self._size(res)
        k, clipu = 1.0, 1.0
        if self.t_in > 0:
            if self.land:
                if t < self.t_in:
                    return
                a *= ramp(t, self.t_in, 0.05)
                k = 1 + 0.10 * (1 - ease_out_cubic(ramp(t, self.t_in, 0.3)))
            else:
                clipu = ramp(t, self.t_in, self.write)
                if clipu <= 0:
                    return
        for tp in self.pulses:
            if tp <= t < tp + 0.8:
                k *= 1 + 0.08 * math.sin(math.pi * (t - tp) / 0.8)
        w = self.width(res)
        x0 = self.left(res)
        c.save()
        if self.rot:
            c.rotate(self.rot, self.x, self.y)
        if k != 1.0:
            cx_, cy_ = x0 + w / 2, self.y - size * 0.3
            c.translate(cx_, cy_); c.scale(k, k); c.translate(-cx_, -cy_)
        if clipu < 1:
            c.clipRect(skia.Rect.MakeLTRB(x0 - size * 0.3, self.y - size * 1.5, x0 - size * 0.1 + (w + size * 0.3) * clipu, self.y + size * 0.7))
        box = skia.Rect.MakeLTRB(x0 - size * 0.3, self.y - size * 1.2, x0 + w + size * 0.3, self.y + size * 0.5)
        dtext(c, res, self.text, x0 + size * 0.02, self.y + size * 0.035, size, "crayon",
              paint((0, 0, 0), 0.6 * a, blur=size * 0.03), self.track, "left")
        c.saveLayer(box, None)
        dtext(c, res, self.text, x0, self.y, size, "crayon", paint(self.rgb, a), self.track, "left")
        wax_knockout(c, res, box, 0.8, seed=len(self.text) + 3)
        c.restore()
        c.restore()


class CrayonPath(Item):
    """Crayon strokes (a list of point lists) drawn on in order over `dur`; arrow=True puts a head on the last one."""
    z = 61

    def __init__(self, strokes, t_in, rgb=AMBER_T, width=26, dur=0.35, arrow=False, t_out=None, alpha=1.0, sound=True,
                 curve=False):
        super().__init__(t_in, t_out, None, sound)
        self.rgb, self.width, self.dur, self.arrow, self.alpha = rgb, width, dur, arrow, alpha
        self.paths = []
        for pts in strokes:
            p = skia.Path()
            p.moveTo(*pts[0])
            if curve and len(pts) == 3:
                p.quadTo(pts[1][0], pts[1][1], pts[2][0], pts[2][1])
            else:
                for q in pts[1:]:
                    p.lineTo(*q)
            self.paths.append(p)
        self.end = strokes[-1][-1]
        self.prev = strokes[-1][-2]
        xs = [q[0] for s in strokes for q in s]
        ys = [q[1] for s in strokes for q in s]
        self.rect = skia.Rect.MakeLTRB(min(xs) - 300, min(ys) - 300, max(xs) + 300, max(ys) + 300)

    def cues(self):
        return [("pencil", self.t_in, 0.25, {"dur": max(0.3, self.dur)})] if self.t_in > 0 else []

    def bounds(self, res):
        return self.rect

    def draw(self, c, res, t):
        a = self.alpha * self.fade(t)
        u = ramp(t, self.t_in, self.dur) if self.t_in > 0 else 1.0
        if a <= 0 or u <= 0:
            return
        n = len(self.paths)
        c.saveLayer(self.rect, None)
        for i, p in enumerate(self.paths):
            ui = clamp(u * n - i)
            if ui <= 0:
                break
            pp = partial_path(p, ui)
            c.save(); c.translate(self.width * 0.15, self.width * 0.25)
            c.drawPath(pp, paint((0, 0, 0), 0.5 * a, stroke=self.width, blur=self.width * 0.4))
            c.restore()
            c.drawPath(pp, paint(self.rgb, a, stroke=self.width))
            c.save(); c.translate(self.width * 0.22, -self.width * 0.18)
            c.drawPath(pp, paint(lighten(self.rgb, 0.15), 0.35 * a, stroke=self.width * 0.45))
            c.restore()
        if self.arrow and u >= 0.85:
            ex, ey = self.end
            px, py = self.prev
            ang = math.atan2(ey - py, ex - px)
            L = self.width * 3.2
            for s in (-1, 1):
                hx, hy = ex - L * math.cos(ang + s * 0.55), ey - L * math.sin(ang + s * 0.55)
                c.drawLine(ex, ey, hx, hy, paint(self.rgb, a * ramp(u, 0.85, 0.15), stroke=self.width))
        wax_knockout(c, res, self.rect, 0.6, seed=7)
        c.restore()


class Tally(Item):
    """A crayon tally that counts itself: rows of `per_row` strokes in fives (four upright, the fifth across),
    stroke n appearing at t_in + dur * n / count."""
    z = 61

    def __init__(self, x0, y0, rows, per_row, t_in, dur, h=200, pitch=80, gap=70, row_pitch=260, rgb=CREAM, width=22,
                 seed=5):
        super().__init__(t_in, None, None, True)
        self.rgb, self.width, self.dur = rgb, width, dur
        rng = np.random.default_rng(seed)
        self.strokes = []
        for r in range(rows):
            y = y0 + r * row_pitch
            x = x0
            group = []
            for k in range(per_row):
                if k % 5 == 4:
                    gx0 = group[0][0][0] - pitch * 0.35
                    gx1 = group[-1][0][0] + pitch * 0.35
                    self.strokes.append(((gx0, y - h * 0.25 + rng.uniform(-15, 15)), (gx1, y - h * 0.72 + rng.uniform(-15, 15))))
                    x += gap
                    group = []
                else:
                    jx = rng.uniform(-8, 8)
                    s = ((x + jx, y + rng.uniform(-10, 10)), (x + jx + rng.uniform(-14, 14), y - h + rng.uniform(-12, 12)))
                    self.strokes.append(s)
                    group.append(s)
                    x += pitch
        self.n = len(self.strokes)
        xs = [p[0] for s in self.strokes for p in s]
        ys = [p[1] for s in self.strokes for p in s]
        self.rect = skia.Rect.MakeLTRB(min(xs) - 200, min(ys) - 200, max(xs) + 200, max(ys) + 200)
        self.width_ = max(xs) - min(xs)

    def cues(self):
        return [("ticks", self.t_in, 0.35, {}), ("pencil", self.t_in, 0.2, {"dur": self.dur})]

    def bounds(self, res):
        return self.rect

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        c.saveLayer(self.rect, None)
        for i, (p0, p1) in enumerate(self.strokes):
            ti = self.t_in + self.dur * i / self.n
            u = ramp(t, ti, 0.06)
            if u <= 0:
                break
            x1 = p0[0] + (p1[0] - p0[0]) * u
            y1 = p0[1] + (p1[1] - p0[1]) * u
            c.drawLine(p0[0] + 5, p0[1] + 8, x1 + 5, y1 + 8, paint((0, 0, 0), 0.5, stroke=self.width, blur=6))
            c.drawLine(p0[0], p0[1], x1, y1, paint(self.rgb, 0.95, stroke=self.width))
        wax_knockout(c, res, self.rect, 0.7, seed=11)
        c.restore()


# ------------------------------------------------------------------ tags, tacks
class KraftTag(Item):
    """A kraft shipping tag on twine, hung from a nail: (x, y) = the nail; the tag's hole end hangs `drop` below it.
    lines = [(text, size, font, rgb), ...] centred on the tag. It swings in at t_in and settles."""
    z = 55

    def __init__(self, lines, x, y, w, h, t_in=-5.0, drop=220, rot=0.0, seed=0, swing=12.0, sound=True, t_out=None):
        super().__init__(t_in, t_out, None, sound)
        self.lines, self.x, self.y, self.w, self.h, self.drop, self.rot, self.swing = lines, x, y, w, h, drop, rot, swing
        rng = np.random.default_rng(seed)
        self.fibers = [(rng.uniform(-0.48, 0.48) * w, rng.uniform(0.05, 0.95) * h, rng.uniform(40, 160), rng.uniform(-0.5, 0.5))
                       for _ in range(int(w * h / 9000))]

    def cues(self):
        return [("slide", self.t_in, 0.35, {})] if self.t_in > 0 else []

    def bounds(self, res):
        r = max(self.w, self.h + self.drop) + 300
        return skia.Rect.MakeLTRB(self.x - r, self.y - 200, self.x + r, self.y + self.drop + self.h + r)

    def angle(self, t):
        if self.t_in <= 0:
            return self.rot
        u = max(0.0, t - self.t_in)
        return self.rot + self.swing * math.exp(-3.2 * u) * math.cos(9.0 * u)

    def draw(self, c, res, t):
        a = self.fade(t) * (ramp(t, self.t_in, 0.12) if self.t_in > 0 else 1.0)
        if a <= 0:
            return
        w, h, d = self.w, self.h, self.drop
        c.save()
        c.rotate(self.angle(t), self.x, self.y)
        top = self.y + d
        cut = min(w, h) * 0.22 if min(w, h) < 700 else 150
        body = skia.Path()
        body.moveTo(self.x - w / 2 + cut, top); body.lineTo(self.x + w / 2 - cut, top)
        body.lineTo(self.x + w / 2, top + cut); body.lineTo(self.x + w / 2, top + h)
        body.lineTo(self.x - w / 2, top + h); body.lineTo(self.x - w / 2, top + cut); body.close()
        c.save(); c.translate(26, 40)
        c.drawPath(body, paint((0, 0, 0), 0.55 * a, blur=40))
        c.restore()
        g = skia.GradientShader.MakeLinear([skia.Point(self.x - w / 2, top), skia.Point(self.x + w / 2, top + h)],
                                           [col(lighten(KRAFT, 0.08)), col(KRAFT), col(shade(KRAFT, 0.86))], [0.0, 0.5, 1.0])
        bp = skia.Paint(AntiAlias=True); bp.setShader(g); bp.setAlphaf(a)
        c.drawPath(body, bp)
        c.save(); c.clipPath(body, skia.ClipOp.kIntersect, True)
        for fx, fy, fl, fa in self.fibers:
            x0, y0 = self.x + fx, top + fy
            c.drawLine(x0, y0, x0 + fl * math.cos(fa), y0 + fl * math.sin(fa), paint(KRAFT_D, 0.22 * a, stroke=3))
        c.restore()
        c.drawPath(body, paint(shade(KRAFT, 0.7), 0.6 * a, stroke=4))
        # reinforcement ring and hole, twine up to the nail
        hy = top + cut * 0.95
        rr = min(w, h) * 0.085 if min(w, h) < 700 else 55
        c.drawCircle(self.x, hy, rr * 1.9, paint(lighten(KRAFT, 0.18), a))
        c.drawCircle(self.x, hy, rr * 1.9, paint(shade(KRAFT, 0.75), 0.5 * a, stroke=3))
        c.drawCircle(self.x, hy, rr, paint((14, 11, 9), a))
        tw = paint((214, 196, 160), a, stroke=9)
        c.drawLine(self.x - rr * 0.6, hy, self.x - 8, self.y + 8, tw)
        c.drawLine(self.x + rr * 0.6, hy, self.x + 8, self.y + 8, tw)
        c.drawCircle(self.x, self.y, 26, paint((60, 58, 56), a))
        c.drawCircle(self.x - 7, self.y - 7, 9, paint((170, 166, 160), 0.8 * a))
        # the lines of text
        LS = 1.12
        total = sum(s * LS for _, s, _, _ in self.lines)
        y = hy + rr * 1.9 + (top + h - (hy + rr * 1.9) - total) / 2
        for text, size, font, rgb in self.lines:
            size_ = fit(res, text, w * 0.86, font, 0.02, cap=size)
            y += size * LS * 0.5 + cap_h(res, font, size_) * 0.5
            dtext(c, res, text, self.x, y, size_, font, paint(rgb, 0.92 * a), 0.02, "center")
            y += size * LS * 0.5 - cap_h(res, font, size_) * 0.5
        c.restore()


class Tack(Item):
    """A brass tack."""
    z = 66

    def __init__(self, x, y, r=34, t_in=-5.0):
        super().__init__(t_in, None, None, False)
        self.x, self.y, self.r = x, y, r

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 200, self.y - 200, self.x + 200, self.y + 200)

    def draw(self, c, res, t):
        a = ramp(t, self.t_in + 0.25, 0.1) if self.t_in > 0 else 1.0
        if a <= 0:
            return
        r = self.r
        c.drawCircle(self.x + r * 0.35, self.y + r * 0.5, r, paint((0, 0, 0), 0.55 * a, blur=r * 0.4))
        g = skia.GradientShader.MakeRadial(skia.Point(self.x - r * 0.35, self.y - r * 0.35), r * 1.4,
                                           [col(lighten(BRASS, 0.45)), col(BRASS), col(shade(BRASS, 0.55))], [0.0, 0.5, 1.0])
        p = skia.Paint(AntiAlias=True); p.setShader(g); p.setAlphaf(a)
        c.drawCircle(self.x, self.y, r, p)


# ------------------------------------------------------------------ the comb
class HiveFrame(Cached, Item):
    """A pine hive frame on the wall, full of dark empty honeycomb. `cols` columns of flat-topped cells (cell radius
    R), the even ones half a cell higher, as comb grows. fill(t) -> [(i, j, kind, frac, alpha), ...] lights cells:
    kind 'i' = an ivory wax cap (your $500), 'a' = amber honey (growth), frac = how full (amber rises from the bottom;
    a cap pops in). pulses_i / pulses_a = times the ivory / amber cells swell and glow. The empty comb is drawn once
    (Cached); the lit cells and the wood are drawn live."""
    z = 30
    cache_res = 2.2

    def __init__(self, cx, top, R, rows=ROWS, cols=10, fill=None, pulses_i=(), pulses_a=(), seed=0, glow=1.0, stagger=True):
        Item.__init__(self, -5.0, None, None, False)
        self.stagger = stagger
        self.R, self.H, self.cols, self.rows = R, SQ3 * R, cols, rows
        self.iw = (1.5 * (cols - 1) + 2) * R
        self.ih = rows * self.H
        self.sb, self.tb, self.bb, self.ear = 0.7 * R, 1.25 * R, 0.8 * R, 1.2 * R
        self.cx, self.top = cx, top
        self.ix0, self.ix1 = cx - self.iw / 2, cx + self.iw / 2
        self.iy0 = top + self.tb
        self.iy1 = self.iy0 + self.ih
        self.x0, self.x1 = self.ix0 - self.sb, self.ix1 + self.sb
        self.bottom = self.iy1 + self.bb
        self.fill = fill or (lambda t: [])
        self.pulses_i, self.pulses_a, self.glow = tuple(pulses_i), tuple(pulses_a), glow
        rng = np.random.default_rng(seed)
        self.grain = []
        for (bx0, by0, bx1, by1, horiz) in self.bars():
            n = 5 if horiz else 4
            for k in range(n):
                if horiz:
                    yy = by0 + (by1 - by0) * (0.15 + 0.7 * k / max(1, n - 1)) + rng.uniform(-3, 3)
                    pts = [(bx0 + (bx1 - bx0) * q / 30, yy + 2.5 * math.sin(q * 0.7 + k) + rng.uniform(-1, 1)) for q in range(31)]
                else:
                    xx = bx0 + (bx1 - bx0) * (0.2 + 0.6 * k / max(1, n - 1)) + rng.uniform(-3, 3)
                    pts = [(xx + 2.5 * math.sin(q * 0.6 + k) + rng.uniform(-1, 1), by0 + (by1 - by0) * q / 40) for q in range(41)]
                p = skia.Path(); p.moveTo(*pts[0])
                for q in pts[1:]:
                    p.lineTo(*q)
                self.grain.append((p, rng.uniform(0.12, 0.3), rng.uniform(1.5, 4)))

    # geometry
    def bars(self):
        """(x0, y0, x1, y1, horizontal) of the top bar (with its ears), side bars and bottom bar."""
        return [(self.x0 - self.ear, self.top, self.x1 + self.ear, self.iy0, True),
                (self.x0, self.iy0, self.ix0, self.iy1, False),
                (self.ix1, self.iy0, self.x1, self.iy1, False),
                (self.x0, self.iy1, self.x1, self.bottom, True)]

    def cell_xy(self, i, j):
        x = self.ix0 + self.R + 1.5 * self.R * i
        y = self.iy1 - 0.12 * self.H - (j + 0.5) * self.H - (0.5 * self.H if (i % 2 == 0 and self.stagger) else 0.0)
        return x, y

    def col_x(self, i):
        return self.cell_xy(i, 0)[0]

    def level_y(self, i, cells):
        """y of the top of `cells` cells stacked in column i."""
        return self.cell_xy(i, 0)[1] + 0.5 * self.H - cells * self.H

    def rect(self):
        return skia.Rect.MakeLTRB(self.ix0, self.iy0, self.ix1, self.iy1)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - self.ear - 300, self.top - 300, self.x1 + self.ear + 400, self.bottom + 500)

    # drawing
    def _comb(self, cc, res):
        R, H = self.R, self.H
        cc.drawRect(self.rect(), paint((24, 15, 9)))
        n_rows = int(self.rows) + 2
        for i in range(self.cols):
            for j in range(-1, n_rows):
                x, y = self.cell_xy(i, j)
                if y + H < self.iy0 or y - H > self.iy1:
                    continue
                draw_empty(cc, x, y, R)

    def _wood(self, c, a):
        R = self.R
        for (bx0, by0, bx1, by1, horiz) in self.bars():
            r = skia.Rect.MakeLTRB(bx0, by0, bx1, by1)
            if horiz:
                g = skia.GradientShader.MakeLinear([skia.Point(0, by0), skia.Point(0, by1)],
                                                   [col(PINE_L), col(PINE), col(PINE_D)], [0.0, 0.35, 1.0])
            else:
                g = skia.GradientShader.MakeLinear([skia.Point(bx0, 0), skia.Point(bx1, 0)],
                                                   [col(PINE_L), col(PINE), col(PINE_D)], [0.0, 0.35, 1.0])
            p = skia.Paint(AntiAlias=True); p.setShader(g); p.setAlphaf(a)
            c.drawRect(r, p)
        c.save()
        for (bx0, by0, bx1, by1, horiz) in self.bars():
            c.save(); c.clipRect(skia.Rect.MakeLTRB(bx0, by0, bx1, by1))
            for p, ga, gw in self.grain:
                c.drawPath(p, paint(PINE_D, ga * a, stroke=gw * R / 90))
            c.restore()
        c.restore()
        for (bx0, by0, bx1, by1, horiz) in self.bars():
            c.drawRect(skia.Rect.MakeLTRB(bx0, by0, bx1, by1), paint(shade(PINE_D, 0.6), 0.55 * a, stroke=0.04 * R))
        for x in (self.x0 + self.sb / 2, self.x1 - self.sb / 2):                    # nails
            for y in (self.top + self.tb * 0.5, self.bottom - self.bb * 0.5):
                c.drawCircle(x, y, 0.07 * R, paint((70, 62, 54), a))
        for x in (self.x0 - self.ear * 0.5, self.x1 + self.ear * 0.5):              # brass hooks under the ears
            hook = skia.Path()
            hook.moveTo(x - 0.25 * R, self.top + 0.15 * R)
            hook.lineTo(x - 0.25 * R, self.iy0 + 0.35 * R)
            hook.lineTo(x + 0.3 * R, self.iy0 + 0.35 * R)
            c.save(); c.translate(0.12 * R, 0.2 * R)
            c.drawPath(hook, paint((0, 0, 0), 0.5 * a, stroke=0.22 * R, blur=0.1 * R))
            c.restore()
            c.drawPath(hook, paint(BRASS, a, stroke=0.18 * R))
            c.drawPath(hook, paint(lighten(BRASS, 0.4), 0.5 * a, stroke=0.06 * R))

    def _pulse(self, ts, t):
        k = 0.0
        for tp in ts:
            if tp <= t < tp + 0.9:
                k = max(k, math.sin(math.pi * (t - tp) / 0.9))
        return k

    def draw(self, c, res, t):
        R, H = self.R, self.H
        c.drawRect(skia.Rect.MakeLTRB(self.x0 + 0.3 * R, self.top + 0.5 * R, self.x1 + 0.45 * R, self.bottom + 0.6 * R),
                   paint((0, 0, 0), 0.6, blur=0.9 * R))
        self.cached_draw(c, res, self.rect(), self._comb)
        cells = self.fill(t)
        pi, pa = self._pulse(self.pulses_i, t), self._pulse(self.pulses_a, t)
        c.save(); c.clipRect(self.rect(), skia.ClipOp.kIntersect, True)
        # glow of the honey on the comb around it
        for (i, j, kind, frac, alpha) in cells:
            if kind == "a" and frac > 0:
                x, y = self.cell_xy(i, j)
                A = (0.20 + 0.25 * pa) * alpha * min(1.0, 0.3 + frac) * self.glow
                g = skia.GradientShader.MakeRadial(skia.Point(x, y), 1.9 * R, [col(AMBER, A), col(AMBER, 0)], [0.0, 1.0])
                gp = skia.Paint(AntiAlias=True); gp.setShader(g); gp.setBlendMode(skia.BlendMode.kScreen)
                c.drawCircle(x, y, 1.9 * R, gp)
        for (i, j, kind, frac, alpha) in cells:
            if frac <= 0 or alpha <= 0:
                continue
            x, y = self.cell_xy(i, j)
            if kind == "i":
                self._ivory(c, x, y, frac, alpha, pi)
            else:
                self._amber(c, x, y, frac, alpha, pa)
        c.restore()
        self._wood(c, 1.0)

    def _ivory(self, c, x, y, frac, alpha, pulse):
        draw_ivory(c, x, y, self.R, frac, alpha, pulse)

    def _amber(self, c, x, y, frac, alpha, pulse):
        draw_amber(c, x, y, self.R, frac, alpha, pulse)


def draw_empty(c, x, y, R):
    """One empty cell of dark comb: a dark well with a wax wall, its upper-left rim catching the lamp."""
    H = SQ3 * R
    g = skia.GradientShader.MakeLinear([skia.Point(x, y - 0.8 * H / 2), skia.Point(x, y + 0.8 * H / 2)],
                                       [col((12, 8, 5)), col((22, 14, 8)), col((52, 35, 19))], [0.0, 0.55, 1.0])
    p = skia.Paint(AntiAlias=True); p.setShader(g)
    c.drawPath(hex_path(x, y, 0.9 * R), p)
    c.drawPath(hex_path(x, y, R), paint((104, 74, 42), 0.95, stroke=0.14 * R))
    hp = skia.Path()
    for k in (3, 4, 5):
        a0 = math.radians(60 * k)
        pt = (x + 0.95 * R * math.cos(a0), y + 0.95 * R * math.sin(a0))
        (hp.moveTo if k == 3 else hp.lineTo)(*pt)
    c.drawPath(hp, paint((168, 128, 80), 0.55, stroke=0.05 * R))


def draw_ivory(c, x, y, R, frac, alpha, pulse=0.0):
    """A cell capped with ivory wax (your own $500); frac < 1 = the cap popping in."""
    k = 0.55 + 0.45 * ease_out_back(clamp(frac), 1.6) if frac < 1 else 1.0
    rr = 0.84 * R * k * (1 + 0.05 * pulse)
    hi = lighten(IVORY, 0.55 + 0.3 * pulse)
    g = skia.GradientShader.MakeRadial(skia.Point(x - 0.22 * R, y - 0.28 * R), 1.2 * R,
                                       [col(hi), col(lighten(IVORY, 0.15 * pulse)), col(shade(IVORY, 0.78))], [0.0, 0.5, 1.0])
    p = skia.Paint(AntiAlias=True); p.setShader(g); p.setAlphaf(alpha * clamp(frac * 3))
    c.drawPath(hex_path(x, y, rr), p)
    c.drawPath(hex_path(x, y, rr), paint(shade(IVORY, 0.62), 0.55 * alpha, stroke=0.05 * R))
    if pulse > 0:
        c.drawPath(hex_path(x, y, rr), paint(lighten(IVORY, 0.6), 0.5 * pulse * alpha, stroke=0.08 * R, blur=0.12 * R))


def draw_amber(c, x, y, R, frac, alpha, pulse=0.0):
    """A cell of amber honey (growth), filled from the bottom to `frac`."""
    rr = 0.84 * R
    hh = SQ3 * rr
    p = hex_path(x, y, rr)
    ybot = y + hh / 2
    ys = ybot - clamp(frac) * hh
    c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True)
    g = skia.GradientShader.MakeLinear([skia.Point(x, y - hh / 2), skia.Point(x, ybot)],
                                       [col(lighten(AMBER, 0.45 + 0.3 * pulse)), col(lighten(AMBER, 0.12 * pulse)),
                                        col(shade(AMBER, 0.62))], [0.0, 0.45, 1.0])
    hp = skia.Paint(AntiAlias=True); hp.setShader(g); hp.setAlphaf(alpha)
    c.drawRect(skia.Rect.MakeLTRB(x - rr, ys, x + rr, ybot + 2), hp)
    if frac < 0.98:
        c.drawLine(x - rr, ys, x + rr, ys, paint(lighten(AMBER, 0.6), 0.8 * alpha, stroke=0.06 * R))
    if frac > 0.45:
        c.drawOval(skia.Rect.MakeXYWH(x - 0.5 * R, max(ys, y - 0.62 * R), 0.42 * R, 0.22 * R), paint((255, 250, 230), 0.5 * alpha))
    c.restore()
    c.drawPath(p, paint(shade(AMBER, 0.55), 0.5 * alpha, stroke=0.05 * R))


class CombPiece(Item):
    """A loose piece of comb pinned to the wall: a centre cell, the ring around it and two more, dark and empty;
    the centre cell is capped with ivory wax at t_fill (ONE CELL = $500)."""
    z = 30

    def __init__(self, x, y, R, t_fill, seed=0):
        super().__init__(-5.0, None, None, True)
        self.x, self.y, self.R, self.t_fill = x, y, R, t_fill
        H = SQ3 * R
        self.cells = [(0, 0), (0, -H), (0, H), (1.5 * R, -H / 2), (1.5 * R, H / 2), (-1.5 * R, -H / 2), (-1.5 * R, H / 2),
                      (1.5 * R, -1.5 * H), (-1.5 * R, 1.5 * H)]

    def cues(self):
        return [("pop", self.t_fill, 0.5, {})]

    def bounds(self, res):
        r = 4 * self.R
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def draw(self, c, res, t):
        R = self.R
        sh = skia.Path()
        for dx, dy in self.cells:
            sh.addPath(hex_path(self.x + dx, self.y + dy, 1.07 * R))
        c.save(); c.translate(0.25 * R, 0.35 * R)
        c.drawPath(sh, paint((0, 0, 0), 0.65, blur=0.35 * R))
        c.restore()
        c.drawPath(sh, paint((36, 24, 13)))
        for dx, dy in self.cells:
            draw_empty(c, self.x + dx, self.y + dy, R)
        if t >= self.t_fill:
            u = clamp((t - self.t_fill) / 0.35)
            p = max(0.0, math.sin(math.pi * clamp((t - self.t_fill) / 0.9)))
            draw_ivory(c, self.x, self.y, R, u, 1.0, 0.6 * p)


def column_cells(dep, gro):
    """Cells of one column: `dep` ivory cells (the last one popping in by its fraction) under `gro` amber cells (the
    last one partly filled). Returns [(j, kind, frac)]."""
    out = []
    for j in range(int(math.ceil(dep - 1e-9))):
        out.append((j, "i", clamp(dep - j)))
    if dep >= 12 - 1e-9:
        for m in range(int(math.ceil(gro - 1e-9))):
            out.append((12 + m, "a", clamp(gro - m)))
    return out


class Disclaimer(Item):
    """The assumption and the not-advice line, fixed to the frame just above the caption band, all film long."""
    z = 97

    def __init__(self, text, frac_y=0.687, size_frac=0.0182):
        super().__init__(-5.0, None, None, False)
        self.text, self.fy, self.fs = text, frac_y, size_frac

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, H = size.width(), size.height()
        c.save(); c.resetMatrix()
        fs = min(H * self.fs, fit(res, self.text, 0.80 * W, "tag", 0.03))
        x, y = 0.465 * W, H * self.fy
        dtext(c, res, self.text, x + fs * 0.04, y + fs * 0.06, fs, "tag", paint((0, 0, 0), 0.8, blur=fs * 0.12), 0.03)
        dtext(c, res, self.text, x, y, fs, "tag", paint(CREAM, 0.86), 0.03)
        c.restore()


# ------------------------------------------------------------------ the film
def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    BOARD.make()                                                   # assets/prep/charwood.png (once)
    look = dict(LOOKS["night"], board="charwood.png", bg=BG, grade=(1.04, 1.0, 0.95), dim=DIM, glow=0.26, vignette=0.62,
                grain=0.022, curve=0.22)
    film = Film(dur, fps=30, look=look)
    cb = CharBoard()
    film.items[film.items.index(film.board)] = cb
    film.board = cb
    kit.use_look("wall")
    kit._cur.update(ink=CREAM, mute=CREAM_M, accent=AMBER, good=AMBER, bad=RED, dim=DIM)
    film.fade_in, film.fade_out = 0.0, 0.0                         # the last frame IS the first frame: no dip to black
    film.room_tone = [[0, dur]]
    add, cue = film.add, film.cue
    cam = Cam(film, "short")
    res = doc.res()
    SAFE_W = cam.F["safe_w"]
    veils = []
    geo = {}
    TOP_F, BOT_F = 0.075, 0.645          # a framed block sits between 7.5 % (clear of the player's top icons) and
                                         # 64.5 % of the height (clear of the disclaimer line and the caption band)

    def blk(t, x, y0, y1, k=1.0, rot=0.0, strength=0.3, light=None, w=CW + 200, zmax=0.95, radius=None, ax=None):
        """Frame the block y0..y1 (width w, centred on x) between TOP_F and BOT_F of the frame height and inside the
        left 88 % (zoom capped at zmax, times k)."""
        z = min(zmax, cam.fit(w, y1 - y0, 0.95), (BOT_F - TOP_F) * FH / (y1 - y0)) * k
        cy = (y0 + y1) / 2
        cam(t, x, cy, z, rot, radius=radius or 0.45 * FH / z, strength=strength, light=light or (x, cy),
            at=(TOP_F + BOT_F) / 2, ax=SAFE_W / 2 if ax is None else ax)
        return z

    def span(t, x0, x1, yc=None, at=0.36, rot=0.0, light=None, strength=0.42, left=0.07, right=0.86, top=None):
        """Camera key that puts world x0..x1 between `left` and `right` of the frame width, and yc at `at` of its
        height (or world y `top` at the frame's top edge)."""
        z = (right - left) * kit.FW / (x1 - x0)
        cx = x0 + (0.5 - left) * kit.FW / z
        cy = top + 0.5 * FH / z if top is not None else yc + (0.5 - at) * FH / z
        yc = cy if yc is None else yc
        film.cam(t, cx, cy, z, rot)
        lx, ly = light or ((x0 + x1) / 2, yc)
        film.focus(t, lx, ly, 0.45 * FH / z, strength)
        return z

    def st(text, x, y, size, t=-5.0, rgb=CREAM, **k):
        return add(Sten(text, x, y, size, t, rgb=rgb, **k))

    def cr(text, x, y, size, t=-5.0, rgb=AMBER_T, **k):
        return add(Crayon(text, x, y, size, t, rgb=rgb, **k))

    def veil(x, y0, y1, t_in, w=2500, xr=None):
        x0, x1 = xr if xr else (x - w, x + w)
        v = add(Veil(film, x0, y0 - 500, x1, y1 + 500, t_in))
        veils.append(v)
        return v

    G = F.GROW_CELLS
    full = [column_cells(F.DEP_CELLS, G[i]) for i in range(F.YEARS)]

    def full_fill(t):
        return [(i, j, kind, frac, 1.0) for i in range(F.YEARS) for (j, kind, frac) in full[i]]

    # ============================================================ A  HOOK (frame 0): lines 1, 12
    A0 = -2700
    t_spent, t_80a = W(1, "spent") - 0.05, W(1, "eighty") - 0.05
    t_500b = W(12, "five") - 0.05
    h1 = f"{F.MONTHLY_TXT}/MONTH"
    sh = min(640, fit(res, h1, 3300, "sten", 0.0))
    y_h1 = A0 + cap_h(res, "sten", sh)
    st(h1, XL, y_h1, sh, -5.0, pulses=(t_500b,))
    s_sub = 300
    y_sub = y_h1 + 170 + cap_h(res, "crayon", s_sub)
    cr(f"SIDE GIG · {F.YEARS_TXT}", XL, y_sub, s_sub, -5.0, rgb=AMBER_T)
    xa_l, xa_r = XL - 860, XL + 860
    s_lab = 290
    y_lab = y_sub + 230 + cap_h(res, "crayon", s_lab)
    cr("SPENT", xa_l, y_lab, s_lab, -5.0, rgb=RED, pulses=(t_spent,))
    cr("INVESTED", xa_r, y_lab, s_lab, -5.0, rgb=AMBER_T, pulses=(t_80a,))
    top_a = y_lab + 190
    frA_l = add(HiveFrame(xa_l, top_a, R_A, seed=1))
    frA_r = add(HiveFrame(xa_r, top_a, R_A, fill=full_fill, pulses_a=(t_80a, W(12, "become") - 0.1), seed=2))
    tagA = add(KraftTag([("1 CELL", 150, "tagb", TAG_INK), (f"= {F.MONTHLY_TXT}", 150, "tagb", TAG_INK)],
                        XL, top_a + 260, 560, 520, -5.0, drop=210, rot=-3.0, seed=3))
    s_num = min(470, fit(res, F.FV_TXT, 1340, "sten", 0.0))
    y_num = frA_l.bottom + 190 + cap_h(res, "sten", s_num)
    st(F.PUT_IN_TXT, xa_l - 60, y_num, s_num, -5.0, rgb=CREAM)
    numA = st(F.FV_TXT, xa_r + 150, y_num, s_num, -5.0, rgb=AMBER_T, pulses=(t_80a,))
    nx0, _, _, _ = numA.box(res)
    st("≈", nx0 - 45, y_num - cap_h(res, "sten", s_num) * 0.22, s_num * 0.5, -5.0, rgb=AMBER_T, align="right", font="tagb")
    lx1 = xa_l - 60 + text_width(res, F.PUT_IN_TXT, s_num, "sten") / 2
    assert nx0 - 45 - text_width(res, "≈", s_num * 0.5, "tagb") - lx1 > 150, "the two hook figures are too close"
    A1 = y_num + 90
    add(Flash(xa_r, (top_a + frA_r.bottom) / 2, 1500, t_80a, a=0.22))
    add(Flash(xa_r, y_num - s_num * 0.4, 1300, t_80a + 0.05, a=0.22))
    add(Flash(XL, y_h1 - sh * 0.4, 1800, t_500b, a=0.16, rgb=CREAM))
    add(Glow(XL, (A0 + A1) / 2, 4300, a=0.07))
    add(Glow(XL + 300, A0 + 800, 2600, a=0.05))
    geo["A"] = (A0, A1)

    def a_key(t, k=1.0, rot=-0.3, strength=0.22):
        return blk(t, XL, A0 - 150, A1 + 60, k=k, rot=rot, zmax=0.95, strength=strength, light=(XL, (A0 + A1) / 2), w=3700)

    zA = a_key(0.0)
    a_key(t_spent + 0.2, k=1.008, rot=-0.22)
    a_key(t_80a + 0.3, k=1.02, rot=-0.1, strength=0.26)
    a_key(E(1) + 0.15, k=1.026, rot=0.0, strength=0.26)

    # ============================================================ B  THE GIG (line 2)
    B0 = A1 + 1050
    t2 = L(2)
    t_500, t_tax = W(2, "five") - 0.05, W(2, "tax") - 0.05
    pw = 2300
    ph = pw * 768 / 1024
    px, py = XL - 500, B0 + 120 + ph / 2
    add(Print("P01", px, py, pw, rot=-2.0, t_in=-5.0, pin=False))
    add(Tack(px + 20, py - ph / 2 - 10, r=40))
    cr("A SIDE GIG", XL + 1300, py - ph / 2 + 330, 250, -5.0, rgb=CREAM, rot=4.0, write=0.3)
    # one cell = $500: a loose piece of comb whose centre cell is capped on "five"
    R_big = 300
    xc = XL - 1050
    yc = py + ph / 2 + 330 + SQ3 * R_big * 1.5
    add(CombPiece(xc, yc, R_big, t_500))
    s_eq = 360
    cr("=", XL - 180, yc + cap_h(res, "crayon", s_eq) / 2, s_eq, -5.0, rgb=CREAM, write=0.0, sound=False)
    s5 = min(820, fit(res, F.MONTHLY_TXT, 1450, "sten", 0.0))
    x5 = XL + 830
    y5 = yc + cap_h(res, "sten", s5) * 0.35
    st(F.MONTHLY_TXT, x5, y5, s5, t_500, rgb=AMBER_T, land=True, hit=0.35, q_from=t2 - 0.6)
    cr("A MONTH", x5, y5 + 150 + cap_h(res, "crayon", 280), 280, t_500 + 0.15, rgb=CREAM)
    y_tag = yc + SQ3 * R_big * 1.5 + 260
    tag_lines = [("AFTER TAX", 260, "tagb", TAG_RED),
                 ("US: SELF-EMPLOYMENT TAX 15.3%", 165, "tag", TAG_INK),
                 (f"ON ${F.SE_THRESHOLD}+ OF NET EARNINGS", 165, "tag", TAG_INK),
                 ("IRS TOPIC 554", 165, "tag", TAG_INK)]
    assert F.SE_TXT == f"{tag_lines[1][0]} {tag_lines[2][0]} · {tag_lines[3][0]}", F.SE_TXT
    tagB = add(KraftTag(tag_lines, XL + 200, y_tag, 2600, 1120, t_tax, drop=170, rot=1.2, seed=5))
    B1 = y_tag + 170 + 1120 + 60
    add(Flash(x5, y5 - s5 * 0.4, 1300, t_500, a=0.24))
    add(Flash(xc, yc, 900, t_500 + 0.1, a=0.18, rgb=IVORY))
    add(Glow(XL, (B0 + B1) / 2, 4300, a=0.07))
    geo["B"] = (B0, B1)
    blk(t2 + 0.3, XL, B0 - 100, B1 + 60, k=0.98, rot=0.3, light=(XL - 300, py))
    blk(t_500 + 0.2, XL, B0 - 100, B1 + 60, k=1.0, rot=0.15, light=(XL, yc), strength=0.34)
    blk(t_tax + 0.3, XL, B0 - 100, B1 + 60, k=1.01, rot=0.0, light=(XL, (yc + B1) / 2), strength=0.32)
    blk(E(2) + 0.1, XL, B0 - 100, B1 + 60, k=1.016, rot=-0.1, light=(XL, (yc + B1) / 2), strength=0.32)
    veil(None, A0, A1, t2 + 0.1, xr=(XL - 2600, -880))

    # ============================================================ C  SPENT (line 3)
    t3 = L(3)
    t_spend, t_60, t_yrs, t_gone = W(3, "Spend") - 0.05, W(3, "sixty") - 0.05, W(3, "years") - 0.05, W(3, "gone") - 0.05
    C0 = B1 + 1050
    xcf = XL - 900
    frC_top = C0 + 120
    ts0, ts1 = t_spend + 0.05, t_gone - 0.15                       # month 1 .. month 120 light and drain in turn

    def spent_fill(t):
        out = []
        if t < ts0:
            return out
        for m in range(F.months):
            tm = ts0 + (ts1 - ts0) * m / (F.months - 1)
            if t < tm:
                break
            u = t - tm
            a = clamp(u / 0.05) * (1 - clamp((u - 0.12) / 0.4))
            if a > 0:
                out.append((m // 12, m % 12, "i", 1.0, a))
        return out

    frC = add(HiveFrame(xcf, frC_top, R_D, fill=spent_fill, seed=6))
    s_yr = 150
    y_yr = frC.bottom + 90 + cap_h(res, "crayon", s_yr)
    for i in range(F.YEARS):
        cr(str(i + 1), frC.col_x(i), y_yr, s_yr, -5.0, rgb=GRAPHITE, write=0.0, sound=False)
    cr("YEARS", xcf, y_yr + 110 + cap_h(res, "crayon", 160), 160, -5.0, rgb=GRAPHITE, write=0.0, sound=False)
    xlab = XL + 820
    y_blk = frC.level_y(9, 12)                                      # the top of the 12-cell block
    cr("SPENT", xlab, y_blk + cap_h(res, "crayon", 380), 380, t_spend, rgb=RED, write=0.3)
    s_math = 220
    y_math = y_blk + cap_h(res, "crayon", 380) + 220 + cap_h(res, "crayon", s_math)
    cr(f"{F.MONTHLY_TXT} × {F.months} MONTHS", xlab, y_math, s_math, t_spend + 0.4, rgb=CREAM, max_w=1600)
    s60 = min(470, fit(res, F.PUT_IN_TXT, 1600, "sten", 0.0))
    y60 = y_math + 230 + cap_h(res, "sten", s60)
    st(F.PUT_IN_TXT, xlab, y60, s60, t_60, rgb=CREAM, land=True, hit=0.35, q_from=t3 - 0.4)
    s0 = 330
    y0l = y60 + 260 + cap_h(res, "crayon", s0)
    cr(F.LEFT_TXT, xlab, y0l, s0, t_gone, rgb=RED, write=0.3)
    C1 = max(y_yr + 300, y0l + 80)
    assert y0l < frC.iy1 + 200, (y0l, frC.iy1)
    add(Flash(xlab, y60 - s60 * 0.4, 1300, t_60, a=0.2, rgb=CREAM))
    add(Glow(XL, (C0 + C1) / 2, 4300, a=0.07))
    geo["C"] = (C0, C1)
    cL = frC.x0 - frC.ear - 60
    cR = xlab + text_width(res, F.PUT_IN_TXT, s60, "sten") / 2 + 60
    xCc, wCc = (cL + cR) / 2, cR - cL + 250
    yb0 = frC.level_y(9, 13) - 250                                  # the working part: the 12-cell block and below
    blk(t3 + 0.25, xCc, frC_top - 200, C1 + 40, k=1.0, rot=-0.3, light=(XL, (yb0 + C1) / 2), strength=0.32, w=wCc)
    blk(t_60 + 0.2, xCc, frC_top - 200, C1 + 40, k=1.015, rot=-0.15, light=(XL + 200, y60), strength=0.36, w=wCc)
    blk(t_gone + 0.1, xCc, frC_top - 200, C1 + 40, k=1.025, rot=0.0, light=(XL + 300, y0l), strength=0.36, w=wCc)
    blk(L(4) - 0.25, xCc, frC_top - 200, C1 + 40, k=1.03, rot=0.05, light=(XL + 300, y0l), strength=0.36, w=wCc)
    veil(None, B0, B1, t3 + 0.05, xr=(XL - 2600, -880))

    # ============================================================ D  INVESTED (lines 4-10)
    t4, t5, t6, t7, t8, t9, t10 = L(4), L(5), L(6), L(7), L(8), L(9), L(10)
    t_inv, t_ass, t_7 = W(4, "Invest") - 0.05, W(4, "assumed") - 0.05, W(4, "seven") - 0.05
    t_80 = W(5, "eighty") - 0.05
    t_catch, t_early = W(6, "catch") - 0.05, W(6, "early") - 0.05
    t_y1, t_200 = W(7, "Year") - 0.05, W(7, "two") - 0.05
    t_y10, t_5k = W(8, "ten") - 0.05, W(8, "five") - 0.05
    t_yours, t_own = W(9, "Sixty") - 0.05, W(9, "own") - 0.05
    t_time, t_255 = W(10, "Time") - 0.05, W(10, "twenty") - 0.05
    frD_top = frC_top
    xdf = XR - 900
    tb0, tb1 = t_inv + 0.1, t_80 - 0.25                             # the ten years build between "Invest" and "eighty"

    def years_at(t):
        return 10.0 * clamp((t - tb0) / (tb1 - tb0))

    def build_fill(t):
        Y = years_at(t)
        out = []
        for i in range(F.YEARS):
            u = clamp(Y - i)
            if u <= 0:
                break
            dep = 12 * clamp(u / 0.55)
            gro = G[i] * clamp((u - 0.5) / 0.5)
            out += [(i, j, kind, frac, 1.0) for (j, kind, frac) in column_cells(dep, gro)]
        return out

    frD = add(HiveFrame(xdf, frD_top, R_D, fill=build_fill, pulses_i=(t_yours,), pulses_a=(t_time, t_80), seed=7))
    t_hide, t_show = L(6) - 0.2, L(9) + 0.1                         # the year row steps aside for the close shots
    for i in range(F.YEARS):
        t_done = tb0 + (tb1 - tb0) * (i + 0.55) / 10
        cr(str(i + 1), frD.col_x(i), y_yr, s_yr, -5.0, rgb=GRAPHITE, write=0.0, sound=False, t_out=t_done)
        cr(str(i + 1), frD.col_x(i), y_yr, s_yr, t_done, rgb=AMBER_T, land=True, sound=False, t_out=t_hide)
        cr(str(i + 1), frD.col_x(i), y_yr, s_yr, t_show, rgb=AMBER_T, write=0.0, sound=False)
    cr("YEARS", xdf, y_yr + 110 + cap_h(res, "crayon", 160), 160, -5.0, rgb=GRAPHITE, write=0.0, sound=False, t_out=t_hide)
    cr("YEARS", xdf, y_yr + 110 + cap_h(res, "crayon", 160), 160, t_show, rgb=GRAPHITE, write=0.0, sound=False)
    # the gap left of the frame, top to bottom: 7% A YEAR and the ASSUMED tag, THE CATCH, YEAR 1 +$190
    x_gap = 0.0
    s7 = 520
    y7b = frD_top - 470
    w7 = text_width(res, F.RATE_TXT, s7, "sten") + 60 + text_width(res, "A YEAR", 260, "crayon")
    x7 = x_gap - w7 / 2
    st(F.RATE_TXT, x7, y7b, s7, t_7, rgb=AMBER_T, land=True, hit=0.3, q_from=t4 - 0.3, align="left")
    cr("A YEAR", x7 + text_width(res, F.RATE_TXT, s7, "sten") + 60, y7b, 260, t_7 + 0.15, rgb=CREAM, align="left")
    y7top = y7b - cap_h(res, "sten", s7)
    tagD = add(KraftTag([("ASSUMED,", 165, "tagb", TAG_RED), ("NOT GUARANTEED", 165, "tagb", TAG_RED)],
                        x_gap, y7b + 130, 1250, 560, t_ass, drop=110, rot=-2.0, seed=8))
    y_tag_bot = y7b + 130 + 110 + 560
    y1top = frD.level_y(0, F.DEP_CELLS + G[0])
    s190 = 420
    y_190 = y1top + 120 + cap_h(res, "sten", s190)
    cr("YEAR 1", x_gap, y1top - 40, 250, t_early, rgb=AMBER_T)
    st(F.Y1_TXT, x_gap, y_190, s190, t_200, rgb=AMBER_T, land=True, hit=0.35, q_from=t_early + 0.25)
    add(CrayonPath([[(x_gap + 450, y1top - 120), (frD.col_x(0) - 0.85 * R_D, y1top + 0.1 * R_D)]], t_early + 0.35,
                   rgb=AMBER_T, width=22, dur=0.25, arrow=True))
    y_c = y1top - 40 - cap_h(res, "crayon", 250) - 330
    cr("THE CATCH", x_gap, y_c, 330, t_catch, rgb=RED, max_w=1400)
    add(CrayonPath([[(x_gap - 560, y_c + 70), (x_gap + 560, y_c + 50)]], t_catch + 0.3, rgb=RED, width=18, dur=0.2))
    gap_l, gap_r = x_gap - 760, x_gap + 760
    assert gap_r < frD.x0 - frD.ear - 20, (gap_r, frD.x0)
    assert y_tag_bot + 300 < y_c - cap_h(res, "crayon", 330), (y_tag_bot, y_c)
    # above the frame and its labels: ≈ $85,500 (question marks from the end of line 4) and the 4% / 10% note
    xr_lab = frD.x1 + frD.ear + 120                                 # the right labels: left-aligned beside the frame
    x_top = (frD.x0 - frD.ear + xr_lab + 1300) / 2
    s_tot = min(700, fit(res, F.FV_TXT, 2600, "sten", 0.0))
    s_sens = 170
    y_sens = frD_top - 210
    st(f"{F.LOW_TXT}   ·   {F.HIGH_TXT}", x_top, y_sens, s_sens, t_80 + 0.45, rgb=CREAM_M, font="tag", max_w=2900)
    y_tot = y_sens - cap_h(res, "tag", s_sens) - 190
    t_q = E(4) + 0.3
    totD = st(F.FV_TXT, x_top + 120, y_tot, s_tot, t_80, rgb=AMBER_T, land=True, hit=0.45, q_from=t_q,
              pulses=(t_255 + 0.25,))
    tx0, _, _, _ = totD.box(res)
    st("≈", tx0 - 95, y_tot - cap_h(res, "sten", s_tot) * 0.22, s_tot * 0.5, t_q, rgb=AMBER_T, align="right", font="tagb")
    D0 = min(y_tot - cap_h(res, "sten", s_tot), y7top) - 60
    D1 = C1
    # right of the frame: YEAR 10 +$5,380 (top), GROWTH +$25,500 (middle), YOURS $60,000 (low)
    s_big = 390
    y10 = frD.level_y(9, F.DEP_CELLS + G[9])
    y10l = y10 + 440                                                # YEAR 10's label, a little below the column's top
    cr("YEAR 10", xr_lab + 40, y10l, 250, t_y10, rgb=AMBER_T, align="left")
    y10n = y10l + 120 + cap_h(res, "sten", s_big)
    st(F.Y10_TXT, xr_lab, y10n, s_big, t_5k, rgb=AMBER_T, land=True, hit=0.35, q_from=t_y10 + 0.05, align="left")
    add(CrayonPath([[(xr_lab + 10, y10l - 110), (frD.col_x(9) + 0.95 * R_D, y10 + 0.5 * R_D)]], t_y10 + 0.1,
                   rgb=AMBER_T, width=22, dur=0.25, arrow=True))
    y_gr = frD.level_y(9, 13.9)
    cr("GROWTH", xr_lab + 40, y_gr, 280, t_time, rgb=AMBER_T, align="left")
    y_gr2 = y_gr + 130 + cap_h(res, "sten", s_big)
    st(F.GAIN_TXT, xr_lab, y_gr2, s_big, t_255, rgb=AMBER_T, land=True, hit=0.35, q_from=t_time + 0.05, align="left")
    y_yo = frD.level_y(9, 7.6)
    cr("YOURS", xr_lab + 40, y_yo, 280, t_yours, rgb=IVORY, align="left")
    y_yo2 = y_yo + 130 + cap_h(res, "sten", s_big)
    st(F.PUT_IN_TXT, xr_lab, y_yo2, s_big, t_yours, rgb=CREAM, land=True, hit=0.3, align="left")
    lab_r = xr_lab + text_width(res, F.GAIN_TXT, s_big, "sten")                # the widest label's right edge
    assert y10n + 150 < y_gr - cap_h(res, "crayon", 280), ("YEAR 10 vs GROWTH", y10n, y_gr)
    assert y_gr2 + 150 < y_yo - cap_h(res, "crayon", 280), "GROWTH vs YOURS"
    add(Flash(x_gap, y_190 - s190 * 0.4, 1000, t_200, a=0.22))
    add(Flash(frD.col_x(0), y1top, 500, t_200 + 0.05, a=0.3))
    add(Flash(frD.col_x(9), y10 + 3 * R_D, 1100, t_5k, a=0.25))
    add(Flash(x_top, y_tot - s_tot * 0.4, 1800, t_80, a=0.22))
    add(Flash(x7 + 300, y7b - s7 * 0.4, 900, t_7, a=0.2))
    add(Glow(XR - 600, (D0 + D1) / 2, 4800, a=0.07))
    add(Glow(xdf, frD.level_y(5, 16), 2600, a=0.05, rgb=AMBER))
    geo["D"] = (D0, D1)

    # camera on D: the build (the frame and the gap), up to ≈ $85,500 as it lands
    xg0 = gap_l - 60
    xfr1 = frD.x1 + frD.ear + 60
    yD1 = C1 + 40
    hL4 = yD1 - (y7top - 150)
    zL4 = min(0.95, cam.fit(2600, hL4, 0.95), (BOT_F - TOP_F) * FH / hL4) * 1.01
    xL4 = x7 - 40 + (SAFE_W / 2 - 0.065) * kit.FW / zL4                # the gap's 7% row 6.5 % in from the left
    assert x7 - 40 + (SAFE_W - 0.065) * kit.FW / zL4 > frD.x1 + frD.ear, "the frame must fit left of the 88 % line"
    blk(t4 + 0.45, xL4, y7top - 150, yD1, k=0.99, rot=0.3, light=(xdf - 400, frD.level_y(4, 10)), strength=0.28, w=2600)
    blk(t_7 + 0.3, xL4, y7top - 150, yD1, k=1.0, rot=0.2, light=(x_gap + 600, (y7b + frD.level_y(4, 12)) / 2), strength=0.3,
        w=2600)
    blk(E(4) + 0.2, xL4, y7top - 150, yD1, k=1.01, rot=0.1, light=(xdf, frD.level_y(6, 14)), strength=0.3, w=2600)
    xall1 = lab_r + 60
    xA5 = (xg0 + xall1) / 2
    yU1 = frD.level_y(5, 9)
    blk(t_80 + 0.1, xA5, D0 - 100, yU1, k=0.98, rot=0.0, light=(x_top, (y_tot + frD.level_y(5, 18)) / 2), strength=0.3,
        w=xall1 - xg0 + 200)
    blk(E(5) + 0.1, xA5, D0 - 100, yU1, k=1.0, rot=-0.1, light=(x_top, (y_tot + frD.level_y(5, 18)) / 2), strength=0.3,
        w=xall1 - xg0 + 200)
    veil(None, C0, C1, t4 + 0.15, xr=(XL - 2600, -880))
    # THE CATCH: in low on the first years (the labels in the gap left of the frame), clear of the tag above
    top_c = y_tag_bot + 120
    top_c2 = y_c - cap_h(res, "crayon", 330) - 330
    span(t6 + 0.35, gap_l, frD.col_x(3) + 1.0 * R_D, top=top_c2 - 120, rot=-0.4, light=(frD.col_x(0), y1top - 100),
         strength=0.4)
    span(t_y1 + 0.2, gap_l, frD.col_x(1) + 1.7 * R_D, top=top_c2, rot=-0.2, light=(frD.col_x(0) - 300, y1top + 150),
         strength=0.45)
    span(E(7) + 0.1, gap_l + 20, frD.col_x(1) + 1.6 * R_D, top=top_c2 + 20, rot=-0.1, light=(frD.col_x(0) - 300, y1top + 150),
         strength=0.45)
    # YEAR 10: up and right along the staircase (below the ≈ $85,500 line)
    xs1 = lab_r + 80
    z10 = 0.79 * kit.FW / (xs1 - frD.col_x(5))
    top_10 = y10l - cap_h(res, "crayon", 250) - 0.095 * FH / z10
    assert top_10 > y_sens + 60, (top_10, y_sens)
    span(t8 + 0.3, frD.col_x(5), xs1, top=top_10, rot=0.3, light=(frD.col_x(9) + 300, y10 + 500), strength=0.42)
    span(E(8) + 0.15, frD.col_x(5) + 20, xs1, top=top_10 + 15, rot=0.2, light=(frD.col_x(9) + 300, y10 + 500), strength=0.42)
    # YOURS / GROWTH: the whole of D, ≈ $85,500 on top
    yD0 = D0 - 100
    blk(t9 + 0.35, xA5, yD0, yD1, k=0.99, rot=-0.2, light=(XR + 200, frD.level_y(5, 6)), strength=0.3, w=xall1 - xg0 + 200)
    blk(t_own + 0.1, xA5, yD0, yD1, k=1.0, rot=-0.15, light=(XR + 300, frD.level_y(5, 6)), strength=0.32, w=xall1 - xg0 + 200)
    blk(t10 + 0.25, xA5, yD0, yD1, k=1.0, rot=0.0, light=(XR + 200, frD.level_y(6, 17)), strength=0.32, w=xall1 - xg0 + 200)
    blk(E(10) + 0.05, xA5, yD0, yD1, k=1.01, rot=0.1, light=(XR + 100, frD.level_y(6, 15)), strength=0.3, w=xall1 - xg0 + 200)

    # ============================================================ E  NO SHORTCUT (line 11), above D
    t11 = L(11)
    t_sc, t_steady, t_pat = W(11, "shortcut") - 0.05, W(11, "steady") - 0.05, W(11, "patience") - 0.05
    E1 = D0 - 950
    rows, per_row, row_pitch, th = 10, 12, 290, 230
    tal_h = (rows - 1) * row_pitch + th
    s_ns = min(620, fit(res, "NO SHORTCUT", 3300, "sten", 0.0))
    E0 = E1 - (cap_h(res, "sten", s_ns) + 300 + tal_h)
    y_ns = E0 + cap_h(res, "sten", s_ns)
    st("NO SHORTCUT", XR, y_ns, s_ns, t_sc, rgb=CREAM, spray=0.35, sound="slide")
    x_t0 = XR - 1500
    tal = add(Tally(x_t0, y_ns + 300 + th, rows, per_row, t_steady, max(0.6, t_pat - t_steady - 0.1), h=th, pitch=118, gap=80,
                    row_pitch=row_pitch, rgb=CREAM, width=26))
    x_t1 = x_t0 + tal.width_
    xa = x_t1 + 330
    cr(f"{F.months} MONTHS", xa - 120, y_ns + 300 + th - 10, 300, t_steady + 0.2, rgb=AMBER_T, align="left", max_w=1350)
    y_a0, y_a1 = y_ns + 300 + th + 160, y_ns + 300 + tal_h - 40
    add(CrayonPath([[(xa, y_a0), (xa, y_a1)]], t_pat, rgb=AMBER_T, width=26, dur=0.45, arrow=True))
    cr(F.YEARS_TXT, xa + 120, (y_a0 + y_a1) / 2 + 110, 330, t_pat + 0.2, rgb=AMBER_T, align="left", max_w=1100)
    add(Flash(XR, y_ns - s_ns * 0.4, 1800, t_sc, a=0.16, rgb=CREAM))
    add(Glow(XR, (E0 + E1) / 2, 4000, a=0.07))
    geo["E"] = (E0, E1)
    blk(t11 + 0.3, XR, E0 - 150, E1 + 60, k=0.99, rot=0.25, light=(XR, (E0 + E1) / 2))
    blk(t_steady + 0.2, XR, E0 - 150, E1 + 60, k=1.0, rot=0.1, light=(XR, (E0 + E1) / 2 + 300), strength=0.32)
    blk(E(11) + 0.05, XR, E0 - 150, E1 + 60, k=1.01, rot=0.0, light=(XR + 200, (E0 + E1) / 2 + 300), strength=0.32)
    veil(XR, D0, D1, t11 + 0.1)

    # ============================================================ the loop: a whip back to the frame-0 key
    t_back = L(12) + 0.05
    for v in veils:
        v.t_out = t_back - 0.25
    a_key(t_back + 0.75, k=1.012, rot=-0.25)
    a_key(dur - 0.45, k=1.003, rot=-0.3)
    a_key(dur, k=1.0, rot=-0.3)                                    # == the frame-0 key: the Short loops
    # the engine adds a handheld wobble that depends on t: shift the last key by the wobble difference, so the
    # camera (wobble included) at the end is exactly where it was at t = 0 and the loop has no jump
    def wob(t):
        hx = 7 * math.sin(t * 0.83 + 1.3) + 4 * math.sin(t * 1.71 + 0.2) + 2.5 * math.sin(t * 3.3)
        hy = 6 * math.sin(t * 0.67 + 2.1) + 3.5 * math.sin(t * 1.93 + 1.1) + 2 * math.sin(t * 2.9 + 0.5)
        hr = 0.12 * math.sin(t * 0.51 + 0.4) + 0.05 * math.sin(t * 1.37)
        return hx, hy, hr
    (t_e, x_e, y_e, z_e, r_e) = film.cam_keys[-1]
    w0, w1 = wob(0.0), wob(t_e)
    film.cam_keys[-1] = (t_e, x_e + (w0[0] - w1[0]) / z_e, y_e + (w0[1] - w1[1]) / z_e, z_e, r_e + w0[2] - w1[2])
    film._cam = None
    c0, c1 = film.camera(0.0), film.camera(dur)
    assert max(abs(a - b) for a, b in zip(c0, c1)) < 1e-6, (c0, c1)
    add(kit.CaptionBand(film))
    add(Disclaimer(F.DISCLAIMER_TXT))
    cue("ticks", ts0, 0.3)
    cue("ticks", tb0, 0.3)
    cue("ticks", tb0 + 1.4, 0.25)
    cue("shimmer", t_80, 0.2)
    cue("riser", t6 - 0.9, 0.16, dur=0.8)
    cue("boom", t_catch, 0.28)
    cue("shimmer", t_time, 0.18)
    film._zA = zA
    film._layout = geo
    film._timing_report = T.report()
    return film
