"""107 HOW DID INFOSYS START? WITH ₹10,000. ITS IPO NEARLY FLOPPED.  Vertical Short (1080x1920) on this film's own
board, THE GLASS-TOPPED DESK (make_board.py): the camera hangs straight above a 1980s Indian office desk at night, a
thick sheet of plate glass laid over oxblood felt, under a warm desk lamp. Everything belongs to that desk. Lettering
is ETCHED (frosted) into the glass or GILDED on it in gold leaf, the way office glass was lettered, and each letter
throws a faint shadow down onto the felt a finger below. On the glass lie typed index cards and paper name slips, a
strip of gold card that is snipped in two, a paper disc with a wedge cut out of it, a photo print, a steel ruler, a
rubber stamp's red ink, red pencil and a highlighter, a fountain pen and a steel tumbler of filter coffee. Everything
on the glass casts two shadows: a tight one on the glass, and a long soft one on the felt beneath it.

One colour per meaning, kept the whole film: GOLD (gilding, gold card) = money and figures; FROST (etched white) =
words; RED (pencil, stamp ink) = the catch and the criticism; YELLOW highlighter only on his own admission.

Remake of 054_narayana_murthy: every figure comes from facts.py (the old spec's constants, source comments and asserts,
plus checks of every string shown); script.json fact_notes maps them line by line. Nothing was researched again.
Figures appear whole on their word (land=True): no frame ever shows a passing number.

    left column (x = XL, the camera goes DOWN)         right column (x = XR, the camera goes UP)
    A  HOOK (frame 0): 1981 / HOW DID ₹10,000 BECOME   H  THE LESSON: START SMALL; the steel ruler, one inch a
       INFOSYS? / $20.2 BILLION A YEAR (lines 1-2)        year, 1981 to 1993: 12 YEARS (lines 11-12)
    B  PUNE, 2 JULY 1981: seven name slips (line 3)    G  2024: "I WAS WRONGLY IDEALISTIC." / 2023: 70 HOURS A
    C  SUDHA MURTY'S MONEY: the gold strip snipped,       WEEK, CRITICISED (lines 9-10)
       ₹10,000 of ₹10,250; her words (lines 4-5)       F  1999: the Nasdaq print (line 8)
    D  THE CATCH: FEBRUARY 1993, UNDERSUBSCRIBED (6)   E  the paper disc, 13% cut out: MORGAN STANLEY (line 7)

Camera: down the left column A -> D, a whip right to E, up the right column E -> H, and on "It all began with..." a
level whip left across the top of the desk onto the frame-0 key of A: the last frame is the first frame, so it loops.

World units are 4K px at zoom 1; a vertical frame at zoom z shows 3840/z x 6827/z. kit.Cam keeps every hero in the top
70 % / left 88 %; kit.CaptionBand keeps the caption band clean (the felt again). Every time comes from the voice
(kit.Timing + audio/words.json).

Fonts (films/*/fonts/ is not in git; rebuild them if missing): fonts/etch.ttf and etchm.ttf are static instances of
Eczar (Rosetta Type, SIL OFL 1.1) at weights 800 and 600, made with fontTools from Google Fonts' Eczar[wght].ttf;
fonts/type.ttf is Special Elite (Apache 2.0), cond.ttf Bebas Neue and hand.ttf Homemade Apple, as in 104 (see
fonts/LICENSES.txt).

Items written here: Glass (etched or gilded lettering in the glass, shadow on the felt, glints), GlassSheen (the
glass's reflections, hairline scratches and dust), Card (typed index card or paper slip), GoldStrip (gold card that is
snipped and slides apart), Disc (paper disc whose wedge is marked, cut and slides out), Ruler (steel inch rule),
Tumbler (steel tumbler of filter coffee), FountainPen, FeltVeil (an old cluster sinks back into the felt), RuleLine
(a thin etched rule); Glow and Flash come from 101-104.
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
from engine import (LOOKS, SAMPLING, Film, Item, PenMark, Print, Stamp, clamp, ease_in_out,  # noqa: E402
                    ease_out_cubic, paint, partial_path, ramp, rot_point, text_width, tile_image)

# ------------------------------------------------------------------ the look
FROST = (234, 228, 220)          # etched glass (frosted letters catch the lamp)
FROST_M = (206, 196, 190)        # small etched print
GOLD = (242, 194, 78)            # gold leaf, mid tone
GOLD_HI = (255, 236, 168)
GOLD_LO = (170, 112, 28)
GOLD_EDGE = (44, 22, 6)          # the signwriter's dark outline round gilt letters
RED = (226, 62, 52)              # red pencil / red on the glass
STAMP = (184, 30, 24)            # rubber-stamp ink on paper
PAPER = (247, 242, 230)
PAPER_EDGE = (214, 204, 186)
INK = (30, 27, 30)               # typewriter ink
INK_M = (92, 84, 82)
RULE_RED = (220, 96, 100)        # index-card rules
RULE_BLUE = (138, 168, 212)
NAVY = (10, 22, 40)
BG = (20, 6, 9)
DIM = (5, 2, 3)
WARM = (255, 212, 166)           # the desk lamp

XL, XR = -2450, 2450             # column centres
CW = 3400                        # cluster width
FH = kit.FORMATS["short"]["fh"]
SH_DX, SH_DY = 40, 64            # where the lamp throws a letter's shadow onto the felt (the glass is ~a finger thick)


# ------------------------------------------------------------------ helpers
def rrect(x0, y0, x1, y1, r):
    return skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y1), r, r)


def dtext(c, res, text, x, y, size, font, p, track=0.0, align="center"):
    """draw_text with any paint (blur, stroke, shader), letter tracking as the engine does it."""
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


def drop(t, t_in, dur=0.32):
    """A thing laid on the glass: (scale, alpha, lift 0..1)."""
    if t_in <= 0:
        return 1.0, 1.0, 0.0
    u = ramp(t, t_in, dur)
    return 1 + 0.12 * (1 - ease_out_cubic(u)), ramp(t, t_in, 0.07), 1 - ease_out_cubic(u)


def mult(a):
    p = skia.Paint(); p.setAlphaf(clamp(a)); p.setBlendMode(skia.BlendMode.kMultiply)
    return p


def shadow2(c, shape, a, lift=0.0):
    """The glass desk's double shadow: a tight one on the glass, a long soft one on the felt below it.
    shape(paint) draws the outline (a rrect, a path) with the paint it is given."""
    c.save(); c.translate(10 + 26 * lift, 16 + 40 * lift)
    shape(paint((0, 0, 0), 0.42 * a, blur=10 + 26 * lift))
    c.restore()
    c.save(); c.translate(52 + 40 * lift, 82 + 60 * lift)
    shape(paint((0, 0, 0), 0.30 * a, blur=48 + 36 * lift))
    c.restore()


def gold_shader(y_top, y_bot, x0=0.0, x1=1.0, k=1.0):
    """Gold leaf: a bright band near the top of the letter, deep gold at the foot."""
    cols = [skia.Color(*lerp(GOLD, GOLD_HI, k * 0.9)), skia.Color(*GOLD), skia.Color(*lerp(GOLD, GOLD_HI, 0.55)),
            skia.Color(*lerp(GOLD_LO, GOLD, 0.35)), skia.Color(*GOLD_LO)]
    return skia.GradientShader.MakeLinear([skia.Point(x0, y_top), skia.Point(x0 + (x1 - x0) * 0.08, y_bot)], cols,
                                          [0.0, 0.32, 0.5, 0.78, 1.0])


# ------------------------------------------------------------------ atmosphere (from 101-104)
class Glow(Item):
    """A soft pool of light (screen blend): the desk lamp on the glass."""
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
    """A glow that swells and fades once (the lamp catching gold on a word)."""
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


class GlassSheen(Item):
    """The glass itself, seen from above: broad soft reflections of the room lying across it in long diagonal
    bands, a few hairline scratches and specks of dust, all fixed to the glass (they slide past as the camera
    moves, which is what makes it read as glass). Static, cheap: only what is in view is drawn."""
    z = -60

    def __init__(self, x0, y0, x1, y1, seed=107):
        super().__init__(-5.0, None, None, False)
        self.rect = skia.Rect.MakeLTRB(x0, y0, x1, y1)
        rng = np.random.default_rng(seed)
        cell = 1700
        self.windows = [(x0 + 1500 + rng.uniform(0, 1200) + (k % 2) * (x1 - x0 - 4000), y0 + 3000 + k * 7600)
                        for k in range(int((y1 - y0 - 3000) // 7600) + 1)]
        self.marks = []                                               # hairline scratches, per cell
        for gx in range(int(x0 // cell), int(x1 // cell) + 1):
            for gy in range(int(y0 // cell), int(y1 // cell) + 1):
                for _ in range(rng.integers(0, 3)):
                    x, y = (gx + rng.random()) * cell, (gy + rng.random()) * cell
                    ang = rng.uniform(-0.5, 0.5) + (0.6 if rng.random() < 0.5 else -0.9)
                    L = rng.uniform(140, 520)
                    self.marks.append(("s", x, y, ang, L, rng.uniform(0.05, 0.13)))
                for _ in range(rng.integers(2, 7)):
                    self.marks.append(("d", (gx + rng.random()) * cell, (gy + rng.random()) * cell, 0.0,
                                       rng.uniform(5, 13), rng.uniform(0.10, 0.28)))

    def bounds(self, res):
        return self.rect

    def draw(self, c, res, t):
        v = res.view
        r = skia.Rect.MakeLTRB(max(self.rect.left(), v.left()), max(self.rect.top(), v.top()),
                               min(self.rect.right(), v.right()), min(self.rect.bottom(), v.bottom()))
        if r.width() <= 0 or r.height() <= 0:
            return
        # long diagonal reflections (the window and the ceiling of the room), repeating every 9000 px
        d = np.array([0.5, 0.866])                                    # band direction: down-right
        n = np.array([0.866, -0.5])                                   # across the band
        P = 9000.0
        cx, cy = r.centerX(), r.centerY()
        s0 = (cx * n[0] + cy * n[1])
        base = math.floor(s0 / P) * P
        for k in range(-2, 3):
            s = base + k * P
            for off, w, a in ((0, 2600, 0.07), (1150, 520, 0.05), (-1500, 260, 0.04)):
                sc = s + off
                p0 = (n[0] * (sc - w), n[1] * (sc - w))
                p1 = (n[0] * (sc + w), n[1] * (sc + w))
                g = skia.GradientShader.MakeLinear([skia.Point(*p0), skia.Point(*p1)],
                                                   [skia.Color(255, 236, 222, 0), skia.Color(255, 236, 222, int(255 * a)),
                                                    skia.Color(255, 236, 222, 0)], [0.0, 0.5, 1.0])
                p = skia.Paint(AntiAlias=True); p.setShader(g); p.setBlendMode(skia.BlendMode.kScreen)
                c.drawRect(r, p)
        # the window behind the camera, reflected: soft four-pane rectangles that slide by as the camera moves
        for wx, wy in self.windows:
            if not (r.left() - 3000 < wx < r.right() + 3000 and r.top() - 3000 < wy < r.bottom() + 3000):
                continue
            ww, wh = 2300, 3000
            pane = paint((255, 238, 220), 0.055, blur=70)
            pane.setBlendMode(skia.BlendMode.kScreen)
            for i in range(2):
                for j in range(2):
                    x0_ = wx - ww / 2 + i * (ww / 2 + 50)
                    y0_ = wy - wh / 2 + j * (wh / 2 + 50)
                    c.drawRect(skia.Rect.MakeLTRB(x0_, y0_, x0_ + ww / 2 - 50, y0_ + wh / 2 - 50), pane)
        # scratches and dust in view
        for kind, x, y, ang, L, a in self.marks:
            if not (r.left() - 600 < x < r.right() + 600 and r.top() - 600 < y < r.bottom() + 600):
                continue
            if kind == "s":
                dx, dy = math.cos(ang) * L / 2, math.sin(ang) * L / 2
                pth = skia.Path(); pth.moveTo(x - dx, y - dy); pth.quadTo(x + dy * 0.08, y - dx * 0.08, x + dx, y + dy)
                c.drawPath(pth, paint((255, 246, 236), a, stroke=2.6))
            else:
                c.drawCircle(x, y, L, paint((255, 244, 232), a))


# ------------------------------------------------------------------ lettering in the glass
class Glass(Item):
    """Lettering etched (frosted, kind="etch") or gilded (gold leaf with a dark outline, kind="gilt") on the glass.
    It sits in the glass, so the lamp throws its shadow onto the felt below (offset SH_DX, SH_DY). Appears by a
    wipe (the sandblaster's pass, wipe = seconds), or whole with a small pop (land=True, for FIGURES: never a partial
    or passing number), or a plain fade-and-settle. glints=(t, ...) run a bright sweep across gilding; pulses swell
    it. y is the baseline."""
    z = 5

    def __init__(self, text, x, y, size, t_in=-5.0, kind="etch", font=None, align="center", track=0.02, max_w=None,
                 wipe=0.0, land=False, hit=None, glints=(), pulses=(), t_out=None, z=None, sound=None, alpha=1.0, rgb=None):
        super().__init__(t_in, t_out, z, sound is not None or bool(hit))
        self.text, self.x, self.y, self.size, self.kind, self.align = text, x, y, size, kind, align
        self.font = font or ("etch" if kind == "gilt" or size >= 260 else "etchm")
        self.track, self.max_w, self.wipe, self.land, self.hit, self.sound = track, max_w, wipe, land, hit, sound
        self.glints, self.pulses, self.alpha = tuple(glints), tuple(pulses), alpha
        self.rgb = rgb or (FROST if size >= 230 else FROST_M)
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
        return skia.Rect.MakeLTRB(x0 - 300, self.y - s * 1.4 - 300, x0 + self.width(res) + 300, self.y + s * 0.5 + 300)

    def draw(self, c, res, t):
        a = self.alpha * self.fade(t)
        if a <= 0:
            return
        size = self._size(res)
        x0 = self.left(res)
        w = text_width(res, self.text, size, self.font, self.track)
        k, dy, clipw = 1.0, 0.0, None
        if self.land and self.t_land > 0:
            if t < self.t_land:
                return
            a *= ramp(t, self.t_land, 0.05)
            k = 1 + 0.09 * (1 - ease_out_cubic(ramp(t, self.t_land, 0.3)))
        elif self.t_land > 0 and self.wipe > 0:
            u = ease_in_out(ramp(t, self.t_land, self.wipe))
            if u <= 0:
                return
            clipw = (w + size * 0.3) * u
        elif self.t_land > 0:
            u = ramp(t, self.t_land, 0.3)
            a *= u
            dy = (1 - ease_out_cubic(u)) * size * 0.10
        if a <= 0:
            return
        for tp in self.pulses:
            if tp <= t < tp + 0.8:
                k *= 1 + 0.06 * math.sin(math.pi * (t - tp) / 0.8)
        y = self.y + dy
        ch = cap_h(res, self.font, size)
        c.save()
        if k != 1.0:
            cx_, cy_ = x0 + w / 2, y - ch / 2
            c.translate(cx_, cy_); c.scale(k, k); c.translate(-cx_, -cy_)
        if clipw is not None:
            c.clipRect(skia.Rect.MakeLTRB(x0 - size * 0.15, y - size * 1.5, x0 - size * 0.15 + clipw, y + size * 0.6))
        gilt = self.kind == "gilt"
        # the shadow on the felt, a finger below the glass
        ks = clamp(size / 520, 0.3, 1.0)            # small print: a closer, fainter shadow (no ghost under the words)
        dtext(c, res, self.text, x0 + SH_DX * ks, y + SH_DY * ks, size, self.font,
              paint((0, 0, 0), (0.5 if gilt else 0.34) * a * (0.4 + 0.6 * ks), blur=max(6, size * 0.03)), self.track, "left")
        rect = skia.Rect.MakeLTRB(x0 - size * 0.2, y - size * 1.2, x0 + w + size * 0.2, y + size * 0.4)
        c.saveLayerAlpha(rect, int(255 * clamp(a)))
        if gilt:
            dtext(c, res, self.text, x0, y, size, self.font, paint(GOLD_EDGE, 0.92, stroke=max(4, size * 0.05)), self.track, "left")
            gp = skia.Paint(AntiAlias=True); gp.setShader(gold_shader(y - ch * 1.05, y + ch * 0.05, x0, x0 + w))
            dtext(c, res, self.text, x0, y, size, self.font, gp, self.track, "left")
            # burnish: faint diagonal streaks in the leaf
            bp = skia.Paint(AntiAlias=True); bp.setBlendMode(skia.BlendMode.kSrcATop)
            g = skia.GradientShader.MakeLinear([skia.Point(x0, y - ch), skia.Point(x0 + ch * 1.4, y)],
                                               [skia.Color(255, 250, 230, 0), skia.Color(255, 250, 230, 40),
                                                skia.Color(255, 250, 230, 0), skia.Color(120, 70, 10, 26),
                                                skia.Color(255, 250, 230, 0)], [0.0, 0.2, 0.45, 0.7, 1.0],
                                               skia.TileMode.kRepeat)
            bp.setShader(g)
            c.drawRect(rect, bp)
            for g0 in self.glints:
                if g0 <= t < g0 + 0.8:
                    u = ease_in_out((t - g0) / 0.8)
                    sx = x0 - w * 0.3 + (w * 1.6) * u
                    gg = skia.GradientShader.MakeLinear([skia.Point(sx - size * 0.9, y - ch), skia.Point(sx + size * 0.9, y)],
                                                        [skia.Color(255, 255, 240, 0), skia.Color(255, 252, 228, 210),
                                                         skia.Color(255, 255, 240, 0)], [0.0, 0.5, 1.0])
                    sp = skia.Paint(AntiAlias=True); sp.setShader(gg); sp.setBlendMode(skia.BlendMode.kSrcATop)
                    c.drawRect(rect, sp)
        else:
            dtext(c, res, self.text, x0, y, size, self.font, paint(self.rgb, 0.92), self.track, "left")
            # frost: a fine grain knocked out of the letters, then the bevel of the cut catching the lamp
            wp = skia.Paint(); wp.setBlendMode(skia.BlendMode.kDstOut); wp.setAlphaf(0.30)
            c.drawImageRect(res.wear(), rect, SAMPLING, wp)
            dtext(c, res, self.text, x0, y, size, self.font, paint((255, 255, 255), 0.30, stroke=max(2.5, size * 0.016)),
                  self.track, "left")
        c.restore()
        c.restore()


class RuleLine(Item):
    """A thin etched rule on the glass (with its shadow), drawn on from the centre outwards."""
    z = 5

    def __init__(self, x, y, w, t_in=-5.0, rgb=FROST_M, width=10, a=0.7, dur=0.5):
        super().__init__(t_in, None, None, False)
        self.x, self.y, self.w, self.rgb, self.width, self.a, self.dur = x, y, w, rgb, width, a, dur

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w, self.y - 300, self.x + self.w, self.y + 300)

    def draw(self, c, res, t):
        u = 1.0 if self.t_in <= 0 else ease_out_cubic(ramp(t, self.t_in, self.dur))
        if u <= 0:
            return
        h = self.w / 2 * u
        c.drawLine(self.x - h + SH_DX, self.y + SH_DY, self.x + h + SH_DX, self.y + SH_DY, paint((0, 0, 0), 0.3, stroke=self.width, blur=6))
        c.drawLine(self.x - h, self.y, self.x + h, self.y, paint(self.rgb, self.a, stroke=self.width))


# ------------------------------------------------------------------ paper on the glass
class Card(Item):
    """A typed card on the glass: a cream index card (ruled=True: a red rule under the head, faint blue lines) or a
    plain paper slip (ruled=False). rows = [(text, size, font, rgb)], set left (align="left") or centred; sizes shrink
    to fit. Laid on the glass at t_in (a small drop), with the desk's double shadow. row(i) gives a row's world box
    (unrotated) and world(x, y) turns a point with the card."""
    z = 40

    def __init__(self, res, cx, top, w, rows, t_in, rot=0.0, ruled=True, pad=170, gap=0.55, h=None, align="left",
                 head_gap=None, t_out=None, sfx=True, sound="slide", gain=0.3, z=None, paper=PAPER):
        super().__init__(t_in, t_out, z, sfx)
        self.cx, self.top, self.w, self.rot, self.ruled, self.align, self.sound, self.gain = cx, top, w, rot, ruled, align, sound, gain
        self.paper = paper
        inner = w - 2 * pad
        self.rows = []
        y = top + pad * (0.95 if ruled else 0.75)
        prev = None
        for i, (tx, s, fn, rgb) in enumerate(rows):
            sz = min(s, fit(res, tx, inner, fn, 0.02))
            ch = cap_h(res, fn, sz)
            if i > 0:
                y += (head_gap if (i == 1 and head_gap is not None) else max(sz, 0.8 * prev) * gap)
            prev = sz
            y += ch
            x = cx - inner / 2 if align == "left" else cx
            self.rows.append((tx, sz, fn, rgb, x, y, ch, text_width(res, tx, sz, fn, 0.02)))
        self.h = h or (y - top + pad * (0.85 if ruled else 0.7))
        self.rect = skia.Rect.MakeLTRB(cx - w / 2, top, cx + w / 2, top + self.h)

    def row(self, i):
        """(x0, y_top, x1, y_baseline) of row i, in the card's own (unrotated) frame."""
        tx, sz, fn, rgb, x, y, ch, tw = self.rows[i]
        x0 = x if self.align == "left" else x - tw / 2
        return x0, y - ch, x0 + tw, y

    def world(self, x, y):
        return rot_point(self.rect.centerX(), self.rect.centerY(), x - self.rect.centerX(), y - self.rect.centerY(), self.rot)

    def bounds(self, res):
        return self.rect.makeOutset(500, 500)

    def cues(self):
        return [(self.sound, self.t_in, self.gain, {})] if self.t_in > 0 and self.sound else []

    def draw(self, c, res, t):
        s, a, lift = drop(t, self.t_in)
        a *= self.fade(t)
        if a <= 0:
            return
        r0 = self.rect
        cx, cy = r0.centerX(), r0.centerY()
        c.save(); c.rotate(self.rot, cx, cy); c.translate(cx, cy); c.scale(s, s); c.translate(-cx, -cy)
        rr = skia.RRect.MakeRectXY(r0, 18, 18)
        shadow2(c, lambda p: c.drawRRect(rr, p), a, lift)
        c.drawRRect(rr, paint(self.paper, a))
        c.save(); c.clipRRect(rr, skia.ClipOp.kIntersect, True)
        tile_image(c, res.image("paper.png", 1024), r0, 1200, mult(0.20 * a))
        if self.ruled and len(self.rows) > 1:
            y_red = (self.rows[0][5] + (self.rows[1][5] - self.rows[1][6])) / 2
            pitch = max(150, self.rows[-1][1] * 1.25)
            y = y_red + pitch
            while y < r0.bottom() - 40:
                c.drawLine(r0.left(), y, r0.right(), y, paint(RULE_BLUE, 0.42 * a, stroke=5))
                y += pitch
            c.drawLine(r0.left(), y_red, r0.right(), y_red, paint(RULE_RED, 0.75 * a, stroke=7))
        # a soft lamp falloff across the card (it is not flat-lit)
        g = skia.GradientShader.MakeLinear([skia.Point(r0.left(), r0.top()), skia.Point(r0.right(), r0.bottom())],
                                           [skia.Color(255, 250, 240, 0), skia.Color(60, 40, 30, 26)])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g); gp.setAlphaf(a)
        c.drawRect(r0, gp)
        c.restore()
        c.drawRRect(rr, paint(PAPER_EDGE, 0.85 * a, stroke=4))
        for tx, sz, fn, rgb, x, y, ch, tw in self.rows:
            dtext(c, res, tx, x, y, sz, fn, paint(rgb, 0.94 * a), 0.02, "left" if self.align == "left" else "center")
        c.restore()


