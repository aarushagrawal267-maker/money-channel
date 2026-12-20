"""111 HOW MUCH VALUE DOES A NEW CAR LOSE?  Vertical Short (1080x1920) on this film's own board, THE USED-CAR LOT AT
NIGHT (make_board.py): the camera hangs straight above an old asphalt lot under sodium lamps. Everything on it is road
paint or lot furniture: white thermoplastic stall lines and Highway-Gothic lettering, yellow no-parking hatch, a double
yellow line, concrete wheel stops, strings of pennants, oil stains, a drawn window sticker, two photo prints, a key on
a manila tag. The film's unit is the car itself: drawn top-down (no brand), nose left. In the bay of year y the car is
solid for KBB's value-left share of its length (facts.RESIDUAL[y]) and only a dashed outline behind it; under the
outline the lost value is hatched in yellow, the slice lost in that very year bright, the earlier years faint. The
double yellow line through the cut points is the depreciation curve: steep at the top, flattening below. Red paint =
money gone. White paint = what it is worth.

Remake of 068_car_depreciation: every figure comes from facts.py (the old spec's constants and asserts, plus checks of
every string shown); script.json fact_notes maps them line by line. Nothing was researched again. Figures appear whole
on their word (land=True) or as question marks until spoken (q_from): no frame shows a passing number. The cut of a
car slides (a picture of the loss, not a number).

    left column (x = XL, going down)                    right column (x = XR): C THE ROW OF BAYS (lines 3-10)
    A  HOOK (frame 0; lines 1, 12): HOW MUCH DOES A        header VALUE LEFT · KELLEY BLUE BOOK AVERAGE
       NEW CAR LOSE?, $51,109 PAID NEW, the car cut         bays NEW, 1 YR ... 5 YRS, one car each, cut to scale;
       to 72% over hatch, −$14,311 IN 2 YEARS               aisle labels: %, worth, red loss; the double yellow
    B  THE PRICE (line 2): showroom print, window          line; in the gap left of the bays: FIRST OWNER,
       sticker $51,109, RECORD stamp                         2-3 YRS OLD (+ used-lot print), KEEP IT LONGER
    E  REAL CARS VARY (lines 11-12): four different
       cars, ??% under each, the key tag

Camera: A, down to B, whip right to C (rows NEW-1, push on 1, rows NEW-2), pull back over all six bays, ride down
the aisle (years 1, 3, 5), back up (first owner), down (2-3 years old, keep it longer), whip left to E, push to the
key tag, whip up onto the frame-0 key of A: the last frame is the first frame, so the Short loops.

World units are 4K px at zoom 1; a vertical frame at zoom z shows 3840/z x 6827/z. Every block is framed between 7.5 %
and 64.5 % of the height (clear of the player's top icons, the disclaimer line at 68.7 % and the caption band), inside
the left 86 % and 6 % in from the left; kit.CaptionBand redraws the board below 70 %. Every time comes from the voice
(kit.Timing + audio/words.json).

Items written here: LotBoard (the asphalt tile at full size), Veil, Glow / Flash, Road (road-paint lettering,
land / q_from), Marker (grease marker), PaintLines (stall lines, ticks, brackets that paint on), Hatch helper,
CarBay (a drawn car cut to its value, sliding in), WheelStop, Pennants, Stain, DoubleYellow (the curve), LaneArrow,
Sticker (the window sticker), Tape, KeyTag, Disclaimer (the fixed line under the picture).
"""
import json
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
from engine import (LOOKS, SAMPLING, Board, Film, Item, Print, Stamp, clamp, ease_in_out,  # noqa: E402
                    ease_out_back, ease_out_cubic, paint, partial_path, ramp, text_width, tile_image)

# ------------------------------------------------------------------ the look
WHITE = (236, 234, 226)          # thermoplastic road paint: what is left, plain words
WHITE_M = (168, 166, 160)        # small paint / worn
YELLOW = (246, 190, 36)          # traffic yellow: the hatch of value gone, the double yellow line
YELLOW_D = (150, 120, 40)        # faint (earlier years') hatch
RED = (238, 74, 60)              # red paint: money gone
MARKER = (255, 226, 70)          # fluorescent grease marker on glass and tags
SODIUM = (255, 170, 86)          # the lot's lamps
COOL = (190, 214, 255)           # a showroom-white lamp over the new car
CONCRETE = (150, 148, 142)
MANILA = (222, 196, 140)
TAG_INK = (38, 30, 22)
NAVY_INK = (20, 30, 52)
BG = (6, 6, 7)
DIM = (2, 2, 3)
SX = 0.82                        # road lettering is drawn narrow and tall, as it is painted on a road

XL, XR = -2600.0, 3300.0         # left column (A, B, E) and the row of bays (C)
FH = kit.FORMATS["short"]["fh"]
FW = kit.FW
TOP_F, BOT_F = 0.085, 0.645      # a framed block sits between 8.5 % and 64.5 % of the height
LEFT_F, RIGHT_F = 0.06, 0.86     # ... and between 6 % and 86 % of the width

CARS = json.loads((HERE / "assets" / "prep" / "cars.json").read_text()) if (HERE / "assets" / "prep" / "cars.json").exists() else {}


# ------------------------------------------------------------------ helpers
def col(rgb, a=1.0):
    return skia.Color(int(rgb[0]), int(rgb[1]), int(rgb[2]), int(255 * clamp(a)))


def lerp(a, b, u):
    return tuple(int(x + (y - x) * u) for x, y in zip(a, b))


def shade(rgb, k):
    return tuple(int(clamp(v * k, 0, 255)) for v in rgb)


def lighten(rgb, k):
    return tuple(int(v + (255 - v) * k) for v in rgb)


_CAP = {}


def cap_h(res, font, size):
    if font not in _CAP:
        f = res.font(font, 1000)
        _CAP[font] = -f.getPath(f.textToGlyphs("H")[0]).computeTightBounds().top() / 1000
    return _CAP[font] * size


def tw(res, text, size, font="paint", track=0.0, sx=1.0):
    return text_width(res, text, size, font, track) * sx


def dtext(c, res, text, x, y, size, font, p, track=0.0, align="center", sx=1.0):
    """Text with any paint, letter tracking, squeezed to sx of its width (road lettering). Returns the width."""
    f = res.font(font, size)
    widths = f.getWidths(f.textToGlyphs(text))
    gap = track * size
    total = (sum(widths) + gap * (len(text) - 1)) * sx
    x0 = x - total / 2 if align == "center" else x - total if align == "right" else x
    c.save()
    c.translate(x0, y)
    c.scale(sx, 1.0)
    cx = 0.0
    for i, ch in enumerate(text):
        c.drawString(ch, cx, 0, f, p)
        cx += widths[i] + gap
    c.restore()
    return total


def wear_knockout(c, res, rect, k=1.0, seed=0, scale=1.0):
    """Knock speckles out of what was drawn in the current layer (worn road paint, marker on glass)."""
    wp = skia.Paint()
    wp.setBlendMode(skia.BlendMode.kDstOut)
    wp.setAlphaf(clamp(k))
    w = res.wear()
    ox = (seed * 137) % 400
    c.drawImageRect(w, skia.Rect.MakeXYWH(ox, (seed * 53) % 120, 360 / scale, 136 / scale), rect, SAMPLING, wp)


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


def pulse_k(pulses, t, dur=0.8, amp=0.08):
    k = 1.0
    for tp in pulses:
        if tp <= t < tp + dur:
            k *= 1 + amp * math.sin(math.pi * (t - tp) / dur)
    return k


# ------------------------------------------------------------------ the board
class LotBoard(Board):
    """The asphalt: make_board.py's 2048 px tile drawn at full size (5120 world px per tile). It fills
    res.imgs['asphalt.png'], which kit.CaptionBand and Veil then reuse."""

    def __init__(self):
        super().__init__("asphalt.png", tile=5120)

    def draw(self, c, res, t):
        if "asphalt.png" not in res.imgs:
            im = Image.open(res.prep / "asphalt.png").convert("RGBA")
            side = int(min(2048, max(512, 2048 * res.scale / 0.28)))
            if im.size[0] > side:
                im = im.resize((side, side), Image.LANCZOS)
            arr = np.ascontiguousarray(np.asarray(im))
            res.imgs["asphalt.png"] = skia.Image.fromarray(arr, colorType=skia.ColorType.kRGBA_8888_ColorType).withDefaultMipmaps()
        tile_image(c, res.imgs["asphalt.png"], res.view, self.tile, clip=False)


class Veil(Item):
    """An old cluster sinks back into the dark: the asphalt drawn again over a world rectangle at `strength`, fading
    in over `dur` with feathered edges; t_out lifts it."""
    z = 90

    def __init__(self, film, x0, y0, x1, y1, t_in, t_out=None, strength=0.88, dur=0.5):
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
        fp.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 200))
        c.drawRect(self.rect.makeInset(320, 320), fp)
        c.restore()


