"""110 NO-COST EMI: WHO REALLY PAYS THE INTEREST?  Vertical Short (1080x1920) on this film's own board, THE WEIGH-HOUSE
WALL (make_board.py): the camera faces a wall of hand-made indigo glazed tiles, each fired a little differently,
under a warm brass lamp. Everything on it belongs to an old weigh-house, the room where a price is settled: a big brass
merchant's BALANCE hanging from a wrought-iron bracket (pans on chains, a pointer over a brass dial), brass WEIGHTS
with the rupees engraved in them, red-painted cast-iron WEIGHTS for what the buyer pays, vitreous ENAMEL SIGNS hung
on chains (cream with blue and red letters, or red with cream), MANILA TAGS on string with rubber-stamped words, a
photo in a bulldog clip, a hardboard CLIPBOARD with a typed circular (a recreation) and a printed WEIGH TICKET. One
colour per meaning, kept the whole film: BRASS = the interest and the brand's discount that cancels it; RED (painted
iron, red enamel, red ink) = what the buyer pays on top or what the claim hides; cream and blue = everything else.

Remake of 045_no_cost_emi: every figure comes from facts.py (the old spec's constants and asserts, plus checks of every
string shown); script.json fact_notes maps them line by line. Nothing was researched again. Figures arrive whole: a
weight drops into a pan with its rupees already engraved, a stamp lands, a tag is hung, or question marks stand in
until the word is spoken (q_from). No frame shows a passing number.

    left column (x = XL, going down)                    right column (x = XR, going up)
    A  HOOK (frame 0; lines 1, 13): the 0% INTEREST       E  THE CHECK (lines 11-12): enamel sign, weigh ticket
       sign dragged askew by a ₹1,386 weight; WHO PAYS?
    B  THE EXAMPLE (lines 2-3): photo in a clip, the      D  RBI, 2013 (line 10): clipboard, typed circular
       price tag ₹35,000 / ≈ $375, stamps 6 MONTHLY          (a recreation), the quote highlighted
       EMIs, 14% PER YEAR
    C  THE BALANCE (lines 4-9): interest ₹1,386 left, the brand's discount ₹1,386 right (level); the six payments
       below (line 6); THE CATCH, the GST and the fee weights tip it to the buyer's side (lines 7-9)

Camera: down the left column A-B-C (a dip below the balance for line 6 and back), a whip up-right to D, up to E, and a
level whip left onto the frame-0 key of A (line 13): the last frame is the first frame, so the Short loops.

World units are 4K px at zoom 1; a vertical frame at zoom z shows 3840/z x 6827/z. Every block is framed between 7.5 %
and 64.5 % of the height (clear of the player's top icons, the source line at 68.7 % and the caption band), inside the
left 88 % and 5 % in from the left; kit.CaptionBand redraws the tiles below 70 %. Every time comes from the voice
(kit.Timing + audio/words.json).

Items written here: TileBoard, Veil, Glow, Flash, SourceLine (the last four after 109), Hook, EnamelSign (hangs from
one hook on a V of chain, swings in, can be dragged askew), HangWeight (a brass weight hooked to a sign's corner),
Balance (bracket, dial, pointer, beam, chains, pans, the weights that drop into them, tilting with damped swings), Tag
(a manila tag on a string, with printed lines and rubber stamps), PayRow (six tags on a string), BrassPlate, PhotoClip
(a print in a bulldog clip), Clipboard (the typed circular, a recreation, with highlighter and red pencil), Ticket (the
weigh ticket whose rows print on), Conduit (an iron pipe in the gutter), Lamp (a brass wall lamp).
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
from engine import (LOOKS, SAMPLING, Board, Film, Item, clamp, ease_in_out,  # noqa: E402
                    ease_out_back, ease_out_cubic, paint, partial_path, ramp, rot_point, text_width, tile_image)

# ------------------------------------------------------------------ the look
CREAM = (241, 233, 212)          # enamel cream, paper
CREAM_D = (214, 204, 180)
E_RED = (186, 34, 30)            # enamel red (ground or letters)
E_BLUE = (24, 48, 112)           # enamel blue letters and borders
BRASS = (204, 158, 70)
BRASS_HI = (255, 230, 158)
BRASS_LO = (104, 70, 24)
ENGRAVE = (54, 33, 10)
IRON = (38, 36, 38)
IRON_HI = (96, 92, 94)
PAINT_RED = (192, 46, 34)        # paint on the cast-iron weights: what the buyer pays
MANILA = (222, 194, 138)
MANILA_D = (178, 146, 92)
INK = (38, 28, 22)               # stamp ink, dark
INK_RED = (184, 34, 26)          # red stamp ink
INK_BLUE = (30, 58, 140)         # blue stamp ink
STRING = (232, 222, 196)
PAPER = (246, 243, 234)
HILITE = (255, 222, 60)
PENCIL = (200, 40, 30)
STEEL = (200, 204, 210)
WARM = (255, 214, 160)
GOLD_T = (250, 208, 96)          # gold type on the tiles (rare)
BG = (3, 5, 12)
DIM = (2, 3, 9)

XL, XR = -2600.0, 2600.0         # the two columns
FH = kit.FORMATS["short"]["fh"]
TILE = BOARD.TILE


# ------------------------------------------------------------------ helpers
def dtext(c, res, text, x, y, size, font, p, track=0.0, align="center"):
    """draw_text with any paint (shader, blur, blend) and letter tracking. Returns the width."""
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


def shader_paint(shader, a=1.0):
    p = skia.Paint(AntiAlias=True)
    p.setShader(shader)
    p.setAlphaf(clamp(a))
    return p


def lin(p0, p1, cols, pos=None):
    return skia.GradientShader.MakeLinear([skia.Point(*p0), skia.Point(*p1)], [col(c_) for c_ in cols], pos)


def cyl(x0, x1, base=BRASS, hi=BRASS_HI, lo=BRASS_LO):
    """Horizontal shading of a polished cylinder (light from the upper left)."""
    return lin((x0, 0), (x1, 0), [lo, base, hi, base, shade(lo, 0.8)], [0.0, 0.18, 0.34, 0.66, 1.0])


def fsize(res, text, width, font, cap, track=0.0):
    return min(cap, fit(res, text, width, font, track))


def land_alpha(t, t_land, dur=0.05):
    """1 from t_land on (a figure lands whole); t_land <= 0 means always there."""
    return 1.0 if t_land is None or t_land <= 0 else ramp(t, t_land, dur)


def qmarks(text):
    return "".join("?" if ch.isdigit() else ch for ch in text)


def drop_y(t, t_land, h=420.0, dur=0.32):
    """Vertical offset of something dropped so that it lands at t_land: falls (ease-in), bounces once."""
    if t_land is None or t_land <= 0 or t >= t_land + 0.3:
        return 0.0
    if t < t_land:
        u = clamp(1 - (t_land - t) / dur)
        return -h * (1 - u * u)
    v = (t - t_land) / 0.3
    return -26.0 * math.sin(math.pi * v) * (1 - v)


def swing(t, t0, amp, period=1.05, tau=0.55):
    """A damped pendulum swing (degrees) that starts at t0."""
    if t0 is None or t0 <= 0 or t < t0:
        return 0.0
    s = t - t0
    return amp * math.exp(-s / tau) * math.cos(2 * math.pi * s / period)


def draw_chain(c, p0, p1, link=40.0, rgb=BRASS, a=1.0, width=None, shadow=True):
    """A chain from p0 to p1: links alternate face-on rings and edge-on bars."""
    x0, y0 = p0
    x1, y1 = p1
    L = math.hypot(x1 - x0, y1 - y0)
    if L < 1 or a <= 0:
        return
    ang = math.degrees(math.atan2(y1 - y0, x1 - x0))
    n = max(1, int(L / link))
    step = L / n
    w = width or link * 0.62
    if shadow:
        c.drawLine(x0 + 18, y0 + 26, x1 + 18, y1 + 26, paint((0, 0, 0), 0.45 * a, stroke=w * 0.5, blur=w * 0.35))
    c.save()
    c.translate(x0, y0)
    c.rotate(ang)
    hi, lo = lighten(rgb, 0.45), shade(rgb, 0.5)
    for i in range(n):
        cx = (i + 0.5) * step
        if i % 2 == 0:
            r = skia.Rect.MakeLTRB(cx - step * 0.66, -w / 2, cx + step * 0.66, w / 2)
            c.drawOval(r, paint(lo, a, stroke=w * 0.3))
            c.drawOval(r.makeOffset(-w * 0.04, -w * 0.06), paint(rgb, a, stroke=w * 0.2))
            c.drawArc(r.makeOffset(-w * 0.05, -w * 0.08), 200, 110, False, paint(hi, 0.8 * a, stroke=w * 0.08))
        else:
            r = skia.Rect.MakeLTRB(cx - step * 0.7, -w * 0.13, cx + step * 0.7, w * 0.13)
            c.drawRoundRect(r, w * 0.13, w * 0.13, paint(lo, a))
            c.drawRoundRect(r.makeInset(0, w * 0.04).makeOffset(0, -w * 0.03), w * 0.09, w * 0.09, paint(rgb, a))
    c.restore()


def draw_hook(c, x, y, r=46.0, a=1.0, rgb=IRON):
    """A wall hook: a round rosette screwed to the tile, the hook's eye in front of it."""
    c.drawCircle(x + r * 0.35, y + r * 0.5, r * 1.15, paint((0, 0, 0), 0.5 * a, blur=r * 0.4))
    g = skia.GradientShader.MakeRadial(skia.Point(x - r * 0.4, y - r * 0.4), r * 1.6,
                                       [col(lighten(rgb, 0.35)), col(rgb), col(shade(rgb, 0.5))], [0.0, 0.5, 1.0])
    c.drawCircle(x, y, r, shader_paint(g, a))
    c.drawCircle(x, y, r * 0.42, paint(shade(rgb, 0.4), a))
    c.drawLine(x - r * 0.3, y - r * 0.05, x + r * 0.3, y + r * 0.05, paint(lighten(rgb, 0.5), 0.6 * a, stroke=r * 0.1))


def draw_screw(c, x, y, r=20.0, a=1.0, rgb=BRASS):
    c.drawCircle(x + r * 0.3, y + r * 0.45, r * 1.05, paint((0, 0, 0), 0.45 * a, blur=r * 0.3))
    g = skia.GradientShader.MakeRadial(skia.Point(x - r * 0.35, y - r * 0.35), r * 1.5,
                                       [col(lighten(rgb, 0.45)), col(rgb), col(shade(rgb, 0.55))], [0.0, 0.5, 1.0])
    c.drawCircle(x, y, r, shader_paint(g, a))
    c.drawLine(x - r * 0.7, y + r * 0.2, x + r * 0.7, y - r * 0.2, paint(shade(rgb, 0.35), a, stroke=r * 0.22))


def engrave(c, res, text, x, y, size, font="brass", a=1.0, rgb=ENGRAVE, track=0.02, align="center", hi=BRASS_HI):
    """Engraved in brass: a bright lower lip, the dark cut over it."""
    dtext(c, res, text, x + size * 0.008, y + size * 0.03, size, font, paint(hi, 0.55 * a), track, align)
    return dtext(c, res, text, x, y, size, font, paint(rgb, 0.95 * a), track, align)


def wear_knock(c, res, rect, k=0.55):
    """Knock rubber-stamp speckle out of what was drawn in the current layer."""
    wp = skia.Paint()
    wp.setBlendMode(skia.BlendMode.kDstOut)
    wp.setAlphaf(clamp(k))
    c.drawImageRect(res.wear(), rect, SAMPLING, wp)


def manila_fill(c, res, path, a=1.0, rgb=MANILA):
    c.drawPath(path, paint(rgb, a))
    c.save()
    c.clipPath(path, skia.ClipOp.kIntersect, True)
    p = skia.Paint(AntiAlias=True)
    p.setAlphaf(0.35 * a)
    p.setBlendMode(skia.BlendMode.kMultiply)
    tile_image(c, res.image("paper.png", 1024), path.computeTightBounds(), 900, p)
    c.restore()


