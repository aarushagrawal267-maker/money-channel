"""109 SARA BLAKELY: HOW $5,000 IN SAVINGS BECAME SPANX.  Vertical Short (1080x1920) on this film's own board, THE
CUTTING TABLE (make_board.py): the camera hangs over a deep bottle-green self-healing cutting mat under a warm work
lamp, a one-inch grid printed on it (heavier every five inches), healed knife scores in the vinyl. Everything on it
belongs to a dressmaker's table, the place where a cheap home-made fix gets cut: a TISSUE sewing pattern of a pair of
pantyhose with a dashed CUT HERE line across the ankles (the shears run along it and the feet come off), glass-headed
dressmaker's pins, a yellow TAPE MEASURE (one inch = one year: 2000 at 0, 2012 at 12), strips of wide cream ELASTIC
unrolled along the grid to scale (one square = $1 million of reported sales: 4 and 10 squares), a pile of mill
SWATCH CARDS with rubber stamps, a satin CARE LABEL ("100% OWNED"), a small portable TELEVISION that switches on
(Oprah, Nov 2000), a chalked tailor's HEM LINE at $1 billion, and TAILOR'S CHALK for the words: white for plain
words, yellow (gold) for money and the payoff, pink for the problem and the catch. Three photo prints are pinned to
the mat (Sara Blakely, 2012; a fax machine; a Spanx store), each with its credit on a printed tissue slip.

Remake of 047_sara_blakely: every figure comes from facts.py (the old spec's constants and asserts, plus checks of
every string shown); script.json fact_notes maps them line by line. Nothing was researched again. Figures appear
whole on their word (Chalk(land=True), automatic for any text with a digit) or as question marks until spoken
(q_from): no frame shows a passing number.

    left column (x = XL, going down)                  right column (x = XR, going up)
    A  HOOK (frame 0; lines 1, 13): photo, $5,000,      H  THE LESSON (line 12): shears, TEST IT CHEAP.
       $1.2 BILLION, SPANX VALUATION, 2021, HOW?        G  2020 hem line (line 10); store photo, 2021, $1.2B (11)
    B  FAX (line 2): photo, 7 YEARS, DOOR TO DOOR       F  tape 2000 -> 2012, BILLIONAIRE* (8); care label (9)
    C  THE PATTERN (lines 3, 4): cut, 2000, $5,000      E  TV, NOV 2000 (line 6); elastic $4M / $10M (line 7)
    D  MILLS (line 5): swatch pile NO, YES  ---- whip right ---->

Camera: down the left column A-B-C-D, a whip right to E, up the right column E-F-G-H, and a whip back onto the
frame-0 key of A (line 13): the last frame is the first frame, so the Short loops.

World units are 4K px at zoom 1; a vertical frame at zoom z shows 3840/z x 6827/z. Every block is framed between 7.5 %
and 64.5 % of the height (clear of the player's top icons, the source line at 68.7 % and the caption band), inside the
left 88 % and 5 % in from the left; kit.CaptionBand redraws the mat below 70 %. Every time comes from the voice
(kit.Timing + audio/words.json).

Items written here: MatBoard (the mat tile at full size), Veil (an old cluster sinks back into the mat), Glow /
Flash (lamp pools, glints), Chalk (tailor's chalk lettering: written on, or landing whole for figures; q_from),
ChalkPath (chalk arrows, brackets, ticks), Pin (a glass-headed dressmaker's pin), Slip (a printed tissue strip),
PantyPattern (the tissue pattern that gets cut), Shears (dressmaker's shears that snip), SwatchPile / SwatchCard
(mill sample cards), Television (a portable CRT that switches on), Elastic (a strip of waistband elastic that
unrolls), Tape (a tape measure that unrolls), CareLabel (a satin care label), HemLine (a chalked dashed line),
Thread (a loose thread), SourceLine (the fixed source line under the picture).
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
from engine import (LOOKS, SAMPLING, Board, Cached, Film, Item, Print, Stamp, clamp, ease_in_out,  # noqa: E402
                    ease_out_back, ease_out_cubic, paint, partial_path, ramp, rot_point, text_width, tile_image)

# ------------------------------------------------------------------ the look
CHALK = (240, 237, 226)          # white tailor's chalk: plain words
CHALK_M = (206, 214, 200)        # small chalk notes
GOLD = (248, 203, 80)            # yellow chalk: money, the payoff
PINK = (244, 128, 138)           # pink chalk: the problem, the catch
TISSUE = (236, 228, 208)         # pattern tissue
TISSUE_D = (206, 196, 172)
INK = (44, 38, 34)               # pattern print
INK_R = (178, 48, 40)            # red print on the pattern (the cut line)
CARD = (244, 241, 233)
KNIT = (206, 164, 132)           # a nude knit swatch
ELASTIC = (238, 230, 210)
TAPE = (243, 201, 58)
STEEL = (206, 210, 216)
STEEL_D = (120, 126, 134)
BRASS = (204, 164, 82)
SATIN = (246, 244, 238)
GREEN_STAMP = (34, 128, 74)
RED_STAMP = (178, 32, 28)
BG = (3, 10, 7)
DIM = (2, 7, 5)
WARM = (255, 222, 176)
TV_BLUE = (170, 200, 255)

XL, XR = -2600.0, 2600.0         # the two columns of the mat
CW = 3400                        # cluster width
FH = kit.FORMATS["short"]["fh"]
INCH = BOARD.TILE_WORLD / BOARD.INCHES      # 256 world px: one inch of the mat's grid
PIN_COLS = [(200, 38, 40), (238, 196, 60), (60, 110, 200), (236, 236, 232), (40, 150, 96)]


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


def grid(v):
    """Nearest line of the mat's grid."""
    return round(v / INCH) * INCH


def _aniso(size, scale, seed, stretch=6.0, angle=0.0):
    """Tileable noise stretched along `angle` (radians from the x axis)."""
    rng = np.random.default_rng(seed)
    n = rng.standard_normal((size, size))
    fy = np.fft.fftfreq(size)[:, None] * size
    fx = np.fft.fftfreq(size)[None, :] * size
    ca, sa = math.cos(angle), math.sin(angle)
    u, v = fx * ca + fy * sa, -fx * sa + fy * ca
    f = np.sqrt(u ** 2 + (v * stretch) ** 2) / scale
    out = np.real(np.fft.ifft2(np.fft.fft2(n) * np.exp(-f ** 2)))
    return (out - out.mean()) / (out.std() + 1e-9)


def chalk_grain(res):
    """Alpha mask of chalk grain (streaky gaps where the chalk skipped over the vinyl), made once per process."""
    if "chalkgrain" not in res.imgs:
        size = 512
        n = _aniso(size, 70, 31, stretch=5.0, angle=0.35)
        sp = np.random.default_rng(32).random((size, size))
        a = np.clip((n - 0.55) * 0.9, 0, 1) * 0.85 + (sp > 0.93) * 0.55
        arr = np.zeros((size, size, 4), np.uint8)
        arr[..., 3] = np.clip(a * 255, 0, 255).astype(np.uint8)
        res.imgs["chalkgrain"] = skia.Image.fromarray(arr, colorType=skia.ColorType.kRGBA_8888_ColorType).withDefaultMipmaps()
    return res.imgs["chalkgrain"]


def tissue_tex(res):
    """Crinkle texture for pattern tissue (soft creases: dark and light streaks at low alpha), made once."""
    if "tissuetex" not in res.imgs:
        size = 512
        n = 0.6 * _aniso(size, 18, 41, stretch=4.0, angle=0.6) + 0.5 * _aniso(size, 14, 42, stretch=5.0, angle=-0.9)
        ridge = 1 - np.abs(np.tanh(n * 1.4))
        v = (ridge - ridge.mean()) / (ridge.std() + 1e-9)
        arr = np.zeros((size, size, 4), np.uint8)
        arr[..., :3] = np.where(v[..., None] > 0, 255, 0).astype(np.uint8)
        arr[..., 3] = np.clip(np.abs(v) * 15, 0, 60).astype(np.uint8)
        res.imgs["tissuetex"] = skia.Image.fromarray(arr, colorType=skia.ColorType.kRGBA_8888_ColorType).withDefaultMipmaps()
    return res.imgs["tissuetex"]


def knock(c, res, rect, tile, k=0.6, img=None):
    """Knock the chalk grain out of what was drawn in the current layer."""
    wp = skia.Paint()
    wp.setBlendMode(skia.BlendMode.kDstOut)
    wp.setAlphaf(clamp(k))
    tile_image(c, img or chalk_grain(res), rect, tile, wp)


def tissue_fill(c, res, path, a=1.0, rgb=TISSUE, tex_tile=900):
    """Fill a path with tissue: the paper colour, a little translucency, the crinkles."""
    c.drawPath(path, paint(rgb, 0.95 * a))
    c.save()
    c.clipPath(path, skia.ClipOp.kIntersect, True)
    p = skia.Paint(AntiAlias=True)
    p.setAlphaf(a)
    tile_image(c, tissue_tex(res), path.computeTightBounds(), tex_tile, p)
    c.restore()


def draw_pin(c, x, y, r, rgb, ang=-35.0, a=1.0, shaft=1.0):
    """A glass-headed dressmaker's pin seen from above: the steel shaft runs from the head at `ang` degrees."""
    L = r * 9.0 * shaft
    ex, ey = x + L * math.cos(math.radians(ang)), y + L * math.sin(math.radians(ang))
    c.drawLine(x + r * 0.5, y + r * 0.7, ex + r * 0.5, ey + r * 0.7, paint((0, 0, 0), 0.4 * a, stroke=r * 0.28, blur=r * 0.15))
    c.drawLine(x, y, ex, ey, paint(STEEL, 0.95 * a, stroke=r * 0.24))
    c.drawLine(x, y, ex, ey, paint((255, 255, 255), 0.35 * a, stroke=r * 0.08))
    c.drawCircle(x + r * 0.35, y + r * 0.5, r, paint((0, 0, 0), 0.5 * a, blur=r * 0.35))
    g = skia.GradientShader.MakeRadial(skia.Point(x - r * 0.35, y - r * 0.4), r * 1.5,
                                       [col(lighten(rgb, 0.55), a), col(rgb, a), col(shade(rgb, 0.5), a)], [0.0, 0.45, 1.0])
    p = skia.Paint(AntiAlias=True); p.setShader(g)
    c.drawCircle(x, y, r, p)
    c.drawCircle(x - r * 0.35, y - r * 0.38, r * 0.26, paint((255, 255, 255), 0.75 * a))


def star_path(x, y, R, r, n=5, rot=-90.0):
    p = skia.Path()
    for k in range(2 * n):
        rr = R if k % 2 == 0 else r
        ang = math.radians(rot + 180.0 * k / n)
        (p.moveTo if k == 0 else p.lineTo)(x + rr * math.cos(ang), y + rr * math.sin(ang))
    p.close()
    return p


# ------------------------------------------------------------------ the board
class MatBoard(Board):
    """The cutting mat: make_board.py's 2048 px tile drawn at full size (5120 world px per tile, 20 inches of
    grid). It fills res.imgs['mat.png'], which kit.CaptionBand and Veil then reuse."""

    def __init__(self):
        super().__init__("mat.png", tile=BOARD.TILE_WORLD)

    def draw(self, c, res, t):
        if "mat.png" not in res.imgs:
            im = Image.open(res.prep / "mat.png").convert("RGBA")
            side = int(min(2048, max(512, 2048 * res.scale / 0.28)))
            if im.size[0] > side:
                im = im.resize((side, side), Image.LANCZOS)
            arr = np.ascontiguousarray(np.asarray(im))
            res.imgs["mat.png"] = skia.Image.fromarray(arr, colorType=skia.ColorType.kRGBA_8888_ColorType).withDefaultMipmaps()
        tile_image(c, res.imgs["mat.png"], res.view, self.tile, clip=False)