class Glow(Item):
    """A soft pool of lamp light (screen blend)."""
    z = -80

    def __init__(self, x, y, r, a=0.06, rgb=SODIUM, t_in=-5.0, t_out=None, z=None):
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

    def __init__(self, x, y, r, t, a=0.3, rgb=YELLOW, dur=0.7):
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
class Road(Item):
    """Road-paint lettering on the asphalt (thermoplastic, worn): narrow and tall (sx). Appears whole at t_in with a
    small pop (land=True: never a partial or passing number), is painted on left to right (spray = seconds), or rises
    in. q_from shows question marks for the digits from q_from until t_in. y is the baseline."""
    z = 60

    def __init__(self, text, x, y, size, t_in=-5.0, rgb=WHITE, align="center", track=0.02, max_w=None, spray=0.0,
                 land=False, hit=None, t_out=None, rot=0.0, pulses=(), alpha=1.0, q_from=None, font="paint", sound=None,
                 sx=SX):
        super().__init__(t_in if q_from is None else q_from, t_out, None, bool(hit) or sound is not None)
        self.text, self.x, self.y, self.size, self.rgb, self.align = text, x, y, size, rgb, align
        self.track, self.max_w, self.spray, self.land, self.hit, self.rot = track, max_w, spray, land, hit, rot
        self.pulses, self.alpha, self.q_from, self.font, self.sound, self.sx = tuple(pulses), alpha, q_from, font, sound, sx
        self.t_land = t_in

    def cues(self):
        out = []
        if self.hit and self.t_land > 0:
            out.append(("impact", self.t_land, self.hit, {}))
        if self.sound and self.t_land > 0:
            out.append((self.sound, self.t_land, 0.3, {}))
        return out

    def _size(self, res):
        if self.max_w:
            return min(self.size, self.max_w / max(1e-6, tw(res, self.text, 1000, self.font, self.track, self.sx)) * 1000)
        return self.size

    def width(self, res, text=None):
        return tw(res, text or self.text, self._size(res), self.font, self.track, self.sx)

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
        k *= pulse_k(self.pulses, t)
        w = tw(res, text, size, self.font, self.track, self.sx)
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
        dtext(c, res, text, x0 + size * 0.012, y + size * 0.02, size, self.font, paint((0, 0, 0), 0.45 * a, blur=size * 0.02),
              self.track, "left", self.sx)                                          # the paint is a little raised
        c.saveLayer(box, None)
        dtext(c, res, text, x0, y, size, self.font, paint(rgb, 0.95 * a), self.track, "left", self.sx)
        wear_knockout(c, res, box, 0.5, seed=len(self.text), scale=max(0.6, size / 500))
        c.restore()
        c.restore()


class Marker(Item):
    """Grease-marker writing (fluorescent yellow by default): written on left to right over `write` seconds, or
    landing whole (land=True). y is the baseline."""
    z = 64

    def __init__(self, text, x, y, size, t_in=-5.0, rgb=MARKER, align="center", write=0.35, land=False, rot=0.0,
                 t_out=None, alpha=1.0, max_w=None, sound=True, pulses=(), track=0.0, outline=False):
        super().__init__(t_in, t_out, None, sound)
        self.outline = outline
        self.text, self.x, self.y, self.size, self.rgb, self.align = text, x, y, size, rgb, align
        self.write, self.land, self.rot, self.alpha, self.max_w, self.pulses, self.track = (write, land, rot, alpha, max_w,
                                                                                           tuple(pulses), track)

    def cues(self):
        if self.t_in <= 0:
            return []
        return [("marker", self.t_in, 0.22, {})] if not self.land else [("impact", self.t_in, 0.25, {})]

    def _size(self, res):
        return fit(res, self.text, self.max_w, "marker", self.track, cap=self.size) if self.max_w else self.size

    def width(self, res):
        return text_width(res, self.text, self._size(res), "marker", self.track)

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
        k *= pulse_k(self.pulses, t)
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
        dtext(c, res, self.text, x0 + size * 0.02, self.y + size * 0.03, size, "marker",
              paint((0, 0, 0), 0.55 * a, blur=size * 0.03), self.track, "left")
        if self.outline:
            op = paint((12, 12, 14), 0.9 * a, stroke=size * 0.09)
            dtext(c, res, self.text, x0, self.y, size, "marker", op, self.track, "left")
        c.saveLayer(box, None)
        dtext(c, res, self.text, x0, self.y, size, "marker", paint(lighten(self.rgb, 0.1), a, blur=size * 0.035), self.track, "left")
        dtext(c, res, self.text, x0, self.y, size, "marker", paint(self.rgb, a), self.track, "left")
        wear_knockout(c, res, box, 0.35, seed=len(self.text) + 3)
        c.restore()
        c.restore()


class PaintLines(Item):
    """Painted lines on the asphalt (a list of point lists): drawn whole, or painted on in order over `dur`.
    arrow=True puts a head on the last one."""
    z = 20

    def __init__(self, strokes, t_in=-5.0, rgb=WHITE, width=45, dur=0.0, arrow=False, t_out=None, alpha=1.0, sound=None,
                 z=None, cap="butt", dash=None):
        super().__init__(t_in, t_out, z, sound is not None)
        self.rgb, self.width, self.dur, self.arrow, self.alpha, self.sound, self.dash = rgb, width, dur, arrow, alpha, sound, dash
        self.cap = skia.Paint.kButt_Cap if cap == "butt" else skia.Paint.kRound_Cap
        self.paths = []
        for pts in strokes:
            p = skia.Path()
            p.moveTo(*pts[0])
            for q in pts[1:]:
                p.lineTo(*q)
            self.paths.append(p)
        self.end, self.prev = strokes[-1][-1], strokes[-1][-2]
        xs = [q[0] for s in strokes for q in s]
        ys = [q[1] for s in strokes for q in s]
        self.rect = skia.Rect.MakeLTRB(min(xs) - 300, min(ys) - 300, max(xs) + 300, max(ys) + 300)

    def cues(self):
        return [(self.sound, self.t_in, 0.25, {})] if (self.sound and self.t_in > 0) else []

    def bounds(self, res):
        return self.rect

    def draw(self, c, res, t):
        a = self.alpha * self.fade(t) * (1.0 if (self.t_in <= 0 or self.dur > 0) else ramp(t, self.t_in, 0.25))
        u = ramp(t, self.t_in, self.dur) if (self.t_in > 0 and self.dur > 0) else 1.0
        if a <= 0 or u <= 0:
            return
        n = len(self.paths)
        c.saveLayer(self.rect, None)
        p = paint(self.rgb, 0.92 * a, stroke=self.width)
        p.setStrokeCap(self.cap); p.setStrokeJoin(skia.Paint.kMiter_Join)
        if self.dash:
            p.setPathEffect(skia.DashPathEffect.Make(list(self.dash), 0))
        for i, path in enumerate(self.paths):
            ui = clamp(u * n - i)
            if ui <= 0:
                break
            c.drawPath(partial_path(path, ui), p)
        if self.arrow and u >= 0.9:
            ex, ey = self.end
            px, py = self.prev
            ang = math.atan2(ey - py, ex - px)
            L = self.width * 4.0
            head = skia.Path()
            head.moveTo(ex + 0.5 * L * math.cos(ang), ey + 0.5 * L * math.sin(ang))
            for s in (-1, 1):
                head.lineTo(ex - L * math.cos(ang + s * 0.6), ey - L * math.sin(ang + s * 0.6))
            head.close()
            c.drawPath(head, paint(self.rgb, 0.92 * a * ramp(u, 0.9, 0.1)))
        wear_knockout(c, res, self.rect, 0.45, seed=9, scale=0.8)
        c.restore()


def hatch(c, rect, rgb, a, width, pitch, ang=45.0):
    """Diagonal no-parking stripes over a rectangle (clip first)."""
    p = paint(rgb, a, stroke=width)
    p.setStrokeCap(skia.Paint.kButt_Cap)
    h = rect.height()
    k = math.tan(math.radians(ang)) * h
    x = rect.left() - k - pitch
    while x < rect.right() + pitch:
        c.drawLine(x, rect.bottom(), x + k, rect.top(), p)
        x += pitch


