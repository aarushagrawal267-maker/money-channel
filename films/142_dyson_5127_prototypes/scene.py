"""142: HOW DID DYSON START? 5,127 PROTOTYPES BEFORE ONE WORKED.  Vertical Short (1080x1920) on this film's own world,
THE CARDBOARD SHED (make_board.py textures): a shed at night. Six sheets of kraft corrugated cardboard are gaffer-taped
in two columns to a dark corrugated-iron wall under one caged work lamp; every cluster is lettered on the cardboard in
black marker, red marker and white paint pen, with strips of white masking tape for the years.

  THE IDEA    frame 0: the prototype log fills the hook sheet: 5,127 marker boxes, every one struck through in red but
              the last, which is ringed green; over it HOW DID DYSON START? on a lighter cardboard patch, a giant white
              5,127 and PROTOTYPES, FROM 1979. Down: 1979, a marker vacuum bag whose pores clog with dust while a SUCTION
              needle falls; LIKE A SAWMILL, a cyclone with dust spiralling down it, DUST SPINS OUT, NO BAG (the bag is
              crossed out). Down: PROTOTYPE #1, a cardboard cone that takes three strips of gaffer tape; TRUE SCALE, the
              prototype log drawn box by box (1 box = 1 prototype), 5,126 FAILED lands on 'five' while the red strokes
              run through, the last box ringed: #5,127 WORKED. A whip across: LICENSE IT?, a red NO stamp, ALL THE
              MAJOR MAKERS; Europe's bag market as 50 drawn bags (1 bag = $10M), OVER $500M lands on 'five hundred'. Up:
              1986 · JAPAN, a pale-pink upright cyclone vacuum (generic drawing), G-FORCE, MADE UNDER LICENSE BY APEX; a
              kraft price tag swings in, a quarter-million yen, NEARLY $2,000 lands on 'two'; a marker arrow to a
              yellow card HIS OWN MACHINE: DC01, 1993, LICENSE MONEY + A BANK LOAN. Up again: a gaffer-tape timeline
              1979 -> 1993, 14 YEARS; THE LESSON: SMALL, CHEAP TESTS (one struck box) and LICENSE MONEY -> THE BIG BET.
              Pull back over the shed wall; back to the hook sheet (the loop).
  THE TYPE    Permanent Marker (black-marker headings and labels), Knewave (the white paint-brush figures), Kalam Bold
              (handwritten notes), Barlow Condensed Bold / SemiBold (dates, sources, the fixed lines). Every figure from
              facts.py; a figure appears whole on its spoken word, never rolling.
  Layout (x: XL / XR sheet columns, y: tops of the sheets, y down; the lamp hangs between the columns above R0):
      XL  A hook (R0)          1, 12  | F years, lesson (R0)      10, 11
      XL  B bag, cyclone (R1)  2, 3   | E G-Force, DC01 (R1)      7, 8, 9
      XL  C cardboard, log (R2) 4, 5  | D no, bag market (R2)     6
Camera: A -> B -> C (down the left column) -> whip across -> D -> E -> F (up the right column) -> wide over the wall ->
A = the frame-0 key; the last 0.6 s hold it frame by frame (the handheld wobble cancelled, as 128-141). World units are
4K px at zoom 1; a vertical frame at zoom z shows 3840/z x 6827/z. Resting frames keep lettering between 7 % and 64 % of
the height and 5 % and 88 % of the width; Band redraws the wall below 65.5 % and a dark fade above 6.1 % (captions, the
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
BG = (11, 12, 12)
DIM = (4, 5, 5)
KRAFT = (190, 146, 98)
KRAFT_L = (214, 176, 128)        # a lighter offcut (the heading patch, the first cone)
INK = (26, 21, 18)               # black marker
INK_G = (92, 66, 44)             # a dry brown marker / pencil on kraft
RED = (196, 30, 28)
GREEN = (22, 150, 70)
GREEN_L = (90, 230, 130)
WHITE = (247, 243, 233)
MASK = (236, 228, 200)           # masking tape
PINK = (240, 176, 196)           # the G-Force's pale pink
YEL = (246, 202, 44)
LAMPW = (255, 212, 150)

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.08, 0.64        # a framed box sits between 8 % and 64 % of the height
LEFT_F, RIGHT_F = 0.06, 0.865    # ... and between 6 % and 86.5 % of the width

# ------------------------------------------------------------------ geography (world px, y down)
XL, XR = -2300.0, 2300.0
R0, R1, R2 = 0.0, 6750.0, 13500.0
PW, PH = 3400.0, 5250.0          # one cardboard sheet
HPW = PW / 2
M = 170.0                        # margin to the lettered area
LX = HPW - M                     # lettered half width (1530)

LOOP = None

# ------------------------------------------------------------------ helpers (as in films 120-141)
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


def pop_scale(t, t_in, dur=0.3, s0=0.55):
    if t_in <= 0:
        return 1.0
    u = ramp(t, t_in, dur)
    return s0 + (1 - s0) * ease_out_back(u, 2.2)


def wobbly(x0, y0, x1, y1, seed, amp=6.0, n=6):
    """A hand-drawn straight-ish marker line (a quad through a jittered midpoint)."""
    p = skia.Path()
    p.moveTo(x0, y0)
    mx, my = (x0 + x1) / 2 + (hsh(seed, 1) - 0.5) * amp * 2, (y0 + y1) / 2 + (hsh(seed, 2) - 0.5) * amp * 2
    p.quadTo(mx, my, x1, y1)
    return p


def marker_paint(rgb, a, w):
    p = paint(rgb, a, stroke=w)
    return p


def grime(c, res, rect, a=0.5, salt=0.0, mode=skia.BlendMode.kSrcOver):
    p = skia.Paint(AntiAlias=True)
    p.setBlendMode(mode)
    p.setAlphaf(a)
    tile_rect(c, tex(res, "grime", 512), rect, BOARD.GRIME_W, 431.0 * salt, 217.0 * salt, p)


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


class Label(It):
    """A line of lettering. style: 'ink' (black marker), 'red', 'green', 'grey' (dry marker), 'paint' (white paint
    pen: white fill, a dark marker outline and soft shadow), 'fig' (paint-brush figures: fill `rgb`, black outline,
    hard shadow). anim: 'pop', 'fade', 'wipe' (written left to right). A figure may wait as a placeholder `ph` from
    t_in until t_land, when it lands whole with a jolt; it never shows any other number."""
    z = 70
    RGB = {"ink": INK, "red": RED, "green": GREEN, "grey": INK_G, "paint": WHITE, "fig": WHITE}

    def __init__(self, text, x, y, size, font="mark", style="ink", rgb=None, t_in=-5.0, align="center", track=0.0,
                 t_land=None, ph=None, max_w=None, sound=None, t_out=None, z=None, anim="pop", rot=0.0, pulse=(),
                 ph_rgb=None, stroke=0.07, shadow=0.05, dur=None, halo=0.0):
        super().__init__(t_in, t_out, z, True)
        self.text, self.x, self.y, self.size, self.font, self.style = text, x, y, size, font, style
        self.rgb = rgb or self.RGB.get(style, INK)
        self.align, self.track, self.t_land, self.max_w, self.sound = align, track, t_land, max_w, sound
        self.ph, self.anim, self.rot, self.pulse = ph, anim, rot, pulse
        self.ph_rgb = ph_rgb or INK_G
        self.stroke, self.shadow, self.halo = stroke, shadow, halo
        self.dur = dur or (0.3 if anim == "pop" else 0.28 if anim == "wipe" else 0.2)

    def sz(self, res):
        if self.max_w:
            w = max(tw(res, s, 1000, self.font, self.track) for s in ([self.text] + ([self.ph] if self.ph else [])))
            return min(self.size, self.max_w / max(1e-6, w) * 1000)
        return self.size

    def box(self, res, text=None):
        text = text or self.text
        s = self.sz(res)
        w = tw(res, text, s, self.font, self.track)
        x0 = self.x - (w / 2 if self.align == "center" else w if self.align == "right" else 0)
        desc = 0.26 if any(ch in text for ch in "gjpqy,()$\u2019") else 0.05
        top = cap_h(res, self.font, s) * (1.12 if any(ch in text for ch in "?%\"'$#*+\u00a5") else 1.0)
        if self.style in ("fig", "paint"):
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
            out.append((self.sound or ("marker" if self.anim == "wipe" else "pop" if self.anim == "pop" else "click"),
                        self.t_in, 0.1, {}))
        return out

    def ink(self, c, res, text, x, y, s, a, rgb):
        if a <= 0.01:
            return
        if self.halo:
            dtext(c, res, text, x, y, s, self.font, paint((22, 14, 8), self.halo * a, blur=s * 0.22), self.track,
                  self.align)
        if self.style in ("fig", "paint"):
            if self.shadow:
                dtext(c, res, text, x + s * self.shadow, y + s * self.shadow, s, self.font,
                      paint((16, 11, 8), 0.7 * a, blur=s * 0.02), self.track, self.align)
            if self.stroke:
                dtext(c, res, text, x, y, s, self.font, paint(INK, a, stroke=s * self.stroke), self.track, self.align)
            dtext(c, res, text, x, y, s, self.font, paint(rgb, a), self.track, self.align)
            return
        dtext(c, res, text, x, y, s, self.font, paint(rgb, 0.95 * a), self.track, self.align)

    def state(self, t):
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


class Wall(Board):
    """The shed wall: tiled corrugated iron, the work lamp's warm pool from above the middle and a soft fall-off down
    the wall (world-anchored gradients)."""
    z = -100

    def __init__(self):
        super().__init__("wall.png", BOARD.WALL_W)

    def draw(self, c, res, t):
        v = res.view
        tile_rect(c, tex(res, "wall", 1024), v, BOARD.WALL_W, 0, 0)
        g = rad(0, -900, 16000, [(255, 196, 130, 52), (255, 186, 120, 20), (0, 0, 0, 0)], [0.0, 0.45, 1.0])
        g.setBlendMode(skia.BlendMode.kScreen)
        c.drawRect(v, g)
        c.drawRect(v, lin(0, -3000, 0, R2 + PH + 3000, [(0, 0, 0, 30), (0, 0, 0, 70), (0, 0, 0, 120)], [0.0, 0.55, 1.0]))


def tape_path(x0, y0, x1, y1, seed):
    """A strip from (x0, y0) to (x1, y1) (axis-aligned, before rotation) with torn zigzag ends."""
    p = skia.Path()
    n = 7
    p.moveTo(x0, y0)
    p.lineTo(x1, y0)
    for i in range(1, n + 1):
        yy = y0 + (y1 - y0) * i / n
        p.lineTo(x1 + (hsh(seed * 31 + i, 3) - 0.5) * 0.22 * (y1 - y0), yy)
    p.lineTo(x0, y1)
    for i in range(n - 1, 0, -1):
        yy = y0 + (y1 - y0) * i / n
        p.lineTo(x0 + (hsh(seed * 17 + i, 4) - 0.5) * 0.22 * (y1 - y0), yy)
    p.close()
    return p


def draw_tape(c, res, cx, cy, length, width, rot, a, seed, kind="gaffer"):
    """A strip of tape centred on (cx, cy): gaffer (silver cloth) or masking (cream crepe)."""
    if a <= 0.01:
        return
    c.save()
    c.translate(cx, cy); c.rotate(rot)
    p = tape_path(-length / 2, -width / 2, length / 2, width / 2, seed)
    sh = skia.Path(p); sh.offset(width * 0.06, width * 0.1)
    c.drawPath(sh, paint((0, 0, 0), 0.45 * a, blur=width * 0.08))
    c.save()
    c.clipPath(p, skia.ClipOp.kIntersect, True)
    r = skia.Rect.MakeLTRB(-length / 2 - width * 0.2, -width / 2, length / 2 + width * 0.2, width / 2)
    if kind == "gaffer":
        img = tex(res, "tape", 512)
        pp = skia.Paint(AntiAlias=True); pp.setAlphaf(a)
        tile_rect(c, img, r, BOARD.TAPE_W, -length / 2, -width / 2, pp, th_=width)
    else:
        c.drawRect(r, paint(MASK, a))
        c.drawRect(r, lin(0, -width / 2, 0, width / 2, [(255, 255, 255, int(40 * a)), (0, 0, 0, 0), (0, 0, 0, int(30 * a))]))
    c.restore()
    c.restore()


class Sheet(It):
    """A sheet of kraft corrugated cardboard taped to the wall: soft shadow, the kraft (tiled), a darker cut edge with
    the flutes showing along the top and bottom, grime, and four strips of gaffer tape over the corners."""
    z = -40

    def __init__(self, cx, y0, w=PW, h=PH, rgb=None, seed=0, tapes=True, t_in=-5.0, z=None, edge=True):
        super().__init__(t_in, None, z, False)
        self.cx, self.y0, self.w, self.h, self.seed, self.tapes, self.edge = cx, y0, w, h, seed, tapes, edge
        self.rgb = rgb
        x0, x1, y1 = cx - w / 2, cx + w / 2, y0 + h
        p = skia.Path()
        n = 9
        p.moveTo(x0, y0)
        for i in range(1, n + 1):                                 # slightly wavy cut edges
            p.lineTo(x0 + w * i / n, y0 + (hsh(seed * 7 + i, 5) - 0.5) * 14)
        for i in range(1, n + 1):
            p.lineTo(x1 + (hsh(seed * 7 + i, 6) - 0.5) * 12, y0 + h * i / n)
        for i in range(n - 1, -1, -1):
            p.lineTo(x0 + w * i / n, y1 + (hsh(seed * 7 + i, 7) - 0.5) * 14)
        for i in range(n - 1, 0, -1):
            p.lineTo(x0 + (hsh(seed * 7 + i, 8) - 0.5) * 12, y0 + h * i / n)
        p.close()
        self.path = p

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.cx - self.w / 2 - 500, self.y0 - 500, self.cx + self.w / 2 + 500,
                                  self.y0 + self.h + 500)

    def draw(self, c, res, t):
        if self.t_in > 0 and t < self.t_in:
            return
        a = self.fade(t) * (1.0 if self.t_in <= 0 else ease_in_out(ramp(t, self.t_in, 0.25)))
        if a <= 0.01:
            return
        x0, y0 = self.cx - self.w / 2, self.y0
        sh = skia.Path(self.path); sh.offset(40, 70)
        c.drawPath(sh, paint((0, 0, 0), 0.6 * a, blur=60))
        c.save()
        c.clipPath(self.path, skia.ClipOp.kIntersect, True)
        r = skia.Rect.MakeXYWH(x0 - 20, y0 - 20, self.w + 40, self.h + 40)
        pp = skia.Paint(AntiAlias=True); pp.setAlphaf(a)
        tile_rect(c, tex(res, "kraft", 512), r, BOARD.KRAFT_W, x0 + 377 * self.seed, y0 + 211 * self.seed, pp)
        if self.rgb:
            tint = paint(self.rgb, 0.45 * a)
            tint.setBlendMode(skia.BlendMode.kMultiply if sum(self.rgb) < 600 else skia.BlendMode.kScreen)
            c.drawRect(r, tint)
        grime(c, res, r, 0.16 * a, self.seed)
        # lamp light falling across the sheet: warmer at the top
        c.drawRect(r, lin(0, y0, 0, y0 + self.h, [(255, 220, 170, int(26 * a)), (0, 0, 0, 0), (0, 0, 0, int(46 * a))]))
        if self.edge:                                              # cut edges: the flutes show
            for yy in (y0, y0 + self.h - 46):
                c.drawRect(skia.Rect.MakeXYWH(x0, yy, self.w, 46), paint((120, 86, 52), 0.85 * a))
                fp = paint((86, 58, 32), 0.9 * a, stroke=7)
                xx = x0
                while xx < x0 + self.w:
                    c.drawArc(skia.Rect.MakeXYWH(xx, yy + 6, 46, 34), 180, 180, False, fp)
                    xx += 46
            for xx in (x0, x0 + self.w - 18):
                c.drawRect(skia.Rect.MakeXYWH(xx, y0, 18, self.h), paint((132, 96, 60), 0.8 * a))
        c.restore()
        if self.tapes:
            for i, (fx, fy, rr) in enumerate(((0, 0, -38), (1, 0, 38), (0, 1, 38), (1, 1, -38))):
                draw_tape(c, res, x0 + fx * self.w, y0 + fy * self.h, 560, 150, rr + (hsh(self.seed * 5 + i, 9) - 0.5) * 10,
                          a, self.seed * 4 + i)


class Tape(It):
    """One strip of tape slapped on at t_in (it drops in slightly large and settles), optionally carrying lettering
    (masking tape labels)."""
    z = 52

    def __init__(self, cx, cy, length, width, t_in=-5.0, rot=0.0, kind="gaffer", seed=0, text=None, size=None,
                 font="mark", rgb=INK, track=0.0, sound="snip", z=None, grow=None):
        super().__init__(t_in, None, z, True)
        self.cx, self.cy, self.length, self.width, self.rot, self.kind, self.seed = cx, cy, length, width, rot, kind, seed
        self.text, self.size, self.font, self.rgb, self.track, self.sound = text, size, font, rgb, track, sound
        self.grow = grow                                           # unroll left -> right over this many seconds

    def bounds(self, res):
        r = max(self.length, self.width) / 2 + 400
        return skia.Rect.MakeLTRB(self.cx - r, self.cy - r, self.cx + r, self.cy + r)

    def box(self, res):
        if not self.text:
            return None
        s = self.size or self.width * 0.62
        w = tw(res, self.text, s, self.font, self.track)
        ch = cap_h(res, self.font, s)
        return self.cx - w / 2, self.cy - ch / 2 - s * 0.08, self.cx + w / 2, self.cy + ch / 2 + s * 0.18

    def cues(self):
        return [(self.sound, self.t_in, 0.16, {})] if (self.t_in > 0 and self.sound) else []

    def draw(self, c, res, t):
        if self.t_in > 0 and t < self.t_in:
            return
        a = self.fade(t)
        if a <= 0.01:
            return
        u = 1.0 if self.t_in <= 0 else ramp(t, self.t_in, 0.16)
        sc = 1.12 - 0.12 * ease_out_cubic(u)
        a *= min(1.0, u * 2.0)
        c.save()
        c.translate(self.cx, self.cy); c.rotate(self.rot); c.scale(sc, sc); c.translate(-self.cx, -self.cy)
        length = self.length
        cx = self.cx
        if self.grow and self.t_in > 0:
            g = ease_in_out(ramp(t, self.t_in, self.grow))
            length = max(1.0, self.length * g)
            cx = self.cx - self.length / 2 + length / 2
        draw_tape(c, res, cx, self.cy, length, self.width, 0.0, a, self.seed, self.kind)
        if self.text:
            s = self.size or self.width * 0.62
            ch = cap_h(res, self.font, s)
            dtext(c, res, self.text, self.cx, self.cy + ch / 2, s, self.font, paint(self.rgb, 0.95 * a), self.track,
                  "center")
        c.restore()


class Patch(It):
    """A lighter cardboard offcut taped over the sheet (the hook's heading sits on it, over the log)."""
    z = 35

    def __init__(self, x0, y0, x1, y1, seed=3):
        super().__init__(-5.0, None, None, False)
        self.r = (x0, y0, x1, y1)
        self.sheet = Sheet((x0 + x1) / 2, y0, x1 - x0, y1 - y0, rgb=(255, 236, 205), seed=seed, tapes=False, edge=False)

    def bounds(self, res):
        x0, y0, x1, y1 = self.r
        return skia.Rect.MakeLTRB(x0 - 600, y0 - 600, x1 + 600, y1 + 600)

    def draw(self, c, res, t):
        self.sheet.draw(c, res, t)
        x0, y0, x1, y1 = self.r
        for i, (fx, fy, rr) in enumerate(((0, 0, -35), (1, 0, 35), (0, 1, 35), (1, 1, -35))):
            draw_tape(c, res, x0 + fx * (x1 - x0), y0 + fy * (y1 - y0), 430, 120, rr, 1.0, 40 + i)


class Log(It):
    """TRUE SCALE: the prototype log, one marker box per prototype: `rows` full rows of `cols` boxes and `last` in the
    final row. Boxes are drawn row by row from t_draw to t_draw1 (t_draw <= 0: all there); red strokes run through
    every box but the last from t_str to t_str1; the last box is ringed in green at t_ring."""
    z = 30

    def __init__(self, x0, y0, cols, rows, last, pw, ph, t_draw=-5.0, t_draw1=-5.0, t_str=-5.0, t_str1=-5.0,
                 t_ring=-5.0, ink_a=0.75, str_a=0.9, lw_box=5.0, lw_str=6.0, glow=1.0):
        super().__init__(min(t_draw, t_str, t_ring), None, None, True)
        self.x0, self.y0, self.cols, self.rows, self.last, self.pw, self.ph = x0, y0, cols, rows, last, pw, ph
        self.t_draw, self.t_draw1, self.t_str, self.t_str1, self.t_ring = t_draw, t_draw1, t_str, t_str1, t_ring
        self.ink_a, self.str_a, self.lw_box, self.lw_str, self.glow = ink_a, str_a, lw_box, lw_str, glow
        self.n = cols * rows + last
        bx, by = pw * 0.76, ph * 0.72
        boxes, strokes = skia.Path(), skia.Path()
        for k in range(self.n):
            r, cc = divmod(k, cols)
            x = x0 + cc * pw + (pw - bx) / 2 + (hsh(k, 1) - 0.5) * pw * 0.06
            y = y0 + r * ph + (ph - by) / 2 + (hsh(k, 2) - 0.5) * ph * 0.06
            boxes.addRect(skia.Rect.MakeXYWH(x, y, bx, by))
            if k < self.n - 1:
                j = (hsh(k, 3) - 0.5) * 0.2
                strokes.moveTo(x - bx * 0.1, y + by * (1.05 + j))
                strokes.lineTo(x + bx * 1.1, y - by * (0.05 - j))
        self.boxes, self.strokes = boxes, strokes
        self.last_xy = (x0 + (last - 1) * pw + pw / 2, y0 + rows * ph + ph / 2)

    def width(self):
        return self.cols * self.pw

    def height(self):
        return (self.rows + 1) * self.ph

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 400, self.y0 - 400, self.x0 + self.width() + 400,
                                  self.y0 + self.height() + 400)

    def cues(self):
        out = []
        if self.t_draw > 0:
            out.append(("pencil", self.t_draw, 0.16, {"dur": max(0.4, self.t_draw1 - self.t_draw)}))
        if self.t_str > 0:
            out.append(("marker", self.t_str, 0.2, {}))
            out.append(("marker", (self.t_str + self.t_str1) / 2, 0.18, {}))
        if self.t_ring > 0:
            out.append(("shimmer", self.t_ring, 0.2, {}))
        return out

    def reveal(self, c, path, u, total_rows, p):
        """Draw the first fraction u of the rows (a partial row clipped from the left)."""
        if u <= 0:
            return
        if u >= 1:
            c.drawPath(path, p)
            return
        rows_done = u * total_rows
        full = int(rows_done)
        frac = rows_done - full
        c.save()
        clip = skia.Path()
        clip.addRect(skia.Rect.MakeLTRB(self.x0 - 100, self.y0 - 100, self.x0 + self.width() + 100,
                                        self.y0 + full * self.ph))
        clip.addRect(skia.Rect.MakeLTRB(self.x0 - 100, self.y0 + full * self.ph - 1,
                                        self.x0 - 10 + (self.width() + 20) * frac, self.y0 + (full + 1) * self.ph))
        c.clipPath(clip, skia.ClipOp.kIntersect, False)
        c.drawPath(path, p)
        c.restore()

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        rows = self.rows + self.last / self.cols
        ud = 1.0 if self.t_draw <= 0 else ease_in_out(ramp(t, self.t_draw, self.t_draw1 - self.t_draw))
        self.reveal(c, self.boxes, ud, rows, paint(INK, self.ink_a * a, stroke=self.lw_box))
        us = 1.0 if self.t_str <= 0 else ramp(t, self.t_str, self.t_str1 - self.t_str)
        if us > 0:
            self.reveal(c, self.strokes, us, rows, paint(RED, self.str_a * a, stroke=self.lw_str))
        if self.t_ring <= 0 or t >= self.t_ring:
            u = 1.0 if self.t_ring <= 0 else ease_out_cubic(ramp(t, self.t_ring, 0.35))
            x, y = self.last_xy
            r = max(self.pw, self.ph) * 2.0
            add_glow(c, x, y, r * 3.2, GREEN_L, 0.55 * a * u)
            ring = skia.Path()
            ring.addOval(skia.Rect.MakeLTRB(x - r, y - r * 0.9, x + r, y + r * 0.9))
            c.drawPath(partial_path(ring, u), paint(INK, 0.5 * a, stroke=self.lw_str * 3.2))
            c.drawPath(partial_path(ring, u), paint(GREEN_L, a, stroke=self.lw_str * 2.2))