# ------------------------------------------------------------------ the gold strip (her money, to scale)
class GoldStrip(Item):
    """A strip of gold card lying on the glass, its length to scale: all she had. At t_cut it is snipped at `frac`
    (the left piece = what she gave), at t_move the left piece slides by (dx, dy), lifting as it goes."""
    z = 30

    def __init__(self, x0, y0, w, h, frac, t_cut, t_move, dx, dy, t_in=-5.0, rot=0.0):
        super().__init__(t_in, None, None, True)
        self.x0, self.y0, self.w, self.h, self.frac = x0, y0, w, h, frac
        self.t_cut, self.t_move, self.dx, self.dy, self.rot = t_cut, t_move, dx, dy, rot

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 500, self.y0 - 500, self.x0 + self.w + 500, self.y0 + self.h + abs(self.dy) + 600)

    def cues(self):
        out = [("snip", self.t_cut, 0.6, {}), ("slide", self.t_move, 0.35, {})]
        if self.t_in > 0:
            out.append(("pop", self.t_in, 0.3, {}))
        return out

    def cut_x(self):
        return self.x0 + self.w * self.frac

    def moved_rect(self):
        return skia.Rect.MakeLTRB(self.x0 + self.dx, self.y0 + self.dy, self.cut_x() + self.dx, self.y0 + self.dy + self.h)

    def _piece(self, c, res, rect, a, lift, cut_l=False, cut_r=False):
        rr = rrect(rect.left(), rect.top(), rect.right(), rect.bottom(), 10)
        shadow2(c, lambda p: c.drawRRect(rr, p), a, lift)
        g = skia.GradientShader.MakeLinear([skia.Point(rect.left(), rect.top()), skia.Point(rect.left() + 260, rect.bottom())],
                                           [skia.Color(*GOLD_HI), skia.Color(*GOLD), skia.Color(*lerp(GOLD_LO, GOLD, 0.4)),
                                            skia.Color(*GOLD)], [0.0, 0.35, 0.7, 1.0], skia.TileMode.kMirror)
        gp = skia.Paint(AntiAlias=True); gp.setShader(g); gp.setAlphaf(a)
        c.drawRRect(rr, gp)
        c.save(); c.clipRRect(rr, skia.ClipOp.kIntersect, True)
        tile_image(c, res.image("paper.png", 1024), rect, 700, mult(0.25 * a))
        c.drawLine(rect.left(), rect.top() + 10, rect.right(), rect.top() + 10, paint(GOLD_HI, 0.7 * a, stroke=8))
        c.drawLine(rect.left(), rect.bottom() - 8, rect.right(), rect.bottom() - 8, paint(GOLD_LO, 0.7 * a, stroke=10))
        c.restore()
        c.drawRRect(rr, paint(shade(GOLD_LO, 0.7), 0.6 * a, stroke=4))

    def draw(self, c, res, t):
        s, a, lift = drop(t, self.t_in)
        if a <= 0:
            return
        cx = self.cut_x()
        c.save(); c.rotate(self.rot, self.x0 + self.w / 2, self.y0 + self.h / 2)
        if t < self.t_cut:
            self._piece(c, res, skia.Rect.MakeLTRB(self.x0, self.y0, self.x0 + self.w, self.y0 + self.h), a, lift)
        else:
            gap = 10
            self._piece(c, res, skia.Rect.MakeLTRB(cx + gap, self.y0, self.x0 + self.w, self.y0 + self.h), a, 0.0)
            u = ease_in_out(ramp(t, self.t_move, 0.6))
            hop = math.sin(math.pi * u) * 0.8
            r = skia.Rect.MakeLTRB(self.x0 + self.dx * u, self.y0 + self.dy * u, cx - gap + self.dx * u, self.y0 + self.h + self.dy * u)
            self._piece(c, res, r, a, hop)
        c.restore()


