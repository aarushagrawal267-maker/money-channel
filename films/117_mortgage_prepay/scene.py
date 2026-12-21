"""117 ONE EXTRA MORTGAGE PAYMENT A YEAR: $143K SAVED?  Vertical Short (1080x1920) on this film's own board, THE
STAIRWELL WALL (make_board.py): a tall unfinished wall of fresh drywall in a house being built, under one work light.

  THE TAPE       a 30-ft tape measure hooked over a screw at the top of the wall hangs down it: the loan's term,
                 one foot a year, one inch a monthly payment (450 world px a foot, the wall's own scale). On "paid
                 off" its case reels up the blade from 30' to 23' 9" (285 months); a pencil outline keeps the old end.
  SPRAY          headings and big numbers sprayed through a stencil (Stick No Bills): black, green for money saved,
                 red for interest. Placeholders (pencil ?) until the number is spoken; a number never rolls.
  PENCIL         notes, sources, tallies, brackets, arrows, checkboxes in carpenter's pencil (Patrick Hand)
  PAINTER'S TAPE strips torn to scale = dollars (blue: borrowed $400,000; red: interest $585,266); on "falls" the
                 red strip is torn at $442,057 and the $143,209 piece peels off. Marker writing on tape (Mansalva).
  PHOTO          one print taped to the wall (P01, CC BY 2.0): a brick single-family house

Remake of 048_mortgage_prepay: every figure comes from facts.py (the old spec's rate, example loan, amortisation code
and asserts, plus checks of every string shown); script.json fact_notes maps them line by line.

    left column: the tape (x = XT) + content beside it      right column (x = XR, going down)
    A  HOOK (frame 0; line 1 and the loop)                  G  BEFORE YOU PREPAY (10-12): checklist
    B  THE LOAN (2): the house, $400,000, the tape key      C  7.28% (3), $2,737 a month (4)
       ... the tape runs on down the wall ...               D  THE STRIPS (5, 9): borrowed vs interest, the tear
    F  THE END OF THE TAPE (2, 8): 30 YEARS, reel to 23'9"  E  13 NOT 12 (6), the extra hits the balance (7)

Camera: A -> B -> pull back down the whole tape ("thirty years") -> C -> D -> E -> F (the reel) -> D (the tear) ->
pull back over the whole wall -> G -> left onto the frame-0 key of A; the last 0.6 s hold the frame-0 key frame by
frame, so the Short loops on the same picture.

World units are 4K px at zoom 1; a vertical frame at zoom z shows 3840/z x 6827/z. Every cluster is framed between
8.5 % and 64.5 % of the height and between 6 % and 86 % of the width; Band redraws the wall below 65.5 % and above
6.6 % (the captions and the player's icons sit on the plain wall).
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
                    partial_path, ramp, text_width, tile_image)

# ------------------------------------------------------------------ the look
INK = (30, 30, 34)               # black stencil spray
GREEN = (20, 132, 62)            # green spray: money saved
RED = (190, 38, 34)              # red spray: interest
GRAPH = (74, 74, 82)             # carpenter's pencil
MARKER = (24, 24, 28)            # marker on painter's tape
BLUE_T = (70, 140, 206)          # painter's tape
RED_T = (204, 60, 50)            # red tape
YEL = (246, 198, 32)             # the tape measure's blade
BG = (40, 38, 36)
DIM = (24, 22, 21)

PX = BOARD.PX_FT                 # world px a foot (450): the tape and the wall share it
PIN = PX / 12                    # world px an inch (37.5)
XT = -3700.0                     # the tape's axis
BWT = 260.0                      # the blade's width
Y0 = 330.0                       # zero on the tape (the hook end)
CASE_W, CASE_H = 860.0, 880.0
LX0, LX1 = XT + 430.0, -330.0    # left content, beside the tape
CWL = LX1 - LX0                  # 2940
XL = (LX0 + LX1) / 2
XR = 2600.0
CWR = 3000.0
RX0, RX1 = XR - CWR / 2, XR + CWR / 2
FH = kit.FORMATS["short"]["fh"]
FW = kit.FW
TOP_F, BOT_F = 0.085, 0.645      # a framed cluster sits between 8.5 % and 64.5 % of the height
LEFT_F, RIGHT_F = 0.06, 0.86     # ... and between 6 % and 86 % of the width
SPECK_TILE = 1600.0
GRAIN_TILE = 900.0


def yft(ft):
    return Y0 + ft * PX


# ------------------------------------------------------------------ helpers
def col(rgb, a=1.0):
    return skia.Color(int(rgb[0]), int(rgb[1]), int(rgb[2]), int(255 * clamp(a)))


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
    cx = x0
    for i, ch in enumerate(text):
        c.drawString(ch, cx, y, f, p)
        cx += widths[i] + gap
    return total


def pulse_k(pulses, t, dur=0.6, amp=0.06):
    k = 1.0
    for tp in pulses:
        if tp <= t < tp + dur:
            k *= 1 + amp * math.sin(math.pi * (t - tp) / dur)
    return k


def qmarks(text):
    return "".join("?" if ch.isdigit() else ch for ch in text)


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
    side = int(min(full, max(256, full * res.scale / 0.28)))
    return load_img(res, f"{name}_{side}", res.prep / f"{name}.png", side)


def tile_rect(c, img, rect, tw_, ox=0.0, oy=0.0, p=None):
    """Cover rect with copies of img, each tw_ world px wide (height by the image's aspect). drawImageRect tiles:
    an image shader is ~100x slower in this skia build (lesson from film 116)."""
    th_ = tw_ * img.height() / img.width()
    x0 = math.floor((rect.left() - ox) / tw_) * tw_ + ox
    y0 = math.floor((rect.top() - oy) / th_) * th_ + oy
    y = y0
    while y < rect.bottom():
        x = x0
        while x < rect.right():
            c.drawImageRect(img, skia.Rect.MakeXYWH(x, y, tw_ + 0.5, th_ + 0.5), SAMPLING, p)
            x += tw_
        y += th_


def moved(p, dx, dy):
    q = skia.Path(p)
    q.offset(dx, dy)
    return q


def alpha_mask_paint(lo, hi):
    """DstIn paint that turns a texture's alpha a into a mask lo..hi (keeps a speckle)."""
    p = skia.Paint()
    p.setColorFilter(skia.ColorFilters.Matrix([0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1,
                                                0, 0, 0, hi - lo, lo]))
    p.setBlendMode(skia.BlendMode.kDstIn)
    return p


def wipe_mask(c, box, x_front, edge):
    """DstIn: keep what is left of x_front (soft edge `edge` px)."""
    g = skia.GradientShader.MakeLinear([skia.Point(x_front - edge, 0), skia.Point(x_front, 0)],
                                       [skia.Color(0, 0, 0, 255), skia.Color(0, 0, 0, 0)])
    mp = skia.Paint()
    mp.setShader(g)
    mp.setBlendMode(skia.BlendMode.kDstIn)
    c.drawRect(box, mp)


def hand_path(pts, seed, wob=6.0, closed=False):
    """A slightly wobbly hand-drawn polyline through pts (quad curves through jittered midpoints)."""
    rng = np.random.default_rng(seed)
    q = [(x + rng.uniform(-wob, wob), y + rng.uniform(-wob, wob)) for x, y in pts]
    p = skia.Path()
    p.moveTo(*q[0])
    for i in range(1, len(q)):
        (ax, ay), (bx, by) = q[i - 1], q[i]
        mx, my = (ax + bx) / 2 + rng.uniform(-wob, wob), (ay + by) / 2 + rng.uniform(-wob, wob)
        p.quadTo(mx, my, bx, by)
    if closed:
        p.close()
    return p


# ------------------------------------------------------------------ the board and the frame furniture
class WallBoard(Board):
    """The drywall: make_board.py's 2048 px tile drawn TILE (7200) world px wide."""

    def __init__(self):
        super().__init__("wall.png", tile=BOARD.TILE)

    def draw(self, c, res, t):
        tile_image(c, tex(res, "wall", 2048), res.view, self.tile, clip=False)


class Band(Item):
    """Keeps a band of the frame clean: the plain wall redrawn over the top (top=True: 0..y) or the bottom (y..1) of
    the frame, with a soft edge `soft` (fractions of the height)."""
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
        tile_image(c, tex(res, "wall", 2048), res.view, self.board.tile, clip=False)
        c.resetMatrix()
        g = skia.GradientShader.MakeLinear([skia.Point(*g0), skia.Point(*g1)], cols)
        mp = skia.Paint(); mp.setShader(g); mp.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(band, mp)
        c.restore(); c.restore()


class Disclaimer(Item):
    """The example / dated-rate / not-advice line, fixed to the frame just above the caption band, all film long."""
    z = 97

    def __init__(self, text, frac_y=0.687, size_frac=0.0175):
        super().__init__(-5.0, None, None, False)
        self.text, self.fy, self.fs = text, frac_y, size_frac

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, H = size.width(), size.height()
        c.save(); c.resetMatrix()
        fs = min(H * self.fs, fit(res, self.text, 0.76 * W, "pencil", 0.02))
        x, y = 0.46 * W, H * self.fy
        dtext(c, res, self.text, x, y, fs, "pencil", paint((250, 248, 242), 0.85, blur=fs * 0.22), 0.02, "center")
        dtext(c, res, self.text, x, y, fs, "pencil", paint((52, 52, 60), 0.95), 0.02, "center")
        c.restore()


# ------------------------------------------------------------------ lettering: stencil spray, pencil, marker
class Letters(Item):
    """Lettering on the wall. style "spray": sprayed through a stencil, the pass sweeps left to right over dur with
    a soft overspray halo, droplet grain stays; "pencil": carpenter's pencil, written left to right, graphite grain.
    q_from: pencil question marks for the digits from q_from until t_in (never a wrong number). y is the baseline."""
    z = 60

    def __init__(self, text, x, y, size, t_in=-5.0, style="spray", rgb=None, font=None, align="left", track=None,
                 max_w=None, dur=None, t_out=None, q_from=None, pulses=(), sound="auto", gain=None, alpha=1.0, z=None):
        super().__init__(t_in if q_from is None else q_from, t_out, z, True)
        self.text, self.x, self.y, self.size, self.style, self.align = text, x, y, size, style, align
        self.rgb = rgb or (INK if style == "spray" else GRAPH)
        self.font = font or ("sten" if style == "spray" else "pencil")
        self.track = (0.02 if style == "spray" else 0.01) if track is None else track
        self.max_w, self.q_from, self.pulses, self.alpha, self.t_land = max_w, q_from, tuple(pulses), alpha, t_in
        self.dur = dur if dur is not None else (0.3 if style == "spray" else min(0.9, 0.035 * len(text) + 0.15))
        self.sound = ("slide" if style == "spray" else "pencil") if sound == "auto" else sound
        self.gain = gain if gain is not None else (0.10 if style == "spray" else 0.16)

    def cues(self):
        if self.t_land > 0 and self.sound:
            kw = {"dur": round(self.dur, 2)} if self.sound == "pencil" else {}
            return [(self.sound, self.t_land, self.gain, kw)]
        return []

    def _size(self, res, text=None):
        text = text or self.text
        if self.max_w:
            return min(self.size, self.max_w / max(1e-6, tw(res, text, 1000, self.font, self.track)) * 1000)
        return self.size

    def width(self, res):
        return tw(res, self.text, self._size(res), self.font, self.track)

    def left(self, res):
        w = self.width(res)
        return self.x - w / 2 if self.align == "center" else self.x - w if self.align == "right" else self.x

    def right(self, res):
        return self.left(res) + self.width(res)

    def cap(self, res):
        return cap_h(res, self.font, self._size(res))

    def bounds(self, res):
        s = self._size(res)
        w = self.width(res)
        x0 = self.left(res)
        return skia.Rect.MakeLTRB(x0 - 300, self.y - s * 1.3 - 300, x0 + w + 300, self.y + s * 0.4 + 300)

    def draw(self, c, res, t):
        a = self.alpha * self.fade(t)
        if a <= 0:
            return
        text, size, f, tr = self.text, self._size(res), self.font, self.track
        placeholder = self.q_from is not None and t < self.t_land
        if placeholder:
            text = qmarks(text)
            a *= (ramp(t, self.q_from, 0.25) if self.q_from > 0 else 1.0)
        elif self.t_land > 0 and t < self.t_land:
            return
        u = 1.0 if (placeholder or self.t_land <= 0) else ramp(t, self.t_land, self.dur)
        w = tw(res, text, size, f, tr)
        x0 = self.x - w / 2 if self.align == "center" else self.x - w if self.align == "right" else self.x
        ch = cap_h(res, f, size)
        box = skia.Rect.MakeLTRB(x0 - size * 0.4, self.y - ch * 1.35 - size * 0.3, x0 + w + size * 0.4, self.y + size * 0.4)
        k = pulse_k(self.pulses, t)
        c.save()
        if k != 1.0:
            cx_, cy_ = x0 + w / 2, self.y - ch * 0.5
            c.translate(cx_, cy_); c.scale(k, k); c.translate(-cx_, -cy_)
        c.saveLayer(box, None)
        if placeholder:
            # pencil question marks, faint: the number is not on the wall yet
            dtext(c, res, text, x0, self.y, size, f, paint(GRAPH, 0.30 * a), tr)
            c.restore(); c.restore()
            return
        if self.style == "spray":
            dtext(c, res, text, x0, self.y, size, f, paint(self.rgb, 0.20 * a, blur=size * 0.035), tr)   # overspray
            dtext(c, res, text, x0, self.y, size, f, paint(self.rgb, 0.95 * a), tr)
            img = tex(res, "speck", 512)
            c.save(); c.clipRect(box); tile_rect(c, img, box, SPECK_TILE, 211, 97, p=alpha_mask_paint(0.80, 1.0)); c.restore()
            if u < 1:
                e = ease_in_out(u)
                wipe_mask(c, box, x0 - size * 0.3 + (w + size * 0.6) * e, size * 0.45)
        else:
            dtext(c, res, text, x0, self.y, size, f, paint(self.rgb, 0.93 * a), tr)
            img = tex(res, "grain", 512)
            c.save(); c.clipRect(box); tile_rect(c, img, box, GRAIN_TILE, 53, 311, p=alpha_mask_paint(0.62, 1.0)); c.restore()
            if u < 1:
                wipe_mask(c, box, x0 - size * 0.1 + (w + size * 0.2) * u, size * 0.15)
        c.restore()
        c.restore()


class Stroke(Item):
    """A hand-drawn line on the wall (pencil, marker or spray): arrows, brackets, boxes, ticks, strike-throughs,
    dashed outlines. Draws on over dur from t_in."""
    z = 64

    def __init__(self, pts, t_in=-5.0, dur=0.3, rgb=GRAPH, width=14.0, seed=1, wob=5.0, arrow=None, closed=False,
                 dash=None, t_out=None, alpha=0.9, sound="pencil", gain=0.12, z=None, cap_round=True):
        super().__init__(t_in, t_out, z, True)
        self.path = hand_path(pts, seed, wob, closed)
        self.pts, self.dur, self.rgb, self.width, self.arrow, self.dash = pts, dur, rgb, width, arrow, dash
        self.alpha, self.sound, self.gain, self.cap_round = alpha, sound, gain, cap_round

    def cues(self):
        if self.t_in > 0 and self.sound:
            kw = {"dur": round(max(0.2, self.dur), 2)} if self.sound == "pencil" else {}
            return [(self.sound, self.t_in, self.gain, kw)]
        return []

    def bounds(self, res):
        r = self.path.computeTightBounds()
        return r.makeOutset(200, 200)

    def draw(self, c, res, t):
        a = self.alpha * self.fade(t)
        if a <= 0:
            return
        u = 1.0 if self.t_in <= 0 else ramp(t, self.t_in, self.dur)
        if u <= 0:
            return
        p = paint(self.rgb, a, stroke=self.width)
        p.setStrokeCap(skia.Paint.kRound_Cap if self.cap_round else skia.Paint.kButt_Cap)
        p.setStrokeJoin(skia.Paint.kRound_Join)
        if self.dash:
            p.setPathEffect(skia.DashPathEffect.Make(list(self.dash), 0))
        c.drawPath(partial_path(self.path, u), p)
        if self.arrow and u > 0.92:
            (ax, ay), (bx, by) = self.pts[-2], self.pts[-1]
            ang = math.atan2(by - ay, bx - ax)
            L = self.arrow
            ah = skia.Path()
            ah.moveTo(bx + L * math.cos(ang + 2.6), by + L * math.sin(ang + 2.6))
            ah.lineTo(bx, by)
            ah.lineTo(bx + L * math.cos(ang - 2.6), by + L * math.sin(ang - 2.6))
            p2 = paint(self.rgb, a * ramp(u, 0.92, 0.08), stroke=self.width)
            p2.setStrokeCap(skia.Paint.kRound_Cap); p2.setStrokeJoin(skia.Paint.kRound_Join)
            c.drawPath(ah, p2)


# ------------------------------------------------------------------ painter's tape
def torn_edge(x, y0, y1, seed, amp=14.0, n=9):
    """Points down a torn end of tape (x jagged by +-amp)."""
    rng = np.random.default_rng(seed)
    ys = np.linspace(y0, y1, n)
    return [(x + rng.uniform(-amp, amp) * (0.4 if k in (0, n - 1) else 1.0), y) for k, y in enumerate(ys)]


def strip_path(x0, x1, y, h, seed_l, seed_r, amp=14.0):
    p = skia.Path()
    right = torn_edge(x1, y, y + h, seed_r, amp)
    left = torn_edge(x0, y, y + h, seed_l, amp)[::-1]
    p.moveTo(left[-1][0], y)
    for pt in right:
        p.lineTo(*pt)
    for pt in left:
        p.lineTo(*pt)
    p.close()
    return p


def draw_tape(c, res, path, rgb, a, lift=0.0, crepe_tile=640.0, ox=0.0):
    """A piece of crepe tape: soft shadow (more when lifted), the colour, crinkles, a sheen."""
    c.drawPath(moved(path, 5 + 14 * lift, 8 + 22 * lift), paint((40, 36, 30), (0.22 + 0.18 * lift) * a, blur=7 + 14 * lift))
    c.drawPath(path, paint(rgb, 0.97 * a))
    b = path.computeTightBounds()
    c.save()
    c.clipPath(path, skia.ClipOp.kIntersect, True)
    pp = skia.Paint(); pp.setAlphaf(0.55 * a)
    tile_rect(c, tex(res, "crepe", 512), b, crepe_tile, ox, 0, p=pp)
    g = skia.GradientShader.MakeLinear([skia.Point(0, b.top()), skia.Point(0, b.bottom())],
                                       [skia.Color(255, 255, 255, int(40 * a)), skia.Color(255, 255, 255, 0),
                                        skia.Color(0, 0, 0, int(30 * a))], [0.0, 0.45, 1.0])
    gp = skia.Paint(); gp.setShader(g)
    c.drawRect(b, gp)
    c.restore()
    c.drawPath(path, paint(tuple(int(v * 0.8) for v in rgb), 0.35 * a, stroke=2.5))


class Strip(Item):
    """A strip of tape torn off the roll, pressed onto the wall left to right from t_in (dur). label: marker writing
    on it [(text, size)], drawn left-aligned. tear=(frac, t): at t it is torn at frac of its length; the right piece
    peels off (lifts and turns) and drops by fall=(dx, dy, rot) to rest lower on the wall."""
    z = 50

    def __init__(self, x0, y, length, h, rgb, t_in=-5.0, dur=0.35, label=None, label_rgb=MARKER, rot=0.0,
                 tear=None, fall=(0.0, 900.0, 9.0), seed=1, sound="slide", gain=0.18, t_out=None, z=None):
        super().__init__(t_in, t_out, z, True)
        self.x0, self.y, self.L, self.h, self.rgb, self.dur, self.label = x0, y, length, h, rgb, dur, label
        self.label_rgb, self.rot, self.tear, self.fall, self.seed, self.sound, self.gain = label_rgb, rot, tear, fall, seed, sound, gain

    def cues(self):
        out = []
        if self.t_in > 0 and self.sound:
            out.append((self.sound, self.t_in, self.gain, {}))
        if self.tear:
            out.append(("snip", self.tear[1], 0.35, {}))
            out.append(("slide", self.tear[1] + 0.05, 0.22, {}))
        return out

    def x_tear(self):
        return self.x0 + self.L * self.tear[0]

    def bounds(self, res):
        r = skia.Rect.MakeLTRB(self.x0 - 200, self.y - 300, self.x0 + self.L + 300, self.y + self.h + 300)
        if self.tear:
            r.join(skia.Rect.MakeLTRB(self.x_tear() - 300 + self.fall[0], self.y + self.fall[1] - 600,
                                      self.x0 + self.L + 600 + self.fall[0], self.y + self.fall[1] + self.h + 600))
        return r

    def piece_xform(self, t):
        """(dx, dy, rot, lift) of the torn-off piece at time t."""
        if not self.tear or t < self.tear[1]:
            return 0.0, 0.0, 0.0, 0.0
        u1 = ramp(t, self.tear[1], 0.3)          # peel
        u2 = ramp(t, self.tear[1] + 0.25, 0.75)  # drop
        e = ease_in_out(u2)
        dx, dy, rl = self.fall
        rot = -7.0 * ease_out_cubic(u1) * (1 - e) + rl * e
        lift = ease_out_cubic(u1) * (1 - e) + 0.15 * math.sin(math.pi * e)
        return dx * e, dy * e - 40 * ease_out_cubic(u1) * (1 - e), rot, lift

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        u = 1.0 if self.t_in <= 0 else ramp(t, self.t_in, self.dur)
        if u <= 0:
            return
        x1 = self.x0 + self.L
        c.save()
        cy_ = self.y + self.h / 2
        c.translate(self.x0, cy_); c.rotate(self.rot); c.translate(-self.x0, -cy_)
        if u < 1:
            c.save()
            c.clipRect(skia.Rect.MakeLTRB(self.x0 - 100, self.y - 200, self.x0 + self.L * ease_out_cubic(u) + 10, self.y + self.h + 200))
        torn = self.tear and t >= self.tear[1]
        if not torn:
            draw_tape(c, res, strip_path(self.x0, x1, self.y, self.h, self.seed, self.seed + 1), self.rgb, a)
            self._label(c, res, a)
        else:
            xt = self.x_tear()
            draw_tape(c, res, strip_path(self.x0, xt, self.y, self.h, self.seed, self.seed + 7), self.rgb, a)
            self._label(c, res, a, clip_x=xt)
            dx, dy, rot, lift = self.piece_xform(t)
            c.save()
            c.translate(dx, dy)
            c.translate(xt, self.y); c.rotate(rot); c.translate(-xt, -self.y)
            draw_tape(c, res, strip_path(xt, x1, self.y, self.h, self.seed + 7, self.seed + 1), self.rgb, a, lift=lift, ox=0)
            c.restore()
        if u < 1:
            c.restore()
        c.restore()

    def _label(self, c, res, a, clip_x=None):
        if not self.label:
            return
        lines = self.label if isinstance(self.label, list) else [self.label]
        caps = [cap_h(res, "mark", z) for _, z in lines]
        gap = 0.45 * lines[0][1]
        tot = sum(caps) + gap * (len(lines) - 1)
        if clip_x is not None:
            c.save(); c.clipRect(skia.Rect.MakeLTRB(self.x0 - 50, self.y - 100, clip_x, self.y + self.h + 100))
        y = self.y + self.h / 2 - tot / 2
        for (text, size), chh in zip(lines, caps):
            y += chh
            dtext(c, res, text, self.x0 + 0.55 * lines[0][1], y, size, "mark", paint(self.label_rgb, 0.9 * a), 0.02)
            y += gap
        if clip_x is not None:
            c.restore()


class TapedPhoto(Item):
    """A photo print taped to the wall by two pieces of painter's tape at its top corners."""
    z = 45

    def __init__(self, key, x, y, w, aspect, t_in=-5.0, rot=0.0, border=0.035, t_out=None):
        super().__init__(t_in, t_out, None, True)
        self.key, self.x, self.y, self.w, self.h, self.rot, self.border = key, x, y, w, w / aspect, rot, border

    def cues(self):
        return [("slide", self.t_in, 0.15, {})] if self.t_in > 0 else []

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 400, self.y - 400, self.w + 800, self.h + 800)

    def draw(self, c, res, t):
        a = self.fade(t)
        s = 1.0
        if self.t_in > 0:
            u = ramp(t, self.t_in, 0.25)
            if u <= 0:
                return
            a *= min(1.0, u * 2.5)
            s = 1.04 - 0.04 * ease_out_cubic(u)
        b = self.border * self.w
        r = skia.Rect.MakeXYWH(self.x, self.y, self.w, self.h)
        cx_, cy_ = r.centerX(), r.centerY()
        c.save()
        c.translate(cx_, cy_); c.rotate(self.rot); c.scale(s, s); c.translate(-cx_, -cy_)
        c.drawRect(r.makeOffset(14, 22), paint((40, 36, 30), 0.30 * a, blur=22))
        c.drawRect(r, paint((246, 244, 238), a))
        img = res.image(self.key)
        inner = skia.Rect.MakeLTRB(r.left() + b, r.top() + b, r.right() - b, r.bottom() - b * 1.0)
        ip = skia.Paint(AntiAlias=True); ip.setAlphaf(a)
        c.drawImageRect(img, inner, SAMPLING, ip)
        c.drawRect(r, paint((190, 186, 178), 0.6 * a, stroke=2))
        for sx, ang in ((r.left(), -38.0), (r.right(), 38.0)):
            tl, th_ = 0.26 * self.w, 0.075 * self.w
            c.save()
            c.translate(sx, r.top()); c.rotate(ang)
            draw_tape(c, res, strip_path(-tl / 2, tl / 2, -th_ / 2, th_, 5 + int(sx) % 7, 9 + int(sx) % 5, 7.0), BLUE_T, a, crepe_tile=420.0)
            c.restore()
        c.restore()