class Veil(Item):
    """An old cluster sinks back into the mat: the board drawn again over a world rectangle at `strength`, fading in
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

    def __init__(self, x, y, r, a=0.06, rgb=WARM, t_in=-5.0, t_out=None, z=None, flicker=None):
        super().__init__(t_in, t_out, z, False)
        self.x, self.y, self.r, self.a, self.rgb, self.flicker = x, y, r, a, rgb, flicker

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.r, self.y - self.r, self.x + self.r, self.y + self.r)

    def draw(self, c, res, t):
        k = (ramp(t, self.t_in, 0.35) if self.t_in > 0 else 1.0) * self.fade(t)
        if self.flicker:
            k *= 1 + self.flicker * (0.6 * math.sin(t * 23.0) + 0.4 * math.sin(t * 57.0 + 1.0))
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


# ------------------------------------------------------------------ tailor's chalk
class Chalk(Item):
    """Tailor's chalk on the mat: written on left to right over `write` seconds, or landing whole (land=True, set
    automatically for anything with a digit in it, so no partial or passing number is ever on screen). q_from shows
    question marks for the digits from q_from until t_in. pulses=(t, ...) swell it. y is the baseline."""
    z = 62

    def __init__(self, text, x, y, size, t_in=-5.0, rgb=CHALK, font="chalk", align="center", write=0.3, land=False,
                 hit=None, q_from=None, rot=0.0, t_out=None, alpha=1.0, max_w=None, pulses=(), track=0.01, sound=True):
        super().__init__(t_in if q_from is None else q_from, t_out, None, sound)
        self.text, self.x, self.y, self.size, self.rgb, self.font, self.align = text, x, y, size, rgb, font, align
        self.write, self.hit, self.q_from, self.rot, self.alpha, self.max_w = write, hit, q_from, rot, alpha, max_w
        self.pulses, self.track = tuple(pulses), track
        self.land = land or any(ch.isdigit() for ch in text)
        self.t_land = t_in

    def cues(self):
        if self.t_land <= 0:
            return []
        if self.land:
            return [("impact", self.t_land, self.hit or 0.22, {})]
        return [("pencil", self.t_land, 0.2, {"dur": max(0.3, self.write)})]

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
        text, rgb, k, clipu = self.text, self.rgb, 1.0, 1.0
        if self.q_from is not None and t < self.t_land:
            text = "".join("?" if ch.isdigit() else ch for ch in self.text)
            b = 0.5 + 0.5 * math.sin(t * 5.0)
            rgb = lerp(shade(self.rgb, 0.5), self.rgb, 0.15 + 0.25 * b)
            a *= ramp(t, self.q_from, 0.25) if self.q_from > 0 else 1.0
        elif self.t_land > 0 and self.land:
            if t < self.t_land:
                return
            a *= ramp(t, self.t_land, 0.05)
            k = 1 + 0.10 * (1 - ease_out_cubic(ramp(t, self.t_land, 0.3)))
        elif self.t_land > 0:
            clipu = ramp(t, self.t_land, self.write)
            if clipu <= 0:
                return
        if a <= 0:
            return
        for tp in self.pulses:
            if tp <= t < tp + 0.8:
                k *= 1 + 0.07 * math.sin(math.pi * (t - tp) / 0.8)
        w = text_width(res, text, size, self.font, self.track)
        x0 = self.x - w / 2 if self.align == "center" else self.x - w if self.align == "right" else self.x
        c.save()
        if self.rot:
            c.rotate(self.rot, self.x, self.y)
        if k != 1.0:
            cx_, cy_ = x0 + w / 2, self.y - size * 0.35
            c.translate(cx_, cy_); c.scale(k, k); c.translate(-cx_, -cy_)
        if clipu < 1:
            c.clipRect(skia.Rect.MakeLTRB(x0 - size * 0.3, self.y - size * 1.5, x0 - size * 0.1 + (w + size * 0.3) * clipu,
                                          self.y + size * 0.7))
        box = skia.Rect.MakeLTRB(x0 - size * 0.3, self.y - size * 1.25, x0 + w + size * 0.3, self.y + size * 0.55)
        dtext(c, res, text, x0 + size * 0.02, self.y + size * 0.035, size, self.font,
              paint((0, 0, 0), 0.42 * a, blur=size * 0.035), self.track, "left")        # it sits on the mat
        c.saveLayer(box, None)
        dtext(c, res, text, x0, self.y, size, self.font, paint(rgb, 0.16 * a, blur=size * 0.07), self.track, "left")  # dust
        dtext(c, res, text, x0, self.y, size, self.font, paint(rgb, 0.97 * a), self.track, "left")
        knock(c, res, box, max(260.0, size * 2.2), 0.42)
        c.restore()
        c.restore()


class ChalkPath(Item):
    """Chalk strokes (a list of point lists) drawn on in order over `dur`; arrow=True puts a head on the last one;
    curve=True makes 3-point strokes quadratic."""
    z = 61

    def __init__(self, strokes, t_in, rgb=CHALK, width=26, dur=0.35, arrow=False, t_out=None, alpha=1.0, sound=True,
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
        return [("pencil", self.t_in, 0.22, {"dur": max(0.3, self.dur)})] if self.t_in > 0 else []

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
            c.drawPath(pp, paint(self.rgb, 0.16 * a, stroke=self.width * 2.0, blur=self.width * 0.8))
            c.drawPath(pp, paint(self.rgb, 0.96 * a, stroke=self.width))
        if self.arrow and u >= 0.85:
            ex, ey = self.end
            px, py = self.prev
            ang = math.atan2(ey - py, ex - px)
            L = self.width * 3.4
            for s in (-1, 1):
                hx, hy = ex - L * math.cos(ang + s * 0.55), ey - L * math.sin(ang + s * 0.55)
                c.drawLine(ex, ey, hx, hy, paint(self.rgb, 0.96 * a * ramp(u, 0.85, 0.15), stroke=self.width))
        knock(c, res, self.rect, max(260.0, self.width * 14), 0.5)
        c.restore()


# ------------------------------------------------------------------ pins, slips
class Pin(Item):
    """A glass-headed dressmaker's pin pushed into the mat (or through a slip) at t_in."""
    z = 66

    def __init__(self, x, y, r=40, rgb=PIN_COLS[0], ang=-35.0, t_in=-5.0, t_out=None, sound=True):
        super().__init__(t_in, t_out, None, sound)
        self.x, self.y, self.r, self.rgb, self.ang = x, y, r, rgb, ang

    def cues(self):
        return [("tick", self.t_in, 0.35, {})] if self.t_in > 0 else []

    def bounds(self, res):
        R = self.r * 11
        return skia.Rect.MakeLTRB(self.x - R, self.y - R, self.x + R, self.y + R)

    def draw(self, c, res, t):
        a = self.fade(t)
        s = 1.0
        if self.t_in > 0:
            u = ramp(t, self.t_in, 0.18)
            if u <= 0:
                return
            a *= u
            s = 1 + 0.6 * (1 - ease_out_cubic(u))
        c.save()
        c.translate(self.x, self.y); c.scale(s, s); c.translate(-self.x, -self.y)
        draw_pin(c, self.x, self.y, self.r, self.rgb, self.ang, a, 0.55)
        c.restore()


class Slip(Item):
    """A strip of pattern tissue with printed lines, laid on the mat and pinned at its left end.
    lines = [(text, size, font, rgb), ...]; (x, y) = its centre. It slides in at t_in."""
    z = 40

    def __init__(self, lines, x, y, t_in=-5.0, rot=0.0, padx=70, pady=50, pin=PIN_COLS[0], t_out=None, sound=True,
                 w=None, pin_side=-1, gap=0.38):
        super().__init__(t_in, t_out, None, sound)
        self.lines, self.x, self.y, self.rot, self.padx, self.pady, self.pin = lines, x, y, rot, padx, pady, pin
        self.w_fixed, self.pin_side, self.gap = w, pin_side, gap

    def cues(self):
        return [("slide", self.t_in, 0.3, {})] if self.t_in > 0 else []

    def size(self, res):
        tw = max(text_width(res, s, z, f, 0.02) for s, z, f, _ in self.lines)
        w = self.w_fixed or tw + 2 * self.padx + (80 if self.pin else 0)
        h = sum(cap_h(res, f, z) for _, z, f, _ in self.lines) + sum(z * self.gap for _, z, _, _ in self.lines[1:]) + 2 * self.pady
        return w, h

    def bounds(self, res):
        w, h = self.size(res)
        r = max(w, h) / 2 + 500
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def draw(self, c, res, t):
        a = self.fade(t)
        dy, dr = 0.0, 0.0
        if self.t_in > 0:
            u = ramp(t, self.t_in, 0.32)
            if u <= 0:
                return
            e = ease_out_cubic(u)
            a *= ramp(t, self.t_in, 0.1)
            dy, dr = (1 - e) * -160, (1 - e) * 4.0
        w, h = self.size(res)
        c.save()
        c.translate(self.x, self.y + dy); c.rotate(self.rot + dr)
        r = skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h)
        p = skia.Path(); p.addRect(r)
        c.drawRect(r.makeOffset(14, 22), paint((0, 0, 0), 0.45 * a, blur=26))
        tissue_fill(c, res, p, a, tex_tile=700)
        c.drawRect(r, paint(TISSUE_D, 0.5 * a, stroke=4))
        y = -h / 2 + self.pady
        for i, (text, size, font, rgb) in enumerate(self.lines):
            if i:
                y += size * self.gap
            y += cap_h(res, font, size)
            dtext(c, res, text, -self.pin_side * (40 if self.pin else 0), y, size, font, paint(rgb, 0.93 * a), 0.02, "center")
        if self.pin:
            draw_pin(c, self.pin_side * (w / 2 - 60), -h / 2 + 52, 40, self.pin, 150 if self.pin_side < 0 else 30, a, 0.5)
        c.restore()


# ------------------------------------------------------------------ the pattern and the shears
class PantyPattern(Item):
    """The tissue sewing pattern of a pair of pantyhose, laid flat (cx = centre, top = the waistband's top edge).
    Printed: the cutting outline, PANTYHOSE / CUT 1, grainline arrows, notches, the waistband line, and a dashed red
    CUT HERE line across both ankles. The shears cut along that line between t_c0 and t_c1 (cut_x(t) says how far);
    at t_off the two feet come free and slide away."""
    z = 20
    W, WB, HIP, CROTCH, KNEE, ANKLE, FOOT = 1500.0, 170.0, 700.0, 1150.0, 2200.0, 3050.0, 560.0

    def __init__(self, cx, top, t_in=-5.0, t_c0=None, t_c1=None, t_off=None, rot=0.0, title=("PANTYHOSE", "CUT 1")):
        super().__init__(t_in, None, None, True)
        self.cx, self.top, self.rot = cx, top, rot
        self.t_c0, self.t_c1, self.t_off, self.title = t_c0, t_c1, t_off, title
        self.shape = self._shape()
        self.cut_x0, self.cut_x1 = -self.W / 2 - 120, self.W / 2 + 120

    def cues(self):
        out = []
        if self.t_off:
            out.append(("slide", self.t_off, 0.45, {}))
        return out

    def _shape(self):
        W, WB, HIP, CR, KN, AN, FT = self.W, self.WB, self.HIP, self.CROTCH, self.KNEE, self.ANKLE, self.FOOT
        hw = W / 2
        p = skia.Path()
        p.moveTo(-hw, 0); p.lineTo(hw, 0); p.lineTo(hw, WB)
        p.cubicTo(hw + 30, WB + 250, hw + 60, HIP - 150, hw + 50, HIP)               # hip
        p.cubicTo(hw + 40, HIP + 400, hw - 30, CR + 300, hw - 110, KN)                 # thigh -> knee
        p.cubicTo(hw - 160, KN + 350, hw - 180, AN - 250, hw - 190, AN)                # knee -> ankle (outer)
        p.lineTo(hw - 185, AN + FT - 220)                                              # foot, outer side
        p.cubicTo(hw - 180, AN + FT - 40, hw - 260, AN + FT + 20, hw - 360, AN + FT)    # toe
        p.cubicTo(hw - 450, AN + FT - 15, hw - 500, AN + FT - 120, hw - 505, AN + 300)  # sole -> heel
        p.cubicTo(hw - 515, AN + 160, hw - 520, AN + 60, hw - 520, AN)                 # heel -> ankle (inner)
        p.cubicTo(hw - 525, AN - 300, hw - 560, KN + 200, hw - 580, KN)                # inner leg up
        p.cubicTo(hw - 610, KN - 500, hw - 690, CR + 120, 0, CR)                       # crotch
        p.cubicTo(-hw + 690, CR + 120, -hw + 610, KN - 500, -hw + 580, KN)
        p.cubicTo(-hw + 560, KN + 200, -hw + 525, AN - 300, -hw + 520, AN)
        p.cubicTo(-hw + 520, AN + 60, -hw + 515, AN + 160, -hw + 505, AN + 300)
        p.cubicTo(-hw + 500, AN + FT - 120, -hw + 450, AN + FT - 15, -hw + 360, AN + FT)
        p.cubicTo(-hw + 260, AN + FT + 20, -hw + 180, AN + FT - 40, -hw + 185, AN + FT - 220)
        p.lineTo(-hw + 190, AN)
        p.cubicTo(-hw + 180, AN - 250, -hw + 160, KN + 350, -hw + 110, KN)
        p.cubicTo(-hw + 30, CR + 300, -hw - 40, HIP + 400, -hw - 50, HIP)
        p.cubicTo(-hw - 60, HIP - 150, -hw - 30, WB + 250, -hw, WB)
        p.close()
        return p

    def world(self, lx, ly):
        """World point of a local point (x from the centre, y down from the top)."""
        return rot_point(self.cx, self.top, lx, ly, self.rot)

    def cut_x(self, t):
        if self.t_c0 is None:
            return self.cut_x0
        return self.cut_x0 + (self.cut_x1 - self.cut_x0) * clamp((t - self.t_c0) / max(1e-6, self.t_c1 - self.t_c0))

    def bounds(self, res):
        r = max(self.W, self.ANKLE + self.FOOT) + 1200
        return skia.Rect.MakeLTRB(self.cx - r, self.top - 600, self.cx + r, self.top + r)

    def _feet_off(self, t):
        if self.t_off is None or t < self.t_off:
            return 0.0
        return ease_out_cubic(ramp(t, self.t_off, 0.6))

    def _print(self, c, res, a, part):
        """The printing, clipped to `part` ('upper' or 'foot')."""
        W, WB, HIP, CR, KN, AN = self.W, self.WB, self.HIP, self.CROTCH, self.KNEE, self.ANKLE
        hw = W / 2
        c.drawPath(self.shape, paint(INK, 0.85 * a, stroke=10))
        if part == "upper":
            c.drawLine(-hw, WB, hw, WB, paint(INK, 0.7 * a, stroke=6))
            for s in (-1, 1):                                                      # grainlines
                gx = s * (hw - 330)
                y0, y1 = CR + 380, KN + 420
                c.drawLine(gx, y0, gx + s * -25, y1, paint(INK, 0.75 * a, stroke=7))
                for yy, d in ((y0, 1), (y1, -1)):
                    xx = gx if d == 1 else gx + s * -25
                    c.drawLine(xx, yy, xx - 34, yy + d * 70, paint(INK, 0.75 * a, stroke=7))
                    c.drawLine(xx, yy, xx + 34, yy + d * 70, paint(INK, 0.75 * a, stroke=7))
                for (nx, ny) in ((s * (hw + 50), HIP), (s * (hw - 110), KN)):          # notches
                    tri = skia.Path()
                    tri.moveTo(nx, ny - 34); tri.lineTo(nx - s * 60, ny); tri.lineTo(nx, ny + 34); tri.close()
                    c.drawPath(tri, paint(INK, 0.85 * a))
            ty = WB + 300 + cap_h(res, "printb", 170)
            dtext(c, res, self.title[0], 0, ty, 170, "printb", paint(INK, 0.9 * a), 0.06, "center")
            dtext(c, res, self.title[1], 0, ty + 70 + cap_h(res, "print", 110), 110, "print", paint(INK, 0.85 * a), 0.08, "center")
            ch = cap_h(res, "print", 86)
            dtext(c, res, "CUT HERE", 0, AN - 54, 86, "print", paint(INK_R, 0.9 * a), 0.06, "center")
            assert ch > 0

    def _cutline(self, c, res, a, t):
        AN = self.ANKLE
        x0, x1 = self.cut_x0, self.cut_x1
        cx = self.cut_x(t)
        dash = skia.DashPathEffect.Make([46, 30], 0)
        p = paint(INK_R, 0.9 * a, stroke=12)
        p.setPathEffect(dash)
        line = skia.Path(); line.moveTo(max(cx, x0), AN); line.lineTo(x1, AN)
        if cx < x1:
            c.drawPath(line, p)
        # the scissors mark printed at the left end of the line
        sx, sy = x0 - 70, AN
        for dy in (-26, 26):
            c.drawCircle(sx - 40, sy + dy * 1.6, 24, paint(INK_R, 0.9 * a, stroke=8))
        c.drawLine(sx - 22, sy - 30, sx + 60, sy + 14, paint(INK_R, 0.9 * a, stroke=8))
        c.drawLine(sx - 22, sy + 30, sx + 60, sy - 14, paint(INK_R, 0.9 * a, stroke=8))

    def draw(self, c, res, t):
        a = self.fade(t) * (ramp(t, self.t_in, 0.3) if self.t_in > 0 else 1.0)
        if a <= 0:
            return
        AN, FT = self.ANKLE, self.FOOT
        hw = self.W / 2
        off = self._feet_off(t)
        cx = self.cut_x(t)
        margin = 140
        c.save()
        c.translate(self.cx, self.top); c.rotate(self.rot)
        upper = skia.Rect.MakeLTRB(-hw - 600, -400, hw + 600, AN)
        parts = [("upper", upper, (0, 0, 0))]
        for s in (-1, 1):
            parts.append(("foot", skia.Rect.MakeLTRB(min(0, s * 2000), AN, max(0, s * 2000), AN + FT + 600),
                          (s * 170 * off, 300 * off, s * 9 * off)))
        tissue = skia.Path(self.shape)
        sp = paint(TISSUE, 1.0, stroke=margin * 2)
        sp.setStrokeJoin(skia.Paint.kRound_Join)
        outline = skia.Path()
        sp.getFillPath(self.shape, outline)
        tissue = skia.Op(tissue, outline, skia.PathOp.kUnion_PathOp) or tissue
        for part, clip, (dx, dy, dr) in parts:
            c.save()
            if part == "foot":
                c.translate(dx, dy); c.rotate(dr, -hw * 0 + (1 if dx > 0 else -1) * 360, AN)
            c.clipRect(clip)
            c.save(); c.translate(18, 30)
            c.drawPath(tissue, paint((0, 0, 0), 0.4 * a, blur=40))
            c.restore()
            tissue_fill(c, res, tissue, a)
            self._print(c, res, a, part)
            c.restore()
        # the cut: a slit of mat showing through behind the shears
        if cx > self.cut_x0 and off <= 0:
            c.drawLine(self.cut_x0 + 40, AN, cx, AN, paint((10, 30, 22), 0.85 * a, stroke=9))
        if off <= 0:
            self._cutline(c, res, a, t)
        else:
            c.save(); c.clipRect(upper)
            self._cutline(c, res, a * (1 - off), t)
            c.restore()
        c.restore()