# ------------------------------------------------------------------ the paper disc (all of the company)
class Disc(Item):
    """A disc of cream card lying on the glass: all of the company. At t_mark two red pencil radii mark a wedge of
    `span` degrees around `ang` (0 = to the right, clockwise); at t_cut the wedge is cut free and slides `out` px
    away along its middle, turning gold as it goes (the share that was bought). Text rows sit off-centre, clear of it."""
    z = 30

    def __init__(self, res, cx, cy, R, span, ang, t_mark, t_cut, out, rows, t_in=-5.0, text_at=(0.0, 0.0)):
        super().__init__(t_in, None, None, True)
        self.cx, self.cy, self.R, self.span, self.ang = cx, cy, R, span, ang
        self.t_mark, self.t_cut, self.out = t_mark, t_cut, out
        self.rows = []
        tx_, ty_ = cx + text_at[0] * R, cy + text_at[1] * R
        sizes = [min(s, fit(res, tx, R * 1.15, fn, 0.02)) for tx, s, fn, _ in rows]
        caps = [cap_h(res, fn, sz) for (_, _, fn, _), sz in zip(rows, sizes)]
        tot = sum(caps) + 0.45 * sum(sizes[1:])
        y = ty_ - tot / 2
        for (tx, _, fn, rgb), sz, ch in zip(rows, sizes, caps):
            y += ch
            self.rows.append((tx, sz, fn, rgb, tx_, y))
            y += 0.45 * sz

    def bounds(self, res):
        r = self.R + self.out + 700
        return skia.Rect.MakeLTRB(self.cx - r, self.cy - r, self.cx + r, self.cy + r)

    def cues(self):
        return [("pencil", self.t_mark, 0.45, {"dur": 0.4}), ("snip", self.t_cut, 0.6, {}), ("slide", self.t_cut + 0.05, 0.35, {})]

    def wedge_path(self, dx=0.0, dy=0.0):
        p = skia.Path()
        a0 = self.ang - self.span / 2
        p.moveTo(self.cx + dx, self.cy + dy)
        p.arcTo(skia.Rect.MakeLTRB(self.cx - self.R + dx, self.cy - self.R + dy, self.cx + self.R + dx, self.cy + self.R + dy),
                a0, self.span, False)
        p.close()
        return p

    def wedge_offset(self, t):
        u = ease_in_out(ramp(t, self.t_cut, 0.6))
        a = math.radians(self.ang)
        return self.out * u * math.cos(a), self.out * u * math.sin(a), u

    def wedge_tip(self, t=1e9):
        """Where the outer middle of the wedge ends up (world)."""
        dx, dy, _ = self.wedge_offset(t)
        a = math.radians(self.ang)
        return self.cx + dx + self.R * math.cos(a), self.cy + dy + self.R * math.sin(a)

    def draw(self, c, res, t):
        s, a, lift = drop(t, self.t_in)
        if a <= 0:
            return
        disc = skia.Path(); disc.addCircle(self.cx, self.cy, self.R)
        cut = t >= self.t_cut
        body = disc
        if cut:
            body = skia.Op(disc, self.wedge_path(), skia.PathOp.kDifference_PathOp)
        shadow2(c, lambda p: c.drawPath(body, p), a, lift)
        c.drawPath(body, paint(PAPER, a))
        c.save(); c.clipPath(body, skia.ClipOp.kIntersect, True)
        rect = skia.Rect.MakeLTRB(self.cx - self.R, self.cy - self.R, self.cx + self.R, self.cy + self.R)
        tile_image(c, res.image("paper.png", 1024), rect, 1200, mult(0.22 * a))
        g = skia.GradientShader.MakeLinear([skia.Point(rect.left(), rect.top()), skia.Point(rect.right(), rect.bottom())],
                                           [skia.Color(255, 250, 240, 0), skia.Color(60, 40, 30, 30)])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g)
        c.drawRect(rect, gp)
        c.restore()
        c.drawCircle(self.cx, self.cy, self.R - 70, paint(INK_M, 0.55 * a, stroke=6))      # a printed ring
        c.drawPath(body, paint(PAPER_EDGE, 0.9 * a, stroke=5))
        for tx, sz, fn, rgb, x, y in self.rows:
            dtext(c, res, tx, x, y, sz, fn, paint(rgb, 0.94 * a), 0.02, "center")
        # the red pencil radii (marked before the cut; they stay on the disc's cut edges)
        u = ease_out_cubic(ramp(t, self.t_mark, 0.4))
        if u > 0 and not cut:
            for ang in (self.ang - self.span / 2, self.ang + self.span / 2):
                ra = math.radians(ang)
                c.drawLine(self.cx, self.cy, self.cx + self.R * u * math.cos(ra), self.cy + self.R * u * math.sin(ra),
                           paint(RED, 0.9 * a, stroke=16))
        if cut:
            dx, dy, uu = self.wedge_offset(t)
            hop = math.sin(math.pi * uu) * 0.9
            wp = self.wedge_path(dx, dy)
            shadow2(c, lambda p: c.drawPath(wp, p), a, hop)
            c.drawPath(wp, paint(lerp(PAPER, GOLD, ease_in_out(clamp(uu * 1.4))), a))
            c.save(); c.clipPath(wp, skia.ClipOp.kIntersect, True)
            g = skia.GradientShader.MakeLinear([skia.Point(self.cx + dx - self.R, self.cy + dy - self.R),
                                                skia.Point(self.cx + dx + self.R, self.cy + dy + self.R)],
                                               [skia.Color(*GOLD_HI, 0), skia.Color(*GOLD_HI, int(140 * uu)), skia.Color(*GOLD_LO, int(90 * uu))],
                                               [0.0, 0.5, 1.0])
            gp = skia.Paint(AntiAlias=True); gp.setShader(g)
            c.drawPath(wp, gp)
            c.restore()
            c.drawPath(wp, paint(RED, 0.85 * a, stroke=10))


