"""153: WHY DID THE WII U FAIL? THEN SWITCH SHIPPED 157 MILLION.  Vertical Short (1080x1920) on this film's own world,
THE ARCADE SCREEN AFTER HOURS (make_board.py textures): one huge pixel screen at night, deep blue-black, a faint LED
cell matrix, a few twinkling pixel stars; every heading and figure is built from glowing square pixels (Press Start 2P
rasterised to cells: a bright face with a vertical arcade gradient, a top highlight, a hard drop shadow, a soft glow);
labels and sources in a CRT terminal face (VT323); retro window frames; generic pixel-art sprites (a CRT TV, a
tablet-style pad, a hybrid console with two side pads, a dock, two gloved hands, a slim console box); 1-million blocks;
a CRT scan-line finish.

  TRUE SCALE  1 block = 1 million consoles shipped (Nintendo IR, as of Sep 30, 2026): the Wii U's pile is 13.56
              blocks, the Switch's tower 157.20 blocks, 10 to a row, the fractions drawn as part-blocks.
  FIGURES     every figure comes from facts.py; a figure appears whole on its spoken word (a grey ???.??M placeholder
              before it), never rolling and never typed on part by part.
  Layout (x right, y down, world px; columns A x=0, B x=5000; rows every 5400):
      A1  the hook: question, 13.56M, the Wii U's 13.56 blocks, ???.??M -> 157.20M     1, 2, 12   (0, 0..4150)
      A2  2012: the TV and the tablet-style pad                                          3          (0, 5400..9450)
      A3  Iwata's words in a dialogue window; WII + PAD = ?                              4          (0, 10800..14800)
      A4  operating losses, two red bars; GAME OVER?                                     5          (0, 16200..19900)
      B4  CONTINUE? 2017: the hybrid in its dock under the TV, then in two hands         6, 7       (5000, 16200..20600)
      B3  HIGH SCORES: the Switch climbs past the DS                                     8          (5000, 10800..14750)
      B2  TO SCALE: the 157.20-block tower beside the 13.56-block pile; x11.6            9          (5000, 5400..9750)
      B1  FLOP = INFORMATION; the three-item menu; NOT FINANCIAL ADVICE                  10, 11     (5000, 0..4150)
Camera: A1 (frame 0) -> A2 -> A3 -> A4 -> B4 -> B3 -> B2 -> B1 -> the frame-0 key; the last 0.6 s hold it frame by
frame (handheld wobble cancelled, as in films 128-152). Every periodic motion (stars, blinks, the scan glow) has a whole
number of cycles over the loop, and every A1 item is back in its frame-0 state before the camera returns, so the last
frame is the first.
Resting frames keep lettering between 7 % and 64 % of the height and 5 % and 88 % of the width; Band redraws the empty
screen below 65.5 % and a dark fade above 6.1 % (captions, fixed lines, icons).
"""
import math
import pathlib
import sys

import numpy as np
import skia
from PIL import Image, ImageDraw, ImageFont

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "_kit"))                                    # films/_kit
sys.path.insert(0, str(HERE))                                                    # facts.py, make_board.py
import kit                                                                       # noqa: E402
import facts as F                                                                # noqa: E402
import make_board as BOARD                                                       # noqa: E402
from kit import Timing                                                           # noqa: E402
from engine import SAMPLING, Film, Item, ease_in_out, ease_out_back, ease_out_cubic, paint, ramp  # noqa: E402

# ------------------------------------------------------------------ the look
BG = BOARD.BG                     # the screen between the cells
DIM = (1, 1, 6)
WHITE = (236, 240, 255)
MUTE = (150, 162, 206)            # terminal grey-blue: sources, notes
LABEL = (205, 214, 245)           # labels
CYAN = (70, 220, 255)
MAGENTA = (255, 70, 170)
AMBER = (255, 196, 56)
RED = (255, 72, 84)
LIME = (140, 255, 120)
PH = (88, 96, 132)                # placeholder pixels
FRAME_C = (110, 190, 255)         # window frames

G_WHITE = [(255, 255, 255), (238, 242, 255), (184, 196, 246)]
G_AMBER = [(255, 240, 150), (255, 192, 52), (255, 116, 34)]
G_RED = [(255, 168, 180), (255, 74, 92), (206, 28, 74)]
G_CYAN = [(214, 250, 255), (80, 222, 255), (36, 132, 236)]
G_MAG = [(255, 182, 234), (255, 74, 176), (186, 40, 150)]
G_LIME = [(222, 255, 200), (140, 255, 120), (40, 200, 110)]
G_PH = [(120, 128, 164), (92, 100, 136), (70, 76, 108)]

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.08, 0.64        # a framed box sits between 8 % and 64 % of the height
LEFT_F, RIGHT_F = 0.06, 0.865    # ... and between 6 % and 86.5 % of the width

AX, BX = 0.0, 5000.0
R1, R2, R3, R4 = 0.0, 5400.0, 10800.0, 16200.0
LOOP = None                      # the delivered video's length (set in build_film)


def per(t, n, phase=0.0):
    """sin of n whole cycles over the loop (so the last frame matches the first)."""
    return math.sin(2 * math.pi * n * t / LOOP + phase)


# ------------------------------------------------------------------ helpers (as in films 120-152)
_CAP = {}


def cap_h(res, font, size):
    if font not in _CAP:
        f = res.font(font, 1000)
        _CAP[font] = -f.getPath(f.textToGlyphs("H")[0]).computeTightBounds().top() / 1000
    return _CAP[font] * size


def tw(res, text, size, font, track=0.0):
    f = res.font(font, size)
    return sum(f.getWidths(f.textToGlyphs(text))) + track * size * max(0, len(text) - 1)


def dtext(c, res, text, x, y, size, font, p, track=0.0, align="left"):
    total = tw(res, text, size, font, track)
    x0 = x - total / 2 if align == "center" else x - total if align == "right" else x
    f = res.font(font, size)
    if track == 0.0:
        c.drawString(text, x0, y, f, p)
    else:
        widths = f.getWidths(f.textToGlyphs(text))
        cx_ = x0
        for i, ch in enumerate(text):
            c.drawString(ch, cx_, y, f, p)
            cx_ += widths[i] + track * size
    return total


def fit(res, text, width, font, track=0.0, cap=None):
    s = width / max(1e-6, tw(res, text, 1000, font, track)) * 1000
    return min(s, cap) if cap else s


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
    if p is None:
        p = skia.Paint()
    p.setAntiAlias(False)
    x0 = math.floor((rect.left() - ox) / tw_) * tw_ + ox
    y0 = math.floor((rect.top() - oy) / th_) * th_ + oy
    y = y0
    while y < rect.bottom():
        x = x0
        while x < rect.right():
            c.drawImageRect(img, skia.Rect.MakeXYWH(x, y, tw_, th_), SAMPLING, p)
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


def pop_scale(t, t0, dur=0.24, k=0.12):
    """A press-in: 1+k -> 1 with a small overshoot."""
    if t < t0:
        return 1.0 + k
    u = min(1.0, (t - t0) / dur)
    return 1.0 + k * (1 - ease_out_back(u, 2.2))


def bump(t, t0, rise=0.06, decay=0.5):
    """0 -> 1 at t0 + rise -> back to 0 over decay."""
    if t < t0:
        return 0.0
    if t < t0 + rise:
        return (t - t0) / rise
    return max(0.0, 1 - (t - t0 - rise) / decay)


def blink_on(t, t0, on=0.42, off=0.26):
    """Arcade blink from t0: on for `on` s, off for `off` s, repeating."""
    if t < t0:
        return 0.0
    u = (t - t0) % (on + off)
    return 1.0 if u < on else 0.0


# ------------------------------------------------------------------ items: the screen
class Screen(Item):
    """The board: the screen's cell matrix (grid.png) and the stars. empty=True: the same without the stars' bright
    ones (the caption band)."""
    z = -100
    STAR = 460.0

    def __init__(self):
        super().__init__(-5.0, None, None, False)

    def draw(self, c, res, t, empty=False):
        v = res.view
        c.drawRect(v, paint(BG, 1.0))
        tile_rect(c, tex(res, "grid", 1024), v, BOARD.GRID_W)
        s = self.STAR
        i0, i1 = int(math.floor(v.left() / s)), int(math.ceil(v.right() / s))
        j0, j1 = int(math.floor(v.top() / s)), int(math.ceil(v.bottom() / s))
        cell = BOARD.GRID_CELL
        p = skia.Paint(AntiAlias=False)
        for j in range(j0, j1):
            for i in range(i0, i1):
                k = i * 7919 + j * 104729
                if hsh(k, 1) > 0.30:
                    continue
                x = (i + 0.15 + 0.7 * hsh(k, 2)) * s
                y = (j + 0.15 + 0.7 * hsh(k, 3)) * s
                x = math.floor(x / cell) * cell - cell * 0.25       # snapped to the matrix: a lit cell (cells centred on k * cell)
                y = math.floor(y / cell) * cell - cell * 0.25
                big = hsh(k, 4) > 0.86
                if empty and big:
                    continue
                n = 1 + int(hsh(k, 5) * 3)
                tw_ = 0.5 + 0.5 * per(t, n, hsh(k, 6) * 6.283)
                a = (0.10 + 0.22 * tw_) if not big else (0.18 + 0.4 * tw_)
                rgb = (180, 200, 255) if hsh(k, 7) > 0.3 else (255, 190, 230)
                p.setColor(col(rgb, 255 * a))
                h = cell * 0.5
                c.drawRect(skia.Rect.MakeXYWH(x, y, h, h), p)
                if big:
                    p.setColor(col(rgb, 255 * a * 0.45))
                    c.drawRect(skia.Rect.MakeXYWH(x - h, y, h, h), p)
                    c.drawRect(skia.Rect.MakeXYWH(x + h, y, h, h), p)
                    c.drawRect(skia.Rect.MakeXYWH(x, y - h, h, h), p)
                    c.drawRect(skia.Rect.MakeXYWH(x, y + h, h, h), p)


