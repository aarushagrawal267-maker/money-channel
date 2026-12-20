"""112 IS McDONALD'S A REAL ESTATE COMPANY? $10.4B IN RENT.  Vertical Short (1080x1920) on this film's own board,
THE SURVEYOR'S PLAT (make_board.py): a county plat inked on ivory drafting linen, seen straight on under a warm lamp.
The whole board is one plat of an imaginary town. MAIN STREET runs down the middle; every block of lots is one beat
of the story, and the camera travels block to block along the streets. Everything on it is drafting:

  black India ink   lot lines, block lines, dimension lines, the big drafted figures (Antonio), printed small type
  RED ink           what McDonald's holds: property lines (dash-dot), hatched land and buildings, rent
  BLUE ink          the restaurant business: franchisees, the restaurant they run, royalties
  graphite grey     what McDonald's runs itself, notes, scales

plus the draughtsman's hand (Architects Daughter) for remarks, photo prints held by round drafting dots, an
engineer's boxwood scale that measures the dollars, a rubber stamp, a north arrow and a title block for the lesson.

Remake of 056_mcdonalds_rent: every figure comes from facts.py (the old spec's constants and asserts, plus checks of
every string shown); script.json fact_notes maps them line by line. Nothing was researched again. Figures appear whole
on their word (mode "land") or as question marks until spoken (q_from): no frame shows a passing number. Parcels grow
(a picture of an amount, not a number); the unit charts are drawn to scale from facts.py.

    left column (x = XL, going down)            right column (x = XR, going UP)
    A  HOOK (frame 0; lines 1-2, 12): BURGER     G  THE TITLE BLOCK (lines 11-12): THE LESSON
       COMPANY?, the restaurant print on its     F  RESTAURANT MARGINS (line 10): 91%, one parcel cut at 0.907
       red-lined lot, $10.4B IN RENT 2025        E  PAID BY FRANCHISEES (lines 6-9): parcels on an engineer's
    B  95% FRANCHISED (line 3): a block of 20       scale: royalties $6.0B, rent $10.4B, own restaurants' sales
       lots, 19 washed blue                         $9.7B, the twist stamp, RENT > SALES
    C  WHO HOLDS WHAT (line 4): one lot as a     D  OWNED BY McDONALD'S (line 5): 5 x 5 lots (56% land hatched)
       site plan: the counter print inside the      and 5 x 5 footprints (80% of buildings inked)
       building, land and building go red

Camera: A, down MAIN ST to B, down to C, across to D, up to E (three stops), up to F, up to G, then a whip left
across MAIN ST onto the frame-0 key of A: the last frame is the first frame, so the Short loops.

World units are 4K px at zoom 1; a vertical frame at zoom z shows 3840/z x 6827/z. Every block is framed between 8.5 %
and 64.5 % of the height (clear of the player's top icons, the fixed source line at 68.7 % and the caption band),
inside the left 86 % and 6 % in from the left; kit.CaptionBand redraws the linen below 65.5 %, TopBand above 6.6 %.

Items written here: LinenBoard, Veil, TopBand, Disclaimer, Ink (lettering: land / write / fade / q_from), Rule (ink
lines that draw on: dash-dot property lines, arrows), Hatch (hatching and washes that sweep in: parcels, lots), DraftDot,
EngScale (the boxwood scale), RecStamp, LabelBar, NorthArrow, PlatBase (blocks, streets, names, monuments).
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
from engine import (SAMPLING, Board, Film, Item, PenMark, Print, clamp, ease_in_out,  # noqa: E402
                    ease_out_cubic, paint, partial_path, ramp, text_width, tile_image)

# ------------------------------------------------------------------ the look
LINEN = (233, 231, 221)          # the cloth
INK = (24, 26, 34)               # India ink
INK_M = (88, 90, 98)             # small print, graphite notes
PENCIL = (150, 150, 152)         # construction lines, centre lines
RED = (190, 34, 26)              # McDonald's holds it: property, rent
RED_W = (232, 160, 150)          # red wash
BLUE = (24, 72, 156)             # the restaurant business: franchisees, royalties
BLUE_W = (170, 196, 234)         # blue wash
GRAPH = (112, 112, 118)          # what McDonald's runs itself
VIOLET = (92, 58, 150)           # the recorder's rubber stamp
BOX = (226, 204, 156)            # boxwood
BG = (214, 210, 198)
DIM = (96, 88, 76)

XL, XR = -2300.0, 2300.0         # column centres; MAIN ST between them
BW = 3400.0                      # block width
PAD = 160.0                      # content inset from the block line
CW = BW - 2 * PAD                # content width (3080)
STREET = 900.0                   # an east-west street between two blocks
FH = kit.FORMATS["short"]["fh"]
FW = kit.FW
TOP_F, BOT_F = 0.085, 0.645      # a framed block sits between 8.5 % and 64.5 % of the height
LEFT_F, RIGHT_F = 0.06, 0.86     # ... and between 6 % and 86 % of the width


# ------------------------------------------------------------------ helpers
def col(rgb, a=1.0):
    return skia.Color(int(rgb[0]), int(rgb[1]), int(rgb[2]), int(255 * clamp(a)))


def lerp(a, b, u):
    return tuple(int(x + (y - x) * u) for x, y in zip(a, b))


_CAP = {}


def cap_h(res, font, size):
    if font not in _CAP:
        f = res.font(font, 1000)
        _CAP[font] = -f.getPath(f.textToGlyphs("H")[0]).computeTightBounds().top() / 1000
    return _CAP[font] * size


def tw(res, text, size, font="plat", track=0.0):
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


def pulse_k(pulses, t, dur=0.7, amp=0.07):
    k = 1.0
    for tp in pulses:
        if tp <= t < tp + dur:
            k *= 1 + amp * math.sin(math.pi * (t - tp) / dur)
    return k


def rect_pts(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)]


def board_patch(c, res, board, r, t):
    c.save(); c.clipRect(r, skia.ClipOp.kIntersect, True)
    board.draw(c, res, t)
    c.restore()


# ------------------------------------------------------------------ the board
class LinenBoard(Board):
    """The drafting linen: make_board.py's 2048 px tile drawn 4096 world px wide. It fills res.imgs['linen.png'],
    which kit.CaptionBand, TopBand and Veil then reuse."""

    def __init__(self):
        super().__init__("linen.png", tile=4096)

    def draw(self, c, res, t):
        if "linen.png" not in res.imgs:
            im = Image.open(res.prep / "linen.png").convert("RGBA")
            side = int(min(2048, max(512, 2048 * res.scale / 0.28)))
            if im.size[0] > side:
                im = im.resize((side, side), Image.LANCZOS)
            arr = np.ascontiguousarray(np.asarray(im))
            res.imgs["linen.png"] = skia.Image.fromarray(arr, colorType=skia.ColorType.kRGBA_8888_ColorType).withDefaultMipmaps()
        tile_image(c, res.imgs["linen.png"], res.view, self.tile, clip=False)


class Veil(Item):
    """An old block fades back into the cloth: the linen drawn again over a world rectangle at `strength`, with
    feathered edges; t_out lifts it."""
    z = 90

    def __init__(self, film, x0, y0, x1, y1, t_in, t_out=None, strength=0.8, dur=0.5):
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
        fp = skia.Paint(AntiAlias=True, Color=skia.Color(255, 255, 255, 255))
        fp.setBlendMode(skia.BlendMode.kDstIn)
        fp.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 160))
        c.drawRect(self.rect.makeInset(260, 260), fp)
        c.restore()


class TopBand(Item):
    """Keeps the top of the frame clean (YouTube's icons sit there): the plain linen redrawn over the top `top`
    share of the frame, fading out over `soft` below it."""
    z = 95

    def __init__(self, film, top=0.066, soft=0.016):
        super().__init__(-5.0, None, None, False)
        self.board, self.top, self.soft = film.board, top, soft

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, H = size.width(), size.height()
        y1, y2 = H * self.top, H * (self.top + self.soft)
        m = c.getTotalMatrix()
        c.save(); c.resetMatrix()
        band = skia.Rect.MakeLTRB(0, 0, W, y2)
        c.saveLayer(band, None)
        c.setMatrix(m)
        tile_image(c, res.imgs.get("linen.png") or res.image(self.board.texture, 1024), res.view, self.board.tile, clip=False)
        c.resetMatrix()
        g = skia.GradientShader.MakeLinear([skia.Point(0, y1), skia.Point(0, y2)], [skia.Color(0, 0, 0, 255), skia.Color(0, 0, 0, 0)])
        mp = skia.Paint(); mp.setShader(g); mp.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(band, mp)
        c.restore(); c.restore()


class Disclaimer(Item):
    """The source and not-advice line, fixed to the frame just above the caption band, all film long."""
    z = 97

    def __init__(self, text, frac_y=0.687, size_frac=0.0172):
        super().__init__(-5.0, None, None, False)
        self.text, self.fy, self.fs = text, frac_y, size_frac

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, H = size.width(), size.height()
        c.save(); c.resetMatrix()
        fs = min(H * self.fs, fit(res, self.text, 0.80 * W, "printb", 0.05))
        x, y = 0.465 * W, H * self.fy
        dtext(c, res, self.text, x, y, fs, "printb", paint(INK_M, 0.9), 0.05, "center")
        c.restore()


# ------------------------------------------------------------------ lettering
class Ink(Item):
    """Lettering in ink. mode "land": appears whole at t_in with a small pop (never a partial or passing number);
    "write": lettered on left to right over `dur`; "fade": rises in. t_in <= 0: on the plat from the start.
    q_from shows question marks for the digits from q_from until t_in. knock=True redraws the linen behind the
    words first (a label that breaks a line). y is the baseline."""
    z = 60

    def __init__(self, text, x, y, size, t_in=-5.0, rgb=INK, font="plat", align="left", track=0.02, max_w=None,
                 mode="land", dur=0.35, t_out=None, rot=0.0, q_from=None, pulses=(), hit=None, sound=None, alpha=1.0,
                 knock=False, board=None, z=None, q_rgb=None):
        super().__init__(t_in if q_from is None else q_from, t_out, z, True)
        self.q_rgb = q_rgb
        self.text, self.x, self.y, self.size, self.rgb, self.font, self.align = text, x, y, size, rgb, font, align
        self.track, self.max_w, self.mode, self.dur, self.rot = track, max_w, mode, dur, rot
        self.q_from, self.pulses, self.hit, self.sound, self.alpha = q_from, tuple(pulses), hit, sound, alpha
        self.knock, self.board = knock, board
        self.t_land = t_in

    def cues(self):
        if self.t_land <= 0:
            return []
        out = []
        if self.hit:
            out.append(("impact", self.t_land, self.hit, {}))
        if self.sound:
            out.append((self.sound, self.t_land, 0.3, {}))
        elif self.mode == "write":
            out.append(("pencil", self.t_land, 0.3, {"dur": round(max(0.3, self.dur), 2)}))
        return out

    def _size(self, res):
        if self.max_w:
            return min(self.size, self.max_w / max(1e-6, tw(res, self.text, 1000, self.font, self.track)) * 1000)
        return self.size

    def width(self, res):
        return tw(res, self.text, self._size(res), self.font, self.track)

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
        text, rgb, k, dy, clipu = self.text, self.rgb, 1.0, 0.0, None
        if self.q_from is not None and t < self.t_land:
            text = "".join("?" if ch.isdigit() else ch for ch in self.text)
            rgb = self.q_rgb or lerp(self.rgb, LINEN, 0.5)
            a *= ramp(t, self.q_from, 0.25) if self.q_from > 0 else 1.0
        elif self.t_land > 0:
            if self.mode == "land":
                if t < self.t_land:
                    return
                a *= ramp(t, self.t_land, 0.05)
                k = 1 + 0.09 * (1 - ease_out_cubic(ramp(t, self.t_land, 0.3)))
            elif self.mode == "write":
                u = ramp(t, self.t_land, self.dur)
                if u <= 0:
                    return
                clipu = u
            else:
                u = ramp(t, self.t_land, 0.3)
                a *= u
                dy = (1 - ease_out_cubic(u)) * size * 0.12
        if a <= 0:
            return
        k *= pulse_k(self.pulses, t)
        w = tw(res, text, size, self.font, self.track)
        x0 = self.x - w / 2 if self.align == "center" else self.x - w if self.align == "right" else self.x
        ch = cap_h(res, self.font, size)
        y = self.y + dy
        c.save()
        if self.rot:
            c.rotate(self.rot, self.x, self.y)
        if k != 1.0:
            cx_, cy_ = x0 + w / 2, y - ch * 0.5
            c.translate(cx_, cy_); c.scale(k, k); c.translate(-cx_, -cy_)
        if self.knock and self.board is not None:
            pad = size * 0.22
            r = skia.Rect.MakeLTRB(x0 - pad, y - ch - pad, x0 + w + pad, y + size * 0.12 + pad * 0.6)
            c.saveLayerAlpha(r, int(255 * clamp(a)))
            board_patch(c, res, self.board, r, t)
            c.restore()
        if clipu is not None:
            c.clipRect(skia.Rect.MakeLTRB(x0 - size * 0.2, y - size * 1.5, x0 - size * 0.1 + (w + size * 0.3) * clipu, y + size * 0.6))
        dtext(c, res, text, x0 + size * 0.006, y + size * 0.008, size, self.font, paint(rgb, 0.22 * a, blur=size * 0.012),
              self.track)                                                  # the ink sinks into the cloth a little
        dtext(c, res, text, x0, y, size, self.font, paint(rgb, 0.95 * a), self.track)
        c.restore()


# ------------------------------------------------------------------ ink lines and hatching
class Rule(Item):
    """Ink lines that draw on like a ruling pen (t_in > 0) or are on the plat from the start. paths: lists of points.
    dash: interval list (a property line is long-dash, dot, dot). arrows: [(path index, 'start' | 'end'), ...]."""
    z = 30

    def __init__(self, paths, t_in=-5.0, dur=0.5, rgb=INK, width=12.0, dash=None, t_out=None, alpha=1.0, arrows=(),
                 head=None, z=None, sound="pencil", pulses=()):
        super().__init__(t_in, t_out, z, sound is not None)
        self.paths = [list(p) for p in paths]
        self.dur, self.rgb, self.width, self.dash, self.alpha = dur, rgb, width, dash, alpha
        self.arrows, self.head, self.sound, self.pulses = list(arrows), head or width * 4.2, sound, tuple(pulses)
        self.path = skia.Path()
        for pts in self.paths:
            self.path.moveTo(*pts[0])
            for p in pts[1:]:
                self.path.lineTo(*p)
        xs = [p[0] for pts in self.paths for p in pts]
        ys = [p[1] for pts in self.paths for p in pts]
        self.box = skia.Rect.MakeLTRB(min(xs) - 300, min(ys) - 300, max(xs) + 300, max(ys) + 300)

    def cues(self):
        if self.t_in <= 0 or not self.sound:
            return []
        return [(self.sound, self.t_in, 0.32, {"dur": round(max(0.3, self.dur), 2)} if self.sound == "pencil" else {})]

    def bounds(self, res):
        return self.box

    def _head(self, c, pts, end, a, wd):
        (x1, y1), (x0, y0) = (pts[-1], pts[-2]) if end == "end" else (pts[0], pts[1])
        L = math.hypot(x1 - x0, y1 - y0) or 1
        dx, dy = (x1 - x0) / L, (y1 - y0) / L
        h = self.head
        p = skia.Path()
        p.moveTo(x1 + dx * wd * 0.6, y1 + dy * wd * 0.6)
        p.lineTo(x1 - dx * h - dy * h * 0.36, y1 - dy * h + dx * h * 0.36)
        p.lineTo(x1 - dx * h * 0.8, y1 - dy * h * 0.8)
        p.lineTo(x1 - dx * h + dy * h * 0.36, y1 - dy * h - dx * h * 0.36)
        p.close()
        c.drawPath(p, paint(self.rgb, a))

    def draw(self, c, res, t):
        a = self.alpha * self.fade(t)
        if a <= 0:
            return
        u = 1.0 if self.t_in <= 0 else ease_in_out(ramp(t, self.t_in, self.dur))
        if u <= 0:
            return
        wd = self.width * pulse_k(self.pulses, t, amp=0.35)
        pt = paint(self.rgb, a, stroke=wd)
        if self.dash:
            pt.setPathEffect(skia.DashPathEffect.Make(list(self.dash), 0))
            pt.setStrokeCap(skia.Paint.kButt_Cap)
        c.drawPath(partial_path(self.path, u) if u < 1 else self.path, pt)
        if self.arrows:
            ha = a * ramp(u, 0.9, 0.1)
            if ha > 0:
                for i, end in self.arrows:
                    self._head(c, self.paths[i], end, ha, wd)


class Hatch(Item):
    """A shape (rect tuple or skia.Path) filled with ink hatching and / or a wash or a solid fill, swept in from the
    left ("lr", which is also how a parcel grows), from the top ("tb") or faded ("fade"). edge strokes the outline."""
    z = 20

    def __init__(self, shape, t_in=-5.0, dur=0.45, rgb=RED, pitch=60.0, width=7.0, angle=45.0, wash=None, wash_a=0.0,
                 solid=None, edge=None, edge_w=10.0, sweep="lr", t_out=None, alpha=1.0, sound=None, z=None, hatch=True):
        super().__init__(t_in, t_out, z, sound is not None)
        if isinstance(shape, (tuple, list)):
            p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(*shape)); shape = p
        self.shape = shape
        self.r = shape.getBounds()
        self.dur, self.rgb, self.pitch, self.width, self.angle = dur, rgb, pitch, width, angle
        self.wash, self.wash_a, self.solid, self.edge, self.edge_w = wash, wash_a, solid, edge, edge_w
        self.sweep, self.alpha, self.sound, self.do_hatch = sweep, alpha, sound, hatch
        self._lines = None

    def cues(self):
        return [(self.sound, self.t_in, 0.3, {})] if (self.sound and self.t_in > 0) else []

    def bounds(self, res):
        return self.r.makeOutset(200, 200)

    def lines(self):
        if self._lines is None:
            r = self.r
            p = skia.Path()
            th = math.radians(self.angle)
            dx, dy = math.cos(th), math.sin(th)
            nx, ny = -dy, dx
            cx, cy = r.centerX(), r.centerY()
            R = math.hypot(r.width(), r.height()) / 2 + 10
            n = int(R / self.pitch) + 1
            for i in range(-n, n + 1):
                ox, oy = cx + nx * i * self.pitch, cy + ny * i * self.pitch
                p.moveTo(ox - dx * R, oy - dy * R); p.lineTo(ox + dx * R, oy + dy * R)
            self._lines = p
        return self._lines

    def draw(self, c, res, t):
        a = self.alpha * self.fade(t)
        if a <= 0:
            return
        u = 1.0 if self.t_in <= 0 else ease_in_out(ramp(t, self.t_in, self.dur))
        if u <= 0:
            return
        r = self.r
        c.save()
        if self.sweep == "lr":
            c.clipRect(skia.Rect.MakeLTRB(r.left() - 5, r.top() - 50, r.left() + (r.width() + 10) * u, r.bottom() + 50))
        elif self.sweep == "tb":
            c.clipRect(skia.Rect.MakeLTRB(r.left() - 50, r.top() - 5, r.right() + 50, r.top() + (r.height() + 10) * u))
        else:
            a *= u
        c.save()
        c.clipPath(self.shape, skia.ClipOp.kIntersect, True)
        if self.solid:
            c.drawRect(r, paint(self.solid, a))
        if self.wash:
            c.drawRect(r, paint(self.wash, self.wash_a * a))
        if self.do_hatch:
            c.drawPath(self.lines(), paint(self.rgb, 0.85 * a, stroke=self.width))
        c.restore()
        if self.edge:
            c.drawPath(self.shape, paint(self.edge, a, stroke=self.edge_w))
        c.restore()


class DraftDot(Item):
    """Round drafting-tape dots holding a print down at its corners."""
    z = 14

    def __init__(self, pts, r=95.0, t_in=-5.0, t_out=None):
        super().__init__(t_in, t_out, None, False)
        self.pts, self.r = pts, r

    def bounds(self, res):
        xs = [p[0] for p in self.pts]; ys = [p[1] for p in self.pts]
        return skia.Rect.MakeLTRB(min(xs) - 300, min(ys) - 300, max(xs) + 300, max(ys) + 300)

    def draw(self, c, res, t):
        a = self.fade(t) * (1.0 if self.t_in <= 0 else ramp(t, self.t_in + 0.25, 0.15))
        if a <= 0:
            return
        for x, y in self.pts:
            c.drawCircle(x + 6, y + 10, self.r, paint((0, 0, 0), 0.10 * a, blur=10))
            c.drawCircle(x, y, self.r, paint((238, 228, 200), 0.80 * a))
            c.drawCircle(x, y, self.r, paint((196, 182, 146), 0.55 * a, stroke=5))
            c.drawCircle(x - self.r * 0.28, y - self.r * 0.3, self.r * 0.35, paint((255, 252, 240), 0.35 * a, blur=self.r * 0.2))


class EngScale(Item):
    """An engineer's boxwood scale laid along the parcels: 0 at x0, `unit` world px per major division (one $ billion),
    ticks every tenth, numerals under the majors. Slides in from the left at t_in."""
    z = 34

    def __init__(self, x0, y, unit, n, t_in=-5.0, h=300.0, t_out=None):
        super().__init__(t_in, t_out, None, True)
        self.x0, self.y, self.unit, self.n, self.h = x0, y, unit, n, h
        self.L, self.R = x0 - 110, x0 + unit * n + 110

    def cues(self):
        return [("slide", self.t_in, 0.45, {})] if self.t_in > 0 else []

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.L - 900, self.y - 300, self.R + 300, self.y + self.h + 300)

    def draw(self, c, res, t):
        u = 1.0 if self.t_in <= 0 else ease_out_cubic(ramp(t, self.t_in, 0.5))
        a = self.fade(t) * (1.0 if self.t_in <= 0 else ramp(t, self.t_in, 0.12))
        if a <= 0:
            return
        c.save(); c.translate(-(1 - u) * 700, 0)
        body = skia.Rect.MakeLTRB(self.L, self.y, self.R, self.y + self.h)
        c.drawRect(body.makeOffset(10, 22), paint((0, 0, 0), 0.22 * a, blur=26))
        g = skia.GradientShader.MakeLinear([skia.Point(0, body.top()), skia.Point(0, body.bottom())],
                                           [col(BOX, a), col(lerp(BOX, (255, 245, 220), 0.25), a), col(lerp(BOX, (120, 90, 50), 0.25), a)],
                                           [0.0, 0.35, 1.0])
        bp = skia.Paint(AntiAlias=True); bp.setShader(g)
        c.drawRect(body, bp)
        c.drawLine(self.L, self.y + 6, self.R, self.y + 6, paint((255, 250, 235), 0.6 * a, stroke=6))
        c.drawRect(body, paint((130, 100, 60), 0.6 * a, stroke=4))
        for i in range(self.n * 10 + 1):
            x = self.x0 + i * self.unit / 10
            L = self.h * (0.42 if i % 10 == 0 else 0.28 if i % 5 == 0 else 0.16)
            c.drawLine(x, self.y, x, self.y + L, paint(INK, 0.9 * a, stroke=8 if i % 10 == 0 else 5))
        s = self.h * 0.40
        for i in range(self.n + 1):
            dtext(c, res, str(i), self.x0 + i * self.unit, self.y + self.h * 0.86, s, "printb", paint(INK, 0.92 * a), 0, "center")
        c.restore()


class RecStamp(Item):
    """A recorder's rubber stamp: slams down with overshoot, a double frame, worn ink."""
    z = 66

    def __init__(self, lines, x, y, size, t_in, rot=-6.0, rgb=VIOLET, t_out=None):
        super().__init__(t_in, t_out, None, True)
        self.lines, self.x, self.y, self.size, self.rot, self.rgb = lines, x, y, size, rot, rgb

    def bounds(self, res):
        r = max(len(s) for s in self.lines) * self.size * 0.9 + 400
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def cues(self):
        return [("stamp", self.t_in, 0.9, {})]

    def shakes(self):
        return [(self.t_in + 0.08, 8, 0.3)]

    def draw(self, c, res, t):
        u = ramp(t, self.t_in, 0.14)
        if u <= 0:
            return
        a = self.fade(t) * min(1, u * 3)
        s = 1.6 - 0.6 * ease_out_cubic(u)
        sizes = [self.size * (1.0 if i == 0 else 0.55) for i in range(len(self.lines))]
        w = max(tw(res, ln, sz, "printb", 0.08) for ln, sz in zip(self.lines, sizes))
        h = sum(cap_h(res, "printb", sz) for sz in sizes) + self.size * 0.35 * (len(sizes) - 1)
        pad = self.size * 0.42
        W, H = w + 2 * pad, h + 2 * pad
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot); c.scale(s, s)
        c.saveLayerAlpha(None, int(230 * a))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), 26, 26), paint(self.rgb, 1, stroke=self.size * 0.08))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-W / 2 + pad * 0.3, -H / 2 + pad * 0.3, W - pad * 0.6, H - pad * 0.6), 16, 16),
                    paint(self.rgb, 1, stroke=self.size * 0.03))
        y = -H / 2 + pad
        for ln, sz in zip(self.lines, sizes):
            y += cap_h(res, "printb", sz)
            dtext(c, res, ln, 0, y, sz, "printb", paint(self.rgb, 1), 0.08, "center")
            y += self.size * 0.35
        wp = skia.Paint(); wp.setBlendMode(skia.BlendMode.kDstOut)
        c.drawImageRect(res.wear(), skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), SAMPLING, wp)
        c.restore(); c.restore()