class Shears(Item):
    """Dressmaker's shears seen from above: steel blades from a brass pivot, black handles. pos(t) -> (x, y, ang)
    where (x, y) is the point where the blades cross and ang the direction they point; snips = times the blades
    close (open again after)."""
    z = 68

    def __init__(self, pos, t_in=-5.0, snips=(), scale=1.0, t_out=None, open_deg=26.0, sound=True):
        super().__init__(t_in, t_out, None, sound)
        self.pos, self.snips, self.k, self.open_deg = pos, tuple(snips), scale, open_deg

    def cues(self):
        out = [("snip", s, 0.55, {}) for s in self.snips]
        if self.t_in > 0:
            out.append(("slide", self.t_in, 0.25, {}))
        return out

    def bounds(self, res):
        return None

    def visible(self, t):
        return super().visible(t)

    def angle(self, t):
        o = self.open_deg
        for s in self.snips:
            if s - 0.12 <= t < s + 0.22:
                u = (t - (s - 0.12)) / 0.12 if t < s else 1 - (t - s) / 0.22
                o = self.open_deg * (1 - clamp(u))
        return o

    def _blade(self, c, sgn, a, shadow=False):
        k = self.k
        L = 760 * k
        p = skia.Path()
        p.moveTo(-60 * k, 0)
        p.cubicTo(200 * k, -sgn * 70 * k, 520 * k, -sgn * 46 * k, L, -sgn * 4 * k)
        p.lineTo(L, 0)
        p.cubicTo(500 * k, sgn * 6 * k, 200 * k, sgn * 14 * k, -60 * k, sgn * 10 * k)
        p.close()
        g = skia.GradientShader.MakeLinear([skia.Point(0, -sgn * 60 * k), skia.Point(0, sgn * 14 * k)],
                                           [col(lighten(STEEL, 0.45), a), col(STEEL, a), col(STEEL_D, a)], [0.0, 0.5, 1.0])
        bp = skia.Paint(AntiAlias=True); bp.setShader(g)
        if shadow:
            bp = paint((0, 0, 0), 0.45 * a, blur=30 * k)
        c.drawPath(p, bp)
        if not shadow:
            c.drawPath(p, paint(shade(STEEL_D, 0.7), 0.7 * a, stroke=4 * k))
        # the handle on the other side of the pivot: a shank and a loop
        sh = skia.Path()
        sh.moveTo(-40 * k, -sgn * 6 * k)
        sh.cubicTo(-180 * k, -sgn * 40 * k, -260 * k, -sgn * 70 * k, -330 * k, -sgn * 100 * k)
        cxh, cyh = -470 * k, -sgn * (150 if sgn > 0 else 120) * k
        rw, rh = (190 if sgn > 0 else 150) * k, (110 if sgn > 0 else 90) * k
        ring = skia.RRect.MakeOval(skia.Rect.MakeXYWH(cxh - rw, cyh - rh, 2 * rw, 2 * rh))
        if shadow:
            c.drawPath(sh, paint((0, 0, 0), 0.45 * a, stroke=46 * k, blur=30 * k))
            c.drawRRect(ring, paint((0, 0, 0), 0.45 * a, stroke=58 * k, blur=30 * k))
            return
        c.drawPath(sh, paint(STEEL_D, a, stroke=46 * k))
        c.drawRRect(ring, paint((24, 24, 26), a, stroke=58 * k))
        c.drawRRect(ring, paint((90, 90, 96), 0.5 * a, stroke=12 * k))

    def draw(self, c, res, t):
        a = self.fade(t) * (ramp(t, self.t_in, 0.25) if self.t_in > 0 else 1.0)
        if a <= 0:
            return
        x, y, ang = self.pos(t)
        o = self.angle(t)
        c.save()
        c.translate(x, y); c.rotate(ang)
        for sgn in (1, -1):
            c.save(); c.translate(30, 50); c.rotate(-sgn * o / 2)
            self._blade(c, sgn, a, shadow=True)
            c.restore()
        for sgn in (1, -1):
            c.save(); c.rotate(-sgn * o / 2)
            self._blade(c, sgn, a)
            c.restore()
        c.drawCircle(0, 0, 30 * self.k, paint(BRASS, a))
        c.drawCircle(-8 * self.k, -8 * self.k, 10 * self.k, paint((255, 236, 180), 0.8 * a))
        c.restore()


# ------------------------------------------------------------------ mill swatch cards
def draw_card(c, res, w, h, a, header="HOSIERY MILL", sub="SAMPLE", seed=0):
    """A mill sample card centred on (0, 0): white card, printed header, a knit swatch stapled on."""
    r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), 18, 18)
    c.drawRRect(r, paint(CARD, a))
    c.drawRRect(r, paint(shade(CARD, 0.8), 0.6 * a, stroke=4))
    hy = -h / 2 + 70 + cap_h(res, "printb", 120)
    dtext(c, res, header, 0, hy, 120, "printb", paint(INK, 0.9 * a), 0.06, "center")
    c.drawLine(-w / 2 + 70, hy + 40, w / 2 - 70, hy + 40, paint(INK, 0.5 * a, stroke=4))
    sw = skia.Rect.MakeLTRB(-w / 2 + 110, hy + 100, w / 2 - 110, h / 2 - 140)
    c.drawRect(sw.makeOffset(6, 10), paint((0, 0, 0), 0.25 * a, blur=10))
    c.drawRect(sw, paint(KNIT, a))
    c.save(); c.clipRect(sw)
    vp = skia.Path()
    st_w, st_h = 46, 40
    rows = int(sw.height() / st_h) + 2
    cols = int(sw.width() / st_w) + 2
    for i in range(rows):
        yy = sw.top() + i * st_h
        for j in range(cols):
            xx = sw.left() + j * st_w
            vp.moveTo(xx, yy); vp.lineTo(xx + st_w / 2, yy + st_h * 0.9); vp.lineTo(xx + st_w, yy)
    c.drawPath(vp, paint(shade(KNIT, 0.78), 0.8 * a, stroke=7))
    c.drawPath(vp, paint(lighten(KNIT, 0.25), 0.35 * a, stroke=2.5))
    c.restore()
    for sx in (-w / 2 + 160, w / 2 - 160):                                             # staples
        c.drawLine(sx - 40, sw.top() + 20, sx + 40, sw.top() + 20, paint(STEEL, 0.95 * a, stroke=10))
    dtext(c, res, sub, 0, h / 2 - 55, 80, "print", paint(INK, 0.6 * a), 0.12, "center")


class SwatchPile(Cached, Item):
    """A pile of mill sample cards: the top card and the edges of the stack under it (a pile, not a count)."""
    z = 25

    def __init__(self, x, y, w, h, rot=-3.0, t_in=-5.0, depth=9):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.w, self.h, self.rot, self.depth = x, y, w, h, rot, depth
        R = max(w, h)
        self.rect = skia.Rect.MakeLTRB(x - R, y - R, x + R, y + R)

    def cues(self):
        return [("drop", self.t_in, 0.4, {})] if self.t_in > 0 else []

    def bounds(self, res):
        return self.rect

    def _art(self, c, res):
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        for k in range(self.depth, 0, -1):                                              # the stack's edges
            dx, dy = -10 * k, 17 * k
            r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-self.w / 2 + dx, -self.h / 2 + dy, self.w, self.h), 18, 18)
            if k == self.depth:
                c.drawRRect(r.makeOffset(10, 30) if hasattr(r, "makeOffset") else r, paint((0, 0, 0), 0.5, blur=40))
            c.drawRRect(r, paint(shade(CARD, 0.92 - 0.02 * (k % 3))))
            c.drawRRect(r, paint(shade(CARD, 0.55), 0.7, stroke=3))
        draw_card(c, res, self.w, self.h, 1.0)
        c.restore()

    def draw(self, c, res, t):
        a = self.fade(t)
        s = 1.0
        if self.t_in > 0:
            u = ramp(t, self.t_in, 0.35)
            if u <= 0:
                return
            a *= ramp(t, self.t_in, 0.1)
            s = 1 + 0.08 * (1 - ease_out_cubic(u))
        c.save()
        c.translate(self.x, self.y); c.scale(s, s); c.translate(-self.x, -self.y)
        if a < 1:
            c.saveLayerAlpha(self.rect, int(255 * a))
        self.cached_draw(c, res, self.rect, self._art)
        if a < 1:
            c.restore()
        c.restore()


class SwatchCard(Item):
    """One mill card that slides out from under the pile (from (x0, y0, rot0) to (x, y, rot) between t_in and
    t_in + dur)."""
    z = 24

    def __init__(self, x0, y0, rot0, x, y, rot, w, h, t_in, dur=0.45, header="HOSIERY MILL", sub="SAMPLE"):
        super().__init__(t_in, None, None, True)
        self.a0, self.a1, self.w, self.h, self.dur, self.header, self.sub = (x0, y0, rot0), (x, y, rot), w, h, dur, header, sub

    def cues(self):
        return [("slide", self.t_in, 0.45, {})]

    def at(self, t):
        u = ease_in_out(ramp(t, self.t_in, self.dur))
        return tuple(p + (q - p) * u for p, q in zip(self.a0, self.a1))

    def bounds(self, res):
        R = max(self.w, self.h)
        xs = [self.a0[0], self.a1[0]]; ys = [self.a0[1], self.a1[1]]
        return skia.Rect.MakeLTRB(min(xs) - R, min(ys) - R, max(xs) + R, max(ys) + R)

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        x, y, r = self.at(t)
        c.save(); c.translate(x, y); c.rotate(r)
        c.drawRect(skia.Rect.MakeXYWH(-self.w / 2 + 16, -self.h / 2 + 34, self.w, self.h), paint((0, 0, 0), 0.5, blur=40))
        draw_card(c, res, self.w, self.h, 1.0, self.header, self.sub)
        c.restore()