class It(Item):
    """Item with an AWAY window: away = (t_leave, t_back) fades it out from t_leave and brings it back from t_back;
    dim = (t, k) multiplies it by k from t on."""
    away = None
    dim = None

    def fade(self, t):
        k = 1.0 if self.t_out is None else 1 - ramp(t, self.t_out, 0.3)
        if self.away:
            t0, t1 = self.away
            if t >= t0:
                k *= ramp(t, t1, 0.3) if (t1 is not None and t >= t1) else 1 - ramp(t, t0, 0.3)
        if self.dim:
            k *= 1 - (1 - self.dim[1]) * ramp(t, self.dim[0], 0.5)
        return k


# ------------------------------------------------------------------ pixel cells (Press Start 2P, 8 x 8 grid)
_CELLS = {}


def cells_of(text):
    """[(col, row, char_index)] of the lit pixels of `text` in Press Start 2P at its native 8 px grid."""
    if text not in _CELLS:
        f = ImageFont.truetype(str(HERE / "fonts" / "pixel.ttf"), 8)
        w = len(text) * 8 + 2
        im = Image.new("L", (w, 10), 0)
        d = ImageDraw.Draw(im)
        d.fontmode = "1"
        d.text((0, 0), text, font=f, fill=255)
        a = np.array(im) > 127
        _CELLS[text] = [(cx, cy, cx // 8) for cy in range(a.shape[0]) for cx in range(a.shape[1]) if a[cy, cx]]
    return _CELLS[text]


def cells_w(text):
    return len(text) * 8 - 1


def cell_paths(cells, x0, y0, P, gap=0.12, upto=None):
    """Three paths for lit cells: faces (rounded squares), highlights (top strips), shadows (same squares)."""
    face, hi = skia.Path(), skia.Path()
    g = P * gap
    r = P * 0.16
    for (cx, cy, ci) in cells:
        if upto is not None and ci >= upto:
            continue
        x, y = x0 + cx * P + g / 2, y0 + cy * P + g / 2
        s = P - g
        face.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, s, s), r, r))
        hi.addRect(skia.Rect.MakeXYWH(x + s * 0.12, y + s * 0.08, s * 0.76, s * 0.18))
    return face, hi


class Pix(It):
    """Pixel-cell lettering. lines: one string or a list; (x, y) = anchor (align) and TOP of the first line; P = cell
    size (world px); grad = top-to-bottom face colours (one per line, or one for all). A figure lands whole: ph (the
    placeholder, grey) from t_in until each t of `land` = [(t_on, t_off or None)], then the figure (flash + press-in);
    after t_off the placeholder again. type_on = seconds to type the text on, char by char (digit-free text only).
    blink = t0: arcade blink from t0. pulse: emphasis bumps."""
    z = 70

    def __init__(self, lines, x, y, P, grad=None, t_in=-5.0, align="center", lh=10, ph=None, land=None,
                 type_on=0.0, blink=None, pulse=(), t_out=None, away=None, dim=None, glow=0.55, sound=True,
                 gain=0.12, z=None, lit=(), glow_rgb=None):
        super().__init__(t_in, t_out, z, sound)
        self.lines = [lines] if isinstance(lines, str) else list(lines)
        self.ph = ([ph] if isinstance(ph, str) else list(ph)) if ph is not None else None
        self.x, self.y, self.P, self.align, self.lh = x, y, P, align, lh
        g = grad or G_WHITE
        self.grads = g if isinstance(g[0][0], (tuple, list)) else [g] * len(self.lines)
        self.land, self.type_on, self.blink, self.pulse = land, type_on, blink, pulse
        self.away, self.dim, self.glow, self.gain, self.lit = away, dim, glow, gain, lit
        self.glow_rgb = glow_rgb
        if type_on:
            assert not any(ch.isdigit() for s in self.lines for ch in s), "figures land whole, never typed on"
        self._paths = {}

    def width(self, lines=None):
        return max(cells_w(s) for s in (lines or self.lines)) * self.P

    def height(self):
        return ((len(self.lines) - 1) * self.lh + 7) * self.P

    def line_x0(self, s):
        w = cells_w(s) * self.P
        return self.x - (w / 2 if self.align == "center" else w if self.align == "right" else 0)

    def box(self):
        w = self.width(self.lines + (self.ph or []))
        x0 = self.x - (w / 2 if self.align == "center" else w if self.align == "right" else 0)
        return x0, self.y, x0 + w, self.y + self.height()

    def bounds(self, res):
        x0, y0, x1, y1 = self.box()
        m = self.P * 4 + 400
        return skia.Rect.MakeLTRB(x0 - m, y0 - m, x1 + m, y1 + m)

    def cues(self):
        out = []
        if self.land:
            for (a, b) in self.land:
                if a > 0:
                    out.append(("pop", a, self.gain + 0.06, {}))
        elif self.t_in > 0:
            out.append(("click" if self.type_on else "pop", self.t_in, self.gain * 0.8, {}))
        return out

    def state(self, t):
        """(lines, grads, t_swap, placeholder?) at t."""
        if self.land is None:
            return self.lines, self.grads, None, False
        for (a, b) in self.land:
            if t >= a and (b is None or t < b):
                return self.lines, self.grads, a, False
        if self.ph is None:
            return None
        sw = max([b for (a, b) in self.land if b is not None and t >= b] or [None]) if any(
            b is not None and t >= b for (a, b) in self.land) else None
        return self.ph, [G_PH] * len(self.ph), sw, True

    def paths(self, lines, upto):
        key = (tuple(lines), upto)
        if key not in self._paths:
            out = []
            for i, s in enumerate(lines):
                x0 = self.line_x0(s)
                y0 = self.y + i * self.lh * self.P
                out.append(cell_paths(cells_of(s), x0, y0, self.P, upto=upto) + (x0, y0))
            self._paths[key] = out
        return self._paths[key]

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or (self.t_in > 0 and t < self.t_in):
            return
        if self.blink is not None:
            a *= blink_on(t, self.blink)
            if a <= 0.01:
                return
        st = self.state(t)
        if st is None:
            return
        lines, grads, swap, is_ph = st
        upto = None
        if self.type_on and self.t_in > 0 and not is_ph:
            n = max(len(s) for s in lines)
            upto = int(n * ramp(t, self.t_in, self.type_on)) + 1
        P = self.P
        x0, y0, x1, y1 = self.box()
        cx_, cy_ = (x0 + x1) / 2, (y0 + y1) / 2
        sc, flash = 1.0, 0.0
        t0 = swap if swap is not None else (self.t_in if (self.t_in > 0 and not self.type_on) else None)
        if t0 is not None and t < t0 + 0.4 and not is_ph:
            sc = pop_scale(t, t0, 0.22, 0.10)
            flash = bump(t, t0, 0.03, 0.32)
            a *= ramp(t, t0, 0.04)
        elif t0 is not None and is_ph and swap is not None:
            a *= ramp(t, t0, 0.15)
        for tp in self.pulse:
            if tp <= t < tp + 0.34:
                sc *= 1 + 0.05 * math.sin(math.pi * (t - tp) / 0.34)
        g_lit = max([bump(t, tl, 0.06, 0.7) for tl in self.lit] or [0.0])
        c.save()
        if sc != 1.0:
            c.translate(cx_, cy_); c.scale(sc, sc); c.translate(-cx_, -cy_)
        ps = self.paths(lines, upto)
        if is_ph:
            a *= 0.78
        for (face, hi, lx0, ly0), gr in zip(ps, grads):
            mid = gr[1]
            if self.glow > 0 and not is_ph:
                gp = paint(self.glow_rgb or mid, min(1.0, (self.glow + 0.5 * g_lit) * a), blur=P * 1.1)
                gp.setBlendMode(skia.BlendMode.kScreen)
                c.drawPath(face, gp)
            c.save(); c.translate(P * 0.2, P * 0.26)
            c.drawPath(face, paint((0, 0, 0), 0.75 * a))
            c.restore()
            fp = lin(0, ly0, 0, ly0 + 7 * P, [gr[0], gr[1], gr[2]], [0.0, 0.45, 1.0])
            fp.setAlphaf(a)
            c.drawPath(face, fp)
            c.drawPath(hi, paint((255, 255, 255), (0.30 if not is_ph else 0.12) * a))
            if flash > 0.01 or g_lit > 0.01:
                c.drawPath(face, paint((255, 255, 255), min(1.0, 0.85 * flash + 0.35 * g_lit) * a))
        c.restore()


