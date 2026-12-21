"""115 WHY LEGO ALMOST WENT BANKRUPT (AND HOW IT CAME BACK).  Vertical Short (1080x1920) on this film's own board, THE
WORKSHOP PEGBOARD (make_board.py): the back wall of a toy-maker's workshop under a warm lamp, brown oiled tempered
hardboard punched with quarter-inch holes on one-inch centres. It is a SHADOW BOARD: every thing that hangs on it has
its outline painted behind it (dark fill, cream rim), so when a thing comes off its hook its empty outline stays.

  PAINT          signwriter's paint brushed straight onto the hardboard (Sofia Sans Condensed Black); the holes go
                 through the paint. Cream for words, red for losses, green for profit.
  PLATES         engraved two-ply laminate plates screwed to the board (Fjalla One): white (names), red (losses,
                 cuts), green (profit, the core), black (sources, notes)
  HOOKS          chrome pegboard hooks in the holes; prints and pages hang on them from bulldog clips
  PINE BOARDS    sales, cut to scale (one board per year, 2002 = the full board), on chrome shelf brackets, with a
                 lumber-mill ink stamp; a cream dashed outline marks the third that is gone
  CASH CABINET   a steel wall cabinet whose door swings open on a nearly empty coin tray
  THE VENTURES   a LEGOLAND print, a generic game controller and a film reel, hung in a row above the brick print, tied to it
                 by bungee cords stretched thin; they come off their hooks one by one and the cords snap back

No LEGO brick artwork, studs, minifigures or logo are drawn: only the credited photos show LEGO products and a store.

Remake of 065_lego_comeback: every figure comes from facts.py (the old spec's constants and asserts, plus checks of every
string shown); script.json fact_notes maps them line by line. Nothing was researched again. Figures appear whole on
their word (or are on screen from frame 0, the hook), never rolling through other values.

    left column (x = XL, going down)            right column (x = XR, going down)
    A  HOOK (frame 0; line 1 and the loop):     L  THE LESSON (line 12)
       HOW DID LEGO COME BACK? 2004 -$322M,     H  2025 (line 11): the store print, +$2.5B, RECORD
       2025 +$2.5B, the print of a brick bin    F  2005 (line 10): the CEO; a painted chart to scale: 2004 loss down, 2005 profit up
    B  SALES (line 2): three pine boards        E  THE SHADOW BOARD (lines 5-9): DO LESS; PARKS / GAMES / FILMS
    C  CASH (line 3): the cabinet opens            in a row of outlines, tied by cords to the brick print below;
    D  THE REPORT (line 4): a page, highlighted    they come off their hooks one by one (70% SOLD, OUT, OUT and
                                                   wide plates with the details); THE CORE

Camera: A -> B -> C -> D -> right to E (5-9) -> up F -> H -> L -> left onto the frame-0 key of A: the last 0.6 s hold the
frame-0 key frame by frame, so the Short loops on the same picture.

World units are 4K px at zoom 1; a vertical frame at zoom z shows 3840/z x 6827/z. Every cluster is framed between
8.5 % and 64.5 % of the height (clear of the player's top icons, the fixed source line at 68.7 % and the caption band)
and between 6 % and 86 % of the width; Band redraws the board below 65.5 % and above 6.6 %.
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
from engine import (SAMPLING, Board, Film, Item, clamp, ease_in_out, ease_out_cubic, paint,  # noqa: E402
                    paper_fill, ramp, text_width, tile_image)

# ------------------------------------------------------------------ the look
CREAM = (242, 232, 210)          # signwriter's paint, words
CREAM_M = (206, 188, 160)        # small print
REDP = (230, 78, 60)             # red paint (losses)
GREENP = (96, 206, 124)          # green paint (profit)
RIM = (236, 220, 188)            # shadow-board outline rim
SIL = (34, 22, 15)               # shadow-board outline fill
INK = (36, 44, 86)               # lumber-mill stamp ink
BG = (16, 11, 8)
DIM = (5, 3, 2)
FACES = {"white": ((238, 234, 224), (26, 24, 24)), "red": ((176, 36, 30), (250, 238, 230)),
         "green": ((30, 112, 64), (238, 248, 236)), "black": ((30, 28, 28), (232, 224, 206))}

XL, XR = -2176.0, 2432.0         # column centres (on hole centres: 128 + 256 i)
BW = 3400.0                      # cluster width
PAD = 150.0
CW = BW - 2 * PAD                # content width (3100)
GAP = 1150.0                     # between clusters in a column
FH = kit.FORMATS["short"]["fh"]
FW = kit.FW
TOP_F, BOT_F = 0.085, 0.645      # a framed cluster sits between 8.5 % and 64.5 % of the height
LEFT_F, RIGHT_F = 0.06, 0.86     # ... and between 6 % and 86 % of the width
HP, HR, HO = BOARD.HOLE_PITCH, BOARD.HOLE_R, BOARD.HOLE_OFF


# ------------------------------------------------------------------ helpers
def col(rgb, a=1.0):
    return skia.Color(int(rgb[0]), int(rgb[1]), int(rgb[2]), int(255 * clamp(a)))


def lerp(a, b, u):
    return tuple(int(x + (y - x) * u) for x, y in zip(a, b))


def snap(v):
    """The nearest hole centre (world px) on the pegboard's grid."""
    return HO + round((v - HO) / HP) * HP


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


def peg_img(res):
    return load_img(res, "peg", res.prep / "peg.png", int(min(2048, max(512, 2048 * res.scale / 0.28))))


def pine_img(res):
    return load_img(res, "pine", res.prep / "pine.png", int(min(1024, max(384, 1024 * res.scale / 0.28))))


def photo_img(res, key, w_world):
    """A graded photo, sharp enough for its size on screen (the engine caps photos lower)."""
    side = int(min(2400, max(400, w_world * res.scale * 1.6)))
    return load_img(res, f"ph_{key}_{side}", res.prep / "photos" / f"{key}.jpg", side)


def punch_holes(c, rect):
    """Knock the pegboard's holes out of whatever was just drawn in this layer (world coordinates)."""
    p = skia.Paint(AntiAlias=True)
    p.setBlendMode(skia.BlendMode.kDstOut)
    i0 = math.floor((rect.left() - HO - HR) / HP)
    i1 = math.ceil((rect.right() - HO + HR) / HP)
    j0 = math.floor((rect.top() - HO - HR) / HP)
    j1 = math.ceil((rect.bottom() - HO + HR) / HP)
    for i in range(i0, i1 + 1):
        for j in range(j0, j1 + 1):
            c.drawCircle(HO + i * HP, HO + j * HP, HR + 1.5, p)


def chrome_paint(x0, y0, x1, y1, a=1.0):
    g = skia.GradientShader.MakeLinear([skia.Point(x0, y0), skia.Point(x1, y1)],
                                       [col((120, 122, 124), a), col((248, 248, 246), a), col((150, 152, 154), a),
                                        col((70, 72, 76), a)], [0.0, 0.35, 0.6, 1.0])
    p = skia.Paint(AntiAlias=True)
    p.setShader(g)
    return p


# ------------------------------------------------------------------ the board and the frame furniture
class PegBoard(Board):
    """The pegboard: make_board.py's 2048 px tile drawn 4096 world px wide (sharp at 1080 x 1920)."""

    def __init__(self):
        super().__init__("peg.png", tile=BOARD.TILE)

    def draw(self, c, res, t):
        tile_image(c, peg_img(res), res.view, self.tile, clip=False)