# ------------------------------------------------------------------ the television
class Television(Item):
    """A small portable CRT television lying on the mat, seen from above at an angle; it switches on at t_on (the
    picture collapses open from a bright line), shows a glowing star (no picture of anyone, no logo), and its blue
    glow washes the mat."""
    z = 30

    def __init__(self, x, y, w, t_in=-5.0, t_on=None, rot=0.0):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.w, self.t_on, self.rot = x, y, w, t_on, rot
        self.h = w * 0.78

    def cues(self):
        out = []
        if self.t_in > 0:
            out.append(("drop", self.t_in, 0.45, {}))
        if self.t_on:
            out += [("click", self.t_on - 0.05, 0.6, {}), ("shimmer", self.t_on + 0.05, 0.3, {})]
        return out

    def bounds(self, res):
        R = self.w * 1.4
        return skia.Rect.MakeLTRB(self.x - R, self.y - R, self.x + R, self.y + R)

    def screen_rect(self):
        w, h = self.w, self.h
        return skia.Rect.MakeLTRB(-w / 2 + 0.07 * w, -h / 2 + 0.09 * h, w / 2 - 0.30 * w, h / 2 - 0.12 * h)

    def draw(self, c, res, t):
        a = self.fade(t)
        s = 1.0
        if self.t_in > 0:
            u = ramp(t, self.t_in, 0.35)
            if u <= 0:
                return
            a *= ramp(t, self.t_in, 0.1)
            s = 1 + 0.08 * (1 - ease_out_cubic(u))
        w, h = self.w, self.h
        c.save()
        c.translate(self.x, self.y); c.rotate(self.rot); c.scale(s, s)
        # antenna (behind the set)
        for ang in (-62, -112):
            ex, ey = 0.05 * w + 0.55 * w * math.cos(math.radians(ang)), -h / 2 + 0.55 * w * math.sin(math.radians(ang))
            c.drawLine(0.05 * w, -h / 2 + 10, ex, ey, paint(STEEL_D, a, stroke=14))
            c.drawLine(0.05 * w, -h / 2 + 10, ex, ey, paint(STEEL, 0.7 * a, stroke=5))
            c.drawCircle(ex, ey, 22, paint(STEEL, a))
        c.drawCircle(0.05 * w, -h / 2 + 6, 60, paint((30, 30, 32), a))
        body = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), 70, 70)
        c.drawRRect(body.makeOffset(30, 55) if hasattr(body, "makeOffset") else body, paint((0, 0, 0), 0.6 * a, blur=60))
        g = skia.GradientShader.MakeLinear([skia.Point(0, -h / 2), skia.Point(0, h / 2)],
                                           [col((74, 72, 70), a), col((44, 43, 42), a), col((30, 29, 28), a)], [0.0, 0.5, 1.0])
        bp = skia.Paint(AntiAlias=True); bp.setShader(g)
        c.drawRRect(body, bp)
        c.drawRRect(body, paint((110, 106, 100), 0.5 * a, stroke=8))
        sr = self.screen_rect()
        bez = skia.RRect.MakeRectXY(sr.makeOutset(40, 40), 60, 60)
        c.drawRRect(bez, paint((22, 22, 22), a))
        scr = skia.RRect.MakeRectXY(sr, 80, 80)
        on = 0.0 if self.t_on is None else ramp(t, self.t_on, 0.18)
        # the dark glass
        gg = skia.GradientShader.MakeRadial(skia.Point(sr.centerX() - 0.15 * sr.width(), sr.centerY() - 0.2 * sr.height()),
                                            sr.width() * 0.9, [col((46, 58, 54), a), col((16, 22, 20), a)], [0.0, 1.0])
        gp = skia.Paint(AntiAlias=True); gp.setShader(gg)
        c.drawRRect(scr, gp)
        if on > 0:
            c.save(); c.clipRRect(scr, skia.ClipOp.kIntersect, True)
            open_u = ease_out_cubic(ramp(t, self.t_on + 0.04, 0.22))
            hh = sr.height() * max(0.02, open_u)
            fl = 1 + 0.05 * math.sin(t * 31.0) + 0.04 * math.sin(t * 13.0 + 1.0)
            pic = skia.Rect.MakeLTRB(sr.left(), sr.centerY() - hh / 2, sr.right(), sr.centerY() + hh / 2)
            pg = skia.GradientShader.MakeRadial(skia.Point(sr.centerX(), sr.centerY()), sr.width() * 0.75,
                                                [col((236, 242, 255), a * fl), col((120, 150, 220), a * fl),
                                                 col((40, 60, 110), a)], [0.0, 0.55, 1.0])
            pp = skia.Paint(AntiAlias=True); pp.setShader(pg)
            c.drawRect(pic, pp)
            if open_u > 0.6:
                k = ramp(open_u, 0.6, 0.4)
                R = min(sr.width(), sr.height()) * 0.34
                st = star_path(sr.centerX(), sr.centerY() + R * 0.08, R, R * 0.42)
                c.drawPath(st, paint((255, 226, 140), 0.5 * a * k, blur=R * 0.25))
                c.drawPath(st, paint((255, 238, 190), 0.95 * a * k))
                for (fx, fy, fr) in ((0.18, 0.25, 0.05), (0.82, 0.3, 0.04), (0.25, 0.78, 0.035), (0.8, 0.75, 0.05)):
                    tw = 0.5 + 0.5 * math.sin(t * 7 + fx * 20)
                    sp = star_path(sr.left() + fx * sr.width(), sr.top() + fy * sr.height(), R * fr * 3, R * fr * 1.0, 4)
                    c.drawPath(sp, paint((255, 250, 230), 0.8 * a * k * tw))
            for yy in np.arange(sr.top(), sr.bottom(), 16.0):                          # scan lines
                c.drawLine(sr.left(), yy, sr.right(), yy, paint((0, 0, 0), 0.10 * a, stroke=5))
            c.restore()
        # glass reflection
        rp = skia.Path()
        rp.moveTo(sr.left() + 40, sr.top() + 40); rp.lineTo(sr.left() + 0.45 * sr.width(), sr.top() + 40)
        rp.lineTo(sr.left() + 40, sr.top() + 0.5 * sr.height()); rp.close()
        c.drawPath(rp, paint((255, 255, 255), 0.07 * a))
        # control panel: two knobs and a speaker grille
        px = sr.right() + 0.13 * w
        for i, ky in enumerate((-0.22 * h, 0.02 * h)):
            c.drawCircle(px + 8, ky + 14, 0.075 * w, paint((0, 0, 0), 0.5 * a, blur=12))
            c.drawCircle(px, ky, 0.075 * w, paint((26, 26, 26), a))
            c.drawCircle(px, ky, 0.075 * w, paint((120, 116, 110), 0.6 * a, stroke=6))
            ang = math.radians(-60 + 80 * i + (40 if on > 0 and i == 0 else 0))
            c.drawLine(px, ky, px + 0.06 * w * math.cos(ang), ky + 0.06 * w * math.sin(ang), paint((210, 206, 200), a, stroke=10))
        for j in range(6):
            gy = 0.18 * h + j * 0.045 * h
            c.drawLine(px - 0.08 * w, gy, px + 0.08 * w, gy, paint((14, 14, 14), 0.9 * a, stroke=12))
        if on > 0:                                                                       # power light
            c.drawCircle(px, 0.13 * h, 14, paint((255, 90, 70), a * on))
            c.drawCircle(px, 0.13 * h, 40, paint((255, 90, 70), 0.3 * a * on, blur=20))
        c.restore()


# ------------------------------------------------------------------ elastic, tape, care label, hem line
class Elastic(Item):
    """A strip of wide knitted waistband elastic unrolled along the grid: from x0 (left end) along y_top..y_top+h,
    `length` world px long when done; it unrolls between t_in and t_in + dur, the rest still rolled up at its end."""
    z = 30

    def __init__(self, x0, y_top, length, t_in, dur=0.6, h=None, rgb=ELASTIC):
        super().__init__(t_in, None, None, True)
        self.x0, self.y, self.L, self.dur, self.rgb = x0, y_top, length, dur, rgb
        self.h = h or INCH * 0.86

    def cues(self):
        return [("slide", self.t_in, 0.4, {})]

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 400, self.y - 400, self.x0 + self.L + 600, self.y + self.h + 400)

    def end_x(self, t):
        return self.x0 + self.L * ease_out_cubic(ramp(t, self.t_in, self.dur))

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        x1 = self.end_x(t)
        h = self.h
        r = skia.Rect.MakeLTRB(self.x0, self.y, x1, self.y + h)
        c.drawRect(r.makeOffset(10, 22), paint((0, 0, 0), 0.45, blur=22))
        c.drawRect(r, paint(self.rgb))
        c.save(); c.clipRect(r)
        p = skia.Path()
        n = 9
        for i in range(n + 1):
            yy = self.y + 18 + i * (h - 36) / n
            p.moveTo(self.x0, yy); p.lineTo(x1, yy)
        c.drawPath(p, paint(shade(self.rgb, 0.8), 0.8, stroke=5))
        q = skia.Path()
        xx = self.x0
        while xx < x1:
            for i in range(n):
                yy = self.y + 18 + (i + 0.5) * (h - 36) / n
                q.moveTo(xx, yy - 6); q.lineTo(xx + 9, yy + 6)
            xx += 26
        c.drawPath(q, paint(shade(self.rgb, 0.86), 0.7, stroke=3))
        c.restore()
        c.drawLine(self.x0, self.y + 6, x1, self.y + 6, paint(lighten(self.rgb, 0.4), 0.8, stroke=8))
        c.drawLine(self.x0, self.y + h - 6, x1, self.y + h - 6, paint(shade(self.rgb, 0.7), 0.8, stroke=8))
        u = ramp(t, self.t_in, self.dur)
        if u < 1:                                                                        # the roll at the end
            R = h * 0.62 * (1 - 0.35 * u)
            cy = self.y + h - R
            c.drawCircle(x1 + 10, cy + 20, R, paint((0, 0, 0), 0.45, blur=20))
            c.drawCircle(x1, cy, R, paint(self.rgb))
            for k in range(1, 5):
                c.drawCircle(x1, cy, R * k / 5, paint(shade(self.rgb, 0.78), 0.8, stroke=4))
        c.drawLine(self.x0, self.y, self.x0, self.y + h, paint(shade(self.rgb, 0.6), 0.9, stroke=6))


class Tape(Item):
    """A yellow tape measure laid along the grid: inch 0 at x0 (a brass end tab), one inch = INCH world px, black
    ticks every 1/8 inch and numbered inches (`inches` of them). It unrolls between t_in and t_in + dur."""
    z = 32

    def __init__(self, x0, yc, inches, t_in, dur=0.6, h=None):
        super().__init__(t_in, None, None, True)
        self.x0, self.yc, self.n, self.dur = x0, yc, inches, dur
        self.h = h or INCH * 0.78

    def cues(self):
        return [("slide", self.t_in, 0.45, {}), ("ticks", self.t_in + 0.05, 0.2, {})]

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 500, self.yc - 600, self.x0 + (self.n + 1) * INCH + 600, self.yc + 600)

    def end_x(self, t):
        return self.x0 + (self.n + 0.6) * INCH * ease_out_cubic(ramp(t, self.t_in, self.dur))

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        x1 = self.end_x(t)
        h = self.h
        top = self.yc - h / 2
        r = skia.Rect.MakeLTRB(self.x0 - 30, top, x1, top + h)
        c.drawRect(r.makeOffset(10, 22), paint((0, 0, 0), 0.45, blur=22))
        g = skia.GradientShader.MakeLinear([skia.Point(0, top), skia.Point(0, top + h)],
                                           [col(lighten(TAPE, 0.2)), col(TAPE), col(shade(TAPE, 0.86))], [0.0, 0.5, 1.0])
        tp = skia.Paint(AntiAlias=True); tp.setShader(g)
        c.drawRect(r, tp)
        c.save(); c.clipRect(r)
        ticks = skia.Path()
        for k in range(int((self.n + 0.6) * 8) + 1):
            x = self.x0 + k * INCH / 8
            ln = 0.62 if k % 8 == 0 else 0.42 if k % 4 == 0 else 0.30 if k % 2 == 0 else 0.20
            ticks.moveTo(x, top); ticks.lineTo(x, top + ln * h)
        c.drawPath(ticks, paint((22, 20, 16), 0.9, stroke=6))
        fs = h * 0.36
        for i in range(1, self.n + 1):
            x = self.x0 + i * INCH
            dtext(c, res, str(i), x - 14, top + h - 22, fs, "printb", paint((200, 30, 26) if i == 12 else (22, 20, 16), 0.95),
                  0.0, "right")
        c.restore()
        # the brass end tab at 0
        c.drawRect(skia.Rect.MakeLTRB(self.x0 - 46, top - 8, self.x0 + 18, top + h + 8), paint((0, 0, 0), 0.4, blur=10))
        bg = skia.GradientShader.MakeLinear([skia.Point(self.x0 - 46, 0), skia.Point(self.x0 + 18, 0)],
                                            [col(lighten(BRASS, 0.3)), col(BRASS), col(shade(BRASS, 0.7))], [0.0, 0.5, 1.0])
        bp = skia.Paint(AntiAlias=True); bp.setShader(bg)
        c.drawRect(skia.Rect.MakeLTRB(self.x0 - 46, top - 8, self.x0 + 12, top + h + 8), bp)
        u = ramp(t, self.t_in, self.dur)
        if u < 1:                                                                        # the coil at the end
            R = h * 0.9 * (1 - 0.4 * u)
            c.drawCircle(x1 + 12, self.yc + 24, R, paint((0, 0, 0), 0.45, blur=20))
            c.drawCircle(x1, self.yc, R, paint(TAPE))
            for k in range(1, 6):
                c.drawCircle(x1, self.yc, R * k / 6, paint(shade(TAPE, 0.75), 0.8, stroke=4))


