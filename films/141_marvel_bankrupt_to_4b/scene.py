"""141: DID MARVEL GO BANKRUPT? THEN DISNEY PAID $4 BILLION.  Vertical Short (1080x1920) on this film's own world,
THE INKING TABLE (make_board.py textures): a comic artist's drafting table at night. Six oversized Bristol art boards
(11 x 17, non-photo-blue rulings and ruler ticks, crop marks) lie in two columns on a black-stained pine table under a
swing-arm lamp, with India-ink pots, a brush jar and a steel rule at the edges. Every cluster is a comic page: inked
panel borders, four-colour Ben-Day dots (cyan, magenta, yellow, red), yellow narration boxes, starbursts and burst
lettering; panels sit as blue pencil roughs until the narrator reaches them, then ink on and colour in.

  THE IDEA    frame 0: the splash page: DID MARVEL GO BANKRUPT? in a yellow box over a starburst $4 BILLION, WHAT DISNEY
              AGREED TO PAY, AUG 31, 2009, speed lines all round. Down the table: THE 1990s (two fans of trading cards,
              FLEER, SKYBOX, a red DEBT stamp), comic and card sales falling, a BANKRUPT burst with CHAPTER 11 · DEC 27,
              1996. Then LICENSED OUT: five studio tags swing in on a rail (SONY, FOX, NEW LINE, UNIVERSAL, LIONS GATE);
              2005: $525 MILLION lands whole (a $??? placeholder until 'five hundred'), the Merrill Lynch facility. A
              whip across: TRUE SCALE, 5,000 printed squares (1 square = 1 character) with the ten pledged ones lit and
              named; NON-RECOURSE: the 10 film rights slide into LENDERS' CLAIM, THE REST OF MARVEL is locked out of
              reach. Up: + IRON MAN clipped on (added Oct 2006), a ticket stub IN THEATERS MAY 2, 2008; AUG 31, 2009,
              DISNEY + MARVEL, 5,000+ CHARACTERS, and TRUE SCALE 1 dot = $1 million: the loan's 525 red dots, then the
              Ben-Day panel fills to 4,000 dots, ~$4 BILLION, ~7.6x THE LOAN. Up again, the lesson: an OWNED stamp in a
              burst, a FOR RENT · CHEAP tag struck through. Pull back over the table; back to the splash page (the loop).
  THE TYPE    Bangers (burst lettering, figures), Shantell Sans ExtraBold / SemiBold (narration and label lettering),
              Roboto Condensed Bold / ExtraBold (dates, sources, the ten names, the fixed lines). Every figure from
              facts.py; a figure appears whole on its spoken word, never rolling.
  Layout (x: XL / XR page columns, y: tops of the art boards, y down; the lamp stands above row R0, left):
      XL  A hook (R0)          1, 11  | F the lesson (R0)       10
      XL  B bankrupt (R1)      2, 3   | E Iron Man, Disney (R1) 8, 9
      XL  C rented, loan (R2)  4, 5   | D collateral (R2)       6, 7
Camera: A -> B -> C (down the left column) -> whip across -> D -> E -> F (up the right column) -> wide over the table ->
A = the frame-0 key; the last 0.6 s hold it frame by frame (the handheld wobble cancelled, as 128-140). World units are
4K px at zoom 1; a vertical frame at zoom z shows 3840/z x 6827/z. Resting frames keep lettering between 7 % and 64 % of
the height and 5 % and 88 % of the width; Band redraws the table below 65.5 % and a dark fade above 6.1 % (captions, the
fixed lines, player icons).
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
from engine import (SAMPLING, Board, Film, Item, ease_in_out, ease_out_back, ease_out_cubic, paint,  # noqa: E402
                    partial_path, ramp, text_width)

# ------------------------------------------------------------------ the look
BG = (16, 12, 10)
DIM = (5, 4, 3)
PAPER = (247, 244, 234)
NPB = (112, 182, 226)            # non-photo blue
INK = (20, 19, 24)
INK_G = (96, 94, 100)
CYAN = (0, 152, 214)
MAG = (220, 22, 122)
YEL = (255, 214, 0)
RED = (220, 34, 38)
CAPY = (255, 233, 120)           # narration-box yellow
MANILA = (224, 194, 138)
WHITE = (255, 255, 255)
LAMPW = (255, 214, 160)

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.08, 0.64        # a framed box sits between 8 % and 64 % of the height
LEFT_F, RIGHT_F = 0.06, 0.865    # ... and between 6 % and 86.5 % of the width

# ------------------------------------------------------------------ geography (world px, y down)
XL, XR = -2300.0, 2300.0
PW, PH = 3400.0, 5250.0           # an 11 x 17 art board
HPW = PW / 2
INCH = PW / 11
M = 170.0                         # margin to the inked live area
LX = HPW - M                      # live-area half width (1530)
GAPY = 1500.0
R0, R1, R2 = 0.0, PH + GAPY, 2 * (PH + GAPY)
GUT = 90.0                        # gutter between panels
BW = 24.0                         # panel border (ink)

LOOP = None

# ------------------------------------------------------------------ helpers (as in films 120-140)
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
    if track == 0.0:
        c.drawString(text, x0, y, f, p)
        return total
    cx_ = x0
    for i, ch in enumerate(text):
        c.drawString(ch, cx_, y, f, p)
        cx_ += widths[i] + gap
    return total


def fxtext(c, res, text, x, y, size, font, fill, a=1.0, track=0.0, align="left", stroke=0.075, shadow=0.055,
           sh_rgb=INK):
    """Comic lettering: a hard offset shadow, a black outline, the fill on top."""
    if a <= 0.01:
        return
    if shadow:
        dtext(c, res, text, x + size * shadow, y + size * shadow, size, font, paint(sh_rgb, 0.95 * a), track, align)
    if stroke:
        sp = paint(INK, a, stroke=size * stroke)
        dtext(c, res, text, x, y, size, font, sp, track, align)
    dtext(c, res, text, x, y, size, font, paint(fill, a), track, align)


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


def mix(a, b, k):
    return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))


def shade(rgb, k):
    return tuple(int(max(0, min(255, v * k))) for v in rgb)


def rrect(x0, y0, x1, y1, r):
    return skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y1), r, r)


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


def lw(w):
    """An angular frequency rounded to a whole number of cycles over the film, so the last frame is the first's."""
    if not LOOP:
        return w
    return max(1, round(w * LOOP / (2 * math.pi))) * 2 * math.pi / LOOP


def bendots(c, res, rect, rgb, a, tile=BOARD.DOT_TILE, grad=None, ox=0.0, oy=0.0):
    """A Ben-Day screen of `rgb` dots over rect (tiled, tinted with a colour filter). grad = (x0, y0, x1, y1): the
    screen fades from nothing at (x0, y0) to full at (x1, y1)."""
    if a <= 0.01:
        return
    c.save()
    c.clipRect(rect)
    if grad:
        c.saveLayer(rect, None)
    p = skia.Paint(AntiAlias=True)
    p.setColorFilter(skia.ColorFilters.Blend(col(rgb), skia.BlendMode.kSrcIn))
    p.setAlphaf(min(1.0, a))
    tile_rect(c, tex(res, "dots", 256), rect, tile, ox, oy, p)
    if grad:
        mk = lin(grad[0], grad[1], grad[2], grad[3], [(0, 0, 0, 0), (0, 0, 0, 255)])
        mk.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(rect, mk)
        c.restore()
    c.restore()


def wear(c, res, rect, a=0.5, salt=0.0):
    """Knock printing speckle out of what was just drawn in the current layer."""
    p = skia.Paint(AntiAlias=True)
    p.setBlendMode(skia.BlendMode.kDstOut)
    p.setAlphaf(a)
    tile_rect(c, tex(res, "inkwear", 512), rect, BOARD.WEAR_W, 137.0 * salt, 71.0 * salt, p)


def pop_scale(t, t_in, dur=0.3, s0=0.55):
    """Scale of a comic element popping in: s0 -> overshoot -> 1."""
    if t_in <= 0:
        return 1.0
    u = ramp(t, t_in, dur)
    return s0 + (1 - s0) * ease_out_back(u, 2.2)


# ------------------------------------------------------------------ items
class It(Item):
    """Item with an AWAY window: away = (t_leave, t_back) fades it out from t_leave and brings it back from t_back."""
    away = None

    def fade(self, t):
        k = 1.0 if self.t_out is None else 1 - ramp(t, self.t_out, 0.3)
        if self.away:
            t0, t1 = self.away
            if t >= t0:
                k *= ramp(t, t1, 0.3) if (t1 is not None and t >= t1) else 1 - ramp(t, t0, 0.3)
        return k

    def appear(self, t, dur=0.3):
        return 1.0 if self.t_in <= 0 else min(1.0, max(0.0, (t - self.t_in) / dur))


class Label(It):
    """A line of lettering. style: 'ink' (black), 'red', 'grey', 'blue' (navy-ish ink), 'fx' (comic lettering: fill
    `rgb`, black outline, hard shadow). anim: 'pop' (scales in with an overshoot), 'fade', 'wipe' (lettered left to
    right). A figure may wait as a placeholder `ph` (e.g. '$???') from t_in until t_land, when it lands whole with a
    jolt; it never shows any other number. pulse: times of a short emphasis jolt."""
    z = 70
    RGB = {"ink": INK, "red": RED, "grey": INK_G, "fx": RED, "white": WHITE}

    def __init__(self, text, x, y, size, font="letter", style="ink", rgb=None, t_in=-5.0, align="center", track=0.0,
                 t_land=None, ph=None, max_w=None, sound=None, t_out=None, z=None, anim="pop", rot=0.0, pulse=(),
                 ph_rgb=None, stroke=0.075, shadow=0.055, sh_rgb=INK, dur=None):
        super().__init__(t_in, t_out, z, True)
        self.text, self.x, self.y, self.size, self.font, self.style = text, x, y, size, font, style
        self.rgb = rgb or self.RGB.get(style, INK)
        self.align, self.track, self.t_land, self.max_w, self.sound = align, track, t_land, max_w, sound
        self.ph, self.anim, self.rot, self.pulse = ph, anim, rot, pulse
        self.ph_rgb = ph_rgb or INK_G
        self.stroke, self.shadow, self.sh_rgb = stroke, shadow, sh_rgb
        self.dur = dur or (0.3 if anim == "pop" else 0.22 if anim == "wipe" else 0.18)

    def sz(self, res):
        if self.max_w:
            w = max(tw(res, s, 1000, self.font, self.track) for s in ([self.text] + ([self.ph] if self.ph else [])))
            return min(self.size, self.max_w / max(1e-6, w) * 1000)
        return self.size

    def width(self, res, text=None):
        return tw(res, text or self.text, self.sz(res), self.font, self.track)

    def box(self, res, text=None):
        text = text or self.text
        s = self.sz(res)
        w = tw(res, text, s, self.font, self.track)
        x0 = self.x - (w / 2 if self.align == "center" else w if self.align == "right" else 0)
        desc = 0.24 if any(ch in text for ch in "gjpqy,()$\u2019") else 0.04
        top = cap_h(res, self.font, s) * (1.12 if any(ch in text for ch in "?%\"'$\u2248*+") else 1.0)
        if self.style == "fx":
            desc += self.shadow + self.stroke / 2
            top += s * self.stroke / 2
        return x0, self.y - top, x0 + w, self.y + s * desc

    def bounds(self, res):
        x0, y0, x1, y1 = self.box(res)
        return skia.Rect.MakeLTRB(x0 - 900, y0 - 900, x1 + 900, y1 + 1200)

    def cues(self):
        out = []
        if self.t_land is not None and self.t_land > 0:
            out.append((self.sound or "impact", self.t_land, 0.2, {}))
            if self.ph and self.t_in > 0:
                out.append(("click", self.t_in, 0.1, {}))
        elif self.t_in > 0:
            out.append((self.sound or ("pop" if self.anim == "pop" else "click"), self.t_in, 0.1, {}))
        return out

    def ink(self, c, res, text, x, y, s, a, rgb):
        if a <= 0.01:
            return
        if self.style == "fx":
            fxtext(c, res, text, x, y, s, self.font, rgb, a, self.track, self.align, self.stroke, self.shadow,
                   self.sh_rgb)
            return
        dtext(c, res, text, x, y, s, self.font, paint(rgb, 0.96 * a), self.track, self.align)

    def state(self, t):
        """(text, rgb, jolt) shown at t, or None."""
        if self.t_land is None:
            return self.text, self.rgb, None
        if t < self.t_land:
            return (self.ph, self.ph_rgb, None) if self.ph else None
        return self.text, self.rgb, self.t_land

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        st = self.state(t)
        if st is None:
            return
        text, rgb, jolt = st
        if self.t_in > 0 and t < self.t_in:
            return
        s = self.sz(res)
        c.save()
        if self.rot:
            c.translate(self.x, self.y); c.rotate(self.rot); c.translate(-self.x, -self.y)
        x0, y0, x1, y1 = self.box(res, text)
        cx_, cy_ = (x0 + x1) / 2, (y0 + y1) / 2
        sc = 1.0
        if self.t_in > 0 and t < self.t_in + self.dur and (jolt is None or self.ph is None):
            if self.anim == "pop":
                sc = pop_scale(t, self.t_in, self.dur)
                a *= min(1.0, (t - self.t_in) / 0.07)
            elif self.anim == "wipe":
                u = (t - self.t_in) / self.dur
                c.clipRect(skia.Rect.MakeLTRB(x0 - s, y0 - s, x0 + (x1 - x0 + s * 0.3) * ease_in_out(u), y1 + s))
            else:
                a *= ease_in_out((t - self.t_in) / self.dur)
        if jolt is not None and t < jolt + 0.24:
            u = (t - jolt) / 0.24
            sc *= 1.14 - 0.14 * ease_out_cubic(u)
        for tp in self.pulse:
            if tp <= t < tp + 0.34:
                u = (t - tp) / 0.34
                sc *= 1 + 0.06 * math.sin(math.pi * u)
        if sc != 1.0:
            c.translate(cx_, cy_); c.scale(sc, sc); c.translate(-cx_, -cy_)
        self.ink(c, res, text, self.x, self.y, s, a, rgb)
        c.restore()