# ------------------------------------------------------------------ the board and the finish
class TileBoard(Board):
    """The tile wall: make_board.py's 2304 px image drawn at 7680 world px (12 tiles of 640). It fills
    res.imgs['tiles.png'], which kit.CaptionBand and Veil then reuse."""

    def __init__(self):
        super().__init__("tiles.png", tile=BOARD.TILE_WORLD)

    def draw(self, c, res, t):
        if "tiles.png" not in res.imgs:
            im = Image.open(res.prep / "tiles.png").convert("RGBA")
            side = int(min(BOARD.SIZE, max(576, BOARD.SIZE * res.scale / 0.28)))
            if im.size[0] > side:
                im = im.resize((side, side), Image.LANCZOS)
            arr = np.ascontiguousarray(np.asarray(im))
            res.imgs["tiles.png"] = skia.Image.fromarray(arr, colorType=skia.ColorType.kRGBA_8888_ColorType).withDefaultMipmaps()
        tile_image(c, res.imgs["tiles.png"], res.view, self.tile, clip=False)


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
        k = (ramp(t, self.t_in, 0.35) if self.t_in > 0 else 1.0) * self.fade(t)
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

    def __init__(self, x, y, r, t, a=0.3, rgb=BRASS_HI, dur=0.7):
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


class SourceLine(Item):
    """The fixed line under the picture, just above the caption band, all film long."""
    z = 97

    def __init__(self, text, frac_y=0.687, size_frac=0.0165):
        super().__init__(-5.0, None, None, False)
        self.text, self.fy, self.fs = text, frac_y, size_frac

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, H = size.width(), size.height()
        c.save(); c.resetMatrix()
        fs = min(H * self.fs, fit(res, self.text, 0.80 * W, "stamp", 0.05))
        x, y = 0.465 * W, H * self.fy
        dtext(c, res, self.text, x + fs * 0.04, y + fs * 0.06, fs, "stamp", paint((0, 0, 0), 0.85, blur=fs * 0.12), 0.05)
        dtext(c, res, self.text, x, y, fs, "stamp", paint(CREAM, 0.84), 0.05)
        c.restore()


class Lamp(Item):
    """A brass wall lamp: a backplate, a swan-neck arm and a shade, with the warm pool under it."""
    z = 8

    def __init__(self, x, y, s=1.0, flip=False):
        super().__init__(-5.0, None, None, False)
        self.x, self.y, self.s, self.flip = x, y, s, flip

    def bounds(self, res):
        R = 1400 * self.s
        return skia.Rect.MakeLTRB(self.x - R, self.y - R, self.x + R, self.y + R)

    def draw(self, c, res, t):
        s = self.s
        c.save(); c.translate(self.x, self.y); c.scale(-s if self.flip else s, s)
        c.drawRoundRect(skia.Rect.MakeXYWH(-70 + 20, -160 + 30, 140, 320), 60, 60, paint((0, 0, 0), 0.5, blur=26))
        c.drawRoundRect(skia.Rect.MakeXYWH(-70, -160, 140, 320), 60, 60, shader_paint(cyl(-70, 70)))
        arm = skia.Path(); arm.moveTo(0, 0); arm.cubicTo(260, -40, 420, -260, 560, -180)
        c.drawPath(arm, paint((0, 0, 0), 0.45, stroke=46, blur=14))
        c.drawPath(arm, paint(BRASS_LO, 1.0, stroke=40))
        c.drawPath(arm, paint(BRASS, 1.0, stroke=26))
        c.drawPath(arm, paint(BRASS_HI, 0.6, stroke=8))
        shade_p = skia.Path()
        shade_p.moveTo(470, -230); shade_p.lineTo(650, -230); shade_p.lineTo(780, 40); shade_p.lineTo(340, 40); shade_p.close()
        c.drawPath(shade_p, shader_paint(lin((340, 0), (780, 0), [BRASS_LO, BRASS, BRASS_HI, BRASS_LO], [0, 0.3, 0.45, 1])))
        c.drawOval(skia.Rect.MakeLTRB(340, 10, 780, 80), paint((255, 236, 190), 0.95))
        c.drawOval(skia.Rect.MakeLTRB(380, 20, 740, 70), paint((255, 252, 236), 1.0, blur=10))
        c.restore()


class Conduit(Item):
    """An old iron gas pipe running down the wall in the gutter between the columns, held by saddle clips."""
    z = 4

    def __init__(self, x, y0, y1, w=90):
        super().__init__(-5.0, None, None, False)
        self.x, self.y0, self.y1, self.w = x, y0, y1, w

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 300, self.y0, self.x + 300, self.y1)

    def draw(self, c, res, t):
        x, w = self.x, self.w
        r = skia.Rect.MakeLTRB(x - w / 2, self.y0, x + w / 2, self.y1)
        c.drawRect(r.makeOffset(24, 30), paint((0, 0, 0), 0.5, blur=22))
        c.drawRect(r, shader_paint(cyl(x - w / 2, x + w / 2, (70, 68, 70), (150, 148, 150), (24, 22, 24))))
        y = self.y0 + 300
        while y < self.y1 - 200:
            cr = skia.Rect.MakeLTRB(x - w * 0.95, y - 40, x + w * 0.95, y + 40)
            c.drawRect(cr.makeOffset(16, 22), paint((0, 0, 0), 0.4, blur=14))
            c.drawRoundRect(cr, 18, 18, shader_paint(cyl(x - w, x + w, (86, 84, 86), (170, 168, 170), (30, 28, 30))))
            draw_screw(c, x - w * 0.78, y, 15, 1.0, IRON_HI)
            draw_screw(c, x + w * 0.78, y, 15, 1.0, IRON_HI)
            y += 2300


class Hook(Item):
    """A bare wall hook (for a sign or a tag that is hung later)."""
    z = 12

    def __init__(self, x, y, r=46.0, t_in=-5.0):
        super().__init__(t_in, None, None, False)
        self.x, self.y, self.r = x, y, r

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 200, self.y - 200, self.x + 200, self.y + 200)

    def draw(self, c, res, t):
        draw_hook(c, self.x, self.y, self.r, ramp(t, self.t_in, 0.15) if self.t_in > 0 else 1.0)


# ------------------------------------------------------------------ enamel signs
class EnamelSign(Item):
    """A vitreous enamel sign hanging from one wall hook on a V of chain. (hx, hy) = the hook; the sign's top edge hangs
    `drop` below it. lines = [(text, size, rgb, dy)] with dy = baseline from the sign's top edge. tilt = a resting
    angle (degrees, + = clockwise), e.g. when something heavy hangs from a corner. It is hung at t_in (drops a little
    and swings). pulses=(t, ...) glint it."""
    z = 30

    def __init__(self, hx, hy, w, h, lines, t_in=-5.0, drop=420.0, ground=CREAM, border=E_BLUE, tilt=0.0, seed=1,
                 pulses=(), swing_amp=9.0, t_out=None, chain=BRASS, font="enamel"):
        super().__init__(t_in, t_out, None, True)
        self.hx, self.hy, self.w, self.h, self.lines, self.drop = hx, hy, w, h, lines, drop
        self.ground, self.border, self.tilt, self.pulses, self.swing_amp = ground, border, tilt, tuple(pulses), swing_amp
        self.chain, self.font = chain, font
        rng = np.random.default_rng(seed)
        self.chips = []                                         # (edge position 0..1 around the rim, size)
        for _ in range(9):
            self.chips.append((rng.uniform(0, 1), rng.uniform(18, 46), rng.uniform(0.5, 1.4)))

    def cues(self):
        return [("slide", self.t_in, 0.35, {})] if self.t_in > 0 else []

    def angle(self, t):
        return self.tilt + swing(t, self.t_in, self.swing_amp)

    def local(self, lx, ly, t):
        """World point of a point given relative to the sign's top-left corner."""
        return rot_point(self.hx, self.hy, lx - self.w / 2, self.drop + ly, self.angle(t))

    def bounds(self, res):
        R = math.hypot(self.w / 2, self.drop + self.h) + 300
        return skia.Rect.MakeLTRB(self.hx - R, self.hy - 300, self.hx + R, self.hy + R)

    def _rim_point(self, u):
        w, h = self.w, self.h
        per = 2 * (w + h)
        d = u * per
        if d < w:
            return d, 0
        if d < w + h:
            return w, d - w
        if d < 2 * w + h:
            return w - (d - w - h), h
        return 0, h - (d - 2 * w - h)

    def draw(self, c, res, t):
        a = self.fade(t)
        dy = 0.0
        if self.t_in > 0:
            if t < self.t_in:
                return
            a *= ramp(t, self.t_in, 0.1)
            dy = drop_y(t, self.t_in + 0.18, 140, 0.18)
        if a <= 0:
            return
        w, h = self.w, self.h
        ang = self.angle(t)
        k = 1.0
        for tp in self.pulses:
            if tp <= t < tp + 0.8:
                k *= 1 + 0.035 * math.sin(math.pi * (t - tp) / 0.8)
        c.save()
        c.translate(0, dy)
        c.rotate(ang, self.hx, self.hy)
        c.translate(self.hx - w / 2, self.hy + self.drop)          # local: the sign's top-left corner
        m = min(w, h) * 0.11
        holes = [(m * 1.1, m), (w - m * 1.1, m)]
        if k != 1.0:
            c.translate(w / 2, h / 2); c.scale(k, k); c.translate(-w / 2, -h / 2)
        # shadow on the tiles (the lamp is up and to the left)
        R = min(w, h) * 0.07
        body = skia.Rect.MakeWH(w, h)
        c.drawRoundRect(body.makeOffset(50, 70), R, R, paint((0, 0, 0), 0.55 * a, blur=46))
        # chains up to the hook
        for hx_, hy_ in holes:
            c.save()
            draw_chain(c, (hx_, hy_), (w / 2, -self.drop), 36, self.chain, a, shadow=True)
            c.restore()
        # the steel plate under the enamel (shows at chips), then the enamel
        c.drawRoundRect(body, R, R, paint((30, 28, 30), a))
        c.drawRoundRect(body.makeInset(5, 5), R * 0.9, R * 0.9, paint(self.ground, a))
        g = lin((0, 0), (w, h), [(255, 255, 255), (255, 255, 255), (0, 0, 0)], [0.0, 0.45, 1.0])
        gp = shader_paint(g, 0.10 * a); gp.setBlendMode(skia.BlendMode.kOverlay)
        c.drawRoundRect(body.makeInset(5, 5), R * 0.9, R * 0.9, gp)
        bw = max(10, min(w, h) * 0.025)
        c.drawRoundRect(body.makeInset(m * 0.55, m * 0.55), R * 0.6, R * 0.6, paint(self.border, a, stroke=bw))
        # the lettering, fired on
        for (text, size, rgb, ly) in self.lines:
            s = min(size, fit(res, text, w - 2.2 * m, self.font, 0.02))
            dtext(c, res, text, w / 2, ly, s, self.font, paint(rgb, a), 0.02)
        # chips at the rim: black steel showing, a rusty ring
        for (u, sz, asp) in self.chips:
            px_, py_ = self._rim_point(u)
            px_ = clamp(px_, R, w - R); py_ = clamp(py_, R * 0.6, h - R * 0.6)
            r_ = skia.Rect.MakeXYWH(px_ - sz * asp / 2, py_ - sz / 2, sz * asp, sz)
            c.drawOval(r_.makeOutset(5, 5), paint((120, 70, 40), 0.6 * a))
            c.drawOval(r_, paint((22, 20, 22), a))
        # sheen: the lamp in the glaze
        sp = skia.Path(); sp.addRoundRect(body.makeInset(5, 5), R * 0.9, R * 0.9)
        c.save(); c.clipPath(sp, skia.ClipOp.kIntersect, True)
        g2 = lin((0, 0), (w * 0.6, h), [(255, 255, 255), (255, 255, 255), (255, 255, 255)], [0.0, 0.5, 1.0])
        band = skia.Path()
        band.moveTo(w * 0.08, 0); band.lineTo(w * 0.22, 0); band.lineTo(w * 0.10, h); band.lineTo(-w * 0.04, h); band.close()
        c.drawPath(band, paint((255, 255, 255), 0.07 * a, blur=40))
        del g2
        c.restore()
        # grommets for the chains
        for hx_, hy_ in holes:
            c.drawCircle(hx_, hy_, m * 0.32, paint(BRASS_LO, a))
            c.drawCircle(hx_, hy_, m * 0.24, paint(BRASS, a))
            c.drawCircle(hx_, hy_, m * 0.13, paint((12, 10, 10), a))
        c.restore()
        draw_hook(c, self.hx, self.hy + dy, 48, a)