class LabelBar(Item):
    """A coloured label bar (light type on ink colour) that wipes in from the left: a tag on a print."""
    z = 62

    def __init__(self, text, x, y, size, t_in, rgb=BLUE, text_rgb=LINEN, font="printb", t_out=None, align="center"):
        super().__init__(t_in, t_out, None, True)
        self.text, self.x, self.y, self.size, self.rgb, self.text_rgb, self.font, self.align = text, x, y, size, rgb, text_rgb, font, align

    def cues(self):
        return [("slide", self.t_in, 0.35, {})] if self.t_in > 0 else []

    def geom(self, res):
        w = tw(res, self.text, self.size, self.font, 0.06)
        pad = self.size * 0.5
        W, H = w + 2 * pad, self.size * 1.5
        x0 = self.x - W / 2 if self.align == "center" else self.x if self.align == "left" else self.x - W
        return x0, W, H

    def bounds(self, res):
        x0, W, H = self.geom(res)
        return skia.Rect.MakeLTRB(x0 - 200, self.y - 200, x0 + W + 200, self.y + H + 200)

    def draw(self, c, res, t):
        u = 1.0 if self.t_in <= 0 else ease_out_cubic(ramp(t, self.t_in, 0.35))
        a = self.fade(t) * (1.0 if self.t_in <= 0 else ramp(t, self.t_in, 0.08))
        if a <= 0 or u <= 0:
            return
        x0, W, H = self.geom(res)
        c.save()
        c.drawRect(skia.Rect.MakeXYWH(x0 + 8, self.y + 14, W * u, H), paint((0, 0, 0), 0.18 * a, blur=14))
        c.drawRect(skia.Rect.MakeXYWH(x0, self.y, W * u, H), paint(self.rgb, a))
        c.clipRect(skia.Rect.MakeXYWH(x0, self.y, W * u, H))
        dtext(c, res, self.text, x0 + W / 2, self.y + H / 2 + cap_h(res, self.font, self.size) / 2, self.size, self.font,
              paint(self.text_rgb, a), 0.06, "center")
        c.restore()