# ------------------------------------------------------------------ the cars
class CarBay(Item):
    """A drawn car (make_board.py image), nose at (x, y) pointing along `rot` (0 = left, -90 = up... see code), cut
    to its value: solid for frac(t) of its length from the nose, a dashed outline behind it. Under the outline the
    lost value is hatched: slices = [(f_lo, f_hi, t_on, bright)] (bright = lost in this bay's year). It drives in
    from `drive` (dx, dy world px) at t_in, or is there from the start (t_in <= 0). frac = [(t, value), ...] keys;
    the cut slides between keys in `cut_dur`. pulses = times the newest slice glows."""
    z = 30

    def __init__(self, kind, x, y, L, frac, slices=(), t_in=-5.0, rot=0.0, drive=(2400, 0), cut_dur=0.4, pulses=(),
                 ghost_a=0.8, t_out=None, sound=True, lit=0.0):
        super().__init__(t_in, t_out, None, sound)
        self.kind, self.x, self.y, self.L, self.rot, self.drive = kind, x, y, L, rot, drive
        self.keys = sorted(frac)
        self.slices, self.cut_dur, self.pulses, self.ghost_a, self.lit = list(slices), cut_dur, tuple(pulses), ghost_a, lit
        m = CARS[f"car_{kind}.png"]
        self.m = m
        self.s = L / m["px_per_L"]                              # world px per image px
        self.W = m["W"] * self.s
        spec = BOARD.CARS[kind]
        body, _, _, _ = BOARD.car_paths(spec, m["L"], m["W"])
        self.body = body

    def frac(self, t):
        f = self.keys[0][1]
        for (tk, v), (tk0, v0) in zip(self.keys[1:], self.keys[:-1]):
            if t >= tk:
                f = v0 + (v - v0) * ease_in_out(ramp(t, tk, self.cut_dur))
        return f

    def cues(self):
        out = []
        if self.t_in > 0:
            out.append(("slide", self.t_in, 0.35, {}))
        for tk, _ in self.keys[1:]:
            if tk > 0:
                out.append(("drop", tk, 0.3, {}))
        return out

    def bounds(self, res):
        r = self.L * 0.75 + 500 + abs(self.drive[0]) * (1 if self.t_in > 0 else 0)
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r + self.L, self.y + r)

    def _img(self, res, name):
        key = "car:" + name
        if key not in res.imgs:
            im = Image.open(res.prep / name).convert("RGBA")
            arr = np.ascontiguousarray(np.asarray(im))
            res.imgs[key] = skia.Image.fromarray(arr, colorType=skia.ColorType.kRGBA_8888_ColorType,
                                                 alphaType=skia.AlphaType.kUnpremul_AlphaType).withDefaultMipmaps()
        return res.imgs[key]

    def draw(self, c, res, t):
        a = self.fade(t)
        dx = dy = 0.0
        if self.t_in > 0:
            if t < self.t_in:
                return
            u = ease_out_cubic(ramp(t, self.t_in, 0.65))
            a *= ramp(t, self.t_in, 0.15)
            dx, dy = self.drive[0] * (1 - u), self.drive[1] * (1 - u)
        if a <= 0:
            return
        m, s = self.m, self.s
        f = self.frac(t)
        c.save()
        c.translate(self.x + dx, self.y + dy)
        c.rotate(self.rot)
        c.scale(s, s)                                           # now in image px of the car, nose at (0, 0)
        L, W = m["L"], m["W"]
        dst = skia.Rect.MakeXYWH(-m["nose_x"], -m["cy"], m["w"], m["h"])
        cut = f * L
        # the lost value: hatch inside the car's outline, slice by slice
        for (f0, f1, t_on, bright) in self.slices:
            if t < t_on or f1 <= f + 1e-4:
                continue
            ua = ramp(t, t_on, 0.3) if t_on > 0 else 1.0
            lo = max(f0, f) * L
            r = skia.Rect.MakeLTRB(lo, -W * 0.6, f1 * L, W * 0.6)
            c.save()
            c.clipPath(self.body, skia.ClipOp.kIntersect, True)
            c.clipRect(r, skia.ClipOp.kIntersect, True)
            c.drawRect(r, paint((0, 0, 0), 0.35 * a))
            pk = 0.0
            for tp in (self.pulses if bright else ()):
                if tp <= t < tp + 0.9:
                    pk = max(pk, math.sin(math.pi * (t - tp) / 0.9))
            rgb = lighten(YELLOW, 0.35 * pk) if bright else YELLOW_D
            hatch(c, r, rgb, (0.92 if bright else 0.55) * a * ua, 0.075 * W, 0.20 * W)
            c.restore()
        # the solid car up to the cut
        p = skia.Paint(AntiAlias=True); p.setAlphaf(a)
        c.save()
        c.clipRect(skia.Rect.MakeLTRB(-m["nose_x"] - 10, -m["cy"] - 10, cut, m["h"]), skia.ClipOp.kIntersect, True)
        c.drawImageRect(self._img(res, f"car_{self.kind}.png"), dst, SAMPLING, p)
        if self.lit > 0:
            c.drawPath(self.body, paint(COOL, 0.10 * self.lit * a, blur=0.03 * W))
        c.restore()
        # the dashed outline of what is gone
        if f < 0.999:
            gp = skia.Paint(AntiAlias=True); gp.setAlphaf(self.ghost_a * a)
            c.save()
            c.clipRect(skia.Rect.MakeLTRB(cut, -m["cy"] - 10, m["w"], m["h"]), skia.ClipOp.kIntersect, True)
            c.drawImageRect(self._img(res, f"car_{self.kind}_ghost.png"), dst, SAMPLING, gp)
            c.restore()
            # the cut: a clean white edge across the car
            c.save()
            c.clipPath(self.body, skia.ClipOp.kIntersect, True)
            c.drawLine(cut, -W * 0.6, cut, W * 0.6, paint(WHITE, 0.9 * a, stroke=0.018 * W))
            c.restore()
        c.restore()

    def cut_xy(self, f):
        """World point of the cut at value share f on the car's centre line (parked position)."""
        r = math.radians(self.rot)
        d = f * self.L
        return self.x + d * math.cos(r), self.y + d * math.sin(r)


class Plate(Item):
    """A dark rounded plate under a figure (so red paint reads over the yellow hatch)."""
    z = 58

    def __init__(self, x, y, w, h, t_in):
        super().__init__(t_in, None, None, False)
        self.x, self.y, self.w, self.h = x, y, w, h

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w, self.y - self.h, self.x + self.w, self.y + self.h)

    def draw(self, c, res, t):
        a = ramp(t, self.t_in, 0.2) * self.fade(t)
        if a <= 0:
            return
        r = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        c.drawRoundRect(r, 40, 40, paint((10, 10, 12), 0.9 * a, blur=6))


class WheelStop(Item):
    """A concrete wheel stop (parking block), seen from above: long axis vertical when vertical=True."""
    z = 18

    def __init__(self, x, y, length, width=130, vertical=True, t_in=-5.0):
        super().__init__(t_in, None, None, False)
        self.x, self.y, self.len, self.wd, self.vertical = x, y, length, width, vertical

    def bounds(self, res):
        r = self.len
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def draw(self, c, res, t):
        w, h = (self.wd, self.len) if self.vertical else (self.len, self.wd)
        r = skia.Rect.MakeXYWH(self.x - w / 2, self.y - h / 2, w, h)
        c.drawRoundRect(r.makeOffset(18, 26), 20, 20, paint((0, 0, 0), 0.6, blur=22))
        g = skia.GradientShader.MakeLinear([skia.Point(r.left(), r.top()), skia.Point(r.right(), r.bottom())],
                                           [col(lighten(CONCRETE, 0.15)), col(CONCRETE), col(shade(CONCRETE, 0.62))],
                                           [0.0, 0.5, 1.0])
        p = skia.Paint(AntiAlias=True); p.setShader(g)
        c.drawRoundRect(r, 20, 20, p)
        c.save(); c.clipRect(r)
        wear_knockout(c, res, r, 0.25, seed=int(self.y) % 97)
        c.restore()
        for k in (-0.3, 0.3):                                    # the two rebar pins
            px, py = (self.x, self.y + k * h) if self.vertical else (self.x + k * w, self.y)
            c.drawCircle(px, py, self.wd * 0.12, paint((70, 66, 60), 0.9))
            c.drawCircle(px - 4, py - 4, self.wd * 0.05, paint((190, 186, 176), 0.6))


class Stain(Item):
    """An oil stain on the asphalt, where cars have stood (soft dark blots)."""
    z = -60

    def __init__(self, x, y, r, seed=0, a=0.5):
        super().__init__(-5.0, None, None, False)
        rng = np.random.default_rng(seed)
        self.blots = [(x + rng.uniform(-0.6, 0.6) * r, y + rng.uniform(-0.35, 0.35) * r, rng.uniform(0.3, 0.75) * r,
                       rng.uniform(0.25, 0.55) * r, rng.uniform(0.4, 1.0)) for _ in range(5)]
        self.x, self.y, self.r, self.a = x, y, r, a

    def bounds(self, res):
        r = self.r * 2
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def draw(self, c, res, t):
        for (bx, by, rx, ry, k) in self.blots:
            c.drawOval(skia.Rect.MakeLTRB(bx - rx, by - ry, bx + rx, by + ry), paint((0, 0, 0), self.a * k, blur=ry * 0.5))


class Pennants(Item):
    """A string of plastic pennants strung across the lot, seen from above: a sagging line with triangles hanging
    from it, each with its shadow on the asphalt; they flutter a little."""
    z = 70
    COLS = [(214, 40, 40), (248, 196, 32), (36, 96, 200), (240, 238, 232), (34, 160, 84)]

    PERIOD = None                                                   # set to the film's duration: the flutter loops

    def __init__(self, x0, y0, x1, y1, sag=120, pitch=280, size=230, seed=0, t_in=-5.0):
        super().__init__(t_in, None, None, False)
        self.x0, self.y0, self.x1, self.y1, self.sag, self.pitch, self.size = x0, y0, x1, y1, sag, pitch, size
        n = int(math.hypot(x1 - x0, y1 - y0) / pitch)
        rng = np.random.default_rng(seed)
        self.flags = [((i + 0.5) / n, self.COLS[(i + seed) % len(self.COLS)], rng.uniform(0, 6.28)) for i in range(n)]

    def bounds(self, res):
        return skia.Rect.MakeLTRB(min(self.x0, self.x1) - 600, min(self.y0, self.y1) - 600,
                                  max(self.x0, self.x1) + 600, max(self.y0, self.y1) + 900)

    def at(self, u):
        return self.x0 + (self.x1 - self.x0) * u, self.y0 + (self.y1 - self.y0) * u + self.sag * 4 * u * (1 - u)

    def draw(self, c, res, t):
        line = skia.Path()
        line.moveTo(*self.at(0))
        for k in range(1, 41):
            line.lineTo(*self.at(k / 40))
        c.save(); c.translate(60, 110)
        c.drawPath(line, paint((0, 0, 0), 0.45, stroke=14, blur=10))
        c.restore()
        s = self.size
        for (u, rgb, ph) in self.flags:
            x, y = self.at(u)
            P = self.PERIOD or 40.0
            w1, w2 = 2 * math.pi * round(2.3 * P / (2 * math.pi)) / P, 2 * math.pi * round(5.1 * P / (2 * math.pi)) / P
            sw = 0.12 * math.sin(t * w1 + ph) + 0.05 * math.sin(t * w2 + ph * 2)
            tri = skia.Path()
            tri.moveTo(x - s * 0.42, y); tri.lineTo(x + s * 0.42, y)
            tri.lineTo(x + s * sw * 1.6, y + s * 1.25); tri.close()
            c.save(); c.translate(70, 130)
            c.drawPath(tri, paint((0, 0, 0), 0.4, blur=16))
            c.restore()
            g = skia.GradientShader.MakeLinear([skia.Point(x - s * 0.4, y), skia.Point(x + s * 0.4, y + s)],
                                               [col(lighten(rgb, 0.18)), col(rgb), col(shade(rgb, 0.7))], [0.0, 0.5, 1.0])
            p = skia.Paint(AntiAlias=True); p.setShader(g)
            c.drawPath(tri, p)
        c.drawPath(line, paint((210, 206, 196), 0.85, stroke=9))