class Band(Item):
    """Keeps a band of the frame clean: the plain board redrawn over the top (top=True: 0..y) or the bottom (y..1)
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
        tile_image(c, peg_img(res), res.view, self.board.tile, clip=False)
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
        fs = min(H * self.fs, fit(res, self.text, 0.78 * W, "small", 0.05))
        x, y = 0.46 * W, H * self.fy
        dtext(c, res, self.text, x + fs * 0.05, y + fs * 0.07, fs, "small", paint((0, 0, 0), 0.85, blur=fs * 0.08), 0.05,
              "center")
        dtext(c, res, self.text, x, y, fs, "small", paint(CREAM_M, 0.95), 0.05, "center")
        c.restore()


# ------------------------------------------------------------------ paint, plates, outlines
class Paint(Item):
    """Signwriter's paint brushed onto the pegboard; the board's holes go through it. mode "land": whole at t_in
    with a small pop; "write": brushed on left to right over dur; "fade": rises in. q_from: question marks for the
    digits from q_from until t_in. swap=[(t, text)]. pulses: a brief swell and glow. y is the baseline."""
    z = 60

    def __init__(self, text, x, y, size, t_in=-5.0, rgb=CREAM, font="paint", align="left", track=0.0, max_w=None,
                 mode="land", dur=0.45, t_out=None, q_from=None, swap=(), pulses=(), hit=None, sound=None, gain=0.3,
                 alpha=1.0, z=None, holes=True):
        super().__init__(t_in if q_from is None else q_from, t_out, z, True)
        self.text, self.x, self.y, self.size, self.rgb, self.font, self.align = text, x, y, size, rgb, font, align
        self.track, self.max_w, self.mode, self.dur, self.q_from = track, max_w, mode, dur, q_from
        self.swap, self.pulses, self.hit, self.sound, self.gain = sorted(swap), tuple(pulses), hit, sound, gain
        self.alpha, self.t_land, self.holes = alpha, t_in, holes

    def cues(self):
        out = []
        if self.t_land > 0:
            if self.hit:
                out.append(("impact", self.t_land, self.hit, {}))
            if self.sound:
                out.append((self.sound, self.t_land, self.gain, {}))
            elif self.mode == "write":
                out.append(("marker", self.t_land, 0.35, {}))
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
        return skia.Rect.MakeLTRB(self.x - w - 400, self.y - s * 1.4 - 400, self.x + w + 400, self.y + s * 0.5 + 400)

    def draw(self, c, res, t):
        a = self.alpha * self.fade(t)
        if a <= 0:
            return
        text = self.text_at(t)
        size = self._size(res, text)
        k, dy, clipu = 1.0, 0.0, None
        if self.q_from is not None and t < self.t_land:
            text = "".join("?" if ch.isdigit() else ch for ch in text)
            a *= (ramp(t, self.q_from, 0.25) if self.q_from > 0 else 1.0) * 0.5
        elif self.t_land > 0:
            if self.mode == "land":
                if t < self.t_land:
                    return
                a *= ramp(t, self.t_land, 0.06)
                k = 1 + 0.10 * (1 - ease_out_cubic(ramp(t, self.t_land, 0.25)))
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
        f, tr = self.font, self.track
        w = tw(res, text, size, f, tr)
        x0 = self.x - w / 2 if self.align == "center" else self.x - w if self.align == "right" else self.x
        ch = cap_h(res, f, size)
        y = self.y + dy
        box = skia.Rect.MakeLTRB(x0 - size * 0.4, y - ch * 1.35 - size * 0.25, x0 + w + size * 0.4, y + size * 0.4)

        def place(cc):
            if k != 1.0:
                cx_, cy_ = x0 + w / 2, y - ch * 0.5
                cc.translate(cx_, cy_); cc.scale(k, k); cc.translate(-cx_, -cy_)
            if clipu is not None:
                cc.clipRect(skia.Rect.MakeLTRB(x0 - size * 0.3, y - size * 1.6, x0 - size * 0.1 + (w + size * 0.5) * clipu,
                                               y + size * 0.7))

        # a soft darkening of the board round the letters (keeps them readable on the mottled hardboard)
        c.save(); place(c)
        dtext(c, res, text, x0, y + size * 0.02, size, f, paint((0, 0, 0), 0.38 * a, blur=size * 0.07), tr)
        if glow > 0:
            dtext(c, res, text, x0, y, size, f, paint(self.rgb, 0.45 * glow * a, blur=size * 0.07), tr)
        c.restore()
        c.saveLayer(box, None)
        c.save(); place(c)
        p_rim = paint(lerp(self.rgb, (0, 0, 0), 0.35), 0.55 * a, stroke=max(2.0, size * 0.012))
        dtext(c, res, text, x0, y, size, f, p_rim, tr)
        dtext(c, res, text, x0, y, size, f, paint(self.rgb, 0.97 * a), tr)
        # brush: a little lighter at the top of the strokes, darker at the foot (the paint's own thickness)
        g = skia.GradientShader.MakeLinear([skia.Point(0, y - ch), skia.Point(0, y)],
                                           [skia.Color(255, 255, 255, 34), skia.Color(0, 0, 0, 0), skia.Color(0, 0, 0, 30)],
                                           [0.0, 0.5, 1.0])
        gp = skia.Paint(); gp.setShader(g); gp.setBlendMode(skia.BlendMode.kSrcATop)
        c.drawRect(box, gp)
        c.restore()
        if self.holes:
            punch_holes(c, box)
        c.restore()


class PaintBar(Item):
    """A block of paint on the board (a bar of a chart), growing from its base line at t_in over dur (up or down);
    the holes go through it. t_in < 0: painted from the start."""
    z = 58

    def __init__(self, x0, base, w, h, t_in=-5.0, rgb=REDP, up=True, dur=0.45, t_fade=None, sound="pencil"):
        super().__init__(-5.0, None, None, True)
        self.x0, self.base, self.w, self.h, self.t_grow, self.rgb, self.up, self.dur = x0, base, w, h, t_in, rgb, up, dur
        self.t_fade, self.sound = t_fade, sound

    def cues(self):
        return [(self.sound, self.t_grow, 0.3, {"dur": self.dur})] if self.t_grow > 0 else []

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, self.base - self.h - 200, self.x0 + self.w + 200, self.base + self.h + 200)

    def draw(self, c, res, t):
        a = 1.0 if self.t_fade is None else ramp(t, self.t_fade, 0.35)
        u = 1.0 if self.t_grow < 0 else ease_out_cubic(ramp(t, self.t_grow, self.dur))
        if u <= 0 or a <= 0:
            return
        hh = self.h * u
        r = (skia.Rect.MakeLTRB(self.x0, self.base - hh, self.x0 + self.w, self.base) if self.up
             else skia.Rect.MakeLTRB(self.x0, self.base, self.x0 + self.w, self.base + hh))
        box = r.makeOutset(30, 30)
        c.drawRect(r.makeOffset(0, 10), paint((0, 0, 0), 0.3 * a, blur=26))
        c.saveLayer(box, None)
        c.drawRect(r, paint(self.rgb, 0.95 * a))
        c.drawRect(r, paint(lerp(self.rgb, (0, 0, 0), 0.3), 0.5 * a, stroke=8))
        punch_holes(c, box)
        c.restore()


class Plate(Item):
    """An engraved two-ply laminate plate screwed to the board: lines = [(text, size)], (x, y) = top centre (or top
    left / right with align). Lands at t_in with a small press and a click. w forces the width."""
    z = 64

    def __init__(self, lines, x, y, t_in=-5.0, face="white", align="center", w=None, t_out=None, z=None, sound="click",
                 gain=0.35, pulses=(), track=0.05, rot=0.0, gap=0.42, alpha=1.0):
        super().__init__(t_in, t_out, z, sound is not None)
        self.lines, self.x, self.y, self.face, self.align, self.w = list(lines), x, y, face, align, w
        self.sound, self.gain, self.pulses, self.track, self.rot, self.gap = sound, gain, tuple(pulses), track, rot, gap
        self.alpha = alpha

    def sized(self, res):
        """The lines at the sizes they are drawn: shrunk together when a forced width w is too narrow."""
        s0 = max(z for _, z in self.lines)
        padx = 0.32 * s0 + 95
        widths = [tw(res, s, z, "plate", self.track) for s, z in self.lines]
        k = 1.0
        if self.w and max(widths) > self.w - 2 * padx:
            k = (self.w - 2 * padx) / max(widths)
        return [(s, z * k) for s, z in self.lines], padx

    def geom(self, res):
        lines, padx = self.sized(res)
        s0 = max(z for _, z in self.lines)
        pady = 0.52 * s0
        widths = [tw(res, s, z, "plate", self.track) for s, z in lines]
        w = self.w or (max(widths) + 2 * padx)
        caps = [cap_h(res, "plate", z) for _, z in lines]
        h = 2 * pady + sum(caps) + sum(self.gap * z for _, z in lines[1:])
        x0 = self.x - w / 2 if self.align == "center" else self.x - w if self.align == "right" else self.x
        return x0, w, h, pady, caps

    def rect(self, res):
        x0, w, h, _, _ = self.geom(res)
        return skia.Rect.MakeXYWH(x0, self.y, w, h)

    def cues(self):
        return [(self.sound, self.t_in, self.gain, {})] if (self.t_in > 0 and self.sound) else []

    def bounds(self, res):
        return self.rect(res).makeOutset(300, 300)

    def draw(self, c, res, t):
        a = self.alpha * self.fade(t)
        s = 1.0
        if self.t_in > 0:
            u = ramp(t, self.t_in, 0.16)
            if u <= 0:
                return
            a *= min(1.0, u * 3)
            s = 1.10 - 0.10 * ease_out_cubic(u)
        if a <= 0:
            return
        s *= pulse_k(self.pulses, t, 0.6, 0.06)
        glow = pulse_u(self.pulses, t)
        x0, w, h, pady, caps = self.geom(res)
        face, core = FACES[self.face]
        cx_, cy_ = x0 + w / 2, self.y + h / 2
        c.save()
        c.translate(cx_, cy_); c.rotate(self.rot); c.scale(s, s); c.translate(-cx_, -cy_)
        r = skia.Rect.MakeXYWH(x0, self.y, w, h)
        rad = min(36.0, h * 0.10)
        rr = skia.RRect.MakeRectXY(r, rad, rad)
        if glow > 0:
            c.drawRRect(skia.RRect.MakeRectXY(r.makeOutset(14, 14), rad + 10, rad + 10),
                        paint(lerp(face, (255, 255, 255), 0.3), 0.6 * glow * a, stroke=22, blur=16))
        c.drawRRect(skia.RRect.MakeRectXY(r.makeOffset(12, 26), rad, rad), paint((0, 0, 0), 0.6 * a, blur=24))
        g = skia.GradientShader.MakeLinear([skia.Point(0, r.top()), skia.Point(0, r.bottom())],
                                           [col(lerp(face, (255, 255, 255), 0.10), a), col(face, a),
                                            col(lerp(face, (0, 0, 0), 0.16), a)], [0.0, 0.5, 1.0])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g)
        c.drawRRect(rr, gp)
        c.drawLine(r.left() + rad, r.top() + 5, r.right() - rad, r.top() + 5,
                   paint((255, 255, 255), 0.30 * a, stroke=5))
        c.drawRRect(rr, paint(lerp(face, (0, 0, 0), 0.45), 0.8 * a, stroke=4))
        # two screws, one at each end
        sr = max(14.0, min(30.0, h * 0.075))
        for sx in (r.left() + sr * 1.9, r.right() - sr * 1.9):
            sy = r.top() + h / 2
            c.drawCircle(sx + 3, sy + 5, sr, paint((0, 0, 0), 0.4 * a, blur=4))
            c.drawCircle(sx, sy, sr, chrome_paint(sx - sr, sy - sr, sx + sr, sy + sr, a))
            c.drawLine(sx - sr * 0.7, sy + sr * 0.35, sx + sr * 0.7, sy - sr * 0.35, paint((40, 40, 40), 0.85 * a,
                                                                                           stroke=sr * 0.28))
        # engraved letters: the core colour, with a thin dark wall at the top of each cut
        y = self.y + pady
        for (text, size), chh in zip(self.sized(res)[0], caps):
            y += chh
            dtext(c, res, text, cx_, y - size * 0.012, size, "plate", paint(lerp(face, (0, 0, 0), 0.5), 0.55 * a), self.track,
                  "center")
            dtext(c, res, text, cx_, y, size, "plate", paint(core, a), self.track, "center")
            y += self.gap * size
        c.restore()


class Outline(Item):
    """A shadow-board outline painted on the pegboard: dark fill and a cream rim (the holes go through it).
    shape = ("rect", x0, y0, x1, y1, r) | ("circle", cx, cy, r) | ("path", skia.Path). It is there from the start
    (painted); pulses flash the rim (when the thing that hung there is taken off)."""
    z = 8

    def __init__(self, shape, t_in=-5.0, width=18, pulses=(), alpha=1.0, t_out=None):
        super().__init__(t_in, t_out, None, False)
        self.shape, self.width, self.pulses, self.alpha = shape, width, tuple(pulses), alpha

    def path(self):
        s = self.shape
        p = skia.Path()
        if s[0] == "rect":
            p.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(*s[1:5]), s[5], s[5]))
        elif s[0] == "circle":
            p.addCircle(s[1], s[2], s[3])
        else:
            p = s[1]
        return p

    def bounds(self, res):
        return self.path().computeTightBounds().makeOutset(200, 200)

    def draw(self, c, res, t):
        a = self.alpha * self.fade(t)
        if self.t_in > 0:
            a *= ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        p = self.path()
        box = p.computeTightBounds().makeOutset(60, 60)
        u = pulse_u(self.pulses, t, 0.8)
        c.saveLayer(box, None)
        c.drawPath(p, paint(SIL, 0.80 * a))
        c.drawPath(p, paint(lerp(RIM, (255, 250, 230), u), (0.88 + 0.12 * u) * a, stroke=self.width * (1 + 0.5 * u)))
        punch_holes(c, box)
        c.restore()
        if u > 0:
            c.drawPath(p, paint(RIM, 0.45 * u * a, stroke=self.width * 3, blur=18))


class Dashed(Item):
    """A cream dashed outline painted on the board (the part of a board that is gone); draws on at t_in."""
    z = 21

    def __init__(self, x0, y0, x1, y1, t_in, dur=0.45, rgb=RIM, width=16, dash=(60.0, 40.0)):
        super().__init__(t_in, None, None, True)
        self.r = skia.Rect.MakeLTRB(x0, y0, x1, y1)
        self.dur, self.rgb, self.width, self.dash = dur, rgb, width, dash

    def cues(self):
        return [("pencil", self.t_in, 0.25, {"dur": 0.5})]

    def bounds(self, res):
        return self.r.makeOutset(200, 200)

    def draw(self, c, res, t):
        u = ease_in_out(ramp(t, self.t_in, self.dur))
        if u <= 0:
            return
        r = self.r
        pts = [(r.left(), r.top()), (r.right(), r.top()), (r.right(), r.bottom()), (r.left(), r.bottom())]
        p = skia.Path()
        p.moveTo(*pts[0])
        for q in pts[1:]:
            p.lineTo(*q)
        meas = skia.PathMeasure(p, False)
        seg = skia.Path()
        meas.getSegment(0, meas.getLength() * u, seg, True)
        pp = paint(self.rgb, 0.92, stroke=self.width)
        pp.setPathEffect(skia.DashPathEffect.Make(list(self.dash), 0))
        c.drawPath(seg, pp)


# ------------------------------------------------------------------ hooks and things that hang on them
class Hook(Item):
    """A chrome pegboard hook in a hole at (x, y) (snapped to the grid): a wire that comes out of the board and turns
    up at the tip. Things hang from (x, y)."""
    z = 34

    def __init__(self, x, y, t_in=-5.0, t_out=None, alpha=1.0):
        super().__init__(t_in, t_out, None, False)
        self.x, self.y, self.alpha = snap(x), snap(y), alpha

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 200, self.y - 200, self.x + 200, self.y + 200)

    def draw(self, c, res, t):
        a = self.alpha * self.fade(t)
        if self.t_in > 0:
            a *= ramp(t, self.t_in, 0.2)
        if a <= 0:
            return
        x, y = self.x, self.y
        c.drawRoundRect(skia.Rect.MakeLTRB(x - 11 + 26, y - 70 + 48, x + 11 + 26, y + 14 + 48), 11, 11,
                        paint((0, 0, 0), 0.55 * a, blur=14))
        c.drawCircle(x, y, 26, paint((20, 14, 10), 0.6 * a))
        c.drawRoundRect(skia.Rect.MakeLTRB(x - 12, y - 74, x + 12, y + 12), 12, 12, chrome_paint(x - 12, y, x + 12, y, a))
        c.drawCircle(x, y - 62, 15, chrome_paint(x - 15, y - 77, x + 15, y - 47, a))
        c.drawCircle(x - 4, y - 66, 5, paint((255, 255, 255), 0.7 * a))


class Hanging(Item):
    """Something hung on a hook at (hx, hy), drawn in local coordinates with the hook point at the origin.
    t_in > 0: it drops onto the hook (landing at t_in) and swings a little; t_off: it is lifted off the hook and
    carried away along `exit` (world px), fading."""
    z = 30

    def __init__(self, hx, hy, t_in=-5.0, t_off=None, exit=(0.0, 0.0), drop=300.0, drop_dur=0.22, swing=1.6, z=None,
                 sound="drop", gain=0.45):
        super().__init__(-5.0, None, z, True)
        self.hx, self.hy = snap(hx), snap(hy)
        self.t_land, self.t_off, self.exit, self.drop, self.drop_dur = t_in, t_off, exit, drop, drop_dur
        self.swing, self.sound, self.gain = swing, sound, gain

    def cues(self):
        out = []
        if self.t_land > 0 and self.sound:
            out.append((self.sound, self.t_land, self.gain, {}))
        if self.t_off is not None:
            out.append(("slide", self.t_off + 0.1, 0.45, {}))
        return out

    def pose(self, t):
        a, dx, dy, ang = 1.0, 0.0, 0.0, 0.0
        if self.t_land > 0:
            t0 = self.t_land - self.drop_dur
            if t < t0 - 0.04:
                return None
            if t < self.t_land:
                u = clamp((t - t0) / self.drop_dur)
                dy = -self.drop * (1 - u * u)
                a = ramp(t, t0 - 0.04, 0.07)
            else:
                s = t - self.t_land
                ang = self.swing * math.exp(-2.4 * s) * math.sin(7.0 * s)
        if self.t_off is not None and t >= self.t_off:
            u1 = ease_out_cubic(ramp(t, self.t_off, 0.16))
            u2 = ramp(t, self.t_off + 0.12, 0.45) ** 2
            dy += -110 * u1 + self.exit[1] * u2
            dx += self.exit[0] * u2
            ang += 4.0 * u2 * (1 if self.exit[0] >= 0 else -1)
            a *= 1 - ramp(t, self.t_off + 0.32, 0.25)
            if a <= 0:
                return None
        return dx, dy, ang, a

    def body(self, c, res, t, a):
        raise NotImplementedError

    def local_box(self):
        return skia.Rect.MakeLTRB(-1500, -300, 1500, 3000)

    def bounds(self, res):
        b = self.local_box().makeOffset(self.hx, self.hy).makeOutset(400, 400)
        ex, ey = self.exit
        return skia.Rect.MakeLTRB(b.left() + min(0, ex), b.top() + min(0, ey) - self.drop - 200, b.right() + max(0, ex),
                                  b.bottom() + max(0, ey))

    def draw(self, c, res, t):
        p = self.pose(t)
        if p is None:
            return
        dx, dy, ang, a = p
        a *= self.fade(t)
        if a <= 0:
            return
        c.save()
        c.translate(self.hx + dx, self.hy + dy)
        c.rotate(ang)
        self.body(c, res, t, a)
        c.restore()


def draw_clip(c, cx, top, cw, a):
    """A black bulldog clip gripping the top edge at `top` (local coords), its wire handles meeting at the hook (0, 0)."""
    jaw = skia.Rect.MakeLTRB(cx - cw / 2, top - 70, cx + cw / 2, top + 95)
    c.drawRoundRect(jaw.makeOffset(10, 22), 22, 22, paint((0, 0, 0), 0.5 * a, blur=16))
    for sx in (-1, 1):
        x0 = cx + sx * cw * 0.30
        p = skia.Path(); p.moveTo(x0, top - 60); p.quadTo(x0 + sx * 40, top - 150, 0, -10)
        c.drawPath(p, paint((0, 0, 0), 0.35 * a, stroke=16, blur=6))
        c.drawPath(p, paint((210, 212, 214), a, stroke=12))
        c.drawPath(p, paint((255, 255, 255), 0.5 * a, stroke=4))
    g = skia.GradientShader.MakeLinear([skia.Point(0, jaw.top()), skia.Point(0, jaw.bottom())],
                                       [col((70, 70, 74), a), col((22, 22, 24), a), col((10, 10, 12), a)], [0.0, 0.4, 1.0])
    gp = skia.Paint(AntiAlias=True); gp.setShader(g)
    c.drawRoundRect(jaw, 22, 22, gp)
    c.drawLine(jaw.left() + 18, jaw.top() + 16, jaw.right() - 18, jaw.top() + 16, paint((160, 160, 166), 0.6 * a, stroke=6))


class HangPrint(Hanging):
    """A photo print (white border) on a bulldog clip from the hook."""

    def __init__(self, key, hx, hy, w, h, border=0.035, clip_top=170.0, **kw):
        super().__init__(hx, hy, **kw)
        self.key, self.w, self.h, self.border, self.clip_top = key, w, h, border, clip_top

    def frame_rect(self):
        b = self.border * min(self.w, self.h)
        return skia.Rect.MakeXYWH(-self.w / 2 - b, self.clip_top, self.w + 2 * b, self.h + 2 * b)

    def world_rect(self):
        return self.frame_rect().makeOffset(self.hx, self.hy)

    def local_box(self):
        return self.frame_rect().makeOutset(150, 260)

    def body(self, c, res, t, a):
        r = self.frame_rect()
        b = self.border * min(self.w, self.h)
        c.drawRect(r.makeOffset(34, 64), paint((0, 0, 0), 0.55 * a, blur=48))
        c.drawRect(r, paint((246, 243, 236), a))
        ip = skia.Paint(AntiAlias=True); ip.setAlphaf(a)
        img = photo_img(res, self.key, self.w)
        c.drawImageRect(img, skia.Rect.MakeXYWH(r.left() + b, r.top() + b, self.w, self.h), SAMPLING, ip)
        g = skia.GradientShader.MakeLinear([skia.Point(r.left(), r.top()), skia.Point(r.right(), r.bottom())],
                                           [skia.Color(255, 255, 255, int(26 * a)), skia.Color(255, 255, 255, 0),
                                            skia.Color(0, 0, 0, int(22 * a))], [0.0, 0.5, 1.0])
        gp = skia.Paint(); gp.setShader(g)
        c.drawRect(r, gp)
        draw_clip(c, 0, r.top(), max(240.0, 0.17 * self.w), a)


class Page(Hanging):
    """A report page (a recreation) on a bulldog clip: a small header, a title, grey rows standing for the text
    around the one real sentence, which is set in full; the highlighter swipes `phrase` at t_hi."""

    def __init__(self, hx, hy, w, h, kicker, title, sentence, phrase, t_hi, size=150, rows_before=3, rows_after=5,
                 clip_top=170.0, res=None, **kw):
        super().__init__(hx, hy, **kw)
        self.w, self.h, self.kicker, self.title, self.sentence, self.phrase = w, h, kicker, title, sentence, phrase
        self.t_hi, self.size, self.rb, self.ra, self.clip_top = t_hi, size, rows_before, rows_after, clip_top
        self.res0 = res

    def local_box(self):
        return skia.Rect.MakeXYWH(-self.w / 2, self.clip_top, self.w, self.h).makeOutset(150, 260)

    def cues(self):
        return super().cues() + [("marker", self.t_hi, 0.4, {})]

    def layout(self, res):
        """Words of the sentence placed in lines: [(word, x, baseline)] in local coords, and the text block bottom."""
        if getattr(self, "_lay", None) is not None:
            return self._lay
        x0 = -self.w / 2 + self.w * 0.09
        x1 = self.w / 2 - self.w * 0.09
        s = self.size
        top = self.clip_top + self.w * 0.09
        y_k = top + cap_h(res, "docb", s * 0.62)
        y_t = y_k + s * 0.55 + cap_h(res, "docb", s * 1.5)
        y_rule = y_t + s * 0.45
        y = y_rule + s * 0.6
        rows = []
        lh = s * 1.42
        for i in range(self.rb):
            rows.append((x0, y + lh * i, x1 - (self.w * 0.18 if i == self.rb - 1 else 0)))
        y += lh * self.rb + s * 0.3
        words, line, lines = self.sentence.split(), [], []
        sp = tw(res, " ", s, "doc")
        for wd in words:
            cand = " ".join(line + [wd])
            if line and tw(res, cand, s, "doc") > x1 - x0:
                lines.append(line); line = [wd]
            else:
                line.append(wd)
        lines.append(line)
        placed = []
        for k, ln in enumerate(lines):
            yb = y + lh * k + cap_h(res, "doc", s)
            xx = x0
            for wd in ln:
                placed.append((wd, xx, yb))
                xx += tw(res, wd, s, "doc") + sp
        y = y + lh * len(lines) + s * 0.3
        for i in range(self.ra):
            rows.append((x0, y + lh * i, x1 - (self.w * 0.3 if i == self.ra - 1 else 0)))
        self._lay = dict(kicker=(x0, y_k), title=(x0, y_t), rule=y_rule, rows=rows, words=placed, x0=x0, x1=x1)
        return self._lay

    def phrase_boxes(self, res):
        """Highlight boxes (local coords), one per line the phrase runs over, in reading order."""
        lay = self.layout(res)
        words = [w for w, _, _ in lay["words"]]
        target = self.phrase.split()
        n = len(target)
        k0 = next(i for i in range(len(words) - n + 1)
                  if [w.strip(",.") for w in words[i:i + n]] == [w.strip(",.") for w in target])
        s = self.size
        boxes = []
        for wd, x, yb in lay["words"][k0:k0 + n]:
            wdt = tw(res, wd, s, "doc")
            r = skia.Rect.MakeLTRB(x - s * 0.08, yb - cap_h(res, "doc", s) - s * 0.2, x + wdt + s * 0.08, yb + s * 0.28)
            if boxes and abs(boxes[-1].bottom() - r.bottom()) < 1:
                boxes[-1] = skia.Rect.MakeLTRB(boxes[-1].left(), r.top(), r.right(), r.bottom())
            else:
                boxes.append(r)
        return boxes

    def phrase_center(self, res):
        bs = self.phrase_boxes(res)
        return (sum(b.centerX() for b in bs) / len(bs) + self.hx, sum(b.centerY() for b in bs) / len(bs) + self.hy)

    def body(self, c, res, t, a):
        r = skia.Rect.MakeXYWH(-self.w / 2, self.clip_top, self.w, self.h)
        c.drawRect(r.makeOffset(34, 64), paint((0, 0, 0), 0.55 * a, blur=48))
        c.drawRect(r, paint((246, 243, 234), a))
        paper_fill(c, res, r, 0.35 * a, 0.6, skia.BlendMode.kMultiply)
        lay = self.layout(res)
        s = self.size
        # the highlighter first (under the ink)
        u = ease_in_out(ramp(t, self.t_hi, 0.5))
        if u > 0:
            boxes = self.phrase_boxes(res)
            total = sum(b.width() for b in boxes)
            left = total * u
            hp = paint((255, 226, 60), 0.78 * a)
            hp.setBlendMode(skia.BlendMode.kMultiply)
            for b in boxes:
                if left <= 0:
                    break
                wpart = min(b.width(), left)
                c.drawRect(skia.Rect.MakeLTRB(b.left(), b.top(), b.left() + wpart, b.bottom()), hp)
                left -= wpart
        ink = (30, 28, 26)
        dtext(c, res, self.kicker, lay["kicker"][0], lay["kicker"][1], s * 0.62, "docb", paint((120, 110, 96), a), 0.22)
        dtext(c, res, self.title, lay["title"][0], lay["title"][1], s * 1.5, "docb", paint(ink, a), 0.0)
        c.drawLine(lay["x0"], lay["rule"], lay["x1"], lay["rule"], paint((150, 140, 124), a, stroke=6))
        for x0, y0, x1 in lay["rows"]:
            c.drawRoundRect(skia.Rect.MakeLTRB(x0, y0 + s * 0.25, x1, y0 + s * 0.25 + s * 0.42), s * 0.1, s * 0.1,
                            paint((196, 190, 178), a))
        for wd, x, yb in lay["words"]:
            dtext(c, res, wd, x, yb, s, "doc", paint(ink, a), 0.0)
        draw_clip(c, 0, r.top(), max(240.0, 0.16 * self.w), a)


class Gamepad(Hanging):
    """A generic game controller (no maker's design) hanging by its cable from the hook."""

    def __init__(self, hx, hy, w, cable=230.0, **kw):
        super().__init__(hx, hy, **kw)
        self.w, self.cable = w, cable

    def dims(self):
        w = self.w
        h = 0.40 * w
        return w, h, self.cable + h * 0.5

    def body_path(self):
        w, h, cy = self.dims()
        p = skia.Path()
        p.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-w * 0.42, cy - h * 0.5, w * 0.42, cy + h * 0.32), h * 0.3, h * 0.3))
        for sx in (-1, 1):
            q = skia.Path()
            q.addCircle(sx * w * 0.33, cy + h * 0.28, w * 0.17)
            p = skia.Op(p, q, skia.PathOp.kUnion_PathOp)
        return p

    def outline_path(self, grow=50.0):
        """The shadow-board outline: the body grown by `grow`, in world coords (cable left out)."""
        p = self.body_path()
        p.offset(self.hx, self.hy)
        st = skia.Paint(AntiAlias=True); st.setStyle(skia.Paint.kStroke_Style); st.setStrokeWidth(grow * 2)
        st.setStrokeJoin(skia.Paint.kRound_Join)
        ring = skia.Path()
        st.getFillPath(p, ring)
        return skia.Op(p, ring, skia.PathOp.kUnion_PathOp)

    def local_box(self):
        w, h, cy = self.dims()
        return skia.Rect.MakeLTRB(-w * 0.6, -100, w * 0.6, cy + h * 0.9)

    def body(self, c, res, t, a):
        w, h, cy = self.dims()
        cab = skia.Path(); cab.moveTo(0, -20); cab.cubicTo(30, self.cable * 0.4, -40, self.cable * 0.7, 0, cy - h * 0.45)
        c.drawPath(cab, paint((0, 0, 0), 0.4 * a, stroke=26, blur=10))
        c.drawPath(cab, paint((30, 30, 32), a, stroke=20))
        c.drawPath(cab, paint((120, 120, 126), 0.4 * a, stroke=5))
        bp = self.body_path()
        sh = skia.Path(bp); sh.offset(30, 58)
        c.drawPath(sh, paint((0, 0, 0), 0.55 * a, blur=40))
        g = skia.GradientShader.MakeLinear([skia.Point(0, cy - h * 0.5), skia.Point(0, cy + h * 0.45)],
                                           [col((96, 98, 104), a), col((56, 58, 64), a), col((30, 31, 34), a)],
                                           [0.0, 0.45, 1.0])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g)
        c.drawPath(bp, gp)
        c.drawPath(bp, paint((14, 14, 16), 0.9 * a, stroke=8))
        # d-pad (left), four plain round buttons (right), two sticks
        dx, dy = -w * 0.26, cy - h * 0.06
        arm, th = w * 0.075, w * 0.045
        for rr in (skia.Rect.MakeLTRB(dx - arm, dy - th, dx + arm, dy + th), skia.Rect.MakeLTRB(dx - th, dy - arm, dx + th, dy + arm)):
            c.drawRoundRect(rr, 8, 8, paint((22, 22, 24), a))
        bx, by, br, bs = w * 0.26, cy - h * 0.06, w * 0.03, w * 0.062
        for ox, oy in ((0, -bs), (bs, 0), (0, bs), (-bs, 0)):
            c.drawCircle(bx + ox, by + oy, br, paint((24, 24, 26), a))
            c.drawCircle(bx + ox - br * 0.3, by + oy - br * 0.3, br * 0.35, paint((150, 150, 156), 0.5 * a))
        for sx in (-1, 1):
            c.drawCircle(sx * w * 0.11, cy + h * 0.16, w * 0.055, paint((18, 18, 20), a))
            c.drawCircle(sx * w * 0.11, cy + h * 0.16, w * 0.04, paint((70, 70, 76), a))
        c.drawLine(-w * 0.30, cy - h * 0.46, w * 0.30, cy - h * 0.46, paint((200, 200, 210), 0.25 * a, stroke=8))