# ------------------------------------------------------------------ weights
def brass_weight(c, res, x, yb, w, lines, a=1.0, ring=False, q=False):
    """A brass knob weight standing at (x, yb) (yb = bottom of its body), w wide. lines = [(text, size, dy)] engraved
    on the body face, dy = baseline above yb. ring=True puts a hanging ring through the knob. Returns the knob top."""
    hb = 0.62 * w
    ry = 0.085 * w
    x0, x1 = x - w / 2, x + w / 2
    top = yb - hb
    c.drawRoundRect(skia.Rect.MakeLTRB(x0 + 30, top + 40, x1 + 40, yb + 40), 30, 30, paint((0, 0, 0), 0.5 * a, blur=36))
    body = skia.Path()
    body.moveTo(x0, top); body.lineTo(x0, yb - ry)
    body.arcTo(skia.Rect.MakeLTRB(x0, yb - 2 * ry, x1, yb), 180, -180, False)
    body.lineTo(x1, top); body.close()
    c.drawPath(body, shader_paint(cyl(x0, x1), a))
    c.drawOval(skia.Rect.MakeLTRB(x0, top - ry, x1, top + ry), shader_paint(lin((x0, 0), (x1, 0), [BRASS_LO, BRASS_HI, BRASS, BRASS_LO], [0, 0.3, 0.6, 1]), a))
    c.drawOval(skia.Rect.MakeLTRB(x0 + 6, top - ry + 4, x1 - 6, top + ry - 4), paint(BRASS_HI, 0.25 * a, stroke=6))
    # neck and knob
    nw, nh = 0.30 * w, 0.13 * w
    kr = 0.17 * w
    c.drawRect(skia.Rect.MakeLTRB(x - nw / 2, top - nh, x + nw / 2, top), shader_paint(cyl(x - nw / 2, x + nw / 2), a))
    c.drawOval(skia.Rect.MakeLTRB(x - nw / 2, top - nh - ry * 0.4, x + nw / 2, top - nh + ry * 0.4), paint(BRASS, a))
    ky = top - nh - kr * 0.85
    g = skia.GradientShader.MakeRadial(skia.Point(x - kr * 0.4, ky - kr * 0.4), kr * 1.6,
                                       [col(lighten(BRASS_HI, 0.3)), col(BRASS), col(BRASS_LO)], [0.0, 0.45, 1.0])
    c.drawCircle(x, ky, kr, shader_paint(g, a))
    knob_top = ky - kr
    if ring:
        c.drawCircle(x, knob_top - kr * 0.05, kr * 0.55, paint(BRASS_LO, a, stroke=kr * 0.22))
        c.drawCircle(x, knob_top - kr * 0.05, kr * 0.55, paint(BRASS_HI, 0.5 * a, stroke=kr * 0.07))
        knob_top -= kr * 0.6
    # engraved face
    for (text, size, dy) in lines:
        s = min(size, fit(res, text, 0.88 * w, "brass", 0.02))
        engrave(c, res, qmarks(text) if q else text, x, yb - dy, s, "brass", a)
    return knob_top


def iron_weight(c, res, x, yb, w, lines, a=1.0, q=False):
    """A cast-iron shop weight, hexagonal and flat, painted red (what the buyer pays), standing at (x, yb).
    lines = [(text, size, dy)] painted on in cream. Returns the top of its handle."""
    h = 0.62 * w
    ch_ = 0.16 * w
    top_d = 0.10 * w
    x0, x1 = x - w / 2, x + w / 2
    top = yb - h
    c.drawRect(skia.Rect.MakeLTRB(x0 + 30, top + 40, x1 + 40, yb + 34), paint((0, 0, 0), 0.5 * a, blur=32))
    face = skia.Path()
    face.moveTo(x0, top + ch_); face.lineTo(x0 + ch_, top); face.lineTo(x1 - ch_, top); face.lineTo(x1, top + ch_)
    face.lineTo(x1, yb); face.lineTo(x0, yb); face.close()
    topf = skia.Path()                                                  # the top face, seen a little from above
    topf.moveTo(x0 + ch_, top); topf.lineTo(x0 + ch_ + top_d, top - top_d * 0.8); topf.lineTo(x1 - ch_ - top_d, top - top_d * 0.8)
    topf.lineTo(x1 - ch_, top); topf.close()
    red = PAINT_RED
    c.drawPath(topf, paint(lighten(red, 0.18), a))
    c.drawPath(face, shader_paint(lin((x0, 0), (x1, 0), [shade(red, 0.55), red, lighten(red, 0.12), red, shade(red, 0.5)],
                                      [0, 0.2, 0.4, 0.7, 1]), a))
    # worn paint: dark iron at the edges and corners
    c.save(); c.clipPath(face, skia.ClipOp.kIntersect, True)
    c.drawPath(face, paint(IRON, 0.9 * a, stroke=w * 0.06))
    c.drawRect(skia.Rect.MakeLTRB(x0, yb - h * 0.08, x1, yb), paint(IRON, 0.7 * a))
    c.restore()
    # the handle: a half ring of iron on top
    hr = 0.2 * w
    hy = top - top_d * 0.4
    c.drawArc(skia.Rect.MakeLTRB(x - hr, hy - hr * 1.1, x + hr, hy + hr * 0.9), 180, 180, False, paint((0, 0, 0), 0.4 * a, stroke=hr * 0.3, blur=8))
    c.drawArc(skia.Rect.MakeLTRB(x - hr, hy - hr * 1.2, x + hr, hy + hr * 0.8), 180, 180, False, paint(IRON, a, stroke=hr * 0.26))
    c.drawArc(skia.Rect.MakeLTRB(x - hr, hy - hr * 1.2, x + hr, hy + hr * 0.8), 200, 60, False, paint(IRON_HI, 0.8 * a, stroke=hr * 0.08))
    for (text, size, dy) in lines:
        s = min(size, fit(res, text, 0.86 * w, "brass", 0.02))
        tx = qmarks(text) if q else text
        dtext(c, res, tx, x + s * 0.02, yb - dy + s * 0.03, s, "brass", paint((0, 0, 0), 0.35 * a, blur=s * 0.03), 0.02)
        dtext(c, res, tx, x, yb - dy, s, "brass", paint(CREAM, 0.95 * a), 0.02)
    return hy - hr * 1.2


class HangWeight(Item):
    """A brass weight hooked by a short chain under an EnamelSign's corner (the frame-0 hook): it drags the sign
    askew. (lx, ly) = the corner on the sign (from its top-left)."""
    z = 34

    def __init__(self, sign, lx, ly, w, lines, link=300.0, pulses=()):
        super().__init__(-5.0, None, None, False)
        self.sign, self.lx, self.ly, self.w, self.lines, self.link = sign, lx, ly, w, lines, link
        self.pulses = tuple(pulses)

    def anchor(self, t):
        return self.sign.local(self.lx, self.ly, t)

    def body_box(self, t):
        ax, ay = self.anchor(t)
        top = ay + self.link
        hb = 0.62 * self.w
        knob = 0.13 * self.w + 0.34 * self.w + 0.2 * self.w
        return ax - self.w / 2, top + knob, ax + self.w / 2, top + knob + hb

    def bounds(self, res):
        x0, y0, x1, y1 = self.body_box(0.0)
        return skia.Rect.MakeLTRB(x0 - 400, y0 - 1200, x1 + 400, y1 + 400)

    def draw(self, c, res, t):
        ax, ay = self.anchor(t)
        x0, y0, x1, y1 = self.body_box(t)
        k = 1.0
        for tp in self.pulses:
            if tp <= t < tp + 0.8:
                k *= 1 + 0.045 * math.sin(math.pi * (t - tp) / 0.8)
        # S-hook from the sign's corner grommet down to the weight's ring
        top_ring = y0 - (0.13 + 0.34 + 0.06) * self.w
        draw_chain(c, (ax, ay), (ax, top_ring), 40, BRASS, 1.0)
        c.save()
        cx_, cy_ = ax, (y0 + y1) / 2
        c.translate(cx_, cy_); c.scale(k, k); c.translate(-cx_, -cy_)
        brass_weight(c, res, ax, y1, self.w, self.lines, 1.0, ring=True)
        c.restore()


# ------------------------------------------------------------------ manila tags
def tag_path(w, h, cut=None):
    cut = cut if cut is not None else 0.2 * w
    p = skia.Path()
    p.moveTo(-w / 2 + cut, 0); p.lineTo(w / 2 - cut, 0); p.lineTo(w / 2, cut); p.lineTo(w / 2, h)
    p.lineTo(-w / 2, h); p.lineTo(-w / 2, cut); p.close()
    return p


class Tag(Item):
    """A manila luggage tag on a string. anchor = (x, y) or a function t -> (x, y) (the string's top); the tag hangs
    `string` below it at angle rot (+ a damped swing when it is hung at t_in). rows = [dict(text, size, rgb, font,
    t, q, stamp, rot, dy)]: dy = baseline from the tag's top; t = when the row lands (None/<=0 = printed already);
    q = question marks from the tag's t_in until t; stamp=True draws it as a rubber stamp (ink, a frame, speckle)."""
    z = 50

    def __init__(self, anchor, w, h, rows, t_in=-5.0, string=260.0, rot=0.0, swing_amp=8.0, t_out=None, sound=True,
                 rgb=MANILA, hole_rgb=None, z=None):
        super().__init__(t_in, t_out, z, sound)
        self.anchor_, self.w, self.h, self.rows, self.string, self.rot = anchor, w, h, rows, string, rot
        self.swing_amp, self.rgb = swing_amp, rgb

    def anchor(self, t):
        return self.anchor_(t) if callable(self.anchor_) else self.anchor_

    def cues(self):
        out = [("slide", self.t_in, 0.3, {})] if self.t_in > 0 else []
        for r in self.rows:
            if r.get("t") and r["t"] > 0:
                out.append(("stamp" if r.get("stamp") else "impact", r["t"], 0.32 if r.get("stamp") else 0.2, {}))
        return out

    def bounds(self, res):
        ax, ay = self.anchor(0.0)
        R = self.string + self.h + 500
        return skia.Rect.MakeLTRB(ax - R, ay - 400, ax + R, ay + R)

    def angle(self, t):
        return self.rot + swing(t, self.t_in, self.swing_amp)

    def point(self, lx, ly, t):
        """World point of a point on the tag (from its top centre)."""
        ax, ay = self.anchor(t)
        return rot_point(ax, ay, lx, self.string + ly, self.angle(t))

    def draw(self, c, res, t):
        a = self.fade(t)
        dy = 0.0
        if self.t_in > 0:
            if t < self.t_in:
                return
            a *= ramp(t, self.t_in, 0.08)
            dy = drop_y(t, self.t_in + 0.12, 90, 0.12)
        if a <= 0:
            return
        ax, ay = self.anchor(t)
        ang = self.angle(t)
        w, h = self.w, self.h
        c.save()
        c.translate(ax, ay + dy)
        c.rotate(ang)
        hole_y = self.string + 0.11 * w
        # the string: a loop through the hole up to the anchor
        sp = skia.Path(); sp.moveTo(0, 0); sp.quadTo(-0.06 * w, hole_y * 0.5, 0, hole_y)
        sp2 = skia.Path(); sp2.moveTo(0, 0); sp2.quadTo(0.07 * w, hole_y * 0.55, 0, hole_y)
        for p_ in (sp, sp2):
            c.drawPath(p_, paint((0, 0, 0), 0.4 * a, stroke=10, blur=6))
            c.drawPath(p_, paint(STRING, a, stroke=7))
        c.translate(0, self.string)
        path = tag_path(w, h)
        sh = skia.Path(path); sh.offset(30, 44)
        c.drawPath(sh, paint((0, 0, 0), 0.5 * a, blur=30))
        manila_fill(c, res, path, a, self.rgb)
        c.drawPath(path, paint(MANILA_D, 0.8 * a, stroke=5))
        # reinforcement ring and hole
        rr = 0.075 * w
        c.drawCircle(0, 0.11 * w, rr, paint(shade(self.rgb, 0.86), a))
        c.drawCircle(0, 0.11 * w, rr, paint(MANILA_D, a, stroke=4))
        c.drawCircle(0, 0.11 * w, rr * 0.42, paint((14, 12, 16), a))
        for r in self.rows:
            tr = r.get("t")
            text = r["text"]
            ra = a
            if tr is not None and tr > 0 and t < tr:
                if r.get("q"):
                    text = qmarks(text)
                    ra = a * 0.55
                else:
                    continue
            elif tr is not None and tr > 0:
                ra = a * ramp(t, tr, 0.05)
            size = min(r["size"], fit(res, text, w * 0.86, r.get("font", "stamp"), 0.03))
            rgb = r.get("rgb", INK)
            y = r["dy"]
            if r.get("stamp"):
                k = 1.0 + (0.25 * (1 - ease_out_cubic(ramp(t, tr, 0.18))) if tr and tr > 0 else 0.0)
                c.save()
                c.translate(0, y - size * 0.35); c.rotate(r.get("rot", 0.0)); c.scale(k, k); c.translate(0, -(y - size * 0.35))
                tw = text_width(res, text, size, r.get("font", "stamp"), 0.04)
                box = skia.Rect.MakeLTRB(-tw / 2 - size * 0.28, y - size * 0.98, tw / 2 + size * 0.28, y + size * 0.28)
                c.saveLayer(box.makeOutset(20, 20), None)
                c.drawRoundRect(box, size * 0.1, size * 0.1, paint(rgb, 0.9 * ra, stroke=size * 0.07))
                dtext(c, res, text, 0, y, size, r.get("font", "stamp"), paint(rgb, 0.92 * ra), 0.04)
                wear_knock(c, res, box.makeOutset(20, 20), 0.6)
                c.restore()
                c.restore()
            else:
                dtext(c, res, text, 0, y, size, r.get("font", "stamp"), paint(rgb, 0.94 * ra), 0.03)
        c.restore()