# ------------------------------------------------------------------ terminal lettering (VT323)
class Term(It):
    """CRT terminal type (VT323): labels, sources, the quote. (x, y) = anchor and BASELINE. appear: 'rise' (fades up)
    or 'type' (char by char over type_s; digit-free text only). bold: a thin same-colour stroke."""
    z = 70

    def __init__(self, text, x, y, size, rgb=LABEL, t_in=-5.0, align="center", appear="rise", type_s=0.4,
                 t_out=None, away=None, dim=None, bold=0.035, glow=0.35, max_w=None, sound=True, gain=0.06,
                 cursor=False, track=0.02, z=None, blink=None, lit=()):
        super().__init__(t_in, t_out, z, sound)
        self.lit = lit
        self.text, self.x, self.y, self.size, self.rgb = text, x, y, size, rgb
        self.align, self.appear, self.type_s, self.away, self.dim = align, appear, type_s, away, dim
        self.bold, self.glow, self.max_w, self.gain, self.cursor, self.track = bold, glow, max_w, gain, cursor, track
        self.blink = blink
        if appear == "type":
            assert not any(ch.isdigit() for ch in text), "figures land whole, never typed on"

    def sz(self, res):
        if self.max_w:
            return min(self.size, self.max_w / max(1e-6, tw(res, self.text, 1000, "term", self.track)) * 1000)
        return self.size

    def wbox(self, res):
        s = self.sz(res)
        w = tw(res, self.text, s, "term", self.track)
        x0 = self.x - (w / 2 if self.align == "center" else w if self.align == "right" else 0)
        return x0, self.y - cap_h(res, "term", s) * 1.1, x0 + w, self.y + s * 0.18

    def bounds(self, res):
        x0, y0, x1, y1 = self.wbox(res)
        return skia.Rect.MakeLTRB(x0 - 500, y0 - 500, x1 + 500, y1 + 500)

    def cues(self):
        if self.t_in <= 0:
            return []
        return [("click" if self.appear == "type" else "pop", self.t_in, self.gain, {})]

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or (self.t_in > 0 and t < self.t_in):
            return
        if self.blink is not None:
            a *= blink_on(t, self.blink)
            if a <= 0.01:
                return
        s = self.sz(res)
        text = self.text
        dy = 0.0
        if self.t_in > 0:
            if self.appear == "type":
                n = int(len(text) * ramp(t, self.t_in, self.type_s) + 0.999)
                text = text[:n]
            else:
                a *= ramp(t, self.t_in, 0.18)
                dy = (1 - ease_out_cubic(ramp(t, self.t_in, 0.28))) * s * 0.25
        if not text:
            return
        w_full = tw(res, self.text, s, "term", self.track)
        x0 = self.x - (w_full / 2 if self.align == "center" else w_full if self.align == "right" else 0)
        y = self.y + dy
        g_lit = max([bump(t, tl, 0.05, 0.6) for tl in self.lit] or [0.0])
        if self.glow > 0 or g_lit > 0:
            gp = paint(self.rgb, min(1.0, (self.glow + 0.9 * g_lit)) * a, blur=s * (0.12 + 0.1 * g_lit))
            gp.setBlendMode(skia.BlendMode.kScreen)
            dtext(c, res, text, x0, y, s, "term", gp, self.track)
        dtext(c, res, text, x0 + s * 0.04, y + s * 0.06, s, "term", paint((0, 0, 0), 0.8 * a, blur=s * 0.02), self.track)
        if self.bold:
            sp = paint(self.rgb, a, stroke=s * self.bold)
            sp.setStrokeJoin(skia.Paint.kMiter_Join)
            dtext(c, res, text, x0, y, s, "term", sp, self.track)
        dtext(c, res, text, x0, y, s, "term", paint(self.rgb, a), self.track)
        if self.cursor and (self.appear == "type"):
            done = ramp(t, self.t_in, self.type_s) >= 1
            if not done or blink_on(t, self.t_in + self.type_s, 0.35, 0.35) > 0:
                wx = tw(res, text, s, "term", self.track) + s * 0.08
                ch = cap_h(res, "term", s)
                c.drawRect(skia.Rect.MakeXYWH(x0 + wx, y - ch, s * 0.42, ch), paint(self.rgb, 0.85 * a))


# ------------------------------------------------------------------ window frames
def notched(x0, y0, x1, y1, q):
    """A rectangle with stepped (pixel) corners, step q."""
    p = skia.Path()
    pts = [(x0 + 2 * q, y0), (x1 - 2 * q, y0), (x1 - 2 * q, y0 + q), (x1 - q, y0 + q), (x1 - q, y0 + 2 * q), (x1, y0 + 2 * q),
           (x1, y1 - 2 * q), (x1 - q, y1 - 2 * q), (x1 - q, y1 - q), (x1 - 2 * q, y1 - q), (x1 - 2 * q, y1),
           (x0 + 2 * q, y1), (x0 + 2 * q, y1 - q), (x0 + q, y1 - q), (x0 + q, y1 - 2 * q), (x0, y1 - 2 * q),
           (x0, y0 + 2 * q), (x0 + q, y0 + 2 * q), (x0 + q, y0 + q), (x0 + 2 * q, y0 + q)]
    p.moveTo(*pts[0])
    for pt in pts[1:]:
        p.lineTo(*pt)
    p.close()
    return p


class Window(It):
    """A retro window: dark glass inside a double pixel frame with stepped corners; opens from its middle line."""
    z = 20

    def __init__(self, x, y, w, h, t_in=-5.0, rgb=FRAME_C, t_out=None, away=None, q=40.0, sound=True):
        super().__init__(t_in, t_out, None, sound)
        self.x, self.y, self.w, self.h, self.rgb, self.away, self.q = x, y, w, h, rgb, away, q

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w / 2 - 600, self.y - self.h / 2 - 600, self.x + self.w / 2 + 600,
                                  self.y + self.h / 2 + 600)

    def cues(self):
        return [("slide", self.t_in, 0.08, {})] if self.t_in > 0 else []

    def open_k(self, t):
        return 1.0 if self.t_in <= 0 else ease_out_cubic(ramp(t, self.t_in, 0.28))

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or (self.t_in > 0 and t < self.t_in):
            return
        k = self.open_k(t)
        q = self.q
        w, h = self.w, max(q * 5, self.h * k)
        x0, y0, x1, y1 = self.x - w / 2, self.y - h / 2, self.x + w / 2, self.y + h / 2
        add_glow(c, self.x, self.y, max(w, h) * 0.62, self.rgb, 0.10 * a, sy=h / max(w, h))
        outer = notched(x0, y0, x1, y1, q)
        c.drawPath(outer, paint((0, 0, 0), 0.55 * a, blur=q * 1.5))
        c.save(); c.clipPath(outer, skia.ClipOp.kIntersect, True)
        gp = skia.Paint(); gp.setAlphaf(a)
        tile_rect(c, tex(res, "glass", 1024), skia.Rect.MakeLTRB(x0, y0, x1, y1), BOARD.GLASS_W, p=gp)
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), lin(0, y0, 0, y1, [(30, 60, 140, int(40 * a)), (0, 0, 0, 0)]))
        c.restore()
        fr = paint(self.rgb, a, stroke=q)
        fr.setStrokeJoin(skia.Paint.kMiter_Join); fr.setStrokeCap(skia.Paint.kButt_Cap)
        c.drawPath(notched(x0 + q / 2, y0 + q / 2, x1 - q / 2, y1 - q / 2, q), fr)
        inner = paint(shade(self.rgb, 0.55), a, stroke=q * 0.4)
        inner.setStrokeJoin(skia.Paint.kMiter_Join); inner.setStrokeCap(skia.Paint.kButt_Cap)
        c.drawPath(notched(x0 + q * 1.9, y0 + q * 1.9, x1 - q * 1.9, y1 - q * 1.9, q * 0.8), inner)
        c.drawPath(notched(x0 + q / 2, y0 + q / 2, x1 - q / 2, y1 - q / 2, q),
                   paint((255, 255, 255), 0.18 * a, stroke=q * 0.25))


# ------------------------------------------------------------------ pixel-art sprites
def canvas(w, h):
    return [["."] * w for _ in range(h)]


def rect(g, x0, y0, x1, y1, ch):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            if 0 <= y < len(g) and 0 <= x < len(g[0]):
                g[y][x] = ch


def put(g, pts, ch):
    for (x, y) in pts:
        if 0 <= y < len(g) and 0 <= x < len(g[0]):
            g[y][x] = ch


def tv_grid():
    g = canvas(26, 22)
    put(g, [(8, 0), (9, 1), (10, 2), (11, 3), (17, 0), (16, 1), (15, 2), (14, 3)], "a")
    rect(g, 0, 4, 25, 19, "b")
    put(g, [(0, 4), (25, 4), (0, 19), (25, 19)], ".")
    rect(g, 1, 5, 24, 5, "B")
    rect(g, 2, 6, 18, 17, "k")
    rect(g, 3, 7, 17, 16, "s")
    put(g, [(3, 7), (17, 7), (3, 16), (17, 16)], "k")
    for x in range(4, 17):                                   # the picture: hills and a sun (lit only when on)
        hgt = int(1.6 + 1.4 * math.sin(x * 0.7) + (1 if 8 <= x <= 12 else 0))
        rect(g, x, 16 - hgt, x, 15, "h")
    rect(g, 13, 9, 14, 10, "u")
    rect(g, 20, 7, 22, 9, "n")
    rect(g, 20, 11, 22, 13, "n")
    for y in (15, 17):
        rect(g, 20, y, 23, y, "g")
    rect(g, 3, 20, 5, 21, "b")
    rect(g, 20, 20, 22, 21, "b")
    return g


def pad_grid():
    g = canvas(36, 17)
    rect(g, 0, 1, 35, 15, "p")
    put(g, [(0, 1), (1, 1), (0, 2), (35, 1), (34, 1), (35, 2), (0, 15), (1, 15), (0, 14), (35, 15), (34, 15), (35, 14)], ".")
    rect(g, 3, 16, 8, 16, "p")
    rect(g, 27, 16, 32, 16, "p")
    rect(g, 2, 2, 33, 2, "P")
    rect(g, 9, 3, 26, 14, "k")
    rect(g, 10, 4, 25, 13, "s")
    for x in range(11, 25):
        hgt = int(1.4 + 1.2 * math.sin(x * 0.8 + 1.0))
        rect(g, x, 13 - hgt, x, 12, "h")
    rect(g, 21, 6, 22, 7, "u")
    rect(g, 3, 4, 5, 6, "t")
    rect(g, 3, 10, 5, 10, "d"); rect(g, 4, 9, 4, 11, "d")
    rect(g, 30, 9, 32, 11, "t")
    put(g, [(31, 3), (30, 4), (32, 4), (31, 5)], "r")
    put(g, [(7, 13), (28, 13)], "d")
    return g


def hybrid_grid():
    g = canvas(34, 14)
    rect(g, 0, 0, 5, 13, "L")
    put(g, [(0, 0), (1, 0), (0, 1), (0, 13), (1, 13), (0, 12)], ".")
    rect(g, 6, 0, 6, 13, "q")
    rect(g, 7, 0, 26, 13, "k")
    rect(g, 8, 1, 25, 12, "s")
    for x in range(9, 25):
        hgt = int(1.5 + 1.3 * math.sin(x * 0.75 + 0.4))
        rect(g, x, 12 - hgt, x, 11, "h")
    rect(g, 21, 3, 22, 4, "u")
    rect(g, 27, 0, 27, 13, "q")
    rect(g, 28, 0, 33, 13, "R")
    put(g, [(33, 0), (32, 0), (33, 1), (33, 13), (32, 13), (33, 12)], ".")
    rect(g, 2, 2, 3, 3, "t")
    put(g, [(2, 7), (1, 8), (3, 8), (2, 9)], "d")
    put(g, [(30, 2), (29, 3), (31, 3), (30, 4)], "d")
    rect(g, 30, 8, 31, 9, "t")
    return g