class Reel(Hanging):
    """A metal film reel hung on the hook through its hub: three cut-outs show the wound film."""

    def __init__(self, hx, hy, r, **kw):
        super().__init__(hx, hy, **kw)
        self.r = r

    def center(self):
        return 0.0, 60.0

    def local_box(self):
        cx, cy = self.center()
        return skia.Rect.MakeLTRB(cx - self.r - 100, cy - self.r - 100, cx + self.r + 100, cy + self.r + 160)

    def body(self, c, res, t, a):
        cx, cy = self.center()
        R = self.r
        c.drawCircle(cx + 30, cy + 58, R, paint((0, 0, 0), 0.55 * a, blur=44))
        # the wound film (dark), seen through the cut-outs
        c.drawCircle(cx, cy, R * 0.86, paint((40, 26, 18), a))
        for k in range(14):
            c.drawCircle(cx, cy, R * (0.30 + 0.04 * k), paint((70, 48, 34), 0.25 * a, stroke=3))
        # the flange: metal with three rounded cut-outs
        fl = skia.Path(); fl.addCircle(cx, cy, R)
        for k in range(3):
            ang = math.radians(-90 + 120 * k + 60)
            hole = skia.Path()
            hx_, hy_ = cx + R * 0.56 * math.cos(ang), cy + R * 0.56 * math.sin(ang)
            hole.addCircle(hx_, hy_, R * 0.25)
            fl = skia.Op(fl, hole, skia.PathOp.kDifference_PathOp)
        hub = skia.Path(); hub.addCircle(cx, cy, R * 0.07)
        fl = skia.Op(fl, hub, skia.PathOp.kDifference_PathOp)
        g = skia.GradientShader.MakeLinear([skia.Point(cx - R, cy - R), skia.Point(cx + R, cy + R)],
                                           [col((226, 228, 230), a), col((150, 154, 160), a), col((206, 208, 212), a),
                                            col((110, 114, 120), a)], [0.0, 0.4, 0.62, 1.0])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g)
        c.drawPath(fl, gp)
        c.drawPath(fl, paint((60, 62, 66), 0.8 * a, stroke=6))
        c.drawCircle(cx, cy, R - 14, paint((255, 255, 255), 0.25 * a, stroke=8))
        c.drawCircle(cx, cy, R * 0.16, paint((120, 124, 130), 0.9 * a, stroke=10))
        c.drawCircle(cx, cy, R * 0.07, paint((14, 12, 10), a))