class CareLabel(Item):
    """A white satin garment care label laid on the mat (x, y = centre), the two ends folded under and stitched.
    lines = [(text, size, font, rgb), ...] printed on it, top to bottom; it slides in at t_in."""
    z = 34

    def __init__(self, x, y, w, h, lines, t_in, rot=0.0, gaps=None, symbols=True):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.w, self.h, self.lines, self.rot = x, y, w, h, lines, rot
        self.gaps = gaps or [0.0] + [0.45] * (len(lines) - 1)
        self.symbols = symbols

    def cues(self):
        return [("slide", self.t_in, 0.4, {})]

    def bounds(self, res):
        R = max(self.w, self.h)
        return skia.Rect.MakeLTRB(self.x - R - 900, self.y - R, self.x + R, self.y + R)

    def line_y(self, res):
        ys = []
        y = -self.h / 2 + 150
        for (text, size, font, rgb), g in zip(self.lines, self.gaps):
            y += g * size + cap_h(res, font, size)
            ys.append(y)
        return ys

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        u = ease_out_cubic(ramp(t, self.t_in, 0.4))
        a = ramp(t, self.t_in, 0.1)
        dx, dr = (1 - u) * 900, (1 - u) * 6
        w, h = self.w, self.h
        c.save()
        c.translate(self.x + dx, self.y); c.rotate(self.rot + dr)
        r = skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h)
        c.drawRect(r.makeOffset(14, 26), paint((0, 0, 0), 0.5 * a, blur=30))
        g = skia.GradientShader.MakeLinear([skia.Point(-w / 2, -h / 2), skia.Point(w / 2, h / 2)],
                                           [col(SATIN, a), col((255, 255, 252), a), col(shade(SATIN, 0.9), a),
                                            col((255, 255, 252), a), col(shade(SATIN, 0.92), a)], [0.0, 0.3, 0.5, 0.72, 1.0])
        sp = skia.Paint(AntiAlias=True); sp.setShader(g)
        c.drawRect(r, sp)
        for s in (-1, 1):                                                                # folded, stitched ends
            fx = s * (w / 2 - 70)
            c.drawRect(skia.Rect.MakeLTRB(min(fx, s * w / 2), -h / 2, max(fx, s * w / 2), h / 2), paint(shade(SATIN, 0.88), a))
            dp = paint((150, 146, 140), 0.8 * a, stroke=5)
            dp.setPathEffect(skia.DashPathEffect.Make([22, 14], 0))
            ln = skia.Path(); ln.moveTo(fx - s * 26, -h / 2 + 20); ln.lineTo(fx - s * 26, h / 2 - 20)
            c.drawPath(ln, dp)
        for yy in (-h / 2 + 14, h / 2 - 14):                                             # woven edges
            c.drawLine(-w / 2 + 70, yy, w / 2 - 70, yy, paint((200, 198, 192), 0.8 * a, stroke=8))
        for (text, size, font, rgb), y in zip(self.lines, self.line_y(res)):
            dtext(c, res, text, 0, y, size, font, paint(rgb, 0.92 * a), 0.04, "center")
        if self.symbols:                                                                 # care symbols, no numbers
            sy = h / 2 - 150
            sp2 = paint(INK, 0.75 * a, stroke=9)
            x = -300
            tub = skia.Path(); tub.moveTo(x - 80, sy - 50); tub.lineTo(x - 60, sy + 50); tub.lineTo(x + 60, sy + 50)
            tub.lineTo(x + 80, sy - 50)
            c.drawPath(tub, sp2)
            c.drawLine(x - 80, sy - 30, x + 80, sy - 30, sp2)
            x = -100
            tri = skia.Path(); tri.moveTo(x, sy - 55); tri.lineTo(x + 70, sy + 50); tri.lineTo(x - 70, sy + 50); tri.close()
            c.drawPath(tri, sp2)
            c.drawLine(x - 70, sy - 55, x + 70, sy + 50, sp2); c.drawLine(x + 70, sy - 55, x - 70, sy + 50, sp2)
            x = 100
            ir = skia.Path(); ir.moveTo(x - 80, sy + 45); ir.lineTo(x + 80, sy + 45); ir.lineTo(x + 60, sy - 20)
            ir.cubicTo(x + 30, sy - 50, x - 40, sy - 50, x - 60, sy - 10); ir.close()
            c.drawPath(ir, sp2)
            c.drawCircle(x, sy + 15, 9, paint(INK, 0.75 * a))
            x = 300
            c.drawRect(skia.Rect.MakeLTRB(x - 60, sy - 55, x + 60, sy + 55), sp2)
            c.drawCircle(x, sy, 45, sp2)
        c.restore()


class HemLine(Item):
    """A tailor's hem line chalked across the mat: dashes that draw on left to right between t_in and t_in + dur."""
    z = 58

    def __init__(self, x0, x1, y, t_in, dur=0.5, rgb=CHALK, width=22, dash=(70, 46)):
        super().__init__(t_in, None, None, True)
        self.x0, self.x1, self.y, self.dur, self.rgb, self.width, self.dash = x0, x1, y, dur, rgb, width, dash

    def cues(self):
        return [("pencil", self.t_in, 0.2, {"dur": self.dur})] if self.t_in > 0 else []

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.y - 300, self.x1 + 300, self.y + 300)

    def draw(self, c, res, t):
        u = ramp(t, self.t_in, self.dur) if self.t_in > 0 else 1.0
        if u <= 0:
            return
        x = self.x0 + (self.x1 - self.x0) * ease_in_out(u)
        r = skia.Rect.MakeLTRB(self.x0 - 60, self.y - 120, self.x1 + 60, self.y + 120)
        c.saveLayer(r, None)
        p = paint(self.rgb, 0.95, stroke=self.width)
        p.setPathEffect(skia.DashPathEffect.Make(list(self.dash), 0))
        ln = skia.Path(); ln.moveTo(self.x0, self.y); ln.lineTo(x, self.y)
        c.drawPath(ln, p)
        knock(c, res, r, 300.0, 0.45)
        c.restore()


class Thread(Item):
    """A loose thread lying on the mat (a smooth curve through points)."""
    z = 5

    def __init__(self, pts, rgb, width=9, t_in=-5.0):
        super().__init__(t_in, None, None, False)
        self.p = skia.Path()
        self.p.moveTo(*pts[0])
        for i in range(1, len(pts) - 1, 2):
            self.p.quadTo(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1])
        self.rgb, self.width = rgb, width
        self.rect = self.p.computeTightBounds().makeOutset(200, 200)

    def bounds(self, res):
        return self.rect

    def draw(self, c, res, t):
        c.save(); c.translate(5, 9)
        c.drawPath(self.p, paint((0, 0, 0), 0.4, stroke=self.width * 1.2, blur=5))
        c.restore()
        c.drawPath(self.p, paint(self.rgb, 0.95, stroke=self.width))
        c.drawPath(self.p, paint(lighten(self.rgb, 0.35), 0.4, stroke=self.width * 0.35))


class Pincushion(Item):
    """A tomato pincushion bristling with glass-headed pins, lying in the gutter between the columns (a whip passes
    over it)."""
    z = 8

    def __init__(self, x, y, r=380):
        super().__init__(-5.0, None, None, False)
        self.x, self.y, self.r = x, y, r

    def bounds(self, res):
        R = self.r * 2.2
        return skia.Rect.MakeLTRB(self.x - R, self.y - R, self.x + R, self.y + R)

    def draw(self, c, res, t):
        x, y, r = self.x, self.y, self.r
        c.drawCircle(x + 0.12 * r, y + 0.2 * r, r * 1.02, paint((0, 0, 0), 0.55, blur=0.18 * r))
        g = skia.GradientShader.MakeRadial(skia.Point(x - 0.35 * r, y - 0.4 * r), 1.5 * r,
                                           [col((246, 110, 96)), col((200, 38, 34)), col((96, 12, 12))], [0.0, 0.5, 1.0])
        p = skia.Paint(AntiAlias=True); p.setShader(g)
        c.drawCircle(x, y, r, p)
        for k in range(8):                                                   # the segments
            a = math.radians(22.5 + 45 * k)
            seg = skia.Path(); seg.moveTo(x, y)
            seg.quadTo(x + 0.6 * r * math.cos(a + 0.25), y + 0.6 * r * math.sin(a + 0.25), x + r * math.cos(a), y + r * math.sin(a))
            c.drawPath(seg, paint((110, 14, 14), 0.6, stroke=0.03 * r))
        leaf = star_path(x, y, 0.36 * r, 0.14 * r, 5, -90)
        c.drawPath(leaf, paint((40, 110, 52)))
        c.drawPath(leaf, paint((20, 70, 30), 0.8, stroke=0.02 * r))
        rng = np.random.default_rng(7)
        for k in range(9):
            a = rng.uniform(0, 2 * math.pi)
            d = rng.uniform(0.35, 0.85) * r
            draw_pin(c, x + d * math.cos(a), y + d * math.sin(a), 0.1 * r, PIN_COLS[k % len(PIN_COLS)],
                     math.degrees(a) + rng.uniform(-30, 30), 1.0, 0.5)


class Spool(Item):
    """A wooden spool of thread lying on its side (seen from above), a loose end of thread trailing off it."""
    z = 8

    def __init__(self, x, y, w=1000, rot=0.0, rgb=(64, 98, 196)):
        super().__init__(-5.0, None, None, False)
        self.x, self.y, self.w, self.rot, self.rgb = x, y, w, rot, rgb

    def bounds(self, res):
        R = self.w * 1.4
        return skia.Rect.MakeLTRB(self.x - R, self.y - R, self.x + R, self.y + R)

    def draw(self, c, res, t):
        w = self.w
        h = 0.5 * w
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        c.drawRect(skia.Rect.MakeXYWH(-w / 2 + 30, -h / 2 + 60, w, h), paint((0, 0, 0), 0.5, blur=40))
        wound = skia.Rect.MakeLTRB(-w / 2 + 0.1 * w, -0.4 * h, w / 2 - 0.1 * w, 0.4 * h)
        g = skia.GradientShader.MakeLinear([skia.Point(0, -0.4 * h), skia.Point(0, 0.4 * h)],
                                           [col(shade(self.rgb, 0.6)), col(lighten(self.rgb, 0.25)), col(self.rgb), col(shade(self.rgb, 0.45))],
                                           [0.0, 0.3, 0.6, 1.0])
        p = skia.Paint(AntiAlias=True); p.setShader(g)
        c.drawRect(wound, p)
        xx = wound.left()
        while xx < wound.right():
            c.drawLine(xx, -0.4 * h, xx + 6, 0.4 * h, paint(shade(self.rgb, 0.7), 0.5, stroke=3))
            xx += 11
        for s in (-1, 1):                                                    # the wooden flanges
            fr = skia.Rect.MakeXYWH(s * (w / 2 - 0.1 * w) - 0.08 * w, -h / 2, 0.16 * w, h)
            fg = skia.GradientShader.MakeLinear([skia.Point(0, -h / 2), skia.Point(0, h / 2)],
                                                [col((150, 112, 70)), col((222, 186, 132)), col((120, 86, 50))], [0.0, 0.35, 1.0])
            fp = skia.Paint(AntiAlias=True); fp.setShader(fg)
            c.drawRRect(skia.RRect.MakeRectXY(fr, 0.06 * w, 0.06 * w), fp)
        tail = skia.Path(); tail.moveTo(0.1 * w, 0.4 * h)
        tail.cubicTo(0.2 * w, 0.9 * h, -0.4 * w, 1.0 * h, -0.6 * w, 1.4 * h)
        c.drawPath(tail, paint(self.rgb, 0.95, stroke=9))
        c.restore()


class SourceLine(Item):
    """The source line, fixed to the frame just above the caption band, all film long."""
    z = 97

    def __init__(self, text, frac_y=0.687, size_frac=0.0172):
        super().__init__(-5.0, None, None, False)
        self.text, self.fy, self.fs = text, frac_y, size_frac

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, H = size.width(), size.height()
        c.save(); c.resetMatrix()
        fs = min(H * self.fs, fit(res, self.text, 0.80 * W, "print", 0.04))
        x, y = 0.465 * W, H * self.fy
        dtext(c, res, self.text, x + fs * 0.04, y + fs * 0.06, fs, "print", paint((0, 0, 0), 0.85, blur=fs * 0.12), 0.04)
        dtext(c, res, self.text, x, y, fs, "print", paint(CHALK, 0.86), 0.04)
        c.restore()