# ------------------------------------------------------------------ the balance
class Balance(Item):
    """The weigh-house balance, hanging from a cast-iron bracket screwed to the tiles. (x, yp) = the pivot (the beam's
    knife edge). A brass fork hangs from the bracket's hook and holds the beam; the pointer rises from the beam into
    the fork, over a small brass index plate. Each pan hangs on three chains from its end of the beam. Weights
    (add_weight) drop into a pan and land at their t; the beam's tilt follows `events` [(t, tilt_left_degrees)] with a
    damped swing (+ = the left pan down). The pans hang plumb; tags may hang from a pan's base ring (pan_ring)."""
    z = 20

    def __init__(self, x, yp, bh=1550.0, chain=1300.0, pan_w=1700.0, events=(), tau=0.45, period=1.0, t_you=None):
        super().__init__(-5.0, None, None, True)
        self.x, self.yp, self.bh, self.chain, self.pw = x, yp, bh, chain, pan_w
        self.tau, self.period, self.t_you = tau, period, t_you
        self.weights = []
        self.segs = []                                       # (t0, start, target)
        val = 0.0
        for (te, target) in sorted(events):
            if self.segs:
                val = self._seg_val(self.segs[-1], te)
            self.segs.append((te, val, target))
        self.Lp = 1050.0                                     # pointer length
        self.hook_y = yp - 1180.0

    def _seg_val(self, seg, t):
        t0, s0, g = seg
        u = t - t0
        return g + (s0 - g) * math.exp(-u / self.tau) * math.cos(2 * math.pi * u / self.period)

    def tilt(self, t):
        cur = None
        for sg in self.segs:
            if t >= sg[0]:
                cur = sg
        return 0.0 if cur is None else self._seg_val(cur, t)

    def add_weight(self, side, dx, kind, w, lines, t_land, q_until=None):
        self.weights.append(dict(side=side, dx=dx, kind=kind, w=w, lines=lines, t=t_land, q=q_until))

    def cues(self):
        return [("impact", wt["t"], 0.5 if wt["kind"] == "brass" else 0.42, {}) for wt in self.weights if wt["t"] > 0]

    def end(self, side, t):
        th = math.radians(self.tilt(t))
        s = -1 if side == "L" else 1
        return self.x + s * self.bh * math.cos(th), self.yp - s * self.bh * math.sin(th)

    def pan(self, side, t):
        """(x, y) of the pan's rim centre."""
        ex, ey = self.end(side, t)
        return ex, ey + 70 + self.chain

    def pan_ring(self, side, t):
        px, py = self.pan(side, t)
        return px, py + 0.235 * self.pw

    def weight_xy(self, i, t):
        wt = self.weights[i]
        px, py = self.pan(wt["side"], t)
        return px + wt["dx"], py + 0.04 * self.pw + drop_y(t, wt["t"], 760, 0.34)

    def bounds(self, res):
        R = self.bh + self.pw / 2 + 400
        return skia.Rect.MakeLTRB(self.x - R, self.hook_y - 900, self.x + R, self.yp + self.chain + 1300)

    # ---- parts
    def _bracket(self, c, res):
        x, top = self.x, self.hook_y - 760
        w, h = 520, 760
        plate = skia.Path()
        plate.addRoundRect(skia.Rect.MakeLTRB(x - w / 2, top, x + w / 2, top + h), 90, 90)
        sh = skia.Path(plate); sh.offset(40, 60)
        c.drawPath(sh, paint((0, 0, 0), 0.55, blur=40))
        c.drawPath(plate, shader_paint(lin((x - w / 2, 0), (x + w / 2, 0), [(30, 28, 30), (78, 74, 76), (46, 44, 46), (22, 20, 22)], [0, 0.3, 0.6, 1])))
        c.drawPath(plate, paint((10, 9, 10), 1.0, stroke=10))
        inner = skia.Rect.MakeLTRB(x - w / 2 + 50, top + 50, x + w / 2 - 50, top + h - 50)   # a cast raised rim
        c.drawRoundRect(inner, 60, 60, paint((8, 7, 8), 0.9, stroke=22))
        c.drawRoundRect(inner.makeOffset(-4, -6), 60, 60, paint((120, 116, 118), 0.45, stroke=7))
        c.drawRect(skia.Rect.MakeLTRB(x - 34, top + 150, x + 34, top + h - 150), paint((8, 7, 8), 0.8))      # the rib
        c.drawRect(skia.Rect.MakeLTRB(x - 30, top + 150, x - 12, top + h - 150), paint((130, 126, 128), 0.5))
        for (sx, sy) in ((x - 170, top + 90), (x + 170, top + 90), (x - 170, top + h - 90), (x + 170, top + h - 90)):
            draw_screw(c, sx, sy, 26, 1.0, (120, 116, 118))
        # the arm and hook at its foot
        c.drawRect(skia.Rect.MakeLTRB(x - 60, top + h - 40, x + 60, self.hook_y + 10), shader_paint(cyl(x - 60, x + 60, (60, 58, 60), (140, 136, 138), (20, 18, 20))))
        c.drawCircle(x, self.hook_y + 40, 62, paint((18, 16, 18), 1.0, stroke=30))
        c.drawArc(skia.Rect.MakeLTRB(x - 62, self.hook_y - 22, x + 62, self.hook_y + 102), 200, 80, False, paint((150, 146, 148), 0.7, stroke=8))

    def _fork(self, c, res, t):
        """The brass fork from the hook to the pivot, with the index plate across its top."""
        x, yp, yh = self.x, self.yp, self.hook_y
        fw = 520
        ytop = yh + 100
        for s in (-1, 1):
            bar = skia.Path()
            bar.moveTo(x, ytop); bar.lineTo(x + s * fw / 2, ytop + 140); bar.lineTo(x + s * fw / 2, yp + 40)
            c.drawPath(bar, paint((0, 0, 0), 0.45, stroke=40, blur=18))
            c.drawPath(bar, paint(BRASS_LO, 1.0, stroke=40))
            c.drawPath(bar, paint(BRASS, 1.0, stroke=26))
            c.drawPath(bar, paint(BRASS_HI, 0.55, stroke=8))
        c.drawCircle(x, ytop - 20, 52, paint(BRASS_LO, 1.0, stroke=24))
        c.drawCircle(x, ytop - 20, 52, paint(BRASS, 1.0, stroke=12))
        # index plate: an arc band across the fork, ticks every 2 degrees, a long mark at 0
        R0, R1 = self.Lp - 70, self.Lp + 90
        span = 15.0
        band = skia.Path()
        band.addArc(skia.Rect.MakeLTRB(x - R1, yp - R1, x + R1, yp + R1), -90 - span, 2 * span)
        band.arcTo(skia.Rect.MakeLTRB(x - R0, yp - R0, x + R0, yp + R0), -90 + span, -2 * span, False)
        band.close()
        sh = skia.Path(band); sh.offset(24, 34)
        c.drawPath(sh, paint((0, 0, 0), 0.45, blur=20))
        c.drawPath(band, shader_paint(lin((x - R1 * 0.3, 0), (x + R1 * 0.3, 0), [BRASS_LO, BRASS, BRASS_HI, BRASS, BRASS_LO], [0, 0.25, 0.45, 0.7, 1])))
        if self.t_you is not None and t >= self.t_you:                  # the buyer's side, painted red
            a = ramp(t, self.t_you, 0.25)
            zone = skia.Path()
            zone.addArc(skia.Rect.MakeLTRB(x - R1 + 8, yp - R1 + 8, x + R1 - 8, yp + R1 - 8), -90 - span + 0.6, span - 1.2)
            zone.arcTo(skia.Rect.MakeLTRB(x - R0 - 8, yp - R0 - 8, x + R0 + 8, yp + R0 + 8), -90 - 0.6, -(span - 1.2), False)
            zone.close()
            c.drawPath(zone, paint(E_RED, 0.92 * a))
        for k in range(-7, 8):
            ang = math.radians(-90 + 2 * k)
            r0 = R0 + (10 if k else 0)
            r1 = R0 + (95 if k == 0 else 60 if k % 5 == 0 else 42)
            c.drawLine(x + r0 * math.cos(ang), yp + r0 * math.sin(ang), x + r1 * math.cos(ang), yp + r1 * math.sin(ang),
                       paint(ENGRAVE, 0.9, stroke=12 if k == 0 else 7))

    def _beam(self, c, res, th):
        x, yp, bh = self.x, self.yp, self.bh
        c.save()
        c.translate(x, yp); c.rotate(-th)
        beam = skia.Path()
        beam.moveTo(-bh, -34); beam.lineTo(-170, -78); beam.lineTo(170, -78); beam.lineTo(bh, -34)
        beam.lineTo(bh, 34); beam.lineTo(170, 66); beam.lineTo(-170, 66); beam.lineTo(-bh, 34); beam.close()
        sh = skia.Path(beam); sh.offset(40, 60)
        c.drawPath(sh, paint((0, 0, 0), 0.5, blur=34))
        c.drawPath(beam, shader_paint(lin((0, -78), (0, 66), [BRASS_HI, BRASS, BRASS_LO], [0.0, 0.4, 1.0])))
        c.drawPath(beam, paint(BRASS_LO, 0.8, stroke=6))
        c.drawLine(-bh + 40, -20, bh - 40, -20, paint(BRASS_HI, 0.35, stroke=8))
        for s in (-1, 1):                                               # end knobs and rings
            ex = s * bh
            c.drawCircle(ex, 0, 64, shader_paint(skia.GradientShader.MakeRadial(skia.Point(ex - 20, -24), 90, [col(BRASS_HI), col(BRASS), col(BRASS_LO)], [0, 0.5, 1])))
            c.drawCircle(ex, 0, 64, paint(BRASS_LO, 0.9, stroke=6))
        c.drawCircle(0, 0, 120, shader_paint(skia.GradientShader.MakeRadial(skia.Point(-34, -40), 170, [col(BRASS_HI), col(BRASS), col(BRASS_LO)], [0, 0.5, 1])))
        c.drawCircle(0, 0, 120, paint(BRASS_LO, 1.0, stroke=8))
        c.drawCircle(0, 0, 36, paint(ENGRAVE, 1.0))
        c.restore()

    def _pointer(self, c, res, th):
        x, yp, Lp = self.x, self.yp, self.Lp
        c.save(); c.translate(x, yp); c.rotate(-th)
        nd = skia.Path()
        nd.moveTo(-34, -60); nd.lineTo(0, -Lp - 40); nd.lineTo(34, -60); nd.close()
        sh = skia.Path(nd); sh.offset(26, 36)
        c.drawPath(sh, paint((0, 0, 0), 0.45, blur=16))
        c.drawPath(nd, shader_paint(lin((-34, 0), (34, 0), [BRASS_LO, BRASS_HI, BRASS, BRASS_LO], [0, 0.35, 0.6, 1])))
        c.drawLine(0, -Lp + 60, 0, -Lp - 34, paint(ENGRAVE, 1.0, stroke=10))
        c.restore()

    def _pan_back(self, c, px, py):
        w = self.pw
        ry = 0.075 * w
        r = skia.Rect.MakeLTRB(px - w / 2, py - ry, px + w / 2, py + ry)
        c.drawOval(r, shader_paint(lin((px - w / 2, 0), (px + w / 2, 0), [BRASS_LO, (120, 86, 34), (150, 112, 50), BRASS_LO], [0, 0.3, 0.6, 1])))
        c.drawOval(r.makeInset(20, 6), paint((60, 40, 12), 0.5, blur=14))

    def _pan_front(self, c, px, py):
        w = self.pw
        ry = 0.075 * w
        d = 0.235 * w
        bowl = skia.Path()
        bowl.moveTo(px - w / 2, py)
        bowl.arcTo(skia.Rect.MakeLTRB(px - w / 2, py - ry, px + w / 2, py + ry), 180, -180, False)
        bowl.cubicTo(px + w * 0.48, py + d * 0.8, px + w * 0.22, py + d, px, py + d)
        bowl.cubicTo(px - w * 0.22, py + d, px - w * 0.48, py + d * 0.8, px - w / 2, py)
        bowl.close()
        sh = skia.Path(bowl); sh.offset(50, 70)
        c.drawPath(sh, paint((0, 0, 0), 0.5, blur=44))
        c.drawPath(bowl, shader_paint(cyl(px - w / 2, px + w / 2)))
        c.drawPath(bowl, shader_paint(lin((0, py), (0, py + d), [(0, 0, 0, ), (0, 0, 0)], None), 0.0))
        lip = skia.Path()
        lip.addArc(skia.Rect.MakeLTRB(px - w / 2, py - ry, px + w / 2, py + ry), 0, 180)
        c.drawPath(lip, paint(BRASS_HI, 0.75, stroke=16))
        c.drawPath(lip, paint(BRASS_LO, 0.6, stroke=4))
        # the ring under the pan
        c.drawCircle(px, py + d + 30, 34, paint(BRASS_LO, 1.0, stroke=14))

    def draw(self, c, res, t):
        th = self.tilt(t)
        self._bracket(c, res)
        self._fork(c, res, t)
        self._pointer(c, res, th)
        self._beam(c, res, th)
        for side in ("L", "R"):
            ex, ey = self.end(side, t)
            px, py = self.pan(side, t)
            w = self.pw
            for fx, ww in ((-0.47, 1.0), (0.47, 1.0), (0.0, 0.8)):
                draw_chain(c, (ex, ey + 70), (px + fx * w, py - (0.03 * w if fx == 0 else 0)), 46,
                           BRASS if fx else shade(BRASS, 0.75), 1.0, width=28 * ww, shadow=fx != 0)
            c.drawCircle(ex, ey + 50, 40, paint(BRASS_LO, 1.0, stroke=16))
            self._pan_back(c, px, py)
            for i, wt in enumerate(self.weights):
                if wt["side"] != side or (wt["t"] > 0 and t < wt["t"] - 0.34):
                    continue
                wx, wy = self.weight_xy(i, t)
                a = ramp(t, wt["t"] - 0.34, 0.08) if wt["t"] > 0 else 1.0
                q = wt["q"] is not None and t < wt["q"]
                if wt["kind"] == "brass":
                    brass_weight(c, res, wx, wy, wt["w"], wt["lines"], a, q=q)
                else:
                    iron_weight(c, res, wx, wy, wt["w"], wt["lines"], a, q=q)
            self._pan_front(c, px, py)