class Cord(Item):
    """A bungee cord from a (the brick print) to b (a venture's hook), stretched thin: it shoots out at t_in, and
    snaps back to a at t_back."""
    z = 33

    def __init__(self, a, b, t_in, t_back=None, width=16.0, rgb=(28, 30, 34), fleck=(236, 196, 70), sag=0.05):
        super().__init__(t_in, None, None, True)
        self.a, self.b, self.t_back, self.width, self.rgb, self.fleck, self.sag = a, b, t_back, width, rgb, fleck, sag

    def cues(self):
        out = [("slide", self.t_in, 0.25, {})]
        if self.t_back is not None:
            out.append(("snip", self.t_back + 0.05, 0.45, {}))
        return out

    def bounds(self, res):
        return skia.Rect.MakeLTRB(min(self.a[0], self.b[0]) - 300, min(self.a[1], self.b[1]) - 300,
                                  max(self.a[0], self.b[0]) + 300, max(self.a[1], self.b[1]) + 600)

    def end(self, t):
        u = ease_out_cubic(ramp(t, self.t_in, 0.3))
        if self.t_back is not None and t >= self.t_back:
            v = ramp(t, self.t_back, 0.16)
            u *= 1 - v * v
        return u

    def draw(self, c, res, t):
        u = self.end(t)
        if u <= 0.01:
            return
        (ax, ay), (bx, by) = self.a, self.b
        ex, ey = ax + (bx - ax) * u, ay + (by - ay) * u
        L = math.hypot(ex - ax, ey - ay)
        mx, my = (ax + ex) / 2, (ay + ey) / 2 + self.sag * L * (1 - 0.6 * u)
        p = skia.Path(); p.moveTo(ax, ay); p.quadTo(mx, my, ex, ey)
        w = self.width
        sh = skia.Path(p); sh.offset(22, 40)
        c.drawPath(sh, paint((0, 0, 0), 0.4, stroke=w * 1.3, blur=10))
        c.drawPath(p, paint(self.rgb, 1.0, stroke=w))
        fp = paint(self.fleck, 0.9, stroke=w * 0.45)
        fp.setPathEffect(skia.DashPathEffect.Make([w * 0.9, w * 2.2], 0))
        c.drawPath(p, fp)
        for (px, py) in ((ax, ay), (ex, ey)):
            c.drawCircle(px, py, w * 1.35, chrome_paint(px - w, py - w, px + w, py + w))