class DoubleYellow(Item):
    """The double yellow line through the cut points (the depreciation curve), painted on along its length between
    t_in and t_in + dur. glow = [(t, s0, s1)] lights the part between path shares s0..s1 for a while."""
    z = 66

    def __init__(self, pts, t_in, dur=1.2, gap=34, width=26, t_out=None, glow=(), alpha=1.0):
        super().__init__(t_in, t_out, None, True)
        self.pts, self.dur, self.gap, self.width, self.glow, self.alpha = pts, dur, gap, width, list(glow), alpha
        self.path = self._smooth(pts)
        xs = [p[0] for p in pts]
        ys = [p[1] for p in pts]
        self.rect = skia.Rect.MakeLTRB(min(xs) - 500, min(ys) - 500, max(xs) + 500, max(ys) + 500)
        pm = skia.PathMeasure(self.path, False)
        self.length = pm.getLength()

    @staticmethod
    def _smooth(pts, k=0.5):
        p = skia.Path()
        p.moveTo(*pts[0])
        n = len(pts)
        for i in range(n - 1):
            p0, p1, p2 = pts[max(0, i - 1)], pts[i], pts[i + 1]
            p3 = pts[min(n - 1, i + 2)]
            c1 = (p1[0] + (p2[0] - p0[0]) * k / 3, p1[1] + (p2[1] - p0[1]) * k / 3)
            c2 = (p2[0] - (p3[0] - p1[0]) * k / 3, p2[1] - (p3[1] - p1[1]) * k / 3)
            p.cubicTo(c1[0], c1[1], c2[0], c2[1], p2[0], p2[1])
        return p

    def cues(self):
        return [("slide", self.t_in, 0.3, {})]

    def bounds(self, res):
        return self.rect

    def _seg(self, s0, s1):
        pm = skia.PathMeasure(self.path, False)
        out = skia.Path()
        pm.getSegment(s0 * self.length, s1 * self.length, out, True)
        return out

    def draw(self, c, res, t):
        a = self.alpha * self.fade(t)
        u = ease_in_out(ramp(t, self.t_in, self.dur))
        if a <= 0 or u <= 0:
            return
        part = partial_path(self.path, u)
        c.saveLayer(self.rect, None)
        # two parallel lines: one wide stroke with its middle cut out
        st = paint((0, 0, 0), 0.5 * a, stroke=2 * self.gap + self.width, blur=self.width * 0.4)
        st.setStrokeCap(skia.Paint.kButt_Cap)
        c.save(); c.translate(self.width * 0.3, self.width * 0.45); c.drawPath(part, st); c.restore()
        st = paint(YELLOW, 0.95 * a, stroke=2 * self.gap + self.width)
        st.setStrokeCap(skia.Paint.kButt_Cap)
        c.drawPath(part, st)
        cut = paint((0, 0, 0), 1.0, stroke=2 * self.gap - self.width)
        cut.setStrokeCap(skia.Paint.kSquare_Cap)
        cut.setBlendMode(skia.BlendMode.kDstOut)
        c.drawPath(part, cut)
        wear_knockout(c, res, self.rect, 0.4, seed=4, scale=0.8)
        c.restore()
        for (tg, s0, s1) in self.glow:
            if tg <= t < tg + 1.6:
                k = math.sin(math.pi * clamp((t - tg) / 1.6))
                seg = self._seg(s0, min(s1, u))
                c.drawPath(seg, paint(lighten(YELLOW, 0.3), 0.45 * k * a, stroke=self.width * 5, blur=self.width * 2.5))


class LaneArrow(Item):
    """A big painted lane arrow (straight ahead), from (x, y0) pointing to (x, y1); wipes on along its length."""
    z = 22

    def __init__(self, x, y0, y1, width=200, t_in=-5.0, dur=0.6, rgb=WHITE, t_out=None):
        super().__init__(t_in, t_out, None, True)
        self.x, self.y0, self.y1, self.w, self.dur, self.rgb = x, y0, y1, width, dur, rgb

    def cues(self):
        return [("slide", self.t_in, 0.3, {})] if self.t_in > 0 else []

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 800, min(self.y0, self.y1) - 400, self.x + 800, max(self.y0, self.y1) + 400)

    def draw(self, c, res, t):
        a = self.fade(t)
        u = ease_in_out(ramp(t, self.t_in, self.dur)) if self.t_in > 0 else 1.0
        if a <= 0 or u <= 0:
            return
        d = 1 if self.y1 > self.y0 else -1
        hl = 2.4 * self.w                                          # head length
        sy1 = self.y1 - d * hl
        p = skia.Path()
        w = self.w
        p.moveTo(self.x - w / 2, self.y0); p.lineTo(self.x + w / 2, self.y0); p.lineTo(self.x + w / 2, sy1)
        p.lineTo(self.x + 1.6 * w, sy1); p.lineTo(self.x, self.y1); p.lineTo(self.x - 1.6 * w, sy1)
        p.lineTo(self.x - w / 2, sy1); p.close()
        r = skia.Rect.MakeLTRB(self.x - 2 * w, min(self.y0, self.y1) - 50, self.x + 2 * w, max(self.y0, self.y1) + 50)
        c.save()
        yc = self.y0 + (self.y1 - self.y0) * u
        c.clipRect(skia.Rect.MakeLTRB(r.left(), min(self.y0, yc), r.right(), max(self.y0, yc)))
        c.saveLayer(r, None)
        c.drawPath(p, paint(self.rgb, 0.93 * a))
        wear_knockout(c, res, r, 0.5, seed=21, scale=0.8)
        c.restore()
        c.restore()


# ------------------------------------------------------------------ paper things
class Tape(Item):
    """A strip of clear packing tape holding paper down (slightly shiny, edges a little brighter)."""
    z = 46

    def __init__(self, x, y, w, h, rot=0.0, t_in=-5.0):
        super().__init__(t_in, None, None, False)
        self.x, self.y, self.w, self.h, self.rot = x, y, w, h, rot

    def bounds(self, res):
        r = max(self.w, self.h)
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def draw(self, c, res, t):
        a = ramp(t, self.t_in + 0.3, 0.15) if self.t_in > 0 else 1.0
        if a <= 0:
            return
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        r = skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, self.w, self.h)
        c.drawRect(r, paint((232, 226, 206), 0.32 * a))
        c.drawRect(r, paint((255, 255, 250), 0.28 * a, stroke=8))
        c.restore()


class Sticker(Item):
    """The window sticker (a drawing, not a real document): a white label with a navy header band, a few printed
    lines (grey rows for the small print), a price box and the source line. The price shows question marks until
    t_price, then lands whole. It drops onto the lot at t_in."""
    z = 40

    def __init__(self, x, y, w, h, t_price, q_from, t_in=-5.0, rot=0.0):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.w, self.h, self.rot, self.t_price, self.q_from = x, y, w, h, rot, t_price, q_from

    def cues(self):
        return [("impact", self.t_price, 0.4, {})] + ([("pop", self.t_in, 0.5, {})] if self.t_in > 0 else [])

    def bounds(self, res):
        r = max(self.w, self.h) * 0.8 + 300
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def price_box(self):
        w, h = self.w, self.h
        return (self.x - 0.42 * w, self.y + 0.08 * h, self.x + 0.42 * w, self.y + 0.33 * h)

    def draw(self, c, res, t):
        a = self.fade(t)
        k = 1.0
        if self.t_in > 0:
            u = ramp(t, self.t_in, 0.45)
            if u <= 0:
                return
            a *= ramp(t, self.t_in, 0.1)
            k = 1 + 0.12 * (1 - ease_out_cubic(u))
        w, h = self.w, self.h
        c.save()
        c.translate(self.x, self.y); c.rotate(self.rot); c.scale(k, k); c.translate(-self.x, -self.y)
        r = skia.Rect.MakeXYWH(self.x - w / 2, self.y - h / 2, w, h)
        c.drawRect(r.makeOffset(30, 46), paint((0, 0, 0), 0.6 * a, blur=40))
        g = skia.GradientShader.MakeLinear([skia.Point(r.left(), r.top()), skia.Point(r.right(), r.bottom())],
                                           [col((250, 249, 244)), col((236, 234, 226)), col((214, 210, 200))], [0.0, 0.6, 1.0])
        p = skia.Paint(AntiAlias=True); p.setShader(g); p.setAlphaf(a)
        c.drawRect(r, p)
        x0, y0 = r.left(), r.top()
        # header band
        hb = skia.Rect.MakeLTRB(x0 + 0.05 * w, y0 + 0.04 * h, r.right() - 0.05 * w, y0 + 0.17 * h)
        c.drawRect(hb, paint(NAVY_INK, a))
        s1 = fit(res, "AVERAGE PRICE PAID", hb.width() * 0.86, "tagb", 0.03, cap=0.075 * h)
        dtext(c, res, "AVERAGE PRICE PAID", self.x, hb.bottom() - (hb.height() - cap_h(res, "tagb", s1)) / 2, s1, "tagb",
              paint((246, 244, 236), a), 0.03)
        s2 = 0.05 * h
        yb = hb.bottom() + 0.035 * h + cap_h(res, "tagb", s2)
        dtext(c, res, "NEW VEHICLE · US", self.x, yb, s2, "tagb", paint(NAVY_INK, a), 0.04)
        yb2 = yb + 0.02 * h + cap_h(res, "tag", s2 * 0.85)
        dtext(c, res, "OCTOBER 2026", self.x, yb2 + 0.012 * h, s2 * 0.85, "tag", paint((80, 84, 96), a), 0.06)
        # grey rows: the small print of a sticker (not words)
        ry = yb2 + 0.05 * h
        rng = np.random.default_rng(3)
        for i in range(4):
            ww = rng.uniform(0.5, 0.78) * w
            c.drawRect(skia.Rect.MakeXYWH(x0 + 0.08 * w, ry + i * 0.032 * h, ww, 0.012 * h), paint((176, 178, 184), a))
            c.drawRect(skia.Rect.MakeXYWH(r.right() - 0.08 * w - 0.13 * w, ry + i * 0.032 * h, 0.13 * w, 0.012 * h),
                       paint((176, 178, 184), a))
        # price box
        bx0, by0, bx1, by1 = self.price_box()
        pb = skia.Rect.MakeLTRB(bx0, by0, bx1, by1)
        c.drawRect(pb, paint(NAVY_INK, a, stroke=0.012 * w))
        s3 = 0.04 * h
        dtext(c, res, "PRICE PAID, ON AVERAGE", self.x, by0 + 0.03 * h + cap_h(res, "tagb", s3), s3, "tagb",
              paint((80, 84, 96), a), 0.06)
        text = F.ATP_TXT
        if t < self.t_price:
            text = "".join("?" if ch.isdigit() else ch for ch in text)
        sp = fit(res, F.ATP_TXT, pb.width() * 0.84, "tagb", 0.0, cap=0.15 * h)
        kk = 1.0
        if t >= self.t_price:
            kk = 1 + 0.12 * (1 - ease_out_cubic(ramp(t, self.t_price, 0.3)))
        yp = by1 - 0.035 * h
        c.save()
        c.translate(self.x, yp - cap_h(res, "tagb", sp) / 2); c.scale(kk, kk); c.translate(-self.x, -(yp - cap_h(res, "tagb", sp) / 2))
        qa = 1.0 if t >= self.t_price else (0.35 + 0.15 * math.sin(t * 5.0)) * (ramp(t, self.q_from, 0.25) if self.q_from > 0 else 1.0)
        dtext(c, res, text, self.x, yp, sp, "tagb", paint(NAVY_INK, a * qa), 0.0)
        c.restore()
        # footer
        s4 = 0.03 * h
        src = "SOURCE: KELLEY BLUE BOOK / COX AUTOMOTIVE"
        s4 = fit(res, src, 0.84 * w, "tag", 0.04, cap=s4)
        dtext(c, res, src, self.x, r.bottom() - 0.055 * h, s4, "tag", paint((90, 94, 104), a), 0.04)
        note = "A DRAWING OF THE FIGURE, NOT A REAL STICKER"
        dtext(c, res, note, self.x, r.bottom() - 0.055 * h + 0.038 * h, fit(res, note, 0.8 * w, "tag", 0.04, cap=s4 * 0.9),
              "tag", paint((130, 132, 140), a), 0.04)
        c.restore()