class NorthArrow(Item):
    """The plat's north arrow: a tall needle, half inked, in a ring, N above."""
    z = 25

    def __init__(self, x, y, h, t_in=-5.0):
        super().__init__(t_in, None, None, False)
        self.x, self.y, self.h = x, y, h

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.h, self.y - self.h, self.x + self.h, self.y + self.h)

    def draw(self, c, res, t):
        a = self.fade(t)
        h, x, y = self.h, self.x, self.y
        r = h * 0.30
        c.drawCircle(x, y, r, paint(INK, 0.85 * a, stroke=8))
        c.drawCircle(x, y, r * 0.86, paint(INK, 0.6 * a, stroke=4))
        left, right = skia.Path(), skia.Path()
        left.moveTo(x, y - h * 0.48); left.lineTo(x - h * 0.10, y + h * 0.10); left.lineTo(x, y + h * 0.02); left.close()
        right.moveTo(x, y - h * 0.48); right.lineTo(x + h * 0.10, y + h * 0.10); right.lineTo(x, y + h * 0.02); right.close()
        c.drawPath(left, paint(INK, 0.92 * a))
        c.drawPath(right, paint(INK, 0.9 * a, stroke=6))
        c.drawLine(x, y + h * 0.02, x, y + h * 0.42, paint(INK, 0.85 * a, stroke=8))
        dtext(c, res, "N", x, y - h * 0.55, h * 0.2, "roman", paint(INK, 0.92 * a), 0, "center")