def dock_grid():
    g = canvas(30, 7)
    rect(g, 0, 1, 29, 6, "o")
    put(g, [(0, 1), (29, 1)], ".")
    rect(g, 1, 2, 28, 2, "O")
    rect(g, 4, 1, 25, 1, "o")
    rect(g, 12, 4, 17, 4, "l")
    return g


def hand_grid(right=False):
    rows = ["..www...",
            ".wwwww..",
            "wwwwwww.",
            "wwwwwwww",
            "wwwwwwww",
            "wwwwwww.",
            ".wwwwww.",
            ".wwwwww.",
            "..wwww..",
            "..WWWW.."]
    g = [list(r[::-1] if right else r) for r in rows]
    return g


def box_grid():
    g = canvas(18, 6)
    rect(g, 0, 0, 17, 5, "p")
    put(g, [(0, 0), (17, 0), (0, 5), (17, 5)], ".")
    rect(g, 1, 1, 16, 1, "P")
    rect(g, 3, 3, 11, 3, "d")
    rect(g, 14, 3, 15, 3, "l")
    return g


SPR_BASE = {"a": (150, 160, 200), "b": (58, 64, 104), "B": (96, 104, 156), "k": (16, 18, 30), "n": (150, 160, 210),
            "g": (30, 34, 56), "p": (206, 212, 232), "P": (248, 250, 255), "t": (64, 70, 96), "d": (82, 88, 116),
            "r": (100, 106, 136), "L": (255, 86, 176), "R": (64, 208, 255), "q": (10, 12, 22), "o": (56, 60, 92),
            "O": (92, 98, 140), "l": (120, 255, 140), "w": (240, 240, 250), "W": (176, 182, 210)}
SCREEN_OFF = (26, 34, 64)
SCREEN_ON = (110, 210, 255)
HILL_ON = (60, 200, 120)
SUN_ON = (255, 220, 90)


class Sprite(It):
    """A pixel-art sprite: grid rows of palette chars, centred on (x, y), cell q world px. screen = [(t_on, t_off)]
    windows when its screen is lit. moves = [(t0, dur, x, y, q)] glides (ease in-out) to a new centre and cell size."""
    z = 40

    def __init__(self, grid, x, y, q, t_in=-5.0, t_out=None, away=None, screen=(), moves=(), pal=None, appear=0.25,
                 sound=True, gain=0.08, z=None, clip_below=None):
        super().__init__(t_in, t_out, z, sound)
        self.g = grid
        self.x, self.y, self.q = x, y, q
        self.away, self.screen, self.moves, self.appear, self.gain = away, screen, list(moves), appear, gain
        self.pal = dict(SPR_BASE, **(pal or {}))
        self.clip_below = clip_below
        self.h, self.w = len(grid), len(grid[0])
        self._paths = {}
        chars = {}
        for r, row in enumerate(grid):
            for cc, ch in enumerate(row):
                if ch != ".":
                    chars.setdefault(ch, []).append((cc, r))
        self.chars = chars

    def at(self, t):
        x, y, q = self.x, self.y, self.q
        for (t0, dur, nx, ny, nq) in self.moves:
            if t >= t0:
                u = ease_in_out(ramp(t, t0, dur))
                x, y, q = x + (nx - x) * u, y + (ny - y) * u, q + (nq - q) * u
        return x, y, q

    def bounds(self, res):
        xs = [self.x] + [m[2] for m in self.moves]
        ys = [self.y] + [m[3] for m in self.moves]
        qm = max([self.q] + [m[4] for m in self.moves])
        hw, hh = self.w * qm / 2 + 600, self.h * qm / 2 + 600
        return skia.Rect.MakeLTRB(min(xs) - hw, min(ys) - hh, max(xs) + hw, max(ys) + hh)

    def cues(self):
        out = [("pop", self.t_in, self.gain, {})] if self.t_in > 0 else []
        for (t0, dur, *_r) in self.moves:
            out.append(("slide", t0, 0.07, {}))
        return out

    def lit(self, t):
        return max([ramp(t, a, 0.12) * (1 - (ramp(t, b, 0.2) if b is not None else 0.0)) for (a, b) in self.screen] or [0.0])

    def color(self, ch, lit):
        if ch == "s":
            return mix(SCREEN_OFF, SCREEN_ON, lit)
        if ch == "h":
            return mix(SCREEN_OFF, HILL_ON, lit)
        if ch == "u":
            return mix(SCREEN_OFF, SUN_ON, lit)
        return self.pal[ch]

    def local_paths(self):
        if not self._paths:
            for ch, cells in self.chars.items():
                face, hi = skia.Path(), skia.Path()
                for (cx, cy) in cells:
                    face.addRect(skia.Rect.MakeXYWH(cx + 0.04, cy + 0.04, 0.92, 0.92))
                    hi.addRect(skia.Rect.MakeXYWH(cx + 0.1, cy + 0.06, 0.8, 0.16))
                self._paths[ch] = (face, hi)
            allp = skia.Path()
            for ch, (face, _hi) in self._paths.items():
                allp.addPath(face)
            self._all = allp
        return self._paths

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or (self.t_in > 0 and t < self.t_in):
            return
        sc = 1.0
        if self.t_in > 0 and self.appear:
            a *= ramp(t, self.t_in, 0.12)
            sc = pop_scale(t, self.t_in, self.appear, 0.12)
        x, y, q = self.at(t)
        q *= sc
        lit = self.lit(t)
        paths = self.local_paths()
        c.save()
        if self.clip_below is not None:
            c.clipRect(skia.Rect.MakeLTRB(x - 1e5, y - 1e5, x + 1e5, self.clip_below))
        c.translate(x - self.w * q / 2, y - self.h * q / 2)
        c.scale(q, q)
        c.save(); c.translate(0.22, 0.3)
        c.drawPath(self._all, paint((0, 0, 0), 0.7 * a))
        c.restore()
        if lit > 0.01 and "s" in paths:
            gp = paint(SCREEN_ON, 0.55 * lit * a, blur=1.6)
            gp.setBlendMode(skia.BlendMode.kScreen)
            c.drawPath(paths["s"][0], gp)
        for ch, (face, hi) in paths.items():
            c.drawPath(face, paint(self.color(ch, lit), a))
            c.drawPath(hi, paint((255, 255, 255), 0.16 * a))
        c.restore()


# ------------------------------------------------------------------ blocks (1 block = 1 million consoles)
def block_paths(items, B):
    """items: [(x, y, wfrac)] block top-left corners; three paths: faces, light edges, dark edges."""
    face, lite, dark = skia.Path(), skia.Path(), skia.Path()
    g = B * 0.08
    e = B * 0.14
    for (x, y, wf) in items:
        w = (B - g) * wf
        s = B - g
        x += g / 2; y += g / 2
        face.addRect(skia.Rect.MakeXYWH(x, y, w, s))
        lite.addRect(skia.Rect.MakeXYWH(x, y, w, e))
        lite.addRect(skia.Rect.MakeXYWH(x, y, min(e, w), s))
        dark.addRect(skia.Rect.MakeXYWH(x, y + s - e, w, e))
        if wf >= 0.999:
            dark.addRect(skia.Rect.MakeXYWH(x + w - e, y, e, s))
    return face, lite, dark