# ------------------------------------------------------------------ plates, rows of tags, the photo clip
class BrassPlate(Item):
    """An engraved brass plate screwed to the tiles. rows = [(text, size, dy, t, rgb)] (dy = baseline from the
    plate's top; t = when the row is engraved in (lands whole), None = always). It appears at t_in."""
    z = 40

    def __init__(self, x, y, w, h, rows, t_in=-5.0, t_out=None):
        super().__init__(t_in, t_out, None, True)
        self.x, self.y, self.w, self.h, self.rows = x, y, w, h, rows

    def cues(self):
        out = [("pop", self.t_in, 0.3, {})] if self.t_in > 0 else []
        return out + [("impact", r[3], 0.3, {}) for r in self.rows if r[3] and r[3] > 0]

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w / 2 - 200, self.y - 200, self.x + self.w / 2 + 200, self.y + self.h + 200)

    def draw(self, c, res, t):
        a = self.fade(t)
        k = 1.0
        if self.t_in > 0:
            if t < self.t_in:
                return
            u = ramp(t, self.t_in, 0.22)
            a *= ramp(t, self.t_in, 0.08)
            k = 1 + 0.08 * (1 - ease_out_cubic(u))
        if a <= 0:
            return
        x0, y0, w, h = self.x - self.w / 2, self.y, self.w, self.h
        c.save()
        c.translate(self.x, self.y + h / 2); c.scale(k, k); c.translate(-self.x, -(self.y + h / 2))
        r = skia.Rect.MakeXYWH(x0, y0, w, h)
        c.drawRoundRect(r.makeOffset(36, 52), 26, 26, paint((0, 0, 0), 0.55 * a, blur=34))
        c.drawRoundRect(r, 26, 26, shader_paint(lin((x0, y0), (x0 + w, y0 + h), [BRASS_HI, BRASS, BRASS_LO, BRASS, BRASS_HI], [0, 0.3, 0.55, 0.8, 1]), a))
        c.drawRoundRect(r.makeInset(22, 22), 14, 14, paint(BRASS_LO, 0.8 * a, stroke=6))
        for (sx, sy) in ((x0 + 48, y0 + 48), (x0 + w - 48, y0 + 48), (x0 + 48, y0 + h - 48), (x0 + w - 48, y0 + h - 48)):
            draw_screw(c, sx, sy, 18, a)
        for (text, size, dy, tr, rgb) in self.rows:
            if tr is not None and tr > 0 and t < tr:
                continue
            ra = a * (ramp(t, tr, 0.05) if tr and tr > 0 else 1.0)
            s = min(size, fit(res, text, w - 150, "brass", 0.02))
            engrave(c, res, text, self.x, y0 + dy, s, "brass", ra, rgb=rgb or ENGRAVE)
        c.restore()


class PayRow(Item):
    """Six payments: a string pulled between two wall hooks, and six small manila tags hung on it one by one at
    times ts (each tag: `label` big, `sub` under it)."""
    z = 45

    def __init__(self, x0, x1, y, ts, label, subs, w=430.0, h=560.0, t_in=-5.0):
        super().__init__(t_in, None, None, True)
        self.x0, self.x1, self.y, self.ts, self.label, self.subs, self.w, self.h = x0, x1, y, ts, label, subs, w, h

    def cues(self):
        return [("pop", t_, 0.32, {}) for t_ in self.ts]

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.y - 300, self.x1 + 300, self.y + self.h + 600)

    def sag(self, x):
        u = (x - self.x0) / (self.x1 - self.x0)
        return self.y + 90 * 4 * u * (1 - u)

    def draw(self, c, res, t):
        a = ramp(t, self.t_in, 0.2) if self.t_in > 0 else 1.0
        if a <= 0:
            return
        sp = skia.Path(); sp.moveTo(self.x0, self.y); sp.quadTo((self.x0 + self.x1) / 2, self.y + 180, self.x1, self.y)
        sh = skia.Path(sp); sh.offset(20, 30)
        c.drawPath(sh, paint((0, 0, 0), 0.4 * a, stroke=10, blur=8))
        c.drawPath(sp, paint(STRING, a, stroke=9))
        draw_hook(c, self.x0, self.y, 40, a)
        draw_hook(c, self.x1, self.y, 40, a)
        n = len(self.ts)
        for i, t_ in enumerate(self.ts):
            if t < t_:
                continue
            u = (i + 0.5) / n
            hx = self.x0 + (self.x1 - self.x0) * u
            hy = self.sag(hx)
            ang = swing(t, t_, 10.0, 0.8, 0.4)
            ta = ramp(t, t_, 0.06)
            c.save(); c.translate(hx, hy); c.rotate(ang)
            c.drawLine(0, 0, 0, 60, paint(STRING, ta, stroke=6))
            c.translate(0, 40)
            w, h = self.w, self.h
            path = tag_path(w, h)
            sh = skia.Path(path); sh.offset(24, 36)
            c.drawPath(sh, paint((0, 0, 0), 0.5 * ta, blur=24))
            manila_fill(c, res, path, ta)
            c.drawPath(path, paint(MANILA_D, 0.8 * ta, stroke=4))
            c.drawCircle(0, 0.11 * w, 0.07 * w, paint(MANILA_D, ta, stroke=4))
            c.drawCircle(0, 0.11 * w, 0.03 * w, paint((14, 12, 16), ta))
            s = min(150, fit(res, self.label, w * 0.86, "stamp", 0.02))
            dtext(c, res, self.label, 0, h * 0.56, s, "stamp", paint(INK, 0.95 * ta), 0.02)
            s2 = min(96, fit(res, self.subs[i], w * 0.8, "stamp", 0.04))
            dtext(c, res, self.subs[i], 0, h * 0.82, s2, "stamp", paint(INK_RED, 0.9 * ta), 0.04)
            c.restore()


class PhotoClip(Item):
    """A photo print hanging from a wall hook in a steel bulldog clip, a printed caption strip clipped behind it.
    (x, y) = the hook; the print's top edge hangs `drop` below it."""
    z = 26

    def __init__(self, key, x, y, w, meta, caption=(), t_in=-5.0, drop=240.0, rot=0.0):
        super().__init__(t_in, None, None, True)
        self.key, self.x, self.y, self.w, self.drop, self.rot, self.caption = key, x, y, w, drop, rot, caption
        m = meta[key]
        self.h = w * m["h"] / m["w"]

    def cues(self):
        return [("pop", self.t_in, 0.35, {})] if self.t_in > 0 else []

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w, self.y - 300, self.x + self.w, self.y + self.drop + self.h + 900)

    def draw(self, c, res, t):
        a = 1.0
        dy = 0.0
        if self.t_in > 0:
            if t < self.t_in:
                return
            a = ramp(t, self.t_in, 0.1)
            dy = drop_y(t, self.t_in + 0.15, 160, 0.15)
        ang = self.rot + swing(t, self.t_in, 4.0)
        w, h = self.w, self.h
        bw = 0.045 * w
        c.save()
        c.translate(0, dy)
        c.rotate(ang, self.x, self.y)
        top = self.y + self.drop
        # caption strip behind the print, hanging out below it
        if self.caption:
            ch_ = 70 + sum(int(s * 1.25) for _, s, _ in self.caption) + 40
            sr = skia.Rect.MakeLTRB(self.x - w * 0.46, top + h - 40, self.x + w * 0.46, top + h + ch_)
            c.drawRect(sr.makeOffset(26, 40), paint((0, 0, 0), 0.5 * a, blur=26))
            c.drawRect(sr, paint(PAPER, a))
            yy = top + h + 60
            for (text, size, font) in self.caption:
                s = min(size, fit(res, text, w * 0.86, font, 0.03))
                yy += s * 1.05
                dtext(c, res, text, self.x, yy, s, font, paint(INK, 0.92 * a), 0.03)
                yy += s * 0.2
        r = skia.Rect.MakeLTRB(self.x - w / 2 - bw, top - bw, self.x + w / 2 + bw, top + h + bw)
        c.drawRect(r.makeOffset(40, 60), paint((0, 0, 0), 0.55 * a, blur=40))
        c.drawRect(r, paint(PAPER, a))
        img = res.image(self.key)
        ip = skia.Paint(AntiAlias=True); ip.setAlphaf(a)
        c.drawImageRect(img, skia.Rect.MakeLTRB(self.x - w / 2, top, self.x + w / 2, top + h), SAMPLING, ip)
        # the bulldog clip
        cw, chh = 0.36 * w, 230
        cr = skia.Rect.MakeLTRB(self.x - cw / 2, top - 90, self.x + cw / 2, top - 90 + chh)
        c.drawRoundRect(cr.makeOffset(24, 34), 20, 20, paint((0, 0, 0), 0.5 * a, blur=20))
        c.drawRoundRect(cr, 20, 20, shader_paint(lin((0, cr.top()), (0, cr.bottom()), [(220, 222, 226), (150, 154, 160), (90, 92, 98)], [0, 0.5, 1]), a))
        c.drawLine(cr.left() + 20, cr.top() + 40, cr.right() - 20, cr.top() + 40, paint((250, 250, 252), 0.6 * a, stroke=8))
        for s in (-1, 1):                                               # the wire handles up to the hook
            hp = skia.Path(); hp.moveTo(self.x + s * cw * 0.32, top - 80)
            hp.quadTo(self.x + s * cw * 0.3, self.y + 40, self.x, self.y + 30)
            c.drawPath(hp, paint((0, 0, 0), 0.4 * a, stroke=16, blur=8))
            c.drawPath(hp, paint(STEEL, a, stroke=12))
        c.restore()
        draw_hook(c, self.x, self.y + dy, 44, a)