# ------------------------------------------------------------------ the film
def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    BOARD.make()                                                   # assets/prep/mat.png (once)
    look = dict(LOOKS["night"], board="mat.png", bg=BG, grade=(1.03, 1.0, 0.96), dim=DIM, glow=0.2, vignette=0.6,
                grain=0.02, curve=0.2)
    film = Film(dur, fps=30, look=look)
    mb = MatBoard()
    film.items[film.items.index(film.board)] = mb
    film.board = mb
    kit.use_look("wall")
    kit._cur.update(ink=CHALK, mute=CHALK_M, accent=GOLD, good=GOLD, bad=PINK, dim=DIM)
    film.fade_in, film.fade_out = 0.0, 0.0                         # the last frame IS the first frame: no dip to black
    film.room_tone = [[0, dur]]
    add, cue = film.add, film.cue
    cam = Cam(film, "short")
    res = doc.res()
    veils = []
    ext = {}                                                       # cluster -> [x0, y0, x1, y1] (world px)
    TOP_F, BOT_F, AX, WF = 0.075, 0.645, 0.465, 0.82                # framed blocks: 7.5-64.5 % high, 5-88 % wide

    def grow(key, x0, y0, x1, y1):
        e = ext.setdefault(key, [x0, y0, x1, y1])
        e[0], e[1], e[2], e[3] = min(e[0], x0), min(e[1], y0), max(e[2], x1), max(e[3], y1)

    def frame_box(t, x0, y0, x1, y1, k=1.0, rot=0.0, strength=0.32, light=None, zmax=1.12, radius=None):
        """Camera key that frames world box x0..x1, y0..y1 between TOP_F and BOT_F of the height and between 5 % and
        88 % of the width (centred at AX), zoom capped at zmax, times k (a small push)."""
        w, h = x1 - x0, y1 - y0
        z = min(zmax, WF * kit.FW / w, (BOT_F - TOP_F) * FH / h) * k
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        cam(t, cx, cy, z, rot, radius=radius or 0.42 * FH / z, strength=strength, light=light or (cx, cy),
            at=(TOP_F + BOT_F) / 2, ax=AX)
        return z

    def blk(t, key, **kw):
        x0, y0, x1, y1 = ext[key]
        return frame_box(t, x0 - 70, y0 - 110, x1 + 70, y1 + 70, **kw)

    def ch(key, text, x, y, size, t=-5.0, rgb=CHALK, **k):
        it = add(Chalk(text, x, y, size, t, rgb=rgb, **k))
        if key:
            x0, top, x1, base = it.box(res)
            grow(key, x0, top, x1, base + 0.12 * it._size(res))
        return it

    def note(key, text, x, y, size, t=-5.0, rgb=CHALK_M, **k):
        return ch(key, text, x, y, size, t, rgb=rgb, font="note", **k)

    def slip(key, lines, x, y, t_in=-5.0, **k):
        it = add(Slip(lines, x, y, t_in, **k))
        w, h = it.size(res)
        grow(key, x - w / 2 - 30, y - h / 2 - 30, x + w / 2 + 30, y + h / 2 + 40)
        return it

    def photo(key, pid, x, y, w, rot, t_in, cols):
        pr = add(Print(pid, x, y, w, rot=rot, t_in=t_in, pin=False))
        W_, H_ = pr.outer(res)
        grow(key, x - W_ / 2 - 40, y - H_ / 2 - 40, x + W_ / 2 + 40, y + H_ / 2 + 40)
        for i, (fx, ang) in enumerate(((0.06, 40.0), (0.94, 140.0))):
            px_, py_ = doc.on(pr, fx, 0.05)
            add(Pin(px_, py_, 44, PIN_COLS[cols[i] % len(PIN_COLS)], ang, t_in + 0.25 if t_in > 0 else -5.0))
        return pr, W_, H_

    def veil(key, t_in, pad=500):
        x0, y0, x1, y1 = ext[key]
        v = add(Veil(film, x0 - pad, y0 - pad, x1 + pad, y1 + pad, t_in))
        veils.append(v)
        return v

    GAP = 1150                                                     # between clusters (> the veil's 500 px margin x 2)

    # ============================================================ A  HOOK (frame 0): lines 1, 13
    A0 = -2700
    t_five, t_one, t_how = W(1, "Five") - 0.05, W(1, "One") - 0.05, W(1, "How") - 0.05
    t_back = L(13) + 0.05
    pw = 1580
    ph = pw * doc.meta["P01"]["h"] / doc.meta["P01"]["w"]
    px, py = XL - 1710 + pw / 2, A0 + 60 + ph / 2
    photo("A", "P01", px, py, pw, -1.6, -5.0, (0, 1))
    slip("A", [("SARA BLAKELY", 130, "printb", INK), ("PHOTO: DAVID SHANKBONE, 2012 · CC BY 2.0", 74, "print", INK)],
         px + 30, py + ph / 2 + 200, -5.0, rot=-1.2, pin=PIN_COLS[2])
    xr, wr = XL + 910, 1440                                         # the number column right of the photo
    s5 = min(600, fit(res, F.SAVINGS_TXT, wr, "chalk", 0.01))
    y5 = A0 + 110 + cap_h(res, "chalk", s5)
    ch("A", F.SAVINGS_TXT, xr, y5, s5, -5.0, rgb=CHALK, pulses=(t_five, t_back + 0.75))
    y5n = y5 + 120 + cap_h(res, "note", 165)
    note("A", f"HER SAVINGS, {F.FOUNDED_TXT}", xr, y5n, 165, -5.0, max_w=wr)
    ya0, ya1 = y5n + 110, y5n + 110 + 430
    add(ChalkPath([[(xr, ya0), (xr - 30, (ya0 + ya1) / 2), (xr, ya1)]], -5.0, rgb=GOLD, width=32, arrow=True, curve=True))
    sv = min(900, fit(res, F.VAL_NUM_TXT, wr, "chalk", 0.01))
    yv = ya1 + 140 + cap_h(res, "chalk", sv)
    ch("A", F.VAL_NUM_TXT, xr, yv, sv, -5.0, rgb=GOLD, pulses=(t_one,))
    sb = min(360, fit(res, "BILLION", wr, "chalk", 0.01))
    yb = yv + 110 + cap_h(res, "chalk", sb)
    ch("A", "BILLION", xr, yb, sb, -5.0, rgb=GOLD, pulses=(t_one + 0.1,))
    ysv = yb + 120 + cap_h(res, "note", 150)
    note("A", f"SPANX VALUATION, {F.DEAL_TXT}", xr, ysv, 150, -5.0, max_w=wr)
    shw = min(900, fit(res, "HOW?", 2900, "chalk", 0.01))
    yhow = max(ysv, ext["A"][3]) + 330 + cap_h(res, "chalk", shw)
    ch("A", "HOW?", XL - 20, yhow, shw, -5.0, rgb=PINK, pulses=(t_how,))
    add(Flash(xr, y5 - s5 * 0.4, 1300, t_five, a=0.18, rgb=CHALK))
    add(Flash(xr, yv - sv * 0.4, 1500, t_one, a=0.22))
    add(Flash(XL, yhow - shw * 0.4, 1600, t_how, a=0.2, rgb=PINK))
    eA = ext["A"]
    add(Glow(XL, (eA[1] + eA[3]) / 2, 4300, a=0.07))
    add(Glow(XL - 600, A0 + 900, 2600, a=0.05))

    def a_key(t, k=1.0, rot=-0.3, strength=0.22):
        return blk(t, "A", k=k, rot=rot, strength=strength, light=(XL, (eA[1] + eA[3]) / 2), zmax=0.98)

    zA = a_key(0.0)
    a_key(t_one + 0.2, k=1.006, rot=-0.2)
    a_key(E(1) + 0.15, k=1.012, rot=-0.1, strength=0.26)

    # ============================================================ B  FAX MACHINES (line 2)
    B0 = eA[3] + GAP
    t2 = L(2)
    t_fax, t_7 = W(2, "fax") - 0.05, W(2, "seven") - 0.05
    pw2 = 2560
    ph2 = pw2 * doc.meta["P02"]["h"] / doc.meta["P02"]["w"]
    px2, py2 = XL - 120, B0 + 60 + ph2 / 2
    photo("B", "P02", px2, py2, pw2, 1.3, t2 - 0.15, (3, 0))
    slip("B", [("A FAX MACHINE (ILLUSTRATION)", 100, "printb", INK), ("PHOTO: YORTW · CC BY 2.0", 78, "print", INK)],
         px2 + 620, py2 + ph2 / 2 + 40, t2 + 0.25, rot=-2.0, pin=PIN_COLS[1])
    s7 = min(820, fit(res, F.FAX_TXT, 2700, "chalk", 0.01))
    y7 = py2 + ph2 / 2 + 300 + cap_h(res, "chalk", s7)
    x7 = XL - 60
    ch("B", F.FAX_TXT, x7, y7, s7, t_7, rgb=CHALK, hit=0.35, q_from=t2 + 0.1)
    yd = y7 + 140 + cap_h(res, "note", 280)
    note("B", "DOOR TO DOOR", x7, yd, 280, t_fax, rgb=GOLD)
    add(ChalkPath([[(x7 - 900, yd + 80), (x7 + 900, yd + 60)]], t_fax + 0.3, rgb=GOLD, width=20, dur=0.25))
    slip("B", [("CNBC, APR 2019 · FORTUNE, SEPT 2025", 96, "print", INK)], x7, yd + 290, t_7 + 0.25, rot=1.0,
         pin=PIN_COLS[4])
    add(Flash(x7, y7 - s7 * 0.4, 1500, t_7, a=0.2, rgb=CHALK))
    eB = ext["B"]
    add(Glow(XL, (eB[1] + eB[3]) / 2, 4300, a=0.07))
    blk(t2 + 0.3, "B", k=0.99, rot=0.3, light=(px2, py2))
    blk(t_fax + 0.15, "B", k=1.0, rot=0.15, light=(px2, py2 + 400))
    blk(t_7 + 0.2, "B", k=1.01, rot=0.0, light=(x7, y7), strength=0.34)
    blk(E(2) + 0.1, "B", k=1.02, rot=-0.1, light=(x7, y7), strength=0.34)
    veil("A", t2 + 0.1)

    # ============================================================ C  THE PATTERN (lines 3, 4)
    t3, t4 = L(3), L(4)
    t_prob, t_white = W(3, "problem") - 0.05, W(3, "white") - 0.05
    t_fix, t_cut, t_offw = W(3, "fix") - 0.05, W(3, "cut") - 0.05, W(3, "off") - 0.05
    t_2000, t_sav = W(4, "two") - 0.05, W(4, "savings") - 0.05
    C0 = eB[3] + GAP
    pcx, ptop = XL - 760, C0 + 160
    t_c0, t_c1 = t_cut + 0.05, t_offw + 0.05
    pat = add(PantyPattern(pcx, ptop, t_in=t3 - 0.2, t_c0=t_c0, t_c1=t_c1, t_off=t_offw + 0.12))
    y_cut = ptop + pat.ANKLE
    grow("C", pcx - pat.W / 2 - 200, ptop - 160, pcx + pat.W / 2 + 200, y_cut + pat.FOOT + 300 + 160)
    shx_rest, shy_rest = pcx + 1280, y_cut + 760

    def shears_pos(t):
        if t < t_c0:
            u = ease_out_cubic(ramp(t, t_fix, t_c0 - t_fix))
            return pcx + pat.cut_x0 - 900 * (1 - u), y_cut + 160 * (1 - u), -8 * (1 - u)
        if t < t_c1 + 0.1:
            return pcx + pat.cut_x(t), y_cut, 0.0
        u = ease_in_out(ramp(t, t_c1 + 0.1, 0.6))
        x1_, y1_ = pcx + pat.cut_x1, y_cut
        return x1_ + (shx_rest - x1_) * u, y1_ + (shy_rest - y1_) * u, 22.0 * u
    add(Shears(shears_pos, t_in=t_fix, snips=(t_c0 + 0.12, (t_c0 + t_c1) / 2, t_c1 - 0.05)))
    for (x, y, cidx, ang) in ((pcx - 600, ptop + 70, 0, 40), (pcx + 600, ptop + 70, 2, 140), (pcx, ptop + 1080, 1, 90)):
        add(Pin(x, y, 42, PIN_COLS[cidx], ang, t3 - 0.05))
    xrt, wrt = XL + 1060, 1300                                      # labels right of the pattern
    sp_ = min(380, fit(res, "THE PROBLEM", wrt, "chalk", 0.01))
    yp = ptop + 60 + cap_h(res, "chalk", sp_)
    ch("C", "THE PROBLEM", xrt, yp, sp_, t_prob, rgb=PINK, write=0.35)
    yw = yp + 140 + cap_h(res, "note", 300)
    note("C", "WHITE PANTS", xrt, yw, min(300, fit(res, "WHITE PANTS", wrt, "note", 0.01)), t_white, rgb=CHALK, write=0.3)
    slip("C", [("CNBC, APR 2019", 100, "print", INK)], xrt, yw + 230, t_white + 0.25, rot=-1.5, pin=PIN_COLS[3])
    s20 = min(700, fit(res, F.FOUNDED_TXT, wrt, "chalk", 0.01))
    y20 = ptop + 1350 + cap_h(res, "chalk", s20)
    ch("C", F.FOUNDED_TXT, xrt, y20, s20, t_2000, rgb=GOLD, hit=0.35)
    y29 = y20 + 140 + cap_h(res, "note", 300)
    note("C", F.AGE0_TXT, xrt, y29, 300, t_2000 + 0.15, rgb=CHALK)
    slip("C", [("CNN, OCT 2021 · FORTUNE, SEPT 2025", 84, "print", INK)], xrt - 40, y29 + 230, t_2000 + 0.35, rot=1.2,
         pin=PIN_COLS[4])
    sfix = min(330, fit(res, "THE FIX", 1150, "chalk", 0.01))
    xfix = pcx + pat.W / 2 + 160
    yfix = y_cut - 150
    fx_ = ch("C", "THE FIX", xfix, yfix, sfix, t_fix, rgb=CHALK, write=0.3, align="left")
    fx0 = fx_.box(res)[0]
    add(ChalkPath([[(fx0 - 30, yfix - sfix * 0.35), (fx0 - 160, yfix - 40), (pcx + pat.W / 2 - 140, y_cut - 50)]],
                  t_fix + 0.25, rgb=CHALK, width=22, dur=0.3, arrow=True, curve=True))
    assert yfix - cap_h(res, "chalk", sfix) > y29 + 400, "THE FIX runs into AGE 29's slip"
    slip("C", [(F.SAVINGS_TXT, 300, "printb", INK), ("HER SAVINGS", 110, "print", INK)], pcx + 30, ptop + 1560, t_sav - 0.2,
         rot=-4.0, pin=PIN_COLS[0], pin_side=1)
    add(Flash(xrt, y20 - s20 * 0.4, 1300, t_2000, a=0.2))
    eC = ext["C"]
    add(Glow(XL, (eC[1] + eC[3]) / 2, 4600, a=0.07))
    blk(t3 + 0.3, "C", k=0.99, rot=-0.3, light=(XL, ptop + 900), strength=0.3)
    blk(t_white + 0.1, "C", k=1.0, rot=-0.2, light=(XL, ptop + 900), strength=0.32)
    blk(t_white + 0.45, "C", k=1.005, rot=-0.1, light=(XL, ptop + 1200), strength=0.32)
    # push in on the ankles for the cut: the pattern's ankles and THE FIX
    cx0, cx1 = pcx - 760, fx_.box(res)[2] + 80
    cy0, cy1 = y_cut - 960, y_cut + pat.FOOT + 520
    frame_box(t_fix + 0.2, cx0, cy0, cx1, cy1, rot=0.3, strength=0.36, light=(pcx + 200, y_cut), zmax=1.3)
    frame_box(t_offw + 0.1, cx0, cy0, cx1, cy1, k=1.015, rot=0.15, strength=0.36, light=(pcx + 200, y_cut + 200), zmax=1.3)
    frame_box(E(3) + 0.05, cx0, cy0, cx1, cy1, k=1.025, rot=0.0, strength=0.36, light=(pcx + 200, y_cut + 250), zmax=1.3)
    # line 4: back out to the whole pattern
    blk(t4 + 0.3, "C", k=0.99, rot=0.2, light=(XL - 200, ptop + 1600), strength=0.3)
    blk(t_sav + 0.2, "C", k=1.0, rot=0.1, light=(pcx + 300, ptop + 1500), strength=0.32)
    blk(E(4) + 0.1, "C", k=1.01, rot=0.0, light=(pcx + 300, ptop + 1500), strength=0.32)
    veil("B", t3 + 0.05)

    # ============================================================ D  THE MILLS (line 5)
    t5 = L(5)
    t_no, t_one5, t_made, t_proto = W(5, "no") - 0.05, W(5, "one") - 0.05, W(5, "made") - 0.05, W(5, "prototype") - 0.05
    D0 = eC[3] + GAP
    srej = 220
    yrej = D0 + cap_h(res, "note", srej)
    note("D", "AFTER MULTIPLE REJECTIONS", XL - 60, yrej, srej, t_no + 0.3, rgb=CHALK, max_w=3000)
    slip("D", [("FORTUNE, SEPT 2025", 96, "print", INK)], XL + 1050, yrej + 190, t_no + 0.5, rot=1.5, pin=PIN_COLS[1])
    cw_, chh = 2050, 1420
    pxl, pyl = XL - 600, yrej + 380 + chh / 2
    add(SwatchPile(pxl, pyl, cw_, chh, rot=-4.0, t_in=t5 - 0.2))
    grow("D", pxl - cw_ / 2 - 150, pyl - chh / 2 - 120, pxl + cw_ / 2 + 80, pyl + chh / 2 + 200)
    add(Stamp("NO", pxl + 30, pyl + 110, 430, rot=-12, t_in=t_no, rgb=RED_STAMP))
    pxr, pyr = XL + 560, pyl + 1050
    add(SwatchCard(pxl, pyl + 60, -4.0, pxr, pyr, 5.0, cw_, chh, t_one5 - 0.05, dur=0.45))
    grow("D", pxr - cw_ / 2 - 120, pyr - chh / 2 - 120, pxr + cw_ / 2 + 120, pyr + chh / 2 + 160)
    add(Stamp("YES", pxr, pyr + 110, 390, rot=8, t_in=t_made + 0.05, rgb=GREEN_STAMP))
    spro = min(420, fit(res, "PROTOTYPE", 2000, "chalk", 0.01))
    ypro = pyr + chh / 2 + 230 + cap_h(res, "chalk", spro)
    ch("D", "PROTOTYPE", pxr - 100, ypro, spro, t_proto, rgb=GOLD, write=0.35)
    eD = ext["D"]
    add(Glow(XL, (eD[1] + eD[3]) / 2, 4300, a=0.07))
    blk(t5 + 0.3, "D", k=0.99, rot=0.3, light=(pxl, pyl))
    blk(t_no + 0.2, "D", k=1.0, rot=0.2, light=(pxl, pyl), strength=0.34)
    blk(t_proto + 0.15, "D", k=1.01, rot=0.0, light=(pxr, pyr), strength=0.34)
    blk(E(5) + 0.05, "D", k=1.015, rot=-0.05, light=(pxr, pyr), strength=0.34)
    veil("C", t5 + 0.05)

    # ============================================================ D2  OPRAH (line 6)
    t6 = L(6)
    t_nov, t_oprah = W(6, "November") - 0.05, W(6, "Oprah") - 0.05
    D20 = eD[3] + GAP
    tvw = 2150
    tvx, tvy = XL - 150, D20 + 0.55 * tvw * 0.75 + 0.39 * tvw
    tv = add(Television(tvx, tvy, tvw, t_in=t6 - 0.3, t_on=t_nov - 0.1, rot=-3.0))
    grow("D2", tvx - tvw / 2 - 80, D20 - 60, tvx + tvw / 2 + 80, tvy + tv.h / 2 + 90)
    add(Glow(tvx, tvy, 3200, a=0.16, rgb=TV_BLUE, t_in=t_nov, flicker=0.12))
    snov = min(700, fit(res, F.OPRAH_TXT, 2700, "chalk", 0.01))
    ynov = tvy + tv.h / 2 + 260 + cap_h(res, "chalk", snov)
    ch("D2", F.OPRAH_TXT, XL - 60, ynov, snov, t_nov, rgb=GOLD, hit=0.35)
    sop = min(420, fit(res, "ON OPRAH", 2400, "chalk", 0.01))
    yop = ynov + 150 + cap_h(res, "chalk", sop)
    ch("D2", "ON OPRAH", XL - 60, yop, sop, t_oprah, rgb=CHALK, write=0.3)
    slip("D2", [("FORTUNE, SEPT 2025", 96, "print", INK)], XL - 60, yop + 230, t_oprah + 0.3, rot=1.5, pin=PIN_COLS[2])
    eD2 = ext["D2"]
    add(Glow(XL, (eD2[1] + eD2[3]) / 2, 4300, a=0.06))
    blk(t6 + 0.3, "D2", k=0.99, rot=-0.3, light=(tvx, tvy), strength=0.34)
    blk(t_oprah + 0.1, "D2", k=1.01, rot=-0.15, light=(tvx, tvy + 400), strength=0.34)
    blk(E(6) + 0.05, "D2", k=1.02, rot=0.0, light=(tvx, tvy + 500), strength=0.34)
    veil("D", t6 + 0.05)

    # ============================================================ E  REPORTED SALES (line 7), right column, bottom
    t7 = L(7)
    t_four, t_y1, t_ten = W(7, "four") - 0.05, W(7, "year") - 0.05, W(7, "ten") - 0.05
    x0e = grid(XR - 1250)
    sq_top = grid((eD2[1] + eD2[3]) / 2 - 1450)                      # level with the TV: a flat whip right
    ssq = 230
    add(ChalkPath([[(x0e, sq_top), (x0e + INCH, sq_top), (x0e + INCH, sq_top + INCH), (x0e, sq_top + INCH), (x0e, sq_top)]],
                  t7 + 0.25, rgb=CHALK, width=18, dur=0.35))
    note("E", "1 SQUARE = $1M", x0e + INCH + 90, sq_top + INCH / 2 + cap_h(res, "note", ssq) / 2, ssq, t7 + 0.3, rgb=CHALK,
         align="left")
    grow("E", x0e - 30, sq_top - 30, x0e + INCH, sq_top + INCH + 30)
    ry1 = sq_top + 4 * INCH                                         # row 1 (YEAR 1): top edge on the grid
    ry2 = ry1 + 4 * INCH                                            # row 2 (YEAR 2)
    eh = INCH * 0.86
    off_e = (INCH - eh) / 2
    add(Elastic(x0e, ry1 + off_e, F.Y1_SQ * INCH, t7 + 0.25, dur=0.6))
    add(Elastic(x0e, ry2 + off_e, F.Y2_SQ * INCH, t_y1 + 0.3, dur=max(0.6, t_ten - t_y1 - 0.4)))
    grow("E", x0e - 40, ry1, x0e + F.Y2_SQ * INCH + 40, ry2 + INCH + 30)
    sy_ = 230
    note("E", "YEAR 1", x0e + 10, ry1 - 80, sy_, t7 + 0.25, rgb=CHALK, align="left", write=0.25)
    note("E", "YEAR 2", x0e + 10, ry2 - 80, sy_, t_y1 + 0.3, rgb=CHALK, align="left", write=0.25)
    sv1 = 430
    ch("E", F.Y1_TXT, x0e + F.Y1_SQ * INCH + 130, ry1 + INCH / 2 + cap_h(res, "chalk", sv1) / 2, sv1, t_four, rgb=GOLD,
       hit=0.3, align="left", q_from=t7 + 0.4)
    ch("E", F.Y2_TXT, x0e + F.Y2_SQ * INCH, ry2 - 80, sv1 * 1.25, t_ten, rgb=GOLD, hit=0.4, align="right", q_from=t_y1 + 0.3)
    slip("E", [("REPORTED · SPANX IS PRIVATE, NOT AUDITED", 100, "printb", INK), ("FORTUNE, SEPT 2025", 84, "print", INK)],
         x0e + 1280, ry2 + INCH + 300, t7 + 0.5, rot=-1.0, pin=PIN_COLS[0])
    eE = ext["E"]
    add(Flash(x0e + F.Y2_SQ * INCH - 400, ry2 - 300, 1200, t_ten, a=0.2))
    add(Glow(XR, (eE[1] + eE[3]) / 2, 4300, a=0.07))
    blk(t7 + 0.35, "E", k=0.99, rot=0.25, light=(x0e + 1300, ry1 + 400), strength=0.3, zmax=1.25)
    blk(t_four + 0.2, "E", k=1.0, rot=0.15, light=(x0e + 1300, ry1 + 400), strength=0.32, zmax=1.25)
    blk(t_ten + 0.15, "E", k=1.01, rot=0.0, light=(x0e + 1500, ry2), strength=0.32, zmax=1.25)
    blk(E(7) + 0.05, "E", k=1.015, rot=-0.05, light=(x0e + 1500, ry2), strength=0.32, zmax=1.25)
    veil("D2", t7 + 0.05)

    # ============================================================ F  FORBES 2012 (line 8) + 100% OWNED (line 9)
    t8, t9 = L(8), L(9)
    t_12, t_forbes, t_young, t_bill = (W(8, "twelve") - 0.05, W(8, "Forbes") - 0.05, W(8, "youngest") - 0.05,
                                       W(8, "billionaire") - 0.05)
    t_all, t_debt, t_inv = W(9, "all") - 0.05, W(9, "debt") - 0.05, W(9, "investors") - 0.05
    F1 = eE[1] - GAP
    x0t = grid(XR - 1600)
    x12 = x0t + F.TAPE_INCHES * INCH
    s_age = 230
    y_age = F1 - 40
    note("F", F.AGE0_TXT, x0t + 10, y_age, s_age, t8 - 0.2, rgb=CHALK_M, align="left")
    note("F", F.AGE1_TXT, x12 + 40, y_age, s_age, t_young, rgb=CHALK, align="right")
    s_y = 340
    y_ylab = y_age - cap_h(res, "note", s_age) - 120
    ch("F", F.FOUNDED_TXT, x0t + 10, y_ylab, s_y, t8 - 0.25, rgb=CHALK, align="left", hit=0.15)
    ch("F", F.FORBES_TXT, x12 + 40, y_ylab, s_y * 1.35, t_12, rgb=GOLD, align="right", hit=0.35)
    yt = grid(y_ylab - cap_h(res, "chalk", s_y * 1.35) - 330) + INCH / 2     # the tape's centre line
    tape = add(Tape(x0t, yt, F.TAPE_INCHES, t8 - 0.3, dur=max(0.5, t_12 - t8 + 0.15)))
    grow("F", x0t - 60, yt - tape.h / 2, x12 + INCH * 0.9, yt + tape.h / 2)
    yb_ = yt - tape.h / 2 - 90
    add(ChalkPath([[(x0t + 20, yb_ + 30), (x0t + 20, yb_ - 60), (x12 - 10, yb_ - 60), (x12 - 10, yb_ + 30)]], t_12 + 0.1,
                  rgb=CHALK, width=18, dur=0.3))
    s12 = 300
    y12 = yb_ - 150
    ch("F", F.SPAN_TXT, (x0t + x12) / 2, y12, s12, t_12 + 0.25, rgb=CHALK, hit=0.15)
    s_bil = min(560, fit(res, "BILLIONAIRE*", 3050, "chalk", 0.01))
    y_bil = y12 - cap_h(res, "chalk", s12) - 230
    ch("F", "BILLIONAIRE*", (x0t + x12) / 2, y_bil, s_bil, t_bill, rgb=GOLD, write=0.4)
    y_fb = y_bil - cap_h(res, "chalk", s_bil) - 170
    note("F", "FORBES, 2012", (x0t + x12) / 2, y_fb, 240, t_forbes, rgb=CHALK, write=0.3)
    F_low0 = ext["F"][1]
    clw, clh = 2700, 1500
    clx, cly = (x0t + x12) / 2 + 80, F_low0 - 420 - clh / 2
    lab = add(CareLabel(clx, cly, clw, clh,
                        [(F.OWNED_TXT, 400, "satin", INK), ("OWNED", 170, "satin", INK), ("NO DEBT", 150, "satin", INK),
                         ("NO OUTSIDE INVESTMENT", 150, "satin", INK)],
                        t_all - 0.3, rot=-2.0, gaps=[0.0, 0.35, 0.9, 0.5]))
    grow("F", clx - clw / 2 - 60, cly - clh / 2 - 60, clx + clw / 2 + 60, cly + clh / 2 + 60)
    ly = lab.line_y(res)
    ws = [text_width(res, s_, z_, f_, 0.04) for s_, z_, f_, _ in lab.lines]
    for (i, tt) in ((2, t_debt), (3, t_inv)):
        lx = clx - ws[i] / 2 - 120
        lyy = cly + ly[i] - 45
        add(ChalkPath([[(lx - 70, lyy - 10), (lx - 25, lyy + 45), (lx + 60, lyy - 80)]], tt, rgb=GOLD, width=24, dur=0.2))
    slip("F", [("THE WEEK, 2012, CITING FORBES", 90, "print", INK)], clx + 520, cly + clh / 2 + 10, t_all + 0.3, rot=1.5,
         pin=PIN_COLS[3])
    eF = ext["F"]
    add(Flash((x0t + x12) / 2, y_bil - s_bil * 0.4, 1800, t_bill, a=0.2))
    add(Flash(x12 - 300, y_ylab - 150, 900, t_12, a=0.2))
    add(Glow(XR, (eF[1] + eF[3]) / 2, 4600, a=0.07))
    lowF = [eF[0] - 60, F_low0 - 1900, eF[2] + 60, eF[3] + 60]      # line 8: the tape block low in the frame
    frame_box(t8 + 0.3, *lowF, k=0.99, rot=0.3, light=((x0t + x12) / 2, yt), strength=0.3, zmax=1.0)
    frame_box(t_forbes + 0.2, *lowF, k=1.0, rot=0.2, light=((x0t + x12) / 2, yt), strength=0.32, zmax=1.0)
    frame_box(t_young + 0.1, *lowF, k=1.005, rot=0.1, light=((x0t + x12) / 2, y_bil + 300), strength=0.32, zmax=1.0)
    frame_box(t_bill + 0.3, *lowF, k=1.01, rot=0.0, light=((x0t + x12) / 2, y_bil), strength=0.32, zmax=1.0)
    blk(t9 + 0.35, "F", k=0.995, rot=-0.15, light=(clx, cly + 300), strength=0.32, zmax=1.0)
    blk(t_debt + 0.1, "F", k=1.0, rot=-0.08, light=(clx, cly + 200), strength=0.34, zmax=1.0)
    blk(E(9) + 0.05, "F", k=1.01, rot=0.0, light=(clx, cly + 200), strength=0.34, zmax=1.0)
    veil("E", t8 + 0.05)

    # ============================================================ G  2020: BELOW $1 BILLION (line 10)
    t10 = L(10)
    t_est, t_fort, t_below, t_2020 = (W(10, "Estimates") - 0.05, W(10, "Fortune") - 0.05, W(10, "below") - 0.05,
                                      W(10, "twenty") - 0.05)
    G1 = eF[1] - GAP
    xh0, xh1 = XR - 1500, XR + 1500
    snw = 230
    ynw = G1 - 40
    note("G", "HER NET WORTH, PER FORTUNE", XR + 60, ynw, snw, t_fort + 0.05, rgb=CHALK, max_w=2900)
    s2020 = 640
    y2020 = ynw - cap_h(res, "note", snw) - 150
    xa = XR + 760
    ch("G", F.DIP_TXT, xa - 60, y2020, s2020, t_2020, rgb=GOLD, hit=0.3)
    yh = y2020 - cap_h(res, "chalk", s2020) - 420                   # the hem line
    add(HemLine(xh0, xh1, yh, t_est + 0.25, dur=0.5))
    grow("G", xh0 - 40, yh - 40, xh1 + 40, yh + 40)
    sl = 300
    ch("G", F.LINE_TXT, xh0 + 20, yh - 90, sl, t_est + 0.4, rgb=CHALK, align="left")
    add(ChalkPath([[(xa - 420, yh - 520), (xa - 200, yh - 200), (xa - 60, yh + 330)]], t_below, rgb=PINK, width=30, dur=0.35,
                  arrow=True, curve=True))
    grow("G", xa - 500, yh - 560, xa + 100, yh + 360)
    s_est = min(460, fit(res, "*AN ESTIMATE", 2900, "chalk", 0.01))
    y_est = yh - 90 - cap_h(res, "chalk", sl) - 330
    ch("G", "*AN ESTIMATE", XR - 100, y_est, s_est, t_est, rgb=PINK, write=0.4)
    eG = ext["G"]
    add(Flash(xa - 60, y2020 - s2020 * 0.4, 1200, t_2020, a=0.2))
    add(Glow(XR, (eG[1] + eG[3]) / 2, 4300, a=0.07))
    blk(t10 + 0.3, "G", k=0.99, rot=-0.25, light=(XR, yh), strength=0.3)
    blk(t_below + 0.15, "G", k=1.0, rot=-0.1, light=(xa, yh + 200), strength=0.34)
    blk(E(10) + 0.05, "G", k=1.01, rot=0.0, light=(xa + 300, y2020), strength=0.34)
    veil("F", t10 + 0.05)

    # ============================================================ G2  BLACKSTONE (line 11)
    t11 = L(11)
    t_black, t_ctrl, t_val, t_onept = (W(11, "Blackstone") - 0.05, W(11, "control") - 0.05, W(11, "valuing") - 0.05,
                                       W(11, "one point") - 0.05)
    G21 = eG[1] - GAP
    s_sl = 100
    yslip = G21 - 260
    slip("G2", [("PRICE NOT DISCLOSED", 118, "printb", INK), ("SHE KEPT A SIGNIFICANT STAKE", 118, "printb", INK),
                ("REUTERS VIA CNBC · CNN BUSINESS, OCT 2021", 84, "print", INK)], XR + 300, yslip, t_onept + 0.3, rot=-0.8,
         pin=PIN_COLS[0])
    sval = min(700, fit(res, F.VAL_TXT, 3050, "chalk", 0.01))
    yvl = yslip - 300 - 120
    note("G2", "VALUATION", XR + 60, yvl, 250, t_val, rgb=CHALK)
    yval = yvl - cap_h(res, "note", 250) - 150
    ch("G2", F.VAL_TXT, XR + 60, yval, sval, t_onept, rgb=GOLD, hit=0.45, q_from=t11 + 0.3)
    pw3 = 2650
    ph3 = pw3 * doc.meta["P03"]["h"] / doc.meta["P03"]["w"]
    px3, py3 = XR - 40, yval - cap_h(res, "chalk", sval) - 330 - ph3 / 2
    photo("G2", "P03", px3, py3, pw3, -1.2, t11 - 0.2, (2, 4))
    slip("G2", [("A SPANX STORE", 92, "printb", INK), ("PHOTO: JEEPERSMEDIA · CC BY 2.0", 72, "print", INK)],
         px3 - 760, py3 + ph3 / 2 + 50, t11 + 0.2, rot=2.0, pin=PIN_COLS[1])
    sms = 230
    y_ms = py3 - ph3 / 2 - 150
    note("G2", "MAJORITY STAKE", XR + 60, y_ms, sms, t_ctrl, rgb=CHALK)
    sbl = min(400, fit(res, f"{F.DEAL_TXT} · BLACKSTONE", 3000, "chalk", 0.01))
    y_bl = y_ms - cap_h(res, "note", sms) - 140
    ch("G2", f"{F.DEAL_TXT} · BLACKSTONE", XR + 60, y_bl, sbl, t_black, rgb=CHALK, hit=0.2)
    eG2 = ext["G2"]
    add(Flash(XR + 60, yval - sval * 0.4, 1800, t_onept, a=0.22))
    add(Glow(XR, (eG2[1] + eG2[3]) / 2, 4600, a=0.07))
    blk(t11 + 0.3, "G2", k=0.99, rot=0.3, light=(px3, py3), strength=0.3)
    blk(t_val + 0.1, "G2", k=1.0, rot=0.15, light=(XR, yval - 300), strength=0.32)
    blk(t_onept + 0.15, "G2", k=1.01, rot=0.0, light=(XR + 60, yval), strength=0.34)
    blk(E(11) + 0.05, "G2", k=1.008, rot=-0.05, light=(XR + 60, yval), strength=0.34)
    veil("G", t11 + 0.05)

    # ============================================================ H  THE LESSON (line 12)
    t12 = L(12)
    t_les, t_test, t_cheap, t_prob12, t_act = (W(12, "lesson") - 0.05, W(12, "test") - 0.05, W(12, "cheap") - 0.05,
                                               W(12, "problem") - 0.05, W(12, "actually") - 0.05)
    H1 = eG2[1] - GAP
    s_l3 = min(600, fit(res, "THEN SPEND BIG.", 3000, "chalk", 0.01))
    y_l3 = H1 - 60
    s_l2 = min(300, fit(res, "ON A PROBLEM YOU HAVE", 3000, "note", 0.01))
    y_l2 = y_l3 - cap_h(res, "chalk", s_l3) - 220
    s_l1 = min(660, fit(res, "TEST IT CHEAP.", 3000, "chalk", 0.01))
    y_l1 = y_l2 - cap_h(res, "note", s_l2) - 220
    ch("H", "THEN SPEND BIG.", XR, y_l3, s_l3, t_act, rgb=GOLD, write=0.4)
    note("H", "ON A PROBLEM YOU HAVE", XR, y_l2, s_l2, t_prob12, rgb=PINK, write=0.35)
    ch("H", "TEST IT CHEAP.", XR, y_l1, s_l1, t_test, rgb=CHALK, write=0.4)
    k_sh = 1.45
    shx, shy = XR + 420, y_l1 - cap_h(res, "chalk", s_l1) - 450
    add(Shears(lambda t: (shx, shy, -10.0), t_in=t12 - 0.25, snips=(t_cheap,), scale=k_sh))
    grow("H", shx - 820 * k_sh, shy - 300 * k_sh, shx + 760 * k_sh, shy + 120 * k_sh)
    note("H", "THE LESSON", XR - 1350, shy - 420, 260, t_les, rgb=CHALK_M, align="left", write=0.3)
    eH = ext["H"]
    add(Glow(XR, (eH[1] + eH[3]) / 2, 4300, a=0.07))
    blk(t12 + 0.3, "H", k=0.99, rot=0.25, light=(XR, (eH[1] + eH[3]) / 2))
    blk(t_cheap + 0.1, "H", k=1.0, rot=0.1, light=(XR, y_l1), strength=0.32)
    blk(E(12) + 0.05, "H", k=1.01, rot=0.0, light=(XR, y_l2), strength=0.32)
    veil("G2", t12 + 0.05)

    # props in the gutter between the columns, which only the whips pass over
    add(Pincushion(0.0, (ext["D2"][1] + ext["D2"][3]) / 2 - 300, 420))
    add(Spool(230.0, (ext["H"][1] + ext["A"][3]) / 2 + 200, 760, rot=-24))

    # no two clusters of a column may come closer than GAP (the veils' margins would dim a neighbour)
    for col_ in (("A", "B", "C", "D", "D2"), ("H", "G2", "G", "F", "E")):
        for a_, b_ in zip(col_, col_[1:]):
            assert ext[b_][1] - ext[a_][3] >= GAP - 150, (a_, b_, ext[a_], ext[b_])
    for k_, e_ in ext.items():
        assert e_[2] - e_[0] < 3700, (k_, e_[2] - e_[0])

    # ============================================================ the loop: a whip back to the frame-0 key
    for v in veils:
        v.t_out = t_back - 0.25
    a_key(t_back + 0.75, k=1.012, rot=-0.25)
    a_key(dur - 0.45, k=1.003, rot=-0.3)
    a_key(dur, k=1.0, rot=-0.3)                                    # == the frame-0 key: the Short loops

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
    add(SourceLine(F.SOURCES_LINE))
    cue("boom", t_nov - 0.05, 0.3)
    cue("riser", t10 - 0.9, 0.14, dur=0.8)
    cue("shimmer", t_onept, 0.2)
    cue("shimmer", t_bill, 0.16)
    film._zA = zA
    film._layout = {k: tuple(round(v) for v in e) for k, e in ext.items()}
    film._timing_report = T.report()
    return film