class PlatBase(Item):
    """The plat itself: block lines with rounded corners (curb returns), iron-pin monuments, dashed street centre
    lines and street names lettered along them (the cloth knocked out behind the words)."""
    z = 2

    def __init__(self, film, blocks, centre_lines, names):
        super().__init__(-5.0, None, None, False)
        self.board, self.blocks, self.centre, self.names = film.board, blocks, centre_lines, names

    def draw(self, c, res, t):
        v = res.view
        for (x0, y0, x1, y1) in self.blocks:
            r = skia.Rect.MakeLTRB(x0, y0, x1, y1)
            if not skia.Rect.Intersects(r.makeOutset(300, 300), v):
                continue
            c.drawRRect(skia.RRect.MakeRectXY(r, 200, 200), paint(INK, 0.78, stroke=14))
            for (px, py) in ((x0 + 110, y0 + 110), (x1 - 110, y0 + 110), (x0 + 110, y1 - 110), (x1 - 110, y1 - 110)):
                c.drawCircle(px, py, 30, paint(INK, 0.7, stroke=6))
                c.drawCircle(px, py, 8, paint(INK, 0.8))
        dp = paint(PENCIL, 0.75, stroke=7)
        dp.setPathEffect(skia.DashPathEffect.Make([150, 90], 0)); dp.setStrokeCap(skia.Paint.kButt_Cap)
        for (x0, y0, x1, y1) in self.centre:
            c.drawLine(x0, y0, x1, y1, dp)
        for text, x, y, rot, size in self.names:
            if not skia.Rect.Intersects(skia.Rect.MakeLTRB(x - 3000, y - 3000, x + 3000, y + 3000), v):
                continue
            c.save(); c.translate(x, y); c.rotate(rot)
            w = tw(res, text, size, "print", 0.32)
            ch = cap_h(res, "print", size)
            r = skia.Rect.MakeLTRB(-w / 2 - size * 0.6, -ch / 2 - size * 0.4, w / 2 + size * 0.6, ch / 2 + size * 0.4)
            c.save(); c.clipRect(r, skia.ClipOp.kIntersect, True)
            c.rotate(-rot); c.translate(-x, -y)
            self.board.draw(c, res, t)
            c.restore()
            dtext(c, res, text, 0, ch / 2, size, "print", paint(INK_M, 0.9), 0.32, "center")
            c.restore()