# ------------------------------------------------------------------ the circular (a recreation) and the weigh ticket
class Clipboard(Item):
    """A hardboard clipboard hung on a nail, with a typed page (a RECREATION of RBI circular RBI/2013-14/292: its
    reference, date and title, grey rows for the body, and the one quoted sentence typed in full). The highlighter
    sweeps the quote between hl0 and hl1; the red pencil rings the date at t_ring."""
    z = 28

    def __init__(self, x, y, w, h, t_in=-5.0, hl0=None, hl1=None, t_ring=None, t_stamp=None):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.w, self.h, self.t_stamp = x, y, w, h, t_stamp
        self.hl0, self.hl1, self.t_ring = hl0, hl1, t_ring
        self.layout = None

    def cues(self):
        out = [("slide", self.t_in, 0.35, {})] if self.t_in > 0 else []
        if self.hl0:
            out.append(("marker", self.hl0, 0.35, {}))
        if self.t_ring:
            out.append(("pencil", self.t_ring, 0.3, {"dur": 0.45}))
        if self.t_stamp:
            out.append(("stamp", self.t_stamp, 0.3, {}))
        return out

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w / 2 - 300, self.y - 300, self.x + self.w / 2 + 300, self.y + self.h + 300)

    def _lay(self, res):
        """Positions of every line on the page (world coords, unrotated)."""
        if self.layout:
            return self.layout
        w = self.w
        px0, px1 = self.x - w / 2 + 150, self.x + w / 2 - 150
        pw = px1 - px0
        y = self.y + 430
        L = dict(px0=px0, px1=px1)
        L["head"] = (self.x, y + 120, min(150, fit(res, "RESERVE BANK OF INDIA", pw * 0.9, "docb", 0.04)))
        y += 120 + 150
        L["ref"] = (px0, y + 95, 92)
        L["date"] = (px1 - 70, y + 95, 92)
        y += 95 + 120
        title = F.RBI_TITLE
        words = title.split()
        s_t = 104
        lines, cur = [], ""
        for wd in words:
            test = (cur + " " + wd).strip()
            if text_width(res, test, s_t, "docb", 0.0) > pw * 0.92 and cur:
                lines.append(cur); cur = wd
            else:
                cur = test
        lines.append(cur)
        L["title"] = []
        for ln in lines:
            y += s_t * 1.25
            L["title"].append((ln, self.x, y, s_t))
        y += 90
        L["rows1"] = []
        for i in range(4):
            y += 80
            L["rows1"].append((px0, px1 - (0 if i < 3 else pw * 0.35), y))
        y += 110
        q = "\u201c" + F.RBI_QUOTE[0].upper() + F.RBI_QUOTE[1:] + ".\u201d"
        s_q = 190
        words = q.split()
        lines, cur = [], ""
        for wd in words:
            test = (cur + " " + wd).strip()
            if text_width(res, test, s_q, "doc", 0.0) > pw * 0.98 and cur:
                lines.append(cur); cur = wd
            else:
                cur = test
        lines.append(cur)
        L["quote"] = []
        y += 20
        for ln in lines:
            y += s_q * 1.32
            L["quote"].append((ln, px0, y, s_q))
        y += 90
        L["rows2"] = []
        for i in range(5):
            y += 80
            L["rows2"].append((px0, px1 - (0 if i < 4 else pw * 0.5), y))
        L["bottom"] = y
        self.layout = L
        return L

    def quote_box(self, res):
        L = self._lay(res)
        ln = L["quote"]
        x1 = max(px + text_width(res, s, sz, "doc") for s, px, y, sz in ln)
        return ln[0][1], ln[0][2] - ln[0][3], x1, ln[-1][2] + ln[-1][3] * 0.3

    def draw(self, c, res, t):
        a = 1.0
        dy = 0.0
        if self.t_in > 0:
            if t < self.t_in:
                return
            a = ramp(t, self.t_in, 0.1)
            dy = drop_y(t, self.t_in + 0.15, 160, 0.15)
        L = self._lay(res)
        x0, y0, w, h = self.x - self.w / 2, self.y, self.w, self.h
        ang = swing(t, self.t_in, 3.0)
        c.save()
        c.translate(0, dy)
        c.rotate(ang, self.x, self.y - 120)
        board = skia.Rect.MakeXYWH(x0, y0, w, h)
        c.drawRoundRect(board.makeOffset(46, 66), 50, 50, paint((0, 0, 0), 0.55 * a, blur=44))
        c.drawRoundRect(board, 50, 50, shader_paint(lin((x0, y0), (x0 + w, y0 + h), [(122, 82, 52), (96, 62, 38), (78, 48, 28)], [0, 0.5, 1]), a))
        c.drawCircle(self.x, y0 - 50, 60, paint((0, 0, 0), a))                          # the hanging hole
        pg = skia.Rect.MakeLTRB(x0 + 70, y0 + 170, x0 + w - 70, min(y0 + h - 70, L["bottom"] + 160))
        c.drawRect(pg.makeOffset(8, 12), paint((0, 0, 0), 0.25 * a, blur=10))
        c.drawRect(pg, paint(PAPER, a))
        # the typed page
        hx, hy, hs = L["head"]
        dtext(c, res, "RESERVE BANK OF INDIA", hx, hy, hs, "docb", paint((26, 26, 30), a), 0.04)
        rx, ry, rs = L["ref"]
        dtext(c, res, "RBI/2013-14/292", rx, ry, rs, "doc", paint((26, 26, 30), a), 0.0, "left")
        dx_, dy_, ds = L["date"]
        dw = dtext(c, res, "September 17, 2013", dx_, dy_, ds, "doc", paint((26, 26, 30), a), 0.0, "right")
        for (ln, lx, ly, ls) in L["title"]:
            dtext(c, res, ln, lx, ly, ls, "docb", paint((26, 26, 30), a), 0.0)
        for (r0, r1, ry_) in L["rows1"] + L["rows2"]:
            c.drawRoundRect(skia.Rect.MakeLTRB(r0, ry_ - 30, r1, ry_ + 6), 10, 10, paint((168, 166, 160), 0.75 * a))
        # the highlighter under the quote
        if self.hl0 and t >= self.hl0:
            u = ramp(t, self.hl0, max(0.2, self.hl1 - self.hl0))
            lines = L["quote"]
            total = sum(text_width(res, s, sz, "doc") for s, _, _, sz in lines)
            done = u * total
            for (s, lx, ly, sz) in lines:
                lw = text_width(res, s, sz, "doc")
                seg = clamp(done / lw) if lw else 0
                done -= lw
                if seg <= 0:
                    break
                hp = paint(HILITE, 0.78 * a)
                hp.setBlendMode(skia.BlendMode.kMultiply)
                c.drawRoundRect(skia.Rect.MakeLTRB(lx - 16, ly - sz * 0.86, lx + lw * seg + 10, ly + sz * 0.24), 18, 18, hp)
        for (s, lx, ly, sz) in L["quote"]:
            dtext(c, res, s, lx, ly, sz, "doc", paint((20, 20, 24), a), 0.0, "left")
        # a red rubber stamp: this page is a recreation
        if self.t_stamp is not None and t >= self.t_stamp:
            u = ramp(t, self.t_stamp, 0.16)
            k = 1 + 0.25 * (1 - ease_out_cubic(u))
            sx_, sy_ = self.x + w * 0.2, L["rows2"][2][2] + 40
            ss = 118
            c.save(); c.translate(sx_, sy_); c.rotate(-6.0); c.scale(k, k)
            tw = text_width(res, "RECREATION", ss, "stamp", 0.08)
            box = skia.Rect.MakeLTRB(-tw / 2 - 40, -ss * 1.0, tw / 2 + 40, ss * 0.3)
            c.saveLayer(box.makeOutset(30, 30), None)
            c.drawRoundRect(box, 14, 14, paint(INK_RED, 0.9 * a * u, stroke=10))
            dtext(c, res, "RECREATION", 0, 0, ss, "stamp", paint(INK_RED, 0.92 * a * u), 0.08)
            wear_knock(c, res, box.makeOutset(30, 30), 0.55)
            c.restore(); c.restore()
        # red pencil ring around the date
        if self.t_ring and t >= self.t_ring:
            u = ramp(t, self.t_ring, 0.45)
            rr = skia.Rect.MakeLTRB(dx_ - dw - 95, dy_ - ds * 1.35, dx_ + 85, dy_ + ds * 0.7)
            rp = skia.Path(); rp.addOval(rr)
            c.drawPath(partial_path(rp, u), paint(PENCIL, 0.9 * a, stroke=14))
        # the steel clip at the top
        cr = skia.Rect.MakeLTRB(self.x - 420, y0 + 40, self.x + 420, y0 + 260)
        c.drawRoundRect(cr.makeOffset(26, 36), 30, 30, paint((0, 0, 0), 0.5 * a, blur=22))
        c.drawRoundRect(cr, 30, 30, shader_paint(lin((0, cr.top()), (0, cr.bottom()), [(226, 228, 232), (160, 164, 170), (98, 100, 106)], [0, 0.5, 1]), a))
        c.drawCircle(self.x - 300, y0 + 150, 26, paint((70, 72, 78), a))
        c.drawCircle(self.x + 300, y0 + 150, 26, paint((70, 72, 78), a))
        c.restore()
        draw_hook(c, self.x, self.y - 50 + dy, 46, a)


class Ticket(Item):
    """A printed weigh ticket hung on a nail by a punched hole: a header, then rows that print on at their times.
    rows = [dict(text, size, dy, t, rgb, blank, font, align)]; blank=True draws a '₹ ______' field at the right."""
    z = 36

    def __init__(self, x, y, w, h, rows, t_in=-5.0, title=None):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.w, self.h, self.rows, self.title = x, y, w, h, rows, title

    def cues(self):
        out = [("slide", self.t_in, 0.35, {})] if self.t_in > 0 else []
        return out + [("tick", r["t"], 0.4, {}) for r in self.rows if r.get("t") and r["t"] > 0]

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w / 2 - 300, self.y - 300, self.x + self.w / 2 + 300, self.y + self.h + 300)

    def draw(self, c, res, t):
        a = 1.0
        dy = 0.0
        if self.t_in > 0:
            if t < self.t_in:
                return
            a = ramp(t, self.t_in, 0.1)
            dy = drop_y(t, self.t_in + 0.15, 140, 0.15)
        ang = swing(t, self.t_in, 3.0)
        x0, y0, w, h = self.x - self.w / 2, self.y, self.w, self.h
        c.save()
        c.translate(0, dy)
        c.rotate(ang, self.x, self.y)
        card = skia.Rect.MakeXYWH(x0, y0, w, h)
        c.drawRect(card.makeOffset(40, 60), paint((0, 0, 0), 0.55 * a, blur=40))
        cp = skia.Path(); cp.addRect(card)
        manila_fill(c, res, cp, a, (236, 222, 186))
        c.drawRect(card.makeInset(46, 46), paint(INK_RED, 0.7 * a, stroke=8))
        c.drawRect(card.makeInset(64, 64), paint(INK_RED, 0.5 * a, stroke=3))
        c.drawCircle(self.x, y0 + 110, 34, paint((14, 12, 16), a))
        c.drawCircle(self.x, y0 + 110, 46, paint(MANILA_D, a, stroke=6))
        if self.title:
            text, size, dy_ = self.title
            s = min(size, fit(res, text, w - 260, "stamp", 0.06))
            dtext(c, res, text, self.x, y0 + dy_, s, "stamp", paint(INK_RED, 0.95 * a), 0.06)
        for r in self.rows:
            tr = r.get("t")
            if tr is not None and tr > 0 and t < tr:
                continue
            ra = a * (ramp(t, tr, 0.06) if tr and tr > 0 else 1.0)
            font = r.get("font", "stamp")
            size = r["size"]
            yy = y0 + r["dy"]
            rgb = r.get("rgb", INK)
            if r.get("rule"):
                c.drawLine(x0 + 140, yy, x0 + w - 140, yy, paint(INK, 0.7 * ra, stroke=6))
                continue
            lx = x0 + 140
            avail = w - 280 - (r.get("blank_w", 760) if r.get("blank") else 0)
            s = min(size, fit(res, r["text"], avail, font, 0.02))
            if r.get("align") == "center":
                dtext(c, res, r["text"], self.x, yy, s, font, paint(rgb, 0.95 * ra), 0.02)
            else:
                dtext(c, res, r["text"], lx, yy, s, font, paint(rgb, 0.95 * ra), 0.02, "left")
            if r.get("blank"):
                bx1 = x0 + w - 140
                bx0 = bx1 - r.get("blank_w", 760) + 60
                dtext(c, res, "\u20b9", bx0, yy, s, "brass", paint(rgb, 0.95 * ra), 0.0, "left")
                c.drawLine(bx0 + s * 0.62, yy + 10, bx1, yy + 10, paint(rgb, 0.8 * ra, stroke=7))
        c.restore()
        draw_hook(c, self.x, y0 + 110 + dy, 40, a)