# ------------------------------------------------------------------ the steel ruler
class Ruler(Item):
    """A twelve-inch steel rule lying on the glass: brushed steel, inch / half / quarter / eighth ticks along the
    top edge, the inch figures 0-12 engraved. x_at(i) = world x of inch i."""
    z = 30

    def __init__(self, x0, y, ppi, width=440, t_in=-5.0, margin=150):
        super().__init__(t_in, None, None, True)
        self.x0, self.y, self.ppi, self.width, self.margin = x0, y, ppi, width, margin
        self.rect = skia.Rect.MakeLTRB(x0 - margin, y, x0 + 12 * ppi + margin * 1.9, y + width)

    def x_at(self, i):
        return self.x0 + i * self.ppi

    def bounds(self, res):
        return self.rect.makeOutset(500, 500)

    def cues(self):
        return [("pop", self.t_in, 0.35, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        s, a, lift = drop(t, self.t_in)
        if a <= 0:
            return
        r = self.rect
        rr = skia.RRect.MakeRectXY(r, 22, 22)
        c.save(); cx, cy = r.centerX(), r.centerY(); c.translate(cx, cy); c.scale(s, s); c.translate(-cx, -cy)
        shadow2(c, lambda p: c.drawRRect(rr, p), a, lift)
        g = skia.GradientShader.MakeLinear([skia.Point(0, r.top()), skia.Point(0, r.bottom())],
                                           [skia.Color(232, 234, 238), skia.Color(176, 180, 188), skia.Color(206, 208, 214),
                                            skia.Color(140, 144, 152)], [0.0, 0.45, 0.7, 1.0])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g); gp.setAlphaf(a)
        c.drawRRect(rr, gp)
        c.save(); c.clipRRect(rr, skia.ClipOp.kIntersect, True)
        rng = np.random.default_rng(12)
        for k in range(90):                                          # brushing
            yy = r.top() + rng.uniform(0, r.height())
            c.drawLine(r.left(), yy, r.right(), yy, paint((255, 255, 255) if k % 2 else (90, 94, 100), rng.uniform(0.04, 0.12) * a,
                                                          stroke=rng.uniform(2, 6)))
        c.restore()
        c.drawRRect(rr, paint((96, 100, 108), a, stroke=6))
        # the hanging hole at the right end
        hx = r.right() - self.margin * 0.9
        c.drawCircle(hx, r.centerY(), 70, paint((40, 14, 16), a))
        c.drawCircle(hx, r.centerY(), 70, paint((110, 114, 122), a, stroke=8))
        # ticks along the top edge and the figures
        for k in range((len(F.RULER_YEARS) - 1) * 8 + 1):
            x = self.x0 + k * self.ppi / 8
            Ln = self.width * (0.42 if k % 8 == 0 else 0.30 if k % 4 == 0 else 0.22 if k % 2 == 0 else 0.15)
            c.drawLine(x, r.top() + 4, x, r.top() + Ln, paint((34, 34, 40), 0.9 * a, stroke=7 if k % 8 == 0 else 5))
        f = "etchm"
        sz = self.width * 0.36
        for i in range(len(F.RULER_YEARS)):                           # 0..12: one inch a year, 1981..1993
            dtext(c, res, str(i), self.x_at(i) + (sz * 0.12 if i == 0 else 0), r.top() + self.width * 0.42 + cap_h(res, f, sz) + 34,
                  sz, f, paint((34, 34, 40), 0.9 * a), 0.0, "left" if i == 0 else "center")
        c.restore()


# ------------------------------------------------------------------ props
class Tumbler(Item):
    """A steel tumbler of South Indian filter coffee on the glass, from above: a polished rim, the coffee's froth and
    the lamp's reflection."""
    z = 26

    def __init__(self, x, y, R):
        super().__init__(-5.0, None, None, False)
        self.x, self.y, self.R = x, y, R

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 2 * self.R, self.y - 2 * self.R, self.x + 2 * self.R, self.y + 2 * self.R)

    def draw(self, c, res, t):
        x, y, R = self.x, self.y, self.R
        shadow2(c, lambda p: c.drawCircle(x, y, R, p), 1.0, 0.25)
        g = skia.GradientShader.MakeSweep(x, y, [skia.Color(250, 252, 255), skia.Color(140, 146, 156), skia.Color(226, 230, 236),
                                                 skia.Color(120, 126, 136), skia.Color(240, 244, 248), skia.Color(150, 156, 166),
                                                 skia.Color(250, 252, 255)])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g)
        c.drawCircle(x, y, R, gp)
        c.drawCircle(x, y, R * 0.86, paint((70, 74, 82), 1.0, stroke=R * 0.03))
        # the coffee: dark at the rim, the pale froth in the middle
        g2 = skia.GradientShader.MakeRadial(skia.Point(x - R * 0.1, y - R * 0.1), R * 0.86,
                                            [skia.Color(214, 170, 118), skia.Color(176, 120, 70), skia.Color(98, 58, 30)], [0.0, 0.55, 1.0])
        cp = skia.Paint(AntiAlias=True); cp.setShader(g2)
        c.drawCircle(x, y, R * 0.845, cp)
        rng = np.random.default_rng(3)
        for _ in range(40):                                            # froth bubbles
            r_ = R * 0.55 * math.sqrt(rng.random()); a_ = rng.uniform(0, 2 * math.pi)
            c.drawCircle(x + r_ * math.cos(a_), y + r_ * math.sin(a_), rng.uniform(5, 16), paint((236, 210, 170), 0.35, stroke=3))
        c.drawOval(skia.Rect.MakeLTRB(x - R * 0.55, y - R * 0.62, x - R * 0.05, y - R * 0.38), paint((255, 244, 226), 0.22, blur=24))
        c.drawCircle(x, y, R, paint((255, 255, 255), 0.6, stroke=R * 0.018))