# ------------------------------------------------------------------ boards, the cash cabinet
class Plank(Item):
    """A pine board on two chrome shelf brackets, dropped into place at t_in; a lumber-mill ink stamp on it."""
    z = 22

    def __init__(self, x0, y0, length, h, t_in, stamp=(), stamp_size=230, brackets=None, pulses=()):
        super().__init__(-5.0, None, None, True)
        self.x0, self.y0, self.L, self.h, self.t_land = x0, y0, length, h, t_in
        self.stamp, self.stamp_size, self.pulses = list(stamp), stamp_size, tuple(pulses)
        self.brackets = brackets or [snap(x0 + 0.18 * length), snap(x0 + length - 0.18 * length)]

    def cues(self):
        return [("drop", self.t_land, 0.55, {}), ("click", self.t_land + 0.05, 0.3, {})] if self.t_land > 0 else []

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.y0 - 600, self.x0 + self.L + 300, self.y0 + self.h + 700)

    def draw(self, c, res, t):
        a, dy = 1.0, 0.0
        if self.t_land > 0:
            t0 = self.t_land - 0.2
            if t < t0 - 0.04:
                a = 0.0
            elif t < self.t_land:
                u = clamp((t - t0) / 0.2)
                dy = -260 * (1 - u * u)
                a = ramp(t, t0 - 0.04, 0.06)
            else:
                v = (t - self.t_land) / 0.18
                dy = -18 * math.sin(math.pi * v) if v < 1 else 0.0
        # the brackets are on the board before the board lands
        for bx in self.brackets:
            yb = self.y0 + self.h
            c.drawRoundRect(skia.Rect.MakeLTRB(bx - 22 + 18, yb - 40 + 30, bx + 22 + 18, yb + 300 + 30), 14, 14,
                            paint((0, 0, 0), 0.5, blur=14))
            c.drawRoundRect(skia.Rect.MakeLTRB(bx - 22, yb - 40, bx + 22, yb + 300), 14, 14,
                            chrome_paint(bx - 22, yb, bx + 22, yb))
            c.drawRoundRect(skia.Rect.MakeLTRB(bx - 40, yb - 6, bx + 40, yb + 34), 8, 8, chrome_paint(bx - 40, yb, bx + 40, yb + 34))
        if a <= 0:
            return
        c.save()
        c.translate(0, dy)
        r = skia.Rect.MakeXYWH(self.x0, self.y0, self.L, self.h)
        c.drawRect(r.makeOffset(16, 52), paint((0, 0, 0), 0.6 * a, blur=40))
        ip = skia.Paint(AntiAlias=True); ip.setAlphaf(a)
        c.save(); c.clipRect(r, skia.ClipOp.kIntersect, True)
        tile_image(c, pine_img(res), skia.Rect.MakeXYWH(self.x0, self.y0, self.L, self.h), self.h * 4.0, ip, clip=False)
        c.restore()
        # the top arris catches the lamp; the foot is in shadow; end grain at both ends
        c.drawRect(skia.Rect.MakeXYWH(self.x0, self.y0, self.L, 22), paint((255, 236, 200), 0.35 * a))
        c.drawRect(skia.Rect.MakeXYWH(self.x0, self.y0 + self.h - 30, self.L, 30), paint((60, 34, 14), 0.35 * a))
        for ex in (self.x0, self.x0 + self.L - 26):
            c.drawRect(skia.Rect.MakeXYWH(ex, self.y0, 26, self.h), paint((150, 96, 50), 0.55 * a))
        c.drawRect(r, paint((120, 80, 44), 0.7 * a, stroke=4))
        u = pulse_u(self.pulses, t, 0.7)
        if u > 0:
            c.drawRect(r.makeOutset(10, 10), paint(REDP, 0.8 * u * a, stroke=22, blur=10))
        # the ink stamp
        if self.stamp:
            s = self.stamp_size
            text = "   ".join(self.stamp)
            w_ = tw(res, text, s, "plate", 0.06)
            pad = 0.45 * s
            sx0 = self.x0 + 110
            sy = self.y0 + self.h / 2
            box = skia.Rect.MakeLTRB(sx0, sy - cap_h(res, "plate", s) / 2 - pad, sx0 + w_ + 2 * pad,
                                     sy + cap_h(res, "plate", s) / 2 + pad)
            c.saveLayerAlpha(box.makeOutset(40, 40), int(225 * a))
            c.drawRoundRect(box, 18, 18, paint(INK, 1.0, stroke=s * 0.07))
            dtext(c, res, text, sx0 + pad, sy + cap_h(res, "plate", s) / 2, s, "plate", paint(INK, 1.0), 0.06)
            wp = skia.Paint(); wp.setBlendMode(skia.BlendMode.kDstOut); wp.setAlphaf(0.6)
            c.drawImageRect(res.wear(), box.makeOutset(20, 20), SAMPLING, wp)
            c.restore()
        c.restore()