# ------------------------------------------------------------------ the tape measure
class TapeMeasure(Item):
    """A steel tape measure hooked over a screw at the top and hanging down the wall: yellow blade with inch ticks,
    small inch numbers and a red block at every foot (1F, 2F ...), its case at the end. Between t_ret and
    t_ret + dur_ret the case reels up the blade from ft_full to ft_end (a short bounce at the stop)."""
    z = 40

    def __init__(self, x, y0, px_ft, w, ft_full, ft_end, t_ret, dur_ret=0.85):
        super().__init__(-5.0, None, None, True)
        self.x, self.y0, self.px, self.w, self.ft_full, self.ft_end, self.t_ret, self.dur_ret = x, y0, px_ft, w, ft_full, ft_end, t_ret, dur_ret

    def cues(self):
        return [("ticks", self.t_ret, 0.35, {}), ("slide", self.t_ret, 0.3, {}),
                ("click", self.t_ret + self.dur_ret, 0.5, {})]

    def end_ft(self, t):
        u = ramp(t, self.t_ret, self.dur_ret)
        e = ease_in_out(u)
        bounce = 0.0
        if t > self.t_ret + self.dur_ret:
            v = t - self.t_ret - self.dur_ret
            bounce = 0.09 * math.exp(-v * 7) * math.sin(v * 22)
        return self.ft_full + (self.ft_end - self.ft_full) * e + bounce

    def case_top(self, t):
        return self.y0 + self.px * self.end_ft(t)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - CASE_W, self.y0 - 400, self.x + CASE_W, self.y0 + self.px * self.ft_full + CASE_H + 300)

    def draw(self, c, res, t):
        x, w = self.x, self.w
        ye = self.case_top(t)
        v = res.view
        ya, yb = max(self.y0, v.top() - 60), min(ye, v.bottom() + 60)
        if yb > ya:
            c.drawRect(skia.Rect.MakeLTRB(x - w / 2 + 14, ya + 10, x + w / 2 + 20, yb + 10), paint((40, 34, 24), 0.30, blur=10))
            g = skia.GradientShader.MakeLinear([skia.Point(x - w / 2, 0), skia.Point(x + w / 2, 0)],
                                               [col((214, 166, 18)), col((250, 214, 70)), col(YEL), col((236, 186, 24)), col((198, 150, 14))],
                                               [0.0, 0.22, 0.45, 0.8, 1.0])
            bp = skia.Paint(AntiAlias=True); bp.setShader(g)
            c.drawRect(skia.Rect.MakeLTRB(x - w / 2, ya, x + w / 2, yb), bp)
            ink = paint((22, 20, 18), 0.92, stroke=3.2)
            ink.setStrokeCap(skia.Paint.kButt_Cap)
            red = (198, 30, 30)
            i0 = max(0, int((ya - self.y0) / PIN) - 1)
            i1 = int((yb - self.y0) / PIN) + 2
            fsmall = 22.0
            for i in range(i0, i1):
                for frac, L in ((0.0, None), (0.5, 0.20), (0.25, 0.11), (0.75, 0.11)):
                    y = self.y0 + (i + frac) * PIN
                    if y < self.y0 + 1 or y > ye - 1:
                        continue
                    if L is None:
                        L = 0.30 if i % 12 else 1.0
                    if L >= 1.0:
                        c.drawLine(x - w / 2, y, x + w / 2, y, paint((22, 20, 18), 0.92, stroke=4.0))
                    else:
                        c.drawLine(x - w / 2, y, x - w / 2 + L * w, y, ink)
                        c.drawLine(x + w / 2 - L * w, y, x + w / 2, y, ink)
                if i % 12 and self.y0 + i * PIN < ye - 4:
                    yy = self.y0 + i * PIN
                    dtext(c, res, str(i % 12), x - w * 0.02, yy + cap_h(res, "tapen", fsmall) / 2, fsmall, "tapen",
                          paint((22, 20, 18), 0.9), 0.0, "right")
            for ft in range(max(1, int((ya - self.y0) / self.px)), int((yb - self.y0) / self.px) + 1):
                y = self.y0 + ft * self.px
                if y > ye - 30:
                    continue
                bh = 0.55 * w
                rr = skia.Rect.MakeLTRB(x + w * 0.04, y + 8, x + w * 0.40, y + 8 + bh)
                c.drawRect(rr, paint(red, 0.95))
                s = 0.36 * w
                dtext(c, res, f"{ft}F", rr.centerX(), rr.centerY() + cap_h(res, "tapen", s) / 2, s, "tapen",
                      paint((255, 246, 236), 0.97), 0.0, "center")
        if v.top() < self.y0 + 400:
            self.draw_hook(c, res)
        if ye - 200 < v.bottom() and ye + CASE_H + 200 > v.top():
            self.draw_case(c, res, x, ye)

    def draw_hook(self, c, res):
        x, w, y0 = self.x, self.w, self.y0
        sx, sy = x, y0 - 95
        # the screw it hangs on
        c.drawCircle(sx + 8, sy + 10, 46, paint((40, 34, 24), 0.35, blur=8))
        g = skia.GradientShader.MakeRadial(skia.Point(sx - 14, sy - 14), 60, [col((236, 236, 240)), col((120, 122, 128))])
        sp = skia.Paint(AntiAlias=True); sp.setShader(g)
        c.drawCircle(sx, sy, 42, sp)
        cp = paint((60, 60, 66), 0.9, stroke=7)
        c.drawLine(sx - 22, sy, sx + 22, sy, cp); c.drawLine(sx, sy - 22, sx, sy + 22, cp)
        # the steel end hook riveted to the blade, its lip over the screw
        hk = skia.Rect.MakeLTRB(x - w / 2 - 14, y0 - 150, x + w / 2 + 14, y0 + 70)
        c.drawRect(hk.makeOffset(12, 14), paint((40, 34, 24), 0.35, blur=10))
        g2 = skia.GradientShader.MakeLinear([skia.Point(hk.left(), 0), skia.Point(hk.right(), 0)],
                                            [col((120, 122, 128)), col((214, 216, 222)), col((150, 152, 158)), col((96, 98, 104))],
                                            [0.0, 0.35, 0.7, 1.0])
        hp = skia.Paint(AntiAlias=True); hp.setShader(g2)
        c.drawRoundRect(hk, 14, 14, hp)
        slot = skia.Rect.MakeLTRB(x - 70, y0 - 135, x + 70, y0 - 55)
        c.drawRoundRect(slot, 30, 30, paint((34, 32, 30), 0.92))
        g3 = skia.GradientShader.MakeRadial(skia.Point(sx - 12, sy - 14), 42, [col((236, 236, 240)), col((120, 122, 128))])
        sp3 = skia.Paint(AntiAlias=True); sp3.setShader(g3)
        c.drawCircle(sx, sy, 30, sp3)
        for rx in (x - w * 0.28, x + w * 0.28):
            c.drawCircle(rx, y0 + 25, 17, paint((70, 72, 78), 0.95))
            c.drawCircle(rx - 4, y0 + 21, 7, paint((230, 230, 236), 0.8))

    def draw_case(self, c, res, cx, top):
        cw, ch_ = CASE_W, CASE_H
        body = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(cx - cw / 2, top, cw, ch_), 0.2 * cw, 0.2 * cw)
        shadow = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(cx - cw / 2 + 22, top + 30, cw, ch_), 0.2 * cw, 0.2 * cw)
        c.drawRRect(shadow, paint((36, 30, 22), 0.40, blur=26))
        g = skia.GradientShader.MakeLinear([skia.Point(0, top), skia.Point(0, top + ch_)], [col((70, 72, 76)), col((30, 31, 34))])
        p = skia.Paint(AntiAlias=True); p.setShader(g)
        c.drawRRect(body, p)
        # yellow face inset and the rubber grip ribs at the sides
        inset = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(cx - cw * 0.36, top + ch_ * 0.12, cw * 0.72, ch_ * 0.76), 0.15 * cw, 0.15 * cw)
        g2 = skia.GradientShader.MakeLinear([skia.Point(0, top), skia.Point(0, top + ch_)], [col((250, 210, 60)), col((214, 160, 16))])
        p2 = skia.Paint(AntiAlias=True); p2.setShader(g2)
        c.drawRRect(inset, p2)
        for k in range(9):
            yy = top + ch_ * (0.2 + 0.07 * k)
            for xx in (cx - cw * 0.45, cx + cw * 0.40):
                c.drawLine(xx, yy, xx + cw * 0.05, yy, paint((16, 16, 18), 0.7, stroke=8))
        # steel badge with the length
        r = cw * 0.25
        g3 = skia.GradientShader.MakeRadial(skia.Point(cx - r * 0.3, top + ch_ * 0.5 - r * 0.3), r * 1.4,
                                            [col((240, 240, 244)), col((150, 152, 158)), col((100, 102, 108))])
        p3 = skia.Paint(AntiAlias=True); p3.setShader(g3)
        c.drawCircle(cx, top + ch_ * 0.52, r, p3)
        c.drawCircle(cx, top + ch_ * 0.52, r, paint((60, 60, 66), 0.8, stroke=6))
        s = r * 0.62
        dtext(c, res, f"{int(self.ft_full)} FT", cx, top + ch_ * 0.52 + cap_h(res, "tapen", s) / 2, s, "tapen",
              paint((26, 26, 30), 0.92), 0.02, "center")
        # blade slot and the red lock
        c.drawRoundRect(skia.Rect.MakeLTRB(cx - self.w / 2 - 22, top - 10, cx + self.w / 2 + 22, top + 34), 12, 12, paint((18, 18, 20), 0.95))
        c.drawRoundRect(skia.Rect.MakeLTRB(cx + cw * 0.22, top - 26, cx + cw * 0.38, top + 30), 16, 16, paint((200, 34, 30), 0.97))