class Table(Board):
    """The drafting table (tiled black-stained pine), with the swing-arm lamp's warm pool at the top left and a soft
    fall-off down the table (world-anchored gradients)."""
    z = -100

    def __init__(self):
        super().__init__("table.png", BOARD.TABLE_W)

    def draw(self, c, res, t):
        v = res.view
        tile_rect(c, tex(res, "table", 1024), v, BOARD.TABLE_W, 0, 0)
        g = rad(-3800, -1600, 15000, [(255, 200, 140, 46), (255, 190, 130, 18), (0, 0, 0, 0)], [0.0, 0.45, 1.0])
        g.setBlendMode(skia.BlendMode.kScreen)
        c.drawRect(v, g)
        c.drawRect(v, lin(0, -3000, 0, R2 + PH + 3000, [(0, 0, 0, 0), (0, 0, 0, 50), (0, 0, 0, 110)], [0.0, 0.55, 1.0]))


class ArtBoard(It):
    """An 11 x 17 Bristol art board lying on the table: its soft shadow, the paper, non-photo-blue rulings (the live
    area, a ruler scale along the top and left edges, centre marks) and crop marks in the corners."""
    z = -40

    def __init__(self, cx, y0, rot=0.0):
        super().__init__(-5.0, None, None, False)
        self.cx, self.y0, self.rot = cx, y0, rot

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.cx - HPW - 400, self.y0 - 400, self.cx + HPW + 400, self.y0 + PH + 500)

    def draw(self, c, res, t):
        cx, y0 = self.cx, self.y0
        x0, x1, y1 = cx - HPW, cx + HPW, y0 + PH
        c.save()
        if self.rot:
            c.translate(cx, y0 + PH / 2); c.rotate(self.rot); c.translate(-cx, -(y0 + PH / 2))
        c.drawRect(skia.Rect.MakeLTRB(x0 + 50, y0 + 70, x1 + 90, y1 + 110), paint((0, 0, 0), 0.7, blur=90))
        r = skia.Rect.MakeLTRB(x0, y0, x1, y1)
        c.save(); c.clipRect(r)
        tile_rect(c, tex(res, "bristol", 512), r, BOARD.BRISTOL_W, x0, y0)
        c.drawRect(r, lin(x0, y0, x1, y1, [(255, 240, 210, 18), (0, 0, 0, 0), (0, 0, 0, 14)], [0.0, 0.5, 1.0]))
        bp = paint(NPB, 0.55, stroke=6)
        c.drawRect(skia.Rect.MakeLTRB(cx - LX - 40, y0 + M - 40, cx + LX + 40, y1 - M + 40), bp)
        tp = paint(NPB, 0.5, stroke=5)
        k = 0
        x = x0 + INCH / 4
        while x < x1 - 20:                                         # a ruler scale along the top edge (quarter inches)
            h = 60 if k % 4 == 3 else 28
            c.drawLine(x, y0 + 14, x, y0 + 14 + h, tp)
            x += INCH / 4
            k += 1
        k = 0
        y = y0 + INCH / 4
        while y < y1 - 20:                                         # ... and down the left edge
            h = 60 if k % 4 == 3 else 28
            c.drawLine(x0 + 14, y, x0 + 14 + h, y, tp)
            y += INCH / 4
            k += 1
        for (mx, my) in ((cx, y0 + 70), (cx, y1 - 70), (x1 - 70, y0 + PH / 2)):
            c.drawLine(mx - 40, my, mx + 40, my, tp)
            c.drawLine(mx, my - 40, mx, my + 40, tp)
        c.restore()
        cp = paint(INK, 0.6, stroke=5)                             # crop marks just outside the trim
        for (ex, ey, sx, sy) in ((x0, y0, -1, -1), (x1, y0, 1, -1), (x0, y1, -1, 1), (x1, y1, 1, 1)):
            c.drawLine(ex + sx * 30, ey, ex + sx * 190, ey, cp)
            c.drawLine(ex, ey + sy * 30, ex, ey + sy * 190, cp)
        c.restore()


class Panel(It):
    """A comic panel. Before t_in: a loose non-photo-blue pencil rough. From t_in: the black border inks on round the
    panel, then the flat colour and the Ben-Day screen come in. fill: flat tint; dots: (rgb, alpha, grad) with grad a
    (fx0, fy0, fx1, fy1) direction in panel fractions."""
    z = -20

    def __init__(self, x0, y0, x1, y1, t_in=-5.0, fill=None, dots=None, ink_dur=0.35):
        super().__init__(t_in, None, None, False)
        self.r = (x0, y0, x1, y1)
        self.fill, self.dots, self.ink_dur = fill, dots, ink_dur
        p = skia.Path()
        p.moveTo(x0, y0); p.lineTo(x1, y0); p.lineTo(x1, y1); p.lineTo(x0, y1); p.close()
        self.path = p

    def bounds(self, res):
        x0, y0, x1, y1 = self.r
        return skia.Rect.MakeLTRB(x0 - 100, y0 - 100, x1 + 100, y1 + 100)

    def cues(self):
        return [("pencil", self.t_in, 0.08, {"dur": 0.35})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        x0, y0, x1, y1 = self.r
        u = 1.0 if self.t_in <= 0 else ramp(t, self.t_in, self.ink_dur)
        v = 1.0 if self.t_in <= 0 else ramp(t, self.t_in + 0.12, 0.3)
        rect = skia.Rect.MakeLTRB(x0, y0, x1, y1)
        if u < 1:
            rp = paint(NPB, 0.55 * (1 - v), stroke=7)              # the pencil rough fades as the ink goes down
            c.drawRect(skia.Rect.MakeLTRB(x0 + 10, y0 - 8, x1 - 6, y1 + 12), rp)
            c.drawLine(x0 - 30, y0 + 14, x1 + 40, y0 + 4, rp)
        if v > 0:
            if self.fill:
                c.drawRect(rect, paint(self.fill, v))
            if self.dots:
                rgb, a, g = self.dots
                gr = (x0 + (x1 - x0) * g[0], y0 + (y1 - y0) * g[1], x0 + (x1 - x0) * g[2], y0 + (y1 - y0) * g[3]) if g else None
                bendots(c, res, rect, rgb, a * v, grad=gr, ox=x0, oy=y0)
        if u > 0:
            c.drawPath(partial_path(self.path, ease_in_out(u)), paint(INK, 0.97, stroke=BW))


class SpeedLines(It):
    """Splash-page action lines: thin black wedges from a centre out to the panel edge (clipped to the panel)."""
    z = -15

    def __init__(self, cx, cy, rect, n=64, r0=1700, seed=0):
        super().__init__(-5.0, None, None, False)
        self.cx, self.cy, self.rect, self.n, self.r0 = cx, cy, rect, n, r0
        p = skia.Path()
        for k in range(n):
            a = 2 * math.pi * (k + 0.5 * hsh(k, seed)) / n
            w = 0.006 + 0.012 * hsh(k, seed + 1)
            ra = r0 * (0.92 + 0.35 * hsh(k, seed + 2))
            rb = 6000
            p.moveTo(cx + math.cos(a - w) * rb, cy + math.sin(a - w) * rb)
            p.lineTo(cx + math.cos(a) * ra, cy + math.sin(a) * ra)
            p.lineTo(cx + math.cos(a + w) * rb, cy + math.sin(a + w) * rb)
            p.close()
        self.path = p

    def bounds(self, res):
        return skia.Rect.MakeLTRB(*self.rect)

    def draw(self, c, res, t):
        c.save()
        c.clipRect(skia.Rect.MakeLTRB(*self.rect))
        c.drawPath(self.path, paint(INK, 0.16))
        c.restore()


def burst_path(cx, cy, rx, ry, n, depth, seed, rot=0.0):
    p = skia.Path()
    for k in range(2 * n):
        a = math.radians(rot) + math.pi * k / n + 0.06 * (hsh(k, seed) - 0.5)
        rr = 1.0 if k % 2 == 0 else 1 - depth * (0.8 + 0.4 * hsh(k, seed + 3))
        if k % 2 == 0:
            rr *= 0.94 + 0.12 * hsh(k, seed + 5)
        x, y = cx + math.cos(a) * rx * rr, cy + math.sin(a) * ry * rr
        if k == 0:
            p.moveTo(x, y)
        else:
            p.lineTo(x, y)
    p.close()
    return p


class Burst(It):
    """A starburst balloon: hard black shadow, coloured fill (optionally with a Ben-Day screen), a thick outline. It
    pops in at t_in (from t_in <= 0 it is simply there). pulse: emphasis times."""
    z = 50

    def __init__(self, cx, cy, rx, ry, t_in=-5.0, n=16, depth=0.24, fill=YEL, edge=INK, ew=26, seed=0, rot=0.0,
                 dots=None, t_out=None, sound="pop", pulse=()):
        super().__init__(t_in, t_out, None, True)
        self.cx, self.cy, self.rx, self.ry = cx, cy, rx, ry
        self.fill, self.edge, self.ew, self.dots, self.sound, self.pulse = fill, edge, ew, dots, sound, pulse
        self.path = burst_path(cx, cy, rx, ry, n, depth, seed, rot)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.cx - self.rx - 300, self.cy - self.ry - 300, self.cx + self.rx + 300,
                                  self.cy + self.ry + 300)

    def cues(self):
        return [(self.sound, self.t_in, 0.25, {})] if self.t_in > 0 and self.sound else []

    def draw(self, c, res, t):
        if self.t_in > 0 and t < self.t_in:
            return
        a = self.fade(t)
        if a <= 0.01:
            return
        sc = pop_scale(t, self.t_in, 0.34, 0.25)
        for tp in self.pulse:
            if tp <= t < tp + 0.34:
                sc *= 1 + 0.05 * math.sin(math.pi * (t - tp) / 0.34)
        c.save()
        c.translate(self.cx, self.cy); c.scale(sc, sc); c.rotate(6 * (1 - min(1.0, sc))); c.translate(-self.cx, -self.cy)
        sh = skia.Path(self.path)
        sh.offset(self.rx * 0.035, self.ry * 0.05)
        c.drawPath(sh, paint(INK, 0.95 * a))
        c.drawPath(self.path, paint(self.fill, a))
        if self.dots:
            rgb, da = self.dots
            c.save(); c.clipPath(self.path, skia.ClipOp.kIntersect, True)
            b = self.path.computeTightBounds()
            bendots(c, res, b, rgb, da * a, grad=(self.cx, self.cy, b.right(), b.bottom()))
            c.restore()
        c.drawPath(self.path, paint(self.edge, a, stroke=self.ew))
        c.restore()