class Ink(It):
    """Marker strokes that draw on: strokes = [(path, t0, dur, width, rgb)] (t0 <= 0: already there)."""
    z = 40

    def __init__(self, strokes, t_in=None, sound="marker", fill=None, under=0.32, z=None):
        t0 = min(s[1] for s in strokes) if t_in is None else t_in
        super().__init__(t0, None, z, True)
        self.strokes, self.sound, self.fill, self.under = strokes, sound, fill, under
        b = skia.Rect.MakeEmpty()
        for p, *_ in strokes:
            b.join(p.computeTightBounds())
        self.b = b

    def bounds(self, res):
        b = self.b
        return skia.Rect.MakeLTRB(b.left() - 500, b.top() - 500, b.right() + 500, b.bottom() + 500)

    def cues(self):
        ts = sorted({round(s[1], 2) for s in self.strokes if s[1] > 0})
        out, last = [], -9
        for tt in ts:
            if tt - last > 0.25 and self.sound:
                out.append((self.sound, tt, 0.14, {}))
                last = tt
        return out

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        if self.fill:
            fp, ft, frgb, fa = self.fill
            if ft <= 0 or t >= ft:
                u = 1.0 if ft <= 0 else ease_in_out(ramp(t, ft, 0.3))
                c.drawPath(fp, paint(frgb, fa * a * u))
        for p, t0, dur, w, rgb in self.strokes:
            u = 1.0 if t0 <= 0 else ease_in_out(ramp(t, t0, dur))
            if u <= 0:
                continue
            pp = partial_path(p, u)
            if self.under:
                c.drawPath(pp, paint((20, 12, 6), self.under * a, stroke=w * 1.25, blur=w * 0.2))
            c.drawPath(pp, paint(rgb, 0.96 * a, stroke=w))