class Pile(It):
    """n blocks (n may end in a fraction: a part-block) stacked `cols` to a row from base_y up, left edge x0.
    t_build: rows drop in one after another over dur (None = there from the start)."""
    z = 40

    def __init__(self, x0, base_y, n, B, cols, rgb, t_build=None, dur=0.9, t_out=None, away=None, sound=True,
                 gain=0.1, z=None, horizontal=False, waves=()):
        super().__init__(-5.0 if t_build is None else t_build, t_out, z, sound)
        self.waves = waves
        self.x0, self.base_y, self.n, self.B, self.cols, self.rgb = x0, base_y, n, B, cols, rgb
        self.t_build, self.dur, self.away, self.gain, self.horizontal = t_build, dur, away, gain, horizontal
        full = int(math.floor(n + 1e-9))
        self.cells = []
        for i in range(full + (1 if n - full > 1e-9 else 0)):
            wf = 1.0 if i < full else n - full
            r, cidx = (0, i) if horizontal else (i // cols, i % cols)
            self.cells.append((r, cidx, wf))
        self.rows = max(r for r, _c, _w in self.cells) + 1
        self._static = None

    def top_y(self):
        return self.base_y - (self.n / self.cols if not self.horizontal else 1) * self.B

    def height(self):
        return self.base_y - (self.base_y - math.ceil(self.n / self.cols) * self.B)

    def bounds(self, res):
        w = (self.n if self.horizontal else self.cols) * self.B
        h = (1 if self.horizontal else math.ceil(self.n / self.cols)) * self.B
        return skia.Rect.MakeLTRB(self.x0 - 600, self.base_y - h - 3 * self.B - 600, self.x0 + w + 600, self.base_y + 600)

    def cues(self):
        if self.t_build is None or self.t_build <= 0:
            return []
        return [("ticks", self.t_build, self.gain, {})]

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or (self.t_build is not None and t < self.t_build):
            return
        B = self.B
        building = self.t_build is not None and t < self.t_build + self.dur + 0.3
        if not building and self._static is not None:
            face, lite, dark = self._static
        else:
            items = []
            for (r, cidx, wf) in self.cells:
                dy = 0.0
                if self.t_build is not None:
                    t_r = self.t_build + (r / max(1, self.rows - 1)) * self.dur * 0.8 if self.rows > 1 else self.t_build
                    if self.horizontal:
                        t_r = self.t_build + (cidx / max(1, len(self.cells) - 1)) * self.dur * 0.8
                    if t < t_r:
                        continue
                    u = ramp(t, t_r, 0.2)
                    dy = -(1 - ease_out_cubic(u)) * B * 2.5
                items.append((self.x0 + cidx * B, self.base_y - (r + 1) * B + dy, wf))
            face, lite, dark = block_paths(items, B)
            if not building:
                self._static = (face, lite, dark)
        c.save(); c.translate(B * 0.12, B * 0.16)
        c.drawPath(face, paint((0, 0, 0), 0.6 * a))
        c.restore()
        gp = paint(self.rgb, 0.35 * a, blur=B * 0.5)
        gp.setBlendMode(skia.BlendMode.kScreen)
        c.drawPath(face, gp)
        c.drawPath(face, paint(self.rgb, a))
        c.drawPath(lite, paint(mix(self.rgb, (255, 255, 255), 0.55), a))
        c.drawPath(dark, paint(shade(self.rgb, 0.55), a))
        for tw_ in self.waves:
            if not (tw_ <= t < tw_ + 0.08 * len(self.cells) + 0.6):
                continue
            for i, (r, cidx, wf) in enumerate(self.cells):
                k = bump(t, tw_ + 0.07 * i, 0.05, 0.4)
                if k > 0.01:
                    x, y = self.x0 + cidx * B + B * 0.04, self.base_y - (r + 1) * B + B * 0.04
                    rr = skia.Rect.MakeXYWH(x, y, (B * 0.92) * wf, B * 0.92)
                    gp2 = paint((255, 255, 255), 0.55 * k * a, blur=B * 0.35)
                    gp2.setBlendMode(skia.BlendMode.kScreen)
                    c.drawRect(rr, gp2)
                    c.drawRect(rr, paint((255, 255, 255), 0.45 * k * a))


class Bar(It):
    """A horizontal bar of pixel blocks from x0, `frac` of w_full long, cell = h / rows; fills left to right."""
    z = 40

    def __init__(self, x0, y, w_full, h, frac, rgb, t_in, dur=0.45, rows=4, sound=True, gain=0.1, t_track=None):
        super().__init__(t_in if t_track is None else min(t_in, t_track), None, None, sound)
        self.t_fill, self.t_track = t_in, t_track
        self.x0, self.y, self.w_full, self.h, self.frac, self.rgb, self.dur, self.rows = x0, y, w_full, h, frac, rgb, dur, rows
        self.gain = gain

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 500, self.y - 500, self.x0 + self.w_full + 500, self.y + self.h + 500)

    def cues(self):
        return [("ticks", self.t_fill, self.gain, {})] if self.t_fill > 0 else []

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or t < self.t_in:
            return
        B = self.h / self.rows
        L = self.w_full * self.frac
        if self.t_track is not None:                       # the empty track: a dim dotted outline of the bar
            ka = a * ramp(t, self.t_track, 0.2)
            tp = paint(shade(self.rgb, 0.7), 0.8 * ka, stroke=B * 0.16)
            tp.setPathEffect(skia.DashPathEffect.Make([B * 0.5, B * 0.5], 0))
            c.drawRect(skia.Rect.MakeXYWH(self.x0, self.y, L, self.h), tp)
            c.drawRect(skia.Rect.MakeXYWH(self.x0 - B * 0.35, self.y - B * 0.4, B * 0.18, self.h + B * 0.8), paint(LABEL, 0.8 * ka))
        if t < self.t_fill:
            return
        u = ease_out_cubic(ramp(t, self.t_fill, self.dur))
        n_cols = L / B
        shown = n_cols * u
        items = []
        for ci in range(int(math.ceil(shown - 1e-9))):
            wf = min(1.0, shown - ci)
            for r in range(self.rows):
                items.append((self.x0 + ci * B, self.y + r * B, wf))
        face, lite, dark = block_paths(items, B)
        c.save(); c.translate(B * 0.12, B * 0.16)
        c.drawPath(face, paint((0, 0, 0), 0.6 * a))
        c.restore()
        gp = paint(self.rgb, 0.4 * a, blur=B * 0.6)
        gp.setBlendMode(skia.BlendMode.kScreen)
        c.drawPath(face, gp)
        c.drawPath(face, paint(self.rgb, a))
        c.drawPath(lite, paint(mix(self.rgb, (255, 255, 255), 0.5), a))
        c.drawPath(dark, paint(shade(self.rgb, 0.55), a))
        # the rail: where zero is
        c.drawRect(skia.Rect.MakeXYWH(self.x0 - B * 0.35, self.y - B * 0.4, B * 0.18, self.h + B * 0.8), paint(LABEL, 0.8 * a))


class Cursor(It):
    """A pixel arrow cursor that hops to (x, y) points at times [(t, x, y)]."""
    z = 72

    def __init__(self, hops, P, rgb=AMBER, t_in=-5.0, sound=True):
        super().__init__(t_in, None, None, sound)
        self.hops, self.P, self.rgb = hops, P, rgb

    def bounds(self, res):
        xs = [h[1] for h in self.hops]; ys = [h[2] for h in self.hops]
        return skia.Rect.MakeLTRB(min(xs) - 900, min(ys) - 900, max(xs) + 900, max(ys) + 900)

    def cues(self):
        return [("tick", h[0], 0.1, {}) for h in self.hops if h[0] > 0]

    def draw(self, c, res, t):
        if t < self.hops[0][0]:
            return
        x, y = self.hops[0][1], self.hops[0][2]
        for (th, hx, hy) in self.hops[1:]:
            if t >= th:
                u = ease_out_cubic(ramp(t, th, 0.16))
                x, y = x + (hx - x) * u, y + (hy - y) * u
        a = ramp(t, self.hops[0][0], 0.1)
        x += self.P * 0.4 * (0.5 + 0.5 * math.sin(t * 9.0))
        P = self.P
        face = skia.Path()
        for i in range(4):                                  # a 4-step pixel triangle pointing right
            face.addRect(skia.Rect.MakeXYWH(x + i * P, y - (3.5 - i) * P, P * 0.9, (7 - 2 * i) * P * 0.98))
        c.save(); c.translate(P * 0.2, P * 0.26); c.drawPath(face, paint((0, 0, 0), 0.7 * a)); c.restore()
        gp = paint(self.rgb, 0.5 * a, blur=P); gp.setBlendMode(skia.BlendMode.kScreen)
        c.drawPath(face, gp)
        c.drawPath(face, paint(self.rgb, a))


# ------------------------------------------------------------------ frame furniture (screen space)
class Band(Item):
    """Bottom (top=False): from y down, the screen again, empty and darkened, so the captions and the fixed lines sit
    on a plain surface and nothing of the story shows through. Top (top=True): a dark fade (the player's icons)."""
    z = 95

    def __init__(self, board, y, top, soft=0.022):
        super().__init__(-5.0, None, None, False)
        self.board, self.y, self.top, self.soft = board, y, top, soft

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
        if not self.top:
            c.save(); c.clipRect(r); c.setMatrix(m)
            self.board.draw(c, res, t, empty=True)
            c.restore()
            c.drawRect(r, lin(0, y0, 0, H, [(0, 0, 0, 120), (0, 0, 0, 170), (0, 0, 0, 200)], [0.0, 0.3, 1.0]))
        else:
            c.drawRect(r, paint((0, 0, 0), 0.55))
        mk = lin(0, y0, 0, y1, [(0, 0, 0, 0), (0, 0, 0, 255)])
        mk.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(skia.Rect.MakeLTRB(0, min(y0, y1), W, max(y0, y1)), mk)
        c.restore()
        c.restore()


class Disclaimer(Item):
    """The fixed lines just under the scene, all film long."""
    z = 97

    def __init__(self, lines, frac_y=0.684, size_frac=0.0165, gap=0.024):
        super().__init__(-5.0, None, None, False)
        self.lines, self.fy, self.fs, self.gap = lines, frac_y, size_frac, gap

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, H = size.width(), size.height()
        c.save(); c.resetMatrix()
        fs = min([H * self.fs] + [fit(res, s, 0.78 * W, "term", 0.02) for s in self.lines])
        for i, s in enumerate(self.lines):
            x, y = 0.465 * W, H * (self.fy + i * self.gap)
            dtext(c, res, s, x, y, fs, "term", paint((0, 0, 0), 0.85, blur=fs * 0.25), 0.02, "center")
            dtext(c, res, s, x, y, fs, "term", paint((214, 222, 246), 0.92), 0.02, "center")
        c.restore()