class CapBox(It):
    """A narration box: a yellow (or white) rectangle with a black border and a hard shadow, lettered inside. (x, y)
    = its top-left corner (anchor 'tl') or top centre ('tc'). Pops in at t_in."""
    z = 66

    def __init__(self, lines, x, y, size, t_in=-5.0, font="burst", rot=-1.0, fill=CAPY, ink=INK, pad=None,
                 w=None, lead=1.12, anchor="tl", align="center", sound="pop", track=0.02, t_out=None, max_w=None):
        super().__init__(t_in, t_out, None, True)
        self.lines = lines if isinstance(lines, (list, tuple)) else [lines]
        self.text = " / ".join(self.lines)
        self.x, self.y, self.size, self.font, self.rot, self.fill, self.ink_rgb = x, y, size, font, rot, fill, ink
        self.pad, self.w, self.lead, self.anchor, self.align, self.sound = pad, w, lead, anchor, align, sound
        self.track, self.max_w = track, max_w

    def sz(self, res):
        if self.max_w:
            pad = self.pad if self.pad is not None else 0.42 * self.size
            w = max(tw(res, s, 1000, self.font, self.track) for s in self.lines)
            return min(self.size, (self.max_w - 2 * pad) / max(1e-6, w) * 1000)
        return self.size

    def geom(self, res):
        s = self.sz(res)
        pad = self.pad if self.pad is not None else 0.42 * s
        ch = cap_h(res, self.font, s)
        w = self.w or (max(tw(res, ln, s, self.font, self.track) for ln in self.lines) + 2 * pad)
        h = ch + (len(self.lines) - 1) * s * self.lead + 2 * pad
        x0 = self.x if self.anchor == "tl" else self.x - w / 2
        return x0, self.y, x0 + w, self.y + h, s, pad, ch

    def box(self, res):
        x0, y0, x1, y1, *_ = self.geom(res)
        return x0, y0, x1, y1

    def bounds(self, res):
        x0, y0, x1, y1 = self.box(res)
        return skia.Rect.MakeLTRB(x0 - 600, y0 - 600, x1 + 600, y1 + 600)

    def cues(self):
        return [(self.sound, self.t_in, 0.12, {})] if self.t_in > 0 and self.sound else []

    def draw(self, c, res, t):
        if self.t_in > 0 and t < self.t_in:
            return
        a = self.fade(t)
        if a <= 0.01:
            return
        x0, y0, x1, y1, s, pad, ch = self.geom(res)
        cx_, cy_ = (x0 + x1) / 2, (y0 + y1) / 2
        sc = pop_scale(t, self.t_in, 0.26, 0.6)
        c.save()
        c.translate(cx_, cy_); c.rotate(self.rot); c.scale(sc, sc); c.translate(-cx_, -cy_)
        a *= 1.0 if self.t_in <= 0 else min(1.0, (t - self.t_in) / 0.07)
        r = skia.Rect.MakeLTRB(x0, y0, x1, y1)
        c.drawRect(skia.Rect.MakeLTRB(x0 + 34, y0 + 40, x1 + 34, y1 + 40), paint(INK, 0.95 * a))
        c.drawRect(r, paint(self.fill, a))
        c.drawRect(r, paint(INK, a, stroke=18))
        for i, ln in enumerate(self.lines):
            y = y0 + pad + ch + i * s * self.lead
            if self.align == "center":
                dtext(c, res, ln, cx_, y, s, self.font, paint(self.ink_rgb, a), self.track, "center")
            else:
                dtext(c, res, ln, x0 + pad, y, s, self.font, paint(self.ink_rgb, a), self.track, "left")
        c.restore()


class CardFan(It):
    """A fan of n generic trading cards (white border, a halftone picture area in one process colour, a blank
    name plate; no logo, no picture of anyone) that slides into place card by card from t_in."""
    z = 30

    def __init__(self, cx, cy, n, w, h, rgb, t_in, spread=9.0, seed=0, from_dx=0.0, from_dy=700.0, base_rot=0.0):
        super().__init__(t_in, None, None, True)
        self.cx, self.cy, self.n, self.w, self.h, self.rgb = cx, cy, n, w, h, rgb
        self.spread, self.seed, self.from_dx, self.from_dy, self.base_rot = spread, seed, from_dx, from_dy, base_rot

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.cx - self.w * 1.6 - 800, self.cy - self.h - 800, self.cx + self.w * 1.6 + 800,
                                  self.cy + self.h + 800)

    def cues(self):
        return [("slide", self.t_in, 0.2, {})]

    def card(self, c, res, a, k):
        w, h = self.w, self.h
        r = skia.Rect.MakeLTRB(-w / 2, -h, w / 2, 0)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-w / 2 + 16, -h + 22, w / 2 + 16, 22), 26, 26),
                    paint(INK, 0.45 * a, blur=14))
        c.drawRRect(skia.RRect.MakeRectXY(r, 26, 26), paint(WHITE, a))
        inner = skia.Rect.MakeLTRB(-w / 2 + 34, -h + 34, w / 2 - 34, -h * 0.26)
        c.drawRect(inner, paint(mix(self.rgb, WHITE, 0.72), a))
        bendots(c, res, inner, self.rgb, 0.95 * a, tile=360.0, grad=(0, -h * 0.26, 0, -h + 34), ox=k * 37.0)
        c.drawRect(inner, paint(INK, a, stroke=10))
        c.drawRect(skia.Rect.MakeLTRB(-w / 2 + 34, -h * 0.2, w / 2 - 34, -h * 0.08), paint(self.rgb, a))
        c.drawRect(skia.Rect.MakeLTRB(-w / 2 + 70, -h * 0.165, w / 2 - 70, -h * 0.115), paint(WHITE, 0.8 * a))
        c.drawRRect(skia.RRect.MakeRectXY(r, 26, 26), paint(INK, a, stroke=8))

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        a0 = self.fade(t)
        for k in range(self.n):
            tk = self.t_in + 0.06 * k
            if t < tk:
                continue
            u = ease_out_cubic(ramp(t, tk, 0.28))
            ang = self.base_rot + (k - (self.n - 1) / 2) * self.spread
            c.save()
            c.translate(self.cx + self.from_dx * (1 - u), self.cy + self.from_dy * (1 - u))
            c.rotate(ang * u + (ang - 25) * (1 - u) * 0.3)
            self.card(c, res, a0 * min(1.0, u * 3), k)
            c.restore()