class KeyTag(Item):
    """A car key on a ring with a manila key tag (the kind a dealer hangs on every key), lying on the asphalt.
    lines = [(text, size, font, rgb)] written on the tag (marker or print). (x, y) = the tag's centre."""
    z = 56

    def __init__(self, lines, x, y, w, h, t_in=-5.0, rot=0.0, seed=0):
        super().__init__(t_in, None, None, True)
        self.lines, self.x, self.y, self.w, self.h, self.rot = lines, x, y, w, h, rot

    def cues(self):
        return [("click", self.t_in, 0.5, {}), ("slide", self.t_in, 0.25, {})] if self.t_in > 0 else []

    def bounds(self, res):
        r = max(self.w, self.h) + 1400
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def draw(self, c, res, t):
        a = self.fade(t)
        k, dy = 1.0, 0.0
        if self.t_in > 0:
            u = ramp(t, self.t_in, 0.5)
            if u <= 0:
                return
            a *= ramp(t, self.t_in, 0.1)
            k = 1 + 0.14 * (1 - ease_out_cubic(u))
            dy = -300 * (1 - ease_out_cubic(u))
        w, h = self.w, self.h
        c.save()
        c.translate(self.x, self.y + dy); c.rotate(self.rot); c.scale(k, k)
        # the key and its ring, above the tag
        ring_y = -h / 2 - 330
        c.drawCircle(18, ring_y + 26, 175, paint((0, 0, 0), 0.5 * a, stroke=26, blur=14))
        c.drawCircle(0, ring_y, 175, paint((176, 178, 182), a, stroke=26))
        c.drawCircle(0, ring_y, 175, paint((240, 240, 244), 0.5 * a, stroke=8))
        kp = skia.Path()                                             # the key: black head, steel blade, cut teeth
        kp.addRoundRect(skia.Rect.MakeXYWH(150, ring_y - 520, 330, 430), 110, 110)
        c.save(); c.translate(26, 40); c.drawPath(kp, paint((0, 0, 0), 0.55 * a, blur=26)); c.restore()
        c.drawPath(kp, paint((26, 27, 30), a))
        c.drawCircle(315, ring_y - 420, 34, paint((70, 72, 78), a))
        blade = skia.Path()
        bx = 480
        blade.moveTo(bx, ring_y - 360); blade.lineTo(bx + 620, ring_y - 360); blade.lineTo(bx + 700, ring_y - 300)
        for i in range(6):
            xx = bx + 640 - i * 95
            blade.lineTo(xx, ring_y - 240 - (40 if i % 2 else 0))
        blade.lineTo(bx, ring_y - 250); blade.close()
        c.save(); c.translate(20, 34); c.drawPath(blade, paint((0, 0, 0), 0.5 * a, blur=20)); c.restore()
        bg = skia.GradientShader.MakeLinear([skia.Point(0, ring_y - 360), skia.Point(0, ring_y - 240)],
                                            [col((226, 228, 232)), col((150, 154, 160))], [0.0, 1.0])
        bp = skia.Paint(AntiAlias=True); bp.setShader(bg); bp.setAlphaf(a)
        c.drawPath(blade, bp)
        c.drawLine(150, ring_y - 300, 60, ring_y - 120, paint((176, 178, 182), a, stroke=26))
        # string from the ring to the tag's hole
        c.drawLine(-40, ring_y + 170, -10, -h / 2 + 120, paint((236, 232, 220), a, stroke=12))
        c.drawLine(40, ring_y + 170, 10, -h / 2 + 120, paint((236, 232, 220), a, stroke=12))
        # the tag
        r = skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h)
        rr = skia.RRect.MakeRectXY(r, 0.12 * w, 0.12 * w)
        c.save(); c.translate(36, 56); c.drawRRect(rr, paint((0, 0, 0), 0.6 * a, blur=40)); c.restore()
        g = skia.GradientShader.MakeLinear([skia.Point(-w / 2, -h / 2), skia.Point(w / 2, h / 2)],
                                           [col(lighten(MANILA, 0.12)), col(MANILA), col(shade(MANILA, 0.86))], [0.0, 0.5, 1.0])
        p = skia.Paint(AntiAlias=True); p.setShader(g); p.setAlphaf(a)
        c.drawRRect(rr, p)
        c.drawCircle(0, -h / 2 + 120, 82, paint(lighten(MANILA, 0.25), a))
        c.drawCircle(0, -h / 2 + 120, 82, paint(shade(MANILA, 0.7), 0.6 * a, stroke=5))
        c.drawCircle(0, -h / 2 + 120, 42, paint((18, 18, 20), a))
        y = -h / 2 + 300
        for text, size, font, rgb in self.lines:
            s = fit(res, text, w * 0.84, font, 0.02, cap=size)
            y += cap_h(res, font, s) + size * 0.32
            dtext(c, res, text, 0, y, s, font, paint(rgb, 0.94 * a), 0.02)
        c.restore()


class TopBand(Item):
    """Keeps the top of the frame clean (YouTube's icons sit there): the plain asphalt redrawn over the top `top`
    share of the frame, fading out over `soft` below it, so no word is ever cut by the top edge."""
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
        tile_image(c, res.imgs.get("asphalt.png") or res.image(self.board.texture, 1024), res.view, self.board.tile, clip=False)
        c.resetMatrix()
        g = skia.GradientShader.MakeLinear([skia.Point(0, y1), skia.Point(0, y2)], [skia.Color(0, 0, 0, 255), skia.Color(0, 0, 0, 0)])
        mp = skia.Paint(); mp.setShader(g); mp.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(band, mp)
        c.restore(); c.restore()


class Disclaimer(Item):
    """The source and not-advice line, fixed to the frame just above the caption band, all film long."""
    z = 97

    def __init__(self, text, frac_y=0.687, size_frac=0.0182):
        super().__init__(-5.0, None, None, False)
        self.text, self.fy, self.fs = text, frac_y, size_frac

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, H = size.width(), size.height()
        c.save(); c.resetMatrix()
        fs = min(H * self.fs, fit(res, self.text, 0.80 * W, "tagb", 0.04))
        x, y = 0.465 * W, H * self.fy
        dtext(c, res, self.text, x + fs * 0.04, y + fs * 0.06, fs, "tagb", paint((0, 0, 0), 0.85, blur=fs * 0.12), 0.04)
        dtext(c, res, self.text, x, y, fs, "tagb", paint(WHITE, 0.82), 0.04)
        c.restore()