class Cabinet(Item):
    """A small steel wall cabinet; its door swings open at t_open on a coin tray with two coins in it."""
    z = 24

    def __init__(self, x0, y0, w, h, t_open, plate="CASH", plate_size=300):
        super().__init__(-5.0, None, None, True)
        self.x0, self.y0, self.w, self.h, self.t_open, self.plate, self.ps = x0, y0, w, h, t_open, plate, plate_size

    def cues(self):
        return [("click", self.t_open, 0.55, {}), ("slide", self.t_open + 0.05, 0.4, {}), ("drop", self.t_open + 0.35, 0.18, {})]

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - self.w, self.y0 - 400, self.x0 + self.w + 400, self.y0 + self.h + 500)

    def opening(self):
        m = 0.075 * self.w
        return skia.Rect.MakeLTRB(self.x0 + m, self.y0 + m, self.x0 + self.w - m, self.y0 + self.h - m)

    def draw(self, c, res, t):
        x0, y0, w, h = self.x0, self.y0, self.w, self.h
        body = skia.Rect.MakeXYWH(x0, y0, w, h)
        c.drawRoundRect(body.makeOffset(30, 70), 30, 30, paint((0, 0, 0), 0.6, blur=60))
        g = skia.GradientShader.MakeLinear([skia.Point(x0, y0), skia.Point(x0 + w, y0 + h)],
                                           [col((118, 132, 124)), col((84, 98, 92)), col((58, 68, 64))], [0.0, 0.5, 1.0])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g)
        c.drawRoundRect(body, 30, 30, gp)
        c.drawRoundRect(body, 30, 30, paint((28, 32, 30), 0.9, stroke=8))
        op = self.opening()
        # the inside: dark back panel, light from above, a black coin tray with four cups, two coins in one
        c.drawRect(op, paint((22, 24, 23)))
        lg = skia.GradientShader.MakeLinear([skia.Point(0, op.top()), skia.Point(0, op.bottom())],
                                            [skia.Color(255, 240, 210, 40), skia.Color(0, 0, 0, 0)])
        lp = skia.Paint(); lp.setShader(lg)
        c.drawRect(op, lp)
        c.drawRect(skia.Rect.MakeLTRB(op.left(), op.top(), op.left() + 40, op.bottom()), paint((0, 0, 0), 0.4))
        tray = skia.Rect.MakeLTRB(op.left() + 60, op.bottom() - 0.34 * op.height(), op.right() - 60, op.bottom() - 40)
        c.drawRoundRect(tray, 24, 24, paint((12, 12, 13)))
        c.drawLine(tray.left() + 20, tray.top() + 10, tray.right() - 20, tray.top() + 10, paint((90, 90, 96), 0.6, stroke=8))
        cups = 4
        cw = (tray.width() - 40 - (cups - 1) * 30) / cups
        for k in range(cups):
            cx0 = tray.left() + 20 + k * (cw + 30)
            cup = skia.Rect.MakeLTRB(cx0, tray.top() + 40, cx0 + cw, tray.bottom() - 26)
            c.drawRoundRect(cup, 30, 30, paint((30, 30, 32)))
            c.drawRoundRect(cup, 30, 30, paint((70, 70, 76), 0.6, stroke=6))
        # two coins lying in the second cup (thin ellipses: seen from the front, a little above)
        cx0 = tray.left() + 20 + 1 * (cw + 30)
        for k, (ox, rgb) in enumerate(((0.33, (222, 176, 82)), (0.66, (196, 198, 202)))):
            ccx, ccy = cx0 + cw * ox, tray.bottom() - 26 - 62 - k * 8
            ov = skia.Rect.MakeLTRB(ccx - cw * 0.27, ccy - 38, ccx + cw * 0.27, ccy + 38)
            c.drawOval(ov.makeOffset(0, 14), paint(lerp(rgb, (0, 0, 0), 0.45)))
            c.drawOval(ov, paint(rgb))
            c.drawOval(ov.makeInset(8, 5), paint(lerp(rgb, (255, 255, 255), 0.3), 0.7, stroke=4))
        # the door: hinged on the left of the opening; swings toward the viewer and round to the left
        u = ease_out_cubic(ramp(t, self.t_open, 0.5))
        th = math.radians(122 * u)
        if self.t_open <= t < self.t_open + 0.62:
            th += math.radians(6 * math.sin((t - self.t_open - 0.5) / 0.12 * math.pi) * (1 if t > self.t_open + 0.5 else 0))
        cs, sn = math.cos(th), math.sin(th)
        hx = op.left()
        dw = op.width() + 0.04 * w
        fx = hx + dw * cs
        grow = 0.07 * h * sn
        quad = skia.Path()
        quad.moveTo(hx, op.top() - 0.02 * h)
        quad.lineTo(fx, op.top() - 0.02 * h - grow)
        quad.lineTo(fx, op.bottom() + 0.02 * h + grow)
        quad.lineTo(hx, op.bottom() + 0.02 * h)
        quad.close()
        if cs < 0:
            c.drawPath(quad, paint((0, 0, 0), 0.5 * min(1, -cs * 2), blur=30))
        if abs(cs) > 0.02:
            outer = cs > 0
            dg = skia.GradientShader.MakeLinear([skia.Point(hx, 0), skia.Point(fx, 0)],
                                                [col((104, 120, 112) if outer else (70, 80, 76)),
                                                 col((80, 94, 88) if outer else (52, 60, 56))])
            dp = skia.Paint(AntiAlias=True); dp.setShader(dg)
            c.drawPath(quad, dp)
            c.drawPath(quad, paint((24, 28, 26), 0.9, stroke=8))
            if outer:
                # the plate and the lock, squeezed with the door
                c.save()
                c.translate(hx, (op.top() + op.bottom()) / 2)
                c.scale(cs, 1 + 0.07 * sn)
                c.translate(-hx, -(op.top() + op.bottom()) / 2)
                pw = tw(res, self.plate, self.ps, "plate", 0.12) + self.ps * 1.6
                ph = cap_h(res, "plate", self.ps) + self.ps * 1.0
                pcx = hx + dw * 0.5
                pr = skia.Rect.MakeXYWH(pcx - pw / 2, op.top() + op.height() * 0.30 - ph / 2, pw, ph)
                c.drawRoundRect(pr.makeOffset(8, 16), 20, 20, paint((0, 0, 0), 0.5, blur=14))
                c.drawRoundRect(pr, 20, 20, paint(FACES["white"][0]))
                dtext(c, res, self.plate, pcx, pr.centerY() + cap_h(res, "plate", self.ps) / 2, self.ps, "plate",
                      paint(FACES["white"][1]), 0.12, "center")
                lx, ly = hx + dw * 0.86, (op.top() + op.bottom()) / 2 + op.height() * 0.08
                c.drawCircle(lx, ly, 58, chrome_paint(lx - 58, ly - 58, lx + 58, ly + 58))
                c.drawRoundRect(skia.Rect.MakeLTRB(lx - 9, ly - 30, lx + 9, ly + 30), 8, 8, paint((20, 20, 22)))
                c.restore()