class Tag(It):
    """A manila shipping tag on a string, lettered in black; it swings in at t_in and settles (damped)."""
    z = 46

    def __init__(self, text, x, y, w, h, t_in, size, rot=-3.0, font="burst", seed=0, string=True, rgb=MANILA,
                 ink=INK, track=0.02, str_len=520.0):
        super().__init__(t_in, None, None, True)
        self.str_len = str_len
        self.text, self.x, self.y, self.w, self.h, self.size, self.rot = text, x, y, w, h, size, rot
        self.font, self.seed, self.string, self.rgb, self.ink_rgb, self.track = font, seed, string, rgb, ink, track

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 600, self.y - self.h / 2 - 900, self.x + self.w + 600,
                                  self.y + self.h / 2 + 600)

    def box(self, res):
        return self.x, self.y - self.h / 2, self.x + self.w, self.y + self.h / 2

    def cues(self):
        return [("slide", self.t_in, 0.14, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        if self.t_in > 0 and t < self.t_in:
            return
        a = self.fade(t) * (1.0 if self.t_in <= 0 else min(1.0, (t - self.t_in) / 0.08))
        u = max(0.0, t - self.t_in) if self.t_in > 0 else 9.0
        ang = self.rot + 26 * math.exp(-5.0 * u) * math.cos(11 * u)
        x, y, w, h = self.x, self.y, self.w, self.h
        hx, hy = x + h * 0.32, y                                   # the hole, the pivot
        c.save()
        if self.string:
            sp = paint((236, 230, 214), a, stroke=10)
            pth = skia.Path()
            sl = self.str_len
            pth.moveTo(hx, hy); pth.quadTo(hx - 0.27 * sl, hy - 0.5 * sl, hx - 0.12 * sl, hy - sl)
            c.drawPath(pth, paint(INK, 0.4 * a, stroke=16))
            c.drawPath(pth, sp)
        c.translate(hx, hy); c.rotate(ang); c.translate(-hx, -hy)
        k = h * 0.28
        p = skia.Path()
        p.moveTo(x + k, y - h / 2); p.lineTo(x + w, y - h / 2); p.lineTo(x + w, y + h / 2); p.lineTo(x + k, y + h / 2)
        p.lineTo(x, y + h / 2 - k); p.lineTo(x, y - h / 2 + k); p.close()
        sh = skia.Path(p)
        sh.offset(22, 30)
        c.drawPath(sh, paint(INK, 0.55 * a, blur=10))
        c.drawPath(p, paint(self.rgb, a))
        c.drawPath(p, paint(shade(self.rgb, 0.55), a, stroke=7))
        c.drawCircle(hx, hy, h * 0.13, paint(mix(self.rgb, WHITE, 0.45), a))
        c.drawCircle(hx, hy, h * 0.13, paint(shade(self.rgb, 0.6), a, stroke=6))
        c.drawCircle(hx, hy, h * 0.06, paint(shade(BG, 1.4), a))
        tx0 = x + h * 0.55
        avail = x + w - tx0 - h * 0.12
        s = min(self.size, fit(res, self.text, avail, self.font, self.track))
        dtext(c, res, self.text, tx0 + avail / 2, y + cap_h(res, self.font, s) / 2, s, self.font,
              paint(self.ink_rgb, a), self.track, "center")
        c.restore()


class Stamp(It):
    """A rubber stamp: lettering inside a double-ruled border, in red ink with printing wear; slams in at t_in."""
    z = 74

    def __init__(self, text, x, y, size, t_in, rot=-8.0, rgb=RED, font="burst", track=0.04, sound="stamp"):
        super().__init__(t_in, None, None, True)
        self.text, self.x, self.y, self.size, self.rot, self.rgb = text, x, y, size, rot, rgb
        self.font, self.track, self.sound = font, track, sound

    def geom(self, res):
        w = tw(res, self.text, self.size, self.font, self.track)
        ch = cap_h(res, self.font, self.size)
        pad = self.size * 0.3
        return self.x - w / 2 - pad, self.y - ch / 2 - pad, self.x + w / 2 + pad, self.y + ch / 2 + pad, ch

    def box(self, res):
        return self.geom(res)[:4]

    def bounds(self, res):
        x0, y0, x1, y1, _ = self.geom(res)
        return skia.Rect.MakeLTRB(x0 - 700, y0 - 700, x1 + 700, y1 + 700)

    def cues(self):
        return [(self.sound, self.t_in, 0.3, {})]

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        a = self.fade(t)
        u = ramp(t, self.t_in, 0.12)
        sc = 1.5 - 0.5 * ease_out_cubic(u)
        a *= min(1.0, u * 1.6)
        x0, y0, x1, y1, ch = self.geom(res)
        c.save()
        c.translate(self.x, self.y); c.rotate(self.rot); c.scale(sc, sc); c.translate(-self.x, -self.y)
        r = skia.Rect.MakeLTRB(x0 - 60, y0 - 60, x1 + 60, y1 + 60)
        c.saveLayer(r, None)
        p = paint(self.rgb, 0.92 * a, stroke=self.size * 0.07)
        c.drawRRect(rrect(x0, y0, x1, y1, self.size * 0.12), p)
        c.drawRRect(rrect(x0 + self.size * 0.11, y0 + self.size * 0.11, x1 - self.size * 0.11, y1 - self.size * 0.11,
                          self.size * 0.06), paint(self.rgb, 0.92 * a, stroke=self.size * 0.025))
        dtext(c, res, self.text, self.x, self.y + ch / 2, self.size, self.font, paint(self.rgb, 0.94 * a), self.track,
              "center")
        wear(c, res, r, 0.85, hsh(int(self.x), 2))
        c.restore()
        c.restore()


class Arrow(It):
    """A comic block arrow along a polyline: black outline, coloured body, draws on from t_in over dur, the head
    lands at the end."""
    z = 48

    def __init__(self, pts, t_in, width=150, rgb=RED, dur=0.45, head=2.0, sound="whoosh"):
        super().__init__(t_in, None, None, True)
        self.pts, self.width, self.rgb, self.dur, self.head, self.sound = pts, width, rgb, dur, head, sound
        p = skia.Path()
        p.moveTo(*pts[0])
        for q in pts[1:]:
            p.lineTo(*q)
        self.path = p

    def bounds(self, res):
        xs = [q[0] for q in self.pts]; ys = [q[1] for q in self.pts]
        return skia.Rect.MakeLTRB(min(xs) - 600, min(ys) - 600, max(xs) + 600, max(ys) + 600)

    def cues(self):
        return [(self.sound, self.t_in, 0.12, {})] if self.sound else []

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        a = self.fade(t)
        u = ease_in_out(ramp(t, self.t_in, self.dur))
        pm = skia.PathMeasure(self.path, False)
        L = pm.getLength()
        hl = self.width * self.head * 0.9
        body = partial_path(self.path, max(0.0, u - hl / L * u))
        pos, tan = pm.getPosTan(L * u)
        hx, hy = pos.x(), pos.y()
        dx, dy = tan.x(), tan.y()
        nx, ny = -dy, dx
        hw = self.width * self.head / 2
        hp = skia.Path()
        hp.moveTo(hx + dx * hl * 0.15, hy + dy * hl * 0.15)
        hp.lineTo(hx - dx * hl + nx * hw, hy - dy * hl + ny * hw)
        hp.lineTo(hx - dx * hl - nx * hw, hy - dy * hl - ny * hw)
        hp.close()
        ow = 22
        bp = paint(INK, a, stroke=self.width + 2 * ow)
        bp.setStrokeCap(skia.Paint.kButt_Cap)
        sh = paint(INK, 0.9 * a, stroke=self.width + 2 * ow)
        sh.setStrokeCap(skia.Paint.kButt_Cap)
        c.save(); c.translate(30, 36)
        c.drawPath(body, sh)
        c.drawPath(hp, paint(INK, 0.9 * a))
        c.restore()
        c.drawPath(body, bp)
        c.drawPath(hp, paint(INK, a, stroke=ow * 2))
        fp = paint(self.rgb, a, stroke=self.width)
        fp.setStrokeCap(skia.Paint.kButt_Cap)
        c.drawPath(body, fp)
        c.drawPath(hp, paint(self.rgb, a))


class SquareGrid(It):
    """TRUE SCALE: cols x rows printed squares, one per character, printed row by row at t_in (light grey); at t_lit
    the `lit` squares (indices) go red one after another, each with a yellow ring."""
    z = 60

    def __init__(self, x0, y0, cols, rows, pitch, sq, t_in, lit, t_lit, step=0.045):
        super().__init__(t_in, None, None, True)
        self.x0, self.y0, self.cols, self.rows, self.pitch, self.sq = x0, y0, cols, rows, pitch, sq
        self.lit, self.t_lit, self.step = list(lit), t_lit, step
        self.rowpaths = []
        for r in range(rows):
            p = skia.Path()
            for k in range(cols):
                if r * cols + k in self.lit:
                    continue
                x, y = x0 + k * pitch, y0 + r * pitch
                p.addRect(skia.Rect.MakeLTRB(x, y, x + sq, y + sq))
            self.rowpaths.append(p)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 500, self.y0 - 500, self.x0 + self.cols * self.pitch + 500,
                                  self.y0 + self.rows * self.pitch + 500)

    def xy(self, i):
        r, k = divmod(i, self.cols)
        return self.x0 + k * self.pitch + self.sq / 2, self.y0 + r * self.pitch + self.sq / 2

    def cues(self):
        return [("ticks", self.t_in, 0.1, {}), ("pop", self.t_lit, 0.22, {})]

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        a = self.fade(t)
        u = 1.0 if self.t_in <= 0 else ramp(t, self.t_in, 0.4)
        nrow = int(math.ceil(self.rows * u))
        gp = paint((150, 150, 158), 0.8 * a)
        for r in range(nrow):
            c.drawPath(self.rowpaths[r], gp)
        for j, i in enumerate(self.lit):
            x, y = self.xy(i)
            r = i // self.cols
            tl = self.t_lit + self.step * j
            if t < tl:
                if r < nrow:
                    c.drawRect(skia.Rect.MakeLTRB(x - self.sq / 2, y - self.sq / 2, x + self.sq / 2, y + self.sq / 2), gp)
                continue
            v = ramp(t, tl, 0.2)
            sc = pop_scale(t, tl, 0.3, 0.3)
            c.drawCircle(x, y, self.pitch * 2.0 * sc, paint(INK, a * v, stroke=20))
            c.drawCircle(x, y, self.pitch * 2.0 * sc, paint(YEL, a * v, stroke=11))
            h = self.sq * 0.8 * sc
            c.drawRect(skia.Rect.MakeLTRB(x - h, y - h, x + h, y + h), paint(RED, a))
            c.drawRect(skia.Rect.MakeLTRB(x - h, y - h, x + h, y + h), paint(INK, a, stroke=5))


class DotField(It):
    """TRUE SCALE: one Ben-Day dot per $1 million, `per` to a row. The first n_red print in red at t_red (row by row
    over 0.3 s); the rest of the n dots print row by row from t0 to t1 in `rgb`."""
    z = 60

    def __init__(self, x0, y0, n, per, pitch, r, n_red, t_red, t0, t1, rgb=CYAN):
        super().__init__(min(t_red, t0), None, None, True)
        self.x0, self.y0, self.n, self.per, self.pitch, self.r = x0, y0, n, per, pitch, r
        self.n_red, self.t_red, self.t0, self.t1, self.rgb = n_red, t_red, t0, t1, rgb
        self.rows = (n + per - 1) // per
        self.red_rows, self.rest_rows = [], []
        for row in range(self.rows):
            pr, pb = skia.Path(), skia.Path()
            for k in range(per):
                i = row * per + k
                if i >= n:
                    break
                x, y = x0 + (k + 0.5) * pitch, y0 + (row + 0.5) * pitch
                (pr if i < n_red else pb).addCircle(x, y, r)
            self.red_rows.append(pr)
            self.rest_rows.append(pb)
        r1 = [row for row in range(self.rows) if (row + 1) * per > n_red]
        self.t_row = {row: t0 + (t1 - t0) * j / max(1, len(r1) - 1) for j, row in enumerate(r1)}

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 500, self.y0 - 500, self.x0 + self.per * self.pitch + 500,
                                  self.y0 + self.rows * self.pitch + 500)

    def cues(self):
        return [("ticks", self.t_red, 0.12, {}), ("ticks", self.t0, 0.14, {}), ("ticks", (self.t0 + self.t1) / 2, 0.12, {})]

    def height(self):
        return self.rows * self.pitch

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        a = self.fade(t)
        ur = ramp(t, self.t_red, 0.3)
        nred = int(math.ceil(self.rows * ur))
        rp = paint(RED, a)
        bp = paint(self.rgb, a)
        for row in range(self.rows):
            if row < nred and not self.red_rows[row].isEmpty():
                c.drawPath(self.red_rows[row], rp)
            tr = self.t_row.get(row)
            if tr is not None and t >= tr and not self.rest_rows[row].isEmpty():
                k = min(1.0, (t - tr) / 0.05)
                bp.setAlphaf(a * k)
                c.drawPath(self.rest_rows[row], bp)


class Lock(It):
    """A padlock (black outline, yellow body), pops in at t_in."""
    z = 72

    def __init__(self, x, y, s, t_in):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.s = x, y, s

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.s * 2, self.y - self.s * 2.5, self.x + self.s * 2, self.y + self.s * 2)

    def cues(self):
        return [("stamp", self.t_in, 0.25, {})]

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        a = self.fade(t) * min(1.0, (t - self.t_in) / 0.07)
        sc = pop_scale(t, self.t_in, 0.3, 0.4)
        s = self.s * sc
        x, y = self.x, self.y
        sh = skia.Path()
        sh.addArc(skia.Rect.MakeLTRB(x - s * 0.62, y - s * 1.55, x + s * 0.62, y - s * 0.3), 180, 180)
        sh.moveTo(x - s * 0.62, y - s * 0.92); sh.lineTo(x - s * 0.62, y - s * 0.2)
        sh.moveTo(x + s * 0.62, y - s * 0.92); sh.lineTo(x + s * 0.62, y - s * 0.2)
        c.drawPath(sh, paint(INK, a, stroke=s * 0.34))
        c.drawPath(sh, paint((200, 200, 206), a, stroke=s * 0.16))
        body = rrect(x - s, y - s * 0.35, x + s, y + s * 1.05, s * 0.18)
        c.drawRRect(rrect(x - s + s * 0.1, y - s * 0.25, x + s + s * 0.1, y + s * 1.15, s * 0.18), paint(INK, 0.9 * a))
        c.drawRRect(body, paint(YEL, a))
        c.drawRRect(body, paint(INK, a, stroke=s * 0.12))
        c.drawCircle(x, y + s * 0.25, s * 0.16, paint(INK, a))
        c.drawRect(skia.Rect.MakeLTRB(x - s * 0.06, y + s * 0.25, x + s * 0.06, y + s * 0.65), paint(INK, a))


class Ticket(It):
    """A cinema ticket stub: cream card, notched ends, a perforation, a red band (no text of its own)."""
    z = 40

    def __init__(self, x0, y0, w, h, t_in, rot=4.0):
        super().__init__(t_in, None, None, True)
        self.x0, self.y0, self.w, self.h, self.rot = x0, y0, w, h, rot

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 500, self.y0 - 500, self.x0 + self.w + 500, self.y0 + self.h + 500)

    def cues(self):
        return [("slide", self.t_in, 0.18, {})]

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        a = self.fade(t) * min(1.0, (t - self.t_in) / 0.08)
        u = ease_out_cubic(ramp(t, self.t_in, 0.3))
        x0, y0, w, h = self.x0, self.y0, self.w, self.h
        c.save()
        c.translate(x0 + w / 2 + 500 * (1 - u), y0 + h / 2); c.rotate(self.rot + 12 * (1 - u))
        c.translate(-(x0 + w / 2), -(y0 + h / 2))
        p = skia.Path()
        p.addRect(skia.Rect.MakeLTRB(x0, y0, x0 + w, y0 + h))
        for (nx, ny) in ((x0, y0 + h / 2), (x0 + w, y0 + h / 2)):
            n = skia.Path(); n.addCircle(nx, ny, h * 0.12)
            p = skia.Op(p, n, skia.PathOp.kDifference_PathOp) or p
        sh = skia.Path(p); sh.offset(26, 32)
        c.drawPath(sh, paint(INK, 0.6 * a, blur=12))
        c.drawPath(p, paint((246, 236, 212), a))
        c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True)
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x0 + w * 0.2, y0 + h), paint(RED, a))
        bendots(c, res, skia.Rect.MakeLTRB(x0, y0, x0 + w * 0.2, y0 + h), (150, 10, 20), 0.5 * a, tile=360.0)
        c.restore()
        dp = paint((150, 130, 100), 0.8 * a, stroke=8)
        dp.setPathEffect(skia.DashPathEffect.Make([22.0, 16.0], 0))
        c.drawLine(x0 + w * 0.2, y0 + 20, x0 + w * 0.2, y0 + h - 20, dp)
        c.drawPath(p, paint(INK, a, stroke=10))
        c.restore()