class DustBag(It):
    """A vacuum bag drawn in black marker (a soft pillow with a collar and a seam). Its pores (a dotted weave) fill
    with grey dust specks from the bottom up between t0 and t1."""
    z = 42

    def __init__(self, cx, cy, w, h, t_in, t0, t1, n=900, seed=4):
        super().__init__(t_in, None, None, True)
        self.cx, self.cy, self.w, self.h, self.t0, self.t1 = cx, cy, w, h, t0, t1
        x0, y0, x1, y1 = cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2
        p = skia.Path()
        p.moveTo(x0 + w * 0.12, y0 + h * 0.04)
        p.cubicTo(x0 - w * 0.05, y0 + h * 0.3, x0 - w * 0.04, y1 - h * 0.12, x0 + w * 0.1, y1)
        p.cubicTo(x0 + w * 0.4, y1 + h * 0.03, x1 - w * 0.4, y1 + h * 0.03, x1 - w * 0.1, y1)
        p.cubicTo(x1 + w * 0.04, y1 - h * 0.12, x1 + w * 0.05, y0 + h * 0.3, x1 - w * 0.12, y0 + h * 0.04)
        p.cubicTo(x1 - w * 0.35, y0 - h * 0.02, x0 + w * 0.35, y0 - h * 0.02, x0 + w * 0.12, y0 + h * 0.04)
        p.close()
        self.path = p
        rng = np.random.default_rng(seed)
        pts = []
        while len(pts) < n:
            x, y = rng.uniform(x0, x1), rng.uniform(y0, y1)
            if p.contains(x, y):
                pts.append((x, y, rng.uniform(9, 26), rng.uniform(0, 1)))
        pts.sort(key=lambda q: -q[1])                              # bottom first
        self.pts = pts
        self.collar = (cx, y0 + h * 0.02, w * 0.17)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.cx - self.w, self.cy - self.h, self.cx + self.w, self.cy + self.h)

    def cues(self):
        return [("pencil", self.t_in, 0.14, {"dur": 0.6})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        if self.t_in > 0 and t < self.t_in:
            return
        a = self.fade(t)
        u_draw = 1.0 if self.t_in <= 0 else ease_in_out(ramp(t, self.t_in, 0.45))
        # the pores: a faint dotted weave inside
        c.save()
        c.clipPath(self.path, skia.ClipOp.kIntersect, True)
        c.drawPath(self.path, paint((232, 214, 180), 0.55 * a * u_draw))
        dp = paint(INK_G, 0.35 * a * u_draw)
        x0, y0 = self.cx - self.w / 2, self.cy - self.h / 2
        step = 46.0
        yy = y0
        while yy < y0 + self.h:
            xx = x0 + (step / 2 if int((yy - y0) / step) % 2 else 0)
            while xx < x0 + self.w:
                c.drawCircle(xx, yy, 5.5, dp)
                xx += step
            yy += step
        fill = ease_in_out(ramp(t, self.t0, self.t1 - self.t0)) if self.t0 > 0 else 0.0
        k = int(len(self.pts) * fill)
        for i in range(k):
            x, y, r, g = self.pts[i]
            c.drawCircle(x, y, r, paint(mix((96, 90, 84), (150, 142, 132), g), 0.9 * a))
        c.restore()
        c.drawPath(partial_path(self.path, u_draw), paint((20, 12, 6), 0.3 * a, stroke=34, blur=6))
        c.drawPath(partial_path(self.path, u_draw), paint(INK, 0.96 * a, stroke=26))
        cx, cy, r = self.collar
        if u_draw > 0.6:
            c.drawOval(skia.Rect.MakeLTRB(cx - r, cy - r * 0.45, cx + r, cy + r * 0.45), paint(INK, a, stroke=22))
            c.drawOval(skia.Rect.MakeLTRB(cx - r * 0.55, cy - r * 0.22, cx + r * 0.55, cy + r * 0.22), paint(INK, a))


class Gauge(It):
    """A hand-drawn SUCTION dial: an arc with ticks, HI / LO, a red needle that falls from high to low between t0 and t1
    (it trembles a little as it goes)."""
    z = 44

    def __init__(self, cx, cy, r, t_in, t0, t1):
        super().__init__(t_in, None, None, True)
        self.cx, self.cy, self.r, self.t0, self.t1 = cx, cy, r, t0, t1

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.cx - self.r - 500, self.cy - self.r - 500, self.cx + self.r + 500,
                                  self.cy + 500)

    def draw(self, c, res, t):
        if self.t_in > 0 and t < self.t_in:
            return
        a = self.fade(t)
        u = 1.0 if self.t_in <= 0 else ease_in_out(ramp(t, self.t_in, 0.4))
        cx, cy, r = self.cx, self.cy, self.r
        arc = skia.Path()
        arc.addArc(skia.Rect.MakeLTRB(cx - r, cy - r, cx + r, cy + r), 180, 180)
        c.drawPath(partial_path(arc, u), paint(INK, 0.96 * a, stroke=24))
        # the low end in red
        lo = skia.Path(); lo.addArc(skia.Rect.MakeLTRB(cx - r * 0.86, cy - r * 0.86, cx + r * 0.86, cy + r * 0.86), 180, 45)
        c.drawPath(lo, paint(RED, 0.9 * a * u, stroke=30))
        for i in range(9):
            ang = math.radians(180 + i * 22.5)
            c.drawLine(cx + math.cos(ang) * r * 0.82, cy + math.sin(ang) * r * 0.82, cx + math.cos(ang) * r * 0.97,
                       cy + math.sin(ang) * r * 0.97, paint(INK, a * u, stroke=14))
        k = ease_in_out(ramp(t, self.t0, self.t1 - self.t0)) if self.t0 > 0 else 0.0
        tremble = 2.5 * math.sin(t * 37) * (1 if 0 < k < 1 else 0)
        deg = 335 - 135 * k + tremble                               # 335 = near HI (right), 200 = LO (left)
        ang = math.radians(deg)
        c.drawLine(cx, cy, cx + math.cos(ang) * r * 0.78, cy + math.sin(ang) * r * 0.78,
                   paint((20, 12, 6), 0.35 * a * u, stroke=34, blur=5))
        c.drawLine(cx, cy, cx + math.cos(ang) * r * 0.78, cy + math.sin(ang) * r * 0.78, paint(RED, a * u, stroke=22))
        c.drawCircle(cx, cy, 44, paint(INK, a * u))