# ------------------------------------------------------------------ the film
def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    BOARD.make()
    look = dict(board="linen.png", bg=BG, grade=(1.01, 1.0, 0.965), grain=0.014, glow=0.0, vignette=0.42, curve=0.12, dim=DIM)
    film = Film(dur, fps=30, look=look)
    lb = LinenBoard()
    film.items[film.items.index(film.board)] = lb
    film.board = lb
    kit.use_look("paper")
    film.fade_in, film.fade_out = 0.0, 0.0                         # the last frame IS the first frame
    film.room_tone = [[0, dur]]
    add, cue = film.add, film.cue
    res = doc.res()
    meta = doc.meta
    film._frames = []
    veils = []
    geo = {}
    marks = []                                                      # marks on A that must be gone before the loop

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.3, zmax=1.25, radius=None):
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

    def ink(text, x, y, size, t=-5.0, rgb=INK, **k):
        t = k.pop("t_in", t)
        return add(Ink(text, x, y, size, t, rgb=rgb, board=lb, **k))

    def rule(paths, t=-5.0, **k):
        return add(Rule(paths, t, **k))

    def hatch(shape, t=-5.0, **k):
        return add(Hatch(shape, t, **k))

    def veil(x0, y0, x1, y1, t_in, strength=0.78):
        v = add(Veil(film, x0, y0, x1, y1, t_in, strength=strength))
        veils.append(v)
        return v

    def photo_h(key, w):
        m = meta[key]
        return w * m["h"] / m["w"]

    def print_with_dots(key, x, y, w, t_in=-5.0, rot=0.0):
        h = photo_h(key, w)
        b = 0.035 * min(w, h)
        pr = add(Print(key, x, y, w, rot=rot, t_in=t_in, pin=False))
        W_, H_ = w + 2 * b, h + 2 * b
        add(DraftDot([(x - W_ / 2 + 40, y - H_ / 2 + 40), (x + W_ / 2 - 40, y - H_ / 2 + 40),
                      (x - W_ / 2 + 40, y + H_ / 2 - 40), (x + W_ / 2 - 40, y + H_ / 2 - 40)], r=90, t_in=t_in))
        return pr, W_, H_

    def prop_line(x0, y0, x1, y1, t_in=-5.0, dur=0.8, width=20, **k):
        s = width
        return rule([rect_pts(x0, y0, x1, y1)], t_in, dur=dur, rgb=RED, width=width,
                    dash=[s * 11, s * 3.2, s * 1.4, s * 3.2, s * 1.4, s * 3.2], **k)

    lx0, lx1 = XL - BW / 2, XL + BW / 2                            # left block lines
    rx0, rx1 = XR - BW / 2, XR + BW / 2
    ax0, ax1 = lx0 + PAD, lx1 - PAD                                 # left content
    bx0, bx1 = rx0 + PAD, rx1 - PAD                                 # right content
    blocks = []

    # ============================================================ A  HOOK (frame 0): lines 1, 2 (and 12's landing)
    A0 = 0.0
    t_2025, t_ten, t_rent1 = W(1, "twenty") - 0.05, W(1, "ten") - 0.05, W(1, "rent") - 0.05
    t_burger = W(2, "burger") - 0.05
    y = A0 + PAD + 130
    s_q1 = 280
    y_q1 = y + cap_h(res, "platm", s_q1)
    ink("IS McDONALD'S A", ax0, y_q1, s_q1, font="platm", track=0.06)
    s_q2 = fit(res, "BURGER COMPANY?", CW, "plat", 0.015, cap=700)
    y_q2 = y_q1 + 120 + cap_h(res, "plat", s_q2)
    ink("BURGER COMPANY?", ax0, y_q2, s_q2, track=0.015)
    pw1 = CW - 400
    ph1 = photo_h("P01", pw1)
    b1 = 0.035 * min(pw1, ph1)
    p1y = y_q2 + 230 + 110 + ph1 / 2 + b1
    p1x = XL
    _, P1W, P1H = print_with_dots("P01", p1x, p1y, pw1)
    pl_x0, pl_y0, pl_x1, pl_y1 = p1x - P1W / 2 - 110, p1y - P1H / 2 - 110, p1x + P1W / 2 + 110, p1y + P1H / 2 + 110
    prop_line(pl_x0, pl_y0, pl_x1, pl_y1, width=20, pulses=(t_rent1,))
    ink("PROPERTY LINE", pl_x0 + 420, pl_y0 + cap_h(res, "printb", 110) / 2, 110, rgb=RED, font="printb", track=0.12,
        knock=True)
    # $10.4B, and IN RENT over 2025 beside it: sized so the row fills the block
    k_n = tw(res, F.RENT_TXT, 1000, "plat", 0.0) / 1000
    k_r = tw(res, "IN RENT", 1000, "plat", 0.02) / 1000
    s_n = (CW - 110) / (k_n + 0.52 * k_r)
    s_ir, s_yr = 0.52 * s_n, 0.36 * s_n
    y_n = pl_y1 + 230 + cap_h(res, "plat", s_n)
    num = ink(F.RENT_TXT, ax0, y_n, s_n, rgb=RED, pulses=(t_ten,), track=0.0)
    nx1 = ax0 + num.width(res) + 110
    ink("IN RENT", nx1, y_n - cap_h(res, "plat", s_n) + cap_h(res, "plat", s_ir), s_ir, rgb=RED, pulses=(t_rent1,))
    ink(F.YEAR_TXT, nx1, y_n, s_yr, font="platm", pulses=(t_2025,))
    y_src = y_n + 200 + cap_h(res, "print", 150)
    ink("PAID BY ITS FRANCHISEES · " + F.SRC_TXT, ax0, y_src, 150, rgb=INK_M, font="print", track=0.04, max_w=CW)
    A1 = y_src + PAD + 60
    blocks.append((lx0, A0, lx1, A1))
    # line 1: the figure is underlined in red pen on "ten"; line 2: BURGER ringed on "burger"
    ul = add(PenMark("underline", (ax0 + nx1 - 110) / 2, y_n + 90, nx1 - ax0 - 60, 40, t_in=t_ten + 0.1, dur=0.45,
                     width=26, rgb=RED, seed=4))
    bw_ = tw(res, "BURGER", s_q2, "plat", 0.015)
    ring = add(PenMark("ellipse", ax0 + bw_ / 2, y_q2 - cap_h(res, "plat", s_q2) / 2, bw_ + 240,
                       cap_h(res, "plat", s_q2) + 200, t_in=t_burger, dur=0.5, width=22, rgb=RED, seed=7))
    marks += [ul, ring]
    boxA = (lx0 - 40, A0 - 60, lx1 + 40, A1 + 60)
    geo["A"] = (A0, A1)

    def a_key(t, k=1.0, rot=-0.3, strength=0.26):
        return frame(t, *boxA, rot=rot, k=k, strength=strength, light=(XL, (A0 + A1) / 2 + 300))

    zA = a_key(0.0)
    a_key(t_ten + 0.3, k=1.012, rot=-0.22)
    a_key(E(1) + 0.05, k=1.02, rot=-0.12, strength=0.28)
    # line 2: the light moves up onto the question
    frame(L(2) + 0.3, *boxA, rot=0.05, k=1.014, strength=0.3, light=(XL, y_q2 + 400))
    frame(E(2) + 0.1, *boxA, rot=0.15, k=1.016, strength=0.3, light=(XL, y_q2 + 400))

    # ============================================================ B  95% FRANCHISED (line 3)
    B0 = A1 + STREET
    t3 = L(3)
    t_95, t_45, t_fr = W(3, "ninety") - 0.05, W(3, "forty") - 0.05, W(3, "franchised") - 0.05
    y = B0 + PAD + 130
    s95 = 900
    y95 = y + cap_h(res, "plat", s95)
    n95 = ink(F.FR_TXT, ax0, y95, s95, rgb=BLUE, t_in=t_95, hit=0.3, track=0.0)
    rx_ = ax0 + n95.width(res) + 130
    cw_r = ax1 - rx_
    s_c1 = fit(res, "FRANCHISED", cw_r, "plat", 0.02, cap=330)
    s_c3 = fit(res, "RESTAURANTS", cw_r, "platm", 0.02, cap=s_c1)
    h95 = cap_h(res, "plat", s95)
    yr1 = y95 - h95 + cap_h(res, "plat", s_c1)
    yr3 = y95
    yr2 = (yr1 + yr3 - cap_h(res, "platm", s_c3)) / 2 + cap_h(res, "plat", s_c1) / 2
    ink("FRANCHISED", rx_, yr1, s_c1, rgb=BLUE, t_in=t_fr)
    ink("OF " + F.REST_TXT, rx_, yr2, s_c1, t_in=t_45, max_w=cw_r)
    ink("RESTAURANTS", rx_, yr3, s_c3, font="platm", t_in=t_45 + 0.12)
    # the block of 20 lots: 2 x 10, an alley between (one lot = 5%)
    gy0 = y95 + 260
    alley = 170
    lw = (CW - alley) / 2
    lh = 205
    gy1 = gy0 + 10 * lh
    lots = []
    for col_ in range(2):
        for r in range(10):
            x0 = ax0 + col_ * (lw + alley)
            lots.append((x0, gy0 + r * lh, x0 + lw, gy0 + (r + 1) * lh))
    rule([rect_pts(*l_) for l_ in lots], width=9, rgb=INK, alpha=0.85, sound=None)
    fps = []
    for i, (x0, y0_, x1, y1_) in enumerate(lots):
        fw_, fh_ = 380, 100
        fx = x1 - 130 - fw_ if i < 10 else x0 + 130
        fps.append(rect_pts(fx, (y0_ + y1_) / 2 - fh_ / 2, fx + fw_, (y0_ + y1_) / 2 + fh_ / 2))
    rule(fps, width=7, rgb=INK_M, alpha=0.9, sound=None)
    company = 19                                                    # the one lot McDonald's runs (bottom right)
    k_ = 0
    for i in range(20):
        x0, y0_, x1, y1_ = lots[i]
        if i == company:
            continue
        hatch((x0 + 14, y0_ + 14, x1 - 14, y1_ - 14), t_95 + 0.03 * k_, dur=0.25, rgb=BLUE, pitch=70, width=6,
              wash=BLUE_W, wash_a=0.55, sweep="lr", sound=("tick" if k_ % 5 == 0 else None))
        k_ += 1
    assert k_ == F.FR_LOTS
    x0, y0_, x1, y1_ = lots[company]
    hatch((x0 + 14, y0_ + 14, x1 - 14, y1_ - 14), t_fr, dur=0.3, rgb=GRAPH, pitch=46, width=7, wash=(200, 200, 204),
          wash_a=0.6, sweep="lr")
    # legend and source
    s_lg = 150
    y_lg = gy1 + 170 + cap_h(res, "printb", s_lg)
    sw = 130
    hatch((ax0, y_lg - cap_h(res, "printb", s_lg), ax0 + sw, y_lg), t_fr, dur=0.2, rgb=BLUE, pitch=50, width=5,
          wash=BLUE_W, wash_a=0.55, edge=BLUE, edge_w=5)
    lg1 = ink("FRANCHISED", ax0 + sw + 60, y_lg, s_lg, rgb=BLUE, font="printb", t_in=t_fr, mode="fade", track=0.04)
    lgx = ax0 + sw + 60 + lg1.width(res) + 130
    hatch((lgx, y_lg - cap_h(res, "printb", s_lg), lgx + sw, y_lg), t_fr, dur=0.2, rgb=GRAPH, pitch=40, width=5,
          wash=(200, 200, 204), wash_a=0.6, edge=GRAPH, edge_w=5)
    lg2 = ink("RUN BY McDONALD'S", lgx + sw + 60, y_lg, s_lg, rgb=GRAPH, font="printb", t_in=t_fr, mode="fade", track=0.04)
    assert lgx + sw + 60 + lg2.width(res) < ax1, "legend too long"
    y_bn = y_lg + 140 + cap_h(res, "print", 150)
    ink("1 LOT = 5% · APPROXIMATELY 95% AT YEAR-END 2025 · 10-K", ax0, y_bn, 150, rgb=INK_M, font="print", track=0.03,
        max_w=CW, t_in=t_fr, mode="fade")
    B1 = y_bn + PAD + 60
    blocks.append((lx0, B0, lx1, B1))
    geo["B"] = (B0, B1)
    boxB = (lx0 - 40, B0 - 60, lx1 + 40, B1 + 60)
    frame(t3 + 0.4, *boxB, rot=0.25, strength=0.3, light=(XL, (B0 + B1) / 2))
    frame(t_95 + 0.35, *boxB, rot=0.12, k=1.012, strength=0.32, light=(XL, (gy0 + gy1) / 2))
    frame(E(3) + 0.1, *boxB, rot=0.0, k=1.02, strength=0.32, light=(XL, (gy0 + gy1) / 2))

    # ============================================================ C  WHO HOLDS WHAT (line 4)
    C0 = B1 + STREET
    t4 = L(4)
    t_run, t_land, t_bld = W(4, "Franchisees") - 0.05, W(4, "land") - 0.05, W(4, "building") - 0.05
    t_own = W(4, "owns") - 0.05
    y = C0 + PAD + 130
    s_hc = fit(res, "WHO HOLDS WHAT", CW * 0.78, "plat", 0.02, cap=420)
    y_hc = y + cap_h(res, "plat", s_hc)
    ink("WHO HOLDS WHAT", ax0, y_hc, s_hc)
    lot_x0, lot_x1 = ax0, ax1
    lot_y0 = y_hc + 220
    bld_x0, bld_y0 = lot_x0 + 190, lot_y0 + 190
    bld_w = 2120
    pw2 = bld_w - 2 * 150
    ph2 = photo_h("P02", pw2)
    bld_h = ph2 + 2 * 150 + 40
    bld_x1, bld_y1 = bld_x0 + bld_w, bld_y0 + bld_h
    lot_y1 = bld_y1 + 560
    rule([rect_pts(lot_x0, lot_y0, lot_x1, lot_y1)], width=10, rgb=INK, alpha=0.8, sound=None)
    rule([rect_pts(bld_x0, bld_y0, bld_x1, bld_y1)], width=12, rgb=INK, alpha=0.85, sound=None)
    stalls = []
    sy0, sy1 = bld_y1 + 150, lot_y1 - 110
    nst = 8
    sx0, sx1 = lot_x0 + 190, bld_x1
    for i in range(nst + 1):
        x = sx0 + (sx1 - sx0) * i / nst
        stalls.append([(x, sy0), (x, sy1)])
    stalls.append([(sx0, sy0), (sx1, sy0)])
    rule(stalls, width=7, rgb=INK_M, alpha=0.8, sound=None)
    # the drive-thru lane down the right side of the lot, an arrow
    dx = (bld_x1 + lot_x1) / 2 - 60
    rule([[(dx, bld_y0 + 60), (dx, bld_y1 + 260)]], width=10, rgb=INK_M, dash=[60, 50], arrows=[(0, "end")], head=70,
         sound=None)
    ink("DRIVE-THRU", dx + 200, bld_y0 + 120, 120, rgb=INK_M, font="printb", align="left", rot=90, track=0.14)
    # the restaurant at work: the counter print inside the building, a blue tag on it (line 4, "Franchisees run them")
    p2x, p2y = (bld_x0 + bld_x1) / 2, bld_y0 + 150 + 20 + ph2 / 2
    _, P2W, P2H = print_with_dots("P02", p2x, p2y, pw2, t_in=t_run)
    hatch((p2x - P2W / 2 - 30, p2y - P2H / 2 - 30, p2x + P2W / 2 + 30, p2y + P2H / 2 + 30), t_run, dur=0.3, rgb=BLUE,
          hatch=False, edge=BLUE, edge_w=16, sweep="fade", z=13)
    add(LabelBar("RUN BY THE FRANCHISEE", p2x, p2y + P2H / 2 - 70, 150, t_run + 0.3, rgb=BLUE))
    # McDonald's holds the land ("land") and the building ("building"): red property line, red walls
    shp = skia.Path()
    shp.setFillType(skia.PathFillType.kEvenOdd)
    shp.addRect(skia.Rect.MakeLTRB(lot_x0 + 40, lot_y0 + 40, lot_x1 - 40, lot_y1 - 40))
    shp.addRect(skia.Rect.MakeLTRB(bld_x0 - 20, bld_y0 - 20, bld_x1 + 20, bld_y1 + 20))
    hatch(shp, t_land + 0.05, dur=0.6, rgb=RED, pitch=95, width=6, wash=RED_W, wash_a=0.18, sweep="lr", alpha=0.55)
    prop_line(lot_x0, lot_y0, lot_x1, lot_y1, t_in=t_land - 0.1, dur=0.75, width=24)
    wall = skia.Path()
    wall.setFillType(skia.PathFillType.kEvenOdd)
    wall.addRect(skia.Rect.MakeLTRB(bld_x0, bld_y0, bld_x1, bld_y1))
    wall.addRect(skia.Rect.MakeLTRB(bld_x0 + 70, bld_y0 + 70, bld_x1 - 70, bld_y1 - 70))
    hatch(wall, t_bld, dur=0.45, rgb=RED, pitch=36, width=8, wash=RED_W, wash_a=0.5, edge=RED, edge_w=14, sweep="lr", z=16)
    s_lab = 300
    y_lab = (bld_y1 + lot_y1) / 2 + cap_h(res, "plat", s_lab) / 2
    ink("LAND", lot_x1 - 130, y_lab, s_lab, rgb=RED, align="right", t_in=t_land, hit=0.25, knock=True)
    ink("BUILDING", bld_x0 + 40, y_lab, s_lab, rgb=RED, t_in=t_bld, hit=0.25, knock=True)
    s_ow = fit(res, "McDONALD'S OWNS", CW, "draft", 0.0, cap=300)
    y_h1 = lot_y1 + 170 + cap_h(res, "draft", s_ow)
    ink("McDONALD'S OWNS", ax0, y_h1, s_ow, rgb=RED, font="draft", track=0.0, t_in=t_own, mode="write", dur=0.5)
    y_h2 = y_h1 + 90 + cap_h(res, "draft", s_ow)
    ink("OR LEASES BOTH", ax0, y_h2, s_ow, rgb=RED, font="draft", track=0.0, t_in=t_own + 0.5, mode="write", dur=0.5)
    y_cn = y_h2 + 150 + cap_h(res, "print", 150)
    ink("A CONVENTIONAL FRANCHISE · 10-K · A DRAWING", ax0, y_cn, 150, rgb=INK_M, font="print", track=0.03, max_w=CW)
    C1 = y_cn + PAD + 60
    blocks.append((lx0, C0, lx1, C1))
    geo["C"] = (C0, C1)
    boxC = (lx0 - 40, C0 - 60, lx1 + 40, C1 + 60)
    frame(t4 + 0.35, *boxC, rot=-0.2, strength=0.3, light=(XL, (lot_y0 + lot_y1) / 2))
    frame(t_land + 0.25, *boxC, rot=-0.1, k=1.012, strength=0.32, light=(XL, (lot_y0 + lot_y1) / 2))
    frame(E(4) + 0.1, *boxC, rot=0.05, k=1.02, strength=0.32, light=(XL, (lot_y0 + lot_y1) / 2 + 300))

    # ============================================================ right column (G, F, E, D from the top)
    # D OWNED BY McDONALD'S (line 5): two 5 x 5 grids
    t5 = L(5)
    t_core, t_half, t_bldg = W(5, "core") - 0.05, W(5, "half") - 0.05, W(5, "buildings") - 0.05

    def build_D(D0):
        y = D0 + PAD + 130
        s_h = fit(res, "OWNED BY McDONALD'S*", CW, "plat", 0.02, cap=380)
        y_h = y + cap_h(res, "plat", s_h)
        h1 = ink("OWNED BY ", bx0, y_h, s_h, t_in=t_core - 0.25, mode="fade")
        ink("McDONALD'S*", bx0 + h1.width(res) + 30, y_h, s_h, rgb=RED, t_in=t_core - 0.25, mode="fade")
        cell, gap = 262, 28
        gw = 5 * cell + 4 * gap
        g_gap = CW - 2 * gw
        gxl, gxr = bx0, bx0 + gw + g_gap
        s_pc = min(700, fit(res, "80%", gw, "plat", 0.02))
        y_pc = y_h + 230 + cap_h(res, "plat", s_pc)
        ink(F.LAND_TXT, gxl + gw / 2, y_pc, s_pc, rgb=RED, align="center", t_in=t_half, hit=0.3, q_from=t_core)
        ink(F.BLD_TXT, gxr + gw / 2, y_pc, s_pc, rgb=RED, align="center", t_in=t_bldg, hit=0.3, q_from=t_core)
        s_gl = min(240, fit(res, "OF THE BUILDINGS", gw, "platm", 0.02))
        y_gl = y_pc + 120 + cap_h(res, "platm", s_gl)
        ink("OF THE LAND", gxl + gw / 2, y_gl, s_gl, font="platm", align="center", t_in=t_half + 0.15, mode="fade")
        ink("OF THE BUILDINGS", gxr + gw / 2, y_gl, s_gl, font="platm", align="center", t_in=t_bldg + 0.15, mode="fade")
        gy0_ = y_gl + 170
        land_cells, bld_cells = [], []
        for r in range(5):
            for cc in range(5):
                x0 = gxl + cc * (cell + gap); y0_ = gy0_ + r * (cell + gap)
                land_cells.append((x0, y0_, x0 + cell, y0_ + cell))
                x0b = gxr + cc * (cell + gap)
                bld_cells.append((x0b, y0_, x0b + cell, y0_ + cell))
        rule([rect_pts(*c_) for c_ in land_cells], width=7, rgb=INK, alpha=0.8, sound=None)
        rule([rect_pts(*c_) for c_ in bld_cells], width=5, rgb=INK_M, alpha=0.6, sound=None)
        m_ = cell * 0.2
        rule([rect_pts(x0 + m_, y0_ + m_, x1 - m_, y1_ - m_) for (x0, y0_, x1, y1_) in bld_cells], width=7, rgb=INK,
             alpha=0.85, sound=None)
        for i in range(F.LAND_SQ):
            x0, y0_, x1, y1_ = land_cells[i]
            hatch((x0 + 10, y0_ + 10, x1 - 10, y1_ - 10), t_half + 0.03 * i, dur=0.22, rgb=RED, pitch=42, width=6,
                  wash=RED_W, wash_a=0.45, sound=("tick" if i % 5 == 0 else None))
        for i in range(F.BLD_SQ):
            x0, y0_, x1, y1_ = bld_cells[i]
            hatch((x0 + m_, y0_ + m_, x1 - m_, y1_ - m_), t_bldg + 0.025 * i, dur=0.18, rgb=RED, solid=RED, hatch=False,
                  sweep="fade", sound=("tick" if i % 5 == 0 else None))
        gy1_ = gy0_ + gw
        y_fn = gy1_ + 190 + cap_h(res, "print", 150)
        ink("*IN ITS CONSOLIDATED MARKETS, DEC 31, 2025", bx0, y_fn, 150, rgb=INK_M, font="print", track=0.03, max_w=CW,
            t_in=t_core, mode="fade")
        y_fn2 = y_fn + 80 + cap_h(res, "print", 150)
        ink("1 SQUARE = 4% · APPROXIMATE · 10-K", bx0, y_fn2, 150, rgb=INK_M, font="print", track=0.03, max_w=CW,
            t_in=t_core, mode="fade")
        return y_fn2 + PAD + 60, (gy0_, gy1_)

    # E PAID BY FRANCHISEES (lines 6-9): parcels on the engineer's scale
    t6, t7, t8, t9 = L(6), L(7), L(8), L(9)
    t_roy6, t_rent6 = W(6, "royalties") - 0.05, W(6, "rent") - 0.05
    t_six, t_ten7 = W(7, "six") - 0.05, W(7, "ten") - 0.05
    t_twist, t_sales = W(8, "twist") - 0.05, W(8, "sales") - 0.05
    t_nine = W(9, "nine") - 0.05
    unit = (CW - 160) / 11.0
    ex0 = bx0 + 60

    def build_E(E0):
        y = E0 + PAD + 130
        s_h = fit(res, "PAID BY FRANCHISEES, 2025", CW, "plat", 0.02, cap=380)
        y_h = y + cap_h(res, "plat", s_h)
        ink("PAID BY FRANCHISEES, 2025", bx0, y_h, s_h, t_in=t6 - 0.3, mode="fade")
        bar_h, s_lb, s_v = 360, 240, 300
        rows = {}
        yy = y_h + 220
        for key, label, rgb, t_lab, t_fill, val, txt in (
                ("royalties", "ROYALTIES", BLUE, t_roy6, t_six, F.PARCEL_B["royalties"], F.ROY_TXT),
                ("rent", "RENT", RED, t_rent6, t_ten7, F.PARCEL_B["rent"], F.RENT_TXT),
                ("sales", "VS. SALES AT ITS OWN RESTAURANTS", GRAPH, t_sales, t_nine, F.PARCEL_B["sales"], F.SALES_TXT)):
            if key == "sales":                                      # not paid by franchisees: ruled off as a comparison
                rule([[(bx0 - 40, yy - 95), (bx1 + 40, yy - 95)]], t_sales - 0.25, dur=0.4, rgb=GRAPH, width=8,
                     dash=[44, 30], sound=None)
            y_lab = yy + cap_h(res, "platm", s_lb)
            ink(label, ex0, y_lab, s_lb, rgb=rgb, font="platm", t_in=t_lab, mode="fade", track=0.03,
                max_w=(F.PARCEL_B["rent"] * unit - 140) if key == "sales" else CW - 60)
            b0 = y_lab + 80
            L_ = val * unit
            rows[key] = dict(y0=b0, y1=b0 + bar_h, x1=ex0 + L_, y_lab=y_lab)
            # the empty parcel is ruled on its label's word; it fills (grows) to its length on its number
            rule([rect_pts(ex0, b0, ex0 + L_, b0 + bar_h)], t_lab, dur=0.45, rgb=rgb, width=10, sound="pencil")
            hatch((ex0, b0, ex0 + L_, b0 + bar_h), t_fill - 0.45, dur=0.55, rgb=rgb, solid=rgb, hatch=False, sweep="lr")
            vb = cap_h(res, "plat", s_v)
            ink(txt, ex0 + L_ - 70, b0 + bar_h / 2 + vb / 2, s_v, rgb=LINEN, align="right", t_in=t_fill,
                hit=0.3, q_from=t_lab + 0.2, z=64, q_rgb=lerp(rgb, LINEN, 0.3))
            yy = b0 + bar_h + (190 if key == "royalties" else 260)
        sc_y = yy + 30
        add(EngScale(ex0, sc_y, unit, 11, t_in=t6 + 0.1, h=280))
        y_bl = sc_y + 280 + 140 + cap_h(res, "printb", 150)
        ink("$ BILLIONS, 2025 · " + F.SRC_TXT, ex0 - 110, y_bl, 150, rgb=INK_M, font="printb", track=0.05,
            t_in=t6 + 0.2, mode="fade", max_w=CW)
        # THE BIGGER CHECK (line 7, after the rent figure lands)
        rr = rows["rent"]
        s_bc = min(230, fit(res, "THE BIGGER CHECK", rr["x1"] - ex0 - tw(res, "RENT", s_lb, "platm", 0.03) - 120, "draft", 0))
        ink("THE BIGGER CHECK", rr["x1"], rr["y_lab"], s_bc, rgb=RED, font="draft", align="right", track=0.0,
            t_in=t_ten7 + 0.75, mode="write", dur=0.6)
        # the twist (line 8): a stamp; RENT > SALES (line 9): rent's end dropped to the scale in red, sales' in grey
        sr = rows["sales"]
        rule([[(rr["x1"], rr["y1"]), (rr["x1"], sc_y + 8)]], t_nine + 0.35, dur=0.4, rgb=RED, width=12,
             dash=[50, 34], sound="pencil")
        rule([[(sr["x1"], sr["y1"]), (sr["x1"], sc_y + 8)]], t_nine + 0.25, dur=0.25, rgb=GRAPH, width=10,
             dash=[40, 30], sound=None)
        s_gt = 330
        y_gt = y_bl + 220 + cap_h(res, "plat", s_gt)
        ink("RENT > SALES", bx1, y_gt, s_gt, rgb=RED, align="right", t_in=t_nine + 0.6, hit=0.25)
        add(RecStamp(["THE TWIST"], bx0 + 620, y_gt - cap_h(res, "plat", s_gt) / 2, 210, t_twist, rot=-6, rgb=VIOLET))
        return y_gt + PAD + 60, rows, sc_y

    # F RESTAURANT MARGINS (line 10)
    t10 = L(10)
    t_frm, t_91 = W(10, "franchised") - 0.05, W(10, "ninety") - 0.05

    def build_F(F0):
        y = F0 + PAD + 130
        s_h = fit(res, "RESTAURANT MARGINS, 2025", CW, "plat", 0.02, cap=380)
        y_h = y + cap_h(res, "plat", s_h)
        ink("RESTAURANT MARGINS, 2025", bx0, y_h, s_h, t_in=t10 - 0.3, mode="fade")
        s91 = 1000
        y91 = y_h + 240 + cap_h(res, "plat", s91)
        n91 = ink(F.MSHARE_TXT, bx0, y91, s91, rgb=RED, t_in=t_91, hit=0.35, q_from=t10 - 0.2)
        rx2 = bx0 + n91.width(res) + 140
        cw2 = bx1 - rx2
        h91 = cap_h(res, "plat", s91)
        s_f2 = fit(res, "FRANCHISED", cw2, "plat", 0.02, cap=330)
        s_f3 = fit(res, "RESTAURANTS", cw2, "platm", 0.02, cap=s_f2)
        ink("MADE BY", rx2, y91 - h91 + cap_h(res, "platm", s_f3), s_f3, font="platm", t_in=t_frm, mode="fade")
        ink("FRANCHISED", rx2, y91 - h91 / 2 + cap_h(res, "plat", s_f2) / 2, s_f2, rgb=RED, t_in=t_frm, mode="fade")
        ink("RESTAURANTS", rx2, y91, s_f3, font="platm", t_in=t_frm + 0.1, mode="fade")
        py0 = y91 + 240
        ph_ = 400
        cut = bx0 + CW * F.MARGIN_CUT
        rule([rect_pts(bx0, py0, bx1, py0 + ph_)], t10 + 0.1, dur=0.5, rgb=INK, width=10)
        hatch((bx0, py0, cut, py0 + ph_), t_frm, dur=0.6, rgb=RED, solid=RED, hatch=False, sweep="lr")
        hatch((cut, py0, bx1, py0 + ph_), t_frm + 0.55, dur=0.2, rgb=GRAPH, pitch=40, width=7, wash=(200, 200, 204),
              wash_a=0.7, sweep="lr")
        rule([[(cut, py0 - 50), (cut, py0 + ph_ + 50)]], t_frm + 0.5, dur=0.2, rgb=INK, width=12, sound=None)
        s_fv = 250
        vb = cap_h(res, "plat", s_fv)
        ink("FRANCHISED " + F.MFR_TXT, bx0 + 90, py0 + ph_ / 2 + vb / 2, s_fv, rgb=LINEN, t_in=t_frm + 0.45, mode="fade",
            z=64)
        s_co = 230
        y_co = py0 + ph_ + 140 + cap_h(res, "platm", s_co)
        ink("COMPANY-RUN " + F.MCO_TXT, bx1, y_co, s_co, rgb=GRAPH, font="platm", align="right", t_in=t_frm + 0.6,
            mode="fade")
        rule([[(cut + (bx1 - cut) / 2, py0 + ph_ + 20), (cut + (bx1 - cut) / 2, y_co - cap_h(res, "platm", s_co) - 30)]],
             t_frm + 0.6, dur=0.2, rgb=GRAPH, width=8, sound=None)
        y_n1 = y_co + 170 + cap_h(res, "print", 150)
        ink("FRANCHISED: REVENUES − OCCUPANCY COSTS", bx0, y_n1, 150, rgb=INK_M, font="print", track=0.03, max_w=CW,
            t_in=t10, mode="fade")
        y_n2 = y_n1 + 80 + cap_h(res, "print", 150)
        ink("COMPANY-RUN: SALES − RESTAURANT EXPENSES · 10-K", bx0, y_n2, 150, rgb=INK_M, font="print", track=0.03,
            max_w=CW, t_in=t10, mode="fade")
        return y_n2 + PAD + 60, (y91, py0)

    # G THE TITLE BLOCK (lines 11-12)
    t11, t12 = L(11), L(12)
    t_judge, t_paid = W(11, "judge") - 0.05, W(11, "paid") - 0.05
    t_owns, t_ask, t_every = W(12, "owns") - 0.05, W(12, "ask") - 0.05, W(12, "everyone") - 0.05

    def build_G(G0):
        tb_x0, tb_x1 = bx0, bx1
        tb_y0 = G0 + PAD + 40
        s_t = 290
        y_t = tb_y0 + 200 + cap_h(res, "roman", s_t)
        ink("THE LESSON", (tb_x0 + tb_x1) / 2 - 120, y_t, s_t, font="roman", align="center", track=0.12)
        rl = y_t + 170
        inner = CW - 400
        s1 = min(470, fit(res, "HOW DOES IT", inner, "plat", 0.02), fit(res, "GET PAID?", inner, "plat", 0.02))
        y_a1 = rl + 230 + cap_h(res, "plat", s1)
        ink("HOW DOES IT", tb_x0 + 200, y_a1, s1, t_in=t_judge, mode="write", dur=0.5)
        y_a2 = y_a1 + 130 + cap_h(res, "plat", s1)
        ink("GET PAID?", tb_x0 + 200, y_a2, s1, t_in=t_paid - 0.2, mode="write", dur=0.45)
        rl2 = y_a2 + 200
        s2 = min(470, fit(res, "WHO OWNS WHAT", inner, "plat", 0.02), fit(res, "EVERYONE NEEDS?", inner, "plat", 0.02))
        y_b1 = rl2 + 230 + cap_h(res, "plat", s2)
        ink("WHO OWNS WHAT", tb_x0 + 200, y_b1, s2, rgb=RED, t_in=t_ask, mode="write", dur=0.5)
        y_b2 = y_b1 + 130 + cap_h(res, "plat", s2)
        ink("EVERYONE NEEDS?", tb_x0 + 200, y_b2, s2, rgb=RED, t_in=t_every - 0.05, mode="write", dur=0.5)
        y_f = y_b2 + 210 + cap_h(res, "print", 130)
        ink("PLAT DRAWN FOR THIS FILM FROM McDONALD'S 2025 10-K · AN ILLUSTRATION", (tb_x0 + tb_x1) / 2, y_f, 130,
            rgb=INK_M, font="print", align="center", track=0.05, max_w=CW - 260)
        tb_y1 = y_f + 140
        rule([rect_pts(tb_x0, tb_y0, tb_x1, tb_y1)], width=18, rgb=INK, alpha=0.9, sound=None)
        rule([rect_pts(tb_x0 + 50, tb_y0 + 50, tb_x1 - 50, tb_y1 - 50)], width=6, rgb=INK, alpha=0.8, sound=None)
        rule([[(tb_x0 + 50, rl), (tb_x1 - 50, rl)], [(tb_x0 + 50, rl2), (tb_x1 - 50, rl2)]], width=6, rgb=INK,
             alpha=0.8, sound=None)
        add(NorthArrow(tb_x1 - 250, (tb_y0 + rl) / 2 + 40, 420))
        return tb_y1 + PAD + 40, (y_a1, y_b2)

    # the right column, placed top-down from G0 (chosen so that D ends near C's bottom)
    G0 = A0 - 900.0
    G1, g_lines = build_G(G0)
    F0 = G1 + STREET
    F1, f_ys = build_F(F0)
    E0 = F1 + STREET
    E1, e_rows, e_sc = build_E(E0)
    D0 = E1 + STREET
    D1, d_grid = build_D(D0)
    blocks += [(rx0, G0, rx1, G1), (rx0, F0, rx1, F1), (rx0, E0, rx1, E1), (rx0, D0, rx1, D1)]
    geo.update(G=(G0, G1), F=(F0, F1), E=(E0, E1), D=(D0, D1))

    # ============================================================ camera on the right column
    boxD = (rx0 - 40, D0 - 60, rx1 + 40, D1 + 60)
    frame(t5 + 0.45, *boxD, rot=0.25, strength=0.3, light=(XR, (D0 + D1) / 2))
    frame(t_half + 0.3, *boxD, rot=0.15, k=1.01, strength=0.32, light=(XR - 800, d_grid[0] + 300))
    frame(t_bldg + 0.3, *boxD, rot=0.05, k=1.02, strength=0.32, light=(XR + 800, d_grid[0] + 300))
    frame(E(5) + 0.1, *boxD, rot=0.0, k=1.025, strength=0.32, light=(XR, d_grid[0] + 300))
    boxE = (rx0 - 40, E0 - 60, rx1 + 40, E1 + 60)
    frame(t6 + 0.4, *boxE, rot=-0.2, strength=0.3, light=(XR, (E0 + E1) / 2))
    frame(t_six + 0.25, *boxE, rot=-0.1, k=1.01, strength=0.32, light=(XR, e_rows["royalties"]["y1"]))
    frame(t_ten7 + 0.3, *boxE, rot=0.0, k=1.02, strength=0.32, light=(XR, e_rows["rent"]["y1"]))
    frame(E(7) + 0.1, *boxE, rot=0.1, k=1.025, strength=0.32, light=(XR, e_rows["rent"]["y1"]))
    frame(t_twist + 0.3, *boxE, rot=0.2, k=1.03, strength=0.32, light=(XR, e_rows["sales"]["y0"]))
    frame(t_nine + 0.3, *boxE, rot=0.12, k=1.035, strength=0.32, light=(XR, e_rows["sales"]["y1"]))
    frame(E(9) + 0.1, *boxE, rot=0.05, k=1.04, strength=0.32, light=(XR, e_rows["sales"]["y1"] + 300))
    boxF = (rx0 - 40, F0 - 60, rx1 + 40, F1 + 60)
    frame(t10 + 0.4, *boxF, rot=-0.15, strength=0.3, light=(XR, (F0 + F1) / 2))
    frame(t_91 + 0.3, *boxF, rot=-0.05, k=1.015, strength=0.32, light=(XR, f_ys[0]))
    frame(E(10) + 0.1, *boxF, rot=0.05, k=1.025, strength=0.32, light=(XR, f_ys[1]))
    boxG = (rx0 - 40, G0 - 60, rx1 + 40, G1 + 60)
    frame(t11 + 0.4, *boxG, rot=0.2, strength=0.28, light=(XR, (G0 + G1) / 2))
    frame(t_paid + 0.3, *boxG, rot=0.1, k=1.012, strength=0.3, light=(XR, g_lines[0]))
    frame(t_every + 0.4, *boxG, rot=0.0, k=1.022, strength=0.3, light=(XR, g_lines[1]))

    # ============================================================ the plat: blocks, MAIN ST, cross streets, names
    top = min(G0, A0) - 2600
    bot = max(C1, D1) + 2600
    centre = [(0.0, top, 0.0, bot)]
    names = []                                                      # street names sat at the frame edges: none
    centre += [(lx0 - STREET / 2, top, lx0 - STREET / 2, bot), (rx1 + STREET / 2, top, rx1 + STREET / 2, bot)]
    for (y0_, y1_) in [(A1, B0), (B1, C0)]:
        ym = (y0_ + y1_) / 2
        centre.append((lx0 - STREET / 2, ym, 0.0, ym))
    for (y0_, y1_) in [(G1, F0), (F1, E0), (E1, D0)]:
        ym = (y0_ + y1_) / 2
        centre.append((0.0, ym, rx1 + STREET / 2, ym))
    add(PlatBase(film, blocks, centre, names))

    # ============================================================ the loop: a whip back to the frame-0 key
    hold0 = math.ceil((dur - 0.6) * 30) / 30
    t_A = hold0 - 0.06
    t_back = t_A - 0.6
    for v in veils:
        v.t_out = t_back - 0.2
    for m_ in marks:
        m_.t_out = min(t_back - 0.8, dur - 1.3)
    frame(t_back, *boxG, rot=0.05, k=1.026, strength=0.3, light=(XR, g_lines[1]))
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
    assert t_A < hold[0] - 0.05 and t_back > E(12) - 0.1, ("no room for the loop hold", t_back, t_A, hold[0])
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
    add(kit.CaptionBand(film, top=0.655, soft=0.012))             # clean from 65.5 % down: the source line and
    add(TopBand(film))                                              # the captions sit on plain linen
    add(Disclaimer(F.DISCLAIMER_TXT))
    cue("whoosh", t_back + 0.2, 0.3)
    cue("riser", t8 - 0.7, 0.14, dur=0.7)
    film._zA = zA
    film._layout = geo
    film._timing_report = T.report()
    return film