class Clip(It):
    """A steel paper clip (drawn wire), appears with its tag."""
    z = 47

    def __init__(self, x, y, s, t_in, rot=-12.0):
        super().__init__(t_in, None, None, False)
        self.x, self.y, self.s, self.rot = x, y, s, rot

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 500, self.y - 800, self.x + 500, self.y + 800)

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        a = self.fade(t) * min(1.0, (t - self.t_in) / 0.1)
        s = self.s
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        p = skia.Path()
        p.moveTo(0.18 * s, 0.9 * s); p.lineTo(0.18 * s, -0.55 * s)
        p.arcTo(skia.Rect.MakeLTRB(-0.3 * s, -0.95 * s, 0.18 * s, -0.47 * s), 0, -180, False)
        p.lineTo(-0.3 * s, 1.05 * s)
        p.arcTo(skia.Rect.MakeLTRB(-0.3 * s, 0.83 * s, 0.32 * s, 1.27 * s), 180, -180, False)
        p.lineTo(0.32 * s, -0.25 * s)
        c.drawPath(p, paint(INK, 0.5 * a, stroke=s * 0.1))
        c.drawPath(p, paint((190, 196, 206), a, stroke=s * 0.06))
        c.drawPath(p, paint(WHITE, 0.6 * a, stroke=s * 0.02))
        c.restore()


class Strike(It):
    """Red marker strokes drawn on: 'x' (two strokes) or 'line'."""
    z = 76

    def __init__(self, kind, x, y, w, h, t_in, width=46, dur=0.22, rgb=RED):
        super().__init__(t_in, None, None, True)
        self.kind, self.x, self.y, self.w, self.h, self.width, self.dur, self.rgb = kind, x, y, w, h, width, dur, rgb
        self.strokes = []
        p = skia.Path()
        p.moveTo(x - w / 2, y - h / 2); p.quadTo(x, y + h * 0.05, x + w / 2, y + h / 2)
        self.strokes.append(p)
        if kind == "x":
            q = skia.Path()
            q.moveTo(x + w / 2, y - h / 2); q.quadTo(x + w * 0.04, y, x - w / 2, y + h / 2)
            self.strokes.append(q)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w, self.y - self.h, self.x + self.w, self.y + self.h)

    def cues(self):
        return [("marker", self.t_in, 0.22, {})]

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        a = self.fade(t)
        for j, p in enumerate(self.strokes):
            u = ease_in_out(ramp(t, self.t_in + j * (self.dur + 0.04), self.dur))
            if u <= 0:
                continue
            pp = partial_path(p, u)
            c.drawPath(pp, paint(INK, 0.35 * a, stroke=self.width + 16))
            c.drawPath(pp, paint(self.rgb, 0.95 * a, stroke=self.width))


class Lamp(It):
    """The swing-arm lamp standing at the top left of the table: base, two arm sections with springs, a cone shade
    with its warm bulb glow."""
    z = -30

    def __init__(self, bx, by):
        super().__init__(-5.0, None, None, False)
        self.bx, self.by = bx, by

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.bx - 2600, self.by - 3200, self.bx + 3200, self.by + 1200)

    def draw(self, c, res, t):
        bx, by = self.bx, self.by
        add_glow(c, bx + 2300, by + 1300, 3400, LAMPW, 0.22, 0.8)
        c.drawCircle(bx + 60, by + 80, 560, paint((0, 0, 0), 0.6, blur=60))
        c.drawCircle(bx, by, 520, paint((40, 44, 40)))
        c.drawCircle(bx, by, 520, paint((90, 96, 90), 0.8, stroke=18))
        c.drawCircle(bx, by, 180, paint((70, 74, 70)))
        j1 = (bx + 700, by - 1900)
        j2 = (bx + 2100, by - 1200)
        for (p0, p1) in (((bx, by), j1), (j1, j2)):
            c.drawLine(p0[0] + 40, p0[1] + 60, p1[0] + 40, p1[1] + 60, paint((0, 0, 0), 0.5, stroke=110, blur=30))
            c.drawLine(p0[0], p0[1], p1[0], p1[1], paint((120, 126, 120), 1.0, stroke=70))
            c.drawLine(p0[0], p0[1], p1[0], p1[1], paint((200, 206, 200), 0.5, stroke=18))
            mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
            dx, dy = p1[0] - p0[0], p1[1] - p0[1]
            L = math.hypot(dx, dy)
            nx, ny = -dy / L * 90, dx / L * 90
            sp = paint((170, 170, 160), 0.9, stroke=12)
            for k in range(14):
                f0 = 0.3 + 0.025 * k
                x_, y_ = p0[0] + dx * f0 + nx, p0[1] + dy * f0 + ny
                c.drawCircle(x_, y_, 26, sp)
            _ = mx, my
        for (jx, jy) in (j1, j2):
            c.drawCircle(jx, jy, 90, paint((60, 64, 60)))
            c.drawCircle(jx, jy, 40, paint((180, 186, 180)))
        hx, hy = j2
        c.save(); c.translate(hx, hy); c.rotate(28)
        shade_p = skia.Path()
        shade_p.moveTo(-180, -60); shade_p.lineTo(180, -60); shade_p.lineTo(560, 900); shade_p.lineTo(-560, 900)
        shade_p.close()
        sh = skia.Path(shade_p); sh.offset(60, 80)
        c.drawPath(sh, paint((0, 0, 0), 0.55, blur=40))
        c.drawPath(shade_p, lin(-560, 0, 560, 0, [(28, 52, 40), (60, 96, 74), (22, 40, 30)]))
        c.drawOval(skia.Rect.MakeLTRB(-560, 820, 560, 980), paint(LAMPW, 0.95))
        c.drawOval(skia.Rect.MakeLTRB(-560, 820, 560, 980), paint(LAMPW, 0.7, blur=60))
        c.restore()


class InkPot(It):
    """A squat India-ink bottle (black glass, a bright rim of lamp light, a dark cap), a nib pen beside it."""
    z = -30

    def __init__(self, x, y, s=1.0):
        super().__init__(-5.0, None, None, False)
        self.x, self.y, self.s = x, y, s

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 1400 * self.s, self.y - 1400 * self.s, self.x + 1400 * self.s,
                                  self.y + 1400 * self.s)

    def draw(self, c, res, t):
        x, y, s = self.x, self.y, self.s
        c.drawCircle(x + 90 * s, y + 120 * s, 560 * s, paint((0, 0, 0), 0.6, blur=60 * s))
        c.drawCircle(x, y, 520 * s, rad(x - 160 * s, y - 180 * s, 600 * s, [(60, 62, 70), (16, 16, 20), (8, 8, 10)]))
        c.drawCircle(x, y, 520 * s, paint((140, 120, 100), 0.5, stroke=14 * s))
        c.drawCircle(x, y, 250 * s, paint((26, 24, 22)))
        c.drawCircle(x, y, 250 * s, paint((90, 80, 70), 0.6, stroke=10 * s))
        c.drawCircle(x - 220 * s, y - 230 * s, 70 * s, paint(WHITE, 0.25, blur=20 * s))
        c.drawLine(x + 500 * s, y + 380 * s, x + 1250 * s, y - 380 * s, paint((0, 0, 0), 0.5, stroke=60 * s, blur=14 * s))
        c.drawLine(x + 470 * s, y + 350 * s, x + 1220 * s, y - 410 * s, paint((120, 40, 30), 1.0, stroke=50 * s))
        c.drawLine(x + 470 * s, y + 350 * s, x + 560 * s, y + 260 * s, paint((180, 184, 190), 1.0, stroke=40 * s))


class Brushes(It):
    """A jar of brushes and blue pencils seen from above."""
    z = -30

    def __init__(self, x, y):
        super().__init__(-5.0, None, None, False)
        self.x, self.y = x, y

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 1500, self.y - 1500, self.x + 1500, self.y + 1500)

    def draw(self, c, res, t):
        x, y = self.x, self.y
        c.drawCircle(x + 80, y + 110, 640, paint((0, 0, 0), 0.6, blur=60))
        c.drawCircle(x, y, 600, paint((70, 64, 58)))
        c.drawCircle(x, y, 600, paint((150, 140, 120), 0.6, stroke=20))
        c.drawCircle(x, y, 520, paint((30, 26, 24)))
        for k in range(11):
            a = 2 * math.pi * k / 11 + 0.3
            r = 180 + 200 * hsh(k, 4)
            px, py = x + math.cos(a) * r * 0.6, y + math.sin(a) * r * 0.6
            ex, ey = px + math.cos(a) * 900, py + math.sin(a) * 900
            rgb = (40, 110, 190) if k % 3 == 0 else (150, 30, 30) if k % 3 == 1 else (200, 170, 90)
            c.drawLine(px + 40, py + 50, ex + 40, ey + 50, paint((0, 0, 0), 0.45, stroke=60, blur=12))
            c.drawLine(px, py, ex, ey, paint(rgb, 1.0, stroke=48))
            c.drawLine(px, py, px + math.cos(a) * 120, py + math.sin(a) * 120, paint((20, 18, 16), 1.0, stroke=56))


class Rule(It):
    """A steel rule lying on the table (inch marks, no numbers)."""
    z = -30

    def __init__(self, x, y, length, rot):
        super().__init__(-5.0, None, None, False)
        self.x, self.y, self.length, self.rot = x, y, length, rot

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.length, self.y - self.length, self.x + self.length, self.y + self.length)

    def draw(self, c, res, t):
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        L = self.length
        c.drawRect(skia.Rect.MakeLTRB(-L / 2 + 40, -150 + 60, L / 2 + 40, 150 + 60), paint((0, 0, 0), 0.55, blur=40))
        c.drawRect(skia.Rect.MakeLTRB(-L / 2, -150, L / 2, 150), lin(0, -150, 0, 150, [(170, 176, 184), (220, 226, 232),
                                                                                       (130, 136, 144)]))
        k = 0
        x = -L / 2 + 60
        while x < L / 2 - 40:
            h = 110 if k % 8 == 0 else 70 if k % 4 == 0 else 40
            c.drawLine(x, -150, x, -150 + h, paint((40, 44, 50), 0.9, stroke=8))
            x += 38
            k += 1
        c.restore()


class Band(Item):
    """Bottom (top=False): from y down, the table again (world-anchored), darkened, so the captions and the fixed
    lines sit on the dark table and nothing of the story shows through. Top (top=True): a dark fade (player icons)."""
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
        c.save(); c.clipRect(r); c.setMatrix(m)
        pp = skia.Paint(AntiAlias=True)
        pp.setAlphaf(0.6)
        tile_rect(c, tex(res, "table", 1024), res.view, BOARD.TABLE_W, 0, 0, pp)
        c.restore()
        if not self.top:
            c.drawRect(r, lin(0, y0, 0, H, [(0, 0, 0, 80), (0, 0, 0, 60), (0, 0, 0, 170)], [0.0, 0.3, 1.0]))
        else:
            c.drawRect(r, paint((0, 0, 0), 0.5))
        mk = lin(0, y0, 0, y1, [(0, 0, 0, 0), (0, 0, 0, 255)])
        mk.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(skia.Rect.MakeLTRB(0, min(y0, y1), W, max(y0, y1)), mk)
        c.restore()
        c.restore()