class Cyclone(It):
    """A cyclone drawn in black marker: a short cylinder on a cone. Dust specks spiral down inside it (a steady loop
    of particles, their speed rounded to whole cycles over the film) and drop out of the tip into a little heap."""
    z = 42

    def __init__(self, cx, ytop, w, h, t_in, t_spin, n=70, seed=8):
        super().__init__(t_in, None, None, True)
        self.cx, self.ytop, self.w, self.h, self.t_spin, self.n, self.seed = cx, ytop, w, h, t_spin, n, seed
        hw = w / 2
        cyl = h * 0.22
        tip = w * 0.09
        p = skia.Path()
        p.moveTo(cx - hw, ytop); p.lineTo(cx - hw, ytop + cyl); p.lineTo(cx - tip, ytop + h)
        p.lineTo(cx + tip, ytop + h); p.lineTo(cx + hw, ytop + cyl); p.lineTo(cx + hw, ytop)
        self.body = p
        top = skia.Path(); top.addOval(skia.Rect.MakeLTRB(cx - hw, ytop - w * 0.08, cx + hw, ytop + w * 0.08))
        self.top = top
        inlet = skia.Path()
        inlet.moveTo(cx - hw - w * 0.34, ytop + cyl * 0.25); inlet.lineTo(cx - hw, ytop + cyl * 0.25)
        inlet.moveTo(cx - hw - w * 0.34, ytop + cyl * 0.75); inlet.lineTo(cx - hw, ytop + cyl * 0.75)
        self.inlet = inlet
        outlet = skia.Path()
        outlet.moveTo(cx - w * 0.12, ytop - w * 0.06); outlet.lineTo(cx - w * 0.12, ytop - h * 0.2)
        outlet.moveTo(cx + w * 0.12, ytop - w * 0.06); outlet.lineTo(cx + w * 0.12, ytop - h * 0.2)
        self.outlet = outlet
        self.cyl, self.tip = cyl, tip

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.cx - self.w - 600, self.ytop - self.h * 0.4 - 400, self.cx + self.w + 400,
                                  self.ytop + self.h + 700)

    def half_w(self, y):
        """Half width of the inside at depth y (world)."""
        d = y - self.ytop
        if d <= self.cyl:
            return self.w / 2
        k = (d - self.cyl) / (self.h - self.cyl)
        return self.w / 2 + (self.tip - self.w / 2) * k

    def draw(self, c, res, t):
        if self.t_in > 0 and t < self.t_in:
            return
        a = self.fade(t)
        u = 1.0 if self.t_in <= 0 else ease_in_out(ramp(t, self.t_in, 0.5))
        for p, w in ((self.body, 26), (self.top, 22), (self.inlet, 20), (self.outlet, 20)):
            pp = partial_path(p, u)
            c.drawPath(pp, paint((20, 12, 6), 0.3 * a, stroke=w * 1.3, blur=6))
            c.drawPath(pp, paint(INK, 0.96 * a, stroke=w))
        if self.t_spin > 0 and t < self.t_spin:
            return
        k = 1.0 if self.t_spin <= 0 else ease_in_out(ramp(t, self.t_spin, 0.6))
        # spiral guide lines (faint), then the specks
        sp = paint(INK_G, 0.5 * a * k, stroke=10)
        for j in range(3):
            path = skia.Path()
            for s in range(0, 61):
                q = s / 60
                y = self.ytop + 40 + q * (self.h - 80)
                hw = self.half_w(y) * 0.86
                ang = q * 6 * math.pi + j * 2.1
                x = self.cx + math.cos(ang) * hw
                (path.moveTo if s == 0 else path.lineTo)(x, y + math.sin(ang) * 18)
            c.drawPath(path, sp)
        om = lw(1.1)
        for i in range(self.n):
            ph = (hsh(i, self.seed) + om * t / (2 * math.pi)) % 1.0
            y = self.ytop + 30 + ph * (self.h - 30)
            hw = self.half_w(y) * (0.55 + 0.4 * hsh(i, 3))
            ang = ph * 7 * math.pi + hsh(i, 4) * 6.28
            x = self.cx + math.cos(ang) * hw
            front = math.sin(ang) > 0
            r = 12 + 10 * hsh(i, 5)
            c.drawCircle(x, y + math.sin(ang) * 14, r, paint((88, 80, 72) if front else (130, 120, 108),
                                                             (0.95 if front else 0.6) * a * k))
        # the heap under the tip
        hx, hy = self.cx, self.ytop + self.h + 150
        heap = skia.Path()
        heap.moveTo(hx - 240, hy + 60); heap.quadTo(hx, hy - 120 * k, hx + 240, hy + 60); heap.close()
        c.drawPath(heap, paint((110, 102, 94), 0.9 * a * k))


class Cone(It):
    """PROTOTYPE #1: a cone of cardboard (a lighter offcut, the flutes showing on its rim) with silver gaffer tape
    strips slapped on at the times in `tapes`."""
    z = 42

    def __init__(self, cx, ytop, w, h, t_in, tapes=()):
        super().__init__(t_in, None, None, True)
        self.cx, self.ytop, self.w, self.h, self.tapes = cx, ytop, w, h, tapes
        hw, tip = w / 2, w * 0.17
        p = skia.Path()
        p.moveTo(cx - hw, ytop); p.lineTo(cx - tip, ytop + h); p.lineTo(cx + tip, ytop + h); p.lineTo(cx + hw, ytop)
        p.close()
        self.body = p
        self.hw, self.tipw = hw, tip

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.cx - self.w, self.ytop - 500, self.cx + self.w, self.ytop + self.h + 500)

    def cues(self):
        return [("snip", tt, 0.2, {}) for tt in self.tapes if tt > 0] + ([("slide", self.t_in, 0.14, {})]
                                                                           if self.t_in > 0 else [])

    def draw(self, c, res, t):
        if self.t_in > 0 and t < self.t_in:
            return
        a = self.fade(t)
        u = 1.0 if self.t_in <= 0 else ramp(t, self.t_in, 0.3)
        sc = 0.8 + 0.2 * ease_out_back(u, 1.8)
        a *= min(1.0, u * 2)
        cx, y0, w, h = self.cx, self.ytop, self.w, self.h
        c.save()
        c.translate(cx, y0 + h / 2); c.scale(sc, sc); c.translate(-cx, -(y0 + h / 2))
        sh = skia.Path(self.body); sh.offset(50, 70)
        c.drawPath(sh, paint((0, 0, 0), 0.5 * a, blur=40))
        c.save()
        c.clipPath(self.body, skia.ClipOp.kIntersect, True)
        r = skia.Rect.MakeLTRB(cx - w, y0 - 50, cx + w, y0 + h + 50)
        pp = skia.Paint(AntiAlias=True); pp.setAlphaf(a)
        tile_rect(c, tex(res, "kraft", 512), r, BOARD.KRAFT_W * 0.6, cx, y0, pp)
        c.drawRect(r, lin(cx - w / 2, 0, cx + w / 2, 0, [(0, 0, 0, int(90 * a)), (255, 230, 190, int(50 * a)),
                                                          (255, 230, 190, int(20 * a)), (0, 0, 0, int(110 * a))],
                          [0.0, 0.35, 0.55, 1.0]))
        # vertical flute lines (the corrugation shows through the curve)
        for i in range(-9, 10):
            k = i / 9.5
            c.drawLine(cx + k * self.hw, y0, cx + k * self.tipw, y0 + h, paint((120, 86, 52), 0.25 * a, stroke=6))
        c.restore()
        # the rim: an ellipse with flutes
        rim = skia.Rect.MakeLTRB(cx - self.hw, y0 - w * 0.09, cx + self.hw, y0 + w * 0.09)
        c.drawOval(rim, paint((70, 46, 24), a))
        c.drawOval(rim.makeInset(26, 10), paint((40, 26, 14), a))
        c.drawOval(rim, paint((150, 110, 70), a, stroke=24))
        c.drawPath(self.body, paint((96, 66, 38), 0.9 * a, stroke=10))
        for j, tt in enumerate(self.tapes):
            if tt > 0 and t < tt:
                continue
            uu = 1.0 if tt <= 0 else ramp(t, tt, 0.14)
            yy = y0 + h * (0.18 + 0.27 * j)
            hw_ = self.hw + (self.tipw - self.hw) * (yy - y0) / h
            ln = hw_ * 2 * 1.08
            s2 = 1.15 - 0.15 * ease_out_cubic(uu)
            c.save(); c.translate(cx, yy); c.scale(s2, s2); c.translate(-cx, -yy)
            draw_tape(c, res, cx + (hsh(j, 7) - 0.5) * 60, yy, ln, 150, (hsh(j, 8) - 0.5) * 14, a * min(1, uu * 2), 60 + j)
            c.restore()
        c.restore()


class Stamp(It):
    """A rubber stamp: lettering inside a double-ruled border, in red ink with printing wear; slams in at t_in."""
    z = 74

    def __init__(self, text, x, y, size, t_in, rot=-8.0, rgb=RED, font="mark", track=0.04, sound="stamp"):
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
        return [(self.sound, self.t_in, 0.3, {})] if self.t_in > 0 else []

    def shakes(self):
        return [(self.t_in + 0.02, 10.0, 0.25)] if self.t_in > 0 else []

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        a = self.fade(t)
        u = ramp(t, self.t_in, 0.12) if self.t_in > 0 else 1.0
        sc = 1.5 - 0.5 * ease_out_cubic(u)
        a *= min(1.0, u * 1.6)
        x0, y0, x1, y1, ch = self.geom(res)
        c.save()
        c.translate(self.x, self.y); c.rotate(self.rot); c.scale(sc, sc); c.translate(-self.x, -self.y)
        r = skia.Rect.MakeLTRB(x0 - 60, y0 - 60, x1 + 60, y1 + 60)
        c.saveLayer(r, None)
        c.drawRRect(rrect(x0, y0, x1, y1, self.size * 0.12), paint(self.rgb, 0.92 * a, stroke=self.size * 0.07))
        c.drawRRect(rrect(x0 + self.size * 0.11, y0 + self.size * 0.11, x1 - self.size * 0.11, y1 - self.size * 0.11,
                          self.size * 0.06), paint(self.rgb, 0.92 * a, stroke=self.size * 0.025))
        dtext(c, res, self.text, self.x, self.y + ch / 2, self.size, self.font, paint(self.rgb, 0.94 * a), self.track,
              "center")
        grime(c, res, r, 0.9, hsh(int(self.x), 2), skia.BlendMode.kDstOut)
        c.restore()
        c.restore()