# ------------------------------------------------------------------ the film
def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    BOARD.make()                                                   # assets/prep/tiles.png (once)
    look = dict(LOOKS["night"], board="tiles.png", bg=BG, grade=(1.02, 1.0, 0.97), dim=DIM, glow=0.22, vignette=0.62,
                grain=0.02, curve=0.2)
    film = Film(dur, fps=30, look=look)
    tb = TileBoard()
    film.items[film.items.index(film.board)] = tb
    film.board = tb
    kit.use_look("night")
    kit._cur.update(ink=CREAM, mute=CREAM_D, accent=BRASS, good=BRASS, bad=E_RED, dim=DIM)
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

    def blk(t, key, pad=(70, 110, 70, 70), **kw):
        x0, y0, x1, y1 = ext[key]
        return frame_box(t, x0 - pad[0], y0 - pad[1], x1 + pad[2], y1 + pad[3], **kw)

    def veil(key, t_in, pad=500):
        x0, y0, x1, y1 = ext[key]
        v = add(Veil(film, x0 - pad, y0 - pad, x1 + pad, y1 + pad, t_in))
        veils.append(v)
        return v

    GAP = 1150                                                     # between clusters (> the veil's 500 px margin x 2)
    t_back = L(13) + 0.05

    # ============================================================ A  HOOK (frame 0): lines 1, 13
    A0 = -2900.0
    t_int, t_who = W(1, "interest") - 0.05, W(1, "who") - 0.05
    sw, sh_ = 3150.0, 1350.0
    s1 = add(EnamelSign(XL - 120, A0, sw, sh_, [("NO-COST EMI", 300, E_BLUE, 470), (F.ZERO_TXT + " INTEREST", 560, E_RED, 1110)],
                        -5.0, drop=560, ground=CREAM, border=E_BLUE, tilt=7.0, seed=3, pulses=(t_back + 0.7,)))
    wA = 1300.0
    hw = add(HangWeight(s1, sw - 150, sh_ - 70, wA, [(F.INTEREST_TXT, 420, 330), ("INTEREST", 150, 108)], link=200,
                        pulses=(t_int,)))
    for (lx, ly) in ((0, 0), (sw, 0), (0, sh_), (sw, sh_)):
        px_, py_ = s1.local(lx, ly, 0.0)
        grow("A", px_, py_, px_, py_)
    grow("A", s1.hx - 60, A0 - 60, s1.hx + 60, A0 + 60)
    bx0, by0, bx1, by1 = hw.body_box(0.0)
    grow("A", bx0, by0, bx1, by1)
    WW, WH = 2100.0, 1520.0                                         # WHO PAYS? hangs left of the weight
    wx = XL - 900
    blx, bly = s1.local(0, sh_, 0.0)
    brx, bry = s1.local(sw, sh_, 0.0)
    yW = bly + (bry - bly) * (wx + WW / 2 - blx) / (brx - blx) + 200       # under sign 1's bottom edge
    s2 = add(EnamelSign(wx, yW, WW, WH, [("WHO", 600, CREAM, 690), ("PAYS?", 600, CREAM, 1290)], -5.0, drop=260,
                        ground=E_RED, border=CREAM, tilt=-1.5, seed=5, pulses=(t_who,), chain=(150, 146, 150)))
    assert wx + WW / 2 + 250 < bx0, (wx + WW / 2, bx0)
    for (lx, ly) in ((0, 0), (WW, 0), (0, WH), (WW, WH)):
        px_, py_ = s2.local(lx, ly, 0.0)
        grow("A", px_, py_, px_, py_)
    eA = ext["A"]
    add(Flash(bx0 + wA / 2, (by0 + by1) / 2, 1300, t_int, a=0.24))
    add(Flash(XL, yW + 800, 1700, t_who, a=0.18, rgb=(255, 140, 120)))
    add(Glow(XL, (eA[1] + eA[3]) / 2, 4300, a=0.08))
    add(Glow(XL - 400, A0 + 900, 2600, a=0.06))

    def a_key(t, k=1.0, rot=-0.3, strength=0.22):
        return blk(t, "A", k=k, rot=rot, strength=strength, light=(XL, (eA[1] + eA[3]) / 2), zmax=0.98)

    zA = a_key(0.0)
    a_key(t_int + 0.2, k=1.006, rot=-0.2)
    a_key(E(1) + 0.1, k=1.012, rot=-0.1, strength=0.26)

    # ============================================================ B  THE EXAMPLE (lines 2, 3)
    B0 = eA[3] + GAP
    t2, t3 = L(2), L(3)
    t_35, t_375 = W(2, "thirty-five") - 0.03, W(2, "three") - 0.03
    t_six, t_14 = W(3, "six") - 0.05, W(3, "fourteen") - 0.05
    pw_ = 1400.0
    ph_ = pw_ * doc.meta["P01"]["h"] / doc.meta["P01"]["w"]
    phx, phy = XL - 1080, B0 + 80
    add(PhotoClip("P01", phx, phy, pw_, doc.meta, caption=(("A CARD PAYMENT (ILLUSTRATION)", 104, "stamp"),
                                                           ("PHOTO: RAWPIXEL · CC0", 92, "stamp")),
                  t_in=t2 - 0.1, drop=250, rot=-1.0))
    grow("B", phx - pw_ / 2 - 80, phy - 80, phx + pw_ / 2 + 80, phy + 250 + ph_ + 380)
    tgx, tgy = XL + 960, B0 + 40
    TW, TH = 1650.0, 2780.0
    tag_rows = [
        dict(text="SBI CARD'S", size=150, dy=420, rgb=INK),
        dict(text="WORKED EXAMPLE", size=150, dy=600, rgb=INK),
        dict(text="PRICE", size=140, dy=830, rgb=INK_RED),
        dict(text=F.PRICE_TXT, size=440, dy=1260, rgb=INK, t=t_35, q=True),
        dict(text=F.USD_TXT, size=270, dy=1590, rgb=INK, t=t_375, q=True),
        dict(text="AT ₹93.44 PER $, 18 NOV 2026", size=104, dy=1740, rgb=INK, t=t_375 + 0.15),
        dict(text=F.MONTHS_TXT, size=210, dy=2090, rgb=INK_RED, t=t_six, stamp=True, rot=-4.0),
        dict(text="14% PER YEAR", size=210, dy=2420, rgb=INK_BLUE, t=t_14, stamp=True, rot=3.0),
        dict(text="ON A REDUCING BALANCE", size=104, dy=2575, rgb=INK_BLUE, t=t_14 + 0.25),
        dict(text="SBI CARD NO COST EMI TERMS · CHECKED 25 NOV 2026", size=74, dy=2705, rgb=INK),
    ]
    assert tag_rows[7]["text"] == F.RATE_NUM_TXT + " PER YEAR" and tag_rows[5]["text"] == "AT " + F.FX_TXT.split(" · ")[0][3:] + ", 18 NOV 2026"
    ptag = add(Tag((tgx, tgy), TW, TH, tag_rows, t_in=t2 - 0.05, string=260, rot=1.2, swing_amp=5.0))
    hk = add(Hook(tgx, tgy, 46, t2 - 0.05))
    grow("B", tgx - TW / 2 - 60, tgy - 60, tgx + TW / 2 + 60, tgy + 260 + TH + 40)
    eB = ext["B"]
    add(Glow(XL, (eB[1] + eB[3]) / 2, 4400, a=0.07))
    blk(t2 + 0.35, "B", k=0.99, rot=0.3, light=(XL, (eB[1] + eB[3]) / 2))
    ty0 = tgy + 260
    tb0, tb1 = (tgx - TW / 2 - 60, ty0 - 380), (tgx + TW / 2 + 260, ty0 + TH + 60)      # the whole price tag
    blk(t2 + 0.7, "B", k=1.005, rot=0.25, light=(XL, (eB[1] + eB[3]) / 2))
    frame_box(t2 + 1.25, *tb0, *tb1, rot=0.2, zmax=1.3, light=(tgx, ty0 + 1100))
    frame_box(t_375 + 0.3, *tb0, *tb1, k=1.01, rot=0.1, zmax=1.3, light=(tgx, ty0 + 1300))
    frame_box(t_six + 0.05, *tb0, *tb1, k=1.02, rot=-0.1, zmax=1.3, light=(tgx, ty0 + 2000))
    frame_box(E(3), *tb0, *tb1, k=1.03, rot=-0.2, zmax=1.3, light=(tgx, ty0 + 2200))
    veil("A", t2 + 0.1)

    # ============================================================ C  THE BALANCE (lines 4-9)
    C0 = eB[3] + GAP
    t4, t5, t6, t7, t8, t9 = L(4), L(5), L(6), L(7), L(8), L(9)
    t_w1 = W(4, "eighty-six") - 0.1                                   # the interest lands mid-number
    t_w2 = W(5, "brand") + 0.05
    t_lvl = W(5, "discount")
    t_catch = W(7, "But") + 0.02
    t_you = W(8, "You")
    t_gst, t_250 = W(8, "G-S-T") - 0.02, W(8, "two") - 0.03
    t_fee, t_99 = W(9, "processing") + 0.05, W(9, "ninety-nine") - 0.03
    BH, PW, CHN = 1350.0, 1550.0, 1250.0
    yp = C0 + 1960
    bal = add(Balance(XL, yp, BH, CHN, PW, events=[(t_w1, F.TILT_INTEREST), (t_w2, F.TILT_LEVEL + 1.2),
                                                    (t_lvl, F.TILT_LEVEL), (t_gst, F.TILT_GST), (t_fee, F.TILT_FEE)],
                      t_you=t_you))
    bal.add_weight("L", -390, "brass", 660, [(F.INTEREST_TXT, 230, 205), ("INTEREST", 92, 72)], t_w1)
    bal.add_weight("R", 0, "brass", 660, [(F.INTEREST_TXT, 230, 205), ("DISCOUNT", 92, 72)], t_w2)
    bal.add_weight("L", 170, "iron", 390, [("GST", 150, 128), (F.GST_RATE_TXT, 92, 40)], t_gst)
    bal.add_weight("L", 590, "iron", 400, [("FEE", 150, 128), ("+ GST", 84, 40)], t_fee)
    grow("C", XL - BH - PW / 2 - 40, bal.hook_y - 800, XL + BH + PW / 2 + 40, yp + CHN + 70 + 0.235 * PW + 260)
    # THE CATCH: a red enamel sign over the left pan (line 7); YOU PAY: a red tab on the fork (line 8)
    catch = add(EnamelSign(XL - 1420, C0 + 60, 1500, 640, [("THE CATCH", 300, CREAM, 430)], t_catch, drop=240,
                           ground=E_RED, border=CREAM, seed=8, swing_amp=10.0, chain=(150, 146, 150)))
    grow("C", XL - 1420 - 790, C0 - 20, XL - 1420 + 790, C0 + 60 + 240 + 640 + 60)
    # the tags under the pans: the brand's discount (line 5); GST and the fee, from HDFC Bank (lines 8, 9)
    rtag = add(Tag(lambda t: bal.pan_ring("R", t), 1150, 820,
                   [dict(text="THE BRAND'S", size=140, dy=300), dict(text="DISCOUNT", size=140, dy=470),
                    dict(text=F.CASHBACK_PCT_TXT + " OFF, UP FRONT", size=104, dy=620, rgb=INK_RED),
                    dict(text="SBI CARD: 'INTEREST SUBVENTION'", size=76, dy=740)],
                   t_in=t_w2 + 0.25, string=120, rot=-2.0, swing_amp=7.0))
    t_18 = W(8, "eighteen") - 0.05
    ltag = add(Tag(lambda t: bal.pan_ring("L", t), 1300, 1560,
                   [dict(text="YOU PAY", size=220, dy=420, rgb=INK_RED, t=t_you + 0.15, stamp=True, rot=-3.0),
                    dict(text=F.GST_RATE_TXT + " GST ON THE INTEREST", size=110, dy=640, t=t_18),
                    dict(text="≈ " + F.GST_TXT, size=230, dy=900, rgb=INK_RED, t=t_250, q=True),
                    dict(text="+ PROCESSING FEE", size=120, dy=1090, t=t_fee),
                    dict(text=F.FEE_TXT + " + GST", size=200, dy=1320, rgb=INK_RED, t=t_99, q=True),
                    dict(text="HDFC BANK · CHECKED 25 NOV 2026", size=74, dy=1470, t=t_99 + 0.2)],
                   t_in=t_you, string=110, rot=1.5, swing_amp=6.0))
    assert F.GST_TXT == "₹250" and F.FEE_TXT == "₹99–₹699"
    lbot = bal.pan_ring("L", 0.0)[1] + 110 + 1560 + 80
    grow("C", XL - BH - PW / 2 - 40, yp, XL + BH + PW / 2 + 40, lbot)
    # the six payments under the balance (line 6)
    t_pay = W(6, "six") - 0.05
    t_p35 = W(6, "thirty-five") - 0.03
    yrow = yp + CHN + 70 + 0.235 * PW + 30 + 110 + 1560 + 420
    ts = [t_pay + 0.09 * i for i in range(F.MONTHS)]
    add(PayRow(XL - 1700, XL + 1700, yrow, ts, F.EMI_TXT, [f"MONTH {i + 1}" for i in range(F.MONTHS)], w=500, h=600,
               t_in=t6 - 0.1))
    grow("C2", XL - 1780, yrow - 80, XL + 1780, yrow + 760)
    yplate = yrow + 880
    plate = add(BrassPlate(XL, yplate, 3000, 880,
                           [(f"LOAN {F.LOAN_TXT} = {F.PRICE_TXT} − {F.INTEREST_TXT}", 138, 230, t6 + 0.05, None),
                            (f"{F.MONTHS} × {F.EMI_TXT} ≈ {F.TOTAL_TXT}", 300, 590, t_p35, None),
                            ("= THE PRICE", 190, 790, t_p35 + 0.25, None)], t_in=t6 + 0.05))
    grow("C2", XL - 1560, yplate, XL + 1560, yplate + 880)
    eC = ext["C"]
    eC2 = ext["C2"]
    add(Glow(XL, yp - 200, 4800, a=0.08))
    add(Glow(XL, yrow + 600, 3800, a=0.06))
    # camera: down onto the left pan as the interest drops in, out to the whole balance; the right pan levels it
    lpx, lpy = bal.pan("L", 0.0)
    rpx, rpy = bal.pan("R", 0.0)
    whole = (eC[0], eC[1], eC[2], eC[3])
    frame_box(t4 + 0.4, lpx - 950, lpy - 1150, lpx + 1050, lpy + 600, rot=0.3, zmax=1.15, light=(lpx, lpy - 300))
    frame_box(t_w1 + 0.5, lpx - 950, lpy - 1100, lpx + 1050, lpy + 700, k=1.0, rot=0.2, zmax=1.15, light=(lpx, lpy))
    frame_box(E(4) - 0.1, *whole, rot=0.0, strength=0.2, light=(XL, yp))
    frame_box(t_w2 + 0.2, *whole, k=1.0, rot=-0.1, strength=0.2, light=(XL + 300, yp))
    frame_box(t_lvl + 0.3, eC[0] + 700, eC[1], eC[2] - 700, eC[3], rot=-0.1, strength=0.24, light=(XL, yp - 300))
    frame_box(E(5) + 0.15, eC[0] + 700, eC[1], eC[2] - 700, eC[3], k=1.01, rot=0.0, strength=0.24, light=(XL, yp - 300))
    # line 6: down to the payments; the balance above sinks back into the wall meanwhile
    frame_box(t6 + 0.35, eC2[0] - 60, eC2[1] - 120, eC2[2] + 60, eC2[3] + 80, rot=0.2, zmax=1.0, light=(XL, yrow + 500))
    frame_box(t_p35 + 0.2, eC2[0] - 60, eC2[1] - 100, eC2[2] + 60, eC2[3] + 80, k=1.02, rot=0.1, zmax=1.0, light=(XL, yplate + 500))
    frame_box(E(6) + 0.05, eC2[0] - 60, eC2[1] - 100, eC2[2] + 60, eC2[3] + 80, k=1.03, rot=0.05, zmax=1.0, light=(XL, yplate + 500))
    add(Veil(film, eC[0] - 300, eC[1] - 300, eC[2] + 300, eC2[1] - 160, t6 + 0.05, t_out=t7 - 0.45, strength=0.93, dur=0.45))
    # lines 7-9: THE CATCH over the left half; then the left pan and its tag
    cx0 = XL - BH - PW / 2 - 100
    cx1 = XL + 420
    frame_box(t_catch + 0.25, *whole, rot=-0.2, strength=0.22, light=(XL - 900, C0 + 1300))
    frame_box(E(7) + 0.05, *whole, k=1.02, rot=-0.1, strength=0.24, light=(XL - 1000, C0 + 1400))
    ltop = lpy - 1050
    frame_box(t_you + 0.45, lpx - 1000, ltop, lpx + 1050, lbot, rot=0.1, zmax=1.2, light=(lpx + 100, lpy + 300))
    frame_box(t_250 + 0.2, lpx - 1000, ltop + 50, lpx + 1050, lbot + 60, k=1.01, rot=0.0, zmax=1.2, light=(lpx + 150, lpy + 600))
    frame_box(t_fee + 0.2, lpx - 1000, ltop + 60, lpx + 1050, lbot + 160, rot=-0.1, zmax=1.2, light=(lpx + 200, lpy + 800))
    frame_box(t_99 + 0.45, lpx - 1000, ltop + 80, lpx + 1050, lbot + 200, k=1.01, rot=-0.2, zmax=1.2, light=(lpx + 200, lpy + 900))
    wide9 = (eC[0], eC[1], eC[2], lbot + 300)
    frame_box(E(9) - 0.45, *wide9, rot=0.0, strength=0.2, light=(XL - 600, yp + 400))
    frame_box(E(9) + 0.25, *wide9, k=1.005, rot=0.1, strength=0.2, light=(XL - 600, yp + 400))
    veil("C2", t7 + 0.05, pad=300).strength = 0.97
    veil("B", t4 + 0.05)

    # ============================================================ E  THE CHECK (lines 11, 12): top of the right column
    t11, t12 = L(11), L(12)
    t_pmt, t_fee11, t_tax, t_cmp = W(11, "payment") - 0.05, W(11, "fee") - 0.05, W(11, "tax") - 0.05, W(12, "compare") - 0.05
    E0 = A0 - 60
    chk = add(EnamelSign(XR, E0, 3000, 900, [("THE CHECK", 470, E_BLUE, 640)], t11 + 0.15, drop=330, ground=CREAM,
                         border=E_BLUE, seed=11, swing_amp=8.0))
    grow("E", XR - 1500, E0 - 60, XR + 1500, E0 + 330 + 900)
    ky = E0 + 330 + 900 + 260
    TKW, TKH = 3200.0, 2750.0
    rows = [
        dict(text="BEFORE YOU PICK EMI, ADD UP:", size=150, dy=430, t=t11 + 0.3, rgb=INK_RED),
        dict(text="ALL YOUR EMIs", size=245, dy=790, t=t_pmt, blank=True),
        dict(text="+ PROCESSING FEE", size=245, dy=1120, t=t_fee11, blank=True),
        dict(text="+ GST", size=245, dy=1450, t=t_tax, blank=True),
        dict(rule=True, text="", size=0, dy=1600, t=t_cmp),
        dict(text="VS THE PRICE FOR PAYING UPFRONT", size=200, dy=1900, t=t_cmp, rgb=INK_RED),
        dict(text="(OR WITH ITS DISCOUNT)", size=180, dy=2160, t=t_cmp + 0.2, blank=True, rgb=INK_RED),
        dict(text="FEES VARY BY BANK, CARD AND OFFER: READ THE TERMS", size=96, dy=2490, t=t_cmp + 0.5),
    ]
    tk = add(Ticket(XR, ky, TKW, TKH, rows, t_in=t11 + 0.1, title=None))
    grow("E", XR - TKW / 2 - 60, ky - 60, XR + TKW / 2 + 60, ky + TKH + 60)
    eE = ext["E"]

    # ============================================================ D  RBI, 2013 (line 10): under E in the right column
    t10 = L(10)
    t_2013, t_zero, t_non = W(10, "twenty") + 0.1, W(10, "zero") - 0.05, W(10, "non-existent") + 0.35
    D0 = eE[3] + GAP + 120
    CBW, CBH = 3100.0, 3600.0
    cb = add(Clipboard(XR, D0, CBW, CBH, t_in=t10 - 0.2, hl0=t_zero, hl1=t_non, t_ring=t_2013, t_stamp=t10 + 0.35))
    grow("D", XR - CBW / 2 - 60, D0 - 150, XR + CBW / 2 + 60, D0 + CBH + 60)
    eD = ext["D"]
    add(Glow(XR, (eD[1] + eD[3]) / 2, 4300, a=0.07))
    add(Glow(XR, (eE[1] + eE[3]) / 2, 4300, a=0.07))
    blk(t10 + 0.3, "D", k=0.99, rot=0.3, light=(XR, D0 + 1500))
    blk(t_2013 + 0.3, "D", k=1.0, rot=0.15, light=(XR - 600, D0 + 700))
    qx0, qy0, qx1, qy1 = cb.quote_box(res)
    pgx0, pgx1 = XR - CBW / 2 + 70, XR + CBW / 2 - 70                     # the page's full width: no word cut
    frame_box(t_zero - 0.1, pgx0 - 40, qy0 - 1150, pgx1 + 40, qy1 + 450, rot=0.0, zmax=1.35, light=((qx0 + qx1) / 2, (qy0 + qy1) / 2))
    frame_box(E(10) + 0.1, pgx0 - 40, qy0 - 1150, pgx1 + 40, qy1 + 450, k=1.01, rot=-0.15, zmax=1.35, light=((qx0 + qx1) / 2, (qy0 + qy1) / 2))
    veil("C", t10 + 0.05, pad=300)

    # E camera: up to the check
    blk(t11 + 0.35, "E", k=0.99, rot=-0.3, light=(XR, eE[1] + 1500))
    blk(t_fee11 + 0.1, "E", k=1.0, rot=-0.15, light=(XR, ky + 1000))
    blk(t_cmp + 0.2, "E", k=1.01, rot=0.0, light=(XR, ky + 1700))
    blk(E(12) + 0.05, "E", k=1.015, rot=0.1, light=(XR, ky + 1800))
    veil("D", t11 + 0.05)

    # props in the gutter, which only the whips pass over
    add(Conduit(420.0, -9000.0, 30000.0))
    add(Lamp(-120.0, (eB[1] + eB[3]) / 2 - 800, 1.1))
    add(Glow(300, (eB[1] + eB[3]) / 2 - 500, 2400, a=0.10))

    # clusters of a column may not come closer than GAP (the veils' margins would dim a neighbour)
    assert ext["C2"][1] - ext["C"][3] >= 150, (ext["C"], ext["C2"])        # C2 = the payments, under the balance
    for col_ in (("A", "B", "C"), ("E", "D")):
        for a_, b_ in zip(col_, col_[1:]):
            assert ext[b_][1] - ext[a_][3] >= GAP - 400, (a_, b_, ext[a_], ext[b_])
    for k_, e_ in ext.items():
        assert e_[2] - e_[0] < 4600, (k_, e_[2] - e_[0])

    # ============================================================ the loop: a whip back to the frame-0 key
    for v in veils:
        v.t_out = t_back - 0.25
    a_key(t_back + 0.7, k=1.012, rot=-0.25)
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
    add(SourceLine(F.SOURCE_LINE))
    cue("boom", t_lvl, 0.3)
    cue("riser", t7 - 0.9, 0.14, dur=0.8)
    cue("shimmer", t_p35, 0.18)
    film._zA = zA
    film._layout = {k: tuple(round(v) for v in e) for k, e in ext.items()}
    film._timing_report = T.report()
    return film