class Disclaimer(Item):
    """The fixed lines just under the scene, all film long."""
    z = 97

    def __init__(self, lines, frac_y=0.684, size_frac=0.0135, gap=0.022):
        super().__init__(-5.0, None, None, False)
        self.lines, self.fy, self.fs, self.gap = lines, frac_y, size_frac, gap

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, H = size.width(), size.height()
        c.save(); c.resetMatrix()
        fs = min([H * self.fs] + [fit(res, s, 0.78 * W, "noteb", 0.02) for s in self.lines])
        for i, s in enumerate(self.lines):
            x, y = 0.465 * W, H * (self.fy + i * self.gap)
            dtext(c, res, s, x, y, fs, "noteb", paint((0, 0, 0), 0.85, blur=fs * 0.25), 0.02, "center")
            dtext(c, res, s, x, y, fs, "noteb", paint((232, 226, 214), 0.94), 0.02, "center")
        c.restore()


# ------------------------------------------------------------------ build
def build_film(doc):
    global LOOP
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    # the delivered video has round(dur * fps) - 3 frames (the AAC mux's -shortest drops the last three)
    LOOP = (round(dur * 30) - 3) / 30
    BOARD.make()
    look = dict(board="table.png", bg=BG, grade=(1.02, 1.0, 0.97), grain=0.016, glow=0.06, vignette=0.45, curve=0.12,
                dim=DIM)
    film = Film(dur, fps=30, look=look)
    kit.use_look("night")
    film.fade_in, film.fade_out = 0.0, 0.0                       # the last frame IS the first frame
    film.room_tone = [[0, dur]]
    add = film.add
    film._frames = []
    film._labels = []
    res = doc.res()

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.24, zmax=1.6, radius=None, anchor="center"):
        """Camera key that frames the world box x0..x1, y0..y1 between LEFT_F..RIGHT_F and TOP_F..BOT_F (anchor 'top' /
        'bottom': when the box is width-limited its top edge sits at TOP_F / its bottom edge at BOT_F)."""
        zw, zh = (RIGHT_F - LEFT_F) * FW / (x1 - x0), (BOT_F - TOP_F) * FH / (y1 - y0)
        z = min(zmax, zw, zh) * k
        film._frames.append((round(t, 2), round(zw, 3), round(zh, 3)))
        cx = (x0 + x1) / 2 + (0.5 - (LEFT_F + RIGHT_F) / 2) * FW / z
        cy = (y0 + y1) / 2 + (0.5 - (TOP_F + BOT_F) / 2) * FH / z
        if anchor == "top":
            cy = y0 + (0.5 - TOP_F) * FH / z
        elif anchor == "bottom":
            cy = y1 - (BOT_F - 0.5) * FH / z
        film.cam(t, cx, cy, z, rot)
        lx, ly = light or ((x0 + x1) / 2, (y0 + y1) / 2)
        film.focus(t, lx, ly, radius or 0.66 * FH / z, strength)
        return z

    def lab(*a, **kw):
        it = add(Label(*a, **kw))
        film._labels.append(it)
        return it

    def cap(*a, **kw):
        it = add(CapBox(*a, **kw))
        film._labels.append(it)
        return it

    hold0 = math.ceil((dur - 0.6) * 30) / 30                     # the last 0.6 s hold the frame-0 key

    # ------------------------------------------------------------ word times
    t1_four, t1_price, t1_two = W(1, "Four"), W(1, "price"), W(1, "two")
    t2_rewind, t2_nineteen, t2_debt, t2_buying, t2_cards, t2_makers = (W(2, "Rewind"), W(2, "nineteen"), W(2, "debt"),
                                                                       W(2, "buying"), W(2, "trading"), W(2, "makers"))
    t2_marvel, t2_piled = W(2, "Marvel"), W(2, "piled")
    t3_sales, t3_slumped, t3_nineteen, t3_filed, t3_bank = (W(3, "sales"), W(3, "slumped"), W(3, "nineteen"),
                                                            W(3, "filed"), W(3, "bankruptcy"))
    t4_heroes, t4_rented, t4_other, t4_studios, t4_small, t4_cut = (W(4, "heroes"), W(4, "rented"), W(4, "other"),
                                                                    W(4, "studios"), W(4, "small"), W(4, "cut"))
    t5_two, t5_lined, t5_hundred, t5_loan, t5_own, t5_films = (W(5, "two"), W(5, "lined"), W(5, "five", 1),
                                                               W(5, "loan"), W(5, "own"), W(5, "films"))
    t6_coll, t6_rights, t6_ten, t6_chars = W(6, "collateral"), W(6, "rights"), W(6, "ten"), W(6, "characters")
    t7_flopped, t7_lenders, t7_take, t7_not, t7_company = (W(7, "flopped"), W(7, "lenders"), W(7, "take"), W(7, "not"),
                                                           W(7, "company"))
    t8_iron, t8_added, t8_later, t8_theaters, t8_two = (W(8, "Iron"), W(8, "added"), W(8, "later"), W(8, "theaters"),
                                                        W(8, "two"))
    t9_next, t9_disney, t9_buy, t9_marvel, t9_five, t9_chars = (W(9, "next"), W(9, "Disney"), W(9, "buy"),
                                                                W(9, "Marvel"), W(9, "five"), W(9, "characters"))
    t10_lesson, t10_own, t10_asset, t10_rent, t10_cheap = (W(10, "Lesson"), W(10, "own"), W(10, "asset"),
                                                           W(10, "rent"), W(10, "cheap"))
    t11_bank, t11_worth = W(11, "bankrupt"), W(11, "worth")
    t_wide = L(11) + 0.05

    # ============================================================ the world
    table = Table()
    film.items[film.items.index(film.board)] = table
    film.board = table
    for cx in (XL, XR):
        for y0 in (R0, R1, R2):
            add(ArtBoard(cx, y0, rot=0.0))
    add(Lamp(-5600, -1500))
    add(InkPot(5150, -900, 1.0))
    add(Brushes(5300, R1 + 2400))
    add(Rule(-5150, R1 + 3800, 6200, 82))
    add(InkPot(-5250, R2 + 1800, 0.8))

    def box(cx, y0, y1, pad=90):
        return (cx - HPW - pad, y0 - pad, cx + HPW + pad, y1 + pad)

    def note(text, x, y, t_in=-5.0, size=180, align="center", style="grey", font="noteb", max_w=2 * LX - 120, **kw):
        return lab(text, x, y, size, font, style, t_in=t_in, align=align, track=0.03, max_w=max_w, anim="fade", **kw)

    # ============================================================ A: the hook (frame 0, lines 1, 11)
    xa, ya = XL, R0
    pa = (xa - LX, ya + M, xa + LX, ya + PH - M)
    add(Panel(*pa, fill=(252, 250, 244), dots=(CYAN, 0.55, (0.5, 0.35, 0.5, 1.0))))
    bcx, bcy = xa, ya + 3020
    add(SpeedLines(bcx, bcy, pa, n=70, r0=1500, seed=3))
    qa = cap(["DID MARVEL", "GO BANKRUPT?"], xa, ya + 400, 600, font="burst", rot=-1.4, anchor="tc", max_w=2 * LX - 140)
    add(Burst(bcx, bcy, 1520, 1180, n=18, depth=0.24, fill=YEL, ew=28, seed=5, dots=(RED, 0.35), pulse=(t1_four - 0.02,)))
    s4 = 1450.0
    lab(F.DEAL_NUM_TXT, bcx, bcy + 330, s4, "burst", "fx", rgb=RED, track=0.0, stroke=0.06, shadow=0.045, pulse=(t1_four - 0.02,))
    lab(F.DEAL_UNIT_TXT, bcx, bcy + 830, 500, "burst", "fx", rgb=WHITE, track=0.03, stroke=0.09, shadow=0.06,
        pulse=(t1_four + 0.12,))
    wa = add(CapBox(["WHAT DISNEY AGREED TO PAY"], xa, ya + 4380, 250, font="letter", rot=0.8, anchor="tc",
                    fill=WHITE, track=0.0, max_w=2 * LX - 200))
    film._labels.append(wa)
    note(F.SRC_A_TXT, xa, ya + 4930, size=175, style="ink")

    # ============================================================ B: the 1990s, bankrupt (lines 2, 3)
    xb, yb = XL, R1
    split_b = yb + 2560
    b1 = (xb - LX, yb + M, xb + LX, split_b - GUT / 2)
    b2 = (xb - LX, split_b + GUT / 2, xb + LX, yb + PH - M)
    add(Panel(*b1, t_in=L(2) - 0.3, fill=(253, 246, 250), dots=(MAG, 0.4, (0.5, 0.3, 0.5, 1.0))))
    add(Panel(*b2, t_in=L(3) - 0.35, fill=(252, 250, 244), dots=(CYAN, 0.35, (0.0, 0.0, 1.0, 1.0))))
    cap([F.DECADE_TXT], xb - LX - 60, yb + M - 70, 360, t_in=t2_nineteen - 0.05, rot=-2.0)
    add(CardFan(xb - 760, yb + 1720, 5, 520, 740, CYAN, t2_marvel - 0.05, spread=9.0, seed=1, from_dx=-900, from_dy=300,
                base_rot=-4))
    add(CardFan(xb + 760, yb + 1720, 5, 520, 740, MAG, t2_piled - 0.02, spread=9.0, seed=2, from_dx=900, from_dy=300,
                base_rot=5))
    for i, (name, bought, tt, sx) in enumerate(((F.CARD_MAKERS[0], F.BOUGHT_TXT[0], t2_buying, -1),
                                                (F.CARD_MAKERS[1], F.BOUGHT_TXT[1], t2_cards, 1))):
        x = xb + sx * 760
        lab(name, x, yb + 2050, 270, "burst", "fx", rgb=WHITE, t_in=tt + 0.15, track=0.04, stroke=0.1, shadow=0.07)
        note(bought, x, yb + 2290, t_in=tt + 0.25, size=175, style="ink", max_w=1300)
    add(Stamp("DEBT", xb + 820, yb + 560, 400, t2_debt - 0.03, rot=-8))
    # B2: the slump, then bankrupt
    lab("COMIC SALES", xb - LX + 150, yb + 2920, 210, "letter", "ink", t_in=t3_sales - 0.05, align="left", anim="fade")
    lab("CARD SALES", xb - LX + 150, yb + 3190, 210, "letter", "ink", t_in=t3_sales + 0.1, align="left", anim="fade")
    add(Arrow([(xb - 1250, yb + 3380), (xb - 700, yb + 3650), (xb - 860, yb + 3780), (xb - 250, yb + 4120)],
              t3_slumped - 0.1, width=130, rgb=RED, dur=0.42))
    add(Burst(xb + 600, yb + 3640, 920, 620, t_in=t3_bank - 0.06, n=15, depth=0.3, fill=RED, ew=24, seed=9,
              dots=((140, 0, 20), 0.4), sound="boom"))
    lab("BANKRUPT", xb + 600, yb + 3750, 330, "burst", "fx", rgb=WHITE, t_in=t3_bank - 0.03, track=0.03, stroke=0.1,
        shadow=0.07, max_w=1500)
    cap([F.CHAPTER_TXT, F.BANKRUPT_TXT], xb + 60, yb + 4300, 280, t_in=t3_nineteen - 0.04, rot=1.5, anchor="tl",
        align="left", lead=1.18)
    note(F.SRC_B_TXT, xb - LX + 90, yb + PH - M - 90, t_in=t3_bank + 0.2, size=160,
         align="left", max_w=1450)

    # ============================================================ C: rented out, the loan (lines 4, 5)
    xc, yc = XL, R2
    split_c = yc + 2450
    c1 = (xc - LX, yc + M, xc + LX, split_c - GUT / 2)
    c2 = (xc - LX, split_c + GUT / 2, xc + LX, yc + PH - M)
    add(Panel(*c1, t_in=L(4) - 0.35, fill=(253, 251, 238), dots=(YEL, 0.75, (0.5, 0.0, 0.5, 1.0))))
    add(Panel(*c2, t_in=L(5) - 0.35, fill=(252, 249, 244), dots=(RED, 0.35, (1.0, 0.0, 0.0, 1.0))))
    cap(["LICENSED OUT"], xc - LX - 60, yc + M - 70, 360, t_in=t4_heroes - 0.05, rot=-2.0)
    # two rails, five studio tags
    rail1, rail2 = yc + 760, yc + 1400
    add(Rail(xc - LX + 120, xc + LX - 120, rail1, t4_rented - 0.25))
    add(Rail(xc - LX + 120, xc + LX - 120, rail2, t4_rented - 0.15))
    tags_x = [xc - 1430, xc - 470, xc + 490, xc - 1320, xc + 40]
    tags_w = [880, 880, 880, 1260, 1260]
    tags_y = [rail1 + 360, rail1 + 360, rail1 + 360, rail2 + 360, rail2 + 360]
    tag_t = [t4_rented, t4_rented + 0.16, t4_other, t4_studios - 0.05, t4_studios + 0.12]
    for i, name in enumerate(F.STUDIOS):
        add(Tag(name, tags_x[i], tags_y[i], tags_w[i], 330, tag_t[i], 210, rot=-3 + 2.5 * hsh(i, 6), seed=i,
                str_len=360.0))
    lab("THE STUDIO MAKES THE FILM.", xc, yc + 2110, 200, "letter", "ink", t_in=t4_small - 0.25, anim="fade",
        max_w=2 * LX - 200)
    lab("MARVEL GETS A FEE.", xc, yc + 2330, 200, "letter", "red", t_in=t4_cut - 0.1, anim="fade", max_w=2 * LX - 200)
    # C2: 2005, $525 million
    cap([F.LOAN_YEAR_TXT], xc - LX - 60, split_c + GUT / 2 - 70, 400, t_in=t5_two - 0.05, rot=-2.0)
    lab(F.LOAN_NUM_TXT, xc + 80, yc + 3800, 1050, "burst", "fx", rgb=RED, t_in=t5_lined - 0.05, t_land=t5_hundred - 0.04,
        ph="$???", ph_rgb=(200, 196, 190), track=0.0, stroke=0.06, shadow=0.05, sound="boom", anim="pop")
    lab(F.LOAN_UNIT_TXT, xc + 80, yc + 4230, 380, "burst", "fx", rgb=WHITE, t_in=t5_hundred + 0.1, track=0.04, stroke=0.1,
        shadow=0.07)
    lab("LOAN FACILITY  \u00b7  NON-RECOURSE", xc, yc + 4560, 200, "letter", "ink", t_in=t5_loan - 0.05, anim="fade",
        max_w=2 * LX - 200)
    note("ARRANGED BY " + F.LOAN_ARRANGER + "  \u00b7  FOR MARVEL'S OWN FILM SLATE", xc, yc + 4800, t_in=t5_own - 0.2,
         size=165, style="ink")
    note(F.SRC_C_TXT, xc, yc + 4985, t_in=t5_films, size=150)

    # ============================================================ D: the collateral, true scale (lines 6, 7)
    xd, yd = XR, R2
    split_d = yd + 3400
    d1 = (xd - LX, yd + M, xd + LX, split_d - GUT / 2)
    d2 = (xd - LX, split_d + GUT / 2, xd + LX, yd + PH - M)
    add(Panel(*d1, t_in=L(6) - 0.45, fill=(252, 251, 247)))
    add(Panel(*d2, t_in=L(7) - 0.35, fill=(250, 250, 252), dots=(CYAN, 0.3, (0.0, 1.0, 1.0, 0.0))))
    cap(["WHAT MARVEL PLEDGED"], xd - LX - 60, yd + M - 70, 300, t_in=t6_coll - 0.05, rot=-2.0)
    pitch, sq = 23.0, 17.0
    gx0, gy0 = xd - F.SQ_PER_ROW * pitch / 2, yd + 860
    lit_idx = [int(F.SQ_PER_ROW * (2 + 3.7 * j) + 9 + (j * 47) % 105) for j in range(F.PLEDGED)]
    assert len(set(lit_idx)) == F.PLEDGED and max(lit_idx) < F.CHAR_SQUARES
    grid = add(SquareGrid(gx0, gy0, F.SQ_PER_ROW, F.CHAR_SQUARES // F.SQ_PER_ROW, pitch, sq, L(6) - 0.3, lit_idx,
                          t6_ten - 0.05, step=0.04))
    note(F.SQ_KEY_TXT + "  \u00b7  " + F.LIB_TXT, xd, yd + 790, t_in=L(6) - 0.2,
         size=165, style="ink")
    gb = gy0 + (F.CHAR_SQUARES // F.SQ_PER_ROW) * pitch
    lab(F.PLEDGED_TXT, xd - LX + 130, gb + 580, 520, "burst", "fx", rgb=RED, t_in=t6_ten - 0.04, align="left", track=0.0,
        stroke=0.07, shadow=0.05, sound="impact")
    lab("FILM RIGHTS", xd - LX + 130 + 520, gb + 340, 220, "letter", "ink", t_in=t6_rights, align="left", anim="fade")
    lab("PLEDGED", xd - LX + 130 + 520, gb + 570, 220, "letter", "ink", t_in=t6_ten + 0.1, align="left", anim="fade")
    names = F.TEN
    for j, nm in enumerate(names):
        cxn = xd - 1380 + (j // 5) * 1460
        cyn = gb + 790 + (j % 5) * 165
        note(nm, cxn, cyn, t_in=t6_ten + 0.15 + 0.04 * j, size=150, align="left", style="ink", font="notex", max_w=1400)
    assert gb + 790 + 4 * 165 + 60 < split_d - GUT / 2 - 40, (gb, split_d)
    # D2: non-recourse
    cap(["NON-RECOURSE"], xd - LX - 60, split_d + GUT / 2 - 70, 270, t_in=t7_flopped - 0.1, rot=-2.0)
    bl = (xd - LX + 110, split_d + 480, xd - 90, yd + PH - M - 110)
    br = (xd + 90, split_d + 480, xd + LX - 110, yd + PH - M - 110)
    bx_l = add(Box2(*bl, t7_lenders - 0.15, title="LENDERS' CLAIM", title_rgb=INK))
    bx_r = add(Box2(*br, t7_take + 0.15, title="OUT OF REACH", title_rgb=INK))
    film._labels.extend([bx_l, bx_r])
    add(Token((bl[0] + bl[2]) / 2, bl[1] + 590, t7_take - 0.05, from_dx=-600, from_dy=-1900))
    lab(F.PLEDGED_TXT + " FILM RIGHTS", (bl[0] + bl[2]) / 2, bl[3] - 110, 180, "burst", "ink", t_in=t7_take + 0.05, track=0.03,
        max_w=bl[2] - bl[0] - 120)
    lab("THE REST", (br[0] + br[2]) / 2, br[1] + 480, 190, "burst", "ink", t_in=t7_not - 0.25, track=0.03,
        max_w=br[2] - br[0] - 120, anim="fade")
    lab("OF MARVEL", (br[0] + br[2]) / 2, br[1] + 690, 190, "burst", "ink", t_in=t7_not - 0.2, track=0.03,
        max_w=br[2] - br[0] - 120, anim="fade")
    add(Lock((br[0] + br[2]) / 2, br[3] - 150, 115, t7_not - 0.03))

    # ============================================================ E: Iron Man, Disney, true scale (lines 8, 9)
    xe, ye = XR, R1
    split_e = ye + 1980
    e1 = (xe - LX, ye + M, xe + LX, split_e - GUT / 2)
    e2 = (xe - LX, split_e + GUT / 2, xe + LX, ye + PH - M)
    add(Panel(*e1, t_in=L(8) - 0.4, fill=(253, 250, 240), dots=(YEL, 0.6, (0.0, 0.5, 1.0, 0.5))))
    add(Panel(*e2, t_in=t8_added - 0.35, fill=(252, 251, 248)))
    add(Tag("+ IRON MAN", xe - LX + 140, ye + 760, 1450, 440, t8_iron - 0.06, 225, rot=-4, string=False,
            rgb=(240, 214, 150)))
    add(Clip(xe - LX + 140 + 1470, ye + 520, 240, t8_iron - 0.02, rot=10.0))
    note(F.IRONMAN_ADDED_TXT + " (WITH THE HULK)", xe - LX + 140, ye + 1240, t_in=t8_added, size=165, align="left",
         style="ink", max_w=1450)
    note("NOT ONE OF THE FIRST TEN", xe - LX + 140, ye + 1450, t_in=t8_later, size=165, align="left", style="red",
         max_w=1450)
    tk = (xe + 260, ye + 420, 1000, 1100)
    add(Ticket(*tk, t8_theaters - 0.1, rot=5.0))
    lab("IN THEATERS", tk[0] + tk[2] * 0.59, tk[1] + 470, 185, "burst", "ink", t_in=t8_theaters, track=0.03,
        max_w=tk[2] * 0.6, rot=5.0, anim="fade")
    lab(F.IRONMAN_TXT, tk[0] + tk[2] * 0.6, tk[1] + 800, 230, "burst", "red", t_in=t8_two - 0.04, track=0.02,
        max_w=tk[2] * 0.62, rot=5.0, sound="impact")
    note(F.SRC_E_TXT, xe, split_e - GUT / 2 - 110, t_in=t8_two + 0.2, size=150)
    # E2: Disney, 1 dot = $1 million
    cap([F.DEAL_DATE_TXT], xe - LX - 60, split_e + GUT / 2 - 70, 330, t_in=t9_next - 0.05, rot=-2.0)
    lab("DISNEY + MARVEL", xe, split_e + 720, 360, "burst", "fx", rgb=YEL, t_in=t9_disney - 0.04, track=0.03,
        stroke=0.09, shadow=0.06, max_w=2 * LX - 200)
    lab(F.CHARS_TXT + " CHARACTERS", xe, split_e + 1000, 220, "letter", "ink", t_in=t9_five - 0.04, anim="pop",
        max_w=2 * LX - 200, sound="impact")
    dpitch = 28.0
    dx0 = xe - F.DOTS_PER_ROW * dpitch / 2
    dy0 = split_e + 1290
    note(F.DOT_KEY_TXT + "  \u00b7  " + F.LOAN_KEY_TXT, xe, dy0 - 50, t_in=t8_added - 0.1, size=165, style="ink")
    df = add(DotField(dx0, dy0, F.DEAL_DOTS, F.DOTS_PER_ROW, dpitch, dpitch * 0.36, F.LOAN_DOTS, t8_added,
                      t9_disney + 0.05, t9_chars + 0.1, rgb=CYAN))
    dy1 = dy0 + df.height()
    lab(F.DEAL_DOTS_TXT + " = " + F.DEAL_APPROX_TXT, xe, dy1 + 290, 240, "burst", "ink", t_in=t9_chars + 0.15,
        track=0.03, max_w=2 * LX - 200, sound="impact")
    lab(F.RATIO_TXT, xe, dy1 + 520, 190, "letter", "red", t_in=t9_chars + 0.35, anim="fade", max_w=2 * LX - 200)
    assert dy1 + 560 < ye + PH - M - 40, (dy1, ye + PH - M)

    # ============================================================ F: the lesson (line 10)
    xf, yf = XR, R0
    pf = (xf - LX, yf + M, xf + LX, yf + PH - M)
    add(Panel(*pf, t_in=L(10) - 0.45, fill=(252, 250, 244), dots=(MAG, 0.3, (0.5, 0.0, 0.5, 1.0))))
    cap(["THE LESSON"], xf - LX - 60, yf + M - 70, 400, t_in=t10_lesson - 0.05, rot=-2.0)
    lab("WHAT EARNS YOU MONEY:", xf, yf + 1100, 240, "letter", "ink", t_in=t10_lesson + 0.2, anim="fade",
        max_w=2 * LX - 200)
    add(Burst(xf, yf + 2050, 1350, 760, t_in=t10_own - 0.06, n=16, depth=0.22, fill=YEL, ew=26, seed=12,
              dots=(RED, 0.25), sound="boom"))
    lab("OWN IT", xf, yf + 2290, 660, "burst", "fx", rgb=WHITE, t_in=t10_own - 0.03, track=0.03, stroke=0.09,
        shadow=0.06, max_w=2000)
    add(Tag("FOR RENT, CHEAP", xf - 1220, yf + 3500, 2440, 640, t10_rent - 0.1, 300, rot=-3, string=True, seed=3))
    add(Strike("x", xf, yf + 3500, 2300, 620, t10_cheap - 0.08, width=60, dur=0.2))
    note("EDUCATION, NOT FINANCIAL ADVICE", xf, yf + 4500, t_in=t10_asset, size=190, style="ink")

    # ============================================================ camera
    def beat(t0, t1, bx, anchor="center", light=None, rot0=0.0, rot1=None, k1=1.012, strength=0.2, radius=None,
             light1=None):
        """Arrive on box bx at t0, then HOLD the same camera point to t1 while the zoom drifts by k1 (keys with the
        same x, y stop the monotone spline dead, so the camera rests instead of drifting on to the next move)."""
        z = frame(t0, *bx, rot=rot0, light=light, strength=strength, radius=radius, anchor=anchor)
        k = [kk for kk in film.cam_keys if kk[0] == t0][-1]
        film.cam(t1, k[1], k[2], z * k1, rot0 if rot1 is None else rot1)
        lx, ly = light1 or light or ((bx[0] + bx[2]) / 2, (bx[1] + bx[3]) / 2)
        film.focus(t1, lx, ly, radius or 0.66 * FH / z, strength)
        return z

    a_box = box(XL, R0, R0 + PH)
    wide = (XL - HPW - 2600, -3600, XR + HPW + 2600, R2 + PH + 900)
    z0 = beat(0.0, E(1) - 0.05, a_box, rot0=-0.15, rot1=-0.08, k1=1.02, strength=0.14, light=(XL, R0 + 2600))
    beat(L(2) + 0.3, E(2) + 0.02, box(XL, R1, R1 + 2560), "top", (XL, R1 + 1400), 0.1, 0.06)
    beat(L(3) + 0.3, E(3) + 0.05, box(XL, R1, R1 + PH), "center", (XL, R1 + 3800), 0.05, 0.02, strength=0.22,
         radius=0.5 * FH / 0.7)
    beat(L(4) + 0.32, E(4) + 0.02, box(XL, R2, R2 + 2450), "top", (XL, R2 + 1400), -0.1, -0.06)
    beat(L(5) + 0.3, E(5) + 0.05, box(XL, R2, R2 + PH), "center", (XL, R2 + 3800), -0.05, -0.02, strength=0.22,
         radius=0.5 * FH / 0.7)
    beat(L(6) + 0.35, E(6) + 0.02, box(XR, R2, R2 + 3400), "top", (XR, R2 + 1700), 0.1, 0.06)
    beat(L(7) + 0.3, E(7) + 0.05, box(XR, R2, R2 + PH), "center", (XR, R2 + 4300), 0.05, 0.02, strength=0.22,
         radius=0.5 * FH / 0.7)
    beat(L(8) + 0.35, E(8) + 0.02, box(XR, R1, R1 + 1980), "top", (XR, R1 + 1100), -0.1, -0.06)
    beat(L(9) + 0.3, E(9) + 0.25, box(XR, R1, R1 + PH), "center", (XR, R1 + 3600), -0.05, -0.02, strength=0.22,
         radius=0.5 * FH / 0.7)
    beat(L(10) + 0.5, E(10) + 0.05, box(XR, R0, R0 + PH), "center", (XR, R0 + 2500), 0.1, 0.05, k1=1.02)
    beat(t_wide + 0.55, t_wide + 1.0, wide, "center", (0, R1 + 2000), -0.08, -0.1, k1=1.02, strength=0.08,
         radius=0.8 * FH / 0.2)
    t_A = hold0 - 0.06
    frame(t_A, *a_box, rot=-0.15, strength=0.14, light=(XL, R0 + 2600))

    def wob(t):
        hx = 7 * math.sin(t * 0.83 + 1.3) + 4 * math.sin(t * 1.71 + 0.2) + 2.5 * math.sin(t * 3.3)
        hy = 6 * math.sin(t * 0.67 + 2.1) + 3.5 * math.sin(t * 1.93 + 1.1) + 2 * math.sin(t * 2.9 + 0.5)
        hr = 0.12 * math.sin(t * 0.51 + 0.4) + 0.05 * math.sin(t * 1.37)
        return hx, hy, hr
    k0 = [k for k in film.cam_keys if k[0] == 0.0][0]
    w0 = wob(0.0)
    n0 = int(math.ceil((dur - 0.6) * 30))
    hold = [n / 30 for n in range(n0, int(math.floor(dur * 30)) + 1)] + [dur]
    assert t_wide + 1.1 < t_A < hold[0] - 0.05, ("no room for the loop", t_wide, t_A, hold[0])
    for th_ in hold:
        w1 = wob(th_)
        film.cam_keys.append((th_, k0[1] + (w0[0] - w1[0]) / k0[3], k0[2] + (w0[1] - w1[1]) / k0[3], k0[3], k0[4] + w0[2] - w1[2]))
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

    film.cue("impact", t1_four + 0.02, 0.12)
    film.cue("riser", L(5) - 0.6, 0.08, dur=0.9)
    film.cue("riser", L(9) - 0.5, 0.08, dur=1.4)
    auto = [x for x in film.all_cues() if x["type"] == "whoosh" and x["gain"] >= 0.3]
    film.auto_whoosh = False
    starts = [L(i) for i in sorted(doc.seg)]
    for x in auto:
        t_w, g_w = max(0.0, x["t"] - 0.08), round(min(0.4, 0.55 * x["gain"]), 2)
        for s in starts:                                  # keep the whoosh off the first word of a line
            if t_w + 0.15 <= s <= t_w + 0.55:
                t_w, g_w = max(0.0, s - 0.5), min(g_w, 0.3)
            elif t_w - 0.4 <= s < t_w + 0.15:
                g_w = min(g_w, 0.18)
        film.cue("whoosh", t_w, g_w)
    film._z0 = z0
    film._hits = dict(t0=0.0, l1=E(1) - 0.15, l2=E(2) - 0.05, l3=E(3), l4=E(4) - 0.05, l5=E(5), l6=E(6) - 0.05,
                      l7=E(7), l8=E(8) - 0.05, l9=E(9) + 0.2, l10=E(10), wide=t_wide + 0.9, l11=t11_worth, end=dur - 0.2)
    film._timing_report = T.report()
    film._boxes = dict(A=a_box, WIDE=wide)
    film._grid = grid
    return film


class Rail(It):
    """A brass rail with hooks along the panel, the studio tags hang from it."""
    z = 44

    def __init__(self, x0, x1, y, t_in):
        super().__init__(t_in, None, None, True)
        self.x0, self.x1, self.y = x0, x1, y

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.y - 400, self.x1 + 300, self.y + 400)

    def cues(self):
        return [("slide", self.t_in, 0.1, {})]

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        a = self.fade(t)
        u = ease_out_cubic(ramp(t, self.t_in, 0.3))
        x1 = self.x0 + (self.x1 - self.x0) * u
        c.drawLine(self.x0 + 20, self.y + 30, x1 + 20, self.y + 30, paint(INK, 0.5 * a, stroke=60, blur=10))
        c.drawLine(self.x0, self.y, x1, self.y, paint(INK, a, stroke=62))
        c.drawLine(self.x0, self.y, x1, self.y, paint((214, 170, 70), a, stroke=40))
        c.drawLine(self.x0, self.y - 8, x1, self.y - 8, paint((255, 236, 170), 0.7 * a, stroke=10))


class Box2(It):
    """A white inset box with a heading bar (the two non-recourse boxes)."""
    z = 40

    def __init__(self, x0, y0, x1, y1, t_in, title="", title_rgb=INK):
        super().__init__(t_in, None, None, True)
        self.r = (x0, y0, x1, y1)
        self.text, self.title_rgb = title, title_rgb
        self.x, self.y = (x0 + x1) / 2, y0 + 200

    def bounds(self, res):
        x0, y0, x1, y1 = self.r
        return skia.Rect.MakeLTRB(x0 - 300, y0 - 300, x1 + 300, y1 + 300)

    def box(self, res):
        x0, y0, x1, y1 = self.r
        return x0, y0, x1, y0 + 290

    def cues(self):
        return [("pop", self.t_in, 0.12, {})]

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        a = self.fade(t) * min(1.0, (t - self.t_in) / 0.08)
        x0, y0, x1, y1 = self.r
        sc = pop_scale(t, self.t_in, 0.25, 0.7)
        cx_, cy_ = (x0 + x1) / 2, (y0 + y1) / 2
        c.save(); c.translate(cx_, cy_); c.scale(sc, sc); c.translate(-cx_, -cy_)
        c.drawRect(skia.Rect.MakeLTRB(x0 + 30, y0 + 36, x1 + 30, y1 + 36), paint(INK, 0.9 * a))
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), paint(WHITE, a))
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y0 + 290), paint(CAPY, a))
        c.drawLine(x0, y0 + 290, x1, y0 + 290, paint(INK, a, stroke=14))
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), paint(INK, a, stroke=18))
        s = min(190.0, fit(res, self.text, x1 - x0 - 120, "burst", 0.03))
        dtext(c, res, self.text, cx_, y0 + 145 + cap_h(res, "burst", s) / 2, s, "burst", paint(self.title_rgb, a), 0.03,
              "center")
        c.restore()