def bag_icon(cx, cy, w, h):
    p = skia.Path()
    x0, y0, x1, y1 = cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2
    p.moveTo(x0 + w * 0.15, y0)
    p.cubicTo(x0 - w * 0.05, y0 + h * 0.35, x0, y1 - h * 0.1, x0 + w * 0.12, y1)
    p.lineTo(x1 - w * 0.12, y1)
    p.cubicTo(x1, y1 - h * 0.1, x1 + w * 0.05, y0 + h * 0.35, x1 - w * 0.15, y0)
    p.close()
    return p


class Bags(It):
    """TRUE SCALE: n little vacuum bags (1 bag = $10 million) drawn one after another between t0 and t1, in a grid."""
    z = 42

    def __init__(self, x0, y0, cols, n, pw, ph, t0, t1):
        super().__init__(t0, None, None, True)
        self.x0, self.y0, self.cols, self.n, self.pw, self.ph, self.t0, self.t1 = x0, y0, cols, n, pw, ph, t0, t1
        self.icons = []
        for k in range(n):
            r, cc = divmod(k, cols)
            cx = x0 + cc * pw + pw / 2 + (hsh(k, 11) - 0.5) * pw * 0.08
            cy = y0 + r * ph + ph / 2 + (hsh(k, 12) - 0.5) * ph * 0.06
            self.icons.append((bag_icon(cx, cy, pw * 0.68, ph * 0.78), cx, cy, (hsh(k, 13) - 0.5) * 10))

    def bounds(self, res):
        rows = math.ceil(self.n / self.cols)
        return skia.Rect.MakeLTRB(self.x0 - 400, self.y0 - 400, self.x0 + self.cols * self.pw + 400,
                                  self.y0 + rows * self.ph + 400)

    def cues(self):
        return [("ticks", self.t0, 0.14, {})]

    def draw(self, c, res, t):
        if t < self.t0:
            return
        a = self.fade(t)
        for k, (p, cx, cy, rot) in enumerate(self.icons):
            tk = self.t0 + (self.t1 - self.t0) * k / max(1, self.n - 1)
            if t < tk:
                break
            u = ramp(t, tk, 0.12)
            c.save()
            c.translate(cx, cy); c.rotate(rot); c.scale(0.6 + 0.4 * ease_out_back(u, 2.0), 0.6 + 0.4 * ease_out_back(u, 2.0))
            c.translate(-cx, -cy)
            c.drawPath(p, paint((232, 214, 180), 0.8 * a))
            c.drawPath(p, paint(INK, 0.95 * a, stroke=14))
            c.drawLine(cx - self.pw * 0.12, cy - self.ph * 0.38, cx + self.pw * 0.12, cy - self.ph * 0.38,
                       paint(INK, 0.95 * a, stroke=12))
            c.restore()


class Vac(It):
    """A pale-pink upright cyclone vacuum drawn in paint pen and marker (generic shape: a floor head on two wheels, a
    body with a clear cyclone bin, a long handle with a loop grip). No logo, no badge, not the product's exact design."""
    z = 42

    def __init__(self, cx, ytop, h, t_in):
        super().__init__(t_in, None, None, True)
        self.cx, self.ytop, self.h = cx, ytop, h

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.cx - self.h * 0.5, self.ytop - 400, self.cx + self.h * 0.5,
                                  self.ytop + self.h + 400)

    def cues(self):
        return [("pop", self.t_in, 0.14, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        if self.t_in > 0 and t < self.t_in:
            return
        a = self.fade(t)
        u = 1.0 if self.t_in <= 0 else ramp(t, self.t_in, 0.35)
        sc = 0.75 + 0.25 * ease_out_back(u, 1.6)
        a *= min(1.0, u * 2.5)
        cx, y0, h = self.cx, self.ytop, self.h
        s = h / 2000.0
        c.save()
        c.translate(cx, y0 + h); c.scale(sc, sc); c.translate(-cx, -(y0 + h))
        ol = paint(INK, a, stroke=24 * s * 1.6)
        ps = paint(PINK, a)
        dk = paint(shade(PINK, 0.78), a)
        # handle
        hp = skia.Path()
        hp.moveTo(cx - 45 * s, y0 + 260 * s); hp.lineTo(cx - 45 * s, y0 + 720 * s)
        hp.lineTo(cx + 45 * s, y0 + 720 * s); hp.lineTo(cx + 45 * s, y0 + 260 * s); hp.close()
        c.drawPath(hp, dk); c.drawPath(hp, ol)
        grip = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(cx - 160 * s, y0, cx + 160 * s, y0 + 300 * s), 120 * s, 120 * s)
        c.drawRRect(grip, paint(INK, a, stroke=72 * s))
        c.drawRRect(grip, paint(PINK, a, stroke=42 * s))
        # body
        body = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(cx - 330 * s, y0 + 700 * s, cx + 330 * s, y0 + 1770 * s),
                                     120 * s, 120 * s)
        c.drawRRect(body, ps)
        c.drawRRect(body, paint((255, 236, 242), 0.55 * a, stroke=30 * s))
        # the clear bin with a cyclone inside
        binr = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(cx - 240 * s, y0 + 790 * s, cx + 240 * s, y0 + 1500 * s),
                                     100 * s, 100 * s)
        c.drawRRect(binr, paint((236, 236, 240), 0.75 * a))
        cone = skia.Path()
        cone.moveTo(cx - 175 * s, y0 + 850 * s); cone.lineTo(cx - 45 * s, y0 + 1440 * s)
        cone.lineTo(cx + 45 * s, y0 + 1440 * s); cone.lineTo(cx + 175 * s, y0 + 850 * s)
        c.drawPath(cone, paint(INK_G, 0.8 * a, stroke=14 * s * 1.6))
        for j in range(4):
            yy = y0 + (940 + j * 125) * s
            ww = (150 - j * 28) * s
            c.drawOval(skia.Rect.MakeLTRB(cx - ww, yy - 22 * s, cx + ww, yy + 22 * s), paint(INK_G, 0.6 * a, stroke=10 * s))
        c.drawRRect(binr, ol)
        c.drawRRect(body, ol)
        c.drawCircle(cx, y0 + 1620 * s, 60 * s, paint(shade(PINK, 0.7), a))
        c.drawCircle(cx, y0 + 1620 * s, 60 * s, paint(INK, a, stroke=16 * s))
        # floor head and wheels
        head = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(cx - 470 * s, y0 + 1760 * s, cx + 470 * s, y0 + 1930 * s),
                                     60 * s, 60 * s)
        c.drawRRect(head, dk)
        c.drawRRect(head, ol)
        for wx in (cx - 330 * s, cx + 330 * s):
            c.drawCircle(wx, y0 + 1930 * s, 70 * s, paint(INK, a))
            c.drawCircle(wx, y0 + 1930 * s, 30 * s, paint((120, 110, 112), a))
        c.restore()