class FountainPen(Item):
    """A capped fountain pen lying on the glass: black lacquer barrel, a gold clip and band."""
    z = 26

    def __init__(self, x, y, L, ang):
        super().__init__(-5.0, None, None, False)
        self.x, self.y, self.L, self.ang = x, y, L, ang

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.L, self.y - self.L, self.x + self.L, self.y + self.L)

    def draw(self, c, res, t):
        L, W = self.L, self.L * 0.085
        c.save(); c.translate(self.x, self.y); c.rotate(self.ang)
        body = rrect(-L / 2, -W / 2, L / 2, W / 2, W / 2)
        shadow2(c, lambda p: c.drawRRect(body, p), 1.0, 0.15)
        g = skia.GradientShader.MakeLinear([skia.Point(0, -W / 2), skia.Point(0, W / 2)],
                                           [skia.Color(70, 72, 80), skia.Color(16, 16, 20), skia.Color(6, 6, 8), skia.Color(40, 40, 46)],
                                           [0.0, 0.3, 0.7, 1.0])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g)
        c.drawRRect(body, gp)
        c.drawLine(-L / 2 + W, -W * 0.22, L / 2 - W, -W * 0.22, paint((255, 255, 255), 0.25, stroke=W * 0.08))
        # the cap band and the clip, in gold
        bx = L * 0.06
        c.drawRect(skia.Rect.MakeLTRB(bx, -W / 2, bx + W * 0.35, W / 2), paint(GOLD, 0.95))
        c.drawRect(skia.Rect.MakeLTRB(bx, -W / 2, bx + W * 0.35, -W * 0.2), paint(GOLD_HI, 0.6))
        clip = rrect(bx + W * 0.6, -W * 0.16, L / 2 - W * 0.4, W * 0.16, W * 0.12)
        c.drawRRect(clip, paint(GOLD, 0.95))
        c.drawLine(bx + W * 0.7, -W * 0.06, L / 2 - W * 0.6, -W * 0.06, paint(GOLD_HI, 0.7, stroke=W * 0.05))
        c.restore()


class FeltShadow(Item):
    """The long soft shadow a print on the glass throws onto the felt beneath (engine Prints cast only one)."""
    z = 9

    def __init__(self, cx, cy, w, h, rot, t_in):
        super().__init__(t_in, None, None, False)
        self.cx, self.cy, self.w, self.h, self.rot = cx, cy, w, h, rot

    def bounds(self, res):
        r = max(self.w, self.h)
        return skia.Rect.MakeLTRB(self.cx - r, self.cy - r, self.cx + r, self.cy + r)

    def draw(self, c, res, t):
        s, a, lift = drop(t, self.t_in, 0.5)
        if a <= 0:
            return
        c.save(); c.translate(self.cx + 52 + 40 * lift, self.cy + 82 + 60 * lift); c.rotate(self.rot)
        c.drawRect(skia.Rect.MakeLTRB(-self.w / 2, -self.h / 2, self.w / 2, self.h / 2), paint((0, 0, 0), 0.30 * a, blur=50))
        c.restore()


def draw_ground(c, res, t, board, ground, rect):
    """The desk without anything on it: the felt, the lamp pools and the glass's reflections, inside rect."""
    tile_image(c, res.image(board.texture, 1024), rect, board.tile, clip=False)
    for it in ground:
        b = it.bounds(res)
        if b is None or skia.Rect.Intersects(b, rect):
            it.draw(c, res, t)


class DeskBand(Item):
    """kit.CaptionBand for this desk: everything below `top` of the frame is covered with the bare desk again (felt,
    lamp pools, reflections, all world-anchored), so nothing can ever sit behind the captions."""
    z = 95

    def __init__(self, film, ground, top=0.70, soft=0.025):
        super().__init__(-5.0, None, None, False)
        self.board, self.ground, self.top, self.soft = film.board, ground, top, soft

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        Wd, Hd = size.width(), size.height()
        y0, y1 = Hd * (self.top - self.soft), Hd * self.top
        m = c.getTotalMatrix()
        c.save(); c.resetMatrix()
        band = skia.Rect.MakeLTRB(0, y0, Wd, Hd)
        c.saveLayer(band, skia.Paint())
        c.setMatrix(m)
        draw_ground(c, res, t, self.board, self.ground, res.view)
        c.resetMatrix()
        g = skia.GradientShader.MakeLinear([skia.Point(0, y0), skia.Point(0, y1)], [skia.Color(0, 0, 0, 0), skia.Color(0, 0, 0, 255)])
        mp = skia.Paint(); mp.setShader(g); mp.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(band, mp)
        c.restore(); c.restore()


class FeltVeil(Item):
    """An old cluster sinks back into the desk: the bare desk (felt, lamp pools, reflections) drawn again over a
    world rectangle (feathered edges, no seam), fading in over `dur`; t_out lifts it."""
    z = 90

    def __init__(self, film, x0, y0, x1, y1, t_in, t_out=None, strength=1.0, dur=0.5):
        super().__init__(t_in, t_out, None, False)
        self.board, self.strength, self.dur = film.board, strength, dur
        self.ground = []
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
        draw_ground(c, res, t, self.board, self.ground, r)
        fp = skia.Paint(AntiAlias=True, Color=skia.Color(255, 255, 255, 255))
        fp.setBlendMode(skia.BlendMode.kDstIn)
        fp.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 200))
        c.drawRect(self.rect.makeInset(320, 320), fp)
        c.restore()