class Token(It):
    """The ten pledged film rights as a little 2 x 5 block of red squares; it slides from the grid into the lenders'
    box at t_in."""
    z = 62

    def __init__(self, x, y, t_in, from_dx=0.0, from_dy=0.0, cell=150.0):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.from_dx, self.from_dy, self.cell = x, y, from_dx, from_dy, cell

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 2000, self.y - 2000, self.x + 2000, self.y + 2000)

    def cues(self):
        return [("slide", self.t_in, 0.2, {})]

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        a = self.fade(t) * min(1.0, (t - self.t_in) / 0.1)
        u = ease_in_out(ramp(t, self.t_in, 0.45))
        x = self.x + self.from_dx * (1 - u)
        y = self.y + self.from_dy * (1 - u)
        s = self.cell
        g = s * 0.22
        w = 5 * s + 4 * g
        h = 2 * s + g
        for r in range(2):
            for k in range(5):
                x0 = x - w / 2 + k * (s + g)
                y0 = y - h / 2 + r * (s + g)
                c.drawRect(skia.Rect.MakeLTRB(x0 + 14, y0 + 18, x0 + s + 14, y0 + s + 18), paint(INK, 0.8 * a))
                c.drawRect(skia.Rect.MakeLTRB(x0, y0, x0 + s, y0 + s), paint(RED, a))
                c.drawRect(skia.Rect.MakeLTRB(x0, y0, x0 + s, y0 + s), paint(INK, a, stroke=10))