# ------------------------------------------------------------------ the film
def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    BOARD.make()
    look = dict(board="peg.png", bg=BG, grade=(1.02, 1.0, 0.97), grain=0.02, glow=0.16, vignette=0.6, curve=0.2,
                dim=DIM)
    film = Film(dur, fps=30, look=look)
    pb = PegBoard()
    film.items[film.items.index(film.board)] = pb
    film.board = pb
    kit.use_look("wall")
    film.fade_in, film.fade_out = 0.0, 0.0                         # the last frame IS the first frame
    film.room_tone = [[0, dur]]
    add, cue = film.add, film.cue
    res = doc.res()
    meta = doc.meta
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

    def paint_(text, x, y, size, t=-5.0, **k):
        t = k.pop("t_in", t)
        return add(Paint(text, x, y, size, t, **k))

    def ch(font, size):
        return cap_h(res, font, size)

    def plate(lines, x, y, t=-5.0, **k):
        return add(Plate(lines, x, y, t, **k))

    def plate_h(lines, gap=0.42):
        s0 = max(z for _, z in lines)
        return 2 * 0.52 * s0 + sum(ch("plate", z) for _, z in lines) + sum(gap * z for _, z in lines[1:])

    def ph_h(key, w):
        m = meta[key]
        return w * m["h"] / m["w"]

    def print_(key, cx, hook_y, w, **k):
        hx, hy = snap(cx), snap(hook_y)
        add(Hook(hx, hy))
        return add(HangPrint(key, hx, hy, w, ph_h(key, w), **k))

    # ============================================================ A  HOOK (frame 0): line 1, and the loop
    A0 = 0.0
    t1_four, t1_three = W(1, "four") - 0.05, W(1, "three") - 0.05
    s_q = fit(res, "HOW DID LEGO", CW, "paint", 0.0, cap=700)
    y_q1 = A0 + PAD + ch("paint", s_q)
    y_q2 = y_q1 + 0.30 * s_q + ch("paint", s_q)
    paint_("HOW DID LEGO", XL, y_q1, s_q, align="center")
    paint_("COME BACK?", XL, y_q2, s_q, align="center")
    # the two figures: a plate (year + what) on the left, the painted number right-aligned
    # the two figures: a plate strip (year · what), the painted number under it, full width
    y_r = y_q2 + 300
    s_n = min(fit(res, v, CW * 0.86, "paint", 0.0, cap=1050) for v in (F.LOSS04_TXT, F.PROFIT25_TXT))
    for pl, val, face, rgb, pul, ppul in (([("2004 · NET LOSS", 240)], F.LOSS04_TXT, "red", REDP, (t1_three,), (t1_four,)),
                                          ([("2025 · NET PROFIT", 240)], F.PROFIT25_TXT, "green", GREENP, (), ())):
        plate(pl, XL, y_r, face=face, pulses=ppul)
        y_n = y_r + plate_h(pl) + 150 + ch("paint", s_n)
        paint_(val, XL, y_n, s_n, rgb=rgb, align="center", pulses=pul)
        y_r = y_n + 260
    s_fx = 150
    y_fx = y_r - 40
    plate([(F.FX04_TXT + " · FED G.5A AVERAGE RATE", s_fx)], XL, y_fx, face="black")
    A1 = y_fx + plate_h([("X", s_fx)]) + PAD
    boxA = (XL - BW / 2 - 40, A0 - 60, XL + BW / 2 + 40, A1 + 60)
    geo["A"] = (A0, A1)

    def a_key(t, k=1.0, rot=-0.3, strength=0.24):
        return frame(t, *boxA, rot=rot, k=k, strength=strength, light=(XL, (A0 + A1) / 2 - 300))

    zA = a_key(0.0)
    a_key(t1_three + 0.1, k=1.012, rot=-0.2)
    a_key(E(1) + 0.05, k=1.02, rot=-0.12, strength=0.26)

    # ============================================================ B  SALES (left, below A): line 2
    t2 = L(2)
    t_sales, t_fallen, t_third = W(2, "Sales") - 0.05, W(2, "fallen") - 0.05, W(2, "third") - 0.05
    B0 = A1 + GAP
    s_hb = 560
    y_hb = B0 + PAD + ch("paint", s_hb)
    sales = paint_("SALES", XL - CW / 2, y_hb, s_hb, t2 + 0.05, mode="write", dur=0.4)
    x_rp = XL - CW / 2 + sales.width(res) + 160
    plate([("LEGO GROUP REVENUE", 175)], XL + CW / 2, y_hb - ch("paint", s_hb) / 2 - plate_h([("X", 175)]) / 2,
          t2 + 0.15, face="black", align="right", w=XL + CW / 2 - x_rp)
    plank_h, plank_gap = 420.0, 560.0
    y_p = y_hb + 360
    times = [t_sales + 0.05, t_fallen, t_third]
    planks = []
    for k, (yr, txt_, frac, tt) in enumerate(zip(F.REV_YEARS, F.REV_TXT, F.REV_FRAC, times)):
        ln = CW * frac
        planks.append(add(Plank(XL - CW / 2, y_p, ln, plank_h, tt, stamp=(str(yr), txt_), stamp_size=200)))
        y_p += plank_h + plank_gap
    p4 = planks[-1]
    add(Dashed(p4.x0 + p4.L + 10, p4.y0, XL + CW / 2, p4.y0 + p4.h, t_third + 0.1))
    s_d = 560
    y_d = p4.y0 + p4.h + 230 + ch("paint", s_d)
    paint_(F.DROP_TXT, XL + CW / 2, y_d, s_d, t_third + 0.05, rgb=REDP, align="right", hit=0.3)
    paint_("2002 → 2004", XL - CW / 2, y_d, 300, t_third + 0.25, rgb=CREAM_M, font="paintm", mode="fade", holes=False)
    B1 = y_d + PAD
    boxB = (XL - BW / 2 - 40, B0 - 60, XL + BW / 2 + 40, B1 + 60)
    geo["B"] = (B0, B1)
    frame(t2 + 0.15, *boxB, rot=0.25, strength=0.3)
    frame(t_third + 0.3, *boxB, rot=0.15, k=1.012, strength=0.32, light=(XL, p4.y0))
    frame(E(2) + 0.05, *boxB, rot=0.1, k=1.02, strength=0.32, light=(XL, p4.y0))

    # ============================================================ C  CASH (left, below B): line 3
    t3 = L(3)
    t_by3, t_virt = W(3, "By") - 0.05, W(3, "virtually") - 0.05
    C0 = B1 + GAP
    s_c = 560
    y_c = C0 + PAD + ch("paint", s_c)
    paint_("BY " + F.YEAR03_TXT, XL, y_c, s_c, t_by3 + 0.05, align="center", mode="write", dur=0.45)
    cab_w, cab_h = 1850.0, 1550.0
    cab = add(Cabinet(XL - cab_w / 2 + 420, y_c + 330, cab_w, cab_h, t_virt))
    y_cl = cab.y0 + cab_h + 260
    plate([(F.YEAR03_TXT + " NET LOSS", 230), (F.LOSS03_DKK_TXT, 300)], XL, y_cl, t_virt + 0.35, face="red")
    y_cs = y_cl + plate_h([(F.YEAR03_TXT + " NET LOSS", 230), (F.LOSS03_DKK_TXT, 300)]) + 120
    plate([("KNOWLEDGE@WHARTON · JUL 2012", 150)], XL, y_cs, t_virt + 0.5, face="black")
    C1 = y_cs + plate_h([("X", 150)]) + PAD
    boxC = (XL - BW / 2 - 40, C0 - 60, XL + BW / 2 + 40, C1 + 60)
    geo["C"] = (C0, C1)
    frame(t3 + 0.12, *boxC, rot=-0.25, strength=0.3, light=(XL, cab.y0 + cab_h / 2))
    frame(t_virt + 0.35, *boxC, rot=-0.15, k=1.015, strength=0.32, light=(XL, cab.y0 + cab_h * 0.7))
    frame(E(3) + 0.05, *boxC, rot=-0.1, k=1.022, strength=0.32, light=(XL, cab.y0 + cab_h * 0.7))

    # ============================================================ D  THE REPORT (left, below C): line 4
    t4 = L(4)
    t_rep, t_ser = W(4, "report") - 0.05, W(4, "serious") - 0.05
    D0 = C1 + GAP
    pw_, ph_ = 3000.0, 2550.0
    page = add(Page(XL, D0 + PAD + 60, pw_, ph_, "THE LEGO GROUP", "Annual Report 2004", F.QUOTE_CRISIS,
                    F.QUOTE_CRISIS_HI, t_ser, size=165, rows_before=2, rows_after=3, swing=0.0))
    add(Hook(page.hx, page.hy))
    lay0 = page.layout(res)                                       # the page ends a margin under its last grey row
    page.h = ph_ = lay0["rows"][-1][1] + 165 * 0.67 + 0.08 * pw_ - page.clip_top
    y_rc = page.hy + page.clip_top + ph_ + 200
    rcp = [("RECREATION", 170), ("LEGO GROUP ANNUAL REPORT 2004", 150)]
    plate(rcp, XL, y_rc, face="black")
    D1 = y_rc + plate_h(rcp) + PAD
    boxD = (XL - BW / 2 - 40, D0 - 60, XL + BW / 2 + 40, D1 + 60)
    geo["D"] = (D0, D1)
    hx_, hy_ = page.phrase_center(res)
    frame(t4 + 0.12, *boxD, rot=0.2, strength=0.3, light=(XL, page.hy + page.clip_top + ph_ * 0.45))
    lay = page.layout(res)
    wy = [yb for _, _, yb in lay["words"]]
    boxS = (page.hx + lay["x0"] - 160, page.hy - 140, page.hx + lay["x1"] + 160, D1 - PAD + 80)
    frame(t_ser + 0.15, *boxS, rot=0.1, strength=0.36, zmax=1.25, light=(hx_, hy_))
    frame(E(4) + 0.05, *boxS, rot=0.05, k=1.02, strength=0.36, zmax=1.25, light=(hx_, hy_))

    # ============================================================ right column, top down: Lsn, H, F, E
    # ------------------------------------------------ the lesson (line 12)
    t12 = L(12)
    t_thin, t_cust = W(12, "thin") - 0.05, W(12, "customers") - 0.05
    G0 = 0.0
    lp = [("THE LESSON", 230)]
    plate(lp, XR, G0 + PAD, face="black")
    s_l1 = fit(res, "TOO THIN?", CW * 0.8, "paint", 0.0, cap=760)
    y_l1 = G0 + PAD + plate_h(lp) + 260 + ch("paint", s_l1)
    paint_("TOO THIN?", XR, y_l1, s_l1, t_thin, align="center", mode="write", dur=0.35)
    pL = print_("P01", XR, y_l1 + 200, CW - 300, swing=0.0)
    s_l2 = fit(res, "BACK TO THE CORE", CW, "paint", 0.0, cap=640)
    y_l2 = pL.world_rect().bottom() + 250 + ch("paint", s_l2)
    paint_("BACK TO THE CORE", XR, y_l2, s_l2, t_cust, rgb=GREENP, align="center", mode="write", dur=0.5)
    G1 = y_l2 + PAD
    boxG = (XR - BW / 2 - 40, G0 - 60, XR + BW / 2 + 40, G1 + 60)
    geo["Lsn"] = (G0, G1)

    # ------------------------------------------------ H  2025 (line 11)
    t11 = L(11)
    t_rec, t_two11 = W(11, "record") - 0.05, W(11, "two") - 0.05
    H0 = G1 + GAP
    s_y25 = 520
    y_y25 = H0 + PAD + ch("paint", s_y25)
    paint_(F.YEAR25_TXT, XR - CW / 2, y_y25, s_y25)
    rp = [("RECORD", 300)]
    plate(rp, XR + CW / 2, y_y25 - ch("paint", s_y25) / 2 - plate_h(rp) / 2, t_rec, face="green", align="right", rot=-2.0,
          gain=0.5)
    wH = 1900.0
    pH = print_("P04", XR, y_y25 + 300, wH, swing=0.0)
    s_25 = fit(res, F.PROFIT25_TXT, CW, "paint", 0.0, cap=1000)
    y_25 = pH.world_rect().bottom() + 250 + ch("paint", s_25)
    paint_(F.PROFIT25_TXT, XR, y_25, s_25, t_two11, rgb=GREENP, align="center", q_from=t11, hit=0.35)
    hp1 = [(f"NET PROFIT {F.PROFIT25_DKK_TXT} · REVENUE {F.REV25_DKK_TXT}", 175)]
    y_h1 = y_25 + 230
    plate(hp1, XR, y_h1, t_two11 + 0.25, face="green")
    hp2 = [(F.FX25_TXT + " · LEGO GROUP, MAR 10, 2026", 150)]
    y_h2 = y_h1 + plate_h(hp1) + 110
    plate(hp2, XR, y_h2, t_two11 + 0.4, face="black")
    H1 = y_h2 + plate_h(hp2) + PAD
    boxH = (XR - BW / 2 - 40, H0 - 60, XR + BW / 2 + 40, H1 + 60)
    geo["H"] = (H0, H1)

    # ------------------------------------------------ F  2005 (line 10)
    t10 = L(10)
    t_five10, t_ceo, t_prof = W(10, "five") - 0.05, W(10, "CEO") - 0.05, W(10, "profit") - 0.05
    t_back10 = W(10, "back") - 0.05
    F0 = H1 + GAP
    s_05 = 900
    y_05 = F0 + PAD + ch("paint", s_05)
    paint_(F.YEAR05_TXT, XR, y_05, s_05, t_five10, rgb=GREENP, align="center", hit=0.3)
    fp1 = [("CEO: " + F.CEO.upper(), 220)]
    y_f1 = y_05 + 240
    plate(fp1, XR, y_f1, t_ceo, face="white")
    k_ch = 1100.0 / (F.NET_LOSS_2004 / 1e6)                     # world px per DKK million, both bars
    h_loss, h_prof = F.NET_LOSS_2004 / 1e6 * k_ch, F.NET_PROFIT_2005 / 1e6 * k_ch
    s_v = 300
    xb4, xb5, wb = XR - 1300, XR + 300, 1000.0                  # bar left edges
    y_v5 = y_f1 + plate_h(fp1) + 260 + ch("paint", s_v)
    y0c = y_v5 + 120 + h_prof                                   # the zero line
    add(PaintBar(xb4, y0c, wb, h_loss, rgb=REDP, up=False, t_fade=t10 - 0.2))
    add(PaintBar(xb5, y0c, wb, h_prof, t_back10, rgb=GREENP, up=True, dur=0.4))
    add(PaintBar(XR - CW / 2, y0c - 12, CW, 24, rgb=CREAM, up=False, t_fade=t10 - 0.2, sound=None))
    paint_("+" + F.PROFIT05_DKK_TXT, xb5 + wb / 2, y_v5, s_v, t_prof, rgb=GREENP, font="paintm", align="center",
           holes=False)
    pl4, pl5 = [("2004 NET LOSS", 190)], [("2005 NET PROFIT", 190)]
    plate(pl4, xb4 + wb / 2, y0c - 110 - plate_h(pl4), t10, face="red", sound=None, w=wb + 120)
    plate(pl5, xb5 + wb / 2, y0c + 110, t_back10 + 0.2, face="green", w=wb + 120)
    y_v4 = y0c + h_loss + 150 + ch("paint", s_v)
    paint_("−" + F.LOSS04_DKK_TXT.replace("DKK ", "DKK "), xb4 + wb / 2, y_v4, s_v, t10, rgb=REDP, font="paintm",
           align="center", mode="fade", holes=False)
    fp3 = [("NBC NEWS / AP · FEB 15, 2006", 150), ("LEGO GROUP ANNUAL REPORT 2004", 150)]
    y_f3 = y_v4 + 200
    plate(fp3, XR, y_f3, t_prof + 0.2, face="black")
    F1 = y_f3 + plate_h(fp3) + PAD
    boxF = (XR - BW / 2 - 40, F0 - 60, XR + BW / 2 + 40, F1 + 60)
    geo["F"] = (F0, F1)

    # ------------------------------------------------ E  THE SHADOW BOARD (lines 5-9)
    t5, t6, t7, t8, t9 = L(5), L(6), L(7), L(8), L(9)
    t_theme, t_video, t_films5 = W(5, "theme") - 0.05, W(5, "video") - 0.05, W(5, "films") - 0.05
    t_less = W(6, "less") - 0.05
    t_sold, t_seventy, t_black = W(7, "sold") - 0.05, W(7, "seventy") - 0.05, W(7, "Blackstone") - 0.05
    t_games8, t_films8, t_contr, t_thou = (W(8, "Games") - 0.05, W(8, "films") - 0.05, W(8, "contracted") - 0.05,
                                            W(8, "thousand") - 0.05)
    t_classic = W(9, "classic") - 0.05
    t_pct = W(7, "percent") - 0.05
    E0 = F1 + GAP
    s_dl = 760
    y_dl = E0 + PAD + ch("paint", s_dl)
    paint_("DO LESS", XR, y_dl, s_dl, t_less, align="center", mode="write", dur=0.4)
    # row 1: three ventures across, one hook each, on the hole grid (pitch 4 holes = 1024 world px)
    y_h1r = snap(y_dl + 360)
    xs = [snap(XR) - 4 * HP, snap(XR), snap(XR) + 4 * HP]
    wP = 900.0
    parks = add(HangPrint("P02", xs[0], y_h1r, wP, ph_h("P02", wP), t_in=t_theme, t_off=t_pct,
                          exit=(-2400.0, -500.0), drop=320, swing=1.8))
    add(Hook(parks.hx, parks.hy))
    rP = parks.world_rect()
    add(Outline(("rect", rP.left() - 40, rP.top() - 40, rP.right() + 40, rP.bottom() + 40, 26), pulses=(t_pct + 0.35,)))
    wGp = 900.0
    games = add(Gamepad(xs[1], y_h1r, wGp, cable=200.0, t_in=t_video, t_off=t_games8 + 0.15, exit=(300.0, -2600.0),
                        drop=320, swing=2.2))
    add(Hook(games.hx, games.hy))
    add(Outline(("path", games.outline_path(40)), pulses=(t_games8 + 0.5,)))
    gw, gh, gcy = games.dims()
    rR = 400.0
    reel = add(Reel(xs[2], y_h1r + 2 * HP, rR, t_in=t_films5, t_off=t_films8 + 0.12, exit=(2400.0, -500.0), drop=320, swing=2.0))
    add(Hook(reel.hx, reel.hy))
    rcx, rcy = reel.center()
    add(Outline(("circle", reel.hx + rcx, reel.hy + rcy, rR + 40), pulses=(t_films8 + 0.45,)))
    row1_bot = max(rP.bottom() + 40, games.hy + gcy + gh * 0.28 + gw * 0.17 + 40, reel.hy + rcy + rR + 40)
    s_nm = 230
    y_nm = row1_bot + 110
    for hx_, name, tt in ((parks.hx, "PARKS", t_theme), (games.hx, "GAMES", t_video), (reel.hx, "FILMS", t_films5)):
        plate([(name, s_nm)], hx_, y_nm, tt + 0.15, w=860)
    nm_bot = y_nm + plate_h([("X", s_nm)])
    # short verdicts screwed over the empty outlines once the things are gone; the details on wide plates below
    for hx_, vpl, cy_, tt, rot in ((parks.hx, [(F.STAKE_TXT, 300), ("SOLD", 220)], rP.centerY(), t_pct + 0.6, -3.0),
                                   (games.hx, [("OUT", 300)], games.hy + gcy, t_contr, 2.5),
                                   (reel.hx, [("OUT", 300)], reel.hy + rcy, t_contr + 0.15, -2.0)):
        plate(vpl, hx_, cy_ - plate_h(vpl) / 2, tt, face="red", gain=0.5, rot=rot)
    d7 = [("TO BLACKSTONE", 260), (f"FOR {F.PARKS_PRICE_TXT}", 280)]
    y_d7 = nm_bot + 150
    plate(d7, XR, y_d7, t_black - 0.05, face="red", gain=0.55, w=CW - 200)
    d8 = [("GAMES + FILMS: CONTRACTED OUT", 200)]
    y_d8 = y_d7 + plate_h(d7) + 110
    plate(d8, XR, y_d8, t_contr + 0.3, face="red", gain=0.45, w=CW - 200)
    jp = [(F.JOBS_TXT, 270)]
    y_jp = y_d8 + plate_h(d8) + 110
    plate(jp, XR, y_jp, t_thou, face="red", gain=0.55)
    jp_bot = y_jp + plate_h(jp)
    # row 2: the core, the brick print, under the three
    y_h2r = snap(jp_bot + 420)
    wC = 1600.0
    core = add(HangPrint("P03", snap(XR), y_h2r, wC, ph_h("P03", wC), swing=0.0))
    add(Hook(core.hx, core.hy))
    rC = core.world_rect()
    add(Outline(("rect", rC.left() - 46, rC.top() - 46, rC.right() + 46, rC.bottom() + 46, 30)))
    y_core_pl = rC.bottom() + 46 + 120
    cpl = [("THE CORE", 300)]
    plate(cpl, core.hx, y_core_pl, t_classic, face="green", gain=0.55)
    cq = [("ANNUAL REPORT 2004:", 150), ("“CLASSIC, CORE PRODUCTS”", 190)]
    y_cq = y_core_pl + plate_h(cpl) + 90
    plate(cq, core.hx, y_cq, t_classic + 0.3, face="black")
    E1 = y_cq + plate_h(cq) + PAD
    geo["E"] = (E0, E1)
    # the cords: from the brick print's top corners up to each venture's hook, stretched thin; they snap back
    add(Cord((rC.left() + 120, rC.top() + 30), (parks.hx, parks.hy), t_theme - 0.02, t_pct))
    add(Cord((core.hx, core.hy - 40), (games.hx, games.hy), t_video - 0.02, t_games8 + 0.15))
    add(Cord((rC.right() - 120, rC.top() + 30), (reel.hx, reel.hy), t_films5 - 0.02, t_films8 + 0.12))

    x0E, x1E = XR - BW / 2 - 40, XR + BW / 2 + 40
    boxRow5 = (x0E, y_h1r - 460, x1E, nm_bot + 100)
    boxE = (x0E, E0 - 60, x1E, E1 + 60)
    box7 = (x0E, E0 - 60, x1E, y_d7 + plate_h(d7) + 100)
    box8 = (x0E, E0 - 60, x1E, jp_bot + 100)
    boxCore = (rC.left() - 330, rC.top() - 420, rC.right() + 330, y_cq + plate_h(cq) + 120)
    frame(t5 + 0.1, *boxRow5, rot=0.2, strength=0.26, light=(XR, y_h1r + 500))
    frame(E(5) + 0.05, *boxRow5, rot=0.12, k=1.012, strength=0.26, light=(XR, y_h1r + 500))
    box6 = (x0E, E0 - 60, x1E, nm_bot + 100)
    frame(t6 + 0.2, *box6, rot=0.0, strength=0.24, light=(XR, (E0 + nm_bot) / 2))
    frame(t_less + 0.3, *box6, rot=-0.08, k=1.012, strength=0.24, light=(XR, (E0 + nm_bot) / 2))
    frame(t7 + 0.1, *box7, rot=-0.3, strength=0.42, radius=1500.0, light=(parks.hx + 300, rP.centerY() + 300))
    frame(t_black + 0.4, *box7, rot=-0.2, k=1.015, strength=0.36, radius=2000.0, light=(XR - 300, y_d7))
    frame(t8 + 0.1, *box8, rot=0.1, k=1.0, strength=0.4, radius=1800.0, light=((games.hx + reel.hx) / 2, rP.centerY() + 300))
    frame(t_contr + 0.35, *box8, rot=0.05, k=1.012, strength=0.36, radius=2200.0,
          light=((games.hx + reel.hx) / 2, y_d8))
    frame(E(8) + 0.02, *box8, rot=0.0, k=1.024, strength=0.36, radius=2200.0, light=(XR, y_d8 + 200))
    frame(t9 + 0.15, *boxCore, rot=-0.15, strength=0.4, zmax=1.15, light=(core.hx, rC.centerY()))
    frame(t_classic + 0.35, *boxCore, rot=-0.05, k=1.025, strength=0.42, zmax=1.15, light=(core.hx, rC.centerY()))
    frame(E(9) + 0.05, *boxCore, rot=0.0, k=1.035, strength=0.42, zmax=1.15, light=(core.hx, rC.centerY()))

    # ------------------------------------------------ camera: F, H, the lesson
    frame(t10 + 0.15, *boxF, rot=0.2, strength=0.3)
    frame(t_prof + 0.3, *boxF, rot=0.1, k=1.015, strength=0.32)
    frame(E(10) + 0.22, *boxF, rot=0.05, k=1.022, strength=0.32)
    frame(t11 + 0.3, *boxH, rot=-0.2, strength=0.3, light=(XR, (H0 + H1) / 2))
    frame(t_two11 + 0.3, *boxH, rot=-0.1, k=1.012, strength=0.32, light=(XR, y_25 - s_25 * 0.3))
    frame(E(11) + 0.05, *boxH, rot=0.0, k=1.02, strength=0.32, light=(XR, y_25 - s_25 * 0.3))
    frame(t12 + 0.15, *boxG, rot=0.2, strength=0.3, zmax=1.0)
    frame(t_cust + 0.3, *boxG, rot=0.1, k=1.012, strength=0.3, zmax=1.0)

    # ============================================================ the loop: left onto the frame-0 key of A
    hold0 = math.ceil((dur - 0.6) * 30) / 30
    t_A = hold0 - 0.06
    t_back = t_A - 0.6
    frame(t_back, *boxG, rot=0.05, k=1.02, strength=0.3, zmax=1.0)
    a_key(t_A, k=1.0, rot=-0.3)

    def wob(t):
        hx = 7 * math.sin(t * 0.83 + 1.3) + 4 * math.sin(t * 1.71 + 0.2) + 2.5 * math.sin(t * 3.3)
        hy = 6 * math.sin(t * 0.67 + 2.1) + 3.5 * math.sin(t * 1.93 + 1.1) + 2 * math.sin(t * 2.9 + 0.5)
        hr = 0.12 * math.sin(t * 0.51 + 0.4) + 0.05 * math.sin(t * 1.37)
        return hx, hy, hr
    k0 = [k for k in film.cam_keys if k[0] == 0.0][0]
    w0 = wob(0.0)
    n0 = int(math.ceil((dur - 0.6) * 30))
    hold = [n / 30 for n in range(n0, int(math.floor(dur * 30)) + 1)] + [dur]
    assert t_A < hold[0] - 0.05 and t_back > t_cust + 0.5, ("no room for the loop hold", t_back, t_A, hold[0])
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
    add(Band(film, 0.066, 0.016, top=True))                        # the captions sit on the plain board
    add(Disclaimer(F.DISCLAIMER_TXT))
    cue("whoosh", t_back + 0.2, 0.3)
    cue("whoosh", t5 - 0.25, 0.25)
    cue("riser", t11 - 0.4, 0.12, dur=max(0.6, t_two11 - t11 + 0.4))
    film._zA = zA
    film._layout = geo
    film._timing_report = T.report()
    return film