# ------------------------------------------------------------------ the film
def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    BOARD.make()
    global CARS
    CARS = json.loads((HERE / "assets" / "prep" / "cars.json").read_text())
    look = dict(LOOKS["night"], board="asphalt.png", bg=BG, grade=(1.03, 1.0, 0.96), dim=DIM, glow=0.24, vignette=0.6,
                grain=0.02, curve=0.22)
    film = Film(dur, fps=30, look=look)
    Pennants.PERIOD = dur - 0.1                                     # ~ the muxed length: the flutter loops too
    lb = LotBoard()
    film.items[film.items.index(film.board)] = lb
    film.board = lb
    kit.use_look("night")
    kit._cur.update(ink=WHITE, mute=WHITE_M, accent=YELLOW, good=WHITE, bad=RED, dim=DIM)
    film.fade_in, film.fade_out = 0.0, 0.0                         # the last frame IS the first frame
    film.room_tone = [[0, dur]]
    add, cue = film.add, film.cue
    res = doc.res()
    film._frames = []
    veils = []
    geo = {}

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.32, zmax=1.25, radius=None):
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

    def road(text, x, y, size, t=-5.0, rgb=WHITE, **k):
        t = k.pop("t_in", t)
        return add(Road(text, x, y, size, t, rgb=rgb, **k))

    def mark(text, x, y, size, t=-5.0, rgb=MARKER, **k):
        return add(Marker(text, x, y, size, t, rgb=rgb, **k))

    def veil(x0, y0, x1, y1, t_in, strength=0.88):
        v = add(Veil(film, x0, y0, x1, y1, t_in, strength=strength))
        veils.append(v)
        return v

    def chk_inside(name, t_key, box):
        """assert a world box lies inside the safe frame of the camera at t_key (no wobble)."""
        film._cam = None
        cx, cy, z, _ = film.camera(t_key)
        l, tp = cx - FW / z / 2, cy - FH / z / 2
        x0, y0, x1, y1 = box
        fx0, fx1 = (x0 - l) / (FW / z), (x1 - l) / (FW / z)
        fy0, fy1 = (y0 - tp) / (FH / z), (y1 - tp) / (FH / z)
        assert fx0 > 0.045 and fx1 < 0.885 and fy0 > 0.068 and fy1 < 0.70, (name, round(fx0, 3), round(fx1, 3),
                                                                            round(fy0, 3), round(fy1, 3))

    # ============================================================ A  HOOK (frame 0): lines 1, 12
    A0 = -2550
    t_14 = W(1, "fourteen") - 0.05
    t_2y = W(1, "two") - 0.05
    add(Pennants(XL - 1950, A0 - 260, XL + 1950, A0 - 200, sag=150, seed=1))
    s_q = 560
    q1, q2 = "HOW MUCH DOES A", "NEW CAR LOSE?"
    s_q = min(s_q, 3400 / tw(res, q1, 1000, "paintb", 0.02) * 1000)
    y_q1 = A0 + 260 + cap_h(res, "paintb", s_q)
    y_q2 = y_q1 + 150 + cap_h(res, "paintb", s_q)
    road(q1, XL, y_q1, s_q, font="paintb")
    road(q2, XL, y_q2, s_q, font="paintb", rgb=YELLOW)
    LA = 3000                                                       # the hook car
    ax0 = XL - LA / 2
    s_n = 480
    y_paid = y_q2 + 330 + cap_h(res, "paint", s_n)
    paid = road(F.ATP_TXT, ax0, y_paid, s_n, align="left")
    road("PAID NEW", ax0 + paid.width(res) + 90, y_paid, 230, rgb=WHITE_M, align="left", font="paint")
    car_y = y_paid + 250 + 0.5 * LA / BOARD.CARS["sedan"]["aspect"]
    WA = LA / BOARD.CARS["sedan"]["aspect"]
    sl_x0, sl_x1 = ax0 - 260, ax0 + LA + 160
    add(PaintLines([[(sl_x0, car_y - WA / 2 - 150), (sl_x1, car_y - WA / 2 - 150)],
                    [(sl_x0, car_y + WA / 2 + 150), (sl_x1, car_y + WA / 2 + 150)]], width=50))
    add(WheelStop(ax0 - 150, car_y, WA * 0.72))
    add(Stain(ax0 + 0.3 * LA, car_y, 500, seed=2, a=0.35))
    carA = add(CarBay("sedan", ax0, car_y, LA, [(-5, F.RESIDUAL[2])],
                      slices=[(F.RESIDUAL[1], 1.0, -5, True), (F.RESIDUAL[2], F.RESIDUAL[1], -5, True)],
                      pulses=(t_2y, W(12, "because") + 0.6), lit=1.0))
    y_gone = car_y + WA / 2 + 300 + cap_h(res, "paint", s_n)
    gone = road(F.LOSS2_TXT, ax0 + LA, y_gone, s_n, rgb=RED, align="right", pulses=(t_14,))
    road("IN 2 YEARS", ax0 + LA - gone.width(res) - 90, y_gone, 230, rgb=WHITE_M, align="right")
    s_src = 150
    y_src = y_gone + 170 + cap_h(res, "tag", s_src)
    road("AVERAGE NEW CAR, US · KBB / COX AUTOMOTIVE, OCT 2026 · KBB AVERAGE DEPRECIATION", XL, y_src, s_src,
         rgb=WHITE_M, font="tag", sx=1.0, max_w=3500)
    A1 = y_src + 60
    add(Flash(ax0 + LA - 400, y_gone - s_n * 0.4, 1300, t_14, a=0.22, rgb=RED))
    add(Glow(XL, (A0 + A1) / 2, 4300, a=0.08))
    add(Glow(XL + 400, car_y, 2000, a=0.05, rgb=COOL))
    geo["A"] = (A0, A1)
    boxA = (XL - 1850, A0 - 120, XL + 1850, A1 + 40)

    def a_key(t, k=1.0, rot=-0.3, strength=0.22):
        return frame(t, *boxA, rot=rot, k=k, strength=strength, light=(XL, car_y))

    zA = a_key(0.0)
    a_key(t_14 + 0.25, k=1.008, rot=-0.22)
    a_key(E(1) + 0.1, k=1.018, rot=-0.1, strength=0.26)

    # ============================================================ B  THE PRICE (line 2)
    B0 = A1 + 1150
    t2 = L(2)
    t_oct, t_rec, t_51 = W(2, "October") - 0.05, W(2, "record") - 0.05, W(2, "fifty") - 0.05
    sw_, sh_ = 2200, 2900
    stx, sty = XL - 650, B0 + sh_ / 2 + 60
    stk = add(Sticker(stx, sty, sw_, sh_, t_51, q_from=t2 - 0.6, rot=-1.5))
    add(Tape(stx - sw_ / 2 + 120, sty - sh_ / 2 + 40, 420, 150, rot=-40))
    add(Tape(stx + sw_ / 2 - 140, sty - sh_ / 2 + 30, 420, 150, rot=38))
    pw = 2050
    ph = pw * (0.70 * 683) / (0.58 * 1024)
    px, py = XL + 800, sty + sh_ / 2 + 120 + ph / 2
    add(Print("P01", px, py, pw, rot=2.5, t_in=-5.0, pin=False))
    add(Tape(px - pw / 2 + 60, py - ph / 2 + 40, 360, 130, rot=-35))
    road("NEW-CAR SHOWROOM", px - pw / 2 - 150, py + ph / 2 - 60, 170, rgb=WHITE_M, font="tag", sx=1.0, align="right")
    bx0, by0, bx1, by1 = stk.price_box()
    add(Stamp("RECORD", stx + 430, by0 - 300, size=240, rot=-9, t_in=t_rec, rgb=(206, 40, 34)))
    B1 = py + ph / 2 + 120
    add(Flash(stx, (by0 + by1) / 2, 1300, t_51, a=0.22, rgb=WHITE))
    add(Glow(XL, (B0 + B1) / 2, 4300, a=0.07))
    geo["B"] = (B0, B1)
    boxB = (XL - 1850, B0 - 60, XL + 1850, B1 + 60)
    frame(t2 + 0.4, *boxB, rot=0.3, strength=0.3, light=(XL, (B0 + B1) / 2))
    frame(t_51 + 0.2, *boxB, rot=0.15, k=1.04, strength=0.36, light=(stx, (by0 + by1) / 2))
    frame(E(2) + 0.1, *boxB, rot=0.0, k=1.06, strength=0.36, light=(stx, (by0 + by1) / 2))
    veil(XL - 2300, A0 - 600, XL + 1950, A1 + 200, t2 + 0.15)

    # ============================================================ C  THE ROW OF BAYS (lines 3-10)
    RP = 1250                                                       # bay pitch
    LC = 1800                                                       # car length in the bays
    WC = LC / BOARD.CARS["sedan"]["aspect"]
    C0 = B0 - 1050                                                  # header top
    nose = XR - 1700
    stop_x = nose - 120
    bay_x0, bay_x1 = stop_x - 130, nose + LC + 180
    lab_a = bay_x1 + 170                                            # the aisle labels (left-aligned)
    s_hd = 400
    y_hd = C0 + 300 + cap_h(res, "paintb", s_hd)
    t3, t4, t5, t6, t7, t8, t9, t10 = L(3), L(4), L(5), L(6), L(7), L(8), L(9), L(10)
    road("VALUE LEFT", bay_x0, y_hd, s_hd, font="paintb", align="left")
    y_kb = y_hd + 120 + cap_h(res, "paint", 230)
    road("KBB AVERAGE", bay_x0, y_kb, 230, rgb=WHITE_M, align="left", t_in=W(3, "Kelley") - 0.05, sound="slide")
    t_q30 = W(5, "fourteen") + 0.5
    q30a, q30b = "KBB: “ABOUT 30% OVER", "THE FIRST 2 YEARS”"
    assert F.KBB_30_TXT == q30a + " " + q30b
    y_kbb = y_kb + 110 + cap_h(res, "tag", 175)
    road(q30a, bay_x0, y_kbb, 175, rgb=WHITE_M, font="tag", sx=1.0, align="left", t_in=t_q30)
    y_kbb += 70 + cap_h(res, "tag", 175)
    road(q30b, bay_x0, y_kbb, 175, rgb=WHITE_M, font="tag", sx=1.0, align="left", t_in=t_q30 + 0.1)
    row0 = y_kbb + 200                                              # top of bay NEW
    hdr_top = y_hd - cap_h(res, "paintb", s_hd) - 110
    yc = [row0 + RP * (r + 0.5) for r in range(6)]
    add(PaintLines([[(bay_x0, row0 + RP * r), (bay_x1, row0 + RP * r)] for r in range(7)], width=48))
    for r in range(6):
        add(WheelStop(stop_x, yc[r], WC * 0.75))
        add(Stain(nose + 0.32 * LC, yc[r], 360, seed=10 + r, a=0.3))
    # times the bays fill
    t_y1, t_84 = W(3, "After") - 0.05, W(3, "eighty") - 0.05
    t_that, t_82 = W(4, "That") - 0.05, W(4, "eight") - 0.05
    t_y2, t_72, t_143 = W(5, "After") - 0.05, W(5, "seventy") - 0.05, W(5, "fourteen") - 0.05
    t_drop, t_slow, t_every, t_year = W(6, "drop") - 0.05, W(6, "slows") - 0.05, W(6, "every") - 0.05, W(6, "year") - 0.05
    t_one, t_three, t_five = W(7, "one") - 0.05, W(7, "three") - 0.05, W(7, "five") - 0.05
    t_56, t_36 = W(7, "fifty") - 0.05, W(7, "thirty") - 0.05
    t_first, t_steep = W(8, "first") - 0.05, W(8, "steepest") - 0.05
    t_two, t_skips = W(9, "two") - 0.05, W(9, "skips") - 0.05
    t_keep, t_less = W(10, "Keep") - 0.05, W(10, "less") - 0.05
    # when each bay's car rolls in and when it is cut to that year's value
    t_in_r = {0: -5.0, 1: t_y1, 2: t_y2, 3: t_drop - 0.55, 4: t_slow - 0.45, 5: t_every - 0.35}
    t_cut = {1: t_84, 2: t_72, 3: t_drop + 0.15, 4: t_slow + 0.2, 5: t_year + 0.05}
    pulses = {1: (t_82, t_one, t_first), 2: (t_first + 0.15,), 3: (t_56,), 5: (t_36, t_less)}
    cars = {}
    for r in range(6):
        if r == 0:
            keys, sl = [(-5, 1.0)], []
        else:
            keys = [(-5, F.RESIDUAL[r - 1]), (t_cut[r], F.RESIDUAL[r])]
            sl = [(F.RESIDUAL[r - 1], 1.0, -5, False), (F.RESIDUAL[r], F.RESIDUAL[r - 1], t_cut[r], True)]
        cars[r] = add(CarBay("sedan", nose, yc[r], LC, keys, slices=sl, t_in=t_in_r[r], pulses=pulses.get(r, ()),
                             drive=(2600, 0)))
    # the aisle: one block per bay, top to bottom: year, % left (lands on its word), worth, red loss
    s_yr, s_pc, s_v = 210, 450, 260
    y_yr = lambda r: yc[r] - RP / 2 + 45 + cap_h(res, "paint", s_yr)            # noqa: E731
    y_pc = lambda r: y_yr(r) + 85 + cap_h(res, "paint", s_pc)                   # noqa: E731
    y_wo = lambda r: y_pc(r) + 85 + cap_h(res, "paint", s_v)                    # noqa: E731
    y_lo = lambda r: y_wo(r) + 75 + cap_h(res, "paint", s_v)                    # noqa: E731
    assert y_lo(0) + 40 < yc[0] + RP / 2, "the aisle block must fit its bay"
    for r in range(6):
        t_lab = -5.0 if r == 0 else t_cut[r] - 0.02
        road(F.YEAR_TXT[r], lab_a, y_yr(r), s_yr, rgb=WHITE_M, align="left", t_in=(-5.0 if r == 0 else t_in_r[r] + 0.25))
        road(F.PCT_TXT[r], lab_a, y_pc(r), s_pc, rgb=WHITE, align="left", t_in=t_lab, land=r > 0, hit=0.3 if r > 0 else None,
             pulses=((t_84 + 0.5,) if r == 1 else ()))
    road(F.WORTH_TXT[0], lab_a, y_wo(0), s_v, rgb=WHITE, align="left")
    road(F.WORTH_TXT[1], lab_a, y_wo(1), s_v, rgb=WHITE, align="left", t_in=t_that, land=True, hit=0.25)
    road(F.YEAR_LOSS_TXT[1], lab_a, y_lo(1), s_v, rgb=RED, align="left", t_in=t_82, land=True, hit=0.35,
         q_from=t_84 + 0.3, pulses=(t_one, t_first))
    road(F.WORTH_TXT[2], lab_a, y_wo(2), s_v, rgb=WHITE, align="left", t_in=t_72 + 0.35, land=True)
    road(F.LOSS2_TXT, lab_a, y_lo(2), s_v, rgb=RED, align="left", t_in=t_143, land=True, hit=0.4, q_from=t_72 + 0.4)
    road(F.YEAR_LOSS_TXT[3], lab_a, y_lo(3), s_v, rgb=RED, align="left", t_in=t_56, land=True, hit=0.35, q_from=t_three)
    road(F.YEAR_LOSS_TXT[5], lab_a, y_lo(5), s_v, rgb=RED, align="left", t_in=t_36, land=True, hit=0.35, q_from=t_five,
         pulses=(t_less,))
    # -28% painted inside the hatch of bay 2 YRS (the two years' loss)
    g2x = nose + (F.RESIDUAL[2] + 1.0) / 2 * LC - 10
    add(Plate(g2x, yc[2], (1 - F.RESIDUAL[2]) * LC - 40, 330, t_143 + 0.2))
    road(F.LOSS2_PCT_TXT, g2x, yc[2] + 0.5 * cap_h(res, "paintb", 260), 260, rgb=RED, font="paintb", t_in=t_143 + 0.25,
         land=True, max_w=(1 - F.RESIDUAL[2]) * LC - 110)
    lab_r = lab_a + max(tw(res, t_, s_v, "paint", 0.02) for t_ in (F.WORTH_TXT[0], F.LOSS2_TXT, F.YEAR_LOSS_TXT[1]))
    lab_r = max(lab_r, lab_a + tw(res, "100%", s_pc, "paint", 0.02))
    # the double yellow line through the cut points (on the centre line of each car)
    cut_pts = [cars[r].cut_xy(F.RESIDUAL[r]) for r in range(6)]
    cut_pts = [(cut_pts[0][0], cut_pts[0][1] - RP * 0.45)] + cut_pts + [(cut_pts[5][0] - 60, cut_pts[5][1] + RP * 0.45)]
    add(DoubleYellow(cut_pts, t_drop - 0.1, dur=t_year + 0.4 - (t_drop - 0.1),
                     glow=[(t_steep - 0.3, 0.0, 0.42), (t_less - 0.3, 0.72, 1.0)]))
    C1 = row0 + 6 * RP + 80
    cx0, cx1 = bay_x0 - 120, lab_r + 80
    for r in range(6):
        add(Glow((cx0 + cx1) / 2, yc[r], 1900, a=0.045))
    add(Pennants(cx0 - 200, C0 - 120, cx1 + 200, C0 - 60, sag=140, seed=3))
    # the gap left of the bays: FIRST OWNER (line 8), 2-3 YRS OLD (line 9); KEEP IT LONGER below the last bay (line 10)
    gx = bay_x0 - 240                                               # the brackets' spine
    gl = gx - 170                                                   # the labels end here (right-aligned)
    s_g = 400

    def bracket(r0, r1, t_in, rgb, t_out=None):
        y0, y1 = yc[r0] - WC * 0.45, yc[r1] + WC * 0.45
        return add(PaintLines([[(gx + 150, y0), (gx, y0), (gx, y1), (gx + 150, y1)]], t_in, rgb=rgb, width=55, dur=0.45,
                              t_out=t_out, sound="slide", z=24))

    def two_lines(a_, b_, y_mid, t_in, rgb, t_out=None, x=None, align="right"):
        x = gl if x is None else x
        ch = cap_h(res, "paintb", s_g)
        road(a_, x, y_mid - 55, s_g, rgb=rgb, align=align, font="paintb", t_in=t_in, land=True, t_out=t_out)
        road(b_, x, y_mid + 55 + ch, s_g, rgb=rgb, align=align, font="paintb", t_in=t_in + 0.12, land=True, t_out=t_out)

    t_fo_out = t9 - 0.05
    bracket(0, 2, t_first, YELLOW, t_out=t_fo_out)
    yf = yc[1]
    two_lines("FIRST", "OWNER", yf, t_first, YELLOW, t_out=t_fo_out)
    bracket(2, 3, t_two, WHITE, t_out=t10 + 0.2)
    y23 = (yc[2] + yc[3]) / 2
    two_lines("2-3 YRS", "OLD", y23, t_two, WHITE, t_out=t10 + 0.2)
    gw = max(tw(res, w_, s_g, "paintb", 0.02) for w_ in ("FIRST", "OWNER", "2-3 YRS"))
    g_left = gl - gw - 120
    # KEEP IT LONGER: a lane arrow down from the last bay into open asphalt
    la_x = nose + 380
    la_y0, la_y1 = C1 + 120, C1 + 1700
    add(LaneArrow(la_x, la_y0, la_y1, width=230, t_in=t_keep, dur=0.55))
    kx = la_x + 700
    two_lines("KEEP IT", "LONGER", (la_y0 + la_y1) / 2 - 150, t_keep + 0.1, WHITE, x=kx, align="left")
    C2 = la_y1 + 80
    add(Flash(lab_a + 400, y_lo(1) - 100, 1100, t_82, a=0.22, rgb=RED))
    add(Flash(lab_a + 400, y_lo(2) - 100, 1300, t_143, a=0.24, rgb=RED))
    add(Flash(lab_a + 400, y_lo(3) - 100, 1100, t_56, a=0.22, rgb=RED))
    add(Flash(lab_a + 400, y_lo(5) - 100, 1100, t_36, a=0.22, rgb=RED))
    add(Flash(lab_a + 300, y_pc(1) - 150, 1100, t_84, a=0.2, rgb=WHITE))
    add(Flash(lab_a + 300, y_pc(2) - 150, 1100, t_72, a=0.2, rgb=WHITE))
    geo["C"] = (C0, C2)

    # camera on C
    top_C = C0 - 150
    frame(t3 + 0.4, cx0, top_C, cx1, yc[1] + RP * 0.5 + 40, rot=0.25, strength=0.3, light=(XR, yc[1] - 300))
    frame(t_84 + 0.25, cx0, top_C, cx1, yc[1] + RP * 0.5 + 40, rot=0.12, k=1.02, strength=0.34, light=(XR, yc[1]))
    # line 4: push in on bay 1 YR and its labels
    frame(t4 + 0.15, cx0, top_C, cx1, yc[1] + RP * 0.5 + 40, rot=0.0, k=1.035, strength=0.4, light=(lab_a, yc[1]))
    frame(E(4) + 0.05, cx0, top_C, cx1, yc[1] + RP * 0.5 + 40, rot=-0.1, k=1.045, strength=0.4, light=(lab_a, yc[1]))
    # line 5: bays NEW to 2 YRS with the header's KBB note
    frame(t5 + 0.35, cx0, hdr_top, cx1, yc[2] + RP * 0.5 + 40, rot=-0.2, strength=0.32,
          light=(XR, yc[2] - 200))
    frame(t_143 + 0.3, cx0, hdr_top, cx1, yc[2] + RP * 0.5 + 40, rot=-0.1, k=1.015,
          strength=0.34, light=(XR + 300, yc[2]))
    veil(XL - 2300, B0 - 600, XL + 1950, B1 + 400, t3 + 0.1)
    # line 6: pull back over all six bays (the line draws down the row)
    whole = (cx0 - 60, hdr_top, cx1 + 60, C1 + 60)
    frame(t6 + 0.45, *whole, rot=0.0, strength=0.25, light=(XR, (C0 + C1) / 2), radius=0.6 * FH / 0.45)
    frame(E(6) + 0.1, *whole, rot=0.15, k=1.01, strength=0.25, light=(XR, (C0 + C1) / 2), radius=0.6 * FH / 0.45)

    # line 7: ride down the aisle: years 1, 3, 5
    def rows_box(r0, r1, pad=60, x0=cx0, x1=cx1):
        # the bottom stops just under this row's own labels, so the next bay's year label falls under the band
        return (x0, hdr_top if r0 == 0 else yc[r0] - RP * 0.5 - pad, x1, yc[r1] + RP * 0.5 - (80 if r1 < 5 else -pad))
    frame(t_one + 0.15, *rows_box(0, 2), rot=-0.2, strength=0.38, light=(lab_a, yc[1]))
    frame(t_three - 0.45, *rows_box(0, 2), rot=-0.15, k=1.005, strength=0.38, light=(lab_a, yc[1]))
    frame(t_three + 0.15, *rows_box(1, 4), rot=0.0, strength=0.38, light=(lab_a, yc[3]))
    frame(t_five - 0.45, *rows_box(1, 4), rot=0.05, k=1.005, strength=0.38, light=(lab_a, yc[3]))
    frame(t_five + 0.15, *rows_box(2, 5), rot=0.2, strength=0.38, light=(lab_a, yc[5]))
    frame(E(7) + 0.05, *rows_box(2, 5), rot=0.25, k=1.005, strength=0.38, light=(lab_a, yc[5]))
    # lines 8-9: the gap and the bays (the aisle labels sink back meanwhile)
    gb_r = bay_x1 + 120
    frame(t8 + 0.4, *rows_box(0, 2, x0=g_left, x1=gb_r), rot=-0.25, strength=0.36, light=(gx + 900, yc[1]))
    frame(E(8) + 0.1, *rows_box(0, 2, x0=g_left, x1=gb_r), rot=-0.1, k=1.015, strength=0.38, light=(gx + 600, yc[1]))
    frame(t9 + 0.4, *rows_box(2, 3, x0=g_left, x1=gb_r), rot=0.2, strength=0.38, light=(gx + 600, y23))
    frame(E(9) + 0.1, *rows_box(2, 3, x0=g_left, x1=gb_r), rot=0.1, k=1.015, strength=0.38, light=(gx + 600, y23))
    av = add(Veil(film, lab_a - 60, top_C, cx1 + 900, C1, t8 - 0.1, t_out=t10 - 0.15, strength=0.9, dur=0.35))
    # line 10: bays 4 and 5 and the lane arrow below them
    box10 = (cx0, yc[3] - RP * 0.5 - 60, cx1, C2 + 60)
    frame(t10 + 0.35, *box10, rot=-0.15, strength=0.36, light=(XR, (yc[5] + la_y1) / 2))
    frame(E(10) + 0.1, *box10, rot=-0.05, k=1.015, strength=0.36, light=(XR, yc[5]))

    # ============================================================ E  REAL CARS VARY (lines 11-12), under B
    t11, t12 = L(11), L(12)
    t_vary, t_more, t_less2 = W(11, "vary") - 0.05, W(11, "more") - 0.05, W(11, "less") - 0.05
    t_check, t_resale, t_bec = W(12, "check") - 0.05, W(12, "resale") - 0.05, W(12, "because") - 0.05
    E0 = B1 + 1500
    add(Pennants(XL - 1950, E0, XL + 1950, E0 + 60, sag=140, seed=4))
    LE = 2000
    kinds = ["pickup", "suv", "sedan", "hatch"]
    xs_e = [XL - 1380, XL - 460, XL + 460, XL + 1380]
    ytop = E0 + 600
    add(PaintLines([[(XL - 1840 + 920 * i, ytop - 120), (XL - 1840 + 920 * i, ytop + LE + 120)] for i in range(5)], width=48))
    q_t = [t_vary + 0.05, t_vary + 0.25, t_more, t_less2]
    s_pe = 300
    y_pc_e = ytop + LE + 140 + 90 + cap_h(res, "paint", s_pe)
    for i, (kd, xe) in enumerate(zip(kinds, xs_e)):
        Lk = LE * (0.88 if kd == "hatch" else 1.0)
        add(WheelStop(xe, ytop - 40, 560, vertical=False))
        add(CarBay(kd, xe, ytop + 120, Lk, [(-5, 1.0)], rot=90.0, t_in=-5.0))
        spec = BOARD.CARS[kd]
        ry = ytop + 120 + Lk * (spec["roof"][0] + spec["roof"][1]) / 2
        mark("?", xe, ry + 190, 540, q_t[i], land=True, outline=True)
        road("??%", xe, y_pc_e, s_pe, rgb=WHITE, t_in=q_t[i] + 0.1, land=True, max_w=820)
    y_vl = y_pc_e + 130 + cap_h(res, "paint", 240)
    road("VALUE LEFT?", XL, y_vl, 240, rgb=WHITE_M, t_in=t_vary + 0.2)
    # the used-car lot print (left) and the key tag (right) (line 12)
    kt_w, kt_h = 2050, 1900
    kt_x = XL + 800
    kt_y = y_vl + 1150 + kt_h / 2
    add(KeyTag([("YOUR MODEL", 300, "marker", TAG_INK),
                ("RESALE", 420, "marker", (176, 30, 24)),
                ("VALUE?", 420, "marker", (176, 30, 24)),
                ("1 YR ___   3 YRS ___   5 YRS ___", 190, "tagb", TAG_INK)],
               kt_x, kt_y, kt_w, kt_h, t_in=t_check, rot=-4.0))
    p2w = 1150
    p2h = p2w * (0.71 * 768) / (0.335 * 1024)
    p2x, p2y = XL - 1250, y_vl + 380 + p2h / 2
    add(Print("P02", p2x, p2y, p2w, rot=-3.0, t_in=t_check - 0.25, pin=False))
    add(Tape(p2x - p2w / 2 + 60, p2y - p2h / 2 + 30, 340, 120, rot=-35, t_in=t_check - 0.25))
    road("USED-CAR LOT", p2x, p2y + p2h / 2 + 140 + cap_h(res, "tag", 150), 150, rgb=WHITE_M, font="tag", sx=1.0,
         t_in=t_check)
    E1 = max(kt_y + kt_h / 2, p2y + p2h / 2 + 300) + 120
    add(Glow(XL, (E0 + E1) / 2, 4300, a=0.07))
    geo["E"] = (E0, E1)
    boxE1 = (XL - 1900, E0 - 150, XL + 1900, y_vl + 80)
    frame(t11 + 0.45, *boxE1, rot=0.3, strength=0.3, light=(XL, (E0 + y_pc_e) / 2))
    frame(E(11) + 0.05, *boxE1, rot=0.15, k=1.015, strength=0.3, light=(XL, (E0 + y_pc_e) / 2))
    boxE2 = (XL - 1900, y_vl + 250, XL + 1900, E1 + 40)
    frame(t_check + 0.3, *boxE2, rot=0.0, strength=0.34, light=(XL, (y_vl + E1) / 2))
    tag_box = (kt_x - kt_w / 2 - 80, kt_y - kt_h / 2 - 950, kt_x + kt_w / 2 + 250, kt_y + kt_h / 2 + 150)
    frame(t_resale + 0.05, *tag_box, rot=-0.2, strength=0.4, light=(kt_x, kt_y), zmax=1.15)
    veil(cx0 - 200, C0 - 600, cx1 + 300, C2 + 400, t11 + 0.1)
    add(Veil(film, XL - 2600, E0 - 700, XL + 1950, E1 + 300, -5.0, t_out=t11 - 0.45, strength=0.95))

    # ============================================================ the loop: a whip back to the frame-0 key
    t_back = t_resale + 0.55
    for v in veils:
        v.t_out = t_back - 0.2
    frame(t_back, *tag_box, rot=-0.25, k=1.02, strength=0.4, light=(kt_x, kt_y), zmax=1.15)
    a_key(t_back + 1.0, k=1.012, rot=-0.25)
    # the last 0.6 s hold the frame-0 key exactly: the engine adds a handheld wobble that depends on t, so every key
    # in the hold is shifted by the wobble difference to t = 0 (one key per frame; the muxed file ends a few frames
    # before the voice's last sample, so no single end key can be trusted to be the last frame shown)
    def wob(t):
        hx = 7 * math.sin(t * 0.83 + 1.3) + 4 * math.sin(t * 1.71 + 0.2) + 2.5 * math.sin(t * 3.3)
        hy = 6 * math.sin(t * 0.67 + 2.1) + 3.5 * math.sin(t * 1.93 + 1.1) + 2 * math.sin(t * 2.9 + 0.5)
        hr = 0.12 * math.sin(t * 0.51 + 0.4) + 0.05 * math.sin(t * 1.37)
        return hx, hy, hr
    k0 = [k for k in film.cam_keys if k[0] == 0.0][0]
    w0 = wob(0.0)
    n0 = int(math.ceil((dur - 0.6) * 30))
    hold = [n / 30 for n in range(n0, int(math.floor(dur * 30)) + 1)] + [dur]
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
    add(kit.CaptionBand(film, top=0.655, soft=0.012))             # clean from 65.5 % down: the disclaimer line and
    add(TopBand(film))                                              # the captions sit on plain asphalt
    add(Disclaimer(F.DISCLAIMER_TXT))
    cue("whoosh", t_back + 0.2, 0.3)
    cue("riser", t6 - 0.6, 0.14, dur=0.7)
    cue("shimmer", t_steep, 0.16)
    film._zA = zA
    film._layout = geo
    film._timing_report = T.report()
    return film