class Scanlines(Item):
    """The CRT finish: fine dark scan lines over the frame and a soft bright band rolling down twice a loop."""
    z = 99

    def __init__(self):
        super().__init__(-5.0, None, None, False)

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, H = size.width(), size.height()
        c.save(); c.resetMatrix()
        pitch = max(2, int(round(H / 480)))
        p = skia.Paint(AntiAlias=False, Color=col((0, 0, 0), 26))
        y = pitch // 2
        while y < H:
            c.drawRect(skia.Rect.MakeXYWH(0, y, W, max(1, pitch // 2)), p)
            y += pitch
        u = (t / LOOP * 2) % 1.0
        yb = -0.2 * H + u * 1.4 * H
        c.drawRect(skia.Rect.MakeLTRB(0, yb - 0.08 * H, W, yb + 0.08 * H),
                   lin(0, yb - 0.08 * H, 0, yb + 0.08 * H, [(150, 190, 255, 0), (150, 190, 255, 7), (150, 190, 255, 0)]))
        c.restore()


# ------------------------------------------------------------------ the film
def build_film(doc):
    global LOOP
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    # the delivered video has round(dur * fps) - 3 frames (the AAC mux's -shortest drops the last three)
    LOOP = (round(dur * 30) - 3) / 30
    BOARD.make()
    look = dict(board="night.png", bg=BG, grade=(0.99, 1.0, 1.02), grain=0.014, glow=0.30, vignette=0.55, curve=0.10,
                dim=DIM)
    film = Film(dur, fps=30, look=look)
    kit.use_look("night")
    film.fade_in, film.fade_out = 0.0, 0.0                       # the last frame IS the first frame
    film.room_tone = [[0, dur]]
    add = film.add
    film._frames = []
    film._labels = []
    res = doc.res()

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.14, zmax=1.6, radius=None):
        """Camera key that frames the world box x0..x1, y0..y1 between LEFT_F..RIGHT_F and TOP_F..BOT_F."""
        zw, zh = (RIGHT_F - LEFT_F) * FW / (x1 - x0), (BOT_F - TOP_F) * FH / (y1 - y0)
        z = min(zmax, zw, zh) * k
        film._frames.append((round(t, 2), round(zw, 3), round(zh, 3)))
        cx = (x0 + x1) / 2 + (0.5 - (LEFT_F + RIGHT_F) / 2) * FW / z
        cy = (y0 + y1) / 2 + (0.5 - (TOP_F + BOT_F) / 2) * FH / z
        film.cam(t, cx, cy, z, rot)
        lx, ly = light or ((x0 + x1) / 2, (y0 + y1) / 2)
        film.focus(t, lx, ly, radius or 0.7 * FH / z, strength)
        return z

    def pix(*a, **kw):
        it = add(Pix(*a, **kw))
        film._labels.append(it)
        return it

    def term(*a, **kw):
        it = add(Term(*a, **kw))
        film._labels.append(it)
        return it

    hold0 = math.ceil((dur - 0.6) * 30) / 30                     # the last 0.6 s hold the frame-0 key

    # ------------------------------------------------------------ word times
    t1_thirteen, t1_every, t1_shipped = W(1, "Thirteen"), W(1, "every"), W(1, "shipped")
    t2_next, t2_one, t2_million = W(2, "next"), W(2, "one"), W(2, "million")
    t3_launched, t3_twenty, t3_touch = W(3, "launched"), W(3, "twenty"), W(3, "touchscreen")
    t4_pres, t4_some, t4_wii, t4_pad = W(4, "president"), W(4, "some"), W(4, "Wii"), W(4, "pad")
    t5_losses, t5_first, t5_two, t5_years = W(5, "losses"), W(5, "first"), W(5, "two"), W(5, "years")
    t6_twenty, t6_switch = W(6, "twenty"), W(6, "Switch")
    t7_plug, t7_tv, t7_pick, t7_play = W(7, "plug"), W(7, "TV"), W(7, "pick"), W(7, "play")
    t8_shipped, t8_more, t8_ds = W(8, "shipped"), W(8, "more"), W(8, "DS")
    t9_eleven, t9_wii = W(9, "eleven"), W(9, "Wii")
    t10_flop, t10_info = W(10, "flop"), W(10, "information")
    t11_find, t11_fix, t11_keep, t11_best = W(11, "Find"), W(11, "fix"), W(11, "keep"), W(11, "best")

    # ============================================================ the world
    scr = Screen()
    film.items[film.items.index(film.board)] = scr
    film.board = scr

    # ============================================================ A1: the hook, lines 1, 2, 12
    q_P = 46.0
    pix(F.Q_TXT[0].split(" ")[0] + " " + F.Q_TXT[0].split(" ")[1], AX, 60, q_P, G_WHITE)          # WHY DID
    pix("THE WII U", AX, 60 + 10 * q_P, q_P, G_WHITE)
    pix("FAIL?", AX, 60 + 20 * q_P, q_P, G_MAG, pulse=(t1_shipped,))
    assert " ".join(["WHY DID", "THE WII U", "FAIL?"]) == " ".join(F.Q_TXT)
    a_num_y = 1560.0
    pix(F.WIIU_TXT, AX, a_num_y, 70.0, G_AMBER, pulse=(t1_thirteen + 0.02,), lit=(t1_thirteen + 0.02,))
    term(F.WIIU_SUB_TXT, AX, a_num_y + 7 * 70 + 270, 250, LABEL)
    a_row_y = a_num_y + 7 * 70 + 380
    BW = 222.0
    a_row_x0 = AX - F.WIIU_BLOCKS * BW / 2
    add(Pile(a_row_x0, a_row_y + BW, F.WIIU_BLOCKS, BW, 20, CYAN, horizontal=True, waves=(t1_every - 0.05,)))
    term(F.BLOCK_TXT, AX, a_row_y + BW + 200, 170, MUTE)
    a_sw_y = a_row_y + BW + 520
    term(F.NEXT_TXT, AX, a_sw_y, 250, LABEL, lit=(t2_next - 0.02,))
    t_unland = L(11)                                             # back to the frame-0 placeholder, off screen
    sw_num = pix(F.SWITCH_TXT, AX, a_sw_y + 120, 60.0, G_RED, ph="???.??M", land=[(t2_one - 0.03, t_unland)])
    term(F.NEXT_SUB_TXT + "  " + F.MID + "  NINTENDO IR", AX, a_sw_y + 120 + 7 * 60 + 250, 175, MUTE)
    a1_bot = a_sw_y + 120 + 7 * 60 + 300
    bA1 = (AX - 1720.0, 0.0, AX + 1720.0, a1_bot)

    # ============================================================ A2: 2012, the TV and the pad, line 3
    y2 = R2
    pix(F.LAUNCH_YEAR_TXT, AX, y2, 90.0, G_CYAN, land=[(t3_twenty - 0.03, None)], ph="????")
    pix(F.LAUNCH_TXT, AX, y2 + 7 * 90 + 200, 28.0, G_WHITE, t_in=L(3) - 0.25, type_on=0.35)
    term(F.LAUNCH_SUB_TXT, AX, y2 + 7 * 90 + 200 + 7 * 28 + 250, 215, MUTE, t_in=t3_launched)
    tv_a = add(Sprite(tv_grid(), AX - 860, y2 + 2120, 50.0, t_in=L(3) - 0.3, screen=[(t3_touch + 0.1, None)]))
    pad_a = add(Sprite(pad_grid(), AX + 310, y2 + 3420, 78.0, t_in=L(3) - 0.15, screen=[(t3_touch - 0.03, None)]))
    a2_bot = y2 + 3420 + 17 * 78 / 2 + 60
    bA2 = (AX - 1720.0, y2 - 60, AX + 1720.0, a2_bot)

    # ============================================================ A3: Iwata's words, line 4
    y3 = R3
    wn_h = 2950.0
    add(Window(AX, y3 + wn_h / 2, 3440, wn_h, t_in=L(4) - 0.3))
    qs = 300.0
    q_x0 = AX - 1500
    t_q0, t_q1 = L(4) + 0.02, E(4) - 0.1
    nq = sum(len(s) for s in F.QUOTE_TXT)
    acc = 0
    for i, s in enumerate(F.QUOTE_TXT):
        t_a = t_q0 + (t_q1 - t_q0) * acc / nq
        t_b = t_q0 + (t_q1 - t_q0) * (acc + len(s)) / nq
        acc += len(s)
        term(s, q_x0, y3 + 560 + i * 345, qs, WHITE, t_in=t_a, appear="type", type_s=max(0.05, t_b - t_a),
             align="left", cursor=(i == len(F.QUOTE_TXT) - 1), sound=(i == 0), bold=0.03)
    term("\u2014 " + F.QUOTE_WHO_TXT, q_x0, y3 + 560 + 5 * 345 + 120, 205, AMBER, t_in=t4_some, align="left")
    term(F.QUOTE_SRC_TXT, q_x0, y3 + 560 + 5 * 345 + 360, 165, MUTE, t_in=t4_some + 0.1, align="left")
    # WII + PAD = ?
    pic_y = y3 + wn_h + 560
    add(Sprite(box_grid(), AX - 1330, pic_y + 90, 34.0, t_in=t4_wii - 0.05))
    term("WII", AX - 1330, pic_y + 17 * 34 / 2 + 230, 190, LABEL, t_in=t4_wii)
    pix("+", AX - 830, pic_y - 3.5 * 46, 46.0, G_WHITE, t_in=t4_wii + 0.1)
    add(Sprite(pad_grid(), AX - 20, pic_y, 34.0, t_in=t4_pad - 0.05))
    term("PAD", AX - 20, pic_y + 17 * 34 / 2 + 230, 190, LABEL, t_in=t4_pad)
    pix("=", AX + 830, pic_y - 3.5 * 46, 46.0, G_WHITE, t_in=t4_pad + 0.1)
    pix("?", AX + 1330, pic_y - 3.5 * 70, 70.0, G_AMBER, t_in=t4_pad + 0.2, pulse=(t4_pad + 0.7, t4_pad + 1.3))
    a3_bot = pic_y + 17 * 34 / 2 + 300
    bA3 = (AX - 1720.0, y3 - 40, AX + 1720.0, a3_bot)

    # ============================================================ A4: the losses, line 5
    y4 = R4
    pix(F.LOSS_HEAD_TXT, AX, y4, 29.0, G_WHITE, t_in=L(5) - 0.3, type_on=0.4)
    bx0, bw_full, bh = AX - 1500.0, 3200.0, 340.0
    rows4 = [(F.LOSS13_SUB_TXT, F.LOSS13_TXT, F.LOSS13_B, t5_losses - 0.05), (F.LOSS14_SUB_TXT, F.LOSS14_TXT, F.LOSS14_B, t5_two - 0.05)]
    for i, (sub, val, b, t_b) in enumerate(rows4):
        ry = y4 + 560 + i * 1290
        term(sub, bx0, ry, 215, LABEL, t_in=L(5) - 0.1 + 0.12 * i, align="left")
        add(Bar(bx0, ry + 90, bw_full, bh, b / F.LOSS14_B, RED, t_b, t_track=L(5) - 0.1 + 0.12 * i))
        pix(val, bx0, ry + 90 + bh + 130, 38.0, G_RED, t_in=t_b + 0.3, align="left")
    assert abs(rows4[0][2] / F.LOSS14_B - 36.4 / 46.4) < 1e-9                 # the bars keep the true ratio
    v2_bot = y4 + 560 + 1290 + 90 + bh + 130 + 7 * 38
    term(F.LOSS_SRC_TXT, bx0, v2_bot + 260, 165, MUTE, t_in=t5_two + 0.4, align="left")
    t_go = E(5) + 0.08
    go_y = v2_bot + 560
    pix(F.GAMEOVER_TXT, AX, go_y, 40.0, G_MAG, t_in=t_go, blink=t_go, sound=True)
    a4_bot = go_y + 7 * 40 + 60
    bA4 = (AX - 1720.0, y4 - 60, AX + 1720.0, a4_bot)

    # ============================================================ B4: 2017, dock and hands, lines 6-7
    yb4 = R4
    t_cont = E(5) + 0.3
    pix(F.CONTINUE_TXT, BX, yb4, 40.0, G_AMBER, t_in=t_cont, blink=t_cont, t_out=E(6) - 0.1)
    yr_top = yb4 + 480
    pix(F.SWITCH_YEAR_TXT, BX, yr_top, 90.0, G_MAG, land=[(t6_twenty - 0.03, None)], ph="????", t_in=t_cont)
    yr_bot = yr_top + 7 * 90
    lab_y = yr_bot + 290
    term(F.SWITCH_NAME_TXT + "  " + F.MID + "  " + F.SWITCH_DATE_TXT, BX, lab_y, 245, LABEL, t_in=t6_switch)
    tq = 48.0
    tvx, tvy = BX - 760, lab_y + 300 + 11 * tq
    floor_y = tvy + 11 * tq
    add(Sprite(tv_grid(), tvx, tvy, tq, t_in=L(6) - 0.2, screen=[(t7_tv - 0.03, t7_pick + 0.15)]))
    dqx = BX + 960
    add(Sprite(dock_grid(), dqx, floor_y - 3.5 * 26, 26.0, t_in=L(6) - 0.2, z=39, appear=0.0))
    add(Floor(tvx + 13 * tq - 20, dqx - 15 * 26, floor_y - 2.2 * 26, L(6) - 0.2, q=26.0, rgb=(70, 78, 120)))
    hy_dock = floor_y - 186.0
    hx_hand, hy_hand, hq_hand = BX + 60, floor_y + 950, 50.0
    add(Sprite(hybrid_grid(), dqx, hy_dock - 430, 26.0, t_in=L(6) - 0.1,
               moves=[(t7_plug - 0.08, 0.35, dqx, hy_dock, 26.0), (t7_pick - 0.05, 0.55, hx_hand, hy_hand, hq_hand)],
               screen=[(t7_pick + 0.3, None)], z=38))
    hand_dx = 34 * hq_hand / 2 + 2.6 * hq_hand
    add(Sprite(hand_grid(False), hx_hand - hand_dx, hy_hand + 2.2 * hq_hand, hq_hand, t_in=t7_pick + 0.35, z=41))
    add(Sprite(hand_grid(True), hx_hand + hand_dx, hy_hand + 2.2 * hq_hand, hq_hand, t_in=t7_pick + 0.35, z=41))
    pix(F.TV_TXT, dqx, tvy - 260, 20.0, G_CYAN, t_in=t7_tv, type_on=0.3)
    hands_bot = hy_hand + 2.2 * hq_hand + 5 * hq_hand
    pix(F.HANDS_TXT, hx_hand, hands_bot + 110, 22.0, G_MAG, t_in=t7_play - 0.05, type_on=0.35)
    src4_y = hands_bot + 110 + 7 * 22 + 270
    term(F.SWITCH_SRC_TXT, BX, src4_y, 165, MUTE, t_in=t7_play + 0.2)
    bB4a = (BX - 1720.0, yb4 - 60, BX + 1720.0, floor_y + 80)
    bB4b = (BX - 1720.0, yr_top - 60, BX + 1720.0, src4_y + 70)

    # ============================================================ B3: high scores, line 8
    yb3 = R3
    wn3_h = 3900.0
    add(Window(BX, yb3 + wn3_h / 2, 3440, wn3_h, t_in=L(8) - 0.35, rgb=(255, 196, 90)))
    pix(F.HI_HEAD_TXT, BX, yb3 + 230, 34.0, G_AMBER, t_in=L(8) - 0.2, type_on=0.35)
    term(F.HI_SUB_TXT, BX, yb3 + 230 + 7 * 34 + 260, 205, LABEL, t_in=L(8) - 0.1)
    slot_y0, slot_dy = yb3 + 980, 720.0
    rank_txt = ["1ST", "2ND", "3RD"]
    for i, rk in enumerate(rank_txt):
        pix(rk, BX - 1560, slot_y0 + i * slot_dy + 90, 36.0, G_WHITE if i else G_AMBER, align="left", t_in=L(8) - 0.1)
    t_climb = t8_more - 0.3                                     # the old entries step down, then the Switch slides in
    add(Score(BX - 520, slot_y0, slot_dy, "DS", F.DS_TXT, [(0, -5.0), (1, t_climb)], CYAN, G_CYAN, L(8) - 0.05))
    add(Score(BX - 520, slot_y0, slot_dy, "GAME BOY", F.m(F.GAMEBOY), [(1, -5.0), (2, t_climb)], LIME, G_LIME,
              L(8) - 0.05))
    add(Score(BX - 520, slot_y0, slot_dy, "SWITCH", F.SWITCH_TXT, [(0, -5.0)], RED, G_RED, t_climb + 0.38,
              enter=2400.0))
    pix(F.HI_NEW_TXT, BX, slot_y0 + 3 * slot_dy + 60, 30.0, G_MAG, t_in=t8_ds - 0.05, blink=t8_ds + 0.6)
    term(F.HI_SRC_TXT, BX, yb3 + wn3_h - 230, 160, MUTE, t_in=t8_ds, max_w=3000)
    b3_bot = yb3 + wn3_h + 40
    bB3 = (BX - 1720.0, yb3 - 40, BX + 1720.0, b3_bot)

    # ============================================================ B2: to scale, line 9
    yb2 = R2
    pix(F.SCALE_HEAD_TXT, BX, yb2, 40.0, G_WHITE, t_in=L(9) - 0.5, type_on=0.3)
    term(F.BLOCK_TXT, BX, yb2 + 7 * 40 + 260, 205, LABEL, t_in=L(9) - 0.4)
    base_y = yb2 + 3700.0
    PB = 148.0
    sw_x0, wu_x0 = BX + 170, BX - 1650
    t_tower = L(9) - 0.12
    add(Pile(wu_x0, base_y, F.WIIU_BLOCKS, PB, F.ROW, CYAN, t_build=L(9) - 0.45, dur=0.15))
    tower = add(Pile(sw_x0, base_y, F.SWITCH_BLOCKS, PB, F.ROW, RED, t_build=t_tower, dur=0.8))
    add(Floor(BX - 1720, BX + 1720, base_y, L(9) - 0.5))
    term(F.WIIU_LBL_TXT, wu_x0 + 5 * PB, base_y + 270, 230, CYAN, t_in=L(9) - 0.45)
    pix(F.WIIU_TXT, wu_x0 + 5 * PB, base_y + 380, 22.0, G_CYAN, t_in=L(9) - 0.45)
    term(F.SWITCH_LBL_TXT, sw_x0 + 5 * PB, base_y + 270, 230, RED, t_in=t_tower + 0.6)
    pix(F.SWITCH_TXT, sw_x0 + 5 * PB, base_y + 380, 22.0, G_RED, t_in=t_tower + 0.6)
    pix(F.RATIO_TXT, wu_x0 + 5 * PB, base_y - 1500, 38.0, G_AMBER, land=[(t9_eleven - 0.03, None)], ph="\u00d7??.?",
        t_in=t_tower + 0.3)
    term(F.SRC_UNITS_TXT, BX, base_y + 380 + 7 * 22 + 250, 165, MUTE, t_in=t9_wii)
    b2_bot = base_y + 380 + 7 * 22 + 300
    bB2 = (BX - 1720.0, yb2 - 60, BX + 1720.0, b2_bot)
    bB2t = (BX - 1720.0, tower.base_y - 16 * PB - 400, BX + 1720.0, b2_bot)

    # ============================================================ B1: the lesson, lines 10-11
    yb1 = R1
    pix(F.LESSON_HEAD_TXT, BX, yb1 + 80, 38.0, G_WHITE, t_in=t10_flop - 0.1)
    pix(F.LESSON_HEAD2_TXT, BX, yb1 + 80 + 10 * 38, 38.0, G_LIME, t_in=t10_info - 0.03)
    head_bot = yb1 + 80 + 17 * 38
    wn1_y0 = head_bot + 330
    wn1_h = 2650.0
    add(Window(BX, wn1_y0 + wn1_h / 2, 3440, wn1_h, t_in=E(10) - 0.05, rgb=(140, 255, 150)))
    ms = 300.0
    mx = BX - 1000
    items = [((F.RULES_TXT[0], F.RULES_TXT[1]), t11_find - 0.04), ((F.RULES_TXT[2],), t11_fix - 0.04),
             ((F.RULES_TXT[3], F.RULES_TXT[4]), t11_keep - 0.04)]
    yy = wn1_y0 + 520
    hops = []
    for k, (ls, t_sel) in enumerate(items):
        for j, s in enumerate(ls):
            term(s, mx, yy + j * 330, ms, WHITE, t_in=t_sel, align="left", appear="type", type_s=0.3,
                 sound=(j == 0))
        pix(str(k + 1), mx - 250, yy - 7 * 30 + 10, 30.0, G_LIME, t_in=t_sel)
        hops.append((t_sel - 0.02, mx - 470, yy - 100))
        yy += 330 * len(ls) + 200
    add(Cursor(hops, 26.0, AMBER))
    term(F.NFA_TXT, BX, wn1_y0 + wn1_h - 190, 190, AMBER, t_in=t11_best + 0.2, bold=0.05)
    b1_bot = wn1_y0 + wn1_h + 40
    bB1a = (BX - 1720.0, yb1, BX + 1720.0, head_bot + 200)
    bB1 = (BX - 1720.0, yb1 + 20, BX + 1720.0, b1_bot)

    # ============================================================ camera
    bA1b = (AX - 1720.0, a_num_y - 200, AX + 1720.0, a1_bot)
    bA2p = (pad_a.x - 34 * 78 / 2 - 260, pad_a.y - 17 * 78 / 2 - 900, pad_a.x + 34 * 78 / 2 + 200, pad_a.y + 17 * 78 / 2 + 120)
    z0 = frame(0.0, *bA1, rot=-0.1)
    frame(t1_every, *bA1, rot=-0.08, k=1.012)
    frame(E(1) + 0.1, *bA1, rot=-0.06, k=1.02)
    frame(t2_one + 0.35, *bA1, rot=-0.03, k=1.022, light=(AX, a_sw_y))
    frame(E(2) + 0.25, *bA1, rot=-0.01, k=1.025, light=(AX, a_sw_y))
    frame(L(3) + 0.35, *bA2, rot=0.1)
    frame(t3_touch + 0.05, *bA2, rot=0.08, k=1.015)
    frame(E(3) + 0.2, *bA2, rot=0.06, k=1.025, light=(pad_a.x, pad_a.y))
    frame(L(4) + 0.4, *bA3, rot=-0.08)
    frame(t4_wii, *bA3, rot=-0.06, k=1.015)
    frame(E(4) + 0.15, *bA3, rot=-0.05, k=1.025)
    frame(L(5) + 0.35, *bA4, rot=0.08)
    frame(t5_two + 0.2, *bA4, rot=0.06, k=1.015)
    frame(E(5) + 0.35, *bA4, rot=0.05, k=1.03, light=(AX, bA4[3] - 400))
    frame(L(6) + 0.25, *bB4a, rot=-0.08)
    frame(E(6) + 0.1, *bB4a, rot=-0.06, k=1.015)
    frame(t7_tv + 0.2, *bB4b, rot=0.06)
    frame(t7_pick + 0.6, *bB4b, rot=0.05, k=1.015, light=(hx_hand, hy_hand))
    frame(E(7) + 0.15, *bB4b, rot=0.04, k=1.03, light=(hx_hand, hy_hand))
    frame(L(8) + 0.35, *bB3, rot=-0.08)
    frame(t8_more + 0.3, *bB3, rot=-0.06, k=1.015)
    frame(E(8) + 0.15, *bB3, rot=-0.05, k=1.025)
    frame(L(9) + 0.3, *bB2, rot=0.06)
    frame(E(9) + 0.25, *bB2, rot=0.05, k=1.02)
    frame(L(10) + 0.25, *bB1a, rot=-0.06)
    frame(E(10) + 0.1, *bB1a, rot=-0.05, k=1.015)
    frame(L(11) + 0.35, *bB1, rot=0.05)
    frame(t11_keep + 0.2, *bB1, rot=0.04, k=1.012)
    frame(E(11) + 0.1, *bB1, rot=0.03, k=1.02)
    t_A = hold0 - 0.06
    frame(t_A, *bA1, rot=-0.1)

    def wob(t):
        hx = 7 * math.sin(t * 0.83 + 1.3) + 4 * math.sin(t * 1.71 + 0.2) + 2.5 * math.sin(t * 3.3)
        hy = 6 * math.sin(t * 0.67 + 2.1) + 3.5 * math.sin(t * 1.93 + 1.1) + 2 * math.sin(t * 2.9 + 0.5)
        hr = 0.12 * math.sin(t * 0.51 + 0.4) + 0.05 * math.sin(t * 1.37)
        return hx, hy, hr
    k0 = [k for k in film.cam_keys if k[0] == 0.0][0]
    w0 = wob(0.0)
    n0 = int(math.ceil((dur - 0.6) * 30))
    hold = [n / 30 for n in range(n0, int(math.floor(dur * 30)) + 1)] + [dur]
    assert E(11) + 0.5 < t_A < hold[0] - 0.05, ("no room for the loop", t_A, hold[0])
    assert t_unland + 0.5 < L(12), "the Switch figure must be back to its placeholder before the camera returns"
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

    add(Band(scr, 0.655, False))
    add(Band(scr, 0.061, True, soft=0.014))
    add(Disclaimer([F.SOURCES_TXT, F.DISCLAIMER_TXT]))
    add(Scanlines())

    film.cue("impact", t1_thirteen + 0.02, 0.08)
    film.cue("impact", t2_one - 0.02, 0.10)
    film.cue("shimmer", t3_touch + 0.05, 0.06)
    film.cue("drop", t5_two + 0.0, 0.06)
    film.cue("shimmer", t7_play + 0.0, 0.06)
    film.cue("riser", t8_more - 0.7, 0.05, dur=0.7)
    film.cue("impact", t9_eleven - 0.02, 0.10)
    film.cue("shimmer", t10_info + 0.05, 0.06)
    auto = [x for x in film.all_cues() if x["type"] == "whoosh" and x["gain"] >= 0.3]
    film.auto_whoosh = False
    starts = [L(i) for i in sorted(doc.seg)]
    ends = [E(i) for i in sorted(doc.seg)]
    for x in auto:
        t_w, g_w = max(0.0, x["t"] - 0.08), round(min(0.4, 0.55 * x["gain"]), 2)
        for s in starts:                                  # keep the whoosh off the first word of a line
            if t_w + 0.15 <= s <= t_w + 0.65:
                t_w, g_w = max(0.0, s - 0.68), min(g_w, 0.2)
            elif t_w - 0.4 <= s < t_w + 0.15:
                g_w = min(g_w, 0.14)
        for e in ends:                                    # ... and off the last word: after it
            if e - 0.4 <= t_w < e:
                t_w, g_w = e + 0.02, min(g_w, 0.25)
        film.cue("whoosh", t_w, g_w)
    import json as _json
    spans = []
    wj = doc.dir / "audio" / "words.json"
    if wj.exists():
        for ln in _json.loads(wj.read_text()).get("lines", {}).values():
            spans += [tuple(w_) for w_ in ln if w_[0] is not None]
    cues = film.all_cues()
    film.auto_cues = False
    film.sfx = []
    for x in cues:
        g = x["gain"]
        if x["type"] in ("slide", "tick", "pencil", "ticks", "marker", "click"):
            g = min(g, 0.1)
        if x["type"] != "whoosh" and any(-0.15 <= x["t"] - s0 <= 0.3 for s0 in starts if s0 > 0.5):
            g = min(g, 0.05)
        if x["type"] in ("slide", "tick", "pencil", "click", "shimmer", "ticks", "marker", "pop", "drop") and \
                any(a_ - 0.05 <= x["t"] <= b_ for a_, b_ in spans):
            g = min(g, 0.04)
        film.sfx.append(dict(x, gain=round(g, 3)))
    film._z0 = z0
    film._hits = dict(t0=0.0, l1=E(1) - 0.1, l2=E(2), l3=t3_touch + 0.4, l3b=E(3) + 0.3, l4=E(4) + 0.1, l5=E(5) + 0.3,
                      l6=E(6) + 0.1, l7a=t7_tv + 0.3, l7=E(7) + 0.1, l8=t8_more + 0.9, l8b=E(8) + 0.1, l9=E(9) + 0.1,
                      l10=E(10) + 0.05, l11=E(11) + 0.1, l12=L(12) + 0.9, end=dur - 0.2)
    film._timing_report = T.report()
    return film


# ------------------------------------------------------------------ items defined late (used in build_film)
class Score(It):
    """One high-score entry (name in terminal type, score in pixel cells) that sits in a slot and glides to other slots:
    slots = [(slot, t)] (the first t <= -5: there from the start). climb: seconds of the glide."""
    z = 71

    def __init__(self, x, y0, dy, name, score, slots, rgb, grad, t_in, climb=0.38, P=36.0, enter=0.0):
        super().__init__(t_in, None, None, True)
        self.enter = enter
        self.x, self.y0, self.dy, self.name, self.score, self.slots = x, y0, dy, name, score, slots
        self.rgb, self.grad, self.climb, self.P = rgb, grad, climb, P
        self.pix = Pix(score, 0, 0, P, grad, align="left", glow=0.5)
        self.cells = cells_of(score)

    def slot_y(self, t):
        y = self.y0 + self.slots[0][0] * self.dy
        for (s, ts) in self.slots[1:]:
            if t >= ts:
                u = ease_in_out(ramp(t, ts, self.climb))
                y = y + (self.y0 + s * self.dy - y) * u
        return y

    def bounds(self, res):
        ys = [self.y0 + s * self.dy for s, _t in self.slots]
        return skia.Rect.MakeLTRB(self.x - 800, min(ys) - 800, self.x + 2600 + self.enter, max(ys) + 1200)

    def cues(self):
        out = [("slide", ts, 0.08, {}) for (_s, ts) in self.slots[1:]]
        if self.enter:
            out.append(("slide", self.t_in, 0.1, {}))
        return out

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        a = ramp(t, self.t_in, 0.2)
        y = self.slot_y(t)
        x_save = self.x
        if self.enter:                                               # slides in from the right
            u = ease_out_cubic(ramp(t, self.t_in, 0.32))
            self.x = x_save + self.enter * (1 - u)
            a *= u
        s = 250.0
        f = res.font("term", s)
        c.drawString(self.name, self.x + s * 0.04, y + 220 + s * 0.06, f, paint((0, 0, 0), 0.8 * a))
        gp = paint(self.rgb, 0.35 * a, blur=s * 0.12); gp.setBlendMode(skia.BlendMode.kScreen)
        c.drawString(self.name, self.x, y + 220, f, gp)
        sp = paint(self.rgb, a, stroke=s * 0.035); sp.setStrokeJoin(skia.Paint.kMiter_Join)
        c.drawString(self.name, self.x, y + 220, f, sp)
        c.drawString(self.name, self.x, y + 220, f, paint(self.rgb, a))
        self.pix.x, self.pix.y = self.x, y + 300
        self.pix._paths = {}
        self.pix.t_in, self.pix.t_out = -5.0, None
        c.save()
        c.saveLayerAlpha(None, int(255 * a))
        self.pix.draw(c, res, t)
        c.restore()
        c.restore()
        self.x = x_save


class Floor(It):
    """The ground line under the two piles: a row of dim pixel cells."""
    z = 39

    def __init__(self, x0, x1, y, t_in, q=40.0, rgb=(110, 120, 170)):
        super().__init__(t_in, None, None, False)
        self.x0, self.x1, self.y, self.q, self.rgb = x0, x1, y, q, rgb

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.y - 300, self.x1 + 300, self.y + 300)

    def draw(self, c, res, t):
        a = self.fade(t) * (ramp(t, self.t_in, 0.2) if self.t_in > 0 else 1.0)
        if a <= 0.01 or t < self.t_in:
            return
        q = self.q
        p = skia.Path()
        x = self.x0
        while x < self.x1:
            p.addRect(skia.Rect.MakeXYWH(x + q * 0.08, self.y + q * 0.35, q * 0.84, q * 0.84))
            x += q
        c.drawPath(p, paint(self.rgb, 0.8 * a))