# ------------------------------------------------------------------ the film
def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    BOARD.make()                                                   # assets/prep/felt.png (once)
    look = dict(LOOKS["charcoal"], board="felt.png", bg=BG, grade=(1.03, 1.0, 0.96), dim=DIM, glow=0.18, vignette=0.62,
                grain=0.022, curve=0.22)
    film = Film(dur, fps=30, look=look)
    kit.use_look("charcoal")
    kit._cur.update(ink=FROST, mute=FROST_M, accent=GOLD, good=GOLD, bad=RED, on_accent=NAVY, dim=DIM)
    film.fade_in, film.fade_out = 0.0, 0.0                         # the last frame IS the first frame: no dip to black
    film.room_tone = [[0, dur]]
    add, cue = film.add, film.cue
    cam = Cam(film, "short")
    res = doc.res()
    SAFE_W, SAFE_H = cam.F["safe_w"], cam.F["safe_h"]
    TOP = 0.075                                                    # nothing to read above 7.5 % of the height
    veils = []

    def blk(t, x, y0, y1, k=1.0, rot=0.0, strength=0.3, light=None, w=CW + 400, zmax=0.95, radius=None, ax=None):
        """Frame the block y0..y1 (width w, centred on x) in the safe box (zoom capped at zmax, times k)."""
        z = min(zmax, cam.fit(w, (y1 - y0) * SAFE_H / (SAFE_H - TOP), 0.95)) * k
        cy = (y0 + y1) / 2
        cam(t, x, cy, z, rot, radius=radius or 0.45 * FH / z, strength=strength, light=light or (x, cy),
            at=(TOP + SAFE_H) / 2, ax=SAFE_W / 2 if ax is None else ax)
        return z

    def g(text, x, y, size, t=-5.0, kind="etch", **k):
        return add(Glass(text, x, y, size, t, kind=kind, **k))

    def ch(font, size):
        return cap_h(res, font, size)

    def veil(x, y0, y1, t_in, t_out=None, pad0=700):
        v = add(FeltVeil(film, x - 2500, y0 - pad0, x + 2500, y1 + 700, t_in, t_out))
        veils.append(v)
        return v

    # ============================================================ A  HOOK (frame 0): lines 1-2
    A0 = -2350
    t_ten, t_twenty = W(1, "Ten") - 0.05, W(2, "twenty") - 0.05
    t_how = W(2, "How") - 0.05
    QS, NS = 610, 820
    y = A0 + ch("etchm", 230)
    t_81 = W(1, "nineteen") - 0.05
    kick = g(F.YEAR_TXT, XL, y, 230, -5.0, font="etchm", track=0.25, rgb=FROST, pulses=(t_81,))
    add(Flash(XL, y - 80, 900, t_81, a=0.16, rgb=WARM))
    kx0, _, kx1, _ = kick.box(res)
    add(RuleLine(XL - 1080, y - ch("etchm", 230) / 2, 1100, width=9))
    add(RuleLine(XL + 1080, y - ch("etchm", 230) / 2, 1100, width=9))
    y += 230 * 0.62 + ch("etch", QS)
    q1 = g("HOW DID", XL, y, QS, -5.0)
    y += QS * 0.30 + ch("etch", NS)
    seed = g(F.SEED_TXT, XL, y, NS, -5.0, kind="gilt", glints=(t_ten,), track=0.01)
    y_seed = y
    y += NS * 0.30 + ch("etch", QS)
    g("BECOME", XL, y, QS, -5.0)
    y += QS * 0.30 + ch("etch", QS)
    q4 = g("INFOSYS?", XL, y, QS, -5.0, max_w=3300)
    y_q = y
    y += 330
    add(RuleLine(XL, y, 1500, width=9, a=0.55))
    y += 300 + ch("etch", NS)
    rev = g(F.REV_TXT, XL, y, NS, -5.0, kind="gilt", glints=(t_twenty,), track=0.01)
    y_rev = y
    y += 150 + ch("etch", 270)
    g("BILLION, EVERY YEAR", XL, y, 270, -5.0, max_w=3300, track=0.06)
    y += 140 + ch("etchm", 165)
    g("INFOSYS REVENUE, " + F.FY_TXT + "  ·  " + F.REV_INR_TXT, XL, y, 175, -5.0, max_w=3300, track=0.04)
    y += 120 + ch("etchm", 160)
    g(F.SRC_REV_TXT, XL, y, 160, -5.0, max_w=3300, track=0.06, rgb=FROST_M)
    A1 = y + 60
    add(Flash(XL, y_seed - NS * 0.3, 1500, t_ten, a=0.22))
    add(Flash(XL, y_rev - NS * 0.3, 1500, t_twenty, a=0.22))
    add(Glow(XL - 400, (A0 + A1) / 2 - 300, 4600, a=0.08))
    add(FountainPen(XL - 1250, A1 + 520, 2300, -8))

    def a_key(t, k=1.0, rot=-0.3, strength=0.26):
        return blk(t, XL, A0 - 130, A1 + 40, k=k, rot=rot, zmax=0.95, strength=strength, light=(XL, (A0 + A1) / 2), w=3650)

    zA = a_key(0.0)
    a_key(t_ten + 0.2, k=1.008, rot=-0.25)
    a_key(t_twenty + 0.1, k=1.018, rot=-0.15)
    # "How?": a push onto the question
    qtop, qbot = A0, y_q + 80
    cam(t_how + 0.05, XL, (qtop + qbot) / 2, 0.935, 0.1, radius=2200, strength=0.36, light=(XL, (qtop + qbot) / 2),
        at=0.355, ax=0.46)
    cam(E(2) + 0.12, XL, (qtop + qbot) / 2, 0.945, 0.2, radius=2200, strength=0.36, light=(XL, (qtop + qbot) / 2),
        at=0.355, ax=0.46)

    # ============================================================ B  PUNE, 1981: line 3
    B0 = A1 + 1300
    t3 = L(3)
    t_nar, t_six, t_eng = W(3, "Narayana") - 0.05, W(3, "six") - 0.05, W(3, "engineers") - 0.05
    t_pune = W(3, "Poo") - 0.1
    y = B0 + ch("etch", 360)
    g(F.CITY_TXT + ", " + F.FOUNDED_DATE_TXT, XL, y, 360, t3 - 0.15, max_w=3300, track=0.03)     # whole (a date)
    y += 130 + ch("etchm", 175)
    g(F.FIRST_NAME_TXT, XL, y, 175, t3 + 0.1, max_w=3300, track=0.08)
    y += 230
    res_ = res
    slip_top = y
    mur = add(Card(res_, XL - 40, y, 3100, [(F.FOUNDER_NAMES[0], 250, "type", INK)], t_nar, rot=-1.2, ruled=False, pad=130,
                   sound="pop", gain=0.4))
    y = mur.rect.bottom() + 150
    others = []
    times = [t_six + 0.05 + i * 0.16 for i in range(6)]          # 0.16 s apart: each slip gets its own pop
    rng = np.random.default_rng(81)
    for i, name in enumerate(F.FOUNDER_NAMES[1:]):
        sl = add(Card(res_, XL + (-1 if i % 2 == 0 else 1) * rng.uniform(60, 150), y + i * 345, 3000, [(name, 215, "type", INK)],
                      times[i], rot=rng.uniform(-1.6, 1.6), ruled=False, pad=95, sound="pop", gain=0.22))
        others.append(sl)
    B1 = max(o.rect.bottom() for o in others) + 60
    add(Glow(XL, (B0 + B1) / 2, 4400, a=0.07))
    blk(t3 + 0.3, XL, B0 - 200, B1 + 100, k=0.97, rot=0.3, zmax=0.95, light=(XL, (slip_top + B1) / 2))
    blk(t_six + 0.25, XL, B0 - 200, B1 + 100, k=0.99, rot=0.2, zmax=0.95, light=(XL, y + 300))
    blk(E(3) + 0.05, XL, B0 - 200, B1 + 100, k=1.005, rot=0.1, zmax=0.95, light=(XL, y + 300))
    vA = veil(XL, A0, A1, t3 + 0.05, None)

    # ============================================================ C  HER MONEY: lines 4-5
    C0 = B1 + 1200
    t4, t5 = L(4), L(5)
    t_money, t_sudha, t_almost = W(4, "money") - 0.08, W(4, "Soodah") - 0.08, W(4, "almost") - 0.08
    t_risk, t_little = W(5, "risk") - 0.05, W(5, "little") - 0.08
    y = C0 + ch("etch", 360)
    g("SUDHA MURTY'S MONEY", XL, y, 360, t4 - 0.1, wipe=0.45, max_w=3300, track=0.03)
    y += 300 + ch("etch", 420)
    xl0, xl1 = XL - 1650, XL + 1650
    g("SHE HAD", xl0, y, 230, t4 + 0.05, align="left", font="etchm", track=0.08, rgb=FROST)
    g(F.SHE_HAD_TXT, xl1, y, 420, t4 + 0.05, kind="gilt", align="right", land=True, track=0.01)
    y += 170
    strip_y = y
    strip_h = 300
    strip = add(GoldStrip(xl0, strip_y, 3300, strip_h, F.SHARE_GIVEN, t_money, t_money + 0.25, 0, 1000, t_in=t4 + 0.05))
    cut_x = strip.cut_x()
    # the sliver that stays: ringed, labelled
    sliver_cx = (cut_x + xl1) / 2
    add(PenMark("ellipse", sliver_cx, strip_y + strip_h / 2, 300, 560, t_in=t_almost, dur=0.45, width=18, rgb=RED, seed=4, z=60))
    y_left = strip_y + strip_h + 150 + ch("etch", 250)
    g(F.LEFT_TXT + " LEFT", xl1, y_left, 250, t_almost + 0.2, align="right", font="etch", track=0.04, rgb=FROST, land=True)
    moved = strip.moved_rect()
    y = moved.bottom() + 190 + ch("etch", 420)
    g("SHE GAVE", xl0, y, 230, t_money + 0.6, align="left", font="etchm", track=0.08, rgb=FROST)
    gave = g(F.SEED_TXT, xl1, y, 420, t_money + 0.75, kind="gilt", align="right", land=True, hit=0.3, track=0.01)
    y_gave = y
    C_mid = y + 120
    # her words (line 5)
    card_top = C_mid + 330
    assert "I TOOK A LITTLE BIT OF RISK." == F.SUDHA_QUOTE.upper()          # the card's two rows, word for word
    quote = add(Card(res_, XL, card_top, 3100,
                     [("SUDHA MURTY, " + F.SUDHA_MONTH_TXT, 170, "type", INK_M), ("“I TOOK A LITTLE", 300, "type", INK), ("BIT OF RISK.”", 300, "type", INK),
                      ("VIA BUSINESS TODAY, " + F.SUDHA_SRC_DATE_TXT, 150, "type", INK_M)],
                     t5 - 0.12, rot=-1.1, head_gap=200, gap=0.42))
    rx0, ry0, rx1, ry1 = quote.row(2)
    # underline "RISK." : the last word of row 2
    w_bit = text_width(res, "BIT OF ", quote.rows[2][1], "type", 0.02)
    ux0, ux1 = rx0 + w_bit, rx1
    ucx, ucy = quote.world((ux0 + ux1) / 2, ry1 + 50)
    add(PenMark("underline", ucx, ucy, (ux1 - ux0) * 1.08, 40, t_in=t_risk, dur=0.35, width=20, rgb=RED, rot=-1.1, seed=7, z=62))
    C1 = quote.rect.bottom() + 80
    add(Glow(XL, (C0 + C1) / 2, 4400, a=0.07))
    blk(t4 + 0.3, XL, C0 - 200, C_mid + 100, k=0.97, rot=-0.3, zmax=0.95, light=(XL, strip_y + 300))
    blk(t_money + 0.7, XL, C0 - 200, C_mid + 100, k=0.99, rot=-0.2, zmax=0.95, light=(XL, strip_y + 600))
    blk(t_almost + 0.3, XL, C0 - 200, C_mid + 100, k=1.0, rot=-0.1, zmax=0.95, light=(sliver_cx - 600, strip_y + 300))
    blk(t5 + 0.15, XL, C0 - 150, C1 + 100, k=0.98, rot=0.2, zmax=0.95, light=(XL, card_top + 700))
    blk(E(5) + 0.1, XL, C0 - 150, C1 + 100, k=1.0, rot=0.3, zmax=0.95, light=(XL, card_top + 700))
    veil(XL, B0, B1, t4 + 0.05, None)

    # ============================================================ D  THE CATCH: line 6
    D0 = C1 + 1300
    t6 = L(6)
    t_catch, t_flop, t_public = W(6, "catch") - 0.1, W(6, "flopped") - 0.06, W(6, "public") - 0.1
    y = D0 + ch("etch", 640)
    catch = g("THE CATCH", XL, y, 640, t_catch - 0.1, wipe=0.4, max_w=3300, track=0.04)
    y += 260
    ipo_rows = [("INFOSYS", 230, "type", INK_M), ("PUBLIC SHARE SALE", 300, "type", INK), (F.IPO_MONTH_TXT, 300, "type", INK)]
    ipo_h = Card(res_, XL, 0, 3000, ipo_rows, 0, rot=1.0, head_gap=220, gap=0.5).h + 520
    ipo = add(Card(res_, XL, y, 3000, ipo_rows, t_public, rot=1.0, head_gap=220, gap=0.5, h=ipo_h))
    sx, sy = ipo.world(ipo.rect.centerX() + 180, ipo.rect.bottom() - 300)
    add(Stamp("UNDERSUBSCRIBED", sx, sy, size=290, rot=-8.0, t_in=t_flop, rgb=STAMP, z=64))
    y = ipo.rect.bottom() + 230 + ch("etchm", 175)
    g("AT FIRST  ·  IN.COM, VIA WIKIPEDIA", XL, y, 175, t_flop + 0.35, max_w=3300, track=0.06)
    D1 = y + 60
    add(Glow(XL, (D0 + D1) / 2, 4300, a=0.07))
    blk(t6 + 0.2, XL, D0 - 200, D1 + 100, k=0.97, rot=0.4, zmax=0.95, light=(XL, D0 + 400))
    blk(t_public + 0.2, XL, D0 - 200, D1 + 100, k=0.99, rot=0.3, zmax=0.95, light=(XL, ipo.rect.centerY()))
    blk(t_flop + 0.22, XL, D0 - 200, D1 + 100, k=1.02, rot=0.2, zmax=0.95, light=(sx, sy), strength=0.36)
    blk(max(E(6) + 0.05, t_flop + 0.6), XL, D0 - 200, D1 + 100, k=1.03, rot=0.1, zmax=0.95, light=(sx, sy), strength=0.36)
    veil(XL, C0, C1, t6 + 0.05, None)

    # ============================================================ E  13%: line 7 (bottom of the right column)
    t7 = L(7)
    t_93, t_scraped, t_morgan, t_13 = W(7, "nineteen") - 0.06, W(7, "scraped") - 0.08, W(7, "Morgan") - 0.06, W(7, "thirteen") - 0.05
    E0 = D0 - 250
    y = E0 + ch("etch", 300)
    g(F.IPO_TXT, XR, y, 300, t_93, kind="gilt", land=True, track=0.12)
    y += 150 + ch("etch", 420)
    g("SCRAPED THROUGH", XR, y, 420, t_scraped, wipe=0.4, max_w=3300, track=0.03)
    y += 160
    R = 1080
    disc_cx, disc_cy = XR - 420, y + R + 60
    disc = add(Disc(res_, disc_cx, disc_cy, R, F.MS_ANGLE, 52.0, t_morgan, t_13 - 0.25, 560,
                    [("ALL OF", 200, "type", INK_M), ("INFOSYS", 320, "type", INK)], t_in=t7 + 0.05, text_at=(-0.08, -0.36)))
    tipx, tipy = disc.wedge_tip()
    y = disc_cy + R + 480 + ch("etch", 900)
    ms = g(F.MS_TXT, XR, y, 900, t_13, kind="gilt", land=True, hit=0.4, track=0.01)
    y += 170 + ch("etch", 400)
    g("MORGAN STANLEY", XR, y, 400, t_morgan + 0.1, wipe=0.4, max_w=3300, track=0.04)
    y += 150 + ch("etchm", 200)
    g("OF THE COMPANY  ·  BUSINESS TODAY, " + F.IPO_SRC_DATE_TXT, XR, y, 215, t_13 + 0.3, max_w=3300, track=0.05, rgb=FROST_M)
    E1 = y + 60
    add(Glow(XR, (E0 + E1) / 2, 4400, a=0.07))
    # whip right from D to E
    blk(max(t7 + 0.25, t_flop + 1.15), XR, E0 - 200, E1 + 100, k=0.97, rot=-0.4, zmax=0.95, light=(disc_cx, disc_cy))
    blk(t_morgan + 0.2, XR, E0 - 200, E1 + 100, k=0.99, rot=-0.3, zmax=0.95, light=(disc_cx + 300, disc_cy), strength=0.34)
    blk(t_13 + 0.25, XR, E0 - 200, E1 + 100, k=1.01, rot=-0.2, zmax=0.95, light=(XR - 300, y - 600), strength=0.34)
    blk(E(7) + 0.05, XR, E0 - 200, E1 + 100, k=1.02, rot=-0.1, zmax=0.95, light=(XR - 300, y - 600), strength=0.34)
    veil(XL, D0, D1, t7 + 0.3, None)

    # ============================================================ F  1999, NASDAQ: line 8 (above E)
    t8 = L(8)
    t_99, t_first, t_nasdaq = W(8, "nineteen") - 0.06, W(8, "first") - 0.08, W(8, "Nasdaq") - 0.08
    F1 = E0 - 1300
    # bottom up: the source line, the two etched lines, the caption strip, the print, 1999
    y = F1 - 60
    g("LISTED " + F.NASDAQ_DATE_TXT + "  ·  INDIA TODAY, " + F.NASDAQ_SRC_DATE_TXT, XR, y, 165, t_first + 0.4, max_w=3300, track=0.06,
      rgb=FROST_M)
    y -= ch("etchm", 165) + 150
    g("INDIA-REGISTERED COMPANY", XR, y, 300, t_first + 0.15, max_w=3300, track=0.03)
    y -= ch("etch", 300) + 110
    g("A FIRST FOR AN", XR, y, 300, t_first, track=0.03)
    y -= ch("etch", 300) + 230
    pw = 3100
    meta = doc.meta.get("P01", {"w": 1024, "h": 321})
    ph = pw * meta["h"] / meta["w"]
    cap_top = y - 300
    p_bot = cap_top - 90
    p_cy = p_bot - ph / 2 - pw * 0.035
    pr = add(Print("P01", XR, p_cy, pw, rot=0.8, t_in=t8 + 0.05, pin=False, border=0.035))
    add(FeltShadow(XR, p_cy, pw * 1.07, ph + pw * 0.07, 0.8, t8 + 0.05))
    cap = add(Card(res_, XR + 60, cap_top, 3000, [("NASDAQ, NEW YORK (A LATER PHOTO)  ·  PHOTO: BFISHADOW, CC BY 2.0", 150,
                                                   "type", INK)], t8 + 0.35, rot=-0.6, ruled=False, pad=80, sound=None))
    y = p_cy - ph / 2 - pw * 0.035 - 220
    g(F.NASDAQ_TXT, XR, y, 900, t_99, kind="gilt", land=True, hit=0.4, track=0.02)
    F0 = y - ch("etch", 900) - 80
    add(Flash(XR, y - 300, 1500, t_99, a=0.2))
    add(Glow(XR, (F0 + F1) / 2, 4400, a=0.07))
    blk(t8 + 0.25, XR, F0 - 200, F1 + 100, k=0.97, rot=0.3, zmax=0.95, light=(XR, p_cy))
    blk(t_first + 0.2, XR, F0 - 200, F1 + 100, k=0.99, rot=0.2, zmax=0.95, light=(XR, p_cy + 500))
    blk(E(8) + 0.05, XR, F0 - 200, F1 + 100, k=1.005, rot=0.1, zmax=0.95, light=(XR, p_cy + 500))
    veil(XR, E0, E1, t8 + 0.05, None)

    # ============================================================ G  THE OTHER SIDE: lines 9-10 (above F)
    t9, t10 = L(9), L(10)
    t_70, t_crit = W(9, "seventy") - 0.06, W(9, "criticised") - 0.06
    t_later, t_wrong = W(10, "later") - 0.08, W(10, "wrongly") - 0.06
    G1 = F0 - 1300
    # lower: 2023 (line 9)
    assert "HE SAID " + "YOUNG PEOPLE SHOULD BE WORKING " + F.HOURS_TXT == "HE SAID " + F.HOURS_WORDS.upper()
    c1_rows = [("N. R. NARAYANA MURTHY  ·  CNBC, " + F.HOURS_SRC_DATE_TXT, 140, "type", INK_M),
               ("HE SAID YOUNG PEOPLE", 250, "type", INK), ("SHOULD BE WORKING", 250, "type", INK),
               (F.HOURS_TXT + ".", 250, "type", INK)]
    c1_h = Card(res_, XR, 0, 3100, c1_rows, 0, rot=0.9, head_gap=200, gap=0.45).h
    c1 = add(Card(res_, XR, G1 - c1_h, 3100, c1_rows, t9 + 0.1, rot=0.9, head_gap=200, gap=0.45))
    hx0, hy0, hx1, hy1 = c1.row(3)
    w70 = text_width(res, F.HOURS_TXT, c1.rows[3][1], "type", 0.02)
    ex, ey = c1.world(hx0 + w70 / 2, (hy0 + hy1) / 2)
    add(PenMark("ellipse", ex, ey, w70 * 1.18, (hy1 - hy0) * 2.3, t_in=t_70, dur=0.45, width=18, rgb=RED, rot=0.9, seed=11, z=62))
    crit = add(Card(res_, c1.rect.right() - 820, c1.rect.bottom() - 70, 1500, [("CRITICISED", 250, "type", PAPER)], t_crit,
                    rot=5.0, ruled=False, pad=110, sound="pop", gain=0.4, z=46, paper=(176, 30, 26)))
    sx2, sy2 = crit.rect.centerX(), crit.rect.centerY()
    y = c1.rect.top() - 200
    g(F.HOURS_YEAR_TXT, XR, y, 420, t9 - 0.05, track=0.14)
    G_mid = y - ch("etch", 420)
    # upper: 2024 (line 10)
    assert "I WAS WRONGLY IDEALISTIC." == F.MURTHY_QUOTE.upper()
    c2_rows = [("N. R. NARAYANA MURTHY  ·  CNBC-TV18, " + F.IDEALISTIC_MONTH_TXT, 150, "type", INK_M),
               ("“I WAS WRONGLY", 330, "type", INK), ("IDEALISTIC.”", 330, "type", INK),
               ("ON KEEPING HIS WIFE OUT OF INFOSYS", 165, "type", INK_M)]
    c2_top = G_mid - 650 - Card(res_, XR, 0, 3100, c2_rows, 0, rot=-0.8, head_gap=200, gap=0.42).h
    c2 = add(Card(res_, XR, c2_top, 3100, c2_rows, t10 + 0.05, rot=-0.8, head_gap=200, gap=0.42))
    for ri in (1, 2):
        x0r, y0r, x1r, y1r = c2.row(ri)
        tw_ = x1r - x0r
        if ri == 1:
            off = text_width(res, "“I WAS ", c2.rows[1][1], "type", 0.02)
            x0r += off
            tw_ -= off
        hx, hy = c2.world(x0r + tw_ / 2, y1r - (y1r - y0r) * 0.42)
        add(PenMark("highlight", hx, hy, tw_ * 1.06, 0, t_in=t_wrong + (0 if ri == 1 else 0.3), dur=0.32,
                    width=(y1r - y0r) * 1.25, rot=-0.8, seed=20 + ri, z=41))
    y = c2.rect.top() - 200
    g(F.IDEALISTIC_YEAR_TXT, XR, y, 420, t10 - 0.05, track=0.14)
    G0 = y - ch("etch", 420) - 60
    add(Glow(XR, (G0 + G1) / 2, 4600, a=0.07))
    blk(t9 + 0.2, XR, G_mid - 250, G1 + 100, k=0.97, rot=-0.3, zmax=0.95, light=(XR, c1.rect.centerY()))
    blk(t_70 + 0.2, XR, G_mid - 250, G1 + 100, k=0.99, rot=-0.2, zmax=0.95, light=(ex, ey), strength=0.34)
    blk(t_crit + 0.2, XR, G_mid - 250, G1 + 100, k=1.0, rot=-0.1, zmax=0.95, light=(sx2, sy2), strength=0.34)
    blk(max(E(9) - 0.05, t_crit + 0.6), XR, G_mid - 250, G1 + 100, k=1.006, rot=0.0, zmax=0.95, light=(sx2, sy2),
        strength=0.34)                                              # hold: the CRITICISED slip is read before the move
    blk(max(t10 + 0.45, t_crit + 1.25), XR, G0 - 150, c2.rect.bottom() + 150, k=0.97, rot=0.3, zmax=0.95,
        light=(XR, c2.rect.centerY()))
    qx, qy = c2.world(c2.rect.centerX(), (c2.row(1)[1] + c2.row(2)[3]) / 2)
    blk(t_wrong + 0.35, XR, G0 - 150, c2.rect.bottom() + 150, k=1.02, rot=0.1, zmax=0.95, light=(qx, qy), strength=0.38)
    blk(E(10) + 0.05, XR, G0 - 150, c2.rect.bottom() + 150, k=1.03, rot=0.0, zmax=0.95, light=(qx, qy), strength=0.38)
    veil(XR, F0, F1, t9 + 0.05, None)
    veil(XR, G_mid, G1, t10 + 0.1, None, pad0=300)

    # ============================================================ H  THE LESSON + THE RULER: lines 11-12 (top right)
    t11, t12 = L(11), L(12)
    t_lesson, t_start, t_years, t_near = W(11, "lesson") - 0.1, W(11, "start") - 0.06, W(11, "years") - 0.06, W(11, "near") - 0.06
    t_twelve, t_public2, t_began = W(12, "twelve") - 0.06, W(12, "public") - 0.06, W(12, "all") - 0.1
    H1 = G0 - 1300
    # lower part (line 11), bottom up
    y = H1 - 40
    g("AND NEAR-MISSES", XR, y, 380, t_near, wipe=0.35, max_w=3300, track=0.03)
    y -= ch("etch", 380) + 140
    g("PLAN FOR YEARS", XR, y, 380, t_years, wipe=0.35, max_w=3300, track=0.03)
    y -= ch("etch", 380) + 260
    sm = g("SMALL.", XR, y, 820, t_start + 0.12, kind="gilt", land=True, track=0.02)
    y -= ch("etch", 820) + 200
    g("START", XR, y, 820, t_start, kind="gilt", land=True, hit=0.3, track=0.02)
    y_start = y
    y -= ch("etch", 820) + 230
    g("THE LESSON", XR, y, 300, t_lesson, wipe=0.4, track=0.12)
    H_mid = y - ch("etch", 300)
    # upper part (line 12): 12 YEARS, the ruler
    ppi = 252
    rx0 = XR - 6 * ppi - 70
    RW = 520
    ruler_y = H_mid - 1000 - RW
    ruler = add(Ruler(rx0, ruler_y, ppi, width=RW, t_in=t12 - 0.1))
    yl = ruler_y + RW + 170 + ch("etch", 300)
    g(str(F.FOUNDED_YEAR), ruler.x_at(0) - 60, yl, 300, t12 + 0.15, kind="gilt", land=True, track=0.04, align="left")
    g(str(F.IPO_YEAR), ruler.x_at(12) + 60, yl, 300, t_public2, kind="gilt", land=True, hit=0.25, track=0.04, align="right")
    add(PenMark("underline", (ruler.x_at(0) + ruler.x_at(12)) / 2, ruler_y - 30, ruler.x_at(12) - ruler.x_at(0), 12,
                t_in=t_twelve - 0.05, dur=0.7, width=20, rgb=RED, seed=31, z=62))
    y = ruler_y - 230
    g("FROM " + F.SEED_TXT + " TO THE IPO", XR, y, 230, t_twelve + 0.4, font="etchm", max_w=3300, track=0.06, rgb=FROST)
    y -= ch("etchm", 230) + 160
    yrs = g(F.YEARS_TXT, XR, y, 760, t_twelve, kind="gilt", land=True, hit=0.45, track=0.03, max_w=3300)
    H0 = y - ch("etch", 760) - 60
    add(Flash(XR, y - 300, 1600, t_twelve, a=0.22))
    add(Glow(XR, (H0 + H1) / 2, 4600, a=0.08))
    blk(t11 + 0.25, XR, H_mid - 200, H1 + 100, k=0.97, rot=-0.3, zmax=0.95, light=(XR, y_start))
    blk(t_years + 0.1, XR, H_mid - 200, H1 + 100, k=0.99, rot=-0.2, zmax=0.95, light=(XR, y_start + 600))
    blk(E(11) + 0.02, XR, H_mid - 200, H1 + 100, k=1.0, rot=-0.1, zmax=0.95, light=(XR, y_start + 900))
    blk(t12 + 0.45, XR, H0 - 150, yl + 150, k=0.97, rot=0.2, zmax=0.95, light=(XR, ruler_y))
    blk(t_twelve + 0.45, XR, H0 - 150, yl + 150, k=0.99, rot=0.1, zmax=0.95, light=(XR, ruler_y - 300), strength=0.34)
    blk(max(t_public2 + 0.55, t_twelve + 1.0), XR, H0 - 150, yl + 150, k=1.0, rot=0.0, zmax=0.95, light=(XR, ruler_y - 300),
        strength=0.34)
    veil(XR, G0, G1, t11 + 0.05, None)
    veil(XR, H_mid, H1, E(11) + 0.05, None, pad0=450)

    # ============================================================ the desk (now that its size is known)
    bx0, by0, bx1, by1 = XL - 4200, min(A0, H0) - 4000, XR + 4200, max(D1, E1) + 4000
    add(GlassSheen(bx0, by0, bx1, by1))
    ground = [it for it in film.items if isinstance(it, GlassSheen) or type(it) is Glow]
    for v in veils:
        v.ground = ground
    film.add(DeskBand(film, ground))

    # ============================================================ the loop: a level whip left onto the frame-0 key
    vA.t_out = t_began - 0.35                                      # the hook comes back for the loop
    a_key(max(t_began + 0.45, t_public2 + 1.35), k=0.99, rot=-0.3)
    a_key(dur - 0.5, k=0.997, rot=-0.3)
    a_key(dur, k=1.0, rot=-0.3)                                     # == the frame-0 key: the Short loops
    cue("shimmer", t_ten, 0.12)                                     # the gilding catching the lamp
    cue("shimmer", t_twenty, 0.12)
    cue("boom", t_flop, 0.4)                                        # the re-hook: going public nearly flopped
    cue("riser", t11 - 0.6, 0.18, dur=0.55)
    cue("impact", t_twelve + 0.05, 0.25)
    film._zA = zA
    film._timing_report = T.report()
    return film