# ------------------------------------------------------------------ the film
def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    BOARD.make()
    look = dict(board="wall.png", bg=BG, grade=(1.03, 1.0, 0.955), grain=0.014, glow=0.03, vignette=0.5, curve=0.12,
                dim=DIM)
    film = Film(dur, fps=30, look=look)
    wb = WallBoard()
    film.items[film.items.index(film.board)] = wb
    film.board = wb
    kit.use_look("paper")
    film.fade_in, film.fade_out = 0.0, 0.0                         # the last frame IS the first frame
    film.room_tone = [[0, dur]]
    add, cue = film.add, film.cue
    res = doc.res()
    film._frames = []
    geo = {}

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.3, zmax=1.0, radius=None, anchor="center"):
        """Camera key that frames the world box x0..x1, y0..y1 between LEFT_F..RIGHT_F and TOP_F..BOT_F of the frame
        (zoom capped at zmax, times k: k > 1 pushes in on the box's centre)."""
        zw, zh = (RIGHT_F - LEFT_F) * FW / (x1 - x0), (BOT_F - TOP_F) * FH / (y1 - y0)
        z = min(zmax, zw, zh) * k
        film._frames.append((round(t, 2), round(zw, 3), round(zh, 3)))
        cx = (x0 + x1) / 2 + (0.5 - (LEFT_F + RIGHT_F) / 2) * FW / z
        cy = (y0 + y1) / 2 + (0.5 - (TOP_F + BOT_F) / 2) * FH / z
        if anchor == "top":
            cy = y0 + (0.5 - TOP_F) * FH / z
        film.cam(t, cx, cy, z, rot)
        lx, ly = light or ((x0 + x1) / 2, (y0 + y1) / 2)
        film.focus(t, lx, ly, radius or 0.55 * FH / z, strength)
        return z

    def ch(font, size):
        return cap_h(res, font, size)

    def spray(text, x, y, size, t=-5.0, **k):
        return add(Letters(text, x, y, size, t, style="spray", **k))

    def pencil(text, x, y, size, t=-5.0, **k):
        return add(Letters(text, x, y, size, t, style="pencil", **k))

    def stroke(pts, t=-5.0, **k):
        return add(Stroke(pts, t, **k))

    def strike(lt, t, rgb=GRAPH, width=16, seed=3):
        """A pencil line through a Letters item at time t."""
        x0, x1 = lt.left(res) - 30, lt.right(res) + 30
        y = lt.y - lt.cap(res) * 0.45
        return stroke([(x0, y + 10), ((x0 + x1) / 2, y - 4), (x1, y - 12)], t, dur=0.22, rgb=rgb, width=width, seed=seed, wob=3)

    # ============================================================ the tape (left column spine)
    t_paid = W(8, "Paid") - 0.05
    tape = add(TapeMeasure(XT, Y0, PX, BWT, F.FT_FULL, F.FT_PAYOFF, t_paid + 0.1, dur_ret=0.85))

    # ============================================================ A  HOOK (frame 0): line 1, and the loop
    t1_hund = W(1, "hundred") - 0.1
    A0 = 0.0
    s_h = fit(res, "ONE EXTRA", CWL, "sten", 0.02, cap=900)
    y_h = A0 + 230
    for txt in ("ONE EXTRA", "PAYMENT", "A YEAR"):
        y_h += ch("sten", s_h)
        spray(txt, LX0, y_h, s_h)
        y_h += 0.2 * s_h
    s_p = fit(res, F.SAVED_TXT, CWL, "sten", 0.02, cap=1100)
    y_p = y_h + 230 + ch("sten", s_p)
    spray(F.SAVED_TXT, LX0, y_p, s_p, rgb=GREEN, pulses=(t1_hund,))
    s_k1 = 400
    y_k1 = y_p + 200 + ch("pencil", s_k1)
    pencil("INTEREST SAVED?", LX0, y_k1, s_k1)
    kicks = [f"ON A {F.LOAN_TXT}, {F.YEARS_TXT.split()[0]}-YEAR", f"MORTGAGE AT {F.RATE_TXT}"]
    s_k2 = min(fit(res, kk, CWL, "pencil", 0.01, cap=300) for kk in kicks)
    y_k2 = y_k1 + 40
    for kk in kicks:
        y_k2 += 0.3 * s_k2 + ch("pencil", s_k2)
        pencil(kk, LX0, y_k2, s_k2)
    A1 = y_k2 + 200
    boxA = (XT - BWT / 2 - 130, A0 - 60, LX1 + 60, A1 + 40)
    geo["A"] = (A0, A1)

    def a_key(t, k=1.0, rot=-0.3, strength=0.26):
        return frame(t, *boxA, rot=rot, k=k, strength=strength, light=(XL - 300, (A0 + A1) / 2))

    zA = a_key(0.0)
    a_key(t1_hund + 0.15, k=1.025, rot=-0.2)
    a_key(E(1) + 0.02, k=1.04, rot=-0.12, strength=0.28)

    # ============================================================ B  THE LOAN (line 2)
    t2 = L(2)
    t_four2, t_thirty2 = W(2, "four") - 0.05, W(2, "thirty") - 0.05
    # B starts below what A's frame shows down to the caption band (65.5 %): the loop's last frame = frame 0
    zA_ = min(1.0, (RIGHT_F - LEFT_F) * FW / (boxA[2] - boxA[0]), (BOT_F - TOP_F) * FH / (boxA[3] - boxA[1]))
    a_bottom = (boxA[1] + boxA[3]) / 2 + (0.5 - (TOP_F + BOT_F) / 2) * FH / zA_ + (0.66 - 0.5) * FH / zA_
    B0 = max(A1 + 650, a_bottom + 200)
    ph_w = 1560.0
    ph_asp = 758 / 614
    ph_h = ph_w / ph_asp
    add(TapedPhoto("P01", LX1 - ph_w, B0 + 120, ph_w, ph_asp, t2 - 0.25, rot=1.2))
    # the key, between the tape and the photo, with arrows to the tape
    kx = LX0
    keys = [("1 FOOT", "= 1 YEAR"), ("1 INCH", "= 1 PAYMENT")]
    s_key = min(fit(res, txt, LX1 - ph_w - 160 - kx, "pencil", 0.01, cap=280) for grp in keys for txt in grp)
    y_kk = B0 + 260 + ch("pencil", s_key)
    yk = y_kk
    for gi, grp in enumerate(keys):
        for li, txt in enumerate(grp):
            pencil(txt, kx, yk, s_key, t2 + 0.2 + 0.35 * gi + 0.12 * li, sound=None if li else "auto")
            if li == 0:
                ay = yk - ch("pencil", s_key) * 0.5
                stroke([(kx - 50, ay), (XT + BWT / 2 + 40, ay + 5)], t2 + 0.25 + 0.35 * gi, dur=0.2, width=12,
                       arrow=46, seed=20 + gi, wob=3, sound=None)
            yk += 0.36 * s_key + ch("pencil", s_key)
        yk += 0.35 * s_key
    s_loan = fit(res, F.LOAN_TXT, CWL, "sten", 0.02, cap=920)
    y_loan = B0 + 120 + ph_h + 330 + ch("sten", s_loan)
    spray(F.LOAN_TXT, LX0, y_loan, s_loan, t_four2, q_from=t2 - 0.2)
    s_bor = 260
    y_bor = y_loan + 160 + ch("pencil", s_bor)
    pencil("BORROWED · 30-YEAR FIXED", LX0, y_bor, s_bor, t_four2 + 0.35)
    B1 = y_bor + 200
    geo["B"] = (B0, B1)
    boxB = (XT - BWT / 2 - 130, B0 - 40, LX1 + 60, B1 + 40)

    # ============================================================ F  THE END OF THE TAPE (lines 2 and 8)
    y30 = yft(F.FT_FULL)
    y_end = yft(F.FT_PAYOFF)
    FX0 = XT + CASE_W / 2 + 150                                    # labels right of the case
    FW_ = LX1 - FX0
    s_30 = fit(res, F.YEARS_TXT, FW_, "sten", 0.02, cap=720)
    y_30 = y30 + 120 + ch("sten", s_30)
    lab30 = spray(F.YEARS_TXT, FX0, y_30, s_30, t_thirty2 + 0.25)
    s_360 = fit(res, F.PAYMENTS_TXT, FW_, "sten", 0.02, cap=520)
    y_360 = y_30 + 0.3 * s_360 + ch("sten", s_360)
    lab360 = spray("= " + F.PAYMENTS_TXT, FX0, y_360, s_360, t_thirty2 + 0.55, max_w=FW_)
    # line 8: the reel, the new end, the old end in pencil
    t8 = L(8)
    t_tw8, t_six8 = W(8, "twenty") - 0.05, W(8, "six") - 0.05
    s_pay = fit(res, F.PAYOFF_TXT, FW_, "sten", 0.02, cap=720)
    y_pay = y_end + 140 + ch("sten", s_pay)
    spray(F.PAYOFF_TXT, FX0, y_pay, s_pay, t_tw8, rgb=GREEN, q_from=t8 + 0.1)
    s_ft = 300
    y_ftl = y_pay + 140 + ch("pencil", s_ft)
    pencil("PAID OFF AT " + F.PAYOFF_FT_TXT, FX0, y_ftl, s_ft, t_tw8 + 0.45)
    # the old end: dashed pencil outline of the case at 30', its labels struck
    t_ghost = t_paid + 0.55
    stroke([(XT - CASE_W / 2, y30), (XT + CASE_W / 2, y30), (XT + CASE_W / 2, y30 + CASE_H), (XT - CASE_W / 2, y30 + CASE_H),
            (XT - CASE_W / 2, y30)], t_ghost, dur=0.5, width=12, dash=(40, 30), seed=31, wob=4, sound=None, alpha=0.75)
    # where the blade used to hang: a dashed pencil outline from the new case down to the old end
    stroke([(XT - BWT / 2, y_end + CASE_H + 40), (XT - BWT / 2, y30), (XT + BWT / 2, y30), (XT + BWT / 2, y_end + CASE_H + 40)],
           t_ghost + 0.2, dur=0.45, width=11, dash=(34, 26), seed=35, wob=3, sound=None, alpha=0.7)
    strike(lab30, t_six8 + 0.3, seed=32)
    strike(lab360, t_six8 + 0.45, seed=33)
    # bracket from the new end to the old end, ≈6 YEARS EARLY
    bx = FX0 - 60
    stroke([(bx - 60, y_end + CASE_H + 60), (bx, y_end + CASE_H + 60), (bx, y30 - 40), (bx - 60, y30 - 40)], t_six8 - 0.2,
           dur=0.35, width=14, seed=34, wob=4, rgb=GREEN, alpha=0.95)
    s_e = fit(res, F.EARLY_TXT, FW_ - 80, "sten", 0.02, cap=560)
    y_e = (y_end + CASE_H + y30) / 2 + ch("sten", s_e) / 2
    spray(F.EARLY_TXT, FX0 + 40, y_e, s_e, t_six8, rgb=GREEN, q_from=t8 + 0.1)
    F0, F1 = y_end - 300, y_360 + 220
    geo["F"] = (F0, F1)
    boxF = (XT - CASE_W / 2 - 80, F0, LX1 + 60, F1)

    # ============================================================ right column: G (top), C, D, E
    # ------------------------------------------------ G  BEFORE YOU PREPAY (lines 10-12)
    t10, t11, t12 = L(10), L(11), L(12)
    t_pen, t_emer, t_debt = W(10, "penalty") - 0.05, W(11, "emergency") - 0.05, W(11, "debt") - 0.05
    t_lend, t_prin = W(12, "lender") - 0.05, W(12, "principal") - 0.05
    G0 = 250.0
    s_g = fit(res, "BEFORE YOU PREPAY", CWR, "sten", 0.02, cap=600)
    y_g = G0 + 150 + ch("sten", s_g)
    spray("BEFORE YOU PREPAY", RX0, y_g, s_g, t10 - 0.15)
    items = [("NO PREPAYMENT PENALTY?", t10 + 0.1, t_pen), ("EMERGENCY FUND: READY", t11 - 0.05, t_emer),
             ("HIGHER-RATE DEBT: CLEARED", t11 + 0.5, t_debt)]
    box_s = 300.0
    s_it = min(fit(res, txt, CWR - box_s - 140, "pencil", 0.01, cap=300) for txt, _, _ in items)
    y_it = y_g + 360
    for k, (txt, t_on, t_tick) in enumerate(items):
        yb_ = y_it + k * (box_s + 190)
        stroke([(RX0, yb_), (RX0 + box_s, yb_), (RX0 + box_s, yb_ + box_s), (RX0, yb_ + box_s), (RX0, yb_)], t_on,
               dur=0.3, width=13, seed=40 + k, wob=4)
        pencil(txt, RX0 + box_s + 120, yb_ + box_s / 2 + ch("pencil", s_it) / 2, s_it, t_on + 0.1, sound=None)
        stroke([(RX0 + 50, yb_ + box_s * 0.5), (RX0 + box_s * 0.42, yb_ + box_s * 0.85), (RX0 + box_s * 1.05, yb_ - box_s * 0.15)],
               t_tick, dur=0.22, width=34, rgb=GREEN, seed=50 + k, wob=3, sound="marker", gain=0.25)
    y_note = y_it + 3 * (box_s + 190) + 80
    note_h = 760.0
    lab_n = ["LENDER: EXTRA", "GOES TO PRINCIPAL"]
    s_note = min(fit(res, ln, CWR - 0.55 * 330 - 460, "mark", 0.02, cap=330) for ln in lab_n)
    add(Strip(RX0, y_note, CWR, note_h, BLUE_T, t_lend, dur=0.4, label=[(ln, s_note) for ln in lab_n], rot=-0.6, seed=61))
    stroke([(RX1 - 330, y_note + note_h * 0.5), (RX1 - 220, y_note + note_h * 0.75), (RX1 - 40, y_note + note_h * 0.2)],
           t_prin, dur=0.22, width=36, rgb=GREEN, seed=62, wob=3, sound="marker", gain=0.25)
    G1 = y_note + note_h + 200
    geo["G"] = (G0, G1)
    boxG = (RX0 - 100, G0 - 60, RX1 + 100, G1)

    # ------------------------------------------------ C  7.28% (line 3), $2,737 A MONTH (line 4)
    t3, t4 = L(3), L(4)
    t_sev, t_late = W(3, "seven") - 0.05, W(3, "US") - 0.1
    t_tw4, t_month = W(4, "twenty") - 0.05, W(4, "month") - 0.05
    C0 = G1 + 650
    s_r = fit(res, F.RATE_TXT, CWR, "sten", 0.02, cap=1250)
    y_r = C0 + 150 + ch("sten", s_r)
    spray(F.RATE_TXT, RX0, y_r, s_r, t_sev, q_from=E(2) + 0.1, pulses=())
    nh = 330.0
    y_n = y_r + 230
    lab_r = "30-YEAR FIXED · US AVERAGE"
    s_lr = fit(res, lab_r, CWR - 0.55 * 230 - 200, "mark", 0.02, cap=230)
    add(Strip(RX0, y_n, CWR, nh, BLUE_T, t_sev + 0.3, dur=0.35, label=(lab_r, s_lr), rot=0.5, seed=71))
    s_src = fit(res, F.RATE_SRC_TXT, CWR, "pencil", 0.01, cap=250)
    y_src = y_n + nh + 170 + ch("pencil", s_src)
    pencil(F.RATE_SRC_TXT, RX0, y_src, s_src, t_late)
    s_wk = 230
    y_wk = y_src + 120 + ch("pencil", s_wk)
    pencil("RATES CHANGE WEEKLY", RX0, y_wk, s_wk, t_late + 0.45, sound=None)
    C_mid = y_wk + 200
    s_m = fit(res, F.PAY_TXT, CWR * 0.62, "sten", 0.02, cap=1000)
    y_m = C_mid + 330 + ch("sten", s_m)
    spray(F.PAY_TXT, RX0, y_m, s_m, t_tw4, q_from=t4 - 0.3)
    s_am = 360
    pencil("A MONTH", RX1, y_m, s_am, t_month, align="right")
    s_pi = fit(res, "PRINCIPAL + INTEREST ONLY (NO TAX, NO INSURANCE)", CWR, "pencil", 0.01, cap=230)
    y_pi = y_m + 170 + ch("pencil", s_pi)
    pencil("PRINCIPAL + INTEREST ONLY (NO TAX, NO INSURANCE)", RX0, y_pi, s_pi, t_month + 0.25, sound=None)
    C1 = y_pi + 200
    geo["C"] = (C0, C1)
    boxCt = (RX0 - 100, C0 - 60, RX1 + 100, C_mid + 60)
    boxCb = (RX0 - 100, C0 - 60, RX1 + 100, C1 + 40)

    # ------------------------------------------------ D  THE STRIPS (lines 5 and 9)
    t5, t9 = L(5), L(9)
    t_five5, t_more5 = W(5, "five") - 0.05, W(5, "More") - 0.05
    t_falls, t_four9, t_one9, t_saved9 = W(9, "falls") - 0.05, W(9, "four") - 0.05, W(9, "one") - 0.05, W(9, "saved") - 0.05
    D0 = C1 + 650
    SL = CWR                                                       # the interest strip: $585,266
    sh = 320.0
    s_lab = 330
    s_val = 560
    # row 1: borrowed
    s_onl = 250
    y_r1 = D0 + 150 + ch("sten", s_val)
    spray(F.LOAN_TXT, RX0, y_r1, s_val, t5 - 0.25)
    y_s1 = y_r1 + 120
    add(Strip(RX0, y_s1, SL * F.FR_LOAN, sh, BLUE_T, t5 - 0.25, dur=0.35, rot=-0.3, seed=81, label=("BORROWED", s_onl)))
    # row 2: interest
    y_r2 = y_s1 + sh + 260 + ch("sten", s_val)
    v585 = spray(F.INT0_TXT, RX0, y_r2, s_val, t_five5, rgb=RED, q_from=t5 + 0.1)
    y_s2 = y_r2 + 120
    s_442 = fit(res, F.INT1_TXT, SL * F.FR_INT1 - 280, "sten", 0.02, cap=560)
    y_442 = y_r2 + 120 + sh + 160 + ch("sten", s_442)
    fall = (40.0, (y_442 - ch("sten", s_442) * 0.8) - (y_r2 + 120), 6.0)
    red = add(Strip(RX0, y_s2, SL, sh, RED_T, t_five5 - 0.2, dur=0.45, rot=0.25, seed=91, tear=(F.FR_INT1, t_falls + 0.05),
                    fall=fall, label=("INTEREST", s_onl)))
    # the overhang: more than the loan
    x_loan = RX0 + SL * F.FR_LOAN
    yb2 = y_s2 + sh + 90
    t_br_out = t9 - 0.3
    stroke([(x_loan + 10, yb2 - 40), (x_loan + 10, yb2 + 40), (RX1 - 10, yb2 + 40), (RX1 - 10, yb2 - 40)], t_more5,
           dur=0.3, width=14, seed=92, wob=3, t_out=t_br_out)
    stroke([(x_loan, y_s1 + sh + 40), (x_loan, y_s2 + sh + 30)], t_more5 - 0.1, dur=0.25, width=10, seed=93, wob=2,
           dash=(26, 22), sound=None, t_out=t_br_out, alpha=0.7)
    s_more = 280
    y_more1 = yb2 + 140 + ch("pencil", s_more)
    pencil("MORE THAN", RX1, y_more1, s_more, t_more5 + 0.15, align="right", t_out=t_br_out)
    pencil("THE LOAN", RX1, y_more1 + 0.35 * s_more + ch("pencil", s_more), s_more, t_more5 + 0.35, align="right",
           t_out=t_br_out, sound=None)
    # line 9: torn at $442,057; the old total struck, the new one sprayed under the kept strip
    strike(v585, t_four9 - 0.15, seed=94)
    spray(F.INT1_TXT, RX0, y_442, s_442, t_four9, rgb=RED, q_from=t_falls + 0.2)
    # the saved row (the torn piece lies to the right of it)
    s_sv = fit(res, F.SAVED_TXT, CWR * 0.66, "sten", 0.02, cap=820)
    y_sv = y_442 + 330 + ch("sten", s_sv)
    v143 = spray(F.SAVED_TXT, RX0, y_sv, s_sv, t_one9, rgb=GREEN, q_from=t_four9 + 0.45)
    s_svl = min(460, fit(res, "SAVED", RX1 - v143.right(res) - 120, "sten", 0.02))
    spray("SAVED", RX1, y_sv, s_svl, t_saved9, rgb=GREEN, align="right")
    s_x = fit(res, f"FOR {F.EXTRA_TXT} OF EXTRA PAYMENTS", CWR, "pencil", 0.01, cap=250)
    y_x = y_sv + 170 + ch("pencil", s_x)
    pencil(f"FOR {F.EXTRA_TXT} OF EXTRA PAYMENTS", RX0, y_x, s_x, t_one9 + 0.7)
    D1 = y_x + 200
    geo["D"] = (D0, D1)
    boxDt = (RX0 - 100, D0 - 60, RX1 + 100, y_more1 + 0.35 * s_more + ch("pencil", s_more) + 120)
    boxD = (RX0 - 100, D0 - 60, RX1 + 100, D1 + 40)

    # ------------------------------------------------ E  13 NOT 12 (line 6), THE EXTRA HITS THE BALANCE (line 7)
    t6, t7 = L(6), L(7)
    t_thir6, t_twel6 = W(6, "thirteen") - 0.05, W(6, "twelve") - 0.05
    t_extra7, t_bal7, t_shr7 = W(7, "extra") - 0.05, W(7, "balance") - 0.05, W(7, "shrinks") - 0.05
    E0 = D1 + 650
    s_e1 = fit(res, "PAYMENTS A YEAR", CWR, "sten", 0.02, cap=480)
    y_e1 = E0 + 150 + ch("sten", s_e1)
    spray("PAYMENTS A YEAR", RX0, y_e1, s_e1, t6 - 0.2)
    # the tally: 12 in pencil, the 13th in green
    th = 620.0
    ty0 = y_e1 + 230
    pitch, ggap = 135.0, 250.0
    xs = []
    for g in range(3):
        for j in range(4):
            xs.append(RX0 + 40 + g * (3 * pitch + ggap + 60) + j * pitch)
    t_tal = t6 + 0.05
    k = 0
    for g in range(3):
        n_in = 4 if g < 2 else 2
        for j in range(n_in):
            x = xs[g * 4 + j]
            stroke([(x, ty0), (x + 6, ty0 + th)], t_tal + 0.05 * k, dur=0.1, width=22, seed=100 + k, wob=4,
                   sound="pencil" if k == 0 else None, gain=0.15)
            k += 1
        if g < 2:
            xa, xb = xs[g * 4] - 60, xs[g * 4 + 3] + 60
            stroke([(xa, ty0 + th * 0.8), (xb, ty0 + th * 0.2)], t_tal + 0.05 * k, dur=0.1, width=22, seed=120 + g, wob=4,
                   sound=None)
            k += 1
    x13 = xs[10]
    stroke([(x13, ty0 - 20), (x13 + 8, ty0 + th + 20)], t_thir6, dur=0.14, width=44, rgb=GREEN, seed=130, wob=3,
           sound="marker", gain=0.3)
    s_13 = 900
    y_13 = ty0 + th
    spray(str(F.PER_YEAR_13), RX1, y_13, s_13, t_thir6 + 0.05, rgb=GREEN, align="right")
    s_n12 = 360
    y_n12 = y_13 + 150 + ch("pencil", s_n12)
    pencil(f"NOT {F.PER_YEAR_12}", RX1, y_n12, s_n12, t_twel6, align="right")
    s_13t = fit(res, f"THE 13TH = ONE EXTRA {F.PAY_TXT}", CWR, "pencil", 0.01, cap=260)
    y_13t = y_n12 + 170 + ch("pencil", s_13t)
    pencil(f"THE 13TH = ONE EXTRA {F.PAY_TXT}", RX0, y_13t, s_13t, E(6) - 0.55)
    # line 7: EXTRA -> BALANCE, then the formula, then INTEREST down
    y_l7 = y_13t + 430
    s_ex = min(470, (CWR - 760) / (tw(res, "EXTRA", 1000, "sten", 0.02) + tw(res, "BALANCE", 1000, "sten", 0.02)) * 1000)
    y_ex = y_l7 + ch("sten", s_ex)
    ex = spray("EXTRA", RX0, y_ex, s_ex, t_extra7, rgb=GREEN)
    bal = spray("BALANCE", RX1 - 230, y_ex, s_ex, t_bal7, align="right")
    xa0 = ex.right(res) + 80
    xa1 = bal.left(res) - 80
    ya_ = y_ex - ch("sten", s_ex) * 0.5
    stroke([(xa0, ya_), (xa1, ya_ - 6)], t_extra7 + 0.25, dur=0.3, width=16, arrow=60, seed=140, wob=4)
    stroke([(RX1 - 120, y_ex - ch("sten", s_ex)), (RX1 - 120, y_ex + 10)], t_bal7 + 0.3, dur=0.2, width=22, arrow=70,
           seed=141, wob=3, rgb=GREEN)
    fm1, fm2 = F.FORMULA_TXT.split("= ")
    fm1 += "="
    s_fm = min(fit(res, fm1, CWR, "pencil", 0.01, cap=330), fit(res, fm2, CWR, "pencil", 0.01, cap=330))
    y_fm0 = y_ex + 230 + ch("pencil", s_fm)
    pencil(fm1, RX0, y_fm0, s_fm, t_bal7 + 0.3)
    y_fm = y_fm0 + 0.32 * s_fm + ch("pencil", s_fm)
    pencil(fm2, RX0, y_fm, s_fm, t_bal7 + 0.6, sound=None)
    s_in = 470
    y_in = y_fm + 260 + ch("sten", s_in)
    ins = spray("INTEREST", RX1 - 230, y_in, s_in, t_shr7, rgb=RED, align="right")
    stroke([(RX1 - 120, y_in - ch("sten", s_in)), (RX1 - 120, y_in + 10)], t_shr7 + 0.25, dur=0.2, width=22, arrow=70,
           seed=142, wob=3, rgb=RED)
    E1 = y_in + 200
    geo["E"] = (E0, E1)
    boxEt = (RX0 - 100, E0 - 60, RX1 + 100, y_13t + 120)
    boxEb = (RX0 - 100, E0 - 60, RX1 + 100, E1 + 40)

    # ============================================================ camera
    # line 2: B, then down the whole tape on "thirty"
    frame(t2 + 0.2, *boxB, rot=0.2, strength=0.3, light=(XL, B0 + 900), anchor="top")
    frame(t_four2 + 0.35, *boxB, rot=0.12, k=1.01, strength=0.3, light=(XL, y_loan - 300), anchor="top")
    boxLong = (XT - CASE_W / 2 - 200, B0 - 200, LX1 + 60, y_360 + 220)
    frame(t_thirty2 + 0.5, *boxLong, rot=0.0, strength=0.18, zmax=1.0, light=(XL - 800, (B0 + y_360) / 2))
    frame(E(2) + 0.1, *boxLong, rot=0.0, k=1.01, strength=0.18, light=(XL - 800, (B0 + y_360) / 2))
    # lines 3-4: C
    frame(t3 + 0.3, *boxCt, rot=-0.2, strength=0.3)
    frame(t_late + 0.4, *boxCt, rot=-0.12, k=1.012, strength=0.3)
    frame(t4 + 0.15, *boxCb, rot=0.15, strength=0.3, light=(XR, y_m - 300))
    frame(E(4) + 0.05, *boxCb, rot=0.1, k=1.015, strength=0.3, light=(XR, y_m - 300))
    # line 5: D (top)
    frame(t5 + 0.2, *boxDt, rot=-0.15, strength=0.3)
    frame(t_more5 + 0.4, *boxDt, rot=-0.08, k=1.012, strength=0.3, light=(XR + 600, y_s2))
    frame(E(5) + 0.05, *boxDt, rot=-0.05, k=1.018, strength=0.3, light=(XR + 600, y_s2))
    # lines 6-7: E
    frame(t6 + 0.2, *boxEt, rot=0.2, strength=0.3)
    frame(E(6) + 0.05, *boxEt, rot=0.12, k=1.015, strength=0.3)
    frame(t7 + 0.25, *boxEb, rot=-0.1, strength=0.3, light=(XR, y_fm0))
    frame(E(7) + 0.05, *boxEb, rot=-0.05, k=1.015, strength=0.3, light=(XR, y_fm0))
    # line 8: F, the reel
    frame(t8 + 0.2, *boxF, rot=0.15, strength=0.3, light=(XL - 500, (F0 + F1) / 2))
    frame(t_six8 + 0.3, *boxF, rot=0.08, k=1.01, strength=0.3, light=(XL - 500, (F0 + F1) / 2))
    frame(E(8) + 0.05, *boxF, rot=0.05, k=1.015, strength=0.3, light=(XL - 500, (F0 + F1) / 2))
    # line 9: D (all), the tear
    frame(t9 + 0.25, *boxD, rot=-0.15, strength=0.3)
    frame(t_one9 + 0.3, *boxD, rot=-0.08, k=1.01, strength=0.3, light=(XR, y_sv - 400))
    frame(E(9) + 0.12, *boxD, rot=-0.05, k=1.015, strength=0.3, light=(XR, y_sv - 400))
    # the whole wall, then G
    boxAll = (XT - CASE_W / 2 - 150, -150, RX1 + 150, max(E1, F1) + 150)
    frame(E(9) + 0.6, *boxAll, rot=0.0, strength=0.12, light=(0, (max(E1, F1)) / 2))
    frame(t10 + 0.2, *boxAll, rot=0.0, k=1.012, strength=0.12, light=(0, (max(E1, F1)) / 2))
    frame(t10 + 0.8, *boxG, rot=0.2, strength=0.3)
    frame(t_pen + 0.3, *boxG, rot=0.12, k=1.01, strength=0.3)
    frame(t11 + 0.3, *boxG, rot=0.05, k=1.015, strength=0.3)
    boxGb = (RX0 - 100, y_it - 150, RX1 + 100, G1)
    frame(t12 + 0.25, *boxGb, rot=-0.05, strength=0.32, light=(XR, y_note + note_h / 2))

    # ============================================================ the loop: left onto the frame-0 key of A
    hold0 = math.ceil((dur - 0.6) * 30) / 30
    t_A = hold0 - 0.06
    t_back = t_A - 0.62
    frame(t_back, *boxGb, rot=-0.08, k=1.015, strength=0.32, light=(XR, y_note + note_h / 2))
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
    assert t_A < hold[0] - 0.05 and t_back > t_prin + 0.15, ("no room for the loop hold", t_back, t_A, hold[0], t_prin)
    for th_ in hold:
        w1 = wob(th_)
        film.cam_keys.append((th_, k0[1] + (w0[0] - w1[0]) / k0[3], k0[2] + (w0[1] - w1[1]) / k0[3], k0[3], k0[4] + w0[2] - w1[2]))
    f0 = [f for f in film.focus_keys if f[0] == 0.0][0]
    film.focus(dur - 0.6, *f0[1:])
    film.focus(dur, *f0[1:])
    film._cam = None
    for th_ in hold:
        c0_, c1_ = film.camera(0.0), film.camera(th_)
        assert max(abs(a - b) for a, b in zip(c0_, c1_)) < 1e-3, (th_, c0_, c1_)
    add(Band(film, 0.655, 0.012, top=False))                       # clean from 65.5 % down: the fixed line and
    add(Band(film, 0.066, 0.016, top=True))                        # the captions sit on the plain wall
    add(Disclaimer(F.DISCLAIMER_TXT))
    film._zA = zA
    film._layout = geo
    film._timing_report = T.report()
    return film