class PriceTag(It):
    """A kraft price tag on a string (the string runs up to a nail); it swings in at t_in and settles (damped). Two
    lines of lettering are drawn ON the tag by separate Labels (they share its rotation through `ang_at`)."""
    z = 46

    def __init__(self, x, y, w, h, t_in, rot=-4.0, seed=0, str_len=520.0):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.w, self.h, self.rot, self.seed, self.str_len = x, y, w, h, rot, seed, str_len

    def pivot(self):
        return self.x + self.h * 0.3, self.y

    def ang_at(self, t):
        u = max(0.0, t - self.t_in) if self.t_in > 0 else 9.0
        return self.rot + 20 * math.exp(-4.5 * u) * math.cos(10 * u)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 600, self.y - self.h / 2 - 900, self.x + self.w + 600,
                                  self.y + self.h / 2 + 700)

    def cues(self):
        return [("slide", self.t_in, 0.16, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        if self.t_in > 0 and t < self.t_in:
            return
        a = self.fade(t) * (1.0 if self.t_in <= 0 else min(1.0, (t - self.t_in) / 0.08))
        x, y, w, h = self.x, self.y, self.w, self.h
        hx, hy = self.pivot()
        sl = self.str_len
        pth = skia.Path()
        pth.moveTo(hx, hy); pth.quadTo(hx - 0.25 * sl, hy - 0.5 * sl, hx - 0.1 * sl, hy - sl)
        c.drawPath(pth, paint(INK, 0.4 * a, stroke=16))
        c.drawPath(pth, paint((236, 226, 200), a, stroke=10))
        c.drawCircle(hx - 0.1 * sl, hy - sl, 26, paint((150, 150, 156), a))
        c.save()
        c.translate(hx, hy); c.rotate(self.ang_at(t)); c.translate(-hx, -hy)
        k = h * 0.28
        p = skia.Path()
        p.moveTo(x + k, y - h / 2); p.lineTo(x + w, y - h / 2); p.lineTo(x + w, y + h / 2); p.lineTo(x + k, y + h / 2)
        p.lineTo(x, y + h / 2 - k); p.lineTo(x, y - h / 2 + k); p.close()
        sh = skia.Path(p); sh.offset(24, 34)
        c.drawPath(sh, paint((0, 0, 0), 0.55 * a, blur=12))
        c.drawPath(p, paint((222, 190, 140), a))
        c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True)
        grime(c, res, skia.Rect.MakeLTRB(x, y - h / 2, x + w, y + h / 2), 0.1 * a, 5)
        c.restore()
        c.drawPath(p, paint((120, 86, 52), a, stroke=8))
        c.drawCircle(hx, hy, h * 0.07, paint((240, 230, 210), a))
        c.drawCircle(hx, hy, h * 0.07, paint((120, 86, 52), a, stroke=6))
        c.drawCircle(hx, hy, h * 0.035, paint(BG, a))
        c.restore()


class OnTag(Label):
    """A Label lettered on a PriceTag (rotates with it)."""
    z = 47

    def __init__(self, tag, *a, **kw):
        super().__init__(*a, **kw)
        self.tag = tag

    def draw(self, c, res, t):
        if self.tag.t_in > 0 and t < self.tag.t_in:
            return
        hx, hy = self.tag.pivot()
        c.save()
        c.translate(hx, hy); c.rotate(self.tag.ang_at(t)); c.translate(-hx, -hy)
        super().draw(c, res, t)
        c.restore()


class Card(It):
    """A yellow card taped to the cardboard (two strips of masking tape at the top corners); pops on at t_in."""
    z = 44

    def __init__(self, x0, y0, x1, y1, t_in, rgb=YEL, rot=-2.0, seed=0):
        super().__init__(t_in, None, None, True)
        self.r, self.rgb, self.rot, self.seed = (x0, y0, x1, y1), rgb, rot, seed

    def bounds(self, res):
        x0, y0, x1, y1 = self.r
        return skia.Rect.MakeLTRB(x0 - 600, y0 - 600, x1 + 600, y1 + 600)

    def cues(self):
        return [("snip", self.t_in, 0.16, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        if self.t_in > 0 and t < self.t_in:
            return
        a = self.fade(t)
        u = 1.0 if self.t_in <= 0 else ramp(t, self.t_in, 0.22)
        sc = 1.15 - 0.15 * ease_out_cubic(u)
        a *= min(1.0, u * 2)
        x0, y0, x1, y1 = self.r
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        c.save()
        c.translate(cx, cy); c.rotate(self.rot); c.scale(sc, sc); c.translate(-cx, -cy)
        rr = skia.Rect.MakeLTRB(x0, y0, x1, y1)
        sh = skia.Rect.MakeLTRB(x0 + 30, y0 + 50, x1 + 30, y1 + 50)
        c.drawRect(sh, paint((0, 0, 0), 0.5 * a, blur=30))
        c.drawRect(rr, paint(self.rgb, a))
        c.drawRect(rr, lin(0, y0, 0, y1, [(255, 255, 255, int(40 * a)), (0, 0, 0, 0), (0, 0, 0, int(40 * a))]))
        c.restore()
        for i, fx in enumerate((0.08, 0.92)):
            draw_tape(c, res, x0 + fx * (x1 - x0), y0 + 10, 360, 110, -30 if i == 0 else 30, a, 80 + self.seed * 2 + i,
                      "masking")


class OnCard(Label):
    """A Label on a Card (same pop scale and rotation)."""
    z = 45

    def __init__(self, card, *a, **kw):
        super().__init__(*a, **kw)
        self.card = card

    def draw(self, c, res, t):
        cd = self.card
        if cd.t_in > 0 and t < cd.t_in:
            return
        x0, y0, x1, y1 = cd.r
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        u = 1.0 if cd.t_in <= 0 else ramp(t, cd.t_in, 0.22)
        sc = 1.15 - 0.15 * ease_out_cubic(u)
        c.save()
        c.translate(cx, cy); c.rotate(cd.rot); c.scale(sc, sc); c.translate(-cx, -cy)
        super().draw(c, res, t)
        c.restore()


class Arrow(It):
    """A marker arrow: a curved stroke that draws on, then a two-stroke head."""
    z = 48

    def __init__(self, pts, t_in, width=30, rgb=INK, dur=0.4, head=110, sound="marker"):
        super().__init__(t_in, None, None, True)
        self.pts, self.width, self.rgb, self.dur, self.head, self.sound = pts, width, rgb, dur, head, sound
        p = skia.Path()
        p.moveTo(*pts[0])
        if len(pts) == 3:
            p.quadTo(*pts[1], *pts[2])
        else:
            for q in pts[1:]:
                p.lineTo(*q)
        self.path = p

    def bounds(self, res):
        xs = [q[0] for q in self.pts]; ys = [q[1] for q in self.pts]
        return skia.Rect.MakeLTRB(min(xs) - 600, min(ys) - 600, max(xs) + 600, max(ys) + 600)

    def cues(self):
        return [(self.sound, self.t_in, 0.14, {})] if (self.sound and self.t_in > 0) else []

    def draw(self, c, res, t):
        if self.t_in > 0 and t < self.t_in:
            return
        a = self.fade(t)
        u = 1.0 if self.t_in <= 0 else ease_in_out(ramp(t, self.t_in, self.dur))
        pp = partial_path(self.path, u)
        c.drawPath(pp, paint((20, 12, 6), 0.3 * a, stroke=self.width * 1.3, blur=5))
        c.drawPath(pp, paint(self.rgb, 0.96 * a, stroke=self.width))
        if u >= 0.98:
            pm = skia.PathMeasure(self.path, False)
            L = pm.getLength()
            pos, tan = pm.getPosTan(L)
            hx, hy, dx, dy = pos.x(), pos.y(), tan.x(), tan.y()
            for sgn in (1, -1):
                ang = math.atan2(dy, dx) + math.pi + sgn * 0.5
                c.drawLine(hx, hy, hx + math.cos(ang) * self.head, hy + math.sin(ang) * self.head,
                           paint(self.rgb, 0.96 * a, stroke=self.width))


class Strike(It):
    """Red marker strokes drawn on: 'x' (two strokes) or 'line'."""
    z = 76

    def __init__(self, kind, x, y, w, h, t_in, width=46, dur=0.2, rgb=RED):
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
        return [("marker", self.t_in, 0.22, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        a = self.fade(t)
        for j, p in enumerate(self.strokes):
            u = 1.0 if self.t_in <= 0 else ease_in_out(ramp(t, self.t_in + j * (self.dur + 0.04), self.dur))
            if u <= 0:
                continue
            pp = partial_path(p, u)
            c.drawPath(pp, paint((20, 12, 6), 0.35 * a, stroke=self.width + 16))
            c.drawPath(pp, paint(self.rgb, 0.95 * a, stroke=self.width))


class Halo(It):
    """A soft dark smudge behind a figure that sits on busy marker work (the hook's log)."""
    z = 60

    def __init__(self, cx, cy, rx, ry, a=0.6, t_in=-5.0):
        super().__init__(t_in, None, None, False)
        self.cx, self.cy, self.rx, self.ry, self.a = cx, cy, rx, ry, a

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.cx - self.rx * 1.4, self.cy - self.ry * 1.4, self.cx + self.rx * 1.4,
                                  self.cy + self.ry * 1.4)

    def draw(self, c, res, t):
        a = self.fade(t) * self.a
        if self.t_in > 0:
            a *= ease_in_out(ramp(t, self.t_in, 0.25))
        if a <= 0.01:
            return
        c.save(); c.translate(self.cx, self.cy); c.scale(1.0, self.ry / self.rx)
        c.drawCircle(0, 0, self.rx, rad(0, 0, self.rx, [(40, 28, 16, int(255 * a)), (40, 28, 16, int(170 * a)),
                                                         (40, 28, 16, 0)], [0.0, 0.55, 1.0]))
        c.restore()


class Lamp(It):
    """The work lamp hanging between the columns above the top row: its cable up out of frame, a caged bulb with a
    warm glow, and the pool of light on the iron."""
    z = 80

    def __init__(self, x, y):
        super().__init__(-5.0, None, None, False)
        self.x, self.y = x, y

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 2500, self.y - 9000, self.x + 2500, self.y + 2500)

    def draw(self, c, res, t):
        x, y = self.x, self.y
        add_glow(c, x, y + 250, 2200, LAMPW, 0.28)
        c.drawLine(x, y - 9000, x, y - 120, paint((10, 10, 10), 1.0, stroke=36))
        c.drawRect(skia.Rect.MakeLTRB(x - 70, y - 170, x + 70, y), paint((30, 30, 32)))
        add_glow(c, x, y + 230, 520, (255, 236, 190), 0.9)
        c.drawCircle(x, y + 230, 150, paint((255, 244, 214), 1.0))
        cage = paint((20, 20, 22), 1.0, stroke=18)
        for k in (-1, -0.5, 0, 0.5, 1):
            p = skia.Path(); p.moveTo(x + k * 60, y); p.quadTo(x + k * 300, y + 230, x + k * 60, y + 470)
            c.drawPath(p, cage)
        c.drawOval(skia.Rect.MakeLTRB(x - 230, y + 200, x + 230, y + 260), cage)
        c.drawLine(x - 40, y + 470, x + 40, y + 470, cage)


class Band(Item):
    """Bottom (top=False): from y down, the wall again (world-anchored), darkened, so the captions and the fixed lines
    sit on the dark iron and nothing of the story shows through. Top (top=True): a dark fade (player icons)."""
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
        pp.setAlphaf(0.55)
        tile_rect(c, tex(res, "wall", 1024), res.view, BOARD.WALL_W, 0, 0, pp)
        c.restore()
        if not self.top:
            c.drawRect(r, lin(0, y0, 0, H, [(0, 0, 0, 90), (0, 0, 0, 70), (0, 0, 0, 170)], [0.0, 0.3, 1.0]))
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
    look = dict(board="wall.png", bg=BG, grade=(1.03, 1.0, 0.96), grain=0.016, glow=0.05, vignette=0.45, curve=0.12,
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

    def note(text, x, y, t_in=-5.0, size=190, align="center", style="grey", font="noteb", max_w=2 * LX - 120, **kw):
        return lab(text, x, y, size, font, style, t_in=t_in, align=align, track=0.03, max_w=max_w, anim="fade", **kw)

    def tlabel(text, cx, cy, size, t_in, rot=-2.0, seed=0, pad=0.5):
        """A strip of masking tape with marker lettering (years, short labels)."""
        w = tw(res, text, size, "mark") + size * 2 * pad
        it = add(Tape(cx, cy, w, size * 1.55, t_in, rot, "masking", seed, text, size, "mark", INK))
        film._labels.append(it)
        return it

    hold0 = math.ceil((dur - 0.6) * 30) / 30                     # the last 0.6 s hold the frame-0 key

    # ------------------------------------------------------------ word times
    t1_five, t1_proto, t1_james, t1_took = W(1, "Five"), W(1, "prototypes"), W(1, "James"), W(1, "took")
    t2_nineteen, t2_dust, t2_clog, t2_bag = W(2, "nineteen"), W(2, "dust"), W(2, "clogging"), W(2, "bag")
    t3_saw, t3_cyc, t3_idea, t3_spin, t3_out, t3_nobag = (W(3, "sawmill"), W(3, "cyclone"), W(3, "idea"), W(3, "spin"),
                                                          W(3, "out"), W(3, "no bag"))
    t4_first, t4_card, t4_tape = W(4, "first"), W(4, "cardboard"), W(4, "tape")
    t5_then, t5_proto, t5_after, t5_five, t5_failed = (W(5, "Then"), W(5, "prototype"), W(5, "after"), W(5, "Five"),
                                                       W(5, "failed"))
    t6_big, t6_makers, t6_no, t6_bags, t6_worth, t6_five, t6_europe = (W(6, "Big"), W(6, "makers"), W(6, "no"),
                                                                       W(6, "Bags"), W(6, "worth"), W(6, "five"),
                                                                       W(6, "Europe"))
    t7_nineteen, t7_small, t7_japan, t7_lic, t7_gf = (W(7, "nineteen"), W(7, "small"), W(7, "Japanese"),
                                                      W(7, "licensed"), W(7, "G-Force"))
    t8_sold, t8_nearly, t8_two, t8_each = W(8, "sold"), W(8, "nearly"), W(8, "two"), W(8, "each")
    t9_money, t9_helped, t9_own, t9_machine, t9_nineteen = (W(9, "money"), W(9, "helped"), W(9, "own"),
                                                            W(9, "machine"), W(9, "nineteen"))
    t10_four, t10_card, t10_store = W(10, "Fourteen"), W(10, "cardboard"), W(10, "store")
    t11_lesson, t11_fail, t11_small, t11_cheap, t11_lic, t11_big, t11_bet = (W(11, "Lesson"), W(11, "fail"),
                                                                             W(11, "small"), W(11, "cheap"),
                                                                             W(11, "license"), W(11, "big"),
                                                                             W(11, "bet"))
    t12_test, t12_rem = W(12, "test"), W(12, "remember")
    t_wide = L(12) + 0.05

    # ============================================================ the world
    wall = Wall()
    film.items[film.items.index(film.board)] = wall
    film.board = wall
    for i, cx in enumerate((XL, XR)):
        for j, y0 in enumerate((R0, R1, R2)):
            add(Sheet(cx, y0, seed=i * 3 + j + 1))
    add(Lamp(0.0, -1150.0))

    def box(cx, y0, y1, pad=90):
        return (cx - HPW - pad, y0 - pad, cx + HPW + pad, y1 + pad)

    # ============================================================ A: the hook (frame 0, lines 1, 12)
    xa, ya = XL, R0
    pitch_a = (2 * LX - 60) / F.BOX_COLS                          # 50 world px a box
    log_a = add(Log(xa - F.BOX_COLS * pitch_a / 2, ya + 320, F.BOX_COLS, F.BOX_FULL_ROWS, F.BOX_LAST_ROW, pitch_a,
                    pitch_a * 0.98, ink_a=0.72, str_a=0.72, lw_box=7.0, lw_str=7.5))
    add(Patch(xa - 1430, ya + 230, xa + 1430, ya + 1600, seed=11))
    lab("HOW DID", xa, ya + 820, 540, "mark", "ink", track=0.01)
    lab("DYSON START?", xa, ya + 1400, 540, "mark", "ink", track=0.01, max_w=2 * LX - 260)
    add(Halo(xa, ya + 2560, 1750, 760, 0.62))
    lab(F.PROTOTYPES_TXT, xa, ya + 2950, 1250, "fig", "fig", track=0.0, stroke=0.05, shadow=0.045,
        pulse=(t1_five - 0.02,), max_w=2 * LX - 120)
    add(Halo(xa, ya + 3440, 1400, 300, 0.55))
    lab("PROTOTYPES", xa, ya + 3560, 430, "mark", "paint", track=0.02, stroke=0.06, shadow=0.04,
        pulse=(t1_proto + 0.05,))
    tlabel(F.FROM_TXT + " \u00b7 DYSON", xa, ya + 3980, 175, -5.0, rot=-1.5, seed=2)
    lx_, ly_ = log_a.last_xy
    add(Halo(lx_ + 700, ly_ + 10, 760, 190, 0.55))
    lab(F.LAST_BOX_TXT + " WORKED", lx_ + 190, ly_ + 80, 230, "kal", "paint", rgb=GREEN_L, align="left",
        stroke=0.05, shadow=0.04)

    # ============================================================ B: 1979, the bag, the cyclone (lines 2, 3)
    xb, yb = XL, R1
    split_b = yb + 2650
    tlabel(F.START_TXT, xb - LX + 330, yb + 330, 300, t2_nineteen - 0.05, rot=-3.0, seed=5)
    bag = add(DustBag(xb - 700, yb + 1380, 1050, 1300, L(2) - 0.2, t2_dust, t2_bag + 0.35))
    lab("THE BAG", xb - 700, yb + 2300, 280, "mark", "ink", t_in=L(2) + 0.1, anim="fade")
    add(Gauge(xb + 820, yb + 1500, 560, L(2) + 0.05, t2_clog - 0.1, t2_bag + 0.45))
    lab("SUCTION", xb + 820, yb + 1890, 270, "mark", "ink", t_in=L(2) + 0.25, anim="fade")
    lab("HI", xb + 820 + 480, yb + 1640, 170, "noteb", "grey", t_in=L(2) + 0.25, anim="fade")
    lab("LO", xb + 820 - 480, yb + 1640, 170, "noteb", "red", t_in=L(2) + 0.25, anim="fade")
    lab("DUST CLOGS ITS PORES", xb + 820, yb + 2300, 250, "kal", "grey", t_in=t2_clog + 0.1, anim="wipe",
        max_w=1500)
    # B2: like a sawmill
    add(Ink([(wobbly(xb - LX + 80, split_b, xb + LX - 80, split_b + 8, 3, 10), -5.0, 0.0, 12, INK_G)], sound=None))
    lab("LIKE A SAWMILL", xb, split_b + 420, 320, "mark", "ink", t_in=t3_saw - 0.05, anim="wipe")
    cyc = add(Cyclone(xb - 620, split_b + 900, 950, 1280, t3_saw + 0.1, t3_cyc + 0.05))
    lab("DUST SPINS OUT", xb + 800, split_b + 1050, 260, "kal", "ink", t_in=t3_spin - 0.05, anim="wipe", max_w=1350)
    add(Arrow([(xb + 380, split_b + 1180), (xb + 140, split_b + 1600), (xb - 330, split_b + 2240)], t3_out - 0.1,
              width=26, head=100))
    lab("NO BAG", xb + 880, split_b + 2080, 430, "mark", "red", t_in=t3_nobag)
    sx = add(Strike("x", xb - 700, yb + 1380, 1200, 1400, t3_nobag + 0.08, width=58))
    sx.sfx = False                                  # a marker scrape here masked the word 'bag' in the mix

    # ============================================================ C: prototype #1, the log (lines 4, 5)
    xc, yc = XL, R2
    c1 = [lab("PROTOTYPE #1", xc, yc + 520, 360, "mark", "ink", t_in=L(4) - 0.15, anim="wipe"),
          add(Cone(xc - 640, yc + 860, 980, 960, t4_first - 0.1, tapes=(t4_card + 0.15, t4_tape - 0.05, t4_tape + 0.2))),
          lab("CARDBOARD", xc + 760, yc + 1120, 300, "mark", "ink", t_in=t4_card, anim="pop", max_w=1400),
          lab("+ GAFFER TAPE", xc + 760, yc + 1450, 280, "mark", "ink", t_in=t4_tape, anim="pop", max_w=1400),
          tlabel(F.START_TXT, xc + 760, yc + 1780, 210, t4_tape + 0.3, rot=2.0, seed=7)]
    for it in c1:                                  # the log has the sheet to itself while it is drawn (line 5)
        it.away = (L(5) + 0.15, t_wide + 0.25)
    split_c = yc + 2050
    add(Ink([(wobbly(xc - LX + 80, split_c, xc + LX - 80, split_c - 6, 5, 10), -5.0, 0.0, 12, INK_G)], sound=None))
    note("1 BOX = 1 PROTOTYPE", xc, split_c + 290, t_in=L(5) - 0.2, size=220, style="ink")
    pw_c = (2 * LX - 60) / F.BOX_COLS
    ph_c = 22.0
    log_c = add(Log(xc - F.BOX_COLS * pw_c / 2, split_c + 400, F.BOX_COLS, F.BOX_FULL_ROWS, F.BOX_LAST_ROW, pw_c,
                    ph_c, t_draw=t5_proto - 0.05, t_draw1=t5_five - 0.15, t_str=t5_five, t_str1=t5_failed + 0.15,
                    t_ring=t5_failed + 0.3, ink_a=0.85, str_a=0.95, lw_box=6.5, lw_str=6.5))
    gy = split_c + 400 + log_c.height()
    lxc, lyc = log_c.last_xy
    lab(F.LAST_BOX_TXT + " WORKED", lxc + 170, lyc + 70, 220, "kal", "green", t_in=t5_failed + 0.4,
        align="left", anim="wipe", z=75)
    add(Tape(xc, gy + 420, 2500, 520, t5_five - 0.08, -1.5, "masking", 9, sound="snip", z=74))
    lab(F.FAILED_TXT + " FAILED", xc, gy + 560, 380, "mark", "red", t_in=t5_five - 0.05, anim="pop",
        max_w=2300, z=75, sound="impact")

    # ============================================================ D: no, the bag market (line 6)
    xd, yd = XR, R2
    lab("LICENSE IT?", xd, yd + 640, 430, "mark", "ink", t_in=L(6) - 0.25, anim="wipe")
    lab("ALL THE MAJOR MAKERS:", xd, yd + 1080, 270, "kal", "ink", t_in=t6_big - 0.05, anim="wipe", max_w=2 * LX - 300)
    add(Stamp("NO", xd, yd + 1570, 560, t6_no - 0.02, rot=-9))
    note("PER DYSON", xd, yd + 2200, t_in=t6_no + 0.2, size=190, style="ink")
    split_d = yd + 2300
    add(Ink([(wobbly(xd - LX + 80, split_d, xd + LX - 80, split_d + 6, 7, 10), -5.0, 0.0, 12, INK_G)], sound=None))
    lab("EUROPE'S BAG MARKET", xd, split_d + 400, 300, "mark", "ink", t_in=t6_bags - 0.1, anim="wipe", max_w=2 * LX - 200)
    note(F.BAG_KEY_TXT, xd, split_d + 640, t_in=t6_bags, size=200, style="ink")
    bpw, bph = 290.0, 250.0
    add(Bags(xd - 10 * bpw / 2, split_d + 720, 10, F.BAGS, bpw, bph, t6_bags + 0.05, t6_five - 0.12))
    lab("OVER " + F.BAG_TXT, xd, split_d + 2460, 560, "fig", "fig", t_in=t6_worth, t_land=t6_five - 0.03,
        ph="OVER $???M", stroke=0.05, shadow=0.045, max_w=2 * LX - 200)
    note("EUROPE \u00b7 " + F.BAG_MARKET_ERA + " \u00b7 PER DYSON", xd, split_d + 2700, t_in=t6_five + 0.2, size=190,
         style="ink")

    # ============================================================ E: the G-Force, the price, the DC01 (lines 7, 8, 9)
    xe, ye = XR, R1
    tlabel(F.GFORCE_YEAR_TXT + " \u00b7 JAPAN", xe - LX + 640, ye + 360, 280, t7_nineteen - 0.05, rot=-2.5, seed=11)
    add(Vac(xe - 850, ye + 640, 2000, t7_small))
    lab("G-FORCE", xe + 600, ye + 1060, 420, "mark", "ink", t_in=t7_gf - 0.08, anim="pop", max_w=1500)
    lab("MADE UNDER LICENSE", xe + 600, ye + 1370, 240, "kal", "ink", t_in=t7_lic, anim="wipe", max_w=1500)
    lab("BY " + F.LICENSEE + ", JAPAN", xe + 600, ye + 1630, 240, "kal", "ink", t_in=t7_lic + 0.15, anim="wipe",
        max_w=1500)
    tag = add(PriceTag(xe - 330, ye + 2260, 1960, 700, t8_sold - 0.1, rot=-3.0, str_len=460))
    tx_ = xe - 330 + 700 * 0.55 + (1960 - 700 * 0.55) / 2
    film._labels.append(add(OnTag(tag, F.YEN_TXT + " EACH", tx_, ye + 2190, 250, "mark", "ink",
                                  t_in=t8_sold - 0.1, anim="fade", max_w=1350)))
    film._labels.append(add(OnTag(tag, "NEARLY " + F.USD_TXT, tx_, ye + 2480, 310, "mark", "red",
                                  t_in=t8_sold - 0.1, t_land=t8_two - 0.03, ph="NEARLY $?,???", max_w=1350,
                                  anim="fade")))
    note("AT THE TIME \u00b7 PER DYSON (FORTUNE, 2017)", xe + 650, ye + 2860, t_in=t8_two + 0.25, size=180,
         style="ink", max_w=1600)
    add(Arrow([(xe + 1250, ye + 2990), (xe + 1300, ye + 3350), (xe + 650, ye + 3560)], t9_money - 0.05, width=28,
              head=100))
    card = add(Card(xe - 1250, ye + 3350, xe + 500, ye + 4500, t9_own - 0.05, rot=-2.0, seed=1))
    film._labels.append(add(OnCard(card, "HIS OWN MACHINE", xe - 375, ye + 3700, 230, "mark", "ink",
                                   t_in=t9_own - 0.05, anim="fade", max_w=1550)))
    film._labels.append(add(OnCard(card, "DC01", xe - 375, ye + 4260, 520, "fig", "fig", rgb=WHITE,
                                   t_in=t9_own - 0.05, anim="fade", stroke=0.06, shadow=0.045)))
    tlabel(F.DC01_YEAR_TXT, xe + 880, ye + 3980, 300, t9_nineteen - 0.03, rot=4.0, seed=13)
    note("LICENSE MONEY + A BANK LOAN", xe, ye + 4800, t_in=t9_helped, size=220, style="ink", font="noteb")
    note(F.DC01_DAY_TXT, xe, ye + 5020, t_in=t9_machine, size=180, style="grey")

    # ============================================================ F: 14 years, the lesson (lines 10, 11)
    xf, yf = XR, R0
    rail_y = yf + 1150
    add(Tape(xf, rail_y, 2900, 150, L(10) - 0.2, 0.0, "gaffer", 21, sound="slide", grow=0.45))
    add(Cone(xf - 1150, rail_y - 690, 440, 440, L(10) - 0.1))
    mini = add(Card(xf + 880, rail_y - 620, xf + 1440, rail_y - 220, L(10) + 0.05, rot=3.0, seed=2))
    film._labels.append(add(OnCard(mini, "DC01", xf + 1160, rail_y - 330, 200, "fig", "fig", rgb=WHITE,
                                   t_in=L(10) + 0.05, anim="fade", stroke=0.06, shadow=0.045)))
    tlabel(F.START_TXT, xf - 1150, rail_y + 290, 230, L(10) - 0.05, rot=-2.0, seed=17)
    tlabel(F.DC01_YEAR_TXT, xf + 1160, rail_y + 290, 230, L(10) + 0.1, rot=2.0, seed=19)
    lab(F.YEARS_TXT, xf, yf + 2180, 720, "fig", "fig", t_in=t10_four - 0.04, anim="pop", stroke=0.05, shadow=0.045,
        max_w=2 * LX - 200, sound="impact")
    split_f = yf + 2480
    add(Ink([(wobbly(xf - LX + 80, split_f, xf + LX - 80, split_f + 6, 9, 10), -5.0, 0.0, 12, INK_G)], sound=None))
    lab("THE LESSON", xf, split_f + 430, 360, "mark", "ink", t_in=t11_lesson - 0.05, anim="wipe")
    sbx, sby = xf - 1250, split_f + 880
    add(Ink([(skia.Path().addRect(skia.Rect.MakeXYWH(sbx - 70, sby - 70, 140, 140)), t11_fail - 0.05, 0.25, 16, INK)]))
    add(Strike("line", sbx, sby, 190, 190, t11_fail + 0.15, width=18, dur=0.15))
    lab("SMALL, CHEAP TESTS", sbx + 190, sby + 105, 290, "mark", "ink", t_in=t11_small - 0.05, anim="wipe",
        align="left", max_w=2 * LX - 520)
    ltag = add(Card(xf - 1460, split_f + 1400, xf - 420, split_f + 1900, t11_lic - 0.08, rgb=(222, 190, 140), rot=-3.0,
                    seed=3))
    film._labels.append(add(OnCard(ltag, "LICENSE", xf - 940, split_f + 1620, 210, "mark", "ink", t_in=t11_lic - 0.08,
                                   anim="fade", max_w=900)))
    film._labels.append(add(OnCard(ltag, "MONEY", xf - 940, split_f + 1830, 210, "mark", "ink", t_in=t11_lic - 0.08,
                                   anim="fade", max_w=900)))
    add(Arrow([(xf - 350, split_f + 1660), (xf - 130, split_f + 1580), (xf + 80, split_f + 1660)], t11_lic + 0.25,
              width=26, head=90))
    bb = skia.Path().addRect(skia.Rect.MakeLTRB(xf + 180, split_f + 1220, xf + 1500, split_f + 2120))
    add(Ink([(bb, t11_big - 0.1, 0.35, 22, INK)]))
    lab("THE BIG", xf + 840, split_f + 1620, 300, "mark", "ink", t_in=t11_big - 0.02, anim="pop", max_w=1200)
    lab("BET", xf + 840, split_f + 1960, 300, "mark", "ink", t_in=t11_bet - 0.04, anim="pop", max_w=1200)
    note("EDUCATION, NOT FINANCIAL ADVICE", xf, split_f + 2520, t_in=t11_lesson + 0.2, size=190, style="ink")

    # ============================================================ camera
    def beat(t0, t1, bx, anchor="center", light=None, rot0=0.0, rot1=None, k1=1.012, strength=0.2, radius=None,
             light1=None):
        """Arrive on box bx at t0, then HOLD the same camera point to t1 while the zoom drifts by k1."""
        z = frame(t0, *bx, rot=rot0, light=light, strength=strength, radius=radius, anchor=anchor)
        k = [kk for kk in film.cam_keys if kk[0] == t0][-1]
        film.cam(t1, k[1], k[2], z * k1, rot0 if rot1 is None else rot1)
        lx, ly = light1 or light or ((bx[0] + bx[2]) / 2, (bx[1] + bx[3]) / 2)
        film.focus(t1, lx, ly, radius or 0.66 * FH / z, strength)
        return z

    a_box = box(XL, R0, R0 + PH)
    wide = (XL - HPW - 2400, -2600, XR + HPW + 2400, R2 + PH + 700)
    z0 = beat(0.0, E(1) - 0.05, a_box, rot0=-0.15, rot1=-0.08, k1=1.02, strength=0.14, light=(XL, R0 + 2600))
    beat(L(2) + 0.3, E(2) + 0.02, box(XL, R1, split_b), "top", (XL, R1 + 1400), 0.1, 0.06)
    beat(L(3) + 0.3, E(3) + 0.05, box(XL, R1, R1 + PH), "center", (XL, R1 + 3600), 0.05, 0.02, strength=0.2,
         radius=0.5 * FH / 0.7)
    beat(L(4) + 0.3, E(4) + 0.02, box(XL, R2, split_c), "top", (XL, R2 + 1300), -0.1, -0.06)
    beat(L(5) + 0.3, E(5) + 0.1, (XL - 1590, split_c + 60, XL + 1590, gy + 760), "center", (XL, gy - 900), -0.05,
         -0.02, strength=0.2)
    beat(L(6) + 0.35, t6_bags - 0.25, box(XR, R2, split_d), "top", (XR, R2 + 1300), 0.1, 0.06)
    beat(t6_bags + 0.1, E(6) + 0.1, box(XR, R2, R2 + PH), "center", (XR, R2 + 3600), 0.05, 0.02, strength=0.2,
         radius=0.5 * FH / 0.7)
    beat(L(7) + 0.3, E(8) + 0.05, box(XR, R1, R1 + 3000), "top", (XR, R1 + 1600), -0.1, -0.05)
    beat(L(9) + 0.25, E(9) + 0.1, box(XR, R1, R1 + PH), "center", (XR, R1 + 3800), -0.05, -0.02, strength=0.2,
         radius=0.5 * FH / 0.7)
    beat(L(10) + 0.3, E(10) + 0.02, box(XR, R0, split_f), "top", (XR, R0 + 1300), 0.1, 0.06)
    beat(L(11) + 0.3, E(11) + 0.1, box(XR, R0, R0 + PH), "center", (XR, R0 + 3600), 0.05, 0.02, strength=0.2,
         radius=0.5 * FH / 0.7)
    beat(t_wide + 0.5, t_wide + 0.95, wide, "center", (0, R1 + 2000), -0.08, -0.1, k1=1.02, strength=0.08,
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
    assert t_wide + 1.05 < t_A < hold[0] - 0.05, ("no room for the loop", t_wide, t_A, hold[0])
    for th_ in hold:
        w1 = wob(th_)
        film.cam_keys.append((th_, k0[1] + (w0[0] - w1[0]) / k0[3], k0[2] + (w0[1] - w1[1]) / k0[3], k0[3],
                              k0[4] + w0[2] - w1[2]))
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

    film.cue("impact", t1_five + 0.02, 0.12)
    film.cue("riser", L(7) - 0.7, 0.08, dur=1.0)
    film.cue("riser", L(10) - 0.6, 0.08, dur=0.9)
    auto = [x for x in film.all_cues() if x["type"] == "whoosh" and x["gain"] >= 0.3]
    film.auto_whoosh = False
    starts = [L(i) for i in sorted(doc.seg)]
    ends = [E(i) for i in sorted(doc.seg)]
    for x in auto:
        t_w, g_w = max(0.0, x["t"] - 0.08), round(min(0.4, 0.55 * x["gain"]), 2)
        for e in ends:                                    # ... and off the last word (a whoosh masked 'no bag')
            if t_w < e < t_w + 0.45:
                t_w = e - 0.02
        for s in starts:                                  # keep the whoosh off the first word of a line
            if t_w + 0.15 <= s <= t_w + 0.55:
                cand = max(0.0, s - 0.5)
                if any(cand < e < cand + 0.45 for e in ends):  # no room between two lines: stay, softer
                    g_w = min(g_w, 0.15)
                else:
                    t_w, g_w = cand, min(g_w, 0.3)
            elif t_w - 0.4 <= s < t_w + 0.15:
                g_w = min(g_w, 0.18)
        film.cue("whoosh", t_w, g_w)
    film._z0 = z0
    film._hits = dict(t0=0.0, l1=E(1) - 0.15, l2=E(2) - 0.05, l3=E(3), l4=E(4) - 0.05, l5=E(5), l6a=t6_bags - 0.3,
                      l6=E(6), l7=E(7) - 0.05, l8=E(8), l9=E(9), l10=E(10) - 0.05, l11=E(11), wide=t_wide + 0.9,
                      l12=t12_rem, end=dur - 0.2)
    film._timing_report = T.report()
    film._boxes = dict(A=a_box, WIDE=wide)
    return film
